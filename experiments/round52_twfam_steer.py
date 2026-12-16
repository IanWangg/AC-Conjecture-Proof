"""Round 52 twfam: explicit member of W_t with the T(2,7)-partner t2 = XYYYYXyyy (transporter psi2 = (x->yxxx, y->x)).
Start: a member w0 of W_t.  Moves: insert y^d A^{+-1}' Y^d at a letter position, A' = (xYYY)^-1 [n_x, n_mu] (xYYY), an element of
[N_T, N_t] (so w stays in W_t, R41 mem_W_mul) whose image sigma(A') = a^3 b a b a^3 in Z/7*Z/2 (sigma = rho7 o psi2) moves one unit of
exponent between neighbouring syllables of the cyclic word sigma(w).  Syllables are killed until sigma(w) has 11 b's, then the
exponents are matched with rho7(c7)^{+-1}.  Certificate: R38 keys (w in C5, phi(w) in C5, psi2(w) in C7).
usage: python3 experiments/round52_twfam_steer.py WORDFILE OUTFILE   (results/round52_twfam_A312.txt gives certificates/round52_twfam_tri3582.txt)"""
import sys, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv
from round38_twinf_partners import fullkey, KEY, c0 as C7
from round52_twfam_atoms import sig_stack, rho_stack, A, apply, in_NT, in_Nt
P = 7
IM = {'x': (0, 3), 'X': (4, 0), 'y': (1,), 'Y': (6,)}
Ap = red('yyyX' + A + 'xYYY')
Am = inv(Ap)
U = {+1: (Ap, sig_stack(Ap)), -1: (Am, sig_stack(Am))}
assert U[1][1] == [3, 1, 3] and U[-1][1] == [4, 6, 4], (U[1][1], U[-1][1])
def lmul(g, h):
    g = list(g)
    for i, k in enumerate(h):
        if i == 0: g[-1] = (g[-1] + k) % P
        else:
            if g[-1] == 0 and len(g) >= 2: g.pop(); g[-1] = (g[-1] + k) % P
            else: g.append(k % P)
    return g
def linv(g): return [(-k) % P for k in reversed(g)]
def core(V):
    """V = q C q^-1 with C = [0, e0, ..., e_{n-1}] cyclically reduced (e_{n-1} != 0 or n == 1); returns q, e"""
    q = [0]; C = list(V)
    while True:
        n = len(C) - 1
        if n == 0: return q, []
        if C[0] != 0:
            g = [C[0]]; q = lmul(q, g); C = lmul(lmul(linv(g), C), g); continue
        if C[-1] == 0 and n >= 2:
            g = [0, 0]; q = lmul(q, g); C = lmul(lmul(linv(g), C), g); continue
        return q, C[1:]
def splitmap(w):
    V = sig_stack(w)
    q, e = core(V)
    z = linv(q); pos = {}
    n = len(e)
    def check(k):
        m = len(z) - 1
        if m >= 1 and z[0] == 0 and m - 1 <= n - 1 and (m - 1) not in pos and z[1:m] == e[:m - 1]:
            pos[m - 1] = (k, z[m])
    check(0)
    for k, c in enumerate(w):
        z = lmul(z, IM[c])
        if len(z) - 1 <= n: check(k + 1)
    return e, pos
def cycred(E):
    """exact cyclic reduction of a cyclic exponent sequence (zero exponents cancel their two b's)"""
    E = [x % P for x in E]
    changed = True
    while changed and len(E) >= 2:
        changed = False
        for i in range(len(E)):
            if E[i] == 0:
                m = len(E)
                if m == 2: return []  # b a^0 b a^k -> a^k : no b left
                j1, j2 = (i - 1) % m, (i + 1) % m
                s = (E[j1] + E[j2]) % P
                new = [s] + [E[(j2 + 1 + r) % m] for r in range(m - 3)]
                E = new; changed = True; break
    return E
def predict(e, j, s, u):
    E = e[:j] + [s + u[0]] + u[1:-1] + [u[-1] + e[j] - s] + e[j + 1:]
    return cycred(E)
def necklace(e): return min(tuple(e[i:] + e[:i]) for i in range(len(e))) if e else ()
def targets():
    r = rho_stack(C7, 7)
    # cyclic exponents of rho7(c7): compute via core of the linear form
    q, e = core(r)
    out = {}
    for s in (e, [(-k) % P for k in reversed(e)], list(reversed(e)), [(-k) % P for k in e]):
        out[necklace(list(s))] = list(s)
    return out
TG = targets(); NTG = len(next(iter(TG.values())))
def insert(w, pos, j, s, sign):
    k0, s0 = pos[j]
    d = (s - s0) % P
    if d > 3: d -= P
    word = U[sign][0]
    ins_w = ('y' * d if d >= 0 else 'Y' * (-d)) + word + ('Y' * d if d >= 0 else 'y' * (-d))
    return cred(w[:k0] + ins_w + w[k0:])
def main():
    w = cred(open(sys.argv[1]).read().split()[-1]); out = sys.argv[2]
    e, pos = splitmap(w)
    print('start |w|', len(w), 'n', len(e), 'splits', len(pos), 'target n', NTG, flush=True)
    t0 = time.time(); step = 0
    while len(e) > NTG:
        best = None
        for j in sorted(pos):
            if j == 0 or j >= len(e) - 1: continue
            for sign in (1, -1):
                u = U[sign][1]
                for s in {(-u[0]) % P, (e[j] + u[-1]) % P}:
                    E = predict(e, j, s, u)
                    # score: fewer b's first, then a syllable closer to being killed
                    sc = (len(E), min(min(x, P - x) for x in E))
                    if best is None or sc < best[0]: best = (sc, j, s, sign, E)
        sc, j, s, sign, E = best
        w2 = insert(w, pos, j, s, sign)
        e2, pos2 = splitmap(w2)
        if len(e2) != len(E) or necklace(e2) != necklace(E):
            print('prediction mismatch at step', step, len(E), len(e2)); return
        w, e, pos = w2, e2, pos2; step += 1
        if step % 10 == 0: print(f'step {step} n {len(e)} |w| {len(w)} t={time.time()-t0:.0f}s', flush=True)
    print('phase 1 done: step', step, 'n', len(e), '|w|', len(w), flush=True)
    # phase 2: match exponents with a target variant by unit transfers
    for tg in TG.values():
        pass
    rounds = 0
    while necklace(e) not in TG and rounds < 400:
        rounds += 1
        # pick target rotation/variant minimising total transfer cost
        bestplan = None
        n = len(e)
        for tg in TG.values():
            for r in range(n):
                g = tg[r:] + tg[:r]
                D = [(e[i] - g[i]) % P for i in range(n)]   # need x_i - x_{i-1} = e_i - g_i  (x_i: amount moved i -> i+1)
                if sum(D) % P: continue
                for x0 in range(P):
                    x = [x0]
                    for i in range(1, n): x.append((x[-1] + D[i]) % P)
                    if (x[-1] + D[0]) % P != x0: continue
                    cost = sum(min(v, P - v) for v in x)
                    if bestplan is None or cost < bestplan[0]: bestplan = (cost, g, x)
        cost, g, x = bestplan
        # one unit transfer that does not create a zero exponent: moving +-1 from i to i+1
        done = False
        for i in range(n):
            if x[i] == 0: continue
            amt = 1 if x[i] <= 3 else -1          # move +1 (or -1) from syllable i to syllable i+1
            # transfer from e_j to e_{j+1}: junction-2 insertion at split j with u_1 = amt ; from e_j to e_{j-1}: junction 1
            j = i
            if j not in pos: continue
            for sign in (1, -1):
                u = U[sign][1]
                s = (e[j] + u[-1]) % P
                E = predict(e, j, s, u)
                if len(E) == n and all(E[(k) % n] for k in range(n)):
                    # check it really moved amt from j to j+1
                    if necklace(E) == necklace([e[k] - (amt if k == j else 0) + (amt if k == (j + 1) % n else 0) for k in range(n)]):
                        w2 = insert(w, pos, j, s, sign); e2, pos2 = splitmap(w2)
                        if len(e2) == n:
                            w, e, pos = w2, e2, pos2; done = True; break
            if done: break
        if not done:
            print('phase 2 stuck', e, g, x); break
    print('phase 2 rounds', rounds, 'n', len(e), 'hit', necklace(e) in TG, '|w|', len(w), f't={time.time()-t0:.0f}s', flush=True)
    wc = cred(w)
    k1 = fullkey(5, wc) == KEY[5]; k2 = fullkey(5, cred(apply(('yxx', 'x'), wc))) == KEY[5]; k3 = fullkey(7, cred(apply(('yxxx', 'x'), wc))) == KEY[7]
    print('keys: w in C5', k1, 'phi(w) in C5', k2, 'psi2(w) in C7', k3, '|w|', len(wc), flush=True)
    open(out, 'w').write(wc + '\n')
main()
