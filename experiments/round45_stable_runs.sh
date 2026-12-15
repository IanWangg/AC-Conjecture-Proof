#!/bin/bash
# Round 45 `stable` (research/round-45-stable.md): the job chain.
#   bash round45_stable_runs.sh S FQW PART     S = scratch directory (absolute), FQW = the FQW repository copy read by
#                                               round44_public_fqw.py (github.com/lucasfagan/Fake-Surfaces, CSV only)
#   PART in {build, disctypes, fqw, v7, v7n, controls, regcheck, b3walk, q3}
#   (b3walk and q3 read TYPES = the directory of Round 44's type samples NAME.lt, round44_stable_runs.sh)
# Heavy parts follow the compute rules: nice -n 10, ulimit -v 3000000, one at a time, each under 90 minutes.
# SnapPy and Regina (parts regcheck, b3walk): PYLIB = Round 44's pip --target directory (SnapPy 3.3.2, Regina 7.4).
set -e
S=$1
FQW=$2
PART=$3
R=/home/user/ac-conjecture-proof
E=$R/experiments
H="nice -n 10"
PYLIB=${PYLIB:-/tmp/claude-0/s/481689775154/scratchpad/stable44/pylib}
mkdir -p "$S" "$S/bin" "$S/ctl"
cd "$S"
case "$PART" in
build)
  # Round 41's all-twisted enumerator, Round 39's freeness prover (greedy residual), Round 37's non-freeness prover
  cd bin
  sed 's/^int main(int argc, char\*\* argv) {/int round35_main(int argc, char** argv) {/' $E/round35_stable_mm.cpp > round35_mm_lib.cpp
  sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' $E/round37_stable_exact.cpp > round37_exact_lib.cpp
  sed 's/^int main(int argc, char\*\* argv) {/int round39_main(int argc, char** argv) {/' $E/round39_stable_resid.cpp > round39_resid_lib.cpp
  for p in "enumtw41 round41_stable_enumtw" "resid39 round39_stable_resid" "exact37 round37_stable_exact" "a5_40 round40_stable_a5"; do
    set -- $p; g++ -O2 -march=native -std=c++17 -I . -I $E -o $1 $E/$2.cpp; done
  ;;
disctypes)
  # Lemma 1.2: the 410 normal disc types of a truncated tetrahedron; only the 12 edge-end discs have negative area
  python3 -B $E/round45_stable_disctypes.py > disctypes.txt
  ;;
fqw)
  # Q1: pi-angle structures on all all-twisted contractible FQW rows, V = 1..6 (uniform / forced / feasibility LP;
  # Farkas certificates for NONE), every structure printed (--points), then re-checked from FQW's disks alone by
  # round45_stable_anglecheck.py.  V = 6: about 6 minutes here.
  mkdir -p pts
  for c in 1 2 3 4 5 6; do
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round45_stable_fqwangles.py $FQW $c pts/v$c.pts.txt --select alltw --feas --farkas --points" > pts/v$c.tally
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round45_stable_anglecheck.py $FQW $c pts/v$c.pts.txt" > pts/v$c.check
    # 0/1 structures (pi-corner systems), exhaustive search
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round45_stable_taut01.py $FQW $c pts/v$c.taut01.txt"
  done
  ;;
v7)
  # V = 7 sample: parts R of 2000 at position 10 of Round 41's enumerator (75 s each; part 0: 600 s), then the angles
  ( cd bin; $H bash -c "ulimit -v 3000000; timeout 600 ./enumtw41 7 $S/v7_p0of2000q10.txt --part 0 2000 10" > $S/v7_p0of2000q10.log 2>&1 || true
    for r in 1 3 17 250 777 1234 1999; do
      $H bash -c "ulimit -v 3000000; timeout 75 ./enumtw41 7 $S/v7_p${r}of2000q10.txt --part $r 2000 10" > $S/v7_p${r}of2000q10.log 2>&1 || true
    done )
  cat v7_p*of2000q10.txt | sort -u -k4 > v7_sample.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_codeangles.py v7_sample.txt --farkas --taut01" > v7_sample.ang
  ;;
controls)
  # FQW V = 6 contractible rows with tw = 0..6 (300 random rows each): pi-angle verdict, programme canonical code,
  # greedy residual (resid 0 = certified free), and exact37 non-freeness certificates for the rows with a structure
  for k in 0 1 2 3 4 5 6; do
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round45_stable_fqwcontrol.py $FQW 6 ctl/v6tw$k --tw $k --sample 300"
    if [ $k -ge 1 ]; then
      $H bash -c "ulimit -v 3000000; ./bin/resid39 resid ctl/v6tw$k.lt --out ctl/v6tw$k.res" > ctl/v6tw$k.resid.log 2>&1
      paste -d' ' ctl/v6tw$k.ang <(awk '{print "resid="$3}' ctl/v6tw$k.res) > ctl/v6tw$k.tab
      awk '$4=="struct=Y" {print NR}' ctl/v6tw$k.tab > ctl/v6tw$k.ylines
      # exact37 on the first 40 rows with a structure (an independent check of Corollary A': non-free)
      awk 'NR==FNR {y[$1]=1; next} (FNR in y)' ctl/v6tw$k.ylines ctl/v6tw$k.lt | head -40 > ctl/v6tw$k.struct.lt
      if [ -s ctl/v6tw$k.struct.lt ]; then
        $H bash -c "ulimit -v 3000000; timeout 300 ./bin/exact37 test ctl/v6tw$k.struct.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert ctl/v6tw$k.nfcert" > ctl/v6tw$k.exact.txt 2>&1 || true
        python3 -B $E/round37_stable_certcheck.py ctl/v6tw$k.nfcert > ctl/v6tw$k.certcheck.txt 2>&1 || true
      fi
    fi
  done
  ;;
v7n)
  # second V = 7 sample: one N move applied to 3,000 random all-twisted V = 6 FQW rows, then the angles
  mkdir -p v7n
  $H bash -c "ulimit -v 3000000; python3 -I -B $E/round45_stable_fqwcontrol.py $FQW 6 v7n/src6 --tw 7 --sample 3000" > v7n/src6.log
  $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_v7n.py v7n/src6.lt v7n/v7n.lt" > v7n/v7n.log
  $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_codeangles.py v7n/v7n.lt --farkas --taut01" > v7n/v7n.ang
  ;;
q3)
  # exact comparison (A_5 counts, cover signatures of M~ up to degree 5) of the walk's members with the type samples
  # (run the b3walk part with TYPES set first)
  PYTHONPATH=$PYLIB $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_q3compare.py b3walk.txt b3walk.a5 $TYPES types.a5 --kmax 5" > q3compare.txt 2>&1
  ;;
regcheck)
  # falsification test of Theorem A on Regina's ideal triangulations of handlebodies (randomised by Pachner moves)
  PYTHONPATH=$PYLIB $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_regcheck.py --walks 40 --steps 8 --seed 45" > regcheck.txt 2>&1
  ;;
b3walk)
  # Q3: random T/N walks in B^3's class from Round 41's cap-6 tw = 2 classes; M~ (volume, H_1, H_1 of the 2-fold
  # cyclic covers) of the tw = 2 members with V = 8..11, then the exact A_5 counts of their Gamma, and the same data
  # for Round 44's type samples of B^3, C4 and R107 (TYPES = Round 44's orb/types/*.lt)
  PYTHONPATH=$PYLIB $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_b3walk.py $R/results/round41_stable_q2_b3tw2_counts.txt.gz b3walk.txt --steps 3000 --walks 400 --vmin 8 --vmax ${B3VMAX:-11} --twmax 4 --seed 45 --timelimit ${B3TL:-1500}" > b3walk.log 2>&1
  sed -n 's/^V=\([0-9]*\) tw=2 .* code=\(.*\)$/2 \1 \2/p' b3walk.txt > b3walk.lt
  $H bash -c "ulimit -v 3000000; ./bin/a5_40 a5 b3walk.lt --countonly 1 --tietze 1" > b3walk.a5 2>&1
  if [ -n "$TYPES" ]; then
    PYTHONPATH=$PYLIB $H bash -c "ulimit -v 3000000; python3 -B $E/round45_stable_b3walk.py --lt $TYPES/*.lt" > types.inv
    for f in $TYPES/*.lt; do echo "== $(basename $f)"; ./bin/a5_40 a5 $f --countonly 1 --tietze 1; done > types.a5 2>&1
  fi
  ;;
*)
  echo "unknown part $PART"; exit 1 ;;
esac
