# Sources

What was read for the Thai terminology work (2026-12-30), and what each
gave. Links are kept verbatim so the trail can be re-walked.

## 1. Owner-provided links

| Source | What it is | What we took from it |
|---|---|---|
| [Dek-D board 3770640](https://www.dek-d.com/board/writer/3770640/) — "อยากแต่งนิยายจีนควรมีองค์ประกอบอะไรบ้าง" | Forum thread on writing Chinese-style novels in Thai | Court/palace vocabulary in Thai novel usage: ชินอ๋อง (亲王), จวิ้นอ๋อง (郡王), เป้ยเล่อ, เป้ยจื่อ, เจิ้งกั๋วกง, ฝู่กั๋วกง, กู้หลินกงจู่, กงจู่, ไท่จื่อ (crown prince), ฮองเฮา, หวงกุ้ยเฟย, กุ้ยเฟย, เฟย, ผิน, กุ้ยเหริน, ฉางข้าว, ต้าอิ้ง, นางกำนัล (กงหนี่ว์/กูกู/มามา); era units "ยามเหม่า", "หนึ่งจั้ง", "จวนท่านแม่ทัพ", "โรงเตี๊ยม" vs "เหลาอาหาร"; idioms kept literary (e.g. "ข้ามิได้เข้าหายุทธภพ แต่ยุทธภพต่างหากที่เข้าหาข้า") |
| [ReadAWrite — นิยายรักจีนโบราณ (เจ้าฤดู)](https://www.readawrite.com/a/3ee00195ea08435a14f2957fb5277ea9) | 17-ตอน handbook for ancient-Chinese romance novels | Episode titles map the topics Thai writers study: ชุดจีนโบราณ, บุ๋นและบู๊, หยินและหยาง, สำนวนจีน, ตัวอย่างประโยค, สมุนไพรจีน, สภาพภูมิอากาศ, **หน่วยวัดความยาวของจีน**, น้ำเสียง |
| [ReadAWrite — ข้อมูล (จีนโบราณ): สาระความรู้](https://www.readawrite.com/a/bcc41ea66af8db379c5077960c5a586d) | 35-ตอน group handbook (Ryo_No.1) for Chinese-era novels | ตอน list: นามสกุลจีน; ชื่อจีน ชาย/หญิง พร้อมความหมาย; เงินที่ใช้ในจีน; เครื่องดนตรีจีน; ตำแหน่งนางในวังหลวง; ตำแหน่งองค์ชาย-องค์หญิง; **ขุนนางและยศทหาร** — name lists + rank ladders in common Thai novel usage |

## 2. Repos given by the owner (vendored in `Tool/`)

| Repo | What we took from it |
|---|---|
| [chakrit/kien-thai](https://github.com/chakrit/kien-thai) (MIT) | Thai-writing skill: 7-frame natural-Thai composition model, `references/style-rules.md` (positive rules + transliteration judgment), `ai-tells.md` (mechanical anti-patterns: connective spam, ถูก-/passive padding, ครับ/ค่ะ on every sentence), `register.md` (6 register families), `forbidden-phrases.md`. Use it as the audit layer for all Thai prose (templates, UI text, docs) |
| [chasvitf/novel-translator](https://github.com/chasvitf/novel-translator) (MIT) | "Novel Lock" — `public/js/lib/langs.js`: the **xianxia genre style** ("ใช้ ข้า/เจ้า/ท่าน ตามฐานะ คำศัพท์การฝึกตน (ขั้น ระดับ ปราณ แก่นทอง สมบัติวิเศษ) ต้องคงที่ตามอภิธานศัพท์"); **NAME_STYLES zh** (default = Mandarin transliteration e.g. 李=หลี่, 張=จาง; alternative = people transliterated, technique/place names translated by meaning e.g. 花果山=เขาบุปผาผลไม้); zh→Thai narration notes (話說→กล่าวถึง/ฝ่าย, 只見→เห็นแต่, 且聽下回分解→โปรดติดตามตอนต่อไป); **kinship table** (奶奶/祖母=ย่า, 爷爷/祖父=ปู่, 外婆/姥姥=ยาย, 外公/姥爷=ตา, 叔=อา, 伯=ลุง, 婶=อาสะใภ้, 舅=น้า/ลุง, 姨=น้า/ป้า, 姑=อา; 皇帝=ฮ่องเต้/จักรพรรดิ; 及笄=พิธีปักปิ่น, 冠礼=พิธีสวมกวาน); `prompts.js`: **stage ladder** 初期/中期/后期/巅峰 = ขั้นต้น/ขั้นกลาง/ขั้นปลาย/ขั้นสูงสุด, "translate every level of the same ladder the same way, use the same word for 期/境/级/阶/星 each time"; `glossary.js` consistency checks (name drift, stray script, dropped/short paragraphs) |
| [DavidLMS/aphra](https://github.com/DavidLMS/aphra) (MIT) | Multi-stage translation-agent design: glossary creation → contextual search → critique → refinement. (Generic, not Thai-specific; the *pipeline* is the takeaway.) |

## 3. Additional repos found by searching

| Repo | License | What we took from it |
|---|---|---|
| [pongcool/chinese-thai-transliteration](https://github.com/pongcool/chinese-thai-transliteration) — **not vendored** (no license) | none | A full **Mandarin→Thai transliteration rule set** (`TRANSLITERATION.md`): initials / vowels / tone rules by consonant class, y/w syllable table, tone-mark placement, and the **transliterate-vs-translate** rules (type words translate: 山=เขา, 關=ด่าน, 島=เกาะ, 洞=ถ้ำ, 宮=วัง/วิหาร, 樓=หอ; titles like 真人/真君/天尊 transliterate with the name; address terms like 娘娘/公子 and role words like 童子 translate; 法寶/ค่ายกล/วิชา translate meaning, transliterate embedded proper nouns; names written connected without spaces, e.g. 諸葛亮 → จูเก่อเลี่ยง). Also the **well-known-form exceptions** table (哪吒=นาจา, 孫悟空=ซุนหงอคง, 關羽=กวนอู, 北京=ปักกิ่ง are Teochew/Hokkien-era Thai forms; the rule forms are เหนอจา, ซุนอู้คง, กวนอวี่, เป่ยจิง). Summarized in [NAME-TRANSLITERATION.md](NAME-TRANSLITERATION.md). Also has Hokkien and Teochew rule tables and a `fengshen-characters.md` worked example |
| [Zerozking556/wuxia-thai-subtitles-skill](https://github.com/Zerozking556/wuxia-thai-subtitles-skill) — **not vendored** (no license) | none | `references/wuxia-glossary.md` (~250 curated wuxia terms in Thai) + a section "ศัพท์ Xianxia ที่ไม่ควรปนกับ Wuxia": 修仙=บำเพ็ญเซียน, 修士=ผู้บำเพ็ญ, 灵气=พลังปราณวิญญาณ, 灵力=พลังวิญญาณ, 法力=พลังเวท, 境界=ขั้นพลัง/ระดับบำเพ็ญ, 筑基=ขั้นสร้างรากฐาน, 金丹=แก่นปราณทอง, 元婴=วิญญาณก่อกำเนิด, 渡劫=ข้ามด่านเคราะห์, 天劫=ทัณฑ์สวรรค์, 飞升=ทะยานสู่แดนเซียน, 法宝=ศาสตราเวท/ของวิเศษ, 灵根=รากวิญญาณ, 神识=จิตสัมผัส, 夺舍=ยึดร่าง, 炼丹=ปรุงโอสถ, 丹药=โอสถ, 灵石=ศิลาปราณ; wuxia core: 江湖=ยุทธภพ, 门派=สำนัก, 帮=พรรค, 教/宗=นิกาย, 掌门=เจ้าสำนัก, 长老=ผู้อาวุโส, 弟子=ศิษย์, 师父=อาจารย์, 师兄/师姐=ศิษย์พี่, 师弟/师妹=ศิษย์น้อง, 突破=ทะลวงขั้น, 闭关=เก็บตัวฝึกวิชา, 经脉=เส้นลมปราณ, 丹田=ตันเถียน, 真气=ลมปราณแท้, 走火入魔=ธาตุไฟเข้าแทรก, 兵器=ศาสตราวุธ, 剑=กระบี่, 刀=ดาบ, 枪=ทวน, 棍=พลอง, 轻功=วิชาตัวเบา, 暗器=อาวุธลับ, 修为=ระดับการฝึกตน/ตบะ |
| [JirawatDonbantao/NMTranslation](https://github.com/JirawatDonbantao/NMTranslation) | NOASSERTION | English→Thai web-novel translator with glossary + character profiles (Gemini). Skimmed only — different source language; not vendored |
| [h4x0r/name-variants](https://github.com/h4x0r/name-variants) | none | Multilingual name romanization tables (Rust). Not needed — pongcool covers zh→th |

## 4. Live usage evidence (search snippets from real Thai novels, 2026-12-30)

Bing (th), quoted phrases; each line = what the snippet literally says.

| Quoted search | Attested snippet (source) |
|---|---|
| `"ขั้นกลั่นลมปราณ"` | "ตอนที่ 25: บทที่ 25 **ทะลวงขั้น กลั่นลมปราณชั้นสาม!**" — เซียนหญิงไม่ง้อวาสนา (inkrealm.co) · "เซียนห้าพันปีที่ติด**ขั้นกลั่นลมปราณ**เลือกใช้ชีวิตเรียบง่ายในเมืองใหญ่…" (thai-novel.com, กลั่นลมปราณห้าพันปี) · "ข้าก็แค่กลั่นลมปราณ 3,000 ปี" (kawebook.com) · "ในที่สุดก้าวสู่**ขั้นกลั่นลมปราณ**" (readrealm.co) · "ผู้ฝึก attained **ขั้นกลั่นลมปราณ**" — คัมภีร์วิถีเซียน (scribd) |
| `"ขั้นสร้างฐานราก"` | "ตอนที่ 24 - **ขั้นสร้างฐานราก**" — 99 ปีไร้ปราณโดนไล่ลงเขา… (Thai novel chapter list) |
| `"ทะลวงขั้น"` | same chapter titles as above: "ทะลวงขั้น กลั่นลมปราณชั้นสาม!", "ทะลวงขั้น กลั่นลมปราณขั้นสอง!" |
| `"ผู้บำเพ็ญ"` | **ผู้บำเพ็ญ** lethality: "**ผู้บำเพ็ญ**ระดับ…" (common form) |
| `"บำเพ็ญเซียน"` | tag used by Thai AI-Chinese serials: "โลก**บำเพ็ญเซียน**" |
| `"ผู้อาวุโส"` | "**ผู้อาวุโส**หลี่ได้ชำระล้างไอหมอกทั่วร่างจนหมดสิ้นแล้ว" (readrealm.co) |
| `"สำนัก…"` | "ณ **สำนักกระบี่ชิงหมิง** ที่แห่งนี้ยังมี 'อาจารย์ลุง'…" (kawebook.com) |
| `"อายุขัย"` | "ขั้นกลั่นลมปราณ…หนึ่งในนั้นคือ**อายุขัย**อุปสรรค" (scribd, same novel) |

Notes: the Facebook "คัมภีร์วิถีเซียน" group post (A Record of a
Mortal's Journey to Immortality — 凡人修仙传) uses "ระดับขั้นพลัง" for
the cultivation-level ladder.

## 5. What each source is good for (cheat sheet)

- **Real novel text** (section 4 + researcher reports in [TERMS.md](TERMS.md)) → decides ties.
- **novel-translator `langs.js`** → genre voice, name-style options, kinship, narration formulas, stage ladder.
- **wuxia-subtitles glossary** → wuxia/court/sect vocabulary and a second opinion on xianxia terms.
- **pongcool** → how to spell any Chinese name in Thai consistently.
- **kien-thai** → how to make the Thai prose read native (not translated).
