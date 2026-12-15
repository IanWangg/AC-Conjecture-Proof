#!/usr/bin/env python3
"""Round 44 (track public): condense the public-list matching into results/round44_public_lists_summary.json.

Inputs (all produced by the other round44_public_* scripts):
  PUBLIC_KEYS.tsv   from round44_public_lists.py   (minlen \t key1,key2 \t source/file \t id \t status)
  CANDS.txt         from round44_public_candidates.py  (name r1,r2)
  CANDS.keys        ENGINE --canon-stdin output for CANDS.txt (minlen key1 key2 matrix stab | OVERFLOW ...)
  COMPLOOKUP.json   from round44_public_complookup.py
Usage: python3 -I -B round44_public_summarise.py PUBLIC_KEYS.tsv CANDS.txt CANDS.keys COMPLOOKUP.json OUT.json
"""
import sys, json, collections

def main():
    tsv, ctxt, ckeys, clj, outp = sys.argv[1:6]
    by_key = collections.defaultdict(list)
    per_source = collections.Counter()
    keys_per_source = collections.defaultdict(set)
    maxlen = 0
    for line in open(tsv):
        ml, key, src, ident, status = line.rstrip('\n').split('\t')
        by_key[key].append((src, ident, status))
        per_source[(src, status)] += 1
        keys_per_source[src].add(key)
        maxlen = max(maxlen, int(ml))
    names = [l.split()[0] for l in open(ctxt)]
    words = [l.split()[1] for l in open(ctxt)]
    cand = []
    for name, w, kl in zip(names, words, open(ckeys)):
        f = kl.split()
        if f[0] == 'OVERFLOW':
            cand.append({'name': name, 'words': w, 'key': None, 'note': 'minimal length > 58 (engine key limit)', 'exact_public_hits': None})
            continue
        key = f[1] + ',' + f[2]
        hits = by_key.get(key, [])
        st = collections.Counter(s for _, _, s in hits)
        cand.append({'name': name, 'words': w, 'minlen': int(f[0]), 'key': key,
                     'exact_public_hits': len(hits), 'hit_status': dict(st),
                     'hit_examples': [f'{a}:{b}:{c}' for a, b, c in hits[:8]]})
    cl = json.load(open(clj))
    comp = []
    for name, r in cl.items():
        st = collections.Counter()
        srcs = collections.Counter()
        for fnd in r['found']:
            for e in fnd['entries']:
                st[e[2]] += 1
                srcs[e[0]] += 1
        comp.append({'name': name, 'cap': r['cap'], 'source': r['source'], 'store': r['store'], 'engine_stats': r['engine_stats'], 'lookup_keys': r['lookup_keys'], 'lookup_summary': r['lookup_summary'], 'seconds': r['seconds'],
                     'found_orbits': len(r['found']), 'found_entries_by_status': dict(st),
                     'found_entries_by_source': dict(srcs),
                     'found_keys_sample': [fnd['key'] for fnd in r['found'][:12]]})
    out = {'public_entries_by_source_and_status': {f'{a} | {b}': c for (a, b), c in sorted(per_source.items())},
           'distinct_aut_keys_by_source': {a: len(b) for a, b in sorted(keys_per_source.items())},
           'distinct_aut_keys_total': len(by_key), 'max_minimal_length': maxlen,
           'candidates_exact_match': cand, 'component_lookups': comp}
    json.dump(out, open(outp, 'w'), indent=1)
    print('entries', sum(per_source.values()), 'distinct keys', len(by_key))

if __name__ == '__main__':
    main()
