"""Round 27 / cokernel: Aut(F2)-orbits of the 30 classes of cyclic words in F2'' of length <= 22.

Classes (up to rotation, inversion, signed letter permutations) come from
round27_cokernel_f2pp_enum.py; orbit representatives (Whitehead minimisation plus level-set
search over type-2 Whitehead moves) from round27_cokernel_whitehead.py.  Words are named
F2pp_L<len>_<i> as in results/round27_cokernel_bg_elliptic.txt.

Usage: python3 -B experiments/round27_cokernel_f2pp_orbits.py [maxlen]   (default 22)
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E = load('round27_cokernel_f2pp_enum')
W = load('round27_cokernel_whitehead')


def main():
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    cache = {}
    orbits = {}
    for L in range(2, maxlen + 1, 2):
        words = E.enum(L)
        reps = sorted({E.canon(w) for w in words})
        reps = [k for k in reps if not E.is_power(k)]
        for i, k in enumerate(reps):
            name = 'F2pp_L%d_%d' % (L, i)
            o = W.orbit_rep(k, cache)
            orbits.setdefault(o, []).append((name, k))
            print('%-12s %-24s Aut-orbit rep %s (length %d)' % (name, k, o, len(o)))
    print('classes %d, Aut-orbits %d' % (sum(len(v) for v in orbits.values()), len(orbits)))
    for o, mem in sorted(orbits.items(), key=lambda t: (len(t[0]), t[0])):
        print('orbit %-24s : %s' % (o, ' '.join(n for n, _ in mem)))


if __name__ == '__main__':
    main()
