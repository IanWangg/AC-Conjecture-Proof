#!/usr/bin/env python3
"""Round 25, track `crossed`: independent GAP check of the S5 separation.

Reads the exact final tuple (u1, u2, u3) of the E3-realization certificate
results/round25_crossed_barmak_e3_cert.json (whose correctness as the endpoint of
37 Q-moves from (r1, r2, z) is checked by experiments/round24_coordinator_acverify.py),
converts the words to GAP syntax and lets GAP evaluate them under the homomorphism
F(x,y,z) -> S5 given by x -> PermList([2,5,1,3,4]), y -> PermList([2,1,4,5,3]),
z -> PermList([4,3,1,5,2]).  If u1, u3 map to () and u2 does not, then
u2 is not in the normal closure of {u1, u3}.

GAP also checks, independently of Python, that the starting words of Barmak's
presentation map as expected (r1, r2 are relators of the image group only if they map to ()),
and prints the images.

Usage: python3 experiments/round25_crossed_gapcheck.py results/round25_crossed_barmak_e3_cert.json
Exit status 0 iff the separation is confirmed.
"""
import json
import os
import subprocess
import sys
import tempfile


def to_gap(word):
    if not word:
        return "One(F)"
    out = []
    for ch in word:
        g = ch.lower()
        assert g in "xyz", ch
        out.append(g if ch.islower() else g + "^-1")
    return "*".join(out)


def main():
    cert = json.load(open(sys.argv[1]))
    u = cert["target"]
    start = cert["start"]
    lines = [
        'F := FreeGroup("x","y","z");; x := F.1;; y := F.2;; z := F.3;;',
        "S := SymmetricGroup(5);;",
        "phi := GroupHomomorphismByImages(F, S, [x,y,z], "
        "[PermList([2,5,1,3,4]), PermList([2,1,4,5,3]), PermList([4,3,1,5,2])]);;",
    ]
    for k, w in enumerate(u):
        lines.append("u%d := %s;;" % (k + 1, to_gap(w)))
    for k, w in enumerate(start):
        lines.append("r%d := %s;;" % (k + 1, to_gap(w)))
    lines += [
        'Print("LEN ", Length(u1), " ", Length(u2), " ", Length(u3), "\\n");',
        'Print("IMG_u1 ", Image(phi, u1), "\\n");',
        'Print("IMG_u2 ", Image(phi, u2), "\\n");',
        'Print("IMG_u3 ", Image(phi, u3), "\\n");',
        'Print("IMG_r1 ", Image(phi, r1), "\\n");',
        'Print("IMG_r2 ", Image(phi, r2), "\\n");',
        'Print("IMG_z ", Image(phi, z), "\\n");',
        'Print("SEPARATED ", Image(phi,u1) = () and Image(phi,u3) = () and Image(phi,u2) <> (), "\\n");',
        "QUIT;",
    ]
    with tempfile.TemporaryDirectory() as td:
        path = os.path.join(td, "check.g")
        with open(path, "w") as fh:
            fh.write("\n".join(lines) + "\n")
        res = subprocess.run(["gap", "-q", "-b", path], capture_output=True, text=True, timeout=600)
    print(res.stdout.strip())
    if res.stderr.strip():
        print("STDERR:", res.stderr.strip()[:2000])
    ok = "SEPARATED true" in res.stdout
    print("GAP_SEPARATION_CONFIRMED", ok)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
