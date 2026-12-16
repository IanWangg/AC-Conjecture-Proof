#!/bin/bash
# Round 49 twfam: reproduction driver (research/round-49-twfam.md).
# usage: bash experiments/round49_twfam_run.sh WD STAGE     (run from the repository root; WD = scratch directory)
#   build   : compile the certifier, extract the member words, P = 5 regression against round48_twfam_fastcert.c
#   boxes7  : the P = 7 boxes of both members ({1,2}, {2,3}, slice 0 of {3,7/2}); resumable segments (skip finished ones)
#   theory7 : core cosets, spines, Lemma N geometry and checks for P = 7 (python)
#   basept  : base-point lemma checks against the Round 48 hits and the Round 47 c5 (w_min) hits (python)
#   control7: positive control of the P = 7 certifier on c7 itself (hits found; Python re-check of every hit orbit)
#   basecheck: validation of the base-point mode (pcert -B) against R48's hits of m344's {1,2}-box
#   lean    : lake env lean ACResearch/Round49/TwFamBase.lean (Lemma B integer core, P = 7 box arithmetic)
#   type2   : the type II family of Proposition B' to Stern-Brocot depth 7-8 (c5 sanity, members, witness; python)
#   pycheck : independent Python re-check (round49_twfam_pycheck7.py) of samples of every finished P = 7 segment
#   w658    : Round 40's 658-letter witness: s*, box sizes, Proposition 3 / A, core and spines for P = 5 and P = 7, which
#             G_w the separating actions of R43 / R40 belong to (python)
#   base658 : the witness's boxes at the base points only (pcert -B; Lemma B: finds every type I (i)-coset), P = 5, 7
#   basepy  : independent Python checks of the base-point scans (round49_twfam_basecheck.py) and classification of hits
#   py658   : Python re-checks of the witness's fully certified boxes (R48's checker on w658 rotated by one letter, whose
#             w' is cyclically reduced, for P = 5; round49_twfam_pycheck7.py for P = 7)
#   boxes658: the witness's boxes, full certification (P = 5 {1,2}, P = 7 {1,2}, {2,3}, then the slice-0 boxes);
#             resumable segments; the slice-0 boxes are long (not finished in Round 49)
set -e
WD=${1:?WD}; STAGE=${2:?STAGE}
R=$(pwd)
mkdir -p "$WD"
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $1"; }
case "$STAGE" in
build)
  gcc -O2 -o "$WD/pcert" "$R/experiments/round49_twfam_pcert.c"
  gcc -O2 -o "$WD/fastcert48" "$R/experiments/round48_twfam_fastcert.c"
  grep -v '^#' "$R/results/round41_twfam_short.txt" | sed -n 1p > "$WD/m344.txt"
  grep -v '^#' "$R/results/round41_twfam_short.txt" | sed -n 2p > "$WD/m504.txt"
  W=$(cat "$WD/m344.txt")
  "$WD/fastcert48" $W yyyX YxYYYxYYY box12 40 0 40 50 > "$WD/reg48.txt"
  "$WD/pcert" $W yyyX YxYYYxYYY box12 40 0 40 50 > "$WD/reg49.txt"
  if diff <(grep -v '^# round4' "$WD/reg48.txt") <(grep -v '^# round4' "$WD/reg49.txt") > /dev/null; then echo "P=5 regression: IDENTICAL"; else echo "P=5 regression: DIFFERENT"; exit 1; fi
  ;;
boxes7)
  run() {  # tag mode K nmin nmax
    local tag=$1 mode=$2 K=$3 a=$4 b=$5 out="$WD/p7_${1}_${2}_${4}_${5}.txt"
    if [ -s "$out" ] && grep -q '^# summary' "$out"; then echo "skip $out"; return; fi
    local W; W=$(cat "$WD/$tag.txt")
    local t0=$(date +%s)
    heavy "'$WD/pcert' -P7 $W yyyX YxYYYxYYY $mode $K $a $b 2000 > '$out.part' && mv '$out.part' '$out'"
    echo "$out $(( $(date +%s) - t0 )) s: $(tail -1 "$out" | cut -c1-200)"
  }
  # K = 11 + 3 s* + 1 (L = 22 = ||rho_7 c7||), s* = 108 (m344), 144 (m504); slice 0: n <= 3 (K + 20)
  run m344 box12 336 0 336
  run m344 box23 336 0 336
  run m504 box12 444 0 444
  run m504 box23 444 0 444
  run m344 boxchi 336 0 540
  run m344 boxchi 336 541 1068
  run m504 boxchi 444 0 450
  run m504 boxchi 444 451 800
  run m504 boxchi 444 801 1110
  run m504 boxchi 444 1111 1392
  ;;
pycheck)
  for f in "$WD"/p7_*_*_*_*.txt; do
    tag=$(basename "$f" | cut -d_ -f2)
    python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/$tag.txt" "$f" 120 49 200
    python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/$tag.txt" "$f" 12 4949 2000
  done
  # the last segment has no orbit with ||g|| <= 2000
  python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/m504.txt" "$WD/p7_m504_boxchi_1111_1392.txt" 4 4949 3000
  ;;
w658)
  python3 "$R/experiments/round49_twfam_w658.py" info "$WD"
  python3 "$R/experiments/round49_twfam_w658.py" stretch
  python3 "$R/experiments/round49_twfam_w658.py" fsm
  python3 "$R/experiments/round49_twfam_w658.py" p5
  python3 "$R/experiments/round49_twfam_w658.py" p7 "$WD"
  python3 "$R/experiments/round49_twfam_w658.py" certw
  python3 "$R/experiments/round49_twfam_w658.py" quot
  python3 "$R/experiments/round36_coord_sepcheck.py" "$R/certificates/round40_twcase_witness_famsep.txt" | tail -2
  python3 "$R/experiments/round39_kadj_permcheck.py" "$R/certificates/round40_twcase_witness_famsep.txt" --order | tail -2
  ;;
base658|boxes658)
  [ -s "$WD/w658.txt" ] || python3 "$R/experiments/round49_twfam_w658.py" info "$WD" > /dev/null
  [ -x "$WD/pcert" ] || gcc -O2 -o "$WD/pcert" "$R/experiments/round49_twfam_pcert.c"
  run2() {  # options tagout mode K nmin nmax
    local opt=$1 pre=$2 mode=$3 K=$4 a=$5 b=$6 out="$WD/${2}_w658_${3}_${5}_${6}.txt"
    if [ -s "$out" ] && grep -q '^# summary' "$out"; then echo "skip $out"; return; fi
    local W; W=$(cat "$WD/w658.txt")
    local t0=$(date +%s)
    heavy "'$WD/pcert' $opt $W yyyX YxYYYxYYY $mode $K $a $b 2000 > '$out.part' && mv '$out.part' '$out'"
    echo "$out $(( $(date +%s) - t0 )) s: $(tail -1 "$out" | cut -c1-200)"
  }
  # s* = 164: K_5 = 18 + 3 s* = 510, slice 0 n <= 3 (K_5 + 20) = 1590; K_7 = 12 + 3 s* = 504, n <= 1572
  if [ "$STAGE" = base658 ]; then   # base points only (Lemma B): finds every TYPE I (i)-coset met by the boxes
    run2 "-B" b5 box12 510 0 510
    run2 "-B" b5 boxchi 510 0 1590
    run2 "-B -P7" b7 box12 504 0 504
    run2 "-B -P7" b7 box23 504 0 504
    run2 "-B -P7" b7 boxchi 504 0 1572
  else                              # full certification (all k), as for the members
    run2 "" p5 box12 510 0 510
    run2 "-P7" p7 box12 504 0 504
    run2 "-P7" p7 box23 504 0 504
    run2 "" p5 boxchi 510 0 530
    run2 "" p5 boxchi 510 531 1060
    run2 "" p5 boxchi 510 1061 1590
    run2 "-P7" p7 boxchi 504 0 524
    run2 "-P7" p7 boxchi 504 525 1048
    run2 "-P7" p7 boxchi 504 1049 1572
  fi
  ;;
basepy)  # Python checks of the base-point scans: coverage of every box, hit lines and random lines re-evaluated exactly
  B="$R/experiments/round49_twfam_basecheck.py"
  python3 "$B" "$WD/m344.txt" "$WD/base_m344_box12.txt" 5 2000 4901
  python3 "$B" "$WD/w658.txt" "$WD/b5_w658_box12_0_510.txt" 5 150 4911 60 300
  python3 "$B" "$WD/w658.txt" "$WD/b5_w658_boxchi_0_1590.txt" 5 150 4912 60 300
  python3 "$B" "$WD/w658.txt" "$WD/b7_w658_box12_0_504.txt" 7 150 4913 60 300
  python3 "$B" "$WD/w658.txt" "$WD/b7_w658_box23_0_504.txt" 7 150 4914 60 300
  python3 "$B" "$WD/w658.txt" "$WD/b7_w658_boxchi_0_1572.txt" 7 150 4915 60 300
  python3 "$R/experiments/round49_twfam_w658.py" classify 5 "$WD"/b5_w658_*.txt
  python3 "$R/experiments/round49_twfam_w658.py" classify 7 "$WD"/b7_w658_*.txt
  ;;
py658)
  W1=$(python3 -c "w = open('$WD/w658.txt').read().split()[0]; print(w[1:] + w[:1])")
  python3 "$R/experiments/round48_twfam_pycheck.py" "$W1" "$WD/p5_w658_box12_0_510.txt" 30 4921 300 20 | tail -1 | sed 's/^# pycheck [xyXY]* /# pycheck w658(rotated by 1) /'
  python3 "$R/experiments/round48_twfam_pycheck.py" "$W1" "$WD/p5_w658_boxchi_0_530.txt" 30 4922 300 20 | tail -1 | sed 's/^# pycheck [xyXY]* /# pycheck w658(rotated by 1) /'
  python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/w658.txt" "$WD/p7_w658_box12_0_504.txt" 30 4931 300
  python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/w658.txt" "$WD/p7_w658_box23_0_504.txt" 30 4932 300
  ;;
type2)
  for a in 'wmin 5 8' 'm344 5 7' 'm344 7 7' 'm504 5 7' 'm504 7 7' 'w658 5 7' 'w658 7 7'; do
    python3 "$R/experiments/round49_twfam_type2.py" $a
  done
  ;;
control7)  # positive control of the P = 7 certifier: on c7 itself it must find hits, all confirmed by the Python re-check
  [ -x "$WD/pcert" ] || gcc -O2 -o "$WD/pcert" "$R/experiments/round49_twfam_pcert.c"
  python3 -c "
import sys; sys.path.insert(0, '$R/experiments')
from round36_peak_wh import cred, ab
from round38_twinf_partners import c0
from round46_twfam_gbar import prim_basis, inverse_aut
w = cred(c0); BX, BY = inverse_aut(prim_basis(ab(w)))
open('$WD/c7.txt', 'w').write(w + '\\n'); open('$WD/c7basis.txt', 'w').write(BX + ' ' + BY + '\\n')"
  read BX BY < "$WD/c7basis.txt"
  for m in box12 box23; do "$WD/pcert" -P7 $(cat "$WD/c7.txt") $BX $BY $m 30 0 30 50 > "$WD/ctl_c7_$m.txt"; done
  "$WD/pcert" -P7 $(cat "$WD/c7.txt") $BX $BY boxchi 30 0 100 50 > "$WD/ctl_c7_boxchi.txt"
  for m in box12 box23 boxchi; do
    tail -1 "$WD/ctl_c7_$m.txt"
    python3 "$R/experiments/round49_twfam_pycheck7.py" "$WD/c7.txt" "$WD/ctl_c7_$m.txt" 40 7 400
  done
  ;;
basecheck)  # validation of pcert -B: the base-point scan of m344's {1,2}-box (P = 5, K = 342) must give exactly R48's hits
  [ -x "$WD/pcert" ] || gcc -O2 -o "$WD/pcert" "$R/experiments/round49_twfam_pcert.c"
  heavy "'$WD/pcert' -B $(cat "$WD/m344.txt") yyyX YxYYYxYYY box12 342 0 342 2000 > '$WD/base_m344_box12.txt'"
  tail -1 "$WD/base_m344_box12.txt"
  if diff <(zcat "$R/results/round48_twfam_cert_m344_box12_0_342.txt.gz" | grep '^H ' | sort) <(grep '^H ' "$WD/base_m344_box12.txt" | sort) > /dev/null
  then echo "basecheck: the base-point scan reproduces all $(grep -c '^H ' "$WD/base_m344_box12.txt") R48 hits of m344's {1,2}-box exactly"
  else echo "basecheck: DIFFERENT"; fi
  ;;
lean)
  ( export PATH=$HOME/.elan/bin:$PATH; cd "$R/lean" && nice -n 5 lake env lean ACResearch/Round49/TwFamBase.lean )
  ;;
theory7)
  python3 "$R/experiments/round49_twfam_p7theory.py" all "$WD"
  ;;
basept)
  python3 "$R/experiments/round49_twfam_basept.py" all "$WD"
  ;;
*) echo "unknown stage"; exit 1;;
esac
