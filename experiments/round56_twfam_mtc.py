"""Round 56 twfam: a MODIFIED Todd-Coxeter enumeration (it records its deductions) over
        G = < a, b | a^P, b^2, R_1, ..., R_m >   (P = 5 or 7)
where each R_j is an ELEMENT of Gbar_P = <a> * <b> (a normal form, see round53_twfam_lib).  Cosets of the trivial subgroup
are enumerated (Felsch strategy).  Every coset c carries its defining element u_c of Gbar_P, and every table entry
c --x--> d carries a PROOF pi, a product of conjugates g R_j^{+-1} g^-1 (a tuple of (g, sign, j)), with
        u_c x = pi u_d          (an identity in Gbar_P).
Relators a^P and b^2 cost nothing (they hold in Gbar_P).  Deductions and coincidences combine proofs exactly as in
the proof of correctness of coset enumeration; dead cosets keep a gauge theta (u_dead = theta u_parent).
When the table is complete, tracing a word h in Gbar_P from coset 0 (u_0 = 1) that returns to coset 0 writes h EXACTLY as a
product of conjugates of the R_j^{+-1} (proof_of).  Spherical identities (proofs of 1) met on the way are kept: they
change the exponent sum of a proof without changing its value, which Theorem C's correction needs (sigma = 0).
Every proof returned is re-evaluated in Gbar_P (check_proof).
usage (module):  E = MTC([r], P=5); E.run(); pf = E.proof_of(h); assert E.check_proof(pf, h)
       python3 experiments/round56_twfam_mtc.py --selftest"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import gmul, ginv

INVC = (1, 0, 3, 2)          # columns: 0 = a, 1 = a^-1, 2 = b, 3 = b^-1 (= b)


def col_elem(x, P):
    return ([1], [P - 1], [0, 0], [0, 0])[x]


def word_of(g, P):
    """an alternating normal form g = [k0, k1, .., kn] -> list of columns (a^k as k a's or P-k a^-1's)"""
    out = []
    for i, k in enumerate(g):
        if i: out.append(2)
        k %= P
        if k <= P // 2: out += [0] * k
        else: out += [1] * (P - k)
    return out


def pmul(*ps):
    out = []
    for p in ps:
        for f in p:
            if out and out[-1][0] == f[0] and out[-1][2] == f[2] and out[-1][1] == -f[1]: out.pop()
            else: out.append(f)
    return tuple(out)


def pinv(p): return tuple((g, -s, j) for (g, s, j) in reversed(p))


def pconj(h, p, P):
    """h p h^-1 as a proof"""
    return tuple((tuple(gmul(h, g, P)), s, j) for (g, s, j) in p)


def gpow(g, n, P):
    out = [0]
    base = g if n >= 0 else ginv(g, P)
    for _ in range(abs(n)): out = gmul(out, base, P)
    return out


class MTC:
    def __init__(self, rels, P=5, maxcos=200000, extra_words=()):
        self.P = P
        self.rels = [tuple(r) for r in rels]
        self.maxcos = maxcos
        # relators as (column word, proof of u R u^-1 at the identity: list of (q, s, j) with R = q r_j^s q^-1)
        self.R = []
        for j, r in enumerate(self.rels):
            for s in (1, -1):
                g = list(r) if s == 1 else ginv(list(r), P)
                self.R.append((word_of(g, P), ((0,), s, j)))   # word of r_j^s itself, conjugator 1
        self.R.append(([0] * P, None))
        self.R.append(([2, 2], None))
        # rotations: for each relator word W and position i, the rotation W[i:] + W[:i] = W[:i]^-1 W W[:i];
        # at coset c its proof is the conjugate of (W's proof) by u_c W[:i]^-1
        self.rot = {x: [] for x in range(4)}
        for W, pf in self.R:
            L = len(W)
            pre = [0]
            for i in range(L):
                Wi = W[i:] + W[:i]
                self.rot[Wi[0]].append((Wi, pf, tuple(ginv(pre, P))))
                pre = gmul(pre, col_elem(W[i], P), P)
        self.tab = []; self.prf = []; self.u = []; self.parent = []; self.theta = []
        self.identities = []
        self.new_coset((0,))                                    # coset 0, u = 1
        self.ded = []

    # ---------------------------------------------------------------------------------------------------------------
    def new_coset(self, u):
        self.tab.append([-1, -1, -1, -1]); self.prf.append([None] * 4); self.u.append(tuple(u))
        self.parent.append(len(self.parent)); self.theta.append(())
        return len(self.tab) - 1

    def find(self, c):
        """(root, Theta) with u_c = Theta u_root"""
        path = []
        while self.parent[c] != c:
            path.append(c); c = self.parent[c]
        root = c
        acc = ()
        for v in reversed(path):           # v nearest the root first
            acc = pmul(self.theta[v], acc)
            self.parent[v] = root; self.theta[v] = acc
        return root

    def gauge(self, c):
        r = self.find(c)
        return r, (self.theta[c] if c != r else ())

    def entry(self, c, x):
        """(d, pi) with u_c x = pi u_d, d live (c must be live), or None"""
        d = self.tab[c][x]
        if d < 0: return None
        pi = self.prf[c][x]
        if self.parent[d] != d:
            d2, Th = self.gauge(d)
            pi = pmul(pi, Th)
            self.tab[c][x] = d2; self.prf[c][x] = pi
            d = d2
        return d, pi

    def set_entry(self, c, x, d, pi):
        self.tab[c][x] = d; self.prf[c][x] = pi
        self.tab[d][INVC[x]] = c; self.prf[d][INVC[x]] = pinv(pi)
        self.ded.append((c, x))

    # ---------------------------------------------------------------------------------------------------------------
    def coincidence(self, g1, g2, th):
        """u_g1 = th u_g2 (Holt's coincidence procedure with proofs): the larger root dies, its entries move to the
        smaller root; conflicting entries queue further coincidences; a coincidence of a coset with itself is a
        spherical identity (a proof of 1), kept in self.identities"""
        queue = [(g1, g2, th)]
        while queue:
            a1, a2, t = queue.pop()
            r1, T1 = self.gauge(a1); r2, T2 = self.gauge(a2)
            t = pmul(pinv(T1), t, T2)                    # u_r1 = t u_r2
            if r1 == r2:
                if t: self.identities.append(t)
                continue
            if r1 < r2:
                r1, r2 = r2, r1; t = pinv(t)            # u_r1 = t u_r2, r1 > r2: r1 dies
            beta, alpha = r1, r2
            rec = []
            for x in range(4):
                d = self.tab[beta][x]
                if d < 0: continue
                rec.append((x, d, self.prf[beta][x]))   # u_beta x = pi u_d (d possibly dead: normalised below)
                self.tab[beta][x] = -1
                if self.tab[d][INVC[x]] == beta and not (d == beta and INVC[x] == x):
                    self.tab[d][INVC[x]] = -1
            self.parent[beta] = alpha; self.theta[beta] = t
            for (x, d, pi) in rec:
                mu, Tm = self.gauge(beta)                # u_beta = Tm u_mu
                nu, Tn = self.gauge(d)                   # u_d = Tn u_nu
                psi = pmul(pinv(Tm), pi, Tn)             # u_mu x = psi u_nu
                e = self.entry(mu, x)
                if e is not None:
                    eps, rho = e                         # u_mu x = rho u_eps -> u_nu = psi^-1 rho u_eps
                    queue.append((nu, eps, pmul(pinv(psi), rho)))
                    continue
                e = self.entry(nu, INVC[x])
                if e is not None:
                    eps, rho = e                         # u_nu x^-1 = rho u_eps, u_nu x^-1 = psi^-1 u_mu
                    queue.append((eps, mu, pmul(pinv(rho), pinv(psi))))
                    continue
                self.set_entry(mu, x, nu, psi)

    # ---------------------------------------------------------------------------------------------------------------
    def scan(self, c, Wi, pf, pre):
        """scan the relator rotation Wi at live coset c (Felsch: fill one gap, or detect a coincidence)"""
        P = self.P
        if self.parent[c] != c: return
        RP = pconj(tuple(gmul(list(self.u[c]), list(pre), P)), (pf,), P) if pf is not None else ()
        L = len(Wi)
        f = c; i = 0; Pf = ()
        while i < L:
            e = self.entry(f, Wi[i])
            if e is None: break
            f, pi = e; Pf = pmul(Pf, pi); i += 1
        if i == L:
            if f != c: self.coincidence(f, c, pmul(pinv(Pf), RP))
            else:
                idt = pmul(pinv(Pf), RP)
                if idt: self.identities.append(idt)
            return
        b = c; j = L - 1; Pb = ()
        while j >= i:
            e = self.entry(b, INVC[Wi[j]])
            if e is None: break
            b2, pi2 = e                                   # u_b Wi[j]^-1 = pi2 u_b2 -> u_b2 Wi[j] = pi2^-1 u_b
            Pb = pmul(pinv(pi2), Pb); b = b2; j -= 1
        if j < i:
            x = pmul(pinv(Pf), RP, pinv(Pb))             # u_f = x u_b
            if f != b: self.coincidence(f, b, x)
            elif x: self.identities.append(x)
            return
        if j == i:
            x = pmul(pinv(Pf), RP, pinv(Pb))             # u_f Wi[i] = x u_b
            if self.tab[f][Wi[i]] < 0 and self.tab[b][INVC[Wi[i]]] < 0:
                self.set_entry(f, Wi[i], b, x)
            else:
                # one of the two slots got filled meanwhile (cannot happen in a clean Felsch step); rescan later
                self.ded.append((f, Wi[i]) if self.tab[f][Wi[i]] >= 0 else (b, INVC[Wi[i]]))

    def process(self):
        while self.ded:
            c, x = self.ded.pop()
            if self.parent[c] != c: c = self.find(c)
            e = self.entry(c, x)
            if e is None: continue
            d, _ = e
            for (Wi, pf, pre) in self.rot[x]:
                if self.parent[c] != c: break
                self.scan(c, Wi, pf, pre)
            if self.parent[d] == d:
                for (Wi, pf, pre) in self.rot[INVC[x]]:
                    if self.parent[d] != d: break
                    self.scan(d, Wi, pf, pre)

    def run(self, verbose=False):
        P = self.P
        # scan all relators at coset 0 first
        for x in range(4):
            for (Wi, pf, pre) in self.rot[x]:
                self.scan(0, Wi, pf, pre)
        self.process()
        c = 0
        while True:
            while c < len(self.tab) and (self.parent[c] != c or all(self.tab[c][x] >= 0 for x in range(4))):
                c += 1
            if c >= len(self.tab): break
            x = next(x for x in range(4) if self.tab[c][x] < 0)
            if len(self.tab) >= self.maxcos: raise RuntimeError('coset limit')
            d = self.new_coset(gmul(list(self.u[c]), col_elem(x, P), P))
            self.set_entry(c, x, d, ())
            self.process()
            # a coset killed while c was being filled: restart the search at the first live coset
            if self.parent[c] != c: c = 0
        # final consistency pass: every relator closes at every live coset (lookahead); repeat until stable
        for rnd in range(5):
            changed = False
            for c in self.live():
                for x in range(4):
                    for (Wi, pf, pre) in self.rot[x]:
                        n0 = len(self.identities); nl = len(self.live())
                        self.scan(c, Wi, pf, pre)
                        self.process()
                        if len(self.live()) != nl: changed = True
            if not changed: break
        if verbose:
            print(f'  MTC: {len(self.tab)} cosets defined, {len(self.live())} live, {len(self.identities)} identities', flush=True)
        return len(self.live())

    def live(self): return [c for c in range(len(self.tab)) if self.parent[c] == c]

    # ---------------------------------------------------------------------------------------------------------------
    def trace(self, h):
        """trace the normal form h from coset 0: (end coset, proof) with u_0 h = proof u_end"""
        c = 0; pf = ()
        for x in word_of(list(h), self.P):
            c, pi = self.entry(c, x); pf = pmul(pf, pi)
        return c, pf

    def proof_of(self, h):
        c, pf = self.trace(h)
        return pf if c == 0 else None

    def evaluate(self, pf):
        P = self.P
        out = [0]
        for (g, s, j) in pf:
            out = gmul(out, gmul(gmul(list(g), gpow(list(self.rels[j]), s, P), P), ginv(list(g), P), P), P)
        return out

    def check_proof(self, pf, h):
        return self.evaluate(pf) == [k % self.P for k in h]

    def check_table(self):
        """every live entry's proof evaluates to u_c x u_d^-1"""
        P = self.P; bad = 0
        for c in self.live():
            for x in range(4):
                d, pi = self.entry(c, x)
                want = gmul(gmul(list(self.u[c]), col_elem(x, P), P), ginv(list(self.u[d]), P), P)
                if self.evaluate(pi) != want: bad += 1
        return bad


def sigma(pf, j=0): return sum(s for (g, s, jj) in pf if jj == j)


def plen(pf): return len(pf), sum(len(g) for (g, s, j) in pf)


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        import random
        random.seed(1)
        P = 5
        # D10 controls: <a, b | a^5, b^2, (ab)^2>;  trivial: <a, b | a^5, b^2, b a>;  Z/10 ... and survivor 2's r
        tests = [([[1, 1, 0]], 10), ([[1, 0]], 1), ([[1, 1, 1, 0]], 60), ([[1, 2, 2, 0]], None)]
        for rels, order in tests:
            E = MTC(rels, P); n = E.run()
            bad = E.check_table()
            print('rels', rels, 'cosets live', n, 'expected', order, 'bad entries', bad, 'identities', len(E.identities))
            for idt in E.identities[:50]:
                assert E.evaluate(idt) == [0], 'identity does not evaluate to 1'
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from round53_twfam_lib import image
        r = image('XXXYXXXYXXYXXYXXYXXYXXY', 'rho5phi')
        E = MTC([r], P)
        E.maxcos = min(E.maxcos, 50000)
        try:
            n = E.run(verbose=True)
        except RuntimeError as e:      # the documented negative result of Round 56 (research/round-56-twfam.md, item 4)
            print('survivor 2 side 2 (<a, b | a^5, b^2, r>, order 10):', e, 'at', E.maxcos, 'cosets -- the enumeration does not finish')
            sys.exit(0)
        print('survivor 2 side 2: live cosets', n, 'bad entries', E.check_table())
        for h in ([1, 1, 0], [1, 1, 1], [0, 1, 0, 4]):
            pf = E.proof_of(h)
            print('  h =', h, 'proof' if pf is not None else 'not in H', (plen(pf), sigma(pf)) if pf is not None else '',
                  E.check_proof(pf, h) if pf is not None else '')
