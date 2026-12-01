"""Check centralizer phases on explicit returning arcs with based, cyclic and powered rims."""
from pathlib import Path
import sys,subprocess,json
from round22_ak3_disk_atlas import parts,return_states
from round22_ak3_shared import necklace,inverse
from round22_ak3_atlas import signature
def run(w):
    results=[]
    for a,b in [('y','Y'),('yy','Y'),('yxy','yxY'),('Yxy','yXXY'),('yxxY','Yxxxy'),('yyy','yyyy')]:
        r='x'+a+'X'+b;ws=[necklace(inverse(a)),necklace(inverse(b)),r]
        # Each side is the annulus with the matching inversely oriented cuff.
        i,p,d,mask=2,0,len(a)+1,1
        A,B,*_=parts(ws,i,p,d,mask);L=[[A[0],inverse(A[0])]];R=[[B[0],inverse(B[0])]]
        vals=list(return_states(ws,i,p,[d,mask],L,R));records={}
        for v in vals:records[signature(v,[necklace(q) for q in ws])]=v
        # The locally chosen cut works with any rotation of the outer cuff.
        row=[len(ws),*ws,len(records),*(t for v in records.values() for t in v),0,'R',1,i,p,d,mask,1,1,*L[0],*R[0]]
        got=int(subprocess.check_output([w/'sewcheck'],input=' '.join(map(str,row))+'\n',text=True))
        assert got==len(records);results.append(dict(rim=r,phases=len(vals),states=got))
    path=Path('results/round22_ak3_return_controls.json')
    if path.exists():assert json.loads(path.read_bytes())==results
    else:path.write_text(json.dumps(results,separators=(',',':'))+'\n')
    print(len(results),'return controls')
if __name__=='__main__':run(Path(sys.argv[1]))
