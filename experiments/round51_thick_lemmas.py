#!/usr/bin/env python3
"""Round 51 (track thick): consistency check of Lemma U and Lemma S (research/round-51-thick.md section 3) against
per-orbit Lemma D verdicts.  Independent of the C++ engines (own Whitehead automorphisms and level sets).

Lemma U: a minimal non-separable reading with a one-letter relator r_j = g (g occurring elsewhere) has a reducing dual
  Whitehead automorphism (delta = -1), so its diagrams are not doubly minimal.
Lemma S: if at some minimal representative a generator g occurs exactly twice, in two different relators, then the
  orbit has a minimal diagram with a Lemma D curve (slides of the other alpha-curves off beta_j over alpha_g are level
  moves ending at a member with r_j = g, then Lemma U).
So no doubly-minimal-only (D_FAIL) orbit may have a level-set member with a one-letter relator or with a generator
occurring exactly twice in two different relators.  This script computes the full Whitehead level set (all
length-preserving Whitehead automorphisms, no quotient by signed permutations) of each input orbit key and reports
the members satisfying the hypotheses.
Input lines: "KEY<TAB>VERDICT" (VERDICT = D_FAIL / D_OK / anything).  Output: per orbit the level-set size, the number
of members with a one-letter relator (U) and with a twice-in-two-relators generator (S); and a summary by verdict.
Usage: python3 -I -B round51_thick_lemmas.py < ORBITS.tsv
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
    rots = [w[i:] + w[:i] for i in range(len(w))]
    inv = ''.join(INV[c] for c in reversed(w))
    rots += [inv[i:] + inv[:i] for i in range(len(inv))]
    return min(rots)


def canon(R):
    return tuple(sorted(canon_cyc(w) for w in R))


def whitehead_auts():
    """(A, a): a a letter, A a set of letters with a, a^-1 not in A; x -> x a if x in A, x -> a^-1 x if x^-1 in A
    (both if both).  Inner automorphisms (A = all letters other than a, a^-1) are skipped."""
    auts = []
    for a in LET:
        others = [c for c in LET if c not in (a, INV[a])]
        for r in range(1, len(others) + 1):
            for A in itertools.combinations(others, r):
                if len(A) == len(others):
                    continue
                auts.append((a, set(A)))
    return auts


AUTS = whitehead_auts()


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


def level_set(R, cap=20000):
    L = sum(len(w) for w in R)
    start = canon(R)
    seen = {start}
    todo = [start]
    while todo:
        cur = todo.pop()
        for aut in AUTS:
            im = [apply(aut, w) for w in cur]
            if any(len(w) == 0 for w in im):
                continue
            l = sum(len(w) for w in im)
            if l < L:
                raise ValueError('not minimal: %s -> %s' % (','.join(cur), ','.join(im)))
            if l != L:
                continue
            c = canon(im)
            if c not in seen:
                seen.add(c)
                todo.append(c)
                if len(seen) > cap:
                    return seen, False
    return seen, True


def counts(w, g):
    return sum(1 for c in w if c.lower() == g)


def lemma_u(R):
    return any(len(w) == 1 and sum(counts(v, w.lower()) for v in R) > 1 for w in R)


def lemma_s(R):
    for g in 'xyz':
        occ = [counts(w, g) for w in R]
        if sum(occ) == 2 and max(occ) == 1:
            return True
    return False


def main():
    summ = {}
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        f = line.split('\t')
        key, verdict = f[0], (f[1] if len(f) > 1 else '-')
        try:
            LS, ok = level_set(key.split(','))
        except ValueError as e:
            print(key, verdict, 'ERROR', e)
            continue
        nu = sum(1 for R in LS if lemma_u(R))
        ns = sum(1 for R in LS if lemma_s(R))
        print(key, verdict, 'levelset', len(LS), '' if ok else '+', 'U', nu, 'S', ns, sep='\t')
        s = summ.setdefault(verdict, [0, 0, 0])
        s[0] += 1
        s[1] += (nu > 0)
        s[2] += (ns > 0)
    for v, s in sorted(summ.items()):
        print('# verdict %s: orbits %d, with a Lemma U member %d, with a Lemma S member %d' % (v, s[0], s[1], s[2]))


if __name__ == '__main__':
    main()
