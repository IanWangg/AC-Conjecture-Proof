#!/usr/bin/env python3
"""Round 25 `statesum`: loader for the Fagan-Qiu-Wang classification tables
(https://github.com/lucasfagan/fake-surfaces, data/complexity_*.csv).  Only
the CSV data are read (never their code).  Set FQW_DATA to the data dir."""
import csv
import gzip
import io
import os

FQW_DATA = os.environ.get(
    "FQW_DATA", "/tmp/claude-0/s/481689775154/scratchpad/statesum/ext/fake-surfaces/data")


def rows(n):
    if n <= 4:
        f = open(os.path.join(FQW_DATA, f"complexity_{n}.csv"), newline="")
    elif n == 5:
        f = io.TextIOWrapper(gzip.open(os.path.join(FQW_DATA, "complexity_5.csv.gz")), newline="")
    else:
        raise ValueError("complexity 6 is split per skeleton; use rows6(k)")
    with f:
        for r in csv.DictReader(f):
            yield r


def rows6(k):
    p = os.path.join(FQW_DATA, "complexity_6", f"skeleton_{k:02d}.csv.gz")
    with io.TextIOWrapper(gzip.open(p), newline="") as f:
        for r in csv.DictReader(f):
            yield r


def disks_of(r):
    out = []
    j = 1
    while f"disk_{j}" in r and r[f"disk_{j}"]:
        out.append([int(x) for x in r[f"disk_{j}"].split()])
        j += 1
    return out


def trivial_flags(r):
    out = []
    j = 1
    while f"trivial_{j}" in r and r[f"trivial_{j}"]:
        out.append(r[f"trivial_{j}"] == "Y")
        j += 1
    return out
