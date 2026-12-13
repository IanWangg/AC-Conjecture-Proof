#!/usr/bin/env python3
"""Round 29 `fourlabel`: components of a (possibly positive-dimensional) D(W_c)-chart, and points on them.

Input: the stripped chart written by round29_fourlabel_dchart.py (ring r, ideal I, state sums) and the
Groebner basis file <tag>.gb it wrote.  The Singular script
  * computes the minimal associated primes (minAssGTZ) of the chart ideal;
  * for every zero-dimensional prime prints its reduced basis as an @@PRIME line;
  * for every prime of dimension d > 0 picks d independent variables (indepSet) and slices with
    var = c for the constants given by --slices (one tuple per slice), and prints the zero-dimensional
    primes of every slice as @@PRIME lines (generic points of the component);
  * prints @@COMP lines (index, dimension, independent variables, number of generators).
The output can be fed to round29_fourlabel_points.py (which reads the @@PRIME lines) for the
independent checks and the identification.

  python3 -B round29_fourlabel_comps.py <stripped chart.sing> <gb file> <out file>
         [--slices 2,3] [--timeout s] [--memkb k]
"""
import argparse
import os
import resource
import subprocess
import time


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(max(0, 10 - os.nice(0)))
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("gb")
    ap.add_argument("out")
    ap.add_argument("--slices", default="2,3", help="constants c; slice k sets all independent variables to c_k")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--memkb", type=int, default=2900000)
    a = ap.parse_args()
    cs = [int(x) for x in a.slices.split(",") if x]
    # elimpart removes the variables that occur linearly (Hilbert-series overflow in minAssGTZ with
    # 75 variables); the decomposition runs in the ring of the remaining variables, and every prime is
    # mapped back with the linear relations EL[3] (eliminated variable minus its value).
    L = ['LIB "primdec.lib";', 'LIB "presolve.lib";', '< "%s";' % os.path.abspath(a.chart), "option(redSB);",
         'string sG = read("%s");' % os.path.abspath(a.gb), 'execute("ideal G = " + sG + ";");',
         "G = std(G);", 'print("@@INPUT " + string(size(G)) + " dim " + string(dim(G)));',
         "list EL = elimpart(G); int ii; ideal SUB; string rv = \"\";",
         "for (ii = 1; ii <= ncols(EL[3]); ii++) { if (EL[3][ii] != 0) { SUB = SUB + ideal(EL[3][ii]); } }",
         "for (ii = 1; ii <= ncols(EL[4]); ii++) { if (EL[4][ii] != 0) { if (rv != \"\") { rv = rv + \",\"; } rv = rv + string(EL[4][ii]); } }",
         'print("@@ELIM " + string(size(SUB)) + " eliminated, remaining " + rv);',
         "ideal EL1 = EL[1];",
         'execute("ring rs = " + string(char(r)) + ", (" + rv + "), dp;");', "option(redSB);",
         "ideal J = imap(r, EL1); J = std(J);",
         "list mp = minAssGTZ(J);", 'print("@@NCOMP " + string(size(mp)));',
         "int np = 0; int j; int k; int i; int s; intvec iv; ideal P; ideal Q; list mq; int d; string sv;",
         "list cs = %s;" % ",".join(str(c) for c in cs),
         "list zp; list zf;",
         "for (j = 1; j <= size(mp); j++) {",
         "  P = std(mp[j]); d = dim(P); sv = \"\";",
         "  if (d > 0) { iv = indepSet(P); for (i = 1; i <= nvars(basering); i++) { if (iv[i] == 1) { sv = sv + string(var(i)) + \",\"; } } }",
         '  print("@@COMP " + string(j) + " dim " + string(d) + " indep " + sv + " ngens " + string(size(P)));',
         "  if (d == 0) { zp = insert(zp, P, size(zp)); zf = insert(zf, string(j) + \" slice none\", size(zf)); }",
         "  if (d > 0) {",
         "    for (s = 1; s <= size(cs); s++) {",
         "      Q = P; for (i = 1; i <= nvars(basering); i++) { if (iv[i] == 1) { Q = Q + ideal(var(i) - cs[s]); } }",
         "      Q = std(Q);",
         "      if (dim(Q) == 0) { mq = minAssGTZ(Q);",
         "        for (k = 1; k <= size(mq); k++) { zp = insert(zp, std(mq[k]), size(zp)); zf = insert(zf, string(j) + \" slice \" + string(cs[s]), size(zf)); } }",
         '      else { print("@@SLICEDIM " + string(j) + " " + string(cs[s]) + " " + string(dim(Q))); }',
         "    }",
         "  }",
         "}",
         "setring r; list zpr = imap(rs, zp); ideal R;",
         "for (k = 1; k <= size(zpr); k++) { R = std(zpr[k] + SUB); np++;",
         "  print(\"@@PRIME \" + string(np) + \" vdim \" + string(vdim(R)) + \" : \" + string(R));",
         "  print(\"@@FROM \" + string(np) + \" comp \" + zf[k]); }",
         "quit;"]
    script = a.out + ".run.sing"
    open(script, "w").write("\n".join(L) + "\n")
    t0 = time.time()
    try:
        pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                            timeout=a.timeout, preexec_fn=limits(a.memkb))
        out = pr.stdout + pr.stderr
    except subprocess.TimeoutExpired:
        out = "@@TIMEOUT\n"
    open(a.out, "w").write(out)
    comps = [ln for ln in out.split("\n") if ln.startswith(("@@COMP", "@@NCOMP", "@@INPUT", "@@ELIM", "@@SLICEDIM", "@@TIMEOUT")) or "? " in ln][:40]
    print("\n".join(comps))
    print("primes: %d ; wall %.1fs ; output %s" % (out.count("@@PRIME "), time.time() - t0, a.out))


if __name__ == "__main__":
    main()
