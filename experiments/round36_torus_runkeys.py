#!/usr/bin/env python3
"""Round 36, track torus: compare the torus families enumerated in each exact-mode run (lines "# exact torus family k: key K")
with the family keys of the two seed files of the class (SEEDKEY lines of the validation output).
Usage (in the run directory): python3 round36_torus_runkeys.py   [reads validation.txt and runs/run_*.txt]"""
import re, sys, glob
seed = {}
for ln in open('validation.txt'):
    if ln.startswith('SEEDKEY'):
        p = ln.split(); f = p[1].split('/')[-1]; cls = f.split('_')[0]
        seed.setdefault(cls, set()).add(p[2])
print("# Torus families enumerated in each run versus the keys of the class's two seed families (SEEDKEY lines of results/round36_torus_validation.txt):")
for fn in sorted(glob.glob('runs/run_*.txt')):
    tag = fn[len('runs/run_'):-4]; cls = tag.split('_')[0]
    keys = re.findall(r'^# exact torus family \d+: key (\S+),', open(fn).read(), re.M)
    m = re.search(r'enumerated (\d+) \(start word longer than every partner bound: (\d+)\).*re-entries into a known family skipped (\d+), spawns into a known family (\d+), torus-key coincidences outside D (\d+)', open(fn).read())
    extra = [k for k in keys if k not in seed.get(cls, set())]
    s = f"{tag}: torus families enumerated {len(keys)}"
    if m: s += f" (summary: {m.group(1)}; re-entries recognised {m.group(3)}, switches into known families {m.group(4)}, key coincidences outside D {m.group(5)})"
    if not keys and m:
        s += "; keys not printed (run made with the first build, before the per-family line was added; the same class is rerun or run at larger bounds with the key lines)"
    else:
        s += f"; keys = seed keys: {'yes' if not extra and len(keys) == len(seed.get(cls, ())) else 'NO ' + str(extra)}"
    print(s)
