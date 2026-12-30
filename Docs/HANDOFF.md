# Handoff — Sovereign Glance

> Written 2026-12-30, end of the first session, just before the root
> folder was renamed from `C:\Code\Cultivation-world` to
> `C:\Code\Sovereign_Glance` (user wrote "Sovereign Glance"; underscore
> assumed to match `Expedition_Gate` — confirm). All paths below are
> relative to the repo root.
>
> **State at writing: review only.** Nothing installed, nothing in `src/`
> changed, no git repo at the root yet. The only edits that session made
> are this file, one CHANGELOG line and one PLAN_NOTES line.
>
> **Update 2026-12-30 (same day, later):** §7–§8 were executed — repo
> linked to `DotJumpDot/Sovereign_Glance` (full subtree history, pin
> `d6a20ae9`) and setup verified; decisions 1–3 taken as
> `Sovereign_Glance`, full history, local 8080. See `CHANGELOG.md` and
> `Docs/HOW_TO_RUN.md`. Everything below is the original review text.
>
> Read next: `AGENTS.md` (house rules + commit style — binding), then
> `src/AGENTS.md` (upstream's own agent rules and i18n hard constraints).

## 1. What the user asked for (near-verbatim)

> "i saw this project on github and it's look kinda fun to play so i want u
> to basic setup and setup thai language for me too and enchant ux ui
> overlay not sure it's webbase game or GUI app game? ... just try to link
> like C:\Code\Expedition_Gate or C:\Code\Novel's_Model it's fine and look
> if there any hole can improve u can do it like animation UX UI transition
> or system prompt overlay or more feature action and before do anything
> look for licence not sure i can create repo from it's or not? like we
> mention fork but we didn't fork i will create new repo and link ur folder
> with repo if it can work so check overall project and tell me 1st"

Wants, in order:

1. License check — **done**, see §4. Verdict: new repo allowed with
   conditions.
2. Basic setup — get it running on this PC.
3. Thai language for the game.
4. UX/UI improvements: animation, transitions, overlays ("system prompt
   overlay" most likely = in-game system notices/popups — ask if unsure),
   more player actions/features where there are holes.
5. Link the folder to a NEW GitHub repo under DotJumpDot in house style,
   like Expedition_Gate / Novel's_Model. The user creates the repo.

## 2. User & machine context (not written down anywhere else)

- User = GitHub **DotJumpDot**, Thai speaker, informal English. His own
  games (Expedition_Gate, Novel's_Model) are Thai UI/content end to end.
- Local-only AI preference: OpenAI-compatible llama-server at
  `http://127.0.0.1:8080/v1` (no Ollama installed). **Never restart his
  model servers** — he starts and stops them himself.
- `gh` CLI installed but NOT logged in (2026-12-30). Pushes go through
  git's credential manager. Creating a repo needs the user, or
  `gh auth login` first.
- Toolchain: default `python` on PATH is 3.14.7 (avoid for this project);
  `py -3.11` is 3.11.9 (use it — matches upstream CI). Node v24.19,
  npm 11 (use npm — upstream has `package-lock.json`; pnpm 12 is present
  but wrong here), Docker 29, git 2.55.
- House-style references on disk: `C:\Code\Expedition_Gate` (AGENTS.md +
  `Docs/00_VISION…05_ROADMAP`; `Docs/START_PROMPT.md` is the
  paste-into-a-fresh-chat pattern), `C:\Code\Novel's_Model` (51 KB
  AGENTS.md). `DST-Comet` (cited in `Docs/README.md` as the `CHANGES.md`
  precedent) is NOT on this machine.
- The old session's agent memory was keyed to the old folder path and
  will not load here — this file is the carrier.

## 3. What the project is

- Upstream: **4thfever/cultivation-world-simulator** — "AI 修仙世界模拟器",
  an AI-driven xianxia world simulator. The player is "Heaven's Dao":
  observe, nudge, intervene. Every NPC is an LLM agent with personality,
  memory and relationships; hard rules (realms, spiritual roots,
  techniques, sects, elixirs, tribulations…) keep the LLM credible.
- **Web app at the core, not a GUI app.** Vue 3 + TypeScript + PixiJS map
  + Naive UI front end (`src/web/`) ⇄ WebSocket ⇄ Python FastAPI backend
  (`src/src/`). The Electron build is only the Epic Games Store wrapper.
- Run (dev), from `src/`: `python src/server/main.py --dev` — starts
  backend + Vite and opens the browser (front end normally
  `http://localhost:5173`; backend host/port come from `SERVER_HOST` /
  `SERVER_PORT`, see `src/src/server/bootstrap.py`). Docker alternative:
  `docker-compose up -d --build` → `http://localhost:8123`.
- Needs an LLM to play. Settings page has presets (DeepSeek / MiniMax /
  Ollama) and a custom base URL; `api_format` is `openai | anthropic`
  (`src/src/utils/llm/config.py`); local endpoints need no API key
  (`validation.py: is_local_llm_endpoint`). So the user's llama-server at
  `127.0.0.1:8080/v1` should work as an OpenAI-format custom endpoint.
  `RunConfig.test_mode` = rule-based fallbacks, zero LLM calls — use it
  for UI work.
- Health at review: 2,195 ★, 247 forks, 1,256 commits, last push
  2026-12-30 (very active), version 4.2.1 (`src/static/config.yml`).
  ~340 backend test files (`src/tests/`), 85 `.vue`, 31 composables, 76
  frontend test files (`src/web/src/__tests__/`).
- Size: `.git` 491 MB, `src/assets` 289 MB (1,600 PNGs). Largest file is
  23 MB (`assets/screenshot.gif`) — fine for GitHub, no LFS needed.

## 4. License verdict (reported to the user 2026-12-30)

`src/LICENSE` = **CC BY-NC-SA 4.0**. GitHub classifies it "Other"; it is
not an OSI open-source license.

| Rule | Consequence |
|---|---|
| NonCommercial | Our version stays free and non-commercial: no selling, ads, paid tiers or store release. A free public repo is fine. |
| ShareAlike | Thai translation + UI changes remain CC BY-NC-SA 4.0. Keep `LICENSE`; cannot relicense (e.g. to MIT). |
| Attribution | Credit 4thfever / cultivation-world-simulator, link upstream, state that it was modified. |

- Standalone new repo vs GitHub fork: no legal difference under this
  license; both are allowed "adaptations".
- Keep `src/ASSETS_CREDITS.md`: music is CC BY 4.0 (Kevin MacLeod,
  Peritune — credit required), SFX are CC0 (Kenney).
- Upstream README explicitly welcomes derivative works (二次创作).
- Told the user: this is the plain reading, not legal advice.

## 5. Current state of the folder

```
<repo root>\                 NOT a git repo yet
├── AGENTS.md                house template; "What this repo is" is still
│                            the placeholder — fill it
├── README.md                "Project Base" template — replace
├── CHANGELOG.md             2026-10-26 scaffold line + 2026-12-30 handoff line
├── .gitignore               house generic; lacks .venv / __pycache__
├── Docs\
│   ├── README.md  ARCHITECTURE.md  HOW_TO_RUN.md  PLAN_NOTES.md   skeletons
│   └── HANDOFF.md           this file (already listed in Docs/README.md)
└── src\                     clean clone of upstream, with its own .git
    ├── .git                 origin → 4thfever, main, HEAD d6a20ae9, 0 changes
    ├── AGENTS.md            upstream's agent rules — keep; read for i18n
    ├── docs\                lowercase! collides with house Docs\ on Windows —
    │                        the reason upstream must stay inside src\
    └── src\ static\ web\ tests\ tools\ desktop\ deploy\ assets\ …
```

## 6. Findings

### 6.1 Thai (th-TH) — absent, but the project is built for it

- 7 locales: zh-CN (source of truth), zh-TW, en-US (fallback + schema),
  vi-VN, ja-JP, fr-FR, tr-TR. Single source of truth:
  `src/static/locales/registry.json`. Procedure: `src/docs/i18n-add-locale.md`.
  Upstream has 0 Thai PRs/issues.
- Workload (benchmark = the Turkish locale commit `c14e0e1c`: 147 files,
  +26,625 lines):
  - `src/static/locales/th-TH/modules/*.po` — 60 files, backend dynamic text
  - `src/static/locales/th-TH/game_configs_modules/*.po` — 27 files, CSV
    config text (about 2,600 entries across both)
  - `src/web/src/locales/th-TH/*.json` — 12 files, about 860 UI strings
  - `src/static/locales/th-TH/templates/*.txt` — 29 LLM prompt templates;
    they decide whether NPCs think and speak Thai (the en-US ones carry
    explicit "write in natural English" rules, e.g. `sect_thinker.txt:38` —
    the Thai ones need the equivalent)
  - `…/th-TH/game_configs/given_name.csv`, `last_name.csv`
  - `src/docs/glossary.csv` — 567 terms, columns chinese…turkish. Add a
    Thai column FIRST and get the user to approve the xianxia terminology
    before any bulk translation.
  - `LC_MESSAGES/*.po` are build output → `python tools/i18n/build_mo.py`
- Thai-specific gaps found:
  - `src/web/src/style.css:2-4` — font stack `HarmonyOS Sans, PingFang SC,
    Microsoft YaHei, system-ui, … Segoe UI` has no Thai font (fallback
    glyphs) and `line-height: 1.4` clips Thai tone marks (want about 1.6
    under `html[lang="th"]`). Candidate: Noto Sans Thai or IBM Plex Sans
    Thai via `@fontsource` (OFL) so it ships offline.
  - `src/web/src/components/common/LocaleSwitcher.vue:36-51` — hardcoded
    short-label switch; add `case 'th-TH': return 'ไทย'` (tr-TR is missing
    too).
  - Visible hardcoded Chinese: `EventStreamList.vue:114` "世界";
    `src/web/index.html` `<title>AI修仙世界模拟器</title>` and a static
    `lang="en"`.
  - Name style undecided (Thai-script transliteration vs pinyin).
- Tests that enforce locale completeness (all must pass for an enabled
  locale): `tests/test_frontend_locales.py`, `test_backend_locales.py`
  (`test_template_files_consistency`, `test_po_modules_keys_consistency`,
  `test_no_duplicate_msgids`), `test_i18n_modules.py`,
  `test_csv_loading.py`, `test_language.py`. Upstream hard rules: `.po`
  `msgid` must be English (never Chinese), never edit `LC_MESSAGES/*.po`
  directly, never leave Chinese `msgstr` as a placeholder in non-Chinese
  locales, keep short slots (`title/label/tab/button`) short.

### 6.2 UX/UI holes (nothing done yet)

- 0 `<Transition>` / `<TransitionGroup>` in 85 `.vue` files — 12
  `<n-modal>`, 20 async-loaded modals/panels and about 19 overlay/panel
  roots snap in and out.
- Only 5 `@keyframes` in the whole front end; 0 `prefers-reduced-motion`.
- Dense dark panels (`#050608` bg, `rgba(24,24,24,.96)` panels, 6 px
  scrollbars), flat label/value hierarchy, weak focus and hover states.
- `src/web/index.html`: default `vite.svg` favicon although
  `assets/icon.ico` / `icon.png` exist; `<title>` and `lang` not localized.
- 16 `.vue` files contain Chinese text (mostly comments; a few visible).
- Ideas proposed to the user: modal/panel enter-exit (fade + scale),
  slide-in for new events in the event stream, a toast/notice layer for
  system announcements ("system prompt overlay"), number tween for
  resources, pause-state polish, map entity hover, keyboard shortcuts,
  Thai typography pass, reduced-motion support. Upstream hard rule: Pixi
  instances and big objects are never deeply reactive (`shallowRef`);
  logic goes in composables, not `.vue`.

## 7. Repo linking — recommended, not executed

Why `src\` must stay: Windows cannot hold house `Docs\` and upstream
`docs\` in one folder.

Recommended = **git subtree**. Keeps all 1,256 upstream commits and makes
later updates clean:

```bash
cd <repo root>
git init -b main
git add -A && git commit            # house files only — first commit, house style
git remote add upstream https://github.com/4thfever/cultivation-world-simulator.git
git fetch upstream
# subtree add refuses an existing src\: rename src -> _src_backup first
git subtree add --prefix=src upstream main
# verify src\ == _src_backup\, then delete _src_backup (removes the nested .git)
git remote add origin https://github.com/DotJumpDot/<new repo>.git
git push -u origin main
# later updates:
git fetch upstream && git subtree pull --prefix=src upstream main --squash
```

- `--squash` on the add as well is the lighter alternative (one squash
  commit instead of 1,256 upstream commits). A fresh import (delete
  `src/.git`, single commit) is not recommended — upstream moves daily and
  merges would have no common ancestor.
- Also do with step 1: fill "What this repo is" in `AGENTS.md`; replace
  `README.md` with a real one that carries the attribution block (based on
  4thfever/cultivation-world-simulator, CC BY-NC-SA 4.0, modified: …);
  add `Docs/CHANGES.md` = one line per file modified under `src/` vs the
  upstream pin (house convention from `Docs/README.md`).

## 8. Setup plan — not executed

1. `py -3.11 -m venv .venv` at the repo root and add `.venv/` to the root
   `.gitignore` (or put it at `src\.venv`, which upstream's `.gitignore`
   already covers). Activate: Git Bash `source .venv/Scripts/activate`,
   PowerShell `.venv\Scripts\Activate.ps1`.
2. `pip install -r src/requirements.txt pytest-xdist` (upstream CI adds
   `pytest-xdist` separately; `pytest -n` needs it).
3. `cd src/web && npm install` — npm, not pnpm.
4. `cd src && python src/server/main.py --dev` → the browser opens, usually
   `http://localhost:5173`.
5. Settings → LLM preset → custom OpenAI format, base URL
   `http://127.0.0.1:8080/v1`, model = whatever the running local server
   lists (`curl http://127.0.0.1:8080/v1/models`) — or a cloud key if the
   user picks that. Settings persist to the user data dir
   (`settings.json` / `secrets.json`), never into the repo.
6. Baseline BEFORE any change — capture real numbers:
   - `cd src && pytest -m "not docker" -n auto --dist loadfile`
   - `cd src/web && npm run type-check && npm run test && npm run build`
   - Verify user-visible things in both Git Bash and PowerShell (house rule).

## 9. Open decisions — the user has NOT answered any yet

1. Repo name on GitHub (probably `Sovereign_Glance`). The user creates it
   EMPTY (no README/license/.gitignore init) and gives the URL.
2. History: subtree with full upstream history (recommended), subtree
   `--squash`, or fresh import (not recommended).
3. LLM: local llama-server at 8080 (free, slower — many NPC calls per
   tick) or a cloud key (DeepSeek / MiniMax).
4. Thai NPC names: Thai-script transliteration (translated-novel style) or
   keep pinyin.
5. Thai scope: full (UI + content + NPCs narrate in Thai) or UI-only first.
6. Folder spelling: `Sovereign_Glance` vs `Sovereign Glance`.

## 10. Suggested order

1. Link repo (needs decisions 1–2): first commits = house files, subtree
   add, real `AGENTS.md` intro, README attribution, `Docs/CHANGES.md`.
2. Basic setup + confirm it boots (decision 3). Fill `Docs/HOW_TO_RUN.md`
   with the real commands; put the baseline test numbers in
   `Docs/PLAN_NOTES.md`.
3. Thai glossary draft (`src/docs/glossary.csv` Thai column + the
   terminology of the 29 templates) → user approves → translation by
   parallel sub-agents per module group under the §6.1 rules →
   `build_mo.py` → locale tests.
4. UX/UI pass in small surgical commits: transitions first, then Thai
   typography, then overlays/toasts, then extras. One `Docs/CHANGES.md`
   line per file touched under `src/`.
5. Optional: offer the Thai locale back upstream as a PR (Turkish landed
   that way, PR #212).

## 11. Gotchas

- Windows: `Docs\` vs `src\docs\` — never move the upstream tree to the root.
- House `AGENTS.md` is binding: `Type: summary` subject, `- [x]` body,
  `Verified:` closer; a CHANGELOG line per commit; small surgical commits;
  write the message to a file and `git commit -F`.
- Upstream `src/AGENTS.md` hard constraints apply to everything under
  `src/`: registry-first i18n, English `msgid`s, never edit
  `LC_MESSAGES/*.po`, re-run `build_mo.py`, `__init__.py` exports for
  registered classes, no deep reactivity on Pixi, tests for action changes.
- Never restart the user's local model server. Never commit secrets
  (`secrets.json`, `*.env`, API keys).
- Do not create or push a repo without the user's URL and go-ahead.
- Default `python` is 3.14 — use the venv's 3.11.
