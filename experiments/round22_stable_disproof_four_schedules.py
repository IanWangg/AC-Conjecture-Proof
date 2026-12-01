"""A necessary one-row completion test for every four-letter conjugation schedule."""
import argparse
from functools import lru_cache
import itertools
import json
import subprocess
from primitive_map_pairs import fold,reduce,inverse
from round06_stable_disproof_conjugations import START,LETTERS
from round22_stable_disproof_check_conjugations import stationary,closure
from v_vertex_identification import spanning

def conjugate(c,w):return reduce(c+w+inverse(c))

@lru_cache(None)
def kernel(gens,T):
    normal={v:min(v^x for x in T) for v in range(1<<len(gens))}
    words={u:''.join(w for i,w in enumerate(gens) if u>>i&1) for u in set(normal.values())}
    return tuple(sorted({reduce(t+w+inverse(words[normal[u^(1<<i)]])) for u,t in words.items() for i,w in enumerate(gens)}-{''}))

def main():
    p=argparse.ArgumentParser();p.add_argument('binary');args=p.parse_args()
    probe=subprocess.Popen([args.binary],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    @lru_cache(None)
    def check(prefix,gens):
        print(prefix or '-',*gens,file=probe.stdin,flush=True)
        return int(probe.stdout.readline().split()[1])
    initial=closure((1,2));old=tuple(START);result={};first_only={}
    for a,b in itertools.product(LETTERS,repeat=2):
        words=tuple(conjugate(c,w) for c in ('',a,b,b+a) for w in old)
        graph=fold(words);paths,chords,_,coords=spanning(graph)
        basis=tuple(reduce(paths[u]+LETTERS[k]+inverse(paths[v])) for u,k,v in chords)
        columns=[sum((v%2)<<i for i,v in enumerate(coords(w))) for w in words]
        projected=[0]*256
        for i in range(1,256):projected[i]=projected[i&(i-1)]^columns[(i&-i).bit_length()-1]
        records=[]
        for T,d in stationary(initial):
            first=(*kernel(old,T),*(conjugate(a,w) for w in kernel(old,closure((d,)))))
            next_space=closure((*T,d<<2))
            for U,e in stationary(next_space):
                S=closure((*[projected[v] for v in U],projected[e<<4]))
                records.append((first,S))
        for c in LETTERS:
            allowed=coarse=0
            for first,S in records:
                bits=check(b+c,first);coarse|=bits
                if bits&~allowed:allowed|=bits&check(c,kernel(basis,S))
            result[a+b+c]=allowed;first_only[a+b+c]=coarse
    positive=bool(check("xx",old)&(1<<LETTERS.index("Y")))
    assert positive
    probe.stdin.close()
    if probe.wait():raise RuntimeError('completion program failed')
    def schedules(table):
        return sorted(k+c for k,bits in table.items() for i,c in enumerate(LETTERS) if bits>>i&1)
    print(json.dumps(dict(first=schedules(first_only),second=schedules(result),positive_three=positive),indent=2))
if __name__=='__main__':main()
