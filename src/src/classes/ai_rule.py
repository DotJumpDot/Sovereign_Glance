"""Rule-mode NPC decision policy.

In rule-based test mode (``RunConfig.test_mode``) the ``action_decision`` LLM
task falls back to an empty plan, so NPCs would never act.  ``RuleBrain``
implements the same ``AI`` interface as ``LLMAI`` and picks actions from the
exact same legal set the LLM prompt exposes (``get_action_infos(avatar)`` plus
``build_param_options``), so every plan it emits is legal by construction while
the default brain stays a pure, deterministic policy: no LLM call, no network,
no global RNG use.
"""

from __future__ import annotations

import random
from typing import TYPE_CHECKING, Any, Callable

from src.classes.ai import AI
from src.classes.action.registry import ActionRegistry
from src.classes.actions import get_action_infos
from src.classes.environment.region import CityRegion, NormalRegion
from src.classes.sect_metadata import get_sect_region_by_sect_id
from src.utils.params import filter_kwargs_for_callable

if TYPE_CHECKING:
    from src.classes.core.avatar import Avatar
    from src.classes.core.world import World

LOW_HP_RATIO = 0.4
LOW_STONE_THRESHOLD = 30
MATERIAL_THRESHOLD = 3
SOCIAL_CHANCE = 0.05
MAX_CHAIN_LENGTH = 3

_ORTHODOXY_CULTIVATE_ACTIONS: dict[str, tuple[str, ...]] = {
    "dao": ("Respire",),
    "sanxiu": ("Respire",),
    "buddhism": ("Meditate",),
    "wu": ("Temper",),
    "confucianism": ("Educate",),
}
_CULTIVATE_ACTION_ORDER: tuple[str, ...] = ("Respire", "Meditate", "Temper", "Educate")
_SOCIAL_ACTION_ORDER: tuple[str, ...] = ("Talk", "Spar")
_GATHER_ACTION_ORDER: tuple[str, ...] = ("Plant", "Mine", "Harvest")


class RuleBrain(AI):
    """Deterministic greedy policy used when the world runs in rule mode."""

    async def _decide(
        self,
        world: "World",
        avatars_to_decide: list["Avatar"],
    ) -> dict["Avatar", tuple[Any, str, str]]:
        results: dict["Avatar", tuple[Any, str, str]] = {}
        for avatar in avatars_to_decide:
            if getattr(avatar, "is_dead", False):
                continue
            pairs, thinking, objective = self._plan_for_avatar(world, avatar)
            if not pairs:
                continue
            results[avatar] = (pairs, thinking, objective)
        return results

    def plan_for_avatar(
        self,
        world: "World",
        avatar: "Avatar",
    ) -> list[tuple[str, dict[str, Any]]]:
        """Public entry for the legal plan an idle avatar would get this month."""
        pairs, _thinking, _objective = self._plan_for_avatar(world, avatar)
        return pairs

    def _plan_for_avatar(
        self,
        world: "World",
        avatar: "Avatar",
    ) -> tuple[list[tuple[str, dict[str, Any]]], str, str]:
        infos = get_action_infos(avatar)
        if not infos:
            return [], "", ""

        month_stamp = int(getattr(world, "month_stamp", 0))
        rng = random.Random(hash((str(getattr(avatar, "id", "")), month_stamp)))
        chain = self._build_chain(world, avatar, infos, rng)[:MAX_CHAIN_LENGTH]
        if not chain:
            return [], "", ""

        primary_cls = ActionRegistry.get(chain[0][0])
        objective = str(primary_cls.get_action_name()) if primary_cls is not None else ""
        return chain, "", objective

    # ------------------------------------------------------------------ policy

    def _build_chain(
        self,
        world: "World",
        avatar: "Avatar",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> list[tuple[str, dict[str, Any]]]:
        chain: list[tuple[str, dict[str, Any]]] = []

        # 1. low HP -> SelfHeal | Rest
        if self._is_low_hp(avatar):
            for name in ("SelfHeal", "Rest"):
                pair = self._pick_action(avatar, world, infos, name, rng)
                if pair is not None:
                    chain.append(pair)
                    break

        # 2. bottleneck -> Breakthrough if the cooldown passed, else cultivate
        if not chain and self._is_at_bottleneck(avatar):
            pair = self._pick_action(avatar, world, infos, "Breakthrough", rng)
            if pair is None:
                pair = self._pick_cultivate(avatar, world, infos, rng)
            if pair is not None:
                chain.append(pair)

        # 3. sect member with an available task -> SectMission (travel to HQ first)
        if not chain:
            chain.extend(self._pick_sect_mission(avatar, world, infos, rng))

        # 4. low stones -> gather / mine near home, then sell
        if not chain and self._stones(avatar) < LOW_STONE_THRESHOLD:
            chain.extend(self._plan_economy(avatar, world, infos, rng))

        # 5. materials >= 3 -> Refine | Cast
        if not chain and self._material_count(avatar) >= MATERIAL_THRESHOLD:
            pair = self._pick_action(avatar, world, infos, "Refine", rng)
            if pair is None:
                pair = self._pick_action(avatar, world, infos, "Cast", rng)
            if pair is not None:
                chain.append(pair)

        # 6. otherwise cultivate by orthodoxy; ~5% social instead
        if not chain:
            pair = None
            if rng.random() < SOCIAL_CHANCE:
                pair = self._pick_social(avatar, world, infos, rng)
            if pair is None:
                pair = self._pick_cultivate(avatar, world, infos, rng)
            if pair is not None:
                chain.append(pair)

        # 7. always-available fallback: Rest
        if not chain:
            pair = self._pick_action(avatar, world, infos, "Rest", rng)
            if pair is not None:
                chain.append(pair)

        # 8. alignment flavour as an extra step of the chain
        self._append_alignment_action(avatar, world, infos, rng, chain)

        return [pair for pair in chain if pair is not None]

    # ---------------------------------------------------------------- branches

    def _pick_cultivate(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> tuple[str, dict[str, Any]] | None:
        orthodoxy = getattr(avatar, "orthodoxy", None)
        orthodoxy_id = str(getattr(orthodoxy, "id", "") or "")
        preferred = _ORTHODOXY_CULTIVATE_ACTIONS.get(orthodoxy_id, ())
        order = list(preferred) + [name for name in _CULTIVATE_ACTION_ORDER if name not in preferred]
        for name in order:
            pair = self._pick_action(avatar, world, infos, name, rng)
            if pair is not None:
                return pair
        return None

    def _pick_sect_mission(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> list[tuple[str, dict[str, Any]]]:
        sect = getattr(avatar, "sect", None)
        if sect is None or "SectMission" not in infos:
            return []

        pair = self._pick_action(avatar, world, infos, "SectMission", rng)
        if pair is not None:
            return [pair]

        # SectMission.can_start requires standing at the sect headquarters: walk there
        # first; the chained mission starts when the character arrives.
        try:
            hq_region = get_sect_region_by_sect_id(world, int(sect.id))
        except Exception:
            hq_region = None
        if hq_region is None:
            return []
        move_pair = self._move_to_region_pair(avatar, world, infos, region=hq_region)
        if move_pair is None:
            return []
        return [move_pair, ("SectMission", {})]

    def _plan_economy(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> list[tuple[str, dict[str, Any]]]:
        # 1. already in a city with something to sell
        sell = self._pick_action(avatar, world, infos, "Sell", rng)
        if sell is not None:
            return [sell]

        # 2. gather / mine / plant where we stand
        here = self._pick_gather_here(avatar, world, infos, rng)
        if here is not None:
            return [here]

        # 3. holding materials: head for the nearest known city to sell them
        if self._material_count(avatar) > 0:
            move = self._move_to_region_pair(
                avatar,
                world,
                infos,
                predicate=lambda region: isinstance(region, CityRegion),
            )
            if move is not None:
                return [move]

        # 4. travel to the nearest known region where a gather action works
        target = self._nearest_gather_region(avatar, world, infos, rng)
        if target is not None:
            move_pair, gather_pair = target
            return [move_pair, gather_pair]

        return []

    def _pick_gather_here(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> tuple[str, dict[str, Any]] | None:
        names = [name for name in _GATHER_ACTION_ORDER if name in infos]
        rng.shuffle(names)
        for name in names:
            pair = self._pick_action(avatar, world, infos, name, rng)
            if pair is not None:
                return pair
        return None

    def _nearest_gather_region(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> tuple[tuple[str, dict[str, Any]], tuple[str, dict[str, Any]]] | None:
        info = infos.get("MoveToRegion")
        if not info:
            return None
        options = (info.get("param_options") or {}).get("region") or []
        regions = self._regions_by_id(world)

        candidates: list[tuple[int, str, dict[str, Any], str]] = []
        for option in options:
            if not isinstance(option, dict):
                continue
            region = regions.get(self._option_region_id(option))
            if not isinstance(region, NormalRegion):
                continue
            action_name = self._gather_action_for_region(avatar, region, infos)
            if action_name is None:
                continue
            distance = self._region_distance(avatar, region)
            candidates.append((distance, str(option.get("name") or ""), option, action_name))

        if not candidates:
            return None
        candidates.sort(key=lambda item: (item[0], item[1]))
        _distance, _name, option, action_name = candidates[0]
        move_pair = self._move_pair_from_option(avatar, world, option)
        if move_pair is None:
            return None
        follow_up = self._follow_up_pair(action_name, infos)
        if follow_up is None:
            return None
        return move_pair, follow_up

    def _gather_action_for_region(
        self,
        avatar: "Avatar",
        region: NormalRegion,
        infos: dict[str, Any],
    ) -> str | None:
        realm = getattr(getattr(avatar, "cultivation_progress", None), "realm", None)
        candidates: list[str] = []
        if "Plant" in infos:
            candidates.append("Plant")
        if "Mine" in infos and any(
            realm is not None and realm >= getattr(resource, "realm", realm)
            for resource in getattr(region, "lodes", []) or []
        ):
            candidates.append("Mine")
        if "Harvest" in infos and any(
            realm is not None and realm >= getattr(resource, "realm", realm)
            for resource in getattr(region, "plants", []) or []
        ):
            candidates.append("Harvest")
        return candidates[0] if candidates else None

    def _pick_social(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
    ) -> tuple[str, dict[str, Any]] | None:
        for name in _SOCIAL_ACTION_ORDER:
            pair = self._pick_action(avatar, world, infos, name, rng)
            if pair is not None:
                return pair
        return None

    def _append_alignment_action(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        rng: random.Random,
        chain: list[tuple[str, dict[str, Any]]],
    ) -> None:
        if len(chain) >= MAX_CHAIN_LENGTH:
            return
        alignment = getattr(avatar, "alignment", None)
        alignment_name = str(getattr(alignment, "name", "") or "").upper()
        if alignment_name == "EVIL":
            candidate_name = "PlunderPeople"
        elif alignment_name == "RIGHTEOUS":
            candidate_name = "HelpPeople"
        else:
            return
        if any(pair[0] == candidate_name for pair in chain):
            return
        pair = self._pick_action(avatar, world, infos, candidate_name, rng)
        if pair is not None:
            chain.append(pair)

    # ----------------------------------------------------------------- helpers

    def _pick_action(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        name: str,
        rng: random.Random,
    ) -> tuple[str, dict[str, Any]] | None:
        """Pick ``name`` with deterministic params from its ``param_options``.

        Returns ``None`` when the action is not in the legal action infos, has
        a parameter without any option, or fails ``can_start`` right now.
        """
        info = infos.get(name)
        if not info:
            return None
        action_cls = ActionRegistry.get(name)
        params = self._choose_params(info, action_cls, rng)
        if params is None:
            return None
        action = action_cls(avatar, world)
        try:
            can_start, _reason = action.can_start(**filter_kwargs_for_callable(action.can_start, params))
        except Exception:
            return None
        if not can_start:
            return None
        return (name, params)

    def _follow_up_pair(
        self,
        name: str,
        infos: dict[str, Any],
    ) -> tuple[str, dict[str, Any]] | None:
        """A chained action that can only be validated after the move completes."""
        info = infos.get(name)
        if not info:
            return None
        params = getattr(ActionRegistry.get(name), "PARAMS", {}) or {}
        if params:
            # Parameterised follow-ups would need options valid at the destination;
            # only parameterless actions are chained behind a move.
            return None
        return (name, {})

    def _choose_params(
        self,
        info: dict[str, Any],
        action_cls: type,
        rng: random.Random,
    ) -> dict[str, Any] | None:
        params_def = getattr(action_cls, "PARAMS", {}) or {}
        param_options = info.get("param_options") or {}
        chosen: dict[str, Any] = {}
        for param_name in params_def:
            options = param_options.get(param_name) or []
            values = [
                option.get("value")
                for option in options
                if isinstance(option, dict) and option.get("value") is not None
            ]
            if not values:
                return None
            chosen[param_name] = values[rng.randrange(len(values))]
        return chosen

    def _move_to_region_pair(
        self,
        avatar: "Avatar",
        world: "World",
        infos: dict[str, Any],
        *,
        region: Any | None = None,
        predicate: Callable[[Any], bool] | None = None,
    ) -> tuple[str, dict[str, Any]] | None:
        info = infos.get("MoveToRegion")
        if not info:
            return None
        options = (info.get("param_options") or {}).get("region") or []
        regions = self._regions_by_id(world)
        candidates: list[tuple[int, str, dict[str, Any]]] = []
        for option in options:
            if not isinstance(option, dict):
                continue
            target = regions.get(self._option_region_id(option))
            if target is None:
                continue
            if region is not None and str(option.get("id")) != str(getattr(region, "id", "")):
                continue
            if predicate is not None and not predicate(target):
                continue
            distance = self._region_distance(avatar, target)
            candidates.append((distance, str(option.get("name") or ""), option))
        if not candidates:
            return None
        candidates.sort(key=lambda item: (item[0], item[1]))
        return self._move_pair_from_option(avatar, world, candidates[0][2])

    def _move_pair_from_option(
        self,
        avatar: "Avatar",
        world: "World",
        option: dict[str, Any],
    ) -> tuple[str, dict[str, Any]] | None:
        value = option.get("value")
        if value is None:
            return None
        action_cls = ActionRegistry.get("MoveToRegion")
        action = action_cls(avatar, world)
        try:
            can_start, _reason = action.can_start(region=value)
        except Exception:
            return None
        if not can_start:
            return None
        return ("MoveToRegion", {"region": value})

    @staticmethod
    def _regions_by_id(world: "World") -> dict[int, Any]:
        game_map = getattr(world, "map", None)
        regions = getattr(game_map, "regions", {}) or {}
        return {int(key): value for key, value in regions.items()}

    @staticmethod
    def _option_region_id(option: dict[str, Any]) -> int:
        try:
            return int(option.get("id"))
        except (TypeError, ValueError):
            return -1

    @staticmethod
    def _region_distance(avatar: "Avatar", region: Any) -> int:
        center = getattr(region, "center_loc", (0, 0))
        try:
            return abs(int(center[0]) - int(getattr(avatar, "pos_x", 0))) + abs(
                int(center[1]) - int(getattr(avatar, "pos_y", 0))
            )
        except (TypeError, ValueError, IndexError):
            return 0

    @staticmethod
    def _is_low_hp(avatar: "Avatar") -> bool:
        hp = getattr(avatar, "hp", None)
        hp_max = int(getattr(hp, "max", 0) or 0)
        hp_cur = int(getattr(hp, "cur", 0) or 0)
        if hp_max <= 0:
            return False
        return hp_cur < hp_max * LOW_HP_RATIO

    @staticmethod
    def _is_at_bottleneck(avatar: "Avatar") -> bool:
        progress = getattr(avatar, "cultivation_progress", None)
        is_bottleneck = getattr(progress, "is_in_bottleneck", None)
        return bool(is_bottleneck()) if callable(is_bottleneck) else False

    @staticmethod
    def _stones(avatar: "Avatar") -> int:
        magic_stone = getattr(avatar, "magic_stone", 0)
        return int(getattr(magic_stone, "value", magic_stone) or 0)

    @staticmethod
    def _material_count(avatar: "Avatar") -> int:
        materials = getattr(avatar, "materials", None) or {}
        total = 0
        for quantity in materials.values():
            try:
                total += int(quantity)
            except (TypeError, ValueError):
                continue
        return total


rule_brain = RuleBrain()
