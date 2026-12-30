# Mandarin → Thai name transliteration

Rules for writing Chinese names in Thai script so that the same syllable
is spelled the same way everywhere. Summarized (own words) from
[pongcool/chinese-thai-transliteration](https://github.com/pongcool/chinese-thai-transliteration)
(`TRANSLITERATION.md` — no license, so read-and-summarize, not copied).
That repo also has Hokkien and Teochew tables for period-style naming.

## Procedure

1. Look the name up in a reading source (moedict → zdic → Wiktionary)
   — for whole words first, then per character. Watch polyphones:
   `哪吒 né` (not nǎ), `長 cháng/zhǎng`, `重 chóng/zhòng`, `樂 lè/yuè`,
   surnames `單 Shàn`, `曾 Zēng`, `解 Xiè`, `仇 Qiú`.
2. Map initial + final + tone with the tables below.
3. Write the name connected, with no spaces, including any transliterated
   title: 諸葛亮 → จูเก่อเลี่ยง.
4. Same syllable → same spelling, whole work.

## Initials

| pinyin | Thai | high twin (used for tones 2–3) | class |
|---|---|---|---|
| b | ป | — | mid |
| p | พ | ผ | low |
| m | ม | หม | low |
| f | ฟ | ฝ | low |
| d | ต | — | mid |
| t | ท | ถ | low |
| n | น | หน | low |
| l | ล | หล | low |
| g | ก | — | mid |
| k | ค | ข | low |
| h | ฮ | ห | low |
| j / zh / z | จ | — | mid |
| q / ch / c | ช | ฉ | low |
| x / sh / s | ซ | ส | low |
| r | ร | หร | low |
| y | ย | หย | low (except y/w syllables below → อ) |
| w | ว | หว | low (except wu → อู) |
| (none) | อ | — | mid |

## Tones

| Mandarin tone | mid-class initial | low-class initial |
|---|---|---|
| 1 (ā) and neutral | no mark: จี, ตง, เกอ | no mark: ซาง, ทง, ชาง |
| 2 (á) | ไม้จัตวา ๋: ต๋า, เต๋อ, ป๋อ | high twin, no mark: หวัง, หรง, ผิง, ฝู, เถียน |
| 3 (ǎ) | ไม้เอก ่: จี่, เป่ย, จิ่ว | high twin + ่: ไห่, หนี่ว์, เสี่ยว, หลี่ |
| 4 (à) | ไม้โท ้: จ้ง, โจ้ว, เติ้ง | low initial + ่: ไท่, ซ่าง, ฮู่, ลู่ |

All four tones: `tōng ทง · tóng ถง · tǒng ถ่ง · tòng ท่ง`

## Finals (spelling)

| pinyin | Thai | example |
|---|---|---|
| a / o / e | -า / -อ / เ-อ | ต๋า · ป๋อ · เกอ |
| ai / ei / ao / ou | ไ- · เ-ย · เ-า · โ-ว | ไท่ · เฟย · เต้า · โจว |
| an / en / ang / eng / ong | -าน · เ-ิน · -าง · เ-ิง · -ง | กาน · เซิน · จาง · เฉิง · ทง |
| er | เ-อร์ | เอ้อร์ |
| i after z c s zh ch sh r | -ือ | จื่อ, ซือ, ฉือ |
| i after other initials | -ี | จี, หลี่ |
| ia / ie, iao, iu | เ-ีย · เ-ียว · -ิว | เจีย · เซียว · หลิว |
| ian / in / iang / ing / iong | เ-ียน · -ิน · เ-ียง · -ิง · -ฺยง | เทียน · หลิน · เซี่ยง · หลิง · สฺยง |
| u / ua / uo / uai / ui / uan / un / uang | -ู · -วา · -ัว · ไ-ว · -ุย · -วน · -ุน · -วง | ฝู · ฮว่า · หลัว · กุย · ต้วน · ซุน · หวง |
| ü after n l; ue after j q x | -ีว์ · เ-วีย | หนี่ว์ · เลวี่ย |
| u after j q x (ü); uan / un after j q x | -วี · เ-วียน · -วิน | จวี้ · เซวียน · จวิน |

## y and w syllables

| pinyin | tone 1 | other tones |
|---|---|---|
| yi / yin / ying | อี / อิน / อิง | อี๋, อิ่น, อิ้ง |
| wu | อู | อู๋, อู่, อู้ |
| yu | อวี | อวี๋, อวี่, อวี้ |
| ya / yan / yang | ยา / เยียน / ยาง | หยา, เหยียน, หยาง |
| ye / yao / you | เย / เยา / โยว | เหย่, เหยา, โหยว |
| yong | ยง | หยง |
| yue / yuan / yun | เยว / ยวน / ยุน | เยว่, หยวน, หยุน |
| wa / wo / wai | วา / วอ / ไว | หวา, หว่อ, ไหว |
| wei / wan / wen | เวย / วาน / เวิน | เหวย, หวาน, เหวิน |
| wang | วัง | หวัง, หวั่ง, วั่ง |
| weng | เวิง | เหวิง |

## Tone-mark placement

- On the initial; with ห นำ, on the second letter (`หนี่ว์`, `เหล่า`).
- For อวี / เ-วีย the mark sits on ว (`อวี้`, `เลวี่ย`).
- No "sound it out in Thai" marks — follow the table only.

## Transliterate vs translate

- **Transliterate** the name part; **translate** the type word:
  山 เขา · 關 ด่าน · 島 เกาะ · 洞 ถ้ำ · 宮 วัง/วิหาร · 臺/樓 หอ ·
  江/河/水 (rivers) แม่น้ำ.
- Names/titles that are part of a cultivator's or deity's name
  (真人 真君 天尊 道人 聖母 教主 子) transliterate together with the name.
- Address terms (娘娘 夫人 公子), offices, and role words (童子) translate.
- Religious rank translate + name transliterate: 文殊菩薩 →
  พระโพธิสัตว์เหวินซู.
- Items, formations, techniques: translate the meaning; transliterate
  the proper part inside.

## Established exceptions / legacy forms

| word | familiar Thai (Teochew/Hokkien-era) | rule form (Mandarin) |
|---|---|---|
| 哪吒 | นาจา | เหนอจา |
| 孫悟空 | ซุนหงอคง | ซุนอู้คง |
| 關羽 | กวนอู | กวนอวี่ |
| 北京 | ปักกิ่ง | เป่ยจิง |
| 王 / 望 / 汪 (wang syllables) | **หวัง / วัง…** (adopted exception) | — |

Policy for a modern translated novel: use the Mandarin rule form;
use old forms only as an explicit, recorded exception.

## Worked examples (checks against our glossary)

| Chinese | pinyin | Thai | why |
|---|---|---|---|
| 秦铮 | Qín Zhēng | ฉินเจิง | q low → ฉ (tone 2 twin), zh mid → จ, tone 1 |
| 逍遥 | Xiāoyáo | เซียวเหยา | x → ซ, iao → เ-ียว; yao tone 2 → เหยา |
| 无极 | Wújí | อู๋จี๋ | wu tone 2 → อู๋; ji tone 2 mid → จี๋ |
| 慕容 | Mùróng | มู่หรง | mu tone 4 low → มู่; rong tone 2 → หรง |
| 司马 | Sīmǎ | ซือหม่า | i after s → ือ; ma tone 3 low → หม่า |
| 凌天 | Língtiān | หลิงเทียน | ling tone 2 low → หลิง; tian tone 1 → เทียน |
| 李 / 張 | Lǐ / Zhāng | หลี่ / จาง | classic examples in novel-translator's rule string |
| 諸葛亮 | Zhūgě Liàng | จูเก่อเลี่ยง | pongcool example |
| 青云 | Qīngyún | ชิงหยุน | qing → ชิง; yun tone 2 → หยุน (NOT อวิ๋น) |

## Attested protagonist spellings (R3, real Thai editions / Google snippets)

| Chinese | pinyin | attested Thai | where |
|---|---|---|---|
| 韩立 | Hán Lì | **หานลี่** | Sanook คัมภีร์วิถีเซียน ch 1 (licensed) |
| 张铁 | Zhāng Tiě | **จางเถี่ย** | Sanook ch 5 |
| 厉飞雨 | Lì Fēiyǔ | **ลี่เฟยอวี่** | Sanook ch 21 |
| 萧炎 | Xiāo Yán | **เซียวเหยียน** | OpenReader / InkRealm / KaweBook / Pantip |
| 叶凡 | Yè Fán | **เย่ฟาน** | ThaiNovel อำพรางสวรรค์ ch 89 |
| 林动 | Lín Dòng | **หลินต้ง** (var. หลินตง) | ReadRealm / Pantip |
| 牧尘 | Mù Chén | **มู่เฉิน** | Monomax / Fandom TH |
| 石昊 | Shí Hào | **สือฮ่าว** (var. สือฮ้าว) | OpenReader / MyNovel |
| 王林 | Wáng Lín | **หวังหลิน** | REEEED / Pantip / ReadAWrite |
| 陈平安 | Chén Píng'ān | **เฉินผิงอัน** | YouTube "จักรวาลนิยาย" |
| 张小凡 | Zhāng Xiǎofán | **จางเสี่ยวฝาน** (var. จางเสียวฝาน) | Facebook / ReadAWrite |
| 唐三 | Táng Sān | **ถังซาน** | mebmarket / KaweBook |

Rules confirmed by these (R3 §8): Mandarin per Royal Society guideline
(no Cantonese wuxia readings for new xianxia names); **a full personal
name is one Thai word — surname first, no space**; tone marks follow the
official mapping but attested exceptions win; address = Thai title +
name (ศิษย์พี่หาน, ผู้อาวุโสจาง, ท่านหมอม่อ).
