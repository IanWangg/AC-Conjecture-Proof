#!/usr/bin/env python3
"""Round 53, track exact: write a copy of experiments/round48_exact_dr3.cpp with the extra option --dr2side FILE: certify3 reads
DR2^full(u; L) from FILE instead of recomputing it, then runs the weak C3 step (c3cands, unchanged) and reports NEW3 = C3 minus
DR2^full as before (research/round-53-exact.md section 3).  FILE lines: "W s w1 w2 ..." (the further DR2^full words <= L of the pair
(W, s), canonical form; canon(u) is always added by the engine).  A pair missing from FILE gets status NO-DR2 (no verdict).
Used for E562 bwl 34 lambda3 = 4, whose DR2^full step Round 51 ran with the --noc3 build (about 40 min,
exact51 scratch dr2/dr2_e562_b34_s3_lam4_*.out); the side file is made by 'side' below from those outputs.
Every substitution is checked (exactly one match).
usage: python3 round53_exact_c3side.py patch round48_exact_dr3.cpp OUT.cpp
       python3 round53_exact_c3side.py side DR2OUT... > SIDEFILE     (CERT3 lines of a --noc3 run -> side file; EXACT1 / MULTI only)"""
import sys


def patch(src_fn, out_fn):
    src = open(src_fn).read()
    subs = [
        ("static bool C3F = false;",
         "static bool SIDE = false; static map<string, vector<string>> SIDEMAP;   // Round 53: DR2^full read from a side file\n"
         "static bool C3F = false;"),
        ('    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);',
         '    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);\n'
         '    else if (o == "--dr2side") { SIDE = true; ifstream sf(argv[++a]); string ln; while (getline(sf, ln)) { istringstream ss(ln); '
         'string W1, s1, w1; if (!(ss >> W1 >> s1)) continue; vector<string> ws; while (ss >> w1) ws.push_back(w1); SIDEMAP[W1 + " " + s1] = ws; } }'),
        ("        DRres r = DR2(R, u, L); nd2 = r.shapes.size();",
         "        DRres r;\n"
         "        if (SIDE) { auto it = SIDEMAP.find(W + \" \" + s0); if (it == SIDEMAP.end()) { st = \"NO-DR2\"; throw 1; }\n"
         "                    r.u = u; r.shapes[canon(u)].insert(\"side\"); for (auto& w1 : it->second) r.shapes[w1].insert(\"side\"); }\n"
         "        else r = DR2(R, u, L);\n"
         "        nd2 = r.shapes.size();"),
        ("      } catch (BudgetHit&) { st = \"SKIP-BUDGET\"; }",
         "      } catch (BudgetHit&) { st = \"SKIP-BUDGET\"; } catch (int) { }"),
        # --ignore-u3: certify3 does not stop at a 3-site of u (Dehn-reducedness is still required); such lines carry the extra
        # token U3IGN.  Theorem S' uses strong reducedness of u only through (F2) of Round 47, so on these pairs the DR2^full
        # words cover exactly the partners with a sigma <= 2 diagram WITHOUT a u-shell (report section 5); nothing more.
        ('    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);\n',
         '    else if (o == "--maxsig") MAXSIG = atoi(argv[++a]);\n    else if (o == "--ignore-u3") IGNU3 = true;\n'),
        ("static bool C3F = false;",
         "static bool IGNU3 = false;   // Round 53: --ignore-u3\nstatic bool C3F = false;"),
        ("      if (!R.dehn_reduced(u) || R.has_3site(u)) { tot[\"U3SITE\"]++; totl[\"U3SITE\"] += ml; printf(\"CERT3 W",
         "      bool u3 = R.has_3site(u); if (u3 && IGNU3 && R.dehn_reduced(u)) tot[\"U3SITE ignored\"]++;\n"
         "      if (!R.dehn_reduced(u) || (u3 && !IGNU3)) { tot[\"U3SITE\"]++; totl[\"U3SITE\"] += ml; printf(\"CERT3 W"),
        ('      for (auto& o : others) printf(" %s", o.c_str());\n      for (auto& w : news) printf(" NEW3:%s", w.c_str());\n      printf("\\n"); fflush(stdout);\n    }\n    printf("# certify3 pairs:");',
         '      if (u3) printf(" U3IGN");\n      for (auto& o : others) printf(" %s", o.c_str());\n      for (auto& w : news) printf(" NEW3:%s", w.c_str());\n      printf("\\n"); fflush(stdout);\n    }\n    printf("# certify3 pairs:");'),
    ]
    for a, b in subs:
        if src.count(a) != 1: raise SystemExit('pattern count %d for %r' % (src.count(a), a))
        src = src.replace(a, b)
    open(out_fn, 'w').write(src)


def side(files):
    seen = set()
    for fn in files:
        for ln in open(fn):
            if not ln.startswith('CERT3'): continue
            f = ln.split()
            W, s = f[f.index('W') + 1], f[f.index('s') + 1]
            st = [x for x in ('EXACT1', 'MULTI', 'CAND3', 'U3SITE', 'SKIP-BUDGET') if x in f]
            if not st or st[0] not in ('EXACT1', 'MULTI'): continue
            i = f.index(st[0])
            others = [t.split('[')[0] for t in f[i + 1:] if not t.startswith('NEW3:')]
            if (W, s) in seen: raise SystemExit('duplicate pair %s %s' % (W, s))
            seen.add((W, s))
            print(W, s, *others)


if __name__ == '__main__':
    if sys.argv[1] == 'patch': patch(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'side': side(sys.argv[2:])
    else: raise SystemExit(__doc__)
