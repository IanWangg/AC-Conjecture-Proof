#!/usr/bin/env python3
"""Round 33, track bridge4: replay an AC certificate (ops inv/mul/conj/swap, semantics of
experiments/round24_coordinator_acverify.py) and print the state after every move as "k r0 r1" (cyclically
reduced).  Input of `round33_bridge4_open --pairs` (classes, Whitehead lengths, lengths in the frozen frame).
Usage: round33_bridge4_replay.py CERT.json"""
import json, sys
def inv(w): return w[::-1].swapcase()
def fred(w):
    o=[]
    for c in w:
        if o and o[-1]==c.swapcase(): o.pop()
        else: o.append(c)
    return ''.join(o)
def cyc(w):
    w=fred(w)
    while len(w)>=2 and w[0]==w[-1].swapcase(): w=w[1:-1]
    return w
c=json.load(open(sys.argv[1]))
r=list(c['start'])
print(0, cyc(r[0]), cyc(r[1]))
for k,m in enumerate(c['moves'],1):
    op=m['op']
    if op=='inv': r[m['i']]=inv(r[m['i']])
    elif op=='mul':
        i,j=m['i'],m['j']; s=r[j] if m['sign']==1 else inv(r[j])
        r[i]=fred(r[i]+s) if m['side']=='R' else fred(s+r[i])
    elif op=='conj': r[m['i']]=fred(m['w']+r[m['i']]+inv(m['w']))
    elif op=='swap': r[m['i']],r[m['j']]=r[m['j']],r[m['i']]
    else: raise SystemExit('op '+op)
    print(k, cyc(r[0]), cyc(r[1]))
