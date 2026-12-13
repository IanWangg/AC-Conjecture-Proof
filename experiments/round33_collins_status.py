#!/usr/bin/env python3
"""Round 33, track collins: candidate status of the 63 open family-length-2 candidates from VERIFIED certificates.
Usage: round33_collins_status.py OPENFILE CERTFILE...   (CCCERT lines are re-verified with round33_collins_cccheck,
SEP lines with the Round 31 checker's logic; only valid certificates count.)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round33_collins_cccheck as cc

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def red(w):
    o = []
    for c in w:
        if o and o[-1] == INV[c]: o.pop()
        else: o.append(c)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def canon(w):
    w = cred(w); v = inv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [v[i:] + v[:i] for i in range(len(v))])
def key(W, u, t): return (canon(W), canon(u), canon(t))

def sep_valid(f):
    W, u, t, n = f[1], f[2], f[3], int(f[4])
    X = [int(v) for v in f[5:5 + n]]; Y = [int(v) for v in f[5 + n:5 + 2 * n]]
    if sorted(X) != list(range(n)) or sorted(Y) != list(range(n)): return False
    Xi = cc.pinv(X); Yi = cc.pinv(Y)
    P = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    def evr(w):  # letters applied left to right
        out = list(range(n))
        for c in w:
            pc = P[c]; out = [pc[i] for i in out]
        return out
    return evr(W) == list(range(n)) and cc.ctype(evr(u)) != cc.ctype(evr(t))

def main():
    openf = sys.argv[1]
    refuted = {}
    for fn in sys.argv[2:]:
        for line in open(fn):
            f = line.split()
            if not f: continue
            if f[0] == 'CCCERT':
                good, info = cc.check(line)
                deg = info[2]
            elif f[0] == 'SEP':
                good = sep_valid(f); deg = int(f[4])
            else:
                continue
            if good:
                k = key(f[1], f[2], f[3])
                refuted[k] = min(refuted.get(k, 10**12), deg)
            else:
                print('INVALID', f[0], f[1], f[2], f[3])
    fams = {}
    nref = 0
    lines = []
    for lno, line in enumerate(open(openf), 1):
        if not line.startswith('OPENCAND'): continue
        parts = [p.strip() for p in line.split('|')]
        fam = parts[0].split()[1]
        h = []
        for hp in parts[1:3]:
            g = hp.split(); h.append(key(g[1], g[2], g[3]))
        s1, s2 = h[0] in refuted, h[1] in refuted
        st = 'refuted' if (s1 or s2) else 'open'
        fams.setdefault(fam, [0, 0])[0 if st == 'refuted' else 1] += 1
        lines.append('line %d %s %s H1 %s H2 %s %s' % (lno, fam, st, 'NO(deg %d)' % refuted[h[0]] if s1 else 'open',
                                            'NO(deg %d)' % refuted[h[1]] if s2 else 'open', parts[3]))
    for l in lines: print(l)
    print('verified refuted halves:', len(refuted))
    for fam in sorted(fams):
        print('family %s: refuted %d, open %d' % (fam, fams[fam][0], fams[fam][1]))
    print('total: refuted %d, open %d' % (sum(v[0] for v in fams.values()), sum(v[1] for v in fams.values())))

if __name__ == '__main__':
    main()
