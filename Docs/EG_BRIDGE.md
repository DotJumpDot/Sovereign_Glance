# EG bridge — external GM API for Sovereign Glance

How an external game master (Expedition's Gate's companion) drives this
engine over HTTP in rule mode (`test_mode: true`). Two new **bridge**
commands plus the existing endpoints the caller must use. Everything here
is verified by tests: `src/tests/test_eg_bridge.py` and
`src/tests/test_eg_bridge_doc.py` (the latter asserts every documented
path exists in the router, so this page cannot drift silently).

- Base URL: `http://127.0.0.1:8765` (the `start-companion.bat` window).
- Transport: plain HTTP JSON, `content-type: application/json` on writes.
- No LLM is ever called by the bridge when the world runs in rule mode
  (`RunConfig.test_mode`); the companion never opens `/ws`.

## Envelopes and errors

Success (all `/api/v1/*` commands and queries):

```json
{ "ok": true, "data": { ... } }
```

Errors keep FastAPI's shapes (non-2xx status):

```json
// structured public error (raise_public_error): 400 / 404 / 409 / 503
{ "detail": { "code": "AVATAR_NOT_FOUND", "message": "Avatar not found", "details": { "avatar_id": "nope" } } }
```

```json
// request validation failure (pydantic): 422
{ "detail": [ { "type": "greater_than_equal", "loc": ["body", "months"], "msg": "Input should be greater than or equal to 1", "input": 0, "ctx": { "ge": 1 } } ] }
```

Legacy CWS handlers raise plain string details (`{ "detail": "…" }`).
`error.detail.code` values used by the bridge: `WORLD_NOT_READY` (503),
`HERO_NOT_SET` (409), `AVATAR_NOT_FOUND` (404), `AVATAR_NOT_ALIVE` (409),
`SECT_NOT_FOUND` (404), `TECHNIQUE_NOT_FOUND` (404), `WEAPON_NOT_FOUND`
(404), `AUXILIARY_NOT_FOUND` (404), `PERSONA_NOT_FOUND` (404),
`INVALID_RACE` (400), `INVALID_ROOT` (400), `SECT_REJECTS_RACE` (400).
`GET /api/health` and `PATCH /api/settings` answer with raw objects (no
`ok`/`data` envelope).

## Bridge commands

Both commands are `POST`, serialized through the runtime's single mutation
lock (same lock the background simulator loop uses), and run the world in
rule mode even when the world is paused.

### `POST /api/v1/command/bridge/advance`

Run months of world simulation around the hero and return a compact digest.

Request:

```json
{ "months": 1 }
```

- `months`: integer `1..120`. Values outside the range are rejected with 422.
- Runs `min(months, 24)` real simulator ticks synchronously inside the
  mutation lock (whether or not the background loop is paused).
- `months > 24` (`maxTicksPerSync = 24`): runs 24 ticks, then fast-forwards
  the calendar to the target month in bulk — aging, births, celestial
  phenomena, city population growth and passive recovery (elixir expiry,
  1 %/month HP regeneration) are applied; old-age deaths go through the
  normal death handler; action-driven events/phases are skipped — and
  reports `truncated: true`.
- The roleplay decision boundary is auto-passed during the advance: the
  hero avatar stays under roleplay control, never receives an AI plan and
  never acts; any pending decision/choice request is cleared before/after
  stepping, the session is left `observing` with `pending_request: null`
  and `roleplay_auto_paused: false`.
- The hero avatar is the one registered by `bridge/set-hero`, or else the
  avatar currently under roleplay control (`roleplay/start`). If neither
  exists the call fails with 409 `HERO_NOT_SET`.

Response `data`:

```json
{
  "monthStamp": 1232,
  "monthsRun": 24,
  "truncated": true,
  "avatarCount": 3,
  "digest": [
    {
      "id": "3a14e9ad-6463-4381-98cf-926e55957281",
      "monthStamp": 1202,
      "kind": "sect",
      "textTh": "NpcSect ทำ \"清扫演武场禁制残痕\" สำเร็จ ได้รับ 42 หินวิญญาณ และ 12 คะแนนผลงานสำนัก",
      "avatarIds": ["F6FqgZHN"],
      "major": false
    }
  ],
  "phenomenon": "ลมปราณเหือดแห้ง",
  "sects": [
    { "id": "1", "nameTh": "สำนักกระบี่หลิงเซียว", "orthodoxy": "dao", "power": 41.2, "relation": 100 }
  ],
  "avatars": [
    {
      "id": "Qpcp0O8y",
      "nameTh": "หลิงเสวียน",
      "realm": "QI_REFINEMENT",
      "stage": "EARLY_STAGE",
      "level": 10,
      "sectId": null,
      "isHero": true,
      "relation": "neutral",
      "noteTh": ""
    }
  ],
  "hero": { "avatarId": "Qpcp0O8y", "level": 10, "exp": 0, "hp": 100, "magicStone": 50 }
}
```

Field semantics:

- `monthStamp`: CWS's own month stamp after the call
  (`year * 12 + month - 1`). The caller applies its own year offset.
- `monthsRun`: ticks actually run (`<= months`); `truncated`: `months >
  monthsRun` (i.e. a long span was cap-and-fast-forwarded).
- `avatarCount`: number of living avatars.
- `digest`: events newer than the per-run cursor (see below), chronological,
  newest last, capped at 40 (oldest dropped). Per item: `id` (event id),
  `monthStamp` (event month), `kind` (snake_case category: `event_type` if
  set, else `render_key`, else `story` / `sect` / `major` / `minor`),
  `textTh` (event text as produced through CWS's `t()` under the set
  locale), `avatarIds` (related avatar ids), `major` (event is_major).
  - The cursor is initialised to the current `monthStamp` on the first
    call and moved to the returned `monthStamp` after each call, so every
    call returns exactly the events of the months it advanced (and nothing
    older). It is runtime state, never saved.
- `phenomenon`: the active celestial phenomenon name (Thai) or `null`.
- `sects`: active sects — `id` (string), `nameTh`, `orthodoxy` (the
  orthodoxy key or `null`), `power` (total battle strength, refreshed at
  call time), `relation` (`-100..100` relation toward the hero's sect: 100
  for the hero's own sect; the pairwise relation value otherwise; if the
  hero has no sect, alignment affinity: same +20, opposed −40, else 0).
- `avatars`: living avatars, strongest first (level desc, id asc). `realm`
  and `stage` are CWS enum values verbatim (`QI_REFINEMENT` …,
  `EARLY_STAGE` …), `sectId` string or `null`, `isHero` marks the hero,
  `relation` is the avatar's stance toward the hero (`rival` /
  `friend` / `neutral`, derived from the numeric relation), `noteTh` is a
  Thai status line — the current action name (+ location), else the latest
  event about that avatar, else the short-term objective — at most 160
  chars.
- `hero`: read-back of the hero avatar (`avatarId`, `level`, `exp`, `hp`
  current, `magicStone`) — informational only; the caller owns the hero's
  numbers and re-applies them each sync.

### `POST /api/v1/command/bridge/set-hero`

Mirror externally-owned hero facts onto the companion's avatar through the
same code paths the engine uses (`CultivationProgress`, `recalc_effects`,
`join_sect`, item/persona assignment) so effects stay consistent.

Request:

```json
{
  "avatar_id": "Qpcp0O8y",
  "patch": {
    "level": 35,
    "exp": 20,
    "exp_required": 5450,
    "hp": 40,
    "max_hp": 260,
    "magic_stone": 321,
    "age": 27,
    "lifespan": 180,
    "sect_id": 1,
    "technique_id": 101,
    "weapon_id": 201,
    "auxiliary_id": 301,
    "persona_ids": [1001],
    "race": "human",
    "root": "WATER"
  }
}
```

- `avatar_id`: required, 1..80 chars. Unknown id → 404 `AVATAR_NOT_FOUND`;
  dead avatar → 409 `AVATAR_NOT_ALIVE` (never a 500).
- `patch`: object, every key optional; unknown keys → 422
  (`extra="forbid"`); `null` values are ignored. Validated ranges:
  `level` 0..120, `exp`/`exp_required`/`hp`/`magic_stone`/`age` ≥ 0,
  `max_hp`/`lifespan`/`sect_id`/`technique_id`/`weapon_id`/`auxiliary_id`
  ≥ 1.
- Application order: `level` (via `update_cultivation`, realm/stage/HP cap
  follow), `exp`, `exp_required` check, then sect/technique/weapon/auxiliary
  /persona/race/root (with one `recalc_effects()` at the end; setting a
  technique without `root` also maps the root from the technique's
  attribute), then the explicit overrides `max_hp`, `hp`, `magic_stone`,
  `age` (birth stamp is shifted so future ageing stays consistent),
  `lifespan` (the realm/effect bonus is preserved; innate lifespan is
  adjusted so the total equals the patch value).
- `exp_required` is derived from the level in CWS
  (`100 + level*50 + realm_index(level+1)*1000`); the patch value is echoed
  as applied only when it matches, otherwise ignored (CWS's value stands).
- Calling this also registers `avatar_id` as the hero for `bridge/advance`
  and `isHero`.

Response `data`:

```json
{ "avatarId": "Qpcp0O8y", "applied": ["level", "exp", "exp_required", "magic_stone"] }
```

`applied` lists the patch keys that took effect, in application order.

## Existing endpoints an external GM calls

### `GET /api/health`

Raw object (no envelope); used as the connection probe.

```json
{ "ok": true, "status": "ready", "version": "4.2.1" }
```

### `PATCH /api/settings`

Sets the server-global language (`ui.locale`) for both the UI and the
content locale; the content catalog reloads, so subsequent events/names
come out in Thai. Raw settings object back (no envelope).

```json
{ "ui": { "locale": "th-TH" } }
```

Every `*Th` string the bridge returns is produced through `t()` under
this locale (verified: with `ui.locale = "th-TH"`, the advance payload is
Thai and contains no CJK).

### `POST /api/v1/command/game/start`

Starts a new world (initialisation runs in the background; poll runtime
status). Request body is `RunConfig`; the following fields matter:

```json
{
  "test_mode": true,
  "content_locale": "th-TH",
  "avatar_count": 9,
  "sect_count": 14,
  "map": "classic"
}
```

- `test_mode`: `true` = rule mode (deterministic fallbacks + rule brain,
  no LLM call, no network).
- `content_locale`: content language for this run (`"th-TH"`).
- `avatar_count` / `sect_count` / `map` are accepted as aliases of the
  canonical `init_npc_num` / `sect_num` / `map_id` fields (either spelling
  works; the stored run config keeps the canonical names).
- Valid `map` ids: `classic`, `island_seas`, `mountain_frontier`
  (`GET /api/v1/query/world/map-presets` lists them with localized names).
- Response: `{ "ok": true, "data": { "status": "ok", "message": "Game initialization started" } }`.

### `GET /api/v1/query/runtime/status`

Poll until `status` is `ready`. `status` values: `idle` (nothing started
or reset), `pending` (start requested, waiting), `in_progress`
(initialising; cold init ≈ 9 s), `ready`, `error` (see `error`).

```json
{
  "ok": true,
  "data": {
    "status": "ready", "phase": 0, "phase_name": "", "progress": 0,
    "elapsed_seconds": 0.0, "error": null, "version": "4.2.1",
    "llm_check_failed": false, "llm_error_message": "", "llm_check_pending": false,
    "is_paused": true, "pause_reason": "paused",
    "roleplay": { "controlled_avatar_id": null, "status": "inactive", "pending_request": null }
  }
}
```

### `POST /api/v1/command/roleplay/start`

Puts an avatar under roleplay control so the engine's AI never acts for it
(the hero stays idle forever). The world auto-pauses while roleplay waits.

```json
{ "avatar_id": "Qpcp0O8y" }
```

Response `data`: the roleplay session
(`controlled_avatar_id`, `status`, `pending_request`, `last_prompt_context`,
`conversation_session`, `interaction_history`). On an idle avatar the
status becomes `awaiting_decision` with a `pending_request`
(`request_id`, `type: "decision"`, `avatar_id`, `title`, `description`,
`created_at`).

### `POST /api/v1/command/avatar/create`

Creates a new avatar in the loaded world. All fields optional:

| Field | Type | Notes |
|---|---|---|
| `surname` | string | |
| `given_name` | string | |
| `gender` | string | `"male"` / `"female"` (Chinese 男 / 女 accepted) |
| `age` | int | bounded by the realm's allowed age |
| `level` | int | 0..120 |
| `sect_id` | int | id from `sect.csv` |
| `persona_ids` | list[int] | |
| `pic_id` | int | portrait id |
| `technique_id` | int | |
| `weapon_id` | int | |
| `auxiliary_id` | int | |
| `alignment` | string | `RIGHTEOUS` / `NEUTRAL` / `EVIL` |
| `appearance` | int | appearance level |
| `race` | string | `human` / `fox` / `wolf` / `bird` / `snake` / `turtle` |
| `relations` | list[dict] | `{ "target_id": "<avatar id>", "relation": "lovers" | … }` |

```json
{
  "surname": "หลิง", "given_name": "เสวียน", "gender": "male",
  "age": 18, "level": 5, "sect_id": 1, "race": "human",
  "alignment": "RIGHTEOUS", "relations": []
}
```

Response `data`:

```json
{
  "status": "ok",
  "message": "สร้างตัวละคร หลิงเสวียน แล้ว",
  "avatar_id": "1Chphchd",
  "avatar": {
    "id": "1Chphchd", "name": "หลิงเสวียน", "x": 11, "y": 10,
    "action": "กำลังคิด", "action_emoji": "", "gender": "male",
    "race": "human", "pic_id": 1, "realm": "QI_REFINEMENT", "is_dead": false
  },
  "world_revision": 5,
  "timing": { "lock_wait_ms": 0, "execution_ms": 1 }
}
```

### `POST /api/v1/command/game/save`

```json
{ "custom_name": "eg-42" }
```

- `custom_name` (optional): max 50 chars, `[A-Za-z0-9_]` / Unicode words /
  Chinese / hyphens. The filename is `{sanitized}_{YYYYMMDD_HHMMSS}.json`
  (sanitizing maps hyphens to `_`), returned as `filename`.
- Response `data`: `{ "status": "ok", "filename": "eg_42_20270101_214231.json" }`.

### `POST /api/v1/command/game/load`

Loads a save by its exact filename (the value `game/save` returned):

```json
{ "filename": "eg_42_20270101_214231.json" }
```

Response `data`: `{ "status": "ok", "message": "โหลดเกมแล้ว" }`.

## Notes

- Runtime-only state (roleplay session, digest cursor, hero pointer) is
  never written to saves; game start / load / reinit reset it.
- Implemented in `src/src/server/services/bridge_service.py`
  (`BridgeService`, `apply_hero_patch`), routes in
  `src/src/server/api/public_v1/command.py`, fast-forward in
  `src/src/sim/calendar_fast_forward.py`, roleplay auto-pass in
  `src/src/sim/runtime_capabilities.py` + `systems/single_choice/engine.py`.
