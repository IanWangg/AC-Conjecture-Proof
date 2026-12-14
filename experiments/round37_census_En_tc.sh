#!/bin/bash
# Round 37, track census: E(n) = <x,y | x^n y x^(1-n) y, xyXYYYXYYYXyxyyy> over <x> with the own Felsch enumerator.
# Index 1 over <x> means E(n) is cyclic, hence trivial (E(n)^ab = 1).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round37_census_En_tc.sh TCBIN N1 N2 MAX'
TC=$1; N1=$2; N2=$3; MAX=$4
for n in $(seq $N1 $N2); do
  R=$(python3 -c "print('x'*$n+'y'+'X'*($n-1)+'y')")
  echo "E($n) 2n-1=$((2*n-1)): $($TC --felsch --quiet --max $MAX $R,xyXYYYXYYYXyxyyy x)"
done
