# Round 30 family: numeric cross-check of round30_family_ecsym.py. For each listed c, every type word
# (beta, r, gamma/eta offsets, A, B) is evaluated at every k <= c in Z/(2c+1)*Z/2 with the R28 FP class
# and compared (cyclic core + necklace) with the key (a^c b)^3 (a b)^2. Prints the hits (beta, r, A, B, k).
# numeric cross-check of the symbolic engine: reduce every type word numerically in Z/N*Z/2 for all k
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_family_ecsym import types, build_word
from round28_finiteness_fp import FP
for c in ([] if "--m3" in sys.argv else [3,4,5,6,7,8,9,10,11,17,33,64,101]):
    N=2*c+1; G=FP(N,2)
    key=[]
    for e in (c,c,c,1,1): key += [(0,e%N),(1,1)]
    neck=G.necklace(key)
    hits=[]
    for (beta,r,goff,eoff,A,B) in types():
        kmax = c - (1 if 2*r>beta else 0)
        for k in range(1,kmax+1):
            W=build_word(goff,eoff,A,B)
            w=[]
            for g,f in W:
                if g==1: w.append((1,1))
                else: w.append((0,(f[0]*k+f[1]*c+f[2])%N))
            red=G.mul(w)
            _,core=G.cyc(red)
            if len(core)==10 and G.necklace(core)==neck:
                hits.append((beta,r,A,B,k))
    print(c, hits)


def m3_check(cs=(3, 5, 8, 11, 17, 18, 33, 50)):
    """Numerical re-check of round30_family_ecsym_m3.py: every m >= 3 type word at every k <= c."""
    from round30_family_ecsym_m3 import types_m, build_word_m
    tl = list(types_m())
    # builder consistency: the m = 2 word gamma^(n+s) eta gamma^s eta equals build_word(A=n+s, B=s)
    for (beta, r, goff, eoff, m, n, s) in tl[:200]:
        assert build_word_m(goff, eoff, 2, n, s) == build_word(goff, eoff, n + s, s)
    for c in cs:
        N = 2 * c + 1
        G = FP(N, 2)
        key = []
        for e in (c, c, c, 1, 1):
            key += [(0, e % N), (1, 1)]
        neck = G.necklace(key)
        hits = 0
        for (beta, r, goff, eoff, m, n, s) in tl:
            kmax = c - (1 if 2 * r > beta else 0)
            W = build_word_m(goff, eoff, m, n, s)
            for k in range(1, kmax + 1):
                w = [(1, 1) if g == 1 else (0, (f[0] * k + f[1] * c + f[2]) % N) for g, f in W]
                _, core = G.cyc(G.mul(w))
                if len(core) == 10 and G.necklace(core) == neck:
                    hits += 1
                    print('  m3 hit', c, beta, r, m, n, s, k)
        print('m>=3 numeric check c =', c, ': types', len(tl), 'hits', hits)


if '--m3' in sys.argv:
    m3_check()
