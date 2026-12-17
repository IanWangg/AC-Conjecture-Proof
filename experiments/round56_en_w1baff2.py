"""Round 56 en (research/round-56-en.md §1.4 item 8): level 4 for R22^-1 in Gbar_W1 over F_2.
usage: round56_en_w1baff2.py MI [CANDS] [EPIFILE]   (MI = 11 or 12: the 5-dim F_5-modules of PSL(2,11) epi 2; EPIFILE = the
epi_w1b.out section of results/round56_en_w1b_bases.txt)
 base E = mu(m11)(G) (6x6 over F_5, order 2,062,500), module = F_2[affine space F_5^5]
(3125 points, right action P.g = M(g)^-1 P on columns (w;1)); twisted Fox test (Lemma 1) for every g in the E-transporter."""
import sys, time, itertools
import numpy as np
sys.path.insert(0,'/home/user/ac-conjecture-proof/experiments')
from round56_en_twfox import parse, lev4_mods
t0=time.time()
Ws=['xxxxxxxxyXXXXXXXyyyxyyyxYXYYY','XXXXXXXXYxxxxxxxYYYXYYYXyxyyy']
s='xyXYYYXYYYXyxyyy'
inv=lambda w: ''.join(c.swapcase() for c in reversed(w))
cands=sys.argv[2].split(',') if len(sys.argv)>2 else ['XXXXXXXXXXXXXXXXXXXXXXYxxxxxxxxxxxxxxxxxxxxxY','XXXYxxY',s]
EPIF=sys.argv[3] if len(sys.argv)>3 else '/tmp/claude-0/s/481689775154/scratchpad/en56/gap/epi_w1b.out'
ep=[e for e in parse(EPIF) if e['id']==2][0]
mi=int(sys.argv[1]) if len(sys.argv)>1 else 11
l,MX,MY=lev4_mods(Ws,ep,mi); assert l==5
def minv(A):
    # inverse mod 5 by order
    I=np.eye(A.shape[0],dtype=np.int64); R=A%5; P=I.copy(); k=1
    while not np.array_equal(R,I): P=R; R=(R@A)%5; k+=1
    return P%5   # A^(k-1)
G6={'x':MX%5,'y':MY%5}; G6['X']=minv(G6['x']); G6['Y']=minv(G6['y'])
def mu(w):
    R=np.eye(6,dtype=np.int64)
    for c in w: R=(R@G6[c])%5
    return R
for W in Ws: assert np.array_equal(mu(W),np.eye(6,dtype=np.int64))
n=3125
pts=np.array([[ (i//5**j)%5 for j in range(5)]+[1] for i in range(n)],dtype=np.int64).T   # 6 x n columns
w5=np.array([5**j for j in range(5)],dtype=np.int64)
def perm_of(M):          # P -> M^-1 P
    Q=(minv(M)@pts)%5; assert np.all(Q[5]==1); return (w5@Q[:5]).astype(np.int64)
PI={c:perm_of(G6[c]) for c in 'xyXY'}
def fox(w):
    Dx=np.zeros((n,n),dtype=np.int32); Dy=np.zeros((n,n),dtype=np.int32); pref=np.arange(n); ar=np.arange(n)
    for c in w:
        if c=='x': np.add.at(Dx,(ar,pref),1); pref=PI['x'][pref]
        elif c=='y': np.add.at(Dy,(ar,pref),1); pref=PI['y'][pref]
        elif c=='X': pref=PI['X'][pref]; np.add.at(Dx,(ar,pref),-1)
        else: pref=PI['Y'][pref]; np.add.at(Dy,(ar,pref),-1)
    return np.concatenate([Dx,Dy],axis=1), pref
# kernel of the stacked relator matrix over F_2
rows=[]
for W in Ws:
    A,pr=fox(W); assert np.array_equal(pr,np.arange(n)); rows.append((A%2).astype(np.uint8))
A=np.concatenate(rows,axis=0)          # 6250 x 6250
print('fox done', round(time.time()-t0,1), flush=True)
Ap=np.packbits(A,axis=1,bitorder='little').view(np.uint8)
m,ncol=A.shape; nb=Ap.shape[1]
# pad to multiple of 8 bytes and view as uint64
pad=(-nb)%8; Ap=np.concatenate([Ap,np.zeros((m,pad),dtype=np.uint8)],axis=1).view(np.uint64).copy()
r=0; piv=[]
for c in range(ncol):
    wd=c>>6; b=np.uint64(c&63)
    col=(Ap[r:,wd]>>b)&np.uint64(1)
    nz=np.nonzero(col)[0]
    if len(nz)==0: continue
    p=r+nz[0]
    if p!=r: Ap[[r,p]]=Ap[[p,r]]
    colall=((Ap[:,wd]>>b)&np.uint64(1)).astype(bool); colall[r]=False
    if colall.any(): Ap[colall]^=Ap[r]
    piv.append(c); r+=1
    if r==m: break
print('rank', r, 'time', round(time.time()-t0,1), flush=True)
R=np.unpackbits(Ap[:r].view(np.uint8),axis=1,bitorder='little')[:,:ncol]
free=[c for c in range(ncol) if c not in set(piv)]
K=np.zeros((ncol,len(free)),dtype=np.float32)
for j,f in enumerate(free): K[f,j]=1
K[np.array(piv),:]=R[:,free].astype(np.float32)
h=len(free)-(n-1)
print('kernel dim', len(free), 'h (if E transitive)', h, flush=True)
# M-transporter via the 6x6 images: enumerate lifts g0 over PSL(2,11) words by BFS on the perm base, then translations
a=ep['a']; bb=ep['b']
def pc(p,q): return tuple(q[i] for i in p)
e=tuple(range(len(a))); seen={e:''}; fr=[e]
while fr:
    nf=[]
    for g in fr:
        for c,gen in (('x',a),('y',bb)):
            h2=pc(g,gen)
            if h2 not in seen: seen[h2]=seen[g]+c; nf.append(h2)
    fr=nf
print('|M|', len(seen), flush=True)
def pev(w):
    gi={'x':a,'y':bb}
    def pinv(p):
        q=[0]*len(p)
        for i,v in enumerate(p): q[v]=i
        return tuple(q)
    gi['X']=pinv(a); gi['Y']=pinv(bb); g=e
    for c in w: g=pc(g,gi[c])
    return g
Tn=[]
for k in range(5**5):
    T=np.eye(6,dtype=np.int64); T[:5,5]=[(k//5**j)%5 for j in range(5)]; Tn.append(T)
for t in cands:
    Vt,_=fox(t); res=[]
    for sp in (s, inv(s)):
        Vs,_=fox(sp); mt=pev(t); ms=pev(sp)
        T0=[w for g,w in seen.items() if pc(g,mt)==pc(ms,g)]   # g m_t = m_s' g (products left to right)
        # g m_t g^-1 = m_s'  <=>  (right action composition) ... use the same convention as twfox: base.mul(g, mt) == base.mul(ms, g)
        Mt=mu(t); Ms=mu(sp); TE=[]
        for w in T0:
            g0=mu(w)
            for T in Tn:
                g=(g0@T)%5
                if np.array_equal((g@Mt)%5,(Ms@g)%5): TE.append(g)
        # alpha basis: cycles of rho(m_s')
        ps=perm_of(Ms); cyc=-np.ones(n,dtype=np.int64); k=0
        for i in range(n):
            if cyc[i]<0:
                j=i
                while cyc[j]<0: cyc[j]=k; j=ps[j]
                k+=1
        F=np.zeros((k,n),dtype=np.float32); F[cyc,np.arange(n)]=1
        unres=0
        for g in TE:
            pg=perm_of(g)
            Dm=(Vs - Vt[pg,:]).astype(np.float32)
            X=np.mod(F@Dm,2); Y=np.mod(X@K,2)
            if not Y.any(): unres+=1
        res.append((len(T0),len(TE),unres))
        print('cand',t[:30],'sign',1 if sp==s else -1,'M-transporter',len(T0),'E-transporter',len(TE),'unresolved',unres,'time',round(time.time()-t0,1),flush=True)
    print('cand',t[:30],'SEP' if all(u==0 for _,_,u in res) else 'OPEN', flush=True)
