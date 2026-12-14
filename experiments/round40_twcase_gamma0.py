# Coincidences from the pure stabiliser of rho0: M in Gamma0 = <T_P, L_2>, need n with chi(M(v0 + n u)) = +-chi(v0)
import itertools
def mul(A,B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def inv(A):
    d=A[0]*A[3]-A[1]*A[2]; return (A[3]*d, -A[1]*d, -A[2]*d, A[0]*d)
for P, v0 in ((7,(4,1)), (5,(-2,-1))):
    chi=lambda v: 2*v[0]-P*v[1]
    u=(P,2); e0=chi(v0)
    T=(1,P,0,1); L=(1,0,2,1); gens=[T,inv(T),L,inv(L)]
    # reduced words up to length N
    N=14; found=[]; cnt=0
    frontier=[((1,0,0,1),-1)]
    for depth in range(N):
        nf=[]
        for M,last in frontier:
            for gi,g in enumerate(gens):
                if last>=0 and gi==(last^1): continue
                M2=mul(M,g); cnt+=1
                # alpha + n beta = target
                a=chi((M2[0]*v0[0]+M2[1]*v0[1], M2[2]*v0[0]+M2[3]*v0[1]))
                b=chi((M2[0]*u[0]+M2[1]*u[1], M2[2]*u[0]+M2[3]*u[1]))
                for tgt in (e0,-e0):
                    if b==0:
                        if a==tgt: found.append((depth+1,M2,tgt,'all n'))
                    elif (tgt-a)%b==0: found.append((depth+1,M2,tgt,(tgt-a)//b))
                nf.append((M2,gi))
        frontier=nf
    print('P=%d: %d matrices checked (reduced words <= %d), solutions: %d'%(P,cnt,N,len(found)))
    for f in found[:10]: print('  ',f)
