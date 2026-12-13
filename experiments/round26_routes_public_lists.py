"""Round 26 (routes): exact search for candidate presentations in public lists.

Self-contained (run with `python3 -I -B`, since it reads downloaded data).

Usage:
  python3 -I -B experiments/round26_routes_public_lists.py ACSOLVERX_DATA_DIR SAIR_AC_JSONL \
      SAIR_SNAPSHOT_AC.json[.gz] SAIR_SNAPSHOT_STABLE.json[.gz] OUT.json

ACSOLVERX_DATA_DIR: data/ directory of https://github.com/Math-AI-Caltech/ACSolverX (commit 6a12515):
  1190MS.txt, AC19.txt, AC19_extended.txt, AC1M.txt.gz (one presentation per line, as a
  Python list of 2*L integers, 1=x, -1=x^-1, 2=y, -2=y^-1, 0=padding; first half = r1).
SAIR_AC_JSONL: competition/problems/ac.jsonl of https://github.com/SAIRcompetition/Andrews-Curtis
  (commit a0fd6e6), fields challenge_id and description "<x, y | w1 = 1; w2 = 1>".
SAIR snapshots: JSON from https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac (resp. stable_ac) (fields
  data.items[].challengeId/status/kTeams); problems 'ac' and 'stable_ac'.

Matching: two presentations are identified iff they have the same canonical form under
cyclic reduction, cyclic rotation, inversion of each relator, order of the relators and the
8 signed letter permutations (x,y) -> (x^{+-1}, y^{+-1}) or (y^{+-1}, x^{+-1}).
These operations are AC moves or automorphisms, so a match of a candidate with an
AC-trivial list member proves the candidate AC-trivial (Aut-invariance of AC-triviality);
the absence of a match says nothing about AC status.
"""
import sys, json, gzip, ast, re, hashlib

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_red(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def min_rot(w):
    return min(w[i:] + w[:i] for i in range(len(w))) if w else w


def canon_rel(w):
    w = cyc_red(w)
    return min(min_rot(w), min_rot(inv(w)))


def _perms():
    res = []
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                a, b = ('y', 'x') if swap else ('x', 'y')
                m = {'x': a if sx == 1 else INV[a], 'y': b if sy == 1 else INV[b]}
                m['X'] = INV[m['x']]
                m['Y'] = INV[m['y']]
                res.append(m)
    return res


PERMS = _perms()


def canon_pres(rels):
    best = None
    for m in PERMS:
        cr = sorted(canon_rel(''.join(m[c] for c in r)) for r in rels)
        key = (sum(len(r) for r in cr), tuple(cr))
        if best is None or key < best:
            best = key
    return best[1]


def from_ints(lst):
    d = {1: 'x', -1: 'X', 2: 'y', -2: 'Y'}
    lst = list(lst)
    n = len(lst) // 2
    return [''.join(d[v] for v in lst[:n] if v != 0), ''.join(d[v] for v in lst[n:] if v != 0)]


# Candidates (capital letter = inverse).  P1, P2 = Miller-Schupp MS(2, x^-2 y^-1 x^2 y^{+-1})
# written <x,y | x^-1 y^2 x y^-3, x w^-1> with w = x^-2 y^-1 x^2 y^{+-1}.
CANDS = {
    'AK2': ['xxYYY', 'xyxYXY'],
    'AK3': ['xxxYYYY', 'xyxYXY'],
    'AK4': ['xxxxYYYYY', 'xyxYXY'],
    'P1': [red('XyyxYYY'), red('x' + inv('XXYxxy'))],
    'P2': [red('XyyxYYY'), red('x' + inv('XXYxxY'))],
    'C3': ['xxxxyyyyyyy', 'xxyXy'],
    'C4': ['xxxxyXy', 'xyyyxYY'],
    'C4Ty': ['xxxxxyy', 'xyxyxyxYXY'],
    'U17': ['xxxyXYXy', 'xyyyyxYYY'],
    'U17dec': ['yxyxyxYXXYx', 'yxxxxxyXX'],
    'U18a': ['xxxyXXy', 'xyyyyyyxYYY'],
    'U18adec': ['xYxYxyXyXy', 'xyyyyyxYYYY'],
    'U18b': ['xxxyy', 'xyyyyyyxYYYYY'],
    'U18c': ['xxyXy', 'xyyyyyyyxYYYY'],
    'R325': ['xxyXYXy', 'xyXyyXYYY'],
    'R325mirror': ['XXyxYxy', 'XyxyyxYYY'],
    'R48': ['xxxyXXy', 'xyXYYYXy'],
    'R107': ['xxxxyXy', 'xyyyyxYYY'],
    'R137': ['xxxyXXy', 'xyyyyyxYY'],
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    if path.endswith('.gz'):
        return json.load(gzip.open(path, 'rt'))
    return json.load(open(path))


def parse_desc(d):
    m = re.search(r'<\s*x\s*,\s*y\s*\|(.*)>', d)
    rels = []
    for part in m.group(1).split(';'):
        part = re.sub(r'=\s*1\s*\.?$', '', part.strip()).strip()
        tok = {'x': 'x', 'y': 'y', 'x^-1': 'X', 'y^-1': 'Y'}
        rels.append(''.join(tok[t] for t in part.split()))
    return rels


def main():
    datadir, sair_jsonl, snap_ac, snap_st, out = sys.argv[1:6]
    keys = {k: canon_pres(v) for k, v in CANDS.items()}
    by_key = {}
    for k, v in keys.items():
        by_key.setdefault(v, []).append(k)
    result = {'candidates': {k: {'input': CANDS[k], 'canonical': list(keys[k]),
                                  'length': sum(map(len, keys[k]))} for k in CANDS},
              'lists': {}}
    for name in ['1190MS.txt', 'AC19.txt', 'AC19_extended.txt', 'AC1M.txt.gz']:
        path = datadir.rstrip('/') + '/' + name
        opener = (lambda p: gzip.open(p, 'rt')) if name.endswith('.gz') else open
        n = 0
        hits = {}
        hist = {}
        with opener(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                n += 1
                c = canon_pres(from_ints(ast.literal_eval(line)))
                L = sum(map(len, c))
                hist[L] = hist.get(L, 0) + 1
                for k in by_key.get(c, []):
                    hits.setdefault(k, []).append([n, '/'.join(from_ints(ast.literal_eval(line)))])
        result['lists'][name] = {'sha256': sha256(path), 'count': n,
                                 'hits': {k: v[:5] for k, v in hits.items()},
                                 'hit_counts': {k: len(v) for k, v in hits.items()},
                                 'canonical_length_histogram': dict(sorted(hist.items()))}
        print(name, n, {k: len(v) for k, v in hits.items()}, flush=True)
    # SAIR pool
    pool = [json.loads(l) for l in open(sair_jsonl) if l.strip()]
    sa = load_json(snap_ac)['data']
    ss = load_json(snap_st)['data']
    st = {it['challengeId']: it for it in sa['items']}
    stst = {it['challengeId']: it for it in ss['items']}
    from collections import Counter
    sair = {'pool_sha256': sha256(sair_jsonl), 'pool_count': len(pool),
            'snapshot_ac_generatedAt': sa.get('generatedAt'),
            'snapshot_stable_generatedAt': ss.get('generatedAt'),
            'snapshot_ac_sha256': sha256(snap_ac), 'snapshot_stable_sha256': sha256(snap_st),
            'status_counts_ac': dict(Counter(i['status'] for i in sa['items'])),
            'status_counts_stable': dict(Counter(i['status'] for i in ss['items'])),
            'hits': {}, 'unsolved_canonical_length_le_18': []}
    hist = {}
    for p in pool:
        rels = parse_desc(p['description'])
        c = canon_pres(rels)
        L = sum(map(len, c))
        hist[L] = hist.get(L, 0) + 1
        cid = p['challenge_id']
        sid = 's' + cid
        rec = [cid, st[cid]['status'], st[cid]['kTeams'], stst[sid]['status'], stst[sid]['kTeams'],
               '/'.join(rels), '/'.join(c)]
        for k in by_key.get(c, []):
            sair['hits'].setdefault(k, []).append(rec)
        if st[cid]['status'] != 'solved' and L <= 18:
            sair['unsolved_canonical_length_le_18'].append([L] + rec)
    sair['unsolved_canonical_length_le_18'].sort()
    sair['n_unsolved_canonical_length_le_18'] = len(sair['unsolved_canonical_length_le_18'])
    sair['canonical_length_histogram'] = dict(sorted(hist.items()))
    sair['not_in_pool'] = sorted(k for k in CANDS if k not in sair['hits'])
    result['sair'] = sair
    with open(out, 'w') as f:
        json.dump(result, f, indent=1)
    print('SAIR hits', {k: [r[0] for r in v] for k, v in sair['hits'].items()})
    print('not in pool', sair['not_in_pool'])
    print('unsolved canonical length <= 18:', sair['n_unsolved_canonical_length_le_18'])


if __name__ == '__main__':
    main()
