#!/bin/bash
# full SU(3) K-free pipeline for the NOSHAPE family questions (indices in nsQ.json = the lifted families of
# round42_kfree_nslift.py: a JSON list of {W, u, v}); run it in a work directory that contains nsQ.json.
# usage: round42_kfree_nsrun.sh [pts:i ...] i j k ...   ("pts:i" = only the small-K part for a family whose grid is done)
# environment: NS_GRID = "half-width boxes-per-side" of the grid rectangle (default "0.05 16"; Round 42 used "0.1 32"
#   for families 0 and 8), NS_RANKS = seed ranks tried in turn (default "0 1 2"; families 0 and 8 used "0").
E="$(cd "$(dirname "$0")" && pwd)"
NS_GRID="${NS_GRID:-0.05 16}"
NS_RANKS="${NS_RANKS:-0 1 2}"

small() {   # small-K part for family $1 with grid threshold $2
  i=$1; K0=$2
  rm -f pts_$i.jsonl perm_$i.txt permcheck_$i.txt fix_$i.log iv0_$i.txt
  python3 $E/round42_kfree_pointsolve.py nsQ.json $i $(seq -s, 2 $((K0-1))) 200 pts_$i.jsonl > pts_$i.log 2>&1
  python3 $E/round42_kfree_ivcheck.py pts_$i.jsonl > iv_$i.txt 2>&1
  if grep -q ' FAIL ' iv_$i.txt; then   # replace points rejected by the independent checker, then check again
    cp iv_$i.txt iv0_$i.txt; cp pts_$i.jsonl pts0_$i.jsonl   # keep the rejected records for audit
    python3 $E/round42_kfree_ptfix.py nsQ.json $i pts_$i.jsonl iv0_$i.txt 400 > fix_$i.log 2>&1
    python3 $E/round42_kfree_ivcheck.py pts_$i.jsonl > iv_$i.txt 2>&1
  fi
  miss=$( (grep 'NOT FOUND' pts_$i.log; grep 'NOT FOUND' fix_$i.log 2>/dev/null) | grep -o 'K=[0-9]*' | grep -o '[0-9]*' | sort -n | tr '\n' ' ')
  permK=""
  if [ -n "$miss" ]; then
    jobs=$(for K in $miss; do printf "%s:%s," $i $K; done | sed 's/,$//')
    python3 $E/round42_kfree_permsearch.py nsQ.json "$jobs" 8 perm_$i.g
    timeout 240 gap -q -o 2g perm_$i.g < /dev/null > perm_$i.txt 2>&1
    python3 $E/round36_coord_sepcheck.py perm_$i.txt > permcheck_$i.txt 2>&1
    permK=$(grep '^PERM' perm_$i.txt | awk '{print $2}' | sed 's/.*_K//' | tr '\n' ' ')
  fi
  echo "family $i: K0=$K0; SU(3) point certificates: $(wc -l < pts_$i.jsonl) (ivcheck: $(tail -n 1 iv_$i.txt)); no SU(3) point at K = ${miss:-none}; PERM found at K = ${permK:-none} (sepcheck: $(tail -n 1 permcheck_$i.txt 2>/dev/null))" >> summary.txt
}
for a in "$@"; do
  case $a in
    pts:*) i=${a#pts:}; K0=$(grep -o 'every K >= [0-9]*' pm_$i.txt | grep -o '[0-9]*$'); small $i $K0; continue;;
  esac
  i=$a
  [ -f found_$i.npy ] || python3 $E/round42_kfree_find.py nsQ.json $i 150 $((100+i)) found_$i.npy > find_$i.txt 2>&1
  K0=""
  for R in $NS_RANKS; do
    python3 $E/round42_kfree_nsseed.py found_$i.npy $i seeds_$i.json $R > seed_$i.txt 2>&1 || { echo "family $i: no seed of rank $R" >> summary.txt; break; }
    rm -f g_$i.json gr_$i.json pm_$i.txt
    python3 $E/round42_kfree_grid.py nsQ.json $i seeds_$i.json $NS_GRID g_$i.json > g_$i.log 2>&1
    if [ ! -f g_$i.json ]; then echo "family $i: grid (seed rank $R) failed ($(tail -n 1 g_$i.log))" >> summary.txt; continue; fi
    python3 $E/round42_kfree_repair.py g_$i.json gr_$i.json > gr_$i.log 2>&1
    python3 $E/round42_kfree_pmcheck.py gr_$i.json > pm_$i.txt 2>&1
    K0=$(grep -o 'every K >= [0-9]*' pm_$i.txt | grep -o '[0-9]*$')
    [ -n "$K0" ] && break
    echo "family $i: grid (seed rank $R) not certified ($(grep -E 'boxes|gluing' pm_$i.txt | tr '\n' ' '))" >> summary.txt
  done
  [ -z "$K0" ] && continue
  cp seed_$i.txt seedused_$i.txt
  small $i $K0
done
