"""Certify the additional AAABAA profile, keeping every unfinished shape open."""
from collections import Counter,defaultdict
from pathlib import Path
import json,sys
from round23_ak3_layers import initial,children
from round23_ak3_switch_positive_sign import children as independent_children
from round23_ak3_switch_bridges import configurations
from round23_ak3_tree_bound import parse
def collect(w):
    def read(f):return json.loads(f.read_bytes())
    root=w/'switch-atlas';menu=read(root/'4/menu.json');top=read(root/'4/top-verified.json')
    assert top['top_states']==323 and top['pieces']=={'r-3-11':323,'r-3-9':23,'r-3-7':1,'b-0-1':1,'b-0-2':2}
    z={};good=True
    for i in (4,5):
        d=root/str(i);charts={};total=0
        for k,(u,v),m in configurations(w,i):
            total+=1;port=d/'ports-3'/(k+'.json');mac=d/'word-actions'/(k+'.json');audit=d/'bridge-audit'/(k+'.json')
            if not all(p.exists() for p in (port,mac,audit)):continue
            p,a,b=map(read,(port,mac,audit))
            assert sorted(p['hit'])==sorted(b['exact_hits']) and a['sectors']==b['macro_tests']==len(p['open']) and sorted(a['surviving'])==sorted(b['native_live'])
            if i==4:ct=top['two_piece_contacts'][k]
            else:
                c=read(d/'vertices'/(k+'.json'));assert c['hits']==0;ct=c['tests']//c['patterns']
            charts[k]=dict(contacts=ct,collar_sectors=a['sectors'],terminal=len(a['surviving']),literal_hits=len(p['hit']))
        good&=len(charts)==total and all(not r['terminal'] and not r['literal_hits'] for r in charts.values())
        z[i]=dict(total=total,paired=charts)
    d=root/'6';pats=list(read(d/'signs.json'));representatives=read(d/'fourth.json');names=list(representatives)
    two_piece=bool(good);verified_ports=(d/'checked.json').exists();good&=verified_ports
    masks=set(names);result={};portvals=read(d/'checked.json') if verified_ports else {}
    absorbed=defaultdict(list)
    for line,vals in read(d/'absorbed.json').items():absorbed[line.split(' ',1)[1]].append((parse(line)[0],vals))
    for mid in (1,2,-1,0):
        full={}
        r=d/f'fourth-{mid}.verdict'
        if r.exists():
            src=(d/f'fourth-{mid}.sectors').read_text().splitlines();dst=r.read_text().splitlines();assert len(src)==len(dst)
            for a,b in zip(src,dst):
                ma,ar=parse(a);mb,br=parse(b);assert ar==br and not mb&~ma;full[a.split(' ',1)[1]]=(ma,mb)
        per={};still=set()
        for kind in ('single','double'):
            for method in ('cpp','rust'):
                N=2 if mid==0 else 1;count=0;tested=0;end=[];complete=True;checkpoints=[]
                seeds=list(initial(d/f'base.live.{mid}')) if (d/f'base.live.{mid}').exists() else []
                for b in range(N):
                    folder=d/f'{mid}-{kind}-{method}-{b}-{N}-D2';f=folder/'summary.json'
                    if not f.exists():complete=False;continue
                    rec=read(f);current=seeds[b::N]
                    for j,lv in enumerate(rec['levels']):
                        inp=(folder/f'{j}.in').read_text().splitlines();assert sorted(current)==sorted(inp)
                        active=inp
                        for suff in ('coarse','out') if kind=='double' and mid in (-1,0) else ('coarse',):
                            if not active:break
                            vals=(folder/f'{j}.{suff}').read_text().splitlines();assert len(vals)==len(active)
                            for a,t in zip(active,vals):
                                u,ar=parse(a);v,bs=parse(t);assert ar==bs and not v&~u
                            active=[l for l in vals if parse(l)[0]]
                        nxt=[]
                        for l in active:
                            fl,ar=parse(l);ch=independent_children(ar,2,fl) if method=='cpp' else list(children(l,2))
                            if ch:nxt.extend(ch)
                        assert lv[:3]==[len(inp),len(active),len(nxt)]
                        tested+=len(inp);current=nxt
                    complete&=rec['complete'] and not current;count+=len(seeds[b::N]);end+=rec['terminal'];checkpoints.append(len(rec['levels']))
                    # Independently reconstruct all terminal leaves, including early fixed-arm children.
                    leaves=[]
                    for j in range(len(rec['levels'])):
                        q=folder/f'{j}.out' if kind=='double' and mid in (-1,0) else folder/f'{j}.coarse'
                        if q.exists():
                            for l in q.read_text().splitlines():
                                fl,ar=parse(l)
                                if fl and not independent_children(ar,2,fl):leaves.append(l)
                    assert sorted(leaves)==sorted(rec['terminal'])
                remain=set()
                for line in end:
                    flag,ar=parse(line);shape=line.split(' ',1)[1]
                    possible={k for k in names if flag>>pats.index(k[:3])&1}
                    if shape in full:
                        mask,out=full[shape]
                        possible={k for k in possible if not mask>>names.index(k)&1 or out>>names.index(k)&1}
                    if shape in absorbed:
                        for checked,hits in absorbed[shape]:
                            possible={k for k in possible if not checked>>pats.index(k[:3])&1 or k[:3] in hits}
                    remain.update(possible)
                if not complete:remain=set(names)
                still.update(remain);per[kind+'/'+method]=dict(complete=complete,seed_count=count,tested=tested,terminal_count=len(end),levels_per_shard=checkpoints,unresolved_classes=sorted(remain))
        layers={};fullmask=(1<<len(names))-1
        if mid==0 and (d/'full-ports-verified.json').is_file():
            evidence=read(d/'full-ports-verified.json');starts=list(initial(d/'fourth.live.0'))
            assert evidence==[118564,len(starts)];fullmask=0
            for b in range(4):
                f=d/f'full-{b}-4-D2';level=0;front=starts[b::4];end=[];ledger=[]
                while front and (f/f'{level}.tracks-check').is_file():
                    original=(f/f'{level}.in').read_text().splitlines();assert sorted(front)==sorted(original)
                    xs=(f/f'{level}.traffic').read_text().splitlines();assert xs==(f/f'{level}.tracks-check').read_text().splitlines() and len(xs)==len(front)
                    nxt=[]
                    for a,y in zip(original,xs):
                        u,ar=parse(a);v,bs=parse(y);assert ar==bs and not v&~u
                        if not v:continue
                        ch=independent_children(ar,2,v);assert sorted(ch)==sorted(children(y,2))
                        if ch:nxt.extend(ch)
                        else:end.append(y)
                    ledger.append([len(front),sum(bool(parse(y)[0]) for y in xs),len(nxt)])
                    level+=1;front=nxt
                flag=0
                for row in front+end:
                    v,ar=parse(row);shape=row.split(' ',1)[1]
                    if shape in absorbed:
                        for tested,hits in absorbed[shape]:
                            for j,k in enumerate(names):
                                if tested>>pats.index(k[:3])&1 and k[:3] not in hits:v&=~(1<<j)
                    flag|=v
                fullmask|=flag;layers[str(b)]=dict(levels=level,checked_levels=ledger,unchecked=len(front),terminal=len(end),remaining_mask=flag)
            still={k for j,k in enumerate(names) if k in still and fullmask>>j&1}
        result[str(mid)]=dict(partitions=per,unresolved_classes=sorted(still),fourth_sectors=len(full),full_layers=layers)
        masks-=still
    exclude=sorted(s for k in masks for s in representatives[k]['histories']) if good else []
    from round23_ak3_circle_audit import run as check_circles
    ret=dict(lap_check=check_circles(w,6),query=menu['query'],top=top['top_states'],two_component=z,contacts_enumerated=read(root/'5/extra.json')['counts'],
             port_audit=portvals,three_component=result,complete_two_component=two_piece,excluded=exclude,sign_classes=representatives,absorbed=absorbed)
    (w/'extra-profile-summary.json').write_text(json.dumps(ret,indent=2));print('entire signed histories closed',exclude,'port audit',verified_ports)
if __name__=='__main__':collect(Path(sys.argv[1]))
