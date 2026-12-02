"""A single product-free off-axis block between unrestricted one-axis phases."""
from itertools import combinations_with_replacement, permutations
import json
from round11_three_conjugations import completing_conjugate
from round22_ac_disproof_support.verify import words
from round23_ac_disproof_axis import MARKS, axis_core, fiber_completion, fold, graph_basis, graphs, pm
from round23_ac_disproof_rare import completion
from round23_ac_disproof_rare_verify import accepts
from u_verify_voltage_phase import fold_word_arcs


def conjugate(w, g):
    return pm.reduce(g+w+pm.inverse(g))


def residues(t,z,k,q):
    K=axis_core(t,q)
    rows={}
    for i,l in ((i,l) for i in range(k) for l in (1,2,3)):
        rows[i,l]=fold([conjugate(w,z*i) for w in words(K,l)])
    def direction(i,l,j,m):
        C=fold([t,*graph_basis(rows[i,l])])
        D=rows[j,m]
        if C==graphs.ROSE:return True
        first=completing_conjugate(C,'',D)['completing_word'] is not None
        assert first==fiber_completion(C,D)
        return first
    out={}
    for i,j in combinations_with_replacement(range(k),2):
        allowed=[(l,m) for l,m in permutations((1,2,3),2)
                 if direction(i,l,j,m) and direction(j,m,i,l)]
        out[f'{i},{j}']=allowed
    return out


def parity_kernel(A,B,inverse_transversal):
    reps=['',A,B,A+B]
    if inverse_transversal:reps=['',pm.inverse(A),pm.inverse(B),pm.inverse(B)+pm.inverse(A)]
    return reps,[pm.reduce(r+g+pm.inverse(reps[i^bit]))
                 for i,r in enumerate(reps) for bit,g in [(1,A),(2,B)]]


def divisible_cases(t,z,h,independent):
    base,S,r=MARKS[t][0]
    R=conjugate(r,z.upper())
    W=pm.reduce((R*h if h>0 else pm.inverse(R)*(-h))+S)
    reps,J=parity_kernel(S,conjugate(S,t),independent)
    height=axis_core(t,6)
    do_fold=(lambda ws:tuple(fold_word_arcs(ws))) if independent else fold
    cases={}
    for i,d in enumerate(reps):
        Uwords=[base,conjugate(W,z+d),*[conjugate(w,z) for w in J]]
        b=conjugate(R,z+d)
        for offset in (0,1):
            C=do_fold([base,*J,conjugate(W,reps[i^offset])])
            for stationary in (0,1):
                power=S*stationary
                U=do_fold([conjugate(w,power) for w in Uwords])
                middle=conjugate(b,power)
                ok=(accepts(C,U,middle,height) if independent else
                    completion(C,U,middle,height) is not None)
                cases[f'{i},{offset},{stationary}']=ok
    return cases


if __name__=='__main__':
    # A surviving product with nontrivial free reduction and a proper filter.
    C,U,E=fold(['x','yy']),fold(['x']),fold(['y','xyX'])
    assert completion(C,U,'xyX',E) is not None and accepts(C,U,'xyX',E)
    out={}
    for t,z,k,q,h in [('x','y',4,3,3),('y','x',3,2,-4)]:
        cases=divisible_cases(t,z,h,False)
        assert cases==divisible_cases(t,z,h,True) and not any(cases.values())
        out[t]=dict(directional_parity_pairs=residues(t,z,k,q),
                    divisible_zero_six_height_cases=cases)
    print(json.dumps(out,sort_keys=True,indent=2))
