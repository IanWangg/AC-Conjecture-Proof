#!/bin/bash
# Round 55 `stable` (research/round-55-stable.md): every command behind sections 1-3, as run.
#
#   bash experiments/round55_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S54 = Round 54's stable scratch (read only): spine files small.txt,
#   ak3.txt, b3.txt, down/e562_13.txt (E562v13), chain/chainslots.txt (P_4 .. P_60), the walk lists walk/low_*.lt,
#   walk/low23_*.lt, walk/u_E562v13.lt and the V22small checkpoint down/V22_c16.ck.
#   STEP: build | walks | local | qfix | presentations | regen | v22 | gap | e562 | segment2 | ak3slack | nxtcheck | lean
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S54=/tmp/claude-0/s/481689775154/scratchpad/stable54
mkdir -p "$S" "$S/an" "$S/walk" "$S/down" "$S/gq"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  for b in "mm35 round35_stable_mm.cpp" "cdeg51 round51_stable_cdeg.cpp" "qfix52 round52_stable_qfix.cpp" \
           "walk53 round53_stable_walk.cpp" "down55 round55_stable_down.cpp" "local55 round55_stable_local.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/$1" "$E/$2"
  done
  cp "$S54"/{small.txt,ak3.txt,b3.txt} "$S/"
  cp "$S54"/down/e562_13.txt "$S/down/"
  cp "$S54"/chain/chainslots.txt "$S/walk/"
  cp "$S54"/ak3.txt "$S/walk/"
fi

if [ "$STEP" = walks ]; then
  # Section 1.2: tw-biased walks from AK3's spine and from P_7 at caps V0 + 12, + 14, + 16 (V0 = 7)
  cd walk
  W() { nice -n 10 ../walk53 $1 $2 $3 --steps $4 --walks 20 --every 10 --seed $5 --mu $6 --out ${2}_c$3_s$5.lt 2> ${2}_c$3_s$5.log; }
  for cap in 19 21 23; do
    st=$((6000 + (cap - 19) * 1000))
    W ak3.txt AK3 $cap $st 551 1.5; W ak3.txt AK3 $cap $st 552 2.5
    W chainslots.txt P7 $cap $st 551 1.5; W chainslots.txt P7 $cap $st 552 2.5
  done
  mkdir -p tab
  python3 -I -B "$E/round55_stable_walktab.py" tab AK3_c*_s55*.lt P7_c*_s55*.lt > tab/walktab.txt
  for sp in AK3 P7; do cat ${sp}_c*_s55*.lt | sort -u > ../an/union_$sp.lt; done
  cd ../an
  # Round 54's tw-2 lists (candidate classes and B^3 calibration)
  for sp in AK3 E562v13 R137small; do awk '$1==2' "$S54"/walk/low_$sp.lt > tw2_$sp.lt; done
  for sp in P7 Bing P13; do awk '$1==2' "$S54"/walk/low23_$sp.lt > tw2_$sp.lt; done
  cat tw2_AK3.lt <(awk '$1==2' union_AK3.lt) | sort -u > all_tw2_AK3.lt      # 30,072
  awk '$1==2' union_P7.lt > all_tw2_P7.lt                                    # 7,915
  awk '$1==3' union_AK3.lt > tw3_AK3.lt; awk '$1==3' union_P7.lt > tw3_P7.lt
fi

if [ "$STEP" = local ]; then
  # Section 1.3: one-move neighbourhoods (all six moves, no cap) and the checks of Lemma 1.1; two-move sample
  cd an
  for f in all_tw2_AK3:allAK3 all_tw2_P7:allP7 tw2_AK3:AK3 tw2_P7:P7 tw2_Bing:Bing tw2_P13:P13 tw2_E562v13:E562v13 \
           tw2_R137small:R137small v22_tw2:V22 tw3_AK3:tw3AK3 tw3_P7:tw3P7; do
    lim "../local55 ${f%%:*}.lt" > loc1_${f##*:}.txt
  done
  python3 -I -B "$E/round55_stable_localtab.py" AK3all=loc1_allAK3.txt V22small_c16=loc1_V22.txt \
    E562v13_R54=loc1_E562v13.txt R137small_R54=loc1_R137small.txt AK3_R54=loc1_AK3.txt P7all=loc1_allP7.txt \
    P7_R54=loc1_P7.txt Bing_R54=loc1_Bing.txt P13_R54=loc1_P13.txt AK3_tw3=loc1_tw3AK3.txt P7_tw3=loc1_tw3P7.txt
  python3 -I - << 'EOF'
import random
random.seed(5502)
a = [l for l in open('all_tw2_AK3.lt') if l.strip()]
p = [l for l in open('all_tw2_P7.lt') if l.strip()]
open('d2_AK3.lt', 'w').writelines(random.sample(a, 800))
open('d2_P7.lt', 'w').writelines(random.sample(p, 400))
EOF
  lim "timeout 300 ../local55 d2_AK3.lt --depth 2" > loc2_AK3.txt
  lim "timeout 150 ../local55 d2_P7.lt --depth 2" > loc2_P7.txt
  python3 -I -B "$E/round55_stable_localtab.py" AK3_depth2=loc2_AK3.txt P7_depth2=loc2_P7.txt
fi

if [ "$STEP" = qfix ]; then
  # Section 1.4: Q_A5, Q_S5 on all tw-2 members of AK3's class; A5 calibration on 1,000 tw-2 members from P_7
  cd an
  lim "timeout 1800 ../qfix52 all_tw2_AK3.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 55 --cert q_allAK3.cert" > q_allAK3.qfix 2> q_allAK3.err
  python3 -B "$E/round48_stable_bcheck.py" q_allAK3.cert | tail -1
  python3 -B "$E/round54_stable_certcover.py" all_tw2_AK3.lt q_allAK3.cert
  python3 -I -c "import random; random.seed(55); l=[x for x in open('all_tw2_P7.lt') if x.strip()]; open('p7_tw2_sample.lt','w').writelines(random.sample(l, 1000))"
  lim "timeout 600 ../qfix52 p7_tw2_sample.lt --groups A5 --maxnodes 50000000 --restart 100000 --seed 55 --cert p7s_A5.cert" > p7s_A5.qfix 2> p7s_A5.err
  python3 -B "$E/round48_stable_bcheck.py" p7s_A5.cert | tail -1
fi

if [ "$STEP" = presentations ]; then
  # Section 1.5: GAP simplification of Gamma for AK3's spine and 12 small tw-2 members (ak3_pres.g: one block per
  # class, F / [tree edges, untwisted cell words, squared twisted cell words], IsomorphismSimplifiedFpGroup)
  cd an
  ../local55 --slots ../ak3.txt AK3 > ak3spine.lt          # the spine's class line
  awk '$2<=8' tw2_AK3.lt | head -12 > ak3_small.lt         # all seven of V 7 (the spine among them), five of V 8
  cat ak3spine.lt ak3_small.lt > ak3_pres.lt
  python3 -B "$E/round53_stable_pres.py" ak3_pres.lt ak3_pres.g
  lim "timeout 300 gap -q -o 2g ak3_pres.g < /dev/null" > ak3_pres.out
  # the two-generator rows with the squares removed: Size(<x, y | R1, R2>) (expected 1)
  mkdir -p ../sq
  cat > ../sq/sqcheck.g << 'EOF2'
F := FreeGroup("x","y");; x := F.1;; y := F.2;;
Print("ROW 1 ", Size(F/[y*x^-1*y^-1*x^2*y^-1*x^-2*y, y^-1*x^2*y^-1*x^-1*y^2*x^-1*y^-1]), "\n");
Print("ROW 5 ", Size(F/[y^-2*x*y*x*y^-1*x^-1*y*x^-1, y^-1*x*y*x*(y^-1*x^-1)^2*y*x^-1]), "\n");
Print("ROW 7 ", Size(F/[y*x*y^-1*x^-1*y*x^-1*(y^-1*x)^2, y*x*y^-1*x^2*y^-1*x^-1*y*x^-1*y^-1*x]), "\n");
Print("ROW 8 ", Size(F/[y*x^-1*y^-1*x*y^-1*(x^-1*y)^2*x, y*x^-1*y^-1*x*y^-1*x^-1*y*x*y*x^-1*y]), "\n");
Print("ROW 12 ", Size(F/[y^-1*x^2*y^-1*x^-1*y^2*x^-2, y^-1*x^2*y^-2*x^-1*y^2*x^-1]), "\n");
QUIT;
EOF2
  lim "timeout 100 gap -q -o 2g ../sq/sqcheck.g < /dev/null" > ../sq/sqcheck.out
fi

if [ "$STEP" = regen ]; then
  # Section 3.1: regenerate V22small's top level at cap 16 from Round 54's checkpoint, list the tw <= 2 classes
  cd down
  time lim "../down55 regen ../small.txt V22small 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --resume $S54/down/V22_c16.ck --dumptw 2 --dump V22_c16_tw2_regen.lt" > regen.out 2> regen.err
  cp V22_c16_tw2_regen.lt ../an/v22_tw2.lt
fi

if [ "$STEP" = v22 ]; then
  # Section 3.2: Q_A5, Q_S5 and degree-2 certificates on V22small's 195 tw-2 members
  cd an
  lim "timeout 900 ../qfix52 v22_tw2.lt --groups A5 --maxnodes 50000000 --restart 100000 --seed 55 --cert v22_tw2_A5.cert" > v22_tw2_A5.qfix 2> v22_tw2_A5.err
  python3 -B "$E/round48_stable_bcheck.py" v22_tw2_A5.cert | tail -1
  # first run with A5,S5 at maxnodes 5e7: stopped by hand after 7 classes (too slow for S5); kept as v22_tw2_partial
  lim "timeout 900 ../qfix52 v22_tw2.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 55 --cert v22_tw2_partial.cert" > v22_tw2_partial.qfix || true
  lim "timeout 900 ../qfix52 v22_tw2.lt --groups S5 --maxnodes 20000000 --restart 100000 --seed 55 --cert v22_tw2_S5.cert" > v22_tw2_S5.qfix 2> v22_tw2_S5.err
  lim "timeout 60 ../cdeg51 v22_tw2.lt --dmax 2" > v22_cdeg2.txt
fi

if [ "$STEP" = gap ]; then
  # Sections 1.4, 3.2: GAP second checks (all epimorphisms, GQuotients): S5 on V22 classes 1-3, A5 on the first five
  # P_7 sample classes outside Q_A5
  cd gq
  head -3 ../an/v22_tw2.lt > v22x.lt
  python3 -I -c "
lt=[l for l in open('../an/p7_tw2_sample.lt') if l.strip()]; q=[l for l in open('../an/p7s_A5.qfix') if l.strip()]
open('p7x.lt','w').writelines([lt[i] for i in range(len(lt)) if 'QA5=0' in q[i]][:5])"
  mkdir -p x
  python3 -B "$E/round54_stable_gq.py" v22x.lt x/v22s5 --groups S5 --perclass
  python3 -B "$E/round54_stable_gq.py" p7x.lt x/p7a5 --groups A5 --perclass
  for i in 1 2 3; do lim "timeout 120 gap -q -o 2g x/v22s5_$i.g < /dev/null" > x/v22s5_$i.out || true; done
  for i in 1 2 3 4 5; do lim "timeout 120 gap -q -o 2g x/p7a5_$i.g < /dev/null" > x/p7a5_$i.out || true; done
fi

if [ "$STEP" = e562 ]; then
  # Section 3.3: PSL(2,7) on E562's class. e562_spines.lt = E562small and E562v13 (the spines); e562_pick.lt = 37
  # classes of Round 54's E562v13 walk list (S54/walk/u_E562v13.lt) across tw 2-11 (results/round55_stable_e562_test.lt);
  # lines 1-8 were run (the batch was stopped after line 8 for time).
  cd gq
  cat e562_spines.lt e562_pick.lt > e562_test.lt
  mkdir -p pc e2 ep
  python3 -B "$E/round54_stable_gq.py" e562_test.lt pc/l27 --groups L27 --perclass
  for i in $(seq 1 8); do lim "timeout 60 gap -q -o 2g pc/l27_$i.g < /dev/null" > pc/l27_$i.out || true; done
  # the E562v13 spine (line 2): one explicit epimorphism with proper H_Sigma image, its images on the original
  # generators, and the count in a second representation (GL(3,2) on 7 points)
  { sed -n 1,28p pc/l27_2.g; cat << 'EOF'
T := PSL(2,7);;
epis := GQuotients(S, T);;
Print("NEPIS ", Length(epis), "\n");
pick := First(epis, e -> Size(Subgroup(T, List(hsS, x -> Image(e, x)))) < Size(T));;
imgs := List(GeneratorsOfGroup(G), x -> Image(pick, Image(iso, x)));;
Print("IMGS ", List(imgs, p -> ListPerm(p, 8)), "\n");
Print("HSORD ", Size(Subgroup(T, List(hsS, x -> Image(pick, x)))), "\n");
Print("GENORD ", Size(Group(imgs)), "\n");
T2 := Image(IsomorphismPermGroup(GL(3,2)));;
e2 := GQuotients(S, T2);;
Print("GL32 NEPIS ", Length(e2), " NPROPER ", Number(e2, e -> Size(Subgroup(T2, List(hsS, x -> Image(e, x)))) < Size(T2)), "\n");
QUIT;
EOF
  } > ep/spine_epi.g
  lim "timeout 300 gap -q -o 2g ep/spine_epi.g < /dev/null" > ep/spine_epi.out
  python3 -I -B "$E/round55_stable_epicheck.py" pc/l27_2.g ep/spine_epi.out
  # all 91 known tw-2 members of E562v13's class (Round 54's walks)
  python3 -B "$E/round54_stable_gq.py" ../an/tw2_E562v13.lt e2/l27 --groups L27 --perclass
  for i in $(seq 1 91); do lim "timeout 40 gap -q -o 2g e2/l27_$i.g < /dev/null" > e2/l27_$i.out || true; done
  grep -h "^GQT" e2/*.out | sed 's/GQT [0-9]* //' | sort | uniq -c
  # second representation for the 91: GL(3,2) as a permutation group on 7 points
  mkdir -p e3
  for i in $(seq 1 91); do
    sed -e 's/^TG := \[PSL(2,7)\];;/TG := [Image(IsomorphismPermGroup(GL(3,2)))];;/' -e 's/^TN := \["L27"\];;/TN := ["GL32"];;/' e2/l27_$i.g > e3/gl32_$i.g
    lim "timeout 40 gap -q -o 2g e3/gl32_$i.g < /dev/null" > e3/gl32_$i.out || true
  done
  # (as run: classes 61 and 90 hit the 40-s limit; rerun with 120 s)
  for i in 61 90; do lim "timeout 120 gap -q -o 2g e3/gl32_$i.g < /dev/null" > e3/gl32_${i}_b.out || true; done
  grep -h "^GQT" e3/*.out | sed 's/GQT [0-9]* //' | sort | uniq -c
fi

if [ "$STEP" = segment2 ]; then
  # Section 3.3: V22small at cap 16, second segment from Round 54's checkpoint (new checkpoint name), tw-2 dump
  # (as run: time limit 2363 s, chosen to end before the budget; the machine had restarted at 00:42 UTC)
  cd down
  lim "../down55 search ../small.txt V22small 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 2363 --maxstates 8000000 --resume $S54/down/V22_c16.ck --ckpt $S/down/V22_c16_seg2.ck --path $S/down/V22small_c16_seg2.path --dumptw 2 --dump $S/down/V22_c16_tw2_seg2.lt" > seg2.out 2> seg2.err
  sort -u V22_c16_tw2_seg2.lt > ../an/v22_seg2_tw2.lt
  cd ../an
  lim "timeout 300 ../qfix52 v22_seg2_tw2.lt --groups A5 --maxnodes 50000000 --restart 100000 --seed 56 --cert v22_seg2_A5.cert" > v22_seg2_A5.qfix 2> v22_seg2_A5.err
  python3 -B "$E/round48_stable_bcheck.py" v22_seg2_A5.cert | tail -1
  # (as run: the segment ended with status=exhausted after 848 s; it then wrote no checkpoint)
  # the 9 classes first met in segment 2 are new: none is among the 195 of section 3.1, the union has 204 = (16, 2)
  sort -u v22_tw2.lt > v22_204.tmp; sort -u v22_seg2_tw2.lt | comm -12 v22_204.tmp - | wc -l
  sort -u v22_tw2.lt v22_seg2_tw2.lt | wc -l; rm -f v22_204.tmp
  # one-move neighbourhoods of the 9 (drop vertices; checks of Lemma 1.1)
  lim "timeout 120 ../local55 v22_seg2_tw2.lt" > loc1_V22seg2.txt 2> loc1_V22seg2.err
  python3 -I -B "$E/round55_stable_localtab.py" V22seg2=loc1_V22seg2.txt
fi

if [ "$STEP" = ak3slack ]; then
  # Section 3.4: the whole tw-2 strata of AK3's slack-2 and slack-3 components (Round 50/52's exhaustive searches,
  # cap 9 and cap 10, rerun with the tw-2 dump; the start class, AK3's spine, is not dumped and is added), then Q_A5 on
  # every member of the strata, Round 48's line check and the coverage check (one A5 line per class)
  cd down
  lim "timeout 600 ../down55 search ../ak3.txt AK3 9 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order Vtw --transient 1 --fpbits 22 --dumptw 2 --dump AK3_c9_tw2.lt" > AK3_c9.out 2> AK3_c9.err
  cat ../an/ak3spine.lt AK3_c9_tw2.lt | sort -u > ../an/ak3_c9_tw2_all.lt          # 3,854 = (7,2)+(8,2)+(9,2)
  lim "timeout 1600 ../down55 search ../ak3.txt AK3 10 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order Vtw --transient 1 --fpbits 25 --timelimit 1500 --maxstates 14000000 --dumptw 2 --dump AK3_c10_tw2.lt" > AK3_c10.out 2> AK3_c10.err
  cat ../an/ak3spine.lt AK3_c10_tw2.lt | sort -u > ../an/ak3_c10_tw2_all.lt
  cd ../an
  for c in c9 c10; do
    lim "timeout 600 ../qfix52 ak3_${c}_tw2_all.lt --groups A5 --maxnodes 50000000 --restart 100000 --seed 57 --cert ak3_${c}_A5.cert" > ak3_${c}_A5.qfix 2> ak3_${c}_A5.err
    python3 -B "$E/round48_stable_bcheck.py" ak3_${c}_A5.cert | tail -1
    python3 -I -B "$E/round55_stable_a5cover.py" ak3_${c}_tw2_all.lt ak3_${c}_A5.cert
  done
  # one-move neighbourhoods (drop vertices) of the cap-10 stratum
  lim "timeout 360 ../local55 ak3_c10_tw2_all.lt" > loc1_ak3c10.txt 2> loc1_ak3c10.err
  python3 -I -B "$E/round55_stable_localtab.py" AK3slack3=loc1_ak3c10.txt
  # overlaps (codes of classes stored below the cap carry a zeroed 12-byte header: compare with fields 4-15 set to 0)
  norm() { awk '{for(i=4;i<=15;i++) $i=0; print}' "$1" | sort -u; }
  norm all_tw2_AK3.lt > nA.tmp; norm ak3_c9_tw2_all.lt > n9.tmp; norm ak3_c10_tw2_all.lt > n10.tmp
  comm -12 n9.tmp n10.tmp | wc -l; comm -12 n9.tmp nA.tmp | wc -l; comm -12 n10.tmp nA.tmp | wc -l; sort -u n10.tmp nA.tmp | wc -l
  rm -f nA.tmp n9.tmp n10.tmp
fi

if [ "$STEP" = nxtcheck ]; then
  # Section 2.2: the Lean successor map nxt against the slot files of P_4 .. P_60
  python3 -I -B "$E/round55_stable_nxtcheck.py" walk/chainslots.txt 60
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean"
  for f in StableDrop StableChainFaces; do nice -n 5 lake env lean ACResearch/Round55/$f.lean; done
fi
