# Round 37, track bridge.  W2 trace test: list all a, b in SL(2,p) (a up to conjugacy) with W(a,b) = I and test whether their
# character (X, Y, Z) = (tr a, tr b, tr ab) lies on the fixed surface X = (Y-1)Z of tau* (tau = (x -> XYYY, y -> y)).
# Usage: python3 experiments/round37_bridge_charfix.py W p1,p2,...   (W2 = xxxxyXXXYYYXYYYXYxyyyxyyyxyyy, primes 5,7,11,13)
# Do all SL(2,p) solutions of W(A,B) = I lie in the fixed surface of tau* : X = (Y-1) Z  (X=trA, Y=trB, Z=trAB)?
import sys, itertools
W = sys.argv[1]; ps = [int(t) for t in sys.argv[2].split(',')]
def mul(x, y, p): return ((x[0]*y[0]+x[1]*y[2])%p, (x[0]*y[1]+x[1]*y[3])%p, (x[2]*y[0]+x[3]*y[2])%p, (x[2]*y[1]+x[3]*y[3])%p)
def inv(x, p): return (x[3]%p, (-x[1])%p, (-x[2])%p, x[0]%p)
def ev(w, A, B, p):
    Ai, Bi = inv(A, p), inv(B, p); r = (1,0,0,1)
    for ch in w: r = mul(r, {'x':A,'X':Ai,'y':B,'Y':Bi}[ch], p)
    return r
for p in ps:
    G = [m for m in itertools.product(range(p), repeat=4) if (m[0]*m[3]-m[1]*m[2]) % p == 1]
    reps = [(0, p-1, 1, t) for t in range(p)] + [(1, n, 0, 1) for n in range(p)] + [((-1)%p, n, 0, (-1)%p) for n in range(p)]
    tot = onfix = irr = irrfix = 0; bad = []
    for A in reps:
        for B in G:
            if ev(W, A, B, p) != (1,0,0,1): continue
            X = (A[0]+A[3]) % p; Y = (B[0]+B[3]) % p; AB = mul(A, B, p); Z = (AB[0]+AB[3]) % p
            # reducible iff tr[A,B] = 2
            C = mul(mul(A, B, p), mul(inv(A, p), inv(B, p), p), p); k = (C[0]+C[3]) % p
            tot += 1; f = (X - (Y-1)*Z) % p == 0; onfix += f
            if k != 2: irr += 1; irrfix += f
            if k != 2 and not f and len(bad) < 3: bad.append((A, B, X, Y, Z))
    print('p', p, 'solutions', tot, 'on Fix(tau*)', onfix, '| irreducible', irr, 'of them on Fix', irrfix, 'examples off Fix:', bad)
