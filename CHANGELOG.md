# Changelog

One line per meaningful change, newest first. Format:
`YYYY-MM-DD — what`. A bigger pass may take a short indented bullet
list under its date line. Entries mirror the commit log; commits
themselves follow the style in `AGENTS.md`.

- 2027-01-01 — Companion engine launcher (Phase 4): root
  `start-companion.bat` runs `src\src\server\main.py` headless from
  `companion-data\` with `CWS_NO_BROWSER=1`,
  `CWS_DISABLE_AUTO_SHUTDOWN=1`, `SERVER_PORT=8765`,
  `SERVER_HOST=127.0.0.1`, no `--dev` and no Vite / `web\node_modules`
  (same venv check as `start-server.bat`, one window, close to stop);
  `companion-data/.gitignore` keeps its contents out of git;
  `Docs/HOW_TO_RUN.md` documents it. The cwd-derived data root is a
  separate hash directory from the dev server's. Verified once: same
  command on port 8766 from a scratch cwd answered `GET /api/health` in
  1.6 s.
- 2027-01-01 — Roleplay display + goldfinger localisation (Phase 4):
  `roleplay_action_display.py` directions and booleans go through `t()`
  (`north`/`south`/`east`/`west`, `Yes`/`No`, move deltas use the
  localized direction words), so the action chain display is Thai with
  no CJK; `goldfinger.csv` rows now carry `GOLDFINGER_<KEY>_NAME/DESC`
  catalog ids with real translations in all 8 enabled locales
  (`game_configs_modules/persona.po`; Thai follows the glossary —
  บุตรแห่งโชควาสนา, บุญวาสนาหนาแน่น, ผู้ข้ามภพ, ผู้เกิดใหม่,
  คุณปู่ติดกาย); `LC_MESSAGES/game_configs.{po,mo}` rebuilt with
  `tools/i18n/build_mo.py`; 6 tests in
  `tests/test_roleplay_display_i18n.py`.
- 2027-01-01 — Rule mode roleplay errors (Phase 4): `roleplay_service`
  wraps its LLM calls in `llm_test_mode_scope(is_world_test_mode(world))`
  and rejects the decision / conversation endpoints in rule mode with a
  clean 400 `TEST_MODE_LLM_UNAVAILABLE` (feature in `details`) instead of
  HTTP 500, leaving awaiting-decision / conversing state, the pending
  request, the pause flag and the event log untouched; the conversation
  service no longer fabricates replies or summaries on `TestModeLLMError`;
  5 tests in `tests/test_roleplay_test_mode.py`.
- 2027-01-01 — Bridge commands for an external GM (Phase 4): new
  `POST /api/v1/command/bridge/advance` (runs `min(months, 24)` rule-mode
  ticks inside the mutation lock plus bulk fast-forward of aging, births,
  phenomena, city growth and passive recovery; digest of the new events
  via a per-run cursor capped at 40; Thai sects/avatars/hero read-back;
  roleplay decision boundary auto-passed so the controlled hero stays idle
  and no pending request is left behind) and
  `POST /api/v1/command/bridge/set-hero` (pydantic patch through
  `update_cultivation`/`recalc_effects`/`join_sect` etc.); `game/start`
  accepts the external `avatar_count`/`sect_count`/`map` aliases,
  `validate_save_name` accepts hyphens; `Docs/EG_BRIDGE.md` documents the
  bridge plus the existing endpoints with tested shapes; 22 tests in
  `tests/test_eg_bridge.py` + `tests/test_eg_bridge_doc.py`.
- 2027-01-01 — Rule brain for rule mode (Phase 4 bridge work): new
  `src/src/classes/ai_rule.py` `RuleBrain(AI)` replaces the empty
  `action_decision` fallback when `RunConfig.test_mode` is on — legal
  actions and parameter values come from the same `get_action_infos` +
  `build_param_options` interface the LLM prompt uses, chosen by priority
  (heal → breakthrough / orthodoxy cultivate → sect mission → gather &
  sell → refine / cast → cultivate → 5 % social → alignment flavour),
  chained 1–3 actions, seeded by `hash((avatar.id, month_stamp))`, zero
  LLM/network calls; `phase_decide_actions` picks it through
  `get_decision_ai(world)`; `tests/test_rule_brain.py` (19 tests incl. a
  120-tick living-world run).
- 2026-12-31 — Content leaks fixed (Phase 5d): yao surnames, the 66
  map-preset region names/descriptions and the save-file game time were
  hardcoded Chinese and leaked into every non-Chinese locale
  (`蛇ซี`, `东南平原` on the Thai map, `150年1月` in the save list); all
  three now go through the catalog (+137 msgids × 8 locales, Thai per the
  glossary), with `tests/test_locale_leaks.py` guarding them.
- 2026-12-31 — Thai-responsive layouts (Phase 5c): the Chinese-tuned
  layouts now flex for Thai — new-game form (200px labels, 720px panel),
  status bar wraps instead of colliding, event-panel filters wrap,
  slider labels shrink-wrap, avatar stats 2 roomy columns, roleplay
  dock scrolls, world-info/POI/secret grids use `max-content` tracks,
  entity names 2-line clamp, zero letter-spacing on Thai titles, and
  hardcoded `：` `「」` `、` replaced by catalog keys (+3 `common.json`
  keys × 8 locales); `Docs/thai/UI-TYPOGRAPHY.md` documents the rules.
- 2026-12-31 — Thai lines break at word boundaries (Phase 5b): every Thai
  text node gets zero-width break opportunities from the `thai-break`
  segmenter (Chrome's built-in dictionary cut words like ครึ่|ง, เริ่ม|ต้น);
  a custom dictionary of 1,094 names + 620 game terms keeps transliterated
  names and sect names whole; active only while the UI is Thai.
- 2026-12-31 — Thai font picker (Phase 5a): Settings → แบบอักษรไทย with
  7 bundled OFL faces (Noto Sans Thai, Prompt — the Maki Launcher face,
  Kanit, Sarabun, IBM Plex Sans Thai, Chakra Petch, Noto Serif Thai), a
  live preview per option, `ui.thai_font` persisted in settings.json,
  Pixi canvas text follows the choice; fixed Naive UI's preflight pinning
  `body` to `v-sans, system-ui` — the UI had been rendering Thai in the
  Windows system font all along.
- 2026-12-31 — Dependencies for the Thai UI pass: `thai-break@1.5.0`
  (Apache-2.0 word segmenter) + six OFL Thai typefaces via fontsource
  (Prompt, Kanit, Sarabun, IBM Plex Sans Thai, Chakra Petch, Noto
  Serif Thai); used by the next commits.
- 2026-12-31 — Windows one-click launchers: root `start-server.bat`
  (venv + `npm ci` check, dev server from `src\`) and
  `llm\start-qwen4-35b-a3b-SC117-Strata-029-131k.bat` (shared
  `C:\Code\Ai_Model` Strata 0.2.29 131K, port 8080); docs updated.
- 2026-12-30 — LLM setup errors localized (Phase 3d): connectivity
  checks (`connectivity.py`, `init_runtime.py`) and settings API 500s
  now go through `t()`; +12 msgids in `public_api.po` for all 8 locales
  (zh-CN strings unchanged; th-TH e.g. `เชื่อมต่อโมเดลเร็วล้มเหลว: …`).
- 2026-12-30 — Space toggles pause + control-button a11y (Phase 3c):
  `useGameControl` Space shortcut guarded for typing/controls/menu;
  pause/menu buttons get aria labels + `aria-keyshortcuts="Space"`;
  pause indicator is `role="status"` with a pulsing dot.
- 2026-12-30 — UX polish II (Phase 3b):
  - Thai map labels: `th` is a compact-script locale (long Thai region
    names no longer truncated at 16 chars), canvas text uses the bundled
    Noto Sans Thai Variable (map labels + avatar names)
  - leftover Chinese fallbacks fixed: roleplay history markers use the
    `game.roleplay.fallback.*` keys, rank text uses `game.ranking.rank`,
    `current_effects` "none" matches the localized `common.none`
  - status-bar widgets keyboard-operable (role=button, tabindex, Enter/Space)
- 2026-12-30 — th-TH locale fully translated (Phase 4b):
  - modules 60 files / 1432 entries (1410 Thai + 22 token-only),
    game_configs_modules 27 files / 1120 entries, web JSON 12 files /
    916 strings (897 Thai + 19 token-only), templates 29 files (all
    carry the §3 Thai-output policy lines), world_secret CSVs 25 + 144
    cells; LC_MESSAGES rebuilt
  - term drift normalized: สายธรรม (orthodoxy), ขงจื่อ (Confucius),
    กู่ (蛊 Gu), เผ่าเต่า (turtle yao); battle.po keeps source
    punctuation (no 「」 brackets)
  - Tool/thai-glossary/validate_locale.py (parity/placeholders/CJK/leak
    checker) + Docs/thai/TRANSLATION-WORKFLOW.md; THAI_STYLE approved
    + README status updated
  - tests: 92 locale/CSV tests, full backend 2045 passed / 2 skipped,
    frontend 77 files / 599 tests, tsc clean, vite build ok
- 2026-12-30 — th-TH locale skeleton (Phase 4):
  - registry.json: th-TH entry (ไทย / html_lang th / enabled)
  - static/locales/th-TH from en-US (60 modules, 27 game_configs_modules,
    29 templates, 4 game_configs) + LC_MESSAGES built; web locales 12 JSON
  - name CSVs from zh-CN names: 1116 given (100% pinyin match) + 98
    surnames (83 single, 15 compound) via pongcool Mandarin→Thai rules
  - uses_space_separated_names: th connected; new unit test
  - Tool/thai-glossary/pinyin_to_thai.py + make_name_csvs.py
- 2026-12-30 — Thai glossary v2c: 焚诀 -> คัมภีร์เพลิงผลาญ (attested ด้านเพลิงผลาญ rendering, R3).
- 2026-12-30 — Thai research reports published (R1/R2/R3) + R3 rules
  in THAI_STYLE: full names written as one Thai word (หานลี่, เซียวเหยียน,
  เย่ฟาน...), Royal Society Mandarin; register ข้า/เจ้า/ท่าน (never
  ฉัน/ผม/คุณ/ครับ), หรือ not ไหม, ซิ/เถิด/ขอรับ; units จั้ง/ลี้/ชุ่น/
  ชั่วยาม/ตำลึง/ก้าว; Docs/thai/research/ holds the three reports.
- 2026-12-30 — Thai glossary v2b (R2 evidence, 7 more rows):
  内门/外门弟子 -> ศิษย์สายใน/ศิษย์สายนอก, 功法 -> เคล็ดวิชา,
  气运 -> โชควาสนา (2 rows), 天道 -> เต๋าสวรรค์; THAI_STYLE + TERMS
  updated (妖族 เผ่าอสูร, 洞府 ถ้ำบำเพ็ญเพียร; สมบัติวิเศษ/โอสถทะลวงขั้น/
  สัตว์อสูร/ดินแดนลับ/วาสนา confirmed by the second corpus).
- 2026-12-30 — Thai glossary v2 (Phase 2b, research-based):
  - `src/docs/glossary.csv` `thai` column revised from real Thai xianxia
    prose (4 thai-novel.com novels + Sanook คัมภีร์วิถีเซียน, ~1.1M chars):
    กลั่นลมปราณ, ทะลวงขั้น (+ 9 derived rows), จิตมาร (Sanook ch22),
    สัตว์อสูร, ผู้บำเพ็ญอิสระ, คู่บำเพ็ญ — 17 rows; kept where attested:
    ขอบเขต, รากวิญญาณ, ผู้บำเพ็ญ, โอสถ, หินวิญญาณ, อายุขัย, ปิดด่าน,
    สำนัก, ผู้อาวุโส, ศิษย์, ค่ายกล, ยันต์, ช่วงต้น/กลาง/ปลาย
  - `Docs/thai/TERMS.md`: v1 vs attested counts vs v2 + confidence;
    `Docs/THAI_STYLE.md` rewritten to v2 (core table, name rules,
    template policy, register, name-joining gotcha)
- 2026-12-30 — Number tween (Phase 3): `useTweenedNumber` composable
  (+6 tests) applied to the avatar stats grid (luck, spirit stones, sect
  contribution, battle strength) with `tabular-nums`.
- 2026-12-30 — Event stream slide-in + i18n cleanups (Phase 3):
  - `EventStreamList`: row `event-row-in` animation; hardcoded `世界` →
    `common.world`; separator `、` → `common.list_separator`
  - `common.json` ×7: `world`, `list_separator`; `LocaleSwitcher`:
    `tr-TR` → TR, `th-TH` → ไทย
- 2026-12-30 — Fix: StatusBarPanels modal leave animation: keep the modal
  mounted until after-leave (`panelVisible` + `@after-leave`); NModal
  stub + 3 tests for the leave flow.
- 2026-12-30 — UI transitions (Phase 3):
  - overlay/panel enter+leave via `<Transition>` + global `.motion-*`
    classes: SystemMenuShell, LoadingOverlay (App), InfoPanel, the 3
    Teleport panels (SecondaryPopup, AvatarAdjustPanel,
    AvatarPortraitPanel), LlmHelpModal, AvatarObjectiveModal
- 2026-12-30 — Thai research (Phase 2b) — glossary v1 superseded, v2 after this:
  - `Docs/thai/`: knowledge base — `SOURCES.md` (owner links, repos, live
    novel usage evidence), `NAME-TRANSLITERATION.md` (Mandarin→Thai rules:
    initials/tones/finals, transliterate-vs-translate, legacy Teochew/Hokkien
    forms), `TERMS.md` (v1 vs attested Thai per term), `TOOLS.md`
  - `Tool/`: vendored references — `kien-thai` (Thai-writing skill),
    `novel-translator` (glossary-locked Thai novel translator),
    `aphra` (multi-stage translation agent; `aux/` → `aux_win/` for Windows);
    `Tool/README.md` (commit pins + licenses), `Tool/thai-glossary/validate.py`
  - read only, not vendored (no license): pongcool/chinese-thai-transliteration,
    Zerozking556/wuxia-thai-subtitles-skill — summarized in `Docs/thai/`
- 2026-12-30 — Fix: `AvatarDetail.vue` icons — removed the malformed
  dead `@media` block and restored the `--icon-url` mask rule for
  `.adjust-icon`, `.section-title-icon`, `.inline-icon` (7 icons were
  unstyled; the build CSS warning is gone).
- 2026-12-30 — UI foundation (Phase 3):
  - `style.css`: motion tokens + shared `<Transition>` classes
    (`.motion-fade/-pop/-slide-right/-overlay`), `html[lang="th"]` font
    stack with bundled Noto Sans Thai variable + `line-height: 1.65`,
    `prefers-reduced-motion` reset
  - app identity: `index.html` `lang="zh-CN"` + `./favicon.ico`
    (`assets/icon.ico`, `vite.svg` removed); `common.app_title` in all
    7 locales; `applyUiLocale` sets `document.title`
  - new dependency `@fontsource-variable/noto-sans-thai@6.0.0` (OFL)
- 2026-12-30 — Thai glossary draft (Phase 2, awaiting owner approval):
  - `src/docs/glossary.csv`: new `thai` column — 567/567 terms (core by
    the orchestrator; the long tail by 7 parallel deepseek-workers);
    consistency checks against the core pass 0 issues; the 9 existing
    columns byte-identical
  - `Docs/THAI_STYLE.md`: name style (Thai-script transliteration for
    people/sect proper nouns, meaning translation for
    techniques/items), core-term table, template language rule,
    register/pronouns — marked DRAFT for approval
  - `Docs/CHANGES.md`: first row (`src/docs/glossary.csv`)
- 2026-12-30 — Setup + baseline (Phase 1b):
  - py 3.11.9 venv at the repo root (`.venv`, git-ignored),
    `pip install -r src/requirements.txt pytest-xdist`; `npm ci` in
    `src/web` (Node 24.19.0 / npm 11.17.0)
  - baseline before any change: backend 1944 passed / 2 skipped (82 s);
    frontend tsc clean, 76 files / 590 tests, build OK (1 CSS warning)
  - `Docs/HOW_TO_RUN.md` (both shells, data-root hash gotcha, LLM
    settings, verify + baseline), `Docs/ARCHITECTURE.md` (module map,
    data flow, decisions), `Docs/PLAN_NOTES.md` (phase, pins, baseline)
  - LLM profile saved to the dev data root: local 8080, OpenAI format,
    model `qwen4-35b-a3b-gsq-rco-iq3_xxs`, no key, concurrency 4
  - boot verified in Git Bash + PowerShell: prod build and `--dev`
    (Vite 5173), `test_mode` game start → `ready`, 9 avatars, events
- 2026-12-30 — Repo linked to
  [github.com/DotJumpDot/Sovereign_Glance](https://github.com/DotJumpDot/Sovereign_Glance):
  - root git repo initialized in house style (`git init -b main`); house
    scaffold + `Docs/HANDOFF.md` imported as the first commit
  - upstream [4thfever/cultivation-world-simulator](https://github.com/4thfever/cultivation-world-simulator)
    `main` @ `d6a20ae9` (v4.2.1) added as the `src/` subtree with its full
    history (1,256 commits, merge commit; `git subtree pull` ready)
  - real `README.md` (what it is, status, run, CC BY-NC-SA 4.0
    attribution to 4thfever, upstream-update recipe); `AGENTS.md`
    "What this repo is" filled; `Docs/CHANGES.md` opened with the
    upstream pin (`src/` byte-identical, no row yet)
- 2026-12-30 — Docs: add `Docs/HANDOFF.md` — first-session handoff written
  before the folder rename to `Sovereign_Glance`: project review findings,
  license verdict (CC BY-NC-SA 4.0), setup and repo-linking plan, open
  decisions. No code touched, nothing installed.
- 2026-10-26 — Base project scaffold: README, AGENTS.md (house rules +
  commit & push style contract), CHANGELOG, `Docs/` starter set (index,
  architecture, how-to-run, plan notes, handoff), .gitignore; initial
  commit made in the house style via `git commit -F`.
