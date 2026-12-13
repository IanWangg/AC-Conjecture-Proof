#!/usr/bin/env python3
"""Round 29 (dimzero): full Hopf system on a Delannoy object, split along the components of the
coalgebra stage (Dbar cocommutative + coassociative).

Since V(I_full) is contained in V(I_coalg) = union of V(P) over the minimal primes P of I_coalg (over the
algebraic closure; minAssGTZ over Q or F_p gives primes whose zero sets cover V(I_coalg)), we have
V(I_full) = union_P V(I_full + P).  For each P the script reports whether 1 is in std(I_full + P) and,
if not, the dimension, the GB and the minimal primes of I_full + P.

Usage: python3 -B round29_dimzero_split.py OBJ OUT.sing [chars]
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from round29_dimzero_delannoy import (bcompose, btensor, bidentity, bswap, equations)
from round29_dimzero_hopfsys import build, poly_str, axiom_list


def uniq_polys(E):
    seen, out = set(), []
    for P in E:
        key = tuple(sorted(P.items()))
        if P and key not in seen:
            seen.add(key)
            out.append(P)
    return out


def main():
    objname, outfile = sys.argv[1], sys.argv[2]
    chars = [int(c) for c in (sys.argv[3] if len(sys.argv) > 3 else '0').split(',')]
    X, names, M = build(objname, 'pt0')
    full = []
    tags = []
    for name, F in axiom_list(X, M):
        eq = equations(F)
        tags.append((name, len(eq)))
        full.extend(eq)
    full = uniq_polys(full)
    De = M['De']
    id1 = bidentity(X, 1)
    sw = bswap(X)
    coal = equations(bcompose(btensor(De, id1), De) - bcompose(btensor(id1, De), De))
    coal += equations(bcompose(sw, De) - De)
    coal = uniq_polys(coal)
    with open(outfile, 'w') as fh:
        fh.write(f"// object {objname}: {len(names)} unknowns; full system {len(full)} eqs; coalgebra stage {len(coal)} eqs\n")
        fh.write("// " + ", ".join(f"{n}:{c}" for n, c in tags) + "\n")
        fh.write('LIB "primdec.lib";\noption(redSB);\n')
        for p in chars:
            fh.write(f"ring r{p} = {p},({','.join(names)}),dp;\n")
            fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in full) + ";\n")
            fh.write("ideal C = " + ",\n  ".join(poly_str(P, names) for P in coal) + ";\n")
            fh.write("list L = minAssGTZ(C);\n")
            fh.write(f'print("CHAR {p}: coalgebra components"); print(size(L));\n')
            fh.write("int ii; ideal G;\n")
            fh.write("for (ii=1; ii<=size(L); ii++) {\n"
                     "  G = std(I + L[ii]);\n"
                     "  print(\"COMPONENT \" + string(ii) + \" (coalgebra dim \" + string(dim(std(L[ii]))) + \"): GB_IS_ONE \" + string((size(G)==1) && (deg(G[1])==0)));\n"
                     "  if (!((size(G)==1) && (deg(G[1])==0))) { print(\"  dim \" + string(dim(G))); print(G); list LL = minAssGTZ(G); print(\"  minimal primes: \" + string(size(LL))); print(LL); kill LL; }\n"
                     "}\n")
            fh.write("kill L; kill ii;\n")
        fh.write("quit;\n")
    print(f"{objname}: {len(names)} unknowns; full {len(full)} eqs; coalgebra {len(coal)} eqs; tags {tags}")


if __name__ == '__main__':
    main()
