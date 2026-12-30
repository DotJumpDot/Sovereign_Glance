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
| `src/docs/glossary.csv` | 2026-12-30 (Phase 2) | new `thai` column appended (10th col) — 567/567 terms, draft for owner approval; existing 9 columns untouched |

## Bumping the pin

```bash
git fetch upstream
git subtree pull --prefix=src upstream main   # --squash = one commit per update
```

Then reconcile every row above, re-run the baseline checks named in
`Docs/HOW_TO_RUN.md`, and commit the merge in house style with a
`CHANGELOG.md` line and the new pin at the top of this file.
