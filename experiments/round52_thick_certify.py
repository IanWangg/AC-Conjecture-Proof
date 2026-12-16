#!/usr/bin/env python3
"""Round 52 (track thick): the automated certification chain for doubly-minimal-only (D_FAIL) orbits
(research/round-52-thick.md section 2.3).  Written for this round; it only drives the Round 48-51 programs and adds two
small passes of its own.  Every certificate it writes is a permutation image (right action) of <x, y, z | R> in which
every relator acts trivially and some generator does not, in the format of experiments/round48_thick_permcheck.py, and
the script runs that GAP-free checker on its output at the end.

Passes, each on the rows not yet certified:
  1. pslq 61 11 --trace                      PSL(2,p) images, p <= 61 (complete for eliminable rows, absolutely
                                             irreducible images; three-generator branch p <= 11)
  2. lowidx 8 BUDGET                         transitive actions on <= 8 points
  3. m3s --steps TABLES + transport          the image of a certified non-S3 target pulled back along an M3 step
  4. pslq 211 13 --trace --pmin 62
  5. subst + pslq (new)                      Nielsen transvections g -> g h^k / h^k g (|k| <= KMAX, up to two of them)
                                             that make some generator occur exactly once in some relator; pslq (trace
                                             mode, complete per prime for eliminable rows) on the transformed
                                             presentation phi(R); the certificate of R is rho'(phi(g)) (phi in Aut F3,
                                             so <R> and <phi(R)> give isomorphic groups and rho' o phi kills R)
  6. m3s with this run's certified orbits as an extra table + transport
  7. GAP: one GQuotients call per group with the ExcludedOrders pre-test switched off (round51_thick_gapone.py),
     TIMEOUT seconds per orbit
  8. charvar + pslq (new): the SL(2,C) character variety of a 2-generator reduction (the key, or its first Nielsen
     substitution with an eliminable generator) is computed in Singular (round52_thick_charvar.py); primes q at which a
     zero-dimensional component has an F_q-rational point are candidates, and pslq searches PSL(2,q) at each of them
     (this finds the large primes of triangle-group quotients automatically: Round 51's t13 gives q = 419)
Rows left after pass 7 are written to OUT.missing.txt.

Usage: python3 -I -B round52_thick_certify.py ROWS.tsv OUTDIR --bin BINDIR --tables T1[,T2..] --certs C1[,C2..]
         [--passes 12345678] [--gaptimeout 240] [--kmax 5] [--lowbudget 2000000] [--substp 61] [--passtimeout SEC] [--deadline EPOCH]
  ROWS.tsv: key <tab> m ;  BINDIR holds pslq, lowidx, m3s (builds of the Round 48/49 sources);
  TABLES: classification tables for m3s (key <tab> m <tab> S3|NONS3 <tab> reason); CERTS: certificate JSON files whose
  keys may be M3 targets.  Output: OUTDIR/cert.json, OUTDIR/summary.txt, OUTDIR/missing.tsv, per-pass logs.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
INVL = {c: c.swapcase() for c in 'xyzXYZ'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INVL[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INVL[w[-1]]:
        w = w[1:-1]
    return w


def inv(w):
    return ''.join(INVL[c] for c in reversed(w))


def heavy(cmd, fin, fout, timeout=None):
    """run a heavy command under nice -n 10 and ulimit -v 3000000 (strings, no shell injection: paths are ours)"""
    full = ['nice', '-n', '10', 'bash', '-c', 'ulimit -v 3000000; exec "$@"', 'heavy'] + cmd
    with open(fin) as fi, open(fout, 'w') as fo:
        try:
            subprocess.run(full, stdin=fi, stdout=fo, stderr=subprocess.DEVNULL, timeout=timeout, check=False)
        except subprocess.TimeoutExpired:
            return False
    return True


class Chain:
    def __init__(self, rows, outdir, a):
        self.rows, self.out, self.a = rows, outdir, a
        self.cert, self.src = {}, {}
        self.log = open(os.path.join(outdir, 'summary.txt'), 'a')

    def left(self):
        return [k for k in self.rows if k not in self.cert]

    def note(self, s):
        print(s, flush=True)
        self.log.write(s + '\n')
        self.log.flush()

    def add(self, key, method, detail, how):
        if key in self.rows and key not in self.cert and 'IMG' in detail and method in ('QUOT', 'LOWINDEX'):
            self.cert[key] = {'minlen': self.rows[key], 'method': method, 'detail': detail}
            self.src[key] = how
            return True
        return False

    def write_rows(self, keys, fn):
        with open(fn, 'w') as fh:
            for k in keys:
                fh.write('%s\t%d\n' % (k, self.rows[k]))

    def read_txt(self, fn, how, keymap=None):
        n = 0
        for line in open(fn):
            f = line.rstrip('\n').split('\t')
            if len(f) != 2:
                continue
            for meth in ('LOWINDEX', 'QUOT'):
                if f[1].startswith(meth + ' '):
                    det = f[1][len(meth) + 1:]
                    if keymap is not None:
                        if f[0] not in keymap:
                            continue
                        key, det = keymap[f[0]](det)
                    else:
                        key = f[0]
                    n += self.add(key, meth, det, how)
        return n

    def read_json(self, fn, how):
        n = 0
        if not os.path.exists(fn):
            return 0
        for k, v in json.load(open(fn))['orbits'].items():
            n += self.add(k, v.get('method', ''), v.get('detail', ''), how)
        return n

    def dump(self):
        out = {'description': 'Round 52 track thick: non-triviality certificates (permutation images, right action; '
               'checked by experiments/round48_thick_permcheck.py) produced by experiments/round52_thick_certify.py.',
               'orbits': self.cert}
        with open(os.path.join(self.out, 'cert.json'), 'w') as fh:
            json.dump(out, fh, indent=0, sort_keys=True)
        with open(os.path.join(self.out, 'source.tsv'), 'w') as fh:
            for k in sorted(self.cert):
                g = self.cert[k]['detail'].split(' IMG')[0] if self.cert[k]['method'] == 'QUOT' else \
                    'degree ' + self.cert[k]['detail'].split()[0]
                fh.write('%s\t%d\t%s\t%s\n' % (k, self.rows[k], self.src[k], g))
        with open(os.path.join(self.out, 'missing.tsv'), 'w') as fh:
            for k in self.left():
                fh.write('%s\t%d\n' % (k, self.rows[k]))

    # ---------------------------------------------------------------- passes
    def p_pslq(self, tag, args):
        L = self.left()
        if not L:
            return
        fi, fo = os.path.join(self.out, tag + '.in'), os.path.join(self.out, tag + '.txt')
        self.write_rows(L, fi)
        t0 = time.time()
        heavy(['stdbuf', '-oL', os.path.join(self.a.bin, 'pslq')] + args, fi, fo, timeout=self.a.passtimeout)
        n = self.read_txt(fo, tag)
        self.note('%s: input %d, certified %d (%.0f s)' % (tag, len(L), n, time.time() - t0))

    def p_lowidx(self):
        L = self.left()
        if not L:
            return
        fi, fo = os.path.join(self.out, 'lowidx.in'), os.path.join(self.out, 'lowidx.txt')
        self.write_rows(L, fi)
        t0 = time.time()
        heavy(['stdbuf', '-oL', os.path.join(self.a.bin, 'lowidx'), '8', str(self.a.lowbudget)], fi, fo, timeout=self.a.passtimeout)
        n = self.read_txt(fo, 'lowidx8')
        self.note('lowidx8: input %d, certified %d (%.0f s)' % (len(L), n, time.time() - t0))

    def p_m3s(self, tag, tables, certs):
        L = self.left()
        if not L:
            return
        fi, fo = os.path.join(self.out, tag + '.in'), os.path.join(self.out, tag + '.txt')
        names = {}
        with open(fi, 'w') as fh:
            for i, k in enumerate(L):
                names['n%d' % i] = k
                fh.write('n%d\t%s\n' % (i, k))
        t0 = time.time()
        heavy(['stdbuf', '-oL', os.path.join(self.a.bin, 'm3s'), '--steps', ','.join(tables), '--show', '4'], fi, fo, timeout=self.a.passtimeout)
        # collect NONS3 steps whose target has a certificate in one of the certificate files
        have = set()
        for c in certs:
            if os.path.exists(c):
                have |= set(json.load(open(c))['orbits'])
        steps, seen = [], set()
        for line in open(fo):
            f = line.rstrip('\n').split('\t')
            if f[0] != 'STEP' or f[3] != 'NONS3':
                continue
            # STEP name kind class target m' member -> new how
            src, tgt, member, new = names[f[1]], f[4], f[6], f[8]
            if src in seen or tgt not in have:
                continue
            seen.add(src)
            steps.append((src, src, member, new, tgt))
        st = os.path.join(self.out, tag + '.steps.tsv')
        with open(st, 'w') as fh:
            for s in steps:
                fh.write('\t'.join(s) + '\n')
        n = 0
        if steps:
            oj = os.path.join(self.out, tag + '.json')
            with open(os.path.join(self.out, tag + '.transport.log'), 'w') as lg:
                subprocess.run(['nice', '-n', '10', sys.executable, '-I', '-B', os.path.join(HERE, 'round49_thick_transport.py'),
                                st, oj] + [c for c in certs if os.path.exists(c)], stdout=lg, stderr=subprocess.STDOUT, check=False)
            n = self.read_json(oj, tag)
        self.note('%s: input %d, steps into certified targets %d, certified %d (%.0f s)' % (tag, len(L), len(steps), n, time.time() - t0))

    def p_subst(self):
        L = self.left()
        if not L:
            return
        t0 = time.time()
        rows, maps = [], {}
        for k in L:
            for phi, R2 in substitutions(k.split(','), self.a.kmax, self.a.nsub):
                k2 = ','.join(R2)
                if k2 in maps:
                    continue
                maps[k2] = (lambda det, k=k, phi=phi: (k, pull_back(det, phi)))
                rows.append((k2, self.rows[k]))
        fi, fo = os.path.join(self.out, 'subst.in'), os.path.join(self.out, 'subst.txt')
        with open(fi, 'w') as fh:
            for k2, m in rows:
                fh.write('%s\t%d\n' % (k2, m))
        heavy(['stdbuf', '-oL', os.path.join(self.a.bin, 'pslq'), str(self.a.substp), '13', '--trace'], fi, fo, timeout=self.a.passtimeout)
        n = self.read_txt(fo, 'subst+pslq', keymap=maps)
        self.note('subst+pslq: input %d orbits, %d transformed presentations, certified %d (%.0f s)' % (len(L), len(rows), n, time.time() - t0))

    def p_charvar(self):
        """pass 8: candidate primes from the SL(2,C) character variety of a 2-generator reduction (Singular,
        experiments/round52_thick_charvar.py), then pslq at each candidate prime q (increasing, q <= QMAX)"""
        L = self.left()
        if not L:
            return
        t0 = time.time()
        n = 0
        cv = os.path.join(HERE, 'round52_thick_charvar.py')
        for k in L:
            if self.a.deadline and time.time() > self.a.deadline:
                self.note('charvar: deadline reached')
                break
            subs = substitutions(k.split(','), self.a.kmax, 1)
            if not subs:
                with open(os.path.join(self.out, 'charvar.log'), 'a') as lg:
                    lg.write('%s\tno eliminable presentation\n' % k)
                continue
            phi, R2 = subs[0]
            k2 = ','.join(R2)
            sing = os.path.join(self.out, 'cv.sing')
            with open(sing, 'w') as fh:
                subprocess.run([sys.executable, '-I', '-B', cv, k2, '0'], stdout=fh, check=False)
            so = os.path.join(self.out, 'cv.out')
            heavy(['timeout', str(self.a.cvtimeout), 'Singular', '-q'], sing, so)
            pr = subprocess.run([sys.executable, '-I', '-B', cv, '--primes', so, str(self.a.cvqmax)], capture_output=True, text=True).stdout
            cands = []
            for line in pr.splitlines():
                if line.startswith('CANDIDATES'):
                    cands = [int(v) for v in line.split()[1:]]
            lo = 211 if phi == {'x': 'x', 'y': 'y', 'z': 'z'} else self.a.substp
            cands = [q for q in cands if q > lo]
            got = None
            for q in cands:
                fi, fo = os.path.join(self.out, 'cvq.in'), os.path.join(self.out, 'cvq.txt')
                with open(fi, 'w') as fh:
                    fh.write('%s\t%d\n' % (k2, self.rows[k]))
                heavy([os.path.join(self.a.bin, 'pslq'), str(q), '13', '--trace', '--pmin', str(q)], fi, fo, timeout=self.a.cvqtimeout)
                for line in open(fo):
                    f = line.rstrip('\n').split('\t')
                    if len(f) == 2 and f[1].startswith('QUOT '):
                        got = pull_back(f[1][5:], phi)
                if got:
                    break
            with open(os.path.join(self.out, 'charvar.log'), 'a') as lg:
                dims = ' '.join(l for l in pr.splitlines() if l.startswith('SIGNS') or l.startswith('FACTOR'))
                lg.write('%s\tvia %s\tcandidates %s\t%s\t%s\n' % (k, k2, ' '.join(map(str, cands)), 'QUOT ' + got.split(' IMG')[0] if got else 'NONE', dims))
            if got:
                n += self.add(k, 'QUOT', got.replace(' (via a Nielsen substitution)', '') + '' if phi == {'x': 'x', 'y': 'y', 'z': 'z'} else got, 'charvar+pslq')
        self.note('charvar+pslq: input %d, certified %d (%.0f s)' % (len(L), n, time.time() - t0))

    def p_gap(self):
        L = self.left()
        if not L:
            return
        t0 = time.time()
        n = 0
        for k in L:
            if self.a.deadline and time.time() > self.a.deadline:
                self.note('gap: deadline reached')
                break
            g = os.path.join(self.out, 'gapone.g')
            with open(g, 'w') as fh:
                subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'round51_thick_gapone.py'), k], stdout=fh, check=True)
            o = os.path.join(self.out, 'gapone.out')
            ok = heavy(['timeout', str(self.a.gaptimeout), 'gap', '-q', '-o', '2g'], g, o)
            txt = open(o).read()
            m = re.search(r'^RES QUOT (\S+) IMG (.*)$', txt, re.M)
            with open(os.path.join(self.out, 'gap.log'), 'a') as lg:
                lg.write('%s\t%s\t%s\n' % (k, 'QUOT ' + m.group(1) if m else 'NONE', ' | '.join(re.findall(r'^DONE .*$', txt, re.M))))
            if m:
                n += self.add(k, 'QUOT', m.group(1) + ' IMG ' + m.group(2).strip(), 'gap-GQuotients')
        self.note('gap: input %d, certified %d (%.0f s)' % (len(L), n, time.time() - t0))


# ------------------------------------------------------------------------------- substitution pass helpers
def apply_map(phi, w):
    return ''.join(phi[c] if c.islower() else inv(phi[c.lower()]) for c in w)


def substitutions(R, kmax, nsub):
    """up to nsub presentations phi(R), phi a product of at most two transvections g -> g h^k or g -> h^k g
    (|k| <= kmax), in which some generator occurs exactly once in some relator; shortest first.  Returns (phi, R')
    with phi given by the images of x, y, z (reduced words)."""
    def has_once(RR):
        return any(sum(1 for c in r if c.lower() == g) == 1 for r in RR for g in 'xyz')
    T = []
    for g in 'xyz':
        for h in 'xyz':
            if h == g:
                continue
            for k in range(1, kmax + 1):
                for s in (1, -1):
                    hk = (h if s > 0 else h.upper()) * k
                    T.append({'x': 'x', 'y': 'y', 'z': 'z', g: g + hk})
                    T.append({'x': 'x', 'y': 'y', 'z': 'z', g: hk + g})
    ident = {'x': 'x', 'y': 'y', 'z': 'z'}
    out, seen = [], set()
    if has_once(R):
        return [(ident, R)]
    for t1 in T:
        R1 = [cyc(apply_map(t1, r)) for r in R]
        if any(not r for r in R1):
            continue
        cand = [(t1, R1)]
        for t2 in T:
            R2 = [cyc(apply_map(t2, r)) for r in R1]
            if all(R2):
                phi = {g: red(apply_map(t2, t1[g])) for g in 'xyz'}
                cand.append((phi, R2))
        for phi, RR in cand:
            if has_once(RR):
                key = ','.join(RR)
                if key not in seen:
                    seen.add(key)
                    out.append((sum(map(len, RR)), key, phi, RR))
    out.sort(key=lambda t: (t[0], t[1]))
    return [(phi, RR) for _, _, phi, RR in out[:nsub]]


def parse_perm(text, n):
    p = list(range(n + 1))
    for body in re.findall(r'\(([^()]*)\)', text):
        pts = [int(t) for t in body.split(',') if t.strip()]
        for i, a in enumerate(pts):
            p[a] = pts[(i + 1) % len(pts)]
    return p


def cycles(p):
    n = len(p) - 1
    seen, cs = [False] * (n + 1), []
    for i in range(1, n + 1):
        if not seen[i] and p[i] != i:
            c, j = [], i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = p[j]
            cs.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(cs) if cs else '()'


def pull_back(detail, phi):
    """detail = 'GROUP IMG P_x ; P_y ; P_z' for phi(R); returns the detail for R: g -> rho'(phi(g)) (right action)"""
    head, img = detail.split(' IMG ', 1)
    parts = [t.strip() for t in img.split(';')]
    nums = [int(t) for t in re.findall(r'\d+', img)]
    n = max(nums) if nums else 1
    P = {g: parse_perm(parts[i], n) for i, g in enumerate('xyz')}
    Pi = {}
    for g in 'xyz':
        q = [0] * (n + 1)
        for i in range(1, n + 1):
            q[P[g][i]] = i
        Pi[g] = q
    out = []
    for g in 'xyz':
        cur = list(range(n + 1))
        for c in phi[g]:
            m = P[c] if c.islower() else Pi[c.lower()]
            cur = [m[cur[i]] for i in range(n + 1)]
        out.append(cycles(cur))
    return head + ' (via a Nielsen substitution) IMG ' + ' ; '.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rows')
    ap.add_argument('outdir')
    ap.add_argument('--bin', required=True)
    ap.add_argument('--tables', default='')
    ap.add_argument('--certs', default='')
    ap.add_argument('--passes', default='12345687')
    ap.add_argument('--gaptimeout', type=int, default=240)
    ap.add_argument('--kmax', type=int, default=5)
    ap.add_argument('--nsub', type=int, default=3)
    ap.add_argument('--substp', type=int, default=61)
    ap.add_argument('--cvtimeout', type=int, default=90)
    ap.add_argument('--cvqmax', type=int, default=1000)
    ap.add_argument('--cvqtimeout', type=int, default=400)
    ap.add_argument('--lowbudget', type=int, default=2000000)
    ap.add_argument('--deadline', type=float, default=0)   # epoch seconds: later passes / orbits are skipped
    ap.add_argument('--passtimeout', type=int, default=None)   # seconds per pslq / lowidx / m3s / subst run (partial output is kept)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    rows = {}
    for line in open(a.rows):
        f = line.rstrip('\n').split('\t')
        if len(f) >= 2 and f[0] and not f[0].startswith('#'):
            rows[f[0]] = int(f[1])
    C = Chain(rows, a.outdir, a)
    C.read_json(os.path.join(a.outdir, 'cert.json'), 'previous run')   # resume
    tables = [t for t in a.tables.split(',') if t]
    certs = [c for c in a.certs.split(',') if c]
    C.note('rows %d, already certified %d' % (len(rows), len(C.cert)))
    for p in a.passes:
        if a.deadline and time.time() > a.deadline:
            C.note('deadline reached: pass %s skipped' % p)
            continue
        if p == '1':
            C.p_pslq('pslq61', ['61', '11', '--trace'])
        elif p == '2':
            C.p_lowidx()
        elif p == '3':
            C.p_m3s('m3s', tables, certs)
        elif p == '4':
            C.p_pslq('pslq211', ['211', '13', '--trace', '--pmin', '62'])
        elif p == '5':
            C.p_subst()
        elif p == '6':
            own = os.path.join(a.outdir, 'own_table.txt')
            C.dump()
            with open(own, 'w') as fh:
                for k in C.cert:
                    fh.write('%s\t%d\tNONS3\tcert_r52\n' % (k, rows[k]))
            C.p_m3s('m3s_own', tables + [own], certs + [os.path.join(a.outdir, 'cert.json')])
        elif p == '7':
            C.p_gap()
        elif p == '8':
            C.p_charvar()
        C.dump()
    C.note('certified %d of %d, missing %d' % (len(C.cert), len(rows), len(C.left())))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'round48_thick_permcheck.py'),
                        os.path.join(a.outdir, 'cert.json')], capture_output=True, text=True)
    C.note('permcheck: ' + r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'permcheck: no output ' + r.stderr[-300:])


if __name__ == '__main__':
    main()
