"""Literal outside-branch double exits. The residual tail can be shorter or longer than the root arm."""
from pathlib import Path
import json,sys,subprocess
from round22_ak3_shared import inverse
def verify(w):
    out={}
    for root in ('y','yxy'):
        short='XX';tail='yx';big=short+tail;journey=big+root
        es=[(0,'x',1),(1,'y',2),(3,'y',3)]
        for h,c in enumerate(journey):es.append((3+h,c,4+h))
        final=3+len(journey);es.append((2,'x',final));n=final+1
        graph=[{} for i in range(n+3)]
        def edge(a,c,b):
            assert c not in graph[a] and c.swapcase() not in graph[b]
            graph[a][c]=b;graph[b][c.swapcase()]=a
        for e in es:edge(*e)
        for v in (n,n+1):edge(v,'y',v)
        triple=(2,0,final);target=(n,n+1,3);moves=[target,triple,triple]
        native=['control',3,n,len(es),*(v for e in es for v in e),1,1,0,'y',0,1,1,0,'y',0]
        audit=[n+2,*(graph[i].get(c,-1) for i in range(n+2) for c in 'xXyY')]
        rule=[1,1,3]
        for t in moves:rule.extend([3,*(u for v in zip(triple,t) for u in v)])
        sd=w/('fork-'+root+'.sectors');sa=w/('fork-'+root+'.audit');sa.write_text(' '.join(map(str,audit+rule))+'\n')
        arms=[(0,n+2,inverse(root)),(n,n+2,short),(n+1,n+2,big)]
        for a,b,word in arms:
            for i,c in enumerate(word):
                v=b if i+1==len(word) else len(graph)
                if v==len(graph):graph.append({})
                edge(a,c,v);a=v
        p=target
        for c in journey:p=tuple(graph[v][c] for v in p)
        assert p==triple
        checks=[]
        for full in (True,False):
            if not full and len(root)==1:continue
            z=[1]
            for a,b,word in arms:
                precise=a==0 and full
                z.extend([a,b,word if precise else word[0],'.' if precise else inverse(word)[0]])
            line=' '.join(map(str,z))+'\n';sd.write_text(line)
            header=' '.join(map(str,native+rule))+'\n'
            (w/('fork-'+root+'.native')).write_text(header)
            for binary,args in [('switch-select',['3','6','double']),('switch-fork',['6'])]:
                assert subprocess.check_output([w/binary,sd,*args],input=header,text=True)==line,(binary,line)
            assert subprocess.check_output([w/'switch-parallel-check',sa],input=line,text=True)==line
            checks.append(line.strip())
        out[root]=dict(transport=inverse(journey),sources=triple,targets=target,bridge_words=[v for a,b,v in arms],accepted=checks)
    (w/'fork-controls.json').write_text(json.dumps(out));print(out)
if __name__=='__main__':verify(Path(sys.argv[1]))
