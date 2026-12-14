# Round 36 — track `family`

2026-12-14. Track `family` of the [Round 36 plan](round-36-plan.md). Conventions, the disproof standard and the labels (**Lean**, **proved**, **computed**, **conjectured**, **heuristic**, **external**, **open**) are those of the Round 24 plan. Capitals are inverses. E(n) = (xⁿyx^{1−n}y, W), W = xyXYYYXYYYXyxyyy; D = ⟨ρ_E = (1,−1,0,−1), ρ_W = (−2,1,−3,2), −I⟩ (order 12; quadruple (a,b,c,d) = [[a,b],[c,d]]).

**No disproof is claimed.** Nothing here shows that some Ŝ(U) is finite. The main result is a uniform proof of the T(2,5)-side half of (E_n); together with Round 35 (T(2,2n−1) side) this closes the torus layers (L1) and (L2) of **every** E(n), n ≥ 4: all T(m,·) junctions (m ≥ 2) of both base families are known at every length, and all their hidden reflections lie in D. For the candidates E(n) (5 ∤ 2n−1), finiteness of Ŝ(E(n)) is therefore exactly a bridge (L3) question.

## 0. Results at a glance

| # | statement | label |
|---|---|---|
| **F** | **Theorem F (f1, T(2,·), every n ≥ 4).** In the T(2,5) base family f1 of E(n) (key c̄_n = 4·(332)^{n−2}·33·4·(322)^{n−2}·3 in Ḡ = ℤ/5 ∗ ℤ/2), the T(2,·) Ḡ-solutions at F-slopes (1 ≤ α/β ≤ 5/2) are exactly u = (7, ±3) with (A,B) ∈ {(n−1, −n), (−n, n−1)}. | **proved** (§1.3, hand proof; two-front lemma + Fine–Wilf on the run sequences). Second checks §1.7 |
| **Fm** | **Theorem Fm (f1, T(m ≥ 3,·), every n ≥ 4).** f1 has no T(m,ν) Ḡ-solution with m ≥ 3, \|ν\| ≥ 3 at any F-slope, for any twist s. | **proved** (§1.4, hand proof) |
| C | No cusp classes in f1, for every m ≥ 2 and n ≥ 3. | **proved** (§1.5, R30 Lemma 3.1 argument) |
| L | The χ-lift inputs of the 4 solutions do not depend on n; the T(2,·) partners of f1 are exactly (7,3) with R_src = ρ_E and (8,3) with R_src = (1,0,3,−1), both in D. | **proved** (§1.6); **computed** for n = 4–18 (`round28_finiteness_gsol.py`, R35, reproduced) |
| **E** | **Corollary: (E_n) holds for every n ≥ 4.** Both base families of E(n) have exactly 4 Ḡ-solutions, no cusp classes, two T(2,·) partner slopes each with reflections in D, and no T(m ≥ 3,·) junction. The torus skeleton of E(n) is D·{f0, f1}; Ŝ(E(n)) ⊋ D can only come from a bridge. | **proved** (F, Fm, C, L here; f0 half: R35 §2.2–2.3, computer-generated uniform analysis + enumeration) |
| E′ | f1 T(m ≥ 3) layer computed exactly (R30 `tmsol`, cusp lifting, `--check`): 0 solutions for n = 4, 5, 6 (n = 4 is new; R34 had n = 5, 6). | **computed** (§1.7) |
| **P3** | **C1, C2 have no irreducible image in PGL(3, ℂ)** (every such image would be infinite, since the image is perfect and contains elements of order 7 and 11 resp. 13). Proof: Scott's formula forces a hypergeometric (Levelt) triple; all 1575 (C1) resp. 2310 (C2) triples fail the fourth relation (minimum defect 0.085 resp. 0.098). | **computed** (floating point with a large margin and a positive control; §2.1) |
| P3′ | For every prime ℓ ∤ 2·3·7·11 (C1) resp. ℓ ∤ 2·3·7·13 (C2), C1 resp. C2 has no absolutely irreducible image in PGL(3, F̄_ℓ). | **computed** (§2.2: exact integer norms of the defect entries; gcd = 1 in all 28 (C1) and 42 (C2) Galois orbits; positive control (5,4,7,4) recovers its PSL(2,109) image as gcd = 109¹²) |
| P4 | Rigid (hypergeometric) images in PGL(n, ℂ), 4 ≤ n ≤ 7: none for C1 (116,424 triples) or C2 (319,319 triples). Non-rigid images for n ≥ 4 are not covered. | **computed** (§2.1) |
| C″ | C1, C2 remain undecided (trivial or not). | **open** |
| T | Theorem E (E(n) = 1 iff 5 ∤ 2n−1): no progress beyond R35's reduction to b^{10} central in L. | **open** |
| N | Census past total length 32 and new families: not attempted this round. | — |

Sections: §1 (E_n), §2 C1 and C2, §3 Theorem E and new families, §4 files and commands, §5 leads.

## 1. (E_n) on the T(2,5) side, for every n

### 1.1 Setting

E(n) has two base families (R34 §2). In **f1**, W ~ θ′(x⁵y²) is the torus relator (type T(2,5)), with frame Φ = (−1, 2, −3, 7) and representative rep₁ = θ′⁻¹(xⁿyx^{1−n}y) (`round35_family_efam.py`). Ḡ = ⟨a, b | a⁵, b²⟩, x ↦ a, y ↦ b.

**The key.** The cyclic a-syllable sequence of rep₁ in Ḡ is

  c̄_n = 4·(332)^{n−2}·33·4·(322)^{n−2}·3   (6n−7 syllables).

(Computed for n = 4..60 by `round36_family_f1check.py key`; it is also immediate from rep₁ = (XXXYXXYXXY)ⁿ·yxx·(yxxyxxyxxx)^{n−1}·yxx after free reduction.) Inversion of a cyclic word reverses the syllable sequence and negates it mod 5 (4 ↔ 1, 3 ↔ 2). Since c̄_n is conjugate to its reverse, the four classes c̄^{±1}, ι(c̄)^{±1} searched by R28's enumerator are two classes:

- **K₊ = c̄_n**: exactly two syllables 4, none equal to 1. The arcs between the 4's are Z₁ = (332)^{n−2}33 (length 3n−4) and Z₂ = (322)^{n−2}3 (length 3n−5).
- **K₋ = c̄_n⁻¹** (= ι(c̄_n)): exactly two syllables 1, none equal to 4; cyclically [1, X₂, 1, X₁] with
  X₁ = 22(322)^{n−2} = (223)^{n−2}22 (length 3n−4) and X₂ = 2(332)^{n−2} (length 3n−5).

Properties used below (n ≥ 4): all other syllables are 2 or 3 (**(†)**); X₁ contains "22", and contains neither "33", "323" nor "222"; X₂ contains "33"; T := rev(neg(X₂)) = (322)^{n−2}3 contains no "222"; K± contain at least two syllables 2 and two syllables 3, and at least two maximal blocks of syllables from {1,2} and two from {3,4}; K± are not proper powers (the arcs have different lengths).

**Words.** For u = (α, ±β) in F (1 ≤ α/β ≤ 5/2), p = lower Christoffel word, q = Christoffel word of the left Farey parent, p = qq′ (R28 `basis_for_slope`; for slope (7,3): p = xxxyxxyxxy, q = xxxyxxy, q′ = xxy). The sign of β does not matter in Ḡ (b = b⁻¹). Blocks B(k) = p^k q (k ≥ 0, positive, begins with x, ends with y) and B(k) = p^{k+1}q′⁻¹ (k ≤ −1, negative, begins with Y, ends with X). T(2,·) words W = B(A)B(B); T(m,ν) words W = B(ν+s)B(s)^{m−1} (R29/R30). A Ḡ-solution is such a W conjugate in Ḡ to K₊ or K₋.

**Notation.** r(w) = sequence of x-run lengths of a positive word w ending in y (one entry per y); neg(e) = 5 − e on {2,3}; rev = reversal; pref_k, suff_k = first / last k entries; β_q, β_{q′} = numbers of y's in q, q′ (β = β_q + β_{q′}).

### 1.2 Tools

- **Christoffel facts** (R31 §2.2, standard): for β ≥ 2, (C1) p = xwy = x w₂ x y w₁ y, q = x w₁ y, q′ = x w₂ y, w₁, w₂ palindromes, w = w₁yxw₂ = w₂xyw₁; (C2) runs of p, q, q′ are ⌊α/β⌋ or ⌈α/β⌉; (F1) lcp(q′, p) = |q′| − 1; (F2) lcs(q, p) = |q| − 1; (S/L) case S: q is a prefix of q′; case L: q′ is a suffix of q, lcp(q, q′) = |q′| − 1; (FW) Fine–Wilf.
- **Run facts** (proved; all asserted for β ≤ 100 by `f1check christ`), for 2 < α/β ≤ 5/2:
  - (R) r(q) = pref_{β_q} r(p), r(w₁) = suff_{β_q} r(p), r(xw₂x) = pref_{β_{q′}} r(p). (q is a prefix of p ending in y; yw₁y is a suffix of p; xw₂xy is a prefix of p.) r(q′) is r(xw₂x) with its last entry decreased by 1.
  - (I) all runs are 2 or 3, and the 3's are isolated in the cyclic run sequences of p, of q (u ≠ 5/2), of p^s q (s ≥ 1, u ≠ 5/2) and of p^j q′ (j ≥ 1). (Each is conjugate to a Christoffel word whose slope lies in [2, 5/2]: 2/1 and 5/2 are Farey neighbours, so every slope strictly between them has both parents in [2, 5/2]; a balanced cyclic word with 3-density ≤ 1/2 has isolated 3's.) Consequently a positive stretch has isolated 3's and a negative stretch (syllables neg(r)) has isolated 2's.
  - (FWs) a finite sequence with periods a and b and length ≥ a + b − gcd(a,b) has period gcd(a,b). Christoffel words are primitive, so r(p) is not a proper power.
- **Two-front lemma** (R31 §2.3). For W = PN cyclically (P positive, N negative), d₁ = |lcs(P, N⁻¹)|, d₂ = |lcp(P, N⁻¹)|: (a) if d₁ + d₂ ≥ min(|P|, |N|), all of P or all of N cancels; (b) otherwise the free cyclic reduction is P′N′ (P′ = P minus its first d₂ and last d₁ letters, N′ = N minus its first d₁ and last d₂ letters), already Ḡ-cyclically reduced, with syllables the x-runs of P′ and N′ (with signs).
- **Lemma CA (case (a) at 2 < α/β ≤ 5/2; proved).** In case (a) the Ḡ-reduced word has at most one syllable outside {2,3}.
  *Proof.* The surviving word S is a segment of P (or N), positive (or negative), cyclically reduced in F₂. Its interior x-runs are full runs (2 or 3, giving syllables 2, 3 with either sign). If S begins and ends with x, the two (possibly shortened) end runs merge cyclically into one run; if exactly one end is x, that end run is the only possibly shortened one and no Ḡ-cancellation occurs; if both ends are y, the end runs are full and the closing junction b·b = 1 merges two full runs (a cascade if the sum is 5); by the seam lemma (R31) at most one syllable of the reduced word is not an original full run. In all cases at most one syllable is outside {2,3}. ∎
  Since K± have two syllables outside {2,3}, **case (a) never gives a solution at 2 < α/β ≤ 5/2.**

### 1.3 Theorem F (T(2,·)) and its proof

**Theorem F.** Let n ≥ 4, u ∈ F, A, B ∈ ℤ. Then W = γ^Aηγ^Bη is Ḡ-conjugate to K₊ or K₋ iff u = (7, ±3) and (A, B) ∈ {(n−1, −n), (−n, n−1)}; the class is then K₋.

*Proof.* W(A,B) ~ W(B,A) by rotation, and W(A,A) is a proper square while K± are not proper powers; so assume A > B.

**Step 1: β = 1** (u = (1,1) or (2,1), q = x).
- u = (1,1), γ = ab, η = a. (i) A > B ≥ 0: W is positive with cyclic syllables (2, 1^{A−1}, 2, 1^{B−1}) or (3, 1^{A−1}): at most two syllables ≠ 1, against ≥ 15 syllables in {2,3}. (ii) B = −m < 0 ≤ A: W = (ab)^{A+1}(a⁻¹b)^{m−1}, syllables 1 and 4 only (K± contain 2 and 3). (iii) A < 0: only letters a⁻¹, b; syllables in {3,4} (R31 Step 1), no 2.
- u = (2,1), γ = a²b, η = a (R31 Step 1 computations): (i) A > B ≥ 0: (3, 2^{A−1}, 3, 2^{B−1}) or (4, 2^{A−1}): no 1 and at most one 4. (ii) A ≥ 1 > 0 > B = −m: (1, 2^{A−1}, 1, 3^{m−1}): two 1's, but the arcs 2^{A−1}, 3^{m−1} are constant, while X₁, X₂ both contain 2 and 3. (iii) A = 0: (1, 3^{m−3}) (one 1). (iv) A < 0: (3^{k−1}, 4, 3^{m−1}, 4): two 4's, but the arcs contain no 2, while Z₁, Z₂ do.

**Step 2: β ≥ 2, 1 < α/β < 2** (runs 1, 2; positive syllables {1,2}, negative {4,3}). Same-sign words are reduced with syllables in {1,2} or in {3,4}. Mixed words: in case (a) all syllables but at most one lie in {1,2} or all but one in {3,4} (same argument as Lemma CA); in case (b) W′ = P′N′ has exactly one maximal {1,2}-block. K± contain 3's and 2's and at least two maximal {1,2}-blocks. No solution.

**Step 3: β ≥ 2, 2 < α/β ≤ 5/2.** Same-sign words are reduced with all syllables in {2,3}: excluded by (†). So A ≥ 0 > B = −m, P = p^A q, N = p^{1−m}q′⁻¹, N⁻¹ = q′p^{m−1}. If A = 0, or if m = 1, we are in case (a) (R31 Step 3 (i), (ii); these use only (F1), (F2), (S/L)), excluded by Lemma CA. So A ≥ 1, m ≥ 2, and d₂ = |q′| − 1 (F1), d₁ = |q| − 1 (F2), d₁ + d₂ = |p| − 2: case (b).

**Lemma R2 (remnants; proved, and asserted for β ≤ 100, A ≤ 4, m ≤ 5 by `f1check christ`).** P′ = x y w₁ y p^{A−1} x and N′⁻¹ = y p^{m−2} x w₂ x y. The junctions are x|Y and Y|x, and the cyclic Ḡ-syllables of W are

  [1, Y₁, 1, Y₂],  Y₁ = r(w₁) r(p)^{A−1},  Y₂ = neg rev(r(p)^{m−2} pref_{β_{q′}} r(p)).

*Proof.* The first |q′| − 1 letters of p are xw₂ and the last |q| − 1 letters of q are w₁y (C1), which gives P′; the first |q′| − 1 letters of N⁻¹ = q′p^{m−1} are xw₂ and its last |q| − 1 letters are w₁y, which gives N′⁻¹. P′ begins with xy and ends with yx (p ends in y), so its end runs have length 1; N′ begins and ends with Y, so all its runs are full. The runs come from (R). ∎

So W has exactly two syllables 1 and no 4: W ≁ K₊, and W ~ K₋ iff {Y₁, Y₂} match {X₁, X₂} with the 1's aligned, i.e. (Y₁, Y₂) = (X₁, X₂) or (X₂, X₁). Y₁ is a factor of the cyclic run sequence of p, so its 3's are isolated (I); X₂ contains "33". Hence

  **(E1)** suff_{β_q} r(p) · r(p)^{A−1} = X₁   and   **(E2)** r(p)^{m−2} · pref_{β_{q′}} r(p) = T = (322)^{n−2}3.

**Lemma E2 (proved).** If (E2) holds with m ≥ 3, then r(p) = (3,2,2), i.e. u = (7,3), and m = n.
*Proof.* T is a prefix of r(p)^∞ of length (m−2)β + β_{q′} ≥ β + 1, so it has period β; it also has period 3. If 3 ∣ β, then r(p) = pref_β T = (322)^{β/3}, and primitivity gives β = 3. If gcd(β,3) = 1 and |T| ≥ β + 2, (FWs) makes T constant, which it is not. The remaining case |T| = β + 1 (m = 3, β_{q′} = 1) gives β = 3n − 6 ≡ 0 (mod 3), a contradiction. With r(p) = (3,2,2) (β_{q′} = 1, pref₁ = (3)) T = (322)^{m−2}3, so m = n. ∎

**Lemma E1 (proved).** If (E1) holds with A ≥ 2, then u = (7,3) and A = n − 1. If A = 1 then β_q = 3n − 4.
*Proof.* For A ≥ 2, X₁ is a suffix of r(p)^A aligned at a period end, of length β_q + (A−1)β ≥ β + 1; its last β entries are r(p), and X₁ has period 3 and ends with 3,2,2. If 3 ∣ β, r(p) = (322)^{β/3}, so β = 3. If gcd(β,3) = 1 and |X₁| ≥ β + 2, X₁ would be constant. The case |X₁| = β + 1 forces A = 2, β_q = 1, i.e. q = xxxy, u = (5,2), |X₁| = 3 < 3n − 4. At u = (7,3), r(w₁) = (2,2), so (2,2)(322)^{A−1} = X₁ gives A = n − 1. ∎

*End of the proof of Theorem F.* If m ≥ 3, Lemma E2 gives u = (7,3), m = n; then (E1) with r(w₁) = (2,2) gives A = n − 1. If m = 2, (E2) says T = pref_{β_{q′}} r(p), so β_{q′} = 3n − 5; for A ≥ 2, |X₁| = β_q + (A−1)β ≥ 2β_q + 3n − 5 > 3n − 4, and for A = 1, r(p) = pref_{β_{q′}} r(p) · r(w₁) = T·X₁ = (322)^{2n−3} is a proper power. Undoing A > B gives the second pair; u = (7,−3) gives the same Ḡ-words. ∎

### 1.4 Theorem Fm (T(m ≥ 3,·)) and its proof

**Theorem Fm.** For n ≥ 4, u ∈ F, m ≥ 3, |ν| ≥ 3, s ∈ ℤ: W = γ^{ν+s}η(γ^sη)^{m−1} is conjugate to neither K₊ nor K₋.

*Proof.* Put k = ν + s.

**Step 1: β = 1.**
- u = (1,1) (B(k) = (ab)^k a, resp. (ba⁻¹)^{|k|−1}b). (i) s ≥ 1: the junctions B(s)|B(s) give a², and all other junctions are reduced or give a² as well; the syllables lie in {1, 2, 4}: no 3. (ii) s ≤ −3: B(s)|B(s) gives a⁻² (cascade stops), interior a⁻¹ survive; syllables in {1, 3, 4}: no 2. (iii) s = −2: B(s)^{m−1} collapses to b a^{−(m−1)} b; for k ≥ 0 the word is (1^{ν−1}, −(m−1)) (or (2, 1^{ν−3}) after a cascade), for k < 0 it is ((−1)^{j−2}, −(m+1)) (j = −k ≥ 5) or ((−1)^{j−4}, −2): at most two syllables outside {1,4}, or at most 3 syllables. (iv) s = −1: W = B(ν−1)b^{m−1} is a single block up to one letter: all syllables but at most one are 1, or all are 4. (v) s = 0: W = (ab)^ν a^m or (ba⁻¹)^{|ν|−1}ba^{m−1}: all syllables but at most two equal 1, resp. 4. K± have ≥ 15 syllables in {2,3} and contain both 2 and 3: no solution.
- u = (2,1) (B(k) = (a²b)^k a, resp. (ba⁻²)^{|k|−1}ba⁻¹). (i) s ≥ 1, k ≥ 1: (3, 2^{k−1}, (3, 2^{s−1})^{m−1}), no 1 and no 4. s ≥ 1, k = 0: one 4 only. s ≥ 1, k ≤ −1: (3^{|k|−1}, 1, 2^{s−1}, (3, 2^{s−1})^{m−2}, 1): two 1's, but the arc 3^{|k|−1} has no 2. (ii) s ≤ −1, k ≥ 1: (1, 2^{k−1}, 1, (3^{|s|−1}, 4)^{m−2}, 3^{|s|−1}): a 1 and a 4. s ≤ −1, k = 0: one non-reduced junction, so at most one syllable outside the original syllables {1, 3, 4}: at most one 2, while K± have ≥ 3n − 6 ≥ 6 syllables 2. s ≤ −1, k ≤ −1: negative and reduced, syllables {3, 4}. (iii) s = 0: (a²b)^ν a^m → (m+2, 2^{ν−1}) or (4, 2^{ν−3}); the negative analogue gives (3^{|ν|−1}, m−2) or (1, 3^{|ν|−3}): at most one syllable is not 2 (resp. 3).

**Step 2: β ≥ 2, 1 < α/β < 2.** As in Theorem F Step 2 (the blocks form at most two sign stretches).

**Step 3: β ≥ 2, 2 < α/β ≤ 5/2.** Same-sign words have all syllables in {2,3}. Otherwise either **(I)** s ≥ 0 > k (P = B(s)^{m−1}, N = B(k)) or **(II)** s < 0 ≤ k (P = B(k), N = B(s)^{m−1}). Put j = −k in (I).
- Case (a) occurs for (I) s ≥ 1, j = 1 (N = q′⁻¹: d₂ = |q′| − 1, d₁ ≥ min(|q| − 1, |q′|)) and for (II) k = 0, |s| ≥ 2 (R31 (II.1)); excluded by Lemma CA.
- **(I.1) s ≥ 1, j ≥ 2 (generic).** d₂ = |q′| − 1, d₁ = |q| − 1, case (b), and (asserted by `f1check christ`, (G1)) P′ = xyw₁y p^{s−1} q (p^s q)^{m−3} p^s x, N′⁻¹ = y p^{j−2} xw₂x y. Exactly two 1's and no 4, so only K₋. N′ is a negative stretch, so its 2's are isolated (I), while X₁ contains "22": the N′-arc is X₂, i.e. (E2) holds with j in place of m, and the P′-arc Y₁ = r(w₁) r(p)^{s−1} r(q) [r(p)^s r(q)]^{m−3} r(p)^s equals X₁. If j ≥ 3, Lemma E2 gives u = (7,3); then r(q) = (3,2) is followed by r(p) = (3,2,2) inside Y₁, so Y₁ contains "323", which X₁ does not. If j = 2, β_{q′} = 3n − 5 and |Y₁| ≥ 2β_q + β > 3n − 4.
- **(II.1) k ≥ 1, s ≤ −2 (generic).** d₁ = |q| − 1, d₂ = |q′| − 1, and (G2) P′ = xyw₁y p^{k−1} x, N′⁻¹ = y p^{|s|−1} q′ (p^{|s|−1} q′)^{m−3} p^{|s|−2} xw₂x y. Only K₋; the P′-arc r(w₁) r(p)^{k−1} has isolated 3's, so it is X₁ (E1 with A = k) and the N′-arc gives r(N′⁻¹) = T. If k ≥ 2, Lemma E1 gives u = (7,3); then r(q′) = (2) follows r(p) = (3,2,2) in r(N′⁻¹), giving "222", which T does not contain. If k = 1, β_q = 3n − 4, so β ≥ 3n − 3 and |r(N′⁻¹)| ≥ (|s| − 1)β > 3n − 5 = |T|.
- **(I.3) s = 0** (non-generic). W = p^{−j} q^m (j = −ν ≥ 3), P = q^m, N⁻¹ = p^j. d₁ = lcs(q, p) = |q| − 1 (F2), so P′ ends with yx (a syllable 1) and N′⁻¹ ends with xw₂xy (N′ begins with Y). The letters at position d₂ = lcp(q^m, p^j) of q^m and p^j differ. If P′ begins with y there is only one syllable 1: excluded. So P′ begins with x, N′⁻¹ with y, N′ has only full runs, and a solution must be K₋ with the first run of P′ of length 1. For u = (5,2), q = xxxy and the P′-arc consists of 3's only: excluded. Otherwise the P′-arc is a factor of r(q)^∞ with isolated 3's, so it is X₁, and it ends at a period end of r(q)^∞; the N′-arc gives r(N′⁻¹) = T, a factor of r(p)^∞ ending at position β_{q′} of a period, and ending with the full block pref_{β_{q′}} r(p).
  - If |X₁| ≥ β_q: the last β_q entries of X₁ are r(q), which begins with 3 (q begins with xxxy), so r(q) = (322)^{β_q/3} and u_q = 7/3. Then u = (7e+9)/(3e+4), q′ = Christoffel word of slope (7e+2)/(3e+1), r(p) = (322)^{e+1}2 (e ≥ 0). In r(p)^∞ the factor ending at position β_{q′} = 3e+1 is …3,2,2,2,(322)^e 3, so T = (322)^{n−2}3 must be a suffix of (322)^e 3; since r(N′⁻¹) contains the full block pref_{β_{q′}} r(p), |T| = β_{q′} and N′⁻¹ ⊆ y·xw₂xy, i.e. d₂ ≥ (j−1)|p| − 1 ≥ 2|p| − 1. But d₂ = |p| − 1 in case L (e = 0), and d₂ ≤ 2|q| + |p| − 2 < 2|p| − 1 in case S (e ≥ 1; (FW) for q^∞ and (q′q)^∞, and |q| < |q′|).
  - If |X₁| < β_q: X₁ is a proper suffix of r(q), so β_q ≥ 3n − 3 and the P′-arc contains no full r(q). In case L, d₂ = |p| − 1, which forces m = 3 and N′⁻¹ = y p^{j−2} xw₂xy, so (E2) holds with j ≥ 3 and Lemma E2 gives β = 3 < β_q: contradiction. In case S, d₂ < 2|p|, and if N′⁻¹ contained a full p before xw₂xy, (FWs) (|T| ≥ β + β_{q′} ≥ β + 2) would give u = 7/3, which is case L. So j = 3 and r(N′⁻¹) = suff_κ r(p) · pref_{β_{q′}} r(p) with κ ≤ 3n − 5 − β_{q′}. As r(p) ends with r(w₁), which ends with X₁ (β_q ≥ |X₁| + 1), suff_κ r(p) is a suffix of X₁ beginning with 3, so κ ≡ 0 (mod 3) and pref_{β_{q′}} r(p) = (322)^i 3. Hence r(q′) = (322)^i 2. In case S, q is a prefix of q′, so r(q) is a prefix of (322)^i 2 that ends with X₁ = …3,2,2; thus r(q) = (322)^{β_q/3}, which is primitive only for β_q = 3 < 3n − 3. Contradiction.
- **(II.2) s = −1** (non-generic). W = p^ν q′^{−m} (ν ≥ 3), P = p^ν, N⁻¹ = q′^m. d₂ = |q′| − 1 (F1): P′ begins with xy (a 1) and N′⁻¹ with y. At the other junction the last letters of P′ and N′⁻¹ differ. If P′ ends with y, N′ begins with a possibly shortened X-run, and W has one 1 and at most one 4: excluded. So P′ ends with yx, N′ has full runs, and only K₋ is possible: the P′-arc (a factor of r(p)^∞, isolated 3's) is X₁, starting at position β_{q′} of r(p) (it begins with r(w₁)); the N′-arc gives r(N′⁻¹) = T, a **prefix** of r(q′)^∞. If β_{q′} = 1, r(q′)^∞ = 2,2,…: excluded. If |T| ≥ β_{q′} + 3 − gcd(β_{q′}, 3), (FWs) gives r(q′) = (3,2,2) (u_{q′} = 7/3). Then r(xw₂x) = (3,2,3) and r(p) = r(q)(3,2,2), so r(w₁) ends with 3,2,2 (or u = 12/5, where X₁ would begin with (2,2)(3,2,3)). The P′-arc contains r(w₁) (as d₁ < 2|p|); if it contained 3 or more further entries it would contain r(w₁) followed by r(p) = (3,2,3,…), hence "323"; with 1 or 2 further entries it would end in …,2,3 or …,3,2, while X₁ ends in 3,2,2. So the P′-arc is exactly r(w₁), i.e. P′ = xyw₁yx and d₁ = (ν−1)|p| − 1 ≥ 2|p| − 1. But d₁ ≤ |p| + |q′| − 2 by (FW) for p^∞ and q′^∞. Otherwise β_{q′} ≥ 3n − 6, and r(p) begins with T (resp. with pref_{β_{q′}−1} T followed by one more entry), in particular with 3,2,2. Since d₁ ≤ |p| + |q′| − 2 and ν ≥ 3, P′ contains xyw₁y followed by a prefix of p of length ≥ |q| + 2, so the P′-arc contains r(w₁) r(q). As r(q) = pref_{β_q} r(p) begins with 3,2,2, r(w₁) (r(q) with its first entry decreased by 1) begins with 2,2,2 when β_q ≥ 3, and X₁ contains no "222". For β_q ≤ 2, q ∈ {xxxy, xxxyxxy}; q = xxxy gives u = 5/2 and β_{q′} = 1; q = xxxyxxy makes q′ a neighbour (5k+2)/(2k+1) of 5/2 with r(q′) = (32)^k 2, and T = 3,2,2,… forces k = 1, so β_{q′} = 3 < 3n − 6. ∎

This covers all (m, ν, s) with m ≥ 3, |ν| ≥ 3: no windows (R29 Theorem A_m) are needed.

### 1.5 Cusp classes (proved)

As in R30 Lemma 3.1: at u = (1,0) the cyclic image of x^A y (x^s y)^{m−1} has all a-syllables but at most one equal (or length ≤ 2); K± have ≥ 2 syllables 2 and ≥ 2 syllables 3. At u = (0,1) the image of y^A X (y^s X)^{m−1} has all a-syllables ≡ −1 = 4, or (3, 4, …, 4), or length ≤ 2; K± contain the syllable 2. So f1 has no cusp class for any m ≥ 2 and n ≥ 3.

### 1.6 Lifts (proved) and the corollary

At the four solutions, A + B = −1 and v = ab(W) = (A+B)·ab(p) + 2·ab(q) = −(7, ±3) + 2·(5, ±2) = (3, ±1). Further χ₀ = Q·e_x − P·e_y with (e_x, e_y) = ab(rep₁) = −(ab θ⁻¹(x) + 2·ab θ⁻¹(y)) = −((7,3) + 2(−2,−1)) = (−3,−1), so χ₀ = −6 + 5 = −1. (P,Q) = (5,2), frame Φ = (−1,2,−3,7), the admissible sign −1 (the class is K₋) and ab(q) = (5, ±2) are the same for every n. The χ-lifts (R27 Theorem 4.6, R28 `chi_lifts`) depend only on these inputs, so the partner list is the same for every n ≥ 4: **(7,3) with R_src = ρ_E = (1,−1,0,−1), and (8,3) with R_src = (1,0,3,−1)**, both in D. This agrees with R35's computation for n = 4–18 (reproduced this round, §1.7).

**Corollary ((E_n) for every n ≥ 4; proved, given R27–R30 and R35 §2.2–2.3).** By R28 Corollary 3.2 (T(2,·)) and the reduction of R29/R30 §1.1 (T(m,·)), every Ḡ-solution of f1 is Stab₀-equivalent to an F-slope or cusp solution. Theorems F, Fm, §1.5 and §1.6 give the f1 half; R35 gives the f0 half. Hence for every n ≥ 4 the torus junctions of E(n) are exactly the known ones at every length, every hidden reflection and frame comparison of the torus skeleton lies in D, and (since D is maximal finite in GL₂(ℤ)) for every candidate E(n) (5 ∤ 2n−1): **Ŝ(E(n)) is finite ⟺ Ŝ(E(n)) = D ⟺ no bridge (L3) yields a frame outside D.** The f0 half for n ≥ 11 (T(2,·)) and n ≥ 30 (T(m ≥ 3)) is R35's computer-generated uniform analysis; everything in §1 here is a hand proof.

### 1.7 Second checks (computed)

- `python3 -B experiments/round36_family_f1check.py --nk 60 --bch 100 --b2 12 --r2 22 --n2 12 --mm 7 --nu 14 --sm 8 --bm 7 --bng 40` (output `results/round36_family_f1.txt`):
  - [key] the key formula equals the Ḡ-image of rep₁ for n = 4..60;
  - [christ] (C1), (F1), (F2), (R), (I), Lemma R2 and the generic remnants (G1), (G2), by direct free reduction, for every slope 2 < α/β ≤ 5/2 with β ≤ 100 (1522 slopes);
  - [brute2] all T(2,·) words at F-slopes with β ≤ 12, |A|, |B| ≤ 22, n = 4..12: exactly the 4 predicted solutions for each n;
  - [bruteM] all T(m,·) words with β ≤ 7, 3 ≤ m ≤ 7, 3 ≤ |ν| ≤ 14, |s| ≤ 8, n = 4..12: none;
  - [nongen] the shapes p^{−j}q^m and p^ν q′^{−m} for β ≤ 40 and all exponents up to the target size, n = 4..12: none.
- Independent code paths (R28/R30 enumerators with proved windows): `round28_finiteness_gsol.py` on f1 for n = 4–18 reproduces R35 exactly (4 solutions at (7, ±3), partners (7,3) ρ_E and (8,3) (1,0,3,−1), all in ref, 0 cusp classes); `round30_family_tmsol.py --check` on f1: 0 solutions in F and 0 cusp classes for n = 4, 5, 6 (the n = 7 run was stopped after 12 CPU minutes).

These are checks on finite boxes, not part of the proofs.

## 2. C1 and C2

C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴), C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶): perfect, x^p and y^q central (p = 7; q = 11, 13), no PSL(2,F) image (R35). An absolutely irreducible image in PGL(n, F) has trivial centraliser, kills x^p, y^q, and factors through H = ⟨x, y | x^p, y^q, (x^{−b}y)², (y^{−d}x)²⟩ = Δ(2, p, q)/⟨⟨(y^{−d}x)²⟩⟩ (a = x^{−b}, c = y, ac = x^{−b}y).

### 2.1 PGL(3, ℂ): none (computed)

**Reduction (proved).** Let ρ: H → PGL(3, F̄) be irreducible, F̄ algebraically closed of characteristic 0 or ℓ ∤ 2pq. Lift a, c, ac to GL(3). Scott's formula applied to End(V) (valid in every characteristic) gives Σ dim Z(gᵢ) ≤ n² + 2 = 11 for the triple (a, c, (ac)⁻¹). An involution of PGL(3) has dim Z = 5, so a and c are regular semisimple (dim Z = 3; a non-regular one has dim Z ≥ 5), ac is (up to a scalar) a reflection, and the triple is rigid. By Levelt's theorem (Beukers–Heckman, Invent. Math. 95 (1989), Thm 3.5; **external**) it is conjugate to the companion-matrix pair: a⁻¹ = companion(∏(t − αᵢ)), c = companion(∏(t − βⱼ)), with a⁻¹c a pseudo-reflection with special eigenvalue ∏β/∏α = −1, irreducible iff αᵢ ≠ βⱼ. Normalising a^p = 1: α = ζ_p^{−i} (i ∈ I, |I| = 3) and β = μζ_q^{j} (j ∈ J) with μ³ fixed: finitely many triples. Images of perfect groups in PGL(3, ℂ) containing elements of order 7 and 11 (13) are infinite (the finite primitive subgroups of PGL(3, ℂ) have orders 36, 60, 72, 168, 216, 360; imprimitive ones are solvable), so **any hit would prove C1 (C2) infinite**.

**Computation** (`experiments/round36_family_hyper.py 7`): for every I, J and μ, test whether g = (y^{−d}x)(a, c) has g² scalar. C1: 17,325 parametrisations (1575 distinct triples), C2: 30,030 (2310 triples), **no hit**; minimum relative defect ‖g² − (tr g²/3)I‖/‖g²‖ = 0.0855 (C1) and 0.0984 (C2), against a hit threshold of 10⁻⁷. Positive control: with the word y⁻¹x^b = (ac)⁻¹ every one of the 17,325 C1 parametrisations is a hit (defect ≤ 10⁻¹⁵). The same test for 4 ≤ n ≤ 7 covers the rigid (hypergeometric, ac a reflection) part of PGL(n, ℂ): C1 116,424 and C2 319,319 more parametrisations, no hit. Label: **computed** (floating point; the margin is 8·10⁵ times the threshold).

**Consequence.** C1 and C2 have no irreducible representation in PGL(3, ℂ) (equivalently, no irreducible 3-dimensional projective representation in characteristic 0). With R35, every image in PGL(2) or PGL(3) over ℂ is trivial.

### 2.2 PGL(3, F̄_ℓ) for ℓ ∤ 2·3·p·q (computed)

All entries of the companion matrices lie in ℤ[ζ_N], N = 2·3·p·q (μ³ is a root of unity of order dividing 2pq), and the determinants are units. A reduction modulo a prime 𝔓 | ℓ satisfies the fourth relation iff 𝔓 contains every entry of E = 3g² − tr(g²)I; then ℓ divides the norm of every entry. `experiments/round36_family_hypernorm.py` computes, for one triple per Galois orbit, the norms N(e) = ∏_{t ∈ (ℤ/N)^×} e(α^t, β^t) of eight entries (mpmath, 500 / 800 digits, rounded, integrality checked) and their gcd.

- **C1** (28 Galois orbits, N = 462): the gcd is **1 in every orbit**. So C1 has no absolutely irreducible image in PGL(3, F̄_ℓ) for any prime ℓ ∤ 462 (ℓ = 3 is excluded since E is scalar mod 3; ℓ ∈ {2, 7, 11} need a separate treatment: unipotent elements or a non-semisimple involution).
- **C2** (42 Galois orbits, N = 546): the gcd is **1 in every orbit**. So C2 has no absolutely irreducible image in PGL(3, F̄_ℓ) for any prime ℓ ∤ 546.
- **Positive control.** The census class (5,4,7,4) = (x⁵yx⁻⁴y, xy⁷xy⁻⁴) has a PSL(2,109) image (R35 certificate), whose symmetric square is an irreducible PGL(3, F₁₀₉) image. The same script (52 orbits, N = 594) reports gcd = 2812664781782894485727281 = **109¹²** in 5 of its 52 Galois orbits and 1 in the other 47 (see `results/round36_family_c12.txt`). So the method finds a known PGL(3, F_ℓ) image.

Together with R35: **C1 (C2) has no non-trivial image in PSL(2, F) for any field F, and no absolutely irreducible image in PGL(3, F) for any field F of characteristic 0 or ℓ ∤ 462 (ℓ ∤ 546).** This is a further necessary condition, not a decision: C1 and C2 remain **open**. If either is trivial it is a new order-12 candidate.

### 2.3 What was not done

- No new coset enumeration (R35: H over ⟨x⟩, ⟨y⟩ fails at 12·10⁶ cosets in GAP); no own enumerator was written.
- No non-rigid PGL(n ≥ 4) or SL(n) search, no small-cancellation argument over Δ(2,7,11).

## 3. Theorem E and new families

- **Theorem E** (E(n) = 1 iff 5 ∤ 2n − 1): no progress this round; the reduction to "b^{10} central in L" (equivalently (cd)⁵ = (dc)⁵ in N) of R35 §4 stands. **Open.** Note that Theorem E is not needed for §1: (E_n) holds for every n ≥ 4, trivial group or not.
- **Census past length 32 / new families**: not attempted this round (time spent on §1).

## 4. Files and commands

Written this round (track `family`):
- `research/round-36-family.md` (this report).
- `experiments/round36_family_f1check.py` — second checks for Theorems F/Fm (key, Christoffel and remnant facts, brute force T(2,·), T(m,·), non-generic shapes).
- `experiments/round36_family_hyper.py` — PGL(n, ℂ) hypergeometric images of C1, C2 (n = 3 complete for irreducible images), with a positive control.
- `experiments/round36_family_hypernorm.py` — PGL(3, F̄_ℓ): exact norms of the defect entries over Galois orbits; control class option.
- `results/round36_family_f1.txt` — outputs of the f1 checks, gsol (n = 4–18) and tmsol (n = 4–6).
- `results/round36_family_c12.txt` — outputs of the C1/C2 computations.

Commands (from the repository root; heavy jobs with `nice -n 10 bash -c 'ulimit -v 3000000; …'`):

```
python3 -B experiments/round36_family_f1check.py --nk 60 --bch 100 --b2 12 --r2 22 --n2 12 --mm 7 --nu 14 --sm 8 --bm 7 --bng 40
python3 -B experiments/round35_family_efam.py 4 40 > efam.fam; grep _f1_ efam.fam > f1.fam; head -15 f1.fam > f1_4_18.fam
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
python3 -B experiments/round28_finiteness_gsol.py f1_4_18.fam --ref "$REFC"
head -3 f1.fam > f1_4_6.fam; python3 -B experiments/round30_family_tmsol.py f1_4_6.fam --check
python3 -B experiments/round36_family_hyper.py 7
python3 -B experiments/round36_family_hypernorm.py C1 500
python3 -B experiments/round36_family_hypernorm.py C2 800
python3 -B experiments/round36_family_hypernorm.py 5,4,7,4 600      # positive control (expects 109)
```

## 5. Leads for Round 37

1. **Bridges of E(n) uniformly.** (E_n) now holds for every n ≥ 4, so for every candidate E(n) the only open layer is (L3). The bridge data of E(5)–E(7) (R35 scale, FL1-open) and E562's closure grid suggest looking for bridge statements uniform in n (e.g. the frozen families met by E(n) at fixed excess, as functions of n), analogous to the f1 key's affine structure.
2. **C1, C2.** PSL(2) and PGL(3) (characteristic 0 and ℓ ∤ 462) are now excluded for C1. Remaining routes: an own Todd–Coxeter (Felsch) with ~10⁸ cosets over ⟨x⟩ in H; non-rigid PGL(4) families (2-parameter for ac of type (2,2)); small cancellation / pictures over Δ(2,7,11) for the square of the hyperbolic element g₁ = c^{−4}a² (|tr| = 10.58); the primes 2, 3, 7, 11 for PGL(3).
3. **Theorem E via L.** Unchanged from R35: b^{10} central in L, or (cd)⁵ = (dc)⁵ in N; a Lean derivation if found.
