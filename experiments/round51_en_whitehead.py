#!/usr/bin/env python3
"""Round 51 en §3 (research/round-51-en.md): an Aut(F2)-invariant end-state test.
For every end state (W, t) of a closure signature (E lines 'E W|t ...'; frames from the C lines), decide with Whitehead's
algorithm whether the torus word t lies in Aut(F(x,y)).{W_E, R_n} (cyclic words up to inversion):
  (1) greedy Whitehead reduction (the 8 elementary Nielsen moves x->x y^{+-1}, x->y^{+-1} x, y->y x^{+-1}, y->x^{+-1} y; in F2
      these and the inner automorphisms are all Whitehead automorphisms of type II) to a minimal word m_t;
  (2) the minimal orbit of m_t: breadth-first search over cyclic words of the same length under type I (signed letter
      permutations) and type II moves (Whitehead's theorem: two minimal words lie in one Aut-orbit iff they are joined
      inside the minimal level); the orbit key = least canonical word of that set.
A positive answer is certified independently of (2) by an explicit automorphism alpha (images of x, y and of alpha^{-1}),
checked by alpha(alpha^{-1}(x)) = x, alpha(alpha^{-1}(y)) = y and alpha(S) ~ t^{+-1} (S = W_E or R_n) as cyclic words.
Then, exactly as Round 50 §2.2: the partner is transported to V = alpha^{-1}(W) and tested with the exact invariant of
round50_en_torusfam.py (f1: V ~ R_n^{+-1} in G_{W_E}; f0: V ~ W_E^{+-1} in G_{R_n}); the frame F of W is transported to
F mu(alpha^{-1})^{-1} and its D-coset recorded.  All valid alpha (one per signed permutation pi with pi(m_t) ~ m_t^{+-1}) are
used.  A transported partner outside f0/f1 or a frame outside the run's family D-coset would be a candidate elimination.
usage: round51_en_whitehead.py n SIGFILE [SIGFILE ...]   or   round51_en_whitehead.py --words W1 W2 ... (orbit keys only)"""
import sys, os
from collections import Counter, defaultdict, deque
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'round50_en_torusfam.py')).read().split('def main():')[0])   # canon, inv, PERMS, mu, mm, minv, dcos, inv25, invP

def frd(w):                       # free reduction (not cyclic)
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    return ''.join(st)

def cyc(w):                       # cyclic reduction
    s = frd(w)
    i, j = 0, len(s)
    while j - i >= 2 and s[i] == INV[s[j - 1]]: i += 1; j -= 1
    return s[i:j]

def app(m, w, cyclic=False):      # apply automorphism m = (img_x, img_y) to w
    full = {'x': m[0], 'y': m[1], 'X': inv(m[0]), 'Y': inv(m[1])}
    s = ''.join(full[c] for c in w)
    return cyc(s) if cyclic else frd(s)

def comp(f, g): return (app(f, g[0]), app(f, g[1]))           # f o g
ID = ('x', 'y')
NIEL = [('xy', 'y'), ('xY', 'y'), ('yx', 'y'), ('Yx', 'y'), ('x', 'yx'), ('x', 'yX'), ('x', 'xy'), ('x', 'Xy')]
NIEL_INV = [('xY', 'y'), ('xy', 'y'), ('Yx', 'y'), ('yx', 'y'), ('x', 'yX'), ('x', 'yx'), ('x', 'Xy'), ('x', 'xy')]
def perm_aut(p):                  # signed letter permutation 'xXyY' -> p as an automorphism
    return (p[0], p[2])
SPERMS = [perm_aut(p) for p in PERMS]
def perm_inv(m):
    for q in SPERMS:
        if comp(q, m) == ID: return q
    raise ValueError

def greedy(t):
    """returns (m, A, Ainv) with A(t) ~ m cyclically, m of minimal length in Aut.t"""
    w = cyc(t); A, Ai = ID, ID
    while True:
        best = None
        for k, m in enumerate(NIEL):
            v = app(m, w, True)
            if len(v) < len(w) and (best is None or len(v) < len(best[0])): best = (v, k)
        if best is None: return w, A, Ai
        w, k = best
        A = comp(NIEL[k], A); Ai = comp(Ai, NIEL_INV[k])

def min_orbit(m):
    """BFS over the minimal level: dict canon-key -> (word, S, Sinv) with S(m) ~ word"""
    L = len(m); seen = {canon(m): (m, ID, ID)}; dq = deque([m])
    while dq:
        w = dq.popleft(); _, S, Si = seen[canon(w)]
        moves = [(q, perm_inv(q)) for q in SPERMS] + list(zip(NIEL, NIEL_INV))
        for f, fi in moves:
            v = app(f, w, True)
            if len(v) != L: continue
            k = canon(v)
            if k not in seen:
                seen[k] = (v, comp(f, S), comp(Si, fi)); dq.append(v)
    return seen

def orbit_key(t):
    m, A, Ai = greedy(t)
    orb = min_orbit(m)
    return min(orb), len(m), len(orb)

def alphas(S, t):
    """all certified alpha with alpha(S) ~ t^{+-1} built as A_t^{-1} o pi o sigma o A_S (pi: signed perms fixing m_t)"""
    mS, AS, ASi = greedy(S); mt, At, Ati = greedy(t)
    orb = min_orbit(mS)
    if canon(mt) not in orb: return []
    w, sg, sgi = orb[canon(mt)]               # sg(mS) ~ w, w ~ mt^{+-1}
    out = []
    for q in SPERMS:
        if canon(app(q, mt, True)) != canon(mt): continue
        qi = perm_inv(q)
        al = comp(Ati, comp(q, comp(sg, AS)))
        ali = comp(ASi, comp(sgi, comp(qi, At)))
        assert comp(al, ali) == ID and comp(ali, al) == ID, 'alpha not invertible'
        if canon(app(al, S, True)) != canon(t): continue
        out.append((al, ali))
    return out

AB = {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}
def ab(w): return (sum(AB[c][0] for c in w), sum(AB[c][1] for c in w))

def run(n, sig, cache):
    WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    kE, kR = orbit_key(WE)[0], orbit_key(Rn)[0]
    f1 = inv25(Rn); f0 = invP(WE, n)
    coset = {}
    for l in open(sig):
        if l.startswith('C '):
            f = l.split(); c = f[f.index('coset') + 1].split(',')
            coset.setdefault(f[2], set()).add(((int(c[0]), int(c[1])), (int(c[2]), int(c[3]))))
    cnt = Counter(); cos = defaultdict(Counter); other = Counter(); bad = []
    for l in open(sig):
        if not l.startswith('E '): continue
        W, t = l.split()[1].split('|')
        if t not in cache:
            k = orbit_key(t)[0]
            if k == kE: typ, S = 'Aut.W_E', WE
            elif k == kR: typ, S = 'Aut.R_n', Rn
            else:
                typ, S = 'other', None
                for mm_ in range(2, 120):
                    if k == orbit_key('x' * mm_ + 'y' + 'X' * (mm_ - 1) + 'y')[0]: typ = f'Aut.R_{mm_} (other n)'; break
            plain = any(canon(t.translate(str.maketrans('xXyY', p))) in (canon(WE), canon(Rn)) for p in PERMS)
            cache[t] = (typ, alphas(S, t) if S else [], plain)
        typ, al, plain = cache[t]
        cnt[(typ, 'signed-permutation image' if plain else 'NOT a signed-permutation image')] += 1
        if not al:
            other[t] += 1; continue
        ok = False
        for a, ai in al:
            V = app(ai, W, True)
            good = (inv25(V) == f1) if typ == 'Aut.W_E' else (invP(V, n) == f0)
            cnt['(end state, alpha) pairs'] += 1
            if not good: cnt['pairs with transported partner NOT in the family'] += 1; continue
            ok = True
            M = tuple(zip(*[ab(ai[0]), ab(ai[1])]))
            for F in coset[W]: cos[typ][dcos(mm(F, minv(M)))] += 1
        if ok: cnt['end states with transported partner in f1 / f0'] += 1
        elif len(bad) < 3: bad.append(l.split()[1])
    print(f'{sig}: n={n}; ' + '; '.join(f'{k} {v}' for k, v in sorted(cnt.items(), key=str)), flush=True)
    for typ in cos: print(f'   {typ}: transported frame D-cosets {dict(cos[typ])} ({len(cos[typ])} coset(s))')
    for t, c in other.items(): print(f'   torus word not in Aut.(W_E, R_n): {t} x{c}; type {cache[t][0]}; orbit key {orbit_key(t)}')
    for b in bad: print('   partner not in family:', b)
    return cos

if __name__ == '__main__':
    if sys.argv[1] == '--words':
        for w in sys.argv[2:]:
            k, L, size = orbit_key(w); print(f'{w}: minimal length {L}, minimal-level orbit size {size}, orbit key {k}')
    else:
        n = int(sys.argv[1]); cache = {}
        for sig in sys.argv[2:]: run(n, sig, cache)
