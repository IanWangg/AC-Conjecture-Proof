#!/usr/bin/env bash
# Extend a higher-voltage census, retaining classes already checked twice.
set -euo pipefail
scratch=${1:?supply a checkpoint directory}
depth=${2:-3}
profile=3
family=order32
central=(--central-prefix "$depth" --fine-sectors)
case "$depth" in
  2) record=nine_central ;;
  3) record=nine_central3 ;;
  4) record=nine_four; profile=4; family=mod4; central=() ;;
  *) echo 'Choose 2 or 3 for order 32, or 4 for four initial mod-4 positions.' >&2; exit 2 ;;
esac
mkdir -p "$scratch"
scratch=$(cd "$scratch" && pwd)
base=results/round23_ac_disproof_
folder="$scratch/$family-$depth"
mkdir -p "$folder"
python3 - "$base" "$record" "$folder/pending.json" <<'PY'
import json,sys
from pathlib import Path
base,record,path=sys.argv[1:]
whole={w for w,v in json.loads(Path(base+'nine_mod4.json').read_text()).items() if v=='+'}
done=json.loads(Path(base+record+'.json').read_text())
assert done.keys()<=whole
Path(path).write_text(json.dumps({s:'+' for s in sorted(whole-done.keys())},separators=(',',':'))+'\n')
PY
for how in primary independent;do
  python3 experiments/round21_memory_guard.py 48 python3 -B \
    experiments/round23_ac_disproof_lifts.py "$folder/pending.json" "$scratch" "$profile" \
    "${central[@]}" --sectors --workers 1 --mode "$how" --accept-witnesses \
    > "$folder/new-$how.json"
  python3 - "$base$record.json" "$folder" "$how" <<'PY'
from pathlib import Path
import json,sys
prior,directory,how=sys.argv[1:];folder=Path(directory)
read=lambda p:json.loads(Path(p).read_text())
old=read(prior);new=read(folder/f'new-{how}.json')
assert old.keys().isdisjoint(new) and new.keys()==read(folder/'pending.json').keys()
dest=folder/f'full-{how}.json';tmp=dest.with_suffix('.tmp')
tmp.write_text(json.dumps(old|new,sort_keys=True,separators=(',',':'))+'\n')
tmp.replace(dest)
PY
done
diff -u "$folder/full-primary.json" "$folder/full-independent.json"
