"""Round 54 twfam: explicit member of W_t with a prescribed third partner (t2, beta, P'), by the exact construction of
round54_twfam_exact.py (Theorem C, steps (A)-(C), with Stallings folding instead of steering).
usage: python3 experiments/round54_twfam_build.py OUTFILE t2:X:Y:IX:IY:P' EPS3 K [RADIUS] [NM]
  (beta = (x -> X, y -> Y), beta^-1 = (x -> IX, y -> IY); row (eps3, k) of results/round53_twfam_census.txt)"""
import sys, os, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import (red, cred, inv, apply, ab, det, comm, image, gmul, ginv, MAPS, cyc_exps, necklace,
                               T, t, PHI, C5, C7, in_NT, in_Nt, member)
from round53_twfam_nsearch import lift, cyc_form
from round54_twfam_exact import to_c, c_to_nf, Folder, exact_elem, short_elems, fred, finv, fmul, short_expressions

def ball(R, P=5):
    out = [[k] for k in range(P)]
    for n in range(1, R + 1):
        for ks in itertools.product(range(P), *([range(1, P)] * (n - 1)), range(P)):
            out.append(list(ks))
    return out

def in_N3_spec(u, beta, P2):
    from round53_twfam_lib import in_normal
    return in_normal(cred(apply(beta, u)), P2)

def side(name, w0, target_cls, nS, M3, R, log, tag):
    """returns an explicit word n (product of conjugates of atoms g^[n_s, m]g^-1) with image(w0 n, name) ~ target_cls"""
    P = 5
    t0 = time.time()
    atoms = []
    F = Folder()
    cand = {}
    nSp = []
    for ns in nS:
        for j in range(1, 5):
            nSp.append(red(ns * j))
    for g in ball(R):
        gh = lift(g, name)
        for ns in nSp:
            for m in M3:
                for A in (red(gh + comm(ns, m) + inv(gh)), red(gh + comm(m, ns) + inv(gh))):
                    cw = to_c(image(A, name))
                    if not cw: continue
                    key = tuple(cw)
                    if key not in cand or len(cand[key]) > len(A): cand[key] = A
    keys_ = sorted(cand, key=lambda k: (len(k), len(cand[k])))
    for key in keys_:
        atoms.append(cand[key]); F.add_gen(list(key))
    express, st = short_expressions(F, [list(k) for k in keys_])
    log(f'  [{tag}] Schreier generators {st[0]}, deduced {st[2]}, total expression length {st[3]} (tags alone {st[4]})')
    log(f'  [{tag}] {len(atoms)} atoms, radius {R}, folded graph: {F.nverts()} vertices ({time.time() - t0:.1f}s)')
    V = image(w0, name)
    q0, C0 = cyc_form(V, P)
    tg = cyc_form(target_cls, P)[1]
    n1 = len(tg) - 1
    e = tg[1:]
    best = None
    for r in range(n1):
        er = e[r:] + e[:r]
        X = [0] + er
        h = gmul(ginv(C0, P), X, P)
        nb = len(h) - 1
        if nb % 2 or sum(h) % P: continue
        cw = to_c(h)
        tw = express(cw)
        if tw is None: continue
        if best is None or len(tw) < len(best[0]): best = (tw, h, cw)
    if best is None:
        log(f'  [{tag}] h not in the generated subgroup'); return None
    tw, h, cw = best
    log(f'  [{tag}] h has {len(h) - 1} b, |c-word| = {len(cw)}, atom word length {len(tw)}')
    parts = []
    for l in tw:
        parts.append(atoms[l - 1] if l > 0 else inv(atoms[-l - 1]))
    n = red(''.join(parts))
    assert image(n, name) == h, 'realisation mismatch'
    L0 = lift(q0, name)
    n = red(L0 + n + inv(L0))
    return n

_ING = None
EXACT3 = os.environ.get('EXACT3', '0') == '1'
def ingredients():
    """N_T elements with rho5phi-images a, b and N_t elements with rho5-images a, b (exact), computed once"""
    global _ING
    if _ING is None:
        _ING = (exact_elem(T, 'rho5phi', [1]), exact_elem(T, 'rho5phi', [0, 0]),
                exact_elem(t, 'rho5', [1]), exact_elem(t, 'rho5', [0, 0]))
    return _ING

def build(spec, eps3, k, R=1, NM=3, log=print):
    t2, X, Y, IX, IY, Pp = spec.split(':'); Pp = int(Pp)
    beta, binv = (X, Y), (IX, IY)
    assert apply(beta, binv[0]) == 'x' and apply(beta, binv[1]) == 'y', 'not an automorphism'
    c = C5 if Pp == 5 else C7
    d2 = red(apply(binv, c)); assert cred(apply(beta, d2)) == cred(c)
    w0 = cred((d2 if eps3 == 1 else inv(d2)) + (t2 * k if k >= 0 else inv(t2) * (-k)))
    e1 = det(ab(w0), (5, 2)); e2 = det(ab(apply(PHI, w0)), (5, 2))
    log(f'spec {spec} row eps3={eps3} k={k}: |w0| = {len(w0)}, ab = {ab(w0)}, e1 = {e1}, e2 = {e2}')
    assert abs(e1) == 1 and abs(e2) == 1
    t0 = time.time()
    # exact generators of the images of N_T (side 2) and N_t (side 1)
    na, nb_, ma, mb = ingredients()
    assert na and nb_ and ma and mb
    assert in_NT(na) and in_NT(nb_) and in_Nt(ma) and in_Nt(mb)
    log(f'  N_T elements with rho5phi-image a, b: {len(na)}, {len(nb_)} letters; N_t elements with rho5-image a, b: {len(ma)}, {len(mb)} ({time.time() - t0:.1f}s)')
    M2 = [t2] + short_elems(t2, 'rho5phi', NM, 4, 60, 4)
    M1 = [t2] + short_elems(t2, 'rho5', NM, 4, 60, 4)
    if EXACT3:
        for nm, MM in (('rho5phi', M2), ('rho5', M1)):
            for want in ([1], [0, 0]):
                try:
                    e_ = exact_elem(t2, nm, want, 60, 5)
                except Exception:
                    e_ = None
                if e_: MM.append(e_)
    for m in M1 + M2: assert in_N3_spec(m, beta, Pp)
    log(f'  N3 elements: side 2 images {[cyc_exps(image(m, "rho5phi"), 5)[0] for m in M2]}, side 1 images {[cyc_exps(image(m, "rho5"), 5)[0] for m in M1]} ({time.time() - t0:.1f}s)')
    C = image(C5, 'rho5'); Ci = ginv(C, 5)
    tg2 = C if e2 == 1 else Ci; tg1 = C if e1 == 1 else Ci
    n2 = side('rho5phi', w0, tg2, [na, nb_], M2, R, log, 'side 2')
    if n2 is None and R < 2: n2 = side('rho5phi', w0, tg2, [na, nb_], M2, R + 1, log, 'side 2')
    if n2 is None: return None
    n1 = side('rho5', w0, tg1, [ma, mb], M1, R, log, 'side 1')
    if n1 is None and R < 2: n1 = side('rho5', w0, tg1, [ma, mb], M1, R + 1, log, 'side 1')
    if n1 is None: return None
    w = cred(w0 + n2 + n1)
    log(f'  member: |w| = {len(w)}, ab = {ab(w)} ({time.time() - t0:.1f}s)')
    return w

if __name__ == '__main__':
    out, spec, eps3, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    R = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    NM = int(sys.argv[6]) if len(sys.argv) > 6 else 3
    w = build(spec, eps3, k, R, NM)
    if w:
        t2, X, Y, IX, IY, Pp = spec.split(':')
        c = C5 if int(Pp) == 5 else C7
        k1 = member(w, C5, 'rho5'); k2 = member(apply(PHI, w), C5, 'rho5')
        bw = cred(apply((X, Y), w))
        k3 = member(bw, c, 'rho5' if int(Pp) == 5 else 'rho7')
        print(f'keys (w in C5, phi(w) in C5, beta(w) in C{Pp}) = {k1, k2, k3}')
        open(out, 'w').write(w + '\n')
