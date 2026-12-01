"""Normalize witnessed equations for strict shared-class replay."""
from pathlib import Path
import argparse,json
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,reorder,spherical_factors,conjugator,reduce

def main(work):
    dest=work/'five-hits';dest.mkdir(exist_ok=True)
    src=[s.split() for s in Path('certificates/round18_ak3_c33_low20.tsv').read_text().splitlines()]
    for folder in ('contract-results','hybrid/top'):
        for path in (work/folder).glob('*.json'):
            record=json.loads(path.read_text())
            if not record['hit'] or (dest/path.name).exists():continue
            m,r,j=path.stem.split('-');e=menu(m,src[int(r)-1])[int(j)];boundary=e['boundary']
            if 'node' in record:
                node=json.loads((work/'hybrid/nodes'/(record['node']+'.json')).read_text())
                factors=reorder(node['words'],node['factors'],list(map(necklace,boundary)))
            else:factors=spherical_factors(boundary,record['witness'])
            assert not reduce(''.join(factors)) and len(factors)==len(boundary)
            for a,b in zip(boundary,factors):conjugator(a,b)
            (dest/path.name).write_text(json.dumps(dict(hit=True,witness=factors)))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('work',type=Path);main(ap.parse_args().work)
