"""Round 54 twfam: GAP words D2 = rho5phi(d2), rho5phi(t2), rho5(t2), rho5(d2) for every census frame, and C = rho5(c5)
(input of experiments/round54_twfam_case3.g).  usage: cd experiments; python3 round54_twfam_gapwords.py > ../results/round54_twfam_case3_words.g"""
from round53_twfam_lib import *
def gapword(g):
    parts = []
    for i, k in enumerate(g):
        if i > 0: parts.append('b')
        if k % 5: parts.append(f'a^{k % 5}')
    return '*'.join(parts) if parts else 'One(Fab)'
specs = [l.split()[1] for l in open('../results/round53_twfam_frames9.txt') if l.startswith('SPEC')]
print('Fab := FreeGroup("a", "b");; a := Fab.1;; b := Fab.2;;')
print('Cw := ' + gapword(image(C5, 'rho5')) + ';;')
print('D2s := [];;')
for sp in specs:
    t2, X, Y, IX, IY, Pp = sp.split(':')
    c = C5 if Pp == '5' else C7
    d2 = red(apply((IX, IY), c))
    print(f'Add(D2s, ["{sp}", {gapword(image(d2, "rho5phi"))}, {gapword(image(t2, "rho5phi"))}, {gapword(image(t2, "rho5"))}, {gapword(image(d2, "rho5"))}]);;')
