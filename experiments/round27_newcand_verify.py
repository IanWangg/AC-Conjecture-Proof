#!/usr/bin/env python3
"""Round 27, track newcand: re-verify an escape certificate U ~AC H(U) with the coordinator tools.
(Generalisation of experiments/round26_families_verify_u17.py to any certificate pair.)

  python3 -B experiments/round27_newcand_verify.py COORD.json ELEM.json[.gz] --ref "a,b,c,d;..."

1. Coordinator verifier (experiments/round24_coordinator_acverify.py) on COORD.json; checks that the
   final tuple is exactly H(start) letter for letter for the stated automorphism H, that the images of
   H form a basis (Nielsen reduction in the coordinator verifier), and prints mu(H).
2. Three negative controls (corrupted target, flipped sign of the last multiplication, dropped last
   move): each must be rejected.
3. Coordinator chirality replay (experiments/round24_coordinator_chirality_replay.py) on ELEM.json
   (gunzipped to a temporary file if needed).
4. mu(H) is compared with the closure of the given reference group (a maximal finite group of order
   12 certified for U): mu(H) outside it means S^(U) is infinite (finite subgroups of GL2(Z) have
   order <= 12).
Run from the repository root.
"""
import copy, gzip, json, os, subprocess, sys, tempfile, time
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


def mul(p, q):
    return ((p[0][0] * q[0][0] + p[0][1] * q[1][0], p[0][0] * q[0][1] + p[0][1] * q[1][1]),
            (p[1][0] * q[0][0] + p[1][1] * q[1][0], p[1][0] * q[0][1] + p[1][1] * q[1][1]))


def closure(gens, limit=100):
    I2 = ((1, 0), (0, 1))
    seen, fr = {I2}, [I2]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                q = mul(g, h)
                if q not in seen:
                    seen.add(q)
                    nx.append(q)
                    if len(seen) > limit:
                        return seen
        fr = nx
    return seen


def main():
    args = sys.argv[1:]
    ref = []
    if '--ref' in args:
        i = args.index('--ref')
        for part in args[i + 1].split(';'):
            a, b, c, d = map(int, part.split(','))
            ref.append(((a, b), (c, d)))
        args = args[:i] + args[i + 2:]
    coord, elem = args[0], args[1]
    allok = True
    d = json.load(open(coord))
    cert = {'start': d['start'], 'generators': 'xy', 'moves': d['moves'], 'target': d['target']}
    t0 = time.time()
    r = run(cert)
    print(f"[1] coordinator verify {coord}: ok={r['ok']} moves={r.get('moves')} peak_total_length={r.get('peak_total_length')} ({time.time()-t0:.1f}s)")
    allok &= bool(r['ok'])
    a = d['automorphism']
    ix, iy = a['x'], a['y']
    img = [phi(w, ix, iy) for w in d['start']]
    tgt_ok = img == [reduce_word(t) for t in d['target']]
    basis_ok = is_basis([ix, iy], {'x', 'y'})
    vx, vy = expvec(ix), expvec(iy)
    M = ((vx[0], vy[0]), (vx[1], vy[1]))
    print(f"    target == H(start) letter for letter: {tgt_ok}; H(x), H(y) basis: {basis_ok}; mu(H) = {[list(M[0]), list(M[1])]}")
    allok &= tgt_ok and basis_ok
    # negative controls
    bad1 = copy.deepcopy(cert)
    bad1['target'] = [bad1['target'][0] + 'x', bad1['target'][1]]
    bad2 = copy.deepcopy(cert)
    for k in range(len(bad2['moves']) - 1, -1, -1):
        if bad2['moves'][k]['op'] == 'mul':
            bad2['moves'][k]['sign'] = -bad2['moves'][k]['sign']
            break
    bad3 = copy.deepcopy(cert)
    bad3['moves'] = bad3['moves'][:-1]
    neg = [run(b)['ok'] for b in (bad1, bad2, bad3)]
    print(f"[2] negative controls (corrupted target, flipped last multiplication sign, dropped last move): ok = {neg}")
    allok &= not any(neg)
    # chirality replay of the elementary certificate
    path = elem
    tmp = None
    if elem.endswith('.gz'):
        tmp = tempfile.NamedTemporaryFile(suffix='.json', delete=False)
        tmp.write(gzip.open(elem).read())
        tmp.close()
        path = tmp.name
    t0 = time.time()
    p = subprocess.run([sys.executable, '-B', 'experiments/round24_coordinator_chirality_replay.py', path],
                       capture_output=True, text=True)
    print('[3] chirality replay:', p.stdout.strip().replace('\n', ' | '), f'({time.time()-t0:.1f}s)')
    allok &= 'failures: 0 of 1' in p.stdout
    if tmp:
        os.unlink(tmp.name)
    if ref:
        G = closure(ref)
        inG = M in G
        Gx = closure(ref + [M], limit=13)
        print(f"[4] reference group order {len(G)}; mu(H) in it: {inG}; group generated with mu(H): "
              f"{'INFINITE (more than 12 elements)' if len(Gx) > 12 else len(Gx)}")
        allok &= (not inG) and len(Gx) > 12
    print('ALL CHECKS PASSED' if allok else 'SOME CHECK FAILED')


if __name__ == '__main__':
    main()
