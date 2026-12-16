# For each BALLW line: find Dehn-reduced words of the ball without a 3-site (strongly reduced conjugates of u).
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from round47_exact_wordlib import *
cache = {}
for ln in open(sys.argv[1]):
    if not ln.startswith('BALLW'): continue
    f = ln.split(); W, s, cap = f[1], f[2], int(f[3]); full = f[6]
    if W not in cache: cache[W] = Rel(W)
    R = cache[W]; words = f[11:]
    dr = [w for w in words if R.dehn_reduced(w)]
    strong = sorted((w for w in dr if not R.sites(w, 3)), key=lambda w: (len(w), w))
    print('U3SCAN', W, s, 'cap', cap, 'full', full, 'ball', len(words), 'dehnred', len(dr), 'strong', len(strong), ' '.join(strong[:5]))
