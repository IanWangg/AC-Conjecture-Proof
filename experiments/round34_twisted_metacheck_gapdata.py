#!/usr/bin/env python3
"""Round 34, track twisted: METASEP lines -> GAP data file CERTS := [[W,u,t,q,[f],ell],...] for round34_twisted_metacheck.g"""
import sys
out = open(sys.argv[2], 'w'); out.write('CERTS := [\n'); first = True
for line in open(sys.argv[1]):
    if not line.startswith('METASEP'):
        continue
    f = line.split(); kv = dict(z.split('=', 1) for z in f[4:] if '=' in z)
    out.write(('' if first else ',\n') + '["%s","%s","%s",%s,[%s],%s]' % (f[1], f[2], f[3], kv['q'], kv['f'], kv['ell']))
    first = False
out.write('];\n'); out.close()
