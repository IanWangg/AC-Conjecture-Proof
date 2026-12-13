#!/usr/bin/env python3
"""Round 29 `fourlabel`: membership certificates over Q with tracked denominators.

  make:   python3 -B round29_fourlabel_liftcert.py make <chart.sing> <target> <outdir> [--zero ...]
          Singular `lift` over Q writes cofactors c_i with  target = sum_i c_i g_i,  g_i the chart
          generators (optionally with extra generators --zero W.. = classes set to 0).
  check:  python3 -B round29_fourlabel_liftcert.py check <chart.sing> <target> <cofactor file> [--zero ...]
          multiplies the identity out in exact rational arithmetic (Python Fractions, no Groebner
          basis), and prints the lcm D of all denominators.  Then for every prime p not dividing D
          the identity reduces mod p, so target lies in the chart ideal over F_p (and over Z[1/D]).

For a target W_c (a self-odd class) this says: for p not dividing D, W_c vanishes identically on the
chart over every F_p-algebra; the D(W_c)-piece of the chart is empty at p.
"""
import argparse
import os
import re
import resource
import subprocess
import sys
import time
from fractions import Fraction


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(max(0, 10 - os.nice(0)))
    return f


def parse_poly(s):
    """Singular polynomial string over Q -> {monomial tuple((var, exp),...): Fraction}."""
    s = s.replace(" ", "").replace("\n", "")
    if s in ("0", ""):
        return {}
    P = {}
    for t in re.findall(r"[+-]?[^+-]+", s):
        sign = -1 if t.startswith("-") else 1
        t = t.lstrip("+-")
        coef = Fraction(1)
        mono = {}
        for fac in t.split("*"):
            if re.fullmatch(r"\d+/\d+", fac):
                a, b = fac.split("/")
                coef *= Fraction(int(a), int(b))
            elif re.fullmatch(r"\d+", fac):
                coef *= int(fac)
            else:
                mm = re.fullmatch(r"([A-Za-z]+\d*)(?:\^(\d+))?", fac)
                mono[mm.group(1)] = mono.get(mm.group(1), 0) + int(mm.group(2) or 1)
        key = tuple(sorted(mono.items()))
        P[key] = P.get(key, 0) + sign * coef
    return {k: v for k, v in P.items() if v}


def mul(P, Q):
    R = {}
    for m1, c1 in P.items():
        d1 = dict(m1)
        for m2, c2 in Q.items():
            d = dict(d1)
            for v, e in m2:
                d[v] = d.get(v, 0) + e
            k = tuple(sorted(d.items()))
            R[k] = R.get(k, 0) + c1 * c2
    return {k: v for k, v in R.items() if v}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("chart")
    ap.add_argument("target")
    ap.add_argument("out")
    ap.add_argument("--zero", default="")
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--timeout", type=int, default=2400)
    a = ap.parse_args()
    txt = open(a.chart).read()
    gens = re.search(r"ideal I = (.*?);\n", txt, re.S).group(1).replace("\n", "").split(",")
    extra = [z for z in a.zero.split(",") if z]
    base = os.path.basename(a.chart).replace(".sing", "")
    if a.mode == "make":
        os.makedirs(a.out, exist_ok=True)
        targets = a.target.split(",")
        L = ['< "%s";' % os.path.abspath(a.chart), "option(redSB);"]
        if extra:
            L.append("I = I, %s;" % ",".join(extra))
        L += ["int t0 = rtimer;", "matrix T = lift(I, ideal(%s));" % ",".join(targets),
              'print("@@LIFT " + string(rtimer - t0) + " rows " + string(nrows(T)) + " cols " + string(ncols(T)));',
              "int i; link l;"]
        for j, tg in enumerate(targets):
            cof = os.path.join(a.out, "%s_lift_%s.txt" % (base, tg))
            L += ['l = ":w %s";' % cof,
                  "for (i = 1; i <= nrows(T); i++) { if (T[i,%d] != 0) { write(l, string(i) + \" \" + string(T[i,%d])); } }" % (j + 1, j + 1),
                  "close(l);"]
        L.append("quit;")
        script = os.path.join(a.out, "%s_lift_%s.sing" % (base, "+".join(targets)))
        open(script, "w").write("\n".join(L) + "\n")
        t0 = time.time()
        try:
            pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                                timeout=a.timeout, preexec_fn=limits(a.memkb))
            out = pr.stdout + pr.stderr
        except subprocess.TimeoutExpired:
            print("TIMEOUT after %.0fs" % (time.time() - t0))
            return
        print(out[-500:].strip())
        print("wall %.1fs; cofactors in %s/%s_lift_<target>.txt" % (time.time() - t0, a.out, base))
    elif a.mode == "check":
        allg = gens + extra
        tot = {}
        D = 1
        n = 0
        for line in open(a.out):
            i, s = line.split(" ", 1)
            i = int(i)
            c = parse_poly(s)
            for v in c.values():
                D = D * v.denominator // __import__("math").gcd(D, v.denominator)
            g = parse_poly(allg[i - 1])
            for k, v in mul(c, g).items():
                tot[k] = tot.get(k, 0) + v
            n += 1
        tot = {k: v for k, v in tot.items() if v}
        target = parse_poly(a.target)
        ok = tot == target
        def factorint(n):
            f, d = {}, 2
            while d * d <= n:
                while n % d == 0:
                    f[d] = f.get(d, 0) + 1
                    n //= d
                d += 1
            if n > 1:
                f[n] = f.get(n, 0) + 1
            return f
        print("cofactors %d ; identity %s ; lcm of denominators D = %d = %s" % (
            n, "VERIFIED" if ok else "FAILS", D, factorint(D)))
    else:
        raise SystemExit("mode make|check")


if __name__ == "__main__":
    main()
