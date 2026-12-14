#!/usr/bin/env python3
"""Round 40, track kfree: per-question certification driver (all K >= 2 where it succeeds).

For each question (W; u, v), largest case count first:
 1. pick sub-arcs (length <= --plen) of the numerical real-locus arcs of round40_kfree_scan.py on which
    |tr u - tr v| > --dmin (0.05), ranked by a conditioning score (small |b|, low slope, |d| bounded below);
    the first --ncand (6) candidates are tried, a piece counts if it has >= --minbox (20) boxes;
 2. certify a sub-arc with round40_kfree_cert.certify_piece (affine slanted-box Krawczyk, small steps):
    a continuous branch of zeros of (Re w12, Im w12, Im w11) with Re w11 > 0, |b| != 1, tr u - tr v != 0;
 3. K0 = K0_of_piece: for every K >= K0 the IVT on h_K = K th - ph gives a representation of G_K into SL(2,C)
    with tr u != tr v (hence u not conjugate to v^{+-1});
 4. every 2 <= K < K0: arc crossing on the piece (covered_by_piece), else K-mode interval Krawczyk (certify_K);
 5. second check (independent code path, mpmath iv K-mode Krawczyk) at K0 .. K0 + --check - 1.
Writes one JSON line per question to --out and a text line to stdout.
Usage: python3 experiments/round40_kfree_certrun.py QUESTIONS.json SCAN.json [--qs i,j,..] [--maxboxes 500]
       [--plen 0.12] [--budget 240] [--check 5] [--ncand 6] [--minbox 20] [--step0 1.2e-4] [--dmin 0.05] --out FILE.jsonl
"""
import sys, json, time
import numpy as np
sys.path.insert(0, 'experiments')
from round40_kfree_cert import certify_piece, K0_of_piece, covered_by_piece, certify_K


def arg(name, default, typ=float):
    return typ(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def candidates(arcs, plen, dmin=0.05):
    out = []
    for a in arcs:
        th = np.array(a['th']); P = np.array(a['p']); d = np.array(a['d'])
        good = np.abs(d) > dmin
        i = 0
        while i < len(th):
            if not good[i]:
                i += 1; continue
            j = i
            while j + 1 < len(th) and good[j + 1] and np.sign(d[j + 1]) == np.sign(d[i]):
                j += 1
            if j > i + 2:
                # split the run into sub-arcs of length <= plen, scored by min |d| and distance from th = 0, pi
                k = i
                while k < j:
                    l = k
                    while l < j and th[l + 1] - th[k] <= plen:
                        l += 1
                    if l > k + 1:
                        # prefer well-conditioned pieces: small |b|, slowly varying p, |d| bounded away from 0,
                        # full length, away from th = 0, pi
                        slope = np.abs(np.diff(P[k:l + 1], axis=0)).max() / max(np.diff(th[k:l + 1]).min(), 1e-12)
                        sc = min(np.abs(d[k:l + 1]).min(), 0.5) * min(1.0, th[k] / 0.3) * min(1.0, (np.pi - th[l]) / 0.3) \
                            * (th[l] - th[k]) / (1 + np.abs(P[k:l + 1, 1:]).max()) ** 2 / (1 + slope)
                        out.append((sc, th[k:l + 1], P[k:l + 1]))
                    k = max(l, k + 1)
            i = j + 1
    out.sort(key=lambda c: -c[0])
    return out


def main():
    qs = json.load(open(sys.argv[1]))
    scan = json.load(open(sys.argv[2]))
    sel = arg('--qs', None, str)
    idx = [int(t) for t in sel.split(',')] if sel else sorted((int(k) for k in scan), key=lambda i: -qs[i]['cases'])
    maxboxes = arg('--maxboxes', 500, int)
    plen = arg('--plen', 0.12)
    budget = arg('--budget', 240.0)
    nchk = arg('--check', 5, int)
    ncand = arg('--ncand', 6, int)
    minbox = arg('--minbox', 20, int)
    step0 = arg('--step0', 1.2e-4)
    dmin = arg('--dmin', 0.05)
    out = open(arg('--out', None, str), 'a')
    for qi in idx:
        q = qs[qi]
        W, u, v = q['W'], q['u'], q['v']
        t0 = time.time()
        if str(qi) not in scan:
            continue
        cand = candidates(scan[str(qi)]['arcs'], plen, dmin)
        best = None
        for sc, th, P in cand[:ncand]:
            boxes = certify_piece(W, u, v, th, P, step0=step0, maxboxes=maxboxes)
            if len(boxes) >= minbox:
                K0 = K0_of_piece(boxes)
                if best is None or K0 < best[0]:
                    best = (K0, boxes)
            if (best is not None and best[0] <= 200) or time.time() - t0 > budget / 2:
                break
        rec = dict(q=qi, shape=q['shape'], kind=q['kind'], a=q['a'], b=q['b'], cases=q['cases'], Ks=q['Ks'])
        if best is None:
            rec.update(status='NOPIECE', t=round(time.time() - t0, 1))
            print(f"Q{qi} shape {q['shape']} {q['kind']} {q['a']}/{q['b']} cases {q['cases']}: no certified piece "
                  f"({len(cand)} candidates, {time.time() - t0:.0f}s)")
            sys.stdout.flush(); out.write(json.dumps(rec) + '\n'); out.flush()
            continue
        K0, boxes = best
        arcK, kmode, opn = [], [], []
        for K in range(2, K0):
            if covered_by_piece(boxes, K):
                arcK.append(K)
            elif time.time() - t0 < budget and certify_K(W, u, v, K, None):
                kmode.append(K)
            else:
                opn.append(K)
        chk = [K for K in range(K0, K0 + nchk) if certify_K(W, u, v, K, None)] if nchk else []
        rec.update(status='ALLK' if not opn else 'PARTIAL', K0=K0, th0=boxes[0]['t0'], th1=boxes[-1]['t1'],
                   nbox=len(boxes), dmin=min(min(abs(b['d'][0]), abs(b['d'][1])) for b in boxes),
                   arcK=arcK, kmode=kmode, open=opn, check=chk, t=round(time.time() - t0, 1),
                   boxes=[[b['t0'], b['t1'], b['m'], b['v'], b['rq'], b['rho']] for b in boxes])
        print(f"Q{qi} shape {q['shape']} {q['kind']} {q['a']}/{q['b']} cases {q['cases']} Ks {q['Ks']}: "
              f"{rec['status']} arc th [{boxes[0]['t0']:.5f},{boxes[-1]['t1']:.5f}] {len(boxes)} boxes -> all K >= {K0}; "
              f"K<{K0}: {len(arcK)} by arc crossing, {len(kmode)} by K-mode, open {opn}; check K0..: {chk} "
              f"({time.time() - t0:.0f}s)")
        sys.stdout.flush(); out.write(json.dumps(rec) + '\n'); out.flush()


if __name__ == '__main__':
    main()
