#!/usr/bin/env python3
"""Round 28 `charp`: the points of a zero-dimensional chart  W_c = 1, w0 invertible  (output of
`round28_charp_split.py <weight-free chart> wc1:<Wc> --points`), checked independently of Singular.

For every minimal prime printed by Singular (@@PRIME lines) and every point over F_p or F_{p^2}:
  1. solve the prime (reduced degrevlex basis: one quadratic in one variable, the rest linear);
  2. verify the move equations at the point directly: U, T1, L~ templates (m^6 colourings) and the
     written-out T template (m^9), via round27_nullsector_verp (round25 templates, no Singular);
  3. (p = 7) identify the point with Round 27's Ver_7^+ (round27_nullsector_core.ver7_point, w2 = w-scale)
     up to a permutation of labels respecting t, Galois conjugation, the (e2, e3) signs and the sign
     gauge V(c) -> V(c) prod_{nodes x of c} eps(triad_x) (eps: admissible triads -> +-1), by solving the
     gauge equations over F_2 exactly;
  4. evaluate the state sum (round27_nullsector_core.statesum) on the named polyhedra (B^3 spines,
     Y3/Y5/Y7/Y9, torsion controls, lens spaces).

  python3 -B experiments/round28_charp_identify.py <chart.sing> <wc1 .out> <signs> [--noT] [--nosums]
"""
import argparse
import itertools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import GF, SP, Point, canon, node_triads, statesum, ver7_point, fib5_point, test_set  # noqa
from round27_nullsector_verp import check_small_templates, check_T_fast  # noqa: E402


def parse_classes(txt):
    """W index -> canonical key (c01,c02,c03,c12,c13,c23) from the header  //   Wk = |a b c; f e d|."""
    out = {}
    for m in re.finditer(r"//   W(\d+) = \|(\d) (\d) (\d); (\d) (\d) (\d)\|", txt):
        k = int(m.group(1))
        a, b, c, f, e, d = (int(m.group(i)) for i in range(2, 8))
        key = (a, b, d, c, e, f)          # round25_kingtv_core.ColourSet.class_name, trivial involution
        assert canon(key) == key, key
        out[k] = key
    return out


def parse_poly(s, p):
    """'W34-2*W58+3' -> {monomial (tuple of (var, exp)) : coeff mod p}."""
    s = s.replace(" ", "")
    terms = re.findall(r"[+-]?[^+-]+", s)
    P = {}
    for t in terms:
        sign = -1 if t.startswith("-") else 1
        t = t.lstrip("+-")
        coef = 1
        mono = []
        for fac in t.split("*"):
            if re.fullmatch(r"\d+", fac):
                coef *= int(fac)
            else:
                mm = re.fullmatch(r"([A-Za-z]+\d*)(?:\^(\d+))?", fac)
                mono.append((mm.group(1), int(mm.group(2) or 1)))
        key = tuple(sorted(mono))
        P[key] = (P.get(key, 0) + sign * coef) % p
    return {k: v for k, v in P.items() if v}


def solve_prime(gens, F):
    """all points (dict var -> F-element) of a zero-dimensional prime given by a reduced basis."""
    p = F.p
    polys = [parse_poly(g, p) for g in gens]
    quad = [P for P in polys if max(sum(e for _, e in m) for m in P) == 2]
    lin = [P for P in polys if max(sum(e for _, e in m) for m in P) == 1]
    assert len(quad) + len(lin) == len(polys)
    roots = [{}]
    if quad:
        assert len(quad) == 1, "only one quadratic generator handled"
        Q = quad[0]
        vs = {v for m in Q for v, _ in m}
        assert len(vs) == 1
        z = vs.pop()
        a2 = Q.get(((z, 2),), 0)
        a1 = Q.get(((z, 1),), 0)
        a0 = Q.get((), 0)
        assert a2 == 1
        disc = F.sub(F(a1 * a1), F(4 * a0))
        r = F.sqrt(disc)
        assert r is not None and F.mul(r, r) == disc
        half = F.inv(F(2))
        roots = []
        for sg in (r, F.neg_t[r]):
            roots.append({z: F.mul(F.sub(sg, F(a1)), half)})
    pts = []
    for rt in roots:
        val = dict(rt)
        for P in lin:
            # leading (unknown) variable: the one not yet valued with a pure linear monomial
            unknown = [m[0][0] for m in P if len(m) == 1 and m[0][1] == 1 and m[0][0] not in val]
            assert len(unknown) == 1, (P, unknown)
            x = unknown[0]
            cx = P[((x, 1),)]
            rest = 0
            for m, c in P.items():
                if m == ((x, 1),):
                    continue
                term = F(c)
                for v, e in m:
                    term = F.mul(term, F.pow(val[v], e))
                rest = F.add(rest, term)
            val[x] = F.mul(F.neg_t[rest], F.inv(F(cx)))
        pts.append(val)
    return pts


def gauge_solvable(ratios):
    """ratios: list of (node triads (4-list), bit) ; solve sum_x eps(triad_x) = bit over F_2."""
    triads = sorted({t for tri, _ in ratios for t in tri})
    idx = {t: i for i, t in enumerate(triads)}
    rows = []
    for tri, bit in ratios:
        v = 0
        for t in tri:
            v ^= 1 << idx[t]
        rows.append((v, bit))
    # Gaussian elimination over F_2
    piv = {}
    for v, b in rows:
        for pb in sorted(piv, reverse=True):
            if v >> pb & 1:
                v ^= piv[pb][0]
                b ^= piv[pb][1]
        if v == 0:
            if b:
                return False
            continue
        hb = v.bit_length() - 1
        piv[hb] = (v, b)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("out")
    ap.add_argument("signs")
    ap.add_argument("--noT", action="store_true")
    ap.add_argument("--nosums", action="store_true")
    a = ap.parse_args()
    txt = open(a.chart).read()
    p = int(re.search(r"ring r = (\d+),", txt).group(1))
    classes = parse_classes(txt)
    out = open(a.out).read()
    primes = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
    deg2 = any(int(v) == 2 for _, v, _ in primes)
    F = GF(p, 2) if (deg2 or p in (5, 7)) else GF(p)
    tsign = [1 if ch == "+" else -1 for ch in a.signs]
    allpts = []
    for i, v, g in primes:
        for val in solve_prime(g.split(","), F):
            allpts.append((int(i), val))
    print("chart %s  p=%d  primes %d  points %d" % (os.path.basename(a.chart), p, len(primes), len(allpts)))
    tests = [] if a.nosums else [(nm, d) for nm, d, meta in test_set(fqw_max=0, with_enum=False)]
    keep = ("abalone", "Bing", "Y7_statesum", "Y3_kingtv", "Y5_kingtv", "Y7_kingtv", "Y9_kingtv", "FQW_5.28.136",
            "V2_2_thick", "V2_9_thick",
            "C1_H1_3_tw2", "C1_H1_4_tw0", "C1_H1_5_tw0", "C2_H1_2_tw0", "C2_H1_3_tw0", "L72_King", "L83_King")
    tests = [(nm, d) for nm, d in tests if nm in keep]
    sps = [(nm, SP(d, nm)) for nm, d in tests]
    results = []
    for i, val in allpts:
        Vv = {classes[k]: val.get("W%d" % k, 0) for k in classes}
        w = [val["w0"], val["w1"], val["w2"]]
        pt = Point(F, 3, {k: x for k, x in Vv.items() if x}, w, [F(s) for s in tsign], name="prime%d" % i)
        rec = {"prime": i, "w": [F.fmt(x) for x in w], "support": sum(1 for x in Vv.values() if x)}
        res = check_small_templates(pt)
        rec["U"], rec["T1"], rec["Lt"] = res["U"][1], res["T1"][1], res["Lt"][1]
        if not a.noT:
            rec["T"] = check_T_fast(pt)[1]
        rec["B"] = sorted({F.fmt(pt.bubble(t)) for t in pt.supported_triads()})
        # decoupled trivial sectors: a label x with V(x^6) != 0 while every other class with a node
        # triad (x,x,x) vanishes; then V(x^6) = 1/w(x) is a separate 1-label solution and the point is
        # the sum  P' (+) triv_x  with P' = the point with V(x^6) := 0  (state sums add for connected P)
        dec = []
        for x in range(3):
            allx = (x,) * 6
            if Vv.get(allx, 0) and all(Vv[k] == 0 for k in Vv if k != allx and (x, x, x) in node_triads(k)):
                dec.append({"label": x, "V": F.fmt(Vv[allx]), "is_inv_w": F.mul(Vv[allx], w[x]) == F(1)})
        rec["decoupled"] = dec
        # identification of P' (= the point minus its decoupled trivial sectors) with a reference
        # null-sector point on a subset of the labels: Ver_7^+ (p = 7, 3 labels) or Fib5 (p = 5,
        # 2 labels), up to label maps respecting t, the reference parameters and the sign gauge
        Vp = {k: (0 if any(k == (d["label"],) * 6 for d in dec) else x) for k, x in Vv.items()}
        supp = sorted({c for k, x in Vp.items() if x for c in k})
        rec["support_labels"] = supp
        refs = []
        if p == 7:
            for n in range(1, 7):
                for sgn, e2, e3 in itertools.product((1, -1), repeat=3):
                    refs.append(("Ver7+", (n, sgn, e2, e3), ver7_point(w2=n, sgn=sgn, e2=e2, e3=e3)))
        if p == 5:
            for n in range(1, 5):
                for sgn in (1, -1):
                    refs.append(("Fib5", (n, sgn), fib5_point(w1=n, sgn=sgn)))
        ident = []
        for nm, par, q in refs:
            if q.F.q != F.q or q.F.nr != F.nr:
                continue
            for sig in itertools.permutations(range(3), q.m):        # reference label i -> chart label sig[i]
                if sorted(sig) != supp:
                    continue
                if any(tsign[sig[i]] != (1 if q.t[i] == F(1) else -1) for i in range(q.m)):
                    continue
                if any(q.w[j] != w[sig[j]] for j in range(q.m)):
                    continue
                inv = {sig[j]: j for j in range(q.m)}
                ok = True
                ratios = []
                for key, x in Vp.items():
                    if any(c not in inv for c in key):
                        if x:
                            ok = False
                            break
                        continue
                    y = q.V(tuple(inv[c] for c in key))
                    if (x == 0) != (y == 0):
                        ok = False
                        break
                    if x:
                        r = F.mul(x, F.inv(y))
                        if r == F(1):
                            ratios.append((node_triads(key), 0))
                        elif r == F(p - 1):
                            ratios.append((node_triads(key), 1))
                        else:
                            ok = False
                            break
                if ok and gauge_solvable(ratios):
                    ident.append({"ref": nm, "par": par, "perm": sig})
        rec["matches"] = ident
        if sps:
            rec["Z"] = {nm: F.fmt(statesum(P, pt)) for nm, P in sps}
        results.append(rec)
        print(json.dumps(rec), flush=True)
    n_ok = sum(1 for r in results if r["U"] == r["T1"] == r["Lt"] == 0 and r.get("T", 0) == 0)
    n_id = sum(1 for r in results if r["matches"] and not r["decoupled"])
    n_idd = sum(1 for r in results if r["matches"] and r["decoupled"] and all(d["is_inv_w"] for d in r["decoupled"]))
    n_triv = sum(1 for r in results if not r["support_labels"] and r["decoupled"] and all(d["is_inv_w"] for d in r["decoupled"]))
    print("SUMMARY points %d  move-equations-verified %d  reference (gauge) %d  reference (+) trivial sector %d  "
          "trivial sectors only %d  other %d" % (len(results), n_ok, n_id, n_idd, n_triv,
                                                 len(results) - n_id - n_idd - n_triv))


if __name__ == "__main__":
    main()
