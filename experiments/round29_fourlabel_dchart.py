#!/usr/bin/env python3
"""Round 29 `fourlabel`: D(W_c)-charts of King's ideal (weight-free CRT chart) over F_p or Z.

For a weight-free chart A = k[W, w]/I_A (file written by round26_nilpotent_gen.py with all weights
free) and a vertex class c, the D(W_c)-chart is A/(W_c - 1).  By Round 26 Lemma H (relation N gives
W_c in (w) + I) the weights generate the unit ideal there, so A/(W_c - 1) is covered by its
localisations at the w_x, and by the grading lemma of Round 28 (report §3.1(3)) it equals
R[W_c^-1] for every dehomogenised chart R = A/(w_x - 1) at once (for chi-homogeneous f).  No
weight is inverted here, so one Groebner basis covers all weight normalisations.

Modes
  dchart:<Wc>      GB of I + (Wc - 1) [+ --zero classes set to 0] [+ --extra polynomials]
  free             GB of I + (SO)                  (self-odd-free part)
  cover:<list>     GB of I + (list), test SO ⊆ it  (cover)
  sq               GB of I + SO^2, test SO ⊆ it    (idempotence)
  zconst:<Wc>      over Z: GB of I + (Wc - 1), print the constants (the generator N of the
                   intersection with Z), no reductions

The test differences TV(X) - TV(B^3), B^3 = V2_2_thick, are reduced for every state sum in the
file except those named in --skip (default: Y9, whose 4-label state sum is 27 MB).

  python3 -B round29_fourlabel_dchart.py <chart.sing> <mode> <outdir> --so W85,... [--zero ...]
         [--extra "poly1;poly2"] [--timeout s] [--memkb k] [--points] [--engine slimgb|std]
"""
import argparse
import json
import os
import re
import resource
import subprocess
import time

REF = "TV_V2_2_thick"


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(max(0, 10 - os.nice(0)))   # total niceness 10 (no double nice)
    return f


def strip_chart(path, skip, outdir, integer=False):
    """copy of the chart without the skipped state sums (and over Z if integer)."""
    txt = open(path).read()
    base = os.path.basename(path).replace(".sing", "")
    lines = txt.split("\n")
    out = []
    names = None
    for ln in lines:
        m = re.match(r"poly (TV_\S+) = ", ln)
        if m and m.group(1) in skip:
            continue
        if ln.startswith("string ALLNAMES"):
            names = re.search(r'"([^"]*)"', ln).group(1).split(",")
            names = [n for n in names if n not in skip]
            ln = 'string ALLNAMES = "%s";' % ",".join(names)
        if integer and ln.startswith("ring r = "):
            ln = re.sub(r"^ring r = \d+, ", "ring r = integer, ", ln)
        out.append(ln)
    tag = "_Z" if integer else ""
    p2 = os.path.join(outdir, base + "_stripped%s.sing" % tag)
    open(p2, "w").write("\n".join(out))
    return p2, names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("mode")
    ap.add_argument("outdir")
    ap.add_argument("--so", required=True)
    ap.add_argument("--zero", default="")
    ap.add_argument("--extra", default="", help="extra generators, ';'-separated Singular polynomials")
    ap.add_argument("--extrafile", default="", help="file of extra generators (';'-separated), e.g. the null "
                    "generators W_K*B(tau) of round29_fourlabel_bconst.py --nullgens")
    ap.add_argument("--skip", default="TV_Y9_AK4_FM")
    ap.add_argument("--inv", default="", help="comma-separated polynomials to invert (Rabinowitsch variables yy1..)")
    ap.add_argument("--timeout", type=int, default=3600)
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--points", action="store_true")
    ap.add_argument("--engine", default="slimgb")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    so = [x for x in a.so.split(",") if x]
    skip = set(x for x in a.skip.split(",") if x)
    integer = a.mode.startswith("zconst:")
    chart, names = strip_chart(a.chart, skip, a.outdir, integer=integer)
    base = os.path.basename(a.chart).replace(".sing", "")
    tag = base + "_" + a.mode.replace(":", "_").replace(",", "+") + (("_" + a.tag) if a.tag else "")
    gbf = os.path.join(a.outdir, tag + ".gb")
    L = ['LIB "primdec.lib";', '< "%s";' % os.path.abspath(chart), "option(redSB);"]
    L.append("ideal S = " + ",".join(so) + ";")
    extra = []
    if a.zero:
        extra += a.zero.split(",")
    if a.extra:
        extra += [x for x in a.extra.split(";") if x.strip()]
    if a.mode.startswith("dchart:") or integer:
        wc = a.mode.split(":")[1]
        J = ["%s - 1" % wc] + extra
    elif a.mode == "free":
        J = so + extra
    elif a.mode.startswith("cover:"):
        J = a.mode.split(":")[1].split(",") + extra
    elif a.mode == "sq":
        J = extra
    else:
        raise SystemExit("unknown mode")
    if a.inv:
        invs = [x for x in a.inv.split(",") if x]
        m_ = re.search(r"ring r = (\S+), \(([^)]*)\), dp;", open(chart).read())
        ys = ["yy%d" % (i + 1) for i in range(len(invs))]
        L += ["ring r2 = %s, (%s, %s), dp;" % (m_.group(1), m_.group(2), ",".join(ys)), "option(redSB);",
              "ideal I = imap(r, I);", "ideal S = imap(r, S);"]
        for nm in names:
            L.append("poly %s = imap(r, %s);" % (nm, nm))
        J = J + ["1 - %s*(%s)" % (y, x) for y, x in zip(ys, invs)]
    if a.mode == "sq":
        L.append("ideal J = I + S^2" + (" + ideal(%s)" % ", ".join(J) if J else "") + ";")
    else:
        L.append("ideal J = I + ideal(%s);" % ", ".join(J))
    if a.extrafile:
        gens = [g.strip() for g in open(a.extrafile).read().split(";") if g.strip()]
        L.append("ideal NG = " + ",\n".join(gens) + ";")
        L.append("J = J + NG;")
        res_extra = len(gens)
    L += ["int t0 = rtimer;", "ideal G = %s(J);" % (a.engine if not integer else "std"),
          'print("@@GB " + string(size(G)) + " " + string(dim(G)) + " " + string(rtimer - t0));',
          'write(":w %s", G);' % gbf]
    if integer:
        L += ["int ii;", "for (ii = 1; ii <= size(G); ii++) { if (deg(G[ii]) <= 0) { print(\"@@CONST \" + string(G[ii])); } }",
              "quit;"]
    else:
        L += ['if (dim(G) == 0) { print("@@VDIM " + string(vdim(G))); }']
        if a.mode.startswith("cover:") or a.mode == "sq":
            L += ["int ii; int nz = 0;",
                  "for (ii = 1; ii <= ncols(S); ii++) { if (reduce(S[ii], G) != 0) { nz++; print(\"@@NOTIN \" + string(S[ii])); } }",
                  'print("@@NOTCONTAINED " + string(nz) + " of " + string(ncols(S)));']
        else:
            L += ["int ii;", "for (ii = 1; ii <= ncols(S); ii++) { if (reduce(S[ii], G) != 0) { print(\"@@SONZ \" + string(S[ii])); } }"]
        L.append('print("@@REFZERO " + string(reduce(%s, G) == 0));' % REF)
        for nm in names:
            if nm != REF:
                L.append('print("@@DIFF %s " + string(reduce(%s - %s, G) == 0) + " " + string(reduce(%s, G) == 0));'
                         % (nm, nm, REF, nm))
        if a.points:
            L += ["if (dim(G) == 0) {",
                  "  ideal Rd = radical(G); Rd = std(Rd);", '  print("@@RADVDIM " + string(vdim(Rd)));',
                  "  list mp = minAssGTZ(G);", '  print("@@NMIN " + string(size(mp)));',
                  "  int jj; for (jj = 1; jj <= size(mp); jj++) { ideal P = std(mp[jj]);",
                  '    print("@@PRIME " + string(jj) + " vdim " + string(vdim(P)) + " : " + string(P)); }',
                  "}"]
        L.append("quit;")
    script = os.path.join(a.outdir, tag + ".run.sing")
    open(script, "w").write("\n".join(L) + "\n")
    t0 = time.time()
    res = {"tag": tag, "chart": base, "mode": a.mode, "zero": a.zero, "extra": a.extra, "engine": a.engine,
           "extrafile": a.extrafile}
    try:
        pr = subprocess.run(["Singular", "-q", "--no-warn", script], capture_output=True, text=True,
                            timeout=a.timeout, preexec_fn=limits(a.memkb))
        out = pr.stdout + pr.stderr
    except subprocess.TimeoutExpired:
        res.update(status="TIMEOUT", seconds=round(time.time() - t0, 1))
        print(json.dumps(res))
        return
    open(os.path.join(a.outdir, tag + ".out"), "w").write(out)
    res["seconds"] = round(time.time() - t0, 1)
    m = re.search(r"@@GB (\d+) (-?\d+) (\d+)", out)
    if not m:
        res.update(status="NO_GB", tail=out[-400:])
        print(json.dumps(res))
        return
    res["gb_size"], res["dim"], res["gb_sec"] = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if integer:
        res["constants"] = re.findall(r"@@CONST (\S+)", out)
        res["status"] = "OK"
        print(json.dumps(res))
        return
    mm = re.search(r"@@VDIM (\d+)", out)
    if mm:
        res["vdim"] = int(mm.group(1))
    mm = re.search(r"@@NOTCONTAINED (\d+) of (\d+)", out)
    if mm:
        res["not_contained"] = int(mm.group(1))
        res["notin"] = re.findall(r"@@NOTIN (\S+)", out)
    res["so_nonzero"] = re.findall(r"@@SONZ (\S+)", out)
    res["ref_zero"] = "@@REFZERO 1" in out
    diffs = {x.group(1): (x.group(2) == "1", x.group(3) == "1") for x in re.finditer(r"@@DIFF (\S+) (\d) (\d)", out)}
    res["n_diffs"] = len(diffs)
    res["nonzero_diffs"] = sorted(k for k, (z, _) in diffs.items() if not z)
    for key in ("RADVDIM", "NMIN"):
        mm = re.search(r"@@%s (\d+)" % key, out)
        if mm:
            res[key.lower()] = int(mm.group(1))
    prs = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
    if prs:
        res["primes"] = [(int(i), int(v), p[:300]) for i, v, p in prs]
    res["singular_error"] = "? " in out
    res["status"] = "OK" if not res["singular_error"] and len(diffs) == len(names) - 1 else "INCOMPLETE"
    print(json.dumps(res))


if __name__ == "__main__":
    main()
