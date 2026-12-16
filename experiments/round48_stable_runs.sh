#!/bin/bash
# Round 48 `stable` (research/round-48-stable.md): the commands behind sections 2-5.
#
#   bash experiments/round48_stable_runs.sh S R47
#
#   S   = absolute scratch directory (outputs)
#   R47 = Round 47's tw = V tables: the directory holding v{3,4,5}.lt/.tab/.res, open{4,5,6}.lt(.idx),
#         flag{3,4,5}.lt(.idx) and open{4,5}.exact.txt, as written by experiments/round47_stable_runs.sh twv
#
# Every heavy job runs under nice and a 3 GB address-space limit; at most one at a time.  GAP 4.12 is needed by
# round48_stable_bdry.py and round48_stable_kerfree.py; the checker and the dihedral test use Python only.
set -eu
S=$1
R47=$2
E=$(cd "$(dirname "$0")" && pwd)
H="nice -n 10"
mkdir -p "$S"
cd "$S"
lim() { $H bash -c "ulimit -v 3000000; $*"; }

# Section 2: Theorem D on the flagged rows (all FREE) and the independent kernel test
for V in 3 4 5; do
  lim python3 -B $E/round48_stable_bdry.py $R47/flag$V.lt f$V --lim 100000 --nmax 6
  lim python3 -B $E/round48_stable_kerfree.py $R47/flag$V.lt k$V.out
done
lim python3 -B $E/round48_stable_kerfree.py $R47/open4.lt kopen4.out        # negative control
# calibration on the complete V = 3, 4 layers (V = 4: about 3.5 min)
for V in 3 4; do
  lim python3 -B $E/round48_stable_bdry.py $R47/v$V.lt v$V --lim 100000 --nmax 6 --batch 100
  python3 -B $E/round48_stable_bcheck.py v$V.bcert
done

# Section 3: the dihedral boundary test (Python only)
lim python3 -B $E/round48_stable_dihedral.py $R47/v3.lt d3
lim python3 -B $E/round48_stable_dihedral.py $R47/v4.lt d4 --primes 2,3,5,7,11
# V = 5: the 5,453 rows without a structure (v5ns.lt / v5ns.meta as written by the snippet below; about 8 min)
python3 -B - "$R47" <<'EOF'
import sys
R47 = sys.argv[1]
tab = [l.split() for l in open(R47 + '/v5.tab')]
lts = list(open(R47 + '/v5.lt'))
res = [int(l.split()[2]) for l in open(R47 + '/v5.res')]
flag = set(int(x) for x in open(R47 + '/flag5.lt.idx').read().split())
out, meta = open('v5ns.lt', 'w'), open('v5ns.meta', 'w')
for i, (t, lt, r) in enumerate(zip(tab, lts, res), 1):
    f = dict(x.split('=', 1) for x in t[2:])
    if f['lp'] == 'FEAS':
        continue
    v = 'FREE_resid' if r == 0 else 'FREE_thmD' if i in flag else 'NONFREE_exact37'
    out.write(lt)
    meta.write('%d %s ulen=%s %s\n' % (i, t[0], f['ulen'], v))
EOF
lim python3 -B $E/round48_stable_dihedral.py v5ns.lt d5ns --primes 2,3,5,7,11
python3 -B $E/round48_stable_bcheck.py d3.dcert d4.dcert d5ns.dcert

# Section 4: the 128 non-free structureless V = 5 rows without a dihedral obstruction -> degree-4 certificates
python3 -B -c "
lt = list(open('v5ns.lt')); meta = [l.split() for l in open('v5ns.meta')]; dv = [l.split() for l in open('d5ns.dver')]
o = open('v5nodih.lt', 'w'); m = open('v5nodih.meta', 'w')
for l, mm, d in zip(lt, meta, dv):
    if mm[3].startswith('NONFREE') and d[-1] == 'NO_DIHEDRAL_OBSTRUCTION':
        o.write(l); m.write(' '.join(mm) + '\n')
"
lim python3 -B $E/round48_stable_bdry.py v5nodih.lt v5nodih --lim 5000 --nmax 4 --batch 6
python3 -B $E/round48_stable_bcheck.py v5nodih.bcert

# Section 5: the open V = 6 rows, segments of 5,000 rows (about 21 min each on the shared machine);
# Round 48 ran segments 0 and 1 (rows 1-10,000)
for seg in 0 1 2 3 4; do
  a=$((seg*5000)); b=$(( (seg+1)*5000 )); [ $b -gt 24393 ] && b=24393
  lim python3 -B $E/round48_stable_bdry.py $R47/open6.lt o6seg$seg --lim 5000 --nmax 4 --batch 50 --rows $a:$b
  python3 -B $E/round48_stable_bcheck.py o6seg$seg.bcert
  # independent freeness check of the FREE rows
  python3 -B -c "
import sys
lt = list(open('$R47/open6.lt'))
o = open('o6free$seg.lt', 'w')
for l in open('o6seg$seg.ver'):
    p = l.split()
    if p[-1] == 'FREE_THM_D':
        o.write(lt[int(p[0]) - 1])
"
  lim python3 -B $E/round48_stable_kerfree.py o6free$seg.lt ko6free$seg.out --batch 100
done
