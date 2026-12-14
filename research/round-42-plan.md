# Research round 42 plan

2026-12-14. This is the nineteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 41 synthesis](round-41.md).

## What Round 41 settled

- **(K_adj) and (TW∞_fam)** ([twfam](round-41-twfam.md)): all 45 remaining (K_adj) pairs are separated, so every pair of Round 39's enumeration is certified. (TW∞_fam) on W_t (t = XYYYXyy) is open. A quotient through a member, or one in which a member's quotient is metabelian, cannot certify (Lean cores), and no tested quotient certifies; Conjecture MB says none ever does. A 344-letter member is known.
- **Theorem DR** ([exact](round-41-exact.md)): under P3, exactness of a ball is decided by the Dehn-reduced partners, which are enumerated exactly. 307,735 certificates make every P3 component line of F₃ bwl 21, V20b bwl 25/26, V22 bwl 24 and E562 bwl 32 exact. The excess is 0 for a unique Dehn-reduced partner but can be 3 (F₃) or 6 (E562). V20b bwl 27's BFS ran with all end states in D, but its family-test phase exceeded 3 GB.
- **Collapse** ([kfree](round-41-kfree.md)): Q76 at K = 2 is a conjugacy (Lean); shape 7 is separated for every K (Bass–Serre, paper); Q8 and Q9 are periodically blind, so no finite family of finite quotients settles them (Lean). Open: Q8, Q9, Q107 uniformly in K.
- **E(n) and C1** ([en](round-41-en.md)): C1 types (4,6,8) and (6,4,8) are excluded in every characteristic; only type (4,4,8) remains. H₄: no representation of dimension ≤ 6 has ρ(q) non-semisimple.
- **Stable route** ([stable](round-41-stable.md)): every contractible special polyhedron with V ≤ 5 3-deforms to a point. R107's A₅ count is not an invariant. Conjecture 4.1 holds on 1,233 all-twisted V = 6 classes.

## Round 42 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) beyond single finite quotients (theory first) | (1) Prove or refute Conjecture MB for t = XYYYXyy (a refutation is a certifying quotient of derived length ≥ 3). (2) Decide directly whether some w ∈ W_t has t ~ T^{±1} in G_w: such a w is an element of Ŝ(E562) ∖ D and must become a full certificate; a proof that none does is a step toward (TW∞_fam). (3) The \|t\| bound (Claim 7′, translation-length growth outside Σ); then (K_adj) on V20b and V22. |
| `exact` | Finish the exact closures (computation + algorithms + proofs) | (1) V20b bwl 27 as a certified closure: split the family test / INFSTAB from the BFS to stay within 3 GB, build FAMOPEN / HUBOPEN certificates, DR-certify its P3 lines. (2) Theorem DR beyond P3: control lengthening 3-reductions so C(7) lines can be enumerated exactly (validated against large balls). (3) Prove excess ≤ 2m − 1 for ladders and exclude brick walls, making P3 lines exact for all L. |
| `kfree` | Q8, Q9, Q107 uniformly in K, and shape 7 in Lean | (1) Q8, Q9: quotients where x has infinite or K-growing order (K-free SL(3) families, the shape-7 HNN analysis on their vertex groups, Bass–Serre normal forms), or a certified conjugacy at some K. (2) Q107: a uniform proof or 100 % residue coverage. (3) Formalise the shape-7 theorem in Lean (HNN / Britton / Collins), port U and S2, and settle the eight two-K NOSHAPE shapes. |
| `en` | C1's last type, H₄, B_n uniformly (computation + representation theory + proofs) | (1) C1 type (4,4,8): parametrise the two-parameter family, eliminate per Galois orbit over F_p with exact norms, treat ℓ = 2, 7, 11; exclude it or produce an image. (2) H₄: the three open Jordan types in dimension 7, then dimension 8; a consistent branch would certify that q has infinite order. (3) A two-parameter (n, k) engine for the B_n family test, run on the whole E(n) closure for σ-stability for all n ≥ 9. |
| `stable` | Cap growth, the double-cover knot, Conjecture 4.1 at V = 6 | (1) Exhaustive nearest-free-class searches at caps V + 2 and V + 3 from R107's and C4's tw = 2 floor members: a verified path to a free or untwisted class removes the candidate. (2) Prove that Δ₁ is a square for tw = 2, identify the double covers, and look for a genuine 3-deformation invariant separating R107 or C4 (with a proof of invariance). (3) Finish the V = 6 all-twisted census and attack Conjecture 4.1 equivariantly. |

## Tools now available

Everything listed in the [Round 41 plan](round-41-plan.md), plus the following.
- Lean: `lean/ACResearch/Round41/{TwFam, ExactDR, KFreeQ76, KFreeQ85, KFreePeriodic}.lean`.
- Engines:
  - `experiments/round41_twfam_*` (`famtest.g`, `battery.g`, `struct.g`, `allt.g`, `e10lift.g`, `kadj.g` + `kadj_run.py` the depth-2 layer separator, `shorten.c`, `checkW.py`);
  - `experiments/round41_exact_{open.cpp, dr.py, drfull.py, gentest.py, genbrick.py, sizecmp.py, sigcheck.py, runs.sh}` (`--ballwords`, `--mincap`; DR enumeration and certificates);
  - `experiments/round41_kfree_*` (`s7bs.py` shape-7 test, `s7hecke.py`, `periodic.py`, `blindsing.py`, `sl3scan.py`, `q107quot.g`, `q107check.py`, `q3.py`, `conjcheck.py`);
  - `experiments/round41_en_*` (`c1norm.cpp`, `c1crt.py`, `c1charl.py`, `c1small.py`, `h4dim4.py`, `h4dim5.py`, `h4auto.py`);
  - `experiments/round41_stable_{reach.cpp, enumtw.cpp, alexander.py, q1check.py, runs.sh}`.
- Data: `results/round41_*`, `certificates/round41_*`.
