#!/usr/bin/env python3
"""Round 45, track en: Round 44's symbolic closure checks at RAISED caps (research/round-45-en.md, section 1.6).

round44_en_spawnsym.main hard-codes the Round 37 caps L = 2n + 22 (component cap) and bwl = 2n + 20 (spawn bound), and
round44_en_torussym.main (the T(2, 2n-1) torus layer) the cap L = 2n + 22 (component balls and the Lemma E comparison).  This
driver takes the source of those functions unchanged and substitutes only these constants:
    spawn mode:  C = (2, 0, 22) -> C = (2, 0, OFF),  BWL = (2, 0, 20) -> BWL = (2, 0, BOFF)
    torus mode:  both occurrences of (2, 0, 22) -> (2, 0, OFF)
so that the cap-raised closures Cl(n, c) (wl = bwl = 2n + 20 + c, L = 2n + 22 + c; experiments/round40_en_run.sh with WLX, LX)
can be checked symbolically: every class word and component symbolic on n >= N0, every spawn edge landing in a symbolic
component, the seed nodes, the frame cosets constant at n0 - 2, n0 - 1, n0 (spawn mode); the T(2, 2n-1) end states'
reflections, symbolic keys, Lemma E bound > L and key-coincidence elements (torus mode).
SIGDIR must contain sig_en{n}_und.txt for n = n0 - 2, n0 - 1, n0 (symlinks to the cap-raised signatures) and en{n0}_s12.seeds.
usage: python3 -B experiments/round45_en_capsym.py SIGDIR n0 N0 OFF BOFF          (spawn mode)
       python3 -B experiments/round45_en_capsym.py torus SIGDIR n0 N0 OFF         (torus mode)
"""
import inspect
import sys

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')


def run_spawn(sigdir, n0, N0, OFF, BOFF):
    import round44_en_spawnsym as S
    src = inspect.getsource(S.main)
    assert src.count('C = (2, 0, 22)') == 1 and src.count('BWL = (2, 0, 20)') == 1
    src = src.replace('C = (2, 0, 22)', 'C = (2, 0, %d)' % OFF).replace('BWL = (2, 0, 20)', 'BWL = (2, 0, %d)' % BOFF)
    src = src.replace('def main():', 'def main_caps():')
    ns = S.__dict__
    exec(compile(src, 'round44_en_spawnsym.main[caps %d/%d]' % (OFF, BOFF), 'exec'), ns)
    sys.argv = [sys.argv[0], sigdir, n0, N0]
    print('# round45_en_capsym: round44_en_spawnsym.main with C = (2, 0, %d), BWL = (2, 0, %d)' % (OFF, BOFF), flush=True)
    ns['main_caps']()


def run_torus(sigdir, n0, N0, OFF):
    import round44_en_torussym as T
    src = inspect.getsource(T.main)
    assert src.count('(2, 0, 22)') == 2
    src = src.replace('(2, 0, 22)', '(2, 0, %d)' % OFF).replace('def main():', 'def main_caps():')
    ns = T.__dict__
    exec(compile(src, 'round44_en_torussym.main[cap %d]' % OFF, 'exec'), ns)
    sys.argv = [sys.argv[0], sigdir, n0, N0]
    print('# round45_en_capsym: round44_en_torussym.main with L = (2, 0, %d)' % OFF, flush=True)
    ns['main_caps']()


if __name__ == '__main__':
    if sys.argv[1] == 'torus':
        run_torus(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]))
    else:
        run_spawn(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
