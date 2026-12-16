#!/bin/bash
# Round 47 `stable` (research/round-47-stable.md): the commands behind sections 3 and 4.
#
#   bash experiments/round47_stable_runs.sh S FQW [twv|parity|all]
#
#   S   = absolute scratch directory; S/bin must hold resid39, exact37 and a5_40, built by
#         bash experiments/round45_stable_runs.sh S FQW build
#   FQW = checkout of Fagan-Qiu-Wang's public tables (untrusted data: read only by these scripts, with python3 -I)
#
# Every heavy job runs under nice and a 3 GB address-space limit; at most one at a time.
set -eu
S=$1
FQW=$2
WHAT=${3:-all}
E=$(cd "$(dirname "$0")" && pwd)
H="nice -n 10"

if [ "$WHAT" = twv ] || [ "$WHAT" = all ]; then
  # Section 3: the tw = V layer (one untwisted cell). V = 6 takes about 21 min.
  mkdir -p "$S/twv"
  cd "$S/twv"
  for V in 2 3 4 5 6; do
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round47_stable_twv.py $FQW $V v$V" > v$V.log 2>&1
    $H bash -c "ulimit -v 3000000; $S/bin/resid39 resid v$V.lt --out v$V.res" > v$V.resid.log 2>&1
    # (kind, freeness) tallies; rows without structure and residual > 0 go to openV.lt
    python3 -I -B "$E/round47_stable_twvjoin.py" v$V --open open$V.lt
    grep -c "tree=N" v$V.tab || true   # Theorem B: expected 0
  done
  # exact37 non-freeness certificates on the open rows, and the line checker
  for V in 3 4 5; do
    $H bash -c "ulimit -v 3000000; $S/bin/exact37 test open$V.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert open$V.nfcert" > open$V.exact.txt 2>&1
    python3 -B "$E/round37_stable_certcheck.py" open$V.nfcert || true
    # exact37 prints one line per input row; FLAGGED rows are the open ones
    python3 -I -B -c "
import sys
ex = [l for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
lt = [l for l in open(sys.argv[2]) if l.strip()]
assert len(ex) == len(lt)
open(sys.argv[3], 'w').writelines(lt[i] for i, l in enumerate(ex) if 'FLAG' in l)
" open$V.exact.txt open$V.lt flag$V.lt
  done
  # A5 homomorphism counts of the flagged rows (free value 16^V); done for V = 3, 4 only in Round 47
  for V in 3 4; do
    $H bash -c "ulimit -v 3000000; $S/bin/a5_40 a5 flag$V.lt --countonly 1 --tietze 1" > flag$V.a5 2>&1
  done
  # V = 6: partial run (Round 47 time budget), chunks of 2000 rows, 600 s cap per chunk
  mkdir -p ex6
  cd ex6
  split -l 2000 -d -a 2 ../open6.lt c
  for c in c00 c01; do
    $H bash -c "ulimit -v 3000000; timeout 600 $S/bin/exact37 test $c --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert $c.nfcert" > $c.exact.txt 2>&1 || true
    python3 -B "$E/round37_stable_certcheck.py" $c.nfcert || true
  done
fi

if [ "$WHAT" = parity ] || [ "$WHAT" = all ]; then
  # Section 4: Theorem C. Lemma 4.1 is asserted on every cell of every contractible row; E/O split for tw >= 1.
  mkdir -p "$S/par"
  cd "$S/par"
  for V in 1 2 3 4; do
    $H bash -c "ulimit -v 3000000; python3 -I -B $E/round47_stable_parity.py $FQW $V p$V" > p$V.log 2>&1
  done
  for V in 2 3 4; do
    $H bash -c "ulimit -v 3000000; $S/bin/resid39 resid p$V.E.lt --out p$V.E.res; $S/bin/resid39 resid p$V.O.lt --out p$V.O.res"
    # Theorem C predicts every E-row non-free; exact37 certificates are the independent check
    $H bash -c "ulimit -v 3000000; $S/bin/exact37 test p$V.E.lt --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert p$V.E.nfcert" > p$V.E.exact.txt 2>&1
    python3 -B "$E/round37_stable_certcheck.py" p$V.E.nfcert
  done
fi
