# Research round 47 plan

2026-12-16. This is the twenty-fourth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 3.5 GB of disk;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 46 synthesis](round-46.md).

## What Round 46 settled

- **(TW∞_fam)** ([twfam](round-46-twfam.md)): Theorem G (growth or constancy along every twist orbit, no hypothesis on connectors) and Lemma N (exact affinity on the {2, 5/2}-funnel above an explicit threshold) are proved. c₅ has only finitely many cosets of length ≤ 34 (non-effective). The members have finitely many (i)-cosets on the {1, 2}-funnel and on every {2, 5/2} slice k ≥ 1 without an alternating triple; slice 0 is done for the 344-member only.
- **Exact caps** ([exact](round-46-exact.md)): Theorem S is written out in full on paper (two steps sketched, not independently checked); DR₂^full adds wrapped strips, double layers and bead strips. A C++ DR₂ certifies 700,178 stored pairs, exact at L given Theorem S; 323 pairs with a 3-site are left. In C(6) the defect budget cannot bound depth (Lean).
- **E(n)** ([en](round-46-en.md)): the torus families are invisible to the Round 37 closure (proved). The exact f₀ slice below L is enumerated (proved exhaustive given Theorem T) and the slice-seeded closure is consistent for n = 9–12 and at height 2 for n = 9. f₁'s slice is not converged at cap 48; a third torus family (constant key weight 73) appears at n = 11 and 14.
- **Stable route** ([stable](round-46-stable.md)): Theorem B (rainbow spanning trees when H₂(P; F₂) = 0) proves Conjecture 2.4, hence Conjecture 4.1 modulo Corollary A′'s inputs (Theorem A's normalisation, Round 44's Lemma 2.2, Round 36's Theorem 1.3′). The complete V = 7 census has a π-corner system everywhere.
- **Thickenability** ([thick](round-46-thick.md)): Theorem M (wave descent, modulo Homma–Ochiai–Takahashi, Zieschang, Perelman) makes the rank-2 Lackenby criterion equivalent to the (x, y) lookup, so it can never eliminate a candidate. A genus-3 exact test exists; stabilised walks of nine candidates found nothing thickenable (only F₃_R107 complete).

## Round 47 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on W_t: finish the members, make c₅ effective, then the profinite question | (1) Run the 504-member's slice-0 box (`round46_twfam_orbits.c` mode `chif 450 1 1410`) and re-check its hit rows. (2) Prove that the funnel words Φ_{S′}(εw) of the members have no alternating triple at 1 ≤ k < k₁(V), or bound the length lost per triple; alternatively find Aut(F₂)-representatives of the members with few sign runs (Lemma W). Together these give Corollary C′, hence the \|t\| bound, for both members. (3) An effective Theorem G for c₅'s hit orbits (explicit k₀ from the block analysis), giving an explicit list of c₅'s (i)-cosets. An unbounded family of bounded length must be followed to an element of Ŝ(E562) ∖ D (certificate) or shown harmless. (4) If time remains: Questions 2–3 (Δ = 1 members killing PSL(2, q) quotients; Conjecture MC). |
| `exact` | An independent check of Theorem S; σ = 3; 3-sites; C(6) | (1) Re-derive Theorem S independently from `research/round-46-exact.md` §1 (the bead inequality (★), the empty-rung exclusion, and the two sketched steps: mixed levels and the "two runs on w" exclusion), writing every step out; report any gap as a gap. (2) Add the σ = 3 configurations of §4 and the 3-site case (shells on u) to DR₂^full and certify the 35,252 SKIP-SIGMA lines and the 323 U3SITE pairs. (3) Non-C(7): a finite-state DR for C(6) flat levels and direct attacks on the C(5) classes xxxxxxyXXXXYxyy and xxxxxyyxYXXXXYxyy, with phase 2 and separation. Any end state outside D or connected FAMESC is an elimination and must become a certificate. |
| `en` | BL-T symbolically in n; f₁'s slice; Theorem U⁺ | (1) Make the f₀ split enumeration symbolic in n (exclude ≥ 4 splits by a symbolic bound) so that "slice = B₀(n) ∪ affine extra set" holds for all n. (2) Build f₁'s exact slice from Lemma J (two long x-runs plus a bounded remainder), seed it, and rerun the closure; a frame outside D is an elimination and must be certified. (3) Theorem U⁺: Cl^K(n, 0) symbolically in (n, k) without seed completeness. (4) The third torus family (weight 73): decide for which n it lies in E(n)'s AC class, and check its frames for n ≥ 26. |
| `stable` | Corollary A′'s inputs; the tw = V layer; Q3 | (1) Close the inputs of Corollary A′: a complete proof or precise citation of Theorem A's normal-surface normalisation, and a full proof of Round 44's Lemma 2.2; formalise Theorem B's combinatorial core (Lemmas 1.3, 1.4 and the tree step) in Lean. (2) The tw = V layer (one untwisted cell): test whether rainbow trees with degree ≥ 2 at the untwisted cell give π-angle structures, against the A₅-certified free/non-free split of Rounds 39–45 (B³'s class has free members there, so no general theorem holds). (3) Q3 with exact invariants and Conjecture 1.8. A coincidence of a candidate with B³'s class removes the candidate (certificate). |
| `thick` | Genus-3 S³ diagrams; complete stabilised walks | (1) Enumerate genus-3 Heegaard diagrams of S³ by length, systematically as in Round 46 §2, and search for trivial-group three-curve systems that do not trivialise within their own length (read Morikawa's example and Ochiai's notes). (2) Scale the stabilised walks: Aut(F₃)-canonical forms, a product cache, z-mixing Nielsen moves; run C4, F₃_R107 and V20–V22 to completion at slack 4–6. A thickenable stabilisation removes a candidate only as a stable counterexample; say so. (3) Keep Theorem M's wave descent as a fast exact recogniser on any new rank-2 data. |

## Tools now available

Everything listed in the [Round 46 plan](round-46-plan.md), plus the following.
- Lean: `lean/ACResearch/Round46/{EnBall, EnSlice, ExactS, ThickM}.lean`.
- Engines:
  - `experiments/round46_twfam_{gbar.py, orbits.c, orbitdrv.py, xcheck.py, near52.py, run.sh}` (ℤ/5 ∗ ℤ/2 toolkit, Theorem R orbit boxes in modes 12/chi/chih/chif, Lemma N checks, Whitehead reduction);
  - `experiments/round46_exact_{dr2.cpp, runs.sh, capbudget.sh}` (DR₂^full in C++: `certify`, `info`, `pairs`, `compare`);
  - `experiments/round46_en_{f0key, f0slice, tballseeds, tballcls, saturate, capgrow, f1grow, compare, clsextra, ballchk}.py`, `round46_en_{runs, slclose}.sh`;
  - `experiments/round46_stable_{census.cpp, censussum.py, crosscheck.py, fqwcount.py, graphlemma.py, runs.sh}` (the V ≤ 8 census with the π-corner test);
  - `experiments/round46_thick_{heeg.cpp, g3.cpp, g3brute.py, cert.py, gapcheck.py, gapcheck2.py, homcheck.py, rankn_descent.py}` (genus-2 diagram enumeration, the genus-3 exact test and stabilised walks).
- Data: `results/round46_*`, `certificates/round46_*`.
