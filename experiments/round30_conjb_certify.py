#!/usr/bin/env python3
"""Round 30, track conjb: certify an escape found by round30_conjb_scan.py and dissect it.

Steps (each an independent program; this script only chains them and summarises):
  1. engine run  r25orb --source SRC --cap CAP --store CAP+2 --prodcap CAP+12 --ref REF --stop-infinite --explain N
  2. experiments/round25_c4_chain2cert.py  -> PREFIX_<k>.json (coordinator format) and PREFIX_<k>_elem.json
  3. experiments/round24_coordinator_acverify.py on every PREFIX_<k>.json
     experiments/round24_coordinator_chirality_replay.py on every PREFIX_<k>_elem.json
  4. experiments/round29_bridges_anatomy.py on every PREFIX_<k>.json (state classification, family runs,
     non-torus segments; uses the Whitehead classifier of round28_finiteness_bridgecheck.py)
  5. group check (own code): the closure of REF together with the certified matrices (the 'automorphism'
     matrices of the certificates that passed both coordinator checkers) is computed up to 200 elements;
     more than 12 elements means an infinite subgroup of S^(U) (maximal finite subgroups of GL2(Z) have
     order <= 12), i.e. a certified escape.

Usage: python3 round30_conjb_certify.py --engine R25ORB --name NAME --source W1,W2 --ref REF --cap CAP
                                        --prefix CERTPREFIX --workdir DIR [--explain 4]
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def mul(A, B):
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


def closure(gens, limit=200):
    I = (1, 0, 0, 1)
    S = {I}
    frontier = [I]
    while frontier:
        nf = []
        for a in frontier:
            for g in gens:
                b = mul(a, g)
                if b not in S:
                    S.add(b)
                    nf.append(b)
                    if len(S) > limit:
                        return S
        frontier = nf
    return S


def run(cmd, out=None):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if out:
        with open(out, 'w') as f:
            f.write(p.stdout)
            f.write(p.stderr)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--engine', required=True)
    ap.add_argument('--name', required=True)
    ap.add_argument('--source', required=True)
    ap.add_argument('--ref', required=True)
    ap.add_argument('--cap', type=int, required=True)
    ap.add_argument('--prefix', required=True)
    ap.add_argument('--workdir', required=True)
    ap.add_argument('--explain', type=int, default=4)
    ap.add_argument('--maxorbits', type=int, default=12000000)
    a = ap.parse_args()
    os.makedirs(a.workdir, exist_ok=True)
    ex = os.path.join(a.workdir, '%s_c%d_explain.txt' % (a.name, a.cap))
    c = a.cap
    run([a.engine, '--source', a.source, '--cap', str(c), '--store', str(min(c + 2, 58)), '--prodcap', str(min(c + 12, 58)),
         '--ref', a.ref, '--stop-infinite', '--explain', str(a.explain), '--maxorbits', str(a.maxorbits)], ex)
    p = run([sys.executable, '-B', os.path.join(HERE, 'round25_c4_chain2cert.py'), ex, a.prefix])
    print(p.stdout.strip()[-2000:])
    k = 0
    good = []
    while os.path.exists('%s_%d.json' % (a.prefix, k)):
        cj = '%s_%d.json' % (a.prefix, k)
        ce = '%s_%d_elem.json' % (a.prefix, k)
        v1 = run([sys.executable, '-B', os.path.join(HERE, 'round24_coordinator_acverify.py'), cj])
        v2 = run([sys.executable, '-B', os.path.join(HERE, 'round24_coordinator_chirality_replay.py'), ce])
        ok1 = ('"ok": true' in v1.stdout) or ("'ok': True" in v1.stdout) or ('ok: true' in v1.stdout.lower())
        ok2 = ('failures: 0' in v2.stdout)
        an = run([sys.executable, '-B', os.path.join(HERE, 'round29_bridges_anatomy.py'), cj])
        anf = os.path.join(a.workdir, '%s_cert%d_anatomy.txt' % (a.name, k))
        with open(anf, 'w') as f:
            f.write(an.stdout + an.stderr)
        summ = [l for l in an.stdout.splitlines() if 'SUMMARY' in l]
        cert = json.load(open(cj))
        M = cert['automorphism']['matrix']
        mt = (M[0][0], M[0][1], M[1][0], M[1][1])
        print('CERT %s moves %d acverify %s replay %s matrix %s' % (os.path.basename(cj), len(cert['moves']),
              'OK' if ok1 else 'FAIL:' + v1.stdout.strip()[-200:], 'OK' if ok2 else 'FAIL:' + v2.stdout.strip()[-200:], M))
        print('   ' + (summ[0].strip() if summ else 'no anatomy summary'))
        if ok1 and ok2:
            good.append(mt)
        k += 1
    ref = [tuple(int(t) for t in s.split(',')) for s in a.ref.split(';')]
    S = closure(ref + good)
    print('GROUP %s: |closure(ref + %d certified matrices)| = %s -> %s' % (
        a.name, len(good), len(S) if len(S) <= 200 else '>200',
        'INFINITE (certified escape)' if len(S) > 12 else 'finite'))


if __name__ == '__main__':
    main()
