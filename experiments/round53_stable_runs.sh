#!/bin/bash
# Round 53 `stable` (research/round-53-stable.md): every command behind sections 1-3, as run.
#
#   bash experiments/round53_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S52 = Round 52's stable scratch (spine files small.txt, spines.txt,
#   r107s.txt, ak3.txt, b3.txt, v20a11.txt, v20b13f.txt, ..., down/e562_13.txt = E562v13, the end of
#   certificates/round51_stable_e562_desc.path).
#   STEP: build | ckval | slack3 | dump2 | qfix2 | walks | walkq | c4w12 | r107gap | bing6 | d11 | d7 | dsearch | lean
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S52=/tmp/claude-0/s/481689775154/scratchpad/stable52
mkdir -p "$S" "$S/down" "$S/q" "$S/walk" "$S/b3" "$S/val"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  for b in "down51 round51_stable_down.cpp" "cdeg51 round51_stable_cdeg.cpp" "mm35 round35_stable_mm.cpp" \
           "walk49 round49_stable_walk.cpp" "graph52 round52_stable_graph.cpp" "down52 round52_stable_down.cpp" \
           "qfix52 round52_stable_qfix.cpp" "transport52 round52_stable_transport.cpp" \
           "down53 round53_stable_down.cpp" "walk53 round53_stable_walk.cpp" "dsearch53 round53_stable_dsearch.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/$1" "$E/$2"
  done
  cp "$S52"/{small.txt,spines.txt,r107s.txt,e562.txt,ak3.txt,b3.txt,ak2.txt,v20a11.txt,v20b13f.txt} "$S/"
  cp "$S52"/down/e562_13.txt "$S/down/"
fi

if [ "$STEP" = ckval ]; then
  # Section 1.1: checkpoint / resume validation: R107small cap 12 in one run and in segments of 0.3 s (must agree)
  cd val
  ../down53 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --order Vtw --transient 1 --fpbits 20 > one.out
  rm -f ck.bin
  i=0
  ../down53 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --order Vtw --transient 1 --fpbits 20 --timelimit 0.3 --ckpt ck.bin > seg0.out 2>&1
  while grep -q "status=timelimit" seg$i.out; do
    j=$((i + 1))
    ../down53 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --order Vtw --transient 1 --fpbits 20 --timelimit 0.3 --ckpt ck.bin --resume ck.bin > seg$j.out 2>&1
    i=$j
  done
  echo "segments: $i"
  diff <(grep -v "secs=" one.out) <(grep -v "secs=\|resumed" seg$i.out) && echo "identical apart from timing"
fi

if [ "$STEP" = slack3 ]; then
  # Sections 1.2-1.3: slack 3 of R137small (cap 12) and U18asmall (cap 13), least (V, tw) first, top level transient;
  # a class with V < V0 or tw = 0 would stop the search.  U18asmall: one segment of 2400 s with a checkpoint
  # (continue with the same command plus --resume U18a_c13.ck).
  cd down
  lim "timeout 2000 ../down52 search ../small.txt R137small 12 T,Tinv,N,Ninv,L,Linv --target 8 --tw0 1 --order Vtw --transient 1 --fpbits 25 --timelimit 1900 --maxstates 14000000 --path R137small_c12.path" > R137small_c12.out 2> R137small_c12.err
  lim "timeout 2600 ../down53 search ../small.txt U18asmall 13 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 2400 --maxstates 20000000 --ckpt U18a_c13.ck --path U18asmall_c13.path" > U18asmall_c13.out 2> U18asmall_c13.err
fi

if [ "$STEP" = dump2 ]; then
  # Section 2.1: the slack-2 components (all six moves, tw unrestricted), dumped as class lists "tw V code"
  cd q
  for spec in "../ak3.txt AK3 9 6" "../spines.txt C4 10 7" "../small.txt R137small 11 8" "../small.txt U18asmall 12 9" \
              "../small.txt V22small 15 12"; do
    set -- $spec
    lim "../down51 search $1 $2 $3 T,Tinv,N,Ninv,L,Linv --target $4 --tw0 1 --order V --quiet 1 --dumptw 99 --dumpfile ${2}_c$3.lt" > ${2}_c$3.dump.out
  done
fi

if [ "$STEP" = qfix2 ]; then
  # Section 2.1: Q_S5 on the slack-2 components (qfix52, randomised restarts; witnesses as BCERT lines).
  # (U18asmall_c12: 1,218 s, all 80,492 decided); V22small_c15 was not run.
  cd q
  for c in AK3_c9 C4_c10 R137small_c11 U18asmall_c12; do
    lim "timeout 2400 ../qfix52 $c.lt --groups S5 --maxnodes 50000000 --restart 100000 --seed 53 --cert $c.S5.cert" > $c.S5.qfix 2> $c.S5.err || true
  done
  for c in AK3_c9 C4_c10 R137small_c11 U18asmall_c12; do
    [ -s $c.S5.cert ] && python3 -B "$E/round48_stable_bcheck.py" $c.S5.cert | tail -1
  done
fi

if [ "$STEP" = walks ]; then
  # Section 2.2: random walks in the classes of the spines (kind-uniform proposals; --mu: Metropolis bias to low tw);
  # distinct classes per spine, split into tw <= 5 (low_) and tw > 5 (high_)
  cd walk
  W() {  # W FILE NAME CAP SEED MU
    nice -n 10 ../walk53 $1 $2 $3 --steps 4000 --walks 10 --every 20 --seed $4 --mu $5 --out ${2}_c$3_s$4.lt 2> ${2}_c$3_s$4.log
  }
  W ../r107s.txt R107small 16 1 0; W ../r107s.txt R107small 16 2 1.0; W ../r107s.txt R107small 16 3 2.0
  W ../ak3.txt AK3 12 1 0; W ../ak3.txt AK3 12 2 1.0
  W ../spines.txt C4 13 1 0; W ../spines.txt C4 13 2 1.0
  W ../small.txt R137small 14 1 0; W ../small.txt R137small 14 2 1.0
  W ../small.txt U18asmall 15 1 0; W ../small.txt U18asmall 15 2 1.0
  W ../small.txt V20csmall 15 1 0; W ../small.txt V20csmall 15 2 1.0
  W ../small.txt V22small 18 1 0; W ../small.txt V22small 18 2 1.0
  W ../down/e562_13.txt E562v13 18 1 0; W ../down/e562_13.txt E562v13 18 2 1.0
  W ../v20a11.txt V20a11 16 1 0; W ../v20b13f.txt V20b13 18 1 0
  for sp in R107small_c16 AK3_c12 C4_c13 R137small_c14 U18asmall_c15 V20csmall_c15 V22small_c18 E562v13_c18 V20a11_c16 V20b13_c18; do
    cat ${sp}_s*.lt | sort -u > u_$sp.lt
    awk '$1<=5' u_$sp.lt > low_$sp.lt
    awk '$1>5' u_$sp.lt > high_$sp.lt
  done
fi

if [ "$STEP" = walkq ]; then
  # Section 2.2: Q_A5 and Q_S5 on every distinct walk class with tw <= 5, per spine; witnesses checked line by line
  cd walk
  for f in low_*.lt; do
    b=${f%.lt}
    lim "timeout 1200 ../qfix52 $f --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 53 --cert $b.cert" > $b.qfix 2> $b.err
    python3 -B "$E/round48_stable_bcheck.py" $b.cert | tail -1
  done
fi

if [ "$STEP" = c4w12 ]; then
  # Section 2.3: C4w12 (line 103 of low_C4_c13.lt): exhaustive qfix, dihedral defects, cdeg, GAP; the walk replayed to
  # it (seed 2, mu 1.0), loop-erased, and checked by Round 33's verifier
  cd walk
  sed -n 103p low_C4_c13.lt > c4_noS5.lt
  ../qfix52 c4_noS5.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 53 --cert c4_noS5.cert > c4_noS5.qfix
  python3 -B "$E/round48_stable_bcheck.py" c4_noS5.cert
  ../walk49 dtest c4_noS5.lt --primes 3,5,7 --deg4 0 > c4_noS5.dt
  ../cdeg51 c4_noS5.lt --dmax 6 > c4_noS5.cdeg
  python3 -B "$E/round51_stable_gq.py" c4_noS5.lt c4_noS5.g
  timeout 300 gap -q -o 2g c4_noS5.g < /dev/null > c4_noS5.gq
  ../walk53 ../spines.txt C4 13 --steps 4000 --walks 10 --every 20 --seed 2 --mu 1.0 --out /dev/null --target c4_noS5.lt --path c4_noS5.path
  nice -n 10 python3 -B "$E/round33_stable_pathverify.py" c4_noS5.path --cand C4 --json c4_noS5.verify.json > c4_noS5.verify.txt
fi

if [ "$STEP" = r107gap ]; then
  # Section 2.2: GAP second check of the 16 R107 walk classes outside Q_A5 (epimorphisms onto A5 and S5 and the
  # orders of the boundary images); 10 of the 16 finished within the 600 s limit
  cd walk
  paste -d'|' <(grep -v "^action" low_R107small_c16.qfix) low_R107small_c16.lt | grep "QA5=0" | cut -d'|' -f2 > r107_noA5.lt
  python3 -B "$E/round51_stable_gq.py" r107_noA5.lt r107_noA5.g
  timeout 600 nice -n 10 gap -q -o 2g r107_noA5.g < /dev/null > r107_noA5.gq 2>&1 || true
fi

if [ "$STEP" = bing6 ]; then
  # Section 3.1: B3's V <= 6 component (exhaustive), its classes with tw <= 2, dihedral defects at p = 3, 5, 7 and at
  # p = 11 ... 41 on the survivors
  cd b3
  lim "timeout 1200 ../down51 search ../b3.txt Bing 6 T,Tinv,N,Ninv,L,Linv --quiet 1 --dumptw 2 --dumpfile bing6_tw2.lt --maxstates 14000000" > bing6.out
  awk '$1==2' bing6_tw2.lt > b6t2.lt
  awk '$1==1' bing6_tw2.lt > b6t1.lt
  for f in b6t2 b6t1; do
    ../walk49 dtest $f.lt --primes 3,5,7 --deg4 0 > $f.dt357 2>&1
    n=$(wc -l < $f.lt)
    head -n $n $f.dt357 | paste -d' ' - $f.lt | awk '$7=="SURV"' | cut -d' ' -f8- > $f.surv.lt
    for P in 11,13,17 19,23,29 31,37,41; do
      ../walk49 dtest $f.surv.lt --primes $P --deg4 0 > "$f.surv.dt$P" 2>&1
    done
  done
  n=$(wc -l < b6t2.surv.lt)
  head -n $n "b6t2.surv.dt11,13,17" | paste -d' ' - b6t2.surv.lt | awk '$7!="SURV"' | cut -d' ' -f8- > p11.lt
  n=$(wc -l < b6t2.lt)
  head -n $n b6t2.dt357 | paste -d' ' - b6t2.lt | awk '$7=="D7"' | cut -d' ' -f8- > b6t2.d7.lt
fi

if [ "$STEP" = d11 ]; then
  # Section 3.2: the two classes with Delta_11 = 2: no certificate of degree <= 6 (cdeg51); GAP low index on the
  # simplified presentation up to index 10 (both) and 11 (row 1, about 14 minutes); dihedral quotients D_p, p = 11 ... 23
  cd b3
  ../cdeg51 p11.lt --dmax 6 > p11.cdeg
  TMPDIR=$S/b3 timeout 3000 nice -n 10 python3 -B "$E/round53_stable_lowidx.py" p11.lt --nmax 10 --cert p11_n10.bcert > p11_n10.deg
  TMPDIR=$S/b3 timeout 3000 nice -n 10 python3 -B "$E/round53_stable_lowidx.py" p11.lt --nmax 11 --rows 0:1 --cert p11_n11.bcert > p11_n11.deg
  for p in 11 13 17 19 23; do
    TMPDIR=$S/b3 timeout 300 nice -n 10 python3 -B "$E/round53_stable_lowidx.py" p11.lt --dihedral $p --cert p11_D$p.bcert > p11_D$p.out
  done
  python3 -B "$E/round48_stable_bcheck.py" p11_D11.bcert
fi

if [ "$STEP" = d7 ]; then
  # Section 3.3: the classes with Delta_7 > 0 = Delta_3 = Delta_5: cdeg51 up to degree 6, then D_7 certificates
  cd b3
  ../cdeg51 b6t2.d7.lt --dmax 6 > b6t2.d7.cdeg
  paste -d' ' <(grep -o "dmin=[^ ]*" b6t2.d7.cdeg) b6t2.d7.lt | awk '$1=="dmin=>6"' | cut -d' ' -f2- > b6t2.d7only.lt
  TMPDIR=$S/b3 timeout 1200 nice -n 10 python3 -B "$E/round53_stable_lowidx.py" b6t2.d7only.lt --dihedral 7 --cert d7only_d7.bcert > d7only_d7.out
  python3 -B "$E/round48_stable_bcheck.py" d7only_d7.bcert
fi

if [ "$STEP" = dsearch ]; then
  # Section 3.4: from the two Delta_11 classes, classes with tw <= 2 and V <= 7 reachable inside tw <= 2 (stopped by
  # hand after 470 s and 2.47 million classes), dihedral defects at p = 3 ... 41; the three with Delta_13 = 2
  cd b3
  lim "timeout 1700 ../dsearch53 p11.lt -lt 7 --maxtw 2 --timelimit 1500 --out p11c7full.out" > p11c7full.log 2> p11c7full.err || true
  grep " # 0 2 " p11c7full.out | awk -F'#' '{print $1}' | awk '{$1=$1; print}' > p13.lt
  ../walk49 dtest p13.lt --primes 11,13,17 --deg4 0
  ../cdeg51 p13.lt --dmax 6
  python3 -B "$E/round53_stable_pres.py" p13.lt p13pres.g && timeout 120 gap -q -o 2g p13pres.g < /dev/null
  # all 58 classes: cdeg51; the 16 without a certificate of degree <= 6: presentations, D_11 quotients, and the
  # low-index check up to index 10 for the 14 new ones (V = 7)
  awk -F'#' '{print $1}' p11c7full.out | awk '{$1=$1; print}' > c7all.lt
  ../cdeg51 c7all.lt --dmax 6 > c7all.cdeg
  paste -d' ' <(grep -o "dmin=[^ ]*" c7all.cdeg) c7all.lt | awk '$1=="dmin=>6"' | cut -d' ' -f2- > c7_d11cand.lt
  python3 -B "$E/round53_stable_pres.py" c7_d11cand.lt c7_d11cand.g && timeout 200 gap -q -o 2g c7_d11cand.g < /dev/null
  TMPDIR=$S/b3 timeout 300 python3 -B "$E/round53_stable_lowidx.py" c7_d11cand.lt --dihedral 11 --cert c7_d11cand_D11.bcert > c7_d11cand_D11.out
  python3 -B "$E/round48_stable_bcheck.py" c7_d11cand_D11.bcert
  tail -n 14 c7_d11cand.lt > c7_new14.lt
  lim "TMPDIR=$S/b3 timeout 1500 python3 -B $E/round53_stable_lowidx.py c7_new14.lt --nmax 10 --cert c7_new14_n10.bcert" > c7_new14_n10.deg
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean" && lake build ACResearch.Round52.StableDegree && nice -n 5 lake env lean ACResearch/Round53/StableDihedral.lean
fi
