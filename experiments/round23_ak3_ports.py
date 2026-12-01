"""Export disjoint three-piece inputs and screen the possible outgoing ports."""
from pathlib import Path
import subprocess,sys
from round22_ak3_component_rules import graphs
from round22_ak3_frontiers import encode
w,charts=map(Path,sys.argv[1:])
for name in ('ABAB-07-02','ABAB-07-05'):
    m,e,ls=graphs(charts,name)
    data=encode(name,m,e,[ls[k][0] for k in ('minusAB','A','B')])+'\n'
    (w/(name+'.in')).write_text(data)
    for mid in (-1,0,1,2):
        path=w/(name+'.ports.'+str(mid))
        with path.open('w') as out:subprocess.run([w/'ports',str(mid)],input=data,text=True,stdout=out,check=True)
