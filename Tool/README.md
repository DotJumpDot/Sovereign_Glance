# Tool — third-party tools kept beside the tree

Vendored snapshots (source + LICENSE kept, no `.git`). None of this is
part of `src/` and none of it ships with the game; it is reference and
helper material for the Thai localization work.

| Folder | Source | Pinned commit | License | What it gives us |
|---|---|---|---|---|
| `kien-thai/` | <https://github.com/chakrit/kien-thai> | `4844903` (2026-11-13) | MIT | Thai-writing skill for AI: the 7-frame natural-Thai composition model, anti-AI-tell references (`skills/kien-thai/references/*`), register families, transliteration judgment buckets (`style-rules.md`) |
| `novel-translator/` | <https://github.com/chasvitf/novel-translator> | `830aa1a` (2026-11-12) | MIT | "Novel Lock" — Thai AI novel translator app. `public/js/lib/langs.js` (zh→th genre styles + NAME_STYLES: Mandarin transliteration vs meaning translation, kinship table, narration formulas), `prompts.js` (translate/refine/fix prompts), `glossary.js` (auto-glossary + consistency checks), `pipeline.js` (per-chapter pipeline) |
| `aphra/` | <https://github.com/DavidLMS/aphra> | `d5cdd49` (2026-03-27) | MIT | Multi-stage LLM translation agent: glossary → contextual search → critique → refinement (`aphra/` package, `config.example.toml`, `docs/`) |

## Notes

- `aphra/` upstream has a directory named `aux/` — a reserved device
  name on Windows, so `git clone` checkout fails there. The extracted
  copy renames it to `aux_win/`; keep that in mind when diffing against
  upstream.
- Refresh: `git clone --depth 1 <url> Tool/<name>`, then drop `.git`
  (and rename `aux` for aphra). Pinned commits above.
- Our own helpers live in `Tool/thai-glossary/` (glossary validator).
- What the research concluded: `Docs/thai/` (sources + conventions) and
  `Docs/THAI_STYLE.md` (the rule sheet the translations follow).
