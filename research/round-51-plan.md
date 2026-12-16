# Research round 51 plan

2026-12-16. This is the twenty-eighth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- a computation that needs more than 90 minutes must be split into resumable segments (checkpoint to disk, restart from the checkpoint), each under 90 minutes;
- each researcher keeps its scratch directory under 2 GB of disk (about 11 GB free in all);
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 50 synthesis](round-50.md).

## What Round 50 settled

- **(TW∞_fam)** ([twfam](round-50-twfam.md)): w658's slice-0 boxes are certified, so w658, like m344 and m504, gives no element of Ŝ(E562) ∖ D. Proposition PQ gives the exact length of every inversion-funnel coset, and with R47's stretch automaton it excludes slice 0 without boxes for all three words at P = 5, 7. The type II family folds exactly, so a growth argument has to work on loxodromic tails. Members of W_t come in two homology types; an explicit type B member (1,342 letters) exists.
- **Exact caps** ([exact](round-50-exact.md)): the arc and ring lemmas certify 111 of the 175 open V20b bwl 27 pairs (20 more if Lemma 1L holds), 316 / 381 and 344 / 424 pairs of V20b bwl 25 / 26 at λ₃ = 5, and bring V22 bwl 24 and E562 bwl 32 to 1,162 / 1,169 and 550 / 557. Joins first on the remaining closures finds no non-exact line.
- **E(n)** ([en](round-50-en.md)): A_n holds for every n ≥ 11 (conditional on computed cost tables), so the exact f₁ slice is S(n) = Ins^{n−9}(S(9)) for every n. Every torus end state of the stored closures lies in f₀, f₁ or an automorphic image of f₁, with frames in D. Theorem U⁺ is open.
- **Stable route** ([stable](round-50-stable.md)): Theorem S (H_Σ is separable; modulo residual finiteness of 3-manifold groups) makes finite certificates complete and freeness of Γ(P) decidable; a candidate is a stable counterexample iff every member of its class has a certificate. R107's last classes are non-free. Certificates do not persist along N moves. V20a's class has an 11-vertex member and V20b's a 13-vertex member.
- **Thickenability** ([thick](round-50-thick.md)): genus 3 is classified to m = 26; U₂₆ is a third W3 counterexample; D3 and M3 hold for m ≤ 26. Lemma B and Theorem F: Lemma D handles every diagram whose dual reading is not Whitehead-minimal, and every meridian family down to its shortest members. Doubly-minimal-only orbits are common at m = 25, 26 but never S³.

## Round 51 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | A box-free pipeline; type B members | (1) Extend Proposition PQ and the stretch automaton to the full funnels ({1, 2} for P = 5; {1, 2}, {2, 3} for P = 7), where the cusp element is an involution, with the folding of Round 50 §3.2 built in, plus a cascade bound for zero chains on spines; validate it against the certified boxes of m344, m504 and w658, so that a member is decided in seconds. (2) Uniform Lemma G* on loxodromic tails of the folded type II tree, for every type A member at once. (3) Shorten the type B member u_B (Round 41's shortener) and run the pipeline for v = (3, 1), where the identity coset is of type II; build further short members of both types and decide their partners. A partner pair that no quotient separates is the only way this route can eliminate E562. |
| `exact` | Bead tilings, Lemma 1L, the rest of the closures | (1) Extend Lemma A through bead corners and treat the singular (bead) T₃ tilings: the 44 open V20b bwl 27 pairs (52 candidates) and the open pairs of the λ₃ = 5 pipeline. (2) Lemma 1L in full, written out and checked independently (a second program for the sector / two-layer identities), which would add 20 + 12 + 7 + 6 pairs. (3) The pipeline on the remaining files (V20b bwl 25 / 26 λ₃ = 2, E562 bwl 34 λ₃ ∈ {1, 2, 4, 7}, F₃ λ₃ = 5), then σ = 4 on Round 49's 1,069 weak C4 candidates (Lemma V at σ = 4: at most two vertices of degree 4 or one of degree 5). |
| `en` | Theorem U⁺ | (1) Run-locality: each cancelled period costs at least 18, so a junction reaches at most 12 periods into a long run; prove \|S(n)\| = 4,904 + 500(n − 9) and the two-sided ascent of the 500 split skeletons for every n. (2) Exact family tests for the non-torus frozen words of the closures (epimorphisms G_W → ℤ/p ∗ ℤ/q or triangle groups with central kernel, or the F_r ⋊ ℤ structure of Round 48's Lemma F), so that Fact A and the segment search carry over; this is the main obstacle to U⁺. (3) An end-state test invariant under Aut(F₂) (Whitehead's algorithm to decide t ∈ Aut(F)·{W_E, R_n}, then transport partner and frame) and a raised-cap U⁺. A frame, coincidence or family-test element outside D is an ELIMINATION of E(n). |
| `stable` | Downward searches; a persistent quotient | (1) Push V20a11 to slack 4 and V20b13 to slack 3 with a disk-backed store, and give E562 and F₈ complete V₀ + 2 searches; a member with V ≤ 6 (Fagan–Qiu–Wang), tw = 0 or free Γ makes a candidate stably AC-trivial and must be certified. (2) A persistent A₅ quotient on R107's class: test 𝒬_{A₅} on the whole explored region, settle the high-tw classes (at tw = 8 every enumerated A₅ map had full boundary image), and look for a structural reason (R107-specific, since N moves destroy certificates in B³'s class). (3) Certificate degree: a class that needs degree ≥ 7, or a bound in terms of V; formalise Round 48's covering identification in Lean. |
| `thick` | Conjecture D3∞ | (1) Generate doubly-minimal-only orbits beyond m = 26 directly (pairs of mutually Whitehead-minimal readings R, R^∨), certify them, and look for a proof that a doubly minimal genus-3 diagram is never S³ (then D3∞, hence M3, and the genus-3 thickenability route cannot give a counterexample) — or find an S³ one, the first genuine M3 obstruction. (2) Meridians of tunnel-number-one knots (twisted torus knots, (−2, 3, 2n + 1) pretzel knots) on genus-3 surfaces with the shortest meridian: can β₁, β₂ also be family-shortest? (Theorem F says that is the only possible D3 counterexample.) (3) Walks: resume C4 and AK3 at slack 5–6 and run F₃_R107 with lookups in the L26 table. |

## Tools now available

Everything listed in the [Round 50 plan](round-50-plan.md), plus the following.
- Lean: `lean/ACResearch/Round50/{TwFamPQ, ExactRing, EnAlign, StableSep, ThickFamily, ThickAC26}.lean`.
- Engines:
  - `experiments/round50_twfam_{pq.py, typeB.py, run.sh}` (Proposition PQ, the chain automaton, the type II family, homology types, type B members);
  - `experiments/round50_exact_{ring.py, tilecheck.py, singular.py, ringtally.py, controls.py, shape.py, pipetally.py, othtally.py, runs.sh}` (the arc / ring check, independent tiling re-enumeration, the bead survey, the full pipeline);
  - `experiments/round50_en_{xfree.cpp, xfree_plain.cpp, xfree_brute.py, threshold.py, segcheck.py, insert.py, torusfam.py, torusfam_check.py, torusfam_check2.py, torusfam_other.py, torusfam_other_check.py, whred.py, run_xfree.sh}` (the segment-cost search, insertion, torus-family membership);
  - `experiments/round50_stable_{quot.cpp, gapquot.py, nwitness.py, runs.sh}` (the A₅ / S₅ census `quot50`, GAP cross-check, N-move witnesses);
  - `experiments/round50_thick_{merid.cpp, pslqroot.cpp, family.py, runs.sh}` (Lemma D test, meridian slides, root-solving PSL(2, p) search, family landscapes).
- Data: `results/round50_*`, `certificates/round50_*` (including the m ≤ 26 classification and the V20a / V20b descent paths).
