"""Compare the generic counted-cuff solver to literal matchings and replay its factors."""
from pathlib import Path
import os,json,subprocess,sys,random
from round22_ak3_shared import inverse,necklace,reduce,reorder
from round22_ak3_splits_replay import factors,orient
from round22_ak3_menu import menu,signed_expansion,census
def main(w):
    cal=json.loads(Path('results/round22_ak3_calibration.json').read_bytes());tests=[]
    for rows in cal['literal'].values():
        for z in rows:tests.append((z['words'],z['positive']))
    for fn in [Path('certificates')/name for name in ('round22_ak3_controls.json','round22_ak3_minimum_standard_controls.json')]:
        for mode,item in json.loads(fn.read_bytes()).items():
            sg=[t for _,t,_ in item['operations']];seq=census(signed_expansion(mode,0,sg))
            z=next(v for v in menu(mode,item['certificate']['start']) if tuple(v['multiplicities'])==seq and v['first_receiver']==0)
            tests.append((z['boundary'],True))
    rng=random.Random(220721)
    for _ in range(100):
        words=[rng.choice(('x','XY','xy','yy','xY','xyXy')) for _ in range(rng.randint(3,6))]
        letters=list(words)
        if rng.randrange(2):rng.shuffle(letters)
        rim=necklace(inverse(''.join(letters))+('xyXY' if rng.randrange(2) else ''))
        if not rim:continue
        words+= [rim]
        from math import factorial
        joined=''.join(words)
        if factorial(joined.count('x'))*factorial(joined.count('y'))>600000:continue
        verdict=subprocess.check_output([w/'pair','--stdin'],text=True,input=' '.join(words)+'\n').split()[0]
        tests.append((words,verdict=='1'))
    for ws,expected in tests:
        out=subprocess.check_output([w/'packed2'],text=True,input=' '.join(ws)+'\n',env=dict(os.environ,AK_PACKED_TRACE='1')).split(maxsplit=4)
        assert bool(int(out[0]))==expected,(ws,out)
        if expected:
            t=json.loads(out[4]);ts=orient(t[1],factors(t,w/'contract2'),list(map(necklace,ws)))
            assert not reduce(''.join(ts))
    out=dict(total=len(tests),positive=sum(a for _,a in tests),negative=sum(not a for _,a in tests))
    p=Path('results/round22_ak3_packed_checks.json')
    if p.exists():assert out==json.loads(p.read_bytes())
    else:p.write_text(json.dumps(out)+'\n')
    print(out)
if __name__=='__main__':main(Path(sys.argv[1]))
