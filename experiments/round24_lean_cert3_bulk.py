#!/usr/bin/env python3
"""Round 24 (`lean` track): check every git-tracked `rank-three-ac-elementary-v1`
certificate in certificates/ with the Lean-verified rank-n checker
(lean/ACResearch/Round24/LeanCertN.lean), and compare with the independent Python
replay `replay` of experiments/round04_stable_proof_paths.py.

For each certificate a Lean file is generated in a scratch directory and compiled.
* It always proves `ACEquiv (decode start) (decode target)` in `FreeGroup (Fin 3)`
  (theorem `acEquiv`) by `decide`, i.e. kernel evaluation of the checker
  (no `native_decide`).
* If the start is a stabilized pair `(U0, U1, z)` with U0, U1 words in x, y only, the
  start is written as `stabStart U`, and the file also proves the stable statement
  `StablyACEquiv <2, decode U> <3, decode target>` (theorem `stably`) via
  `stablyACEquiv_of_check`.
A certificate counts as Lean-verified iff the compile exits with code 0, reports no
error, and `#print axioms` of `acEquiv` (and of `stably`, when present) is exactly
[propext, Classical.choice, Quot.sound].

Usage (from the repository root; needs LeanMoves.olean and LeanCertN.olean in OLEAN):
  OLEAN=/path/to/olean SCRATCH=/path/to/dir python3 experiments/round24_lean_cert3_bulk.py OUT.tsv
"""
import glob
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import round04_stable_proof_paths as r4  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOOD = "depends on axioms: [propext, Classical.choice, Quot.sound]"
TIMEOUT = 300       # seconds per certificate
LETTER = {"x": "(0, true)", "X": "(0, false)", "y": "(1, true)", "Y": "(1, false)",
          "z": "(2, true)", "Z": "(2, false)"}


def word(w, alphabet="xXyYzZ"):
    if not isinstance(w, str) or not set(w) <= set(alphabet):
        raise ValueError(f"bad word {w!r}")
    return "[" + ", ".join(LETTER[c] for c in w) + "]"


def move(m):
    op, i = m.get("op"), m.get("i")
    if type(i) is not int or i not in (0, 1, 2):
        raise ValueError(f"bad index in {m!r}")
    if op == "invert" and set(m) == {"op", "i"}:
        return f".inv {i}"
    if op == "multiply" and set(m) == {"op", "i", "j"}:
        j = m["j"]
        if type(j) is not int or j not in (0, 1, 2):
            raise ValueError(f"bad index in {m!r}")
        return f".mul {i} {j}"
    if op == "conjugate" and set(m) == {"op", "i", "g"}:
        return f".conj {i} {word(m['g'])}"
    raise ValueError(f"bad move {m!r}")


def translate(d, ns):
    """Return (lean_source, stabilized?)."""
    if d.get("format") != "rank-three-ac-elementary-v1":
        raise ValueError("wrong format")
    start, target = d["start"], d["target"]
    assert len(start) == len(target) == 3
    stabilized = start[2] == "z" and all(set(w) <= set("xXyY") for w in start[:2])
    ms = ",\n  ".join(move(m) for m in d["moves"])
    out = ["import ACResearch.Round24.LeanCertN", "", "set_option maxRecDepth 100000", "",
           f"namespace ACResearch.Round24.CertN.{ns}", "",
           "open ACResearch.Round24 ACResearch.Round24.CertN", ""]
    if stabilized:
        out.append(f"def U : Fin 2 → Word 2 := ![{word(start[0], 'xXyY')}, "
                   f"{word(start[1], 'xXyY')}]")
        out.append("def start : Fin 3 → Word 3 := stabStart U")
    else:
        out.append(f"def start : Fin 3 → Word 3 := ![{', '.join(word(w) for w in start)}]")
    out.append(f"def target : Fin 3 → Word 3 := ![{', '.join(word(w) for w in target)}]")
    out.append(f"def moves : List (Move 3) := [\n  {ms}]")
    out.append("")
    out.append("theorem check_ok : check start target moves = true := by decide")
    out.append("theorem acEquiv : ACEquiv (decode start) (decode target) := check_sound check_ok")
    if stabilized:
        out.append("theorem stably : StablyACEquiv ⟨2, decode U⟩ ⟨3, decode target⟩ :=")
        out.append("  stablyACEquiv_of_check check_ok")
    out.append("")
    out.append(f"end ACResearch.Round24.CertN.{ns}")
    out.append("")
    out.append(f"#print axioms ACResearch.Round24.CertN.{ns}.acEquiv")
    if stabilized:
        out.append(f"#print axioms ACResearch.Round24.CertN.{ns}.stably")
    return "\n".join(out) + "\n", stabilized


def main(out):
    olean, scratch = os.environ["OLEAN"], os.environ["SCRATCH"]
    os.makedirs(scratch, exist_ok=True)
    leandir = os.path.join(ROOT, "lean")
    sysroot = subprocess.run(["lake", "env", "lean", "--print-prefix"], cwd=leandir,
                             capture_output=True, text=True).stdout.strip()
    lean_bin = os.path.join(sysroot, "bin", "lean")
    base = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=leandir,
                          capture_output=True, text=True).stdout.strip()
    tracked = set(subprocess.run(["git", "ls-files", "certificates"], cwd=ROOT,
                                 capture_output=True, text=True).stdout.split())
    rows = []
    certs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "certificates", "*.json"))):
        rel = os.path.relpath(f, ROOT)
        if rel not in tracked:
            continue
        try:
            d = json.load(open(f))
        except Exception:  # noqa: BLE001
            continue
        if isinstance(d, dict) and d.get("format") == "rank-three-ac-elementary-v1":
            certs.append((rel, d))
    for k, (rel, d) in enumerate(certs):
        try:
            py = r4.replay(d)
            py_ok, peak = "ok", py["raw_peak"]
        except Exception as e:  # noqa: BLE001
            py_ok, peak = "FAIL:" + str(e)[:60], "-"
        ns = f"R{k:03d}"
        src, stabilized = translate(d, ns)
        lean_file = os.path.join(scratch, f"{ns}.lean")
        with open(lean_file, "w") as g:
            g.write(src)
        t0 = time.time()
        p = subprocess.run(["timeout", "-s", "KILL", str(TIMEOUT), lean_bin, lean_file],
                           cwd=leandir, capture_output=True, text=True,
                           env=dict(os.environ, LEAN_PATH=olean + ":" + base))
        dt = time.time() - t0
        outp = p.stdout + p.stderr
        need = [f"CertN.{ns}.acEquiv' {GOOD}"]
        if stabilized:
            need.append(f"CertN.{ns}.stably' {GOOD}")
        ok = p.returncode == 0 and "error" not in outp and all(s in outp for s in need)
        lean_ok = ("ok (ACEquiv + StablyACEquiv)" if stabilized else "ok (ACEquiv)") if ok else \
            "FAIL:" + outp.strip().replace("\n", " ")[:80]
        rows.append((rel, len(d["moves"]), peak, py_ok, lean_ok, f"{dt:.1f}",
                     ",".join(d["start"]), ",".join(d["target"])))
        print("\t".join(map(str, rows[-1])), flush=True)
    with open(out, "w") as g:
        g.write("certificate\tmoves\traw_peak\tpython_replay\tlean_kernel_check\tseconds\tstart\ttarget\n")
        for r in rows:
            g.write("\t".join(map(str, r)) + "\n")
    n_ok = sum(1 for r in rows if r[4].startswith("ok"))
    print(f"Lean-verified {n_ok}/{len(rows)}; python ok {sum(1 for r in rows if r[3] == 'ok')}/{len(rows)}")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--translate":
        src, _ = translate(json.load(open(sys.argv[2])), sys.argv[3])
        sys.stdout.write(src)
    else:
        main(sys.argv[1])
