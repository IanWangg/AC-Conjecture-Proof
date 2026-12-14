#!/bin/bash
# Round 40, track exact: reproduction of every computation of research/round-40-exact.md.
# usage: WD=workdir bash experiments/round40_exact_runs.sh STEP
# WD must contain: seeds/ (the Round 39 seed files, as for experiments/round39_undirected_run.sh), ./sepsearch, ./lowindex, ./open37d
# (as in experiments/round37_exact_sep_pipeline.sh), the Round 39 signatures F3X (F3 bwl 21 L 26, `f3x.sig`) and V20B (V20b bwl 25 L 26,
# undirected) and the Round 36 directed signatures in OLD36/ (sig_TAG.txt).  Heavy steps follow the compute rules (nice, ulimit -v).
# Steps:
#   build      g++ builds of open39 (round39_undirected_open.cpp) and open40 (round40_exact_open.cpp)
#   q2         the five undirected reruns (V20a, V20c, U18a at their Round 36 bounds) with open39
#   q2sep      FAMOPEN separation / INFSTAB / HUBOPEN for the five runs (writes certificates/round40_exact_TAG_sep.txt)
#   q2cmp      sigcompare against the directed Round 36 signatures
#   hard2      PERM certificates for the two U18a cases open since Round 35 (experiments/round40_exact_coverperm.py)
#   e562       E562 bwl 30 L 32 (cap 120 and no cap), bwl 32 L 32, bwl 34 L 32 (no cap) and bwl 34 L 34 (no cap, node cap 350000) with open40
#   census     P3 census with E (Theorem 2) and Estar (Theorem 3) for F3 bwl 21 and V20b bwl 25
#   piececheck C++ piece data (open40 --pieceinfo) against the independent Python implementation
#   ballcheck  packed balls against frozen_family_sym (BALLCHECK_IN: lines "W s cap")
#   scanf3     time-boxed P3 scan of the F3 P3-not-C'(1/6) component lines (P3SCAN_TLIMIT seconds)
#   scanf3rest resumes scanf3 on the input lines after those already in scan_f3_p3.out (report: P3SCAN_TLIMIT=2258)
#   scanv20b   time-boxed P3 scan of the V20b component lines with P3 (C'(1/6) included)
#   thm3check  falsification test of Theorem 3 (THM3_IN: lines "W s EXTRA budget"; with env THM3_ANY=1 also non-P3 classes, heuristic)
#   nonp3      the non-P3 class of report section 4 with observed excess 3: partners by length and cap (--p3scan) and --ballcheck, caps 24-30
#   coverall   all Round 36 'cover' separations -> PERM lines (certificates/round40_exact_coverperm_r36.txt), sepcheck
#   ccensus    (Q4) classes without P3 by the condition C(k)
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
cd "${WD:-.}"
F3X=${F3X:-f3x.sig}; V20B=${V20B:-sig_v20b_b25_L26_u.txt}; OLD36=${OLD36:-old36}
H="nice -n 10 bash -c"
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -o open39 $ROOT/experiments/round39_undirected_open.cpp
  g++ -O2 -march=native -std=c++17 -o open40 $ROOT/experiments/round40_exact_open.cpp ;;
q2)
  for spec in "v20a_b22_L32_u v20a 22 32" "v20c_b22_L28_u v20c 22 28" "v20c_b22_L30_u v20c 22 30" "u18a_b22_L28_u u18a 22 28" "u18a_b20_L30_u u18a 20 30"; do
    set -- $spec
    WD=. TO=2400 bash $E/round39_undirected_run.sh ./open39 $1 $2 $3 $4 --symbfs --symconnect --descend
  done ;;
q2sep)
  PREV=""; for f in round37_exact_f3b21 round37_exact_f3b22 round37_exact_v20b25 round38_coverage_f3b21u round38_coverage_long230 round38_coverage_sampleB round38_coverage_scan30 round39_undirected_f3b21x round39_undirected_v20b25u round39_undirected_v20b26u round39_undirected_v22b24u; do PREV="$PREV $ROOT/certificates/${f}_sep.txt"; done
  for t in v20a_b22_L32 v20c_b22_L28 v20c_b22_L30 u18a_b22_L28 u18a_b20_L30; do WD=. bash $E/round40_exact_process.sh $t ${t}_u $PREV; done ;;
q2cmp)
  # REF as in experiments/round39_undirected_run.sh (generates D, |D| = 12)
  RV="1,1,0,-1;-1,0,3,1;-1,0,0,-1"; RU="1,-1,0,-1;-1,0,-3,1"
  for spec in "v20a_b22_L32 $RV" "v20c_b22_L28 $RV" "v20c_b22_L30 $RV" "u18a_b22_L28 $RU" "u18a_b20_L30 $RU"; do
    set -- $spec; t=$1
    python3 $E/round38_coverage_sigcompare.py "$2" $OLD36/sig_$t.txt runs/sig_${t}_u.txt > runs/cmp_$t.txt; head -8 runs/cmp_$t.txt; done ;;
hard2)
  # input: the two Round 36 cover lines (certificates/round36_fthree_r35_famsep.txt, r35_other_famopen_349 and _393) as "name W u v n ell X Y"
  printf '%s\n' "u18a_hard_1 xxxxxyXXXXyyXXYYY xxxxYxxxyyxYY xxxxxxxxxxyyyxYY 8 5 1 0 3 5 6 7 2 4 2 4 3 0 6 1 5 7" \
                "u18a_hard_2 xxxyXXyxxYXXXyxYY xxxyXXyxYxxYXXXY xxxxxxyxyXYxxxyXY 5 2 1 3 0 4 2 0 4 3 1 2" > cover2.in
  python3 $E/round40_exact_coverperm.py cover2.in | tee cover2.out
  grep '^PERM' cover2.out > cover2.perm; python3 $E/round36_coord_sepcheck.py cover2.perm ;;
e562)
  for spec in "e562_b30_L32_r 30 32" "e562_b30_L32_m 30 32 --mcap 100000" "e562_b32_L32_m 32 32 --mcap 100000" "e562_b34_L32_m 34 32 --mcap 100000"; do
    set -- $spec; tag=$1; b=$2; l=$3; shift 3
    WD=. TO=3000 bash $E/round39_undirected_run.sh ./open40 $tag e562 $b $l --symbfs --symconnect --descend $*
  done
  # bwl 34 L 34: partial closure, node cap 350000 (a full run did not fit the time budget)
  WD=. TO=2713 MAXN=350000 bash $E/round39_undirected_run.sh ./open40 e562_b34_L34_n350k e562 34 34 --symbfs --symconnect --descend --mcap 100000 ;;
census)
  python3 $E/round40_exact_p3caps.py census $F3X 26; python3 $E/round40_exact_p3caps.py census $V20B 26 ;;
piececheck)
  for s in $F3X $V20B; do awk '$1=="C"{print $3}' $s | sort -u > cls.tmp; ./open40 --pieceinfo cls.tmp > piece.tmp
    python3 $E/round40_exact_p3caps.py check piece.tmp | tail -1; done ;;
ballcheck)
  $H "ulimit -v 3000000; ./open40 --ballcheck ${BALLCHECK_IN:-ballcheck.in}" | tail -1 ;;
scanf3)
  python3 $E/round40_exact_p3caps.py scan $F3X 26 3000000 | awk '$6=="p3"' > p3scan_f3_p3only.in
  P3SCAN_TLIMIT=${P3SCAN_TLIMIT:-1800} $H 'ulimit -v 3000000; ./open40 --p3scan p3scan_f3_p3only.in' > scan_f3_p3.out ;;
scanv20b)
  python3 $E/round40_exact_p3caps.py scan $V20B 26 3000000 > p3scan_v20b25.in
  P3SCAN_TLIMIT=${P3SCAN_TLIMIT:-600} $H 'ulimit -v 3000000; ./open40 --p3scan p3scan_v20b25.in' > scan_v20b25.out ;;
scanf3rest)
  tail -n +$(( $(grep -c '^P3SCAN' scan_f3_p3.out) + 1 )) p3scan_f3_p3only.in > p3scan_f3_rest.in
  P3SCAN_TLIMIT=${P3SCAN_TLIMIT:-2258} $H 'ulimit -v 3000000; ./open40 --p3scan p3scan_f3_rest.in' > scan_f3_p3b.out ;;
thm3check)
  $H "ulimit -v 3000000; ./open40 --thm3check ${THM3_IN:-thm3c.in}" | tail -1 ;;
nonp3)
  W=xxxxyXYYxyyxxxxyy; S=xxxyxxxyxxxyxxxyxy; : > nonp3_scan.in; : > nonp3_bc.in
  for L in $(seq 18 30); do for C in $(seq $L 30); do echo "$W $S $L $C 2000000 x" >> nonp3_scan.in; done; done
  for C in $(seq 24 30); do echo "$W $S $C" >> nonp3_bc.in; done
  $H "ulimit -v 3000000; ./open40 --p3scan nonp3_scan.in; ./open40 --ballcheck nonp3_bc.in" ;;
coverall)
  (cd $ROOT && python3 - << 'PYEOF'
import glob
out = open('/dev/stdout', 'w')
for fn in sorted(glob.glob('certificates/round36_fthree_*famsep.txt')):
    cases = {}
    for l in open(fn):
        t = l.split()
        if not t: continue
        if t[0] == 'CASE': cases[t[1]] = t[2:5]
        elif t[0] == 'SEP' and len(t) > 2 and t[2] == 'cover':
            W, u, v = cases[t[1]]; tag = fn.split('round36_fthree_')[1].replace('_famsep.txt', '')
            out.write('%s:%s %s %s %s %s\n' % (tag, t[1], W, u, v, ' '.join(t[3:])))
PYEOF
  ) > coverall.in
  python3 $E/round40_exact_coverperm.py coverall.in | grep '^PERM' > coverall.perm
  python3 $E/round36_coord_sepcheck.py coverall.perm | tail -2 ;;
ccensus)
  python3 $E/round40_exact_p3caps.py ccensus $F3X; python3 $E/round40_exact_p3caps.py ccensus $V20B ;;
*) sed -n 2,25p "$0" ;;
esac
