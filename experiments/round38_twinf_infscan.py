import sys, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, ccanon, apply, mat, mmul, minv, pnorm, WH, WHM, wmin, level, stab
WLMAX = int(sys.argv[1])
seen = {}
cnt = collections.Counter()
for fn in sys.argv[2:]:
    for line in open(fn):
        w, tag = line.split()
        if tag == 'T' or int(tag) > WLMAX: continue
        m1, phi1 = wmin(w); k = ccanon(m1)
        if k in seen: continue
        St = stab(m1)
        seen[k] = St
        if St is None: cnt['inf'] += 1; print('INFSTAB', k, len(m1), fn, w)
        elif len(St) > 2: cnt['refl'] += 1; print('REFL', k, len(m1), sorted(St))
        else: cnt['triv'] += 1
print(dict(cnt), 'classes', len(seen))
