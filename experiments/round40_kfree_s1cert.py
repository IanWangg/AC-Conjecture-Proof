import sympy as sp, subprocess, json
n, m, b1, b4 = sp.symbols('n m b1 b4')
C = sp.Matrix([[n,0],[0,m]]); Ci = sp.Matrix([[m,0],[0,n]])
A = sp.Matrix([[-n**2,0],[0,-m**2]]); Ai = sp.Matrix([[-m**2,0],[0,-n**2]])
B = sp.Matrix([[b1,1],[b1*b4-1,b4]]); Bi = sp.Matrix([[b4,-1],[-(b1*b4-1),b1]])
lc = (n**2-1)**2*(n**2+1); c1 = n**10-2*n**6+1; c0 = n**4
G2 = sp.expand(lc*b4**2 + c1*b4 + c0)
b1s = -1-m**2-m**4-b4*m**4
L4 = b1 - b1s     # hL4 : b1 = b1s
HM = n*m - 1      # hm : n*m = 1
def lift(target):
    """find alpha, beta, gamma with target = alpha*G2 + beta*L4 + gamma*HM, via Singular lift"""
    s = f'''ring r = 0, (b1,b4,n,m), dp;
poly G2 = {G2}; poly L4 = {sp.expand(L4)}; poly HM = {HM};
poly t = {sp.expand(target)};
ideal I = G2, L4, HM;
matrix T = lift(I, t);
print(T[1,1]); print("@@"); print(T[2,1]); print("@@"); print(T[3,1]);
quit;'''
    out = subprocess.run(['Singular','-q'], input=s, capture_output=True, text=True).stdout
    parts = [p.strip() for p in out.split('@@')]
    al, be, ga = [sp.sympify(p.replace('^','**')) for p in parts]
    chk = sp.expand(al*G2 + be*L4 + ga*HM - target)
    assert chk == 0, 'lift check failed'
    return al, be, ga
res = {}
# 1. relator half identity: C Bi Ai B Ai = Bi Bi Ai C B
Lh = C*Bi*Ai*B*Ai; Rh = Bi*Bi*Ai*C*B
rel = []
for i in range(2):
    for j in range(2):
        t = sp.expand(Lh[i,j] - Rh[i,j])
        al, be, ga = lift(t)
        rel.append((i, j, str(al), str(be), str(ga)))
        print('rel', i, j, len(str(al)), len(str(be)), len(str(ga)))
res['rel'] = rel
# 2. trace step
T0 = (Bi*Ci*A*Bi*C).trace(); T1 = (Bi*A*Bi*A*Bi*A*Bi*Ci*A*B*C).trace()
d01 = sp.expand(T0 - T1)
num = sp.expand(sp.expand(d01.subs(b1, b1s)).subs(m, 1/n) * n**24)
num = sp.expand(num)
P = sp.Poly(num, b4); G = sp.Poly(G2, b4)
k = P.degree() - 1
q, r = sp.div(sp.Poly(sp.expand(num*lc**k), b4), G)
r1 = sp.expand(r.as_expr().coeff(b4, 1)); r0 = sp.expand(r.as_expr().coeff(b4, 0))
assert sp.expand(r.as_expr() - r1*b4 - r0) == 0
cfac = sp.expand(lc**k * n**24)
target = sp.expand(r1*b4 + r0 - cfac*d01 + q.as_expr()*G2)   # must lie in <L4, HM>
al, be, ga = lift(target)
print('trace step: k', k, 'alpha(G2) len', len(str(al)), 'beta', len(str(be)), 'gamma', len(str(ga)))
res['trace'] = dict(cfac=str(cfac), q=str(sp.expand(q.as_expr())), r1=str(r1), r0=str(r0), al=str(al), be=str(be), ga=str(ga))
s = r0 + r1*b4
Pt = sp.expand(lc*r0**2 - c1*r0*r1 + c0*r1**2)
fac = sp.factor_list(Pt)
print(fac[0], [(str(f), e) for f, e in fac[1]])
res["Pt_factors"] = [(str(f), int(e)) for f, e in fac[1]]
res['Pt_const'] = str(fac[0])
# 3. f24 in terms of c1 = w + 1/w (w = n^2)
w, cc = sp.symbols('w cc')
f24 = [f for f, e in fac[1] if sp.degree(f, n) == 24][0]
fw = sp.expand(f24.subs(n**2, w)) if False else sp.Poly(f24, n)
# palindromic in w: f24(n) = g(w), w^-6 g(w) = Q(w + 1/w)
gw = sp.expand(sum(cf * w**(e[0]//2) for e, cf in zip(fw.monoms(), fw.coeffs())))
Q = sp.symbols('Q')
# solve for Q polynomial: expand w^-6 g(w) in powers of (w+1/w)
coeffs = sp.Poly(gw, w).all_coeffs()[::-1]  # coeff of w^0..w^12
assert all(coeffs[i] == coeffs[12-i] for i in range(13))
# Chebyshev-like: w^k + w^-k = T_k(cc) with T_0 = 2 (but central term single), T_1 = cc, T_{k+1} = cc T_k - T_{k-1}
Tk = [sp.Integer(2), cc]
for kk in range(2, 7):
    Tk.append(sp.expand(cc*Tk[-1] - Tk[-2]))
Qpoly = sp.expand(coeffs[6] + sum(coeffs[6+kk]*Tk[kk] for kk in range(1, 7)))
chk = sp.expand(Qpoly.subs(cc, w + 1/w)*w**6 - gw)
assert sp.simplify(chk) == 0
print('Q(cc) for f24:', Qpoly)
res['f24_Q'] = str(Qpoly)
json.dump(res, open('/home/user/ac-conjecture-proof/results/round40_kfree_s1cert.json', 'w'))
