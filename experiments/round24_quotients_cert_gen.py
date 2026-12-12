#!/usr/bin/env python3
"""Round 24 (quotients track): certificate builder for one-relator groups with torsion <x,y | R^m>.

Companion of round24_quotients_gen.cpp.  Reuses round24_quotients_cert.py (moves, canonical forms,
cyclic-step reconstruction, primitive finish in F) and replaces only the Dehn routine by the generic
piece-replacement rule of the engine (mirrored exactly): scan start positions of the cyclic word,
at the first position whose window of K0 = floor(|S|/2)+1 letters is a subword of (S^{+-1})^inf
(S = R^m; o = 0 first, then the smallest phase) extend the match maximally (at most min(L,|S|)
letters), rotate (explicit CONJ) and replace the piece by the inverse of its complement in the
relator (explicit QSUB, an identity in the group).  For m >= 2 the rule decides the word problem by
Newman's spelling theorem; soundness of every QSUB step needs no theorem and is checked by
round24_quotients_verify.py.
Usage: python3 round24_quotients_cert_gen.py --R xyxYXY --m 2 --path path.txt --out cert.json
                                             [--start w0 w1] [--name NAME]
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round24_quotients_cert as base

TT = None
LS = None
K0 = None
STARTMAP = None


def setup(R, m):
    global TT, LS, K0, STARTMAP
    S = R * m
    TT = [S, base.inv(S)]
    LS = len(S)
    K0 = LS // 2 + 1
    STARTMAP = {}
    for o in (0, 1):
        for j in range(LS):
            key = ''.join(TT[o][(j + t) % LS] for t in range(K0))
            if key not in STARTMAP:
                STARTMAP[key] = (o, j)


def gen_dehn(self, i):
    while True:
        self.cyc_reduce(i)
        w = self.u[i]
        L = len(w)
        if L < K0:
            return
        found = False
        for s in range(L):
            key = ''.join(w[(s + t) % L] for t in range(K0))
            if key not in STARTMAP:
                continue
            o, j = STARTMAP[key]
            lim = min(L, LS)
            l = K0
            while l < lim and w[(s + l) % L] == TT[o][(j + l) % LS]:
                l += 1
            comp = ''.join(TT[o][(j + q) % LS] for q in range(l, LS))
            w2 = w[s:] + w[:s]
            if s:
                self.CONJ(i, w[:s])
            assert self.u[i] == w2, (self.u[i], w2)
            self.QSUB(i, base.fr(base.inv(comp) + w2[l:]))
            found = True
            break
        if not found:
            return


base.Builder.dehn = gen_dehn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--R', required=True)
    ap.add_argument('--m', type=int, required=True)
    ap.add_argument('--path', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--start', nargs=2, default=['xxxYYYY', 'xyxYXY'])
    ap.add_argument('--name', default='AK(3)')
    a = ap.parse_args()
    setup(a.R, a.m)
    lines = [l.split() for l in open(a.path) if l.strip() and not l.startswith(('HIT', 'NOHIT', 'depth'))]
    states = [tuple(l) for l in lines if len(l) == 2]
    b = base.build(a.m, states, tuple(a.start))
    cert = {
        'format': 'round24-quotient-ac-v1',
        'group': '<x,y | (%s)^%d>' % (a.R, a.m),
        'relators': [a.R * a.m],
        'name': a.name,
        'start': list(a.start),
        'target': ['x', 'y'],
        'conventions': 'INV i: u_i<-u_i^-1; RMUL i e: u_i<-u_i u_{1-i}^e; CONJ i g: u_i<-g^-1 u_i g; '
                       'QSUB i w: u_i<-w with u_i^-1 w in the normal closure of the relators (identity in Q)',
        'cyclic_path': [list(s) for s in states],
        'moves': b.moves,
        'counts': {op: sum(1 for mv in b.moves if mv[0] == op) for op in ('INV', 'RMUL', 'CONJ', 'QSUB')},
    }
    json.dump(cert, open(a.out, 'w'), indent=0)
    print('moves', len(b.moves), cert['counts'])


if __name__ == '__main__':
    main()
