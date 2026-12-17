"""Round 56 twfam: explicit elements of N3 = <<t2>> with SHORT prescribed images on a D10 side (survivor 2,
t2 = XXXYXXXYXXYXXYXXYXXYXXY, side 2: Gbar5/H2 = D10), by Stallings folding of conjugates of r = rho5phi(t2) in an
explicit free basis of H2 = <<r>> (a modified-Todd-Coxeter substitute: coset enumeration with proof tracking explodes,
see round56_twfam_mtc.py).
  * M = ker(Gbar5 -> Z/2) = <p, q> = Z/5 * Z/5 with p = a, q = b a b; D10 = Gbar5/H2 with a -> rotation, b -> reflection,
    so H2 = ker(M -> Z/5, p -> 1, q -> -1).  Transversal p^s (s in Z/5): the p-edges are trivial, the q-edge at coset s
    gives gamma_s = p^s q p^(1-s), and q^5 = 1 gives gamma_0 gamma_4 gamma_3 gamma_2 gamma_1 = 1.  So H2 is FREE on
    gamma_1..gamma_4 (gamma_0 = gamma_1^-1 gamma_2^-1 gamma_3^-1 gamma_4^-1); `to_h2` rewrites a normal form of Gbar5
    lying in H2 into this basis.
  * Generators: g r^{+-1} g^-1 for g in the ball of radius R of Gbar5 (tag = the index of the conjugate).  Round 54's
    tagged Folder (round54_twfam_exact.Folder) folds them; when the folded graph is ONE vertex carrying all four basis
    loops, the conjugates generate H2, and reading a word gives it as an explicit product of conjugates of r^{+-1}.
  * Lift: g r^s g^-1 -> lift(g) t2^s lift(g)^-1 (lift = round53_twfam_nsearch.lift for rho5phi), an element of N3 whose
    rho5phi-image is exactly the product.
usage: [EXTRA=FILE RX=k] python3 experiments/round56_twfam_h2fold.py OUTFILE R [TARGET nf ...]
       (writes lines "M rho5phi nf len word"; EXTRA: further N3 words (same format), conjugated by the ball of radius RX)"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, inv, image, gmul, ginv, ab, apply, cred, in_normal
from round53_twfam_nsearch import lift
from round54_twfam_exact import Folder, fmul, finv, fred, short_expressions, nielsen
from round54_twfam_build import ball
P = 5
T2 = 'XXXYXXXYXXYXXYXXYXXYXXY'
BETA = ('Xy', 'YxYxx')                         # frame 0 of survivor 2 (beta(t2) ~ T5^{+-1})


def to_h2(g):
    """normal form g (even number of b's) -> word in gamma_1..gamma_4 (ints +-1..+-4); None if g is not in H2"""
    n = len(g) - 1
    if n % 2: return None
    s = 0; out = []
    for j, k in enumerate(g):
        k %= P
        if j % 2 == 0:
            s = (s + k) % P                          # p^k: tree edges
        else:
            for _ in range(k):                       # q^k
                out.append(s); s = (s - 1) % P
    if s != 0: return None
    w = []
    for gi in out:
        if gi == 0: w += [-1, -2, -3, -4]
        else: w.append(gi)
    return fred(w)


def gpow(g, e):
    out = [0]
    for _ in range(abs(e)): out = gmul(out, g if e > 0 else ginv(g, P), P)
    return out


def nielsen_letters(gcws, passes=60, cap=600, log=print):
    """tracked greedy Nielsen reduction of the generator words gcws (words in gamma_1..4) until every basis letter
    +-1..+-4 is a product of generators; returns {letter: expression (signed 1-based generator indices)}"""
    pool = {}
    for i, cw in enumerate(gcws, 1):
        k = tuple(cw)
        if k and k not in pool: pool[k] = [i]
    t0 = time.time()
    for it in range(passes):
        items = sorted(pool.items(), key=lambda kv: (len(kv[0]), len(kv[1])))[:cap]
        new = {}
        for (ci, ai) in items:
            for (cj, aj) in items:
                if ci == cj: continue
                for sj in (1, -1):
                    pr = fmul(list(ci), list(cj) if sj == 1 else finv(list(cj)))
                    if 0 < len(pr) < max(len(ci), len(cj)):
                        k = tuple(pr); a = fmul(ai, aj if sj == 1 else finv(aj))
                        if (k not in pool or len(pool[k]) > len(a)) and (k not in new or len(new[k]) > len(a)): new[k] = a
        if not new: break
        pool.update(new)
        lets = {}
        for k, v in pool.items():
            if len(k) == 1:
                for (l, e) in ((k[0], v), (-k[0], finv(v))):
                    if l not in lets or len(lets[l]) > len(e): lets[l] = e
        if len({abs(l) for l in lets}) == 4:
            log(f'  Nielsen: all four basis letters after {it + 1} passes, expression lengths '
                f'{[len(lets[l]) for l in (1, 2, 3, 4)]} ({time.time() - t0:.0f}s)')
            return lets
    return None


def run(R, targets, log=print, t2=T2, extra=(), Rx=1):
    """extra: list of (word M in N3, its image); their conjugates by the ball of radius Rx are folded first"""
    r = image(t2, 'rho5phi')
    t0 = time.time()
    F = Folder(); gens = []; seen = set()
    rels = [(x, M) for (M, x) in extra] + [(r, t2)]
    for ji, (rel, M) in enumerate(rels):
        RR = Rx if ji < len(extra) else R
        for g in ball(RR):
            for s in (1, -1):
                x = gmul(gmul(g, gpow(rel, s), P), ginv(g, P), P)
                cw = to_h2(x)
                assert cw is not None, 'conjugate not in H2'
                k = tuple(cw)
                if not k or k in seen or tuple(finv(cw)) in seen: continue
                seen.add(k); gens.append((g, s, cw, ji))
                if F.read(cw) is None: F.add_gen(list(cw))     # the Folder only certifies that they generate H2
        log(f'  after relator {ji} (radius {RR}): {len(gens)} generators, {F.nverts()} vertices ({time.time() - t0:.1f}s)')
    nv = F.nverts()
    full = nv == 1 and all(F.read([i]) is not None for i in (1, 2, 3, 4))
    log(f'  radius {R}: {len(gens)} independent conjugates folded, {nv} vertices, subgroup = H2: {full} ({time.time() - t0:.1f}s)')
    if not full: return None, gens
    lets = nielsen_letters([cw for (_, _, cw, _) in gens], log=log) if os.environ.get('NIELSEN', '1') == '1' else None
    if lets is not None:
        express = lambda cw: fred(fmul(*[lets[l] for l in cw])) if cw else []
    else:
        express, st = short_expressions(F, [cw for (_, _, cw, _) in gens])
    out = []
    for h in targets:
        cw = to_h2(h)
        if cw is None:
            log(f'  target {".".join(map(str, h))} is not in H2'); continue
        tw = express(cw)
        if tw is None: raise RuntimeError('no Nielsen expression')
        # tw: word in the generators (1-based indices); build the product of conjugates and its lift
        pf = []
        for l in tw:
            g, s, _, ji = gens[abs(l) - 1]
            pf.append((g, s if l > 0 else -s, ji))
        val = [0]
        for (g, s, ji) in pf: val = gmul(val, gmul(gmul(g, gpow(rels[ji][0], s), P), ginv(g, P), P), P)
        assert val == [k % P for k in h], ('proof value', val, h)
        m = red(''.join(red(lift(g, 'rho5phi') + (rels[ji][1] if s > 0 else inv(rels[ji][1])) + inv(lift(g, 'rho5phi')))
                        for (g, s, ji) in pf))
        assert image(m, 'rho5phi') == [k % P for k in h]
        sig = sum(s for (_, s, ji) in pf if ji == len(extra))
        log(f'  target {".".join(map(str, h))}: {len(pf)} conjugates (exponent sum {sig}), |m| = {len(m)} letters')
        out.append((h, m, pf))
    return out, gens


if __name__ == '__main__':
    outf, R = sys.argv[1], int(sys.argv[2])
    tg = [[int(x) for x in s.split('.')] for s in sys.argv[3:]] or [[1, 1, 0], [2, 2, 0], [3, 3, 0], [4, 4, 0]]
    extra = []
    if os.environ.get('EXTRA'):
        Rx = int(os.environ.get('RX', '1'))
        for ln in open(os.environ['EXTRA']):
            tk = ln.split()
            if len(tk) == 5 and tk[0] == 'M' and tk[1] == 'rho5phi':
                assert in_normal(cred(apply(BETA, tk[4])), 5), 'extra word not in N3'
                extra.append((tk[4], image(tk[4], 'rho5phi')))
    else: Rx = 1
    res, gens = run(R, tg, extra=extra, Rx=Rx)
    if res is None: print('FAILED: the conjugates at this radius do not generate H2'); sys.exit(1)
    with open(outf, 'w') as f:
        for (h, m, pf) in res:
            # membership of m in N3 (via frame 0: beta(m) in <<x^5 y^2>>), recomputed here
            assert in_normal(cred(apply(BETA, m)), 5), 'm not in N3'
            f.write(f'M rho5phi {".".join(map(str, h))} {len(m)} {m}\n')
    print('wrote', outf)
