#!/usr/bin/env python3
"""Round 37, track exact: second check of the fixed-point obstruction of round37_exact_infstab.py (research/round-37-exact.md §1).

For every INFSTAB class and every component s ~ a y^eps it recomputes, by a different route, the statement K_s = {0}:
  * the free-by-cyclic model A = F_M x|_alpha Z of round37_exact_infstab.Model is used only as a homomorphism (W'' -> 1 is
    re-checked here); alpha_* is the integer matrix of alpha on H1(F_M) = Z^M; its characteristic polynomial is compared with the
    Alexander polynomial Delta(t) of the first route (equal up to sign and a power of t);
  * B, C (as in route 1) are evaluated exactly in F_M x| Z; with B = (v_B, N), C = (v_C, N), N != 0, the homology classes
    [v_B], [v_C] in Z^M give the obstruction (M^{N P} - I)([v_B] - [v_C]) != 0, P = lcm of the orders of the root-of-unity
    eigenvalues of alpha_* (from the cyclotomic factors of its characteristic polynomial);
  * partial finite-quotient check: for every transitive representation rho of degree <= 7 and 0 < |k| <= KQ, the cycle types of
    rho(phi_k(s)) and rho(s) are compared; the script reports the k that no representation separates (these must include every
    multiple of the representation periods; the obstruction covers them).
Usage: python3 round37_exact_infstab_check.py INFSTABFILE LISFILE [KQ]"""
import sys, math
import sympy as sp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import round37_exact_infstab as R

def main():
    fn, lis = sys.argv[1], sys.argv[2]; KQ = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    REF, blocks = R.parse(fn)
    reps = {}
    for line in open(lis):
        f = line.split()
        if len(f) < 3 or f[0].startswith('#'): continue
        w, n = f[0], int(f[1]); X = list(map(int, f[2:2 + n])); Y = list(map(int, f[2 + n:2 + 2 * n]))
        reps.setdefault(R.canon(w), []).append((X, Y))
    allok = True
    for b in blocks:
        W = R.cred(b['W']); th = R.euclid_seq(R.ab(W)); Wt = R.appseq(th, W); w01, _ = R.x01_word(Wt)
        Mo = R.Model(w01)
        assert Mo.fbc
        # homomorphism check (again): W'' -> 1 in F_M x| Z
        hom_ok = Mo.felem(w01) == ([], 0)
        Mm = sp.zeros(Mo.M, Mo.M)
        for i in range(Mo.M):
            for l in Mo.alpha[i]: Mm[abs(l) - 1, i] += 1 if l > 0 else -1
        t = sp.Symbol('t'); cp = sp.Poly(Mm.charpoly(t).as_expr(), t)
        D = sp.Poly(sp.expand(R.to_poly(Mo.Delta).as_expr().subs(sp.Symbol('t'), t)), t)
        same = sp.expand(cp.as_expr() - D.as_expr()) == 0 or sp.expand(cp.as_expr() + D.as_expr()) == 0
        cyc = [k for k in range(1, 200) if sp.totient(k) <= Mo.M and sp.rem(cp, sp.Poly(sp.cyclotomic_poly(k, t), t)).is_zero]
        P = 1
        for k in cyc: P = P * k // math.gcd(P, k)
        print(f'## {W}: W\'\' -> 1 in F_{Mo.M} x| Z: {hom_ok}; charpoly(alpha_*) = {sp.factor(cp.as_expr())}; equals +-Delta: {same}; '
              f'cyclotomic factors {cyc}, P = {P}')
        allok &= hom_ok and same
        rl = reps.get(R.canon(Wt), [])
        for c in b['comps']:
            st = R.appseq(th, c['s']); br = R.britton(Mo, st); a, eps = br[0]
            pw = lambda ch, n: (ch if n >= 0 else R.INV[ch]) * abs(n)
            if eps == -1: Bw = R.red(a + pw('a', Mo.e1) + R.inv(a)); Cw = pw('b', Mo.e0)
            else: Bw = R.red(a + pw('b', Mo.e0) + R.inv(a)); Cw = pw('a', Mo.e1)
            Be, Ce = Mo.felem(Bw), Mo.felem(Cw); N = Be[1]
            assert N == Ce[1] and N != 0
            h = lambda w: sp.Matrix([sum((1 if l > 0 else -1) for l in w if abs(l) == i + 1) for i in range(Mo.M)])
            dv = h(Be[0]) - h(Ce[0])
            obs = (Mm ** (N * P) - sp.eye(Mo.M)) * dv
            ok = obs != sp.zeros(Mo.M, 1)
            allok &= ok
            # partial quotient check
            unsep = []
            for k in list(range(-KQ, 0)) + list(range(1, KQ + 1)):
                tk = R.cred(''.join({'x': 'x', 'X': 'X', 'y': 'y' + pw('x', k), 'Y': pw('X', k) + 'Y'}[ch] for ch in st))
                if not any(R.ctype(R.perm_word(tk, X, Y)) != R.ctype(R.perm_word(st, X, Y)) for X, Y in rl): unsep.append(k)
            print(f'  component {c["idx"]}: s ~ [{a}] y^{eps}; B = (v_B, {N}), C = (v_C, {N}); [v_B] - [v_C] = {list(dv)}; '
                  f'(alpha_*^{N * P} - I)([v_B] - [v_C]) != 0: {ok}; k in [-{KQ},{KQ}] not separated by the {len(rl)} representations: {unsep}')
    print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')

if __name__ == '__main__':
    main()
