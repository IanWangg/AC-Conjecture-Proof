#!/usr/bin/env python3
"""Round 29 (levels): the F2'' classes of length 24 -- Aut(F2)-orbits and the Round 27 "all m" filters.

For every cyclically reduced word of length L (default 24) in F2'' (up to rotation, inversion and the
8 signed letter permutations; enumeration of experiments/round27_cokernel_f2pp_enum.py), this script
  1. computes the canonical Aut(F2)-orbit representative (experiments/round27_cokernel_whitehead.py:
     Whitehead descent + level-set search); classes whose orbit already contains a shorter F2'' class
     are flagged (their tower status is that of the shorter class, by the Aut-closure of AK(3)'s class);
  2. runs the BG'-ellipticity search of experiments/round27_cokernel_bg.py (automorphic images up to
     the given depth/length; an elliptic image closes the tower <x,y | R^m> for EVERY m, Theorem BG');
  3. for words with no BG-elliptic image, runs the sY2 general test of experiments/round27_cokernel_y2.py
     (Theorem Y2': an sY2-elliptic image closes the tower for every m).
Words passing neither filter are printed as SURVIVORS (input for the m = 2 flip search).
A "none found" is a bounded search, not a proof of hyperbolicity.

Usage: python3 -B experiments/round29_levels_l24.py [L] [DEPTH] [MAXLEN]      (defaults 24 5 56)
"""
import importlib.util
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


sys.path.insert(0, HERE)
E = load('round27_cokernel_f2pp_enum')
WH = load('round27_cokernel_whitehead')
BG = load('round27_cokernel_bg')
Y2 = load('round27_cokernel_y2')


def main():
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    maxlen = int(sys.argv[3]) if len(sys.argv) > 3 else 56
    t0 = time.time()
    BG.selftest()
    Y2.selftest()
    cache = {}
    # orbit representatives of all shorter F2'' classes (to detect classes Aut-equivalent to shorter ones)
    shorter = {}
    for L2 in range(2, L, 2):
        for k in sorted({E.canon(w) for w in E.enum(L2)}):
            if not E.is_power(k):
                shorter.setdefault(WH.orbit_rep(k, cache), []).append(k)
    reps = sorted(k for k in {E.canon(w) for w in E.enum(L)} if not E.is_power(k))
    print('L=%d classes=%d (orbit reps of %d shorter classes known)' % (L, len(reps), sum(len(v) for v in shorter.values())))
    orbits = {}
    survivors = []
    for i, w in enumerate(reps):
        name = 'L%d_%d' % (L, i)
        o = WH.orbit_rep(w, cache)
        orbits.setdefault(o, []).append(name)
        tag = ''
        if o in shorter:
            tag = ' [Aut-orbit contains shorter class %s]' % shorter[o][0]
        hit, n1 = BG.search(w, depth, maxlen)
        if hit:
            u, g, path = hit
            print('%-8s %s orbit %s BG-ELLIPTIC image %s alpha=%s base %s (%d images)%s'
                  % (name, w, o, u, '.'.join(path) or 'id', BG.fmt(g), n1, tag), flush=True)
            continue
        hit2, n2, counts = Y2.search(w, depth, maxlen, Y2.y2_general)
        if hit2:
            u, (t, syl), path = hit2
            print('%-8s %s orbit %s Y2-ELLIPTIC image %s alpha=%s (%d images)%s'
                  % (name, w, o, u, '.'.join(path) or 'id', n2, tag), flush=True)
            continue
        print('%-8s %s orbit %s SURVIVOR (BG: %d images, Y2: %d images, depth %d, maxlen %d)%s'
              % (name, w, o, n1, n2, depth, maxlen, tag), flush=True)
        survivors.append((name, w, o))
    print('classes %d, Aut-orbits %d, survivors %d (in %d Aut-orbits), time %.1f s'
          % (len(reps), len(orbits), len(survivors), len({o for _, _, o in survivors}), time.time() - t0))
    for o, mem in sorted(orbits.items(), key=lambda t: (len(t[0]), t[0])):
        print('orbit %-26s : %s' % (o, ' '.join(mem)))
    print('SURVIVORS:', ' '.join(w for _, w, _ in survivors))


if __name__ == '__main__':
    main()
