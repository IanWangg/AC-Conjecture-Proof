#!/usr/bin/env python3
"""Round 45 (track thick): collect the per-component outputs of round45_thick_test.cpp (--ckpt mode), the extended
(K = 4) runs and the lineage-W parity audit into one JSON file and one plain-text table.

Usage:
  python3 -I -B round45_thick_collect.py RUNS_DIR EXT_DIR PARITY_DIR OUT.json OUT_TABLE.txt

RUNS_DIR   holds <name>.summary.json and <name>.orbits.tsv for every component (round45_thick_runs.sh);
EXT_DIR    holds <name>_k4.summary.json (optional; --ckpt ... 4);
PARITY_DIR holds <name>.json written by round45_thick_parity_audit.py (optional).
"""
import json
import os
import sys

# name of checkpoint -> (label in the report, source presentation, cap, closed?)  [Round 44 public specs]
COMPONENTS = [
    ('C4_c26', 'C4 = F2', 'xxxxyXy,xyyyxYY', 26, True),
    ('F3_R107_c28', 'R107 = F3', 'xxxxyXy,xyyyyxYYY', 28, True),
    ('V20b_F5_c32', 'V20b = F5', 'xxxxYXY,xyyyyyxYYYYYY', 32, True),
    ('V22_F6_c34', 'V22 = F6', 'xxxxYXY,xyyyyyyxYYYYYYY', 34, True),
    ('R48_c27', 'R48', 'xxxyXXy,xyXYYYXy', 27, True),
    ('R137_c28', 'R137', 'xxxyXXy,xyyyyyxYY', 28, True),
    ('U18a_c30', 'U18a', 'xxxyXXy,xyyyyyyxYYY', 30, True),
    ('V20a_c32', 'V20a', 'xxxxYXXXY,xyyyxYYYYYY', 32, True),
    ('V20c_c32', 'V20c', 'xxxYXXY,xyyyyxYYYYYYY', 32, True),
    ('F8_c36', 'F8', 'xxxxyXy,yyyyyyyyyxYYYYYYYYx', 36, True),
    ('F9_c38', 'F9', 'xxxxyXy,yyyyyyyyyyxYYYYYYYYYx', 38, True),
    ('E_4__c35', 'E(4)', 'xxxxyXXXy,xyXYYYXYYYXyxyyy', 35, True),
    ('E_5__c37', 'E(5)', 'xxxxxyXXXXy,xyXYYYXYYYXyxyyy', 37, True),
    ('E_6__c39', 'E(6)', 'xxxxxxyXXXXXy,xyXYYYXYYYXyxyyy', 39, True),
    ('E_7__c41', 'E(7)', 'xxxxxxxyXXXXXXy,xyXYYYXYYYXyxyyy', 41, True),
    ('E_9__c41', 'E(9)', 'xxxxxxxxxyXXXXXXXXy,xyXYYYXYYYXyxyyy', 41, True),
    ('E_10__c43', 'E(10)', 'xxxxxxxxxxyXXXXXXXXXy,xyXYYYXYYYXyxyyy', 43, True),
    ('E_11__c45', 'E(11)', 'xxxxxxxxxxxyXXXXXXXXXXy,xyXYYYXYYYXyxyyy', 45, True),
    ('E_12__c47', 'E(12)', 'xxxxxxxxxxxxyXXXXXXXXXXXy,xyXYYYXYYYXyxyyy', 47, True),
    ('C1_c34', 'C1', 'xxxxyXXXy,xyyyyyyyxYYYY', 34, True),
    ('AK2ctrl_c16', 'AK(2) control', 'xxYYY,xyxYXY', 16, True),
    ('AK3_c21', 'AK(3)', 'xxxYYYY,xyxYXY', 21, True),
    ('P1_c22', 'P1', 'XyyxYYY,xYXXyxx', 22, True),
    ('P2_c22', 'P2', 'XyyxYYY,xyXXyxx', 22, True),
    ('R325_c28', 'R325 (not closed)', 'xxyXYXy,xyXyyXYYY', 28, False),
    ('C3_c28', 'C3 (not closed)', 'xxxxyyyyyyy,xxyXy', 28, False),
    ('U18c_c30', 'U18c (not closed)', 'xxyXy,xyyyyyyyxYYYY', 30, False),
]


def expanded_counts(tsv):
    e = [0, 0]
    with open(tsv) as f:
        next(f)
        for line in f:
            e[int(line.split('\t')[3])] += 1
    return e[1], e[0]


def main():
    runs, ext, par, out_json, out_txt = sys.argv[1:6]
    res = []
    for name, label, src, cap, closed in COMPONENTS:
        s = json.load(open(os.path.join(runs, name + '.summary.json')))
        s.pop('checkpoint', None)
        ex, st = expanded_counts(os.path.join(runs, name + '.orbits.tsv'))
        rec = {'checkpoint': name, 'label': label, 'source': src, 'cap': cap, 'store': cap + 2,
               'closed': closed, 'expanded_orbits': ex, 'stored_only_orbits': st, 'main': s}
        pe = os.path.join(ext, name + '_k4.summary.json')
        if os.path.exists(pe):
            e = json.load(open(pe))
            e.pop('checkpoint', None)
            rec['ext_k4'] = {k: e[k] for k in ('ext_K', 'representatives_tested', 'longer_reps_tested',
                                               'longer_reps_positive', 'longer_reps_with_cut_vertex',
                                               'orbits_positive_only_via_longer_reps', 'positive_orbits',
                                               'level_overflow', 'zieschang_disagreements', 'seconds')}
        pp = os.path.join(par, name + '.json')
        if os.path.exists(pp):
            rec['w_parity_audit'] = json.load(open(pp))
        res.append(rec)
    with open(out_json, 'w') as f:
        json.dump({'description': 'Round 45 track thick: Lackenby thickenability test (Whitehead-minimal '
                                  'representatives + Zieschang) on every stored orbit of the cap-closed Aut-quotient '
                                  'AC components of Round 44 public (store = cap + 2).',
                   'stages': {'NO_TX': 'no orientation-reversing gluing of the x-handle compatible with the '
                                       'three-letter data, for any skeleton',
                              'NO_TY': 'x-handle gluings exist, none for the y-handle',
                              'TRACE': 'gluings of both handles exist, but no traced curve system reads the two '
                                       'relators',
                              'THICKENABLE': 'admissible planar embedding found (witness checked separately)'},
                   'components': res}, f, indent=1)
    hdr = ('component', 'cap', 'closed', 'orbits', 'expanded', 'reps', 'thick', 'NO_TX', 'NO_TY', 'TRACE',
           'cut', 'ovfl', 'zdis', 'K4supp', 'ext4_longer', 'ext4_pos', 'W_parity_verified')
    rows = [hdr]
    for r in res:
        m = r['main']
        bs = m['best_stage']
        k4 = r.get('ext_k4', {})
        wp = r.get('w_parity_audit', {})
        wv = wp.get('w_status', {}).get('PARITY_OBSTRUCTION_VERIFIED')
        rows.append((r['label'], r['cap'], 'yes' if r['closed'] else 'no', m['orbits'], r['expanded_orbits'],
                     m['representatives_tested'], m['positive_orbits'], bs.get('NO_TX', 0), bs.get('NO_TY', 0),
                     bs.get('TRACE', 0), m['orbits_with_cut_vertex'], m['level_overflow'],
                     m['zieschang_disagreements'], m['support_type'].get('E6[3333]K4', 0),
                     k4.get('longer_reps_tested', '-'), k4.get('longer_reps_positive', '-'),
                     ('%s/%s/%s' % (wv, wp.get('keys'), m['orbits'])) if wp else '-'))
    w = [max(len(str(row[i])) for row in rows) for i in range(len(hdr))]
    with open(out_txt, 'w') as f:
        f.write('# Round 45 track thick: per-component results (computed). orbits = stored Aut-orbits of the component\n'
                '# (canonical length <= cap + 2), expanded = orbits of length <= cap (the closed component), reps =\n'
                '# Whitehead-minimal representatives tested (level sets mod signed permutations), thick = thickenable\n'
                '# orbits, NO_TX/NO_TY/TRACE = failure stage of the best representative, cut = minimal representatives\n'
                '# whose Whitehead graph has a cut vertex, ovfl = level-set overflows, zdis = orbits where minimal\n'
                '# representatives disagree (Zieschang consistency), K4supp = orbits whose Whitehead graph has all six\n'
                '# vertex pairs, ext4 = Aut-images of length <= Lmin + 4 tested directly (and positives among them),\n'
                '# W_parity_verified = lineage-W parity obstruction found and verified / keys audited / orbits.\n')
        for row in rows:
            f.write('  '.join(str(v).rjust(w[i]) if i else str(v).ljust(w[i]) for i, v in enumerate(row)) + '\n')


if __name__ == '__main__':
    main()
