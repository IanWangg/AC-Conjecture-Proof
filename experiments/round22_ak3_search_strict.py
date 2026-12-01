from pathlib import Path
import json,subprocess
from elementary_verify import replay

def check(work,proof,binary):
    path=work/'check.jsonl'
    path.write_text(''.join(json.dumps(m,separators=(',',':'))+'\n' for m in
                            [{'start':proof['start']},*proof['moves'],{'target':proof['target']}]))
    py=replay(proof)
    cpp=json.loads(subprocess.check_output([binary,path]))
    assert (py['moves'],py['peak_total_length'],py['endpoint'])==(cpp['moves'],cpp['raw_peak'],cpp['final_words'])
    return cpp

def control_check(w,proof):
    source=Path('experiments/round06_stable_proof_strict_verify.cpp').read_text()
    a,b=proof['start']
    sizes=list(map(len,(a,b)))
    adapted=source.replace('"xxxYYYY", "xyxYXY"',f'"{a}", "{b}"').replace('{7, 6}',str(sizes).replace('[','{').replace(']','}')).replace('peak = 13','peak = '+str(sum(sizes)))
    (w/'control.cpp').write_text(adapted)
    subprocess.run(['g++','-O2',w/'control.cpp','-o',w/'control'],check=True)
    return check(w,proof,w/"control")
