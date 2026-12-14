#!/usr/bin/env python3
"""Round 37, track exact: coverage test of a closure's frozen BFS balls (research/round-37-exact.md §2.3).
For a random sample of components (C lines: class W, start word s, frame D-coset, double coset) of a closure signature file:
  1. OPEN --famnew W,s,L,L+EXTRA,BWL,CLASSES: partners of length <= L that the cap-L ball misses, and how many of them are
     non-torus of WL <= BWL (these would be re-frozen into nodes);
  2. for every component with such partners: OPEN --ref REF --wl 99 --bwl BWL --L L+EXTRA --budget 3000000 --budget2 1 --depth 2
     --node W,s,FRAME --sig TMP, i.e. the node reprocessed with cap L+EXTRA and its children recorded (class, double coset) without
     being explored; every child state is looked up among the C lines of the closure's signature.
A child state that is missing would be a state the closure lacks because of its BFS cap.
Usage: python3 round37_exact_coverage.py OPEN SIG REF L EXTRA BWL NSAMPLE SEED [SKIPSEED SKIPN]
"""
import sys, random, subprocess, os, tempfile
OPEN, SIG, REF = sys.argv[1], sys.argv[2], sys.argv[3]
L, EXTRA, BWL, N, SEED = map(int, sys.argv[4:9])
C = [l.split() for l in open(SIG) if l.startswith('C ')]
skip = set()
if len(sys.argv) > 10:
    random.seed(int(sys.argv[9])); skip = {tuple(c[2:4]) for c in random.sample(C, int(sys.argv[10]))}
known = {(c[2], c[c.index('dcoset2') + 1]) for c in C}
tmp = tempfile.mkdtemp()
clsf = os.path.join(tmp, 'classes.txt')
with open(clsf, 'w') as f:
    for w in sorted({c[2] for c in C}): f.write(w + '\n')
random.seed(SEED)
pool = [c for c in C if tuple(c[2:4]) not in skip]
sample = random.sample(pool, N)
nmiss = nnode = nstates = nnew = 0
for c in sample:
    W, s, frame = c[2], c[3], c[c.index('coset') + 1]
    out = subprocess.run([OPEN, '--famnew', f'{W},{s},{L},{L + EXTRA},{BWL},{clsf}'], capture_output=True, text=True, timeout=600).stdout
    k = int(out.split('non-torus of WL <= ')[1].split()[1].rstrip(','))
    m = int(out.split('missed by the cap-L0 ball ')[1].split()[0])
    if m: nmiss += 1
    if k == 0: continue
    nnode += 1
    sig = os.path.join(tmp, 'node.sig')
    subprocess.run([OPEN, '--ref', REF, '--wl', '99', '--bwl', str(BWL), '--L', str(L + EXTRA), '--budget', '3000000', '--budget2', '1',
                    '--depth', '2', '--node', f'{W},{s},{frame}', '--sig', sig], capture_output=True, text=True, timeout=1200)
    S = {(t[2], t[t.index('dcoset2') + 1]) for t in (l.split() for l in open(sig) if l.startswith('C '))}
    new = S - known; nstates += len(S); nnew += len(new)
    print(f'NODE W {W} s {s} frame {frame}: missed partners {m}, of them non-torus WL <= {BWL}: {k}; states at cap {L + EXTRA}: {len(S)}, not in the closure: {len(new)}', ''.join(f' {x[0]}|{x[1]}' for x in sorted(new)[:5]), flush=True)
print(f'# sample {N} components (seed {SEED}): with missed partners {nmiss}; with missed non-torus partners of WL <= {BWL}: {nnode}; '
      f'their states at cap {L + EXTRA}: {nstates}, not in the closure signature: {nnew}')
