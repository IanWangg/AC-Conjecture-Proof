"""Check a literal three-track interval lift against both independent implementations."""
from collections import Counter,defaultdict
from pathlib import Path
import json,subprocess,sys
from round23_ak3_switch_macro import prepare
def run(w):
    # The root is the x-path 0..12 with five marked y-loops.
    # A three-edge x interval leads to the y-circle at vertex 13.
    # The action of x^9 carries (0,3,6) to (9,12,13).
    n=14;cut=13;edges=[(j,'x',j+1) for j in range(12)]+[(j,'y',j) for j in (0,3,6,9,12,13)]
    marks=[(0,v,0) for v in (0,3,6)]+[(1,v,0) for v in (9,12,13)]
    base=[{} for j in range(n)];bins=defaultdict(Counter)
    flat=lambda rs:[v for r in rs for v in r]
    for a,c,b in edges:base[a][c]={b};base[b][c.swapcase()]={a}
    for t,v,neg in marks:bins[t,1-2*neg][v]+=1
    g=[r.copy() for r in base]+[{},{}]
    for a,b in ((12,14),(14,15),(15,13)):g[a]['x']={b};g[b]['X']={a}
    pos=[0,3,6]
    for _ in range(9):pos=[next(iter(g[v]['x'])) for v in pos]
    assert pos==[9,12,13]
    def native(exe,head,tail='',opts=()):
        return subprocess.check_output([w/exe,*opts],input=' '.join(map(str,head))+'\n'+tail,text=True).splitlines()
    hdr=[len(marks),*flat(marks),1,'+']
    z=native('switch-ports',['control',n,cut,len(edges),*flat(edges),*hdr],opts=['1'])
    a=native('switch-port-check',[n,cut,*[next(iter(row.get(c,{-1}))) for row in base for c in 'xXyY'],*hdr],opts=['1'])
    assert 'hit control 12 13 xxx 1' in z and 'hit 12 13 xxx 1' in a
    assert 'open control 12 13 x X 1' in z and 'open 12 13 x X 1' in a
    yes=prepare(base,bins,cut,['+'],['y','y'])(12,13,'x','X',['+'])
    assert yes==['+']
    e=edges[:-1]
    h=['control',2,13,len(e),*flat(e),1,1,0,'y',0,0,'y',*hdr]
    rows=native('switch-border-check',h,'12 13 x X 1\n')
    assert int(rows[0].split()[-1])==1
    out=dict(sources=[0,3,6],targets=pos,word='x'*9,interval='xxx',prefix='x',inward_suffix='X',native_border=rows[0])
    (w/'switch-control.json').write_text(json.dumps(out));print(out)
if __name__=='__main__':run(Path(sys.argv[1]))
