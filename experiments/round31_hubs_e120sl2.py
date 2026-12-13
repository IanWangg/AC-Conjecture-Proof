#!/usr/bin/env python3
"""Round 31 (hubs): the 4 open E120 family-length-1 candidates (research/round-30-bridgelemma.md §4.4).
Search homomorphisms rho: G_w -> SL2(F_p) (w -> I) or PSL2(F_p) (w -> -I) with rho(x) = companion matrix
[[0,-1],[1,a]] (every non-scalar element of SL2(F_p) is conjugate to one) and rho(y) arbitrary in SL2(F_p).
If tr rho(r) != tr rho(t) (resp. tr^2 for PSL2), then t is not conjugate to r^{+-1} in G_w
(conjugate elements have equal traces; tr g^-1 = tr g in SL2).  Each separating rho is re-checked
independently with plain integer arithmetic.
"""
import numpy as np, sys, json

CANDS = [  # (name, w, r, t) as strings
    ('XXXXyyyxxxYYYY', 'XXXXyyyxxxYYYY', 'XXXXYxxxY', 'XYYYYXyyy'),
    ('XXXXYYYxxxyyyy', 'XXXXYYYxxxyyyy', 'XXXXyxxxy', 'XYYYXyyyy'),
    ('XXXXyyyyxxxYYY', 'XXXXyyyyxxxYYY', 'XXXXyxxxy', 'XYYYXyyyy'),
    ('XXXXYYYYxxxyyy', 'XXXXYYYYxxxyyy', 'XXXXYxxxY', 'XYYYYXyyy'),
]

def sl2_all(p):
    a, b, c, d = np.meshgrid(np.arange(p), np.arange(p), np.arange(p), np.arange(p), indexing='ij')
    m = ((a * d - b * c) % p == 1)
    return np.stack([a[m], b[m], c[m], d[m]], axis=1).reshape(-1, 2, 2).astype(np.int64)

def word_eval(word, X, Xi, Y, Yi, p):
    N = Y.shape[0]
    R = np.broadcast_to(np.eye(2, dtype=np.int64), (N, 2, 2)).copy()
    for ch in word:
        M = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}[ch]
        R = np.einsum('nij,njk->nik', R, M if M.ndim == 3 else np.broadcast_to(M, (N, 2, 2))) % p
    return R

def mat_word_int(word, Xm, Ym, p):
    def mul(A, B):
        return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % p, (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % p],
                [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % p, (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % p]]
    def invm(A):
        return [[A[1][1] % p, (-A[0][1]) % p], [(-A[1][0]) % p, A[0][0] % p]]
    mats = {'x': Xm, 'X': invm(Xm), 'y': Ym, 'Y': invm(Ym)}
    R = [[1, 0], [0, 1]]
    for ch in word:
        R = mul(R, mats[ch])
    return R

def main(PMAX=43):
    primes = [q for q in range(3, PMAX + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]
    results = {}
    for (name, w, r, t) in CANDS:
        results[name] = None
        for p in primes:
            Y = sl2_all(p)
            Yi = np.stack([Y[:, 1, 1], (-Y[:, 0, 1]) % p, (-Y[:, 1, 0]) % p, Y[:, 0, 0]], axis=1).reshape(-1, 2, 2)
            found = None
            for a in range(p):
                X = np.array([[0, p - 1], [1, a]], dtype=np.int64)
                Xi = np.array([[a, 1], [p - 1, 0]], dtype=np.int64)
                Wm = word_eval(w, X, Xi, Y, Yi, p)
                isI = (Wm[:, 0, 0] == 1) & (Wm[:, 1, 1] == 1) & (Wm[:, 0, 1] == 0) & (Wm[:, 1, 0] == 0)
                ism = (Wm[:, 0, 0] == p - 1) & (Wm[:, 1, 1] == p - 1) & (Wm[:, 0, 1] == 0) & (Wm[:, 1, 0] == 0)
                for sel, proj in ((isI, False), (ism, True)):
                    idx = np.nonzero(sel)[0]
                    if len(idx) == 0: continue
                    Rm = word_eval(r, X, Xi, Y[idx], Yi[idx], p); Tm = word_eval(t, X, Xi, Y[idx], Yi[idx], p)
                    trR = (Rm[:, 0, 0] + Rm[:, 1, 1]) % p; trT = (Tm[:, 0, 0] + Tm[:, 1, 1]) % p
                    diff = (trR * trR - trT * trT) % p != 0 if proj else trR != trT
                    dd = np.nonzero(diff)[0]
                    if len(dd):
                        i = idx[dd[0]]
                        Xm = X.tolist(); Ym = Y[i].tolist()
                        # independent re-check with integer arithmetic
                        Wc = mat_word_int(w, Xm, Ym, p); Rc = mat_word_int(r, Xm, Ym, p); Tc = mat_word_int(t, Xm, Ym, p)
                        s = 1 if Wc == [[1, 0], [0, 1]] else (-1 if Wc == [[p - 1, 0], [0, p - 1]] else 0)
                        tr_r, tr_t = (Rc[0][0] + Rc[1][1]) % p, (Tc[0][0] + Tc[1][1]) % p
                        ok = s != 0 and ((tr_r != tr_t) if s == 1 else ((tr_r * tr_r - tr_t * tr_t) % p != 0))
                        assert ok
                        found = {'p': p, 'x': Xm, 'y': Ym, 'w->': 'I' if s == 1 else '-I (PSL2)', 'tr r': tr_r, 'tr t': tr_t}
                        break
                if found: break
            print('%s p=%d: %s' % (name, p, found if found else 'no separating rho'), flush=True)
            if found:
                results[name] = found; break
    print(json.dumps(results))

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 43)
