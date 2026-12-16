#!/usr/bin/env python3
"""Round 49, track thick: knot exteriors inside the wave-free-only S^3 diagrams O* and U24.

For a genus-3 Heegaard diagram of S^3 with beta-readings (r1, r2, r3), attaching 2-handles along
beta_i, beta_j gives a knot exterior M_k (torus boundary) and beta_k is the meridian of the knot
K_k = core of the filling solid torus.  pi_1(M_k) = <x,y,z | r_i, r_j>, and r_k is the meridian.
This script
  (1) computes the Alexander polynomial of each <x,y,z | r_i, r_j> by Fox calculus
      (2x3 Jacobian, delete column c, divide by (phi(c) - 1)/(t - 1)), normalised;
  (2) eliminates x through r1 = x*w^-1 (x = w) and cyclically reduces r2, r3 in F(y,z);
  (3) compares with the Lehmer polynomial L(-t).
Usage: python3 -I -B round49_thick_alexander.py  > results/round49_thick_alexander.txt
"""
import sympy as sp

t = sp.symbols('t')
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 'z': 'Z', 'Z': 'z'}
GENS = 'xyz'


def reduce_word(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_reduce(w):
    w = reduce_word(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def inverse(w):
    return ''.join(INV[c] for c in reversed(w))


def substitute(w, sub):
    return reduce_word(''.join(sub.get(c, c) if c.islower() else inverse(sub[c.lower()]) if c.lower() in sub else c for c in w))


def exps(w):
    e = {g: 0 for g in GENS}
    for c in w:
        e[c.lower()] += 1 if c.islower() else -1
    return e


def abel_map(rels):
    """phi: generators -> t^a with phi(r) = 1 for the two relators (kernel of the 2x3 exponent matrix)."""
    A = sp.Matrix([[exps(r)[g] for g in GENS] for r in rels])
    ns = A.nullspace()
    if len(ns) != 1:
        return None
    v = ns[0]
    den = sp.ilcm(*[sp.fraction(c)[1] for c in v])
    v = [int(c * den) for c in v]
    gcd = sp.igcd(*v)
    v = [c // gcd for c in v]
    return dict(zip(GENS, v))


def fox(w, g, phi):
    """phi(d w / d g) as a Laurent polynomial in t."""
    res = 0
    pref = 0  # exponent of phi(prefix)
    for c in w:
        if c.lower() == g:
            if c.islower():
                res += t ** pref
            else:
                res -= t ** (pref - phi[g])
        pref += phi[c.lower()] * (1 if c.islower() else -1)
    return sp.expand(res)


def normalise(p):
    p = sp.expand(p)
    if p == 0:
        return p
    # clear negative powers, strip powers of t, make leading coefficient positive
    lo = min(sp.Poly(sp.expand(p * t ** 200), t).monoms())[0] - 200
    p = sp.expand(p * t ** (-lo))
    q = sp.Poly(p, t)
    while q.eval(0) == 0:
        q = sp.Poly(sp.expand(q.as_expr() / t), t)
    if q.LC() < 0:
        q = -q
    return q.as_expr()


def alexander(rels):
    phi = abel_map(rels)
    if phi is None:
        return None, None
    J = [[fox(r, g, phi) for g in GENS] for r in rels]
    for ci, g in enumerate(GENS):
        if phi[g] == 0:
            continue
        cols = [j for j in range(3) if j != ci]
        minor = sp.expand(J[0][cols[0]] * J[1][cols[1]] - J[0][cols[1]] * J[1][cols[0]])
        a = phi[g]
        d = sp.expand((t ** abs(a) - 1) / (t - 1))
        d = sp.cancel(d)
        num = normalise(minor)
        q, r = sp.div(sp.Poly(num, t), sp.Poly(sp.cancel(d), t))
        if r.is_zero:
            return phi, normalise(q.as_expr())
        return phi, ('not divisible', num, d)
    return phi, None


def main():
    diagrams = {
        'O*': ['xYYZY', 'xZZyZZy', 'xYzzXZXyzy'],
        'U24': ['xYYZY', 'xZZyZZy', 'xYzyxZZyZXZY'],
    }
    lehmer = t**10 + t**9 - t**7 - t**6 - t**5 - t**4 - t**3 + t + 1
    lm = sp.expand(lehmer.subs(t, -t))
    print('# Lehmer polynomial L(t) =', lehmer)
    print('# L(-t) =', lm)
    for name, R in diagrams.items():
        print(f'\n## {name} = ({", ".join(R)})')
        for k in range(3):
            i, j = [m for m in range(3) if m != k]
            phi, delta = alexander([R[i], R[j]])
            tag = ''
            if delta is not None and not isinstance(delta, tuple):
                tag = '  [= L(-t)]' if sp.expand(delta - lm) == 0 else ''
                deg = sp.Poly(delta, t).degree()
                print(f'knot K_{k+1} (meridian r{k+1}): group <x,y,z | r{i+1}, r{j+1}>, phi = {phi}, '
                      f'Delta = {sp.expand(delta)} (degree {deg}){tag}')
            else:
                print(f'knot K_{k+1}: phi = {phi}, Delta = {delta}')
        # Tietze elimination of x through r1 = x * w^-1
        w = inverse(R[0][1:]) if R[0][0] == 'x' else None
        if w is not None:
            sub = {'x': w}
            r2 = cyc_reduce(substitute(R[1], sub))
            r3 = cyc_reduce(substitute(R[2], sub))
            print(f'x = {w} (from r1); in F(y,z): r2 -> {r2} (length {len(r2)}), r3 -> cyclically {r3} (length {len(r3)})')
            print(f'  exponent sums: r2 {exps(r2)}, r3 {exps(r3)}; '
                  f'det = {exps(r2)["y"]*exps(r3)["z"] - exps(r2)["z"]*exps(r3)["y"]}')


def perm_check(n=6):
    """Necessary condition for 'zYY and yyyZZ are both meridians of the same knot with group
    G = <y,z | yzyyZZyZZy>': an automorphism of G carries one to a conjugate of the other (or its
    inverse), so over all homomorphisms G -> S_n the cycle types of the two images have the same
    distribution."""
    from itertools import permutations
    from collections import Counter
    P = list(permutations(range(n)))
    def mul(a, b):  # apply a then b
        return tuple(b[a[i]] for i in range(n))
    def inv(a):
        r = [0] * n
        for i, v in enumerate(a):
            r[v] = i
        return tuple(r)
    def ev(w, im):
        e = tuple(range(n))
        for c in w:
            e = mul(e, im[c])
        return e
    def ctype(a):
        seen, ty = set(), []
        for i in range(n):
            if i not in seen:
                k, j = 0, i
                while j not in seen:
                    seen.add(j); j = a[j]; k += 1
                ty.append(k)
        return tuple(sorted(ty, reverse=True))
    ident = tuple(range(n))
    cO, cU, homs, surj = Counter(), Counter(), 0, 0
    for Y in P:
        Yi = inv(Y)
        for Z in P:
            im = {'y': Y, 'Y': Yi, 'z': Z, 'Z': inv(Z)}
            if ev('yzyyZZyZZy', im) != ident:
                continue
            homs += 1
            cO[ctype(ev('zYY', im))] += 1
            cU[ctype(ev('yyyZZ', im))] += 1
    print(f'# S_{n}: {homs} homomorphisms G -> S_{n}; cycle types of rho(zYY) and rho(yyyZZ):')
    for k in sorted(set(cO) | set(cU)):
        print(f'  {k}: zYY {cO[k]}, yyyZZ {cU[k]}')
    print(f'  distributions equal: {cO == cU}')


if __name__ == '__main__':
    main()
    print()
    perm_check(5)
    perm_check(6)
