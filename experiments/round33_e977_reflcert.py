#!/usr/bin/env python3
"""Round 33, track e977: certificate of a reflection import (hidden reflection of a T(2,n) relator reached
by an explicit AC path).

Input: r25orb output (run with --load CKPT --seeds FILE --explain N) containing kind-2 blocks (seed
coincidences) whose PATH2 is the engine's tree path from the source U to the stored orbit of a state that
contains a T(2,n) relator t.  The SOURCE / SRCCANON lines are supplied separately (they are not printed
after --load).  For the chosen block the script
  1. replays the tree path with round25_c4_chain2cert.run_edges (independent word arithmetic): an explicit
     AC path P : U -> V, V = (t, H) exactly;
  2. builds psi with psi(x^n y^2) ~ t^{+-1} (Whitehead reduction + level search) and the hidden reflection
     rho = psi o beta_n o psi^{-1}, beta_n : x -> x, y -> y^{-1} x^{-n};
  3. writes rho(H) = H * prod_k g_k t^{d_k} g_k^{-1} explicitly (beta_n(y) = y s^{-1}, s = x^n y^2) and
     performs these multiplications as AC moves (t frozen), then conjugates/inverts t into rho(t);
  4. appends rho(P) reversed: rho(V) -> rho(U).
The result is an AC certificate U -> rho(U) (coordinator format + elementary format), i.e. a certified
element mu(rho) of S^(U).  Both coordinator verifiers are run on it.
Usage: python3 round33_e977_reflcert.py ENGINE_OUT 'SOURCE w1,w2' 'SRCCANON ...' BLOCK OUTPREFIX
"""
import sys, os, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round25_c4_chain2cert as CC
from round33_e977_lib import minimise_with_inverse, compose, mk, subst, canon, cycred, classify, red, inv
import round32_mech2_reflverify as RV


def main():
    eng, srcline, canline, bidx, prefix = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    tmp = prefix + '_engine_with_source.txt'
    with open(tmp, 'w') as f:
        f.write(srcline.strip() + '\n' + canline.strip() + '\n')
        f.write(''.join(l for l in open(eng) if not (l.startswith('SOURCE') or l.startswith('SRCCANON'))))
    src, src_canon, blocks = CC.parse_output(tmp)
    os.unlink(tmp)
    blk = blocks[bidx]
    assert blk['kind'] == 2, blk['kind']
    P, gamma, key = CC.run_edges(src_canon, blk['path2'], src)
    V = list(P.r)
    cls = [classify(cycred(w)) for w in V]
    it = [k for k in (0, 1) if cls[k].startswith('T(2,')]
    assert it, cls
    it = it[0]; ih = 1 - it
    t = V[it]; H = V[ih]
    n = int(cls[it][4:-1])
    print('path U -> V: %d moves; V = (%s, %s); t = relator %d of type %s, |t| = %d' % (len(P.moves), V[0], V[1], it, cls[it], len(t)))
    # psi with psi(s) ~ t^{+-1}
    w1, m, mi = minimise_with_inverse(t)
    lam, lami = RV.level_find('x' * n + 'yy', canon(w1))
    psi = compose(lam, mi)
    psii = compose(m, lami)
    s = 'x' * n + 'yy'
    beta = mk('x', 'Y' + 'X' * n)
    rho = compose(compose(psii, beta), psi)      # first psi^-1, then beta, then psi
    R = CC.Aut(rho['x'], rho['y'])
    print('rho: x ->', R.ix, ' y ->', R.iy, ' matrix', R.matrix())
    # explicit factorisation rho(H) = H * prod psi(f_k)
    u = red(subst(H, psii))
    assert red(subst(u, psi)) == H
    ps = red(subst(s, psi))                          # = d t^eps d^-1
    p, c = CC.core(ps)
    pt, ct = CC.core(t)                              # t = pt ct pt^-1
    eps = 1 if CC.cyc_eq(c, ct) else -1
    cte = ct if eps == 1 else inv(ct)
    assert CC.cyc_eq(c, cte)
    k0 = next(k for k in range(len(c)) if c[k:] + c[:k] == cte)  # c = a b, cte = b a
    a = c[:k0]
    d = red(p + a + inv(pt))
    tt = t if eps == 1 else inv(t)
    assert red(d + tt + inv(d)) == ps
    J = CC.Path(V)
    py = red(subst('y', psi))
    for k, l in enumerate(u):
        if l not in 'yY':
            continue
        ck = red(inv(u) + u[:k + 1])
        if l == 'y':          # e_k = s^-1 ; psi(e_k) = d t^-eps d^-1
            g = red(subst(ck, psi) + d); delta = -eps
        else:                 # e_k = y s Y ; psi(e_k) = psi(y) d t^eps d^-1 psi(y)^-1
            g = red(subst(ck, psi) + py + d); delta = eps
        J.conj(it, g)
        if delta == -1:
            J.inv(it)
        J.mul(ih, it)
        if delta == -1:
            J.inv(it)
        J.conj(it, inv(g))
        assert J.r[it] == t
    assert J.r[ih] == R(H), 'rho(H) not reached'
    J.make(it, R(t))
    assert J.r == [R(V[0]), R(V[1])]
    back = CC.reverse_moves(CC.apply_aut_moves(R, P.moves))
    moves = P.moves + J.moves + back
    final, peak = CC.replay(src, moves)
    tgt = [R(src[0]), R(src[1])]
    assert final == tgt, 'final mismatch'
    note = 'round33 e977: reflection import; path to the T(2,%d) relator %s (engine tree path, seed block %d), hidden reflection walk, rho(path) reversed' % (n, t, bidx)
    cc = CC.to_coordinator(src, moves, tgt, R, peak, note)
    with open(prefix + '.json', 'w') as f:
        json.dump(cc, f)
    with open(prefix + '_elem.json', 'w') as f:
        json.dump(CC.to_elementary(src, moves, tgt, R, note), f)
    print('certificate %s.json: %d moves (path %d, walk %d, back %d), peak %d, matrix %s' % (prefix, len(moves), len(P.moves), len(J.moves), len(back), peak, R.matrix()))
    for scr, fn in (('round24_coordinator_acverify.py', prefix + '.json'), ('round24_coordinator_chirality_replay.py', prefix + '_elem.json')):
        r = subprocess.run([sys.executable, '-B', os.path.join(HERE, scr), fn], capture_output=True, text=True)
        print('  %s: %s' % (scr, (r.stdout.strip().splitlines() or ['(no output)'])[-1][:300]), r.stderr.strip()[:200])


if __name__ == '__main__':
    main()
