#!/usr/bin/env python3
"""round53_thick_levelnbr.py -- Round 53, track thick.  Written for this round.

Reading-level neighbours of the doubly minimal (DM) diagrams of an S^3 orbit (research/round-53-thick.md section 3.3).
Input: a `dm52 --dtest --list` file (one line per diagram: orbit tag, reading, embedding data, verdict WAVE / DUALMIN /
BOND / ..., ...).  For every DUALMIN (= DM) diagram with reading R0 the script lists the readings R1 = phi(R0) for the
Whitehead automorphisms phi (Round 52's set: a -> a, c -> c a / a^-1 c / a^-1 c a for c in A) with |R1| = |R0| (level
moves), identifies R1 up to signed permutations of the generators and cyclic words with the listed level-set members,
and prints the verdicts of the listed diagrams of R1.  A level neighbour all of whose diagrams have a wave is the
reading-level shadow of the diagram-level Lemma S asked for in the Round 53 plan ("a DM S^3 diagram has a level slide
to a diagram with a wave"); NO-DM marks a neighbour whose diagrams all have a wave or a reducing bond (Lemma D) but
not all a wave.  Whether the Whitehead move is realised by a handle slide of the DM diagram is NOT checked.

Usage: python3 -I -B round53_thick_levelnbr.py LIST
"""
import importlib.util
import itertools
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('shapes', os.path.join(here, 'round52_thick_shapes.py'))
sh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sh)


def signed_perms():
    out = []
    for p in itertools.permutations('xyz'):
        for s in itertools.product((False, True), repeat=3):
            m = {}
            for g, h, f in zip('xyz', p, s):
                m[g] = h.upper() if f else h
                m[g.upper()] = h if f else h.upper()
            out.append(m)
    return out


SP = signed_perms()


def canon_sp(R):
    return min(sh.canon([''.join(m[c] for c in w) for w in R]) for m in SP)


def main():
    rows = []
    for line in open(sys.argv[1]):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4:
            continue
        rows.append((f[1], f[3]))
    verd = {}
    for r, v in rows:
        verd.setdefault(canon_sp(r.split(',')), []).append(v)
    for r, v in rows:
        if v != 'DUALMIN':
            continue
        R0 = r.split(',')
        L = sum(len(w) for w in R0)
        nb = {}
        for aut in sh.AUTS:
            im = [sh.apply(aut, w) for w in R0]
            if any(not w for w in im) or sum(len(w) for w in im) != L:
                continue
            c = canon_sp(im)
            if c == canon_sp(R0):
                continue
            nb.setdefault(c, []).append(aut[0] + ':' + ''.join(sorted(aut[1])))
        print('DM reading %s (length %d): %d level neighbours up to signed permutation' % (r, L, len(nb)))
        for c, auts in sorted(nb.items()):
            vs = verd.get(c)
            tag = 'not listed' if vs is None else ' '.join('%s:%d' % (k, vs.count(k)) for k in sorted(set(vs)))
            allw = vs is not None and all(x == 'WAVE' for x in vs)
            nodm = vs is not None and all(x != 'DUALMIN' for x in vs)
            print('  %s  via %s  diagrams %s%s' % (','.join(c), auts[0], tag,
                                                  '  ALL-WAVE' if allw else ('  NO-DM' if nodm else '')))


if __name__ == '__main__':
    main()
