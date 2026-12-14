"""The 18 cases of the eight two-K NOSHAPE shapes (Round 41, Question 3), from the Round 39 certificate files.
Run from the repository root.  Usage: noshape8.py OUT.json"""
import sys, json
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round39_collapse_lib import load_classification
g, rows = load_classification()
ids = json.load(open('results/round39_collapse_ids.json'))
shapes = {s['sh'] for s in ids['shapes']}
EIGHT = """x+K y-1 x-1 y-1 x-1 y1 x+K-1 y-2 x1 y1 x-K-1 y1
x+K y-1 x-1 y-1 x-1 y1 x-K-1 y1 x+K-1 y-2 x1 y1
x+K y-1 x-1 y1 x-1 y1 x+K-1 y2 x1 y-1 x-K-1 y-1
x+K y-1 x-1 y1 x-1 y1 x1 y2 x+K-1 y-1 x-K-1 y-1
x+K y-1 x-1 y-1 x-1 y1 x1 y-2 x+K-1 y1 x-K-1 y1
x+K y-1 x-K-1 y-1 x-1 y1 x-1 y1 x+K-1 y2 x1 y-1
x+K y-1 x+K-1 y2 x1 y1 x-1 y1 x-1 y-1 x-K-1 y-1
x+K y-1 x+K-1 y2 x1 y-1 x-K-1 y-1 x-1 y1 x-1 y1""".split('\n')
out = []
for fn in ['certificates/round39_undirected_v20b26u_sep.txt', 'certificates/round39_undirected_f3b21x_sep.txt']:
    for l in open(fn):
        if l.startswith('#') or not l.strip():
            continue
        f = l.split()
        if f[0] not in ('MAT', 'PERM', 'FTHREE'):
            continue
        d = {'W': f[2], 'u': f[3], 'v': f[4]}
        sh, K, pr, fi = g['pair_template'](d)
        if sh in EIGHT:
            out.append(dict(shape=EIGHT.index(sh), sh=sh, K=K, pr=pr, fi=fi, W=f[2], u=f[3], v=f[4], file=fn.split('/')[-1], kind=f[0]))
for o in out:
    print(o['shape'], o['K'], o['pr'], o['W'], o['u'], o['v'], o['kind'])
json.dump(out, open(sys.argv[1], 'w'))
