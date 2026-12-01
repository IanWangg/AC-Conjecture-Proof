"""Partition further from the terminal centered charts. Each child covers all remaining middle words."""
from pathlib import Path
import json,subprocess,sys
from round23_ak3_layers import children
from round23_ak3_restart_input import prepare
from round23_ak3_tree_bound import parse
from round23_ak3_one_arm import reindex
from round23_ak3_companions import data
def run(w,ch,name,mid,depth):
    pre=w/'deepen'/f'{name}.{mid}';dest=w/'pair-layers'/f'{name}.{mid}';dest.mkdir(parents=True,exist_ok=True)
    rows=sum([json.loads(f.read_bytes())['terminal'] for f in sorted(pre.glob('[0-9]*.json'))],[])
    G,tr,_=data(ch,name);raw=(w/(name+'.in')).read_text()
    for i in range(2*depth+3):
        if not rows:return
        src=dest/f'{i}.in';file=dest/f'{i}.json';src.write_text(''.join(s+'\n' for s in rows))
        if file.exists():rows=json.loads(file.read_bytes())['next'];continue
        # The basic cap-four projection quickly drops most children.
        z=subprocess.check_output([w/'traffic',src,'4'],input=raw,text=True).splitlines();live=[s for s in z if not s.startswith('0 ')]
        var=[];single=[];fixed=[]
        for s in live:
            mask,ar=parse(s);ids=[j for j,a in enumerate(ar) if a[3]!='.']
            if len(ids)==2:var.append(s);continue
            if not ids:fixed.append(s);continue
            g,t,arm,cut,encoded=reindex(G,tr,ar,ids[0]);test=dest/'one.in';test.write_text(' '.join(map(str,(*arm,mask)))+'\n')
            v=int(subprocess.check_output([w/'borders-check',test],input=encoded,text=True).split()[-1]);single.append([s,v])
        f=dest/f'{i}.var';f.write_text(''.join(s+'\n' for s in var))
        if not var:out=[]
        else:
            if mid:
                tab=dest/f'{i}.rules';prepare(w,ch,name,[f],tab);cmd=[w/'root-pair',f,'4','2000',tab]
            else:cmd=[w/'feedback',f,'4','2200','5']
            out=subprocess.check_output(cmd,input=raw,text=True).splitlines()
        valid=[s for s in out if not s.startswith('0 ')]+fixed+[str(v)+s[s.index(' '):] for s,v in single if v]
        nxt=[];terminal=[]
        for s in valid:
            v=list(children(s,depth));nxt.extend(v)
            if not v:terminal.append(s)
        r=dict(counts=[len(rows),len(live),len(var),len(valid),len(nxt)],single=single,fixed=fixed,live=valid,terminal=terminal,next=nxt)
        tmp=file.with_suffix('.tmp');tmp.write_text(json.dumps(r));tmp.replace(file);rows=nxt;print(mid,i,r['counts'],flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
