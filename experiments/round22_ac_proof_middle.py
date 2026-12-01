"""Find literal normalized wings in finite deletion images."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json
from round19_ac_proof_wirtinger_outer import height_rewrite, free_reduce as red, inverse_word as inv, expand_word
from round10_ac_proof_blocks import B,C

def comm(x,y): return red(x+y+inv(x)+inv(y))
def power(w,i): return red(w*i if i>=0 else inv(w)*-i)
def conj(x,y): return red(x+y+inv(x))

a,b,c="XXyxx","Xyx","y"
def wing(i,left):
    return conj(power(b,-i),red((a if left else c)+inv(b)))

@lru_cache(None)
def basis(i):
    if -3<=i<=-1: return "uvw"[i+3]
    if i>=0:
        return red(''.join(power(basis(i+j),e) for j,e in
                           [(-1,1),(-2,1),(-1,1),(-2,1),(-3,-1),(-2,-1)]))
    # t_i = t_(i+1)^-1 t_(i+3)^-1 t_(i+2) t_(i+1) t_(i+2) t_(i+1)
    return red(''.join(power(basis(i+j),e) for j,e in
                       [(1,-1),(3,-1),(2,1),(1,1),(2,1),(1,1)]))

def fibre(w):
    terms,h=height_rewrite(w)
    assert h==0
    return red(''.join(power(basis(i),e) for i,e in terms))

def signature(w,p,d): return frozenset(expand_word(w,d,p).items())

def main(wing_filter=lambda X,Z: True):
    root=Path(__file__).resolve().parents[1]/'results'
    even=json.loads((root/'round21_ac_proof_wirtinger_even.json').read_text())
    odd=json.loads((root/'round20_ac_proof_wirtinger_small_powers.json').read_text())['third_power_conditions']
    comms=[comm(i,j) for i,j in combinations('uvw',2)]
    table={}
    for q in [(1,0,1),(1,1,1)]:
        prefix='Uvw'+''.join(power(w,i) for w,i in zip(comms,q))
        for bits in product(range(2),repeat=8):
            if sum(bits[i] for i in (2,3,5,6))%2: continue
            w=prefix+''.join(w*i for w,i in zip(even['weight_three_words'],bits))
            table[signature(w,2,3)]=(q,bits)
    third={signature('uuvw'+''.join(power(w,i) for w,i in zip(comms,q)),3,2):q
           for q in product(range(3),repeat=3)}
    target=fibre(B)
    # X has Laurent opposite to the matching right-wing factor one shift earlier.
    for length in range(1,5):
        for entries in product(product(range(-1,3),(-1,1)),repeat=length):
            X=red(''.join(power(wing(i,True),e) for i,e in entries))
            Z=red(wing(1,False)+''.join(power(wing(i-1,False),-e) for i,e in entries))
            V=red(inv(X)+Z)
            if not wing_filter(X,Z): continue
            vf=fibre(V)
            key=signature(vf,2,3)
            if key not in table: continue
            q=third[signature(vf,3,2)]
            if any(list(q) in rows for rows in odd['rejected_second_degree_commutator_coordinates_by_alpha_over_3'].values()): continue
            L,R=comm(X,b),comm(Z,b)
            for i,j in combinations(range(-2,3),2):
                def f(S): return red(S+comm(conj(power(b,i),S),conj(power(b,j),S)))
                l,r=f(L),f(R)
                diff=fibre(red(l+inv(r)+inv(B)))
                if signature(diff,2,2)!=signature('',2,2): continue
                # B affine quotient x=(1,0), y=(-1,2) with shift 1/2.
                from fractions import Fraction
                terms,h=height_rewrite(red(inv(l)+r+inv(C)))
                assert h==0 and sum(e*Fraction(1,2)**n for n,e in terms)==0
                print(json.dumps(dict(X=X,Z=Z,V=V,eta_indices=[i,j],wing_factors=entries,
                     binary_coordinates=table[key],ternary_coordinates=q,
                     C_first_failure=next((d for d in range(3,7) if signature(diff,2,d)!=signature('',2,d)),None),
                     C_exact_residual_length=len(diff)),indent=2))
                return
    raise ValueError('search box exhausted')
if __name__=='__main__': main()
