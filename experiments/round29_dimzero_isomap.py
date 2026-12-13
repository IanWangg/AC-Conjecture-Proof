#!/usr/bin/env python3
"""Round 29 (dimzero): orbit-basis Hopf system on 1 + C(R), rewritten in isotypic coordinates by a linear
ring map inside Singular (fast).  See round29_dimzero_iso.py for the isotypic bases.

Torus gauge: g = a e1 + b e2 + c e3 (a,b,c nonzero) acts on the coordinates by characters
   mubar (j,k)->i : chi_i/(chi_j chi_k),  Dbar i->(j,k): chi_j chi_k/chi_i,  Sbar: 1,
   L1: chi_u, l1: 1/chi_u, L0, l0: 1          (chi_u = a, chi_A = b, chi_B = c).

Usage: python3 -B round29_dimzero_isomap.py OUT.sing CHARS MODE [extra generators...]
   MODE = gb      : std of the full system (+ extra), print GB
          coal    : minimal primes of the coalgebra stage only
          split   : full system split along coalgebra primes, each with std and minAssGTZ
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from round29_dimzero_delannoy import bcompose, btensor, bidentity, bswap, equations, orbit_basis
from round29_dimzero_hopfsys import build, poly_str, axiom_list
from round29_dimzero_iso import iso_components, vec


def uniq_polys(E):
    seen, out = set(), []
    for P in E:
        key = tuple(sorted(P.items()))
        if P and key not in seen:
            seen.add(key)
            out.append(P)
    return out


def iso_map(onames):
    """Return (iso variable names, list of linear forms (strings) for the orbit variables onames)."""
    blocks = [('mu', (1, 1), (1,), 'm'), ('De', (1,), (1, 1), 'd'), ('S', (1,), (1,), 's')]
    inames, forms = [], []
    for kind, src, tgt, pre in blocks:
        ob = orbit_basis(src, tgt)
        comps = iso_components(src, tgt, kind)
        assert len(comps) == len(ob)
        base = len(inames)
        inames.extend(c[0] for c in comps)
        for o in ob:
            terms = []
            for n, (label, bm) in enumerate(comps):
                c = vec(bm).get(o, 0)
                if c:
                    terms.append(f"{c}*{label}")
            forms.append("+".join(terms).replace("+-", "-") if terms else "0")
    inames.extend(['L0', 'L1', 'l0', 'l1'])
    forms.extend(['L0', 'L1', 'l0', 'l1'])
    assert len(forms) == len(onames), (len(forms), len(onames))
    return inames, forms


def main():
    outfile, chars, mode = sys.argv[1], [int(c) for c in sys.argv[2].split(',')], sys.argv[3]
    extra = sys.argv[4:]
    X, onames, M = build('1R', 'pt0')
    full = []
    for name, F in axiom_list(X, M):
        full.extend(equations(F))
    full = uniq_polys(full)
    De = M['De']
    id1 = bidentity(X, 1)
    coal = uniq_polys(equations(bcompose(btensor(De, id1), De) - bcompose(btensor(id1, De), De))
                      + equations(bcompose(bswap(X), De) - De))
    inames, forms = iso_map(onames)
    with open(outfile, 'w') as fh:
        fh.write(f"// 1+C(R): {len(onames)} unknowns, full {len(full)} eqs, coalgebra {len(coal)} eqs; mode {mode}; extra {extra}\n")
        fh.write('LIB "primdec.lib";\noption(redSB);\n')
        for p in chars:
            fh.write(f"ring ro{p} = {p},({','.join(onames)}),dp;\n")
            fh.write("ideal I = " + ",\n  ".join(poly_str(P, onames) for P in full) + ";\n")
            fh.write("ideal C = " + ",\n  ".join(poly_str(P, onames) for P in coal) + ";\n")
            fh.write(f"ring ri{p} = {p},({','.join(inames)}),dp;\n")
            fh.write(f"map phi = ro{p}, " + ", ".join(forms) + ";\n")
            fh.write("ideal I = phi(I); ideal C = phi(C);\n")
            if extra:
                fh.write("I = I + ideal(" + ",".join(extra) + "); C = C + ideal(" + ",".join(extra) + ");\n")
            if mode == 'gb':
                fh.write("ideal G = std(I);\n")
                fh.write(f'print("CHAR {p}: GB_IS_ONE " + string((size(G)==1) && (deg(G[1])==0)));\n')
                fh.write('if (!((size(G)==1) && (deg(G[1])==0))) { print("dim " + string(dim(G))); print(G); }\n')
            elif mode == 'coal':
                fh.write("ideal G = std(C); print(G);\n")
                fh.write("list L = minAssGTZ(C);\n")
                fh.write(f'print("CHAR {p}: coalgebra primes " + string(size(L)));\n')
                fh.write('int ii; for (ii=1; ii<=size(L); ii++) { print("PRIME " + string(ii) + " dim " + string(dim(std(L[ii])))); print(L[ii]); } kill ii; kill L;\n')
            elif mode == 'split':
                fh.write("list L = minAssGTZ(C);\n")
                fh.write(f'print("CHAR {p}: coalgebra primes " + string(size(L)));\n')
                fh.write("int ii; ideal G;\n")
                fh.write("for (ii=1; ii<=size(L); ii++) {\n"
                         "  G = std(I + L[ii]);\n"
                         "  print(\"COMPONENT \" + string(ii) + \": GB_IS_ONE \" + string((size(G)==1) && (deg(G[1])==0)));\n"
                         "  if (!((size(G)==1) && (deg(G[1])==0))) { print(\"  dim \" + string(dim(G))); print(G); }\n"
                         "}\nkill ii; kill L;\n")
            fh.write(f"kill ri{p}; kill ro{p};\n")
        fh.write("quit;\n")
    print(f"written {outfile}: iso variables {inames}")


if __name__ == '__main__':
    main()
