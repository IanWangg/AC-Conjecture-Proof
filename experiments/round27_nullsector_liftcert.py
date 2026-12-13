#!/usr/bin/env python3
"""Round 27 nullsector: exact verification of an ideal-membership certificate
        target = sum_i c_i * I[i]      in Q[vars],
where I[i] are the generators of a chart file (round26_nilpotent_gen.py, over Q) and the cofactors
c_i were produced by Singular's lift() (file format: first line the target polynomial, then lines
"i ; c_i" with 1-based generator indices).  The check multiplies out with Fractions and does not
use any Groebner basis.  It also reports the primes dividing the common denominator of the c_i.

  python3 -B experiments/round27_nullsector_liftcert.py <chart.sing> <cert.txt> [<cert2.txt> ...]
"""
import os
import sys
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_ver7lift import parse_chart, parse_poly  # noqa: E402


def to_dict(terms):
    d = {}
    for c, mono in terms:
        key = tuple(sorted(mono))
        d[key] = d.get(key, 0) + c
    return {k: v for k, v in d.items() if v != 0}


def mul(a, b):
    out = {}
    for ka, ca in a.items():
        for kb, cb in b.items():
            e = {}
            for i, x in ka + kb:
                e[i] = e.get(i, 0) + x
            key = tuple(sorted(e.items()))
            out[key] = out.get(key, 0) + ca * cb
    return {k: v for k, v in out.items() if v != 0}


def add_to(acc, b):
    for k, v in b.items():
        acc[k] = acc.get(k, 0) + v
        if acc[k] == 0:
            del acc[k]


def primes_of(n):
    out, q = [], 2
    while q * q <= n:
        while n % q == 0:
            if q not in out:
                out.append(q)
            n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def main():
    chart = sys.argv[1]
    cls, names, gens, head = parse_chart(chart)
    print(head)
    idx = {n: i for i, n in enumerate(names)}
    G = [to_dict(parse_poly(g, idx)) for g in gens]
    allok = True
    for cert in sys.argv[2:]:
        lines = [ln.strip() for ln in open(cert) if ln.strip()]
        target = to_dict(parse_poly(lines[0], idx))
        acc = {}
        den = 1
        for ln in lines[1:]:
            i, c = ln.split(";")
            cd = to_dict(parse_poly(c, idx))
            for v in cd.values():
                den = den * Fraction(v).denominator // gcd(den, Fraction(v).denominator)
            add_to(acc, mul(cd, G[int(i) - 1]))
        add_to(acc, {k: -v for k, v in target.items()})
        ok = not acc
        allok &= ok
        print("%s: target %s = sum of %d multiples of generators: %s; common denominator %d (primes %s)" % (
            os.path.basename(cert), lines[0], len(lines) - 1, "VERIFIED" if ok else "FAILED (%d terms left)" % len(acc),
            den, primes_of(den)))
    print("ALL CERTIFICATES VERIFIED" if allok else "SOME CERTIFICATE FAILED")


if __name__ == "__main__":
    main()
