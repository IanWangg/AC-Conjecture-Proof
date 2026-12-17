#!/usr/bin/env python3
"""round56_thick_s3slides.py -- Round 56, track thick.  Written for this round.

Summary of the level slides of doubly minimal (DM) S^3 diagrams (research/round-56-thick.md section 1), read from the
output of experiments/round54_thick_slide.py (which realises every level Whitehead move of a DM diagram as an alpha
handle slide, Lemma S' of Round 54, and computes the slid diagram's dual reading and DM verdict).

Per DM reading: the relator lengths, the "single-letter" relators (a generator occurring exactly once: a cancelling
pair alpha_g, beta_i meeting once), the number of DM diagrams and level slides, the verdicts of the slid diagrams
(CUTVERTEX = wave, REDUCING_CUT = Lemma D curve, DM), and for every slid diagram with a reducing cut the list of
length-reducing Whitehead automorphisms of its dual reading, classified by (beta curve replaced, beta curves slid
over).  "M1" counts the slid diagrams with a reducing beta-slide over a beta curve whose relator has a single letter
(mechanism M1 of the report).  Whitehead automorphisms: own enumeration (round56_thick_dmverify.py).

Usage: python3 -I -B round56_thick_s3slides.py SLIDE_OUTPUT [...]
"""
import importlib.util
import os
import sys
from collections import Counter, defaultdict

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('dv', os.path.join(here, 'round56_thick_dmverify.py'))
dv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dv)


def autos_with_meta():
    gens = ['x', 'y', 'z']
    L = gens + [g.upper() for g in gens]
    out = []
    for a in L:
        rest = [c for c in L if c.lower() != a.lower()]
        for mask in range(1, 1 << len(rest)):
            A = {rest[i] for i in range(len(rest)) if mask >> i & 1}
            m = {}
            for g in gens:
                if g == a.lower():
                    m[g] = g
                    continue
                img = g
                if g in A:
                    img = img + a
                if g.upper() in A:
                    img = dv.inv_letter(a) + img
                m[g] = img
            for g in gens:
                m[g.upper()] = dv.inv_word(m[g])
            out.append((a, frozenset(A), m))
    return out


AUT = autos_with_meta()


def singles(R):
    out = []
    for i, r in enumerate(R):
        for g in 'xyz':
            if sum(1 for c in r if c.lower() == g) == 1:
                out.append((i, g, len(r)))
    return out


def main():
    per = defaultdict(lambda: {'diagrams': 0, 'slides': 0, 'verdicts': Counter(), 'm1': 0, 'kinds': Counter()})
    for fn in sys.argv[1:]:
        cur = None
        for line in open(fn):
            line = line.rstrip('\n')
            if line.startswith('DM diagram'):
                R = line.split('reading ')[1].split(' ')[0].split(',')
                cur = ','.join(R)
                per[cur]['diagrams'] += 1
                continue
            if line.strip().startswith('slid:') and cur is not None:
                f = line.split()
                dual = f[f.index('dual') + 1].split(',')
                verdict = f[f.index('verdict') + 1]
                rec = per[cur]
                rec['slides'] += 1
                rec['verdicts'][verdict] += 1
                if verdict != 'REDUCING_CUT':
                    continue
                R = cur.split(',')
                sidx = {s[0] for s in singles(R)}
                L0 = sum(map(len, dual))
                kinds = set()
                for a, A, m in AUT:
                    if sum(len(dv.apply_auto(m, w)) for w in dual) < L0:
                        repl = 'xyz'.index(a.lower())
                        over = tuple(sorted({'xyz'.index(c.lower()) for c in A if c.lower() != a.lower()}))
                        kinds.add((repl, over))
                if any(set(over) & sidx for repl, over in kinds):
                    rec['m1'] += 1
                for k in kinds:
                    rec['kinds']['replace b%d over %s' % (k[0] + 1, '+'.join('b%d' % (o + 1) for o in k[1]))] += 1
    print('# reading\tm\trelator lengths\tsingle-letter relators (index:generator:length)\tDM diagrams\tlevel slides\t'
          'slid verdicts\tM1 (reducing beta-slide over a single-letter beta curve)')
    tot = Counter()
    for R, rec in sorted(per.items(), key=lambda kv: (sum(len(w) for w in kv[0].split(',')), kv[0])):
        Rw = R.split(',')
        s = singles(Rw)
        print('%s\t%d\t%s\t%s\t%d\t%d\t%s\t%d' % (
            R, sum(map(len, Rw)), '/'.join(str(len(w)) for w in Rw),
            ' '.join('%d:%s:%d' % (i + 1, g, n) for i, g, n in s) or '-', rec['diagrams'], rec['slides'],
            ' '.join('%s %d' % kv for kv in sorted(rec['verdicts'].items())), rec['m1']))
        short = min((n for _, _, n in s), default=0)
        cls = 'shortest single-letter relator length %s' % (short if s else 'none')
        tot[(cls, 'diagrams')] += rec['diagrams']
        tot[(cls, 'slides')] += rec['slides']
        for v, n in rec['verdicts'].items():
            tot[(cls, v)] += n
        tot[(cls, 'M1')] += rec['m1']
    print('# totals')
    for k in sorted(tot):
        print('#  %s: %s %d' % (k[0], k[1], tot[k]))


if __name__ == '__main__':
    main()
