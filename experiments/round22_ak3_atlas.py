"""Enumerate marked subgroup types for nonpinching spherical equations by sewing cross arcs."""
from collections import Counter,defaultdict
from pathlib import Path
from itertools import product
import argparse,hashlib,json,os,subprocess,time
from round22_ak3_orbits import Core,orbit
from round22_ak3_shared import necklace,conjugator,conjugate,inverse,reduce
from round18_ak3_two_products_replay import strip
from round22_ak3_menu import menu
from round22_ak3_disks_collect import dump,digest
class Pinch(Exception):pass
def signature(terms,ws):
    h=Core(terms);loops=[];rootset=set()
    count=Counter(ws);anchor=min(set(ws),key=lambda w:(count[w]*len(w),count[w],w))
    for w,t in zip(ws,terms):
        pre,s=strip(t);v=0
        for c in pre:v=h.walk[v,c][0]
        seq=[]
        for c in s:seq.append(v);v=h.walk[v,c][0]
        shifts=[i for i in range(len(s)) if s[i:]+s[:i]==w]
        assert shifts
        points=sorted({seq[i] for i in shifts})
        if w==anchor:rootset.update(points)
        loops.append(points)
    # Remove any common base stem. Reroot at an occurrence of a fixed oriented cuff.
    alive=set(range(h.n));todo=[v for v in alive if sum((v,c) in h.walk for c in 'xyXY')<=1]
    for v in todo:
        if v not in alive:continue
        alive.remove(v)
        for c in 'xyXY':
            edge=h.walk.get((v,c))
            if edge and edge[0] in alive:
                a=edge[0]
                if sum((a,k) in h.walk and h.walk[a,k][0] in alive for k in 'xyXY')<=1:todo.append(a)
    def rooted(base):
        num={base:0};series=[base];graph=[]
        for v in series:
            for c in 'xyXY':
                edge=h.walk.get((v,c))
                if edge is None or edge[0] not in alive:graph.append(-1);continue
                u=edge[0]
                if u not in num:num[u]=len(num);series.append(u)
                graph.append(num[u])
        assert len(num)==len(alive)
        return tuple(graph),tuple(sorted((w,tuple(sorted(num[a] for a in ps))) for w,ps in zip(ws,loops)))
    return min(rooted(v) for v in rootset)
def sew(ws,choice):
    i,p,j,q=choice;u=ws[i];v=ws[j];a=u[p+1:]+u[:p+1];b=v[q:]+v[:q]
    merged=necklace(a+b);rem=[s for k,s in enumerate(ws) if k not in (i,j)]
    return tuple(sorted(rem+([merged] if merged else []))),a,b,merged
def root_of(s):
    pre,z=strip(s)
    for k in range(1,len(z)+1):
        if len(z)%k==0 and z[:k]*(len(z)//k)==z:return conjugate(z[:k],pre),len(z)//k
def extend(ws,child,choice,terms):
    sub,a,b,M=sew(ws,choice);assert sub==child and M
    for q,m in enumerate(child):
        if m!=M:continue
        base=terms[q];g=conjugator(a+b,base);z,n=root_of(base);power=''
        for _ in range(n):
            h=reduce(power+g);u=conjugate(a,h);v=conjugate(b,h);assert reduce(u+v)==base
            bins=defaultdict(list)
            for j,t in enumerate(terms):
                if j!=q:bins[child[j]].append(t)
            bins[ws[choice[0]]].append(u);bins[ws[choice[2]]].append(v)
            yield tuple(bins[w].pop() for w in ws)
            power=reduce(power+z)
class Atlas:
    def __init__(self,w,dest,variant):
        self.w=w;self.dest=dest;self.variant=variant;self.memory={}
        self.bin={k:subprocess.Popen([w/'atlasbin',k],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1) for k in ['split','joins']}
    def close(self):
        for proc in self.bin.values():proc.stdin.close();proc.wait()
    def positive_menu(self,ws):
        def invoke(name,i,p):
            prog=self.bin[name];prog.stdin.write(' '.join(map(str,[i,p,*ws]))+'\n');prog.stdin.flush()
            record=list(map(int,prog.stdout.readline().split()));assert len(record)==4+4*record[3];return record
        arr=invoke('split',-1,-1);i,p,trial,n=arr[:4]
        # Compare the complete list of live labelled sewings, not only verdicts.
        assert invoke('joins',i,p)==arr
        return arr
    def atlas(self,ws):
        h=digest(ws);out=self.dest/'nodes'/(h+'.json')
        if ws in self.memory:return self.memory[ws]
        if out.exists():
            rec=json.loads(out.read_bytes())
            if rec.get('pinch'):raise Pinch
            return rec['states']
        from round22_ak3_reverse_atlas import transport
        transported=transport(self.dest,ws)
        if transported is not None:return transported
        if len(ws)==2:
            assert ws[1]==necklace(inverse(ws[0]));states=[[ws[0],inverse(ws[0])]]
            rec=dict(words=ws,states=states)
        else:
            arr=self.positive_menu(ws);i,p,trial,n=arr[:4]
            steps=[arr[4+j:8+j] for j in range(0,4*n,4)];unique={}
            try:
                for choice in steps:
                    child,a,b,M=sew(ws,choice)
                    if not M:
                        if self.variant=='skip':continue
                        raise Pinch
                    for terms in self.atlas(child):
                        for t in extend(ws,child,choice,terms):
                            sig=signature(t,ws)
                            if sig not in unique:unique[sig]=t
            except Pinch:
                dump(out,dict(words=ws,pinch=True));raise
            states=list(unique.values());assert states or self.variant=='skip'
            rec=dict(words=ws,pivot=[i,p],candidates=trial,steps=steps,states=states)
        dump(out,rec);self.memory[ws]=states;return states
def execute(work,folder,out,names,constructor=Atlas):
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    (out/'nodes').mkdir(parents=True,exist_ok=True);(out/'top').mkdir(exist_ok=True)
    solver=constructor(work,out,None)
    try:
        for name in names:
            p=out/'top'/(name+'.json')
            if p.exists():continue
            m,r,i=name.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];ws=tuple(sorted(map(necklace,e['boundary'])));start=time.monotonic()
            if hasattr(solver,'set_pair'):solver.set_pair(pair)
            try:states=solver.atlas(ws)
            except Pinch:dump(p,dict(root=digest(ws),pinch=True));continue
            histories={};seen=[]
            for state in states:
                bins=defaultdict(list)
                for u,t in zip(ws,state):bins[u].append(t)
                terms=[bins[necklace(u)].pop() for u in e['boundary']]
                result=orbit(m,e,terms);seen.append(result)
                old=__import__('round22_ak3_menu').signed_expansion(m,e['first_receiver'],e['signs'])
                for v in result['histories']:
                    sg=''.join('+' if x==1 else '-' for x in v['signs']);key=' '.join([m,str(e['first_receiver']),sg,old,*terms])
                    ans=list(map(int,subprocess.check_output([work/'orbitcheck'],input=key+'\n',text=True).split()))
                    assert ans==[result['vertices'],result['rank'],int(v['compatible'])]
                    histories.setdefault(sg,[]).append(v['compatible'])
            dump(p,dict(root=digest(ws),pinch=False,classes=len(states),compatible={k:sum(v) for k,v in histories.items()},seconds=time.monotonic()-start))
            print(name,len(states),{k:sum(v) for k,v in histories.items()},flush=True)
    finally:solver.close()
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);ap.add_argument('folder',type=Path);ap.add_argument('out',type=Path);ap.add_argument('names',nargs='+')
    a=ap.parse_args();execute(a.work,a.folder,a.out,a.names)
