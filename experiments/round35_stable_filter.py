#!/usr/bin/env python3
"""Round 35 `stable`: one step of the certificate cascade of research/round-35-stable.md section 2.

Input: a dump LT ("tw V code" lines, round35_stable_mm --dumptw) and the per-class output HC of
round35_stable_homcount run on LT with --tw TW (one line per class with that tw, in the same order).
A class SURVIVES if its count |Hom(Gamma(P), G)| equals the value EXPECT of the free orbifold group
(Z/2)^{*tw}, namely (1 + i(G))^tw, or if the count was aborted (-1).  Every other class is certified:
its Gamma(P) is not (Z/2)^{*tw}, so (Theorem 1.3 / Lemma 1.1) pi_1(P~) is not free of rank tw - 1.
For tw = 2 the option --nondih additionally certifies classes with a homomorphism whose image is not
dihedral (the images of Z/2 * Z/2 are dihedral or cyclic of order <= 2).

  python3 -B round35_stable_filter.py LT HC EXPECT OUT --tw TW [--nondih]
  (EXPECT: D5 6^tw, D7 8^tw, S4 10^tw, A5 16^tw, S3/A4 4^tw, PSL(2,7) 22^tw)
"""
import argparse


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lt")
    ap.add_argument("hc")
    ap.add_argument("expect")
    ap.add_argument("out")
    ap.add_argument("--tw", default="2")
    ap.add_argument("--nondih", action="store_true")
    a = ap.parse_args()
    lt = [ln for ln in open(a.lt) if ln.split() and ln.split()[0] == a.tw]
    hc = [ln.split() for ln in open(a.hc) if ln.strip()]
    assert len(lt) == len(hc), (len(lt), len(hc))
    for ln, h in zip(lt, hc):
        assert ln.split()[0] == h[0] and ln.split()[1] == h[1], (ln[:20], h[:2])
    surv = [ln for ln, h in zip(lt, hc)
            if h[3] in (a.expect, "-1") and not (a.nondih and len(h) > 6 and h[6] != "0")]
    with open(a.out, "w") as f:
        f.write("".join(surv))
    print("%s: %d classes with tw = %s, %d survivors (count %s or aborted), %d certified"
          % (a.lt, len(lt), a.tw, len(surv), a.expect, len(lt) - len(surv)))


if __name__ == "__main__":
    main()
