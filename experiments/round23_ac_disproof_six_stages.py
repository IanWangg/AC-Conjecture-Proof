"""Distinguish the three Round 22 reasons at the first failing six-letter depth."""
from functools import lru_cache
from itertools import permutations,product
import argparse
import json
from pathlib import Path
from round22_ac_disproof_support import graphs
from round22_ac_disproof_support.verify import START,fold,loop_stage,step
from round23_ac_disproof_census import SOURCE,join

lines=tuple(permutations((1,2,3),2))
reasons=('binary_incidence','integral_incidence','final_envelope','passes')


def scores(independent):
    @lru_cache(8192)
    def stage(k,s,d):
        upper=stage(k,s,0) if d else 3
        if upper==0:return 0
        if len(s)==1:
            if independent:level=loop_stage(k)
            else:level=0 if not graphs.parities(k) else (2 if graphs.joint(k) else 1)
            if level<2:return level
        best=0
        for ab in lines if d else ((0,0),):
            g=(step if independent else join)(k,('',s[0]),ab)
            if len(s)==1:level=3 if g==graphs.ROSE else 2
            else:level=stage(g,s[1:],max(0,d-1))
            best=max(best,level)
            if best==upper:break
        return best
    return stage


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--independent',action='store_true')
    args=p.parse_args()
    stage=scores(args.independent)
    assert stage(fold(('x','yyy')),'x',0)==1
    assert stage(fold(('xxyyX','y')),'xyXyX',5)==3
    rec=Path(__file__).resolve().parents[1]/'results/round23_ac_disproof_six.json'
    raw=json.loads(rec.read_text())
    data={}
    for s,row in sorted(raw['first_excluding_depth'].items()):
        d=int(row[-1]);v=stage(fold(START) if args.independent else SOURCE,s,d)
        assert v<3 and (d==0 or stage(SOURCE,s,d-1)==3)
        data[s]=reasons[v]
    print(json.dumps(data,sort_keys=True,separators=(',',':')))
