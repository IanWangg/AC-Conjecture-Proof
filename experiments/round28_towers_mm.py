"""Round 28 (towers), helper of round28_towers_census.py.  Magnus-Moldavanskii form of a relator with primitive ev: flatten (Euclid by automorphisms), then
write the flat letter's conjugates a_i = t^-i a t^i.  Returns list of (index, exponent) syllables,
cyclically reduced and normalized so that min index = 0."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import ev
from round27_cokernel_sigma import flatten

def mm(s):
    f = flatten(s)
    p, q = ev(f)
    if q == 0:
        flat, stable = 'xX', 'yY'
        sgn = 1 if p == 1 else -1   # p = +-1
    else:
        flat, stable = 'yY', 'xX'
        sgn = 1 if q == 1 else -1
    # rewrite: letter of flat at prefix stable-exponent e -> a_{-e}; the word f has stable exponent (+-1 if p..)?
    # f has ev = (+-1, 0) or (0, +-1): the FLAT letter has exponent sum +-1 and the stable letter 0.
    # Hmm: ev(f) = (p, 0) means x-exponent p = +-1, y-exponent 0. Then chi = (0, -p): chi(x) = 0, y stable.
    e = 0
    out = []
    for c in f:
        if c in stable:
            e += 1 if c == stable[0] else -1
        else:
            out.append((-e, 1 if c == flat[0] else -1))
    assert e == 0
    # merge into syllables (cyclic)
    syl = []
    for i, k in out:
        if syl and syl[-1][0] == i:
            syl[-1] = (i, syl[-1][1] + k)
            if syl[-1][1] == 0:
                syl.pop()
        else:
            syl.append((i, k))
    while len(syl) >= 2 and syl[0][0] == syl[-1][0]:
        i = syl[0][0]
        k = syl[0][1] + syl[-1][1]
        syl = syl[1:-1]
        if k:
            syl = [(i, k)] + syl
    if not syl:
        return []
    lo = min(i for i, _ in syl)
    return [(i - lo, k) for i, k in syl], flat[0], stable[0], f

def fmt(syl):
    return ' '.join('a%d^%d' % (i, k) if k != 1 else 'a%d' % i for i, k in syl)

if __name__ == '__main__':
    for w in sys.argv[1:]:
        r = mm(w)
        print(w, '->', fmt(r[0]), ' flat', r[1], 'stable', r[2], 'flattened', r[3])
