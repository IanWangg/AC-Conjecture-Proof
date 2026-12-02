"""Receiver-changing two-product joins for selected roots against the complete reverse side."""
import sys,json,subprocess,random
from pathlib import Path
from round01_ak3_archive import cyclic_word,cyclic_key,pair_key
from elementary_verify import inverse,reduce
ref={};exec(Path('experiments/round22_ak3_search_audit.py').read_text().split('w=Path(sys.argv[1])')[0],ref)
frame,images,orbit=(ref[k] for k in ('frame','images','orbit'))
w=Path(sys.argv[1]).resolve()
def rows(path):return [tuple(l.split()) for l in path.read_text().splitlines()]
def write(path,ps):path.write_text(''.join('\t'.join(p)+'\n' for p in ps))
def markings(r,path):
    keys=set()
    for p in rows(r):keys.update(orbit(frame(p)))
    write(path,sorted(keys))
def test(name,forward,r,marked):
    path=w/'two-input.tsv';write(path,forward)
    charts=[]
    for p in forward:
        for slot in (0,1):
            v=frame((p[slot],p[1-slot]))
            for donor in ('Y','y'):
                for last in ('X','x'):
                    charts.append(tuple(map(cyclic_key,images(images(v,'x'+donor,'y'),'x','y'+last))))
    ch=w/'two-charts.tsv';write(ch,charts)
    tmp=w/'two-answer.tmp'
    subprocess.run([w/'two',path,r,marked,ch,tmp],check=True)
    data=json.loads(tmp.read_text());data['sources']=forward
    assert (data['hits']>0)==(name=='control'),data
    dest=w/f'two-{name}.json';dest.write_text(json.dumps(data))
start=('xxYYY','xyxYXY')
u=cyclic_word(reduce(start[0]+'yyx'+start[1]+inverse('yyx')))
v=cyclic_word(reduce(start[1]+'xy'+inverse(u)+inverse('xy')))
r=w/'two-fixture.tsv';write(r,[pair_key(images((u,v),'y','xy'))])
m=w/'two-fixture-marked.tsv';markings(r,m)
test('control',[pair_key(start)],r,m)
r=w/'rplus.tsv';m=w/'two-markings.tsv'
if not m.exists():
    tmp=m.with_suffix('.tmp');markings(r,tmp);tmp.rename(m)
selected=[tuple(v[2]) for v in json.load(open('results/round22_ak3_search_batch.json'))['closest']]
for file in ('group-0.json','descent-pass-0.json','corridor-result.json','open-result.json'):
    selected += [tuple(v[2].split()) for v in json.load(open(w/file))['frame']['closest']]
selected.extend(pair_key(p) for p in rows(w/'seeds.tsv')[:9])
selected=list(dict.fromkeys(selected))
prefix='';size=2
if len(sys.argv)>2:
    prefix='extra-';size=8;used=set(selected);selected=[]
    for i,file in enumerate(('f0.tsv','corridor.tsv','open.tsv','descent-pass-0.tsv')):
        data=rows(w/file)
        random.Random(23999+i).shuffle(data)
        chosen=0
        for p in data:
            if p in used or sum(map(len,p))>62 or sum(map(len,frame(p)))>110:continue
            used.add(p);selected.append(p);chosen+=1
            if chosen==64:break
        assert chosen==64
for k in range(0,len(selected),size):
    if not (w/f'two-{prefix}{k}.json').exists():test(prefix+str(k),selected[k:k+size],r,m)
