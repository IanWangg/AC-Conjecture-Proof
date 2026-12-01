"""Replay marking masks and every child of the four complete AAABBB spelling partitions."""
from pathlib import Path
import json,sys,subprocess
from round23_ak3_layers import initial
from round23_ak3_tree_bound import join,parse
from round23_ak3_switch_positive_sign import children
def verify(w,rerun=False):
    d=w/'switch-atlas/3';stats={}
    for mid in (0,-1):
        stem=d/f'base.live.{mid}'
        for subset,bit in [('uniform',1),('single',2),('double',2)]:
            for implementation in ('cpp','rust'):
                N={'uniform':2,'single':1,'double':4}[subset]
                res=[];seeds=[join(bit,ar) for v in initial(stem) for m,ar in [parse(v)] if m&bit]
                for b in range(N):
                    if subset=='uniform':kind='native-positive' if implementation=='cpp' else 'positive';name=f'{kind}-{mid}-{b}-{N}';D=6
                    elif subset=='single':kind='cases' if implementation=='cpp' else 'audit';name=f'{kind}-{mid}-single-{b}-{N}';D=7
                    else:name=f'cases-{mid}-double-{b}-{N}-S6' if implementation=='cpp' else f'joint-audit-{mid}-{b}-{N}-D7';D=7
                    work=d/name;report=json.loads((work/'summary.json').read_bytes());assert report['complete'] and not report['terminal']
                    front=seeds[b::N];counts=[]
                    for j in range(len(report['levels'])):
                        inp=work/f'{j}.in';assert inp.read_text().splitlines()==front
                        ops=[]
                        if subset=='uniform':
                            if implementation=='cpp':ops=[('out','switch-period',[inp,'3','6'],d/'base.in')]
                            else:ops=[('out','switch-sweep-check',[d/'base.audit'],inp)]
                        elif implementation=='cpp':
                            ops=[('coarse','switch-select',[inp,'3','6',subset],d/'base.in')]
                            if subset=='double':ops.append(('anchor','switch-fork',[work/f'{j}.subset','6'],d/'base.in'))
                        elif subset=='single':ops=[('out','switch-sweep-check',[d/'base.audit','single'],inp)]
                        else:ops=[('switch-sweep-check','switch-sweep-check',[d/'base.audit','double'],inp),('switch-parallel-check','switch-parallel-check',[d/'base.audit'],None)]
                        active=front
                        for suf,exe,args,stdin in ops:
                            if not active:break
                            file=work/f'{j}.{suf}';lines=file.read_text().splitlines();assert len(lines)==len(active)
                            if suf=='anchor':assert args[0].read_text().splitlines()==active
                            if rerun:
                                text=stdin.read_text() if stdin else ''.join(v+'\n' for v in active)
                                actual=subprocess.check_output([w/exe,*args],input=text,text=True).splitlines()
                                assert actual==lines,(name,j,exe)
                            for src,dst in zip(active,lines):
                                mask,ar=parse(src);m,br=parse(dst);assert ar==br and m in (0,bit) and mask==bit
                            active=[q for q in lines if parse(q)[0]]
                        nxt=[]
                        for q in active:
                            mask,ar=parse(q);ch=children(ar,D,mask);assert ch;nxt.extend(ch)
                        counts.append([len(front),len(active),len(nxt)])
                        # Independent generation can order siblings differently.
                        if nxt:
                            nextfile=work/f'{j+1}.in';arr=nextfile.read_text().splitlines();assert sorted(nxt)==sorted(arr);nxt=arr
                        front=nxt
                    assert not front;res.append(counts)
                stats[f'{mid}/{subset}/{implementation}']=dict(starts=len(seeds),tests=sum(x[0] for v in res for x in v),shards=res,terminal=0)
    (w/'switch-partitions.json').write_text(json.dumps(stats,indent=2));print({k:v['tests'] for k,v in stats.items()})
if __name__=='__main__':verify(Path(sys.argv[1]),'--recheck' in sys.argv)
