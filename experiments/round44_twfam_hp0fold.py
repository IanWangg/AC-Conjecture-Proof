#!/usr/bin/env python3
"""Round 44 twfam: decide whether rho0(c)^{+-1} is conjugate into rho0(H_p) in Gbar = Z/5 * Z/2 (Proposition D').

H_p = <p, q p q^-1> (non-filling words for the basis (p, q)); rho0: x -> a (order 5), y -> b (order 2).
Method: Stallings folding for subgroups of the free product <a, b | a^5, b^2>.  The subgroup graph of
rho0(H_p) = <rho0(p), rho0(q p q^-1)> is built from the two petals (normal forms read as a-steps and b-steps), then
folded and completed until stable: every vertex with an a-edge lies on an a-cycle of length 1 or 5, every b-edge is
involutive.  The result is deterministic and satisfies the relators at every touched vertex, so it embeds in the
Schreier graph of rho0(H_p); a cyclically reduced element is conjugate into rho0(H_p) iff its cyclic normal form reads
a closed path at some vertex (research/round-44-twfam.md, Proposition D').
Checks: (1) normal forms of 20000 random elements of H_p read closed paths at the base vertex; (2) the rank of the
quotient graph of groups (all cycles free, so rho0(H_p) is free of that rank); (3) the necklaces of all exponent-sum
-1 words of length <= LBF in P1, P2 are compared with the closed-path test.
Usage: python3 experiments/round44_twfam_hp0fold.py [LBF]
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, inv, apply, ab
from round38_twinf_partners import c1
from round44_twfam_nonfill import gbar, gmul, ginv, necklace

P = 5
LBF = int(sys.argv[1]) if len(sys.argv) > 1 else 8
PHI = ('yxx', 'x')


class SubgroupGraph:
    def __init__(self):
        self.par = []
        self.edges = set()  # (u, 'a', v): v = u a ;  (u, 'b', v) and (v, 'b', u)

    def new(self):
        self.par.append(len(self.par))
        return len(self.par) - 1

    def find(self, v):
        while self.par[v] != v:
            self.par[v] = self.par[self.par[v]]
            v = self.par[v]
        return v

    def union(self, u, v):
        u, v = self.find(u), self.find(v)
        if u != v:
            self.par[max(u, v)] = min(u, v)
            return True
        return False

    def add_word(self, base, syl):
        """closed petal at base reading the Gbar normal form syl (tuple of (gen, exp))"""
        letters = []
        for g, e in syl:
            letters += ['a'] * e if g == 0 else ['b']
        cur = base
        for i, l in enumerate(letters):
            nxt = base if i == len(letters) - 1 else self.new()
            self.edges.add((cur, l, nxt))
            if l == 'b':
                self.edges.add((nxt, 'b', cur))
            cur = nxt

    def canon(self):
        self.edges = {(self.find(u), l, self.find(v)) for u, l, v in self.edges}

    def fold_once(self):
        self.canon()
        changed = False
        out, inn = {}, {}
        for u, l, v in self.edges:
            if (u, l) in out and self.find(out[(u, l)]) != self.find(v):
                changed |= self.union(out[(u, l)], v)
            out.setdefault((u, l), v)
            if (v, l) in inn and self.find(inn[(v, l)]) != self.find(u):
                changed |= self.union(inn[(v, l)], u)
            inn.setdefault((v, l), u)
        return changed

    def fold(self):
        while self.fold_once():
            pass
        self.canon()

    def maps(self):
        A = {u: v for u, l, v in self.edges if l == 'a'}
        Ai = {v: u for u, l, v in self.edges if l == 'a'}
        B = {u: v for u, l, v in self.edges if l == 'b'}
        return A, Ai, B

    def complete(self):
        """one completion round; returns True if anything changed"""
        changed = False
        A, Ai, B = self.maps()
        for u, v in list(B.items()):  # involutive b
            if B.get(v) is None:
                self.edges.add((v, 'b', u))
                changed = True
            elif self.find(B[v]) != self.find(u):
                changed |= self.union(B[v], u)
        seen = set()
        for v0 in list(set(A) | set(Ai)):
            if v0 in seen:
                continue
            # walk back to the start of the chain (or around the cycle)
            s = v0
            while s in Ai and Ai[s] != v0:
                s = Ai[s]
            cyc = s in Ai and Ai[s] == v0 and s != v0 or (v0 in A and A[v0] == v0)
            if v0 in Ai and Ai[v0] == v0:
                cyc = True
            chain = [s] if not (s in Ai and Ai[s] == v0 and s != v0) else [v0]
            if cyc:
                chain = [v0]
            while chain[-1] in A and A[chain[-1]] != chain[0]:
                chain.append(A[chain[-1]])
            closed = chain[-1] in A and A[chain[-1]] == chain[0]
            seen.update(chain)
            n = len(chain)
            if closed:
                if n % 5 != 0 or n > 5:
                    for i in range(n):
                        changed |= self.union(chain[i], chain[(i + 5) % n])
            else:
                if n >= 6:
                    for i in range(n - 5):
                        changed |= self.union(chain[i], chain[i + 5])
                else:
                    cur = chain[-1]
                    for _ in range(5 - n):
                        nw = self.new()
                        self.edges.add((cur, 'a', nw))
                        cur = nw
                    self.edges.add((cur, 'a', chain[0]))
                    changed = True
        return changed

    def build(self):
        while True:
            self.fold()
            if not self.complete():
                break
        self.fold()
        A, Ai, B = self.maps()
        V = {u for u, l, v in self.edges} | {v for u, l, v in self.edges}
        # sanity: deterministic, a-orbits of size 1 or 5, b involutive
        for v in V:
            if v in A:
                w, k = A[v], 1
                while w != v:
                    w, k = A[w], k + 1
                assert k in (1, 5), (v, k)
            if v in B:
                assert B[B[v]] == v
        return V


def read(Gr, v, letters):
    A, Ai, B = Gr._maps
    for l in letters:
        if l == 'a':
            v = A.get(v)
        elif l == 'A':
            v = Ai.get(v)
        else:
            v = B.get(v)
        if v is None:
            return None
    return v


def letters_of(syl):
    out = []
    for g, e in syl:
        out += ['a'] * e if g == 0 else ['b']
    return out


def conj_into(Gr, V, seq):
    """seq: necklace (cyclic a-exponents, each followed by b).  Returns a vertex where some rotation closes up."""
    rots = [seq[i:] + seq[:i] for i in range(len(seq))]
    for v in V:
        for r in rots:
            lt = []
            for e in r:
                lt += ['a'] * e + ['b']
            if read(Gr, v, lt) == v:
                return v, r
    return None


def analyse(name, p, q):
    P1, P2 = p, red(q + p + inv(q))
    Gr = SubgroupGraph()
    base = Gr.new()
    Gr.add_word(base, gbar(P1))
    Gr.add_word(base, gbar(P2))
    V = Gr.build()
    base = Gr.find(base)
    Gr._maps = Gr.maps()
    A, Ai, B = Gr._maps
    # quotient graph of groups: A-vertices = a-orbits, B-vertices = b-orbits (vertices without b-edges count as
    # their own b-orbit), edges = vertices of Gr
    aorb, borb = set(), set()
    fixed_a = fixed_b = 0
    for v in V:
        o = [v]
        while v in A and A[o[-1]] != v:
            o.append(A[o[-1]])
        aorb.add(min(o))
        if v in A and A[v] == v:
            fixed_a += 1
        borb.add(min(v, B.get(v, v)))
        if B.get(v) == v:
            fixed_b += 1
    rank = len(V) - len(aorb) - len(borb) + 1
    print(f'[{name}] p = {p}, q = {q}: rho0(P1) = {gbar(P1)}, rho0(P2) = {gbar(P2)}')
    print(f'   folded graph: {len(V)} vertices (cosets), {len(aorb)} a-orbits, {len(borb)} b-orbits, '
          f'a-fixed vertices {fixed_a}, b-fixed vertices {fixed_b}; rank of pi_1 = {rank}')
    # check 1: random elements of H_p read closed paths at base
    rng = random.Random(4402)
    gens = [gbar(P1), ginv(gbar(P1)), gbar(P2), ginv(gbar(P2))]
    bad = 0
    for _ in range(20000):
        g = ()
        for _ in range(rng.randint(1, 30)):
            g = gmul(g, rng.choice(gens))
        lt = []
        for gg, e in g:
            lt += ['a'] * e if gg == 0 else ['b']
        if read(Gr, base, lt) != base:
            bad += 1
    print(f'   check 1: random elements of rho0(H_p) not closed at base: {bad} / 20000')
    keyc = necklace(gbar(c1))
    keyci = necklace(ginv(gbar(c1)))
    res = {}
    for lab, key in (('rho0(c)', keyc), ('rho0(c)^-1', keyci)):
        r = conj_into(Gr, V, key)
        res[lab] = r
        print(f'   {lab} necklace {key}: conjugate into rho0(H_p): {"YES at vertex %d" % r[0] if r else "NO"}')
    # check 3: brute-force necklaces of short words vs the closed-path test
    INVL = {'A': 'a', 'a': 'A', 'B': 'b', 'b': 'B'}
    im = {'A': gbar(P1), 'a': ginv(gbar(P1)), 'B': gbar(P2), 'b': ginv(gbar(P2))}
    cnt = mism = 0
    stack = [('', ())]
    while stack:
        wd, g = stack.pop()
        if wd:
            nk = necklace(g)
            if nk:
                cnt += 1
                if conj_into_fast(Gr, V, nk) is None:
                    mism += 1
        if len(wd) == LBF:
            continue
        for ch in 'AaBb':
            if wd and INVL[ch] == wd[-1]:
                continue
            stack.append((wd + ch, gmul(g, im[ch])))
    print(f'   check 3: hyperbolic necklaces of words of length <= {LBF} in P1, P2: {cnt}, '
          f'not detected by the closed-path test: {mism}')
    return res, bad, mism


def conj_into_fast(Gr, V, seq):
    # one rotation suffices when trying all vertices
    lt = []
    for e in seq:
        lt += ['a'] * e + ['b']
    for v in V:
        if read(Gr, v, lt) == v:
            return v
    return None


def involutions(pts):
    if not pts:
        yield []
        return
    a = pts[0]
    for rest in involutions(pts[1:]):
        yield [(a, a)] + rest
    for k in range(1, len(pts)):
        rem = pts[1:k] + pts[k + 1:]
        for rest in involutions(rem):
            yield [(a, pts[k])] + rest


def act(word, X, Y, pt):
    """right action pt . word (letters left to right); X, Y as image lists"""
    Xi = [0] * len(X)
    for i, j in enumerate(X):
        Xi[j] = i
    for ch in word:
        pt = X[pt] if ch == 'x' else Xi[pt] if ch == 'X' else Y[pt]
    return pt


def certificate(p, q, path):
    """complete the folded graph of rho0(H_p) to permutations X (X^5 = 1), Y (Y^2 = 1) with H_p fixing point 0 and
    c fixed-point-free; write the first such completion (fixed enumeration order) to path"""
    P1, P2 = p, red(q + p + inv(q))
    Gr = SubgroupGraph()
    base = Gr.new()
    Gr.add_word(base, gbar(P1))
    Gr.add_word(base, gbar(P2))
    V = Gr.build()
    base = Gr.find(base)
    A, Ai, B = Gr.maps()
    order = [base] + sorted(v for v in V if v != base)
    idx = {v: i for i, v in enumerate(order)}
    n = len(order)
    X = [idx[A[v]] for v in order]
    Y0 = [idx[B[v]] if v in B else None for v in order]
    hang = [i for i in range(n) if Y0[i] is None]
    total = good = 0
    first = None
    for inv_ in involutions(hang):
        Y = list(Y0)
        for a, b in inv_:
            Y[a], Y[b] = b, a
        total += 1
        if act(P1, X, Y, 0) == 0 and act(P2, X, Y, 0) == 0 and all(act(c1, X, Y, i) != i for i in range(n)):
            good += 1
            if first is None:
                first = Y
    print(f'   completions of the {n}-vertex graph on its {len(hang)} hanging vertices: {total}; '
          f'with c fixed-point-free: {good}')
    if first is None:
        return False
    with open(path, 'w') as f:
        f.write('# Round 44 twfam certificate: no element of C_5 (so no member of W_t) is conjugate into H_p0 = <p0, q0 p0 q0^-1>.\n')
        f.write('# Generated by experiments/round44_twfam_hp0fold.py; check with experiments/round44_twfam_hp0cert.py and .g\n')
        f.write('# X, Y: images of the points 0..n-1 (right action, words read left to right).  Claims to check:\n')
        f.write('#   X is a permutation with X^5 = 1, Y a permutation with Y^2 = 1 (so x -> X, y -> Y factors through Z/5 * Z/2);\n')
        f.write('#   0 . P1 = 0 and 0 . P2 = 0 (so H_p0 fixes 0 and every conjugate of an element of H_p0 has a fixed point);\n')
        f.write('#   c has no fixed point (so no w with rho0(w) ~ rho0(c)^{+-1} in Z/5 * Z/2, e.g. w in C_5, is conjugate into H_p0).\n')
        f.write(f'N {n}\nP1 {P1}\nP2 {P2}\nC {c1}\n')
        f.write('X ' + ','.join(map(str, X)) + '\n')
        f.write('Y ' + ','.join(map(str, first)) + '\n')
    print(f'   certificate written: {path}')
    return True


if __name__ == '__main__':
    print(f'# python3 experiments/round44_twfam_hp0fold.py {LBF}')
    allok = True
    r1, b1, m1 = analyse('W_t members, ab (-7,-3)', 'xxxyxxyxxy', 'xxy')
    r2, b2, m2 = analyse('C_5 alone, ab (-2,-1)', 'yxx', 'x')
    allok = b1 == 0 and m1 == 0 and b2 == 0 and m2 == 0
    print('checks', 'PASSED' if allok else 'FAILED')
    if not r1['rho0(c)'] and not r1['rho0(c)^-1']:
        print('RESULT: rho0(c)^{+-1} is not conjugate into rho0(H_p0); hence no element of C_5, and no member of W_t,'
              ' is conjugate into H_p0')
        here = os.path.dirname(os.path.abspath(__file__))
        certificate('xxxyxxyxxy', 'xxy', os.path.join(here, '..', 'certificates', 'round44_twfam_hp0_fill.txt'))
