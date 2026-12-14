#!/bin/bash
# Round 42 `stable` (research/round-42-stable.md): the job chain.
#   bash round42_stable_runs.sh S PART      S = scratch directory (absolute), PART in {build, q1c4, q1r107, q1walk, q2, q2l, q2g, q3}
# Heavy parts (q1*) follow the compute rules: nice -n 10, ulimit -v 3000000, one at a time.
set -e
S=$1
PART=$2
R=/home/user/ac-conjecture-proof
E=$R/experiments
mkdir -p "$S"
cd "$S"
case "$PART" in
build)
  sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' $E/round37_stable_exact.cpp > round37_exact_lib.cpp
  sed 's/^int main(int argc, char\*\* argv) {/int round39_main(int argc, char** argv) {/' $E/round39_stable_resid.cpp > round39_resid_lib.cpp
  g++ -O2 -march=native -std=c++17 -I . -I $E -o capbfs42 $E/round42_stable_capbfs.cpp
  g++ -O2 -march=native -std=c++17 -o mm35 $E/round35_stable_mm.cpp        # second check of the component sizes
  g++ -O2 -march=native -std=c++17 -I . -I $E -o a5_40t $E/round40_stable_a5.cpp   # |Hom(Gamma, A_5)| (Round 40)
  cp $R/results/round37_stable_input_spines.txt spines.txt
  cp $R/results/round37_stable_input_r107s.txt r107s.txt
  # validation (sec. 1.1): C4 cap 10 (16,422 classes), X* caps 6 and 7
  ./capbfs42 capbfs spines.txt C4 10 T,Tinv,N,Ninv --out val_c4c10.txt --dumplo 2 --dumphi 2 --dump c4c10_dump.lt
  zcat $R/results/round41_stable_q1_outside.lt.gz | grep "^5 5 5 4 1 4 1 4 1 5 0 8 1 8 1 1 0 1 2 3" > xstar.lt
  ./capbfs42 capbfs - - 6 T,Tinv,N,Ninv --start xstar.lt --out val_x6.txt --tag Xstar6
  mkdir -p valpaths
  ./capbfs42 capbfs - - 7 T,Tinv,N,Ninv --start xstar.lt --out val_x7.txt --tag Xstar7 --pathdir valpaths
  ;;
q1c4)
  # sec. 1.2: C4's cap-11 component, every class tested for tw = 0, residuals for tw <= 5, tw = 2 classes dumped
  mkdir -p paths
  nice -n 10 bash -c "ulimit -v 3000000; ./capbfs42 capbfs spines.txt C4 11 T,Tinv,N,Ninv --residmaxtw 5 --timelimit 5000 \
      --maxstates 20000000 --out c4c11_cap.txt --pathdir paths --dumplo 2 --dumphi 2 --dump c4c11_tw2.lt --tag C4c11"
  # second check of the size and (V, tw) table with Round 35's search (200 s)
  nice -n 10 bash -c "ulimit -v 3000000; ./mm35 search spines.txt C4 11 T,Tinv,N,Ninv --timelimit 300 --tw0 1" > c4c11_mm35.txt
  ;;
q1r107)
  # sec. 1.3: R107small's cap-13 component; which members (V <= 13) of Round 40's R107 walk lie in it
  mkdir -p paths
  zcat $R/results/round40_stable_r107_walk_tw4.lt.gz | awk '$2<=13' > r107walk_v13.lt
  nice -n 10 bash -c "ulimit -v 3000000; ./capbfs42 capbfs r107s.txt R107small 13 T,Tinv,N,Ninv --residmaxtw 4 \
      --timelimit 4200 --maxstates 20000000 --out r107c13_cap.txt --pathdir paths --dumplo 2 --dumphi 2 \
      --dump r107c13_tw2.lt --check r107walk_v13.lt --checkout r107c13_walkin.txt --tag R107c13"
  # validation: the same engine at cap 12 (Round 35/37: 26,479 classes, 941 tw = 2, 54 tw = 3; Round 39: residual 23)
  nice -n 10 bash -c "ulimit -v 3000000; ./capbfs42 capbfs r107s.txt R107small 12 T,Tinv,N,Ninv --residmaxtw 2 \
      --out r107c12_check.txt --pathdir paths --dumplo 2 --dumphi 2 --dump r107c12_tw2.lt --tag R107c12"
  # A_5 counts (free: 16^2 = 256) of every tw = 2 class with V <= 12 and of 12,000 selected ones with V = 13 (shuf with
  # a fixed byte source: reproducible but far from uniform; in Round 42 this run was stopped after 4,494 lines, i.e.
  # all 3,086 classes with V <= 12 and 1,408 of the selection)
  awk '$1==2 {printf "%s %s", $1, $2; for (i = 4; i <= NF; i++) printf " %s", $i; printf "\n"}' r107c13_tw2.lt > r107c13_tw2_codes.lt
  awk '$2<=12' r107c13_tw2_codes.lt > r107c13_tw2_le12.lt
  awk '$2==13' r107c13_tw2_codes.lt | shuf -n 12000 --random-source=<(yes 42) > r107c13_tw2_v13s.lt
  cat r107c13_tw2_le12.lt r107c13_tw2_v13s.lt > r107c13_tw2_a5in.lt
  nice -n 10 bash -c "ulimit -v 3000000; timeout 1500 ./a5_40t a5 r107c13_tw2_a5in.lt --countonly 1 --tietze 1 > r107c13_tw2_a5.txt"
  # every 20th tw = 2 class with V = 13 in BFS (dump) order: 3,143 classes, a systematic sample
  awk '$2==13 && (++n % 20 == 0)' r107c13_tw2_codes.lt > r107c13_tw2_v13e20.lt
  nice -n 10 bash -c "ulimit -v 3000000; timeout 900 ./a5_40t a5 r107c13_tw2_v13e20.lt --countonly 1 --tietze 1 > r107c13_tw2_v13e20_a5.txt"
  # module and independent A_5 recount of 4 classes per A_5 count (the first 3 and the last of each count in r107c13_tw2_a5.txt)
  python3 - <<'PYEOF'
import re
codes = open("r107c13_tw2_a5in.lt").read().splitlines()
groups = {}
for i, l in enumerate(open("r107c13_tw2_a5.txt").read().splitlines()):
    m = re.search(r" count=(\d+)", l)
    if m:
        groups.setdefault(int(m.group(1)), []).append(i + 1)
with open("r107c13_bycount.lt", "w") as f, open("r107c13_bycount_idx.txt", "w") as g:
    for cnt in sorted(groups):
        for i in groups[cnt][:3] + groups[cnt][-1:]:
            f.write(codes[i - 1] + "\n"); g.write("%d %d\n" % (cnt, i))
PYEOF
  python3 -B $E/round42_stable_alexmod.py lt r107c13_bycount.lt --nominors > alexmod_r107c13_bycount.txt
  python3 -B $E/round42_stable_a5check.py r107c13_bycount.lt > a5check_r107c13_bycount.txt
  # independent recount (pure Python backtracking): calibration on B^3's nine types, then every 100th class
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk '{c=$1; if (n[c]<1) {n[c]++; printf "%s %s", $2, $3; for (i=4;i<=NF;i++) printf " %s", $i; printf "\n"}}' > b3types9.lt
  python3 -B $E/round42_stable_a5check.py b3types9.lt > a5check_b3types.txt
  python3 -B $E/round42_stable_a5check.py r107c13_tw2_a5in.lt --every 100 > a5check_r107c13.txt
  # (an mm35 rerun of this component, as for C4 in part q1c4, needs more than the 3 GB per-job limit: string storage)
  # the classes with F = f_12 in part q2's sample of 200 (run part q2 first): both A_5 counters
  grep "t\*\*12" alexmod_r107c13_s200.txt | sed 's/^line \([0-9]*\) .*/\1/' > r107_f12_idx.txt
  awk 'NR==FNR {want[$1]=1; next} (FNR in want)' r107_f12_idx.txt r107c13_tw2_s200.lt > r107c13_f12.lt
  ./a5_40t a5 r107c13_f12.lt --countonly 1 --tietze 1 > a5_40t_r107c13_f12.txt
  python3 -B $E/round42_stable_a5check.py r107c13_f12.lt > a5check_r107c13_f12.txt
  # the classes with counts 1696, 1336, 2056 in the every-20th run: module, recount, and (1696) King normal forms
  # against B^3's type 1696 (line 8 of part q2g's nf/nfin.lt; run part q2g first)
  python3 - <<'PYEOF'
import re
codes = open("r107c13_tw2_v13e20.lt").read().splitlines()
with open("r107c13_e20rare.lt", "w") as f, open("r107c13_e20rare_idx.txt", "w") as g:
    for i, l in enumerate(open("r107c13_tw2_v13e20_a5.txt").read().splitlines()):
        c = int(re.search(r" count=(\d+)", l).group(1))
        if c in (1696, 1336, 2056):
            f.write(codes[i] + "\n"); g.write("%d %d\n" % (c, i + 1))
PYEOF
  python3 -B $E/round42_stable_alexmod.py lt r107c13_e20rare.lt --nominors > alexmod_r107c13_e20rare.txt
  python3 -B $E/round42_stable_a5check.py r107c13_e20rare.lt > a5check_r107c13_e20rare.txt
  mkdir -p nf2
  { head -3 r107c13_e20rare.lt; sed -n 8p nf/nfin.lt; } > nf2/nfin.lt
  python3 -B $E/round36_orbifold_tvtclass.py nf2/nfin.lt --out nf2/nf_out.txt
  python3 -B $E/round36_orbifold_nfcompare.py $R/results/round36_orbifold_tvtclass.txt nf2/nf_out.txt
  ;;
q1walk)
  # (prepared, NOT run in Round 42) Round 40's R107 walk members that are not in R107small's cap-13 component (from part
  # q1r107's --checkout list; in Round 42 all 2,008 with V <= 12 are inside, and 1,318 with V = 13 are outside):
  # the union of the cap-13 components of the outside ones, bounded
  python3 - <<'PYEOF'
inside = set(" ".join(l.split()[4:]) for l in open("r107c13_walkin.txt"))
with open("r107walk_out.lt", "w") as f:
    for l in open("r107walk_v13.lt"):
        p = l.split()
        if int(p[1]) <= 13 and " ".join(p[2:]) not in inside:
            f.write(l)
PYEOF
  mkdir -p paths
  nice -n 10 bash -c "ulimit -v 3000000; ./capbfs42 capbfs - - 13 T,Tinv,N,Ninv --start r107walk_out.lt --residmaxtw 4 \
      --timelimit 1200 --maxstates 12000000 --out walkc13_cap.txt --pathdir paths --dumplo 2 --dumphi 2 \
      --dump walkc13_tw2.lt --check r107walk_v13.lt --checkout walkc13_walkin.txt --tag Walkc13"
  ;;
q2)
  # sec. 2.3: Alexander modules (SNF over Q[t]) of B^3's nine types, the cores, walk members, C4's tw = 2 classes
  python3 -B $E/round42_stable_alexmod.py controls
  python3 -B $E/round42_stable_alexmod.py core
  python3 -B $E/round42_stable_alexmod.py types $R/results/round41_stable_q2_b3tw2_counts.txt.gz --per 2
  zcat $R/results/round40_stable_r107_walk_tw4.lt.gz | awk '$1==2' | shuf -n 6 --random-source=<(yes 42) > r107w_tw2_s6.lt
  python3 -B $E/round42_stable_alexmod.py lt r107w_tw2_s6.lt
  # C4's cap-10 tw = 2 classes (dump of the validation run in part build): all 168
  awk '$1==2 {printf "%s %s", $1, $2; for (i = 4; i <= NF; i++) printf " %s", $i; printf "\n"}' c4c10_dump.lt > c4c10_tw2.lt
  python3 -B $E/round42_stable_alexmod.py lt c4c10_tw2.lt --nominors
  # C4's cap-11 tw = 2 classes (dump of part q1c4): a sample of 1,000
  awk '$1==2 {printf "%s %s", $1, $2; for (i = 4; i <= NF; i++) printf " %s", $i; printf "\n"}' c4c11_tw2.lt \
      | shuf -n 1000 --random-source=<(yes 42) > c4c11_tw2_s1000.lt
  python3 -B $E/round42_stable_alexmod.py lt c4c11_tw2_s1000.lt --nominors > alexmod_c4c11_s1000.txt
  # A_5 counts of 6 classes per F-type of that sample
  python3 - <<'PYEOF'
import re
L = open("alexmod_c4c11_s1000.txt").read().splitlines()
codes = open("c4c11_tw2_s1000.lt").read().splitlines()
groups = {}
for l in L:
    m = re.match(r"line (\d+) .*invariant factors of A: \[([^\]]*)\]", l)
    groups.setdefault(m.group(2).split(",")[0].strip(), []).append(int(m.group(1)))
with open("c4c11_s1000_bytype.lt", "w") as out, open("c4c11_s1000_bytype_idx.txt", "w") as idx:
    for f, ids in groups.items():
        for i in ids[:6]:
            out.write(codes[i - 1] + "\n"); idx.write(f + "\n")
PYEOF
  python3 -B $E/round42_stable_a5check.py c4c11_s1000_bytype.lt > c4c11_s1000_bytype_a5.txt
  paste -d'|' c4c11_s1000_bytype_idx.txt c4c11_s1000_bytype_a5.txt | sed 's/|.*|Hom(Gamma, A5)| = \([0-9]*\).*/ -> \1/' | sort | uniq -c
  # R107small's cap-13 tw = 2 classes (dump of part q1r107): a sample of 200
  awk '$1==2 {printf "%s %s", $1, $2; for (i = 4; i <= NF; i++) printf " %s", $i; printf "\n"}' r107c13_tw2.lt \
      | shuf -n 200 --random-source=<(yes 42) > r107c13_tw2_s200.lt
  python3 -B $E/round42_stable_alexmod.py lt r107c13_tw2_s200.lt --nominors > alexmod_r107c13_s200.txt
  ;;
q2l)
  # sec. 2.4: twist-preserving L~ moves and the module.  Roots: 2 of each of B^3's nine tw = 2 types, C4's six V = 9
  # floor members (part q2), three R107 walk members (part q2); children by capbfs (cap V + 2, move L only).
  mkdir -p ltest
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk '{c=$1; if (n[c]<2) {n[c]++; printf "%s %s", $2, $3; for (i=4;i<=NF;i++) printf " %s", $i; printf "\n"}}' > ltest/roots_b3.lt
  awk '$2==9' c4c10_tw2.lt > ltest/roots_c4.lt
  head -3 r107w_tw2_s6.lt > ltest/roots_r107.lt
  cd ltest
  i=0
  for f in roots_b3.lt roots_c4.lt roots_r107.lt; do
    while read -r line; do
      i=$((i+1))
      echo "$line" > r_$i.lt
      V=$(echo "$line" | awk '{print $2}')
      ../capbfs42 capbfs - - $((V+2)) L --start r_$i.lt --noresid 1 --dumplo 0 --dumphi 99 --dump d_$i.lt --out s_$i.txt --tag L$i 2>/dev/null
      awk '$1==2 {printf "%s %s", $1, $2; for (k = 4; k <= NF; k++) printf " %s", $k; printf "\n"}' d_$i.lt > c_$i.lt
      python3 -B $E/round42_stable_alexmod.py lt c_$i.lt --nominors > a_$i.txt 2>&1
      echo "root $i ($f, V=$V): $(awk '{print $1}' d_$i.lt | sort -n | uniq -c | tr '\n' ' ')"
    done < $f
  done
  # compare: line 1 of a_i.txt is the root (BFS order), the other lines its tw = 2 L~-children
  python3 - <<'PYEOF'
import glob, re
same = diff = 0
for fn in sorted(glob.glob("a_*.txt"), key=lambda s: int(re.findall(r"\d+", s)[0])):
    inv = [re.search(r"invariant factors of A: \[([^\]]*)\]", l).group(1) for l in open(fn) if l.startswith("line ")]
    s1 = sum(1 for x in inv[1:] if x == inv[0]); same += s1; diff += len(inv) - 1 - s1
    print(fn, "root [%s]: %d tw-2 children, %d with a different module" % (inv[0], len(inv) - 1, len(inv) - 1 - s1))
print("total: same module %d, different %d" % (same, diff))
PYEOF
  # N moves from the same roots (cap V + 1, move N only): twist of the children
  i=0
  for f in roots_b3.lt roots_c4.lt roots_r107.lt; do
    while read -r line; do
      i=$((i+1))
      echo "$line" > n_$i.lt
      V=$(echo "$line" | awk '{print $2}')
      ../capbfs42 capbfs - - $((V+1)) N --start n_$i.lt --noresid 1 --dumplo 0 --dumphi 99 --dump nd_$i.lt --out ns_$i.txt --tag N$i 2>/dev/null
      echo "root $i ($f, V=$V): children tw: $(tail -n +2 nd_$i.lt | awk '{print $1}' | sort -n | uniq -c | awk '{printf "%s:%s ", $2, $1}')"
    done < $f
  done
  ;;
q2g)
  # sec. 2.3: the C4 classes with F = Phi_6 (from part q2) against B^3's types 1,456 and 1,696: finite quotients (GAP)
  # and King's Biedenharn-Elliott normal forms (Round 36's T-invariant)
  mkdir -p gap nf
  zcat $R/results/round41_stable_q2_b3tw2_counts.txt.gz | awk '{c=$1; if (n[c]<1) {n[c]++; print c}}' > b3types9_counts.txt
  paste -d'|' c4c11_s1000_bytype_idx.txt c4c11_s1000_bytype_a5.txt c4c11_s1000_bytype.lt | awk -F'|' '$1=="t**2 - t + 1" {print $NF}' > nf/c4_phi6.lt
  awk 'NR==1 || NR==4' b3types9.lt > nf/b3_1456_1696.lt      # lines 1 and 4 of b3types9.lt: counts 1,456 and 1,696
  cat nf/c4_phi6.lt nf/b3_1456_1696.lt > nf/nfin.lt
  python3 - <<'PYEOF'
import sys
sys.path.insert(0, "/home/user/ac-conjecture-proof/experiments")
from round38_stable_freeproof import presentation
import round41_stable_alexander as AL
out = ["res := [];;"]
for k, l in enumerate(open("nf/nfin.lt").read().splitlines()):
    p = l.split()
    g, unt, tw, tree = presentation(" ".join(p[2:]))
    gens, U2, W2 = AL.tietze(g, [list(u) for u in unt], [list(x) for x in tw])
    gens = sorted(gens)
    gw = lambda w: "*".join("x%d%s" % (abs(x), "" if x > 0 else "^-1") for x in w) or "One(F)"
    out.append("F := FreeGroup(%s);;" % ",".join('"x%d"' % i for i in gens))
    out += ["x%d := F.%d;;" % (x, i + 1) for i, x in enumerate(gens)]
    out.append("G := F/[%s];;" % ",".join([gw(u) for u in U2 if u] + ["(%s)^2" % gw(w) for w in W2 if w]))
    out.append('Print("line%d ", Length(GQuotients(G, PSL(2,7))), " ", Length(GQuotients(G, SymmetricGroup(5))), " ", '
               'Length(GQuotients(G, SymmetricGroup(4))), " ", Collected(List(LowIndexSubgroupsFpGroup(G, 4), H -> Index(G, H))), "\\n");' % (k + 1))
out.append("QUIT;")
open("gap/cmp2.g", "w").write("\n".join(out) + "\n")
PYEOF
  timeout 300 gap -q gap/cmp2.g
  python3 -B $E/round36_orbifold_tvtclass.py nf/nfin.lt --out nf/nf_out.txt
  python3 -B $E/round36_orbifold_nfcompare.py $R/results/round36_orbifold_tvtclass.txt nf/nf_out.txt
  ;;
q3)
  # sec. 2.1 / 3.2: homology of index-2 subgroups
  python3 -B $E/round42_stable_h1cover.py orient $R/results/round40_stable_census_alltwisted.lt.gz
  python3 -B $E/round42_stable_h1cover.py all $R/results/round40_stable_census_alltwisted.lt.gz --max 171
  zcat $R/results/round40_stable_census_alltwisted.lt.gz | awk '$2==5' | shuf -n 200 --random-source=<(yes 42) > v5_s200.lt
  python3 -B $E/round42_stable_h1cover.py all v5_s200.lt
  ;;
*)
  echo "unknown part"; exit 1;;
esac
