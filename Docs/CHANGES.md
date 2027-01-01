# Changes vs upstream

One line per file modified under `src/` against the upstream pin.
A commit that touches a file under `src/` adds or updates its row here
in the same commit, so this page always answers "what is ours?".

**Upstream pin:** [4thfever/cultivation-world-simulator](https://github.com/4thfever/cultivation-world-simulator)
`main` @ `d6a20ae929a3b17e4e05982ae74cd05c0aa57961` (v4.2.1), imported
2026-12-30 as a full-history subtree in merge commit `01dac169`
(`src/` tree `438275c5ce5eeda809eac706de215428e92d2bf5`).

## Files changed under `src/`

| File | Since | What changed |
|---|---|---|
| `src/docs/glossary.csv` | 2026-12-30 (Phase 2) | new `thai` column (10th col) — 567/567 terms; **v2** (Phase 2b): 25 rows revised from real Thai novel corpora (R1: กลั่นลมปราณ, ทะลวงขั้น + 9 derived, จิตมาร ×3, สัตว์อสูร ×2, ผู้บำเพ็ญอิสระ, คู่บำเพ็ญ; R2: ศิษย์สายใน/นอก, เคล็ดวิชา ×2, โชควาสนา ×2, เต๋าสวรรค์; v2c: 焚诀 -> คัมภีร์เพลิงผลาญ); existing 9 columns untouched — approved by owner 2026-12-30 |
| `src/static/locales/registry.json` | 2026-12-30 (Phase 4) | add `th-TH` locale entry (ไทย, html_lang `th`, enabled) |
| `src/static/locales/th-TH/` (new) | 2026-12-30 (Phase 4) | th-TH locale — fully translated from en-US with the glossary: 60 `modules/*.po` (1432 entries: 1410 Thai + 22 token-only), 27 `game_configs_modules/*.po` (1120 entries), 29 `templates/*.txt` (all carry the §3 Thai-output policy lines), `game_configs/` (`given_name.csv` 1116 rows + `last_name.csv` 98 rows from zh-CN via pinyin→Thai; `world_secret.csv` 25 cells + `world_secret_fragment.csv` 144 cells), LC_MESSAGES rebuilt (`messages` + `game_configs`); `uses_space_separated_names` th connected; term drift normalized (สายธรรม, ขงจื่อ, กู่, เผ่าเต่า) |
| `src/web/src/locales/th-TH/` (new) | 2026-12-30 (Phase 4) | 12 JSON files, keys = en-US — 916 strings (897 Thai + 19 token-only: `HP`, preset names, `{value}` …) |
| `src/src/i18n/locale_registry.py` | 2026-12-30 (Phase 4) | `uses_space_separated_names`: `th` connected like zh/ja/ko |
| `src/tests/test_language.py` | 2026-12-30 (Phase 4) | +`test_space_separated_names_by_locale` |
| `src/web/src/style.css` | 2026-12-30 (Phase 3) | motion tokens (`--motion-fast/normal/slow`, `--ease-out/in-out`), shared `<Transition>` classes (`.motion-fade`, `.motion-pop`, `.motion-slide-right`, `.motion-overlay`), `html[lang="th"]` font stack + `line-height: 1.65`, global `prefers-reduced-motion` reset ; **2026-12-31 (Phase 5a):** font plumbing — `--thai-font` / `--app-font-family`, `html[data-thai-font=…]` rules per face, `html body { font-family: var(--app-font-family) }` (Naive UI's static preflight pins `body` to `v-sans, system-ui` and was overriding the Thai stack), `.font-option*` picker styles |
| `src/web/src/main.ts` | 2026-12-30 (Phase 3) | import `@fontsource-variable/noto-sans-thai` before `style.css` ; **2026-12-31 (Phase 5a):** imports `./fonts.css` (all bundled faces) instead of the single Noto import |
| `src/web/index.html` | 2026-12-30 (Phase 3) | `lang` `en` → `zh-CN` (matches default locale); favicon `./vite.svg` → `./favicon.ico` |
| `src/web/public/favicon.ico` | 2026-12-30 (Phase 3) | new — copied from upstream `assets/icon.ico`; `src/web/public/vite.svg` deleted |
| `src/web/package.json` + `package-lock.json` | 2026-12-30 (Phase 3) | add `@fontsource-variable/noto-sans-thai@6.0.0` (OFL Thai webfont, bundled); **2026-12-31 (Phase 5):** add `thai-break@1.5.0` (Apache-2.0 Thai word segmenter + 175 KB DAWG dictionary) and six OFL Thai faces for the Settings font picker — `@fontsource/prompt`, `kanit`, `sarabun`, `chakra-petch` @6.0.2, `ibm-plex-sans-thai` @6.0.0, `@fontsource-variable/noto-serif-thai` @6.0.1 |
| `src/web/src/locales/<lang>/common.json` (all 7) | 2026-12-30 (Phase 3) | add `app_title` key (localized page title) |
| `src/web/src/stores/setting.ts` | 2026-12-30 (Phase 3) | `applyUiLocale` also sets `document.title` from `common.app_title` ; **2026-12-31 (Phase 5a):** `thaiFont` state + `setThaiFont` (patches `ui.thai_font`, rolls back on error), `applyThaiFont` on every `applySettings` ; **2026-12-31 (Phase 5b):** `applyUiLocale` starts the Thai line-breaker for `th` and stops it otherwise |
| `src/web/src/components/game/panels/info/AvatarDetail.vue` | 2026-12-30 (Phase 3) | Fix: remove malformed dead `@media` block at the end of `<style>`; restore the `--icon-url` mask rule for `.adjust-icon`, `.section-title-icon`, `.inline-icon` (7 icons were unstyled; the build CSS warning is gone) |
| `src/web/src/components/SystemMenuShell.vue` | 2026-12-30 (Phase 3) | root overlay wrapped in `<Transition name="motion-overlay">` ; **2026-12-31 (Phase 5c):** menu tabs `min-width: 0`, labels ellipsize instead of pushing out of the bar |
| `src/web/src/App.vue` | 2026-12-30 (Phase 3) | `<LoadingOverlay>` wrapped in `<Transition name="motion-overlay">` |
| `src/web/src/components/game/panels/info/InfoPanelContainer.vue` | 2026-12-30 (Phase 3) | `.info-panel` wrapped in `<Transition name="motion-slide-right">` ; **2026-12-31 (Phase 5c):** nickname corner quotes come from `common.quote_open/quote_close` |
| `src/web/src/components/game/panels/info/components/SecondaryPopup.vue` | 2026-12-30 (Phase 3) | `.secondary-panel` wrapped in `<Transition name="motion-pop">` inside `<Teleport>` |
| `src/web/src/components/game/panels/info/components/AvatarAdjustPanel.vue` | 2026-12-30 (Phase 3) | `.adjust-panel` wrapped in `<Transition name="motion-pop">` inside `<Teleport>` (inner block re-indented) |
| `src/web/src/components/game/panels/info/components/AvatarPortraitPanel.vue` | 2026-12-30 (Phase 3) | `.portrait-panel` wrapped in `<Transition name="motion-pop">` inside `<Teleport>` |
| `src/web/src/components/game/panels/system/LLMConfigPanel.vue` | 2026-12-30 (Phase 3) | `<LlmHelpModal v-if>` wrapped in `<Transition name="motion-fade">` |
| `src/web/src/components/game/panels/info/AvatarDetail.vue` | 2026-12-30 (Phase 3) | `<AvatarObjectiveModal v-if>` wrapped in `<Transition name="motion-fade">` |
| `src/web/src/components/layout/StatusBarPanels.vue` | 2026-12-30 (Phase 3) | Fix: `:show="panelVisible"` instead of constant `true`; close only sets show=false; `@after-leave` clears `activePanel` (guarded against reopen during leave) — modal leave animation can play |
| `src/web/src/__tests__/components/StatusBar.test.ts` | 2026-12-30 (Phase 3) | NModal stub models the leave lifecycle; +3 leave-flow tests (29 total) |
| `src/web/src/components/game/EventStreamList.vue` | 2026-12-30 (Phase 3) | row slide-in keyframes `event-row-in`; hardcoded `世界` → `t('common.world')`; tooltip separator → `t('common.list_separator')`; uses `useI18n` ; **2026-12-31 (Phase 5c):** subject chips up to 150px under `:lang(th)` (Thai sect names were cut at 92px) |
| `src/web/src/locales/<lang>/common.json` (all 7) | 2026-12-30 (Phase 3) | add `world`, `list_separator` keys |
| `src/web/src/components/common/LocaleSwitcher.vue` | 2026-12-30 (Phase 3) | short labels: `tr-TR` → `TR`, `th-TH` → `ไทย` |
| `src/web/src/__tests__/components/game/panels/EventPanel.test.ts` | 2026-12-30 (Phase 3) | fixtures gain `world` / `list_separator` keys |
| `src/web/src/composables/useTweenedNumber.ts` | 2026-12-30 (Phase 3) | new — rAF ease-out cubic number tween (`duration` 320 ms, reduced-motion aware, onScopeDispose cancel) |
| `src/web/src/__tests__/composables/useTweenedNumber.test.ts` | 2026-12-30 (Phase 3) | new — 6 tests (fakes `performance` + rAF locally) |
| `src/web/src/components/game/panels/info/avatar-detail/AvatarStatsGrid.vue` | 2026-12-30 (Phase 3) | tween `luck`, `magic_stone`, `sect_contribution`, `base_battle_strength`; `tabular-nums` on stat values |
| `src/web/src/utils/mapStyles.ts` | 2026-12-30 (Phase 3b) | `usesCompactMapLabels` treats `th` like zh/ja (no 16-char truncation/wrap of Thai region names); new `getCanvasFontFamily(locale)` → Noto Sans Thai Variable first for `th`, YaHei for the rest ; **2026-12-31 (Phase 5a):** `getCanvasFontFamily` follows the selected Thai face (reads `currentThaiFont` / `thaiFontLoadEpoch`) |
| `src/web/src/components/game/AnimatedAvatar.vue` | 2026-12-30 (Phase 3b) | avatar name Pixi text uses `getCanvasFontFamily(locale)` (Thai names render in the bundled Thai webfont) |
| `src/web/src/components/game/roleplay/RoleplayInteractionHistory.vue` | 2026-12-30 (Phase 3b) | Fix: marker fallbacks `'你'`/`'对方'` → `t('game.roleplay.fallback.avatar_name')` / `t('...counterpart_name')` |
| `src/web/src/composables/useAvatarDetailPanel.ts` | 2026-12-30 (Phase 3b) | Fix: ranking label uses `t('game.ranking.rank')` instead of hardcoded `Rank`; `current_effects` "none" check also matches localized `t('common.none')` ; **2026-12-31 (Phase 5c):** relation friendliness suffix uses ASCII parentheses |
| `src/web/src/components/layout/StatusWidget.vue` | 2026-12-30 (Phase 3b) | triggers are keyboard-operable: `role="button"`, `tabindex="0"`, Enter/Space emit `trigger-click` |
| `src/web/src/__tests__/utils/mapStyles.test.ts` | 2026-12-30 (Phase 3b) | th compact-script + Thai canvas font tests (9 tests) |
| `src/web/src/__tests__/components/StatusWidget.test.ts` | 2026-12-30 (Phase 3b) | keyboard-operability test (9 tests) |
| `src/web/src/__tests__/components/game/roleplay/RoleplayViews.test.ts` | 2026-12-30 (Phase 3b) | i18n plugin for the history mount + localized fallback speaker-label test (8 tests) |
| `src/web/src/__tests__/composables/useLlmAndAvatarDetailPanels.test.ts` | 2026-12-30 (Phase 3b) | localized rank label + localized "None" effects test (10 tests) ; **2026-12-31 (Phase 5c):** fixture follows the ASCII parentheses |
| `src/web/src/composables/useGameControl.ts` | 2026-12-30 (Phase 3c) | Space toggles pause/resume (only when initialized, menu closed, target is not an input/textarea/select/button/link/contenteditable, no modifier/repeat; `preventDefault`); Escape unchanged |
| `src/web/src/App.vue` | 2026-12-30 (Phase 3c) | pause button `aria-label` + `aria-keyshortcuts="Space"`; menu button gets `title`/`aria-label` (`ui.system_menu`); pause indicator `role="status" aria-live="polite"` + pulsing dot on `.pause-text::before` (`pause-pulse` keyframes) ; **2026-12-31 (Phase 5a):** `themeOverrides.common.fontFamily = var(--app-font-family)` so Naive UI components use the app stack |
| `src/web/src/__tests__/composables/useGameControl.test.ts` | 2026-12-30 (Phase 3c) | +2 Space shortcut tests (10 total) |
| `src/src/utils/llm/connectivity.py` | 2026-12-30 (Phase 3d) | LLM connectivity errors via `t()`: six `LLM configuration incomplete: …` validation strings + `Normal/Fast model connection failed: {error}` (was hardcoded Chinese) |
| `src/src/server/init_runtime.py` | 2026-12-30 (Phase 3d) | init-time LLM connectivity errors via `t()` (incomplete Base URL / normal model / API Key, `Connection failed: {error}`, Normal/Fast model failure, `Connectivity check error: {error}`) |
| `src/src/server/api/settings.py` | 2026-12-30 (Phase 3d) | HTTP 500 details `Test failed: {error}` / `Save failed: {error}` via `t()` |
| `src/static/locales/<lang>/modules/public_api.po` (all 8) | 2026-12-30 (Phase 3d) | +12 LLM connectivity error msgids per locale (zh-CN keeps the exact previous Chinese strings, zh-TW/en-US/vi-VN/ja-JP/fr-FR/tr-TR/th-TH translated); `LC_MESSAGES/messages.{po,mo}` rebuilt for all 8 |
| `src/web/src/fonts.css` (new) | 2026-12-31 (Phase 5a) | `@font-face` imports of the bundled faces: Noto Sans Thai Variable, Noto Serif Thai Variable, Prompt/Kanit/Sarabun/IBM Plex Sans Thai/Chakra Petch (thai + latin subsets, weights 400–700) — all OFL-1.1 |
| `src/web/src/utils/thaiFonts.ts` (new) | 2026-12-31 (Phase 5a) | `THAI_FONTS` registry (7 ids → families), `normalizeThaiFont`, `applyThaiFont` (sets `html[data-thai-font]`, awaits `document.fonts.load`, bumps `thaiFontLoadEpoch`) |
| `src/web/src/components/settings/SettingsPanel.vue` | 2026-12-31 (Phase 5a) | new **Thai font** row (`n-select`, each option drawn in its own face with a Thai sample); slider rows shrink-wrap their labels (no more overlap); panel 760px wide under `:lang(th)` |
| `src/web/src/assets/icons/ui/lucide/type.svg` (new) | 2026-12-31 (Phase 5a) | Lucide `type` icon for the font row |
| `src/web/src/locales/<lang>/ui.json` (all 8) | 2026-12-31 (Phase 5a) | +`thai_font`, `thai_font_desc` |
| `src/web/src/types/api.ts` | 2026-12-31 (Phase 5a) | `UISettingsDTO.thai_font?` + patch type |
| `src/src/config/settings_schema.py` | 2026-12-31 (Phase 5a) | `UISettings.thai_font` (default `noto-sans-thai`, pattern `^[a-z0-9-]{1,40}$`) + patch field |
| `src/src/config/settings_service.py` | 2026-12-31 (Phase 5a) | `patch_settings` applies `ui.thai_font` |
| `src/tests/test_settings_service.py` | 2026-12-31 (Phase 5a) | +2 tests: thai_font patch keeps other ui fields / old settings.json falls back to the default; malformed ids rejected |
| `src/web/src/__tests__/utils/thaiFonts.test.ts` (new), `__tests__/components/SettingsPanel.test.ts` (new), `__tests__/stores/setting.test.ts` | 2026-12-31 (Phase 5a) | font registry, `<html>` data attribute + canvas stack, picker options + `setThaiFont`, store save/fallback — +8 tests
| `src/web/src/utils/thaiLineBreak.ts` (new) | 2026-12-31 (Phase 5b) | ZWSP break-opportunity layer: `thai-break` Viterbi segmenter (browser-safe submodules, dictionary fetched via `?url`), custom dictionary (`DOMAIN_WORDS` + `data/thaiDomainWords.ts`), `MutationObserver` on `document.body`, skips inputs/`contenteditable`/`pre`/`code`/Naive textarea mirrors/`[data-thai-break=off]`; off in unit tests |
| `src/web/src/data/thaiDomainWords.ts` (new, generated) | 2026-12-31 (Phase 5b) | 1,094 person names + 620 game terms fed to the segmenter so names stay whole (ซ่ง|หลิง) — generated by `Tool/thai-glossary/build_domain_words.py` |
| `src/web/src/__tests__/utils/thaiLineBreak.test.ts` (new) | 2026-12-31 (Phase 5b) | 8 tests against the real dictionary: boundaries only, compounds kept, domain terms and names, mixed content unchanged, observer start/skip/re-segment/stop
| `src/web/src/components/game/panels/system/GameStartPanel.vue` | 2026-12-31 (Phase 5c) | Thai: label column 160 → 200px (`--label-width`), panel 600 → 720px, tip indent follows the label width — labels no longer wrap in a narrow column
| `src/web/src/components/layout/StatusBar.vue` | 2026-12-31 (Phase 5c) | top bar wraps its widgets onto a second row instead of scrolling out (title shrinks with an ellipsis, bar height auto) — Thai widgets no longer collide with the title or the GitHub link
| `src/web/src/components/game/panels/EventPanel.vue` | 2026-12-31 (Phase 5c) | header wraps; filters `flex: 1 1 96px` (96–130px) instead of fixed 120px; roleplay lock chip wraps instead of ellipsizing
| `src/web/src/components/game/panels/info/avatar-detail/AvatarStatsGrid.vue` | 2026-12-31 (Phase 5c) | Thai: two 150px columns instead of three 90px ones
| `src/web/src/components/LoadingOverlay.vue`, `SplashLayer.vue` | 2026-12-31 (Phase 5c) | `:lang(th)` letter-spacing 0.02em on titles/labels (CJK tracking detached Thai vowel and tone marks)
| `src/web/src/components/game/RoleplayDock.vue`, `roleplay/RoleplayDockHeader.vue`, `roleplay/RoleplaySectionHeader.vue`, `roleplay/RoleplayInteractionHistory.vue` | 2026-12-31 (Phase 5c) | dock 214 → 236px with scrollable body; collapse button auto width; notice 2-line clamp + `title`; captions/markers wrap instead of ellipsizing; history marker column `minmax(88px, max-content)`
| `src/web/src/components/game/panels/WorldInfoModal.vue`, `WorldSecretModal.vue`, `DeceasedModal.vue`, `DynastyOverviewModal.vue`, `HiddenDomainOverviewModal.vue` | 2026-12-31 (Phase 5c) | label tracks → `minmax(Xpx, max-content)`, nowrap dropped on translated meta, deceased table headers wrap (820px under `:lang(th)`); hardcoded `：` → `common.colon`
| `src/web/src/components/game/panels/info/POIDetail.vue`, `info/components/EntityRow.vue`, `info/avatar-detail/AvatarEffectsSection.vue`, `info/avatar-detail/AvatarObjectivesBlock.vue`, `panels/system/CreateAvatarPanel.vue` | 2026-12-31 (Phase 5c) | kv grids `minmax(76px, max-content)`; entity names 2-line clamp; effects source column max-content; oracle quotes via `common.quote_open/close`; form `label-width="auto"`
| `src/web/src/composables/useRegionDetailPanel.ts`, `useCreateAvatarPanel.ts` | 2026-12-31 (Phase 5c) | `、` / `（）` hardcoded punctuation → `common.list_separator` / ASCII parentheses
| `src/web/src/locales/<lang>/common.json` (all 8) | 2026-12-31 (Phase 5c) | +`colon`, `quote_open`, `quote_close` (zh `：` `「」`, th `: ` `“”`, fr ` : ` `« »` …)
| `src/web/src/__tests__/components/game/RoleplayDock.test.ts`, `__tests__/components/game/panels/DynastyOverviewModal.test.ts`, `__tests__/components/game/panels/info/AvatarDetail.test.ts`, `__tests__/composables/useDetailPanelComposables.test.ts` | 2026-12-31 (Phase 5c) | follow the dock height (236/286) and the catalog punctuation fixtures
| `src/src/classes/race.py` | 2026-12-31 (Phase 5d) | yao surnames go through the catalog: `RACE_SURNAME_{FOX,WOLF,BIRD,SNAKE,TURTLE}` keys (was hardcoded `狐 狼 鸟 蛇 龟`, so Thai games showed `蛇ซี`); falls back to the Chinese when a catalog lacks the key |
| `src/static/locales/<lang>/modules/race.po` (all 8) | 2026-12-31 (Phase 5d) | +5 `RACE_SURNAME_*` msgids (th `จิ้งจอก หมาป่า นก งู เต่า`, en `Fox Wolf Bird Snake Turtle` …) |
| `src/src/run/load_map.py` | 2026-12-31 (Phase 5d) | map-preset `region_overrides` (66 names + 66 descriptions in the 3 presets, Chinese only) resolve through `MAP_REGION_<MAP>_<ID>_{NAME,DESC}` in `build_map_from_source`, so region objects and `/api/v1/query/world/map` follow the content locale; the raw Chinese stays the fallback |
| `src/static/locales/<lang>/modules/map.po` (all 8) | 2026-12-31 (Phase 5d) | +132 `MAP_REGION_*` msgids per locale (names + descriptions of every preset override; th follows the glossary — ที่ราบตะวันออกเฉียงใต้, ทุ่งหญ้าจงโจว, ถ้ำบำเพ็ญเพียรธาตุทอง …) |
| `src/static/locales/<lang>/LC_MESSAGES/messages.{po,mo}` (all 8) | 2026-12-31 (Phase 5d) | rebuilt with `tools/i18n/build_mo.py` for the race + map entries |
| `src/src/sim/save/sections/save_sections.py` | 2026-12-31 (Phase 5d) | save metadata `game_time` uses `date_format_year_month` instead of hardcoded `年…月` (Thai list showed `150年1月`) |
| `src/tests/test_locale_leaks.py` (new) | 2026-12-31 (Phase 5d) | 4 tests: yao surname per locale + missing-key fallback, every preset override translated and CJK-free in th/en/vi/fr/tr, save date format
| `src/src/classes/ai_rule.py` (new) | 2027-01-01 (Phase 4) | `RuleBrain(AI)` deterministic policy for `RunConfig.test_mode`: legal actions + params from `get_action_infos`/`build_param_options`, priority policy (heal → breakthrough/cultivate → sect mission → gather/sell → refine/cast → cultivate → 5 % social → alignment), 1–3 action chains seeded by `hash((avatar.id, month_stamp))`, no LLM/network |
| `src/src/sim/simulator_engine/phases/actions.py` | 2027-01-01 (Phase 4) | `get_decision_ai(world)` returns `rule_brain` when `is_world_test_mode(world)` else `llm_ai`; `phase_decide_actions` uses it |
| `src/tests/test_rule_brain.py` (new) | 2027-01-01 (Phase 4) | 19 tests: priority branches, orthodoxy mapping, alignment flavour, determinism, rule-mode selection, 120-tick run with per-tick legal-plan assertions and no provider calls |
| `src/src/server/services/bridge_service.py` (new) | 2027-01-01 (Phase 4) | `BridgeService` + `apply_hero_patch`: `bridge/advance` (ticks in the mutation lock, fast-forward for long spans, digest cursor/cap, sects/avatars/hero DTOs, roleplay auto-pass) and `bridge/set-hero` |
| `src/src/sim/calendar_fast_forward.py` (new) | 2027-01-01 (Phase 4) | `fast_forward_calendar(world, months)`: bulk aging/births/phenomena/city growth/passive recovery/old-age deaths for skipped months, no action phases |
| `src/src/sim/runtime_capabilities.py` | 2027-01-01 (Phase 4) | `bridge_auto_pass_scope()` ContextVar + `is_bridge_auto_pass_enabled()`; `before_ai_decision` returns `CONTINUE` while a bridge advance steps |
| `src/src/systems/single_choice/engine.py` | 2027-01-01 (Phase 4) | `_maybe_wait_for_roleplay_choice` returns `None` during a bridge advance (choice resolves through the normal path) |
| `src/src/server/api/public_v1/command.py` | 2027-01-01 (Phase 4) | `POST bridge/advance`, `POST bridge/set-hero` + `BridgeAdvanceRequest`/`BridgeSetHeroRequest`/`BridgeHeroPatch`; `GameStartRequest` accepts `avatar_count`/`sect_count`/`map` aliases |
| `src/src/server/services/game_command_service.py` | 2027-01-01 (Phase 4) | `bridge_commands` dependency + `advance_bridge`/`bridge_set_hero` methods |
| `src/src/server/main.py` | 2027-01-01 (Phase 4) | construct `BridgeService(runtime=runtime)` and pass it to `GameCommandDependencies` |
| `src/src/server/public_helpers.py` | 2027-01-01 (Phase 4) | `validate_save_name` also accepts hyphens (e.g. `eg-<id>`) |
| `src/tests/test_eg_bridge.py` (new) | 2027-01-01 (Phase 4) | 17 tests: advance/set-hero happy paths, validation and clean errors, 24-tick truncation + fast-forward, digest cursor, hero idle under roleplay control, Thai payload, mutation-lock serialisation, existing endpoint shapes |
| `src/tests/test_eg_bridge_doc.py` (new) | 2027-01-01 (Phase 4) | 5 tests: every documented method+path exists in the router; bridge request models match the doc fields |
| `src/src/server/services/roleplay_service.py` | 2027-01-01 (Phase 4) | `llm_test_mode_scope(is_world_test_mode(world))` around the LLM calls; rule mode rejects submit-decision / conversation send / conversation end with 400 `TEST_MODE_LLM_UNAVAILABLE` (feature in `details`) before mutating runtime state |
| `src/src/server/services/roleplay_conversation_service.py` | 2027-01-01 (Phase 4) | `TestModeLLMError` is re-raised instead of falling back to a fabricated reply/summary |
| `src/tests/test_roleplay_test_mode.py` (new) | 2027-01-01 (Phase 4) | 5 tests: clean rule-mode errors for decision/send/end with state untouched, normal-mode decision still works, conversation service never fabricates in test mode |
| `src/src/server/services/roleplay_action_display.py` | 2027-01-01 (Phase 4) | hardcoded Chinese direction words and `是`/`否` booleans go through `t()` (`north/south/east/west`, `Yes/No`); move deltas use the localized direction words |
| `src/static/game_configs/goldfinger.csv` | 2027-01-01 (Phase 4) | `name_id` / `desc_id` columns filled with `GOLDFINGER_<KEY>_NAME` / `GOLDFINGER_<KEY>_DESC` |
| `src/static/locales/<lang>/game_configs_modules/persona.po` (all 8) | 2027-01-01 (Phase 4) | +10 msgids per locale (`GOLDFINGER_{CHILD_OF_FORTUNE,BLESSED_WITH_GOOD_FORTUNE,TRANSMIGRATOR,REINCARNATOR,OLD_GRANDPA}_{NAME,DESC}`); zh-CN keeps the original Chinese, th/en/vi/fr/tr/ja/zh-TW translated (th: บุตรแห่งโชควาสนา, บุญวาสนาหนาแน่น, ผู้ข้ามภพ, ผู้เกิดใหม่, คุณปู่ติดกาย) |
| `src/static/locales/<lang>/LC_MESSAGES/game_configs.{po,mo}` (all 8) | 2027-01-01 (Phase 4) | rebuilt with `tools/i18n/build_mo.py` |
| `src/tests/test_roleplay_display_i18n.py` (new) | 2027-01-01 (Phase 4) | 6 tests: Thai action display has no CJK (directions, booleans, move deltas), zh-CN unchanged, goldfinger msgids exist with real translations in every enabled locale, Thai runtime goldfinger objects + structured info are Thai, CSV points at the catalog ids |

## Bumping the pin

```bash
git fetch upstream
git subtree pull --prefix=src upstream main   # --squash = one commit per update
```

Then reconcile every row above, re-run the baseline checks named in
`Docs/HOW_TO_RUN.md`, and commit the merge in house style with a
`CHANGELOG.md` line and the new pin at the top of this file.
