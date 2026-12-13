"""Round 34 (levels): canonical Reidemeister-Schreier words of all flip cokernels (|c| <= L) of the eight towers, mod a_i^m;
canonical form = min over rotations, inversion, index reversal and a_i -> a_i^-1 (each gives an isomorphic M_m).
Usage (from a directory containing towers.txt with lines "NAME R"): python3 -B round34_levels_canon.py 4,6,8 6
Writes canon_NAME_mM.txt: syllable length, representative W c, number of keys, canonical word."""
import sys
sys.path.insert(0,'/home/user/ac-conjecture-proof/experiments')
from round34_levels_shapescan import scan_case, primitive_words, red, inv, show, to_letter, rs_syllables
from round31_levels_rsrec import cyc_reduce
from collections import defaultdict
def canon(S, m):
    if not S: return ()
    forms=[]
    idx=[i for i,_ in S]; mx=max(idx); mn=min(idx)
    base=[(i-mn,e) for i,e in S]; M=mx-mn
    def rm(e):
        r=e%m
        return r-m if r>m//2 else r
    for T0 in (base, [(M-i,e) for i,e in base]):
        for T1 in (T0, [(i,-e) for i,e in reversed(T0)]):
            for T2 in (T1, [(i,rm(-e)) for i,e in T1]):
                n=len(T2)
                for r in range(n):
                    forms.append(tuple(T2[r:]+T2[:r]))
    return min(forms)
towers=[l.split() for l in open('towers.txt')]
ms=[int(v) for v in sys.argv[1].split(',')]
L=int(sys.argv[2])
cs=primitive_words(L)
for name,R in towers:
    for m in ms:
        groups=defaultdict(list)
        keys=set()
        for eps,base in ((1,R),(-1,inv(R))):
            for k in range(len(base)):
                W=base[k:]+base[:k]; P=base[:k]
                for c in cs:
                    key=(eps,red(P+c+inv(P)))
                    if key in keys: continue
                    keys.add(key)
                    try: l,t,syl,W2=rs_syllables(W,c)
                    except ValueError: continue
                    S=cyc_reduce(syl,m)
                    groups[canon(S,m)].append((W,c))
        from collections import Counter
        lens=Counter(len(g) for g in groups)
        print(name,'m=%d'%m,'keys',len(keys),'distinct RS groups',len(groups),'by syllable length',sorted(lens.items())[:12])
        with open('canon_%s_m%d.txt'%(name,m),'w') as f:
            for g,lst in sorted(groups.items(), key=lambda kv:(len(kv[0]),kv[0])):
                W,c=min(lst,key=lambda wc:(len(wc[1]),wc))
                f.write('%d %s %s %d %s\n'%(len(g),W,c,len(lst),' '.join('%d:%d'%x for x in g)))
