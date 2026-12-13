"""Round 27 / cokernel: enumerate cyclically reduced words in the second derived
subgroup F2'' of F(x,y), up to cyclic rotation, inversion and the 8 signed
permutations of {x,y} (length-preserving automorphisms).

Criterion (proved, standard): for w in F2', w lies in F2'' iff the closed path
traced by w in the Cayley graph Z^2 of F2^ab crosses every edge with net signed
count zero.  (The abelianized Fox derivatives of w are the generating functions
of these net counts; F/F'' embeds via the Magnus embedding.)

Usage:  python3 -B experiments/round27_cokernel_f2pp_enum.py L [L ...]
        python3 -B experiments/round27_cokernel_f2pp_enum.py --check WORD ...
Words use x, y, X = x^-1, Y = y^-1.
"""
import sys

STEP = {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def edge(pos, c):
    """Return (edge key, sign) for the step c from pos."""
    dx, dy = STEP[c]
    if c in 'xy':
        return (pos, c), 1
    q = (pos[0] + dx, pos[1] + dy)
    return (q, INV[c]), -1


def in_f2pp(w):
    pos = (0, 0)
    cnt = {}
    for c in w:
        k, s = edge(pos, c)
        cnt[k] = cnt.get(k, 0) + s
        pos = (pos[0] + STEP[c][0], pos[1] + STEP[c][1])
    return pos == (0, 0) and all(v == 0 for v in cnt.values())


def cyc_reduced(w):
    if any(INV[w[i]] == w[i + 1] for i in range(len(w) - 1)):
        return False
    return len(w) == 0 or INV[w[-1]] != w[0]


SYMS = []
for swap in (False, True):
    for sx in (False, True):
        for sy in (False, True):
            m = {}
            for c in 'xXyY':
                d = c
                if swap:
                    d = {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}[d]
                if (d in 'xX' and sx) or (d in 'yY' and sy):
                    d = INV[d]
                m[c] = d
            SYMS.append(m)


def canon(w):
    best = None
    inv = ''.join(INV[c] for c in reversed(w))
    for u in (w, inv):
        for m in SYMS:
            v = ''.join(m[c] for c in u)
            for i in range(len(v)):
                r = v[i:] + v[:i]
                if best is None or r < best:
                    best = r
    return best


def is_power(w):
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w[:d] * (n // d) == w:
            return True
    return False


def enum(L):
    """All cyclically reduced words of length L in F2'' (DFS with pruning)."""
    out = []
    cnt = {}
    word = []

    def nz():
        return sum(abs(v) for v in cnt.values())

    def rec(pos, k):
        r = L - k
        if abs(pos[0]) + abs(pos[1]) > r or nz() > r:
            return
        if k == L:
            w = ''.join(word)
            if INV[w[-1]] != w[0]:
                out.append(w)
            return
        for c in 'xXyY':
            if word and INV[word[-1]] == c:
                continue
            if k == 0 and c != 'x':
                continue  # by symmetry and rotation we may start with x
            key, s = edge(pos, c)
            cnt[key] = cnt.get(key, 0) + s
            if cnt[key] == 0:
                del cnt[key]
            word.append(c)
            rec((pos[0] + STEP[c][0], pos[1] + STEP[c][1]), k + 1)
            word.pop()
            cnt[key] = cnt.get(key, 0) - s
            if cnt[key] == 0:
                del cnt[key]

    rec((0, 0), 0)
    return out


def main():
    args = sys.argv[1:]
    if args and args[0] == '--check':
        for w in args[1:]:
            print(w, 'cyc_reduced=%s' % cyc_reduced(w), 'in_F2pp=%s' % in_f2pp(w))
        return
    # self-test
    assert in_f2pp('') and not in_f2pp('XYxy')
    c1, c2 = 'XYxy', 'yxYX'
    comm = lambda a, b: ''.join(INV[ch] for ch in reversed(a)) + ''.join(INV[ch] for ch in reversed(b)) + a + b
    assert in_f2pp(comm(c1, 'X' + c1 + 'x'))
    for L in map(int, args):
        words = enum(L)
        classes = {}
        for w in words:
            assert in_f2pp(w) and cyc_reduced(w)
            k = canon(w)
            classes.setdefault(k, 0)
            classes[k] += 1
        reps = sorted(k for k in classes if not is_power(k))
        print('L=%d words_starting_with_x=%d classes=%d nonpower_classes=%d' % (L, len(words), len(classes), len(reps)))
        for k in reps:
            print('  ', k)


if __name__ == '__main__':
    main()
