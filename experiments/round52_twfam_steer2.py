"""Round 52 twfam: explicit member of W_t with the T(2,7)-partner t2' = XXYXXYXXYXXYXXYXyXY (frame alpha = (x->xy, y->YYX), Farey edge
{1/2, 1}; its Gamma_7-class is the P = 7 core ordering (xy, X) on {oo, 1}).  Generalisation of steer_atoms.py (atoms from atoms3.py; a-shift letter Y).
Start: a member w0 of W_t.  Moves: insert y^d A^{+-1}' Y^d at a letter position, A' = (xYYY)^-1 [n_x, n_mu] (xYYY), an element of
[N_T, N_t] (so w stays in W_t, R41 mem_W_mul) whose image sigma(A') = a^3 b a b a^3 in Z/7*Z/2 (sigma = rho7 o psi2) moves one unit of
exponent between neighbouring syllables of the cyclic word sigma(w).  Syllables are killed until sigma(w) has 11 b's, then the
exponents are matched with rho7(c7)^{+-1}.  Certificate: R38 keys (w in C5, phi(w) in C5, psi2(w) in C7).
usage: python3 experiments/round52_twfam_steer2.py WORDFILE OUTFILE   (results/round52_twfam_A262.txt gives certificates/round52_twfam_tri21588.txt)"""
import sys, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv
from round38_twinf_partners import fullkey, KEY, c0 as C7
from round52_twfam_atoms import sig_stack, rho_stack, apply, in_NT, in_Nt
from round52_twfam_atoms2 import A, IM as IM3, ALPHA, sg
P = 7
IM = IM3
Ap = A
Am = inv(Ap)
U = {+1: (Ap, sg(Ap)), -1: (Am, sg(Am))}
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
    V = sg(w)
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
    ins_w = ('Y' * d if d >= 0 else 'y' * (-d)) + word + ('y' * d if d >= 0 else 'Y' * (-d))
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
    # integer-sum adjustment: zero-free unit transfers preserve S = sum(e) (entries in 1..6), so S must equal the integer sum of a
    # valid target before phase 2.  A creation (atom at a free alignment s, n -> n+2) followed by a kill (n+2 -> n) changes S by a
    # multiple of 7; search such pairs.
    tsums = {sum(tg) for tg in TG.values() if len(tg) == NTG and sum(tg) % P == sum(e) % P}
    def allmoves(e_):
        out = []
        for j in range(1, len(e_) - 1):
            for sign in (1, -1):
                u = U[sign][1]
                for s_ in range(P):
                    out.append((j, s_, sign, predict(e_, j, s_, u)))
        return out
    # beam search over abstract states (all atom moves, n <= NTG + 4) to reach n = NTG with integer sum in tsums
    replans = 0
    while (sum(e) not in tsums or len(e) != NTG) and replans < 12:
        replans += 1
        tS = min(tsums, key=lambda z: abs(z - sum(e)))
        tq = tS - 3.5 * NTG
        start = tuple(e); par = {start: None}; layer = [start]; goal = None
        for depth in range(8):
            nxt = []
            for st in layer:
                for j in range(1, len(st) - 1):
                    for sign in (1, -1):
                        u = U[sign][1]
                        for s_ in range(P):
                            E = tuple(predict(list(st), j, s_, u))
                            if len(E) < 3 or len(E) > NTG + 4 or E in par: continue
                            par[E] = (st, j, s_, sign)
                            if len(E) == NTG and sum(E) == tS: goal = E; break
                            nxt.append(E)
                        if goal: break
                    if goal: break
                if goal: break
            if goal: break
            nxt.sort(key=lambda E: abs(sum(E) - 3.5 * len(E) - tq) + 0.5 * abs(len(E) - NTG))
            layer = nxt[:3000]
        if goal is None:
            print('sum adjustment: beam search failed'); break
        else:
            path = []; st = goal
            while par[st] is not None:
                p, j, s_, sign = par[st]; path.append((j, s_, sign, st)); st = p
            path.reverse()
            print('sum adjustment: path of', len(path), 'moves', flush=True)
            for (j, s_, sign, E) in path:
                w2 = insert(w, pos, j, s_, sign); e2, pos2 = splitmap(w2)
                w, e, pos = w2, e2, pos2; step += 1
                if necklace(e2) != necklace(list(E)): print('  adjust mismatch -> replan from actual state n', len(e), 'S', sum(e)); break
    print('phase 1 end state e', e, 'S', sum(e), 'tsums', tsums, flush=True)
    print('phase 1 done: step', step, 'n', len(e), '|w|', len(w), flush=True)
    # phase 2: greedy descent on the transfer-plan cost (unit transfers that keep every exponent non-zero)
    import random
    random.seed(1)
    def plan_cost(e):
        n = len(e); best = None
        for tg in TG.values():
            if len(tg) != n: continue
            for r in range(n):
                g = tg[r:] + tg[:r]
                D = [(e[i] - g[i]) % P for i in range(n)]
                if sum(D) % P: continue
                for x0 in range(P):
                    x = [x0]
                    for i in range(1, n): x.append((x[-1] + D[i]) % P)
                    if (x[-1] + D[0]) % P != x0: continue
                    c = sum(min(v, P - v) for v in x)
                    if best is None or c < best: best = c
        return best if best is not None else 10 ** 9
    # phase 2: randomised zero-free schedule of unit transfers along the chain (junctions (i, i+1), i = 0..n-2), then execution.
    # move (j, s, sign) at split j: alignment s1 = -u0 transfers between j-1 and j, s2 = e[j] + u2 between j and j+1.
    import random
    random.seed(7)
    n = len(e)
    valid = [tg for tg in TG.values() if len(tg) == n and sum(tg) % P == sum(e) % P]
    def schedule(e0):
        for attempt in range(20000):
            tg = random.choice(valid); r = random.randrange(n); g = tg[r:] + tg[:r]
            # flows y_i across junction (i, i+1), i = 0..n-2 (no wrap): y_i = sum_{k<=i} (e_k - g_k)
            y = []; acc = 0
            for i in range(n - 1):
                acc += e0[i] - g[i]; y.append(acc % P)
            if (acc + e0[n - 1] - g[n - 1]) % P: continue
            # each y_i: move +y_i units (i -> i+1) or -(P - y_i) units; random choice
            rem = [(v if random.random() < 0.5 else v - P) if v else 0 for v in y]
            cur = list(e0); moves = []
            stuck = 0
            while any(rem) and stuck < 200:
                i = random.choice([k for k in range(n - 1) if rem[k]])
                d = 1 if rem[i] > 0 else -1
                a, b = (cur[i] - d) % P, (cur[i + 1] + d) % P
                if a == 0 or b == 0:
                    stuck += 1; continue
                cur[i], cur[i + 1] = a, b; rem[i] -= d; moves.append((i, d))
            if not any(rem) and cur == g:
                return moves
        return None
    rounds = 0
    while necklace(e) not in TG and rounds < 200:
        moves = schedule(list(e))
        if moves is None:
            print('phase 2: no schedule found'); break
        i, d = moves[0]
        rounds += 1
        if 1 <= i <= n - 2:
            j = i; sign = 1 if d == 1 else -1; u = U[sign][1]; s_ = (e[j] + u[-1]) % P
        else:
            j = i + 1; sign = -1 if d == 1 else 1; u = U[sign][1]; s_ = (-u[0]) % P
        exp = list(e); exp[i] = (exp[i] - d) % P; exp[i + 1] = (exp[i + 1] + d) % P
        E = predict(e, j, s_, u)
        if necklace(E) != necklace(exp):
            print('phase 2: move model mismatch', i, d, E, exp); break
        if j not in pos:
            print('phase 2: split missing', j); break
        w2 = insert(w, pos, j, s_, sign); e2, pos2 = splitmap(w2)
        if necklace(e2) != necklace(exp):
            print('phase 2: execution mismatch'); break
        w, e, pos = w2, e2, pos2
    print('phase 2 rounds', rounds, 'n', len(e), 'hit', necklace(e) in TG, '|w|', len(w), f't={time.time()-t0:.0f}s', flush=True)
    wc = cred(w)
    k1 = fullkey(5, wc) == KEY[5]; k2 = fullkey(5, cred(apply(('yxx', 'x'), wc))) == KEY[5]; k3 = fullkey(7, cred(apply(ALPHA, wc))) == KEY[7]
    print('keys: w in C5', k1, 'phi(w) in C5', k2, 'alpha(w) in C7', k3, '|w|', len(wc), flush=True)
    open(out, 'w').write(wc + '\n')
main()
