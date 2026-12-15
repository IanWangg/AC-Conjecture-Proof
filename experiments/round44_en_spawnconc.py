#!/usr/bin/env python3
"""Round 44, track en: concrete (non-symbolic) second check of the spawn structure of the E(n) closure at one n beyond the C++
closure program's range (research/round-44-en.md, section 1.3).

Independent of the run calculus of round43_en_bnsym2.py / round44_en_famsym.py / round44_en_spawnsym.py: the only inputs taken
from the symbolic side are the 1,919 class words and component start words, specialised at n (runs of length >= n0/2 of the
n0 = 17 closure signature become a*n + b; experiments/round44_en_famsym.parse_any and bnsym2.spec).  Then, at the given n:
  * every component = the undirected frozen ball of the start word at cap 2n + 22, by the brute-force program
    experiments/round44_en_bball.cpp (all rotation pairs, no run structure);
  * every word w of every component: greedy Whitehead reduction (x -> xy, xY, y -> yx, yX, applied to the pair (w, W)), the
    minimal level by BFS (length-preserving elementary maps and the signed letter permutations, applied to the pair), torus test
    (a level word with <= 2 syllables, or x^a y^e x^b y^e with |e| = 1, which y -> x^-b y takes to x^(a-b) y^2);
  * non-torus w with WL(w) <= 2n + 20: the class canonical form K(w) = least rotation of w'^{+-1} over the level (letter order
    x < X < y < Y, as the closure program's wcanon) must be one of the specialised class words, and every partner image W'
    attained with it must lie in the component of K(w).
Counts are compared with the symbolic run (results/round44_en_spawn_L.txt): 2,120 torus words, 5,536 spawn edges, 6,059
non-torus words with WL > 2n + 20.
usage: python3 -B experiments/round44_en_spawnconc.py SIGDIR n0 n BBALL
"""
import subprocess
import sys
import time
from collections import Counter

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_famsym as F

B = F.B
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
CODE = str.maketrans('xXyY', '0123')


def cred(s):
    st = []
    for c in s:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    i, j = 0, len(st) - 1
    while i < j and st[i] == INV[st[j]]:
        i += 1
        j -= 1
    return ''.join(st[i:j + 1])


def inv(s):
    return ''.join(INV[c] for c in reversed(s))


def mk(img_x, img_y):
    return {'x': img_x, 'X': inv(img_x), 'y': img_y, 'Y': inv(img_y)}


WH = [mk('xy', 'y'), mk('xY', 'y'), mk('x', 'yx'), mk('x', 'yX')]
PERMS = [mk('y', 'x'), mk('X', 'y'), mk('x', 'Y')]


def app(m, s):
    return cred(''.join(m[c] for c in s))


def canon(s):
    """least rotation of s and s^-1 in the order x < X < y < Y"""
    best = None
    for t in (s, inv(s)):
        u = t.translate(CODE)
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best:
                best = r
    return best.translate(str.maketrans('0123', 'xXyY'))


def syllables(s):
    if not s:
        return []
    out = []
    for c in s:
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    if len(out) > 1 and out[0][0] == out[-1][0]:
        out[0][1] += out[-1][1]
        out.pop()
    return out


def torus_shape(s):
    sy = syllables(s)
    if len(sy) <= 2:
        return True
    if len(sy) == 4:
        for k in (0, 1):
            a, b = sy[k], sy[k + 2]
            if a[1] == 1 and b[1] == 1 and a[0] == b[0]:
                return True
    return False


def reduce_pair(w, W):
    while True:
        for m in WH:
            w2 = app(m, w)
            if len(w2) < len(w):
                w, W = w2, app(m, W)
                break
        else:
            return w, W


def level(w, W, cap=20000):
    """BFS over the minimal level of w, carrying the partner; returns (states, torus?)"""
    start = (w, W)
    seen = {(canon(w), canon(W)): start}
    todo = [start]
    torus = torus_shape(w)
    while todo:
        u, U = todo.pop()
        for m in WH + PERMS:
            u2 = app(m, u)
            if len(u2) != len(u):
                continue
            if torus_shape(u2):
                torus = True
            key = (canon(u2), canon(app(m, U)))
            if key not in seen:
                seen[key] = (u2, app(m, U))
                todo.append((u2, seen[key][1]))
                if len(seen) > cap:
                    raise RuntimeError('level too large')
    return list(seen.keys()), torus


def main():
    sigdir, n0, n, bball = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    F.setup(12, 0)
    t0 = time.time()
    comps = []
    for ln in open('%s/sig_en%d_und.txt' % (sigdir, n0)):
        if ln.startswith('C '):
            f = ln.split()
            Wr = F.parse_any(f[2], n0)
            if len(Wr) <= 2:
                continue
            comps.append((int(f[1]), B.spec(Wr, n), B.spec(F.parse_any(f[3], n0), n)))
    C, BWL = 2 * n + 22, 2 * n + 20
    inp = ''.join('%s %s %d\n' % (W, s, C) for _, W, s in comps)
    out = subprocess.run([bball, '--words'], input=inp, capture_output=True, text=True).stdout.split('\n')
    balls, classof = {}, {}
    for (idx, W, s), ln in zip(comps, out):
        f = ln.split()
        balls[idx] = set(canon(w) for w in f[4:])
        classof[canon(W)] = idx
        if canon(W) != W:
            print('# note: class word not in canonical form', idx, W)
    print('# n = %d: %d components, %d words, balls in %.1fs' % (n, len(balls), sum(len(b) for b in balls.values()), time.time() - t0), flush=True)
    st = Counter()
    for idx, W, s in comps:
        for w in balls[idx]:
            # the component's partner of w is W itself (frozen W, moving word w)
            wr, Wr = reduce_pair(w, W)
            states, tor = level(wr, Wr)
            if tor:
                st['torus words'] += 1
                continue
            if len(wr) > BWL:
                st['non-torus, WL > bwl (no spawn)'] += 1
                continue
            if len(wr) < len(w):
                st['spawning words that are not Whitehead-minimal'] += 1
            K = min((k for k, _ in states), key=lambda k: k.translate(CODE))      # order x < X < y < Y, not ASCII
            att = set(P for k, P in states if k == K)
            st['level states %d, attaining %d' % (len(set(k for k, _ in states)), len(att))] += 1
            tgt = classof.get(K)
            if tgt is None:
                st['SPAWNED CLASS NOT IN THE LIST'] += 1
                print('MISSING CLASS', idx, w, K)
                continue
            if all(P in balls[tgt] for P in att):
                st['spawn edges: partner in the target component'] += 1
            else:
                st['SPAWN PARTNER NOT IN TARGET COMPONENT'] += 1
                print('PARTNER-MISSING', idx, w, '->', tgt)
    print('# summary n = %d: %s; time %.1fs' % (n, dict(st), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
