"""Round 34 (levels): Level 3 of L24_53 by the coordinate route: verification of the Baumslag-Gersten reduction.
u' = XYxYXyxyy (Lean ak3 convention; = swap of the dump coordinate YXyXYxyxx).  sigma maps the BG relator
yxYxyXYXX (a = x, t = y) to the class of u'.  In BG: b_j = t^j a t^-j, P = b_2^-1 b_1 b_2 (P^2 = b_1), q = b_0 = a.
Claims checked by Britton reduction (bgnf.py): (1) P^2 q P^-2 q^-2 = 1 in BG;  (2) some w with
w sigma^-1(R) w^-1 = (P^-1 q)^{+-1} in BG."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round34_levels_bgnf as bgnf
INV={'x':'X','X':'x','y':'Y','Y':'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def red(w):
    o=[]
    for ch in w:
        if o and o[-1]==INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cclass(w):
    wi=inv(w); return min([w[i:]+w[:i] for i in range(len(w))]+[wi[i:]+wi[:i] for i in range(len(wi))])
SIGNED=[]
for sw in (0,1):
    for sx in (0,1):
        for sy in (0,1):
            a,b=('y','x') if sw else ('x','y'); A,B=a.upper(),b.upper()
            if sx: a,A=A,a
            if sy: b,B=B,b
            SIGNED.append({'x':a,'X':A,'y':b,'Y':B})
def apply(s,w): return ''.join(s[c] for c in w)
def sinv(s): return {v:k for k,v in s.items()}
def triv(w): s=bgnf.word_to_seq(w,'x','y'); return len(s)==1 and s[0]==bgnf.E
BG='yxYxyXYXX'; R='XXYxyXyxYxyXYYXyxyXYxyxY'; up='XYxYXyxyy'
sig=[s for s in SIGNED if cclass(apply(s,BG))==cclass(up)][0]
Rb=apply(sinv(sig),R)                      # R in BG letters
b=lambda j: red('y'*j+'x'+'Y'*j) if j>=0 else red('Y'*(-j)+'x'+'y'*(-j))
P=red(inv(b(2))+b(1)+b(2)); q='x'
print('sigma:',sig); print('sigma^-1(R) =',Rb)
print('(1) P^2 q P^-2 q^-2 trivial in BG:', triv(P+P+q+inv(P)+inv(P)+inv(q)+inv(q)))
rr=red(inv(P)+q)
found=None
for L in range(0,7):
    for tt in itertools.product('xXyY',repeat=L):
        w=red(''.join(tt))
        if len(w)!=L: continue
        for e,target in ((1,rr),(-1,inv(rr))):
            if triv(w+Rb+inv(w)+inv(target)): found=(w,e); break
        if found: break
    if found: break
print('(2) w sigma^-1(R) w^-1 = (P^-1 q)^e in BG with (w, e) =', found)
# translate to the original letters (G' = <x,y | u', R^3>):
print('in original letters: q =', apply(sig,q), ' p =', apply(sig,P), ' conjugator =', apply(sig,found[0]) if found else None)
