"""Cancel intermediate boundary counts before gluing copies of the six multiplication pants."""
from collections import Counter,defaultdict
from pathlib import Path
from round23_ak3_six import universe
from round23_ak3_handle_queue import boundary
import json,sys
def profile(mode,f,ss):
    slots=[0,1];steps=[]
    for k,c in enumerate(mode+mode[-1]):
        r=f^(c=='B');steps.append((slots[r],slots[1-r],1 if ss[k]=='+' else -1));slots[r]=k+2
    weights=Counter({slots[r]:1});pants=0
    for i in reversed(range(6)):
        a,b,t=steps[i];v=weights[i+2];pants+=abs(v);weights[a]+=v;weights[b]+=v*t
    n,m=abs(weights[0]),abs(weights[1]);g,rem=divmod(1+pants-n-m,2);assert g>=0 and rem==0
    return n,m,g
def table():
    out=defaultdict(set)
    for q,ls in universe().items():
        a,b,p,*_=q.split()
        for mode,row,i,f,signs in ls:
            for s in signs:
                n,m,g=profile(mode,f,s);line=' '.join(map(str,(a,b,p,n,m,g)))
                out[line].add((mode,row,f,s))
    return out
if __name__=='__main__':
    from round23_ak3_handles import profiles
    w=Path(sys.argv[1]);out=table();old=profiles();print(len(out),Counter(int(q.split()[-1]) for q in out));print(Counter((int(q.split()[-1]),q in old) for q in out))
    for mode in ('ABABA','ABABB'):print(mode,Counter(int(q.split()[-1]) for q,vs in out.items() for m,r,f,s in vs if m==mode and r==7))
