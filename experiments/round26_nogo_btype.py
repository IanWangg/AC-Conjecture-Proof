#!/usr/bin/env python3
"""Round 26 `nogo`: stabilisation-eigenvalue type of every irreducible
component of a state-sum move ideal (trivial involution).

For a minimal prime p of the T+U ideal (over Q) and a triad tau (multiset of
three labels) put
  supp(tau, p)  <=>  some vertex variable V whose K4-colouring has tau as a
                     node triad is non-zero modulo p,
  B(tau)        =    sum_{x,y,z} w(x) w(y) w(z) V(a,b,c,x,y,z)^2   (bubble weight).
The component is of TYPE (i) ("stably non-degenerate") if B(tau) is non-zero
modulo p for every supported tau.  By Theorem 1 + Theorem 3 of
research/round-26-nogo.md every solution on a type (i) component (and every
specialisation of its generic point, in any characteristic) is a function of
(pi_1, chi) on special polyhedra with >= 2 vertices, in particular constant on
contractible ones.  Type (ii) components are the only possible source of a
separation.

usage: round26_nogo_btype.py m ANSATZ OUTDIR
   ANSATZ = none | comma list of admissible sorted triads (e.g. 000,011,022,122,222)
writes OUTDIR/bt_ring.sing, bt_ideal.sing, bt_B.sing, bt_run.sing; then run
   cd OUTDIR && Singular -q bt_run.sing > bt_run.out
"""
import itertools
import os
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Labels  # noqa: E402
from round25_statesum_singular import build as build_full, fmt  # noqa: E402
from round25_statesum_admissible import build as build_adm, NODES  # noqa: E402


def bubble_poly(lab, tau, okV=None):
    a, b, c = tau
    acc = defaultdict(int)
    for x, y, z in itertools.product(range(lab.m), repeat=3):
        k = lab.V((a, b, c, x, y, z))
        if okV is not None and k not in okV:
            continue
        ex = [0] * lab.nvars
        ex[k] += 2
        for u in (x, y, z):
            ex[lab.W(u)] += 1
        acc[tuple(ex)] += 1
    return {e: v for e, v in acc.items() if v}


def support_vars(lab, tau, okV=None):
    out = []
    for k, col in enumerate(lab.orbits):
        if okV is not None and k not in okV:
            continue
        if any(tuple(sorted(col[i] for i in nd)) == tuple(sorted(tau)) for nd in NODES):
            out.append(k)
    return out


def main():
    m = int(sys.argv[1])
    ans = sys.argv[2]
    out = sys.argv[3]
    os.makedirs(out, exist_ok=True)
    if ans == "none":
        lab, polys = build_full(m, ["T", "U"])
        polys = [p for _, p in polys]
        okV = None
        used = list(range(lab.nvars))
    else:
        A = set(tuple(int(ch) for ch in t) for t in ans.split(","))
        lab, okV, polys = build_adm(m, A)
        used = sorted(set(i for pl in polys for ex in pl for i, e in enumerate(ex) if e)
                      | {lab.W(i) for i in range(m)} | {lab.T(i) for i in range(m)})
    names = lab.names
    with open(os.path.join(out, "bt_ring.sing"), "w") as f:
        f.write(f"ring r = 0,({','.join(names[i] for i in used)}),dp;\noption(redSB);\n")
    with open(os.path.join(out, "bt_ideal.sing"), "w") as f:
        f.write("ideal I = \n" + ",\n".join(fmt(pl, names) for pl in polys)
                + ",\n" + ",\n".join(f"t{i}^2-1" for i in range(m)) + ";\n")
    triads = sorted({tuple(sorted(t)) for t in itertools.product(range(m), repeat=3)})
    usedset = set(used)
    with open(os.path.join(out, "bt_B.sing"), "w") as f:
        f.write(f"int NT = {len(triads)};\n")
        f.write("list TRI = " + ",".join('"' + ''.join(map(str, t)) + '"' for t in triads) + ";\n")
        Bs, Ss = [], []
        for t in triads:
            bp = bubble_poly(lab, t, okV)
            sv = [k for k in support_vars(lab, t, okV) if k in usedset]
            Bs.append(fmt(bp, names) if bp else "0")
            Ss.append(",".join(names[k] for k in sv) if sv else "0")
        f.write("list BT = " + ",\n".join(Bs) + ";\n")
        for i, s in enumerate(Ss):
            f.write(f"ideal S{i+1} = {s};\n")
        f.write("list SUP = " + ",".join(f"S{i+1}" for i in range(len(triads))) + ";\n")
    with open(os.path.join(out, "bt_run.sing"), "w") as f:
        f.write('''< "bt_ring.sing"; < "bt_ideal.sing"; < "bt_B.sing";
LIB "primdec.lib";
list mp = minAssGTZ(I);
"minimal primes:", size(mp);
int k; int i; int j; int ntypeii = 0;
for (k=1;k<=size(mp);k++){
  ideal G = std(mp[k]);
  string s = "prime " + string(k) + " dim " + string(dim(G)) + " :";
  int bad = 0;
  for (i=1;i<=NT;i++){
    ideal Si = SUP[i];
    int sup = 0;
    for (j=1;j<=size(Si);j++){ if (reduce(Si[j],G)!=0){ sup = 1; } }
    if (sup==1){
      poly nb = reduce(BT[i],G);
      s = s + " " + TRI[i] + ":B=" + string(nb);
      if (nb==0){ bad = 1; }
      kill nb;
    }
    kill Si; kill sup;
  }
  if (bad==1){ s = s + "  ==> TYPE (ii)"; ntypeii++; } else { s = s + "  ==> type (i)"; }
  s;
  kill G; kill s; kill bad;
}
"number of type (ii) components:", ntypeii;
quit;
''')
    print(f"m={m} ansatz={ans}: {len(polys)} generators, {len(used)} variables, {len(triads)} triads -> {out}")


if __name__ == "__main__":
    main()
