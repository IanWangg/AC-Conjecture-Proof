"""Package and independently verify marked-subgroup sewings and fibre-square obstructions."""
from pathlib import Path
import argparse,json,gzip,subprocess
from collections import defaultdict
from round22_ak3_bundle import gzip_json,files,dump
from round22_ak3_shared import necklace,inverse,spherical_factors,conjugate,conjugator,reduce
from round22_ak3_menu import menu,signed_expansion
from round22_ak3_atlas import sew
from round22_ak3_branch import forced
from round22_ak3_orbits import orbit
from round22_ak3_disks_collect import digest
DATA=Path('certificates/round22_ak3_subgroups.json.gz')
def src():return [s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
def entry(name,source):
    m,r,i=name.split('-');pair=source[int(r)-1];return m,pair,menu(m,pair)[int(i)]
def terms_for(e,ws,state):
    bins=defaultdict(list)
    for u,v in zip(ws,state):bins[u].append(v)
    return [bins[necklace(u)].pop() for u in e['boundary']]
def marked_nodes(directory,starts):
    nodes={}
    def include(h):
        if h in nodes:return
        v=json.loads((directory/'nodes'/(h+'.json')).read_bytes());nodes[h]=v
        if v.get('pinch'):return
        if 'inverse_from' in v:include(v['inverse_from'])
        for row in v.get('steps',[]):
            sub,aa,bb,M=sew(v['words'],row)
            if M:include(digest(sub))
        if 'returns' in v:
            from round22_ak3_disk_atlas import parts
            for cut in v['returns']:
                A,B,*_=parts(v['words'],*v['pivot'],*cut)
                include(digest(A));include(digest(B))
    for h in starts:include(h)
    return nodes
def collect(w):
    source=src();out={};parts=files(w/"components-five")
    for scope in ['higher','five']:
        group=files(w/('orbit-'+scope))
        for name,v in group.items():
            m,pair,e=entry(name,source);folder='high-contract' if scope=='higher' else 'five-hits'
            tree=json.loads((w/folder/(name+'.json')).read_bytes())['witness']
            v['terms']=tree if isinstance(tree,list) else spherical_factors(e['boundary'],tree)
        out['orbit-'+scope]=group
    for folder in ['atlas-higher','atlas-five','pinch-higher','pinch-five']:
        roots=files(w/folder/'top');nodes={}
        starts=[z['root'] for z in roots.values()]
        starts.extend(q['node'] for z in roots.values() for q in z.get('pinches',[]))
        if folder=='pinch-five':starts.extend(chart['node'] for cs in parts.values() for chart in cs.values())
        nodes=marked_nodes(w/folder,starts)
        out[folder]=dict(roots=roots,nodes=nodes)
    out["components-five"]=parts
    gzip_json(DATA,out)
def restore(w):
    b=json.loads(gzip.decompress(DATA.read_bytes()))
    for folder,z in b.items():
        if folder=='components-five':
            for k,v in z.items():dump(w/folder,k,v)
        elif folder.startswith('orbit'):
            for k,v in z.items():
                v=dict(v);v.pop('terms');dump(w/folder,k,v)
        else:
            for k,v in z['roots'].items():dump(w/folder/'top',k,v)
            for k,v in z['nodes'].items():dump(w/folder/'nodes',k,v)
def verify(w,full,scopes=None,bundle=None,entry_lookup=entry):
    b=json.loads(gzip.decompress(DATA.read_bytes())) if bundle is None else bundle
    source=src();jobs=[];target=[];sewn=[];goals=[];counts={}
    def test(m,e,terms,claimed=None):
        z=orbit(m,e,terms);old=signed_expansion(m,e['first_receiver'],e['signs'])
        if claimed:
            for k in ('vertices','rank','positive_edges','coefficients','histories'):
                assert json.loads(json.dumps(z[k]))==claimed[k]
        for h in z['histories']:
            s=''.join('+' if n==1 else '-' for n in h['signs'])
            jobs.append(' '.join([m,str(e['first_receiver']),s,old,*terms]));target.append([z['vertices'],z['rank'],int(h['compatible'])])
        return {''.join('+' if n==1 else '-' for n in v['signs']):int(v['compatible']) for v in z['histories']}
    for folder in ('orbit-higher','orbit-five'):
        for name,item in b[folder].items():
            m,pair,e=entry_lookup(name,source);tt=item['terms'];assert not reduce(''.join(tt))
            for u,t in zip(e['boundary'],tt):conjugator(u,t)
            test(m,e,tt,item)
    for fname in Path('certificates').glob('round22_ak3_*controls.json'):
        for m,v in json.loads(fname.read_bytes()).items():
            pair=v['certificate']['start'];ops=v['operations'];signs=[q[1] for q in ops];word=signed_expansion(m,0,signs)
            e=next(z for z in menu(m,pair) if z['first_receiver']==0 and sorted(signed_expansion(m,0,z['signs']))==sorted(word))
            rows=[[u] for u in pair]
            for i,s,t in ops:
                d=rows[1-i] if s==1 else [inverse(u) for u in rows[1-i][::-1]]
                rows[i]+=[conjugate(u,t) for u in d]
            from round22_ak3_shared import reorder
            raw=signed_expansion(m,0,e['signs']);terms=reorder(word,rows[i],raw)+[inverse(reduce(''.join(rows[i])))]
            assert not reduce(''.join(terms))
            out=test(m,e,terms);assert out[''.join('+' if n==1 else '-' for n in signs)]==1
    checks=[]
    for folder in ['atlas-higher','atlas-five','pinch-higher','pinch-five']:
        if scopes and folder not in scopes:continue
        obj=b[folder];nodes=obj['nodes'];counts[folder]=len(obj['roots'])
        for h,v in nodes.items():
            ws=v['words'];assert digest(ws)==h
            if v.get('pinch'):continue
            vals=[len(ws),*ws,len(v['states']),*(s for t in v['states'] for s in t),len(v.get('steps',[]))]
            for t in v['states']:assert [necklace(u) for u in t]==ws
            if 'inverse_from' in v:
                old=nodes[v['inverse_from']]
                assert sorted(necklace(inverse(t)) for t in old['words'])==ws
                assert sorted(tuple(sorted(inverse(t) for t in st)) for st in old['states'])==sorted(tuple(sorted(st)) for st in v['states'])
                assert 'inverse_from' not in old
                vals.extend(['I',len(old['states']),*(t for st in old['states'] for t in st)])
                sewn.append(' '.join(map(str,vals)));goals.append(len(v['states']));continue
            for choice in v.get('steps',[]):
                sub,aa,bb,M=sew(ws,choice);assert M or folder.startswith('pinch-')
                states=nodes[digest(sub)]['states'] if M else []
                vals.extend([*choice,len(states),*(s for t in states for s in t)])
            if 'returns' in v:
                from round22_ak3_disk_atlas import parts
                wi,p=v['pivot'];vals.extend(['R',len(v['returns'])])
                for cut in v['returns']:
                    A,B,*_=parts(ws,wi,p,*cut);L=nodes[digest(A)]['states'];R=nodes[digest(B)]['states']
                    vals.extend([wi,p,*cut,len(L),len(R),*(t for st in L+R for t in st)])
                # Independently enumerate ordinary subsets, using only a canonical
                # mask for each multiset of identical cuffs.
                from itertools import combinations
                from collections import Counter
                from round22_ak3_menu import exponents
                rim=ws[wi][p:]+ws[wi][:p];other=list(ws[:wi])+list(ws[wi+1:])
                opts=[]
                for d in range(1,len(rim)):
                    if rim[0]!=rim[d].swapcase():continue
                    ans={}
                    for k in range(1,len(other)):
                        for sel in combinations(range(len(other)),k):
                            key=tuple(other[i] for i in sel)
                            if key in ans or exponents(rim[1:d]+''.join(key))!=(0,0):continue
                            ans[key]=sum(1<<i for i in sel)
                    opts.extend([d,mask] for mask in ans.values())
                if v['return_candidates']==0 and forced(ws,wi,p):opts=[]
                assert len(opts)==v['return_candidates']
                assert all(q in opts for q in v['returns'])
                if full:
                    positives=[];labels=[(necklace(u),necklace(inverse(u))) for u in v['pair']]
                    def decide(words):
                        outside=[q for q in words if not any(q in t for t in labels)]
                        if not outside:return True
                        assert len(outside)==1
                        cs=[sum(words.count(q) for q in t) for t in labels]
                        req=' '.join([*v['pair'],outside[0],*map(str,cs)])+'\n'
                        results=[subprocess.check_output([w/t],input=req,text=True).split()[0] for t in ('area','disk')]
                        assert results[0]==results[1];return results[0]=='1'
                    for cut in opts:
                        A,B,*_=parts(ws,wi,p,*cut)
                        if all(decide(k) for k in sorted((A,B),key=len)):positives.append(cut)
                    assert sorted(positives)==sorted(v['returns'])
            sewn.append(' '.join(map(str,vals)));goals.append(len(v['states']))
            if len(ws)==2:assert ws[1]==necklace(inverse(ws[0]));continue
            i,p=v['pivot'];assert p<0 or 'returns' in v or forced(ws,i,p)
            line=' '.join(map(str,[i,p,*ws]));expect=[i,p,v['candidates'],len(v['steps']),*(x for c in v['steps'] for x in c)]
            checks.append((line,expect))
        for name,v in obj['roots'].items():
            m,pair,e=entry_lookup(name,source);ws=sorted(map(necklace,e['boundary']));assert v['root']==digest(ws)
            if v.get('pinch'):continue
            if folder.startswith('pinch-'):
                # Enumerate submultisets directly, independently of the production
                # loop over balanced signed multiplicities.
                from collections import Counter
                from itertools import combinations
                from round22_ak3_menu import exponents
                rest=list(map(necklace,e['boundary'][:-1]));rim=necklace(e['boundary'][-1])
                candidates=set()
                for k in range(1,len(rest)+1):
                    for picked in combinations(range(len(rest)),k):
                        if exponents(''.join(rest[i] for i in picked))!=(0,0):continue
                        rem=tuple(sorted([rim]+[u for i,u in enumerate(rest) if i not in picked]))
                        candidates.add(rem)
                live=set()
                for rem in candidates:
                    row=' '.join(rem)+'\n'
                    if folder=='pinch-five':
                        cc=Counter(rem);cc[rim]-=1
                        budgets=[cc[necklace(u)]+cc[necklace(inverse(u))] for u in pair]
                        req=' '.join([*pair,rim,*map(str,budgets)])+'\n'
                        verdict=[subprocess.check_output([w/pr],input=req,text=True).split()[0] for pr in ('area','disk')]
                    else:
                        verdict=[subprocess.check_output([w/pr],input=row,text=True).split()[0] for pr in ('contract2','split2')]
                    assert verdict[0]==verdict[1]
                    if verdict[0]=='1':live.add(rem)
                assert live=={tuple(z['words']) for z in v['pinches']}
                for z in v['pinches']:
                    assert z['node']==digest(z['words']) and z['classes']==len(nodes[z['node']]['states'])
                    deleted=Counter(ws)-Counter(z['words'])
                    assert deleted==Counter(necklace(t) for u,n in zip(pair,z['removed']) for t in (u,inverse(u)) for _ in range(n))
            states=nodes[v['root']]['states'];assert len(states)==v.get('classes',v.get('nonempty_classes'))
            all_={}
            for state in states:
                for k,h in test(m,e,terms_for(e,ws,state)).items():all_[k]=all_.get(k,0)+h
            assert all_==v['compatible']
    if not scopes or 'pinch-five' in scopes:
        from collections import Counter
        for name,parts in b.get('components-five',{}).items():
            m,pair,e=entry_lookup(name,source);ws=sorted(map(necklace,e['boundary']));whole=Counter(ws)
            opposite=[Counter([necklace(u),necklace(inverse(u))]) for u in pair]
            both=opposite[0]+opposite[1]
            expect=dict(A=opposite[0],B=opposite[1],AB=both,minusAB=whole-both,minusA=whole-opposite[0],minusB=whole-opposite[1],root=whole)
            for k,z in parts.items():
                assert Counter(z['words'])==expect[k] and digest(z['words'])==z['node']
                states=b['pinch-five']['nodes'][z['node']]['states'];assert len(states)==z['classes']
                if 'compatible' in z:
                    vals=Counter()
                    for st in states:vals.update(test(m,e,terms_for(e,ws,st)))
                    assert dict(vals)==z['compatible']
    for prog,arr,expected,encode in [('orbitcheck',jobs,target,lambda s:list(map(int,s.split()))),('sewcheck',sewn,goals,int)]:
        for j in range(0,len(arr),200):
            lines=subprocess.check_output([w/prog],input='\n'.join(arr[j:j+200])+'\n',text=True).splitlines()
            assert list(map(encode,lines))==expected[j:j+200],(prog,j)
    if full:
        lines=[s for s,v in checks]
        for prog in ['split','joins']:
            proc=subprocess.Popen([w/'atlasbin',prog],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
            for line,v in checks:
                proc.stdin.write(line+'\n');proc.stdin.flush();assert list(map(int,proc.stdout.readline().split()))==v
            proc.stdin.close();assert proc.wait()==0
    print(json.dumps(dict(atlases=counts,marked_lists=len(sewn),signed_tests=len(jobs),live_sewings_recomputed=bool(full))))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);a=ap.add_mutually_exclusive_group()
    a.add_argument('--restore',action='store_true');a.add_argument('--verify',action='store_true');ap.add_argument('--full',action='store_true');ap.add_argument('--scopes',nargs='+',choices=['atlas-higher','atlas-five','pinch-higher','pinch-five']);v=ap.parse_args()
    if v.restore:restore(v.work)
    elif v.verify:verify(v.work,v.full,v.scopes)
    else:collect(v.work)
