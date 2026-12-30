# R3 — Thai conventions for names, sects, techniques, address & units in xianxia / wuxia

Researched 2026-12-30. Research only; no tracked repo file was touched.
Report is based on real Thai pages read during this session plus the shared corpus built by R1
(`.git/zresearch/work/corpus/`, 171 chapters, 1,036,062 chars — 4 ThaiNovel xianxia novels + 12
Sanook chapters). My own Sanook download (ch 1–30 of the licensed **คัมภีร์วิถีเซียน**) is in
`.git/zresearch/tmp/chapters/` (30 chapters, 463,949 chars) with helper scripts in
`.git/zresearch/tools/`.

Evidence classes used below:

- **[S]** = direct read of the licensed Sanook edition of **คัมภีร์วิถีเซียน** (凡人修仙传), ch 1–30
  free preview (ch 31+ is VIP-locked). Exact chapter URLs are given.
- **[TN]** = direct read of a ThaiNovel chapter (server-rendered; real URL).
- **[C]** = count from the shared corpus (substring counts; approximate, see caveats in §6/§7).
- **[G]** = observed on a Google results page (title/snippet only). Google wraps result links in
  encrypted `/goto?url=…` redirects, so for these the URL given is the Google query URL, not the
  publisher deep link. Quotes are exact snippet text.
- **[W]** = Wikipedia / Royal Institute guideline page.

---

## 1. What was read directly (method)

| Source | What | How much | URL |
|---|---|---|---|
| Sanook Bookshelf | **คัมภีร์วิถีเซียน** (凡人修仙传), official licensed Thai by Ink Stone / translator พันธมิตรเจ้ายุทธจักร | ch 1–30 free; read ch 1–30 (full text) | book: https://www.sanook.com/bookshelf/book/23877883505979005/ |
| ThaiNovel | **อำพรางสวรรค์** (遮天, Shrouding the Heavens) | ch 89 full text + Google snippets | https://thai-novel.com/novels/อำพรางสวรรค์-c5a57b97-4543-4023-9ae1-04ddeed4238a/adcbefa7-a82c-4bec-9dbc-7cf506a253ef |
| Fictionlog | **คัมภีร์วิถีเซียน** story page (same translation) | story blurb/metadata | https://fictionlog.co/b/5d56768965c62ff1e14c297e |
| Tunwalai (ธัญวลัย) | **คัมภีร์วิถีเซียน** story page | blurb/metadata (chapter text is PUA-obfuscated, not quotable) | https://home.tunwalai.com/story/208481 |
| Shared R1 corpus (`.git/zresearch/work/corpus`) | ThaiNovel: **บันทึกพิสดารแห่งขุนเขาและสายน้ำ** (novel05), **รากวิญญาณเสื่อมถูกเหยียด แต่ 1 ชั่วยามข้าฝึกคาถาสำเร็จ** (novel31), **ผ่านร้อยชาติ สู่หนทางเซียน** (novel41), **คนธรรมดาฝึกเซียน ชิงชะตากับฟ้า** (novel45) + Sanook ch 20–30 | 171 chapters, ~1.04 M chars | thai-novel.com `/novels/…` (novel slugs in R1 report) |
| Google via Playwright browser | title/snippet evidence for the requested protagonists/titles | ~20 queries | query URLs given inline |

Caveats about the shared corpus (inherited from R1, confirmed by reading text): the four ThaiNovel
novels are Thai xianxia that may be translations or Thai originals — they read as Chinese-style
xianxia (Chinese names, sects, pills, units), so they show **how Thai xianxia prose/names are
written**, but they are not all *licensed translations of known Chinese novels*. The licensed
Sanook text is the strongest evidence for translation conventions; Google snippets are the
strongest evidence for how well-known Chinese protagonists are spelled across many platforms.

Google/Bing/DDG notes: Bing and DuckDuckGo returned poisoned/junk SERPs for Thai multi-word queries
via `curl`; Brave worked twice then rate-limited; Google in a real browser (Playwright) worked
reliably. readAWrite's chapter text is PUA-obfuscated like Tunwalai.

---

## 2. Attested character-name spellings (Q1)

### 2.1 Main protagonists requested

| Chinese (pinyin) | Attested Thai | Evidence | Quote / source |
|---|---|---|---|
| 韩立 (Hán Lì), 凡人修仙传 | **หานลี่** | [S] ch 1 + [G] Fictionlog/Tunwalai/Sanook; also tag `#หานลี่` | “ซึ่งเจ้าบื้อคนนี้มีนามว่า **หานลี่** ชื่ออันไพเราะนี้แลกมากับการที่พ่อของเขาต้องเอาขนมวอโถว…” — ch 1, https://www.sanook.com/bookshelf/book/23877883505979005/88474120160860063/ ; Fictionlog: “เจ้าบื้อที่สอง **หานลี่** เด็กหนุ่มธรรมดาสามัญ…” |
| 张铁 (Zhāng Tiě), 凡人修仙传 | **จางเถี่ย** | [S] ch 5, 6 | “หานลี่หันไปมอง**จางเถี่ย**ที่ยืนขึ้นพร้อมกัน” — ch 5, https://www.sanook.com/bookshelf/book/23877883505979005/88474127140182808/ |
| 墨大夫 (Mò Dàfū), 凡人修仙传 | **ท่านหมอม่อ** (title + translit; 大夫→หมอ) | [S] ch 5, 7, 8… | “**ท่านหมอม่อ**ชี้ไปที่เด็กสองคนนั่นคือหานลี่และจางเถี่ย” — ch 5, .../88474127140182808/ |
| 厉飞雨 (Lì Fēiyǔ), 凡人修仙传 | **ลี่เฟยอวี่** | [S] ch 21 | “ข้า**ลี่เฟยอวี่**เป็นหนี้บุญคุณท่าน ตราบใดที่ข้ายังไม่ตาย…” — ch 21, https://www.sanook.com/bookshelf/book/23877883505979005/88474125261134407/ |
| 萧炎 (Xiāo Yán), 斗破苍穹 | **เซียวเหยียน** (normal; **not** เสียวเอี้ยน/เซียวเอี๋ยน) | [G] OpenReader, InkRealm, ReadRealm, KaweBook, ThaiNovel, Pantip, Facebook | “**เซียวเหยียน**เคยเป็นอัจฉริยะ จนพลังของเขาหายไปอย่างลึกลับ ถูกคนในตระกูลดูถูกและถูกคู่หมั้นถอนหมั้น แล้ววันหนึ่งเขาพบวิญญาณนักปรุงโอสถโบราณซ่อนอยู่ในแห้ง” (OpenReader, via Google query `"เซียวเหยียน" OR "เสียวเอี้ยน" OR "เซียวเอี๋ยน" นิยาย`); Facebook Siam Inter Book: “เรื่องราวเริ่มต้นที่ “**เซียวเหยียน**” เด็กหนุ่มจากตระกูลเซียว” |
| 叶凡 (Yè Fán), 遮天 | **เย่ฟาน** | [TN] ch 89 + [G] ThaiNovel | “**เย่ฟ่าน**รู้ดีว่าตนได้ก่อมหันตภัยครั้งใหญ่เสียแล้ว” (ThaiNovel อำพรางสวรรค์ ch 157 snippet); ch 89: “**เย่ฟ่าน**หันหลังตั้งใจจะจากไป” ([TN] URL §1) |
| 林动 (Lín Dòng), 武动乾坤 | **หลินต้ง** (also **หลินตง**) | [G] ReadRealm, Pantip, YouTube | “**หลินต้ง** เทพจักรพรรดิสงครามผู้ยิ่งใหญ่…” (ReadRealm); “**หลินต้ง**ออกเดินทางเพื่อไปตามหาอิ้งฮวนฮวน” (Pantip); YouTube titles use “**หลินตง**” — Google query `"หลินต้ง" OR "หลินตง" นิยาย` |
| 牧尘 (Mù Chén), 大主宰 | **มู่เฉิน** | [G] Monomax, The Great Ruler Fandom (TH) | “**มู่เฉิน** (หวังหยวน TFBOYS) เป็นบุตรของประมุขตระกูลมู่ผู้ยิ่งใหญ่ แต่กลับไร้ซึ่งพลังวรยุทธ์…” (Monomax); “**มู่เฉิน**มีใบหน้า…และหล่อเหลา” (thegreatruler.fandom.com, Thai) — Google query `"มู่เฉิน" OR "มูเชิน" OR "มูเซิน" OR "สือฮ้าว"` |
| 石昊 (Shí Hào), 完美世界 | **สือฮ่าว** (variant **สือฮ้าว** also seen) | [G] OpenReader, MyNovel, Facebook Perfect World | “**สือฮ่าว**เกิดมาพร้อมกระดูกสูงสุด พรสวรรค์หายากที่ถูกควักออกจากร่างตั้งแต่ยังเด็ก” (OpenReader); “บทที่ 17 นี่คือ**สือฮ่าว** และเขาก็เป็นศิษย์ของข้าเช่นกัน!” (MyNovel); variant “**สือฮ้าว**” in FB snippet “เย่ฟานโหดกว่าสือฮ้าวอีกนะ” — Google query `"สือฮ่าว" OR "สือฮ้าว" นิยาย เซียน` |
| 王林 (Wáng Lín), 仙逆 | **หวังหลิน** | [G] REEEED, Dek-D writer page, Pantip, ReadAWrite | “**หวังหลิน** ชายหนุ่มผู้ค้นพบว่าหนทางการฝึกเซียนช่างน่าเย้ายวนยิ่ง… จึงมุ่งมั่นทำการทดสอบเข้าสำนักเหิงยั่ว ทว่าเขากลับสอบตก!” (REEEED, title ฝืนลิขิตฟ้า ข้าขอเป็นเซียน) — Google query `"หวังหลิน" … นิยาย เซียน` |
| 陈平安 (Chén Píng'ān), 剑来 | **เฉินผิงอัน** | [G] YouTube “จักรวาลนิยาย” chapter titles, Facebook | “กระบี่จงมา ตอนที่ 210-212” — “วาสนาของเฮ้อเสี่ยวเหลียงกับเฉิน…” (YouTube title); “**เฉินผิงอัน**ปะทะเผยหมิ่น!” (YouTube title); FB: “**เฉินผิงอัน** หวานกับ นิ่งเหยา” — Google query `"เฉินผิงอัน" OR "จางเสียวฝาน" OR "ถังซาน" OR "หนิงอี้" นิยาย` |
| 张小凡 (Zhāng Xiǎofán), 诛仙 | **จางเสี่ยวฝาน** (variant **จางเสียวฝาน**) | [G] Facebook, ReadAWrite, TikTok, BlogGang | “**จางเสี่ยวฝาน** / กุ่ยลี่ #จูเซียนกระบี่เทพสังหาร” (Facebook); TikTok hashtag “**จางเสียวฝาน**”; BlogGang: “**จางเสียวฝาน** / กุ่ยลี่” — same Google query |
| 唐三 (Táng Sān), 斗罗大陆 | **ถังซาน** | [G] mebmarket, KaweBook, ReadAWrite, Dek-D | “ตำนานจอมยุทธ์ภูต**ถังซาน** : ภาคการกลับมาของถังซาน” (mebmarket); “**ถังซาน**ศิษย์ฝ่ายนอกของนิกายถัง…” (ReadAWrite) — same Google query |
| 宁毅 (Níng Yì), 赘婿 | **หนิงอี้** | [G] Google AI overview + WebNovel title | Google AI summary: “นิยายที่มีตัวละครเอกชื่อ **หนิงอี้** (宁毅) … “**จุ้ยซวี่**” (赘婿) หรือในชื่อไทยฉบับซีรีส์คือ “สามีข้าคือฮีโร่”” (AI summary — secondary, not a novel quote) |

### 2.2 Supporting names observed (from the licensed Sanook text)

These are exact Thai spellings; I have **not** verified the Chinese characters for the minor
七玄门 characters, so only map them if a source text confirms.

| Thai (as printed) | Role/context in the Thai text | Evidence |
|---|---|---|
| หานเทา | “พี่รอง นามหานเทา” (Han Li's second brother) | [S] ch 1 |
| หานลี่ | protagonist | [S] ch 1 |
| จางเถี่ย | fellow disciple/apprentice to 墨大夫 | [S] ch 5 |
| ท่านหมอม่อ / หมอม่อ | Doctor Mo | [S] ch 5 |
| ลี่เฟยอวี่ (ศิษย์พี่ลี่) | senior brother Li (厉飞雨) | [S] ch 21 |
| จ้าวจื่อหลิง | disciple who fights ศิษย์พี่ลี่ | [S] ch 19 |
| จินตงเป่า | “เจ้าผู้รอบรู้” (know-it-all), asks Han Li's name | [S] ch 19 |
| อู่เหยียน | first to reach the cliff; sent to หอสัตตสมบูรณ์ | [S] ch 5 |
| จางจ่างกุ้ย | 掌柜 Zhang (shopkeeper Zhang) | [S] ch 5, 17 |
| หัวหน้าเยว่ | “Head Yue” (head of the trial) | [S] ch 3, 5 |
| ผู้คุมกฎหวัง | “Law-enforcer Wang” | [S] ch 2, 3 |
| รองเจ้าสำนักหม่า | “Vice Sect Master Ma” | [S] ch 5 |
| ปรมาจารย์ชีเจวี๋ย | founder (two hundred years ago) | [S] ch 2 |
| หวังลู่ | “ปรมาจารย์สัตตสมบูรณ์หวังลู่”, predecessor of the sect master | [S] ch 6 |
| ผู้อาวุโสจาง | village elder Zhang (who named Han Li) | [S] ch 1 |

### 2.3 Supporting names from other Thai titles (Google snippets)

| Chinese (pinyin) | Thai | Context | Evidence |
|---|---|---|---|
| 萧薰儿 | ชวินเอ๋อร์ (also กู่ชวิ๋นเอ๋อร์ in a Facebook snippet) | 斗破苍穹 heroine | [G] Pantip: “ไฉ่หลินกับชวินเอ๋อร์”; FB: “กู่ชวิ๋นเอ๋อร์” |
| 小医仙 | เสี่ยวอีเซียน | 斗破苍穹 | [G] ReadRealm/InkRealm snippets |
| 彩鳞 | ไฉ่หลิน | 斗破苍穹 | [G] Pantip snippet |
| 庞博 | ผังป๋อ | 遮天 | [G] ThaiNovel ch 36 snippet: “หลิวหยุนจื้อ…ผังป๋อ” |
| 刘云志 | หลิวหยุนจื้อ | 遮天 | [G] ThaiNovel ch 36 snippet |
| 李小曼 | หลี่เสี่ยวม่าน | 遮天 | [TN] ch 89 |
| 碧瑶 / 陆雪琪 | ปี้เหยา / ลู่เสวี่ยฉี | 诛仙 | [G] TikTok/Facebook snippets |
| 小舞 | เสี่ยวอู่ | 斗罗大陆 | [G] Facebook/KaweBook snippets |
| 陈怀生 (?) | เฉินหวยเซิง | novel05 protagonist (Thai xianxia) | [C] novel05 |
| 林讯/林寻 (?) | หลินสวิน | novel31 protagonist | [C] novel31 |
| 赵生 (?) | จ้าวเซิง | novel41 protagonist | [C] novel41 |
| 李争/李征 (?) | หลี่เจิง | novel45 protagonist | [C] novel45 |

---

## 3. Transliteration system: how Thai translations actually write Chinese names

### 3.1 There is an official Thai system, and the novels loosely follow it

Thailand's Royal Society published **หลักเกณฑ์การทับศัพท์ภาษาจีนและภาษาฮินดี** (2548/2550), based on
Pinyin; the full consonant/vowel tables and tone rules are reproduced at
[W] https://th.wikipedia.org/wiki/วิกิพีเดีย:คู่มือการเขียน/การทับศัพท์ภาษาจีน and the PDF via
orst.go.th. Key rules from the guideline (quoted/summarised from [W]):

- Initials: **b→ป, p→ผ/พ, m→ม, f→ฝ/ฟ, d→ต, t→ถ/ท, n→น, l→ล, g→ก, k→ข/ค, h→ห/ฮ, j→จ, q→ฉ/ช,
  x→ซ/ส, zh→จ, ch→ฉ/ช, sh→ฉ/ช, r→ร, z→จ, c→ฉ/ช, s→ซ/ส, y→ย, w→ว** (e.g. 江 jiāng = เจียง,
  钱 qián = เฉียน, 三 sān = ซัน/ซาน, 唐 Táng = ถัง/ถาง, 葉 yè = เย่, 银 yín = หยิน, 五 wǔ = อู่,
  人 rén = เหริน).
- Tones: 1st tone = no mark (สามัญ), 2nd = ไม้จัตวา (´), 3rd = ไม้เอก (่), 4th = ไม้โท (้);
  neutral = no mark. So strictly 韩立 Hán Lì → หาน + ลี้; 萧炎 Xiāo Yán → เซียว + เหยียน(2nd tone
  = ไม้จัตวา); 叶凡 Yè Fán → เย่(4th=ไม้โท) + ฟาน; 王林 Wáng Lín → หวัง + หลิน; 陈平安 Chén
  Píng'ān → เฉิน + ผิง + อาน.

### 3.2 Observed conventions in real novels (they follow the guideline in consonants/vowels, loosely in tone marks)

Attested mappings from the table in §2 and the corpus:

| Pinyin | Thai | Attested examples |
|---|---|---|
| h- | ห | 韩立→หานลี่, 王林→หวังหลิน, 何/胡?→ห…, 黄→ห… |
| w- | ว / ห | 王→หวัง, 吴/武→อู่, 魏?→เว่ย, 温?→เหวิน |
| x- | ซ / ส / ซ + เ-ียว | 萧/肖→เซียว, 小→เสี่ยว, 玄→เสวียน/เซวียน, 徐/许→สวี่/ซู |
| q- | ช / ฉ | 青→ชิง, 七→ชี? (ชีเจวี๋ย), 钱→เฉียน, 齐→ฉี/ชี |
| j- | จ | 江→เจียง, 金→จิน, 姜?→เจียง, 荆→จิ้ง, 荆州→จิ้งโจว |
| zh- | จ | 张→จาง, 赵→จ้าว, 周→โจว, 郑→เจิ้ง, 朱→จู |
| ch- | ช / ฉ | 陈→เฉิน, 程?→เฉิง, 楚?→ฉู่ |
| sh- | ส (mostly) | 石→สือ, 神→เสิน, 沈?→เสิ่น, 蜀→ชูซาน (exception, ช) |
| r- | ร / ห + ร | 人?→เหริน, 荣?→หรง; in practice rare |
| z- | จ / ซ | 子→จื่อ, 紫→จื่อ, 曾?→เจิง |
| c- | ช / ซ | 曹?→ชา?; 崔?→ชุย? (not firmly attested here) |
| -an | -าน / -ัน | 韩→หาน, 三→ซาน, 凡→ฟาน, 南→หนาน |
| -ang | -าง | 张→จาง, 王→หวัง, 唐→ถัง, 黄→หวาง |
| -ian | -เหยียน / -เอียน | 炎→เหยียน, 天→เทียน?; 仙→เซียน |
| -in/-ing | -ิน / -ิง | 林→หลิน, 金→จิน, 青→ชิง, 明→หมิง |
| -iao | -เซียว | 萧→เซียว |
| -iu | -หลิว | 刘→หลิว |
| -ao | -าว | 赵→จ้าว, 浩→ฮ่าว? (石昊→สือฮ่าว) |
| -uan/-ue | -เซวียน / -เสวี่ย | 玄→เสวียน, 雪→เสวี่ย |
| -un | -วิน / -วุ่น | 云→หยุน (刘云志→หลิวหยุนจื้อ), 君→จวิน |
| -i (after zh/ch/sh/r) | -ือ | 石→สือ, 吃→ชือ (guideline) |

Important practical facts:

- **Names are written as one Thai word, no hyphen/space**: หานลี่, จางเถี่ย, เย่ฟาน, มู่เฉิน,
  หลินต้ง, หวังหลิน, เฉินผิงอัน, จางเสี่ยวฝาน, ถังซาน, หนิงอี้, เซียวเหยียน.
- **Tone marks are used loosely, not strictly per the guideline.** 韩立 Lì (4th tone) is printed
  **หานลี่** (ไม้เอก = 3rd tone), not หานลี้; 叶凡 Yè is printed **เย่** as the guideline says;
  萧炎 Xiāo Yán is **เซียวเหยียน** (no tone mark on เหยียน, whereas 2nd tone would take ไม้จัตวา).
  Treat the guideline as the fallback rule, and follow attested spellings for established names.
- **Two eras of Thai wuxia naming:**
  - *Modern xianxia / web transcripts (2010s–now)*: **Mandarin/Pinyin-based** as above
    (หานลี่, เซียวเหยียน, เย่ฟาน, หวังหลิน).
  - *Classic wuxia print/TV era (กิมย้ง/โกวเล้ง etc.)*: **Cantonese-based readings**:
    令狐冲→เล่งฮู้ชง, 岳不群→งักเซียว, 余沧海→หยูชางไห่, 林平之→หลินผิงจือ, 左冷禅→ฉั่วจื้อ,
    九阴真经→คัมภีร์เก้าเอี๋ยง, 如来神掌→ฝ่ามือยูไล, 华山派→สำนักหัวซาน, 青城派→สำนักชิงเฉิง,
    碧血剑/辟邪剑谱→คัมภีร์กระบี่ปราบมาร. A xianxia game should use the **modern Mandarin** system;
    only use Cantonese forms for things that are set terms in Thai pop culture (e.g. ฝ่ามือยูไล).
- **Address by surname**: Thai puts the title *before* the surname/given name:
  **ศิษย์พี่หาน** (韩师兄), **ศิษย์พี่ลี่** (厉师兄), **ศิษย์น้องหวัง** (王师弟), **ศิษย์น้องหาน**.
  In narration, a character may be referred to by given name only (ลี่เฟยอวี่ full name, then
  ศิษย์พี่ลี่, then ลี่เฟยอวี่). A respectful title can also come before the full Thai name
  (ท่านหมอม่อ = 墨大夫).
- **Type/title words are translated, the name Proper is transliterated**:
  ท่านหมอม่อ (大夫 = หมอ + ม่อ), ผู้อาวุโสจาง, หัวหน้าเยว่, ผู้คุมกฎหวัง, รองเจ้าสำนักหม่า.

---

## 4. Sects, places, organisations (Q2)

### 4.1 Table of attested names

| Chinese (pinyin) | Attested Thai | Kind | Evidence / quote |
|---|---|---|---|
| 七玄门 (Qīxuán Mén) | **สำนักสัตตทมิฬ** — also called **สัตตสมบูรณ์** | Sect; *semantic* translation (สัตต = seven, ทมิฬ = dark/black) + สำนัก | [S] ch 1: “‘**สำนักสัตตทมิฬ**’ คือสำนักใหญ่ที่สุดในรอบๆ บริเวณร้อยกว่าลี้”; ch 2: “**สำนัก ‘สัตตทมิฬ’ หรือ ‘สัตตสมบูรณ์’** ถูกก่อตั้งโดย ‘ปรมาจารย์ชีเจวี๋ย’” |
| 野狼帮 (Yěláng Bāng) | **พรรคหมาป่า** (wild-wolf gang) | Gang; *semantic* (หมาป่า = wolf) + พรรค | [S] ch 2: “ส่วนพรรคที่สามารถคานกำลังต่อต้านกับสำนักสัตตทมิฬได้คือ ‘**พรรคหมาป่า**’” |
| 紫阳洞/紫阳宗 (Zǐyáng) | **สำนักจื่อหยาง** | Sect; *transliterated* name + สำนัก | [TN] ch 89: ““**สำนักจื่อหยาง**…” ถึงตอนนี้เขาจึงเข้าใจในที่สุดว่าการได้พบกับหลี่เสี่ยวม่านและคนอื่นๆ ไม่ใช่เรื่องบังเอิญ” |
| 恒岳派 (Héngyuè Pài) | **สำนักเหิงยั่ว** | Sect; *transliterated* + สำนัก (派→สำนัก) | [G] REEEED: “มุ่งมั่นทำการทดสอบเข้าสำนักเหิงยั่ว ทว่าเขากลับสอบตก!” |
| 青冥剑宗 (Qīngmíng Jiànzōng) | **สำนักกระบี่ชิงหมิง** | Sect; “สำนักกระบี่…” = sword sect | [G] BookFet/Netflix: “ชื่อนี้ไม่มีใครที่เป็นศิษย์ใน**สำนักกระบี่ชิงหมิง**จะไม่รู้จัก” |
| 青云 (Qīngyún) | **สำนักชิงอวิน** (variant ชิงหยุน/ชิงเสวียน in related searches) | Sect; *translit* 青云 | [G] short-drama title “สองพี่น้องแห่ง**สำนักชิงอวิน**”; TikTok related “สำนักชิงหยุน, สำนักชิงเสวียน” |
| 蜀山 (Shǔshān) | **สำนักชูซาน** | Sect/mountain; translit + สำนัก | [G] mebmarket: “จุติเซียนกระบี่สะท้านปฐพีแห่ง**สำนักชูซาน**!”; KaweBook: “ใน**สำนักชูซาน**…” |
| 昆仑 (Kūnlún) | **คุนหลุน** | Mountain/place | [G] InkRealm: “ยอดเขาที่เก้าแห่ง**คุนหลุน**” |
| 华山派 (Huàshān Pài) | **สำนักหัวซาน** | Sect (classic wuxia, Cantonese) | [G] MCOT/Facebook: “ศิษย์เอกแห่ง**สำนักหัวซาน**” |
| 青城派 (Qīngchéng Pài) | **สำนักชิงเฉิง** | Sect (classic) | [G] MCOT/Facebook: “ศิษย์**สำนักชิงเฉิง**” |
| 唐门 (Tángmén) | **นิกายถัง** | Sect/clan; นิกาย + translit | [G] ReadAWrite: “ถังซานศิษย์ฝ่ายนอกของ**นิกายถัง**” |
| 玄乌? (Xuánwū) | **นิกายเสวียนอู่** | Sect; นิกาย + translit | [G] LINE TODAY: “ศิษย์เอกฝ่ายใน…ของ**นิกายเสวียนอู่**” |
| 林家 / 赵家 / 穆家 | **ตระกูลหลิน / ตระกูลจ้าว / ตระกูลมู่** | Family/clan; ตระกูล + surname | [TN] ch 89: “ตระกูลจีนั้นยิ่งใหญ่เพียงใด”; [C] many “ตระกูลจ้าว” |
| 九莲? (Jiǔlián) | **สำนักเก้าบัว** | Sect; semantic เก้าบัว = nine lotuses | [C] novel05 top: “โอสถของ**สำนักเก้าบัว**” |
| 重华? (Chónghuá) | **สำนักฉงหัว** | Sect; translit | [C] novel05: “**สำนักฉงหัว**” (11×) |
| — | **สำนักเหินเมฆา**, **สำนักไท่ซวี**, **สำนักทองม่วง**, **สำนักศิลาขาว**, **สำนักดาบโลหิต**, **สำนักอัคคีเร้นลับ**, **สำนักร้อยหลอม** | Sect names in Thai xianxia corpus (semantic and translit mixed) | [C] novel05/novel41 |
| 七玄门 internal divisions | **หอวิหคเหิน, หอรวมสมบัติ, หอพิภพ, หอดาบนอก** (outer); **หอร้อยวิชา, หอสัตตสมบูรณ์, หอบูชา, หอกระบี่โลหิต** (inner) | “หอ…” = hall/branch (堂/阁/院?); semantic names | [S] ch 6: “สายนอกมีสี่ฝ่ายคือหอวิหคเหิน หอรวมสมบัติ หอพิภพ และหอดาบนอก ส่วนสายในก็มีสี่ฝ่ายคือหอร้อยวิชา หอสัตตสมบูรณ์ หอบูชา และหอกระบี่โลหิต” |
| 青牛镇 / 彩霞山 / 神手谷 / 落日峰 / 胭脂峰 / 荆州 / 越国 / 苏州 / 白石山 | **ตำบลโคเขียว / เขาประกายรุ้ง / หุบเขาหัตถ์เทวา / ยอดเขาอาทิตย์อัสดง / ยอดเขาวารีสีชาด / จิ้งโจว / แคว้นเยว่ / ซู่โจว / เขาไป๋หม่าง** | Places; mostly semantic, some translit | [S] ch 2, 3, 9, 10; see quotes below |
| 六圣地? | **หกดินแดนศักดิ์สิทธิ์แห่งแคว้นเหยียน** | Region/place | [TN] ch 89: “ในฐานะหนึ่งในหกดินแดนศักดิ์สิทธิ์แห่งแคว้นเหยียน” |

Exact place quotes [S]:

- ch 2 (https://www.sanook.com/bookshelf/book/23877883505979005/88474128079701905/):
  “ความจริงแล้วกลับเป็นแค่ตำบลใหญ่นาม ‘**ตำบลโคเขียว**’”; “นั่นคือ **เขาประกายเซียน**”;
  “เมื่อมาถึง **เขาประกายรุ้ง** ก็ได้เข้าควบคุมเขตเล็กเขตน้อยสิบกว่าแห่งรวมไปถึง ‘ตำบลโคเขียว’”;
  “**เขาประกายรุ้ง**คือภูเขาใหญ่แห่งที่สองในเขตรัฐจิ้งโจรรองจาก**เขาไป๋หม่าง**”.
- ch 3 (https://www.sanook.com/bookshelf/book/23877883505979005/88474129287666831/):
  “จนหัวค่ำของวันที่ห้าก็ได้มาถึง**เขาประกายรุ้ง**ที่ตั้ง**สำนักสัตตทมิฬ**”.
- ch 9/10: “**หุบเขาหัตถ์เทวา**”, “**ยอดเขาวารีสีชาด**” (https://www.sanook.com/bookshelf/book/23877883505979005/88474121368814654/).
- “**ยอดเขาหลักของเขาประกายรุ้งคือ ‘ยอดเขาอาทิตย์อัสดง’**” (from ch 2/3 region).
- ch 2: “ยังเคยบุกเข้าไปในรัฐใกล้เคียงอย่าง**รัฐซู่โจว** ท่านเคยมีชื่อเสียงโด่งดังไปทั่วทั้ง**แคว้นเยว่**”.

### 4.2 Rules observed

1. Most common sect word: **สำนัก + name** (สำนักสัตตทมิฬ, สำนักจื่อหยาง, สำนักเหิงยั่ว, สำนักชูซาน,
   สำนักชิงอวิน, สำนักกระบี่ชิงหมิง, สำนักหัวซาน, สำนักชิงเฉิง). Religious/denominational sects
   use **นิกาย** (นิกายถัง, นิกายเสวียนอู่). Gangs use **พรรค** (พรรคหมาป่า). Clans **ตระกูล**.
   Halls/branches **หอ** (หอร้อยวิชา), palaces/peaks **ยอดเขา**, valleys **หุบเขา**, cliffs
   **หน้าผา/หุบผา**.
2. The proper name inside สำนัก can be either:
   - **transliterated**: จื่อหยาง, เหิงยั่ว, ฉงหัว, ไท่ซวี, อวิน, ชูซาน, ชิงหมิง; or
   - **meaning-translated**: สัตตทมิฬ (七玄), หมาป่า (野狼), เก้าบัว, ทองม่วง, ศิลาขาว, ดาบโลหิต,
     กระบี่… (sword).
   The most common pattern for modern translations is **transliterate the proper name + add the
   Thai type word**; classic/older translations and some translators also meaning-translate.
3. Place names: towns **เมือง/ตำบล + descriptor** (เมืองโคเขียว/ตำบลโคเขียว), mountains **เขา/ยอดเขา +
   descriptor** (เขาประกายรุ้ง, เขาไป๋หม่าง, ยอดเขาวารีสีชาด), valleys **หุบเขา + descriptor**,
   provinces **รัฐ/แคว้น + translit** (รัฐจิ้งโจว, แคว้นเยว่, รัฐซู่โจว).
4. “สำนัก” alone = “the sect”; “เจ้าสำนัก” = sect master; “รองเจ้าสำนัก” = vice sect master;
   “ศิษย์สายใน/ศิษย์สายนอก” = inner/outer disciple; “หอ…” = hall/branch; “ผู้อาวุโส” = elder.

---

## 5. Techniques, manuals, weapons, pills (Q3 + Q5)

### 5.1 Attested names for the requested classics

| Chinese | Attested Thai | Notes | Evidence |
|---|---|---|---|
| 焚诀 (Fén Jué), 斗破苍穹 | **คัมภีร์เพลิงผลาญ** (also เคล็ดวิชาเพลิงผลาญ) | meaning-translated: 焚 “burn/consume” → เพลิงผลาญ; called “Flame Mantra” in FB post | [G] Facebook: “มอบเคล็ดวิชา “**คัมภีร์เพลิงผลาญ** (Flame Mantra)””; InkRealm: “ข้าจะฝึกวิชาของเซียวเหยียนตัวจริง… เคล็ดกระบี่ทำลายล้างโลกของเจ้ากับ**เคล็ดวิชาเพลิงผลาญ**ของข้า” |
| 九阴真经 (Jiǔyīn Zhēnjīng) | **คัมภีร์เก้าเอี๋ยง** (variants **คัมภีร์เก้าอิม**, **คัมภีร์เก้าเอี้ยง**) | Cantonese-based classic reading (เก้าเอี๋ยง) + คัมภีร์ | [G] yodyut.com: “ก่อนมรณภาพ หลวงจีนก๊กเอี๋ยงได้พรรณาเนื้อหาใน**คัมภีร์เก้าเอี๋ยง**ออกมา”; Facebook: “**คัมภีร์เก้าอิม** 🆚 **คัมภีร์เก้าเอี้ยง**” |
| 如来神掌 (Rúlái Shénzhǎng) | **ฝ่ามือยูไล** (also ฝ่ามือพระพุทธเจ้า) | classic Thai movie name; 10 named moves in Thai (ปฐมแสงธรรม, แสงธรรมอร่าม, พระโยกขุนเขา, แสงธรรมอำไพ, แสงธรรมส่องหล้า, อรหันต์สุขาวดี …) | [G] Pantip/Facebook: “**ฝ่ามือยูไล** ประกอบด้วย 10 กระบวนท่า ดังนี้ ท่าที่ 1 ปฐมแสงธรรม…” ; Wikipedia TH: “อภินิหาร**ฝ่ามือยูไล**” |
| 辟邪剑谱 (Bìxié Jiàn Pǔ), 笑傲江湖 | **คัมภีร์กระบี่ปราบมาร** (also **คัมภีร์กระบี่พิฆาตปีศาจ / คัมภีร์กระบี่พิชิตมาร**) | meaning-translated; not transliterated | [G] 9 MCOT/Facebook: “**คัมภีร์กระบี่ปราบมาร**…”; Bilibili.tv: “ครอบครอง**คัมภีร์กระบี่พิฆาตปีศาจ**” |
| 五雷 (Wǔléi) / 五雷正法 | **อู่เหลย** (translit) / **ห้าสายฟ้า** (meaning) | partial; full “五雷正法” not verified as a set phrase in Thai | [G] supapitakpong.com: “五雷 (อู่เหลย) แปลว่า “**ห้าสายฟ้า**”; “五雷执法 (อู่เหลยจื๋อฝ่า)” |
| 五雷正法 | — | NOT VERIFIED as a whole; only 五雷 = อู่เหลย / ห้าสายฟ้า | — |

### 5.2 From the licensed 凡人修仙传 text [S]

| Thai | Chinese (inferred) | Evidence |
|---|---|---|
| **เคล็ดวิชาด้วง** | 毒? “Dú” technique (จางเถี่ย's strange art) | ch 9: “**‘เคล็ดวิชาด้วง’** แม้แต่คนส่วนใหญ่ก็ไม่เคยได้ยินชื่อนี้” |
| **บทท่องนิรนาม / คาถานิรนาม** | 无名口诀 | ch 6 title “**คาถานิรนาม**”; ch 7: “**บทท่องนิรนาม**นี้แบ่งออกเป็นหลายขั้น”; ch 9: “ฝึกแค่**บทท่องนิรนาม**นี้อยู่” |
| **ยาสลายกระดูก** | 化骨丹? (bone-dissolving pill) | ch 20: “**ยาสลายกระดูก**ปรุงขึ้นจากสมุนไพรหายากสิบสามชนิด…” |
| **ยาระงับปวด / ยาเร่งโต** | painkiller / growth pill | ch 21 title “ยาระงับปวด”; ch 26 title “ยาเร่งโต” |
| **เพลงดาบสายฟ้าฟาด** | 闪电刀法 (Lightning Saber) | ch 17: “**เพลงดาบสายฟ้าฟาด**ของเขาไม่มีใครเกิน สามารถบดหินตัดทองได้”; ch 18: “**เพลงดาบสายฟ้าฟาด**คือหนึ่งในเคล็ดวิชาระดับกลางของสำนักสัตตทมิฬ” |
| **วิชาตัวเบา** | 轻功 (light-body skill) | ch 19: “เผยให้เห็น**วิชาตัวเบา**ชั้นเยี่ยม”; “**เพลงดาบ**เยี่ยม **วิชาตัวเบา**ก็ยังเหนือชั้น” |
| **วิชาพื้นฐาน / วิชารักษา / วิชาลับ** | basic / healing / secret art | ch 5: “ฝึก**วิชาพื้นฐาน**กับท่านอาจารย์ก่อน”; ch 9: “ถ่ายทอด**วิชารักษา**ให้แก่เขาทั้งหมด”; [G] “**วิชาลับ**ที่ฝืนกฎสวรรค์” |
| **จุดตันเถียน / ลมปราณ** | 丹田 / 真气, 灵气 | ch 7: “นำ**พลังลมปราณ**ในร่างกายกลับไปไว้ที่**จุดตันเถียน** (จุดเลือดลมที่อยู่ใต้สะดือประมาณสามนิ้ว)” |

### 5.3 From the shared corpus [C] (ThaiNovel xianxia style)

**Technique / manual name patterns** (exact top hits from regex counts):

- `เคล็ดวิชา…` — เคล็ดวิชาสามสภาวะคืนต้นกำเนิด, เคล็ดวิชาแท้ปราณเอกภาพ, เคล็ดวิชาปราณเอกภาพ,
  เคล็ดวิชาระดับฟ้า, เคล็ดวิชาบำเพ็ญเพียร (novel05/41).
- `คัมภีร์…` — คัมภีร์ร้อยชาติ, คัมภีร์แท้หนึ่งปราณเอกภาพ, คัมภีร์ลับยันต์เสวียนเสวียนแห่งอวี้ซวี,
  คัมภีร์เคล็ดวิชาสามสภาวะคืนต้นกำเนิด, คัมภีร์โบราณ, คัมภีร์ลับ (novel05/31/41/45).
- `วิชา…` — วิชาลอกคราบมังกรอสรพิษ, วิชาศรไล่ลม, วิชาหักเหแสง, วิชาซ้อนยันต์, วิชาสัมผัสไท่ซ่าง,
  วิชาบำเพ็ญกาย, วิชากระบี่แสงลอย, วิชาวสันต์โปรยพิรุณ, วิชาแปรศพแข็ง (novel05/31/41/45).
- `กระบวนท่า…` — กระบวนท่ากระบี่, กระบวนท่าเพลงกระบี่ (Sanook ch 18).
- `ฝ่ามือ…` — ฝ่ามือยูไล, ฝ่ามือตั๊กม้อ, ฝ่ามือยักษ์สีเหลืองดิน [C].

**Talismans / formations / pills / weapons** (top hits):

| Category | Attested examples |
|---|---|
| Talisman `ยันต์…` | ยันต์พรางกาย, ยันต์ย่างเท้าว่องไว, ยันต์หลบหนีด้วยน้ำ, ยันต์ศรน้ำแข็ง, ยันต์เกราะแสงทอง, ยันต์สงบจิตเข้าสมาธิ, ยันต์ดาบทอง, ยันต์กระบี่หมอก |
| Formation `ค่ายกล…` | ค่ายกลร้อยมายาพันกลไก, ค่ายกลอาคมเฝ้าระวัง, ค่ายกลพิทักษ์ภูเขา, ค่ายกลรวมพลังวิญญาณ |
| Pill/elixir `โอสถ…` | โอสถวิญญาณ, โอสถบำรุงปราณ, โอสถสร้างฐาน, โอสถก่อแก่นทอง, โอสถแก่นวิญญาณ, โอสถเดินปราณคลายชีพจร, โอสถเลือดปลา |
| Pill/medicine `ยา…` | ยาสลายกระดูก, ยาระงับปวด, ยาเร่งโต, ยาชำระเส้นลมปราณเก้าโยว, ยาเบาดุจนกนางแอ่น [C] |
| Weapon `กระบี่…` / `ดาบ…` | กระบี่บิน (flying sword), กระบี่หมอก, กระบี่แสงลอย, กระบี่โลหิต, กระบี่หยดน้ำ, กระบี่พิรุณวสันต์, กระบี่คมคราม; ดาบโลหิต, ดาบทอง, ดาบวิเศษ (with steps “ขั้นต้น”) |

**Pills/elixirs count words:** “โอสถเม็ดกลมเกลี้ยง… **เม็ดหนึ่ง**”, “**หนึ่งขวด**”, “**หนึ่งแผ่น**”
(talisman), “**หนึ่งเล่ม**” (sword/manual), “**หนึ่งม้วน**” (scroll).

### 5.4 Rules for technique/weapon naming syntax

1. **Type prefix + name** is the productive pattern; the type prefix is always a Thai common noun:
   - `เคล็ดวิชา` (technique/art; most generic), `วิชา` (skill/art), `คัมภีร์` (manual/scripture —
     also used playfully for a novel title: 凡人修仙传 → **คัมภีร์วิถีเซียน**), `บทท่อง`/`คาถา` (chant),
     `เพลง` + weapon (weapon art: เพลงดาบ, เพลงกระบี่), `กระบวนท่า` (a move), `ฝ่ามือ` (palm art),
     `ยันต์` (talisman), `ค่ายกล` (formation), `ยา`/`โอสถ` (pill/elixir).
2. **The name inside the prefix is overwhelmingly meaning-translated**, not transliterated:
   เคล็ดวิชาด้วง, เพลงดาบสายฟ้าฟาด, วิชาตัวเบา, บทท่องนิรนาม, ยาสลายกระดูก, คัมภีร์เพลิงผลาญ,
   วิชาลอกคราบมังกรอสรพิษ, ยันต์พรางกาย, โอสถสร้างฐาน. Transliteration inside technique names is
   the exception (e.g. ไท่ซ่าง, อวี้ซวี, เสวียนเสวียน) and mostly for proper-noun-like elements.
3. **Classic named arts keep established Thai movie names** (ฝ่ามือยูไล, คัมภีร์เก้าเอี๋ยง,
   คัมภีร์กระบี่ปราบมาร) — do not “re-translate” those if the game references those classics.
4. **Rank/level modifier comes AFTER the name** as a separate phrase:
   “เคล็ดวิชาระดับกลาง”, “เคล็ดวิชาระดับฟ้า”, “ยันต์ขั้นกลาง”, “ดาบวิเศษขั้นต้น”.
   With a specific name it usually follows as a clause or parentheses.
5. **Weapon names**: weapon noun first, descriptor second (กระบี่แสงลอย, ดาบโลหิต, กระบี่หยดน้ำ);
   “กระบี่บิน” (flying sword) is a fixed term; “ดาบยาว” = long saber (Sanook ch 19);
   “ฝัก” = scabbard.

---

## 6. Dialogue, pronouns and forms of address (Q4)

### 6.1 Counts (strongest evidence: the register is archaic, not modern-spoken)

Shared corpus (171 ch, 1.04 M chars; [C]):

| Term | Count | Comment |
|---|---|---|
| ข้า | 3,161 | standard 1st-person “I/me” |
| เจ้า | 1,284 | 2nd person, peers/juniors/direct |
| ท่าน | 704 | respectful 2nd person / “you” to masters, elders, strangers |
| เรา | 418 | “we/us”; also inclusive “we” |
| พวกเจ้า | 156 | plural “you” |
| ศิษย์พี่ | 112 | 师兄/师姐 |
| ศิษย์น้อง | 38 | 师弟/师妹 |
| ศิษย์พี่หญิง | 28 | 师姐 |
| ศิษย์น้องหญิง | 3 | 师妹 |
| ผู้อาวุโส | 233 | 长老 / elder |
| อาจารย์ | 91 | 师父/老师 |
| เจ้าสำนัก | 19 | 掌门/宗主 |
| ข้าน้อย | 13 | humble “this disciple/servant” |
| สหาย | 58 | “friend/companion” (incl. สหายเต๋า 道友) |
| สหายเต๋า | 1 (corpus) + several [G] | 道友 |
| **ข้าพเจ้า** | **0** | never used in the corpus |
| **ฉัน** (as pronoun) | **0** (only เอกฉันท์/ฉันทามติ) | never used |
| **กระผม / ดิฉัน / ผม (as pronoun)** | 0 in context | not used |
| **ครับ** | 0 (only ครับประทาน) | not used |
| **ค่ะ / เจ้าค่ะ** | 7 (เจ้าค่ะ) | female polite particle, rare (mostly noble/lady speech) |

My own 30-chapter Sanook download gives the same picture: ข้า 516, เจ้า 199, ท่าน 334, เรา 28,
พวกเจ้า 22, ศิษย์พี่ 118, ศิษย์น้อง 15, ผู้อาวุโส 19, อาวุโส 28, อาจารย์ 30, ท่านอาจารย์ 8,
เจ้าสำนัก 19, ท่านเจ้าสำนัก 2, หัวหน้า 16, ลุงสาม 37, ท่านหมอ 210; **ข้าพเจ้า 0**, ฉัน 0,
กระผม 0.

### 6.2 Exact dialogue lines with pronouns & address terms

**[S] Sanook, คัมภีร์วิถีเซียน ch 5** (https://www.sanook.com/bookshelf/book/23877883505979005/88474127140182808/):

> “จางเถี่ย หานลี่ เจ้าทั้งสองถึงแม้ว่าจะมาไม่ถึงตามเวลาแต่มีความมานะมุ่งมั่น ดูท่าจะทนต่อความลำบากจากการฝึกวรยุทธ์ได้ ดังนั้น**ข้า**จะให้**พวกเจ้า**ได้ฝึกวิชาพื้นฐานกับ**ท่านอาจารย์**ก่อน ครึ่งปีให้หลังค่อยพิจารณาอีกครั้ง ถ้าผ่านจะได้เข้าเป็น**ศิษย์สายใน** ถ้าไม่ผ่านก็จะถูกส่งให้**ศิษย์สายนอก**พิจารณา”

**[S] ch 19** (https://www.sanook.com/bookshelf/book/23877883505979005/88474132508892767/):

> “**ศิษย์พี่หาน** **ท่าน**นี่ช่างไม่สนใจเรื่องภายนอกเสียจริง เรื่องใหญ่เพียงนี้ยังไม่รู้อีกหรือ? ถึงจะพูดว่าเก็บตัวก็เถอะ อาจารย์ของท่านก็น่าจะเคยพูดถึงบ้างสิ”

> “**ศิษย์พี่ลี่** เก่งกาจมากจริงๆ **ข้าน้อยขอคารวะ**” จ้าวจื่อหลิงฝืนยิ้มให้พร้อมกับโค้งคำนับ

> “**ศิษย์พี่ลี่** โปรดชี้แนะ**ข้าน้อย**ด้วย!”

> “**ข้า**ชื่อจินตงเป่า แต่ว่า**ศิษย์พี่หาน**เรียก**ข้า**ว่าผู้รอบรู้ก็ได้”

> “**ศิษย์น้อง**คนนี้ **ข้า**ยังไม่รู้จักชื่อของ**เจ้า**เลย **เจ้า**มีชื่อว่าอะไร?”

**[S] ch 21** (https://www.sanook.com/bookshelf/book/23877883505979005/88474125261134407/):

> “**ท่านผู้มีพระคุณ**ได้ช่วยชีวิต**ข้า**ไว้ และยังตกลงจะรักษาความลับให้อีก **ข้า**ลี่เฟยอวี่เป็นหนี้บุญคุณ**ท่าน** ตราบใดที่**ข้า**ยังไม่ตาย ถ้า**ท่าน**มีอะไรให้**ข้า**ช่วย มาหา**ข้า**ได้ทุกเมื่อ ถ้า**ข้า**ช่วยได้ **ข้า**จะช่วย”

**[TN] ThaiNovel, อำพรางสวรรค์ ch 89** (URL §1):

> “**ท่านเซียน** โปรดให้โอกาส**พวกเรา**อีกสักครั้งเถิด**ขอรับ**” เด็กหนุ่มเหล่านั้นยังคงคุกเข่าอ้อนวอนอย่างหนัก

> “**ท่านเซียน** **ข้า**มาขอฝากตัวเป็นศิษย์**ขอรับ**” เย่ฟ่านตะโกนเสียงดัง

> ผู้บำเพ็ญเพียรผู้ลาดตระเวนเขาคนหนึ่งเดินผ่านไปแล้วกล่าวว่า “**พวกเจ้า**กลับไปเสียเถิด พรสวรรค์ธรรมดาเกินไป ต่อให้พยายามเพียงใดก็ไร้ผล”

**[G] InkRealm / ThaiNovel / ReadRealm (道友 & female forms)**:

> “**ศิษย์พี่หญิง** **ท่านบรรพชน**บำเพ็ญมรรคามาหลายปีขนาดนี้ ผ่านมาได้อย่างไรหรือ” (InkRealm ep. 611 “สหายเต๋าสหายเต๋า สหายร่วมมรรคา”)

> “**สหายเต๋า**…**ท่าน**มี**หินวิญญาณ**ติดตัวบ้างไหม” (InkRealm title)

> “**สหายเต๋า** เจ้ามี**รากวิญญาณ**ดีนี่ ขอ**ข้า**ยืมหน่อยสิ” (ThaiNovel title)

> “**สหายเต๋า**เย่ เบื้องหน้าก็คือทางแยกสามแพร่งของหุบเขาขาดวิญญาณแล้ว” (ReadRealm)

> “**สหายร่วมมรรค** ใจเย็นลงสักหน่อย คราวนี้จะต้องให้ทุกคนมาหารือกัน…” ([C] novel05 ch 8)

### 6.3 Lexicon: Chinese → Thai as actually used

| Chinese (inferred) | Thai attested | Status |
|---|---|---|
| 我 (I) | **ข้า** | standard; frequent |
| 我 (humble, disciple/servant) | **ข้าน้อย** | attested (13× in corpus; “ข้าน้อยขอคารวะ”, “โปรดชี้แนะข้าน้อย”) |
| 你 / 你们 | **เจ้า / พวกเจ้า** | standard; กู/มึง/แก not used in these texts |
| 您 / 前辈 / 长老 / 师父 | **ท่าน / ท่านอาวุโส / ท่านอาจารย์ / ท่านเซียน** | ท่าน before role/name |
| 我们 | **เรา / พวกเรา** | attested |
| 师兄 / 师姐 | **ศิษย์พี่ / ศิษย์พี่หญิง** | attested |
| 师弟 / 师妹 | **ศิษย์น้อง / ศิษย์น้องหญิง** | attested |
| 师父 | **อาจารย์ / ท่านอาจารย์** | attested |
| 长老 | **ผู้อาวุโส / ท่านอาวุโส / อาวุโส** | attested |
| 掌门 / 宗主 | **เจ้าสำนัก / ท่านเจ้าสำนัก** | attested |
| 副掌门 | **รองเจ้าสำนัก** | attested |
| 老祖 | **ท่านบรรพชน** | attested |
| 道友 | **สหายเต๋า** (also **สหายร่วมมรรคา**) | attested |
| 朋友/兄弟 | **สหาย / พี่ / น้อง / พี่ใหญ่** | attested (ลี่เฟยอวี่ calls หานลี่ “สหาย”; “พี่ใหญ่” = 大哥) |
| 三叔 / 叔叔 | **ลุงสาม / ลุง** | attested (Sanook ch 1) |
| 大夫 | **หมอ** (ท่านหมอม่อ) | attested |
| 掌柜 | **จ่างกุ้ย** (จางจ่างกุ้ย) | attested |
| 恩公 | **ท่านผู้มีพระคุณ** | attested ch 21 |
| 小兄弟 / 小友 | — | not verified |
| 老夫 (old-man “I”) | — | **not directly verified**; corpus uses plain **ข้า** even for old masters (e.g. ท่านหมอม่อ). Candidate “ข้าเฒ่า/เฒ่านี้” not found in corpus. |
| 本座 | — | **not directly verified**; translations use plain **ข้า** or **ข้าผู้นี้** (the latter found [G] only in general Thai usage, not as a verified xianxia quote) |
| 在下 | **ข้าน้อย** | attested as humble self-lowering |

Particles/forms: **ขอรับ** (male deferential; Sanook ch 2 “หรือขอรับ?”, ThaiNovel “เป็นศิษย์ขอรับ”),
**เจ้าค่ะ / ค่ะ** (female, rare in corpus), **หรือ** (question; 864×, no หรอ), **ซิ** (1282×),
**เถิด** (41×), **นะ** (234×), **ข้าขอคารวะ / น้อมรับคำสั่ง**. No ครับ/ค่ะ modern polite register,
no ฉัน/คุณ/ผม. Third person: **เขา** (he), **นาง** (she), **มัน / พวกมัน** (contempt/inferior/beast).

---

## 7. Numbers, units, time (Q6)

| Chinese | Attested Thai | Evidence & quotes |
|---|---|---|
| 里 (lǐ) | **ลี้** | [S] ch 1 “บริเวณร้อยกว่าลี้”; ch 2 “อาณาเขตสิบกว่าลี้”; [TN] ch 89 “เดินทางข้ามน้ำข้ามเขาหลายพันลี้”; [C] 263 hits. Thai footnote [G] Tunwalai: “ลี้ = 500 เมตร” |
| 丈 (zhàng) | **จั้ง** | [G] KaweBook: ““**สิบจั้ง**?” … “พื้นที่เต็ม**สิบจั้ง**””; [C] 111 hits: novel05 ch1 “ข้ามระยะ**สามจั้ง**ไปได้”, “บ่อที่ลึกถึง**ร้อยจั้ง**”, “รัศมี**สิบจั้ง**”, novel41 “**ห้าร้อยจั้ง. เจ็ดร้อยจั้ง. แปดร้อยจั้ง**” (InkRealm); Facebook note: “**150 จั้งเท่ากับหนึ่งลี้**” |
| 寸 (cùn) | **ชุ่น** (also **นิ้ว** in some translations) | [C] novel41 ch1 “กระบี่เล็กสีทองแดงโบราณยาว **3 ชุ่น**”; ch10 “หญ้ากระบี่โลหิตยาว **1 ฉื่อ 7 ชุ่น**”; novel05 ch21 “ยาวไม่ถึง**หนึ่งชุ่น**”; [G] KaweBook footnote: “**ชุ่น** หน่วยวัดของจีน 1 ชุ่นประมาณ 1 นิ้ว”; [S] uses **นิ้ว** for small lengths: ch 1 “ห่างจากเตียงประมาณ**ห้านิ้ว**”, ch 7 “ใต้สะดือประมาณ**สามนิ้ว**” |
| 尺 (chǐ) | **ฉื่อ** (also **ฟุตจีน** / **ฟุต**) | [C] 102 hits: “ยาว **1 ฉื่อ 7 ชุ่น**”; [G] FB unit guide: “หนึ่ง**ฉื่อ**หรือ**หนึ่งฟุตจีน**”; [S] ch 4 “สูงประมาณสามสิบกว่าฟุต” (for cliff height) |
| 时辰 (shíchen) | **ชั่วยาม** | [S] ch 20 “ต้องกินอีกทุกๆ **ชั่วยาม**”; ch 21 “ผ่านไป**หนึ่งชั่วยาม**”; [C] 60 hits, novel05 ch14 “ยังไม่ถึง**ครึ่งชั่วยาม**”, ch23 “วิ่งเพียง**หนึ่งชั่วยาม**ก็เท่ากับระยะที่มนุษย์เดินตลอดหนึ่งวัน” |
| 时/時間 (time) | **ยาม** | general “time/when”: “ยามนี้”, “ยามค่ำคืน”, “ยามราตรี” (but note substring counts for “ยาม” are noisy) |
| 两 (liǎng, tael) | **ตำลึง** | [S] ch 1 “ยังได้เงิน**หนึ่งตำลึง**ทุกเดือน”; [C] 10 hits |
| 铜钱 (copper coin) | **เหรียญทองแดง** | [S] ch 1 “ได้รับเงิน**สามสิบเหรียญทองแดง**ทุกเดือน” |
| 步 (step) | **ก้าว** | [S] ch 19 “ถอยหลังไปสองสาม**ก้าว**”; [C] common |
| 丈/尺 in modern units | **เมตร** appears in narration of distances in Sanook ch 9/10: “ห่างลงไปจากน้ำตกสิบกว่า**เมตร**” | [S] ch 9 |
| 斤 (jīn) | **ชั่ง**? | not verified in this research (only “ชั่งน้ำหนัก” = to weigh, [S] ch 10). Do not cite. |

Footnote convention: KaweBook and Tunwalai put unit explanations in bracketed translator notes
(“[1] ชุ่น หน่วยวัดของจีน 1 ชุ่นประมาณ 1 นิ้ว”) — a useful model for a game glossary if units are
kept in prose.

---

## 8. Conventions summary (rules inferred for the glossary / LLM prompt)

1. **Name script**: Mandarin Pinyin → Thai per Royal Society *หลักเกณฑ์การทับศัพท์ภาษาจีน*
   (จ/ช/ซ/ส/ห/ว/ย/ล/ม/น/ก/ต/ถ/ป/ف/ร). Do **not** use Cantonese wuxia readings (เล่งฮู้ชง,
   เก้าเอี๋ยง) for new xianxia names — those belong only to classic wuxia titles.
2. **Write a full personal name as one Thai word** (surname first, no space/hyphen):
   หานลี่, จางเถี่ย, เย่ฟาน, หลินต้ง, มู่เฉิน, สือฮ่าว, หวังหลิน, เฉินผิงอัน, จางเสี่ยวฝาน,
   ถังซาน, หนิงอี้. Match attested spellings for established characters and do not silently
   normalise variants (หลินต้ง/หลินตง, สือฮ่าว/สือฮ้าว, จางเสี่ยวฝาน/จางเสียวฝาน).
3. **Tone marks**: follow the official tone-mark mapping (1st none, 2nd ๋, 3rd ่, 4th ้) as a
   default, but keep attested exceptions (หานลี่, เซียวเหยียน) — real translations are loose here.
4. **Address/rank = Thai title + name**: ศิษย์พี่หาน, ศิษย์พี่ลี่, ศิษย์น้องหวัง, ผู้อาวุโสจาง,
   หัวหน้าเยว่, ผู้คุมกฎหวัง, ท่านหมอม่อ, รองเจ้าสำนักหม่า, เจ้าสำนัก…; use surname alone after
   ศิษย์พี่/ศิษย์น้อง as the Thai texts do.
5. **Sects**: `สำนัก` + proper name (transliterated: สำนักจื่อหยาง, สำนักเหิงยั่ว, สำนักชูซาน,
   สำนักชิงอวิน, สำนักฉงหัว; or meaning-translated: สำนักสัตตทมิฬ, สำนักดาบโลหิต, สำนักเก้าบัว).
   Gangs `พรรค`, clans `ตระกูล`, religious sects `นิกาย`, halls `หอ`, peaks `ยอดเขา`,
   valleys `หุบเขา`, regions `แคว้น/รัฐ/ตำบล/เมือง`.
6. **Techniques & manuals**: type prefix + meaning-translated name. Prefixes: เคล็ดวิชา / วิชา /
   คัมภีร์ / บทท่อง / คาถา / เพลง (weapon) / กระบวนท่า / ฝ่ามือ / ยันต์ / ค่ายกล / ยา / โอสถ.
   Transliteration is the exception, not the rule. Keep established classic names (ฝ่ามือยูไล,
   คัมภีร์เก้าเอี๋ยง, คัมภีร์กระบี่ปราบมาร).
7. **Weapons**: weapon noun + descriptor (กระบี่แสงลอย, ดาบโลหิต, กระบี่หยดน้ำ); กระบี่บิน =
   flying sword; กระบี่ = straight sword, ดาบ = saber.
8. **Pills/elixirs**: ยา… (common medicine/pill) or โอสถ… (refined elixir); counters เม็ด/ขวด/แผ่น/เล่ม/ม้วน.
9. **Dialogue pronouns**: 1st = ข้า (humble: ข้าน้อย); 2nd = เจ้า (direct) / พวกเจ้า (pl.) /
   ท่าน (respectful); 3rd = เขา/นาง/มัน. Never use ฉัน, ผม, กระผม, ข้าพเจ้า, คุณ, ครับ.
   Use หรือ (not ไหม) for questions, ซิ/เถิด, and ขอรับ for male deferential speech.
10. **Forms of address**: ศิษย์พี่/ศิษย์น้อง (+หญิง), อาจารย์/ท่านอาจารย์, ผู้อาวุโส/ท่านอาวุโส,
    เจ้าสำนัก, ท่านบรรพชน, สหายเต๋า/สหายร่วมมรรคา (道友), ท่านเซียน, ท่านผู้มีพระคุณ,
    พี่ใหญ่/พี่รอง, ลุงสาม. Plain ข้า is the normal 1st person even for old masters in the
    licensed text; 老夫/本座 have no verified dedicated Thai form — use ข้า (or, if the game
    needs swagger, an attested-style “ข้าผู้นี้”, flagged as a decision, not a citation).
11. **Units**: keep Chinese units as loanwords — จั้ง (丈), ลี้ (里), ชุ่น (寸), ฉื่อ (尺),
   ชั่วยาม (时辰), ตำลึง (两), เหรียญทองแดง (铜钱), ก้าว (步); can add bracketed glosses for
   players (“1 ชุ่น ≈ 1 นิ้ว”, “1 ลี้ = 500 เมตร”).
12. **Number style**: Thai numerals in prose (“ห้าปี”, “ร้อยกว่าลี้”, “หนึ่งตำลึง”), Arabic digits
   for chapter numbers/levels; spell numbers in Thai words inside dialogue and narration
   (as both Sanook and ThaiNovel do).

---

## 9. Not verified / limitations (be honest)

- **老夫, 本座, 前辈, 在下**: I did not find running-text quotes that map these specifically;
  what is attested is the general system (ข้า / ข้าน้อย / ท่าน / ผู้อาวุโส / ท่านอาวุโส). The
  “ข้าผู้นี้” attestation is general Thai (book titles), not a verified xianxia translation.
- **五雷正法**: only 五雷 = อู่เหลย / ห้าสายฟ้า and 五雷执法 = อู่เหลยจื๋อฝ่า were found; the full
  正法 tail is unverified.
- **辟邪剑谱**: strong evidence for คัมภีร์กระบี่ปราบมาร / พิฆาตปีศาจ / พิชิตมาร comes from TV
  subtitles / Bilibili / Facebook about 笑傲江湖, not from a downloaded novel chapter.
- **宁毅**: only Google's AI overview (not a quote) plus the WebNovel title “จุ้ยซวี่”; I did
  not open a chapter with his name.
- **Minor 凡人修仙传 characters** (หานเทา, จ้าวจื่อหลิง, จินตงเป่า, อู่เหยียน): Thai spellings are
  exact from [S], but I did not confirm their Chinese characters; do not back-map them.
- **Google results** are quoted from snippets; direct publisher URLs were hidden behind
  `/goto?url=` cloaking, so the given URLs for [G] rows are the Google query URLs (reproducible).
- readAWrite/Tunwalai chapter bodies are obfuscated with PUA glyphs; only story pages were used.
- Sanook chapters 31+ are VIP (locked); only ch 1–30 could be read.
- The shared corpus' four ThaiNovel novels may be Thai originals or translations; they prove
  Thai xianxia style, not specific Chinese-source mappings, except where a source name is
  independently attested (e.g. จื่อหยาง, เฉินหวยเซิง etc. are just names in those novels).

---

## 10. Source URLs cited (quick list)

Direct pages:

- Sanook book: https://www.sanook.com/bookshelf/book/23877883505979005/
- Sanook ch 1: https://www.sanook.com/bookshelf/book/23877883505979005/88474120160860063/
- Sanook ch 2: https://www.sanook.com/bookshelf/book/23877883505979005/88474128079701905/
- Sanook ch 3: https://www.sanook.com/bookshelf/book/23877883505979005/88474129287666831/
- Sanook ch 5: https://www.sanook.com/bookshelf/book/23877883505979005/88474127140182808/
- Sanook ch 6: https://www.sanook.com/bookshelf/book/23877883505979005/88474128616572910/
- Sanook ch 7: https://www.sanook.com/bookshelf/book/23877883505979005/88474127677053836/
- Sanook ch 9: https://www.sanook.com/bookshelf/book/23877883505979005/88474121368814654/
- Sanook ch 10: https://www.sanook.com/bookshelf/book/23877883505979005/88474131703586232/
- Sanook ch 17: https://www.sanook.com/bookshelf/book/23877883505979005/88474133582634757/
- Sanook ch 18: https://www.sanook.com/bookshelf/book/23877883505979005/88474124053169531/
- Sanook ch 19: https://www.sanook.com/bookshelf/book/23877883505979005/88474132508892767/
- Sanook ch 20: https://www.sanook.com/bookshelf/book/23877883505979005/88474130764056803/
- Sanook ch 21: https://www.sanook.com/bookshelf/book/23877883505979005/88474125261134407/
- Fictionlog: https://fictionlog.co/b/5d56768965c62ff1e14c297e
- Tunwalai story: https://home.tunwalai.com/story/208481
- ThaiNovel อำพรางสวรรค์ ch 89: https://thai-novel.com/novels/อำพรางสวรรค์-c5a57b97-4543-4023-9ae1-04ddeed4238a/adcbefa7-a82c-4bec-9dbc-7cf506a253ef
- ThaiNovel novel page: https://thai-novel.com/novels/อำพรางสวรรค์-c5a57b97-4543-4023-9ae1-04ddeed4238a
- Thai Wikipedia transliteration manual: https://th.wikipedia.org/wiki/วิกิพีเดีย:คู่มือการเขียน/การทับศัพท์ภาษาจีน
- Royal Institute guideline (PDF link surfaced by Google): legacy.orst.go.th/uploads/2015/03 (หลักเกณฑ์การทับศัพท์ภาษาจีนและภาษาฮินดี)

Google queries used for [G] evidence (open in a browser; results may vary by time/IP):

- `"เซียวเหยียน" OR "เสียวเอี้ยน" OR "เซียวเอี๋ยน" นิยาย`
- `"เย่ฟาน" นิยาย ปิดฟ้า OR ซู่ที่ยัน OR จังอู้ฟา`
- `"หลินต้ง" OR "หลินตง" นิยาย ยุทธ์พิชด์สมรรพาร` (and variant without typo)
- `"หวังหลิน" OR "มู่เฉิน" OR "มูเชิน" OR "สือฮ้าว" นิยาย เซียน`
- `"มู่เฉิน" OR "มูเชิน" OR "มูเซิน" OR "สือฮ้าว" OR "ฉูเยางหวัง"`
- `"เฉินผิงอัน" OR "จางเสียวฝาน" OR "ถังซาน" OR "หนิงอี้" นิยาย`
- `"จางเสียวฝาน" OR "จางเสียวฝาน" OR "หนิงอี้" OR "หนิงอี๊" นิยาย จูเซียน OR เจ้าที่ยวี่`
- `"สือฮ่าว" OR "สือฮ้าว" นิยาย เซียน OR มู่เฉิน`
- `หนิงอี้ เจียงซื่อ OR จุ้ยซวี่ OR จวงเหยียน นิยาย`
- `"สำนักชิงอวิน" OR "สำนักชิงฮยุน" OR "สำนักชิงอิวิน"`
- `"สำนักชิงอวิน" (short-drama titles)` (first query `"สำนักชิงอวิน" OR "สำนักชิงฮยุน" OR "สำนักชิงอิวิน"`)
- `"ชูซาน" OR "ชูซัน" OR "คุนหลุน" OR "คุนลุ้น" เซียน OR ยุทธรรม OR นิยาย`
- `"คัมภีร์เก้าเอี๋ยง" OR "ฝ่ามือยูไล" OR "คัมภีร์กระบี่ปี่เซียะ" OR "วิชาเก้าเอี๋ยง" ยุทธรรม คัมภีร์ OR วิชา`
- `"คัมภีร์เพลิง" OR "เพลิงสลาย" OR "ปี่เซียะ" OR "คัมภีร์กระบี่ปี่เซียะ" OR "ห้าสายฟ้า" ยุทธรรม OR คัมภีร์`
- `"คัมภีร์เพลิงผลาญ" OR "เพลิงผลาญ" เซียวเหยียน OR ดูปะ`
- `"คัมภีร์กระบี่" OR "ตำรับกระบี่" ยุทธจักร OR เจียงหู้ OR ยุทธรรม`
- `"สหายเต๋า" OR "สหายร่วมมรรคา" OR "สหายแห่งเต๋า" OR "เพื่อนร่วมเต๋า" นิยาย`
- `"หนึ่งจั้ง" OR "สิบจั้ง" OR "ร้อยจั้ง" OR "หนึ่งชุ่น" OR "สามชุ่น" นิยาย OR เซียน OR ยุทธ์`
- `"หลายจั้ง" OR "ไมล์จั้ง" OR "สิบจั้ง" OR "ร้อยจั้ง" OR "หนึ่งจั้ง" นิยาย เซียน`
- `"หนึ่งชุ่น" OR "สามชุ่น" OR "สิบชุ่น" OR "ชุ่นคือ" หน่วยวัด จีน นิยาย`
- `"เซียนหญิงไม่ง้อวาสนา" OR "ข้าก็แค่กลั่นลมปราณ 3,000 ปี" OR "ตำนานเทพยุทธ์" OR "กระบี่พิชิตฟ้า"`
- `"ตำนานเทพยุทธ์" OR "กระบี่พิชิตฟ้า" OR "ไม่หยุดก็จะไปให้ถึงจุดสูงสุด" นิยาย`
- `การทับศัพท์ชื่อจีนเป็นภาษาไทย หลักเกณฑ์ สถาบัน ราชบัณฑิตยสภา OR คู่มือ`
