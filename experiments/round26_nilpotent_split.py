#!/usr/bin/env python3
"""Round 26 nilpotent: exact CRT splitting tree for a (dehomogenised) CRT component of King's ideal.

Let I be an ideal of k[x_1..x_n] (k = Q or F_p).  If a univariate polynomial p(x_i) lies in I and
p = prod_j p_j^{e_j} with pairwise coprime p_j, then (Chinese remainder theorem)
        k[x]/I  =  prod_j  k[x]/(I + (p_j^{e_j}(x_i)))
exactly (as rings; no information is lost, in particular nilpotents are preserved).  This script
searches for univariate elements of I with a DEGREE-BOUNDED slimgb (every element it returns lies
in I, so no completeness is needed), splits along the variable with the most coprime factors, and
recurses.  A node is a leaf when a full slimgb finishes within the time limit; leaves record the
reduced Groebner basis, the Krull dimension, and the normal forms of the state-sum differences.

Linear factors x_i - r with e = 1 are substituted (and x_i - r is kept in the ideal); other factors
p_j^{e_j} are added as generators.  Leaves are written to <outdir>/leaf_<path>.txt (Singular ideal),
and a JSON summary to <outdir>/tree.json.

  python3 -B round26_nilpotent_split.py <component.sing> <outdir> [--fulltime s] [--degbound d]
         [--maxdepth m] [--memkb k]
"""
import argparse
import json
import os
import re
import resource
import subprocess
import sys
import time


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def run_singular(script, path, timeout, memkb):
    with open(path, 'w') as fh:
        fh.write(script)
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", path], capture_output=True, text=True,
                           timeout=timeout, preexec_fn=limits(memkb))
        if "? error occurred" in p.stdout + p.stderr and "no more memory" not in p.stdout + p.stderr:
            # a Singular parse/runtime error must never pass silently (it would leave a node ideal unchanged)
            raise RuntimeError("Singular error in %s:\n%s" % (path, (p.stdout + p.stderr)[-2000:]))
        return p.stdout, p.returncode
    except subprocess.TimeoutExpired:
        return None, -1


def header(comp, subs, extra):
    lines = ['LIB "primdec.lib";', '< "%s";' % comp]
    for v, val in subs:
        lines.append('I = subst(I, %s, %s); I = I, %s - (%s);' % (v, val, v, val))
    for e in extra:
        lines.append('I = I, %s;' % e)
    lines.append('I = simplify(I, 2);')
    return "\n".join(lines) + "\n"


def msolve_attempt(a, comp, subs, extra, tag):
    """Write the node ideal with Singular, compute its reduced dp/grevlex basis with msolve (F4 over
    F_p; same variable order), store it as the leaf file.  Returns None on failure/timeout."""
    leaf = os.path.join(a.outdir, "leaf_%s.txt" % tag)
    ms = os.path.join(a.outdir, "node_%s.ms" % tag)
    sc = header(comp, subs, extra) + "\n".join([
        'string vs = varstr(basering);',
        'write(":w %s", vs);' % (ms + ".vars"),
        'write(":w %s", I);' % (ms + ".ideal"),
        'print("@@CHAR " + string(char(basering)));',
        'quit;']) + "\n"
    out, rc = run_singular(sc, os.path.join(a.outdir, "node_%s.sing" % tag), 600, a.memkb)
    if out is None or "@@CHAR" not in out:
        return None
    ch = int(re.search(r'@@CHAR (\d+)', out).group(1))
    if ch == 0:
        return None
    vs = open(ms + ".vars").read().strip()
    gens = open(ms + ".ideal").read().strip().replace("\n", "")
    with open(ms, 'w') as fh:
        fh.write(vs + "\n%d\n" % ch + gens.replace(",", ",\n") + "\n")
    t0 = time.time()
    try:
        p = subprocess.run([a.msolve, "-f", ms, "-o", ms + ".out", "-g", "2", "-t", "1", "-v", "0"],
                           capture_output=True, text=True, timeout=a.fulltime, preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        return None
    if p.returncode != 0 or not os.path.exists(ms + ".out"):
        return None
    txt = open(ms + ".out").read()
    body = txt[txt.index('['):txt.rindex(']') + 1].strip()[1:-1]
    polys = [x.strip().replace("\n", "") for x in body.split(',') if x.strip()]
    with open(leaf, 'w') as fh:
        fh.write(",".join(polys) + "\n")
    unit = len(polys) == 1 and re.fullmatch(r'[0-9]+', polys[0].replace(" ", "")) is not None
    # dimension: computed by Singular from the basis (cheap)
    sc2 = '< "%s";\nideal G = %s;\nattrib(G, "isSB", 1);\nprint("@@DIM " + string(dim(G)));\nquit;\n' % (
        comp, ",".join(polys))
    out2, rc2 = run_singular(sc2, os.path.join(a.outdir, "dim_%s.sing" % tag), 600, a.memkb)
    m = re.search(r'@@DIM (-?\d+)', out2 or "")
    d = -1 if unit else (int(m.group(1)) if m else None)
    return {"leaf_file": leaf, "gb_size": len(polys), "dim": d, "seconds": int(time.time() - t0), "engine": "msolve"}


def full_attempt(a, comp, subs, extra, tag):
    if a.msolve:
        r = msolve_attempt(a, comp, subs, extra, tag)
        if r is not None:
            return r
        if a.msolve_only:
            return None
    leaf = os.path.join(a.outdir, "leaf_%s.txt" % tag)
    sc = header(comp, subs, extra) + "\n".join([
        'option(redSB);',
        'int t0 = rtimer;',
        'ideal G = slimgb(I);',
        'print("@@FULL size " + string(size(G)) + " dim " + string(dim(G)) + " time " + string(rtimer - t0));',
        'write(":w %s", G);' % leaf,
        'quit;']) + "\n"
    out, rc = run_singular(sc, os.path.join(a.outdir, "full_%s.sing" % tag), a.fulltime, a.memkb)
    if out is None or "@@FULL" not in out:
        return None
    m = re.search(r'@@FULL size (\d+) dim (-?\d+) time (\d+)', out)
    return {"leaf_file": leaf, "gb_size": int(m.group(1)), "dim": int(m.group(2)), "seconds": int(m.group(3))}


def find_univariate(a, comp, subs, extra, tag, degbound):
    sc = header(comp, subs, extra) + "\n".join([
        'option(redSB);',
        'degBound = %d;' % degbound,
        'ideal H = slimgb(I);',
        'degBound = 0;',
        'int i; int j; int nv; int lastv;',
        'for (i = 1; i <= ncols(H); i++) {',
        '  nv = 0; for (j = 1; j <= nvars(basering); j++) { if (diff(H[i], var(j)) != 0) { nv++; lastv = j; } }',
        '  if (H[i] != 0 && nv == 0) { print("@@UNIT"); }',
        '  if (nv == 1 && deg(H[i]) >= 1) {',
        '    list fa = factorize(H[i]);',
        '    string s = "@@UNI " + varstr(lastv) + " " + string(size(fa[1]) - 1);',
        '    for (j = 2; j <= size(fa[1]); j++) { s = s + " ; " + string(fa[1][j]) + " ^ " + string(fa[2][j]); }',
        '    print(s); kill fa; kill s;',
        '  }',
        '}',
        'quit;']) + "\n"
    out, rc = run_singular(sc, os.path.join(a.outdir, "uni_%s.sing" % tag), a.unitime, a.memkb)
    if out is None:
        return None, False
    unit = "@@UNIT" in out
    cands = []
    for line in out.splitlines():
        if line.startswith("@@UNI "):
            parts = line[6:].split(" ; ")
            v, nf = parts[0].split()
            facs = []
            for f in parts[1:]:
                poly, e = f.rsplit(" ^ ", 1)
                facs.append((poly.strip(), int(e)))
            cands.append((v, facs))
    return cands, unit


def is_linear_in(poly, v):
    # factor of the form  c*v + d  (Singular prints e.g. "W14-1", "2*W14+1", "W14")
    return re.fullmatch(r'[-+]?(\d+\*)?%s([-+]\d+(/\d+)?)?' % re.escape(v), poly.replace(" ", "")) is not None


def root_of_linear(poly, v):
    s = poly.replace(" ", "")
    m = re.fullmatch(r'([-+]?)(\d+\*)?%s([-+]\d+(/\d+)?)?' % re.escape(v), s)
    sign = -1 if m.group(1) == '-' else 1
    c = int(m.group(2)[:-1]) if m.group(2) else 1
    d = (m.group(3) or "0").lstrip("+")      # Singular has no unary plus: "-(+1)" would be a silent parse error
    return "-(%s)/(%d)" % (d, sign * c)


def solve(a, comp, subs, extra, tag, depth, tree):
    node = {"tag": tag, "subs": subs, "extra": extra, "depth": depth}
    tree.append(node)
    t0 = time.time()
    res = None if depth < a.skipfull_depth else full_attempt(a, comp, subs, extra, tag)
    if res is not None:
        node["leaf"] = res
        print("%s leaf: GB %d dim %d (%d s)" % ("  " * depth + tag, res["gb_size"], res["dim"], res["seconds"]), flush=True)
        return
    if depth >= a.maxdepth:
        node["unresolved"] = "max depth"
        print("%s UNRESOLVED (max depth)" % ("  " * depth + tag), flush=True)
        return
    cands, unit = None, False
    for db in a.degbounds:
        cands, unit = find_univariate(a, comp, subs, extra, tag, db)
        if unit:
            node["leaf"] = {"gb_size": 1, "dim": -1, "unit_ideal": True}
            print("%s leaf: unit ideal (degBound %d)" % ("  " * depth + tag, db), flush=True)
            return
        fixed = {v for v, _ in subs}
        cands = [c for c in (cands or []) if c[0] not in fixed and len(c[1]) >= 2]
        if cands:
            break
    if not cands:
        node["unresolved"] = "no univariate split found"
        print("%s UNRESOLVED (no split; %.0f s)" % ("  " * depth + tag, time.time() - t0), flush=True)
        return
    # best split: most factors, then most linear factors
    cands.sort(key=lambda c: (-len(c[1]), -sum(is_linear_in(f, c[0]) for f, _ in c[1])))
    v, facs = cands[0]
    node["split"] = {"variable": v, "factors": facs}
    print("%s split on %s: %s" % ("  " * depth + tag, v, " | ".join("(%s)^%d" % fe for fe in facs)), flush=True)
    for j, (f, e) in enumerate(facs):
        child = "%s.%s%d" % (tag, v, j)
        if e == 1 and is_linear_in(f, v):
            solve(a, comp, subs + [(v, root_of_linear(f, v))], extra, child, depth + 1, tree)
        else:
            solve(a, comp, subs, extra + ["(%s)^%d" % (f, e)], child, depth + 1, tree)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('component')
    ap.add_argument('outdir')
    ap.add_argument('--fulltime', type=int, default=120)
    ap.add_argument('--unitime', type=int, default=600)
    ap.add_argument('--degbounds', default="4,3")
    ap.add_argument('--maxdepth', type=int, default=8)
    ap.add_argument('--skipfull-depth', dest='skipfull_depth', type=int, default=0,
                    help="do not attempt a full basis at nodes of depth < this (force splitting first)")
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--msolve', default=None, help="path to msolve: use it (F_p only) for the full attempts")
    ap.add_argument('--msolve-only', dest='msolve_only', action='store_true',
                    help="do not fall back to slimgb when msolve fails")
    a = ap.parse_args()
    a.degbounds = [int(x) for x in a.degbounds.split(',')]
    os.makedirs(a.outdir, exist_ok=True)
    tree = []
    t0 = time.time()
    solve(a, os.path.abspath(a.component), [], [], "r", 0, tree)
    with open(os.path.join(a.outdir, "tree.json"), 'w') as fh:
        json.dump({"component": a.component, "nodes": tree, "seconds": round(time.time() - t0)}, fh, indent=1)
    nleaf = sum(1 for n in tree if "leaf" in n)
    nun = sum(1 for n in tree if "unresolved" in n)
    print("done: %d nodes, %d leaves, %d unresolved, %.0f s" % (len(tree), nleaf, nun, time.time() - t0))


if __name__ == '__main__':
    main()
