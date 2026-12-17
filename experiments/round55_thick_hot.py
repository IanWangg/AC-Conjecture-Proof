#!/usr/bin/env python3
"""round55_thick_hot.py -- Round 55, track thick.  Written for this round.

Lemma H (research/round-55-thick.md section 1; proved modulo Homma-Ochiai-Takahashi): let D be a doubly minimal (DM)
genus-3 Heegaard diagram whose reading R has a relator r1 = a b of length 2 in two different generators, both of
which also occur in the other relators, and |R| > 4.  Let P1 = {a, b^-1}, P2 = {b, a^-1} be the end-vertex pairs of
the two edges of r1 in the Whitehead graph Wh(R) (edge {u, v^-1} for every cyclically consecutive pair u v).
If D is a diagram of S^3, then Wh(R) - P1 or Wh(R) - P2 is disconnected.
Contrapositive (Criterion H): a DM diagram whose reading has both Wh(R) - P1 and Wh(R) - P2 connected is not a
diagram of S^3.
Corollary H' (proved modulo HOT and Round 54's Lemma S'): if R is Whitehead-minimal with connected Wh(R), D is a
diagram of S^3 with reading R, and phi is a level Whitehead automorphism with phi(r1) = r1 (cyclically, up to
inversion) such that Wh(phi(R)) - P1 and Wh(phi(R)) - P2 are both connected (and the two generators of r1 still occur
in the other relators of phi(R)), then the alpha-handle slide of D realising phi (Lemma S') gives a NON-DM diagram.

Input: dm52 --dtest --list files (column 2 = reading, column 4 = verdict; DUALMIN = DM diagram), or plain keys
(one reading per line, option --keys).  Readings are deduplicated.
Output per DM reading with a length-2 relator in two generators:
  reading  r1  cutP1(yes/no)  cutP2(yes/no)  [level moves fixing r1: total / both-connected]  list of such moves
Summary at the end.
Usage: python3 -I -B round55_thick_hot.py [--keys] FILE [FILE ...]
"""
import sys
from itertools import product

LET = 'xXyYzZ'


def inv(w):
    return w[::-1].swapcase()


def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == w[j - 1].swapcase():
        i += 1
        j -= 1
    return w[i:j]


def canon_cyc(w):
    """canonical form of a cyclic word up to rotation and inversion"""
    w = cyc(w)
    if not w:
        return w
    cands = []
    for u in (w, inv(w)):
        for i in range(len(u)):
            cands.append(u[i:] + u[:i])
    return min(cands)


def edges(R):
    E = []
    for r in R:
        n = len(r)
        for i in range(n):
            E.append((r[i], r[(i + 1) % n].swapcase()))
    return E


def connected_without(E, removed):
    verts = [v for v in LET if v not in removed]
    adj = {v: set() for v in verts}
    for u, v in E:
        if u in adj and v in adj and u != v:
            adj[u].add(v)
            adj[v].add(u)
    # vertices that occur at all (every generator occurs, so all six are vertices of Wh(R))
    seen = {verts[0]}
    st = [verts[0]]
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                st.append(v)
    return len(seen) == len(verts)


def whitehead_autos():
    """all Whitehead automorphisms (A, a), a in A, a^-1 not in A, given as images of x, y, z"""
    out = []
    for a in LET:
        others = [c for c in LET if c.lower() != a.lower()]
        for bits in product([0, 1], repeat=4):
            A = {a} | {c for c, b in zip(others, bits) if b}
            img = {}
            for g in 'xyz':
                if g == a.lower():
                    img[g] = g
                    continue
                pre = inv(a) if g.upper() in A else ''
                post = a if g in A else ''
                img[g] = pre + g + post
            name = '%s:%s' % (a, ''.join(sorted(A - {a})))
            out.append((name, img))
    return out


def apply(img, w):
    s = []
    for c in w:
        s.append(img[c] if c.islower() else inv(img[c.lower()]))
    return cyc(''.join(s))


AUTOS = whitehead_autos()


def pairs_of(r1):
    a, b = r1[0], r1[1]
    return (a, b.swapcase()), (b, a.swapcase())


def analyse(R):
    """returns None if R has no admissible length-2 relator, else a list of per-relator results"""
    res = []
    for k, r in enumerate(R):
        if len(r) != 2 or r[0].lower() == r[1].lower():
            continue
        others = ''.join(R[j] for j in range(3) if j != k).lower()
        gens = (r[0].lower(), r[1].lower())
        if not all(g in others for g in gens):
            res.append((k, r, 'gen-once', None, None, []))
            continue
        P1, P2 = pairs_of(r)
        E = edges(R)
        c1 = connected_without(E, P1)
        c2 = connected_without(E, P2)
        moves = []
        L = sum(map(len, R))
        cr = canon_cyc(r)
        for name, img in AUTOS:
            S = [apply(img, w) for w in R]
            if sum(map(len, S)) != L:
                continue
            if canon_cyc(S[k]) != cr:
                continue
            if all(canon_cyc(S[j]) == canon_cyc(R[j]) for j in range(3)):
                continue        # inner / trivial on R
            oth = ''.join(S[j] for j in range(3) if j != k).lower()
            if not all(g in oth for g in gens):
                moves.append((name, 'gen-once', S))
                continue
            Q1, Q2 = pairs_of(S[k])
            E2 = edges(S)
            d1 = connected_without(E2, Q1)
            d2 = connected_without(E2, Q2)
            moves.append((name, 'both-connected' if (d1 and d2) else 'cut', S))
        res.append((k, r, 'ok', c1, c2, moves))
    return res


def main():
    args = sys.argv[1:]
    keys = False
    if args and args[0] == '--keys':
        keys = True
        args = args[1:]
    seen = set()
    stats = {}
    for fn in args:
        for line in open(fn):
            if not line.strip() or line.startswith('#'):
                continue
            f = line.rstrip('\n').split('\t')
            if keys:
                rd = f[0]
            else:
                if len(f) < 4 or f[3] != "DUALMIN":
                    continue
                rd = f[1]
            if rd in seen:
                continue
            seen.add(rd)
            R = rd.split(',')
            res = analyse(R)
            if not res:
                stats['no length-2 relator'] = stats.get('no length-2 relator', 0) + 1
                continue
            for k, r, st, c1, c2, moves in res:
                if st != 'ok':
                    stats['length-2 relator, a generator occurs once'] = stats.get('length-2 relator, a generator occurs once', 0) + 1
                    print('%s\t%s\tGEN-ONCE' % (rd, r))
                    continue
                cut = 'CUT2' if (not c1 or not c2) else 'NO-CUT2'
                good = [m for m in moves if m[1] == 'both-connected']
                stats[cut] = stats.get(cut, 0) + 1
                if cut == 'CUT2':
                    key = 'CUT2 with a level move fixing r1 whose image has no 2-cut' if good else 'CUT2, no such move'
                    stats[key] = stats.get(key, 0) + 1
                print('%s\t%s\t%s\tP1-connected=%s P2-connected=%s\tlevel-fixing %d both-connected %d\t%s' % (
                    rd, r, cut, c1, c2, len(moves), len(good),
                    ' '.join('%s->%s' % (m[0], ','.join(m[2])) for m in good[:4])))
    print('# summary over %d distinct DM readings: %s' % (len(seen), '; '.join('%s %d' % kv for kv in sorted(stats.items()))))


if __name__ == '__main__':
    main()
