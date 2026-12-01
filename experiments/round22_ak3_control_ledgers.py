"""Replay each strict control with the elementary verifier and the existing word-level move interpreter."""
from pathlib import Path
import json
from elementary_verify import replay
from stallings_search import apply
from free_waypoint_search import cyclic

def check(cert):
    receipt=replay(cert);rows=tuple(cert['start']);peak=sum(map(len,rows))
    cpeak=sum(len(cyclic(w)) for w in rows);products=[]
    for move in cert['moves']:
        rows=apply(rows,move)
        peak=max(peak,sum(map(len,rows)));cpeak=max(cpeak,sum(len(cyclic(w)) for w in rows))
        if move['op']=='multiply':products.append(move['i'])
    assert list(rows)==receipt['endpoint']==cert['target'] and peak==receipt['peak_total_length']
    return dict(elementary_moves=receipt['moves'],cyclic_peak=cpeak,raw_peak=peak,product_slots=products)

if __name__=='__main__':
    values={}
    for path in sorted(Path('certificates').glob('round22_ak3_*controls.json')):
        cases={}
        for mode,control in json.loads(path.read_bytes()).items():
            data=check(control['certificate']);assert data['cyclic_peak']==control['peak']
            assert data['product_slots']==[int(c=='B') for c in mode+mode[-1]]
            cases[mode]=data
        values[path.stem]=cases
    target=Path('results/round22_ak3_control_ledgers.json')
    if target.exists():assert json.loads(target.read_bytes())==values
    target.write_text(json.dumps(values,sort_keys=True,separators=(',',':'))+'\n')
    print(sum(map(len,values.values())),'strict five-product control paths')
