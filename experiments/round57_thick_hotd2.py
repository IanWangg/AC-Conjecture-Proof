#!/usr/bin/env python3
"""round57_thick_hotd2.py -- Round 57, track thick.  Written for this round.

The genus-2 destabilisation D2 of a DM genus-3 diagram D of S^3 along a cancelling pair (alpha_g, beta_i), with
every intersection point tracked, its bigons removed, and where its Homma-Ochiai-Takahashi wave lies
(research/round-57-thick.md section 1).

Input: dm52 list lines (reading in column c1, witness pairs/rot/t in column c2; default `dm52 --dtest --list`
columns 2, 3).  The witness is traced with the functions of experiments/round56_thick_dmverify.py (imported from the
repository; that program shares no code with dm52): every intersection point of D is (g, p) = position p on hole 2g
of P_alpha; the beta-curves give the reading R (letters x, y, z), the alpha-curves the dual reading R* (letters
a, b, c = beta_1, beta_2, beta_3), and both refer to the same points.

D2.  For a cancelling pair (g occurs once in r_i: alpha_g meets beta_i in one point), slide every alpha-curve alpha_h
(h != g) over alpha_g along beta_i, once for each point Q of beta_i on alpha_h (nearest point first), and cancel
(alpha_g, beta_i).  The points of D2 are the points of D off alpha_g and beta_i, and the copy points (P, Q):
P a point of alpha_g on beta_j (j != i), Q a point of beta_i on alpha_h (h != g).  Along beta_j each point P of
alpha_g is replaced by the k - 1 copy points (P, Q) in the order of the word w^{-e} (r_i = g^e w cyclically), so the
reading of D2 is (r_j)[g := w^{-e}]; along alpha_h' each point Q of beta_i is replaced by the deg(g) - 1 copy points
(P, Q) in the order of v^{-f} (the dual word of alpha_g is b_i^f v), so the dual reading is (d_h)[b_i := v^{-f}].
Both are letter-by-letter substitutions without cancellation, and the program checks that every point occurs once
in each reading.

Bigons.  A bigon of D2 is a pair of points that is consecutive with cancelling letters both along a beta-curve and
along an alpha-curve; it is removed (an isotopy), and this is repeated until there is none (D2' is "normal" in HOT's
sense).  A remaining cancelling corner of either reading is then an essential arc with both ends on one side of one
curve, i.e. a wave of D2' (a loop of Gamma or Gamma* that bounds no bigon).

Reported per cancelling pair: k = |r_i|, deg g, |D2|, bigons removed, |D2'|, the loops of Gamma(D2') and
Gamma*(D2') (waves: vertex and count), the cut vertices of both graphs, Whitehead minimality of both readings of D2',
and D2' itself.
Usage: python3 -I -B round57_thick_hotd2.py [--cols c1,c2] [--repo DIR] < LIST
"""
import sys
import importlib.util

REPO = '/home/user/ac-conjecture-proof'
if '--repo' in sys.argv:
    REPO = sys.argv[sys.argv.index('--repo') + 1]
spec = importlib.util.spec_from_file_location('dmv', REPO + '/experiments/round56_thick_dmverify.py')
dmv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dmv)

LET = 'xXyYzZ'
B = 'abc'
GENS = 'xyz'


def inv(c):
    return c.swapcase()


def diagram(R, desc):
    """trace the witness; return (curves, dual) where curves[i] = list of (point, letter) of beta_i reading r_i and
    dual[g] = list of (point, letter) of alpha_g; point = (g, position on hole 2g)"""
    bands, rot, tw = dmv.parse_witness(desc)
    other, deg = dmv.build(bands, rot)
    curves = dmv.trace_beta(other, deg, tw)
    m = dmv.match_reading(curves, R)
    if m is None:
        return None
    conv, assign = m

    def pid(h, p):
        g = h // 2
        return (g, p) if h % 2 == 0 else (g, (tw[g] - p) % deg[h])
    seqs = []
    for ri, (ci, sgn) in enumerate(assign):
        cur = curves[ci]
        lst = [(pid(h, p), LET[h] if conv == 0 else LET[h ^ 1]) for (h, p) in cur]
        if sgn < 0:
            lst = [(pt, inv(c)) for (pt, c) in reversed(lst)]
        # rotate so that the word equals R[ri] exactly (first match)
        w = ''.join(c for _, c in lst)
        n = len(w)
        for s in range(n):
            if w[s:] + w[:s] == R[ri]:
                lst = lst[s:] + lst[:s]
                break
        else:
            return None
        seqs.append(lst)
    dual = dmv.dual_reading(curves, deg, tw, conv, assign)
    dseqs = []
    for g in range(3):
        dseqs.append([((g, p), dual[g][p]) for p in range(deg[2 * g])])
    # consistency: each point once in each
    pts1 = sorted(pt for s in seqs for pt, _ in s)
    pts2 = sorted(pt for s in dseqs for pt, _ in s)
    if pts1 != pts2 or len(set(pts1)) != len(pts1):
        raise ValueError('point sets differ')
    return seqs, dseqs


def destab(seqs, dseqs, i, g):
    gi = GENS.index(g)
    r = seqs[i]
    pos = [t for t, (pt, c) in enumerate(r) if c.lower() == g]
    assert len(pos) == 1
    p0 = pos[0]
    rr = r[p0:] + r[:p0]
    e = 1 if rr[0][1] == g else -1
    wq = rr[1:]                                   # points Q_1..Q_{k-1} of beta_i with letters w
    d = dseqs[gi]
    qpos = [t for t, (pt, c) in enumerate(d) if c.lower() == B[i]]
    if len(qpos) != 1 or d[qpos[0]][0] != rr[0][0]:
        raise ValueError('cancelling pair inconsistent')
    dd = d[qpos[0]:] + d[:qpos[0]]
    f = 1 if dd[0][1] == B[i] else -1
    vp = dd[1:]                                   # points P_1..P_{n} of alpha_g with letters v

    # beta_j reading of D2: point P (on alpha_g) with letter g^delta -> copy points in the order of w^{-e delta}
    newseqs = []
    for j in range(3):
        if j == i:
            continue
        out = []
        for (pt, c) in seqs[j]:
            if c.lower() != g:
                out.append((pt, c))
                continue
            delta = 1 if c == g else -1
            if -e * delta == 1:
                out.extend([(('c', pt, q), cq) for (q, cq) in wq])
            else:
                out.extend([(('c', pt, q), inv(cq)) for (q, cq) in reversed(wq)])
        newseqs.append((j, out))
    newd = []
    for h in range(3):
        if h == gi:
            continue
        out = []
        for (pt, c) in dseqs[h]:
            if c.lower() != B[i]:
                out.append((pt, c))
                continue
            gam = 1 if c == B[i] else -1
            if -f * gam == 1:
                out.extend([(('c', p, pt), cp) for (p, cp) in vp])
            else:
                out.extend([(('c', p, pt), inv(cp)) for (p, cp) in reversed(vp)])
        newd.append((h, out))
    p1 = sorted(map(repr, (pt for _, s in newseqs for pt, _ in s)))
    p2 = sorted(map(repr, (pt for _, s in newd for pt, _ in s)))
    if p1 != p2 or len(set(p1)) != len(p1):
        raise ValueError('D2 point sets differ')
    return newseqs, newd


def remove_bigons(newseqs, newd):
    S = [list(s) for _, s in newseqs]
    T = [list(s) for _, s in newd]
    nb = 0
    while True:
        # consecutive cancelling pairs along beta-curves
        cb = set()
        for s in S:
            n = len(s)
            if n < 2:
                continue
            for t in range(n):
                a, b = s[t], s[(t + 1) % n]
                if a[1] == inv(b[1]) and a[0] != b[0]:
                    cb.add(frozenset((repr(a[0]), repr(b[0]))))
        found = None
        for s in T:
            n = len(s)
            if n < 2:
                continue
            for t in range(n):
                a, b = s[t], s[(t + 1) % n]
                if a[1] == inv(b[1]) and frozenset((repr(a[0]), repr(b[0]))) in cb:
                    found = (repr(a[0]), repr(b[0]))
                    break
            if found:
                break
        if not found:
            break
        nb += 1
        S = [[x for x in s if repr(x[0]) not in found] for s in S]
        T = [[x for x in s if repr(x[0]) not in found] for s in T]
    return S, T, nb


def word(s):
    return ''.join(c for _, c in s)


def loops_at(words):
    out = {}
    for w in words:
        n = len(w)
        for t in range(n):
            if n >= 2 and w[t] == inv(w[(t + 1) % n]):
                v = inv(w[t])             # the edge {u^-1, v} with v = u^-1: a loop at u^-1
                out[v] = out.get(v, 0) + 1
    return out


def cutv(words, letters):
    verts = letters + [c.upper() for c in letters]
    E = dmv.wgraph(words)
    return [v for v in verts if not dmv.conn_without(E, verts, v)]


def analyse(R, desc):
    D = diagram(R, desc)
    if D is None:
        return None, []
    seqs, dseqs = D
    res = []
    for i in range(3):
        for g in GENS:
            if sum(1 for _, c in seqs[i] if c.lower() == g) != 1:
                continue
            newseqs, newd = destab(seqs, dseqs, i, g)
            S, T, nb = remove_bigons(newseqs, newd)
            W = [word(s) for s in S]
            Wd = [word(s) for s in T]
            la, lb = loops_at(W), loops_at(Wd)
            al = [h for h in GENS if h != g]
            bl = [B[j] for j in range(3) if j != i]
            if la or lb or not all(W) or not all(Wd):
                ca = cb = '?'
                ma = mb = None
            else:
                ca = ''.join(cutv(W, al)) or '-'
                cb = ''.join(cutv(Wd, bl)) or '-'
                ma = dmv.is_minimal(W) if '--fast' not in sys.argv else None
                mb = dmv.is_minimal(Wd) if '--fast' not in sys.argv else None
            n2 = sum(len(s) for _, s in newseqs)
            # merged vertices of Gamma(D2) = Gamma(R) / {eps+, eps-}: the hole of w_1 absorbs g^{-e}, the hole of
            # w_{k-1}^{-1} absorbs g^e (convention: consecutive u v give the edge {u^-1, v})
            r = seqs[i]
            p0 = [t for t, (pt, c) in enumerate(r) if c.lower() == g][0]
            rr = [c for _, c in r[p0:] + r[:p0]]
            merged = sorted({rr[1], inv(rr[-1])}) if len(rr) > 1 else []
            # where is the wave of D2' (bigon-free): A* = alpha side at a merged vertex, A = alpha side elsewhere,
            # B = beta side; L = an essential loop, C = a cut vertex
            loc = []
            for v in la:
                loc.append(('AL*' if v in merged else 'AL') + ':' + v)
            for v in lb:
                loc.append('BL:' + v)
            if ca not in ('?', '-'):
                for v in ca:
                    loc.append(('AC*' if v in merged else 'AC') + ':' + v)
            if cb not in ('?', '-'):
                for v in cb:
                    loc.append('BC:' + v)
            kind = ''.join(sorted({t.split(':')[0] for t in loc})) or 'NONE'
            # Criterion H_k (HOT): D2' bigon-free; if it has no essential loop, both Whitehead graphs are connected
            # without cut vertex, every remaining curve meets the other system and |D2'| > 2, then D2' has no
            # distinguished domain, so the manifold is not S^3 (research/round-57-thick.md section 1)
            conn = True
            if not (la or lb) and all(W) and all(Wd):
                va = al + [h.upper() for h in al]
                vb = bl + [b.upper() for b in bl]
                conn = dmv.conn_without(dmv.wgraph(W), va, None) and dmv.conn_without(dmv.wgraph(Wd), vb, None)
            n2r = sum(map(len, W))
            if kind != 'NONE':
                verdict = 'WAVE'
            elif not all(W) or not all(Wd) or not conn or n2r <= 2:
                verdict = 'INCONCLUSIVE'
            else:
                verdict = 'NOT_S3'
            res.append(dict(i=i + 1, g=g, k=len(seqs[i]), degg=len(dseqs[GENS.index(g)]), n2=n2, nb=nb, merged=''.join(merged),
                            loc=' '.join(loc), kind=kind, verdict=verdict,
                            n2r=sum(map(len, W)), la=la, lb=lb, ca=ca, cb=cb, ma=ma, mb=mb, W=W, Wd=Wd))
    return D, res


def fmt_loops(l):
    return ','.join('%s%d' % (v, n) for v, n in sorted(l.items())) or '-'


def main():
    cols = (1, 2)
    if '--cols' in sys.argv:
        c = sys.argv[sys.argv.index('--cols') + 1].split(',')
        cols = (int(c[0]) - 1, int(c[1]) - 1)
    print('# reading\tpair(i:g)\tk\tdeg g\t|D2|\tbigons removed\t|D2\'|\tloops Gamma(D2\')\tloops Gamma*(D2\')'
          '\tcut vertices Gamma(D2\')\tcut vertices Gamma*(D2\')\tminimal R(D2\')\tminimal R*(D2\')\tmerged vertices'
          '\twave kind (AL*/AC*: alpha side at a merged vertex, loop/cut vertex; AL/AC: alpha side elsewhere; BL/BC: beta side)'
          '\twave vertices\tshortest pair\tCriterion H_k verdict (WAVE / NOT_S3 / INCONCLUSIVE)\tR(D2\')\tR*(D2\')\tinput line')
    lineno = 0
    for line in sys.stdin:
        lineno += 1
        if not line.strip() or line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        if len(f) <= max(cols):
            continue
        R = f[cols[0]].split(',')
        if '--fast' not in sys.argv:
            try:
                v, dual, info = dmv.verify(R, f[cols[1]])
            except (ValueError, KeyError):
                continue
            if v != 'DM':
                continue
        elif len(f) > 3 and f[3] not in ('DUALMIN', 'DM'):
            continue
        try:
            D, res = analyse(R, f[cols[1]])
        except (ValueError, KeyError) as ex:
            print(','.join(R), 'ERROR(%s)' % ex, sep='\t')
            continue
        if D is None:
            print(','.join(R), 'TRACE_FAILED', sep='\t')
            continue
        kmin = min((t['k'] for t in res), default=0)
        for t in res:
            print(','.join(R), '%d:%s' % (t['i'], t['g']), t['k'], t['degg'], t['n2'], t['nb'], t['n2r'],
                  fmt_loops(t['la']), fmt_loops(t['lb']), t['ca'], t['cb'], t['ma'], t['mb'], t['merged'], t['kind'],
                  t['loc'], 'MIN' if t['k'] == kmin else '-', t['verdict'], ','.join(t['W']), ','.join(t['Wd']), 'line%d' % lineno, sep='\t')
        if not res:
            print(','.join(R), 'NO_CANCELLING_PAIR', 'line%d' % lineno, sep='\t')


if __name__ == '__main__':
    main()
