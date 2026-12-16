#!/usr/bin/env python3
"""Round 47 (track thick): length-capped AC search in rank 3 with explicit AC certificates (independent of the C++
code in round47_thick_g3x.cpp; written for this round).

A node carries the current relators T (ORIGINAL basis, freely reduced words), an automorphism phi with inverse psi
(images of x, y, z) and the representative R_i = core(phi(T_i)), phi(T_i) = g_i R_i g_i^-1.  Moves:
  * Nielsen transvection tau (g -> g h^e or g -> h^e g, 24 of them): phi <- tau phi, no AC move;
  * product R_j <- cyc(rot_a(R_j) rot_b(R_k)^s): with u = R_j[:a], v = R_k[:b], c = g_j u (g_k v)^-1 the AC moves
        conj T_k by psi(c);  T_j <- T_j T_k^s;  conj T_k by psi(c)^-1
    give phi(T_j') = phi(T_j) c phi(T_k)^s c^-1 = (g_j u) rot_a(R_j) rot_b(R_k)^s (g_j u)^-1.
Only nodes with total length |R| <= CAP are kept; best-first by |R|; visited = R up to rotation/inversion of each word.
Success: every R_i a single letter; then T_i is conjugated to psi(l_i), and {psi(l_i)} is a free basis.
Each certificate (format of experiments/round24_coordinator_acverify.py, target "basis") is checked by acverify.

Usage: python3 -I -B round47_thick_acpath.py TRIPLES.txt OUT.json CAPSLACK MAXNODES [--verify ACVERIFY.py]
  TRIPLES.txt: lines "w1,w2,w3" (optionally preceded by a name and a space); CAP = |start| + CAPSLACK.
"""
import heapq
import json
import os
import subprocess
import sys
import tempfile

GENS = 'xyz'
INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 'z': 'Z', 'Z': 'z'}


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
    w = red(w)
    i = 0
    while len(w) - 2 * i >= 2 and w[i] == INVL[w[len(w) - 1 - i]]:
        i += 1
    return w[:i], w[i:len(w) - i]


def apply(aut, w):
    m = {}
    for k, g in enumerate(GENS):
        m[g] = aut[k]
        m[g.upper()] = inv(aut[k])
    return red(''.join(m[c] for c in w))


def ckey(w):
    c = []
    for v in (w, inv(w)):
        c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c) if c else ''


def canon(R):
    return tuple(sorted(ckey(w) for w in R))


TRANS_DESC = []      # (generator index, other generator, exponent +-1, side) of each transvection


def transvections():
    out = []
    for gi, g in enumerate(GENS):
        for h in GENS:
            if h == g:
                continue
            for e in (h, h.upper()):
                for side in ('R', 'L'):
                    img = list(GENS)
                    img[gi] = g + e if side == 'R' else e + g
                    ie = inv(e)
                    iimg = list(GENS)
                    iimg[gi] = g + ie if side == 'R' else ie + g
                    out.append((tuple(img), tuple(iimg)))
                    TRANS_DESC.append((gi, h, 1 if e == h else -1, side))
    return out


TRANS = transvections()


def search(start, cap, maxnodes):
    T0 = tuple(red(w) for w in start)
    phi0 = tuple(GENS)
    nodes = []           # (T, phi, psi, R, g, parent, moves)
    seen = set()
    heap = []

    def add(T, phi, psi, parent, moves, tv=None):
        R, g = [], []
        for t in T:
            gg, rr = split_conj(apply(phi, t))
            R.append(rr)
            g.append(gg)
        if any(not r for r in R):
            return None
        L = sum(len(r) for r in R)
        if L > cap:
            return None
        k = canon(R)
        if k in seen:
            return None
        seen.add(k)
        nodes.append((T, phi, psi, tuple(R), tuple(g), parent, moves, tv))
        heapq.heappush(heap, (L, len(nodes) - 1))
        return len(nodes) - 1

    add(T0, phi0, phi0, -1, [])
    while heap and len(nodes) < maxnodes:
        L, ni = heapq.heappop(heap)
        T, phi, psi, R, g, parent, moves, _tv = nodes[ni]
        if all(len(r) == 1 for r in R):
            # final conjugations and the full move list
            path = []
            tvs = []
            cur = ni
            while cur >= 0:
                path.append(nodes[cur][6])
                if nodes[cur][7] is not None:
                    tvs.append(nodes[cur][7])
                cur = nodes[cur][5]
            mv = [m for ms in reversed(path) for m in ms]
            for i in range(3):
                w = inv(apply(psi, g[i]))
                if w:
                    mv.append({'op': 'conj', 'i': i, 'w': w})
            # now T_i = psi(l_i) with l_i = R_i a letter; psi = tau_1^-1 ... tau_m^-1 (tvs holds tau_m, ..., tau_1).
            # Right-composing psi with tau_m, ..., tau_1 is a sequence of Nielsen moves on the tuple and ends at the
            # letters l_i themselves (so that the basis test of acverify needs no lateral Nielsen moves).
            pos = {}
            for i in range(3):
                pos[R[i].lower()] = (i, 1 if R[i].islower() else -1)
            for t in tvs:
                gi, h, e, side = TRANS_DESC[t]
                ig, sg = pos[GENS[gi]]
                ih, sh = pos[h]
                if side == 'R':
                    mv.append({'op': 'mul', 'i': ig, 'j': ih, 'side': 'R' if sg == 1 else 'L', 'sign': e * sh * sg})
                else:
                    mv.append({'op': 'mul', 'i': ig, 'j': ih, 'side': 'L' if sg == 1 else 'R', 'sign': e * sh * sg})
            return mv, len(nodes)
        for ti, (img, iimg) in enumerate(TRANS):      # phi' = tau o phi, psi' = psi o tau^-1
            nphi = tuple(apply(img, phi[k]) for k in range(3))
            npsi = tuple(apply(psi, iimg[k]) for k in range(3))
            add(T, nphi, npsi, ni, [], ti)
        for j in range(3):
            for k in range(3):
                if j == k:
                    continue
                Rj, Rk = R[j], R[k]
                rest = L - len(Rj)
                for s in (1, -1):
                    for a in range(len(Rj)):
                        u = Rj[:a]
                        rj = Rj[a:] + Rj[:a]
                        for b in range(len(Rk)):
                            v = Rk[:b]
                            rk = Rk[b:] + Rk[:b]
                            W = split_conj(rj + (rk if s == 1 else inv(rk)))[1]
                            if not W or len(W) + rest > cap:
                                continue
                            c = red(g[j] + u + inv(g[k] + v))
                            pc = apply(psi, c)
                            Tk = T[k]
                            Tj = red(T[j] + pc + (Tk if s == 1 else inv(Tk)) + inv(pc))
                            nT = list(T)
                            nT[j] = Tj
                            mv = []
                            if pc:
                                mv.append({'op': 'conj', 'i': k, 'w': pc})
                            mv.append({'op': 'mul', 'i': j, 'j': k, 'side': 'R', 'sign': s})
                            if pc:
                                mv.append({'op': 'conj', 'i': k, 'w': inv(pc)})
                            add(tuple(nT), phi, psi, ni, mv)
    return None, len(nodes)


def main():
    args = sys.argv[1:]
    ver = None
    if '--verify' in args:
        ver = args[args.index('--verify') + 1]
        del args[args.index('--verify'):args.index('--verify') + 2]
    fin, fout, slack, maxnodes = args[0], args[1], int(args[2]), int(args[3])
    res = []
    for line in open(fin):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        name, tr = ('-', line) if ' ' not in line else line.split(' ', 1)
        ws = [w for w in tr.replace(',', ' ').split()]
        cap = sum(len(w) for w in ws) + slack
        mv, nn = search(ws, cap, maxnodes)
        row = {'name': name, 'start': ws, 'cap': cap, 'nodes': nn, 'found': mv is not None}
        if mv is not None:
            cert = {'start': ws, 'generators': GENS, 'moves': mv, 'target': 'basis', 'stable': False}
            row['certificate'] = cert
            if ver:
                with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, dir=os.path.dirname(os.path.abspath(fout))) as tf:
                    json.dump(cert, tf)
                    tp = tf.name
                r = subprocess.run([sys.executable, '-I', '-B', ver, tp], capture_output=True, text=True)
                os.unlink(tp)
                out = json.loads(r.stdout) if r.stdout.strip().startswith('{') else {'ok': False}
                row['acverify_ok'] = bool(out.get('ok'))
                row['peak_total_length'] = out.get('peak_total_length')
        res.append(row)
        print(name, ','.join(ws), 'cap', cap, 'nodes', nn, 'found', mv is not None, 'acverify', row.get('acverify_ok'),
              'peak', row.get('peak_total_length'), flush=True)
    json.dump(res, open(fout, 'w'), indent=1)
    summ = {'triples': len(res), 'found': sum(r['found'] for r in res),
            'acverify_ok': sum(1 for r in res if r.get('acverify_ok'))}
    print(json.dumps(summ))


if __name__ == '__main__':
    main()
