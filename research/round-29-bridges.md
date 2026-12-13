# Round 29, track `bridges`: T(m,·) junctions are now an exact computation; bridges remain open

**No disproof is claimed.** Ŝ(U₁₈ᵃ) and Ŝ(V20a) are still not known to be finite. This round closes layer (L1), the T(m,·) junctions, for U₁₈ᵃ, V20a/b/c, V22 and R325, at every length. Only layer (L3), bridges through states with no torus relator, is left. On (L3) I give structure and search data, plus a conjectural bridge bound. Nothing about (L3) is proved.

Labels: **proved**, **Lean**, **computed** (reproduction command plus an independent second check), **conjectured**, **heuristic**, **external**, **open**.
Notation as in research/round-28-finiteness.md: Ḡ = ℤ/P∗ℤ/Q, ‖·‖ is the Bass–Serre translation length, (T1)–(T3) and (O) are the standard tree facts of R28 §2, and F is the slope domain of R27 Lemma 4.5. Throughout, ℓ = ‖g‖, λ = ‖h‖, and m is an *exponent*. R28 wrote m for ‖h‖; this report writes λ.

## 0. Summary of results

| # | Statement | Label |
|---|---|---|
| 1 | The R28 mslopes engine rebuilt T(m,·) words wrongly for m ≥ 3. It cyclically reduced after every block, which conjugates the partial word. Fixed in `experiments/round29_bridges_mslopes.cpp`. On E63 the fixed engine gives the correct word `xyxYXXXYXXXYXXYXXXYXXXY`. All 75 words that failed in R28 now verify. On the 37 order-4 survivors: 375/375 words verified, 0 escapes, 325 frame comparisons, all in ref. | computed (2 checks) |
| 2 | **Theorem A_m.** For the image (g,h) in Ḡ of a basis of F₂, |n| ≥ 3 and |m| ≥ 2: ‖gⁿh^m‖ ≥ (|n|−2)‖g‖. For m ≥ 3 the proof needs no involution lemma. Where m = 2 used the Involution Lemma, it uses Theorem A (m = 2) itself, applied to (h,g). | proved (§2) |
| 3 | **Lemma W_m:** ‖h‖ ≤ max(L, ‖g‖, (L+|n|‖g‖)/m). **Corollary:** (F1′) holds for T(m,·) with the same H₀ = ⌊PL/4⌋. Also |n| ≤ L/ℓ + 2 and m ≤ L/2 + 1 in F, and m ≤ L/2 + 2 at cusps. So the T(m,·) junctions of a torus family are an exact finite computation. | proved (§2.4), given R28-escape Lemma 2.1′, R27 Lemma 4.5(b) and R28 Lemmas 2.5, 3.1 |
| 4 | Every family of U₁₈ᵃ, V20a, V20b, V20c, V22 and R325 has **no Ḡ-solution with m ≥ 3 and |n| ≥ 3**: none in F, no cusp class. Hence none of these families contains a state with a T(a,b) relator, 3 ≤ a < b, at any length. Two checks: (i) exact enumerator, robust under `--widen 2` and `--mmax 40`; (ii) fixed C++ engine, H = 2000 ≫ H₀, m ≤ 15 (R325 partial: m = 3 … 13). | computed |
| 5 | No family of these candidates contains a primitive or proper-power relator at any length. | computed |
| 6 | So, with R28 (T(2,·) complete), the **torus skeleton of U₁₈ᵃ, V20a/b/c, V22 is exactly their two families and four junction edges, at all lengths**, and that of R325 is one family. Layer (L1) is closed. Any T(2,·) relator with reflection outside D must come through a bridge (L3). | proved + computed |
| 7 | Anatomy of the five certified bridges. All leave a T(3,4) family and come back to a T(3,4) family. Their non-torus segments run at canonical length base … base+8 through low-complexity relators: Whitehead-minimal length 7–13, including the hubs X^aY^b x^{a−1}y. | computed |
| 8 | Minimal closed-search caps at which the escape appears: E59 21 (base 17), E120 26 (base 19), E334 30 (base 21). | computed |
| 9 | Non-torus census. In the escaping classes non-torus orbits appear at base or base+2 and are 17–87 % of orbits. U₁₈ᵃ: first at base+9, 0.26 % (27/10,435 up to length 30). V20a: first at base+11, 0.19 % (2/1,046 up to length 32). Neither has any frame outside D in its closed component, and neither meets any family besides its own two. | computed |
| 10 | Bridge bound (Conjecture B, §3.5). True for E59/E120/E334 with K = 9. If K ≤ 15, it would make Ŝ(U₁₈ᵃ) and Ŝ(V20a) finite, given the closed searches of R25 and R27. | conjectured; **open** |
| 11 | Lean: the group-theoretic steps of the proof of Theorem A_m (`ACResearch.Round29.BridgesAm.*`). | Lean |

## 1. The m ≥ 3 word rebuild (computed)

**Bug.** `experiments/round28_escape_mslopes.cpp` rebuilds the twisted word W = p^{n+s} q (p^s q)^{m−1} (R28-escape Lemma 2.1′; R28 Lean `twist_torus_m`) block by block. After each block it applies `w = cycred(w + p^s + q)`. Cyclic reduction of a *partial* word conjugates it, so later blocks are attached to a conjugate. For m = 2 the partial word p^{A}q is a positive or negative word in a Christoffel basis, so it is already cyclically reduced. That is why every m = 2 word verified in R28 and 75 words with m ≥ 3 failed.

**Fix.** The fix is in `experiments/round29_bridges_mslopes.cpp`. The engine builds the whole word p^{A} q (p^s q)^{m−1} with free reduction only, then cyclically reduces once. The decision step, the new-family construction and its own inverse check are unchanged.

**Validation (computed).** Results are in `results/round29_bridges_mslopes_validation.txt`.
- E63, with the R28 command: R28 engine 4 verified / 2 failed; fixed engine 6/0. The word at s = −3, n = 4 is now `xyxYXXXYXXXYXXYXXXYXXXY`, which is the hand-computed word of R28 §escape.
- 37 order-4 survivors (`--H 2:1000,3:400,…,7:400 --depth 1`): 125 families explored, 331 partner slopes, 25 new families. There were 325 FRAMECMP lines, all inside ref, and 0 escapes. **375/375 words verified** (124 of m = 2 type, 251 with m ≥ 3), 0 failures. All 75 words that failed in R28 (same family, slope, ε, s, n) now verify.
- Independent second check: the Python enumerator of §2.5 (`round29_bridges_tmsol.py`) shares no code with the C++ engine. On E63 it reproduces the engine's m ≥ 3 partner slopes exactly: m = 3 at (2,1) and (3,1); m = 4 at (7,3) and (8,3). On the 37 order-4 survivors it agrees family by family for 34 (`results/round29_bridges_tmsol_vs_mslopes_order4.txt`). The 3 differences, in E203, E289 and E65, have two causes:
  - (i) The Python code detects cusp classes but does not lift them. The family lists are identical.
  - (ii) The same T(a,b) junction is recorded under two exponent conventions. For example, E65_f13 at m = 7, slope (8,1), n = −3 is the T(3,7) junction that Python finds as the cusp class m = 3, n = −7.

  Neither is a bug.

## 2. Theorem A_m and exact T(m,·) junctions

### 2.1 Statement

**Theorem A_m (proved).** Let P, Q ≥ 2 be coprime and let (g, h) be the image in Ḡ = ℤ/P∗ℤ/Q of a basis of F(x,y). For all |n| ≥ 3 and |m| ≥ 2,
‖gⁿ h^m‖ ≥ (|n| − 2)‖g‖.

For m = ±2 this is R28 Theorem A. R28 §5 explained why that proof does not transfer: its case (c4) needs the Involution Lemma "g²h² is not an involution", which has no analogue for g²h^m. The proof below avoids that lemma. For m ≥ 3, each would-be involution is a product g^{±n}h^{±2} or h^{±m}g^{±2}, and **Theorem A itself** shows it is hyperbolic.

### 2.2 Proof

**Set-up.** Replace (g,h) by (g^{±1}, h^{±1}); these are still basis images. Then n ≥ 3 and m ≥ 3 (m = 2 is Theorem A). If ℓ := ‖g‖ = 0 there is nothing to prove, so g is hyperbolic. Put G = gⁿ, with translation length a = nℓ along A_g. Put k = h^m and φ = Gk. If h is hyperbolic, set λ = ‖h‖ ≥ 2 (λ is even) and b := ‖k‖ = mλ, with A_k = A_h.

**(a) k = 1.** Then ‖φ‖ = nℓ.

**(b) h elliptic, k ≠ 1.** Let Fix k = {v}.
- (b1) v ∉ A_g. By (T2), ‖φ‖ = nℓ + 2d(v, A_g).
- (b2) v ∈ A_g. This is the same geometry as R28. Let L₀ be the length of the common initial segment of [v, Gv] and k⁻¹[v, G⁻¹v].
  - Suppose L₀ ≥ ℓ+1. Then (T3) gives kgk⁻¹ = g⁻¹. By R28 Lemma 2.3 (κ = k), k² = 1, so h^{2m} = 1 while h^m ≠ 1. Hence the order of h is even, and h is conjugate into the factor of even order. P and Q are coprime, so the other factor C has odd order ≥ 3.
  - The projection π: Ḡ → C kills h, hence k, and gives 2π(g) = 0. So π(g) = 0 (Lean `odd_order_two_zero`). Then π(Ḡ) = ⟨π(g), π(h)⟩ = 0, which contradicts π being onto C ≠ 0.
  - So L₀ ≤ ℓ, and by (T1) ‖φ‖ = nℓ − 2L₀ ≥ (n−2)ℓ.

  This is R28's argument, which never used m = 2.

**(c) h hyperbolic.** Use the case list of R28 with b = mλ in place of 2λ. By (O), the overlap satisfies Δ ≤ ℓ + λ − 1.
- Disjoint axes: ‖φ‖ = a + b + 2D. Coherent axes, or axes meeting in one point: ‖φ‖ = a + b.
- **Δ < min(a,b):** ‖φ‖ = a + b − 2Δ ≥ (n−2)ℓ + (m−2)λ + 2.
- **b < Δ:** then (m−1)λ ≤ ℓ − 2, so b ≤ 2ℓ − 4 and Δ < a. ‖φ‖ = a − b ≥ (n−2)ℓ + 4.
- **a < Δ:** then λ ≥ (n−1)ℓ + 2 and Δ < b. ‖φ‖ = b − a ≥ (m−1)λ − ℓ + 2 ≥ (n−2)ℓ + 4.
- **Δ = a = b:** impossible. nℓ = mλ ≤ ℓ + λ − 1 forces n(m−1)/m < 1.
- **(c4) Δ = b < a.** Then (m−1)λ ≤ ℓ − 1, so λ ≤ ℓ − 1 and b ≤ 2ℓ − 2. Also b is even. Take x = q (position b). As in R28, φq = Gp lies at position a and d(q, φq) = a − b. φ⁻¹q lies at distance a − b from q along k⁻¹(d₀).
  - If the first edges differ, ‖φ‖ = a − b.
  - Otherwise let E be the overlap: k⁻¹(position −s) = position b+s for 0 ≤ s ≤ E. Then ψ₂ := g⁻²k⁻¹ maps position −s to (b − 2ℓ) + s. Put t := ℓ − b/2 ≥ 1, an integer.
    - If E ≥ t+1, then ψ₂ fixes position −t and swaps positions −t±1. So ψ₂ ≠ 1 and ψ₂² fixes an edge, hence ψ₂² = 1.
    - But ψ₂ = g⁻²h^{−m} = (h^m g²)⁻¹ (Lean `psi2_eq`). (h, g) is a basis image and m ≥ 3, so **Theorem A** gives ‖h^m g²‖ ≥ (m−2)λ ≥ λ > 0. So ψ₂ is hyperbolic, a contradiction.
    - Hence E ≤ t. Then 2E ≤ 2ℓ − b < a − b because n > 2, and (T1) gives ‖φ‖ = a − b − 2E ≥ nℓ − b − 2ℓ + b = (n−2)ℓ.
- **(c5) Δ = a < b.** Then λ ≥ (n−1)ℓ + 1. Take x = q. As in R28 (c5)(iii), φ⁻¹q = k⁻¹p lies on A_k at distance b − a beyond q. φq lies at distance b − a from q along G(d_k⁻).
  - If the first edges differ, ‖φ‖ = b − a ≥ (2n−3)ℓ + 3.
  - Otherwise let E′ be the overlap: G(A_k-position −s) = a+s for 0 ≤ s ≤ E′. Then ψ′₂ := h⁻²G⁻¹ maps a+s to 2λ − s. Its centre is a + s₀ with s₀ = λ − a/2 ≥ (n/2 − 1)ℓ + 1 ≥ 1, an integer.
    - If E′ ≥ s₀ + 1, then ψ′₂ is an involution, as in (c4). But ψ′₂ = (gⁿh²)⁻¹ (Lean `psi2'_eq`), and Theorem A gives ‖gⁿh²‖ ≥ (n−2)ℓ > 0. Contradiction.
    - Hence E′ ≤ s₀, so 2E′ ≤ 2λ − a < b − a because m > 2. (T1) gives ‖φ‖ = b − a − 2E′ ≥ (m−2)λ ≥ λ ≥ (n−1)ℓ + 1. ∎

(R28's (c5)(i)/(ii) substitution h′ = g⁻ⁿh⁻¹ is specific to m = 2. For m ≥ 3 it is not needed.)

**Lemma (two consecutive reflections; Lean `two_reflections`).** If ψ_j = g^{−j}k⁻¹ and ψ_{j+1} are both involutions, then k² = 1. This is not needed above. It records why at most one ψ_j can be an involution when h is hyperbolic.

### 2.3 Lemma W_m (proved from the case list)
Let (g,h), n, m ≥ 3 be as above and L = ‖gⁿh^m‖. Then ‖h‖ ≤ Λ := max(L, ‖g‖, (L + |n|‖g‖)/m). Case by case:
- (a), (b): λ = 0.
- Disjoint or coherent axes: λ ≤ L/m.
- Δ < min(a,b): mλ < L + a.
- b < Δ and (c4): λ < ℓ.
- a < Δ: mλ = L + a.
- (c5): either mλ = L + a, or (m−2)λ ≤ L.

### 2.4 Corollary: T(m,·) junctions are a finite computation (proved, given cited lemmas)
Let V be a torus family of type (P,Q), PQ > 4, whose second relator has Ḡ-image c̄ of cyclically reduced length L ≥ 3. A state of V whose second relator is a T(a,b) word (3 ≤ a < b, coprime) is written with the swap automorphism absorbed into θ as θ(xⁿy^m), with m = a, |n| = b > m. By R28-escape Lemma 2.1′, its Ḡ-image is gⁿ h^m with g = p̄, h = p̄^s q̄, where (p, p^s q) is the Christoffel basis of the slope u = ab θ(x). By R27 Lemma 4.5(b), Stab₀ moves u into F or onto a cusp without changing c̄ up to conjugacy and inversion.
- **u ∈ F.** ℓ = ‖p̄‖ = 2min(|u₁|,|u₂|) ≥ 2 (R28 Lemma 3.1). Theorem A_m gives |n| ≤ L/ℓ + 2. Hence 2min(|u₁|,|u₂|) ≤ L, the height is ≤ H₀ = ⌊PL/4⌋, and m < |n| gives m ≤ L/2 + 1. Lemma W_m gives ‖p̄^s q̄‖ ≤ Λ. R28 Lemma 2.5, with γ = p̄ and η = q̄, gives |s| ≤ max(Λ + e + 2ℓ, e + 3ℓ)/ℓ, where e = ‖q̄‖.
- **Cusp (ℓ ≤ 1).** g is elliptic, so gⁿ depends only on n mod ord(g), and p̄^s only on s mod ord(g). If h were elliptic too, ‖gⁿh^m‖ ≤ 2 < L. So h is hyperbolic. Choose a representative n′ ≡ n with |n′| ≥ 2. Theorem A_m for the basis image (h, g) then gives L ≥ (m−2)λ, so m ≤ L/2 + 2.

So the set of Ḡ-solutions is finite and explicitly enumerable. The partner slopes are their χ-lifts. R27 Theorem 4.6 uses only v = ab(w), χ = Q e_x − P e_y and the geometry of Γ₀′, so its proof applies verbatim. For the order-12 candidates below the Ḡ-solution set is **empty**, so no lift is needed.

### 2.5 The enumerator (computed)
`experiments/round29_bridges_tmsol.py` enumerates:
- slopes in F with 2min ≤ L·K (`--widen K`, default K = 1), plus the two cusps as residue classes;
- m = 3 … ⌊L/2⌋+2 (`--mmax` overrides);
- 3 ≤ |n| ≤ L/ℓ + 2 with gcd(n,m) = 1, and |s| in the window above plus 2.

It compares necklaces of cyclically reduced Ḡ-words, uses only `round28_finiteness_fp.py`, and lifts by R27 Theorem 4.6. Cusp classes are detected and reported, not lifted.

### 2.6 Results (computed)
- **Order 12** (`results/round29_bridges_tmsol_order12.txt`): U₁₈ᵃ (families T(2,5) L = 18 and T(2,9) L = 10), V20a (T(2,7) 18, T(2,9) 14), V20b and V20c (T(2,5) 22, T(2,11) 10), V22 (T(2,5) 26, T(2,13) 10), R325 (T(2,3) 22). Every family: **0 Ḡ-solutions with m ≥ 3 and |n| ≥ 3, in F or at a cusp; 0 partner slopes.** The result is unchanged with `--widen 2` (U₁₈ᵃ, V20a) and with `--mmax 40` (all six). In the same `--widen 2` run, E63 gives 4 solutions, as it should.
- **Second check: fixed C++ engine** (`results/round29_bridges_o12_mall.txt.gz`), `--H 3:2000,…,15:2000,2:2000 --depth 2`. For U₁₈ᵃ, V20a, V20b, V20c and V22, each run gives: 2 families, 12 partner slopes, 0 outside ref, 0 primitive, 0 new families, 8 words verified, 0 failures, 0 escapes. Every partner it finds at m ≥ 3 has |n| = 2: it is one of the known T(2,·) junctions written with the exponents swapped, type (P,2). There is no partner with both exponents ≥ 3. R325 (one family, P = 3, so F is wider) is a partial second check. I stopped the run at the end of the time budget, after m = 3 … 13 of 3 … 15 and before the m = 2 pass. All 11 completed passes have 0 partner slopes and 0 undecided slopes. The exact enumerator covers all m (first check). H = 2000 exceeds H₀ ≤ 32, and m ≤ 15 covers m ≤ L/2+2.
- **Order 4** (`results/round29_bridges_tmsol_order4.txt.gz`): 225 Ḡ-solutions, 179 partner slopes over the 37 survivors. They agree with the engine as described in §1.

### 2.7 Primitive and power junctions (computed)
A primitive word, or a k-th power of one, with abelianisation ±u is conjugate to c(u)^{±1} or c(u)^{±k}. Primitive elements of F₂ are determined up to conjugacy by their abelianisation (external: Osborne–Zieschang). At u ∈ F its Ḡ-image has length 2k·min (R28 Lemma 3.1); at a cusp the length is ≤ 1. So a family with L ≥ 2 has such a junction only if necklace(c(u)^k) = necklace(c̄) for some u ∈ F with 2k·min = L. `experiments/round29_bridges_primcheck.py` (`results/round29_bridges_primcheck.txt`): **none** for any family of the six candidates. The C++ engine reports "primitive 0" independently.

### 2.8 Consequence for the decisive question
Combine:
- R28 Theorem A and §3: T(2,·) junctions are complete, giving the four known edges;
- §2.6: no T(a,b) with 3 ≤ a < b;
- §2.7: no primitive or power junctions.

Then **the torus skeleton reachable from U₁₈ᵃ, V20a, V20b, V20c, V22 through torus junctions is exactly their two own families, at all lengths**, and that of R325 is its single family (proved + computed). By the R28 gap theorem, Ŝ(U) is finite if and only if no AC path leaves this skeleton through non-torus states and arrives at a torus relator whose frame lies outside D. That is precisely layer (L3), and it is **open**.

## 3. Bridges

### 3.1 Anatomy of the certified bridges (computed)
`experiments/round29_bridges_anatomy.py` replays the five certificates `certificates/round28_finiteness_{e59_escape_0, e120_escape_0, e334_escape_{0,1,2}}.json` using the coordinator primitives of `round28_finiteness_bridgecheck.py`. Each replay reproduces target = h(start) with the stated matrix. For each state the script classifies both relators and computes the Aut-minimal ("canonical") pair length. Results: `results/round29_bridges_anatomy.txt`.

| cert | moves | non-torus states | their canonical length | min. Whitehead length of non-torus relators | family path (fixed relator class) |
|---|---|---|---|---|---|
| E59 | 72 | 14 | 17–21 (one excursion at 37) | 8 | T(3,4) → o11 → o9 → o8 → o13 → o22 → T(3,4) |
| E120 | 123 | 16 | 21–25 (one excursion at 47) | 10 | T(3,4) → o15 → o10 → o11 → o13 → T(3,4) → o27 → o20 → T(3,4) |
| E334 #0/#1/#2 | 188/185/215 | 158/149/185 | 21–35 / 21–50 / 21–49 | 7 | T(3,4) → o13 → o9 → o14 → o15 → o7 → o13 → o8 → … (palindromic) → T(3,4); #1 passes through T(2,15) |

Observations (computed):
- Every certified bridge leaves a T(3,4) family and comes back to a T(3,4) family. The escape matrix is the holonomy of a loop based at T(3,4).
- The main non-torus segments of E59 and E120 pass through the **hub relators X^aY^b x^{a−1}y**: `XXXYYxxy` and `XXXYYYxxy` (a = 3), and `XXXXYYxxxy` and `XXXXYYYxxxy` (a = 4). They are flanked by `X^aY^bXyx^{a−1}Y` and `X^aY^bXYYXyx^{a−1}Y`, which sit next to the T(3,4) class `XXXXYYY`.
- E334 lives in the hubs `XXYXXyy` (Whitehead length 7) and `XXXYXXyy` (8).
- In all cases the bridge's main segment runs at canonical length base … base+8. The escape is found by a closed search at cap base+4 (E59), base+7 (E120) and base+9 (E334) (§3.2).

### 3.2 Minimal closed-search caps (computed)
Command: `r25orb --stop-infinite`, store = cap+2, prodcap = cap+12. The first cap at which the escape appears is: **E59 21** (none at 20), **E120 26** (none at 25), **E334 30** (none at 29). The base lengths (minimum canonical length in the closed component) are 17, 19 and 21.

### 3.3 Non-torus census of closed components (computed)
Checkpoints are written by `round25_c4_orbit.cpp` and read by `experiments/round29_bridges_ckptlist.py`. Results: `results/round29_bridges_census.txt`.

| class | cap | base | orbits ≤ cap | non-torus | first non-torus at | non-torus Whitehead types |
|---|---|---|---|---|---|---|
| E59 (escapes) | 21 | 17 | 82 | 42 (51 %) | 17 = base | o8–o13 |
| E120 (escapes) | 26 | 19 | 240 | 41 (17 %) | 21 = base+2 | o10–o15 |
| E334 (escapes) | 30 | 21 | 4,115 | 3,566 (87 %) | 21 = base | o7, o8, o11–o23 |
| **U₁₈ᵃ** | 30 | 18 | 10,435 | **27 (0.26 %)** | **27 = base+9** | o13–o17 |
| **V20a** | 32 | 20 | 1,046 | **2 (0.19 %)** | **31 = base+11** | o15/o16, o15/o17 |

Both U₁₈ᵃ and V20a closed components meet **only their own two families**. Results: `results/round29_bridges_closed_runs.txt` (round26 junction scan).
- U₁₈ᵃ at cap 30: 10,407 frame comparisons and 10,409 hidden reflections, all in D. 79,405 coincidences, 0 outside D. Closure of the frame group: 12.
- V20a at cap 32: 1,043 comparisons and 1,045 hidden reflections, all in D. Closure: 12.

So **neither class has a bridge all of whose states have canonical length ≤ 30 (U₁₈ᵃ) or ≤ 32 (V20a)** (computed). This repeats, at lower caps, the closed searches of R25 (U₁₈ᵃ to 34) and R27 (V20a to 39), which found nothing outside G₁₂.

### 3.4 What a bridge lemma would need
A proof of (L3) finiteness must show two things. First, every non-torus excursion from the skeleton either returns with frame in D or passes through a state of bounded complexity. Second, the bounded part is a finite closed search. The data suggest a mechanism (heuristic). In the escaping classes, non-torus states sit at the bottom of the length spectrum. They are dense among the shortest states and of low Whitehead complexity (hubs of length 7–10 adjacent to T(3,4)). In the closed components of U₁₈ᵃ (cap 30) and V20a (cap 32), every state of canonical length ≤ base+8 resp. ≤ base+10 contains a torus relator of one of their two frozen T(2,·) families, and the first non-torus relators are of Whitehead length ≥ 13.

### 3.5 Conjecture B (bridge bound; conjectured, **open**)
*There is a constant K, depending at most on the frozen types, with this property: if the AC class of U contains a torus relator whose frame lies outside the group generated by the skeleton's reflections and comparisons, then it contains such a loop with all states of canonical length ≤ base(U) + K.*
- Tested: true with K = 4, 7, 9 for E59, E120, E334 (§3.2).
- Consequence: if K ≤ 15 for type T(2,·) skeletons, the closed searches of R25 (U₁₈ᵃ, cap 34 = base+16) and R27 (V20a, cap 39 = base+19) would give Ŝ finite, and hence a disproof of ordinary AC.
- I have no proof, and no reason beyond these three data points to expect a uniform K. A length-increasing excursion through the sparse non-torus set cannot be excluded by current methods. **This is not a disproof.**

## 4. Lean (`lean/ACResearch/Round29/BridgesAm.lean`)
Namespace `ACResearch.Round29.BridgesAm`. The file compiles with exit 0 and contains no `sorry` and no `native_decide` (`results/round29_bridges_lean_compile.log`).
- `reflection_pair_inverts`: a² = 1 and (g⁻¹a)² = 1 imply aga⁻¹ = g⁻¹.
- `two_reflections`: ((g^j)⁻¹k⁻¹)² = 1 and ((g^{j+1})⁻¹k⁻¹)² = 1 imply k·k = 1.
- `psi2_eq`: (g²)⁻¹(h^m)⁻¹ = (h^m g²)⁻¹.
- `psi2'_eq`: (h²)⁻¹(gⁿ)⁻¹ = (gⁿh²)⁻¹.
- `psi_m'_eq`: the general (h^m)⁻¹(gⁿ)⁻¹ = (gⁿh^m)⁻¹.
- `sq_of_inv_sq`: w⁻¹w⁻¹ = 1 implies w·w = 1.
- `odd_order_two_zero`: in ZMod Q with Q odd, 2z = 0 implies z = 0.

`#print axioms`: `odd_order_two_zero` uses [propext, Classical.choice, Quot.sound]; the others use [propext]. The Bass–Serre tree part of Theorem A_m is **not** formalised; it is proved on paper (§2.2).

## 5. Status and what remains conditional
- Theorem A_m and the Corollary are proved on paper. They rely on R28's (T1)–(T3), (O), Lemma 2.3, Lemma 2.5, Lemma 3.1 and Theorem A, and on R28-escape Lemma 2.1′ and R27 Lemma 4.5(b). The tree facts are external (Serre; Culler–Morgan).
- The emptiness results in §2.6 and §2.7 are finite computations with two independent implementations each. They are exact consequences of the Corollary, not heuristic bounds.
- For the order-4 survivors, the Python lifts of cusp classes are not implemented. That set is complete only together with the C++ engine, whose H and m caps match the Corollary's bounds there; I did not prove this for every order-4 family separately.
- Layer (L3) is **open** for every candidate. Ŝ(U₁₈ᵃ), Ŝ(V20a/b/c), Ŝ(V22) remain undecided.

## 6. Reproduction
```
cd /home/user/ac-conjecture-proof; B=/tmp/claude-0/s/481689775154/scratchpad/bridges; mkdir -p $B; cd $B
g++ -O2 -march=native -std=c++17 -o mslopes29 /home/user/ac-conjecture-proof/experiments/round29_bridges_mslopes.cpp
g++ -O2 -march=native -std=c++17 -o mslopes28 /home/user/ac-conjecture-proof/experiments/round28_escape_mslopes.cpp
g++ -O2 -march=native -std=c++17 -o r25orb   /home/user/ac-conjecture-proof/experiments/round25_c4_orbit.cpp
g++ -O2 -march=native -std=c++17 -o r26junc  /home/user/ac-conjecture-proof/experiments/round26_families_junctions.cpp
R=/home/user/ac-conjecture-proof/results
cp $R/round27_twisted_families_u18a.fam u18a.fam; cp $R/round27_twisted_families_r325.fam r325.fam
for v in v20a v20b v20c v22; do cp $R/round28_escape_families_$v.fam $v.fam; done
# order-4 family files: split $R/round29_bridges_order4_families.txt at the '## NAME ref' lines into o4/NAME.fam
# §1 E63 validation (E63 families = the E63 block of the order-4 file), same command for both engines:
./mslopes29 --families o4/E63.fam --H 2:1000,3:400,4:400,5:400,6:400,7:400 --ref "-1,-1,0,1;-1,0,0,-1;1,0,0,1;1,1,0,-1" --verify 1500 --depth 1 --maxfam 100
# §1 order-4 pass (run_o4.sh): for each NAME with its ref from the order-4 file
nice -n 10 bash -c 'ulimit -v 3000000; ./mslopes29 --families o4/NAME.fam --H 2:1000,3:400,4:400,5:400,6:400,7:400 --ref "REF" --verify 1500 --depth 1 --maxfam 100 --emit NAME_fams.txt'
# §2.6 second check (run_o12.sh), HS=3:2000,4:2000,...,15:2000,2:2000
nice -n 10 bash -c 'ulimit -v 3000000; ./mslopes29 --families v20a.fam --H $HS --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --verify 2000 --depth 2 --maxfam 300'
#   v20c: same ref; v20b, v22: ref "1,3,0,-1;-1,0,1,1;-1,0,0,-1"; u18a: "1,-1,0,-1;-1,0,-3,1"; r325: "-1,0,-1,1;-1,0,0,-1;1,0,1,-1;-1,1,0,1"
# §2.5-2.7 exact enumerator, primitive check, A_m test
cd /home/user/ac-conjecture-proof
for f in u18a v20a v20b v20c v22 r325; do python3 -B experiments/round29_bridges_tmsol.py $B/$f.fam; done
python3 -B experiments/round29_bridges_tmsol.py $B/u18a.fam --widen 2 ; python3 -B experiments/round29_bridges_tmsol.py $B/v20a.fam --mmax 40
for f in u18a v20a v20b v20c v22 r325; do python3 -B experiments/round29_bridges_primcheck.py $B/$f.fam; done
for t in "3 2" "5 2" "7 2" "4 3" "5 3" "7 5"; do python3 -B experiments/round29_bridges_amtest.py $t 12 5000 7 7; done
# §3.1 anatomy
python3 -B experiments/round29_bridges_anatomy.py certificates/round28_finiteness_e59_escape_0.json certificates/round28_finiteness_e120_escape_0.json certificates/round28_finiteness_e334_escape_{0,1,2}.json
# §3.2-3.3 closed searches (each < 1 GB, < 2 min) and censuses
cd $B
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --source xxxYXXY,xYxYxYYYYY --cap 21 --store 23 --prodcap 33 --ref "1,1,0,-1;-1,0,0,-1" --stop-infinite --save e59_c21.ckpt'
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --source xxxYYYY,xyxyxyxYXYXYXY --cap 26 --store 28 --prodcap 38 --ref "0,1,1,0;-1,0,0,-1" --stop-infinite --save e120_c26.ckpt'
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --source xxyXXyXXy,xxxxxYYYYYYYY --cap 30 --store 32 --prodcap 42 --ref "-1,0,0,-1" --stop-infinite --save e334_c30.ckpt'
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --source xxxyXXy,xyyyyyyxYYY --cap 30 --store 32 --prodcap 42 --ref "1,-1,0,-1;-1,0,-3,1" --save u18a_c30.ckpt'
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --source xxxxYXXXY,xyyyxYYYYYY --cap 32 --store 33 --prodcap 44 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --save v20a_c32.ckpt'
#   (minimal caps: rerun the first three with cap-1 and store/prodcap shifted accordingly: no escape)
for c in e59_c21:21 e120_c26:26 e334_c30:30 u18a_c30:30 v20a_c32:32; do python3 -B /home/user/ac-conjecture-proof/experiments/round29_bridges_ckptlist.py ${c%%:*}.ckpt ${c##*:}; done
./r26junc --ckpt u18a_c30.ckpt --lmax 30 --ref "1,-1,0,-1;-1,0,-3,1"; ./r26junc --ckpt v20a_c32.ckpt --lmax 32 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1"
# §4 Lean
export PATH=$HOME/.elan/bin:$PATH; cd /home/user/ac-conjecture-proof/lean; nice -n 10 lake env lean ACResearch/Round29/BridgesAm.lean
```
The r25orb flag names follow the usage line of `experiments/round25_c4_orbit.cpp`. If a flag is spelled differently there, the parameters above (source, cap, store, prodcap, ref) are the ones recorded in the first line of each output in `results/round29_bridges_closed_runs.txt`.

## 7. Leads for Round 30
1. **Bridge lemma for torus-dominated classes (the only open layer for U₁₈ᵃ, V20a/b/c, V22).**
   - In the closed components of U₁₈ᵃ and V20a, every state up to base+8 resp. base+10 has a frozen T(2,·) relator. Try to prove that a non-torus excursion from a T(2,P) family must first pass through a Whitehead-minimal non-torus relator of bounded type, using the same Ḡ-geometry as Theorem A_m applied to the *frozen* relator's quotient. Then show that relators of that type only occur at bounded length.
   - The escaping classes use hubs X^aY^b x^{a−1}y next to T(3,4). Classify the hubs adjacent to T(2,P) families. If there are none of low length, that is the lemma's seed.
2. **Exact (L1) and (L2) for the other candidates.** Implement cusp-class lifting in `round29_bridges_tmsol.py` and run the exact T(m,·) computation on all 57 families of C4, and uniformly in c on the infinite F(4,1,c+1,c) family. The bounds in §2.4 are uniform, so a parametric version looks feasible.
3. **Push closed searches and formalise the tree part.**
   - Extend the closed searches of V20a (now 39) and U₁₈ᵃ (now 34) toward the key-length limit of the r25 engine, and record non-torus density by length. That is the quantity Conjecture B is about.
   - Formalise Theorem A/A_m's Bass–Serre case analysis once a tree library is available. The group-theoretic steps are already in Lean.
