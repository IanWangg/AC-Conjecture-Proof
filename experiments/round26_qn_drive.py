#!/usr/bin/env python3
"""Round 26 (qn track): driver for the run-adaptive (relator-targeted) search in
Q_n = <x,y | [x,y]^n> or <x,y | R^m>.

For each group it tries a list of (cap N, slack DELTA, run threshold R0) settings with the engine
experiments/round26_qn_bfs.cpp (binaries passed with --bin / --bin128), stops at the first HIT,
compiles the literal cyclic path into a round24-quotient-ac-v1 certificate with the Round 24
builders (round24_quotients_cert.py for [x,y]^n, round24_quotients_cert_gen.py otherwise) and
replays it with the three existing checkers:
  experiments/round24_coordinator_quotient_replay.py, round24_quotients_verify.py,
  round24_quotients_replay3.py.
Usage:
  python3 -B experiments/round26_qn_drive.py --bin ./qbfs --bin128 ./qbfs128 --work DIR \
      --R xyXY --m 12 [--configs "22,16,16;22,16,14"] [--certdir certificates] [--time 1500]
Default configs (n = |S|/4 for [x,y]^n): (22, 2n-8, r) for r in 2n-8, 2n-6, 2n-7, 2n-9, 2n-10,
then (22, 2n-6, 2n-8) and (24, 2n-8, 2n-8).
"""
import argparse, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bin', required=True)
    ap.add_argument('--bin128', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--R', default='xyXY')
    ap.add_argument('--m', type=int, required=True)
    ap.add_argument('--configs', default='')
    ap.add_argument('--certdir', default='')
    ap.add_argument('--tag', default='')
    ap.add_argument('--time', type=int, default=1500)
    ap.add_argument('--symm', default='auto')
    ap.add_argument('--start', nargs=2, default=['xxxYYYY', 'xyxYXY'])
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    S = a.R * a.m
    K0 = len(S) // 2 + 1
    if a.configs:
        cfgs = [tuple(int(v) for v in c.split(',')) for c in a.configs.split(';')]
    else:
        n = a.m if a.R == 'xyXY' else (K0 - 1) // 2
        cfgs = [(22, 2 * n - 8, r) for r in (2 * n - 8, 2 * n - 6, 2 * n - 7, 2 * n - 9, 2 * n - 10)]
        cfgs += [(22, 2 * n - 6, 2 * n - 8), (24, 2 * n - 8, 2 * n - 8)]
    tag = a.tag or ('Q%d' % a.m if a.R == 'xyXY' else '%s_%d' % (a.R, a.m))
    log = open(os.path.join(a.work, 'drive_%s.log' % tag), 'a')
    for (N, D, R0) in cfgs:
        binary = a.bin128 if N + D > 36 else a.bin
        out = os.path.join(a.work, '%s_%d_%d_%d.txt' % (tag, N, D, R0))
        cmd = [binary, '--R', a.R, '--m', str(a.m), '--cap', str(N), '--delta', str(D), '--r0', str(R0),
               '--symm', a.symm, '--start', a.start[0], a.start[1],
               '--dir', os.path.join(a.work, 'run_' + tag), '--time', str(a.time), '--expect', '20']
        t0 = time.time()
        r = run(cmd)
        open(out, 'w').write(r.stdout)
        first = r.stdout.splitlines()[0] if r.stdout else 'NO OUTPUT rc=%d' % r.returncode
        print(first, flush=True)
        log.write('%s %s\n' % (' '.join(cmd), first)); log.flush()
        if not first.startswith('HIT'):
            continue
        path = os.path.join(a.work, '%s_path.txt' % tag)
        open(path, 'w').write('\n'.join(r.stdout.splitlines()[1:]) + '\n')
        cert = os.path.join(a.certdir or a.work, 'round26_qn_ak3_%s.json' % tag)
        if a.R == 'xyXY':
            b = run([sys.executable, '-B', os.path.join(HERE, 'round24_quotients_cert.py'), '--n', str(a.m),
                     '--path', path, '--out', cert, '--start', a.start[0], a.start[1]])
        else:
            b = run([sys.executable, '-B', os.path.join(HERE, 'round24_quotients_cert_gen.py'), '--R', a.R,
                     '--m', str(a.m), '--path', path, '--out', cert, '--start', a.start[0], a.start[1]])
        print('builder:', b.stdout.strip(), b.stderr.strip()[-300:], flush=True)
        if b.returncode != 0:
            log.write('builder failed\n')
            return 2
        d = json.load(open(cert))
        d['search'] = {'engine': 'experiments/round26_qn_bfs.cpp', 'cap': N, 'delta': D, 'r0': R0,
                       'symmetry': a.symm, 'result_line': first}
        json.dump(d, open(cert, 'w'), indent=0)
        ok = True
        for chk in ('round24_coordinator_quotient_replay.py', 'round24_quotients_verify.py', 'round24_quotients_replay3.py'):
            c = run([sys.executable, '-B', os.path.join(HERE, chk), cert], cwd=os.path.dirname(HERE))
            line = c.stdout.strip().splitlines()[0] if c.stdout.strip() else ''
            print('  %s rc=%d %s' % (chk, c.returncode, line[:150]), flush=True)
            log.write('  %s rc=%d %s\n' % (chk, c.returncode, line[:150]))
            ok = ok and c.returncode == 0
        log.write('CERT %s %s\n' % (cert, 'OK' if ok else 'FAIL')); log.flush()
        print('CERT', cert, 'OK' if ok else 'FAIL', flush=True)
        return 0 if ok else 3
    log.write('no hit for %s\n' % tag)
    return 1


if __name__ == '__main__':
    sys.exit(main())
