# Research round 49 plan

2026-12-16. This is the twenty-sixth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 2 GB of disk (about 13 GB free in all);
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 48 synthesis](round-48.md).

## What Round 48 settled

- **(TW∞_fam)** ([twfam](round-48-twfam.md)): every box orbit of the two known W_t members is certified, so their (i)-cosets are exactly the four core cosets (Theorem 1) and their T(2,5)-partners are exactly T and t, |t| = 7 (Corollary 2). Round 43's certificate separates t from T^{±1}, so these members give no element of Ŝ(E562) ∖ D. T(2,7)-partners and the rest of the infinite family W_t are open. Proposition 3 is a uniform no-triple criterion; Round 47's Lemma P is corrected.
- **Exact caps** ([exact](round-48-exact.md)): a σ = 3 partner contains three disjoint 3-site arcs (weak C3), so σ = 3 becomes a finite candidate list. At V20b bwl 27, 13,765 of 13,782 λ₃ = 0 pairs and 3,165 of 3,818 λ₃ ∈ {3, 6} pairs are exact. Two C(7) lines are not exact at L = 27 (the partner is joined only at cap 28).
- **E(n)** ([en](round-48-en.md)): the packing overflow affected exactly five stored E(n) closures and no published conclusion; guarded builds of all eleven engines exist. With a 256-bit word store, Cl⁺(n, 0) and Cl^K(n, 0) are consistent and affine for n = 9–20 and 30, with 2,188 configuration skeletons. f₁ has a corrected frame, a 36-letter y bound and a normal-form membership test (Lemma 4.3).
- **Stable route** ([stable](round-48-stable.md)): Theorem D: Γ(P) is free iff π₁(∂N(P)) maps onto it, with certificates both ways. The tw = V layer is decided for V ≤ 5 and in rows 1–10,000 at V = 6. No candidate's 3-deformation class was searched.
- **Thickenability** ([thick](round-48-thick.md)): the genus-3 enumeration reaches m = 22 (31,261 orbits, all classified). W3 is false at m = 22 (O*), but M3 holds for m ≤ 22. Genus 4 is exhaustive to m = 13.

## Round 49 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) at P = 7 and beyond the two members | (1) Decide the T(2,7)-partners of m344 and m504: run the (i)/(ii) coset analysis in ℤ/7 ∗ ℤ/2 with c₇ (core cosets, funnel lengths, boxes; generalise `round48_twfam_fastcert.c`), aiming to prove that the members have no (i)-coset at all for P = 7. (2) Prove the base-point lemma (a twist orbit is hit only at its re-based base point), so that a box needs two evaluations per u. (3) Run the pipeline on Round 40's 658-letter witness and on new short members; look for a member where Round 43's separating quotients fail, or a uniform separation over W_t. |
| `exact` | Finish σ = 3 and σ = 4 at V20b bwl 27; non-exactness elsewhere | (1) A rigorous filter on the non-shell letters of a σ = 3 annulus (one-edge regions with i ≥ 4, total defect ≤ 3; u–v columns whose v-arc is not a short product of pieces), proved, then certify the 582 open λ₃ ∈ {3, 6} pairs and the 40 σ = 4 pairs. (2) A peeling lemma for u-shells, for the 13 + 70 + 266 U3SITE pairs. (3) Run mincap on every closure line whose DR₂^full has a word of length exactly L, and certify3 on the σ = 3 lines of Round 46's other closures (E562 bwl 34/32, F₃ bwl 21, V22 bwl 24); state which "exact at L" claims need exceptions. |
| `en` | The exact f₁ slice; Theorem U⁺ symbolically | (1) An exact f₁ enumerator for n = 9–12 (DFS over junction words in ℤ/5 ∗ ℤ/2, loss budget ≤ 221, ≤ 36 letters y^{±1}, Lemma 4.3 as acceptance), with a proof that it is exhaustive; seed it into Cl^K(n, 0) and state whether anything changes. (2) Theorem U⁺ on the 2,188 skeletons: spawning and the family test commute with the ascent pairs (e, e′), for all n ≥ 9. (3) Cl(n, 2) and Cl(n, 4) for n ≥ 18 with the 256-bit store. |
| `stable` | Theorem D inside the candidates' 3-deformation classes | (1) Search the 3-deformation classes of the candidates (C4, AK3, F₃_R107, V20b, V22, E562, U18a) for special polyhedra P′ with Γ(P′) free, deciding each by Theorem D (index 1 proves freeness; a boundary certificate proves non-freeness); prefer P′ with no π-angle structure, an odd untwisted cell and no dihedral obstruction. A free Γ(P′) makes that candidate stably AC-trivial (Round 36 Corollary 1.4). (2) Finish V = 6 rows 10,001–24,393. (3) Which finite actions suffice to decide freeness at each V; formalise Theorem D's combinatorial side. |
| `thick` | M3 without W3 | (1) Enumerate m = 23–24, certify the wave-free-only orbits, and test one- and two-conjugate shortening steps at every wave-free-only S³ orbit (the 12 open m = 23 orbits first); report the first S³ orbit with no such step, or prove M3 by a wider class of moves. (2) O*: find its destabilisation (reducing sphere) explicitly and look for an infinite family of wave-free-only S³ orbits. (3) Use the 26,975 classified S³ keys as a lookup inside stabilised walks of C4, AK3 and F₃_R107 at slack 5–6; a hit gives a stable trivialisation certificate. |

## Tools now available

Everything listed in the [Round 48 plan](round-48-plan.md), plus the following.
- Lean: `lean/ACResearch/Round48/{TwFamRuns, ExactS3, EnPack, StableHol, ThickW, ThickAC}.lean`.
- Engines:
  - `experiments/round48_twfam_{fastcert.c, pycheck.py, partners.py, p7bounded.py, p7quot.py, p7ball.py, run.sh}` (fast certification of every box orbit, partner lists, bounded T(2,7) tests);
  - `experiments/round48_exact_{dr3.cpp, permsep.cpp, c3check.py, c3check36.py, sepcheck.py, sep2perm.py, gapsep.py, gaphom.py, homcert.py, split.py, tally36.py, runs.sh}` (certify3 with weak C3, separations by S_k and GAP quotients, HOM certificates);
  - `experiments/round48_en_{guard.py, wide.py, rerun.sh, cmp.py, census.sh, scanlogs.py, sigartifacts.py, config.py, skeleton.py, edges.py, f1weights.py, f1test.py}` (guarded and 256-bit engines, the audit, configurations, f₁ weights and membership);
  - `experiments/round48_stable_{bdry, bcheck, kerfree, dihedral}.py`, `round48_stable_runs.sh` (Theorem D by coset enumeration, the line checker for boundary certificates, the kernel test, the dihedral test);
  - `experiments/round48_thick_{g3w.cpp, g4w.cpp, lowidx.cpp, pslq.cpp, gapg.py, gaprest.py, li2json.py, permcheck.py, cmp.py, runs.sh}` (genus-3/4 enumeration with waves, non-triviality certificates, classification).
- Data: `results/round48_*`, `certificates/round48_*`.
