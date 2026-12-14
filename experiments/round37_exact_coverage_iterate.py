#!/usr/bin/env python3
"""Round 37, track exact: close a set of new start states under the closure's own rules (research/round-37-exact.md §2.3).
Round r processes the frontier (states absent from the closure signature and from earlier rounds) with the closure's flags at depth 1
(full BFS at cap L, end states, family test among the frontier's classes) and records their children (--budget2 1 --depth 2); children
absent from the closure signature and from all processed states form the next frontier.  Stops when the frontier is empty.
Reports per round (and every new child as a NEW line): states processed, T(2,.) end states (in D / outside D), frame coincidences outside D, family-test elements outside D.
Usage: python3 round37_exact_coverage_iterate.py OPEN SIG REF BWL L NODES [EXTRA_FLAGS...]
"""
import sys, subprocess, os, tempfile, re
OPEN, SIG, REF, BWL, L, NODES = sys.argv[1:7]; EXTRA = sys.argv[7:]
known = set()
for l in open(SIG):
    if l.startswith('C '):
        f = l.split(); known.add((f[2], f[f.index('dcoset2') + 1]))
tmp = tempfile.mkdtemp(); frontier = [l.strip() for l in open(NODES) if l.strip() and not l.startswith('#')]
done = set(); r = 0; tot = {'states': 0, 'Tin': 0, 'Tout': 0, 'coinc': 0, 'famout': 0, 'famesc': 0}
while frontier:
    r += 1; nf = os.path.join(tmp, f'r{r}.nodes'); sig = os.path.join(tmp, f'r{r}.sig')
    with open(nf, 'w') as fo: fo.write('\n'.join(frontier) + '\n')
    out = subprocess.run([OPEN, '--ref', REF, '--wl', '99', '--bwl', BWL, '--L', L, '--budget', '20000', '--budget2', '1', '--depth', '2',
                          '--nodes', nf, '--famtest', str(int(L) + 4), '100000', '--famtestmax', '20000', '--famshow', '100000', '--sig', sig] + EXTRA,
                         capture_output=True, text=True, timeout=3000).stdout
    m = re.search(r'reflection in D (\d+), OUTSIDE D (\d+)', out); tin, tout = int(m.group(1)), int(m.group(2))
    c = int(re.search(r'frame coincidences outside D (\d+)', out).group(1))
    fm = re.search(r'with g outside D (\d+): connected \(FAMESC\) (\d+)', out); fo_, fe = int(fm.group(1)), int(fm.group(2))
    for t in (x.split() for x in open(sig) if x.startswith('C ')):
        if int(t[t.index('node') + 1]) < len(frontier): done.add((t[2], t[t.index('dcoset2') + 1]))
    nxt = []
    for t in (x.split() for x in open(sig) if x.startswith('C ')):
        k = (t[2], t[t.index('dcoset2') + 1])
        if k in known or k in done: continue
        done.add(k); nxt.append(f'{t[2]},{t[3]},{t[t.index("coset") + 1]}')
    print(f'round {r}: frontier {len(frontier)}; T(2,.) end states in D {tin}, outside D {tout}; frame coincidences outside D {c}; '
          f'family-test triples with g outside D {fo_} (FAMESC {fe}); new children {len(nxt)}', flush=True)
    for x, v in (('states', len(frontier)), ('Tin', tin), ('Tout', tout), ('coinc', c), ('famout', fo_), ('famesc', fe)): tot[x] += v
    for x in nxt: print(f'  NEW {x}')
    frontier = nxt
print(f'# closed after {r} rounds: new states {tot["states"]}; T(2,.) end states in D {tot["Tin"]}, outside D {tot["Tout"]}; '
      f'frame coincidences outside D {tot["coinc"]}; family-test triples with g outside D {tot["famout"]} (FAMESC {tot["famesc"]})')
