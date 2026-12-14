#!/bin/bash
# Round 37, track exact: INFSTAB blocks of a round37_exact_open run (runs/inf_TAG.txt) -> decision, second check, explicit frozen paths.
# Run in a working directory WD (default .) with ./lowindex (experiments/round33_bridge4_lowindex.cpp) and ./open37d (experiments/round37_exact_open.cpp).
# usage: infstab_pipeline.sh TAG   (INFSTAB blocks runs/inf_TAG.txt -> decision, second check, frozen paths)
E=$(cd "$(dirname "$0")" && pwd)   # the experiments directory (computed before changing to WD)
cd "${WD:-.}"
TAG=$1; F=runs/inf_$TAG.txt
if [ ! -s $F ] || ! grep -q '^INFSTAB' $F; then echo "no INFSTAB blocks in $F"; exit 0; fi
python3 $E/round37_exact_infstab.py $F --writecls runs/${TAG}_infcls.txt
nice -n 10 bash -c "ulimit -v 3000000; timeout 900 ./lowindex 7 < runs/${TAG}_infcls.txt > runs/${TAG}_inf.lis"
python3 $E/round37_exact_infstab.py $F --lis runs/${TAG}_inf.lis --kmax 60 > runs/${TAG}_infstab_decide.txt
grep '^RESULT' runs/${TAG}_infstab_decide.txt
python3 $E/round37_exact_infstab_check.py $F runs/${TAG}_inf.lis 30 > runs/${TAG}_infcheck.txt; tail -1 runs/${TAG}_infcheck.txt
python3 $E/round37_exact_fpaths.py ./open37d runs/${TAG}_infstab_decide.txt > runs/${TAG}_fpaths.txt; grep -c CONNECTED runs/${TAG}_fpaths.txt; grep -v CONNECTED runs/${TAG}_fpaths.txt | head
