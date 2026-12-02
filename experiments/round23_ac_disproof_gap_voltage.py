"""Apply one mod-4 split to a fixed list of nine-letter word/mask pairs."""
import argparse
import json
from pathlib import Path
import subprocess
from round23_ac_disproof_census import SOURCE,blocks_of
from round23_ac_disproof_voltage import refined
from primitive_map_pairs import fold


def main():
    p=argparse.ArgumentParser()
    p.add_argument('domain',type=Path);p.add_argument('work',type=Path)
    p.add_argument('--independent',action='store_true');o=p.parse_args()
    root=o.work.resolve()/('gap-voltage-words' if o.independent else 'gap-voltage-graphs')
    root.mkdir(exist_ok=True,parents=True)
    if o.independent:
        subprocess.run(['g++','-O3','-std=c++17',Path(__file__).with_name('round23_ac_disproof_schreier.cpp'),'-o',root/'solver'],check=True)
    else:assert refined(fold(('xxyyX','y')),tuple('xyXyX'),(4,2,2,2,2))
    result={}
    for row in o.domain.read_text().splitlines():
        s,m=row.split();target=root/(s+'_'+m+'.json')
        if target.exists():v=json.loads(target.read_text())
        else:
            if o.independent:
                w,b,q,r=subprocess.check_output([root/'solver','1','cover'],input=f'{s} {m} 4\n',text=True).split()
                assert (w,b,q)==(s,m,'4') and r in ('1','+');v=r=='+'
            else:
                blocks=tuple(blocks_of(s,m));v=refined(SOURCE,blocks,(4,)+(2,)*(len(blocks)-1))
            tmp=target.with_suffix('.tmp');tmp.write_text(json.dumps(v));tmp.replace(target)
        result[row]=v
    print(json.dumps(result,sort_keys=True,separators=(',',':')))


if __name__=='__main__':main()
