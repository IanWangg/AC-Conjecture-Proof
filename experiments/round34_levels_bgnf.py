"""Round 34 (levels): Normal form in the Baumslag-Gersten group BG = <a, t | (t a t^-1) a (t a t^-1)^-1 = a^2> as HNN extension of
B = BS(1,2) = <a, b | b a b^-1 = a^2> (b = t a t^-1), B = affine maps z -> 2^n z + q (q in Z[1/2]); a = (0,1), b = (1,0).
Element = [g0, e1, g1, ..., er, gr], gi = (n, q), ei = +-1 (t^ei).  Britton pinches: t (0,k) t^-1 = (k,0) for k in Z;
t^-1 (k,0) t = (0,k)."""
from fractions import Fraction as Fr
import sys
def mul(g, h):  # g o h
    n1, q1 = g; n2, q2 = h
    return (n1 + n2, Fr(2) ** n1 * q2 + q1)
def ginv(g):
    n, q = g
    return (-n, -q / Fr(2) ** n)
E = (0, Fr(0))
A = (0, Fr(1)); Ai = ginv(A)
def reduce_seq(seq):
    # seq alternates g, e, g, e, ..., g ; repeatedly apply pinches
    changed = True
    while changed:
        changed = False
        for i in range(1, len(seq) - 2, 2):
            e1, g, e2 = seq[i], seq[i + 1], seq[i + 2]
            if e1 == 1 and e2 == -1 and g[0] == 0 and g[1].denominator == 1:
                newg = (int(g[1]), Fr(0))
            elif e1 == -1 and e2 == 1 and g[1] == 0:
                newg = (0, Fr(g[0]))
            else:
                continue
            seq = seq[:i - 1] + [mul(mul(seq[i - 1], newg), seq[i + 3])] + seq[i + 4:]
            changed = True
            break
    return seq
def word_to_seq(w, amap, tmap):
    # amap/tmap: which letter is a and which is t, e.g. amap='x', tmap='y'
    seq = [E]
    for ch in w:
        if ch.lower() == amap:
            g = A if ch == amap else Ai
            seq[-1] = mul(seq[-1], g)
        else:
            e = 1 if ch == tmap else -1
            seq += [e, E]
        seq = reduce_seq(seq)
    return seq
def cyc_reduce(seq):
    # conjugate: move last g to the front, pinch around the end
    while True:
        if len(seq) == 1:
            return seq
        g = mul(seq[-1], seq[0])
        core = [g] + seq[1:-1]  # core = g e1 g1 ... er  (ends with e)
        # cyclic word: e1 g1 ... g_{r-1} er g ; check pinch er g e1
        er, e1 = seq[-2], seq[1]
        seq2 = seq[1:-1] + [g]  # e1 g1 ... er g  -> as cyclic; put into standard form: [E] + ... no
        # represent cyclic word as list starting with E: [E, e1, g1, ..., er, g]
        cand = [E] + seq2
        if er == 1 and e1 == -1 and g[0] == 0 and g[1].denominator == 1:
            newg = (int(g[1]), Fr(0))
        elif er == -1 and e1 == 1 and g[1] == 0:
            newg = (0, Fr(g[0]))
        else:
            return cand
        # remove er ... e1 pinch: cyclic word e1 g1 ... g_{r-1} er g -> g1 ... g_{r-1} * (newg)
        inner = seq[2:-2]  # g1 e2 ... g_{r-1}
        if not inner:
            return [newg]
        inner = inner[:-1] + [mul(inner[-1], newg)]
        seq = reduce_seq(inner)
def show(seq):
    out = []
    for i, s in enumerate(seq):
        if i % 2 == 0:
            n, q = s
            if (n, q) != (0, 0):
                out.append('(%d,%s)' % (n, q))
        else:
            out.append('t' if s == 1 else 'T')
    return ' '.join(out) if out else '1'
if __name__ == '__main__':
    INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
    R = sys.argv[1]; amap, tmap = sys.argv[2], sys.argv[3]
    for m in (1, 2, 3):
        s = word_to_seq(R * m, amap, tmap)
        c = cyc_reduce(s)
        print('m=%d  t-length %d  normal form: %s' % (m, (len(s) - 1) // 2, show(s)))
        print('      cyclically reduced: t-length %d : %s' % ((len(c) - 1) // 2, show(c)))
