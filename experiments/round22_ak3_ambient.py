"""All zero- and one-product contacts in the catalogue up to ambient Aut(F2)."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
from round22_ak3_shared import necklace,reduce,inverse
from round22_ak3_menu import exponents
def mat(u,v):return (u[0],v[0],u[1],v[1])
def transpose_inverse(M):
    a,b,c,d=M;z=a*d-b*c;assert abs(z)==1
    return (z*d,-z*b,-z*c,z*a)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
@lru_cache(None)
def charts(M):
    a,b,c,d=M;cols=[(a,c),(b,d)]
    norm=lambda v:sum(map(abs,v))
    for j in (1,0):
        u,v=cols[j],cols[1-j]
        for sign in (1,-1):
            z=(u[0]+sign*v[0],u[1]+sign*v[1])
            if norm(z)>=norm(u):continue
            q=cols[:];q[j]=z;ws=list(charts(mat(*q)))
            ws[j]=reduce(ws[j]+(inverse(ws[1-j]) if sign==1 else ws[1-j]))
            return tuple(ws)
    basis={(1,0):'x',(-1,0):'X',(0,1):'y',(0,-1):'Y'};return tuple(basis[w] for w in cols)
@lru_cache(maxsize=None)
def mapped(M,w):
    a,b=charts(M);d=dict(x=a,y=b,X=inverse(a),Y=inverse(b))
    return necklace(''.join(d[c] for c in w))
@lru_cache(maxsize=200000)
def possible(a,b,t):
    if len(t)<=len(a)+len(b):
        return any(necklace(a[i:]+a[:i]+b[j:]+b[:j])==t for i in range(len(a)) for j in range(len(b)))
    delta=len(t)-len(a)-len(b)
    if delta%2:return False
    g=delta//2
    for i in range(len(t)):
        s=t[i:]+t[:i]
        if necklace(s[:len(a)])==a and necklace(s[len(a)+g:-g])==b and s[-g:]==inverse(s[len(a):len(a)+g]):return True
    return False
def run(rows):
    base=[tuple(map(exponents,p)) for p in rows];edges=set();zero=set()
    for i,pair in enumerate(rows):
        for j,target in enumerate(rows):
            if i==j:continue
            for d,e,sd,sr in product((0,1),(0,1),(-1,1),(-1,1)):
                u,v=base[i][d],base[i][1-d];cu,cv=base[j][e],base[j][1-e]
                dest=mat(tuple(sd*t for t in cu),tuple(sr*t for t in cv))
                goal=necklace(target[1-e] if sr==1 else inverse(target[1-e]))
                donor=necklace(target[e] if sd==1 else inverse(target[e]))
                for sign in (0,1,-1):
                    M=mm(dest,transpose_inverse(mat(u,(v[0]+sign*u[0],v[1]+sign*u[1]))))
                    if mapped(M,pair[d])!=donor:continue
                    a=mapped(M,pair[1-d])
                    if not sign:
                        if a==goal:zero.add((i+1,d,j+1,e))
                    elif possible(a,donor if sign==1 else necklace(inverse(donor)),goal):edges.add((i+1,d,j+1,e))
    return dict(zero=sorted(zero),one=sorted(edges))
if __name__=='__main__':
    rows=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    print(json.dumps(run(rows)))
