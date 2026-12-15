#!/bin/bash
# Round 44 `stable` (research/round-44-stable.md): the job chain.
#   bash round44_stable_runs.sh S PART      S = scratch directory (absolute),
#   PART in {build, inputs, band, closurecheck, best, orb, orbscan, orbband, gdescent, angles, q3, q3an}
# Heavy parts follow the compute rules: nice -n 10, ulimit -v 3000000, one at a time, each under 90 minutes.
# Python with SnapPy and Regina (part orb): pip install --target $S/pylib snappy regina (SnapPy 3.3.2, Regina 7.4 here).
set -e
S=$1
PART=$2
R=/home/user/ac-conjecture-proof
E=$R/experiments
H="nice -n 10"
mkdir -p "$S"
cd "$S"
case "$PART" in
build)
  # the libraries and binaries of Round 43 (meet43, enumtw41, exact37, resid39, reach41, a5_40t), then band44
  bash $E/round43_stable_runs.sh $S build
  sed 's/^int main(int argc, char\*\* argv) {/int round43_main(int argc, char** argv) {/' $E/round43_stable_meet.cpp > round43_meet_lib.cpp
  g++ -O2 -march=native -std=c++17 -I . -I $E -o band44 $E/round44_stable_band.cpp
  # validation: X* (Round 41) at caps 6 and 7 (17 classes; escape at length 6 to a free (7, 3) class), path replay
  XS=$(zcat $R/results/round41_stable_q1_outside.lt.gz | grep "^5 5 5 4 1 4 1 4 1 5 0 8 1 8 1 1 0 1 2 3" | head -1)
  mkdir -p val; echo "$XS" > val/xstar.lt
  ./band44 band val/xstar.lt 6 T,Tinv,N,Ninv --residtw 5 --out val/xs6.txt
  ./band44 band val/xstar.lt 7 T,Tinv,N,Ninv --residtw 5 --pathdir val --tag xs7 --maxhits 3 --out val/xs7.txt
  python3 -B $E/round43_stable_pathcheck.py val/escape_xs7_1.txt --start "$(awk '{s=$3; for(i=4;i<=NF;i++) s=s","$i; print s}' val/xstar.lt)"
  python3 -B $E/round43_stable_pathcheck.py val/escape_xs7_1.txt --negctl
  ;;
inputs)
  # Round 43's inputs (C4's and R107's type sets, from Round 42's samples) and B^3's type sets (Round 41's counts)
  tar xzf $R/results/round43_stable_inputs.tar.gz -C $S
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk '$1=="count=1456" {s=$2; for(i=3;i<=NF;i++) s=s" "$i; print s}' > in/b3_1456.lt
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk '$1=="count=1696" {s=$2; for(i=3;i<=NF;i++) s=s" "$i; print s}' > in/b3_1696.lt
  ./meet43 lift in/b3_1696.lt 13 1 > in/b3_1696_lift13.lt
  cat in/b3_1696.lt in/b3_1696_lift13.lt > in/b3_1696_both.lt
  # R107's corridor classes of type 736 (Round 42/43: 26 classes at V = 12-13)
  cp q2/r107_t736.lt in/r107_736.lt
  ;;
band)
  # Q1: twist bands.  B3: C4's (1,456, Phi_6) classes, tw <= 3 at cap 12 (Round 43's M1t, now with a dump of the
  # closure); B4: the tw <= 4 band with the tw <= 3 closure as reference (new tw <= 3 regions, entries, bridges);
  # R3: R107's (1,696, Phi_10) classes, tw <= 3 at cap 14 (Round 43's M3t, run to the end if possible);
  # R3c: the 26 corridor classes of type 736, tw <= 3 at cap 14.
  mkdir -p band band/paths
  $H bash -c "ulimit -v 3000000; ./band44 band in/c4_phi6_1456.lt 12 T,Tinv,N,Ninv --twmax 3 --residtw 3 --targets in/b3_1456.lt --dump band/c4_tw3.lt --budget 20000000 --timelimit 900 --pathdir band/paths --tag B3 --out band/B3.txt" 2> band/B3.err
  $H bash -c "ulimit -v 3000000; ./band44 band in/c4_phi6_1456.lt 12 T,Tinv,N,Ninv --twmax 4 --residtw 3 --ref band/c4_tw3.lt --reftw 3 --targets in/b3_1456.lt --dump band/c4_tw4_tw2.lt --dumptw 2 --dumpnew band/c4_tw4_new.lt --budget 24000000 --timelimit ${B4TL:-2400} --pathdir band/paths --tag B4 --out band/B4.txt" 2> band/B4.err
  $H bash -c "ulimit -v 3000000; ./band44 band in/r107_1696.lt 14 T,Tinv,N,Ninv --twmax 3 --residtw 3 --targets in/b3_1696_both.lt --dump band/r107_tw3_tw2.lt --dumptw 2 --budget 19000000 --timelimit ${R3TL:-1800} --pathdir band/paths --tag R3 --out band/R3.txt" 2> band/R3.err
  $H bash -c "ulimit -v 3000000; ./band44 band in/r107_736.lt 14 T,Tinv,N,Ninv --twmax 3 --residtw 3 --targets in/b3_1696_both.lt --budget 19000000 --timelimit ${R3CTL:-600} --pathdir band/paths --tag R3c --out band/R3c.txt" 2> band/R3c.err
  ;;
closurecheck)
  # Q1: independent (Python, Round 32's moves and canonical form) spot checks that the dumped closures are closed: all
  # T, N, T^{-1}, N^{-1} neighbours with V <= 12 and tw <= 3 of random classes must be in the dump.  Classes with
  # V = 12 have only T^{-1}, N^{-1} neighbours inside the cap, so the --vmax 11 samples check the forward moves too.
  # Negative controls: cap 13 (the band's V = 13 frontier) and, for V <= 11 samples, tw <= 4 (the tw = 4 frontier)
  # must show missing neighbours.  (With tw <= 4 and V = 12 samples, 20 samples showed no tw = 4 neighbour inside the
  # cap at all, so that variant is not a control.)  B4: its tw <= 3 part is B3's dump plus B4's new classes
  # (band/c4_tw4_new.lt); the tw <= 3 neighbours of its classes must lie in that union.
  mkdir -p cc
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py band/c4_tw3.lt 12 3 --sample 100" > band/closurecheck.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py band/c4_tw3.lt 12 4 --sample 20 --seed 7" >> band/closurecheck.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py band/c4_tw3.lt 13 3 --sample 20 --seed 7" >> band/closurecheck.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py band/c4_tw3.lt 12 3 --sample 30 --vmax 11" >> band/closurecheck.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py band/c4_tw3.lt 12 4 --sample 10 --vmax 11" >> band/closurecheck.txt
  cat band/c4_tw3.lt band/c4_tw4_new.lt > cc/b4_tw3.lt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py cc/b4_tw3.lt 12 3 --sample 100 --vmax 11" >> band/closurecheck.txt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_closurecheck.py cc/b4_tw3.lt 12 4 --sample 10 --vmax 11" >> band/closurecheck.txt
  ;;
best)
  # Q1: best-first searches by residual descent (key resid = (greedy residual, tw, V), residual computed for tw <= 5,
  # escape test on every class with tw <= 5).  (Key novel = (tw, new fingerprint first, V) expands the closed tw <= 3
  # band first and then repeats part band's tw <= 4 run, so it is not run here; tw = 3 fingerprints cost about 1 s.)
  mkdir -p best best/paths
  $H bash -c "ulimit -v 3000000; ./band44 best in/c4_phi6_1456.lt 12 T,Tinv,N,Ninv --key resid --twmax 15 --residtw 5 --targets in/b3_1456.lt --budget 20000000 --timelimit $(( ${BTL:-240} < 240 ? ${BTL:-240} : 240 )) --pathdir best/paths --tag Cres --out best/Cres.txt" 2> best/Cres.err
  $H bash -c "ulimit -v 3000000; ./band44 best in/r107_1696.lt 14 T,Tinv,N,Ninv --key resid --twmax 15 --residtw 5 --targets in/b3_1696_both.lt --budget 17000000 --timelimit $(( ${BTL:-240} < 240 ? ${BTL:-240} : 240 )) --pathdir best/paths --tag Rres --out best/Rres.txt" 2> best/Rres.err
  ;;
orb)
  # Q2: the double cover M~(P) as an ideal triangulation (Regina) and its geometry (SnapPy) for samples of every
  # tw = 2 type of B^3 (Round 41's nine counts), C4 (Round 42's modules) and R107 (Round 42's counts)
  mkdir -p orb/types
  for c in 256 496 616 856 1096 1216 1456 1696 2296; do
    zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk -v c="count=$c" '$1==c {s=$2; for(i=3;i<=NF;i++) s=s" "$i; print s}' | awk 'NR%37==1' | head -6 > orb/types/b3_$c.lt
  done
  for f in q2/c4_*.lt q2/r107_t*.lt; do b=$(basename $f .lt); awk 'NR%11==1' $f | head -6 > orb/types/$b.lt; done
  for f in orb/types/*.lt; do ./band44 glue $f > ${f%.lt}.glue; done
  for f in orb/types/*.glue; do echo "== $f"; python3 -I $E/round44_stable_orbcover.py $f --pylib $S/pylib --sig 2>&1 | grep -v 'warn\|tkinter'; done > orb/types_summary.txt
  ;;
orbscan)
  # Q2: M~ for (a sample of) the complete tw = 2 dumps of Round 42 (C4's cap-11 component: every 4th of 8,268; R107small's
  # cap-13 component: every 80th of 65,957) and of B^3's cap-6 component (every 20th of Round 41's 11,590 counted classes)
  mkdir -p orb/scan
  zcat $R/results/round42_stable_c4c11_tw2.lt.gz | awk 'NR%4==1 {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' > orb/scan/c4c11.lt
  zcat $R/results/round42_stable_r107c13_tw2.lt.gz | awk 'NR%80==1 {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' > orb/scan/r107c13.lt
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk 'NR%20==1 {s=$2; for(i=3;i<=NF;i++) s=s" "$i; print s}' > orb/scan/b3c6.lt
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk 'NR%20==1 {print $1}' > orb/scan/b3c6.counts
  for f in c4c11 r107c13 b3c6; do
    ./band44 glue orb/scan/$f.lt > orb/scan/$f.glue
    $H bash -c "ulimit -v 3000000; python3 -I $E/round44_stable_orbcover.py orb/scan/$f.glue --pylib $S/pylib --brief" 2>/dev/null | grep -v "warn\|tkinter" > orb/scan/$f.vol
  done
  ;;
orbband)
  # Q2/Q1: M~ of the tw = 2 classes of the bands (the dumps of part band): the volume of every class, or of every k-th
  # class when a dump has more than 40,000 (SnapPy: about 3 ms per class), then the T-invariant fingerprint (A_5 count,
  # kappa; about 80 ms per class) of up to 3 classes per volume value (degenerate solutions keyed by "deg").
  mkdir -p orb/band
  for f in c4_tw4_tw2 r107_tw3_tw2; do
    [ -s band/$f.lt ] || continue
    n=$(wc -l < band/$f.lt); k=$(( (n + 39999) / 40000 ))
    awk -v k=$k 'k == 1 || NR % k == 1' band/$f.lt > orb/band/$f.lt
    ./band44 glue orb/band/$f.lt > orb/band/$f.glue
    $H bash -c "ulimit -v 3000000; python3 -I $E/round44_stable_orbcover.py orb/band/$f.glue --pylib $S/pylib --brief" 2>/dev/null | grep -v "warn\|tkinter" > orb/band/$f.vol
    awk 'NR == FNR {lt[FNR] = $0; next} {i = $1; sub(/^class/, "", i); sub(/_tw.*/, "", i); key = ""; for (j = 1; j <= NF; j++) { if ($j ~ /^sol=/) sol = $j; if ($j ~ /^vol=/) v = substr($j, 5) }
         key = (sol ~ /degenerate/) ? "deg" : sprintf("%.4f", v); if (c[key]++ < 3) { print lt[i] > "/dev/stdout"; print key, $0 > "/dev/stderr" } }' orb/band/$f.lt orb/band/$f.vol > orb/band/$f.sample.lt 2> orb/band/$f.sample.keys
    $H bash -c "ulimit -v 3000000; ./band44 fp orb/band/$f.sample.lt" > orb/band/$f.sample.fp
  done
  ;;
gdescent)
  # Q3: the freeness-preserving descent (T, T^{-1}, flip-free N^{-1}; with --flips 1 also N^{-1} whose flipped cells
  # are untwisted in the child) on Round 40's all-twisted classes
  mkdir -p q3
  zcat $R/results/round40_stable_census_alltwisted.lt.gz > q3/alltw_v5.lt
  awk '$2<=4' q3/alltw_v5.lt > q3/alltw_v4.lt
  for c in 1 2 3; do [ -s q3/gd_v4_c$c.txt ] || $H bash -c "ulimit -v 3000000; ./band44 gdescent q3/alltw_v4.lt $c --budget 100000" > q3/gd_v4_c$c.txt 2> q3/gd_v4_c$c.err; done
  $H bash -c "ulimit -v 3000000; ./band44 gdescent q3/alltw_v5.lt 1 --budget 100000" > q3/gd_v5_c1.txt 2> q3/gd_v5_c1.err
  $H bash -c "ulimit -v 3000000; ./band44 gdescent q3/alltw_v4.lt 2 --flips 1 --budget 30000" > q3/gd_v4_c2f.txt 2> q3/gd_v4_c2f.err
  ;;
angles)
  # Q3 (section 3.3): pi-angle structures on T(P) (round44_stable_angles.py, exact LP; every structure found is
  # re-checked exactly, every NONE verdict by an exactly checked Farkas certificate).  All-twisted contractible
  # classes: V <= 5 (Round 40's census) and V = 6 (Rounds 41, 43 and this round's census parts); calibration: the
  # certified free classes of Rounds 41/43 (FREECERT, tw = k >= 2), B^3's cap-6 tw = 2 sample (part orbscan) and 100
  # classes of C4's closed tw <= 3 band (part band; non-free: tw = 2 and 3 with A_5 counts 1,456 and 17,536 type values).
  mkdir -p ang
  ./band44 glue q3/alltw_v5.lt > ang/alltw_v5.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/alltw_v5.glue" > ang/alltw_v5.ang
  ( zcat $R/results/round41_stable_q3_v6.lt.gz; zcat $R/results/round43_stable_q3_v6_alltwisted.lt.gz; [ -s q3v6/an44/all.lt ] && cat q3v6/an44/all.lt ) | awk '!seen[$0]++' > ang/alltw_v6.lt
  ./band44 glue ang/alltw_v6.lt > ang/alltw_v6.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/alltw_v6.glue" > ang/alltw_v6.ang
  ( zcat $R/certificates/round41_stable_q3_v6_free.txt.gz $R/certificates/round43_stable_q3_v6_free.txt.gz; zcat $R/certificates/round41_stable_q1_free.txt.gz | grep FREECERT | awk '$2 != "k=1"' | head -300 ) | grep FREECERT | awk '{k=$2; sub("k=","",k); if (k>=2) {c=$0; sub(/.*code=/,"",c); split(c,a," "); print k, a[1], c}}' | awk '!seen[$0]++' > ang/free.lt
  ./band44 glue ang/free.lt > ang/free.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/free.glue --cells" > ang/free.ang
  ./band44 glue orb/scan/b3c6.lt > ang/b3c6.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/b3c6.glue" > ang/b3c6.ang
  awk 'NR % 1000 == 1' band/c4_tw3.lt | head -100 > ang/c4band.lt
  ./band44 glue ang/c4band.lt > ang/c4band.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/c4band.glue" > ang/c4band.ang
  # more certified free classes: this round's census FREECERTs (k >= 2) and the rest of Round 41's Q1 FREECERTs (k >= 2)
  ( zcat $R/certificates/round44_stable_q3_v6_free.txt.gz; zcat $R/certificates/round41_stable_q1_free.txt.gz | grep FREECERT | awk '$2 != "k=1"' | tail -n +301 ) | grep FREECERT | awk '{k=$2; sub("k=","",k); if (k>=2) {c=$0; sub(/.*code=/,"",c); split(c,a," "); print k, a[1], c}}' | awk 'NR==FNR {seen[$0]=1; next} !seen[$0]++' ang/free.lt - > ang/free_more.lt
  ./band44 glue ang/free_more.lt > ang/free_more.glue
  $H bash -c "ulimit -v 3000000; python3 -B $E/round44_stable_angles.py ang/free_more.glue --cells" > ang/free_more.ang
  # calibration on B^3's sample classes with the free A_5 count 256 (orb/scan/b3c6.counts is aligned with b3c6.ang):
  # those without a structure -> Round 38's freeness prover; those with one -> the prover (all UNPROVED) and exact37
  # non-freeness certificates, checked by round37_stable_certcheck.py
  mkdir -p tmp
  paste -d' ' orb/scan/b3c6.counts <(grep -v "^#" ang/b3c6.ang | awk '{print $1, $5}') | awk '$1=="count=256" && $3=="NONE" {sub("class","",$2); sub("_tw.*","",$2); print $2}' > tmp/b3free_none.idx
  awk 'NR==FNR {w[$1]=1; next} (FNR in w)' tmp/b3free_none.idx orb/scan/b3c6.lt > tmp/b3free_none.lt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round38_stable_freeproof.py tmp/b3free_none.lt --cert tmp/b3free_none.cert --budget 10 --quiet"
  paste -d' ' orb/scan/b3c6.counts <(grep -v "^#" ang/b3c6.ang | awk '{print $1, $5}') | awk '$1=="count=256" && $3!="NONE" {sub("class","",$2); sub("_tw.*","",$2); print $2}' > tmp/b3_256s.idx
  awk 'NR==FNR {w[$1]=1; next} (FNR in w)' tmp/b3_256s.idx orb/scan/b3c6.lt > tmp/b3_256s.lt
  $H bash -c "ulimit -v 3000000; python3 -B $E/round38_stable_freeproof.py tmp/b3_256s.lt --cert tmp/b3_256s.cert --budget 20 --quiet"
  $H ./exact37 test tmp/b3_256s.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert tmp/b3_256s.nfcert > /dev/null
  python3 -B $E/round37_stable_certcheck.py tmp/b3_256s.nfcert
  ;;
q3)
  # Q3: the V = 6 all-twisted census, Round 41's partition (500 parts at position 10), resumable (Round 43's driver)
  bash $E/round43_stable_census.sh $S ${FIRST:-20} 499 ${DEADLINE:-$(( $(date +%s) + 1800 ))}
  ;;
q3an)
  # analysis of every completed part (Round 41's parts 0-9, Round 43's 10-19, this round's), as Round 43's q3an
  bash $E/round44_stable_q3an.sh $S
  ;;
*)
  echo "unknown part"; exit 1;;
esac
