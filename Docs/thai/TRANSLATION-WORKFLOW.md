# Translation workflow (th-TH locale build)

How the Thai locale was produced (2026-12-30) — repeatable for pin bumps
or future additions.

## Files & order

1. **Registry** — `src/static/locales/registry.json` is the single source
   of truth (`th-TH`, label `ไทย`, `html_lang: th`, `enabled: true`).
   Rust/TS auto-discover from it (`locale_registry.py`, `web/src/locales/registry.ts`).
2. **Skeleton** — copy `en-US` → `th-TH` for `modules/` (60),
   `game_configs_modules/` (27), `templates/` (29), `game_configs/` (4),
   and `web/src/locales/` (12 JSON). PO headers → `Language-Team: th-TH`,
   `Language: th_TH`.
3. **Names CSV** — `Tool/thai-glossary/make_name_csvs.py`:
   zh-CN names + `pypinyin` (TONE3) → `pinyin_to_thai.py` (pongcool
   Mandarin→Thai rules). Polyphones are resolved by matching the en-US
   pinyin spelling (`heteronym` search). Output: 1116 given names +
   98 surnames (83 single, 15 compound).
4. **Translate content** — bundles of files to parallel workers:
   - `modules/*.po` ×60 (1432 entries) → 6 bundles
   - `game_configs_modules/*.po` ×27 (1120 entries) → 5 bundles
   - `web/src/locales/th-TH/*.json` (916 strings) → 3 bundles
   - `templates/*.txt` ×29 → 3 bundles
   - `game_configs/world_secret*.csv` → 1 bundle
   Worker brief: `.git/zth/BRIEF.md` (scratch): en-US→Thai; msgstr only;
   placeholders exact; no Chinese; glossary (`src/docs/glossary.csv`
   `thai` column) binding; `*_NAME` keys looked up via zh-CN file →
   glossary; template language-rule lines from `Docs/THAI_STYLE.md` §3;
   JSON keys stay; template `{{ }}` + JSON fields stay.
   The two §3 policy lines were added to **all 29 templates** (en-US
   only had them in `sect_decider` / `sect_thinker`).
5. **Validate** — `Tool/thai-glossary/validate_locale.py`:
   PO msgid parity vs en-US, non-empty msgstr, no CJK, placeholder
   multiset equal (msgid↔msgstr; for game_configs en↔th), JSON key
   deep-equality + placeholders + no CJK, templates placeholders +
   `{{` count + Thai present, secrets CSV ids/rows; prints progress
   (strings still equal to en-US).
6. **Normalize** — after all bundles land, grep for term drift across
   every th-TH file and unify (done 2026-12-30): orthodoxy →
   `สายธรรม` (`สายบำเพ็ญ`/`ลัทธิ` unified), Confucius → `ขงจื่อ`
   (`ขงจื๊อ` unified), 蛊 Gu → `กู่` (`กวู่` unified), turtle yao →
   `ผู้บำเพ็ญเผ่าเต่า`; token-only `battle.po` format strings keep the
   en-US punctuation (`[` `]`, `:` — no `「」`).
7. **Build MO** — `python tools/i18n/build_mo.py` (from `src/`) merges
   `modules/` → `LC_MESSAGES/messages.{po,mo}` and
   `game_configs_modules/` → `LC_MESSAGES/game_configs.{po,mo}`.
8. **Tests** — from `src/`:
   `pytest tests/test_frontend_locales.py tests/test_backend_locales.py
   tests/test_i18n_modules.py tests/test_language.py
   tests/test_csv_loading.py tests/test_locale_leaks.py` (2026-12-31:
   96 passed) + full `pytest -m "not docker" -n auto --dist loadfile`
   (2051 passed, 2 skipped); `cd web && npm run type-check && npm run
   test && npm run build` (80 files / 622 tests, tsc clean, build ok).
9. **Content that bypassed the catalog** (added 2026-12-31): the three
   map presets carry `region_overrides` in Chinese in `map.json` — they
   resolve through `MAP_REGION_<MAP>_<ID>_{NAME,DESC}` in
   `modules/map.po` (132 entries per locale); yao surnames through
   `RACE_SURNAME_*` in `modules/race.po`; save-file `game_time` through
   `date_format_year_month`. `tests/test_locale_leaks.py` guards all
   three. When upstream adds a preset override, add the keys to all 8
   `map.po` files and rebuild.

## Hard rules that tests enforce

- All enabled locales share the **exact same JSON key sets** (vs zh-CN).
- Global PO `msgid` set identical across locales (no missing / extra).
- Template file names must include every zh-CN template (extras allowed).
- No duplicate msgids in merged `messages.po`.
- No Chinese `msgstr` in non-Chinese locales (critical-race check).
- PO `msgid` stays English; `msgstr` holds the Thai.
- Never edit `LC_MESSAGES/*.po` by hand — always rebuild via `build_mo.py`.

## Name joining

`src/i18n/locale_registry.py` `uses_space_separated_names()`: `th` is
connected (like zh/ja/ko) — Thai editions write `หานลี่` as one word.
Covered by `tests/test_language.py::test_space_separated_names_by_locale`.

## Adding a new locale later

Follow `src/docs/i18n-add-locale.md`; the extra pieces from this build
worth repeating: (`names` transliteration tool, `validate_locale.py`,
and the `uses_space_separated_names` check if the language joins names
without spaces).
