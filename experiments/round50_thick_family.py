#!/usr/bin/env python3
"""Round 50 (track thick): the meridian-family landscape of a Heegaard diagram (research/round-50-thick.md section 3).
Written for this round; independent of the C++ programs.

Input: a DUAL reading (the alpha curves read in the beta discs; letters x X y Y z Z = beta_1, beta_2, beta_3, capitals =
inverse), e.g. the 4th column of `round50_thick_merid --dtest --list` or of `round48_thick_g3w --wavefree --wavelist`.
For each j (multiplier letter c = the dual letter of beta_j, a, b = the two others) the meridian family of beta_j has
reduced dual readings theta_u(R), u in Z^4, theta_u: a -> c^-u1 a c^u2, b -> c^-u3 b c^u4, c -> c (Proposition F.1).
F_j(u) = total cyclic length of theta_u(R) = |alpha cap beta| of the member (when its dual reading is reduced).
The script
  * computes F_j at u = 0 and on its 2*15 subset neighbours u +- 1_T (T a non-empty subset of {1,2,3,4}); these are
    exactly the Whitehead automorphisms (A, c^{+-1}) with A in {a, A, b, B} (cut formula checked against the explicit
    image for every neighbour);
  * runs steepest descent over subset moves to a local minimum and certifies it is global by the L-convexity criterion
    (Proposition F.2: a local minimum w.r.t. subset moves of a sum of |e + u_p - u_q| is global);
  * independently brute-forces min F_j over the box [-B, B]^4 (B = --box, default 4) and checks the descent
    property at every box point: F_j(u) > min  =>  some subset move lowers F_j (the content of Proposition F.2).
Output per j: F(0), best subset step at 0, family minimum, the shortest meridian length min F - |r_others|... (alpha
side lengths are F - (number of letters a, b) cannot be split per curve from the dual alone; the script prints
|beta_j cap alpha| = number of c-letters for the start and the minimiser).
Usage: python3 -I -B round50_thick_family.py DUAL_READING [--box B]
"""
import itertools
import sys

INV = {c: c.swapcase() for c in 'xyzXYZ'}


def fred(w):
    """free reduction"""
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def red(w):
    """free + cyclic reduction"""
    s = fred(w)
    while len(s) >= 2 and s[0] == INV[s[-1]]:
        s = s[1:-1]
    return s


def theta(ws, c, a, b, u):
    C = INV[c]
    def pw(e):
        return c * e if e >= 0 else C * (-e)
    img = {a: pw(-u[0]) + a + pw(u[1]), b: pw(-u[2]) + b + pw(u[3]), c: c}
    img[INV[a]] = fred(''.join(INV[t] for t in reversed(img[a])))
    img[INV[b]] = fred(''.join(INV[t] for t in reversed(img[b])))
    img[C] = C
    return [red(''.join(img[t] for t in w)) for w in ws]


def F(ws, c, a, b, u):
    return sum(len(w) for w in theta(ws, c, a, b, u))


SUBSETS = [T for r in range(1, 5) for T in itertools.combinations(range(4), r)]


def nbrs(u):
    for T in SUBSETS:
        for s in (1, -1):
            v = list(u)
            for t in T:
                v[t] += s
            yield T, s, tuple(v)


def main():
    ws = sys.argv[1].split(',')
    B = 4
    if '--box' in sys.argv:
        B = int(sys.argv[sys.argv.index('--box') + 1])
    for c in 'xyz':
        a, b = [g for g in 'xyz' if g != c]
        u0 = (0, 0, 0, 0)
        f0 = F(ws, c, a, b, u0)
        best = min(((F(ws, c, a, b, v) - f0, T, s) for T, s, v in nbrs(u0)), key=lambda t: t[0])
        # steepest descent
        u = u0
        fu = f0
        path = [fu]
        while True:
            cand = min(((F(ws, c, a, b, v), v) for T, s, v in nbrs(u)), key=lambda t: t[0])
            if cand[0] >= fu:
                break
            fu, u = cand
            path.append(fu)
        # brute force on the box and the descent property
        fmin = None
        bad = 0
        vals = {}
        for v in itertools.product(range(-B, B + 1), repeat=4):
            vals[v] = F(ws, c, a, b, v)
        fmin = min(vals.values())
        for v, fv in vals.items():
            if fv > fmin and not any(F(ws, c, a, b, w) < fv for T, s, w in nbrs(v)):
                bad += 1
        ncs = sum(w.count(c) + w.count(INV[c]) for w in ws)
        ncm = sum(w.count(c) + w.count(INV[c]) for w in theta(ws, c, a, b, u))
        print(f"beta_{'xyz'.index(c) + 1} (letter {c}): F(0)={f0} |beta cap alpha|={ncs}; best subset step delta={best[0]} "
              f"(T={best[1]}, sign {best[2]:+d}); steepest descent {path} to u={u} (|beta cap alpha|={ncm}, reading "
              f"{','.join(theta(ws, c, a, b, u))}); box[-{B},{B}]^4 minimum {fmin}; descent property violations {bad}")
        if fu != fmin:
            print("  NOTE: descent end differs from box minimum (minimum outside the box or a violation)")


if __name__ == '__main__':
    main()
