#!/usr/bin/env python3
"""Round 37, track exact: cross-family (FAMOPEN) cases of round37_exact_open runs -> certificates in the format of
experiments/round36_coord_sepcheck.py (MAT / PERM / FTHREE lines).

Steps (research/round-37-exact.md §3):
  cases     python3 round37_exact_sep.py cases TAG RUNOUT... > TAG.cases
            every FAMOPEN line "FAMOPEN W .. s1 .. tau .. -> u s2 v g .." gives the case (W, u, v): is u ~ v^{+-1} in G_W?
            Distinct cases up to the canonical keys (W up to rotation/inversion, {u, v} up to rotation/inversion).
  reuse     python3 round37_exact_sep.py reuse TAG.cases > TAG.reuse
            a case with the keys of a SEP line of certificates/round36_fthree_*_{permsep,sl2sep}.txt becomes an FTHREE line;
            a case with the keys of a MAT/PERM line of results/round36_coord_torus_undecided.txt or of an earlier file given
            with --prev becomes a copy of that line (relabelled); the rest is written as "NEW name W u v" for sepsearch.
  mat       python3 round37_exact_sep.py mat SEPSEARCH_OUT > lines   (SEPARATED lines of round36_coord_sepsearch -> MAT lines)
  perm      python3 round37_exact_sep.py perm TAG.new LISFILE > lines  (cycle types in the transitive representations of LISFILE)
  assemble  python3 round37_exact_sep.py assemble TAG.reuse SEPSEARCH_OUT [PERMLINES...] > certificates/round37_exact_TAG_sep.txt
            FTHREE and copied lines of TAG.reuse, MAT lines for the SEPARATED lines of the sepsearch output, PERM lines of the
            given files; every NEW case without a line is reported as "# UNDECIDED name W u v" (and counted in the header).
"""
import sys, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    o = []
    for ch in w:
        if o and o[-1] == INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cyc(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def winv(w): return ''.join(INV[c] for c in reversed(w))
def ckey(w):
    w = cyc(w); wi = winv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [wi[i:] + wi[:i] for i in range(len(wi))]) if w else ''
def key(W, u, v): return (ckey(W), frozenset([ckey(u), ckey(v)]))

def cases(tag, files):
    seen = {}; nlines = 0
    for fn in files:
        for line in open(fn):
            if not line.startswith('FAMOPEN '): continue
            f = line.split(); nlines += 1
            W = f[2]; u = f[f.index('->') + 1]; v = f[f.index('s2') + 1]; g = f[f.index('g') + 1]
            k = key(W, u, v)
            if k not in seen: seen[k] = (W, u, v, g, os.path.basename(fn))
    print(f'# {tag}: {nlines} FAMOPEN lines, {len(seen)} distinct cases (keys: W up to rotation/inversion, {{u, v}} up to rotation/inversion)')
    for i, (k, (W, u, v, g, fn)) in enumerate(sorted(seen.items(), key=lambda kv: (len(kv[1][0]), kv[1]))):
        print(f'CASE {tag}_{i} {W} {u} {v} g {g} run {fn}')

def reuse(casefile, prev):
    fth = {}
    for path in sorted(glob.glob(os.path.join(ROOT, 'certificates', 'round36_fthree_*_permsep.txt')) + glob.glob(os.path.join(ROOT, 'certificates', 'round36_fthree_*sl2sep.txt'))):
        for l in open(path):
            if l.startswith('SEP '):
                t = l.split(); fth.setdefault(key(t[1], t[2], t[3]), os.path.basename(path))
    coord = {}
    for path in [os.path.join(ROOT, 'results', 'round36_coord_torus_undecided.txt')] + prev:
        for l in open(path):
            if l.startswith(('MAT ', 'PERM ')):
                t = l.split('#')[0].split(); coord.setdefault(key(t[2], t[3], t[4]), t)
    nf = nc = nn = 0
    for l in open(casefile):
        if not l.startswith('CASE '): continue
        t = l.split(); name, W, u, v = t[1], t[2], t[3], t[4]; k = key(W, u, v)
        if k in fth: print(f'FTHREE {name} {W} {u} {v} {fth[k]}'); nf += 1
        elif k in coord:
            c = coord[k]; print(' '.join([c[0], name, W, u, v] + c[5:]) + f'  # quotient of an earlier line with the same keys ({c[1]} {c[2]} {c[3]} {c[4]})'); nc += 1
        else: print(f'NEW {name} {W} {u} {v}'); nn += 1
    print(f'# reuse: FTHREE {nf}, copied MAT/PERM {nc}, new {nn}')

def mat(sepout):
    for l in open(sepout):
        t = l.split()
        if len(t) >= 5 and t[2] == 'SEPARATED':
            name, grp = t[0], t[1]; a = t[3][3:-1]; b = t[4][3:-1]; W = t[5][2:] if t[5].startswith('W=') else None
            print(f'MATRAW {name} {grp[0]} {grp[1:]} {a} {b}')

def perm(newfile, lisfile):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import round37_exact_infstab as R
    reps = {}
    for line in open(lisfile):
        f = line.split()
        if len(f) < 3 or f[0].startswith('#'): continue
        w, n = f[0], int(f[1]); X = list(map(int, f[2:2 + n])); Y = list(map(int, f[2 + n:2 + 2 * n]))
        reps.setdefault(ckey(w), []).append((X, Y))
    for l in open(newfile):
        t = l.split()
        if not t or t[0] != 'NEW': continue
        name, W, u, v = t[1:5]; done = False
        for X, Y in reps.get(ckey(W), []):
            if R.ctype(R.perm_word(u, X, Y)) != R.ctype(R.perm_word(v, X, Y)):
                print(f'PERM {name} {W} {u} {v} {len(X)} {",".join(map(str, X))} {",".join(map(str, Y))}'); done = True; break
        if not done: print(f'NOSEP {name} {W} {u} {v}')

def assemble(reusefile, sepout, permfiles):
    new = {}; lines = []; counts = {}
    for l in open(reusefile):
        t = l.split()
        if not t or t[0].startswith('#'): continue
        if t[0] == 'NEW': new[t[1]] = t[2:5]
        else: lines.append(l.rstrip('\n')); counts[t[0]] = counts.get(t[0], 0) + 1
    done = set()
    for l in open(sepout):
        t = l.split()
        if len(t) >= 5 and t[2] == 'SEPARATED' and t[0] in new:
            name, grp = t[0], t[1]; a = t[3][3:-1]; b = t[4][3:-1]; W, u, v = new[name]
            lines.append(f'MAT {name} {W} {u} {v} {grp[0]} {grp[1:]} {a} {b}'); done.add(name); counts['MAT'] = counts.get('MAT', 0) + 1
    for pf in permfiles:
        for l in open(pf):
            t = l.split()
            if t and t[0] == 'PERM' and t[1] in new and t[1] not in done:
                lines.append(l.rstrip('\n')); done.add(t[1]); counts['PERM'] = counts.get('PERM', 0) + 1
    und = [n for n in new if n not in done]
    print(f'# lines by type: {dict(sorted(counts.items()))}; undecided {len(und)}')
    for l in lines: print(l)
    for n in und: print(f'# UNDECIDED {n} ' + ' '.join(new[n]))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'cases': cases(sys.argv[2], sys.argv[3:])
    elif mode == 'reuse':
        prev = sys.argv[sys.argv.index('--prev') + 1:] if '--prev' in sys.argv else []
        reuse(sys.argv[2], prev)
    elif mode == 'mat': mat(sys.argv[2])
    elif mode == 'perm': perm(sys.argv[2], sys.argv[3])
    elif mode == 'assemble': assemble(sys.argv[2], sys.argv[3], sys.argv[4:])
