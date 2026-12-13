#!/usr/bin/env python3
"""Round 25, track `crossed`: Barmak's pair at the Q** level.

Barmak (AGT 25 (2025) 345-355) shows that
    B1 = <x,y | [x,y], 1>   and   B2 = <x,y | r1, r2>,
    r1 = [x,[x,y^-1]]^2 y [y^-1,x] y^-1,   r2 = [x,[[y^-1,x],x]],   [u,v] = u v u^-1 v^-1,
are simple homotopy equivalent but not Q*-equivalent.  Fernandez (Trans. AMS 377 (2024),
Example 3.4) proves B1 ~ B2 under Q** by a computer search (Morse matchings).

This script does the following, exactly and reproducibly:
  1. checks Barmak's winding polynomials P_r1 = 1 - 2(X-1)Y^-1, P_r2 = -(X-1)^2 Y^-1
     in two independent ways (Fox derivatives; winding numbers of the lattice path);
  2. stabilizes B2 by z and realises the 3x3 Cohn-type commutator
        I + v u^T = [I + v e3^T, I + e3 u^T],  v = (2, X-1, 0),  u = ((X-1)Y^-1, -2Y^-1, 0),
     (an explicit elementary factorization in E_3(Z[X^pm,Y^pm]) of Evans' matrix^-1 (+) 1,
     cf. Suslin) by 37 explicit Q-moves; writes the move list as a certificate in the format
     of experiments/round24_coordinator_acverify.py (target = the exact final tuple);
  3. checks that the final tuple (u1,u2,u3) has relation-module images (1,0),(0,0),(0,1),
     the images of ([x,y], 1, z);
  4. checks, by an explicit homomorphism F(x,y,z) -> S5 evaluated on the full words, that
     u1 and u3 map to the identity while u2 does not.  Hence u2 is NOT in the normal closure
     of {u1,u3}: the "redundant relator" cleanup is impossible for this realization.

Usage:  python3 experiments/round25_crossed_barmak.py OUT_PREFIX
writes OUT_PREFIX_e3_cert.json and OUT_PREFIX_summary.json; exit code 0 iff all checks pass.
"""
import json
import sys


# ---------------------------------------------------------------- free group words
def inv_letter(c):
    return c.lower() if c.isupper() else c.upper()


def red(w):
    out = []
    for c in w:
        if out and out[-1] == inv_letter(c):
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def inv(w):
    return "".join(inv_letter(c) for c in reversed(w))


def mul(*ws):
    return red("".join(ws))


def conj(g, w):
    return red(g + w + inv(g))


def comm(u, v):
    return red(u + v + inv(u) + inv(v))


# ---------------------------------------------------------------- Laurent polynomials Z[X^pm,Y^pm]
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0:
            del r[k]
    return r


def mono(i, j, c=1):
    return {(i, j): c}


def fox(w, gen):
    """image of the Fox derivative d w / d gen in Z[Z^2]  (x->X, y->Y, every other letter -> 1)."""
    r = {}
    a = b = 0
    for c in w:
        if c == gen:
            r = padd(r, mono(a, b))
        if c.lower() == "x":
            a += 1 if c == "x" else -1
        elif c.lower() == "y":
            b += 1 if c == "y" else -1
        if c == gen.upper():
            r = padd(r, mono(a, b), -1)
    return r


def div_Xm1(p):
    """exact division of a Laurent polynomial by (X - 1)."""
    rows = {}
    for (i, j), v in p.items():
        rows.setdefault(j, {})[i] = v
    q = {}
    for j, row in rows.items():
        prev = 0
        for i in range(min(row), max(row) + 1):
            cur = prev - row.get(i, 0)  # s_i = s_{i-1} - row_i
            if cur:
                q[(i, j)] = cur
            prev = cur
        if prev != 0:
            raise ValueError("not divisible by X-1")
    return q


def module_image(w):
    """coordinates (alpha, beta) of w in N3/[N3,N3] = Z[Z^2] [c] + Z[Z^2] [z],
    N3 = ker(F(x,y,z) -> Z^2), c = [x,y]; uses d/dy -> (X-1) alpha, d/dz -> beta."""
    return div_Xm1(fox(w, "y")), fox(w, "z")


def winding_polynomial(w):
    """Barmak's winding invariant of w in [F2,F2] (letters other than x,y ignored), computed
    from winding numbers of the lattice path around the points (i+1/2, j+1/2):
    a vertical ray upward from (i+1/2, j+1/2) meets the horizontal unit edges [i,i+1] x {k}, k > j;
    a step x^-1 there counts +1, a step x counts -1 (counterclockwise = +1)."""
    a = b = 0
    edges = {}  # (i,k) -> signed count of horizontal traversals of edge [i,i+1]x{k}
    for c in w:
        if c == "x":
            edges[(a, b)] = edges.get((a, b), 0) - 1
            a += 1
        elif c == "X":
            a -= 1
            edges[(a, b)] = edges.get((a, b), 0) + 1
        elif c == "y":
            b += 1
        elif c == "Y":
            b -= 1
    if (a, b) != (0, 0):
        raise ValueError("not in the commutator subgroup")
    P = {}
    if not edges:
        return P
    ks = [k for (_, k) in edges]
    kmin = min(ks)
    for (i, k), v in edges.items():
        if v == 0:
            continue
        for j in range(kmin - 1, k):  # points with j < k lie below the edge
            P[(i, j)] = P.get((i, j), 0) + v
    return {k: v for k, v in P.items() if v != 0}


def pstr(p):
    if not p:
        return "0"
    out = []
    for (i, j), v in sorted(p.items()):
        m = ("X^%d" % i if i not in (0, 1) else ("X" if i == 1 else "")) + \
            ("Y^%d" % j if j not in (0, 1) else ("Y" if j == 1 else ""))
        out.append("%+d%s" % (v, ("*" + m) if m else ""))
    return " ".join(out)


# ---------------------------------------------------------------- tuples with a move log
class Tup:
    def __init__(self, rels):
        self.t = [red(r) for r in rels]
        self.moves = []

    def conj(self, i, g):
        g = red(g)
        if g:
            self.t[i] = conj(g, self.t[i])
            self.moves.append({"op": "conj", "i": i, "w": g})

    def mulrel(self, i, j, sign=1, side="R"):
        o = self.t[j] if sign == 1 else inv(self.t[j])
        self.t[i] = red(self.t[i] + o) if side == "R" else red(o + self.t[i])
        self.moves.append({"op": "mul", "i": i, "j": j, "side": side, "sign": sign})

    def mulconj(self, i, j, g, sign=1):
        """r_i <- r_i * (g r_j^sign g^-1)"""
        self.conj(j, g)
        self.mulrel(i, j, sign, "R")
        self.conj(j, inv(g))

    def stab(self, z):
        self.t.append(z)
        self.moves.append({"op": "stab", "z": z})


def lift(i, j):
    return ("x" * i if i > 0 else "X" * (-i)) + ("y" * j if j > 0 else "Y" * (-j))


def terms_of(poly):
    out = []
    for (i, j), v in sorted(poly.items()):
        for _ in range(abs(v)):
            out.append((lift(i, j), 1 if v > 0 else -1))
    return out


# ---------------------------------------------------------------- permutations (GAP convention)
def pmul_perm(p, q):
    """GAP product p*q: first p then q (right action); permutations as tuples on 0..n-1."""
    return tuple(q[p[i]] for i in range(len(p)))


def pinv_perm(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def cycles_to_perm(cycles, n):
    p = list(range(n))
    for cyc in cycles:
        for k, a in enumerate(cyc):
            p[a - 1] = cyc[(k + 1) % len(cyc)] - 1
    return tuple(p)


def eval_word(w, images, n):
    e = tuple(range(n))
    r = e
    for c in w:
        g = images[c.lower()]
        r = pmul_perm(r, g if c.islower() else pinv_perm(g))
    return r


def main():
    out_prefix = sys.argv[1] if len(sys.argv) > 1 else "round25_crossed_barmak"
    ok = True
    summary = {}

    c = comm("x", "y")
    r1 = mul(comm("x", comm("x", "Y")), comm("x", comm("x", "Y")), "y", comm("Y", "x"), "Y")
    r2 = comm("x", comm(comm("Y", "x"), "x"))
    summary["r1"], summary["r2"] = r1, r2

    # 1. winding polynomials, two ways
    t = {(1, 0): 1, (0, 0): -1}  # X - 1
    P1_expected = padd({(0, 0): 1}, {(1, -1): -2, (0, -1): 2})  # 1 - 2(X-1)Y^-1
    P2_expected = {(0, -1): -1, (1, -1): 2, (2, -1): -1}  # -(X-1)^2 Y^-1
    for name, w, exp in (("c", c, {(0, 0): 1}), ("r1", r1, P1_expected), ("r2", r2, P2_expected)):
        a, b = module_image(w)
        wp = winding_polynomial(w)
        good = (a == exp and b == {} and wp == exp)
        ok &= good
        summary["P_" + name] = {"fox": pstr(a), "winding": pstr(wp), "ok": good}

    # 2. stabilize and realise the Cohn-type commutator [A', B']
    T = Tup([r1, r2])
    T.stab("z")
    u1 = {(1, -1): 1, (0, -1): -1}   # (X-1)Y^-1
    u2 = {(0, -1): -2}               # -2Y^-1
    v1 = {(0, 0): 2}                 # 2
    v2 = t                           # X-1
    neg = lambda p: {k: -v for k, v in p.items()}

    def B(sgn):  # row3 += sgn*(u1 row1 + u2 row2)
        T_ = T
        for poly, j in ((u1, 0), (u2, 1)):
            for g, s in terms_of(poly if sgn > 0 else neg(poly)):
                T_.mulconj(2, j, g, s)

    def A(sgn):  # row1 += sgn*v1 row3, row2 += sgn*v2 row3
        for poly, i in ((v1, 0), (v2, 1)):
            for g, s in terms_of(poly if sgn > 0 else neg(poly)):
                T.mulconj(i, 2, g, s)

    stages = []
    for step, (f, s) in enumerate(((B, -1), (A, -1), (B, 1), (A, 1))):
        f(s)
        stages.append([[pstr(x) for x in module_image(w)] for w in T.t])
    summary["stage_module_images"] = stages
    final = list(T.t)
    imgs = [module_image(w) for w in final]
    target_imgs = [({(0, 0): 1}, {}), ({}, {}), ({}, {(0, 0): 1})]
    good = imgs == target_imgs
    ok &= good
    summary["final_lengths"] = [len(w) for w in final]
    summary["final_module_images_ok"] = good
    summary["number_of_moves"] = len(T.moves)

    cert = {"start": [r1, r2], "generators": "xy", "stable": True, "moves": T.moves, "target": final,
            "comment": "Round 25 crossed: Q-moves realising the E3 factorization of Evans^-1 (+) 1 on "
                       "Barmak's B2 stabilized by z; target is the exact final tuple, NOT B1."}
    with open(out_prefix + "_e3_cert.json", "w") as f:
        json.dump(cert, f)

    # 4. explicit homomorphism F(x,y,z) -> S5 killing u1, u3 but not u2.
    # G_w = <x,y,w | r1 = y^-1 w^4 y, w = r2 [y^-1 w^2 y, x]> -> S5 found by GAP (index-5 subgroup):
    n = 5
    sx = cycles_to_perm([(1, 2, 5, 4, 3)], n)
    sy = cycles_to_perm([(1, 2), (3, 4, 5)], n)
    sw = cycles_to_perm([(1, 2, 4)], n)
    imgs_xyw = {"x": sx, "y": sy, "w": sw}
    e = tuple(range(n))
    # check the G_w relators
    rel_a = mul(inv(r1), "Y", "wwww", "y")
    rel_b = mul("W", r2, comm(mul("Y", "ww", "y"), "x"))
    gw_ok = eval_word(rel_a, imgs_xyw, n) == e and eval_word(rel_b, imgs_xyw, n) == e \
        and eval_word("w", imgs_xyw, n) != e
    # z = z1 * V(r)^-1, z1 = y^-1 w^2 y, V(r) = (^Y r1)(^xY r1^-1)(^Y r2)^2  (the B'^-1 multiplier)
    z1_img = eval_word(mul("Y", "ww", "y"), imgs_xyw, n)
    V = mul(conj("Y", r1), conj("xY", inv(r1)), conj("Y", r2), conj("Y", r2))
    V_img = eval_word(V, imgs_xyw, n)
    sz = pmul_perm(z1_img, pinv_perm(V_img))
    imgs_xyz = {"x": sx, "y": sy, "z": sz}
    ev = [eval_word(w, imgs_xyz, n) for w in final]
    sep_ok = ev[0] == e and ev[2] == e and ev[1] != e
    ok &= gw_ok and sep_ok
    summary["S5_check"] = {"G_w_relators_and_w_nontrivial": gw_ok,
                           "u1_trivial": ev[0] == e, "u3_trivial": ev[2] == e, "u2_nontrivial": ev[1] != e,
                           "images": {"x": [i + 1 for i in sx], "y": [i + 1 for i in sy], "z": [i + 1 for i in sz]},
                           "u2_image": [i + 1 for i in ev[1]]}
    summary["all_ok"] = ok
    with open(out_prefix + "_summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("stage_module_images",)}, indent=1))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
