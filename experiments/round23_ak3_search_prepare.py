"""Prepare cap-60 printed and replayed archive and the complete first layer."""
import sys,json,zipfile,re,hashlib
from pathlib import Path
from itertools import product
from round22_ak3_search_inputs import archive
from round22_ak3_search_strict import control_check
from free_waypoint_search import variants,words_upto
from elementary_verify import reduce,inverse
from round01_ak3_archive import cyclic_key
w=Path(sys.argv[1]).resolve()
def write(name,rows):
    (w/name).write_text(''.join('\t'.join(p)+'\n' for p in sorted(rows)))
for name in ['n_ak2_cyclic13','round01_ak3_archive_control']:
    control_check(w,json.loads((w/(name+'.json')).read_text()))
rows=set()
for name,start,moves,printed in archive.entries(w,'pure.zip',archive.FILE_PATTERNS[1]):
    for p in archive.trace(start,moves,printed,name):
        k=archive.pair_key(p)
        if sum(map(len,k))<=60: rows.add(k)
    assert archive.pair_key(p)==archive.pair_key(('x','y'))
write('known.tsv',rows)
a,b=(w/'seeds.tsv').read_text().splitlines()[6].split()
first=set()
for u,v,q in product(variants(a),variants(b),[q for q in words_upto(4) if len(q)==4]):
    c=cyclic_key(reduce(u+q+v+inverse(q)))
    if len(c)==25:first.add(c)
assert hashlib.sha256(('\n'.join(sorted(first))+'\n').encode()).hexdigest()=='6389f3e218dc9366cbb101d230e121d41d75fbcfb0897422821182a70396ab0e'
write('roots.tsv',[(c,cyclic_key(b)) for c in first])
