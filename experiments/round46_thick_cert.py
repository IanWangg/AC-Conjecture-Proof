#!/usr/bin/env python3
"""Round 46 (track thick): explicit AC certificates for the descents of Theorem M (independent of the C++ code).

For every orbit of an OUTPREFIX.orbits.tsv (experiments/round46_thick_heeg.cpp) with descends = 1, this script
re-derives a descent from the orbit key with its own code and writes an AC certificate in the format of
experiments/round24_coordinator_acverify.py, in the ORIGINAL basis of the key:
  * the current representative is R = cyc(phi(T)), T the current relators (original basis), phi in Aut(F2);
  * Whitehead step: a transvection tau with |cyc(tau R)| < |R| (phi <- tau phi; no AC move);
  * wave step (HOT): R_j = cyclic(rho v), rho a rotation of R_k^eps; then phi(T_j) = g (v rho) g^-1 and
    phi(T_k)^eps = f rho f^-1 with explicit g, f; with c = g f^-1 the AC moves
        conj T_k by psi(c);  T_j <- T_j T_k^(-eps);  conj T_k by psi(c)^-1          (psi = phi^-1)
    give phi(T_j) = g v g^-1.  The script asserts |cyc(phi T)| drops strictly at every wave step and records the
    cyclic lengths;
  * at length 2: conjugate each T_i so that phi(T_i) is a single letter; T is then a free basis.
The certificate is checked by round24_coordinator_acverify.py (call with --verify).

Usage: python3 -I -B round46_thick_cert.py ORBITS.tsv OUTDIR [--verify ACVERIFY.py] [--max N]
"""
import json
import os
import subprocess
import sys

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INVL[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def split_conj(w):
    """reduced w = h u h^-1 with u cyclically reduced; returns (h, u)"""
    w = red(w)
    i = 0
    while len(w) - 2 * i >= 2 and w[i] == INVL[w[len(w) - 1 - i]]:
        i += 1
    return w[:i], w[i:len(w) - i]


def cyc(w):
    return split_conj(w)[1]


def apply(aut, w):            # aut = (image of x, image of y)
    m = {'x': aut[0], 'X': inv(aut[0]), 'y': aut[1], 'Y': inv(aut[1])}
    return red(''.join(m[c] for c in w))


def compose(a, b):            # a after b
    return (apply(a, b[0]), apply(a, b[1]))


TRANS = [('x', 'yx'), ('x', 'Xy'), ('x', 'yX'), ('x', 'xy'), ('xy', 'y'), ('Yx', 'y'), ('xY', 'y'), ('yx', 'y')]
TINV = [2, 3, 0, 1, 6, 7, 4, 5]


def canon(ws):
    out = []
    for w in ws:
        cands = []
        for v in (w, inv(w)):
            cands += [v[i:] + v[:i] for i in range(len(v))]
        out.append(min(cands))
    return tuple(sorted(out))


def search(R, depth, dead):
    """R: tuple of 2 cyclically reduced words.  Returns a list of steps to length 2 or None."""
    L = len(R[0]) + len(R[1])
    if L == 2:
        return []
    for t in range(8):
        S = tuple(cyc(apply(TRANS[t], w)) for w in R)
        if len(S[0]) + len(S[1]) < L:
            rest = search(S, depth + 1, dead)
            return None if rest is None else [('wh', t)] + rest
    key = canon(R)
    if key in dead or depth > 200:
        return None
    for j in (0, 1):
        k = 1 - j
        A, B = R[j], R[k]
        m, n = len(A), len(B)
        if n >= m:
            continue
        for eps in (1, -1):
            Bt = B if eps == 1 else inv(B)
            for s in range(m):
                for r in range(n):
                    if all(A[(s + q) % m] == Bt[(r + q) % n] for q in range(n)):
                        v = ''.join(A[(s + q) % m] for q in range(n, m))
                        v = cyc(v)
                        if not v:
                            continue
                        S = [None, None]
                        S[j], S[k] = v, B
                        rest = search(tuple(S), depth + 1, dead)
                        if rest is not None:
                            return [('wave', j, eps, canon([v])[0])] + rest
    dead.add(key)
    return None


def certificate(key):
    T = key.split(',')
    R0 = tuple(T)
    steps = search(R0, 0, set())
    if steps is None:
        return None, None
    phi = ('x', 'y')
    psi = ('x', 'y')
    moves = []
    lens = [len(T[0]) + len(T[1])]
    for st in steps:
        cur = [cyc(apply(phi, w)) for w in T]
        if st[0] == 'wh':
            t = st[1]
            phi = compose(TRANS[t], phi)
            psi = compose(psi, TRANS[TINV[t]])
            continue
        _, j, eps, vkey = st
        k = 1 - j
        hj, uj = split_conj(apply(phi, T[j]))
        hk, uk = split_conj(apply(phi, T[k]))
        assert uj == cur[j] and uk == cur[k]
        m, n = len(uj), len(uk)
        ue0 = uk if eps == 1 else inv(uk)
        found = None
        for s in range(m):
            for r in range(n):
                if all(uj[(s + q) % m] == ue0[(r + q) % n] for q in range(n)):
                    vv = cyc(''.join(uj[(s + q) % m] for q in range(n, m)))
                    if vv and canon([vv])[0] == vkey:
                        found = (s, r)
                        break
            if found:
                break
        assert found is not None
        s, r = found
        # rho occupies positions s..s+n-1 of uj; rotate uj to start right after rho: v rho
        p = (s + n) % m
        g = red(hj + uj[:p])              # phi(T_j) = g (uj[p:] + uj[:p]) g^-1
        rot = uj[p:] + uj[:p]
        rho = rot[m - n:]
        # phi(T_k)^eps = hk' (uk^eps) hk'^-1 ; rho is the rotation of uk^eps starting at position r
        if eps == 1:
            he, ue = hk, uk
        else:
            he, ue = hk, inv(uk)
        assert ue[r:] + ue[:r] == rho
        f = red(he + ue[:r])              # phi(T_k)^eps = f rho f^-1
        c = red(g + inv(f))
        w = apply(psi, c)
        moves.append({'op': 'conj', 'i': k, 'w': w})
        moves.append({'op': 'mul', 'i': j, 'j': k, 'side': 'R', 'sign': -eps})
        moves.append({'op': 'conj', 'i': k, 'w': inv(w)})
        Tn = list(T)
        Tn[k] = red(w + T[k] + inv(w))
        Tn[j] = red(Tn[j] + (Tn[k] if eps == -1 else inv(Tn[k])))
        Tn[k] = red(inv(w) + Tn[k] + w)
        assert Tn[k] == red(T[k])
        newc = [cyc(apply(phi, x)) for x in Tn]
        assert sorted(map(len, newc)) and len(newc[0]) + len(newc[1]) < len(cur[0]) + len(cur[1])
        T = Tn
        lens.append(len(newc[0]) + len(newc[1]))
    # final: phi(T_i) = h_i l_i h_i^-1 with single letters l_i
    for i in (0, 1):
        h, u = split_conj(apply(phi, T[i]))
        assert len(u) == 1
        if h:
            moves.append({'op': 'conj', 'i': i, 'w': inv(apply(psi, h))})
    return {'start': list(R0), 'generators': 'xy', 'moves': moves, 'target': 'basis', 'stable': False,
            'note': 'Round 46 thick: descent of Theorem M (wave steps of Homma-Ochiai-Takahashi), cyclic lengths '
                    + ' -> '.join(map(str, lens))}, lens


def main():
    tsv, outdir = sys.argv[1], sys.argv[2]
    ver = sys.argv[sys.argv.index('--verify') + 1] if '--verify' in sys.argv else None
    mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 10 ** 9
    os.makedirs(outdir, exist_ok=True)
    n = ok = fail = nocert = 0
    allc = []
    for line in open(tsv):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        key, minlen, desc = f[0], int(f[1]), int(f[6])
        if minlen <= 2 or desc != 1:
            continue
        if n >= mx:
            break
        n += 1
        cert, lens = certificate(key)
        if cert is None:
            nocert += 1
            print('NO DESCENT FOUND', key)
            continue
        mono = all(lens[i + 1] < lens[i] for i in range(len(lens) - 1)) and lens[0] == minlen
        allc.append(cert)
        if ver:
            p = os.path.join(outdir, 'cert.json')
            json.dump(cert, open(p, 'w'))
            r = subprocess.run([sys.executable, '-I', '-B', ver, p], capture_output=True, text=True)
            res = json.loads(r.stdout) if r.stdout.strip().startswith('{') else {'ok': False}
            if res.get('ok') and mono:
                ok += 1
            else:
                fail += 1
                print('FAIL', key, r.stdout[:200], r.stderr[:200])
    json.dump(allc, open(os.path.join(outdir, 'certificates.json'), 'w'))
    print(json.dumps({'orbits': n, 'certificates': len(allc), 'acverify_ok_and_monotone': ok, 'failed': fail,
                      'no_descent': nocert}))


if __name__ == '__main__':
    main()
