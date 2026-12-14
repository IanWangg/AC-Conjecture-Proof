#!/usr/bin/env python3
"""Round 38 `stable`: which linear functionals of the three-colour normal forms are constant on B^3's classes, and
are they constant on the candidates?  (research/round-38-stable.md, section 3)

Input: files written by `round38_stable_tv3.py nf` (lines "tw V <normal form>", coefficients in F_p).  For each twist
separately, the normal forms of the reference files (B^3's classes) span an affine subspace A of the coefficient space
(monomials as coordinates).  A functional constant on A exists that separates a test normal form v iff v is not in A.
Reports dim A, the number of distinct normal forms, and for every test normal form whether it lies in A.
(Over F_p only: integral congruences such as Round 37's mod-5 relation are invisible at large p.)

  python3 -B round38_stable_tv3span.py --ref B3_1.txt[,B3_2.txt] --test CAND.txt[,...] [--char P]
"""
import argparse
import re
from collections import defaultdict

TERM = re.compile(r'([+-]?)([^+-]+)')


def parse(poly, p):
    """Singular output polynomial -> {monomial: coefficient mod p}."""
    out = defaultdict(int)
    s = poly.replace(" ", "")
    if s in ("0", "?"):
        return {} if s == "0" else None
    for sign, body in TERM.findall(s):
        parts = body.split("*")
        coef = 1
        mon = []
        for f in parts:
            if re.fullmatch(r'\d+', f):
                coef = coef * int(f) % p
            else:
                mon.append(f)
        if sign == "-":
            coef = -coef
        out["*".join(sorted(mon))] = (out["*".join(sorted(mon))] + coef) % p
    return {m: c for m, c in out.items() if c}


def read(files, p):
    data = defaultdict(list)
    for fn in files:
        for line in open(fn):
            q = line.split(None, 2)
            if len(q) < 3:
                continue
            v = parse(q[2].strip(), p)
            if v is not None:
                data[int(q[0])].append(v)
    return data


def rank_reduce(basis, v, p):
    """reduce v against an echelon basis {pivot: vector}; returns the reduced vector (dict)."""
    v = dict(v)
    for piv, b in basis.items():
        c = v.get(piv, 0)
        if c:
            for m, x in b.items():
                v[m] = (v.get(m, 0) - c * x) % p
                if not v[m]:
                    del v[m]
    return v


def add(basis, v, p):
    v = rank_reduce(basis, v, p)
    if not v:
        return False
    piv = min(v)
    inv = pow(v[piv], p - 2, p)
    v = {m: x * inv % p for m, x in v.items()}
    for q, b in basis.items():
        c = b.get(piv, 0)
        if c:
            for m, x in v.items():
                b[m] = (b.get(m, 0) - c * x) % p
                if not b[m]:
                    del b[m]
    basis[piv] = v
    return True


def sub(a, b, p):
    out = dict(a)
    for m, x in b.items():
        out[m] = (out.get(m, 0) - x) % p
        if not out[m]:
            del out[m]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True)
    ap.add_argument("--test", default="")
    ap.add_argument("--char", type=int, default=32003)
    a = ap.parse_args()
    p = a.char
    ref = read(a.ref.split(","), p)
    test = read([f for f in a.test.split(",") if f], p)
    for tw in sorted(ref):
        vs = ref[tw]
        distinct = {tuple(sorted(v.items())) for v in vs}
        base = vs[0]
        basis = {}
        for v in vs[1:]:
            add(basis, sub(v, base, p), p)
        mons = set(m for v in vs for m in v)
        print("tw=%d: %d reference normal forms, %d distinct, affine span of dimension %d, %d monomials" %
              (tw, len(vs), len(distinct), len(basis), len(mons)))
        tv = test.get(tw, [])
        inside = sum(1 for v in tv if not rank_reduce(basis, sub(v, base, p), p))
        if tv:
            print("   test normal forms at tw=%d: %d, inside the affine span: %d, outside: %d" %
                  (tw, len(tv), inside, len(tv) - inside))


if __name__ == "__main__":
    main()
