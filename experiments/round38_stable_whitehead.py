#!/usr/bin/env python3
"""Round 38 `stable`: Whitehead primitivity test for the one-relator cover presentations left OPEN by
round38_stable_gapfree.g (research/round-38-stable.md, section 1.4).

For a record [name, tw, "OPEN", ., ., n, 1, [r]] (GAP's simplification of pi_1(P~) to n generators and one relator
r), greedy Whitehead reduction of the cyclic word r in F_n: if it reaches length 1, r is primitive (an automorphism
of F_n sends it to a generator), so pi_1(P~) = F_n / <<r>> is free of rank n - 1, and by round-36-orbifold
Theorem 1.3' (i) => (ii) Gamma(P) = (Z/2)^{*tw}.  (Getting stuck proves nothing here.)
Every accepted move is re-applied by explicit substitution and free/cyclic reduction (the length change is first
predicted by the gap formula, then confirmed on the actual image).  The output lists the moves; --replay re-checks
an output file by applying the listed automorphisms to the input relators from scratch.

  python3 -B round38_stable_whitehead.py GAPOUT [--out FILE]
  python3 -B round38_stable_whitehead.py GAPOUT --replay FILE
"""
import ast
import itertools
import sys


def records(fn):
    buf, out = "", []
    for line in open(fn):
        if line.startswith("[") and buf:
            out.append(ast.literal_eval(buf))
            buf = ""
        buf += line.strip() + " "
    if buf.strip():
        out.append(ast.literal_eval(buf))
    return out


def word(ext):
    w = []
    for g, e in zip(ext[0::2], ext[1::2]):
        w.extend([g if e > 0 else -g] * abs(e))
    return w


def red(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def cyc(w):
    w = red(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def apply(a, A, w):
    out = []
    for y in w:
        if abs(y) == abs(a):
            out.append(y)
            continue
        if -y in A:
            out.append(-a)
        out.append(y)
        if y in A:
            out.append(a)
    return cyc(out)


def delta(a, A, w):
    """predicted change of the cyclic length (w cyclically reduced)."""
    m = len(w)
    s = [1 if y in A else 0 for y in w]
    p = [1 if -y in A else 0 for y in w]
    d = sum(s[i] + p[i] for i in range(m) if abs(w[i]) != abs(a))
    d -= 2 * sum(1 for i in range(m) if s[i] and p[(i + 1) % m])
    return d


def whitehead(w, n):
    letters = list(range(1, n + 1)) + [-x for x in range(1, n + 1)]
    moves = []
    w = cyc(w)
    while len(w) > 1:
        best = None
        for a in letters:
            others = [x for x in letters if x not in (a, -a)]
            for bits in itertools.product((0, 1), repeat=len(others)):
                A = frozenset([a] + [x for x, b in zip(others, bits) if b])
                d = delta(a, A, w)
                if d < 0 and (best is None or d < best[0]):
                    best = (d, a, A)
        if best is None:
            return w, moves
        d, a, A = best
        w2 = apply(a, A, w)
        assert len(w2) - len(w) == d, (len(w2), len(w), d)
        moves.append((a, sorted(A)))
        w = w2
    return w, moves


def main():
    fn = sys.argv[1]
    recs = records(fn)
    if "--replay" in sys.argv:
        moves = {}
        for line in open(sys.argv[sys.argv.index("--replay") + 1]):
            p = line.split()
            if len(p) >= 3 and p[2] == "PRIMITIVE":
                moves[p[0]] = [] if p[3] == "moves=" else [(int(t.split(":")[0]), set(int(z) for z in t.split(":")[1].split(",")))
                                                        for t in p[3][len("moves="):].split(";")]
        ok = 0
        for r in recs:
            if r[0] in moves:
                w = cyc(word(r[7][0]))
                for a, A in moves[r[0]]:
                    letters = set(range(1, r[5] + 1)) | set(-x for x in range(1, r[5] + 1))
                    assert a in A and -a not in A and A <= letters
                    w = apply(a, A, w)
                good = len(w) == 1 and r[5] == r[1]
                ok += good
                print(r[0], "replay", "ok" if good else "FAIL", w)
        print("replayed:", ok, "of", len(moves))
        return
    out = open(sys.argv[sys.argv.index("--out") + 1], "w") if "--out" in sys.argv else sys.stdout
    for r in recs:
        if r[2] != "OPEN":
            continue
        n, nrel = r[5], r[6]
        if nrel != 1:
            out.write("%s %d SKIP relators=%d\n" % (r[0], r[1], nrel))
            continue
        w0 = cyc(word(r[7][0]))
        w, moves = whitehead(w0, n)
        verdict = "PRIMITIVE" if len(w) == 1 and n == r[1] else "STUCK"
        out.write("%s %d %s moves=%s len0=%d final=%s\n" % (r[0], r[1], verdict,
                  ";".join("%d:%s" % (a, ",".join(map(str, A))) for a, A in moves), len(w0), w))
        out.flush()


if __name__ == "__main__":
    main()
