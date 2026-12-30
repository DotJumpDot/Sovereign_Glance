# Plan notes

Phase plan + version pins + deferred ideas. Update as phases complete;
completed phases get their CHANGELOG line on the day they land.

## Current phase

- 2026-12-30 — **Phase 1: repo linked + setup done.** Subtree linked to
  `github.com/DotJumpDot/Sovereign_Glance` (4 house commits on top of
  upstream `d6a20ae9`); py 3.11 venv + `npm ci`; baseline captured;
  tested `test_mode` boot; LLM profile saved for the local 8080 server.
  **Next:** Phase 2 Thai glossary → approval → locale; Phase 3 UX/UI.

## Done

- 2026-12-30 — Phase 0: review only — license verdict (CC BY-NC-SA
  4.0), Thai feasibility, UX/UI holes, repo-linking plan
  ([HANDOFF.md](HANDOFF.md)).
- 2026-12-30 — Phase 1a: repo linked (see CHANGELOG: first commit `562e774`,
  subtree merge `01dac169`, docs `2d906dd6`, gitignore `36d183cb`).
- 2026-12-30 — Phase 1b: setup + baseline (numbers below).

## Baseline (before any change of ours — `src/` == upstream `d6a20ae9`)

- backend: `pytest -m "not docker" -n auto --dist loadfile` →
  **1944 passed, 2 skipped**, 16 warnings (Starlette `httpx` deprecation), 82 s
- frontend: `npm run type-check` clean; `npm run test` → **76 files / 590
  tests passed** (18 s); `npm run build` → 4,184 modules, 7.5 s, one CSS
  warning (malformed `@media` in `AvatarDetail.vue:391-398` — dead rule;
  fix queued in Phase 3)
- boot: prod build and `--dev` both up in ~1 s; `test_mode` game start →
  `ready` (phase 6/6), 9 avatars, events present; verified Git Bash +
  PowerShell.

## Version pins

- upstream pin — `4thfever/cultivation-world-simulator` `d6a20ae9`
  (v4.2.1) — see `Docs/CHANGES.md`
- Python — 3.11.9 via `py -3.11` (default `python` is 3.14.7 — avoid)
- Node — 24.19.0 (upstream CI uses 20); npm 11.17.0
- git — 2.55.0.windows.3 (subtrees)
- LLM (local) — `http://127.0.0.1:8080/v1`, model id
  `qwen4-35b-a3b-gsq-rco-iq3_xxs` when the 131k Strata config is up

## Deferred / ideas

- **Thai glossary approval is a gate** before bulk translation (567
  terms in `src/docs/glossary.csv` + template terminology).
- Thai name style (Thai-script transliteration vs pinyin) — proposed
  Thai-script; confirm with glossary.
- UX/UI pass: transitions, toasts/notice layer, Thai typography
  (font stack + line-height), reduced motion, favicon/title/lang,
  `AvatarDetail.vue` dead icon CSS.
- Offer the Thai locale upstream as a PR (optional, later).
- `npm run smoke:production` (Playwright) not run in the baseline —
  needs browsers installed; optional.
