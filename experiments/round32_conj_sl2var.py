#!/usr/bin/env python3
"""Round 32, track conj: the SL2(C) character variety of G_W = <x,y | W> and the "SL2-blindness" test.

For a question "is u conjugate to t^{+-1} in G_W?" this script writes and runs a Singular program that
  1. takes the generic irreducible pair X = [[s,-1],[1,0]], Y = [[0,b],[-c,u]] over Q[s,u,b,c]/(bc-1)
     (tr X = s, tr Y = u, tr XY = b + c with c = 1/b; every irreducible SL2(C)-character has such a realisation,
     because (s,u,v) -> one realises v = b + 1/b with b != 0);
  2. forms J = (entries of W(X,Y) - I, bc - 1) and saturates by kappa - 2, kappa = tr[X,Y] = s^2+u^2+v^2-suv-2:
     V(J_sat) is the closure of the set of irreducible representations of G_W of this form;
  3. reports dim and, if 0-dimensional, the number of points (vdim of the radical) and the minimal associated
     primes, and for each component whether D = tr u(X,Y) - tr t(X,Y) vanishes on it;
  4. decides radical membership of D (Rabinowitsch): D in rad(J_sat) means tr u = tr t on every irreducible
     SL2(C)-representation ("SL2-blind in characteristic 0"); otherwise some component carries a representation
     over a number field with tr u != tr t, and by reduction modulo primes there are SL2(F_q)-separations.
Label: the output is an exact symbolic computation (computed); a separation still needs an explicit certificate
(experiments/round32_conj_sl2sep.cpp and the checkers).
Usage: round32_conj_sl2var.py W u t [--components] [--timeout SEC]
"""
import subprocess
import sys
import tempfile
import os


def singular_word(name, word):
    lines = ['matrix %s[2][2] = 1,0,0,1;' % name, 'ideal tmp;']
    tab = {'x': 'X', 'X': 'Xi', 'y': 'Y', 'Y': 'Yi'}
    for ch in word:
        lines.append('%s = %s * %s; tmp = ideal(%s); tmp = reduce(tmp, Q); %s = matrix(tmp, 2, 2);'
                     % (name, name, tab[ch], name, name))
    return '\n'.join(lines)


def build(W, u, t, components):
    s = []
    s.append('LIB "elim.lib"; LIB "primdec.lib";')
    s.append('ring R = 0,(s,u,b,c),dp;')
    s.append('ideal Q = b*c-1; Q = std(Q);')
    s.append('matrix X[2][2] = s,-1,1,0; matrix Xi[2][2] = 0,1,-1,s;')
    s.append('matrix Y[2][2] = 0,b,-c,u; matrix Yi[2][2] = u,-b,c,0;')
    s.append(singular_word('MW', W))
    s.append(singular_word('MU', u))
    s.append(singular_word('MT', t))
    s.append('ideal J = MW[1,1]-1, MW[1,2], MW[2,1], MW[2,2]-1, b*c-1;')
    s.append('poly kap = s^2+u^2+(b+c)^2-s*u*(b+c)-2;')
    s.append('ideal Js = sat(J, kap-2); Js = std(Js);')
    s.append('poly D = reduce(trace(MU) - trace(MT), Q);')
    s.append('int dd = dim(Js);')
    s.append('print("DIM " + string(dd));')
    s.append('if (dd == 0) { ideal Rd = radical(Js); Rd = std(Rd); print("POINTS " + string(vdim(Rd))); }')
    s.append('if (dd == -1) { print("EMPTY (no irreducible SL2(C)-representation)"); }')
    if components:
        s.append('if (dd >= 0) { list L = minAssGTZ(Js); int i; for (i = 1; i <= size(L); i++) {')
        s.append('  ideal Pi = std(L[i]); poly r = reduce(D, Pi);')
        s.append('  print("COMPONENT " + string(i) + " dim " + string(dim(Pi)) + " vdim " + string(vdim(Pi)) + " D_vanishes " + string(r == 0));')
        s.append('  print(Pi); } }')
    s.append('ring R2 = 0,(s,u,b,c,z),dp;')
    s.append('ideal Js2 = imap(R, Js); poly D2 = imap(R, D);')
    s.append('ideal K = Js2, 1 - z*D2; K = std(K);')
    s.append('if (dim(K) == -1) { print("BLIND (tr u - tr t lies in the radical: equal traces on every irreducible SL2(C)-rep)"); }')
    s.append('else { print("NOT BLIND (some irreducible SL2(C)-representation has tr u != tr t)"); }')
    s.append('quit;')
    return '\n'.join(s)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    components = '--components' in sys.argv
    timeout = 600
    if '--timeout' in sys.argv:
        timeout = int(sys.argv[sys.argv.index('--timeout') + 1])
        args = [a for a in args if a != str(timeout)]
    W, u, t = args[:3]
    code = build(W, u, t, components)
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write(code)
        path = fh.name
    try:
        out = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        print('# round32_conj_sl2var W=%s u=%s t=%s' % (W, u, t))
        print('\n'.join(l for l in out.stdout.strip().split('\n') if not l.startswith('// **')))
        err = '\n'.join(l for l in out.stderr.strip().split('\n') if l.strip() and not l.startswith('// **'))
        if err:
            print('# stderr:', err[:500])
    except subprocess.TimeoutExpired:
        print('# round32_conj_sl2var W=%s u=%s t=%s TIMEOUT after %d s' % (W, u, t, timeout))
    finally:
        os.unlink(path)


if __name__ == '__main__':
    main()
