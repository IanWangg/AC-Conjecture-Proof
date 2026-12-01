"""Turn a separating-arc / join trace into a literal spherical factorization."""
from pathlib import Path
import argparse,subprocess,os,json
from round22_ak3_shared import necklace,conjugator,conjugate,inverse,reduce,reorder,spherical_factors
from round22_ak3_menu import menu
def orient(ws,terms,order):
    return reorder(list(map(necklace,ws)),terms,list(map(necklace,order)))
def factors(tree,contract):
    tag,ws,params,*kids=tree
    if tag=='Z':
        pool=list(map(necklace,ws));labels=[];terms=[]
        while pool:
            a=pool.pop();b=necklace(inverse(a));pool.remove(b)
            labels.extend([a,b]);terms.extend([a,inverse(a)])
        terms=orient(labels,terms,ws)
    elif tag=='L':
        out=subprocess.check_output([contract],input=' '.join(ws)+'\n',text=True).split(maxsplit=3)
        terms=spherical_factors(ws,json.loads(out[3]))
    elif tag=='J':
        j,q=params;r=ws[-1];v=ws[j];a=r[1:]+r[:1];b=v[q:]+v[:q]
        rest=ws[:j]+ws[j+1:-1];z=necklace(a+b)
        child=kids[0];cc=orient(child[1],factors(child,contract),rest+([z] if z else []))
        if z:
            g=conjugator(a+b,cc.pop());a,b=conjugate(a,g),conjugate(b,g)
        terms=orient(rest+[r,v],cc+[a,b],ws)
    else:
        assert tag=='S';p,d,m=params;r=ws[-1];w=r[p:]+r[:p];c=w[0]
        sides=[]
        for j,(u,k) in enumerate(zip([w[1:d],w[d+1:]],kids)):
            other=[a for i,a in enumerate(ws[:-1]) if bool(m&(1<<i))==(j==0)]
            seg=necklace(u);terms=orient(k[1],factors(k,contract),([seg] if seg else [])+other)
            if seg:
                g=conjugator(terms.pop(0),reduce(u));terms=[conjugate(a,g) for a in terms]
            else:assert not reduce(u)
            sides.append((other,terms))
        a,left=sides[0];b,right=sides[1]
        # w = c U c^-1 V. Rows in 'left' multiply to U^-1.
        left=[reduce(c+t+inverse(c)) for t in left]
        terms=orient([r]+b+a,[w]+right+left,ws)
    assert len(terms)==len(ws) and not reduce(''.join(terms))
    for a,b in zip(ws,terms):conjugator(a,b)
    return terms

def get(words,split,contract,seconds=None):
    fields=subprocess.check_output([split],input=' '.join(words)+'\n',env=dict(os.environ,AK_SPLIT_PROOF='1'),text=True,timeout=seconds).split(maxsplit=3)
    if fields[0]=='0':return None
    tree=json.loads(fields[3]);terms=orient(tree[1],factors(tree,contract),words)
    return dict(factors=terms,joins=int(fields[1]),splits=int(fields[2]))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);a=ap.parse_args()
    destination=a.work/'hybrid';src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    import hashlib,time
    from round22_ak3_hybrid import write,ident
    for p in sorted((a.work/'split-results').glob('*.json')):
        if not json.loads(p.read_text())['hit'] or (destination/'top'/p.name).exists():continue
        m,r,i=p.stem.split('-');e=menu(m,src[int(r)-1])[int(i)];ws=sorted(map(necklace,e['boundary']))
        key=ident(ws);start=time.monotonic()
        v=get(ws,a.work/'split2',a.work/'contract2')
        assert v
        write(destination/'nodes'/(key+'.json'),dict(method='split',words=ws,hit=True,seconds=time.monotonic()-start,**v))
        write(destination/'top'/p.name,dict(node=key,hit=True))
