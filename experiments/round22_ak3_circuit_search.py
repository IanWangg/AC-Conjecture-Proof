"""Certificate-producing integral circuit test and native integer replay."""
import subprocess
from round22_ak3_curvature import check
from round22_ak3_cycles import Circuits
from round22_ak3_circuit_bounds import IntegerCycles

def encode(ws,d,proof):
    def tree(t):
        if 'dual' in t:return [0,len(t['dual']),*(v for kv in t['dual'] for v in kv)]
        return [1,*t['cut'],*tree(t['le']),*tree(t['gt'])]
    return ' '.join(map(str,[len(ws),*ws,d['scale'],*d['turn'],*d['edge'],
                             *(x for k in sorted(proof,key=int) for x in tree(proof[k]))]))

def search(ws,program,maxcycles=3500,budget=40):
    d=check(ws,6,near=True)
    if not d:return None
    try:c=Circuits(ws,d,maxcycles)
    except (AssertionError,OverflowError):return None
    proof=IntegerCycles(c).prove(budget)
    if not proof:return None
    line=encode(ws,d,proof)
    cols,leaves=map(int,subprocess.check_output([program],input=line+'\n',text=True).split())
    assert cols==len(c.cycles)
    return dict(dual=d,integer=proof,circuits=cols,leaves=leaves)
