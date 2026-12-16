#!/usr/bin/env python3
"""round54_thick_pendant.py -- Round 54, track thick.  Written for this round.

For the output of round54_thick_slide.py: for every slid diagram with verdict CUTVERTEX, the dual Whitehead graph of
the slid diagram (vertices = sides x, X, y, Y, z, Z of the beta-curves; an alpha-arc from letter w[i] to w[i+1] of a
dual word joins w[i]^-1 and w[i+1]) is split at each cut vertex; the script reports which single vertices are cut off
and their degree (= number of intersections of that beta-curve with the new alpha-system), aggregated.

Second part (per DM diagram): the length of the shortest relator of its reading, whether some level slide produces a
wave at a degree-2 side of beta_1 (dual letter x), some other wave, or no wave, and whether all slides are non-DM.

Usage: python3 -I -B round54_thick_pendant.py SLIDE_OUTPUT
"""
import sys, re
from collections import Counter
LET='xXyYzZ'
def graph(ws):
    E=[]
    for w in ws:
        n=len(w)
        for i in range(n):
            E.append((w[i].swapcase(), w[(i+1)%n]))
    return E
def comps(vs, E, skip):
    vs=[v for v in vs if v!=skip]; adj={v:set() for v in vs}
    for a,b in E:
        if a!=skip and b!=skip: adj[a].add(b); adj[b].add(a)
    seen=set(); cs=[]
    for v in vs:
        if v in seen: continue
        st=[v]; c={v}; seen.add(v)
        while st:
            u=st.pop()
            for w in adj[u]:
                if w not in seen: seen.add(w); c.add(w); st.append(w)
        cs.append(c)
    return cs
cnt=Counter()
for line in open(sys.argv[1]):
    m=re.search(r'dual (\S+) verdict CUTVERTEX', line)
    if not m: continue
    ws=m.group(1).split(','); E=graph(ws)
    deg=Counter()
    for a,b in E: deg[a]+=1; deg[b]+=1
    vs=[v for v in LET if deg[v]]
    res=set()
    for v in vs:
        cs=comps(vs,E,v)
        if len(cs)>1:
            for c in cs:
                if len(c)==1:
                    u=next(iter(c)); res.add((u, deg[u]))
                else:
                    res.add(('comp%d'%len(c), 0))
    cnt[tuple(sorted(res))]+=1
for k,n in cnt.most_common(): print(n, k)


def pend(ws):
    E=graph(ws); deg=Counter()
    for a,b in E: deg[a]+=1; deg[b]+=1
    out=set()
    for u in deg:
        nb=set(b if a==u else a for a,b in E if (a==u)!=(b==u))
        if len(nb)==1 and deg[u]<=2 and not any(a==u and b==u for a,b in E): out.add((u.lower(),deg[u]))
    return out
diags=[]; cur=None
print('# per DM diagram: (shortest relator length, wave type, all slides non-DM?, has level moves)')
for line in open(sys.argv[1]):
    if line.startswith('DM diagram'):
        cur={'reading':line.split('reading ')[1].split(' (')[0],'res':[]}; diags.append(cur)
    m=re.search(r'slid: .* dual (\S+) verdict (\S+)', line)
    if m and cur is not None:
        cur['res'].append((m.group(2), pend(m.group(1).split(','))))
c=Counter()
for d in diags:
    r1len=min(len(w) for w in d['reading'].split(','))
    has_b1=any(v=='CUTVERTEX' and any(p[0]=='x' and p[1]==2 for p in pp) for v,pp in d['res'])
    has_wave=any(v=='CUTVERTEX' for v,pp in d['res'])
    alln=all(v!='DM' for v,pp in d['res'])
    c[(r1len, 'beta1-side-wave' if has_b1 else ('wave' if has_wave else 'no-wave'), 'all-nonDM' if alln else 'some-DM', len(d['res'])>0)]+=1
for k,n in sorted(c.items()): print(n, k)
