"""Round 53 twfam: necessity half of Theorem C for the census survivors with Q_{T,t2} != 1 (and any others).
For a third partner (t2, beta, P') of a member w with abelian data (eps3, k, e1, e2):
  (1)+(3): rho5(d2)^eps3 ~ C^e1 in Gbar_5/<<rho5(t2)>>,   (2)+(3): rho5phi(d2)^eps3 ~ C^e2 in Gbar_5/<<rho5phi(t2)>>,
with d2 = beta^-1(c_P'), C = rho5(c5), e1 = det(ab w,(5,2)), e2 = det(ab phi(w),(5,2)).  A data row is EXCLUDED if one of
the two conjugacies fails in a finite quotient (the whole group if coset enumeration finishes within the limit, else
low-index subgroups and cyclic covers); a partner is excluded if every row of every frame is excluded.
usage: python3 round53_twfam_census.py SCRATCHDIR TIMEOUT SPECFILE [MAXINDEX MAXCOVER [t2 ...]]
(SPECFILE lines 'SPEC t2:X:Y:IX:IY:P''; defaults MAXINDEX 6, MAXCOVER 3; optional t2 filter)"""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L
def gw(w, m):
    out = []
    for c in w:
        out.append({'rho5phi': {'x': 'b*a^2', 'X': 'a^-2*b', 'y': 'a', 'Y': 'a^-1'},
                    'rho5': {'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b'}}[m][c])
    return '*'.join(out) if out else 'One(Fab)'
def rows_of(d2, t2):
    a, at = L.ab(d2), L.ab(t2); rows = set()
    for e3 in (1, -1):
        for k in range(-12, 13):
            v = (e3 * a[0] + k * at[0], e3 * a[1] + k * at[1])
            if v in [(7, 3), (-7, -3), (3, 1), (-3, -1)]:
                m = (2 * v[0] + v[1], v[0])
                rows.add((e3, k, 2 * v[0] - 5 * v[1], 2 * m[0] - 5 * m[1]))
    return sorted(rows)
GAPBODY = r'''
quots := function(K)
  local Q, ct, L, U, hU, AU, Am, Um, m, res;
  res := [];
  ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(K), RelatorsOfFpGroup(K), [] : max := 200000, silent := true);
  if ct <> fail then
    Q := List(ct{[1,3]}, PermList);
    Add(res, [Group(Q), Q[1], Q[2], "whole group"]);
    return res;
  fi;
  L := LowIndexSubgroupsFpGroup(K, MAXINDEX);
  for U in L do
    if Index(K, U) > 1 then
      Q := FactorCosetAction(K, U);
      Add(res, [Image(Q), Image(Q, K.1), Image(Q, K.2), Concatenation("index ", String(Index(K, U)))]);
    fi;
    if 0 in AbelianInvariants(U) then
      hU := MaximalAbelianQuotient(U); AU := Image(hU);
      for m in [2..MAXCOVER] do
        Am := Subgroup(AU, List(GeneratorsOfGroup(AU), g -> g^m));
        Um := PreImage(hU, Am);
        if Index(K, Um) <= 2000 then
          Q := FactorCosetAction(K, Um);
          Add(res, [Image(Q), Image(Q, K.1), Image(Q, K.2), Concatenation("cover m = ", String(m), " of index ", String(Index(K, U)))]);
        fi;
      od;
    fi;
  od;
  return res;
end;;
separated := function(Qs, u, v)   # u, v words in Fab; true if some quotient separates u from v (non-conjugate)
  local q, P, h;
  for q in Qs do
    P := q[1];
    h := GroupHomomorphismByImagesNC(Fab, P, [a, b], [q[2], q[3]]);
    if not IsConjugate(P, Image(h, u), Image(h, v)) then return q[4]; fi;
  od;
  return false;
end;;
'''
if __name__ == '__main__':
    sd, to, specfile = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    mi = int(sys.argv[4]) if len(sys.argv) > 4 else 6; mc = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    only = set(sys.argv[6:])
    os.makedirs(sd, exist_ok=True)
    specs = {}
    for ln in open(specfile):
        if ln.startswith('SPEC'):
            t2, X, Y, IX, IY, P = ln.split()[1].split(':'); specs.setdefault(t2, []).append((X, Y, IX, IY, int(P)))
    for i, (t2, frs) in enumerate(specs.items()):
        if only and t2 not in only: continue
        lines = [f'MAXINDEX := {mi};; MAXCOVER := {mc};;', 'Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;', f'C := {gw(L.C5, "rho5")};;', GAPBODY,
                 f'K1 := Fab / [a^5, b^2, {gw(t2, "rho5")}];; K2 := Fab / [a^5, b^2, {gw(t2, "rho5phi")}];;',
                 'Q1 := quots(K1);; Q2 := quots(K2);;',
                 f'Print("t2 = {t2}: quotients tested: ", Length(Q1), " (rho5 side), ", Length(Q2), " (rho5phi side)\\n");',
                 'allx := true;;']
        for (X, Y, IX, IY, P) in frs:
            assert L.red(L.apply((X, Y), IX)) == 'x' and L.red(L.apply((X, Y), IY)) == 'y'
            c = L.C5 if P == 5 else L.C7
            d2 = L.red(L.apply((IX, IY), c))
            rows = rows_of(d2, t2)
            lines.append(f'D1 := {gw(d2, "rho5")};; D2 := {gw(d2, "rho5phi")};; fx := true;;')
            lines.append(f'Print("  frame ({X}, {Y}) P\' = {P}: |d2| = {len(d2)}, rows (eps3, k, e1, e2) = {rows}\\n");')
            for (e3, k, e1, e2) in rows:
                lines.append(f's1 := separated(Q1, D1^({e3}), C^({e1}));; s2 := separated(Q2, D2^({e3}), C^({e2}));;')
                lines.append(f'Print("    row ({e3}, {k}, {e1}, {e2}): (1)+(3) separated: ", s1, "; (2)+(3) separated: ", s2, "\\n");')
                lines.append('if s1 = false and s2 = false then fx := false; fi;')
            lines.append('if not fx then allx := false; fi;')
            lines.append('Print("    frame excluded: ", fx, "\\n");')
        lines.append(f'Print("  PARTNER {t2} EXCLUDED (no member of W_t has it as third partner): ", allx, "\\n");')
        lines.append('QUIT;')
        fn = os.path.join(sd, f'census_{i}.g'); open(fn, 'w').write('\n'.join(lines) + '\n')
        try:
            r = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=to)
            print('\n'.join(l for l in r.stdout.splitlines() if not l.startswith('#I')), flush=True)
            if r.returncode != 0 or 'Error' in r.stderr: print('  GAP stderr:', r.stderr[-500:], flush=True)
        except subprocess.TimeoutExpired as e:
            out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')
            print(out.strip()); print(f'  TIMEOUT after {to}s for {t2}', flush=True)
