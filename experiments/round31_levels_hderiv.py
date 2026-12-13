#!/usr/bin/env python3
"""Round 31 (levels): derivations of c = 1 in a CYCLIC flip cokernel M_m = <x,y | W c, c^m>.

Proof-producing coset enumeration of H = <d> (d with det[ev c; ev d] = +-1) in M_m, HLT style with
Holt-type coincidence processing (structure of round30_levels_deriv.ProofTC), in which every table
entry a --g--> b carries an element  rep(a) g rep(b)^-1 = d^k * n,  n a derivation (list of atoms
(h, j, e) = h r_j^e h^-1) over the relators r_0 = red(W c), r_1 = c^m.  When the enumeration closes
with index 1, walking c around the single coset gives c = d^K * n in F2; abelianizing forces K = 0
(ev(n) is a multiple of ev(c), and (ev c, ev d) is a basis), so c = n: an explicit derivation.
The derivation is re-verified by free reduction (verify) before it is written.
Usage: python3 -B round31_levels_hderiv.py W c m OUT.json [MAXCOS] [LOOKAHEAD_EVERY]
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import red, inv, INV, GENS, verify, d_inv, d_simplify, expand_fast


def dpow(d, k):
    return red(d * k) if k >= 0 else red(inv(d) * (-k))


class HD:
    """d^k * prod(atoms)"""
    __slots__ = ('k', 'a')

    def __init__(self, k=0, a=None):
        self.k = k; self.a = a if a is not None else []


def hmul(D, E1, E2):
    if E2.k == 0:
        return HD(E1.k, d_simplify(E1.a + E2.a))
    h = dpow(D, -E2.k)
    return HD(E1.k + E2.k, d_simplify([(red(h + g), j, e) for (g, j, e) in E1.a] + E2.a))


def hinv(D, E):
    h = dpow(D, E.k)
    return HD(-E.k, [(red(h + g), j, e) for (g, j, e) in d_inv(E.a)])


class HProofTC:
    def __init__(self, rels, d, maxcos=200000):
        self.rels = [red(r) for r in rels]
        self.D = d
        self.T = [dict()]; self.P = [dict()]; self.rep = ['']; self.alive = [True]; self.fwd = [None]
        self.maxcos = maxcos

    def m(self, *E):
        r = E[0]
        for e in E[1:]:
            r = hmul(self.D, r, e)
        return r

    def i(self, E):
        return hinv(self.D, E)

    def new(self, a, g):
        b = len(self.T)
        if b >= self.maxcos:
            raise RuntimeError('too many cosets')
        self.T.append(dict()); self.P.append(dict()); self.rep.append(red(self.rep[a] + g))
        self.alive.append(True); self.fwd.append(None)
        self.T[a][g] = b; self.P[a][g] = HD()
        self.T[b][INV[g]] = a; self.P[b][INV[g]] = HD()
        return b

    def find(self, a):
        d = HD()
        while not self.alive[a]:
            t, dd = self.fwd[a]
            d = self.m(d, dd)
            a = t
        return a, d

    def set_entry(self, a, g, b, d):
        self.T[a][g] = b; self.P[a][g] = d
        self.T[b][INV[g]] = a; self.P[b][INV[g]] = self.i(d)

    def coincidence(self, a, b, d):
        q = [(a, b, d)]
        while q:
            a, b, d = q.pop()
            a, da = self.find(a)
            b, db = self.find(b)
            if a == b:
                continue
            d = self.m(self.i(da), d, db)
            if a < b:
                a, b, d = b, a, self.i(d)
            self.alive[a] = False
            self.fwd[a] = (b, d)
            for g, c in list(self.T[a].items()):
                if g not in self.T[a]:
                    continue
                pd = self.P[a][g]
                if self.T[c].get(INV[g]) == a:
                    del self.T[c][INV[g]]; del self.P[c][INV[g]]
                del self.T[a][g]; del self.P[a][g]
                c2, dc = self.find(c)
                nd = self.m(self.i(d), pd, dc)
                if g in self.T[b]:
                    e = self.T[b][g]
                    q.append((e, c2, self.m(self.i(self.P[b][g]), nd)))
                elif INV[g] in self.T[c2]:
                    e = self.T[c2][INV[g]]
                    q.append((b, e, self.m(nd, self.P[c2][INV[g]])))
                else:
                    self.set_entry(b, g, c2, nd)

    def scan_word(self, a, r, atom, define):
        """scan a closed word r at coset a whose value rep(a) r rep(a)^-1 is `atom` (an HD)"""
        while True:
            if not self.alive[a]:
                return
            f, df, i = a, HD(), 0
            while i < len(r) and r[i] in self.T[f]:
                df = self.m(df, self.P[f][r[i]]); f = self.T[f][r[i]]; i += 1
            if i == len(r):
                if f != a:
                    self.coincidence(a, f, self.m(self.i(atom), df))
                return
            b, db, k = a, HD(), len(r)
            while k > i and INV[r[k - 1]] in self.T[b]:
                bb = self.T[b][INV[r[k - 1]]]
                db = self.m(self.i(self.P[b][INV[r[k - 1]]]), db)
                b = bb; k -= 1
            if k == i:
                self.coincidence(f, b, self.m(self.i(df), atom, self.i(db)))
                return
            if k == i + 1:
                self.set_entry(f, r[i], b, self.m(self.i(df), atom, self.i(db)))
                return
            if not define:
                return
            self.new(f, r[i])

    def lookahead(self):
        n0 = sum(self.alive)
        if self.alive[0]:
            self.scan_word(0, self.D, HD(1, []), False)
        for a in range(len(self.T)):
            if self.alive[a]:
                for j in range(len(self.rels)):
                    self.scan_word(a, self.rels[j], HD(0, [(self.rep[a], j, 1)]), False)
        return n0 - sum(self.alive)

    def run(self, look=2000):
        # subgroup generator d at coset 0: rep(0) d rep(0)^-1 = d = d^1 * ()
        self.scan_word(0, self.D, HD(1, []), True)
        a = 0
        nextlook = look
        while a < len(self.T):
            if look and len(self.T) > nextlook:
                self.lookahead()
                nextlook = len(self.T) + look
            if self.alive[a]:
                for j in range(len(self.rels)):
                    self.scan_word(a, self.rels[j], HD(0, [(self.rep[a], j, 1)]), True)
                    if not self.alive[a]:
                        break
                if self.alive[a]:
                    for g in GENS:
                        if g not in self.T[a]:
                            self.new(a, g)
            a += 1
        changed = True
        while changed:
            n0 = sum(self.alive)
            if self.alive[0]:
                self.scan_word(0, self.D, HD(1, []), False)
            for a in range(len(self.T)):
                if self.alive[a]:
                    for j in range(len(self.rels)):
                        self.scan_word(a, self.rels[j], HD(0, [(self.rep[a], j, 1)]), False)
            changed = (sum(self.alive) != n0)
        return sum(self.alive)

    def derive(self, w):
        a, d = 0, HD()
        for ch in w:
            d = self.m(d, self.P[a][ch]); a = self.T[a][ch]
        if a != 0:
            raise ValueError('word does not fix the subgroup coset')
        return d


class FelschHTC(HProofTC):
    """Felsch strategy (define the first undefined entry, then process all deductions) with the same
    derivation bookkeeping as HProofTC; usually defines far fewer cosets, so derivations stay small."""

    def __init__(self, rels, d, maxcos=200000):
        super().__init__(rels, d, maxcos)
        self.ded = []
        # relator cycles: (word, j, e, prefix) with word = rotation of r_j^e starting at position k
        self.cycles = {g: [] for g in GENS}
        for j, r in enumerate(self.rels):
            for e, rr in ((1, r), (-1, inv(r))):
                for k in range(len(rr)):
                    self.cycles[rr[k]].append((rr[k:] + rr[:k], j, e, rr[:k]))

    def new(self, a, g):
        b = super().new(a, g)
        self.ded.append((a, g))
        return b

    def set_entry(self, a, g, b, d):
        super().set_entry(a, g, b, d)
        self.ded.append((a, g))

    def process(self):
        while self.ded:
            a, g = self.ded.pop()
            if not self.alive[a]:
                continue
            if self.alive[0]:
                self.scan_word(0, self.D, HD(1, []), False)
            for (w, j, e, pre) in self.cycles[g]:
                if not self.alive[a]:
                    break
                self.scan_word(a, w, HD(0, [(red(self.rep[a] + inv(pre)), j, e)]), False)

    def run(self, look=0):
        self.scan_word(0, self.D, HD(1, []), True)
        self.process()
        while True:
            nxt = None
            for a in range(len(self.T)):
                if self.alive[a]:
                    for g in GENS:
                        if g not in self.T[a]:
                            nxt = (a, g); break
                    if nxt:
                        break
            if nxt is None:
                break
            self.new(*nxt)
            self.process()
        # final check: every relator at every live coset closes
        for a in range(len(self.T)):
            if self.alive[a]:
                for j in range(len(self.rels)):
                    self.scan_word(a, self.rels[j], HD(0, [(self.rep[a], j, 1)]), False)
        self.process()
        return sum(self.alive)


def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def pick_d(c):
    a, b = ev(c)
    for d in ('x', 'y', 'xy', 'xY', 'xxy', 'xyy'):
        e = ev(d)
        if abs(a * e[1] - b * e[0]) == 1:
            return d


def main():
    W, c, m, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    maxc = int(sys.argv[5]) if len(sys.argv) > 5 else 200000
    d = pick_d(c)
    rels = [red(W + c), red(c * m)]
    look = int(sys.argv[6]) if len(sys.argv) > 6 else 2000
    tc = (FelschHTC if os.environ.get('STRATEGY', 'felsch') == 'felsch' else HProofTC)(rels, d, maxc)
    idx = tc.run(look)
    print('index of <%s> in M_%d: %d (cosets defined %d)' % (d, m, idx, len(tc.T)), flush=True)
    if idx != 1:
        sys.exit(1)
    # every entry must verify
    bad = 0
    for a in range(len(tc.T)):
        if tc.alive[a]:
            for g in GENS:
                b = tc.T[a][g]; E = tc.P[a][g]
                if red(dpow(d, E.k) + expand_fast(E.a, rels)) != red(tc.rep[a] + g + inv(tc.rep[b])):
                    bad += 1
    E = tc.derive(c)
    assert E.k == 0, E.k
    atoms = d_simplify(E.a)
    ok = verify(c, atoms, rels)
    tot = sum(2 * len(g) + len(rels[j]) for g, j, _ in atoms)
    print('entries failing verification:', bad, '| derivation of c: atoms', len(atoms), 'unreduced length', tot, 'verify', ok)
    assert ok and bad == 0
    cert = {'format': 'round30-derivation-v1', 'orbit': os.environ.get('ORBIT', '?'), 'W': W, 'c': c, 'm': m, 'relators': rels,
            'claim': 'c = prod_i g_i * r_{j_i}^{e_i} * g_i^-1 in F2; hence c = 1 in M_m = <x,y | W c, c^m> (M_m cyclic)',
            'conventions': 'letters x,y; X = x^-1, Y = y^-1; atom [g, j, e] means g r_j^e g^-1',
            'method': 'proof-producing coset enumeration of <%s> (index 1), experiments/round31_levels_hderiv.py' % d,
            'atoms': [[g, j, e] for (g, j, e) in atoms]}
    json.dump(cert, open(out, 'w'), indent=0)


if __name__ == '__main__':
    main()
