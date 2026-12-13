#!/usr/bin/env python3
"""Round 26 nilpotent: exact radicality test and prime-by-prime state-sum test for one CRT
component of King's ideal, given its reduced Groebner basis.

Input: a component file written by round26_nilpotent_gen.py (ring r, ideal I, polys TV_*) and a
reduced Groebner basis G of I (dp, same ring; e.g. computed by Singular std over Q).

Steps (all in Singular, exact over the ring's coefficient field):
  1. Linear elimination: in a reduced dp basis the elements with a linear leading monomial are
     linear forms x_i - (combination of non-leading variables); they eliminate x_i.  The quotient
     ring is k[kept variables]/J with J = the non-linear elements of G (J is again a reduced
     Groebner basis), and every state sum is replaced by its normal form modulo G.
  2. Minimal primes of J by two algorithms: minAssGTZ (Gianni-Trager-Zacharias) and minAssChar
     (characteristic sets); the two lists are compared as sets of ideals.
  3. Radicality certificate: K = intersect(P_1,...,P_r) is computed and every generator of K is
     reduced modulo J.  Since J is contained in every P_i (checked), J = K iff all reduce to 0, and
     then J (hence I) is radical, being an intersection of primes.  Independently primdecGTZ is
     run and checked to return only primary components equal to their radicals.
  4. For every prime P_i and every test polyhedron X: is TV(X) - TV(REF) in P_i?  Is TV(REF) in P_i?
     For a radical component, tv(X) = tv(REF) in this component iff the difference lies in every P_i.

  python3 -B round26_nilpotent_decomp.py <component.sing> <gb.txt> [--ref V2_2_thick] [--json out]
         [--timeout s] [--skipchar]
"""
import argparse
import json
import os
import re
import resource
import subprocess
import sys

TESTS = ["Y7_AK3_FM", "P120_FQW_5_28_136", "Y9_AK4_FM", "Y5_AK2_FM", "Y3_AK1_FM", "V2_9_thick", "V2_10_thick", "V2_15_tw3",
         "C2_H1_2_tw0", "C2_H1_2x2_tw0", "C2_H1_3_tw0", "C1_H1_4_tw0", "C1_H1_5_tw0", "C2_H1_6_tw1",
         "C2_H1_7_tw0", "L72_King", "L83_King"]


def limits(memkb):
    def f():
        resource.setrlimit(resource.RLIMIT_AS, (memkb * 1024, memkb * 1024))
        os.nice(10)
    return f


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('component')
    ap.add_argument('gb')
    ap.add_argument('--ref', default='V2_2_thick')
    ap.add_argument('--json', default=None)
    ap.add_argument('--timeout', type=int, default=3000)
    ap.add_argument('--memkb', type=int, default=2900000)
    ap.add_argument('--skipchar', action='store_true', help="skip minAssChar (second algorithm)")
    ap.add_argument('--alltests', action='store_true', help="test every state sum in the file")
    a = ap.parse_args()
    txt = open(a.component).read()
    names = re.findall(r'poly (TV_\w+) = ', txt)
    ref = "TV_" + a.ref
    assert ref in names, ref
    tests = [n for n in names if n != ref] if a.alltests else ["TV_" + t for t in TESTS if "TV_" + t in names]
    wvars = re.search(r'ring r = \d+, \((.*?)\)', txt).group(1).split(',')
    wvars = [v for v in wvars if v.startswith('w')]
    sc = ['LIB "primdec.lib"; LIB "elim.lib";',
          '< "%s";' % os.path.abspath(a.component),
          'ideal G = %s;' % open(a.gb).read().strip().rstrip(';'),
          'option(redSB); attrib(G, "isSB", 1);',
          'int i; int j; int k; string keepvars = ""; int nkeep = 0;',
          'ideal LT = std(lead(G));',
          'for (i = 1; i <= nvars(basering); i++) { if (reduce(var(i), LT) != 0) {',
          '  if (nkeep > 0) { keepvars = keepvars + ","; } keepvars = keepvars + varstr(i); nkeep++; } }',
          'print("@@KEEP " + keepvars);',
          'ideal Gn; for (i = 1; i <= ncols(G); i++) { if (deg(lead(G[i])) > 1) { Gn = Gn, G[i]; } }',
          'Gn = simplify(Gn, 2);',
          'poly REFNF = reduce(%s, G);' % ref]
    for i, t in enumerate(tests):
        sc.append('poly D%d = reduce(%s - %s, G);' % (i, t, ref))
    sc += ['execute("ring r2 = " + string(char(r)) + ", (" + keepvars + "), dp;");',
           'ideal J = imap(r, Gn); option(redSB); ideal JS = std(J); attrib(JS, "isSB", 1);',
           'print("@@JSIZE " + string(size(JS)) + " dim " + string(dim(JS)));',
           'poly REFNF = imap(r, REFNF);']
    for i in range(len(tests)):
        sc.append('poly D%d = imap(r, D%d);' % (i, i))
    sc += ['int t0 = timer;',
           'list L = minAssGTZ(J);',
           'print("@@GTZ " + string(size(L)) + " primes, " + string(timer - t0) + " s");',
           'list LS; for (i = 1; i <= size(L); i++) { LS[i] = std(L[i]); }']
    if not a.skipchar:
        sc += ['t0 = timer; list LC = minAssChar(J);',
               'print("@@CHAR " + string(size(LC)) + " primes, " + string(timer - t0) + " s");',
               'int match = (size(LC) == size(LS));',
               'for (i = 1; i <= size(LC); i++) { ideal PC = std(LC[i]); int found = 0;',
               '  for (j = 1; j <= size(LS); j++) { int sub1 = size(reduce(PC, LS[j])) == 0; int sub2 = size(reduce(LS[j], PC)) == 0;',
               '    if (sub1 && sub2) { found = 1; } kill sub1; kill sub2; }',
               '  if (!found) { match = 0; } kill PC; kill found; }',
               'print("@@CHARMATCH " + string(match));']
    sc += ['int inall = 1; for (i = 1; i <= size(LS); i++) { if (size(reduce(J, LS[i])) != 0) { inall = 0; } }',
           'print("@@J_IN_ALL_PRIMES " + string(inall));',
           't0 = timer; ideal K = LS[1]; for (i = 2; i <= size(LS); i++) { K = intersect(K, LS[i]); }',
           'K = std(K);',
           'int rad = (size(reduce(K, JS)) == 0);',
           'print("@@INTERSECTION_IN_J " + string(rad) + " (" + string(timer - t0) + " s)");',
           't0 = timer; list PD = primdecGTZ(J); int embedded = 0;',
           'for (i = 1; i <= size(PD); i++) { if (size(reduce(std(PD[i][2]), std(PD[i][1]))) != 0) { embedded = 1; } }',
           'print("@@PRIMDECGTZ " + string(size(PD)) + " components, nonreduced " + string(embedded) + " (" + string(timer - t0) + " s)");',
           'poly WPROD = 1; for (i = 1; i <= nvars(basering); i++) { if (varstr(i)[1] == "W") { WPROD = WPROD * var(i); } }',
           'for (i = 1; i <= size(LS); i++) {',
           '  ideal P = LS[i];',
           '  ideal E = eliminate(P, WPROD);',
           '  print("@@PRIME " + string(i) + " dim " + string(dim(P)) + " ngens " + string(size(P)) + " wlocus " + string(E));',
           '  print("@@REFIN " + string(reduce(REFNF, P) == 0));']
    for i, t in enumerate(tests):
        sc.append('  print("@@T %s " + string(reduce(D%d, P) == 0));' % (t[3:], i))
    sc += ['  print("@@GENS " + string(P));', '  kill P; kill E;', '}']
    for i, t in enumerate(tests):
        sc.append('print("@@FULL %s " + string(reduce(D%d, JS) == 0));' % (t[3:], i))
    sc += ['quit;']
    spath = a.component + ".decomp.sing"
    with open(spath, 'w') as fh:
        fh.write("\n".join(sc) + "\n")
    try:
        p = subprocess.run(["Singular", "-q", "--no-warn", spath], capture_output=True, text=True,
                           timeout=a.timeout, preexec_fn=limits(a.memkb))
    except subprocess.TimeoutExpired:
        print("TIMEOUT")
        return 1
    rec = {"component": os.path.basename(a.component), "ref": a.ref, "primes": [], "full_quotient": {}}
    cur = None
    for line in p.stdout.splitlines():
        if line.startswith("@@KEEP"):
            rec["kept_variables"] = line.split()[1]
        elif line.startswith("@@JSIZE"):
            rec["reduced_ring_ideal"] = line[2:]
        elif line.startswith("@@GTZ"):
            rec["minAssGTZ"] = line[6:]
        elif line.startswith("@@CHAR "):
            rec["minAssChar"] = line[7:]
        elif line.startswith("@@CHARMATCH"):
            rec["minAssChar_matches_GTZ"] = line.split()[1] == "1"
        elif line.startswith("@@J_IN_ALL"):
            rec["J_in_every_prime"] = line.split()[1] == "1"
        elif line.startswith("@@INTERSECTION_IN_J"):
            rec["intersection_of_primes_in_J"] = line.split()[1] == "1"
            rec["radical"] = rec["intersection_of_primes_in_J"] and rec.get("J_in_every_prime", False)
        elif line.startswith("@@PRIMDECGTZ"):
            rec["primdecGTZ"] = line[2:]
        elif line.startswith("@@PRIME"):
            parts = line.split()
            cur = {"index": int(parts[1]), "dim": int(parts[3]), "ngens": int(parts[5]),
                   "weight_locus": " ".join(parts[7:]), "ref_in_prime": None, "difference_in_prime": {}}
            rec["primes"].append(cur)
        elif line.startswith("@@REFIN"):
            cur["ref_in_prime"] = line.split()[1] == "1"
        elif line.startswith("@@T "):
            _, nm, v = line.split()
            cur["difference_in_prime"][nm] = v == "1"
        elif line.startswith("@@GENS"):
            cur["generators"] = line[7:]
        elif line.startswith("@@FULL"):
            _, nm, v = line.split()
            rec["full_quotient"][nm] = v == "1"
    if p.stderr.strip() or "error" in p.stdout.lower():
        rec["singular_error"] = p.stdout[-600:] + p.stderr[-600:]
    out = {k: v for k, v in rec.items() if k != "primes"}
    print(json.dumps(out, indent=1))
    for P in rec["primes"]:
        sep = sorted(nm for nm, v in P["difference_in_prime"].items() if not v)
        print("prime %2d dim %d w-locus %-12s TV(ref) in P: %-5s  differences NOT in P: %s" % (
            P["index"], P["dim"], P["weight_locus"], P["ref_in_prime"], ", ".join(sep) if sep else "-"))
    if a.json:
        with open(a.json, 'w') as fh:
            json.dump(rec, fh, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
