#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §3): dim A = dim_F_l K/K'K^l for a finite base M of G = <x, y | W_1, ...>, computed by
Fox calculus as rank(Z + R.gradW) - rank(R.gradW) (Z spanned by Schreier vectors), to compare with GAP's l-rank of K_ab.
usage: round55_en_fox3dimA.py W1[,W2,...] BASES base_index l"""
import sys, re, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round55_en_fox3np import closure, rref
Ws = sys.argv[1].split(','); txt = open(sys.argv[2]).read().replace('\n', ' ')
xs, ys = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)[int(sys.argv[3])]; l = int(sys.argv[4])
gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
elts, idx, par = closure(gx, gy, 10**6); n = len(elts)
E = np.array(elts); keys = {el.tobytes(): i for i, el in enumerate(E)}
mul = np.array([[keys[r.tobytes()] for r in E[:, E[g]]] for g in range(n)])
inv = np.array([int(np.nonzero(mul[g] == 0)[0][0]) for g in range(n)]); gens = [idx[gx], idx[gy]]
def lmul(g, v):
    r = np.zeros(2 * n, dtype=np.int64); r[mul[g]] = v[:n]; r[n + mul[g]] = v[n:]; return r
def grad(w):
    m = 0; v = np.zeros(2 * n, dtype=np.int64)
    for c in w:
        if c == 'x': v[m] += 1; m = mul[m, gens[0]]
        elif c == 'y': v[n + m] += 1; m = mul[m, gens[1]]
        elif c == 'X': m = mul[m, inv[gens[0]]]; v[m] -= 1
        else: m = mul[m, inv[gens[1]]]; v[n + m] -= 1
    return m, v % l
u = np.zeros((n, 2 * n), dtype=np.int64)
for g in range(1, n):
    p, a = par[g]; u[g] = u[p]; u[g, a * n + p] += 1
RW = []
for W in Ws:
    m, gW = grad(W); assert m == 0; RW += [lmul(h, gW) for h in range(n)]
Z = []
for g in range(n):
    for a in range(2):
        z = u[g].copy(); z[a * n + g] += 1; z -= u[mul[g, gens[a]]]; Z.append(z % l)
rZ = len(rref(np.array(Z), l)[1]); rRW = len(rref(np.array(RW), l)[1]); rB = len(rref(np.array(Z + RW), l)[1])
print('|M|', n, 'l', l, 'dim Z', rZ, '(expect |M|+1 =', n + 1, ') rank RW', rRW, 'dim A', rB - rRW)
