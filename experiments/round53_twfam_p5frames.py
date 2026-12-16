"""Round 53 twfam: frames beta (beta(t2) ~ T^{+-1}, T = x^5 y^2) of the P' = 5 census candidates t2, by the Farey search of
round52_twfam_edges.py (depth 7, 8 orderings, reflections), printed as GAP input for round53_twfam_q3.g.
usage: python3 experiments/round53_twfam_p5frames.py t2 [t2 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ccanon
import round52_twfam_edges as E
E.K7 = {ccanon('xxxxxyy'), ccanon(inv('xxxxxyy'))}     # reuse the search with T = x^5 y^2 in place of x^7 y^2
for t2 in sys.argv[1:]:
    res = E.search(t2)
    seen = set(); out = []
    for (X, Y, sx, sy) in res:
        if (X, Y) in seen: continue
        seen.add((X, Y)); out.append((X, Y, sx, sy))
    print('#', t2, len(out), 'frames')
    for (X, Y, sx, sy) in out:
        print(f'FRAME {t2} {X} {Y} {sx[0]},{sx[1]},{sy[0]},{sy[1]}')
