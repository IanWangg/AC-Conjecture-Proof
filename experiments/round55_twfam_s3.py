"""Round 55 twfam: survivor 3 (t2 = XXYXYXXYxyxyxxyxyxY, P' = 5) has members.
Key identity (side 2, Gbar5 = <a> * <b>, a^5 = b^2 = 1): with C = rho5(c5), r = rho5phi(t2), D = rho5phi(d2) (frame 0),
    C * (a r a^-1)  is conjugate in Gbar5 to  D  (an annular diagram with ONE r-face),
so D r^-1 ~ C in Gt2 = Gbar5/[Gbar5, <<r>>] (r central): Theorem C's side-2 condition for the row (eps3, k, e2) = (1, -1, 1).
Explicitly D r^-1 = (H^-1 C H) [H^-1 a, r] with H from conjugacy_witness(), so the side-2 correction is the single
commutator n2 = [t2, U] in [N3, N_T] with rho5phi(U) = H^-1 a (U a word in N_T elements with images a, b).
Side 1 (Gbar5/H1 = D10, Schur multiplier 0) uses Round 54's atom folding.  Output: the member word and its three keys.
usage: python3 experiments/round55_twfam_s3.py OUTFILE [FRAME] [ROW] [RADIUS]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, ab, det, comm, image, gmul, ginv, PHI, C5, member, cyc_exps, necklace
import round54_twfam_build as B54
from round53_twfam_nsearch import lift
from round55_twfam_cent import specs, rows, gpow
P = 5

def canon(g):
    """g = h c h^-1 with c = b a^e1 b a^e2 ... b a^en (all e_i != 0) or c = a^k; returns (h, c) as normal forms"""
    h = [0]; g = list(g)
    while True:
        n = len(g) - 1
        if n == 0: return h, g
        k0 = g[0] % P
        if k0:
            h = gmul(h, [k0], P); g = [0] + g[1:-1] + [(g[-1] + k0) % P]
            if len(g) == 2: g = [0, g[1]]
        if g[-1] % P == 0:            # g = b ... b : conjugate by b
            h = gmul(h, [0, 0], P); g = g[1:-1] if len(g) > 2 else [0]
            if not g: g = [0]
            continue
        return h, g

def conjugacy_witness(u, v):
    """H with H v H^-1 = u in Gbar5 (u, v conjugate), or None"""
    hu, cu = canon(u); hv, cv = canon(v)
    if len(cu) != len(cv): return None
    if len(cu) == 1:
        return gmul(hu, ginv(hv, P), P) if cu[0] % P == cv[0] % P else None
    n = len(cu) - 1
    for j in range(n):
        R = [0] + cu[1:j + 1] if j else [0]
        R = gmul([0], [0] + cu[1:j + 1], P) if j else [0]
        # c_u^(j) = R^-1 c_u R  (rotation by j syllable pairs); R = b a^e1 ... b a^ej
        Rj = [0]
        for i in range(1, j + 1): Rj = gmul(Rj, [0, cu[i]], P)
        cj = gmul(gmul(ginv(Rj, P), cu, P), Rj, P)
        if cj == cv:
            H = gmul(gmul(hu, Rj, P), ginv(hv, P), P)
            assert gmul(gmul(H, v, P), ginv(H, P), P) == [x % P for x in u]
            return H
    return None

def lift_T(g, na, nb):
    """word U in N_T with rho5phi(U) = g exactly (na, nb: N_T elements with images a, b)"""
    out = ''
    for i, k in enumerate(g):
        if i: out += nb
        out += na * (k % P)
    return red(out)

def side2_explicit(w0, t2, na, nb, e2, log):
    r = image(t2, 'rho5phi'); C = image(C5, 'rho5'); Ce = C if e2 == 1 else ginv(C, P)
    V = image(w0, 'rho5phi')
    for gk in range(5):
        for sg in (1, -1):
            # V * [g, r^sg]^-1 ~ Ce  <=>  V ~ Ce^H [..]: search g = H^-1 a^gk with Ce a^gk r^sg a^-gk ~ V r^sg-part
            x = gmul(gmul(gmul(Ce, [gk], P), gpow(r, sg), P), [(-gk) % P], P)     # Ce * a^gk r^sg a^-gk
            # want V = H^-1 x H r^-sg ... i.e. V r^sg ~ x
            Vs = gmul(V, gpow(r, sg), P)
            H = conjugacy_witness(x, Vs)          # H Vs H^-1 = x  ->  Vs = H^-1 x H
            if H is None: continue
            Hi = ginv(H, P)
            g = gmul(Hi, [gk], P)                 # V = Vs r^-sg = (H^-1 Ce H) [H^-1 a^gk, r^sg]
            lhs = gmul(gmul(gmul(Hi, Ce, P), H, P), gmul(gmul(gmul(g, gpow(r, sg), P), ginv(g, P), P), gpow(r, -sg), P), P)
            assert lhs == V, 'identity check'
            U = lift_T(g, na, nb)
            assert image(U, 'rho5phi') == g
            t2s = t2 if sg == 1 else inv(t2)
            n2 = comm(t2s, U)                     # rho5phi(n2) = [r^sg, g] = [g, r^sg]^-1
            log(f'  [side 2] one-face identity: Ce a^{gk} r^{sg} a^-{gk} ~ V r^{sg}; |H| = {len(H) - 1} b; |U| = {len(U)}, |n2| = {len(n2)}')
            return n2
    return None

def build(spec, e3, k, R=1, log=print):
    t2, X, Y, IX, IY, Pp = spec.split(':')
    d2 = red(apply((IX, IY), C5))
    w0 = cred((d2 if e3 == 1 else inv(d2)) + (t2 * k if k >= 0 else inv(t2) * (-k)))
    e1 = det(ab(w0), (5, 2)); e2 = det(ab(apply(PHI, w0)), (5, 2))
    log(f'spec {spec} row ({e3},{k}) e1 = {e1} e2 = {e2}, |w0| = {len(w0)}')
    na, nb, ma, mb = B54.ingredients()
    n2 = side2_explicit(w0, t2, na, nb, e2, log)
    if n2 is None: log('  [side 2] no one-face identity'); return None
    w1 = red(w0 + n2)
    assert member(apply(PHI, w1), C5, 'rho5'), 'side 2 key'
    M1 = [t2] + B54.short_elems(t2, 'rho5', 3, 4, 60, 4)
    C = image(C5, 'rho5'); tg1 = C if e1 == 1 else ginv(C, P)
    n1 = B54.side('rho5', w1, tg1, [ma, mb], M1, R, log, 'side 1')
    if n1 is None and R < 2: n1 = B54.side('rho5', w1, tg1, [ma, mb], M1, R + 1, log, 'side 1')
    if n1 is None: return None
    w = cred(w1 + n1)
    return w

if __name__ == '__main__' and sys.argv[1] != '--cert':
    out = sys.argv[1]
    fi = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    ri = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    R = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    t2 = 'XXYXYXXYxyxyxxyxyxY'
    spec = specs(t2)[fi]
    d2, rws = rows(spec)
    e3, k, e1, e2 = rws[ri]
    t0 = time.time()
    w = build(spec, e3, k, R)
    if w is None: print('FAILED'); sys.exit(1)
    _, X, Y, IX, IY, Pp = spec.split(':')
    k1 = member(w, C5, 'rho5'); k2 = member(apply(PHI, w), C5, 'rho5'); k3 = member(cred(apply((X, Y), w)), C5, 'rho5')
    print(f'MEMBER {spec} row ({e3},{k}) |w| = {len(w)} ab = {ab(w)} keys (w in C5, phi(w) in C5, beta(w) in C5) = {k1, k2, k3} ({time.time() - t0:.0f}s)')
    open(out, 'w').write(w + '\n')

# ---------------------------------------------------------------------------------------------------------------------
# Side corrections by folding with NORMAL-CLOSURE COMPLETION (Round 54's atoms at radius R do not generate K_i in the
# D10 cases): conjugates x A x^-1 (x in {a, b, a^-1}) of generators A are added until the generated subgroup of
# Gbar5' = F(c1..c4) is normal in Gbar5 (then it is K_i = [Gbar5, H_i], which the atoms normally generate), or until the
# folded graph has `index` vertices.
from round54_twfam_exact import to_c, c_to_nf, Folder, short_expressions, fmul, finv
from round53_twfam_nsearch import cyc_form

def side_closed(name, w0, target_cls, nS, M3, index, log, tag, maxgen=4000):
    t0 = time.time()
    nSp = [red(ns * j) for ns in nS for j in range(1, 5)]
    F = Folder(); atoms = []; cws = []
    def add(cw, A):
        if F.read(cw) is not None: return False
        atoms.append(A); cws.append(cw); F.add_gen(list(cw)); return True
    for ns in nSp:
        for m in M3:
            for A in (comm(ns, m), comm(m, ns)):
                cw = to_c(image(A, name))
                if cw: add(cw, A)
    xs = [([1], lift([1], name)), ([4], lift([4], name)), ([0, 0], lift([0, 0], name))]
    qi = 0
    while qi < len(atoms) and len(atoms) < maxgen and F.nverts() > index:
        cw, A = cws[qi], atoms[qi]; qi += 1
        g = c_to_nf(cw)
        for xg, xl in xs:
            h = gmul(gmul(xg, g, P), ginv(xg, P), P)
            add(to_c(h), red(xl + A + inv(xl)))
    log(f'  [{tag}] {len(atoms)} generators after completion, folded graph {F.nverts()} vertices (target {index}) ({time.time() - t0:.1f}s)')
    express, st = short_expressions(F, [list(k) for k in cws])
    V = image(w0, name)
    q0, C0 = cyc_form(V, P)
    tg = cyc_form(target_cls, P)[1]
    e = tg[1:]
    best = None
    for rr in range(len(tg) - 1):
        er = e[rr:] + e[:rr]
        h = gmul(ginv(C0, P), [0] + er, P)
        if (len(h) - 1) % 2 or sum(h) % P: continue
        cw = to_c(h)
        tw = express(cw)
        if tw is None: continue
        if best is None or len(tw) < len(best[0]): best = (tw, h, cw)
    if best is None:
        log(f'  [{tag}] h not in the generated subgroup'); return None
    tw, h, cw = best
    log(f'  [{tag}] h has {len(h) - 1} b, |c-word| = {len(cw)}, atom word length {len(tw)}')
    n = red(''.join(atoms[l - 1] if l > 0 else inv(atoms[-l - 1]) for l in tw))
    assert image(n, name) == h, 'realisation mismatch'
    L0 = lift(q0, name)
    return red(L0 + n + inv(L0))

# ---------------------------------------------------------------------------------------------------------------------
# Certificate mode: for every frame and data row of survivor 3, an explicit identity in Gbar5
#     V * r^-k = Q * F1 * F2 * ... * Q^-1,   V = D^eps3 r^k (D = rho5phi(d2)),
# where exactly one factor is C^e2 and the others are conjugates g r^s g^-1 whose exponents sum to -k.  Modulo
# [Gbar5, <<r>>] (r central) this gives V = Q C^e2 Q^-1, i.e. Theorem C's side-2 condition (ii) for the row.
def nfstr(g): return '.'.join(str(x % P) for x in g)

def s3_identities():
    t2 = 'XXYXYXXYxyxyxxyxyxY'
    r = image(t2, 'rho5phi'); C = image(C5, 'rho5'); Ci = ginv(C, P)
    sp0 = specs(t2)[0]
    D0 = image(red(apply(tuple(sp0.split(':')[3:5]), C5)), 'rho5phi')
    A = [1]; Ai = [4]
    X = gmul(gmul(gmul(C, A, P), r, P), Ai, P)                    # C a r a^-1
    H = conjugacy_witness(X, D0); assert H is not None             # H D0 H^-1 = X          (I1)
    K0 = conjugacy_witness(ginv(D0, P), D0)                        # K0 D0 K0^-1 = D0^-1
    L = gmul(gmul(H, K0, P), ginv(H, P), P)                        # L X L^-1 = X^-1
    La = gmul(L, A, P)
    conj = lambda g, x: gmul(gmul(g, x, P), ginv(g, P), P)
    A1 = conj(A, ginv(r, P)); A2 = conj(La, ginv(r, P))
    assert conj(L, C) == gmul(gmul(A1, Ci, P), A2, P)              # L C L^-1 = A1 C^-1 A2   (I2)
    out = []
    for spec in specs(t2):
        d2, rws = rows(spec)
        D = image(d2, 'rho5phi')
        for (e3, k, e1, e2) in rws:
            V = gmul(gpow(D, e3), gpow(r, k), P)
            fac = None
            # candidate decompositions (base element B with D^e3 = Kc B Kc^-1, Q-prefix, factor list)
            cands = [(D0, ginv(H, P), [('C', 1), ('R', A, 1)]),            # D0 = H^-1 C (a r a^-1) H
                     (ginv(D0, P), ginv(H, P), [('R', A, -1), ('C', -1)]),  # D0^-1 = H^-1 (a r^-1 a^-1) C^-1 H
                     (C, ginv(L, P), [('R', A, -1), ('C', -1), ('R', La, -1)]),   # C = L^-1 A1 C^-1 A2 L
                     (Ci, ginv(L, P), [('R', La, 1), ('C', 1), ('R', A, 1)])]     # C^-1 = L^-1 A2^-1 C A1^-1 L
            for base, pre, fl in cands:
                ce = [f[1] for f in fl if f[0] == 'C']; rs = sum(f[2] for f in fl if f[0] == 'R')
                if ce != [e2] or rs != -k: continue
                Kc = conjugacy_witness(gpow(D, e3), base)
                if Kc is None: continue
                Q = gmul(Kc, pre, P); fac = fl
                break
            assert fac is not None
            prod = [0]
            for f in fac:
                prod = gmul(prod, (C if f[1] == 1 else Ci) if f[0] == 'C' else conj(f[1], gpow(r, f[2])), P)
            lhs = gmul(V, gpow(r, -k), P)
            assert conj(Q, prod) == lhs, 'identity'
            ce = [f[1] for f in fac if f[0] == 'C']; rs = sum(f[2] for f in fac if f[0] == 'R')
            assert ce == [e2] and rs == -k, (ce, e2, rs, k)
            out.append((spec, e3, k, e2, Q, fac))
    return out

def write_cert(path):
    with open(path, 'w') as f:
        f.write('# Round 55 twfam: survivor 3 (t2 = XXYXYXXYxyxyxxyxyxY, P\' = 5): Theorem C side-2 identities in Gbar5 = <a> * <b>\n')
        f.write('# (a^5 = b^2 = 1).  nf k0.k1.....kn = a^k0 b a^k1 b ... b a^kn.  r = rho5phi(t2), C = rho5(c5), D = rho5phi(d2),\n')
        f.write('# rho5phi: x -> b a^2, y -> a; rho5: x -> a, y -> b; d2 = beta^-1(c5).  ROW spec eps3 k e2 Q factors claims\n')
        f.write('#   (D^eps3 r^k) r^-k = Q * prod(factors) * Q^-1 in Gbar5, factors C^e2 (once) and g r^s g^-1 (sum s = -k),\n')
        f.write('# hence D^eps3 r^k ~ C^e2 in Gbar5/[Gbar5, <<r>>].  check: python3 experiments/round55_twfam_check.py s3 THISFILE\n')
        for (spec, e3, k, e2, Q, fac) in s3_identities():
            fs = ';'.join(f'C:{fc[1]}' if fc[0] == 'C' else f'R:{nfstr(fc[1])}:{fc[2]}' for fc in fac)
            f.write(f'ROW {spec} {e3} {k} {e2} {nfstr(Q)} {fs}\n')

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == '--cert':
    write_cert(sys.argv[2]); print('written', sys.argv[2])
