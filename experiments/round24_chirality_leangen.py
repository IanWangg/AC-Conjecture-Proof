#!/usr/bin/env python3
"""Round 24, chirality track: data for Part D of lean/ACResearch/Round24/Chirality.lean.

For each T(2,n)-type relator r of a double-torus class U = (r, s) (research-th02 Thm. 1;
report Prop. 5.3) this computes
  * a frame theta in Aut(F2) and its inverse (Nielsen reduction of the frame that
    `round24_chirality_tools.torus_type` returns), with theta(x^n y^2) = k r^e k^-1;
  * the hidden reflection h = theta beta_n theta^-1 (beta_n : x -> x, y -> y^-1 x^-n) and
    g, e2 with h(r) = g r^e2 g^-1;
  * its matrix mu(h);
and, for R48, conjugators g1, g2 with iota(r_i) = g_i r_i^-1 g_i^-1 (iota: x -> x^-1,
y -> y^-1).  Everything is re-checked here by free reduction; Lean re-checks it by `decide`.

    python3 experiments/round24_chirality_leangen.py          # table of the data
    python3 experiments/round24_chirality_leangen.py --lean   # the Lean declarations of Part D
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round24_chirality_tools import torus_type, red, inv, apply, compose, matrix  # noqa: E402

CLASSES = {'R48': ('xxxyXXy', 'xyXYYYXy'), 'R107': ('xxxxyXy', 'xyyyyxYYY'),
           'R137': ('xxxyXXy', 'xyyyyyxYY')}

NIELSEN = {
    'u*v': lambda u, v: (red(u + v), v), 'u*V': lambda u, v: (red(u + inv(v)), v),
    'v*u': lambda u, v: (red(v + u), v), 'V*u': lambda u, v: (red(inv(v) + u), v),
    'v*u2': lambda u, v: (u, red(v + u)), 'v*U': lambda u, v: (u, red(v + inv(u))),
    'u*v2': lambda u, v: (u, red(u + v)), 'U*v': lambda u, v: (u, red(inv(u) + v)),
}


def nielsen_inverse(phi):
    """inverse of the automorphism x -> a, y -> b, by greedy length-reducing Nielsen moves"""
    cur = (red(phi[0]), red(phi[1]))
    moves = []
    while len(cur[0]) + len(cur[1]) > 2:
        cands = sorted((len(p[0]) + len(p[1]), nm, p)
                       for nm, p in ((nm, f(*cur)) for nm, f in NIELSEN.items()))
        if cands[0][0] >= len(cur[0]) + len(cur[1]):
            raise ValueError('Nielsen reduction stuck at %s' % (cur,))
        moves.append(cands[0][1])
        cur = cands[0][2]
    p = ('x', 'y')                      # the same moves applied to (x, y): phi o N = pi
    for m in moves:
        p = NIELSEN[m](*p)
    pinv = {}
    for gen, img in (('x', cur[0]), ('y', cur[1])):
        pinv[img.lower()] = gen.upper() if img.isupper() else gen
    res = compose(p, (pinv['x'], pinv['y']))   # phi^-1 = N o pi^-1
    return (red(res[0]), red(res[1]))


def is_inverse(phi, psi):
    return all(red(apply(a, apply(b, t))) == t for a, b in ((phi, psi), (psi, phi)) for t in 'xy')


def find_conj(target, r):
    """(e, g) with target = g r^e g^-1 after free reduction, or None"""
    for e, rr in ((1, r), (-1, inv(r))):
        t, c = red(target), ''
        while len(t) > 1 and t[0] == inv(t[-1]):
            c += t[0]
            t = t[1:-1]
        for k in range(len(rr)):
            if t == rr[k:] + rr[:k]:
                g = red(c + inv(rr[:k]))
                assert red(g + rr + inv(g)) == red(target)
                return e, g
    return None


def data():
    rows = []
    for nm, (a, b) in CLASSES.items():
        for idx, (r, s) in enumerate(((a, b), (b, a)), 1):
            P, Q, thinv = torus_type(r)
            assert Q == 2
            thinv = (red(thinv[0]), red(thinv[1]))
            th = nielsen_inverse(thinv)
            assert is_inverse(th, thinv)
            e, k = find_conj(red(apply(th, 'x' * P + 'yy')), r)
            h = compose(th, compose(('x', 'Y' + 'X' * P), thinv))
            h = (red(h[0]), red(h[1]))
            e2, g = find_conj(red(apply(h, r)), r)
            rows.append(dict(name=nm, idx=idx, r=r, P=P, theta=th, theta_inv=thinv, k=k, e=e,
                             h=h, g=g, e2=e2, matrix=matrix(h)))
    a, b = CLASSES['R48']
    e1, g1 = find_conj(red(apply(('X', 'Y'), a)), a)
    e2, g2 = find_conj(red(apply(('X', 'Y'), b)), b)
    assert e1 == -1 and e2 == -1
    return rows, (g1, g2)


def L(w):
    if w == '':
        return '1'
    m = {'x': 'gx', 'X': 'gx⁻¹', 'y': 'gy', 'Y': 'gy⁻¹'}
    return '(' + ' * '.join(m[c] for c in w) + ')'


def lean(rows, iota):
    out = []
    for nm, (a, b) in CLASSES.items():
        out += ['/-- `%s = (%s, %s)` -/' % (nm, a, b), 'def rel%s₁ : F2 := %s' % (nm, L(a)),
                'def rel%s₂ : F2 := %s' % (nm, L(b)), '']
        for d in (d for d in rows if d['name'] == nm):
            tn = 'theta%s_%d' % (nm, d['idx'])
            rel = 'rel%s%s' % (nm, '₁' if d['idx'] == 1 else '₂')
            th, ti = d['theta'], d['theta_inv']
            out += ['/-- frame of the T(2,%d)-relator `%s` of %s -/' % (d['P'], d['r'], nm),
                    'def %s : MulAut F2 :=' % tn,
                    '  autOf %s %s %s %s' % (L(th[0]), L(th[1]), L(ti[0]), L(ti[1])),
                    '    (by decide) (by decide) (by decide) (by decide)', '',
                    '/-- the hidden reflection of `%s` (matrix `%s`) lies in `S(%s)` -/'
                    % (d['r'], [list(m) for m in d['matrix']], nm),
                    'theorem hidden%s_%d_mem_stab : %s * betaN %d * %s⁻¹ ∈ stab (rel%s₁, rel%s₂) := by'
                    % (nm, d['idx'], tn, d['P'], tn, nm, nm),
                    '  apply %s %s %d _ %s %s' % ('hidden_mem_stab' if d['idx'] == 1 else 'hidden_mem_stab₂',
                                                 tn, d['P'], L(d['k']), L(d['g'])),
                    '  · exact %s (by decide)' % ('Or.inl' if d['e'] == 1 else 'Or.inr'),
                    '  · exact %s (by decide)' % ('Or.inl' if d['e2'] == 1 else 'Or.inr'), '']
        if nm == 'R48':
            out += ['/-- `ι : x ↦ x⁻¹, y ↦ y⁻¹` (matrix `-I`) lies in `S(R48)` -/',
                    'theorem iota_mem_stab_R48 : iotaAut ∈ stab (relR48₁, relR48₂) := by',
                    '  apply mem_stab_of_inv_both iotaAut %s %s' % (L(iota[0]), L(iota[1])),
                    '  · decide', '  · decide', '']
    return '\n'.join(out)


def main(argv):
    rows, iota = data()
    if '--lean' in argv:
        print(lean(rows, iota))
        return
    for d in rows:
        print('%-5s %-10s T(2,%d)  theta=%s  theta^-1=%s  theta(x^%dy^2) = k r^%+d k^-1, k=%s  '
              'h=%s  h(r) = g r^%+d g^-1, g=%s  mu(h)=%s'
              % (d['name'], d['r'], d['P'], d['theta'], d['theta_inv'], d['P'], d['e'], d['k'] or '1',
                 d['h'], d['e2'], d['g'] or '1', [list(m) for m in d['matrix']]))
    print('R48: iota(r_i) = g_i r_i^-1 g_i^-1 with g_1 = %s, g_2 = %s' % iota)


if __name__ == '__main__':
    main(sys.argv[1:])
