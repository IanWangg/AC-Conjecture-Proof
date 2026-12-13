#!/usr/bin/env python3
"""Round 34, track twisted: exact check of Proposition 1 on known conjugacies.
For every CONJ line of results/round33_collins_positive.txt (u ~ t with an explicit conjugator k in the fibre),
verify over Z (no reduction): k h_u phi(k)^-1 = h_t in F, ab(k) = kappa (the level-1 solution), the twisted Fox
equations (*) and the cocycle condition hold in Z[Z^r].  Output columns: W u t rank |k| eq kappa (*) cocycle.
Usage: python3 experiments/round34_twisted_checkstar.py [results/round33_collins_positive.txt]
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round34_twisted_meta import *
# exact check of (*) and cocycle over Z[Z^r] for control conjugacies with explicit k
n=0
for line in open(sys.argv[1] if len(sys.argv) > 1 else 'results/round33_collins_positive.txt'):
    if not line.startswith('CONJ'): continue
    f=line.split(); W,u,t=f[1],f[2],f[3]
    ks=f[4].split('=')[1]
    F=Fibre(W); r=F.r; m=F.m
    k=[(int(z.split(':')[0])-m,int(z.split(':')[1])) for z in ks.split(',')]
    hu=F.elt(u); ht=F.elt(t)
    # verify k hu phi(k)^-1 = ht
    lhs=freered(k+hu+finv(apply_word_phi(F,k)))
    ok1 = lhs==freered(ht)
    eu=ab(hu,r); et=ab(ht,r); kap=solve_kappa(F,eu,et)
    g,ak=fox(k,r)
    ok2 = (ak==kap)
    du,_=fox(hu,r); dt,_=fox(ht,r)
    Jf=[fox(F.img[i],r)[0] for i in range(r)]
    ok3=True
    for j in range(r):
        acc=dict(g[j])
        for i in range(r):
            for k1,c1 in g[i].items():
                s1=matvec(F.Phi,k1)
                for k2,c2 in Jf[i][j].items():
                    kk=tuple(a+b+c for a,b,c in zip(s1,k2,et))
                    acc[kk]=acc.get(kk,0)-c1*c2
        rhs=dict(dt[j])
        for k1,c1 in du[j].items():
            kk=tuple(a+b for a,b in zip(k1,kap)); rhs[kk]=rhs.get(kk,0)-c1
        acc={a:c for a,c in acc.items() if c}; rhs={a:c for a,c in rhs.items() if c}
        if acc!=rhs: ok3=False
    # cocycle
    acc={}
    for i in range(r):
        for k1,c1 in g[i].items():
            kk=tuple(a+(1 if z==i else 0) for z,a in enumerate(k1)); acc[kk]=acc.get(kk,0)+c1
            acc[k1]=acc.get(k1,0)-c1
    acc={a:c for a,c in acc.items() if c}
    tgt={kap:1, tuple([0]*r):-1}
    ok4 = acc==tgt
    n+=1
    print(W,u,t,'rank',r,'|k|',len(k),ok1,ok2,ok3,ok4)
print('# checked', n, 'conjugacies')
