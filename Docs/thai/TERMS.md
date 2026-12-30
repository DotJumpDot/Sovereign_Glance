# Terms — evidence vs our glossary

How the Thai column of `src/docs/glossary.csv` was checked against real
Thai usage. Columns: **v1** = first draft (2026-12-30, direct
translation); **attested** = what real Thai novels / Thai reference
docs actually use (source tags below); **v2** = the value chosen after
research. `—` = no conflicting evidence; `pending` = researcher report
outstanding when this page was last written.

Source tags: **N** = real Thai novel text (search snippet, 2026-12-30;
see [SOURCES.md](SOURCES.md) §4) · **NL** = novel-translator
`langs.js`/`prompts.js` · **WG** = wuxia-thai-subtitles glossary (`references/wuxia-glossary.md`) ·
**PC** = pongcool transliteration rules · **RS** = researcher report
(see bottom).

## Realms & stages

| Chinese | v1 | attested | v2 | conf |
|---|---|---|---|---|
| 练气 Qi Refinement | หลอมลมปราณ | **กลั่นลมปราณ** — N: "ทะลวงขั้น กลั่นลมปราณชั้นสาม!" (inkrealm), "กลั่นลมปราณ 3,000 ปี" (kawebook), "ขั้นกลั่นลมปราณ" (thai-novel) | กลั่นลมปราณ | high |
| 筑基 | สร้างฐานราก | **สร้างฐานราก** — N: "ขั้นสร้างฐานราก" (99 ปีไร้ปราณ ch.24); WG has "ขั้นสร้างรากฐาน" (variant) | สร้างฐานราก | high |
| 金丹 | ก่อแก่นทอง | "แก่นทอง" (NL style list); WG: แก่นปราณทอง | see RS | pending |
| 元婴 | กำเนิดทารกวิญญาณ | WG: วิญญาณก่อกำเนิด | see RS | pending |
| 前期 / 中期 / 后期 | ช่วงต้น / ช่วงกลาง / ช่วงปลาย | NL prompt: **ขั้นต้น / ขั้นกลาง / ขั้นปลาย** (巅峰 = ขั้นสูงสุด) | ขั้นต้น/กลาง/ปลาย | med |
| 突破 | ฝ่าขั้น | **ทะลวงขั้น** — N (chapter titles); WG | ทะลวงขั้น | high |
| 境界 (realm) | ขอบเขต | WG: ขั้นพลัง / ระดับบำเพ็ญ; N: "ระดับขั้นพลัง" | see RS | pending |
| 修仙 | บำเพ็ญเซียน | **บำเพ็ญเซียน** — N: "โลกบำเพ็ญเซียน"; WG | บำเพ็ญเซียน | high |
| 修士 | ผู้บำเพ็ญ | ผู้บำเพ็ญ — WG, NL | ผู้บำเพ็ญ | high |
| 灵气 | ลมปราณ | ลมปราณ (N general); WG: พลังปราณวิญญาณ (灵力=พลังวิญญาณ) | see RS | pending |
| 灵根 | รากวิญญาณ | รากวิญญาณ — WG | รากวิญญาณ | high |
| 丹田 | ตันเถียน | ตันเถียน — WG | ตันเถียน | high |
| 经脉 | เส้นลมปราณ | เส้นลมปราณ — WG | เส้นลมปราณ | high |
| 天劫 | เคราะห์สวรรค์ | WG: ทัณฑ์สวรรค์ | see RS | pending |
| 渡劫 | ฝ่าเคราะห์ | WG: ข้ามด่านเคราะห์ | see RS | pending |
| 心魔 | มารในใจ | WG doesn't list; N? | see RS | pending |
| 闭关 | ปิดด่าน | WG: เก็บตัวฝึกวิชา / เก็บตัวฝึกตน | see RS | pending |
| 玄铁 | เหล็กดำ | (metal name, literal fine) | เหล็กดำ | high |

## Sects, ranks, people

| Chinese | v1 | attested | v2 | conf |
|---|---|---|---|---|
| 宗门 / 门派 | สำนัก | สำนัก — N "สำนักกระบี่ชิงหมิง", NL, WG | สำนัก | high |
| 长老 | ผู้อาวุโส | ผู้อาวุโส — N "ผู้อาวุโสหลี่", WG | ผู้อาวุโส | high |
| 掌门 | เจ้าสำนัก | เจ้าสำนัก — WG; 门主 = ประมุขสำนัก | เจ้าอาวาส? no — เจ้าสำนัก | high |
| 弟子 | ศิษย์ | ศิษย์ — WG | ศิษย์ | high |
| 师父 / 师傅 | อาจารย์ | อาจารย์ — WG | อาจารย์ | high |
| 师兄 / 师姐 | (not in glossary) | ศิษย์พี่ — WG | template: ศิษย์พี่ | high |
| 师弟 / 师妹 | (not in glossary) | ศิษย์น้อง — WG | template: ศิษย์น้อง | high |
| 师尊 | พระอาจารย์ | WG: ท่านอาจารย์ / อาจารย์ผู้สูงส่ง | see RS | pending |
| 散修 | นักบำเพ็ญอิสระ | — | นักบำเพ็ญอิสระ | med |
| 正道 / 正派 | ฝ่ายธรรม / สำนักธรรม | WG: ฝ่ายธรรมะ / สำนักฝ่ายธรรมะ; 邪道=ฝ่ายอธรรม | ฝ่ายธรรมะ (?) | pending |
| 魔教 / 魔道 | ฝ่ายมาร / วิถีมาร | WG: พรรคมาร / นิกายมาร; ไม่Translate 魔道? | see RS | pending |

## Items / creatures / cultivation objects

| Chinese | v1 | attested | v2 | conf |
|---|---|---|---|---|
| 法宝 | สมบัติวิเศษ | NL style: สมบัติวิเศษ; WG: ศาสตราเวท / ของวิเศษ | สมบัติวิเศษ | med |
| 灵石 | หินวิญญาณ | WG: ศิลาปราณ | see RS | pending |
| 丹药 | โอสถ | โอสถ — WG | โอสถ | high |
| 炼丹 | ปรุงโอสถ | ปรุงโอสถ — WG | ปรุงโอสถ | high |
| 兵器 | อาวุธ | WG: ศาสตราวุธ (兵器) | อาวุธ | med |
| 剑 / 刀 / 枪 / 棍 | กระบี่ / ดาบ / หอก / ไม้เท้า | WG: กระบี่ / ดาบ / **ทวน** (枪) / **พลอง** (棍) | กระบี่/ดาบ/ทวน/พลอง | med |
| 暗器 | อาวุธลับ | อาวุธลับ — WG | อาวุธลับ | high |
| 妖兽 | สัตว์ปีศาจ | — | see RS | pending |
| 灵兽 | สัตว์วิญญาณ | — | see RS | pending |
| 妖/魔 races | เผ่าปีศาจ / เผ่ามาร | — | see RS | pending |
| 秘境 | ดินแดนลับ | WG not listed | see RS | pending |
| 洞府 | ถ้ำบำเพ็ญ | — | see RS | pending |
| 阵法 | ค่ายกล | — | see RS | pending |

## Other attestations

- **Kinship (NL `LANG_NOTES.zh`)**: 奶奶/祖母=ย่า · 爷爷/祖父=ปู่ ·
  外婆/姥姥=ยาย · 外公/姥爷=ตา · 叔=อา · 伯=ลุง · 婶=อาสะใภ้ · 舅=น้า/ลุง ·
  姨=น้า/ป้า · 姑=อา; 皇帝=ฮ่องเต้/จักรพรรดิ; 及笄=พิธีปักปิ่น;
  冠礼=พิธีสวมกวาน.
- **Narration formulas (NL)**: 話說/且說/卻說 → กล่าวถึง/ฝ่าย ·
  只見/但見 → เห็นแต่ · 且聽下回分解 → โปรดติดตามตอนต่อไป.
- **Narration voice (NL)**: wuxia/xianxia — "ใช้ ข้า/เจ้า/ท่าน ตามฐานะ",
  "วิชา กระบวนท่า ลมปราณ สำนัก ตามแบบนิยายจีนแปลไทย".
- **Court terms (Dek-D thread, Thai novel usage)**: ชินอ๋อง (亲王) ·
  จวิ้นอ๋อง (郡王) · เป้ยเล่อ · เป้ยจื่อ · เจิ้งกั๋วกง · ฝู่กั๋วกง ·
  กู้หลินกงจู่ · กงจู่ · ไท่จื่อ (crown prince) · ฮองเฮา · หวงกุ้ยเฟย ·
  กุ้ยเฟย · เฟย · ผิน · กุ้ยเหริน · ฉางข้าว · ต้าอิ้ง ·
  นางกำนัล (กงหนี่ว์/กูกู/มามา) · ยามเหม่า · หนึ่งจั้ง · จวนท่านแม่ทัพ ·
  โรงเตี๊ยม · เหลาอาหาร.
- **Name style (PC + NL)**: people names = Mandarin transliteration, connected
  (no spaces) e.g. 諸葛亮 → จูเก่อเลี่ยง; type words translated (山=เขา, 洞=ถ้ำ,
  宮=วัง/วิหาร, 樓=หอ); techniques/items/formations = meaning translation.
  Legacy Teochew/Hokkien forms exist (哪吒=นาจา, 孫悟空=ซุนหงอคง, 關羽=กวนอู,
  北京=ปักกิ่ง) but the rule form is the default for a modern translated novel.
  wang syllables → หวัง/วัง.

## Researcher reports

- `r1-realms.md` — see `.git/zresearch/` (scratch, not committed):
  realm/stage/core evidence.
- `r2-items.md` — items/orgs evidence.
- `r3-names.md` — names/dialogue evidence.
