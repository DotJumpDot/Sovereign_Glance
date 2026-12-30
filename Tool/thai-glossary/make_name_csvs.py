"""Generate th-TH given_name.csv / last_name.csv from the zh-CN names (pinyin -> Thai).

Usage (from repo root, venv python):
    .venv/Scripts/python.exe -X utf8 Tool/thai-glossary/make_name_csvs.py

Reads  src/static/locales/zh-CN/game_configs/{given_name,last_name}.csv  (Chinese names)
       src/static/locales/en-US/game_configs/{given_name,last_name}.csv (pinyin spelling, used to
       disambiguate polyphones and to keep the non-name columns)
Writes src/static/locales/th-TH/game_configs/{given_name,last_name}.csv
"""
from __future__ import annotations

import csv
import io
import os
import sys

from pypinyin import pinyin, Style

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pinyin_to_thai import syllable_to_thai  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
LOC = os.path.join(ROOT, 'src', 'static', 'locales')

# surname readings that deviate from the char's default reading (char -> toned pinyin)
SURNAME_OVERRIDES = {
    '单': 'shan4', '曾': 'zeng1', '解': 'xie4', '仇': 'qiu2', '区': 'ou1', '查': 'zha1',
    '乐': 'yue4', '朴': 'piao2', '盖': 'ge3', '纪': 'ji3', '任': 'ren2', '华': 'hua4',
    '尉': 'yu4', '缪': 'miao4', '员': 'yun4', '繁': 'po2', '燕': 'yan1', '长': 'zhang3',
    '万': 'mo4', '句': 'gou1', '车': 'ju1', '折': 'she2', '都': 'du1', '召': 'shao4',
    'guan': None,  # placeholder
}
SURNAME_COMPOUND = {
    '万俟': ['mo4', 'qi2'], '尉迟': ['yu4', 'chi2'], '单于': ['chan2', 'yu2'], '长孙': ['zhang3', 'sun1'],
    '令狐': ['ling4', 'hu2'], '宇文': ['yu3', 'wen2'], '皇甫': ['huang2', 'fu3'], '公孙': ['gong1', 'sun1'],
    '申屠': ['shen1', 'tu2'], '太史': ['tai4', 'shi3'], '慕容': ['mu4', 'rong2'], '司徒': ['si1', 'tu2'],
    '司空': ['si1', 'kong1'], '司马': ['si1', 'ma3'], '欧阳': ['ou1', 'yang2'], '诸葛': ['zhu1', 'ge3'],
    '上官': ['shang4', 'guan1'], '东方': ['dong1', 'fang1'], '西门': ['xi1', 'men2'], '南宫': ['nan2', 'gong1'],
    '轩辕': ['xuan1', 'yuan2'], '夏侯': ['xia4', 'hou2'], '呼延': ['hu1', 'yan2'], '端木': ['duan1', 'mu4'],
    '公冶': ['gong1', 'ye3'], '宗政': ['zong1', 'zheng4'], '濮阳': ['pu2', 'yang2'], '淳于': ['chun2', 'yu2'],
}


def toneless(s: str) -> str:
    return ''.join(ch for ch in s.lower() if ch.isalpha())


def char_readings(ch: str) -> list[str]:
    """All TONE3 readings for a char, pypinyin default first, then other heteronyms."""
    out: list[str] = []
    try:
        first = pinyin(ch, style=Style.TONE3, heteronym=False)[0][0]
        out.append(first)
        alter = pinyin(ch, style=Style.TONE3, heteronym=True)[0]
        for a in alter:
            if a not in out:
                out.append(a)
    except Exception:
        pass
    return out


def translate_name(zh_name: str, en_pinyin: str, is_surname: bool) -> tuple[str, str]:
    """Return (thai, status) where status is 'matched' | 'default' | 'fallback'."""
    chars = [c for c in zh_name if c.strip()]
    if not chars:
        return '', 'empty'
    if is_surname and zh_name in SURNAME_COMPOUND:
        syls = list(SURNAME_COMPOUND[zh_name])
        parts = [syllable_to_thai(s) for s in syls]
        if all(parts):
            return ''.join(parts), 'compound'
        return zh_name, 'fallback'
    readings_per_char = []
    for i, c in enumerate(chars):
        if is_surname and i == 0 and c in SURNAME_OVERRIDES and SURNAME_OVERRIDES[c]:
            readings_per_char.append([SURNAME_OVERRIDES[c]] + char_readings(c))
        else:
            readings_per_char.append(char_readings(c))
    target = toneless(en_pinyin)
    # search a combination whose toneless concatenation equals the en-US pinyin
    def dfs(i: int, acc: str) -> list[str] | None:
        if i == len(readings_per_char):
            return [] if toneless(acc) == target else None
        for r in readings_per_char[i]:
            nxt = acc + toneless(r)
            if target.startswith(nxt):
                rest = dfs(i + 1, nxt)
                if rest is not None:
                    return [r] + rest
        return None
    combo = dfs(0, '') if target else None
    status = 'matched'
    if combo is None:
        combo = [rs[0] for rs in readings_per_char]
        status = 'default'
    parts = [syllable_to_thai(s) for s in combo]
    if any(p is None for p in parts):
        return zh_name, 'fallback'
    return ''.join(parts), status


def process(kind: str, is_surname: bool) -> None:
    fname = f'{kind}_name.csv'
    zh_path = os.path.join(LOC, 'zh-CN', 'game_configs', fname)
    en_path = os.path.join(LOC, 'en-US', 'game_configs', fname)
    th_path = os.path.join(LOC, 'th-TH', 'game_configs', fname)
    zh = list(csv.reader(io.open(zh_path, encoding='utf-8', newline='')))
    en = list(csv.reader(io.open(en_path, encoding='utf-8', newline='')))
    assert len(zh) == len(en), (len(zh), len(en))
    # header rows: copy the en-US two header lines verbatim
    out_lines = [en[0], en[1]]
    stats = {'matched': 0, 'default': 0, 'fallback': 0, 'compound': 0, 'empty': 0}
    issues = []
    for i in range(2, len(zh)):
        zrow, erow = zh[i], en[i]
        if not zrow or not any(c.strip() for c in zrow):
            continue
        zh_name = zrow[0].strip()
        en_name = erow[0].strip()
        th, status = translate_name(zh_name, en_name, is_surname)
        stats[status] = stats.get(status, 0) + 1
        if status == 'fallback':
            issues.append((zh_name, en_name, th))
        row = [th] + erow[1:]
        out_lines.append(row)
    with io.open(th_path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerows(out_lines)
    print(f'{fname}: rows={len(out_lines) - 2} stats={stats}')
    if issues:
        print('  fallbacks:', issues[:15])
    # samples
    for i in (2, 3, 10, 100, 500, len(zh) - 1):
        if i < len(zh):
            print('   ', zh[i][0], '->', out_lines[i - 2 + 2][0] if i - 2 + 2 < len(out_lines) else '?', f'(en: {en[i][0]})')


if __name__ == '__main__':
    process('given', is_surname=False)
    process('last', is_surname=True)
