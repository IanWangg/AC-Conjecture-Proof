"""Transport completed marked spherical families through reversal of the sphere orientation."""
from collections import defaultdict
from pathlib import Path
import argparse,json
from round22_ak3_shared import inverse,necklace
from round22_ak3_disks_collect import digest,dump
def transport(dest,ws):
    current=dest/'nodes'/(digest(ws)+'.json')
    if current.exists():return
    rev=tuple(sorted(necklace(inverse(u)) for u in ws))
    prior=dest/'nodes'/(digest(rev)+'.json')
    if not prior.exists():return
    obj=json.loads(prior.read_bytes())
    if obj.get('pinch'):return
    assert list(rev)==obj['words']
    result=[]
    for st in obj['states']:
        bins=defaultdict(list)
        for t in st:
            u=inverse(t);bins[necklace(u)].append(u)
        result.append([bins[u].pop() for u in ws])
    dump(current,dict(words=ws,inverse_from=digest(rev),states=result))
    return result
def sweep(work):
    from round22_ak3_atlas import execute
    from round22_ak3_disk_atlas import DiskAtlas
    from round22_ak3_menu import menu
    src=[r.split() for r in open('certificates/round18_ak3_c33_low20.tsv')]
    for folder in ['atlas-five','pinch-five']:
        dest=work/folder;accepted=[]
        for p in sorted((work/'five-hits').glob('*.json')):
            m,r,i=p.stem.split('-');e=menu(m,src[int(r)-1])[int(i)]
            if (dest/'top'/p.name).exists():continue
            words=tuple(sorted(map(necklace,e['boundary'])))
            states=transport(dest,words)
            if states is not None or (dest/'nodes'/(digest(words)+'.json')).exists():accepted.append(p.stem)
        if folder=='atlas-five':execute(work,work/'five-hits',dest,accepted,DiskAtlas)
        else:
            from round22_ak3_five_pinched_atlas import run
            run(work,accepted,True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('work',type=Path);sweep(p.parse_args().work)
