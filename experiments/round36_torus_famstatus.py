#!/usr/bin/env python3
"""Round 36, track torus: status of every distinct FAMOPEN case, per class group: Round 35 case, or new case SEPARATED (GAP output
sep/gap_NAME.out for case file sep/cases_NAME.g, re-checked by round33_e977_permcheck.py), "no separation" in the GAP target list, or
not processed.  Usage (in the run directory with runs/, sep/, regr/): python3 round36_torus_famstatus.py"""
# Round 36 torus: status of every distinct FAMOPEN case per class group (old = Round 35 case; new: SEPARATED by GAP + permcheck,
# 'no separation' in the GAP target list, or not processed).
import re, glob, subprocess, sys
R35 = '/home/user/ac-conjecture-proof/results/round35_closure_famsep.txt'
PERM = '/home/user/ac-conjecture-proof/experiments/round33_e977_permcheck.py'
def inv(w): return w[::-1].swapcase()
def canon(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c) if c else ''
def key(W, u, v): return (canon(W),) + tuple(sorted((canon(u), canon(v))))
old = {}
sect = ''
for ln in open(R35):
    if ln.startswith('## '): sect = ln.strip()[3:]
    p = ln.split()
    if ln.startswith('FAMOPEN') and len(p) >= 11 and p[1] == 'W':
        old.setdefault(key(p[2], p[8], p[10]), sect)
# new-case statuses from GAP outputs (+ permcheck)
status = {}
for g in sorted(glob.glob('sep/gap_*.out')):
    name = g[len('sep/gap_'):-4]
    cf = f'sep/cases_{name}.g'
    rows = re.findall(r'\["([^"]+)", "([^"]+)", "([^"]+)", "([^"]+)"\]', open(cf).read())
    n2k = {r[0]: key(r[1], r[2], r[3]) for r in rows}
    out = open(g).read()
    sepn = re.findall(r'^(\S+): SEPARATED', out, re.M)   # permcheck on the cases with a SEPARATED block (partial runs)
    byname = {r[0]: r for r in rows}
    tmpf = 'sep/.permcheck_tmp.g'
    open(tmpf, 'w').write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % byname[n] for n in sepn) + '\n];;\n')
    perm = subprocess.run(['python3', PERM, g, tmpf], capture_output=True, text=True).stdout if sepn else ''
    ok = set(re.findall(r'^(\S+): .*separated: True', perm, re.M))
    for m in re.finditer(r'^(\S+): SEPARATED by (\S+)', out, re.M):
        nm, grp = m.group(1), m.group(2)
        st = f'separated by {grp}' + ('' if nm in ok else ' (PERMCHECK FAILED)')
        if nm in n2k: status[n2k[nm]] = st
    for m in re.finditer(r'^(\S+): no separation in the target list', out, re.M):
        if m.group(1) in n2k: status.setdefault(n2k[m.group(1)], 'no separation in the GAP target list (open)')
groups = [('U18a bwl 20 (L 26, 28, 30)', ['u18a_b20_L26', 'u18a_b20_L28', 'u18a_b20_L30']),
          ('U18a bwl 22 (L 26, 28)', ['u18a_b22_L26', 'u18a_b22_L28']),
          ('V20b (bwl 22 L 26, 28; bwl 24 L 26)', ['v20b_b22_L26', 'v20b_b22_L28', 'v20b_b24_L26']),
          ('F3 (bwl 18 L 26, 28; bwl 20 L 26)', ['f3_b18_L26', 'f3_b18_L28', 'f3_b20_L26']),
          ('V22 depth 20 (regression run, exact mode)', ['../regr/regrZ_v22_36x']),
          ('V20c', sorted(t[len('runs/run_'):-4] for t in glob.glob('runs/run_v20c_*.txt'))),
          ('V22', sorted(t[len('runs/run_'):-4] for t in glob.glob('runs/run_v22_*.txt'))),
          ('V20a', sorted(t[len('runs/run_'):-4] for t in glob.glob('runs/run_v20a_*.txt')))]
allnew = []
for lab, tags in groups:
    seen = {}
    for t in tags:
        fn = f'runs/run_{t}.txt' if not t.startswith('../') else t[3:] + '.txt'
        try: lines = open(fn).read().splitlines()
        except OSError: continue
        for ln in lines:
            if ln.startswith('FAMOPEN'):
                p = ln.split(); k = key(p[2], p[8], p[10])
                seen.setdefault(k, (p[2], p[8], p[10], t))
    if not seen: continue
    o = [k for k in seen if k in old]; n = [k for k in seen if k not in old]
    from collections import Counter
    c = Counter(status.get(k, 'not processed (time)') for k in n)
    grp = Counter(st.split('by ')[1] for st in c.elements() if st.startswith('separated by'))
    osect = Counter(old[k] for k in o)
    print(f'{lab}: distinct FAMOPEN {len(seen)}; Round 35 cases {len(o)} ({dict(osect)}); new {len(n)}: ' + ', '.join(f'{v} {k}' for k, v in c.most_common()))
    if grp: print('   separating groups: ' + ', '.join(f'{g} {v}' for g, v in grp.most_common()))
    for k in n:
        st = status.get(k, 'not processed (time)')
        if not st.startswith('separated'):
            allnew.append((lab, st, seen[k]))
print()
print(f'# New FAMOPEN cases not separated in Round 36 (W, u, v, run): {len(allnew)}')
for lab, st, (W, u, v, t) in allnew:
    print(f'UNDECIDED [{lab}] {st}: W {W} u {u} v {v} (run {t})')
