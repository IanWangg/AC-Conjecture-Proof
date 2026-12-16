#!/usr/bin/env python3
"""Round 47 (track thick): types of the beta-waves of the genus-3 Heegaard diagrams of S^3 found by
round47_thick_g3x.cpp --wavefree --wavelist (all embeddings of all Whitehead-minimal representatives of every S^3 orbit
with minimal length <= 18).  Written for this round.

For each embedding the DUAL Whitehead graph (vertices: the six sides b1+, b1-, ..., b3- of the beta curves; one edge
per corner of the dual readings, i.e. of the alpha curves read in the beta-discs) is built from the dual reading.
By the wave criterion (alpha-minimal diagrams have no alpha-wave), the diagram has a wave iff this graph has a loop or a
cut vertex.  For a cut vertex v every wave based at v separates the other five sides into two non-empty unions of
components of G - v; a wave can cut off exactly one side iff some component of G - v is a single vertex u
("single-side wave"; u = the other side of the same beta curve is recorded separately as "own-curve").  A wave all of
whose cut-off sets have >= 2 sides is a "multi-side wave".

Usage: python3 -I -B round47_thick_wavetype.py ALL_EMBEDDINGS.tsv WAVEFREE_SUMMARY.txt STUCK_KEYS.txt
  ALL_EMBEDDINGS.tsv: lines "triple<TAB>witness<TAB>verdict<TAB>dual reading" in the order of the summary;
  WAVEFREE_SUMMARY.txt: one line per orbit "name key levelset n embeddings N ...";
  STUCK_KEYS.txt: lines "name key" of the orbits where pi-reduction does not descend.
"""
import sys
from collections import Counter


def letter(c):
    return 'xXyYzZ'.index(c)


def dual_graph(words):
    edges, loops = [], 0
    for w in words:
        n = len(w)
        for i in range(n):
            a, b = letter(w[i]) ^ 1, letter(w[(i + 1) % n])
            if a == b:
                loops += 1
            else:
                edges.append((a, b))
    return edges, loops


def components(vs, edges):
    adj = {v: set() for v in vs}
    for a, b in edges:
        if a in adj and b in adj:
            adj[a].add(b)
            adj[b].add(a)
    seen, comps = set(), []
    for v in vs:
        if v in seen:
            continue
        st, comp = [v], []
        seen.add(v)
        while st:
            u = st.pop()
            comp.append(u)
            for t in adj[u]:
                if t not in seen:
                    seen.add(t)
                    st.append(t)
        comps.append(sorted(comp))
    return comps


def has_rotation(big, small):
    """big (cyclic word) contains a cyclic rotation of small or of small^-1 as a cyclic subword"""
    inv = ''.join(c.swapcase() for c in reversed(small))
    bb = big + big
    for t in (small, inv):
        for r in range(len(t)):
            if len(t) <= len(big) and (t[r:] + t[:r]) in bb[:len(big) + len(t) - 1]:
                return True
    return False


LEMMA_W = [0, 0]      # [single-side waves seen, of which r_k contains a rotation of r_j^{+-1}]


def classify(dual, triple=None):
    words = dual.split(',')
    edges, loops = dual_graph(words)
    verts = sorted(set([a for e in edges for a in e]) | set(range(6)))
    single_own = single_other = multi = 0
    for v in range(6):
        rest = [u for u in verts if u != v]
        comps = components(rest, [e for e in edges if v not in e])
        if len(comps) <= 1:
            continue
        sizes = [len(c) for c in comps]
        if 1 in sizes:
            for c in comps:
                if len(c) == 1:
                    if c[0] == v ^ 1:
                        single_own += 1
                    else:
                        single_other += 1
                        if triple is not None:
                            # Lemma W: side u = c[0] of curve j only meets side v of curve k (j != k)
                            rj, rk = triple[c[0] >> 1], triple[v >> 1]
                            LEMMA_W[0] += 1
                            LEMMA_W[1] += has_rotation(rk, rj)
        else:
            multi += 1
    return loops, single_own, single_other, multi


def main():
    emb = [ln.rstrip('\n').split('\t') for ln in open(sys.argv[1]) if ln.strip()]
    summ = [ln.split() for ln in open(sys.argv[2]) if ln.strip()]
    stuck = set(ln.split()[1] for ln in open(sys.argv[3]) if ln.strip())
    pos = 0
    table = Counter()
    examples = {}
    for s in summ:
        name, key = s[0], s[1]
        n = int(s[s.index('embeddings') + 1])
        rows = emb[pos:pos + n]
        pos += n
        kinds = Counter()
        for tr, wit, verdict, dual in rows:
            loops, so, sx, mu = classify(dual, tr.split(','))
            if verdict == 'WAVE_FREE':
                assert loops == 0 and so == sx == mu == 0
                kinds['wave_free'] += 1
                continue
            assert loops or so or sx or mu, 'HAS_WAVE without loop or cut vertex'
            if loops:
                kinds['loop'] += 1
            if so:
                kinds['single_own'] += 1
            if sx:
                kinds['single_other'] += 1
            if mu and not (so or sx or loops):
                kinds['multi_only'] += 1
        cls = 'stuck' if key in stuck else 'descending'
        typ = ('single_other' if kinds['single_other'] else 'single_own' if kinds['single_own'] else
               'loop' if kinds['loop'] else 'multi_only')
        table[(cls, typ)] += 1
        examples.setdefault((cls, typ), (name, key, dict(kinds)))
    assert pos == len(emb), (pos, len(emb))
    print('Lemma W check: single-side waves (side of curve j meeting only one side of curve k != j):', LEMMA_W[0],
          '; r_k contains a cyclic rotation of r_j^(+-1):', LEMMA_W[1])
    print('orbit class / best wave type available at some minimal representative (single_other > single_own > loop > multi_only):')
    for k in sorted(table):
        print(' ', k[0], k[1], table[k], 'e.g.', examples[k])


if __name__ == '__main__':
    main()
