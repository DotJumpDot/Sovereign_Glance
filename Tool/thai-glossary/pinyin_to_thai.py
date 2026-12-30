"""Pinyin -> Thai transliteration for NPC names (pongcool rules, summarized in Docs/thai/NAME-TRANSLITERATION.md).

Usage:
    from pinyin_to_thai import syllable_to_thai, word_to_thai
    syllable_to_thai('han2') -> 'หาน'
    word_to_thai(['han2','li4']) -> 'หานลี่'

Rules implemented: initials (mid / low + high twin), finals, tone marks by
consonant class, y/w syllable table (incl. the wang -> หวัง/วัง exception),
tone mark placement (on the 2nd letter of ห นำ; after the vowel for อี/อื/อิ/อุ/อู/อวี),
음절 assembly: [leading vowel เ/แ/โ/ไ] + initial + [above/below vowel] + [tone] + [tail].
"""
from __future__ import annotations

# initial -> (base, high_twin_or_None, is_mid)
INITIALS = {
    'b': ('ป', None, True), 'p': ('พ', 'ผ', False), 'm': ('ม', 'หม', False),
    'f': ('ฟ', 'ฝ', False), 'd': ('ต', None, True), 't': ('ท', 'ถ', False),
    'n': ('น', 'หน', False), 'l': ('ล', 'หล', False), 'g': ('ก', None, True),
    'k': ('ค', 'ข', False), 'h': ('ฮ', 'ห', False),
    'j': ('จ', None, True), 'q': ('ช', 'ฉ', False), 'x': ('ซ', 'ส', False),
    'zh': ('จ', None, True), 'ch': ('ช', 'ฉ', False), 'sh': ('ซ', 'ส', False),
    'r': ('ร', 'หร', False), 'z': ('จ', None, True), 'c': ('ช', 'ฉ', False),
    's': ('ซ', 'ส', False), '': ('อ', None, True),
}

# final -> (lead, mid, tail); assembly: lead + init + mid + tone + tail
FINALS = {
    'a': ('', '', 'า'), 'o': ('', '', 'อ'), 'e': ('เ', '', 'อ'),
    'ai': ('ไ', '', ''), 'ei': ('เ', '', 'ย'), 'ao': ('เ', '', 'า'), 'ou': ('โ', '', 'ว'),
    'an': ('', '', 'าน'), 'en': ('เ', 'ิ', 'น'), 'ang': ('', '', 'าง'),
    'eng': ('เ', 'ิ', 'ง'), 'ong': ('', '', 'ง'), 'er': ('เ', '', 'อร์'),
    'i_z': ('', 'ื', 'อ'),  # i after z c s zh ch sh r
    'i': ('', 'ี', ''),
    'ia': ('เ', 'ี', 'ย'), 'ie': ('เ', 'ี', 'ย'), 'iao': ('เ', 'ี', 'ยว'), 'iu': ('', 'ิ', 'ว'),
    'ian': ('เ', 'ี', 'ยน'), 'in': ('', 'ิ', 'น'), 'iang': ('เ', 'ี', 'ยง'),
    'ing': ('', 'ิ', 'ง'), 'iong': ('', 'ฺย', 'ง'),
    'u': ('', 'ู', ''), 'ua': ('', 'ว', 'า'), 'uo': ('', 'ั', 'ว'), 'uai': ('ไ', '', 'ว'),
    'ui': ('', 'ุ', 'ย'), 'uan': ('', 'ว', 'น'), 'un': ('', 'ุ', 'น'), 'uang': ('', 'ว', 'ง'),
    'v': ('', 'ี', 'ว์'), 've': ('เ', 'วี', 'ย'),
    # after j/q/x (u written, pronounced ü)
    'j_u': ('', 'วี', ''), 'j_ue': ('เ', 'วี', 'ย'), 'j_uan': ('เ', 'วี', 'ยน'), 'j_un': ('', 'วิ', 'น'),
}

# y / w syllables: (lead, consonant, mid, tail, class)  class: 'mid' (อ) or 'low' (ย/ว)
YW = {
    'yi': ('', 'อ', 'ี', '', 'mid'), 'yin': ('', 'อ', 'ิ', 'น', 'mid'), 'ying': ('', 'อ', 'ิ', 'ง', 'mid'),
    'wu': ('', 'อ', 'ู', '', 'mid'), 'yu': ('', 'อ', 'วี', '', 'mid'),
    'yue': ('เ', 'ย', '', 'ว', 'low'), 'yuan': ('', 'ย', '', 'วน', 'low'), 'yun': ('', 'ย', 'ุ', 'น', 'low'),
    'ya': ('', 'ย', '', 'า', 'low'), 'yan': ('เ', 'ย', 'ี', 'ยน', 'low'), 'yang': ('', 'ย', '', 'าง', 'low'),
    'ye': ('เ', 'ย', '', '', 'low'), 'yao': ('เ', 'ย', '', 'า', 'low'), 'you': ('โ', 'ย', '', 'ว', 'low'),
    'yong': ('', 'ย', '', 'ง', 'low'),
    'wa': ('', 'ว', '', 'า', 'low'), 'wo': ('', 'ว', '', 'อ', 'low'), 'wai': ('ไ', 'ว', '', '', 'low'),
    'wei': ('เ', 'ว', '', 'ย', 'low'), 'wan': ('', 'ว', '', 'าน', 'low'), 'wen': ('เ', 'ว', 'ิ', 'น', 'low'),
    'weng': ('เ', 'ว', 'ิ', 'ง', 'low'), 'wang': ('', 'ว', 'ั', 'ง', 'low'),
}

TONES = {'1': '', '2': '๋', '3': '่', '4': '้', '5': '', '0': ''}


def _assemble(lead: str, base: str, twin: str | None, is_mid: bool, mid: str, tail: str, tone: int) -> str:
    if is_mid:
        return lead + base + mid + (TONES[str(tone)] if tone in (2, 3, 4) else '') + tail
    if tone == 2:
        return lead + twin + mid + tail
    if tone == 3:
        return lead + twin + mid + '่' + tail
    if tone == 4:
        return lead + base + mid + '่' + tail
    return lead + base + mid + tail


def syllable_to_thai(syl: str) -> str | None:
    """Convert one TONE3 pinyin syllable like 'zhang1' or 'lv4' to Thai (None if unknown)."""
    syl = syl.strip().lower()
    tone = 5
    if syl and syl[-1].isdigit():
        tone = int(syl[-1])
        syl = syl[:-1]
    if not syl:
        return ''

    if syl in YW:
        lead, cons, mid, tail, cls = YW[syl]
        twin = 'ห' + cons if cls == 'low' else None
        return _assemble(lead, cons, twin, cls == 'mid', mid, tail, tone)

    if syl.startswith('zh') or syl.startswith('ch') or syl.startswith('sh'):
        ini, fin = syl[:2], syl[2:]
    elif syl[0] in 'bpmfdtnlgkhjqxrzcs':
        ini, fin = syl[:1], syl[1:]
    else:
        ini, fin = '', syl

    base, twin, is_mid = INITIALS[ini]

    # finals after j/q/x: u is ü
    if ini in ('j', 'q', 'x') and fin in ('u', 'ue', 'uan', 'un'):
        lead, mid, tail = FINALS['j_' + fin]
        return _assemble(lead, base, twin, is_mid, mid, tail, tone)

    fkey = fin
    if fin == 'i' and ini in ('z', 'c', 's', 'zh', 'ch', 'sh', 'r'):
        fkey = 'i_z'
    if fin == 'v' or fin == 've':
        fkey = fin
    spec = FINALS.get(fkey)
    if spec is None:
        return None
    lead, mid, tail = spec
    return _assemble(lead, base, twin, is_mid, mid, tail, tone)


def word_to_thai(syllables: list[str]) -> str:
    out = []
    for s in syllables:
        t = syllable_to_thai(s)
        if t is None:
            return ''.join(syllables)  # fall back to raw pinyin (caller can flag)
        out.append(t)
    return ''.join(out)


if __name__ == '__main__':
    cases = {
        'tong1': 'ทง', 'tong2': 'ถง', 'tong3': 'ถ่ง', 'tong4': 'ท่ง',
        'ji1': 'จี', 'dong1': 'ตง', 'ge1': 'เกอ',
        'sang1': 'ซาง', 'chang1': 'ชาง',
        'da2': 'ต๋า', 'dao4': 'เต้า', 'bo2': 'ป๋อ',
        'wang2': 'หวัง', 'rong2': 'หรง', 'ping2': 'ผิง', 'fu2': 'ฝู', 'tian2': 'เถียน',
        'ji3': 'จี่', 'bei3': 'เป่ย', 'jiu3': 'จิ่ว',
        'hai3': 'ไห่', 'nv3': 'หนี่ว์', 'xiao3': 'เสี่ยว', 'li3': 'หลี่',
        'zhong4': 'จ้ง', 'zhou4': 'โจ้ว', 'deng4': 'เติ้ง',
        'tai4': 'ไท่', 'shang4': 'ซ่าง', 'hu4': 'ฮู่', 'lu4': 'ลู่',
        'han2': 'หาน', 'li3': 'หลี่', 'zhang1': 'จาง', 'tie3': 'เถี่ย',
        'xiao1': 'เซียว', 'yan2': 'เหยียน', 'ye4': 'เย่', 'fan2': 'ฝาน',
        'lin2': 'หลิน', 'dong4': 'ต้ง', 'mu4': 'มู่', 'chen2': 'เฉิน',
        'shi2': 'สือ', 'hao4': 'เฮ่า',
        'yao2': 'เหยา', 'wu2': 'อู๋', 'ji2': 'จี๋', 'san1': 'ซาน', 'tang2': 'ถาง',
    }
    bad = []
    for k, want in cases.items():
        got = syllable_to_thai(k)
        if got != want:
            bad.append((k, want, got))
    print('pongcool self-test:', 'ALL OK' if not bad else bad)
    for w, want in [('han2 li4', 'หานลี่'), ('zhang1 tie3', 'จางเถี่ย'), ('xiao1 yan2', 'เซียวเหยียน'),
                    ('ye4 fan2', 'เย่ฝาน'), ('lin2 dong4', 'หลินต้ง'), ('mu4 chen2', 'มู่เฉิน'),
                    ('shi2 hao4', 'สือเฮ่า'), ('wang2 lin2', 'หวังหลิน'), ('chen2 ping2 an1', 'เฉินผิงอาน'),
                    ('zhang1 xiao3 fan2', 'จางเสี่ยวฝาน'), ('tang2 san1', 'ถางซาน'),
                    ('qin2 zheng1', 'ฉินเจิง'), ('xiao1 yao2', 'เซียวเหยา'), ('wu2 ji2', 'อู๋จี๋'),
                    ('si1 ma3', 'ซือหม่า'), ('mu4 rong2', 'มู่หรง'), ('ling2 tian1', 'หลิงเทียน'),
                    ('qing1 yun2', 'ชิงหยุน')]:
        got = word_to_thai(w.split())
        print(f'{w:20s} {got:14s} {"OK" if got == want else "!= " + want}')
