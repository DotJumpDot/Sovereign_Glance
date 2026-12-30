# Thai style (th-TH) — DRAFT for owner approval

Status: **draft 2026-12-30**, written while drafting the glossary. The
`thai` column of `src/docs/glossary.csv` (567 terms) is the single
source for terminology; this page records the rules around it.
**Nothing here is final until the owner approves** — see "Open
decisions" at the bottom.

## 1. Name style (proposed: Thai-script translation-novel style)

| Kind | Rule | Examples |
|---|---|---|
| NPC personal names | Thai-script transliteration of the Mandarin reading | 秦铮 → ฉินเจิง · 逍遥 → เซียวเหยา · 无极 → อู๋จี๋ · 慕容 → มู่หรง · 司马 → ซือหม่า · 凌天 → หลิงเทียน · 青云 → ชิงอวิ๋น |
| Sects, cities, places | translate the type word, transliterate the proper part | 天行健宗 → สำนักเทียนสิงเจี้ยน · 明心剑宗 → สำนักกระบี่หมิงซิน · 连霞山 → ภูเขาเหลียนเซีย · 落魂海 → ทะเลหลัวหุน |
| Techniques, weapons, elixirs, events | meaning in natural Thai, reusing core terms | 五雷正法 → วิชาสายฟ้าทั้งห้า · 破境丹 → โอสถฝ่าขั้น · 玄铁重剑 → กระบี่หนักเหล็กดำ · 五行逆乱 → ธาตุทั้งห้าแปรปรวน |
| Legendary proper nouns | transliterate | 干将莫邪 → กำเจียงและม่อเย่ · 昆仑镜 → กระจกคุนหลุน |

Name joining (backend): `html_lang: th` is not zh/ja/ko, so `given +
last` are space-separated (`uses_space_separated_names`) — e.g.
`ฉิน เจิง`, `ซือหม่า เซียวเหยา`.

## 2. Core terms (excerpt — full list in `src/docs/glossary.csv`)

| Chinese | Thai | English |
|---|---|---|
| 练气 / 筑基 / 金丹 / 元婴 | หลอมลมปราณ / สร้างฐานราก / ก่อแก่นทอง / กำเนิดทารกวิญญาณ | Qi Refinement / Foundation Establishment / Core Formation / Nascent Soul |
| 前期 / 中期 / 后期 | ช่วงต้น / ช่วงกลาง / ช่วงปลาย | Early / Middle / Late Stage |
| 金 木 水 火 土 | ทอง ไม้ น้ำ ไฟ ดิน | Metal Wood Water Fire Earth |
| 冰 风 暗 雷 邪 | น้ำแข็ง ลม ความมืด สายฟ้า มาร | Ice Wind Dark Thunder Evil |
| 金灵根 … 天灵根 | รากวิญญาณทอง … รากวิญญาณสวรรค์ | Metal … Heavenly Spiritual Root |
| 上品 / 中品 / 下品 | ชั้นเลิศ / ชั้นกลาง / ชั้นต่ำ | Superior / Medium / Inferior Grade |
| 普通 / 稀有 / 超稀有 / 传说 | ธรรมดา / หายาก / หายากมาก / ตำนาน | Normal / Rare / Super Rare / Legendary |
| 正 / 中立 / 邪 | ฝ่ายธรรม / เป็นกลาง / ฝ่ายมาร | Righteous / Neutral / Evil |
| 修士 / 修仙 / 修炼 / 仙人 | ผู้บำเพ็ญ / บำเพ็ญเซียน / บำเพ็ญ / เซียน | cultivator / cultivate / cultivation / immortal |
| 灵气 / 境界 / 突破 / 丹田 / 经脉 | ลมปราณ / ขอบเขต / ฝ่าขั้น / ตันเถียน / เส้นลมปราณ | spiritual qi / realm / breakthrough / dantian / meridians |
| 功法 / 法术 / 神通 / 法宝 / 兵器 | วิชาบำเพ็ญ / เวท / อิทธิฤทธิ์ / สมบัติวิเศษ / อาวุธ | technique / spell / divine power / artifact / weapon |
| 丹药 / 灵石 / 灵根 | โอสถ / หินวิญญาณ / รากวิญญาณ | elixir / spirit stone / spiritual root |
| 宗门 / 散修 / 弟子 / 长老 / 掌门 | สำนัก / นักบำเพ็ญอิสระ / ศิษย์ / ผู้อาวุโส / เจ้าสำนัก | sect / rogue cultivator / disciple / elder / sect master |
| 妖兽 / 灵兽 / 妖族 / 魔族 / 魔道 | สัตว์ปีศาจ / สัตว์วิญญาณ / เผ่าปีศาจ / เผ่ามาร / วิถีมาร | monster / spirit beast / demon race / demonic path |
| 天道 / 天劫 / 心魔 / 寿元 / 机缘 / 气运 | วิถีสวรรค์ / เคราะห์สวรรค์ / มารในใจ / อายุขัย / วาสนา / ดวงชะตา | Heaven's Dao / tribulation / heart demon / lifespan / fortune / destiny |
| 秘境 / 洞府 / 凡人 / 闭关 / 渡劫 | ดินแดนลับ / ถ้ำบำเพ็ญ / ปุถุชน / ปิดด่าน / ฝ่าเคราะห์ | secret realm / cave dwelling / mortal / seclusion / cross tribulation |
| 里 / 丈 | ลี้ / จั้ง | li / zhang |

## 3. LLM template policy (the 29 `templates/*.txt`)

The templates decide whether NPCs think and speak Thai. The en-US
versions carry the pattern to mirror. Thai replacements:

- Output-language rule (used where en-US says *"must be fully written
  in natural English… even if … contains Chinese"*):
  > ต้องเขียนผลลัพธ์ทั้งหมดเป็นภาษาไทยธรรมชาติ ห้ามเขียนเป็นภาษาจีน
  > ญี่ปุ่น อังกฤษ หรือภาษาผสมกัน แม้ชื่อสำนัก ข้อมูลโลก หรือบริบท
  > การตัดสินใจจะมีภาษาจีนอยู่ก็ตาม
- Proper-noun rule (where en-US says *"Proper nouns may stay in their
  original form, but the sentence itself must still be natural
  English"*):
  > คำนามเฉพาะอาจคงรูปเดิมได้ แต่ประโยคต้องเป็นภาษาไทยที่เป็นธรรมชาติ
- `.po`-style rules do not apply here — templates are plain text files
  per locale (`static/locales/<locale>/templates/`); a missing file
  falls back to the source language, so all 29 must exist for Thai.
- Length hints written for Chinese characters ("约 30 到 100 字",
  "40 到 90 个中文字符") become Thai word counts (e.g. "ประมาณ 30–100 คำ").

## 4. Register & pronouns (proposed for template translation)

- NPC speech: classic xianxia register — `ข้า` (I), `เจ้า` (you,
  intimate/peer), `ท่าน` (you, respectful), `ผู้นั้น`/`เขา`/`นาง` for
  third person; `สหายเต๋า` for 道友, `รุ่นก่อน` for 前辈, `รุ่นหลัง` for
  晚辈, `พระอาจารย์` for 师尊.
- Narration (`story_*`, events, backstory): third-person literary Thai,
  past/perfect with `ได้…` where natural; xianxia tone, no modern slang.
- UI labels (buttons/tabs/badges): short (1–2 words), no sentence
  punctuation; `ๆ` for "etc."; no space inside compounds.

## Open decisions (owner)

1. Approve (or amend) the 567-term `thai` column in
   `src/docs/glossary.csv` — especially §2 above and the full
   `sect`/`technique`/`event` names.
2. NPC name style: Thai-script transliteration (proposed) vs keeping
   pinyin in Latin script.
3. Scope: full Thai (UI + content + NPC narration, as proposed) vs
   UI-only first.
