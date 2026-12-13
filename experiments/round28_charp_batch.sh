#!/bin/bash
# Round 28 `charp`: close a three-label CRT chart over F_p by the self-odd splitting (report §4).
#   usage: experiments/round28_charp_batch.sh <signs> <p> <SO list> <cover list> <chartdir> <outdir>
#   <signs> e.g. -+-  ; <SO list> comma-separated W-names ; <cover list> comma-separated W-names
# Steps (all single-threaded, RLIMIT_AS 2.9 GB, nice 10, via round28_charp_split.py):
#   0. weight-free chart triv3_<s>_wxxx_p<p>.sing (round26_nilpotent_gen.py --wvals x,x,x) if missing
#   1. free   : I + s                       (part where every self-odd class vanishes)
#   2. sq     : I + s^2, test s ⊆ I + s^2    (=> exact splitting R = R/s x R[e^-1])
#   3. cover  : I + (cover list), test s ⊆ it (=> R[e^-1] covered by the D(W_c), c in cover list)
#   4. wc1:c  : weight-free chart, W_c = 1, w0 inverted  (= R[W_c^-1] for chi-homogeneous f)
set -u
S="$1"; P="$2"; SO="$3"; COV="$4"; CD="$5"; OD="$6"
R=/home/user/ac-conjecture-proof
case "$S" in "++-") T=ppm;; "-+-") T=mpm;; "-++") T=mpp;; "+--") T=pmm;; "+-+") T=pmp;; *) T=x;; esac
W1="$CD/triv3_${T}_w1xx_p${P}.sing"; WX="$CD/triv3_${T}_wxxx_p${P}.sing"
mkdir -p "$OD"
if [ ! -f "$WX" ]; then
  nice -n 10 bash -c "ulimit -v 3000000; python3 -B $R/experiments/round26_nilpotent_gen.py --char $P --wvals x,x,x -- triv3 $S $WX" > "$OD/gen_${T}_p${P}.log" 2>&1
fi
for MODE in free sq "cover:$COV"; do
  nice -n 10 bash -c "ulimit -v 3000000; python3 -B $R/experiments/round28_charp_split.py $W1 $MODE $OD --so $SO --timeout 3000"
done
for C in $(echo "$COV" | tr ',' ' '); do
  nice -n 10 bash -c "ulimit -v 3000000; python3 -B $R/experiments/round28_charp_split.py $WX wc1:$C $OD --so $SO --timeout 3000 --points"
done
