#!/usr/bin/env python3
"""Round 52 (track thick): occurrence shapes of the Whitehead level sets of D_FAIL / D_OK orbits
(research/round-52-thick.md section 3).  Written for this round; own Whitehead automorphisms and level sets (the same
conventions as experiments/round51_thick_lemmas.py, re-implemented).

For every input orbit key the full Whitehead level set is computed (all length-preserving Whitehead automorphisms;
no quotient by signed permutations).  Per member R the script records
  * U  : a one-letter relator (Lemma U),
  * S  : a generator occurring exactly twice, in two different relators (Lemma S),
  * S2 : a relator of length 2 (the dual Lemma S configuration of section 3),
  * T  : for every generator occurring exactly three times, its shape: the per-relator counts (3 | 2+1 | 1+1+1), the
         exponent signs, and for 2+1 / 3 whether two occurrences are cyclically adjacent in their relator,
  * L  : a FORCED LOOP (Lemma T): some generator whose occurrences admit no cyclic order without two consecutive
         points on one beta_j with opposite signs (then every diagram with reading R has a beta-wave),
  * the minimum relator length and the minimum occurrence count.
Per orbit it prints one line (key, verdict, level-set size, flags of the members); the summary tabulates, by verdict,
how many orbits have SOME member with each feature.  A feature that never occurs in a D_FAIL orbit is a candidate for a
D3 criterion (to be proved separately); a feature that does occur in a D_FAIL orbit cannot be one.

Usage: python3 -I -B round52_thick_shapes.py [--cap N] < ORBITS.tsv   (lines KEY<TAB>VERDICT[<TAB>...])
"""
import itertools
import sys

LET = 'xXyYzZ'
INV = {c: c.swapcase() for c in 'xyzXYZ'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    s = ''.join(out)
    while len(s) >= 2 and s[0] == INV[s[-1]]:
        s = s[1:-1]
    return s


def canon_cyc(w):
    inv = ''.join(INV[c] for c in reversed(w))
    return min([w[i:] + w[:i] for i in range(len(w))] + [inv[i:] + inv[:i] for i in range(len(inv))])


def canon(R):
    return tuple(sorted(canon_cyc(w) for w in R))


AUTS = []
for a in LET:
    others = [c for c in LET if c not in (a, INV[a])]
    for r in range(1, len(others)):
        for A in itertools.combinations(others, r):
            AUTS.append((a, set(A)))


def apply(aut, w):
    a, A = aut
    out = []
    for c in w:
        if c in (a, INV[a]):
            out.append(c)
            continue
        s = c
        if c in A:
            s = s + a
        if INV[c] in A:
            s = INV[a] + s
        out.append(s)
    return red(''.join(out))


def level_set(R, cap):
    L = sum(len(w) for w in R)
    start = canon(R)
    seen, todo = {start}, [start]
    while todo:
        cur = todo.pop()
        for aut in AUTS:
            im = [apply(aut, w) for w in cur]
            if any(not w for w in im):
                continue
            l = sum(len(w) for w in im)
            if l < L:
                raise ValueError('not minimal')
            if l == L:
                c = canon(im)
                if c not in seen:
                    seen.add(c)
                    todo.append(c)
                    if len(seen) > cap:
                        return seen, False
    return seen, True


def forced_loop(labels):
    """labels: list of (relator index, sign) of the points of alpha_g, i.e. of the occurrences of g^{+-1} in R.
    True iff EVERY cyclic order of these points has two cyclically consecutive points on the same beta_j with
    opposite signs (Lemma T: such a pair bounds an essential alpha-arc of the beta-cut sphere with both ends on one
    side of beta_j, a beta-wave).  Exact search: dynamic programming over the remaining colour counts."""
    k = len(labels)
    if k < 2:
        return False
    cols = sorted(set(labels))
    cnt = [labels.count(c) for c in cols]
    ok = [[not (a[0] == b[0] and a[1] != b[1]) for b in cols] for a in cols]
    from functools import lru_cache
    for f in range(len(cols)):
        start = list(cnt)
        start[f] -= 1

        @lru_cache(maxsize=None)
        def go(rem, last):
            if sum(rem) == 0:
                return ok[last][f]
            for c in range(len(cols)):
                if rem[c] and ok[last][c]:
                    r2 = list(rem)
                    r2[c] -= 1
                    if go(tuple(r2), c):
                        return True
            return False
        if go(tuple(start), f):
            return False
    return True


def features(R):
    f = set()
    for g in 'xyz':
        labels = [(j, c == g) for j, w in enumerate(R) for c in w if c.lower() == g]
        if forced_loop(labels):
            f.add('L')
            f.add('L:k=%d' % len(labels))
    occ = {g: [sum(1 for c in w if c.lower() == g) for w in R] for g in 'xyz'}
    if any(len(w) == 1 for w in R):
        f.add('U')
    for g in 'xyz':
        if sum(occ[g]) == 2 and max(occ[g]) == 1:
            f.add('S')
    if any(len(w) == 2 for w in R):
        f.add('S2')
    for g in 'xyz':
        if sum(occ[g]) != 3:
            continue
        cnt = tuple(sorted((c for c in occ[g] if c), reverse=True))
        shape = '+'.join(map(str, cnt))
        f.add('T:' + shape)
        if shape == '2+1':
            # the pair in r_j: gg (adjacent), g..g (separated, same sign), g..G (separated, opposite signs);
            # the single letter in r_k: same sign as the pair's first letter or not (for g..G: '-')
            for w in R:
                ls = [c for c in w if c.lower() == g]
                if len(ls) == 2:
                    n = len(w)
                    adj = any(w[i].lower() == g and w[(i + 1) % n].lower() == g for i in range(n))
                    pair = 'gg' if adj else ('g.g' if ls[0] == ls[1] else 'g.G')
                    pe = ls[0]
                if len(ls) == 1:
                    single = ls[0]
            rel = '-' if pair == 'g.G' else ('same' if single == pe else 'opp')
            f.add('T:2+1:' + pair + ':' + rel)
        elif shape == '1+1+1':
            sg = [c for w in R for c in w if c.lower() == g]
            f.add('T:1+1+1:' + ('same' if len(set(sg)) == 1 else 'mixed'))
        else:
            w = [w for w in R if sum(1 for c in w if c.lower() == g) == 3][0]
            ls = [c for c in w if c.lower() == g]
            f.add('T:3:' + ''.join('g' if c == ls[0] else 'G' for c in ls))
    f.add('minrel=%d' % min(len(w) for w in R))
    f.add('minocc=%d' % min(sum(o) for o in occ.values()))
    return f


def main():
    cap = 20000
    if '--cap' in sys.argv:
        cap = int(sys.argv[sys.argv.index('--cap') + 1])
    tab = {}
    nverd = {}
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        p = line.split('\t')
        key, verd = p[0], (p[1] if len(p) > 1 else '-')
        try:
            LS, ok = level_set(key.split(','), cap)
        except ValueError:
            print(key, verd, 'NOT_MINIMAL', sep='\t')
            continue
        fs = set()
        for R in LS:
            fs |= features(R)
        # orbit-level minima: max over members of the minimum relator length etc. are not needed; keep the union
        print(key, verd, len(LS), '' if ok else '+', ' '.join(sorted(fs)), sep='\t')
        nverd[verd] = nverd.get(verd, 0) + 1
        for x in fs:
            tab.setdefault(x, {}).setdefault(verd, 0)
            tab[x][verd] += 1
    verds = sorted(nverd)
    print('# orbits by verdict: ' + ', '.join('%s %d' % (v, nverd[v]) for v in verds))
    print('# feature (some level-set member has it)\t' + '\t'.join(verds))
    for x in sorted(tab):
        print('# %s\t%s' % (x, '\t'.join(str(tab[x].get(v, 0)) for v in verds)))


if __name__ == '__main__':
    main()
