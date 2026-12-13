# Round 30, track `bridgelemma`: the bridge lemma (B) for U₁₈ᵃ and V20a (and V20b, V20c, V22)

**No disproof is claimed.** The bridge lemma (B) is still open for every candidate (U₁₈ᵃ, V20a, V20b, V20c, V22). This round gives:

- a new exact tool, the *family teleport*;
- the two group-theoretic lemmas behind it, in Lean;
- teleport-seeded closed searches, which find no bridge for U₁₈ᵃ, V20a, V20b, V20c or V22;
- a complete analysis of the shortest possible bridges, the *family-length-1 bridges*. Every such candidate inside the computed caps is refuted for U₁₈ᵃ (32 candidates, by explicit S₄ and S₅ quotients), for V20c (4 candidates, S₇), for V20a, V20b and V22 (no candidates), and also for the positive control E59 (by Britton's lemma). So this test does **not** separate U₁₈ᵃ from the escaping classes.

Notation follows research/round-28-finiteness.md (Ŝ(U), C_U, 𝔗₀, D = Stab(𝔗₀), frames, layers L1–L3) and research/round-26-families.md (frozen families Fam(r̄, c), keys).

**Conventions.**
- A *state* is a balanced pair presenting the trivial group, taken up to cyclic permutation and inversion of each relator.
- The *frame* of a state S in an Aut-translate of C_U is μ(γ), where γ(S) ~AC U. It is defined up to left multiplication by Ŝ(U).
- If S' = ψ(S), then frame(S') = frame(S)·μ(ψ)⁻¹.
- D is the reference group: order 12 for U₁₈ᵃ, V20a, V20b, V20c and V22; order 4 for E59 and E120.

## 0. Summary

| # | Statement | Label |
|---|---|---|
| 1 | Lemma K (key completeness): conjugacy in G/⟨z⟩ plus equal χ implies conjugacy in G. | **Lean** `ACResearch.Round30.BridgeLemmaKey.isConj_of_isConj_quotient` |
| 2 | Lemma P (presentation criterion): Z central, N normal, N⊔Z = ⊤, s ∈ N, ⟨s⟩⊔[G,G] = ⊤ ⟹ N = ⊤. Hence (x^P y^Q, s) presents 1 iff s̄ normally generates ℤ/P∗ℤ/Q and χ(s) = ±1. | **Lean** `…BridgeLemmaKey.eq_top_of_central_cover` (the specialisation is proved on paper) |
| 3 | Theorem T (exact family teleport): the states of the Aut-orbit of a torus family Fam(x^P y^Q, [c]) with \|r\|+\|s\| ≤ C are exactly the pairs (r, s) with r a T(Q,P) relator, \|r\|+\|s\| ≤ C and key(r, s) = key(x^P y^Q, c). This holds whatever the length of the frozen path inside the family. Each such state gets an explicit frame Φ·μ(φ_r). | **proved** (from 1, 2 and the R26 key); implementation **computed** and validated (§1.4) |
| 4 | Teleport-seeded closed searches find the known escapes of E59 at cap 20 (plain search: 21) and E120 at cap 24 (plain search: 26). | **computed** (§2.1; reproduced twice, the second time with saved log) |
| 4b | Anatomy of these two escapes: chains of family length 2 (E59) and 3 (E120). All their frozen non-torus relators are 4-syllable hub words x^a y x^{−(a−1)} y^{−b}, and the ends are T(3,4) relators. | **computed** (§2.4) |
| 5 | U₁₈ᵃ: teleport closure at cap 30 (all 48,736 states of both families with \|r\|+\|s\| ≤ 30; §2.2): 10,670 orbits instead of 10,435; 128,210 frame coincidences, none outside D; 29 non-torus orbits; one junction. | **computed** (finite search, not a proof) |
| 6 | V20a: teleport closure at cap 32 (f0 states ≤ 30, f1 states ≤ 32): no frame outside D; 4 non-torus orbits. | **computed** (finite search, not a proof) |
| 6b | V20b, V20c, V22: teleport closures at cap 28 (both families). No frame outside D; no non-torus orbit up to length 28. The teleport adds 449 orbits to V20b's plain component (1233 → 1682), 2 to V20c's (367 → 369) and 168 to V22's (170 → 338). | **computed** (finite search, not a proof; §2.5) |
| 7 | The closed components are not saturated: for U₁₈ᵃ, 307, 663, 1771 and 10,435 orbits at caps 26, 27, 28 and 30. | **computed** |
| 8 | Minimal Whitehead length of a non-torus partner of a torus family. E59: T(3,4) 8, T(2,5) 11. E120: T(3,4) 10, T(2,7) 13. U₁₈ᵃ: T(2,5) 14, T(2,9) 13. V20a: T(2,7) 16, T(2,9) 15. E59 and E120 have Baumslag–Solitar-type partners (next to T(2,P)) and hub-type partners (next to T(3,4)) at base + 1 to base + 5, the hubs at base + 2. U₁₈ᵃ and V20a have none in states of canonical length ≤ 30 resp. ≤ 32. U₁₈ᵃ has a hub next to T(2,9) at length 31, with frames consistent with D. V20b and V22 have hubs next to T(2,5) at base + 5, without any frame outside D. So hub adjacency alone does not distinguish escaping classes. | **computed** (cap-limited; §3) |
| 9 | Lemma D (family-length-1 bridges): a path from (r, w) to (t, w) with w frozen exists iff t̄ ~ r̄^{±1} in G_w = ⟨x,y \| w⟩. If moreover (r,w), (t,w) lie in translates of 𝔗₀ with frame ratio outside D, then Ŝ(U) is infinite. | **proved** (§4.1) |
| 10 | U₁₈ᵃ: 32 family-length-1 candidates with both states of length ≤ 30, all with frame ratio diag(1,−1) ∉ D. All 32 are refuted by explicit homomorphisms G_w → S₅ (28) or S₄ (4). | **proved** per candidate (certificates, independent re-check 32/32) |
| 11 | V20a, V20b, V22: no family-length-1 candidate inside the caps. V20c: 4 candidates (ratio diag(1,−1)), all refuted by explicit homomorphisms to S₇. | **computed** (no candidates) / **proved** (V20c, certificates, independent re-check 4/4) |
| 12 | E59: 8 candidates. None is separated by S_n for n ≤ 7, but all 8 are refuted by Britton's lemma in BS(4,3) and BS(3,4) amalgams. E120: 14 candidates; 8 refuted by Britton, 2 by S₇, 4 open. | **proved** (§4.4; mechanical check of the bookkeeping, §4.4) |
| 13 | Consequence of 10–12: inside the caps, no class (escaping or not) has a family-length-1 bridge, except possibly the 4 open E120 cases. This covers U₁₈ᵃ, V20a, V20b, V20c, V22, E59 and E120. So family length 1 does not distinguish U₁₈ᵃ from E59. | **proved** for the listed candidates; the cap limitation is **computed** |
| 14 | (B) for U₁₈ᵃ, V20a, V20b, V20c or V22; finiteness of Ŝ(U). | **open** |

## 1. Exact family teleports

### 1.1 Setting

- Let r be a torus relator, r ~ θ(x^P y^Q) for an automorphism θ.
- Write G = ⟨x, y | x^P y^Q⟩, z = x^P (central), Ḡ = G/⟨z⟩ ≅ ℤ/P ∗ ℤ/Q, and χ = Q·e_x − P·e_y : G → ℤ.
- Then χ(z) = PQ ≠ 0.
- The R26 key of a state (x^P y^Q, s) consists of (P, Q), the cyclically reduced Ḡ-necklace of s̄, and χ(s), normalised over inversion and over ι : x ↦ X, y ↦ Y. ι maps x^P y^Q to a conjugate of its inverse and has μ(ι) = −I.

### 1.2 The two lemmas (Lean)

File `lean/ACResearch/Round30/BridgeLemmaKey.lean`. It compiles with exit code 0. Both main theorems depend only on `[propext, Classical.choice, Quot.sound]`; the file has no sorry and no native_decide. Log: `results/round30_bridgelemma_lean_compile.log`.

**Lemma K** (`isConj_of_isConj_quotient`). Let G be a group, z ∈ G with ⟨z⟩ normal, and χ : G → ℤ a homomorphism with χ(z) ≠ 0. If the images of s, s' in G/⟨z⟩ are conjugate and χ(s) = χ(s'), then s and s' are conjugate in G.

*Proof.* Write s' = t s t⁻¹ z^k. Applying χ gives k·χ(z) = 0, so k = 0. ∎ (Lean: `conj_of_conj_mod`.)

**Lemma P** (`eq_top_of_central_cover`). Let Z be a central subgroup and N a normal subgroup with N ⊔ Z = ⊤, s ∈ N, and ⟨s⟩ ⊔ [G,G] = ⊤. Then N = ⊤.

*Proof.* G/N is a quotient of Z, so it is abelian. It is also generated by the image of s, which is trivial. ∎

*Specialisation (proved on paper).* Take N = ⟨⟨s⟩⟩ and Z = ⟨z⟩. If s̄ normally generates Ḡ, then N ⊔ Z = ⊤. If χ(s) = ±1, then ⟨s⟩ ⊔ [G,G] = ⊤, because G^{ab} ≅ ℤ via χ: the abelianisation matrix [[P, Q], [e_x(s), e_y(s)]] has determinant −χ(s). Conversely, a state forces det = ±1, so χ(s) = ±1, and forces s̄ to normally generate Ḡ.

### 1.3 Theorem T (exact family teleport)

Fix a family Fam(x^P y^Q, [c]) of 𝔗₀ and a frame Φ of its base state (from the family files `results/round27_twisted_families_u18a.fam` and `results/round28_escape_families_v20a.fam`).

**Theorem T.** Let C ≥ 1. A pair (r, s), with r a cyclic T(Q,P) word and s a cyclically reduced cyclic word, |r| + |s| ≤ C, is a state of the Aut-orbit of Fam(x^P y^Q, [c]) iff key(r, s) = key(x^P y^Q, c). In that case Φ·μ(φ_r) is a frame of (r, s), where φ_r is any automorphism with φ_r(r) = x^P y^Q.

*Proof.*
- (⇐) Suppose key(φ_r(r), φ_r(s)) equals the key of the base state. Then the Ḡ-necklaces agree, so φ_r(s)^{±1} or ι(φ_r(s))^{±1} is conjugate to c in Ḡ, and χ agrees after the same normalisation. By Lemma K, φ_r(s)^{±1} is conjugate to c (or to ι(c)) in G.
- Conjugate partners are joined by one frozen move (R26 Lemma 1.2, Lean `frozen_partner`). So (x^P y^Q, φ_r(s)) ~AC (x^P y^Q, c), or its ι-image. ι acts on frames by −I, which is trivial modulo ±I.
- Hence (r, s) = φ_r⁻¹(state of the family), and its frame is Φ·μ(φ_r⁻¹)⁻¹ = Φ·μ(φ_r).
- (⇒) The key is an Aut- and AC-invariant of frozen-family states (R26), so every state of the Aut-orbit has the key of the base state.
- No bound on the length of the frozen path is involved: the key sees only the endpoint. ∎

**Remark.** This is the "frozen-family-level search" proposed in Round 25, lead 1. The plain closed search reaches a family state only along a path of states that all have length ≤ cap. The teleport reaches every short state of the family directly, even when the frozen path between two short states is long.

### 1.4 The enumerator and its validation

`experiments/round30_bridgelemma_famenum.cpp` (DFS) works as follows:
- It runs over every T(Q,P) word r with |r| ≤ C − 1, one per class under the 8 signed permutations. The normaliser φ_r comes from R26's `torus_norm`, and the program asserts that φ_r(r) = x^P y^Q.
- It generates cyclically reduced necklaces s with |s| ≤ C − |r| (FKM).
- Pruning on χ: since χ(φ_r(s)) = α e_x(s) + β e_y(s), with (α, β) = (Q·T.a − P·T.c, Q·T.b − P·T.d) for T = μ(φ_r), a branch is cut when |χ| − rem·max(|α|, |β|) > 1.
- The Ḡ-normal form of φ_r(s) is maintained incrementally (syllable stack with undo log). Its cyclic length must equal that of c.
- Each leaf is accepted only if the **exact** R26 key of (x^P y^Q, φ_r(s)) equals the base key.
- It prints "r,s a,b,c,d" with frame Φ·μ(φ_r).

A meet-in-the-middle variant was tried: it gave the same output and was 5× slower, so it was removed. The final binary is byte-identical to the original DFS build.

Validation (computed):
- **Selftest.** The keys of the U₁₈ᵃ and V20a relators match the family files. μ(φ) is the inverse of the family frame: U₁₈ᵃ f0 gives [[1,2],[0,1]] against frame [[1,−2],[0,1]], and f1 gives [[3,1],[1,0]] against [0,1,1,−3]. The frame of U itself comes out as I.
- **U₁₈ᵃ f0 at cap 24.** 196 lines. Every line is a stored, expanded orbit of the plain closed component at cap 30 (`--lookup`). The orbit counts by canonical length are 18:1, 21:2, 22:4, 23:15, 24:24, equal to the family's orbits in the closed component (at length 24 the closed component has one more orbit, which belongs to f1).
- **Frame consistency.** Seeding the 196 lines gives 196 frame coincidences, none outside D.

## 2. Teleport closures

The family states are seeded with their frames into the closed Aut-quotient search `experiments/round25_c4_orbit.cpp` (`--seeds`), and the closure is run with `--stop-infinite`.

### 2.1 Calibration (positive controls)

Log: `results/round30_bridgelemma_calibration.txt` (computed; produced twice, the second time from scratch with saved output).

| class | seeds | plain search | teleport-seeded search |
|---|---|---|---|
| E59 (ref order 4) | f0 + f1 at cap 20: 120 lines | finite at caps 19, 20 (R29: escape first at 21) | cap 19 finite, **cap 20 INFINITE** |
| E120 (ref order 4) | f0 + f1 at cap 25: 512 lines | finite at caps 23–25 (R29: escape first at 26) | cap 23 finite, **cap 24 INFINITE** |

So teleport seeding lowers the cap at which the known escapes appear, by 1 for E59 and 2 for E120.

### 2.2 U₁₈ᵃ

| step | result |
|---|---|
| plain closed component, cap 30 (store 32, prodcap 42) | 10,435 orbits (reproduces R29); caps 26/27/28: 307/663/1771 orbits |
| famenum f1 (T(2,9)) cap 28 / cap 30 | 406 / 2286 lines |
| famenum f0 (T(2,5)) cap 28 | 7712 lines, 303 s; solutions by \|r\|: 7:7468, 10:178, 11:46, 13:16, 16:4 |
| f0 c28 + f1 c28 against the cap-30 component | 25 orbits new (1 at length 26 = base + 8, 4 at 27, 20 at 28) |
| seeded closure cap 30 (first pass: f0 c28 + f1 c28) | 10,480 orbits; 87,545 frame coincidences, 0 outside D; closure group of order 12 |
| plus f1 cap 30 (97 new roots) | 10,579 orbits, 0 outside D (this checkpoint is used in §3) |
| r26junc on that closure | 29 non-torus orbits; only the two families T(2,5), T(2,9); 10,549 comparisons and 10,551 hidden reflections, 0 outside D; one junction (U) |
| famenum f0 (T(2,5)) cap 30 | 46,450 lines, 1867 s; solutions by \|r\|: 7:45060, 9:10, 10:1002, 11:304, 13:68, 16:4, 19:2 |
| f0 c30 + f1 c30 against the plain cap-30 component | 233 new orbits; lines by length: 26:4, 27:24, 28:150, 29:288, 30:646 |
| f0 c30 against the first teleport closure (f0 c28 + f1 c30) | 362 lines new, at lengths 29 (48) and 30 (314) |
| **consolidated** seeded closure, cap 30: plain component + f0 c30 + f1 c30 (48,736 lines) | 233 new roots, 48,503 seed coincidences; 56,644 stored / 10,670 expanded orbits; 128,210 frame coincidences and 133 stabiliser elements, **0 outside D**; closure group of order 12 |
| r26junc on the consolidated closure | 10,670 orbits: 10,640 (torus, other), 29 (other, other), 1 (torus, torus); 10,640 comparisons and 10,642 hidden reflections, 0 outside D |
| famenum f1 (T(2,9)) cap 32 | 12,560 lines, 137 s; solutions by \|r\|: 11:12020, 13:442, 15:46, 17:38, 18:10, 25:4 |
| f1 c32 seeded into the consolidated closure | 1038 new roots (length 31–32); 11,522 seed coincidences, **0 outside D** |

### 2.3 V20a

| step | result |
|---|---|
| plain closed component, cap 32 | 1046 orbits (R29) |
| famenum f1 (T(2,9)) cap 30 / 32 | 218 lines (2 new orbits) / 1044 lines (326 s; by \|r\|: 11:1032, 17:8, 18:4) |
| famenum f0 (T(2,7)) cap 30 | 840 lines (527 s; by \|r\|: 9:830, 14:6, 19:4); all already in the cap-32 component |
| seeded closure cap 32, f0 c30 + f1 c30 | 1048 orbits, 0 outside D |
| plus f1 c32 | 21 new roots, 1023 coincidences (0 outside D); 1998 stored / 1071 expanded orbits; closure group of order 12 |
| **consolidated** seeded closure, cap 32: plain component + f0 c30 + f1 c32 (1884 lines) | 23 new roots, 1861 seed coincidences; 1998 stored / 1071 expanded orbits; 5100 frame coincidences and 13 stabiliser elements, **0 outside D**; closure group of order 12 |
| r26junc | 1071 orbits: 1066 (torus, other), 4 (other, other), 1 (torus, torus); 1066 comparisons and 1068 hidden reflections, 0 outside D |

### 2.5 V20b, V20c, V22 (cap 28)

Families from `results/round28_escape_families_{v20b,v20c,v22}.fam`, with references "1,3,0,-1;-1,0,1,1;-1,0,0,-1" (V20b, V22) and "1,1,0,-1;-1,0,3,1;-1,0,0,-1" (V20c). Sources are the pairs of research/round-27-twisted.md. Both families' frames were first validated at base length: every base state was re-found with a consistent frame. Log: `results/round30_bridgelemma_teleport.txt`, last block (computed).

| class (base) | plain component, cap 28 | famenum f0 (T(2,5)) / f1 | teleport states not in the plain component | seeded closure | r26junc | double partners |
|---|---|---|---|---|---|---|
| V20b (20) | 1233 orbits | 7140 lines (246 s) / 14 (T(2,11)) | 449 new roots | 1682 orbits; 6705 seed coincidences, 0 outside D; group of order 12 | 1681 (torus, other), 1 junction, no (other, other); 0 outside D | 0 candidates |
| V20c (20) | 367 | 1548 (223 s) / 14 (T(2,11)) | 2 | 369; 1560, 0 outside D; 12 | 368 (torus, other), 1 junction; 0 outside D | **4 candidates**, all refuted in S₇ |
| V22 (22) | 170 | 1416 (116 s) / 10 (T(2,13)) | 168 | 338; 1258, 0 outside D; 12 | 337 (torus, other), 1 junction; 0 outside D | 0 candidates |

- The 4 V20c candidates have the same shape as those of U₁₈ᵃ: relators XXXYxxY / XXXyxxy (or x↔y images), frame ratio diag(1,−1), partners of length 21.
- Each is refuted by an explicit homomorphism G_w → S₇, with cycle types (1,1,2,3) against (2,5). Certificates: `certificates/round30_bridgelemma_sep_v20c.txt`, re-checked 4/4 (proved per candidate).
- For V20b and V22 the teleport finds many short family states that the plain closed search at the same cap misses: their frozen paths leave the cap.

### 2.4 Anatomy of the two escapes found by teleport closures (computed)

Command: `r25orb … --seeds … --explain 3`. Output appended to `results/round30_bridgelemma_calibration.txt`. Words are given in r25orb's canonical (Aut-normalised) form.

- **E59, cap 20.** Two paths start from teleport seeds of the T(3,4) family (seed lines 110 and 100) and end in the same orbit with frames that differ by [[−1,−1],[1,2]] ∉ D.
  - Path 1 starts at (h₁, t₁) with h₁ = xxxyXXYYY = x³yx⁻²y⁻³ and t₁ a T(3,4) relator. With h₁ frozen it moves twice, to (h₁, YXXyxxxY), whose second relator is x⁻²yx³y⁻² up to rotation. In the normalised frame this is (h₂, ·) with h₂ = xxxyXXYY = x³yx⁻²y⁻². With h₂ frozen it then moves twice more.
  - Path 2 is one frozen move in Fam(h₂) from (h₂, t₂), with t₂ a T(3,4) relator.
  - So the bridge has **family length 2**, through Fam(h₁) and Fam(h₂). Both h₁ and h₂ are R29 hubs X^aY^bx^{a−1}y (inverted), with (a, b) = (3, 3) and (3, 2).
- **E120, cap 24.** The pattern is the same. Path 1 starts at a T(3,4) seed (t, x³y⁴x⁻¹y⁻³) and passes through the frozen relators x³y⁴x⁻¹y⁻³, x⁴yx⁻³y⁻³ and x⁴yx⁻³y⁻². Path 2 is one frozen move from a T(3,4) seed (t, x⁴yx⁻³y⁻²). Every frozen non-torus relator on the bridge has 4 syllables and hub shape.

So in both controls, the escape that the teleport closure finds at the lowest cap is a chain of **hub families**: non-torus frozen families whose relator is a 4-syllable hub word x^a y x^{−(a−1)} y^{−b} up to automorphism. At the ends sit torus relators of the T(3,4) family. Compare §3: U₁₈ᵃ and V20a have no hub-type partner of a torus relator up to their caps.

**Interpretation (heuristic).** The teleport adds the exact short part of both 𝔗₀ families. Even so, all frame coincidences stay inside D at caps 30 and 32 (128,210 for U₁₈ᵃ, 5100 for V20a), while the same method finds E59 and E120 one or two caps earlier than the plain search. This is evidence, not proof: a bridge may need states longer than the cap.

## 3. Non-torus partners adjacent to torus families

`experiments/round30_bridgelemma_adjacency.py` lists, for each closed component, the orbits with exactly one torus relator and the Whitehead-minimal class of the non-torus partner. Output: `results/round30_bridgelemma_adjacency.txt` (computed).

| class (checkpoint) | family | adjacent orbits | min WL of partner | shortest partner classes |
|---|---|---|---|---|
| E59 (cap 21, escape run) | T(3,4) | 19 | **8** | XXXYYxxy (hub X³Y²x²y) |
| | T(2,5) | 20 | 11 | XXXXYYxxxyy = x⁻⁴y⁻²x³y² (BS type) |
| E120 (cap 26, escape run) | T(3,4) | 155 | 10 | XXXXYYxxxy (hub) |
| | T(2,7) | 43 | 13 | XXXXYYYxxxyyy = x⁻⁴y⁻³x³y³ (BS type) |
| U₁₈ᵃ (cap 30, consolidated teleport closure) | T(2,5) | 10,314 | 14 | XXXXXXYXyyyxxy, XXXXXYYxyyxxxY |
| | T(2,9) | 326 | 13 | XXXYXyxxxYXyy |
| V20a (cap 32, teleport closure) | T(2,7) | 855 | 16 | XXXXXXYYXyyyyxxy, XXXXXYYYxyyyxxxY |
| | T(2,9) | 211 | 15 | XXXYXyxxxYYXyyy |

**Four-syllable relators.** `experiments/round30_bridgelemma_shapes.py` computes, for every non-torus relator of the same components, the smallest cyclic syllable number over its Whitehead-minimal level set. It flags the 4-syllable words x^{p₁}y^{q₁}x^{p₂}y^{q₂}. Such a word is of *BS type* if p₁ = −p₂ or q₁ = −q₂; then G_w is an amalgam BS ∗_ℤ ℤ, as in §4.4. It is of *hub type* if it has the R29 hub shape X^aY^bx^{a−1}y, up to x↔y. Output: `results/round30_bridgelemma_shapes.txt` (computed).

| class | partners of torus relators: classes / 4-syllable | of which BS / hub | relators in non-torus states: classes / 4-syllable |
|---|---|---|---|
| E59 (cap 21) | 38 / 7 | 2 / 2 (X³Y²x²y, X³Y³x²y) | 31 / 7 (hubs, BS, others) |
| E120 (cap 26) | 184 / 8 | 2 / 2 | 30 / 7 |
| U₁₈ᵃ (cap 30, consolidated teleport closure) | 10,588 / **1** (x⁻⁶y⁻⁶x⁴y³, WL 19) | **0 / 0** | 25 / 1 (hub shape X⁸Y³xy², x↔y form, canonical length 27) |
| V20a (cap 32, teleport closure) | 998 / **1** (x⁻⁸y⁻⁶x⁶y³, WL 23) | **0 / 0** | 5 / 1 (hub shape X⁸Y⁴xy³, x↔y form, canonical length 31) |

Observations (computed, cap-limited):
1. In the escaping classes, the shortest non-torus partners of torus relators are hub words, next to the T(3,4) families (R29 §3), and Baumslag–Solitar-type words, next to the T(2,P) families: x⁻⁴y⁻²x³y² for E59, x⁻⁴y⁻³x³y³ for E120.
2. U₁₈ᵃ and V20a have no BS-type and no hub-type partner of a torus relator in the closed components up to their caps, although they have 26 to 279 times as many partner classes (998 and 10,588, against 38 for E59). For the same torus type, their shortest non-torus partners are 3 letters longer: T(2,5) 14 against 11, T(2,7) 16 against 13. They have at least 6 syllables.
3. A hub-shaped relator does occur in each of them, inside a state with no torus relator (layer L3), at canonical length base + 9 and base + 11.
   - For U₁₈ᵃ this hub, h = xxxxxxxxYYXyyy = x⁸y⁻²x⁻¹y³, is nevertheless the partner of a torus relator one letter above the cap. A breadth-first search inside Fam(h, [c]) from the L3 state (c, h), c = xxxxyxxxYYxyy (`experiments/round30_bridgelemma_hubfam.py`, partners ≤ 18; output `results/round30_bridgelemma_hubfam.txt`), reaches the T(2,9) relator t = X¹²YX³Y.
   - The state (t, h) has length 31 = base + 13. It is stored, unexpanded, in the cap-30 closure.
   - famenum f1 with |r| = 17 at cap 31 lists exactly 10 states, among them (t⁻¹, h) and (t⁻¹, c). Seeding these 10 states with their teleport frames gives 10 frame coincidences, **0 outside D** (computed).
   - So in U₁₈ᵃ a hub family does touch a 𝔗₀ family (T(2,9)), but 11 letters later than in E59 (base + 2), and consistently with D. The hub/BS difference in item 2 is a statement about canonical length ≤ cap only.

**Teleport-level census of 4-syllable partners.** `experiments/round30_bridgelemma_seedshapes.py` applies the same classification directly to the teleport output, that is, to all states of both 𝔗₀ families up to the teleport cap, including those the closed search misses. Output: `results/round30_bridgelemma_seedshapes.txt` (computed). The table counts distinct partner words; a class can appear in several rotations or inversions.

| class (teleport cap) | non-torus partner words / 4-syllable | hub-type partners (shortest state) | BS-type partners |
|---|---|---|---|
| E59 (20) | 53 / 14 | X³Y²x²y, X³Y³x²y next to T(3,4) (19 = base + 2) | x⁻⁴y⁻²x³y², x⁻⁴y⁻³x³y³ next to T(2,5) (18, 20) |
| E120 (25) | 249 / 24 | X⁴Y²x³y, X⁴Y³x³y next to T(3,4) (21 = base + 2) | next to T(2,7) (22, 24) |
| U₁₈ᵃ (f0 30, f1 32) | 23,214 (f0) + 6264 (f1 to 32) / 2 + 4 (x⁻⁶y⁻⁶x⁴y³ in f0; the hub in f1) | none up to 30; X⁸Y³xy² (x↔y form) next to T(2,9) at 31 and 32 | none |
| V20a (30 / 32) | 927 / 0 | none | none |
| V20b (28) | 3563 / 21 | X⁶Y⁴x⁵y next to T(2,5) relator x⁶yxy (25 = base + 5) | none |
| V20c (28) | 770 / 2 | none | none |
| V22 (28) | 701 / 14 | X⁷Y⁴x⁶y next to T(2,5) relator x⁶yxy (27 = base + 5) | none |

So hub-type partners of torus relators are not special to the escaping classes. V20b and V22, which have no known escape and whose teleport closures at cap 28 stay inside D, have them at base + 5, next to their T(2,5) family. What distinguishes E59 and E120 within the computed range is narrower:
- their hubs sit next to **T(3,4)** relators, at base + 2;
- they have BS-type partners next to their T(2,P) families;
- the escapes use **chains** of hub families between T(3,4) relators (§2.4).

This is a computable difference, but it is not yet an invariant (§6, lead 2).

## 4. Family-length-1 bridges

### 4.1 Lemma D

Let w be a non-torus cyclic word and r, t torus relators such that (r, w) and (t, w) are states of the Aut-orbits of 𝔗₀ families, with teleport frames F_r, F_t.

**Lemma D.**
- (a) The frozen family Fam(w, [r]) = {(s, w) : s̄ ~ r̄^{±1} in G_w}. Hence (r, w) and (t, w) are joined by a path with w frozen iff t̄ ~ r̄^{±1} in G_w.
- (b) If t̄ ~ r̄^{±1} in G_w, then F_t·F_r⁻¹ ∈ Ŝ(U). If moreover F_t F_r⁻¹ ∉ D and D has order 12, then Ŝ(U) is infinite.

*Proof.*
- (a) The moves that keep w (conjugating s, inverting s, multiplying s by conjugates of w^{±1}) preserve the G_w-conjugacy class of s̄ up to inversion, and generate all such changes.
- (b) Both frames are frames of the same AC class, and frames of one state differ by left multiplication by Ŝ(U).
- D ⊆ Ŝ(U) (Proposition 1.2 setting). A group of order 12 in GL₂(ℤ) is maximal finite, so a strictly larger subgroup is infinite. ∎

A *family-length-1 candidate* is a triple (w, r, t) with both states in the teleport output (inside the cap) and F_t F_r⁻¹ ∉ D. `experiments/round30_bridgelemma_doublepartner.py` finds them. It expands every seed by the 8 signed permutations, groups by the partner's canonical cyclic word, and tests the frame ratio against D.

### 4.2 Candidates found (computed)

Full output: `results/round30_bridgelemma_doublepartner.txt`.

| class | seeds | non-torus partners with ≥ 2 torus relators | candidates (ratio ∉ D) |
|---|---|---|---|
| E59 | f0, f1 at cap 20 | 8 | 8, ratio diag(1,−1) |
| E120 | f0, f1 at cap 25 | 38 | 14: ratios (2,3,−1,−2) ×2, (1,0,2,−1) ×8, (1,−1,0,−1) ×4 |
| U₁₈ᵃ | f0 cap 28, f1 cap 30 (9998 seeds; first pass) | 476 | 20, all ratio diag(1,−1) = μ(y ↦ Y); relators XXXYxxY / XXXyxxy (or their x↔y images); partners of length 19 and 21 |
| U₁₈ᵃ | f0 cap 30, f1 cap 30 (48,736 seeds; final) | 800 | **32** (the 20 above and 12 with partners of length 23), all ratio diag(1,−1), same relator pairs |
| U₁₈ᵃ | f0 cap 30, f1 cap 32 (59,010 seeds) | 1248 | the same 32 |
| V20a | f0 cap 30, f1 cap 32 (1884 seeds) | 536 | **0** |
| V20b | f0, f1 at cap 28 (7154 seeds) | 16 | 0 |
| V20c | f0, f1 at cap 28 (1562 seeds) | 4 | **4**, ratio diag(1,−1), relators XXXYxxY / XXXyxxy; all refuted in S₇ (§2.5) |
| V22 | f0, f1 at cap 28 (1426 seeds) | 8 | 0 |

All candidates come from an automorphism τ with τ(w) ~ w^{±1} and τ(r) = t; for U₁₈ᵃ and E59, τ: y ↦ Y. Such a candidate is a bridge iff τ preserves the family Fam(w, [r]), that is, iff the non-torus family has a hidden symmetry.

### 4.3 U₁₈ᵃ: all 32 candidates refuted (proved)

For each candidate, `experiments/round30_bridgelemma_separate.py` finds permutations X, Y with w(X, Y) = 1 and with r(X, Y), t(X, Y) of different cycle types.
- For the 20 first-pass candidates the witnesses are in S₅, with cycle types (1,1,3) against (5): X = (0 1 2 3 4) with Y = (1 2 4), or the x↔y-swapped pair.
- For the 12 new ones, S₅ gives (1,4) against (2,3) in 8 cases, and S₄ gives (1,1,2) against (4) in 4 cases.

Conjugate elements, and inverse elements, have equal cycle types, so t̄ ≁ r̄^{±1} in G_w. By Lemma D(a), none of the 32 candidates is a bridge.

- Certificates: `certificates/round30_bridgelemma_sep_u18a.txt`.
- Independent re-check: `experiments/round30_bridgelemma_sepcheck.py` validates 32/32. It is written separately and evaluates words by tracing points instead of multiplying permutations.
- Convention: words are evaluated as "p then q". So x ↦ X, y ↦ Y is a homomorphism to the opposite group of S_n, and x ↦ X⁻¹, y ↦ Y⁻¹ is a homomorphism to S_n with the usual composition.
- A first version of sepcheck used composition with X, Y themselves. It validated the U₁₈ᵃ and E120 certificates, which happen to work in both conventions, but rejected the V20c ones (§2.5); the final version checks the convention actually used.

Context: the A₅ map sends xxxyXXy to a 3-cycle and xxxYXXY to a 5-cycle. Among the 7294 f0 states with r = xxxyXXy, it already rules out 148 partners.

### 4.4 E59 and E120: Britton's lemma (proved)

Finite quotients are weak here. No S_n with n ≤ 7 separates any of the 8 E59 candidates; S₇ separates 2 of the 14 E120 candidates (re-checked 2/2).

The reason is structural. The partners are of Baumslag–Solitar type, and BS(4,3) is not residually finite. The right tool is Britton's lemma.

**Proposition 4.1.** Let e ∈ {3, 4}, k ∈ {e−1, e}, {m, n} = {3, 4}, and
w = x^{−k} y^{−m} x^{k} y^{n}, r = x^{−e} y^{−1} x^{e−1} y^{−1}, t = x^{−e} y x^{e−1} y.
Then t̄ is not conjugate to r̄^{±1} in G_w.

*Proof.*

*Structure of G_w.*
- Put a = x^k. Then G_w = ⟨x, y, a | a = x^k, a⁻¹y^m a = y^n⟩ = A ∗_C H, with A = ⟨x⟩ ≅ ℤ, C = ⟨a⟩ = ⟨x^k⟩, and H = BS(m, n) = ⟨a, y | a⁻¹y^m a = y^n⟩. Here a has infinite order in H, because its exponent sum maps it onto ℤ.
- In H, Britton's lemma applies with stable letter a. A *pinch* is a subword a⁻¹y^p a with m | p, or a y^p a⁻¹ with n | p. A word that contains a and has no pinch is ≠ 1.

*Reduction to H (MKS Theorem 4.6).*
- Let α, α' ∈ A∖C and b, b' ∈ H∖C. Every cyclically reduced conjugate of αb is c⁻¹g*c with g* ∈ {αb, bα} and c ∈ C (Magnus–Karrass–Solitar, Combinatorial Group Theory, Theorem 4.6).
- Suppose α'b' = c⁻¹αbc = αc⁻¹bc. Then α⁻¹α' ∈ A ∩ H = C and b' = (α'⁻¹α)c⁻¹bc.
- The option α'b' = c⁻¹bαc = c⁻¹bcα is impossible: α'b'α⁻¹ has reduced length 3, so it is not in H.
- Since (αb)⁻¹ ~ α⁻¹b⁻¹, we get:
  - α'b' ~ αb iff α' ∈ αC and b' = (α'⁻¹α)·a^{−j} b a^{j} for some j;
  - α'b' ~ (αb)⁻¹ iff α' ∈ α⁻¹C and b' = (α'⁻¹α⁻¹)·a^{−j} b⁻¹ a^{j} for some j.

*Case k = e − 1 (≥ 2).*
- Here r = x⁻¹·b and t = x⁻¹·b', with b = a⁻¹y⁻¹ay⁻¹ and b' = a⁻¹yay.
- (t ~ r) needs b' = a^{−j} b a^{j}. That is W₁ = y⁻¹a⁻¹y⁻¹a^{−j}y⁻¹ay⁻¹a^{j} = 1. For j ≠ 0 all y-syllables are y⁻¹; for j = 0 they are y⁻¹, y⁻², y⁻¹. None has exponent divisible by 3 or 4, so there is no pinch, and W₁ contains a. Hence W₁ ≠ 1.
- (t ~ r⁻¹) needs x⁻¹ ∈ xC, i.e. k = 2. Then b' = a·a^{−j}b⁻¹a^{j}, that is W₂ = y⁻¹a⁻¹y⁻¹a^{2−j}ya⁻¹ya^{1+j} = 1.
  - For j ≠ 2 the y-syllables are ±1.
  - For j = 2 the word reduces to y⁻¹a⁻²ya³.
  - In both cases there is no pinch and the word contains a, so W₂ ≠ 1.

*Case k = e.*
- Here r ~ b·x^{e−1} and t ~ b'·x^{e−1}, with b = y⁻¹a⁻¹y⁻¹, b' = ya⁻¹y, and x^{e−1} ∉ C.
- (t ~ r) needs b' = a^{−j}ba^{j}. That is W₃ = y⁻¹ay⁻¹a^{−j}y⁻¹a⁻¹y⁻¹a^{j} = 1. The y-syllables are y⁻¹, or y⁻² between a and a⁻¹ when j = 0. There is no pinch, so W₃ ≠ 1.
- (t ~ r⁻¹) needs x^{e−1} ∈ x^{−(e−1)}C, i.e. e | 2(e − 1), i.e. e | 2. This is false for e ∈ {3, 4}.

*Remaining hypotheses.* b, b' ∉ C, by the same no-pinch argument. ∎

**Coverage (computed bookkeeping).** `experiments/round30_bridgelemma_bscheck.py` (output `results/round30_bridgelemma_bscheck.txt`) checks three things:
1. All 8 E59 candidates and 8 of the 14 E120 candidates (all those with ratio (1,0,2,−1)) are, up to a signed permutation of {x, y}, rotation and inversion, one of the model triples of Proposition 4.1.
2. The factorisations used in the proof hold as identities in F(x, y) after substituting a = x^k.
3. W₁, W₂ and W₃, written in F(a, y), contain a and have no pinch for all |j| ≤ 40.

Item 3 is only a sanity check; the proof covers every j.

Result:
- E59: 8 of 8 candidates refuted.
- E120: 8 refuted by Proposition 4.1 and 2 by S₇. The 4 candidates with ratio (1,−1,0,−1) remain **open**. Their partners are x⁻⁴y^{±3}x³y^{∓4} and x⁻⁴y^{±4}x³y^{∓3}, which are not of the simple amalgam form.
- A bounded breadth-first search inside Fam(w, [r]) (`experiments/round30_bridgelemma_frozenbfs.py`; partners up to length 28, 1018 states) does not reach t for w = XXXXyyyxxxYYYY. This is inconclusive. Positive control: the same search finds the frozen move of the E59 escape (w = xxxyXXYYY) at length 11.

### 4.5 Consequence

Inside the computed caps, family-length-1 bridges do not occur in U₁₈ᵃ, V20a, V20b, V20c or V22, nor in the escaping control E59 (E120: 4 undecided). The escapes of E59 and E120 therefore use longer bridges. §2.4 confirms this: the escapes found by teleport closure have family length 2 (E59) and 3 (E120), through hub families next to T(3,4) relators. This matches R29 §3.

So the double-partner test, although it is exact, does **not** supply the property that E59, E120 and E334 lack. An honest proof of (B) has to control bridges of family length ≥ 2: chains w₁, w₂, … of non-torus frozen families.

## 5. Why (B) is still open, and what a proof would need

1. **Unbounded lengths.** A bridge may pass through states of any length. The closed components are not saturated (§0 item 7). Neither the teleport (exact in the torus families) nor the double-partner analysis (exact for family length 1, but cap-limited in both |r| + |w| and |t| + |w|) bounds the non-torus part.
2. **Family length ≥ 2.** No structural control was found. In the U₁₈ᵃ teleport closure at cap 30, the 29 non-torus orbits never lead to a new frame (computed, finite).
3. **Long t for a fixed short w.** Even for family length 1 the cap matters. For a fixed partner w that occurs with a short torus relator r, the torus relators t with t̄ ~ r̄^{±1} in G_w can be arbitrarily long. Excluding them needs a solution of the conjugacy problem in G_w restricted to torus elements. For the 32 U₁₈ᵃ partners, the finite-quotient obstruction is uniform in t. For the 20 first-pass ones it excludes every t (of any length) whose S₅ image has cycle type (5) when r's has type (1,1,3), but not the other t.

## 6. Leads for Round 31

1. **Family length 2 with uniform finite-quotient obstructions.** For U₁₈ᵃ, small finite quotients (S₅, sometimes S₄; S₇ for V20c) already separate r = xxxyXXy from its τ-image in every G_w found. Lead: classify the homomorphisms ρ: F₂ → A₅ with ρ(xxxyXXy) of order 3 and ρ(xxxYXXY) of order 5 (or the reverse), and test whether "ρ(w) = 1 implies the cycle types of ρ(r) and ρ(t) differ" holds along chains of non-torus families (w₁, w₂, …). If an invariant of this type separates 𝔗₀ from diag(1,−1)·𝔗₀ on all of C_U, it is a frame invariant in the sense of round-28-finiteness Proposition 1.4(a). For E59 it must fail, and indeed E59's partners are BS-type, where finite quotients are blind.
   - **A concrete family-length-2 test (design, not run).** This extends Lemma D to family length 2, which is the length of E59's escape (§2.4).
     - *Candidate.* Two teleport seeds A = (t₁, w₁) and B = (t₂, v) with non-torus partners, and an automorphism α, such that the middle state M = (α⁻¹(v), w₁) satisfies: α⁻¹(v) is conjugate to t₁^{±1} in G_{w₁}, and α(w₁) is conjugate to t₂^{±1} in G_v. Then A ~AC M and α(M) ~AC B. The frame of α(M) is f_A·μ(α)⁻¹, so f_A·μ(α)⁻¹·f_B⁻¹ ∈ Ŝ(U); a value outside D proves Ŝ(U) infinite.
     - *Positive control.* E59's chain (§2.4) has this form. Its normalising automorphism maps the middle relator YXXyxxxY to the hub h₂, and the signed permutation ι does too: YXXyxxxY = ι(h₂) up to cyclic permutation and inversion (computed, direct check). So the test can start with length-preserving α.
     - *Necessary conditions.* M must be unimodular. For every homomorphism ρ: G_{w₁} → S_n, ρ(α⁻¹(v)) and ρ(t₁) must have the same cycle type; likewise in G_v.
     - *Two elementary facts (proved) that limit which quotients help.* (a) For a unimodular pair, a nontrivial image in a finite group is perfect. S₃ and S₄ have no nontrivial perfect subgroup, and S₅ has only A₅, so the "M presents 1" filter needs perfect targets (A₅, PSL(2,7), A₆, …). (b) A homomorphism of G_{w₁} with abelian image factors through G_{w₁}^{ab} ≅ ℤ, on which t₁ and α⁻¹(v) both map to ±1. So such homomorphisms impose nothing: only non-abelian images are informative.
     - *Scale.* U₁₈ᵃ has about 3·10⁴ distinct partner words, so about 4.5·10⁸ partner pairs before filtering. A C++ implementation with precomputed tables of non-abelian homomorphisms for each partner word is needed.
2. **Hub chains as the escape mechanism.**
   - The escapes found by the teleport closures (§2.4) run through chains of hub families, with 4-syllable frozen relators x^a y x^{−(a−1)} y^{−b}, between T(3,4) relators. BS-type partners sit next to the T(2,P) families.
   - U₁₈ᵃ and V20a have neither next to a torus relator up to their caps, and they have no T(3,4) family at all. V20b and V22, however, have hubs next to their T(2,5) family at base + 5 (§3), so the property to aim for is "no chain of hub families joins two distinct translates of a T(2,P) family", not "no hubs".
   - Lead (i): for a hub word h, determine which torus relators can be partners of h. G_h is a one-relator group with a 4-syllable relator, open to the amalgam and HNN methods of Proposition 4.1. Then decide whether a hub family can touch a T(2,P) family of U₁₈ᵃ. Theorem T turns this into a question about lifts of one ℤ/5∗ℤ/2 (resp. ℤ/9∗ℤ/2) class.
   - Lead (ii): prove that a bridge between two translates of 𝔗₀ needs a chain of 4-syllable families. This is false for general classes, presumably, so test it first on the R29 census escapes.
   - The hub-shaped relator found in the L3 states of U₁₈ᵃ (X⁸Y³xy² up to signed permutation, canonical length 27) has a T(2,9) partner at length 31, and the frames there are consistent (§3, item 3). Next: enumerate its whole family (all partners up to length 30 or more) and all hub words adjacent to the two 𝔗₀ families. Hubs are the natural nodes of a family-length-2 bridge.
3. **Higher teleport caps and the other candidates.**
   - famenum is exact but exponential (about 7× per 2 letters for U₁₈ᵃ f0). A Ḡ-guided enumerator, generating partners directly as lifts of Ḡ normal-form words with χ = ±1 instead of filtering all necklaces, would reach caps 34–36.
   - Run teleport closures for V20b, V20c and V22 above cap 28 (done here at cap 28, §2.5).
   - Decide the 4 open E120 candidates (partners x⁻⁴y^{±3}x³y^{∓4}): a positive answer would give a short certified bridge mechanism to calibrate against.

## 7. Files

- `experiments/round30_bridgelemma_famenum.cpp`: exact family-teleport enumerator (selftest included).
- `experiments/round30_bridgelemma_adjacency.py`: non-torus partners adjacent to torus families (reads r25orb checkpoints).
- `experiments/round30_bridgelemma_doublepartner.py`: family-length-1 candidates.
- `experiments/round30_bridgelemma_separate.py`, `experiments/round30_bridgelemma_sepcheck.py`: S_n separation and independent re-check.
- `experiments/round30_bridgelemma_bscheck.py`: bookkeeping check for Proposition 4.1.
- `experiments/round30_bridgelemma_shapes.py`: 4-syllable (BS and hub type) relators in closed components.
- `experiments/round30_bridgelemma_seedshapes.py`: the same classification for the partners in teleport output.
- `experiments/round30_bridgelemma_frozenbfs.py`: bounded search inside one frozen family.
- `experiments/round30_bridgelemma_hubfam.py`: torus partners inside one frozen family (used for the U₁₈ᵃ hub family).
- `experiments/round30_bridgelemma_pipeline.sh`: reproduction script (sections build, calib, u18a, v20a, vother, dp, misc, all).
- `lean/ACResearch/Round30/BridgeLemmaKey.lean`: Lemmas K and P.
- `results/round30_bridgelemma_lean_compile.log`, `results/round30_bridgelemma_calibration.txt`, `results/round30_bridgelemma_adjacency.txt`, `results/round30_bridgelemma_shapes.txt`, `results/round30_bridgelemma_seedshapes.txt`, `results/round30_bridgelemma_hubfam.txt`, `results/round30_bridgelemma_doublepartner.txt`, `results/round30_bridgelemma_separate.txt`, `results/round30_bridgelemma_bscheck.txt`, `results/round30_bridgelemma_teleport.txt` (teleport runs and closures), `results/round30_bridgelemma_famenum_logs.txt` (famenum run logs), `results/round30_bridgelemma_seeds.tar.gz` (all teleport seed files).
- `certificates/round30_bridgelemma_sep_u18a.txt`: the 32 S₄/S₅ certificates.
- `certificates/round30_bridgelemma_sep_v20c.txt`: the 4 S₇ certificates.

## 8. Reproduction

Build:
```
g++ -O2 -march=native -std=c++17 -o famenum experiments/round30_bridgelemma_famenum.cpp
g++ -O2 -march=native -std=c++17 -o r25orb  experiments/round25_c4_orbit.cpp
g++ -O2 -march=native -std=c++17 -o r26junc experiments/round26_families_junctions.cpp
./famenum --fam "5,2,xyxxyxxyxxyxxyxxyxYXXYXXY,1,-2,0,1" --cap 20 --selftest
```
Everything else is in `experiments/round30_bridgelemma_pipeline.sh WORKDIR {build|calib|u18a|v20a|vother|dp|all}`. Typical commands:
```
nice -n 10 bash -c 'ulimit -v 3000000; ./famenum --fam "5,2,xyxxyxxyxxyxxyxxyxYXXYXXY,1,-2,0,1" --cap 28 --out u18a_f0_c28.seeds'
./r25orb --load u18a_c30.ckpt --lookup u18a_f0_c28.seeds --ref "1,-1,0,-1;-1,0,-3,1"
nice -n 10 bash -c 'ulimit -v 3000000; ./r25orb --load u18a_c30.ckpt --seeds SEEDS --cap 30 --store 32 --prodcap 42 --ref "1,-1,0,-1;-1,0,-3,1" --stop-infinite --save u18a_c30_tele.ckpt'
./r26junc --ckpt u18a_c30_tele.ckpt --lmax 30 --ref "1,-1,0,-1;-1,0,-3,1"
python3 -B experiments/round30_bridgelemma_doublepartner.py --ref "1,-1,0,-1;-1,0,-3,1" u18a_f0_c30.seeds u18a_f1_c30.seeds > dp_u18a.txt
python3 -B experiments/round30_bridgelemma_separate.py --nmax 6 dp_u18a.txt > sep_u18a.txt
python3 -B experiments/round30_bridgelemma_sepcheck.py sep_u18a.txt
python3 -B experiments/round30_bridgelemma_bscheck.py --jmax 40 dp_e59.txt dp_e120.txt dp_u18a.txt
export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round30/BridgeLemmaKey.lean
```
Family strings ("P,Q,c0,a,b,c,d"):

| class | family | string |
|---|---|---|
| U₁₈ᵃ | f0 | 5,2,xyxxyxxyxxyxxyxxyxYXXYXXY,1,-2,0,1 |
| U₁₈ᵃ | f1 | 9,2,yxxxyxxxyxYXXXYx,0,1,1,-3 |
| V20a | f0 | 7,2,xYXXXYXXXYxyxxxyxxxyxxxyxxxyxxxy,1,-3,0,-1 |
| V20a | f1 | 9,2,yxxxyxxxyxxxyxYXXXYXXXYx,0,1,-1,3 |
| E59 | — | 5,2,xxxyxxxyxxxyxxyxxyxxyxxy,1,-2,0,-1 and 4,3,yXyXyxYxYx,0,1,-1,-1 |
| E120 | — | 4,3,yXyXyXyxYxYxYx,0,1,-1,0 and 7,2,xxxxyxxxxyxxxxyxxxyxxxyxxxyxxxy,1,-3,1,-4 |

References (D):

| class | ref |
|---|---|
| U₁₈ᵃ | "1,-1,0,-1;-1,0,-3,1" |
| V20a | "1,1,0,-1;-1,0,3,1;-1,0,0,-1" |
| E59 | "1,1,0,-1;-1,0,0,-1" |
| E120 | "0,1,1,0;-1,0,0,-1" |
