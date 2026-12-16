#!/usr/bin/env python3
"""Round 53 `stable` (research/round-53-stable.md, section 3): the least certificate degree d(P) by GAP's low-index
subgroups on a SIMPLIFIED presentation of Gamma.

Round 51's `round51_stable_degree.py` runs `LowIndexSubgroupsFpGroup` on Round 48's presentation of Gamma (V + 1
generators, one per non-tree edge), which is slow beyond index 8.  This program builds the same Gamma and the same
generators of H_Sigma with Round 48's `structure` (round48_stable_bdry.py, unchanged), passes to a simplified
presentation (GAP `IsomorphismSimplifiedFpGroup`; the images of the generators of H_Sigma are mapped through the
isomorphism), and then, exactly as Round 51: for every conjugacy class of subgroups L of index m <= NMAX, the orbits
of H_Sigma on the m cosets (coset table of L, right action) decide whether L gives a certificate
(`exists_split_iff`, Lean `Round52.StableDegree`: d(P) = min{[Gamma : L] : H_Sigma L != Gamma}).  Output per row:
  ROW i k=.. V=.. ngen=g sub=[s_2..s_NMAX] cert=[c_2..c_NMAX] dmin=d|>NMAX imgs=[[m, |image|, H-orbit sizes], ...]
For the least-degree certificate a BCERT line in Round 48's format is written (--cert FILE): the permutation images
of the ORIGINAL generators (non-tree edges) are obtained by composing with the isomorphism, so the line is checked by
round48_stable_bcheck.py exactly like Round 51's lines (the checker uses neither GAP nor this program).

  python3 -B round53_stable_lowidx.py LT [--nmax 10] [--cert FILE] [--rows a:b]
  python3 -B round53_stable_lowidx.py LT --dihedral P [--cert FILE]
     instead of low-index subgroups: all epimorphisms onto the dihedral group D_P (GAP GQuotients onto
     DihedralGroup(IsPermGroup, 2P), acting on P points), the H_Sigma-orbits on the P points for each, and a BCERT
     line for the first split one (H_Sigma intransitive): a certificate of degree P.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round48_stable_bdry import structure, edge_images  # noqa: E402

GAP_HEAD = r'''
SetInfoLevel(InfoWarning, 0);
NMAX := %d;
DoRow := function(idx, ngen, rels, hg)
  local F, gens, G, H, iso, S, HS, lis, L, m, ct, perms, Sm, hom, orbs, sub, cert, dmin, best, imgs, im, homG, gg;
  F := FreeGroup(ngen, "g");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  hg := List(hg, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  H := List(hg, w -> MappedWord(w, gens, GeneratorsOfGroup(G)));
  iso := IsomorphismSimplifiedFpGroup(G);
  S := Range(iso);
  HS := List(H, h -> Image(iso, h));
  gg := List(GeneratorsOfGroup(G), g -> Image(iso, g));
  lis := LowIndexSubgroupsFpGroup(S, NMAX);
  sub := List([1..NMAX], i -> 0);
  cert := List([1..NMAX], i -> 0);
  dmin := 0; best := fail; imgs := [];
  for L in lis do
    m := Index(S, L);
    sub[m] := sub[m] + 1;
    if m >= 2 then
      ct := CosetTableInWholeGroup(L);
      perms := List([1..Length(GeneratorsOfGroup(S))], i -> PermList(ct[2*i-1]));
      Sm := SymmetricGroup(m);
      hom := GroupHomomorphismByImagesNC(S, Sm, GeneratorsOfGroup(S), perms);
      orbs := Orbits(Group(Concatenation([()], List(HS, h -> Image(hom, h)))), [1..m]);
      if Length(orbs) > 1 then
        cert[m] := cert[m] + 1;
        im := Group(perms);
        Add(imgs, [m, Size(im), List(orbs, Length)]);
        if dmin = 0 or m < dmin then
          dmin := m;
          best := List(gg, g -> ListPerm(Image(hom, g), m));
        fi;
      fi;
    fi;
  od;
  Print("ROW ", idx, " NGEN ", Length(GeneratorsOfGroup(S)), " SUB ", sub{[2..NMAX]}, " CERT ", cert{[2..NMAX]},
        " DMIN ", dmin, " IMGS ", imgs, " PERMS ", best, "\n");
end;
'''


GAP_DIH = r'''
SetInfoLevel(InfoWarning, 0);
PDIH := %d;
DoRow := function(idx, ngen, rels, hg)
  local F, gens, G, H, iso, S, HS, gg, D, qs, q, orbs, nsplit, best, imgs, sub, cert, m;
  F := FreeGroup(ngen, "g");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  hg := List(hg, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  H := List(hg, w -> MappedWord(w, gens, GeneratorsOfGroup(G)));
  iso := IsomorphismSimplifiedFpGroup(G);
  S := Range(iso);
  HS := List(H, h -> Image(iso, h));
  gg := List(GeneratorsOfGroup(G), g -> Image(iso, g));
  D := DihedralGroup(IsPermGroup, 2 * PDIH);
  qs := GQuotients(S, D);
  nsplit := 0; best := fail; imgs := [];
  for q in qs do
    orbs := Orbits(Group(Concatenation([()], List(HS, h -> Image(q, h)))), [1..PDIH]);
    Add(imgs, [PDIH, Size(Group(Concatenation([()], List(HS, h -> Image(q, h))))), List(orbs, Length)]);
    if Length(orbs) > 1 then
      nsplit := nsplit + 1;
      if best = fail then best := List(gg, g -> ListPerm(Image(q, g), PDIH)); fi;
    fi;
  od;
  sub := List([1..PDIH], i -> 0); cert := List([1..PDIH], i -> 0);
  sub[PDIH] := Length(qs); cert[PDIH] := nsplit;
  if nsplit > 0 then m := PDIH; else m := 0; fi;
  Print("ROW ", idx, " NGEN ", Length(GeneratorsOfGroup(S)), " SUB ", sub{[2..PDIH]}, " CERT ", cert{[2..PDIH]},
        " DMIN ", m, " IMGS ", imgs, " PERMS ", best, "\n");
end;
'''


def run_gap(rows, nmax, tmpdir, head=None):
    fd, fn = tempfile.mkstemp(suffix='.g', dir=tmpdir)
    with os.fdopen(fd, 'w') as fh:
        fh.write((head or GAP_HEAD) % nmax)
        for idx, st in rows:
            fh.write('DoRow(%d, %d, %s, %s);\n' % (idx, st['ngen'], st['rels'], st['hgens']))
        fh.write('QUIT;\n')
    out = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True,
                         text=True).stdout
    os.unlink(fn)
    out = re.sub(r'\x1b\[[0-9;]*m', '', out)
    txt = out.replace('\\\n', '').replace('\n ', ' ')
    res = {}
    cur = None
    for line in txt.split('\n'):
        if line.startswith('ROW '):
            cur = int(line.split()[1])
            res[cur] = line
        elif cur is not None and line.strip():
            res[cur] += ' ' + line.strip()
    return res


def main():
    lt = sys.argv[1]
    opt = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d  # noqa: E731
    nmax = opt('--nmax', 10)
    certf = opt('--cert', '')
    rows = []
    for line in open(lt):
        p = line.split()
        if not p:
            continue
        nums = []
        for t in p:
            if t.lstrip('-').isdigit():
                nums.append(t)
            else:
                break
        rows.append((int(nums[0]), int(nums[1]), ' '.join(nums[2:])))
    a, b = 0, len(rows)
    if '--rows' in sys.argv:
        a, b = (int(x) for x in sys.argv[sys.argv.index('--rows') + 1].split(':'))
    tmpdir = os.environ.get('TMPDIR', os.path.dirname(os.path.abspath(lt)))
    sts = []
    for i in range(a, b):
        tw, n, code = rows[i]
        st = structure(code)
        assert st['k'] == tw and st['V'] == n and st['ngen'] == n + 1 and st['sigma_connected']
        sts.append((i, st, code))
    pdih = opt('--dihedral', 0)
    if pdih:
        res = run_gap([(i, st) for i, st, _ in sts], pdih, tmpdir, GAP_DIH)
        nmax = pdih
    else:
        res = run_gap([(i, st) for i, st, _ in sts], nmax, tmpdir)
    fc = open(certf, 'w') if certf else None
    for i, st, code in sts:
        line = res.get(i, 'ROW %d MISSING' % i)
        if 'PERMS' not in line:
            print('ROW %d k=%d V=%d %s' % (i + 1, st['k'], st['V'], line))
            continue
        head, perms = line.split(' PERMS ')
        ngen = int(head.split(' NGEN ')[1].split(' SUB ')[0])
        p = head.split(' SUB ')[1]
        sub = eval(p.split(' CERT ')[0])
        cert = eval(p.split(' CERT ')[1].split(' DMIN ')[0])
        dmin = int(p.split(' DMIN ')[1].split(' IMGS ')[0])
        imgs = p.split(' IMGS ')[1].strip()
        dtxt = str(dmin) if dmin > 0 else '>%d' % nmax
        print('ROW %d k=%d V=%d ngen=%d sub=%s cert=%s dmin=%s imgs=%s' % (i + 1, st['k'], st['V'], ngen, sub, cert,
                                                                         dtxt, imgs.replace(' ', '')))
        if fc and dmin > 0:
            ptxt = re.sub(r'\[\s*(-?\d+)\s*\.\.\s*(-?\d+)\s*\]',  # GAP prints ranges as [ a .. b ]
                          lambda mm: str(list(range(int(mm.group(1)), int(mm.group(2)) + 1))), perms.strip())
            lst = eval(ptxt)
            imgs_e = edge_images(st, lst, dmin)
            rho = ';'.join('.'.join(map(str, im)) for im in imgs_e)
            fc.write('BCERT %s n=%d rho=%s code=%s\n' % ('dihedral53' if pdih else 'lowidx53', dmin, rho, code))
    if fc:
        fc.close()


if __name__ == '__main__':
    main()
