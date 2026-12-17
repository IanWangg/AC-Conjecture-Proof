"""Round 56 twfam: helper of round56_twfam_late.sh.
  latepick.py BASEFILE OUTPREFIX T2   -> permsep input lines "W s t1 [t2]" for every member of OUTPREFIX.log with a pair not
                                          separated (s = T for t (and t2), s = t for t2)
  latepick.py --cert PERMOUT CLS      -> PERM lines (round36_coord_sepcheck.py format) from round52_en_permsep output"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import cred
T = 'xxxxxyy'; t = 'XYYYXyy'
if sys.argv[1] == '--cert':
    cur = None
    for ln in open(sys.argv[2]):
        tk = ln.split()
        if not tk: continue
        if not ln.startswith(' ') and 'homs' in tk:
            cur = (tk[0], tk[1]); continue
        if ln.startswith('  ') and cur and len(tk) >= 5 and tk[1] == 'sep':
            print(f'PERM {sys.argv[3]} {cur[0]} {tk[0]} {cur[1]} {tk[2]} {tk[3]} {tk[4]}')
    sys.exit(0)
base, outp, t2 = sys.argv[1], sys.argv[2], sys.argv[3]
w = None
for ln in open(base):
    if ln.strip() and not ln.startswith('#'): w = cred(ln.split()[-1]); break
ins = {}
for ln in open(outp + '.ins'):
    tk = ln.split(); ins[int(tk[1])] = tk[2] if len(tk) > 2 else ''
for ln in open(outp + '.log'):
    if not ln.startswith('RANK'): continue
    tk = ln.split()
    i = int(tk[1])
    fp = ln.split(' = ')[2].split(' reps')[0].split()
    if 'none' not in fp: continue
    W = cred(w + ins[i])
    if t2 == '-':
        print(f'{W} {T} {t}')
    else:
        print(f'{W} {T} {t} {t2}')
        print(f'{W} {t} {t2}')
