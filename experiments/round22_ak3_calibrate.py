"""Literal genus comparisons, face-budget controls, and literal witnesses at widths 8--14."""
from collections import Counter
import argparse,json,random,subprocess
from pathlib import Path
from round22_ak3_shared import necklace,inverse,reduce,reorder,conjugator
from round22_ak3_curvature import check
from round22_ak3_link_search import line
from round22_ak3_pairing_lift import factors as from_mates
from round22_ak3_splits_replay import factors,orient
from round22_ak3_menu import census,signed_expansion,menu
def run(prog,row,*flags,timeout=45):
    return subprocess.check_output([prog,*map(str,flags)],input=row+'\n',text=True,timeout=timeout).split(maxsplit=4)
def literal(work,words):
    return bool(int(run(work/'pair',' '.join(sorted(words,key=len,reverse=True)),'--stdin')[0]))
def disk(work,pair,rim,cuffs,budget,expected):
    stats={}
    args=' '.join([*pair,rim,*map(str,budget)])
    for prog in ['area','disk']:
        s=run(work/prog,args,timeout=240)
        assert bool(int(s[0]))==expected,(prog,pair,rim,budget)
        stats[prog]=int(s[1])
        if prog=='disk' and expected:
            tree=json.loads(s[4]);out=orient(tree[1],factors(tree,work/'contract2'),cuffs)
            assert not reduce(''.join(out))
    return stats
def main(w):
    result={};rng=random.Random(220178)
    for width in range(8,15):
        records=[];pairs=[]
        for case in range(7):
            if case==0:
                pair=['x','y'];seq=['x']*(width-1);rim='yxY'+'X'*width
            else:
                pair=['x','y' if case<=3 else 'xxyXYY']
                seq=[pair[0]]*(width-2)+[pair[1]]
                if case in [3,6]:seq[0]='X'
                rng.shuffle(seq)
                rim=inverse(reduce(''.join(seq)))
                if case in [2,5,6]:rim+='yxYX'
            rim=necklace(rim);words=list(map(necklace,seq))+[rim]
            expected=literal(w,words);nn=[len(seq)-int(case!=0),int(case!=0)]
            rec=dict(words=words,positive=expected,**disk(w,pair,rim,words,nn,expected))
            for binary in ('contract2','split2'):
                assert bool(int(run(w/binary,' '.join(words))[0]))==expected
            dipole=False
            for u in set(words):
                v=necklace(inverse(u))
                if u>=v or v not in words:continue
                smaller=words.copy();smaller.remove(u);smaller.remove(v)
                if literal(w,smaller):dipole=True;break
            if dipole:assert expected;rec['dipole']=True
            else:
                ws=sorted(words);d=check(ws,6,True)
                if d:
                    c=Counter(ws);total=sum(x*y for x,y in zip(d['turn'],[c[u] for u in sorted(c,key=lambda s:(len(s),s)) for _ in u]))
                    slack=total-(sum(map(len,ws))//2-width+2)*d['scale'];rec['slack']=slack
                    if slack<0:assert not expected
                    else:
                        for prog in ['arcs','surgery','liftcheck'] if slack<d['scale'] else ['arcs','surgery']:
                            raw=subprocess.check_output([w/prog,'500000','100000'],input=line(ws,d)+'\n',text=True,timeout=45).split()
                            v,calls,n,*mate=map(int,raw)
                            if v<0:continue
                            assert bool(v)==expected,(prog,words)
                            if v:from_mates(ws,mate)
                            rec[prog]=calls
            records.append(rec)
        result[str(width)]=records
    additional={}
    for p in [Path('certificates')/name for name in ('round22_ak3_controls.json','round22_ak3_minimum_standard_controls.json')]:
        receipt={}
        for m,v in json.loads(p.read_bytes()).items():
            pair=v['certificate']['start'];signs=[s for _,s,_ in v['operations']]
            e=next(q for q in menu(m,pair) if q['first_receiver']==0 and tuple(q['multiplicities'])==census(signed_expansion(m,0,signs)))
            n=e['multiplicities'];cuffs=list(map(necklace,e['boundary']))
            receipt[m]=disk(w,list(map(necklace,pair)),cuffs[-1],cuffs,[n[0]+n[1],n[2]+n[3]],True)
        additional[p.stem]=receipt
    print(json.dumps(dict(literal=result,strict_controls=additional),indent=1))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);main(ap.parse_args().work)
