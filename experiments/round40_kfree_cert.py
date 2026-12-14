#!/usr/bin/env python3
"""Round 40, track kfree: certify K-free separations on the real torus locus (interval Krawczyk, mpmath iv).

For a question (W; u, v) and the numerical arcs of round40_kfree_scan.py:
 1. arc pieces with tr u - tr v away from 0 are covered by boxes [th_i, th_{i+1}] x X_i with Krawczyk success
    (unique zero for every th in the interval, all Jacobians nonsingular, so the zero is continuous in th),
    Re w11 > 0, |b| != 1 and 0 not in the enclosure of tr u - tr v; consecutive boxes are glued by
    K(X_i, {th_{i+1}}) inside X_{i+1};
 2. along a certified piece, h_K(th) = K th - ph(th) is continuous; if 2 pi j lies strictly between the enclosures
    of h_K at two junctions, the IVT gives th* with e^{i ph} = e^{i K th*}, i.e. C = A^K: a representation of G_K
    with tr u != tr v;
 3. for every K >= K0(piece) = (2 pi + sup ph_end - inf ph_start) / (th_end - th_start) step 2 applies;
 4. K below K0 not covered by step 2: K-mode Krawczyk (ph = K th) at numerical solutions.
Output: one line per question: CERT <q> K>=K0 all, plus the list of K < K0 covered and those left open.
Usage: python3 experiments/round40_kfree_cert.py QUESTIONS.json SCAN.json [i,j,..|all] [--kmin 2] [--out FILE]
"""
import sys, json, time, math
import numpy as np
from mpmath import iv, mpf
sys.path.insert(0, 'experiments')
from round40_kfree_lib import newton_batch, nondeg, solutions_K, traces, resid, TWO_PI
from round40_kfree_iv import System, check_box, krawczyk, box, inside, I
from round40_kfree_affine import affine_step

PI2 = 2 * iv.pi
FACS = (4.0, 64.0, 1024.0, 16384.0, 65536.0)


def num_point(W, th, guess):
    q, conv = newton_batch(W, th, np.array([guess]), it=30)
    return q[0] if conv[0] else None


def tangent(W, th, p):
    """numerical tangent dp/dth of the real curve at (th, p)"""
    h = 1e-7
    f0, _ = resid(W, np.array([th]), p[None, :])
    J = np.zeros((3, 3))
    for j in range(3):
        q = p.copy(); q[j] += h
        fj, _ = resid(W, np.array([th]), q[None, :])
        J[:, j] = (fj[0] - f0[0]) / h
    ft, _ = resid(W, np.array([th + h]), p[None, :])
    return -np.linalg.solve(J, (ft[0] - f0[0]) / h)


def certify_piece(W, u, v, th, P, step0=0.01, maxboxes=600):
    """affine slanted-box certification along the numerical arc (th, P); returns list of boxes (stops at the
    first failure that step halving cannot fix)"""
    boxes = []
    t_a = float(th[0])
    t_end = float(th[-1])
    step = step0
    prev = None
    while t_a < t_end - 1e-9 and len(boxes) < maxboxes:
        t_b = min(t_a + step, t_end)
        t_m = (t_a + t_b) / 2
        h = (t_b - t_a) / 2
        g = np.array([np.interp(t_m, th, P[:, k]) for k in range(3)])
        m = num_point(W, t_m, g)
        ok = m is not None and np.abs(m - g).max() < 0.05
        res = None
        if ok:
            vt = tangent(W, t_m, m)
            dev = 0.0
            for t in (t_a, t_b):
                pt = num_point(W, t, m + vt * (t - t_m))
                if pt is None:
                    dev = None; break
                dev = max(dev, np.abs(pt - (m + vt * (t - t_m))).max())
            ok = dev is not None
        need = np.zeros(3)
        if ok and prev is not None:
            # glue: the enclosure of the zero at t_a from the previous box must lie in this box's slice at t_a
            pm, pv, ph_, prho = prev
            E_c = pm + pv * ph_
            S_c = m - vt * h
            need = (np.abs(E_c - S_c) * (1 + 1e-9) + prho + 1e-12) * 1.25
        if ok:
            for fac in FACS:
                rq = np.maximum(np.full(3, dev * fac + 1e-11), need)
                res = affine_step(W, u, v, t_m, h, m, vt, rq)
                if res is not None:
                    break
            ok = res is not None and res['side_ok'] and res['d_ok']
        if ok and prev is not None:
            ok = bool(np.all(np.abs(E_c - S_c) * (1 + 1e-9) + prho + 1e-12 < rq))
        if not ok:
            step /= 2
            if step < 1e-5:
                break
            continue
        rho = res['rho']
        ph0 = (m[0] - vt[0] * h - rho[0] - 1e-12, m[0] - vt[0] * h + rho[0] + 1e-12)
        ph1 = (m[0] + vt[0] * h - rho[0] - 1e-12, m[0] + vt[0] * h + rho[0] + 1e-12)
        boxes.append(dict(t0=t_a, t1=t_b, tm=t_m, m=m.tolist(), v=vt.tolist(), rq=rq.tolist(), rho=rho.tolist(),
                          ph0=ph0, ph1=ph1, d=res['d']))
        prev = (m, vt, h, rho)
        t_a = t_b
        step = min(step * 1.25, 0.05)
    return boxes


def covered_by_piece(boxes, K):
    """rigorous crossing test on a certified piece (junction enclosures)"""
    if not boxes:
        return False
    H = []
    for bx in boxes:
        H.append(K * iv.mpf(mpf(bx['t0'])) - iv.mpf([mpf(bx['ph0'][0]), mpf(bx['ph0'][1])]))
    H.append(K * iv.mpf(mpf(boxes[-1]['t1'])) - iv.mpf([mpf(boxes[-1]['ph1'][0]), mpf(boxes[-1]['ph1'][1])]))
    lo = min(h.b for h in H)  # some junction has h <= lo
    hi = max(h.a for h in H)  # some junction has h >= hi
    if hi <= lo:
        return False
    # integer j with lo < 2 pi j < hi (rigorous: compare with interval 2 pi j)
    j0 = math.floor(float(lo) / (2 * math.pi)) - 1
    for j in range(j0, j0 + int(float(hi - lo) / (2 * math.pi)) + 4):
        L = j * PI2
        if L.a > lo and L.b < hi:
            return True
    return False


def K0_of_piece(boxes):
    if not boxes:
        return None
    dth = mpf(boxes[-1]['t1']) - mpf(boxes[0]['t0'])
    if dth <= 0:
        return None
    num = PI2 + iv.mpf(mpf(boxes[-1]['ph1'][1])) - iv.mpf(mpf(boxes[0]['ph0'][0]))
    dthi = iv.mpf(mpf(boxes[-1]['t1'])) - iv.mpf(mpf(boxes[0]['t0']))
    K0 = max(2, int(math.ceil(float((num / dthi).b) + 1e-9)))
    # rigorous check: K0 * dth >= 2 pi + sup ph_end - inf ph_start (then also for every K >= K0)
    while not (K0 * dthi).a >= num.b:
        K0 += 1
    return K0


def pieces_of_arc(th, P, d, dmin=0.05):
    good = np.abs(d) > dmin
    out, start = [], None
    for i in range(len(th)):
        ok = good[i] and (start is None or np.sign(d[i]) == np.sign(d[start]))
        if ok and start is None:
            start = i
        elif not ok and start is not None:
            out.append((start, i - 1)); start = i if good[i] else None
    if start is not None:
        out.append((start, len(th) - 1))
    return [(a, b) for a, b in out if b > a + 2]


def certify_K(W, u, v, K, log):
    sysm = System(W, 'K', K)
    for s in solutions_K(W, K):
        tu, tv = traces([u, v], s[0], K * s[0], s[1] + 1j * s[2])
        if abs(tu[0] - tv[0]) < 1e-3:
            continue
        for r in (1e-9, 1e-7, 1e-5):
            X = box(s, [r * max(1, abs(c)) for c in s])
            res = check_box(sysm, X, u, v)
            if res and res['side_ok'] and res['d_ok']:
                return dict(K=K, th=float(s[0]), b=complex(s[1], s[2]), d=res['d'])
    return None


def main():
    qs = json.load(open(sys.argv[1]))
    scan = json.load(open(sys.argv[2]))
    sel = sys.argv[3] if len(sys.argv) > 3 else 'all'
    idx = sorted(int(k) for k in scan) if sel == 'all' else [int(t) for t in sel.split(',')]
    kmin = int(sys.argv[sys.argv.index('--kmin') + 1]) if '--kmin' in sys.argv else 2
    results = {}
    for qi in idx:
        q = qs[qi]
        W, u, v = q['W'], q['u'], q['v']
        t0 = time.time()
        arcs = scan[str(qi)]['arcs']
        # candidate pieces, longest th-extent first
        cand = []
        for a in arcs:
            th = np.array(a['th']); P = np.array(a['p']); d = np.array(a['d'])
            for (i0, i1) in pieces_of_arc(th, P, d):
                cand.append((th[i1] - th[i0], th[i0:i1 + 1], P[i0:i1 + 1]))
        cand.sort(key=lambda c: -c[0])
        best = None
        cert_pieces = []
        for ext, th, P in cand[:4]:
            boxes = certify_piece(W, u, v, th, P)
            if boxes:
                K0 = K0_of_piece(boxes)
                cert_pieces.append(dict(boxes=boxes, K0=K0))
                if best is None or (K0 is not None and K0 < best):
                    best = K0
            if best is not None and best <= 12:
                break
        if best is None:
            print(f'Q{qi} shape {q["shape"]} {q["a"]}/{q["b"]}: NO certified piece ({time.time() - t0:.0f}s)')
            sys.stdout.flush()
            results[qi] = dict(K0=None)
            continue
        covered, viaK, opn = [], [], []
        for K in range(kmin, best):
            if any(covered_by_piece(cp['boxes'], K) for cp in cert_pieces):
                covered.append(K)
                continue
            r = certify_K(W, u, v, K, None)
            if r:
                viaK.append(K)
            else:
                opn.append(K)
        nb = sum(len(cp['boxes']) for cp in cert_pieces)
        print(f'Q{qi} shape {q["shape"]} {q["kind"]} {q["a"]}/{q["b"]} cases {q["cases"]} Ks {q["Ks"]}: '
              f'all K >= {best} (arc, {nb} boxes); K<{best} by arc crossing {covered}; by K-mode {viaK}; OPEN {opn} '
              f'({time.time() - t0:.0f}s)')
        sys.stdout.flush()
        results[qi] = dict(K0=best, arc=covered, kmode=viaK, open=opn,
                           pieces=[dict(K0=cp['K0'], boxes=cp['boxes']) for cp in cert_pieces])
    if '--out' in sys.argv:
        json.dump(results, open(sys.argv[sys.argv.index('--out') + 1], 'w'))


if __name__ == '__main__':
    main()
