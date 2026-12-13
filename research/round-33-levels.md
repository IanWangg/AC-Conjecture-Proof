# Round 33 — `levels` track: tower levels of AK(3)

2026-12-13. Researcher: `levels`. Starting point: [Round 32 levels report](round-32-levels.md), [Round 31](round-31-levels.md), [Round 30](round-30-levels.md), [Round 29](round-29-levels.md).

**No disproof is claimed.** One new level is closed in Lean — **level 4 of the L22_2 tower**, the first level ≥ 4 of any tower (§5). Level 3 of L24_53 stays open; no obstruction is proved.

Setting (unchanged): AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹); for R ∈ F₂″, Q_m(R) = ⟨x, y | R^m⟩; flip cokernel M_m(W, c) = ⟨x, y | Wc, c^m⟩. Corollary D2 = Lean `level_of_witness`: AK(3) ~AC (Wc, v) in F₂ and M_m(W, c) cyclic ⇒ level m closed. X = x⁻¹, Y = y⁻¹. Labels: Lean / proved / computed / conjectured / heuristic / external / open.

## 0. Summary

| # | result | label |
|---|---|---|
| 1 | The two Round 32 level-3 witnesses A, B of L24_53 have isomorphic cokernels: M₃(A) ≅ M₃(B) ≅ G = ⟨t, a ∣ a³, t²a⁻¹t⁻²(a⁻¹tat⁻¹)³⟩, cyclic iff K₃ = ⟨a_i ∣ a_i³, a_{i+2} = (a_i⁻¹a_{i+1})³⟩ is trivial (§1) | proved; computed check |
| 2 | **Theorem P**: every homomorphism K₃ → PSL(2, K), K any field, is trivial (trace map, four integer resultants 17, 27, 323, −27) (§2) | proved; computed check |
| 3 | **Lemma Q**: K₃ has a non-trivial finite quotient iff some finite simple T has a periodic orbit of Ψ(α, β) = (β, (α⁻¹β)³) on pairs of elements of order 3; none in 20 simple groups (up to A₁₃, O₈⁺(2), G₂(3), PSL(3,8), PSU(3,8)) (§3) | proved / computed |
| 4 | G has no quotient with c ≠ 1 in which t has order ≤ 4 (§3); G, K₃ resist Felsch and HLT enumeration up to 10⁷–2·10⁷ cosets (§4) | computed; heuristic |
| 5 | **Level 4 of L22_2 closed**: `ACResearch.Round33.LevelsR33.level4_L222`, `level4_L222_Q` (axioms propext, Classical.choice, Quot.sound). Witness W = `yXXXYYxxyyxYXYXXyyxxYx`, c = x⁻¹, v = `XXYXyy`; M₄ cyclic by a hand proof through the dihedral group D₁₆ (§5) | Lean |
| 6 | Felsch screens of all 6 570 Round 31 side-B pairs: at m = 4 only L22_2 pairs are cyclic (2 at cap 2·10⁵, 6 at cap 10⁶); for L24_53 nothing is cyclic at m = 3 (cap 2·10⁶) or m = 4 (cap 2·10⁵), and none of the 5 856 flip cokernels of L24_53 with \|c\| ≤ 5 is cyclic at m = 3 (cap 2·10⁵) (§6) | computed |
| 7 | Obstruction survey: no invariant of the surveyed kinds can separate AK(3) from (x, y) (§7) | external / proved |

## 1. The two witnesses A, B of level 3 of L24_53 define one group (proved)

A = (W_A, c_A) = (`XYYXyxyXYxyxYXXYxyXyxYxy`, y⁻¹), B = (W_B, c_B) = (`xyXyxYxyXYYXyxyXYxyxYXXY`, x⁻¹) (Round 32 §2.4; both are side-B pairs).

**Proposition 1.1 (proved).** M₃(A) ≅ M₃(B) ≅ G := ⟨t, a | a³, t²a⁻¹t⁻²(a⁻¹tat⁻¹)³⟩, via x ↦ t, y ↦ a for A and x ↦ a⁻¹, y ↦ t⁻¹ for B. The kernel of G → ℤ (t ↦ 1, a ↦ 0) is

K₃ = ⟨a_i (i ∈ ℤ) | a_i³, a_{i+2} = (a_i⁻¹a_{i+1})³⟩, a_i = tⁱat⁻ⁱ,

and M₃(A) (equivalently M₃(B)) is cyclic iff K₃ = 1 (Lemma D1).

*Proof.* The Reidemeister–Schreier rewrite of W_A·y⁻¹ (a_i = xⁱyx⁻ⁱ) is a conjugate of S_A = a₁⁻³a₀a₁a₀⁻¹a₁a₂⁻¹a₀⁻¹a₁a₀, and literally in F(t, a)

S_A = a₁⁻³ · (a₀² P r P⁻¹ a₀⁻²) · a₀³, P = (a₀⁻¹a₁)², r = a₂⁻¹(a₀⁻¹a₁)³ = t²a⁻¹t⁻²(a⁻¹tat⁻¹)³.

So ⟨⟨W_Ac_A, y³⟩⟩ and ⟨⟨r, a³⟩⟩ correspond under x ↦ t, y ↦ a. For B the rewrite (b_i = yⁱxy⁻ⁱ) is a conjugate of S_B = b₁⁻³b₂b₁b₂⁻¹b₀⁻¹b₁b₂⁻¹b₁b₂; under x ↦ a⁻¹, y ↦ t⁻¹ (so b_i ↦ a₋ᵢ⁻¹) S_B becomes c₁³ · Q r⁻¹ Q⁻¹ · c₀⁻³ up to the explicit conjugators printed by the script (c_j = a_{j−2}). Mod cubes the two recursions are a₂ = (a₀⁻¹a₁)³ (A) and a₀ = (a₁a₂⁻¹)³ (B); index reversal and a ↦ a⁻¹ turn the second into the first. ∎

*Check (computed).* `python3 -B experiments/round33_levels_tracemap.py` verifies all identities by free reduction (PART1 ok). (At m = 4 the two witnesses differ: A gives a₂ = a₀⁻¹a₁a₀a₁a₀a₁a₀⁻¹a₁, B gives a₀ = a₁a₂⁻¹a₁a₂a₁a₂a₁a₂⁻¹.)

So question 1 of the plan is one question: **is K₃ trivial?**

## 2. K₃ has no non-trivial PSL(2) image, over any field (Theorem P, proved)

**Theorem P (proved).** Every homomorphism K₃ → PSL(2, K), K any field, is trivial. Consequently no quotient of M₃(A) = M₃(B) has the image of K₃ = ⟨⟨c⟩⟩ inside PSL(2, K) (any K) unless c ↦ 1; in particular no finite quotient of M₃ with c ≠ 1 has a simple quotient of K₃'s image isomorphic to a subgroup of some PSL(2, q). This covers the Round 32 tests (PGL(2, K) images of M₃, PΓL(2, q) for q ≤ 169) and also every *twisted* or *periodic* PSL(2) quotient: P ⋊ ℤ with σ_P any field-automorphism twist, and T^k ⋊ ℤ with the shift permuting k copies of T = PSL(2, q).

*Proof.* Let ρ : K₃ → PSL(2, K̄) be non-trivial. Put H_i = ⟨a_i, a_{i+1}⟩; then a_{i+2} ∈ H_i, so H_{i+1} ⊆ H_i and K₃ = ⋃_n H_{−n}.

1. *Irreducible tail.* K₃ = M₃′ is perfect (Lemma D1), so ρ(K₃) is perfect and non-trivial. If every ρ(H_i) fixed a line, each would be metabelian, and since any four elements of K₃ lie in one H_{−n}, ρ(K₃) would be metabelian, hence trivial. So some ρ(H_j) is irreducible, and then ρ(H_i) ⊇ ρ(H_j) is irreducible for every i ≤ j. An irreducible pair contains no scalar, so ρ(a_i) has order exactly 3 for i ≤ j + 1.
2. *Trace coordinates.* Lift ρ(a_i) to Â_i ∈ SL(2, K̄) with Â_i³ = I, tr Â_i = −1 (possible for an element of order 3 of PSL(2) in every characteristic; in characteristic 3 Â_i is unipotent). Then Â_{i+2} = ε_i(Â_i⁻¹Â_{i+1})³ with ε_i = ±1. Put W_i = tr(Â_i⁻¹Â_{i+1}) and s(W) = W³ − 3W. Cayley–Hamilton gives (identities checked with generic matrices by the script):
   - tr(Â_i⁻¹Â_{i+1})³ = s(W_i), so s(W_i) = −ε_i ∈ {1, −1};
   - W_{i+1} = ε_i tr(Â_{i+1}⁻¹(Â_i⁻¹Â_{i+1})³) = ε_i(1 + W_i − W_i²), i.e. **W_{i+1} = Φ(W_i) := −s(W_i)(1 + W_i − W_i²)**;
   - tr[Â_i, Â_{i+1}] − 2 = (W_i + 1)(W_i − 2), so the pair is irreducible iff W_i ∉ {−1, 2}.
3. *Finite dynamics.* For i ≤ j − 1 (so that a_i, a_{i+1}, a_{i+2} all have image of order 3 and the pair is irreducible), W_i lies in the finite set D = {W : s(W)² = 1, W ∉ {−1, 2}} (at most 6 elements), and W_{i+1} = Φ(W_i) for i ≤ j − 2. A backward-infinite sequence in a finite set under a map has a repeated value, so **Φ has a periodic orbit inside D**.
4. *No periodic orbit exists (exact computation).* With f₊ = W³ − 3W − 1 (s = 1) and f₋ = W³ − 3W + 1 (s = −1), an element W ∈ D with Φ(W) ∈ D exists in characteristic p only if p divides one of the four resultants Res_W(f_a, f_b ∘ Φ):

   | from \ to | s = 1 | s = −1 |
   |---|---|---|
   | s = 1 | 17 | 27 |
   | s = −1 | 323 = 17·19 | −27 |

   All are non-zero, so in characteristic 0 and in every characteristic p ∉ {3, 17, 19} no element of D has a successor in D (in characteristic 2, f₊ ≡ f₋ and all four resultants are odd). In the three exceptional characteristics all roots lie in F_p and the graphs are:
   - p = 17: D = {3, 4, 7, 10, 13, 14}; Φ: 7 → 10 → 4 → 11 ∉ D, the other three leave D at once;
   - p = 19: D = {3, 7, 9, 10, 12, 16}; Φ: 7 → 16 → 11 ∉ D, the others leave at once;
   - p = 3: s(W)² = 1 iff W = ±1; W = −1 is reducible, and Φ(1) = 2 = −1 ∉ D.

   So Φ has no periodic orbit in D in any characteristic, contradicting step 3. ∎

*Reproduction (computed check of every number above).* `python3 -B experiments/round33_levels_tracemap.py` (PART2 ok: generic-matrix identities via a Gröbner normal form modulo det = 1, resultants, mod-p graphs).

*Remarks.* (i) The argument is a complete version of the Round 32 PGL(2) test: Round 32 found that M₃ has no PGL(2, K) image (the period-1 case, an integer Gröbner basis {1}); Theorem P removes every period and every twist, with a proof that a reader can check by hand (four integer resultants and three tiny graphs). (ii) The same method decides the PSL(2) images of the kernel K_m for **any S1 recursion of length 2** (a_{i+2} = F(a_i, a_{i+1}), a_i^m = 1): the irreducible states are trace triples with a finite constraint set, and non-trivial images correspond to periodic orbits of a finite partial map (heuristic remark; implemented only for A, B). (iii) Theorem P is consistent with the arithmetic heuristic of Round 32 §2.3: a cyclic M₃ needs N(W, c) = ±1, and A, B behave exactly like the cyclic Round 31 witnesses in that respect. It does not decide K₃.

## 3. Finite quotients of K₃: an exact criterion and a search (computed; negative)

**Lemma Q (proved).** K₃ has a non-trivial finite quotient iff there is a finite simple group T and a pair (α, β) ∈ T² with α³ = β³ = 1, (α, β) ≠ (1, 1), whose orbit under Ψ(α, β) = (β, (α⁻¹β)³) is periodic. In a non-trivial periodic orbit every entry has order exactly 3 and every α⁻¹β has order exactly 9; so T must contain elements of order 9.

*Proof.* (⇐) A periodic orbit (y_i, y_{i+1}) extends to a bi-infinite sequence satisfying the relations of K₃, so a_i ↦ y_i is a homomorphism, non-trivial. (⇒) A non-trivial finite quotient P of the perfect group K₃ has a non-abelian simple quotient T; let y_i be the image of a_i. The pairs (y_i, y_{i+1}) lie in the finite set T², and (y_{i+1}, y_{i+2}) = Ψ(y_i, y_{i+1}); a repetition i₁ < i₂ gives a periodic orbit, which is non-trivial because ρ(K₃) = ⋃ρ(H_{−n}) = ρ(H_{i₁}) for i₁ small enough. If some y_i = 1 in a periodic orbit, then y_{i+1} = (y_{i−1}⁻¹y_i)³ = 1, so all later entries are 1 and, by periodicity, all entries are 1; so every entry has order 3, and α⁻¹β has order 9 because its cube is an entry. ∎

This replaces the Round 32 searches for quotients P ⋊ ℤ of M₃ (low index ≤ 17, PΓL) by a search in T² that sees every period at once (quotients T^k ⋊ ℤ included), and Theorem P removes T = PSL(2, q).

**Search (computed).** `experiments/round33_levels_periodic.g`: α over class representatives of elements of order 3, β over *all* elements of order 3, iterate Ψ while the new entry has order exactly 3; any orbit surviving 40 steps would be tested for exact periodicity.

| T | |T| | elements of order 9? | pairs (α, β) | longest survival (steps) | periodic orbits |
|---|---|---|---|---|---|
| PSL(3,3), PSU(3,3), PSL(3,4), M₁₁, M₁₂, A₇, A₈ | — | no | — | — | impossible |
| PSp(4,3) | 25 920 | yes | 3 200 | 2 | 0 |
| A₉ | 181 440 | yes | 17 304 | 2 | 0 |
| A₁₀ | 1 814 400 | yes | 93 120 | 2 | 0 |
| PSp(6,2) | 1 451 520 | yes | 49 056 | 3 | 0 |
| PSU(4,3) | 3 265 920 | yes | 190 400 | 2 | 0 |
| PSL(4,3) | 6 065 280 | yes | 328 640 | 2 | 0 |
| A₁₁ | 19 958 400 | yes | 426 030 | 2 | 0 |
| A₁₂ | 239 500 800 | yes | 3 106 400 | 2 | 0 |
| PSL(3,8) | 16 482 816 | yes | 261 632 | 3 | 0 |
| PSU(3,8) | 5 515 776 | yes | 226 176 | 2 | 0 |
| A₁₃ | 3 113 510 400 | yes | 19 496 048 | 3 | 0 |
| G₂(3) | 4 245 696 | yes | 298 480 | 3 | 0 |
| O₈⁺(2) | 174 182 400 | yes | 1 825 600 | 3 | 0 |

(The last five rows are batch 2 of the script, `BATCH := 2;;`; outputs `results/round33_levels_periodic_batch{1,2}.txt`.)

So K₃ has no simple quotient among these groups (computed). Suzuki groups Sz(q) have order prime to 3 and so admit no non-trivial image of K₃ (proved, immediate from Lemma Q); Ree groups ²G₂(q), whose Sylow 3-subgroups contain elements of order 9, were not tested. Every Ψ-orbit leaves the domain within at most 3 steps in every group tried (and in PSL(2, K) within 3 steps by §2: p = 17 is the longest).

*PGL(3, ℂ) probe (heuristic).* `experiments/round33_levels_pgl3probe.py` searches numerically (Levenberg–Marquardt from random starts, numpy) for T ∈ PGL(3, ℂ) with T²AT⁻² = λ(A⁻¹TAT⁻¹)³ for both classes of elements A of order 3 in PGL(3, ℂ) (diag(1, ω, ω²) and diag(1, 1, ω)) and the three admissible scalars λ: 6 × 25 runs, smallest residual 2.9·10⁻² (with ‖T‖ escaping to infinity), no solution. This matches the dimension count (the equations overdetermine T by the codimension of the centraliser of A) and suggests that G has no irreducible representation in degree 3 either; an exact SL(3) trace-coordinate computation would be needed to make this a statement. (Reducible representations kill K₃: it is perfect, and Theorem P removes the 2-dimensional constituents.)

**Periodic quotients (computed).** Every finite quotient of G factors through G/⟨⟨tⁿ⟩⟩ (n = order of the image of t). The Felsch enumerator of §4 gives [G/⟨⟨tⁿ⟩⟩ : ⟨t⟩] = 1 for n = 1, 2, 3, 4 (4, 16, 113, 20 951 definitions; table checks OK), so **M₃(A) = M₃(B) has no quotient in which x (resp. y) has order ≤ 4 and c ≠ 1**. For n = 5, …, 17 the enumeration overflows at 2·10⁷ cosets.

## 4. A Felsch coset enumerator, and what it says about G (computed; heuristic)

`experiments/round33_levels_felsch.cpp` is a from-scratch Felsch-strategy coset enumerator (deduction stack with full relator scans of all cyclic conjugates, Holt-style coincidence queue, lookahead when the deduction stack overflows, final table verification: all entries defined, inverse columns consistent, every relator closes at every coset, subgroup generators fix coset 1).

*Calibration (computed).* S₃ (6), A₅ (60), PSL(2,7) (168), [A₅ : ⟨b⟩] = 20, the order-81 group Γ of Round 31 (81, and [Γ : ⟨a⟩] = 27), the Fibonacci groups F(2,5) ≅ C₁₁ and F(2,7) ≅ C₂₉ (33 239 definitions, 33 210 coincidences): all correct; Δ(3,3,3) overflows, as it must. On the three certified cyclic cokernels it is far stronger than GAP's HLT:

| cokernel | GAP / HLT (Rounds 29–31) | Felsch (this round) |
|---|---|---|
| L22_5 level-3 witness, [M₃ : ⟨y⟩] = 1 | 126 885 cosets | 1 274 definitions |
| L22_2 level-3 witness | 113 641 cosets | 811 definitions |
| L24_53 level-2 witness, [M₂ : ⟨x⟩] = 1 | 611 cosets | 342 definitions |

*G itself.* [G : ⟨t⟩] = |K₃|: Felsch overflows at 10⁷ cosets with 0.39 % coincidences (also with the five-generator presentation t, a₀, …, a₃ with relators of length ≤ 18: 0.27 %), GAP's HLT overflows at 10⁷ (two-relator presentation) and at 1.2·10⁷ (five generators). The number of live cosets grows linearly in the definitions with almost no coincidences, whereas the cyclic witnesses collapse after about a thousand definitions. *Heuristic:* K₃ is large (possibly infinite and not residually finite); a proof of either answer is open.

## 5. Level 4 of the L22_2 tower is closed (Lean)

R = L22_2 = `XXXYYxxyyxYXYXXyyxxYxy` (levels 2 and 3 were closed in earlier rounds, level 3 in Round 31).

**Theorem 5.1 (Lean: `ACResearch.Round33.LevelsR33.level4_L222`, `ACResearch.Round33.LevelsR33.level4_L222_Q`).** For every group Q and every surjection φ : F₂ ↠ Q with φ(R)⁴ = 1, φ(AK(3)) ~AC φ(x, y). In particular AK(3) is AC-trivial in Q₄(R) = ⟨x, y ∣ R⁴⟩. `#print axioms`: [propext, Classical.choice, Quot.sound]; no `sorry`, no `native_decide`.

The proof is Corollary D2 (`level_of_witness 4`) applied to the side-B pair

W = `yXXXYYxxyyxYXYXXyyxxYx` = g⁻¹Rg (g = R[0:21], a cyclic conjugate of R), c = x⁻¹, v = `XXYXyy`.

*(a) Side B: AK(3) ~AC (Wc, v) in F₂.* Certificate `certificates/round33_levels_L22_2_m4_sideB.json` (start σ(AK(3)) for σ = swap+invy, 104 moves, peak total length 33), built by `experiments/round30_levels_sidebcert.py` from the free cap-24 component of AK(3). Checks: coordinator verifier `experiments/round24_coordinator_acverify.py` → `"ok": true`; Lean `ACResearch.Round33.LevelsL222m4Cert.acEquiv_wit` (218 Round 27 `CokernelAutCert` moves AK(3) → σ(AK(3)) followed by the 104 moves, kernel-checked by `decide` in 4 segments).

*(b) M₄ = ⟨x, y ∣ Wc, c⁴⟩ is cyclic.* Certificate `certificates/round33_levels_L22_2_m4_deriv.json` (format round30-derivation-v1): c is a product of 332 conjugates of (Wc)^{±1}, (c⁴)^{±1}. Checks: free reduction in Python (the generating script), GAP free-group arithmetic (`experiments/round30_levels_derivcheck_gap.py` → `true`), Lean `ACResearch.Round33.LevelsL222m4Cert.deriv_ok` (axioms [propext]). Independently, coset enumeration gives [M₄ : ⟨y⟩] = 1 (Felsch: 174 438 definitions, table check OK; GAP HLT with max 10⁶: index 1, 112 ms). (Round 31 had screened this pair only up to 10⁵ cosets.)

*Hand proof of (b) (proved; it is exactly what the derivation encodes).* Put a_i = yⁱxy⁻ⁱ, u_i = a_i², v_i = a_{i+2}⁻¹u_ia_{i+2}. The reduced word Wc = `yXXXYYxxyyxYXYXXyyxxY` is, in F₂, a conjugate of the Reidemeister–Schreier word

S₀ = a₂⁻¹a₀²a₂a₁⁻¹a₀⁻², i.e. v_i = u_i a_{i+1} for all i (conjugating by yⁱ).

In M₄ every a_i is a conjugate of x = c⁻¹, so a_i⁴ = 1 and each u_i, v_i is an involution; hence a_{i+1} = u_iv_i. Let

P = ⟨u, b ∣ u², b⁴, w⁴, (w²b)²⟩, w = ub⁻¹ub.

The assignment u ↦ u₀, b ↦ a₂ respects these relators: u₀² = a₀⁴ = 1; a₂⁴ = 1; w ↦ u₀v₀ = a₁ and a₁⁴ = 1; w²b ↦ a₁²a₂ = u₁a₂ = v₁ (by S₁) and v₁² = 1.

*Lemma 5.2.* In P, b² = 1 (P ≅ D₁₆, |P| = 16 by GAP; the relator b⁴ is not needed). *Proof.* Put s = w², so s² = 1 and s b s = b⁻¹, s b⁻¹ s = b. Since u and b⁻¹ub are involutions, u inverts w, so u commutes with s. As b⁻¹ub = uw and s commutes with u and w: b u b⁻¹ = (sb⁻¹s)(sus)(sbs) = s(b⁻¹ub)s = s(uw)s = uw = b⁻¹ub, so u commutes with b². Then b⁻¹wb = (b⁻¹ub)(b⁻²ub²) = (uw)u = w⁻¹, so b⁻¹sb = w⁻² = s; but also b⁻¹sb = b⁻²s (from sbs = b⁻¹). Hence b² = 1. ∎

So a₂² = 1 in M₄; conjugating by y⁻², u₀ = a₀² = 1, hence a₁ = u₀v₀ = a₂⁻¹u₀a₂ = 1, so x = y⁻¹a₁y = 1 and c = 1. ∎

*How the derivation is built.* `experiments/round33_levels_l222deriv.py W c OUT.json` writes derivations of the four relator images (1, 1, 9 and 11 atoms), a 35-atom derivation of b² over the relators of P (Lemma 5.2, every step an equation checked by free reduction; Round 30's proof-producing Todd–Coxeter gives 3 518 atoms instead), substitutes, and finishes with the shift. `experiments/round33_levels_lean_gen.py` (a copy of the Round 31 generator, output to `lean/ACResearch/Round33/`) writes `LevelsL222m4Cert.lean`; `lean/ACResearch/Round33/LevelsR33.lean` applies `level_of_witness 4` with d = y and basis (p, q) = (x⁻¹, x⁻³y).

*Second pair.* (W′, c′) = (`yXXYYxxyxyXYYXXyyxxxYX`, x), W′ a cyclic conjugate of R⁻¹, is also cyclic at m = 4 (Felsch 174 438 definitions; GAP HLT index 1 at 10⁶, 155 ms); its side B was found (v ∈ {XXYXyy, XXyXyxY, XXyxYxY}) but it is not certified separately (not needed).

*Other m for this witness (computed).* Felsch with ⟨y⟩, cap 10⁶: index 1 at m = 2 (15 definitions) and m = 4; overflow at m = 3, 5, 6, 7, 8, 9, 10, 12, 16. The D₁₆ mechanism uses a_i⁴ = 1 in an essential way.

*Remark (proved, except where marked).* The mechanism is new: the RS relation is not an S1 recursion a_{i+2} = F(a_i, a_{i+1}) but a "conjugation law" a_{i+2}⁻¹u_ia_{i+2} = u_ia_{i+1}, in which the *middle* letter is a product of the involution u_i = a_i^{m/2} (bottom index) and its conjugate by the *top* letter. The proof of Lemma 5.2 never uses b⁴ and works verbatim for P_k = ⟨u, b ∣ u², b^{2k}, w^{2k}, (w^k b)²⟩ for every k ≥ 1 (P_k ≅ D_{8k}; GAP: [P_k : ⟨b²⟩] = |P_k| = 16, 24, 32 for k = 2, 3, 4). Hence for any side-B pair whose RS word is a_{i+2}⁻¹a_i^k a_{i+2}a_{i+1}^{−1}a_i^{−k} (this index pattern, or its reversal), M_{2k} is cyclic when k is even, and M_{2k} is cyclic iff M₂ is when k is odd. The shape scan of §6 finds this pattern only in L22_2 (four pairs, all with k = 2, all with the same RS word up to shift); for this witness the exponent k = 2 is fixed, so the argument gives exactly m = 4 (and m = 2).

## 6. Felsch screens: Round 31 side-B pairs at m = 3, 4 and the L24_53 cokernel census (computed)

`experiments/round33_levels_felschscreen.py` runs the Felsch enumerator on [M_m(W, c) : ⟨d⟩] (d = first of x, y, xy, xY, xxy, xyy with det(ev c, ev d) = ±1) for every pair of `results/round31_levels_sideB_pairs.txt.gz` (sections LC≤4, which contain the LC≤3 pairs).

| orbit | pairs | m | cap 2·10⁵: cyclic / undecided |
|---|---|---|---|
| L24_53 | 1 626 | 3 | 0 / 1 626 |
| L24_53 | 1 626 | 4 | 0 / 1 626 |
| L22_2 | 924 | 4 | **2** / 922 |
| L22_4 | 1 054 | 4 | 0 / 1 054 |
| L22_5 | 920 | 4 | 0 / 920 |
| L20_5 | 1 448 | 4 | 0 / 1 448 |
| L22_3 | 598 | 4 | 0 / 598 |

*Larger caps (computed).* L24_53 side-B pairs at m = 3 with cap 2·10⁶ (Round 32 had their 422 distinct cokernels at 10⁴ HLT cosets, 113 short ones at 10⁶): **0 cyclic, 1 626 undecided** (27 min). Census of all 5 856 flip cokernels M₃(W, c) of L24_53 with |c| ≤ 5 and c primitive (the Round 32 list `c5.cases`, which contains every side-B cokernel with |c| ≤ 5 for every v; Round 32 tested it with GAP HLT at 10⁴ cosets), Felsch with cap 2·10⁵ (7 min): **0 cyclic, 5 856 undecided**. So no flip cokernel of L24_53 with |c| ≤ 5 is certified cyclic at m = 3 with a cap above the 1.7·10⁵ definitions of the §5 witness (the certified level-2 and level-3 witnesses need at most 1 300 definitions; the other cyclic L22_2 cokernels below need up to 4.5·10⁵). m = 4 rescreen of the side-B pairs of all five orbits other than L24_53 with cap 10⁶ (about 26 min): L22_4 0/1 054, L22_5 0/920, L20_5 0/1 448, L22_3 0/598 cyclic; L22_2 **6**/924 cyclic: the two §5 pairs, the other two pairs with the same RS word (`XyXXYYxxyxyXYYXXyyxxxY` x, `xyXXXYYxxyyxYXYXXyyxxY` X; 4.3·10⁵ definitions) and two pairs with |c| = 3 (R itself with c = `YXy`, and `XXYYxxyxyXYYXXyyxxxYXy` with c = `Yxy`; 4.5·10⁵ definitions). All six concern the level already closed in §5. **Level 4 of every other tower stays open.**

*RS-shape scan (computed; `experiments/round33_levels_rsshape.py`, `results/round33_levels_rsshape.txt`).* Among the 682 distinct single-letter side-B pairs, the exact RS words have 5–12 syllables. Five-syllable words of the form a_j⁻¹a_i^k a_j a_l^{±1}a_i^{−k} occur in L22_2 (4 pairs, k = 2, the §5 index pattern: l is the middle index), L20_5 (4 pairs, k = 2) and L22_3 (8 pairs, k = 1 or 3); in L20_5 and L22_3, l is the bottom or top index, so these are S1 recursions (L20_5: a₀ = a₁²a₂⁻¹a₁⁻²a₂), not the D₁₆ pattern. For these, Felsch with cap 10⁶ overflows at m = 4, 8 (L20_5; 7.5 % coincidences at m = 4) and at m = 6, 12 (L22_3, k = 3); in GAP the L20_5 frame groups ⟨a₁, a₂ ∣ a_i⁴ (−N ≤ i ≤ 2)⟩ do not close within 2·10⁶ cosets for N ≤ 4. Part 2 of the scan drops the side-B restriction (all rotations W of R^{±1}, all letters c, eight towers including L24_6 and L24_14): the §5 pattern (expressed letter strictly between the extreme indices) occurs only for L22_2 (the same 4 pairs) and for L24_6 (4 pairs, RS word a₃⁻¹a₀⁻²a₃a₂⁻¹a₀², indices 0, 2, 3). In the L24_6 case the indices are not consecutive, the relation v₁ = u₁a₂ used for the fourth relator of P is not available, and Felsch (cap 10⁶) gives index 1 at m = 2 but overflows at m = 3, 4.

The L22_5 level-3 witness has, at m = 4, the RS word a₀a₁²a₂²a₀⁻¹a₂⁻¹a₁² (mod a_i⁴), which is not an S1 recursion; it is not cyclic within the caps. L24_6 and L24_14 are not in the Round 31 pair file and were not screened.

## 7. Obstruction attempt: what is known to fail (survey; no new obstruction)

An obstruction to AK(3) ~AC (x, y) would be a quotient φ : F₂ ↠ Q with φ(AK(3)) ≁AC φ(x, y). The repository already proves in Lean (Round 24, `LeanNoGo.lean`, `LeanKernels.lean`, `LeanJust.lean`) that Q can be taken *just-obstructing*, and that then Q is infinite, not virtually soluble, not simple, and has no non-trivial abelian, soluble or finite normal subgroup and no minimal normal subgroup. Survey of the invariants named in the plan:

- *Finite quotients* (Borovik–Lubotzky–Myasnikov, Cor. 1.3, external; Round 24 Lean re-proof for k = 2): never obstruct a pair normally generating F₂.
- *Soluble quotients* (Guyot, arXiv 1612.06912, external; Round 24 Lean for pairs): never obstruct a unimodular pair.
- *Lustig's Nielsen-class / Fox-calculus invariants* (Proc. LMS 62 (1991)): they distinguish simple-homotopy types of 2-complexes with non-trivial π₁ and are simple-homotopy invariants (external; Round 24 §1.1). Every balanced presentation of the trivial group has a contractible 2-complex, simple-homotopy equivalent to a point because Wh(1) = 0, so they cannot separate AK(3) from (x, y).
- *Barmak's GE₂ winding-polynomial invariant*: it lives in GL₂(ℤπ₁)/GE₂(ℤπ₁) and dies stably (Round 24 §1.2); for π₁ = 1 the ring is ℤ and GL₂(ℤ) = GE₂(ℤ), so it is void.
- *Myasnikov et al. (genetic / AC-graph searches)*: no invariant.
- *This track's levels*: for every closed (R, m) — now including (L22_2, 4) — no just-obstructing Q satisfies φ(R)^m = 1 (Lean, by Corollary D2). Every quotient on which the image of some closed tower relator has order dividing m is excluded.

New negative facts from this round that bear on obstructions: Theorem P and Lemma Q show that the natural candidate quotients of the open cokernel G (PSL(2, K) for any field, the 20 finite simple groups of §3, periodic/twisted versions) do not even see K₃. No obstruction is claimed.

## 8. Leads for Round 34

1. **Extend the D_{8k} mechanism beyond the side-B list.** Among the 682 single-letter side-B pairs only L22_2 has the conjugation-law RS word (§6). Search all (W, c) with |c| ≤ 6 (a cokernel census without side-B restriction, rewriting in a basis (c, d) for non-letter c) for RS words a_{i+2}⁻¹a_i^k a_{i+2}a_{i+1}^{−1}a_i^{−k} (or the reversed index pattern), for every open tower and k = 2, 3, 4 (levels 4, 6, 8), and run the side-B search only on the hits. Each hit with k even closes level 2k via Lemma 5.2 with a derivation of a few hundred atoms and the existing Lean pipeline (here: generator, `lake build`, 35 s).
2. **Decide K₃ by an infinite linear image or a hand proof.** K₃ is the direct limit of ⟨α, β⟩ under ψ(α, β) = (β, (α⁻¹β)³) modulo the ψ-orbit of α³, and G is an ascending HNN extension of H₀ = ⟨a₀, a₁⟩. A non-trivial ψ-equivariant representation into SL(3, K) or into a profinite/pro-p completion with order-9 elements would kill A and B; the SL(3) trace-coordinate version of Theorem P (9 trace functions) is the next computation. Further Lemma Q targets: Ree groups ²G₂(3^{2n+1}), PSL(3, q) with 9 | q − 1, by random sampling.
3. **Larger-cap Felsch rescreens at m = 4, 6, 8** of the side-B pairs, prioritizing pairs whose RS word is short or has a squared letter; the L22_2 hit needed 1.7·10⁵ definitions, just under the 2·10⁵ cap of the first screen.


## 9. Files and reproduction

Written by this track (nothing else was edited):

- `research/round-33-levels.md` — this report.
- `experiments/round33_levels_tracemap.py` — §1 (M₃(A) ≅ M₃(B) ≅ G by free reduction) and §2 (Theorem P: generic-matrix identities, resultants, mod-p graphs).
- `experiments/round33_levels_periodic.g` — §3 Lemma Q search (placeholders OUTFILE, NSTEPS; `BATCH := 2;;` for the second batch).
- `experiments/round33_levels_felsch.cpp` — §4 Felsch coset enumerator (`felsch MAXCOSETS "rel,..." "subgen,..."`, lower case = generator, upper case = inverse).
- `experiments/round33_levels_felschscreen.py` — §6 screen driver.
- `experiments/round33_levels_l222deriv.py` — §5 derivation of c in M₄ (hand proof through P ≅ D₁₆).
- `experiments/round33_levels_lean_gen.py` — copy of the Round 31 Lean generator writing to `lean/ACResearch/Round33/`.
- `experiments/round33_levels_rsshape.py` — §6 RS-shape scan (side-B pairs; all rotations and letters).
- `experiments/round33_levels_pgl3probe.py` — §3 numerical PGL(3, ℂ) probe (heuristic).
- `certificates/round33_levels_L22_2_m4_sideB.json` — AK(3) ~AC (Wc, v), coordinator-ac-v1, verifier ok.
- `certificates/round33_levels_L22_2_m4_deriv.json` — c as a product of 332 relator conjugates, round30-derivation-v1.
- `lean/ACResearch/Round33/LevelsL222m4Cert.lean` — generated data: `acEquiv_wit`, `acEquiv_pq`, `deriv_ok`, `W_conj`.
- `lean/ACResearch/Round33/LevelsR33.lean` — `level4_L222`, `level4_L222_Q`.
- `results/round33_levels_L22_2_m4_checks.txt` — all checks of §5 (Felsch, GAP HLT, |P|, derivation by Python and GAP, verifier, Lean axioms).
- `results/round33_levels_periodic_batch1.txt`, `results/round33_levels_periodic_batch2.txt` — §3 search outputs.
- `results/round33_levels_rsshape.txt` — §6 RS-shape scan output.
- `results/round33_levels_felschscreen_cap2e5.txt.gz` (first screen, cap 2·10⁵) and `results/round33_levels_felschscreen_large.txt.gz` (L24_53 m = 3 at 2·10⁶, the 5 856-cokernel census at 2·10⁵, the m = 4 rescreen at 10⁶) — §6, one line per case.

Reproduction (from the repository root; heavy jobs under `nice -n 10 bash -c 'ulimit -v 3000000; ...'`):

```
python3 -B experiments/round33_levels_tracemap.py                         # PART1 ok, PART2 ok
sed 's#OUTFILE#out.txt#; s#NSTEPS#40#' experiments/round33_levels_periodic.g > run.g; gap -q -o 2g run.g < /dev/null
g++ -O2 -std=c++17 -o felsch experiments/round33_levels_felsch.cpp
./felsch 10000000 "aaa,ttATTAtaTAtaTAtaT" "t"                             # G, subgroup <t>: overflow
./felsch 1000000 "yXXXYYxxyyxYXYXXyyxxY,XXXX" "y"                          # L22_2 level-4 witness: INDEX 1
python3 -B experiments/round33_levels_felschscreen.py ./felsch results/round31_levels_sideB_pairs.txt.gz 4 200000 OUT "L22_2 LC<=4"
python3 -B experiments/round33_levels_l222deriv.py yXXXYYxxyyxYXYXXyyxxYx X certificates/round33_levels_L22_2_m4_deriv.json
python3 -B experiments/round30_levels_derivcheck_gap.py certificates/round33_levels_L22_2_m4_deriv.json
g++ -O2 -std=c++17 -o qbfs experiments/round26_qn_bfs.cpp
./qbfs --R xyXY --m 12 --cap 24 --symm D8 --dir AK3_24 --time 240 --expect 2   # AK(3) free cap-24 component
python3 -B experiments/round30_levels_sidebcert.py AK3_24/queue.bin 24 XXXYYxxyyxYXYXXyyxxYxy yXXXYYxxyyxYXYXXyyxxYx X XXYXyy certificates/round33_levels_L22_2_m4_sideB.json
python3 -B experiments/round24_coordinator_acverify.py certificates/round33_levels_L22_2_m4_sideB.json
python3 -B experiments/round33_levels_lean_gen.py L22_2 4 XXXYYxxyyxYXYXXyyxxYxy yXXXYYxxyyxYXYXXyyxxYx X L222m4 \
  certificates/round33_levels_L22_2_m4_sideB.json certificates/round33_levels_L22_2_m4_deriv.json
cd lean && lake build ACResearch.Round33.LevelsL222m4Cert && lake env lean ACResearch/Round33/LevelsR33.lean
```
