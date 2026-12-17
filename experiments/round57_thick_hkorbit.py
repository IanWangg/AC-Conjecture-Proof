#!/usr/bin/env python3
"""Round 57 thick: per-orbit tally of Criterion H_k (research/round-57-thick.md section 2).

usage: round57_thick_hkorbit.py DTEST HOT [OUT]
  DTEST: output of `dm52 --dtest --list LIST < KEYS` (one line per orbit, field "embeddings N" = number of
         diagrams of the orbit written to LIST, in order);
  HOT:   output of `round57_thick_hotd2.py LIST --fast` (lines end with "line<N>", N = 1-based line of LIST).
Per orbit: number of diagrams, diagrams certified non-S^3 by Criterion H_k (some cancelling pair with verdict
NOT_S3), diagrams without a cancelling pair (tight), diagrams with a pair but no NOT_S3 pair (other).
Orbit verdict HK_CERT if some diagram is certified (then the manifold of that diagram is not S^3, so the orbit's
group is non-trivial by the Poincare conjecture; every diagram of the orbit is then not S^3), TIGHT if every diagram
is tight, OTHER otherwise.
"""
import sys, collections
dt, hot = sys.argv[1], sys.argv[2]
out = open(sys.argv[3], 'w') if len(sys.argv) > 3 else sys.stdout
orbits = []  # (key, verdict, nemb)
for ln in open(dt):
    f = ln.split()
    if not f or f[0].startswith('#'): continue
    d = {f[i]: f[i + 1] for i in range(len(f) - 1)}
    v = 'D_FAIL' if 'D_FAIL' in f else ('D_OK' if 'D_OK' in f else '?')
    orbits.append((d['okey'], v, int(d['embeddings'])))
per = collections.defaultdict(lambda: [False, False])  # line -> [has NOT_S3 pair, has some pair]
nopair = set(); err = set()
for ln in open(hot):
    if ln.startswith('#'): continue
    f = ln.rstrip('\n').split('\t'); L = int(f[-1][4:])
    if len(f) >= 2 and f[1] == 'NO_CANCELLING_PAIR': nopair.add(L); continue
    if 'ERROR' in ln: err.add(L); continue
    per[L][1] = True
    if 'NOT_S3' in f: per[L][0] = True
line = 0; tal = collections.Counter(); dtal = collections.Counter()
print('# orbitkey\tdtest verdict\tdiagrams\tHK_certified\ttight\tother\terrors\torbit verdict', file=out)
for key, v, n in orbits:
    c = t = o = e = 0
    for j in range(n):
        line += 1
        if line in err: e += 1
        elif line in nopair: t += 1
        elif per[line][0]: c += 1
        elif per[line][1]: o += 1
        else: e += 1
    ov = 'HK_CERT' if c else ('TIGHT' if t == n else 'OTHER')
    tal[ov] += 1; dtal['diagrams'] += n; dtal['cert'] += c; dtal['tight'] += t; dtal['other'] += o; dtal['err'] += e
    print(f'{key}\t{v}\t{n}\t{c}\t{t}\t{o}\t{e}\t{ov}', file=out)
print(f'# orbits {len(orbits)}: ' + ', '.join(f'{k} {tal[k]}' for k in ('HK_CERT', 'TIGHT', 'OTHER')) +
      f'; diagrams {dtal["diagrams"]} (certified {dtal["cert"]}, tight {dtal["tight"]}, other {dtal["other"]}, errors {dtal["err"]}); lines used {line}', file=out)
print(f'# orbits {len(orbits)}: ' + ', '.join(f'{k} {tal[k]}' for k in ('HK_CERT', 'TIGHT', 'OTHER')) +
      f'; diagrams {dtal["diagrams"]} (certified {dtal["cert"]}, tight {dtal["tight"]}, other {dtal["other"]}, errors {dtal["err"]}); lines used {line}', file=sys.stderr)
