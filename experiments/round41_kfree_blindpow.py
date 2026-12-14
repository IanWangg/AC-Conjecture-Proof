#!/usr/bin/env python3
"""Round 41, track kfree: SL(2)-blindness of a K-free question by ideal membership (exact, Singular).

For each question, two Singular computations; D = tr u - tr v (in SL(2), tr v^-1 = tr v):
 (diag) x -> A = diag(a, ai), x^K -> C = diag(c, ci), y -> T = (t1 1; t1 t4 - 1  t4) (the K-free variety of
        experiments/round41_kfree_blindsing.py); I = (W - I, a ai - 1, c ci - 1), saturated by a - ai.
        Every representation of G_K with rho(x) diagonalisable with distinct eigenvalues and rho(y)_01 != 0 in the
        eigenbasis is conjugate (by a diagonal matrix) to a point with c = a^K.  "D in I_sat" proves tr u = tr v there,
        for every K at once.
 (par)  x -> A = e (1 1; 0 1), x^K -> C = f (1 k; 0 1) (e, f = +-1, k = K a free parameter), y -> Y generic with
        det Y = 1; I = (W - I, det Y - 1, e^2 - 1, f^2 - 1), saturated by k.  "D in I_sat" proves tr u = tr v at every
        representation with rho(x) parabolic, for every K at once.
The remaining representations are reducible (rho(y)_01 = 0 with rho(x) diagonal: both triangular) or have
rho(x) = +-I; for them traces factor through the abelianisation (see the report).
Usage: python3 experiments/round41_kfree_blindpow.py QUESTIONS.json 8,9,107,85 OUTDIR
"""
import sys, json, os, subprocess
import sympy as sp

a, ai, c, ci, t1, t4, e, f, k, y1, y2, y3, y4 = sp.symbols('a ai c ci t1 t4 e f k y1 y2 y3 y4')
MD = {'x': sp.Matrix([[a, 0], [0, ai]]), 'X': sp.Matrix([[ai, 0], [0, a]]),
      'z': sp.Matrix([[c, 0], [0, ci]]), 'Z': sp.Matrix([[ci, 0], [0, c]]),
      't': sp.Matrix([[t1, 1], [t1 * t4 - 1, t4]]), 'T': sp.Matrix([[t4, -1], [1 - t1 * t4, t1]])}
# parabolic: e^2 = f^2 = 1, so the inverses are e (1 -1; 0 1) and f (1 -k; 0 1)
MP = {'x': sp.Matrix([[e, e], [0, e]]), 'X': sp.Matrix([[e, -e], [0, e]]),
      'z': sp.Matrix([[f, f * k], [0, f]]), 'Z': sp.Matrix([[f, -f * k], [0, f]]),
      't': sp.Matrix([[y1, y2], [y3, y4]]), 'T': sp.Matrix([[y4, -y2], [-y3, y1]])}


def word(w, M):
    R = sp.eye(2)
    for ch in w:
        R = (R * M[ch]).applyfunc(sp.expand)
    return R


def sing(x):
    return str(sp.expand(x)).replace('**', '^')


TAIL = '''def Sa = sat(I, {sat});
ideal Is;
if (typeof(Sa) == "list") {{ Is = Sa[1]; }} else {{ Is = Sa; }}
ideal G = std(Is);
print("STD_DONE size " + string(size(G)) + " dim " + string(dim(G)));
print("D_in_I_sat " + string(size(reduce(D, G)) == 0));
quit;
'''


def script(q, qi, mode):
    if mode == 'diag':
        M, ring = MD, 'ring r2 = 0, (t1, t4, c, ci, a, ai), dp;'
        extra, sat = ['a*ai-1', 'c*ci-1'], 'a - ai'
    else:
        M, ring = MP, 'ring r2 = 0, (y1, y2, y3, y4, k, e, f), dp;'
        extra, sat = ['y1*y4-y2*y3-1', 'e^2-1', 'f^2-1'], 'k'
    R = word(q['W'], M)
    D = sp.expand(word(q['u'], M).trace() - word(q['v'], M).trace())
    gens = [sing(R[0, 0] - 1), sing(R[0, 1]), sing(R[1, 0]), sing(R[1, 1] - 1)] + extra
    return (f'// Q{qi} shape {q["shape"]} mode {mode} W={q["W"]} u={q["u"]} v={q["v"]}\n'
            f'LIB "elim.lib";\n{ring}\nideal I = {", ".join(gens)};\npoly D = {sing(D)};\n' + TAIL.format(sat=sat))


def main():
    qs = json.load(open(sys.argv[1]))
    out = sys.argv[3]
    os.makedirs(out, exist_ok=True)
    allok = True
    for qi in [int(t) for t in sys.argv[2].split(',')]:
        q = qs[qi]
        for mode in ('diag', 'par'):
            fn = os.path.join(out, f'pow_Q{qi}_{mode}.sing')
            open(fn, 'w').write(script(q, qi, mode))
            r = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=900)
            res = ' '.join(l for l in r.stdout.split('\n') if l.startswith(('STD_DONE', 'D_in_I_sat')))
            print(f'Q{qi} shape {q["shape"]} {q["a"]}/{q["b"]} mode {mode}: {res}')
            allok = allok and 'D_in_I_sat 1' in res
    print('ALL_BLIND' if allok else 'NOT_ALL_BLIND')


if __name__ == '__main__':
    main()
