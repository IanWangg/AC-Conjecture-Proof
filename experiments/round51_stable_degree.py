#!/usr/bin/env python3
"""Round 51 `stable` (research/round-51-stable.md, section 3): the least degree of a finite certificate.

For a contractible special polyhedron P with tw(P) = k >= 1, a *finite certificate* (Round 48, Theorem D (iv')) is a
finite Gamma-set X on which H_Sigma has more orbits than Gamma.  Splitting X into Gamma-orbits, a certificate of size
<= n exists iff a TRANSITIVE one of size <= n exists, i.e. iff some subgroup L of Gamma of index m <= n has
H_Sigma L != Gamma (H_Sigma not transitive on the coset space L\\Gamma); and padding with fixed points shows that the
least such m, d(P), is also the least size of any certificate.

Per row ("tw V code [label...]", Round 34 programme code as in Rounds 47-50) this program builds Gamma and the
generators of H_Sigma with Round 48's `structure` (round48_stable_bdry.py, unchanged) and asks GAP 4.12 for
  LowIndexSubgroupsFpGroup(Gamma, NMAX)      all subgroups of index <= NMAX, up to conjugacy,
and for every one of index m >= 2 the orbits of H_Sigma on the m cosets (right action of the coset table).  Output:
  ROW i k=.. V=.. sub=[s_2,...,s_NMAX] cert=[c_2,...,c_NMAX] dmin=d|>NMAX imgs=...
s_m = number of conjugacy classes of subgroups of index m, c_m = how many of them give a certificate (H_Sigma
intransitive), dmin = least m with c_m > 0.  For the least-degree certificate a BCERT line in Round 48's format is
written (`--cert FILE`; checked by round48_stable_bcheck.py, which uses neither GAP nor this program).  Since every
transitive Gamma-set of size m is a coset space of a subgroup of index m, `dmin > n` is a proof (modulo GAP's
LowIndexSubgroups) that P has no certificate of size <= n.

  python3 -B round51_stable_degree.py LT [--nmax 7] [--cert FILE] [--rows a:b]
"""
import os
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
  local F, gens, G, H, lis, L, m, ct, perms, S, hom, orbs, sub, cert, dmin, best, imgs, im;
  F := FreeGroup(ngen, "g");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  hg := List(hg, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  H := List(hg, w -> MappedWord(w, gens, GeneratorsOfGroup(G)));
  lis := LowIndexSubgroupsFpGroup(G, NMAX);
  sub := List([1..NMAX], i -> 0);
  cert := List([1..NMAX], i -> 0);
  dmin := 0; best := fail; imgs := [];
  for L in lis do
    m := Index(G, L);
    sub[m] := sub[m] + 1;
    if m >= 2 then
      ct := CosetTableInWholeGroup(L);
      perms := List([1..ngen], i -> PermList(ct[2*i-1]));
      S := SymmetricGroup(m);
      hom := GroupHomomorphismByImagesNC(G, S, GeneratorsOfGroup(G), perms);
      orbs := Orbits(Group(Concatenation([()], List(H, h -> Image(hom, h)))), [1..m]);
      if Length(orbs) > 1 then
        cert[m] := cert[m] + 1;
        im := Group(perms);
        Add(imgs, [m, Size(im), List(orbs, Length)]);
        if dmin = 0 or m < dmin then dmin := m; best := List([1..ngen], i -> ct[2*i-1]); fi;
      fi;
    fi;
  od;
  Print("ROW ", idx, " SUB ", sub{[2..NMAX]}, " CERT ", cert{[2..NMAX]}, " DMIN ", dmin, " IMGS ", imgs, " PERMS ", best, "\n");
end;
'''


def run_gap(rows, nmax, tmpdir):
    fd, fn = tempfile.mkstemp(suffix='.g', dir=tmpdir)
    with os.fdopen(fd, 'w') as fh:
        fh.write(GAP_HEAD % nmax)
        for idx, st in rows:
            fh.write('DoRow(%d, %d, %s, %s);\n' % (idx, st['ngen'], st['rels'], st['hgens']))
        fh.write('QUIT;\n')
    out = subprocess.run(['gap', '-q', '-o', '2g', fn], stdin=subprocess.DEVNULL, capture_output=True,
                         text=True).stdout
    os.unlink(fn)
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
    nmax = opt('--nmax', 7)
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
    res = run_gap([(i, st) for i, st, _ in sts], nmax, tmpdir)
    fc = open(certf, 'w') if certf else None
    for i, st, code in sts:
        line = res.get(i, 'ROW %d MISSING' % i)
        if 'PERMS' not in line:
            print('ROW %d k=%d V=%d %s' % (i + 1, st['k'], st['V'], line))
            continue
        head, perms = line.split(' PERMS ')
        p = head.split(' SUB ')[1]
        sub = eval(p.split(' CERT ')[0])
        cert = eval(p.split(' CERT ')[1].split(' DMIN ')[0])
        dmin = int(p.split(' DMIN ')[1].split(' IMGS ')[0])
        imgs = p.split(' IMGS ')[1].strip()
        dtxt = str(dmin) if dmin > 0 else '>%d' % nmax
        print('ROW %d k=%d V=%d sub=%s cert=%s dmin=%s imgs=%s' % (i + 1, st['k'], st['V'], sub, cert, dtxt,
                                                                imgs.replace(' ', '')))
        if fc and dmin > 0:
            lst = eval(perms.strip())
            imgs_e = edge_images(st, lst, dmin)
            rho = ';'.join('.'.join(map(str, im)) for im in imgs_e)
            fc.write('BCERT lowidx n=%d rho=%s code=%s\n' % (dmin, rho, code))
    if fc:
        fc.close()


if __name__ == '__main__':
    main()
