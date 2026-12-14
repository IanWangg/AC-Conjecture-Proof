# Round 39 kadj: usage: round39_kadj_gaponly2perm.py gap_out.txt LIM
import sys
# GAPONLY lines with |Q| <= LIM become PERM lines (round36_coord_sepcheck.py then decides conjugacy by brute force over Q)
LIM = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
txt = open(sys.argv[1]).read().replace('\\\n', '')
for line in txt.split('\n'):
    if not line.startswith('GAPONLY'): continue
    q = int(line.split('|Q| = ')[1].strip())
    if q <= LIM:
        print('PERM' + line[len('GAPONLY'):].split('#')[0].rstrip())
