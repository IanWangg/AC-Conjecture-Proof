"""Round 54 twfam: exact (search-free) construction of members of W_t with a prescribed third partner (t2, beta, P'),
following the sufficiency proof of Theorem C (research/round-53-twfam.md, Section 4), with the steering replaced by an exact
algebraic step:
  * Gbar_5' = [Gbar_5, Gbar_5] is free on c_s = [a^s, b] = a^s b a^-s b (s = 1..4); `to_c` rewrites a normal form of Gbar_5'
    into this basis (h = a^k0 b a^k1 ... b a^kn = prod beta_{s_j}, beta_s = a^s b a^-s, beta_s beta_t = c_s c_t^-1).
  * K_i = [Gbar_5, H_i] (H_i the image of N3 = <<t2>> under the side map) lies in Gbar_5'.  Atoms are explicit F2 words
    g^ [n_s, m] g^-1 with n_s in N_T (side 2) or N_t (side 1) of exact image s in {a, b}, m in N3; their images lie in K_i.
  * Stallings folding over F(c_1..c_4) of the atom images WITH TAG TRACKING (every edge carries a word in the atoms; gauge
    transformations at non-base vertices keep "tag product along a closed path at the base evaluates to the letter product")
    expresses any h in the generated subgroup as an explicit product of atoms.
  * w = w0 * (side-2 correction in [N_T, N3]) * (side-1 correction in [N_t, N3]), w0 = d2^eps3 t2^k (Theorem C step (A)).
usage (module): see round54_twfam_build.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import (red, cred, inv, apply, ab, det, comm, image, gmul, ginv, MAPS, cyc_exps, necklace,
                               T, t, PHI, C5, C7, in_NT, in_Nt, member)
from round53_twfam_nsearch import lift, cyc_form, search

P5 = 5


def nf_reduce(g, P=P5):
    """normal form of a list [k0, b, k1, ...] (already alternating) - recompute through gmul"""
    out = [0]
    return gmul(out, g, P)


def nf_of_letters(seq, P=P5):
    """seq: list of ('a', k) / ('b',) items -> normal form"""
    g = [0]
    for it in seq:
        if it[0] == 'a':
            g = gmul(g, [it[1] % P], P)
        else:
            g = gmul(g, [0, 0], P)
    return g


def to_c(g, P=P5):
    """rewrite g in Gbar_5' (even number of b's, exponent sum 0 mod 5) as a word in c_1..c_4 (ints +-s)"""
    n = len(g) - 1
    assert n % 2 == 0, ('odd number of b', g)
    s = 0; ss = []
    for j in range(n + 1):
        s = (s + g[j]) % P
        ss.append(s)
    assert ss[-1] == 0, ('exponent sum', g)
    out = []
    for i in range(n // 2):
        u, v = ss[2 * i], ss[2 * i + 1]
        if u: out.append(u)
        if v: out.append(-v)
    return fred(out)


def c_to_nf(cw, P=P5):
    g = [0]
    for l in cw:
        s = abs(l)
        if l > 0: h = [s, (-s) % P, 0]            # a^s b a^-s b
        else: h = [0, s, (-s) % P]                # b a^s b a^-s
        g = gmul(g, h, P)
    return g


def fred(w):
    out = []
    for l in w:
        if out and out[-1] == -l: out.pop()
        else: out.append(l)
    return out


def finv(w): return [-l for l in reversed(w)]


def fmul(*ws):
    out = []
    for w in ws:
        for l in w:
            if out and out[-1] == -l: out.pop()
            else: out.append(l)
    return out


class Folder:
    """Stallings folding over the free group F(c_1..c_r) with tags in the free group on the generators (atoms).
    Invariant: for every closed path at the base vertex 0, the product of the tags evaluates (under tag i -> generator i)
    to the product of the letters."""

    def __init__(self):
        self.out = [dict()]
        self.parent = [0]
        self.delta = [()]
        self.ngen = 0

    def newv(self):
        self.out.append(dict()); self.parent.append(len(self.parent)); self.delta.append(())
        return len(self.out) - 1

    def find(self, u):
        # returns (root, G(u)) with G(u) = delta_u delta_p(u) ... (gauge to apply to stale references)
        path = []
        while self.parent[u] != u:
            path.append(u); u = self.parent[u]
        root = u
        G = []
        for v in reversed(path):
            G = fmul(self.delta[v], G)
            self.parent[v] = root; self.delta[v] = tuple(G)
        return root

    def gauge(self, u):
        self.find(u)
        return list(self.delta[u]) if self.parent[u] != u else []

    def add_gen(self, cword):
        """add generator (word in +-1..+-r) with tag = (index,)"""
        i = self.ngen; self.ngen += 1
        tag = [i + 1]
        if not cword:
            return i
        m = len(cword)
        verts = [0] + [self.newv() for _ in range(m - 1)] + [0]
        stack = []
        for j in range(m):
            stack.append((verts[j], cword[j], verts[j + 1], tag if j == 0 else []))
        self._process(stack)
        return i

    def _process(self, stack):
        out = self.out
        while stack:
            s, l, d, tau = stack.pop()
            Gs = self.gauge(s); s = self.find(s)
            Gd = self.gauge(d); d = self.find(d)
            tau = fmul(finv(Gs), tau, Gd)
            if l in out[s]:
                d2, tau2 = out[s][l]
                if d2 == d:
                    continue
                if d != 0:
                    u, target, dl = d, d2, fmul(finv(tau), tau2)
                else:
                    u, target, dl = d2, d, fmul(finv(tau2), tau)
                edges = list(out[u].items()); out[u] = {}
                for (l2, (x, t2)) in edges:
                    if x != u: del out[x][-l2]
                self.parent[u] = target; self.delta[u] = tuple(dl)
                for (l2, (x, t2)) in edges:
                    stack.append((u, l2, x, list(t2)))
            else:
                out[s][l] = (d, list(tau))
                if -l in out[d] and not (d == s and l == -l):
                    # conflict on the reverse side: fold there instead
                    d3, tau3 = out[d][-l]
                    # remove the forward edge we just set and push the reverse edge (handled symmetrically)
                    del out[s][l]
                    stack.append((d, -l, s, finv(tau)))
                    continue
                out[d][-l] = (s, finv(tau))

    def read(self, cword):
        """tag word of the path reading cword from the base, or None if it does not read as a closed path"""
        v = 0; acc = []
        for l in cword:
            if l not in self.out[v]: return None
            v, tau = self.out[v][l]
            acc = fmul(acc, tau)
        return acc if v == 0 else None

    def nverts(self):
        return sum(1 for v in range(len(self.out)) if self.parent[v] == v and (self.out[v] or v == 0))


def exact_elem(r, name, want, beam=200, depth=10):
    """an element of <<r>> whose image under map `name` is exactly `want` (a normal form with <= 1 b), by search + conjugation"""
    P = MAPS[name][0]
    tw = cyc_form(want, P)[1]
    W = search(r, name, lambda C: C == tw, beam, depth, verbose=False)
    if W is None: return None
    q, C = cyc_form(image(W, name), P)
    L = lift(q, name)
    W2 = red(inv(L) + W + L)
    q2, C2 = cyc_form(want, P)
    L2 = lift(q2, name)
    W3 = red(L2 + W2 + inv(L2))
    assert image(W3, name) == [k % P for k in want], (image(W3, name), want)
    return W3


def short_elems(r, name, nmax, maxb=4, beam=150, depth=6):
    """explicit elements of <<r>> with cyclically reduced images of <= maxb b's (conjugated to the reduced form)"""
    P = MAPS[name][0]
    found = {}
    def goal(C):
        n = len(C) - 1
        if 1 <= n <= maxb and tuple(C) not in found:
            return True
        return False
    out = []
    for _ in range(nmax):
        W = search(r, name, goal, beam, depth, verbose=False)
        if W is None: break
        q, C = cyc_form(image(W, name), P)
        L = lift(q, name)
        W2 = red(inv(L) + W + L)
        found[tuple(C)] = W2
        out.append(W2)
    return out


def short_expressions(F, atom_cwords, maxrounds=50):
    """For the folded graph F (all generators added): spanning tree from the base, Schreier generators gamma_e (non-tree
    edges); each atom read in the graph is a word in the gammas.  Deduce short atom expressions for the gammas: an atom whose
    gamma-word has exactly one gamma not yet expressed (occurring once) expresses it.  Fallback: the folding tags.
    Returns a function cword -> atom word (list of +-indices) or None."""
    out = F.out
    # BFS spanning tree over root vertices
    par = {0: None}; order = [0]; ptag = {0: []}
    i = 0
    while i < len(order):
        v = order[i]; i += 1
        for l, (u, tau) in sorted(out[v].items()):
            if u not in par:
                par[u] = (v, l); order.append(u)
    tree = set()
    for u, pv in par.items():
        if pv is not None:
            v, l = pv; tree.add((v, l)); tree.add((u, -l))
    # gamma index for each non-tree directed edge (v, l) with canonical orientation
    gid = {}; glist = []
    for v in order:
        for l, (u, tau) in sorted(out[v].items()):
            if (v, l) in tree: continue
            if (v, l) in gid or (u, -l) in gid: continue
            gid[(v, l)] = len(glist) + 1; glist.append((v, l, u))
    def gword(cword):
        v = 0; acc = []
        for l in cword:
            if l not in out[v]: return None
            u, _ = out[v][l]
            if (v, l) not in tree:
                if (v, l) in gid: acc = fmul(acc, [gid[(v, l)]])
                else: acc = fmul(acc, [-gid[(u, -l)]])
            v = u
        return acc if v == 0 else None
    # tag expressions (fallback): tag product of the Schreier loop p_v l p_u^-1
    def path_tags(v):
        seq = []
        while par[v] is not None:
            pv, l = par[v]; seq.append(out[pv][l][1]); v = pv
        acc = []
        for tg in reversed(seq): acc = fmul(acc, tg)
        return acc
    expr = {}
    for g, (v, l, u) in enumerate(glist, 1):
        expr[g] = fmul(path_tags(v), out[v][l][1], finv(path_tags(u)))
    tagexpr = dict(expr)
    known = {}
    words = []
    pool = nielsen([(list(cw), [idx]) for idx, cw in enumerate(atom_cwords, 1)])
    for cw, aw in pool:
        gw = gword(cw)
        if gw is not None: words.append((aw, gw))
    # pair products: atom_i^e atom_j^d = single gamma letter (dictionary lookup), added as derived "atoms"
    lut = {}
    for aw, gw in words:
        for sg in (1, -1):
            key = tuple(gw if sg == 1 else finv(gw))
            if key not in lut: lut[key] = aw if sg == 1 else finv(aw)
    derived = []
    ng = len(glist)
    for aw, gw in words:
        for sg in (1, -1):
            wi = gw if sg == 1 else finv(gw)
            ai = aw if sg == 1 else finv(aw)
            for g in list(range(1, ng + 1)) + list(range(-ng, 0)):
                want = tuple(fmul(finv(wi), [g]))
                if want in lut:
                    derived.append((g, fmul(ai, lut[want])))
    seen_g = set()
    for g, aw in derived:
        if abs(g) in known or abs(g) in seen_g: continue
        seen_g.add(abs(g))
        known[abs(g)] = aw if g > 0 else finv(aw)
    for rnd in range(maxrounds):
        changed = False
        for aw, gw in words:
            unk = [x for x in gw if abs(x) not in known]
            if len(unk) != 1: continue
            gx = unk[0]; j = gw.index(gx)
            pre = gw[:j]; post = gw[j + 1:]
            # atom = pre * gx * post  =>  gx = pre^-1 atom post^-1
            e_pre = fmul(*[known[abs(y)] if y > 0 else finv(known[abs(y)]) for y in pre]) if pre else []
            e_post = fmul(*[known[abs(y)] if y > 0 else finv(known[abs(y)]) for y in post]) if post else []
            ex = fmul(finv(e_pre), aw, finv(e_post))
            if gx < 0: ex = finv(ex)
            known[abs(gx)] = ex; changed = True
        if not changed: break
    for g in expr:
        if g in known and len(known[g]) < len(expr[g]): expr[g] = known[g]
    def express(cword):
        gw = gword(cword)
        if gw is None: return None
        return fmul(*[expr[abs(y)] if y > 0 else finv(expr[abs(y)]) for y in gw]) if gw else []
    stats = (len(glist), sum(1 for g in glist if False), len(known),
             sum(len(e) for e in expr.values()), sum(len(e) for e in tagexpr.values()))
    return express, stats


def nielsen(pool, maxpass=30, cap=400):
    """tracked length-reducing Nielsen moves on a list of (image word, atom word); returns the enlarged pool (original
    elements plus every shortened element), shortest first"""
    cur = {}
    for cw, aw in pool:
        k = tuple(cw)
        if k and (k not in cur or len(cur[k]) > len(aw)): cur[k] = aw
    for _ in range(maxpass):
        items = sorted(cur.items(), key=lambda kv: (len(kv[0]), len(kv[1])))[:cap]
        new = {}
        for i, (ci, ai) in enumerate(items):
            for j, (cj, aj) in enumerate(items):
                if i == j: continue
                for sj in (1, -1):
                    cjj = list(cj) if sj == 1 else finv(list(cj))
                    pr = fmul(list(ci), cjj)
                    if 0 < len(pr) < len(ci):
                        k = tuple(pr); a = fmul(ai, aj if sj == 1 else finv(aj))
                        if k not in cur and (k not in new or len(new[k]) > len(a)): new[k] = a
        if not new: break
        cur.update(new)
        if min(len(k) for k in cur) == 1 and sum(1 for k in cur if len(k) == 1) >= 8: break
    return [(list(k), v) for k, v in sorted(cur.items(), key=lambda kv: (len(kv[0]), len(kv[1])))]
