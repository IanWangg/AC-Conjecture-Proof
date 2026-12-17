# Round 55, track en: level-3 quotients by Fox calculus (the SL(2)-blind relator, the R ∈ D pairs), a second SL(2)-blind relator, Ḡ_{W₁}, and the Cl(9, 6) slice

No disproof is claimed. No family member with a hidden reflection outside D was found: every decisive candidate tested in
this round is separated from its node partner, and so are both open Cl(10, 0) pairs and most R ∈ D pairs (level-3
quotients, §1.6). **Question 3 is answered negatively**: R₃⁻¹ is not conjugate to s^{±1} in Ḡ_{W₁} (a level-3 quotient over
PSL(2, 11) with ℓ = 5, certificate checked by an independent program; §3). Labels are used as in earlier rounds: **Lean** (theorem name, kernel-checked,
no `sorry`, no `native_decide`), **proved** (argument written out here), **computed** (reproduction command plus an
independent second check), **heuristic**, **open**.

Notation as in Rounds 52–54. W* = x¹⁰yX⁹yxy³xy³xYXY³XY (Cl(10, 0), Round 54 §4.1a) with node partner s = W_E = xyXY³XY³Xyxy³;
W₁ = x⁸yX⁷y³xy³xYXY³; R_k = x^k y X^{k−1} y; ν: x ↦ x⁻¹, y ↦ y⁻¹; Ḡ_W = ⟨x, y | W, νW⟩. A candidate is **decisive** if its
hidden reflection R = F·loc(t)·F⁻¹ lies outside D (Round 52 §2.4); a decisive candidate with t ~ s^{±1} in G_W would
eliminate E(9)/E(10).

## Summary

| # | Result | Label | § |
|---|---|---|---|
| 1 | **W*: every transitive action of degree ≤ 10 and every epimorphism onto 22 simple groups (A₅–A₁₀, PSL(2, q) for q ≤ 32, PSL(3, 3), PSL(3, 4), PSU(3, 3), M₁₁, M₁₂) computed.** The separating images are A₇ (two actions), A₈, **AΓL(1, 8) = 2³:7:3** (two actions; order 168, solvable of derived length 3, GAP `IdGroup` [168, 43]; Round 54 §4.1a called these images PSL(2, 7), which is wrong), PSU(3, 3) (one epimorphism) and M₁₂ (two). **No single one of these 8 maps separates all 23 decisive candidates** (best: M₁₂, 21 of 23); every decisive candidate is separated by at least 3 of them; the R ∈ D candidate XXXYxxY by none | computed (GAP `LowIndexSubgroupsFpGroup`, `GQuotients`, `IsConjugate`) + **Lean** for the AΓL(1, 8) separations of #18, #20 and the A₇ separation of #11 | 1.2 |
| 2 | **Metabelian quotients are blind, the first obstruction sits at derived length 3.** For a one-relator group with H₁ = ℤ every element of exponent sum ±1 is conjugate to s^{±1} in G/G'' (Δ(1) = ±1); for W* the level-3 quotients Q = G/K'K^ℓ over the two C₇:C₃ bases detect a single obstruction: ℓ = 2 (|Q| = 336) separates 11 resp. 9 candidates, **ℓ = 7 separates 22 of the 23 decisive candidates, all but #11 = XXYXXYXYXXYXXYxyxyxxyxxyxyxY**; the obstruction is all-or-nothing over the 48 (resp. 30) normal subgroups N ⊂ A: every quotient P/N separates exactly these 22 or none, and the **smallest separating quotient has order 1029 = 3·7³, ((C₇ × C₇):C₇):C₃** | proved (blindness) / computed (GAP, two bases) | 1.3 |
| 3 | **One 7-dimensional representation over F₄₃ of that group of order 1029 separates the same 22 decisive candidates by traces** (tr t ∉ {tr s, tr s⁻¹}); in it the R ∈ D candidate XXXYxxY has the trace of s⁻¹ and #11 the trace of s. With #11 (A₇, Lean) **every decisive candidate of the SL(2)-blind relator W* has a line-checkable separation** | computed (GAP search; independent checker `round55_en_matcheck.py` 22 verified / 0 failed; negative tests rejected) | 1.3 |
| 3a | **Why the R ∈ D candidates survived so far.** W* = R₁₀·(rotation of s⁻¹), so XXXYxxY ~ s⁻¹ in every quotient of G_{W*} in which x⁷ or x¹² is central; in all 8 separating images and in the F₄₃-representation x has order 6 or 7. The same "central power" identity (searched by `round55_en_xcentral.py`) explains 22 of Round 54's 61 R ∈ D survivors (x⁷ / x¹²) and, for Question 3, gives x⁶ / x¹¹; in a sample of 1,500 open pairs of segment 0 it matched 4 pairs, all R ∈ D, and no decisive pair | proved (identities) / computed (search) / heuristic (the general picture) | 1.5 |
| 3b | **Level-3 quotients by Fox calculus separate the R ∈ D pairs.** For any finite base M of G and prime ℓ, t ~ s^{±1} in Q = G/K'K^ℓ is decided by linear algebra over F_ℓ[M] (Magnus embedding mod ℓ; criterion proved), with certificates = a few linear functionals, checked by an independent program. **Both open Cl(10, 0) pairs are separated**: (W*, XXXYxxY) together with (W*, #11) by one quotient over AΓL(1, 8) with ℓ = 7 (that quotient separates all 24 candidates of W*), and (x¹⁰yX⁹y²xy³xy³xYXY³XY², XXXYxxY) over PSL(2, 7) with ℓ = 3; **6 of the 7 R ∈ D pairs left open in Cl(9, 6) segments 0–2** are separated (bases 2³:7, S₅, PSL(2, 7), AGL(3, 2); ℓ = 2, 3), and 6 of 8 in segment 3 | proved (criterion) / computed (certificate files `certificates/round55_en_fox3cert_*`, `round55_en_fox3check.py` all "failed 0"; three cases also by GAP coset enumeration) | 1.6, 2 |
| 4 | **A second SL(2)-blind relator.** Among all 213,513 class words of Cl(9, 6) ∪ Cl(10, 6), exactly two have no absolutely irreducible SL(2, F_p)-point (W = ±I) for every prime 7 ≤ p ≤ 103: W* and **W₂* = x⁸yxYXy³Xy³XY³X⁸YxYxyXyXyXy** (Cl(9, 4) ⊂ Cl(9, 6); node partner x⁹YX⁸Y). All 15 candidates of W₂* (12 decisive) are separated (S₆, degree 8) | computed (own counter, validated on W*, W₁ and a Cl(10, 0) control; Singular over ℚ confirms W* empty, inconclusive for W₂* within 25 min) + **Lean** for two W₂* separations | 1.4 |
| 5 | **The Cl(9, 6) slice is finished** (segments 0–3 of Round 54's segmentation, 2,676,510 candidates): **every decisive candidate separated** (62,538 decisive pairs survived PSL(2, p ≤ 37); all fell to S₅–S₈ or PSL(2, p ≤ 107)); 15 R ∈ D pairs left by the five stages, 12 of them separated at level 3, 3 open | computed (`round53_en_pslcheck.py` 2,638,122 / 0, `round52_en_permcheck.py` 38,373 / 0; level-3 certificates, checker all valid) | 2 |
| 5a | **51 of Round 54's 61 R ∈ D survivors (Cl(10, 2), Cl(10, 4)) separated at level 3** (bases of order ≤ 1344, ℓ ≤ 13), 10 open | computed (`round55_en_fox3cert_s61.txt.gz` 49 certificates / 343 blocks and `round55_en_fox3cert_pass2.txt.gz`; checker all valid) | 2 |
| 6 | **Question 3 answered: R₃⁻¹ is not conjugate to s^{±1} in Ḡ_{W₁}**, and neither are R₄⁻¹, R₁₀⁻¹, R₁₅⁻¹, R₁₆⁻¹, R₂₁⁻¹: a level-3 quotient of order 660·5¹¹ over an epimorphism Ḡ_{W₁} → PSL(2, 11) separates them (R₂₂⁻¹ is not separated by it). Consequently x⁶ and x¹¹ are not central in Ḡ_{W₁} (Proposition C). Also proved: K̄ = ker(Ḡ_{W₁} → ℤ) is perfect (Bezout identity of the two Alexander polynomials), so every solvable quotient of Ḡ_{W₁} is cyclic, and Ḡ_{W₁} = ⟨x, y | W₁, [W_E, x⁻⁷y³]⟩. All earlier finite quotients (A₅, S₅, PSL(2, q), SL(3, 3), SL(3, 5)) and level-3 quotients over A₅, S₅ fail to separate | computed (certificate `round55_en_fox3cert_w1bar_psl211.txt`, independent checker 72 verified / 0 failed, negative tests rejected; GAP's 5-rank of K_ab = 11 = Fox dim A) + proved (criterion; consequences) + **Lean** (polynomial and free-group identities) | 3 |
| 7 | Lean: `ACResearch/Round55/EnSolv.lean` — `not_conjAff_1`, `not_conjAff_2` (W*, AΓL(1, 8)), `not_conjA7_11` (W*, #11 in A₇), `not_conjW2_1`, `not_conjW2_2` (W₂*), `bezout_W1`, `foxY_W1`, `foxY_nuW1`, `propE_identity`; axioms: `bezout_W1` none, the others [propext, Classical.choice, Quot.sound] | Lean | 4 |

## 1. Question 1: a uniform separation without SL(2)

### 1.1 The family of (W*, s)

The 24 candidates of (W*, s) (Round 54 §4.1a; list in `results/round55_en_summary.txt`, numbered #1–#24 in the order of
Round 54's file) are #1 = XXXYxxY with R ∈ D and 23 decisive candidates #2–#24. G_{W*} has no irreducible
SL(2, ℂ)-representation (Round 54, recomputed here with Singular: both J_{+1} and J_{−1} are the unit ideal), so no
SL(2)-trace separates anything.

### 1.2 All small images (computed)

`round55_en_lowidx.py` (GAP `LowIndexSubgroupsFpGroup(G, 10)`, 19 subgroups) gives the transitive actions of degree ≤ 10
and their images: C₂, C₃, C₄, C₅, C₆, C₇, C₈, C₉, C₁₀, C₅:C₄ (degrees 5, 10), C₇:C₃ (two actions), A₇ (two), A₈ and
two actions of degree 8 with image of order 168. Those two images are `TransitiveGroup(8, 36)` = 2³:(7:3) = AΓL(1, 8),
`IdGroup` [168, 43], solvable of derived length 3 — not PSL(2, 7) = [168, 42] as written in Round 54 §4.1a. Separation
strings over #1–#24 ('C' = cycle types of t and s differ, '-' = not separated):

| map | order | separated | string |
|---|---|---|---|
| A₇ #1 (deg 7) | 2520 | 4 | `------C-------C------CC-` |
| A₇ #2 (deg 7) | 2520 | 17 | `-CCCCC-CCCCCCC--C-C-CCC-` |
| A₈ (deg 8) | 20160 | 15 | `-CCCCC-C-C--CC--C-C-CCCC` |
| AΓL(1, 8) #1 (deg 8) | 168 | 11 | `-C-C---CC---C-CC-C--CCC-` |
| AΓL(1, 8) #2 (deg 8) | 168 | 9 | `--C-CCC--C-C-C-----C---C` |
| PSU(3, 3) (deg 91) | 6048 | 18 | `-CC--CCCCCCCCCCCC-C-C-CC` |
| M₁₂ #1 (deg 12) | 95040 | 21 | `-CCCCCCC-CCC-CCCCCCCCCCC` |
| M₁₂ #2 (deg 12) | 95040 | 20 | `-CCCCCCCC-C-CCCCCCCC-CCC` |

`round55_en_gqall.g` (`GQuotients` up to Aut(H)) finds no epimorphism onto A₅, A₆, PSL(2, q) (q = 7, 8, 11, 13, 16, 17, 19,
23, 25, 27, 32), PSL(3, 3), PSL(3, 4), A₉, A₁₀ or M₁₁; the epimorphisms onto A₇, A₈ are the actions above. Consequences
(computed): no single map in the table separates all 23 decisive candidates; each decisive candidate is separated by
≥ 3 maps; #18 = XYXYXYYXYXYYXYXYXYxyyxyxyyxyxyxyyxyxyyxY and #20 = XYXYYXYXYYXYYXYXYYXYXYxyyxyyxyxyyxyxyyxyyxY only by an
AΓL(1, 8) and the two M₁₂; #1 (R ∈ D) by none. Second check: the AΓL(1, 8) separations of #18 and #20 are kernel-checked
(**Lean** `EnSolv.not_conjAff_1`, `not_conjAff_2`: in the image t has 2 fixed points and s none).

### 1.3 Metabelian blindness and the level-3 obstruction

**Lemma M′ (proved).** Let G = ⟨x, y | W⟩ with H₁(G) = ℤ via φ, K = ker φ, and Δ the Alexander polynomial (K/K' =
ℤ[τ^±]/(Δ), τ acting as conjugation by s, Δ(1) = ±1). If φ(t) = φ(s) = ±1 then t and s are conjugate in G/K' = G/G''.
*Proof.* G/K' = (K/K') ⋊ ⟨s⟩ and t = a·s with a = ts⁻¹ ∈ K/K'; conjugating a·s by b ∈ K/K' gives (a + (1 − τ)b)·s
(additive notation in K/K'); since ℤ[τ^±]/(Δ, 1 − τ) = ℤ/Δ(1) = 0, 1 − τ is a unit modulo Δ, so a can be made 0. ∎ (The
analogue of twfam's Lemma M for the present families; φ(t) = ±1 is the condition det(ab W, ab t) = ±1 of the candidates.) Hence every metabelian quotient of G_W is blind, and the first possible
obstruction lives in G/G''': for a base G → M (M metabelian, kernel K) and a prime ℓ, Q = G/K'K^ℓ is an extension of the
F_ℓ M-module A = K/K'K^ℓ by M; whether t ~ s in Q is a linear-algebra question over F_ℓ[M] (precise criterion,
proof and certificates in §1.6, where it is used for arbitrary finite bases).

**Computation.** `round55_en_level3.g` runs over all metabelian transitive actions of degree ≤ 10 and ℓ ∈ {2, 3, 5, 7, 11,
13} (|Q| ≤ 400,000). Only the two C₇:C₃ bases (K_ab = [0, 2, 2, 2, 7, 7, 49, 49] and [0, 2, 2, 2, 7, 7, 7, 343]) detect
anything: ℓ = 2 (|Q| = 336, derived length 3; Q maps onto AΓL(1, 8)) gives the two AΓL strings above (11 and 9; union 20 of
23, missing #11, #17, #19), and **ℓ = 7 (rank 5, |Q| = 352,947 = 21·7⁵) gives `-KKKKKKKKK-KKKKKKKKKKKKK` for both bases:
all decisive candidates except #11 are separated.** `round55_en_level3fine.g` passes to a pc presentation P of Q, lists
the normal subgroups N of P inside A (48 resp. 30, i.e. the M-submodules) and tests every P/N: each quotient separates
either exactly these 22 candidates or none (the obstruction is one invariant), and the smallest separating quotients
have order 1029 = 3·7³, structure ((C₇ × C₇):C₇):C₃ (7 of the 17 quotients of that order for base 1, 7 of 9 for
base 2). For 20 of the 22 candidates t is conjugate, in such a quotient, to a power s^j with j prime to the order and
j ≢ ±1: the separation is a "Galois" one, invisible to fixed-point counts in every permutation action of that quotient
(permutation characters are rational); only #9 and #12 have a fixed-point certificate (k = 3, degree 147).

**Certificate (computed, independent check).** `round55_en_level3rep.g` computes the irreducible representations of the
order-1029 quotient over F₄₃ (43 ≡ 1 mod 21): it has 37 irreducible modules (3 of dimension 1, 16 of dimension 3, 18 of
dimension 7; 3 + 16·9 + 18·49 = 1029); those of dimension ≤ 3 separate nothing, 12 of the 18 of dimension 7 separate all
22 by traces and 6 separate 19. The first such representation, x ↦ A = diag(1, 21, 11, 16, 35, 4, 41), y ↦ B (7 × 7 over F₄₃), is in
`certificates/round55_en_matrep_wstar.txt`; `python3 experiments/round55_en_matcheck.py
certificates/round55_en_matrep_wstar.txt` → 22 verified, 0 failed (the checker inverts A, B by Gaussian elimination,
verifies W*(A, B) = I and tr t(A, B) ∉ {tr s(A, B), tr s(A, B)⁻¹}; altered relator, altered trace and a false SEP claim for
XXXYxxY are rejected). Conjugate elements have equal traces, so these 22 pairs (W*, t) are not in Fam(W*, [s]).

**Interpretation (heuristic).** Earlier "random bit" separations (A₇, A₈, M₁₂, AΓL) behave like independent coin flips
per candidate; the ℓ = 7 level-3 invariant is a single structured invariant that separates 22 of 23 decisive candidates at
once and is zero on the R ∈ D candidate (whose trace equals that of s⁻¹, consistent with t ~ s⁻¹) and on #11. Whether
"R ∉ D ⇒ separated by a quotient of bounded size" holds in general is **open**: in all data of this round (segment
statistics in §2, W*, W₂*) every decisive candidate is separated by an image in S_d (d ≤ 8), PSL(2, p) (p ≤ 107), A₇,
AΓL(1, 8), PSU(3, 3), M₁₂ or the order-1029 group — all of order < 10⁶ — but #11 of W* needs a non-solvable image
(A₇ #2, PSU(3, 3), M₁₂) among the maps tested.

### 1.4 Relators without irreducible SL(2)-representations

`round55_en_irrcount.cpp` enumerates the absolutely irreducible trace triples over F_p (κ ≠ 0, the explicit pair of
Round 54's `fpempty`) and evaluates W; validated against Round 54 (W*: 0 points for p = 7…31; W₁: 11: 8/8, 13: 4/4) and a
Cl(10, 0) control (7: 2/2, 13: 8/8). Run on all 213,513 distinct class words of Cl(9, 6) ∪ Cl(10, 6) (signature lists of
Round 52): no irreducible point for p ∈ {7, …, 23}: 3,786 words; also none for p ≤ 43: 339; p ≤ 61: 56; **p ≤ 103: two
words, W* and W₂***. (Of the 56, 3/4/13/24 lie in Cl(9, 0/2/4/6) and 1/3/8/32 in Cl(10, 0/2/4/6);
`results/round55_en_summary.txt`.) Singular (`round55_en_sl2empty.py`, saturation by κ − 2 over ℚ) confirms that G_{W*}
has no irreducible SL(2, ℂ)-representation (both ε: J = (1)); for W₂* the computation did not finish in 25 min, so
"W₂* is SL(2, ℂ)-blind" is **conjectured** (prime fields up to 103 only; note PGL(2, 7) ⊂ PSL(2, 49) is a quotient of
G_{W₂*}, a characteristic-7 point over F₄₉).

W₂* = xxxxxxxxyxYXyyyXyyyXYYYXXXXXXXXYxYxyXyXyXy, s = xxxxxxxxxYXXXXXXXXY: its 15 candidates (Round 53 certificates)
are open after PSL(2, p ≤ 73) and all separated by permutation images (13 by one S₆ action, #8 and #10 by S₈ actions);
reflections (`candrefl`, frame 1, 0, 0, −1): 12 decisive, R ∈ D for XXXyxxy, XYXyyyy, XYYYYYYYXyyyyyyyyyy (these three are
separated as well). Low index ≤ 9: two S₆ actions (13 of 15: `CCCCCCC-C-CCCCC`), PΓL(2, 8) of degree 9 (8), two
PGL(2, 7) actions of degree 8 (12: `-CKC-CC-CCCKCKK`; 8); no single action separates all 12 decisive candidates; S₆ and
PGL(2, 7) #2 together do. **Lean**: `EnSolv.not_conjW2_1` (t = XXyyXyyXyyXyy, S₆) and `not_conjW2_2`
(t = XYxYxYxYYxYxYxYXyyXyXyXyy, degree 8).

### 1.5 Why the R ∈ D candidate XXXYxxY is never separated (proved)

W* = R₁₀·u with u = xy³xy³xYXY³XY a cyclic rotation of s⁻¹ = W_E⁻¹ (checked letter by letter), so R₁₀ ~ s in G_{W*}; and
XXXYxxY = ν(R₃) is a rotation of R₃⁻¹, while R_{1−k} is a rotation of R_k (R_k = (x^k y)(x^{1−k} y)).

**Proposition D (proved).** In every quotient of G_{W*} in which x⁷ or x¹² is central, XXXYxxY is conjugate to s⁻¹.
*Proof.* If x⁷ is central, R₁₀ = x⁷·R₃·x⁻⁷ = R₃; if x¹² is central, R₁₀ = R₋₂ ~ R₃. Either way R₃ ~ R₁₀ ~ s, so
XXXYxxY ~ R₃⁻¹ ~ s⁻¹. ∎

**Computed.** In all 8 separating maps of §1.2 the image of x has order 7 (A₇ ×2, A₈, AΓL(1, 8) ×2, PSU(3, 3)) or 6 (M₁₂
×2), and in the F₄₃-representation of §1.3 x ↦ diag(1, 21, 11, 16, 35, 4, 41) has order 7; by Proposition D none of them
can separate (W*, XXXYxxY) — which is one of the two open Cl(10, 0) pairs. (It is separated by a level-3 quotient over
AΓL(1, 8), in which x has order 49 and x⁷ is not central; §1.6.) The same mechanism governs Question 3: W₁ =
(X R₉ x)·V with V a rotation of W_E⁻¹, so R₃⁻¹ ~ s^{±1} in every quotient of Ḡ_{W₁} (or of G_{W₁}) in which x⁶ or x¹¹ is
central (§3, Proposition C). **Consequence (heuristic, a lead):** the R_k-type R ∈ D survivors can only be separated by
quotients in which the image of x has order not dividing (m − k) or (m + k − 1), where R_m ~ s; small finite simple
quotients of these groups seem to force small orders on x.

**The mechanism in general (computed).** `round55_en_xcentral.py` searches, for a pair (W, s, t), all factorisations
W = A·B (cyclically, B a cyclic rotation of s^{±1}, A = W·B⁻¹ freely reduced, so A ~ s^{∓1} in G_W) and tests whether
t^{±1} equals A cyclically after changing the exponents of the x-syllables (or y-syllables) by multiples of n, with the
same syllable pattern and differences summing to 0; then t ~ s^{±1} in every quotient in which x^n (y^n) is central. It
recovers Propositions C and D (W*: x⁷, x¹²; W₁: x⁶, x¹¹), and finds the same x⁷ / x¹² identity for the other open
Cl(10, 0) pair (x¹⁰yX⁹y²xy³xy³xYXY³XY², XXXYxxY): both open Cl(10, 0) pairs are invisible to every quotient in which x⁷
or x¹² is central. On the 61 R ∈ D survivors of Round 54 (22 pairs of Cl(10, 2),
39 of Cl(10, 4)) it applies to **22** (15 of Cl(10, 2), 7 of Cl(10, 4); all with t = XXXYxxY or XXXyxxy and x⁷ / x¹²),
not to the other 39 (t = XXXYxxY 15, XXXyxxy 12, XYXYYXYXYxyyxyxyyxY 8, XYxYxYYxYxYXyyXyXyy 3, XYYYXYYYXyxyyyxy 1) nor to the
4 R ∈ D survivors of Cl(9, 6) segments 0–1 (§2). In a random sample of 1,500 of the 16,824 pairs open after PSL(2, p ≤ 37)
in segment 0 it applies to 4 pairs, all R ∈ D (R = (1, −1, 0, −1)) and all later separated by S_d or PSL(2, p ≥ 41)
images; in the sample it applied to no decisive pair. So the simple "central power" identity explains about a third of the R ∈ D
survivors; the rest need a finer version (other syllable merges, y-twisted R-words).

### 1.6 Level-3 quotients by Fox calculus: the R ∈ D pairs are separable too

**Criterion (proved).** Let F be free on x, y, G = F/⟨⟨W⟩⟩ (or several relators W_i), π: F → M a finite quotient of G
(given by permutations m_x, m_y), N = ker(F → M), ℓ a prime, R = F_ℓ[M], K = ker(G → M) and Q = G/K'K^ℓ =
F/N'N^ℓ⟨⟨W⟩⟩. Let μ(w) = (π(w), ∇w) ∈ R² ⋊ M with ∇w = (∂w/∂x, ∂w/∂y) (Fox derivatives, read in R) and
(m, v)(m′, v′) = (mm′, v + m·v′); μ is a homomorphism by the product rule of Fox calculus, and Φ(∇w) = π(w) − 1 where
Φ(z) = z₁(m_x − 1) + z₂(m_y − 1) (fundamental formula). (1) ker μ = N'N^ℓ: the sequence 0 → N_ab → ℤ[M]² → I_M → 0
(n ↦ ∇n, then Φ; exact — Magnus/Lyndon, the relation module of the free presentation of M) splits over ℤ because the
augmentation ideal I_M is ℤ-free, so it stays exact after ⊗ F_ℓ: N/N'N^ℓ ≅ Z := ker Φ ⊂ R². (2) Hence μ(N) = (1, Z) and,
since μ(f)(1, z)μ(f)⁻¹ = (1, π(f)·z), μ(⟨⟨W⟩⟩) = (1, R·∇W) (with several relators: Σ R·∇W_i), so Q ≅ μ(F)/(1, R∇W).
(3) Fix words for the elements g of M, u_g = their ∇; every f with π(f) = g has μ(f) = (g, u_g + z) with z ∈ Z, and
every z occurs. Since μ(f)μ(t)μ(f)⁻¹ = (g m_t g⁻¹, g·v_t + (1 − g m_t g⁻¹)(u_g + z)), **t ~ s′ in Q iff for some g ∈ M
with g m_t g⁻¹ = m_{s′}: D_g := v_{s′} − g·v_t − (1 − m_{s′})·u_g ∈ (1 − m_{s′})·Z + R·∇W.** ∎
A **certificate** that t is conjugate to neither s nor s⁻¹ consists, for s′ ∈ {s, s⁻¹} and every such g, of a functional
λ on R² and a functional κ on R with λ(D_g) ≠ 0, λ(h·∇W) = 0 for all h ∈ M, and λ∘(1 − m_{s′}) = κ∘Φ coordinatewise
(λ₁[h] − λ₁[m_{s′}h] = κ[h·m_x] − κ[h], λ₂[h] − λ₂[m_{s′}h] = κ[h·m_y] − κ[h]); the last identity gives
λ((1 − m_{s′})Z) = 0. Checking needs no linear algebra. *Soundness needs only the easy half:* if f·t·f⁻¹ = s′·r in F with
r ∈ ⟨⟨W⟩⟩ and g = π(f), then applying μ gives g·v_t + (1 − m_{s′})∇f = v_{s′} + m_{s′}ρ with ρ ∈ R∇W, and ∇f = u_g + z with
z ∈ ker Φ (write f = w_g·n, n ∈ N, and use Φ(∇n) = π(n) − 1 = 0), so D_g = (1 − m_{s′})z − m_{s′}ρ and λ(D_g) = κ(Φ(z)) − 0
= 0 — a contradiction. (Exactness in (1) is needed only to read a failed test as conjugacy in Q.)

**Implementation and validation (computed).** `experiments/round55_en_foxlevel3.py` (the test, for any finite M — not
only metabelian ones, no coset enumeration), `round55_en_fox3cert.py` (certificates from the echelon form),
`round55_en_fox3check.py` (independent checker: own enumeration of M, own group-ring arithmetic; checks the fundamental
formula on 22 test words, W ↦ 1 in M, and that every g with g m_t g⁻¹ = m_{s^{±1}} has a valid block; altered λ, a
missing conjugator block and a false claim for t = s are rejected), `round55_en_fox3drive.py` (runs many pairs, bases
sorted by order, stops at the first separation), `round55_en_fox3bar.py` (several relators). It reproduces the GAP
level-3 strings of §1.3 exactly (C₇:C₃ bases, ℓ = 2 and 7), and GAP coset enumeration of Q (`LowIndexSubgroupsFpGroup`,
kernel, `EpimorphismPGroup`, `IsConjugate`) confirms |Q| and the separation in three cases below (seg01 a, b — both the
degree-6 and the degree-5 S₅ action —, c).

**Results (computed: certificate + independent checker, all "verified …, failed 0").**

| pair (W, t), node partner s = W_E | base M (degree) | ℓ | dim A | order of Q | blocks | certificate `certificates/round55_en_fox3cert_*.txt` |
|---|---|---|---|---|---|---|
| (W*, #1 = XXXYxxY) and (W*, #11) | AΓL(1, 8) #2 (8) | 7 | 12 | 168·7¹² | 6 + 6 | `wstar` |
| (x¹⁰yX⁹y²xy³xy³xYXY³XY², XXXYxxY) | PSL(2, 7) (8) | 3 | 30 | 168·3³⁰ | 7 | `c10w0b` |
| (xxxxxxxxxyXXXXXXXXYYXyxyyyxyyyyxYYXYYYXYxyy, XXXYxxY) (seg 0) | PSL(2, 7) (8) | 3 | 14 | 168·3¹⁴ | 8 | `c6seg00` |
| (xxxxxxxxyXXXXXXXXyyyyxyyyxyXYYXyxYXYYYXYYYY, XYXYYXYXYxyyxyxyyxY) (seg 1) | 2³:7 (8) | 2 | 9 | 28,672 (GAP ✓) | 7 | `c6seg01a` |
| (xxxxxxxxxyXXXXXXXXXyyyxyyyxyXYYXyxYXYYYXYYY, same t) (seg 1) | S₅ (6) | 2 | 10 | 122,880 (GAP ✓) | 8 | `c6seg01b` |
| (xxxxxxxxxyXXXXXXXXXyxYXYYYXYYYYXyyyxyyyxyXY, same t) (seg 1) | 2³:7 (8) | 2 | 9 | 28,672 (GAP ✓) | 7 | `c6seg01c` |
| (xxxxxxxxxyxyyxyyyxyyXYYYXYYYXYYXYXXXXXXXXXy, same t) (seg 2) | 2³:7 (8) | 2 | 9 | 28,672 | 7 | `c6seg02a` |

So **both open Cl(10, 0) pairs are separated** — in particular (W*, XXXYxxY), which by Proposition D no quotient with x⁷
or x¹² central can separate: in M = AΓL(1, 8) the image of x has order 7, and in Q the element x⁷ ∈ A is not central (as
Proposition D forces). For W* the same test separates all 24 candidates at once (AΓL(1, 8) #2 with ℓ = 7, and
AΓL(1, 8) #1 with ℓ = 3, dim A = 22): **one quotient separates every candidate of the SL(2)-blind relator**, R ∈ D one
included (computed by the Fox test; the certificate file covers #1 and #11, the other 22 have the F₄₃ certificate of §1.3).
Five of the seven R ∈ D survivors of Cl(9, 6) segments 0–2 are separated (table; segment 3 and Round 54's survivors:
§2); the other two (segment 2)
are not separated by any of their bases of order ≤ 400 (degree ≤ 8) for ℓ ∈ {2, 3, 5, 7, 11, 13}. In a second pass with the
numpy implementation (bases of order ≤ 1400, ℓ ≤ 7) (xxxxxxxxxyXXXXXXXXYYYYYXYYYXYxyyyxyyyxyyyyy, XXXYxxY) — a
central-power pair (x⁶ / x¹¹, `round55_en_xcentral.py`) — is separated over AGL(3, 2) = 2³:PSL(3, 2) (degree 8, order
1344) with ℓ = 2 (`certificates/round55_en_fox3cert_pass2.txt.gz`); (xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY,
XYXYYXYXYxyyxyxyyxY) stays open (its only larger base is S₈; A₇, S₇, A₈, S₈ bases were not tried). The 61 R ∈ D survivors of Round 54: §2, last paragraph.

**Interpretation (heuristic).** Round 54's picture "R ∈ D ⇔ not separable by any quotient found" was an artefact of the
quotients used: finite simple images and SL(2)/SL(3)-representations give x small order (Proposition D), level-3
quotients do not. Of the 78 R ∈ D pairs treated in this round (the 2 open Cl(10, 0) pairs, the 15 left by the Cl(9, 6)
slice, Round 54's 61) **65 are separated at level 3** and 13 remain open (computed, certificates). The separating Q can be
large (|Q| up to 168·3³⁰), but the certificate stays small (a few functionals on F_ℓ^{2|M|}).

## 2. The Cl(9, 6) slice

Round 54's four segments of the Cl(9, 6) candidate list (`en54/fam/n9c6seg0{0..3}.cand`), five stages as in Round 54
(PSL(2, p ≤ 37) → S₅–S₇ → PSL(2, 41…73) → S₈ → PSL(2, 79…139)), reflections (`candrefl`) of the stage-1 survivors and of
the final survivors.

**Segment 0 (computed).** 666,200 candidates. Separated: PSL ≤ 37 649,376; S₅–S₇ 9,320; PSL 41–73 7,403; S₈ 63;
PSL 79–139 37; **open 1**, with R ∈ D: (xxxxxxxxxyXXXXXXXXYYXyxyyyxyyyyxYYXYYYXYxyy, XXXYxxY), R = (1, −1, 0, −1). Of the
16,824 stage-1 survivors, 15,288 are decisive (P = 5: 14,231; P = 17: 1,057), all separated (S₅ 1,899, S₆ 1,967, S₇ 4,688,
S₈ 57, PSL(2, p) for p = 41 … 107: 6,677). Checks: `round53_en_pslcheck.py` 656,816 verified / 0 failed,
`round52_en_permcheck.py` 9,383 / 0 (sum 666,199 = 666,200 − 1). Certificates
`certificates/round55_en_{pslsep,permsep,candrefl}_n9c6seg00.txt.gz`.

**Segment 1 (computed).** 674,560 candidates. Separated: PSL ≤ 37 658,712; S₅–S₇ 9,222; PSL 41–73 6,496; S₈ 61;
PSL 79–139 66; **open 3, all R ∈ D**, all with t = XYXYYXYXYxyyxyxyyxY (relators in the table of §1.6: all three are
separated at level 3). Decisive stage-1 survivors 14,349 (P = 5: 13,447; P = 17: 902), all separated (S₅ 1,947, S₆ 1,732,
S₇ 4,731, S₈ 51, PSL(2, p), 41 ≤ p ≤ 107: 5,888). Checks: `round53_en_pslcheck.py` 665,274 / 0, `round52_en_permcheck.py`
9,283 / 0 (sum 674,557 = 674,560 − 3).

**Segment 2 (computed).** 668,011 candidates (stages 3–5 resumed after a machine restart at 00:41 UTC with the same
binaries). Separated: PSL ≤ 37 649,134; S₅–S₇ 10,454; PSL 41–73 8,335; S₈ 51; PSL 79–139 34; **open 3, all R ∈ D**:
(xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY, XYXYYXYXYxyyxyxyyxY), (xxxxxxxxxyxyyxyyyxyyXYYYXYYYXYYXYXXXXXXXXXy,
XYXYYXYXYxyyxyxyyxY) — separated at level 3, §1.6 — and (xxxxxxxxxyXXXXXXXXYYYYYXYYYXYxyyyxyyyxyyyyy, XXXYxxY)
(separated at level 3 over AGL(3, 2), second pass, §1.6).
Decisive stage-1 survivors 17,260 (P = 5: 16,151; P = 17: 1,109), all separated (S₅ 2,708, S₆ 2,009, S₇ 4,882, S₈ 42;
PSL(2, p): p = 41: 2,903, 43: 1,889, 47: 1,021, 53: 551, 59: 495, 61: 399, 67: 176, 71: 85, 73: 70, 79: 11, 83: 11,
89: 6, 97: 2). Checks: `round53_en_pslcheck.py` 657,503 / 0, `round52_en_permcheck.py` 10,505 / 0 (sum 668,008 =
668,011 − 3).

**Segment 3 (computed).** 667,739 candidates. Separated: PSL ≤ 37 650,768; S₅–S₇ 9,097; PSL 41–73 7,715; S₈ 105;
PSL 79–139 46; **open 8, all R ∈ D** (t = XXXYxxY 6, XYXYYXYXYxyyxyxyyxY 1, XXXyxxy 1). Six of them are separated at level 3
(bases of order 336, 36, 96, 42, 336 with ℓ = 2, 3, 2, 2, 2: `certificates/round55_en_fox3cert_c6seg03.txt`, five
certificates, checker "all valid"; (xxxxxxxyxyyyxyyXYYXyxyxyyxYYXYYYXYXXXXXXy, XXXYxxY) over AGL(3, 2) with ℓ = 2 in the
second pass, `round55_en_fox3cert_pass2.txt.gz`); open: (xxxxxxxxxyXXXXXXXXYYxYXYYYXYYxyyyyxyyyxyXyy, XXXYxxY),
(xxxxxxxxxyXXXXXXXXyyyyyXYYYXYxyyyxyyyxYYYYY, XXXYxxY). Decisive
stage-1 survivors 15,641 (P = 5: 14,668; P = 17: 973), all separated (S₅ 2,219, S₆ 2,137, S₇ 4,104, S₈ 87; PSL(2, p):
p = 41: 2,103, 43: 1,695, 47: 1,224, 53: 761, 59: 569, 61: 348, 67: 242, 71: 77, 73: 40, 79: 18, 83: 3, 89: 1, 97: 3,
101: 5, 103: 5). Checks: `round53_en_pslcheck.py` 658,529 / 0, `round52_en_permcheck.py` 9,202 / 0 (sum 667,731 =
667,739 − 8).

**The slice is complete (computed).** Segments 0–3: 2,676,510 candidates; **every decisive candidate is separated**
(62,538 decisive pairs survived PSL(2, p ≤ 37), all fell to S₅–S₈ or PSL(2, 41 ≤ p ≤ 107)); line checks 2,638,122 (PSL) +
38,373 (permutation) = 2,676,495 = 2,676,510 − 15; the 15 pairs left by the five stages are all R ∈ D, and 12 of them are
separated at level 3 (§1.6 and above), so 3 R ∈ D pairs of Cl(9, 6) remain open.

**The 61 R ∈ D survivors of Round 54 (Cl(10, 2), Cl(10, 4)) (computed).** `round55_en_fox3drive.py` (bases: the
transitive actions of degree ≤ 8 from `LowIndexSubgroupsFpGroup`, order ≤ 400; ℓ ∈ {2, 3, 5, 7, 11, 13}) separates **49 of
the 61** at level 3, and a second pass (numpy, bases of order ≤ 1400, ℓ ≤ 7) two more: (xxxxxxxxxxyXXXXXXXXXyyyxyyyxyyyxYXYYYXYYY,
XXXYxxY) over AGL(3, 2), ℓ = 2, and (xxxxxxxxxxyxyXXXXXXXXYxyyxYXYYYXYxyyyxyXyXyy, XXXYxxY) over S₆, ℓ = 3
(`certificates/round55_en_fox3cert_pass2.txt.gz`, 4 certificates with the two of segments 2 and 3, "all valid") —
**51 of 61**. Certificates: `certificates/round55_en_fox3cert_s61.txt.gz` (49 certificates, 343 conjugator blocks;
`python3 experiments/round55_en_fox3check.py certificates/round55_en_fox3cert_s61.txt.gz` → "certificates in file 49 all
valid"). Bases used: orders 6 to 360 (most often (|M|, ℓ) = (120, 2) five times, (96, 2) and (168, 3) four times each).
Of the 22 central-power pairs of §1.5, 20 are separated; of the other 39, 31. Ten remain open (t = XXXYxxY 4,
XXXyxxy 4, XYXYYXYXYxyyxyxyyxY 2; two of them central-power pairs; list in `results/round55_en_summary.txt`).
Round 54's planned SL(3, p) and index-9 tests of these survivors were replaced by this test and not run.

## 3. Question 3: Ḡ_{W₁} = ⟨x, y | W₁, νW₁⟩

Here φ(x) = 3, φ(y) = −2 (W₁ has exponent sums (2, 3), νW₁ the negatives), H₁(Ḡ_{W₁}) = ℤ, K̄ = ker φ.

**Proposition A (proved; polynomial identities Lean-checked).** H₁(K̄) = ℤ[t^±]/(Δ_{W₁}, Δ_{νW₁}) where both Alexander
polynomials are taken with the same φ (Fox calculus: the Alexander module of a two-generator presentation with H₁ = ℤ is
presented by the Fox rows; for each relator the row (∂r/∂x, ∂r/∂y) is determined by ∂r/∂y via the fundamental formula, and
∂r/∂y = Δ_r·(t³ − 1)/(t − 1) up to a unit). Δ_{W₁} = 1 − t + t³ − t⁴ + t⁵ − t⁶ + t⁷ − t⁹ + … + t²⁸ (degree 28) and
Δ_{νW₁} (degree 28) have resultant −1 (sympy, and an independent Bareiss determinant of the Sylvester matrix), and an
explicit Bezout identity a·Δ_{W₁} + b·Δ_{νW₁} = 1 with integer a, b of degree 27, |coefficients| ≤ 9, holds — **Lean**
`EnSolv.bezout_W1` (list-polynomial arithmetic by `decide`); `foxY_W1`, `foxY_nuW1` check (t − 1)·∂w/∂y = t^m·Δ·(t³ − 1)
for both words. Hence **K̄ is perfect**, and since Ḡ' = K̄, the derived series stops at K̄: **every solvable quotient of
Ḡ_{W₁} is cyclic** (so there are no metabelian invariants and no level-3 invariants over solvable bases; a separation
needs a non-solvable base — as the answer below uses).

**Proposition B (proved, modulo computed characters).** K̄ is infinite, and so is Ḡ_{W₁}/⟨⟨x⁶⟩⟩. Two SL(2, ℂ)-characters
with tr x = ±√3 satisfy W₁ = νW₁ = I (mpmath, 60 digits: residuals ~10⁻⁶⁰; tr[A, B] = 1.994 resp. 1.219, so the images are
non-abelian; x⁶ = −I). The image of K̄ is a perfect subgroup of SL(2, ℂ); a finite one is trivial (excluded: image
non-abelian with Ḡ/K̄ cyclic) or SL(2, 5), whose normaliser in SL(2, ℂ) is itself — then the image of x would be an element
of SL(2, 5) of order 12 (tr √3), which does not exist. Since x⁶ ↦ −I, the induced PSL(2, ℂ)-representation kills x⁶ and
has infinite image. (This explains why coset enumeration of Ḡ/⟨⟨x⁶⟩⟩ could not finish.)

**Finite quotients (computed).** Low index ≤ 9: 13 subgroups, non-abelian images only A₅ and S₅ (degrees 5, 6); `GQuotients`:
A₅ (1), PSL(2, 11) (2), PSL(2, 13) (2), PSL(2, 23) (1), PSL(2, 49) (1); none onto A₆, A₇, A₈, A₉, A₁₀, PSL(2, q) for
q ∈ {7, 8, 16, 17, 19, 25, 27, 29, 31, 32, 37, 41, 43, 47}, PSL(3, 3), PSL(3, 4), PSL(3, 5), PSU(3, 3), PSU(3, 4), M₁₁, M₁₂,
Sz(8), J₁. In every one of these images x⁶ is central and t = R₃⁻¹ is conjugate to s⁻¹ (separation strings all '-').
`round55_en_sl3bar.cpp`: 16 representations in SL(3, 3) and 181 in SL(3, 5) with both relators scalar; none separates any
of the seven R_k⁻¹ (k = 3, 4, 10, 15, 16, 21, 22) from s^{±1}, and [x⁶, y] is scalar in all 197 (control: for G_{W₁} alone
the p = 5 run separates all seven, reproducing Round 54).

**Level-3 quotients over non-solvable bases (computed, two independent methods).** K̄ perfect kills level-3 invariants
over solvable bases, but the criterion of §1.6 holds over any finite base. `round55_en_fox3bar.py` with both relators
over the four non-abelian actions of index ≤ 9 (A₅ and S₅, degrees 5 and 6) and ℓ ∈ {2, 3, 5, 7, 11, 13}: dim A = 8, 1, 1,
1, 1, 1 (A₅) and 2, 1, 4, 1, 1, 1 (S₅), **no R_k⁻¹ is separated from s^{±1}** (all strings '-'). GAP coset enumeration
(`experiments/round55_en_gapchk_level3.g`, function `Level3Bar`: kernel K, K/K'K^ℓ via `EpimorphismPGroup`, Q as a
permutation group, `IsConjugate`) gives K_ab = [0, 2, 5, 5, 5] (S₅), [0, 2, 2, 16, 16, 16, 16, 16] (A₅), the same ranks
for ℓ ≤ 7, |Q| = 480, 360, 75,000, 840 (S₅) and 15,360, 180, 300, 420 (A₅), and the same answer. Control (Fox test
only): for G_{W₁} alone the S₅ bases with ℓ = 5 (dim A = 14) separate six of the seven R_k⁻¹ (all but R₂₂⁻¹); adding
νW₁ lowers dim A to 4 and removes the separation.

**Answer to Question 3 (computed; certificate checked by an independent program).** **R₃⁻¹ is not conjugate to s or
s⁻¹ in Ḡ_{W₁}**, and neither are R₄⁻¹, R₁₀⁻¹, R₁₅⁻¹, R₁₆⁻¹, R₂₁⁻¹. Base: the second of the two epimorphisms Ḡ_{W₁} → PSL(2, 11)
returned by `GQuotients` (degree 12, 0-based images x ↦ [2, 10, 7, 4, 9, 11, 3, 8, 5, 1, 6, 0], y ↦ [0, 1, 8, 9, 10, 11, 2,
3, 4, 5, 6, 7]; W₁ and νW₁ both map to 1 — checked by GAP and by the checker), ℓ = 5. `round55_en_fox3np.py` finds the
separation (string `KKKKKK---` over R₃⁻¹, R₄⁻¹, R₁₀⁻¹, R₁₅⁻¹, R₁₆⁻¹, R₂₁⁻¹, R₂₂⁻¹ and the two controls s⁻¹-rotations; the
controls are correctly not separated); `round55_en_fox3certnp.py` writes `certificates/round55_en_fox3cert_w1bar_psl211.txt`
(1.7 MB; 72 conjugator blocks — the image of s has centraliser of order 6, 6 blocks each for s and s⁻¹ per candidate);
`python3 experiments/round55_en_fox3check.py certificates/round55_en_fox3cert_w1bar_psl211.txt` → "verified 72 failed 0"
(4 s). Negative tests: one altered λ entry → 1 failure; νW₁ replaced by another word → rejected; one block deleted →
MISSING. Independent consistency check: GAP computes K = ker(Ḡ_{W₁} → PSL(2, 11)) of index 660 with K_ab = [0, 2, 5 (ten
times), 11, 11, 11], 5-rank 11, and the numpy Fox computation gives dim A = dim Z/(Z ∩ R∇W) = 661 − 650 = 11 (likewise 4 = 4
for the S₅ base), so |Q| = 660·5¹¹ ≈ 3.2·10¹⁰ — too large for coset enumeration, which is why the certificate route is
used. The first PSL(2, 11) epimorphism (ℓ ≤ 13) and the two PSL(2, 13) epimorphisms (|M| = 1092; ℓ ≤ 11, resp. ℓ ≤ 7) give
no separation. **Consequences (proved from the certificate and Proposition C):** x⁶ is not central in Ḡ_{W₁} (otherwise all
seven R_k⁻¹ would be conjugate to s^{±1}), and x¹¹ is not central (otherwise R₃ ~ R₉ ~ s). R₂₂⁻¹ remains open.

**Proposition E (proved; the free-group identity is Lean-checked, `EnSolv.propE_identity`).** With P = xy³·W_E·Y³X and
Q = x⁸·W_E·X⁸ one has, in the free group, W₁ = X·(R₉P⁻¹)·x and νW₁ = X⁸·(R₉⁻¹Q)·x⁸ (using ν(R₉) = X⁹R₉⁻¹x⁹ and
ν(W_E) = y³W_E⁻¹Y³), hence (xy³)·[W_E⁻¹, Y³x⁷]·(xy³)⁻¹ = R₉⁻¹(xW₁X)R₉ · x⁸(νW₁)X⁸. Therefore
**Ḡ_{W₁} = ⟨x, y | W₁, [W_E, x⁻⁷y³]⟩**: modulo W₁, adding νW₁ is the same as making x⁻⁷y³ (φ = −27) commute with the node
partner s = W_E (equivalently, R₉ = xy³·s·Y³X = x⁸·s·X⁸: s is conjugated to R₉ by two conjugators). Question 3 asked
whether this single commutation relation forces R₃ ~ R₉; by the answer above it does not.

**Proposition C (proved).** If x⁶ is central in Ḡ_{W₁}, then R_{k+6} = R_k, so R₃ = R₉, which is conjugate to W_E in
G_{W₁} (W₁ = (X R₉ x)·V with V = y³W_E⁻¹Y³ a rotation of W_E⁻¹, so R₉ ~ W_E), and R₄ ~ R_{−3} = R₃ (R_{1−k} ~ R_k); all
seven R_k⁻¹ are then conjugate to s^{±1} in Ḡ_{W₁} (R₁₀ = R₄ ~ R₋₃ = R₃, R₁₅ = R₃, R₁₆ = R₄, R₂₁ = R₃, R₂₂ = R₄). The
same holds for R₃ alone if x¹¹ is central (R₉ = R₋₂ ~ R₃); both statements hold verbatim in G_{W₁} itself. In all
non-abelian finite images of Ḡ_{W₁} found (A₅, S₅, PSL(2, q)) the image of x has order 3 or 6. Consistency check (computed):
in Round 54's SL(3, 5)-representation of G_{W₁} that separates R₃⁻¹ (`certificates/round54_en_sl3sep_survivors.txt`,
x ↦ A = (0,0,1; 1,0,2; 0,1,1)), A has projective order 31, so neither A⁶ nor A¹¹ is scalar — as Proposition C requires.
(Whether x⁶ is central was the open point here; it is not — see the answer to Question 3 above.) Theorem U⁺ was not
attempted.

## 4. Lean

`lean/ACResearch/Round55/EnSolv.lean` (imports only Mathlib; the permutation criterion `not_conj_of_perm` and its
helpers are copied verbatim from `ACResearch.Round54.EnPerm`, which is not built in this checkout). Command:
`export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round55/EnSolv.lean` (13 s). Output
(`results/round55_en_lean_axioms.txt`): `not_conjAff_1`, `not_conjAff_2`, `not_conjA7_11`, `not_conjW2_1`, `not_conjW2_2`,
`foxY_W1`, `foxY_nuW1`, `propE_identity` depend on [propext, Classical.choice, Quot.sound]; `bezout_W1` on no axioms.

* `not_conjAff_1`, `not_conjAff_2`: (W*, #18) and (W*, #20) are not in Fam(W*, [s]) — AΓL(1, 8) images, t has 2 fixed
  points, s none.
* `not_conjA7_11`: (W*, #11) is not in Fam(W*, [s]) — A₇ image (degree 7), t² has no fixed point, s² has 4. With the
  F₄₃ certificate of §1.3 (22 candidates, computed) every decisive candidate of W* has a line-checkable separation, and #11,
  #18, #20 are kernel-checked.
* `not_conjW2_1`, `not_conjW2_2`: (W₂*, XXyyXyyXyyXyy) in S₆ and (W₂*, XYxYxYxYYxYxYxYXyyXyXyXyy) in degree 8.
* `bezout_W1`: `bzA · Δ_{W₁} + bzB · Δ_{νW₁} = 1` in ℤ[t] (coefficient lists); `foxY_W1`, `foxY_nuW1`: the Fox derivative
  ∂/∂y of W₁, resp. νW₁, with x ↦ t³, y ↦ t⁻², times (t − 1), equals t^m·Δ·(t³ − 1) (m = −6, resp. −22). The step from these
  identities to "K̄ perfect" (the Fox-calculus presentation of H₁(K̄)) is not formalised.
* Not formalised: the level-3 certificates of §1.6, §2, §3 (they are checked by the independent Python checker
  `round55_en_fox3check.py`; a Lean version would need Fox derivatives over F_ℓ[M] and the soundness argument of §1.6,
  which uses only the product rule and the fundamental formula).
* `propE_identity`: the free-group identity (xy³)·[W_E⁻¹, Y³x⁷]·(xy³)⁻¹ = R₉⁻¹·(xW₁X)·R₉·(x⁸·νW₁·X⁸) of Proposition E
  (`decide` on `FreeGroup (Fin 2)`); the equality of normal closures that follows from it is not formalised.

## 5. Files and reproduction

New files of this track (nothing else in the repository was changed; scratch: `/tmp/claude-0/s/481689775154/scratchpad/en55`):

* `research/round-55-en.md` (this report); `experiments/round55_en_pipe.sh` (segment pipeline).
* `experiments/round55_en_lowidx.py` (transitive actions + separation strings), `round55_en_gqall.g` (all epimorphisms
  onto a list of groups), `round55_en_level3.g` (level-3 quotients), `round55_en_level3fine.g` (normal subgroups inside A,
  smallest separating quotient), `round55_en_level3rep.g` (irreducible F_q-representations, MATREP certificates),
  `round55_en_matcheck.py` (independent checker of MATREP certificates), `round55_en_irrcount.cpp` (irreducible
  SL(2, F_p)-points), `round55_en_sl2empty.py` (Singular emptiness test), `round55_en_alex.py` (Alexander polynomials of
  W and νW, resultant), `round55_en_sl3bar.cpp` (SL(3, p) test for several relators, probe word), `round55_en_xcentral.py`
  (central-power identities), `round55_en_actcheck.py` (independent checker of ACT/EPI permutation records),
  `round55_en_foxlevel3.py` (level-3 test by Fox calculus), `round55_en_fox3cert.py` (certificates),
  `round55_en_fox3check.py` (independent certificate checker), `round55_en_fox3drive.py` (many pairs),
  `round55_en_fox3bar.py` (several relators), `round55_en_fox3np.py` (independent numpy re-implementation for larger
  bases), `round55_en_fox3certnp.py` (certificates from the numpy computation, several relators), `round55_en_fox3dimA.py`
  (dim A by Fox calculus, to compare with GAP), `round55_en_gapchk_level3.g` (GAP coset-enumeration cross-check).
* `certificates/round55_en_matrep_wstar.txt` (§1.3), `certificates/round55_en_{pslsep,permsep,candrefl}_n9c6segNN.txt.gz`
  (§2, one triple per finished segment), `certificates/round55_en_fox3cert_{wstar,c10w0b,c6seg00,c6seg01a,c6seg01b,
  c6seg01c,c6seg02a}.txt` (§1.6), `certificates/round55_en_fox3cert_w1bar_psl211.txt` (§3, Question 3) and
  `certificates/round55_en_fox3cert_c6seg03.txt`, `certificates/round55_en_fox3cert_s61.txt.gz`,
  `certificates/round55_en_fox3cert_pass2.txt.gz` (§1.6, §2: segment 3, survivors of Round 54, second pass; several
  certificates per file).
* `results/round55_en_summary.txt` (raw outputs: W* candidates, actions, epimorphisms, level-3 runs, F₄₃ representation
  search, SL(2)-empty search, W₂* data, central-power search, Ḡ_{W₁} computations), `results/round55_en_lean_axioms.txt`.
* `lean/ACResearch/Round55/EnSolv.lean`.

Reproduction (from the repository root; GAP 4, Singular, sympy, mpmath, g++):

* §1.2: `python3 experiments/round55_en_lowidx.py PAIRS 10 out.g; gap -q -o 4g out.g < /dev/null` with PAIRS the W* line of
  `results/round55_en_summary.txt` §1.1; `gap -q -o 4g` + `Read("experiments/round55_en_gqall.g"); AllEpis(W, s, ts, groupsS, []);`.
* §1.3: `Read("experiments/round55_en_level3.g"); Level3(W, s, ts, 10, [2, 3, 5, 7, 11, 13], 400000);`,
  `Read("experiments/round55_en_level3fine.g"); Level3Fine(W, s, ts, 7, 21, 7, 1);` (base 2: last argument 2),
  `Read("experiments/round55_en_level3rep.g"); Level3Rep(W, s, ts, 7, 21, 7, 1, 43);` (about 1 min each);
  check: `python3 experiments/round55_en_matcheck.py certificates/round55_en_matrep_wstar.txt` → 22 verified, 0 failed.
* §1.4: `g++ -O2 -std=c++17 -o irrcount experiments/round55_en_irrcount.cpp; ./irrcount any 7,11,13,17,19,23 < words`
  (then 29,…,43; 47,…,61; 67,…,103 on the NONE lines); `python3 experiments/round55_en_sl2empty.py words outdir; Singular -q
  outdir/e0000.sing`.
* §1.5: `python3 experiments/round55_en_xcentral.py PAIRS`.
* §1.6: bases = ACT records of `LowIndexSubgroupsFpGroup(G, 8)` (as written by `round55_en_lowidx.py`);
  `python3 experiments/round55_en_foxlevel3.py W s t1,t2,… BASES 2,3,5,7 400` (scan),
  `python3 experiments/round55_en_fox3drive.py PAIRS LI 2,3,5,7 400 OUTDIR 25` (many pairs),
  `python3 experiments/round55_en_fox3cert.py W s t BASES b ℓ OUT` (certificate for base b, prime ℓ), check:
  `python3 experiments/round55_en_fox3check.py certificates/round55_en_fox3cert_wstar.txt` → "conjugator certificates
  verified 12 failed 0" (likewise 7, 8, 7, 8, 7, 7 for c10w0b, c6seg00, c6seg01a, c6seg01b, c6seg01c, c6seg02a);
  GAP: `Read("experiments/round55_en_gapchk_level3.g");` and the calls listed at its end.
* §2: `experiments/round55_en_pipe.sh TAG CANDFILE SIG` (Round 54's pipeline with explicit paths; binaries `pslsep`,
  `permsep`, `candrefl` built from `round53_en_pslsep.cpp`, `round52_en_permsep.cpp`, `round52_en_candrefl.cpp`) on Round
  54's segment files `en54/fam/n9c6seg0{0..3}.cand`; tally `python3 experiments/round54_en_tally.py fam n9c6segNN`; checks
  `python3 experiments/round53_en_pslcheck.py certificates/round55_en_pslsep_n9c6segNN.txt.gz`,
  `python3 experiments/round52_en_permcheck.py certificates/round55_en_permsep_n9c6segNN.txt.gz`. Level 3 on the open
  pairs: GAP low index ≤ 8 (`round55_en_lowidx.py PAIRS 8 li8.g`), `python3 experiments/round55_en_fox3drive.py PAIRS
  li8.out 2,3,5,7,11,13 400 OUTDIR 20`, `round55_en_fox3certnp.py W s t OUTDIR/bases_i.txt b ℓ OUT` per separated pair,
  `round55_en_fox3check.py` on the concatenated certificates.
* §3: `python3 experiments/round55_en_alex.py xxxxxxxxyXXXXXXXyyyxyyyxYXYYY`; `round55_en_lowidx.py` with the extra
  relator νW₁; `AllEpis(W₁, s, ts, groupsT, [νW₁])`; `g++ -O2 -o sl3bar experiments/round55_en_sl3bar.cpp;
  SL3BAR_PROBE=xxxxxxyXXXXXXY ./sl3bar 5 < w1bar.in` (probe [x⁶, y]; input line `W₁,νW₁ s t…` as in `results/round55_en_summary.txt`).
  Question 3: `python3 experiments/round55_en_fox3np.py W₁,νW₁ s t1,…,t9 BASES 2,3,5,7,11,13 2000` with BASES the EPI lines
  (PSL(2, 11), PSL(2, 13)) of the `AllEpis` run, then `python3 experiments/round55_en_fox3certnp.py W₁,νW₁ s t1,…,t6 BASES 1 5
  OUT` and `python3 experiments/round55_en_fox3check.py certificates/round55_en_fox3cert_w1bar_psl211.txt` (W₁ =
  xxxxxxxxyXXXXXXXyyyxyyyxYXYYY, νW₁ = XXXXXXXXYxxxxxxxYYYXYYYXyxyyy, s = xyXYYYXYYYXyxyyy, t_k = X^kYx^{k−1}Y for
  k = 3, 4, 10, 15, 16, 21); `python3 experiments/round55_en_fox3dimA.py W₁,νW₁ BASES 1 5` → dim A 11; A₅/S₅:
  `python3 experiments/round55_en_fox3bar.py W₁,νW₁ s t… BASES 2,3,5,7,11,13 200` and `Level3Bar` in
  `experiments/round55_en_gapchk_level3.g`.
* §4: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round55/EnSolv.lean`.

## 6. Leads for Round 56

1. **Level-3 quotients (Fox calculus) as the standard separating stage.** They separate in one stroke what simple images
   could not: all 24 candidates of the SL(2)-blind relator W* (one quotient over AΓL(1, 8), ℓ = 7), both open Cl(10, 0)
   pairs and most R ∈ D survivors. The test is cheap for bases of order ≤ 400 (`round55_en_fox3drive.py`, seconds per
   pair) and certificates are small and independently checkable. Run it on every slice right after PSL(2, p ≤ 37), use
   `round55_en_fox3np.py` for bases of order up to ~1,500, and for larger bases split R = F_ℓ[M] by central idempotents:
   a separation in one isotypic component e_i·A (a quotient of Q) already separates, which gives "twisted Fox" tests with
   matrix coefficients (dimension 2·dim(V)² per irreducible V) that reach A₇, A₈, PSL(2, 23), PSL(2, 49).
2. **Ḡ_{W₁} after the negative answer to Question 3.** R₃⁻¹, R₄⁻¹, R₁₀⁻¹, R₁₅⁻¹, R₁₆⁻¹, R₂₁⁻¹ are separated from s^{±1} by
   one level-3 quotient over PSL(2, 11) (ℓ = 5); R₂₂⁻¹ is not. Next: R₂₂⁻¹ (other ℓ, bases PSL(2, 23), PSL(2, 49) via the
   isotypic version of lead 1), and the same certificate method for every other doubled group Ḡ_W that earlier rounds
   left open — K̄ perfect is no obstacle, because non-solvable bases work.
3. **Finish the slices.** Open after this round: 3 R ∈ D pairs of Cl(9, 6) (segment 2: (xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY,
   XYXYYXYXYxyyxyxyyxY); segment 3: two with t = XXXYxxY) and 10 of Round 54's 61 survivors (list in
   `results/round55_en_summary.txt`); try A₇, S₇, A₈, S₈ bases (isotypic version of lead 1) and level 4. Then Cl(10, 6).
   The decisive candidates have so far always fallen to S_d (d ≤ 8) or PSL(2, p ≤ 107); the R ∈ D pairs need level 3.
