import ACResearch.Round27.Cokernel
import ACResearch.Round27.CokernelBGCert
import Mathlib.FieldTheory.Finite.Basic

/-!
# Round 27 (cokernel track): the Baumslag–Gersten coordinate of AK(3)

`CokernelBGCert.acEquiv_bg` (generated certificate, 70 primitive moves) shows that AK(3) is
AC-equivalent in `F₂` to `(sBG, tBG)` with

  `sBG = y x⁻¹ y⁻¹ x x y x y⁻¹ x⁻¹ = D⁻¹ x² D x⁻¹`,  `D = y x y⁻¹`.

So `F₂/⟨⟨sBG⟩⟩ = ⟨x, y | D x D⁻¹ = x²⟩` is the Baumslag–Gersten group (with `c = D⁻¹`:
`c⁻¹ x c = x²` and `c = y x⁻¹ y⁻¹` is conjugate to `x⁻¹`).

* `eq_one_of_dvd_two_pow_sub_one`: `n ∣ 2ⁿ - 1 → n = 1` (smallest prime factor argument).
* `baumslag`: if `c⁻¹ a c = a²`, `c` is conjugate to `a⁻¹` and `a` has finite order, then
  `a = 1` (G. Baumslag 1969: all finite quotients of this group are cyclic).
* `not_obstructs_of_bg_torsion` (**Theorem BG**): if the image of `x` has finite order in
  `Q/⟨⟨φ(sBG)⟩⟩`, then `φ` does not obstruct AK(3).  (Then `x ↦ 1` there, the cokernel is
  cyclic, and TH05 Theorem 1⁺ = `pair_metabelian_cokernel` applies with the basis `(x, xy⁻¹)`.)

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round27.CokernelBG

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round27.CokernelBGCert
open scoped commutatorElement

/-! ## 1. Number theory -/

/-- If `n ∣ 2ⁿ - 1` then `n = 1`. -/
theorem eq_one_of_dvd_two_pow_sub_one {n : ℕ} (hn : 0 < n) (h : n ∣ 2 ^ n - 1) : n = 1 := by
  by_contra hne
  have hp : n.minFac.Prime := Nat.minFac_prime hne
  set p := n.minFac with hpdef
  have hpn : p ∣ n := Nat.minFac_dvd n
  have hp2 : p ∣ 2 ^ n - 1 := dvd_trans hpn h
  have h1 : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  -- `p ≠ 2`, since `2ⁿ - 1` is odd
  have hpodd : p ≠ 2 := by
    intro h2
    rw [h2] at hp2
    have h3 : 2 ∣ 2 ^ n := dvd_pow_self 2 (Nat.pos_iff_ne_zero.mp hn)
    have h4 : 2 ∣ 2 ^ n - (2 ^ n - 1) := Nat.dvd_sub h3 hp2
    rw [Nat.sub_sub_self h1] at h4
    omega
  have := Fact.mk hp
  have hz : (2 : ZMod p) ^ n = 1 := by
    have : ((2 ^ n - 1 : ℕ) : ZMod p) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr hp2
    rw [Nat.cast_sub h1, Nat.cast_pow, Nat.cast_ofNat, Nat.cast_one, sub_eq_zero] at this
    exact this
  have h20 : (2 : ZMod p) ≠ 0 := by
    intro h0
    have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h0
    rw [ZMod.natCast_eq_zero_iff] at this
    exact hpodd ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp this)
  have hdn : orderOf (2 : ZMod p) ∣ n := orderOf_dvd_of_pow_eq_one hz
  have hdp : orderOf (2 : ZMod p) ∣ p - 1 := ZMod.orderOf_dvd_card_sub_one h20
  have hd1 : orderOf (2 : ZMod p) = 1 := by
    by_contra hd
    have hq := Nat.minFac_prime hd
    have hqd := Nat.minFac_dvd (orderOf (2 : ZMod p))
    have hle : p ≤ (orderOf (2 : ZMod p)).minFac :=
      Nat.minFac_le_of_dvd hq.two_le (dvd_trans hqd hdn)
    have hp1 : 0 < p - 1 := by have := hp.two_le; omega
    have := Nat.le_of_dvd hp1 (dvd_trans hqd hdp)
    omega
  have h21 : (2 : ZMod p) = 1 := orderOf_eq_one_iff.mp hd1
  have : ((2 : ℕ) : ZMod p) = ((1 : ℕ) : ZMod p) := by exact_mod_cast h21
  rw [ZMod.natCast_eq_natCast_iff'] at this
  have hp3 : 3 ≤ p := by have := hp.two_le; omega
  rw [Nat.mod_eq_of_lt (by omega), Nat.mod_eq_of_lt (by omega)] at this
  omega

/-! ## 2. Baumslag's lemma -/

theorem conj_pow' {G : Type*} [Group G] (c a : G) (k : ℕ) :
    (c⁻¹ * a * c) ^ k = c⁻¹ * a ^ k * c := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, ih, pow_succ]
    simp only [mul_assoc, mul_inv_cancel_left]

theorem conj_pow_two_pow {G : Type*} [Group G] {a c : G} (hc : c⁻¹ * a * c = a ^ 2) (j : ℕ) :
    (c ^ j)⁻¹ * a * c ^ j = a ^ (2 ^ j) := by
  induction j with
  | zero => simp
  | succ j ih =>
    calc (c ^ (j + 1))⁻¹ * a * c ^ (j + 1)
        = c⁻¹ * ((c ^ j)⁻¹ * a * c ^ j) * c := by
          rw [pow_succ, mul_inv_rev]; simp only [mul_assoc]
      _ = c⁻¹ * a ^ (2 ^ j) * c := by rw [ih]
      _ = (c⁻¹ * a * c) ^ (2 ^ j) := (conj_pow' c a _).symm
      _ = a ^ (2 ^ (j + 1)) := by rw [hc, ← pow_mul, pow_succ, mul_comm]

/-- **Baumslag's lemma.**  If `c⁻¹ a c = a²`, `c = g a⁻¹ g⁻¹` and `a` has finite order, then
`a = 1`. -/
theorem baumslag {G : Type*} [Group G] {a c g : G} (hc : c⁻¹ * a * c = a ^ 2)
    (hcg : c = g * a⁻¹ * g⁻¹) {n : ℕ} (hn : 0 < n) (ha : a ^ n = 1) : a = 1 := by
  have hfin : IsOfFinOrder a := isOfFinOrder_iff_pow_eq_one.mpr ⟨n, hn, ha⟩
  have hNpos : 0 < orderOf a := hfin.orderOf_pos
  have haN : a ^ orderOf a = 1 := pow_orderOf_eq_one a
  have hcN : c ^ orderOf a = 1 := by
    rw [hcg, conj_pow, inv_pow, haN, inv_one, mul_one, mul_inv_cancel]
  have h1 : a ^ (2 ^ orderOf a) = a := by
    have := conj_pow_two_pow hc (orderOf a)
    rw [hcN, inv_one, one_mul, mul_one] at this
    exact this.symm
  have h2 : a ^ (2 ^ orderOf a - 1) = 1 := by
    have h3 : a ^ (2 ^ orderOf a - 1) * a = 1 * a := by
      rw [← pow_succ, Nat.sub_add_cancel Nat.one_le_two_pow, h1, one_mul]
    exact mul_right_cancel h3
  have h4 : orderOf a ∣ 2 ^ orderOf a - 1 := orderOf_dvd_of_pow_eq_one h2
  exact orderOf_eq_one_iff.mp (eq_one_of_dvd_two_pow_sub_one hNpos h4)

/-! ## 3. Words -/

theorem mk_sBG : FreeGroup.mk sBG = Y * X⁻¹ * Y⁻¹ * X * X * Y * X * Y⁻¹ * X⁻¹ := by decide
theorem mk_tBG : FreeGroup.mk tBG =
    Y * X⁻¹ * Y⁻¹ * X * Y * X * Y⁻¹ * X⁻¹ * Y⁻¹ * Y⁻¹ * X * Y := by decide

/-- `(x, x y⁻¹)`: a basis with the exponent sums of `(sBG, tBG)`. -/
def pqBG : Fin 2 → Cert.Word := ![[Cert.x], [Cert.x, Cert.Y]]
def movesPQ : List Cert.Move := [.inv 1, .mul 1 0]
theorem check_pqBG : Cert.check pqBG ![[Cert.x], [Cert.y]] movesPQ = true := by decide
theorem acEquiv_pqBG : ACEquiv (Cert.decode pqBG) (Cert.decode ![[Cert.x], [Cert.y]]) :=
  Cert.check_sound check_pqBG
theorem mk_pBG : FreeGroup.mk (pqBG 0) = X := by decide
theorem mk_qBG : FreeGroup.mk (pqBG 1) = X * Y⁻¹ := by decide

theorem ev_sBG : ev (FreeGroup.mk sBG) = ev (FreeGroup.mk (pqBG 0)) := by
  rw [mk_sBG, mk_pBG]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide
theorem ev_tBG : ev (FreeGroup.mk tBG) = ev (FreeGroup.mk (pqBG 1)) := by
  rw [mk_tBG, mk_qBG]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide

/-! ## 4. Theorem BG -/

/-- In any image of `F₂` killing `sBG`, `c = y x⁻¹ y⁻¹` satisfies `c⁻¹ x c = x²`. -/
theorem bg_relation {M : Type*} [Group M] (ρ : F2 →* M) (hs1 : ρ (FreeGroup.mk sBG) = 1) :
    (ρ Y * (ρ X)⁻¹ * (ρ Y)⁻¹)⁻¹ * ρ X * (ρ Y * (ρ X)⁻¹ * (ρ Y)⁻¹) = ρ X ^ 2 := by
  have hrel : ρ Y * (ρ X)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ X * ρ Y * ρ X * (ρ Y)⁻¹ * (ρ X)⁻¹ = 1 := by
    rw [mk_sBG] at hs1
    simpa only [map_mul, map_inv] using hs1
  set a := ρ X
  set b := ρ Y
  set c := b * a⁻¹ * b⁻¹ with hcdef
  have h0 : c * (a * a) * c⁻¹ * a⁻¹ = 1 := by
    rw [← hrel, hcdef]; group
  have h' : c * (a * a) * c⁻¹ = a := by
    calc c * (a * a) * c⁻¹ = (c * (a * a) * c⁻¹ * a⁻¹) * a := by group
      _ = a := by rw [h0, one_mul]
  calc c⁻¹ * a * c = c⁻¹ * (c * (a * a) * c⁻¹) * c := by rw [h']
    _ = a ^ 2 := by rw [pow_two]; group


/-- **Theorem BG.**  If the image of `x` in `Q/⟨⟨φ(sBG)⟩⟩` has finite order, then `φ` does not
obstruct AK(3). -/
theorem not_obstructs_of_bg_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n)
    (htor : (QuotientGroup.mk' (Subgroup.normalClosure {φ (FreeGroup.mk sBG)})) (φ X) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk sBG) with hs
  set t := φ (FreeGroup.mk tBG) with ht
  set p := φ (FreeGroup.mk (pqBG 0)) with hp
  set q := φ (FreeGroup.mk (pqBG 1)) with hq
  have h1 : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) ![s, t] := by
    have := acEquiv_bg.map φ
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := acEquiv_pqBG.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · -- `(p, q)` generates `Q`
      have hXY := closure_image_XY φ hφ
      have hp' : p = φ X := by rw [hp, mk_pBG]
      have hq' : q = φ X * (φ Y)⁻¹ := by rw [hq, mk_qBG, map_mul, map_inv]
      rw [eq_top_iff, ← hXY, Subgroup.closure_le]
      have hpm : p ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      have hqm : q ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      rintro _ (rfl | rfl)
      · rw [← hp']; exact hpm
      · have : φ Y = q⁻¹ * p := by rw [hp', hq']; group
        rw [this]
        exact Subgroup.mul_mem _ (Subgroup.inv_mem _ hqm) hpm
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_sBG)
      rwa [map_mul, map_inv] at this
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_tBG)
      rwa [map_mul, map_inv] at this
    · -- `(s, t)` normally generates `Q`
      have hF := acEquiv_bg.normalClosure_eq
      rw [ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · -- the cokernel `Q/⟨⟨s⟩⟩` is cyclic
      set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ := (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk sBG) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      have hgen : Subgroup.closure ({ρ X, ρ Y} : Set (Q ⧸ S)) = ⊤ := closure_image_XY ρ hρs
      have hc := bg_relation ρ hs1
      have htor' : ρ X ^ n = 1 := htor
      have hX1 : ρ X = 1 := baumslag hc rfl hn htor'
      have hcyc : Subgroup.closure ({ρ Y} : Set (Q ⧸ S)) = ⊤ := by
        rw [hX1, show ({1, ρ Y} : Set (Q ⧸ S)) = insert 1 {ρ Y} from rfl,
          Subgroup.closure_insert_one] at hgen
        exact hgen
      intro u _ v _
      have hu : u ∈ Subgroup.zpowers (ρ Y) := by
        rw [Subgroup.zpowers_eq_closure, hcyc]; trivial
      have hv : v ∈ Subgroup.zpowers (ρ Y) := by
        rw [Subgroup.zpowers_eq_closure, hcyc]; trivial
      obtain ⟨i, rfl⟩ := Subgroup.mem_zpowers_iff.mp hu
      obtain ⟨j, rfl⟩ := Subgroup.mem_zpowers_iff.mp hv
      exact (Commute.zpow_zpow_self (ρ Y) i j).eq
  exact h1.trans (h2.trans h3)

/-! ## 5. Corollaries -/

/-- Finite quotients never obstruct AK(3) (re-proof through the Baumslag–Gersten coordinate). -/
theorem not_obstructs_of_finite {Q : Type*} [Group Q] [Finite Q] (φ : F2 →* Q)
    (hφ : Surjective φ) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  set S := Subgroup.normalClosure ({φ (FreeGroup.mk sBG)} : Set Q)
  obtain ⟨n, hn, hpow⟩ := (isOfFinOrder_of_finite ((QuotientGroup.mk' S) (φ X))).exists_pow_eq_one
  exact not_obstructs_of_bg_torsion φ hφ hn hpow

/-! ### An `F₂''` tower closed for every exponent

`cF = y x⁻¹ y⁻¹`, `x1 = [x, cF] = x⁻¹ cF⁻¹ x cF`, `c1 = y x1⁻¹ y⁻¹`, `R = [x1, c1]`.
Modulo `sBG`: `x1 = x`, `c1 = cF`, `R = x`; and `R ∈ [F₂', F₂']`. -/

def cF : F2 := Y * X⁻¹ * Y⁻¹
def x1 : F2 := X⁻¹ * cF⁻¹ * X * cF
def c1 : F2 := Y * x1⁻¹ * Y⁻¹
def RF : F2 := x1⁻¹ * c1⁻¹ * x1 * c1

theorem RF_mem_second_derived : RF ∈ ⁅commutator F2, commutator F2⁆ := by
  have hx1 : x1 ∈ commutator F2 := by
    have : x1 = ⁅X⁻¹, cF⁻¹⁆ := by rw [x1, commutatorElement_def, inv_inv, inv_inv]
    rw [this]; exact mem_commutator_of _ _
  have hc1 : c1 ∈ commutator F2 := by
    have := (inferInstance : (commutator F2).Normal).conj_mem _ (Subgroup.inv_mem _ hx1) Y
    simpa [c1] using this
  have : RF = ⁅x1⁻¹, c1⁻¹⁆ := by rw [RF, commutatorElement_def, inv_inv, inv_inv]
  rw [this]
  exact Subgroup.commutator_mem_commutator (Subgroup.inv_mem _ hx1) (Subgroup.inv_mem _ hc1)

theorem RF_eq_X_mod {M : Type*} [Group M] (ρ : F2 →* M) (hs1 : ρ (FreeGroup.mk sBG) = 1) :
    ρ RF = ρ X := by
  have hc := bg_relation ρ hs1
  set a := ρ X
  set b := ρ Y
  have hcF : ρ cF = b * a⁻¹ * b⁻¹ := by simp [cF, a, b]
  have hx1 : ρ x1 = a := by
    have : ρ x1 = a⁻¹ * ((ρ cF)⁻¹ * a * ρ cF) := by simp [x1, a, mul_assoc]
    rw [this, hcF, hc, pow_two]; group
  have hc1 : ρ c1 = ρ cF := by
    have : ρ c1 = b * (ρ x1)⁻¹ * b⁻¹ := by simp [c1, b]
    rw [this, hx1, hcF]
  have : ρ RF = (ρ x1)⁻¹ * ((ρ c1)⁻¹ * ρ x1 * ρ c1) := by simp [RF, mul_assoc]
  rw [this, hx1, hc1, hcF, hc, pow_two]; group

/-- **AK(3) is AC-trivial in `⟨x, y | Rᵐ⟩` for every `m ≥ 1`**, where `R ∈ F₂''` is `RF`. -/
theorem ak3_acTrivial_RF {m : ℕ} (hm : 0 < m) :
    ACEquiv (QuotientGroup.mk' (Subgroup.normalClosure {RF ^ m}) ∘ Cert.decode QnUniformCert.ak3)
      (QuotientGroup.mk' (Subgroup.normalClosure {RF ^ m}) ∘ basis 2) := by
  set N := Subgroup.normalClosure ({RF ^ m} : Set F2)
  set φ := QuotientGroup.mk' N
  have hφ : Surjective φ := QuotientGroup.mk'_surjective N
  apply not_obstructs_of_bg_torsion φ hφ hm
  set S := Subgroup.normalClosure ({φ (FreeGroup.mk sBG)} : Set (F2 ⧸ N))
  set ρ : F2 →* (F2 ⧸ N) ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk sBG) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hR : φ (RF ^ m) = 1 := by
    rw [QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hRm : ρ (RF ^ m) = 1 := by rw [hρ, MonoidHom.comp_apply, hR, map_one]
  have : ρ X ^ m = 1 := by
    rw [← RF_eq_X_mod ρ hs1, ← map_pow]; exact hRm
  exact this

end ACResearch.Round27.CokernelBG

#print axioms ACResearch.Round27.CokernelBG.baumslag
#print axioms ACResearch.Round27.CokernelBG.not_obstructs_of_bg_torsion
#print axioms ACResearch.Round27.CokernelBG.not_obstructs_of_finite
#print axioms ACResearch.Round27.CokernelBG.RF_mem_second_derived
#print axioms ACResearch.Round27.CokernelBG.ak3_acTrivial_RF
