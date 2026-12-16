"""Round 54 twfam: members of W_t for the seven third partners of Theorem C (Round 53) outside Round 52's triple theorem,
one member per (frame, row), by round54_twfam_build.build; frames from results/round53_twfam_frames9.txt.
usage: python3 experiments/round54_twfam_many.py OUTDIR [T2 ...] [--frames N] [--rows N]
Writes OUTDIR/<t2>_f<i>_r<j>.txt (the member word) and prints one summary line per member."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, ab, det, PHI, C5, C7, member
import round54_twfam_build as B

HERE = os.path.dirname(os.path.abspath(__file__))
SEVEN = ['XXXXXXXYY', 'XXYXXYXXYXyxxyxxyXY', 'XXXXYXXYXXYXXYXXY', 'XXXXXXYXY', 'XXYXXYXXYXyXY', 'XXYXXYXyxxyXY', 'XYYXYYXyxyyxy']

def specs(t2):
    out = []
    for ln in open(os.path.join(HERE, '..', 'results', 'round53_twfam_frames9.txt')):
        if ln.startswith('SPEC ') and ln.split()[1].split(':')[0] == t2:
            out.append(ln.split()[1])
    if not out:   # P' = 5 frames of Round 53 #9 (results/round53_twfam_p5specs.txt: t2:X:Y:IX:IY, all P' = 5)
        for sp in open(os.path.join(HERE, '..', 'results', 'round53_twfam_p5specs.txt')).read().split():
            if sp.split(':')[0] == t2: out.append(sp + ':5')
    return out

def rows(spec):
    t2, X, Y, IX, IY, Pp = spec.split(':')
    c = C5 if Pp == '5' else C7
    d2 = red(apply((IX, IY), c))
    out = []
    for e in (1, -1):
        for k in range(-4, 5):
            w0 = cred((d2 if e == 1 else inv(d2)) + (t2 * k if k >= 0 else inv(t2) * (-k)))
            if abs(det(ab(w0), (5, 2))) == 1 and abs(det(ab(apply(PHI, w0)), (5, 2))) == 1:
                out.append((e, k))
    return out

if __name__ == '__main__':
    outdir = sys.argv[1]
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    nf = 4; nr = 2
    if '--frames' in sys.argv: nf = int(sys.argv[sys.argv.index('--frames') + 1])
    if '--rows' in sys.argv: nr = int(sys.argv[sys.argv.index('--rows') + 1])
    t2s = [a for a in args if not a.isdigit()] or SEVEN
    os.makedirs(outdir, exist_ok=True)
    for t2 in t2s:
        for i, spec in enumerate(specs(t2)[:nf]):
            for j, (e, k) in enumerate(rows(spec)[:nr]):
                t0 = time.time()
                lines = []
                w = B.build(spec, e, k, 1, 3, log=lambda *a: lines.append(' '.join(map(str, a))))
                if w is None:
                    print(f'FAIL {spec} row ({e},{k})'); print('\n'.join(lines)); continue
                _, X, Y, IX, IY, Pp = spec.split(':')
                c = C5 if Pp == '5' else C7
                k1 = member(w, C5, 'rho5'); k2 = member(apply(PHI, w), C5, 'rho5')
                k3 = member(cred(apply((X, Y), w)), c, 'rho5' if Pp == '5' else 'rho7')
                fn = os.path.join(outdir, f'{t2}_f{i}_r{j}.txt')
                open(fn, 'w').write(w + '\n')
                print(f'MEMBER {spec} row ({e},{k}) |w| = {len(w)} ab = {ab(w)} keys = {k1, k2, k3} file {fn} ({time.time() - t0:.0f}s)', flush=True)
