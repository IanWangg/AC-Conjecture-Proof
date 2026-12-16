#!/usr/bin/env python3
"""Round 48, track en: compare reruns of E(n) closures (guarded engine) with the stored runs (research/round-48-en.md §1).
usage: python3 round48_en_cmp.py LIST SC   (LIST lines as for round48_en_rerun.sh; reruns in SC/rerun/<label>/runs)
       python3 round48_en_cmp.py --pair STORED_LOG RERUN_LOG [STORED_CLS RERUN_CLS]"""
import sys, re, os
def summ(path):
    d = {}
    if not os.path.exists(path): return None
    txt = open(path, errors='replace').read()
    m = re.search(r'^# nodes (\d+) .*?classes (\d+)', txt, re.M); d['nodes'], d['classes'] = (int(m.group(1)), int(m.group(2))) if m else (None, None)
    m = re.search(r'T\(2,P\) end states: reflection in D (\d+), OUTSIDE D (\d+);.*?frame coincidences outside D (\d+)', txt)
    d['endD'], d['endOut'], d['coinc'] = (int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else (None, None, None)
    m = re.search(r'family test \(cap \d+, budget \d+\): classes \d+ .*?triples (\d+), with g outside D (\d+): connected \(FAMESC\) (\d+), not connected \(FAMOPEN\) (\d+)', txt)
    d['tri'], d['triOut'], d['famesc'], d['famopen'] = tuple(int(x) for x in m.groups()) if m else (None,) * 4
    m = re.search(r'torus-key coincidences outside D (\d+)', txt); d['tkc'] = int(m.group(1)) if m else None
    m = re.search(r'seed frame coincidences outside D (\d+)', txt); d['seedc'] = int(m.group(1)) if m else None
    d['esc'] = len(re.findall(r'^(ESCAPE|HUBESC|FAMESC) ', txt, re.M))
    m = re.findall(r'^EXIT (\d+)', txt, re.M); d['exit'] = m[-1] if m else None
    m = re.search(r'Round 48 guard: exact torus family start words longer than 60 letters \(processed unpacked\): (\d+)', txt); d['long'] = int(m.group(1)) if m else None
    return d
def classes(path):
    if not os.path.exists(path): return None
    return set(l.split()[0] for l in open(path) if l.strip())
if sys.argv[1] == '--pair':   # python3 round48_en_cmp.py --pair STORED_LOG RERUN_LOG [STORED_CLS RERUN_CLS]
    keys = ['nodes', 'classes', 'endD', 'endOut', 'coinc', 'tri', 'triOut', 'famesc', 'famopen', 'tkc', 'seedc', 'esc']
    a, b = summ(sys.argv[2]), summ(sys.argv[3])
    print('stored:', ' '.join(f"{k}={a[k]}" for k in keys)); print('rerun: ', ' '.join(f"{k}={b[k]}" for k in keys), 'long starts', b['long'])
    if len(sys.argv) > 5:
        ca, cb = classes(sys.argv[4]), classes(sys.argv[5]); print(f"class set: +{len(cb - ca)} -{len(ca - cb)} new {sorted(cb - ca)[:3]} missing {sorted(ca - cb)[:3]}")
    sys.exit(0)
SC = sys.argv[2]
print("label | stored: nodes classes endsD/out coinc triples/out FAMESC/FAMOPEN | rerun: same | class set: +new -missing | long starts | exit")
for line in open(sys.argv[1]):
    p = line.split()
    if not p: continue
    label, n, mode, tag, WL, L, seeds, orig = p[:8]
    T = '' if tag == '-' else tag
    base = f"en{n}_{mode}{T}"
    new = os.path.join(SC, 'rerun', label, 'runs', f'run_{base}.txt')
    a, b = summ(orig), summ(new)
    ca = classes(os.path.join(os.path.dirname(orig), f'cls_{base}.txt')); cb = classes(os.path.join(SC, 'rerun', label, 'runs', f'cls_{base}.txt'))
    if b is None: print(label, '| rerun missing'); continue
    keys = ['nodes', 'classes', 'endD', 'endOut', 'coinc', 'tri', 'triOut', 'famesc', 'famopen', 'tkc', 'seedc', 'esc']
    fa = ' '.join(str(a[k]) for k in keys) if a else 'NA'
    same = all(a and a[k] == b[k] for k in keys)
    fb = 'same' if same else ' '.join(str(b[k]) for k in keys)
    if ca is not None and cb is not None:
        cs = f"+{len(cb - ca)} -{len(ca - cb)}" + (f" new {sorted(cb - ca)[:3]} missing {sorted(ca - cb)[:3]}" if (cb - ca or ca - cb) else '')
    else: cs = 'no cls'
    print(f"{label} | {fa} | {fb} | {cs} | {b['long']} | {a['exit'] if a else None}->{b['exit']}")
