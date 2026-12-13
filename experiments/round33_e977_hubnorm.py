#!/usr/bin/env python3
"""Round 33, track e977: normalise the frozen relator of selected certificate runs to a fixed hub word and
list the transformed partners (exact), plus Sym(hub) (matrix group of automorphisms fixing hub^{+-1}).
Usage: python3 round33_e977_hubnorm.py CERT HUB lo hi
"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round33_e977_lib import *
import round32_mech2_reflverify as RV

def normaliser(w, hub):
    """automorphism a with a(w) ~ hub^{+-1} (cyclic), or None"""
    m, a, ai = minimise_with_inverse(w)
    if len(m) != len(cycred(hub)):
        return None
    r = RV.level_find(m, canon(cycred(hub)))
    if r is None:
        return None
    lam, lami = r            # lam(m) ~ hub
    return compose(a, lam)

def main():
    cert, hub, lo, hi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    reps, seen, ov = sym_group(hub)
    print('hub', hub, '|level| =', len(seen), 'Sym matrices:', sorted(reps.keys()), 'overflow' if ov else '')
    c, st = load_states(cert)
    for (j, a, b) in runs_of(st):
        if b < lo or a > hi:
            continue
        w = cycred(st[a][j])
        nm = normaliser(w, hub)
        if nm is None:
            continue
        print('run %d-%d frozen[%d] |w|=%d normaliser matrix %s' % (a, b, j, len(w), mat(nm)))
        for k in range(a, b + 1):
            p = cycred(subst(st[k][1 - j], nm))
            ww = cycred(subst(st[k][j], nm))
            assert canon(ww) == canon(cycred(hub))
            print('   state %3d partner |%2d| %s  [%s]' % (k, len(p), canon(p), classify(p)))

if __name__ == '__main__':
    main()
