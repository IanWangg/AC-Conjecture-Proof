"""Audit the case census, proof DAG, realization attempts and strict controls."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip,hashlib,json,os,subprocess
from pathlib import Path
from round22_ak3_bundle import CAT,BUNDLE,DETAIL,SUMMARY
from round22_ak3_menu import menu,census,signed_expansion,exponents
from round22_ak3_controls import MODES,short_abelian_orbits
from round22_ak3_shared import necklace,reduce,conjugator,audit,reorder
from round22_ak3_curvature_verify import check as curvature
from round21_ak3_four_products_verify import verify_receipt,primitive_cyclic_word,cyclic,replay,strict_control
from round22_ak3_prior import matches
from round22_ak3_bridge_scan import queries

def digest(words):return hashlib.sha256(' '.join(words).encode()).hexdigest()
def read(path):return json.loads(path.read_bytes())
def batch(binary,lines,flags=()):
    return subprocess.check_output([binary,*flags],input=''.join(s+'\n' for s in lines),text=True).splitlines()
def verify_integral(c,proof):
    n=len(c.m);dim=n+len(c.pairs)+1
    cols=[];hi=[]
    for ts,es,ex in c.cycles:
        col=Counter(ts);col[dim-1]=1
        for e in es:col[n+abs(e)-1]+=1 if e>0 else -1
        cols.append(col);hi.append(min([c.m[i] for i in ts]+([c.slack//ex] if ex else [])))
    def visit(t,low,high,target):
        if 'dual' in t:
            y=dict(t['dual']);assert len(y)==len(t['dual'])
            rhs=sum(y.get(i,0)*v for i,v in enumerate(target))
            upper=0
            for j,col in enumerate(cols):
                z=sum(y.get(i,0)*v for i,v in col.items())
                upper+=z*(high[j] if z>0 else low[j])
            assert rhs>upper;return
        j,k=t['cut'];assert low[j]<=k<high[j]
        bound=high.copy();bound[j]=k;visit(t['le'],low,bound,target)
        bound=low.copy();bound[j]=k+1;visit(t['gt'],bound,high,target)
    for v in range(c.T,c.total//c.L+1):
        visit(proof[str(v)],[0]*len(hi),hi,c.m+[0]*len(c.pairs)+[v])

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('work',type=Path)
    ap.add_argument('--full',action='store_true',help='rerun native split decisions on all ordinary direct leaves and campaigns, and both masked solvers')
    ap.add_argument('--workers',type=int,default=1);args=ap.parse_args()
    w=args.work;b=json.loads(gzip.decompress(BUNDLE.read_bytes()));d=json.loads(gzip.decompress(DETAIL.read_bytes()));s=read(SUMMARY)
    assert b['source_sha256']==hashlib.sha256(CAT.read_bytes()).hexdigest()
    src=[r.split() for r in CAT.read_text().splitlines()];nodes=b['nodes'];tasks=set()
    stats=Counter();corner_lines=[];corner_values=[];contacts=[];contact_values=[];maskdata=[];diskjobs=[];learnlines=[];learnvalues=[];newduals=[];newvalues=[]
    checked=set(); active=set()
    def visit(h):
        if h in checked:return
        assert h not in active, ('cyclic proof graph',h)
        active.add(h);v=nodes[h]
        for c in v.get('children',[]):visit(c)
        if 'child' in v:visit(v['child'])
        active.remove(h);checked.add(h)
    for h in nodes:visit(h)
    for h,v in nodes.items():
        ws=v['words'];assert sorted(map(necklace,ws))==ws and h==digest(ws)
        method=v['method'];stats[method]+=1
        if v['hit']:
            terms=v['factors'];assert len(terms)==len(ws) and not reduce(''.join(terms))
            for a,z in zip(ws,terms):conjugator(a,z)
        if method=='contract' and not v['hit']:
            assert 'split_joins' in v and 'splits' in v;tasks.add((tuple(ws),False))
        if method in ['curvature','mask','branch','circuits','links','arcs','capacities'] and not v['hit']:
            children=v['children'];assert all(not nodes[c]['hit'] for c in children)
            i,p=(-1,-1) if method!='branch' else (v['root'],-1 if v['endpoint'] is None else v['endpoint'])
            contacts.append(' '.join(map(str,[i,p,*ws])));contact_values.append(set(children))
            if method=='curvature':
                cert=v['dual'];total,_=curvature(ws,cert)
                corner_values.append(total);corner_lines.append(' '.join(map(str,[len(ws),*ws,cert['scale'],*cert['turn'],*cert['edge']])))
            if method=='mask':
                forbidden=curvature(ws,v['dual'],True) if v.get('dual') else []
                assert v['forbidden']==forbidden
                maskdata.append(' '.join(map(str,[len(ws),*ws,len(forbidden),*(j for pair in forbidden for j in pair)])))
        if method=='inclusion':
            from round22_ak3_dominance import mapped,signature
            child=nodes[v['child']];cc=Counter(necklace(mapped(u,*v['chart'])) for u in child['words']);out=Counter(ws)
            assert child['hit']==v['hit'] and signature(list(cc.elements()))==signature(ws)
            assert cc<=out if v['hit'] else out<=cc
        if method=='circuits':
            from round22_ak3_circuit_search import encode
            from round22_ak3_cycles import Circuits
            verify_integral(Circuits(ws,v['dual']),v['integer'])
            req=encode(ws,v['dual'],v['integer'])
            assert list(map(int,batch(w/'circuitcheck',[req])[0].split()))==[v['circuits'],v['leaves']]
        if method=='links' and not v['hit']:
            from round22_ak3_link_search import line
            from round22_ak3_lifted import Lifted
            model=Lifted(ws,v['dual'],v['rows']+1)
            assert model.solve(v['python_calls']+1) is None
            q=batch(w/'liftcheck',[line(ws,v['dual'])],[str(v['native_calls']+1),str(v['rows']+1)])
            assert q[0].split()[0]=='0'
        if method=='capacities' and not v['hit']:
            from round22_ak3_cap_search import run_steps,native
            from round22_ak3_integral import Diagram
            di=Diagram(ws);ok,lo,hi=run_steps(di,v['capacity'])
            native(ws,v['capacity'],lo,hi,ok,w/'caps')
            if ok:
                assert v['forbidden']==[list(p) for p,k in zip(di.pairs,hi) if not k]
                assert 'checks' in v
            else:assert 'checks' not in v
        if (method in ('arcs','learned_arcs') or method=='capacities' and 'checks' in v) and not v['hit']:
            from round22_ak3_link_search import line
            for prog,k in [('arcs','bands'),('surgery','surgery')]:
                z=v['checks'][k]
                banned=v.get('forbidden',[pair for _,ps in v.get('cuts',[]) for pair in ps])
                q=batch(w/prog,[line(ws,v['dual'],banned)],[str(z['calls']+1)]+(['transverse'] if z.get('transverse') else []))
                assert list(map(int,q[0].split()))==[0,z['calls'],z['joins']]
        if method=='disk':
            pair=v['source'];rim=v['rim'];na,nb=v['budget']
            (u,vv),(x,y)=map(exponents,pair);h,k=exponents(rim);det=u*y-vv*x
            assert abs(det)==1
            c=(-h*y+k*x)*det;delta=(vv*h-u*k)*det
            signs=[na+c,na-c,nb+delta,nb-delta];assert all(n>=0 and n%2==0 for n in signs)
            lab=[pair[0],pair[0][::-1].swapcase(),pair[1],pair[1][::-1].swapcase()]
            assert sorted(map(necklace,[w for n,w in zip(signs,lab) for _ in range(n//2)]+[rim]))==ws
            assert len(v['checks'])>=2 or v['hit']
            for prog,ch in v['checks'].items():
                assert ch['hit']==v['hit']
                if 'from_case' in ch:
                    key=ch['from_case'];md,r,j=key.split('-');orig=menu(md,src[int(r)-1])[int(j)]['boundary']
                    assert ws in (sorted(map(necklace,orig)),sorted(necklace(q[::-1].swapcase()) for q in orig))
                    peer=b['five'][key][prog]
                    assert all(ch[t]==peer[t] for t in ('hit','joins','splits','visits') if t in ch)
                if prog in ('area','disk'):
                    diskjobs.append((prog,' '.join([*pair,rim,str(na),str(nb)]),v['hit']))
                elif prog=='packed':
                    rw=necklace(rim);others=list(ws);others.remove(rw)
                    diskjobs.append(('packed2',' '.join(others+[rw]),v['hit']))
                else:
                    diskjobs.append((prog+'2',' '.join(ws),v['hit']))
        if method=='marking':
            from round22_ak3_marking import apply
            mapped=sorted(necklace(apply(s,v['steps'])) for s in ws)
            assert digest(mapped)==v['child'] and nodes[v['child']]['hit']==v['hit']
            for word in ws:assert apply(apply(word,v['steps']),v['steps'][::-1].swapcase())==word
        if method in ('learned','learned_mask','learned_arcs') and not v['hit']:
            assert not v['hit'] and all(not nodes[c]['hit'] for c in v['children'])
            assert v['children']==v['dipoles']+[c for c,_ in v['cuts']]
            contacts.append(' '.join(map(str,[-1,-1,*ws])));contact_values.append(set(v['dipoles']))
            pairs=[p for _,sites in v['cuts'] for p in sites]
            assert len(set(map(tuple,pairs)))==len(pairs)
            line=' '.join(map(str,[len(ws),*ws,len(pairs),*(i for pair in pairs for i in pair)]))
            learnlines.append(line);learnvalues.append([c for c,ps in v['cuts'] for p in ps])
            if method=='learned':
                dual=v['dual'];total,_=curvature(ws,dual,forbidden=pairs)
                newduals.append(line+' '+' '.join(map(str,[dual['scale'],*dual['turn'],*dual['edge']])))
                newvalues.append(total)
            elif method=='learned_mask':maskdata.append(line)
        assert (v['hit'] or method in ['contract','curvature','branch','mask','marking','learned','learned_mask','learned_arcs','disk','circuits','links','arcs','capacities','inclusion'])
    for binary,lines,expected,flags,decode in [
        ('dual',newduals,newvalues,['--forbids'],int),
        ('learncheck',learnlines,learnvalues,[],lambda line:[digest(ws) for ws in json.loads(line)])]:
        for i in range(0,len(lines),100):
            assert list(map(decode,batch(w/binary,lines[i:i+100],flags)))==expected[i:i+100],(binary,i)

    for binary,lines,expected,decode in [
        ('dual',corner_lines,corner_values,int),
        ('contacts',contacts,contact_values,lambda line:{digest(ws) for ws in json.loads(line)})]:
        for i in range(0,len(lines),500):
            assert list(map(decode,batch(w/binary,lines[i:i+500])))==expected[i:i+500],(binary,i)
    counts={};(w/'low').write_text('\n'.join(' '.join(pair) for pair in src[:9])+'\n')
    for scope,table in s['tables'].items():
        for mode,summary in table.items():
            indices=range(1,10) if scope=='five' else range(10,69 if mode=='AAA' else 85)
            census_rows=[];count=Counter()
            for r in indices:
                rc=Counter()
                for j,e in enumerate(menu(mode,src[r-1])):
                    name=f'{mode}-{r:02}-{j:02}';ws=e['boundary'];census_rows.append(ws)
                    assert primitive_cyclic_word(ws[-1]) and exponents(''.join(ws))==(0,0)
                    entry=b[scope].get(name,{})
                    rc['menu']+=1
                    vals=[entry[t]['hit'] for t in ('contract','split','area','disk','packed') if t in entry]
                    node=None
                    if 'node' in entry:
                        assert entry['node']==digest(sorted(map(necklace,ws)))
                        node=nodes[entry['node']];vals.append(node['hit'])
                    if not vals:continue
                    assert len(set(vals))==1;hit=vals[0];rc['decided']+=1;rc['hits']+=hit
                    verified=bool(node or 'contract' in entry and ('split' in entry or hit))
                    rc['verified']+=verified
                    if 'contract' in entry and 'split' in entry:tasks.add((tuple(ws),hit))
                    if not hit:continue
                    proof=entry.get('contract',{}).get('witness')
                    if not proof and node:proof=reorder(node['words'],node['factors'],list(map(necklace,ws)))
                    if proof:
                        audits=audit(src[r-1],mode,e,proof)
                        kept=d['witness_gluing'][name]
                        assert len(kept)==len(audits)
                        for a,z in zip(audits,kept):
                            assert list(a['signs'])==z['signs'] and a['lift']==z['lift'] and a['distinct_classes']==z['distinct_classes']
                        rc['replayed']+=1
                expect=summary['rows'][str(r)]
                for k in ['menu','decided','hits','verified','replayed']:assert rc[k]==expect.get(k,0),(mode,r,k)
                count.update(rc)
            if scope=='five':
                raw=subprocess.check_output([w/'five',mode,w/'low','1'],env=dict(os.environ,AK_MENU='1'),text=True)
                assert [json.loads(t) for t in raw.splitlines()]==census_rows
            counts[mode]=dict(count)
    for mode,raw in b['round21'].items():
        verify_receipt(raw,[tuple(p) for p in src[9:]])
        for r,row in enumerate(raw['rows'],10):
            seen={(v['first_receiver'],tuple(v['multiplicities'])) for v in row['hits']}
            checked={(e['first_receiver'],tuple(e['multiplicities'])) for j,e in enumerate(menu(mode,src[r-1]))
                     if b['higher'][f'{mode}-{r:02}-{j:02}']['split']['hit']}
            assert seen==checked
        strict_control(mode)
    for mode,raw in b.get('round21_partial',{}).items():
        ids=sorted(map(int,raw));receipt={'mode':mode,'rows':[raw[str(i)] for i in ids]}
        verify_receipt(receipt,[tuple(src[i-1]) for i in ids])
        for i in ids:
            seen={(v['first_receiver'],tuple(v['multiplicities'])) for v in raw[str(i)]['hits']}
            checked={(e['first_receiver'],tuple(e['multiplicities'])) for j,e in enumerate(menu(mode,src[i-1])) if b['higher'][f'{mode}-{i:02}-{j:02}']['contract']['hit']}
            assert seen==checked
    for k,v in b.get('round21_cases',{}).items():
        assert v['hit']==b['higher'][k]['contract']['hit'] and v['contractions']>0
    for k,v in b.get('round21_charts',{}).items():
        from round22_ak3_marking import apply
        a,c=v['signed'];chart=str.maketrans('xXyY',a+a.swapcase()+c+c.swapcase())
        assert [necklace(apply(u,v['nielsen']).translate(chart)) for u in v['source']]==v['chart']
        old=menu('ABA',v['source'])[v['index']];new=menu('ABA',v['chart'])[v['index']]
        assert [necklace(apply(u,v['nielsen']).translate(chart)) for u in old['boundary']]==list(map(necklace,new['boundary']))
        assert v['hit']==b['higher'][k]['contract']['hit']
    prior=read(Path('results/round22_ak3_prior_transfers.json'))
    assert list(map(list,matches(src)))==prior['edges']
    assert [list(map(int,r.split())) for r in batch(w/'prior',[' '.join(p) for p in src])]==prior['edges']
    from round22_ak3_ambient import run as ambient_run
    ambient=read(Path('results/round22_ak3_ambient.json'))
    assert json.loads(json.dumps(ambient_run(src)))==ambient
    raw=[list(map(int,line.split())) for line in batch(w/'ambient',[' '.join(p) for p in src])]
    assert raw==[[int(k=='one'),*edge] for k in ['zero','one'] for edge in ambient[k]]
    for path in Path('certificates').glob('round22_ak3_*controls.json'):
        obj=read(path);assert set(obj)==set(MODES)
        key,short=short_abelian_orbits()
        for mode,item in obj.items():
            cert=item['certificate'];assert replay(cert)==item['replay'] and cert['target']==['x','y']
            assert sum(m['op']=='multiply' for m in cert['moves'])==5
            assert all(not primitive_cyclic_word(cyclic(v)) for v in cert['start'])
            if 'minimum' in path.name:assert key(list(map(exponents,cert['start']))) not in short
    for folder,items in d.items():
        if folder.startswith('bridge'):
            for key,item in items.items():
                other=folder.split('-')[0]+('-split' if folder.endswith('-contract') else '-contract')
                peer=d.get(other,{}).get(key)
                if peer:
                    for z in ['query','cap','hit','tested','positive_suffix']:assert item[z]==peer[z]
    if args.full:
        def replay_task(job):
            binary,line,hit=job
            out=batch(w/binary,[line]);assert bool(int(out[0].split()[0]))==hit
        jobs=[('split2',' '.join(ws),hit) for ws,hit in sorted(tasks)]
        jobs.extend(diskjobs)
        jobs += [(binary,line,False) for line in maskdata for binary in ('mask','colour')]
        with ThreadPoolExecutor(args.workers) as pool:
            for _ in pool.map(replay_task,jobs):pass
    print(json.dumps(dict(equations=counts,proof_nodes=stats,checked_duals=len(corner_lines),checked_branches=len(contacts),
                          masked=len(maskdata),native_jobs=len(tasks) if args.full else 0),indent=1))
if __name__=='__main__':main()
