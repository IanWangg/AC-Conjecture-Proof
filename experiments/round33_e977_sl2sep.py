#!/usr/bin/env python3
"""Round 33 e977: separate conjugacy classes in a one-relator group G_H = <x,y|H> by traces in SL(2,p).

Usage: python3 experiments/round33_e977_sl2sep.py H u v P1 [P2 ...] [--proj]
With --proj also projective representations (H(X,Y) = -I) are used; then a separation
needs tr u != +-tr v (conjugacy in PSL(2,p)).
Searches pairs (X,Y) in SL(2,p)^2 with X running over conjugacy-class representatives
(all matrices X up to conjugacy are covered because H(X,Y)=1 is conjugation invariant)
and Y over all of SL(2,p), with H(X,Y) = I.  For each such homomorphism it compares
tr u(X,Y) with tr v(X,Y).  Since tr(g^{-1}) = tr(g) in SL(2), a difference proves that
u is not conjugate to v^{+1} or v^{-1} in G_H.  Prints the first separating pair per p
and summary counts.
"""
import sys, itertools

def mul(A, B, p):
    return ((A[0]*B[0]+A[1]*B[2]) % p, (A[0]*B[1]+A[1]*B[3]) % p,
            (A[2]*B[0]+A[3]*B[2]) % p, (A[2]*B[1]+A[3]*B[3]) % p)

def inv(A, p):
    return (A[3] % p, (-A[1]) % p, (-A[2]) % p, A[0] % p)

def ev(w, X, Y, p):
    Xi, Yi = inv(X, p), inv(Y, p)
    d = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    M = (1, 0, 0, 1)
    for c in w:
        M = mul(M, d[c], p)
    return M

def sl2(p):
    out = []
    for a, b, c in itertools.product(range(p), repeat=3):
        # solve a*d - b*c = 1 for d
        if a % p:
            d = (1 + b*c) * pow(a, p-2, p) % p
            out.append((a, b, c, d))
        else:
            if (b*c) % p == (p-1) % p:  # -b c = 1
                for d in range(p):
                    out.append((a, b, c, d))
    return out

def class_reps(G, p):
    seen = set(); reps = []
    for A in G:
        if A in seen: continue
        reps.append(A)
        for g in G:
            seen.add(mul(mul(g, A, p), inv(g, p), p))
    return reps

def main():
    H, u, v = sys.argv[1], sys.argv[2], sys.argv[3]
    proj = '--proj' in sys.argv
    for p in [int(a) for a in sys.argv[4:] if not a.startswith('--')]:
        G = sl2(p)
        reps = class_reps(G, p)
        nhom = 0; nsep = 0; first = None
        I = (1, 0, 0, 1)
        for X in reps:
            for Y in G:
                Hv = ev(H, X, Y, p)
                if Hv != I and not (proj and Hv == (p - 1, 0, 0, p - 1)): continue
                nhom += 1
                tu = (ev(u, X, Y, p)[0] + ev(u, X, Y, p)[3]) % p
                tv = (ev(v, X, Y, p)[0] + ev(v, X, Y, p)[3]) % p
                if tu != tv and (Hv == I or tu != (-tv) % p):
                    nsep += 1
                    if first is None:
                        first = (X, Y, tu, tv)
        print(f"p={p} |SL2|={len(G)} classes={len(reps)} homs(X up to conj)={nhom} separating={nsep} first={first}", flush=True)
        if first:
            X, Y, tu, tv = first
            Hv = ev(H, X, Y, p)
            assert Hv == I or (proj and Hv == (p - 1, 0, 0, p - 1))
            print(f"  CHECK H(X,Y)={'I' if Hv == I else '-I (projective)'} ok; tr u={tu} tr v={tv}  => u not conjugate to v^(+-1) in G_H", flush=True)

if __name__ == '__main__':
    main()
