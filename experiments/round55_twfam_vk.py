"""Round 55 twfam: explicit elements of N3 = <<t2>> with a prescribed image under rho5phi (or rho5), WITHOUT a beam search:
a van Kampen certificate from Reidemeister-Schreier + Tietze elimination with tracked certificates.
Input: the side group Gbar5/H as a permutation action of a, b on n cosets (here D10 = Gbar5/H2 for survivor 2, given by
a: (i,0)->(i+1,0), (i,1)->(i-1,1); b: (i,j)->(i,1-j)).  Steps:
  1. Schreier transversal of the finite-index subgroup Hh = preimage of H in F(a, b); Schreier generators z_e (free basis);
  2. relators t_c rho t_c^-1 (rho in {a^5, b^2, r}, c a coset) rewritten in the z's: a presentation of the trivial group;
  3. Tietze eliminations (a generator occurring once in a relator), each relator/target carrying an explicit certificate
     = list of (conjugator, base relator, sign) whose product is the element itself;
  4. the target tau (e.g. (ab)^2, which lies in H) becomes a product of conjugates of base relators in F(a, b) (checked by free
     reduction); dropping the a^5, b^2 factors and lifting conjugators to F(x, y) gives m in N3 with image exactly tau.
usage: python3 experiments/round55_twfam_vk.py OUTFILE t2 rho5phi|rho5 TARGET_NF [TARGET_NF ...]   (side group D10)
STATUS (Round 55, PROTOTYPE): for survivor 2 (t2 = XXXYXXXYXXYXXYXXYXXYXXY, rho5phi, targets 1.1.0 and 2.2.0) the eliminations
remove the 7 generators coming from a^5 and b^2 and then stall at the 4 generators of the free group H2: no r-relator contains a
generator exactly once.  The greedy fallback (products of two relators) did not finish within 10 minutes.  No output yet."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, inv as winv, image, gmul
from round53_twfam_nsearch import lift

def d10_action():
    idx = {(i, j): i + 5 * j for i in range(5) for j in range(2)}
    A = [0] * 10; B = [0] * 10
    for (i, j), c in idx.items():
        A[c] = idx[((i + 1) % 5, 0)] if j == 0 else idx[((i - 1) % 5, 1)]
        B[c] = idx[(i, 1 - j)]
    return {'a': A, 'b': B}

def fr(w):
    o = []
    for l in w:
        if o and o[-1] == -l: o.pop()
        else: o.append(l)
    return o
def finv(w): return [-l for l in reversed(w)]
def cconj(cert, P): return [(fr(P + c), b, s) for (c, b, s) in cert]
def cinv(cert): return [(c, b, -s) for (c, b, s) in reversed(cert)]

def run(r_ab, targets_ab, act):
    n = len(act['a'])
    ainv = {s: [0] * n for s in 'ab'}
    for s in 'ab':
        for c in range(n): ainv[s][act[s][c]] = c
    # BFS tree
    t = {0: ''}; tree = set(); order = [0]
    for c in order:
        for s in 'ab':
            d = act[s][c]
            if d not in t: t[d] = t[c] + s; tree.add((c, s)); order.append(d)
            d2 = ainv[s][c]
            if d2 not in t: t[d2] = t[c] + s.upper(); tree.add((d2, s)); order.append(d2)
    assert len(t) == n
    edges = [(c, s) for c in range(n) for s in 'ab' if (c, s) not in tree]
    eid = {e: i + 1 for i, e in enumerate(edges)}
    def rw(word, c):
        out = []
        for l in word:
            s = l.lower()
            if l == s:
                if (c, s) in eid: out.append(eid[(c, s)])
                c = act[s][c]
            else:
                cp = ainv[s][c]
                if (cp, s) in eid: out.append(-eid[(cp, s)])
                c = cp
        return out, c
    def ab_inv(w): return w[::-1].translate(str.maketrans('aAbB', 'AaBb'))
    zF = {eid[(c, s)]: t[c] + s + ab_inv(t[act[s][c]]) for (c, s) in edges}
    def z_to_F(w): return ''.join(zF[l] if l > 0 else ab_inv(zF[-l]) for l in w)
    base = []   # (F word of the relator conjugate, rho name, coset)
    rels = []
    for c in range(n):
        for name, rho in (('a5', 'aaaaa'), ('b2', 'bb'), ('r', r_ab)):
            w, c2 = rw(rho, c); assert c2 == c, ('relator not in the subgroup', name, c)
            base.append((name, c)); rels.append((fr(w), [([], len(base) - 1, 1)]))
    alive = set(eid.values())
    tg = []
    for tau in targets_ab:
        w, c2 = rw(tau, 0); assert c2 == 0, 'target not in H'
        tg.append([[], fr(w)])            # tau = prod(cert) * word
    while alive:
        best = None
        for i, (w, k) in enumerate(rels):
            if not w: continue
            cnt = {}
            for l in w: cnt[abs(l)] = cnt.get(abs(l), 0) + 1
            for z, m in cnt.items():
                if m == 1 and (best is None or len(w) < best[0]): best = (len(w), i, z)
        if best is None:
            # combine two relators: w_i * (rotation of w_j)^(+-1), cyclically reduced; take a product in which some generator
            # occurs exactly once (else the shortest new one), certificates tracked
            cand = None
            live = [(w, k) for (w, k) in rels if w]
            live.sort(key=lambda x: len(x[0]))
            live = live[:12]
            seen = set(tuple(w) for w, _ in rels)
            for (w1, k1) in live:
                for (w2, k2) in live:
                    for sgn in (1, -1):
                        b2, kb = (w2, k2) if sgn == 1 else (finv(w2), cinv(k2))
                        for p2 in range(len(b2)):
                            P = b2[:p2]
                            rot = b2[p2:] + P; krot = cconj(kb, finv(P))
                            w3 = fr(w1 + rot); k3 = k1 + krot
                            while len(w3) >= 2 and w3[0] == -w3[-1]:
                                x = w3[0]; w3 = w3[1:-1]; k3 = cconj(k3, [-x])
                            if not w3 or tuple(w3) in seen: continue
                            cnt = {}
                            for l in w3: cnt[abs(l)] = cnt.get(abs(l), 0) + 1
                            once = any(m == 1 for m in cnt.values())
                            key = (0 if once else 1, len(w3))
                            if cand is None or key < cand[0]: cand = (key, w3, k3)
            nstuck = locals().get('nstuck', 0) + 1
            if cand is None or nstuck > 400: return None, 'stuck with %d generators' % len(alive)
            rels.append((cand[1], cand[2]))
            continue
        _, i, z = best
        w, k = rels[i]
        p = [abs(l) for l in w].index(z); e = 1 if w[p] > 0 else -1
        P, Q = w[:p], w[p + 1:]
        wr = [e * z] + Q + P; kr = cconj(k, finv(P))      # wr = P^-1 w P
        V = Q + P
        if e == 1: u = finv(V); sig = kr                    # sigma = z u^-1 = wr
        else: u = V; sig = cconj(cinv(kr), [z])             # sigma = z V^-1 = z wr^-1 z^-1
        def subst(word):
            N = []; facs = []
            for l in word:
                if l == z: facs += cconj(sig, N); N = N + u
                elif l == -z: N = N + finv(u); facs += cconj(cinv(sig), N)
                else: N = N + [l]
            return facs, fr(N)
        new = []
        for (w2, k2) in rels:
            facs, N = subst(w2)
            new.append((N, cinv(facs) + k2))
        rels = new
        for T in tg:
            facs, N = subst(T[1]); T[0] = T[0] + facs; T[1] = N
        alive.discard(z)
    out = []
    for tau, (cert, w) in zip(targets_ab, tg):
        assert w == [], 'target not reduced to 1'
        # check in F(a, b)
        prod = ''
        fac_list = []
        for (c, b, s) in cert:
            name, cc = base[b]
            rho = {'a5': 'aaaaa', 'b2': 'bb', 'r': r_ab}[name]
            g = z_to_F(c) + t[cc]
            prod += g + (rho if s == 1 else ab_inv(rho)) + ab_inv(g)
            fac_list.append((name, g, s))
        def abred(x):
            o = []
            for ch in x:
                if o and o[-1] == ch.swapcase(): o.pop()
                else: o.append(ch)
            return ''.join(o)
        assert abred(prod) == abred(tau), 'certificate check in F(a,b) failed'
        out.append(fac_list)
    return out, 'ok'

def ab_to_nf(g):
    x = [0]
    for ch in g:
        y = {'a': [1], 'A': [4], 'b': [0, 0], 'B': [0, 0]}[ch]
        x = gmul(x, y, 5)
    return x

if __name__ == '__main__':
    out_path, t2, name = sys.argv[1], sys.argv[2], sys.argv[3]
    r = image(t2, name)
    r_ab = ''.join(('a' * k if i == 0 else 'b' + 'a' * k) for i, k in enumerate(r))
    tnfs = sys.argv[4:]
    taus = [''.join(('a' * int(k) if i == 0 else 'b' + 'a' * int(k)) for i, k in enumerate(nf.split('.'))) for nf in tnfs]
    res, msg = run(r_ab, taus, d10_action())
    print('# elimination:', msg, flush=True)
    if res is None: sys.exit(1)
    f = open(out_path, 'a')
    for nf, facs in zip(tnfs, res):
        m = ''
        nr = 0
        for (nm, g, s) in facs:
            if nm != 'r': continue
            L = lift(ab_to_nf(g), name)
            m += L + (t2 if s == 1 else winv(t2)) + winv(L); nr += 1
        m = red(m)
        assert image(m, name) == [int(k) % 5 for k in nf.split('.')], (image(m, name), nf)
        print(f'# {t2} {name} {nf}: {len(m)} letters, {nr} conjugates of t2^+-1 ({len(facs)} relator factors in F(a,b))', flush=True)
        f.write(f'M {name} {nf} {len(m)} {m}\n')
