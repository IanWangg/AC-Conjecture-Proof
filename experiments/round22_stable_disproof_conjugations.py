"""One-row completion after two x conjugations, with arbitrary auxiliary rank.

Coordinates are parities in the six named generators of the folded envelope.
A stationary tuple spans either its entire previous image or a hyperplane.
"""
from round06_stable_disproof_conjugations import envelope,START
from primitive_map_pairs import inverse,fold,reduce,follow,LETTERS
from round05_ac_disproof_third_phase_audit import graph_basis
from v_vertex_identification import spanning
from collections import deque,Counter
from itertools import product,combinations
from functools import lru_cache
import json,sys,time
F=envelope('xx')
paths,extra,arc,coords=spanning(F)
dim=len(extra)
def chord(w):return sum((n%2)<<i for i,n in enumerate(coords(w)))
named_words=['x'*k+w+'X'*k for k in range(3) for w in START]
columns=[chord(w) for w in named_words]
change={0:0}
for j,val in enumerate(columns):
    change.update({k^val:n^(1<<j) for k,n in list(change.items())})
assert dim==6 and len(change)==64
def vector(w):return change[chord(w)]
def span(*vec):
    ans={0}
    for x in vec:ans|={v^x for v in ans}
    return tuple(sorted(ans))
def images():
    # Carry H, H^x, H^(x^2) as independent formal copies before evaluation in F.
    base=span(1,2)
    @lru_cache(None)
    def pairs_donor(S):
        vals={(S,d) for d in S}
        # A codimension-one stationary space or the full space, without a limit on slots.
        hs={tuple(e for e in S if not ((e & m).bit_count()%2)) for m in range(1,64)}
        for T in hs:
            if len(T)*2==len(S):vals.update((T,d) for d in S if d not in T)
        return vals
    def step(ss):return {span(*T,d<<2) for S in ss for T,d in pairs_donor(S)}
    ss=step(step({base}))
    v=[vector('x'*k+w+'X'*k) for k in range(3) for w in START]
    def project(w):
        r=0
        for i,b in enumerate(v):
            if w>>i&1:r^=b
        return r
    return {(span(*(project(e) for e in T)),project(d)) for S in ss for T,d in pairs_donor(S)}
def lift(mask):
    offset=len(F)//4
    g=[]
    for s in range(2):
        for u in range(offset):
            for l in range(4):
                v=F[4*u+l]
                if v<0:g.append(-1);continue
                voltage=arc.get((u,l,v))
                q=s^(((mask&change[1<<voltage[0]]).bit_count()%2) if voltage else 0)
                g.append(v+q*offset)
    return g
def rose(g,a,b):
    n=len(g)//4;rep=list(range(n));rows=[list(g[i:i+4]) for i in range(0,len(g),4)]
    def root(k):
        while rep[k]!=k:rep[k]=rep[rep[k]];k=rep[k]
        return k
    count=n;pairs=[(a,b)]
    while pairs:
        u,v=map(root,pairs.pop())
        if u==v:continue
        rep[v]=u;count-=1
        for k,w in enumerate(rows[v]):
            if w<0:continue
            if rows[u][k]<0:rows[u][k]=w
            else:pairs.append((rows[u][k],w))
    return count==1 and min(rows[root(0)])>=0
D=fold(['Y'+w+'y' for w in graph_basis(F)])
# Compute the parity of w when reading q=Ywy in the translated core.
def donor_voltages():
    p,es,ar,c=spanning(D)
    out={}
    for i,(u,k,v) in enumerate(es):
        q=reduce(p[u]+LETTERS[k]+inverse(p[v]))
        val=vector(reduce('y'+q+'Y'))
        out[u,k,v]=out[v,k^1,u]=val
    return out
dv=donor_voltages()
def completing_voltages(g,base=None):
    n=len(g)//4;sw=[[] for _ in range(n)]
    for a,b in combinations(range(n),2):
        if base and (a%(len(F)//4),b%(len(F)//4)) not in base:continue
        if rose(g,a,b):sw[a].append(b);sw[b].append(a)
    # Freely reduced before and after the silent switch.
    queue=deque([(0,0,4,False,0)]);seen=set(queue);accept=set()
    while queue:
        a,b,prev,used,val=queue.popleft()
        if a==b==0 and used:accept.add(val)
        ns=[]
        if not used:ns.extend((v,b,prev,True,val) for v in sw[a])
        for k in range(4):
            if k==(prev^1):continue
            v,u=g[a*4+k],D[b*4+k]
            if min(v,u)>=0:ns.append((v,u,k,used,val^dv.get((b,k,u),0)))
        for q in ns:
            if q not in seen:seen.add(q);queue.append(q)
    return set((a,b) for a,s in enumerate(sw) for b in s),accept
def main():
    base,acc=completing_voltages(F)
    cases=images()
    witness="xyyyXYYYY"
    assert fold([*graph_basis(F),witness])==fold(["x","y"])
    donor=vector(reduce("y"+witness+"Y"))
    assert donor in acc
    remaining={(T,d) for T,d in cases if d in acc}
    before=len(remaining)
    checks=[]
    certificate=[]
    for mask in range(1,1<<dim):
        # Enumerate all characters, including positive covers.
        switches,vs=completing_voltages(lift(mask),base)
        gone={(T,d) for T,d in remaining if not any((mask&e).bit_count()%2 for e in T) and d not in vs}
        certificate.extend(dict(stationary=t,donor=d,mask=mask) for t,d in sorted(gone))
        remaining-=gone
        checks.append(dict(mask=mask,switches=len(switches)//2,donor_parities=sorted(vs),excluded=len(gone)))
    assert any(c["donor_parities"] for c in checks)
    print(json.dumps(dict(named_basis=named_words,chord_images=columns,source_pairs=len(cases),
           base_switches=len(base)//2,base_parities=sorted(acc),base_survivors=before,characters=checks,marked_exclusions=certificate,
           survivors=len(remaining),control=dict(completing_word=witness,donor_parity=donor)),indent=2))
if __name__=="__main__":main()
