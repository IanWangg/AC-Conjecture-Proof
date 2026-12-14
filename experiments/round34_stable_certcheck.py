#!/usr/bin/env python3
"""Round 34 `stable`: independent check of a unit-ideal result.  Singular's lift gives polynomials M_i with
sum_i M_i * g_i = 1 for the generators g_i of the ideal `Iloc` of a chart script; this script re-reads the
generators from the .sing file and the certificate, multiplies out in pure Python over F_p and checks that the
sum is exactly 1.

  python3 -B round34_stable_certcheck.py SCRIPT.sing CERT.txt P
"""
import re
import sys


def parse_poly(s, p):
    s = s.replace(" ", "").replace("(", "").replace(")", "")
    if not s:
        return {}
    terms = re.findall(r'[+-]?[^+-]+', s)
    out = {}
    for t in terms:
        sign = 1
        if t[0] in "+-":
            sign = -1 if t[0] == "-" else 1
            t = t[1:]
        coef = 1
        mono = {}
        for f in t.split("*"):
            if re.fullmatch(r'\d+', f):
                coef = coef * int(f)
            else:
                m = re.fullmatch(r'([A-Za-z]\w*?)(?:\^(\d+))?', f)
                assert m, (f, t)
                mono[m.group(1)] = mono.get(m.group(1), 0) + int(m.group(2) or 1)
        key = tuple(sorted(mono.items()))
        out[key] = (out.get(key, 0) + sign * coef) % p
    return {k: v for k, v in out.items() if v}


def mul(A, B, p):
    out = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            m = dict(ka)
            for x, e in kb:
                m[x] = m.get(x, 0) + e
            key = tuple(sorted(m.items()))
            out[key] = (out.get(key, 0) + va * vb) % p
    return {k: v for k, v in out.items() if v}


def main():
    script, cert, p = sys.argv[1], sys.argv[2], int(sys.argv[3])
    txt = open(script).read()
    a = txt.index("ideal Iloc =") + len("ideal Iloc =")
    b = txt.index(";", a)
    gens = [g for g in txt[a:b].replace("\n", "").split(",")]
    G = [parse_poly(g, p) for g in gens]
    total = {}
    n = 0
    for ln in open(cert):
        if not ln.strip() or ln.startswith("#"):
            continue
        i, poly = ln.split(" ", 1)
        M = parse_poly(poly.strip(), p)
        prod = mul(M, G[int(i) - 1], p)
        for k, v in prod.items():
            total[k] = (total.get(k, 0) + v) % p
        n += 1
    total = {k: v for k, v in total.items() if v}
    ok = total == {(): 1}
    print("generators %d, certificate entries %d, sum_i M_i g_i == 1 over F_%d: %s" % (len(G), n, p, ok))
    if not ok:
        print("residual terms:", len(total))


if __name__ == "__main__":
    main()
