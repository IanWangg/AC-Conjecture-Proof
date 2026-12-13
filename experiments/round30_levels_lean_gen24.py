#!/usr/bin/env python3
"""Round 30 (levels): Lean data for a trivially-cyclic closure of Q_m = <x,y | R^m> (Corollary D2).

Input: a side-B certificate certificates/round30_levels_<TAG>_m<M>_sideB.json (coordinator-ac-v1,
start sigma(AK(3)), target (red(W c), v)), the rotation W of R^{+-1}, and c with R in <<c^M>>.
Output: lean/ACResearch/Round30/Levels<NAME>Cert.lean with
  * acEquiv_wit : AK(3) ~AC (W c, v) in F2 -- the Round 27 CokernelAutCert paths AK(3) -> sigma(AK(3))
    (letter-mapped and composed for composite sigma) followed by the side-B moves, checked in segments;
  * acEquiv_pq  : basis (p, q) with the exponent sums of (W c, v) ~AC (x, y);
  * deriv_ok    : c = product of conjugates of (W c)^{+-1} and (c^M)^{+-1} (W in <<c^M>>);
  * W_conj      : mk W = g^-1 * mk R^{+-1} * g (W is a cyclic conjugate of R^{+-1}).
Usage: python3 -B experiments/round30_levels_lean_gen24.py TAG M R W c NAME [--seg K]
"""
import json, os, re, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round30_levels_deriv import red, inv, INV, Elt, d_inv, d_simplify, verify
from round30_levels_m3deriv import syllable_mod

LET = {'swap': {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, 'invx': {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'},
       'invy': {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}}

def lw(w):
    return '[' + ', '.join(w) + ']'

def aut_moves(name):
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lean', 'ACResearch', 'Round27',
                          'CokernelAutCert.lean')).read()
    body = re.search(r'def moves_%s : List Move := \[(.*?)\n\]' % name, s, re.S).group(1)
    out = []
    for tok in re.finditer(r'\.(inv|mul|conj)\s+(\d)(?:\s+(\d)|\s+\[([^\]]*)\])?', body):
        op = tok.group(1)
        if op == 'inv': out.append(('inv', int(tok.group(2))))
        elif op == 'mul': out.append(('mul', int(tok.group(2)), int(tok.group(3))))
        else: out.append(('conj', int(tok.group(2)), ''.join(t.strip() for t in tok.group(4).split(',') if t.strip())))
    return out

def replay(pair, moves):
    u = list(pair)
    for m in moves:
        if m[0] == 'inv': u[m[1]] = inv(u[m[1]])
        elif m[0] == 'mul': u[m[1]] = red(u[m[1]] + u[m[2]])
        else: u[m[1]] = red(m[2] + u[m[1]] + inv(m[2]))
    return u

def mapw(mu, w): return ''.join(mu[ch] for ch in w)

def main():
    tag, M, R, W, c, name = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
    seg = 4
    if '--seg' in sys.argv: seg = int(sys.argv[sys.argv.index('--seg') + 1])
    cert = json.load(open('certificates/round30_levels_%s_m%d_sideB.json' % (tag, M)))
    ak3 = ['xxxYYYY', 'xyxYXY']
    start = cert['start']
    sb = []
    for m in cert['moves']:
        if m['op'] == 'inv': sb.append(('inv', m['i']))
        elif m['op'] == 'mul':
            assert m.get('side', 'R') == 'R' and m.get('sign', 1) == 1
            sb.append(('mul', m['i'], m['j']))
        else: sb.append(('conj', m['i'], m['w']))
    # prefix AK(3) -> sigma(AK(3)) by composing CokernelAutCert paths
    note = re.search(r'sigma=([a-z+]+)', cert['note']).group(1)
    sigs = note.split('+')
    pre = []
    if note != 'invx+invx':
        mu = {ch: ch for ch in 'xXyY'}
        for sg in sigs:
            pre += [(m[0], m[1], mapw(mu, m[2])) if m[0] == 'conj' else m for m in aut_moves(sg)]
            mu = {ch: mu[LET[sg][ch]] for ch in 'xXyY'}
    assert replay(ak3, pre) == [red(w) for w in start], (replay(ak3, pre), start)
    moves = pre + sb
    Wc = red(W + c)
    final = replay(ak3, moves)
    v = final[1]
    assert final[0] == Wc, (final, Wc)
    # W conjugate to R^{+-1}: W = g^-1 R^e g
    conj = None
    for e, Rr in ((True, R), (False, inv(R))):
        for k in range(len(Rr)):
            if Rr[k:] + Rr[:k] == W:
                conj = (Rr[:k], e); break
        if conj: break
    assert conj
    g, e = conj
    assert red(inv(g) + (R if e else inv(R)) + g) == red(W)
    # derivation: W in <<c^M>>
    letter = c.lower()
    sign = 1 if c == letter else -1                    # letter^M = (c^M)^sign
    w = W; ntot = []
    while True:
        el = syllable_mod(w, letter, M, (1, sign))
        ntot = el.n + ntot      # w = v n ; previous: W = w ntot_prev  => W = v n ntot_prev
        if el.v == w: break
        w = el.v
    assert w == '', ('W not in <<c^M>>', w)
    rels = [Wc, c * M]
    dW = d_simplify(ntot)
    assert verify(W, dW, rels)
    dc = d_simplify(d_inv(dW) + [('', 0, 1)])
    assert verify(c, dc, rels)
    # basis (p, q): p = c, q a primitive word with ev(q) = ev(v) (search short words), plus moves
    ev = lambda u: (u.count('x') - u.count('X'), u.count('y') - u.count('Y'))
    evv = ev(v)
    cands = []
    for L in range(1, 8):
        from itertools import product
        for t in product('xXyY', repeat=L):
            q = ''.join(t)
            if red(q) == q and ev(q) == evv: cands.append(q)
        if cands: break
    p = c
    # BFS from (p, q) to (x, y) with LeanCert moves
    found = None
    for q in cands:
        startpq = (p, q); seen = {startpq: None}; dq = deque([startpq])
        while dq:
            s = dq.popleft()
            if s == ('x', 'y'): break
            for i in (0, 1):
                j = 1 - i
                nbs = [('inv', i)] + [('mul', i, j)] + [('conj', i, gch) for gch in 'xXyY']
                for mv in nbs:
                    t = tuple(replay(list(s), [mv]))
                    if t not in seen and max(len(t[0]), len(t[1])) <= len(q) + 1:
                        seen[t] = (s, mv); dq.append(t)
        if ('x', 'y') in seen:
            path = []; s = ('x', 'y')
            while seen[s]: s, mv = seen[s]; path.append(mv)
            found = (q, list(reversed(path))); break
    assert found
    q, pqm = found
    def lm(m):
        return '.inv %d' % m[1] if m[0] == 'inv' else ('.mul %d %d' % (m[1], m[2]) if m[0] == 'mul' else '.conj %d %s' % (m[1], lw(m[2])))
    states = [ak3]
    for m in moves: states.append(replay(states[-1], [m]))
    n = len(moves)
    cuts = [round(k * n / seg) for k in range(seg + 1)]
    ns = 'ACResearch.Round30.Levels%sCert' % name
    Lf = []
    Lf.append('import ACResearch.Round26.QnUniformCert\nimport ACResearch.Round30.LevelsDeriv\n')
    Lf.append('set_option maxRecDepth 200000\n')
    Lf.append('/-!\n# Round 30 (levels track): generated data for the closure of `⟨x, y | R^%d⟩`, R = %s (%s)\n\n'
              'Generated by `experiments/round30_levels_lean_gen24.py` from\n'
              '`certificates/round30_levels_%s_m%d_sideB.json` (%d side-B moves, after %d moves of the Round 27\n'
              '`CokernelAutCert` paths for the signed-letter start `%s`).\n\n'
              '* `acEquiv_wit`: AK(3) ~AC `(W c, v)` in `F₂`, `W = %s` (a cyclic conjugate of `R^{%s1}`),\n'
              '  `c = %s`, `v = %s`.\n'
              '* `W_conj`: `W = g⁻¹ R^{%s1} g` with `g = %s`.\n'
              '* `deriv_ok`: `c` is a product of %d conjugates of `(W c)^{±1}`, `(c^%d)^{±1}` (`W ∈ ⟨⟨c^%d⟩⟩`).\n'
              '* `acEquiv_pq`: `(p, q) = (%s, %s)` ~AC `(x, y)`.\n\n'
              'All checks are kernel evaluations (`decide`); no `native_decide`, no `sorry`.\n-/\n'
              % (M, R, tag, tag, M, len(sb), len(pre), note, W, '+' if e else '-', c, v, '+' if e else '-', g or '1',
                 len(dc), M, M, p, q))
    Lf.append('namespace %s\n' % ns)
    Lf.append('open ACResearch.Round24 ACResearch.Round24.Cert ACResearch.Round26 ACResearch.Round30.LevelsDeriv\n')
    Lf.append('def sW : Word := %s\n' % lw(Wc))
    Lf.append('def tW : Word := %s\n' % lw(v))
    Lf.append('def cW : Word := %s\n' % lw(c))
    Lf.append('def WW : Word := %s\n' % lw(W))
    Lf.append('def RW : Word := %s\n' % lw(R))
    Lf.append('def cnW : Word := %s\n' % lw(c * M))
    Lf.append('def gW : Word := %s\n' % lw(g))
    for k in range(seg):
        a, b = cuts[k], cuts[k + 1]
        Lf.append('def s%d : Fin 2 → Word := ![%s, %s]\n' % (k, lw(states[a][0]), lw(states[a][1])))
        Lf.append('def m%d : List Move := [\n  ' % k + ',\n  '.join(lm(t) for t in moves[a:b]) + '\n]\n')
    Lf.append('def s%d : Fin 2 → Word := ![sW, tW]\n' % seg)
    for k in range(seg):
        Lf.append('theorem seg%d : check s%d s%d m%d = true := by decide\n' % (k, k, k + 1, k))
    Lf.append('theorem s0_eq : s0 = QnUniformCert.ak3 := rfl\n')
    chain = 'check_sound seg0'
    for k in range(1, seg): chain = '(%s).trans (check_sound seg%d)' % (chain, k)
    Lf.append('theorem acEquiv_wit : ACEquiv (decode QnUniformCert.ak3) (decode ![sW, tW]) := by\n'
              '  have h : ACEquiv (decode s0) (decode s%d) := %s\n  rw [s0_eq] at h\n  exact h\n' % (seg, chain))
    Lf.append('def pqW : Fin 2 → Word := ![%s, %s]\n' % (lw(p), lw(q)))
    Lf.append('def movesPQ : List Move := [%s]\n' % ', '.join(lm(m) for m in pqm))
    Lf.append('theorem check_pq : check pqW ![[x], [y]] movesPQ = true := by decide\n')
    Lf.append('theorem acEquiv_pq : ACEquiv (decode pqW) (decode ![[x], [y]]) := check_sound check_pq\n')
    atoms = ',\n  '.join('(%s, %s, %s)' % (lw(gg), 'true' if j == 1 else 'false', 'true' if ee > 0 else 'false')
                         for gg, j, ee in dc)
    Lf.append('def derivC : List Atom := [\n  %s\n]\n' % atoms)
    Lf.append('theorem deriv_ok : foldA sW cnW [] derivC = FreeGroup.reduce cW := by decide\n')
    Rexpr = 'FreeGroup.mk RW' if e else '(FreeGroup.mk RW)⁻¹'
    Lf.append('theorem W_conj : FreeGroup.mk WW = (FreeGroup.mk gW)⁻¹ * %s * FreeGroup.mk gW := by\n'
              '  rw [%sFreeGroup.inv_mk, FreeGroup.mul_mk, FreeGroup.mul_mk]\n'
              '  exact FreeGroup.reduce.exact (by decide)\n' % (Rexpr, '' if e else 'FreeGroup.inv_mk, '))
    Lf.append('end %s\n' % ns)
    for t in ['acEquiv_wit', 'acEquiv_pq', 'deriv_ok', 'W_conj']:
        Lf.append('#print axioms %s.%s' % (ns, t))
    out = 'lean/ACResearch/Round30/Levels%sCert.lean' % name
    open(out, 'w').write('\n'.join(Lf) + '\n')
    json.dump({'format': 'round30-derivation-v1', 'orbit': tag, 'm': M, 'R': R, 'W': W, 'c': c, 'v': v,
               'relators': rels, 'claim': 'c = prod g r_j^e g^-1 in F2 (r_0 = W c, r_1 = c^m): W lies in <<c^m>>',
               'atoms': [[gg, j, ee] for gg, j, ee in dc]},
              open('certificates/round30_levels_%s_m%d_deriv.json' % (tag, M), 'w'), indent=1)
    print('wrote', out, 'moves', n, '(prefix %d)' % len(pre), 'atoms', len(dc), 'pq', (p, q), pqm, 'W=g^-1 R^e g', g, e)

if __name__ == '__main__':
    main()
