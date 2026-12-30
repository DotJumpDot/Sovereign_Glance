# Thai style (th-TH)

Status: **applied, approved by owner 2026-12-30** (v2, revised after
real-text research — counts in [thai/TERMS.md](thai/TERMS.md), sources
in [thai/SOURCES.md](thai/SOURCES.md)). The `thai` column of
`src/docs/glossary.csv` (567 terms) is the terminology source; this page
is the rule sheet. The full `th-TH` locale (UI, content, NPC narration)
was translated against it — workflow in
[thai/TRANSLATION-WORKFLOW.md](thai/TRANSLATION-WORKFLOW.md).

## 1. Name style (translated-novel Mandarin)

Rules and tables: [thai/NAME-TRANSLITERATION.md](thai/NAME-TRANSLITERATION.md).

- NPC personal names: Thai-script transliteration of the Mandarin reading
  (Royal Society guideline), **whole name as one Thai word, no space**:
  秦铮 → ฉินเจิง · 逍遥 → เซียวเหยา · 无极 → อู๋จี๋ · 慕容 → มู่หรง ·
  司马 → ซือหม่า · 凌天 → หลิงเทียน · 青云 → ชิงหยุน · 李 → หลี่ · 張 → จาง.
  Attested from real editions (R3): 韩立 → หานลี่ · 张铁 → จางเถี่ย ·
  萧炎 → เซียวเหยียน · 叶凡 → เย่ฟาน · 林动 → หลินต้ง · 牧尘 → มู่เฉิน ·
  石昊 → สือฮ่าว · 王林 → หวังหลิน · 陈平安 → เฉินผิงอัน · 张小凡 → จางเสี่ยวฝาน ·
  唐三 → ถังซาน. Address/rank = Thai title + name: ศิษย์พี่หาน, ผู้อาวุโสจาง,
  ท่านหมอม่อ.
- Sects / cities / places: translate the type word, transliterate the
  proper part: 天行健宗 → สำนักเทียนสิงเจี้ยน · 明心剑宗 → สำนักกระบี่หมิงซิน ·
  连霞山 → ภูเขาเหลียนเซีย · 落魂海 → ทะเลหลัวหุน
  (type words: 宗=สำนัก · 山=ภูเขา · 洞=ถ้ำ · 湖=ทะเลสาบ · 海=ทะเล ·
  岛=เกาะ · 峰=ยอดเขา · 城=เมือง · 谷=หุบเขา · 宫=วัง · 殿=ตำหนัก · 楼=หอ)
- Techniques / weapons / elixirs / events: meaning in natural Thai,
  reusing the core terms: 五雷正法 → วิชาสายฟ้าทั้งห้า · 破境丹 → โอสถทะลวงขั้น ·
  玄铁重剑 → กระบี่หนักเหล็กดำ · 五行逆乱 → ธาตุทั้งห้าแปรปรวน
- Legendary proper nouns transliterate: 干将莫邪 → กำเจียงและม่อเย่ ·
  昆仑镜 → กระจกคุนหลุน
- Legacy Teochew/Hokkien forms (哪吒=นาจา, 孙悟空=ซุนหงอคง, 关羽=กวนอู,
  北京=ปักกิ่ง) are NOT used by default — modern translated novels use the
  Mandarin rule form.
- **Name joining**: R3 confirms Thai editions write a full name as ONE
  word ("หานลี่"). Upstream joined given + last name with a space for
  non-zh/ja/ko `html_lang`; `src/src/i18n/locale_registry.py`
  `uses_space_separated_names` now treats `th` as connected
  (`tests/test_language.py::test_space_separated_names_by_locale`).

## 2. Core terms (v2 — excerpt; full list in `src/docs/glossary.csv`)

Evidence counts per term: [thai/TERMS.md](thai/TERMS.md).

| Chinese | Thai (v2) | English |
|---|---|---|
| 练气 / 筑基 / 金丹 / 元婴 | กลั่นลมปราณ / สร้างฐานราก / ก่อแก่นทอง / กำเนิดทารกวิญญาณ | Qi Refinement / Foundation Establishment / Core Formation / Nascent Soul |
| 前期 / 中期 / 后期 | ช่วงต้น / ช่วงกลาง / ช่วงปลาย | Early / Middle / Late Stage |
| 突破 | ทะลวงขั้น | Breakthrough |
| 境界 | ขอบเขต | Realm |
| 修仙 / 修士 | บำเพ็ญเซียน / ผู้บำเพ็ญ | cultivate immortality / cultivator |
| 灵根 / 灵气 / 灵力 | รากวิญญาณ / ปราณวิญญาณ / พลังวิญญาณ | spiritual root / spiritual qi / spiritual power |
| 丹田 / 经脉 / 神识 | ตันเถียน / เส้นลมปราณ / จิตสัมผัส | dantian / meridians / divine sense |
| 闭关 / 渡劫 / 天劫 / 心魔 | ปิดด่าน / เผชิญทัณฑ์สวรรค์ / ทัณฑ์สวรรค์ / จิตมาร | seclusion / cross tribulation / heavenly tribulation / heart demon |
| 走火入魔 | ธาตุไฟเข้าแทรก | qi deviation |
| 寿元 / 机缘 / 气运 | อายุขัย / วาสนา / โชควาสนา | lifespan / fortuitous opportunity / fortune |
| 宗门 / 散修 / 弟子 / 长老 / 掌门 | สำนัก / ผู้บำเพ็ญอิสระ / ศิษย์ / ผู้อาวุโส / เจ้าสำนัก | sect / rogue cultivator / disciple / elder / sect master |
| 内门弟子 / 外门弟子 | ศิษย์สายใน / ศิษย์สายนอก | inner / outer disciple |
| 道侣 / 师父 / 师兄 / 师弟 | คู่บำเพ็ญ / อาจารย์ / ศิษย์พี่ / ศิษย์น้อง | dao companion / master / senior brother / junior brother |
| 妖兽 / 灵兽 / 妖族 / 魔族 / 魔道 | สัตว์อสูร / สัตว์วิญญาณ / เผ่าอสูร / เผ่ามาร / วิถีมาร | monster beast / spirit beast / demon race / demonic path |
| 灵石 / 丹药 / 炼丹 / 法宝 | หินวิญญาณ / โอสถ / ปรุงโอสถ / สมบัติวิเศษ | spirit stone / elixir / alchemy / artifact |
| 功法 / 法术 | เคล็ดวิชา / คาถา (เวท) | technique / spell |
| 天道 | เต๋าสวรรค์ | Heaven's Dao |
| 阵法 / 符箓 / 神兵 | ค่ายกล / ยันต์ / ศาสตราเทพ | formation / talisman / divine weapon |
| 正道 / 魔道 | ฝ่ายธรรมะ / วิถีมาร | righteous path / demonic path |
| 凡人 / 秘境 / 洞府 | ปุถุชน / ดินแดนลับ / ถ้ำบำเพ็ญเพียร | mortal / secret realm / cave dwelling |
| 里 / 丈 | ลี้ / จั้ง | li / zhang |

## 3. LLM template policy (the 29 `templates/*.txt`)

The templates decide whether NPCs think and speak Thai. Mirror the
en-US pattern with the Thai replacements:

- Output-language rule (where en-US says *"must be fully written in
  natural English… even if … contains Chinese"*):
  > ต้องเขียนผลลัพธ์ทั้งหมดเป็นภาษาไทยธรรมชาติ ห้ามเขียนเป็นภาษาจีน
  > ญี่ปุ่น อังกฤษ หรือภาษาผสมกัน แม้ชื่อสำนัก ข้อมูลโลก หรือบริบท
  > การตัดสินใจจะมีภาษาจีนอยู่ก็ตาม
- Proper-noun rule (*"Proper nouns may stay in their original form, but
  the sentence itself must still be natural English"*):
  > คำนามเฉพาะอาจคงรูปเดิมได้ แต่ประโยคต้องเป็นภาษาไทยที่เป็นธรรมชาติ
- Length hints written for Chinese characters ("约 30 到 100 字",
  "40 到 90 个中文字符") become Thai word counts (เช่น "ประมาณ 30–100 คำ").
- All 29 files must exist for Thai (a missing one silently falls back to
  the source language).
- Narration formulas (from novel-translator): 話說/且說/卻說 → กล่าวถึง /
  ฝ่าย · 只見/但見 → เห็นแต่ · 且聽下回分解 → โปรดติดตามตอนต่อไป.

## 4. Register & pronouns

- NPC speech (R3, verified against the licensed Sanook text): 1st
  person `ข้า` (humble `ข้าน้อย`); 2nd person `เจ้า` / `พวกเจ้า` /
  `ท่าน` (respectful); 3rd person `เขา`/`นาง`/`มัน`. **Never** `ฉัน`,
  `ผม`, `กระผม`, `ข้าพเจ้า`, `คุณ`, `ครับ`. Questions with `หรือ` (not
  `ไหม`); particles `ซิ`/`เถิด`; `ขอรับ` for deferential male speech.
  Plain `ข้า` is the normal 1st person, even for old masters (老夫/本座 →
  ข้า). Address: `ศิษย์พี่/ศิษย์น้อง` (+ name), `อาจารย์/ท่านอาจารย์`,
  `ผู้อาวุโส/ท่านอาวุโส`, `เจ้าสำนัก`, `สหายเต๋า/สหายร่วมมรรคา` (道友),
  `ท่านเซียน`, `พี่ใหญ่/พี่รอง`. (前辈/晚辈 specifics unverified — use
  ผู้อาวุโส/ท่านอาวุโส.)
- Narration (`story_*`, events, backstory): third-person literary Thai,
  xianxia tone, no modern slang.
- Units keep the Chinese loanword: จั้ง (丈) · ลี้ (里) · ชุ่น (寸) ·
  ฉื่อ (尺) · ชั่วยาม (时辰) · ตำลึง (两) · ก้าว (步) · เหรียญทองแดง (铜钱).
  Spell numbers in Thai words in prose ("ห้าปี", "ร้อยกว่าลี้"), digits for
  levels/chapter numbers.
- Kinship terms follow the Thai side of the family: 爷爷=ปู่, 奶奶=ย่า,
  外公=ตา, 外婆=ยาย, 伯=ลุง, 叔=อา, 姑=อา, 舅=น้า/ลุง, 姨=น้า/ป้า,
  婶=อาสะใภ้.
- Court terms (dynasty system): 皇帝=ฮ่องเต้/จักรพรรดิ · 太子=ไท่จื่อ ·
  王爷=ท่านอ๋อง · 亲王=ชินอ๋อง · 郡主=จวิ้นอ๋อง (see SOURCES.md §1).
- UI labels (buttons/tabs/badges): short (1–2 words), no sentence
  punctuation; `ๆ` for "etc.".
- Prose quality: audit every Thai text against `Tool/kien-thai/`
  (natural Thai, not translationese) — especially the templates.

## Decisions (owner, 2026-12-30)

1. The 567-term `thai` column in `src/docs/glossary.csv` (v2/v2b/v2c)
   is approved as the terminology source.
2. NPC name style: Thai-script transliteration of the Mandarin reading
   (connected, one word) — approved.
3. Scope: full Thai (UI + content + NPC narration) — approved.
4. Name joining for `th`: connected (novel style) — approved; applied
   in `src/i18n/locale_registry.py`.
