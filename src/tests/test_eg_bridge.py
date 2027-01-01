"""Tests for the external-GM bridge commands (`bridge/advance`, `bridge/set-hero`).

Covers the two new command endpoints plus the shapes of the existing endpoints
an external GM calls, as documented in ``Docs/EG_BRIDGE.md``.
"""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from src.classes.core.avatar import Avatar, Gender
from src.classes.core.sect import sects_by_id
from src.classes.core.world import World
from src.classes.age import Age
from src.classes.alignment import Alignment
from src.classes.environment.map import Map
from src.classes.environment.region import CityRegion, NormalRegion
from src.classes.environment.sect_region import SectRegion
from src.classes.environment.tile import TileType
from src.classes.event import Event
from src.classes.hp import HP
from src.classes.items.auxiliary import auxiliaries_by_id
from src.classes.items.magic_stone import MagicStone
from src.classes.items.weapon import weapons_by_id
from src.classes.persona import personas_by_id
from src.classes.root import Root
from src.classes.technique import techniques_by_id
from src.run.data_loader import reload_all_static_data
from src.run.map_presets import list_map_presets
from src.server import main
from src.server.api.public_v1.command import GameStartRequest
from src.server.runtime import GameSessionRuntime, create_default_game_state
from src.server.services.bridge_service import (
    BridgeService,
    build_digest_items,
    event_kind,
)
from src.sim.simulator import Simulator
from src.systems.cultivation import CultivationProgress, Realm
from src.systems.time import Month, Year, create_month_stamp
from src.utils.id_generator import get_avatar_id


MAP_WIDTH = 14
MAP_HEIGHT = 12


def _build_world() -> tuple[World, object]:
    reload_all_static_data()
    game_map = Map(
        width=MAP_WIDTH,
        height=MAP_HEIGHT,
        map_id="bridge-test",
        map_name="bridge-test",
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
    return world, sect


def _make_avatar(
    world,
    name,
    *,
    level=10,
    x=6,
    y=5,
    sect=None,
    alignment=Alignment.RIGHTEOUS,
    stones=50,
    hp_cur=None,
):
    avatar = Avatar(
        world=world,
        name=name,
        id=get_avatar_id(),
        birth_month_stamp=create_month_stamp(Year(80), Month.JANUARY),
        age=Age(20, Realm.Qi_Refinement, innate_max_lifespan=120),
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
    avatar.recalc_effects()
    avatar.hp = HP(avatar.hp.max, avatar.hp.max)
    if hp_cur is not None:
        avatar.hp.cur = hp_cur
    avatar._init_known_regions()
    world.avatar_manager.register_avatar(avatar)
    return avatar


class _BridgeFixture:
    def __init__(self, world, sim, hero, npcs, original_state):
        self.world = world
        self.sim = sim
        self.hero = hero
        self.npcs = npcs
        self.original_state = original_state


@pytest.fixture
def bridge_env():
    original_state = dict(main.game_instance)
    world, sect = _build_world()
    world.runtime = main.runtime
    hero = _make_avatar(world, "Hero", level=10, x=6, y=5, alignment=Alignment.RIGHTEOUS)
    npcs = [
        _make_avatar(world, "NpcSect", level=10, x=11, y=5, sect=sect, alignment=sect.alignment),
        _make_avatar(world, "NpcWild", level=12, x=6, y=3, alignment=Alignment.EVIL),
        _make_avatar(world, "NpcOld", level=8, x=2, y=2, alignment=Alignment.RIGHTEOUS, hp_cur=50),
    ]
    sim = Simulator(world)
    main.game_instance.clear()
    main.game_instance.update(
        {
            **create_default_game_state(),
            "world": world,
            "sim": sim,
            "init_status": "ready",
            "is_paused": True,
            "run_config": {"test_mode": True, "content_locale": "zh-CN"},
        }
    )
    yield _BridgeFixture(world, sim, hero, npcs, original_state)
    main.game_instance.clear()
    main.game_instance.update(original_state)


# -------------------------------------------------------------- bridge advance


def test_bridge_advance_returns_documented_shape(bridge_env):
    with patch(
        "src.utils.llm.client._call_with_requests",
        MagicMock(side_effect=AssertionError("rule mode must not call the LLM provider")),
    ):
        client = TestClient(main.app)
        response = client.post(
            "/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id}
        )
        assert response.status_code == 200
        start_stamp = int(bridge_env.world.month_stamp)

        response = client.post(
            "/api/v1/command/bridge/advance", json={"months": 2}
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["ok"] is True
    data = payload["data"]
    assert set(data.keys()) == {
        "monthStamp",
        "monthsRun",
        "truncated",
        "avatarCount",
        "digest",
        "phenomenon",
        "sects",
        "avatars",
        "hero",
    }
    assert data["monthStamp"] == start_stamp + 2
    assert data["monthsRun"] == 2
    assert data["truncated"] is False
    assert data["avatarCount"] == 4

    assert isinstance(data["digest"], list) and data["digest"]
    first_item = data["digest"][0]
    assert set(first_item.keys()) == {
        "id",
        "monthStamp",
        "kind",
        "textTh",
        "avatarIds",
        "major",
    }
    assert isinstance(first_item["id"], str) and first_item["id"]
    assert isinstance(first_item["monthStamp"], int)
    assert isinstance(first_item["kind"], str) and first_item["kind"] == first_item["kind"].lower()
    assert isinstance(first_item["textTh"], str) and first_item["textTh"]
    assert isinstance(first_item["avatarIds"], list)
    assert isinstance(first_item["major"], bool)
    stamps = [item["monthStamp"] for item in data["digest"]]
    assert stamps == sorted(stamps)
    assert all(start_stamp <= stamp < start_stamp + 2 for stamp in stamps)

    assert data["sects"] and len(data["sects"]) == 1
    sect_payload = data["sects"][0]
    assert set(sect_payload.keys()) == {"id", "nameTh", "orthodoxy", "power", "relation"}
    assert sect_payload["id"] == "1"
    assert isinstance(sect_payload["nameTh"], str) and sect_payload["nameTh"]
    assert sect_payload["orthodoxy"] == "dao"
    assert isinstance(sect_payload["power"], (int, float))
    assert isinstance(sect_payload["relation"], int)
    assert -100 <= sect_payload["relation"] <= 100

    assert len(data["avatars"]) == 4
    by_id = {item["id"]: item for item in data["avatars"]}
    hero_item = by_id[bridge_env.hero.id]
    assert set(hero_item.keys()) == {
        "id",
        "nameTh",
        "realm",
        "stage",
        "level",
        "sectId",
        "isHero",
        "relation",
        "noteTh",
    }
    assert hero_item["isHero"] is True
    assert hero_item["realm"] == "QI_REFINEMENT"
    assert hero_item["stage"] == "EARLY_STAGE"
    assert hero_item["level"] == 10
    assert hero_item["sectId"] is None
    assert hero_item["relation"] == "neutral"
    assert len(hero_item["noteTh"]) <= 160
    assert sum(1 for item in data["avatars"] if item["isHero"]) == 1

    hero = data["hero"]
    assert set(hero.keys()) == {"avatarId", "level", "exp", "hp", "magicStone"}
    assert hero["avatarId"] == bridge_env.hero.id
    assert hero["level"] == bridge_env.hero.cultivation_progress.level
    assert hero["exp"] == bridge_env.hero.cultivation_progress.exp
    assert hero["hp"] == bridge_env.hero.hp.cur
    assert hero["magicStone"] == bridge_env.hero.magic_stone.value

    assert data["phenomenon"] is None or isinstance(data["phenomenon"], str)


def test_bridge_advance_hero_stays_idle_under_roleplay_control(bridge_env):
    client = TestClient(main.app)
    start_resp = client.post(
        "/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id}
    )
    assert start_resp.status_code == 200
    session = main.runtime.get_roleplay_session()
    assert session["status"] == "awaiting_decision"
    assert session["pending_request"] is not None
    assert main.runtime.get("roleplay_auto_paused") is True

    hero_level = bridge_env.hero.cultivation_progress.level
    hero_exp = bridge_env.hero.cultivation_progress.exp
    start_stamp = int(bridge_env.world.month_stamp)

    # The world is paused for the background loop; advance still runs.
    assert main.game_instance["is_paused"] is True
    response = client.post("/api/v1/command/bridge/advance", json={"months": 3})

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["monthStamp"] == start_stamp + 3
    assert data["monthsRun"] == 3

    assert bridge_env.hero.current_action is None
    assert bridge_env.hero.planned_actions == []
    assert bridge_env.hero.cultivation_progress.level == hero_level
    assert bridge_env.hero.cultivation_progress.exp == hero_exp

    session = main.runtime.get_roleplay_session()
    assert session["controlled_avatar_id"] == bridge_env.hero.id
    assert session["pending_request"] is None
    assert session["status"] == "observing"
    assert main.runtime.get("roleplay_auto_paused") is False
    assert main.runtime.get_pause_reason() == "paused"

    # NPCs still acted while the hero slept.
    assert any(item["isHero"] is False for item in data["avatars"])


def test_bridge_advance_truncates_at_24_ticks_and_fast_forwards(bridge_env):
    client = TestClient(main.app)
    client.post("/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id})
    start_stamp = int(bridge_env.world.month_stamp)
    old_avatar = bridge_env.npcs[2]
    assert old_avatar.age.age == 20
    assert old_avatar.hp.cur == 50

    response = client.post("/api/v1/command/bridge/advance", json={"months": 30})

    assert response.status_code == 200
    data = response.json()["data"]
    assert data["monthsRun"] == 24
    assert data["truncated"] is True
    assert data["monthStamp"] == start_stamp + 30
    assert int(bridge_env.world.month_stamp) == start_stamp + 30

    # The 6 skipped months still aged avatars and applied passive recovery.
    assert old_avatar.age.age == 22
    assert old_avatar.hp.cur == 80
    assert old_avatar.hp.max == 100


def test_bridge_advance_not_truncated_at_24(bridge_env):
    client = TestClient(main.app)
    client.post("/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id})
    response = client.post("/api/v1/command/bridge/advance", json={"months": 24})
    data = response.json()["data"]
    assert data["monthsRun"] == 24
    assert data["truncated"] is False


def test_bridge_advance_digest_cursor_moves_per_call(bridge_env):
    client = TestClient(main.app)
    client.post("/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id})

    # An old event from before the first call must not leak into the digest.
    old_event = Event(int(bridge_env.world.month_stamp) - 5, "old event", related_avatars=[bridge_env.hero.id])
    bridge_env.world.event_manager.add_event(old_event)

    first = client.post("/api/v1/command/bridge/advance", json={"months": 1}).json()["data"]
    first_ids = {item["id"] for item in first["digest"]}
    assert first["digest"]
    assert old_event.id not in first_ids

    injected = Event(
        int(bridge_env.world.month_stamp),
        "manual event between advances",
        related_avatars=[bridge_env.hero.id],
    )
    bridge_env.world.event_manager.add_event(injected)

    second = client.post("/api/v1/command/bridge/advance", json={"months": 1}).json()["data"]
    second_ids = {item["id"] for item in second["digest"]}
    assert injected.id in second_ids
    assert first_ids.isdisjoint(second_ids)
    assert old_event.id not in second_ids


def test_bridge_advance_validation_and_state_errors(bridge_env):
    client = TestClient(main.app)
    client.post("/api/v1/command/roleplay/start", json={"avatar_id": bridge_env.hero.id})

    assert client.post("/api/v1/command/bridge/advance", json={"months": 0}).status_code == 422
    assert client.post("/api/v1/command/bridge/advance", json={"months": 121}).status_code == 422
    assert client.post("/api/v1/command/bridge/advance", json={"months": "x"}).status_code == 422
    assert client.post("/api/v1/command/bridge/advance", json={}).status_code == 422

    # No hero avatar available -> clean 409, never a 500.
    main.runtime.clear_roleplay_session()
    response = client.post("/api/v1/command/bridge/advance", json={"months": 1})
    assert response.status_code == 409
    assert response.json()["detail"]["code"] == "HERO_NOT_SET"
    assert response.json()["detail"]["message"]

    # No world -> RUN's WORLD_NOT_READY error envelope.
    main.game_instance["world"] = None
    main.game_instance["sim"] = None
    response = client.post("/api/v1/command/bridge/advance", json={"months": 1})
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "WORLD_NOT_READY"


def test_bridge_advance_uses_set_hero_avatar_as_hero(bridge_env):
    other = bridge_env.npcs[0]
    client = TestClient(main.app)
    set_resp = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": other.id, "patch": {"level": 15}},
    )
    assert set_resp.status_code == 200

    response = client.post("/api/v1/command/bridge/advance", json={"months": 1})
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["hero"]["avatarId"] == other.id
    hero_items = [item for item in data["avatars"] if item["isHero"]]
    assert [item["id"] for item in hero_items] == [other.id]


@pytest.mark.asyncio
async def test_bridge_advance_serialises_through_mutation_entry():
    world, _sect = _build_world()
    hero = _make_avatar(world, "Hero", level=10, x=6, y=5)
    real_sim = Simulator(world)

    started = asyncio.Event()
    release = asyncio.Event()

    class SlowSim:
        def __init__(self, inner):
            self.inner = inner
            self.sect_manager = inner.sect_manager

        async def step(self):
            started.set()
            await release.wait()
            return await self.inner.step()

    state = {
        **create_default_game_state(),
        "world": world,
        "sim": SlowSim(real_sim),
        "init_status": "ready",
        "is_paused": True,
    }
    runtime = GameSessionRuntime(state)
    world.runtime = runtime
    service = BridgeService(runtime=runtime)

    advance_task = asyncio.create_task(service.set_hero(avatar_id=hero.id, patch={"level": 11}))
    assert (await advance_task)["applied"] == ["level"]

    advance_task = asyncio.create_task(service.advance(months=1))
    await asyncio.wait_for(started.wait(), timeout=5)

    other_ran: list[str] = []
    other = asyncio.create_task(runtime.run_mutation(lambda: other_ran.append("other")))
    await asyncio.sleep(0.05)
    assert other_ran == [], "bridge advance must hold the mutation lock while stepping"

    release.set()
    result = await asyncio.wait_for(advance_task, timeout=5)
    await asyncio.wait_for(other, timeout=5)
    assert other_ran == ["other"]
    assert result["monthsRun"] == 1
    assert result["monthStamp"] == int(world.month_stamp)


# ------------------------------------------------------------- bridge set-hero


def test_bridge_set_hero_applies_patch_through_engine_paths(bridge_env):
    reload_all_static_data()
    technique_id = next(iter(techniques_by_id))
    weapon_id = next(iter(weapons_by_id))
    auxiliary_id = next(iter(auxiliaries_by_id))
    persona_id = next(iter(personas_by_id))
    hero = bridge_env.hero
    expected_required = CultivationProgress(35).get_exp_required()
    lifespan = 180

    client = TestClient(main.app)
    response = client.post(
        "/api/v1/command/bridge/set-hero",
        json={
            "avatar_id": hero.id,
            "patch": {
                "level": 35,
                "exp": 20,
                "exp_required": expected_required,
                "hp": 40,
                "max_hp": 260,
                "magic_stone": 321,
                "age": 27,
                "lifespan": lifespan,
                "sect_id": 1,
                "technique_id": technique_id,
                "weapon_id": weapon_id,
                "auxiliary_id": auxiliary_id,
                "persona_ids": [persona_id],
                "race": "human",
                "root": "WATER",
            },
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["ok"] is True
    data = payload["data"]
    assert data["avatarId"] == hero.id
    assert set(data["applied"]) == {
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
    }

    assert hero.cultivation_progress.level == 35
    assert hero.cultivation_progress.realm == Realm.Foundation_Establishment
    assert hero.cultivation_progress.stage.value == "EARLY_STAGE"
    assert hero.cultivation_progress.exp == 20
    assert hero.hp.max == 260
    assert hero.hp.cur == 40
    assert hero.magic_stone.value == 321
    assert int(hero.magic_stone) == 321
    assert hero.age.age == 27
    assert hero.age.max_lifespan == lifespan
    assert hero.sect is not None and hero.sect.id == 1
    assert hero.id in hero.sect.members
    assert hero.technique.id == technique_id
    assert hero.weapon.id == weapon_id
    assert hero.auxiliary.id == auxiliary_id
    assert [persona.id for persona in hero.personas] == [persona_id]
    assert hero.race.id == "human"
    assert hero.root == Root.WATER

    # age patch stays consistent with the world clock for future update_age calls
    assert (int(bridge_env.world.month_stamp) - int(hero.birth_month_stamp)) // 12 == 27


def test_bridge_set_hero_level_only_goes_through_recalc_effects(bridge_env):
    hero = bridge_env.hero
    client = TestClient(main.app)
    response = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"level": 65}},
    )
    assert response.status_code == 200
    assert response.json()["data"]["applied"] == ["level"]

    from src.classes.hp import HP_MAX_BY_REALM

    expected_max = HP_MAX_BY_REALM[Realm.Core_Formation] + int(
        hero.effects.get("extra_max_hp", 0) or 0
    )
    assert hero.cultivation_progress.realm == Realm.Core_Formation
    assert hero.cultivation_progress.stage.value == "EARLY_STAGE"
    assert hero.hp.max == expected_max

    # exp_required mismatch is not echoed as applied (CWS derives it from level)
    response = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"exp_required": 999999}},
    )
    assert response.status_code == 200
    assert response.json()["data"]["applied"] == []


def test_bridge_set_hero_errors_are_clean(bridge_env):
    hero = bridge_env.hero
    client = TestClient(main.app)

    missing = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": "no-such-avatar", "patch": {"level": 5}},
    )
    assert missing.status_code == 404
    assert missing.json()["detail"]["code"] == "AVATAR_NOT_FOUND"

    assert (
        client.post(
            "/api/v1/command/bridge/set-hero",
            json={"avatar_id": hero.id, "patch": {"unknown_key": 1}},
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/v1/command/bridge/set-hero",
            json={"avatar_id": hero.id, "patch": {"level": "abc"}},
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/v1/command/bridge/set-hero",
            json={"avatar_id": hero.id, "patch": {"level": 121}},
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/v1/command/bridge/set-hero", json={"avatar_id": hero.id}
        ).status_code
        == 422
    )

    unknown_sect = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"sect_id": 99999}},
    )
    assert unknown_sect.status_code == 404
    assert unknown_sect.json()["detail"]["code"] == "SECT_NOT_FOUND"

    invalid_root = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"root": "PLASMA"}},
    )
    assert invalid_root.status_code == 400
    assert invalid_root.json()["detail"]["code"] == "INVALID_ROOT"

    invalid_race = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"race": "dragon"}},
    )
    assert invalid_race.status_code == 400
    assert invalid_race.json()["detail"]["code"] == "INVALID_RACE"

    unknown_persona = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"persona_ids": [999999]}},
    )
    assert unknown_persona.status_code == 404
    assert unknown_persona.json()["detail"]["code"] == "PERSONA_NOT_FOUND"

    # no world -> WORLD_NOT_READY, not a 500
    main.game_instance["world"] = None
    main.game_instance["sim"] = None
    no_world = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": hero.id, "patch": {"level": 5}},
    )
    assert no_world.status_code == 503
    assert no_world.json()["detail"]["code"] == "WORLD_NOT_READY"


@pytest.mark.asyncio
async def test_bridge_set_hero_uses_mutation_entry():
    world, _sect = _build_world()
    hero = _make_avatar(world, "Hero", level=10, x=6, y=5)
    runtime = GameSessionRuntime(
        {
            **create_default_game_state(),
            "world": world,
            "sim": Simulator(world),
            "init_status": "ready",
        }
    )
    world.runtime = runtime
    service = BridgeService(runtime=runtime)
    with patch.object(runtime, "run_mutation", wraps=runtime.run_mutation) as spy:
        result = await service.set_hero(avatar_id=hero.id, patch={"magic_stone": 77})
    assert spy.await_count == 1
    assert result == {"avatarId": hero.id, "applied": ["magic_stone"]}
    assert hero.magic_stone.value == 77


def test_bridge_advance_payload_is_thai_in_th_locale():
    """With the locale set to th-TH (as the caller does at start) every Thai
    text field comes out Thai and contains no CJK."""
    import re

    thai_pattern = re.compile(r"[\u0e00-\u0e7f]")
    cjk_pattern = re.compile(r"[\u4e00-\u9fff]")
    original_state = dict(main.game_instance)
    try:
        client = TestClient(main.app)
        settings = client.patch("/api/settings", json={"ui": {"locale": "th-TH"}})
        assert settings.status_code == 200
        assert settings.json()["ui"]["locale"] == "th-TH"

        world, sect = _build_world()
        world.runtime = main.runtime
        hero = _make_avatar(world, "หลิงเสวียน", level=10, x=6, y=5)
        _make_avatar(world, "จู๋เสวียน", level=12, x=6, y=3, alignment=Alignment.EVIL)
        sim = Simulator(world)
        main.game_instance.clear()
        main.game_instance.update(
            {
                **create_default_game_state(),
                "world": world,
                "sim": sim,
                "init_status": "ready",
                "is_paused": True,
                "run_config": {"test_mode": True, "content_locale": "th-TH"},
            }
        )
        client.post("/api/v1/command/roleplay/start", json={"avatar_id": hero.id})
        response = client.post("/api/v1/command/bridge/advance", json={"months": 2})
        assert response.status_code == 200
        data = response.json()["data"]

        assert data["digest"]
        assert any(thai_pattern.search(item["textTh"]) for item in data["digest"])
        for item in data["digest"]:
            assert not cjk_pattern.search(item["textTh"]), item["textTh"]
        assert data["sects"]
        for sect_item in data["sects"]:
            assert thai_pattern.search(sect_item["nameTh"])
            assert not cjk_pattern.search(sect_item["nameTh"])
        for avatar_item in data["avatars"]:
            assert not cjk_pattern.search(avatar_item["nameTh"])
            assert not cjk_pattern.search(avatar_item["noteTh"])
        assert any(thai_pattern.search(item["noteTh"]) for item in data["avatars"])
    finally:
        main.game_instance.clear()
        main.game_instance.update(original_state)


# ------------------------------------------------------- digest builder units


def test_build_digest_items_caps_and_drops_oldest():
    events = [
        SimpleNamespace(
            id=f"e{index}",
            month_stamp=100 + index,
            content=f"event {index}",
            related_avatars=["a", "b"],
            is_major=False,
            is_story=False,
            event_type="",
            render_key=None,
            related_sects=None,
        )
        for index in range(45)
    ]
    items = build_digest_items(events)
    assert len(items) == 40
    assert items[0]["id"] == "e5"
    assert items[-1]["id"] == "e44"
    assert items[0]["kind"] == "minor"
    assert items[0]["avatarIds"] == ["a", "b"]
    assert items[0]["major"] is False


def test_event_kind_is_snake_case_category():
    assert event_kind(SimpleNamespace(event_type="death", render_key=None, is_story=False, related_sects=None, is_major=True)) == "death"
    assert event_kind(SimpleNamespace(event_type="", render_key="nickname_awarded", is_story=False, related_sects=None, is_major=True)) == "nickname_awarded"
    assert event_kind(SimpleNamespace(event_type="", render_key=None, is_story=True, related_sects=None, is_major=True)) == "story"
    assert event_kind(SimpleNamespace(event_type="", render_key=None, is_story=False, related_sects=[1], is_major=False)) == "sect"
    assert event_kind(SimpleNamespace(event_type="", render_key=None, is_story=False, related_sects=None, is_major=True)) == "major"
    assert event_kind(SimpleNamespace(event_type="", render_key=None, is_story=False, related_sects=None, is_major=False)) == "minor"


# ------------------------------------------- existing endpoints (doc contract)


def test_existing_endpoints_documented_shapes(bridge_env):
    client = TestClient(main.app)

    health = client.get("/api/health")
    assert health.status_code == 200
    health_payload = health.json()
    assert health_payload["ok"] is True
    assert health_payload["status"] == "ready"
    assert "version" in health_payload

    status = client.get("/api/v1/query/runtime/status")
    assert status.status_code == 200
    status_payload = status.json()
    assert status_payload["ok"] is True
    assert status_payload["data"]["status"] == "ready"
    for key in ("phase", "phase_name", "progress", "is_paused", "pause_reason", "roleplay"):
        assert key in status_payload["data"]

    settings = client.patch("/api/settings", json={"ui": {"locale": "th-TH"}})
    assert settings.status_code == 200
    assert settings.json()["ui"]["locale"] == "th-TH"
    # restore the global language for the rest of the suite
    client.patch("/api/settings", json={"ui": {"locale": "zh-CN"}})

    # avatar/create (all documented fields accepted) -> avatar_id + avatar
    create = client.post(
        "/api/v1/command/avatar/create",
        json={
            "surname": "หลิง",
            "given_name": "เสวียน",
            "gender": "male",
            "age": 18,
            "level": 5,
            "sect_id": 1,
            "race": "human",
            "alignment": "RIGHTEOUS",
            "relations": [],
        },
    )
    assert create.status_code == 200
    created = create.json()
    assert created["ok"] is True
    avatar_id = created["data"]["avatar_id"]
    assert created["data"]["avatar"]["id"] == avatar_id
    assert created["data"]["avatar"]["realm"] == "QI_REFINEMENT"

    # roleplay/start on the created avatar
    roleplay = client.post("/api/v1/command/roleplay/start", json={"avatar_id": avatar_id})
    assert roleplay.status_code == 200
    roleplay_data = roleplay.json()["data"]
    assert roleplay_data["controlled_avatar_id"] == avatar_id
    assert roleplay_data["status"] == "awaiting_decision"
    assert roleplay_data["pending_request"]["request_id"]
    assert roleplay_data["pending_request"]["avatar_id"] == avatar_id

    # bridge/set-hero registers the hero and echoes applied keys
    set_hero = client.post(
        "/api/v1/command/bridge/set-hero",
        json={"avatar_id": avatar_id, "patch": {"magic_stone": 12}},
    )
    assert set_hero.status_code == 200
    assert set_hero.json() == {
        "ok": True,
        "data": {"avatarId": avatar_id, "applied": ["magic_stone"]},
    }

    # game/save with a hyphenated custom_name -> filename -> game/load
    save_resp = client.post(
        "/api/v1/command/game/save", json={"custom_name": "eg-42"}
    )
    assert save_resp.status_code == 200
    save_data = save_resp.json()["data"]
    assert save_data["status"] == "ok"
    assert save_data["filename"].startswith("eg_42_")
    assert save_data["filename"].endswith(".json")

    load_resp = client.post(
        "/api/v1/command/game/load", json={"filename": save_data["filename"]}
    )
    assert load_resp.status_code == 200
    load_data = load_resp.json()["data"]
    assert load_data["status"] == "ok"
    assert isinstance(load_data["message"], str)


def test_game_start_accepts_external_alias_fields():
    request = GameStartRequest(
        test_mode=True,
        content_locale="th-TH",
        avatar_count=9,
        sect_count=14,
        map="classic",
    )
    assert request.test_mode is True
    assert request.content_locale == "th-TH"
    assert request.init_npc_num == 9
    assert request.sect_num == 14
    assert request.map_id == "classic"
    dumped = request.model_dump()
    assert "avatar_count" not in dumped and "sect_count" not in dumped and "map" not in dumped

    # canonical names keep working unchanged
    canonical = GameStartRequest(
        test_mode=True, init_npc_num=4, sect_num=2, map_id="classic"
    )
    assert canonical.init_npc_num == 4 and canonical.sect_num == 2 and canonical.map_id == "classic"

    valid_maps = {preset.id for preset in list_map_presets()}
    assert {"classic", "island_seas", "mountain_frontier"} <= valid_maps
