"""Rebuild the integral programs by suffix feasibility and check their shadows in A5."""
import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from pathlib import Path

OPS=[(i,j,h) for i in range(3) for j in range(4) if i!=j
     for h in ((1,) if j==3 else (1,-1))]
START=((3,-4,0),(1,-1,0),(0,0,1))
END=((1,0,0),(0,1,0),(0,0,1))

def moved(rows,op):
    i,j,h=op
    if j==3:v=tuple(-x for x in rows[i])
    else:v=tuple(x+h*y for x,y in zip(rows[i],rows[j]))
    return (*rows[:i],v,*rows[i+1:])

class Alternating:
    def __init__(self):
        identity=tuple(range(5))
        elements=[p for p in itertools.permutations(identity)
                  if sum(p[i]>p[j] for i,j in itertools.combinations(identity,2))%2==0]
        def times(a,b):return tuple(a[k] for k in b)
        def inv(p):return tuple(p.index(k) for k in identity)
        x=tuple(map(int,'12340'));y=tuple(map(int,'20413'))
        name={};groups=[]
        for p in elements:
            if p in name:continue
            g={times(h,times(p,inv(h))) for h in elements}
            name.update(dict.fromkeys(g,len(groups)));groups.append(g)
        def word(s):
            p=identity
            for c in s:
                h=x if c.lower()=='x' else y;p=times(p,inv(h) if c.isupper() else h)
            return name[p]
        self.begin=tuple(word(s) for s in ('xxxYYYY','xyxYXY',''))
        self.goal=tuple(word(s) for s in ('x','y',''))
        self.rows=list(itertools.product(range(len(groups)),repeat=3))
        self.index={r:i for i,r in enumerate(self.rows)}
        inverses=[name[inv(next(iter(g)))] for g in groups]
        self.actions={}
        for op in OPS:
            i,j,h=op
            step=[]
            for r in self.rows:
                if j==3:out=[inverses[r[i]]]
                else:
                    donor=next(iter(groups[r[j]]))
                    if h<0:donor=inv(donor)
                    out={name[times(a,donor)] for a in groups[r[i]]}
                step.append(sum(1<<self.index[(*r[:i],v,*r[i+1:])] for v in out))
            self.actions[op]=step
    @lru_cache(32768)
    def image(self,program):
        if not program:return 1<<self.index[self.begin]
        prior=self.image(program[:-1]);answer=0
        while prior:
            bit=prior&-prior;answer|=self.actions[program[-1]][bit.bit_length()-1];prior-=bit
        return answer

def main():
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('structural',type=Path);p.add_argument('classes',type=Path)
    args=p.parse_args();n=args.n
    expected={p:set(p.read_text().splitlines()) for p in (args.structural,args.classes)}
    totals={p:len(v) for p,v in expected.items()}
    suffix=[{tuple(sorted(END))}]
    for _ in range((n+1)//2):
        suffix.append({tuple(sorted(moved(s,o))) for s in suffix[-1] for o in OPS})
    classes=Alternating()
    @lru_cache(262144)
    def options(rows,left):
        return tuple((o,t) for o in OPS for t in (moved(rows,o),)
                     if left>=len(suffix) or tuple(sorted(t)) in suffix[left])
    raw=0
    def visit(rows,program):
        nonlocal raw
        left=n-len(program)
        if left:
            for op,t in options(rows,left-1):visit(t,(*program,op))
            return
        if set(rows)!=set(END):return
        raw+=1
        perm=[rows.index(v) for v in END];spare=perm[2]
        first=[k for k,(i,j,h) in enumerate(program) if i==2 or j==2]
        last=[k for k,(i,j,h) in enumerate(program) if i==spare or j==spare]
        exchanges=[(i,j) for i,j,_ in program if j<3 and 2 in (i,j)]
        if not first or not last or first[0]>=last[-1] or len(exchanges)<3 or not any(j==2 for _,j in exchanges):return
        if program[first[0]][0]!=2 or program[first[0]][1]==3:return
        if program[last[-1]][0]!=spare or program[last[-1]][1]==3:return
        line=' '.join([f'{i}{j}'+('p' if h>0 else 'm') for i,j,h in program]+[''.join(map(str,perm))])
        expected[args.structural].remove(line)
        target=tuple(classes.goal[perm.index(i)] for i in range(3))
        if classes.image(program)&(1<<classes.index[target]):expected[args.classes].remove(line)
    visit(START,())
    assert not any(expected.values())
    print(json.dumps(dict(nielsen=n,matrix_sequences=raw,structural=totals[args.structural],class_survivors=totals[args.classes])))

if __name__=='__main__':main()
