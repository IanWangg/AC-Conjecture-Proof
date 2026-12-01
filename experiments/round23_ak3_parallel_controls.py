"""Two literal simultaneous double exits, with equal and unequal satellite bridge lengths."""
from pathlib import Path
import json,subprocess,sys
def run(w):
    out={}
    for name,L in [('equal',[4,4,6]),('unequal',[4,3,6])]:
        off=[];es=[];n=0
        for l in L:
            off.append(n);es.extend((n+j,'x',n+j+1) for j in range(l))
            es.extend((n+j,'y',n+j) for j in (0,1,2))
            n+=l+1
        es.extend([(off[0]+3,'y',off[1]+3),(off[1]+3,'y',off[2]+3),(off[2]+6,'y',off[2]+6)])
        src=tuple(off);targets=[(n,n+1,off[2]+6),tuple(j+1 for j in off),tuple(j+2 for j in off)]
        full=[{} for i in range(n+2)]
        def edge(a,c,b):assert c not in full[a] and c.swapcase() not in full[b];full[a][c]=b;full[b][c.swapcase()]=a
        for e in es:edge(*e)
        for j in (0,1):edge(n+j,'y',n+j)
        raw=['ctrl',3,n,len(es),*(v for e in es for v in e),1,1,0,'y',0,1,1,0,'y',0]
        au=[n+2,*(s.get(c,-1) for s in full for c in 'xXyY')];rules=[1,1,3]
        for y in targets:rules.extend([3,*(v for a,b in zip(src,y) for v in (a,b))])
        sect=['1'];literal=[]
        for j in (0,1):
            at=off[j]+L[j];length=6-L[j];sect.extend([n+j,at,'X','x']);literal.append('X'*length)
            for k in range(length):
                b=n+j if k+1==length else len(full)
                if b==len(full):full.append({})
                edge(at,'x',b);at=b
        for word,t in zip(('xxxxxx','x','xx'),targets):
            q=src
            for c in word:q=tuple(full[v][c] for v in q)
            assert q==t
        line=' '.join(map(str,sect))+'\n';f=w/('parallel-'+name+'.sectors');f.write_text(line)
        inp=' '.join(map(str,raw+rules))+'\n';a=w/('parallel-'+name+'.audit');a.write_text(' '.join(map(str,au+rules))+'\n')
        for exe,opts in [('switch-select',['3','6','double']),('switch-fork',['6'])]:
            assert subprocess.check_output([w/exe,f,*opts],input=inp,text=True)==line
        assert subprocess.check_output([w/'switch-parallel-check',a],input=line,text=True)==line
        out[name]=dict(transports=['xxxxxx','x','xx'],sources=src,targets=targets,satellite_bridges=literal)
    (w/'parallel-controls.json').write_text(json.dumps(out));print(out)
if __name__=='__main__':run(Path(sys.argv[1]))
