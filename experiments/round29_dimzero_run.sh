#!/usr/bin/env bash
# Round 29 (dimzero): reproduce every computation of research/round-29-dimzero.md.
# Run from /home/user/ac-conjecture-proof/experiments.  Single-threaded; every heavy step is niced and
# memory-limited.  Scratch files go to $SCR (default: a fresh temporary directory).
set -e
SCR=${SCR:-$(mktemp -d)}
R=../results
run() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

# 1. engine self-tests (HSS facts: E_<^2 = -E_<, traces (1,-1,-1), fusion of L_b (x) L_b, L_b (x) L_c; associativity,
#    interchange, naturality on random morphisms)                                       (~6 s)
run python3 -B round29_dimzero_delannoy.py --test > $R/round29_dimzero_selftest.txt

# 2. independent second implementation (cell-by-cell Euler integration at numeric points) (~11 min)
run python3 -B round29_dimzero_check.py 120 > $R/round29_dimzero_check.txt

# 3. positive controls: objects 1 and 1+1                                                 (seconds)
for o in 1 11; do run python3 -B round29_dimzero_hopfsys.py $o $SCR/obj$o.sing 0,2,3; done
{ echo "# controls: objects 1 and 1+1"; for o in 1 11; do run Singular -q $SCR/obj$o.sing; done; } > $R/round29_dimzero_controls.txt

# 4. the decisive system: 1 + C(R) with lambda(1) = 0 (variable l31)                        (~5 s)
run python3 -B round29_dimzero_hopfsys.py 1R $SCR/obj1R.sing 0,2,3,5,7
sed 's/^ideal G = std(I);/I = I + ideal(l31);\nideal G = std(I);/' $SCR/obj1R.sing > $SCR/obj1R_bad.sing
{ echo "# 1+C(R), full Hopf system + lambda(1)=0 (variable l31), chars 0,2,3,5,7"; head -2 $SCR/obj1R.sing; run Singular -q $SCR/obj1R_bad.sing; } > $R/round29_dimzero_1R_lambda0.txt

# 5. the same over the integers (certificate for every characteristic)                     (~20 s)
python3 - "$SCR/obj1R.sing" "$SCR/obj1R_bad_Z.sing" <<'EOF'
import sys
src = open(sys.argv[1]).read()
head, rest = src.split('ring rc0', 1)
body = 'ring rc0' + rest.split('ring rc2')[0]
vars_ = body.split('),dp;')[0].split('= 0,(')[1]
ideal = body.split('ideal I = ', 1)[1].split(';\n')[0]
open(sys.argv[2], 'w').write(head + f"ring rz = integer,({vars_}),dp;\nideal I = {ideal};\nI = I + ideal(l31);\n"
    "ideal G = std(I);\nprint(\"INTEGER GB size\"); print(size(G));\nint ii; for (ii=1; ii<=size(G); ii++) "
    "{ if (deg(G[ii])==0) { print(\"CONSTANT IN GB:\"); print(G[ii]); } }\nquit;\n")
EOF
{ echo "# 1+C(R), full Hopf system + lambda(1)=0, Groebner basis over the INTEGERS"; run Singular -q $SCR/obj1R_bad_Z.sing; } > $R/round29_dimzero_1R_lambda0_Z.txt

# 6. stages: coalgebra (7 primes) and algebra (40 primes) classifications                    (~3 s)
run python3 -B round29_dimzero_stages.py 1R C $SCR/st1R_C.sing 0
run python3 -B round29_dimzero_stages.py 1R A $SCR/st1R_A.sing 0
{ echo "# coalgebra stage"; run Singular -q $SCR/st1R_C.sing; echo "# algebra stage"; run Singular -q $SCR/st1R_A.sing | grep -E "PRIME|number"; } > $R/round29_dimzero_1R_stages.txt

# 7. (optional, slow: >30 min, incomplete in Round 29) full classification split along coalgebra primes
# run python3 -B round29_dimzero_split.py 1R $SCR/split1R.sing 0 && run timeout 3000 Singular -q $SCR/split1R.sing

# 8. characteristic-p Rep(S_t), t transcendental: Round 28 partition solver with ring (p,t)
for o in V 1V; do
  python3 -B round28_deligne_partition.py $o $SCR/part_$o.sing > /dev/null
  for p in 2 3; do
    sed "s/ring rq = (0,t)/ring rq = ($p,t)/" $SCR/part_$o.sing | awk '/^ring rt = 0/{exit} {print} END{print "quit;"}' > $SCR/part_${o}_p$p.sing
  done
done
for f in V_p2 V_p3 1V_p2 1V_p3; do echo "== $f"; run timeout 600 Singular -q $SCR/part_$f.sing | grep -E -A1 "GB_IS_ONE|GB_SIZE"; done > $R/round29_dimzero_partition_charp.txt
echo "done; scratch in $SCR"
