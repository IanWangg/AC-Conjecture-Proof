"""Literal positive three-core controls, with both short and arbitrary-middle intervals."""
from pathlib import Path
import json,subprocess,sys
def run(w):
    edges=[(j,'x',j+1) for j in range(12)]+[(j,'y',j) for j in (0,3,6,9,12)];groups=[(13,edges),(1,[(0,'y',0)]),(1,[(0,'y',0)])]
    src=(3,6,9);images=[(9,12,14),(13,0,3),(6,9,12)];words=['xxxxxx','XXXXXX','xxx']
    def case(tag,gs,src,Y,words,literal,intervals):
        raw=[tag,len(gs)];graph=[];off=0
        for n,es in gs:
            raw.extend([n,len(es),*(v for row in es for v in row)]);graph.extend({} for i in range(n))
            for u,c,v in es:graph[off+u][c]=off+v;graph[off+v][c.swapcase()]=off+u
            off+=n
        known=[r.copy() for r in graph]
        for a,b,label in literal:
            while len(known)<=max(a,b):known.append({})
        for a,b,label in literal:
            for i,c in enumerate(label):
                v=b if i+1==len(label) else len(known)
                if v==len(known):known.append({})
                assert c not in known[a] and c.swapcase() not in known[v]
                known[a][c]=v;known[v][c.swapcase()]=a;a=v
        for s,y in zip(words,Y):
            q=src
            for c in s:q=tuple(known[v][c] for v in q)
            assert q==y
        tail=[1,1,3]
        for y in Y:tail.extend([3,*(v for e in zip(src,y) for v in e)])
        pr=w/(tag+'.in');au=w/(tag+'.audit');ls=w/(tag+'.sectors')
        pr.write_text(' '.join(map(str,raw+tail))+'\n');au.write_text(' '.join(map(str,[len(graph),*(r.get(c,-1) for r in graph for c in 'xXyY'),*tail]))+'\n')
        ls.write_text(''.join('1 '+' '.join(str(v) for e in arr for v in e)+'\n' for arr in intervals))
        for exe,lvl in [('switch-sweep',2),('switch-period',3)]:
            with pr.open() as f:ret=subprocess.check_output([w/exe,ls,str(lvl),'6'],stdin=f,text=True).splitlines()
            assert ret==ls.read_text().splitlines(),(exe,tag,ret)
        with ls.open() as f:ret=subprocess.check_output([w/'switch-sweep-check',au],stdin=f,text=True).splitlines()
        assert ret==ls.read_text().splitlines()
        return dict(words=words,sources=src,images=Y,bridges=literal,sectors=intervals)
    literal=[(13,0,'xxx'),(14,12,'XXX')]
    def sectors(L):return [[(a,b,p,'.') for a,b,p in L],[(a,b,p[0],p[-1].swapcase()) for a,b,p in L]]
    z={'center':case('switch-center-control',groups,src,images,words,literal,sectors(literal))}
    # On the external tripod, x^5 Y x branches at the hub and reads the
    # same Y x from root vertices 8 and 11 via their y loops.
    root=[(j,'x',j+1) for j in range(12)]+[(j,'y',j) for j in (0,3,6,8,9,11,12)]
    gs=[(13,root),(1,[(0,'y',0)]),(1,[(0,'y',0)])]
    L=[(12,15,'xx'),(13,15,'X'),(14,15,'Xy')]
    positive=[(9,12,13),(9,12,14),(6,9,12)]
    # A one-letter arm keeps its literal spelling in the open-sector input.
    sect=[[(a,b,p,'.') for a,b,p in L],[(a,b,p[0],p[-1].swapcase()) if len(p)>1 else (a,b,p,'.') for a,b,p in L]]
    z['external']=case('switch-external-control',gs,src,positive,['xxxxxx','xxxxxYx','xxx'],L,sect)
    (w/'sweep-controls.json').write_text(json.dumps(z));print('accepted',len(z),'literal positive trees in both sector representations')
if __name__=='__main__':run(Path(sys.argv[1]))
