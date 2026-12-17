# Round 55 twfam: survivor 3 (t2 = XXYXYXXYxyxyxxyxyxY) side-2 data for round55_twfam_epsi.g: r = rho5phi(t2), Cw = rho5(c5),
# ROWS entries [spec, D = rho5phi(d2), eps3, k, e2] (normal forms from experiments/round53_twfam_lib.py image(); a = x, b = y in Gbar5).
r := a^3*b*a^3*b*a^2*b*a^2*b*a^3*b*a^4*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^1;;
Cw := b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^1*b*a^2*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^1;;
ROWS := [];;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:xxxyxxy:YXXYXXXYXXX:YXXYX:xyxxyxyxxyxyx:5", b*a^3*b*a^3*b*a^4*b*a^3*b*a^2*b, 1, -1, 1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:xxxyxxy:YXXYXXXYXXX:YXXYX:xyxxyxyxxyxyx:5", b*a^3*b*a^3*b*a^4*b*a^3*b*a^2*b, -1, 1, -1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:YXXYXXX:xxxyxxxyxxy:yxxyx:XYXXYXYXXYXYX:5", a^3*b*a^2*b*a^2*b*a^1*b*a^2*b*a^3*b*a^2, 1, 1, -1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:YXXYXXX:xxxyxxxyxxy:yxxyx:XYXXYXYXXYXYX:5", a^3*b*a^2*b*a^2*b*a^1*b*a^2*b*a^3*b*a^2, -1, -1, 1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:xxxyxxy:YXXYXXYXXX:xyxyx:XYXYXXYXYXXY:5", a^3*b*a^2*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^1*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^3*b*a^2, 1, 2, -1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:xxxyxxy:YXXYXXYXXX:xyxyx:XYXYXXYXYXXY:5", a^3*b*a^2*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^1*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^3*b*a^2, -1, -2, 1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:YXXYXXX:xxxyxxyxxy:XYXYX:xyxyxxyxyxxy:5", b*a^3*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^4*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^2*b, 1, -2, 1]);;
Add(ROWS, ["XXYXYXXYxyxyxxyxyxY:YXXYXXX:xxxyxxyxxy:XYXYX:xyxyxxyxyxxy:5", b*a^3*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^2*b*a^2*b*a^3*b*a^4*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^3*b*a^3*b*a^2*b*a^2*b, -1, 2, -1]);;
