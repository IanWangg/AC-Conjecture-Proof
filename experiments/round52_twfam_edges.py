"""Round 52 twfam: Farey edge (P' = 7 frame) of the T(2,7)-partners t2 that satisfy the triple-theorem hypotheses.
For each t2: Whitehead-minimise (round36_peak_wh.wmin) to get phi with phi(t2) ~ x^a y^b-type minimal word, then search the
automorphisms alpha = (x -> X, y -> Y) over Farey edges {p/q, r/s} (Christoffel words, depth-limited) and the 8 orderings with
alpha(t2) ~ T7^{+-1}; report the edge (slopes of ab X, ab Y) and whether it is one of the six P = 7 core edges."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ccanon, wmin
T7 = 'xxxxxxxyy'
K7 = {ccanon(T7), ccanon(inv(T7))}
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
# Christoffel-type primitive words by Farey mediants (Stern-Brocot on slopes a/b >= 0 with b >= 0), plus negatives via x -> X
def farey(depth):
    # nodes: (word, (a, b)); start with x (1,0) and y (0,1)
    edges = [(('x', (1, 0)), ('y', (0, 1)))]
    allE = list(edges)
    for _ in range(depth):
        new = []
        for (u, v) in edges:
            m = (u[0] + v[0], (u[1][0] + v[1][0], u[1][1] + v[1][1]))
            new += [(u, m), (m, v)]
        edges = new; allE += new
    return allE
E = farey(7)
def search(t2):
    out = []
    for (u, v) in E:
        for sx in (1, -1):
            for (X0, Y0) in ((u, v), (v, u)):
                for s1 in (1, -1):
                    for s2 in (1, -1):
                        X = X0[0] if s1 > 0 else inv(X0[0]); Y = Y0[0] if s2 > 0 else inv(Y0[0])
                        if sx < 0:   # reflect x -> X inside the words (negative slopes)
                            X = red(X.translate(str.maketrans('xX', 'Xx'))); Y = red(Y.translate(str.maketrans('xX', 'Xx')))
                        o = cred(apply((X, Y), t2))
                        if ccanon(o) in K7:
                            sl = lambda w: (ab(w)[0], ab(w)[1])
                            out.append((X, Y, sl(X), sl(Y)))
    return out
CORE = {('x', 'y'), ('x', 'xy'), ('x', 'xxy'), ('x', 'xxxy'), ('xy', 'y'), ('xxxy', 'xxxxy')}
if __name__ == '__main__':
  for t2 in sys.argv[1:]:
    res = search(t2)
    print(t2, 'ab', ab(t2), 'Whitehead-min', wmin(t2)[0], '| alpha with alpha(t2) ~ T7^+-1 (first 6):')
    for r in res[:6]:
        print('   ', r)
