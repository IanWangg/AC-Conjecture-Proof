# Round 25 — towers track: AK(3) is AC-trivial in ⟨x,y | (xyxy⁻¹x⁻¹y⁻¹)⁶⟩ and in ⟨x,y | (y⁻¹x³yx⁻⁴)⁴⟩ (new, each replayed by three checkers); the cyclic engine finds no AK(3) path in Q₈ up to cap 28 (10.8 million orbits, exhausted); a proved girth/peak dichotomy says exactly what Qₙ for large n can add; exact AC distances in quotient towers (2-groups, p-central quotients, PSL₂ congruence towers to level p⁴) show no separation between AK(3) and AC-trivial controls, and congruence towers with an elliptic generator stop at the distances of a virtually free group; no disproof

Date: 2026-12-13. Researcher slug `towers`. All files of this track are new (list in §7).

## Summary

**No disproof of the Andrews–Curtis conjecture is claimed.** Nothing in this report is an AC invariant. Finite-search failures below are statements about one search engine at one cap, not obstructions.

1. **Two new closed quotients (computed, each replayed by three independent checkers).** AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹) is AC-equivalent to (x, y) in two hyperbolic one-relator groups with torsion.
   - G_{b,6} = ⟨x,y | b⁶⟩, where b = xyxy⁻¹x⁻¹y⁻¹ is AK(3)'s own braid coordinate. Round 24 had found no path up to cap 22. The new symmetry-reduced engine finds one at cap 24 (20 cyclic steps, 1,319,225 orbits). Certificate `certificates/round25_towers_ak3_b6.json`: 170 moves, 512 research-e instructions, two relator substitutions, raw peak 42.
   - G_{c,4} = ⟨x,y | c⁴⟩, where c = y⁻¹x³yx⁻⁴ is AK(3)'s BS(3,4) class coordinate. Round 24 had left c^m open for m ≥ 4. A path appears at cap 24 (14 steps, 567,615 orbits). Certificate `certificates/round25_towers_ak3_bs4.json`: 125 moves, 360 instructions, raw peak 37.

   Both certificates replay in `round24_coordinator_quotient_replay.py`, `round24_quotients_verify.py` and `round24_quotients_replay3.py`. With Pride's theorem (external) and D Lemma D6 (as in Round 24 Theorem 4), **no surjection onto ⟨x,y | b⁶⟩ or onto ⟨x,y | c⁴⟩ obstructs AK(3)** (Corollaries 2.2, 2.5). The b⁶ case closes the j = 3 term of Round 24's residual chain ⟨x,y | b^{j!}⟩.
2. **Q₈ = ⟨x,y | [x,y]⁸⟩ (computed, finite).** The engine works on orbits under the 8 signed letter permutations and uses run-based Dehn reduction (Newman). It found no path from AK(3) up to cap 24 (197,870 orbits), cap 26 (1,550,352), cap 27 (5,702,986) and cap 28 (10,808,833 orbits, BFS depth 151, 22 minutes). Each component was enumerated completely. A cap-29 run (estimated ≥ 4·10⁷ orbits) was started and stopped: under the shared load it could not finish within the 90-minute limit. Q₉, Q₁₀, Q₁₁, Q₁₂ have no path up to cap 26: each component has exactly 1,284,411 orbits, the same number as F itself. ⟨x,y | b⁷⟩ has no path up to cap 26 (2,568,822 orbits under a 4-element symmetry group, exactly twice F's D8-orbit count), nor up to cap 27 (12,502,698 orbits) or cap 28 (26,008,346 orbits). ⟨x,y | (x³y⁻⁴)⁵⟩ and ⟨x,y | (y⁻¹x³yx⁻⁴)⁵⟩ have no path up to cap 26 (5,149,269 and 5,134,744 orbits under a symmetry group of order 2). The engine is validated against Round 24: identical counts for F, Q₆ and Q₇, and the Q₇ path is re-found 16× faster. That path compiles to a 233-move certificate (645 instructions, fewer than Round 24's 676) that replays in all three checkers.
3. **Qₙ against F, quantified (proved).** *Theorem A.* In ⟨x,y | Rᵐ⟩ (m ≥ 2, R cyclically reduced and not a proper power), every nonempty reduced word that is trivial has length ≥ m|R|. Equality holds exactly for cyclic permutations of R^{±m}. This follows from Newman's spelling theorem by a minimal-counterexample argument. So Qₙ has girth exactly 4n, and its Cayley ball of radius 2n−1 is isomorphic to F's. *Proposition B* (lifting) and *Corollary C* (peak dichotomy) hold for every marked quotient G of F with girth γ ≥ 2|U| + 3. Let p_G(U) be the least possible maximum total length (geodesic lengths in G) along an instruction path from U to the basis. Then **p_G(U) ≥ min(p_F(U), ⌊(γ−1)/2⌋)**, with equality p_G(U) = p_F(U) whenever p_G(U) ≤ ⌊(γ−3)/2⌋. For Qₙ (n ≥ 8 for AK(3)): p_{Qₙ}(U) ≥ min(p_F(U), 2n−1). With the repository's independently verified cyclic cap-32 result, **every marked quotient G of F with girth γ ≥ 29 has p_G(AK(3)) ≥ min(33, ⌊(γ−1)/2⌋)**. Consequences: AK(3) is AC-trivial ⇔ sup_n p_{Qₙ}(AK(3)) < ∞. Round 24's "length-growth conjecture" for Qₙ is therefore *equivalent* to non-triviality of AK(3), not merely sufficient for it. Searches in Qₙ at engine caps ≤ 2n are literally searches in F. For n ≥ 17, any Qₙ route needs peak ≥ 33. What large n can add is only the ability to use relator runs of length ≥ 2n+1 (§2.6).
4. **Quantitative towers (computed; the level-1 and 2-group values by two or three independent implementations, the higher congruence levels by one, with consistency checks in §3.1 and §3.6).** Exact AC distances were computed in the following towers, with research-e's letter-conjugation instructions (d) and, where full BFS was feasible, with arbitrary conjugators (d*):
   - research-e's 2-group chain P_c^{(2)}, c ≤ 6 (order up to 2³⁰);
   - P_c^{(3)}, c ≤ 4;
   - the lower exponent-p central quotients (p = 2, c ≤ 3; p = 3, c ≤ 2);
   - PSL₂ congruence towers of Q₈ (17, 289, 4913, 83521) and of Q₇ (13, 169, 2197, 28561), in nine markings with an elliptic generator and three generic ones (§3.6).

   The pairs were AK(3), C4, the frontier pairs, and 116 AC-trivial controls with replayed trivializations (110 distinct length-13 classes). The values for AK(1), AK(2), AK(3), MS(3) reproduce research-e's table wherever it was exact. **New: d_{P₆^{(2)}}(AK(3)) = 13 exactly** (research-e had ≥ 13). **No separation.** The AC-trivial AK(2), which has d_F ≥ 15, tracks AK(3) along the whole 2-group chain (2,4,5,8,8,12 against 1,3,5,9,11,13). The AC-trivial control (xyxyyyy, XYxyxyy) equals AK(3) at c = 5. Trivial controls grow as fast as AK(3) along 17 → 289, e.g. 7 → 11 against 8 → 10. Across the 2,556 classes of unimodular length-13 pairs, the 110 trivial controls have the same mean distance as the whole population in every group (§3.5). AK(3) falls in the extreme upper tail in a few groups. In the PSL₂ cases this has a word-level explanation: φ(x)³ = 1 makes φ(x³y⁻⁴) a pure power of φ(y), and in one image it is trivial. It is not an AC phenomenon.

   **New structural finding (proved + computed).** All ten PSL₂ markings produced by the enumeration have tr φ(x) ∈ {0, 1}. So every level of their congruence towers is a marked quotient of ℤ/2∗ℤ or ℤ/3∗ℤ (Proposition 3.1, with a Lean-checked core). AK(3) is AC-trivial in those groups (Round 24), so these towers are uniformly bounded. Computed: at level 3 all nine towers coincide, for all 14 pairs tested, with the exact distances in ℤ/2∗ℤ, ℤ/3∗ℤ or ℤ/3∗ℤ/3 (d_{ℤ/2∗ℤ}(AK(3)) = 9, d_{ℤ/3∗ℤ}(AK(3)) = 10). These come from a new free-product BFS, checked against faithful matrix models, and the shortest paths are replayed by an independent checker. The growth from level 17 to 289 is convergence to a virtually free group, after which it stops. Generic markings keep growing to the state cap (≥ 14 at level 4), but the AC-trivial AK(2) grows with AK(3), and the controls stop at their exact free distances d_F ∈ {5, …, 11} (computed with two implementations). A Q₇ tower, where AK(3) has d ≤ 645 at every level, cannot be told apart from a Q₈ tower at levels ≤ 4.
5. **Theory (proved).** No function that is monotone along AC moves can separate anything inside a finite quotient (Lemma 4.1). The only quantitative mechanism is the distance, and it is bounded by the eccentricity of the basis. Along residual towers the distances increase to d_F (research-e Theorem 1; an explicit rate via Proposition B). Along quotients of any group in which U is already known trivial they are uniformly bounded; this round adds the bounds 512 for quotients of ⟨x,y | b⁶⟩, 360 for quotients of ⟨x,y | c⁴⟩ and 645 for quotients of Q₇. It also adds 9 and 10 (computed exact distances) for all quotients of ℤ/2∗ℤ and ℤ/3∗ℤ. These cover every marked PSL₂(R)-quotient with tr φ(x) ∈ {0, 1} (Proposition 3.1). With arbitrary conjugators they are bounded along nilpotent, metabelian and congruence towers (TH06, external). The tower question is exactly the question whether d_F(AK(3)) is finite: no more, no less.

## 1. Conventions and labels

- F = F(x,y). Lowercase x, y; uppercase X = x⁻¹, Y = y⁻¹. AK(3) = (xxxYYYY, xyxYXY). C4 = (xxxxyXy, xyyyxYY). The other named pairs (AK(1), AK(2), AK(4), MS(3), C3, P1, P2, and the known-trivial K9pm, K10bs, K12w, K12t, K17bs from repository certificates) are listed in `results/round25_towers_presentations.txt`.
- **Instructions** (research-e): invert u₀ or u₁; swap; u₀ ← u₀u₁^{±1}; u₁ ← u₁u₀^{±1}; u_i ← g⁻¹u_ig for g ∈ {x, X, y, Y}. That makes 15 instructions, closed under inverses. For a marked quotient φ: F ↠ Q, **d_Q(U)** is the distance from φ(U) to φ(x,y) in this graph on Q². **d*_Q(U)** uses the 7 Nielsen instructions plus u_i ← g⁻¹u_ig for arbitrary g ∈ Q, as one move. **dmin** is the minimum of d over all rotations and inversions of each coordinate and both orders (a class function of the pair of cyclic words).
- **Cyclic engine** (Round 24): a state is an unordered pair of cyclic words up to rotation and inversion. A move replaces A by the Dehn-reduced cyclic reduction of rot(A,i)·rot(B^{±1},j). The cap bounds the total cyclic length. A hit is a primitive coordinate (with |det| = 1). This is the rotation-product sub-menu of the repository's geometric menu: in F its cap-22 component has 257,488 cyclic pairs, against research-n's 258,032 with bridges.
- Labels: **proved** (proof here), **computed** (exact computation; reproduction command in §6), **external** (citation), **conjectured**.

## 2. Q₈ and the remaining small one-relator quotients

### 2.1 The engine (`experiments/round25_towers_qsearch.cpp`)

It is derived from `round24_quotients_fast.cpp`, with the same state space, move set and hit criterion. It differs in three ways.

1. **Run-based Dehn reduction for any S = Rᵐ.** A maximal cyclic run that is a subword of (S^{±1})^∞ at some phase, with length ≥ K₀ = ⌊|S|/2⌋+1, is replaced by the inverse of its complement. The longest run is chosen, with ties broken by the canonical word; the counter `ties` is 0 in every run reported. Every replacement is an identity in the group. By Newman's spelling theorem the greedy rule decides the word problem; soundness needs no theorem, since the certificate verifier re-checks every substitution by free reduction.
2. **Symmetry reduction.** States are orbits under a group D of signed letter permutations that maps S to a cyclic permutation of S^{±1}. All 8 for [x,y]ⁿ. For bᵐ only the 4-element group {id, x↔y, (x,y)→(X,Y), (x,y)→(Y,X)}. For (x³y⁻⁴)ᵐ and (y⁻¹x³yx⁻⁴)ᵐ a group of order 2. The groups are found automatically (`auto`). Such a σ is an automorphism of the quotient preserving primitivity, so orbit search is exact. A hit gives a path from some σ(start). It is transported back to the literal start by composing the inverse symmetries along the path, and printed as a literal cyclic path that the Round 24 builder re-derives step by step.
3. **Cancellation-first products.** When no Dehn step can fire (maxrun(A)+maxrun(B)+1 < K₀), the free and cyclic cancellation of each rotation pair is computed first. Products exceeding the cap are skipped without being formed. Cuts that only re-create the same cyclic word are skipped. `SLOW=1` switches to the reference enumeration; both modes give identical layer counts (validation below).

**Validation (computed).** Literal (`none`) and D8 runs reproduce Round 24 exactly:
- F at cap 22: 257,488 states in both modes;
- Q₇ at cap 22: 260,664 states literal, 32,692 orbits under D8, in both modes;
- Q₆ at cap 22: identical per-layer counts; both modes hit at 19 steps, and the state counts at the hit (157,708 slow, 150,731 fast) differ only through insertion order within the last layer.

Q₇ at cap 24 is exhausted with 201,546 orbits (Round 24: 1,610,188 literal states). Q₇ at cap 26 hits at 26 steps after 1,243,969 orbits and 174 s; Round 24 needed 9,459,967 states and 2,854 s. The transported literal path compiles with `round24_quotients_cert.py --n 7` into `certificates/round25_towers_ak3_Q7_symm.json`: 233 moves (INV 56, RMUL 55, CONJ 120, QSUB 2), 645 instructions, raw peak 45. It replays OK in all three checkers. This validates the symmetry transport.

### 2.2 Coverage (computed; all runs exhausted their component unless a hit is shown)

| group | relator | symmetry | cap | result | orbits | BFS depth | time |
|---|---|---|---:|---|---:|---:|---:|
| F (engine with m = 20, K₀ = 41 > cap) | — | D8 | 22 / 24 / 26 / 27 | no primitive | 32,295 / 197,870 / 1,284,411 / 4,646,370 | 35 / 67 / 83 / 106 | 2.5 / 17 / 120 / 528 s |
| Q₇ | [x,y]⁷ | D8 | 24 | no path | 201,546 | 67 | 23 s |
| Q₇ | [x,y]⁷ | D8 | 26 | **hit**, 26 steps | 1,243,969 | — | 174 s |
| **Q₈** | [x,y]⁸ | D8 | 24 | no path | 197,870 (= F) | 67 | 15 s |
| **Q₈** | | D8 | 26 | no path | 1,550,352 | 98 | 181 s |
| **Q₈** | | D8 | 27 | no path | 5,702,986 | 111 | 717 s |
| **Q₈** | | D8 | 28 | no path | 10,808,833 | 151 | 1,344 s |
| Q₈ | | D8 | 29 | stopped (not completed) | — | — | — |
| Q₉, Q₁₀, Q₁₁, Q₁₂ | [x,y]ⁿ | D8 | 26 | no path | 1,284,411 each (= F) | 83 | 88–121 s |
| ⟨b⁶⟩ | (xyxYXY)⁶ | order 4 | 22 | no path | 64,590 (= 2× F's D8 count) | 44 | 7 s |
| **⟨b⁶⟩** | | order 4 | 24 | **hit**, 20 steps | 1,319,225 | — | 155 s |
| ⟨b⁷⟩ | (xyxYXY)⁷ | order 4 | 24 / 26 | no path | 395,740 / 2,568,822 (= 2× F) | 75 / 92 | 40 / 151 s |
| ⟨b⁷⟩ | | order 4 | 27 | no path | 12,502,698 (2× F would be 9,292,740) | 116 | 1,093 s |
| ⟨b⁷⟩ | | order 4 | 28 | no path | 26,008,346 | 153 | 2,244 s |
| ⟨a⁵⟩ | (xxxYYYY)⁵ | order 2 | 24 | no path | 791,470 | 76 | 33 s |
| ⟨a⁵⟩ | | order 2 | 26 | no path | 5,149,269 | 93 | 342 s |
| **⟨c⁴⟩** | (YxxxyXXXX)⁴ | order 2 | 24 | **hit**, 14 steps | 567,615 | — | 34 s |
| ⟨c⁵⟩ | (YxxxyXXXX)⁵ | order 2 | 24 / 26 | no path | 790,390 / 5,134,744 | 68 / 84 | 68 / 299 s |

"= F" means the orbit count equals the F engine's count at the same cap (and symmetry group). Equal counts are consistent with the relator never firing; equality of the sets themselves was not checked. Below cap 2n+1 it is a theorem (Proposition E).

**Coverage statement for Q₈ (computed).** Every cyclic state reachable from AK(3) by rotation-product moves with Dehn reduction in Q₈, without exceeding total cyclic length 28, was enumerated as one of 10,808,833 D8-orbits (BFS depth 151). None has a primitive coordinate with |det| = 1, and no product reduced to the empty word. This does not exclude paths through longer states, or paths using bridged products (conjugators that are not rotations), at the same cap.

**Why not bidirectional?** At a fixed cap the AK(3) component is finite. A negative answer requires enumerating one whole component, and AK(3)'s is far smaller than the basis component, which contains every AC-trivial pair below the cap. Bidirectional search only shortens the time to a hit. The 8× symmetry reduction made disk-backed tables unnecessary: the cap-28 run used about 0.3 GB (220 MB resident measured at 7.9 million orbits).

### 2.3 AK(3) in ⟨x,y | b⁶⟩ and in ⟨x,y | c⁴⟩

**Theorem 2.1 (computed; replayed by three checkers).** In G_{b,6} = ⟨x,y | (xyxy⁻¹x⁻¹y⁻¹)⁶⟩ the pair (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹) is AC-equivalent to (x, y).

*Certificate.* `certificates/round25_towers_ak3_b6.json` (format round24-quotient-ac-v1): 170 moves (INV 40, RMUL 45, CONJ 83, QSUB 2), 21-state cyclic path, raw peak 42. Replays:
- `round24_coordinator_quotient_replay.py`: OK, 170 moves, final (x, y);
- `round24_quotients_verify.py`: OK, both QSUB steps differ from the current word by a single relator conjugate;
- `round24_quotients_replay3.py`: OK.

The path is the engine's transported literal path, compiled by Round 24's generic builder `round24_quotients_cert_gen.py --R xyxYXY --m 6`.

**Corollary 2.2 (proved from Theorem 2.1 and external results).** No surjection of F onto ⟨x,y | b⁶⟩ obstructs AK(3). *Proof.* b is cyclically reduced and not a proper power. It is not primitive, because F/⟨⟨b⟩⟩ ≅ B₃ is not ℤ. By Pride's theorem every generating pair of ⟨x,y | b⁶⟩ is Nielsen-equivalent to (x̄, ȳ), so every surjection is π∘α with α ∈ Aut(F). The Aut(F)-closure of AK(3)'s AC class (D Lemma D6, used in the same way in Round 24 Theorem 4) reduces to α = id. ∎

**Corollary 2.3 (proved from the certificate).** For every group Q generated by a, b with (aba b⁻¹a⁻¹b⁻¹)⁶ = 1, finite or not, d_Q(AK(3)) ≤ 512. Here 512 counts INV and RMUL moves plus conjugator letters; QSUB moves are identities. Likewise d_Q(AK(3)) ≤ 645 for every quotient of Q₇, improving Round 24's 676.

Round 24's residual chain ⟨x,y | b^{j!}⟩ has trivial intersection, and AK(3) is AC-trivial iff d stays bounded along it (Round 24 §10, from research-e Theorem 1). Its terms j ≤ 3 are now closed: m = 1, 2 by Round 24 and m = 6 here.

**Theorem 2.4 (computed; replayed by three checkers).** In G_{c,4} = ⟨x,y | (y⁻¹x³yx⁻⁴)⁴⟩ the pair AK(3) is AC-equivalent to (x, y).

*Certificate.* `certificates/round25_towers_ak3_bs4.json`: 125 moves (INV 24, RMUL 31, CONJ 68, QSUB 2), 15-state cyclic path, 360 instructions, raw peak 37. Replays:
- `round24_coordinator_quotient_replay.py`: OK;
- `round24_quotients_verify.py`: OK, two single-relator QSUB steps;
- `round24_quotients_replay3.py`: OK.

It was compiled by `round24_quotients_cert_gen.py --R YxxxyXXXX --m 4` from the engine's path at cap 24 (`qs YxxxyXXXX 4 24 auto`, symmetry group of order 2, 567,615 orbits, 14 steps).

**Corollary 2.5 (proved from Theorem 2.4 and external results).** No surjection of F onto ⟨x,y | c⁴⟩ obstructs AK(3), and d_Q(AK(3)) ≤ 360 for every quotient Q of it. *Proof.* As in Corollary 2.2: c is cyclically reduced, not a proper power, and not primitive, since F/⟨⟨c⟩⟩ ≅ BS(3,4) is not ℤ. Then apply Pride's theorem and D Lemma D6. ∎

Round 24 closed c^m for m ≤ 3; m = 4 is new. All c^m with m ≥ 5 remain open, including the j = 3 term c⁶ of the residual chain ⟨c^{j!}⟩.

### 2.4 Theorem A: the girth of ⟨x,y | Rᵐ⟩

**Theorem A (proved; uses Newman's spelling theorem, external).** Let G = ⟨x,y | S⟩ with S = Rᵐ, m ≥ 2, R cyclically reduced and not a proper power, and put L = |S| = m|R|. If w is a nonempty freely reduced word with w = 1 in G, then |w| ≥ L. Equality holds iff w is a cyclic permutation of S or S⁻¹.

*Newman's spelling theorem* (B. B. Newman 1968; Lyndon–Schupp IV.5.5) says such a w contains a subword s of a cyclic permutation of S^{±1} with |s| > (m−1)|R|.

*Proof.* Let w be a nonempty reduced word with w = 1 in G, of minimal length, and suppose |w| < L. By Newman, w = u s v where s is a subword of a cyclic permutation S′ of S^{±1} and |s| > (m−1)|R| = L − |R| ≥ L/2 (since m ≥ 2). Write S′ = s t, so s = t⁻¹ in G and |t| = L − |s|. Then w′ = u t⁻¹ v equals 1 in G and |w′| ≤ |w| − |s| + |t| = |w| + L − 2|s| < |w|. By minimality, w′ freely reduces to the empty word. So v = t u⁻¹ in F, and w = u s t u⁻¹ = u S′ u⁻¹ in F. A conjugate of the cyclically reduced word S′ has reduced form p S″ p⁻¹ with S″ a cyclic permutation of S′ and no cancellation, so its reduced length is L + 2|p| ≥ L. This contradicts |w| < L.

If |w| = L, the same construction gives |w′| < L. By the first part, w′ is freely trivial, so w = p S″ p⁻¹ with L + 2|p| = L. Hence p is empty and w = S″. ∎

**Corollary A.1 (proved).** Let γ(G) be the girth of a marked quotient G (the least length of a nonempty reduced word in the kernel). Then:
- γ(⟨x,y | Rᵐ⟩) = m|R|; in particular γ(Qₙ) = 4n and γ(⟨x,y | bᵐ⟩) = 6m.
- If 2r + 1 < γ, the radius-r Cayley balls of G and F are isomorphic as labelled graphs. For Qₙ this holds for r ≤ 2n − 1, and fails at r = 2n, where the two halves of a cyclic conjugate of [x,y]ⁿ represent the same element.
- Reduced words of length ≤ γ/2 are geodesic in G. Those of length < γ/2 are its unique geodesic representatives.

*Proof.* Two reduced words of length ≤ r for the same element differ by a trivial word of reduced length ≤ 2r < γ, hence agree. An edge g — ga inside the ball gives a trivial word of reduced length ≤ 2r + 1 < γ. Geodesy: if a reduced w with |w| ≤ γ/2 equals a shorter w′, then w w′⁻¹ is trivial of reduced length < γ, hence freely trivial. ∎

Round 24 §10 quoted the radius statement as "standard small cancellation, not checked here in detail". Theorem A proves it for every ⟨x,y | Rᵐ⟩.

### 2.5 Lifting and the peak dichotomy

For a marked quotient G and a pair P = (g₀, g₁) ∈ G², let T(P) = |g₀|_G + |g₁|_G (word lengths in G). For U ∈ F² with φ(U) in the basis component, **p_G(U)** is the minimum over instruction paths φ(U) = P₀, …, P_k = φ(x,y) of max_i T(P_i). In F, p_F(U) uses reduced lengths. Images of F-paths are G-paths and lengths do not increase, so p_G(U) ≤ p_F(U).

**Proposition B (lifting; proved).** Let γ = γ(G) and suppose 2P + 3 ≤ γ. Let P₀, …, P_k be an instruction path in G² with T(P_i) ≤ P for all i. Replace every coordinate by its unique geodesic word (Corollary A.1). The resulting pairs form an instruction path in F with the same instructions and the same T-values. If U is reduced with |u₀| + |u₁| ≤ P, the lift starts at U; the lift of φ(x,y) is (x, y).

*Proof.* Every coordinate has length ≤ P < γ/2, so geodesic words are unique and equal the reduced words. Let w(g) denote the geodesic word of g.
- Inversion and swap commute with taking w.
- Multiplication u₀ ← u₀u₁^{±1}: the free reduction v of w(g₀)w(g₁)^{±1} has length ≤ T(P_i) ≤ P and represents g₀′. So v·w(g₀′)⁻¹ is trivial in G with reduced length ≤ 2P < γ, hence v = w(g₀′).
- Conjugation by a letter a: v = red(a⁻¹w(g₀)a) has length ≤ P + 2, and v·w(g₀′)⁻¹ has reduced length ≤ 2P + 2 < γ.

The start and the end lift as stated, by Corollary A.1. ∎

**Corollary C (peak dichotomy; proved).** Let U be reduced and let G be a marked quotient with γ(G) ≥ 2|U| + 3, where |U| = |u₀| + |u₁|. Then

  p_G(U) ≥ min(p_F(U), ⌊(γ(G) − 1)/2⌋), and p_G(U) = p_F(U) whenever p_G(U) ≤ ⌊(γ(G) − 3)/2⌋.

For Qₙ with 4n ≥ 2|U| + 3 (n ≥ 8 for AK(3)): either p_{Qₙ}(U) = p_F(U), or p_{Qₙ}(U) ≥ 2n − 1. Hence U is AC-trivial ⇔ sup_n p_{Qₙ}(U) < ∞. The same holds along ⟨x,y | b^m⟩ (girth 6m, m ≥ 5 for AK(3)).

*Proof.* Put P* = ⌊(γ−3)/2⌋ ≥ |U|. If p_G(U) ≤ P*, take an optimal G-path. It lifts by Proposition B and starts at U, because |U| ≤ P*. So p_F(U) ≤ p_G(U) ≤ p_F(U). Otherwise p_G(U) ≥ P* + 1 = ⌊(γ−1)/2⌋. ∎

**Corollary D (AK(3); proved from external computation).** The repository's independently verified cyclic cap-32 component (539,705,143 signed orbits, no primitive coordinate; README, `research/round-14-independent-cyclic32.md`) covers arbitrary conjugating tails. So every ordinary AC trivialization of AK(3) reaches cyclic, hence raw, total length ≥ 33. Research-e's instruction paths are ordinary AC paths, so p_F(AK(3)) ≥ 33. Therefore:
- **p_G(AK(3)) ≥ min(33, ⌊(γ(G) − 1)/2⌋)** for every marked quotient G of F with γ(G) ≥ 29;
- p_{Qₙ}(AK(3)) ≥ min(33, 2n − 1) for n ≥ 8;
- p_{⟨b^m⟩}(AK(3)) ≥ min(33, 3m − 1) for m ≥ 5.

Any finite or infinite quotient in which AK(3) has a route with peak ≤ 32 must have a relation of length ≤ 66. Using only research-e's free bound (raw peak ≥ 21), one gets min(21, 2n−1) independently of the cyclic data.

**Remark (distances).** Each instruction maps T to at most 2T + 2. So a G-path of length k from φ(U) has T ≤ (|U|+2)·2^k, and Proposition B gives d_G(U) ≥ min(d_F(U), k + 1) whenever 2(|U|+2)·2^k + 3 ≤ γ. This shows d_{Qₙ}(U) → d_F(U) as n → ∞, but the rate is logarithmic and useless numerically.

### 2.6 What Qₙ for large n can and cannot add

**Proposition E (engine; proved).** At cap N ≤ 2n, the Qₙ engine is the F engine. Every candidate product has length ≤ N < K₀ = 2n+1, so no Dehn step can fire, and the hit criterion is the same.

- **Cannot.** For n ≥ 17, a Qₙ instruction path from AK(3) needs peak ≥ 33 (Corollary D), the regime where F itself is uncharted. Every Qₙ-engine search at cap ≤ 2n is an F-search, and no new information can appear before the relator can act, on runs of length ≥ 2n+1. Computed: the coincidence extends well beyond 2n in practice. Q₈ has F's orbit count at caps 22 and 24 (2n = 16); Q₉–Q₁₂ have it at cap 26; ⟨b⁷⟩ has twice F's D8 count (it uses a 4-element group) at cap 26 (K₀ = 22). The first caps where the counts differ are 22 for Q₇, 26 for Q₈, 24 for ⟨b⁶⟩ and 27 for ⟨b⁷⟩ (exactly 2× F at cap 26; 12,502,698 against 2 × 4,646,370 at cap 27). That is roughly 3n for Qₙ. The pattern is observed, not proved.
- **Can.** (i) Exactly the relator moves on runs ≥ K₀: Q₇ (cap 26), ⟨b⁶⟩ (cap 24) and ⟨c⁴⟩ (cap 24) were closed by paths that use the relator twice each. (ii) Along n = j!, the Qₙ form a residual chain of hyperbolic groups converging to F. By Corollary C the peak of AK(3) in Qₙ equals the free peak whenever the latter is ≤ 2n − 2, and by the Remark d_{Qₙ} → d_F. So an *unbounded* family of Qₙ answers the original question, but each single Qₙ with n large is as hard as F below radius 2n. An obstruction can only live in small n. Q₂, …, Q₇ are not obstructions (Round 24); Q₈ is open beyond cap 28.

## 3. Quantitative towers

### 3.1 Tools and validation (computed)

- `experiments/round25_towers_fgbfs.cpp`: enumerates a finite group Q = ⟨a,b⟩ given by Magnus truncations, 2×2 matrices mod N, or permutations. It builds the multiplication table and runs two exact BFS over all of Q² from (a,b): d (15 instructions) and d* (Nielsen moves plus conjugation by any element, via conjugacy-class marks). It prints eccentricities, distance histograms, d and d* for the given pairs, and optionally (LENSTAT) dmin over all unimodular cyclic-word pairs of a given total length.
- `experiments/round25_towers_fgcheck.py`: independent Python second implementation (dict BFS over the component).
- `experiments/round25_towers_bidir.cpp`: bidirectional BFS for P_c^{(2)}, c ≤ 6, with bit-parallel GF(2) arithmetic on 128-bit words and research-e's Lemma 6 for certified lower bounds.
- `experiments/round25_towers_bidir2.cpp`: generic bidirectional BFS for Magnus truncations mod p and for 2×2 matrices mod N < 2³¹, with open addressing.
- `experiments/round25_towers_freeprod.cpp` (§3.6): bidirectional BFS on normal forms in ⟨x,y | xᵐ, yᵏ⟩, including F for m = k = 0.

Agreement checks (computed; `round25_towers_tables.py … checks`):
- fgbfs = fgcheck on lpq(2,3), lpq(3,2) and all four PSL₂(13) images. A Python check of one PSL₂(17) image (6·10⁶ pairs) was stopped for lack of CPU under the shared load; the PSL₂(17) values are cross-checked by bidir2 instead (next item);
- fgbfs = bidir2 on P₄^{(2)}, P₃^{(3)}, PSL₂(13) (1,1,7), and all six PSL₂(17) images (bidir2 at level 1, from different conjugate matrices produced by `round25_towers_lift.py 17 1 …`);
- bidir = bidir2 on P₄^{(2)}, P₅^{(2)}, P₆^{(2)}.

Research-e's mod-2 values (P_c^{(2)}) are reproduced for AK(1), AK(2), AK(3), MS(3) at every c ≤ 6 where research-e is exact (c = 6: 8, 12, ·, 11). At c = 6 the AK(3) entry is new: **13 exactly** (radii 6+6, 2,179,470 states; research-e reported ≥ 13 at its state cap). Research-e's integral nilpotent tower is a different tower and is not compared.

### 3.2 The towers

- **P_c^{(2)}** (research-e's explicit 2-group chain; orders 2^2, 2^5, 2^7, 2^13, 2^19, 2^30) and **P_c^{(3)}** (3^2, 3^3, 3^7, 3^10): the image of F in the units of F_p⟨X,Y⟩/(deg > c). Residual chains.
- **Lower exponent-p central quotients** F/λ_{c+1}(F) (GAP `EpimorphismPGroup`): orders 2^2, 2^5, 2^10 for p = 2 (c ≤ 3) and 3^2, 3^5 for p = 3 (c ≤ 2). Full BFS on (2,4) (order 2^18) and (3,3) (3^10) was not feasible.
- **Congruence tower of Q₈.** Every 2-generated PSL₂(F_q) image of F with [a,b] of order 8 is a quotient of Q₈. With tr[a,b] = ζ + ζ⁻¹, ζ of order 16 (q = 17, c = 5), `round25_towers_psl2pairs.py` enumerates the Fricke triples (t₁, t₂, t₃) with t₁² + t₂² + t₃² − t₁t₂t₃ − 2 = c. This gives six images: traces (0,3,7), (0,4,5), (1,1,8), (1,1,10), (1,5,11), (1,6,11). `round25_towers_lift.py` Hensel-lifts each triple, with the Teichmüller lift of ζ, to ℤ/289 and verifies [a,b]⁸ = −I. Since the eigenvalues of [a,b] are distinct mod 17, x ↦ a, y ↦ b is a surjection of Q₈ onto ⟨a,b⟩ ⊂ PSL₂(ℤ/289), all of PSL₂(ℤ/289) by the standard lifting lemma for p ≥ 5. These are levels 1 and 2 of the 17-adic congruence tower; §3.6 continues to levels 3 and 4.
- **PSL₂(F₁₃) images of Q₇** (ζ of order 14), traces (0,3,3), (1,1,7), (1,6,7), (3,3,9).

### 3.3 Controls (computed; certificates replayed by the repository's strict checker)

- CTRL0–CTRL5 (`round25_towers_controls.py --seed 25 --count 6`): total lengths 13, 13, 14, 13, 13, 13; all coordinates non-primitive and of length ≥ 4. Trivializations have 83, 23, 105, 165, 15 and 137 moves.
- T13_*: 1,000 seeded random AC walks (`--seed 2513 --count 1000 --exact 13`) give 110 distinct classes of total length exactly 13 under rotation, inversion, order and the 8 signed permutations.
- Every trivialization is written in `ordinary-ac-elementary-v1` form and replays in the repository's `experiments/elementary_verify.py`: 1,000 of 1,000 and 6 of 6. The distinct ones are stored in `results/round25_towers_controls13_distinct.json`.
- The repository's known-trivial pairs K9pm (xxxYYYY, xY), K10bs (xxyXY, yyxYX), K12w (xxYYY, xxxYYYY), K12t (xxyyy, yxxxyyy), K17bs (xxxyXXY, yxxxxyXXYX), and AK(1), AK(2), are further controls with known trivializations.

### 3.4 Tables (computed; `python3 experiments/round25_towers_tables.py results/round25_towers_tower_raw.txt`)

Entries are exact distances. "a/b" means d/d*; "—" means not computed. In the PSL table, "a/b ; c" means level-17 d/d* and level-289 d (the (1,1,10) image is lifted in §3.6; there it equals (1,1,8)). P_c^{(2)} columns c ≤ 4 and all P_c^{(3)} columns c ≤ 3 are full BFS (fgbfs). P₅^{(2)}, P₆^{(2)}, P₄^{(3)} and level 289 are bidirectional (bidir/bidir2), d only.

Exact d (research-e instructions) along P_c^{(2)} (orders 2^2, 2^5, 2^7, 2^13, 2^19, 2^30):

| pair | c=1 | c=2 | c=3 | c=4 | c=5 | c=6 |
|---|---:|---:|---:|---:|---:|---:|
| AK3 | 1 | 3 | 5 | 9 | 11 | 13 |
| AK2 | 2 | 4 | 5 | 8 | 8 | 12 |
| AK1 | 1 | 3 | 5 | 6 | 8 | 8 |
| MS3 | 1 | 4 | 4 | 6 | 9 | 11 |
| AK4 | 2 | 4 | 5 | 9 | 10 | — |
| C4 | 0 | 5 | 5 | 8 | 11 | 13 |
| C3 | 0 | 5 | 6 | 8 | 9 | — |
| P1 | 1 | 3 | 7 | 8 | 10 | — |
| P2 | 1 | 4 | 6 | 8 | 11 | 13 |
| K9pm | 1 | 3 | 3 | 8 | 8 | — |
| K10bs | 0 | 2 | 4 | 7 | 7 | 7 |
| K12w | 1 | 4 | 4 | 7 | 8 | — |
| K12t | 1 | 4 | 4 | 8 | 8 | — |
| K17bs | 1 | 1 | 4 | 6 | 7 | 7 |
| CTRL0 | 2 | 4 | 5 | 8 | 10 | 10 |
| CTRL1 | 2 | 4 | 5 | 5 | 5 | 5 |
| CTRL2 | 1 | 4 | 5 | 9 | 11 | 11 |
| CTRL3 | 2 | 4 | 5 | 8 | 8 | 8 |
| CTRL4 | 2 | 4 | 5 | 6 | 6 | 6 |
| CTRL5 | 2 | 4 | 5 | 7 | 9 | 10 |

Exact d along P_c^{(3)} (orders 3^2, 3^3, 3^7, 3^10):

| pair | c=1 | c=2 | c=3 | c=4 |
|---|---:|---:|---:|---:|
| AK3 | 3 | 3 | 8 | 10 |
| AK2 | 3 | 4 | 7 | 8 |
| AK1 | 2 | 2 | 6 | 6 |
| MS3 | 2 | 2 | 5 | 9 |
| AK4 | 2 | 2 | 9 | 10 |
| C4 | 3 | 4 | 5 | 10 |
| C3 | 3 | 4 | 7 | 9 |
| P1 | 3 | 5 | 5 | 9 |
| P2 | 3 | 4 | 5 | 10 |
| K9pm | 3 | 3 | 7 | 8 |
| K10bs | 0 | 2 | 7 | 7 |
| K12w | 2 | 2 | 6 | 8 |
| K12t | 1 | 1 | 7 | 8 |
| K17bs | 1 | 2 | 4 | 7 |
| CTRL0 | 2 | 3 | 9 | 9 |
| CTRL1 | 2 | 3 | 5 | 5 |
| CTRL2 | 3 | 4 | 8 | 9 |
| CTRL3 | 2 | 3 | 8 | 8 |
| CTRL4 | 1 | 2 | 6 | 6 |
| CTRL5 | 3 | 3 | 7 | 9 |

Exact d / d* in the lower exponent-p central quotients F/lambda_{c+1}(F) (p,c):

| pair | (2,1), order 4, ecc 2/2 | (2,2), order 32, ecc 5/5 | (2,3), order 1024, ecc 11/11 | (3,1), order 9, ecc 3/3 | (3,2), order 243, ecc 9/9 |
|---|---:|---:|---:|---:|---:|
| AK3 | 1/1 | 3/3 | 9/8 | 3/3 | 5/5 |
| AK2 | 2/2 | 4/4 | 8/7 | 3/3 | 5/5 |
| AK1 | 1/1 | 3/3 | 6/5 | 2/2 | 3/3 |
| MS3 | 1/1 | 4/4 | 6/6 | 2/2 | 5/5 |
| AK4 | 2/2 | 4/4 | 9/9 | 2/2 | 6/6 |
| C4 | 0/0 | 5/5 | 7/7 | 3/3 | 5/5 |
| C3 | 0/0 | 5/5 | 7/6 | 3/3 | 5/5 |
| P1 | 1/1 | 3/3 | 7/6 | 3/3 | 5/5 |
| P2 | 1/1 | 4/4 | 7/6 | 3/3 | 5/5 |
| K9pm | 1/1 | 3/3 | 7/7 | 3/3 | 6/6 |
| K10bs | 0/0 | 2/2 | 7/7 | 0/0 | 2/2 |
| K12w | 1/1 | 4/4 | 7/7 | 2/2 | 6/6 |
| K12t | 1/1 | 4/4 | 7/7 | 1/1 | 6/6 |
| K17bs | 1/1 | 1/1 | 5/4 | 1/1 | 2/2 |
| CTRL0 | 2/2 | 4/4 | 7/6 | 2/2 | 5/5 |
| CTRL1 | 2/2 | 4/4 | 5/5 | 2/2 | 5/5 |
| CTRL2 | 1/1 | 4/4 | 7/7 | 3/3 | 6/6 |
| CTRL3 | 2/2 | 4/4 | 7/6 | 2/2 | 5/5 |
| CTRL4 | 2/2 | 4/4 | 6/6 | 1/1 | 6/6 |
| CTRL5 | 2/2 | 4/4 | 6/5 | 3/3 | 4/4 |

PSL_2(F_17) images of Q_8 (level 1, exact d/d* by full BFS) and their lifts to PSL_2(Z/289) (level 2, exact d by bidirectional BFS):

| pair | (0,3,7): 17 / 289 | (0,4,5): 17 / 289 | (1,1,10): 17 / 289 | (1,1,8): 17 / 289 | (1,5,11): 17 / 289 | (1,6,11): 17 / 289 |
|---|---:|---:|---:|---:|---:|---:|
| AK3 | 8/5 ; 9 | 9/5 ; 9 | 5/3 ; — | 5/3 ; 5 | 8/4 ; 10 | 8/6 ; 10 |
| AK2 | 8/5 ; 8 | 8/5 ; 8 | 5/3 ; — | 5/3 ; 5 | 8/4 ; 9 | 6/5 ; 9 |
| AK1 | 6/5 ; 6 | 6/5 ; 6 | 5/4 ; — | 5/4 ; 5 | 6/3 ; 8 | 6/5 ; 6 |
| MS3 | 7/4 ; 8 | 8/5 ; 8 | 5/4 ; — | 5/4 ; 5 | 3/3 ; 11 | 5/4 ; 11 |
| AK4 | 9/4 ; — | 9/5 ; — | 5/4 ; — | 5/4 ; — | 7/3 ; — | 7/4 ; — |
| C4 | 7/4 ; 7 | 7/5 ; 7 | 5/4 ; — | 5/4 ; 5 | 7/5 ; 12 | 7/5 ; 10 |
| C3 | 8/4 ; — | 7/5 ; — | 6/5 ; — | 6/5 ; — | 8/5 ; — | 8/4 ; — |
| P1 | 6/3 ; — | 6/4 ; — | 5/2 ; — | 5/2 ; — | 5/4 ; — | 6/4 ; — |
| P2 | 7/4 ; 7 | 7/5 ; 7 | 5/3 ; — | 5/3 ; 5 | 8/5 ; 8 | 5/5 ; 8 |
| K9pm | 7/5 ; — | 7/5 ; — | 3/3 ; — | 3/3 ; — | 7/5 ; — | 6/4 ; — |
| K10bs | 4/4 ; 4 | 4/4 ; 4 | 7/5 ; — | 7/5 ; 7 | 7/4 ; 7 | 7/4 ; 7 |
| K12w | 6/5 ; — | 6/5 ; — | 2/2 ; — | 2/2 ; — | 6/5 ; — | 7/5 ; — |
| K12t | 7/5 ; — | 7/5 ; — | 1/1 ; — | 1/1 ; — | 7/5 ; — | 7/4 ; — |
| K17bs | 1/1 ; 1 | 1/1 ; 1 | 4/3 ; — | 4/3 ; 4 | 4/3 ; 4 | 4/3 ; 4 |
| CTRL0 | 5/3 ; 5 | 5/3 ; 5 | 8/5 ; — | 8/5 ; 8 | 8/3 ; 10 | 8/4 ; 10 |
| CTRL1 | 5/4 ; 5 | 5/5 ; 5 | 5/4 ; — | 5/4 ; 5 | 5/5 ; 5 | 5/5 ; 5 |
| CTRL2 | 8/5 ; 8 | 8/4 ; 8 | 7/4 ; — | 7/5 ; 7 | 7/5 ; 11 | 6/5 ; 9 |
| CTRL3 | 7/4 ; 7 | 7/4 ; 7 | 8/4 ; — | 8/4 ; 8 | 6/4 ; 8 | 6/4 ; 6 |
| CTRL4 | 4/4 ; 4 | 4/4 ; 4 | 2/1 ; — | 2/1 ; 2 | 6/5 ; 6 | 6/4 ; 6 |
| CTRL5 | 7/5 ; 7 | 7/5 ; 7 | 8/4 ; — | 8/4 ; 8 | 8/4 ; 10 | 7/4 ; 8 |

PSL_2(F_13) images of Q_7 (exact d/d*):

| pair | (0,3,3) | (1,1,7) | (1,6,7) | (3,3,9) |
|---|---:|---:|---:|---:|
| AK3 | 8/4 | 5/3 | 8/5 | 8/5 |
| AK2 | 8/5 | 4/3 | 8/4 | 7/4 |
| AK1 | 6/5 | 5/4 | 6/4 | 6/3 |
| MS3 | 7/4 | 5/4 | 7/5 | 8/4 |
| AK4 | 8/5 | 5/4 | 7/4 | 7/4 |
| C4 | 7/4 | 5/4 | 5/3 | 8/5 |
| C3 | 8/5 | 6/5 | 5/4 | 8/4 |
| P1 | 6/3 | 5/2 | 7/4 | 8/5 |
| P2 | 7/4 | 5/3 | 7/4 | 7/4 |
| K9pm | 7/4 | 3/3 | 7/5 | 7/4 |
| K10bs | 4/3 | 7/5 | 7/5 | 6/5 |
| K12w | 7/5 | 2/2 | 8/5 | 7/5 |
| K12t | 7/5 | 1/1 | 7/5 | 6/4 |
| K17bs | 1/1 | 4/2 | 4/3 | 7/5 |
| CTRL0 | 5/3 | 7/2 | 7/4 | 5/4 |
| CTRL1 | 5/5 | 5/5 | 5/3 | 5/5 |
| CTRL2 | 7/5 | 7/5 | 6/4 | 8/5 |
| CTRL3 | 7/4 | 6/4 | 6/4 | 8/5 |
| CTRL4 | 4/4 | 2/1 | 6/4 | 6/4 |
| CTRL5 | 7/5 | 6/3 | 6/3 | 7/4 |

### 3.5 Statistics against the whole length-13 population (computed)

Rotation/inversion-minimized distance dmin: AK(3) against all classes of unimodular pairs of cyclic words of total length 13 with both lengths >= 4 ("population") and against the distinct AC-trivial length-13 controls T13_* (each with a replayed trivialization):

| group | order | population | pop. mean | ctrl mean (n) | AK(3) dmin | pop. >= AK(3) | ctrls >= AK(3) | ctrls > AK(3) | max ctrl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P2_2 | 32 | 2556 | 1.45 | 1.45 (110) | 1 | 100.0% | 110 | 50 | 2 |
| P3_2 | 128 | 2556 | 2.14 | 2.27 (110) | 2 | 85.8% | 106 | 33 | 4 |
| P4_2 | 8192 | 2556 | 5.60 | 5.54 (110) | 7 | 13.5% | 12 | 0 | 7 |
| P2_3 | 27 | 2556 | 1.07 | 1.29 (110) | 1 | 84.0% | 100 | 42 | 2 |
| P3_3 | 2187 | 2556 | 5.10 | 5.17 (110) | 7 | 5.7% | 8 | 0 | 7 |
| L2_3 | 1024 | 2556 | 4.34 | 4.39 (110) | 7 | 1.4% | 1 | 0 | 7 |
| L3_2 | 243 | 2556 | 3.08 | 2.84 (110) | 4 | 35.2% | 34 | 7 | 5 |
| PSL13_0_3_3 | 1092 | 2556 | 3.78 | 3.75 (110) | 6 | 13.5% | 10 | 2 | 7 |
| PSL13_1_1_7 | 1092 | 2556 | 3.54 | 3.90 (110) | 3 | 87.2% | 104 | 69 | 7 |
| PSL13_1_6_7 | 1092 | 2556 | 4.30 | 4.59 (110) | 7 | 0.4% | 2 | 0 | 7 |
| PSL13_3_3_9 | 1092 | 2556 | 4.29 | 4.32 (110) | 5 | 46.7% | 53 | 7 | 6 |
| PSL17_0_3_7 | 2448 | 2556 | 3.93 | 3.92 (110) | 5 | 43.5% | 49 | 20 | 7 |
| PSL17_0_4_5 | 2448 | 2556 | 3.95 | 3.95 (110) | 5 | 44.4% | 51 | 19 | 8 |
| PSL17_1_1_10 | 2448 | 2556 | 3.66 | 4.05 (110) | 3 | 88.7% | 105 | 70 | 6 |
| PSL17_1_1_8 | 2448 | 2556 | 3.66 | 4.06 (110) | 3 | 88.7% | 105 | 70 | 6 |
| PSL17_1_5_11 | 2448 | 2556 | 4.75 | 4.94 (110) | 7 | 4.0% | 7 | 1 | 8 |
| PSL17_1_6_11 | 2448 | 2556 | 4.27 | 4.63 (110) | 8 | 0.2% | 0 | 0 | 7 |

*Reading.*
- **Trivial controls look like the population.** In every group the mean dmin of the 110 trivial controls is within 0.4 of the population mean. Examples: 4.39 against 4.34 in lpq(2,3), 5.54 against 5.60 in P₄^{(2)}, 5.17 against 5.10 in P₃^{(3)}. So in these quotients AC-triviality is statistically invisible at length 13.
- **AK(3)'s position varies with the group.** The column "pop. >= AK(3)" gives the share of the population at or above AK(3).
  - Upper tail (≤ 6%) in five groups: lpq(2,3) 1.4%, P₃^{(3)} 5.7%, PSL₂(13)(1,6,7) 0.4%, PSL₂(17)(1,5,11) 4.0%, PSL₂(17)(1,6,11) 0.2%.
  - Middle (13–47%) in six groups.
  - Lower part (≥ 84%) in six groups: P₂^{(2)}, P₃^{(2)}, P₂^{(3)}, PSL₂(13)(1,1,7), and the two PSL₂(17)(1,1,·).
- **The extreme positions have a word-level explanation (computed: orders).** In the images with t₁ = 1, φ(x) has order 3, so φ(x³y⁻⁴) = φ(y)⁻⁴. In PSL₂(17)(1,6,11), φ(y) has order 4, so **φ(x³y⁻⁴) = 1** and φ(AK(3)) = (1, φ(b)). A pair with a trivial coordinate is far from the basis; this gives AK(3) the maximum, 8, above all 110 controls. In (1,5,11), φ(y) has order 8 and φ(x³y⁻⁴) is the involution φ(y)⁴. In (1,1,·), φ(y) has order 3 and φ(x³y⁻⁴) = φ(y)⁻¹ is a generator, so AK(3) is *closer* than typical (dmin 3). In lpq(2,3), y⁴ ∈ λ₃(F) is central modulo λ₄(F) (proved: [λ₃, F] ⊂ λ₄), so φ(x³y⁻⁴) = φ(x)³z with z central. These are coincidences between the exponents 3 and 4 of AK(3)'s first relator and small generator orders. The same mechanism makes the AK(n) family behave alike. An AC-trivial member of that family, AK(2), tracks AK(3) everywhere.
- **Growth.** Along P_c^{(2)}: AK(3) has 1, 3, 5, 9, 11, 13; AK(2) (AC-trivial; d_F ≥ 15 by research-e) has 2, 4, 5, 8, 8, 12; C4 and P2 reach 13 at c = 6; the trivial CTRL2 reaches 11 at c = 5 and stays there at c = 6. Controls with short certificates saturate early, as they must: d_{Q_c} ≤ d_F, which is at most their instruction count. AK(3), C4, P2 and the trivial AK(2), all with d_F ≥ 13 or unknown, keep growing. Along 17 → 289, AK(3) grows by 0, 1, 2, 2, 0 across the five images, and the trivial controls by up to 4 (CTRL2: 7 → 11 in (1,5,11)). §3.6 shows that this growth is convergence to the distances in ℤ/2∗ℤ or ℤ/3∗ℤ, after which it stops. Along P_c^{(3)}, AK(3) has 3, 3, 8, 10, tied at c = 4 with C4, P2 and AK(4); the six CTRLs reach ≤ 9.
- **Arbitrary conjugators.** d* ≤ d everywhere and d* ≤ 9 in every group computed, with ecc(d*) ≤ 11. PSL₂(17) and PSL₂(13) have ecc(d*) = 6 against ecc(d) = 11–13: conjugator complexity accounts for half of d there.

**Assessment.** There is no separation in growth between AK(3)/C4 and AC-trivial controls that survives matching by free distance (AK(2)) or by length (the T13 population). Equal growth of AK(3) and AK(2) is evidence against the tower as a route to an obstruction. Neither observation is a proof.

### 3.6 Congruence towers to level p⁴ and their limits (computed; Proposition 3.1 proved)

**Towers.** `round25_towers_lift.py p k n t₁ t₂ t₃` now runs for k ≤ 4. For Q₇ over F₁₃ there is no ζ of order 14 in F₁₃, so c = tr[a,b] is Hensel-lifted as a simple root of Ψ₁₄(c) = c³ − c² − 2c + 1, the minimal polynomial of 2cos(π/7). Then [a,b]⁷ = −I holds because Ψ₁₄ divides the Chebyshev-type polynomials s₇(c) and s₆(c) − 1, where Mᵏ = s_k(c)M − s_{k−1}(c)I for M² − cM + I = 0; the script also verifies it. The lifts of the trace triple are canonical (Teichmüller and Hensel), so the triple at level k reduces to the triple at level k−1. The residual pair generates PSL₂(F_p), so it is absolutely irreducible. Then a pair over ℤ/pᵏ is determined up to GL₂-conjugacy by its trace function (Carayol), and the trace function is fixed by the triple through the Fricke trace polynomials. Hence the kernels are nested, and these are genuine towers of marked quotients of Q₈ (17, 289, 4913, 83521) and of Q₇ (13, 169, 2197, 28561). Each level is all of PSL₂(ℤ/pᵏ) by Serre's lifting lemma (p ≥ 5). Distances are computed by `round25_towers_bidir2.cpp`, which now packs matrix entries in 32 bits and checks its state cap inside a layer. Its earlier outputs are reproduced unchanged.

**Markings (computed, `round25_towers_generic.py`).** The six Q₈ trace triples lie in one orbit, of 256 triples, of the Nielsen action on Fricke triples: swap, (t₁,t₂,t₃) ↦ (t₁,t₂,t₁t₂−t₃), (t₁,t₂,t₃) ↦ (t₁,t₃,t₁t₃−t₂), and sign changes. So do the four Q₇ triples (orbit of 196). At level 1 they are one group with markings that differ by automorphisms of F. But all ten listed triples have t₁ ∈ {0, 1}, and the lift keeps t₁ as an integer.

**Proposition 3.1 (proved).** Let R be a commutative ring and φ: F → PSL₂(R) a marked quotient. If tr φ(x) = 0, then φ(x)² = 1. If tr φ(x) = 1, then φ(x)³ = 1. Hence every level of a tower in which t₁ = 0 (resp. 1) is kept integral is a marked quotient of ℤ/2∗ℤ = ⟨x,y | x²⟩ (resp. ℤ/3∗ℤ = ⟨x,y | x³⟩). If t₂ = 1 is kept as well, it is a quotient of ℤ/3∗ℤ/3. In particular d_{level k}(U) ≤ d_{ℤ/m∗ℤ}(U) for every pair U and every level k.

*Proof.* By Cayley–Hamilton A² = tr(A)·A − I for A ∈ SL₂(R). If tr A = 0, then A² = −I. If tr A = 1, then A³ = A·A² = A² − A = −I. Both are trivial in PSL₂(R). A marked quotient map sends instruction paths to instruction paths and the basis to the basis. ∎

The matrix identities are Lean-checked in `lean/ACResearch/Round25/TowersElliptic.lean`: `mul_self_eq_neg_one_of_trace_zero` and `cube_eq_neg_one_of_trace_one`, with SL₂ versions, for any commutative ring. There is no `sorry`, and `#print axioms` shows only propext, Classical.choice and Quot.sound.

AK(3) is AC-trivial in every ℤ/m∗ℤ (Round 24 Theorem 2 via Lemma 1.1: the primitive x has image of finite order). So **every tower with an elliptic marking is uniformly bounded for AK(3)**. `experiments/round25_towers_freeprod.cpp` computes exact distances in ⟨x,y | xᵐ, yᵏ⟩ by bidirectional BFS on free-product normal forms. The bounds are:
- N₂ = d_{ℤ/2∗ℤ}(AK(3)) = 9;
- N₃ = d_{ℤ/3∗ℤ}(AK(3)) = 10;
- d_{ℤ/3∗ℤ/3}(AK(3)) = 5.

These values are computed and checked against bidir2 on faithful matrix models reduced mod the prime 2³¹ − 1: the theta group ⟨S, T²⟩ ≅ ℤ/2∗ℤ and PSL₂(ℤ) = ⟨S, U⟩ ≅ ℤ/2∗ℤ/3. Distances and BFS state counts are identical for all 14 pairs.

The upper bounds are also certified. With `PATHS=1`, freeprod prints a shortest path for every pair in each of the three free products. The 42 paths are stored in `results/round25_towers_fp_paths.txt`. `experiments/round25_towers_fpverify.py` replays them and checks the start φ(U), the end (x, y), each of the 15 instructions, and the length. It computes normal forms by a syllable fixpoint, an algorithm independent of freeprod's letter stack. All 42 paths are OK. So d ≤ 9 in every quotient of ℤ/2∗ℤ and d ≤ 10 in every quotient of ℤ/3∗ℤ hold for AK(3) with explicit AC paths, independently of Round 24's existence theorem. The same file gives explicit trivializations of C4, MS(3) and P2 in all three free products under the canonical marking: C4 needs 7, 12 and 5 instructions. Round 24 Theorem 2 does not cover C4 in general; these paths settle the canonical marking only.

**Elliptic markings, levels 1 → 2 → 3, against the free products and F (computed; `round25_towers_tables.py … ctower`):**

| pair | Q₈ (0,3,7) | Q₈ (0,4,5) | Q₇ (0,3,3) | ℤ/2∗ℤ | Q₈ (1,5,11) | Q₈ (1,6,11) | Q₇ (1,1,7) | Q₇ (1,6,7) | ℤ/3∗ℤ | Q₈ (1,1,8) | Q₈ (1,1,10) | ℤ/3∗ℤ/3 | F |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AK3 | 8→9→9 | 9→9→9 | 8→8→9 | 9 | 8→10→10 | 8→10→10 | 5→10→10 | 8→10→10 | 10 | 5→5→5 | 5→5→5 | 5 | ≥14 |
| AK2 | 8→8→8 | 8→8→8 | 8→8→8 | 8 | 8→9→9 | 6→9→9 | 4→9→9 | 8→8→9 | 9 | 5→5→5 | 5→5→5 | 5 | ≥14 |
| AK1 | 6→6→6 | 6→6→6 | 6→6→6 | 6 | 6→8→8 | 6→6→8 | 5→8→8 | 6→8→8 | 8 | 5→5→5 | 5→5→5 | 5 | 8 |
| MS3 | 7→8→8 | 8→8→8 | 7→8→8 | 8 | 3→11→11 | 5→11→11 | 5→11→11 | 7→11→11 | 11 | 5→5→5 | 5→5→5 | 5 | ≥14 |
| C4 | 7→7→7 | 7→7→7 | 7→7→7 | 7 | 7→12→12 | 7→10→12 | 5→10→12 | 5→12→12 | 12 | 5→5→5 | 5→5→5 | 5 | ≥14 |
| P2 | 7→7→7 | 7→7→7 | 7→7→7 | 7 | 8→8→8 | 5→8→8 | 5→8→8 | 7→8→8 | 8 | 5→5→5 | 5→5→5 | 5 | ≥14 |
| K10bs | 4→4→4 | 4→4→4 | 4→4→4 | 4 | 7→7→7 | 7→7→7 | 7→7→7 | 7→7→7 | 7 | 7→7→7 | 7→7→7 | 7 | 7 |
| K17bs | 1→1→1 | 1→1→1 | 1→1→1 | 1 | 4→4→4 | 4→4→4 | 4→4→4 | 4→4→4 | 4 | 4→4→4 | 4→4→4 | 4 | 7 |
| CTRL0 | 5→5→5 | 5→5→5 | 5→5→5 | 5 | 8→10→10 | 8→10→10 | 7→10→10 | 7→10→10 | 10 | 8→8→8 | 8→8→8 | 8 | 11 |
| CTRL1 | 5→5→5 | 5→5→5 | 5→5→5 | 5 | 5→5→5 | 5→5→5 | 5→5→5 | 5→5→5 | 5 | 5→5→5 | 5→5→5 | 5 | 5 |
| CTRL2 | 8→8→8 | 8→8→8 | 7→7→8 | 8 | 7→11→11 | 6→9→11 | 7→11→11 | 6→11→11 | 11 | 7→7→7 | 7→7→7 | 7 | 11 |
| CTRL3 | 7→7→7 | 7→7→7 | 7→7→7 | 7 | 6→8→8 | 6→6→8 | 6→8→8 | 6→8→8 | 8 | 8→8→8 | 8→8→8 | 8 | 8 |
| CTRL4 | 4→4→4 | 4→4→4 | 4→4→4 | 4 | 6→6→6 | 6→6→6 | 2→6→6 | 6→6→6 | 6 | 2→2→2 | 2→2→2 | 2 | 6 |
| CTRL5 | 7→7→7 | 7→7→7 | 7→7→7 | 7 | 8→10→10 | 7→8→10 | 6→10→10 | 6→10→10 | 10 | 8→8→8 | 8→8→8 | 8 | 10 |

At level 3 each of the nine elliptic towers equals its free product for all 14 pairs (`ctchecks`). Five of them do so already at level 2, and the two Q₈ markings with t₁ = t₂ = 1 even at level 1. In the Q₇ marking (1,1,7) the lift moves t₂, so y has order 3 only at level 1. Level 1 is therefore a quotient of ℤ/3∗ℤ/3, with values at most those of ℤ/3∗ℤ/3, and at levels 2–3 the values rise to those of ℤ/3∗ℤ. All 378 tower values in the table respect the bound of Proposition 3.1 (392 comparisons, counting (1,1,7) at level 1 against both free products; `ctchecks`). The PSL growth in §3.4 (e.g. AK(3) 8 → 10, C4 7 → 12, CTRL2 7 → 11) is therefore convergence to the distances in a virtually free group, followed by a stop. These towers cannot separate anything: every pair is bounded by its free-product distance. AK(3)'s values 9 and 10 are exactly N₂ and N₃, and AK(3) is AC-trivial there.

**Generic markings (computed).** We take the lexicographically first triple in each orbit whose entries avoid 0, ±1, ±2 and the square roots of 2 and 3, so that a, b and ab have order ≥ 5 in PSL₂(F_p): (3,4,5) for Q₈ and (5,5,8) for Q₇. We add (3,3,9) for Q₇, where t₁ = t₂ = 3 is generic and ab has order 6 at level 1. Integer traces outside {0, ±1, ±2} have infinite order in PSL₂(ℤ_p). Entries are levels 1 → 2 → 3 → 4; "≥14" means the state cap (12·10⁶) was reached:

| pair | Q₈ (3,4,5) | Q₇ (5,5,8) | Q₇ (3,3,9) | F |
|---|---:|---:|---:|---:|
| AK3 | 9→13→≥14→≥14 | 8→10→12→≥14 | 8→12→≥14 | ≥14 |
| AK2 | 8→13→≥14→≥14 | 7→8→11→≥14 | 7→11→14 | ≥14 |
| MS3 | 7→13→≥14→≥14 | 7→8→13→≥14 | 8→13→≥14 | ≥14 |
| C4 | 9→13→≥14→≥14 | 8→10→≥14→≥14 | 8→13→≥14 | ≥14 |
| CTRL0 | 9→11→11→11 | 5→6→11→11 | 5→11→11 | 11 |
| CTRL2 | 7→11→11→11 | 8→9→11→11 | 8→11→11 | 11 |

*Reading.*
- **Generic towers keep growing, and the AC-trivial AK(2) grows with AK(3).** In Q₈: 9 → 13 → ≥14 → ≥14 against 8 → 13 → ≥14 → ≥14. In Q₇ (5,5,8): 8 → 10 → 12 → ≥14 against 7 → 8 → 11 → ≥14. CTRL0 and CTRL2 stop at 11, which is their exact free distance.
- **Bounded and unknown towers look the same.** Every level of a Q₇ tower is a quotient of Q₇, so AK(3) has d ≤ 645 there at every level (Corollary 2.3). For Q₈ no bound is known. At levels 1–4 the two are indistinguishable, because the bound 645 is far above anything a finite level reaches.
- **Exact free distances of the controls (computed, two implementations).** `freeprod 0 0` and bidir2 on the Sanov subgroup ⟨[[1,2],[0,1]], [[1,0],[2,1]]⟩ ≅ F mod 2³¹ − 1 give identical distances and state counts:
  - d_F = 8 for AK(1); 7 for K10bs and K17bs; 11 for CTRL0 and CTRL2; 5 for CTRL1; 8 for CTRL3; 6 for CTRL4; 10 for CTRL5;
  - d_F ≥ 14 at 8·10⁶ states for AK(3), AK(2), MS(3), C4, P2 (research-e: ≥ 15 for AK(3), AK(2)).

  Along P_c^{(2)} every control has reached d_F by c = 6, except CTRL0 (10 against 11). So the "saturation" in the growth tables is d_F itself. The pairs that keep growing are exactly those with d_F ≥ 14, AC-trivial (AK(2)) or not.

## 4. Theory: what towers of finite quotients can and cannot show

**Lemma 4.1 (proved).** Let Q be a finite marked quotient. Every function f on the AC graph of Q² with f(P′) ≥ f(P) along every instruction edge is constant on connected components. So no "quantity non-decreasing along AC paths" can separate φ(U) from φ(x,y) in a finite quotient when they lie in one component. That is always the case for a balanced presentation of the trivial group (Lean-verified, Round 24: no finite quotient obstructs).

*Proof.* Instructions come in inverse pairs, so every edge is traversed in both directions and f(P′) = f(P) on edges. ∎

So the only quantitative mechanisms are 1-Lipschitz functions vanishing at the basis. The largest is the distance d_Q itself, bounded by ecc_Q(φ(x,y)). The computed eccentricities grow roughly like 2·log₁₅|component| (P_c^{(2)}: 2, 5, 7, 12 for components of size 2^4, 384, 6144, 12,582,912). AK(3) sits at the mode of the histogram, not at the eccentricity: in P₄^{(2)}, d = 9 against ecc 12, with 5,586,701 of 12,582,912 pairs at 9.

**Proposition 4.2 (residual towers; external, with an explicit rate here).** For a descending chain of marked quotients with trivial intersection, d_{Q_c}(U) is non-decreasing and converges to d_F(U) (research-e Theorem 1). Explicitly, by Proposition B and the Remark in §2.5, d_{Q_c}(U) = d_F(U) once 2(|U|+2)·2^{d_F(U)} + 3 ≤ γ(Q_c). Peaks converge too: p_{Q_c}(U) ≥ min(p_F(U), ⌊(γ(Q_c)−1)/2⌋) once γ(Q_c) ≥ 2|U|+3. So a finite level can only give a lower bound d_F(U) ≥ d_{Q_c}(U), and that bound is at most ecc(Q_c). AC-trivial pairs have arbitrarily large d_F (AK(2): ≥ 15), so such bounds say nothing about triviality unless one has an a-priori upper bound for d_F of trivial pairs of a given length, which is a computability statement about AC itself.

**Proposition 4.3 (bounded towers; proved from certificates).** If φ factors through a group Γ in which U is AC-trivial by a certificate with N instructions, then d_Q(U) ≤ N for every quotient Q of Γ. For AK(3):
- Qₙ: N ≤ 106, 139, 186, 339, 623 for n = 2, …, 6 (Round 24), and 645 for n = 7 (here);
- ⟨b^m⟩: Round 24's bounds for m ≤ 5, and 512 for m = 6 (here);
- ⟨(x³y⁻⁴)^m⟩ (m ≤ 4) and ⟨(y⁻¹x³yx⁻⁴)^m⟩ (m ≤ 3): Round 24; ⟨(y⁻¹x³yx⁻⁴)⁴⟩: 360 (here);
- ℤ/2∗ℤ = ⟨x,y | x²⟩ and ℤ/3∗ℤ = ⟨x,y | x³⟩: N = 9 and 10, which are the exact distances. The paths are stored in `results/round25_towers_fp_paths.txt` and replayed by an independent checker (§3.6). That AK(3) is AC-trivial there at all is also Round 24 Theorem 2. By Proposition 3.1 this covers every marked quotient in PSL₂ of a commutative ring with tr φ(x) ∈ {0, 1}.

In particular, every congruence tower of these groups is uniformly bounded for AK(3), by the corresponding certificate length. These are the towers of all marked quotients in which [x,y] has order ≤ 7, xyxy⁻¹x⁻¹y⁻¹ has order ≤ 6, x³y⁻⁴ or y⁻¹x³yx⁻⁴ has order dividing a closed exponent, or x has order 2 or 3. Congruence towers can only grow without bound for groups where AK(3) is not known to be trivial, such as Q₈ in a marking where no generator is elliptic. §3.6 shows that the PSL₂ markings of Q₈ first produced by our enumeration were all elliptic, and bounded.

**Proposition 4.4 (arbitrary conjugators; external, TH06).** d* is bounded by ℓ(U) + 8 on nilpotent and abelian-by-nilpotent quotients, by ℓ(U) + 32 on derived length ≤ 3, and by d*_{SL₂(F_p)} + 8 along SL₂(ℤ/p^k). It is bounded on finite simple quotients (Liebeck–Shalev, via TH06 Prop. 8). Our data agree: d* ≤ 9 throughout, and PSL₂ levels have ecc(d*) = 6.

**Conclusion (proved, from 4.1–4.4 and 3.1).** Inside towers of finite quotients the only possible lower-bound mechanism is the letter-conjugation distance. It is non-decreasing along residual towers with limit d_F(U), uniformly bounded along quotients of any group where U is known trivial, and bounded with arbitrary conjugators along all solvable and congruence towers. In PSL₂ congruence towers whose marking has an elliptic generator of order 2 or 3, it is bounded even with letter conjugation: these are quotients of ℤ/2∗ℤ or ℤ/3∗ℤ (Proposition 3.1), where AK(3) is AC-trivial. "Separation in growth" is therefore equivalent to d_F(AK(3)) = ∞, i.e. to the original problem. TH06 Corollary 5 states that only conjugator complexity can obstruct; that is a restatement, not a new handle. We found no quantity that is bounded below along AC paths in the tower and differs between AK(3) and the basis, and Lemma 4.1 shows that none exists inside any finite quotient.

## 5. What remains open

- Q₈ for AK(3) beyond cap 28 (or 29), with the bridged geometric menu. Q₉–Q₁₂ beyond cap 26 (they first differ from F at about cap 3n). ⟨b⁷⟩ beyond cap 28. ⟨(x³y⁻⁴)⁵⟩ and ⟨(y⁻¹x³yx⁻⁴)⁵⟩ beyond cap 26; all a^m and c^m with m ≥ 5 are open, including the j = 3 terms a⁶, c⁶ of the residual chains.
- C4, P1, P2, C3 in Q₈ and ⟨b⁶⟩ (not run).
- Exact d_F for the pairs with d_F ≥ 14 (AK(2), MS(3), C4, P2; AK(3) is the open case), and exact values in the generic congruence towers at levels 3–4 (the state cap of 12·10⁶ was reached at 14).
- The generic Q₈ towers converge (research-e Theorem 1) to the distances in the 17-adic image ρ(Q₈) ⊂ PSL₂(ℤ₁₇). This is Q₈ itself only if ρ is faithful, which was not checked. A faithful or at least non-elliptic marking is the only kind of PSL₂ tower that can say anything about Q₈.
- Whether the "first divergence at cap ≈ 3n" pattern for Qₙ can be proved. It would make Proposition E sharp.

## 6. Reproduction (all single-core, ≤ 1 GB unless stated)

```
# engine (scratch build)
g++ -O2 -march=native -o qs experiments/round25_towers_qsearch.cpp
nice -n 10 ./qs xyXY 8 27 D8 > q8_c27.txt            # NOHIT, 5,702,986 orbits, 717 s
nice -n 10 ./qs xyXY 8 28 D8 > q8_c28.txt            # NOHIT, 10,808,833 orbits, 1,344 s
for n in 9 10 11 12; do ./qs xyXY $n 26 D8; done     # NOHIT, 1,284,411 each
for c in 22 24 26 27; do ./qs xyXY 20 $c D8; done    # F baseline (K0 = 41 > cap)
./qs xyxYXY 6 24 auto > b6.txt                       # HIT, 20 steps
./qs xyxYXY 7 26 auto                                # NOHIT, 2,568,822
nice -n 10 ./qs xyxYXY 7 27 auto                     # NOHIT, 12,502,698 orbits, 1,093 s
nice -n 10 ./qs xyxYXY 7 28 auto                     # NOHIT, 26,008,346 orbits, 2,244 s (about 0.9 GB)
./qs YxxxyXXXX 4 24 auto > c4.txt                    # HIT, 14 steps
for c in 24 26; do ./qs YxxxyXXXX 5 $c auto; ./qs xxxYYYY 5 $c auto; done   # NOHIT (c^5, a^5)
./qs xyXY 7 26 D8 > q7.txt                           # HIT (validation)
# certificates
tail -n +2 b6.txt > b6_path.txt
python3 experiments/round24_quotients_cert_gen.py --R xyxYXY --m 6 --path b6_path.txt --out certificates/round25_towers_ak3_b6.json --start xxxYYYY xyxYXY --name "AK(3) in <x,y | (xyxYXY)^6>"
tail -n +2 c4.txt > c4_path.txt
python3 experiments/round24_quotients_cert_gen.py --R YxxxyXXXX --m 4 --path c4_path.txt --out certificates/round25_towers_ak3_bs4.json --start xxxYYYY xyxYXY --name "AK(3) in <x,y | (YxxxyXXXX)^4>"
tail -n +2 q7.txt > q7_path.txt; python3 experiments/round24_quotients_cert.py --n 7 --path q7_path.txt --out certificates/round25_towers_ak3_Q7_symm.json
C="certificates/round25_towers_ak3_b6.json certificates/round25_towers_ak3_bs4.json certificates/round25_towers_ak3_Q7_symm.json"
python3 experiments/round24_coordinator_quotient_replay.py $C
python3 experiments/round24_quotients_verify.py $C
python3 experiments/round24_quotients_replay3.py $C
# towers
g++ -O2 -o fgbfs experiments/round25_towers_fgbfs.cpp; g++ -O2 -o bidir experiments/round25_towers_bidir.cpp; g++ -O2 -o bidir2 experiments/round25_towers_bidir2.cpp
LENSTAT=13 LENSTAT_MIN=4 ./fgbfs magnus 2 4 < presS.txt                # P_4^(2); likewise magnus 2 2|2 3|3 2|3 3
LENSTAT=13 LENSTAT_MIN=4 ./fgbfs perm results/round25_towers_lpq_2_3.txt < presS.txt
./bidir 5 25 < pres.txt; ./bidir 6 25 < pres.txt; ./bidir2 magnus 2 6 20 < pres.txt; ./bidir2 magnus 3 4 20 < pres.txt
python3 experiments/round25_towers_psl2pairs.py 17 8       # Fricke triples; then ./fgbfs mat 17 1 <a> <b> < presS.txt
./bidir2 $(python3 experiments/round25_towers_lift.py 17 2 8 1 5 11) 20 < pres.txt   # level 289
python3 experiments/round25_towers_fgcheck.py perm results/round25_towers_lpq_2_3.txt < pres.txt   # second implementation
gap -q experiments/round25_towers_lpq.g                    # permutation representations of F/lambda_{c+1}
python3 experiments/round25_towers_controls.py --seed 2513 --count 1000 --exact 13 --prefix T13_ --out c13.json --elementary-out c13_el.json
python3 experiments/round25_towers_tables.py results/round25_towers_tower_raw.txt
# congruence towers to level p^4, free products, F (section 3.6); pres_l2 = L2SUBSET, pres_gen = its 6 pairs AK3 AK2 MS3 C4 CTRL0 CTRL2
python3 experiments/round25_towers_generic.py 17 0 3 7 0 4 5 1 1 10 1 1 8 1 5 11 1 6 11   # one orbit (256), generic (3,4,5)
python3 experiments/round25_towers_generic.py 13 0 3 3 1 1 7 1 6 7 3 3 9                 # one orbit (196), generic (5,5,8)
for k in 1 2 3 4; do ./bidir2 $(python3 experiments/round25_towers_lift.py 17 $k 8 3 4 5) 12 < pres_gen.txt; done
for k in 1 2 3 4; do ./bidir2 $(python3 experiments/round25_towers_lift.py 13 $k 7 5 5 8) 12 < pres_gen.txt; done
for t in "0 3 7" "0 4 5" "1 1 10" "1 1 8" "1 5 11" "1 6 11"; do ./bidir2 $(python3 experiments/round25_towers_lift.py 17 3 8 $t) 12 < pres_l2.txt; done
for k in 2 3; do for t in "0 3 3" "1 1 7" "1 6 7"; do ./bidir2 $(python3 experiments/round25_towers_lift.py 13 $k 7 $t) 20 < pres_l2.txt; done; done
g++ -O2 -o freeprod experiments/round25_towers_freeprod.cpp
./freeprod 2 0 5 < pres_l2.txt; ./freeprod 3 0 5 < pres_l2.txt; ./freeprod 3 3 5 < pres_l2.txt; ./freeprod 0 0 8 < pres_l2.txt   # Z/2*Z, Z/3*Z, Z/3*Z/3, F
./bidir2 mat 2147483647 1 0 -1 1 0 1 2 0 1 12 < pres_l2.txt     # theta group <S,T^2> = Z/2*Z (check of freeprod 2 0)
./bidir2 mat 2147483647 1 0 -1 1 0 0 -1 1 1 12 < pres_l2.txt    # PSL_2(Z) = Z/2*Z/3 (check of freeprod 2 3)
./bidir2 mat 2147483647 1 1 2 0 1 1 0 2 1 8 < pres_l2.txt       # Sanov subgroup = F (check of freeprod 0 0)
PATHS=1 ./freeprod 2 0 5 < pres_l2.txt > p20.txt; python3 experiments/round25_towers_fpverify.py 2 0 p20.txt pres_l2.txt   # likewise 3 0, 3 3
python3 experiments/round25_towers_tables.py results/round25_towers_tower_raw.txt results/round25_towers_congruence.txt ctower ctchecks
export PATH=$HOME/.elan/bin:$PATH; cd lean && lake env lean ACResearch/Round25/TowersElliptic.lean   # Proposition 3.1 core
```
`pres.txt`, `presS.txt` and `pres_l2.txt` are the NAMED, NAMED+CONTROLS13 and L2SUBSET sections of `results/round25_towers_presentations.txt`. Raw outputs are in `results/round25_towers_tower_raw.txt`, `results/round25_towers_congruence.txt` and `results/round25_towers_qn_searches.txt`. The level-4 runs and the capped runs use about 2 GB.

## 7. Files

- `research/round-25-towers.md` (this report)
- `experiments/round25_towers_qsearch.cpp` (symmetry-reduced cyclic engine)
- `experiments/round25_towers_fgbfs.cpp`, `experiments/round25_towers_fgcheck.py` (full BFS and its Python check)
- `experiments/round25_towers_bidir.cpp`, `experiments/round25_towers_bidir2.cpp` (bidirectional)
- `experiments/round25_towers_psl2pairs.py`, `experiments/round25_towers_lift.py`, `experiments/round25_towers_generic.py` (PSL₂ images, p-adic lifts, Aut-orbits of trace triples and generic markings)
- `experiments/round25_towers_freeprod.cpp`, `experiments/round25_towers_fpverify.py` (exact distances and shortest paths in ⟨x,y | xᵐ, yᵏ⟩ and in F; independent path replay)
- `experiments/round25_towers_controls.py` (controls and certificates)
- `experiments/round25_towers_lpq.g` (GAP)
- `experiments/round25_towers_tables.py` (tables)
- `lean/ACResearch/Round25/TowersElliptic.lean` (Lean core of Proposition 3.1)
- `certificates/round25_towers_ak3_b6.json` (**new**: AK(3) in ⟨b⁶⟩)
- `certificates/round25_towers_ak3_bs4.json` (**new**: AK(3) in ⟨(y⁻¹x³yx⁻⁴)⁴⟩)
- `certificates/round25_towers_ak3_Q7_symm.json` (validation, Q₇)
- `results/round25_towers_qn_searches.txt`, `results/round25_towers_tower_raw.txt`, `results/round25_towers_congruence.txt`, `results/round25_towers_fp_paths.txt`, `results/round25_towers_presentations.txt`, `results/round25_towers_controls.json`, `results/round25_towers_controls_elementary.json`, `results/round25_towers_controls13_distinct.json`, `results/round25_towers_lpq_{2_1,2_2,2_3,3_1,3_2}.txt`

## 8. Leads for Round 26

1. **Push the one-relator family with the symmetry engine.** b⁶ fell at cap 24, the first cap above F's coincidence range. Next: b⁷ at caps 29–30 (cap 28 was exhausted with 26·10⁶ orbits in 37 minutes); (x³y⁻⁴)⁵ and (y⁻¹x³yx⁻⁴)⁵ at caps 27–28 (both exhausted at cap 26 with about 5.1·10⁶ orbits); Q₈ at cap 29 (estimated 3–4× cap 28). Then the frontier pairs C4, P1, P2, C3 in ⟨b⁶⟩ and Q₇/Q₈. A uniform construction would be better still: the certificates for Q₇ and ⟨b⁶⟩ use the relator only twice, on long periodic runs.
2. **Target the relator directly.** By Proposition E and Corollary C, everything below the relator threshold is an F-search. A search that seeds only F-states whose products contain relator runs ≥ 2n+1, possibly bidirectionally from such seeds, could reach Q₈/Q₉ hits at caps the full BFS cannot. A proved lower bound on the cap of the first relator-using product would give an exact obstruction threshold for each n.
3. **Stop investing in finite-quotient distance towers as an obstruction route.** Lemma 4.1 and Propositions 4.2–4.4 show they reduce to d_F(AK(3)), and the data show no separation from AC-trivial AK(2). A PSL₂ congruence tower with an elliptic generator is bounded by a free-product distance (Proposition 3.1; 9 or 10 for AK(3)). A generic marking only approaches d_F, where AK(2) keeps pace with AK(3). The remaining quantitative use is lower bounds for d_F. Research-e's free bound 15 could be raised via c = 7, but that needs a disk-backed table: P₇^{(2)} has 2^{50+}-element pairs.

## References

- B. B. Newman, *Some results on one-relator groups*, Bull. Amer. Math. Soc. 74 (1968) 568–571 (spelling theorem); R. Lyndon, P. Schupp, *Combinatorial Group Theory*, Springer 1977, Ch. IV §5 (external).
- S. J. Pride, *The isomorphism problem for two-generator one-relator groups with torsion is solvable*, Trans. AMS 227 (1977) 109–139. The statement used (one Nielsen class of generating pairs when m > 1 and R is neither a proper power nor primitive) is quoted from A. D. Logan, *The outer automorphism groups of two-generator, one-relator groups with torsion*, arXiv:1206.2765, Prop. 2.1, https://arxiv.org/abs/1206.2765, as in Round 24 Theorem 4 (external).
- Repository: `research/round-24-quotients.md` (engine, Theorem 4, residual chains, certificates), `research/round-24.md`, `research/round-24-lean.md` (no-go theorems), README "Independently verified ordinary cyclic peak bound 33" and `research/round-14-independent-cyclic32.md` (cap-32 component).
- Parallel lineage (read-only): `/home/user/ac-lineage-hopeful/research/research-e.md` (instructions, Theorem 1, Lemma 6, P_c^{(2)} tables), `research-th06.md` (arbitrary-conjugator bounds, Prop. 7, 8, Cor. 5, Lemma 1.5), `research-th05.md` (just-obstructing quotients), `research-th10.md` §5.
- I. N. Sanov, *A property of a representation of a free group*, Dokl. Akad. Nauk SSSR 57 (1947) 657–659 (the matrices [[1,2],[0,1]], [[1,0],[2,1]] generate a free group; external). The theta group ⟨S, T²⟩ ≅ ℤ/2∗ℤ and PSL₂(ℤ) = ⟨S, U⟩ ≅ ℤ/2∗ℤ/3 are standard (external).
- H. Carayol, *Formes modulaires et représentations galoisiennes à valeurs dans un anneau local complet*, in: p-adic monodromy and the Birch and Swinnerton-Dyer conjecture, Contemp. Math. 165 (1994) 213–237, Thm. 1 (representations over a complete local ring with absolutely irreducible residual representation are determined up to conjugacy by their traces; external).
- J.-P. Serre, *Abelian l-adic representations and elliptic curves*, IV-23, Lemma 3 (a closed subgroup of SL₂(ℤ_p), p ≥ 5, that maps onto SL₂(F_p) is all of SL₂(ℤ_p); used for surjectivity of the congruence levels; external).
- A. Borovik, A. Lubotzky, A. Myasnikov, *The finitary Andrews–Curtis conjecture* (connectivity of AC graphs of finite groups; as cited in research-e and Round 24).
- M. Liebeck, A. Shalev (as cited by TH06 Prop. 8).
