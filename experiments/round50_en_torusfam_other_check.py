#!/usr/bin/env python3
"""Round 50 en §2.2, independent second check (experiments/round50_en_torusfam_other_check.py) of
round50_en_torusfam_other.py.  For every end state W|t whose torus word t is not W_E or R_n under a signed letter
permutation: build alpha = A_t^{-1} pi A_E explicitly as the pair of reduced words (alpha(x), alpha(y)) and alpha^{-1}
likewise (composition of endomorphisms with free reduction only), verify alpha^{-1} alpha = alpha alpha^{-1} = id on x, y,
verify that the cyclic reduction of alpha(W_E) is a rotation of t or t^{-1}, and test V = alpha^{-1}(W) with Round 48's f1
membership test (experiments/round48_en_f1test.py, Lemma 4.3).  Only the search for the Nielsen steps is shared
(round50_en_whred.py).  Prints the distinct alpha found.  usage: round50_en_torusfam_other_check.py SIG n"""
import sys, os, importlib.util
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f1t', os.path.join(here, 'round48_en_f1test.py'))
f1t = importlib.util.module_from_spec(spec); spec.loader.exec_module(f1t)
W_ = {}
exec(open(os.path.join(here, 'round50_en_whred.py')).read().split('PERMS = ')[0].replace('import sys', ''), W_)
AUTS, nielsen_reduce = W_['AUTS'], W_['reduce']
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def red(w):                                   # free reduction only
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]: st.pop()
        else: st.append(ch)
    return ''.join(st)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def ev(m, w): return red(''.join(m[c] if c in 'xy' else inv(m[c.lower()]) for c in w))   # m: {'x': .., 'y': ..}
def comp(a, b): return {g: ev(a, b[g]) for g in 'xy'}          # a o b
ID = {'x': 'x', 'y': 'y'}
STEP = {name: m for m, name in AUTS}
def full(m): return {g: m.get(g, g) for g in 'xy'}
def from_steps(steps):                        # sigma_k o ... o sigma_1
    a = ID
    for nm in steps: a = comp(full(STEP[nm]), a)
    return a
def is_rot(a, b): return len(a) == len(b) and a in b + b
def key(w): return min(v[i:] + v[:i] for v in (w, inv(w)) for i in range(len(v)))
PERMS = ['xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx']
def perm(p): return {'x': p[0], 'y': p[2]}
def main():
    sig, n = sys.argv[1], int(sys.argv[2])
    WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    kWE, kRn = key(WE), key(Rn)
    test, _ = f1t.make_test(n)
    redE, stE = nielsen_reduce(WE)
    A_E = from_steps(stE)
    # inverse of a composition of elementary steps: compose the inverse steps in reverse order
    def inv_step(m):
        out = {}
        for g in 'xy':
            img = m.get(g, g)
            if img == g: out[g] = g
            elif len(img) == 2 and img[0] == g: out[g] = g + INV[img[1]]
            elif len(img) == 2 and img[1] == g: out[g] = INV[img[0]] + g
            else: out[g] = INV[img[0]] + g + INV[img[2]]
        return out
    def from_steps_inv(steps):                # sigma_1^{-1} o ... o sigma_k^{-1}
        a = ID
        for nm in steps: a = comp(a, inv_step(STEP[nm]))
        return a
    A_Ei = from_steps_inv(stE)
    assert comp(A_E, A_Ei) == ID and comp(A_Ei, A_E) == ID
    c = Counter(); alphas = Counter()
    for l in open(sig):
        if not l.startswith('E '): continue
        W, t = l.split()[1].split('|')
        if any(key(t.translate(str.maketrans('xXyY', p))) in (kWE, kRn) for p in PERMS): continue
        c['other end states'] += 1
        redT, stT = nielsen_reduce(t)
        A_t, A_ti = from_steps(stT), from_steps_inv(stT)
        assert comp(A_t, A_ti) == ID and comp(A_ti, A_t) == ID
        good = False
        for p in PERMS:
            P = perm(p); Pi = perm(''.join({p[0]: 'x', p[1]: 'X', p[2]: 'y', p[3]: 'Y'}[ch] for ch in 'xXyY'))   # pi^{-1}
            assert comp(P, Pi) == ID
            alpha = comp(A_ti, comp(P, A_E)); alpha_i = comp(A_Ei, comp(Pi, A_t))
            assert comp(alpha, alpha_i) == ID and comp(alpha_i, alpha) == ID
            aW = cred(ev(alpha, WE)); tt = cred(t)
            if not (is_rot(aW, tt) or is_rot(aW, inv(tt))): continue
            c['(end state, pi) with alpha(W_E) ~ t^{+-1}'] += 1
            V = cred(ev(alpha_i, W))
            ok = test(V)
            c['... and alpha^{-1}(W) passes the R48 f1 test'] += ok
            good |= ok
            alphas[(t, alpha['x'], alpha['y'])] += 1
        c['end states with some alpha passing'] += good
    print(f'n={n}: ' + '; '.join(f'{k} {v}' for k, v in sorted(c.items())))
    for (t, ax, ay), k in sorted(alphas.items()):
        print(f'   t = {t}: alpha = (x -> {ax}, y -> {ay}) used {k} times')
main()
