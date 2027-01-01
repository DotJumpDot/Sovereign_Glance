# Docs index

One topic per file. Keep every page current with reality — a doc that
lies is worse than no doc. Add new pages here when created.

| Doc | What it holds |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the project is built: modules, data flow, decisions |
| [HOW_TO_RUN.md](HOW_TO_RUN.md) | Prereqs, setup, run, verify |
| [PLAN_NOTES.md](PLAN_NOTES.md) | Phase plan, version pins, deferred ideas |
| [CHANGES.md](CHANGES.md) | One line per file modified under `src/` vs the upstream pin |
| [EG_BRIDGE.md](EG_BRIDGE.md) | External GM bridge API: `bridge/advance`, `bridge/set-hero` + the existing endpoints it calls (shapes, envelopes, errors) |
| [THAI_STYLE.md](THAI_STYLE.md) | Thai (th-TH) terminology, name style, register — applied (approved 2026-12-30) |
| [thai/README.md](thai/README.md) | Thai knowledge base: sources, transliteration rules, term evidence, tools, workflow |
| [thai/UI-TYPOGRAPHY.md](thai/UI-TYPOGRAPHY.md) | Thai UI: word breaking, bundled typefaces (font picker), layout rules for longer text |
| [HANDOFF.md](HANDOFF.md) | Where we left off, gotchas, next steps |

House patterns used across our repos (add the ones this project needs):

- `CHANGES.md` — one line per modified file vs an upstream pin (forks
  like DST-Comet); lives in `Docs/`. **Used here** — upstream is the
  `src/` subtree.
- `DESIGN.md` — visual/UX decisions when the project has a UI.
- `QA-*.md` — per-feature QA session logs when verification is manual.
