# Terms — evidence vs our glossary

How the Thai column of `src/docs/glossary.csv` was checked against real
Thai usage. **v1** = first draft (2026-12-30, direct translation);
**v2** = after research (the current CSV). Counts come from a corpus of
real Thai xianxia prose: 4 novels from thai-novel.com (~1.03 M chars,
45+45+45+25 ch) + Sanook's published **คัมภีร์วิถีเซียน** (凡人修仙传,
free ch. 20–30) + one เตาเซียนรวมสมบัติ page — see [SOURCES.md](SOURCES.md).
"0" in corpus ≠ wrong (some arcs are late-plot / paywalled); titles and
snippets from readAWrite / KaweBook / inkrealm / thai-novel are cited too.

**Key finding (R1):** each Thai translator keeps a consistent private
profile — e.g. novel31 `ฝึกปราณ/สร้างฐานราก/ก่อแก่น/ทารกวิญญาณ/ขอบเขต`,
novel41 `หลอมปราณ/สร้างฐาน/แก่นทอง/วิญญาณทารก`, novel45 `หลอมปราณ/สร้างรากฐาน/แก่นทองคำ/ก่อกำเนิด`,
novel05 `ฝึกปราณ/สร้างรากฐาน/แก่นปราณทองคำ/ทัณฑ์สวรรค์`, readAWrite–KaweBook–inkrealm
`ขั้นกลั่นลมปราณ/ขั้นสร้างฐานราก/ขั้นแก่นทองคำ/ทะลวงขั้น`. Mixing profiles
reads inconsistent, so v2 follows one profile where possible and the
strongest-attested form elsewhere.

## Realms & stages

| Chinese | v1 | attested (corpus count) | v2 | conf |
|---|---|---|---|---|
| 练气 Qi Refinement | หลอมลมปราณ | ฝึกปราณ 242 (nov05/31) · หลอมปราณ 98 (nov41/45) · **กลั่นลมปราณ** on readAWrite/KaweBook/inkrealm titles ("ทะลวงขั้น กลั่นลมปราณชั้นสาม!") | **กลั่นลมปราณ** (widest across works) | med-high |
| 筑基 Foundation Establishment | สร้างฐานราก | สร้างฐานราก 46 (nov31) · สร้างรากฐาน 42 (nov05/45) · สร้างฐาน 133 (nov41) | **สร้างฐานราก** | high |
| 金丹 Core Formation | ก่อแก่นทอง | แก่นทอง 41 (nov41/45) · แก่นทองคำ 5 · แก่นปราณทองคำ 2 · ก่อแก่น 20 (verb); แก่นปราณทอง 0 | **ก่อแก่นทอง** (kept — verb pattern matches the other three) | med |
| 元婴 Nascent Soul | กำเนิดทารกวิญญาณ | วิญญาณทารก 6 (nov41) · ทารกวิญญาณ 1 (nov31) · ขั้นก่อกำเนิด 1 | **กำเนิดทารกวิญญาณ** (kept; contains attested ทารกวิญญาณ) | low-med |
| 前期 / 中期 / 后期 | ช่วงต้น / ช่วงกลาง / ช่วงปลาย | after realm words: ช่วงปลาย 14, ช่วงกลาง 6, ช่วงต้น 4 (ขั้นต้น/กลาง/ปลาย is mostly for technique/item tiers) | **ช่วงต้น / ช่วงกลาง / ช่วงปลาย** | high |
| 突破 Breakthrough | ฝ่าขั้น | **ทะลวง** 134 · ทะลวงขั้น 7 · ทะลวงระดับ 8 · ทะลวงขอบเขต 21 · ฝ่าขั้น 0 | **ทะลวงขั้น** (+ derived: 突破成功率, 破境丹 …) | high |
| 境界 Realm | ขอบเขต | **ขอบเขต 58** (all 4 books: "ทะลวงขอบเขต", "ขอบเขตทารกวิญญาณ") · ระดับการบำเพ็ญ 18 (nov45) · ระดับขั้น/ขั้นพลัง 0 | **ขอบเขต** | high |
| 修仙 | บำเพ็ญเซียน | บำเพ็ญเซียน 205 · วิถีเซียน 7 ("คัมภีร์วิถีเซียน") | **บำเพ็ญเซียน** | high |
| 修士 | ผู้บำเพ็ญ | ผู้บำเพ็ญ 517 · นักบำเพ็ญ 9 | **ผู้บำเพ็ญ** | high |
| 灵根 | รากวิญญาณ | รากวิญญาณ 249 (+Sanook) | **รากวิญญาณ** | high |
| 丹田 | ตันเถียน | ตันเถียน 64 | **ตันเถียน** | high |
| 经脉 | เส้นลมปราณ | เส้นลมปราณ 58 (nov45/31/41) · เส้นชีพจร 20 (nov05) | **เส้นลมปราณ** | med-high |
| 闭关 | ปิดด่าน | ปิดด่าน 17 (3 books: "ปิดด่านบำเพ็ญ") | **ปิดด่าน** | high |
| 天劫 | เคราะห์สวรรค์ | **ทัณฑ์สวรรค์ 6** (nov05: "กำลังเผชิญทัณฑ์สวรรค์") · เคราะห์สวรรค์ 0 | **ทัณฑ์สวรรค์** | low-med |
| 渡劫 | ฝ่าเคราะห์ | no direct corpus hit; R1 finding: 渡劫 = เผชิญทัณฑ์สวรรค์ | **เผชิญทัณฑ์สวรรค์** | low-med |
| 心魔 | มารในใจ | **จิตมาร 4** — Sanook 凡人修仙传 ch22 title "กำเนิดจิตมาร", ch23 "'จิตมาร' ของผู้ฝึกจิต" · others 0 | **จิตมาร** (+ rows 心魔滋生, 心魔 tribulation, 道心种魔大法) | med |
| 走火入魔 | — | Sanook: "'ธาตุไฟเข้าแทรก' ไม่ใช่ … 'จิตมาร'" → ธาตุไฟเข้าแทรก | (concept) ธาตุไฟเข้าแทรก | med |
| 寿元 | อายุขัย | อายุขัย 61 (all 5 incl. Sanook) | **อายุขัย** | high |

## People / organisations / items

| Chinese | v1 | attested | v2 | conf |
|---|---|---|---|---|
| 宗门 / 门派 | สำนัก | สำนัก 823 (incl. "สำนักกระบี่ชิงหมิง") | **สำนัก** | high |
| 长老 / 掌门 / 弟子 | ผู้อาวุโส / เจ้าสำนัก / ศิษย์ | 234 / 19 / 535 | keep | high |
| 散修 Rogue Cultivator | นักบำเพ็ญอิสระ | **ผู้บำเพ็ญอิสระ 47** (3 books) | **ผู้บำเพ็ญอิสระ** | high |
| 道侣 Dao Companion | คู่บำเพ็ญเต๋า | **คู่บำเพ็ญ (17)** ("เป็นคู่บำเพ็ญมรรค") | **คู่บำเพ็ญ** | med |
| 凡人 | ปุถุชน | ปุถุชน 19 (nov05/31) · คนธรรมดา 45 | ปุถุชน (kept) | med |
| 灵石 | หินวิญญาณ | **หินวิญญาณ 99** (nov31/45) · ศิลาวิญญาณ 79 (nov41/05) · ศิลาปราณ 0 | **หินวิญญาณ** | med-high |
| 丹药 | โอสถ | โอสถ 406 (all) | **โอสถ** | high |
| 炼丹 | ปรุงโอสถ | ปรุงโอสถ 5 (nov41) · ปรุงยา 21 (Sanook) | ปรุงโอสถ (kept) | med |
| 妖兽 Monster Beast | สัตว์ปีศาจ | **สัตว์อสูร 193** (all 4) · สัตว์ปีศาจ 0 | **สัตว์อสูร** (+ 2 event rows) | high |
| 灵兽 | สัตว์วิญญาณ | สัตว์วิญญาณ 24 (3 books) | keep | med-high |
| 阵/阵法 | ค่ายกล | **ค่ายกล 106** (all 4) | keep | high |
| 符箓 | ยันต์ | **ยันต์ 588** (all 5) | keep | high |
| 灵草 | สมุนไพรวิญญาณ | **สมุนไพรวิญญาณ 95** (all 4) | keep | high |
| 灵药 | ยาวิเศษ | ยาวิเศษ 6 (Sanook 4) | keep | med |
| 法宝 | สมบัติวิเศษ | อาวุธวิเศษ 23 (nov31) · สมบัติวิญญาณ 11 (nov41) · สมบัติล้ำค่า 8 · สมบัติวิเศษ 5 | สมบัติวิเศษ (kept; matches xianxia style note) | low-med |
| 功法 | วิชาบำเพ็ญ | เคล็ดวิชา 83 (+49 INKREALM) · คัมภีร์ 57 · วิชา 348 | **เคล็ดวิชา** (R2; named manuals = คัมภีร์) | med-high |
| 法术 | เวท | เวท 41 (nov31) · คาถา 37 | เวท (kept) | med |
| 神识 | ญาณสัมผัส | **จิตสัมผัส 5** (nov41/45) · สัมผัสวิญญาณ 6 (nov05) | (concept) **จิตสัมผัส** | med |
| 灵气 | ลมปราณ | ปราณ 851 · พลังวิญญาณ 203 (灵力) · **ปราณวิญญาณ 142** (nov45: "ปราณวิญญาณแห่งฟ้าดิน") · ลมปราณ 84 (Sanook 10) | (concept) **ปราณวิญญาณ**; 灵力 = พลังวิญญาณ | med |
| 双修 | บำเพ็ญคู่ | (no corpus hit; 双修 not in these arcs) | kept | low |

## Other attestations

- **Kinship (novel-translator `LANG_NOTES.zh`)**: 奶奶/祖母=ย่า · 爷爷/祖父=ปู่ ·
  外婆/姥姥=ยาย · 外公/姥爷=ตา · 叔=อา · 伯=ลุง · 婶=อาสะใภ้ · 舅=น้า/ลุง ·
  姨=น้า/ป้า · 姑=อา; 皇帝=ฮ่องเต้/จักรพรรดิ; 及笄=พิธีปักปิ่น;
  冠礼=พิธีสวมกวาน.
- **Narration formulas (novel-translator)**: 話說/且說/卻說 → กล่าวถึง/ฝ่าย ·
  只見/但見 → เห็นแต่ · 且聽下回分解 → โปรดติดตามตอนต่อไป.
- **Narration voice**: wuxia/xianxia — "ใช้ ข้า/เจ้า/ท่าน ตามฐานะ",
  "วิชา กระบวนท่า ลมปราณ สำนัก ตามแบบนิยายจีนแปลไทย".
- **Court terms (Dek-D thread)**: ชินอ๋อง (亲王) · จวิ้นอ๋อง (郡王) ·
  เป้ยเล่อ · เป้ยจื่อ · เจิ้งกั๋วกง · ฝู่กั๋วกง · กู้หลินกงจู่ · กงจู่ ·
  ไท่จื่อ · ฮองเฮา · หวงกุ้ยเฟย · กุ้ยเฟย · เฟย · ผิน · กุ้ยเหริน ·
  ฉางข้าว · ต้าอิ้ง · นางกำนัล (กงหนี่ว์/กูกู/มามา) · ยามเหม่า · หนึ่งจั้ง ·
  จวนท่านแม่ทัพ · โรงเตี๊ยม · เหลาอาหาร.
- **Name style**: see [NAME-TRANSLITERATION.md](NAME-TRANSLITERATION.md).


## R2 additions (second corpus: INKREALM 126 ch + Sanook 30 ch + ThaiNovel)

| Chinese | v2 | attested | conf |
|---|---|---|---|
| 内门弟子 / 外门弟子 | **ศิษย์สายใน / ศิษย์สายนอก** (was ศิษย์ประตูใน/นอก) | ศิษย์สายนอก 21 · ศิษย์สายใน 3 · Pantip defines the pair | high |
| 气运 | **โชควาสนา** (was ดวงชะตา) | โชควาสนา 3 web; ดวงชะตา 0 | med |
| 天道 | **เต๋าสวรรค์** (was วิถีสวรรค์) | เต๋าสวรรค์ 3 inkrealm; เต๋าแห่งสวรรค์ FB | med |
| 妖族 | **เผ่าอสูร** (was เผ่าปีศาจ) | เผ่าอสูร 1 inkrealm; เผ่าปีศาจ FB only | low-med |
| 洞府 | **ถ้ำบำเพ็ญเพียร** (was ถ้ำบำเพ็ญ) | ถ้ำบำเพ็ญเพียร 1 tn + 1 inkrealm | med |
| 秘境 | **ดินแดนลับ** confirmed | 3 web (inkrealm ch108 text) | med-high |
| 破境丹 | **โอสถทะลวงขั้น** confirmed | 3 web (inkrealm ch20, lanniyay, landnovel); โอสถฝ่าขั้น 0 | med-high |
| 法宝 | **สมบัติวิเศษ** confirmed | 5 web (kawebook, readawrite, dek-d, inkrealm tag, FB) | med-high |
| 散修 | ผู้บำเพ็ญอิสระ kept (same profile as ผู้บำเพ็ญ) | R1 ผู้บำเพ็ญอิสระ 47; R2 INKREALM uses ผู้ฝึกตนอิสระ — different profile | med |
| 双修 | บำเพ็ญคู่ kept | low (FB/video only) | low |
| 法术 / 神通 | คาถา·เวท / no consensus (อิทธิฤทธิ์, ปาฏิหาริย์, อภิญญา each 1) | — | low |

Note: R2's INKREALM corpus uses its own profile (ผู้ฝึกตนอิสระ, ศิลาปราณ variant mix,
สมบัติปราณ/ของวิเศษ in-text) — recorded in `.git/zresearch/r2-items.md`.

## Sources of the counts

`.git/zresearch/work/corpus/*.jsonl` (scratch, not committed) — 4 novels
thai-novel.com + Sanook คัมภีร์วิถีเซียน; reports
committed copies in [research/](research/): `r1-realms.md`, `r2-items.md`,
`r3-names.md`.
