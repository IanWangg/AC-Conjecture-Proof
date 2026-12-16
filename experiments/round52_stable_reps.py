# Round 52 `stable` (research/round-52-stable.md, section 2.2): one representative (least V, then first in the list) of
# every T-component of a class list that has no member already known to be in Q_S5, for sampling the classes that
# Round 51 did not decide.
#   python3 -I round52_stable_reps.py SORTEDLT TCOMP DONE_LT DONE_QFIX OUTLT OUTIDX
# SORTEDLT: "tw V code" lines (Round 51 r107c12.sorted.lt); TCOMP: graph52 output "i comp"; DONE_LT / DONE_QFIX:
# classes and qfix51 lines of the classes already decided; OUTLT / OUTIDX: the representatives and their indices.
import sys, collections
lt, tc, dlt, dq, outlt, outidx = sys.argv[1:7]
L = open(lt).read().split('\n'); L = [l for l in L if l.strip()]
key = [' '.join(l.split()[2:]) for l in L]
pos = {k: i for i, k in enumerate(key)}
comp = {}
for l in open(tc):
    i, c = map(int, l.split()); comp[i] = c
D = [l for l in open(dlt).read().split('\n') if l.strip()]
Q = [l for l in open(dq).read().split('\n') if l.strip() and not l.startswith('action')]
done = {}
for l, q in zip(D, Q):
    i = pos[' '.join(l.split()[2:])]
    s = [t for t in q.split() if t.startswith('QS5=')][0]
    done[i] = s
dcomp = collections.defaultdict(set)
for i, s in done.items(): dcomp[comp[i]].add(s)
print('decided classes', len(done), 'verdicts', collections.Counter(done.values()), 'components touched', len(dcomp))
members = collections.defaultdict(list)
for i in range(len(L)): members[comp[i]].append(i)
reps = []
for c, ms in members.items():
    if c in dcomp and 'QS5=1' in dcomp[c]: continue
    r = min(ms, key=lambda i: (int(L[i].split()[1]), i))
    reps.append(r)
reps.sort(key=lambda i: (int(L[i].split()[0]), int(L[i].split()[1]), i))
cnt = collections.Counter((int(L[i].split()[0])) for i in reps)
print('components', len(members), 'undecided components', len(reps), 'by tw', sorted(cnt.items()))
with open(outlt, 'w') as f:
    for i in reps: f.write(L[i] + '\n')
with open(outidx, 'w') as f:
    for i in reps: f.write('%d\n' % i)
