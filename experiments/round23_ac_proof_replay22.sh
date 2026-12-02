#!/bin/bash
set -euo pipefail
p=round22_ac_proof_
for part in middle joint check cosets fixed refined check_refined fixed_refined periodic exponent verify a4 outer_check; do
    case "$part" in
        check_refined|fixed_refined) script=${part%_refined}; args=(--refined) ;;
        *) script=$part; args=() ;;
    esac
    python3 -B "experiments/$p$script.py" "${args[@]}" | cmp - "results/$p$part.json"
    sha256sum "results/$p$part.json"
done
