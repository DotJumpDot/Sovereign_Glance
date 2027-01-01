from __future__ import annotations

from typing import Callable, Literal, Optional, Any

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, model_validator

from src.config import RunConfig
from src.server.services.public_api_contract import ok_response


class GameStartRequest(RunConfig):
    """RunConfig with the external-GM snake_case aliases accepted on input.

    The companion sends ``avatar_count`` / ``sect_count`` / ``map``; the CWS
    own UI sends ``init_npc_num`` / ``sect_num`` / ``map_id``.  Both spellings
    are normalized to the RunConfig fields before validation, so the dumped
    run config keeps its canonical shape.
    """

    @model_validator(mode="before")
    @classmethod
    def _accept_external_aliases(cls, data):
        aliases = {
            "avatar_count": "init_npc_num",
            "sect_count": "sect_num",
            "map": "map_id",
        }
        if isinstance(data, dict):
            normalized = dict(data)
            for alias, field_name in aliases.items():
                if alias in normalized:
                    if field_name not in normalized and normalized[alias] is not None:
                        normalized[field_name] = normalized[alias]
                    normalized.pop(alias, None)
            return normalized
        return data


class BridgeAdvanceRequest(BaseModel):
    months: int = Field(ge=1, le=120)


class BridgeHeroPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    level: Optional[int] = Field(default=None, ge=0, le=120)
    exp: Optional[int] = Field(default=None, ge=0)
    exp_required: Optional[int] = Field(default=None, ge=0)
    hp: Optional[int] = Field(default=None, ge=0)
    max_hp: Optional[int] = Field(default=None, ge=1)
    magic_stone: Optional[int] = Field(default=None, ge=0)
    age: Optional[int] = Field(default=None, ge=0)
    lifespan: Optional[int] = Field(default=None, ge=1)
    sect_id: Optional[int] = Field(default=None, ge=1)
    technique_id: Optional[int] = Field(default=None, ge=1)
    weapon_id: Optional[int] = Field(default=None, ge=1)
    auxiliary_id: Optional[int] = Field(default=None, ge=1)
    persona_ids: Optional[list[int]] = None
    race: Optional[str] = None
    root: Optional[str] = None


class BridgeSetHeroRequest(BaseModel):
    avatar_id: str = Field(min_length=1, max_length=80)
    patch: BridgeHeroPatch


class SetObjectiveRequest(BaseModel):
    avatar_id: str
    content: str


class ClearObjectiveRequest(BaseModel):
    avatar_id: str


class CreateAvatarRequest(BaseModel):
    surname: Optional[str] = None
    given_name: Optional[str] = None
    gender: Optional[str] = None
    age: Optional[int] = None
    level: Optional[int] = None
    sect_id: Optional[int] = None
    persona_ids: Optional[list[int]] = None
    pic_id: Optional[int] = None
    technique_id: Optional[int] = None
    weapon_id: Optional[int] = None
    auxiliary_id: Optional[int] = None
    alignment: Optional[str] = None
    appearance: Optional[int] = None
    race: Optional[str] = None
    relations: Optional[list[dict]] = None


class DeleteAvatarRequest(BaseModel):
    avatar_id: str


class UpdateAvatarAdjustmentRequest(BaseModel):
    avatar_id: str
    category: Literal["technique", "weapon", "auxiliary", "personas", "goldfinger"]
    target_id: Optional[int] = None
    persona_ids: Optional[list[int]] = None


class UpdateAvatarPortraitRequest(BaseModel):
    avatar_id: str
    pic_id: int


class GenerateCustomContentRequest(BaseModel):
    category: Literal["technique", "weapon", "auxiliary", "goldfinger"]
    realm: Optional[str] = None
    user_prompt: str


class CreateCustomContentRequest(BaseModel):
    category: Literal["technique", "weapon", "auxiliary", "goldfinger"]
    draft: dict


class SetPhenomenonRequest(BaseModel):
    id: int


class SaveGameRequest(BaseModel):
    custom_name: Optional[str] = None


class DeleteSaveRequest(BaseModel):
    filename: str


class LoadGameRequest(BaseModel):
    filename: str


class RoleplayStartRequest(BaseModel):
    avatar_id: str


class RoleplayStopRequest(BaseModel):
    avatar_id: Optional[str] = None


class RoleplaySubmitDecisionRequest(BaseModel):
    avatar_id: str
    request_id: str
    command_text: str


class RoleplaySubmitChoiceRequest(BaseModel):
    avatar_id: str
    request_id: str
    selected_key: str


class RoleplayConversationSendRequest(BaseModel):
    avatar_id: str
    request_id: str
    message: str


class RoleplayConversationEndRequest(BaseModel):
    avatar_id: str
    request_id: str


def create_public_command_router(
    *,
    command_service: Any | None = None,
    trigger_process_shutdown: Callable[[], dict],
    run_start_game: Callable[[BaseModel], object] | None = None,
    run_reinit_game: Callable[[], object] | None = None,
    run_reset_game: Callable[[], object] | None = None,
    run_pause_game: Callable[[], object] | None = None,
    run_pause_game_and_drain: Callable[[], object] | None = None,
    run_resume_game: Callable[[], object] | None = None,
    run_set_long_term_objective: Callable[[BaseModel], object] | None = None,
    run_clear_long_term_objective: Callable[[BaseModel], object] | None = None,
    run_create_avatar: Callable[[BaseModel], object] | None = None,
    run_delete_avatar: Callable[..., object] | None = None,
    run_update_avatar_adjustment: Callable[[BaseModel], object] | None = None,
    run_update_avatar_portrait: Callable[..., object] | None = None,
    run_generate_custom_content: Callable[[BaseModel], object] | None = None,
    run_create_custom_content: Callable[[BaseModel], object] | None = None,
    run_set_phenomenon: Callable[..., object] | None = None,
    run_cleanup_events: Callable[..., object] | None = None,
    run_save_game: Callable[..., dict] | None = None,
    run_delete_save: Callable[..., dict] | None = None,
    run_load_game: Callable[..., object] | None = None,
    run_start_roleplay: Callable[..., object] | None = None,
    run_stop_roleplay: Callable[..., object] | None = None,
    run_submit_roleplay_decision: Callable[..., object] | None = None,
    run_submit_roleplay_choice: Callable[..., object] | None = None,
    run_send_roleplay_conversation: Callable[..., object] | None = None,
    run_end_roleplay_conversation: Callable[..., object] | None = None,
    run_bridge_advance: Callable[..., object] | None = None,
    run_bridge_set_hero: Callable[..., object] | None = None,
) -> APIRouter:
    router = APIRouter()

    @router.post("/api/v1/command/game/start")
    async def start_game_v1(req: GameStartRequest):
        if command_service is not None:
            return ok_response(await command_service.start_game(req))
        return ok_response(await run_start_game(req))

    @router.post("/api/v1/command/game/reinit")
    async def reinit_game_v1():
        if command_service is not None:
            return ok_response(await command_service.reinit_game())
        return ok_response(await run_reinit_game())

    @router.post("/api/v1/command/game/reset")
    async def reset_game_v1():
        if command_service is not None:
            return ok_response(await command_service.reset_game())
        return ok_response(await run_reset_game())

    @router.post("/api/v1/command/system/shutdown")
    async def shutdown_server_v1():
        return ok_response(trigger_process_shutdown())

    @router.post("/api/v1/command/game/pause")
    async def pause_game_v1():
        if command_service is not None:
            return ok_response(await command_service.pause_game())
        return ok_response(await run_pause_game())

    @router.post("/api/v1/command/game/pause-and-drain")
    async def pause_game_and_drain_v1():
        if command_service is not None:
            return ok_response(await command_service.pause_game_and_drain())
        return ok_response(await run_pause_game_and_drain())

    @router.post("/api/v1/command/game/resume")
    async def resume_game_v1():
        if command_service is not None:
            return ok_response(await command_service.resume_game())
        return ok_response(await run_resume_game())

    @router.post("/api/v1/command/avatar/set-long-term-objective")
    async def set_long_term_objective_v1(req: SetObjectiveRequest):
        if command_service is not None:
            return ok_response(await command_service.set_long_term_objective(req))
        return ok_response(await run_set_long_term_objective(req))

    @router.post("/api/v1/command/avatar/clear-long-term-objective")
    async def clear_long_term_objective_v1(req: ClearObjectiveRequest):
        if command_service is not None:
            return ok_response(await command_service.clear_long_term_objective(req))
        return ok_response(await run_clear_long_term_objective(req))

    @router.post("/api/v1/command/avatar/create")
    async def create_avatar_v1(req: CreateAvatarRequest):
        if command_service is not None:
            return ok_response(await command_service.create_avatar(req))
        return ok_response(await run_create_avatar(req))

    @router.post("/api/v1/command/avatar/delete")
    async def delete_avatar_v1(req: DeleteAvatarRequest):
        if command_service is not None:
            return ok_response(await command_service.delete_avatar(avatar_id=req.avatar_id))
        return ok_response(await run_delete_avatar(avatar_id=req.avatar_id))

    @router.post("/api/v1/command/avatar/update-adjustment")
    async def update_avatar_adjustment_v1(req: UpdateAvatarAdjustmentRequest):
        if command_service is not None:
            return ok_response(await command_service.update_avatar_adjustment(req))
        return ok_response(await run_update_avatar_adjustment(req))

    @router.post("/api/v1/command/avatar/update-portrait")
    async def update_avatar_portrait_v1(req: UpdateAvatarPortraitRequest):
        if command_service is not None:
            return ok_response(
                await command_service.update_avatar_portrait(
                    avatar_id=req.avatar_id,
                    pic_id=req.pic_id,
                )
            )
        return ok_response(
            await run_update_avatar_portrait(avatar_id=req.avatar_id, pic_id=req.pic_id)
        )

    @router.post("/api/v1/command/avatar/generate-custom-content")
    async def generate_custom_content_v1(req: GenerateCustomContentRequest):
        if command_service is not None:
            return ok_response(await command_service.generate_custom_content(req))
        return ok_response(await run_generate_custom_content(req))

    @router.post("/api/v1/command/avatar/create-custom-content")
    def create_custom_content_v1(req: CreateCustomContentRequest):
        if command_service is not None:
            return ok_response(command_service.create_custom_content(req))
        return ok_response(run_create_custom_content(req))

    @router.post("/api/v1/command/world/set-phenomenon")
    async def set_phenomenon_v1(req: SetPhenomenonRequest):
        if command_service is not None:
            return ok_response(await command_service.set_phenomenon(phenomenon_id=req.id))
        return ok_response(await run_set_phenomenon(phenomenon_id=req.id))

    @router.delete("/api/v1/command/events/cleanup")
    async def cleanup_events_v1(
        keep_major: bool = True,
        before_month_stamp: int = None,
    ):
        if command_service is not None:
            return ok_response(
                await command_service.cleanup_events(
                    keep_major=keep_major,
                    before_month_stamp=before_month_stamp,
                )
            )
        return ok_response(
            await run_cleanup_events(
                keep_major=keep_major,
                before_month_stamp=before_month_stamp,
            )
        )

    @router.post("/api/v1/command/game/save")
    def api_save_game_v1(req: SaveGameRequest):
        if command_service is not None:
            return ok_response(command_service.save_game(custom_name=req.custom_name))
        return ok_response(run_save_game(custom_name=req.custom_name))

    @router.post("/api/v1/command/game/delete-save")
    def api_delete_game_v1(req: DeleteSaveRequest):
        if command_service is not None:
            return ok_response(command_service.delete_save(filename=req.filename))
        return ok_response(run_delete_save(filename=req.filename))

    @router.post("/api/v1/command/game/load")
    async def api_load_game_v1(req: LoadGameRequest):
        if command_service is not None:
            return ok_response(await command_service.load_game(filename=req.filename))
        return ok_response(await run_load_game(filename=req.filename))

    @router.post("/api/v1/command/roleplay/start")
    async def start_roleplay_v1(req: RoleplayStartRequest):
        if command_service is not None:
            return ok_response(await command_service.start_roleplay(avatar_id=req.avatar_id))
        return ok_response(await run_start_roleplay(avatar_id=req.avatar_id))

    @router.post("/api/v1/command/roleplay/stop")
    async def stop_roleplay_v1(req: RoleplayStopRequest):
        if command_service is not None:
            return ok_response(await command_service.stop_roleplay(avatar_id=req.avatar_id))
        return ok_response(await run_stop_roleplay(avatar_id=req.avatar_id))

    @router.post("/api/v1/command/roleplay/submit-decision")
    async def submit_roleplay_decision_v1(req: RoleplaySubmitDecisionRequest):
        if command_service is not None:
            return ok_response(
                await command_service.submit_roleplay_decision(
                    avatar_id=req.avatar_id,
                    request_id=req.request_id,
                    command_text=req.command_text,
                )
            )
        return ok_response(
            await run_submit_roleplay_decision(
                avatar_id=req.avatar_id,
                request_id=req.request_id,
                command_text=req.command_text,
            )
        )

    @router.post("/api/v1/command/roleplay/submit-choice")
    async def submit_roleplay_choice_v1(req: RoleplaySubmitChoiceRequest):
        if command_service is not None:
            return ok_response(
                await command_service.submit_roleplay_choice(
                    avatar_id=req.avatar_id,
                    request_id=req.request_id,
                    selected_key=req.selected_key,
                )
            )
        return ok_response(
            await run_submit_roleplay_choice(
                avatar_id=req.avatar_id,
                request_id=req.request_id,
                selected_key=req.selected_key,
            )
        )

    @router.post("/api/v1/command/roleplay/conversation/send")
    async def send_roleplay_conversation_v1(req: RoleplayConversationSendRequest):
        if command_service is not None:
            return ok_response(
                await command_service.send_roleplay_conversation(
                    avatar_id=req.avatar_id,
                    request_id=req.request_id,
                    message=req.message,
                )
            )
        return ok_response(
            await run_send_roleplay_conversation(
                avatar_id=req.avatar_id,
                request_id=req.request_id,
                message=req.message,
            )
        )

    @router.post("/api/v1/command/roleplay/conversation/end")
    async def end_roleplay_conversation_v1(req: RoleplayConversationEndRequest):
        if command_service is not None:
            return ok_response(
                await command_service.end_roleplay_conversation(
                    avatar_id=req.avatar_id,
                    request_id=req.request_id,
                )
            )
        return ok_response(
            await run_end_roleplay_conversation(
                avatar_id=req.avatar_id,
                request_id=req.request_id,
            )
        )

    @router.post("/api/v1/command/bridge/advance")
    async def bridge_advance_v1(req: BridgeAdvanceRequest):
        if command_service is not None:
            return ok_response(await command_service.advance_bridge(months=req.months))
        return ok_response(await run_bridge_advance(months=req.months))

    @router.post("/api/v1/command/bridge/set-hero")
    async def bridge_set_hero_v1(req: BridgeSetHeroRequest):
        patch = req.patch.model_dump(exclude_none=True)
        if command_service is not None:
            return ok_response(
                await command_service.bridge_set_hero(avatar_id=req.avatar_id, patch=patch)
            )
        return ok_response(await run_bridge_set_hero(avatar_id=req.avatar_id, patch=patch))

    return router
