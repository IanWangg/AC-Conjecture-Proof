#!/usr/bin/env python3
"""Round 26 track families: print the Lean (LeanCert) form of the certificate
certificates/round26_families_c4_to_x8y5.json (ordinary-ac-elementary-v1: invert / multiply
r_i <- r_i r_j / conjugate r_i <- g r_i g^-1 by a letter g), for lean/ACResearch/Round26/FamiliesC4.lean.

  python3 -B experiments/round26_families_c4_leanmoves.py
"""
import json

LET = {'x': 'a', 'X': 'A', 'y': 'b', 'Y': 'B'}


def lw(w):
    return '[' + ', '.join(LET[c] for c in w) + ']'


d = json.load(open('certificates/round26_families_c4_to_x8y5.json'))
out = []
for m in d['moves']:
    if m['op'] == 'invert':
        out.append('.inv %d' % m['i'])
    elif m['op'] == 'multiply':
        out.append('.mul %d %d' % (m['i'], m['j']))
    elif m['op'] == 'conjugate':
        out.append('.conj %d %s' % (m['i'], lw(m['g'])))
    else:
        raise SystemExit('unknown op ' + m['op'])
print('-- start', d['start'], 'target', d['target'])
print('def startW : Fin 2 → ACResearch.Round24.Cert.Word := ![%s, %s]' % (lw(d['start'][0]), lw(d['start'][1])))
print('def targetW : Fin 2 → ACResearch.Round24.Cert.Word := ![%s, %s]' % (lw(d['target'][0]), lw(d['target'][1])))
print('def movesC4 : List ACResearch.Round24.Cert.Move :=')
print('  [' + ',\n   '.join(out) + ']')
