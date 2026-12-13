#!/usr/bin/env python3
"""Round 27 (track newcand): copy-modify of experiments/round26_families_cert.py.
Changes: the elementary certificate is streamed to <out>_elem.json.gz (bounded cancellation
buffer, no in-memory list of all elementary moves), so that long partners (112-136 letters)
fit in memory; --coord-only skips the elementary file.  The construction is unchanged.

Original docstring follows.
Round 26 (track families): compile a torus-skeleton escape into an explicit ordinary AC
certificate U ~AC H(U) for an automorphism H, where mu(H) is the hidden reflection of a torus
family met by U's AC class.

Construction (all identities are exact free-group identities, asserted by free reduction):
  U = (r, s) with r a torus relator: theta(r) is a rotation of R^{+-1}, R = x^P y^Q.
  The skeleton search found a word v (in theta-coordinates) that is conjugate, in
  G = <x,y | R>, to s_hat^{eps} (s_hat = theta(s)) up to the automorphism iota (x->X, y->Y)
  of G, and that is itself a T(2,n) word.
  Path A (frozen moves of the r-family, theta-coordinates):
     (r_hat, s_hat) -> (r_hat, v)   using v = g s_hat^eps g^-1 * prod h_k R^{e_k} h_k^-1,
     the witness computed by a normal form for G with explicit relator bookkeeping.
  Step B (frozen moves of the v-family): with phi(v) a rotation of R_n^{+-1}, R_n = x^n y^2,
     and beta: x->x, y->Y X^n (beta(y) = y R_n^-1, so beta induces the identity on
     <x,y|R_n>), h = phi^-1 beta phi satisfies h(v) ~ v^{+-1} and h(w) = w * N(w) with
     N(w) an explicit product of conjugates of v^{+-1}.  Moves: r_hat -> h(r_hat), v -> h(v).
  Path C: h applied to the reverse of path A, ending at h(theta(U)).
  Everything is transported back by theta^-1, giving U -> H(U), H = theta^-1 h theta.
Output: a coordinator-format certificate (round24_coordinator_acverify) and an elementary one
(ordinary-ac-elementary-v1, replayed by round24_coordinator_chirality_replay.py).

Usage:
  python3 -B experiments/round26_families_cert.py --source xxxyXYXy,xyyyyxYYY --torus 0 \
      --partner <v> --out certificates/round26_families_u17_escape
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import round24_chirality_tools as T  # noqa: E402

red, cred, inv, apply, compose, matrix = T.red, T.cred, T.inv, T.apply, T.compose, T.matrix
ID = T.ID


def iota(w):
    return w.swapcase()


# ------------------------------------------------------------------ torus type with recorded sequence
def wh_min_seq(r):
    r = cred(r)
    seq = []
    while True:
        best = None
        for k, W in enumerate(T.WH):
            a = cred(apply(W, r))
            if len(a) < len(r) and (best is None or len(a) < len(best[1])):
                best = (k, a)
        if best is None:
            return r, seq
        r = best[1]
        seq.append(('wh', best[0]))


def gen_aut(g):
    return T.WH[g[1]] if g[0] == 'wh' else T.PERMS[g[1]]


def gen_aut_inv(g):
    return T.WH_INV[g[1]] if g[0] == 'wh' else T.perm_inverse(T.PERMS[g[1]])


def seq_to_aut(seq):
    th = ID
    for g in seq:
        th = compose(gen_aut(g), th)
    return th


def seq_to_aut_inv(seq):
    th = ID
    for g in seq:
        th = compose(th, gen_aut_inv(g))
    return th


def torus_type_seq(r):
    """Same algorithm as round24_chirality_tools.torus_type, recording the generator
    sequence so that the inverse automorphism is explicit."""
    r1, seq0 = wh_min_seq(r)
    L = len(r1)
    seen = {T.canon_cyc(r1): seq0}
    queue = [r1]
    while queue:
        w = queue.pop()
        sq = seen[T.canon_cyc(w)]
        s = T.syllables(w)
        if len(s) == 2 and s[0][0] != s[1][0] and abs(s[0][1]) >= 2 and abs(s[1][1]) >= 2:
            a = s[0][1] if s[0][0] == 'x' else s[1][1]
            b = s[1][1] if s[0][0] == 'x' else s[0][1]
            P, Q = max(abs(a), abs(b)), min(abs(a), abs(b))
            target = 'x' * P + 'y' * Q
            for pi, p in enumerate(T.PERMS):
                if T.canon_cyc(apply(p, w)) == T.canon_cyc(target):
                    full = sq + [('perm', pi)]
                    th, thi = seq_to_aut(full), seq_to_aut_inv(full)
                    assert compose(th, thi) == ID and compose(thi, th) == ID
                    return P, Q, th, thi
        for k, W in enumerate(T.WH):
            w2 = cred(apply(W, w))
            if len(w2) == L and T.canon_cyc(w2) not in seen:
                seen[T.canon_cyc(w2)] = sq + [('wh', k)]
                queue.append(w2)
    return None


# ------------------------------------------------------------------ witnesses
# A witness is a list of (h, e) standing for the product  prod (h R^e h^-1)  in list order.
def wit_word(N, R):
    return red(''.join(h + (R if e == 1 else inv(R)) + inv(h) for h, e in N))


def wit_conj(N, c):
    """c N c^-1 term by term"""
    return [(red(c + h), e) for h, e in N]


def wit_inv(N):
    return [(h, -e) for h, e in reversed(N)]


def wit_simplify(N):
    out = []
    for h, e in N:
        if out and out[-1][0] == h and out[-1][1] == -e:
            out.pop()
        else:
            out.append((h, e))
    return out


def conj_witness(a, b):
    """(eta, c) with a = c b^eta c^-1 freely, or None"""
    a, b = red(a), red(b)

    def split(w):
        i = 0
        while 2 * i + 1 < len(w) and w[i] == T.INV[w[-1 - i]]:
            i += 1
        return w[:i], w[i:len(w) - i]
    p, a1 = split(a)
    q, b1 = split(b)
    for eta in (1, -1):
        bb = b1 if eta == 1 else inv(b1)
        if len(bb) != len(a1):
            continue
        for k in range(len(bb)):
            # bb = u t, a1 = t u  =>  a1 = u^-1 bb u
            u, t = bb[:k], bb[k:]
            if t + u == a1:
                qq = q if eta == 1 else q  # b^eta = q b1^eta q^-1
                c = red(p + inv(u) + inv(qq))
                assert red(c + (b if eta == 1 else inv(b)) + inv(c)) == a
                return eta, c
    return None


# ------------------------------------------------------------------ normal form in G_{P,Q} with witness
class TorusNF:
    """Normal form z^k W in G = <x,y | R>, R = x^P y^Q, z = x^P (central in G), W alternating
    with x-syllables x^a (1<=a<=P-1) and y-syllables y^b (1<=b<=Q-1).  For a word w it returns
    (k, syl, N) with  w = Z(k) W(syl) * wit(N)  freely, Z(k) = x^{Pk}."""

    def __init__(self, P, Q):
        self.P, self.Q = P, Q
        self.R = 'x' * P + 'y' * Q
        R, Pw, Qw = self.R, P, Q
        # single-letter commutator witnesses (see module docstring of the report)
        self.c_x = {'x': [], 'X': [], 'y': [('y' * (Qw - 1), -1), ('y' * Qw, 1)],
                    'Y': [('y' * (Qw + 1), -1), ('y' * Qw, 1)]}
        self.c_X = {'x': [], 'X': [], 'y': [('Y', 1), ('', -1)], 'Y': [('y', 1), ('', -1)]}
        xP, XP = 'x' * Pw, 'X' * Pw
        for a in 'xXyY':
            A = T.INV[a]
            assert red(A + XP + a + xP) == wit_word(self.c_x[a], R), a
            assert red(A + xP + a + XP) == wit_word(self.c_X[a], R), a

    def Z(self, k):
        return 'x' * (self.P * k) if k >= 0 else 'X' * (self.P * (-k))

    @staticmethod
    def W(syl):
        return ''.join(t * e for t, e in syl)

    def C(self, U, plus=True):
        """witness for U^-1 X^P U x^P (plus) or U^-1 x^P U X^P (not plus)"""
        tab = self.c_x if plus else self.c_X
        N = []
        for a in U:
            N = wit_conj(N, T.INV[a]) + tab[a]
        return N

    def nf(self, w):
        P, Q = self.P, self.Q
        k, syl, N = 0, [], []
        for c in w:
            N = wit_conj(N, T.INV[c])
            new = []
            last = syl[-1] if syl else None
            if c == 'x':
                if last and last[0] == 'x':
                    if last[1] + 1 < P:
                        last[1] += 1
                    else:
                        syl.pop()
                        new = self.C(self.W(syl), True)
                        k += 1
                else:
                    syl.append(['x', 1])
            elif c == 'X':
                if last and last[0] == 'x':
                    if last[1] >= 2:
                        last[1] -= 1
                    else:
                        syl.pop()
                else:
                    syl.append(['x', P - 1])
                    new = self.C(self.W(syl), False)
                    k -= 1
            elif c == 'y':
                if last and last[0] == 'y':
                    if last[1] + 1 < Q:
                        last[1] += 1
                    else:
                        syl.pop()
                        new = self.C(self.W(syl), False) + [('', 1)]
                        k -= 1
                else:
                    syl.append(['y', 1])
            elif c == 'Y':
                if last and last[0] == 'y':
                    if last[1] >= 2:
                        last[1] -= 1
                    else:
                        syl.pop()
                else:
                    syl.append(['y', Q - 1])
                    new = self.C(self.W(syl), True) + [('X' * P, -1)]
                    k += 1
            N = wit_simplify(new + N)
        return k, [tuple(s) for s in syl], N

    def check(self, w, k, syl, N):
        return red(w) == red(self.Z(k) + self.W(syl) + wit_word(N, self.R))

    def cyclic(self, w):
        """conjugate w until W is cyclically reduced: returns (a, w_c, k, syl, N) with w_c = a^-1 w a"""
        a = ''
        wc = red(w)
        while True:
            k, syl, N = self.nf(wc)
            if len(syl) >= 2 and syl[0][0] == syl[-1][0]:
                g = syl[0][0] * syl[0][1]
                a = red(a + g)
                wc = red(inv(g) + wc + g)
                continue
            return a, wc, k, syl, N


def explicit_conjugacy(nfo, s, v):
    """Find (eps, g, N) with v = g s^eps g^-1 * wit(N) freely (N over R), or None."""
    b, vc, kv, sylv, Nv = nfo.cyclic(v)
    for eps in (1, -1):
        se = s if eps == 1 else inv(s)
        a, sc, ks, syls, Ns = nfo.cyclic(se)
        if ks != kv or len(syls) != len(sylv):
            continue
        n = len(syls)
        for j in range(n):
            if list(syls[j:] + syls[:j]) == list(sylv):
                B = nfo.W(syls[:j])
                sr = red(inv(B) + sc + B)
                kr, sylr, Nr = nfo.nf(sr)
                assert kr == kv and list(sylr) == list(sylv)
                N = wit_simplify(wit_inv(Nr) + Nv)
                # v_c = s_r * N  ->  v = b s_r b^-1 * (b N b^-1),  s_r = (aB)^-1 s^eps (aB)
                g = red(b + inv(B) + inv(a))
                N2 = wit_simplify(wit_conj(N, b))
                assert red(v) == red(g + se + inv(g) + wit_word(N2, nfo.R))
                return eps, g, N2
    return None


# ------------------------------------------------------------------ moves (coordinator format)
def mv_inv(i):
    return {'op': 'inv', 'i': i}


def mv_mul(i, j, sign):
    return {'op': 'mul', 'i': i, 'j': j, 'side': 'R', 'sign': sign}


def mv_conj(i, w):
    return {'op': 'conj', 'i': i, 'w': w}


def apply_moves(state, moves):
    st = list(state)
    for m in moves:
        if m['op'] == 'inv':
            st[m['i']] = red(inv(st[m['i']]))
        elif m['op'] == 'mul':
            o = st[m['j']] if m['sign'] == 1 else inv(st[m['j']])
            st[m['i']] = red(st[m['i']] + o) if m.get('side', 'R') == 'R' else red(o + st[m['i']])
        elif m['op'] == 'conj':
            st[m['i']] = red(m['w'] + st[m['i']] + inv(m['w']))
        else:
            raise ValueError(m)
    return st


def multiply_by_witness(t, o, rel_word, base, N, Rw):
    """Moves realising  r_t <- r_t * wit(N)  where wit is over Rw and the current relator
    r_o = rel_word = base Rw^delta base^-1 freely; r_o is restored at the end."""
    eta_c = conj_witness(rel_word, Rw)
    assert eta_c is not None
    delta, c = eta_c
    assert c == base or True
    moves = []
    cur = ''  # current conjugator applied to r_o (relative to rel_word)
    for h, e in N:
        w = red(h + inv(c))          # w rel_word w^-1 = h Rw^delta h^-1
        moves.append(mv_conj(o, red(w + inv(cur))))
        cur = w
        moves.append(mv_mul(t, o, e * delta))
    if cur:
        moves.append(mv_conj(o, inv(cur)))
    return [m for m in moves if not (m['op'] == 'conj' and m['w'] == '')]


def reverse_moves(moves):
    out = []
    for m in reversed(moves):
        if m['op'] == 'inv':
            out.append(dict(m))
        elif m['op'] == 'conj':
            out.append(mv_conj(m['i'], inv(m['w'])))
        elif m['op'] == 'mul':
            assert m.get('side', 'R') == 'R'
            out.append(mv_mul(m['i'], m['j'], -m['sign']))
    return out


def transport(moves, phi):
    out = []
    for m in moves:
        if m['op'] == 'conj':
            out.append(mv_conj(m['i'], apply(phi, m['w'])))
        else:
            out.append(dict(m))
    return [m for m in out if not (m['op'] == 'conj' and m['w'] == '')]


def elementary_stream(moves, emit, K=1000000):
    """Yield elementary moves (as tuples) with adjacent cancellation inside a bounded buffer."""
    buf = []
    total = [0]

    def push(m):
        if buf:
            p = buf[-1]
            if m[0] == 'c' and p[0] == 'c' and p[1] == m[1] and p[2] == T.INV[m[2]]:
                buf.pop()
                return
            if m[0] == 'i' and p[0] == 'i' and p[1] == m[1]:
                buf.pop()
                return
        buf.append(m)
        if len(buf) > 2 * K:
            for q in buf[:K]:
                emit(q)
                total[0] += 1
            del buf[:K]

    for m in moves:
        if m['op'] == 'inv':
            push(('i', m['i']))
        elif m['op'] == 'conj':
            for c in reversed(m['w']):
                push(('c', m['i'], c))
        elif m['op'] == 'mul':
            i, j = m['i'], m['j']
            if m['sign'] == 1:
                push(('m', i, j))
            else:
                push(('i', j)); push(('m', i, j)); push(('i', j))
    for q in buf:
        emit(q)
        total[0] += 1
    return total[0]


def elem_json(q):
    if q[0] == 'i':
        return '{"op":"invert","i":%d}' % q[1]
    if q[0] == 'c':
        return '{"op":"conjugate","i":%d,"g":"%s"}' % (q[1], q[2])
    return '{"op":"multiply","i":%d,"j":%d}' % (q[1], q[2])


# ------------------------------------------------------------------ hidden reflection witnesses
def beta_witness(u, n):
    """beta: x->x, y->Y X^n.  Returns N (over R_n = x^n y^2) with beta(u) = u * wit(N)."""
    nb = {'x': [], 'X': [], 'y': [('', -1)], 'Y': [('y', 1)]}
    N = []
    for i, b in enumerate(u):
        S = u[i + 1:]
        N += wit_conj(nb[b], inv(S))
    return wit_simplify(N)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True)
    ap.add_argument('--torus', type=int, required=True, help='index of the torus relator r (frozen in path A)')
    ap.add_argument('--partner', required=True, help='word v in theta-coordinates (from the skeleton edge)')
    ap.add_argument('--out', required=True, help='output prefix (writes _coord.json and _elem.json)')
    ap.add_argument('--desc', default='')
    ap.add_argument('--coord-only', action='store_true')
    args = ap.parse_args()

    U = [red(w) for w in args.source.split(',')]
    t, o = args.torus, 1 - args.torus
    tt = torus_type_seq(U[t])
    assert tt is not None, 'relator is not a torus relator'
    P, Q, th, thi = tt
    R = 'x' * P + 'y' * Q
    nfo = TorusNF(P, Q)
    r_hat, s_hat = red(apply(th, U[t])), red(apply(th, U[o]))
    print('torus relator', U[t], 'type T(%d,%d)' % (Q, P), 'theta matrix', matrix(th))
    print('theta(r) =', r_hat, ' theta(s) =', s_hat)

    v = red(args.partner)
    res = None
    for variant, vv in (('v', v), ('iota(v)', iota(v))):
        res = explicit_conjugacy(nfo, s_hat, vv)
        if res:
            print('partner variant', variant, 'is conjugate in G_{%d,%d} to theta(s)^%d' % (P, Q, res[0]))
            v = vv
            break
    assert res, 'partner not conjugate to theta(s)^{+-1} (with or without iota)'
    eps, g, N = res
    print('witness terms (relator R conjugates):', len(N))

    # ---- path A in theta coordinates
    state0 = [None, None]
    state0[t], state0[o] = r_hat, s_hat
    movesA = []
    if eps == -1:
        movesA.append(mv_inv(o))
    if g:
        movesA.append(mv_conj(o, g))
    eta_c = conj_witness(r_hat, R)
    movesA += multiply_by_witness(o, t, r_hat, None, N, R)
    stA = apply_moves(state0, movesA)
    assert stA[t] == r_hat and stA[o] == v, 'path A does not end at (r_hat, v)'
    print('path A: %d moves, end partner = v (%d letters)' % (len(movesA), len(v)))

    # ---- step B: hidden reflection of v
    tv = torus_type_seq(v)
    assert tv is not None and tv[1] == 2, 'v is not a T(2,n) word'
    n, _, phi, phii = tv
    Rn = 'x' * n + 'yy'
    beta = ('x', 'Y' + 'X' * n)
    assert conj_witness(apply(beta, Rn), Rn)[0] == -1
    h = compose(phii, compose(beta, phi))
    vphi = red(apply(phi, v))
    dl, d = conj_witness(vphi, Rn)
    D = red(inv(apply(phii, d)))          # phii(R_n) = D v^dl D^-1
    assert red(apply(phii, Rn)) == red(D + (v if dl == 1 else inv(v)) + inv(D))

    def h_witness(w):
        """N over v with h(w) = w * wit(N)"""
        out = []
        for i, a in enumerate(w):
            ua = apply(phi, a)
            Nb = beta_witness(ua, n)
            assert red(apply(beta, ua)) == red(ua + wit_word(Nb, Rn))
            na = [(red(apply(phii, hh) + D), e * dl) for hh, e in Nb]
            S = w[i + 1:]
            out += wit_conj(na, inv(S))
        return wit_simplify(out)

    for a in 'xXyY':
        assert red(apply(h, a)) == red(a + wit_word(h_witness(a), v))
    Nh = h_witness(r_hat)
    assert red(apply(h, r_hat)) == red(r_hat + wit_word(Nh, v))
    movesB = multiply_by_witness(t, o, v, None, Nh, v)
    hv = red(apply(h, v))
    eta, c2 = conj_witness(hv, v)
    if eta == -1:
        movesB.append(mv_inv(o))
    if c2:
        movesB.append(mv_conj(o, c2))
    stB = apply_moves(stA, movesB)
    assert stB[t] == red(apply(h, r_hat)) and stB[o] == hv
    print('step B: %d moves; hidden reflection of v: T(2,%d), %d witness terms, h(v) ~ v^%d'
          % (len(movesB), n, len(Nh), eta))

    # ---- path C: h(reverse(A))
    movesC = transport(reverse_moves(movesA), h)
    stC = apply_moves(stB, movesC)
    target_theta = [red(apply(h, w)) for w in state0]
    assert stC == target_theta
    print('path C: %d moves' % len(movesC))

    # ---- transport back by theta^-1
    moves = transport(movesA + movesB + movesC, thi)
    H = compose(thi, compose(h, th))
    target = [red(apply(H, w)) for w in U]
    fin = apply_moves(U, moves)
    assert fin == target
    MH = matrix(H)
    print('H matrix', MH, 'H(x) length', len(H[0]), 'H(y) length', len(H[1]))
    in_D6 = (MH in T.D6) or (tuple(tuple(-a for a in row) for row in MH) in T.D6)
    print('mu(H) in D6 (mod +-I):', in_D6)

    desc = args.desc or ('Round 26 families: U ~AC H(U) via the torus skeleton (frozen family of the '
                         'T(%d,%d) relator, partner of length %d which is a T(2,%d) word, its hidden '
                         'reflection, and the reversed transported path).' % (Q, P, len(v), n))
    coord = {'format': 'coordinator-acverify', 'start': U, 'generators': 'xy', 'moves': moves,
             'target': target, 'stable': False,
             'automorphism': {'x': H[0], 'y': H[1], 'matrix': [list(MH[0]), list(MH[1])]},
             'description': desc,
             'construction': {'torus_relator_index': t, 'type': [P, Q], 'theta': list(th),
                              'theta_inverse': list(thi), 'partner_theta_coords': v,
                              'hidden_reflection_type': n, 'phi': list(phi), 'phi_inverse': list(phii),
                              'h_theta': list(h), 'moves_A': len(movesA), 'moves_B': len(movesB),
                              'moves_C': len(movesC)}}
    json.dump(coord, open(args.out + '_coord.json', 'w'))
    print('wrote %s_coord.json (%d moves)' % (args.out, len(moves)), flush=True)
    if args.coord_only:
        return
    import gzip
    head = {'format': 'ordinary-ac-elementary-v1', 'start': U, 'target': target,
            'automorphism': {'x': H[0], 'y': H[1], 'matrix': [list(MH[0]), list(MH[1])]},
            'description': desc}
    hs = json.dumps(head)
    with gzip.open(args.out + '_elem.json.gz', 'wt', compresslevel=6) as f:
        f.write(hs[:-1] + ', "moves": [')
        first = [True]

        def emit(q):
            if first[0]:
                first[0] = False
            else:
                f.write(',')
            f.write(elem_json(q))
        n_el = elementary_stream(moves, emit)
        f.write(']}')
    print('wrote %s_elem.json.gz (%d elementary moves)' % (args.out, n_el))


if __name__ == '__main__':
    main()
