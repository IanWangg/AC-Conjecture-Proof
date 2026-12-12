#!/usr/bin/env python3
"""Round 24 (`lean` track): check every `ordinary-ac-elementary-v1` certificate in
certificates/ with the Lean-verified checker (lean/ACResearch/Round24/LeanCert.lean),
and compare with the Python replay experiments/elementary_verify.py.

For each certificate a Lean file is generated (by round24_lean_cert_to_lean.py) in a
scratch directory and compiled; the certificate counts as Lean-verified iff the
`#print axioms` of `acEquiv` (the checked statement `ACEquiv (decode start)
(decode target)`) lists exactly [propext, Classical.choice, Quot.sound] and the
compile reports no error. Only certificates tracked by git are considered;
certificates whose peak total word length exceeds MAX_PEAK are skipped (kernel
evaluation of very long words exhausts memory), and each compile has a timeout.

Usage (from the repository root; needs LeanMoves.olean and LeanCert.olean in OLEAN):
  OLEAN=/path/to/olean SCRATCH=/path/to/dir python3 experiments/round24_lean_cert_bulk.py OUT.tsv
"""
import glob
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import elementary_verify  # noqa: E402
import round24_lean_cert_to_lean as tr  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLEAN = os.environ["OLEAN"]
SCRATCH = os.environ["SCRATCH"]
GOOD = "depends on axioms: [propext, Classical.choice, Quot.sound]"
MAX_PEAK = 400      # skip certificates whose words get longer (kernel evaluation memory)
TIMEOUT = 300       # seconds per certificate


def main(out):
    global LEAN_BIN, BASE_LEAN_PATH
    os.makedirs(SCRATCH, exist_ok=True)
    leandir = os.path.join(ROOT, "lean")
    # the real lean binary (not the elan proxy), so that `timeout` kills the compiler itself
    LEAN_BIN = subprocess.run(["lake", "env", "sh", "-c", "command -v lean"], cwd=leandir,
                              capture_output=True, text=True).stdout.strip()
    sysroot = subprocess.run(["lake", "env", "lean", "--print-prefix"], cwd=leandir,
                             capture_output=True, text=True).stdout.strip()
    if sysroot:
        LEAN_BIN = os.path.join(sysroot, "bin", "lean")
    BASE_LEAN_PATH = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=leandir,
                                    capture_output=True, text=True).stdout.strip()
    rows = []
    certs = []
    tracked = set(subprocess.run(["git", "ls-files", "certificates"], cwd=ROOT,
                                 capture_output=True, text=True).stdout.split())
    skipped = []
    for f in sorted(glob.glob(os.path.join(ROOT, "certificates", "*.json"))):
        if os.path.relpath(f, ROOT) not in tracked:
            continue
        try:
            d = json.load(open(f))
        except Exception:
            continue
        if isinstance(d, dict) and d.get("format") == "ordinary-ac-elementary-v1":
            try:
                peak = elementary_verify.replay(d)["peak_total_length"]
            except Exception:  # noqa: BLE001
                peak = None
            if peak is not None and peak > MAX_PEAK:
                skipped.append((os.path.relpath(f, ROOT), len(d["moves"]), peak))
                continue
            certs.append((f, d))
    for k, (f, d) in enumerate(certs):
        rel = os.path.relpath(f, ROOT)
        try:
            py = elementary_verify.replay(d)
            py_ok = "ok"
        except Exception as e:  # noqa: BLE001
            py_ok = "FAIL:" + str(e)[:60]
        ns = f"C{k:03d}"
        lean_file = os.path.join(SCRATCH, f"{ns}.lean")
        tr.main(rel, ns, lean_file, core_only=True)
        t0 = time.time()
        cmd = ["timeout", "-s", "KILL", str(TIMEOUT), LEAN_BIN, lean_file]
        p = subprocess.run(cmd, cwd=os.path.join(ROOT, "lean"), capture_output=True, text=True,
                           env=dict(os.environ, LEAN_PATH=OLEAN + ":" + BASE_LEAN_PATH))
        dt = time.time() - t0
        outp = p.stdout + p.stderr
        core = f"Cert.{ns}.acEquiv' {GOOD}"
        lean_ok = "ok" if (core in outp and p.returncode == 0 and "error" not in outp) else "FAIL"
        rows.append((rel, len(d["moves"]), py_ok, lean_ok, f"{dt:.1f}",
                     d["start"][0] + "," + d["start"][1], d["target"][0][:40] + "," + d["target"][1][:40]))
        print("\t".join(map(str, rows[-1])), flush=True)
    with open(out, "w") as g:
        g.write("certificate\tmoves\tpython_replay\tlean_kernel_check\tseconds\tstart\ttarget(truncated)\n")
        for r in rows:
            g.write("\t".join(map(str, r)) + "\n")
        for (rel, nm, peak) in skipped:
            g.write(f"{rel}\t{nm}\tnot run\tskipped (peak total length {peak} > {MAX_PEAK})\t-\t-\t-\n")
    n_ok = sum(1 for r in rows if r[3].startswith("ok"))
    print(f"Lean-verified {n_ok}/{len(rows)}; python ok {sum(1 for r in rows if r[2]=='ok')}/{len(rows)}")


if __name__ == "__main__":
    main(sys.argv[1])
