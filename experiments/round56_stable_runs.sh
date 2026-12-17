#!/bin/bash
# Round 56 `stable` (research/round-56-stable.md): every command behind sections 1-5, as run.
#
#   bash experiments/round56_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S55 = Round 55's stable scratch (read only): spine files ak3.txt,
#   down/e562_13.txt (E562v13).
#   STEP: build | e562 | e562seg2 | gamma | ltilde | e562test | e562full | e562s2test | gapcheck | epicheck | paths |
#         ak3s3 | twostep | checks | results | lean
#   (Sigma's type and chi, Lemma 1.1's check, are the sigma=/chi= fields written by round56_stable_gamma.py in every step)
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S55=/tmp/claude-0/s/481689775154/scratchpad/stable55
mkdir -p "$S/bin" "$S/an" "$S/down" "$S/gq/pc" "$S/gq/ep" "$S/src" "$S/paths"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  for b in "mm35 round35_stable_mm.cpp" "qfix52 round52_stable_qfix.cpp" "down55 round55_stable_down.cpp" \
           "local55 round55_stable_local.cpp" "nbr56 round56_stable_nbr.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/bin/$1" "$E/$2"
  done
  g++ -O2 -march=native -std=c++17 -o "$S/bin/epi56" "$E/round56_stable_epi.cpp"
  # pathx56 includes down55 with its main renamed (made here, not committed)
  sed 's/^int main(int argc, char\*\* argv) {/int down55_main(int argc, char** argv) {/' "$E/round55_stable_down.cpp" \
    > "$S/src/round55_stable_down_nomain.cpp"
  g++ -O2 -march=native -std=c++17 -I "$E" -I "$S/src" -o "$S/bin/pathx56" "$E/round56_stable_pathx.cpp"
  cp "$S55"/ak3.txt "$S/"
  cp "$S55"/down/e562_13.txt "$S/down/"
fi

if [ "$STEP" = e562 ]; then
  # Section 3: E562v13 at slack 3 (cap 16), order (V, tw), transient top level, tw-2 dump, one segment (75 min),
  # checkpoint at the time limit (used by step paths)
  cd down
  lim "$S/bin/down55 search $S/down/e562_13.txt E562v13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 4500 --maxstates 14000000 --ckpt $S/down/E562v13_c16.ck --path $S/down/E562v13_c16.path --dumptw 2 --dump $S/down/E562v13_c16_tw2.lt" > e562seg1.out 2> e562seg1.err
fi

if [ "$STEP" = e562seg2 ]; then
  # Section 3: a second segment (25 minutes) resumed from the first segment's checkpoint; no new checkpoint (scratch
  # space); its own tw-2 dump
  cd down
  lim "$S/bin/down55 search $S/down/e562_13.txt E562v13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 1500 --maxstates 14000000 --resume $S/down/E562v13_c16.ck --path $S/down/E562v13_c16_s2.path --dumptw 2 --dump $S/down/E562v13_c16_tw2_s2.lt" > e562seg2.out 2> e562seg2.err
fi

if [ "$STEP" = gamma ]; then
  # Section 1: presentations of Gamma (and Sigma's orientability, chi) for the tw-2 lists of Round 55 and the new
  # E562 list; A5 epimorphism counts; agreement with Round 55's qfix verdicts on the 1,000 P_7 sample
  cd an
  zcat "$R/results/round55_stable_ak3_tw2.lt.gz" > ak3_tw2.lt
  zcat "$R/results/round55_stable_p7_tw2.lt.gz" > p7_tw2.lt
  zcat "$R/results/round55_stable_p7_tw2_sample.lt.gz" > p7s.lt
  # (during the run the copy had 3,978 complete lines and one partial line, on which gamma.py stopped; reproduce with:)
  head -3978 ../down/E562v13_c16_tw2.lt > e562_tw2_part.lt
  for f in ak3_tw2 p7_tw2 p7s e562_tw2_part; do lim "python3 -I -B $E/round56_stable_gamma.py $f.lt --out $f.pres"; done
  ../bin/local55 --slots ../ak3.txt AK3 > ak3spine.lt
  python3 -I -B "$E/round56_stable_gamma.py" ak3spine.lt --mode both --out ak3spine.pres
  ../bin/epi56 ak3spine.pres A5,S5,L27 > ak3spine.epi
  lim "../bin/epi56 ak3_tw2.pres A5 > ak3_tw2.A5"
  lim "../bin/epi56 p7_tw2.pres A5 > p7_tw2.A5"
  lim "../bin/epi56 p7s.pres A5 > p7s.A5"
  # exact epimorphism existence (this program) against Round 55's qfix52 verdicts (QA5) on the same 1,000 classes
  paste -d' ' <(awk '{print ($7=="epis=0")?0:1}' p7s.A5) \
    <(grep -o 'QA5=[-0-9]*' "$R/results/round55_stable_p7_tw2_sample_qfix.txt" | cut -d= -f2) | sort | uniq -c
  for f in ak3_tw2 p7_tw2 e562_tw2_part; do grep '^P' $f.pres | awk '{print $7, $8}' | sort | uniq -c; done
fi

if [ "$STEP" = ltilde ]; then
  # Section 2: every twist-preserving L~ / L~^-1 edge out of P_7's 7,915 tw-2 members; hom-count fingerprints of
  # both ends (A5 for all edges; PSL(2,7) for the 234 edges out of the A5-members and a random 3,000 of the rest;
  # S5 for the 234)
  cd an
  paste -d' ' <(awk '{print $7}' p7_tw2.A5) p7_tw2.lt | awk '$1!="epis=0"' | cut -d' ' -f2- > p7_a5yes.lt
  paste -d' ' <(awk '{print $7}' p7_tw2.A5) p7_tw2.lt | awk '$1=="epis=0"' | cut -d' ' -f2- > p7_a5no.lt
  for f in p7_a5yes p7_a5no; do
    lim "../bin/nbr56 $f.lt --twmax 2 --kinds L,Linv > $f.nbr"
    awk '$3==2' $f.nbr | cut -d' ' -f3- > ${f}_n2.lt
    awk '$3==2{print $1, $2}' $f.nbr > ${f}_n2.src
    lim "python3 -I -B $E/round56_stable_gamma.py $f.lt --out $f.pres"
    lim "python3 -I -B $E/round56_stable_gamma.py ${f}_n2.lt --out ${f}_n2.pres"
  done
  ../bin/epi56 p7_a5yes.pres A5,S5,L27 > p7_a5yes.fp
  ../bin/epi56 p7_a5yes_n2.pres A5,S5,L27 > p7_a5yes_n2.fp
  ../bin/epi56 p7_a5no.pres A5,L27 > p7_a5no.fp
  lim "../bin/epi56 p7_a5no_n2.pres A5 > p7_a5no_n2.A5"
  python3 -I -B "$E/round56_stable_edgecmp.py" p7_a5yes.fp p7_a5yes_n2.src p7_a5yes_n2.fp
  python3 -I -B "$E/round56_stable_edgecmp.py" p7_a5no.fp p7_a5no_n2.src p7_a5no_n2.A5
  # random 3,000 of the 85,249 edges out of the non-A5 members, PSL(2,7) counts
  python3 -I -B "$E/round56_stable_edgecmp.py" --sample p7_a5no_n2.pres p7_a5no_n2.src 3000 5600 p7_a5no_n2_s3000
  lim "../bin/epi56 p7_a5no_n2_s3000.pres L27 > p7_a5no_n2_s3000.L27"
  python3 -I -B "$E/round56_stable_edgecmp.py" p7_a5no.fp p7_a5no_n2_s3000.src p7_a5no_n2_s3000.L27
fi

if [ "$STEP" = e562test ]; then
  # Section 3: (a), (b), (c) on the 3,978 tw-2 members of E562v13's slack-3 component met in the segment
  cd an
  lim "../bin/nbr56 e562_tw2_part.lt --twmax 1 > e562_tw2_drop.nbr"; wc -l e562_tw2_drop.nbr     # 0 lines: no drop
  lim "../bin/epi56 e562_tw2_part.pres A5,L27 --maxnodes 400000000 > e562_tw2_part.fp"
  awk '{print $6, $7, $10, $11}' e562_tw2_part.fp | sort | uniq -c
  # twist-preserving L~ edges out of the E562 members: a random 2,000, fingerprints of both ends
  lim "../bin/nbr56 e562_tw2_part.lt --twmax 2 --kinds L,Linv > e562_tw2_l.nbr"
  awk '$3==2' e562_tw2_l.nbr | cut -d' ' -f3- > e562_tw2_l_n2.lt; awk '$3==2{print $1, $2}' e562_tw2_l.nbr > e562_tw2_l_n2.src
  python3 -I -B "$E/round56_stable_edgecmp.py" --sample-lt e562_tw2_l_n2.lt e562_tw2_l_n2.src 2000 5601 e562_l_sample
  lim "python3 -I -B $E/round56_stable_gamma.py e562_l_sample.lt --out e562_l_sample.pres"
  lim "../bin/epi56 e562_l_sample.pres A5,L27 > e562_l_sample.fp"
  python3 -I -B "$E/round56_stable_edgecmp.py" e562_tw2_part.fp e562_l_sample.src e562_l_sample.fp
fi

if [ "$STEP" = e562full ]; then
  # Section 3: the whole tw-2 dump of the finished segment: Gamma-types (A5, PSL(2,7)) and the drop test (a) for the
  # classes after the first 3,978 (rows 3979-); the first 3,978 are those of step e562test (same order: the dump is
  # appended in order)
  cd an
  cp ../down/E562v13_c16_tw2.lt e562_tw2_all.lt
  head -3978 e562_tw2_all.lt | cmp - e562_tw2_part.lt && echo "first 3,978 rows = e562_tw2_part.lt"
  tail -n +3979 e562_tw2_all.lt > e562_tw2_rest.lt
  lim "python3 -I -B $E/round56_stable_gamma.py e562_tw2_rest.lt --out e562_tw2_rest.pres"
  lim "../bin/epi56 e562_tw2_rest.pres A5,L27 --maxnodes 400000000 > e562_tw2_rest.fp"
  lim "../bin/nbr56 e562_tw2_rest.lt --twmax 1 > e562_tw2_rest_drop.nbr"; wc -l e562_tw2_rest_drop.nbr
  awk 'BEGIN{o=3978} {$1=$1+o; print}' e562_tw2_rest.fp | cat e562_tw2_part.fp - > e562_tw2_all.fp
  awk '{t=""; for(i=1;i<=NF;i++) if($i ~ /^(A5|L27)$/) t=t" "$i" "$(i+1)" "$(i+3); print "V="$3, t}' e562_tw2_all.fp | sort | uniq -c
fi

if [ "$STEP" = e562s2test ]; then
  # Section 3: Gamma-types and the drop test on the tw-2 classes of the second segment
  cd an
  cp ../down/E562v13_c16_tw2_s2.lt e562_tw2_s2.lt
  lim "python3 -I -B $E/round56_stable_gamma.py e562_tw2_s2.lt --out e562_tw2_s2.pres"
  lim "../bin/epi56 e562_tw2_s2.pres A5,L27 --maxnodes 400000000 > e562_tw2_s2.fp"
  lim "../bin/nbr56 e562_tw2_s2.lt --twmax 1 > e562_tw2_s2_drop.nbr"; wc -l e562_tw2_s2_drop.nbr
  awk '{t=""; for(i=1;i<=NF;i++) if($i ~ /^(A5|L27)$/) t=t" "$i" "$(i+1)" "$(i+3); print "V="$3, t}' e562_tw2_s2.fp | sort | uniq -c
fi

if [ "$STEP" = twostep ]; then
  # Section 4: tw-2 classes two moves away through one intermediate twist: from AK3's 6 members of type (376, 1)
  # (through tw 4 and 5), from E562's 73 type-I members with V = 15 (through tw 5 and 7), from the spine E562v13
  # (through tw 5, 7, 9), and all tw-2 neighbours of the tw-7 classes on the two certified paths
  cd an
  python3 -I -c "
lt=[l for l in open('ak3_s3_tw2.lt') if l.strip()]
open('ak3_type1.lt','w').writelines(lt[r-1] for r in [58821, 59265, 59751, 59752, 59754, 60125])"
  paste -d' ' <(awk '{print ($0 ~ /A5 homs=616 /)?"I":"x"}' e562_tw2_all.fp) e562_tw2_all.lt | awk '$1=="I" && $3==15' | cut -d' ' -f2- > e562_typeI_v15.lt
  python3 -B "$E/round56_stable_path2lt.py" ../down/e562_13.txt ../bin/mm35 e562v13.lt
  for m in 4 5; do bash "$E/round56_stable_twostep.sh" ak3_type1.lt ak3t1m$m $m "$S" > ak3t1m$m.log 2>&1; cat ak3t1m$m.log; done
  for m in 4 5 7; do bash "$E/round56_stable_twostep.sh" e562_typeI_v15.lt e562I15m$m $m "$S" > e562I15m$m.log 2>&1; cat e562I15m$m.log; done
  for m in 5 7 9; do bash "$E/round56_stable_twostep.sh" e562v13.lt v13m$m $m "$S" > v13m$m.log 2>&1; cat v13m$m.log; done
  sed -n 6p ../paths/e562l27_row1.steps.lt > q7_row10.lt; sed -n 8p ../paths/e562l27_row2.steps.lt > q7_row28.lt
  for q in q7_row10 q7_row28; do
    ../bin/nbr56 $q.lt --twmax 2 > $q.nbr
    awk '$3==2' $q.nbr | cut -d' ' -f3- | sort -u > ${q}_t2.lt
    python3 -I -B "$E/round56_stable_gamma.py" ${q}_t2.lt --out ${q}_t2.pres
    ../bin/epi56 ${q}_t2.pres A5,L27
  done
fi

if [ "$STEP" = checks ]; then
  # results/round56_stable_checks.txt: all tallies (Sigma, Gamma-types, edge checks, qfix agreement)
  cd an
  # (the four parts were assembled from the outputs of the steps above; part 5 = segment 2 and the tw-7 neighbours)
  # (part 5 = segment 2, both segments together, then the remaining two-step logs and the tw-7 neighbours)
  bash -c "cat ../checks_part1.txt ../checks_part2.txt ../checks_part3.txt ../checks_part4.txt ../checks_part5.txt" > "$R/results/round56_stable_checks.txt"
fi

if [ "$STEP" = gapcheck ]; then
  # Section 3: GAP (Round 48's `structure`, IsomorphismSimplifiedFpGroup, GQuotients) on rows 10, 11, 12, 28 (type II),
  # 1, 2 (type I), 3981 (type III), 4152 (type IV) of the whole dump (after step e562full)
  cd gq
  python3 -I -c "
lt=[l for l in open('../an/e562_tw2_all.lt') if l.strip()]
open('e562_gapcheck.lt','w').writelines(lt[r-1] for r in [10, 11, 12, 28, 1, 2, 3981, 4152])"
  python3 -B "$E/round53_stable_pres.py" e562_gapcheck.lt e562_gapcheck_pres.g
  sed -i 's/^Print("ROW \(.*\)$/Print("ROW \1\nQ := GQuotients(S, PSL(2,7));; Print("GQ_L27 ", Length(Q), "\\n");\nQ2 := GQuotients(S, AlternatingGroup(5));; Print("GQ_A5 ", Length(Q2), "\\n");/' e562_gapcheck_pres.g
  lim "timeout 600 gap -q -o 2g e562_gapcheck_pres.g < /dev/null" > e562_gapcheck.out
  grep -E "GQ_" e562_gapcheck.out
  # the groups used: GAP's PSL(2,7) (8 points) and Image(IsomorphismPermGroup(GL(3,2))) (7 points; GL(3,2) = PSL(3,2))
  printf 'T2 := Image(IsomorphismPermGroup(GL(3,2)));;\nPrint("GL32 degree ", NrMovedPoints(T2), " order ", Size(T2), " transitive ", IsTransitive(T2, MovedPoints(T2)), "\\n");\nT := PSL(2,7);; Print("PSL27 degree ", NrMovedPoints(T), " order ", Size(T), "\\n");\nQUIT;\n' > deg.g
  timeout 120 gap -q -o 2g deg.g < /dev/null > deg.out; cat deg.out
fi

if [ "$STEP" = epicheck ]; then
  # Section 3: explicit epimorphisms onto PSL(2,7) for rows 10 and 28, checked on the ORIGINAL presentation of Gamma
  # by Round 55's checker (no GAP); certificate files certificates/round56_stable_e562tw2_psl27_row{10,28}.txt
  cd gq
  python3 -I -c "
lt=[l for l in open('../an/e562_tw2_part.lt') if l.strip()]
open('e562_epi_rows.lt','w').writelines([lt[9], lt[27]])"
  python3 -B "$E/round54_stable_gq.py" e562_epi_rows.lt pc/l27 --groups L27 --perclass > /dev/null
  for i in 1 2; do
    { sed -n 1,28p pc/l27_$i.g; cat << 'EOF'
T := PSL(2,7);;
epis := GQuotients(S, T);;
Print("NEPIS ", Length(epis), "\n");
pick := epis[1];;
imgs := List(GeneratorsOfGroup(G), x -> Image(pick, Image(iso, x)));;
Print("IMGS ", List(imgs, p -> ListPerm(p, 8)), "\n");
Print("HSORD ", Size(Subgroup(T, List(hsS, x -> Image(pick, x)))), "\n");
Print("GENORD ", Size(Group(imgs)), "\n");
T2 := Image(IsomorphismPermGroup(GL(3,2)));;
e2 := GQuotients(S, T2);;
Print("GL32 NEPIS ", Length(e2), "\n");
QUIT;
EOF
    } > ep/e562tw2_epi_$i.g
    lim "timeout 300 gap -q -o 2g ep/e562tw2_epi_$i.g < /dev/null" > ep/e562tw2_epi_$i.out
    python3 -I -B "$E/round55_stable_epicheck.py" pc/l27_$i.g ep/e562tw2_epi_$i.out
  done
  # certificate files: header, class line, the presentation and H_Sigma words (lines 23-25 and the hs line of the
  # script), the GAP output; checked again in place
  for i in 1 2; do
    r=$([ $i = 1 ] && echo 10 || echo 28); f=$R/certificates/round56_stable_e562tw2_psl27_row$r.txt
    { echo "# Round 56 stable (research/round-56-stable.md, section 3): an epimorphism Gamma(P) ->> PSL(2,7) (proper H_Sigma image,"
      echo "# automatic at tw 2 by Lemma 1.1), P = row $r of results/round56_stable_e562_tw2.lt.gz: a tw-2 member of E562v13's class"
      echo "# (V = 15, tw = 2), found by the slack-3 search of experiments/round56_stable_runs.sh step e562; path from E562v13 in"
      echo "# certificates/round56_stable_e562_psl27_row$r.path (6 resp. 8 moves, step paths). Class line (tw V code):"
      echo "# $(sed -n ${r}p ../an/e562_tw2_part.lt)"
      echo "# Gamma(P) on the 16 non-tree edges and the H_Sigma words (Round 48's structure, as in experiments/round54_stable_gq.py):"
      sed -n 23,25p ep/e562tw2_epi_$i.g; grep "^hs := " ep/e562tw2_epi_$i.g || true
      echo "# Images of the 16 generators (GAP ListPerm on 8 points; GQuotients(S, PSL(2,7)) on IsomorphismSimplifiedFpGroup's"
      echo "# presentation, pulled back to G; NEPIS = number of epimorphisms up to Aut(PSL(2,7)); GL(3,2) via IsomorphismPermGroup: GL32 NEPIS):"
      cat ep/e562tw2_epi_$i.out
      echo "# Check (no GAP): python3 -I -B experiments/round55_stable_epicheck.py THISFILE THISFILE"; } > $f
    python3 -I -B "$E/round55_stable_epicheck.py" $f $f
  done
fi

if [ "$STEP" = paths ]; then
  # Section 3: move paths from E562v13 to the PSL(2,7) members with V = 15 (stored classes) out of the segment's
  # checkpoint; every path checked step by step by Round 33's independent verifier through Round 34's E562 wrapper
  # (Python only; Round 31's certifier on the start E562v13 against E562's presentation)
  cd paths
  python3 -I -c "
lt=[l for l in open('../an/e562_tw2_part.lt') if l.strip()]
rows=[10, 28]
open('l27_members.lt','w').writelines(lt[r-1] for r in rows)"
  lim "../bin/pathx56 ../down/E562v13_c16.ck 16 l27_members.lt e562l27" > pathx.out
  cat pathx.out
  for p in e562l27_row1.path e562l27_row2.path; do
    lim "timeout 900 python3 -B $E/round34_e562_pathverify.py $R/results/round34_e562_spine.json $p --cand E562 --nocert" > ${p%.path}.nocert.verify 2>&1
    cat ${p%.path}.nocert.verify
  done
  # ends and starts by canonical code (the dump writes the 12 invariant fields of the code as zeros): round56_stable_path2lt.py
  # that splits a path into slot files and runs mm35 canon on each step, then compares fields 1-3 and 16- of the codes
  for k in 1 2; do
    python3 -B "$E/round56_stable_path2lt.py" e562l27_row$k.path "$S/bin/mm35" e562l27_row$k.steps.lt > /dev/null
    awk '{print $1, $2}' e562l27_row$k.steps.lt | tr '\n' ';'; echo
    a=$(tail -1 e562l27_row$k.steps.lt | cut -d' ' -f1-3,16- | tr -s ' ' | sed 's/ $//')
    b=$(sed -n ${k}p l27_members.lt | cut -d' ' -f1-3,16- | tr -s ' ' | sed 's/ $//')
    [ "$a" == "$b" ] && echo "row$k: end of path = member"
    head -1 e562l27_row$k.steps.lt | cut -d' ' -f3- | cmp - <("$S/bin/mm35" canon "$S/down/e562_13.txt" E562v13) && echo "start = E562v13"
  done
  cp e562l27_row1.path "$R/certificates/round56_stable_e562_psl27_row10.path"
  cp e562l27_row2.path "$R/certificates/round56_stable_e562_psl27_row28.path"
fi

if [ "$STEP" = ak3s3 ]; then
  # Section 4: Gamma-types (A5 epimorphism counts) on the whole tw-2 stratum of AK3's slack-3 component (81,830)
  cd an
  zcat "$R/results/round55_stable_ak3_slack3_tw2.lt.gz" > ak3_s3_tw2.lt
  lim "python3 -I -B $E/round56_stable_gamma.py ak3_s3_tw2.lt --out ak3_s3_tw2.pres"
  lim "../bin/epi56 ak3_s3_tw2.pres A5 > ak3_s3_tw2.A5"
  awk '{print $6, $7, $8}' ak3_s3_tw2.A5 | sort | uniq -c
fi

if [ "$STEP" = results ]; then
  # result files of the round (after e562full, paths, gapcheck)
  gzip -9 -c down/E562v13_c16_tw2.lt > "$R/results/round56_stable_e562_tw2.lt.gz"
  gzip -9 -c an/e562_tw2_all.fp > "$R/results/round56_stable_e562_tw2_fp.txt.gz"
  gzip -9 -c down/E562v13_c16_tw2_s2.lt > "$R/results/round56_stable_e562_tw2_s2.lt.gz"
  gzip -9 -c an/e562_tw2_s2.fp > "$R/results/round56_stable_e562_tw2_s2_fp.txt.gz"
  { echo "== search log (stdout, stderr)"; cat down/e562seg1.out down/e562seg1.err
    echo "== path extraction (step paths)"; cat paths/pathx.out
    for v in paths/*.verify; do echo "== $v"; cat $v; done
    echo "== segment 2 (step e562seg2): stdout"; cat down/e562seg2.out; echo "== segment 2: stderr"; cat down/e562seg2.err
  } > "$R/results/round56_stable_e562seg.txt"
  { echo "== GAP check (step gapcheck)"; cat gq/e562_gapcheck.out
    for i in 1 2; do echo "== GAP epimorphism script ep/e562tw2_epi_$i.g output"; cat gq/ep/e562tw2_epi_$i.out; done
    echo "== degrees"; cat gq/deg.out; } > "$R/results/round56_stable_gap.txt"
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean"
  nice -n 5 lake env lean ACResearch/Round56/StableKlein.lean
fi
