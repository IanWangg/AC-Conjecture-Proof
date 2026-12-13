#!/usr/bin/env python3
"""Round 27 `nullsector`: the Fibonacci-mod-5 point does NOT lift to characteristic 0.

Input: the minimal primes over Q of the two-label T+U ideal (weights and t as variables), as written
by Singular (`minAssGTZ`, reduced std of each prime, one polynomial per line, "PRIME k" separators):
    python3 -B experiments/round26_nogo_btype.py 2 none DIR;  cd DIR;  Singular -q primes.sing
(primes.sing: see research/round-27-nullsector.md, section 3).

Criterion.  If x in k^n (k of characteristic p) is the specialisation of an A-valued solution, A a
domain of characteristic 0, then the generic point lies on some minimal prime P over Q and x lies on
V(P cap Z[vars]) mod p.  Every primitive integer multiple of an element of P lies in P cap Z[vars].
So if for EVERY minimal prime some primitive integer multiple of a basis element does not vanish at
x, then x is not such a specialisation (of any solution of T+U, a fortiori of T,U,T1,Lt).

usage: python3 -B experiments/round27_nullsector_nolift.py primes_Q.txt
"""
from __future__ import annotations

import re
import sys
import os
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import fib5_point, canon  # noqa: E402

TERM = re.compile(r"([+-]?)([^+-]+)")


def parse_poly(s):
    """Singular string over Q -> list of (Fraction coeff, {var: exp})."""
    s = s.replace(" ", "")
    out = []
    for sign, body in TERM.findall(s):
        coef = Fraction(1)
        mono = {}
        for fac in body.split("*"):
            if re.fullmatch(r"\d+(/\d+)?", fac):
                coef *= Fraction(fac)
            else:
                if "^" in fac:
                    v, e = fac.split("^")
                    mono[v] = mono.get(v, 0) + int(e)
                else:
                    mono[fac] = mono.get(fac, 0) + 1
        if sign == "-":
            coef = -coef
        out.append((coef, mono))
    return out


def primitive(terms):
    den = 1
    for c, _ in terms:
        den = den * c.denominator // gcd(den, c.denominator)
    ints = [(int(c * den), m) for c, m in terms]
    g = 0
    for c, _ in ints:
        g = gcd(g, abs(c))
    return [(c // g, m) for c, m in ints]


def value(F, terms, env):
    tot = 0
    for c, m in terms:
        x = F(c % F.p)
        for v, e in m.items():
            x = F.mul(x, F.pow(env[v], e))
        tot = F.add(tot, x)
    return tot


def env_of(pt):
    env = {}
    for col, v in pt.Vc.items():
        if canon(col) == col:
            env["V" + "".join(map(str, col))] = v
    for i, x in enumerate(pt.w):
        env[f"w{i}"] = x
    for i, x in enumerate(pt.t):
        env[f"t{i}"] = x
    return env


def main(fn):
    primes = []
    for line in open(fn):
        line = line.strip()
        if line.startswith("PRIME"):
            primes.append([])
        elif line:
            primes[-1].append(primitive(parse_poly(line)))
    print(f"{len(primes)} minimal primes over Q read from {fn}")
    allok = True
    for w1 in (1, 2, 3, 4):
        for sgn in (1, -1):
            pt = fib5_point(w1=w1, sgn=sgn)
            env = env_of(pt)
            blocked = []
            for k, P in enumerate(primes, 1):
                wit = None
                for g in P:
                    if value(pt.F, g, env) != 0:
                        wit = g
                        break
                blocked.append(wit is not None)
            n_ok = sum(blocked)
            print(f"  Fib5(w1={w1}, sgn={sgn}): primes excluded by a non-vanishing primitive element: "
                  f"{n_ok}/{len(primes)}")
            allok &= (n_ok == len(primes))
    print("Fib5 IS NOT A SPECIALISATION OF ANY CHARACTERISTIC-0 SOLUTION" if allok else "inconclusive")
    # negative control: the five F_2 points DO lift (round27_nullsector_lift.py), so for each of them at
    # least one prime must survive the criterion
    from round27_nullsector_groupeval import z2_point
    for k in range(1, 6):
        pt = z2_point(k)
        env = env_of(pt)
        surv = [i for i, P in enumerate(primes, 1) if all(value(pt.F, g, env) == 0 for g in P)]
        print(f"  control Z2_{k} (lifts): primes not excluded: {surv}")
        allok &= bool(surv)
    return allok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1]) else 1)
