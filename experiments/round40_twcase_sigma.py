# Which M in Gamma_Lambda lift to automorphisms psi with rho0 o psi ~ rho0 (i.e. psi preserves ker(F2 -> Z/P * Z/2))?
import sys
INV={'x':'X','X':'x','y':'Y','Y':'y'}
def red(w):
    s=[]
    for c in w:
        if s and s[-1]==INV[c]: s.pop()
        else: s.append(c)
    return ''.join(s)
def winv(w): return ''.join(INV[c] for c in reversed(w))
def sub(aut, w):   # apply automorphism aut=(wx,wy) to word w
    d={'x':aut[0],'X':winv(aut[0]),'y':aut[1],'Y':winv(aut[1])}
    return red(''.join(d[c] for c in w))
def comp(s,t):  # s o t
    return (sub(s,t[0]), sub(s,t[1]))
def mmul(A,B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def mat(aut):
    def ab(w): return (w.count('x')-w.count('X'), w.count('y')-w.count('Y'))
    a=ab(aut[0]); b=ab(aut[1]); return (a[0],b[0],a[1],b[1])
ID=('x','y'); Tm=('x','yx'); Ti=('x','yX'); Sm=('y','X'); Rf=('x','Y')
def lift(M):
    # returns automorphism with mat == M ; reduce M by left multiplication with T^-k, S
    ops=[]; A=M
    if A[0]*A[3]-A[1]*A[2]==-1: A=mmul(A,(1,0,0,-1)); post=Rf
    else: post=ID
    # now det 1: bring first column (a,c) to (1,0) using S and T on the left
    seq=[]
    while A[2]!=0:
        a,c=A[0],A[2]
        k=a//c  # T^-k A : a -> a - k c
        Tk=(1,-k,0,1); A=mmul(Tk,A); seq.append(('T',k))
        A=mmul((0,1,-1,0),A); seq.append(('Sinv',))   # S^-1 = [[0,1],[-1,0]]
    # now A = [[a,b],[0,d]], a=d=+-1
    if A[0]==-1: A=mmul((-1,0,0,-1),A); seq.append(('neg',))
    # A = [[1,b],[0,1]] = T^b
    b=A[1]
    # M' = (product of inverses of seq) * T^b
    aut=ID
    for op in seq:  # M' = S T^k ... applied: A_final = op_n ... op_1 M'  => M' = op_1^-1 ... op_n^-1 A_final
        pass
    autl=ID
    for op in seq:
        if op[0]=='T': g=tuple(Tm) ; g=('x', 'y'+'x'*op[1]) if op[1]>=0 else ('x','y'+'X'*(-op[1]))   # T^k
        elif op[0]=='Sinv': g=Sm     # inverse of S^-1 is S
        else: g=('X','Y')            # -I
        autl=comp(autl,g)
    Tb=('x','y'+'x'*b) if b>=0 else ('x','y'+'X'*(-b))
    autl=comp(autl,Tb); autl=comp(autl,post)
    assert mat(autl)==M, (M, mat(autl), autl)
    return autl
def gbar(w,P):
    # normal form in Z/P * Z/2: list of (letter, exp) cyclically reduced
    syl=[]
    for c in w:
        t='x' if c in 'xX' else 'y'; e=1 if c in 'xy' else -1
        m=P if t=='x' else 2
        if syl and syl[-1][0]==t:
            e2=(syl[-1][1]+e)%m; syl.pop()
            if e2: syl.append((t,e2))
            # merging may expose equal types: handled since we pop and next char compares again
        else:
            e2=e%m
            if e2: syl.append((t,e2))
        # re-merge if last two have same type
        while len(syl)>=2 and syl[-1][0]==syl[-2][0]:
            t2,e1=syl.pop(); t3,e0=syl.pop(); e2=(e0+e1)%(P if t2=='x' else 2)
            if e2: syl.append((t2,e2))
    return syl
def cyclic_len(syl,P):
    s=list(syl)
    while len(s)>=2 and s[0][0]==s[-1][0]:
        t,e=s[0]; m=P if t=='x' else 2; e2=(e+s[-1][1])%m
        s=s[1:-1]
        if e2:
            s=[(t,e2)]+s
    return len(s)
def in_sigma(M,P):
    a=lift(M)
    lx=cyclic_len(gbar(a[0],P),P); ly=cyclic_len(gbar(a[1],P),P)
    return lx<=1 and ly<=1, a
if __name__=='__main__':
    for P, v0 in ((7,(4,1)), (5,(-2,-1))):
        chi=lambda v: 2*v[0]-P*v[1]; u=(P,2); e0=chi(v0)
        R=int(sys.argv[1]) if len(sys.argv)>1 else 30
        insig=0; tot=0; solsig=[]
        for a in range(-R,R+1):
          for b in range(-R,R+1):
            for c in range(-R,R+1):
              m11=1+P*a; m12=P*b; m21=2*c
              for d in (1,-1):
                num=d+m12*m21
                if m11==0 or num%m11: continue
                m22=num//m11
                if (m22-1)%2: continue
                M=(m11,m12,m21,m22); tot+=1
                ok,aut=in_sigma(M,P)
                if not ok: continue
                insig+=1
                al=chi((m11*v0[0]+m12*v0[1], m21*v0[0]+m22*v0[1])); be=chi((m11*u[0]+m12*u[1], m21*u[0]+m22*u[1]))
                if M!=(1,0,0,1) and ((be==0 and al==e0) or (be!=0 and (e0-al)%be==0)): solsig.append((M,aut))
        print('P=%d: %d matrices of Gamma_Lambda (entries bounded), %d in mu(Sigma), coincidence solutions in mu(Sigma): %d'%(P,tot,insig,len(solsig)))
        for s in solsig[:5]: print('  ',s)
