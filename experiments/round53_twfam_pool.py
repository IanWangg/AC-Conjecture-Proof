"""Round 53 twfam: explicit elements of <<r>> with few b's in a Gbar_P image, by a beam search that records a pool of short
elements, followed by pairwise combination of pool elements (products of a pool element with a rotation of another, both signs).
Every pool element is an explicit F2 word, a product of conjugates of r^{+-1}.
usage: python3 experiments/round53_twfam_pool.py RELATOR MAP BEAM DEPTH POOLMAX GENERATIONS OUTFILE"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, inv, image, gmul, ginv, MAPS
from round53_twfam_nsearch import lift, cyc_form
def nbC(C): return len(C) - 1
def realize_C(W, q, name):
    """F2 word with image exactly C, where image(W) = q C q^-1"""
    L = lift(q, name)
    return red(inv(L) + W + L)
def beam_pool(r, name, beam, depth, poolmax, nbmax=8):
    P = MAPS[name][0]
    rots = []
    for e in (1, -1):
        re_ = r if e == 1 else inv(r)
        for m in range(len(re_)):
            rots.append((re_[:m], e, image(re_[m:] + re_[:m], name)))
    q0, C0 = cyc_form(image(r, name), P)
    layer = [(r, q0, C0)]; seen = {tuple(C0)}
    pool = {tuple(C0): (r, q0, C0)}
    for d in range(depth):
        cand = []
        for (W, q, C) in layer:
            n = nbC(C)
            splits = [[s] for s in range(P)] if n == 0 else [C[:j + 1] + [s] for j in range(n) for s in range(P)]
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
                    st = (W2, gmul(q, qq, P), C2)
                    cand.append((nbC(C2), len(W2), st))
                    if nbC(C2) <= nbmax:
                        if k not in pool or len(pool[k][0]) > len(W2): pool[k] = st
        cand.sort(key=lambda z: (z[0], z[1]))
        layer = [z[2] for z in cand[:beam]]
        print(f'  beam depth {d + 1}: cands {len(cand)}, best nb {cand[0][0] if cand else None}, pool {len(pool)}', flush=True)
    items = sorted(pool.values(), key=lambda st: (nbC(st[2]), len(st[0])))
    return items[:poolmax]
def combine(pool, name, good, poolmax, nbkeep=4):
    """products C_g * (c1^-1 C_h^e c1); returns new short elements (explicit words with exact image C)"""
    P = MAPS[name][0]
    base = []
    for (W, q, C) in pool:
        Wc = realize_C(W, q, name)          # image exactly C
        base.append((Wc, C))
    out = {}; found = []
    t0 = time.time()
    for i, (Wg, Cg) in enumerate(base):
        for (Wh, Ch) in base[i:]:
            for e in (1, -1):
                Che = Ch if e == 1 else ginv(Ch, P)
                Whe = Wh if e == 1 else inv(Wh)
                n = nbC(Che)
                splits = [[s] for s in range(P)] if n == 0 else [Che[:j + 1] + [s] for j in range(n) for s in range(P)]
                for c1 in splits:
                    rot = gmul(gmul(ginv(c1, P), Che, P), c1, P)
                    prod = gmul(Cg, rot, P)
                    qq, C2 = cyc_form(prod, P)
                    if nbC(C2) > nbkeep: continue
                    k = tuple(C2)
                    L = lift(c1, name)
                    W2 = red(Wg + inv(L) + Whe + L)
                    if good(C2): found.append((len(W2), W2, qq, C2))
                    if k not in out or len(out[k][0]) > len(W2): out[k] = (W2, qq, C2)
    print(f'  combine: {len(base)} elements, {len(out)} new short classes, {len(found)} good, {time.time() - t0:.0f}s', flush=True)
    items = sorted(out.values(), key=lambda st: (nbC(st[2]), len(st[0])))
    return items[:poolmax], sorted(found)
if __name__ == '__main__':
    r, name = sys.argv[1], sys.argv[2]
    beam, depth, poolmax, gens = map(int, sys.argv[3:7]); outf = sys.argv[7]
    P = MAPS[name][0]
    def good(C):
        n = nbC(C)
        if n == 0: return C[0] % P != 0
        if n == 2: return (C[1] - C[2]) % P != 0
        return False
    pool = beam_pool(r, name, beam, depth, poolmax)
    from collections import Counter
    print('  pool nb distribution', sorted(Counter(nbC(st[2]) for st in pool).items()), flush=True)
    allfound = []
    for g in range(gens):
        newpool, found = combine(pool, name, good, poolmax)
        allfound += found
        if found:
            print('  FOUND', [(f[0], f[3]) for f in found[:10]], flush=True)
            break
        print('  gen', g + 1, 'pool nb distribution', sorted(Counter(nbC(st[2]) for st in newpool).items()), flush=True)
        # merge pools
        merged = {tuple(st[2]): st for st in pool}
        for st in newpool:
            k = tuple(st[2])
            if k not in merged or len(merged[k][0]) > len(st[0]): merged[k] = st
        pool = sorted(merged.values(), key=lambda st: (nbC(st[2]), len(st[0])))[:poolmax]
    with open(outf, 'w') as f:
        for (ln, W, qq, C) in sorted(allfound)[:50]:
            f.write(f'{ln} {C} {qq} {W}\n')
    print('written', len(allfound))
