#!/usr/bin/env python3
"""Round 41, track kfree: Question 3 -- the NEWTEMP and NOSHAPE cross-family cases of V20b bwl 26 and F3 bwl 21.

Round 40 (experiments/round40_kfree_classify.py) split the FAMOPEN lines of the two certificate files into QUESTION,
SAME, NEWTEMP (known shape, unknown partner template) and NOSHAPE (relator shape not among Round 39's 93 multi-K shapes).
Here:
  NEWTEMP: every unknown partner p is compared, at the case's own K, with every template T of the shape (instantiated at
    K): p ~ T^{+-1} mod W by 0, 1 or 2 relator applications (Lemma 1 rotation-pair scan, meet in the middle).  A hit
    assigns p to T's component, so the case becomes a case of an existing question (or SAME = an elimination candidate,
    which would contradict the case's separation certificate).
  NOSHAPE: grouped by Round 38 relator shape (canonical frame, x-runs a + bK); reports cases, K values, the exponent
    sums (framed or not), and whether the shape is one of Round 38's single-K shapes.
Every line of both files is itself a coordinator-checked separation certificate at its own K.
Usage: python3 experiments/round41_kfree_q3.py [--qjson Q.json] CERT [CERT ...]
  --qjson: the question list of experiments/round40_kfree_questions.py (--json); with it, every NEWTEMP assignment is
  mapped to its Question-1 question and the question's status after Rounds 40-41 is printed.
"""
import sys, json
from collections import Counter, defaultdict
sys.path.insert(0, 'experiments')
from round39_collapse_lib import (load_classification, cred, ckey, tokenize_cyc, partner_zsum, hkey, hparse, shape_H,
                                  check_shape_word, hinst)

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))] or ['']


def one_step(W, u):
    W = cred(W); u = cred(u)
    out = set()
    for Wr in (W, inv(W)):
        for a in rots(Wr):
            for b in rots(u):
                out.add(ckey(a + b))
    return out


def nbhd(W, w):
    return one_step(W, w) | one_step(W, inv(w))


def keys(w):
    return {ckey(w), ckey(inv(w))}


# status of the 120 Question-1 questions after Round 40 (research/round-40-kfree.md) and Round 41 (this track)
OPEN_UNIFORM = {8: 'Q8 shape 77: SL(2)-blind; separated at each case K by its certificate line; no uniform proof',
                9: 'Q9 shape 78: SL(2)-blind; separated at each case K by its certificate line; no uniform proof',
                107: 'Q107 shape 66: SL(2)-blind; separated at each case K by its certificate line; no uniform proof'}
SPECIAL = {85: 'Q85 shape 7: proved for every K >= 2 (Round 41 Bass-Serre)',
           76: 'Q76 shape 7: proved for every K >= 3 (Round 40); CONJUGATE at K = 2 (Round 41, Lean)'}


def qstatus(qi, K):
    if qi in OPEN_UNIFORM:
        return 'OPEN-UNIFORM (' + OPEN_UNIFORM[qi] + ')'
    if qi == 76 and K == 2:
        return 'CONJUGATE-AT-K=2(!)'
    if qi in SPECIAL:
        return 'PROVED (' + SPECIAL[qi] + ')'
    return 'PROVED (Round 40: every K >= 2)'


def main():
    qjson = None
    if len(sys.argv) > 2 and sys.argv[1] == '--qjson':
        qjson = json.load(open(sys.argv[2]))
        del sys.argv[1:3]
    qmap = {}
    if qjson is not None:
        for i, q in enumerate(qjson):
            qmap[(q['shape'], tuple(sorted((q['a'], q['b']))))] = i
    g, rows = load_classification()
    r38 = {sh: len(cs) for sh, cs in rows}
    r38K = {sh: sorted({d['K'] for d in cs}) for sh, cs in rows}
    ids = json.load(open('results/round39_collapse_ids.json'))
    shapes = {s['sh']: s for s in ids['shapes']}
    tkey = {s['sh']: {hkey(hparse(t['h'])): (name, t['comp']) for name, t in s['templates'].items()}
            for s in ids['shapes']}
    tot = Counter()
    newres = Counter()
    newdetail = defaultdict(Counter)
    noshape = defaultdict(lambda: {'n': 0, 'K': set(), 'files': Counter()})
    cache = {}
    for fn in sys.argv[1:]:
        tag = fn.split('/')[-1]
        for l in open(fn):
            if l.startswith('#') or not l.strip():
                continue
            f = l.split()
            if f[0] not in ('MAT', 'PERM', 'FTHREE'):
                continue
            d = {'W': f[2], 'u': f[3], 'v': f[4]}
            sh, K, pr, fi = g['pair_template'](d)
            if sh not in shapes:
                tot[(tag, 'NOSHAPE')] += 1
                e = noshape[sh]; e['n'] += 1; e['K'].add(K); e['files'][tag] += 1
                continue
            S = shapes[sh]
            fr = g['SIGNED'][fi]
            Wc, uc, vc = cred(fr(f[2])), cred(fr(f[3])), cred(fr(f[4]))
            W_h = shape_H(sh)
            comps = []
            for p in (uc, vc):
                th = tokenize_cyc(p, K, partner_zsum(W_h, p, K))
                comps.append(tkey[sh].get(hkey(th)))
            if None not in comps:
                tot[(tag, 'QUESTION' if comps[0][1] != comps[1][1] else 'SAME')] += 1
                continue
            tot[(tag, 'NEWTEMP')] += 1
            # assign unknown partners
            T_inst = {name: cred(hinst(hparse(t['h']), K)) for name, t in S['templates'].items()}
            ck = (sh, K)
            if ck not in cache:
                cache[ck] = {name: (keys(w), nbhd(Wc, w)) for name, w in T_inst.items()}
            tn = cache[ck]
            res = []
            for p, cmp in zip((uc, vc), comps):
                if cmp is not None:
                    res.append((cmp[1], 0)); continue
                kp = keys(p)
                hit = None
                for name, (kT, _) in tn.items():
                    if kp & kT:
                        hit = (S['templates'][name]['comp'], 0); break
                if hit is None:
                    n1 = nbhd(Wc, p)
                    for name, (kT, nT) in tn.items():
                        if n1 & kT:
                            hit = (S['templates'][name]['comp'], 1); break
                    if hit is None:
                        for name, (kT, nT) in tn.items():
                            if n1 & nT:
                                hit = (S['templates'][name]['comp'], 2); break
                res.append(hit)
            if None in res:
                verdict = 'UNASSIGNED'
            elif res[0][0] == res[1][0]:
                verdict = 'SAME(!)'
            else:
                verdict = 'QUESTION %s/%s' % tuple(sorted((res[0][0], res[1][0])))
            steps = max(r[1] for r in res if r is not None) if None not in res else -1
            newres[(S['shape'], verdict.split()[0])] += 1
            newdetail[S['shape']][(verdict, steps, K)] += 1
    print('# Round 41 kfree question 3:', ' '.join(sys.argv[1:]))
    for k in sorted(tot):
        print('TOTAL', k[0], k[1], tot[k])
    print('# NEWTEMP cases: assignment of the unknown templates (at the case K; steps = relator applications)')
    qtally = Counter()
    for s in sorted(newdetail):
        for (verdict, steps, K), n in sorted(newdetail[s].items()):
            extra = ''
            if qjson is not None and verdict.startswith('QUESTION'):
                pair = tuple(sorted(verdict.split()[1].split('/')))
                qi = qmap.get((s, pair))
                if qi is None:
                    extra = ' -> NEW PAIR (not among the 120 questions)'
                    qtally[('NEW PAIR', s)] += n
                else:
                    st = qstatus(qi, K)
                    extra = ' -> Q%d %s' % (qi, st)
                    qtally[(st.split()[0], qi)] += n
            print('NEWTEMP shape %d K=%d %s steps<=%d : %d cases%s' % (s, K, verdict, steps, n, extra))
    if qjson is not None:
        print('# NEWTEMP tally by status of the question reached (status, question index or shape): cases')
        for k in sorted(qtally, key=str):
            print('NEWTEMP_STATUS', k[0], k[1], qtally[k])
    print('# NOSHAPE shapes: cases, K values, in Round 38 table (cases there, K there)')
    ns = sorted(noshape.items(), key=lambda kv: -kv[1]['n'])
    multi = sum(1 for sh, e in ns if len(e['K']) > 1)
    print('NOSHAPE_SUMMARY shapes %d, cases %d, multi-K among new %d, already in Round 38 table %d' % (
        len(ns), sum(e['n'] for _, e in ns), multi, sum(1 for sh, _ in ns if sh in r38)))
    for sh, e in ns:
        print('NOSHAPE %4d K=%s R38=%s files=%s | %s' % (e['n'], sorted(e['K']), (r38.get(sh), r38K.get(sh)),
                                                       dict(e['files']), sh))


if __name__ == '__main__':
    main()
