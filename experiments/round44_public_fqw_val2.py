# Round 44 (track public): validation of the fast index-2 test of round44_public_fqw.py (--fast-test) against the full
# double-cover computation (cover_dim / prediction): random rows of the given ALLTW files (written with --gap-all), random
# homomorphisms phi, primes 2, 3, 5, 7, 11.  Usage: python3 -I -B round44_public_fqw_val2.py X.alltwisted.g ...
import sys, re, json, random
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_public_fqw as M
rows = []
for fn in sys.argv[1:]:
    for line in open(fn):
        m = re.match(r'Add\(ALLTW, \["([^"]+)", (\d+), (.*)\]\);', line.strip())
        if m:
            rows.append((m.group(1), int(m.group(2)), [[(g - 1, s) for g, s in w] for w in json.loads(m.group(3))]))
random.seed(1)
sample = random.sample(rows, 120)
T = ((0, 1), (1, 0))
bad = checked = 0
for name, k, faces in sample:
    rels = [w + w for w in faces]
    for bits in random.sample(range(1, 2 ** k), min(12, 2 ** k - 1)):
        img = [T[(bits >> g) & 1] for g in range(k)]
        # recompute fast quantities directly
        sig = [-1 if (bits >> g) & 1 else 1 for g in range(k)]
        B = []; t = 0
        for w in faces:
            row = [0] * k; pre = 1
            for g, e in w:
                if e > 0: row[g] += pre
                else: row[g] -= pre * sig[g]
                pre *= sig[g]
            if pre == 1: B.append(row)
            else: t += 1
        dg = M.int_diag(B, k)
        for p in [2, 3, 5, 7, 11]:
            slow = M.cover_dim(rels, img, 2, k, p)
            if p == 2:
                fast = 2 * k - 1 - M.rank_mod2(M.cover_rows(rels, img, 2, k))
            else:
                fast = k - 1 - sum(1 for x in dg if x % p)
            checked += 1
            if slow != fast:
                bad += 1
                if bad < 5: print('MISMATCH', name, bits, p, slow, fast)
            e_slow = M.prediction(faces, img, 2, p)
            e_fast = (t - 1) if p != 2 else (t - 1 + 2 * (len(faces) - t))
            if e_slow != e_fast:
                bad += 1
                if bad < 5: print('PRED MISMATCH', name, bits, p, e_slow, e_fast)
print('checked', checked, 'mismatches', bad)
