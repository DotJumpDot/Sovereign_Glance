# R1 — Thai usage of core xianxia realm / cultivation terms

Researched 2026-12-30. Research only; no repo files touched. All counts below were produced from
text I downloaded and stored under `.git/zresearch/work/corpus/` (raw pages cached under
`.git/zresearch/work/cache*`), except where marked **[G]**, **[O]** or **[AI]**.

Evidence classes used in this report:

- **[C]** = counted in the crawled corpus (reproducible; see Method).
- **[G]** = observed by me on a Google results page (title / snippet text only — Google's result
  links are encrypted `/goto?url=…` redirects, so direct URLs for snippets could not be harvested).
- **[O]** = supplied/confirmed by the orchestrator (not re-verified here).
- **[AI]** = Google "AI overview" text (machine-generated summary, low trust, not a novel quote).
- **[GL]** = competing spelling from the curated subtitle glossary (Zerozking556, not license-cleared;
  not found in novel text during this research unless stated).

## Method / corpus

Direct crawl (`curl`/Python, real HTML, no JS needed):

| id | Source | Novel | Chapters | Chars |
|---|---|---|---|---|
| novel31 | thai-novel.com | รากวิญญาณเสื่อมถูกเหยียด แต่ 1 ชั่วยามข้าฝึกคาถาสำเร็จ | 45 (ch 1–36, 150–158) | 255,313 |
| novel41 | thai-novel.com | ผ่านร้อยชาติ สู่หนทางเซียน | 45 (ch 1–36, 200–208) | 243,516 |
| novel45 | thai-novel.com | คนธรรมดาฝึกเซียน ชิงชะตากับฟ้า | 45 (ch 1–36, 180–188) | 248,262 |
| novel05 | thai-novel.com | บันทึกพิสดารแห่งขุนเขาและสายน้ำ | 25 (ch 1–25) | 235,564 |
| sanook_fanren | sanook.com/bookshelf | **คัมภีร์วิถีเซียน** (凡人修仙传, official Thai) | 11 (ch 20–30 of 546; Sanook's free preview is ch 1–30, VIP from ch 31) | 53,407 |

Total counted: **171 chapters, 1,036,062 characters**. One extra isolated page is cited: thai-novel.com
**เตาเซียนรวมสมบัติ** ch 150 (`tn150`, different translator, same site).

Notes on the corpus:
- All thai-novel.com books are Thai xianxia novels ("นิยายเทพเซียน" genre, 778 titles on the genre
  page); the synopses say they include Chinese translations and Thai originals. I could not verify
  which of these four are translations vs Thai originals — they read as translated Chinese xianxia
  (system/regression tropes, Chinese place/personal names) but this is not confirmed.
- Sanook's คัมภีร์วิถีเซียน is the most authoritative Thai edition of a canonical xianxia (凡人修仙传).
  Only its free preview (ch 1–30; VIP from ch 31) is readable; chapter 31 onward is locked. That limits
  it to the early "mortal arc" (which still gives 心魔, ลมปราณ, อายุขัย, ชีพจร).
- Google search via the shared Playwright browser worked (real Thai results: readAWrite, KaweBook,
  inkrealm, ThaiNovel, Sanook), but Google now wraps results in encrypted `/goto?url=` links and the
  browser was concurrently used by other research agents, so Google was only used as a secondary
  signal, not as a count source.
- Other sites: readAWrite's own search returned "ไม่พบรายการค้นหา" for "กลั่นลมปราณ" (it appears to
  index titles/tags, not chapter text), and its chapter pages do not contain the story text in the
  HTML (canvas rendering). readawrite.com, kawebook.com, inkrealm.co, novel.cafe are reachable by
  curl but I did not crawl their chapter text (novel.cafe looks machine-translated; ignored for
  "real Thai" claims).

**Bottom line up front:** Thai translations are *not* consistent. The same realm gets 2–4 different
Thai names across translators. For a glossary, pick one coherent translator "profile" (novel31-like,
novel41-like, novel45-like, or the readAWrite/KaweBook/inkrealm profile) rather than mixing.

## Master evidence table

"Count" = occurrences in the 171-chapter corpus (`[C]`), with per-source split in (parentheses)
where useful: 31=novel31, 41=novel41, 45=novel45, 05=novel05, SN=sanook_fanren.

| # | Chinese | Proposed English | Candidate Thai forms (corpus count) | Best-attested Thai | Confidence | Evidence |
|---|---|---|---|---|---|---|
| 1 | 练气 / 炼气 | Qi Refinement | **ฝึกปราณ 242** (31:169, 05:73) · **หลอมปราณ 98** (41:68, 45:30) · กลั่นลมปราณ 0 [C]; attested on readAWrite/KaweBook/inkrealm titles [G][O] | No single form. ThaiNovel translators: **ฝึกปราณ** or **หลอมปราณ**; readAWrite/KaweBook/inkrealm: **กลั่นลมปราณ** (as "ขั้น/ชั้นกลั่นลมปราณ") | high for all three being real; medium that any one is "the" form | Q1, Q2, Q3; also §2 |
| 2 | 筑基 | Foundation Establishment | **สร้างฐานราก 46** (31) · **สร้างรากฐาน 42** (05:33, 45:9) · **สร้างฐาน 133** (41, bare "ระดับสร้างฐาน") · ปูฐานราก 0 [C] (only construction web pages) | **ขั้นสร้างฐานราก** (31) / **ขั้นสร้างรากฐาน** (05,45) / **ระดับสร้างฐาน** (41). Google titles: "ขั้นสร้างฐานราก" [G][O] | high (สร้าง-รากฐาน is certain; prefix varies) | Q4, Q5 |
| 3 | 金丹 | Core Formation | **แก่นทอง 41** (41:36 bare, 45:5 "แก่นทองคำ") · **แก่นทองคำ 5** (45) · **แก่นปราณทองคำ 2** (05) · **ก่อแก่น 20** (31 "ขอบเขตก่อแก่น" 2; 41 "โอสถก่อแก่นทอง" etc.) · แก่นปราณทอง 0 · จินตัน 0 · หลอมแก่น 1 [C]; "ขั้นแก่นทองคำ…" many Google snippets [G] | **ขั้น/ระดับ + แก่นทองคำ (or bare แก่นทอง)** | high | Q6, Q7, Q8; §2.1 |
| 4 | 元婴 | Nascent Soul | **วิญญาณทารก 6** (41) · **ทารกวิญญาณ 1** (31) · **ขั้นก่อกำเนิด 1** + ก่อกำเนิด 5 (45) · วิญญาณก่อกำเนิด 0 · หยวนอิง/หยวนหยิง 0 [C] | **วิญญาณทารก** (41) — only low-count evidence; **ทารกวิญญาณ** (31) is the reverse order | low–medium | Q9, Q10; §2.2 |
| 5 | 初期 / 中期 / 后期 (stage of a realm) | Early / middle / late stage | Suffix right after a realm word: **ช่วงปลาย 14, ช่วงกลาง 6, ช่วงต้น 4**, ขั้นปลาย 2, ขั้นต้น 1 [C]; totals: ช่วงต้น 12 / ช่วงกลาง 40 / ช่วงปลาย 34 · ขั้นต้น 35 / ขั้นกลาง 29 / ขั้นปลาย 2 (mostly technique/item tiers, see notes) · ระดับต้น 18 / ระดับกลาง 49 / ระดับปลาย 0 (mostly non-realm tiers) · ชั้นต้น 1 / ชั้นกลาง 4 / ชั้นปลาย 0 · ระยะ… 0 [C] | **<realm> + ช่วงต้น / ช่วงกลาง / ช่วงปลาย** e.g. "ขั้นแก่นทองคำช่วงกลาง", "ระดับหลอมปราณช่วงปลาย"; numbered sub-levels = **ชั้น N** ("หลอมปราณชั้นแปด") or **ขั้น N** ("ฝึกปราณขั้นหนึ่ง") | high for ช่วง…; medium for numbered (ชั้น vs ขั้น split) | Q11, Q12, Q13, Q14 |
| 6 | 突破 | breakthrough | **ทะลวง 134** (05:48, 31:63, 41:7, 45:16) — ทะลวงขั้น 7, ทะลวงระดับ 8, ทะลวงขอบเขต (several), ทะลวงผ่าน 8, ทะลวงสู่ 14, ทะลวงขึ้น 6, การทะลวง 9 · บรรลุขั้น 6 · ฝ่าด่าน 2 · ทะลุขั้น/ฝ่าขั้น/ฝ่าวิชิต 0 [C] | **ทะลวง** (+ target: ทะลวงขั้น / ทะลวงระดับ / ทะลวงขอบเขต); "ทะลวงขั้น" confirmed [G][O] | high | Q15, Q16 |
| 7 | 境界 | realm | **ขอบเขต 58** (05:32, 31:17, 41:6, 45:3) incl. "ขอบเขตพลังฝึกตน" (tn150) · **ระดับการบำเพ็ญ 18** (45) · **ระดับ + realm** (41: "ระดับหลอมปราณ", "ระดับสร้างฐาน", "ระดับแก่นทอง") · ระดับขั้น 0 · ขั้นพลัง 0 [C] | **ขอบเขต** (esp. 05, 31); 45 uses **ระดับการบำเพ็ญ**; 41 uses **ระดับ** + realm | medium–high | Q17, Q18 |
| 8 | 灵根 | spiritual root | **รากวิญญาณ 249** (05:72, 31:60, 41:38, 45:77, SN:2) · รากปราณ 1 · ธาตุวิญญาณ 0 [C] | **รากวิญญาณ** (incl. "รากวิญญาณผสม", "รากวิญญาณห้าธาตุ") | high | Q19 |
| 9 | 灵气 | spiritual qi | **ปราณ 851** (05:287, 31:214, 41:92, 45:248, SN:10) · **พลังวิญญาณ 203** (05:54, 31:87, 41:52, 45:10) · **ปราณวิญญาณ 142** (45:136; "ปราณวิญญาณแห่งฟ้าดิน" 8) · **ลมปราณ 84** (45:48, 41:16, 31:9, SN:10, 05:1) · พลังปราณ 7 · พลังปราณวิญญาณ 1 · ปราณแท้ 5 · ทะเลปราณ 25 · ปราณฟ้าดิน 0 [C] | **No single term.** Translator-dependent: 45 = **ปราณวิญญาณ**; 05/31 = **ปราณ** / **พลังวิญญาณ**; 41 = **ปราณ** (หลอมปราณ/ปราณ); SN = **ลมปราณ/ลมปราณแท้** | medium | Q20, Q21, Q22, Q23; §2.6 |
| 10 | 修士 / 修仙者 | cultivator | **ผู้บำเพ็ญ 517** (05:109, 31:229, 41:156, 45:23) · ผู้บำเพ็ญเพียร 37 (05:16, 45:21) · นักบำเพ็ญ 9 · **ผู้ฝึกตน 2** (45) but frequent in tn150 (เตาเซียนรวมสมบัติ: "ผู้ฝึกตนอิสระเจินอวี้", synopsis) · ผู้ฝึกเซียน 0 · นักฝึกตน 0 · นักพรต 40 (ambiguous meaning, see notes) [C] | **ผู้บำเพ็ญ** (my corpus); **ผู้ฝึกตน** is common in other ThaiNovel translation (tn150) | high (ผู้บำเพ็ญ); medium for ผู้ฝึกตน as a general alternative | Q24, Q25 |
| 11 | 修仙 | cultivate immortality / cultivation | **บำเพ็ญเซียน 205** (05:16, 31:58, 41:123, 45:8) · การบำเพ็ญ 62 · บำเพ็ญเพียร 53 · วิถีเซียน 7 · ฝึกเซียน 1 [C]; "โลกบำเพ็ญเซียน" tag [O]; "คัมภีร์วิถีเซียน" (official title of 凡人修仙传) | **บำเพ็ญเซียน** (verb "cultivate to immortality"); "วิถีเซียน" = the immortal path / genre title word | high | Q26, Q27 |
| 12 | 丹田 | dantian | **ตันเถียน 64** (05:12, 31:24, 41:9, 45:19) · ทะเลปราณ 25 (05: sea-of-qi, not a translation of 丹田 itself) [C] | **ตันเถียน** | high | Q28 |
| 13 | 经脉 / 经络 | meridians | **เส้นลมปราณ 58** (45:48, 31:8, 41:2) · **เส้นชีพจร 20** (05:19, 41:1; also "เส้นชีพจรปราณ") · ชีพจร 70 (also "pulse") [C] | **เส้นลมปราณ** (majority); **เส้นชีพจร** in novel05 | medium–high | Q29, Q30 |
| 14 | 闭关 (closed-door cultivation) | seclusion | **ปิดด่าน 17** (05:2, 41:10, 45:5) incl. "ปิดด่านบำเพ็ญ" 2 · เก็บตัว 2 · จำศีล 1 (idiom "วิชาเต่าจำศีล", not 闭关) · ปิดประตู 16 (literal door) [C] | **ปิดด่าน** (often "ปิดด่านบำเพ็ญ") | high | Q31, Q32 |
| 15 | 渡劫 / 天劫 | cross tribulation / heavenly tribulation | **ทัณฑ์สวรรค์ 6** (05:6; "เผชิญทัณฑ์สวรรค์" 4) · เคราะห์ 24 (05:22, 45:2 — used for generic "misfortune", not 天劫) · เคราะห์สวรรค์ 0 · ภัยเคราะห์ 0 · ฝ่าเคราะห์ 0 · เคราะห์ฟ้า 0 [C] | **ทัณฑ์สวรรค์** for 天劫; 渡劫 = "เผชิญทัณฑ์สวรรค์" | low–medium (single translator, early chapters) | Q33, Q34; §2.3 |
| 16 | 心魔 | heart demon | **จิตมาร 4** (SN:4; ch22 title "กำเนิดจิตมาร", ch23 "'จิตมาร' ของผู้ฝึกจิต") · มารในใจ / ปีศาจในใจ / มารหัวใจ / ใจมาร / มารในจิต 0 [C] | **จิตมาร** (Sanook 凡人修仙传) | low–medium (only Sanook; ThaiNovel sample has 0) | Q35 |
| 17 | 寿元 | lifespan | **อายุขัย 61** (05:11, 31:38, 41:7, 45:2, SN:3) · อายุยืน 9 (adjective "long-lived") · ชั่วอายุ 0 [C] | **อายุขัย** | high | Q36, Q37 |

### Bonus (seen while counting, not part of the 17)

| Chinese | Thai in corpus | Count | Note |
|---|---|---|---|
| 灵石 | หินวิญญาณ 99 (31:96, 45:3) · ศิลาปราณ 0 [C] | 99 | glossary "ศิลาปราณ" [GL] not observed |
| 神识 | "สัมผัสวิญญาณ" (05) e.g. "เร่งใช้สัมผัสวิญญาณนำพาปราณต้นกำเนิด"; not counted systematically | — | only observed in novel05 |
| 灵力 | พลังวิญญาณ 203 (all novels) | 203 | functions as 灵力 (spiritual power) in most contexts |

## Quotes (exact text, with URLs)

All URLs are percent-decoded for readability (the site accepts them as-is; original encoded URLs are in
`.git/zresearch/work/quotes.txt` and `urls.txt`).

**Q1 — 练气 = ฝึกปราณ (novel31 ch3):**
> "หลินสวินรีบโคจร【เคล็ดฝึกปราณกระแสน้ำ】 จิตนึกคิดราวกับแปรเป็นเส้นไหมไร้รูปไปสัมผัสพลังวิญญาณ เขาไม่กล้าประมาทแม้แต่น้อย ค่อย ๆ ชักนำพลังวิญญาณสายนั้นเข้ามาอย่างระมัดระวัง"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/2ba00d23-20e1-4781-93d0-8ef9f2decf37`
(chapter title in the same novel: "ตอนที่ 3: ฝึกปราณขั้นหนึ่ง! โอสถบำรุงปราณ!" — from the novel's chapter list)
Also: novel31 ch2 "เหมาะกับผู้มีรากวิญญาณธาตุน้ำ สามารถฝึกไปได้ถึงระดับฝึกปราณขั้นสาม"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/c366ac5a-cfa5-4ed6-b3b5-7b11042b4c9a`

**Q2 — 练气 = หลอมปราณ (novel45 ch21):**
> "ระดับการบำเพ็ญของเขาถึงขั้นหลอมปราณชั้นแปดแล้ว พลังไม่ธรรมดา"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/63820d51-3ce1-4f63-8ff9-07920e21bdff`
Also novel41 ch1: "เมื่อ 2 วันก่อน เขายังลอบสังหารผู้บำเพ็ญเซียนระดับหลอมปราณชั้น 4 ด้วยมือตัวเอง"
`https://thai-novel.com/novels/ผ่านร้อยชาติ-สู่หนทางเซียน-d0ce9b46-af3b-4b83-b38b-dc4c44565c47/94138d38-7f99-4176-ba0b-b72e00881a4f`

**Q3 — กลั่นลมปราณ (title evidence, not in my crawled corpus):**
- readAWrite page title I loaded in the browser: "[จบ] ข้าก็แค่กลั่นลมปราณ 3,000 ปี - บทที่ 1 บรรพบุรุษขั้นกลั่นลมปราณ" — `https://www.readawrite.com/c/40f55093cf16a1fe41565771faa79799` **[G]**
- Google result titles: "ข้าก็แค่กลั่นลมปราณ 3000 ปี [จบ] - บทที่ 1 บรรพบุรุษขั้นกลั่นลมปราณ" (KaweBook); "บทที่ 15 ขั้นกลั่นลมปราณระดับสอง ผู้อาวุโสบุพเพ" (inkrealm) **[G]**
- "ทะลวงขั้น กลั่นลมปราณชั้นสาม!" (inkrealm, เซียนหญิงไม่ง้อวาสนา) **[O]**

**Q4 — 筑基 = สร้างฐานราก (novel31 ch1):**
> "บรรพชนของตระกูลเป็นมหาผู้บำเพ็ญระดับสร้างฐานราก มีอายุขัยยาวนานกว่าสองร้อยปี"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/8d5d57ef-299c-4ff8-a591-020adc8444c7`

**Q5 — 筑基 = สร้างรากฐาน (novel05 ch2) and สร้างฐาน (novel41):**
> novel05 ch2: "แม้แต่ผู้บำเพ็ญขั้นสร้างรากฐานช่วงต้นมาเอง เกรงว่าก็ยากจะหนีพ้นเงื้อมมือมรณะ"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/4047c811-3949-42a0-a4e5-b29b0e1072d9`
> novel41 ch2: "ตระกูลโจวถึงกับส่งผู้บำเพ็ญระดับสร้างฐาน 3 คน พร้อมคนในตระกูลระดับหลอมปราณช่วงปลายอีกหนึ่งกลุ่มมา"
`https://thai-novel.com/novels/ผ่านร้อยชาติ-สู่หนทางเซียน-d0ce9b46-af3b-4b83-b38b-dc4c44565c47/90d87ae7-c83f-42a8-9011-25fefffdd38e`
Google titles: "ขั้นสร้างฐานราก" (readAWrite "บทที่ 24 ขั้นสร้างฐานราก เรื่องดีต่อเนื่อง"; "ตอนที่ 153: คุณสมบัติของขั้นสร้างฐานราก ช่วงต้น") **[G]**; "ขั้นสร้างฐานราก" **[O]**

**Q6 — 金丹 = แก่นทองคำ (novel45 ch10):**
> "เหนือขั้นสร้างรากฐานยังมีขั้นแก่นทองคำ ขั้นก่อกำเนิด ขั้นแปรเทพ."
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/552a4d4c-434f-4a21-9da9-a65617b634e2`
Also novel45 ch31: "พลังย่อมเหนือกว่ามนุษย์ขั้นแก่นทองคำช่วงกลางเสียอีก"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/509e66ae-22d6-4def-8808-58334c0c1add`

**Q7 — 金丹 = แก่นทอง (bare; novel41 ch3):**
> "ต้องรู้ว่านี่คือโอสถล้ำค่าระดับ 3 ที่แม้แต่ผู้บำเพ็ญระดับแก่นทองยังต้องแย่งชิง"
`https://thai-novel.com/novels/ผ่านร้อยชาติ-สู่หนทางเซียน-d0ce9b46-af3b-4b83-b38b-dc4c44565c47/f69aab44-8206-4536-ab68-912861e1707c`
Google titles with "ขั้นแก่นทองคำ": "ตอนที่ 150: ขั้นแก่นทองคำช่วงกลาง" (ThaiNovel — verified in page text), "ตอนที่ 147: บทที่ 147 ขั้นแก่นทองคำจุติ!", "ขั้นแก่นทองคำ6ตำหนักขั้นปลาย" **[G]**

**Q8 — 金丹 = แก่นปราณทองคำ (novel05 ch20; the only source for this variant):**
> "เมื่อเข้าสู่ขั้นแก่นปราณทองคำแล้ว คุณสมบัติธาตุเหล่านี้จะหลอมรวมเป็นหนึ่งในปราณต้นกำเนิดแห่งแก่นปราณทองคำ"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/99374979-6cc5-42df-a549-92c9f5fbfddf`

**Q9 — 元婴 = วิญญาณทารก (novel41 ch9):**
> "ผู้บำเพ็ญระดับแก่นทองสมบูรณ์สูงสุดคนหนึ่งในสำนักจื่อหยางกำลังเตรียมทะลวงระดับวิญญาณทารก"
`https://thai-novel.com/novels/ผ่านร้อยชาติ-สู่หนทางเซียน-d0ce9b46-af3b-4b83-b38b-dc4c44565c47/03d67f46-a29a-47f1-b565-8a263995ea1e`

**Q10 — 元婴 = ทารกวิญญาณ (novel31 ch18) and ขั้นก่อกำเนิด (novel45 ch10):**
> novel31 ch18: "หรือแม้แต่กลายเป็นยอดฝีมือขอบเขตทารกวิญญาณในตำนาน ไม่ต้องคิดเลย!"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/bc0c7926-3e7e-486c-ba8e-07066ea8d7e2`
> novel45 ch10: "เหนือขั้นสร้างรากฐานยังมีขั้นแก่นทองคำ ขั้นก่อกำเนิด ขั้นแปรเทพ." (same URL as Q6)

**Q11 — stage = ช่วงกลาง (novel45 ch31):** "มนุษย์ขั้นแก่นทองคำช่วงกลาง" (URL as Q6 second)
**Q12 — stage = ช่วงปลาย (novel45 ch32):**
> "ระดับการบำเพ็ญของเจ้าจะก้าวขึ้นถึงขั้นแก่นทองคำช่วงปลาย เมื่อถึงตอนนั้น การจัดการสัตว์อสูรระดับห้าย่อมไม่ใช่เรื่องยาก"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/e74e8ecc-3e73-4dd0-b454-7811dbe1f484`
**Q13 — stage = ช่วงปลาย (novel41 ch2):** "พร้อมคนในตระกูลระดับหลอมปราณช่วงปลายอีกหนึ่งกลุ่มมา" (URL as Q5 second)
**Q14 — numbered sub-level with ชั้น (novel41 ch18):**
> "หลังปิดด่านฝึกหนักตลอด 1 เดือน ในที่สุดเขาก็ก้าวสู่ระดับหลอมปราณชั้น 2"
`https://thai-novel.com/novels/ผ่านร้อยชาติ-สู่หนทางเซียน-d0ce9b46-af3b-4b83-b38b-dc4c44565c47/581c4f1d-62a1-468f-9edb-277bc471c744`

**Q15 — 突破 = ทะลวงขั้น (novel05 ch4 / ch6):**
> ch4: "ผ่านไปหลายปียังไม่อาจทะลวงขั้นได้ ก็ต้องไสหัวไปเช่นกัน"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/4b960bd4-7f87-4455-9675-0f0873e482a5`

**Q16 — 突破 = ทะลวงระดับ / ทะลวงขอบเขต (novel31 ch2, novel05 ch4):**
> novel31 ch2: "เมื่อการฝึกตนของข้าทะลวงระดับแล้วอายุขัยเพิ่ม"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/c366ac5a-cfa5-4ed6-b3b5-7b11042b4c9a`
> novel05 ch4: "การทะลวงขอบเขตจากขั้นฝึกปราณชั้นหนึ่งไปชั้นสองก็ใช้เวลาอีกสามปีกว่า" (URL as Q15)

**Q17 — 境界 = ขอบเขต (novel31 ch18):**
> "แต่ถ้าอยากทะลวงไปถึงขอบเขตก่อแก่นที่สูงกว่า หรือแม้แต่กลายเป็นยอดฝีมือขอบเขตทารกวิญญาณในตำนาน ไม่ต้องคิดเลย!"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/bc0c7926-3e7e-486c-ba8e-07066ea8d7e2`

**Q18 — 境界 = ระดับการบำเพ็ญ (novel45) / "ขอบเขตพลังฝึกตน" (เตาเซียนรวมสมบัติ ch150):**
> novel45 ch21: "ระดับการบำเพ็ญของเขาถึงขั้นหลอมปราณชั้นแปดแล้ว" (URL as Q2)
> เตาเซียนรวมสมบัติ ch150: "ตามความเข้าใจของเขาที่มีต่อการแบ่งขอบเขตพลังฝึกตนอันเข้มงวด ความแตกต่างระหว่างระดับย่อยนั้น ยิ่งพลังฝึกตนสูงเท่าใด ความแตกต่างก็ยิ่งมากขึ้นเท่านั้น"
`https://thai-novel.com/novels/อ่านฟรี-300-ตอน-เตาเซียนรวมสมบัติ-ee99c7e2-cc11-4836-b9ff-abb0dcbe82b6/c501f4af-5e00-4561-927e-73d9445aeba4`

**Q19 — 灵根 = รากวิญญาณ (novel31 ch2):**
> "เหมาะกับผู้มีรากวิญญาณธาตุน้ำ สามารถฝึกไปได้ถึงระดับฝึกปราณขั้นสาม" (URL as Q1 second)
Also novel31 ch2: "ผู้มีรากวิญญาณห้าธาตุชั่วชีวิตยากจะสัมผัสช่วงปลายของระดับฝึกปราณ"

**Q20 — 灵气 = ปราณวิญญาณแห่งฟ้าดิน, 练气 = หลอมปราณ, sub-levels = ชั้น (novel45 ch10):**
> "ต้องนั่งในท่าห้าจุดหันสู่ฟ้า สัมผัสปราณวิญญาณแห่งฟ้าดิน หากชักนำปราณวิญญาณให้โคจรภายในร่างกายครบหนึ่งรอบได้ ก็ถือว่าเข้าสู่ขั้นหลอมปราณอย่างเป็นทางการ ขั้นหลอมปราณมีทั้งหมดเก้าชั้น"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/552a4d4c-434f-4a21-9da9-a65617b634e2`
Also novel45 ch7: "การทดสอบรากวิญญาณคือการตรวจสอบประเภทของธาตุ จำนวนรากวิญญาณ และระดับความสอดคล้องกับปราณวิญญาณแห่งฟ้าดิน"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/5ecf6c9a-e259-4f55-a64d-de958560782f`
(counts: "ปราณวิญญาณ" 136 in novel45, "ปราณวิญญาณแห่งฟ้าดิน" 8)

**Q21 — 灵气/灵力 = พลังวิญญาณ (novel31 ch2, novel05 ch1):**
> novel31 ch2: "ภายในเขียนเรื่องจุดชีพจรและเส้นลมปราณไว้อย่างแน่นขนัด สอนตั้งแต่วิธีสัมผัสพลังวิญญาณ วิธีดูดซับพลังวิญญาณ" (URL as Q1 second)
> novel05 ch1: "เขาหลับตารวบรวมสมาธิ พลังวิญญาณค่อย ๆ รวมตัวจากตันเถียน"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/b889f9b3-0c89-4ee0-8c5d-335481de9668`

**Q22 — 真气/qi = ลมปราณ (Sanook 凡人修仙传 ch20, ch28):**
> ch20: "ปักเข้าที่จุดลมปราณบนหลังของเขาอย่างคล่องแคล่ว"
`https://www.sanook.com/bookshelf/book/23877883505979005/88474130764056803/`
> ch28: "เขาก็รีบดึงลมปราณเก็บเข้าที่และออกจากห้องตรงไปยังทางเข้าหุบ" / "จับชีพจรเพื่อตรวจดูลมปราณแท้ภายในของเขา"
`https://www.sanook.com/bookshelf/book/23877883505979005/88474137340731653/`

**Q23 — ปราณ generic (novel05 ch1):** "ทำลายปราณ…" / "ปราณขุ่นยังคงอยู่" etc. (851 total)

**Q24 — 修士 = ผู้บำเพ็ญ (novel31 ch1, novel31 ch5):**
> "พวกเขาเป็นตระกูลผู้บำเพ็ญเซียนที่แข็งแกร่งที่สุดในละแวกนี้" (URL as Q4)
> "คิดดูแล้ว เวลาของผู้บำเพ็ญเซียนนี่ช่างไม่พอใช้เสียจริง"
`https://thai-novel.com/novels/รากวิญญาณเสื่อมถูกเหยียด-แต่-1-ชั่วยามข้าฝึกคาถาสำเร็จ-2fa6c72d-ff8c-4420-b60e-7254209337f5/ce3a8797-10da-4d0e-afdd-e18b7d97583a`

**Q25 — 修士 = ผู้ฝึกตน (เตาเซียนรวมสมบัติ ch150):**
> "เมื่อถูกถามถึงพลังฝึกตนของผู้ฝึกตนอิสระเจินอวี้ เฉินเหยาเอ๋อร์ดูจะลังเลอย่างเห็นได้ชัด"
`https://thai-novel.com/novels/อ่านฟรี-300-ตอน-เตาเซียนรวมสมบัติ-ee99c7e2-cc11-4836-b9ff-abb0dcbe82b6/c501f4af-5e00-4561-927e-73d9445aeba4`

**Q26 — 修仙 = บำเพ็ญเซียน (novel41 ch9 / ch18):**
> "นางปิดด่านบำเพ็ญเซียนอยู่ในห้องสงบแทบตลอดทั้งปี" (novel41 ch9; URL as Q9)
> "หลังปิดด่านฝึกหนักตลอด 1 เดือน ในที่สุดเขาก็ก้าวสู่ระดับหลอมปราณชั้น 2" (novel41 ch18; URL as Q14)

**Q27 — 修仙/仙道 = วิถีเซียน (novel05 ch7):**
> "วิถีเซียนกับโลกปุถุชนดำรงอยู่ร่วมกัน แต่ฝ่ายแรกเป็นผู้ครอบงำฝ่ายหลัง"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/917981aa-1090-4572-9bfa-0b3c0958f01f`

**Q28 — 丹田 = ตันเถียน (novel05 ch1):** "พลังวิญญาณค่อย ๆ รวมตัวจากตันเถียน" (URL as Q21 second)

**Q29 — 经脉 = เส้นลมปราณ (novel45 ch21):**
> "เมื่อปราณวิญญาณหลั่งไหลผ่าน เส้นลมปราณที่ขยายกว้างขึ้นหลังการหลอมกายของหลี่เจิงเทียนก็ได้รับการบำรุง"
`https://thai-novel.com/novels/คนธรรมดาฝึกเซียน-ชิงชะตากับฟ้า-e602f442-68f7-49ee-ab78-6023b126e369/63820d51-3ce1-4f63-8ff9-07920e21bdff`

**Q30 — 经脉 = เส้นชีพจร (novel05 ch1):** "นำพาปราณต้นกำเนิดให้ไหลเวียนไปตามเส้นชีพจรปราณ กระแสปราณสายหนึ่งเริ่มเคลื่อนช้า ๆ ไปตามเส้นชีพจร" (URL as Q21 second)

**Q31 — 闭关 = ปิดด่าน (novel41 ch18):** "หลังปิดด่านฝึกหนักตลอด 1 เดือน" (URL as Q14)
**Q32 — 闭关 = ปิดด่านบำเพ็ญ (novel05 ch17):**
> "เจ้าสำนักปิดด่านบำเพ็ญมานาน หากมีเรื่องสำคัญก็จุดธูปเรียกท่านออกมาได้"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/5fe09f96-8f46-4eac-b11e-d417b5e00e53`

**Q33 — 天劫 = ทัณฑ์สวรรค์ (novel05 ch1):**
> "ต่างกวาดตามองไปรอบทิศ อยากรู้ให้แน่ชัดว่าใครกำลังเผชิญทัณฑ์สวรรค์อีกแล้ว"
`https://thai-novel.com/novels/บันทึกพิสดารแห่งขุนเขาและสายน้ำ-75f00930-6167-476a-bb46-10402473cf68/b889f9b3-0c89-4ee0-8c5d-335481de9668`

**Q34 — เคราะห์ = generic "misfortune" (novel05 ch2):** "จะได้ไม่พลอยรับเคราะห์ไปด้วย" / novel45 ch28 "หากน้องชายรอดพ้นเคราะห์ใหญ่ไปได้" — NOT 天劫.

**Q35 — 心魔 = จิตมาร (Sanook คัมภีร์วิถีเซียน ch22 title / ch23):**
> ch22 title: "ตอนที่ 22 กำเนิดจิตมาร" — `https://www.sanook.com/bookshelf/book/23877883505979005/88474134924812258/`
> ch23: "สิ่งที่เกือบจะเอาชีวิตเขาไม่ใช่ 'ธาตุไฟเข้าแทรก' แต่เป็น 'จิตมาร' ของผู้ฝึกจิต … ต่อไปเขาอาจจะถูกจิตมารยึดครอง"
`https://www.sanook.com/bookshelf/book/23877883505979005/88474135327460235/`

**Q36 — 寿元 = อายุขัย (novel31 ch1):** "มีอายุขัยยาวนานกว่าสองร้อยปี" (URL as Q4)
**Q37 — 寿元 = อายุขัย (Sanook ch20):** "กินเข้าไปจะช่วยเพิ่มกำลังในร่างกายโดยแลกกับอายุขัยของผู้ที่ใช้มัน" (URL as Q22 first)

## 2. Answers to the orchestrator's specific pair checks

### 2.1 金丹: "แก่นทอง" vs "แก่นปราณทอง"
- **แก่นทอง** family dominates: bare แก่นทอง 41 (novel41: 36, always with ระดับ/ขั้น-style prefix "ระดับแก่นทอง"), **แก่นทองคำ** 5 (novel45), plus Google snippets for "ขั้นแก่นทองคำ…" (several) [G].
- **แก่นปราณทอง** bare = 0; **แก่นปราณทองคำ** = 2 (only novel05, 1 translator) [C]. So if the glossary's "แก่นปราณทอง" is to be justified by real text, the text actually shows **แก่นทองคำ** (or แก่นทอง), not แก่นปราณทอง. "ก่อแก่น" (novel31 "ขอบเขตก่อแก่น") and novel41's "โอสถก่อแก่นทอง" are verb-phrases ("forming the core"), not the realm noun.
- → Use **ขั้นแก่นทองคำ** (best-attested in text + Google titles). "แก่นปราณทอง" remains unverified.

### 2.2 元婴: "ทารกวิญญาณ" vs "วิญญาณก่อกำเนิด"
- **วิญญาณทารก 6** (novel41) — highest attested; **ทารกวิญญาณ 1** (novel31); **ขั้นก่อกำเนิด 1** (novel45; the "generation" pun). **วิญญาณก่อกำเนิด = 0** in my corpus and not seen in Google titles [C][G].
- → "วิญญาณก่อกำเนิด" is unattested in my data. "ทารกวิญญาณ" is real but rare (1 occurrence vs 6 for the reversed order).

### 2.3 天劫 / 渡劫: "เคราะห์สวรรค์" vs "ทัณฑ์สวรรค์"
- **ทัณฑ์สวรรค์ 6** (novel05 only; pattern "เผชิญทัณฑ์สวรรค์" 4) [C]; **เคราะห์สวรรค์ 0**, ภัยเคราะห์ 0, ฝ่าเคราะห์ 0 [C]. Plain เคราะห์ is common (24) but means ordinary "misfortune" ("พลอยรับเคราะห์", "รอดพ้นเคราะห์ใหญ่").
- → **ทัณฑ์สวรรค์** is attested (single translator); 渡劫 is rendered "เผชิญทัณฑ์สวรรค์". Caveat: only novel05 (25 early chapters) has tribulation content; other novels in my sample haven't reached it. "เคราะห์สวรรค์" may exist elsewhere but was not observed.

### 2.4 境界: "ขอบเขต" vs "ระดับขั้น" vs "ขั้นพลัง"
- **ขอบเขต 58** (all four ThaiNovel books; "ขอบเขตพลังฝึกตน" in tn150; "ขอบเขตทารกวิญญาณ"/"ขอบเขตก่อแก่น" in novel31; "ทะลวงขอบเขต" in novel05).
- **ระดับการบำเพ็ญ 18** (novel45 only); **ระดับ+X** as realm (novel41).
- **ระดับขั้น 0**, **ขั้นพลัง 0** [C].
- → **ขอบเขต** is the best-attested; "ระดับขั้น/ขั้นพลัง" not observed in Thai novel text (may come from the glossary [GL]).

### 2.5 Stages: "ขั้นต้น/ขั้นกลาง/ขั้นปลาย" vs "ช่วงต้น/ช่วงกลาง/ช่วงปลาย" (with กลั่นลมปราณ / any realm)
- When a stage suffix attaches directly to a realm word, **ช่วง…** wins: ช่วงปลาย 14, ช่วงกลาง 6, ช่วงต้น 4 (vs ขั้นปลาย 2, ขั้นต้น 1) [C]. Examples: "ขั้นแก่นทองคำช่วงกลาง", "ระดับหลอมปราณช่วงปลาย", "ขั้นสร้างรากฐานช่วงต้น", "ขั้นแก่นทองคำช่วงปลาย".
- **ขั้นต้น/กลาง/ปลาย** (35/29/2) is used mostly for *tiers of things/techniques*: "วิชาหลอมอาวุธระดับหนึ่งขั้นกลาง", "ยันต์ขั้นต้น/ขั้นกลาง", "สัตว์อสูรระดับหนึ่งขั้นกลาง", "วิชาขั้นต้นสามวิชา" — not for realm stages.
- **ระดับต้น/กลาง** (18/49) also mostly non-realm tiers ("ชาวประมงระดับต้น", "ยันต์ระดับ…"); **ระดับปลาย 0**.
- For numbered sub-levels, Thai uses **ชั้น N** ("ฝึกปราณชั้นหนึ่ง", "หลอมปราณชั้นแปด", "ระดับหลอมปราณชั้น 4", "กลั่นลมปราณชั้นสาม" [O]) or **ขั้น N** ("ฝึกปราณขั้นหนึ่ง", "ฝึกปราณขั้นสาม").
- → Recommend "ช่วงต้น/ช่วงกลาง/ช่วงปลาย" after realm names; avoid "ขั้นต้น/กลาง/ปลาย" for realm stages (reads as technique tier).

### 2.6 灵气 / 灵力: "ลมปราณ" vs "พลังปราณวิญญาณ" (+ "พลังวิญญาณ")
- **พลังปราณวิญญาณ = 1** only (novel45); "ปราณวิญญาณ" 142 (novel45: 136, incl. "ปราณวิญญาณแห่งฟ้าดิน" 8 = 天地灵气) [C].
- **ปราณ 851** (generic qi; all books), **พลังวิญญาณ 203** (灵力/spiritual power; "ดูดซับพลังวิญญาณ" in novel31; "พลังวิญญาณค่อย ๆ รวมตัวจากตันเถียน" novel05), **ลมปราณ 84** (novel45 48, novel41 16, novel31 9, Sanook 10), **พลังปราณ 7** [C].
- → No single global winner. If you want a "safe general" pair: 灵气 = **ปราณ / ปราณวิญญาณ** (or ลมปราณ), 灵力 = **พลังวิญญาณ**; "พลังปราณวิญญาณ" is attested only once.

### 2.7 灵根 / 丹田 / 经脉
- 灵根 = **รากวิญญาณ** (249) — certain. ธาตุวิญญาณ 0.
- 丹田 = **ตันเถียน** (64) — certain.
- 经脉 = **เส้นลมปราณ** (58) majority, but **เส้นชีพจร** (20, novel05) exists; "ชีพจร" alone (70) usually means pulse/point ("จุดชีพจร", "จับชีพจร").

## 3. Translator profiles (useful for a consistent glossary)

Counted per book (sums from the same corpus):

| Concept | novel31 (รากวิญญาณเสื่อม…) | novel41 (ผ่านร้อยชาติ…) | novel45 (คนธรรมดาฝึกเซียน…) | novel05 (บันทึกพิสดาร…) | Sanook (คัมภีร์วิถีเซียน) |
|---|---|---|---|---|---|
| 练气 | ฝึกปราณ (169) | หลอมปราณ (68) | หลอมปราณ (30) | ฝึกปราณ (73) | (not reached in free ch) |
| 筑基 | สร้างฐานราก (46) | สร้างฐาน (133, "ระดับสร้างฐาน") | สร้างรากฐาน (9) | สร้างรากฐาน (33) | — |
| 金丹 | ขอบเขตก่อแก่น (2) | แก่นทอง (36) | แก่นทองคำ (5) | แก่นปราณทองคำ (2) | — |
| 元婴 | ทารกวิญญาณ (1) | วิญญาณทารก (6) | ขั้นก่อกำเนิด (1) | — | — |
| 境界 | ขอบเขต (17) | ระดับ (250 uses of ระดับ total) + ขอบเขต 6 | ระดับการบำเพ็ญ (18) + ขอบเขต 3 | ขอบเขต (32) | — |
| 经脉 | เส้นลมปราณ (8) | เส้นลมปราณ 2 + เส้นชีพจร 1 | เส้นลมปราณ (48) | เส้นชีพจร (19) | ชีพจร (2) |
| 灵气/qi | ปราณ 214, พลังวิญญาณ 87 | ปราณ 92, พลังวิญญาณ 52, ลมปราณ 16 | ปราณวิญญาณ 136, ปราณ 248, ลมปราณ 48 | ปราณ 287, พลังวิญญาณ 54 | ลมปราณ 10 |
| 天劫 | — | — | — | ทัณฑ์สวรรค์ (6) | — |
| 闭关 | — | ปิดด่าน (10) | ปิดด่าน (5) | ปิดด่าน (2) | — |

Observation: novel31/05 use ฝึกปราณ + สร้าง(ราก)ฐาน + ขอบเขต; novel41/45 use หลอมปราณ; novel41 uses ระดับ+X and bare แก่นทอง; novel45 uses ระดับการบำเพ็ญ + แก่นทองคำ + ปราณวิญญาณ; novel05 is the outlier with ทัณฑ์สวรรค์, แก่นปราณทองคำ, เส้นชีพจร.

## 4. Not found / uncertain (be honest)

1. **元婴** is weakly attested overall (counts 6 / 1 / 1). "วิญญาณก่อกำเนิด" and "หยวนอิง" = 0 in my corpus and not seen in Google titles. Could not verify "ทารกวิญญาณ" vs "วิญญาณทารก" beyond counts above. Treat as low confidence.
2. **金丹 "แก่นปราณทอง"** (glossary form) not observed; only **แก่นปราณทองคำ** (2×, novel05). "หลอมแก่นทอง" not observed; "ก่อแก่น" exists mainly as verb/compound ("โอสถก่อแก่นทอง").
3. **天劫**: only **ทัณฑ์สวรรค์** observed (novel05, 6×). "เคราะห์สวรรค์", "ภัยเคราะห์", "ฝ่าเคราะห์", "ข้ามด่านเคราะห์" = 0 in corpus/snippets. Absence is not proof — tribulation arcs are late-plot material and my chapters are early (max ch 208 / 448+).
4. **心魔**: only **จิตมาร** (Sanook ch22–23, 4×); all other candidates = 0. ThaiNovel corpus (171 ch) has zero 心魔 translations, so this is single-source.
5. **"ผู้ฝึกตน" vs "ผู้บำเพ็ญ"**: my corpus strongly favors ผู้บำเพ็ญ (517 vs 2), but the separate tn150 page (เตาเซียนรวมสมบัติ) uses ผู้ฝึกตน repeatedly (its synopsis too). Both are real; frequency depends on translator. I did not count "ผู้ฝึกตน" over the whole site.
6. **灵气 vs 灵力**: the mapping is fuzzy across translators: พลังวิญญาณ is used for both "spiritual power/energy" (灵力) and "spiritual qi" absorbed from heaven-and-earth (novel31 ch2 "ดูดซับพลังวิญญาณ"); "ปราณวิญญาณ" is novel45's word for 灵气; "ลมปราณ" is novel45/Sanook's word for internal qi (真气-ish). No single-term equivalence can be claimed.
7. **Stages**: "ช่วง…" is best attested in my ThaiNovel sample, but the orchestrator's inkrealm evidence uses "ชั้นสาม" (numbered) and possibly "ขั้น…" patterns I didn't crawl; inkrealm/readAWrite/KaweBook text was not crawled, so their stage conventions are only known from titles/snippets ("ขั้นกลั่นลมปราณระดับสอง", "กลั่นลมปราณชั้นสาม").
8. **novel02** (ความทรงจำพันปี พลิกวิถีเซียนสามัญ) failed to crawl (offset detection + site rate limits); no data from it.
9. **Sanook** is paywalled from ch31 (only ch1–30 free); 凡人修仙传's later realm vocabulary (筑基/结丹/元婴 stages) could not be read there. (The tn150 page is from เตาเซียนรวมสมบัติ, a different book.)
10. Google result URLs could not be extracted programmatically (encrypted goto links); therefore "Google evidence" is title/snippet text only, and no counts were derived from Google. Search-estimate numbers were not available (Google no longer displays result counts for these queries).
11. "นักพรต" (40) — likely renders 道士/道修 ("Taoist/priest") or generic cultivator; I did not disambiguate it, so I did not count it as a 修士 translation.
12. Thai translator variance is large enough that a "most used" answer for 练气/筑基/金丹/元婴 depends on which site family you weight: ThaiNovel (ฝึกปราณ/หลอมปราณ, สร้างฐานราก/สร้างรากฐาน, แก่นทอง(คำ), วิญญาณทารก/ทารกวิญญาณ) vs readAWrite/KaweBook/inkrealm (กลั่นลมปราณ, ขั้นสร้างฐานราก, ขั้นแก่นทองคำ). I did not rank site families by market share.

## 5. Where the data lives (for re-checks)

- `C:\Code\Sovereign_Glance\.git\zresearch\work\corpus\*.jsonl` — 171 chapters (novel05/31/41/45 + sanook_fanren), fields: novel, num, title, url, text.
- `C:\Code\Sovereign_Glance\.git\zresearch\work\cache\` and `cache_snk\` — raw HTML caches.
- `...\work\counts.json`, `stats2.txt`, `stats3.txt`, `final_stats.txt`, `contexts_report.txt`, `ctx_out1..5.txt`, `quotes.txt`, `urls.txt` — counts, contexts, quotes, decoded URLs.
- Scripts: `work\tn_crawl.py`, `snk_crawl.py`, `count.py`, `ctx2.py`, `quotes.py`, `q_contexts.py`.
- No repository files outside `.git/zresearch/` were modified.
