#!/usr/bin/env python3
"""Round 35, track scale: candidate bookkeeping for family-length-2/3 candidate files (CAND lines of
round32_bridge3_fl2 / round33_bridge4_fl2) and FL1-open half files, with every separation format of Rounds 31-34:
  SEP W u t n X.. Y..            permutation certificate      (round31_bridge2_check.py sep)
  SEP W u t p=.. X=.. Y=..       SL(2,p) certificate           (round32_conj_sl2check.py)
  SL2SEP W u t ...               SL(2,p) certificate           (round32_bridge3_sl2check.py)
  METASEP W u t q= f= ell= ...   metabelian-cover certificate  (round34_twisted_metacheck.py / .g)
Halves are keyed by canonical cyclic forms of (W, u, t) (rotation and inversion of each word), as in
round32_bridge3_halves.py (imported).

Modes
  status CANDFILE SEPFILE... [--open OUT] [--cover OUT]
      per-candidate status; --open writes the open distinct halves, --cover a greedy set of open halves that
      meets every open candidate (each open candidate has both halves open; one separated half refutes it).
  halves HALFFILE SEPFILE... [--open OUT]
      status of a list of halves (lines with >= 3 words; the first three are W u t), e.g. FL1-open OPEN1 halves.
  survivors CANDFILE SEPFILE...   print the open candidates (CAND lines)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round32_bridge3_halves import read_cands, key, canon

def isword(s):
    return len(s) > 0 and all(c in 'xXyY' for c in s)

def read_seps(files):
    sep = {}
    for fn in files:
        for l in open(fn):
            f = l.split()
            if len(f) < 4 or f[0] not in ('SEP', 'SL2SEP', 'BRSEP', 'METASEP'):
                continue
            ws = [s for s in f[1:4] if isword(s)]
            if len(ws) < 3:
                continue
            kind = f[0]
            if kind == 'SEP':
                kind = 'SL2' if f[4].startswith('p=') else 'PERM'
            sep.setdefault(key(tuple(ws)), kind)
    return sep

def opt(args, name):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return None

def main():
    mode = sys.argv[1]; args = sys.argv[2:]
    openf = opt(args, '--open'); coverf = opt(args, '--cover')
    if mode in ('status', 'survivors'):
        cands = read_cands(args[0]); sep = read_seps(args[1:])
        nref = 0; openh = {}; bykind = {}; opencands = []; lines = [l for l in open(args[0]) if l.startswith('CAND')]
        for d, line in zip(cands, lines):
            k1, k2 = key(d['H1']), key(d['H2'])
            if k1 in sep or k2 in sep:
                nref += 1
                kd = sep.get(k1) or sep.get(k2)
                bykind[kd] = bykind.get(kd, 0) + 1
            else:
                opencands.append((d, line))
                for h in (d['H1'], d['H2']):
                    openh.setdefault(key(h), h)
        if mode == 'survivors':
            for d, line in opencands:
                print(line.rstrip())
            return
        print('candidates %d: refuted %d %s; open %d; open distinct halves %d'
              % (len(cands), nref, dict(sorted(bykind.items())), len(opencands), len(openh)))
        if openf:
            with open(openf, 'w') as out:
                for h in openh.values():
                    out.write('%s %s %s\n' % h)
        if coverf:
            # greedy cover
            cov = {}
            for i, (d, _) in enumerate(opencands):
                for h in (d['H1'], d['H2']):
                    cov.setdefault(key(h), [h, set()])[1].add(i)
            left = set(range(len(opencands))); chosen = []
            while left:
                kbest = max(cov, key=lambda k: len(cov[k][1] & left))
                chosen.append(cov[kbest][0]); left -= cov[kbest][1]
            with open(coverf, 'w') as out:
                for h in chosen:
                    out.write('%s %s %s\n' % h)
            print('cover: %d halves meet all %d open candidates' % (len(chosen), len(opencands)))
    elif mode == 'halves':
        sep = read_seps(args[1:]); want = []; seen = set()
        for l in open(args[0]):
            if l.startswith('#'):
                continue
            ws = [s for s in l.split() if isword(s)]
            if len(ws) >= 3 and key(tuple(ws[:3])) not in seen:
                seen.add(key(tuple(ws[:3]))); want.append(tuple(ws[:3]))
        bykind = {}; opn = []
        for h in want:
            kd = sep.get(key(h))
            if kd:
                bykind[kd] = bykind.get(kd, 0) + 1
            else:
                opn.append(h)
        print('halves %d: separated %d %s; open %d' % (len(want), len(want) - len(opn), dict(sorted(bykind.items())), len(opn)))
        if openf:
            with open(openf, 'w') as out:
                for h in opn:
                    out.write('%s %s %s\n' % h)

if __name__ == '__main__':
    main()
