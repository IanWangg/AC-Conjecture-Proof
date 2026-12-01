"""The 24 normalized signed six-product continuations of the six former five-product corridors."""
from collections import Counter
import gzip,hashlib,json,sys
from pathlib import Path
from round23_ak3_six import universe
SIGNS=('-+---','++--+','++-+-','+++-+','++++-','+-+--')
def keys():
    return [f'{m}/7/0/{s}{d}' for m in ('ABABA','ABABB') for s in SIGNS for d in '+-']
def menu():
    select=set(keys());out={}
    for q,ls in universe().items():
        z=[(m,r,i,f,[s for s in ss if f'{m}/{r}/{f}/{s}' in select]) for m,r,i,f,ss in ls]
        keep=[v for v in z if v[-1]]
        if keep:out[q]=keep
    assert sum(len(v[-1]) for vs in out.values() for v in vs)==24;return out
def summarize(w):
    r=json.loads(gzip.decompress((w/'six-register.json.gz').read_bytes()));return {k:r[k] for k in keys()}
if __name__=='__main__':
    import argparse
    from round23_ak3_target import run
    import round23_ak3_target as runner
    w=Path(sys.argv[1])
    if sys.argv[2]=='report':print(json.dumps(summarize(w),indent=2))
    else:
        runner.universe=menu;runner.run(argparse.Namespace(work=w,rows=[7],modes=['ABABA','ABABB'],chart=int(sys.argv[2]),depth=4,seconds=int(sys.argv[3]),cache=750000,workers=int(sys.argv[4])))
