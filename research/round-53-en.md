# Round 53 — track en: the 5,104 decisive family pairs of Cl(9, 0)

**No disproof is claimed.** No candidate is eliminated: every decisive pair (a candidate torus partner whose hidden
reflection would lie outside D) is separated from its family by a PSL(2, p) quotient — the 5,104 of Cl(9, 0), and every
decisive candidate of Cl(9, 2), Cl(9, 4), Cl(10, 0) and of Cl(9, 0) against the other T(2, P) orbits (§3). Finite
searches and quotient separations are bounded computations, not finiteness statements: they say nothing about torus
partners outside the slices tested.

Labels: **Lean** (theorem name), **proved** (argument written here), **computed** (command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**.

## 0. Summary

| # | Result | Label | § |
|---|--------|-------|---|
| 1 | **All 5,104 decisive pairs of Cl(9, 0) are separated** by homomorphisms G_W → PSL(2, p), p ≤ 103 (least separating prime 11 … 103): for each, t ≁ s^{±1} in G_W, so (W, t) ∉ Fam(W, [s]) and none of them gives an element of Ŝ(E(9)) ∖ D. Together with Round 52's 62,971 S₅–S₈ separations, **every Cl(9, 0) candidate (68,655 in all) whose hidden reflection lies outside D is now separated** | computed (`round53_en_pslsep.cpp`; checked by `round53_en_pslcheck.py` (other evaluation convention) and by GAP's own GF(p) arithmetic, 5,673 / 5,673; positive control 0 / 2,120) + Lean (soundness `trace_sep`, `not_conj_of_eval`; ten certificates kernel-checked, `not_conj_1` … `not_conj_10`) | 1 |
| 2 | Of the 580 open pairs with reflection in D, 569 are separated by PSL(2, p) and 5 more by transitive actions of degree 9 (GAP low-index); **6 pairs stay open** (all type F, t ∈ {XXXYxxY, XXXyxxy} = R₃^{∓1}, R ∈ D). If any is a member, it is a reachable torus state outside f₁ / f₀ with frame in D (no elimination) | computed (PSL certificates as in #1; degree-9 certificates checked by `round52_en_permcheck.py`, 8 / 8) | 1.4, 1.5 |
| 3 | Soundness of the trace test: if ρ: F₂ → SL(2, R) sends W to ±1 and t ≡ c s^{±1} c⁻¹ modulo ⟨⟨W⟩⟩, then tr ρ(t) = ± tr ρ(s) | Lean (`ACResearch.Round53.EnPsl.trace_sep`) | 1.1 |
| 4 | The monodromy ψ of every type F frozen relator, explicitly (Euclid basis change + Magnus–Moldavanskii rewriting; rank = deg Δ on every tested word; the homomorphism F₂ → F_r ⋊_ψ ℤ kills W), and a bidirectional twisted-conjugacy search; positive control found, the 10 type F open pairs not joined (decides nothing) | computed (`round53_en_psi.py`) | 2 |
| 5 | Extensions of the family test (same pipeline: PSL(2, p) p ≤ 73, S₅–S₈, PSL(2, p) 79 ≤ p ≤ 139): **Cl(9, 2)** 297,976 candidates, **Cl(9, 0) against every other T(2, P) orbit** (P odd ≤ 45, P ≠ 5, 17) 416,922, **Cl(10, 0)** (E(10)) 74,193: every decisive candidate is separated; final open 16 / 28 / 13 pairs, **all with R ∈ D** (8 / 16 / 7 after degree-9 actions, §1.5). **Cl(9, 4)** (21,503 classes new at c = 4, 775,200 candidates): 775,187 of 775,200 separated (PSL p ≤ 37, S₅–S₇, PSL 41–73, S₈, PSL 79–139), **13 open, all with R ∈ D** (6 after degree-9 actions), same t-words; with §3.1 this covers all 1,073,176 candidates of Cl(9, 4): **no decisive candidate survives** | computed (all certificates re-checked by the line checkers, 0 failures; GAP samples 10,000 / 10,000 for Cl(9, 2), 5,076 / 5,076 for Cl(9, 4)) | 3 |
| 6 | **Why PSL(2, ·) cannot finish:** almost every surviving t is R_k^{∓1} (R_k = x^k y X^{k−1} y ∈ Aut·x^{2k−1}y²; the others are two 19-letter words and one 24-letter word); for W₁ = x⁸yX⁷y³xy³xYXY³ exactly the R_k^{−1} with k ≡ 3, 4 (mod 6) stay open (k = 9: the end state). Trace identity: tr R_k = a²λ + d²λ⁻¹ + bc(λ^{2k−1} + λ^{1−2k}) when x is diagonal; x has PSL-order 3 or 6 in every irreducible PSL(2, p)-image of G_{W₁} found, so tr R_k only sees 2k − 1 mod 12 up to sign — exactly the observed residue classes. x⁶ is **not** central in G_{W₁} (exact normal form in F₂₈ ⋊_ψ ℤ). ⟨x, y \| W₁, R₃⟩ = 1, so no quotient killing t separates | proved (identity) + computed (orders, normal form, GAP) | 1.6 |
| 7 | Refined PSL test (exactly one of t, s ↦ ±I; sound since a conjugate of s^{±1} is ±I iff s is): no PSL(2, p), p ≤ 139, separates any of the 57 survivors of §§3.1–3.3 this way (0 / 57) | computed | 1.5 |

## 1. The decisive pairs

### 1.1 The test

Round 52 (§2.4 of its en report) left 5,684 pairs (W, t) of Cl(9, 0) open after homomorphisms to S₅–S₈: W a frozen
relator (class word) of the closure, s the node partner of its component, t a torus word of length ≤ 48 in Aut·x⁵y²
or Aut·x¹⁷y² with det(ab W, ab t) = ±1 that the closure did not meet. (W, t) ∈ Fam(W, [s]) iff t ~ s^{±1} in
G_W = ⟨x, y | W⟩ (Round 30 Lemma D). For 5,104 of them the hidden reflection R = F·loc(t)·F⁻¹ lies outside D
(Round 52's `candrefl`), so a single member would put R ∈ Ŝ(E(9)) ∖ D (Round 28 Theorem 1.1) and eliminate E(9).

**Lemma 1.1 (Lean `ACResearch.Round53.EnPsl.trace_sep`).** Let R be a commutative ring, ρ: F(α) → SL(2, R) a
homomorphism with ρ(W) = ±1, and suppose t · (c s^e c⁻¹)⁻¹ ∈ ⟨⟨W⟩⟩ for some c and e = ±1. Then tr ρ(t) = ± tr ρ(s).
*Proof.* {±1} is a central, hence normal, subgroup of SL(2, R), so ρ⁻¹({±1}) is a normal subgroup containing W and
therefore ⟨⟨W⟩⟩; thus ρ(t) = ±ρ(c) ρ(s)^e ρ(c)⁻¹, conjugation preserves the trace and tr g⁻¹ = tr g in SL(2, R). ∎

So a pair (A, B) ∈ SL(2, p)² with W(A, B) = ±I and tr t(A, B) ∉ {± tr s(A, B)} **separates** t from s: (W, t) is not
in Fam(W, [s]). `not_conj_of_eval` (Lean) packages this for explicit 2 × 2 matrices over ZMod p.

**Search (`experiments/round53_en_pslsep.cpp`).** For each prime p and each trace triple (x, y, z) ∈ F_p³ one pair
A = [[0, −1], [1, x]], B = [[y − u, b₁₂], [c, u]] with tr B = y, det B = 1, tr AB = z is built (u solves
u² − (y + cx)u + (1 + c² + cz) = 0 for the first c ∈ F_p^* with square discriminant; a triple with no such c is
skipped — then A = ±I is forced or the pair is reducible, and reducible pairs never separate, see the remark below);
it is kept if W(A, B) = ±I, and every still open t of the class is tested. Per class the search stops when all its
candidates are separated. Since every absolutely irreducible SL(2, F̄_p)-character with values in F_p is realised over
F_p (finite fields have trivial Brauer group), one representative per triple loses nothing for the trace test.
*Remark.* A reducible ρ has diagonal part factoring through H₁(G_W) = ℤ, where t and s^{±1} have the same image up to
sign (det ±1 against W forces φ(t) = ±1 = ±φ(s)), so reducible pairs cannot separate; they are harmless (sound) but
useless.

### 1.2 Results (computed)

`pslsep 3,5,7,…,139 < open_in.txt` on the 815 classes carrying the 5,684 open pairs (3 min 48 s):

| | pairs | separated by PSL(2, p) | open |
|---|---|---|---|
| decisive (R ∉ D) | 5,104 | **5,104** | **0** |
| R ∈ D | 580 | 569 | 11 |

Least separating prime of the decisive pairs: 11: 1,214; 13: 872; 17: 881; 19: 316; 23: 406; 29: 377; 31: 296;
37: 167; 41: 161; 43: 157; 47: 76; 53: 49; 59: 3; 61: 27; 67: 38; 71: 32; 73: 27; 79: 3; 89: 1; 103: 1.
By frozen type (Round 52's Brown classes): F 2,251 (6 of them with the torus frozen relator x¹⁷y²), N 2,327, A₊ 257,
A₋ 269 decisive pairs — all separated. (p = 3, 5, 7 never separate first: PSL(2, 5), PSL(2, 7) ≅ PSL(3, 2) act on 6 and
7 points and were covered by S₆, S₇ in Round 52.)

**Checks.**
* Independent line checker `experiments/round53_en_pslcheck.py` (Python; evaluates every word with the transposed
  convention w(A, B) = (rev w)(Aᵀ, Bᵀ)ᵀ, checks p prime, det A = det B = 1, W(A, B) = ±I, tr t ≠ ±tr s):
  **5,673 verified, 0 failed**; a corruption test (67 certificates with one entry changed) is rejected 67 / 67.
* GAP (own script, matrices over GF(p), `DeterminantMat`, `TraceMat`): **5,673 / 5,673** accepted.
* Lean: ten decisive certificates (types F, N, A₊, A₋; p = 13, 17, 29, 31, 31, 31, 31, 43, 89, 103) are
  kernel-checked as statements `¬ ∃ c e, (e = 1 ∨ e = −1) ∧ t·(c s^e c⁻¹)⁻¹ ∈ normalClosure {W}`
  (`not_conj_1` … `not_conj_10`, `decide` on the explicit evaluations, bridged to `FreeGroup.lift` by `evalW_toMat`).
* **Positive control:** the 2,120 end states of Cl(9, 0) (pairs known to lie in their families) under the same program
  with all primes 3 … 43: **0 separated** (certificates/round53_en_pslsep_n9c0_controls.txt.gz).

**Consequence (computed, with Round 52).** Every Cl(9, 0) candidate torus partner of length ≤ 48 in Aut·x⁵y² ∪
Aut·x¹⁷y² whose hidden reflection would lie outside D is outside its family. So inside this slice there is no element of
Ŝ(E(9)) ∖ D, and Round 52's decisive question 1 is answered negatively: **E(9) is not eliminated by any of the 5,104
pairs**. This is a statement about the slice (|t| ≤ 48, two Aut-orbits, the 1,921 classes of Cl(9, 0)), not about
Ŝ(E(9)).

### 1.3 Transport on the slice

Round 52: none of the 68,655 candidates transports into f₁ / f₀ (every end state does). After §1.2, every candidate is
either separated (not in its family) or one of the 11 pairs below. Hence **on this slice every torus state of
Fam(W, [s]) is an end state of Cl(9, 0), and every such state transports into f₁ / f₀ with frame in D — except possibly
the 11 open pairs** (computed); after §1.5 only **six** remain (all type F, t = R₃^{∓1}). This is question 2's
statement restricted to the slice; those six are its only possible counterexamples there.

### 1.4 The 11 open pairs

| W (frozen relator) | type, rank | s | t | R |
|---|---|---|---|---|
| xxxxxxxxyXXXXXXXyyyxyyyxYXYYY | F, 28 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxyxyyyxyyXYYYXYYYXYXXXXXXXXy | N | xyXYYYXYYYXyxyyy | XYXYYXYXYxyyxyxyyxY | (2,−1,3,−2) |
| xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy | F, 26 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyXXXXXXXXyxyyyxyyyxYXYYYXY | F, 30 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY | F, 28 | xyXyyyXyxYYYxYYY | XXXyxxy | (1,−1,0,−1) |
| xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy | F, 24 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyXXXXXXXXYYxyyyxyyyxYXYYYXyy | F, 24 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyXXXXXXXXyyxyyyxyyyxYXYYYXYY | F, 32 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxyXXXXXXXYYXYYYXYxyxyXyxyyyxyy | F, 20 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY | F, 30 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |
| xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy | F, 23 | xyXYYYXYYYXyxyyy | XXXYxxY | (1,−1,0,−1) |

All have R ∈ D (rerun of Round 52's `candrefl`), so a member would not eliminate E(9). Observations (proved, by
inspection): s is W_E itself, and t = XXXYxxY is a rotation of (x³yX²y)⁻¹ = R₃⁻¹, the n = 3 member of the E(n) relator family
x^n y X^{n−1} y (E(3) is the case 5 | 2n − 1 excluded by Theorem E). For the first W, W = x⁸yX⁷·S′·Xyx with S′ a
rotation of W_E⁻¹, so W is cyclically a product of a conjugate of R₉ = x⁹yX⁸y and a conjugate of W_E⁻¹, and R₉ ~ W_E in
G_W; the question is whether R₃⁻¹ = t is also conjugate to W_E there. Tests (all negative, deciding nothing): PSL(2, p)
for every prime p ≤ 139 (the number of homomorphisms grows like p, so these groups have many PSL(2, p) images, yet traces
of t and s agree up to sign in all of them — evidence that tr t = ± tr s on the whole SL(2, ℂ)-character variety); the
guarded engine's undirected frozen connect search at cap 56 with 3·10⁶ states (first pair, not joined); the twisted
search of §2 (not joined); GAP coset enumeration of ⟨x, y | W, t⟩ (stopped at 2 GB without result).
Transitive actions of degree ≤ 9 separate five of the eleven (§1.5); the other six are **open**.

### 1.5 Transitive actions of degree ≤ 9, and the refined PSL test

*Degree ≤ 9 (computed).* For the 16 open R ∈ D pairs of Cl(9, 2) (§3.1; they contain the 11 above) GAP's
`LowIndexSubgroupsFpGroup(G_W, 9)` lists all subgroups of index ≤ 9, and `FactorCosetAction` gives the transitive
action on the cosets (a transitive subgroup of S_d, d ≤ 9 — the group used is that image, given by the two permutations
in the certificate). If the cycle types of t and s differ, t ≁ s^{±1} (s and s⁻¹ have the same cycle type). Script:
`python3 experiments/round53_en_mklowidx.py PAIRS 1 9 li.g; gap -q -o 2g li.g < /dev/null` (37 s for 16 pairs).
**8 of the 16 are separated** (all in degree 9), among them five of the eleven Cl(9, 0) pairs (rows 2, 4, 7, 8, 9 of the
table: the type N pair and the type F pairs of ranks 30, 24, 32, 20). Certificates:
`certificates/round53_en_lowindex9_inD.txt` (permutations of {0, …, 8}, 0-based images of x and y), re-verified by
Round 52's independent checker `python3 experiments/round52_en_permcheck.py certificates/round53_en_lowindex9_inD.txt`:
8 verified, 0 failed. Degree 10 and 12 runs (`LowIndexSubgroupsFpGroup(G, 10)`) took > 3 min per group and were stopped.

The same test on the other 54 survivors (§§3.2–3.4: 28 + 13 + 13, all R ∈ D; `LowIndexSubgroupsFpGroup(G_W, 9)`,
2 min) separates **25 more** — 12 of the other-T(2, P) pairs, 6 of Cl(10, 0), 7 of Cl(9, 4) — certificates
`certificates/round53_en_lowindex9_rest.txt`, `round52_en_permcheck.py`: 25 verified, 0 failed. Still open after all
tests: Cl(9, 2) 8 (6 of them in Cl(9, 0)), other T(2, P) 16 (all six R_k^{−1} of W₁, k ∈ {4, 10, 15, 16, 21, 22}, among
them), Cl(10, 0) 7, Cl(9, 4) 6 — every one with R ∈ D (list in `results/round53_en_summary.txt`).

Still open in Cl(9, 0) (all type F, all with R = (1, −1, 0, −1) ∈ D): rows 1, 3, 5, 6, 10, 11 of the table, i.e.
W ∈ {xxxxxxxxyXXXXXXXyyyxyyyxYXYYY (rank 28), xxxxxxxxxyXXXXXXXXYxyyyxyyyxYXYYYXy (26), xxxxxxxxxyxYYYxYYYxyXyyyXYXXXXXXXXY (28),
xxxxxxxxxyxyyyxyyyxYXYYYXYXXXXXXXXy (24), xxxxxxxxxyXXXXXXXXyyXYYYXYxyyyxyyyxYY (30), xxxxxxxxxyXXXXXXXXYYXYYYXYxyyyxyyyxyy (23)}
with t = XXXYxxY, a rotation of R₃^{−1} (for the third W, with the mirrored s, t = XXXyxxy, the mirror y ↦ Y of it).

*Refined PSL test (computed).* In PSL(2, p) a conjugate of s^{±1} is ±I iff s is; so a representation with W ↦ ±I in which
exactly one of t, s goes to ±I also separates, even when the traces agree. `round53_en_pslsep.cpp` now writes such lines as
`t pslc p A B`, and `round53_en_pslcheck.py` checks them (W(A, B) = ±I and exactly one of t(A, B), s(A, B) is ±I). Run on
all 57 pairs left open by §§3.1–3.3 with every prime 3 … 139: **0 of 57 separated** (`certificates/round53_en_pslc_open.txt`, 8 min 55 s). Consistent with §1.6.6: for t = R₃^{−1} no
representation can kill t, and in none of the representations does exactly one of the two become central.

### 1.6 Why PSL(2, ·) is blind to the stubborn pairs

Let W₁ = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY (row 1), s = W_E, and R_k = x^k y X^{k−1} y.

1. *(proved)* R_k = x^{2k−1} y_k² with y_k = X^{k−1} y (substitute y = x^{k−1} y_k), so R_k ∈ Aut·x^{2k−1}y²: R₃ lies in the
   T(2, 5) orbit, R₉ in the T(2, 17) orbit (the E(9) relator), R₄ in T(2, 7), etc. R₉ ~ W_E in G_{W₁} (§1.4).
2. *(computed)* The candidates R_k^{−1} of W₁ in the runs of §1.2 and §3.2 (k = 2, …, 23): **open exactly for
   k ∈ {3, 4, 10, 15, 16, 21, 22}, i.e. k ≡ 3, 4 (mod 6)** (k = 9 is the end state); all others (k = 2, 5, 6, 7, 8, 11, 12,
   13, 14, 17, 18, 19, 20, 23) are separated already by PSL(2, 11).
3. *(proved)* If x ↦ A = diag(λ, λ⁻¹) (over F̄_p) and y ↦ B = [[a, b], [c, d]], then A^k B A^{1−k} =
   [[aλ, bλ^{2k−1}], [cλ^{1−2k}, dλ⁻¹]], hence **tr R_k(A, B) = a²λ + d²λ⁻¹ + bc (λ^{2k−1} + λ^{1−2k})**. If A has PSL-order
   dividing 6 (λ¹² = 1), tr R_k depends only on 2k − 1 mod 12 up to sign of the exponent: tr R_k = tr R_{k′} whenever
   k′ ≡ k or k′ ≡ 1 − k (mod 6). With k′ = 9 this is k ≡ 3, 4 (mod 6) — exactly item 2. For reducible images tr R_k only
   depends on the abelianisation, the same for all k.
4. *(computed, `python3 experiments/round53_en_xorder.py W₁ 11,13,19`; also p = 29)* In every absolutely irreducible
   representation G_{W₁} → PSL(2, p) produced by the trace-triple enumeration, x has order 3 or 6. *(conjectured)* This
   holds on the whole irreducible SL(2)-character variety of G_{W₁}; then no PSL(2, q), for any q, separates R_k^{−1}
   (k ≡ 3, 4 mod 6) from W_E^{−1}: the open pairs are a structural blind spot of the trace test, not a search limit.
5. *(computed, `python3 experiments/round53_en_nf.py W₁`)* x⁶ is **not** central in G_{W₁}: in the exact normal form of
   G_{W₁} = F₂₈ ⋊_ψ ℤ (Magnus–Moldavanskii; the normal form solves the word problem, and W₁ and its conjugates reduce to
   the identity as a check) [x⁶, y] is a non-trivial reduced word of length 22. Since R_{k+6} = x^k (x⁶yx⁻⁶) X^{k−1} y
   equals R_k iff x⁶yx⁻⁶ = y, **R_{k+6} ≠ R_k in G_{W₁}**: the blindness comes from the character variety, not from a
   relation (conjugacy of R_{k+6} and R_k is not excluded by this).
6. *(computed + proved)* ⟨x, y | W₁, R₃⟩ is the trivial group: since R₃ = x⁵y₃², x⁵ is central in ⟨x, y | R₃⟩; GAP's
   coset enumeration shows ⟨x, y | W₁, R₃, x⁵, (X²y)²⟩ = 1 (`gap -q experiments/round53_en_quot.g < /dev/null`), so
   ⟨W₁, R₃⟩ is a cyclic central extension of 1, and it is perfect (exponent matrix of (W₁, R₃) has det 1; GAP: no abelian invariants), hence trivial. So **(W₁, R₃) is itself a
   balanced presentation of the trivial group** (length 36), and no quotient of G_{W₁} in which t dies can separate this
   pair: a separating quotient has to keep both s and t non-trivial. (For R₄ = x⁷y₄² the analogous enumeration ran out
   of memory, and ⟨x, y | W₁, R₄, x⁷, (X³y)²⟩ has no proper subgroup of index ≤ 12 (GAP `LowIndexSubgroupsFpGroup`,
   same script): whether ⟨x, y | W₁, R₄⟩ = 1 is open — if it is non-trivial, R₄^{−1} is **not** a member, since
   ⟨x, y | W₁, W_E⟩ = 1.)
7. The same three t-words (XXXYxxY, XXXyxxy, XYXYYXYXYxyyxyxyyxY) are the only survivors in Cl(10, 0) (§3.3), where the
   torus relator is R₁₀ (2·10 − 1 = 19 ≡ −5 mod 12, again in the residue class of R₃: 2·3 − 1 = 5).

## 2. Type F: the monodromy ψ and twisted conjugacy

`experiments/round53_en_psi.py` implements the first step of the exact test of Round 52 §2.3.

1. *Basis change (proved).* φ(x) = e_y(W), φ(y) = −e_x(W) with gcd 1; Euclid by elementary Nielsen moves gives a basis
   (u, v) of F(x, y) with φ(u) = 1, φ(v) = 0, and x, y as words in u, v.
2. *Rewriting (Magnus–Moldavanskii; external: D. I. Moldavanskii, 1967; Brown 1987).* R = W(u, v) cyclically reduced has
   u-exponent sum 0; each v^{±1} at u-height h becomes v_h^{±1}. If the least index m and the largest index M each occur
   once in R₀, then ker φ = F(v_m, …, v_{M−1}) (rank r = M − m) and ψ(k) = u k u⁻¹ is v_i ↦ v_{i+1} (i < M − 1),
   v_{M−1} ↦ v_M = (R₀ solved for v_M). Every v_h outside the window is expanded recursively from R₀ and its shifts.
3. *Checks (computed).* On the 10 type F open pairs and on the positive controls: the Moldavanskii condition holds in the
   (u, v) basis (as Brown's criterion predicts for type F; it fails for the type N word), the rank M − m equals Round 52's
   rank = deg Δ on every word (28, 26, 30, 28, 24, 24, 32, 20, 30, 23), and the homomorphism ρ: F(x, y) → F_r ⋊_ψ ℤ,
   computed letter by letter, sends W to the identity (so ρ is the isomorphism G_W ≅ F_r ⋊_ψ ℤ).
4. *Twisted conjugacy.* For g with φ(g) = 1, k(g) = g u⁻¹ ∈ F_r; g ~ g′ in G_W iff k(g′) = w⁻¹ k(g) ψ(w) for some
   w ∈ F_r (Round 52 §2.3). The search is a bidirectional breadth-first search over single-letter twisted conjugations
   k ↦ a⁻¹ k ψ(a) under a length cap. Positive control: for W = xxxxxxxxyXXXXXXXyyyxyyyxYXYYY the known end state
   t = XYYYXYYYXyxyyyxy is joined to s (|k_s| = 7, |k_t| = 5) in 0.6 s. The 10 type F open pairs: not joined at cap 30
   with 4·10⁵ states each (k_t has 10 … 4,648 letters; the words grow fast because ψ is expanding — the cost of a fixed
   window). Not finding a join decides nothing.
5. *What is missing for an exact test (open).* A decision procedure (Bogopolski–Martino–Maslakova–Ventura 2006, via
   relative train tracks, or a bounded-conjugator theorem for these hyperbolic-looking mapping tori). The explicit ψ is the
   input it needs; it is now available for every type F class (1,455 frozen relators of Cl(9, 0)).

## 3. Extensions of the family test

Same pipeline everywhere (computed): candidates from `experiments/round52_en_famcand.py SIG ORBITS TAG` (torus words of
the given Aut-orbits up to the length cap with det(ab W, ab t) = ±1 that are not end states of the class); stage 1
`pslsep` with all primes 3 … 73; stage 2 Round 52's `permsep` with S₅–S₈ on what is left; stage 3 `pslsep` with the primes
79 … 139; hidden reflections of the survivors by Round 52's `candrefl` (`experiments/round53_en_mkrefl.py` builds its
input from the signature's coset frames); tallies by `experiments/round53_en_tally.py`. Every certificate file below
passes `round53_en_pslcheck.py` / `round52_en_permcheck.py` with 0 failures.

| slice | classes | candidates | PSL p ≤ 73 | S₅–S₈ | PSL 79–139 | final open | decisive open |
|---|---|---|---|---|---|---|---|
| Cl(9, 2), Aut·x⁵y² ∪ Aut·x¹⁷y², ≤ 48 | 8,047 | 297,976 | 297,734 (open 242, decisive 203) | 205 (open 37, decisive 20) | 21 | **16** (all R ∈ D) | **0** |
| Cl(9, 0), Aut·x^P y², P odd ≤ 45, P ≠ 5, 17, ≤ 48 | 1,921 | 416,922 | 416,724 (open 198, decisive 112) | 155 (open 43, decisive 3) | 15 | **28** (all R ∈ D) | **0** |
| Cl(10, 0), Aut·x⁵y² ∪ Aut·x¹⁹y², ≤ 50 | 1,921 | 74,193 | 74,128 (open 65, decisive 43) | 50 (open 15, decisive 1) | 2 | **13** (all R ∈ D) | **0** |
| Cl(9, 4), new classes only, as Cl(9, 2) | 21,503 | 775,200 | 754,964 (p ≤ 37; open 20,236) → S₅–S₇ 10,817 → PSL 41–73 9,192 (open 227: decisive 180) | S₈ 138 (open 89: decisive 63) | 76 | **13** (all R ∈ D) | **0** |

### 3.1 Cl(9, 2)

Signature of the en48 rerun r18_n9_undd2_b3dbc9b1 (8,047 classes, one component each). Certificates:
`certificates/round53_en_pslsep_n9c2.txt.gz`, `round53_en_permsep_n9c2.txt.gz`, `round53_en_pslsep_n9c2_p139.txt.gz`
(297,755 PSL lines and 205 permutation lines verified, 0 failed). Second check: GAP on 10,000 random PSL certificates,
10,000 / 10,000 accepted. The 16 survivors (P = 5, all R ∈ D) are the 11 of §1.4 and five more (t ∈ {XXXYxxY,
XYXYYXYXYxyyxyxyyxY, XYxYxYYxYxYXyyXyXyy}); §1.5 separates eight of the sixteen in degree 9.

### 3.2 Cl(9, 0) against the other torus orbits

`round52_en_torusorbit.py 48 3 7 9 … 45` (5,626 cyclic words: 2,618 for P = 3, 494 for P = 7, …). Certificates
`certificates/round53_en_pslsep_n9c0P.txt.gz`, `round53_en_permsep_n9c0P.txt.gz`, `round53_en_pslsep_n9c0P_p139.txt.gz`
(416,724 + 155 + 15 verified). The 28 survivors are all R ∈ D, and all but two are R_k^{−1} words
(P = 2k − 1 ∈ {7, 19, 27, 29, 31, 39, 41, 43}); for W₁ exactly k ∈ {4, 10, 15, 16, 21, 22} (§1.6), for
xxxxxxxxxxyXXXXXXXXXYYYXYxyyyxyyy and two others k ∈ {14, 20}; the other two are XYYYXYYYXYYYXyxyyyxyyyxy (P = 7).
So in this slice too **no decisive pair survives**; Ŝ(E(9)) ∖ D gets no element from the other torus knots either.

### 3.3 Cl(10, 0)

Signature r24_n10_und_b066da8d (1,921 classes); orbits Aut·x⁵y² and Aut·x¹⁹y² (= the T(2, 19) orbit of R₁₀) up to
length 50. Certificates `certificates/round53_en_pslsep_n10c0.txt.gz`, `round53_en_permsep_n10c0.txt.gz`,
`round53_en_pslsep_n10c0_p139.txt.gz` (74,128 + 50 + 2 verified). Survivors: 13, all R ∈ D, t ∈ {XXXYxxY, XXXyxxy,
XYXYYXYXYxyyxyxyyxY} — the same words as for n = 9.

### 3.4 Cl(9, 4)

Signature r20_n9_undd4_b3dbc9b1: 29,550 classes, 1,073,176 candidates; 8,047 classes are the classes of Cl(9, 2), with the same
candidate lists (297,976), and are covered by §3.1. The 21,503 new classes carry 775,200 candidates. Stages (computed; `fam/stage2b.sh` in the scratch directory: S₅–S₇, then PSL 41–73, then S₈,
then PSL 79–139 on what is left): 775,200 → 20,236 open after PSL(2, p), p ≤ 37 → 9,419 after S₅–S₇ → 227 after
PSL 41–73 (180 decisive, 47 R ∈ D) → 89 after S₈ (63 decisive) → **13 after PSL 79–139, all R ∈ D (P = 5)**, with
t ∈ {XXXYxxY, XXXyxxy, XYXYYXYXYxyyxyxyyxY, XYxYxYYxYxYXyyXyXyy}. Certificates: `certificates/round53_en_pslsep_n9c4.txt.gz`,
`round53_en_permsep_n9c4_s567.txt.gz`, `round53_en_pslsep_n9c4_p73.txt.gz`, `round53_en_permsep_n9c4_s8.txt.gz`,
`round53_en_pslsep_n9c4_p139.txt.gz`: 754,964 + 9,192 + 76 PSL lines and 10,817 + 138 permutation lines verified, 0 failed
(18 s); GAP second check of 5,000 random PSL certificates plus all 76 with p ≥ 79: 5,076 / 5,076 accepted.
**So every decisive candidate of Cl(9, 4) (|t| ≤ 48, Aut·x⁵y² ∪ Aut·x¹⁷y²) is separated as well.**

### 3.5 Question 3 (c ≥ 4): only a count

No symbolic closure at c ≥ 4 was attempted this round. From the existing Round 48 rerun signatures (`grep -c '^C '`):
|Cl(n, 0)| = 1,921 for n = 8, …, 17 and |Cl(n, 2)| = 8,047 for n = 9, …, 16 (constant), while
|Cl(n, 4)| = 29,550, 30,716, 31,854, 34,130, 35,268 for n = 9, 10, 11, 13, 14 — **exactly affine with slope 1,138 from
n = 10 on** (30,716 + 1,138 (n − 10); n = 9 is 28 below the line) (computed). *Conjectured:* |Cl(12, 4)| = 32,992,
|Cl(15, 4)| = 36,406; the 1,138 classes added per step are the growing profile families whose symbolic description is
question 3.

## 4. Lean

`lean/ACResearch/Round53/EnPsl.lean` (`lake env lean ACResearch/Round53/EnPsl.lean`, ≈ 20 s after Mathlib is loaded;
no `sorry`, no `native_decide`; axioms: propext, Classical.choice, Quot.sound for every theorem).

| theorem | statement |
|---|---|
| `pm`, `mem_pm`, `pm_normal` | {±1} ⊂ SL(2, R) as a normal subgroup |
| `trace_inv`, `trace_conj` | tr g⁻¹ = tr g, tr (c g c⁻¹) = tr g in SL(2, R) |
| `trace_sep` | Lemma 1.1 (soundness of the PSL(2, ·) test), any commutative ring, any free group |
| `Q.toMat_mul`, `Q.adj_toMat`, `Q.inv_toMat`, `evalW_toMat` | explicit 4-tuple evaluation over ZMod p = `FreeGroup.lift` into SL(2, ZMod p) |
| `not_conj_of_eval` | det A = det B = 1, W(A, B) = ±1, tr t ≠ ±tr s ⇒ t ≁ s^{±1} in ⟨x, y \| W⟩ |
| `not_conj_1` … `not_conj_10` | ten decisive pairs of Cl(9, 0), kernel-checked (`decide`) |

## 5. Files and reproduction

Experiments (`experiments/`): `round53_en_pslsep.cpp` (PSL(2, p) search; `g++ -O2 -std=c++17 -o pslsep …`;
`pslsep p1,p2,… < 'W s t1 t2 …' lines`), `round53_en_pslcheck.py` (independent line checker, transposed evaluation;
`psl` and `pslc` lines), `round53_en_psi.py` (basis change, Moldavanskii rewriting, ψ, twisted search),
`round53_en_nf.py` (exact normal form / word problem in type F groups G_W = F_r ⋊_ψ ℤ), `round53_en_xorder.py`
(PSL-orders of x, y in all trace-triple representations), `round53_en_mklowidx.py` (GAP low-index script generator),
`round53_en_mkrefl.py` (candrefl input from open lines + signature frames), `round53_en_tally.py` (stage tallies),
`round53_en_quot.g` (GAP: ⟨W₁, R₃⟩ = 1, low-index of the torus quotients for k = 3, 4).
Round 52 tools used unchanged: `round52_en_famcand.py`, `round52_en_torusorbit.py`, `round52_en_permsep.cpp`,
`round52_en_permcheck.py`, `round52_en_candrefl.cpp`.

Certificates (`certificates/`, gzipped text, one header line each, all verified with 0 failures):
`round53_en_pslsep_n9c0.txt.gz` (§1: 5,673 PSL lines + 11 OPEN), `round53_en_pslsep_n9c0_controls.txt.gz` (positive
control, 2,120 end states, all OPEN), `round53_en_lowindex9_inD.txt` and `round53_en_lowindex9_rest.txt` (§1.5, 8 + 25 degree-9 actions),
`round53_en_{pslsep,permsep,pslsep_…_p139}_n9c2…` (§3.1), `…_n9c0P…` (§3.2), `…_n10c0…` (§3.3), `…_n9c4…` (§3.4),
`round53_en_pslc_open.txt` (§1.5, refined test on the 57 survivors).

Results: `results/round53_en_summary.txt` (all tallies, the survivor lists with their reflections, the commands).
Lean: `lean/ACResearch/Round53/EnPsl.lean`; `#print axioms` output in `results/round53_en_lean_axioms.txt`.

Reproduce §1.2: `pslsep $(python3 -c "print(','.join(str(p) for p in range(3,140) if all(p%q for q in range(2,p))))")
< open_in.txt > out; python3 experiments/round53_en_pslcheck.py out` where `open_in.txt` is the OPEN part of Round 52's
`certificates/round52_en_permsep_n9c0_s8.txt.gz` (one line `W s t1 t2 …` per class).

## 6. Leads for Round 54

1. **Decide the six Cl(9, 0) survivors (and the 16 / 28 / 13 of §3) with tools that are not SL(2):** transitive actions of
   degree 10–14 (dedicated C++ low-index for one group at a time, GAP was > 3 min per group at degree 10), SL(3, p) /
   SU(3, p) representations (if, as conjectured in §1.6.4, x has PSL-order 3 or 6 on the whole irreducible SL(2)-character
   variety of G_{W₁}, then no SL(2, q) can separate R_k from R_{k+6}), and an exact twisted-conjugacy test in F_r ⋊_ψ ℤ (BMMV; ψ and the normal form are in
   `round53_en_psi.py` / `round53_en_nf.py`). Cheapest decisive sub-question: is ⟨x, y | W₁, R₄⟩ trivial? If not,
   (W₁, R₄^{−1}) is not a member. Conversely (W₁, R₃) is a balanced presentation of the trivial group (§1.6): an
   unrestricted AC search (W₁, R₃) ↔ E(9) (not only the frozen connect search of §1.4, cap 56) would show that it is a
   reachable torus state (question 2) even if it is not a family member.
2. **Prove the character-variety statement of §1.6.4** (x has PSL-order 3 or 6 on every irreducible SL(2)-character of
   G_{W₁}): with the trace identity it explains all survivors as one phenomenon, and it is a finite computation in
   ℚ[tr x, tr y, tr xy] (resultant / Gröbner basis of the trace equations of W₁).
3. **Push the family test to Cl(9, 6), Cl(10, 2), Cl(10, 4) and |t| ≤ 56**, and look for a *uniform* reason why every
   decisive candidate dies in a small PSL(2, p) or S_d (least separating primes ≤ 103 for all 5,104; for Cl(9, 2) and the
   other T(2, P) orbits the same): a proof that R ∉ D forces a PSL(2)-trace mismatch would settle question 1 for all
   torus partners at once.
