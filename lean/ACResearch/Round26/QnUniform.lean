import ACResearch.Round24.LeanNoGo
import ACResearch.Round26.QnUniformCert
import Mathlib.GroupTheory.FreeGroup.Reduce
import Mathlib.Data.Int.GCD
import Mathlib.Data.Nat.Prime.Basic

/-!
# Round 26 (qn track): AK(3) is AC-trivial in every `Qₙ = ⟨x, y | [x,y]ⁿ⟩`, `n ≥ 1`

The idea in one paragraph:
* `QnUniformCert.acEquiv` (a free-group certificate taken from the Q₁₀ search path) shows that
  in `F₂`, AK(3) is AC-equivalent to `(C', A)`, where `C' = c³x⁻¹y²`, `c = x⁻¹y⁻¹xy`, and
  `A = x⁻²yxy⁻¹xy⁻¹`.
* Modulo `C'` we have `x = y²c³`, and then `c = [x,y]` turns into `y⁻¹c³y = c⁴`. So
  `F₂/⟨⟨C'⟩⟩ ≅ BS(3,4)`, with the base generator equal to `c`, which is conjugate to `[x,y]`.
* If `cⁿ = 1` (`n > 0`) in a quotient of `BS(3,4)`, then `cᵐ = 1` for some `m > 0` prime to 6
  (`bs34_descent`). Then `⟨c⟩` is normal and has cyclic quotient, so the quotient is metabelian
  (`metabelian_of_bs34`).
* The Round 24 theorem `pair_metabelian_cokernel` (TH05 Theorem 1⁺) finishes the proof.

Main results:
* `not_obstructs_of_cokernel_torsion`: let `φ : F₂ ↠ Q` be a surjection such that the image of
  `[x,y]` in `Q/⟨⟨φ C'⟩⟩` has finite order. Then `φ(AK(3)) ~ φ(x,y)`.
* `not_obstructs_of_commutator_torsion`: the same conclusion when `φ([x,y])` has finite order
  in `Q`.
* `ak3_acTrivial_Qn`, `ak3_not_obstructed_Qn`: for every `n ≥ 1`, AK(3) is AC-trivial in
  `Qₙ = F₂/⟨⟨[x,y]ⁿ⟩⟩`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round26.QnUniform

open Function ACResearch.Round24
open scoped commutatorElement

/-! ## 1. Abstract group theory -/

section Abstract

variable {G : Type*} [Group G]

theorem conj_inv_pow (t b : G) (k : ℕ) : (t⁻¹ * b * t) ^ k = t⁻¹ * b ^ k * t := by
  simpa using (conj_pow (a := t⁻¹) (b := b) (i := k))

theorem conj_inv_zpow (t b : G) (k : ℤ) : (t⁻¹ * b * t) ^ k = t⁻¹ * b ^ k * t := by
  simpa using (conj_zpow (a := t⁻¹) (b := b) (i := k))

/-- In any group, `a³ = b⁴` and `aba = bab` force `a = b = 1`. This is the classical proof that
the AK(3) presentation defines the trivial group. -/
theorem ak3_relations_trivial {a b : G} (h1 : a ^ 3 = b ^ 4) (h2 : a * b * a = b * a * b) :
    a = 1 ∧ b = 1 := by
  obtain ⟨D, hD⟩ : ∃ D, D = a * b * a := ⟨_, rfl⟩
  have hbD : b * D = D * a := by
    rw [hD]
    calc b * (a * b * a) = (b * a * b) * a := by group
      _ = (a * b * a) * a := by rw [h2]
  have haD : D * b = a * D := by
    rw [hD]
    calc (a * b * a) * b = a * (b * a * b) := by group
      _ = a * (a * b * a) := by rw [h2]
  have hb : b = D * a * D⁻¹ := by
    calc b = b * D * D⁻¹ := by group
      _ = D * a * D⁻¹ := by rw [hbD]
  have ha : a = D * b * D⁻¹ := by
    calc a = a * D * D⁻¹ := by group
      _ = D * b * D⁻¹ := by rw [haD]
  have e1 : a ^ 3 = D * b ^ 3 * D⁻¹ := by
    conv_lhs => rw [ha]
    exact conj_pow
  have e2 : b ^ 4 = D * a ^ 4 * D⁻¹ := by
    conv_lhs => rw [hb]
    exact conj_pow
  have h3 : b ^ 3 = a ^ 4 := by
    have : D * b ^ 3 * D⁻¹ = D * a ^ 4 * D⁻¹ := by rw [← e1, ← e2, h1]
    simpa using this
  have hb' : b = a⁻¹ := by
    have e3 : a ^ 3 = b * a ^ 4 := by rw [h1, ← h3]; group
    calc b = (b * a ^ 4) * a ^ (-4 : ℤ) := by group
      _ = a ^ 3 * a ^ (-4 : ℤ) := by rw [e3]
      _ = a⁻¹ := by group
  have h5 : a = a⁻¹ := by
    have := h2
    rw [hb'] at this
    simpa using this
  have h6 : a * a = 1 := by
    calc a * a = a * a⁻¹ := congrArg (a * ·) h5
      _ = 1 := mul_inv_cancel a
  have h7 : a ^ 7 = 1 := by
    calc a ^ 7 = a ^ 3 * a ^ 4 := by group
      _ = b ^ 4 * a ^ 4 := by rw [h1]
      _ = a⁻¹ ^ 4 * a ^ 4 := by rw [hb']
      _ = 1 := by group
  have ha1 : a = 1 := by
    calc a = a ^ 7 * (a * a)⁻¹ * (a * a)⁻¹ * (a * a)⁻¹ := by group
      _ = 1 := by rw [h7, h6]; group
  exact ⟨ha1, by rw [hb', ha1, inv_one]⟩

/-- The same, with the relators written as words. -/
theorem ak3_words_trivial {a b : G} (h0 : a * a * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹ = 1)
    (h1 : a * b * a * b⁻¹ * a⁻¹ * b⁻¹ = 1) : a = 1 ∧ b = 1 := by
  have p3 : a ^ 3 = a * a * a := by rw [pow_succ, pow_succ, pow_one]
  have p4 : b ^ 4 = b * b * b * b := by rw [pow_succ, pow_succ, pow_succ, pow_one]
  have e1 : a ^ 3 = b ^ 4 := by
    rw [p3, p4]
    calc a * a * a = (a * a * a * b⁻¹ * b⁻¹ * b⁻¹ * b⁻¹) * (b * b * b * b) := by group
      _ = b * b * b * b := by rw [h0]; group
  have e2 : a * b * a = b * a * b := by
    calc a * b * a = (a * b * a * b⁻¹ * a⁻¹ * b⁻¹) * (b * a * b) := by group
      _ = b * a * b := by rw [h1]; group
  exact ak3_relations_trivial e1 e2

/-- Descent in quotients of `BS(3,4)`: if `t⁻¹a³t = a⁴` and `aⁿ = 1` with `n > 0`, then
`aᵐ = 1` for some `m > 0` prime to `6`. -/
theorem bs34_descent {a t : G} (hbs : t⁻¹ * a ^ 3 * t = a ^ 4) :
    ∀ n : ℕ, 0 < n → a ^ n = 1 → ∃ m : ℕ, 0 < m ∧ ¬ 2 ∣ m ∧ ¬ 3 ∣ m ∧ a ^ m = 1 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn ha
    by_cases h3 : 3 ∣ n
    · obtain ⟨k, rfl⟩ := h3
      have hk : 0 < k := by omega
      have e1 : a ^ (4 * k) = 1 := by
        rw [pow_mul, ← hbs, conj_inv_pow, ← pow_mul, ha]; group
      have e2 : a ^ k = 1 := by
        have : a ^ k = (a ^ (3 * k))⁻¹ * a ^ (4 * k) := by group
        rw [this, ha, e1]; group
      exact ih k (by omega) hk e2
    · by_cases h2 : 2 ∣ n
      · obtain ⟨k, rfl⟩ := h2
        have hk : 0 < k := by omega
        have hbs' : t * a ^ 4 * t⁻¹ = a ^ 3 := by rw [← hbs]; group
        have e0 : a ^ (4 * k) = 1 := by
          rw [show 4 * k = 2 * k * 2 by ring, pow_mul, ha, one_pow]
        have e1 : a ^ (3 * k) = 1 := by
          rw [pow_mul, ← hbs', conj_pow, ← pow_mul, e0]; group
        have e2 : a ^ k = 1 := by
          have : a ^ k = a ^ (3 * k) * (a ^ (2 * k))⁻¹ := by group
          rw [this, ha, e1]; group
        exact ih k (by omega) hk e2
      · exact ⟨n, hn, h2, h3, ha⟩

/-- **Metabelian criterion.** Suppose `G` is generated by `u` and `t`, `u = t²a³`, `t⁻¹a³t = a⁴`
and `aⁿ = 1` with `n > 0`. Then `[G,G] ≤ ⟨a⟩`. In particular `G` is metabelian. -/
theorem commutator_le_zpowers_of_bs34 {a t u : G} (hgen : Subgroup.closure {u, t} = ⊤)
    (hu : u = t ^ 2 * a ^ 3) (hbs : t⁻¹ * a ^ 3 * t = a ^ 4) {n : ℕ} (hn : 0 < n)
    (ha : a ^ n = 1) : commutator G ≤ Subgroup.zpowers a := by
  obtain ⟨m, -, h2, h3, ham⟩ := bs34_descent hbs n hn ha
  have c3 : Nat.Coprime 3 m := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 h3
  have c4 : Nat.Coprime 4 m := by
    have c2 : Nat.Coprime 2 m := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 h2
    simpa using Nat.Coprime.pow_left 2 c2
  have hamz : ∀ j : ℤ, (a ^ m) ^ j = 1 := fun j => by rw [ham, one_zpow]
  -- Bezout: a is a power of a³ and a power of a⁴
  have ha3 : a = (a ^ 3) ^ (Nat.gcdA 3 m) := by
    have b3 := Nat.gcd_eq_gcd_ab 3 m
    rw [c3] at b3
    calc a = a ^ ((1 : ℕ) : ℤ) := by simp
      _ = a ^ ((3 : ℕ) * Nat.gcdA 3 m + (m : ℤ) * Nat.gcdB 3 m) := by rw [b3]
      _ = (a ^ 3) ^ (Nat.gcdA 3 m) * (a ^ m) ^ (Nat.gcdB 3 m) := by
        rw [zpow_add, zpow_mul, zpow_mul, zpow_natCast, zpow_natCast]
      _ = (a ^ 3) ^ (Nat.gcdA 3 m) := by rw [hamz, mul_one]
  have ha4 : a = (a ^ 4) ^ (Nat.gcdA 4 m) := by
    have b4 := Nat.gcd_eq_gcd_ab 4 m
    rw [c4] at b4
    calc a = a ^ ((1 : ℕ) : ℤ) := by simp
      _ = a ^ ((4 : ℕ) * Nat.gcdA 4 m + (m : ℤ) * Nat.gcdB 4 m) := by rw [b4]
      _ = (a ^ 4) ^ (Nat.gcdA 4 m) * (a ^ m) ^ (Nat.gcdB 4 m) := by
        rw [zpow_add, zpow_mul, zpow_mul, zpow_natCast, zpow_natCast]
      _ = (a ^ 4) ^ (Nat.gcdA 4 m) := by rw [hamz, mul_one]
  have hbs' : t * a ^ 4 * t⁻¹ = a ^ 3 := by rw [← hbs]; group
  have hc1 : t⁻¹ * a * t ∈ Subgroup.zpowers a := by
    have : t⁻¹ * a * t = (a ^ 4) ^ (Nat.gcdA 3 m) := by
      calc t⁻¹ * a * t = t⁻¹ * (a ^ 3) ^ (Nat.gcdA 3 m) * t := by rw [← ha3]
        _ = (t⁻¹ * a ^ 3 * t) ^ (Nat.gcdA 3 m) := by rw [conj_inv_zpow]
        _ = (a ^ 4) ^ (Nat.gcdA 3 m) := by rw [hbs]
    rw [this]
    exact Subgroup.zpow_mem _ (Subgroup.pow_mem _ (Subgroup.mem_zpowers a) 4) _
  have hc2 : t * a * t⁻¹ ∈ Subgroup.zpowers a := by
    have : t * a * t⁻¹ = (a ^ 3) ^ (Nat.gcdA 4 m) := by
      calc t * a * t⁻¹ = t * (a ^ 4) ^ (Nat.gcdA 4 m) * t⁻¹ := by rw [← ha4]
        _ = (t * a ^ 4 * t⁻¹) ^ (Nat.gcdA 4 m) := by rw [conj_zpow]
        _ = (a ^ 3) ^ (Nat.gcdA 4 m) := by rw [hbs']
    rw [this]
    exact Subgroup.zpow_mem _ (Subgroup.pow_mem _ (Subgroup.mem_zpowers a) 3) _
  -- ⟨a⟩ is normal
  have hnorm : (Subgroup.zpowers a).Normal := by
    rw [← Subgroup.normalizer_eq_top_iff]
    have ht : t ∈ Subgroup.normalizer (Subgroup.zpowers a : Set G) := by
      rw [Subgroup.mem_normalizer_iff]
      intro h
      constructor
      · intro hh
        obtain ⟨k, rfl⟩ := Subgroup.mem_zpowers_iff.1 hh
        rw [← conj_zpow]
        exact Subgroup.zpow_mem _ hc2 k
      · intro hh
        obtain ⟨k, hk⟩ := Subgroup.mem_zpowers_iff.1 hh
        have : h = t⁻¹ * a ^ k * t := by rw [hk]; group
        rw [this, ← conj_inv_zpow]
        exact Subgroup.zpow_mem _ hc1 k
    have ha' : a ∈ Subgroup.normalizer (Subgroup.zpowers a : Set G) :=
      Subgroup.le_normalizer (Subgroup.mem_zpowers a)
    have hu' : u ∈ Subgroup.normalizer (Subgroup.zpowers a : Set G) := by
      rw [hu]
      exact Subgroup.mul_mem _ (Subgroup.pow_mem _ ht 2) (Subgroup.pow_mem _ ha' 3)
    rw [eq_top_iff, ← hgen, Subgroup.closure_le]
    rintro _ (rfl | rfl)
    · exact hu'
    · exact ht
  -- every element is a power of `t` modulo `⟨a⟩`
  have hall : ∀ g : G, QuotientGroup.mk' (Subgroup.zpowers a) g ∈
      Subgroup.zpowers (QuotientGroup.mk' (Subgroup.zpowers a) t) := by
    intro g
    have hle : Subgroup.closure {u, t} ≤ (Subgroup.zpowers
        (QuotientGroup.mk' (Subgroup.zpowers a) t)).comap (QuotientGroup.mk' (Subgroup.zpowers a)) := by
      rw [Subgroup.closure_le]
      intro x hx
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with hx | hx
      · rw [hx]
        show QuotientGroup.mk' (Subgroup.zpowers a) u ∈
          Subgroup.zpowers (QuotientGroup.mk' (Subgroup.zpowers a) t)
        have h1 : QuotientGroup.mk' (Subgroup.zpowers a) a = 1 :=
          (QuotientGroup.eq_one_iff a).2 (Subgroup.mem_zpowers a)
        have : QuotientGroup.mk' (Subgroup.zpowers a) u =
            (QuotientGroup.mk' (Subgroup.zpowers a) t) ^ 2 := by
          rw [hu, map_mul, map_pow, map_pow, h1, one_pow, mul_one]
        rw [this]
        exact Subgroup.pow_mem _ (Subgroup.mem_zpowers _) 2
      · rw [hx]
        exact Subgroup.mem_zpowers _
    rw [hgen] at hle
    exact hle (Subgroup.mem_top g)
  rw [commutator_def, Subgroup.commutator_le]
  intro g _ h _
  rw [← QuotientGroup.eq_one_iff, ← QuotientGroup.mk'_apply, map_commutatorElement,
    commutatorElement_eq_one_iff_mul_comm]
  obtain ⟨i, hi⟩ := Subgroup.mem_zpowers_iff.1 (hall g)
  obtain ⟨j, hj⟩ := Subgroup.mem_zpowers_iff.1 (hall h)
  rw [← hi, ← hj]
  exact zpow_mul_comm _ _ _

theorem metabelian_of_bs34 {a t u : G} (hgen : Subgroup.closure {u, t} = ⊤)
    (hu : u = t ^ 2 * a ^ 3) (hbs : t⁻¹ * a ^ 3 * t = a ^ 4) {n : ℕ} (hn : 0 < n)
    (ha : a ^ n = 1) : ∀ g ∈ commutator G, ∀ h ∈ commutator G, g * h = h * g := by
  have hle := commutator_le_zpowers_of_bs34 hgen hu hbs hn ha
  intro g hg h hh
  obtain ⟨i, rfl⟩ := Subgroup.mem_zpowers_iff.1 (hle hg)
  obtain ⟨j, rfl⟩ := Subgroup.mem_zpowers_iff.1 (hle hh)
  exact zpow_mul_comm a i j

theorem closure_image_XY {Q : Type*} [Group Q] (f : F2 →* Q) (hf : Surjective f) :
    Subgroup.closure ({f X, f Y} : Set Q) = ⊤ := by
  have := congrArg (Subgroup.map f) closure_XY
  rwa [MonoidHom.map_closure, Set.image_pair, Subgroup.map_top_of_surjective f hf] at this

end Abstract

/-! ## 2. The words -/

section Words

open ACResearch.Round26.QnUniformCert

/-- `c = x⁻¹y⁻¹xy`. -/
abbrev cF : F2 := X⁻¹ * Y⁻¹ * X * Y

theorem mk_wC : FreeGroup.mk wC = cF ^ 3 * X⁻¹ * Y ^ 2 := by decide
theorem mk_wA : FreeGroup.mk wA = X⁻¹ * X⁻¹ * Y * X * Y⁻¹ * X * Y⁻¹ := by decide
theorem mk_ak3_0 : FreeGroup.mk (ak3 0) = X * X * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ := by decide
theorem mk_ak3_1 : FreeGroup.mk (ak3 1) = X * Y * X * Y⁻¹ * X⁻¹ * Y⁻¹ := by decide
theorem mk_p : FreeGroup.mk (pq 0) = X⁻¹ * Y ^ 2 := by decide
theorem mk_q : FreeGroup.mk (pq 1) = Y⁻¹ := by decide

theorem cF_eq : cF = (X * Y)⁻¹ * ⁅X, Y⁆ * (X * Y) := by
  rw [commutatorElement_def]
  show X⁻¹ * Y⁻¹ * X * Y = _
  group

theorem cF_mem : cF ∈ commutator F2 := by
  have := mem_commutator_of (X⁻¹ : F2) Y⁻¹
  rwa [commutatorElement_def, inv_inv, inv_inv] at this

/-- The AK(3) presentation normally generates `F₂`. -/
theorem ak3_normalClosure : Subgroup.normalClosure (Set.range (Cert.decode ak3)) = ⊤ := by
  set N := Subgroup.normalClosure (Set.range (Cert.decode ak3))
  have h0 : FreeGroup.mk (ak3 0) ∈ N := Subgroup.subset_normalClosure ⟨0, rfl⟩
  have h1 : FreeGroup.mk (ak3 1) ∈ N := Subgroup.subset_normalClosure ⟨1, rfl⟩
  rw [mk_ak3_0, ← QuotientGroup.eq_one_iff] at h0
  rw [mk_ak3_1, ← QuotientGroup.eq_one_iff] at h1
  simp only [QuotientGroup.mk_mul, QuotientGroup.mk_inv] at h0 h1
  obtain ⟨ha, hb⟩ := ak3_words_trivial h0 h1
  rw [QuotientGroup.eq_one_iff] at ha hb
  rw [eq_top_iff, ← closure_XY, Subgroup.closure_le]
  rintro _ (rfl | rfl)
  · exact ha
  · exact hb

end Words

/-! ## 3. The main theorem -/

section Main

open ACResearch.Round26.QnUniformCert

/-- **Theorem U (general form).** Let `φ : F₂ → Q` be surjective. Suppose the image of the
commutator `[x,y]` in `Q/⟨⟨φ(C')⟩⟩` has finite order `n > 0`. Then `φ(AK(3))` is AC-equivalent in
`Q` to `φ(x, y)`, so `φ` does not obstruct AK(3). -/
theorem not_obstructs_of_cokernel_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n)
    (htor : (QuotientGroup.mk' (Subgroup.normalClosure {φ (FreeGroup.mk wC)})) (φ ⁅X, Y⁆) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk wC) with hs
  set t := φ (FreeGroup.mk wA) with ht
  set p := φ (FreeGroup.mk (pq 0)) with hp
  set q := φ (FreeGroup.mk (pq 1)) with hq
  -- step 1: AK(3) ~ (C', A) in F₂, mapped to Q
  have h1 : ACEquiv (φ ∘ Cert.decode ak3) ![s, t] := by
    have := QnUniformCert.acEquiv.map φ
    convert this using 1
    funext i; fin_cases i <;> rfl
  -- step 3: (x⁻¹y², y⁻¹) ~ (x, y)
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := QnUniformCert.acEquiv_pq.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  -- step 2: TH05 Theorem 1⁺
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · -- `(p, q)` generates `Q`
      have hXY := closure_image_XY φ hφ
      have hp' : p = (φ X)⁻¹ * (φ Y) ^ 2 := by rw [hp, mk_p, map_mul, map_inv, map_pow]
      have hq' : q = (φ Y)⁻¹ := by rw [hq, mk_q, map_inv]
      rw [eq_top_iff, ← hXY, Subgroup.closure_le]
      have hpm : p ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      have hqm : q ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      rintro _ (rfl | rfl)
      · have : φ X = (p * q * q)⁻¹ := by rw [hp', hq']; group
        rw [this]
        exact Subgroup.inv_mem _ (Subgroup.mul_mem _ (Subgroup.mul_mem _ hpm hqm) hqm)
      · have : φ Y = q⁻¹ := by rw [hq']; group
        rw [this]
        exact Subgroup.inv_mem _ hqm
    · -- `s ≡ p` modulo `[Q,Q]`
      have e : (FreeGroup.mk wC)⁻¹ * FreeGroup.mk (pq 0) =
          (Y⁻¹ ^ 2 * X) * (cF ^ 3)⁻¹ * (Y⁻¹ ^ 2 * X)⁻¹ := by
        rw [mk_wC, mk_p]; group
      have hmem : (FreeGroup.mk wC)⁻¹ * FreeGroup.mk (pq 0) ∈ commutator F2 := by
        rw [e]
        exact Subgroup.Normal.conj_mem _ (Subgroup.inv_mem _ (Subgroup.pow_mem _ cF_mem 3)) _
      have := map_mem_commutator φ hmem
      rwa [map_mul, map_inv] at this
    · -- `t ≡ q` modulo `[Q,Q]`
      have e : (FreeGroup.mk wA)⁻¹ * FreeGroup.mk (pq 1) =
          Y * (X⁻¹ * ⁅X⁻¹, Y⁆ * X)⁻¹ * Y⁻¹ := by
        rw [mk_wA, mk_q, commutatorElement_def]; group
      have hmem : (FreeGroup.mk wA)⁻¹ * FreeGroup.mk (pq 1) ∈ commutator F2 := by
        rw [e]
        refine Subgroup.Normal.conj_mem _ (Subgroup.inv_mem _ ?_) _
        have := Subgroup.Normal.conj_mem _ (mem_commutator_of (X⁻¹ : F2) Y) X⁻¹
        simpa using this
      have := map_mem_commutator φ hmem
      rwa [map_mul, map_inv] at this
    · -- `(s, t)` normally generates `Q`
      have hF := QnUniformCert.acEquiv.normalClosure_eq
      rw [ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · -- the cokernel `Q/⟨⟨s⟩⟩` is metabelian
      set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ :=
        (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk wC) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      set a := ρ cF with ha
      set u := ρ X with hu
      set v := ρ Y with hv
      have hgen : Subgroup.closure ({u, v} : Set (Q ⧸ S)) = ⊤ := closure_image_XY ρ hρs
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
      have han : a ^ n = 1 := by
        have e : a = (ρ (X * Y))⁻¹ * ρ ⁅X, Y⁆ * ρ (X * Y) := by
          rw [ha, cF_eq, map_mul, map_mul, map_inv]
        have e2 : ρ ⁅X, Y⁆ ^ n = 1 := htor
        rw [e]
        have := conj_inv_pow (ρ (X * Y)) (ρ ⁅X, Y⁆) n
        rw [this, e2]; group
      exact metabelian_of_bs34 hgen hu2 hbs hn han
  exact h1.trans (h2.trans h3)

/-- **Theorem U (torsion form).** If `φ : F₂ ↠ Q` is surjective and `φ([x,y])` has finite order,
then `φ` does not obstruct AK(3). -/
theorem not_obstructs_of_commutator_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n) (htor : φ ⁅X, Y⁆ ^ n = 1) :
    ¬ ObstructsTriviality φ (Cert.decode ak3) := by
  intro h
  apply h
  apply not_obstructs_of_cokernel_torsion φ hφ hn
  rw [← map_pow, htor, map_one]

/-- `Qₙ = ⟨x, y | [x,y]ⁿ⟩` (Mathlib's convention `⁅a,b⁆ = aba⁻¹b⁻¹`, i.e. the word `(xyXY)ⁿ`). -/
def NQ (n : ℕ) : Subgroup F2 := Subgroup.normalClosure {⁅X, Y⁆ ^ n}

instance (n : ℕ) : (NQ n).Normal := Subgroup.normalClosure_normal

abbrev Qn (n : ℕ) := F2 ⧸ NQ n

def πQ (n : ℕ) : F2 →* Qn n := QuotientGroup.mk' (NQ n)

theorem πQ_rel (n : ℕ) : πQ n ⁅X, Y⁆ ^ n = 1 := by
  rw [← map_pow, πQ, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
  exact Subgroup.subset_normalClosure rfl

/-- **Corollary.** For every `n ≥ 1`, AK(3) is AC-trivial in `Qₙ = ⟨x, y | [x,y]ⁿ⟩`. -/
theorem ak3_acTrivial_Qn (n : ℕ) (hn : 0 < n) :
    ACEquiv (πQ n ∘ Cert.decode ak3) (πQ n ∘ basis 2) :=
  not_obstructs_of_cokernel_torsion (πQ n) (QuotientGroup.mk'_surjective _) hn
    (by rw [← map_pow, πQ_rel, map_one])

theorem ak3_not_obstructed_Qn (n : ℕ) (hn : 0 < n) :
    ¬ ObstructsTriviality (πQ n) (Cert.decode ak3) :=
  not_obstructs_of_commutator_torsion (πQ n) (QuotientGroup.mk'_surjective _) hn (πQ_rel n)

end Main

end ACResearch.Round26.QnUniform

#print axioms ACResearch.Round26.QnUniform.not_obstructs_of_cokernel_torsion
#print axioms ACResearch.Round26.QnUniform.not_obstructs_of_commutator_torsion
#print axioms ACResearch.Round26.QnUniform.ak3_acTrivial_Qn
#print axioms ACResearch.Round26.QnUniform.ak3_not_obstructed_Qn
