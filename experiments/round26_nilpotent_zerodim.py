#!/usr/bin/env python3
"""Round 26 nilpotent: reducedness and state-sum test for a ZERO-DIMENSIONAL (weights specialised)
CRT component of King's ideal, possibly under a fusion-rule ansatz (a QUOTIENT of King's ring:
a difference would separate, equality is one-directional).

Steps: generate the component (round26_nilpotent_gen.py, rule + weights + signs, over F_p),
reduced basis by msolve (F4), then in Singular:
  * vdim A (A = k[W]/I, counted with multiplicity);
  * rad I = I + (squarefree parts of the univariate eliminants finduni(I)) (Seidenberg's lemma;
    k = F_p is perfect), vdim A_red = number of points over the algebraic closure;
  * A reduced iff vdim A = vdim A_red;
  * for every test polyhedron X: is TV(X) - TV(B3) zero in A?  in A_red?  A difference that is zero
    in A_red but not in A would be a NILPOTENT separation.

  python3 -B round26_nilpotent_zerodim.py <colourset> <rule> <signs> <weights> <char> <workdir>
"""
import argparse
import json
import os
import re
import resource
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MSOLVE = "/tmp/claude-0/s/481689775154/scratchpad/nilpotent/ext/msolve-src/msolve"
TESTS = ["Y7_AK3_FM", "P120_FQW_5_28_136", "Y9_AK4_FM", "Y5_AK2_FM", "Y3_AK1_FM", "V2_9_thick", "V2_10_thick",
         "V2_15_tw3", "C2_H1_2_tw0", "C2_H1_2x2_tw0", "C2_H1_3_tw0", "C1_H1_4_tw0", "C1_H1_5_tw0", "C2_H1_6_tw1",
         "C2_H1_7_tw0", "L72_King", "L83_King"]


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('colourset')
    ap.add_argument('rule')
    ap.add_argument('signs')
    ap.add_argument('weights')
    ap.add_argument('char', type=int)
    ap.add_argument('workdir')
    ap.add_argument('--timeout', type=int, default=1200)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--json', default=None)
    a = ap.parse_args()
    os.makedirs(a.workdir, exist_ok=True)
    tag = "%s_%s_%s_w%s_c%d" % (a.colourset, a.rule, a.signs.replace('+', 'p').replace('-', 'm'),
                                a.weights.replace(',', '_'), a.char)
    comp = os.path.join(a.workdir, tag + ".sing")
    gb = comp + ".gb.txt"
    subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_gen.py"), "--rule", a.rule,
                    "--char", str(a.char), "--wvals", a.weights, "--polys", "core", "--", a.colourset, a.signs, comp],
                   check=True, capture_output=True)
    p = subprocess.run([sys.executable, "-B", os.path.join(HERE, "round26_nilpotent_msolve.py"), comp, str(a.char),
                        gb, "--verbose", "0", "--timeout", str(a.timeout)], capture_output=True, text=True)
    rec = {"colourset": a.colourset, "rule": a.rule, "signs": a.signs, "weights": a.weights, "char": a.char,
           "msolve": p.stdout.strip().replace("\n", " ")}
    if not os.path.exists(gb):
        rec["status"] = "no basis"
        print(json.dumps(rec))
        return
    txt = open(comp).read()
    names = re.findall(r'poly (TV_\w+) = ', txt)
    tests = ["TV_" + t for t in TESTS if "TV_" + t in names]
    sc = ['LIB "primdec.lib";', '< "%s";' % comp,
          'ideal G0 = %s;' % open(gb).read().strip(),
          'ideal G = std(G0);   // recompute in Singular\'s own ordering (cheap: G0 is already a basis)',
          'int d = dim(G); print("@@DIM " + string(d));',
          'if (d == 0) {',
          '  int v = vdim(G); print("@@VDIM " + string(v));',
          '  ideal U = finduni(G); ideal R = G; int i;',
          '  for (i = 1; i <= ncols(U); i++) { R = R, sqrfree(U[i], 3); }   // squarefree part (a poly; NOT [1] = leading term)',
          '  R = std(R); print("@@VDIMRED " + string(vdim(R)));',
          '  ideal R2 = std(radical(G)); print("@@VDIMRAD2 " + string(vdim(R2)));   // second method (primdec.lib)',
          '  print("@@RADEQ " + string(size(reduce(R, R2)) == 0 && size(reduce(R2, R)) == 0));',
          '  poly B = reduce(TV_V2_2_thick, G); print("@@B3ZERO " + string(B == 0));']
    for t in tests:
        sc.append('  print("@@T %s " + string(reduce(%s - TV_V2_2_thick, G) == 0) + " " + string(reduce(%s - TV_V2_2_thick, R) == 0));' % (t[3:], t, t))
    sc += ['}', 'quit;']
    spath = comp + ".zd.sing"
    open(spath, 'w').write("\n".join(sc) + "\n")
    try:
        q = subprocess.run(["Singular", "-q", "--no-warn", spath], capture_output=True, text=True, timeout=a.timeout,
                           preexec_fn=limits(a.memkb))
        out = q.stdout
    except subprocess.TimeoutExpired:
        rec["status"] = "singular timeout"
        print(json.dumps(rec))
        return
    for line in out.splitlines():
        if line.startswith("@@DIM"):
            rec["dim"] = int(line.split()[1])
        elif line.startswith("@@VDIMRAD2"):
            rec["vdim_red_primdec_radical"] = int(line.split()[1])
        elif line.startswith("@@RADEQ"):
            rec["radicals_agree"] = line.split()[1] == "1"
        elif line.startswith("@@VDIMRED"):
            rec["vdim_red"] = int(line.split()[1])
        elif line.startswith("@@VDIM"):
            rec["vdim"] = int(line.split()[1])
        elif line.startswith("@@B3ZERO"):
            rec["TV_B3_zero"] = line.split()[1] == "1"
        elif line.startswith("@@T "):
            _, nm, x, y = line.split()
            rec.setdefault("diff_zero_in_A", {})[nm] = x == "1"
            rec.setdefault("diff_zero_in_Ared", {})[nm] = y == "1"
    if "vdim" in rec:
        rec["reduced"] = rec["vdim"] == rec.get("vdim_red")
        if rec.get("radicals_agree") is not True:
            rec["WARNING"] = "the two radical computations disagree"
            print("WARNING: radical computations disagree", flush=True)
        nil = [nm for nm in rec.get("diff_zero_in_A", {}) if rec["diff_zero_in_Ared"][nm] and not rec["diff_zero_in_A"][nm]]
        rec["nilpotent_separations"] = nil
    sep = sorted(nm for nm, v in rec.get("diff_zero_in_A", {}).items() if not v)
    print("%s %s %s w=%s p=%d: dim %s vdim %s vdim_red %s (radical(): %s, agree %s) reduced %s B3=0 %s | Y7=B3 %s P120=B3 %s | separated: %s | nilpotent separations: %s" % (
        a.colourset, a.rule, a.signs, a.weights, a.char, rec.get("dim"), rec.get("vdim"), rec.get("vdim_red"),
        rec.get("vdim_red_primdec_radical"), rec.get("radicals_agree"), rec.get("reduced"), rec.get("TV_B3_zero"), rec.get("diff_zero_in_A", {}).get("Y7_AK3_FM"),
        rec.get("diff_zero_in_A", {}).get("P120_FQW_5_28_136"), sep, rec.get("nilpotent_separations")), flush=True)
    if a.json:
        old = json.load(open(a.json)) if os.path.exists(a.json) else []
        old.append(rec)
        json.dump(old, open(a.json, 'w'), indent=1)


if __name__ == '__main__':
    main()
