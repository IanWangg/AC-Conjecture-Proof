"""Test complete and partially spelled intervals on explicitly realized staggered transports."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_calibration_plus import fixture
from round23_ak3_restart import setup
from round22_ak3_shared import inverse
from round23_ak3_tree_bound import join
def edge(a,c,b):return (a,c,b) if c.islower() else (b,c.lower(),a)
def cell(w,pattern,shape):
    h=len(pattern);p=pattern*2;es=[edge(i,c,i+1) for i,c in enumerate(p)]
    close=next(c for c in 'xXyY' if c not in (p[-1],p[-1].swapcase()) and c.swapcase()!=p[0])
    spec=[(len(p)+1,es),(len(p)+1,es+[edge(len(p),close,0)]),(1,[(0,'x',0)])]
    a=len(p)+1;b=2*a;hub=b+1;T=pattern*7
    if shape=='tripod':
        m=tuple((i*h,a+i*h) for i in range(3));g,ts,ps,raw=fixture(spec,m)
        s=inverse(pattern*3);third=next(c for c in 'yY' if c.swapcase() not in (T[-1].swapcase(),pattern[0]))
        exact=[(len(p),hub,T,'.'),(a,hub,s,'.'),(b,hub,third,'.')];common=pattern*12
    else:
        m=tuple((i*h,a+i*h) for i in range(3));g,ts,ps,raw=fixture(spec,m)
        # The second circle connects directly at a free direction inside the first one.
        t=next(c for c in 'yY' if c.swapcase() not in g[a+h])
        exact=[(b,a+h,t,'.'),(len(p),a,T,'.')];common=pattern*9
    literal=[{c:next(iter(v)) for c,v in ds.items()} for ds in g]
    if shape=='tripod':literal.append({})
    for start,end,word,_ in exact:
        v=start
        for j,c in enumerate(word):
            u=end if j+1==len(word) else len(literal)
            if u==len(literal):literal.append({})
            assert c not in literal[v] and c.swapcase() not in literal[u]
            literal[v][c]=u;literal[u][c.swapcase()]=v;v=u
    for x,y in m:
        for c in common:x=literal[x][c]
        assert x==y
    fields=[len(g)]
    for ds in g:fields.extend(next(iter(ds[c])) if c in ds else -1 for c in 'xXyY')
    fields.extend([1,1,1,len(m),*(v for pair in m for v in pair)])
    af=w/'tree-positive.audit';af.write_text(' '.join(map(str,fields))+'\n')
    checks=[]
    for depth in (1,2,3):
        arms=[(a,b,v[:depth],inverse(v[-depth:])) if len(v)>=2*depth else (a,b,v,'.') for a,b,v,r in exact]
        line=join(1,arms);f=w/'tree-positive.in';f.write_text(line+'\n')
        j=next(i for i,(a,b,v,q) in enumerate(arms) if a in ps[0]);root,_,pre,_=arms[j]
        options=setup(g,ps[0])(ts[0][0],root,pre);tab=w/'tree-positive.rules'
        tab.write_text(''.join(' '.join(map(str,(root,pre,0,0,len(s),*sorted(s))))+'\n' for s in options))
        if shape=='tripod':
            for bin in ('restart','splitroot'):
                ans=subprocess.check_output([w/bin,f,'4','1800','6' if bin=='splitroot' else '1',tab],input=raw,text=True).strip();assert ans==line,(bin,line,ans)
            assert subprocess.check_output([w/'tripod-audit',af],input=line+'\n',text=True).strip()==line
        else:
            assert subprocess.check_output([w/'root-pair',f,'4','2000',tab],input=raw,text=True).strip()==line
        checks.append(line)
    return dict(pattern=pattern,shape=shape,transport=common,mapping=m,exact=exact,tests=checks)
if __name__=='__main__':
    w=Path(sys.argv[1]);out=[]
    for shape in ('tripod','pair'):
        for p in ('x','xy','xY','XXy','yxxy','xyx','Yxx'):
            try:out.append(cell(w,p,shape))
            except StopIteration:continue
    assert len(out)>=9;(w/'positive-trees.json').write_text(json.dumps(out));print(len(out),'realized overlap fixtures',sum(len(x['tests']) for x in out),'collars')
