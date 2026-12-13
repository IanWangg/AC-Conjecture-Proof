#!/usr/bin/env python3
"""Round 26 nilpotent: summarise the |F| = 4 weight-free fusion-rule charts written by round26_nilpotent_f4charts.sh.

  python3 -B round26_nilpotent_f4summ.py <workdir> <out.json> [tag]   (tag as in round26_nilpotent_f4charts.sh, default c0)
"""
import json, os, re, collections
import sys
S = sys.argv[1]
TAG = sys.argv[3] if len(sys.argv) > 3 else 'c0'
CTRL2 = {'C1_H1_4_tw0', 'C2_H1_2_tw0', 'C2_H1_2_tw1', 'C2_H1_2x2_tw0', 'C2_H1_4_tw1', 'C2_H1_4_tw2', 'C2_H1_6_tw1', 'C2_H1_8_tw0', 'L83_King'}
out = {"description": "Round 26 nilpotent: |F| = 4 (trivial involution) fusion-rule quotients (W = 0 on classes with a non-admissible slot triple), "
       "all 16 t-sign patterns, chart w(0) = 1 with w(1), w(2), w(3) free, exact over Q. Pipeline: round26_nilpotent_gen.py --wvals 1,x,x,x --rule R -- triv4 s; "
       "round26_nilpotent_slimgb.sh (slimgb over Q); round26_nilpotent_decomp.py --skipchar --alltests (linear elimination, minAssGTZ, intersection certificate, "
       "primdecGTZ, prime-by-prime and full-quotient tests of TV(X) - TV(V2_2_thick) for all 41 test polyhedra). These are QUOTIENTS of King's ring: "
       "a nonzero difference would be a genuine separation, a zero difference proves nothing about King's full ring.", "runs": []}
rows = []
for r in ['so3_6', 'fibfib']:
    for s in ['++++', '+++-', '++-+', '++--', '+-++', '+-+-', '+--+', '+---', '-+++', '-++-', '-+-+', '-+--', '--++', '--+-', '---+', '----']:
        t = s.replace('+', 'p').replace('-', 'm')
        f = os.path.join(S, 'dec_%s_%s_%s.json' % (r, t, TAG))
        rec = {"rule": r, "signs": s, "chart_tag": TAG}
        so = os.path.join(S, '%s_%s_%s.slim.out' % (r, t, TAG))
        if os.path.exists(so):
            m = re.search(r'SLIMGB size (\d+) dim (-?\d+) time (\d+)', open(so).read())
            if m: rec.update(basis=int(m.group(1)), dim=int(m.group(2)), slimgb_seconds=int(m.group(3)))
        if not os.path.exists(f):
            rec["status"] = "missing"; out["runs"].append(rec); continue
        d = json.load(open(f))
        pr = d.get('primes', [])
        fq = d.get('full_quotient', {})
        rec.update(nprimes=len(pr), radical_certificate=d.get('intersection_of_primes_in_J'), J_in_every_prime=d.get('J_in_every_prime'),
                   primdecGTZ=d.get('primdecGTZ'), singular_error=bool(d.get('singular_error')),
                   separated_from_B3_in_chart=sorted(k for k, v in fq.items() if not v),
                   Y7_equal=fq.get('Y7_AK3_FM'), P120_equal=fq.get('P120_FQW_5_28_136'),
                   dominating_primes=sum(1 for p in pr if p['dim'] == d.get('dim', 3) or p['weight_locus'] == '0'),
                   B3_zero_in_chart=None)
        sep = set(rec['separated_from_B3_in_chart'])
        rec['separations_are_ctrl2_only'] = sep <= CTRL2
        out["runs"].append(rec)
        rows.append(rec)
for rec in out["runs"]:
    print(rec.get('rule'), rec.get('signs'), rec.get('basis'), rec.get('nprimes'), 'rad' if rec.get('radical_certificate') else rec.get('radical_certificate'),
          (rec.get('primdecGTZ') or '')[:45], 'Y7=' + str(rec.get('Y7_equal')), 'P120=' + str(rec.get('P120_equal')),
          'sep:', 'ctrl2' if rec.get('separations_are_ctrl2_only') and rec.get('separated_from_B3_in_chart') else rec.get('separated_from_B3_in_chart'),
          'ERR' if rec.get('singular_error') else '', rec.get('status', ''))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
