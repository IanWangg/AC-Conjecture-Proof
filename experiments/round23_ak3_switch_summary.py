"""Verify the scope of the single-switch marked results before promoting signed histories."""
from pathlib import Path
import json,sys
from round23_ak3_switch_bridges import configurations
def build(w):
    z={};resolved=[]
    for i in (1,0,2):
        d=w/'switch-atlas'/str(i);read=lambda f:json.loads((d/f).read_bytes())
        top=read('top-verified.json') if i!=2 else None
        if top:
            menu=read('menu.json');signs=sorted(s for m,r,k,f,ss in menu['labels'] for s in ss)
            assert len(signs)==len(set(signs)) and len(signs)==(12 if i==0 else 18)
        else:signs=[]
        cfg=[a for a,b,c in configurations(w,i)];macro=read('macro.json');charts={}
        for k in cfg:
            f=d/'bridge-audit'/(k+'.json')
            if not f.exists() or k not in macro:continue
            a=json.loads(f.read_bytes());p=read('ports-3/'+k+'.json')
            assert a['exact_hits']==p['hit'] and sorted(a['native_live'])==sorted(macro[k]['surviving']) and a['macro_tests']==macro[k]['sectors']==len(p['open'])
            if top:contact=top['two_piece_contacts'][k]
            else:
                v=read('vertices/'+k+'.json');assert v['hits']==0 and v['tests']%v['patterns']==0;contact=v['tests']//v['patterns']
            charts[k]=dict(contacts=contact,finite=sum(a['counts'][1]),collars=sum(a['counts'][0]),whole_word_sectors=a['macro_tests'],hits=len(p['hit']),unresolved=len(a['native_live']))
        ready=len(charts)==len(cfg) and all(not r['hits'] and not r['unresolved'] for r in charts.values())
        z[str(i)]=dict(signs=signs,pieces=top['pieces'] if top else None,charts=charts,all_two_piece_cases_closed=ready)
        if i==1 and ready:
            assert top['pieces']=={'b-0-1':1,'r-3-8':1,'r-3-10':24}
            resolved.extend(signs)
    path=w/'switch-atlas/3/checked.json'
    z['3']=json.loads(path.read_bytes()) if path.exists() else {}
    from round23_ak3_layers import initial
    from round23_ak3_prefix_atlas import prefix
    base=w/'switch-atlas/3';present=True;positive={}
    from round23_ak3_circle_audit import run as check_circles
    z['3']['lap_check']=check_circles(w,3)
    classes=json.loads((base/'signs.json').read_bytes())
    for s in z['0']['signs']:
        assert any(sorted(s[:3])==sorted(t[:3]) and sorted(s[3:])==sorted(t[3:]) for t in classes['representatives'])
    for mid in (1,2):
        src=list(initial(base/f'base.live.{mid}'));reports=[]
        assert src==(base/f'start.{mid}').read_text().splitlines()
        for n in ('refined','check'):
            p=base/f'{n}.{mid}'
            if not p.exists():present=False;break
            rows=p.read_text().splitlines()
            assert len(rows)==len(src) and all(v=='0 '+s.split(' ',1)[1] for v,s in zip(rows,src));reports.append(len(rows))
        positive[str(mid)]=reports
    for mid in (0,-1):
        for v in ('native-positive','positive'):
            values=[]
            for i in range(2):
                d=base/f'{v}-{mid}-{i}-2';file=d/'summary.json'
                if not file.exists():present=False;continue
                r=json.loads(file.read_bytes());assert r['complete'] and not r['terminal'] and r['levels'][-1][1]==0
                src=[line for line in initial(base/f'base.live.{mid}') if int(line.split()[0])&1][i::2]
                assert len(src)==r['levels'][0][0];values.append(r['levels'])
            positive[f'{mid}/{v}']=values
    z['3']['positive_partition']=positive
    if present and z['0']['all_two_piece_cases_closed'] and z['2']['all_two_piece_cases_closed']:
        menu=json.loads((w/'switch-atlas/0/menu.json').read_bytes());extra=[s for m,r,id,f,ss in menu['labels'] for s in ss if prefix(m,s)=='+++']
        assert len(extra)==3;resolved.extend(extra)
    allcases=w/'switch-partitions.json'
    if allcases.exists() and present and z['0']['all_two_piece_cases_closed'] and z['2']['all_two_piece_cases_closed']:
        from round23_ak3_switch_partition_audit import verify
        verify(w);part=json.loads(allcases.read_bytes());assert len(part)==12 and all(t['terminal']==0 for t in part.values())
        z['3']['assignment_partitions']=part
        resolved=list(set(resolved)|set(z['0']['signs']))
    return dict(atlases=z,excluded=sorted(resolved))
if __name__=='__main__':
    w=Path(sys.argv[1]);out=build(w);(w/'switch-summary.json').write_text(json.dumps(out,indent=2));print(len(out['excluded']))
