import sympy as sp, subprocess, json
c, s, i, t = sp.symbols('c s i t')
w = -(c + s*i)
cc = -2*c
f8 = w**4 - w**3 - w**2 - w + 1
g8 = 3*w**4 + 8*w**3 + 7*w**2 + 8*w + 3
f24 = sum(cf*w**k for k, cf in enumerate([1,1,-4,-11,-23,-35,-37,-35,-23,-11,-4,1,1]))
Q = cc**6 + cc**5 - 10*cc**4 - 16*cc**3 + 2*cc**2 + 3*cc - 1
out = {}
for name, f, rhs in [('f8', f8, w**2*(4*c**2+2*c-3)), ('g8', g8, w**2*(12*c**2-16*c+1)), ('f24', f24, w**6*Q)]:
    tgt = sp.expand(f - rhs)
    S = f'''ring r = 0, (c,s,i), dp; short = 0; poly t = {tgt}; ideal I = c^2+s^2-1, i^2+1; matrix T = lift(I, t);
print(T[1,1]); print("@@"); print(T[2,1]); quit;'''
    o = subprocess.run(['Singular','-q'], input=S, capture_output=True, text=True).stdout
    a, b = [sp.sympify(p.strip().replace('^','**')) for p in o.split('@@')]
    assert sp.expand(a*(c**2+s**2-1) + b*(i**2+1) - tgt) == 0
    out[name] = (str(a), str(b))
    print(name, len(str(a)), len(str(b)))
print('Q(-2+t) =', sp.expand(Q.subs(c, (2-t)/2)))
print('check Q at c=1/2:', Q.subs(c, sp.Rational(1,2)))
json.dump(out, open('/home/user/ac-conjecture-proof/results/round40_kfree_s1cert2.json','w'))
