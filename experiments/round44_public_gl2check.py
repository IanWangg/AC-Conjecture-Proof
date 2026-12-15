# Round 44 (track public): decide whether the matrices "MAT [[a,b],[c,d]]" printed by experiments/round25_c4_orbit.cpp
# (recovered elements of S^(U) in GL2(Z)) generate GL2(Z): searches products of length <= 8 (entries <= 60) for
# U = [[1,1],[0,1]], L = [[1,0],[1,1]] and an element of determinant -1 (U, L generate SL2(Z)).
# Usage: python3 -I -B round44_public_gl2check.py ENGINE_OUTPUT...
import sys, re
def mul(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
def inv(a):
    d = a[0]*a[3]-a[1]*a[2]
    return (d*a[3], -d*a[1], -d*a[2], d*a[0])
for fn in sys.argv[1:]:
    gens = []
    for line in open(fn):
        if line.startswith('MAT '):
            v = list(map(int, re.findall(r'-?\d+', line)))
            gens.append(tuple(v))
    gs = gens + [inv(g) for g in gens]
    seen = {(1, 0, 0, 1)}
    frontier = [(1, 0, 0, 1)]
    for depth in range(8):
        nf = []
        for m in frontier:
            for g in gs:
                p = mul(m, g)
                if max(map(abs, p)) <= 60 and p not in seen:
                    seen.add(p); nf.append(p)
        frontier = nf
    U, L, J = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0)
    hasdetm = any(m[0]*m[3]-m[1]*m[2] == -1 for m in seen)
    print(fn, 'gens', len(gens), 'U' if U in seen else '-', 'L' if L in seen else '-', 'J' if J in seen else '-', 'det-1' if hasdetm else 'nodet-1',
          '=> GL2(Z)' if (U in seen and L in seen and hasdetm) else ('=> contains SL2(Z)' if (U in seen and L in seen) else '=> undecided by depth-8 search'))
