#!/usr/bin/env python3
"""Round 51 twfam (research/round-51-twfam.md, section 5): a scan of further members of W_t through the box-free
pipeline.  New members are produced from known ones by random insertion moves: insert, at a random cyclic position,
a random rotation of a cyclically reduced commutator [T^{+-1}, g t^{+-1} g^-1] (|g| <= 4; experiments/round41_twfam_mkins.py
T t 4), an element of [N1, N2] in N1 cap N2, so membership is preserved (R41); a move is accepted if it lengthens the
word by at most MAXLOSS letters (moves that shorten are always accepted).  Each sampled member is re-checked
(R38 keys: w in C_5, phi(w) in C_5) and run through the pipeline of round51_twfam_member.py: the core cosets (exact)
and every funnel (block automaton); the T(2,5)-partners of the four classes are recomputed with
round51_twfam_partners.py.
usage: python3 round51_twfam_scan.py INSFILE SEED MOVES SNAP MAXLOSS OUTWORDS TAG [TAG ...]
  (SNAP: sample a member every SNAP accepted moves; MOVES accepted moves per base TAG; OUTWORDS: file for the members)
       python3 round51_twfam_scan.py descend INSFILE SEED MOVES MAXLOSS OUTFILE TAG [TAG ...]
  (one walk of MOVES accepted moves per TAG; the shortest member seen is written to OUTFILE and decided)"""
import sys, os, io, random, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, apply, ab, wmin
from round38_twinf_partners import fullkey, KEY
import round51_twfam_fullfsm as F
import round51_twfam_member as M
import round51_twfam_partners as PT

STD5 = {(1, 0, 0, 1), (-1, 0, 0, 1), (2, 1, 1, 0), (-2, -1, -1, 0)}


def gain_of(W, k, n):
    lw, ln = len(W), len(n)
    c1 = 0
    while c1 < ln and c1 < lw and n[c1] == inv(W[(k - 1 - c1) % lw]):
        c1 += 1
    c2 = 0
    while c2 < ln - c1 and c2 < lw - c1 and n[ln - 1 - c2] == inv(W[(k + c2) % lw]):
        c2 += 1
    return 2 * (c1 + c2) - ln


def walk(w, ins, rng, moves, snap, maxloss):
    out, acc = [], 0
    W = w
    while acc < moves:
        k, n = rng.randrange(len(W)), rng.choice(ins)
        r = rng.randrange(len(n))
        n = n[r:] + n[:r]
        if gain_of(W, k, n) < -maxloss:
            continue
        W = cred(n + W[k:] + W[:k])
        acc += 1
        if acc % snap == 0:
            out.append(W)
    return out


def decide(w, label, path):
    with open(path, 'w') as fh:
        fh.write(w + '\n')
    tag = 'FILE:' + path
    inC5 = fullkey(5, w) == KEY[5]
    phiC5 = fullkey(5, cred(apply(('yxx', 'x'), w))) == KEY[5]
    v = ab(w)
    nmin = len(wmin(w)[0])
    res = {'P5': None, 'P7': None}
    ok_all = True
    lbs = []
    for P in (5, 7):
        cs = M.core5(w) if P == 5 else M.core7(w)
        hits = [c for c in cs if c[4]]
        cl = M.classes([c[0] for c in hits], P)
        res['P%d' % P] = sorted(tuple(c[0]) for c in cl)
        for top in (['12', 'inv'] if P == 5 else ['12', '23', 'inv']):
            for (k, d0) in ((3, 0), (4, 0), (3, 2), (4, 2), (5, 3)):
                F.KK, F.TT, F.MIND0 = k, 2 * k + 1, d0
                with contextlib.redirect_stdout(io.StringIO()):
                    ok, lb, mn0 = F.cmd_bfsm(tag, P, top)
                if ok:
                    break
            ok_all &= ok
            lbs.append(min(lb, mn0))
    with contextlib.redirect_stdout(io.StringIO()) as buf:
        cneck = PT.C.g_necklace(PT.C.g_eval(PT.C.c1, PT.C.AX, PT.C.BY))
        keys = {1: PT.C.rot_canon(cneck), -1: PT.C.rot_canon(PT.C.g_necklace(PT.C.g_inv(PT.C.g_eval(PT.C.c1, PT.C.AX, PT.C.BY))))}
        pok = PT.run(tag, keys)
    ptxt = buf.getvalue()
    partners = sorted(set(l.split(':')[0].strip() for l in ptxt.split('\n') if l.startswith('   ') and ': from' in l))
    std = set(res['P5']) <= STD5 and len(res['P5']) == 4 and not res['P7']
    typ = 'A' if tuple(abs(t) for t in v) == (7, 3) else ('B' if tuple(abs(t) for t in v) == (3, 1) else '?')
    print(f'{label}: |w| = {len(w)} (Whitehead-min {nmin}), ab {v} type {typ}, member {inC5 and phiC5}; P=5 classes '
          f'{res["P5"]}; P=7 classes {res["P7"]}; funnels {"ALL EXCLUDED" if ok_all else "NOT DECIDED"} '
          f'(min funnel bound {min(lbs)}); partners {partners} (literal checks {"OK" if pok else "FAIL"}); '
          f'{"standard: partners exactly T, t" if (std and ok_all and pok) else "NONSTANDARD / UNDECIDED"}', flush=True)
    return inC5 and phiC5 and ok_all and pok and std


def descend(w, ins, rng, moves, maxloss):
    """random insertion walk; returns the shortest member seen"""
    W, best, acc = w, w, 0
    while acc < moves:
        k, n = rng.randrange(len(W)), rng.choice(ins)
        r = rng.randrange(len(n))
        n = n[r:] + n[:r]
        if gain_of(W, k, n) < -maxloss:
            continue
        W = cred(n + W[k:] + W[:k])
        acc += 1
        if len(W) < len(best):
            best = W
    return best


def main_descend():
    """usage: python3 round51_twfam_scan.py descend INSFILE SEED MOVES MAXLOSS OUTFILE TAG [TAG ...]"""
    insf, seed, moves, maxloss, outw = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    ins = [l.strip() for l in open(insf) if l.strip()]
    rng = random.Random(seed)
    tmp = os.path.join(os.path.dirname(os.path.abspath(outw)), 'scan_tmp_word.txt')
    with open(outw, 'w') as fo:
        fo.write(f'# round51_twfam_scan.py descend {insf} {seed} {moves} {maxloss} (shortest member seen: label word)\n')
        for tag in sys.argv[7:]:
            w = cred(F.word(tag))
            b = descend(w, ins, rng, moves, maxloss)
            label = f'{tag.split("/")[-1]}-descent'
            fo.write(f'{label} {b}\n')
            fo.flush()
            decide(b, label, tmp)


def main():
    if sys.argv[1] == 'descend':
        return main_descend()
    insf, seed, moves, snap, maxloss, outw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), \
        int(sys.argv[5]), sys.argv[6]
    ins = [l.strip() for l in open(insf) if l.strip()]
    rng = random.Random(seed)
    tmp = os.path.join(os.path.dirname(os.path.abspath(outw)), 'scan_tmp_word.txt')
    nstd = ntot = 0
    with open(outw, 'w') as fo:
        fo.write(f'# round51_twfam_scan.py {insf} {seed} {moves} {snap} {maxloss} (members of W_t: label word)\n')
        for tag in sys.argv[7:]:
            w = cred(F.word(tag))
            for i, W in enumerate(walk(w, ins, rng, moves, snap, maxloss)):
                label = f'{tag.split("/")[-1]}#{i + 1}'
                fo.write(f'{label} {W}\n')
                fo.flush()
                ntot += 1
                nstd += decide(W, label, tmp)
    print(f'# scanned {ntot} members: {nstd} standard (exactly the four P = 5 classes, no P = 7 class, all funnels '
          f'excluded, partners exactly T and t); {ntot - nstd} other')


if __name__ == '__main__':
    main()
