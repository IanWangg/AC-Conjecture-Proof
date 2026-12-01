"""Pair arc-cutting decisions on compressed ordinary histories, one checkpoint per boundary type."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,subprocess,sys
from round23_ak3_handles import profiles
from round22_ak3_shared import inverse
from round22_ak3_menu import exponents
def boundary(q):
    a,b,p,n,m,g=q.split();n,m,g=map(int,(n,m,g))
    x,y=exponents(p);i,j=exponents(a);u,v=exponents(b);det=i*v-j*u
    sa=(-x*v+y*u)*det;sb=(-i*y+j*x)*det
    assert abs(det)==1 and abs(sa)<=n and abs(sb)<=m and (n-sa)%2==(m-sb)%2==0
    return [a]*((n+sa)//2)+[inverse(a)]*((n-sa)//2)+[b]*((m+sb)//2)+[inverse(b)]*((m-sb)//2)+[p],g
def main(w,workers,limit,seconds):
    d=w/'handles';d.mkdir(exist_ok=True);qs=profiles()
    def run(q):
        ws,g=boundary(q);f=d/(hashlib.sha256(q.encode()).hexdigest()+'.json')
        if len(ws)-1>limit or f.exists():return
        try:
            native=list(map(int,subprocess.check_output([w/'genus',str(g)],input=' '.join(ws)+'\n',text=True,timeout=seconds).split()))
            # Independently traverse the cancellation arcs with a different site order.
            chk=subprocess.check_output([sys.executable,'-B','experiments/round23_ak3_genus.py',str(g),*ws],text=True,timeout=seconds)
        except subprocess.TimeoutExpired:return
        assert int(chk)==native[0]
        f.write_text(json.dumps(dict(query=q,native=native,checked=int(chk))))
    with ThreadPoolExecutor(workers) as pool:list(pool.map(run,sorted(qs,key=lambda q:(sum(map(int,q.split()[3:5])),q))))
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
