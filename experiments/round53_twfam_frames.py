"""Round 53 twfam: frames beta with beta(t2) ~ T_P'^{+-1} (P' = 5 or 7) for census survivors t2, by the Farey search of
round52_twfam_edges.py (R52), with the inverse frame found by a small search over the same Farey data.
Output lines: SPEC t2:X:Y:IX:IY:P'  (inverse checked: beta(IX) = x, beta(IY) = y).
usage: python3 experiments/round53_twfam_frames.py t2 [t2 ...]"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ccanon
import round52_twfam_edges as E
def words(maxlen):
    out = ['']
    for n in range(1, maxlen + 1):
        for w in itertools.product('xXyY', repeat=n):
            w = ''.join(w)
            if red(w) == w: out.append(w)
    return out
def invert(X, Y):
    """inverse frame by Nielsen reduction of the basis (X, Y): keep U = beta(u), V = beta(v) with beta = (X, Y)"""
    U, V, u, v = red(X), red(Y), 'x', 'y'
    for _ in range(10000):
        if len(U) == 1 and len(V) == 1: break
        best = None
        for (nu, nv, a, b) in ((red(U + V), V, red(u + v), v), (red(U + inv(V)), V, red(u + inv(v)), v),
                               (red(V + U), V, red(v + u), v), (red(inv(V) + U), V, red(inv(v) + u), v),
                               (U, red(V + U), u, red(v + u)), (U, red(V + inv(U)), u, red(v + inv(u))),
                               (U, red(U + V), u, red(u + v)), (U, red(inv(U) + V), u, red(inv(u) + v))):
            if len(nu) + len(nv) < len(U) + len(V) and (best is None or len(nu) + len(nv) < len(best[0]) + len(best[1])):
                best = (nu, nv, a, b)
        if best is None: return None
        U, V, u, v = best
    if not (len(U) == 1 and len(V) == 1): return None
    m = {}
    for (L_, w_) in ((U, u), (V, v)):
        if L_ in 'xy': m[L_] = w_
        else: m[L_.lower()] = inv(w_)
    if set(m) != {'x', 'y'}: return None
    IX, IY = m['x'], m['y']
    assert red(apply((X, Y), IX)) == 'x' and red(apply((X, Y), IY)) == 'y'
    return IX, IY
K7 = E.K7
for t2 in sys.argv[1:]:
    for P, T in ((5, 'xxxxxyy'), (7, 'xxxxxxxyy')):
        E.K7 = {ccanon(T), ccanon(inv(T))}
        res = E.search(t2)
        seen = set()
        for (X, Y, sx, sy) in res:
            if (X, Y) in seen: continue
            seen.add((X, Y))
            iv = invert(X, Y)
            if iv is None:
                print(f'# {t2} P\'={P} frame ({X}, {Y}): inverse not found'); continue
            print(f'SPEC {t2}:{X}:{Y}:{iv[0]}:{iv[1]}:{P}', flush=True)
        if not seen: print(f'# {t2} P\'={P}: no frame')
E.K7 = K7
