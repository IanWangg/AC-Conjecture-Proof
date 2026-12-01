"""Independent deterministic batches of bounded, receiver-changing cyclic walks."""
import argparse,json,random
from collections import Counter
from pathlib import Path
from elementary_verify import inverse,reduce
from round01_ak3_archive import cyclic_key
from free_waypoint_search import words_upto

def walk(seeds,forward,rng,cap,rounds,visit=None):
    out=set()
    counts=Counter()
    bridges=words_upto(7)
    for run in range(rounds):
        n=run%len(seeds) if forward else rng.randrange(len(seeds))
        state=seeds[n]
        used=set()
        path=[]
        previous=-1
        first=rng.randrange(2)
        for depth in range(1,19):
            i=first if depth==1 else 1-previous if depth==2 or rng.random()<0.58 else previous
            previous=i
            j=1-i
            options=[]
            for _ in range(32):
                def rotate(w):
                    if rng.randrange(2): w=inverse(w)
                    k=rng.randrange(len(w))
                    return w[k:]+w[:k]
                a,b=rotate(state[i]),rotate(state[j])
                q=rng.choice(bridges) if rng.random()<0.17 else ''
                c=cyclic_key(reduce(a+q+b+inverse(q)))
                energy=len(c)+len(b)
                counts['proposals']+=1
                if not c or energy>cap: continue
                p=(c,state[j]) if i==0 else (state[j],c)
                if p in used: continue
                options.append((energy+rng.uniform(0,10),p,(i,a,b,q)))
            if not options: break
            _,state,edge=min(options) if rng.random()<0.78 else rng.choice(options)
            path.append(edge)
            used.add(state)
            counts['accepted']+=1
            if depth==1: first_energy=sum(map(len,state))
            # Defer the meeting test for all minima to the six-product shell.
            if depth>=2 and (not forward or n>=9 or depth>=6 or
                             (n==6 and depth==5 and first_energy>=36)):
                out.add(tuple(sorted(state)))
                if visit: visit(n,state,path)
    return out,dict(counts)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('batch',type=int)
    p.add_argument('--rounds',type=int,default=820)
    p.add_argument('--cap',type=int,default=52)
    a=p.parse_args()
    stats={}
    for side,file in [('f','seeds'),('r','known')]:
        seeds=[tuple(cyclic_key(w) for w in l.split()) for l in (a.work/(file+'.tsv')).read_text().splitlines()]
        states,stats[side]=walk(seeds,side=='f',random.Random(2*a.batch+(side=='r')),a.cap,a.rounds)
        if side=='r': states.update(seeds)
        (a.work/f'{side}{a.batch}.tsv').write_text(''.join(x+'\t'+y+'\n' for x,y in sorted(states)))
    print(json.dumps(stats))
