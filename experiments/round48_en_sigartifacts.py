#!/usr/bin/env python3
# Round 48, track en (research/round-48-en.md §1.3).
# For a closure signature file (--sig) of the Round 36-43 engines: find the exact torus family nodes whose start word has more
# than 60 letters (packing overflow), the word the engine actually processed for them (the component's least word, which is the
# unpacked garbage word when the family consists of the start word only), the nodes spawned from them (children and all
# descendants) and the end states recorded with the garbage word.  usage: sigartifacts.py SIGFILE [SIGFILE...]
import sys, re
def is_torus_cls(w):  # canonical torus class word x^P y^Q
    return re.fullmatch(r'x{2,}y{2,}', w) is not None
for fn in sys.argv[1:]:
    N = {}; C = {}; E = []
    for line in open(fn, errors='replace'):
        p = line.split()
        if not p: continue
        if p[0] == 'N':
            idx = int(p[1]); d = dict(kind=int(p[3]), depth=int(p[5]), W=p[6], s=p[7])
            for k in ('coset', 'comp', 'parent'):
                if k in p: d[k] = p[p.index(k) + 1]
            N[idx] = d
        elif p[0] == 'C':
            C[int(p[1])] = dict(W=p[2], mw=p[3], size=int(p[p.index('size') + 1]))
        elif p[0] == 'E':
            E.append(line.strip())
    longs = [i for i, d in N.items() if is_torus_cls(d['W']) and len(d['s']) > 60]
    kids = {}
    for i, d in N.items():
        kids.setdefault(int(d.get('parent', -1)), []).append(i)
    desc = set(); st = list(longs)
    while st:
        x = st.pop()
        for c in kids.get(x, []):
            if c not in desc: desc.add(c); st.append(c)
    out = []
    endart = 0
    for i in longs:
        d = N[i]; comp = int(d['comp']); c = C.get(comp, {}); u = c.get('mw', '?')
        ch = kids.get(i, [])
        e = [x for x in E if x.split()[1].startswith(d['W'] + '|' + u)] if u != '?' else []
        endart += len(e)
        out.append(f"node {i} ({d['W']}, |s|={len(d['s'])}) depth {d['depth']} comp {comp} size {c.get('size')} processed word |u|={len(u)} children {len(ch)}"
                   + (f" {[ (N[k]['W'], len(N[k]['s'])) for k in ch][:3]}" if ch else "") + (f" end states with u: {len(e)}" if e else ""))
    print(f"{fn}: nodes {len(N)}, long-start exact nodes {len(longs)}, artifact descendants {len(desc)}, artifact end states {endart}")
    for o in out: print("   ", o)
