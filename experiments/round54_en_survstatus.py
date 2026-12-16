#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §3.3): status of Round 53's 37 survivors (results/round53_en_summary.txt, §1.5 lists)
against the Round 54 certificate files (SL(3, p), GQuotients cycle types, orbital counts) and optional extra certificate files.
Slices: 'Cl(9,0)' = the six Cl(9, 0) survivors (round-53-en.md §1.5), 'Cl(9,2)' = the other two of the 8 Cl(9, 2) survivors,
'T(2,P)' = Cl(9, 0) against the other torus orbits (16), 'Cl(10,0)' (7), 'Cl(9,4)' (6).  Run from the repository root.
usage: round54_en_survstatus.py [EXTRA_CERT ...]"""
import re, sys
CL90 = {'xxxxxxxxyXXXXXXXyyyxyyyxYXYYY', 'xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy', 'xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY',
        'xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy', 'xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY', 'xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy'}
lines=open('results/round53_en_summary.txt').read().split('\n')
pairs=[]; sec=None
for l in lines:
    if l.startswith('## §1.5 degree-9 transitive actions'): sec='A'; continue
    if l.startswith('## §1.5 (added)'): sec='B'; continue
    if l.startswith('##'): sec=None; continue
    m=re.match(r'\s*OPEN (\S+) (\S+) ([xyXY]+)', l)   # (the summary truncates one long t: XYXYYXYXYxyyxyxyyx[Y])
    if m and sec: pairs.append((sec,)+m.groups()+(l.rstrip().endswith('\\'),))   # last field: t truncated (line ends with a backslash)
lab=[]; nb=0
for p in pairs:
    if p[0]=='A': lab.append('Cl(9,0)' if p[1] in CL90 else 'Cl(9,2)')
    else:
        nb+=1; lab.append('T(2,P)' if nb<=16 else ('Cl(10,0)' if nb<=23 else 'Cl(9,4)'))
cert={}
def scan(fn, tags):
    W=None; H=''
    for l in open(fn):
        f=l.split()
        if not f or l.startswith('#'): continue
        if not l.startswith(' '): W=f[0]; H=f[3] if len(f)>3 else ''; continue
        if f[1] in tags: cert.setdefault((W,f[0]), (fn.split('/')[-1], f[1], f[2], H))
for fn,tags in [('certificates/round54_en_sl3sep_survivors.txt',('sl3',)),('certificates/round54_en_gqsep_survivors.txt',('sep',)),('certificates/round54_en_orbsep_survivors.txt',('orb','orb2'))]+[(a,('sep','orb','orb2','sl3')) for a in sys.argv[1:]]:
    scan(fn,tags)
n=0
for (sec,W,s,t,trunc),L in zip(pairs,lab):
    c=cert.get((W,t))
    if c is None and trunc:   # truncated t: the certificate word must extend it, and be unique
        ext=[k for k in cert if k[0]==W and k[1].startswith(t)]
        if len(ext)==1: t=ext[0][1]; c=cert[ext[0]]
    if c:
        n+=1
        how=('SL(3,%s)' % c[2]) if c[1]=='sl3' else (c[3].replace('GAP-GQuotients-','')+(' (orbital counts)' if c[1] in ('orb','orb2') else ''))
    else: how='OPEN'
    print('%-9s %-45s %-16s %-45s %s' % (L,W,s,t,how))
print('separated', n, 'of', len(pairs))
