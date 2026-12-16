#!/usr/bin/env python3
"""Round 51 track thick: write a GAP script that calls GQuotients(G, H) once per group H for one orbit key.

GQuotients first calls ExcludedOrders(G), which runs coset enumerations with a hard limit (NEWTC limit := 50000,
CosetTableFromGensAndRels max := 15999) and raises an error beyond it (GAP then sits in a break loop: the 'timeouts'
of the earlier passes).  ExcludedOrders only PRUNES generator orders that provably collapse G.  The script pre-fills
StoredExcludedOrders(G) (entry [excluded, tested] per generator) with orders 1..500 as tested and none excluded, so the
pre-test does nothing and GQuotients stays complete (it just searches more).

Usage: python3 -I -B experiments/round51_thick_gapone.py KEY > out.g ; gap -q -o 2g < out.g
Prints "DONE <group> <number of epimorphisms> <ms>" per group and "RES QUOT <group> IMG <x> ; <y> ; <z>" for the first.
"""
import sys

GROUPS = ['PSL(2,17)', 'PSL(2,19)', 'PSL(2,23)', 'PSL(2,29)', 'PSL(2,31)', 'PSL(2,37)', 'PSL(2,41)', 'PSL(2,43)',
          'PSL(2,16)', 'PSL(2,8)', 'AlternatingGroup(7)', 'PSL(3,3)', 'PSU(3,3)', 'PSL(2,25)', 'MathieuGroup(11)',
          'PSL(2,27)', 'AlternatingGroup(6)', 'PSL(2,13)', 'PSL(2,11)', 'PSL(2,7)', 'AlternatingGroup(5)', 'PSL(2,47)', 'PSL(2,53)']


def gw(w):
    return '*'.join((c if c.islower() else c.lower() + '^-1') for c in w)


key = sys.argv[1]
L = ['SizeScreen([4000, 24]);;', 'F:=FreeGroup("x","y","z");; x:=F.1;; y:=F.2;; z:=F.3;;',
     'G:=F/[' + ','.join(gw(w) for w in key.split(',')) + '];; ok:=false;;',
     's:=StoredExcludedOrders(G);; for i in [1..3] do UniteSet(s[i][2], [1..500]); od;']
for g in GROUPS:
    L.append(f'if not ok then t0:=Runtime();; q:=GQuotients(G,{g});; Print("DONE {g} ", Length(q), " ", Runtime()-t0, "ms\\n");; '
             f'if Length(q)>0 then h:=q[1];; Print("RES QUOT {g} IMG ", Image(h,G.1), " ; ", Image(h,G.2), " ; ", Image(h,G.3), "\\n");; ok:=true;; fi; fi;')
L.append('QUIT;;')
print('\n'.join(L))
