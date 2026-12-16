# Round 47, track exact (research/round-47-exact.md section 2): own word library (written independently of round46_exact_dr2.cpp).
# Independent (Round 47) implementation of the piece data of a cyclic relator W over {x,X,y,Y}:
# R = rotations of W and W^-1, pieces, P_k (greedy, valid because pos + mp(pos) is non-decreasing), Dehn-reduced, k-sites.
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def free_red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]: s.pop()
        else: s.append(c)
    return ''.join(s)
def cyc_red(w):
    w = free_red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def canon(w):
    if not w: return w
    iv = inv(w); return min(min(w[i:] + w[:i] for i in range(len(w))), min(iv[i:] + iv[:i] for i in range(len(w))))
class Rel:
    def __init__(self, W):
        self.W = W = cyc_red(W); n = self.n = len(W)
        self.R = sorted({v[i:] + v[:i] for v in (W, inv(W)) for i in range(n)})
        # prefix multiplicities
        self.pref = {}
        for r in self.R:
            for l in range(1, n + 1): self.pref[r[:l]] = self.pref.get(r[:l], 0) + 1
        self.mp = {}
        for r in self.R:
            for o in range(n):
                q = r[o:] + r[:o]; l = 0
                while l < n and self.pref.get(q[:l + 1], 0) >= 2: l += 1
                self.mp[(r, o)] = l
        P = [0] * 9
        for r in self.R:
            pos = 0
            for k in range(1, 9):
                if pos < n: pos = min(n, pos + self.mp[(r, pos % n)])
                P[k] = max(P[k], pos)
        self.P = P; self.m = P[1]
    def is_piece(self, p): return self.pref.get(p, 0) >= 2
    def cover(self, r, start, k):
        # can r[start:n] be written as a product of <= k pieces?
        pos, j = start, 0
        while pos < self.n and j < k:
            add = self.mp[(r, pos)]
            if add == 0: return False
            pos += add; j += 1
        return pos >= self.n
    def dehn_reduced(self, z):
        N = len(z); zz = z * 3
        for p in range(N):
            lim = min(N, self.n); k = 0
            while k < lim and self.pref.get(zz[p:p + k + 1], 0) >= 1: k += 1
            if 2 * k > self.n: return False
        return True
    def sites(self, z, kmax=3):
        # all (p, l, r) with z[p:p+l] (cyclic) a prefix of r in R and r[l:] a product of <= kmax pieces
        N = len(z); zz = z * 3; out = []
        for p in range(N):
            for r in self.R:
                if r[0] != zz[p]: continue
                la = 0; lim = min(N, self.n)
                while la < lim and r[la] == zz[p + la]: la += 1
                for l in range(1, la + 1):
                    if l < self.n and self.cover(r, l, kmax): out.append((p, l, r))
        return out
    def strongly_reduced(self, z): return self.dehn_reduced(z) and not self.sites(z, 3)
    def c7(self): return self.P[6] < self.n
    def p3(self): return 2 * self.P[3] < self.n
