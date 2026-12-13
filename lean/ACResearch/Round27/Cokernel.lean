import ACResearch.Round26.QnUniform
import ACResearch.Round27.CokernelCert

set_option maxRecDepth 100000

/-!
# Round 27 (cokernel track): an obstructing quotient for AK(3) has abelianization `ℤ²`

The idea:
* **Modulus lemma.** In a group with `t⁻¹aᵖt = a^q`, each element `g` given by a word in `a`, `t`
  of `t`-exponent `k` satisfies `g⁻¹ a^{Pj} g = a^{Qj}` for all `j`, for some positive `P`, `Q`
  with `Q = P (q/p)^k` (`HasMod`, `hasMod_word`). If `p ≠ q`, `k ≠ 0` and `gⁿ = 1`, then `a`
  has finite order (`torsion_of_hasMod`).
* AK(3) has two BS(3,4) coordinates:
  - `C' = c³x⁻¹y²` (Round 26; stable letter `y`, `x = y²c³`, so the `t`-exponent of `w` is
    `2e_x + e_y`);
  - `r₂ = x⁻¹y³xy⁻⁴` from Myasnikov's form `M₃ = (r₂, x⁻¹y⁻¹x²y⁻¹)` (stable letter `x`, base
    `y`, so the `t`-exponent is `e_x`; certificate in `CokernelCert`).
* So if `φ(w)` has finite order and `w` has nonzero exponent-sum vector, one of the two cokernels
  has a torsion base element. It is then metabelian (Round 26 lemma), and TH05 Theorem 1⁺ applies.

Main results:
* `theoremV`: if `φ : F₂ ↠ Q`, `ev w ≠ 0` and `φ(w)ⁿ = 1` (`n > 0`), then
  `φ(AK(3)) ~AC φ(x, y)`.
* `ker_le_commutator_of_obstructs`: if `φ` obstructs AK(3), then `ker φ ≤ [F₂, F₂]`.
* `ak3_acTrivial_tower`: AK(3) is AC-trivial in `⟨x, y | Rᵐ⟩` whenever `ev R ≠ 0`, `m ≥ 1`.
  Instances: `R = b = xyxy⁻¹x⁻¹y⁻¹`, `R = y⁻¹x³yx⁻⁴`, `R = x³y⁻⁴` (the three open towers of
  Round 26).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round27.Cokernel

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open scoped commutatorElement

/-! ## 1. The modulus lemma -/

section Modulus

variable {H : Type*} [Group H]

/-- `g` has a modulus `(P, Q)` with respect to `a`, and `Q = P (q/p)^k`. -/
def HasMod (a : H) (p q : ℕ) (g : H) (k : ℤ) : Prop :=
  ∃ P Q : ℕ, 0 < P ∧ 0 < Q ∧ (∀ j : ℤ, g⁻¹ * a ^ ((P : ℤ) * j) * g = a ^ ((Q : ℤ) * j)) ∧
    (Q : ℚ) = P * ((q : ℚ) / p) ^ k

theorem HasMod.congr {a g : H} {p q : ℕ} {k k' : ℤ} (h : HasMod a p q g k) (e : k = k') :
    HasMod a p q g k' := e ▸ h

theorem HasMod.one (a : H) (p q : ℕ) : HasMod a p q 1 0 :=
  ⟨1, 1, one_pos, one_pos, fun j => by simp, by simp⟩

theorem HasMod.self (a : H) (p q : ℕ) : HasMod a p q a 0 := by
  refine ⟨1, 1, one_pos, one_pos, fun j => ?_, by simp⟩
  rw [Nat.cast_one, one_mul]
  group

theorem HasMod.stable {a t : H} {p q : ℕ} (hp : 0 < p) (hq : 0 < q)
    (hbs : t⁻¹ * a ^ p * t = a ^ q) : HasMod a p q t 1 := by
  refine ⟨p, q, hp, hq, fun j => ?_, ?_⟩
  · rw [zpow_mul, zpow_mul, zpow_natCast, zpow_natCast, ← conj_inv_zpow, hbs]
  · have : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne'
    rw [zpow_one, mul_div_assoc', mul_div_cancel_left₀ _ this]

theorem HasMod.mul {a : H} {p q : ℕ} (hne : ((q : ℚ) / p) ≠ 0) {g h : H} {k l : ℤ}
    (hg : HasMod a p q g k) (hh : HasMod a p q h l) : HasMod a p q (g * h) (k + l) := by
  obtain ⟨P₁, Q₁, hP₁, hQ₁, h₁, r₁⟩ := hg
  obtain ⟨P₂, Q₂, hP₂, hQ₂, h₂, r₂⟩ := hh
  refine ⟨P₁ * P₂, Q₁ * Q₂, Nat.mul_pos hP₁ hP₂, Nat.mul_pos hQ₁ hQ₂, fun j => ?_, ?_⟩
  · have e1 := h₁ ((P₂ : ℤ) * j)
    have e2 := h₂ ((Q₁ : ℤ) * j)
    calc (g * h)⁻¹ * a ^ (((P₁ * P₂ : ℕ) : ℤ) * j) * (g * h)
        = h⁻¹ * (g⁻¹ * a ^ ((P₁ : ℤ) * ((P₂ : ℤ) * j)) * g) * h := by
          rw [show (((P₁ * P₂ : ℕ) : ℤ) * j) = (P₁ : ℤ) * ((P₂ : ℤ) * j) by push_cast; ring]
          group
      _ = h⁻¹ * a ^ ((P₂ : ℤ) * ((Q₁ : ℤ) * j)) * h := by
          rw [e1, show (Q₁ : ℤ) * ((P₂ : ℤ) * j) = (P₂ : ℤ) * ((Q₁ : ℤ) * j) by ring]
      _ = a ^ (((Q₁ * Q₂ : ℕ) : ℤ) * j) := by
          rw [e2, show (((Q₁ * Q₂ : ℕ) : ℤ) * j) = (Q₂ : ℤ) * ((Q₁ : ℤ) * j) by push_cast; ring]
  · push_cast
    rw [r₁, r₂, zpow_add₀ hne]
    ring

theorem HasMod.inv {a : H} {p q : ℕ} (hne : ((q : ℚ) / p) ≠ 0) {g : H} {k : ℤ}
    (hg : HasMod a p q g k) : HasMod a p q g⁻¹ (-k) := by
  obtain ⟨P, Q, hP, hQ, h, r⟩ := hg
  refine ⟨Q, P, hQ, hP, fun j => ?_, ?_⟩
  · have e := h j
    calc g⁻¹⁻¹ * a ^ ((Q : ℤ) * j) * g⁻¹ = g * (g⁻¹ * a ^ ((P : ℤ) * j) * g) * g⁻¹ := by
          rw [e, inv_inv]
      _ = a ^ ((P : ℤ) * j) := by group
  · rw [zpow_neg, r, mul_assoc, mul_inv_cancel₀ (zpow_ne_zero k hne), mul_one]

theorem HasMod.pow {a : H} {p q : ℕ} (hne : ((q : ℚ) / p) ≠ 0) {g : H} {k : ℤ}
    (hg : HasMod a p q g k) : ∀ n : ℕ, HasMod a p q (g ^ n) (n * k)
  | 0 => by simpa using HasMod.one a p q
  | n + 1 => by
      rw [pow_succ]
      exact ((HasMod.pow hne hg n).mul hne hg).congr (by push_cast; ring)

/-- **Modulus lemma, torsion form.** If `p ≠ q`, `g` has a modulus of nonzero exponent `k`, and
`gⁿ = 1` with `n > 0`, then `a` has finite order. -/
theorem torsion_of_hasMod {a g : H} {p q : ℕ} (hp : 0 < p) (hq : 0 < q) (hpq : p ≠ q) {k : ℤ}
    (hk : k ≠ 0) (hg : HasMod a p q g k) {n : ℕ} (hn : 0 < n) (hgn : g ^ n = 1) :
    ∃ m : ℕ, 0 < m ∧ a ^ m = 1 := by
  have hp0 : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne'
  have hq0 : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne'
  have hne : ((q : ℚ) / p) ≠ 0 := div_ne_zero hq0 hp0
  have hpos : (0 : ℚ) < (q : ℚ) / p := div_pos (by exact_mod_cast hq) (by exact_mod_cast hp)
  have hne1 : ((q : ℚ) / p) ≠ 1 := by
    intro h
    rw [div_eq_one_iff_eq hp0] at h
    exact hpq (by exact_mod_cast h.symm)
  obtain ⟨P, Q, hP, hQ, h, r⟩ := hg.pow hne n
  have hPQ : P ≠ Q := by
    intro hPQ
    subst hPQ
    have hP0 : (P : ℚ) ≠ 0 := by exact_mod_cast hP.ne'
    have h1 : ((q : ℚ) / p) ^ ((n : ℤ) * k) = 1 :=
      mul_left_cancel₀ hP0 (r.symm.trans (mul_one _).symm)
    have h2 : (n : ℤ) * k = 0 :=
      zpow_right_injective₀ hpos hne1 (h1.trans (zpow_zero _).symm)
    exact mul_ne_zero (by exact_mod_cast hn.ne') hk h2
  have e := h 1
  rw [hgn, inv_one, one_mul, mul_one, mul_one, mul_one, zpow_natCast, zpow_natCast] at e
  rcases lt_or_gt_of_ne hPQ with hlt | hlt
  · refine ⟨Q - P, Nat.sub_pos_of_lt hlt, ?_⟩
    have h3 : a ^ Q = a ^ P * a ^ (Q - P) := by rw [← pow_add, Nat.add_sub_cancel' hlt.le]
    calc a ^ (Q - P) = (a ^ P)⁻¹ * (a ^ P * a ^ (Q - P)) := by group
      _ = 1 := by rw [← h3, e]; group
  · refine ⟨P - Q, Nat.sub_pos_of_lt hlt, ?_⟩
    have h3 : a ^ P = a ^ Q * a ^ (P - Q) := by rw [← pow_add, Nat.add_sub_cancel' hlt.le]
    calc a ^ (P - Q) = (a ^ Q)⁻¹ * (a ^ Q * a ^ (P - Q)) := by group
      _ = 1 := by rw [← h3, e]; group

/-- **Modulus lemma, word form.** If `ρ(x)` and `ρ(y)` have moduli of exponents `c₀`, `c₁`, then
`ρ(w)` has a modulus of exponent `c₀ e_x(w) + c₁ e_y(w)`. -/
theorem hasMod_word {a : H} {p q : ℕ} (hne : ((q : ℚ) / p) ≠ 0) (ρ : F2 →* H) (c₀ c₁ : ℤ)
    (h0 : HasMod a p q (ρ X) c₀) (h1 : HasMod a p q (ρ Y) c₁) (w : F2) :
    HasMod a p q (ρ w) (c₀ * (ev w).1 + c₁ * (ev w).2) := by
  induction w using FreeGroup.induction_on with
  | one =>
    rw [map_one]
    exact (HasMod.one a p q).congr (by simp [ev])
  | of i =>
    fin_cases i
    · show HasMod a p q (ρ X) (c₀ * (ev X).1 + c₁ * (ev X).2)
      rw [ev_X]
      exact h0.congr (by ring)
    · show HasMod a p q (ρ Y) (c₀ * (ev Y).1 + c₁ * (ev Y).2)
      rw [ev_Y]
      exact h1.congr (by ring)
  | inv_of i ih =>
    rw [map_inv, ev_inv]
    exact (ih.inv hne).congr (by simp only [Prod.fst_neg, Prod.snd_neg]; ring)
  | mul u v ihu ihv =>
    rw [map_mul, ev_mul]
    exact (ihu.mul hne ihv).congr (by simp only [Prod.fst_add, Prod.snd_add]; ring)

end Modulus

/-! ## 2. BS(3,4) with generators `a`, `t` -/

section BS

variable {G : Type*} [Group G]

/-- The Round 26 metabelian lemma, for a quotient of `BS(3,4)` generated by `t` and `a`. -/
theorem metabelian_of_bs34' {a t : G} (hgen : Subgroup.closure {t, a} = ⊤)
    (hbs : t⁻¹ * a ^ 3 * t = a ^ 4) {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) :
    ∀ g ∈ commutator G, ∀ h ∈ commutator G, g * h = h * g := by
  obtain ⟨m, -, -, h3, ham⟩ := bs34_descent hbs n hn ha
  have c3 : Nat.Coprime 3 m := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 h3
  have hamz : ∀ j : ℤ, (a ^ m) ^ j = 1 := fun j => by rw [ham, one_zpow]
  have ha3 : a = (a ^ 3) ^ (Nat.gcdA 3 m) := by
    have b3 := Nat.gcd_eq_gcd_ab 3 m
    rw [c3] at b3
    calc a = a ^ ((1 : ℕ) : ℤ) := by simp
      _ = a ^ ((3 : ℕ) * Nat.gcdA 3 m + (m : ℤ) * Nat.gcdB 3 m) := by rw [b3]
      _ = (a ^ 3) ^ (Nat.gcdA 3 m) * (a ^ m) ^ (Nat.gcdB 3 m) := by
        rw [zpow_add, zpow_mul, zpow_mul, zpow_natCast, zpow_natCast]
      _ = (a ^ 3) ^ (Nat.gcdA 3 m) := by rw [hamz, mul_one]
  -- `{t²a³, t}` also generates
  have hgen' : Subgroup.closure {t ^ 2 * a ^ 3, t} = ⊤ := by
    set K := Subgroup.closure ({t ^ 2 * a ^ 3, t} : Set G)
    have ht : t ∈ K := Subgroup.subset_closure (by simp)
    have hu : t ^ 2 * a ^ 3 ∈ K := Subgroup.subset_closure (by simp)
    have h3 : a ^ 3 ∈ K := by
      have : a ^ 3 = (t ^ 2)⁻¹ * (t ^ 2 * a ^ 3) := by group
      rw [this]
      exact Subgroup.mul_mem _ (Subgroup.inv_mem _ (Subgroup.pow_mem _ ht 2)) hu
    have haK : a ∈ K := by
      rw [ha3]
      exact Subgroup.zpow_mem _ h3 _
    rw [eq_top_iff, ← hgen, Subgroup.closure_le]
    rintro _ (rfl | rfl)
    · exact ht
    · exact haK
  exact metabelian_of_bs34 hgen' rfl hbs hn ha

end BS

/-! ## 3. Words -/

section Words

open ACResearch.Round26.QnUniformCert ACResearch.Round27.CokernelCert

theorem mk_r2 : FreeGroup.mk wR2 = X⁻¹ * Y ^ 3 * X * Y⁻¹ ^ 4 := by decide
theorem mk_s2 : FreeGroup.mk wS2 = X⁻¹ * Y⁻¹ * X * X * Y⁻¹ := by decide
theorem mk_p2 : FreeGroup.mk (pq2 0) = Y⁻¹ := by decide
theorem mk_q2 : FreeGroup.mk (pq2 1) = X * Y⁻¹ * Y⁻¹ := by decide

end Words

/-! ## 4. The second coordinate `M₃` -/

section M3

open ACResearch.Round26.QnUniformCert ACResearch.Round27.CokernelCert

/-- **Theorem U for the coordinate `M₃`.** Let `φ : F₂ ↠ Q`. If the image of `y` in
`Q/⟨⟨φ(x⁻¹y³xy⁻⁴)⟩⟩` has finite order, then `φ(AK(3)) ~AC φ(x, y)`. -/
theorem not_obstructs_M3_of_cokernel_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n)
    (htor : (QuotientGroup.mk' (Subgroup.normalClosure {φ (FreeGroup.mk wR2)})) (φ Y) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk wR2) with hs
  set t := φ (FreeGroup.mk wS2) with ht
  set p := φ (FreeGroup.mk (pq2 0)) with hp
  set q := φ (FreeGroup.mk (pq2 1)) with hq
  have h1 : ACEquiv (φ ∘ Cert.decode ak3) ![s, t] := by
    have := acEquiv_m3.map φ
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := acEquiv_pq2.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · -- `(p, q)` generates `Q`
      have hXY := closure_image_XY φ hφ
      have hp' : p = (φ Y)⁻¹ := by rw [hp, mk_p2, map_inv]
      have hq' : q = φ X * (φ Y)⁻¹ * (φ Y)⁻¹ := by rw [hq, mk_q2, map_mul, map_mul, map_inv]
      rw [eq_top_iff, ← hXY, Subgroup.closure_le]
      have hpm : p ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      have hqm : q ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      rintro _ (rfl | rfl)
      · have : φ X = q * p⁻¹ * p⁻¹ := by rw [hp', hq']; group
        rw [this]
        exact Subgroup.mul_mem _ (Subgroup.mul_mem _ hqm (Subgroup.inv_mem _ hpm))
          (Subgroup.inv_mem _ hpm)
      · have : φ Y = p⁻¹ := by rw [hp']; group
        rw [this]
        exact Subgroup.inv_mem _ hpm
    · -- `s ≡ p` modulo `[Q,Q]`
      have e : (FreeGroup.mk wR2)⁻¹ * FreeGroup.mk (pq2 0) =
          Y ^ 4 * ⁅X⁻¹, Y⁻¹ ^ 3⁆ * (Y ^ 4)⁻¹ := by
        rw [mk_r2, mk_p2, commutatorElement_def]; group
      have hmem : (FreeGroup.mk wR2)⁻¹ * FreeGroup.mk (pq2 0) ∈ commutator F2 := by
        rw [e]
        exact Subgroup.Normal.conj_mem _ (mem_commutator_of _ _) _
      have := map_mem_commutator φ hmem
      rwa [map_mul, map_inv] at this
    · -- `t ≡ q` modulo `[Q,Q]`
      have e : (FreeGroup.mk wS2)⁻¹ * FreeGroup.mk (pq2 1) =
          Y * ⁅X⁻¹ * X⁻¹, Y⁆ * Y⁻¹ := by
        decide
      have hmem : (FreeGroup.mk wS2)⁻¹ * FreeGroup.mk (pq2 1) ∈ commutator F2 := by
        rw [e]
        exact Subgroup.Normal.conj_mem _ (mem_commutator_of _ _) _
      have := map_mem_commutator φ hmem
      rwa [map_mul, map_inv] at this
    · -- `(s, t)` normally generates `Q`
      have hF := acEquiv_m3.normalClosure_eq
      rw [ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · -- the cokernel `Q/⟨⟨s⟩⟩` is metabelian
      set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ := (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk wR2) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      have hgen : Subgroup.closure ({ρ X, ρ Y} : Set (Q ⧸ S)) = ⊤ := closure_image_XY ρ hρs
      have hrel : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4 = 1 := by
        rw [mk_r2, map_mul, map_mul, map_mul, map_inv, map_pow, map_pow, map_inv] at hs1
        exact hs1
      have hbs : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X = (ρ Y) ^ 4 := by
        calc (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X
            = ((ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4) * (ρ Y) ^ 4 := by group
          _ = (ρ Y) ^ 4 := by rw [hrel]; group
      exact metabelian_of_bs34' hgen hbs hn htor
  exact h1.trans (h2.trans h3)

end M3

/-! ## 5. Theorem V -/

section TheoremV

open ACResearch.Round26.QnUniformCert ACResearch.Round27.CokernelCert

theorem q_div_p_ne_zero : ((4 : ℕ) : ℚ) / (3 : ℕ) ≠ 0 := by norm_num

/-- **Case `e_x ≠ 0`** (coordinate `M₃`). -/
theorem theoremV_caseB {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ) (w : F2)
    (hw : (ev w).1 ≠ 0) {n : ℕ} (hn : 0 < n) (hwn : φ w ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk wR2) with hs
  set S := Subgroup.normalClosure ({s} : Set Q)
  set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk wR2) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hrel : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4 = 1 := by
    rw [mk_r2, map_mul, map_mul, map_mul, map_inv, map_pow, map_pow, map_inv] at hs1
    exact hs1
  have hbs : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X = (ρ Y) ^ 4 := by
    calc (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X
        = ((ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4) * (ρ Y) ^ 4 := by group
      _ = (ρ Y) ^ 4 := by rw [hrel]; group
  have hX : HasMod (ρ Y) 3 4 (ρ X) 1 := HasMod.stable (by norm_num) (by norm_num) hbs
  have hY : HasMod (ρ Y) 3 4 (ρ Y) 0 := HasMod.self _ _ _
  have hW := hasMod_word q_div_p_ne_zero ρ 1 0 hX hY w
  have hk : (1 : ℤ) * (ev w).1 + 0 * (ev w).2 ≠ 0 := by simpa using hw
  have hρn : ρ w ^ n = 1 := by
    rw [hρ, MonoidHom.comp_apply, ← map_pow, hwn, map_one]
  obtain ⟨m, hm, ham⟩ := torsion_of_hasMod (by norm_num) (by norm_num) (by norm_num) hk hW hn hρn
  exact not_obstructs_M3_of_cokernel_torsion φ hφ hm ham

/-- **Case `2e_x + e_y ≠ 0`** (coordinate `C'`). -/
theorem theoremV_caseA {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ) (w : F2)
    (hw : 2 * (ev w).1 + (ev w).2 ≠ 0) {n : ℕ} (hn : 0 < n) (hwn : φ w ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk wC) with hs
  set S := Subgroup.normalClosure ({s} : Set Q)
  set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk wC) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  set a := ρ cF with ha
  set u := ρ X with hu
  set v := ρ Y with hv
  have hrel : a ^ 3 * u⁻¹ * v ^ 2 = 1 := by
    rw [mk_wC, map_mul, map_mul, map_pow, map_inv, map_pow] at hs1
    exact hs1
  have hu2 : u = v ^ 2 * a ^ 3 := by
    calc u = v ^ 2 * (a ^ 3 * u⁻¹ * v ^ 2)⁻¹ * a ^ 3 := by group
      _ = v ^ 2 * a ^ 3 := by rw [hrel]; group
  have hc : a = u⁻¹ * v⁻¹ * u * v := by
    rw [ha, hu, hv, map_mul, map_mul, map_mul, map_inv, map_inv]
  have hbs : v⁻¹ * a ^ 3 * v = a ^ 4 := by
    rw [hu2] at hc
    calc v⁻¹ * a ^ 3 * v = a ^ 3 * ((v ^ 2 * a ^ 3)⁻¹ * v⁻¹ * (v ^ 2 * a ^ 3) * v) := by group
      _ = a ^ 3 * a := by rw [← hc]
      _ = a ^ 4 := by group
  have hV : HasMod a 3 4 v 1 := HasMod.stable (by norm_num) (by norm_num) hbs
  have hA : HasMod a 3 4 a 0 := HasMod.self _ _ _
  have hU : HasMod a 3 4 u 2 := by
    rw [hu2]
    exact ((hV.pow q_div_p_ne_zero 2).mul q_div_p_ne_zero (hA.pow q_div_p_ne_zero 3)).congr
      (by norm_num)
  have hW := hasMod_word q_div_p_ne_zero ρ 2 1 hU hV w
  have hk : (2 : ℤ) * (ev w).1 + 1 * (ev w).2 ≠ 0 := by simpa using hw
  have hρn : ρ w ^ n = 1 := by
    rw [hρ, MonoidHom.comp_apply, ← map_pow, hwn, map_one]
  obtain ⟨m, hm, ham⟩ := torsion_of_hasMod (by norm_num) (by norm_num) (by norm_num) hk hW hn hρn
  apply not_obstructs_of_cokernel_torsion φ hφ hm
  -- `[x,y]` is conjugate to `c`
  have e : ⁅X, Y⁆ = (X * Y) * cF * (X * Y)⁻¹ := by
    rw [cF_eq]; group
  show ρ ⁅X, Y⁆ ^ m = 1
  rw [e, map_mul, map_mul, map_inv, ← ha, conj_pow, ham]
  group

/-- **Theorem V.** Let `φ : F₂ ↠ Q` be surjective. If `w ∈ F₂` has nonzero exponent-sum vector and
`φ(w)` has finite order, then `φ(AK(3))` is AC-equivalent in `Q` to `φ(x, y)`. -/
theorem theoremV {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ) (w : F2)
    (hw : ev w ≠ 0) {n : ℕ} (hn : 0 < n) (hwn : φ w ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  by_cases h1 : (ev w).1 = 0
  · apply theoremV_caseA φ hφ w _ hn hwn
    have h2 : (ev w).2 ≠ 0 := by
      intro h2
      exact hw (Prod.ext h1 h2)
    rw [h1]
    simpa using h2
  · exact theoremV_caseB φ hφ w h1 hn hwn

theorem not_obstructs_of_torsion {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (w : F2) (hw : ev w ≠ 0) {n : ℕ} (hn : 0 < n) (hwn : φ w ^ n = 1) :
    ¬ ObstructsTriviality φ (Cert.decode ak3) := by
  intro h
  exact h (theoremV φ hφ w hw hn hwn)

/-- **Corollary V1.** If a surjection `φ : F₂ ↠ Q` obstructs AK(3), then `ker φ ≤ [F₂, F₂]`, i.e.
`φ` induces an isomorphism of abelianizations. -/
theorem ker_le_commutator_of_obstructs {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (h : ObstructsTriviality φ (Cert.decode ak3)) : φ.ker ≤ commutator F2 := by
  intro w hw
  by_cases hev : ev w = 0
  · have h0 : ev w = ev (1 : F2) := by rw [hev]; simp [ev]
    have := mem_commutator_of_ev_eq h0
    simpa using this
  · exact absurd (theoremV φ hφ w hev one_pos (by rw [pow_one]; exact hw)) h

/-! ### Towers -/

/-- The normal closure of `Rᵐ`. -/
def NR (R : F2) (m : ℕ) : Subgroup F2 := Subgroup.normalClosure {R ^ m}

instance (R : F2) (m : ℕ) : (NR R m).Normal := Subgroup.normalClosure_normal

/-- The projection `F₂ → ⟨x, y | Rᵐ⟩`. -/
def πR (R : F2) (m : ℕ) : F2 →* F2 ⧸ NR R m := QuotientGroup.mk' (NR R m)

/-- **Corollary V2.** For every `R` with nonzero exponent-sum vector and every `m ≥ 1`, AK(3) is
AC-trivial in `⟨x, y | Rᵐ⟩`. -/
theorem ak3_acTrivial_tower (R : F2) (hR : ev R ≠ 0) (m : ℕ) (hm : 0 < m) :
    ACEquiv (πR R m ∘ Cert.decode ak3) (πR R m ∘ basis 2) := by
  apply theoremV (πR R m) (QuotientGroup.mk'_surjective _) R hR hm
  rw [← map_pow, πR, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
  exact Subgroup.subset_normalClosure rfl

/-- `b = xyxy⁻¹x⁻¹y⁻¹`. -/
abbrev bF : F2 := X * Y * X * Y⁻¹ * X⁻¹ * Y⁻¹
/-- `c = y⁻¹x³yx⁻⁴`. -/
abbrev cRF : F2 := Y⁻¹ * X ^ 3 * Y * X⁻¹ ^ 4
/-- `a = x³y⁻⁴`. -/
abbrev aF : F2 := X ^ 3 * Y⁻¹ ^ 4

theorem ev_bF : ev bF = (1, -1) := by
  simp only [bF, ev_mul, ev_inv, ev_X, ev_Y]; decide
theorem ev_cRF : ev cRF = (-1, 0) := by
  simp only [cRF, ev_mul, ev_inv, ev_X, ev_Y, ← zpow_natCast, ev_zpow]; decide
theorem ev_aF : ev aF = (3, -4) := by
  simp only [aF, ev_mul, ev_inv, ev_X, ev_Y, ← zpow_natCast, ev_zpow]; decide

/-- AK(3) is AC-trivial in `⟨x, y | bᵐ⟩` for every `m ≥ 1`. -/
theorem ak3_acTrivial_b (m : ℕ) (hm : 0 < m) :
    ACEquiv (πR bF m ∘ Cert.decode ak3) (πR bF m ∘ basis 2) :=
  ak3_acTrivial_tower bF (by rw [ev_bF]; decide) m hm

/-- AK(3) is AC-trivial in `⟨x, y | (y⁻¹x³yx⁻⁴)ᵐ⟩` for every `m ≥ 1`. -/
theorem ak3_acTrivial_c (m : ℕ) (hm : 0 < m) :
    ACEquiv (πR cRF m ∘ Cert.decode ak3) (πR cRF m ∘ basis 2) :=
  ak3_acTrivial_tower cRF (by rw [ev_cRF]; decide) m hm

/-- AK(3) is AC-trivial in `⟨x, y | (x³y⁻⁴)ᵐ⟩` for every `m ≥ 1`. -/
theorem ak3_acTrivial_a (m : ℕ) (hm : 0 < m) :
    ACEquiv (πR aF m ∘ Cert.decode ak3) (πR aF m ∘ basis 2) :=
  ak3_acTrivial_tower aF (by rw [ev_aF]; decide) m hm

/-! ### An instance of Theorem W: the tower `⟨x, y | [x, y³]ᵐ⟩` -/

/-- `[x, y³] = x⁻¹y⁻³xy³` (convention `[a,b] = a⁻¹b⁻¹ab`); it lies in `[F₂, F₂]`. -/
abbrev dF : F2 := X⁻¹ * Y⁻¹ ^ 3 * X * Y ^ 3

/-- **Theorem W (instance).** Modulo `r₂ = x⁻¹y³xy⁻⁴` one has `[x, y³] = y⁻¹`, an elliptic
element. So if `φ([x, y³])` has finite order, `φ` does not obstruct AK(3). -/
theorem not_obstructs_of_dF_torsion {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    {n : ℕ} (hn : 0 < n) (hwn : φ dF ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  apply not_obstructs_M3_of_cokernel_torsion φ hφ hn
  set s := φ (FreeGroup.mk wR2) with hs
  set S := Subgroup.normalClosure ({s} : Set Q)
  set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk wR2) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hrel : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4 = 1 := by
    rw [mk_r2, map_mul, map_mul, map_mul, map_inv, map_pow, map_pow, map_inv] at hs1
    exact hs1
  have hbs : (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X = (ρ Y) ^ 4 := by
    calc (ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X
        = ((ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X * (ρ Y)⁻¹ ^ 4) * (ρ Y) ^ 4 := by group
      _ = (ρ Y) ^ 4 := by rw [hrel]; group
  have key : ρ dF = (ρ Y)⁻¹ := by
    calc ρ dF = ((ρ X)⁻¹ * (ρ Y) ^ 3 * ρ X)⁻¹ * (ρ Y) ^ 3 := by
          simp only [dF, map_mul, map_inv, map_pow]; group
      _ = (ρ Y)⁻¹ := by rw [hbs]; group
  have h1 : ρ dF ^ n = 1 := by rw [hρ, MonoidHom.comp_apply, ← map_pow, hwn, map_one]
  rw [key, inv_pow, inv_eq_one] at h1
  exact h1

/-- AK(3) is AC-trivial in `⟨x, y | [x, y³]ᵐ⟩` for every `m ≥ 1` (here `ev [x, y³] = 0`, so
Theorem V does not apply). -/
theorem ak3_acTrivial_dF (m : ℕ) (hm : 0 < m) :
    ACEquiv (πR dF m ∘ Cert.decode ak3) (πR dF m ∘ basis 2) := by
  apply not_obstructs_of_dF_torsion (πR dF m) (QuotientGroup.mk'_surjective _) hm
  rw [← map_pow, πR, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
  exact Subgroup.subset_normalClosure rfl

end TheoremV

end ACResearch.Round27.Cokernel

#print axioms ACResearch.Round27.Cokernel.torsion_of_hasMod
#print axioms ACResearch.Round27.Cokernel.not_obstructs_M3_of_cokernel_torsion
#print axioms ACResearch.Round27.Cokernel.theoremV
#print axioms ACResearch.Round27.Cokernel.ker_le_commutator_of_obstructs
#print axioms ACResearch.Round27.Cokernel.ak3_acTrivial_b
#print axioms ACResearch.Round27.Cokernel.ak3_acTrivial_c
#print axioms ACResearch.Round27.Cokernel.ak3_acTrivial_a
#print axioms ACResearch.Round27.Cokernel.ak3_acTrivial_dF
