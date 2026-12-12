#!/usr/bin/env python3
"""Round 24 (literature track): summarize the public SAIR Andrews-Curtis challenge data.

Inputs (public data; see research/round-24-literature.md for URLs and retrieval times):
  --pool    competition/problems/ac.jsonl from github.com/SAIRcompetition/Andrews-Curtis
            (commit a0fd6e6f52d82c93ccc06ab91d81e8fa3678256e)
  --snap-ac, --snap-stable   discovery snapshots (JSON or JSON.gz) from
            https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac|stable_ac
  --proof   reduced proof-track submission list (JSON or JSON.gz) from
            https://api.sair.foundation/api/acc/proof/submissions (all pages)

Output: JSON with counts, the pool members that equal AK(2), AK(3), AK(4) or Shehper's
length-25 presentation P up to relator order, inversion, cyclic permutation and the 8
signed permutations of {x, y}, and their AC / stable-AC status in the snapshots.
"""
import argparse
import collections
import gzip
import json
import re


def load(path):
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rt', encoding='utf-8') as f:
        return json.load(f)


def parse(desc):
    m = re.search(r'<x, y \| (.*)>', desc)
    out = []
    for r in m.group(1).split(';'):
        w = []
        for tok in r.replace('= 1', '').split():
            w.append({'x': 1, 'x^-1': -1, 'y': 2, 'y^-1': -2}[tok])
        out.append(tuple(w))
    return out


def freered(w):
    s = []
    for a in w:
        if s and s[-1] == -a:
            s.pop()
        else:
            s.append(a)
    return s


def cyc_canon(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    w = tuple(w)
    if not w:
        return ()
    cands = []
    for v in (w, tuple(-a for a in reversed(w))):
        for i in range(len(v)):
            cands.append(v[i:] + v[:i])
    return min(cands)


PERMS = []
for sx in (1, -1):
    for sy in (1, -1):
        PERMS.append({1: sx, -1: -sx, 2: 2 * sy, -2: -2 * sy})
        PERMS.append({1: 2 * sx, -1: -2 * sx, 2: sy, -2: -sy})


def key(pres):
    return min(tuple(sorted(cyc_canon(tuple(s[a] for a in w)) for w in pres)) for s in PERMS)


def ab(s):
    return tuple({'a': 1, 'A': -1, 'b': 2, 'B': -2}[c] for c in s)


TARGETS = {
    'AK(2)': [ab('aaBBB'), ab('abaBAB')],
    'AK(3)': [ab('aaaBBBB'), ab('abaBAB')],
    'AK(4)': [ab('aaaaBBBBB'), ab('abaBAB')],
    'P_length25 (Shehper et al.)': [ab('ABaBAbaBBabAb'), ab('BAbbABabaBBa')],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pool', required=True)
    ap.add_argument('--snap-ac', required=True)
    ap.add_argument('--snap-stable', required=True)
    ap.add_argument('--proof')
    a = ap.parse_args()
    tk = {n: key(p) for n, p in TARGETS.items()}
    hits = collections.defaultdict(list)
    n_pool = 0
    with open(a.pool, encoding='utf-8') as f:
        for line in f:
            d = json.loads(line)
            n_pool += 1
            k = key(parse(d['description']))
            for n, t in tk.items():
                if k == t:
                    hits[n].append(d['challenge_id'])
    out = {'pool_size': n_pool, 'pool_members_equal_up_to_symmetry': dict(hits)}
    snaps = {}
    for label, path in (('ac', a.snap_ac), ('stable_ac', a.snap_stable)):
        s = load(path)['data']
        items = {it['challengeId']: it for it in s['items']}
        snaps[label] = items
        out['snapshot_' + label] = {
            'generatedAt': s['generatedAt'], 'totalCount': s['totalCount'],
            'status_counts': dict(collections.Counter(it['status'] for it in s['items']))}
    ac, st = snaps['ac'], snaps['stable_ac']
    solved_ac = {k[3:] for k, v in ac.items() if v['status'] == 'solved'}
    solved_st = {k[4:] for k, v in st.items() if v['status'] == 'solved'}
    out['solved_sets'] = {'ac_only': len(solved_ac - solved_st), 'stable_only': len(solved_st - solved_ac),
                          'both': len(solved_ac & solved_st)}
    shorter = equal_plus2 = 0
    for num in solved_ac & solved_st:
        la, ls = ac['ac-' + num]['currentBestLength'], st['sac-' + num]['currentBestLength']
        shorter += ls < la
        equal_plus2 += ls == la + 2
    out['solved_both_stable_best_shorter_than_ac_best'] = shorter
    out['solved_both_stable_best_equals_ac_best_plus_2'] = equal_plus2
    out['status_of_hits'] = {}
    for n, ids in hits.items():
        out['status_of_hits'][n] = [{'ac': ac.get(i), 'stable_ac': st.get('s' + i)} for i in ids]
    if a.proof:
        p = load(a.proof)
        c = collections.Counter((x['conjecture'], x['claimType'], x['claimCompleteness']) for x in p)
        out['proof_track'] = {'submissions': len(p),
                              'by_conjecture_direction_completeness': {'/'.join(k): v for k, v in sorted(c.items())},
                              'first': min(x['firstReceivedAt'] for x in p),
                              'last': max(x['firstReceivedAt'] for x in p)}
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
