"""Enumerate oriented multiset representatives in the native mask order."""
from round21_ak3_four_products_verify import census, signed_expansion, exponents, inverse
from euclidean_primitive_audit import positive

def menu(mode, source):
    output=[]
    for first in range(2):
        seen=set()
        for mask in range(1 << (len(mode)+1)):
            signs=[1 if mask & (1<<i) else -1 for i in range(len(mode)+1)]
            word=signed_expansion(mode,first,signs)
            key=census(word)
            if key in seen:continue
            seen.add(key)
            a,b=source
            alphabet=dict(x=a,X=inverse(a),y=b,Y=inverse(b))
            factors=[alphabet[c] for c in word]
            x,y=exponents(''.join(factors))
            p=positive(abs(x),abs(y)).translate(str.maketrans('xy',('X' if x<0 else 'x')+('Y' if y<0 else 'y')))
            output.append(dict(first_receiver=first,signs=signs,multiplicities=key,slope=[x,y],boundary=factors+[inverse(p)]))
    return output
