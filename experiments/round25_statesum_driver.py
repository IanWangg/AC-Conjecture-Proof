#!/usr/bin/env python3
"""Round 25 `statesum`: regenerate every Singular input used in the report.

usage:
  round25_statesum_driver.py gen DIR [enum1.json enum2.json ...]
      writes DIR/ring2*.sing, DIR/id2_*.sing, DIR/tv2.sing, DIR/E2_*.sing, the
      run scripts run2, run3, runZ, runp{2,3,5,7}, fib, runE_q, runE_z and (if enumeration files
      are given) hom.sing + hom_index.json.
  round25_statesum_driver.py homparse DIR
      reads DIR/hom.out and DIR/hom_index.json and groups the enumerated
      polyhedra by the normal form of their state sum modulo <T,U>.

(LIFTZ below, an integer cofactor certificate, is NOT written: it exceeded
3 GB of memory and was stopped.)
Then (memory-capped):  cd DIR && ulimit -v 3000000 && for s in run2 run3 runZ runp2 runp3 runp5 runp7 fib hom runE_q runE_z; do
           nice -n 10 Singular -q $s.sing > $s.out; done
"""
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Labels, Poly, statesum_poly  # noqa: E402
from round25_statesum_singular import build, fmt  # noqa: E402

KINDS = {"T": ["T"], "T_U": ["T", "U"], "T_U_T1": ["T", "U", "T1"],
         "T_U_Lt": ["T", "U", "Lt"], "T_U_T1_Lt": ["T", "U", "T1", "Lt"]}

RUN2 = """< "ring2.sing";
option(redSB);
< "id2_T.sing"; < "id2_T_U.sing"; < "id2_T_U_T1.sing"; < "id2_T_U_Lt.sing"; < "id2_T_U_T1_Lt.sing";
ideal GT = std(I_T); ideal GTU = std(I_T_U); ideal GALL = std(I_T_U_T1_Lt);
"dim T:", dim(GT), "dim TU:", dim(GTU), "dim ALL:", dim(GALL);
int k; int c1=0; int c2=0; int c3=0;
for (k=1;k<=size(I_T_U_T1);k++){ if(reduce(I_T_U_T1[k],GTU)!=0){c1++;} }
for (k=1;k<=size(I_T_U_Lt);k++){ if(reduce(I_T_U_Lt[k],GTU)!=0){c2++;} }
"T1 gens not in <T,U>:", c1, "   Lt gens not in <T,U>:", c2;
for (k=1;k<=size(GALL);k++){ if(reduce(GALL[k],GTU)!=0){c3++;} }
"ALL GB elements not in <T,U>:", c3;
LIB "primdec.lib";
ideal RTU = radical(I_T_U);
int c4=0; for (k=1;k<=size(RTU);k++){ if(reduce(RTU[k],GTU)!=0){c4++;} }
"radical(TU) gens not in TU:", c4;
list mp = minAssGTZ(I_T_U);
"number of minimal primes of TU:", size(mp);
for (k=1;k<=size(mp);k++){ "--- prime", k, " dim", dim(std(mp[k])); print(mp[k]); }
quit;
"""

RUN3 = """< "ring2.sing";
option(redSB);
< "id2_T_U.sing";
< "tv2.sing";
ideal GTU = std(I_T_U);
int k; int i;
"=== normal forms of TV(P) - TV(abalone) modulo <T,U> (radical) ===";
for (i=1;i<=size(TVS);i++){ TVNAMES[i], reduce(TVS[i]-TVS[1], GTU); }
LIB "primdec.lib";
list mp = minAssGTZ(I_T_U);
for (k=1;k<=size(mp);k++){
  ideal G = std(mp[k]);
  string s = "comp " + string(k) + " dim " + string(dim(G)) + " :";
  for (i=1;i<=size(TVS);i++){ s = s + " [" + TVNAMES[i] + "] " + string(reduce(TVS[i], G)); }
  s;
  kill G; kill s;
}
quit;
"""

RUNP = """< "RING";
option(redSB);
< "id2_T_U.sing";
< "tv2.sing";
ideal GTU = std(I_T_U);
"size of GB:", size(GTU);
int i;
for (i=1;i<=size(TVS);i++){ TVNAMES[i], reduce(TVS[i]-TVS[1], GTU); }
quit;
"""

FIB = """LIB "primdec.lib";
< "ring2.sing";
option(redSB);
< "id2_T.sing";
< "id2_T_U.sing";
// Fibonacci admissibility (triads 000, 011, 111 at every node of the K4 link):
// V vanishes on the orbits 000001 000011 001011 001100 001101 001111.
ideal J = I_T, V000001, V000011, V001011, V001100, V001101, V001111, w0-1;
list P = minAssGTZ(J);
"number of components:", size(P);
int i; int s0; int s1;
for (i=1;i<=size(P);i++){
  "== component", i, "dim", dim(std(P[i]));
  P[i];
  for (s0=-1;s0<=1;s0=s0+2){ for (s1=-1;s1<=1;s1=s1+2){
    ideal Q = std(P[i] + ideal(t0-s0, t1-s1));
    if (Q[1] != 1) {
      "  own t=(",s0,",",s1,"): generators of <T,U> not in component:", size(reduce(I_T_U, Q));
    }
    kill Q;
  }}
}
quit;
"""

LIFTZ = """< "ring2Z.sing";
option(redSB);
< "id2_T_U.sing";
< "tv2.sing";
int i;
for (i=2;i<=3;i++){
  matrix C = lift(I_T_U, TVS[i]-TVS[1]);
  poly chk = (matrix(I_T_U)*C)[1,1] - (TVS[i]-TVS[1]);
  TVNAMES[i], "check:", chk, "maxdeg:", maxdeg(C), "terms:", size(C);
  kill C; kill chk;
}
quit;
"""

RUNE = """< "E2_TU_CC.sing";
< "E2_tv.sing";
ideal G = std(I);
"E-version |L|=2, T+U, coefficients CC: dim", dim(G), " GB size", size(G);
int i;
for (i=1;i<=size(TVS);i++){ TVNAMES[i], reduce(TVS[i]-TVS[1], G); }
quit;
"""

HOM = """< "ring2.sing";
option(redSB);
< "id2_T_U.sing";
< "hom_polys.sing";
ideal GTU = std(I_T_U);
int i;
for (i=1;i<=size(HP);i++){ "NF", i, reduce(HP[i], GTU); }
quit;
"""


def gen(d, enum_files):
    os.makedirs(d, exist_ok=True)
    lab = Labels(2)
    names = lab.names
    for fn, ch in (("ring2.sing", "0"), ("ring2Z.sing", "integer"), ("ring2p2.sing", "2"),
                   ("ring2p3.sing", "3"), ("ring2p5.sing", "5"), ("ring2p7.sing", "7")):
        with open(os.path.join(d, fn), "w") as f:
            f.write(f"ring r = {ch},({','.join(names)}),dp;\n")
    for tag, kinds in KINDS.items():
        lab2, polys = build(2, kinds)
        gens = [fmt(p, names) for _, p in polys] + ["t0^2-1", "t1^2-1"]
        with open(os.path.join(d, f"id2_{tag}.sing"), "w") as f:
            f.write(f"ideal I_{tag} = \n" + ",\n".join(gens) + ";\n")
        print(tag, len(polys), "generators")
    from round25_statesum_tvpoly import test_polyhedra
    tvn = []
    with open(os.path.join(d, "tv2.sing"), "w") as f:
        for name, dd in test_polyhedra():
            nm = "TV_" + name.replace(".", "_")
            tvn.append(nm)
            f.write(f"poly {nm} = {fmt(statesum_poly(Poly(dd), lab), names)};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in tvn) + ";\n")
        f.write("list TVS = " + ",".join(tvn) + ";\n")
    scripts = {"run2": RUN2, "run3": RUN3, "fib": FIB}
    for p, ring in (("runZ", "ring2Z.sing"), ("runp2", "ring2p2.sing"), ("runp3", "ring2p3.sing"),
                    ("runp5", "ring2p5.sing"), ("runp7", "ring2p7.sing")):
        scripts[p] = RUNP.replace("RING", ring)
    if enum_files:
        recs = []
        for fn in enum_files:
            recs += json.load(open(fn))
        with open(os.path.join(d, "hom_polys.sing"), "w") as f:
            hp = []
            for k, r in enumerate(recs):
                f.write(f"poly H{k+1} = {fmt(statesum_poly(Poly(r['disks']), lab), names)};\n")
                hp.append(f"H{k+1}")
            f.write("list HP = " + ",".join(hp) + ";\n")
        json.dump(recs, open(os.path.join(d, "hom_index.json"), "w"))
        scripts["hom"] = HOM
    # edge-weight version (19 variables), over Q and over Z
    labE = Labels(2, with_E=True)
    _, polysE = build(2, ["T", "U"], with_E=True)
    gensE = [fmt(p, labE.names) for _, p in polysE] + ["t0^2-1", "t1^2-1"]
    for c, ch in (("q", "0"), ("z", "integer")):
        with open(os.path.join(d, f"E2_TU_{c}.sing"), "w") as f:
            f.write(f"ring r = {ch},({','.join(labE.names)}),dp;\noption(redSB);\n")
            f.write("ideal I = \n" + ",\n".join(gensE) + ";\n")
        scripts[f"runE_{c}"] = RUNE.replace("CC", c)
    with open(os.path.join(d, "E2_tv.sing"), "w") as f:
        tvn = []
        for name, dd in test_polyhedra():
            nm = "TV_" + name.replace(".", "_")
            tvn.append(nm)
            f.write(f"poly {nm} = {fmt(statesum_poly(Poly(dd), labE), labE.names)};\n")
        f.write("list TVNAMES = " + ",".join(f'"{n}"' for n in tvn) + ";\n")
        f.write("list TVS = " + ",".join(tvn) + ";\n")
    for nm, s in scripts.items():
        with open(os.path.join(d, nm + ".sing"), "w") as f:
            f.write(s)
    print("wrote", sorted(scripts))


def homparse(d):
    recs = json.load(open(os.path.join(d, "hom_index.json")))
    nf = {}
    cur = None
    for line in open(os.path.join(d, "hom.out")):
        line = line.rstrip("\n")
        if line.startswith("NF "):
            parts = line.split(" ", 2)
            cur = int(parts[1])
            nf[cur] = parts[2] if len(parts) > 2 else ""
        elif cur is not None and line:
            nf[cur] += line
    assert len(nf) == len(recs), (len(nf), len(recs))
    by_nf = defaultdict(list)
    by_h = defaultdict(set)
    for k, r in enumerate(recs):
        h = (r["chi"], r["H"]["b1"], tuple(r["H"]["torsion_H1"]), r["H"]["b2"])
        by_nf[nf[k + 1]].append(k)
        by_h[h].add(nf[k + 1])
    print("records:", len(recs), " distinct normal forms:", len(by_nf),
          " distinct homology signatures (chi,b1,torsion,b2):", len(by_h))
    split = {h: s for h, s in by_h.items() if len(s) > 1}
    print("homology signatures carrying more than one normal form:", len(split))
    for h, s in sorted(split.items()):
        print(" ", h, "->", len(s), "normal forms")
        for x in sorted(s):
            ks = [k for k in by_nf[x] if (recs[k]["chi"], recs[k]["H"]["b1"], tuple(recs[k]["H"]["torsion_H1"]), recs[k]["H"]["b2"]) == h]
            r = recs[ks[0]]
            print("     NF =", x[:120], "| e.g.", r["disks"], "twisted", r["twisted"], "homs", r["homs"], "count", len(ks))
    # does the normal form determine homology?
    multi = {x: ks for x, ks in by_nf.items()
             if len({(recs[k]["chi"], recs[k]["H"]["b1"], tuple(recs[k]["H"]["torsion_H1"]), recs[k]["H"]["b2"]) for k in ks}) > 1}
    print("normal forms shared by different homology signatures:", len(multi))
    for x, ks in multi.items():
        print("  NF", x[:80], "signatures",
              sorted({(recs[k]["chi"], recs[k]["H"]["b1"], tuple(recs[k]["H"]["torsion_H1"]), recs[k]["H"]["b2"]) for k in ks}))


if __name__ == "__main__":
    if sys.argv[1] == "gen":
        gen(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == "homparse":
        homparse(sys.argv[2])
