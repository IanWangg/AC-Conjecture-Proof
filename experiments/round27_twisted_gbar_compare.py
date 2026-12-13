#!/usr/bin/env python3
"""Round 27, track twisted: compare the exact chi-lifts of round27_twisted_gbar.cpp (--exactlift) with the
partner slopes of the slope engine round27_twisted_slopes.cpp.

usage: python3 -B experiments/round27_twisted_gbar_compare.py SLOPES_OUT GBAR_OUT [--maxheight H]
For every family: E = set of (slope, Rsrc) from EXACTLIFT lines, S = set of (slope, Rsrc) from SLOPE lines.
Reports E - S restricted to height <= H (must be empty: the slope engine is exact up to its height),
E - S above H (new partners beyond the slope engine), and S - E (partners not reached by lifting the
Gbar-solutions found; expected only for cusp orbits, where the gbar engine keeps one representative per
residue class)."""
import re, sys

def parse(path, tag):
    fam = None; out = {}
    for line in open(path):
        m = re.match(r'FAMILY (\S+)', line)
        if m: fam = m.group(1); out.setdefault(fam, set()); continue
        m = re.search(tag + r' u=\((-?\d+),(-?\d+)\).*?Rsrc=(\[\[[-0-9,\[\]]+\]\])', line)
        if m and fam:
            out[fam].add(((int(m.group(1)), int(m.group(2))), m.group(3)))
    return out

def main():
    sp, gp = sys.argv[1], sys.argv[2]
    H = 10**18
    if '--maxheight' in sys.argv: H = int(sys.argv[sys.argv.index('--maxheight') + 1])
    S = parse(sp, 'SLOPE'); E = parse(gp, 'EXACTLIFT')
    tot_e = tot_s = bad = new = miss = 0
    for fam in sorted(set(S) | set(E)):
        s, e = S.get(fam, set()), E.get(fam, set())
        tot_e += len(e); tot_s += len(s)
        e_low = {x for x in e if max(abs(x[0][0]), abs(x[0][1])) <= H}
        d1 = e_low - s; d2 = {x for x in e if max(abs(x[0][0]), abs(x[0][1])) > H}; d3 = s - e
        bad += len(d1); new += len(d2); miss += len(d3)
        if d1 or d2 or d3:
            print(f"FAMILY {fam}: lifted-not-in-engine(<=H) {sorted(d1)}  beyond-H {sorted(d2)}  engine-not-lifted {sorted(d3)}")
    print(f"# compare {sp} vs {gp}: exact-lift classes {tot_e}, engine classes {tot_s}, lifted-not-in-engine (<= H) {bad}, beyond H {new}, engine-not-lifted {miss}")

if __name__ == '__main__':
    main()
