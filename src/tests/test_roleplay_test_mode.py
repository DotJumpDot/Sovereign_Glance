"""Rule mode (``RunConfig.test_mode``) must give the roleplay LLM endpoints a
clean ``TEST_MODE_LLM_UNAVAILABLE`` error instead of an HTTP 500 (Doc 10 §7.4)
and must not fabricate replies/summaries or mutate runtime state."""

from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from src.classes.age import Age
from src.classes.alignment import Alignment
from src.classes.core.avatar import Avatar, Gender
from src.classes.core.world import World
from src.classes.environment.map import Map
from src.classes.environment.tile import TileType
from src.classes.root import Root
from src.server import main
from src.server.services.roleplay_conversation_service import (
    generate_roleplay_conversation_reply,
    summarize_roleplay_conversation,
)
from src.systems.cultivation import Realm
from src.systems.time import Month, Year, create_month_stamp
from src.utils.id_generator import get_avatar_id
from src.utils.llm.runtime_mode import llm_test_mode_scope
from src.utils.llm.test_mode_fallbacks import TestModeLLMUnavailable


def _reset_state():
    original = dict(main.game_instance)
    main.game_instance.clear()
    main.game_instance.update(
        {
            "world": None,
            "sim": None,
            "is_paused": True,
            "roleplay_auto_paused": False,
            "init_status": "idle",
            "init_phase": 0,
            "init_phase_name": "",
            "init_progress": 0,
            "init_start_time": None,
            "init_error": None,
            "run_config": None,
            "current_save_path": None,
            "llm_check_failed": False,
            "llm_error_message": "",
            "roleplay_session": {
                "controlled_avatar_id": None,
                "status": "inactive",
                "pending_request": None,
                "last_prompt_context": None,
                "conversation_session": None,
                "interaction_history": [],
            },
        }
    )
    return original


def _create_test_map():
    game_map = Map(width=5, height=5)
    for x in range(5):
        for y in range(5):
            game_map.create_tile(x, y, TileType.PLAIN)
    return game_map


def _make_avatar(world, name="V1Target") -> Avatar:
    avatar = Avatar(
        world=world,
        name=name,
        id=get_avatar_id(),
        birth_month_stamp=create_month_stamp(Year(2000), Month.JANUARY),
        age=Age(20, Realm.Qi_Refinement, innate_max_lifespan=80),
        gender=Gender.MALE,
        pos_x=0,
        pos_y=0,
        root=Root.GOLD,
        personas=[],
        alignment=Alignment.RIGHTEOUS,
    )
    avatar.personas = []
    avatar.technique = None
    avatar.weapon = None
    avatar.auxiliary = None
    avatar.recalc_effects()
    world.avatar_manager.register_avatar(avatar)
    return avatar


def _setup_world(*, test_mode: bool):
    world = World(map=_create_test_map(), month_stamp=create_month_stamp(Year(100), Month.JANUARY))
    world.run_config_snapshot = {"test_mode": bool(test_mode), "npc_awakening_rate_per_month": 0.0}
    world.runtime = main.runtime
    avatar = _make_avatar(world)
    target = _make_avatar(world, "ConversationTarget")
    main.game_instance["world"] = world
    main.game_instance["sim"] = main.Simulator(world)
    main.game_instance["is_paused"] = True
    return world, avatar, target


def _seed_conversing_session(avatar, target, request_id="conversation-test-1"):
    session = main.runtime.get_roleplay_session()
    session["controlled_avatar_id"] = avatar.id
    session["status"] = "conversing"
    session["pending_request"] = {
        "request_id": request_id,
        "type": "conversation",
        "avatar_id": avatar.id,
        "target_avatar_id": target.id,
        "title": "对话中",
        "description": "等待发言",
        "messages": [],
        "can_end": True,
    }
    session["conversation_session"] = {
        "session_id": request_id,
        "request_id": request_id,
        "avatar_id": avatar.id,
        "target_avatar_id": target.id,
        "initiator_avatar_id": avatar.id,
        "status": "awaiting_player",
        "messages": [],
        "started_at": 1.0,
        "last_summary": None,
        "last_ai_thinking": "",
    }
    session["interaction_history"] = []
    main.runtime.set_roleplay_auto_paused(True)


def test_submit_decision_in_rule_mode_returns_test_mode_error():
    original = _reset_state()
    try:
        _world, avatar, _target = _setup_world(test_mode=True)
        client = TestClient(main.app)
        start = client.post("/api/v1/command/roleplay/start", json={"avatar_id": avatar.id})
        request_id = start.json()["data"]["pending_request"]["request_id"]

        with patch(
            "src.server.services.roleplay_service.call_llm_with_task_name",
            new_callable=AsyncMock,
        ) as mock_llm, patch(
            "src.utils.llm.client._call_with_requests",
            MagicMock(side_effect=AssertionError("rule mode must not call the LLM provider")),
        ):
            response = client.post(
                "/api/v1/command/roleplay/submit-decision",
                json={
                    "avatar_id": avatar.id,
                    "request_id": request_id,
                    "command_text": "先调息恢复一下",
                },
            )

        assert response.status_code == 400
        detail = response.json()["detail"]
        assert detail["code"] == "TEST_MODE_LLM_UNAVAILABLE"
        assert detail["details"]["feature"] == "roleplay_decision"
        mock_llm.assert_not_awaited()

        # Runtime state stays consistent: still waiting for the player, nothing
        # appended, still auto-paused, no plan loaded.
        session = main.runtime.get_roleplay_session()
        assert session["status"] == "awaiting_decision"
        assert session["pending_request"]["request_id"] == request_id
        assert session["interaction_history"] == []
        assert main.runtime.get("roleplay_auto_paused") is True
        assert avatar.planned_actions == []
        assert avatar.current_action is None
    finally:
        main.game_instance.clear()
        main.game_instance.update(original)


def test_submit_decision_in_normal_mode_still_works():
    original = _reset_state()
    try:
        _world, avatar, _target = _setup_world(test_mode=False)
        client = TestClient(main.app)
        start = client.post("/api/v1/command/roleplay/start", json={"avatar_id": avatar.id})
        request_id = start.json()["data"]["pending_request"]["request_id"]

        with patch(
            "src.server.services.roleplay_service.call_llm_with_task_name",
            new_callable=AsyncMock,
        ) as mock_llm:
            mock_llm.return_value = {
                avatar.name: {
                    "avatar_thinking": "先调息。",
                    "current_emotion": "emotion_calm",
                    "short_term_objective": "恢复状态",
                    "action_name_params_pairs": [["Respire", {}]],
                }
            }
            response = client.post(
                "/api/v1/command/roleplay/submit-decision",
                json={
                    "avatar_id": avatar.id,
                    "request_id": request_id,
                    "command_text": "先调息恢复一下",
                },
            )

        assert response.status_code == 200
        assert response.json()["data"]["planned_action_count"] == 1
        mock_llm.assert_awaited_once()
        assert main.runtime.get_roleplay_session()["status"] == "observing"
    finally:
        main.game_instance.clear()
        main.game_instance.update(original)


def test_conversation_send_in_rule_mode_returns_test_mode_error():
    original = _reset_state()
    try:
        world, avatar, target = _setup_world(test_mode=True)
        _seed_conversing_session(avatar, target)
        event_count_before = world.event_manager.count()
        client = TestClient(main.app)

        with patch(
            "src.server.services.roleplay_service.call_llm_with_task_name",
            new_callable=AsyncMock,
        ) as mock_llm, patch(
            "src.utils.llm.client._call_with_requests",
            MagicMock(side_effect=AssertionError("rule mode must not call the LLM provider")),
        ):
            response = client.post(
                "/api/v1/command/roleplay/conversation/send",
                json={
                    "avatar_id": avatar.id,
                    "request_id": "conversation-test-1",
                    "message": "我想与你聊聊。",
                },
            )

        assert response.status_code == 400
        detail = response.json()["detail"]
        assert detail["code"] == "TEST_MODE_LLM_UNAVAILABLE"
        assert detail["details"]["feature"] == "roleplay_conversation_turn"
        mock_llm.assert_not_awaited()

        session = main.runtime.get_roleplay_session()
        assert session["status"] == "conversing"
        assert session["pending_request"]["request_id"] == "conversation-test-1"
        assert session["conversation_session"]["messages"] == []
        assert session["interaction_history"] == []
        assert main.runtime.get("roleplay_auto_paused") is True
        assert world.event_manager.count() == event_count_before
    finally:
        main.game_instance.clear()
        main.game_instance.update(original)


def test_conversation_end_in_rule_mode_returns_test_mode_error():
    original = _reset_state()
    try:
        _world, avatar, target = _setup_world(test_mode=True)
        _seed_conversing_session(avatar, target)
        client = TestClient(main.app)

        with patch(
            "src.server.services.roleplay_service.call_llm_with_task_name",
            new_callable=AsyncMock,
        ) as mock_llm, patch(
            "src.utils.llm.client._call_with_requests",
            MagicMock(side_effect=AssertionError("rule mode must not call the LLM provider")),
        ):
            response = client.post(
                "/api/v1/command/roleplay/conversation/end",
                json={
                    "avatar_id": avatar.id,
                    "request_id": "conversation-test-1",
                },
            )

        assert response.status_code == 400
        detail = response.json()["detail"]
        assert detail["code"] == "TEST_MODE_LLM_UNAVAILABLE"
        assert detail["details"]["feature"] == "roleplay_conversation_summary"
        mock_llm.assert_not_awaited()

        session = main.runtime.get_roleplay_session()
        assert session["status"] == "conversing"
        assert session["pending_request"]["request_id"] == "conversation-test-1"
        assert session["conversation_session"]["status"] == "awaiting_player"
        assert main.runtime.get("roleplay_auto_paused") is True
    finally:
        main.game_instance.clear()
        main.game_instance.update(original)


@pytest.mark.asyncio
async def test_conversation_service_never_fabricates_text_in_test_mode():
    game_map = _create_test_map()
    world = World(map=game_map, month_stamp=create_month_stamp(Year(100), Month.JANUARY))
    avatar = _make_avatar(world, "Speaker")
    target = _make_avatar(world, "Target")
    messages = [
        {"role": "player", "speaker_name": avatar.name, "content": "สวัสดี"},
    ]

    with llm_test_mode_scope(True):
        with pytest.raises(TestModeLLMUnavailable):
            await generate_roleplay_conversation_reply(
                avatar=avatar, target_avatar=target, messages=messages
            )
        with pytest.raises(TestModeLLMUnavailable):
            await summarize_roleplay_conversation(
                avatar=avatar, target_avatar=target, messages=messages
            )

    # Outside test mode the existing fallback path is unchanged.
    with patch(
        "src.server.services.roleplay_conversation_service.call_llm_with_task_name",
        new_callable=AsyncMock,
        side_effect=RuntimeError("provider down"),
    ):
        reply = await generate_roleplay_conversation_reply(
            avatar=avatar, target_avatar=target, messages=messages
        )
        summary = await summarize_roleplay_conversation(
            avatar=avatar, target_avatar=target, messages=messages
        )
    assert reply["reply_content"]
    assert summary["summary"]
