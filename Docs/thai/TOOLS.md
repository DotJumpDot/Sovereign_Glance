# Tools & repositories

See `Tool/README.md` for the vendored snapshot table (source URL, pinned
commit, license). This page is the "what to use it for" note.

## Vendored in `Tool/`

| Folder | Use it for | How |
|---|---|---|
| `Tool/kien-thai/` | Auditing Thai prose so it reads native, not translated. 7-frame composition model + references (`ai-tells.md`, `grammar.md`, `craft.md`, `style-rules.md`, `register.md`, `examples.md`, `exemplars.md`, `forbidden-phrases.md`). Its own README says the biggest lever is a Thai-native draft + this skill as the audit loop | Read `skills/kien-thai/SKILL.md` first; when writing Thai templates/UI copy, run the checklist against it |
| `Tool/novel-translator/` | Reference for **glossary-locked** zh→th translation: genre style strings + NAME_STYLES in `public/js/lib/langs.js`; zh→th narration/kinship notes in `LANG_NOTES.zh`; prompts in `prompts.js`; consistency checks in `glossary.js` (name drift, stray script, dropped/short paragraphs, broken dialogue); per-chapter pipeline in `pipeline.js` | Read `langs.js` + `prompts.js` §translation/refine; reuse the check ideas in our own QA scripts |
| `Tool/aphra/` | Reference for the multi-stage translation-agent pipeline: glossary → contextual search → critique → refinement | Read `aphra/` package + `config.example.toml`; note `aux/` was renamed `aux_win/` on extraction (Windows reserved name) |

## Linked, not vendored (no license declared upstream)

| Repo | Why not copied | What to take from it |
|---|---|---|
| [pongcool/chinese-thai-transliteration](https://github.com/pongcool/chinese-thai-transliteration) | No LICENSE file → cannot redistribute | The **rules** written up in [NAME-TRANSLITERATION.md](NAME-TRANSLITERATION.md); its `tools/translit_names.py` + `name_readings.tsv` are a model for a future name-CSV generator |
| [Zerozking556/wuxia-thai-subtitles-skill](https://github.com/Zerozking556/wuxia-thai-subtitles-skill) | No LICENSE file | The curated wuxia/xianxia glossary summarized in [TERMS.md](TERMS.md) |

## Our own helpers

| Path | Use |
|---|---|
| `Tool/thai-glossary/validate.py` | CI-able check of `src/docs/glossary.csv`: 10 columns, 567 rows, `thai` non-empty, Thai script only (no CJK/Latin/digits) |
| `Tool/thai-glossary/validate_locale.py` | th-TH vs en-US parity, placeholders, CJK leaks over every locale file |
| `Tool/thai-glossary/build_domain_words.py` | Regenerates `src/web/src/data/thaiDomainWords.ts` (names + sect/region terms + glossary tokens) for the web line-breaker's custom dictionary — run after editing th-TH name CSVs or the glossary |

## Practical notes

- `kien-thai`'s README: the skill is most effective as an **audit
  loop** (review against the rules repeatedly until nothing new turns
  up); it also notes a Thai-pretrained model (Typhoon, SEA-LION,
  OpenThaiGPT) as a possible drafting route — this rig has none
  installed, so drafts come from the worker model + the audit.
- `novel-translator`'s `glossary.js` checks worth copying into any
  later QA script: names that drift from the glossary, target text that
  still contains source-script characters (CJK leaks), paragraphs that
  disappeared, translations that are >20% shorter than the source,
  broken quotation marks.
- aphra is a generic English↔X agent: the useful part is the staged
  design (glossary → retrieve context → critic → refine), not its
  language specifics.
