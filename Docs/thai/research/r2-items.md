# r2 — Thai xianxia terms for organisations, items, cultivation objects

Research only. No repo file other than this report was touched.
Compiled 2026-12-30.

## 1. Method

**Corpus of real Thai xianxia novel text** (raw HTML fetched and stripped, NOT machine translation, NOT AI summaries):

| ID | Novel | Translator / site | Sample | URL |
|----|-------|-------------------|--------|-----|
| INK | ราชันกระบี่ไร้พ่าย! หนึ่งกระบี่สังหารทั่วหล้า! (xianxia, "เทพเซียน / ฝึกเซียน / บำเพ็ญเพียร" tags) | เอเจนท์, INKREALM | 126 chapters (ch 1–70, ~175–180, 799–828) | https://inkrealm.co/novel/caftbvi1pkbn |
| SNK | คัมภีร์วิถีเซียน (A Record of a Mortal's Journey to Immortality) | Sanook Bookshelf | 30 chapters (ch 1–30) | https://www.sanook.com/bookshelf/book/23877883505979005/ |
| TN | ยอดเจ้าสำนักไร้เทียมทาน ลงทุนปั้นศิษย์เทพ ชิงลิขิตฟ้า (sect-building xianxia) | ThaiNovel | 4 chapters (ch 1, 5, 9, 13) | https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3 |

160 chapter files, ~880 KB of Thai text. Counts below = substring hits over this corpus (`ink` / `snk` / `tn` breakdown).

**Web evidence** = Google (th locale, quoted phrases) result snippets, run through a real browser session. Snippets are from indexed Thai novel pages (inkrealm, kawebook, readawrite, thai-novel, dek-d, goodnovel, webnovel, lanniyay, landnovel, fictionlog, mebmarket) and Thai fandom FB groups. **Caveats:** for web hits I have the site + exact snippet, but in most cases not the full chapter URL (Google's redirect URLs were opaque); they are labelled `web:` and the search phrase is given. ReadAWrite chapter bodies could not be fetched (font-obfuscated .raw files) — ReadAWrite appears only as web snippets.

**Additional primary source:** Pantip thread https://pantip.com/topic/40006485 ("ในหนังจีน ศิษย์นอกสำนักกับในสำนักต่างกันยังไงคะ") — native reader/writer usage, fetched and read in full.

---

## 2. Evidence table

Format: `candidate (corpus count · web hits)`. Counts are corpus hits across INK+SNK+TN; web hits = distinct relevant result snippets found.

### 2.1 Organisations — 宗门 / 门派 / 帮 / 教

| Chinese | Candidates (corpus · web) | Best-attested | Conf | Quote + URL |
|---|---|---|---|---|
| 宗门 (sect) | **สำนัก** (321 · many) · นิกาย (2 · 0 in novels) · พรรค (10 · 0 for 宗) · ขุมกำลัง (10) | **สำนัก** | high | "ในฐานะสำนักใหญ่เลื่องชื่อแห่งแดนใต้ สำนักกระบี่มีเทือกเขาสิบหมื่นบรรพตหนุนหลัง" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531665 · Pantip: "เป็นศิษย์ทั่วไปของสำนักเรียนเฉพาะวิชาพื้นฐาน" — https://pantip.com/topic/40006485 |
| 宗门 name prefix | สำนัก + name: สำนักกระบี่, สำนักตงหลิน, สำนักชิงเต๋า, สำนักสัตตทมิฬ, สำนักจิ่วหยวน, สำนักจันทรากระจ่าง, สำนักหลิวหยุน (web), สำนักกระบี่ชิงหมิง (web), สำนักหัวซาน (wiki), สำนักเฮ่าเทียน (web) | **สำนัก…** | high | "ตอนที่ 858: สำนักชิงเต๋า แผนกมืด ผู้กวาดล้าง!" — https://inkrealm.co/novel/caftbvi1pkbn/c/15532530 · "ณ สำนักกระบี่ชิงหมิง ที่แห่งนี้ยังมี 'อาจารย์ลุง'…" — Facebook Hongsamutonline post (https://www.facebook.com/Hongsamutonline/posts/1395542007576511/) |
| 帮 (gang) | พรรค (9 snk + 1 tn) | **พรรค** | med-high | "ส่วนพรรคที่สามารถคานกำลังต่อต้านกับสำนักสัตตทมิฬได้คือ 'พรรคหมาป่า'" — https://www.sanook.com/bookshelf/book/23877883505979005/88474128079701905/ |
| 教 (religious order) | นิกาย (2, INK) | **นิกาย** (rare; only for 教/religious orders) | low-med | "แม้สำนักกระบี่จะรั้งท้ายในบรรดาหนึ่งสำนักสองหุบเขาสามนิกาย" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531727 |

Verdict: **สำนัก is the default for 宗门 and 门派**; พรรค is for 帮-type gangs; นิกาย is rare and not used as the generic sect word in these novels.

### 2.2 People — 长老 / 掌门 / 宗主 / 弟子 / 内门外门 / 师兄…姐妹

| Chinese | Candidates (corpus · web) | Best-attested | Conf | Quote + URL |
|---|---|---|---|---|
| 长老 (elder) | **ผู้อาวุโส** (42: ink 25, snk 16, tn 1) · ผู้เฒ่า (10, INK — same character, alternate in-text) · ผู้อาวุโสสูงสุด (0) | **ผู้อาวุโส** | high | "หยางเย่และผู้อาวุโสเชียนเดินเคียงคู่กันไป" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531671 · "นอกจากจะเป็นผู้ที่มีตำแหน่งเจ้าสำนัก กลุ่มผู้อาวุโสและหัวหน้าฝ่ายแล้ว…" — https://www.sanook.com/bookshelf/book/23877883505979005/88474121368814654/ |
| 掌门 / 宗主 (sect master) | **เจ้าสำนัก** (65: snk 19, tn 46) · ประมุขสำนัก (1, TN) · หัวหน้าสำนัก (0) · หัวหน้าฝ่าย (3, "peak/hall head") · ศิษย์เอก (5) | **เจ้าสำนัก** | high | "【ตรวจพบโฮสต์รับตำแหน่งประมุขสำนักตงหลิน ระบบสุดยอดเจ้าสำนัก ตื่นจากการหลับใหลโดยพลัน!】" (same chapter also titled "เจ้าสำนักตงหลิน") — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/325d0f04-78a2-4cec-9726-78a563a8b553 · Wikipedia สำนักฉวนเจิน: "เจ้าสำนักต่อจากเฮ้งเต็งเอี้ยง" |
| 弟子 (disciple) | **ศิษย์** (391: ink 94, snk 272, tn 25) | **ศิษย์** | high | "ในฐานะที่เป็นศิษย์พี่ของเจ้าเด็กรับใช้ นางจะยอมให้คนอื่นมาดูถูกศิษย์น้องของตนได้อย่างไร?" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531716 |
| 外门弟子 / 内门弟子 | **ศิษย์สายนอก** (21: ink 15, snk 6) · **ศิษย์สายใน** (3, SNK + Pantip 1) · ศิษย์นอก / ศิษย์ใน as compounds = 0 ("ศิษย์ในสำนัก" = "disciples in the sect", not inner disciple) | **ศิษย์สายนอก / ศิษย์สายใน** | high | "ถ้าผ่านจะได้เข้าเป็นศิษย์สายใน ถ้าไม่ผ่านก็จะถูกส่งให้ศิษย์สายนอกพิจารณา" — https://www.sanook.com/bookshelf/book/23877883505979005/88474127140182808/ · Pantip: "ศิษย์สายใน เป็นผู้มีพรสวรรค์ที่ผ่านการคัดเลือกจากศิษย์สายนอก" — https://pantip.com/topic/40006485 |
| 师兄 / 师姐 / 师弟 / 师妹 | **ศิษย์พี่** (122: snk 118, ink 4) · **ศิษย์น้อง** (17: snk 15, ink 2) · ศิษย์พี่หญิง (1, INK) | **ศิษย์พี่ / ศิษย์น้อง** (+ หญิง) | high | "ศิษย์พี่หาน ท่านนี่ช่างไม่สนใจเรื่องภายนอกเสียจริง เรื่องใหญ่เพียงนี้ยังไม่รู้อีกหรือ?" — https://www.sanook.com/bookshelf/book/23877883505979005/88474132508892767/ · "ตอนที่ 176 ศิษย์พี่หญิง" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531841 |
| 师父 (master) | **อาจารย์** (49: snk 30, ink 13, tn 6) | **อาจารย์** | high | "กลายเป็นศิษย์ของข้าแล้ว ในฐานะอาจารย์ย่อมต้องมอบของขวัญ…" — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/1b878940-3fd3-4ce3-aa5f-84cd394663f4 |
| 散修 (rogue cultivator) | **ผู้ฝึกตนอิสระ** (0 corpus · 5 web) · **ผู้ฝึกตนพเนจร** (2, INK) · นักบำเพ็ญอิสระ / เซียนอิสระ / นักพรตอิสระ (0 · 0) | **ผู้ฝึกตนอิสระ** (modern), ผู้ฝึกตนพเนจร (INK text) | med-high | "เหล่าลูกหลานตระกูลใหญ่และผู้ฝึกตนพเนจรจากเมืองต่างๆ ที่อยู่ใกล้เคียงกับสำนักกระบี่ล้วนเดินทางมาเข้าร่วม" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531678 · web: "จากผู้ฝึกตนอิสระ! สู่เส้นทางเซียนเหนือฟ้า" (inkrealm novel title, Google snippet); "พอมาเป็นผู้ฝึกตนอิสระ สุขภาพจิตของฉันก็ดีขึ้นเยอะ" (inkrealm); "ผู้ฝึกตนอิสระในตลาดวิเศษ" (WebNovel blurb) |

### 2.3 Items and resources

| Chinese | Candidates (corpus · web) | Best-attested | Conf | Quote + URL |
|---|---|---|---|---|
| 法宝 (artifact / magic treasure) | **สมบัติวิเศษ** (0 corpus · 5 web) · สมบัติปราณ (1, INK) · สมบัติล้ำค่า (2, INK ch title) · ของวิเศษ (2, INK) · ศาสตราเวท (0 · 1) · อาวุธวิเศษ (0 · 1, non-novel) · สมบัติวิญญาณ (0 · 1 kawebook) | **สมบัติวิเศษ** | med-high | web (Facebook group คัมภีร์วิถีเซียน): "สมบัติในเรื่องคัมภีร์วิถีเซียนมี 4 ระดับ 1)สมบัติวิเศษ … 2)สมบัติสะท้านฟ้า" · web (kawebook): "มันคือสมบัติวิเศษที่เทียบกับระดับสร้างรากฐาน มันถูกเรียกว่า สมบัติวิเศษสวรรค์." · web (readawrite chapter title): "ข้ามาทำฟาร์มในโลกเซียน (จบ) - ตอนที่ 3 ทั้งร่างล้วนเป็นสมบัติวิเศษ" · corpus INK: "ไม่เพียงแต่จะได้รับรางวัลเป็นโอสถ แผ่นยันต์ และสมบัติปราณของสำนักเท่านั้น" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531678 |
| 法器-like / weapon-artifact | **ศาสตราเวท** (1 web text + 1 game FB post) · อาวุธ (10 corpus, generic) | ศาสตราเวท (one translator's term; also "อาวุธเวท") | low-med | web (inkrealm, ch "ตอนที่ 41 อาวุธเวทขั้นสาม!"): "'ตูม!' พลังปราณกระบี่น้ำแข็งฟันลงบนศาสตราเวทของสยงเลี่ย ไอเย็นอันน่าสะพรึงกลัวแผ่กระจายไปทั่วบริเวณ" |
| 灵石 (spirit stone) | **ศิลาปราณ** (0 corpus · 5 web) · **หินวิญญาณ** (1, INK · 5 web) · หินพลังงาน (6, INK — same novel) · ศิลาวิญญาณ (0) · หินปราณ (0) · ศิลาเซียน (0 · 1 FB) | **ศิลาปราณ** and **หินวิญญาณ** both current; ศิลาปราณ more literary/consensus, หินวิญญาณ common in system/webnovel titles | high (either) | web (inkrealm, ch "ตอนที่ 26 หาศิลาปราณ" | เซียนหญิงคืนโลก): "หลินช่านใช้จิตสัมผัสตรวจสอบดูเห็นศิลาปราณอยู่เต็มถุง" · web (thai-novel, "เป็นเซียนมันเสี่ยงไปเลี้ยงปลาดีกว่า ตอนที่ 40: การขาดแคลนศิลาปราณ") · corpus INK: "พวกเรามิได้พกหินวิญญาณติดตัวมามากมายปานนั้น" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531675 · web (mebmarket): "【เงินทุนประจำวัน: 1,000,000 หินวิญญาณ】" |
| 丹药 (elixir / pill) | **โอสถ** (9, INK) · ยาเม็ด (2, SNK) · ยาวิเศษ (4, SNK) · ยา (generic) | **โอสถ** for 丹药 in xianxia register; ยาเม็ด/ยาวิเศษ in a mortal-world/sect novel | med-high | corpus INK: "ไม่เพียงแต่จะได้รับรางวัลเป็นโอสถ แผ่นยันต์ และสมบัติปราณของสำนักเท่านั้น" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531678 · corpus SNK: "ยาเม็ดนั้นก็เริ่มออกฤทธิ์ ใบหน้าที่ขาวซีดของศิษย์พี่ลี่เริ่มมีเลือดฝาด" — https://www.sanook.com/bookshelf/book/23877883505979005/88474125261134407/ |
| 破境丹 / 突破丹药 (breakthrough pill) | **โอสถทะลวงขั้น** (0 corpus · 3 web) · **ยาทะลวงขั้น** (0 · 1 webnovel) · โอสถฝ่าขั้น (0 · 0) | **โอสถทะลวงขั้น** (with ยาทะลวงขั้น also used) | med-high | web (inkrealm, ch "ตอนที่ 20 … โอสถทะลวงขั้นวิญญาณยุทธ์!"): "รางวัลอันมหาศาล โอสถทะลวงขั้นวิญญาณยุทธ์!" · web (lanniyay.com): "บทที่ 383 : ความลับแตกและโอสถทะลวงขั้น" · web (WebNovel TH): "บทที่ 58: ชวี่เจินเจินตั้งครรภ์ที่ 2 ยาทะลวงขั้น!" |
| 炼丹 (alchemy) | **ปรุงยา** (23, SNK) · หลอมยา (0) · ปรุงโอสถ (0) · หลอมโอสถ (0) | **ปรุงยา** | high | "แม้ว่าท่านหมอม่อจะรู้ขั้นตอนการปรุงยาวิเศษเหล่านี้ แต่เขาไม่มีส่วนผสมอยู่ในมือ" — https://www.sanook.com/bookshelf/book/23877883505979005/88474126334876326/ (chapter title "ตอนที่ 27 ปรุงยา") |
| 灵药 / 灵草 (spirit herb) | **สมุนไพรวิญญาณ** (0 corpus · 3 web) · สมุนไพรวิเศษ (0 · 1) · สมุนไพร (66, SNK generic) · สมุนไพรเทพ (0) · ยาวิเศษ (4, SNK) | **สมุนไพรวิญญาณ** | med-high | web (inkrealm, "ตอนที่ 7 สมุนไพรวิเศษชั้นสาม"): "เพราะสมุนไพรวิญญาณที่มีธาตุนั้นหาได้ยากเกินไป!" · web (goodnovel, "บทที่ 2 สมุนไพรวิญญาณ"): "วันนี้ท่านแม่เก็บสมุนไพรวิญญาณระดับต่ำได้ด้วย ราคาต้องแพงกว่าสมุนไพรปกติมากแน่เลย" |
| 符箓 (talisman) | **ยันต์** (47: ink 40, snk 7) · แผ่นยันต์ (7, INK) · อักขระยันต์ (INK) · ตาลิสมัน (0) · คาถากระดาษ (0) | **ยันต์ / แผ่นยันต์** | high | "แผ่นยันต์ลึกลับ" + chapter title "ตอนที่ 5 วิถีแห่งอักขระยันต์" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531669 · "ไม่เพียงแต่จะได้รับรางวัลเป็นโอสถ แผ่นยันต์ และสมบัติปราณของสำนักเท่านั้น" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531678 |
| 阵法 (formation) | **ค่ายกล** (22: ink 21, snk 1) · ข่ายกล (0) · แผนผัง (0) | **ค่ายกล** | high | chapter title "ตอนที่ 43 หลงวนในค่ายกลมายา" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531707 (21 further hits in INK text) |
| 秘境 (secret realm) | **ดินแดนลับ** (0 corpus · 3 web) · **แดนลับ** (0 · 2 web/titles) · ขอบเขต (86 corpus = "realm/stage" 境界, NOT 秘境) | **ดินแดนลับ** (text), แดนลับ (chapter titles) | med-high | web (inkrealm, "บทที่ 108 สำรวจดินแดนลับ | เซียนอมตะสองภพ"): "ต่างเคยคิดแผนให้ผู้บำเพ็ญขั้นรวบรวมลมปราณพกพาโอสถสร้างฐานเข้าไปทะลวงขั้นสร้างรากฐานในดินแดนลับ" · web (inkrealm, "ตอนที่ 40 ข่าวแดนลับ | ทะลุมิติสู่โลกเซียน!") · web (WebNovel): "ดินแดนลับเซียนฉิน ชั้นที่หนึ่ง" |
| 洞府 (cave dwelling) | **ถ้ำบำเพ็ญเพียร** (1, TN · 1 web) · ถ้ำที่พำนัก (0 · 2 web) · ถ้ำลับ (0 · 0 relevant — only real caves) · ถ้ำ (23, generic) | **ถ้ำบำเพ็ญเพียร** | med | "ทั้งสองคนก็มาถึงภายในถ้ำบำเพ็ญเพียรแห่งหนึ่ง" — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/1b878940-3fd3-4ce3-aa5f-84cd394663f4 · web (inkrealm, "บทที่ 160 เข้าพักถ้ำบำเพ็ญเพียรบนยอดเขากระบี่ทองคำ"): "เมื่อมองดูถ้ำบำเพ็ญเพียรที่เขาอาศัยอยู่มาหกถึงเจ็ดปี เขาก็มีความรู้สึกผูกพันอยู่บ้าง" |

Note: the Thai-Novel URL for the ถ้ำบำเพ็ญเพียร quote is
`https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/1b878940-3fd3-4ce3-aa5f-84cd394663f4` (ch 9).

### 2.4 Creatures and factions

| Chinese | Candidates (corpus · web) | Best-attested | Conf | Quote + URL |
|---|---|---|---|---|
| 妖兽 (monster beast) | **สัตว์อสูร** (27, INK) · **สัตว์ปีศาจ** (0 corpus · 5 web) · สัตว์ประหลาด (2, INK — figurative "freak") | **สัตว์อสูร** (INK) / **สัตว์ปีศาจ** (other translators) | med-high | "อาศัยการล่าสังหารสัตว์อสูรเสวียนเพื่อหาเลี้ยงครอบครัว" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531684 · web (inkrealm, "ตอนที่ 24 … สัตว์ปีศาจถือกำเนิด") · web (thai-novel, "เซียนผู้ถูกลืมเลือน ตอนที่ 251"): "ในเมื่อคลื่นสัตว์ปีศาจหายไป" |
| 灵兽 (spirit beast) | **สัตว์วิญญาณ** (network snippets 4–5) · สัตว์เทพ (0) | **สัตว์วิญญาณ** | med-high | web (fictionlog): "ทำให้เหล่าสัตว์วิญญาณธรรมดาให้เป็นกองทัพสัตว์เทวะบรรพกาล" · web (thai-novel title): "วิถีเซียนต้นกำเนิดปราณ สัตว์วิญญาณที่ข้าเลี้ยงช่างรู้คุณเหลือเกิน" · web (thai-novel, "เซียนผู้ถูกลืมเลือน ตอนที่ 251: สัตว์วิญญาณจำแลงกาย") |
| 妖族 / 魔族 | **เผ่าอสูร** (1, INK) · เผ่าปีศาจ / เผ่ามาร (0 corpus · 3 FB fan posts) · ฝ่ายมาร (1, TN) | **เผ่าอสูร** (novel text) / เผ่าปีศาจ–เผ่ามาร (fandom usage) | low-med | "อะไรกัน มนุษย์ พวกเจ้าคิดจะลงมือกับเผ่าอสูรของข้าหรือ?" — ราชาวานรวิญญาณ — https://inkrealm.co/novel/caftbvi1pkbn/c/15532499 · FB "ซีรีส์จีน": "มารกับปีศาจไม่เหมือนกัน วิชามารคือวิชาที่ทั้งเผ่าเซียนและเผ่าปีศาจไม่ยอมรับ" |
| 魔道 (demonic path) | **ฝ่ายมาร / ผู้บำเพ็ญฝ่ายมาร** (1, TN) · วิถีมาร (0) · ผู้ฝึกวิถีมาร (0) · สำนักมาร (0 — see note, false hit) | **ฝ่ายมาร** (weak) | low | "ผู้บำเพ็ญฝ่ายมารขอบเขตทะเลวิญญาณขั้นที่เก้าตอนปลายท่านหนึ่ง จู่ๆ ก็หมายตาชีพจรปราณภายในสำนักตงหลิน" — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/325d0f04-78a2-4cec-9726-78a563a8b553 |
| 正道 / 邪道 | ฝ่ายธรรมะ / ฝ่ายอธรรม — **NOT found in corpus** (0); only in the subtitle-glossary source reported by the orchestrator | not attested in novel text found | low | — |

Note on สำนักมาร: the single substring hit in SNK (`…อาจถูกคนอื่นในสำนักมารู้ความลับเข้า…`) parses as "ในสำนัก / มารู้ความลับเข้า" ("someone in the sect might get to know the secret") — **not** "demon sect". Do not count it.

### 2.5 Techniques, cultivation objects, realms

| Chinese | Candidates (corpus · web) | Best-attested | Conf | Quote + URL |
|---|---|---|---|---|
| 功法 (cultivation technique) | **เคล็ดวิชา** (49: snk 42, tn 6, ink 1) · คัมภีร์ (33: snk 31, tn 2) · วิชา (92, generic) · วิชาบำเพ็ญ (0) · ตำรา (1) | **เคล็ดวิชา** (also คัมภีร์ for named manuals/scripts) | high | "มอบรางวัลเคล็ดวิชาระดับเหลืองขั้นสูง 《คัมภีร์เพลิงผลาญฟ้า》!" — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/1b878940-3fd3-4ce3-aa5f-84cd394663f4 · web (thai-novel): "ข้าตั้งใจจะสอนเคล็ดวิชาลับของหุบเขาเพลิงผลาญ" |
| 法术 / 神通 (spell / divine power) | วิชา (92, generic "art/technique") · คาถา (6, SNK: คาถานิรนาม, คาถาฝึกจิต) · อิทธิฤทธิ์ (1, SNK) · ปาฏิหาริย์ (1, SNK) · อภิญญา (1, INK) · เวทมนตร์ (0) | **วิชา / คาถา** generic; 神通 no clear winner | low-med | "ข้ามีคาถาฝึกจิตที่อยากจะสอนให้แก่พวกเจ้าทั้งสอง" — https://www.sanook.com/bookshelf/book/23877883505979005/88474128616572910/ · "เจ้าถึงกับกล้าใช้วิชาต้องห้ามแห่งอภิญญา ไม่กลัวขอบเขตพลังตกต่ำจนไม่อาจเลื่อนขั้นได้ชั่วกัปชั่วกัลป์หรืออย่างไร?" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531693 |
| 机缘 / 气运 / 福缘 | **วาสนา** (10: tn 9, snk 1) · โอกาส (20, generic "chance") · โชควาสนา (0 corpus · 3 web) · วาสนาอันยิ่งใหญ่ (0 · 1) · ลิขิตฟ้า (8, TN name/title) · ดวงชะตา (0) · ชะตาฟ้าดิน (0) | **วาสนา** / **โชควาสนา** | med-high | "【วาสนา: โอรสแห่งสวรรค์】" — https://www.thai-novel.com/novels/ยอดเจ้าสำนักไร้เทียมทาน-ลงทุนปั้นศิษย์เทพ-ชิงลิขิตฟ้า-7a6044f0-ec6c-4657-abca-f1b508001cd3/1b878940-3fd3-4ce3-aa5f-84cd394663f4 · "นั่นจะกลายเป็นวาสนาอันสูงสุดของข้าหลัวเฟิง!" — .../eb0b83c7-a954-469c-a4d4-d03f3cea3181 · web: "ตอนที่ 31: วาสนาอันยิ่งใหญ่" (inkrealm) |
| 天道 (Heaven's Dao) | **เต๋าสวรรค์** (3, INK) · **เต๋าแห่งสวรรค์** (0 · 1 FB xian ni) · วิถีสวรรค์ (0 · 4 titles) · หนทางสวรรค์ (0) · ฟ้าดิน (8) | **เต๋าสวรรค์** (text) / เต๋าแห่งสวรรค์ (title-style) | med | "เต๋าสวรรค์ ย่อมมีการแบ่งแยกแข็งแกร่งอ่อนแอ ดังนั้น ทัณฑ์สวรรค์ ย่อมมีหนักเบาเช่นกัน" — https://inkrealm.co/novel/caftbvi1pkbn/c/15532473 · web (FB ฝืนลิขิตฟ้าข้าขอเป็นเซียน): "หากปราศจากเต๋าแห่งสวรรค์ กาลเวลาก็ไม่อาจดำเนินไปได้" |
| 双修 (dual cultivation) | **บำเพ็ญคู่** (0 corpus · 2–3 web: FB discussion + Bilibili titles) · คู่บำเพ็ญ (0 · 1 title) · ฝึกร่วม (0) | **บำเพ็ญคู่** | low-med | web (FB group คัมภีร์วิถีเซียน): "การบำเพ็ญคู่ของหานลี่มีกี่แบบและใครได้แบบที่สอง" · web (Bilibili TH): "หลี่เหมิง เปิดระบบฝึกคู่บำเพ็ญ" |
| 体修 / 剑修 (body / sword cultivator) | **เซียนกระบี่** (2, INK + 2 web titles — likely 剑仙 "sword immortal") · นักบำเพ็ญกระบี่ / ผู้บำเพ็ญกระบี่ / นักดาบ / ผู้ฝึกดาบ / ผู้บำเพ็ญกาย (all 0) | not established; **เซียนกระบี่** for sword immortal only | low | "ตอนที่ 804 อัญเชิญเซียนกระบี่!" — https://inkrealm.co/novel/caftbvi1pkbn/c/15532476 |
| 凡人 (mortal) | **ปุถุชน** (3, INK — also used for a realm name: ขอบเขตปุถุชน) · คนธรรมดา (3: ink 1, snk 2) · มนุษย์ธรรมดา (0) | **ปุถุชน** (folk/ordinary person) / คนธรรมดา | med | "จากขอบเขตปุถุชนขั้นเจ็ดทะยานขึ้นสู่ขอบเขตปุถุชนขั้นแปด" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531702 · "ดูก็รู้ว่าไม่ใช่กระบี่ที่คนธรรมดาทั่วไปเขาใช้กัน" — https://www.sanook.com/bookshelf/book/23877883505979005/88474128079701905/ |
| 心魔 (inner demon) | **จิตมาร** (4, SNK) · มารในใจ (0; only a romance book title) · ปีศาจในใจ (0) | **จิตมาร** | high | "สิ่งที่เกือบจะเอาชีวิตเขาไม่ใช่ 'ธาตุไฟเข้าแทรก' แต่เป็น 'จิตมาร' ของผู้ฝึกจิต" + "ตอนที่ 22 กำเนิดจิตมาร" — https://www.sanook.com/bookshelf/book/23877883505979005/88474135327460235/ and /88474134924812258/ |
| 走火入魔 (qi deviation) | **ธาตุไฟเข้าแทรก** (5, SNK) · ไฟเข้าแทรก (same) | **ธาตุไฟเข้าแทรก** | high | "สิ่งที่เกือบจะเอาชีวิตเขาไม่ใช่ 'ธาตุไฟเข้าแทรก' แต่เป็น 'จิตมาร' ของผู้ฝึกจิต" — https://www.sanook.com/bookshelf/book/23877883505979005/88474135327460235/ · Pantip thread "สงสัยเรื่องธาตุไฟเข้าแทรกครับ": "ธาตุไฟเข้าแทรก ภาษาจีนคือ 走火入魔" (pantip.com/topic/*, 10 มี.ค. 2566) |

### 2.6 Related cultivation vocabulary (bonus, all confirmed in corpus)

| Chinese | Thai attested | Count | Quote + URL |
|---|---|---|---|
| 丹田 | **ตันเถียน** | 21 (ink 16, snk 5) | "ตอนที่ 3 ตันเถียนวังวน" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531667 |
| 经脉 | **เส้นลมปราณ** | 4 (SNK) | "เส้นลมปราณทั้งแปดก็ได้ไหลผ่านจุดเลือดลมต่างๆ ในร่างกาย" — https://www.sanook.com/bookshelf/book/23877883505979005/88474120429295573/ |
| 真气 | **ลมปราณแท้** / ลมปราณ | 4 / 40 | "จับชีพจรเพื่อตรวจดูลมปราณแท้ภายในของเขา" — https://www.sanook.com/bookshelf/book/23877883505979005/88474137340731653/ |
| 灵根 | **รากวิญญาณ** | 2 (SNK) + web titles | "ยังต้องมี 'รากวิญญาณ' อยู่ในตัวด้วย" — https://www.sanook.com/bookshelf/book/23877883505979005/88474126469088909/ |
| 神识 | **จิตสัมผัส** | 0 corpus · 1 web | web (inkrealm): "หลินช่านใช้จิตสัมผัสตรวจสอบดูเห็นศิลาปราณอยู่เต็มถุง" |
| 夺舍 | **ยึดร่าง** | 1 (SNK) | "จากนั้นก็จะถูกเข้ายึดร่างจนตาย" — https://www.sanook.com/bookshelf/book/23877883505979005/88474135327460235/ |
| 境界 (realm) | **ขอบเขต** (+ ขั้น as tier) | 86 | "จากขอบเขตปุถุชนขั้นเจ็ดทะยานขึ้นสู่ขอบเขตปุถุชนขั้นแปด" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531702 |
| 妖兽 core / 妖丹 | **แก่นอสูร** | title + text | "ตอนที่ 19 แก่นอสูร" — https://inkrealm.co/novel/caftbvi1pkbn/c/15531683 |
| 前辈/elder term of address | **ผู้อาวุโส + name** (ผู้อาวุโสเชียน), **ผู้เฒ่า + name** (ผู้เฒ่าเชียน) | 42 / 10 | see 2.2 quotes |

---

## 3. Not found / uncertain

- **散修**: candidate strings `นักบำเพ็ญอิสระ`, `เซียนอิสระ`, `ผู้ฝึกอิสระ`, `นักพรตอิสระ` = 0 hits everywhere. Real usage is "ผู้ฝึกตนอิสระ" (titles/blurbs) or "ผู้ฝึกตนพเนจร" (in-text).
- **双修**: no novel-text hit; only fan-group discussion and video titles ("บำเพ็ญคู่", "ฝึกคู่บำเพ็ญ"). Treat as low confidence.
- **体修 / 剑修** as class names: no attested Thai form found (`ผู้บำเพ็ญกาย`, `นักบำเพ็ญกระบี่`, `นักดาบ`, `ผู้ฝึกดาบ` all 0). "เซียนกระบี่" exists but maps to 剑仙 (sword immortal), not 剑修.
- **神通**: no consensus; `อิทธิฤทธิ์` (1), `ปาฏิหาริย์` (1), `อภิญญา` (1, sparingly), `คาถา` (6). `เวทมนตร์` 0 in xianxia corpus (it is a Western-fantasy word).
- **正道 / 邪道**: `ฝ่ายธรรมะ / ฝ่ายอธรรม` come only from the subtitle glossary the orchestrator supplied; 0 hits in corpus and not searched successfully in novel text. `ฝ่ายมาร` (1, TN) is attested; `วิถีมาร`, `ผู้ฝึกวิถีมาร`, `สำนักมาร`, `เผ่ามาร`, `เผ่าปีศาจ` are only fandom-FB usage, not novel text found.
- **妖族**: no direct novel-text attestation except `เผ่าอสูร` (1, INK).
- **洞府**: `ถ้ำลับ` is not used (0 relevant; only real-world caves); `ถ้ำบำเพ็ญเพียร` attested (TN + inkrealm web), `ถ้ำที่พำนัก` attested only on WebNovel/Fandom. Fine as "ถ้ำบำเพ็ญเพียร" but the sample is small.
- **秘境**: corpus (INK/SNK/TN) contains **no** term for 秘境 (0 for ดินแดนลับ/แดนลับ); web attestations only (inkrealm, WebNovel). `ขอบเขต` is 境界, never 秘境.
- **天道**: `วิถีสวรรค์` appears only in titles (novel/comic titles), not in actual prose; prose uses `เต๋าสวรรค์` (INK) and fandom uses `เต๋าแห่งสวรรค์`.
- **心魔**: `มารในใจ` exists only as a (non-xianxia) book title; `ปีศาจในใจ` 0. Use `จิตมาร` (SNK).
- **灵石**: `ศิลาวิญญาณ`, `หินปราณ` 0 everywhere. `ศิลาเซียน` 1 non-novel FB post. Choose between `ศิลาปราณ` (5 web) and `หินวิญญาณ` (5 web + 1 corpus).
- **丹药**: `โอสถฝ่าขั้น` 0; `โอสถทะลวงขั้น` (3 web) and `ยาทะลวงขั้น` (1 web) exist. `ยาทะลวงขั้น` was not seen in corpus; `ทะลวงขั้น` 0 in corpus (the corpus uses `เลื่อนขั้น`, `ทะลวงขอบเขต`, `ทะลวงการป้องกัน`), so "ทะลวงขั้น" comes from web only.
- **功法**: `วิชาบำเพ็ญ` 0; `คัมภีร์` (33) is used for named manuals (คัมภีร์เพลิงผลาญฟ้า) rather than the generic category; `เคล็ดวิชา` is the generic word in SNK/TN.
- **法宝**: `อาวุธวิเศษ` is not an attested xianxia term (only a Wikipedia "list of magical weapons" page); `สมบัติวิเศษ` (5 web), `ศาสตราเวท` (1 novel text + 1 game post), `สมบัติปราณ` (1 INK), `ของวิเศษ` (2 INK + Dek-D tag).
- **灵草**: `สมุนไพรเทพ` 0; `สมุนไพรวิญญาณ` (3 web), `สมุนไพรวิเศษ` (1 web).

## 4. Intra- and inter-translator disagreements (important for glossary)

1. **灵石**: INK uses **หินพลังงาน** (6) as its main word and **หินวิญญาณ** (1) once; other INKREALM novels use **ศิลาปราณ**; ThaiNovel/MEB/ReadAWrite titles use **หินวิญญาณ**.
2. **丹药**: INK uses **โอสถ** (9); SNK (mortal-arc sect novel) uses **ยาเม็ด / ยาวิเศษ / ปรุงยา** (2 / 4 / 23). Both are real Thai usage; โอสถ is the higher-register xianxia word.
3. **法宝**: INK uses **สมบัติปราณ** (1) and **ของวิเศษ** (2); other sites use **สมบัติวิเศษ**; one INKREALM novel uses **ศาสตราเวท** (and "อาวุธเวท").
4. **长老**: INK switches between **ผู้อาวุโสเชียน** and **ผู้เฒ่าเชียน** for the same character (ch 7 vs ch 8+).
5. **宗门 → sect name**: always "สำนัก + name" (สำนักกระบี่, สำนักตงหลิน, สำนักชิงเต๋า, สำนักสัตตทมิฬ, สำนักจันทรากระจ่าง, สำนักจิ่วหยวน).
6. **掌门**: **เจ้าสำนัก** everywhere; **ประมุขสำนัก** appears once in TN (same novel that uses เจ้าสำนัก 46 times).
7. **内/外门弟子**: **ศิษย์สายใน / ศิษย์สายนอก** (NOT ศิษย์ใน/ศิษย์นอก, which are 0 as compounds; "ศิษย์ในสำนัก" = "disciples in the sect").
8. **心魔**: **จิตมาร** (SNK), not มารในใจ/ปีศาจในใจ. **走火入魔** = **ธาตุไฟเข้าแทรก** (SNK, Pantip, FB).

## 5. Search appendix (queries run)

Google (th locale, browser):
`"สมบัติวิเศษ" เซียน นิยาย` · `"ศิลาปราณ" เซียน` · `"หินวิญญาณ" เซียน นิยาย` · `"โอสถทะลวงขั้น" OR "ยาทะลวงขั้น" OR "โอสถฝ่าขั้น"` · `"สัตว์วิญญาณ" เซียน นิยาย` · `"สัตว์ปีศาจ" เซียน นิยาย` · `"เผ่าปีศาจ" OR "เผ่ามาร" OR "เผ่าอสูร"` · `"ดินแดนลับ" เซียน` · `"แดนลับ" เซียน` · `"ถ้ำบำเพ็ญ" OR "ถ้ำที่พำนัก" OR "ถ้ำลับ"` · `"วิถีสวรรค์" OR "เต๋าแห่งสวรรค์" OR "หนทางสวรรค์"` · `"คู่บำเพ็ญ" OR "บำเพ็ญคู่" OR "ฝึกร่วม"` · `"นักบำเพ็ญกระบี่" OR "เซียนกระบี่" OR "ผู้ฝึกดาบ" OR "นักดาบ"` · `"นักบำเพ็ญอิสระ" OR "เซียนอิสระ" OR "ผู้ฝึกตนอิสระ"` · `"สมุนไพรวิญญาณ" OR "สมุนไพรเทพ" OR "สมุนไพรวิเศษ"` · `"อาวุธวิเศษ" OR "ศาสตราเวท"` · `"ถ้ำบำเพ็ญเพียร" OR "ถ้ำที่พำนัก"` · `"ธาตุไฟเข้าแทรก" OR "มารในใจ" OR "จิตมาร"` · `"วาสนาอันยิ่งใหญ่" OR "วาสนาฟ้า" OR "โชควาสนา" เซียน`

Direct fetches: INKREALM novel TOC + 126 chapter pages; Sanook Bookshelf 30 chapter pages (ch 1–30; ch 31+ returned no chapter body — likely locked); ThaiNovel 4 chapter pages (ch 1, 5, 9, 13; later chapters returned "โหลดตอนนี้ไม่สำเร็จ"); Pantip topic 40006485; ReadAWrite HTML (chapter list parsed, chapter body is font-obfuscated `.raw` — not usable); Bing/DDG HTML endpoints were bot-blocked after the first query; Playwright Google search used for the rest.

## 6. Limitations (honest)

- Evidence is **3 novels in depth + Google-snippet breadth**; not a statistical survey. Counts reflect these three translators.
- ReadAWrite (a major Thai-translated xianxia site) contributes only snippets because its chapter text is obfuscated client-side.
- Thai-Novel sample is 4 chapters only (chapters after ~17 failed to load).
- For Google-snippet-derived evidence the exact chapter URL was usually not recoverable (opaque redirect links); I recorded the site, title and exact snippet text instead. Do not treat those as verified full-page quotes beyond the snippet.
- Bing and DuckDuckGo were bot-blocked from this machine, so the web layer is Google-only.
