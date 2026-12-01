"""Audit every sector in which fewer than two intervals are known to have six edges."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys,json,subprocess
from round23_ak3_layers import initial
from round23_ak3_one_arm import reindex
from round23_ak3_directed import setup
from round22_ak3_component_rules import graphs
from round23_ak3_borders import solve
from round22_ak3_shared import inverse

def parse(s):
    t=s.split();return int(t[0]),[(int(a),int(b),p,q) for a,b,p,q in zip(t[1::4],t[2::4],t[3::4],t[4::4])]
def join(flags,arms):return ' '.join(map(str,[flags,*(x for arm in arms for x in arm)]))
def short_sector(arms):return sum(len(l)+(len(r) if r!='.' else 0)>=6 for a,b,l,r in arms)<2
def next_sectors(mask,arms):
    # Use the first shortest unfixed collar, matching the archive's deterministic index.
    ends=[(len(l),j) for j,(_,_,l,r) in enumerate(arms) if r!='.' and len(l)<3]
    if not ends:return
    _,j=min(ends);a,b,l,r=arms[j]
    for M in ('','x','X','y','Y'):
        z=l+M+inverse(r)
        if all(c!=d.swapcase() for c,d in zip(z,z[1:])):
            v=arms[:];v[j]=a,b,z,'.';yield v
    for c,d in product('xXyY',repeat=2):
        if c!=l[-1].swapcase() and d!=r[-1].swapcase():
            v=arms[:];v[j]=a,b,l+c,r+d;yield v

def check(w,ch,name,mid):
    dest=w/'tree-bounds'/f'{name}.{mid}';dest.mkdir(parents=True,exist_ok=True)
    folder=w/'layers'/f'{name}.{mid}'
    m,e,gs=graphs(ch,name);base,ts=setup([gs[k][0] for k in ('minusAB','A','B')],m,e)
    front=set(initial(w/f'{name}.live.{mid}'));records=[];remaining=[]
    for depth in range(8):
        file=folder/f'{depth}.out'
        if not front:break
        if not file.exists():raise RuntimeError(f'production layer pending: {file}')
        expect={}
        # Match the production input's incoming sign bits to the independently generated set.
        with (folder/f'{depth}.in').open() as inputs,file.open() as results:
            for s,o in zip(inputs,results):
                s=s.strip()
                if s in front:expect[s]=o.strip()
        assert len(expect)==len(front)
        marker=dest/f'{depth}.check'
        if not marker.exists():
            keys=sorted(front);chunk=800
            for k in range(0,len(keys),chunk):
                ks=keys[k:k+chunk]
                out=subprocess.check_output([w/'tracks-check',w/(name+'.audit'),'3'],input='\n'.join(ks)+'\n',text=True).splitlines()
                assert out==[expect[s] for s in ks]
            marker.write_text(str(len(keys)))
        else:assert marker.read_text()==str(len(front))
        nxt=set();passed=0;exits=Counter()
        for z in expect.values():
            flags,arms=parse(z)
            if not flags:continue
            passed+=1;children=list(next_sectors(flags,arms))
            if children:
                for ar in children:
                    if short_sector(ar):nxt.add(join(flags,ar))
            elif short_sector(arms):
                unknown=[j for j,arm in enumerate(arms) if arm[3]!='.']
                if not unknown:remaining.append(z);exits['fixed']+=1;continue
                assert len(unknown)==1
                j=unknown[0]
                # Both border engines are checked by the checkpointed one-arm driver.
                import hashlib
                sha=hashlib.sha256((name+str(mid)+z).encode()).hexdigest()
                path=w/'one-arm'/(sha+'.json')
                if not path.exists():
                    adj,rule,arm,cut,raw=reindex(base,ts,arms,j)
                    a,b,p,q=arm;ip=dest/'test.in';ip.write_text(f'{a} {b} {p} {q} {flags}\n')
                    cpp=list(map(int,subprocess.check_output([w/'borders-check',ip],input=raw,text=True).split()[4:]))
                    hits=solve(adj,rule,arm,cut,flags);bits=0
                    for bit,_,_ in hits:bits|=bit
                    assert cpp[-2:]==[len(hits),bits]
                    (w/'one-arm').mkdir(exist_ok=True)
                    path.write_text(json.dumps(dict(equation=name,middle=mid,sector=z,cpp=cpp,python=[len(hits),bits])))
                audit=json.loads(path.read_bytes())
                assert audit['cpp'][-2:]==audit['python'] and audit['sector']==z
                if audit['python'][-1]:remaining.append(join(audit['python'][-1],arms))
                exits['single']+=1
        records.append([depth,len(front),passed,len(nxt),dict(exits)])
        print(name,mid,*records[-1],flush=True);front=nxt
    assert not front
    (dest/'result.json').write_text(json.dumps(dict(layers=records,survivors=remaining)))
if __name__=='__main__':check(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]))
