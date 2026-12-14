# Round 36 orbifold track (research/round-36-orbifold.md section 3.2, 'Candidates'): compare the Biedenharn-Elliott
# normal forms of a candidate's classes (output of round36_orbifold_tvtclass.py --out) with B^3's tw = 2 normal forms
# (the '## tw = 2' section of results/round36_orbifold_tvtclass.txt).
# Usage: python3 -B round36_orbifold_nfcompare.py results/round36_orbifold_tvtclass.txt CANDIDATE_NF_FILE
# compare normal forms of a candidate's classes (tvtclass output) with B^3's tw = 2 normal forms (results file)
import re, sys
def parse(fn, start=None, stop=None):
    out = []  # (nf, groups, members, marked)
    on = start is None
    lines = open(fn).read().splitlines()
    i = 0
    while i < len(lines):
        l = lines[i]
        if start is not None and l.startswith(start): on = True
        elif stop is not None and on and l.startswith(stop) and out: break
        m = re.match(r'\s+NF #(\d+): groups (\S+) \(members (\d+), marked (\d+)\)', l)
        if on and m:
            out.append((lines[i + 1].strip(), m.group(2), int(m.group(3)), int(m.group(4))))
            i += 1
        i += 1
    return out
b3 = parse(sys.argv[1], start='## tw = 2', stop='## tw = 1 (254')
cand = parse(sys.argv[2])
a5groups = {'21', '22', '23', '31', '32'}
b3nf = {}
for k, (f, gs, mem, mk) in enumerate(b3):
    b3nf[f] = (k, gs, mem, mk)
print('B3 tw=2 normal forms:', len(b3), '; candidate normal forms:', len(cand), '; candidate classes:', sum(c[2] for c in cand))
hit = 0
for f, gs, mem, mk in cand:
    if f in b3nf:
        k, bgs, bmem, bmk = b3nf[f]
        kind = 'FREE' if bmk == bmem else ('mixed' if bmk else 'non-free')
        a5 = sorted(set(bgs.split(',')) & a5groups)
        print('  candidate NF shared with B3 NF #%d (B3 groups %s, %s, A5-epimorphism groups %s): %d candidate classes' % (k, bgs, kind, a5 or '-', mem))
        hit += mem
print('candidate classes whose NF occurs among B3 tw=2 NFs:', hit)
