"""Literal permutation replays of wreath certificates and mixed-marking obstructions."""
import json
from pathlib import Path
from itertools import permutations,product
from math import lcm
ROOT=Path(__file__).resolve().parents[1]/'results'
def receipt(s):return json.loads((ROOT/('round22_ac_proof_'+s+'.json')).read_text())
def mul(p,q):return tuple(p[j] for j in q)
def inv(p):return tuple(p.index(j) for j in range(len(p)))
def ev(w,marks):
    marks=dict(marks)
    marks.update({k.upper():inv(v) for k,v in marks.items()})
    z=tuple(range(len(next(iter(marks.values())))))
    for l in w:z=mul(z,marks[l])
    return z
def order(p):
    ans=1; seen=set()
    for i in range(len(p)):
        if i in seen:continue
        j=i;n=0
        while j not in seen:
            seen.add(j);j=p[j];n+=1
        ans=lcm(ans,n)
    return ans
A='XXYYxyyyxYY'; B='XXYxyXyxYY'; C='XXYYxyXyyxYY'
def wreath(t):
    m=len(t);n=len(t[0])
    x=tuple(((j-1)%m)*n+k for j,k in product(range(m),range(n)))
    xy=tuple(j*n+t[j][k] for j,k in product(range(m),range(n)))
    return dict(x=x,y=mul(inv(x),xy))
def main():
    t=receipt('exponent')['A4'][C]['t']
    assert len(t)==26 and all(sum(a>b for j,a in enumerate(p) for b in p[j+1:])%2==0 for p in t)
    m=wreath(t)
    orders=[order(ev(w,m)) for w in (C,A,'XYx')]
    assert orders==[1,26,52]
    # A conjugate of the stable letter times a sixth fibre power must pass.
    assert order(ev('xy'*6+'XYx',m))==52
    assert order(ev('x'+'xy'*6+'XYx'+'X',m))==52
    d=receipt('refined');p=receipt('periodic');h=wreath(p['t'])
    def reverse(w):return w[::-1].swapcase()
    def comm(x,y):return x+y+reverse(x)+reverse(y)
    b='Xyx'
    def f(w):
        s=comm(w,b)
        def at(i):return reverse(b)*i+s+b*i
        return s+''.join(comm(at(i),at(j)) for i,j in d['joint']['correction'])
    r=ev(reverse(f(d['X']))+f(d['Z'])+reverse(C),h)
    j=p['offset'];assert tuple(k+5*j for k in p['residual'])==r[5*j:5*j+5]
    assert order(ev(B,h))==1
    periodic_order=order(r)
    mixed=[]
    for name in ('','_refined'):
        d=receipt('refined' if name else 'middle'); p=receipt('fixed'+name)
        m={k:tuple(p[k]) for k in ('x','y')}
        bb=ev(b,m);s=tuple(ev(comm(d[k],b),m) for k in ('X','Z'))
        pairs=[];g=s
        while g not in pairs:
            pairs.append(g)
            g=tuple(mul(bb,mul(z,inv(bb))) for z in g)
        cc=ev(C,m); start=cc; reached={start};queue=[start]
        for z in queue:
            for l,r in pairs:
                v=mul(l,mul(z,inv(r)))
                if v not in reached:reached.add(v);queue.append(v)
        assert ev(B,m) not in reached
        # Nonidentity conjugator word in the paired generators as a positive control.
        ls,rs=(mul(s[i],mul(pairs[1][i],s[i])) for i in range(2))
        assert mul(ls,mul(cc,inv(rs))) in reached
        mixed.append(len(queue))
    # Orbit-stabilizer count with tuple-valued letters, independent of the
    # labelled permutation multiplication tables used by the literal checker.
    for n in (3,4,5):
        points=list(permutations(range(n)))
        seen=set(); counts=[0,0]
        for x,y in product(points,repeat=2):
            if (x,y) in seen:continue
            orbit={(mul(k,mul(x,inv(k))),mul(k,mul(y,inv(k)))) for k in points}
            seen.update(orbit)
            m=dict(x=x,y=y)
            donors=[ev(w,m) for w in (B,C)]
            for side in (0,1):
                if order(donors[side])!=1 or order(donors[1-side])==1:continue
                counts[side]+=len(orbit)
                for name in ('middle','refined'):
                    data=receipt(name)
                    paths=(data['joint'] if name=='refined' else receipt('joint'))['correction']
                    def common(w):
                        b0=ev(b,m);s=ev(comm(w,b),m);z=s
                        atoms=[s]
                        for j in range(max(max(pair) for pair in paths)):
                            atoms.append(mul(inv(b0),mul(atoms[-1],b0)))
                        for i,j in paths:
                            a1,a2=atoms[i],atoms[j]
                            z=mul(z,mul(mul(a1,a2),inv(mul(a2,a1))))
                        return z
                    l,r=(common(data[key]) for key in ('X','Z'))
                    assert (mul(inv(l),r) if side==0 else mul(l,inv(r)))==donors[1-side]
        assert counts==[{3:6,4:48,5:360}[n],0]
    print(json.dumps(dict(orders_C_A_stable=orders,periodic_B_residual_order=periodic_order,mixed_orbit_sizes=mixed),indent=2))
if __name__=='__main__':main()
