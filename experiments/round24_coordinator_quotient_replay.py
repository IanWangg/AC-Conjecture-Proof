#!/usr/bin/env python3
"""Coordinator's independent replay of Round 24 quotient certificates (format round24-quotient-ac-v1).

Moves: INV i; RMUL i e (u_i <- u_i u_{1-i}^e); CONJ i g (u_i <- g^-1 u_i g);
QSUB i w (u_i <- w, where u_i^-1 w = 1 in the quotient).
QSUB equalities in Q = <x,y | R^n> (R not a proper power, n >= 2) are decided by Dehn's
algorithm, which is valid by Newman's spelling theorem: a nontrivial cyclically reduced word that
is trivial in Q contains a subword of a cyclic permutation of R^{+-n} of length > (n-1)/n * |R^n|.
Only certificates whose group has a single relator of the form R^n are accepted here.
"""
import json, sys, glob
sys.path.insert(0, 'experiments')
from round24_coordinator_acverify import reduce_word, inverse

def cyc_reduce(w):
    w = reduce_word(w)
    while len(w) > 1 and w[0] == inverse(w[-1]):
        w = w[1:-1]
    return w

def root_power(rel):
    L = len(rel)
    for d in range(1, L + 1):
        if L % d == 0 and rel[:d] * (L // d) == rel:
            return rel[:d], L // d

def trivial_in_Q(w, R, n):
    """Dehn/Newman decision of w == 1 in <x,y | R^n>."""
    big = R * n
    rels = []
    for u in (big, inverse(big)):
        for i in range(len(u)):
            rels.append(u[i:] + u[:i])
    L = len(big)
    thr = (n - 1) * len(R)  # need subword length > (n-1)/n * L
    w = cyc_reduce(w)
    while w:
        found = False
        ww = w + w  # cyclic subwords
        for c in rels:
            # longest common prefix of c with a cyclic rotation of w, length > thr
            for st in range(len(w)):
                k = 0
                while k < min(len(w), L) and ww[st + k] == c[k]:
                    k += 1
                if k > thr:
                    # replace w[st:st+k] (cyclically) by inverse of c[k:]
                    rot = ww[st:st + len(w)]
                    w = cyc_reduce(inverse(c[k:]) + rot[k:])
                    found = True
                    break
            if found:
                break
        if not found:
            return False
    return True

def replay(path):
    d = json.load(open(path))
    rels = d['relators']
    assert len(rels) == 1
    R, n = root_power(rels[0])
    assert n >= 2, 'need a proper power relator'
    u = [reduce_word(w) for w in d['start']]
    for m in d['moves']:
        op, i = m[0], m[1]
        if op == 'INV':
            u[i] = reduce_word(inverse(u[i]))
        elif op == 'RMUL':
            e = m[2]
            other = u[1 - i] if e == 1 else inverse(u[1 - i])
            assert e in (1, -1)
            u[i] = reduce_word(u[i] + other)
        elif op == 'CONJ':
            g = m[2]
            u[i] = reduce_word(inverse(g) + u[i] + g)
        elif op == 'QSUB':
            w = reduce_word(m[2])
            if not trivial_in_Q(inverse(u[i]) + w, R, n):
                return False, f'QSUB not justified at {m}'
            u[i] = w
        else:
            return False, f'unknown op {op}'
    tgt = [reduce_word(w) for w in d['target']]
    ok = all(reduce_word(a) == b or trivial_in_Q(inverse(a) + b, R, n) for a, b in zip(u, tgt))
    return ok, f"{d['group']}: {len(d['moves'])} moves, final {u}"

if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob('certificates/round24_quotients_*.json'))
    bad = 0
    for f in files:
        ok, msg = replay(f)
        bad += not ok
        print('OK ' if ok else 'FAIL', f.split('/')[-1], msg[:110])
    print('failures:', bad, 'of', len(files))
    sys.exit(1 if bad else 0)
