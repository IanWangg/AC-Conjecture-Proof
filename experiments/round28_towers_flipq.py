#!/usr/bin/env python3
"""Round 28 (towers): assemble a round24-quotient-ac-v1 certificate AK(3) ~AC (x, y) in <x,y | R^2>
from two F2 certificates (coordinator-ac-v1, written by round28_towers_cert.py from the paths of
round28_towers_flipcert.py) and one relator substitution:
  AK(3) -> sigma(AK(3))          the Round 27 moves `moves_<SIG>` of lean/ACResearch/Round27/CokernelAutCert.lean
  sigma(AK(3)) -> (e0, e1)       certificate A (F2), e0 ~ W c and e1 ~ v up to rotation/inversion
  (e0, e1) -> (W c, v)           explicit INV/CONJ alignment moves
  (W c, v) -> (W^{-1} c, v)      QSUB: (W c)^{-1} W^{-1} c = c^{-1} W^{-2} c, a conjugate of R^{-+2}
  (W^{-1} c, v) -> basis         certificate B (F2), then INV moves to (x, y).
Conventions: coordinator/Lean conj r <- g r g^-1 is written as CONJ with g^-1 (CONJ i g: u_i <- g^-1 u_i g).
Usage: python3 -B experiments/round28_towers_flipq.py R W c v SIG CERT_A CERT_B OUT
"""
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def fr(w):
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]: st.pop()
        else: st.append(ch)
    return ''.join(st)

def lean_moves(sig):
    txt = open(os.path.join(ROOT, 'lean/ACResearch/Round27/CokernelAutCert.lean')).read()
    body = re.search(r'def moves_%s : List Move := \[\n(.*?)\n\]' % sig, txt, re.S).group(1)
    tgt = re.search(r'def tgt_%s : Fin 2 → Word := !\[\[(.*?)\], \[(.*?)\]\]' % sig, txt)
    tw = [''.join(t.split(', ')) for t in tgt.groups()]
    mv = []
    for m in re.finditer(r'\.(inv|mul|conj) (\d)(?: (\d))?(?: \[(.*?)\])?', body):
        op, i, j, g = m.groups()
        if op == 'inv': mv.append(('inv', int(i)))
        elif op == 'mul': mv.append(('mul', int(i), int(j)))
        else: mv.append(('conj', int(i), ''.join(g.split(', '))))
    return mv, tw

def from_coord(path):
    d = json.load(open(path)); mv = []
    for m in d['moves']:
        if m['op'] == 'inv': mv.append(('inv', m['i']))
        elif m['op'] == 'mul':
            assert m['side'] == 'R' and m['sign'] == 1; mv.append(('mul', m['i'], m['j']))
        else: mv.append(('conj', m['i'], m['w']))
    return d['start'], mv

def replay(r, mv):
    r = [fr(r[0]), fr(r[1])]
    for m in mv:
        if m[0] == 'inv': r[m[1]] = inv(r[m[1]])
        elif m[0] == 'mul': r[m[1]] = fr(r[m[1]] + r[m[2]])
        else: r[m[1]] = fr(m[2] + r[m[1]] + inv(m[2]))
    return r

def align(e, d, i):
    """INV/CONJ moves (coordinator convention) turning the cyclically reduced e into the freely reduced d,
    where d = h core h^-1 and core is a rotation of e or e^-1."""
    mv = []
    h = ''
    core = d
    while len(core) > 1 and core[0] == INV[core[-1]]:
        h += core[0]; core = core[1:-1]
    rots = lambda w: [w[k:] + w[:k] for k in range(len(w))]
    if core not in rots(e):
        mv.append(('inv', i)); e = inv(e)
    k = rots(e).index(core)
    if k: mv.append(('conj', i, inv(e[:k])))
    if h: mv.append(('conj', i, h))
    return mv

def main():
    R, W, c, v, sig, ca, cb, out = sys.argv[1:9]
    ak3 = ['xxxYYYY', 'xyxYXY']
    # sig = s1+s2+...: AK(3) -> mu(AK(3)) with mu = s1 o s2 o ...; moves_s2 are transported by s1, etc.
    LET = {'swap': {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, 'invx': {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'},
           'invy': {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}}
    mu = {ch: ch for ch in 'xXyY'}; m0 = []; p = list(ak3)
    for sg in sig.split('+'):
        ms, tw = lean_moves(sg)
        ms = [(m[0], m[1], ''.join(mu[ch] for ch in m[2])) if m[0] == 'conj' else m for m in ms]
        p = replay(p, ms); assert p == [''.join(mu[ch] for ch in w) for w in tw], (p, tw)
        m0 += ms
        mu = {ch: mu[LET[sg][ch]] for ch in 'xXyY'}
    sa, ma = from_coord(ca); assert [fr(w) for w in sa] == p, (sa, p)
    p = replay(p, ma)
    Wc = fr(W + c)
    mal = align(p[0], Wc, 0) + align(p[1], v, 1)
    p = replay(p, mal); assert p == [Wc, v], p
    b0 = fr(inv(W) + c)
    sb, mb = from_coord(cb); assert [fr(w) for w in sb] == [b0, v], (sb, b0, v)
    pb = replay([b0, v], mb)
    fin = []
    if pb[0] in 'yY':   # (a, b) -> (b, a) by 8 primitive moves (round27_cokernel_leangen.swap_moves)
        a_, b_ = pb
        fin += [('mul', 1, 0), ('inv', 0), ('mul', 0, 1), ('conj', 0, a_), ('inv', 0),
                ('mul', 1, 0), ('conj', 1, inv(b_)), ('inv', 0)]
        pb = replay(pb, fin); assert pb[0] in 'xX' and pb[1] in 'yY', pb
        pb0 = pb
    else:
        pb0 = pb
    if pb0[0] != 'x': assert pb0[0] == 'X'; fin.append(('inv', 0))
    if pb0[1] != 'y': assert pb0[1] == 'Y'; fin.append(('inv', 1))
    assert replay(replay([b0, v], mb), fin) == ['x', 'y'], pb
    q = []
    for m in m0 + ma + mal:
        q.append(['INV', m[1]] if m[0] == 'inv' else ['RMUL', m[1], 1] if m[0] == 'mul' else ['CONJ', m[1], inv(m[2])])
    q.append(['QSUB', 0, b0])
    for m in mb + fin:
        q.append(['INV', m[1]] if m[0] == 'inv' else ['RMUL', m[1], 1] if m[0] == 'mul' else ['CONJ', m[1], inv(m[2])])
    counts = {k: sum(1 for m in q if m[0] == k) for k in ('INV', 'RMUL', 'CONJ', 'QSUB')}
    cert = {'format': 'round24-quotient-ac-v1', 'group': '<x,y | (%s)^2>' % R, 'relators': [R * 2],
            'name': 'AK(3)', 'start': ak3, 'target': ['x', 'y'],
            'conventions': 'INV i: u_i<-u_i^-1; RMUL i e: u_i<-u_i u_{1-i}^e; CONJ i g: u_i<-g^-1 u_i g; '
                           'QSUB i w: u_i<-w with u_i^-1 w in the normal closure of the relators (identity in Q)',
            'note': 'Round 28 towers flip closure: AK(3) -> %s(AK(3)) (Round 27 CokernelAutCert moves_%s) -> (W c, v) '
                    'in F2 -> QSUB W c -> W^-1 c -> (x, y) in F2; W=%s c=%s v=%s' % (sig, sig, W, c, v),
            'moves': q, 'counts': counts}
    json.dump(cert, open(out, 'w'), indent=0)
    print('wrote', out, counts, 'total', len(q))

main()
