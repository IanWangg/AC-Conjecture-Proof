# Research round 40

2026-12-14. This is the seventeenth disproof-directed round ([plan](round-40-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **(TW∞) is false. The route to statement (a) now runs through a family-level form, (TW∞_fam)** ([twcase](round-40-twcase.md)).
  - Proposition C (abstract core in Lean). A T(2,P′) word t with transporter ψ is a second base-type partner of some base partner iff c_P ~ ψ⁻¹(c_{P′})^{±1} in the two-relator group Q_t = ⟨x, y | x^P y², t⟩. No length bound on the base partner is involved.
  - The counterexample (Lean core). For P = P′ = 5 and t = XYYYXyy, Q_t is trivial. This yields an explicit Whitehead-minimal base partner w of length 658, whose base-type partners are x⁵y² and XYYYXyy. Their frames differ by F = (5, −2, 7, −3) ∉ D (Lean `frame_not_in_D`; F has trace 2 and determinant −1, so infinite order). So s = θ₁⁻¹(w) and s′ = θ₁⁻¹(φw) both lie in P₁, χ maps s to s′, and μ(χ) ∉ D.
  - This eliminates nothing. In G_w, t is conjugate neither to x⁵y² nor to its inverse (degree-10 certificate). The two families at w differ, so this is a failure of W-determinacy, not an element of Ŝ ∖ D.
  - Proposition 6.3′ (proved): (TW∞_fam) ∧ (K_adj) ⇒ (a). (TW∞_fam) asks for μ(χ) ∈ D only when the two families coincide, and a counterexample to it would be an element of Ŝ ∖ D.
  - A census of second partners with |t| ≤ 24 finds 48 coincidences, each a (TW∞) failure for some base partner.
  - Residue covers by finite quotients cannot prove (TW∞) case 1 (profinite obstruction, proved). They can still treat (TW∞_fam) one t at a time.
  - Round 38's existence argument for L(c₀) assumed (TW∞), so it is void.
  - (K_adj): a holonomy-layer separator (Lemma H) certifies 769 of the 814 pairs left open in Round 39. 45 pairs in 14 classes remain.
- **Theorem 3: under P3 the exact partner cap is max(|s|, |s′|) + E\* with E\* ≤ 4m − 1. The remaining undirected reruns find nothing outside D, and every FAMOPEN case has a certificate** ([exact](round-40-exact.md)).
  - E\* = max(2m, 2P₄ + 2m − |W|) comes from a weighted cycle lemma; the arithmetic is in Lean. Every P3 component line now has a proved cap ≤ 60.
  - A packed ball enumerator scanned 18,147 F₃ pairs and 37,573 V20b pairs. Every scanned pair is SAME. The exact share of F₃ bwl 21 rises from 10.0 % to 32.5 %, and that of V20b bwl 25 from 0 to 19.4 %.
  - The undirected reruns of V20a, V20c (two bounds) and U₁₈ᵃ (two bounds) give the same classes, states and end states as the directed Round 36 runs.
  - All 299 FAMOPEN cases are certified. This includes the two U₁₈ᵃ cases open since Round 35, now PERM lines of degree 40 and 10 built from the abelian-cover invariant. All 133 Round 36 cover separations are now checkable PERM lines.
  - E562 bwl 30 and bwl 32 without the 120-letter spawn cap are identical to the capped runs.
- **Collapse: Theorem S1 and Q54 are in Lean for every K, and 115 of the 120 open questions are separated for every K** ([kfree](round-40-kfree.md)).
  - Lean: `S1_sep` and `S1_sep_C1C2` (both shape-1 questions) and `Q54_sep`, each for every K ≥ 2.
  - 79 questions are separated by certified real K-free arcs (parametric Krawczyk in affine arithmetic plus the IVT, replayed from the certificate file).
  - The 37 shape-7 questions: on S1's sub-family the relator becomes −(CP)². Exact algebra separates 35 of them (8 of these also need one PERM line at a single K). Q85 is SL(2)-blind, and Q76 is open at K = 2 only.
  - Open:
    - Q8, Q9, Q85 and Q107 are SL(2)-blind. 75 PERM lines separate them at 75 of the 96 pairs (question, K ≤ 25), including every K at which they occur in a closure.
    - Q76 is open at K = 2 only.
  - None of the 2,346 new cases from V20b bwl 26 and F₃ bwl 21 has both sides in one component.
- **E(n): Round 37's closures corrected, the B_n families determined for all n, and C1's type (4,4,10) excluded in PGL(4)** ([en](round-40-en.md)).
  - Round 37's E(n) closures skipped 21–1,942 spawns at the unreported 120-letter cap. Rerun at cap 2000 they have 5,147, 3,979, 3,212, 2,839 and 2,791 nodes (n = 5, 6, 7, 8, ≥ 9). Classes and end states are unchanged, and nothing lies outside D. Undirected closures of E(5)–E(17) agree.
  - A symbolic computation, uniform in n, determines B_n's frozen families for every n ≥ 9 at cap 2n+22 and every n ≥ 10 at cap 2n+24. Lemmas A and B are proved. The families have 60/33 and 111/43 words, and their torus words are E(n)'s own relators.
  - At the family-test cap L + 4 the planned run hypothesis is false.
  - σ_n maps the corrected closures onto each other for n = 9…16. The bridge lemma for all n is still open.
  - C1 in PGL(4): everything reduces to T1, and Scott's bound leaves four types (proved).
    - Type (4,4,10) is excluded in every characteristic, by exact norms with gcd 1 in all 28 Galois orbits.
    - Types (4,6,8) and (6,4,8) fail in characteristic 0 (double precision).
    - Open: characteristic ℓ > 0 for those two types, their degenerate local data, and type (4,4,8).
- **Stable route: all special polyhedra with V ≤ 5 enumerated, Conjecture 4.1 holds for V ≤ 5, and R107's walk is fully certified** ([stable](round-40-stable.md)).
  - The census of special polyhedra with V ≤ 5 has 11 / 173 / 5,929 / 405,607 / 39,115,002 classes, of which 2 / 17 / 239 / 4,676 / 111,459 are contractible.
  - Every contractible class with V ≤ 4 lies in B³'s cap-6 component. 2,379 contractible classes with V = 5 do not; for the twisted ones among them, membership in B³'s class is open.
  - All 1,931 all-twisted contractible classes with V ≤ 5 are certified non-free. So Conjecture 4.1 holds for V ≤ 5, and ♮^k cone(RP²) has no special spine with k − 1 vertices for k ≤ 6. Vertex counts, Whitehead graphs and Euler, Gauss–Bonnet and Lefschetz data cannot decide the conjecture (proved).
  - All 136,671 classes with tw ≤ 4 of R107's walk now carry accepted non-freeness certificates.
  - One family of 26 A₅-epimorphism classes, each with a 3-defect, certifies every sampled tw = 2 member. All 17 floor members reduce to one 3-generator presentation.

## Track reports

| Track | Result |
| --- | --- |
| [(TW∞) case 1, the \|t\| bound, (K_adj)](round-40-twcase.md) | **Lean** `Round40.TwCaseCoin.{coin_iff, coin_of_isConj, x_eq, y_eq, Q_trivial, frame_value, frame_not_in_D}`. **Proved**: Proposition C; (TW∞) is false (explicit witness); Proposition 6.3′ ((TW∞_fam) ∧ (K_adj) ⇒ (a)); profinite obstruction; pure stabiliser criterion (m \| k); Lemma H (holonomy invariant). **Computed**: degree-10 certificate that the two families at the witness differ; census \|t\| ≤ 24 (48 coincidences, 2 separated, 15 undecided); 769 of 814 (K_adj) pairs separated (both checkers); R38's pair separated in degree 24. **Conjectured**: only I and R_P give coincidences in ⟨T_P, L₂, R_P⟩. **Open**: (TW∞_fam); a \|t\| bound; 45 (K_adj) pairs; V20b and V22 base classes. |
| [Exact caps under P3, undirected reruns](round-40-exact.md) | **Lean** `Round40.ExactCaps.{cycle_lemma, estar_collapse, estar_le_four_m, estar_le_eold}`. **Proved**: Theorem 3 (cap + E\*, E\* ≤ min(E, 4m − 1)); the cover-to-PERM construction. **Computed**: piece data (C++ and Python agree on 252,472 classes); packed balls (0 mismatches on 170 balls); exact share F₃ bwl 21 32.5 %, V20b bwl 25 19.4 %; falsification test of Theorem 3 (0 violations, observed excess 0); undirected V20a, V20c ×2, U₁₈ᵃ ×2 identical to the directed runs; 299 FAMOPEN cases certified; 133 cover lines converted; E562 without the spawn cap. **Open**: caps for non-P3 classes (one C(7) class needs excess 3); V20b bwl 27. |
| [K-free curves and Lean](round-40-kfree.md) | **Lean** `Round40.KFreeS1.{S1_sep, S1_sep_of_QC}`, `KFreeS1C2.{S1_sep_C1C2, S1_sep_C1C2_of_QC}`, `KFreeQ54.{Q54_sep, Q54_sep_of_QC}`. **Proved**: shape 7 on S1's sub-family (W = −(CP)², resultant and cyclotomic test). **Computed**: 79 certified arcs (replay 79/79); 17 + 75 PERM lines; Question 3 classification (no case inside one component). **Heuristic**: Q8, Q9, Q85, Q107 are SL(2)-blind on the complex K-free variety. **Open**: those four questions uniformly in K; Q76 at K = 2; Lean ports of shape 7, U, S2 and the arcs. |
| [E(n) uniformly in n, C1, levels](round-40-en.md) | **Proved**: Lemma A (forward moves are maximal agreement intervals); Lemma B (exact Whitehead length change); C1 → T1 reduction and four types in PGL(4). **Computed**: corrected E(n) closures (cap 2000; undirected n ≤ 17); σ_n on the closures n = 9…16; B_n families uniform in n (symbolic engine, brute force at 8 values of n); run hypothesis false at L + 4; type (4,4,10) excluded in every characteristic (two methods); types (4,6,8), (6,4,8) fail in characteristic 0; no visible power in H₄, H₄′ (bounds). **Open**: the bridge lemma for all n; C1 in characteristic ℓ, degenerate data, type (4,4,8); the order of q in H₄. |
| [Census of special polyhedra, Conjecture 4.1, R107](round-40-stable.md) | **Proved**: the enumerator outputs each class once; Proposition 2.1 (free Γ ⇒ P̃ is a special spine of H_V with 2V vertices); Whitehead graphs are cubic and 3-edge-connected; counting, Euler, Gauss–Bonnet and Lefschetz data are automatically satisfied. **Computed**: census V ≤ 5 (brute force for V ≤ 2); Conjecture 4.1 for V ≤ 5 (1,931 certificates); R107's walk fully certified (113,369 new certificates plus 2,334 replacing uncertified verdicts); 313 / 313 positive-residual free B³ classes proved free by lookahead; one A₅ family on R107's samples. **Conjectured**: every tw = 2 member of R107's class has this Γ₂. **Open**: Conjecture 4.1; the 2,379 V = 5 contractible classes outside B³'s cap-6 component. |

## Coordinator checks

- **twcase.**
  - Own G_P conjugacy code, written from scratch (Ḡ = ℤ/P ∗ ℤ/2 necklace plus χ): the witness w (length 658, cyclically reduced) and φ(w) are both conjugate to c₅ in G₅.
  - Negative controls fail as they should: w ≁ c₇^{±1}, xw ≁ c₅, and the P = 7 frame fails. θ₁(s₀) ~ x⁵y² and φ(t) ~ (x⁵y²)⁻¹ in F₂. P_i is the full class preimage in Round 38's definition, so s, s′ ∈ P₁.
  - F recomputed: (5, −2, 7, −3), trace 2, det −1, so it is not in the finite group D.
  - GAP: |⟨x, y | x⁵y², XYYYXyy⟩| = 1, while a perturbed control has order 20. Three more trivial-Q census entries were confirmed, and the census tally (48 coincidences, 2 separated, 15 undecided) was recounted from the GAP lines.
  - Fresh `lake env lean` of `TwCaseCoin`: standard axioms (`frame_value` uses none), no sorry.
  - sepcheck and the independent permcheck: witness 1/1, R38 pair 2/2, (K_adj) 769/769. The 769 certified pairs and the 45 open pairs are disjoint and together are exactly Round 39's 814.
- **exact.**
  - Fresh Lean build of `ExactCaps`: standard axioms. Theorem 3's stage inequalities and the bound E\* ≤ 4m − 1 re-derived by hand. The stage check reran: 219,760 stage lengths, 0 violations.
  - Own piece-invariant code (dynamic programming over all decompositions, not greedy) agrees with the track's code on 294 words.
  - sepcheck ALL OK on all six certificate files; permcheck OK on every PERM line (5, 5, 3, 2, 133).
  - Own reruns of V20c bwl 22 L 28 and U₁₈ᵃ bwl 20 L 30 (fresh build): signature and class-dump md5 identical to the track's. Each of the 53 + 53 FAMOPEN cases has a certificate line naming its (W, u, v).
  - The uncapped E562 bwl 30 and 32 signatures have the same md5 as Round 39's capped runs; bwl 34 at L 32 differs from bwl 32 only in its header line.
- **kfree.**
  - Fresh Lean builds of the three files (219 s, 60 s, 211 s): standard axioms on all six theorems. `lake build` confirms the imported module is current. `not_QC_of_trace` and the meaning of QC read.
  - Arc replay with `--kmode` (own run): 79 OK, 0 failures.
  - Own solver (damped Newton on the K-expanded relator, real form) on 8 arc questions, K = 2–6: a separating representation at every covered K, and none exactly at the reported open values (Q56 at K = 2, Q102 at K = 5), which PERM lines cover.
  - Shape 7: the exact script reproduces 27 ALLK, 9 single bad K and Q85 degenerate. An own mpmath check with a different parametrisation gives W_K = I and A^K = C to 10⁻³⁰ and separating traces, except exactly at the bad K.
  - Q54 identity reproduced. PERM lines: 17/17 and 75/75 in both checkers.
- **en.**
  - Fresh builds and reruns of E(9) (cap 120), E(11) (cap 2000) and E(13) undirected: node counts as reported, and signature and class-dump md5 identical to the track's.
  - Exact norm computation reran: gcd 1 in all 28 orbits. Own numerical check of the Levelt set-up: AC − 1 has rank 1 and A⁷ = 1 on 400 samples, and (c⁻⁴a²)² is never scalar.
  - Own brute-force family search at n = 10, 14, 19: 60/111 and 33/43 words. R_n lies in both families and W_E only in r1's. The H₄′ GAP search reran (0 visible powers).
- **stable.**
  - Rebuilt the enumerator: V = 1–5 class counts reproduced (V = 5 in 470 s). Brute force gives 11 and 173. The all-twisted codes of the census (171 and 1,760) equal the certificate codes exactly.
  - certcheck accepted every line: 171, 1,760, 49,691 and 66,012, plus 20,993 Round 39 R107 certificates. Negative controls accepted 0.
  - The R107 walk dump (136,671 classes) is fully covered by the certificates. The dump, Round 39's certificates and a coverage checker are now in the repository (`experiments/round40_coord_r107cover.py`: ALL COVERED).
  - Own pure-Python A₅ enumeration: 1,816 homomorphisms for the R107 core (1,680 transitive), 2,056 for C4's core, and 256 for the (ℤ/2) ∗ (ℤ/2) control.
- **Not rerun:**
  - twcase: the census GAP runs beyond spot checks, the Σ box computations, the holonomy separator itself (its certificates were checked);
  - exact: the P3 scans (only their outputs were read), the E562 bwl 34 L 34 partial run;
  - kfree: the scan and arc certification runs (the certificate replay was rerun), the Singular lifts behind S1;
  - en: the (4,6,8)/(6,4,8) middle convolution, the σ_n comparisons, the H₄ solvable-quotient search;
  - stable: the R107 battery and A₅ runs (the certificates were checked), the lookahead prover, the handlebody spine enumeration.

## Corrections and clarifications to earlier rounds

- **Rounds 36–39, (TW∞).**
  - W-determinacy, observed in Round 36 and assumed as (TW∞) in Rounds 37–39, is false. There is an explicit counterexample at Whitehead length 658.
  - Round 38's frame test (14,917 classes, WL ≤ 34) is consistent with this, because the failure lies far beyond its range.
  - Proposition 6.3 of Round 37 holds with (TW∞) replaced by (TW∞_fam).
  - Round 38's derivation of L(c₀) and its per-class finiteness corollary lose their hypothesis. The Lean statements remain true as conditional theorems.
  - Theorem TW (Round 39, no Dehn-twist symmetry) is unaffected.
- **Round 37 census, E(n) closures.** They skipped 21–1,942 spawned states (n = 5…12) at the 120-letter spawn cap, which was not reported. The corrected closures have the same classes and end states, and nothing lies outside D.
- **Round 39 synthesis.**
  - V20a, V20c and U₁₈ᵃ (Round 36–37 bounds) and E(5)–E(17) are now rerun undirected.
  - The E562 spawn cap lost nothing at bwl 30 and 32.
  - Theorem S1 is now in Lean.
  - Round 39 stable's 2,334 uncertified "countA5" verdicts on R107 now have line certificates.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Cross-family cases: every case met so far is separated. This now includes the undirected V20a, V20c and U₁₈ᵃ reruns, the two U₁₈ᵃ cases open since Round 35, and 115 of the 120 collapse questions for every K.
  - Families: exact for torus classes (Lemma E), for infinite-stabiliser classes (Round 37), and for P3 classes with the cap + E\* ≤ 4m − 1 (Theorem 3). The P3 scans make 32.5 % of F₃ bwl 21 and 19.4 % of V20b bwl 25 exact inside the closures.
  - Statement (a) ⟸ (TW∞_fam) + (K_adj). (TW∞) itself is false. For (TW∞_fam) the 48 known coincidence sets W_t are the place to look, either for an element of Ŝ ∖ D or for a per-t obstruction. 45 (K_adj) pairs are open.
  - Still open:
    - caps for non-P3 frozen words;
    - a |t| bound;
    - the B_n bridge lemma for all n;
    - five collapse questions;
    - V20b beyond bwl 26.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. C1 has no PGL(4) image of type (4,4,10) in any characteristic.
- **Quotients of AK(3)** (ordinary route). Not worked on; unchanged since Round 35. Searches of H₄ and H₄′ for a visible power found none (bounds only).
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - Every contractible special polyhedron with V ≤ 4 lies in B³'s class. At V = 5, 2,379 contractible classes are not reached by B³'s cap-6 component; the untwisted ones are spines of B³, and the twisted ones are open.
  - Conjecture 4.1 holds for V ≤ 5 and is open in general.
  - No candidate member is free; every class with tw ≤ 4 of R107's walk is certified non-free.

## Leads for Round 41

1. **(TW∞_fam) on the coincidence sets.** For each of the 48 known coincidence words t, the base partners with second partner t form an explicit set W_t (w = m₁⁻¹ g c g⁻¹ over all splittings).
   - Either find w ∈ W_t with t ~ T^{±1} in G_w. That is an element of Ŝ ∖ D, eliminating E562, and must become a full certificate.
   - Or block all of W_t at once by one finite quotient per t (the profinite obstruction does not apply to a fixed t).
   - Then find a structural criterion for coincidences and a |t| bound, and close the 45 (K_adj) pairs.
2. **Exact families everywhere.** Scan the remaining P3 lines (or run `--p3exact`), give non-P3 C(7) classes a proved cap (one class needs excess 3), and push V20b to bwl 27. Then use the exact closures to restate the finite bounds as exact statements per family.
3. **The last collapse questions and Lean.** Decide Q76 at K = 2. Find the trace identity behind the SL(2)-blind Q8, Q9, Q85 and Q107 and separate them uniformly (SL(3) K-free families or larger quotients). Port shape 7, U and S2 to Lean. Classify Question 3's 433 new templates and 1,059 shapeless cases.
4. **E(n) for all n, and C1.**
   - Justify the family test at cap L + 2, or add the overlap offset as a second symbolic parameter. Then run the symbolic engine on the whole E(n) closure to get σ-stability for every n ≥ 9.
   - C1: types (4,6,8) and (6,4,8) in every characteristic, then type (4,4,8).
5. **Stable route: new small candidates.**
   - The 2,379 contractible V = 5 classes outside B³'s cap-6 component are the first candidates found by exhaustion rather than by construction. Run BFS at caps 6–7, the battery and the prover on the twisted ones; any class that stays separate is a new candidate.
   - Identify R107's Γ₂ and how N and L̃ moves act on Γ, aiming at a stable invariant.
   - Conjecture 4.1 by superadditivity of special complexity, and the all-twisted census at V = 6.
