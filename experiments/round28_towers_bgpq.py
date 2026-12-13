"""Round 28 (towers).  Usage: python3 -B experiments/round28_towers_bgpq.py QUEUE_FILE CAP G J D
(QUEUE_FILE = DIR/queue.bin of a free round26_qn_bfs.cpp census run; G = max |g|, J = max |j|, D = Aut depth).
Generalized Baumslag-type coordinates: census relators of the form
   c^-1 x^p c x^-q,  c = g x^j g^-1,  (p,q) coprime with |q-p| = 1  (BS(p,q) relation with stable
   letter conjugate to a power of the base), and their automorphic images (depth <= D Nielsen moves).
Lemma B'' (proved in the report): c^-1 a^p c = a^q, c ~ a^j, a of finite order  =>  a = 1."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, canon, alexander, ev
from round27_cokernel_whitehead import inv, freered, cycred
from round27_cokernel_sigma import sides
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
AUTS = [('y','x'),('X','y'),('x','Y'),('xy','y'),('xY','y'),('yx','y'),('Yx','y'),('x','yx'),('x','yX'),('x','xy'),('x','Xy')]
def apply(img, w):
    m = {'x': img[0], 'X': inv(img[0]), 'y': img[1], 'Y': inv(img[1])}
    return cycred(freered(''.join(m[c] for c in w)))
def words_upto(n):
    out = ['']; fr = ['']
    for _ in range(n):
        nf = []
        for w in fr:
            for c in 'xXyY':
                if w and w[-1] == INV[c]: continue
                nf.append(w + c)
        out += nf; fr = nf
    return out
def main():
    path, cap, G, J, D = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    PQ = [(1, 2), (2, 3), (3, 4), (2, 1), (3, 2), (4, 3)]
    rel = set()
    for A, B in read_queue(path, cap):
        rel.add(canon(A)); rel.add(canon(B))
    pats = {}
    for g in words_upto(G):
        for j in [k for k in range(-J, J + 1) if k]:
            c = freered(g + ('x' * j if j > 0 else 'X' * (-j)) + inv(g))
            if not c: continue
            for p, q in PQ:
                w = cycred(freered(inv(c) + 'x' * p + c + 'X' * q))
                if len(w) <= cap + 6:
                    pats.setdefault(canon(w), (g, j, p, q, 'id'))
    # automorphic images
    frontier = list(pats.keys())
    for d in range(D):
        nf = []
        for w in frontier:
            for k, img in enumerate(AUTS):
                u = apply(img, w)
                if len(u) > cap: continue
                cu = canon(u)
                if cu not in pats:
                    g, j, p, q, path_ = pats[w]
                    pats[cu] = (g, j, p, q, path_ + '.' + str(k)); nf.append(cu)
        frontier = nf
    hits = sorted((k for k in pats if k in rel), key=lambda w: (len(w), w))
    print('pattern words (incl. Aut depth %d) %d; census relators %d; hits %d' % (D, len(pats), len(rel), len(hits)))
    for k in hits:
        g, j, p, q, pa = pats[k]
        a, b = sides(k)
        print('   %-26s len %2d  g=%-6s j=%+d (p,q)=(%d,%d) aut=%s Delta=%s asc=%s' % (k, len(k), g or '1', j, p, q, pa, alexander(k), a or b))
main()
