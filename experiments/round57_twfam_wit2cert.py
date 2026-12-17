#!/usr/bin/env python3
"""Round 57 twfam: turn the WIT lines of experiments/round57_twfam_escal.c into certificate lines of the format of
experiments/round36_coord_sepcheck.py, and check each one with that checker's own functions.
  SL witness  -> MAT NAME W u v K p a b
  PG witness  -> PERM NAME W u v n ximg yimg on an orbit of <a, b> (the checker needs a transitive action); every orbit is tried
                 until the checker's check_perm accepts; if none does, the line is reported as NOORBIT (the separation in the
                 target group stays valid but has no checker line).
usage: python3 experiments/round57_twfam_wit2cert.py BASEFILE INSFILE|- WITFILE NAME OUTFILE u1:v1 [u2:v2 ...] [--ids i,j,...]
       [--first] (only the first witness per member and pair)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_coord_sepcheck import check_perm, check_mat, cyc


def main():
    a = sys.argv[1:]
    basef, insf, witf, name, outf = a[:5]
    rest = a[5:]
    ids = None
    if '--ids' in rest:
        ids = set(int(z) for z in rest[rest.index('--ids') + 1].split(','))
    first = '--first' in rest
    prs = [p.split(':') for p in rest if ':' in p and not p.startswith('--')]
    w = None
    for ln in open(basef):
        if ln.strip() and not ln.startswith('#'):
            w = ln.split()[-1]
            break
    ins = {0: ''}
    if insf != '-':
        ins = {}
        for ln in open(insf):
            t = ln.split()
            if t and t[0] == 'INS':
                ins[int(t[1])] = t[2] if len(t) > 2 else ''
    out = open(outf, 'a')
    seen = set()
    stat = {}
    for ln in open(witf):
        t = ln.split()
        if not t or t[0] != 'WIT':
            continue
        i, k = int(t[1]), int(t[2])
        if ids is not None and i not in ids:
            continue
        if first and (i, k) in seen:
            continue
        u, v = prs[k]
        W = cyc(w + ins[i])
        tag = f'{name}_m{i}'
        if t[3] == 'SL':
            p, K = int(t[4]), t[5]
            A = tuple(int(z) for z in t[6].split(','))
            B = tuple(int(z) for z in t[7].split(','))
            r = check_mat(W, u, v, K, p, A, B)
            line = f'MAT {tag} {W} {u} {v} {K} {p} {t[6]} {t[7]}  # SL(2,{p}) member {i}'
        else:
            g, d = t[4], int(t[5])
            X = [int(z) for z in t[6].split(',')]
            Y = [int(z) for z in t[7].split(',')]
            r, line = 'NOORBIT', None
            done = set()
            for s in range(d):
                if s in done:
                    continue
                orb, fr = [s], [s]
                seenp = {s}
                while fr:
                    q = fr.pop()
                    for j in (X[q], Y[q], X.index(q), Y.index(q)):
                        if j not in seenp:
                            seenp.add(j)
                            orb.append(j)
                            fr.append(j)
                done |= seenp
                if len(orb) < 2:
                    continue
                orb.sort()
                pos = {q: n for n, q in enumerate(orb)}
                Xo = [pos[X[q]] for q in orb]
                Yo = [pos[Y[q]] for q in orb]
                rr = check_perm(W, u, v, Xo, Yo)
                if rr == 'OK':
                    r = 'OK'
                    line = (f'PERM {tag} {W} {u} {v} {len(orb)} {",".join(map(str, Xo))} {",".join(map(str, Yo))}'
                            f'  # {g} (degree {d}) restricted to an orbit of {len(orb)} points, member {i}')
                    break
        stat[r] = stat.get(r, 0) + 1
        if r == 'OK':
            out.write(line + '\n')
            seen.add((i, k))
        else:
            print('not certified:', i, k, t[3], t[4], r)
    out.close()
    print(name, stat)


if __name__ == '__main__':
    main()
