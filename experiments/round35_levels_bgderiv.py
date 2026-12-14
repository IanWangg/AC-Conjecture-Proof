#!/usr/bin/env python3
"""Round 35 (levels): explicit derivations for the level-3 closure of the L24_53 tower (coordinate route).

Round 34 (research/round-34-levels.md, Theorem 4.1) proved <x, y | u', R^3> cyclic (u' = XYxYXyxyy, R = L24_53)
modulo two computed facts.  This script turns both into explicit products of conjugates (derivations) that the
Lean checker `ACResearch.Round30.LevelsDeriv.foldA` verifies by `decide`:

  (1) p^2 q p^-2 q^-2         = prod g_i u'^{e_i} g_i^-1      (p = XXyxYXYxx, q = Y)
  (2) w R w^-1 (p^-1 q)^-1    = prod g_i u'^{e_i} g_i^-1      (w = YXYx)
  (3) q^7 = prod g_i r_{j_i}^{e_i} g_i^-1 in F(p, q) over r_0 = p^2 q p^-2 q^-2, r_1 = (q^-1 p)^3   (H_3 law)

(1), (2): a Britton reduction in BG = <a, t | b a b^-1 a^-2>, b = t a t^-1 (HNN extension of BS(1,2) = <a, b> with
stable letter t), that records every non-free step.  Tokens a, A, b, B, t, T (b = taT, B = tAT as words).  Inside
a BS(1,2) segment the rules  ba -> aab, bA -> AAb, aB -> Baa, AB -> BAA, aab -> ba, AAb -> bA  are each one
conjugate of the relator r = taTatATAA (= b a b^-1 a^-2); the t-pinches t a^k T -> b^k and T b^k t -> a^k are free
identities.  The renaming sigma: a = x -> Y, t = y -> X carries r (written yxYxyXYXX in x = a, y = t) to u' exactly.
(3): the proof-producing Todd-Coxeter of Round 30 (experiments/round30_levels_deriv.py, ProofTC).

Every derivation is verified here by free expansion (expand == reduced target); the Lean file re-checks them.
Usage: python3 -B experiments/round35_levels_bgderiv.py [--lean OUT.lean] [--json OUT.json]
"""
import os, sys, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import ProofTC, verify as verify_xy

INVL = {'a': 'A', 'A': 'a', 't': 'T', 'T': 't', 'b': 'B', 'B': 'b'}
EXP = {'a': 'a', 'A': 'A', 't': 't', 'T': 'T', 'b': 'taT', 'B': 'tAT'}


def red(w):
    o = []
    for c in w:
        if o and o[-1] == INVL[c]:
            o.pop()
        else:
            o.append(c)
    return ''.join(o)


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def expand(tokens):
    return ''.join(EXP[c] for c in tokens)


RREL = 'taTatATAA'          # b a b^-1 a^-2 in letters a, t


def as_conj(w):
    """w (reduced, a,t letters) = g r^e g^-1 ; return (g, e)"""
    w = red(w)
    h = ''
    while len(w) >= 2 and w[0] == INVL[w[-1]]:
        h += w[0]; w = w[1:-1]
    for e, r in ((1, RREL), (-1, inv(RREL))):
        for i in range(len(r)):
            if r[i:] + r[:i] == w:              # w = s1^-1 r s1 with s1 = r[:i]
                return red(h + inv(r[:i])), e
    raise ValueError('not a conjugate of r^{+-1}: ' + w)


RULES = [('ba', 'aab'), ('bA', 'AAb'), ('aB', 'Baa'), ('AB', 'BAA'), ('aab', 'ba'), ('AAb', 'bA')]
RULE_ATOM = {(u, v): as_conj(expand(u) + inv(expand(v))) for (u, v) in RULES}


# affine model of BS(1,2): (n, q) = z -> 2^n z + q ; a = (0,1), b = (1,0)
def amul(g, h):
    return (g[0] + h[0], Fr(2) ** g[0] * h[1] + g[1])


AVAL = {'a': (0, Fr(1)), 'A': (0, Fr(-1)), 'b': (1, Fr(0)), 'B': (-1, Fr(0))}


def aval(seg):
    v = (0, Fr(0))
    for c in seg:
        v = amul(v, AVAL[c])
    return v


class State:
    def __init__(self, word_at):
        self.tok = list(word_at)
        self.atoms = []          # (conjugator in a,t letters, sign)

    def freered(self):
        o = []
        for c in self.tok:
            if o and o[-1] == INVL[c]:
                o.pop()
            else:
                o.append(c)
        self.tok = o

    def apply(self, i, u, v):
        assert ''.join(self.tok[i:i + len(u)]) == u
        g, e = RULE_ATOM[(u, v)]
        self.atoms.append((red(expand(self.tok[:i]) + g), e))
        self.tok[i:i + len(u)] = list(v)

    def normalize(self, lo, hi):
        """normalize tokens[lo:hi] (no t/T inside) to B^m a^k b^n; returns new hi"""
        while True:
            # free reduction inside the segment
            seg = self.tok[lo:hi]
            o = []
            for c in seg:
                if o and o[-1] == INVL[c]:
                    o.pop()
                else:
                    o.append(c)
            if len(o) != len(seg):
                self.tok[lo:hi] = o; hi = lo + len(o); continue
            done = True
            for i in range(lo, hi - 1):
                pair = self.tok[i] + self.tok[i + 1]
                if pair in ('ba', 'bA', 'aB', 'AB'):
                    v = dict(RULES)[pair]
                    self.apply(i, pair, v); hi += 1; done = False
                    break
            if done:
                return hi

    def pinch_down(self, lo, hi):
        """segment B^m a^k b^n with m, n > 0, k even: B a^(2j) b -> a^j (repeat); returns new hi"""
        while True:
            seg = ''.join(self.tok[lo:hi])
            m = len(seg) - len(seg.lstrip('B'))
            n = len(seg) - len(seg.rstrip('b'))
            mid = seg[m:len(seg) - n]
            if m == 0 or n == 0 or len(mid) % 2 == 1:
                return hi
            assert set(mid) <= {'a'} or set(mid) <= {'A'}
            # move one b leftwards through the a-block: a a b -> b a  (len(mid)/2 times)
            pos = lo + m + len(mid)              # index of the first b
            while pos > lo + m:
                pair3 = ''.join(self.tok[pos - 2:pos + 1])
                self.apply(pos - 2, pair3, dict(RULES)[pair3])
                pos -= 2
            # now ... B b ... adjacent at lo+m-1, lo+m : cancel freely
            assert self.tok[lo + m - 1] == 'B' and self.tok[lo + m] == 'b'
            del self.tok[lo + m - 1:lo + m + 1]
            hi = lo                              # recompute the end of the segment
            while hi < len(self.tok) and self.tok[hi] not in 'tT':
                hi += 1

    def reduce_all(self):
        while True:
            self.freered()
            ts = [i for i, c in enumerate(self.tok) if c in 'tT']
            if not ts:
                break
            found = False
            for i0, i1 in zip(ts, ts[1:]):
                c0, c1 = self.tok[i0], self.tok[i1]
                if c0 == INVL[c1]:
                    v = aval(self.tok[i0 + 1:i1])
                    if (c0 == 't' and v[0] == 0 and v[1].denominator == 1) or (c0 == 'T' and v[1] == 0):
                        lo = i0 + 1
                        hi = self.normalize(lo, i1)
                        hi = self.pinch_down(lo, hi)
                        seg = ''.join(self.tok[lo:hi])
                        if c0 == 't':
                            assert set(seg) <= {'a'} or set(seg) <= {'A'}, seg
                            new = seg.replace('a', 'b').replace('A', 'B')
                        else:
                            assert set(seg) <= {'b'} or set(seg) <= {'B'}, seg
                            new = seg.replace('b', 'a').replace('B', 'A')
                        assert self.tok[lo - 1] == c0 and self.tok[hi] == c1
                        self.tok[lo - 1:hi + 1] = list(new)       # free identity t a^k T = b^k, T b^k t = a^k
                        found = True
                        break
            if not found:
                raise ValueError('no pinch: word is not trivial in BG')
        hi = self.normalize(0, len(self.tok))
        hi = self.pinch_down(0, hi)
        self.freered()
        if self.tok:
            raise ValueError('not trivial in BS(1,2): ' + ''.join(self.tok))


def derive_bg(word_at):
    st = State(word_at)
    st.reduce_all()
    return st.atoms


def check_at(word_at, atoms):
    out = []
    for g, e in atoms:
        for c in g + (RREL if e > 0 else inv(RREL)) + inv(g):
            if out and out[-1] == INVL[c]:
                out.pop()
            else:
                out.append(c)
    return ''.join(out) == red(word_at)


SIGMA = {'a': 'Y', 'A': 'y', 't': 'X', 'T': 'x'}      # a = x -> Y, t = y -> X  (in the a,t alphabet)
INVX = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def sig(w):
    return ''.join(SIGMA[c] for c in w)


def redx(w):
    o = []
    for c in w:
        if o and o[-1] == INVX[c]:
            o.pop()
        else:
            o.append(c)
    return ''.join(o)


def invx(w):
    return ''.join(INVX[c] for c in reversed(w))


U1 = 'XYxYXyxyy'                      # u'
V1 = 'XYxxyXXYXyxy'                   # v'
R = 'XXYxyXyxYxyXYYXyxyXYxyxY'       # L24_53
P = 'XXyxYXYxx'
Q = 'Y'
W = 'YXYx'
TOSIG = {'Y': 'a', 'y': 'A', 'X': 't', 'x': 'T'}     # inverse renaming x-letters -> a,t letters


def unsig(w):
    return ''.join(TOSIG[c] for c in w)


def main():
    assert sig(RREL) == U1, sig(RREL)
    word1 = P + P + Q + invx(P) + invx(P) + invx(Q) + invx(Q)
    word2 = W + R + invx(W) + invx(invx(P) + Q)
    out = {}
    for name, wx in (('fact1', word1), ('fact2', word2)):
        wat = unsig(wx)
        atoms = derive_bg(wat)
        assert check_at(wat, atoms)
        dx = [(sig(g), 0, e) for (g, e) in atoms]           # over relator list [u', <empty>]
        ok = verify_xy(wx, dx, [U1, ''])
        print(name, 'word', wx, 'atoms', len(dx), 'max conj', max(len(g) for g, _, _ in dx),
              'total conj', sum(len(g) for g, _, _ in dx), 'verified (free expansion):', ok)
        assert ok
        out[name] = {'word': wx, 'relators': [U1], 'atoms': [[g, j, e] for (g, j, e) in dx]}
    # (3) H_3: q^7 over r0 = p^2 q p^-2 q^-2, r1 = (q^-1 p)^3 in letters x = p, y = q
    rels = ['xxyXXYY', 'YxYxYx']
    tc = ProofTC(rels)
    order = tc.run()
    d7 = tc.derive('y' * 7)
    ok7 = verify_xy('y' * 7, d7, rels)
    print('H_3 order', order, '; q^7 derivation atoms', len(d7), 'max conj', max(len(g) for g, _, _ in d7),
          'verified:', ok7)
    assert order == 168 and ok7
    out['h3_q7'] = {'word': 'y' * 7, 'relators': rels, 'letters': 'x = p, y = q',
                    'atoms': [[g, j, e] for (g, j, e) in d7]}
    # controls: a non-trivial word has no derivation
    for bad in ('Y', 'XYxy', P + Q):
        try:
            derive_bg(unsig(bad)); print('CONTROL FAILED', bad); sys.exit(1)
        except ValueError:
            pass
    print('controls: Y, XYxy, pq rejected (not in the normal closure of u\')')
    args = sys.argv[1:]
    if '--json' in args:
        fn = args[args.index('--json') + 1]
        meta = {'format': 'round30-derivation-v1 (atoms [g, j, e]: g r_j^e g^-1)',
                'u_prime': U1, 'v_prime': V1, 'R': R, 'p': P, 'q': Q, 'w': W}
        meta.update(out)
        with open(fn, 'w') as f:
            json.dump(meta, f, indent=0)
        print('wrote', fn)
    if '--lean' in args:
        fn = args[args.index('--lean') + 1]
        write_lean(fn, out)
        print('wrote', fn)


def lw(w):
    return '[' + ', '.join(w) + ']'


def latoms(atoms):
    lines = []
    for g, j, e in atoms:
        lines.append('  (%s, %s, %s)' % (lw(g), 'true' if j else 'false', 'true' if e > 0 else 'false'))
    return '[\n' + ',\n'.join(lines) + '\n]'


def write_lean(fn, out):
    s = []
    s.append('import ACResearch.Round34.LevelsL2453Coord')
    s.append('import ACResearch.Round30.LevelsDeriv')
    s.append('')
    s.append('set_option maxRecDepth 200000')
    s.append('')
    s.append('/-!')
    s.append('# Round 35 (levels track): generated data for the level-3 closure of the L24_53 tower')
    s.append('')
    s.append('Generated by `experiments/round35_levels_bgderiv.py` (certificate')
    s.append('`certificates/round35_levels_L2453_m3_derivations.json`).  Words in `x, y` (Round 24 `Cert` letters).')
    s.append('')
    s.append("* `d1_ok`: `p² q p⁻² q⁻²` is a product of %d conjugates of `u'^{±1}`, `u' = XYxYXyxyy`," % len(out['fact1']['atoms']))
    s.append('  `p = XXyxYXYxx`, `q = Y` (Britton reduction in the Baumslag–Gersten group, every non-free step recorded).')
    s.append("* `d2_ok`: `w R w⁻¹ (p⁻¹ q)⁻¹` is a product of %d conjugates of `u'^{±1}`, `w = YXYx`, `R = L24_53`." % len(out['fact2']['atoms']))
    s.append('* `d7_ok`: in `F(p, q)` (letters `x = p`, `y = q`), `q⁷` is a product of %d conjugates of' % len(out['h3_q7']['atoms']))
    s.append('  `(p² q p⁻² q⁻²)^{±1}` and `((q⁻¹ p)³)^{±1}` (proof-producing Todd–Coxeter, Round 30).')
    s.append('')
    s.append('All checks are kernel evaluations (`decide`); no `native_decide`, no `sorry`.')
    s.append('-/')
    s.append('')
    s.append('namespace ACResearch.Round35.LevelsL2453Cert')
    s.append('')
    s.append('open ACResearch.Round24 ACResearch.Round24.Cert ACResearch.Round30.LevelsDeriv')
    s.append('')
    s.append("/-- `u' = XYxYXyxyy` (the Baumslag–Gersten coordinate). -/")
    s.append('def uW : Word := ' + lw(U1))
    s.append("/-- `v' = XYxxyXXYXyxy`. -/")
    s.append('def vW : Word := ' + lw(V1))
    s.append('/-- `R = L24_53 = XXYxyXyxYxyXYYXyxyXYxyxY`. -/')
    s.append('def RW : Word := ' + lw(R))
    s.append('def pW : Word := ' + lw(P))
    s.append('def qW : Word := ' + lw(Q))
    s.append('def wW : Word := ' + lw(W))
    s.append('')
    s.append('/-- `p² q p⁻² q⁻²` -/')
    s.append('def W1 : Word := pW ++ pW ++ qW ++ FreeGroup.invRev pW ++ FreeGroup.invRev pW ++ FreeGroup.invRev qW ++')
    s.append('  FreeGroup.invRev qW')
    s.append('/-- `w R w⁻¹ (p⁻¹ q)⁻¹` -/')
    s.append('def W2 : Word := wW ++ RW ++ FreeGroup.invRev wW ++ FreeGroup.invRev (FreeGroup.invRev pW ++ qW)')
    s.append('')
    s.append('def D1 : List Atom := ' + latoms(out['fact1']['atoms']))
    s.append('')
    s.append('theorem d1_ok : foldA uW [] [] D1 = FreeGroup.reduce W1 := by decide')
    s.append('')
    s.append('def D2 : List Atom := ' + latoms(out['fact2']['atoms']))
    s.append('')
    s.append('theorem d2_ok : foldA uW [] [] D2 = FreeGroup.reduce W2 := by decide')
    s.append('')
    s.append('/-- `r₀ = p² q p⁻² q⁻²` in the letters `x = p`, `y = q`. -/')
    s.append('def h0W : Word := ' + lw(out['h3_q7']['relators'][0]))
    s.append('/-- `r₁ = (q⁻¹ p)³`. -/')
    s.append('def h1W : Word := ' + lw(out['h3_q7']['relators'][1]))
    s.append('def q7W : Word := ' + lw('y' * 7))
    s.append('')
    s.append('def D7 : List Atom := ' + latoms(out['h3_q7']['atoms']))
    s.append('')
    s.append('theorem d7_ok : foldA h0W h1W [] D7 = FreeGroup.reduce q7W := by decide')
    s.append('')
    s.append('end ACResearch.Round35.LevelsL2453Cert')
    s.append('')
    for t in ('d1_ok', 'd2_ok', 'd7_ok'):
        s.append('#print axioms ACResearch.Round35.LevelsL2453Cert.' + t)
    with open(fn, 'w') as f:
        f.write('\n'.join(s) + '\n')


if __name__ == '__main__':
    main()
