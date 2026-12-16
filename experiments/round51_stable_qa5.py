#!/usr/bin/env python3
"""Round 51 `stable` (research/round-51-stable.md, section 2): exact membership in Q_{A5} and Q_{S5} through the
subgroups that contain H_Sigma (no enumeration of Hom(Gamma, S_5)).

Q_G = {P : some rho: Gamma(P) ->> G has rho(H_Sigma) != G} (Round 50, section 2).  For G = A_5 (simple) and
G = S_5 the following are equivalent (proved in the report, section 2.1):
  * P in Q_G;
  * Gamma has a subgroup L >= H_Sigma whose coset action Gamma -> Sym(Gamma/L) has image isomorphic to G and
    [Gamma : L] in {5, 6, 10} (G = A_5: L = rho^{-1}(M), M maximal in A_5: A_4, D_10, S_3), resp. in {2, 5, 6, 10}
    (G = S_5: M = A_5, S_4, AGL(1,5), S_3 x S_2; for M = A_5 the coset action has image Z/2, so that case is
    recorded separately: an index-2 subgroup L >= H_Sigma with Gamma ->> S_5 restricting onto A_5 on L; it is
    tested by asking whether some index-2 L >= H_Sigma exists at all, which never happened).
GAP's LowIndexSubgroupsFpGroup(Gamma, H_Sigma, 10) lists every subgroup of index <= 10 containing H_Sigma (up to
conjugacy in Gamma); the program reports, per row,
  ROW i k=.. V=.. nsub=[n_2..n_10] QA5=0|1 QS5=0|1 idx2=0|1 fpdeg=d imgs=[[index, |image|], ...]
fpdeg = least index of a proper subgroup L >= H_Sigma (the least degree of a *fixed-point* certificate,
Round 49 Prop. 4.3 (ii)), 0 if there is none of index <= 10.  `--cert FILE` writes one BCERT line (Round 48 format)
per row that is in Q_{A5}, with the A_5 coset action (checked by round48_stable_bcheck.py, no GAP).

  python3 -B round51_stable_qa5.py LT [--nmax 10] [--cert FILE] [--rows a:b] [--batch 40]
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
  local F, gens, G, H, lis, L, m, ct, perms, im, sz, nsub, qa5, qs5, idx2, fpdeg, imgs, best;
  F := FreeGroup(ngen, "g");
  gens := GeneratorsOfGroup(F);
  rels := List(rels, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  hg := List(hg, w -> Product(List(w, x -> gens[AbsInt(x)]^SignInt(x)), One(F)));
  G := F / rels;
  H := Subgroup(G, List(hg, w -> MappedWord(w, gens, GeneratorsOfGroup(G))));
  lis := LowIndexSubgroupsFpGroup(G, H, NMAX);
  nsub := List([1..NMAX], i -> 0);
  qa5 := 0; qs5 := 0; idx2 := 0; fpdeg := 0; imgs := []; best := fail;
  for L in lis do
    m := Index(G, L);
    nsub[m] := nsub[m] + 1;
    if m >= 2 then
      if fpdeg = 0 or m < fpdeg then fpdeg := m; fi;
      if m = 2 then idx2 := 1; fi;
      ct := CosetTableInWholeGroup(L);
      perms := List([1..ngen], i -> PermList(ct[2*i-1]));
      im := Group(Concatenation([()], perms));
      sz := Size(im);
      Add(imgs, [m, sz]);
      if m in [5, 6, 10] and sz = 60 and IsPerfectGroup(im) then
        qa5 := 1;
        if best = fail then best := List([1..ngen], i -> ct[2*i-1]); fi;
      fi;
      if m in [5, 6, 10] and sz = 120 and IdGroup(im) = [120, 34] then qs5 := 1; fi;
    fi;
  od;
  Print("ROW ", idx, " NSUB ", nsub{[2..NMAX]}, " QA5 ", qa5, " QS5 ", qs5, " IDX2 ", idx2, " FPDEG ", fpdeg,
        " IMGS ", imgs, " PERMS ", best, "\n");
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


def read_rows(lt):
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
    return rows


def main():
    lt = sys.argv[1]
    opt = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d  # noqa: E731
    nmax, batch = opt('--nmax', 10), opt('--batch', 40)
    certf = opt('--cert', '')
    rows = read_rows(lt)
    a, b = 0, len(rows)
    if '--rows' in sys.argv:
        a, b = (int(x) for x in sys.argv[sys.argv.index('--rows') + 1].split(':'))
    tmpdir = os.environ.get('TMPDIR', os.path.dirname(os.path.abspath(lt)))
    fc = open(certf, 'w') if certf else None
    for s0 in range(a, b, batch):
        sts = []
        for i in range(s0, min(b, s0 + batch)):
            tw, n, code = rows[i]
            st = structure(code)
            assert st['k'] == tw and st['V'] == n and st['ngen'] == n + 1 and st['sigma_connected']
            sts.append((i, st, code))
        res = run_gap([(i, st) for i, st, _ in sts], nmax, tmpdir)
        for i, st, code in sts:
            line = res.get(i, 'ROW %d MISSING' % i)
            if ' PERMS ' not in line:
                print('ROW %d k=%d V=%d %s' % (i + 1, st['k'], st['V'], line), flush=True)
                continue
            head, perms = line.split(' PERMS ')
            f = head.split()
            g = lambda key: f[f.index(key) + 1]  # noqa: E731
            nsub = head.split(' NSUB ')[1].split(' QA5 ')[0].replace(' ', '')
            imgs = head.split(' IMGS ')[1].replace(' ', '')
            print('ROW %d k=%d V=%d nsub=%s QA5=%s QS5=%s idx2=%s fpdeg=%s imgs=%s' % (
                i + 1, st['k'], st['V'], nsub, g('QA5'), g('QS5'), g('IDX2'), g('FPDEG'), imgs), flush=True)
            if fc and g('QA5') == '1':
                lst = eval(perms.strip())
                n = len(lst[0])
                imgs_e = edge_images(st, lst, n)
                rho = ';'.join('.'.join(map(str, im)) for im in imgs_e)
                fc.write('BCERT qa5 n=%d rho=%s code=%s\n' % (n, rho, code))
                fc.flush()
    if fc:
        fc.close()


if __name__ == '__main__':
    main()
