"""Resolve the published signed-register pointers from certificate files, and recount every verdict."""
from pathlib import Path
from collections import Counter
import gzip,hashlib,json,sys
from round23_ak3_register import inherited
from round23_ak3_envelope import verified
def main(work=None):
    def archive(name):return json.loads(gzip.decompress(Path(f'certificates/round23_ak3_{name}.json.gz').read_bytes()))
    reg=archive('six_register');rs=archive('six')['files'];atlas=archive('atlas')['files'];prior={}
    for key,vals in inherited().items():
        for i,j,h,ref in vals:prior[ref]=(*key,i,j,0,h)
    def claim(ref):
        if ref in prior:return prior[ref]
        r=rs[ref];q=r['query'].split();a,b,p=q[:3];n,m=map(int,q[3:5]);g=int(q[5]) if len(q)>5 else 0
        kind=ref.split('/')[0]
        if kind in ('six','six-budget'):hit=r['area'][0];assert hit==r['disk'][0]
        elif kind=='duals':hit=0
        elif kind=='pants':hit=r['hit']
        elif kind=='handles':hit=r['checked'];assert hit==r['native'][0]
        elif kind in ('parity','crosscaps'):hit=r['python'];assert hit==r['cpp'][0]
        else:raise AssertionError(kind)
        return a,b,p,n,m,g,hit
    def imposed(mode,slot,sign,i,j,g,oriented):
        def fits(budgets,scale):
            return any(n<=i and m<=j and scale*k<=g and (n-i)%2==(m-j)%2==0 for n,m,k in budgets)
        if fits(verified(mode,int(slot),sign,oriented),1):return True
        return not oriented and fits(verified(mode,int(slot),sign,True),2)
    tab=Counter();current=json.loads(Path('results/round23_ak3_six.json').read_bytes());sw=json.loads(Path('results/round23_ak3_switch.json').read_bytes())
    packed=json.dumps(reg,separators=(',',':'),sort_keys=True).encode()
    assert hashlib.sha256(packed).hexdigest()==current['register_uncompressed_sha256']
    if work is not None:
        rebuilt=json.loads(gzip.decompress((work/'six-register.json.gz').read_bytes()))
        assert rebuilt==reg
    for code,v in reg.items():
        mode,row,f,s=code.split('/');a,b,p,nt,mt=v['query'].split();n,m=int(nt),int(mt);h=v['sphere'];why=v['sphere_receipt']
        if mode=='AAAAA':assert why=='round20/fixed-donor' and h==0
        elif h is None:assert why is None
        else:
            U,V,P,i,j,g,x=claim(why);assert (U,V,P)==(a,b,p) and (i-n)%2==(j-m)%2==0 and h==x
            assert (not h and i>=n and j>=m) or (h and g==0 and i<=n and j<=m)
        for k in ('handle','crosscap'):
            if v.get(k):
                U,V,P,i,j,g,x=claim(v[k]);assert x==0 and (U,V,P)==(a,b,p)
                assert imposed(mode,f,s,i,j,g,k=='handle'),(code,v[k])
        if v.get('surface'):
            z=v['surface'];U,V,P,i,j,g,x=claim(z['receipt']);I,J,G=z['test']
            assert (U,V,P)==(a,b,p) and not x and i>=I and j>=J and g>=G and (i-I)%2==(j-J)%2==0
            assert imposed(mode,f,s,I,J,G,z['method']=='oriented'),(code,z)
        if v.get('atlas') is not None:
            ref=v['atlas']
            if ref=='switch-atlas/AAABBB':assert (mode,row,f)==('AAABB','7','0') and s in sw['excluded']
            elif ref=='switch-atlas/AAABAA':assert (mode,row,f)==('AAABA','7','0') and s in sw['additional_AAABAA']['excluded']
            else:
                path='six-atlas/'+ref+'/';r=atlas[path+'root.json']
                if ref.startswith('G-'):
                    assert any((md,str(rr),str(ff))==(mode,row,f) and s in ss for md,rr,id,ff,ss in r['labels'])
                    assert atlas[path+'prefix-verified.json']['counts'].get(code,0)==0
                else:assert mode=='ABBBB' and (row,f)==(str(r['row']),str(r['first'])) and s in r['signs']
        closed=h==0 or any(v.get(x) is not None for x in ('handle','crosscap','surface','atlas'))
        assert v['ordinary']==('excluded' if closed else 'open');tab[v['ordinary']]+=1
    assert len(reg)==18432 and all(current['normalized'][k]==c for k,c in tab.items());print(dict(tab))
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else None)
