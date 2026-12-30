"""Validate the th-TH locale against en-US (structure, placeholders, leaks, leftovers).

Run (venv python, from anywhere):
    .venv/Scripts/python.exe -X utf8 Tool/thai-glossary/validate_locale.py
Exit 0 = all checks pass; exit 1 = problems listed. Also prints per-area
translation progress (how many th strings still equal en-US).
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOC = os.path.join(ROOT, 'src', 'static', 'locales')
WEB = os.path.join(ROOT, 'src', 'web', 'src', 'locales')

CJK = re.compile(r'[\u4e00-\u9fff\u3400-\u4dbf]')
PH_RE = re.compile(r'\{[A-Za-z_][A-Za-z0-9_]*\}|%[sd]|\[[a-z_]+\]')
THAI = re.compile(r'[\u0e00-\u0e7f]')

try:
    import polib
except Exception as e:  # pragma: no cover
    print('polib missing:', e)
    sys.exit(1)


def ph_set(s: str):
    return sorted(PH_RE.findall(s or ''))


def check_po(sub: str, exact_msgid: bool = True):
    """Both modules/ and game_configs_modules/ use the key as msgid, text as msgstr.
    Placeholders are checked en-US msgstr vs th-TH msgstr."""
    problems = []
    same = 0
    total = 0
    en_dir = os.path.join(LOC, 'en-US', sub)
    th_dir = os.path.join(LOC, 'th-TH', sub)
    for fn in sorted(os.listdir(en_dir)):
        if not fn.endswith('.po'):
            continue
        en = polib.pofile(os.path.join(en_dir, fn))
        th_path = os.path.join(th_dir, fn)
        if not os.path.exists(th_path):
            problems.append(f'{sub}/{fn}: missing in th-TH')
            continue
        th = polib.pofile(th_path)
        en_entries = [e for e in en if e.msgid]
        th_entries = [e for e in th if e.msgid]
        if exact_msgid and [e.msgid for e in en_entries] != [e.msgid for e in th_entries]:
            problems.append(f'{sub}/{fn}: msgid list differs from en-US')
            continue
        for e_en, e_th in zip(en_entries, th_entries):
            total += 1
            if not e_th.msgstr.strip():
                problems.append(f'{sub}/{fn}: empty msgstr for {e_th.msgid[:60]!r}')
                continue
            if CJK.search(e_th.msgstr):
                problems.append(f'{sub}/{fn}: CJK in msgstr for {e_th.msgid[:50]!r}')
            if ph_set(e_en.msgstr) != ph_set(e_th.msgstr):
                problems.append(f'{sub}/{fn}: placeholder mismatch {e_th.msgid[:60]!r} en={ph_set(e_en.msgstr)} th={ph_set(e_th.msgstr)}')
            if e_th.msgstr.strip() == e_en.msgstr.strip():
                same += 1
    return problems, total, same


def check_web():
    problems = []
    same = 0
    total = 0
    en_dir = os.path.join(WEB, 'en-US')
    th_dir = os.path.join(WEB, 'th-TH')
    for fn in sorted(os.listdir(en_dir)):
        if not fn.endswith('.json'):
            continue
        en = json.load(io.open(os.path.join(en_dir, fn), encoding='utf-8'))
        th = json.load(io.open(os.path.join(th_dir, fn), encoding='utf-8'))

        def walk(a, b, path):
            nonlocal same, total
            if isinstance(a, dict):
                if not isinstance(b, dict):
                    problems.append(f'web/{fn}: type mismatch at {path}')
                    return
                if set(a.keys()) != set(b.keys()):
                    problems.append(f'web/{fn}: key set differs at {path}: missing {sorted(set(a)-set(b))[:5]} extra {sorted(set(b)-set(a))[:5]}')
                    return
                for k in a:
                    walk(a[k], b[k], f'{path}.{k}')
            elif isinstance(a, list):
                if not isinstance(b, list) or len(a) != len(b):
                    problems.append(f'web/{fn}: list length differs at {path}')
                    return
                for i, (x, y) in enumerate(zip(a, b)):
                    walk(x, y, f'{path}[{i}]')
            else:
                total += 1
                if not isinstance(b, str):
                    problems.append(f'web/{fn}: non-string at {path}')
                    return
                if CJK.search(b):
                    problems.append(f'web/{fn}: CJK at {path}')
                if ph_set(str(a)) != ph_set(b):
                    problems.append(f'web/{fn}: placeholder mismatch at {path}')
                if b.strip() == str(a).strip():
                    same += 1
        walk(en, th, '')
    return problems, total, same


def check_templates():
    problems = []
    same = 0
    total = 0
    en_dir = os.path.join(LOC, 'en-US', 'templates')
    th_dir = os.path.join(LOC, 'th-TH', 'templates')
    for fn in sorted(os.listdir(en_dir)):
        if not fn.endswith('.txt'):
            continue
        en = io.open(os.path.join(en_dir, fn), encoding='utf-8').read()
        th = io.open(os.path.join(th_dir, fn), encoding='utf-8').read()
        total += 1
        if not THAI.search(th):
            problems.append(f'template/{fn}: no Thai characters')
        if CJK.search(th):
            problems.append(f'template/{fn}: CJK characters present')
        if ph_set(en) != ph_set(th):
            problems.append(f'template/{fn}: placeholder mismatch en={ph_set(en)} th={ph_set(th)}')
        if en.count('{{') != th.count('{{'):
            problems.append(f'template/{fn}: {{{{ count differs ({en.count("{{")} vs {th.count("{{")})')
        if en.strip() == th.strip():
            same += 1
    return problems, total, same


def check_secrets():
    problems = []
    for fn, text_cols in (('world_secret.csv', (1, 2)), ('world_secret_fragment.csv', (3, 4))):
        en = list(csv.reader(io.open(os.path.join(LOC, 'en-US', 'game_configs', fn), encoding='utf-8')))
        th = list(csv.reader(io.open(os.path.join(LOC, 'th-TH', 'game_configs', fn), encoding='utf-8')))
        if len(en) != len(th):
            problems.append(f'{fn}: row count {len(en)} vs {len(th)}')
            continue
        for i, (a, b) in enumerate(zip(en, th)):
            if len(a) != len(b):
                problems.append(f'{fn}: col count row {i}')
                continue
            for c in text_cols:
                if i >= 2 and c < len(b):
                    if CJK.search(b[c]):
                        problems.append(f'{fn}: CJK row {i} col {c}')
        # ids unchanged
        for i in range(2, len(en)):
            if en[i][0] != th[i][0]:
                problems.append(f'{fn}: id changed row {i}')
    return problems


def main():
    ok = True
    for sub in ('modules', 'game_configs_modules'):
        probs, total, same = check_po(sub)
        print(f'{sub}: {total} entries, identical-to-en-US: {same} (untranslated)')
        if probs:
            ok = False
            print(f'  PROBLEMS ({len(probs)}):')
            for p in probs[:40]:
                print('   ', p)
    probs, total, same = check_web()
    print(f'web json: {total} strings, identical-to-en-US: {same}')
    if probs:
        ok = False
        print(f'  PROBLEMS ({len(probs)}):')
        for p in probs[:40]:
            print('   ', p)
    probs, total, same = check_templates()
    print(f'templates: {total} files, identical: {same}')
    if probs:
        ok = False
        print(f'  PROBLEMS ({len(probs)}):')
        for p in probs[:40]:
            print('   ', p)
    probs = check_secrets()
    print(f'world_secret csv: {"OK" if not probs else str(len(probs)) + " problems"}')
    for p in probs[:20]:
        print('   ', p)
    if probs:
        ok = False
    print('RESULT:', 'OK' if ok else 'FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
