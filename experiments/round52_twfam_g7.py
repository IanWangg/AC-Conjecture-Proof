"""Round 52 twfam: arithmetic in Gbar_P = Z/P * Z/2 = <a> * <b>.  An element is a tuple (k0, k1, ..., kn): a^k0 b a^k1 b ... b a^kn
(n b's; inner exponents non-zero mod P)."""
def mul(g, h, P):
    g = list(g); h = list(h)
    while True:
        if len(g) == 1 or len(h) == 1:
            if len(g) == 1:
                h[0] = (h[0] + g[0]) % P; return tuple(h)
            g[-1] = (g[-1] + h[0]) % P; return tuple(g)
        s = (g[-1] + h[0]) % P
        if s != 0:
            return tuple(g[:-1] + [s] + h[1:])
        # b a^0 b cancels: merge g[-2] and h[1]
        g = g[:-1]; h = h[1:]
        g[-1] = (g[-1] + h[0]) % P; h = h[1:]
        if not h: return tuple(g)
        h = [g[-1]] + h; g = g[:-1]
        if not g: return tuple(h)
        # now continue: g ends before the merged exponent; h starts with merged exponent
        g = g + [h[0]]; h = h[1:]
        if not h: return tuple(g)
        # g[-1] is the merged exponent, h starts with a b: g = ... b a^m, h = b a^.. -> represent h with leading exponent 0
        h = [0] + h
        # loop: g[-1] + h[0] = m + 0
def inv(g, P):
    return tuple((-k) % P for k in reversed(g))
def word(w, imgs, P):
    r = (0,)
    for c in w: r = mul(r, imgs[c], P)
    return r
def cyc(g, P):
    """cyclic reduction: returns cyclic exponent list (between b's), length = #b; [] if no b (then a power)"""
    g = list(g)
    n = len(g) - 1
    if n == 0: return [], g[0]
    e = [(g[0] + g[-1]) % P] + g[1:-1]   # cyclic sequence of exponents between consecutive b's
    # reduce: zero exponent between two b's cancels the b pair (if >= 2 b's)
    changed = True
    while changed and len(e) >= 2:
        changed = False
        for i in range(len(e)):
            if e[i] == 0:
                # b a^0 b -> merge neighbours e[i-1] and e[i+1]
                m = len(e)
                if m == 2:
                    return [], (e[(i + 1) % 2]) % P  # b a^0 b a^k -> a^k
                j1, j2 = (i - 1) % m, (i + 1) % m
                s = (e[j1] + e[j2]) % P
                new = []
                for k in range(m):
                    if k in (i, j2): continue
                    new.append(s if k == j1 else e[k])
                # careful ordering: rebuild in cyclic order starting after j2
                order = [(j2 + 1 + q) % m for q in range(m)]
                new = []
                for k in order:
                    if k == i or k == j2: continue
                    new.append(s if k == j1 else e[k])
                e = new; changed = True; break
    if len(e) == 1:
        # single b: b a^k -> conjugate; one b, cannot reduce further
        return e, None
    return e, None
def necklace(e):
    if not e: return ()
    m = len(e)
    return min(tuple(e[i:] + e[:i]) for i in range(m))
def neck_pm(e, P):
    a = necklace(e); b = necklace([(-k) % P for k in reversed(e)])
    return a, b
