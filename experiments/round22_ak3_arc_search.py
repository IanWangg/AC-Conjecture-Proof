"""Decide reduced pairings by independent band thickening and complementary-region cuts."""
import subprocess
from round22_ak3_curvature import check
from round22_ak3_link_search import line
from round22_ak3_pairing_lift import factors
def search(ws,programs,seconds=8,limit=250000,banned=(),K=6,transverse=True):
    dual=check(ws,K,near=True,forbidden=banned)
    if not dual:return
    from collections import Counter
    m=Counter(ws)
    scale=dual['scale'];slack=sum(u*v for u,v in zip(dual['turn'],[m[w] for w in sorted(m,key=lambda w:(len(w),w)) for _ in w]))-scale*(sum(map(len,ws))//2-len(ws)+2)
    if slack<0:return
    src=line(ws,dual,banned)+'\n';checks={}
    for name,prog in zip(('bands','surgery'),programs):
        try:out=subprocess.check_output([prog,str(limit)]+(['transverse'] if transverse else []),input=src,text=True,timeout=seconds)
        except subprocess.TimeoutExpired:return
        hit,calls,j,*mate=map(int,out.split())
        if hit<0:return
        checks[name]=dict(joins=j,calls=calls,transverse=transverse)
        if hit:
            return dict(hit=True,checks=checks,dual=dual,joins=j,factors=factors(ws,mate),mate=mate)
    return dict(hit=False,checks=checks,dual=dual,joins=checks['bands']['joins'])
