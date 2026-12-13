#!/usr/bin/env python3
"""Round 30 (levels): derivations ("proof terms") in finitely presented groups on two generators.

A *derivation* of a word w over relators r_0..r_{k-1} is a list of atoms (g, j, e) with
    w  =  prod_i  g_i r_{j_i}^{e_i} g_i^{-1}      (exact identity in the free group F2).
Letters: x, X = x^-1, y, Y = y^-1.

Contents
  * free reduction, expansion and verification of derivations (verify());
  * Elt: elements v * n with n in N given by a derivation (error tracking under substitution);
  * a proof-producing Todd-Coxeter (HLT + Holt coincidences) for the trivial subgroup of a finite
    group: every table entry a --g--> b carries a derivation of rep(a) g rep(b)^-1.
"""
import sys, json

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
GENS = ['x', 'X', 'y', 'Y']


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def relw(rels, j, e):
    return rels[j] if e > 0 else inv(rels[j])


def expand(atoms, rels):
    return red(''.join(g + relw(rels, j, e) + inv(g) for (g, j, e) in atoms))


def expand_fast(atoms, rels):
    out = []
    for (g, j, e) in atoms:
        for ch in g + relw(rels, j, e) + inv(g):
            if out and out[-1] == INV[ch]:
                out.pop()
            else:
                out.append(ch)
    return ''.join(out)


def verify(word, atoms, rels):
    return expand_fast(atoms, rels) == red(word)


def d_inv(atoms):
    return [(g, j, -e) for (g, j, e) in reversed(atoms)]


def d_conj(h, atoms):
    """h * (prod atoms) * h^-1"""
    return [(red(h + g), j, e) for (g, j, e) in atoms]


def d_simplify(atoms):
    """cancel adjacent inverse atoms (same reduced conjugator, same relator, opposite sign)"""
    out = []
    for a in atoms:
        if out and out[-1][0] == a[0] and out[-1][1] == a[1] and out[-1][2] == -a[2]:
            out.pop()
        else:
            out.append(a)
    return out


class Elt:
    """the F2 element  v * expand(n)"""
    def __init__(self, v, n=None):
        self.v = red(v)
        self.n = list(n or [])

    def __mul__(self, o):
        # (v1 n1)(v2 n2) = v1 v2 (v2^-1 n1 v2) n2
        return Elt(self.v + o.v, d_simplify(d_conj(inv(o.v), self.n) + o.n))

    def inverse(self):
        # (v n)^-1 = v^-1 (v n^-1 v^-1)
        return Elt(inv(self.v), d_conj(self.v, d_inv(self.n)))

    def lmul_N(self, m):
        """m * (v n) = v (v^-1 m v) n, for m a derivation"""
        return Elt(self.v, d_simplify(d_conj(inv(self.v), m) + self.n))

    def value(self, rels):
        return red(self.v + expand_fast(self.n, rels))


def comm(a, b):
    return a * b * a.inverse() * b.inverse()


def substitute(atoms, sigma, sigma_rel_derivs):
    """Apply the homomorphism sigma: {x->sigma['x'], y->sigma['y']} to a derivation over relators
    rho_j, given derivations sigma_rel_derivs[j] of sigma(rho_j) over the target relators."""
    def sw(w):
        return red(''.join(sigma[c] if c in 'xy' else inv(sigma[INV[c]]) for c in w))
    out = []
    for (g, j, e) in atoms:
        d = sigma_rel_derivs[j] if e > 0 else d_inv(sigma_rel_derivs[j])
        out += d_conj(sw(g), d)
    return d_simplify(out)


def sub_word(w, sigma):
    return red(''.join(sigma[c] if c in 'xy' else inv(sigma[INV[c]]) for c in w))


# ---------------------------------------------------------------- proof-producing Todd-Coxeter
class ProofTC:
    """Coset enumeration of the trivial subgroup of <x,y | rels>, HLT style, with derivations.
    P[(a,g)] is a derivation of rep(a) g rep(b)^-1 where b = T[a][g]."""

    def __init__(self, rels, maxcos=200000):
        self.rels = [red(r) for r in rels]
        self.T = [dict()]
        self.P = [dict()]
        self.rep = ['']
        self.alive = [True]
        self.fwd = [None]            # forwarding for dead cosets: (target, derivation of rep(dead) rep(target)^-1)
        self.maxcos = maxcos
        self.queue = []

    def new(self, a, g):
        b = len(self.T)
        if b >= self.maxcos:
            raise RuntimeError('too many cosets')
        self.T.append(dict()); self.P.append(dict()); self.rep.append(red(self.rep[a] + g))
        self.alive.append(True); self.fwd.append(None)
        self.T[a][g] = b; self.P[a][g] = []
        self.T[b][INV[g]] = a; self.P[b][INV[g]] = []
        return b

    def find(self, a):
        """live coset c and derivation of rep(a) rep(c)^-1"""
        d = []
        while not self.alive[a]:
            t, dd = self.fwd[a]
            d = d + dd          # rep(a) rep(t)^-1 = dd ; accumulate rep(a0) rep(t)^-1
            a = t
        return a, d

    def set_entry(self, a, g, b, d):
        """record a --g--> b with derivation d of rep(a) g rep(b)^-1 (a, b alive, entries free)"""
        self.T[a][g] = b; self.P[a][g] = d
        self.T[b][INV[g]] = a; self.P[b][INV[g]] = d_inv(d)

    def coincidence(self, a, b, d):
        """a ~ b with d a derivation of rep(a) rep(b)^-1 (a, b alive)"""
        q = [(a, b, d)]
        while q:
            a, b, d = q.pop()
            a, da = self.find(a)
            b, db = self.find(b)
            if a == b:
                continue
            # rep(a') rep(b')^-1 = (rep(a) rep(a')^-1)^-1 rep(a) rep(b)^-1 (rep(b) rep(b')^-1)
            d = d_simplify(d_inv(da) + d + db)
            if a < b:
                a, b, d = b, a, d_inv(d)
            # kill a (larger), forward to b: need rep(a) rep(b)^-1 = d
            self.alive[a] = False
            self.fwd[a] = (b, d)
            for g, c in list(self.T[a].items()):
                pd = self.P[a][g]
                # remove inverse entry at c
                if c != a or True:
                    if self.T[c].get(INV[g]) == a:
                        del self.T[c][INV[g]]; del self.P[c][INV[g]]
                del self.T[a][g]; del self.P[a][g]
                c2, dc = self.find(c)
                # rep(b) g rep(c2)^-1 = (rep(a) rep(b)^-1)^-1 * rep(a) g rep(c)^-1 * rep(c) rep(c2)^-1
                nd = d_simplify(d_inv(d) + pd + dc)
                if g in self.T[b]:
                    e = self.T[b][g]
                    # rep(e) rep(c2)^-1 = (rep(b) g rep(e)^-1)^-1 * rep(b) g rep(c2)^-1
                    q.append((e, c2, d_simplify(d_inv(self.P[b][g]) + nd)))
                elif INV[g] in self.T[c2]:
                    e = self.T[c2][INV[g]]
                    # c2 --g^-1--> e : rep(c2) g^-1 rep(e)^-1 = P ; so rep(e) g rep(c2)^-1 = P^-1
                    # coincidence e ~ b : rep(b) rep(e)^-1 = nd * (rep(e) g rep(c2)^-1)^-1 = nd * P
                    q.append((b, e, d_simplify(nd + self.P[c2][INV[g]])))
                else:
                    self.set_entry(b, g, c2, nd)

    def scan(self, a, j, define):
        """scan relator j at live coset a; deduce or (if define) fill gaps by new cosets"""
        r = self.rels[j]
        atom = [(self.rep[a], j, 1)]
        while True:
            if not self.alive[a]:
                return
            f, df, i = a, [], 0
            while i < len(r) and r[i] in self.T[f]:
                df = df + self.P[f][r[i]]; f = self.T[f][r[i]]; i += 1
            if i == len(r):
                if f != a:
                    # rep(a) rep(f)^-1 = atom^-1 * df
                    self.coincidence(a, f, d_simplify(d_inv(atom) + df))
                return
            b, db, k = a, [], len(r)
            while k > i and INV[r[k - 1]] in self.T[b]:
                bb = self.T[b][INV[r[k - 1]]]
                db = d_inv(self.P[b][INV[r[k - 1]]]) + db
                b = bb; k -= 1
            if k == i:
                # rep(f) rep(b)^-1 = df^-1 atom db^-1
                self.coincidence(f, b, d_simplify(d_inv(df) + atom + d_inv(db)))
                return
            if k == i + 1:
                # deduction f --r[i]--> b : rep(f) r[i] rep(b)^-1 = df^-1 atom db^-1
                self.set_entry(f, r[i], b, d_simplify(d_inv(df) + atom + d_inv(db)))
                return
            if not define:
                return
            self.new(f, r[i])

    def run(self):
        a = 0
        while a < len(self.T):
            if self.alive[a]:
                for j in range(len(self.rels)):
                    self.scan(a, j, True)
                    if not self.alive[a]:
                        break
                if self.alive[a]:
                    for g in GENS:
                        if g not in self.T[a]:
                            self.new(a, g)
            a += 1
        # final consistency pass (deductions only) until stable
        changed = True
        while changed:
            changed = False
            n0 = sum(self.alive)
            for a in range(len(self.T)):
                if self.alive[a]:
                    for j in range(len(self.rels)):
                        self.scan(a, j, False)
            changed = (sum(self.alive) != n0)
        return sum(self.alive)

    def derive(self, w):
        """derivation of the word w (must be trivial in the group)"""
        a, d = 0, []
        for ch in w:
            d = d + self.P[a][ch]; a = self.T[a][ch]
        if a != 0:
            raise ValueError('word is not trivial')
        return d_simplify(d)


if __name__ == '__main__':
    # self-test on small groups
    for rels, n in [(['xxx', 'yy', 'xyxy'], 6), (['xx', 'yyy', 'xyxyxy'], 12), (['xx', 'yyy', 'xyxyxyxyxy'], 60)]:
        tc = ProofTC(rels)
        k = tc.run()
        ok = True
        for a in range(len(tc.T)):
            if tc.alive[a]:
                for g in GENS:
                    b = tc.T[a][g]
                    if not verify(tc.rep[a] + g + inv(tc.rep[b]), tc.P[a][g], tc.rels):
                        ok = False
        print(rels, 'order', k, 'expected', n, 'all entry derivations verify:', ok)
