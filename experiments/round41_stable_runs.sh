#!/bin/bash
# Round 41 `stable` (research/round-41-stable.md): the job chain of this round.
#   bash experiments/round41_stable_runs.sh S R40CENSUS [q1 q2 q3]
# S: scratch directory (everything is written there); R40CENSUS: Round 40's census directory with enum_v1..5.txt
# (regenerate with: for v in 1 2 3 4 5; do ./enum40 $v census/enum_v$v.txt; done, research/round-40-stable.md sec. 6).
# Heavy steps run under nice -n 10 and ulimit -v 3000000, one at a time.
# Parts: q1 (sec. 1: the V = 5 classes outside B^3's cap-6 component), q2 (sec. 2: Gamma_2, Alexander polynomials, A5
# counts, moves, GAP), q3 (sec. 3: the all-twisted enumerator for V <= 5, the V = 6 runs (A) and (B) and their analysis).
# The packaged certificates (certificates/round41_stable_q3_v6_*) are q3v6/an's files, with path=paths7/ renamed to
# path=v6paths7/ in the manifest and the tarball.
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
S=$1; C=$2; shift 2
PARTS=${*:-q1 q2 q3}
mkdir -p $S && cd $S
H="nice -n 10"
build() {
  sed 's/^int main(int argc, char\*\* argv) {/int round35_main(int argc, char** argv) {/' $R/experiments/round35_stable_mm.cpp > round35_mm_lib.cpp
  sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' $R/experiments/round37_stable_exact.cpp > round37_exact_lib.cpp
  sed 's/^int main(int argc, char\*\* argv) {/int round39_main(int argc, char** argv) {/' $R/experiments/round39_stable_resid.cpp > round39_resid_lib.cpp
  for p in "resid39 round39_stable_resid" "exact37 round37_stable_exact" "a5_40t round40_stable_a5" "reach41 round41_stable_reach" "enumtw41 round41_stable_enumtw"; do
    set -- $p; g++ -O2 -march=native -std=c++17 -I . -I $R/experiments -o $1 $R/experiments/$2.cpp; done
  g++ -O2 -march=native -std=c++17 -I $R/experiments -o mm35 $R/experiments/round35_stable_mm.cpp
  printf 'Bing 2\n1 -1 0 2 3\n0 1 -1 2 3\n4 3 1 -1 2\n5 0 2 3 -1\n2 -1 1 3 0\n3 0 -1 1 2\n7 0 1 -1 2\n6 0 1 3 -1\n' > b3.txt
}
[ -x reach41 ] || build
mkdir -p q1 q2 q3
for part in $PARTS; do case $part in
q1)  # sec. 1: B^3's cap-6 component (V <= 5 dump), the outsiders, residuals, prover, paths, battery, checks
  $H bash -c 'ulimit -v 3000000; ./resid39 bfs b3.txt Bing 6 T,Tinv,N,Ninv --dumplo 0 --dumphi 7 --dump /dev/stdout' | awk 'NF < 12 || $2 <= 5' > q1/b3cap6_v5.txt
  awk 'NF > 12 && $2 == 5 {s=$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' q1/b3cap6_v5.txt | sort > q1/b3c6_v5_codes.txt
  awk 'NR != 111460 {s=$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' $C/enum_v5.txt | sort > q1/census5_codes.txt   # line 111460: Poincare sphere
  comm -23 q1/census5_codes.txt q1/b3c6_v5_codes.txt > q1/outside_codes.txt
  awk 'NR==FNR {o[$0]=1; next} FNR != 111460 {s=$4; for(i=5;i<=NF;i++) s=s" "$i; if (s in o) print $1, $2, s}' q1/outside_codes.txt $C/enum_v5.txt > q1/outside.lt
  awk '$1 > 0' q1/outside.lt > q1/outside_tw.lt
  ./resid39 resid q1/outside_tw.lt --out q1/outside_tw.res
  awk '$3==0 {s=$1" "$2; for(i=6;i<=NF;i++) s=s" "$i; print s}' q1/outside_tw.res > q1/zero2148.lt
  awk '$3 > 0 {s=$1" "$2; for(i=6;i<=NF;i++) s=s" "$i; print s}' q1/outside_tw.res > q1/pos34.lt
  mkdir -p q1/paths6 q1/paths7
  ./reach41 reach q1/pos34.lt 6 T,Tinv,N,Ninv --pathdir q1/paths6 --out q1/pos34_reach6.out
  grep NOTFOUND q1/pos34_reach6.out | awk '{print $1+1}' | while read n; do sed -n "${n}p" q1/pos34.lt; done > q1/iso.lt
  ./reach41 reach q1/iso.lt 7 T,Tinv,N,Ninv --pathdir q1/paths7 --out q1/iso_reach7.out
  ./reach41 comp q1/iso.lt 6 T,Tinv,N,Ninv,L,Linv --out q1/iso_comp6.out
  cat q1/pos34_reach6.out q1/iso_reach7.out | awk '$4=="FOUND" {s=$6" "$7; for(i=9;i<=NF;i++) s=s" "$i; print s}' | sort -u > q1/ends.lt
  python3 -B $R/experiments/round38_stable_freeproof.py q1/ends.lt --cert q1/ends_free.txt --budget 30 --quiet
  python3 -B $R/experiments/round38_stable_freeproof.py q1/zero2148.lt --cert q1/zero2148_free.txt --budget 30 --quiet
  ./exact37 test q1/pos34.lt --kv4 8 --ka5 0 --ks4 6 --k3 9 --cert q1/pos34_cert.txt > q1/pos34_bat.txt
  $H bash -c 'ulimit -v 3000000; ./reach41 comp q1/outside.lt 6 T,Tinv,N,Ninv --maxstates 3000000 --out q1/outside_comp6.out'
  # checks of the packaged certificates (manifest built from outside.lt, outside_tw.res and the reach outputs)
  T=$S/pkg; mkdir -p $T; (cd $T && tar xzf $R/certificates/round41_stable_q1_paths.tar.gz)
  python3 -B $R/experiments/round41_stable_q1check.py $R/certificates/round41_stable_q1_manifest.txt.gz $R/certificates/round41_stable_q1_free.txt.gz --base $T
  python3 -B $R/experiments/round41_stable_q1check.py $R/certificates/round41_stable_q1_manifest.txt.gz $R/certificates/round41_stable_q1_free.txt.gz --base $T --negctl
  python3 -B $R/experiments/round38_stable_freecheck.py $R/certificates/round41_stable_q1_free.txt.gz
  grep -v "^#" $R/certificates/round41_stable_q1_nonfree.txt > $T/nf.txt; python3 -B $R/experiments/round37_stable_certcheck.py $T/nf.txt
  ;;
q2)  # sec. 2: Gamma_2, Alexander polynomials, A5 counts of B^3's tw = 2 members, L~ and N moves
  zcat $R/results/round40_stable_r107_walk_tw4.lt.gz | awk '$1==2' > q2/r107_tw2.lt
  python3 -B $R/experiments/round41_stable_alexander.py core
  shuf -n 12 --random-source=<(yes 41) q2/r107_tw2.lt > q2/r107_tw2_s12.lt
  python3 -B $R/experiments/round41_stable_alexander.py lt q2/r107_tw2_s12.lt
  $H bash -c 'ulimit -v 3000000; ./resid39 bfs b3.txt Bing 6 T,Tinv,N,Ninv --dumplo 2 --dumphi 2 --dump /dev/stdout' | awk 'NF > 12 && $3 > 0 {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' > q2/b3c6_tw2_pos.lt
  ./a5_40t a5 q2/b3c6_tw2_pos.lt --countonly 1 --tietze 1 > q2/b3c6_tw2_pos.a5
  paste -d' ' <(awk '{print $3}' q2/b3c6_tw2_pos.a5) q2/b3c6_tw2_pos.lt > q2/b3c6_cnt.txt
  for c in count=256 count=496 count=616 count=856 count=1096 count=1216 count=1456 count=1696 count=2296; do
    grep "^$c " q2/b3c6_cnt.txt | awk '$3==6' | shuf -n 4 --random-source=<(yes 7) | cut -d' ' -f2- | sed "s/^/$c /"; done > q2/b3c6_types.txt
  cut -d' ' -f2- q2/b3c6_types.txt > q2/b3c6_types.lt
  python3 -B $R/experiments/round41_stable_alexander.py lt q2/b3c6_types.lt
  head -4 q2/r107_tw2_s12.lt > q2/r107_s4.lt; ./reach41 neigh q2/r107_s4.lt 30 L,N --out q2/r107_s4_neigh.txt
  awk '$2=="L" && $3==2 {s=$3" "$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' q2/r107_s4_neigh.txt > q2/r107_s4_L2.lt
  ./a5_40t a5 q2/r107_s4_L2.lt --countonly 1 --tietze 1 > q2/r107_s4_L2.cnt
  # B^3's tw = 2 classes with V <= 5 (from part q1's dump), their counts, 3 and 2 per count, L~ neighbours
  awk 'NF > 12 && $1 == 2 && $3 > 0 && $2 <= 5 {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' q1/b3cap6_v5.txt > q2/b3_tw2_pos_v5.lt
  ./a5_40t a5 q2/b3_tw2_pos_v5.lt --countonly 1 --tietze 1 > q2/b3_tw2_pos_v5.a5
  paste -d' ' <(awk '{print $3}' q2/b3_tw2_pos_v5.a5) q2/b3_tw2_pos_v5.lt > q2/b3v5_cnt.txt
  for c in count=256 count=616 count=856 count=1096 count=1216 count=1456 count=1696 count=2296; do
    grep "^$c " q2/b3v5_cnt.txt | head -3 | cut -d' ' -f2-; done > q2/b3v5_types.lt
  for c in count=256 count=616 count=856 count=1096 count=1216 count=1456 count=1696 count=2296; do
    grep "^$c " q2/b3v5_cnt.txt | head -2 | cut -d' ' -f2-; done > q2/b3_types16.lt
  python3 -B $R/experiments/round41_stable_alexander.py lt q2/b3v5_types.lt
  python3 -B $R/experiments/round41_stable_alexander.py controls
  ./reach41 neigh q2/b3_types16.lt 30 L --out q2/b3_types16_L.txt
  awk '$2=="L" && $3==2 {print $1}' q2/b3_types16_L.txt > q2/b3_types16_L2.src
  awk '$2=="L" && $3==2 {s=$3" "$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' q2/b3_types16_L.txt > q2/b3_types16_L2.lt
  ./a5_40t a5 q2/b3_types16_L2.lt --countonly 1 --tietze 1 | awk '{print $3}' > q2/b3_types16_L2.cnt
  # (compare each line of b3_types16_L2.cnt with the count of source b3_types16.lt line src+1, from b3v5_cnt.txt)
  # GAP: Gamma_2 (presentation, subgroups of index <= 5, simple quotients)
  cat > q2/g2.g <<'EOF'
F := FreeGroup("a","b","c");; a:=F.1;; b:=F.2;; c:=F.3;;
rels := [b*a*b^-1*c^-1*a*c*a^-1*c^-1*a^-1*c*a, (c^-2*a*c*b^-1)^2, (c^-1*b*c*a)^2];;
G := F/rels;;
Print("AbelianInvariants(G) = ", AbelianInvariants(G), "\n");
P := PresentationFpGroup(G);; TzOptions(P).printLevel := 0;; TzGoGo(P);;
Print("simplified: gens ", Length(GeneratorsOfPresentation(P)), " rels ", List(RelatorsOfFpGroup(FpGroupPresentation(P)), Length), "\n");
TzPrint(P);
L := LowIndexSubgroupsFpGroup(G, 5);;
Print("subgroups of index <= 5 (conj. classes): ", Length(L), "\n");
for S in L do Print("  index ", Index(G,S), " ab ", AbelianInvariants(S), "\n"); od;
F2 := FreeGroup("s","t");; D := F2/[F2.1^2, F2.2^2];;
LD := LowIndexSubgroupsFpGroup(D, 5);;
Print("D_inf: subgroups of index <= 5: ", Length(LD), "\n");
for S in LD do Print("  index ", Index(D,S), " ab ", AbelianInvariants(S), "\n"); od;
for Q in [AlternatingGroup(5), PSL(2,7), AlternatingGroup(6), PSL(2,8), PSL(2,11), PSL(2,13), SymmetricGroup(5), PGL(2,7)] do
  Print("epimorphism classes onto ", StructureDescription(Q), " (order ", Size(Q), "): G ", Length(GQuotients(G, Q)), "  D_inf ", Length(GQuotients(D, Q)), "\n");
od;
QUIT;
EOF
  gap -q -o 2g q2/g2.g < /dev/null > q2/g2.out
  # GAP: one class per type (types.g) and H_1 of the derived subgroup (alex2check.g); second check of the counts
  cat > q2/mkgap.py <<'EOF'
import sys
sys.path.insert(0, sys.argv[1] + '/experiments')
import round41_stable_alexander as A
from round38_stable_freeproof import presentation
def gw(w, idx):
    return "*".join(("g[%d]" % idx[x]) if x > 0 else ("g[%d]^-1" % idx[-x]) for x in w) if w else "One(f)"
items = []
nm = "abc"
items.append(("R107core", 3, [A.word("bab'c'aca'c'a'ca", nm)], [A.word("c'c'acb'", nm), A.word("c'bca", nm)]))
items.append(("C4core", 3, [A.word("ba'cb'c'a'ba", nm)], [A.word("bcb'b'a", nm), A.word("ba'b'c", nm)]))
seen = set()
for ln in open('q2/b3c6_types.txt'):
    p = ln.split()
    if p[0] in seen: continue
    seen.add(p[0])
    g, unt, tw, tree = presentation(" ".join(p[3:]))
    items.append(("B3_" + p[0].replace("count=", "c"), g, [list(u) for u in unt], [list(x) for x in tw]))
out = open('q2/types.g', 'w'); out2 = open('q2/alex2check.g', 'w')
out.write('Qs := [AlternatingGroup(5), PSL(2,7), AlternatingGroup(6), PSL(2,8), PSL(2,11), PSL(2,13)];;\n')
for name, g, U, W in items:
    gens, U2, W2 = A.tietze(g, U, W)
    idx = {x: i + 1 for i, x in enumerate(gens)}
    rels = [gw(u, idx) for u in U2] + ["(%s)^2" % gw(w, idx) for w in W2]
    grp = 'f := FreeGroup(%d);; g := GeneratorsOfGroup(f);; G := f/[%s];;\n' % (len(gens), ", ".join(rels))
    out.write(grp); out2.write(grp)
    out.write('Print("%s gens %d: ", List(Qs, Q -> Length(GQuotients(G, Q))), "  L2ab: ", Collected(List(LowIndexSubgroupsFpGroup(G, 3), AbelianInvariants)), "\\n");\n' % (name, len(gens)))
    out2.write('D := DerivedSubgroup(G);; Print("%s: index of derived subgroup ", Index(G, D), ", H_1(Gamma\') = ", AbelianInvariants(D), "\\n");\n' % name)
out.write('QUIT;\n'); out2.write('QUIT;\n')
EOF
  python3 -B q2/mkgap.py $R
  gap -q -o 2g q2/types.g < /dev/null > q2/types.out
  gap -q -o 2g q2/alex2check.g < /dev/null > q2/alex2check.out
  cat > q2/second_check.py <<'EOF'
import sys, subprocess
sys.path.insert(0, sys.argv[1] + '/experiments')
import round41_stable_alexander as A
from round38_stable_freeproof import presentation
seen = {}
for ln in open('q2/b3c6_types.txt'):
    p = ln.split()
    if p[0] in seen: continue
    seen[p[0]] = 1
    g, unt, tw, tree = presentation(" ".join(p[3:]))
    gens, U, W = A.tietze(g, [list(u) for u in unt], [list(x) for x in tw])
    fmt = lambda ws: ";".join(".".join(str(x) for x in w) for w in ws) if ws else "-"
    out = subprocess.run(["python3", "-B", sys.argv[1] + "/experiments/round40_stable_corecount.py", ",".join(map(str, gens)), fmt(U), fmt(W)], capture_output=True, text=True).stdout.strip()
    print("C++ %s | Python corecount on the Tietze-reduced presentation (%d gens): %s" % (p[0], len(gens), out), flush=True)
EOF
  python3 -B q2/second_check.py $R > q2/second_check.out
  ;;
q3)  # sec. 3: the all-twisted enumerator, validation against Round 40's census
  for v in 1 2 3 4 5; do $H bash -c "ulimit -v 3000000; ./enumtw41 $v q3/tw_v$v.txt"; done
  for v in 1 2 3 4 5; do
    awk '$1==$2+1 {s=$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' $C/enum_v$v.txt | sort > q3/r40_v$v.codes
    awk '{s=$4; for(i=5;i<=NF;i++) s=s" "$i; print s}' q3/tw_v$v.txt | sort > q3/r41_v$v.codes
    echo "V=$v: Round 40 $(wc -l < q3/r40_v$v.codes), Round 41 $(wc -l < q3/r41_v$v.codes), differences $(comm -3 q3/r40_v$v.codes q3/r41_v$v.codes | wc -l)"
  done
  for v in 1 2 3 4; do ./enumtw41 $v q3/nocut_v$v.txt --cut 0 > q3/nocut_v$v.log; cmp q3/tw_v$v.txt q3/nocut_v$v.txt && echo "V=$v: cut and no cut give identical output"; done
  # V = 6: (A) parts 0..9 of 500 at position 10 (complete, 30-100 s each); (B) part 0 of 12 at position 8, stopped
  # after 30 minutes (Round 41 read the progress counters splitidx, splitdone, nodes from /proc/PID/mem before the stop)
  mkdir -p q3v6
  for r in 0 1 2 3 4 5 6 7 8 9; do $H bash -c "ulimit -v 3000000; timeout 15m ./enumtw41 6 q3v6/tw_v6_p${r}of500q10.txt --part $r 500 10" > q3v6/tw_v6_p${r}of500q10.log 2> q3v6/tw_v6_p${r}of500q10.err; done
  $H bash -c 'ulimit -v 3000000; timeout 30m ./enumtw41 6 q3v6/tw_v6_p0of12.txt --part 0 12 8' > q3v6/tw_v6_p0of12.log 2> q3v6/tw_v6_p0of12.err || true
  cat q3v6/tw_v6_p?of500q10.txt q3v6/tw_v6_p0of12.txt | sort -u -k4 > q3v6/union.txt   # distinct codes
  D=q3v6/an; IN=q3v6/union.txt; mkdir -p $D $D/paths7
  awk '$3=="T" {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' $IN > $D/T.lt
  awk '$3=="U"' $IN > $D/U.txt
  python3 -B $R/experiments/round40_stable_census_gap.py $D/U.txt $D/U.g && gap -q -o 2g $D/U.g < /dev/null > $D/U_gap.txt
  awk 'NR==FNR {if ($2=="TRIVIAL") ok[$1]=1; next} (FNR in ok) {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' $D/U_gap.txt $D/U.txt > $D/U_triv.lt
  cat $D/T.lt $D/U_triv.lt > $D/all.lt
  ./resid39 resid $D/all.lt --out $D/all.res
  ./exact37 test $D/all.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert $D/nonfree_cert.txt > $D/bat.txt
  python3 -B $R/experiments/round37_stable_certcheck.py $D/nonfree_cert.txt; python3 -B $R/experiments/round37_stable_certcheck.py $D/nonfree_cert.txt --negctl
  awk '{s=$3; for(i=4;i<=NF;i++) s=s" "$i; print s}' $D/all.lt | sort > $D/all.codes
  zcat $R/certificates/round39_stable_b3cap6_alltwisted_nonfree.txt.gz | sed 's/.* code=//; s/ *$//' | awk '$1==6' | sort > $D/r39.codes
  comm -12 $D/all.codes $D/r39.codes > $D/inB3.codes; comm -23 $D/all.codes $D/r39.codes > $D/out.codes
  awk '{print "7 6 " $0}' $D/out.codes > $D/out.lt
  $H bash -c "ulimit -v 3000000; ./reach41 reach $D/out.lt 7 T,Tinv,N,Ninv --maxstates 300000 --out $D/out_reach7.out --pathdir $D/paths7"
  awk '$4=="FOUND" {s=$6" "$7; for(i=9;i<=NF;i++) s=s" "$i; print s}' $D/out_reach7.out | sort -u > $D/ends.lt
  python3 -B $R/experiments/round38_stable_freeproof.py $D/ends.lt --cert $D/ends_free.txt --budget 30 --quiet
  awk 'NR==FNR {c[NR-1]=$0; next} $4=="FOUND" {e=$9; for(i=10;i<=NF;i++) e=e","$i; print "PATH path=paths7/path_" $1 ".txt end=" e " code=" c[$1]}' $D/out.codes $D/out_reach7.out > $D/manifest.txt
  # Round 41: the prover left 2 end classes (tw 4, C++ residual 0) unproved, the ends of outside classes 53 and 356;
  # for these two the move order Ninv,N,Tinv,T gives paths to two other free classes (lines replaced in the manifest)
  sed -n '54p;357p' $D/out.lt > $D/redo2.lt; mkdir -p $D/paths7b
  ./reach41 reach $D/redo2.lt 7 Ninv,N,Tinv,T --maxstates 300000 --out $D/redo2.out --pathdir $D/paths7b
  awk '$4=="FOUND" {s=$6" "$7; for(i=9;i<=NF;i++) s=s" "$i; print s}' $D/redo2.out | sort -u > $D/redo2_ends.lt
  python3 -B $R/experiments/round38_stable_freeproof.py $D/redo2_ends.lt --cert $D/redo2_free.txt --budget 30 --quiet
  cp $D/paths7b/path_0.txt $D/paths7/path_53b.txt; cp $D/paths7b/path_1.txt $D/paths7/path_356b.txt; cat $D/redo2_free.txt >> $D/ends_free.txt
  awk 'NR==FNR {c[NR-1]=$0; next} {e=$9; for(i=10;i<=NF;i++) e=e","$i; k=(FNR==1 ? 53 : 356); print k, "PATH path=paths7/path_" k "b.txt end=" e " code=" c[k]}' $D/out.codes $D/redo2.out > $D/redo2_lines.txt
  awk 'NR==FNR {k=$1; $1=""; sub(/^ /, ""); r[k]=$0; next} {split($2, a, "path_"); split(a[2], b, "."); if (b[1] in r) print r[b[1]]; else print}' $D/redo2_lines.txt $D/manifest.txt > $D/manifest2.txt && mv $D/manifest2.txt $D/manifest.txt
  python3 -B $R/experiments/round41_stable_q1check.py $D/manifest.txt $D/ends_free.txt --base $D
  python3 -B $R/experiments/round41_stable_q1check.py $D/manifest.txt $D/ends_free.txt --base $D --negctl
  ;;
esac; done
