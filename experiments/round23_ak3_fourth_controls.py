"""Replay three simultaneous triples and one simultaneous pair on a literal folded tree."""
from pathlib import Path
import json,sys,subprocess
from round23_ak3_extra_triple import enc
def main(w):
    sources=[2,0,10];targets=[11,12,3];root='yxy';v=json.loads((w/'fork-controls.json').read_bytes())[root]
    assert v['sources']==sources and v['targets']==targets
    fullmove=list(zip(sources,targets));ctrl=[[fullmove,list(zip(sources,sources)),list(zip(sources,sources)),fullmove[:2]]]
    head=(w/'fork-yxy.native').read_text().split();pos=2
    for j in range(3):pos+=2+3*int(head[pos+1])
    text=' '.join(map(str,head[:pos]+enc([ctrl])))+'\n';raw=(w/'fork-yxy.audit').read_text().split();n=int(raw[0]);f=w/'extra-control.audit';f.write_text(' '.join(map(str,raw[:1+4*n]+enc([ctrl])))+'\n')
    item=(w/'fork-yxy.sectors').read_text();assert subprocess.check_output([w/'traffic',w/'fork-yxy.sectors','3'],input=text,text=True)==item
    assert subprocess.check_output([w/'tracks-check',f,'3'],input=item,text=True)==item
    (w/'fourth-controls.json').write_text(json.dumps(dict(transport=v['transport'],pairs=fullmove[:2],controls=item.splitlines(),accepted_by=['traffic','tracks-check'])))
    print('retained the literal fourth transport',fullmove[:2],v['transport'])
if __name__=='__main__':main(Path(sys.argv[1]))
