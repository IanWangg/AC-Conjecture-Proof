"""Strengthen the suffix voltages for explicit, doubly replayed marked prefixes."""
import argparse
import json
from pathlib import Path
import subprocess
from elementary_verify import replay
from round06_stable_proof_strict_escape import StrictPath


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prefixes',type=Path);p.add_argument('work',type=Path)
    p.add_argument('--independent',action='store_true');p.add_argument('--depth',type=int,default=2)
    o=p.parse_args();name='schreier' if o.independent else 'engine'
    root=o.work.resolve()/f'prefix-profiles-{name}';root.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name(f'round23_ac_disproof_{name}.cpp'),
                    '-o',root/'solver'],check=True)
    out=[]
    for item in json.loads(o.prefixes.read_text()):
        ledger=item['elementary_prefix'];moves=ledger['moves'];k=sum(m['op']=='conjugate' for m in moves)
        if k<2:continue
        assert replay(ledger)==item['replay']
        path=StrictPath(ledger['start']);path.extend(moves);assert path.rows==ledger['target']
        suffix=item['schedule'][k:];u,v=path.rows
        ans=[]
        for i in range(o.depth+1):
            key=root/f"{item['schedule']}-prefix{k}-mod{i}.json"
            if key.is_file():value=json.loads(key.read_text())
            else:
                flags=[str(i),'cover','rooted'] if o.independent else ['rooted',str(i)]
                row=subprocess.check_output([root/'solver',*flags],input=f'{suffix} {u} {v}\n',text=True).split()
                assert row in ([suffix,'excluded'],[suffix,'+']);value=row[1]
                tmp=key.with_suffix('.tmp');tmp.write_text(json.dumps(value));tmp.replace(key)
            ans.append(value)
            if value=='excluded':break
        out.append(dict(schedule=item['schedule'],actual_transports=k,target=path.rows,
                        mod4_prefix_of_remaining_binary_suffix=ans))
    print(json.dumps(out,sort_keys=True,indent=2))
