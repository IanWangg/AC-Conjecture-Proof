#!/usr/bin/env python3
"""Round 35 closure: compare closure signatures (round35_closure_open --sig) across bounds.
For each pair (small run, large run): classes, components, (class, double coset) pairs, distinct T(2,.) end states;
and the WL-peak test: classes of the large run with WL <= bwl(small) that the small run does not contain
(if such classes exist, chains through frozen relators of larger WL reach new low-WL families: no WL peak reduction).
Usage: python3 round35_closure_sigcmp.py SIG1 SIG2 [SIG3 ...]   (ordered by increasing bounds)"""
import sys

def load(fn):
    d = {'C': [], 'N': [], 'E': {}, 'hdr': ''}
    for ln in open(fn):
        f = ln.split()
        if not f: continue
        if f[0] == '#': d['hdr'] = ln.strip(); continue
        if f[0] == 'C': d['C'].append({'cls': f[2], 'minw': f[3], 'dc2': f[11]})
        elif f[0] == 'N': d['N'].append({'kind': int(f[3]), 'depth': int(f[5]), 'cls': f[6], 's': f[7], 'coset': f[9]})
        elif f[0] == 'E': d['E'][f[1]] = f[2] + ' ' + f[3]
    d['classes'] = set(c['cls'] for c in d['C'])
    d['cc2'] = set((c['cls'], c['dc2']) for c in d['C'])
    h = d['hdr'].split()
    d['bwl'] = int(h[h.index('bwl') + 1]); d['L'] = int(h[h.index('L') + 1])
    return d

sigs = [load(f) for f in sys.argv[1:]]
for fn, d in zip(sys.argv[1:], sigs):
    wl = {}
    for c in d['classes']: wl[len(c)] = wl.get(len(c), 0) + 1
    multi = {}
    for (c, dc) in d['cc2']: multi[c] = multi.get(c, 0) + 1
    print('%s: bwl %d L %d | classes %d (by WL %s) | components %d | (class, double coset) %d, classes with >1 double coset %d | end states %d | max depth %d'
          % (fn.split('/')[-1], d['bwl'], d['L'], len(d['classes']), ' '.join('%d:%d' % kv for kv in sorted(wl.items())), len(d['C']),
             len(d['cc2']), sum(1 for v in multi.values() if v > 1), len(d['E']), max(n['depth'] for n in d['N'])))
for i in range(len(sigs) - 1):
    a, b = sigs[i], sigs[i + 1]
    lowb = set(c for c in b['classes'] if len(c) <= a['bwl'])
    new_low = lowb - a['classes']
    lost = a['classes'] - b['classes']
    endsA = set(k for k in a['E']); endsB = set(k for k in b['E'] if len(k.split('|')[0]) <= a['bwl'])
    # double-coset agreement on common classes
    dA = {}; [dA.setdefault(c, set()).add(dc) for (c, dc) in a['cc2']]
    dB = {}; [dB.setdefault(c, set()).add(dc) for (c, dc) in b['cc2']]
    disagree = [c for c in dA if c in dB and dA[c] != dB[c]]
    print('  %s -> %s: classes of WL <= %d in the larger run: %d, of them new (not in the smaller run): %d; classes lost: %d; end states in families of WL <= %d: %d vs %d (new %d); common classes with different double cosets: %d'
          % (sys.argv[i + 1].split('/')[-1], sys.argv[i + 2].split('/')[-1], a['bwl'], len(lowb), len(new_low), len(lost), a['bwl'], len(endsA), len(endsB), len(endsB - endsA), len(disagree)))
    for c in sorted(new_low, key=lambda w: (len(w), w))[:8]:
        print('     new low class', c, len(c))
