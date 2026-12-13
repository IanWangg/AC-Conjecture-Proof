#!/usr/bin/env python3
"""Round 28 `charp`: splitting a dehomogenised CRT chart of King's ideal over F_p along the
self-odd ideal  s = (W_c : vertex class c has a node triad (a,a,a) with t(a) = -1).

Algebra (report §3).  Let R = F_p[x]/I (the chart) and s = (W_c, c in SO) R.
 * (free)   R/s = F_p[x]/(I + s): the part of the chart where every self-odd class vanishes.
 * (sq)     If s ⊆ I + s^2 (tested by reducing every W_c, c in SO, modulo a basis of I + s^2), then
            s = s^2 in R, so s = (e) for an idempotent e and R = R/s x R[e^-1] exactly (CRT);
            more generally, if s^k ⊆ I + s^(k+1), then R = R/s^k x R[e^-1].
 * (rab c)  R[W_c^-1] = F_p[x,y]/(I + (1 - y W_c)): the locus W_c != 0.  R[e^-1] embeds into the
            product of the R[W_c^-1], c in SO, because the W_c generate the unit ideal of R[e^-1].
Hence, if (sq) holds, a polynomial f lies in I iff f lies in I + s and in I + (1 - y W_c) for every
c in SO.  No information is lost: nilpotents are kept on both sides.

Every mode reduces the state-sum differences TV(X) - TV(B^3) (B^3 = V2_2_thick) of the chart file.

  python3 -B experiments/round28_charp_split.py <chart.sing> <mode> <outdir> --so W25,W28,...
          mode: free | sq | sqk:<k> | cover:<Wc,...> | wc1:<Wc> | wc1y:<Wc> | rab:<Wc> | rabset:<Wc1+Wc2+...>
          [--timeout s] [--memkb k] [--points]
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
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chart")
    ap.add_argument("mode")
    ap.add_argument("outdir")
    ap.add_argument("--so", required=True)
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--memkb", type=int, default=2900000)
    ap.add_argument("--points", action="store_true", help="zero-dim: vdim, radical vdim, minimal primes")
    ap.add_argument("--engine", default="slimgb")
    ap.add_argument("--zero", default="", help="wc1y: W-variables set to 0")
    ap.add_argument("--inv", default="", help="wc1y: one more W-variable to invert")
    ap.add_argument("--winv", default="w0", help="wc1y: the weight to invert (w0 = the chart's dehomogenising weight)")
    ap.add_argument("--tag", default="", help="suffix for output names")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    so = a.so.split(",")
    txt = open(a.chart).read()
    names = re.search(r'string ALLNAMES = "([^"]*)"', txt).group(1).split(",")
    ringline = re.search(r"ring r = (\d+), \(([^)]*)\), dp;", txt)
    ch, vars_ = ringline.group(1), ringline.group(2)
    base = os.path.basename(a.chart).replace(".sing", "")
    tag = base + "_" + a.mode.replace(":", "_").replace("+", "p") + (("_" + a.tag) if a.tag else "")
    gbf = os.path.join(a.outdir, tag + ".gb")
    L = ['LIB "primdec.lib";', '< "%s";' % os.path.abspath(a.chart), "option(redSB);"]
    sid = "ideal S = " + ",".join(so) + ";"
    L.append(sid)
    if a.mode == "free":
        L += ["ideal J = I + S;"]
    elif a.mode == "sq" or a.mode.startswith("sqk:"):
        k = 1 if a.mode == "sq" else int(a.mode.split(":")[1])
        L += ["ideal J = I + S^%d;" % (k + 1)]
    elif a.mode.startswith("cover:"):
        L += ["ideal J = I + ideal(%s);" % a.mode.split(":")[1]]
    elif a.mode.startswith("wc1:"):
        # weight-free chart file: W_c = 1, then invert w0 (Rabinowitsch in a ring with yy)
        wc = a.mode.split(":")[1]
        L += ["ideal J0 = I + ideal(%s - 1);" % wc, "int t00 = rtimer;", "ideal G0 = %s(J0);" % a.engine,
              'print("@@GB0 " + string(size(G0)) + " " + string(dim(G0)) + " " + string(rtimer - t00));',
              'if (dim(G0) == 0) { print("@@VDIM0 " + string(vdim(G0))); }',
              'write(":w %s", G0);' % (gbf + "0"),
              "ring r2 = %s, (%s, yy), dp;" % (ch, vars_), "option(redSB);", "ideal G0 = imap(r, G0);",
              "ideal S = imap(r, S);"]
        for nm in names:
            L.append("poly %s = imap(r, %s);" % (nm, nm))
        L += ["ideal J = G0 + ideal(1 - yy*w0);"]
    elif a.mode.startswith("wc1y:"):
        # as wc1, but W_c = 1 and the inversion of w0 enter one Groebner basis computation.
        # --zero X1,X2,..: also set these W to 0 (a piece R/s_X of a finer idempotent splitting);
        # --inv Y: also invert Y (variable zz)
        wc = a.mode.split(":")[1]
        L += ["ring r2 = %s, (%s, yy, zz), dp;" % (ch, vars_), "option(redSB);", "ideal I = imap(r, I);",
              "ideal S = imap(r, S);"]
        for nm in names:
            L.append("poly %s = imap(r, %s);" % (nm, nm))
        extra = ["%s - 1" % wc, "1 - yy*%s" % a.winv]
        if a.zero:
            extra += a.zero.split(",")
        if a.inv:
            extra.append("1 - zz*%s" % a.inv)
        L += ["ideal J = I + ideal(%s);" % ", ".join(extra)]
    elif a.mode.startswith("rab:") or a.mode.startswith("rabset:"):
        wc = a.mode.split(":")[1].replace("+", "*") if a.mode.startswith("rab:") else None
        if a.mode.startswith("rabset:"):
            wc = "*".join(a.mode.split(":")[1].split("+"))
        L += ["ring r2 = %s, (%s, yy), dp;" % (ch, vars_), "option(redSB);", "ideal I = imap(r, I);",
              "ideal S = imap(r, S);"]
        for nm in names:
            L.append("poly %s = imap(r, %s);" % (nm, nm))
        L += ["ideal J = I + ideal(1 - yy*(%s));" % wc]
    else:
        raise SystemExit("unknown mode")
    L += ["int t0 = rtimer;", "ideal G = %s(J);" % a.engine,
          'print("@@GB " + string(size(G)) + " " + string(dim(G)) + " " + string(rtimer - t0));',
          'write(":w %s", G);' % gbf]
    if a.mode == "sq" or a.mode.startswith("sqk:"):
        k = 1 if a.mode == "sq" else int(a.mode.split(":")[1])
        L += ["ideal Sk = S^%d;" % k, "int ii; int nz = 0;",
              "for (ii = 1; ii <= ncols(Sk); ii++) { if (reduce(Sk[ii], G) != 0) { nz++; } }",
              'print("@@SQ notcontained " + string(nz) + " of " + string(ncols(Sk)));']
    elif a.mode.startswith("cover:"):
        L += ["int ii; int nz = 0;", "for (ii = 1; ii <= ncols(S); ii++) { if (reduce(S[ii], G) != 0) { nz++; } }",
              'print("@@COVER notcontained " + string(nz) + " of " + string(ncols(S)));']
    else:
        L += ['print("@@SOZERO " + string(size(reduce(S, G))));']
    L.append('print("@@REFZERO " + string(reduce(%s, G) == 0));' % REF)
    for nm in names:
        if nm != REF:
            L.append('print("@@DIFF %s " + string(reduce(%s - %s, G) == 0) + " " + string(reduce(%s, G) == 0));'
                     % (nm, nm, REF, nm))
    if a.points:
        L += ["if (dim(G) == 0) {", '  print("@@VDIM " + string(vdim(G)));',
              "  ideal Rd = radical(G); Rd = std(Rd);", '  print("@@RADVDIM " + string(vdim(Rd)));',
              "  list mp = minAssGTZ(G);", '  print("@@NMIN " + string(size(mp)));',
              "  int jj; for (jj = 1; jj <= size(mp); jj++) { ideal P = std(mp[jj]);",
              '    print("@@PRIME " + string(jj) + " vdim " + string(vdim(P)) + " : " + string(P)); }',
              "}"]
    L.append("quit;")
    script = os.path.join(a.outdir, tag + ".run.sing")
    open(script, "w").write("\n".join(L) + "\n")
    t0 = time.time()
    res = {"tag": tag, "chart": base, "mode": a.mode, "so": so, "zero": a.zero, "inv": a.inv}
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
        res.update(status="NO_GB", tail=out[-300:])
        print(json.dumps(res))
        return
    res["gb_size"], res["dim"] = int(m.group(1)), int(m.group(2))
    mm = re.search(r"@@SQ notcontained (\d+) of (\d+)", out)
    if mm:
        res["sq_not_contained"] = int(mm.group(1))
        res["sq_total"] = int(mm.group(2))
    mm = re.search(r"@@COVER notcontained (\d+) of (\d+)", out)
    if mm:
        res["cover_not_contained"] = int(mm.group(1))
    mm = re.search(r"@@GB0 (\d+) (-?\d+) (\d+)", out)
    if mm:
        res["gb0_size"], res["dim0"], res["gb0_sec"] = int(mm.group(1)), int(mm.group(2)), int(mm.group(3))
    mm = re.search(r"@@VDIM0 (\d+)", out)
    if mm:
        res["vdim0"] = int(mm.group(1))
    mm = re.search(r"@@SOZERO (\d+)", out)
    if mm:
        res["so_nonzero_mod_G"] = int(mm.group(1))
    res["ref_zero"] = "@@REFZERO 1" in out
    diffs = {x.group(1): (x.group(2) == "1", x.group(3) == "1") for x in re.finditer(r"@@DIFF (\S+) (\d) (\d)", out)}
    res["n_diffs"] = len(diffs)
    res["nonzero_diffs"] = sorted(k for k, (z, _) in diffs.items() if not z)
    for key in ("VDIM", "RADVDIM", "NMIN"):
        mm = re.search(r"@@%s (\d+)" % key, out)
        if mm:
            res[key.lower()] = int(mm.group(1))
    prs = re.findall(r"@@PRIME (\d+) vdim (-?\d+) : (.*)", out)
    if prs:
        res["primes"] = [(int(i), int(v), p[:600]) for i, v, p in prs]
    res["singular_error"] = "? " in out
    res["status"] = "OK" if not res["singular_error"] and len(diffs) == len(names) - 1 else "INCOMPLETE"
    print(json.dumps(res))


if __name__ == "__main__":
    main()
