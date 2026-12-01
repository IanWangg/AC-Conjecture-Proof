"""Certify planar link searches in native and independent literal-cover implementations."""
import subprocess
from round22_ak3_curvature import check
from round22_ak3_lifted import Lifted
from round22_ak3_pairing_lift import factors
def line(ws,d,banned=()):
    head=[-1-len(banned),*(i for pair in banned for i in pair)] if banned else []
    return ' '.join(map(str,[len(ws),*ws,*head,d['scale'],*d['turn'],*d['edge']]))
def search(ws,prog,seconds=12,limit=100000):
    d=check(ws,6,near=True)
    if not d:return None
    from collections import Counter
    mult=Counter(ws);weights=[mult[u] for u in sorted(mult,key=lambda a:(len(a),a)) for _ in u]
    slack=sum(x*y for x,y in zip(weights,d['turn']))-d['scale']*(sum(map(len,ws))//2-len(ws)+2)
    if slack<0 or slack>=d['scale']:return None
    try:
        raw=subprocess.check_output([prog,str(limit*3),'220000'],text=True,input=line(ws,d)+'\n',timeout=seconds)
    except subprocess.TimeoutExpired:return None
    hit,calls,rows,*mate=map(int,raw.split())
    if hit<0:return None
    if hit:return dict(hit=True,native_calls=calls,rows=rows,mate=mate,factors=factors(ws,mate),dual=d)
    try:
        model=Lifted(ws,d,220000);answer=model.solve(limit)
    except (OverflowError,AssertionError):return None
    assert not answer and len(model.rows)==rows
    return dict(hit=False,native_calls=calls,python_calls=model.calls,rows=rows,dual=d)
