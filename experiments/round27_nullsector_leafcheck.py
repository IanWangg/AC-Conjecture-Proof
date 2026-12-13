#!/usr/bin/env python3
"""Round 27 `nullsector`: state-sum test on the leaves of a CRT splitting tree
(experiments/round26_nilpotent_split.py).

By Round 26's Lemma S (Chinese remainder theorem), the chart ring is the PRODUCT of the leaf rings, so
TV(X) - TV(B^3) lies in the chart ideal iff it lies in every leaf ideal.  For every leaf with a stored
reduced Groebner basis (computed by split.py in the component's own ring, with the substitutions
x - r kept as generators), this reduces every difference TV(X) - TV(V2_2_thick) modulo the leaf basis.
Unit-ideal leaves are trivially fine.  The tree is complete iff no node is "unresolved".

usage: python3 -B experiments/round27_nullsector_leafcheck.py <component.sing> <treedir> [--json out]
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

REF = "TV_V2_2_thick"


def limits():
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (2900000 * 1024, 2900000 * 1024))
    os.nice(10)


def names_of(comp):
    txt = open(comp).read()
    m = re.search(r'string ALLNAMES = "([^"]*)"', txt)
    return m.group(1).split(",")


def main():
    comp, tdir = sys.argv[1], sys.argv[2]
    out = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    tree = json.load(open(os.path.join(tdir, "tree.json")))
    names = [n for n in names_of(comp) if n != REF]
    unresolved = [n["tag"] for n in tree["nodes"] if "unresolved" in n]
    res = {"component": comp, "unresolved": unresolved, "leaves": []}
    for node in tree["nodes"]:
        if "leaf" not in node:
            continue
        L = node["leaf"]
        rec = {"tag": node["tag"], "gb_size": L.get("gb_size"), "dim": L.get("dim")}
        if L.get("unit_ideal") or L.get("dim") == -1:
            rec["unit"] = True
            res["leaves"].append(rec)
            print(f"{node['tag']}: unit ideal")
            continue
        lf = L["leaf_file"]
        lines = [f'< "{os.path.abspath(comp)}";',
                 f'string s = read("{lf}");',
                 'execute("ideal G = " + s + ";");',
                 'attrib(G, "isSB", 1);',
                 'print("@@SIZE " + string(size(G)));']
        for nm in names:
            lines.append(f'print("@@D {nm} " + string(reduce({nm} - {REF}, G) == 0));')
        lines.append("quit;")
        sc = os.path.join(tdir, f"leafcheck_{node['tag']}.sing")
        open(sc, "w").write("\n".join(lines) + "\n")
        p = subprocess.run(["Singular", "-q", "--no-warn", sc], capture_output=True, text=True,
                           timeout=1800, preexec_fn=limits)
        txt = p.stdout + p.stderr
        if "error" in txt.lower():
            raise RuntimeError(f"Singular error on leaf {node['tag']}:\n{txt[-1500:]}")
        size = int(re.search(r"@@SIZE (\d+)", txt).group(1))
        assert size == L.get("gb_size"), (size, L.get("gb_size"))
        nz = [m.group(1) for m in re.finditer(r"@@D (\S+) (\d)", txt) if m.group(2) == "0"]
        ndone = len(re.findall(r"@@D ", txt))
        assert ndone == len(names)
        rec["nonzero_diffs"] = nz
        rec["noncontrol_nonzero"] = [x for x in nz if not (x.startswith("TV_C") or x.startswith("TV_L"))]
        res["leaves"].append(rec)
        print(f"{node['tag']}: GB {size}, dim {L.get('dim')}; non-zero differences: {len(nz)}; "
              f"non-control: {rec['noncontrol_nonzero'] or 'none'}")
    ok = not unresolved and all(not r.get("noncontrol_nonzero") for r in res["leaves"])
    res["complete_and_clean"] = ok
    print(f"unresolved nodes: {unresolved or 'none'}; tree complete and clean: {ok}")
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
