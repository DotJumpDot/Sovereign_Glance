# How to run

Windows-first: every command below was run in **Git Bash** and
**PowerShell** on 2026-12-30 (Python 3.11.9, Node 24.19.0, npm 11.17.0,
Windows 10.0.26300). Commands assume the repo root
(`C:\Code\Sovereign_Glance`) unless a `cd` says otherwise.

## Prerequisites

- **Python 3.11** — `py -3.11` (3.11.9 here). The default `python` on
  this PC is 3.14.7 — do not use it; upstream CI pins 3.11.
- **Node 24 + npm 11** — upstream CI runs Node 20; 24 works.
- An LLM endpoint to actually play: the local server on
  `http://127.0.0.1:8080/v1` is configured. No server up? Start a game
  with `test_mode` on (rule-based fallbacks, zero LLM calls).

## Setup (once)

```bash
# Git Bash
cd /c/Code/Sovereign_Glance
py -3.11 -m venv .venv
.venv/Scripts/python.exe -m pip install -r src/requirements.txt pytest-xdist
cd src/web && npm ci
```

```powershell
# PowerShell
cd C:\Code\Sovereign_Glance
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r src\requirements.txt pytest-xdist
cd src\web; npm ci
```

`npm ci` prints an `allow-scripts` warning for 4 packages on npm 11.17
(esbuild, @parcel/watcher, msw, vue-demi). Harmless: esbuild's platform
binary is present and the build passes. Nothing needs approving.

## One-click start (Windows)

- **LLM first** (its own window): `llm\start-qwen4-35b-a3b-SC117-Strata-029-131k.bat`
  — launches the shared `C:\Code\Ai_Model` install (Strata 0.2.29, 131K)
  on `http://127.0.0.1:8080/v1`, model id `qwen4-35b-a3b-gsq-rco-iq3_xxs`.
  Ready when the console shows the server listening; stop with Ctrl+C or
  `C:\Code\Ai_Model\stop-local-qwen4.bat`. Any other 8080 server works as
  long as its model id matches the saved LLM profile.
- **Game**: double-click `start-server.bat` in the repo root — checks the
  venv, runs `npm ci` in `src\web` when `node_modules` is missing, then
  runs the dev server from `src\` (so the dev data root stays
  `…-dev\fdb3746e`) and opens `http://localhost:5173`. Close the window
  or Ctrl+C to stop.
- **Companion engine** (Expedition's Gate's sidecar, headless):
  double-click `start-companion.bat` in the repo root — same venv check,
  then runs `src\src\server\main.py` from `companion-data\` with
  `CWS_NO_BROWSER=1`, `CWS_DISABLE_AUTO_SHUTDOWN=1`,
  `SERVER_PORT=8765` and `SERVER_HOST=127.0.0.1`, no `--dev`, no Vite and
  no `web\node_modules` needed. `companion-data\` is its own working
  directory, so the cwd-derived data root
  (`CultivationWorldSimulator-dev\<hash>`) and its saves never collide
  with the dev server's; everything inside `companion-data\` is
  gitignored. Rule mode is not a launch flag: the caller sends
  `test_mode: true` in `POST /api/v1/command/game/start`. Ready when
  `GET http://127.0.0.1:8765/api/health` answers; stop by closing the
  window or Ctrl+C. HTTP contract: [`EG_BRIDGE.md`](EG_BRIDGE.md).

## Run (dev — the normal way)

```bash
# Git Bash
cd /c/Code/Sovereign_Glance
source .venv/Scripts/activate
cd src && python src/server/main.py --dev
```

```powershell
# PowerShell
cd C:\Code\Sovereign_Glance
. .\.venv\Scripts\Activate.ps1
cd src; python src/server/main.py --dev
```

- Opens the browser at `http://localhost:5173` (Vite); the backend is on
  the first free port from 8002 (`SERVER_PORT` overrides). Vite proxies
  `/api` and `/ws` to the backend.
- `CWS_NO_BROWSER=1` skips opening the browser; `SERVER_HOST` binds
  elsewhere.
- **Always launch from `src\`.** In dev the data root is
  `%LOCALAPPDATA%\CultivationWorldSimulator-dev\<md5(cwd)[:8]>\` — this
  repo's root is
  `C:\Users\jamej\AppData\Local\CultivationWorldSimulator-dev\fdb3746e\`
  (settings.json, secrets.json, saves\, logs\). Launch from another
  folder and you get a different, empty data root.
- Production-like (no Vite, serves `web/dist`): build with
  `cd src/web && npm run build`, then `cd src && python src/server/main.py`.
  Without `--dev` the server exits 5 s after the last client disconnects
  unless `CWS_DISABLE_AUTO_SHUTDOWN=1`.
- `test_mode` lives in `new_game_defaults.test_mode` (settings.json) and
  is also a field of `POST /api/v1/command/game/start`.

## LLM settings

Set on the in-app Settings page, or via API:

```bash
curl -X PUT http://127.0.0.1:<port>/api/settings/llm -H 'Content-Type: application/json' \
  -d '{"base_url":"http://127.0.0.1:8080/v1","model_name":"<id from /v1/models>",...}'
```

- Configured 2026-12-30: `base_url=http://127.0.0.1:8080/v1`,
  `api_format=openai`, `model_name`/`fast_model_name` =
  `qwen4-35b-a3b-gsq-rco-iq3_xxs`, no API key (local endpoints need
  none), `max_concurrent_requests=4`.
- The model id must match whatever your 8080 server reports:
  `curl http://127.0.0.1:8080/v1/models` (several Qwen4 configs share
  port 8080).
- Settings persist to `settings.json`; API keys would go to
  `secrets.json` in the same data root — never into the repo.

## Interface settings

- UI language and the Thai typeface are set on the in-app Settings page
  and persist to `settings.json` as `ui.locale` / `ui.thai_font`. The font
  picker (แบบอักษรไทย) offers seven bundled OFL faces — Noto Sans Thai
  (default), Prompt, Kanit, Sarabun, IBM Plex Sans Thai, Chakra Petch,
  Noto Serif Thai — with a live preview; the browser downloads only the
  face in use.
- Thai text wraps at word boundaries through a bundled segmenter, and the
  layouts widen for Thai labels; details in `Docs/thai/UI-TYPOGRAPHY.md`.

## Verify

```bash
# backend — same as CI minus coverage
cd /c/Code/Sovereign_Glance/src
../.venv/Scripts/python.exe -m pytest -m "not docker" -n auto --dist loadfile

# frontend — same order as CI
cd /c/Code/Sovereign_Glance/src/web
npm run type-check && npm run test && npm run build

# locale suites (run after any Thai / locale work)
cd /c/Code/Sovereign_Glance/src
../.venv/Scripts/python.exe -m pytest tests/test_frontend_locales.py tests/test_backend_locales.py tests/test_i18n_modules.py tests/test_csv_loading.py tests/test_language.py
```

**Baseline 2026-12-30** (before any change of ours, `src/` == upstream
`d6a20ae9`):

| Check | Result |
|---|---|
| backend pytest `-m "not docker" -n auto --dist loadfile` | **1944 passed, 2 skipped**, 16 warnings (Starlette `httpx` deprecation), 82 s |
| `npm run type-check` | clean |
| `npm run test` | **76 files / 590 tests passed**, 18 s |
| `npm run build` | 4,184 modules, 7.5 s; **1 warning**: malformed `@media` from `AvatarDetail.vue` (dead CSS, tracked for fix) |

Boot checks (2026-12-30): prod build on `127.0.0.1:8002` and dev mode
(8002 + Vite 5173) answered HTTP 200 in Git Bash and PowerShell;
`test_mode` game start reached `status: ready` (phase 6/6) with 9
avatars and events generated — no LLM calls.
