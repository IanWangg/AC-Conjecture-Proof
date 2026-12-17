#!/usr/bin/env python3
"""Round 57 twfam: aggregate the permutation-group part of --permall runs of experiments/round57_twfam_escal.c.
For all MEM lines of the given .tab files: members whose pairs are all separated by the union of the groups, members with
pairs that no group separates (and which these are), and per group the number of members with all pairs separated.
usage: python3 experiments/round57_twfam_permagg.py RUN.tab [RUN.tab ...]"""
import sys, collections
tot = 0; allperm = 0; nogroup = collections.Counter(); bygroup = collections.Counter(); pairs_tot = 0; pairs_perm = 0
missed = []
for f in sys.argv[1:]:
    for ln in open(f):
        t = ln.split()
        if not t or t[0] != 'MEM': continue
        tot += 1
        bar = t.index('|')
        sl = t[4:bar]
        g = t[bar+1:-1]
        np_ = len(sl)
        union = [False]*np_
        for k in range(0, len(g), 3):
            name, nh, bits = g[k], int(g[k+1]), g[k+2]
            if all(c == '1' for c in bits): bygroup[name] += 1
            for j, c in enumerate(bits):
                if c == '1': union[j] = True
        pairs_tot += np_; pairs_perm += sum(union)
        if all(union): allperm += 1
        else:
            nogroup[sum(1 for u in union if not u)] += 1
            missed.append(f'{f} #{t[1]} |w| {t[2]} SL2 {" ".join(sl)} pairs not separated by any group: {[j for j, u in enumerate(union) if not u]} homs: ' + ' '.join(g[k] + ':' + g[k + 1] for k in range(0, len(g), 3)))
print('members', tot, 'all pairs separated by the permutation groups:', allperm, 'pairs', pairs_perm, '/', pairs_tot)
print('members with k pairs not separated by any permutation group:', dict(nogroup))
print('members with all pairs separated by one group:', ', '.join(f'{k} {v}' for k, v in bygroup.most_common()))
for m in missed:
    print('  ', m)
