"""Lift saved walk prefixes and rediscover controls using the same walk kernel."""
from pathlib import Path
import json,random,sys
from round22_ak3_search_walk import walk
from elementary_verify import replay
from free_waypoint_search import expand_edge,normalize
from round01_ak3_archive import expand
w=Path(sys.argv[1])
def compile_walk(start,path):
    p=tuple(start)
    moves=[]
    for edge in path:
        p,add=expand_edge(p,edge)
        moves+=add
    return p,moves
def undo(m):
    if m['op']=='conjugate': return [dict(m,g=m['g'].swapcase())]
    if m['op']=='invert': return [m]
    invert=dict(op='invert',i=m['j'])
    return [invert,m,invert]
def control(name,cap):
    start=json.loads(Path('certificates',name+'.json').read_text())['start']
    basis=('x','y')
    reverse={}
    def save(n,s,path):
        reverse.setdefault(tuple(sorted(s)),path[:])
    walk([basis],False,random.Random(222),cap,240,save)
    class Found(Exception): pass
    def join(n,s,path):
        key=tuple(sorted(s))
        if key not in reverse: return
        a,moves=compile_walk(start,path)
        b,back=compile_walk(basis,reverse[key])
        if a!=b:
            moves+=expand(a,('swap',))
            a=a[::-1]
        assert a==b
        moves.extend(op for m in reversed(back) for op in undo(m))
        cert=dict(format='ordinary-ac-elementary-v1',start=start,target=list(basis),moves=moves)
        result=replay(cert)
        (w/(name+'.json')).write_text(json.dumps(cert))
        raise Found(result)
    try: walk([tuple(start)],False,random.Random(223),cap,2500,join)
    except Found as e: return e.args[0]
    raise RuntimeError(name)
print(json.dumps({n:control(n,c) for n,c in [('n_ak2_cyclic13',15),('round01_ak3_archive_control',13)]}))
