#!/usr/bin/env python3
"""driver: classes from slice files (word WL per line) or plain word lists; for each class m (canonical Whitehead-minimal
representative) collect the frames of (a) the slice words (D mu(theta_i)^-1 mu(phi)^-1) and (b) every torus partner t of
every word of the minimal level set of m with |t| <= ELL (Theorem T key test).  Report classes with > 1 left D-coset."""
import sys, collections, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round38_twinf_partners import *
args = sys.argv[1:]
ELL = int(args[0]); WLMAX = int(args[1]); files = args[2:]
LEVEL = True
KADJ = False
if files and files[0] == "--kadj": KADJ = True; files = files[1:]
if files and files[0] == '--nolevel': LEVEL = False; files = files[1:]
TL = {7: torus_list(7, ELL), 5: torus_list(5, ELL)}
print('# torus words: T(2,7) %d, T(2,5) %d, ELL %d, level %s' % (len(TL[7]), len(TL[5]), ELL, LEVEL), flush=True)
_canon = {}
def canon(s):
    m1, phi1 = wmin(s); k1 = ccanon(m1)
    if k1 not in _canon:
        seen, edges = level(m1)
        best = min(seen); Mc = seen[best][1]
        # level set re-based at best: M_best->word = M_word * Mc^-1
        lev = [(seen[k][0], mmul(seen[k][1], minv(Mc))) for k in seen]
        St = stab(seen[best][0])
        _canon[k1] = (best, Mc, St, len(m1), lev)
    best, Mc, St, wl, lev = _canon[k1]
    return best, mmul(Mc, mat(phi1)), St, wl, lev
classes = {}   # m -> dict
t0 = time.time()
for fn in files:
    th = None
    for line in open(fn):
        p = line.split()
        if not p: continue
        w = p[0]; tag = p[1] if len(p) > 1 else None
        if tag == 'T': continue
        if fn.startswith('slice_f0') or '/slice_f0' in fn: th = MTH[7]
        elif fn.startswith('slice_f1') or '/slice_f1' in fn: th = MTH[5]
        else: th = None
        m, Mphi, St, wl, lev = canon(w)
        if wl > WLMAX: continue
        d = classes.setdefault(m, {'wl': wl, 'St': St, 'lev': lev, 'src': collections.defaultdict(set), 'n': 0})
        d['n'] += 1
        if th is not None:
            F = mmul(minv(th), minv(Mphi))
            d['src'][dleft(F)].add(('slice', fn.split('/')[-1]))
print('# classes', len(classes), 'read in %.1fs' % (time.time() - t0), flush=True)
stats = collections.Counter(); viol = []; both = []; other_all = []
t0 = time.time()
for i, (m, d) in enumerate(classes.items()):
    if d['St'] is None or len(d['St']) > 2:
        stats['nontrivial stabiliser'] += 1
    levs = d['lev'] if LEVEL else [(m, (1, 0, 0, 1))]
    kinds = set()
    for (mw, M) in levs:
        oth = [] if KADJ else None
        for P, t, Fc, n in partners(mw, TL, oth):
            # state (t, mw) frame D Fc; moved back to m by g^-1 (mu(g) = M): frame D Fc M
            F = dleft(mmul(Fc, M))
            d['src'][F].add(('T%d' % P, len(t)))
            kinds.add(P)
        if KADJ:
            for o in oth: other_all.append((m, mw, o))
    stats['classes with a T(2,7) partner'] += (7 in kinds)
    stats['classes with a T(2,5) partner'] += (5 in kinds)
    stats['classes with both'] += (5 in kinds and 7 in kinds)
    stats['classes with no partner found'] += (not kinds)
    if 5 in kinds and 7 in kinds: both.append(m)
    if len(d['src']) > 1: viol.append(m)
    if (i + 1) % 2000 == 0: print('#', i + 1, 'classes %.0fs' % (time.time() - t0), flush=True)
print('# time %.0fs' % (time.time() - t0))
for k, v in sorted(stats.items()): print('#', k, v)
print('# (TW) violations (classes with > 1 left D-coset):', len(viol))
for m in viol[:30]:
    d = classes[m]; print('VIOL', m, d['wl'], {str(k): sorted(v)[:6] for k, v in d['src'].items()})
print('# classes with both T(2,5) and T(2,7) partners (cross-slice instances):', len(both))
for m in both[:40]:
    d = classes[m]; print('BOTH', m, d['wl'], {str(k): sorted(v)[:8] for k, v in d['src'].items()})
print('# other-key presentation-level candidates (chi = +-1, key not a base key):', len(other_all))
import pickle
pickle.dump({'classes': {m: (d['wl'], {k: sorted(v) for k, v in d['src'].items()}) for m, d in classes.items()}, 'other': other_all}, open('twrun_%d_%d.pkl' % (ELL, WLMAX), 'wb'))
