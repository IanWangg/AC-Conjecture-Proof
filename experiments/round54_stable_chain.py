#!/usr/bin/env python3
"""Round 54 `stable` (research/round-54-stable.md, section 2): the chain spines P_V of B^3's class.

P_V (V >= 4): head vertices 0, 1, 2 (Round 53's d = 7 / d = 11 classes share them), m = V - 4 rungs c_0 .. c_{m-1}
(vertices 3 .. V - 2) and an end vertex c_m = V - 1 with a loop.  All chain vertices use the same slot labels (in-slots
0, 1; out-slots 2, 3); the connections are
    head -> c_0:      (2,0) -> (c_0,0) perm [-1,1,2,3],  (2,2) -> (c_0,1) perm [3,2,-1,0]
    c_k -> c_{k+1}:   (c_k,2) -> (c_{k+1},0) perm [1,3,-1,2],  (c_k,3) -> (c_{k+1},1) perm [2,0,3,-1]
    loop at c_m:      (c_m,2) <-> (c_m,3) perms [1,2,-1,0] / [3,0,1,-1]
P_4 and P_6 are Round 53's Gamma_3 (d = 7) and Gamma_5 (d = 11) classes (canonical codes compared by mm35).

  python3 -B round54_stable_chain.py slots VMIN VMAX > P.txt        slot file (Round 33 format) of P_VMIN .. P_VMAX
  python3 -B round54_stable_chain.py lt VMIN VMAX > P.lt            class-list lines "tw V code" (raw codes, not canonical)
  python3 -B round54_stable_chain.py check VMIN VMAX [--cert OUT]   for every V: the named face words; the tree-gauge
        solution (e1 = a, e2 = b, H1 = t, B_k = t^((-1)^(k+1)), L = t^((-1)^m), e4 = t^-(V-1)); every face relator
        evaluated in D_inf (a -> x, b -> y, t -> (yx)^2) and in D_q (q = least prime factor of 2V - 1; a -> 1,
        b -> sr 0, t -> r 1); the images of H_Sigma (closed walks of the triangle graph of Sigma, all of them through
        a spanning tree) in D_inf (must generate D_inf) and in D_q (must lie in {1, sr 0}); with --cert the D_q action
        on Z/q as BCERT lines for round48_stable_bcheck.py; the explicit potential of section 2.3 (every edge value of
        the triangle graph is r^(k(2n+1)) or s = sr 0).
  python3 -B round54_stable_chain.py head VMIN VMAX                 values of the closed walks in the head part of
        the triangle graph of Sigma (12 triangles of vertices 0, 1, 2), in D_inf (section 2.2).
"""
import os
import sys
from collections import deque
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402

HEAD = {
    (0, 0): ((1, 0), [-1, 1, 2, 3]), (0, 1): ((1, 1), [0, -1, 3, 2]), (0, 2): ((1, 2), [0, 3, -1, 1]),
    (0, 3): ((2, 3), [0, 1, 2, -1]),
    (1, 0): ((0, 0), [-1, 1, 2, 3]), (1, 1): ((0, 1), [0, -1, 3, 2]), (1, 2): ((0, 2), [0, 3, -1, 1]),
    (1, 3): ((2, 1), [2, 0, 3, -1]),
    (2, 1): ((1, 3), [1, -1, 0, 2]), (2, 3): ((0, 3), [0, 1, 2, -1]),
}


def build(V):
    assert V >= 4
    P = dict(HEAD)
    chain = list(range(3, V))
    c0 = chain[0]
    P[(2, 0)] = ((c0, 0), [-1, 1, 2, 3]); P[(c0, 0)] = ((2, 0), [-1, 1, 2, 3])
    P[(2, 2)] = ((c0, 1), [3, 2, -1, 0]); P[(c0, 1)] = ((2, 2), [3, -1, 1, 0])
    for k in range(V - 4):
        a, b = chain[k], chain[k + 1]
        P[(a, 2)] = ((b, 0), [1, 3, -1, 2]); P[(b, 0)] = ((a, 2), [-1, 0, 3, 1])
        P[(a, 3)] = ((b, 1), [2, 0, 3, -1]); P[(b, 1)] = ((a, 3), [1, -1, 0, 2])
    X = chain[-1]
    P[(X, 2)] = ((X, 3), [1, 2, -1, 0]); P[(X, 3)] = ((X, 2), [3, 0, 1, -1])
    partner = [4 * P[(h // 4, h % 4)][0][0] + P[(h // 4, h % 4)][0][1] for h in range(4 * V)]
    perm = [list(P[(h // 4, h % 4)][1]) for h in range(4 * V)]
    return partner, perm


def code_of(V, partner, perm):
    c = [V] + [0] * 12
    for h in range(4 * V):
        c += [partner[h] // 4, partner[h] % 4] + [perm[h][t] for t in range(4) if t != h % 4]
    return ' '.join(map(str, c))


def lpf(x):
    q = 2
    while q * q <= x:
        if x % q == 0:
            return q
        q += 1
    return x


def edge_names(V, partner):
    name = {}
    for h in range(4 * V):
        h2 = partner[h]
        if h > h2:
            continue
        v, s, w, t = h // 4, h % 4, h2 // 4, h2 % 4
        if v <= 2 and w <= 2:
            name[h] = {(0, 0): 'e0', (0, 1): 'e1', (0, 2): 'e2', (0, 3): 'e3', (1, 3): 'e4'}[(v, s)]
        elif v == 2:
            name[h] = 'H0' if s == 0 else 'H1'
        elif v == w:
            name[h] = 'L'
        else:
            name[h] = ('D%d' if s == 2 else 'B%d') % (v - 3)
    return name


# D_inf / D_q elements (k, e) = r^k s^e  (r = xy translation / rotation, s = x / sr 0 reflection);
# (k1, e1)(k2, e2) = (k1 + (-1)^e1 k2, e1 ^ e2).  x = (0, 1), y = (-1, 1), yx = (-1, 0).
def mul(A, B, q=0):
    k = A[0] + (-B[0] if A[1] else B[0])
    return (k % q if q else k, A[1] ^ B[1])


def inv(A, q=0):
    k = A[0] if A[1] else -A[0]
    return (k % q if q else k, A[1])


def pw(A, e, q=0):
    R = (0, 0)
    B = A if e >= 0 else inv(A, q)
    for _ in range(abs(e)):
        R = mul(R, B, q)
    return R


def labels(V, name, img_a, img_b, img_t, q=0):
    m, n = V - 4, V - 1
    lab = {}
    for h, nm in name.items():
        if nm in ('e0', 'e3', 'H0') or nm.startswith('D'):
            g = (0, 0)
        elif nm == 'e1':
            g = img_a
        elif nm == 'e2':
            g = img_b
        elif nm == 'e4':
            g = pw(img_t, -n, q)
        elif nm == 'H1':
            g = img_t
        elif nm == 'L':
            g = pw(img_t, (-1) ** m, q)
        else:  # B_k
            k = int(nm[1:])
            g = pw(img_t, (-1) ** (k + 1), q)
        lab[h] = g
    return lab


def potential_check(V):
    """The explicit potential of research/round-54-stable.md section 2.3 on the triangles of Sigma (rotation exponents
    as integers, s = sr 0): returns the set of edge values phi(x) g phi(y)^-1 (all must be r^(k(2n+1)) s^e)."""
    partner, perm = build(V)
    name = edge_names(V, partner)
    n = V - 1
    lab = labels(V, name, (0, 0), (0, 1), (1, 0))
    phi = {0: [(0, 0), (n, 0), (-n, 0), (n, 1)], 1: [(0, 0), (n, 0), (-n, 0), (-n, 0)],
           2: [(0, 0), (-(n + 1), 0), (-n, 0), (1, 0)]}
    for k in range(V - 3):
        j = k // 2
        phi[3 + k] = ([(2 + j, 0), (-(n + 1) - j, 0), (-n - j, 0), (1 + j, 0)] if k % 2 == 0 else
                      [(-(n + 2) - j, 0), (2 + j, 0), (1 + j, 0), (-(n + 1) - j, 0)])
    volt = {}
    for h, g in lab.items():
        volt[h] = g
        volt[partner[h]] = inv(g)
    vals = set()
    for h in range(4 * V):
        v, jj = h // 4, h % 4
        w = partner[h] // 4
        for i in range(4):
            if i != jj:
                vals.add(mul(mul(phi[v][i], volt[h]), inv(phi[w][perm[h][i]])))
    return vals


def analyse(V, cert=None):
    partner, perm = build(V)
    name = edge_names(V, partner)
    m, n = V - 4, V - 1
    p = 2 * n + 1
    q = lpf(p)
    fcs = faces(V, partner, perm)
    words = []
    for cyc, tw in fcs:
        w = []
        for (cv, ci, co) in cyc:
            h = 4 * cv + co
            h2 = partner[h]
            w.append((h, 1) if h < h2 else (h2, -1))
        words.append((w, tw))

    def ev(w, lab, q=0):
        R = (0, 0)
        for h, s in w:
            R = mul(R, lab[h] if s > 0 else inv(lab[h], q), q)
        return R
    ok = {}
    for tag, lab, qq in (('Dinf', labels(V, name, (0, 1), (-1, 1), (-2, 0)), 0),
                         ('Dq', labels(V, name, (0, 0), (0, 1), (1, 0), q), q)):
        good = True
        for w, tw in words:
            r = ev(w, lab, qq)
            if tw:
                r = mul(r, r, qq)
            good &= (r == (0, 0))
        ok[tag] = good
    # Sigma triangle graph: node (v, i); across half-edge h = 4v + j (j != i) to (w, perm_h(i)); voltage = edge label
    res = {}
    for tag, lab, qq in (('Dinf', labels(V, name, (0, 1), (-1, 1), (-2, 0)), 0),
                         ('Dq', labels(V, name, (0, 0), (0, 1), (1, 0), q), q)):
        volt = {}
        for h, g in lab.items():
            volt[h] = g
            volt[partner[h]] = inv(g, qq)
        adj = [[] for _ in range(4 * V)]
        for h in range(4 * V):
            v, j = h // 4, h % 4
            w = partner[h] // 4
            for i in range(4):
                if i != j:
                    adj[4 * v + i].append((4 * w + perm[h][i], volt[h]))
        phi = {0: (0, 0)}
        dq = deque([0])
        while dq:
            x = dq.popleft()
            for y, g in adj[x]:
                if y not in phi:
                    phi[y] = mul(phi[x], g, qq)
                    dq.append(y)
        assert len(phi) == 4 * V
        cyc = set()
        for x in range(4 * V):
            for y, g in adj[x]:
                cyc.add(mul(mul(phi[x], g, qq), inv(phi[y], qq), qq))
        if tag == 'Dinf':
            refl = sorted(c[0] for c in cyc if c[1] == 1)
            gg = 0
            for c in cyc:
                if c[1] == 0:
                    gg = gcd(gg, abs(c[0]))
            for i in range(1, len(refl)):
                gg = gcd(gg, refl[i] - refl[0])
            res['Hinf_onto'] = bool(refl) and gg == 1
        else:
            res['Hq'] = sorted(cyc)
            res['Hq_split'] = cyc <= {(0, 0), (0, 1)}
    line = None
    if cert is not None:
        lab = labels(V, name, (0, 0), (0, 1), (1, 0), q)
        edges = [h for h in range(4 * V) if h < partner[h]]
        perms = []
        for h in edges:
            gi = inv(lab[h], q)            # right action d -> g^{-1}(d); g = (k, e): d -> k + (-1)^e d
            perms.append('.'.join(str((gi[0] + (-d if gi[1] else d)) % q) for d in range(q)))
        line = 'BCERT chain54 n=%d rho=%s code=%s' % (q, ';'.join(perms), code_of(V, partner, perm))
        cert.write(line + '\n')
    pv = potential_check(V)
    res['pot_ok'] = all(c[0] % p == 0 and (c[1] == 0 or c[0] == 0) for c in pv)
    named = []
    for w, tw in words:
        named.append(('TW ' if tw else '') + ' '.join(name[h] + ("'" if s < 0 else '') for h, s in w))
    return dict(V=V, n=n, p=p, q=q, faces=len(fcs), tw=sum(1 for _, t in words if t), rels_Dinf=ok['Dinf'],
                rels_Dq=ok['Dq'], Hinf_onto=res['Hinf_onto'], Hq_split=res['Hq_split'], pot_ok=res['pot_ok'],
                named=named)


def head_walks(V):
    """cycle values (in D_inf, (k, e) = (xy)^k x^e) of the closed walks in the head part of the triangle graph"""
    partner, perm = build(V)
    name = edge_names(V, partner)
    lab = labels(V, name, (0, 1), (-1, 1), (-2, 0))
    volt = {}
    for h, g in lab.items():
        volt[h] = g
        volt[partner[h]] = inv(g)
    adj = {4 * v + i: [] for v in range(3) for i in range(4)}
    for h in range(12):
        v, j = h // 4, h % 4
        w = partner[h] // 4
        if w > 2:
            continue
        for i in range(4):
            if i != j:
                adj[4 * v + i].append((4 * w + perm[h][i], volt[h]))
    phi = {0: (0, 0)}
    dq = deque([0])
    while dq:
        x = dq.popleft()
        for y, g in adj[x]:
            if y not in phi:
                phi[y] = mul(phi[x], g)
                dq.append(y)
    vals = set()
    for x in phi:
        for y, g in adj[x]:
            vals.add(mul(mul(phi[x], g), inv(phi[y])))
    return len(phi), sorted(vals)


def main():
    mode, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if mode == 'slots':
        for V in range(lo, hi + 1):
            partner, perm = build(V)
            print('P%d %d' % (V, V))
            for h in range(4 * V):
                print(partner[h], *perm[h])
    elif mode == 'lt':
        for V in range(lo, hi + 1):
            partner, perm = build(V)
            print('2 %d %s' % (V, code_of(V, partner, perm)))
    elif mode == 'head':
        for V in range(lo, hi + 1):
            nn, vals = head_walks(V)
            print('V=%d n=%d head triangles reached %d, closed-walk values (k,e)=(xy)^k x^e: %s' % (V, V - 1, nn, vals))
    elif mode == 'check':
        cert = open(sys.argv[sys.argv.index('--cert') + 1], 'w') if '--cert' in sys.argv else None
        allok = True
        for V in range(lo, hi + 1):
            r = analyse(V, cert)
            good = r['rels_Dinf'] and r['rels_Dq'] and r['Hinf_onto'] and r['Hq_split'] and r['faces'] == V + 1 \
                and r['tw'] == 2 and r['pot_ok']
            allok &= good
            print('V=%d n=%d 2n+1=%d q=%d faces=%d tw=%d rels->Dinf %s rels->Dq %s H_Sigma->Dinf onto %s '
                  'H_Sigma->Dq in {1,sr0} %s potential(2.3) %s' % (r['V'], r['n'], r['p'], r['q'], r['faces'], r['tw'],
                                                 r['rels_Dinf'], r['rels_Dq'], r['Hinf_onto'], r['Hq_split'], r['pot_ok']))
            if V <= 9 or '--faces' in sys.argv:
                for f in r['named']:
                    print('    ' + f)
        print('ALL OK' if allok else 'FAILURE')
        if cert:
            cert.close()


if __name__ == '__main__':
    main()
