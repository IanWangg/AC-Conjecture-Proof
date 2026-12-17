"""Round 55 twfam: explicit members of W_t with a prescribed third partner (t2, beta, P'), extending Round 54's exact
construction (round54_twfam_build.py) in two ways:
  * SHORT RELATOR ATOMS: for a side group Gbar5/H_i with a short relator s_i (C2: a; D10: (ab)^2; A5: (ab)^3 or (a^2b)^3)
    an element m of N3 = <<t2>> with image EXACTLY s_i is found once (Round 54's beam search exact_elem, wider beam);
    the atoms g^[n_s, m]g^-1 then have short images and generate K_i = [Gbar5, H_i] at radius 1 (Round 54's atoms with
    m = t2 do not);
  * ONE-FACE SIDE-2 IDENTITY (option --face2): if C^e2 a^j r^s a^-j ~ V r^s in Gbar5 (V the side-2 image of w0, r = image
    of t2), the side-2 correction is the single commutator [t2^s, U], rho5phi(U) = H^-1 a^j (round55_twfam_s3.py).
  * CONJUGATOR BALL (option --Rg RG): h = C0^-1 g X g^-1 for all g of the ball of radius RG (side_g), not only rotations.
usage: python3 experiments/round55_twfam_build.py OUTFILE t2:X:Y:IX:IY:P' EPS3 K [--m1 nf,..] [--m2 nf,..] [--face2] [--R R]
       [--Rg RG] [--mw1 FILE] [--mw2 FILE] [--not2side1] [--not2side2]
       (FILE: N3 words from round55_twfam_nfind.py, for side 1 / side 2; --not2sideI: atoms on side I without m = t2)
  nf = normal form a^k0 b a^k1 ... b a^kn written as k0.k1.....kn (e.g. 1.1.0 = abab, 1 = a)"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, ab, det, image, gmul, ginv, PHI, C5, C7, member, in_normal
import round54_twfam_build as B54
from round54_twfam_exact import exact_elem
import round55_twfam_s3 as S3

def in_N3(u, beta, Pp):
    return in_normal(cred(apply(beta, u)), Pp)

def side_g(name, w0, target_cls, nS, M3, R, Rg, log, tag):
    """Round 54's side() (round54_twfam_build.side), except that h = C0^-1 g X g^-1 is tried for every conjugator g in the
    ball of radius Rg of Gbar5 (not only the rotations of the target word X): when the quotient Gbar5/K is large (A5 side:
    |Gbar5/K| = 1200) the conjugacy C0 ~ X mod K need not be realised by a rotation."""
    P = 5
    t0 = time.time()
    F = B54.Folder()
    cand = {}
    nSp = [red(ns * j) for ns in nS for j in range(1, 5)]
    for g in B54.ball(R):
        gh = B54.lift(g, name)
        for ns in nSp:
            for m in M3:
                for A in (red(gh + B54.comm(ns, m) + inv(gh)), red(gh + B54.comm(m, ns) + inv(gh))):
                    cw = B54.to_c(image(A, name))
                    if not cw: continue
                    key = tuple(cw)
                    if key not in cand or len(cand[key]) > len(A): cand[key] = A
    keys_ = sorted(cand, key=lambda k: (len(k), len(cand[k])))
    atoms = [cand[k] for k in keys_]
    for k in keys_: F.add_gen(list(k))
    express, st = B54.short_expressions(F, [list(k) for k in keys_])
    log(f'  [{tag}] {len(atoms)} atoms, radius {R}, folded graph: {F.nverts()} vertices ({time.time() - t0:.1f}s)')
    V = image(w0, name)
    q0, C0 = B54.cyc_form(V, P)
    tg = B54.cyc_form(target_cls, P)[1]
    best = None; ntried = 0
    for g in B54.ball(Rg):
        X = gmul(gmul(g, tg, P), ginv(g, P), P)
        h = gmul(ginv(C0, P), X, P)
        if (len(h) - 1) % 2 or sum(h) % P: continue
        ntried += 1
        tw = express(B54.to_c(h))
        if tw is None: continue
        if best is None or len(tw) < len(best[0]): best = (tw, h)
    if best is None:
        log(f'  [{tag}] h not in the generated subgroup for any of {ntried} conjugators (ball radius {Rg})'); return None
    tw, h = best
    log(f'  [{tag}] h has {len(h) - 1} b, atom word length {len(tw)} ({ntried} conjugators tried)')
    n = red(''.join(atoms[l - 1] if l > 0 else inv(atoms[-l - 1]) for l in tw))
    assert image(n, name) == h, 'realisation mismatch'
    L0 = B54.lift(q0, name)
    return red(L0 + n + inv(L0))

def build(spec, e3, k, m1t, m2t, face2, R, log=print, beam=200, depth=8, Rg=0, extra=None, not2=()):
    t2, X, Y, IX, IY, Pp = spec.split(':'); Pp = int(Pp)
    beta = (X, Y)
    c = C5 if Pp == 5 else C7
    d2 = red(apply((IX, IY), c)); assert cred(apply(beta, d2)) == cred(c)
    w0 = cred((d2 if e3 == 1 else inv(d2)) + (t2 * k if k >= 0 else inv(t2) * (-k)))
    e1 = det(ab(w0), (5, 2)); e2 = det(ab(apply(PHI, w0)), (5, 2))
    log(f'spec {spec} row ({e3},{k}): |w0| = {len(w0)}, e1 = {e1}, e2 = {e2}')
    t0 = time.time()
    na, nb, ma, mb = B54.ingredients()
    M = {}
    for side, name, tl in ((1, 'rho5', m1t), (2, 'rho5phi', m2t)):
        M[side] = ([] if side in not2 else [t2]) + [m for (s_, m) in (extra or []) if s_ == side]
        for want in tl:
            m = exact_elem(t2, name, want, beam, depth)
            if m is None:
                log(f'  [side {side}] no N3 element with image {want} found'); continue
            assert in_N3(m, beta, Pp) and image(m, name) == [x % 5 for x in want]
            M[side].append(m)
            log(f'  [side {side}] N3 element with {name}-image {want}: {len(m)} letters ({time.time() - t0:.0f}s)')
    C = image(C5, 'rho5')
    n2 = None
    if face2:
        n2 = S3.side2_explicit(w0, t2, na, nb, e2, log)
    if n2 is None:
        n2 = (side_g('rho5phi', w0, C if e2 == 1 else ginv(C, 5), [na, nb], M[2], R, Rg, log, 'side 2') if Rg else
              B54.side('rho5phi', w0, C if e2 == 1 else ginv(C, 5), [na, nb], M[2], R, log, 'side 2'))
    if n2 is None: return None
    w1 = red(w0 + n2)
    n1 = (side_g('rho5', w1, C if e1 == 1 else ginv(C, 5), [ma, mb], M[1], R, Rg, log, 'side 1') if Rg else
          B54.side('rho5', w1, C if e1 == 1 else ginv(C, 5), [ma, mb], M[1], R, log, 'side 1'))
    if n1 is None: return None
    w = cred(w1 + n1)
    log(f'  member: |w| = {len(w)}, ab = {ab(w)} ({time.time() - t0:.0f}s)')
    return w

def parse_nf(s): return [[int(x) for x in t.split('.')] for t in s.split(',') if t]

if __name__ == '__main__':
    out, spec, e3, k = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    a = sys.argv[5:]
    m1t = parse_nf(a[a.index('--m1') + 1]) if '--m1' in a else []
    m2t = parse_nf(a[a.index('--m2') + 1]) if '--m2' in a else []
    R = int(a[a.index('--R') + 1]) if '--R' in a else 1
    Rg = int(a[a.index('--Rg') + 1]) if '--Rg' in a else 0
    extra = []
    for opt, s_ in (('--mw1', 1), ('--mw2', 2)):
        if opt in a:     # words written by round55_twfam_nfind.py (lines: M name nf len word); membership re-checked
            t2_, X_, Y_, IX_, IY_, Pp_ = spec.split(':')
            for ln in open(a[a.index(opt) + 1]):
                tk = ln.split()
                if len(tk) == 5 and tk[0] == 'M' and tk[1] == ('rho5' if s_ == 1 else 'rho5phi'):
                    assert in_N3(tk[4], (X_, Y_), int(Pp_)); extra.append((s_, tk[4]))
    not2 = tuple(sd for sd, opt in ((1, '--not2side1'), (2, '--not2side2')) if opt in a)   # drop m = t2 itself on that side
    w = build(spec, e3, k, m1t, m2t, '--face2' in a, R, Rg=Rg, extra=extra, not2=not2)
    if w is None: print('FAILED'); sys.exit(1)
    t2, X, Y, IX, IY, Pp = spec.split(':')
    c = C5 if Pp == '5' else C7
    k1 = member(w, C5, 'rho5'); k2 = member(apply(PHI, w), C5, 'rho5')
    k3 = member(cred(apply((X, Y), w)), c, 'rho5' if Pp == '5' else 'rho7')
    print(f'MEMBER {spec} row ({e3},{k}) |w| = {len(w)} ab = {ab(w)} keys (w in C5, phi(w) in C5, beta(w) in C{Pp}) = {k1, k2, k3}')
    open(out, 'w').write(w + '\n')
