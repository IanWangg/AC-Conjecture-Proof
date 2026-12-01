"""Recover signed, based factors from an unoriented two-face-budget recursion."""
from collections import Counter
from round22_ak3_shared import necklace,inverse,reorder,conjugate,conjugator,reduce
from round22_ak3_splits_replay import factors
from round22_ak3_menu import exponents
def recover(pair,tree,contract,goal):
    rel=[necklace(u) for w in pair for u in (w,inverse(w))]
    (x,y),(p,q)=map(exponents,pair);det=x*q-y*p
    def labels(w,a,b):
        u,v=exponents(w);h=(p*v-q*u)*det;k=(y*u-x*v)*det
        counts=[(a+h)//2,(a-h)//2,(b+k)//2,(b-k)//2]
        return [s for n,s in zip(counts,rel) for _ in range(n)]+([w] if w else [])
    def adjust(ls,ts,target):
        ls=list(map(necklace,ls));target=list(map(necklace,target))
        if Counter(ls)!=Counter(target):ls=[necklace(inverse(z)) for z in ls[::-1]];ts=[inverse(z) for z in ts[::-1]]
        return reorder(ls,ts,target)
    def rec(node):
        tag,w,a,b,*extra=node;ls=labels(w,a,b)
        if tag=='B':
            pool=Counter(ls);z=all(n==pool[necklace(inverse(u))] for u,n in pool.items())
            terms=factors(['Z' if z else 'L',ls,[]],contract)
        elif tag=='P':
            child=extra[0];ll,tt=rec(child);delta=Counter(ls)-Counter(ll)
            while delta:
                u=next(iter(delta));v=necklace(inverse(u));assert delta[v]
                ll.extend([u,v]);tt.extend([u,inverse(u)]);delta.subtract([u,v]);delta=+delta
            terms=adjust(ll,tt,ls)
        elif tag=='J':
            i,t,j,child=extra;u=w[i+1:]+w[:i+1];v=rel[t][j:]+rel[t][:j]
            merged=necklace(u+v);other=ls[:-1];other.remove(rel[t])
            tt=adjust(*rec(child),other+([merged] if merged else []))
            if merged:
                g=conjugator(u+v,tt.pop());u,v=conjugate(u,g),conjugate(v,g)
            terms=adjust(other+[w,rel[t]],tt+[u,v],ls)
        else:
            assert tag=='S';i,d,left,right=extra;r=w[i:]+w[:i];c=r[0]
            parts=[]
            for fragment,ch in [(r[1:d],left),(r[d+1:],right)]:
                z=necklace(fragment);ll=labels(z,ch[2],ch[3]);other=ll[:-1] if z else ll
                tt=adjust(*rec(ch),([z] if z else [])+other)
                if z:
                    g=conjugator(tt.pop(0),reduce(fragment));tt=[conjugate(t,g) for t in tt]
                parts.append((other,tt))
            (al,at),(bl,bt)=parts
            terms=adjust([r]+bl+al,[r]+bt+[reduce(c+t+inverse(c)) for t in at],ls)
        assert not reduce(''.join(terms))
        for u,t in zip(ls,terms):conjugator(u,t)
        return ls,terms
    return adjust(*rec(tree),goal)
if __name__=='__main__':
    import argparse,json,os,subprocess
    from pathlib import Path
    from round22_ak3_menu import menu
    from round22_ak3_disks_collect import dump,digest
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);w=ap.parse_args().work;dest=w/'hybrid'
    src=[s.split() for s in open('certificates/round18_ak3_c33_low20.tsv')]
    for file in sorted((w/'area-results').glob('*.json')):
        v=json.loads(file.read_bytes());top=dest/'top'/file.name
        if not v['hit'] or top.exists():continue
        m,r,i=file.stem.split('-');pair=src[int(r)-1];e=menu(m,pair)[int(i)];z=e['multiplicities'];ab=[sum(z[:2]),sum(z[2:])];rim=e['boundary'][-1]
        raw=subprocess.check_output([w/'area'],text=True,input=' '.join([*pair,rim,*map(str,ab)])+'\n',env=dict(os.environ,AK_AREA_PROOF='1')).split(maxsplit=4)
        assert raw[0]=='1';ws=sorted(map(necklace,e['boundary']));terms=recover(pair,json.loads(raw[4]),w/'contract2',ws);h=digest(ws)
        dump(dest/'nodes'/(h+'.json'),dict(method='area_witness',hit=True,words=ws,factors=terms,joins=int(raw[1]),splits=int(raw[2])))
        dump(top,dict(node=h,hit=True))
