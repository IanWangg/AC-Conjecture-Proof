"""Round 50 en §2.1 (experiments/round50_en_torusfam_check.py): sanity check of the exact invariants of round50_en_torusfam.py:
all words of S(9) have the f1 invariant, single-letter mutants almost never do; R_9-frozen seed words have the f0 invariant.
usage: round50_en_torusfam_check.py SLICE9 SEEDFILE9   (SEEDFILE9 = en9_s12.seeds of Cl^K(9, 0))"""
import sys, os, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round50_en_torusfam.py')).read()
SLICE9, SEED9 = sys.argv[1], sys.argv[2]
exec(src.split('def main():')[0])
n = 9; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'; WE = 'xyXYYYXYYYXyxyyy'
f1 = inv25(Rn); f0 = invP(WE, n)
S = [l.split()[0] for l in open(SLICE9) if l.strip()]
ok = sum(inv25(V) == f1 for V in S)
random.seed(50); mut = 0; hit = 0
for V in random.sample(S, 2000):
    i = random.randrange(len(V)); c = random.choice([ch for ch in 'xXyY' if ch != V[i]])
    W = V[:i] + c + V[i+1:]; mut += 1; hit += inv25(W) == f1
print(f'f1 invariant: slice words with invariant f1: {ok}/{len(S)}; single-letter mutants with invariant f1: {hit}/{mut}')
# f0: the R_n-frozen seed words of the Cl^K(9,0) seed file (partner of R_9)
cnt = 0; good = 0
for l in open(SEED9):
    if l.startswith('#') or not l.strip(): continue
    a = l.split()[0].split(',')
    if len(a) != 2: continue
    F, w = a
    if canon(F) == canon(Rn):
        cnt += 1; good += invP(w, n) == f0
    if cnt >= 5000: break
print(f'f0 invariant: seed words with frozen R_9: {cnt}, with invariant f0: {good}')
