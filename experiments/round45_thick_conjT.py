#!/usr/bin/env python3
"""Round 45 (track thick): unbiased census of thickenable balanced two-generator orbits of small length, and the
question whether each thickenable orbit of the trivial group reaches (x, y) without exceeding its own length.

Steps (all exact; external binaries are this repository's engines, compiled by the caller):
  1. enumerate every pair of cyclically reduced words (w1, w2), |w1| <= |w2|, |w1| + |w2| <= L, whose exponent-sum
     matrix has determinant +-1 (necessary for a presentation of the trivial group), up to rotation and inversion of
     each word;
  2. canonicalise with the Round 25 engine (--canon-stdin: Whitehead-minimal key of the Aut(F2)-orbit), deduplicate;
  3. test every orbit with round45_thick_test (--orbit-stdin; Theorem A of research/round-45-thick.md);
  4. for every thickenable orbit O with minimal length m >= 3: build the closed component of O in the Aut-quotient
     AC graph at cap m (engine defaults store = m + 2, prodcap = store + 10) and look up the trivial orbit (x, y);
  5. orbits whose component misses (x, y) are written out for a group-order check (GAP, optional: --gap).

Usage: python3 -I -B round45_thick_conjT.py R25BIN THICKBIN WORKDIR L OUT.json [--gap]
       python3 -I -B round45_thick_conjT.py --gap-only OUT.json      (redo step 5 on an existing output)
"""
import collections
import json
import os
import subprocess
import sys
import time

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def words(n):
    """all cyclically reduced words of length n (as strings)"""
    out = []

    def rec(w):
        if len(w) == n:
            if INV[w[-1]] != w[0]:
                out.append(w)
            return
        for c in 'xXyY':
            if w and INV[w[-1]] == c:
                continue
            rec(w + c)
    rec('')
    return out


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def canon_cyc(w):
    cands = []
    for v in (w, inv(w)):
        for i in range(len(v)):
            cands.append(v[i:] + v[:i])
    return min(cands)


def expsum(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def gap_check(keys):
    """group of each pair: GAP Size (coset enumeration, 60 s) and the indices of all subgroups of index <= 8
    (a subgroup of index > 1 proves the group non-trivial)."""
    res = {}
    for k in keys:
        w1, w2 = k.split(',')

        def g(w):
            return '*'.join({'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}[c] for c in w)
        prog = (f'F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;; G:=F/[{g(w1)},{g(w2)}];; '
                f'Print("LOWINDEX ", List(LowIndexSubgroupsFpGroup(G, 8), H->Index(G,H)), "\\n");; '
                f'Print("SIZE ", Size(G), "\\n");; QUIT;;')
        try:
            rg = subprocess.run(['gap', '-q', '-o', '2g'], input=prog, capture_output=True, text=True, timeout=60)
            out = rg.stdout
        except subprocess.TimeoutExpired as e:
            out = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nSIZE timeout'
        li = [l for l in out.splitlines() if l.startswith('LOWINDEX')]
        sz = [l for l in out.splitlines() if l.startswith('SIZE')]
        res[k] = {'low_index_subgroup_indices': li[0][9:].strip() if li else 'n/a',
                  'size': sz[0][5:].strip() if sz else 'n/a (coset enumeration failed)'}
    return res


def main():
    if sys.argv[1] == '--gap-only':          # re-check the non-reaching orbits of an existing OUT.json
        d = json.load(open(sys.argv[2]))
        d['gap_group_order_of_non_reaching'] = gap_check([k for k, m, _ in d['thickenable_not_reaching_xy']])
        json.dump(d, open(sys.argv[2], 'w'), indent=1)
        print(json.dumps(d['gap_group_order_of_non_reaching'], indent=1))
        return
    r25, thick, work, L, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    use_gap = '--gap' in sys.argv
    os.makedirs(work, exist_ok=True)
    t0 = time.time()
    cyc = {}
    for n in range(1, L):
        cyc[n] = sorted(set(canon_cyc(w) for w in words(n)))
    pairs = []
    for n1 in range(1, L):
        for n2 in range(n1, L - n1 + 1):
            for a in cyc[n1]:
                ea = expsum(a)
                for b in cyc[n2]:
                    if n1 == n2 and b < a:
                        continue
                    eb = expsum(b)
                    if abs(ea[0] * eb[1] - ea[1] * eb[0]) == 1:
                        pairs.append(a + ',' + b)
    r = subprocess.run([r25, '--canon-stdin'], input='\n'.join(pairs) + '\n', capture_output=True, text=True)
    keys = {}
    overflow = 0
    for line in r.stdout.splitlines():
        f = line.split()
        if f[0] == 'OVERFLOW':
            overflow += 1
            continue
        keys[f[1] + ',' + f[2]] = int(f[0])
    klist = sorted(keys, key=lambda k: (keys[k], k))
    r = subprocess.run([thick, '--orbit-stdin'], input=''.join(f'{i} {k}\n' for i, k in enumerate(klist)),
                       capture_output=True, text=True)
    pos = []
    stages = collections.Counter()
    for line in r.stdout.splitlines():
        f = line.split()
        st = f[f.index('beststage') + 1]
        stages[st] += 1
        if st == 'THICKENABLE':
            pos.append(klist[int(f[0])])
    lk = os.path.join(work, 'xy.lookup')
    with open(lk, 'w') as fh:
        fh.write('x,y\n')
    reach, miss = [], []
    for k in pos:
        m = keys[k]
        if m < 3:
            reach.append([k, m, 'trivial orbit'])
            continue
        ck = os.path.join(work, 'c.ckpt')
        r = subprocess.run([r25, '--source', k, '--cap', str(m), '--ref', 'none', '--maxorbits', '30000000',
                            '--timelimit', '120', '--save', ck], capture_output=True, text=True)
        st = [l for l in r.stdout.splitlines() if l.startswith('orbits stored')]
        r2 = subprocess.run([r25, '--load', ck, '--lookup', lk], capture_output=True, text=True)
        found = any(l.startswith('LOOKUP x,y FOUND') for l in r2.stdout.splitlines())
        (reach if found else miss).append([k, m, st[0] if st else ''])
        os.remove(ck)
    gap = gap_check([k for k, m, _ in miss]) if use_gap else {}
    res = {'L': L, 'pairs_enumerated_det_pm1': len(pairs), 'orbits': len(keys), 'canon_overflow': overflow,
           'orbits_by_minlen': dict(sorted(collections.Counter(keys.values()).items())),
           'stages': dict(stages), 'thickenable_orbits': len(pos),
           'thickenable_reach_xy_at_own_length': len(reach), 'thickenable_not_reaching_xy': miss,
           'gap_group_order_of_non_reaching': gap, 'thickenable_list': [[k, keys[k]] for k in pos],
           'seconds': round(time.time() - t0, 1)}
    json.dump(res, open(out, 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ('thickenable_list',)}, indent=1))


if __name__ == '__main__':
    main()
