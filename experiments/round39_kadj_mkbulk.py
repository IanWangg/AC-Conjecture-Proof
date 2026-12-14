import re, collections
import sys
D = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 1 else "/tmp/claude-0/s/481689775154/scratchpad/kadj39/"
# usage: round39_kadj_mkbulk.py [DIR with gap_all.log, gap_all_out.txt, cert_class.txt] > results/round39_kadj_bulk.txt
# classes processed by GAP (from log)
log = open(D + 'gap_all.log').read().replace('\\\n', '')
gap_done = set(re.findall(r'^(\S+): left after layers', log, re.M))
out = [l for l in open(D + 'gap_all_out.txt').read().replace('\\\n', '').split('\n') if l.strip()]
gaponly = [l for l in out if l.startswith('GAPONLY')]
gapopen = [l for l in out if l.startswith('OPEN')]
cert = [l for l in open(D + 'cert_class.txt') if l.startswith('# OPEN')]
open_pairs = []
for l in cert:
    p = l.split()
    open_pairs.append((p[2], p[3], p[4], ' '.join(p[8:11])))
go = {tuple(l.split()[2:5]): l for l in gaponly}
print('# Round 39 kadj: (K_adj) on all 14,917 frame-test classes (research/round-39-kadj.md section 2.2)')
print('# totals: 14,917 classes, 119,092 level words, 1,122,152 candidates (w,t\'), 1,123,912 level pairs, 140,692 distinct class-level pairs')
print('# every pair below was tried with: SL(2,p) p<=23 (all a-classes, b over SL(2,p)); all transitive actions of degree <= 8;')
print('# backtracking transitive actions of degree <= 10 (node-limited); undirected frozen-family search from t\' at caps 32, 36, 40')
print('# (complete components, t never reached: results/round39_kadj_symb_open.txt); GAP stage (index <= 8, p-layers and hyperplane')
print('# layers above non-solvable images, round39_kadj_hardgap2.g / hardgap3.g) only where tagged gap-done.')
n_gap = sum(1 for m, a, b, _ in open_pairs if m in gap_done)
print('# open pairs: %d (GAP stage done for %d of them, not reached for %d); of these, separated by GAP IsConjugate with equal cycle types (GAPONLY, not line-checkable): %d' % (len(open_pairs), n_gap, len(open_pairs) - n_gap, sum(1 for m, a, b, _ in open_pairs if (m, a, b) in go)))
for m, a, b, lev in open_pairs:
    tag = 'gap-done' if m in gap_done else ('gap-crashed (GAP panic in EpimorphismPGroup)' if m == 'XXXXYYxxYXXXyxyyxyxyXYxxxxyy' else 'gap-not-completed')
    if (m, a, b) in go:
        q = go[(m, a, b)].split('#')[-1].strip()
        tag = 'GAPONLY-separated (%s, degree %s)' % (q, go[(m, a, b)].split()[5])
    print('OPEN %s %s %s | level pair %s | %s' % (m, a, b, lev, tag))
