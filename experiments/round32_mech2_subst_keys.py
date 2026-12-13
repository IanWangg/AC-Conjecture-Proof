#!/usr/bin/env python3
"""Round 32, track mech2: key test for the "substitution junction" behind E334's T(2,15) import.

Lemma S (research/round-32-mech2.md, Section 3): for H = x^A y x^B y^-e and t = x^a Y X^B Y one AC move
(multiply t by a conjugate of H^-1) gives t' = x^a y^-(e+1) x^A, i.e. the torus relator x^(a+A) Y^(e+1).
t has type T(2, a+B) (Round 27 Prop. 1.9) and t' type T(|e+1|, a+A).  (H, t) is unimodular iff
(e-1)(a-B) - 2(A+B) = +-1, which forces e even, so |e+1| is odd: the junction joins a T(2,.) family to a
T(odd >= 3, .) family (or to a primitive when |e+1| = 1).

Key test (as experiments/round31_hubs_keys.py for collapse states): for each base torus family Fam(f,[g])
of type T(2,m) of the candidates, enumerate ALL substitution states (H, t) with t of type T(2,m)
(B, e in a range, a = m - B, A forced by unimodularity), compute the coarse key of Fam(t,[H]) (the necklace of
the image of H in Z/m * Z/2 up to rotation, inversion and factor automorphisms) and compare it with the key of
the base family (image of g).  "No match" is safe: the family then contains no such state.
Also: the same test for the T(|e+1|, a+A) end against nothing (reported only), and a positive control
(the E334 state (o8, T(2,15)) and the substitution states of the E334 certificate).
Usage: python3 round32_mech2_subst_keys.py [RANGE]
"""
import sys, re
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, cycred, canon, subst, mk, inv, classify
from round31_hubs_keys import FP

def pw(c, n):
    return c * n if n >= 0 else c.swapcase() * (-n)

GENS = None
def _level_frame(t):
    """automorphism m (dict) with subst(t, m) cyclically = x^P y^Q (or inverse); returns (P, Q, m)"""
    from collections import deque
    WH = [mk('x', 'yx'), mk('x', 'yX'), mk('x', 'xy'), mk('x', 'Xy'), mk('xy', 'y'), mk('xY', 'y'), mk('yx', 'y'), mk('Yx', 'y')]
    PERM = [mk(a, b) for a, b in [('x', 'y'), ('X', 'y'), ('x', 'Y'), ('X', 'Y'), ('y', 'x'), ('Y', 'x'), ('y', 'X'), ('Y', 'X')]]
    def comp(m1, m2): return mk(subst(m1['x'], m2), subst(m1['y'], m2))
    m = mk('x', 'y'); w = cycred(t)
    while True:
        best = None
        for g in WH:
            nw = cycred(subst(w, g))
            if len(nw) < len(w) and (best is None or len(nw) < len(best[0])): best = (nw, g)
        if best is None: break
        w = best[0]; m = comp(m, best[1])
    seen = {canon(w): (w, m)}; todo = [canon(w)]
    while todo:
        k = todo.pop(); ww, mm = seen[k]
        for v in (ww, inv(ww)):
            for r in range(len(v)):
                z = v[r:] + v[:r]
                q = re.fullmatch(r'(x+)(y+)', z)
                if q: return len(q.group(1)), len(q.group(2)), mm
        for g in WH + PERM:
            nw = cycred(subst(ww, g))
            if len(nw) == len(ww):
                kk = canon(nw)
                if kk not in seen: seen[kk] = (nw, comp(mm, g)); todo.append(kk)
    return None

def key(t, s):
    """coarse key of Fam(t,[s]) for a torus relator t: (orders, necklace, syllable length)"""
    P, Q, m = _level_frame(t)
    ss = cycred(subst(s, m))
    sw = P < Q
    G = FP(max(P, Q), min(P, Q))
    fx, fy = (1, 0) if sw else (0, 1)
    img = []
    for ch in ss:
        f = fx if ch in 'xX' else fy
        img = G.mul(img, [(f, 1 if ch.islower() else -1)])
    return (max(P, Q), min(P, Q)), G.key(img), len(G.cyc(img))

CANDS = {
    'U18a': ('xxxYXXY', 'xyyyxYYYYYY'),
    'V20a': ('xxxxYXXXY', 'xyyyxYYYYYY'),
    'V20b': ('xxxxyXy', 'yyyyyyxYYYYYx'),
    'V20c': ('xxxYXXY', 'xyyyyxYYYYYYY'),
    'V22':  ('xxxxyXy', 'yyyyyyyxYYYYYYx'),
}

def subst_states(m, R):
    """all (A,B,e,a,H,t) with t = x^a Y X^B Y of type T(2,m), |B| <= R, e even, 2 <= |e| <= R, unimodular"""
    out = []
    for B in range(-R, R + 1):
        a = m - B
        for e in range(-R, R + 1):
            if e % 2 or abs(e + 1) == 1: continue
            for sgn in (1, -1):
                num = (e - 1) * (a - B) - sgn
                if num % 2: continue
                A = num // 2 - B
                H = red(pw('x', A) + 'y' + pw('x', B) + pw('y', -e))
                t = red(pw('x', a) + 'Y' + pw('X', B) + 'Y')
                if len(cycred(H)) < 4 or len(cycred(t)) < 4: continue
                out.append((A, B, e, a, cycred(H), cycred(t)))
    return out

def main():
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    # positive control 1: Lemma S identity (one AC move) on random parameters, checked by free reduction
    import random
    for _ in range(200):
        A, B, a, e = (random.randint(-9, 9) for _ in range(4))
        H = pw('x', A) + 'y' + pw('x', B) + pw('y', -e)
        t = pw('x', a) + 'Y' + pw('X', B) + 'Y'
        conj = pw('x', a) + 'Y'                         # t = (x^a Y) H^-1' (x^a Y)^-1 * x^a y^-(e+1) x^A
        Hc = red(pw('X', B) + 'Y' + pw('X', A) + pw('y', e))   # cyclic conjugate of H^-1
        lhs = red(t)
        rhs = red(conj + Hc + inv(conj) + pw('x', a) + pw('y', -(e + 1)) + pw('x', A))
        assert lhs == rhs, (A, B, a, e, lhs, rhs)
    print('Lemma S identity  x^a Y X^B Y = (x^a Y)(X^B Y X^A y^e)(x^a Y)^-1 * x^a y^-(e+1) x^A : checked by free reduction (200 random parameter sets)')
    # positive control 2: E334's o8 = x^2 y x^3 y^-2 (cyclically, up to inversion) with t = x^12 Y X^3 Y (T(2,15))
    o8 = 'XXXYXXyy'
    print('o8 class', classify(o8), ' H(2,3,2) =', cycred('xxyxxxYY'), 'same class as o8:', canon(cycred('xxyxxxYY')) == canon(cycred(o8)) or classify('xxyxxxYY') == classify(o8))
    for a in (12, 14):
        t = 'x' * a + 'Y' + 'XXX' + 'Y'; tp = 'x' * (a + 2) + 'YYY'
        print('  (H(2,3,2), x^%dYX^3Y): t %s, t\' %s' % (a, classify(t), classify(tp)), ' key(t,H) =', key(t, 'xxyxxxYY'))
    # positive control 3: the T(2,15) state of the E334 escape-1 certificate (state 87) is a substitution state
    import json
    from round28_finiteness_bridgecheck import apply_move
    c = json.load(open('/home/user/ac-conjecture-proof/certificates/round28_finiteness_e334_escape_1.json'))
    st = list(c['start'])
    for k, mv in enumerate(c['moves']):
        if k == 87: break
        apply_move(st, mv)
    t87, w87 = cycred(st[1]), cycred(st[0])
    k87 = key(t87, w87)
    print('E334 escape-1 state 87: partner class', classify(w87), ' relator', classify(t87), ' key', k87)
    ks = {}
    for (A, B, e, a, H, t) in subst_states(15, 12):
        ks.setdefault(key(t, H)[:2], []).append((A, B, e, a))
    print('  matched by the substitution states of type T(2,15) (|B|,|e| <= 12):', ks.get(k87[:2], 'NO'))
    print()
    for nm, (r1, r2) in CANDS.items():
        for (f, g) in ((r1, r2), (r2, r1)):
            cl = classify(f); m = int(cl[4:-1])
            kf = key(f, g)
            sts = subst_states(m, R)
            hits = []; lens = []; outer = []
            for (A, B, e, a, H, t) in sts:
                kk = key(t, H)
                lens.append(kk[2])
                if max(abs(B), abs(e)) > R // 2: outer.append(kk[2])
                if kk[:2] == kf[:2]: hits.append((A, B, e, a, H))
            print('%-5s family Fam(%s,[%s]) %s key length %d: %d substitution states (|B|,|e| <= %d), key lengths %d..%d '
                  '(min %d for max(|B|,|e|) > %d), matches: %d %s'
                  % (nm, f, g, cl, kf[2], len(sts), R, min(lens), max(lens), min(outer), R // 2, len(hits), hits[:3]))

if __name__ == '__main__':
    main()
