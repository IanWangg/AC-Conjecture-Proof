#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §1): GAP second check of PSL(2, p) certificates (format of round53_en_pslsep.cpp).
Samples N random '  t psl p A B' lines (seeded) from the given certificate files and writes a GAP script that, with
GAP's own GF(p) matrix arithmetic, checks det A = det B = 1, W(A, B) = +-I and tr t(A, B) <> +-tr s(A, B) (lines 'pslc': exactly one of t(A, B),
s(A, B) is +-I); words are
multiplied left to right as products of the generator matrices (GAP's convention, independent of both C++ and Python).
usage: round54_en_gapcheck.py N SEED OUT.g CERT [CERT ...] ; then gap -q -o 2g OUT.g < /dev/null  (prints 'GAPCHECK ok bad')"""
import sys, gzip, random
N, seed, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
recs = []
for fn in sys.argv[4:]:
    W = s = None
    for l in (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)):
        f = l.split()
        if not f or l.startswith('#'): continue
        if not l.startswith(' '): W, s = f[0], f[1]; continue
        if len(f) >= 5 and f[1] in ('psl', 'pslc'): recs.append((W, s, f[0], int(f[2]), f[3], f[4], f[1]))
random.seed(seed)
smp = recs if len(recs) <= N else random.sample(recs, N)
with open(out, 'w') as g:
    g.write('ok:=0;; bad:=0;;\nEv:=function(w,A,B) local r,c; r:=A^0; for c in w do if c=\'x\' then r:=r*A; elif c=\'X\' then r:=r*A^-1; elif c=\'y\' then r:=r*B; else r:=r*B^-1; fi; od; return r; end;;\n')
    g.write('Chk:=function(W,s,t,p,a,b,kind) local F,A,B,M,I,tt,ts,Mt,Ms; F:=GF(p); A:=[[a[1],a[2]],[a[3],a[4]]]*One(F); B:=[[b[1],b[2]],[b[3],b[4]]]*One(F); I:=IdentityMat(2,F);\n')
    g.write(' if DeterminantMat(A)<>One(F) or DeterminantMat(B)<>One(F) then return false; fi; M:=Ev(W,A,B); if M<>I and M<>-I then return false; fi;\n')
    g.write(' Mt:=Ev(t,A,B); Ms:=Ev(s,A,B); if kind="pslc" then return (Mt=I or Mt=-I) <> (Ms=I or Ms=-I); fi;\n')
    g.write(' tt:=TraceMat(Mt); ts:=TraceMat(Ms); return tt<>ts and tt<>-ts; end;;\n')
    for (W, s, t, p, a, b, kind) in smp:
        g.write('if Chk("%s","%s","%s",%d,[%s],[%s],"%s") then ok:=ok+1; else bad:=bad+1; Print("BAD %s %s\\n"); fi;\n' % (W, s, t, p, a, b, kind, W, t))
    g.write('Print("GAPCHECK ", ok, " ", bad, "\\n");\nQUIT;\n')
print('sampled', len(smp), 'of', len(recs))
