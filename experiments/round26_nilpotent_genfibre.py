#!/usr/bin/env python3
"""Round 26 nilpotent: the fibre of a dehomogenised chart over a (random) point of the weight plane.

Input: a chart file written by round26_nilpotent_gen.py (char p, weights '1,x,x', so the ring has the
weight variables w1, w2) and a weight point (a, b).  The script adds w1 - a, w2 - b to the generators
of I (not to a stored basis, so no lucky-prime assumption is needed), computes a Groebner basis of the
zero-dimensional fibre over F_p with slimgb, and reports
  * vdim of the fibre (points counted with multiplicity);
  * vdim of its radical, computed twice: I + squarefree parts of finduni (Seidenberg; F_p is perfect)
    and primdec.lib's radical; the fibre is reduced iff the three numbers agree;
  * for every test polyhedron X, whether TV(X) - TV(B^3) vanishes in the fibre and in its radical.

What this shows: at a weight point outside a proper closed subset of the plane, the fibre is reduced
iff the components dominating the weight plane are generically reduced; it says nothing about
components over curves or points of the plane (which a random point avoids).  Computed evidence, not
a proof of reducedness of the chart.

  python3 -B round26_nilpotent_genfibre.py <chart_p.sing> <a> <b> [--timeout s] [--json out]
"""
import argparse
import json
import os
import re
import resource
import subprocess


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('chart')
    ap.add_argument('a', type=int)
    ap.add_argument('b', type=int)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--ref', default='TV_V2_2_thick')
    ap.add_argument('--json')
    a = ap.parse_args()
    chart = os.path.abspath(a.chart)
    txt = open(chart).read()
    names = re.search(r'string ALLNAMES = "([^"]*)"', txt).group(1).split(",")
    L = ['LIB "primdec.lib";', '< "%s";' % chart, 'option(redSB);', 'int t0 = timer;',
         'ideal Is = I, w1 - %d, w2 - %d;' % (a.a, a.b), 'ideal G = slimgb(Is); G = std(G);',
         'print("@@FIBRE dim " + string(dim(G)) + " vdim " + string(vdim(G)) + " size " + string(size(G)) + " time " + string(timer - t0));',
         'ideal U = finduni(G); ideal R = G; int i;',
         'for (i = 1; i <= ncols(U); i++) { R = R, sqrfree(U[i], 3); }   // squarefree part (a poly)',
         'R = std(R); print("@@VDIMRED " + string(vdim(R)));',
         'print("@@REF_ZERO " + string(reduce(%s, G) == 0));' % a.ref]
    for n in names:
        if n == a.ref:
            continue
        L.append('print("@@DIFF %s " + string(reduce(%s - %s, G) == 0) + " " + string(reduce(%s - %s, R) == 0));'
                 % (n[3:], n, a.ref, n, a.ref))
    L += ['ideal R2 = std(radical(G));',
          'print("@@VDIMRAD2 " + string(vdim(R2)) + " " + string(size(reduce(R2, R)) == 0 && size(reduce(R, R2)) == 0));',
          'quit;']
    path = chart + ".fibre_%d_%d.sing" % (a.a, a.b)
    open(path, 'w').write("\n".join(L) + "\n")
    rec = {"chart": os.path.basename(chart), "weights": [1, a.a, a.b]}
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True,
                           timeout=a.timeout, preexec_fn=limits(a.memkb))
        out = p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        rec["status"] = "timeout"
        out = ""
    if "? error" in out:
        rec["status"] = "Singular error"
    same, diff, nilsep = [], [], []
    for line in out.splitlines():
        f = line.split()
        if line.startswith("@@FIBRE"):
            rec.update(dim=int(f[2]), vdim=int(f[4]), basis_size=int(f[6]), seconds=int(f[8]))
        elif line.startswith("@@VDIMRED"):
            rec["vdim_red_seidenberg"] = int(f[1])
        elif line.startswith("@@VDIMRAD2"):
            rec["vdim_red_primdec_radical"] = int(f[1])
            rec["radicals_agree"] = f[2] == "1"
        elif line.startswith("@@REF_ZERO"):
            rec["TV_ref_zero"] = f[1] == "1"
        elif line.startswith("@@DIFF"):
            (same if f[2] == "1" else diff).append(f[1])
            if f[2] == "0" and f[3] == "1":
                nilsep.append(f[1])
    rec["reduced"] = (rec.get("vdim") is not None and rec.get("vdim") == rec.get("vdim_red_seidenberg")
                      == rec.get("vdim_red_primdec_radical") and rec.get("radicals_agree") is True)
    rec["equal_to_ref"] = same
    rec["separated_from_ref"] = diff
    rec["nilpotent_separations"] = nilsep
    rec.setdefault("status", "ok")
    print(json.dumps(rec))
    if a.json:
        old = json.load(open(a.json)) if os.path.exists(a.json) else []
        old.append(rec)
        json.dump(old, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
