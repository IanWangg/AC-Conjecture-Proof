# Round 37, track bridge.  tau-images of the partners of the families of W1 and W2 (canonical cyclic words) and mu(tau).
# Usage: python3 experiments/round37_bridge_taumap.py
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round36_peak_wh import *
W1='xxxyxxxyxxYYYXyyyXYXXXYXXXYXy'; t1=('X','xxxy')
W2='xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'; t2=('XYYY','y')
for W,tau,parts in [(W1,t1,['xyyyxYY','xxxyxxxyxxxyXYXXXYXXXYXy','xyyyyxYYY','xxxyxxxyXYXXXYXy']),(W2,t2,['xxxxyXXXy','xyXYYYXYYYXyxyyy','xxxyXXy','xyXYYYXYYYXYYYXyxyyyxyyy'])]:
    print('W', W, 'tau(W)~W^+-1', ccanon(apply(tau,W))==ccanon(W), 'mu(tau)', mat(tau), 'ab(W)', ab(W))
    cp=[ccanon(p) for p in parts]
    for p in parts:
        q=ccanon(apply(tau,p)); print('  ', p, '-> tau:', q, 'index in list:', cp.index(q) if q in cp else None, 'ab', ab(p))
