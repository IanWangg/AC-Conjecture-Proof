"""Round 27 / cokernel: AK(3) in the F2'' towers <x,y | R^m>.

For every class representative R of cyclically reduced words of F2'' of the given lengths
(experiments/round27_cokernel_f2pp_enum.py: classes up to rotation, inversion and the 8 signed
letter permutations, which are automorphisms of F2; AK(3)'s AC class is Aut(F2)-closed, so the
tower of R obstructs AK(3) iff the tower of any automorphic image does), run the Round 26
relator-targeted search (experiments/round26_qn_drive.py + experiments/round26_qn_bfs.cpp) from
AK(3) = (xxxYYYY, xyxYXY).  The driver compiles every HIT into a round24-quotient-ac-v1
certificate and replays it with the three coordinator checkers; this script copies certified hits
to certificates/round27_cokernel_f2pp_L<L>_<k>_m<m>.json and prints one summary line per job.

Usage (one heavy job, single-threaded; see research/round-27-cokernel.md):
  nice -n 10 bash -c 'ulimit -v 3000000; python3 -B experiments/round27_cokernel_f2pp_batch.py \
      --bin QN_BFS --work SCRATCH --jobs "16:2,18:2,14:3,20:2" --time 180'
A job "L:m" runs all classes of length L with exponent m; configs (cap, delta, r0) are chosen
from K0 = floor(L*m/2)+1, the Dehn threshold.
"""
import argparse
import importlib.util
import os
import shutil
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_enum():
    spec = importlib.util.spec_from_file_location(
        'f2pp_enum', os.path.join(ROOT, 'experiments', 'round27_cokernel_f2pp_enum.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def classes(enum, L):
    reps = sorted({enum.canon(w) for w in enum.enum(L)})
    return [r for r in reps if not enum.is_power(r)]


def configs_for(L, m):
    k0 = (L * m) // 2 + 1
    base = k0 + 5
    return ';'.join([f'{base},0,1000', f'{base + 2},0,1000', f'{base},8,{k0}', f'{base + 4},0,1000'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bin', required=True)
    ap.add_argument('--bin128', default=None)
    ap.add_argument('--work', required=True)
    ap.add_argument('--jobs', required=True)
    ap.add_argument('--time', type=int, default=180)
    ap.add_argument('--only', default=None, help='comma-separated class indices to run')
    a = ap.parse_args()
    enum = load_enum()
    os.makedirs(a.work, exist_ok=True)
    for job in a.jobs.split(','):
        L, m = map(int, job.split(':'))
        reps = classes(enum, L)
        for k, R in enumerate(reps):
            if a.only is not None and str(k) not in a.only.split(','):
                continue
            assert enum.in_f2pp(R) and enum.cyc_reduced(R)
            cfg = configs_for(L, m)
            work = os.path.join(a.work, f'L{L}_{k}_m{m}')
            os.makedirs(work, exist_ok=True)
            cmd = [sys.executable, '-B', os.path.join(ROOT, 'experiments', 'round26_qn_drive.py'),
                   '--bin', a.bin, '--bin128', a.bin128 or a.bin, '--work', work, '--R', R,
                   '--m', str(m), '--configs', cfg, '--certdir', work, '--time', str(a.time)]
            t0 = time.time()
            p = subprocess.run(cmd, capture_output=True, text=True)
            dt = time.time() - t0
            out = p.stdout + p.stderr
            status = 'NOHIT'
            for line in out.splitlines():
                if line.startswith('CERT') and line.rstrip().endswith('OK'):
                    status = 'CERT_OK'
            hitline = next((l for l in out.splitlines() if l.startswith('HIT')), '')
            tag = f'L{L}_{k}_m{m}'
            if status == 'CERT_OK':
                src = os.path.join(work, f'round26_qn_ak3_{R}_{m}.json')
                dst = os.path.join(ROOT, 'certificates', f'round27_cokernel_f2pp_{tag}.json')
                shutil.copyfile(src, dst)
            print(f'{tag} R={R} m={m} K0={(L * m) // 2 + 1} configs={cfg} status={status} '
                  f'wall={dt:.1f}s', flush=True)
            if hitline:
                print('   ' + hitline, flush=True)
            else:
                for line in out.splitlines():
                    if line.startswith(('NOHIT', 'INCOMPLETE')):
                        print('   ' + line, flush=True)


if __name__ == '__main__':
    main()
