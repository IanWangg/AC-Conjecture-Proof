#!/usr/bin/env python3
"""Round 39, track collapse: mine K-uniform free-group identities between the partner templates of every multi-K shape.

Question.  For a relator shape W_K and two partner templates u, v (cyclic words in x, y whose x-runs are a + bK), is
u conjugate to v^{+-1} in G = <x, y | W_K> for every K by ONE application of the relator, i.e. is there a free-group
identity  u = c W^{-e} c^-1 . g v^d g^-1  (e, d = +-1) with K-uniform c, g?

Method (complete for one application at a fixed K, then lifted to all K).
* Lemma (normal form of a product of two conjugates, proved in research/round-39-collapse.md section 1): for cyclically
  reduced A, B in a free group, every cyclic word A^g B^h is either the cyclic reduction of A' B' for rotations A', B'
  of A, B, or a cyclically reduced word A' h B' h^-1 of length |A| + |B| + 2|h| (h != 1) without cancellation.
  So "v^{+-1} ~ W^e u" is decided by scanning all rotation pairs (plus the long case).
* The scan runs in F2 at K1 (default 13) on the instantiated templates.  Each solution is lifted to the K-uniform group
  H = <x, z | [x, z]> * <t> (z = x^K, t = y) by writing every cut inside an x-run as x^(a1) z^(b1) with
  b1 = round(i / K1), and the identity is then checked exactly in H.  An identity in H holds in F2 for every K.
* Two-step identities u ~ w ~ v (w any cyclic word, one relator application each) are found from the common keys of
  the one-step neighbourhoods, again lifted to H and checked there.

Output: results/round39_collapse_mine.txt (per shape: templates, identity edges, collapse components, and the reduced
questions of the observed pair templates; an observed pair inside one component would be an elimination candidate)
and a JSON file with the identities for the Lean generator.
Usage: python3 experiments/round39_collapse_mine.py [--K1 13] [--two] [--json FILE] [--shapes i,j,..]
"""
import sys, os, json, time
from collections import defaultdict, Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round39_collapse_lib import (red, cred, winv, ckey, cyc_strip, hnorm, hmul, hinv, hcyc, hkey, hfmt, hparse, hinst,
                                  kround, tokenize_cyc, partner_zsum, shape_word, shape_H, shapes, check_shape_word)


def positions(w_h, K1):
    """instantiate the H word at K1 and record for each letter position (syllable index, offset)"""
    s = []
    pos = []
    for si, syl in enumerate(w_h):
        if syl[0] == 'x':
            L = syl[1] + syl[2] * K1
            ch = 'x' if L > 0 else 'X'
            n = abs(L)
        else:
            L = syl[1]
            ch = 'y' if L > 0 else 'Y'
            n = abs(L)
        for o in range(n):
            s.append(ch)
            pos.append((si, o))
    return ''.join(s), pos


def prefix_H(w_h, si, o, K1):
    """the H word of the first letters of the instantiation up to (syllable si, offset o), lifted naturally"""
    pre = [tuple(x) for x in w_h[:si]]
    if o > 0:
        syl = w_h[si]
        if syl[0] == 'x':
            L = syl[1] + syl[2] * K1
            i1 = o if L > 0 else -o
            b1 = kround(i1, K1)
            pre.append(('x', i1 - b1 * K1, b1))
        else:
            pre.append(('t', o if syl[1] > 0 else -o))
    return hnorm(pre)


def rot_prefix(w_h, s, pos, p, K1):
    if p == 0 or p == len(s):
        return []
    si, o = pos[p]
    return prefix_H(w_h, si, o, K1)


def one_step(W_h, U_h, K1):
    """all (e, p_a, p_b, F2 key, Pi_H) with Pi = rot(W^e, p_a) rot(U, p_b) cyclically reduced; Pi_H its H lift"""
    out = []
    Bs, Bpos = positions(U_h, K1)
    for e in (1, -1):
        A_h = W_h if e == 1 else hinv(W_h)
        As, Apos = positions(A_h, K1)
        nA, nB = len(As), len(Bs)
        for pa in range(nA):
            Ar = As[pa:] + As[:pa]
            for pb in range(nB):
                Br = Bs[pb:] + Bs[:pb]
                out.append((e, pa, pb, Ar + Br))
    return out, (Bs, Bpos)


def lift_pi(W_h, U_h, e, pa, pb, K1):
    A_h = W_h if e == 1 else hinv(W_h)
    As, Apos = positions(A_h, K1)
    Bs, Bpos = positions(U_h, K1)
    PA = rot_prefix(A_h, As, Apos, pa, K1)
    PB = rot_prefix(U_h, Bs, Bpos, pb, K1)
    Pi = hmul(hinv(PA), A_h, PA, hinv(PB), U_h, PB)
    return Pi, PA, PB


def identity_from(W_h, U_h, V_h, e, pa, pb, K1):
    """try to turn a rotation solution into an exact H identity U = c W^-e c^-1 . g V^d g^-1; return dict or None"""
    Pi, PA, PB = lift_pi(W_h, U_h, e, pa, pb, K1)
    if hkey(Pi) != hkey(V_h):
        return None
    ee, Pi0 = hcyc(Pi)
    ee = hnorm(ee)
    for d in (1, -1):
        Vd = V_h if d == 1 else hinv(V_h)
        _, Vd0 = hcyc(Vd)
        if Vd0 != hnorm(Vd):
            continue
        n = len(Vd)
        for r in range(n):
            if [tuple(x) for x in Vd[r:] + Vd[:r]] == [tuple(x) for x in Pi0]:
                PC = hnorm(Vd[:r])
                c = hmul(PB, hinv(PA))
                g = hmul(PB, ee, hinv(PC))
                We = W_h if e == 1 else hinv(W_h)
                rhs = hmul(c, hinv(We), hinv(c), g, Vd, hinv(g))
                if hnorm(U_h) == rhs:
                    return {'e': -e, 'd': d, 'c': hfmt(c), 'g': hfmt(g), 'u': hfmt(U_h), 'v': hfmt(V_h), 'W': hfmt(W_h)}
    return None


def long_case(W_h, U_h, V_h, K1):
    """V^{+-1} = A' h U' h^-1 literally (no cancellation), A' a rotation of W^{+-1}"""
    Us = hinst(U_h, K1)
    Vs = hinst(V_h, K1)
    if len(Vs) < len(hinst(W_h, K1)) + len(Us) + 2:
        return False
    Ws = hinst(W_h, K1)
    rotsW = set()
    for A in (Ws, winv(Ws)):
        for i in range(len(A)):
            rotsW.add(A[i:] + A[:i])
    kU = ckey(Us)
    nW = len(Ws)
    for C in (Vs, winv(Vs)):
        for i in range(len(C)):
            R = C[i:] + C[:i]
            if R[:nW] in rotsW:
                h, R0 = cyc_strip(R[nW:])
                if ckey(R0) == kU:
                    return True
    return False


def main():
    K1 = 13
    if '--K1' in sys.argv:
        K1 = int(sys.argv[sys.argv.index('--K1') + 1])
    two = '--two' in sys.argv
    jfile = None
    if '--json' in sys.argv:
        jfile = sys.argv[sys.argv.index('--json') + 1]
    only = None
    if '--shapes' in sys.argv:
        only = set(int(a) for a in sys.argv[sys.argv.index('--shapes') + 1].split(','))
    t0 = time.time()
    shs = shapes(multi_only=True)
    print('# Round 39, track collapse: python3 experiments/round39_collapse_mine.py %s' % ' '.join(sys.argv[1:]))
    print('# multi-K shapes: %d, cases %d; one-step scan in F2 at K1 = %d, lifted to H and checked exactly' %
          (len(shs), sum(len(s['cases']) for s in shs), K1))
    allid = []
    shapeinfo = []
    tot = Counter()
    for S in shs:
        if only is not None and S['index'] not in only:
            continue
        sh = S['sh']
        W_h = shape_H(sh)
        bad = 0
        temps = {}
        pairs = Counter()
        pairK = defaultdict(set)
        for K, W, u, v, cands, srcs in S['cases']:
            if not check_shape_word(sh, K, W):
                bad += 1
                continue
            names = []
            for p in (u, v):
                th = tokenize_cyc(p, K, partner_zsum(W_h, p, K))
                assert ckey(hinst(th, K)) == ckey(p), (p, K, th)
                key = hkey(th)
                if key not in temps:
                    temps[key] = {'h': [tuple(x) for x in hcyc(th)[1]], 'K': set(), 'n': 0}
                temps[key]['K'].add(K)
                temps[key]['n'] += 1
                names.append(key)
            pr = tuple(sorted(names))
            pairs[pr] += 1
            pairK[pr].add(K)
        keys = sorted(temps, key=lambda k: (len(hfmt(temps[k]['h'])), hfmt(temps[k]['h'])))
        name = {k: 'T%d' % i for i, k in enumerate(keys)}
        # F2 keys of the instantiated templates
        f2key = {k: ckey(hinst(temps[k]['h'], K1)) for k in keys}
        byf2 = defaultdict(list)
        for k in keys:
            byf2[f2key[k]].append(k)
        # zero-step coincidences (same cyclic word at K1 but different templates)
        edges = []
        for f, ks in byf2.items():
            for a in ks[1:]:
                edges.append((ks[0], a, 'F2-equal-at-K1', None))
        # one-step neighbourhoods
        N1 = {}
        for k in keys:
            sols, _ = one_step(W_h, temps[k]['h'], K1)
            nb = defaultdict(list)
            for e, pa, pb, word in sols:
                kk = ckey(word)
                nb[kk].append((e, pa, pb))
            N1[k] = nb
        nid = 0
        nnon = 0
        for a in keys:
            for b in keys:
                if a >= b:
                    continue
                found = None
                nonuni = False
                for (x, y) in ((a, b), (b, a)):
                    for e, pa, pb in N1[x].get(f2key[y], []):
                        r = identity_from(W_h, temps[x]['h'], temps[y]['h'], e, pa, pb, K1)
                        if r is not None:
                            found = (x, y, r)
                            break
                        nonuni = True
                    if found:
                        break
                if found:
                    edges.append((found[0], found[1], 'one-step', found[2]))
                    nid += 1
                elif long_case(W_h, temps[a]['h'], temps[b]['h'], K1) or long_case(W_h, temps[b]['h'], temps[a]['h'], K1):
                    edges.append((a, b, 'one-step-long', None))
                    nid += 1
                elif nonuni:
                    nnon += 1
        # two-step: common neighbours, lifted
        n2 = 0
        if two:
            comp0 = {k: k for k in keys}

            def find(c, k):
                while c[k] != k:
                    c[k] = c[c[k]]
                    k = c[k]
                return k
            for a, b, kind, r in edges:
                comp0[find(comp0, a)] = find(comp0, b)
            liftcache = {}
            for a in keys:
                for b in keys:
                    if a >= b or find(comp0, a) == find(comp0, b):
                        continue
                    common = set(N1[a]) & set(N1[b])
                    ok = None
                    for kk in common:
                        ha = set()
                        for e, pa, pb in N1[a][kk][:6]:
                            Pi, _, _ = lift_pi(W_h, temps[a]['h'], e, pa, pb, K1)
                            ha.add(hkey(Pi))
                        for e, pa, pb in N1[b][kk][:6]:
                            Pi, _, _ = lift_pi(W_h, temps[b]['h'], e, pa, pb, K1)
                            if hkey(Pi) in ha:
                                ok = (kk, e, pa, pb)
                                break
                        if ok:
                            break
                    if ok:
                        # explicit chain a ~ M ~ b through the lifted intermediate word M (cyclically reduced)
                        kk, e2, pa2, pb2 = ok
                        Pi_b, _, _ = lift_pi(W_h, temps[b]['h'], e2, pa2, pb2, K1)
                        M = [tuple(x) for x in hcyc(Pi_b)[1]]
                        rb = identity_from(W_h, temps[b]['h'], M, e2, pa2, pb2, K1)
                        ra = None
                        for e, pa, pb in N1[a][kk]:
                            ra = identity_from(W_h, temps[a]['h'], M, e, pa, pb, K1)
                            if ra is not None:
                                break
                        if ra is None or rb is None:
                            continue
                        edges.append((a, b, 'two-step', {'via': hfmt(M), 'ra': ra, 'rb': rb}))
                        comp0[find(comp0, a)] = find(comp0, b)
                        n2 += 1
        # components
        comp = {k: k for k in keys}

        def fnd(k):
            while comp[k] != k:
                comp[k] = comp[comp[k]]
                k = comp[k]
            return k
        for a, b, kind, r in edges:
            comp[fnd(a)] = fnd(b)
        cl = defaultdict(list)
        for k in keys:
            cl[fnd(k)].append(k)
        cname = {}
        for i, (root, mem) in enumerate(sorted(cl.items(), key=lambda kv: min(int(name[m][1:]) for m in kv[1]))):
            for m in mem:
                cname[m] = 'C%d' % i
        q = Counter()
        same = []
        for pr, n in pairs.items():
            ca, cb = cname[pr[0]], cname[pr[1]]
            q[tuple(sorted((ca, cb)))] += n
            if ca == cb:
                same.append(pr)
        tot['shapes'] += 1
        tot['cases'] += sum(pairs.values())
        tot['templates'] += len(keys)
        tot['components'] += len(cl)
        tot['pairtemplates'] += len(pairs)
        tot['questions'] += len(q)
        tot['onestep'] += nid
        tot['twostep'] += n2
        tot['same'] += len(same)
        print('#')
        print('SHAPE %d  %s  K=%s cases=%d (bad frame %d)  relator(H)=%s' % (
            S['index'], sh, ','.join(map(str, S['Ks'])), sum(pairs.values()), bad, hfmt(W_h)))
        print('  templates %d, pair templates %d, one-step identities %d (non-uniform one-step matches %d), two-step %d,'
              ' components %d, reduced questions %d, observed pairs inside one component: %d' % (
                  len(keys), len(pairs), nid, nnon, n2, len(cl), len(q), len(same)))
        for k in keys:
            print('  %-4s %-3s K=%-8s n=%-3d %s' % (name[k], cname[k], ','.join(map(str, sorted(temps[k]['K']))),
                                                   temps[k]['n'], hfmt(temps[k]['h'])))
        for a, b, kind, r in edges:
            if r is not None and kind == 'one-step':
                print('  EDGE %s ~ %s  %s  u = c W^%+d c^-1 . g v^%+d g^-1  c=%s g=%s' % (
                    name[a], name[b], kind, r['e'], r['d'], r['c'] or '1', r['g'] or '1'))
                allid.append({'shape': S['index'], 'sh': sh, 'a': name[a], 'b': name[b], 'kind': kind, 'ids': [r]})
            elif r is not None and kind == 'two-step':
                print('  EDGE %s ~ %s  %s  via M=%s  [%s: W^%+d c=%s g=%s] [%s: W^%+d c=%s g=%s]' % (
                    name[a], name[b], kind, r['via'], name[a], r['ra']['e'], r['ra']['c'] or '1', r['ra']['g'] or '1',
                    name[b], r['rb']['e'], r['rb']['c'] or '1', r['rb']['g'] or '1'))
                allid.append({'shape': S['index'], 'sh': sh, 'a': name[a], 'b': name[b], 'kind': kind, 'via': r['via'],
                              'ids': [r['ra'], r['rb']]})
            else:
                print('  EDGE %s ~ %s  %s' % (name[a], name[b], kind))
        shapeinfo.append({'shape': S['index'], 'sh': sh, 'W': hfmt(W_h), 'Ks': S['Ks'],
                          'templates': {name[k]: {'h': hfmt(temps[k]['h']), 'K': sorted(temps[k]['K']), 'n': temps[k]['n'],
                                                  'comp': cname[k]} for k in keys},
                          'pairs': [[name[pr[0]], name[pr[1]], n, sorted(pairK[pr])] for pr, n in pairs.items()],
                          'questions': [[ca, cb, n] for (ca, cb), n in q.items()]})
        for (ca, cb), n in sorted(q.items(), key=lambda kv: -kv[1]):
            print('  QUESTION %s vs %s : %d cases%s' % (ca, cb, n, '  <-- SAME COMPONENT' if ca == cb else ''))
        sys.stdout.flush()
    print('#')
    print('# TOTAL', dict(tot), 'time %.1fs' % (time.time() - t0))
    if jfile:
        json.dump({'K1': K1, 'identities': allid, 'shapes': shapeinfo}, open(jfile, 'w'), indent=0)


if __name__ == '__main__':
    main()
