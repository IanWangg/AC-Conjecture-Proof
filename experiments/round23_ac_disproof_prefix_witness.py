"""Certify an actual AC prefix followed by a surviving subgroup-envelope branch."""
import argparse
import json
from pathlib import Path
import subprocess
from elementary_verify import replay
from round06_stable_proof_strict_escape import StrictPath
from round22_ac_disproof_support.verify import START,fold,pm
from round23_ac_disproof_initial import normalized
from u_verify_voltage_phase import fold_word_arcs
from round23_ac_disproof_witnesses import replay as word_trace


def add(row,i,left,negative):
    a,b=row[i],row[1-i];donor=pm.inverse(b) if negative else b
    out=list(row);out[i]=pm.reduce(donor+a if left else a+donor)
    def flip(j):return dict(op='invert',i=j)
    multiply=dict(op='multiply',i=i,j=1-i);j=1-i
    if left:
        moves=[flip(i),multiply,flip(i)] if negative else [flip(i),flip(j),multiply,flip(i),flip(j)]
    else:moves=[flip(j),multiply,flip(j)] if negative else [multiply]
    return tuple(out),moves


def prefix_groups(moves,independent=False):
    row=list(START);strand=['','']
    graph=(lambda ws:tuple(fold_word_arcs(ws))) if independent else fold
    groups=[graph(row)]
    for m in moves:
        i=m['i']
        if m['op']=='invert':row[i]=pm.inverse(row[i])
        elif m['op']=='multiply':
            row[i]=pm.reduce(row[i]+row[m['j']]);strand=['','']
        else:
            c=m['g']
            if strand[i].startswith(pm.inverse(c)):return None
            strand[i]=c+strand[i]
            row[i]=pm.reduce(c+row[i]+pm.inverse(c))
            k=graph(row)
            if k in groups:return None
            groups.append(k)
    return [len(k)//4 for k in groups]


def prefixes(word,budget):
    frontier={normalized(*START):(0,tuple(START),[])}
    for letter in word:
        levels=[{} for _ in range(budget+1)]
        for k,(cost,row,cert) in frontier.items():levels[cost][k]=row,cert
        seen=set();next_rows={}
        for cost,level in enumerate(levels):
            for k,(row,cert) in sorted(level.items()):
                if k in seen:continue
                seen.add(k)
                for i in (0,1):
                    post=list(row);post[i]=pm.reduce(letter+row[i]+pm.inverse(letter))
                    key=normalized(*post)
                    if key not in next_rows:
                        new_moves=cert+[dict(op='conjugate',i=i,g=letter)]
                        if prefix_groups(new_moves) is not None:
                            next_rows[key]=cost,tuple(post),new_moves
                    if cost<budget:
                        for left in (False,True):
                            for negative in (False,True):
                                v,m=add(row,i,left,negative)
                                levels[cost+1].setdefault(normalized(*v),(v,cert+m))
        frontier=next_rows
    used=set()
    for cost,row,moves in sorted(frontier.values(),key=lambda x:(x[0],x[1])):
        group=fold(row)
        if group not in used:
            used.add(group);yield row,moves


def validate(directory,record):
    ledger=record['elementary_prefix']
    assert replay(ledger)==record['replay']
    path=StrictPath(ledger['start']);path.extend(ledger['moves'])
    assert path.rows==ledger['target']
    assert prefix_groups(ledger['moves'],True)==record['prefix_group_vertices']
    prefix=''.join(m['g'] for m in ledger['moves'] if m['op']=='conjugate')
    assert record['schedule'].startswith(prefix)
    s=record['schedule'][len(prefix):];trace=record['envelope_suffix']
    depth=record['mod4_suffix_depth']
    fields=[s,str(len(trace)),*path.rows,*(str(x) for row in trace for x in row)]
    r=subprocess.check_output([directory/'verify',str(depth),'cover','trace-root'],
                              input=' '.join(fields)+'\n',text=True).split()
    assert r==[s,'verified']
    word_trace(path.rows,s,depth,trace,limit=2000)


def solve(directory,s,n,depth,budget):
    suffix=s[n:]
    for rows,moves in prefixes(s[:n],budget):
        raw=subprocess.check_output([directory/'engine','root-report',str(depth)],
                                    input=' '.join((suffix,*rows))+'\n',text=True).split()
        if raw==[suffix,'excluded']:continue
        assert raw[:2]==[suffix,'+']
        cert=dict(format='ordinary-ac-elementary-v1',start=list(START),target=list(rows),moves=moves)
        item=dict(schedule=s,elementary_prefix=cert,replay=replay(cert),prefix_group_vertices=prefix_groups(moves),mod4_suffix_depth=depth,
                  envelope_suffix=[list(map(int,r.split(','))) for r in raw[2:]])
        validate(directory,item)
        return item
    return None


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('work',type=Path)
    p.add_argument('schedule')
    p.add_argument('prefix',type=int)
    p.add_argument('depth',type=int)
    p.add_argument('budget',type=int)
    o=p.parse_args();directory=o.work.resolve()/'root-traces';directory.mkdir(parents=True,exist_ok=True)
    for src,bin in [('engine','engine'),('schreier','verify')]:
        subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{src}.cpp'),
                        '-o',directory/bin],check=True)
    answer=solve(directory,o.schedule,o.prefix,o.depth,o.budget)
    print(json.dumps(answer,sort_keys=True,indent=2))
