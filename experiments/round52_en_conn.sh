#!/bin/bash
# Round 52 en §2.4: membership searches for decisive open pairs.  For every line "W s t P=.." of a pair list (decisive pairs:
# open after S5-S8, hidden reflection outside D; see round52_en_opentally.py), run the guarded engine's undirected
# frozen-family connect search from s to t in the family of W (cap CAP, budget BUD states).  A line "CONNECTED" would put t
# in Fam(W, [s]), i.e. (with a reflection outside D) an element of S^(E(n)) outside D, to be certified with the coordinator
# verifiers; "not found" decides nothing.
# usage: ENGINE=path/to/guarded/open40 bash experiments/round52_en_conn.sh PAIRLIST CAP BUD > OUT
: "${ENGINE:?set ENGINE to a guarded build of experiments/round40_en_open.cpp}"
while read W s t P; do
  "$ENGINE" --symconnect --connect "$W" "$s" "$t" "$2" "$3" 2>&1 | grep "^CONNECT"
done < "$1"
