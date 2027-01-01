"""Tests for the deterministic rule brain used in rule-based test mode."""

from __future__ import annotations

import random
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from src.classes.action.param_options import build_param_options
from src.classes.action.registry import ActionRegistry
from src.classes.action.sect_mission import SectMission
from src.classes.actions import get_action_infos
from src.classes.age import Age
from src.classes.ai import llm_ai
from src.classes.ai_rule import RuleBrain, rule_brain
from src.classes.alignment import Alignment
from src.classes.core.avatar import Avatar, Gender
from src.classes.core.sect import sects_by_id
from src.classes.core.world import World
from src.classes.environment.map import Map
from src.classes.environment.region import CityRegion, NormalRegion
from src.classes.environment.sect_region import SectRegion
from src.classes.environment.tile import TileType
from src.classes.hp import HP
from src.classes.items.magic_stone import MagicStone
from src.classes.root import Root
from src.run.data_loader import reload_all_static_data
from src.sim.avatar_init import make_avatars
from src.sim.simulator import Simulator
from src.sim.simulator_engine.phases.actions import get_decision_ai
from src.systems.cultivation import CultivationProgress, Realm
from src.systems.time import Month, Year, create_month_stamp
from src.utils.id_generator import get_avatar_id
from src.utils.llm.runtime_mode import llm_test_mode_scope
from src.utils.params import filter_kwargs_for_callable


MAP_WIDTH = 14
MAP_HEIGHT = 12


@pytest.fixture
def rule_world():
    """Small world with a city, a resource region and a sect headquarters."""
    reload_all_static_data()
    game_map = Map(
        width=MAP_WIDTH,
        height=MAP_HEIGHT,
        map_id="rule-test",
        map_name="rule-test",
        preset_version=1,
    )
    city = CityRegion(
        id=301,
        name="TestCity",
        desc="city",
        sell_item_ids=[],
        population=80.0,
        population_capacity=120.0,
    )
    wilds = NormalRegion(
        id=101,
        name="TestWilds",
        desc="wilds",
        animal_ids=[],
        plant_ids=[1],
        lode_ids=[1],
    )
    sect = sects_by_id[1]
    sect_region = SectRegion(
        id=401,
        name="TestSectHQ",
        desc="hq",
        sect_name=sect.name,
        sect_id=sect.id,
    )
    city.cors = [(x, y) for x in range(0, 4) for y in range(MAP_HEIGHT)]
    wilds.cors = [(x, y) for x in range(4, 9) for y in range(MAP_HEIGHT)]
    sect_region.cors = [(x, y) for x in range(9, MAP_WIDTH) for y in range(MAP_HEIGHT)]
    game_map.regions[city.id] = city
    game_map.regions[wilds.id] = wilds
    game_map.regions[sect_region.id] = sect_region
    game_map.normal_regions[wilds.id] = wilds
    game_map.city_regions[city.id] = city
    game_map.update_sect_regions()
    for x in range(MAP_WIDTH):
        for y in range(MAP_HEIGHT):
            if x < 4:
                tile_type, region = TileType.CITY, city
            elif x < 9:
                tile_type, region = TileType.PLAIN, wilds
            else:
                tile_type, region = TileType.SECT, sect_region
            game_map.create_tile(x, y, tile_type)
            game_map.get_tile(x, y).region = region

    world = World(
        map=game_map,
        month_stamp=create_month_stamp(Year(100), Month.JANUARY),
    )
    world.start_year = 100
    world.existed_sects = [sect]
    world.sect_context.from_existed_sects([sect])
    world.run_config_snapshot = {
        "test_mode": True,
        "npc_awakening_rate_per_month": 0.0,
    }
    return world


def _make_avatar(
    world,
    name,
    *,
    level=10,
    x=6,
    y=6,
    sect=None,
    alignment=Alignment.RIGHTEOUS,
    stones=50,
    hp_cur=None,
    materials_count=0,
):
    avatar = Avatar(
        world=world,
        name=name,
        id=get_avatar_id(),
        birth_month_stamp=create_month_stamp(Year(80), Month.JANUARY),
        age=Age(20, Realm.Qi_Refinement, innate_max_lifespan=200),
        gender=Gender.MALE,
        pos_x=x,
        pos_y=y,
        root=Root.GOLD,
        personas=[],
        alignment=alignment,
    )
    avatar.personas = []
    avatar.technique = None
    avatar.cultivation_progress = CultivationProgress(level)
    avatar.magic_stone = MagicStone(stones)
    if sect is not None:
        avatar.sect = sect
        sect.add_member(avatar)
        avatar.alignment = alignment if alignment is not None else sect.alignment
    if materials_count:
        lode_material = game_material_for_tests()
        if lode_material is not None:
            avatar.materials[lode_material] = materials_count
    avatar.recalc_effects()
    avatar.hp = HP(avatar.hp.max, avatar.hp.max)
    if hp_cur is not None:
        avatar.hp.cur = hp_cur
    avatar._init_known_regions()
    world.avatar_manager.register_avatar(avatar)
    return avatar


def game_material_for_tests():
    from src.classes.material import materials_by_id

    return materials_by_id.get(101)


def _assert_plan_legal(world, avatar, plan):
    assert plan, f"{avatar.name} must receive a non-empty plan"
    assert 1 <= len(plan) <= 3, f"{avatar.name} chain length must be 1..3: {plan}"
    infos = get_action_infos(avatar)
    for index, (name, params) in enumerate(plan):
        assert name in infos, f"{name} is not in the legal action infos of {avatar.name}"
        action_cls = ActionRegistry.get(name)
        action = action_cls(avatar, world)
        assert action.can_possibly_start() is True
        options = build_param_options(action_cls, avatar)
        for param_name, value in (params or {}).items():
            allowed = [option.get("value") for option in options.get(param_name, [])]
            assert value in allowed, (
                f"{name}.{param_name}={value!r} is not one of the legal param_options {allowed!r}"
            )
        if index == 0:
            filtered = filter_kwargs_for_callable(action.can_start, params)
            can_start, reason = action.can_start(**filtered)
            assert can_start, f"{name} must be startable now: {reason}"


# --------------------------------------------------------------------- policy


def test_low_hp_chooses_self_heal_then_rest(rule_world):
    avatar = _make_avatar(rule_world, "Wounded", hp_cur=10)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "SelfHeal"


def test_low_hp_falls_back_to_rest_when_hp_is_full(rule_world):
    # Rest is the always-available fallback when no other branch can start (here: level 120 cap).
    avatar = _make_avatar(rule_world, "Capped", level=120)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "Rest"


def test_bottleneck_chooses_breakthrough_and_respects_cooldown(rule_world):
    avatar = _make_avatar(rule_world, "AtBottleneck", level=30)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "Breakthrough"

    avatar._action_cd_last_months["Breakthrough"] = int(rule_world.month_stamp) - 1
    cooled = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, cooled)
    assert "Breakthrough" not in [name for name, _params in cooled]


def test_sect_member_at_headquarters_takes_sect_mission(rule_world):
    sect = sects_by_id[1]
    avatar = _make_avatar(rule_world, "Disciple", level=10, x=11, y=5, sect=sect)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "SectMission"


def test_sect_member_away_from_headquarters_moves_there_first(rule_world):
    sect = sects_by_id[1]
    avatar = _make_avatar(rule_world, "Traveller", level=10, x=6, y=5, sect=sect)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0] == ("MoveToRegion", {"region": "TestSectHQ"})
    assert plan[1] == ("SectMission", {})


def test_low_stones_gathers_or_mines_here(rule_world):
    avatar = _make_avatar(rule_world, "Poor", level=10, x=6, y=5, stones=10)
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] in {"Plant", "Mine", "Harvest"}


def test_low_stones_in_city_sells_materials(rule_world):
    avatar = _make_avatar(
        rule_world,
        "Seller",
        level=10,
        x=2,
        y=2,
        stones=10,
        materials_count=4,
    )
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "Sell"
    assert plan[0][1]["target_name"]


def test_materials_trigger_refine_with_legal_realm_option(rule_world):
    avatar = _make_avatar(
        rule_world,
        "Alchemist",
        level=10,
        x=6,
        y=5,
        materials_count=6,
    )
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == "Refine"
    assert plan[0][1]["target_realm"]


@pytest.mark.parametrize(
    ("sect_id", "orthodoxy_id", "expected_action"),
    [
        (3, "dao", "Respire"),
        (7, "buddhism", "Meditate"),
        (12, "wu", "Temper"),
        (13, "confucianism", "Educate"),
        (None, "sanxiu", "Respire"),
    ],
)
def test_cultivate_action_follows_orthodoxy(
    rule_world, sect_id, orthodoxy_id, expected_action
):
    # Sects whose HQ is not on the test map: the sect-mission branch cannot start,
    # so the orthodoxy's cultivate action is the primary choice.
    sect = sects_by_id[sect_id] if sect_id is not None else None
    if sect is not None:
        assert sect.orthodoxy_id == orthodoxy_id
    # Place in the city so Educate can start for confucian avatars.
    avatar = _make_avatar(
        rule_world,
        f"Orthodoxy_{orthodoxy_id}",
        level=10,
        x=2,
        y=2,
        sect=sect,
        alignment=sect.alignment if sect is not None else Alignment.RIGHTEOUS,
    )
    assert (avatar.orthodoxy.id if avatar.orthodoxy else None) == orthodoxy_id
    plan = RuleBrain().plan_for_avatar(rule_world, avatar)
    _assert_plan_legal(rule_world, avatar, plan)
    assert plan[0][0] == expected_action


def test_alignment_flavour_adds_city_action(rule_world):
    evil = _make_avatar(
        rule_world, "Villain", level=10, x=2, y=2, alignment=Alignment.EVIL
    )
    plan = RuleBrain().plan_for_avatar(rule_world, evil)
    _assert_plan_legal(rule_world, evil, plan)
    assert "PlunderPeople" in [name for name, _params in plan]

    righteous = _make_avatar(
        rule_world, "Hero", level=10, x=2, y=2, alignment=Alignment.RIGHTEOUS, stones=100
    )
    plan = RuleBrain().plan_for_avatar(rule_world, righteous)
    _assert_plan_legal(rule_world, righteous, plan)
    assert "HelpPeople" in [name for name, _params in plan]


def test_plan_is_deterministic_for_same_seed(rule_world):
    avatar = _make_avatar(rule_world, "Stable", level=10, x=6, y=5, stones=10)
    second_avatar = _make_avatar(rule_world, "Other", level=12, x=2, y=2)
    brain = RuleBrain()

    # Same (avatar.id, month_stamp) -> same plan, regardless of other avatars and
    # of the global random state (the seed is hash((avatar.id, month_stamp))).
    first = brain.plan_for_avatar(rule_world, avatar)
    random.seed(123456)
    second = RuleBrain().plan_for_avatar(rule_world, avatar)
    third = RuleBrain().plan_for_avatar(rule_world, avatar)

    assert first == second == third
    assert second_avatar.id != avatar.id


def test_rule_mode_selects_rule_brain_and_keeps_llm_ai_for_normal_worlds(rule_world):
    from src.sim.simulator_engine.phases import actions as actions_phase

    assert get_decision_ai(rule_world) is rule_brain

    rule_world.run_config_snapshot = {"test_mode": False}
    # conftest patches actions.llm_ai with a mock; the selection must return that slot.
    assert get_decision_ai(rule_world) is actions_phase.llm_ai
    assert isinstance(rule_brain, RuleBrain)
    assert get_decision_ai(rule_world) is not llm_ai or actions_phase.llm_ai is llm_ai


@pytest.mark.asyncio
async def test_phase_decide_actions_uses_rule_brain_without_llm(rule_world):
    from src.sim.simulator_engine.phases.actions import phase_decide_actions

    avatar = _make_avatar(rule_world, "Quiet", level=10, x=6, y=5)
    with patch(
        "src.classes.ai.call_llm_with_task_name", new_callable=AsyncMock
    ) as mock_llm:
        await phase_decide_actions(rule_world, [avatar])

    mock_llm.assert_not_awaited()
    assert avatar.has_plans() or avatar.current_action is not None
    planned = [(plan.action_name, plan.params) for plan in avatar.planned_actions]
    if avatar.current_action is not None:
        planned.insert(
            0,
            (
                avatar.current_action.action.__class__.__name__,
                avatar.current_action.params,
            ),
        )
    assert planned


# ---------------------------------------------------------------- 120-tick run


class _SpyRuleBrain(RuleBrain):
    def __init__(self):
        self.ticks: list[list[tuple[Avatar, list[tuple[str, dict]]]]] = []
        self.violations: list[str] = []

    async def _decide(self, world, avatars_to_decide):
        results = await super()._decide(world, avatars_to_decide)
        recorded = []
        for avatar in avatars_to_decide:
            entries = results.get(avatar)
            plan = list(entries[0]) if entries else []
            recorded.append((avatar, plan))
            try:
                # Decision-time state: commit/execute have not run yet.
                _assert_plan_legal(world, avatar, plan)
            except AssertionError as exc:
                self.violations.append(f"{avatar.name}: {exc}")
        self.ticks.append(recorded)
        return results


@pytest.mark.asyncio
async def test_rule_mode_120_ticks_every_idle_avatar_gets_a_legal_plan(rule_world):
    sect = sects_by_id[1]
    avatars = [
        _make_avatar(rule_world, "A_Bottleneck", level=30, x=5, y=5, alignment=Alignment.RIGHTEOUS),
        _make_avatar(rule_world, "B_Disciple", level=5, x=11, y=5, sect=sect, alignment=sect.alignment),
        _make_avatar(rule_world, "C_Resident", level=12, x=6, y=3, alignment=Alignment.EVIL),
        _make_avatar(rule_world, "D_City", level=20, x=2, y=2, alignment=Alignment.RIGHTEOUS),
        _make_avatar(rule_world, "E_Wanderer", level=40, x=7, y=7, sect=sect, alignment=sect.alignment),
        _make_avatar(rule_world, "F_Poor", level=2, x=4, y=10, stones=10, alignment=Alignment.NEUTRAL),
    ]
    initial = {
        avatar: (
            avatar.cultivation_progress.level,
            avatar.cultivation_progress.exp,
            avatar.magic_stone.value,
        )
        for avatar in avatars
    }

    spy = _SpyRuleBrain()
    sim = Simulator(rule_world)
    breakthrough_starts: list[str] = []
    mission_starts: list[str] = []

    original_breakthrough_start = ActionRegistry.get("Breakthrough").start

    def spy_breakthrough_start(self, *args, **kwargs):
        breakthrough_starts.append(self.avatar.id)
        return original_breakthrough_start(self, *args, **kwargs)

    original_mission_start = SectMission.start

    def spy_mission_start(self, *args, **kwargs):
        event = original_mission_start(self, *args, **kwargs)
        mission_starts.append(self.avatar.id)
        return event

    provider = MagicMock(side_effect=AssertionError("rule mode must never call the LLM provider"))
    with patch("src.sim.simulator_engine.phases.actions.rule_brain", spy), \
         patch.object(ActionRegistry.get("Breakthrough"), "start", spy_breakthrough_start), \
         patch.object(SectMission, "start", spy_mission_start), \
         patch("src.utils.llm.client._call_with_requests", provider), \
         llm_test_mode_scope(True):
        for _tick in range(120):
            start_idle = [
                avatar
                for avatar in rule_world.avatar_manager.get_living_avatars()
                if avatar.current_action is None and not avatar.has_plans()
            ]
            tick_calls_before = len(spy.ticks)
            await sim.step()
            tick_plans = spy.ticks[-1] if len(spy.ticks) > tick_calls_before else []
            decided_ids = {avatar.id for avatar, _plan in tick_plans}

            for avatar in start_idle:
                if avatar.is_dead:
                    continue
                engaged = (
                    avatar.id in decided_ids
                    or avatar.current_action is not None
                    or avatar.has_plans()
                )
                assert engaged, (
                    f"{avatar.name} was idle at tick start but neither decided nor engaged"
                )

    assert spy.violations == []
    assert spy.ticks, "RuleBrain should have been asked for plans during the run"
    assert provider.call_count == 0

    exp_gained = any(
        avatar.cultivation_progress.level > initial[avatar][0]
        or avatar.cultivation_progress.exp > initial[avatar][1]
        for avatar in avatars
    )
    stones_gained = any(
        avatar.magic_stone.value > initial[avatar][2] for avatar in avatars
    )
    bottleneck_progress = any(
        initial[avatar][0] % 30 == 0
        and initial[avatar][0] > 0
        and avatar.cultivation_progress.level > initial[avatar][0]
        for avatar in avatars
    )
    assert exp_gained, "at least one NPC should gain exp over 120 ticks"
    assert stones_gained, "at least one NPC should gain spirit stones over 120 ticks"
    assert breakthrough_starts or mission_starts, (
        "at least one NPC should break through or take a sect mission over 120 ticks"
    )
    assert bottleneck_progress or mission_starts, (
        "a bottleneck NPC should break through (or a mission should be taken)"
    )


@pytest.mark.asyncio
async def test_generated_random_avatars_all_get_legal_plans(rule_world):
    """The brain handles real generated avatars (random realms, sects, alignments)."""
    random.seed(7)
    generated = make_avatars(
        rule_world,
        count=8,
        current_month_stamp=rule_world.month_stamp,
        existed_sects=list(rule_world.existed_sects),
    )
    rule_world.avatar_manager.avatars.update(generated)
    brain = RuleBrain()
    with patch(
        "src.utils.llm.client._call_with_requests",
        MagicMock(side_effect=AssertionError("rule mode must never call the LLM provider")),
    ), llm_test_mode_scope(True):
        for avatar in generated.values():
            if avatar.is_dead:
                continue
            plan = brain.plan_for_avatar(rule_world, avatar)
            _assert_plan_legal(rule_world, avatar, plan)
