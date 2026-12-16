"""Round 52 twfam: explicit elements for the triple construction (t2 = XYYYYXyyy, psi2 = (x->yxxx, y->x)).
n1 = t2 (x^3 y)^-1 in N_T;  n_x = x^-2 n1^-1 T^-1 x^2 n1^-1 in N_T with n_x = x mod N_t2;  n_y = n_x^-3 n1^-1 = y mod N_t2.
n_mu = (y^2 t^-1 y^-2)(y t^-1 y^-1) t^-1 in N_t with sigma(n_mu) = b a^-3 b a^3;  atom A = [n_x, n_mu] in [N_T, N_t]."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv
P7 = 7
def sig_stack(w, P=7, imgs=None):
    """sigma(w) in Z/P*Z/2 as list [k0, k1, ..., kn] (a^k0 b a^k1 ... b a^kn), stack-based"""
    if imgs is None: imgs = {'x': (0, 3), 'X': (4, 0), 'y': (1,), 'Y': (6,)}
    st = [0]
    for c in w:
        g = imgs[c]
        for i, k in enumerate(g):
            if i == 0:
                st[-1] = (st[-1] + k) % P
            else:
                # append b then a^k: if top exponent is 0 and there is a previous b, b b cancels
                if st[-1] == 0 and len(st) >= 2:
                    st.pop(); st[-1] = (st[-1] + k) % P
                else:
                    st.append(k % P)
    return st
def rho_stack(w, P):
    return sig_stack(w, P, {'x': (1,), 'X': (P - 1,), 'y': (0, 0), 'Y': (0, 0)})
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def in_normal(u, P):
    """u in <<x^P y^2>> (torus knot group word problem: trivial image in Z/P*Z/2 and ab(u) in Z(P,2))"""
    a = ab(u)
    return a[0] * 2 - a[1] * P == 0 and rho_stack(u, P) == [0]
T = 'xxxxxyy'; t = 'XYYYXyy'; t2 = 'XYYYYXyyy'
psi2 = ('yxxx', 'x')
def apply(phi, w):
    m = {'x': phi[0], 'X': inv(phi[0]), 'y': phi[1], 'Y': inv(phi[1])}
    return red(''.join(m[c] for c in w))
def in_Nt(u): return in_normal(apply(('yxx', 'x'), u), 5)       # phi(t) ~ T^-1, so u in N_t iff phi(u) in N_T
def in_Nt2(u): return in_normal(apply(psi2, u), 7)             # psi2(t2) ~ T7^-1
def in_NT(u): return in_normal(u, 5)
n1 = red(t2 + inv('xxxy'))
n_x = red('XX' + inv(n1) + inv(T) + 'xx' + inv(n1))
n_y = red(inv(n_x) * 3 + inv(n1))
Ti = inv(t)
n_mu = red('yy' + Ti + 'YY' + 'y' + Ti + 'Y' + Ti)
def comm(a, b): return red(a + b + inv(a) + inv(b))
A = comm(n_x, n_mu)
if __name__ == '__main__':
    print('n1', n1, len(n1), 'in N_T', in_NT(n1))
    print('n_x', len(n_x), 'in N_T', in_NT(n_x), ' n_x x^-1 in N_t2', in_Nt2(red(n_x + 'X')))
    print('n_y', len(n_y), 'in N_T', in_NT(n_y), ' n_y y^-1 in N_t2', in_Nt2(red(n_y + 'Y')))
    print('n_mu', len(n_mu), 'in N_t', in_Nt(n_mu), 'sigma(n_mu)', sig_stack(n_mu))
    print('atom A', len(A), 'in N_T', in_NT(A), 'in N_t', in_Nt(A), 'sigma(A)', sig_stack(A))
    # controls
    print('controls: t in N_t', in_Nt(t), 'T in N_t', in_Nt(T), 't2 in N_t2', in_Nt2(t2), 'x in N_t2', in_Nt2('x'))
