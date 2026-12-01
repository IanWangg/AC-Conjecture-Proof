"""Search the same family after the mixed marking cut."""
import io,json
from contextlib import redirect_stdout
from round22_ac_proof_middle import main,B,C,b,comm
from round22_ac_proof_joint import pe,pm,calculate

def passes(X,Z):
    x=1
    from round22_ac_proof_joint import ps
    y=ps.index((1,2,0,3))
    assert ps[x]==(0,1,3,2)
    l,r=(pe(comm(w,b),x,y) for w in (X,Z))
    return pm[l][pe(C,x,y)]==pm[pe(B,x,y)][r]
if __name__=='__main__':
    out=io.StringIO()
    with redirect_stdout(out):
        main(passes)
    d=json.loads(out.getvalue())
    d['joint']=calculate(d['X'],d['Z'])
    print(json.dumps(d,indent=2))
