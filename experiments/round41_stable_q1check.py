#!/usr/bin/env python3
"""Round 41 `stable` (research/round-41-stable.md, section 1): independent checker for the certificates that the
contractible special polyhedra with V = 5 outside B^3's cap-6 component 3-deform to a point.

Manifest lines (one per class; the code is Round 35's canonical code, as in the lt files):
  UNTW code=<code>                       the class is untwisted: checked here with Round 25's Poly (faces, twisted),
                                         and pi_1 = 1 by Tietze eliminations on Round 25's cellular presentation
                                         (chi = 1 is checked with Round 27's SP).  Then its thickening is a
                                         contractible 3-manifold, a ball (Perelman), so P /^ B^3 \\_ pt.
  FREE code=<code>                       a FREECERT line with this code is accepted by round38_stable_freecheck.check:
                                         Gamma(P) = (Z/2)^{*tw}, so P /^ O(P) \\_ pt (round-36-orbifold Theorem 1.3').
  PATH path=<file> end=<c,c,...> code=<code>   the path file (slot encoding, stepK_KIND, as round35_stable_mm --path)
                                         starts at a polyhedron with canonical code <code> and ends at one with code
                                         <end> (Round 32's Python canon), every step is confirmed in both directions
                                         exactly as round33_stable_pathverify.py does it (forward moves with all slot
                                         orderings, inverse moves by pattern matching), every polyhedron on the way
                                         is validated and has chi = 1, H_* = 0 (Round 27's SP); and <end> is FREE (an
                                         accepted FREECERT) or untwisted.  T, N and their inverses are 3-deformations.
--negctl: FREECERTs are replayed with their first step dropped (freecheck's negative control), path files lose their
last step, and UNTW lines are checked against the code of the next non-UNTW line; every line must then be rejected.

  python3 -B round41_stable_q1check.py MANIFEST[.gz] FREECERTFILE[.gz] ... [--base DIR] [--negctl]
  (--base: the directory holding the path files named in the manifest, e.g. the unpacked
   certificates/round41_stable_q1_paths.tar.gz; default: the manifest's directory)
"""
import gzip
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round38_stable_freecheck as FC  # noqa: E402
from round33_stable_pathverify import read_path  # noqa: E402
from round32_stable_moves import canon, inverse_moves  # noqa: E402
from round32_stable_pathcheck import all_forward  # noqa: E402
from round27_nullsector_core import SP  # noqa: E402


def code_of(P):
    """Round 32's canon() as a flat string (the vertex invariant is a tuple of pairs), = Round 35's C++ code_str."""
    out = []
    for x in canon(P):
        out.extend(x if isinstance(x, tuple) else [x])
    return " ".join(str(x) for x in out)


def tietze_trivial(g, rels):
    """pi_1 = 1 by eliminating generators that occur exactly once in some relator (free and cyclic reduction)."""
    def red(w):
        o = []
        for x in w:
            if o and o[-1] == -x:
                o.pop()
            else:
                o.append(x)
        while len(o) >= 2 and o[0] == -o[-1]:
            o = o[1:-1]
        return o
    rels = [red(list(r)) for r in rels]
    alive = set(range(1, g + 1))
    while alive:
        rels = [r for r in rels if r]
        best = None
        for i, r in enumerate(rels):
            cnt = {}
            for x in r:
                cnt[abs(x)] = cnt.get(abs(x), 0) + 1
            for x, c in cnt.items():
                if c == 1 and (best is None or len(r) < len(rels[best[0]])):
                    best = (i, x)
        if best is None:
            return False
        i, x = best
        r = rels.pop(i)
        p = [j for j, y in enumerate(r) if abs(y) == x][0]
        rot = r[p:] + r[:p]
        e, w = (1 if rot[0] > 0 else -1), rot[1:]
        val = [-y for y in reversed(w)] if e == 1 else w
        vinv = [-y for y in reversed(val)]
        new = []
        for s in rels:
            t = []
            for y in s:
                t.extend(val if y == x else vinv if y == -x else [y])
            new.append(red(t))
            if len(new[-1]) > 5000:
                return False
        rels = new
        alive.discard(x)
    return not [r for r in rels if r]


def untwisted_contractible(code):
    P = FC.decode(code)
    if sum(P.twisted()) != 0:
        return False, "twisted cells present"
    S = SP(P.matveev_code())
    if S.chi != 1:
        return False, "chi != 1"
    g, rels = P.presentation()
    if not tietze_trivial(g, rels):
        return False, "pi_1 = 1 not shown by Tietze"
    return True, ""


def check_path(fn, code, end, negctl):
    steps = read_path(fn)
    if negctl:
        steps = steps[:-1]
    for k in range(len(steps)):
        nm, Q = steps[k]
        Q.validate()
        S = SP(Q.matveev_code())
        if not (S.chi == 1 and S.homology() == (0, [], 0)):
            return False, "step %d not acyclic" % k
        if k == 0:
            continue
        P = steps[k - 1][1]
        kind = nm.split("_", 1)[1]
        cP, cQ = canon(P), canon(Q)
        if kind in ('T', 'N', 'L'):
            fw = cQ in set(canon(R) for R in all_forward(P, kind))
            bw = cP in set(canon(R) for _, R in inverse_moves(Q, kind + 'inv'))
        elif kind in ('Tinv', 'Ninv', 'Linv'):
            fw = cQ in set(canon(R) for _, R in inverse_moves(P, kind))
            bw = cP in set(canon(R) for R in all_forward(Q, kind[0]))
        else:
            return False, "unknown move %s" % kind
        if not (fw and bw):
            return False, "step %d (%s) not confirmed" % (k, kind)
    if code_of(steps[0][1]) != code:
        return False, "start code differs"
    if code_of(steps[-1][1]) != end:
        return False, "end code differs"
    return True, "%d moves %s" % (len(steps) - 1, " ".join(nm.split("_", 1)[1] for nm, _ in steps[1:]))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    neg = "--negctl" in sys.argv
    base = None
    if "--base" in sys.argv:
        base = sys.argv[sys.argv.index("--base") + 1]
        args = [a for a in args if a != base]
    man, certfiles = args[0], args[1:]
    base = base or os.path.dirname(os.path.abspath(man))
    free = set()
    ncert = 0
    for fn in certfiles:
        for line in (gzip.open(fn, "rt") if fn.endswith(".gz") else open(fn)):
            if line.startswith("FREECERT"):
                ncert += 1
                ok, _ = FC.check(line.rstrip("\n"), neg)
                if ok:
                    free.add(line.split(" code=")[1].strip())
    mf = gzip.open(man, "rt") if man.endswith(".gz") else open(man)
    lines = [ln.rstrip("\n") for ln in mf if ln.strip() and not ln.startswith("#")]
    tally = {}
    acc = 0
    for i, ln in enumerate(lines):
        kind = ln.split()[0]
        code = ln.split(" code=")[1].strip()
        if kind == "UNTW":
            c = code
            if neg:  # the code of the next line that is not an UNTW line (a twisted class)
                c = None
                for j in range(1, len(lines) + 1):
                    ln2 = lines[(i + j) % len(lines)]
                    if not ln2.startswith("UNTW"):
                        c = ln2.split(" code=")[1].strip()
                        break
            ok, msg = untwisted_contractible(c) if c else (False, "no control")
        elif kind == "FREE":
            ok, msg = (code in free), "no accepted FREECERT"
        elif kind == "PATH":
            kv = dict(t.split("=", 1) for t in ln.split(" code=")[0].split()[1:])
            end = kv["end"].replace(",", " ")
            ok, msg = check_path(os.path.join(base, kv["path"]), code, end, neg)
            if ok:
                if end in free:
                    msg += "; end FREE"
                else:
                    ok2, msg2 = untwisted_contractible(end)
                    ok = ok2
                    msg += "; end " + ("untwisted" if ok2 else "neither FREE nor untwisted (" + msg2 + ")")
        else:
            ok, msg = False, "unknown kind"
        acc += ok
        tally[(kind, ok)] = tally.get((kind, ok), 0) + 1
        if not ok and not neg:
            print("REJECTED line %d (%s): %s" % (i + 1, kind, msg))
    print("%s: %d lines, %d accepted%s; %d FREECERT lines, %d accepted; by kind: %s" % (
        os.path.basename(man), len(lines), acc, " (NEGATIVE CONTROL)" if neg else "", ncert, len(free),
        ", ".join("%s %s: %d" % (k, "ok" if o else "rejected", n) for (k, o), n in sorted(tally.items()))))


if __name__ == "__main__":
    main()
