"""Bridge commands for an external GM (Expedition's Gate companion).

Two additive write capabilities for an external game master driving CWS in
rule mode:

- ``bridge/advance`` — run ``min(months, maxTicksPerSync)`` simulator steps
  synchronously inside the runtime mutation lock (whether or not the
  background loop is paused), fast-forward the rest of a long span in bulk,
  and return a compact world digest in Thai plus the hero read-back.
- ``bridge/set-hero`` — mirror externally-owned hero facts (level, exp, hp,
  stones, sect, gear, ...) onto an avatar through the same code paths the
  engine uses so effects stay consistent.

The service holds per-run runtime state only (digest cursor and hero avatar
id), keyed by the current world object; nothing here is persisted in saves.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

from src.classes.core.sect import Sect, sects_by_id
from src.classes.items.auxiliary import auxiliaries_by_id
from src.classes.items.magic_stone import MagicStone
from src.classes.items.weapon import weapons_by_id
from src.classes.persona import personas_by_id
from src.classes.race import races_by_id
from src.classes.root import Root
from src.classes.sect_ranks import SectRank, get_rank_from_realm
from src.classes.technique import attribute_to_root, techniques_by_id
from src.server.services.public_api_contract import raise_public_error
from src.sim.calendar_fast_forward import fast_forward_calendar
from src.sim.managers.sect_manager import SectManager
from src.sim.runtime_capabilities import bridge_auto_pass_scope
from src.systems.cultivation import LEVELS_PER_REALM, REALM_ORDER
from src.systems.sect_relations import compute_sect_relations
from src.systems.time import MonthStamp
from src.utils.llm.runtime_mode import is_world_test_mode, llm_test_mode_scope

MAX_TICKS_PER_SYNC = 24
DIGEST_CAP = 40
NOTE_MAX_LENGTH = 160
MAX_MONTHS = 120
MAX_LEVEL = len(REALM_ORDER) * LEVELS_PER_REALM
EVENT_PAGE_LIMIT = 200
EVENT_MAX_PAGES = 200

APPLIED_KEY_ORDER: tuple[str, ...] = (
    "level",
    "exp",
    "exp_required",
    "sect_id",
    "technique_id",
    "weapon_id",
    "auxiliary_id",
    "persona_ids",
    "race",
    "root",
    "max_hp",
    "hp",
    "magic_stone",
    "age",
    "lifespan",
)


@dataclass
class _BridgeRunState:
    world: Any = None
    hero_avatar_id: str | None = None
    cursor: int | None = None


# ---------------------------------------------------------------------------
# Pure payload builders (also used by tests)
# ---------------------------------------------------------------------------


def _snake_case(value: str) -> str:
    cleaned = []
    previous_sep = False
    for char in value.strip().lower():
        if char.isalnum():
            cleaned.append(char)
            previous_sep = False
        elif not previous_sep:
            cleaned.append("_")
            previous_sep = True
    return "".join(cleaned).strip("_")


def event_kind(event: Any) -> str:
    """Stable snake_case category for a digest item."""
    for raw in (getattr(event, "event_type", ""), getattr(event, "render_key", "")):
        kind = _snake_case(str(raw or ""))
        if kind:
            return kind[:40]
    if bool(getattr(event, "is_story", False)):
        return "story"
    if getattr(event, "related_sects", None):
        return "sect"
    if bool(getattr(event, "is_major", False)):
        return "major"
    return "minor"


def build_digest_items(events: Iterable[Any]) -> list[dict[str, Any]]:
    """Compact Thai digest items, chronological, newest last, capped."""
    items: list[dict[str, Any]] = []
    for event in events:
        content = str(getattr(event, "content", "") or "").strip()
        if not content:
            continue
        avatar_ids = [
            str(avatar_id)
            for avatar_id in (getattr(event, "related_avatars", None) or [])
            if avatar_id is not None
        ]
        items.append(
            {
                "id": str(getattr(event, "id", "") or ""),
                "monthStamp": int(getattr(event, "month_stamp", 0) or 0),
                "kind": event_kind(event),
                "textTh": content,
                "avatarIds": avatar_ids,
                "major": bool(getattr(event, "is_major", False)),
            }
        )
    if len(items) > DIGEST_CAP:
        items = items[-DIGEST_CAP:]
    return items


def _is_opposed_alignment(a: Any, b: Any) -> bool:
    names = {str(getattr(a, "name", "")).upper(), str(getattr(b, "name", "")).upper()}
    return names == {"RIGHTEOUS", "EVIL"}


def build_sects_payload(world: Any, sim: Any, hero: Any) -> list[dict[str, Any]]:
    """Active sects with power and their relation toward the hero's sect."""
    sect_manager = getattr(sim, "sect_manager", None) or SectManager(world)
    try:
        snapshot = sect_manager.get_snapshot()
    except Exception:
        snapshot = None
    if snapshot is not None and getattr(snapshot, "active_sects", None):
        active_sects = list(snapshot.active_sects)
        tile_owners = snapshot.tile_owners
        border_contact_counts = snapshot.border_contact_counts
    else:
        active_sects = list(getattr(world, "existed_sects", None) or [])
        tile_owners = {}
        border_contact_counts = {}

    pair_values: dict[tuple[int, int], int] = {}
    if len(active_sects) >= 2 and snapshot is not None:
        try:
            relations = compute_sect_relations(
                active_sects,
                tile_owners,
                border_contact_counts=border_contact_counts,
                extra_breakdown_by_pair=world.get_active_sect_relation_breakdown(),
                diplomacy_by_pair=world.get_active_sect_diplomacy_breakdown(
                    sect_ids=[int(sect.id) for sect in active_sects]
                ),
            )
        except Exception:
            relations = []
        for item in relations:
            try:
                a = int(item["sect_a_id"])
                b = int(item["sect_b_id"])
                pair_values[(min(a, b), max(a, b))] = int(item["value"])
            except Exception:
                continue

    hero_sect = getattr(hero, "sect", None) if hero is not None else None
    hero_alignment = getattr(hero, "alignment", None) if hero is not None else None

    payload: list[dict[str, Any]] = []
    for sect in sorted(active_sects, key=lambda item: int(getattr(item, "id", 0))):
        sect_id = int(getattr(sect, "id", 0))
        if hero_sect is not None:
            if sect_id == int(getattr(hero_sect, "id", -1)):
                relation = 100
            else:
                hero_sect_id = int(getattr(hero_sect, "id", -1))
                key = (min(sect_id, hero_sect_id), max(sect_id, hero_sect_id))
                relation = pair_values.get(key, 0)
        elif hero is not None and hero_alignment is not None and getattr(sect, "alignment", None) is not None:
            if _is_opposed_alignment(hero_alignment, sect.alignment):
                relation = -40
            elif hero_alignment == sect.alignment:
                relation = 20
            else:
                relation = 0
        else:
            relation = 0
        relation = max(-100, min(100, int(relation)))

        orthodoxy = getattr(sect, "orthodoxy_id", None)
        payload.append(
            {
                "id": str(sect_id),
                "nameTh": str(getattr(sect, "name", "") or ""),
                "orthodoxy": str(orthodoxy) if orthodoxy else None,
                "power": round(float(getattr(sect, "total_battle_strength", 0.0) or 0.0), 2),
                "relation": relation,
            }
        )
    return payload


def avatar_relation_label(avatar: Any, hero: Any) -> str:
    """Relation of an avatar toward the hero: rival | friend | neutral."""
    if hero is None or str(getattr(avatar, "id", "")) == str(getattr(hero, "id", "")):
        return "neutral"
    getter = getattr(avatar, "get_numeric_relation", None)
    if not callable(getter):
        return "neutral"
    try:
        numeric = getter(hero)
    except Exception:
        return "neutral"
    name = str(getattr(numeric, "name", numeric)).upper()
    if name in {"ARCHENEMY", "DISLIKED"}:
        return "rival"
    if name in {"FRIEND", "BEST_FRIEND"}:
        return "friend"
    return "neutral"


def avatar_note(avatar: Any, latest_event_text: str = "") -> str:
    """Latest status / action as Thai text, at most ``NOTE_MAX_LENGTH`` chars."""
    action_instance = getattr(avatar, "current_action", None)
    action = getattr(action_instance, "action", None) if action_instance is not None else None
    text = ""
    if action is not None:
        action_name = str(action.get_action_name())
        region = getattr(getattr(avatar, "tile", None), "region", None)
        location = str(getattr(region, "name", "") or "")
        text = f"{action_name} · {location}" if location else action_name
    elif latest_event_text:
        text = str(latest_event_text)
    else:
        text = str(getattr(avatar, "short_term_objective", "") or "")
    return text.strip()[:NOTE_MAX_LENGTH]


def build_avatars_payload(
    world: Any,
    hero: Any,
    latest_text_by_avatar: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Living avatars with the stable realm/stage ids and a Thai status note."""
    latest_text_by_avatar = latest_text_by_avatar or {}
    hero_id = str(getattr(hero, "id", "")) if hero is not None else ""
    avatars = list(world.avatar_manager.get_living_avatars())
    avatars.sort(
        key=lambda avatar: (
            -int(getattr(getattr(avatar, "cultivation_progress", None), "level", 0) or 0),
            str(getattr(avatar, "id", "")),
        )
    )
    payload: list[dict[str, Any]] = []
    for avatar in avatars:
        progress = getattr(avatar, "cultivation_progress", None)
        realm = getattr(getattr(progress, "realm", None), "value", "")
        stage = getattr(getattr(progress, "stage", None), "value", "")
        sect = getattr(avatar, "sect", None)
        avatar_id = str(getattr(avatar, "id", ""))
        payload.append(
            {
                "id": avatar_id,
                "nameTh": str(getattr(avatar, "name", "") or ""),
                "realm": str(realm),
                "stage": str(stage),
                "level": int(getattr(progress, "level", 0) or 0),
                "sectId": str(sect.id) if sect is not None else None,
                "isHero": bool(hero_id and avatar_id == hero_id),
                "relation": avatar_relation_label(avatar, hero),
                "noteTh": avatar_note(avatar, latest_text_by_avatar.get(avatar_id, "")),
            }
        )
    return payload


def build_hero_payload(hero: Any) -> dict[str, Any]:
    progress = getattr(hero, "cultivation_progress", None)
    hp = getattr(hero, "hp", None)
    magic_stone = getattr(hero, "magic_stone", 0)
    return {
        "avatarId": str(getattr(hero, "id", "")),
        "level": int(getattr(progress, "level", 0) or 0),
        "exp": int(getattr(progress, "exp", 0) or 0),
        "hp": int(getattr(hp, "cur", 0) or 0),
        "magicStone": int(getattr(magic_stone, "value", magic_stone) or 0),
    }


# ---------------------------------------------------------------------------
# Hero patch application
# ---------------------------------------------------------------------------


def _require_sect(sect_id: int) -> Sect:
    sect = sects_by_id.get(int(sect_id))
    if sect is None:
        raise_public_error(
            status_code=404,
            code="SECT_NOT_FOUND",
            message="Sect not found",
            details={"sect_id": int(sect_id)},
        )
    return sect


def _lookup_or_raise(mapping: dict, key: int, *, code: str, field: str) -> Any:
    value = mapping.get(int(key))
    if value is None:
        raise_public_error(
            status_code=404,
            code=code,
            message=f"{field} not found",
            details={field: int(key)},
        )
    return value


def _apply_sect(avatar: Any, sect_id: int) -> None:
    sect = _require_sect(sect_id)
    if avatar.sect is not None and int(getattr(avatar.sect, "id", -1)) == int(sect.id):
        return
    rank = get_rank_from_realm(avatar.cultivation_progress.realm)
    avatar.join_sect(sect, rank)
    if avatar.sect is not sect:
        raise_public_error(
            status_code=400,
            code="SECT_REJECTS_RACE",
            message="Sect does not accept this avatar's race",
            details={"sect_id": int(sect.id)},
        )
    if rank == SectRank.Patriarch:
        from src.classes.sect_ranks import sect_has_patriarch

        if sect_has_patriarch(avatar):
            avatar.sect_rank = SectRank.Elder


def apply_hero_patch(world: Any, avatar: Any, patch: dict[str, Any]) -> list[str]:
    """Apply a ``bridge/set-hero`` patch through the engine's own code paths.

    Returns the list of applied patch keys in application order.  ``exp_required``
    is derived from the level in CWS; the patch value is echoed as applied only
    when it matches the derived requirement.
    """
    applied: list[str] = []
    recalc_needed = False

    # 1. progression
    if "level" in patch and patch["level"] is not None:
        level = max(0, min(MAX_LEVEL, int(patch["level"])))
        avatar.update_cultivation(level)
        applied.append("level")
        recalc_needed = True
    if "exp" in patch and patch["exp"] is not None:
        avatar.cultivation_progress.exp = max(0, int(patch["exp"]))
        applied.append("exp")
    if "exp_required" in patch and patch["exp_required"] is not None:
        if int(patch["exp_required"]) == int(avatar.cultivation_progress.get_exp_required()):
            applied.append("exp_required")

    # 2. sect / gear / traits / race / root
    if "sect_id" in patch and patch["sect_id"] is not None:
        _apply_sect(avatar, int(patch["sect_id"]))
        applied.append("sect_id")
        recalc_needed = True
    if "technique_id" in patch and patch["technique_id"] is not None:
        technique = _lookup_or_raise(
            techniques_by_id, int(patch["technique_id"]), code="TECHNIQUE_NOT_FOUND", field="technique_id"
        )
        avatar.technique = technique
        applied.append("technique_id")
        recalc_needed = True
        if "root" not in patch or patch["root"] is None:
            mapped_root = attribute_to_root(getattr(technique, "attribute", None))
            if mapped_root is not None:
                avatar.root = mapped_root
    if "weapon_id" in patch and patch["weapon_id"] is not None:
        weapon = _lookup_or_raise(
            weapons_by_id, int(patch["weapon_id"]), code="WEAPON_NOT_FOUND", field="weapon_id"
        )
        avatar.weapon = weapon
        applied.append("weapon_id")
        recalc_needed = True
    if "auxiliary_id" in patch and patch["auxiliary_id"] is not None:
        auxiliary = _lookup_or_raise(
            auxiliaries_by_id, int(patch["auxiliary_id"]), code="AUXILIARY_NOT_FOUND", field="auxiliary_id"
        )
        avatar.auxiliary = auxiliary
        applied.append("auxiliary_id")
        recalc_needed = True
    if "persona_ids" in patch and patch["persona_ids"] is not None:
        personas = []
        for persona_id in patch["persona_ids"]:
            personas.append(
                _lookup_or_raise(personas_by_id, int(persona_id), code="PERSONA_NOT_FOUND", field="persona_id")
            )
        avatar.personas = personas
        applied.append("persona_ids")
        recalc_needed = True
    if "race" in patch and patch["race"] is not None:
        race_id = str(patch["race"]).strip()
        race = races_by_id.get(race_id)
        if race is None:
            raise_public_error(
                status_code=400,
                code="INVALID_RACE",
                message="Unknown race id",
                details={"race": race_id, "valid": sorted(races_by_id.keys())},
            )
        avatar.race = race
        applied.append("race")
        recalc_needed = True
    if "root" in patch and patch["root"] is not None:
        root_key = str(patch["root"]).strip().upper()
        try:
            root = Root[root_key]
        except KeyError:
            raise_public_error(
                status_code=400,
                code="INVALID_ROOT",
                message="Unknown root key",
                details={"root": str(patch["root"]), "valid": [member.name for member in Root]},
            )
        avatar.root = root
        applied.append("root")
        recalc_needed = True

    if recalc_needed:
        avatar.recalc_effects()

    # 3. explicit pools and calendar facts (after recalc so effects cannot clobber them)
    hp = getattr(avatar, "hp", None)
    if "max_hp" in patch and patch["max_hp"] is not None and hp is not None:
        hp.max = max(1, int(patch["max_hp"]))
        if hp.cur > hp.max:
            hp.cur = hp.max
        applied.append("max_hp")
    if "hp" in patch and patch["hp"] is not None and hp is not None:
        hp.cur = max(0, min(int(patch["hp"]), int(hp.max)))
        applied.append("hp")
    if "magic_stone" in patch and patch["magic_stone"] is not None:
        avatar.magic_stone = MagicStone(max(0, int(patch["magic_stone"])))
        applied.append("magic_stone")
    if "age" in patch and patch["age"] is not None:
        years = max(0, int(patch["age"]))
        avatar.birth_month_stamp = MonthStamp(int(world.month_stamp) - years * 12)
        avatar.age.age = years
        applied.append("age")
    if "lifespan" in patch and patch["lifespan"] is not None:
        lifespan = max(1, int(patch["lifespan"]))
        extra_bonus = int(getattr(avatar.age, "max_lifespan", 0)) - int(
            getattr(avatar.age, "innate_max_lifespan", 0)
        )
        avatar.age.innate_max_lifespan = max(0, lifespan - extra_bonus)
        avatar.age.recalculate_max_lifespan(extra_bonus)
        applied.append("lifespan")

    return applied


# ---------------------------------------------------------------------------
# Event collection
# ---------------------------------------------------------------------------


def collect_events_since(event_manager: Any, start_stamp: int) -> list[Any]:
    """All events with ``month_stamp >= start_stamp``, chronological (oldest first)."""
    if event_manager is None:
        return []
    collected: list[Any] = []
    cursor: str | None = None
    for _ in range(EVENT_MAX_PAGES):
        try:
            events, next_cursor, has_more = event_manager.get_events_paginated(
                cursor=cursor,
                limit=EVENT_PAGE_LIMIT,
            )
        except Exception:
            break
        if not events:
            break
        stop = False
        for event in events:
            if int(getattr(event, "month_stamp", 0) or 0) < start_stamp:
                stop = True
                break
            collected.append(event)
        if stop or not has_more or not next_cursor:
            break
        cursor = next_cursor
    collected.reverse()
    return collected


# ---------------------------------------------------------------------------
# Service
# ---------------------------------------------------------------------------


class BridgeService:
    """Runtime-state holder and command implementation for the bridge API."""

    def __init__(self, *, runtime: Any):
        self._runtime = runtime
        self._state = _BridgeRunState()

    # -- state -------------------------------------------------------------

    def _state_for_world(self, world: Any) -> _BridgeRunState:
        if self._state.world is not world:
            self._state = _BridgeRunState(world=world)
        return self._state

    def _set_auto_paused(self, paused: bool) -> None:
        setter = getattr(self._runtime, "set_roleplay_auto_paused", None)
        if callable(setter):
            setter(paused)

    def _roleplay_session(self) -> dict[str, Any] | None:
        getter = getattr(self._runtime, "get_roleplay_session", None)
        if not callable(getter):
            return None
        try:
            session = getter()
        except Exception:
            return None
        return session if isinstance(session, dict) else None

    def _auto_pass_roleplay_boundary(self) -> None:
        """Clear pending decision/choice requests during a bridge advance.

        The controlled avatar stays under roleplay control and never receives
        an AI plan; only the wait-for-player boundary is auto-passed so the
        bridge can run its months and leave no pending request behind.
        """
        session = self._roleplay_session()
        if not session:
            return
        if not str(session.get("controlled_avatar_id") or ""):
            return
        status = str(session.get("status") or "")
        if status == "awaiting_decision":
            session["pending_request"] = None
            session["status"] = "observing"
            self._set_auto_paused(False)
        elif status == "awaiting_choice":
            future = session.get("_choice_future")
            session["pending_request"] = None
            session["status"] = "observing"
            session.pop("_choice_future", None)
            session.pop("_choice_request_model", None)
            self._set_auto_paused(False)
            if future is not None and hasattr(future, "done") and not future.done():
                try:
                    future.cancel()
                except Exception:
                    pass

    def _resolve_hero(self, world: Any) -> Any:
        candidates: list[str] = []
        if self._state.hero_avatar_id:
            candidates.append(str(self._state.hero_avatar_id))
        session = self._roleplay_session()
        if session and session.get("controlled_avatar_id"):
            candidates.append(str(session.get("controlled_avatar_id")))
        for candidate_id in candidates:
            avatar = world.avatar_manager.get_avatar(candidate_id)
            if avatar is not None and not bool(getattr(avatar, "is_dead", False)):
                return avatar
        raise_public_error(
            status_code=409,
            code="HERO_NOT_SET",
            message="No hero avatar is available; call bridge/set-hero or roleplay/start first",
        )

    def _reset_requested(self) -> bool:
        checker = getattr(self._runtime, "is_reset_requested", None)
        if not callable(checker):
            return False
        try:
            return bool(checker())
        except Exception:
            return False

    # -- commands ----------------------------------------------------------

    async def advance(self, *, months: int) -> dict[str, Any]:
        requested = max(1, min(MAX_MONTHS, int(months)))

        async def _locked() -> dict[str, Any]:
            world = self._runtime.require_world()
            sim = self._runtime.get_simulator()
            if sim is None:
                raise_public_error(
                    status_code=503,
                    code="WORLD_NOT_READY",
                    message="World not initialized",
                )
            return await self._advance_locked(world, sim, requested)

        return await self._runtime.run_mutation(_locked)

    async def _advance_locked(self, world: Any, sim: Any, months: int) -> dict[str, Any]:
        state = self._state_for_world(world)
        start_stamp = int(world.month_stamp)
        if state.cursor is None:
            state.cursor = start_stamp
        start_cursor = int(state.cursor)

        hero = self._resolve_hero(world)
        ticks = min(months, MAX_TICKS_PER_SYNC)
        ticks_run = 0

        self._auto_pass_roleplay_boundary()
        with llm_test_mode_scope(is_world_test_mode(world)), bridge_auto_pass_scope():
            for _ in range(ticks):
                if self._reset_requested():
                    break
                await sim.step()
                ticks_run += 1
            self._auto_pass_roleplay_boundary()

        remaining = months - ticks_run
        if remaining > 0 and not self._reset_requested():
            fast_forward_calendar(world, remaining)

        returned_stamp = int(world.month_stamp)
        state.cursor = returned_stamp

        collected = collect_events_since(getattr(world, "event_manager", None), start_cursor)
        latest_text_by_avatar: dict[str, str] = {}
        for event in collected:
            text = str(getattr(event, "content", "") or "").strip()
            if not text:
                continue
            for avatar_id in getattr(event, "related_avatars", None) or []:
                latest_text_by_avatar[str(avatar_id)] = text

        hero_after = world.avatar_manager.get_avatar(str(getattr(hero, "id", ""))) or hero
        phenomenon = getattr(world, "current_phenomenon", None)
        phenomenon_name = str(getattr(phenomenon, "name", "") or "") if phenomenon is not None else ""
        living = world.avatar_manager.get_living_avatars()

        return {
            "monthStamp": returned_stamp,
            "monthsRun": ticks_run,
            "truncated": bool(months > ticks_run),
            "avatarCount": len(living),
            "digest": build_digest_items(collected),
            "phenomenon": phenomenon_name or None,
            "sects": build_sects_payload(world, sim, hero_after),
            "avatars": build_avatars_payload(world, hero_after, latest_text_by_avatar),
            "hero": build_hero_payload(hero_after),
        }

    async def set_hero(self, *, avatar_id: str, patch: dict[str, Any]) -> dict[str, Any]:
        async def _locked() -> dict[str, Any]:
            world = self._runtime.require_world()
            avatar = world.avatar_manager.get_avatar(avatar_id)
            if avatar is None:
                raise_public_error(
                    status_code=404,
                    code="AVATAR_NOT_FOUND",
                    message="Avatar not found",
                    details={"avatar_id": str(avatar_id)},
                )
            if bool(getattr(avatar, "is_dead", False)):
                raise_public_error(
                    status_code=409,
                    code="AVATAR_NOT_ALIVE",
                    message="Avatar is dead",
                    details={"avatar_id": str(avatar_id)},
                )
            applied = apply_hero_patch(world, avatar, patch or {})
            self._state_for_world(world).hero_avatar_id = str(avatar.id)
            return {"avatarId": str(avatar.id), "applied": applied}

        return await self._runtime.run_mutation(_locked)
