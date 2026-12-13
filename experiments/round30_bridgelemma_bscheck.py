#!/usr/bin/env python3
"""Round 30, track bridgelemma: mechanical checks for the Britton-lemma refutation of the
family-length-1 bridge candidates of E59 and E120 whose partner is of Baumslag-Solitar type
(research/round-30-bridgelemma.md, Section 6.4, Proposition 6.3).

The proof in the report is by hand.  This script checks the bookkeeping that the hand proof uses:

 (1) every candidate (w, r, t) listed in the input file(s) (doublepartner "CAND" lines) whose partner
     is a BS-type word is, up to a signed permutation of {x, y}, cyclic permutation and inversion of
     each word, one of the model triples
         w = x^-k y^-m x^k y^n,  r = x^-e y^-1 x^(e-1) y^-1,  t = x^-e y x^(e-1) y
     with (e, k, m, n) in {3,4} x {e-1, e} x {(4,3), (3,4)};
 (2) for each model triple, the amalgam factorisation used in the proof: with a = x^k,
         k = e-1:  r = x^-1 * (a^-1 y^-1 a y^-1),         t = x^-1 * (a^-1 y a y)
         k = e  :  r ~ (y^-1 a^-1 y^-1) * x^(e-1),         t ~ (y a^-1 y) * x^(e-1)
     (checked as identities / conjugacies of cyclic words in F(x, y) after substituting a = x^k);
 (3) for each model triple and each j in [-JMAX, JMAX], the words W1, W2, W3 of the proof, written
     in F(a, y), freely reduce to words that contain the letter a and have no Britton pinch for
     the relation a^-1 y^m a = y^n (pinch: a^-1 y^p a with m | p, or a y^p a^-1 with n | p).
     The hand proof covers every integer j; this is a sanity check of the algebra.

Usage: python3 round30_bridgelemma_bscheck.py [--jmax 40] CANDFILE [CANDFILE ...]
"""
import sys, re

def inv(w):
    return ''.join(c.swapcase() for c in reversed(w))

def freered(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)

def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == w[-1].swapcase():
        w = w[1:-1]
    return w

def cyc_class(w):
    """canonical representative of the cyclic word w up to rotation and inversion"""
    w = cycred(w)
    if not w:
        return ''
    cands = []
    for u in (w, inv(w)):
        cands += [u[i:] + u[:i] for i in range(len(u))]
    return min(cands)

SIGNED = []
for swap in (False, True):
    for sx in (False, True):
        for sy in (False, True):
            SIGNED.append((swap, sx, sy))

def apply_sp(w, sp):
    swap, sx, sy = sp
    m = {}
    ix, iy = ('y', 'x') if swap else ('x', 'y')
    m['x'] = ix.upper() if sx else ix
    m['y'] = iy.upper() if sy else iy
    m['X'] = m['x'].swapcase()
    m['Y'] = m['y'].swapcase()
    return ''.join(m[c] for c in w)

def pw(letter, n):
    if n >= 0:
        return letter * n
    return letter.swapcase() * (-n)

def model(e, k, m, n):
    w = pw('x', -k) + pw('y', -m) + pw('x', k) + pw('y', n)
    r = pw('x', -e) + 'Y' + pw('x', e - 1) + 'Y'
    t = pw('x', -e) + 'y' + pw('x', e - 1) + 'y'
    return w, r, t

MODELS = [(e, k, m, n) for e in (3, 4) for k in (e - 1, e) for (m, n) in ((4, 3), (3, 4))]

def subst_a(word, k):
    """substitute a = x^k in a word over {a, A, y, Y}"""
    return ''.join(pw('x', k) if c == 'a' else pw('x', -k) if c == 'A' else c for c in word)

def britton_ok(word, m, n):
    """word over {a,A,y,Y}: freely reduce; return (contains a, has a pinch)"""
    u = freered(word)
    # syllables
    syl = []
    for c in u:
        g = c.lower(); s = 1 if c.islower() else -1
        if syl and syl[-1][0] == g:
            syl[-1][1] += s
        else:
            syl.append([g, s])
    syl = [s for s in syl if s[1] != 0]
    has_a = any(g == 'a' for g, _ in syl)
    pinch = False
    for i in range(1, len(syl) - 1):
        if syl[i][0] == 'y' and syl[i - 1][0] == 'a' and syl[i + 1][0] == 'a':
            # look only at the adjacent stable letters: a^(+-1) y^p a^(-+1)
            left = syl[i - 1][1]; right = syl[i + 1][1]
            p = syl[i][1]
            if left < 0 and right > 0 and p % m == 0:
                pinch = True
            if left > 0 and right < 0 and p % n == 0:
                pinch = True
    return has_a, pinch

def apow(j):
    return pw('a', j)

def check_model(e, k, m, n, jmax):
    w, r, t = model(e, k, m, n)
    ok = True
    if k == e - 1:
        b, bp = 'AYaY', 'Ayay'
        # r = x^-1 * b(a=x^k), t = x^-1 * b'(a=x^k), as words in F(x,y)
        ok &= freered('X' + subst_a(b, k)) == freered(r)
        ok &= freered('X' + subst_a(bp, k)) == freered(t)
    else:
        b, bp = 'YAY', 'yAy'
        ok &= cyc_class(subst_a(b, k) + pw('x', e - 1)) == cyc_class(r)
        ok &= cyc_class(subst_a(bp, k) + pw('x', e - 1)) == cyc_class(t)
    if not ok:
        return False, 'factorisation identity fails'
    nwords = 0
    for j in range(-jmax, jmax + 1):
        words = []
        # E1 / E3: b' = a^-j b a^j  <=>  b'^-1 a^-j b a^j = 1
        words.append(inv(bp) + apow(-j) + b + apow(j))
        if k == 2 and k == e - 1:
            # E2 (only k = 2): b' = a * a^-j b^-1 a^j  <=>  b'^-1 a^(1-j) b^-1 a^j = 1
            words.append(inv(bp) + apow(1 - j) + inv(b) + apow(j))
        for W in words:
            has_a, pinch = britton_ok(W, m, n)
            nwords += 1
            if not has_a or pinch:
                return False, 'Britton check fails at j=%d word %s' % (j, freered(W))
    return True, '%d words checked' % nwords

def main():
    args = sys.argv[1:]
    jmax = 40
    if args and args[0] == '--jmax':
        jmax = int(args[1]); args = args[2:]
    print('# model triples (e,k,m,n): w = x^-k y^-m x^k y^n, r = x^-e y^-1 x^(e-1) y^-1, t = x^-e y x^(e-1) y')
    model_ok = {}
    for mod in MODELS:
        okm, msg = check_model(*mod, jmax)
        model_ok[mod] = okm
        print('MODEL e=%d k=%d m=%d n=%d  w=%s r=%s t=%s : %s (%s)' % (mod + model(*mod) + ('OK' if okm else 'FAIL', msg)))
    # index the models up to signed permutations
    index = {}
    for mod in MODELS:
        w, r, t = model(*mod)
        for sp in SIGNED:
            key = (cyc_class(apply_sp(w, sp)), frozenset([cyc_class(apply_sp(r, sp)), cyc_class(apply_sp(t, sp))]))
            index.setdefault(key, (mod, sp))
    ncov = nopen = 0
    for fn in args:
        for line in open(fn):
            mm = re.match(r'\s*CAND partner (\S+) \(other \d+\) relators (\S+) / (\S+) ratio', line)
            if not mm:
                continue
            W, R, T = mm.groups()
            key = (cyc_class(W), frozenset([cyc_class(R), cyc_class(T)]))
            if key in index and model_ok[index[key][0]]:
                mod, sp = index[key]
                ncov += 1
                print('COVERED %s: w=%s r=%s t=%s  = signed permutation %s of model e=%d k=%d m=%d n=%d' % (fn.split('/')[-1], W, R, T, sp, *mod))
            else:
                nopen += 1
                print('NOT-BS-MODEL %s: w=%s r=%s t=%s' % (fn.split('/')[-1], W, R, T))
    print('# candidates covered by the Britton argument: %d; not of the model form: %d' % (ncov, nopen))

if __name__ == '__main__':
    main()
