"""Find explicit fully split binary envelope branches ending at the rose."""
import json
from round23_ac_disproof_codec import unpack
from functools import lru_cache
from pathlib import Path
from round23_ac_disproof_census import SOURCE, LINES, join, graphs
from round22_ac_disproof_support.verify import fold, START, step


@lru_cache(2048)
def unrestricted(k,tail):
    for c in tail:
        k=join(k,('',c),(0,0))
    return k==graphs.ROSE


def witness(k,tail):
    if not unrestricted(k,tail):
        return None
    if not tail:
        return []
    for lines in LINES:
        g=join(k,('',tail[0]),lines)
        row=witness(g,tail[1:])
        if row is not None:
            return [dict(lines=lines,vertices=len(g)//4)]+row
    return None


if __name__=='__main__':
    data=Path(__file__).resolve().parents[1]/'results'
    cases=unpack(json.loads((data/'round23_ac_disproof_seven.json').read_text()))
    words=sorted({s[:-1] for s,row in cases.items() if row['111111']=='+'})
    output={}
    for s in words:
        row=witness(SOURCE,s)
        if row is not None:
            k=fold(START)
            for c,record in zip(s,row):
                k=step(k,('',c),record['lines'])
                assert len(k)//4==record['vertices']
            assert k==graphs.ROSE
            output[s]=row
    print(json.dumps(output,sort_keys=True,indent=2))
