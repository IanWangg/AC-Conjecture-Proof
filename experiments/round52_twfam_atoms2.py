"""Round 52 twfam: unit-transfer atom for the T(2,7)-partner t2' = XXYXXYXXYXXYXXYXyXY (frame alpha = (x -> xy, y -> YYX),
alpha(t2') ~ T7^{+-1}; Farey edge {1/2, 1}, Gamma_7-equivalent to the P = 7 core ordering (xy, X) on {oo, 1}).  sigma = rho7 o alpha: sigma(x) = c = ab, sigma(y) = a^-1.
Lifts: a <- Y, c <- x, b = c^-1 a <- XY.
 * T-side: tau = sigma(T) = c^5 a^-2.  In Gbar_7: rho1 = c^-1 tau^-1 c;  Q = (b rho1 b) rho1 (c^4 rho1 c^-4)(c^8 rho1 c^-8)(c^12 rho1 c^-12)
   equals c^-15, Q2 = tau^-1 (c^5 tau^-1 c^-5)(c^10 tau^-1 c^-10) equals a^6 c^-15, so n_a = lift(Q Q2^-1) in N_T has sigma(n_a) = a.
   n_1b = x n_a^-1 xx n_a^-1 xxyy (T with two inserted copies of n_a^-1) in N_T has sigma(n_1b) = a^3 b a^-2 (one b).
 * t-side: ups = sigma(t) = b a^2 b a^-3 = beta^2 alpha^-3 (alpha = a, beta = bab);  V = ups (a^3 ups a^-3)(a^6 ups a^-6)(a^9 ups a^-9)
   = beta a^-5;  U = (b ups b) V (a^5 V a^-5)(a^10 V a^-10) = a.  n'_a = lift(U) in N_t, sigma(n'_a) = a.
 * atom A = [n_1b, n'_a] in [N_T, N_t], sigma(A) = a^3 b a b a^-4 = [3, 1, 3]: a unit transfer."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, inv
from round52_twfam_atoms import sig_stack, in_NT, in_Nt, apply
P = 7
ALPHA = ('xy', 'YYX')
IM = {'x': (1, 0), 'X': (0, 6), 'y': (6,), 'Y': (1,)}
T = 'xxxxxyy'; t = 'XYYYXyy'; t2p = 'XXYXXYXXYXXYXXYXyXY'
def sg(w): return sig_stack(w, P, IM)
def cpow(k): return 'x' * k if k >= 0 else 'X' * (-k)
def apow(k):
    k %= 7
    return 'Y' * k if k <= 3 else 'y' * (7 - k)
def conj(h, u): return red(h + u + inv(h))
B = 'XY'
rho1 = conj('X', inv(T))
Q = red(conj(B, rho1) + rho1 + conj(cpow(4), rho1) + conj(cpow(8), rho1) + conj(cpow(12), rho1))
Q2 = red(inv(T) + conj(cpow(5), inv(T)) + conj(cpow(10), inv(T)))
n_a = red(Q + inv(Q2))
n_1b = red('x' + inv(n_a) + 'xx' + inv(n_a) + 'xxyy')
V = red(t + conj(apow(3), t) + conj(apow(6), t) + conj(apow(9), t))
U = red(conj(B, t) + V + conj(apow(5), V) + conj(apow(10), V))
n2_a = U
A = red(n_1b + n2_a + inv(n_1b) + inv(n2_a))
if __name__ == '__main__':
    print('sigma(T)', sg(T), 'sigma(t)', sg(t), 'sigma(t2p)', sg(t2p), '(t2p must map to a central-free trivial element: [0])')
    print('Q', len(Q), sg(Q), '| Q2', len(Q2), sg(Q2))
    print('n_a', len(n_a), 'sigma', sg(n_a), 'in N_T', in_NT(n_a))
    print('n_1b', len(n_1b), 'sigma', sg(n_1b), 'in N_T', in_NT(n_1b))
    print('V', len(V), sg(V), '| U = n2_a', len(U), 'sigma', sg(U), 'in N_t', in_Nt(U))
    print('atom', len(A), 'sigma', sg(A), 'in N_T', in_NT(A), 'in N_t', in_Nt(A))
