# All base-type torus partners (|t| <= L, |det(ab t, ab w)| = 1) of the (TW-inf) witness w, with their left D-coset frames.
# Usage: python3 experiments/round40_twcase_wpartners.py 30   (reads w from results/round40_twcase_witness.txt)
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import cred, apply, ab, mat, mmul, minv
from round38_twinf_partners import torus_list, fullkey, KEY, TH, dleft
w=[l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','results','round40_twcase_witness.txt')) if l.startswith('w = ')][0].split()[2]
L=int(sys.argv[1])
aw=ab(w); P=5
for P2 in (5,7):
    TL=torus_list(P2,L); n=0
    for t,phi in TL.items():
        at=ab(t)
        if abs(at[0]*aw[1]-at[1]*aw[0])!=1: continue
        n+=1
        if fullkey(P2,cred(apply(phi,w)))==KEY[P2]:
            F=mmul(mmul(minv(mat(TH[P2])),mat(phi)),mat(TH[P]))
            print('partner',P2,t,len(t),'frame',dleft(F))
    print('# type',P2,'tested',n,'torus words of length <=',L)
