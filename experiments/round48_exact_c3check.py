# Round 48, track exact: independent Python re-implementation (on round47_exact_wordlib.py, not on the C++) of the sigma = 3
# candidate set C3^0 for lambda3 = L - 3(n - P3) = 0 (research/round-48-exact.md 1.3-1.4): cyclic words v = a1 a2 a3 with each a_j a
# 3-site arc of length n - P3 (prefix of some r in R whose remaining n - |a_j| letters are a product of <= 3 pieces), cyclically
# reduced, Dehn-reduced, phi(v) = +-phi(u), and at least two of the three junctions compatible (some next letter of a_j inverse to
# some previous letter of a_{j+1}).  Compares with the C3 counts / NEW3 lists of round48_exact_dr3 certify3 output lines.
# Usage: python3 round48_exact_c3check.py CERT3FILE [SAMPLE SEED]
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel, inv, canon
def phi_fn(W):
    ex = W.count('x') - W.count('X'); ey = W.count('y') - W.count('Y')
    val = {'x': ey, 'X': -ey, 'y': -ex, 'Y': ex}
    return lambda w: sum(val[c] for c in w)
def c3zero(W, u, L):
    R = Rel(W); n = R.n; lo = n - R.P[3]
    assert L - 3 * lo == 0
    arcs = {}
    for r in R.R:
        for l in range(lo, min(n // 2, L - 2 * lo) + 1):
            if l < n and R.cover(r, l, 3):
                a = r[:l]; nx, pv = arcs.setdefault(a, (set(), set())); nx.add(r[l]); pv.add(r[-1])
    phi = phi_fn(R.W); fu = phi(u); out = set()
    A = sorted(arcs)
    def comp(a, b): return any(inv(c) in arcs[b][1] for c in arcs[a][0])
    for a1 in A:
        for a2 in A:
            for a3 in A:
                v = a1 + a2 + a3
                if any(v[i] == inv(v[(i + 1) % len(v)]) for i in range(len(v))): continue
                if comp(a1, a2) + comp(a2, a3) + comp(a3, a1) < 2: continue
                if abs(phi(v)) != abs(fu): continue
                if not R.dehn_reduced(v): continue
                out.add(canon(v))
    return out
rows = [ln for ln in open(sys.argv[1]) if ln.startswith('CERT3') and ' lam3 0 ' in ln]
if len(sys.argv) > 2: rows = random.Random(int(sys.argv[3])).sample(rows, min(int(sys.argv[2]), len(rows)))
agree = dis = 0
for ln in rows:
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; L = int(f[f.index('L') + 1])
    nc3 = int(f[f.index('C3') + 1]); new = {t[5:] for t in f if t.startswith('NEW3:')}
    mine = c3zero(W, u, L)
    # dr3 prints C3 (all candidates) and NEW3 = C3 minus DR2^full(u; L); the candidates that are DR2 words are not listed
    ok = len(mine) == nc3 and new <= mine
    if ok: agree += 1
    else: dis += 1; print('DIFF', W, u, 'py', len(mine), 'cpp', nc3, sorted(new - mine)[:3])
print(f'# c3check lam3=0: {agree} agree, {dis} differ')
