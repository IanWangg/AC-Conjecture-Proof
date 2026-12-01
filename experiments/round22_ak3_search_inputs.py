"""Rebuild the two starting catalogues and cross-replay literal entries."""
from pathlib import Path
import gzip,json,sys,subprocess
import round01_ak3_archive as archive
from elementary_verify import replay
from compile_cyclic_edge_path import compile_path as cyclic
from compile_h_phase_path import compile_path as subgroup
cert=Path('certificates')
def read(name):
    path=cert/name
    with (gzip.open(path,'rt') if name.endswith('.gz') else path.open()) as f:
        return json.load(f)
def seed_proofs():
    entries=[r['certificate'] for r in read('round20_ak3_c33_minima_routes.json.gz')]
    proofs=list(entries)
    def extend(parent,branch):
        assert parent['target']==branch['start']
        return dict(branch,start=parent['start'],moves=parent['moves']+branch['moves'])
    for r in read('round21_ak3_stable_projection_ordinary.json'):
        proofs.append(extend(entries[0],r['local']))
    paths=read('round21_ak3_probe_paths.json.gz')
    for r in paths['cyclic']:
        proofs.append(extend(entries[r['seed']-2101],cyclic(r['path'])[0]))
    for r in paths['subgroup']:
        proofs.append(subgroup(r['path'],entries[r['seed']-2121])[0])
    return proofs

def prepare(work):
    proofs=seed_proofs()
    with (work/'seeds.tsv').open('w') as out:
        for p in proofs:
            a=replay(p)
            ledger=work/'entry.jsonl'
            ledger.write_text(''.join(json.dumps(row,separators=(',',':'))+'\n' for row in
                                [{'start':p['start']},*p['moves'],{'target':p['target']}]))
            b=json.loads(subprocess.check_output([work/'strict',ledger]))
            assert (a['endpoint'],a['peak_total_length'],a['moves'])==(b['final_words'],b['raw_peak'],b['moves'])
            print(*map(archive.cyclic_word,p['target']),sep='\t',file=out)
    known=set()
    count=moves_total=0
    for name,start,moves,printed in archive.entries(work,'pure.zip',archive.FILE_PATTERNS[1]):
        for p in archive.trace(start,moves,printed,name):
            k=archive.pair_key(p)
            if sum(map(len,k))<=40: known.add(k)
        assert archive.pair_key(p)==archive.pair_key(archive.BASIS)
        count+=1
        moves_total+=len(moves)
    assert (count,moves_total)==(640,443569)
    (work/'known.tsv').write_text(''.join(a+'\t'+b+'\n' for a,b in sorted(known)))

if __name__=="__main__":
    prepare(Path(sys.argv[1]))
