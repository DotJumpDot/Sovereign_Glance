# Thai UI typography and layout

How the web client (`src/web/`) makes a Chinese-designed interface work in
Thai: word breaking, typefaces, and the layout rules for longer text.
Applies to `th-TH` only unless noted; other locales keep the upstream look.

## 1. Word breaking (`utils/thaiLineBreak.ts`)

Browsers wrap Thai with a small built-in dictionary that cuts inside words
(เริ่ม|ต้น, ครึ่|ง). The client therefore inserts zero-width break
opportunities (U+200B) at real word boundaries in every Thai text node:

- Segmenter: [`thai-break`](https://www.npmjs.com/package/thai-break)
  (Apache-2.0) — Viterbi over a 25,804-word DAWG with bigram scoring; only
  its browser-safe submodules are imported (`dist/trie.js`,
  `dist/tokenizer.js`, `dist/linebreaker.js`), the dictionary
  (`words.dawg`, 175 KB) is fetched once via Vite `?url`.
- Custom dictionary: 15 core compounds in `DOMAIN_WORDS` plus the generated
  `data/thaiDomainWords.ts` (1,094 person names, 620 sect/region/item
  terms). Rebuild it after editing th-TH name CSVs or the glossary:
  `.venv/Scripts/python.exe Tool/thai-glossary/build_domain_words.py`.
  With it, names stay whole (ซ่ง|หลิง, not ซ่ง|ห|ลิง) and "สำนักX" sect names
  can still break after the prefix.
- Coverage: a `MutationObserver` on `document.body` (Naive UI teleports
  included) re-segments text the framework rewrites and nodes added later.
  Skipped: inputs, textareas, `contenteditable`, `pre/code`,
  `.n-input__textarea-mirror`, anything marked `data-thai-break="off"`.
- Active only while the UI locale is Thai (`applyUiLocale` in
  `stores/setting.ts` calls `ensureThaiLineBreaks()` / `stopThaiLineBreaks()`).
  Unit tests do not load the dictionary (`import.meta.env.MODE === 'test'`).

ZWSPs are invisible and zero-width. The only visible effects: lines wrap at
word boundaries, and `textContent` of Thai labels contains U+200B (strip it
before exact matching in tests/scripts).

## 2. Typefaces (Settings → แบบอักษรไทย)

| id | Family | Look | npm package (all OFL-1.1) |
|---|---|---|---|
| `noto-sans-thai` (default) | Noto Sans Thai Variable | neutral, looped | `@fontsource-variable/noto-sans-thai` |
| `prompt` | Prompt | loopless geometric — the Maki Launcher face | `@fontsource/prompt` |
| `kanit` | Kanit | loopless, popular in Thai games/UI | `@fontsource/kanit` |
| `sarabun` | Sarabun | the Thai official-document look | `@fontsource/sarabun` |
| `ibm-plex-sans-thai` | IBM Plex Sans Thai | modern looped sans | `@fontsource/ibm-plex-sans-thai` |
| `chakra-petch` | Chakra Petch | squared techno | `@fontsource/chakra-petch` |
| `noto-serif-thai` | Noto Serif Thai Variable | serif, classic | `@fontsource-variable/noto-serif-thai` |

- Declared in `src/fonts.css` (thai + latin subsets, weights 400–700 for the
  static families). The browser downloads only the faces a page renders.
- Selected face = `ui.thai_font` in `settings.json` (pattern
  `^[a-z0-9-]{1,40}$`, default `noto-sans-thai`); the client maps unknown ids
  to the default. It is applied as `html[data-thai-font]` → `--thai-font` →
  `--app-font-family`, and to Pixi canvas text through
  `getCanvasFontFamily()` (`currentThaiFont` + `thaiFontLoadEpoch` in
  `utils/thaiFonts.ts`, so map labels and avatar names redraw once the face
  has loaded).
- **Naive UI gotcha:** the config provider's static preflight pins `body` to
  `v-sans, system-ui, …` and every component reads `common.fontFamily`.
  Without the `html body { font-family: var(--app-font-family) }` rule in
  `style.css` and the `themeOverrides` in `App.vue`, Thai renders in the
  Windows system font no matter what `html[lang="th"]` says.
- To add a face: `npm i @fontsource/<name>` (OFL only), import its thai/latin
  weight CSS in `fonts.css`, add an `html[data-thai-font="<id>"]` rule, and a
  row in `THAI_FONTS` (`utils/thaiFonts.ts`) + the test in
  `__tests__/utils/thaiFonts.test.ts`.

## 3. Layout rules for longer text

Thai labels run 1.5–2× longer than Chinese. Rules applied in the sweep
(2026-12-31):

- Label columns: `minmax(Xpx, max-content)` or `:lang(th)` width overrides —
  never a fixed width with `nowrap` on translated text (new-game form 160 →
  200 px + 720 px panel, settings 600 → 760 px, POI/world-info/secret grids).
- Rows that can overflow wrap instead of clipping: status bar widgets
  (`flex-wrap`, bar height auto), event-panel filters, roleplay captions.
- Font mechanics: no letter-spacing on Thai (vowels/tone marks detach) —
  `:lang(th) { letter-spacing: 0.02em }` on titles; line-height ≥ 1.5 in any
  box that may wrap; avatar stats use two 150 px columns instead of three.
- Punctuation goes through the catalog: `common.colon`, `common.quote_open`,
  `common.quote_close`, `common.list_separator` (no hardcoded `：`, `「」`,
  `、`).

Audit tooling: the Playwright script used for the sweep lives outside the
repo in scratch (`.git/zth/audit.mjs`); `npm run smoke:production` is the
CI-level check.
