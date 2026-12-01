"""Checkpoint independent unoriented surface tests for same-sign repeated subtrees."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib,json,subprocess,sys
from round23_ak3_profiles import cross_profiles

def main(w,workers,limit,secs):
    folder=w/'crosscaps';folder.mkdir(exist_ok=True)
    qs=cross_profiles()
    def run(q):
        a,b,p,n,m,k=q.split();ws=[a]*int(n)+[b]*int(m)+[p]
        f=folder/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        if f.exists() or len(ws)-1>limit:return
        try:
            cpp=list(map(int,subprocess.check_output([w/'unoriented',k],input=' '.join(ws)+'\n',text=True,timeout=secs).split()))
            py=int(subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_unoriented.py',k,*ws],text=True,timeout=secs))
        except subprocess.TimeoutExpired:return
        assert py==cpp[0]
        tmp=f.with_suffix('.tmp');tmp.write_text(json.dumps(dict(query=q,cpp=cpp,python=py)));tmp.replace(f)
    with ThreadPoolExecutor(workers) as pool:list(pool.map(run,sorted(qs,key=lambda q:(int(q.split()[5]),sum(map(int,q.split()[3:5])),q))))
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
