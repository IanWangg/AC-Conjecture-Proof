"""Round 52 twfam: first steps toward atoms for the type B partner t2'' = XXYXXYXXYXXYXyxxyXY (frame alpha'' = (x -> xxy, y -> YXYXX),
Gamma_7-class outside the P = 7 core).  sigma'' = rho7 o alpha'': x -> a^2 b, y -> b a^-1 b a^-2 (Gbar_7 = Z/7 * Z/2);
sigma''(xyx) = a, sigma''(XYXXY) = b, sigma''(t2'') = 1.  A unit-transfer atom [n_1b, n'_a] needs n_1b in N_T with one b in its image
and n'_a in N_t with image a power of a (sigma''(N_t) is the even subgroup E = <alpha = a, beta = bab> = Z/7 * Z/7).
Search model: beam search over cyclically reduced images, a move inserts a rotation of r^{+-1} (r = T or t) at a split point; the
conjugators are tracked and lifted (a <- xyx, b <- XYXXY), so every printed word is an explicit product of conjugates of r^{+-1}.
usage: python3 experiments/round52_twfam_atoms3.py T     (one-b element of N_T)
       python3 experiments/round52_twfam_atoms3.py t     (two-b classes beta^p alpha^q reached in N_t, beam 200, depth <= 9)
       python3 experiments/round52_twfam_atoms3.py pure  (from the T and beta alpha words: W in N_t with image a^2, and the
                                                          2-transfer atom [a^3 n_1b a^-3, W] in [N_T, N_t]; about 40 s)
Pure power: with g in N_t, sigma''(g) = beta alpha exactly, beta = sigma''(g) alpha^-1; substituting into
sigma''(t) = alpha beta^2 alpha beta^2 alpha^-1 beta^-1 alpha^-2 beta^-1 alpha^-2 writes it as (6 conjugates of g^{+-1}) alpha^2."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, inv
from round52_twfam_atoms import sig_stack, in_NT, in_Nt
P = 7
ALPHA2 = ('xxy', 'YXYXX')
IM = {'x': (2, 0), 'X': (0, 5), 'y': (0, 6, 5), 'Y': (2, 1, 0)}
T = 'xxxxxyy'; t = 'XYYYXyy'; t2b = 'XXYXXYXXYXXYXyxxyXY'
A_LIFT = 'xyx'; B_LIFT = 'XYXXY'
def sg(w): return sig_stack(w, P, IM)
def lmul(g, h):
    g = list(g)
    for i, k in enumerate(h):
        if i == 0: g[-1] = (g[-1] + k) % P
        else:
            if g[-1] == 0 and len(g) >= 2: g.pop(); g[-1] = (g[-1] + k) % P
            else: g.append(k % P)
    return g
def linv(g): return [(-k) % P for k in reversed(g)]
def cyc(V):
    """V = q C q^-1 with C cyclically reduced ([k], or [0, e0, ..., e_{n-1}])"""
    V = list(V); q = [0]
    while True:
        if len(V) == 1: return q, V
        if V[0] != 0:
            g = [V[0]]; q = lmul(q, g); V = lmul(lmul(linv(g), V), g); continue
        if V[-1] == 0 and len(V) >= 3:
            g = [0, 0]; q = lmul(q, g); V = lmul(lmul(g, V), g); continue
        return q, V
def nb(C): return len(C) - 1
def necklace(C):
    if len(C) == 1: return ('A', C[0])
    e = C[1:]
    return min(tuple(e[i:] + e[:i]) for i in range(len(e)))
def rotations(L):
    return [(lmul(lmul(linv(L[:m + 1]), L), L[:m + 1]), linv(L[:m + 1])) for m in range(len(L))]
def search(r, goal, beam=200, maxdepth=9, record=None):
    L = sg(r)
    rots = {1: rotations(L), -1: rotations(linv(L))}
    q0, C0 = cyc(L)
    states = {necklace(C0): (C0, q0, [([0], 1)])}
    layer = [necklace(C0)]; seen = set(layer)
    for depth in range(maxdepth):
        cand = []
        for key in layer:
            C, q, fac = states[key]
            n = nb(C)
            splits = [[s] for s in range(P)] if n == 0 else [C[:j + 1] + [s] for j in range(n) for s in range(P)]
            for c1 in splits:
                c2 = lmul(linv(c1), C)
                for eps in (1, -1):
                    for R, p in rots[eps]:
                        qq, C2 = cyc(lmul(lmul(c1, R), c2))
                        k2 = necklace(C2)
                        if k2 in seen: continue
                        seen.add(k2)
                        st = (C2, lmul(q, qq), fac + [(lmul(lmul(q, c1), p), eps)])
                        if record is not None: record(st)
                        if goal(C2): return st
                        states[k2] = st; cand.append((nb(C2), k2))
        cand.sort()
        layer = [k for _, k in cand[:beam]]
        keep = set(layer); states = {k: v for k, v in states.items() if k in keep}
        print('depth', depth + 1, 'candidates', len(cand), 'fewest b', cand[0][0] if cand else None, flush=True)
    return None
def lift(g):
    out = []
    for i, k in enumerate(g):
        if i > 0: out.append(B_LIFT)
        k %= P
        out.append(A_LIFT * k if k <= 3 else inv(A_LIFT) * (P - k))
    return red(''.join(out))
def realize(r, st):
    """the explicit product of conjugates of r^{+-1}, conjugated so that its image is the cyclically reduced C"""
    C, q, fac = st
    w = ''
    for h, eps in fac:
        lh = lift(h); w = red(lh + (r if eps == 1 else inv(r)) + inv(lh) + w)
    lq = lift(q)
    return red(inv(lq) + w + lq), C
if __name__ == '__main__':
    print('checks: sigma(t2b)', sg(t2b), 'sigma(xyx)', sg('xyx'), 'sigma(XYXXY)', sg('XYXXY'), 'sigma(T)', sg(T), 'sigma(t)', sg(t))
    if sys.argv[1] == 'pure':
        n1b, _ = realize(T, search(T, lambda C: nb(C) == 1))
        best = {}
        def rec2(st):
            if st[0] == [0, 1, 1] and 'g' not in best: best['g'] = st
        search(t, lambda C: 'g' in best, record=rec2)
        g, _ = realize(t, best['g'])
        assert sg(n1b) == [0, 4] and sg(g) == [0, 1, 1]
        U = sg(t); ax = [U[0], U[2], U[4], U[6], U[8]]; bx = [U[1], U[3], U[5], U[7]]
        conjs = []; s_ = 0
        for i in range(4):
            s_ += ax[i]; m = bx[i] if bx[i] <= 3 else bx[i] - 7
            if m > 0:
                conjs += [((s_ - k) % 7, 1) for k in range(m)]; s_ -= m
            else:
                conjs += [((s_ + k) % 7, -1) for k in range(1, -m + 1)]; s_ += -m
        Pw = ''.join(lift([c]) + (g if e == 1 else inv(g)) + inv(lift([c])) for c, e in conjs)
        W = red(inv(red(Pw)) + t)
        print('W: conjugates of g', len(conjs), 'image', sg(W), 'length', len(W), 'in N_t', in_Nt(W))
        n1b3 = red(lift([3]) + n1b + inv(lift([3])))
        A = red(n1b3 + W + inv(n1b3) + inv(W))
        print('2-transfer atom: image', sg(A), 'length', len(A), 'in N_T', in_NT(A), 'in N_t', in_Nt(A))
    elif sys.argv[1] == 'T':
        st = search(T, lambda C: nb(C) == 1)
        w, C = realize(T, st)
        print('n_1b: factors', len(st[2]), 'image', sg(w), 'length', len(w), 'in N_T', in_NT(w))
        print('WORD', w)
    else:
        best = {}
        def rec(st):
            C = st[0]
            if nb(C) == 2:
                k = (C[1], C[2])
                if k not in best or len(st[2]) < len(best[k][2]): best[k] = st
        search(t, lambda C: False, record=rec)
        for k, st in sorted(best.items()):
            w, C = realize(t, st)
            print('two-b class beta^%d alpha^%d: factors %d, image %s, length %d, in N_t %s' % (k[0], k[1], len(st[2]), sg(w), len(w), in_Nt(w)))
            print('WORD', w)
