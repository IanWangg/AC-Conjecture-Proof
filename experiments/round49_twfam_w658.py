#!/usr/bin/env python3
"""Round 49 twfam: the coset pipeline on Round 40's 658-letter witness (research/round-49-twfam.md, section 4).

The word w658 is read from results/round40_twcase_witness.txt ('w = ...').  The Round 45-48 pipeline (P = 5) and the
Round 49 pipeline (P = 7) are run with the existing code; nothing here is new mathematics:
  info WD     |w|, ab w, s(eps w) for the 8 orderings, s*, the box parameters K_5 = 18 + 3 s*, K_7 = 12 + 3 s* and the
              slice-0 heights 3 (K + 20); writes WD/w658.txt (the word, for the C certifiers)
  stretch     Proposition 3 input: pure runs and longest x/Y-stretches of eps w, (eps w)^-1 (round47_twfam_triple.py)
  fsm         Proposition A: exhaustive search of all stretch states (round47_twfam_triple.py fsm)
  p5          P = 5: the 28 core cosets and the 8 spines (round47_twfam_members_eff.py, no box files)
  p7 WD       P = 7: the 6 x 8 core pairs, funnel tops and the 8 spines (round49_twfam_p7theory.py core, spine)
  classify P FILE...  the 'H' lines (hits) of certifier outputs, classified modulo Gamma_P against the four core classes
              Gamma I, Gamma diag(-1,1), Gamma (2,1;1,0), Gamma (-2,-1;-1,0) (exact membership, round45 in_gamma)
  quot        for the separating actions of R43 (m344: degree 14, m504: degree 7) and R40 (w658: degree 10): which of
              the three relators m344, m504, w658 act trivially (i.e. which G_w the action is an action of), and the
              cycle types of T, t, t^-1
  certw       the relator of R40's separation certificate (certificates/round40_twcase_witness_famsep.txt) is w658 up
              to rotation (the certificate itself is checked with round36_coord_sepcheck.py / round39_kadj_permcheck.py)
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import cred, ab


def w658():
    fn = os.path.join(HERE, '..', 'results', 'round40_twcase_witness.txt')
    for ln in open(fn):
        if ln.startswith('w = '):
            return cred(ln.split()[2])
    raise RuntimeError('witness not found')


def cmd_info(WD):
    from round46_twfam_near52 import EPS, eps_word, sign_changes
    w = w658()
    s = {e: sign_changes(eps_word(w, e)) for e in EPS}
    ss = max(s.values())
    print(f'# w658: |w| = {len(w)} (cyclically reduced), ab w = {ab(w)}; s(eps w) over the 8 orderings: {s}; s* = {ss}')
    for P, base in ((5, 18), (7, 12)):
        K = base + 3 * ss
        print(f'# w658 P = {P}: K = {base} + 3 s* = {K}; slice-0 box |2m - {P}n| <= {K}, 0 <= n <= 3 (K + 20) = {3 * (K + 20)}')
    if WD:
        os.makedirs(WD, exist_ok=True)
        open(os.path.join(WD, 'w658.txt'), 'w').write(w + '\n')


def cmd_triple(mode):
    import round47_twfam_triple as T
    orig = T.word
    T.word = lambda tag: w658() if tag == 'w658' else orig(tag)
    if mode == 'stretch':
        T.cmd_stretch('w658')
    else:
        T.cmd_fsm('w658')


def cmd_p5():
    import round47_twfam_members_eff as M
    M.word = lambda tag: w658()
    sys.argv = [sys.argv[0], 'w658']
    M.main()


def cmd_p7(WD):
    import round49_twfam_p7theory as T7
    T7.members = lambda WD_: {'w658': w658()}
    T7.cmd_core(WD)
    T7.cmd_spine(WD)


def cmd_certw():
    from round36_peak_wh import inv
    fn = os.path.join(HERE, '..', 'certificates', 'round40_twcase_witness_famsep.txt')
    W = [tok for ln in open(fn) if ln.startswith('PERM') for tok in ln.split() if len(tok) > 100 and set(tok) <= set('xyXY')]
    w = w658()
    rots = {w[i:] + w[:i] for i in range(len(w))}
    print(f'# certw: {len(W)} relator(s) in the certificate; equal to w658 up to rotation: {[cred(u) in rots for u in W]}, '
          f'up to rotation and inversion: {[cred(u) in rots or cred(inv(u)) in rots for u in W]}')


def cmd_classify(P, files):
    from round45_twfam_funnel import in_gamma, mmul, minv
    core = [(1, 0, 0, 1), (-1, 0, 0, 1), (2, 1, 1, 0), (-2, -1, -1, 0)]
    cnt, other, n = [0, 0, 0, 0], [], 0
    for fn in files:
        for ln in open(fn):
            if ln.startswith('H '):
                n += 1
                M = tuple(int(v) for v in ln.split('M=')[1].split(','))
                for i, R in enumerate(core):
                    if in_gamma(mmul(M, minv(R)), P):
                        cnt[i] += 1
                        break
                else:
                    other.append(ln.strip())
    print(f'# classify P = {P}: {n} hits in {len(files)} file(s); in the four core classes {cnt}; outside: {len(other)}')
    for ln in other[:20]:
        print('#   OUTSIDE', ln)


def cmd_quot():
    from round36_peak_wh import red
    w = w658()

    def act(px, py, word, n):
        X, Y = [0] * n, [0] * n
        for i, v in enumerate(px):
            X[v] = i
        for i, v in enumerate(py):
            Y[v] = i
        P = {'x': px, 'y': py, 'X': X, 'Y': Y}
        res = list(range(n))
        for c in word:
            res = [P[c][r] for r in res]
        return res

    def ct(p):
        seen, out = [0] * len(p), []
        for i in range(len(p)):
            if not seen[i]:
                l, j = 0, i
                while not seen[j]:
                    seen[j], j, l = 1, p[j], l + 1
                out.append(l)
        return '.'.join(str(z) for z in sorted(out))
    mem = [cred(l.split()[0]) for l in open(os.path.join(HERE, '..', 'results', 'round41_twfam_short.txt'))
           if l.strip() and not l.startswith('#')][:2]
    words = (('m344', mem[0]), ('m504', mem[1]), ('w658', w))
    assert len(mem[0]) == 344 and len(mem[1]) == 504
    for fn in ('round43_twfam_members_sep.txt', 'round40_twcase_witness_famsep.txt'):
        for ln in open(os.path.join(HERE, '..', 'certificates', fn)):
            if ln.startswith('PERM'):
                t = ln.split()
                rel, T, tt, n = t[2], t[3], t[4], int(t[5])
                px, py = [int(z) for z in t[6].split(',')], [int(z) for z in t[7].split(',')]
                ti = red(''.join({'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c] for c in reversed(tt)))
                idn = list(range(n))
                triv = ', '.join(f'{nm} {act(px, py, ww, n) == idn}' for nm, ww in words)
                print(f'# quot {fn} degree {n} (|own relator| = {len(rel)}, trivial {act(px, py, rel, n) == idn}): '
                      f'acts trivially: {triv}; cycle types T {ct(act(px, py, T, n))}, '
                      f't {ct(act(px, py, tt, n))}, t^-1 {ct(act(px, py, ti, n))}')

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'info':
        cmd_info(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd in ('stretch', 'fsm'):
        cmd_triple(cmd)
    elif cmd == 'p5':
        cmd_p5()
    elif cmd == 'p7':
        cmd_p7(sys.argv[2] if len(sys.argv) > 2 else '.')
    elif cmd == 'certw':
        cmd_certw()
    elif cmd == 'quot':
        cmd_quot()
    elif cmd == 'classify':
        cmd_classify(int(sys.argv[2]), sys.argv[3:])
    else:
        raise SystemExit(__doc__)
