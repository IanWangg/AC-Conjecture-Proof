"""Exact simultaneous correction space for fixed wings, through C degree three and S4."""
from itertools import permutations,product,combinations
import json
from pathlib import Path
from round22_ac_proof_middle import fibre,comm,b,inv,B,C
from round19_ac_proof_wirtinger_outer import setup,expand_word,substitute_basis,substitution
ps=list(permutations(range(4)))
pm=[[ps.index(tuple(p[j] for j in q)) for q in ps] for p in ps]
pi=[row.index(0) for row in pm]
def pe(w,x,y):
    maps=dict(x=x,y=y,X=pi[x],Y=pi[y])
    r=0
    for l in w:r=pm[r][maps[l]]
    return r

def reps():
    seen=set(); ans=[]
    for x,y in product(range(24),repeat=2):
        if (x,y) in seen or pe(B,x,y) or not pe(C,x,y):continue
        ans.append((x,y))
        for k in range(24):
            seen.add(tuple(pm[k][pm[g][pi[k]]] for g in (x,y)))
    return ans

mons=[w for i in range(1,4) for w in product(range(3),repeat=i)]
def encode(poly):return sum(1<<i for i,w in enumerate(mons) if poly.get(w,0)%2)
def magnus(w):return encode(expand_word(fibre(w),3,2))
products=[[(j,1<<mons.index(w+z)) for j,z in enumerate(mons) if len(w+z)<=3] for w in mons]
def mm(a,b):
    c=a^b
    for i in range(12):
        if a>>i&1:
            for j,v in products[i]:
                if b>>j&1:c^=v
    return c
def mi(a):
    b=0
    for _ in range(3):b=mm(a,b)
    return b
def pc(a,b):return pm[pm[a][b]][pm[pi[a]][pi[b]]]
def mc(a,b):return mm(mm(a,b),mm(mi(a),mi(b)))
def insert(p,v,mask):
    while v and v.bit_length() in p:
        w,i=p[v.bit_length()]
        v^=w;mask^=i
    if v:p[v.bit_length()]=(v,mask)
    return v,mask

def calculate(X,Z):
    marks=reps()
    sides=[comm(w,b) for w in (X,Z)]
    S=tuple(magnus(w) for w in sides)+tuple(pe(w,*m) for m in marks for w in sides)
    shift=substitute_basis(setup()[0],3,2)
    lin=[encode(substitution({w:1},shift)) for w in mons]
    def act(g):
        v=0
        for i in range(len(mons)):
            if g>>i&1:v^=lin[i]
        return v
    atoms=[];g=S
    while g not in atoms:
        atoms.append(g)
        g=tuple(act(z) for z in g[:2])+tuple(pm[pi[pe(b,*m)]][pm[z][pe(b,*m)]] for m,pair in zip(marks,zip(g[2::2],g[3::2])) for z in pair)
    assert g==S
    klein=[0]+[i for i,p in enumerate(ps) if all(p[j]!=j for j in range(4)) and pi[i]==i]
    assert pm[klein[1]][klein[2]]==klein[3]
    def pack(g):
        return g[0] | g[1]<<39 | sum(klein.index(z)<<(78+2*i) for i,z in enumerate(g[2:]))
    def bracket(a,b):
        return tuple(mc(x,y) if j<2 else pc(x,y) for j,(x,y) in enumerate(zip(a,b)))
    basis=[]; words=[]; piv={}
    def add(g,path):
        v=pack(g)
        if insert(piv,v,0)[0]:
            basis.append(g);words.append(path)
    for i,j in combinations(range(len(atoms)),2):add(bracket(atoms[i],atoms[j]),[i,j])
    for g,path in zip(basis,words):
        for i,a in enumerate(atoms):add(bracket(g,a),path+[i])
    def project(g):
        # C: D_L D_R^-1=S_L^-1 B S_R. B: D_L^-1 (S_L^-1 S_R) D_R=C.
        v=g[0]^g[1]
        for j,(m,l,r) in enumerate(zip(marks,g[2::2],g[3::2])):
            t=pm[pi[S[2+2*j]]][S[3+2*j]]
            v|=klein.index(pm[pm[pi[t]][pm[l][t]]][r])<<(39+2*j)
        return v
    rhs=mm(mi(S[0]),mm(magnus(B),S[1]))
    for j,m in enumerate(marks):
        t=pm[pi[S[2+2*j]]][S[3+2*j]]
        rhs|=klein.index(pm[pi[t]][pe(C,*m)])<<(39+2*j)
    p={}
    for j,g in enumerate(basis):insert(p,project(g),1<<j)
    rank=len(p)
    rem,mask=insert(dict(p),rhs,0)
    assert not insert(dict(p),project(basis[0]),0)[0]
    return dict(representatives=marks,shift_period=len(atoms),correction_rank=len(basis),projected_rank=rank,
                residual=rem,correction=None if rem else [w for j,w in enumerate(words) if mask>>j&1])
if __name__=='__main__':
    d=json.loads((Path(__file__).resolve().parents[1]/'results/round22_ac_proof_middle.json').read_text())
    print(json.dumps(calculate(d['X'],d['Z']),indent=2))
