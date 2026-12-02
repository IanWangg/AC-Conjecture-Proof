"""Regenerate rooted envelope traces from supplied strict elementary AC prefix ledgers."""
import argparse
import json
from pathlib import Path
import subprocess
from round23_ac_disproof_prefix_witness import START,prefix_groups,replay,validate


def compute(directory,item):
    ledger=item['elementary_prefix'];schedule=item['schedule'];depth=item['mod4_suffix_depth']
    assert ledger['start']==list(START)
    used=''.join(m['g'] for m in ledger['moves'] if m['op']=='conjugate')
    assert schedule.startswith(used)
    suffix=schedule[len(used):];a,b=ledger['target']
    out=subprocess.check_output([directory/'engine','root-report',str(depth)],
                                input=f'{suffix} {a} {b}\n',text=True).split()
    assert out[:2]==[suffix,'+']
    answer=dict(item,replay=replay(ledger),prefix_group_vertices=prefix_groups(ledger['moves']),
                envelope_suffix=[list(map(int,r.split(','))) for r in out[2:]])
    validate(directory,answer)
    return answer


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('ledgers',type=Path)
    p.add_argument('work',type=Path)
    o=p.parse_args();d=o.work.resolve()/'prefix-ledger-audit';d.mkdir(exist_ok=True,parents=True)
    for source,name in [('engine','engine'),('schreier','verify')]:
        subprocess.run(['g++','-std=c++17','-O3',Path(__file__).with_name(f'round23_ac_disproof_{source}.cpp'),
                        '-o',d/name],check=True)
    print(json.dumps([compute(d,item) for item in json.loads(o.ledgers.read_text())],sort_keys=True,indent=2))
