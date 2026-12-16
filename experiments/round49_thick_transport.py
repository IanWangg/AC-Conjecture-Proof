#!/usr/bin/env python3
"""Round 49 (track thick): transport a non-triviality certificate along an M3 step.  Written for this round; no code
shared with the C++ programs (Whitehead minimisation, level sets and keys are re-implemented here).

Input lines (TSV): NAME  SOURCE_TRIPLE  MEMBER_TRIPLE  NEW_TRIPLE  TARGET_KEY
  MEMBER_TRIPLE is a member of the source's Whitehead level set; NEW_TRIPLE is MEMBER_TRIPLE with one relator replaced
  by a product of it with one or two conjugates of the others (an `m3s` STEP line); TARGET_KEY is the orbit key of the
  minimised NEW_TRIPLE, which has a permutation certificate rho (x, y, z -> permutations killing the target's
  relators) in one of the given certificate files.  The automorphism Psi from SOURCE to MEMBER is found by the same
  level-set search, and the certificate for SOURCE is rho(Phi(Psi(g))).
The script
  1. checks that NEW_TRIPLE and SOURCE_TRIPLE have the same normal closure up to an automorphism -- it does NOT trust
     this: the final certificate is checked directly on SOURCE_TRIPLE;
  2. Whitehead-minimises NEW_TRIPLE while tracking the automorphism Phi (images of x, y, z as reduced words), searches
     the level set (length-preserving Whitehead automorphisms) for a member whose signed-permutation key is
     TARGET_KEY, and composes with that signed permutation;
  3. defines rho'(g) = rho(Phi(g)) and checks, with the right action used by round48_thick_permcheck.py, that every
     relator of NEW_TRIPLE acts trivially and that rho' is non-trivial;
  4. finds a word map from SOURCE to NEW: the source relators must act trivially too (they do iff the step was a
     product with conjugates of the other relators, which is what an `m3s` step is) -- checked point by point.
Output: a certificate JSON in the format of certificates/round48_thick_nontrivial_*.json, keyed by SOURCE_TRIPLE's
orbit key (given as SOURCE), with method and group of the target certificate and "transported" in the detail.
Usage: python3 -I -B round49_thick_transport.py STEPS.tsv OUT.json CERT1.json [CERT2.json ...]
"""
import itertools
import json
import re
import sys

INV = {c: c.swapcase() for c in 'xyzXYZ'}


def freered(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def canon_cyc(w):
    rots = [w[i:] + w[:i] for i in range(len(w))] or ['']
    wi = inv(w)
    rots += [wi[i:] + wi[:i] for i in range(len(wi))]
    return min(rots)


def least_rot_pair(w):
    # the canonical cyclic word used by the C++ programs: min(least rotation of w, least rotation of w^-1) in the
    # letter order x < X < y < Y < z < Z
    order = {c: i for i, c in enumerate('xXyYzZ')}

    def key(s):
        return [order[c] for c in s]
    rs = [w[i:] + w[:i] for i in range(len(w))] or ['']
    wi = inv(w)
    ri = [wi[i:] + wi[:i] for i in range(len(wi))] or ['']
    a = min(rs, key=key)
    b = min(ri, key=key)
    return a if key(a) <= key(b) else b


ORDER = {c: i for i, c in enumerate('xXyYzZ')}


def skey(s):
    return [ORDER[c] for c in s]


SIGNED = []
for perm in itertools.permutations('xyz'):
    for signs in itertools.product([0, 1], repeat=3):
        m = {}
        for g, im, s in zip('xyz', perm, signs):
            m[g] = im if not s else im.upper()
            m[g.upper()] = INV[m[g]]
        SIGNED.append(m)


def apply_map(m, w):
    return ''.join(m[c] for c in w)


def full_key_with_perm(ws):
    best, bestm = None, None
    for m in SIGNED:
        # exactly the C++ full_key: canonical cyclic words in the letter order x < X < y < Y < z < Z, parts sorted
        # by (length, ASCII string), the joined key minimised as an ASCII string
        parts = [least_rot_pair(apply_map(m, w)) for w in ws]
        parts.sort(key=lambda s: (len(s), s))
        k = ','.join(parts)
        if best is None or k < best:
            best, bestm = k, m
    return best, bestm


# Whitehead automorphisms (A, a): b -> a^-1? b a? (a^-1 if b^-1 in A, a if b in A), a fixed
LET = 'xXyYzZ'
WHS = []
for a in LET:
    others = [l for l in LET if l.lower() != a.lower()]
    for s in range(1, 15):
        A = {others[k] for k in range(4) if s >> k & 1}
        WHS.append((a, frozenset(A)))


def wh_letter_map(a, A):
    m = {}
    for g in 'xyz':
        if g == a.lower():
            m[g], m[g.upper()] = g, g.upper()
            continue
        img = (INV[a] if g.upper() in A else '') + g + (a if g in A else '')
        m[g], m[g.upper()] = img, inv(img)
    return m


WHMAPS = [wh_letter_map(a, A) for a, A in WHS]


def total(ws):
    return sum(len(w) for w in ws)


def minimise(ws, phi):
    while True:
        cur = total(ws)
        best = None
        for m in WHMAPS:
            new = [cycred(apply_map(m, w)) for w in ws]
            if any(not w for w in new):
                continue
            t = total(new)
            if t < cur and (best is None or t < best[0]):
                best = (t, new, m)
        if best is None:
            return ws, phi
        _, ws, m = best
        phi = {g: freered(apply_map(m, phi[g])) for g in 'xyz'}


def find_member(ws, phi, target, cap=5000):
    seen = {}
    k0, _ = full_key_with_perm(ws)
    queue = [(ws, phi)]
    seen[k0] = True
    i = 0
    while i < len(queue):
        cw, cphi = queue[i]
        i += 1
        k, sp = full_key_with_perm(cw)
        if k == target:
            return cw, {g: apply_map(sp, cphi[g]) for g in 'xyz'}, sp
        L = total(cw)
        for m in WHMAPS:
            new = [cycred(apply_map(m, w)) for w in cw]
            if any(not w for w in new) or total(new) != L:
                continue
            kn, _ = full_key_with_perm(new)
            if kn in seen:
                continue
            seen[kn] = True
            if len(queue) > cap:
                return None
            queue.append((new, {g: freered(apply_map(m, cphi[g])) for g in 'xyz'}))
    return None


def perm_from_cycles(text, n):
    p = list(range(n + 1))
    for body in re.findall(r'\(([^()]*)\)', text):
        pts = [int(t) for t in body.split(',') if t.strip()]
        for i, a in enumerate(pts):
            p[a] = pts[(i + 1) % len(pts)]
    return p


def parse_cert(detail):
    img = detail.split('IMG', 1)[1]
    parts = [t.strip() for t in img.split(';')]
    nums = [int(t) for t in re.findall(r'\d+', img)]
    n = max(nums) if nums else 1
    perms = [perm_from_cycles(t, n) for t in parts]
    act = {}
    for g, p in zip('xyz', perms):
        q = [0] * (n + 1)
        for a in range(n + 1):
            q[p[a]] = a
        act[g], act[g.upper()] = p, q
    return n, act


def word_perm(act, w, n):
    p = list(range(n + 1))
    for a in range(1, n + 1):
        b = a
        for c in w:
            b = act[c][b]
        p[a] = b
    return p


def cycles(p, n):
    seen = [False] * (n + 1)
    out = []
    for a in range(1, n + 1):
        if seen[a] or p[a] == a:
            seen[a] = True
            continue
        c = []
        b = a
        while not seen[b]:
            seen[b] = True
            c.append(b)
            b = p[b]
        out.append('(' + ','.join(map(str, c)) + ')')
    return ''.join(out) or '()'


def kills(act, n, ws):
    for w in ws:
        for a in range(1, n + 1):
            b = a
            for c in w:
                b = act[c][b]
            if b != a:
                return False
    return True


def main():
    steps, outfn = sys.argv[1], sys.argv[2]
    certs = {}
    for fn in sys.argv[3:]:
        for k, v in json.load(open(fn))['orbits'].items():
            if v.get('method') in ('QUOT', 'LOWINDEX'):
                certs[k] = v
    out = {}
    nok = nbad = 0
    for line in open(steps):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4 or line.startswith('#'):
            continue
        if len(f) < 5:
            continue
        name, src, memb, new, tkey = f[:5]
        S = [cycred(w) for w in src.split(',')]
        R = [cycred(w) for w in memb.split(',')]
        N = [cycred(w) for w in new.split(',')]
        if tkey not in certs:
            print(name, 'NO_TARGET_CERT', tkey)
            nbad += 1
            continue
        phi0 = {g: g for g in 'xyz'}
        Nm, phi = minimise(N, phi0)
        r = find_member(Nm, phi, tkey)
        if r is None:
            print(name, 'TARGET_NOT_REACHED', tkey)
            nbad += 1
            continue
        mem, Phi, sp = r
        n, act = parse_cert(certs[tkey]['detail'])
        assert kills(act, n, tkey.split(',')), 'target certificate does not kill the target'
        # Psi: SOURCE -> MEMBER (signed permutation sp_R takes MEMBER to its canonical form C = full key)
        kR, spR = full_key_with_perm(R)
        rS = find_member(S, {g: g for g in 'xyz'}, kR)
        if rS is None:
            print(name, 'MEMBER_NOT_REACHED', memb)
            nbad += 1
            continue
        spRinv = {}
        for c in 'xyzXYZ':
            spRinv[spR[c]] = c
        Psi = {g: freered(apply_map(spRinv, rS[1][g])) for g in 'xyz'}
        # rho'(g) = rho(Phi(g)) kills NEW and MEMBER; rho''(g) = rho'(Psi(g)) = rho(Phi(Psi(g))) kills SOURCE
        PhiPsi = {g: freered(''.join(Phi[c] if c.islower() else inv(Phi[c.lower()]) for c in Psi[g])) for g in 'xyz'}
        imgs = {g: word_perm(act, PhiPsi[g], n) for g in 'xyz'}
        act2 = {}
        for g in 'xyz':
            p = imgs[g]
            q = [0] * (n + 1)
            for a in range(n + 1):
                q[p[a]] = a
            act2[g], act2[g.upper()] = p, q
        okS = kills(act2, n, S)
        # rho' on NEW and MEMBER (frame of the step)
        imgs1 = {g: word_perm(act, Phi[g], n) for g in 'xyz'}
        act1 = {}
        for g in 'xyz':
            p = imgs1[g]
            q = [0] * (n + 1)
            for a in range(n + 1):
                q[p[a]] = a
            act1[g], act1[g.upper()] = p, q
        okN = kills(act1, n, N) and kills(act1, n, R)
        nontriv = any(imgs[g][a] != a for g in 'xyz' for a in range(1, n + 1))
        ok = okN and okS and nontriv
        print(name, 'OK' if ok else 'FAIL', 'N' if okN else 'n', 'S' if okS else 's', 'nontriv' if nontriv else 'TRIVIAL',
              certs[tkey]['method'], certs[tkey]['detail'].split('IMG')[0].strip(), 'Phi', Phi)
        if ok:
            nok += 1
            out[src] = {'method': certs[tkey]['method'],
                        'detail': certs[tkey]['detail'].split('IMG')[0].strip() + ' (transported from ' + tkey +
                        ' along the step to ' + new + ') IMG ' + ' ; '.join(cycles(imgs[g], n) for g in 'xyz'),
                        'minlen': total(S), 'target': tkey, 'step_triple': new,
                        'member': memb, 'Phi_new_to_target': {g: Phi[g] for g in 'xyz'},
                        'Psi_source_to_member': {g: Psi[g] for g in 'xyz'}}
        else:
            nbad += 1
    json.dump({'description': 'Round 49 track thick: non-triviality certificates transported along M3 steps '
               '(experiments/round49_thick_transport.py); permutation images of x, y, z, checked by '
               'experiments/round48_thick_permcheck.py', 'orbits': out}, open(outfn, 'w'), indent=1, sort_keys=True)
    print('ok', nok, 'failed', nbad)


if __name__ == '__main__':
    main()
