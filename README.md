# Sovereign Glance

Thai-first, UX-polished build of the **Cultivation World Simulator**
(AI 修仙世界模拟器) — an AI-driven xianxia world simulator. You play
Heaven's Dao: observe the world, nudge it, intervene. Every NPC is an
LLM agent with a personality, memory and relationships, kept credible by
hard rules (realms, spiritual roots, techniques, sects, elixirs,
tribulations).

A web app at the core: Vue 3 + TypeScript + PixiJS map + Naive UI front
end ⇄ WebSocket ⇄ Python FastAPI backend. Upstream's Electron build is
only its Epic Games Store wrapper. Maintained by
[DotJumpDot](https://github.com/DotJumpDot).

## Status

| Goal | State |
|---|---|
| Link the folder to a new GitHub repo, upstream kept as a `src/` subtree | done 2026-12-30 |
| Basic setup on Windows (py 3.11 venv, npm, boots with the local LLM) | done 2026-12-30 — `Docs/HOW_TO_RUN.md` |
| Thai (`th-TH`) locale: UI, content, NPC narration | done 2026-12-30 — glossary v2 + full translation (`Docs/THAI_STYLE.md`, `Docs/thai/`) |
| UX/UI pass: transitions, overlays, Thai typography | done 2026-12-30 |
| Thai UI fit: word breaking, font picker (7 OFL faces), Thai-responsive layouts, no Chinese leaks | done 2026-12-31 — `Docs/thai/UI-TYPOGRAPHY.md` |

## Run it

Short version — full instructions for both shells are in
`Docs/HOW_TO_RUN.md`:

```bash
cd src && python src/server/main.py --dev   # backend + Vite, opens the browser
```

Windows one-click: double-click `start-server.bat` (game) — start the
local model first with `llm\start-qwen4-35b-a3b-SC117-Strata-029-131k.bat`.

Needs an LLM to play. Any OpenAI- or Anthropic-format endpoint is set
on the in-app Settings page; keys persist to the user data directory,
never to the repo. `RunConfig.test_mode` runs on rule-based fallbacks
with zero LLM calls.

## Repo layout

| Path | Purpose |
|---|---|
| `AGENTS.md` | Working rules + the commit & push style contract (read first) |
| `CHANGELOG.md` | Newest-first `YYYY-MM-DD — what` log of the work |
| `Docs/` | Long-form docs; `Docs/README.md` is the index |
| `src/` | Upstream as a git subtree — its own `AGENTS.md` and `LICENSE` apply inside |

## Docs index

- [`Docs/README.md`](Docs/README.md) — documentation index
- [`Docs/HOW_TO_RUN.md`](Docs/HOW_TO_RUN.md) — setup and run
- [`Docs/CHANGES.md`](Docs/CHANGES.md) — every file changed under `src/` vs the upstream pin
- [`Docs/ARCHITECTURE.md`](Docs/ARCHITECTURE.md) — how it's built
- [`Docs/PLAN_NOTES.md`](Docs/PLAN_NOTES.md) — phase plan + version pins
- [`Docs/HANDOFF.md`](Docs/HANDOFF.md) — first-session review, license verdict, plan

## Attribution & license

This project is an adaptation of
**[Cultivation World Simulator (修仙世界模拟器)](https://github.com/4thfever/cultivation-world-simulator)**
by **[4thfever](https://github.com/4thfever)** and its contributors,
used under **[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)**
(the full text is `src/LICENSE`). Upstream's README explicitly welcomes
derivative works (二次创作).

- **Changes made:** Thai (`th-TH`) locale, UX/UI polish, Windows-first
  run docs. The per-file list against the upstream pin is in
  `Docs/CHANGES.md`.
- **ShareAlike:** this adaptation stays under CC BY-NC-SA 4.0 — share
  and adapt it freely for **non-commercial** purposes with credit, a
  license link, a note of what changed, and the same license.
- **Assets:** music is CC BY 4.0 (Kevin MacLeod, Peritune), sound
  effects are CC0 (Kenney); credits live in `src/ASSETS_CREDITS.md`.

## Pulling upstream updates

`src/` is a git subtree carrying the full upstream history (the pin is
recorded in `Docs/CHANGES.md`):

```bash
git fetch upstream
git subtree pull --prefix=src upstream main
```

Reconcile the rows in `Docs/CHANGES.md`, then commit the merge in house
style with a `CHANGELOG.md` line and the new pin.
