# Round 39 kadj: write a GAP cases file for round39_kadj_hardgap2.g / hardgap3.g from UNSEP lines ("UNSEPk m t' t")
import sys, collections
# usage: mkcases.py unsepfile MAXIDX OUTFILE TLIMIT > cases.g
f, maxidx, outfile, tlimit = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
cl = collections.OrderedDict()
for line in open(f):
    p = line.split()
    if not p or not p[0].startswith('UNSEP'): continue
    cl.setdefault(p[1], []).append((p[2], p[3]))
print('MAXIDX := %s;; OUTFILE := "%s";; TLIMIT := %s;;' % (maxidx, outfile, tlimit))
print("TLAYER := 15000;; QMAX := 40320;;")
print('cases := [')
print(',\n'.join('  ["%s", [%s]]' % (m, ', '.join('["%s","%s"]' % pr for pr in prs)) for m, prs in cl.items()))
print('];;')
