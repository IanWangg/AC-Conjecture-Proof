# Research round 41

2026-12-14. This is the eighteenth disproof-directed round ([plan](round-41-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **(K_adj) is finished on Round 39's enumeration, and (TW∞_fam) meets a finite-quotient barrier** ([twfam](round-41-twfam.md)).
  - All 45 (K_adj) pairs left open in Round 40 are separated by a depth-2 layer separator (permutation degrees 10–440). With Rounds 39 and 40, all 140,692 class pairs of Round 39's frame-test enumeration carry line-checkable certificates.
  - (TW∞_fam) on W_t for t = XYYYXyy is still open: no member w with t ~ T^{±1} in G_w was found, and W_t was not excluded.
  - Why single finite quotients struggle (Lean cores `lemma1`, `lemmaM`):
    - a quotient in which some member dies cannot certify (Lemma 1);
    - a member whose quotient is metabelian is bad (Proposition C via Lemma M);
    - every member coset contains members with solvable quotient (Proposition S).
  - Computed: no certificate among 4,920 transitive actions of degree ≤ 7, 2,494 layers over the degree-10 action, or (for all 48 coincidences) 757 actions of degree ≤ 6. Conjecture MB (every finite quotient has a member with metabelian quotient) would make finite-quotient certification impossible for this t.
  - The 48 coincidences: |Q_t| = 1 exactly when det(ab T, ab t) = ±1 (23 cases); Q_t is cyclic in 40 of 48.
  - Round 40's witness is shortened from 658 to 344 letters (Whitehead-minimal).
- **Theorem DR: every P3 component line of the closures is exact** ([exact](round-41-exact.md)).
  - Theorem DR (abstract core in Lean, no axioms): for P3 words that are not proper powers, the undirected ball of cap C ≥ max(L, |s|) contains every partner of length ≤ L iff it contains every *Dehn-reduced* partner of length ≤ L. These are enumerated from one Dehn reduction by a label search over ladders, bead chains and brick walls (validated on 698 lines against Theorem 3 balls, 0 mismatches either way).
  - 307,735 certificates, all EXACT, none MISSING. Exact shares: F₃ bwl 21 32.6 %, V20b bwl 25 38.9 % (from 19.4 %), V20b bwl 26 38.5 % (from 0), V22 bwl 24 10.9 %, E562 bwl 32 67.9 % (from 0).
  - Round 40's "excess 0" observation is explained (a unique Dehn-reduced partner gives excess 0 at every length; ≥ 99.7 % of pairs) and is false in general: an F₃ pair needs excess 3, E562 reaches 6, synthetic cases 9 = 2m − 1.
  - V20b bwl 27 L 27: the BFS finished (2,366,492 nodes; all end states T(2,5) or T(2,11) with reflections in D) but the run hit the 3 GB limit in its family-test phase, so it is not a closure.
- **Collapse: Q76 at K = 2 is a conjugacy, shape 7 is decided for every K, and Q8, Q9 cannot be settled by finitely many finite quotients** ([kfree](round-41-kfree.md)).
  - Q76 at K = 2: u ~ v⁻¹ by one relator application (Lean `KFreeQ76.Q76_K2_conj`). This is a collapse, not an elimination; Q76's case has K = 5.
  - Shape 7 (all 37 questions, including the SL(2)-blind Q85) is separated for every K ≥ 2 except Q76 at K = 2, by a Bass–Serre/Collins–Britton argument (proved on paper, not in Lean; program and a Hecke-group check for K ≤ 60 agree).
  - SL(2) blindness is exact: for Q85 because x^{2K−1} maps to a central involution (Lean core), for Q8, Q9, Q107 by ideal membership (computed).
  - Periodic blindness (Lean): in any quotient with x^L = 1, Q8 is blind at K = L + 1 and Q9 at K = 2L, so no finite family of finite quotients separates them for every K.
  - Q107: K = 2 is separated (PSU(3,3)); new residue classes cut the uncovered residues to 12.0 %.
  - Question 3: all 1,492 new cases are separated at their own K by exact certificates; none has both sides in one component.
- **E(n): C1 types (4,6,8) and (6,4,8) are excluded in every characteristic** ([en](round-41-en.md)).
  - Exact Galois norms of the commutator-trace invariants (CRT over 300 primes) are non-zero on every orbit. The gcds leave only ℓ = 23, 43, 197 beyond 616, and those are decided directly in F_{23⁶}, F_{43²}, F_{197²}. ℓ = 2, 7, 11 are handled by norms, Scott's bound and a rank-3 Scott argument.
  - With Round 40, every irreducible PGL(4) image of C1 must have type (4,4,8), which is open.
  - H₄: a new invariant. A characteristic-0 representation with ρ(q) not semisimple would prove that q has infinite order; none exists in dimension ≤ 5 (proved) or 6 (computed); in dimension 7, 36 of 39 Jordan types are closed.
  - The family-test question for B_n was not advanced (r1, r2 fail P3, so Theorems 2–3 give caps ≥ L + 2n).
- **Stable route: every contractible special polyhedron with V ≤ 5 3-deforms to a point** ([stable](round-41-stable.md)).
  - The 2,379 contractible V = 5 classes outside B³'s cap-6 component: 197 are untwisted, 2,148 are free (certificates), and 34 are non-free but reach a free class (33 by one N move at cap 6, one class X\* by six moves at cap 7). This relies on Perelman and the Round 36 freeness criterion. No new candidate exists with V ≤ 5.
  - R107: the A₅ count is not a 3-deformation invariant. B³'s own class has nine tw = 2 types with counts 256 to 2,296, so R107's 1,816 does not separate it. The Alexander polynomial of the double cover is trivial for R107 (computed); every polynomial found is a perfect square.
  - V = 6 (partial: a complete 2 % sample of the search tree plus a 30-minute run): 1,233 all-twisted contractible classes, all certified non-free; 370 lie outside B³'s cap-6 component and each reaches a free class at cap 7.

## Track reports

| Track | Result |
| --- | --- |
| [(TW∞_fam), the \|t\| bound, (K_adj)](round-41-twfam.md) | **Lean** `Round41.TwFam.{lemma1, lemma1_conj, map_eq_top_of_weight, mem_W_mul, lemmaM, metabelian_conj, coset_centralizer_unique, le_normalClosure_of_not_commute}`. **Proved**: Lemma 1; Proposition C (metabelian members are bad); Proposition S; compactness criterion; structural criterion for coincidences with abelian Q_t; three-partner lemma. **Computed**: 45/45 (K_adj) pairs separated (both checkers); batteries of 4,920 / 2,494 / 757 quotients with no certificate; coincidence data (\|Q_t\|); members of length 344 and 504. **Conjectured**: Conjecture MB. **Open**: (TW∞_fam); a \|t\| bound; (K_adj) for V20b and V22. |
| [Dehn-reduced partner certificates](round-41-exact.md) | **Lean** `Round41.ExactDR.{exact_iff_dr, excess_zero_of_unique, exact_of_dr_connected}` (abstract cores). **Proved**: Theorem DR; Proposition E0 (unique DR partner ⇒ excess 0). **Computed**: validation on 698 lines; 307,735 EXACT certificates (F₃ bwl 21, V20b bwl 25 and 26, V22 bwl 24, E562 bwl 32); least caps (C++ and Python agree on 143); excess up to 3 (F₃), 6 (E562), 9 (synthetic); V20b bwl 27 BFS (not a closure). **Open**: caps beyond P3 (3-reductions that lengthen); finishing bwl 27. |
| [Collapse: Q76, shape 7, blindness](round-41-kfree.md) | **Lean** `Round41.KFreeQ76.{Q76_K2_conj, Q76_K2_explicit}`, `KFreeQ85.{Q85_trace_eq, Q85_conj_of_central, z0_comm_b}`, `KFreePeriodic.{Q8_periodic, Q9_periodic, Q8_blind_at_lcm, Q9_blind_at_lcm, Q8_K1_conj, Q9_K0_conj}`. **Proved**: shape 7 for every K (Bass–Serre, paper); Q85 blindness; Q107 is not obstructed at K ≡ 0, 1. **Computed**: SL(2) blindness of Q8, Q9, Q107 (ideal membership); Q107 PERM lines (PSU(3,3), PSp(4,3), M11, Sz(8)); Question 3 classification. **Heuristic**: SL(3) is not blind. **Open**: Q8, Q9, Q107 uniformly in K; Lean ports of shape 7, U, S2, arcs. |
| [C1 in all characteristics, H₄](round-41-en.md) | **Proved**: degenerate data reducible (Scott); reduction lemma; characteristic ℓ ∤ 616 from the norms; ℓ = 2, 7, 11; H₄ unipotent ρ(q) is trivial; H₄ dimension ≤ 5. **Computed**: 6,300 + 12,600 distinct data (Round 40's counts were 11-fold redundant); 146,720 tuples over F_p; exact norms (300-prime CRT); direct checks at ℓ = 23, 43, 197; H₄ dimension 6; dimension 7 (36 of 39 types). **Open**: C1 type (4,4,8); H₄ in dimension ≥ 7; the B_n bridge lemma. |
| [V ≤ 5 deformations, R107's Γ₂, V = 6](round-41-stable.md) | **Proved**: N changes the twist by an odd number; handle description of the double cover (the homological part of primitivity always holds). **Computed**: the 2,379 outsiders all 3-deform to a point (2,379 / 2,379 certificates); X\*'s 17-class cap-6 plateau; R107's Γ₂ (epimorphism counts, low-index subgroups); nine B³ tw = 2 types; Alexander polynomials; 115 / 115 L̃ tests; V = 6 sample (1,233 non-free, 370 paths). **Heuristic**: double covers resemble K # K\*. **Open**: Conjecture 4.1; the full V = 6 census; a stable invariant separating R107. |

## Coordinator checks

- **twfam.**
  - `certificates/round41_twfam_kadj_sep.txt`: `round36_coord_sepcheck.py` 45 PERM OK, ALL OK; `round39_kadj_permcheck.py` 45 OK, 0 FAIL. Own script: its 45 pairs are exactly the 45 OPEN lines of `results/round40_twcase_kadj_open.txt`.
  - Lean `TwFam.lean` compiles; axioms ⊆ {propext, Classical.choice, Quot.sound}; no sorry or native_decide.
  - The 344- and 504-letter members, with my Round 40 G_P conjugacy code: reduced and cyclically reduced, w ~ c₅ and φ(w) ~ c₅ in G₅, negative controls fail, F = (5, −2, 7, −3). Own Whitehead check: none of the 12 rank-2 Whitehead moves shortens either word.
  - GAP recomputation of |Q_t| for all 48 coincidences: 48 / 48 equal the claimed orders.
- **exact.**
  - Lean `ExactDR.lean` compiles (`exact_iff_dr` uses no axioms; the other two use propext).
  - Own breadth-first search (single relator substitutions, cyclically reduced words of length ≤ C), written from scratch, on the F₃ excess example W = xxyxyXyXYxYYXYXyxYXXY, u = XYxYXyXYxYxyXy, v = XXYxYXyxYXXYxyxY: at caps 17 and 18 u is isolated; at cap 19 the ball has 3 words and contains v. Excess 19 − 16 = 3, as claimed.
  - The F₃ input signature has the Round 39 md5 (acfc049f…). The F₃ certificates were rebuilt with `open41` compiled from the repository source and the repository's `round41_exact_dr.py` (91 s): 26,271 EXACT lines, byte-identical to the track's output, and all 26,271 are in `results/round41_exact_cert.txt.gz`; every one of its 307,735 CERT lines reads "missing 0 EXACT". `round41_exact_sizecmp.py` on the rebuilt lines: 25,881 components equal the certified ball, 242 equal it plus the start word, 293 lines are closure budget-full.
  - V20b bwl 27: the three end-state reflections (1,0,−1,−1), (1,3,0,−1), (2,3,−1,−2) all lie in the group of order 12 generated by the run's `--ref` matrices (own closure computation).
- **kfree.**
  - Q76 at K = 2: own script expands Q76's tokens (Round 40 question data, entry 76 = shape 7 C3/C4) at K = 2 to the certificate's W, u, v and checks g u g⁻¹ v = h W h⁻¹ in the free group: true. `round41_kfree_conjcheck.py`: ALL OK.
  - Lean `KFreeQ76`, `KFreeQ85`, `KFreePeriodic` compile with standard axioms; the Lean words for Q8 and Q9 equal the question data token for token.
  - Q107: own permutation evaluator on all 14 CLASS lines: the relator holds in each; u and v have different cycle types (the two Sz(8) NEEDS_GROUP_TEST lines are each followed by a separating line). At K = 2 in PSU(3,3), u has cycle type 7¹³ and v 1·3³⁰.
  - `round41_kfree_s7bs.py` rerun on my Round 40 copy of the question data: identical output (36 ALLK + Q76 ALLK_EXCEPT [2]).
- **en.**
  - Own recomputation of the per-orbit gcds of the 8 norms: (4,6,8) 99 orbits (93 gcd 1, 2 × 23, 4 × 23³), (6,4,8) 208 orbits (173 gcd 1, 14 × 43, 14 × 197, 7 × 43²); no orbit with all norms 0; the primes not dividing 616 are exactly 23, 43, 197.
  - The independent characteristic-ℓ program at a fresh prime ℓ = 7393 (the track used 617 and 3697) on 6 orbits of both types: all 8 residues equal the certificate norms mod 7393.
  - Direct checks rerun: a (6,4,8) orbit at ℓ = 43 and a gcd-23 (4,6,8) orbit at ℓ = 23 (0 scalar commutators).
  - `round41_en_h4dim4.py`, `round41_en_h4dim5.py` and `round41_en_h4auto.py 4 5 6 --normal` rerun: identical output (ALL CHECKS PASSED, ALL TYPES PASSED).
- **stable.**
  - Own rerun of B³'s cap-6 BFS (engine compiled from the repository source, 287 s): 109,080 V = 5 codes. My Round 40 census reproduction minus these gives 2,379 codes, exactly the manifest's.
  - `round41_stable_q1check.py`: 2,379 / 2,379 accepted (FREE 2,148, PATH 34, UNTW 197; 2,182 freeness certificates); negative control 0. The 51 non-free certificates (the 34 plus X\*'s component): 51 / 51 accepted by Round 37's checker.
  - V = 6: 370 / 370 path lines and 1,233 / 1,233 non-free certificates accepted; negative controls 0.
  - Own A₅ counter (Round 40) on six of B³'s tw = 2 type presentations: 856, 1,096, 1,216, 1,456, 1,696, 2,296, equal to the claimed counts. So the count varies inside B³'s 3-deformation class.

## Corrections and clarifications to earlier rounds

- **Round 40 kfree.** Q76 at K = 2 is not open: it is a conjugacy (a collapse at K = 2 only). Q85 is not open: shape 7 is separated for every K ≥ 2 (proved on paper).
- **Round 40 exact.** "The observed excess is 0" holds only for pairs with a unique Dehn-reduced partner; the excess is 3 for an F₃ pair, up to 6 in E562 and up to 2m − 1 synthetically.
- **Round 40 en.** The local-data counts 69,300 and 138,600 (and 1,540 + 4,620 degenerate) were each 11-fold redundant: there are 6,300 and 12,600 distinct data (140 + 420 degenerate).
- **Round 40 stable.** The 2,379 V = 5 classes outside B³'s cap-6 component are not candidates: all 3-deform to a point. The A₅ count 1,816 of R107's samples is not an invariant of the 3-deformation class.
- **Round 41 kfree report.** The track's text gave u's cycle type in PSU(3,3) as 6¹³; the coordinator check gives 7¹³, and the report was corrected before commit.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Cross-family cases: every case met so far is separated, including all 1,492 Question-3 cases and every (K_adj) pair of Round 39's enumeration.
  - Families: exact for torus classes (Lemma E), infinite-stabiliser classes (Round 37), and every P3 component line of F₃ bwl 21, V20b bwl 25–26, V22 bwl 24 and E562 bwl 32 (Theorem DR certificates).
  - Statement (a) ⟸ (TW∞_fam) + (K_adj). (K_adj) holds on Round 39's enumeration. (TW∞_fam) is open; single finite quotients may never certify it for t = XYYYXyy (Conjecture MB), so an elimination there needs an explicit member w with t ~ T^{±1} in G_w, and a proof needs an argument that is not a single finite quotient.
  - Still open: caps for non-P3 lines; a |t| bound; the B_n bridge lemma for all n; Q8, Q9, Q107 uniformly in K; V20b bwl 27 as a closure.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. C1's irreducible PGL(4) images can only have type (4,4,8).
- **Quotients of AK(3)** (ordinary route). Not worked on. For H₄, no representation of dimension ≤ 6 detects an infinite order of q through a non-semisimple ρ(q).
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - Every contractible special polyhedron with V ≤ 5 3-deforms to a point; no candidate exists among them.
  - Conjecture 4.1 holds for V ≤ 5 and on 1,233 all-twisted V = 6 classes; it is open in general.
  - R107 and C4 have no free member found; the A₅ count and the Alexander polynomial do not separate them from B³ (the count is not invariant; R107's polynomial is trivial).

## Leads for Round 42

1. **(TW∞_fam) beyond finite quotients.** Prove or refute Conjecture MB for t = XYYYXyy (a refutation is a solvable quotient of derived length ≥ 3, starting with the 8 coincidences whose Q_t is non-abelian). In parallel, search W_t directly for a member w with t ~ T^{±1} in G_w (an element of Ŝ ∖ D, which needs a full certificate), using the shortened 344-letter member and the three-partner lemma. Prove the |t| bound (Round 40's Claim 7′ and translation-length growth outside Σ).
2. **Finish the exact closures.** Run V20b bwl 27 in two phases (BFS, then the family test and INFSTAB over the class dump), certify its FAMOPEN/HUBOPEN cases and DR-certify its P3 lines. Extend Theorem DR to C(7) lines that are not P3 by controlling lengthening 3-reductions, and prove excess ≤ 2m − 1 for ladders.
3. **Collapse: the last three questions and Lean.** Q8 and Q9 need quotients in which x has infinite order or growing order (SL(3) K-free families, or the shape-7 HNN analysis on their vertex groups); extend Q107's residue coverage (first uncovered K: 14, 17, 18, 32, 38, 49). Formalise shape 7 in Lean (Mathlib's HNN extensions, Britton, a Collins lemma), and run the eight two-K NOSHAPE shapes through the pipeline.
4. **E(n) and C1.** C1 type (4,4,8): parametrise its two-parameter family and eliminate per Galois orbit over F_p, with norms as in this round; if it is empty, C1 has no image in PSL(4,q), PSp(4,q) or PSU(4,q). H₄: the three open dimension-7 Jordan types, then dimension 8. The B_n family test at L + 4 uniformly in n (a two-parameter engine).
5. **Stable route: cap growth and invariants.** Exhaustive nearest-free-class searches at caps V + 2 and V + 3 from R107's and C4's tw = 2 floor members (X\* shows plateaus can vanish one vertex up). Prove that the double-cover polynomial is a square and identify the "knot". Finish the V = 6 all-twisted census (490 parts) and attack Conjecture 4.1 by an involution-equivariant primitivity argument.
