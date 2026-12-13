# Round 31 — `levels` track: tower levels of AK(3)

2026-12-13. Researcher: `levels`. Starting point: [Round 30 levels report](round-30-levels.md), [Round 29 levels report](round-29-levels.md), [Round 28 towers report](round-28-towers.md).

**No disproof is claimed.** Everything below is a closure (an elimination at a level), a structural statement about closures, or a computed bound. No obstruction at any level is proved.

Setting (unchanged): AK(3) = (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹); for R ∈ F₂″ the tower quotient is Q_m(R) = ⟨x, y | R^m⟩. Level m is *closed* if AK(3) ~AC (x, y) in every group Q with a surjection φ : F₂ ↠ Q and φ(R)^m = 1. Closure tool (Round 29 Corollary D2 = Lean `level_of_witness`, Round 30): if AK(3) ~AC (Wc, v) in F₂, W a conjugate of R^{±1}, c primitive, and the flip cokernel M_m(W, c) = ⟨x, y | Wc, c^m⟩ is cyclic, then level m is closed (and so is every level d | m).

Word conventions: X = x⁻¹, Y = y⁻¹; [g, h] = g h g⁻¹ h⁻¹.

## 0. Results at a glance

| Orbit | level 2 | level 3 | level 4 | level 5 | level 6 | level 7 |
|---|---|---|---|---|---|---|
| L20_5 | closed (R28–29) | Lean (R30) | open | open (L3 witness: M₅ non-cyclic) | open (L3 witness: M₆ non-cyclic) | open |
| L22_3 | closed (R28–29) | Lean (R30) | open | open (L3 witness: M₅ non-cyclic) | open (L3 witness: M₆ non-cyclic) | open |
| L22_2 | closed (R28–29) | **Lean (R31)** `level3_L222_Q` | open | open | open | open |
| L22_4 | closed (R28–29) | **Lean (R31)** `level3_L224_Q` | open | open | open | open |
| L22_5 | closed (R28–29) | **Lean (R31)** `level3_L225_Q` | open | open | open | open |
| L24_6 | Lean (R30) | Lean (R30) | open | open | open | open |
| L24_14 | Lean (R30) | Lean (R30) | open | open | open | open |
| L24_53 | **Lean (R31)** `level2_L2453_Q` | open | open | open | open | open |

New this round (all Lean, file `lean/ACResearch/Round31/LevelsR31.lean`, each theorem depends only on `[propext, Classical.choice, Quot.sound]`, no `sorry`, no `native_decide`):

1. **Level 2 of L24_53** — `level2_L2453` (every φ with φ(R)² = 1) and `level2_L2453_Q` (Q = ⟨x, y | R²⟩). L24_53 was the last listed orbit open at level 2.
2. **Level 3 of L22_2, L22_4, L22_5** — `level3_L222(_Q)`, `level3_L224(_Q)`, `level3_L225(_Q)`.

Together with Round 30, **levels 2 and 3 are now closed in Lean or by certificates for every listed open orbit except level 3 of L24_53.** Level 4 and higher remain open for every orbit.

Structural results (proved, §3): (i) the Reidemeister–Schreier *shift criterion* for cyclicity of M_m; (ii) a *p-group (Frattini) criterion*; (iii) every m = 3 closure found so far (L20_5, L22_2, L22_4, L22_5) is one mechanism — a commutator recursion modulo cubes whose frame group is the 3-group Γ = ⟨B, C | B³, C³, (CB)³, [B, C]³⟩ of order 81 (a quotient of the Euclidean triangle group Δ(3,3,3)); the m = 2 closure of L24_53 is the dihedral 2-group analogue (hand proof, §1); all are instances of (ii); (iv) a *no-uniform-closure proposition*: a single witness closes all levels only if c lies in the finite residual of the one-relator group ⟨x, y | Wc⟩ (or AK(3) is AC-trivial).

Computed bounds (§4): for L20_5 and L22_3, 1 448 + 598 side-B witness pairs (W, c) (|c| ≤ 4) give no cyclic M_m at m = 4, 5, 6, 7 that a coset enumeration with 10⁵ (|c| ≤ 3: 2·10⁵) cosets can certify; the same holds at m = 3, 4 for 1 626 pairs of L24_53 (|c| ≤ 4) and at m = 4, 5, 6 for 924 + 1 054 + 920 pairs of L22_2/4/5 (|c| ≤ 4); the Theorem L3 witnesses stay undecided at m = 4, 7 with 8·10⁶ cosets, and **M₄ of both L3 witnesses has no non-abelian quotient in PGL(2, K) for any field K** (integer Gröbner basis = {1}).

Negative structural computations (§3.4): the finite-p-group frame mechanism does not extend beyond m = 3 for the witnesses found — the m = 4 frames have 2-quotients of order 2^72–2^161 by class 10–12 (L20_5's frame even maps onto D_∞), and the S1 frames for level 3 of L24_53 have 3-quotients of order 3^45 by class 10. The PGL(2) variety test (§3.6) finds quotients invisible to exhaustive screens: M₄, M₅, M₆ of the L22_2 level-3 witness map onto PGL(2, 7), into PSL(2, 41) and into PSL(2, 181²), and M₆ of the L22_5 witness into PSL(2, 47²), each with c of order m (explicit pairs checked directly).

## 1. Level 2 of L24_53

**Witness.** R = L24_53 = `XXYxyXyxYxyXYYXyxyXYxyxY`, W = R, c = y⁻¹, v = `XXYxyy`.

- *AC part (computed + Lean).* AK(3) ~AC (R·y⁻¹, v) in F₂: the Round 27 Aut path to a signed-letter image of AK(3) (215 moves) followed by 78 side-B moves (Lemma F1 moves on the R-side with v fixed, ending in AK(3)'s exhausted cap-24 cyclic-AC component). Certificate `certificates/round31_levels_L24_53_m2_sideB.json` passes `experiments/round24_coordinator_acverify.py` ("ok": true, peak length 37); the whole path is replayed in Lean as `LevelsL2453m2Cert.acEquiv_wit`.
- *Cokernel (computed + Lean).* M₂ = ⟨x, y | R y⁻¹, y⁻²⟩ is cyclic: the coset enumeration of ⟨x⟩ has index 1 (GAP; independently `experiments/round29_levels_tc.py`: index 1, 611 cosets, all relators checked). A derivation of y⁻¹ as a product of 674 conjugates of (R y⁻¹)^{±1} and (y⁻²)^{±1} was extracted by a subgroup-tracking proof-producing coset enumeration (`experiments/round31_levels_hderiv.py`), checked by GAP (`experiments/round30_levels_derivcheck_gap.py`: true) and by Lean (`LevelsL2453m2Cert.deriv_ok`, via `map_eq_one_of_foldA`).
- *Closure (Lean).* `level_of_witness 2` with basis (p, q) = (y⁻¹, x⁻¹y) gives `level2_L2453`.

**Mechanism (proved by hand; independent of the coset enumeration).** With a_i = x^i y x^{-i} the RS form of R·y⁻¹ is a₀⁻¹a₁a₀a₁⁻¹a₂a₁⁻²a₀a₁a₀⁻¹a₁a₂⁻² (cyclic word; `experiments/round31_levels_rsrec.py`). In K₂ every a_i is an involution, so the relation reads (a₀a₁)²a₂(a₀a₁)² = 1, i.e. a₂ = (a₁a₀)⁴, and by the shift a_{i+2} = (a_{i+1}a_i)⁴ for all i. The frame D = ⟨a₀, a₁⟩ is dihedral; a₂ = (a₁a₀)⁴ is a rotation with a₂² = 1, so a₂a₁ is a reflection and a₃ = (a₂a₁)⁴ = 1. By the shift, y = a₀ = x⁻³a₃x³ = 1 in M₂, so M₂ is cyclic. (D has order dividing 16: Proposition S2 with p = 2.)

**Search statistics (computed).** `gflip` side-B search for L24_53, |c| ≤ 3, v in the 94-element v-list: 1 618 passes, 978 distinct (W, c); permutation screen (all transitive images in S_n, n ≤ 7, `experiments/round31_levels_permscreen.py`): 842 pairs with no finite obstruction at m = 2; GAP coset enumeration (max 2·10⁵): 408 CYCLIC, 434 UNDECIDED, 0 NONCYCLIC. Every CYCLIC pair is a level-2 closure; the one certified above was chosen for the smallest derivation.

## 2. Level 3 of L22_2, L22_4, L22_5

| Orbit | W (conjugate of R^{±1}) | c | v | side-B moves (peak) | Aut prefix | derivation atoms | independent TC (⟨d⟩, cosets) |
|---|---|---|---|---|---|---|---|
| L22_2 | `XXYYxxyxyXYYXXyyxxxYXy` = g⁻¹R⁻¹g, g = `YXy` | x⁻¹ | `XXyyxY` | 58 (35) | 173 | 1 337 | index 1, 113 641 |
| L22_4 | `XYXYXyyxxxYXyXXYYxyxxy`, g = `YXyXXYYxyxxy` | x | `XYYXy` | 54 (31) | 215 | 1 373 | index 1, 1 237 230 |
| L22_5 | `XYYxyxxyXXYYXyyxxxYXXy`, g = `YXXy` | x | `XXYYxy` | 57 (32) | 0 | 553 | index 1, 126 885 |

(The Aut prefix column is the number of Round 27 Aut moves in the Lean replay; total Lean moves 231, 269, 57.)

- *AC part.* `certificates/round31_levels_L22_{2,4,5}_m3_sideB.json`, all "ok": true under `round24_coordinator_acverify.py`; Lean replays `LevelsL22{2,4,5}m3Cert.acEquiv_wit`.
- *Cokernel.* M₃ = ⟨x, y | Wc, c³⟩ cyclic; derivations `certificates/round31_levels_L22_{2,4,5}_m3_gammaderiv.json` (GAP check true; Lean `deriv_ok`). Independent check: `experiments/round29_levels_tc.py` (index 1, cosets as in the table).
- *Closure (Lean).* `level3_L222`, `level3_L224`, `level3_L225` and their `_Q` corollaries.

**Search statistics (computed).** Side-B, |c| ≤ 3: L22_2 750 passes / 620 distinct (W, c), L22_4 812 / 640, L22_5 728 / 582. Permutation survivors at m = 3: 416 / 450 / 388. GAP coset enumeration (max 2·10⁵): 38 / 16 / 16 CYCLIC; every one of these 70 closes within 3 000 cosets. The rest UNDECIDED, none NONCYCLIC.

The derivations were not obtained by a coset enumeration with proof tracking (that blew up in memory for m = 3, §5), but structurally, by §3.3 (`experiments/round31_levels_gammaderiv.py`).

## 3. Structure of the closures

### 3.1 The shift criterion (proved)

Let c be a letter, say c = g^{±1} with {g, t} = {x, y}, and a_i = t^i g t^{-i}. The kernel K_m of M_m(W, c) → Z (t ↦ 1, g ↦ 0) is generated by the a_i; since M_m/⟨⟨c⟩⟩ = ⟨t⟩ ≅ Z (W ∈ F₂″), M_m is cyclic iff g = 1 in M_m, iff a_N = 1 in K_m for one (equivalently every) N, because conjugation by t is an automorphism of M_m with a_i ↦ a_{i+1}. Rewriting Wc gives a relation S(a_0, …, a_s) and K_m = ⟨a_i (i ∈ Z) | a_i^m, S shifted⟩. **If a_s occurs exactly once in S, with exponent ±1 (after reducing exponents mod m and cyclically reducing)**, S solves to a recursion a_{k+s} = F(a_k, …, a_{k+s−1}), and K_m is the direct limit of Γ_m = ⟨B_0, …, B_{s−1} | y_k^m (k ≥ 0)⟩ (y_k = B_k for k < s, y_{k+s} = F(y_k, …, y_{k+s−1})) under the shift endomorphism σ : B_k ↦ y_{k+1}. Hence

> **Proposition S1.** M_m is cyclic iff y_N = 1 in Γ_m for some N. Any finitely presented truncation of Γ_m in which y_N = 1 (together with any relations that hold in K_m) gives a derivation of c from Wc and c^m.

*Proof.* Direct limit of a sequence of copies of Γ_m along σ; a_0 ↦ class of B_0 and a_0 = 1 iff σ^N(B_0) = y_N = 1 for some N. ∎

### 3.2 The p-group criterion (proved)

> **Proposition S2.** Suppose Γ_m is a finite p-group — or, more usefully, some finitely presented group T = ⟨B_0, …, B_{s−1} | y_0^m, …, y_N^m, r_1, …, r_j⟩ with every r_l trivial in K_m is a finite p-group (then Γ″ = Γ_m/⟨⟨σ^i(r_l) : i ≥ 0⟩⟩ is a quotient of T, σ descends to Γ″, and lim→(Γ″, σ) = K_m because each r_l is killed by a power of σ in Γ_m) — and the recursion word F lies in [F, F]F^p of the free group on s letters (e.g. F a commutator, or F a p-th power). Then σ^s(Γ_m) ⊆ Φ(Γ_m), σ is nilpotent on Γ_m, y_N = 1 for N large, and M_m is cyclic.

*Proof.* Write Γ for Γ_m or Γ″. For k ≥ s, y_k = F(y_{k−s}, …, y_{k−1}) ∈ [Γ, Γ]Γ^p = Φ(Γ), so σ^s(Γ) ⊆ Φ(Γ). If σ^{sj}(Γ) ⊆ Φ^j(Γ) then σ^{s(j+1)}(Γ) = σ^s(σ^{sj}Γ) ⊆ σ^s(Φ^j Γ) ⊆ Φ^j(σ^s Γ) ⊆ Φ^{j+1}(Γ) (σ^s is a homomorphism, so it maps [H,H]H^p onto [σ^sH, σ^sH](σ^sH)^p). For a finite p-group Φ^j(Γ) = 1 for j large; apply S1. ∎

All closures of this report and of Round 30 at m = 2, 3 are instances: the frame groups are the 3-group Γ of order 81 (§3.3) and dihedral 2-groups (§1).

### 3.3 All m = 3 closures are one Euclidean mechanism (computed; each instance Lean)

For the four m = 3 closures known (L20_5 Round 30; L22_2, L22_4, L22_5 this round) the RS relation, after rotation, reduction of exponents mod 3 and a shift, is a commutator recursion of length 2:

| Orbit | (W, c) | recursion mod cubes, a_{i+2} = REC(a_i, a_{i+1}) (REC written in B = a_i, C = a_{i+1}; x ↦ B, y ↦ C) | backward relation P(a₁, a₂)³ = 1 |
|---|---|---|---|
| L20_5 | (R, y⁻¹) | REC = `xyXY` = [B, C]; exactly a_{i+2} = [a_i, a_{i+1}^{-2}] for all m (§3.4) | P = `xy` = BC |
| L22_2 | (g⁻¹R⁻¹g, x⁻¹) | REC = `xYXy` = [B, C⁻¹] | P = `xY` = BC⁻¹ |
| L22_4 | (W, x) | REC = `yxYX` = [C, B] | P = `xY` = BC⁻¹ |
| L22_5 | (W, x) | REC = `yXYx` = [C, B⁻¹] | P = `xY` = BC⁻¹ |

(Indices after the tool's rotation, mod-3 reduction and shift; e.g. for L22_2 the raw RS relation a₂⁻²a₀²a₁a₂⁻¹a₀⁻²a₂³a₁⁻¹a₂⁻¹ becomes, mod cubes and after cyclic cancellation of a₂^{±1}, a₀⁻¹a₁a₂⁻¹a₀a₁⁻¹ = 1, i.e. a₂ = [a₀, a₁⁻¹].) The backward relation holds in K₃ because P(a₁, a₂) is a conjugate of a₁^{±1} by a₀^{±1}.

In each case the frame (a₁, a₂) generates a quotient of ⟨B, C | B³, C³, P³, REC(B, C)³⟩, which is Γ = ⟨B, C | B³, C³, (CB)³, [B, C]³⟩ up to C ↦ C^{±1} and conjugation. Γ has order 81: Δ(3,3,3) = ⟨B, C | B³, C³, (BC)³⟩ ≅ Z² ⋊ Z₃ has abelianisation Z₃², its derived subgroup Δ′ ≅ Z² is the normal closure of [B, C], and Γ = Δ/3Δ′ has order 9·9 (proved; GAP confirms 81). Γ is a 3-group and REC is a commutator, so Proposition S2 applies; explicitly a₅ = 1 in Γ, and Proposition S1 turns this into the derivation. The tool `experiments/round31_levels_gammaderiv.py` does exactly this (search a rotation with the top index once; build the recursion; find the backward relation; enumerate the 81-element frame group with proof tracking; expand a₅ = 1 into conjugates of Wc and c³; shift). Derivation sizes: L20_5 121 atoms (reproduces Round 30), L22_2 1 337, L22_4 1 373, L22_5 553.

Why m ≤ 3 is special (heuristic): the frame group must be finite (S2) while it is generated by elements of order m subject to products of order m. For m = 2 and 3 the relevant triangle groups are spherical or Euclidean (dihedral, Δ(3,3,3)), and one more relator of order m cuts them down to a small p-group. For m = 4 the Euclidean candidate Δ(2,4,4) would need a backward relation of order 2; the L20_5 frame has one, (CB²)², but its frame Z₄ *_{Z₂} D₈ is virtually free and maps onto D_∞ (§3.4). For m = 5 and m = 7 no Euclidean or spherical triangle group has all its orders in {m, m/2} (Δ(5,5,5), Δ(7,7,7) are hyperbolic). Consistently, the observed non-cyclic cokernels at m = 5 have PGL(2,5) ≅ S₅ (L20_5) and A₅ (L22_3) quotients, and at m = 4 the frames have rapidly growing 2-quotients (§3.4).

### 3.4 m = 4 for the Theorem L3 witnesses (proved structure; closure open)

`experiments/round31_levels_rsrec.py` (output `results/round31_levels_rsrec.txt`) gives the cyclically reduced RS relators.

*L20_5, (W, c) = (R, y⁻¹).* The relator is a₀⁻¹a₁²a₂⁻¹a₀a₁⁻² (no reduction needed), i.e.

> a_{i+2} = [a_i, a_{i+1}^{-2}] in K_m, for every m.

Modulo 3 this is the recursion [a_i, a_{i+1}] of §3.3. Modulo 4 it is a_{i+2} = [a_i, u_{i+1}] with u_i = a_i² an involution; the backward relation is (a₁a₀²)² = 1 (a₁a₀² = a₋₁a₀²a₋₁⁻¹). So the m = 4 frame group is a quotient of ⟨B, C | B⁴, C⁴, (CB²)²⟩ ≅ Z₄ *_{Z₂} D₈ (virtually free) by the relators y_k⁴, and K₄ is normally generated by the involutions u_i (modulo squares a₂ = 1). At m = 5, 7 the frame is a quotient of the hyperbolic Δ(5,5,5), Δ(7,7,7) (backward relation (CB⁻²)^m), and M₅ is known to be non-cyclic.

*L22_3, (W, c) = (R, x⁻¹).* The relator is a₂⁻⁴a₀a₁⁻¹a₂³a₁⁻²a₀⁻¹a₁³. Modulo 3 it collapses to a₂⁻¹ (Round 30's trivially-cyclic level 3). **Modulo 4 the a₂⁻⁴ syllable vanishes and the top index occurs once:** a₀a₁⁻¹a₂⁻¹a₁²a₀⁻¹a₁⁻¹ = 1, i.e. a_{i+2} = a_{i+1}² a_i⁻¹ a_{i+1}⁻¹ a_i a_{i+1}⁻¹ (a word in [F, F]), with backward relation (a₁⁻¹a₂)⁴ = 1: the frame is a quotient of the hyperbolic triangle group ⟨B, C | B⁴, C⁴, (B⁻¹C)⁴⟩ by the y_k⁴.

So for both L3 witnesses Proposition S1 applies at m = 4. The two cases differ for Proposition S2 (proved):

- *L20_5:* modulo all squares y_k² the recursion gives y₂ = [B, C²] = 1, so Γ₄ (and Γ″ with the backward relation, which becomes C² = 1) maps onto ⟨B, C | B², C²⟩ = D_∞. **Γ₄ is infinite and S2 can never apply to this witness at m = 4**; σ is nilpotent on the D_∞ quotient (σ²(D_∞) = 1), so this quotient does not obstruct either. Cyclicity of M₄ must come from S1 with an infinite frame (or fail).
- *L22_3:* modulo squares y₂ = (BC)², y₂² = 1 forces (BC)⁴ = 1, the quotient is D₈ and y₃ = 1 there. So the 2-quotients are consistent with S2: **if Γ″₄ (relators y_k⁴, (B⁻¹C)⁴) is a finite 2-group, level 4 of L22_3 is closed.**

Computed: GAP coset enumerations over the trivial subgroup of the truncations (k ≤ N ≤ 7) are undecided at 1–1.5·10⁶ cosets (`results/round31_levels_frame4.txt`). **The 2-quotients of Γ″₄ for L22_3 grow fast**: GAP `PQuotient` gives orders 2^10, 2^37, 2^161 for classes ≤ 4, 8, 12 (computed, `results/round31_levels_pq4.txt`; the relators y_k⁴ with k ≥ 9 lie in terms of the lower exponent-2 central series below class 12, so these are the class-≤ 12 quotients of the full Γ″₄). So if Γ″₄ is a finite 2-group at all, it has order ≥ 2^161 (computed), far beyond enumeration; heuristically it is infinite. The same holds for the L22_3 side-B pair (W, c) = (`XXXYxYXyyxxxYXXXYxyxxy`, x⁻¹), whose m = 4 recursion is the pure commutator a_{i+2} = [a_{i+1}, a_i] (the exact m = 4 analogue of the m = 3 mechanism, frame a quotient of Δ(4,4,4)): 2-quotients of order 2^10, 2^20, 2^37, 2^72 at classes ≤ 4, 6, 8, 10. **Conclusion (heuristic, backed by these computations): the finite-p-group frame mechanism that closes every m ≤ 3 level does not extend to m = 4** — unlike Δ(3,3,3), the triangle groups Δ(4,4,4) and Z₄ *_{Z₂} D₈ are not virtually abelian, and the y_k⁴ relators do not cut them down to a small 2-group.

*Level 3 of L24_53 (the last open level ≤ 3).* Eight single-letter side-B pairs of L24_53 (e.g. (`XYYXyxyXYxyxYXXYxyXyxYxy`, y⁻¹), all surviving the S_n screen at m = 3, 4) have an S1 recursion modulo cubes, a_{i+2} = (a_i⁻¹a_{i+1})³ (frame a quotient of Δ(3,3,9)); the recursion word is a cube, so S2 would apply to a finite 3-group frame, but the 3-quotients of ⟨B, C | y₀³, …, y₇³⟩ have orders 3^3, 3^7, 3^13, 3^24, 3^45 at classes ≤ 2, 4, …, 10 and the coset enumeration over the trivial subgroup is undecided at 2·10⁶ (computed, `results/round31_levels_pq4.txt`). So no small-frame closure of level 3 of L24_53 exists among these pairs.

S1 scan (computed, `results/round31_levels_rsrec_scan.txt`): among the single-letter-c side-B pairs, the number with a top-index-once recursion at m = 4 is 16/140 (L20_5), 32/64 (L22_3), 4/110 (L22_2), 12/116 (L22_4), 8/96 (L22_5), 8/156 (L24_53); none is trivially cyclic (at m = 3, 42 of the 64 L22_3 pairs are trivially cyclic, as Round 30 found).

### 3.5 No uniform closure from one witness (proved)

> **Proposition U.** Let (W, c) be a flip witness, G = ⟨x, y | Wc⟩. If π : G → P is a finite quotient with π(c) of order k > 1, then M_m(W, c) is non-cyclic for every m ∈ kZ. Consequently, if M_m(W, c) is cyclic for all m ≥ 1, then either c = 1 in G — and then AK(3) is AC-trivial — or c lies in the finite residual of G (so G is not residually finite).

*Proof.* M_k = G/⟨⟨c^k⟩⟩ maps onto P with c ↦ π(c) ≠ 1, so c ≠ 1 in M_k, i.e. M_k is non-cyclic (Lemma D1); the same quotient works for every multiple of k. If c = 1 in G, then G ≅ F₂/⟨⟨Wc, c⟩⟩ = F₂/⟨⟨W, c⟩⟩ ≅ Z, so the one-relator group ⟨x, y | Wc⟩ is free of rank 1 and Wc is primitive (external: a one-relator group is free only if its relator is primitive, Whitehead; see Lyndon–Schupp, *Combinatorial Group Theory*, Ch. II §5); a pair (p, v) with p primitive and ⟨⟨p, v⟩⟩ = F₂ is AC-equivalent to a basis (change basis so p = x; then v ≡ y^{±1} mod ⟨⟨x⟩⟩ and v can be cleared by multiplying with conjugates of x). ∎

So a uniform-in-m closure needs either different witnesses for different m, or a non-residually-finite one-relator group ⟨x, y | Wc⟩ (Baumslag–Solitar-type behaviour) with c in its finite residual. Every finite quotient of G with c ≠ 1 obstructs a whole arithmetic progression of levels *for that witness*. Instances: each L3 witness of L20_5 and L22_3 has a finite quotient with c of order 5 and one with c of order 6 (Round 30; order exactly 6 because M₂, M₃ are cyclic); the L22_4 witness of §2 has a degree-7 quotient of M₄ with c ≠ 1 (so it closes no level divisible by 4); the L24_53 witness of §1 has quotients of degree 5, 7, 5 at m = 3, 4, 5 (`results/round31_levels_witness_perm.txt`). The L22_2 and L22_5 witnesses of §2 survive the S_n screen (n ≤ 7) and the PSL(2, p) screen (p ≤ 23) at m = 2, 4, 5, 6, but the PGL(2) variety test (§3.6) finds a characteristic-7 point for the L22_2 witness at m = 4, and indeed **M₄ of the L22_2 witness maps onto PGL(2, 7) ≅ PSL(3, 2):C₂ (degree 8, c of order 4)** (computed, `results/round31_levels_psl_perm8.txt`; checked by direct evaluation and GAP), M₅ of it maps to PSL(2, 41) with c of order 5 and M₆ to PSL(2, 181²) with c of order 6 (§3.6; beyond the p ≤ 23 screen), so that witness closes no level divisible by 4, 5 or 6. M₆ of the L22_5 witness maps to PSL(2, 47²) with c of order 6 (§3.6), so it closes no level divisible by 6; at m = 4, 5 it survives every test run (S_n, n ≤ 7; PSL(2, p), p ≤ 23; no characteristic-0 PGL(2) image; coset enumeration undecided at 2·10⁷), so it is the remaining single-witness candidate for levels 4 and 5 of L22_5 (§8).

### 3.6 PSL(2)/PGL(2) quotients of a cokernel, decided over all fields (computed)

`experiments/round31_levels_sl2var.py` evaluates Wc and c in the generic 2×2 trace algebra over Z[X, Y, Z] (X = tr A, Y = tr B, Z = tr AB; Cayley–Hamilton reduction) and writes a Singular script computing an integer Gröbner basis of the irreducible locus (saturation by tr[A, B] − 2) with ρ(Wc) = ±I and ρ(c)^m = ±I. As M_m′ is perfect (Lemma D1) and M_m/⟨⟨c⟩⟩ ≅ Z, a homomorphism M_m → PGL(2, K) (any field K) has non-abelian image iff it is irreducible iff c is not killed; Gröbner basis {1} means no such homomorphism in any characteristic, {N} means only in characteristics p | N.

| witness | m | result |
|---|---|---|
| L20_5 (R, y⁻¹) | 4 | basis {1} for ε = +1 and −1: **no non-abelian PGL(2, K) quotient for any field K** |
| L22_3 (R, x⁻¹) | 4 | basis {1} for ε = ±1: same |
| L22_3 (R, x⁻¹) | 5 | solutions in characteristic 0 (Singular output not kept; consistent with the verified degree-5 A₅ image in `results/round31_levels_witness_perm.txt`) |
| both | 7 | full ideal: Singular ran out of memory (3 GB cap); split by the two cubic factors of f₇: see below |
| L22_2 level-3 witness (g⁻¹R⁻¹g, x⁻¹) | 4 | basis {7, Y − 3Z, X + 3, T + 3, Z² + 2} (ε = +1; ε = −1 symmetric): a point in characteristic 7 only, with Z ∈ F₄₉ — realised by **PGL(2, 7) ≅ PSL(3, 2):C₂ acting on 8 points** (a = (1,2,3,4)(5,6,7,8), b = (2,3,5,6,4,8); Wc = 1, c of order 4) |
| L22_2 level-3 witness | 5 | split by the factors of f₅ = (X² − X − 1)(X² + X − 1): characteristic 41 only (basis {41, Y + 20Z, X − 6, T + 10, Z² + 25}) — an explicit irreducible pair A = [[0, −1], [1, 6]], B ∈ SL(2, 41) with tr B = −2, tr AB = −4 has W c = I, c⁵ = ±I, c ≠ ±I (checked directly), so **M₅ of the L22_2 witness maps to PSL(2, 41) with c of order 5** |
| L22_2 level-3 witness | 6 | split by the factors of f₆ = X(X − 1)(X + 1)(X² − 3): characteristic 181 only, X² = 3 (basis {181, Y − 11Z, X + 33, T − 31, Z² − 63}); 63 is a non-residue mod 181, and an explicit pair over F_{181²} (checked directly) has W c = ±I, c⁶ = ±I, c², c³ ≠ ±I: **M₆ of the L22_2 witness maps to PSL(2, 181²) with c of order 6** |
| L22_5 level-3 witness (W, x) | 4 | split by X(X² − 2): basis {1} over Q for both factors and both ε: **no characteristic-0 PGL(2) image**; over Z: (ε = +1, X) gives {1}; (ε = +1, X² − 2) timed out at 420 s and ε = −1 was not reached — positive characteristic undecided |
| L22_5 level-3 witness | 5 | split by (X² − X − 1)(X² + X − 1): basis {1} over Q for both factors and both ε: **no characteristic-0 PGL(2) image**; over Z: the first integer computation ran out of memory (3 GB) — positive characteristic undecided |
| L22_5 level-3 witness | 6 | ε = +1, factor X² − 3: characteristic 47 only ({47, Y − 5Z, X + 12, T − 35, Z² − 18}); the explicit pair with traces (X, Y, Z) = (−12, 11, 21) in F₄₇ has W c = ±I, c⁶ = ±I, c, c², c³ ≠ ±I (checked directly): **M₆ of the L22_5 witness maps to PSL(2, 47²) with c of order 6**. All other factors give {1} (ε = −1, X² − 3 over Z: out of memory) |
| L20_5 / L22_3 L3 witnesses | 7 | split by the cubic factors of f₇: ε = +1, first factor: {1} over Q for both; the next computations timed out (240 s) or ran out of memory. Partial: no characteristic-0 image for (ε = +1, tr c a root of t³ − t² − 2t + 1) |

Second check (computed): exhaustive PSL(2, p) pair screen, p ≤ 31 (`experiments/round31_levels_pslscreen.py`, output `results/round31_levels_psl_perm8.txt`): no quotient with c ≠ 1 at m = 4, 7 for either L3 witness. (An earlier run of the same screen, whose console output was not kept, also found none at m = 8, 9, 11, 12, 13, and found a PSL(2, 29) quotient for L22_3 at m = 10, consistent with the order-5 quotient and Proposition U.)

Reading (heuristic): M₄ for the L3 witnesses has no finite quotient detected by S_n (n ≤ 8) and no PGL(2) quotient at all; this is mild evidence that M₄ is cyclic (level 4 closable), not a proof.

## 4. Searches at levels 4–7 (computed bounds, no closure)

Side-B searches (`gflip` with the Round 29 B-only output; AK(3) cap-24 component: 197 870 cyclic-AC orbits, 94 v's) followed by the permutation screen (S_n, n ≤ 7 or 8) and GAP coset enumeration of ⟨d⟩ in M_m.

| Orbit | |c| | passes / distinct (W, c) | m | perm survivors | GAP TC (max cosets) | CYCLIC |
|---|---|---|---|---|---|---|
| L20_5 | ≤ 3 | 1 296 / 860 | 4, 5, 7 | 358, 434, 488 | 2·10⁵ | 0 (all UNDECIDED) |
| L22_3 | ≤ 3 | 510 / 390 | 4, 5, 7 | 184, 166, 210 | 2·10⁵ | 0 (all UNDECIDED) |
| L20_5 | ≤ 4 | 2 032 / 1 448 | 4, 5, 6, 7 | 986, 758, 858, 1 106 | 10⁵ | 0 (all 3 708 UNDECIDED) |
| L22_3 | ≤ 4 | 730 / 598 | 4, 5, 6, 7 | 1 478 in total | 10⁵ | 0 (all UNDECIDED) |
| L24_53 | ≤ 3 | 1 618 / 978 | 3, 4 | 1 046 in total | 10⁵ | 0 (all UNDECIDED) |
| L24_53 | ≤ 4 | 2 438 / 1 626 | 3, 4 | 1 766 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_2 | ≤ 3 | 750 / 620 | 4, 5, 6 | 1 142 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_2 | ≤ 4 | 1 088 / 924 | 4, 5, 6 | 1 676 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_4 | ≤ 3 | 812 / 640 | 4, 5, 6 | 1 096 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_4 | ≤ 4 | 1 288 / 1 054 | 4, 5, 6 | 1 858 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_5 | ≤ 3 | 728 / 582 | 4, 5, 6 | 1 072 in total | 10⁵ | 0 (all UNDECIDED) |
| L22_5 | ≤ 4 | 1 102 / 920 | 4, 5, 6 | 1 608 in total | 10⁵ | 0 (all UNDECIDED) |

The |c| ≤ 4 lists contain the |c| ≤ 3 lists. They also contain the Round 28 m = 2 flip witnesses with k = |R| (checked for L20_5 (R, x⁻¹y), L22_3, L22_4).

Theorem L3 witnesses: GAP `CosetTableFromGensAndRels` of ⟨d⟩ with 8·10⁶ cosets UNDECIDED at m = 4 and m = 7 for both; the L22_2 and L22_5 level-3 witnesses UNDECIDED at m = 4, 5, 6 with 4·10⁶ cosets, and the L22_5 witness UNDECIDED at m = 4, 5 with 2·10⁷ cosets (`results/round31_levels_bigtc.txt`). The pair (L20_5: W = R, c = x) passes every permutation test for m ≤ 8 but is undecided by coset enumeration.

These are bounds on what the finite tests decide, not evidence of obstruction: "UNDECIDED" means the enumeration overflowed, and BLM shows finite and soluble quotients can never obstruct AC.

## 5. Obstruction side and negative results

- No candidate obstruction was found. Every non-cyclic cokernel found (m = 3–6) is certified by a *finite* quotient of M_m (permutation groups of degree ≤ 8, S₅ ≅ PGL(2,5), A₅, PGL(2,7), PSL(2,41), PSL(2,181²), PSL(2,47²)). Such a quotient shows that one witness fails at a progression of levels, never that a level is obstructed (BLM: finite and soluble quotients never obstruct).
- Infinite non-soluble quotients (question 4): M_m is a quotient of Q_m (in M_m, R^{±m} is a conjugate of W^m = c^{−m} = 1), so a non-cyclic M_m is a natural source of non-soluble images of Q_m. For the L3 witnesses at m = 4, M₄ has no PGL(2, K) image with c ≠ 1 for any field K, so the PSL(2, ℂ) route does not even see these cokernels. Q_m itself has many PSL(2, ℂ) images, but we have no AC-class invariant for an infinite image that could be evaluated, so question 4 remains open (no candidate).
- Proof-producing coset enumeration with subgroup tracking (`round31_levels_hderiv.py`) works for small cases (L24_53, m = 2: 674 atoms) but runs out of memory for the m = 3 L22 cases (derivation words grow faster than the coset table); the structural route of §3.3 replaced it.

## 6. Files

Experiments (all new, `experiments/`):
- `round31_levels_permscreen.py` — exhaustive transitive-permutation screen of M_m (numpy).
- `round31_levels_pslscreen.py` — exhaustive PSL(2, p) screen.
- `round31_levels_tcscreen.py` — GAP coset-enumeration cyclicity screen.
- `round31_levels_sl2var.py` — trace-algebra / integer Gröbner basis PGL(2)-quotient test (with `selftest`).
- `round31_levels_hderiv.py` — subgroup-tracking proof-producing coset enumeration (HLT and Felsch).
- `round31_levels_gammaderiv.py` — structural derivations via the RS recursion and a finite frame group (§3.3).
- `round31_levels_lean_gen.py` — Lean certificate generator (side-B certificate + derivation → `Levels<NAME>Cert.lean`).
- `round31_levels_rsrec.py` — Reidemeister–Schreier relator of W c, its reduction mod m and the recursion of Proposition S1 when it exists.
- `round31_levels_pairverify.py` — direct check of a PSL(2, p²) quotient of M_m from a characteristic-p point of the trace variety.

Certificates (`certificates/`): `round31_levels_L24_53_m2_sideB.json`, `round31_levels_L24_53_m2_deriv.json`, `round31_levels_L22_{2,4,5}_m3_sideB.json`, `round31_levels_L22_{2,4,5}_m3_gammaderiv.json`, `round31_levels_L20_5_m3_gammaderiv.json` (re-derivation of Round 30's level-3 derivation by the structural tool).

Lean (`lean/ACResearch/Round31/`): `LevelsL2453m2Cert.lean`, `LevelsL222m3Cert.lean`, `LevelsL224m3Cert.lean`, `LevelsL225m3Cert.lean` (certificate data, `acEquiv_wit`, `deriv_ok`, `W_conj`), `LevelsR31.lean` (main theorems `level2_L2453`, `level2_L2453_Q`, `level3_L222`, `level3_L222_Q`, `level3_L224`, `level3_L224_Q`, `level3_L225`, `level3_L225_Q`).

Results (`results/`):
- `round31_levels_sideB_summary.txt`, `round31_levels_sideB_pairs.txt.gz` — side-B search runs and all distinct witness pairs (W, c).
- `round31_levels_tc_screens.txt` — counts of every GAP coset-enumeration screen and all CYCLIC lines; `round31_levels_tc_undecided.txt.gz` — every UNDECIDED case (for reruns with larger limits).
- `round31_levels_witness_perm.txt` — permutation-screen lines of the certified and L3 witnesses (obstructions at other m; independently re-checked by direct permutation evaluation).
- `round31_levels_bigtc.txt` — 4·10⁶ / 8·10⁶-coset enumerations; `round31_levels_indep_tc.txt` — independent Python coset enumerations of the four certified cokernels.
- `round31_levels_sl2var.txt` — integer Gröbner bases of all PGL(2) variety runs (full and factor-split), with the explicit-pair checks; `round31_levels_psl_perm8.txt` — PSL(2, p) screens and the degree-8 PGL(2, 7) quotient.
- `round31_levels_rsrec.txt`, `round31_levels_rsrec_scan.txt` — RS relators/recursions of the certified and L3 witnesses, and the S1 scan of all single-letter side-B pairs.
- `round31_levels_frame4.txt`, `round31_levels_pq4.txt` — m = 4 (and L24_53 m = 3) frame-group truncation tests and p-quotient growth.

## 7. Reproduction

```
export PATH=$HOME/.elan/bin:$PATH; cd lean
lake build ACResearch.Round31.LevelsL2453m2Cert ACResearch.Round31.LevelsL222m3Cert \
  ACResearch.Round31.LevelsL224m3Cert ACResearch.Round31.LevelsL225m3Cert
nice -n 5 lake env lean ACResearch/Round31/LevelsR31.lean     # prints the axioms of the 8 theorems
cd ..
python3 experiments/round24_coordinator_acverify.py certificates/round31_levels_L22_2_m3_sideB.json   # etc.
python3 -B experiments/round30_levels_derivcheck_gap.py certificates/round31_levels_L22_2_m3_gammaderiv.json
python3 -B experiments/round31_levels_gammaderiv.py XXYYxxyxyXYYXXyyxxxYXy X out.json   # re-derive
python3 -B experiments/round31_levels_sl2var.py XXYYxyyxYXXyxYYXyxxy Y 4 v.sing && Singular -q v.sing
python3 -B experiments/round31_levels_rsrec.py XXYxyXyxYxyXYYXyxyXYxyxY Y 2 3 4             # RS relators / recursions
python3 -B experiments/round31_levels_pairverify.py XXYYxxyxyXYYXXyyxxxYXy X 5 41 3 6 2 4  # PSL(2,41) image of M5 (L22_2 witness)
python3 -B experiments/round31_levels_permscreen.py WCFILE 7 2,3,4 OUT; python3 -B experiments/round31_levels_tcscreen.py CASES 100000 OUT
```


## 8. Leads for Round 32

1. **Level 3 of L24_53 (the last open level ≤ 3).** No side-B pair with |c| ≤ 4 and v in the 94-word list has a cyclic M₃ certifiable by coset enumeration with 10⁵ cosets (922 pairs survive the S_n screen at m = 3), and the eight S1 pairs have big frames (§3.4). Next: (a) the 1 504-word v-list of words of length ≤ 10 and |c| = 5; (b) the A-side of `gflip` (general one-substitution flips A c → A′c with k ≠ |R| and larger EA, Round 29), which closes a level without any cokernel condition; (c) larger coset limits (10⁷–10⁸, ACE-style lookahead) on the 922 surviving |c| ≤ 4 pairs at m = 3.
2. **Level 4 needs a new mechanism.** At m = 4 S1 recursions exist (§3.4: 80 single-letter side-B pairs over the six orbits, including both L3 witnesses), but their frames are not small 2-groups (2-quotients of order 2^72–2^161 by class 10–12; L20_5's frame maps onto D_∞). Routes: (a) for the S1 pairs, M₄ is cyclic iff y_N = 1 in some finitely presented truncation T_N of the frame Γ″₄ (Proposition S1); T_N is (apparently) infinite, so coset enumeration over the trivial subgroup cannot succeed, but rewriting (Knuth–Bendix / KBMAG — not installed here) or a coset enumeration of ⟨y_N⟩ in T_N (index 1 is not needed: y_N = 1 iff the enumeration of the trivial subgroup's cosets *inside* ⟨y_N⟩ collapses) could decide it; (b) look for an obstruction to these witnesses instead: M₄ of the L3 witnesses has no PGL(2, K) image for any field K and no permutation image of degree ≤ 8, so search for images in PSL(3, q), PSU(3, q), A_n (n ≥ 9) with c of order 4. Such an image kills a witness, not a level; but M₄ is where an infinite non-soluble image (question 4) is most likely to show up.
3. **Single-witness closures of many levels.** The PGL(2) variety test is a fast filter beyond exhaustive screens: it killed the L22_2 level-3 witness at m = 4, 5, 6 (PGL(2,7), PSL(2,41), PSL(2,181²)) and the L22_5 witness at m = 6 (PSL(2,47²)), all invisible to the S_n (n ≤ 7) and PSL(2, p ≤ 23) screens. The L22_5 witness survives everything run so far at m = 4, 5 — finish its variety computation (positive characteristic, ε = −1) and run large enumerations. Proposition U says a single witness can close *all* levels only if ⟨x, y | Wc⟩ is not residually finite with c in its finite residual (Baumslag–Solitar-type behaviour, cf. Round 28 Lemma B″), so a uniform closure needs a search for such relators among side-B witnesses.
