#!/usr/bin/env python3
"""Round 25 kingtv: King's 3-deformation invariant tv_F modulo simplifying assumptions
("admissibility": 6j-symbol classes having a slot whose three wing colours form a forbidden
multiset are set to 0), optionally with the normalisations w(0) = 1 and |0 0 0; 0 0 0| = 1.

Every such computation is a computation in a QUOTIENT R/(I_F^AC + J) of King's ring, so a
difference of normal forms would separate (one-directional test); equality says nothing about
R/I_F^AC itself.

  python3 round25_kingtv_admiss.py <colourset> <rule> <workdir> [--char p] [--norm] [--timeout s]
         [--memkb k] [--json out.json] [--moves k --seed s]

rules (trivial involution, colours 0..m-1):
  none        no restriction
  unit        0 is a unit: forbid {x,0,0} (x != 0) and {x,y,0} (x != y nonzero)
  unitweak    forbid {x,0,0} (x != 0) only
  king5even   forbid {2,0,0} only (even part of King's tv_5 admissibility)
  so3_4       SO(3)_4 = integer spins of SU(2)_4 on {0,1,2}: admissible {000,011,022,111,112}
"""
import argparse
import itertools
import json
import os
import random
import resource
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, state_sum, from_matveev, poly_to_singular
from round25_kingtv_pipeline import colourset
from round25_kingtv_eval import load_polys, random_moves

SLOT_PAIRS = {0: (0, 1, 2), 1: (0, 3, 4), 2: (1, 3, 5), 3: (2, 4, 5)}  # indices into key tuple
# key tuple = colours of (0,1),(0,2),(0,3),(1,2),(1,3),(2,3)


def forbidden(rule, trip):
    t = tuple(sorted(trip))
    zeros = t.count(0)
    if rule == 'none':
        return False
    if rule == 'unitweak':
        return zeros == 2
    if rule == 'unit':
        if zeros == 2:
            return True
        if zeros == 1 and t[1] != t[2]:
            return True
        return False
    if rule == 'king5even':
        return t == (0, 0, 2)
    if rule == 'so3_4':
        return t not in {(0, 0, 0), (0, 1, 1), (0, 2, 2), (1, 1, 1), (1, 1, 2)}
    raise ValueError(rule)


def setlimits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('rule')
    ap.add_argument('workdir')
    ap.add_argument('--char', type=int, default=0)
    ap.add_argument('--norm', action='store_true')
    ap.add_argument('--timeout', type=int, default=3000)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--json', default=None)
    ap.add_argument('--moves', type=int, default=0)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--gbonly', action='store_true')
    ap.add_argument('--wvals', default=None,
                    help="substitute the weights w(orbit) = given integers (a further QUOTIENT: separation test only)")
    ap.add_argument('--tsign', default=None,
                    help="substitute t(orbit) = +-1, one sign per colour orbit (exact CRT splitting, char != 2)")
    args = ap.parse_args()
    F = colourset(args.colourset)
    if args.rule != 'none':
        assert all(F.inv[c] == c for c in F.labels), "admissibility rules implemented for trivial involution"
    allk = F.all_classes()
    zero = set()
    for k in allk:
        cols = [F.labels[i] for i in k]
        for s in range(4):
            if forbidden(args.rule, [cols[i] for i in SLOT_PAIRS[s]]):
                zero.add(k)
                break
    keep = [k for k in allk if k not in zero]
    one = set()
    fixed = {}
    VT = VarTable(F, Wclasses=keep)
    if args.norm:
        k0 = F.king_key(*([F.labels[0]] * 6))
        one = {k0}
        fixed = {VT.widx[F.worbit(F.labels[0])]: 1}
    if args.tsign:
        assert len(args.tsign) == len(VT.worbs)
        for o, sg in zip(VT.worbs, args.tsign):
            fixed[VT.tidx[o]] = 1 if sg == '+' else -1
    if args.wvals:
        vals = args.wvals.split(',')          # an entry 'x' leaves that weight free
        assert len(vals) == len(VT.worbs)
        for o, v in zip(VT.worbs, vals):
            if v != 'x':
                fixed[VT.widx[o]] = int(v)
    names = VT.names()
    gens = dedupe(king_ideal(VT, zero_classes=frozenset(zero), one_classes=frozenset(one), fixed=fixed))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    print("colourset %s rule %s norm %s tsign %s: W classes %d of %d, generators %d" % (
        args.colourset, args.rule, args.norm, args.tsign, len(keep) - len(one), len(allk), len(gstr)), flush=True)
    polys = load_polys()
    if args.moves:
        rng = random.Random(args.seed)
        extra = []
        for nm, P in polys:
            if nm.startswith('Y7') or 'thick' in nm:
                Q, hist = random_moves(P, args.moves, rng, maxV=9)
                assert Q.euler() == P.euler() and Q.homology() == P.homology()
                extra.append(("%s+%s" % (nm, "".join(hist)), Q))
        polys += extra
    sums = {}
    info = {}
    for nm, P in polys:
        TV = state_sum(P, VT, zero_classes=frozenset(zero), one_classes=frozenset(one), fixed=fixed)
        sums[nm] = poly_to_singular(TV, names)
        info[nm] = {"V": P.V, "faces": len(P.faces()), "twisted": sum(P.twisted()), "terms": len(TV)}
    tag = "%s_%s%s%s_c%d" % (args.colourset, args.rule, "_norm" if args.norm else "",
                            ("_t" + args.tsign.replace('+', 'p').replace('-', 'm')) if args.tsign else "", args.char)
    if args.wvals:
        tag += "_w" + args.wvals.replace(',', '_')
    os.makedirs(args.workdir, exist_ok=True)
    script = ["ring r = %d, (%s), dp;" % (args.char, ",".join(names)),
              "option(redSB);",
              "ideal I = " + ",\n".join(gstr) + ";",
              "int kingtvclock = timer;",
              "ideal G = std(I);",
              'print("@@GBSIZE " + string(size(G)) + " dim " + string(dim(G)) + " time " + string(timer - kingtvclock));',
              'write(":w %s", G);' % os.path.join(args.workdir, "gb_%s.txt" % tag)]
    if not args.gbonly:
        for nm in sums:
            script.append("poly p = %s;" % sums[nm])
            script.append('print("@@%s"); print(reduce(p, G)); kill p;' % nm)
    script.append("quit;")
    spath = os.path.join(args.workdir, "run_%s.sing" % tag)
    with open(spath, 'w') as fh:
        fh.write("\n".join(script) + "\n")
    t0 = time.time()
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", spath], capture_output=True, text=True,
                           timeout=args.timeout, preexec_fn=setlimits(args.memkb))
        out = p.stdout
        err = p.stderr
    except subprocess.TimeoutExpired:
        print("TIMEOUT after %d s" % args.timeout)
        return
    print("Singular wall time %.1f s" % (time.time() - t0))
    nf = {}
    cur = None
    gbinfo = None
    for line in out.splitlines():
        if line.startswith("@@GBSIZE"):
            gbinfo = line[2:]
            continue
        if line.startswith("@@"):
            cur = line[2:]
            nf[cur] = ""
        elif cur is not None:
            nf[cur] += line.strip()
    print(gbinfo)
    if "error" in out.lower() or err.strip():
        print("Singular output tail:", out[-500:], err[-500:])
    groups = {}
    for nm in sums:
        groups.setdefault(nf.get(nm, "?"), []).append(nm)
    for val, nms in groups.items():
        print("NF =", val[:300] + ("..." if len(val) > 300 else ""))
        print("     ", ", ".join(nms))
    if args.json:
        with open(args.json, 'w') as fh:
            json.dump({"colourset": args.colourset, "rule": args.rule, "norm": args.norm, "tsign": args.tsign,
                       "char": args.char, "gb": gbinfo, "normal_forms": nf, "info": info,
                       "variables": names, "n_generators": len(gstr),
                       "W_classes": {"W%d" % i: F.class_name(k) for i, k in enumerate(VT.Wclasses)}},
                      fh, indent=1)


if __name__ == '__main__':
    main()
