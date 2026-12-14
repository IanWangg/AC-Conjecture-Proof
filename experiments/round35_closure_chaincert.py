#!/usr/bin/env python3
"""Round 35, track closure: turn a coincidence chain of round35_closure_open (--chains) into strict AC certificates.

A CHAIN block (printed by round35_closure_open.cpp --chains K [--chaing a,b,c,d]) describes two chains of frozen families
A and B that start at the same root state and reach the same normalised state (W, w*) with frames in different D-cosets.
Everything is re-derived here, independently of the C++ code:
  * the generator maps 0 x->xy, 1 x->xY, 2 y->yx, 3 y->yX, 4 swap, 5 x->X, 6 y->Y are re-implemented as word maps;
  * for every node the automorphism Delta (root coordinates -> node coordinates) is composed from the printed
    normaliser / Stab sequences and every printed word is re-checked against it (cyclic words up to inversion);
  * the frozen path inside every family is obtained from the C++ --connect search and EVERY step is re-checked here:
    p_{i+1} = canon(cycred(rot_a(p_i) rot_b(W^e))) for an explicit (a, b, e) found by exhaustive search;
  * every frozen step becomes explicit strict AC moves on the exact tuple in root coordinates (conj / inv / mul), so
    the chain is simulated letter for letter; the two end tuples are matched through phi = Delta_B^-1 Delta_A;
  * certificate = path B, adjustment to phi(end of A), then phi applied to the reversed path A: root -> phi(root).
Optional --prefix CERT.json: a Round 28 coordinator certificate whose replay passes through the root state; then the
output certificate starts at that certificate's start (E334 itself): prefix, glue, loop, phi(glue^-1), phi(prefix^-1).
Output: OUT.json (coordinator format, experiments/round24_coordinator_acverify.py) and OUT_elem.json
(ordinary-ac-elementary-v1, experiments/round24_coordinator_chirality_replay.py), both with automorphism and matrix.

Usage: python3 round35_closure_chaincert.py CHAINFILE K OPEN35_BINARY L BUDGET OUTPREFIX [--prefix CERT.json]
"""
import json
import subprocess
import sys

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
KEY = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}          # letter order of the C++ code (canonical forms compare codes)


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INVL[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def core(w):
    """w reduced -> (p, c) with w = p c p^-1 (freely), c cyclically reduced"""
    w = red(w)
    i, n = 0, len(w)
    while n - 2 * i >= 2 and w[i] == INVL[w[n - 1 - i]]:
        i += 1
    return w[:i], w[i:n - i]


def cycred(w):
    return core(w)[1]


def least_rot(w):
    if not w:
        return w
    best = None
    for i in range(len(w)):
        r = w[i:] + w[:i]
        k = tuple(KEY[c] for c in r)
        if best is None or k < best[0]:
            best = (k, r)
    return best[1]


def canon(w):
    c = cycred(w)
    a, b = least_rot(c), least_rot(inv(c))
    return a if tuple(KEY[x] for x in a) <= tuple(KEY[x] for x in b) else b


GEN = {
    0: {'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'},
    1: {'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'},
    2: {'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'},
    3: {'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'},
    4: {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'},
    5: {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'},
    6: {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'},
}
GINV = {0: 1, 1: 0, 2: 3, 3: 2, 4: 4, 5: 5, 6: 6}


class Aut:
    """automorphism of F(x,y) given by the images of x and y"""
    def __init__(self, ix='x', iy='y'):
        self.ix, self.iy = red(ix), red(iy)

    def __call__(self, w):
        out = []
        for c in w:
            out.append({'x': self.ix, 'X': inv(self.ix), 'y': self.iy, 'Y': inv(self.iy)}[c])
        return red(''.join(out))

    def after(self, other):          # self o other
        return Aut(self(other.ix), self(other.iy))

    def mat(self):
        ex = lambda w: (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
        a, c = ex(self.ix)
        b, d = ex(self.iy)
        return (a, b, c, d)


def gen_aut(g):
    return Aut(GEN[g]['x'], GEN[g]['y'])


def seq_aut(seq):
    """the automorphism applied by the C++ apply_seq(seq, .): generators in order (first applied first)"""
    A = Aut()
    for g in seq:
        A = gen_aut(g).after(A)
    return A


def seq_inv(seq):
    return [GINV[g] for g in reversed(seq)]


def parse_seq(s):
    return [] if s == '-' else [int(ch) for ch in s]


def mmul(p, q):
    return (p[0]*q[0] + p[1]*q[2], p[0]*q[1] + p[1]*q[3], p[2]*q[0] + p[3]*q[2], p[2]*q[1] + p[3]*q[3])


def minv(m):
    e = m[0]*m[3] - m[1]*m[2]
    return (e*m[3], -e*m[1], -e*m[2], e*m[0])


def pm(m, n):
    return m == n or m == tuple(-v for v in n)


# ------------------------------------------------------------------ exact AC moves on a tuple
class Tup:
    def __init__(self, words):
        self.t = [red(w) for w in words]
        self.moves = []

    def apply(self, m):
        op = m['op']
        if op == 'inv':
            self.t[m['i']] = red(inv(self.t[m['i']]))
        elif op == 'mul':
            k, l, s = m['i'], m['j'], m.get('sign', 1)
            o = self.t[l] if s == 1 else inv(self.t[l])
            self.t[k] = red(self.t[k] + o) if m.get('side', 'R') == 'R' else red(o + self.t[k])
        elif op == 'conj':
            self.t[m['i']] = red(m['w'] + self.t[m['i']] + inv(m['w']))
        elif op == 'swap':
            self.t[m['i']], self.t[m['j']] = self.t[m['j']], self.t[m['i']]
        self.moves.append(m)


def do_swap(tp):
    """exchange the two relators by strict moves (no 'swap' op): (a,b) -> (ab,b) -> (ab,B) -> (ab,a) -> (ab,A) -> (b,A) -> (b,a)"""
    a, b = tp.t[0], tp.t[1]
    for m in ({'op': 'mul', 'i': 0, 'j': 1, 'side': 'R', 'sign': 1}, {'op': 'inv', 'i': 1}, {'op': 'mul', 'i': 1, 'j': 0, 'side': 'R', 'sign': 1},
              {'op': 'conj', 'i': 1, 'w': b}, {'op': 'inv', 'i': 1}, {'op': 'mul', 'i': 0, 'j': 1, 'side': 'R', 'sign': 1},
              {'op': 'conj', 'i': 0, 'w': inv(a)}, {'op': 'inv', 'i': 1}):
        tp.apply(m)
    assert tp.t == [b, a]


def conjugator(M, T):
    """c with red(c M c^-1) == T for freely reduced conjugate words M, T, or None"""
    p, cm = core(M)
    q, ct = core(T)
    if len(cm) != len(ct):
        return None
    for i in range(max(1, len(cm))):
        if cm[i:] + cm[:i] == ct:
            v = cm[:i]
            c = red(q + inv(v) + inv(p))
            if red(c + M + inv(c)) == T:
                return c
    return None


def make_equal(tp, pos, target):
    """AC moves (inv, conj) on tp.t[pos] making it exactly target (target conjugate to it or its inverse)"""
    c = conjugator(tp.t[pos], target)
    if c is None:
        tp.apply({'op': 'inv', 'i': pos})
        c = conjugator(tp.t[pos], target)
        if c is None:
            raise SystemExit('make_equal: not conjugate up to inversion')
    if c:
        tp.apply({'op': 'conj', 'i': pos, 'w': c})
    assert tp.t[pos] == target


def find_step(p, q, W):
    """(a, b, e) with canon(cycred(rot_a(p) rot_b(W^e))) == q"""
    for e in (1, -1):
        We = W if e == 1 else inv(W)
        for a in range(len(p)):
            ra = p[a:] + p[:a]
            for b in range(len(We)):
                rb = We[b:] + We[:b]
                if canon(ra + rb) == q:
                    return a, b, e
    return None


def frozen_path(binary, W, a, b, L, budget):
    if canon(a) == canon(b):
        return [canon(a)]
    out = subprocess.run([binary, '--connect', W, a, b, str(L), str(budget)], capture_output=True, text=True).stdout.split('\n')
    if 'CONNECTED' not in out[0]:
        raise SystemExit('no frozen path found by --connect: ' + out[0])
    return [ln.strip() for ln in out[1:] if ln.strip()]


def walk_family(tp, pos_m, pos_f, Delta, W, path, nstep):
    """simulate a frozen path (canonical words in Delta-coordinates, W frozen) on the exact tuple in root coordinates"""
    Dinv = None
    Dinv = Delta[1]
    for i in range(len(path) - 1):
        st = find_step(path[i], path[i + 1], W)
        if st is None:
            raise SystemExit('frozen step not verified: %s -> %s (W %s)' % (path[i], path[i + 1], W))
        a, b, e = st
        nstep[0] += 1
        ra = path[i][a:] + path[i][:a]
        We = W if e == 1 else inv(W)
        rb = We[b:] + We[:b]
        make_equal(tp, pos_m, Dinv(ra))
        make_equal(tp, pos_f, Dinv(rb))
        tp.apply({'op': 'mul', 'i': pos_m, 'j': pos_f, 'side': 'R', 'sign': 1})
        assert canon(Delta[0](tp.t[pos_m])) == path[i + 1]


def build_chain(nodes, binary, L, budget, tag, nstep):
    """nodes: CNODE dicts from root to last.  Returns (Tup after the chain up to the start of the last node, pos of moving,
    pos of frozen, Delta of the last node (forward, inverse) as Aut pair, seq of last node)."""
    root = nodes[0]
    R0, S0 = root['root'][0], root['root'][1]
    tp = Tup([R0, S0])
    pos_m, pos_f = 0, 1
    seq = parse_seq(root['dseq']) + parse_seq(root['tseq'])
    Delta = (seq_aut(seq), seq_aut(seq_inv(seq)))
    assert canon(Delta[0](S0)) == root['W'], 'root frozen check'
    assert canon(Delta[0](R0)) == root['s'], 'root moving check'
    F0 = tuple(int(v) for v in root['root'][2].split(','))
    assert pm(tuple(int(v) for v in root['F'].split(',')), mmul(F0, minv(Delta[0].mat()))), 'root frame check'
    for k in range(1, len(nodes)):
        par, nd = nodes[k - 1], nodes[k]
        path = frozen_path(binary, par['W'], par['s'], nd['via'], L, budget)
        walk_family(tp, pos_m, pos_f, Delta, par['W'], path, nstep)
        # switch: the moving relator becomes frozen
        pos_m, pos_f = pos_f, pos_m
        seqk = seq + parse_seq(nd['dseq']) + parse_seq(nd['tseq'])
        D2 = (seq_aut(seqk), seq_aut(seq_inv(seqk)))
        assert canon(D2[0](tp.t[pos_f])) == nd['W'], 'node %s frozen check' % nd['idx']
        assert canon(D2[0](tp.t[pos_m])) == nd['s'], 'node %s moving check' % nd['idx']
        assert pm(tuple(int(v) for v in nd['F'].split(',')), mmul(F0, minv(D2[0].mat()))), 'node %s frame check' % nd['idx']
        seq, Delta = seqk, D2
    return tp, pos_m, pos_f, seq, Delta


def parse_block(lines):
    blk = {'A': [], 'B': [], 'virt': None, 'state': {}}
    for ln in lines:
        f = ln.split()
        if f[0] == 'CHAIN':
            blk['why'], blk['g'] = f[2], f[4]
        elif f[0] == 'CNODE':
            d = {'idx': f[2], 'W': f[8], 's': f[10], 'F': f[12], 'via': f[14], 'dseq': f[16], 'tseq': f[18]}
            if 'root' in f:
                r = f.index('root')
                d['root'] = (f[r + 1], f[r + 2], f[r + 3])
            blk[f[1]].append(d)
        elif f[0] == 'CVIRT':
            blk['virt'] = {'W': f[3], 'via': f[5], 'dseq': f[7]}
        elif f[0] == 'CSTATE':
            blk['state'][f[1]] = {'W': f[3], 'raw': f[5], 'sseq': f[7], 'F': f[9]}
    return blk


def to_elementary(moves):
    out = []
    def conj_word(i, w):
        for c in reversed(w):
            out.append({'op': 'conjugate', 'i': i, 'g': c})
    for m in moves:
        op = m['op']
        if op == 'inv':
            out.append({'op': 'invert', 'i': m['i']})
        elif op == 'conj':
            conj_word(m['i'], m['w'])
        elif op == 'mul':
            assert m.get('side', 'R') == 'R'
            if m.get('sign', 1) == 1:
                out.append({'op': 'multiply', 'i': m['i'], 'j': m['j']})
            else:
                out.append({'op': 'invert', 'i': m['j']})
                out.append({'op': 'multiply', 'i': m['i'], 'j': m['j']})
                out.append({'op': 'invert', 'i': m['j']})
        elif op == 'swap':
            raise SystemExit('swap not converted (not used)')
    return out


def inverse_moves(moves, tup_before):
    """moves m_1..m_n taking tuple X0 to Xn: return moves taking Xn back to X0 (exact)"""
    out = []
    for m in reversed(moves):
        op = m['op']
        if op == 'inv':
            out.append(dict(m))
        elif op == 'conj':
            out.append({'op': 'conj', 'i': m['i'], 'w': inv(m['w'])})
        elif op == 'mul':
            out.append({'op': 'mul', 'i': m['i'], 'j': m['j'], 'side': m.get('side', 'R'), 'sign': -m.get('sign', 1)})
        elif op == 'swap':
            out.append(dict(m))
    return out


def phi_moves(moves, phi):
    out = []
    for m in moves:
        if m['op'] == 'conj':
            out.append({'op': 'conj', 'i': m['i'], 'w': phi(m['w'])})
        else:
            out.append(dict(m))
    return out


def main():
    a = sys.argv[1:]
    chainfile, K, binary, L, budget, outp = a[0], int(a[1]), a[2], int(a[3]), int(a[4]), a[5]
    prefix = a[a.index('--prefix') + 1] if '--prefix' in a else None
    blocks, cur = [], None
    for ln in open(chainfile):
        if ln.startswith('CHAIN '):
            cur = [ln]
        elif cur is not None:
            if ln.startswith('ENDCHAIN'):
                blocks.append(parse_block(cur))
                cur = None
            else:
                cur.append(ln)
    blk = blocks[K - 1]
    print('chain', K, 'kind', blk['why'], 'engine g', blk['g'])
    nstep = [0]
    # ---- chain A
    tpA, pmA, pfA, seqA, DA = build_chain(blk['A'], binary, L, budget, 'A', nstep)
    last = blk['A'][-1]
    stA = blk['state']['A']
    if blk['virt'] is not None:
        v = blk['virt']
        path = frozen_path(binary, last['W'], last['s'], v['via'], L, budget)
        walk_family(tpA, pmA, pfA, DA, last['W'], path, nstep)
        pmA, pfA = pfA, pmA
        seqA = seqA + parse_seq(v['dseq'])
    else:
        path = frozen_path(binary, last['W'], last['s'], stA['raw'], L, budget)
        walk_family(tpA, pmA, pfA, DA, last['W'], path, nstep)
    finA = seqA + parse_seq(stA['sseq'])
    # ---- chain B
    tpB, pmB, pfB, seqB, DB = build_chain(blk['B'], binary, L, budget, 'B', nstep)
    lastB, stB = blk['B'][-1], blk['state']['B']
    path = frozen_path(binary, lastB['W'], lastB['s'], stB['raw'], L, budget)
    walk_family(tpB, pmB, pfB, DB, lastB['W'], path, nstep)
    finB = seqB + parse_seq(stB['sseq'])
    FA, FB = seq_aut(finA), seq_aut(finB)
    # the two end states coincide in the normalised coordinates
    wA = canon(FA(tpA.t[pmA])); wB = canon(FB(tpB.t[pmB]))
    WA = canon(FA(tpA.t[pfA])); WB = canon(FB(tpB.t[pfB]))
    assert wA == wB and WA == WB, 'end states differ'
    phi = seq_aut(seq_inv(finB)).after(FA)        # Delta_B^-1 o Delta_A
    assert canon(phi(tpA.t[pmA])) == canon(tpB.t[pmB]) and canon(phi(tpA.t[pfA])) == canon(tpB.t[pfB])
    root = blk['A'][0]['root']
    assert root == blk['B'][0]['root']
    start = [red(root[0]), red(root[1])]
    # ---- assemble: path B, adjust to phi(end A), phi(reverse path A)
    cert = Tup(start)
    for m in tpB.moves:
        cert.apply(m)
    assert cert.t == tpB.t
    endA_phi = [phi(w) for w in tpA.t]
    if canon(cert.t[0]) != canon(endA_phi[0]):
        do_swap(cert)
    for i in range(2):
        make_equal(cert, i, endA_phi[i])
    for m in phi_moves(inverse_moves(tpA.moves, None), phi):
        cert.apply(m)
    target = [phi(w) for w in start]
    assert cert.t == target, 'final tuple is not phi(start)'
    moves = cert.moves
    M = phi.mat()
    print('frozen steps verified', nstep[0], 'AC moves', len(moves), 'automorphism matrix', M, 'phi(x)', phi.ix, 'phi(y)', phi.iy)
    # ---- optional prefix from an existing certificate whose replay passes through the root state
    if prefix:
        pc = json.load(open(prefix))
        tp0 = Tup(pc['start'])
        want = sorted([canon(start[0]), canon(start[1])])
        hit = -1
        if sorted([canon(w) for w in tp0.t]) == want:
            hit = 0
        for j, m in enumerate(pc['moves']):
            if hit >= 0:
                break
            tp0.apply(m)
            if sorted([canon(w) for w in tp0.t]) == want:
                hit = j + 1
        if hit < 0:
            raise SystemExit('prefix certificate never passes through the root state')
        pre = Tup(pc['start'])
        for m in pc['moves'][:hit]:
            pre.apply(m)
        # glue: exact prefix end -> start (positions by matching classes)
        if canon(pre.t[0]) != canon(start[0]):
            do_swap(pre)
        glue_from = len(pre.moves)
        for i in range(2):
            make_equal(pre, i, start[i])
        glue = pre.moves[glue_from:]
        full = Tup(pc['start'])
        for m in pre.moves:
            full.apply(m)
        for m in moves:
            full.apply(m)
        for m in phi_moves(inverse_moves(pre.moves, None), phi):
            full.apply(m)
        target = [phi(w) for w in pc['start']]
        assert full.t == target, 'prefixed certificate does not end at phi(start)'
        start, moves = [red(w) for w in pc['start']], full.moves
        print('prefix: %d moves of %s up to the root state (+%d glue moves); total %d moves' % (hit, prefix, len(glue), len(moves)))
    has_swap = any(m['op'] == 'swap' for m in moves)
    note = 'round35 closure: coincidence chain %d (%s) of round35_closure_open, engine g %s' % (K, blk['why'], blk['g'])
    aut = {'x': phi.ix, 'y': phi.iy, 'matrix': [[M[0], M[1]], [M[2], M[3]]]}
    json.dump({'start': start, 'generators': 'xy', 'moves': moves, 'target': target, 'stable': False, 'automorphism': aut,
               'peak_total_length': max(1, 1), 'note': note}, open(outp + '.json', 'w'))
    if has_swap:
        print('swap moves present: elementary format not written')
    else:
        el = to_elementary(moves)
        json.dump({'format': 'ordinary-ac-elementary-v1', 'start': start, 'target': target, 'moves': el, 'automorphism': aut, 'note': note},
                  open(outp + '_elem.json', 'w'))
        print('elementary moves', len(el))
    print('written', outp + '.json', outp + '_elem.json')


if __name__ == '__main__':
    main()
