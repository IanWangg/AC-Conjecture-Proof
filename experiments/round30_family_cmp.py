#!/usr/bin/env python3
"""Round 30, track `family`: compare the exact T(m>=3,.) partner slopes of experiments/round30_family_tmsol.py
(Python, exact, with cusp-class lifting) with the per-slope C++ engine experiments/round29_bridges_mslopes.cpp
(exhaustive up to slope height H, all m in its --H list).

Normalisation (both sides): a junction is recorded as (m, twist slope) with m >= 3 and some member with
|n| > m (T(m,|n|), m the smaller exponent).  C++: elliptic slopes always qualify (their progressions contain
|n| > m); hyperbolic slopes qualify if one solution has |n| > m.  Python: cusp lifts always; F-lifts if
|n| > m.  Only depth-0 families of the C++ output are compared; comparison restricted to m <= MMAX and slope
height <= H (the C++ ranges).

usage: python3 round30_family_cmp.py PY_OUTPUT CPP_OUTPUT[.gz] [--mmax 7] [--H 400] [--prefix NAME]
"""
import gzip
import re
import sys


def parse_py(fn):
    fams = {}
    cur = None
    for line in open(fn):
        m = re.match(r'FAMILY (\S+) ', line)
        if m:
            cur = m.group(1)
            fams[cur] = set()
            continue
        m = re.match(r'\s+PARTNER m=(\d+) slope \((-?\d+), (-?\d+)\) kind=(\S+)(?: n=(-?\d+))?', line)
        if m and cur:
            mm, u1, u2, kind, n = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5)
            if kind == 'F' and abs(int(n)) < mm:
                continue
            fams[cur].add((mm, (u1, u2)))
    return fams


def parse_cpp(fn):
    op = gzip.open if fn.endswith('.gz') else open
    fams = {}
    cur = None
    for line in op(fn, 'rt'):
        m = re.match(r'FAMILY (\S+) T\(\d+,\d+\) depth (\d+)', line)
        if m:
            cur = m.group(1) if m.group(2) == '0' else None
            if cur:
                fams[cur] = set()
            continue
        m = re.match(r'\s+\[m=(\d+)\] SLOPE u=\((-?\d+),(-?\d+)\) eps=\S+ N=\S+ (\S+).*solutions: (.*)$', line)
        if m and cur:
            mm = int(m.group(1))
            if mm < 3:
                continue
            u = (int(m.group(2)), int(m.group(3)))
            ell = m.group(4).startswith('elliptic')
            ns = [int(z) for z in re.findall(r'\(n=(-?\d+)\)', m.group(5))]
            if ell or any(abs(z) > mm for z in ns):
                fams[cur].add((mm, u))
    return fams


def main():
    a = sys.argv[1:]
    py, cpp = a[0], a[1]
    mmax = int(a[a.index('--mmax') + 1]) if '--mmax' in a else 7
    H = int(a[a.index('--H') + 1]) if '--H' in a else 400
    prefix = a[a.index('--prefix') + 1] if '--prefix' in a else ''
    P = parse_py(py)
    C = parse_cpp(cpp)
    nag = ndis = 0
    for f in sorted(P):
        if prefix and not f.startswith(prefix):
            continue
        if f not in C:
            print(f'{f}: not in C++ output')
            continue
        ps = {(m, u) for (m, u) in P[f] if m <= mmax and max(abs(u[0]), abs(u[1])) <= H}
        cs = {(m, u) for (m, u) in C[f] if m <= mmax and max(abs(u[0]), abs(u[1])) <= H}
        beyond = {(m, u) for (m, u) in P[f] if not (m <= mmax and max(abs(u[0]), abs(u[1])) <= H)}
        if ps == cs:
            nag += 1
            print(f'{f}: AGREE {len(ps)} (m, slope) pairs {sorted(ps)}'
                  + (f'; Python-only beyond the C++ range: {sorted(beyond)}' if beyond else ''))
        else:
            ndis += 1
            print(f'{f}: DISAGREE python-only {sorted(ps - cs)} cpp-only {sorted(cs - ps)}')
    print(f'families agreeing {nag}, disagreeing {ndis}')


if __name__ == '__main__':
    main()
