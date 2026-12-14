#!/usr/bin/env python3
"""Round 41, track kfree: is tr u - tr v in the radical of the K-free ideal?  (exact, Singular)

K-free variety (Round 40 section 1.4): x -> A = diag(a, ai), x^K -> C = diag(c, ci) (commuting with A),
y -> T = (t1 1; t1 t4 - 1  t4), W(A, C, T) = I, a ai = c ci = 1.  Every irreducible representation of G_K with rho(x)
diagonalisable and non-scalar is conjugate to a point of this variety with c = a^K (T12 != 0 by irreducibility, then a
diagonal conjugation makes T12 = 1).  The ideal is saturated by a - ai (removing the components with A = +-I), then decomposed into minimal associated
primes (minAssGTZ); D = tr u - tr v is reduced modulo each prime.  If D lies in every prime, tr u = tr v at every
such representation, for every K.  The script writes a Singular file per question and runs it.
Usage: python3 experiments/round41_kfree_blindsing.py QUESTIONS.json 8,9,85,107,1 OUTDIR
"""
import sys, json, os, subprocess
import sympy as sp

a, ai, c, ci, t1, t4 = sp.symbols('a ai c ci t1 t4')
M = {'x': sp.Matrix([[a, 0], [0, ai]]), 'X': sp.Matrix([[ai, 0], [0, a]]),
     'z': sp.Matrix([[c, 0], [0, ci]]), 'Z': sp.Matrix([[ci, 0], [0, c]]),
     't': sp.Matrix([[t1, 1], [t1 * t4 - 1, t4]]), 'T': sp.Matrix([[t4, -1], [1 - t1 * t4, t1]])}


def word(w):
    R = sp.eye(2)
    for ch in w:
        R = (R * M[ch]).applyfunc(sp.expand)
    return R


def sing(e):
    return str(sp.expand(e)).replace('**', '^')


def main():
    qs = json.load(open(sys.argv[1]))
    out = sys.argv[3]
    os.makedirs(out, exist_ok=True)
    for qi in [int(t) for t in sys.argv[2].split(',')]:
        q = qs[qi]
        R = word(q['W'])
        D = sp.expand(word(q['u']).trace() - word(q['v']).trace())
        gens = [sing(R[0, 0] - 1), sing(R[0, 1]), sing(R[1, 0]), sing(R[1, 1] - 1), 'a*ai-1', 'c*ci-1']
        src = f'''// Q{qi} shape {q['shape']} W={q['W']} u={q['u']} v={q['v']}
LIB "primdec.lib";
ring r2 = 0, (t1, t4, c, ci, a, ai), dp;
ideal I = {', '.join(gens)};
poly D = {sing(D)};
// remove the components on which A = +-I (x scalar): saturate by a - ai
def Sa = sat(I, a - ai);
ideal Is;
if (typeof(Sa) == "list") {{ Is = Sa[1]; }} else {{ Is = Sa; }}
list L = minAssGTZ(Is);
int i;
int allin = 1;
for (i = 1; i <= size(L); i++) {{
  ideal P = std(L[i]);
  int inP = (size(reduce(D, P)) == 0);
  if (!inP) {{ allin = 0; }}
  print("COMPONENT " + string(i) + " dim " + string(dim(P)) + " D_in_P " + string(inP));
  print(L[i]);
  kill inP;
}}
print("ALL_COMPONENTS_BLIND " + string(allin));
quit;
'''
        fn = os.path.join(out, f'blind_Q{qi}.sing')
        open(fn, 'w').write(src)
        r = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=1800)
        print(f'=== Q{qi} shape {q["shape"]} {q["a"]}/{q["b"]}')
        print(r.stdout.strip()[:6000])
        if r.stderr.strip():
            print('STDERR', r.stderr.strip()[:500])


if __name__ == '__main__':
    main()
