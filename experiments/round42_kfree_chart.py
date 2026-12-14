#!/usr/bin/env python3
"""Chart for the SU(3) K-free system: rigorous enclosure of Y0 = exp(S0) (norm-ball arithmetic).
Chart: Y = exp(S0) exp(S(s)), S(s) = sum_k s_k G_k (G_k exact su(3) basis), unknowns xi = (ph1, ph2, s0..s7),
equations F = (8 su(3)-coordinates of (W - W^*)/2 traceless part, 2 linear gauge equations t . s)."""
import numpy as np, json, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round42_kfree_nball import NB, expi_diag, nb_expm, EPS, GROW, TINY, fro
import round42_kfree_s3num as S

GB = S.G  # exact entries 0, +-1, +-i

def ball_S(sm, sr, n, first_idx):
    """S = sum_k s_k G_k as jet ball; partial of s_k at jet index first_idx + k (if n > 0)"""
    m = np.zeros((n + 1, 3, 3), complex); r = np.zeros(n + 1)
    for k in range(8):
        m[0] += sm[k] * GB[k]
        if n > 0:
            m[first_idx + k] = GB[k]
    r[0] = float(np.sum(sr)) + EPS * fro(m[0]) + TINY   # ||G_k||_2 = 1; rounding of the diagonal sums
    return NB(m, r * GROW)

class Chart:
    def __init__(self, s0, t):
        self.s0 = np.array(s0, float); self.t = np.array(t, float)
        Sb = ball_S(self.s0, np.zeros(8), 0, 1)
        E = nb_expm(Sb, N=40)
        self.Y0m = E.m[0]; self.Y0r = E.r[0]
    def Y0jb(self, n):
        return NB.const(self.Y0m, n, self.Y0r)
