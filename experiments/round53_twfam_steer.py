"""Round 53 twfam: generic steering of the image of a word w in Gbar_P (map 'rho5', 'rho5phi', ...) to a target conjugacy
class by inserting conjugates of atoms (elements of a normal subgroup that the map does not kill, but that lie in the kernels of
the other conditions).  Insertion: w[:k] h A^{+-1} h^-1 w[k:], h = (a-shift word)^d, at a split position k of the cyclic core.
Phase 1 (greedy) reduces the number of b's to the target's; phase 2 is a best-first search over abstract cyclic states
(moves modelled exactly by `predict`), heuristic = transfer-plan cost; every executed move is checked against the prediction."""
import sys, os, heapq, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, image, gmul, ginv, MAPS, necklace
from round53_twfam_nsearch import cyc_form
SHIFT = {'rho5': 'x', 'rho5phi': 'y', 'rho7': 'x'}
def core(V, P):
    q, C = cyc_form(V, P)
    return q, C[1:] if len(C) > 1 else []
def splitmap(w, name):
    P = MAPS[name][0]; im = MAPS[name][1]
    V = image(w, name)
    q, e = core(V, P)
    n = len(e)
    z = ginv(q, P); pos = {}
    def check(k):
        m = len(z) - 1
        if 1 <= m <= n and z[0] == 0 and (m - 1) not in pos and z[1:m] == e[:m - 1]:
            pos[m - 1] = (k, z[m])
    check(0)
    for k, c in enumerate(w):
        z = gmul(z, im[c], P)
        if len(z) - 1 <= n + 1: check(k + 1)
    return e, pos
def cycred(E, P):
    E = [x % P for x in E]
    while len(E) >= 2:
        z = next((i for i, v in enumerate(E) if v == 0), None)
        if z is None: break
        m = len(E)
        if m == 2: return []
        j1, j2 = (z - 1) % m, (z + 1) % m
        s = (E[j1] + E[j2]) % P
        E = [s] + [E[(j2 + 1 + r) % m] for r in range(m - 3)]
    return E
def predict(e, j, s, u, P):
    E = e[:j] + [s + u[0]] + list(u[1:-1]) + [u[-1] + e[j] - s] + e[j + 1:]
    return cycred(E, P)
def plan_cost(e, targets, P):
    n = len(e); best = None
    for tg in targets:
        if len(tg) != n: continue
        for r in range(n):
            g = tg[r:] + tg[:r]
            D = [(g[i] - e[i]) % P for i in range(n)]
            if sum(D) % P: continue
            # flows y_i across junction (i, i+1): e_i + y_{i-1} - y_i = g_i
            for x0 in range(P):
                y = [x0]
                for i in range(1, n): y.append((y[-1] - D[i]) % P)
                if (y[-1] - D[0] - x0) % P: continue
                c = sum(min(v, P - v) for v in y)
                # integer-sum mismatch penalty (zero-free transfers keep the integer sum)
                if best is None or c < best: best = c
    return best if best is not None else 10 ** 6
def all_moves(e, atoms, P):
    for j in range(len(e)):
        for ai, (aw, u) in enumerate(atoms):
            for s in range(P):
                yield (j, s, ai, predict(e, j, s, u, P))
def abstract_search(e0, atoms, targets, P, nt, maxnodes=200000, slack=4):
    tset = {necklace(tg) for tg in targets}
    def h(e):
        if len(e) == nt: return plan_cost(e, targets, P)
        return 3 * abs(len(e) - nt) // 2 + 2
    start = tuple(e0)
    cnt = itertools.count()
    pq = [(h(e0), 0, next(cnt), start)]
    par = {start: None}; gbest = {start: 0}
    nodes = 0
    while pq and nodes < maxnodes:
        f, g, _, st = heapq.heappop(pq)
        if necklace(list(st)) in tset:
            path = []
            while par[st] is not None:
                p, mv = par[st]; path.append((mv, st)); st = p
            return path[::-1]
        nodes += 1
        for (j, s, ai, E) in all_moves(list(st), atoms, P):
            if not E or abs(len(E) - nt) > slack: continue
            k = tuple(E)
            if k in gbest and gbest[k] <= g + 1: continue
            gbest[k] = g + 1; par[k] = (st, (j, s, ai))
            heapq.heappush(pq, (g + 1 + h(E), g + 1, next(cnt), k))
    return None
def do_insert(w, pos, j, s, aword, name):
    P = MAPS[name][0]
    k0, s0 = pos[j]
    d = (s - s0) % P
    if d > P // 2: d -= P
    sh = SHIFT[name]
    hw = sh * d if d >= 0 else inv(sh) * (-d)
    return cred(w[:k0] + hw + aword + inv(hw) + w[k0:])
def steer(w, name, atoms, targets, log=print, maxnodes=200000):
    """atoms: list of (word, linear image u) with u including both signs as separate entries"""
    P = MAPS[name][0]
    nt = len(targets[0])
    tset = {necklace(tg) for tg in targets}
    e, pos = splitmap(w, name)
    log(f'  steer {name}: start n={len(e)} target n={nt} |w|={len(w)}')
    steps = 0
    # phase 1: greedy reduction of the number of b's (moves at existing splits only)
    while len(e) > nt + 2:
        best = None
        for j in pos:
            for ai, (aw, u) in enumerate(atoms):
                for s in range(P):
                    E = predict(e, j, s, u, P)
                    sc = (len(E), min((min(x, P - x) for x in E), default=0))
                    if best is None or sc < best[0]: best = (sc, j, s, ai, E)
        sc, j, s, ai, E = best
        if len(E) >= len(e):
            log('  phase 1 stuck'); break
        w2 = do_insert(w, pos, j, s, atoms[ai][0], name)
        e2, pos2 = splitmap(w2, name)
        assert necklace(e2) == necklace(E), ('prediction mismatch', e2, E)
        w, e, pos = w2, e2, pos2; steps += 1
    log(f'  phase 1 done: steps {steps} n={len(e)} |w|={len(w)}')
    # phase 2: abstract best-first search, then execution with re-planning
    for rnd in range(30):
        if necklace(e) in tset: break
        path = abstract_search(e, atoms, targets, P, nt, maxnodes=maxnodes)
        if path is None:
            log('  phase 2: abstract search failed'); return w, False
        ok = True
        prev = tuple(e)
        for (j, s, ai), st in path:
            # the abstract move refers to the indexing of the abstract state `prev`; e is a rotation of it
            n = len(e)
            r = next(r for r in range(n) if tuple(e[r:] + e[:r]) == prev) if n else 0
            ja = (j + r) % n
            E = predict(e, ja, s, atoms[ai][1], P)
            if necklace(E) != necklace(list(st)):
                log('  model mismatch; replanning'); ok = False; break
            if ja not in pos:
                log(f'  split {ja} missing; replanning'); ok = False; break
            w2 = do_insert(w, pos, ja, s, atoms[ai][0], name)
            e2, pos2 = splitmap(w2, name)
            if necklace(e2) != necklace(list(st)):
                log('  execution mismatch; replanning'); w, e, pos = w2, e2, pos2; ok = False; break
            w, e, pos = w2, e2, pos2; steps += 1; prev = tuple(st)
        if ok and necklace(e) in tset: break
    hit = necklace(e) in tset
    log(f'  phase 2 done: total steps {steps} n={len(e)} hit={hit} |w|={len(w)}')
    return w, hit

# ---------------------------------------------------------------------------------------------------------------------
# Faster variant (R52 steer2 style): greedy kills to the target length, integer-sum adjustment by a bounded abstract beam,
# then a randomised zero-free schedule of unit transfers (atoms must include a unit transfer and its inverse).
import random
def flows(e, g):
    """integer flows y_i across junctions (i, i+1) with e_i + y_{i-1} - y_i = g_i, minimal sum |y_i|; None if sums differ"""
    n = len(e)
    if sum(e) != sum(g): return None
    base = [0] * n; acc = 0
    for i in range(n):
        acc += e[i] - g[i]; base[i] = acc        # y_i = c + base[i]  (y_{-1} = y_{n-1} = c + base[n-1] = c)
    srt = sorted(-b for b in base); c = srt[n // 2]
    return [c + b for b in base]
def best_plan(e, targets):
    n = len(e); best = None
    for tg in targets:
        if len(tg) != n: continue
        for r in range(n):
            g = tg[r:] + tg[:r]
            y = flows(e, g)
            if y is None: continue
            cost = sum(abs(v) for v in y)
            if best is None or cost < best[0]: best = (cost, g, y)
    return best
def find_move(e, pos, atoms, want, P):
    """a move (j, s, ai) at an existing split whose predicted cyclic state has the necklace of `want`"""
    nk = necklace(want)
    for j in pos:
        for ai, (aw, u) in enumerate(atoms):
            for s in range(P):
                if necklace(predict(e, j, s, u, P)) == nk: return (j, s, ai)
    return None
def steer_fast(w, name, atoms, targets, log=print, seed=1):
    P = MAPS[name][0]
    nt = len(targets[0]); tset = {necklace(tg) for tg in targets}
    rng = random.Random(seed)
    e, pos = splitmap(w, name)
    log(f'  steer_fast {name}: start n={len(e)} target n={nt} |w|={len(w)}')
    steps = 0
    def execute(j, s, ai):
        nonlocal w, e, pos, steps
        E = predict(e, j, s, atoms[ai][1], P)
        w2 = do_insert(w, pos, j, s, atoms[ai][0], name)
        e2, pos2 = splitmap(w2, name)
        assert necklace(e2) == necklace(E), 'prediction mismatch'
        w, e, pos = w2, e2, pos2; steps += 1
    # phase 1: greedy kills down to nt
    while len(e) > nt:
        best = None
        for j in pos:
            for ai, (aw, u) in enumerate(atoms):
                for s in range(P):
                    E = predict(e, j, s, u, P)
                    if len(E) < nt: continue
                    sc = (len(E), min((min(x, P - x) for x in E), default=0))
                    if best is None or sc < best[0]: best = (sc, j, s, ai)
        if best is None or best[0][0] >= len(e):
            log('  phase 1 stuck at n =', len(e)); return w, False
        execute(*best[1:])
    log(f'  phase 1 done: steps {steps}, n={len(e)}, |w|={len(w)}')
    # phase 1b: integer-sum adjustment (entries in 1..P-1), abstract beam over all moves with n in [nt, nt+4]
    tsums = {sum(tg) for tg in targets}
    rounds = 0
    while sum(e) not in tsums and rounds < 10:
        rounds += 1
        tS = min(tsums, key=lambda z: abs(z - sum(e)))
        start = tuple(e); par = {start: None}; layer = [start]; goal = None
        for depth in range(8):
            nxt = []
            for st in layer:
                for j in range(len(st)):
                    for ai, (aw, u) in enumerate(atoms):
                        for s in range(P):
                            E = tuple(predict(list(st), j, s, u, P))
                            if len(E) < nt or len(E) > nt + 4 or E in par: continue
                            par[E] = (st, (j, s, ai))
                            if len(E) == nt and sum(E) == tS: goal = E; break
                            nxt.append(E)
                        if goal: break
                    if goal: break
                if goal: break
            if goal: break
            nxt.sort(key=lambda E: abs(sum(E) - (P / 2) * len(E) - (tS - (P / 2) * nt)) + 0.5 * abs(len(E) - nt))
            layer = nxt[:2000]
        if goal is None:
            log('  sum adjustment failed'); return w, False
        path = []; st = goal
        while par[st] is not None:
            p, mv = par[st]; path.append((mv, st)); st = p
        path.reverse()
        prev = start
        for (j, s, ai), st in path:
            n = len(e)
            r = next((r for r in range(n) if tuple(e[r:] + e[:r]) == prev), None)
            if r is None: break
            ja = (j + r) % n
            if ja not in pos: break
            execute(ja, s, ai); prev = st
            if necklace(e) != necklace(list(st)): break
        log(f'  sum adjustment round {rounds}: n={len(e)}, sum={sum(e)}, target sums {sorted(tsums)}')
    # phase 2: zero-free unit transfers following the cheapest integer flow plan
    for it in range(400):
        if necklace(e) in tset: break
        bp = best_plan(e, targets)
        if bp is None:
            log('  no flow plan (sum mismatch)'); return w, False
        cost, g, y = bp
        n = len(e)
        opts = [i for i in range(n) if y[i] != 0]
        rng.shuffle(opts)
        done = False
        for i in opts:
            d = 1 if y[i] > 0 else -1           # move d units from i to i+1
            a, b = e[i] - d, e[(i + 1) % n] + d
            if not (1 <= a <= P - 1 and 1 <= b <= P - 1): continue
            want = list(e); want[i] = a; want[(i + 1) % n] = b
            mv = find_move(e, pos, atoms, want, P)
            if mv is None: continue
            execute(*mv); done = True; break
        if not done:
            log('  phase 2 stuck'); return w, False
    hit = necklace(e) in tset
    log(f'  steer_fast done: steps {steps}, n={len(e)}, hit={hit}, |w|={len(w)}')
    return w, hit
