#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.6): independent checker for level-3 (Fox / Magnus) separation certificates.
Setting.  M = <a, b> is a permutation group (a, b given as 0-based image lists; product p*q = "apply p, then q"),
R = F_l[M], and mu : F(x, y) -> R^2 x| M, mu(w) = (m_w, grad w), the Magnus homomorphism for the group law
(m, v)(m', v') = (m m', v + m.v'), (m.r)[m h] = r[h]; grad is computed letter by letter (x: v1[m] += 1, m = m a;
X: m = m a^-1, v1[m] -= 1; likewise y, Y with v2, b).  Phi(z) = z1 (a - 1) + z2 (b - 1) (right multiplication); the
fundamental formula Phi(grad w) = m_w - 1 (checked on test words) gives grad(N) <= ker Phi for N = ker(F -> M).
Criterion (proof in the report).  If W maps to 1 in M and t is conjugate to s' (s' = s or s^-1) in G_W = <x, y | W>, then
for some g in M with g m_t g^-1 = m_s':  D_g = v_s' - g.v_t - (1 - m_s').u_g  lies in  (1 - m_s').grad(N) + R.gradW
(u_g = grad of any word representing g).  A certificate gives, for every such g, functionals lam on R^2 and mu on R with
  <lam, D_g> != 0,   <lam, k.gradW> = 0 for all k in M,   lam o (1 - m_s') = mu o Phi   (so lam kills (1 - m_s') ker Phi);
then D_g is not in that subspace, and t is conjugate to neither s nor s^-1 in G_W.
The checker recomputes M, all words' images and gradients, the set of g for each s', and the three conditions.
Several relators: the header may give W_1,W_2,... (comma-separated); then <lam, k.gradW_i> = 0 is checked for every i.
A file may contain several certificates (each starting with a FOX3CERT header line) and may be gzipped.
usage: round55_en_fox3check.py CERT   (exit 1 on failure)"""
import sys, random

def comp(p, q): return tuple(q[i] for i in p)
def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)

def main(fn):
    import gzip
    txt = (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)).read()
    secs = ['FOX3CERT' + part for part in txt.split('FOX3CERT')[1:]]   # several certificates per file allowed
    res = [check(sec.split('\n')) for sec in secs]
    print('certificates in file', len(secs), 'all valid' if all(res) else 'SOME INVALID')
    return all(res) and len(secs) > 0

def check(lines):
    hdr = lines[0].split()
    assert hdr[0] == 'FOX3CERT'
    W, s, l = hdr[1], hdr[2], int(hdr[4])
    a = tuple(int(v) for v in hdr[6].split(',')); b = tuple(int(v) for v in hdr[8].split(','))
    assert all(l % q for q in range(2, int(l ** 0.5) + 1)) and l > 1
    e = tuple(range(len(a)))
    gen = {'x': a, 'X': inv(a), 'y': b, 'Y': inv(b)}
    # M by breadth-first search, with a word for every element
    word = {e: ''}; queue = [e]
    for g in queue:
        for c in 'xyXY':
            h = comp(g, gen[c])
            if h not in word: word[h] = word[g] + c; queue.append(h)
    M = list(word)
    def img(w):
        m = e
        for c in w: m = comp(m, gen[c])
        return m
    def grad(w):
        m = e; v1 = {}; v2 = {}
        for c in w:
            if c == 'x': v1[m] = (v1.get(m, 0) + 1) % l; m = comp(m, a)
            elif c == 'y': v2[m] = (v2.get(m, 0) + 1) % l; m = comp(m, b)
            elif c == 'X': m = comp(m, inv(a)); v1[m] = (v1.get(m, 0) - 1) % l
            else: m = comp(m, inv(b)); v2[m] = (v2.get(m, 0) - 1) % l
        return m, (v1, v2)
    def lmul(g, v): return tuple({comp(g, h): c for h, c in vi.items()} for vi in v)
    def add(u, v, sgn=1):
        out = []
        for ui, vi in zip(u, v):
            d = dict(ui)
            for h, c in vi.items(): d[h] = (d.get(h, 0) + sgn * c) % l
            out.append(d)
        return tuple(out)
    def Phi(v):   # z1 (a - 1) + z2 (b - 1), right multiplication (r.g)[h g] = r[h]
        out = {}
        for vi, g in ((v[0], a), (v[1], b)):
            for h, c in vi.items():
                out[comp(h, g)] = (out.get(comp(h, g), 0) + c) % l
                out[h] = (out.get(h, 0) - c) % l
        return {h: c for h, c in out.items() if c}
    # fundamental formula on test words (convention check)
    rnd = random.Random(55)
    Ws = W.split(',')                      # several relators allowed (G = <x, y | W_1, ..., W_r>)
    for w in Ws + [s] + [''.join(rnd.choice('xXyY') for _ in range(rnd.randint(1, 30))) for _ in range(20)]:
        m, v = grad(w); f = Phi(v); target = {}
        target[m] = (target.get(m, 0) + 1) % l; target[e] = (target.get(e, 0) - 1) % l
        target = {h: c for h, c in target.items() if c}
        assert f == target, 'fundamental formula fails'
    gWs = []
    for Wi in Ws:
        mW, gW = grad(Wi)
        assert mW == e, 'a relator does not map to 1 in M'
        gWs.append(gW)
    sinv = ''.join(c.swapcase() for c in reversed(s))
    # parse blocks
    blocks = {}; cur = None
    for ln in lines[1:]:
        p = ln.split()
        if not p: continue
        if ln.startswith('    '):
            h = tuple(int(v) for v in p[0].split(','))
            cur[1][h] = (int(p[1]) % l, int(p[2]) % l, int(p[3]) % l)
        else:
            t, sgn, g = p[0], int(p[1]), tuple(int(v) for v in p[3].split(','))
            cur = ((t, sgn, g), {}); blocks[(t, sgn, g)] = cur[1]
    ok = bad = 0
    for t in sorted(set(k[0] for k in blocks)):
        mt, vt = grad(t)
        for sgn, sw in ((1, s), (-1, sinv)):
            ms, vs = grad(sw)
            gs = [g for g in M if comp(comp(g, mt), inv(g)) == ms]
            for g in gs:
                cert = blocks.get((t, sgn, g))
                if cert is None or len(cert) != len(M): bad += 1; print('MISSING', t, sgn, g); continue
                ug = grad(word[g])[1]
                one_minus = lambda v: add(v, lmul(ms, v), -1)
                D = add(add(vs, lmul(g, vt), -1), one_minus(ug), -1)
                pair = lambda v: sum(cert[h][0] * c for h, c in v[0].items()) + sum(cert[h][1] * c for h, c in v[1].items())
                c1 = pair(D) % l != 0
                c2 = all(pair(lmul(k, gW)) % l == 0 for k in M for gW in gWs)
                c3 = all((cert[h][0] - cert[comp(ms, h)][0] - cert[comp(h, a)][2] + cert[h][2]) % l == 0 and
                         (cert[h][1] - cert[comp(ms, h)][1] - cert[comp(h, b)][2] + cert[h][2]) % l == 0 for h in M)
                if c1 and c2 and c3: ok += 1
                else: bad += 1; print('FAILED', t, sgn, g, c1, c2, c3)
            if not gs: print('  ', t, 'image not conjugate to the image of s^%d in M' % sgn)
        print('candidate', t, 'conjugators checked', sum(1 for k in blocks if k[0] == t))
    print('|M|', len(M), 'l', l, 'conjugator certificates verified', ok, 'failed', bad)
    return bad == 0

if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1]) else 1)
