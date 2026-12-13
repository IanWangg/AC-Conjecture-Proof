#!/usr/bin/env python3
"""Round 33, track e977: key test H (substitution-hub reflection import) on a closed r25orb component.

For every stored orbit (w1, w2) of canonical length <= LMAX and each relator H of it that is Aut-equivalent
to a Lemma-S hub H(A,B,e) = x^A y x^B y^{-e} (A, B != 0, |e| >= 1; detected as a 4-syllable word of this
shape in the Whitehead-minimal level of H), the script
  * lists every reading (A,B,e) and every a with (e-1)(a-B) - 2(A+B) = +-1 (unimodular substitution state),
    giving the T(2,|a+B|) relator t = phi(x^a y^-1 x^-B y^-1) in the orbit's own coordinates;
  * decides by a bounded bidirectional frozen BFS whether the orbit's partner c and t lie in one frozen family
    Fam(H, [c]) (a positive answer is an explicit AC path with H frozen; a negative answer is only 'not found
    within the partner cap');
  * if they do: computes the hidden reflection rho_t in U's frame, F rho_t F^-1 with F the stored frame,
    and compares it with the reference group (mod +-I, as r26junc does).
Output: one line per hub relator and per substitution partner.
Usage: python3 round33_e977_hubtest.py CKPT LMAX REF [--slack S] [--maxstates N]
"""
import sys, struct
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round33_e977_lib import *
from round29_bridges_ckptlist import unpack
from round32_mech2_anatomy import refl_matrix
from round33_e977_frozenbfs import neighbours
import re

def read_ckpt(fn, lmax=None):
    """keys/frames as dicts index -> value, only for orbits of canonical length <= lmax (memory: big closures)"""
    data = open(fn, 'rb').read()
    n = struct.unpack_from('<Q', data, 0)[0]
    off = 8 + 88
    offk = off
    offf = off + 16 * n
    offl = offf + 16 * n + 8 * n
    lens = data[offl:offl + n]
    idx = [i for i in range(n) if lmax is None or lens[i] <= lmax]
    keys = {i: struct.unpack_from('<QQ', data, offk + 16 * i) for i in idx}
    frames = {i: struct.unpack_from('<4i', data, offf + 16 * i) for i in idx}
    return n, keys, frames, lens

SHAPE = re.compile(r'^(x+|X+)(y|Y)(x+|X+)(y+|Y+)$')

def hub_readings(H):
    """list of (A, B, e, phi) with phi(x^A y x^B y^-e) ~ H^{+-1} (cyclic)"""
    m, a, ai = minimise_with_inverse(H)
    seen, loops = level_graph(m)
    out = []
    for k, (u, al, ali) in seen.items():
        for v in (u, inv(u)):
            for i in range(len(v)):
                r = v[i:] + v[:i]
                mo = SHAPE.match(r)
                if not mo:
                    continue
                A = len(mo.group(1)) * (1 if mo.group(1)[0] == 'x' else -1)
                B = len(mo.group(3)) * (1 if mo.group(3)[0] == 'x' else -1)
                s = mo.group(2)
                f = len(mo.group(4)) * (1 if mo.group(4)[0] == 'y' else -1)
                # r = x^A y^s x^B y^f ; normalise the single y to +1 by y -> Y
                if s == 'Y':
                    f = -f
                    flip = mk('x', 'Y')
                else:
                    flip = IDM
                e = -f
                if abs(e) < 1:
                    continue
                std = 'x' * A if A > 0 else 'X' * (-A)
                std = (('x' * A) if A > 0 else ('X' * -A)) + 'y' + (('x' * B) if B > 0 else ('X' * -B)) + (('Y' * e) if e > 0 else ('y' * -e))
                # al(m) ~ u ; a(H) ~ m  =>  (al o a)(H) ~ u ;  flip(std) ~ r (a rotation of u or u^-1)
                phi = compose(compose(flip, ali), ai)     # std -> flip(std)=r~u -> m -> H
                hh = cycred(subst(std, phi))
                if canon(hh) != canon(cycred(H)):
                    continue
                out.append((A, B, e, phi))
    # dedupe by (A,B,e)
    d = {}
    for A, B, e, phi in out:
        d.setdefault((A, B, e), phi)
    return [(A, B, e, phi) for (A, B, e), phi in d.items()]

def frozen_connected(H, c, t, L, maxstates):
    c, t = canon(cycred(c)), canon(cycred(t))
    if c == t:
        return True, 0
    side = {c: 0, t: 1}
    fr = [{c}, {t}]
    while fr[0] and fr[1]:
        k = 0 if len(fr[0]) <= len(fr[1]) else 1
        nf = set()
        for p in fr[k]:
            for q in neighbours(p, H):
                if len(q) > L:
                    continue
                s = side.get(q)
                if s is None:
                    side[q] = k; nf.add(q)
                elif s != k:
                    return True, len(side)
        fr[k] = nf
        if len(side) > maxstates:
            return None, len(side)
    return False, len(side)

def closure(gens):
    I = ((1, 0), (0, 1))
    S = {I}; fr = [I]
    while fr:
        nf = []
        for a in fr:
            for g in gens:
                b = mmul(a, g)
                if b not in S:
                    S.add(b); nf.append(b)
                    if len(S) > 200: return S
        fr = nf
    return S

def main():
    fn, lmax, ref = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    slack = int(sys.argv[sys.argv.index('--slack') + 1]) if '--slack' in sys.argv else 4
    maxst = int(sys.argv[sys.argv.index('--maxstates') + 1]) if '--maxstates' in sys.argv else 200000
    gens = [((-1, 0), (0, -1))]
    for g in ref.split(';'):
        a, b, c, d = map(int, g.split(','))
        gens.append(((a, b), (c, d)))
    D = closure(gens)
    print('# hub test %s lmax %d ref %s |D with -I| = %d slack %d' % (fn, lmax, ref, len(D), slack))
    n, keys, frames, lens = read_ckpt(fn, lmax)
    verbose = '--verbose' in sys.argv
    hubcache = {}; reflcache = {}; mscache = {}; bfscache = {}
    nh = 0; nsub = 0; nindD = 0; ntest = 0; nconn = 0; nout = 0
    hubclasses = {}
    for i in range(n):
        if lens[i] > lmax:
            continue
        w = unpack(*keys[i])
        F = ((frames[i][0], frames[i][1]), (frames[i][2], frames[i][3]))
        for j in (0, 1):
            H, c = cycred(w[j]), cycred(w[1 - j])
            if len(H) < 6:
                continue
            kH = canon(H)
            if kH not in hubcache:
                hubcache[kH] = hub_readings(H)
            rd = hubcache[kH]
            if not rd:
                continue
            if '--include-torus' not in sys.argv and classify(H).startswith('T('):
                # torus relators: their frozen families are covered by the Theorem-T teleport of R30
                continue
            nh += 1
            if kH not in mscache:
                mscache[kH] = min(minimal_set(H)[1])
            hubclasses.setdefault(mscache[kH], [0, lens[i]])[0] += 1
            for (A, B, e, phi) in rd:
                if e == 1:
                    continue
                for sgn in (1, -1):
                    num = sgn + 2 * (A + B)
                    if num % (e - 1):
                        continue
                    a = B + num // (e - 1)
                    if (a + B) % 2 == 0 or abs(a + B) < 3:
                        continue
                    tstd = (('x' * a) if a > 0 else ('X' * -a)) + 'Y' + (('X' * B) if B > 0 else ('x' * -B)) + 'Y'
                    t = cycred(subst(tstd, phi))
                    kt = canon(t)
                    if kt not in reflcache:
                        cl = classify(t)
                        reflcache[kt] = (cl, refl_matrix(t)[0] if cl.startswith('T(2,') else None)
                    cl, M = reflcache[kt]
                    # Lemma S: one move turns t into t' = x^(a+A) y^-(e+1) (same conjugacy class in G_H);
                    # when |a+A| = 2 (or |e+1| = 2) t' is a T(2,.) relator with its own hidden reflection.
                    aa, ee = a + A, e + 1
                    tpstd = (('x' * aa) if aa > 0 else ('X' * -aa)) + (('Y' * ee) if ee > 0 else ('y' * -ee))
                    tp = cycred(subst(tpstd, phi))
                    ktp = canon(tp)
                    if ktp not in reflcache:
                        clp = classify(tp)
                        reflcache[ktp] = (clp, refl_matrix(tp)[0] if clp.startswith('T(2,') else None)
                    clp, Mp = reflcache[ktp]
                    if M is None and Mp is None:
                        continue
                    nsub += 1
                    Rs = []
                    for MM in (M, Mp):
                        if MM is not None:
                            Mm = (tuple(MM[0]), tuple(MM[1]))
                            Rs.append(mmul(mmul(F, Mm), minv(F)))
                    Rout = [RR for RR in Rs if RR not in D]
                    R = Rout[0] if Rout else Rs[0]
                    if Mp is not None:
                        cl = cl + " t'=" + tp + ' ' + clp
                    head = 'orbit %d len %d (%s, %s) hub[%d] (A,B,e)=(%d,%d,%d) a=%d t=%s %s rho_U=%s' % (
                        i, lens[i], w[0], w[1], j, A, B, e, a, t, cl, R)
                    if R in D:
                        nindD += 1
                        if verbose:
                            print(head, 'in D (membership not tested)')
                        continue
                    ntest += 1
                    L = max(len(c), len(t)) + slack
                    bk = (kH, canon(c), kt)
                    if bk not in bfscache:
                        bfscache[bk] = frozen_connected(H, c, t, L, maxst)
                    else:
                        continue
                    ok, ns = bfscache[bk]
                    if ok:
                        nconn += 1; nout += 1
                    print(head, 'OUTSIDE D; t in Fam(H,[c]): %s (%d states, partner cap %d)' % (ok, ns, L), flush=True)
    print('# hub classes met (class rep: occurrences, first canonical length):')
    for k, v in sorted(hubclasses.items(), key=lambda kv: kv[1][1]):
        print('#   %s : %d, first at %d' % (k, v[0], v[1]))
    print('# hub relator occurrences %d; unimodular T(2,.) substitution partners %d: rho_U in D %d, outside D %d (BFS-tested), in the family %d -> rho outside D realised: %d' % (nh, nsub, nindD, ntest, nconn, nout))

if __name__ == '__main__':
    main()
