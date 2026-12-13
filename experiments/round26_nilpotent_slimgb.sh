#!/bin/bash
# Round 26 nilpotent: reduced Groebner basis of a component file (written by round26_nilpotent_gen.py)
# with Singular's slimgb, one core, <= 3 GB.
# usage: experiments/round26_nilpotent_slimgb.sh <component.sing> <out_gb.txt> <timeout_seconds> [slimgb|std]
# prints "SLIMGB size <n> dim <d> time <s>" and writes the basis (comma separated) to <out_gb.txt>
comp=$1; out=$2; to=$3; eng=${4:-slimgb}
cat > $out.sing <<EOS
< "$comp";
option(redSB);
int t0 = rtimer;
ideal G = $eng(I);
print("SLIMGB size " + string(size(G)) + " dim " + string(dim(G)) + " time " + string(rtimer-t0));
write(":w $out", G);
quit;
EOS
ulimit -v 3000000
timeout $to nice -n 10 Singular -q --no-warn $out.sing > $out.log 2>&1
echo "EXIT $?" >> $out.log
grep "SLIMGB" $out.log
