#!/bin/bash
# Round 44 `stable` (research/round-44-stable.md, section 3): analysis of the V = 6 all-twisted census parts completed
# this round (parts >= FIRSTNEW, default 20; Round 41 did parts 0-9 and Round 43 parts 10-19).  As Round 43's part
# q3an, but with the prover-failure fallback automated:
#   distinct classes; GAP for the lines that Tietze left undecided; non-freeness battery with certificates and the
#   independent certificate check (+ negative control); membership in B^3's cap-6 component (Round 39's certified (6, 7)
#   codes); for the others, a path at cap 7 to a residual-0 class (reach41), FREECERTs of the end classes, and for start
#   classes whose end class the prover does not certify, a second search with the move order Ninv,N,Tinv,T; the
#   manifest is checked by round41_stable_q1check.py (+ negative control) and the FREECERTs by round38_stable_freecheck.py.
#   bash round44_stable_q3an.sh S [FIRSTNEW]
S=$1; FIRSTNEW=${2:-20}
R=/home/user/ac-conjecture-proof
E=$R/experiments
H="nice -n 10"
cd "$S" || exit 1
D=q3v6/an44; mkdir -p $D
: > $D/parts.txt
for f in q3v6/tw_v6_p*of500q10.txt; do
  r=${f#q3v6/tw_v6_p}; r=${r%%of500q10.txt}
  [ "$r" -ge "$FIRSTNEW" ] && [ -e "${f%.txt}.done" ] && echo "$r $f" >> $D/parts.txt
done
sort -n $D/parts.txt -o $D/parts.txt
echo "parts analysed: $(wc -l < $D/parts.txt) ($(head -1 $D/parts.txt | cut -d' ' -f1)..$(tail -1 $D/parts.txt | cut -d' ' -f1))"
cat $(awk '{print $2}' $D/parts.txt) | sort -u -k4 > $D/union.txt
awk '$3=="T" {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' $D/union.txt > $D/T.lt
awk '$3=="U"' $D/union.txt > $D/U.txt
if [ -s $D/U.txt ]; then
  python3 -B $E/round40_stable_census_gap.py $D/U.txt $D/U.g && gap -q -o 2g $D/U.g < /dev/null > $D/U_gap.txt
  awk 'NR==FNR {if ($2=="TRIVIAL") ok[$1]=1; next} (FNR in ok) {s=$1" "$2; for(i=4;i<=NF;i++) s=s" "$i; print s}' $D/U_gap.txt $D/U.txt > $D/U_triv.lt
else : > $D/U_triv.lt; : > $D/U_gap.txt; fi
cat $D/T.lt $D/U_triv.lt > $D/all.lt
echo "lines: $(wc -l < $D/union.txt) (Tietze-contractible $(wc -l < $D/T.lt), undecided $(wc -l < $D/U.txt), GAP-trivial $(wc -l < $D/U_triv.lt)); classes $(wc -l < $D/all.lt)"
awk '{s=$3; for(i=4;i<=NF;i++) s=s" "$i; print s}' $D/all.lt | sort > $D/all.codes
# known before this round: Round 41's 1,233 and Round 43's 473 classes
( zcat $R/results/round41_stable_q3_v6.lt.gz; zcat $R/results/round43_stable_q3_v6_alltwisted.lt.gz ) | awk '{s=$3; for(i=4;i<=NF;i++) s=s" "$i; print s}' | sort -u > $D/known.codes
comm -23 $D/all.codes $D/known.codes > $D/new.codes
echo "known before: $(wc -l < $D/known.codes); found this round: $(wc -l < $D/all.codes), of them new: $(wc -l < $D/new.codes); total now $(cat $D/known.codes $D/all.codes | sort -u | wc -l)"
./resid39 resid $D/all.lt --out $D/all.res
$H bash -c "ulimit -v 3000000; ./exact37 test $D/all.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert $D/nonfree_cert.txt" > $D/bat.txt 2> $D/bat.err
python3 -B $E/round37_stable_certcheck.py $D/nonfree_cert.txt > $D/certcheck.txt
python3 -B $E/round37_stable_certcheck.py $D/nonfree_cert.txt --negctl > $D/certcheck_neg.txt
cat $D/certcheck.txt $D/certcheck_neg.txt
zcat $R/certificates/round39_stable_b3cap6_alltwisted_nonfree.txt.gz | sed 's/.* code=//; s/ *$//' | awk '$1==6' | sort > $D/r39.codes
comm -12 $D/all.codes $D/r39.codes > $D/inB3.codes; comm -23 $D/all.codes $D/r39.codes > $D/out.codes
echo "in B^3's cap-6 component: $(wc -l < $D/inB3.codes); outside: $(wc -l < $D/out.codes)"
# outside: paths at cap 7 to residual-0 classes; FREECERTs of the end classes
rm -rf $D/paths7 $D/paths7b; mkdir -p $D/paths7 $D/paths7b
awk '{print "7 6 " $0}' $D/out.codes > $D/out.lt
$H bash -c "ulimit -v 3000000; ./reach41 reach $D/out.lt 7 T,Tinv,N,Ninv --maxstates 300000 --out $D/out_reach7.out --pathdir $D/paths7" 2> $D/reach.err
awk '$4=="FOUND" {s=$6" "$7; for(i=9;i<=NF;i++) s=s" "$i; print s}' $D/out_reach7.out | sort -u > $D/ends.lt
python3 -B $E/round38_stable_freeproof.py $D/ends.lt --cert $D/ends_free.txt --budget 30 --quiet
# start classes whose end class has no FREECERT (or no path): second search with the move order Ninv,N,Tinv,T
python3 - "$D" <<'PYEOF'
import sys
D = sys.argv[1]
certs = set()
for l in open(D + "/ends_free.txt"):
    if l.startswith("FREECERT") and "code=" in l:
        certs.add(" ".join(l.split("code=", 1)[1].split()))
codes = open(D + "/out.codes").read().splitlines()
found = {}
for l in open(D + "/out_reach7.out"):
    f = l.split()
    if len(f) > 4 and f[3] == "FOUND":
        found[int(f[0])] = " ".join(f[8:])
bad = [i for i in range(len(codes)) if i not in found or found[i] not in certs]
open(D + "/redo.idx", "w").write("".join("%d\n" % i for i in bad))
open(D + "/redo.lt", "w").write("".join("7 6 %s\n" % codes[i] for i in bad))
print("start classes needing the second move order:", len(bad))
PYEOF
if [ -s $D/redo.lt ]; then
  $H bash -c "ulimit -v 3000000; ./reach41 reach $D/redo.lt 7 Ninv,N,Tinv,T --maxstates 300000 --out $D/redo.out --pathdir $D/paths7b" 2> $D/redo.err
  awk '$4=="FOUND" {s=$6" "$7; for(i=9;i<=NF;i++) s=s" "$i; print s}' $D/redo.out | sort -u > $D/redo_ends.lt
  python3 -B $E/round38_stable_freeproof.py $D/redo_ends.lt --cert $D/redo_free.txt --budget 30 --quiet
  cat $D/redo_free.txt >> $D/ends_free.txt
else : > $D/redo.out; fi
# manifest: one PATH line per outside class (first search, or the second one for the redo classes)
python3 - "$D" <<'PYEOF'
import sys, os
D = sys.argv[1]
codes = open(D + "/out.codes").read().splitlines()
def found(fn):
    out = {}
    if os.path.exists(fn):
        for l in open(fn):
            f = l.split()
            if len(f) > 4 and f[3] == "FOUND":
                out[int(f[0])] = ",".join(f[8:])
    return out
f1, f2 = found(D + "/out_reach7.out"), found(D + "/redo.out")
redo = [int(x) for x in open(D + "/redo.idx").read().split()]
lines, missing = [], []
for i, c in enumerate(codes):
    if i in redo:
        k = redo.index(i)
        if k in f2:
            lines.append("PATH path=paths7b/path_%d.txt end=%s code=%s" % (k, f2[k], c))
            continue
        if i not in f1:
            missing.append(i)
            continue
    if i in f1:
        lines.append("PATH path=paths7/path_%d.txt end=%s code=%s" % (i, f1[i], c))
    else:
        missing.append(i)
open(D + "/manifest.txt", "w").write("".join(l + "\n" for l in lines))
print("manifest lines:", len(lines), "outside classes without a path:", len(missing))
PYEOF
python3 -B $E/round41_stable_q1check.py $D/manifest.txt $D/ends_free.txt --base $D | tail -3
python3 -B $E/round41_stable_q1check.py $D/manifest.txt $D/ends_free.txt --base $D --negctl | tail -2
python3 -B $E/round38_stable_freecheck.py $D/ends_free.txt | tail -1
awk '$4=="FOUND" {print $5}' $D/out_reach7.out | sort -n | uniq -c > $D/pathlen.txt
