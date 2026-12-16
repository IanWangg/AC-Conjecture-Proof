"""Round 53 twfam: beam search for explicit elements of a normal closure <<r>> with few b's in a Gbar_P image.
State: an F2 word W (an explicit product of conjugates of r^{+-1}) and its image g; the cyclic class of g is q C q^-1.
Move: insert a rotation R = rho^-1 r^e rho (rho a prefix of the word r^e) at a split c1 | c2 of C, i.e.
W' = L r^e L^-1 W with L = lift(q c1) rho^-1 (lift = a short preimage).  Score: number of b's of the cyclic class.
usage (module): search(r, mapname, goal, beam, maxdepth) -> W"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, inv, image, cyc_exps, gmul, ginv, MAPS
def lift(g, name):
    """a short F2 word with image g (list normal form)"""
    P = MAPS[name][0]
    def apow(k, letter):
        k %= P
        if k <= P // 2: return letter * k
        return inv(letter) * (P - k)
    out = []
    if name in ('rho5', 'rho7'):
        for i, k in enumerate(g):
            if i > 0: out.append('y')
            out.append(apow(k, 'x'))
    elif name == 'rho5phi':
        # a -> y, b a^k -> x y^(k-2)
        for i, k in enumerate(g):
            if i == 0: out.append(apow(k, 'y'))
            else: out.append('x' + apow(k - 2, 'y'))
    else:
        raise ValueError(name)
    w = red(''.join(out))
    assert image(w, name) == [k % P for k in g] or (len(g) == 1 and image(w, name) == [g[0] % P]), (g, w, image(w, name))
    return w
def cyc_form(g, P):
    """g = q C q^-1 with C = [0, e0, ..., e_{n-1}] cyclically reduced (or [k]); returns q, C"""
    q = [0]; C = list(g)
    while True:
        n = len(C) - 1
        if n == 0: return q, C
        if C[0] != 0:
            h = [C[0]]; q = gmul(q, h, P); C = gmul(gmul(ginv(h, P), C, P), h, P); continue
        if C[-1] == 0 and n >= 2:
            h = [0, 0]; q = gmul(q, h, P); C = gmul(gmul(h, C, P), h, P); continue
        return q, C
def search(r, name, goal, beam=200, maxdepth=10, verbose=True, score=None):
    P = MAPS[name][0]
    rots = []
    for e in (1, -1):
        re_ = r if e == 1 else inv(r)
        for m in range(len(re_)):
            rho = re_[:m]
            Rw = re_[m:] + re_[:m]
            rots.append((rho, e, image(Rw, name)))
    W0 = r
    states = {}
    def key_of(C): return tuple(C)
    g0 = image(W0, name)
    q0, C0 = cyc_form(g0, P)
    layer = [(W0, q0, C0)]
    seen = {tuple(C0)}
    if goal(C0): return W0
    for depth in range(maxdepth):
        cand = []
        for (W, q, C) in layer:
            n = len(C) - 1
            if n == 0: splits = [[s] for s in range(P)]
            else: splits = [C[:j + 1] + [s] for j in range(n) for s in range(P)]
            for c1 in splits:
                c2 = gmul(ginv(c1, P), C, P)
                for (rho, e, Rimg) in rots:
                    g2 = gmul(gmul(c1, Rimg, P), c2, P)
                    qq, C2 = cyc_form(g2, P)
                    k = tuple(C2)
                    if k in seen: continue
                    seen.add(k)
                    L = red(lift(gmul(q, c1, P), name) + inv(rho))
                    W2 = red(L + (r if e == 1 else inv(r)) + inv(L) + W)
                    q2 = gmul(q, qq, P)
                    if goal(C2):
                        if verbose: print('  found at depth', depth + 1, 'image', C2, '|W|', len(W2), flush=True)
                        return W2
                    sc = score(C2) if score else (len(C2) - 1)
                    cand.append((sc, len(W2), W2, q2, C2))
        cand.sort(key=lambda z: (z[0], z[1]))
        layer = [(W, q, C) for (_, _, W, q, C) in cand[:beam]]
        if verbose: print('  depth', depth + 1, 'cands', len(cand), 'best', cand[0][0] if cand else None, flush=True)
        if not layer: break
    return None
if __name__ == '__main__':
    from round53_twfam_lib import T, t, T2PP, in_NT, in_Nt, in_N3
    which = sys.argv[1]
    beam = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    if which == 'S1':   # N3 under rho5, <= 1 b
        W = search(T2PP, 'rho5', lambda C: len(C) - 1 <= 1 and not (len(C) == 1 and C[0] % 5 == 0), beam)
        print('S1', W, len(W) if W else None, 'in N3', in_N3(W) if W else None, 'image', image(W, 'rho5') if W else None)
    elif which == 'S2':  # N_T under rho5phi, exactly 1 b
        W = search(T, 'rho5phi', lambda C: len(C) - 1 == 1, beam)
        print('S2', W, len(W) if W else None, 'in NT', in_NT(W) if W else None, 'image', image(W, 'rho5phi') if W else None)
    elif which == 'S3':  # N3 under rho5phi, pure non-trivial power
        W = search(T2PP, 'rho5phi', lambda C: len(C) == 1 and C[0] % 5 != 0, beam)
        print('S3', W, len(W) if W else None, 'in N3', in_N3(W) if W else None, 'image', image(W, 'rho5phi') if W else None)
