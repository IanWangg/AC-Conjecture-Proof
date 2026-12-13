#!/usr/bin/env python3
"""Round 29 (dimzero): staged analysis of Hopf structures on H = 1 + Hbar in the Delannoy category.

With eta, eps gauge-fixed (round29_dimzero_hopfsys.py, option pt0), H = 1 + Hbar and
   Delta(h) = h(x)1 + 1(x)h + Dbar(h),   mu = unit extension of mubar: Hbar(x)Hbar -> Hbar.
Stage C: Dbar cocommutative and coassociative  (<=> Delta coassociative and cocommutative).
Stage A: mubar associative                      (<=> mu associative).
Stage AI: Stage A + two-sided integral element Lambda (mu(Lambda(x)h) = eps(h)Lambda = mu(h(x)Lambda)).
Stage CI: Stage C + two-sided integral form lam ((id(x)lam)Delta = eta lam = (lam(x)id)Delta) and
          the normalisation is NOT imposed (lam may be 0); used to read off whether lam(1) = 0 is forced.
Writes a Singular script computing minimal associated primes (char 0 and given primes).

Usage: python3 -B round29_dimzero_stages.py OBJ STAGE OUT.sing [chars]
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
from round29_dimzero_delannoy import (bcompose, btensor, bidentity, bswap, unit_bmor, equations)
from round29_dimzero_hopfsys import build, poly_str, OBJS


def main():
    objname, stage, outfile = sys.argv[1], sys.argv[2], sys.argv[3]
    chars = [int(c) for c in (sys.argv[4] if len(sys.argv) > 4 else '0').split(',')]
    X, names, M = build(objname, 'pt0')
    mu, eta, De, ep, S, Lam, lam = (M[k] for k in ('mu', 'eta', 'De', 'ep', 'S', 'Lam', 'lam'))
    id1 = bidentity(X, 1)
    sw = bswap(X)
    A = []
    if stage in ('C', 'CI'):
        A.append(('coassoc', bcompose(btensor(De, id1), De) - bcompose(btensor(id1, De), De)))
        A.append(('cocomm', bcompose(sw, De) - De))
    if stage == 'CI':
        A.append(('lamL', bcompose(btensor(id1, lam), De) - bcompose(eta, lam)))
        A.append(('lamR', bcompose(btensor(lam, id1), De) - bcompose(eta, lam)))
    if stage in ('A', 'AI'):
        A.append(('assoc', bcompose(mu, btensor(mu, id1)) - bcompose(mu, btensor(id1, mu))))
    if stage == 'AI':
        A.append(('LamL', bcompose(mu, btensor(Lam, id1)) - bcompose(Lam, ep)))
        A.append(('LamR', bcompose(mu, btensor(id1, Lam)) - bcompose(Lam, ep)))
    E = []
    for name, F in A:
        E.extend(equations(F))
    seen, uniq = set(), []
    for P in E:
        key = tuple(sorted(P.items()))
        if P and key not in seen:
            seen.add(key)
            uniq.append(P)
    used = sorted({i for P in uniq for m in P for i in m})
    vn = [names[i] for i in used]
    with open(outfile, 'w') as fh:
        fh.write(f"// object {objname} stage {stage}: {len(vn)} variables used, {len(uniq)} equations\n")
        fh.write('LIB "primdec.lib";\noption(redSB);\n')
        for p in chars:
            fh.write(f"ring r{p} = {p},({','.join(vn)}),dp;\n")
            fh.write("ideal I = " + ",\n  ".join(poly_str(P, names) for P in uniq) + ";\n")
            fh.write("ideal G = std(I);\n")
            fh.write(f'print("CHAR {p}: dim"); print(dim(G));\n')
            fh.write("list L = minAssGTZ(I);\n")
            fh.write('print("number of minimal primes"); print(size(L));\n')
            fh.write('int ii; for (ii=1; ii<=size(L); ii++) { print("PRIME " + string(ii) + " dim " + string(dim(std(L[ii])))); print(L[ii]); }\n')
        fh.write("quit;\n")
    print(f"{objname} {stage}: variables {vn}; {len(uniq)} equations")


if __name__ == '__main__':
    main()
