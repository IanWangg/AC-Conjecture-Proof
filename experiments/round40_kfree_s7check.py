#!/usr/bin/env python3
"""Round 40, track kfree: independent numerical second check of round40_kfree_s7.py (floating point, heuristic).

For each shape-7 question and K = 2..KMAX: for the roots nu of nu^(2K-1) = (-1)^K and random b4, solve
tr(C B^-2 C^-2 B^2) = 0 for b1 (cubic; coefficients by interpolation in b1), then evaluate the K-EXPANDED words
(z -> x^K, Z -> X^K) at x -> A = -C^2 (power computed by repeated multiplication, not replaced by C), y -> B.
Reports, per K, whether some point has |W - I| < 1e-8 and |tr u - tr v| > 1e-3.
Usage: python3 experiments/round40_kfree_s7check.py QUESTIONS.json [i,j,...] [--kmax 40]
"""
import sys, json
import numpy as np


def ev(word, A, B):
    Ai = np.linalg.inv(A); Bi = np.linalg.inv(B)
    M = {'x': A, 'X': Ai, 't': B, 'T': Bi}
    R = np.eye(2, dtype=complex)
    for ch in word:
        R = R @ M[ch]
    return R


def expand(w, K):
    return w.replace('z', 'x' * K).replace('Z', 'X' * K)


def Bmat(b1, b4):
    return np.array([[b1, 1], [b1 * b4 - 1, b4]], dtype=complex)


def main():
    qs = json.load(open(sys.argv[1]))
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 40
    sel = [int(t) for t in args[0].split(',')] if args and args[0] != str(kmax) else [i for i in range(len(qs)) if qs[i]['shape'] == 7]
    rng = np.random.default_rng(7)
    for qi in sel:
        q = qs[qi]
        fails, worst = [], np.inf
        for K in range(2, kmax + 1):
            u, v, W = expand(q['u'], K), expand(q['v'], K), expand(q['W'], K)
            best = 0.0
            for j in range(2 * K - 1):
                nu = np.exp(1j * np.pi * (K + 2 * j) / (2 * K - 1))
                C = np.diag([nu, 1 / nu]); Ci = np.diag([1 / nu, nu]); A = -C @ C
                for trial in range(3):
                    b4 = complex(rng.normal(), rng.normal())
                    xs = np.array([0, 1, -1, 2], dtype=complex)
                    ys = [np.trace(C @ np.linalg.matrix_power(np.linalg.inv(Bmat(x, b4)), 2) @ Ci @ Ci
                                   @ np.linalg.matrix_power(Bmat(x, b4), 2)) for x in xs]
                    coef = np.polyfit(xs, ys, 3)
                    for b1 in np.roots(coef):
                        B = Bmat(b1, b4)
                        if np.abs(ev(W, A, B) - np.eye(2)).max() > 1e-8:
                            continue
                        best = max(best, abs(np.trace(ev(u, A, B)) - np.trace(ev(v, A, B))))
                if best > 1e-3:
                    break
            worst = min(worst, best)
            if best <= 1e-3:
                fails.append(K)
        print(f'Q{qi} {q["a"]}/{q["b"]}: K = 2..{kmax}: numerically separated except K {fails}; min over K of best |tr u - tr v| = {worst:.3g}')
        sys.stdout.flush()


if __name__ == '__main__':
    main()
