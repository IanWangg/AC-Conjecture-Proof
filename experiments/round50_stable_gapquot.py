#!/usr/bin/env python3
"""Round 50 `stable` (research/round-50-stable.md, section 2.3): independent check of the A_5 / S_5 census.

For every line "tw V code ..." (walk49 / quot50 input format) this program builds Gamma(P) and the generators of
H_Sigma with Round 48's Python code (round48_stable_bdry.structure: Round 34's decoder and face tracer; no C++),
simplifies Gamma in GAP (IsomorphismSimplifiedFpGroup), and for G = A_5 and G = S_5 lists the epimorphisms
Gamma ->> G up to Aut(G) (GQuotients) and, for each, whether the image of H_Sigma is all of G.  Output per line:
  idx tw V A5:<number of epimorphisms>:<number with rho(H_Sigma) proper> S5:<...>:<...>
Q_G(P) holds iff the second number for G is positive.  This uses neither quot50 nor walk49.

  python3 -B round50_stable_gapquot.py LTFILE OUT [--rows a:b]
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round48_stable_bdry import structure  # noqa: E402

GAP_HEAD = r'''
SetInfoLevel(InfoWarning, 0);
DoRow := function(idx, tw, V, ngen, rels, hg)
  local F, gens, G, H, iso, K, HK, res, T, eps, np, e;
  F := FreeGroup(ngen, "g");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  hg := List(hg, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  H := Subgroup(G, List(hg, w -> MappedWord(w, gens, GeneratorsOfGroup(G))));
  iso := IsomorphismSimplifiedFpGroup(G);
  K := Range(iso);
  HK := Subgroup(K, List(GeneratorsOfGroup(H), h -> Image(iso, h)));
  res := [];
  for T in [AlternatingGroup(5), SymmetricGroup(5)] do
    eps := GQuotients(K, T);
    np := Number(eps, e -> Size(Subgroup(T, List(GeneratorsOfGroup(HK), h -> Image(e, h)))) < Size(T));
    Add(res, [Length(eps), np]);
  od;
  Print("ROW ", idx, " ", tw, " ", V, " A5:", res[1][1], ":", res[1][2], " S5:", res[2][1], ":", res[2][2], "\n");
end;
'''


def main():
    args = sys.argv[1:]
    lt, out = args[0], args[1]
    a, b = 0, 10 ** 9
    if '--rows' in args:
        a, b = map(int, args[args.index('--rows') + 1].split(':'))
    rows = []
    for idx, line in enumerate(open(lt)):
        if not (a <= idx < b):
            continue
        p = line.split()
        nums = []
        for t in p:
            if t.lstrip('-').isdigit():
                nums.append(int(t))
            else:
                break
        tw, V = nums[0], nums[1]
        st = structure(' '.join(map(str, nums[2:])))
        assert st['k'] == tw and st['sigma_connected']
        rows.append((idx, tw, V, st))
    with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as td:
        fn = os.path.join(td, 'gq.g')
        with open(fn, 'w') as fh:
            fh.write(GAP_HEAD)
            for idx, tw, V, st in rows:
                fh.write('DoRow(%d, %d, %d, %d, %s, %s);\n' % (idx, tw, V, st['ngen'], st['rels'], st['hgens']))
            fh.write('QUIT;\n')
        res = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True,
                             text=True).stdout
    with open(out, 'w') as fo:
        for line in res.splitlines():
            if line.startswith('ROW '):
                fo.write(line[4:] + '\n')


if __name__ == '__main__':
    main()
