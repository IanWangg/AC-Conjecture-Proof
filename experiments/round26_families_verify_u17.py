#!/usr/bin/env python3
"""Round 26 track families: re-verify the U17 escape certificate with the coordinator tools.

  python3 -B experiments/round26_families_verify_u17.py [--elem SCRATCHDIR]

1. Coordinator verifier (experiments/round24_coordinator_acverify.py) on
   certificates/round26_families_u17_escape_coord.json; checks that the final tuple is exactly H(start)
   for the stated automorphism H, that H's images form a basis (Nielsen reduction), and prints mu(H).
2. Three negative controls (corrupted target, flipped sign of the last multiplication, dropped last
   move): each must be rejected.
3. With --elem DIR: gunzips certificates/round26_families_u17_escape_elem.json.gz into DIR and runs
   the coordinator chirality replay (experiments/round24_coordinator_chirality_replay.py) on it.
Run from the repository root.
"""
import copy, gzip, json, os, shutil, subprocess, sys, time
sys.path.insert(0, 'experiments')
from round24_coordinator_acverify import verify, reduce_word, is_basis, CertificateError

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def phi(w, ix, iy):
    return reduce_word(''.join({'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}[c] for c in w))


def expvec(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def run(cert):
    try:
        return verify(cert)
    except CertificateError as e:
        return {'ok': False, 'error': str(e)}


def main():
    path = 'certificates/round26_families_u17_escape_coord.json'
    d = json.load(open(path))
    cert = {'start': d['start'], 'generators': 'xy', 'moves': d['moves'], 'target': d['target']}
    t0 = time.time()
    r = run(cert)
    print(f"[1] coordinator verify {path}: ok={r['ok']} moves={r['moves']} peak_total_length={r['peak_total_length']} ({time.time()-t0:.1f}s)")
    a = d['automorphism']
    ix, iy = a['x'], a['y']
    img = [phi(w, ix, iy) for w in d['start']]
    same = img == [reduce_word(w) for w in d['target']]
    basis = is_basis([ix, iy], {'x', 'y'})
    M = [[expvec(ix)[0], expvec(iy)[0]], [expvec(ix)[1], expvec(iy)[1]]]
    print(f"    target == H(start) letter for letter: {same};  H(x), H(y) a basis (Nielsen): {basis};  "
          f"|H(x)|={len(ix)} |H(y)|={len(iy)};  mu(H) = {M} (stated {a.get('matrix')})")
    ok_all = r['ok'] and same and basis
    # negative controls
    c1 = copy.deepcopy(cert); c1['target'] = [cert['target'][0] + 'x', cert['target'][1]]
    c2 = copy.deepcopy(cert)
    k = max(i for i, m in enumerate(c2['moves']) if m['op'] == 'mul'); c2['moves'][k]['sign'] *= -1
    c3 = copy.deepcopy(cert); c3['moves'] = c3['moves'][:-1]
    for name, c in [('corrupted target', c1), (f'flipped sign of move {k} (last mul)', c2), ('dropped last move', c3)]:
        rr = run(c)
        print(f"[2] negative control, {name}: ok={rr['ok']}")
        ok_all = ok_all and not rr['ok']
    if '--elem' in sys.argv:
        dd = sys.argv[sys.argv.index('--elem') + 1]
        os.makedirs(dd, exist_ok=True)
        ef = os.path.join(dd, 'u17_escape_elem.json')
        with gzip.open('certificates/round26_families_u17_escape_elem.json.gz', 'rb') as fi, open(ef, 'wb') as fo:
            shutil.copyfileobj(fi, fo)
        t0 = time.time()
        p = subprocess.run([sys.executable, '-B', 'experiments/round24_coordinator_chirality_replay.py', ef],
                           capture_output=True, text=True)
        print(f"[3] coordinator chirality replay ({time.time()-t0:.0f}s):")
        print('    ' + p.stdout.strip().replace('\n', '\n    '))
        if p.returncode != 0 or 'failures: 0' not in p.stdout:
            ok_all = False
            print(p.stderr[-2000:])
    print('ALL CHECKS PASSED' if ok_all else 'SOME CHECK FAILED')


if __name__ == '__main__':
    main()
