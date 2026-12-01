"""Count the verified first-product classes and their marked suffix exclusions on minimum seven."""
from pathlib import Path
from collections import Counter
import argparse
import gzip
import hashlib
import json
from round22_ak3_prefix_disks import ARCHIVE,tasks
from round22_ak3_suffix_atlas import ARCHIVE as SUBGROUPS
from round22_ak3_shared import inverse,necklace
from round22_ak3_menu import menu,census,signed_expansion
from round21_ak3_four_products_verify import receivers
OUT=Path('results/round22_ak3_first_products.json')
NAMES=['ABAB-07-02','ABAB-07-05','ABAB-07-08','ABAB-07-12']

def summary(radius):
    records=json.loads(gzip.decompress(ARCHIVE.read_bytes()))
    packet=json.loads(gzip.decompress(SUBGROUPS.read_bytes()))
    idx={};receipts={}
    for k,v in records.items():
        q=v['query'];assert hashlib.sha256(q.encode()).hexdigest()==k and v['area'][0]==v['disk'][0]
        a,b,p,n,m=q.split()
        if 'chart' in v:
            A,B,R,N,M=v['decision_query'].split();assert (n,m)==(N,M)
            def substitute(word,ops):
                for op in ops:
                    gen=op.lower();extra='y' if gen=='x' else 'x'
                    image=gen+(extra if gen==op else extra.upper())
                    replacements={gen:image,gen.upper():inverse(image)}
                    word=necklace(''.join(replacements.get(c,c) for c in word))
                return necklace(word)
            assert [substitute(u,v['chart']) for u in (a,b,p)]==[A,B,R]
            assert [substitute(u,v['chart'][::-1].swapcase()) for u in (A,B,R)]==list(map(necklace,(a,b,p)))
        t=(a,b,min(necklace(p),necklace(inverse(p))),n,m)
        vals=idx.setdefault(t,[])
        for _,old in vals:assert old==v['area'][0]
        vals.append((k,v['area'][0]));receipts[q]=k
    all_lines=tasks(NAMES,radius);table={};src=open('certificates/round18_ak3_c33_low20.tsv').read().splitlines()[6].split()
    for q,labels in all_lines.items():
        a,b,p,n,m=q.split();direct=receipts.get(q);trans=idx.get((a,b,min(necklace(p),necklace(inverse(p))),n,m))
        if direct:assert set(labels).issubset({tuple(x) for x in records[direct]['labels']})
        for name in set(x[0] for x in labels):
            tags=[x for x in labels if x[0]==name];d=tags[0][2];counts=table.setdefault(name,{}).setdefault(str(d),Counter())
            counts['menu']+=1
            if not trans:continue
            counts['decided']+=1;counts['direct' if direct else 'by_inversion']+=1
            if not trans[0][1]:
                counts['excluded']+=1;continue
            counts['sphere_positive']+=1
            if not direct:continue
            assert name.split('-')[0]=='ABAB'
            mode,_,j=name.split('-');f=menu(mode,src)[int(j)]['first_receiver'];rest=receivers(mode,f)[1:]
            short=''.join('A' if i==rest[0] else 'B' for i in rest[:-1]);blocked=True
            for _,sg,_ in tags:
                signs=[1 if c=='+' else -1 for c in sg[1:]];v=census(signed_expansion(short,rest[0],signs))
                i=next(i for i,e in enumerate(menu(short,[a,b])) if e['first_receiver']==rest[0] and tuple(e['multiplicities'])==v)
                k=direct+'_'+str(i);root=packet['atlas-five']['roots'].get(k)
                if not root:blocked=False;break
                if root.get('pinch'):
                    root=packet['pinch-five']['roots'].get(k);bridges=packet['bridge_tests'].get(k,[])
                    if not root or not bridges or len(bridges)!=sum(x['classes'] for x in root['pinches']) or not all(z['closed'] for z in bridges):blocked=False;break
                if root['compatible'][sg[1:]]:blocked=False;break
            if blocked:counts['excluded']+=1
    return table

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--radius',type=int,default=3);a.add_argument('--verify',action='store_true');args=a.parse_args()
    value=summary(args.radius)
    if args.verify:assert json.loads(OUT.read_bytes())==value
    else:OUT.write_text(json.dumps(value,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(value,sort_keys=True))
