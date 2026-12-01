"""Retest a suffix after committing to an actual common first product."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from round22_ak3_menu import menu
from round22_ak3_shared import (audit,census,signed_expansion,receivers,cyclic,reduce,inverse,
    necklace,spherical_factors,conjugate,conjugator,StrictPath,BytesIO,conj_ops,replay,inspect,lift)
from itertools import product

def factors(indices,signs):
    rows=['x','y']
    for i,s in zip(indices,signs):rows[i]+=rows[1-i] if s==1 else inverse(rows[1-i])
    return rows[i]

def prefix(source,i,s,new,binary):
    boundary=[source[i],source[1-i] if s==1 else inverse(source[1-i]),inverse(new)]
    out=subprocess.check_output([binary],input=' '.join(boundary)+'\n',text=True).split(maxsplit=3)
    assert out[0]=='1'
    a,b,p=spherical_factors(boundary,json.loads(out[3]))
    path=StrictPath(source,BytesIO())
    path.extend(conj_ops(i,conjugator(path.rows[i],a)))
    path.factor(i,1-i,s,conjugator(boundary[1],b))
    path.extend(conj_ops(i,conjugator(path.rows[i],new)))
    assert path.rows[i]==new
    return [json.loads(line) for line in path.sink.getvalue().splitlines()[1:]]

def check_entry(src,mode,e,native,tree,seconds,limit):
    original=e['boundary'];first=e['first_receiver'];p=original[-1]
    inspected=audit(src,mode,e,tree)
    cache={};rows=[]
    for record in inspected:
        signs=record['signs'];s=signs[0];a,b=src[first],src[1-first]
        if s<0:b=inverse(b)
        contact={necklace(a[j:]+a[:j]+b[k:]+b[:k]) for j in range(len(a)) for k in range(len(b))}
        named=set(record.pop('initial_classes'))
        candidates=sorted(contact|{c for c in named if len(c)<=limit},key=lambda w:(len(w),w))
        hits=[];pending=[];checked=0;solutions=[];deeper=[]
        rest=receivers(mode,first)[1:]
        suffixmode=''.join('A' if i==rest[0] else 'B' for i in rest[:-1])
        word=factors(rest,signs[1:])
        for c in candidates:
            pair=list(src);pair[first]=c
            x,y=pair;letters={'x':x,'X':inverse(x),'y':y,'Y':inverse(y)}
            eq=[letters[ch] for ch in word]+[p]
            key=tuple(sorted(map(necklace,eq)))
            if key not in cache:
                try:
                    output=subprocess.check_output([native],input=' '.join(eq)+'\n',text=True,timeout=seconds)
                    cache[key]=bool(int(output.split(maxsplit=1)[0]))
                except subprocess.TimeoutExpired:cache[key]=None
            if cache[key] is None:pending.append(c);continue
            checked+=1
            if not cache[key]:continue
            hits.append(c)
            out=subprocess.check_output([native],input=' '.join(eq)+'\n',text=True)
            tree2=json.loads(out.split(maxsplit=3)[3])
            terms=spherical_factors(eq,tree2)[:-1]
            v=lift(pair,suffixmode,rest[0],signs[1:],inspect(pair,suffixmode,rest[0],signs[1:],terms))
            if v:
                ledger=v['certificate'].copy()
                ledger['moves']=prefix(src,first,s,c,native)+ledger['moves']
                ledger['start']=list(src);solutions.append(dict(certificate=ledger,replay=replay(ledger)))
            elif len(signs)>3:
                narrowed=dict(first_receiver=rest[0],signs=signs[1:],boundary=eq)
                for item in check_entry(pair,suffixmode,narrowed,native,tree2,seconds,limit):
                    if tuple(item['signs'])!=tuple(signs[1:]):continue
                    deeper.append(dict(common=c,result=item))
                    for success in item['actual']:
                        ledger=success['certificate'].copy()
                        ledger['moves']=prefix(src,first,s,c,native)+ledger['moves']
                        ledger['start']=list(src)
                        solutions.append(dict(certificate=ledger,replay=replay(ledger)))
        rows.append(dict(record,zero_bridge=len(contact),named=len(named),tested_classes=len(candidates),
                         decided=checked,pending=pending,positive=hits,deeper=deeper,actual=solutions))
    return rows

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path);ap.add_argument('dest',type=Path);ap.add_argument('binary')
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--seconds',type=float,default=4)
    ap.add_argument('--named-limit',type=int,default=40)
    args=ap.parse_args();args.dest.mkdir(parents=True,exist_ok=True)
    sources=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    def run(path):
        dest=args.dest/path.name
        if dest.exists():return
        native=json.loads(path.read_text());tree=native.get('witness')
        if not tree:return
        mode,row,case=path.stem.split('-');src=sources[int(row)-1]
        e=menu(mode,src)[int(case)]
        checked=check_entry(src,mode,e,args.binary,tree,args.seconds,args.named_limit)
        tmp=dest.with_suffix('.tmp');tmp.write_text(json.dumps(checked));tmp.replace(dest)
    with ThreadPoolExecutor(args.workers) as pool:list(pool.map(run,sorted(args.root.glob('*.json'))))
if __name__=='__main__':main()
