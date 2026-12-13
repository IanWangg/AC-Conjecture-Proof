# Round 31 — track `family`

**No disproof is claimed.** Ŝ(U) is not proved finite for any U.

The main result is a proof, uniform in c, of the two statements about the A-family A_c that were open after Round 30: the A-half of (E_c), and the absence of F-slope T(m ≥ 3) solutions. Together with Round 30's B-half results and Lemma 3.1, this closes the torus layers (L1) and (L2) for **every** F_c with c ≥ 3. So for every candidate F_c (c ≥ 3, c ≢ 1 mod 3), Ŝ(F_c) is finite if and only if no bridge (L3) produces a frame outside D₆, and then Ŝ(F_c) = D₆.

On the bridge layer for F₃ = R107 there is no escape inside the computed caps: the teleport-seeded closed search is complete at cap 32 with every frame in D₆ (§3). With seeds A₃ to cap 28 and B₃ to cap 32 there are 1,076 family-length-1 candidates with frame ratio outside D₆, in 144 orbits. 141 orbits are refuted by explicit finite quotients (all 141 certificates pass an independent check). 3 orbits stay open, and explicit automorphisms of F₂ show that they are one and the same question. For F₅ = V20b the seeded closed search is complete at cap 34 with every frame in D₆, and its only family-length-1 candidate orbit is refuted (S₆). F₆ (cap 32) and F₈ (cap 36) give the same picture with smaller seed sets (§3.5). C4's chain (L2) is not proved (§4).

## 0. Results

| # | Statement | Status |
|---|---|---|
| 1 | **Theorem A2 (A-half of (E_c), every c ≥ 3).** At F-slopes, the T(2,·) Ḡ-solutions of A_c are exactly the 8 known ones: u = (1, ±1), (A,B) ∈ {(c+1,−c), (−c,c+1), (c−2,−c−3), (−c−3,c−2)}. | **proved** (§2.4, hand proof). Checks in §2.7 |
| 2 | **Theorem Am (every c ≥ 3).** A_c has no Ḡ-solution of type T(m,n) with m ≥ 3, \|n\| ≥ 3 at any F-slope, for any twist s. | **proved** (§2.5, hand proof). Checks in §2.7 |
| 3 | The χ-lifts of the 8 solutions do not depend on c. They give partner slopes (1,1) [reflection R_B] and (4,1) [R_AR_BR_A] for every c ≥ 3. | **proved** (§2.6: every input of R27 Thm 4.6 is c-independent). **Computed** for c = 3–300 with R28's `chi_lifts` |
| 4 | **Corollary.** (E_c) holds for every c ≥ 3, so R29 Theorem 3.3 is unconditional for c ≥ 3. F_c has no T(m ≥ 3,·) junction for any c ≥ 3. The torus skeleton of F_c is Γ·{A_c, B_c}, and all its hidden reflections and frame comparisons lie in D₆. For c ≢ 1 mod 3: Ŝ(F_c) finite ⟺ Ŝ(F_c) = D₆ ⟺ no bridge escape. | **proved**, given R27–R30. The B-halves are R30's computer-generated uniform proofs (c > 9, c > 16) together with R29/R30 exact computations for smaller c |
| 5 | Why C4 (c = 2) is the exception. The only words the proof cannot exclude for c = 2 carry exactly one syllable of the minority sign. For c = 2 the target (ab)(a⁻¹b)⁴ has exactly one exponent 1. This reproduces C4's extra solutions at (6, ±5), (A,B) = (0,−3). | **proved** (remark, §2.6); **computed** (the check finds these words for every β ≤ 40) |
| 6 | F₃, teleport-seeded closed Aut-quotient search. Seeds: A₃ = T(2,5) to cap 28 (190,630 states) and B₃ = T(2,7) to cap 32 (243,468 states). **Closed at cap 32**: 1,738,967 orbits expanded, 10.8 M frame coincidences (353,277 of them seed coincidences) and 1,135 stabiliser elements, **all in D₆**. Cap 28 (seeds B₃ to cap 30): 37,821 orbits, 0 outside D₆. | **computed** (bounds, not finiteness) |
| 7 | F₃ junction census at cap 32 (all 1,738,967 orbits of the closed seeded search): the only torus families met are T(2,5) (1,689,363 occurrences) and T(2,7) (44,443 occurrences). 1,733,804 frame comparisons and 1,733,806 hidden reflections, **0 outside D₆**. 5,162 orbits have no torus relator. (Cap 28: 37,501 comparisons, 0 outside D₆.) | **computed** |
| 8 | F₃ family-length-1 test (Lemma D). Seeds A₃ c28 + B₃ c32: 1,076 candidates with frame ratio ∉ D₆, in 144 signed-permutation orbits. **141 orbits are refuted** by explicit homomorphisms G_w → S_n (n = 4–11, 32); an independent pure-Python check accepts 141/141. **3 orbits are open** (§3.3): one of size 4 with ratio diag(1,−1), two of size 8 with ratio [[1,0],[1,1]]. Automorphisms of F₂ carry all three to one question (proved, explicit substitutions): is x⁴yX³y ~ (x⁴YX³Y)^{±1} in ⟨x,y | XXXYxxxYXyyxYXXXYxxxy⟩? Its quotients onto PSL(2,27), PSL(2,29), PSL(2,53), A₉ do not separate. | **proved** per refuted candidate (certificates); **open** for 3 orbits (§3.3) |
| 9 | F₅ = V20b. Seeded closed search (seeds A₅ c28, 7,140 states; B₅ c32, 240 states) **closed at cap 34**: 493,670 orbits expanded, 2,735,931 coincidences, 443 stabiliser elements, **0 outside D₆**. Census at cap 34: T(2,5) and T(2,11) only, 493,584 comparisons, 0 outside D₆. Lemma D: 4 candidates in 1 orbit (ratio diag(1,−1)), **refuted** by a homomorphism to S₆. | **computed**; the refutation is **proved** (certificate) |
| 10 | F₆ (closed at cap 32, 13,567 orbits) and F₈ (closed at cap 36, 26,148 orbits), seeded with B_c only (the T(2,5) enumeration for A_c costs as much as for c = 3: A₆ at cap 30 did not finish in 300 s, A₈ was stopped): 0 frames outside D₆; no partner carries two torus relators, so no Lemma D candidate. | **computed** |
| 11 | C4 (L2), the T(2,n) ↔ T(5,k) chain uniformly. | **open**. The keys of the 57 known families fall into a few arithmetic progressions (§4) |

## 1. Setting

F_c = (r_A, r_B) = (x⁴yXy, y^{c+1}xY^cx) presents the trivial group iff c ≢ 1 (mod 3) (Lean, R29 `FamilyF`). Γ = ⟨ρ_A, ρ_B⟩ ⊆ stab F_c and μ(Γ) = D₆ = ⟨R_A, R_B⟩, of order 12, which is maximal finite in GL₂(ℤ). The families through F_c are A_c (type T(2,5), key key_A(c) = (ab)^{c+2}(a⁻¹b)^{c−1} ∈ Ḡ = ℤ/5∗ℤ/2, length 4c+2) and B_c (type T(2,2c+1), key (a^cb)³(ab)², length 10).

After Round 30:

- the B-half of (E_c) was proved for all c ≥ 2;
- B_c was proved to have no T(m ≥ 3) junction for c > 16, and this was computed for c = 3–40;
- Lemma 3.1 excluded cusp classes of A_c, for every m ≥ 2;
- the A-half of (E_c) and the F-slope T(m ≥ 3) question for A_c were open beyond finitely many c. These are R30 Lead 2, solved here.

## 2. The A-family, uniformly in c

### 2.1 Target words

In Ḡ = ⟨a, b | a⁵, b²⟩, every element that is not conjugate into a factor is conjugate to a cyclic word a^{e₁}b a^{e₂}b ⋯ a^{e_k}b with e_i ∈ {1,2,3,4}. By the normal form theorem, the cyclic sequence (e_i) (the *syllables*) is a conjugacy invariant.

A T(2,·) or T(m,·) Ḡ-solution of A_c is a word W conjugate to key_A(c) or to its inverse. (Normalising over ι : a ↦ a⁻¹ gives the same two classes.) These two classes are

- K₊ = (ab)^{c+2}(a⁻¹b)^{c−1}, syllables 1^{c+2}4^{c−1}, and
- K₋ = (ab)^{c−1}(a⁻¹b)^{c+2}, syllables 1^{c−1}4^{c+2}.

Call a cyclic word *good* if all its syllables are 1 or 4. For c ≥ 3 a target satisfies:

**(†)** it is good, it has 2c+1 ≥ 7 syllables, at least two of them are 1, and at least two are 4.

### 2.2 Christoffel facts

Let u = (α, β) with gcd(α, β) = 1 and α ≥ β ≥ 1. The sign of β does not matter: the Ḡ-images at (α, −β) equal those at (α, β), because b = b⁻¹. Let p be the lower Christoffel word of u, and p = q q′ its standard factorization into the Christoffel words of the two Farey parents (q is the *left* parent, as in R28). Images in Ḡ are γ = p̄, η = q̄, η′ = q̄′. The following facts are standard [Berstel–Lauve–Reutenauer–Saliola, *Combinatorics on Words: Christoffel Words and Repetitions in Words*, CRM Monogr. 27, AMS 2008, Part I; Borel–Laubie 1993]. For β ≥ 2:

- **(C1)** p = xwy, q = xw₁y, q′ = xw₂y, with w, w₁, w₂ palindromes and **w = w₁yxw₂ = w₂xyw₁**.
- **(C2)** If k < α/β < k+1: the y's are isolated, every x-run of p has length k or k+1, and p begins with x^{k+1}y. Since q ends with y and q′ begins with x, the runs of q and q′ are runs of p.

Consequences, each a few lines from (C1)–(C2):

- **(F1)** lcp(q′, p) = |q′| − 1, because p = x w₂ x y w₁ y and q′ = x w₂ y.
- **(F2)** lcs(q, p) = |q| − 1, because p = x w₂ x y w₁ y and q = x w₁ y.
- **(S/L)** |w₁| ≠ |w₂|.
  - *Case S* (|w₁| < |w₂|): comparing the two factorizations of w, w₂ begins with w₁y and ends with yw₁. So q is a prefix of q′. Also lcs(q, q′) = |q| − 1, since q′ ends with x y w₁ y.
  - *Case L* (|w₁| > |w₂|): w₁ begins with w₂x and ends with xw₂. So q′ is a suffix of q, and lcp(q, q′) = |q′| − 1.
- **(P)** If 1 < α/β < 2, both p and q begin with xxy. (q is a prefix of p of length ≥ 3: if |q| = 2 then q = xy, and p = xy·q′ would begin with xy.)
- **(FW)** Fine–Wilf: for distinct primitive words u ≠ v, the infinite powers u^∞ and v^∞ have a common prefix (and, symmetrically, suffix) of length at most |u| + |v| − 2. Christoffel words are primitive.

All of (C1), (C2), (F1), (F2), (S/L) and (P) are asserted by `experiments/round31_family_ahalf.py` [1] for every F-slope with 2 ≤ β ≤ 400 (73,016 slopes, 0 failures).

### 2.3 Blocks, seams and the two-front lemma

**Blocks.** For k ∈ ℤ let B(k) = p^k q ∈ F₂.

- For k ≥ 0, B(k) is a positive word that begins with x and ends with y.
- For k ≤ −1, B(k) = p^{k+1} q′^{−1} (because p = qq′). It is a negative word that begins with Y and ends with X.

So a product of blocks of one sign has junction letters y|x or X|Y. It has isolated y's, its x-runs are runs of p, q, q′, and as a cyclic word it is freely and Ḡ-cyclically reduced. The words to be classified are:

- T(2,·): W = p^A q p^B q = B(A)B(B);
- T(m,n): W = B(n+s) B(s)^{m−1}, as in R29 Theorem A_m and R30 §1.1.

**Seam lemma.** Let a cyclic word be a concatenation of linear pieces, each Ḡ-reduced, and let J of the junctions be non-reduced. Then every syllable of its Ḡ-cyclic reduction is an unchanged syllable of a piece, except for at most J syllables.

*Proof.* In a free product, a syllable of the reduced form that is not an original syllable is a product of original a-syllables from a cyclic segment whose interior is trivial in Ḡ. Such a segment must contain a non-reduced junction: otherwise its interior is a non-empty reduced word. Distinct segments are disjoint. ∎

**Two-front lemma.** Let P be a positive word and N a negative word, both with isolated y's and x-runs of length ≤ 4, and let W = PN cyclically. Put d₁ = |lcs(P, N⁻¹)| and d₂ = |lcp(P, N⁻¹)|.

- (a) If d₁ + d₂ ≥ min(|P|, |N|), then in the free cyclic reduction of W all letters of P, or all letters of N, cancel. Apart from at most one syllable, the Ḡ-reduced word consists of (possibly shortened) x-runs of the surviving word, with that word's sign.
- (b) Otherwise the free cyclic reduction is P′N′. Here P′ is P with its first d₂ and last d₁ letters removed, and N′ is N with its first d₁ and last d₂ letters removed. P′N′ is already Ḡ-cyclically reduced: its syllables are the x-runs of P′ and N′, with signs.

*Proof.*

- Free cancellation in the cyclic word PN happens only at the two junctions. It removes lcs(P, N⁻¹) at P|N and lcp(P, N⁻¹) at N|P.
- In case (b) the two zones are disjoint. Afterwards the letters meeting at each junction are {x, Y} or {y, X}: the pairs x,X and y,Y are excluded by maximality, and these letters do not interact in Ḡ. P′ and N′ keep isolated y's and runs ≤ 4.
- In case (a), cancel first at P|N and then at N|P. Both zones are prefixes or suffixes of P and N⁻¹, so the second zone reaches the end of P or of N. The surviving single-signed word is freely reduced. Closing it up makes one junction, and the seam lemma applies with J = 1. ∎

**(Q)** Take 1 < α/β < 2, so all runs are 1 or 2, and suppose case (a) occurs. If N cancels, all syllables but at most one are 1 or 2, so W has at most one syllable 4. If P cancels, W has at most one syllable 1. By (†), W is not a target for c ≥ 3.

### 2.4 Theorem A2 and its proof

**Theorem A2.** Let c ≥ 3, let u be an F-slope (1 ≤ α/|β| ≤ 5/2), and let A, B be any integers. Then γ^Aηγ^Bη is Ḡ-conjugate to key_A(c)^{±1} iff u = (1, ±1) and (A,B) ∈ {(c+1,−c), (−c,c+1), (c−2,−c−3), (−c−3,c−2)}.

The proof does not use the parity of n = A − B, nor R28's windows on n and B.

*Proof.* W(A,B) ~ W(B,A) by cyclic rotation, so assume A > B. Write B = −m when B < 0.

**Step 1: β = 1**, so u ∈ {(1,1), (2,1)} and q = x.

- **u = (1,1)**, γ = ab, η = a.
  - If B ≥ 0, W is positive and reduced, with cyclic syllables (2, 1^{A−1}, 2, 1^{B−1}) for B ≥ 1, or (3, 1^{A−1}) for B = 0. Not good.
  - If B = −m < 0 ≤ A, then a(ba⁻¹)^m a = (ab)(a⁻¹b)^{m−1}, so W = (ab)^{A+1}(a⁻¹b)^{m−1}, which is cyclically reduced with syllables 1^{A+1}4^{m−1}. This equals K₊ iff (A,B) = (c+1, −c), and K₋ iff (A,B) = (c−2, −c−3).
  - If A < 0, then γ^kη = (ab)^{k+1}b, so W = (ba⁻¹)^{−A−1}b(ba⁻¹)^{m−1}b contains only the letters a⁻¹ and b. Each of its two junctions can cancel b·b once and then merge a⁻¹a⁻¹ = a⁻² ≠ 1, which stops the cascade. So all syllables are −1 or −2, there is no syllable 1, and W is not a target.

  Undoing the normalisation A > B gives the four pairs, and u = (1,−1) gives the same words.
- **u = (2,1)**, γ = a²b, η = a.
  - If A > B ≥ 0, W is positive with cyclic syllables (3, 2^{A−1}, 3, 2^{B−1}) for B ≥ 1, or (4, 2^{A−1}) for B = 0. All of these are < 5, so the word is reduced. It has a bad syllable or only one syllable.
  - If A ≥ 1 > 0 > B = −m, then a(ba⁻²)^m a = a(ba⁻²)^{m−1}ba⁻¹, and W ~ ab(a²b)^{A−1}a(ba⁻²)^{m−1}b. This is reduced, with syllables (1, 2^{A−1}, 1, (−2)^{m−1}). It contains 2 or 3 unless A = m = 1, which gives (ab)², too short.
  - If A = 0, W ~ a²(ba⁻²)^m. The final a⁻² cancels against a², the two b's then cancel, and two a⁻² merge into a⁻⁴ = a. The result has syllables (1, 3^{m−3}) for m ≥ 3, and at most one syllable for m ≤ 3. Either way at most one syllable is good.
  - If A < 0, W = (ba⁻²)^{k−1}ba⁻¹(ba⁻²)^{m−1}ba⁻¹ with k = −A. This is reduced, with syllables −2 and −1, and −2 occurs since m ≥ 2.

  So there is no solution at (2, ±1).

**Step 2: β ≥ 2 and 2 < α/β ≤ 5/2.** Every run is 2 or 3, so every original syllable is ±2 or ±3, which is bad. W = B(A)B(B) has at most 2 non-reduced junctions, so by the seam lemma at most 2 of its syllables are good, against 2c+1 ≥ 7 by (†).

**Step 3: β ≥ 2 and 1 < α/β < 2.** If B(A) and B(B) have the same sign, W is single-signed and reduced: it has no 4, or no 1. Otherwise A ≥ 0 > B = −m. Take P = p^A q and N = p^{1−m}q′^{−1}, so N⁻¹ = q′p^{m−1}.

- **(i) A = 0.**
  - Case S: q is a prefix of q′, so d₂ ≥ |q| = |P|.
  - Case L: d₂ = lcp(q, q′) = |q′| − 1. Also d₁ = |q| − 1 by (F2) if m ≥ 2, and d₁ = |q′| if m = 1 (q′ is a suffix of q). So d₁ + d₂ ≥ |P| (m ≥ 2) or ≥ |N| (m = 1).

  In both cases we are in case (a), and (Q) excludes W.
- **(ii) A ≥ 1, m = 1.** d₂ = |q′| − 1 by (F1), and d₁ = lcs(q, q′) ≥ min(|q| − 1, |q′|). So d₁ + d₂ ≥ |q′| = |N|: case (a), excluded.
- **(iii) A ≥ 1, m ≥ 2.** d₁ = |q| − 1 by (F2) and d₂ = |q′| − 1 by (F1). So d₁ + d₂ = |p| − 2 < min(|P|, |N|): case (b). By (P), p begins with xxy.
  - If A ≥ 2, the second p of P is untouched and preceded by a y. This gives the syllable 2.
  - If m ≥ 3, the second p⁻¹ of N is untouched; it ends with YXX and is followed by a Y. This gives the syllable −2 ≡ 3.
  - If (A, m) = (1, 2), then N′ consists of the inverse of the prefix of p of length |q′| + 1 ≥ 3, followed by the first letter Y of q′^{−1}. So N′ ends with YXX·Y: syllable 3.

  In every sub-case W has a bad syllable.

So there are no solutions with β ≥ 2. ∎

### 2.5 Theorem Am and its proof

**Theorem Am.** Let c ≥ 3, u an F-slope, m ≥ 3, |n| ≥ 3 and s ∈ ℤ. Then W = γ^{n+s}η(γ^sη)^{m−1} is not Ḡ-conjugate to key_A(c)^{±1}.

*Proof.* Write B₁ = B(n+s) and B₂ = ⋯ = B_m = B(s).

**Step 1: β = 1.**

In each case below, W has a syllable 2 or 3, or at most one syllable ≠ 1, or at most one syllable ≠ 4, or at most two syllables. By (†), none of these is a target.

- **u = (1,1).** Positive blocks are (ab)^k a; negative blocks are (ba⁻¹)^{|k|−1}b.
  - **s ≥ 1.** B₂B₃ = ⋯b·a·a·b⋯ gives a², flanked by b's inside B₂ and B₃. Those b's are untouched, because every other junction is a|b, b|a, a|a or b|b, and none of them reaches inside B₂ or B₃.
  - **s ≤ −3.** B(s) has at least two letters a⁻¹. The cancellation b·b at B₂|B₃ gives a⁻², flanked by b's inside B₂ and B₃: syllable 3.
  - **s = −2.** B(−2) = ba⁻¹b, so B₂⋯B_m collapses to b a^{−(m−1)} b.
    - For n ≥ 3, W = (ab)^{n−2}ab·a^{−(m−1)}b has syllables (1^{n−1}, −(m−1)). If m ≡ 1 (mod 5), the cascade merges two 1's into a 2.
    - For n ≤ −3, W reduces to (−(m+1), (−1)^{|n|−1}). Further cascades again leave at most one syllable ≠ −1.
  - **s = 0.**
    - For n ≥ 3, W = (ab)^n a^m ~ [a^{m+1}]b(ab)^{n−1}, with at most one syllable ≠ 1. This persists if a^{m+1} = 1, when two a's merge into a².
    - For n ≤ −3, W = (ba⁻¹)^{|n|−1}b a^{m−1}, with at most one syllable ≠ −1.
  - **s = −1.**
    - For n ≥ 3, W = (ab)^{n−1}a b^{m−1}, which is (ab)^n or ~ a²b(ab)^{n−2}.
    - For n ≤ −3, W = (ba⁻¹)^{|n|}b^m, which is (ba⁻¹)^{|n|} or reduces to (−2, (−1)^{|n|−2}).
- **u = (2,1).** Positive blocks are (a²b)^k a; negative blocks are (ba⁻²)^{|k|−1}ba⁻¹. No block ends with b.
  - **s ≥ 1.** B₂B₃ gives a·a² = a³, flanked by b's inside B₂ and B₃.
  - **s ≤ −2.** B₂ begins with b. Its neighbours end in a^{±1} and the right neighbour B₃ begins with b, so B₂ is untouched, and it contains a⁻².
  - **s = 0.**
    - For n ≥ 3, W = (a²b)^n a^m. Only the first a² merges with a^m. If a^{m+2} = 1, the cascade also merges the second and the last copies of a² into a⁴, and copies 3, …, n−1 survive. For n = 3 the result has a single syllable.
    - For n ≤ −3, W = (ba⁻²)^{|n|−1}b a^{m−2}, and the same argument applies with a⁻².
  - **s = −1.**
    - For n ≥ 3, B₁ = (a²b)^{n−1}a. Only its first a² meets B_m's final a⁻¹, so the second a² survives.
    - For n ≤ −3, all junctions are a⁻¹|b, and a⁻² survives.

**Step 2: β ≥ 2 and 2 < α/β ≤ 5/2.** The blocks form at most two sign stretches (B₁ and B₂⋯B_m), so there are at most 2 non-reduced junctions. As in Theorem A2, at most 2 syllables are good.

**Step 3: β ≥ 2 and 1 < α/β < 2.** Single-signed words are excluded as before. Otherwise one of the following holds.

- **(I) s ≥ 0 > n+s.** P = B₂⋯B_m and N = B₁.
  - (I.1) s ≥ 1, n+s ≤ −2. Here d₂ = |q′| − 1 by (F1) and d₁ = |q| − 1 by (F2), so case (b). The front of depth d₂ < |p| stays inside the first p of B₂; the other front stays inside the last q of B_m. Since m ≥ 3, the q of B₂ is untouched and preceded by y. So xxy gives the syllable 2.
  - (I.2) s ≥ 1, n+s = −1. N = q′^{−1}, d₂ = |q′| − 1, and d₁ ≥ min(|q| − 1, |q′|). Case (a).
  - (I.3) s = 0. W = p^n q^m with n ≤ −3, P = q^m, N = p^n.
    - d₁ = |q| − 1 by (F2).
    - d₂ = |q| + lcp(q^{m−1}, q′p^{|n|−1}). This equals |p| − 1 in case L (using lcp(q, q′) = |q′| − 1), and is at most |q| + |p| − 2 in case S, by (FW).
    - In case (b), case L: copies 2, …, |n|−1 of p⁻¹ are untouched, so syllable 3.
    - In case (b), case S: |N′| ≥ 3|p| − (|q| − 1) − (|q| + |p| − 2) = 2|q′| + 3 ≥ |p| + 4. So N′, a factor of (p⁻¹)^ℤ, contains every cyclic factor of length 4 of p⁻¹, in particular YXXY. That gives syllable 3.
    - Case (a) is excluded by (Q).
- **(II) s < 0 ≤ n+s.** P = B₁ and N = B₂⋯B_m.
  - (II.1) s ≤ −2. If n+s = 0 we are in case (a): in case S, d₂ ≥ |q| = |P|; in case L, d₁ + d₂ = |q| + |q′| − 2 ≥ |P|. If n+s ≥ 1, then d₁ = |q| − 1 and d₂ = |q′| − 1, so case (b). Both fronts stay inside B₂'s first p⁻¹ and B_m's q′^{−1}.
    - For s ≤ −3, the second p⁻¹ of B₂ is untouched: syllable 3.
    - For s = −2, B₂ = p⁻¹q′^{−1}. The remnant of its p⁻¹ ends with YXX, and is followed by the untouched q′^{−1}, which begins with Y: syllable 3.
  - (II.2) s = −1. Since p^{n−1}q = p^n q′^{−1}, W = p^n q′^{−m} with n ≥ 3, so P = p^n and N = q′^{−m}. d₂ = |q′| − 1 by (F1), and d₁ ≤ |p| + |q′| − 2 by (FW). In case (b), the factor y·xxy made of the last letter of copy 1 and the first three letters of copy 2 survives, because d₁ ≤ |p| + |q′| − 2 ≤ (n−1)|p| − 3. That gives syllable 2. Case (a) is excluded by (Q). ∎

The windows of R29/R30 (m ≤ L/2 + 1, |n| ≤ L/ℓ + 2, the s-window) are not needed: Theorem Am covers all (m, n, s).

### 2.6 Consequences

**Lifts (proved).**

- At u = (1, ±1), the 8 solutions have v = ab(W) = (t+2, ±t) with t = A + B ∈ {1, −5}, so v ∈ {(3, ±1), (−3, ∓5)}.
- χ₀ = 1, (P, Q) = (5, 2) and the frame Φ = [[1,−1],[0,1]] of A_c are the same for every c.
- So the lift data of R27 Theorem 4.6 / Corollary 4.7 are c-independent.

`round31_family_ahalf.py` [4] recomputes them with R28's `chi_lifts` for c = 3–300 and finds them identical: partner slopes (1,1) with R_B, and (4,1) with R_AR_BR_A. This is R29's table, now for every c ≥ 3.

**Corollary (proved, given R27–R30).** Let c ≥ 3.

1. *(E_c) holds.*
   - A-half: Theorem A2 together with R30 Lemma 3.1 (no cusp classes) and R28 Corollary 3.2 (every Ḡ-solution is Stab₀-equivalent to an F-slope or cusp solution). Also, key_A(c) is not a proper power, since its syllables 1^{c+2}4^{c−1} contain a unique maximal block of 1's.
   - B-half: R30 §4.
   - Hence **R29 Theorem 3.3 is unconditional for every c ≥ 3**: the T(2,·)-skeleton is Γ·{A_c, B_c}, with all reflections and frame comparisons in D₆.
2. *No T(m ≥ 3) junctions.*
   - A_c: Theorem Am together with R30 Lemma 3.1 and the reduction of R29 Theorem A_m (R30 §1.1).
   - B_c: R30 §4.4 (computer-generated uniform proof for c > 16) and R30 §3 (exact computation, c = 3–40).
   - Hence the torus skeleton of F_c (families reachable by T(m,·) junctions, m ≥ 2) is Γ·{A_c, B_c} ⊆ D₆-frames.
3. For c ≢ 1 (mod 3), Ŝ(F_c) ⊇ D₆, and D₆ is maximal finite. So **Ŝ(F_c) is finite iff Ŝ(F_c) = D₆ iff no bridge (a path through non-torus states between torus families) yields a frame outside D₆.** (L1) and (L2) are closed for every candidate of the family. What remains is exactly layer (L3).

**Remark: why C4 differs (proved).**

- For c = 2, (†) fails: K₋ = (ab)(a⁻¹b)⁴ has a single syllable 1.
- The proof shows that every F-slope solution beyond u = (1, ±1) must come from case (a) of the two-front lemma, i.e. from a word with exactly one syllable of the minority sign.
- At u = (β+1, β), (A,B) = (0,−3) these words have shape (a⁻¹b)^{β−1}(ab) (computed for every β ≤ 40, check [2]). This equals K₋ for c = 2 exactly when β = 5.
- This is C4's extra solution at (6, ±5) in R29's table. For c ≥ 3 such words have only one syllable 1, while K₋ has c − 1 ≥ 2.

### 2.7 Checks (computed)

Command: `python3 -B experiments/round31_family_ahalf.py --bch 400 --b2 40 --r2 16 --bm 16 --mm 9 --sm 5 --em 9 --cmax 300 --gsol 41,44`. Output: `results/round31_family_ahalf.txt`. All checks passed.

- [1] Christoffel facts (C1), (C2), (F1), (F2), (S/L), (P): 73,016 F-slopes, 2 ≤ β ≤ 400.
- [2] All 176,640 T(2,·) words with β ≤ 40, |A|, |B| ≤ 16 (all A > B, including even A − B), reduced directly in Ḡ:
  - good words at u ≠ (1,1) occur only at (β+1, β) with (A,B) = (0,−3), and have exactly one syllable 1;
  - at u = (1,1) the words have the shape predicted in Step 1.
- [3] All 130,438 T(m,·) words with β ≤ 16, 3 ≤ m ≤ 9, |s| ≤ 5, |n+s| ≤ 9: good words occur only at u = (1,1), and always with min(#1, #4) ≤ 1.
- [4] The χ-lifts are identical for c = 3–300.
- [5] Independent code path: R28's full Ḡ-solution enumerator (`round28_finiteness_gsol.py`, Corollary 3.2 windows, cusps included) at two new values, c = 41 (L = 166, 323,412 tests) and c = 44 (L = 178, 373,008 tests). It finds exactly the 8 predicted solutions and no cusp class. R29 had done this for c = 2–40, 45, 50, 60, 80.

These checks are a second check of the theorems on a finite box, not part of the proof. No Lean formalisation was attempted this round.

## 3. F₃ = R107: the bridge layer (computed)

Source: (xxxxyXy, yyyyxYYYx) = F₃ in its own form, with reference group D₆ given by the matrices "1,−3,0,−1; −1,0,−1,1; −1,0,0,−1". Seeds are exact family teleports (R30 Theorem T, `round30_bridgelemma_famenum.cpp`):

- A₃ = `5,2,xyxyxyxyxYXYXY,1,-1,0,1`;
- B₃ = `7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3`.

Validation at cap 17: f0 returns F₃ itself with frame I, and f1 returns (xxxxyXXXy, xyyyyxY) with frame [[0,1],[1,0]].

### 3.1 Closed searches

| run | result |
|---|---|
| famenum A₃ (T(2,5)), cap 28 | 190,630 seed states, 201 s (by \|r\|: 7: 172,786; 9: 9,434; 10: 7,256; 11: 168; 12: 650; 13: 322; 16: 12; 19: 2) |
| famenum B₃ (T(2,7)), cap 30 | 39,892 seeds, 142 s |
| famenum B₃ (T(2,7)), cap 32 | 243,468 seeds, 1,079 s (by \|r\|: 9: 238,164; 11: 4,528; 13: 392; 14: 194; 15: 132; 17: 48; 19: 8; 24: 2) |
| plain r25orb, cap 28 (store 30, prodcap 40) | closed: 34,971 expanded / 188,974 stored; 221,092 coincidences, 251 stabiliser elements, 0 outside D₆ |
| teleport-seeded r25orb, cap 28 (seeds A₃ c28 + B₃ c30) | closed: 37,821 expanded / 197,315 stored; 5,146 new roots; 453,095 coincidences, 285 stabiliser elements, **0 outside D₆**; generated group of order 12 |
| plain r25orb, cap 32 (store 33, prodcap 44), 4 M orbit budget | budget reached during the length-32 level. Every orbit of canonical length ≤ 31 is expanded, and the level-31 queue was empty before the budget was hit. So the search is **closed through canonical length 31**: 709,728 orbits. 1,456,979 expanded, 9,224,082 coincidences, 1,048 stabiliser elements, **0 outside D₆**. It has 37,821 orbits of length ≤ 28, the same number as the seeded cap-28 run but not the same set: the counts differ by one at lengths 26 and 28. Paths through lengths 29–31, and teleports, each reach orbits that the other run misses. |
| teleport-seeded r25orb, cap 32 (seeds A₃ c28 + B₃ c32; store 33, prodcap 44, 25 M orbit budget) | **closed at cap 32**: 1,738,967 orbits expanded, 4,258,575 stored, no budget hit, 557 s. Of the 434,098 seed lines, 80,821 became new roots and 353,277 were already stored; all 353,277 frame coincidences lie in D₆. 10,774,007 coincidences, 1,135 stabiliser elements, **0 outside D₆**; generated group of order 12. Orbits by length: 28: 21,992; 29: 68,154; 30: 155,577; 31: 458,913; 32: 1,018,500 |

A first attempt to seed the cap-32 checkpoint stopped at seed line 190,402, because the loaded store was already full (r25orb stops reading seeds when its orbit budget is reached). That attempt is superseded by the one-pass run with a 25 M budget, which has no budget hit and no pending orbits.

### 3.2 Junction census (`r26junc`)

**Cap 32** (the closed seeded search, 1,738,967 orbits of canonical length ≤ 32; 76 s):

- 5,162 have relator kinds (other, other);
- 1,733,804 have (other, torus);
- 1 has (torus, torus): F₃ itself.

The only torus families met are T(2,5) (1,689,363 occurrences) and T(2,7) (44,443). There are 1,733,804 comparisons and 1,733,806 hidden reflections, **0 outside D₆**.

**Cap 28**, 37,821 orbits:

- 319 have relator kinds (other, other);
- 37,501 have (other, torus);
- 1 has (torus, torus): F₃ itself, the T(2,5)/T(2,7) junction.

The only torus families met are T(2,5) (36,380 occurrences) and T(2,7) (1,123). There are 37,501 comparisons and 37,503 hidden reflections, **0 outside D₆**.

### 3.3 Family-length-1 test (Lemma D)

`experiments/round31_family_dpall.py` lists every candidate, unlike `doublepartner.py`, which prints only the first 50. A candidate is a non-torus partner w carrying two torus relators r, t whose teleport frames differ by an element outside D₆.

- Seeds A₃ c28 + B₃ c30 give 457,780 distinct partners; 3,136 have ≥ 2 torus relators (3,108 of them non-torus).
- There are **368 candidates in 51 orbits** under the signed permutations. Their ratios are (1,0,1,1) ×198, (1,0,0,−1) ×84, (1,0,−1,1) ×50, (0,1,1,0) ×28, (1,3,1,2) ×4, (2,−3,−1,1) ×4.
- By Lemma D(a), (w, r, t) is a bridge iff t̄ ~ r̄^{±1} in G_w = ⟨x,y | w⟩. A signed permutation carries one member of an orbit to another, so one representative per orbit decides the orbit.

| method | orbits refuted |
|---|---|
| homomorphisms G_w → S_n, n ≤ 5 (`round30_bridgelemma_separate.py`) | 15 |
| S₆, S₇ (same script) | 18 |
| all subgroups of index ≤ 9, coset action (`round31_family_lowindex.py`, GAP) | 13 (degrees 8, 9) |
| index ≤ 11 | 3 (degree 11) |
| epimorphisms onto PSL(2,q), q ≤ 61, and onto PSL(3,3), PSU(3,3), M₁₁, M₁₂, A₈, A₉, PSL(3,4), PSL(2,64) (`round31_family_gquot.g`) | 1 (PSL(2,31), degree 32) |
| **open** | **1** (orbit of size 4) |

- Every refutation is a pair of permutations X, Y with w(X,Y) = 1, under which r and t have different cycle types.
- `round30_bridgelemma_sepcheck.py`, an independent evaluator, accepts **50/50** certificates (`certificates/round31_family_sep_f3.txt`).
- None of the 51 representatives is separated by the abelianization.

**The open candidate.** w = XXXYxxxyXXXyxYYXyxxxy, r = XXXXYxxxY, t = XXXXyxxxy = r with y ↦ Y, frame ratio diag(1,−1).

- G_w^{ab} = ℤ, generated by x, since ab(w) = (0,1). r and t both map to −1, so only r ~ t (not r ~ t⁻¹) is possible.
- The Alexander module has Δ(1) = ±1, so no metabelian quotient can separate r and t: in M ⋊ ℤ, all elements with the same image in ℤ are conjugate modulo (1−t)M = M.
- GAP found epimorphisms onto PSL(2,27), PSL(2,29), PSL(2,53) and A₉. In each, the images of r and t are conjugate.
- A frozen-relator search (`round31_family_frozenbfs.py`: all cyclic words s ~ r^{±1} reachable by multiplying with conjugates of w^{±1}) does not reach t: |s| ≤ 44 (24,943 words) and |s| ≤ 48 (192,529 words).

So this candidate is **open**. If t̄ ~ r̄ held in G_w, Lemma D(b) would give diag(1,−1)·D₆ ⊆ Ŝ(F₃), an infinite group, and F₃ would be eliminated.

**Part 2: seeds A₃ c28 + B₃ c32.** The larger B₃ seed set gives more candidates (`results/round31_family_lemmaD_f3.txt`, part 2):

- 864,084 distinct partners; 3,936 have ≥ 2 torus relators (3,904 of them non-torus).
- **1,076 candidates in 144 orbits.** The 51 orbit representatives of part 1 all reappear (checked by script); 93 orbits (708 candidates) are new.
- Index ≤ 9 (`round31_family_lowindex.py`) refutes 88 of the 93 new orbits: 84 by cycle types, 4 by non-conjugacy inside the image group (3 images of order 60, 1 of order 336). Index ≤ 11 refutes 1 more (degree 10, cycle types).
- `round30_bridgelemma_sepcheck.py` checks cycle types only, so it accepts 84 of the 88 index-9 certificates. The new `round31_family_sepcheck.py` (pure Python) also computes the conjugacy class of R in the image group ⟨X,Y⟩ (as the closure of {R} under conjugation by X and Y) and checks T^{±1} ∉ class. It accepts **all 141** certificates of `certificates/round31_family_sep_f3.txt` (50 from part 1, 91 from part 2).
- Epimorphisms onto small simple groups (`round31_family_gquot_c32.g`, same list as for part 1) refute 2 of the 4 orbits left after index ≤ 11, both via PSL(2,31) (degree 32, cycle types).

The 4 orbits left by the low-index search (orbit size 8 each, ratio [[1,0],[1,1]]); the first and third are then refuted by PSL(2,31):

| w | r | t | abelian test |
|---|---|---|---|
| XXXXXXyxxyxxyXYxYXXYxxY | XXXXXXYxY | XXXXXYxxY | ab(w) = (−2,−1); r ~ t excluded, r ~ t⁻¹ possible |
| XXXXXYxyxxyXYxYXXXyxxxY | XXXXXXYxY | XXXXXYxxY | same |
| XXXXXXyxyxyXYxxYXYxxxY | XXXXXYxxY | XXXXYxxxY | ab(w) = (−1,−1); r ~ t excluded, r ~ t⁻¹ possible |
| XXXXYxyxyXYxxYXXXyxxxY | XXXXXYxxY | XXXXYxxxY | same |

No subgroup of index ≤ 11 separates them. For the second and fourth, GAP finds epimorphisms onto PSL(2,27), PSL(2,29), PSL(2,53) and A₉ (and onto no other group of the list), none separating; the same four groups, and only these, occur for the part-1 open candidate. All three also have exactly 14 conjugacy classes of subgroups of index ≤ 9 and 29 of index ≤ 11 (the two refuted part-2 orbits have 17 of index ≤ 11). **The three open candidates are one question (proved).** The substitutions α = (x ↦ X, y ↦ y), β = (x ↦ X, y ↦ yxx) and β′ = (x ↦ X, y ↦ yx) are automorphisms of F₂. They carry the three triples (w; r, t) (part 1; part-2 second row; part-2 fourth row) to the same cyclic relator w₀ = XXXYxxxYXyyxYXXXYxxxy, and the pairs {r, t} to the same pair of conjugacy classes {x⁴YX³Y, x⁴yX³y} up to inversion. So the three questions "t ~ r^{±1} in G_w" are equivalent. Found by `round31_family_whitehead.py` (Whitehead minimisation with tracked automorphisms; w₀ has minimal length 21 in its Aut F₂ orbit); checked again by direct substitution. The two part-2 orbits refuted by PSL(2,31) lie in a different Aut F₂ orbit of relators. If one of them has t̄ ~ r̄⁻¹ in G_w, Lemma D(b) puts the transvection [[1,0],[1,1]] (up to D₆) into Ŝ(F₃), and F₃ is eliminated.

**Frozen search on the 5 candidates open after index ≤ 11** (`round31_family_frozenbfs.py`, cap 48): t^{±1} is not reached. Visited cyclic words: 192,529 (the part-1 candidate) and 21,188, 18,159, 47,088, 41,325 (part 2). This is a bound, not a proof of non-conjugacy.

**Summary of the F₃ Lemma D status (computed / proved per certificate):** at seeds A₃ c28 + B₃ c32, 141 of 144 orbits are refuted and 3 are open: w = XXXYxxxyXXXyxYYXyxxxy (part 1), w = XXXXXYxyxxyXYxYXXXyxxxY and w = XXXXYxyxyXYxxYXXXyxxxY (part 2). The 3 are one question: is x⁴yX³y conjugate to (x⁴YX³Y)^{±1} in ⟨x, y | XXXYxxxYXyyxYXXXYxxxy⟩? Larger seed caps can create further candidates; the test is not complete at any cap.

### 3.5 F₅ = V20b, F₆, F₈ (computed)

Same pipeline, same reference matrices; family specs A_c = `5,2,(xy)^{c+1}x(YX)^{c−1}Y,1,−1,0,1` and B_c = `2c+1,2,(x^c y)⁴xYX^{c−1},0,1,1,−c`; source (xxxxyXy, y^{c+1}xY^cx). For c = 3, 5, 6, 8 every recovered matrix lies in the group of order 12 generated by the reference matrices (`results/round31_family_f568.txt`); the frames of A_c and B_c are [[1,−1],[0,1]] and [[0,1],[1,−c]].

| run | result |
|---|---|
| famenum A₅ (T(2,5)), cap 28 | 7,140 seeds, 245 s. The T(2,5) enumeration cost does not depend on c: cap 32 did not finish in 1,022 s |
| famenum B₅ (T(2,11)), cap 30 / cap 32 | 56 / 240 seeds (3 s / 21 s) |
| F₅ seeded r25orb, cap 30 (A₅ c28 + B₅ c30) | closed: 9,846 expanded / 50,913 stored; 64,524 coincidences, 80 stabiliser elements, 0 outside D₆ |
| **F₅ seeded r25orb, cap 34** (A₅ c28 + B₅ c32; store 35, prodcap 46) | **closed**: 493,670 expanded / 1,251,721 stored, 172 s; seeds 7,380 lines, 1,711 new roots, 5,669 seed coincidences in D₆; 2,735,931 coincidences, 443 stabiliser elements, **0 outside D₆**; group of order 12. Orbits by length: 30: 6,677; 31: 21,302; 32: 45,383; 33: 136,415; 34: 279,079 |
| F₅ census, cap 34 | 85 (other, other), 493,584 (other, torus), 1 (torus, torus) = F₅ itself. T(2,5) 493,411 and T(2,11) 175 occurrences; 493,584 comparisons, 493,586 hidden reflections, **0 outside D₆** |
| F₅ Lemma D (A₅ c28 + B₅ c32) | 14,608 partners, 148 with ≥ 2 torus relators (140 non-torus); **4 candidates, 1 orbit**: w = XXXXXYYxxxxxYXyyyxY, r = XXXXXXYxxxxxY, t = XXXXXXyxxxxxy, ratio diag(1,−1). **Refuted**: a homomorphism G_w → S₆ separates r and t by cycle type (`certificates/round31_family_sep_f5.txt`, accepted by both checkers). With seeds A₅ c28 + B₅ c30 there are 0 candidates |
| F₆, cap 32 (seeds B₆ c32: 18; A₆ c30 timed out) | closed: 13,567 expanded / 36,899 stored; 50,648 coincidences, 61 stabiliser elements, 0 outside D₆. Census: T(2,5), T(2,13) only, 0 outside D₆. No partner with ≥ 2 torus relators |
| F₈, cap 36 (seeds B₈ c36: 14; A₈ famenum stopped by hand after 22 s) | closed: 26,148 expanded / 75,839 stored; 91,078 coincidences, 75 stabiliser elements, 0 outside D₆. Census: T(2,5), T(2,17) only, 0 outside D₆. No partner with ≥ 2 torus relators |

The F₅ candidate has the same shape as F₃'s first open candidate: r = X^{c+1}Yx^cY, t = X^{c+1}yx^cy, ratio diag(1,−1), ab(w) = (0,±1). For F₅ a small quotient separates them; for F₃ none has been found.

## 4. C4 (L2): status

Not proved this round. A uniform treatment would need the analogue of Theorem A2 for every key of the T(2,n) ↔ T(5,k) chain.

The key lists of `results/round27_twisted_families_c4.fam` fall into a few arithmetic progressions of the syllable exponents. For example:

- T(5, 8+25j) has key (a^{5j−1} b a^{5j+4} b) in ℤ/(8+25j)∗ℤ/5;
- T(5, 17+25j) has key (a^{5j+1} b a^{5j+6} b);
- T(2, 21+16j) has key (a^{4+8j} b (a^{12+8j} b)⁴);
- T(2, 27+16j) has key (a^{7+8j} b (a^{15+8j} b)⁴).

The T(2,n) keys have 5 a-syllables and the T(5,k) keys have 2; all exponents are affine in j (up to inversion and cyclic rotation). **Lead:** run the symbolic engine of R30 (`round30_family_ecsym.py`, which handles exponents affine in (k, c)) on these affine progressions. For each progression this gives either a uniform proof of (E) with explicit exceptional j, or the next junction of the chain. The front/seam method of §2 does not apply directly, because these keys have large exponents.

## 5. Reproduction

```
# Theorems A2/Am: second checks (about 6 min)
python3 -B experiments/round31_family_ahalf.py --bch 400 --b2 40 --r2 16 --bm 16 --mm 9 --sm 5 --em 9 --cmax 300 --gsol 41,44

# F3 bridge layer (binaries: g++ -O2 -march=native -std=c++17 from round30_bridgelemma_famenum.cpp,
# round25_c4_orbit.cpp, round26_families_junctions.cpp)
REF="1,-3,0,-1;-1,0,-1,1;-1,0,0,-1"
famenum --fam 5,2,xyxyxyxyxYXYXY,1,-1,0,1 --cap 28 --out f0_c28.seeds
famenum --fam 7,2,xxxyxxxyxxxyxxxyxYXX,0,1,1,-3 --cap 30 --out f1_c30.seeds      # and --cap 32
r25orb --source xxxxyXy,yyyyxYYYx --cap 28 --store 30 --prodcap 40 --ref "$REF" --stop-infinite --save c28.ckpt
r25orb --load c28.ckpt --seeds tele_c28.seeds --cap 28 --store 30 --prodcap 40 --ref "$REF" --stop-infinite --save c28t.ckpt
r26junc --ckpt c28t.ckpt --lmax 28 --ref "$REF"
r25orb --source xxxxyXy,yyyyxYYYx --seeds tele_c32.seeds --cap 32 --store 33 --prodcap 44 --maxorbits 25000000 --ref "$REF" --stop-infinite
# Lemma D candidates and refutations
python3 -B experiments/round31_family_dpall.py --ref "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1" f0_c28.seeds f1_c30.seeds   # part 1
python3 -B experiments/round31_family_dpall.py --ref "1,-3,0,-1;-1,0,-1,1;-1,0,0,-1" f0_c28.seeds f1_c32.seeds   # part 2
python3 -B experiments/round30_bridgelemma_separate.py ...            # S_n, n <= 5 and n <= 7 (R30 script)
python3 -B experiments/round31_family_lowindex.py OPENFILE 9          # then 11 (GAP)
gap -q -o 2g experiments/round31_family_gquot.g < /dev/null
gap -q -o 2g experiments/round31_family_gquot_c32.g < /dev/null     # part 2
python3 -B experiments/round31_family_sepcheck.py certificates/round31_family_sep_f3.txt       # all 141 (both criteria)
python3 -B experiments/round30_bridgelemma_sepcheck.py certificates/round31_family_sep_f3.txt      # cycle types only (137)
python3 -B experiments/round31_family_frozenbfs.py XXXYxxxyXXXyxYYXyxxxy XXXXYxxxY XXXXyxxxy 44 400000
python3 -B experiments/round31_family_whitehead.py XXXYxxxyXXXyxYYXyxxxy:XXXXYxxxY:XXXXyxxxy XXXXXYxyxxyXYxYXXXyxxxY:XXXXXXYxY:XXXXXYxxY XXXXYxyxyXYxxYXXXyxxxY:XXXXXYxxY:XXXXYxxxY
# F5 = V20b (F6, F8 analogous with the specs of §3.5)
famenum --fam 5,2,xyxyxyxyxyxyxYXYXYXYXY,1,-1,0,1 --cap 28 --out f5a.seeds
famenum --fam 11,2,xxxxxyxxxxxyxxxxxyxxxxxyxYXXXX,0,1,1,-5 --cap 32 --out f5b.seeds
cat f5a.seeds f5b.seeds > f5.seeds
r25orb --source xxxxyXy,yyyyyyxYYYYYx --seeds f5.seeds --cap 34 --store 35 --prodcap 46 --maxorbits 25000000 --ref "$REF" --stop-infinite --save f5.ckpt
r26junc --ckpt f5.ckpt --lmax 34 --ref "$REF"
python3 -B experiments/round31_family_dpall.py --ref "$REF" f5a.seeds f5b.seeds
python3 -B experiments/round31_family_sepcheck.py certificates/round31_family_sep_f5.txt
```

## 6. Files written

- `research/round-31-family.md` (this report)
- `experiments/round31_family_ahalf.py`: second checks for Theorems A2/Am (Christoffel facts, T(2)/T(m) good-word classification, lift c-independence, optional R28 gsol)
- `experiments/round31_family_dpall.py`: complete Lemma D candidate listing with orbit representatives
- `experiments/round31_family_lowindex.py`: GAP low-index separation of Lemma D candidates
- `experiments/round31_family_gquot.g`, `experiments/round31_family_gquot_c32.g`: GAP epimorphisms onto small simple groups for the last candidates (parts 1 and 2)
- `experiments/round31_family_frozenbfs.py`: frozen-relator BFS (Lemma D, positive direction)
- `experiments/round31_family_whitehead.py`: Whitehead minimisation in F₂ with tracked automorphisms (shows the 3 open candidates are one question)
- `experiments/round31_family_sepcheck.py`: independent pure-Python check of separation certificates (cycle types, or conjugacy class in the image group)
- `results/round31_family_ahalf.txt`: output of the full check
- `results/round31_family_f3_teleport.txt`: F₃ pipeline logs (cap 28, cap 31/32)
- `results/round31_family_lemmaD_f3.txt`: candidate lists (parts 1 and 2), separation runs, open candidates, frozen BFS
- `results/round31_family_f568.txt`: F₅ = V20b, F₆, F₈ pipeline logs and the F₅ Lemma D candidate
- `certificates/round31_family_sep_f3.txt`: 141 refutation certificates (one per refuted orbit) and the 3 open orbits
- `certificates/round31_family_sep_f5.txt`: the refutation of the F₅ candidate orbit

## 7. Leads for Round 32

1. **The one open F₃ question** (§3.3; the 3 open orbits are equivalent under explicit automorphisms). Is x⁴yX³y conjugate to (x⁴YX³Y)^{±1} in ⟨x, y | XXXYxxxYXyyxYXXXYxxxy⟩? Options:
   - a positive answer: a longer frozen search, or a conjugator found by Knuth–Bendix or a small-cancellation analysis of the one-relator group. A positive answer **eliminates F₃** (Lemma D(b)).
   - a negative answer: a non-metabelian quotient of larger order, PSL(2,q) for larger q, or a Magnus–Moldavanskii (HNN) splitting of G_w and Collins' criterion for conjugacy.

   Raise the B₃ seed cap (34) to see whether the candidate set keeps growing. The F₅ analogue of the first candidate (same shape r = X^{c+1}Yx^cY, t = X^{c+1}yx^cy) is separated in S₆, so look for the F₃ obstruction in the same family of quotients with larger degree.
2. **Family length 2 for F₃.** E59's escape has family length 2 (R30 §2.4), and the layer that remains for F_c is exactly (L3). Run the R30 design (two consecutive frozen moves through a non-torus partner) on the non-torus multi-torus partners found here (3,904 for F₃ at seeds c28/c32, 140 for F₅).
3. **C4 chain via affine keys.** Feed the arithmetic progressions of §4 to R30's symbolic engine to prove (E) along each progression. This settles C4's (L2), the analogue of Theorems A2/Am for c = 2.
