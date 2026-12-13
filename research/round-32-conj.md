# Round 32, track `conj`: one-relator conjugacy questions behind chirality eliminations

2026-12-13. **No disproof is claimed.** Nothing here shows that Ŝ(U) is finite for any U. The two decisive questions of the track are answered, both negatively for eliminations: the F₃ question has the answer *no* (Lean), and all 26 unseparated U₁₈ᵃ first halves are refuted. So neither F₃ = R107 nor U₁₈ᵃ is eliminated; both remain chirality candidates. F₃ has no family-length-1 bridge at the Round 31 seed caps (all 144 candidate orbits refuted, Lean), nor with the A₃ seeds extended to cap 30 (190 orbits, Lean); F₅ = V20b has none with B₅ extended to cap 34 (2 orbits, Lean). For U₁₈ᵃ the 26 family-length-2 candidates with an unseparated first half are refuted (Lean), and 823 candidates remain untested (track `bridge3`). All separations are by SL(2,p)-representations, and Lemma 1.1 explains why the permutation and PSL(2,q) searches of Round 31 missed some of them.

Notation as in research/round-30-bridgelemma.md (Theorem T, Lemma D, frames, D) and research/round-31-bridge2.md (§1.1, chains of family length 2). X = x⁻¹, Y = y⁻¹. Words are evaluated as products of their letters from left to right.

## 0. Results

| # | Statement | Label |
|---|---|---|
| 1 | **The F₃ question has a negative answer.** In G = ⟨x, y \| w₀⟩, w₀ = XXXYxxxYXyyxYXXXYxxxy, the element t = x⁴yX³y is conjugate neither to r = x⁴YX³Y nor to r⁻¹. Witness: x ↦ [[0,4],[1,0]], y ↦ [[1,3],[2,2]] over F₅ is a homomorphism G → SL(2,5), onto; ρ(r) is a nontrivial unipotent (trace 2, order 5) and ρ(t) is minus a unipotent (trace 3 = −2, order 10). | **Lean** `ACResearch.Round32.ConjF3.not_conj0`; also certificate, Python and GAP re-checks |
| 2 | The three F₃ orbits left open by Round 31 are refuted **directly** (without the automorphism reduction of Round 31 §3.3), each by a surjection onto SL(2,5) with the same unipotent / minus-unipotent pattern. | **Lean** `ACResearch.Round32.ConjF3.f3_round31_open_candidates_refuted` (all four cases); certificates |
| 3 | Hence **all 1,076 family-length-1 candidates (144 orbits) of F₃ = R107 at seeds A₃ cap 28 + B₃ cap 32 are refuted**: inside these caps F₃ has no family-length-1 bridge, so Lemma D does not eliminate F₃ there (nor at A₃ cap 30, item 6). Independent second method: SL₂(F_p) traces (p ≤ 47) separate all 144 orbit representatives, including the 141 that Round 31 refuted by permutation quotients. | **Lean** `ACResearch.Round32.ConjF3SL2.f3_all144_orbits_refuted` (all 144 orbit representatives, by SL₂(F_p) traces); independently Round 31's 141 certificates + `ConjF3`; Python 144/144, GAP 144/144 |
| 4 | **All 26 unseparated U₁₈ᵃ first halves are refuted.** They are 25 distinct questions on 7 frozen relators. Each is separated by a surjection onto SL(2,p), p ∈ {5, 19, 23, 31, 43, 59}. So the 26 family-length-2 candidates of Round 31 with these first halves are not chains, and no second half needs to be decided. Round 31 (Run D, λ = 18, ℓ = 24): now 563 + 26 = 589 of the 1,412 candidates are refuted; the other 823 are untested (track `bridge3`). | **Lean** `ACResearch.Round32.ConjU18a.u18a_unseparated_first_halves_refuted`; certificates, Python 25/25, GAP 25/25 |
| 5 | **Why earlier searches missed these.** (i) *Central sign.* In the four F₃ separations at p = 5 (items 1–2) and in four of the 25 U₁₈ᵃ ones (p = 5, 5, 19, 59), tr ρ(t) = −tr ρ(u): the images agree in PSL(2,p) and differ only by the central sign. PSL(2,q) epimorphism searches, permutation quotients in which −I acts trivially (a transitive action of SL(2,5) in which −I acts nontrivially has degree ≥ 24), and the ±trace filter of `round31_bridge2_fl2.cpp` (p ≤ 19) cannot see such a separation. For a unimodular relator W every PSL(2,p)-representation lifts to SL(2,p) with W ↦ I, and the relative sign of tr u and tr t does not depend on the lift, so exact traces strengthen that filter at no cost. (ii) *Range.* The other 21 U₁₈ᵃ separations (p = 23, 31, 43) and the two F₃ ones at p = 31 are PSL(2,p)-separations, at primes above the filter's range and with no transitive action of degree ≤ 11. | **proved** (§1); counts **computed** from the certificate files |
| 6 | **Larger seed caps.** F₃: with A₃ extended to cap 30 (1,294,404 seeds, new) and B₃ cap 32 there are 1,444 family-length-1 candidates in 190 orbits (144 old, 46 new); **all 190 orbits are refuted** by SL(2,p), p ≤ 47, so F₃ has no family-length-1 bridge at these caps. F₅ = V20b: with B₅ extended to cap 34 (A₅ cap 28) there are 8 candidates in 2 orbits (1 new); both are refuted (SL(2,5), SL(2,29)). | **Lean** `ACResearch.Round32.ConjF3c30.f3_c30_all190_orbits_refuted`, `ACResearch.Round32.ConjF5.f5_c34_orbits_refuted`; Python and GAP 190/190, 2/2; candidate lists **computed** (`round32_conj_dpstream.py`, validated against Round 31) |
| 7 | A reusable exact separator `experiments/round32_conj_sl2sep.cpp` (all absolutely irreducible SL₂(F_p)-characters of G_W, certificate output) with two independent checkers (`round32_conj_sl2check.py`, pure Python; `round32_conj_sl2check.g`, GAP, which also tests non-conjugacy inside the image group), a Lean generator (`round32_conj_sl2lean.py` + the lemma `ACResearch.Round32.ConjSL2.not_isConj_of_trace`), and a characteristic-0 diagnostic `round32_conj_sl2var.py` (Singular). Calibration: on 48 true conjugacies (both halves of the 28 verified chains of E59, E120, E209) it separates nothing (2,984 irreducible characters seen); on Round 30's 22 E59/E120 candidates it separates the 6 that Round 30–31 refuted by S₇ and SL(2,7), and none of the 16 Baumslag–Solitar-type ones, for which an exact Singular computation shows that SL₂(ℂ) traces cannot separate (§4.3). | tools (§4); Lean lemma; calibration **computed** |

## 1. Why the earlier quotient searches missed these separations

**Lemma 1.1 (lifting, proved).** Let W ∈ F₂ be cyclically reduced, not a proper power, with ab(W) primitive in ℤ² (true for every relator of a balanced presentation of the trivial group, and for every partner of a torus relator in a state). Then every homomorphism G_W → PSL(2,p) lifts to a homomorphism G_W → SL(2,p), and for u, t ∈ G_W with ab(u) = ±ab(t) the ratio tr ρ̃(u)/tr ρ̃(t) does not depend on the lift ρ̃ (when tr ρ̃(t) ≠ 0).

*Proof.* G_W is a one-relator group whose relator is not a proper power, so its presentation complex is aspherical (Lyndon) and H₂(G_W) = ker(ℤ → ℤ², 1 ↦ ab(W)) = 0, H₁(G_W) = ℤ²/⟨ab(W)⟩ ≅ ℤ. By universal coefficients H²(G_W; ℤ/2) = Hom(H₂, ℤ/2) ⊕ Ext(H₁, ℤ/2) = 0, so the central extension 1 → {±I} → SL(2,p) → PSL(2,p) → 1 splits over every homomorphism G_W → PSL(2,p). In practice: if W(X, Y) = −I, one of the exponent sums of W is odd, and changing the sign of that generator's matrix gives W ↦ I. Two lifts differ by a character χ: G_W → {±1}, which factors through H₁ = ℤ; then χ(u) = χ(t) because ab(u) = ±ab(t), so tr χρ̃(u)/tr χρ̃(t) = tr ρ̃(u)/tr ρ̃(t). ∎

So "tr ρ(u) = −tr ρ(t) ≠ 0 for an SL(2,p)-representation with W ↦ I" is a well-defined obstruction to u ~ t^{±1} that every PSL(2,p) test, and every test through permutation actions of the image in which −I acts trivially, misses.

- The SL(2,p) filter of `experiments/round31_bridge2_fl2.cpp` (Round 31 family-length-2 test) accepts pairs with W ↦ ±I and compares min(tr, p − tr) (function `cls`, comment "conjugacy invariant: cycle type (S_n) or +-trace (PSL(2,p))"). By Lemma 1.1 one can always normalise W ↦ I and compare exact traces. With exact traces, the three sign-only U₁₈ᵃ separations at p = 5, 5, 19 (item 4) would already have been found by the filter (p ∈ {5, …, 19}); the fourth sign-only one is at p = 59, and the other 21 are PSL(2,p)-separations at p = 23, 31, 43, outside the filter's range.
- GAP's epimorphism searches of Round 31 (`round31_family_gquot.g`) work with permutation groups PSL(2,q), so they see only the PSL image, and their list started at q = 7: A₅ = PSL(2,5) was not in it. The epimorphisms onto PSL(2,29), PSL(2,53) found there are consistent with this: our scan finds, for w₀, 6 irreducible SL(2,29)-characters (4 separating, 2 not) and 2 non-separating SL(2,53)-characters (§2.3).
- A transitive permutation representation of SL(2,5) in which −I acts nontrivially has a point stabiliser not containing −I, hence of odd order (−I is the unique involution), hence of order ≤ 5, hence degree ≥ 24. The low-index searches (index ≤ 11) could not see the p = 5 separations. Similarly SL(2,31), SL(2,43), … have no small faithful transitive actions.

This is the second time in the programme that the central sign decides a family-length-1 question (Round 31 refuted E120's four open candidates by SL(2,7) in the same way; the calibration of §4.3 recovers them with tr t = −tr u = 5 in F₇).

## 2. The F₃ question

### 2.1 Statement and proof

Round 31 (research/round-31-family.md §3.3) found, at seeds A₃ cap 28 + B₃ cap 32, 1,076 family-length-1 candidates of F₃ = R107 = (x⁴yXy, y⁴xY³x) in 144 signed-permutation orbits; 141 orbits were refuted by finite permutation quotients, and 3 were open:

| case | w | r | t | ratio |
|---|---|---|---|---|
| 1 (part 1) | XXXYxxxyXXXyxYYXyxxxy | XXXXYxxxY | XXXXyxxxy | diag(1,−1) |
| 2 (part 2) | XXXXXYxyxxyXYxYXXXyxxxY | XXXXXXYxY | XXXXXYxxY | [[1,0],[1,1]] |
| 3 (part 2) | XXXXYxyxyXYxxYXXXyxxxY | XXXXXYxxY | XXXXYxxxY | [[1,0],[1,1]] |
| 0 (common form) | w₀ = XXXYxxxYXyyxYXXXYxxxy | x⁴YX³Y | x⁴yX³y | — |

**Theorem 2.1 (Lean).** In each case, t is conjugate neither to r nor to r⁻¹ in G_w = ⟨x, y | w⟩.

*Proof.* With x ↦ A = [[0,4],[1,0]] and y ↦ B over F₅, where B = [[1,3],[2,2]] (cases 0, 1), [[1,1],[0,1]] (case 2), [[0,4],[1,1]] (case 3), the relator maps to I, so this is a homomorphism ρ: G_w → SL(2,5). One of ρ(r), ρ(t) has trace 2 and order 5, the other trace −2 and order 10. If a = g b g⁻¹ then a⁵ = g b⁵ g⁻¹; and (b⁻¹)⁵ = (b⁵)⁻¹. So an element of order 10 is conjugate neither to an element of order 5 nor to its inverse. ∎

- Lean: `lean/ACResearch/Round32/ConjF3.lean`, theorems `not_conj0` … `not_conj3` and the conjunction `f3_round31_open_candidates_refuted`. SL(2,5) is realised as permutations of the 24 nonzero vectors of F₅² (matrix acting on columns; vector (v₁,v₂) ↦ index 5v₁ + v₂ − 1), ρ = `PresentedGroup.toGroup`, every finite check by kernel `decide`. Compiles in 12 s; `#print axioms`: `propext`, `Classical.choice`, `Quot.sound`. Log: `results/round32_conj_lean_compile.log`. The relator and element words in the file were compared with the strings of the table by script.
- Certificates: `certificates/round32_conj_sep_f3.txt` (cases 0–3 and the two orbits refuted by PSL(2,31) in Round 31, which SL(2,31) also separates). `round32_conj_sl2check.py`: 6/6 valid; `round32_conj_sl2check.g`: 6/6 valid, images of order 120 (= |SL(2,5)|) and 29,760 (= |SL(2,31)|), and the images of t and t⁻¹ are not conjugate to that of r inside the image group.

The instructions asked which frame ratio results for w₀ itself. Since t ≁ r^{±1} in G_{w₀}, Lemma D(a) gives no bridge at w₀ (nor at the three partners, which are images of w₀ under automorphisms of F₂ that carry the question along), so the ratio plays no role.

**Consequence (proved, with Round 31's certificates and Lemma D(a)).** All 144 orbits of F₃ family-length-1 candidates at seeds A₃ c28 + B₃ c32 are refuted. F₃ = R107 is not eliminated by Lemma D at these caps, and remains a chirality candidate. (Larger seed caps can create new candidates; §2.4.)

### 2.2 Second method for all 144 orbits

`round32_conj_sl2sep.cpp` separates all 144 orbit representatives of `certificates/round31_family_sep_f3.txt` by SL₂(F_p) traces with p ≤ 47 (p = 5: 53, 7: 34, 11: 8, 13: 4, 17: 6, 19: 4, 23: 12, 29: 7, 31: 6, 37: 8, 47: 2). Certificates: `certificates/round32_conj_sep_f3_all144.txt`; Python 144/144 valid, GAP 144/144 valid (`results/round32_conj_f3_all144_gap.txt`). So the F₃ family-length-1 refutation at these caps now has two independent certificate sets. The 144 SL₂ certificates are also a Lean theorem: `lean/ACResearch/Round32/ConjF3SL2.lean` (generated by `experiments/round32_conj_sl2lean.py`), theorem `ACResearch.Round32.ConjF3SL2.f3_all144_orbits_refuted`, a conjunction of 144 statements ¬IsConj(u, t) ∧ ¬IsConj(u, t⁻¹) in `PresentedGroup {w}`; each case is a homomorphism `PresentedGroup.toGroup` into `SpecialLinearGroup (Fin 2) (ZMod p)` whose relator check and trace inequality are kernel `decide`. Compiles in 3 min 30 s; axioms `propext`, `Classical.choice`, `Quot.sound`. A script compared all 144 (w, u, t, p, matrices) of the Lean file with the certificate file (144/144 equal).

### 2.3 Structure (context for later rounds)

- *τ-symmetry.* τ: x ↦ x, y ↦ Y maps w₀ to a cyclic permutation of w₀⁻¹ and r to t, so τ induces an automorphism of G and the question was whether τ preserves the conjugacy class of r. On SL₂-characters τ acts by (s, u, v) ↦ (s, u, su − v) (s = tr x, u = tr y, v = tr xy). The separating SL(2,5)-characters are the τ-orbit (0, 3, ±1). On the slice s = 0 we have A² = −I, A⁴ = I and A⁻³ = A (A = ρ(x), B = ρ(y)), so ρ(t) = BAB and ρ(r) = B⁻¹AB⁻¹. With B² = uB − I and B⁻² = (u² − 1)I − uB this gives tr ρ(t) = tr(AB²) = uv − s = uv and tr ρ(r) = tr(AB⁻²) = (u² − 1)s − uv = −uv (proved). So **every** representation of G with tr ρ(x) = 0 and tr ρ(y)·tr ρ(xy) ≠ 0 separates (odd characteristic).
- *Characters over small fields* (computed, `--chars`): irreducible SL₂(F_p)-characters of G exist for p = 5 (2, both separating), 11 (4/4), 19 (4/4), 29 (6, 4 separating), 31 (4/4), 41 (4/4), 53 (2, none separating), 59 (4/4), 61 (4/4), and for no other p ≤ 61. The separating ones occur at p = 5 and at every p ≡ ±1 (mod 5) up to 61 (exactly the primes for which F_p contains √5), they all have s = 0, and each has image isomorphic to SL(2,5) ≅ 2I, the binary icosahedral group (GAP `IdGroup`, p = 11, 19, 29, 31, 59): one representation G → 2I, seen in every characteristic p ≡ 0, ±1 (mod 5).
- *Magnus–Moldavanskii* (checked by script: the product of conjugates below reduces freely to w₀ itself, and y₄y₁x, y₄⁻¹y₁⁻¹x reduce to t, r): w₀ has x-exponent sum 0; with y_i = x^i y x^{−i}, w₀ = y_{−3}⁻¹ y_0⁻¹ y_{−1}² y_0⁻¹ y_{−3}⁻¹ y_0, and t = y_4 y_1 x, r = y_4⁻¹ y_1⁻¹ x. After shifting indices by 4 the base group is H = ⟨y₁, y₂, y₃, y₄ | y₁⁻¹y₄⁻¹y₃²y₄⁻¹y₁⁻¹y₄⟩ = (F(y₁, y₄) ∗_{y₃² = y₄y₁y₄⁻¹y₁y₄} ⟨y₃⟩) ∗ ⟨y₂⟩, an amalgam, with associated free subgroups A = ⟨y₁, y₂, y₃⟩, B = ⟨y₂, y₃, y₄⟩. Collins' lemma reduces t ~ r to a twisted-conjugacy equation in H of the form y₄y₁ = z⁻¹ y₄⁻¹y₁⁻¹ φ(z), z in an associated subgroup (φ: y_i ↦ y_{i+1}); this is stated for later rounds and was not checked in detail. The SL(2,5) map shows that the equation has no solution, so no Collins-type procedure was needed. (Since the x-exponent sum of w₀ is 0, x ↦ 1, y ↦ 0 defines G → ℤ with t, r ↦ 1 and r⁻¹ ↦ −1, so t ≁ r⁻¹ is immediate; the content of the question was t ~ r.)

### 2.4 Higher seed caps

Round 31's candidate set depends on the seed caps (A₃ = T(2,5) family to cap 28, B₃ = T(2,7) family to cap 32). This round extends A₃ to cap 30 with the Round 30 enumerator (`experiments/round30_bridgelemma_famenum.cpp`, unchanged): `famenum --fam 5,2,xyxyxyxyxYXYXY,1,-1,0,1 --cap 30` lists **1,294,404** seed states in 2,284 s (by |r|: 7: 1,181,824; 9: 58,074; 10: 46,738; 11: 702; 12: 4,780; 13: 2,190; 15: 42; 16: 48; 19: 6), against 190,630 at cap 28. The Lemma D candidates are then extracted by `experiments/round32_conj_dpstream.py`, the memory-light version of Round 31's `round31_family_dpall.py` (same helper functions, external sort instead of an in-memory dictionary).

*Validation (computed).* On Round 31's seeds (A₃ c28 + B₃ c32) `round32_conj_dpstream.py` reproduces Round 31's output exactly: the sorted CAND lines are byte-identical (1,076), the statistics line is the same (864,084 partners, 3,936 with ≥ 2 torus relators, 3,904 of them non-torus), and its 144 orbits are those of `certificates/round32_conj_sep_f3_all144.txt`. All 190,630 cap-28 seed lines occur, with the same frames, in the cap-30 file.

*Result at A₃ c30 + B₃ c32 (computed).* 1,537,872 seeds, 3,065,684 distinct partners, 9,792 partners with ≥ 2 torus relators (9,756 non-torus), **1,444 candidates in 190 orbits**: the 1,076 candidates and 144 orbits of the Round 31 caps, plus 368 candidates in **46 new orbits** (frame ratios of the 190 representatives: [[1,0],[1,1]] 96, diag(1,−1) 41, [[0,1],[1,0]] 27, [[1,−2],[−2,3]] 15, and five more with 1–3 orbits each). In 1,008 cases a (partner, relator) pair is met again with a frame that differs from the first one by more than ±I; all these ratios F·F₀⁻¹ lie in D, so the candidate set does not depend on which frame is kept (replacing F₀ by dF₀, d ∈ D, multiplies h by an element of D).

*All 190 orbits are refuted* (**Lean** `ACResearch.Round32.ConjF3c30.f3_c30_all190_orbits_refuted`, file `lean/ACResearch/Round32/ConjF3c30.lean`, generated from `certificates/round32_conj_sep_f3_c30.txt`; Python 190/190, GAP 190/190). The separator needs p ≤ 47 (p = 3: 5, 5: 69, 7: 42, 11: 8, 13: 6, 17: 13, 19: 5, 23: 15, 29: 8, 31: 6, 37: 8, 41, 43: 1 each, 47: 3). Of the 46 new orbits, 21 are separated only by the central sign (tr t = −tr u). So **F₃ has no family-length-1 bridge at seeds A₃ c30 + B₃ c32** (proved, with Lemma D(a)). Larger caps can again create candidates; B₃ at cap 34 was not run (B₃ cap 32 took 1,079 s in Round 31, and the cost grows quickly with the cap). Data: `results/round32_conj_f3_caps.txt`.

*F₅ = V20b at a larger B-cap.* Round 31's single F₅ candidate orbit (w = XXXXXYYxxxxxYXyyyxY, r = XXXXXXYxxxxxY, t = XXXXXXyxxxxxy, refuted there by S₆) is also separated by the very same SL(2,5) pair x ↦ [[0,4],[1,0]], y ↦ [[1,3],[2,2]] that refutes w₀ (traces 3 = −2 and 2). Extending B₅ = T(2,11) from cap 32 to cap 34 (`famenum --fam 11,2,xxxxxyxxxxxyxxxxxyxxxxxyxYXXXX,0,1,1,-5 --cap 34`: 1,244 seeds, 277 s) and keeping A₅ at cap 28 gives 8 candidates in 2 orbits (computed): Round 31's 4 candidates plus a new orbit, w = XXXXXXYXyyyxYxxxxxxYY with the same r, t and ratio diag(1,−1). It is separated at p = 29 (onto SL(2,29), traces 9 and −1); no prime p < 29 separates it, so the SL(2,5) pattern is not uniform. Both orbits are refuted (**Lean** `ACResearch.Round32.ConjF5.f5_c34_orbits_refuted`; `certificates/round32_conj_sep_f5.txt`, Python 2/2, GAP 2/2; data `results/round32_conj_f5_caps.txt`). The 16 frame coincidences met (in the same sense) all lie in D.

## 3. U₁₈ᵃ: the 26 unseparated first halves

Source: `results/round31_bridge2_u18a.txt`, lines `NOSEP W u t 11` (25 distinct questions "u ~ t^{±1} in G_W?", 7 frozen relators W), first halves of 26 of the 1,412 candidates of Run D (λ = 18, ℓ = 24).

| W (frozen relator W_d) | questions | separating prime(s) |
|---|---|---|
| xxxxxxxyXXXYxyyy | 8 | 43 |
| xxxxxxyXXXYYYXyyXy | 2 | 5 |
| xxxxxxyXYxxxyXYY | 1 | 43 |
| xxxxxxyxYYYXXY | 10 | 23 |
| xxxxxyXXXYYxxxyXXy | 2 | 19, 31 |
| xxxxxyyXXXYxYXyXyy | 1 | 43 |
| xxxxyXXYYxyXYXYYY | 1 | 59 |

Every separating representation is onto SL(2,p) (GAP: image orders 120, 6,840, 12,144, 29,760, 79,464, 205,320). Certificates `certificates/round32_conj_sep_u18a.txt`: Python 25/25, GAP 25/25. **Lean**: `lean/ACResearch/Round32/ConjU18a.lean`, theorem `ACResearch.Round32.ConjU18a.u18a_unseparated_first_halves_refuted` (25 cases, same construction as `ConjF3SL2`; 37.5 s; axioms `propext`, `Classical.choice`, `Quot.sound`; the 25 (W, u, t, p, matrices) of the Lean file were compared by script with the certificate file, 25/25 equal). A script matched the CAND lines of Run D: exactly 26 candidates have one of these first halves, and their h-distribution equals the one printed in the Round 31 file ({1,1,2,1}: 2, {1,−1,−1,0}: 6, {1,−1,4,−3}: 1, {1,0,1,1}: 9, {1,0,−8,−1}: 1, {0,1,−1,2}: 2, {3,−1,4,−1}: 1, {3,−1,5,−2}: 1, {2,−1,−3,2}: 1, {1,0,2,−1}: 2). By Lemma D(a) the first half of each of them does not exist, so none of the 26 is a chain (**proved**). Decisive question 2 asked to decide the second halves of the conjugate first halves: there are none.

## 4. The separator: method, checkers, calibration, limits

### 4.1 Method (`experiments/round32_conj_sl2sep.cpp`)

Input: any lines whose first three tokens over {x, X, y, Y} are W, u, t (so certificate files, `NOSEP W u t idx` lines of Round 31, and `QUESTION w r t` lines of `round32_conj_dpstream.py` are accepted directly). For each prime p in [pmin, pmax] and each W, the program enumerates all trace triples (s, u, v) ∈ F_p³ with κ = s² + u² + v² − suv − 2 ≠ 2, realises each over F_p as X = [[s, −1], [1, 0]], Y = [[a, b], [c, d]] (d = u − a, c = sa + b − v, a point (a, b) of the conic det Y = 1), and keeps those with W(X, Y) = I. Completeness (proved, standard): an absolutely irreducible SL₂-representation is determined up to conjugacy by (s, u, v), and every absolutely irreducible character with values in F_p is realised over F_p (finite fields have trivial Brauer group), so each irreducible F_p-character of G_W is tested exactly once, whatever matrix realisation is chosen (W(X, Y) = I is invariant under conjugation). Reducible representations never separate when ab(u) = ±ab(t) (their traces factor through G_W^ab), which holds in every Lemma D question. A line `SEP W u t p=P X=… Y=… tru=… trt=…` is written when tr u(X, Y) ≠ tr t(X, Y); `NOSEP2` lines list the questions with no separating character for p ≤ pmax. Cost: O(p³·|W|) per relator and prime; p ≤ 61 takes seconds per relator.

The soundness of a SEP line depends only on the line itself: det X = det Y = 1, W(X, Y) = I, tr u ≠ tr t. Then x ↦ X, y ↦ Y defines a homomorphism G_W → SL(2, p), and conjugate elements have equal traces, as do A and A⁻¹ = adj A in SL₂.

### 4.2 Independent checks

- `experiments/round32_conj_sl2check.py` (pure Python, no code shared with the C++): deterministic primality test, det = 1, W(X, Y) = I, traces recomputed and compared with the printed ones; exit code 0 iff every line is valid.
- `experiments/round32_conj_sl2check.g` (GAP): `GroupHomomorphismByImages` from the finitely presented group ⟨x, y | W⟩ to SL(2, p) (returns `fail` unless the relator holds), then `IsConjugate` inside the image group for u vs t and u vs t⁻¹, and the image order.
- `experiments/round32_conj_sl2lean.py`: SEP lines → a Lean file, one homomorphism `PresentedGroup.toGroup` into `SpecialLinearGroup (Fin 2) (ZMod p)` per case, relator and trace inequality by kernel `decide`, conclusion by `ACResearch.Round32.ConjSL2.not_isConj_of_trace` (Lean: if tr ρ(u) ≠ tr ρ(t) for a homomorphism ρ to SL(2, R), R commutative, then ¬IsConj u t ∧ ¬IsConj u t⁻¹). Kernel `decide` handles p ≤ 59 (the largest prime used) at about 1.5 s per case.

### 4.3 Calibration and limits (computed, `results/round32_conj_calibration.txt`)

- *Soundness test.* Both halves of the 28 verified family-length-2 chains of E59, E120, E209 (Round 31 bridge2 calibration) are 48 distinct **true** conjugacies. The separator, p ≤ 61, reports 0 separations (2,984 irreducible characters met). A bug in word evaluation or trace comparison would very likely have produced false separations here.
- *Power test.* Round 30's 22 family-length-1 candidates of E59/E120 are all non-conjugate (proved in Rounds 30–31). The separator (p ≤ 101) refutes the 4 E120 candidates by SL(2,7) (as Round 31 hubs did) and the 2 refuted by S₇ in Round 30 (here by SL(2,5)); it separates **none** of the 16 Baumslag–Solitar-type candidates refuted by Britton's lemma (round-30-bridgelemma.md Prop. 4.1).
- *Characteristic-0 diagnostic* (`experiments/round32_conj_sl2var.py`, Singular). It builds J = (W(X, Y) − I, bc − 1) for X = [[s, −1], [1, 0]], Y = [[0, b], [−c, u]] (every irreducible SL₂(ℂ)-character is realised so, with v = b + 1/b), saturates by κ − 2, and decides whether D = tr u − tr t lies in the radical (Rabinowitsch). Results: the 16 BS-type candidates are **BLIND** (character varieties of dimension 0 with 12, 18 or 24 points, D vanishing on all of them); the 4 SL(2,7) cases and the 2 S₇ cases are **NOT BLIND**. BLIND means: tr u = tr t on every irreducible SL₂(ℂ)-representation; clearing denominators in (κ − 2)^N D^m ∈ J shows that then SL₂(F_p)-traces can separate for at most finitely many p (proved). So BS-type questions need a combinatorial argument (Britton / Collins), and the diagnostic tells in seconds which questions are worth a large-p scan.
- *Limits.* A NOSEP2 line proves nothing. SL₂ traces cannot refute a question for which tr u = tr t on every SL₂-representation (the BLIND case, e.g. the BS-type candidates, where u and t have the same trace although they are not conjugate); for those, SL₃(F_q) points or Collins' procedure would be the next tools. In this round no SL₃ or Collins step was needed.

### 4.4 Usage

```
g++ -O2 -march=native -std=c++17 -o sl2sep experiments/round32_conj_sl2sep.cpp
./sl2sep --pmax 61 QUESTIONS.txt > out.txt                  # lines "W u t" (first three xXyY tokens)
grep '^SEP' out.txt > cert.txt
python3 -B experiments/round32_conj_sl2check.py cert.txt     # independent check 1
echo 'INFILE:="cert.txt";; Read("experiments/round32_conj_sl2check.g");' | gap -q -o 2g   # independent check 2
python3 -B experiments/round32_conj_sl2lean.py cert.txt ConjNew theorem_name "doc" > lean/ACResearch/Round32/ConjNew.lean
python3 -B experiments/round32_conj_sl2var.py W u t --components --timeout 600   # BLIND / NOT BLIND triage
```
Options of the separator: `--pmin`, `--pmax`, `--all` (print every separating character, not only the first), `--chars` (count irreducible characters per prime).

## 5. Files and reproduction

Written this round (all new):

- `research/round-32-conj.md` (this report).
- `experiments/round32_conj_sl2sep.cpp` (separator), `round32_conj_sl2check.py` and `round32_conj_sl2check.g` (independent checkers), `round32_conj_sl2lean.py` (Lean generator), `round32_conj_sl2var.py` (characteristic-0 diagnostic), `round32_conj_u18a_match.py` (matching of the U₁₈ᵃ first halves with Run D's CAND lines), `round32_conj_dpstream.py` (Lemma D candidates from large seed files, memory-light version of `round31_family_dpall.py`).
- `certificates/round32_conj_sep_f3.txt` (6), `certificates/round32_conj_sep_f3_all144.txt` (144), `certificates/round32_conj_sep_f3_c30.txt` (190), `certificates/round32_conj_sep_f5.txt` (2), `certificates/round32_conj_sep_u18a.txt` (25).
- `results/round32_conj_f3.txt`, `results/round32_conj_f3_all144_gap.txt`, `results/round32_conj_f3_caps.txt` (famenum A₃ cap 30 log, dpstream validation, the 190 orbits, their separation and both checks), `results/round32_conj_f5_caps.txt` (F₅ with B₅ cap 34), `results/round32_conj_u18a.txt`, `results/round32_conj_calibration.txt`, `results/round32_conj_lean_compile.log`.
- `lean/ACResearch/Round32/ConjF3.lean` (SL(2,5) as permutations of F₅² ∖ 0; theorems `not_conj0`–`not_conj3`, `f3_round31_open_candidates_refuted`), `ConjSL2.lean` (trace criterion `not_isConj_of_trace`), `ConjU18a.lean` (`u18a_unseparated_first_halves_refuted`, 25 cases), `ConjF3SL2.lean` (`f3_all144_orbits_refuted`, 144 cases), `ConjF3c30.lean` (`f3_c30_all190_orbits_refuted`, 190 cases), `ConjF5.lean` (`f5_c34_orbits_refuted`, 2 cases). No `sorry`, no `native_decide`; every main theorem has `#print axioms` with output `propext`, `Classical.choice`, `Quot.sound`. `ConjU18a`, `ConjF3SL2`, `ConjF3c30` and `ConjF5` import `ConjSL2` (built with `lake build ACResearch.Round32.ConjSL2`).

Reproduction (from the repository root; `sl2sep` built as in §4.4):

```
# F3 (items 1-2): the 6 questions are the first three tokens of the certificate lines
./sl2sep --pmax 61 certificates/round32_conj_sep_f3.txt
./sl2sep --pmax 61 --all --chars certificates/round32_conj_sep_f3.txt      # all characters of w0 etc. (§2.3)
# F3, all 144 orbit representatives (item 3)
sed -nE 's/.*w=([xXyY]+) r=([xXyY]+) t=([xXyY]+).*/\1 \2 \3/p' certificates/round31_family_sep_f3.txt | sort -u > f3_all144.txt
./sl2sep --pmax 61 f3_all144.txt
# U18a (item 4)
grep '^NOSEP' results/round31_bridge2_u18a.txt > nosep.txt; ./sl2sep --pmax 61 nosep.txt
python3 -B experiments/round32_conj_u18a_match.py results/round31_bridge2_u18a.txt certificates/round32_conj_sep_u18a.txt   # 26 candidates
# checks, for each certificate file C
python3 -B experiments/round32_conj_sl2check.py C
echo 'INFILE:="C";; Read("experiments/round32_conj_sl2check.g");' | gap -q -o 2g
# Lean
export PATH=$HOME/.elan/bin:$PATH; cd lean
nice -n 5 lake env lean ACResearch/Round32/ConjF3.lean
lake build ACResearch.Round32.ConjSL2
nice -n 5 lake env lean ACResearch/Round32/ConjU18a.lean
nice -n 5 lake env lean ACResearch/Round32/ConjF3SL2.lean
nice -n 5 lake env lean ACResearch/Round32/ConjF3c30.lean
nice -n 5 lake env lean ACResearch/Round32/ConjF5.lean
# F3 at seeds A3 cap 30 + B3 cap 32 (§2.4); famenum from experiments/round30_bridgelemma_famenum.cpp (38 min), dpstream 6 min
famenum --fam 5,2,xyxyxyxyxYXYXY,1,-1,0,1 --cap 30 --out f3_f0_c30.seeds
famenum --fam 7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3 --cap 32 --out f3_f1_c32.seeds          # as in Round 31 (18 min)
python3 -B experiments/round32_conj_dpstream.py --ref "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1" f3_f0_c30.seeds f3_f1_c32.seeds > c30.txt
grep '^QUESTION' c30.txt > q_c30.txt; ./sl2sep --pmax 61 q_c30.txt
# F5 with B5 cap 34 (A5 cap 28 seeds as in Round 31: famenum --fam 5,2,xyxyxyxyxyxyxYXYXYXYXY,1,-1,0,1 --cap 28)
famenum --fam 11,2,xxxxxyxxxxxyxxxxxyxxxxxyxYXXXX,0,1,1,-5 --cap 34 --out f5_f1_c34.seeds
python3 -B experiments/round32_conj_dpstream.py --ref "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1" f5_f0_c28.seeds f5_f1_c34.seeds
```

## 6. Leads for Round 33

1. **Exact traces in every bridge filter.** Replace the ±trace invariant of `round31_bridge2_fl2.cpp` (`cls`) by the exact trace after normalising W ↦ I (Lemma 1.1), and raise the prime range to p ≤ 61; run `round32_conj_sl2sep` on every surviving first and second half (track `bridge3`'s 823 U₁₈ᵃ candidates, V20b, V22). In this round SL₂(F_p), p ≤ 59, refuted every open Lemma D question it was given (F₃: 190 orbits; U₁₈ᵃ: 25; F₅: 2). The only failures were the Baumslag–Solitar-type calibration cases, already refuted by Britton's lemma, and for those the characteristic-0 diagnostic shows (computed) that SL₂ traces cannot work.
2. **Family length 2 for F₃** (Round 31 lead 2), now that family length 1 is closed at the Round 31 caps: run the family-length-2 test on F₃'s 3,904 non-torus multi-torus partners (seeds A₃ c28 + B₃ c32) with the exact-trace filter, and decide survivors with the separator and its checkers. Family length 1 can be pushed further with `round32_conj_dpstream.py` (B₃ to cap 34, A₃ to cap 32), each new orbit going straight to the separator and the Lean generator; so far every family-length-1 orbit of F₃ (190) and F₅ (2) is refuted by SL(2,p), p ≤ 47.
3. **A decision procedure for SL₂-blind questions.** For questions the diagnostic marks BLIND (all BS-type so far), implement Collins' lemma on the Magnus–Moldavanskii HNN splitting (stable letter of exponent sum 0, base group an amalgam of free groups as in §2.3) together with Britton reduction. A genuine conjugacy (which would eliminate a candidate) is SL₂-blind by definition, so the blind questions are where an elimination can hide; Collins' procedure decides them in both directions, while a conjugator search can only confirm.
