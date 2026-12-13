#!/usr/bin/env python3
"""Coordinator's independent replay of Round 24 chirality certificates (ordinary-ac-elementary-v1).

Translates invert / multiply (r_i <- r_i r_j) / conjugate (r_i <- g r_i g^-1, g a signed generator)
into the coordinator verifier's moves, requires the exact target, and checks that the target is
phi(start) letter for letter for the stated automorphism phi (an endomorphism given by images of x, y;
it is an automorphism because its abelianization has determinant +-1 and, for F2, because the stated
images form a basis, which is checked by Nielsen reduction). Reports the matrix of phi.
"""
import json, glob, sys
sys.path.insert(0, 'experiments')
from round24_coordinator_acverify import verify, reduce_word, is_basis

def phi_word(w, imgx, imgy):
    out = ''
    for c in w:
        out += {'x': imgx, 'X': reduce_word(''.join({'x':'X','X':'x','y':'Y','Y':'y'}[a] for a in reversed(imgx))),
                'y': imgy, 'Y': reduce_word(''.join({'x':'X','X':'x','y':'Y','Y':'y'}[a] for a in reversed(imgy)))}[c]
    return reduce_word(out)

def expvec(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

bad = 0
files = sys.argv[1:] or sorted(glob.glob('certificates/round24_chirality_*.json'))
for f in files:
    d = json.load(open(f))
    moves = []
    for m in d['moves']:
        if m['op'] == 'invert':
            moves.append({'op': 'inv', 'i': m['i']})
        elif m['op'] == 'multiply':
            moves.append({'op': 'mul', 'i': m['i'], 'j': m['j'], 'side': 'R', 'sign': 1})
        elif m['op'] == 'conjugate':
            assert len(m['g']) == 1
            moves.append({'op': 'conj', 'i': m['i'], 'w': m['g']})
        else:
            raise SystemExit('unknown op')
    r = verify({'start': d['start'], 'generators': 'xy', 'moves': moves, 'target': d['target']})
    a = d['automorphism']
    img_ok = [phi_word(w, a['x'], a['y']) for w in d['start']] == [reduce_word(t) for t in d['target']]
    basis_ok = is_basis([a['x'], a['y']], {'x', 'y'})
    vx, vy = expvec(a['x']), expvec(a['y'])
    mat = [[vx[0], vy[0]], [vx[1], vy[1]]]
    mat_ok = mat == a['matrix']
    ok = r['ok'] and img_ok and basis_ok and mat_ok
    bad += not ok
    print('OK ' if ok else 'FAIL', f.split('/')[-1], 'moves', r['moves'], 'matrix', mat, '' if mat_ok else f"(stated {a['matrix']})")
print('failures:', bad, 'of', len(files))
