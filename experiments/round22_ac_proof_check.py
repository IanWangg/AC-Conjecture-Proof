"""Independent path-matrix Magnus check, affine control and permutation tests."""
import json
from pathlib import Path
from itertools import permutations, product, combinations
from fractions import Fraction

def I(w):return w.swapcase()[::-1]
def K(a,b):return a+b+I(a)+I(b)
def evalword(w,marks,id,mul):
    z=id
    for l in w:z=mul(z,marks[l])
    return z

def check(refined=False):
    root=Path(__file__).resolve().parents[1]/'results'
    data=json.loads((root/('round22_ac_proof_refined.json' if refined else 'round22_ac_proof_middle.json')).read_text())
    X,Z,V=(data[k] for k in ['X','Z','V'])
    b='Xyx'
    def f(w):
        a=K(w,b)
        def at(i):return (b*i if i>=0 else I(b)*-i)+a+(I(b)*i if i>=0 else b*-i)
        i,j=data['eta_indices']
        return a+K(at(i),at(j))
    B='XXYxyXyxYY'
    C='XXYYxyXyyxYY'
    result_dir=Path(__file__).resolve().parents[1]/'results'
    correction=data['joint']['correction'] if refined else json.loads((result_dir/'round22_ac_proof_joint.json').read_text())['correction']
    def lifted(w):
        s=K(w,b)
        def atom(i):return I(b)*i+s+b*i
        return s+''.join(K(atom(i),atom(j)) for i,j in correction)
    LL,RR=lifted(X),lifted(Z)
    L,R=f(X),f(Z)
    rc=L+I(R)+I(B)
    rb=I(L)+R+I(C)
    # Rewrite into translated t_i by counting heights from the right instead.
    def terms(w):
        h=0;t=[]
        for l in reversed(w):
            if l in 'yY':t.append((-h-(l=='Y'),l=='y'))
            h+=1 if l in 'xY' else -1
        assert h==0
        return t[::-1]
    def affine(w):
        h=0
        z=Fraction(0)
        for l in w:
            if l=='y':z+=2*Fraction(1,2)**h
            if l=='Y':z-=Fraction(1,2)**h
            h+=1 if l in 'xY' else -1
        return h,z
    assert affine(B)==affine(rb)==(0,0) and affine(C)!=(0,0)
    # Coefficient of a selected monomial via upper unitriangular path matrices.
    def coeff(seq,pattern,p):
        n=len(pattern); v=[1]+[0]*n
        for l in seq:
            for j in (range(n,0,-1) if l.islower() else range(1,n+1)):
                if pattern[j-1]==l.lower():
                    v[j]=(v[j]+(1 if l.islower() else -1)*v[j-1])%p
        return v[-1]
    def rewrite(w):
        ts=terms(w)
        g={-3:'u',-2:'v',-1:'w'}
        for i in range(0,max(i for i,_ in ts)+1):
            u,v,z=[g[k] for k in range(i-3,i)]
            g[i]=z+v+z+v+I(u)+I(v)
        for i in range(-4,min(i for i,_ in ts)-1,-1):
            v,z,t=[g[k] for k in range(i+1,i+4)]
            g[i]=I(v)+I(t)+z+v+z+v
        return ''.join(g[i] if plus else I(g[i]) for i,plus in ts)
    def vector(w,d,p):
        return [coeff(w,m,p) for n in range(1,d+1) for m in product('uvw',repeat=n)]
    def reduce(w):
        out=[]
        for l in w:
            if out and out[-1]==I(l):out.pop()
            else:out.append(l)
        return ''.join(out)
    assert reduce(I(X)+Z)==V
    assert reduce(rewrite(C))==''
    W=reduce(rewrite(rc))
    assert len(W)==data['C_exact_residual_length']
    assert not any(vector(W,2,2)) and any(vector(W,3,2))
    q,d=data['binary_coordinates']
    ws=json.loads((root/'round21_ac_proof_wirtinger_even.json').read_text())['weight_three_words']
    def base(q):return 'Uvw'+''.join(K(x,y)*e for (x,y),e in zip(combinations('uvw',2),q))
    F=reduce(rewrite(V))
    assert vector(F,3,2)==vector(base(q)+''.join(w*e for w,e in zip(ws,d)),3,2)
    assert vector(F,2,3)==vector(base(data['ternary_coordinates']),2,3)
    final=reduce(rewrite(LL+I(RR)+I(B)))
    assert not any(vector(final,3,2))
    assert affine(I(LL)+RR+I(C))==(0,0)
    counts={'lifted_C_exact_length':len(final),'lifted_C_degree_four_nonzero':sum(vector(final,4,2))}
    assert any(vector(final,4,2))

    for n in (3,4,5):
        ps=list(permutations(range(n)))
        index={p:i for i,p in enumerate(ps)}
        mul=[[index[tuple(p[j] for j in q)] for q in ps] for p in ps]
        inv=[row.index(0) for row in mul]
        for donor,other,res in ((B,C,rb),(C,B,rc)):
            total=passed=lifted_pass=0
            for x,y in product(range(len(ps)),repeat=2):
                marks=dict(x=x,y=y,X=inv[x],Y=inv[y])
                def ev(w):return evalword(w,marks,0,lambda a,b:mul[a][b])
                if ev(donor) or not ev(other):continue
                total+=1
                passed+=ev(res)==0
                lifted_pass+=ev(I(LL)+RR+I(C) if donor==B else LL+I(RR)+I(B))==0
            counts[str(n)+('B' if donor==B else 'C')]=[passed,lifted_pass,total]
    print(json.dumps(counts,indent=2))
if __name__=='__main__':
    import sys
    check('--refined' in sys.argv)
