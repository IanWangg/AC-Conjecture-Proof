# round54_thick_m32res.py -- Round 54, track thick: joins the m = 32 verdict files (o32.*, L32.filter, L32.cand.dtest,
# segment summaries) into results/round54_thick_m32.txt and the pslq certificates into a permcheck-able JSON.
# Run in the directory of the m = 32 segment files (experiments/round54_thick_runs.sh section 2).
import json, sys, os
# usage: mkm32res.py OUT_TXT OUT_JSON   (run in the dm scratch directory after mk32.sh)
out_txt, out_json = sys.argv[1], sys.argv[2]
L = []
L.append('# Round 54 thick: m = 32 enumeration (segments L32s1-L32s3; complete when L32s3 ends with COMPLETE), dmfilter/dtest and group verdicts (research/round-54-thick.md section 2.1). Group verdicts: pslq 13 7, pslq 61 11 --pmin 17; for the D_FAIL orbits also pslq 113 --pmin 62 and round54_thick_pslsearch.py (time-capped)')
L.append('# commands: dm52 --dmenum 32 32 L32s1 --timelimit 2700 ; dm52 --dmenum 32 32 L32s2 --from 597 --timelimit 3000' + (' ; dm52 --dmenum 32 32 L32s3 --from 1237 --timelimit 900' if os.path.exists('L32s3.dmsum.txt') else ''))
for seg in ('L32s1', 'L32s2', 'L32s3'):
    fn = seg + '.dmsum.txt'
    if os.path.exists(fn):
        L.append('## %s.dmsum.txt' % seg)
        L += [l.rstrip('\n') for l in open(fn)]
ver = {}
for fn, tag in (('o32.p13', 'pslq13'), ('o32.p61', 'pslq61'), ('dfail32.p113', 'pslq113'), ('dfail32.psl', 'pslsearch')):
    if not os.path.exists(fn):
        continue
    for l in open(fn):
        k, r = l.rstrip('\n').split('\t', 1)
        if r.startswith('QUOT') and k not in ver:
            ver[k] = ('NONTRIVIAL', r[5:].split(' IMG')[0], r[5:])
tcr = {}
for l in open('o32.tc'):
    k, r = l.rstrip('\n').split('\t')
    tcr[k] = r
    if r == 'ORDER 1':
        ver[k] = ('TRIVIAL', 'Todd-Coxeter index 1', '')
    elif r.startswith('ORDER ') and k not in ver:
        ver[k] = ('NONTRIVIAL', 'finite, Todd-Coxeter order ' + r[6:], '')
cls = {}
two = {}
for l in open('o32.two'):
    t, o = l.rstrip('\n').split('\t'); two[o] = t
for l in open('o32.cls'):
    f = l.rstrip('\n').split('\t'); cls[f[0]] = f[1]
filt, dt = {}, {}
if os.path.exists('L32.filter'):
    for l in open('L32.filter'):
        f = l.rstrip('\n').split('\t'); filt[f[0]] = f[4]
if os.path.exists('L32.cand.dtest'):
    for l in open('L32.cand.dtest'):
        f = l.split()
        if len(f) > 1:
            dt[f[1]] = 'D_FAIL' if 'D_FAIL' in f else ('D_OK' if 'D_OK' in f else ('NO_EMB' if 'NO_EMB' in f else '?'))
def chain(k):
    if not filt:
        return ''
    v = filt.get(k, 'not filtered')
    return (v + '/' + dt.get(k, 'not tested') if v == 'CAND' else v) + '\t'
rows = []
for l in open('o32.tsv'):
    k = l.split('\t')[0]
    if k in ver:
        v = ver[k][0] + '\t' + ver[k][1]
    else:
        c = cls.get(two.get(k, ''), 'tight (no primitive relator)' if k not in two else 'unclassified')
        tc = {'FAIL': 'Todd-Coxeter 2e5 cosets FAIL'}.get(tcr.get(k, ''), 'Todd-Coxeter ' + tcr[k] if k in tcr else 'Todd-Coxeter not reached (GAP time cap)')
        v = 'OPEN\tpslq 61 NONE; ' + tc + '; ' + c + ('; D_FAIL follow-up: pslq 113 (p 62-113) and pslsearch (tight, p 13-29) NONE or not finished' if dt.get(k) == 'D_FAIL' else '')
    rows.append(k + '\t' + chain(k) + v)
if filt:
    L.append('## orbits with DM diagrams (complete m = 32 list): key, dmfilter/dtest verdict, group verdict, detail')
else:
    L.append('## orbits with DM diagrams found in these segments (not yet D_FAIL-tested): key, verdict, detail')
L += rows
open(out_txt, 'w').write('\n'.join(L) + '\n')
orb = {k: {"method": "QUOT", "detail": v[2]} for k, v in ver.items() if v[0] == 'NONTRIVIAL' and v[2]}
json.dump({"description": "Round 54 thick: PSL(2,p) certificates (pslq) for the m = 32 orbits with DM diagrams found in segments L32s1, L32s2" + (", L32s3" if os.path.exists("L32s3.dmsum.txt") else ""), "orbits": orb}, open(out_json, 'w'))
from collections import Counter
print(len(rows), Counter(r.split('\t')[1] for r in rows))
if filt:
    print(Counter((r.split('\t')[1], r.split('\t')[2]) for r in rows))
