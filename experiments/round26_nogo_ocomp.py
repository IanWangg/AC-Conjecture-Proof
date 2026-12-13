#!/usr/bin/env python3
"""Round 26 `nogo`: stabilisation-type test (type (i)/(ii), Corollary 3.3 of
research/round-26-nogo.md) for ORIENTED label sets, one CRT component t := eps
at a time, weights kept as variables, over Q.

Input: a directory written by
    python3 -B experiments/round26_nogo_oriented.py singular NAME DIR
(files o_ring.sing, o_ideal.sing, o_tv.sing, o_B.sing).

For every sign pattern eps the script writes DIR/comp_<eps>.sing and runs
Singular on it:   I_eps = I + (t_a - eps_a)  ->  minAssChar(I_eps) (minAssGTZ overflows in hilb here); for every
minimal prime p and every head triad tau it reports whether tau is supported
(some vertex class containing tau or tau* is non-zero mod p) and whether the
bubble weight B(tau) lies in p.  type (ii) = supported and B(tau) in p.
It also reduces TV(X) - TV(Bing) for every test polyhedron X modulo p.

usage: round26_nogo_ocomp.py DIR SIGNS [SIGNS ...]     e.g.  ... o_inv3 ++ +- -+ --
(signs in the order of the t-variables in o_ring.sing, i.e. t0 then t1 ...)
"""
import os
import re
import subprocess
import sys


def main():
    d = sys.argv[1]
    ring = open(os.path.join(d, "o_ring.sing")).read()
    names = re.search(r"\((.*)\),dp", ring).group(1).split(",")
    tvars = [n for n in names if re.fullmatch(r"t\d+", n)]
    ntnames = [n for n in names if n not in tvars]
    tv = open(os.path.join(d, "o_tv.sing")).read()
    ntv = len(re.search(r"list TVS = (.*);", tv).group(1).split(","))
    nt = int(re.search(r"int NT = (\d+);", open(os.path.join(d, "o_B.sing")).read()).group(1))
    for signs in sys.argv[2:]:
        assert len(signs) == len(tvars), (signs, tvars)
        eps = [1 if s == "+" else -1 for s in signs]
        tag = "".join("p" if e == 1 else "m" for e in eps)
        f = os.path.join(d, f"comp_{tag}.sing")
        with open(f, "w") as out:
            sub = "I"
            for t, e in zip(tvars, eps):
                sub = f"subst({sub}, {t}, {e})"
            out.write(f'LIB "primdec.lib";\n< "{d}/o_ring.sing";\n< "{d}/o_ideal.sing";\n'
                      f'< "{d}/o_tv.sing";\n< "{d}/o_B.sing";\n')
            # substitute t := eps and move to the ring without t-variables
            out.write(f"ideal Ie = {sub};\n")
            subtv = lambda x: x if not tvars else "subst(" * len(tvars) + x + "".join(
                f", {t}, {e})" for t, e in zip(tvars, eps))
            out.write(f"list TVe = {', '.join(subtv(f'TVS[{k}]') for k in range(1, 1 + ntv))};\n")
            out.write(f"list BTe = {', '.join(subtv(f'BT[{k}]') for k in range(1, 1 + nt))};\n")
            out.write(f"poly TVBe = {subtv('TV_Bing')};\n")
            out.write(f'ring rr = 0,({",".join(ntnames)}),dp;\noption(redSB);\n')
            out.write("ideal Ie = imap(r, Ie); list TVS = imap(r, TVe); list BT = imap(r, BTe);"
                      " poly TV_Bing = imap(r, TVBe); list SUP = imap(r, SUP);\n")
            out.write("int t0 = timer;\nideal G = std(Ie);\n")
            out.write(f'print("signs {signs}: std size " + string(size(G)) + ", dim " + string(dim(G)));\n')
            out.write("list L = minAssChar(G);\n")
            out.write('print("minimal primes: " + string(size(L)));\n')
            out.write("""int i, j, k, sup, bz, nbad;
nbad = 0;
for (i = 1; i <= size(L); i++) {
  ideal P = std(L[i]);
  string s = "prime " + string(i) + " dim " + string(dim(P)) + " :";
  for (j = 1; j <= NT; j++) {
    sup = (size(reduce(SUP[j], P)) != 0);
    bz = (reduce(BT[j], P) == 0);
    if (sup) {
      if (bz) { s = s + " " + TRI[j] + ":TYPE-II"; nbad = nbad + 1; }
      else { s = s + " " + TRI[j] + ":B=" + string(reduce(BT[j], P)); }
    }
  }
  print(s);
  string outt = "   TV(X)-TV(Bing) nonzero for:";
  for (k = 1; k <= size(TVS); k++) {
    if (reduce(TVS[k] - TV_Bing, P) != 0) { outt = outt + " " + TVNAMES[k]; }
  }
  print(outt);
  kill P; kill s; kill outt;
}
print("type (ii) incidences: " + string(nbad));
print("time (s): " + string(timer - t0));
quit;
""")
        print(f"== {signs}", flush=True)
        r = subprocess.run(["Singular", "-q", "--no-warn", f], capture_output=True, text=True)
        print(r.stdout, flush=True)
        if r.returncode:
            print(r.stderr[-2000:], flush=True)


if __name__ == "__main__":
    main()
