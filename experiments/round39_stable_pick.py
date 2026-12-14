#!/usr/bin/env python3
"""Round 39 `stable`: pick start sets / summarise residual files (research/round-39-stable.md).

  python3 -B round39_stable_pick.py pick RESFILE OUT.lt --twmax T [--twmin T] [--n N] [--anneal]
      RESFILE lines "tw V resid ... code" (resid39 resid: "tw V resid alive len code"; anneal dumps: "tw V resid code");
      writes the N classes with the smallest residual among twmin <= tw <= twmax as lt lines "tw V code".
  python3 -B round39_stable_pick.py table RESFILE [RESFILE ...] [--anneal]
      per twist: classes, min, quartiles, max of the residual (and the number of zeros).
"""
import sys
from collections import defaultdict


def parse(fn, anneal):
    for ln in open(fn):
        p = ln.split()
        if len(p) < 6:
            continue
        tw, V, r = int(p[0]), int(p[1]), int(p[2])
        code = " ".join(p[3:] if anneal else p[5:])
        yield tw, V, r, code


def main():
    mode = sys.argv[1]
    args = sys.argv[2:]
    opt = {}
    pos = []
    i = 0
    while i < len(args):
        if args[i].startswith("--"):
            if args[i] == "--anneal":
                opt["anneal"] = True
                i += 1
            else:
                opt[args[i][2:]] = args[i + 1]
                i += 2
        else:
            pos.append(args[i])
            i += 1
    if mode == "pick":
        fn, out = pos
        rows = [(r, V, tw, code) for tw, V, r, code in parse(fn, opt.get("anneal"))]
        lo, hi = int(opt.get("twmin", 1)), int(opt["twmax"])
        rows = sorted(set(x for x in rows if lo <= x[2] <= hi))
        n = int(opt.get("n", len(rows)))
        with open(out, "w") as f:
            for r, V, tw, code in rows[:n]:
                f.write("%d %d %s\n" % (tw, V, code))
        print("picked %d of %d (resid %s..%s)" % (min(n, len(rows)), len(rows), rows[0][0] if rows else "-",
                                                  rows[min(n, len(rows)) - 1][0] if rows else "-"))
    elif mode == "table":
        for fn in pos:
            d = defaultdict(list)
            for tw, V, r, code in parse(fn, opt.get("anneal")):
                d[tw].append(r)
            print(fn)
            for tw in sorted(d):
                v = sorted(d[tw])
                q = lambda f: v[min(len(v) - 1, int(f * len(v)))]  # noqa: E731
                print("  tw=%d n=%d zero=%d min=%d q25=%d median=%d q75=%d max=%d" % (
                    tw, len(v), v.count(0), v[0], q(0.25), q(0.5), q(0.75), v[-1]))


if __name__ == "__main__":
    main()
