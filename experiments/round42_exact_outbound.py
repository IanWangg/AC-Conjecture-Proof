#!/usr/bin/env python3
"""Round 42 exact: how much of Round 41's lost stdout can the unprocessed tail of the bwl 27 BFS have contained?

Round 41 ran open40 (experiments/round40_exact_open.cpp) with stdout redirected to a file (fully buffered, 4096-byte stdio buffer)
and aborted (std::bad_alloc) in the family test, after the BFS, the class dump, the summary block (lines 1944-1967) and the
signature.  Its stdout file ends with the seeds line (the only fflush), so at most 4096 bytes were written to the buffer after it.
Those bytes contain (i) the per-node lines of all nodes, (ii) the summary block.  (i) for nodes < NMIN is known from the
deterministic Round 42 rerun (PERNODE bytes).  This script gives a lower bound Y on (ii) (every number with its least possible
digit count given the signature; optional lines only if Round 41's flags print them; the '# signature' line is NOT counted) and
the least possible length of a COINCIDENCE / ESCAPE / HUBESC line of a node >= NMIN (these lines end with chain_str of the node).
Usage: round42_exact_outbound.py SIG NMIN PERNODE_BYTES"""
import sys
from collections import Counter
sig, nmin, pernode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def mul(p, q): return (p[0]*q[0]+p[1]*q[2], p[0]*q[1]+p[1]*q[3], p[2]*q[0]+p[3]*q[2], p[2]*q[1]+p[3]*q[3])
gens = [(1, 3, 0, -1), (-1, 0, 1, 1), (-1, 0, 0, -1)]
Dg = {(1, 0, 0, 1)}
while True:
    new = {mul(a, g) for a in Dg for g in gens} | Dg
    if new == Dg: break
    Dg = new
Dg |= {tuple(-x for x in a) for a in Dg}
assert len(Dg) == 12
def mlen(r): return min(len('%d,%d,%d,%d' % mul(d, r)) for d in Dg)   # frames F = d r, d in D: least length of mstr(F)
par = []; base = []; dep = []; comp = []; kind = []; Wlen = []; cnode = {}; csize = 0; ncomp = 0; nends = 0; types = Counter()
for ln in open(sig):
    if ln[0] == 'N':
        f = ln.split(); r = tuple(int(x) for x in f[9].split(','))
        par.append(int(f[13])); dep.append(int(f[5])); comp.append(int(f[11])); kind.append(int(f[3])); Wlen.append(len(f[6]))
        # chain_str adds ' [' + ('T ' if kind 1) + 'W ' + W + ' s ' + s + ' F ' + mstr(F) + ']' for every node of the chain
        base.append(11 + (2 if int(f[3]) == 1 else 0) + len(f[6]) + len(f[7]) + mlen(r))
    elif ln[0] == 'C':
        f = ln.split(); ncomp += 1; csize += int(f[5]); cnode[int(f[1])] = int(f[-1])
    elif ln[0] == 'E':
        nends += 1; types[ln.split()[2]] += 1
n = len(par); chain = [0] * n
for i in range(n):
    p = par[i]; assert p < i
    chain[i] = base[i] + (chain[p] if p >= 0 else 0)
arg = min(range(nmin, n), key=lambda i: chain[i])
skip = sum(1 for i in range(n) if cnode[comp[i]] != i)
assert ncomp + skip == n          # every node either creates a component (nbfs++, nst += size) or is skipped (nskipcomp++)
depth = Counter(dep); kinds = Counter(kind)
# least event line of a tail node: the shortest COINCIDENCE format and the ESCAPE format (HUBESC/HUBSEP/HUBOPEN need a hub partner
# with R outside D, and --hubtail shows that no node >= 1,400,000 has one); every number >= 1 digit, depth >= 11, cosets and
# reflections >= 7 characters, torus type >= 6 characters, states >= 1 letter
coinc_fixed = len('COINCIDENCE state (, ) frames  vs  (recorded by node ), depth ; chain\n')
esc_fixed = len('ESCAPE reflection  of  () in family of W , depth , group <D,R> size ; chain END \n')
least_line = min(min(coinc_fixed + Wlen[i] + 1 + 7 + 7 + 1 + 2, esc_fixed + 7 + 1 + 6 + Wlen[i] + 2 + 1 + 1) + chain[i] for i in range(nmin, n))
D = '1'                                 # an unknown number: at least one digit
NODES = n
L = []
s = '# nodes %d (by depth:' % NODES + ''.join(' %d:%d' % (d, depth[d]) for d in sorted(depth))
s += '; by kind:' + ''.join(' %s:%d' % ({0: 'plain', 1: 'torus-reentry', 2: 'hub-reentry'}.get(k, 'given'), kinds[k]) for k in sorted(kinds))
s += '), classes %s, frozen-family searches %d (hit budget: %s; skipped as explored components: %d), states %d, recorded states %s\n'
L.append(s)
print('# signature: nodes', n, 'components', ncomp, 'sum of component sizes', csize, 'skipped nodes', skip, 'end states', nends, 'types', dict(types))
print('# depths', dict(sorted(depth.items())), 'kinds', dict(kinds))
print('# tail nodes >=', nmin, ':', n - nmin, '; least chain_str', chain[arg], 'bytes at node', arg, 'depth', dep[arg], '; least event line', least_line, 'bytes')
nW = len({ln.split()[6] for ln in open(sig) if ln[0] == 'N'})
L[0] = L[0] % (nW, ncomp, D, skip, csize, D)   # classes >= distinct W of the nodes; nbfs >= components; nskipcomp >= skipped nodes; nst >= sum of sizes
# torus states met: torusTypes[ty]++ at every torus state met
# (per type: torusTypes[ty] >= number of distinct end states of type ty in the signature)
L.append('# torus states met:' + ''.join(' %s:%d' % (t, types[t]) for t in sorted(types)) + '\n')
# re-entry nodes: nre = number of kind-1 nodes; reTypes entries sum to nre; least: one entry 'T(2,X)'
L.append('# torus re-entry nodes created %d (hub partners %s): T(2,5):%d\n' % (kinds[1], D, kinds[1]))
L.append('# hub classes met %s; hub nodes %s; Lemma-S T(2,.) partner tests %s: R in D %s, R outside D %s -> member (HUBESC) %s, separated exactly in Gbar (torus W) %s, undecided (HUBOPEN) %s; extra membership searches %s; hub reading checks failed %s\n' % ((D,) * 10))
L.append('# hub classes (first 30): xxxxxxyXXXXXYYYY(3) xxxxxxxyXXXXyyyy(3)\n')   # both met (rerun HUBOPEN at node 1528; --hubtail)
L.append('# torus tests stopped at the level cap (non-torus): %s\n' % D)
L.append('# Round 37: states not expanded because the node cap --maxnodes %d was reached: %s\n' % (3000000, D))
L.append('# Round 38: undirected frozen search (--symbfs): states first reached by B-moves %s, by (D\') moves %s\n' % (D, D))
L.append('# Round 39: undirected searches from start words longer than 60: singleton balls (|s| > cap + |W|) %s, directed fallback %s\n' % (D, D))
L.append('# Round 40: greedy descent steps on start words longer than 60 letters: %s; nodes with a start word longer than 120 letters (--mcap %d) %s (longest %s): descended to length <= L %s, to length L+1..60 %s, longest descended word %s\n' % (D, 120, D, D, D, D, D))
L.append('# Round 39: descent of start words longer than L (--descend, plateau budget %d): nodes %s, shortened %s, to length <= L %s, plateau steps %s, descended word in an explored component (not re-explored) %s\n' % (200000, D, D, D, D, D))
# exact torus families: >= 2 enumerated with 13,041 + 111,013 words (the rerun's two '# exact torus family' lines)
L.append('# exact torus families (Round 36): enumerated %d (start word longer than every partner bound: %s), words %d, block sequences %s; re-entries into a known family skipped %s, spawns into a known family %s, torus-key coincidences outside D %s; hub partners decided by key: members %s, separated %s; precomputed torus levels %s words (P+Q <= %s, levels over the cap %s)\n' % (2, D, 124054, D, D, D, D, D, D, D, D, D))
# nTend[0] >= #end states (each recorded end state was counted in nTend[0] when recorded: all reflections in D, round41_exact_sigcheck.py); time >= 5216 s (Round 41's last progress line, node 2366000)
L.append('# T(2,P) end states: reflection in D %d, OUTSIDE D %s; T(m,n) (m,n>=3) end states %s; frame coincidences outside D %s; new frozen states skipped (old relator longer than %d in the new frame) %s; time %.1fs\n' % (nends, D, D, D, 120, D, 5216.0))
L.append('# distinct coincidence elements g = F\' F^-1: %s; most frequent:\n' % D)
Y = sum(len(x) for x in L)
room = 4096 - pernode - Y
print('# summary block (without the "# signature" line) >=', Y, 'bytes; per-node output of nodes <', nmin, ':', pernode, 'bytes; room', room,
      '; event lines of the tail that fit:', max(0, room // least_line))
