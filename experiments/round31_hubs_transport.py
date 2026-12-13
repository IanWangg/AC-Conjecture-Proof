#!/usr/bin/env python3
"""Transport the Theorem-1 certificate of G_k^(j) to an Aut-equivalent class.

Given alpha in Aut F2 (images of x, y and of its inverse) and a source state E whose relators are,
up to order, cyclic rotation and inversion, the reduced words alpha(r_k), alpha(s_j):
  prefix  : AC moves E -> alpha(S0)                     (swap / inv / conj)
  middle  : the Theorem-1 moves mapped by alpha         (alpha(S0) -> alpha(tau S0))
  suffix  : phi'(prefix^-1) with phi' = alpha tau alpha^-1  (alpha(tau S0) -> phi'(E))
The result is a certificate start E, target phi'(E) letter for letter, automorphism phi'.
Usage: --name E438 --k 3 --j 6 --alpha Yx,x --alphainv y,yX --source xyXyXyxYxY,xxxxxxxyyyyyy --out PREFIX
"""
import sys, os, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location('gk', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round31_hubs_gkcert.py'))
gk = importlib.util.module_from_spec(spec); spec.loader.exec_module(gk)
red, inv, sub, apply, map_move = gk.red, gk.inv, gk.sub, gk.apply, gk.map_move

def cyc_with_conj(w):
    """w = v z v^-1 with z cyclically reduced; return (z, v)"""
    w = red(w); v = ''
    while len(w) >= 2 and w[0] == w[-1].swapcase():
        v += w[0]; w = w[1:-1]
    return w, v

def to_target(a, e):
    """moves (on one relator, index placeholder) taking reduced word a to the cyclically reduced word e,
    where e is a rotation of the cyclic reduction of a or a^-1.  Returns (needs_inv, conjugator c):
    e = red(c * a^(+-1) * c^-1)."""
    for flip in (False, True):
        aa = inv(a) if flip else a
        z, v = cyc_with_conj(aa)
        for r in range(len(z)):
            if z[r:] + z[:r] == e:
                c = red(inv(z[:r]) + inv(v))      # e = z1^-1 z z1, z = v^-1 aa v
                assert red(c + aa + inv(c)) == e
                return flip, c
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--name'); ap.add_argument('--k', type=int); ap.add_argument('--j', type=int)
    ap.add_argument('--alpha'); ap.add_argument('--alphainv'); ap.add_argument('--source'); ap.add_argument('--out')
    a = ap.parse_args()
    al = tuple(a.alpha.split(',')); ali = tuple(a.alphainv.split(','))
    assert sub(sub('x', al), ali) == 'x' and sub(sub('y', al), ali) == 'y'
    assert sub(sub('x', ali), al) == 'x' and sub(sub('y', ali), al) == 'y'
    E = a.source.split(',')
    C = gk.build(a.k, a.j)
    S0 = C['start']; tau = (C['automorphism']['x'], C['automorphism']['y'])
    aS0 = [sub(w, al) for w in S0]
    # sigma : alpha(S0) -> E
    sigma = None
    for sw in (False, True):
        src = aS0[::-1] if sw else aS0
        m0, m1 = to_target(src[0], E[0]), to_target(src[1], E[1])
        if m0 and m1:
            sigma = ([gk.mv_swap()] if sw else [])
            for i, (fl, c) in enumerate((m0, m1)):
                if fl: sigma.append(gk.mv_inv(i))
                sigma.append(gk.mv_conj(i, c))
            break
    assert sigma is not None, 'source is not alpha(S0) up to rotation/inversion/order'
    def inverse_moves(ms):
        out = []
        for m in reversed(ms):
            if m['op'] == 'conj': out.append(gk.mv_conj(m['i'], inv(m['w'])))
            else: out.append(dict(m))
        return out
    prefix = inverse_moves(sigma)
    middle = [map_move(m, al) for m in C['moves']]
    phi = {g: red(sub(sub(sub(g, ali), tau), al)) for g in 'xy'}
    suffix = [map_move(m, (phi['x'], phi['y'])) for m in sigma]
    moves = prefix + middle + suffix
    t = list(E); peak = len(E[0]) + len(E[1])
    for m in moves:
        t = apply(t, m); peak = max(peak, len(t[0]) + len(t[1]))
    target = [sub(w, (phi['x'], phi['y'])) for w in E]
    assert t == target, 'transport failed'
    ex = lambda w: (sum(1 if ch == 'x' else -1 for ch in w if ch in 'xX'), sum(1 if ch == 'y' else -1 for ch in w if ch in 'yY'))
    M = [[ex(phi['x'])[0], ex(phi['y'])[0]], [ex(phi['x'])[1], ex(phi['y'])[1]]]
    cert = {'start': E, 'generators': 'xy', 'moves': moves, 'target': target, 'stable': False,
            'automorphism': {'x': phi['x'], 'y': phi['y'], 'matrix': M}, 'peak_total_length': peak,
            'note': 'round31 hubs: %s = alpha(G_%d^(%d)), alpha: x->%s, y->%s; Theorem-1 bridge transported (research/round-31-hubs.md)' % (a.name, a.k, a.j, al[0], al[1])}
    e = gk.elementary_cert(cert)
    json.dump(cert, open(a.out + '.json', 'w'), separators=(',', ':'))
    json.dump(e, open(a.out + '_elem.json', 'w'), separators=(',', ':'))
    print('%s: start %s target %s automorphism %s matrix %s moves %d elementary %d peak %d' % (
        a.name, E, target, (phi['x'], phi['y']), M, len(moves), len(e['moves']), peak))

if __name__ == '__main__':
    main()
