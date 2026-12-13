import ACResearch.Round27.CokernelBGGen
import ACResearch.Round27.CokernelY2Cert

/-!
# Round 27 (cokernel track): a second Baumslag-type coordinate closes an `F₂''` tower of length 20 and the tower `⟨x, y | [x², y²]ᵐ⟩`

`CokernelY2Cert.acEquiv_Y2` (generated certificate, 44 primitive moves) shows that AK(3) is
AC-equivalent in `F₂` to `(sY2, tY2)` with

  `sY2 = y⁻¹ x⁻¹ y² x⁻¹ y⁻² x y² x² y⁻¹`,   `tY2 = y x² y⁻¹ x⁻² y⁻¹ x⁻¹`.

Modulo `sY2`, `c = y⁻² x y²` satisfies `c⁻¹ x c = x²` (`y2_relation`), and `c` is a conjugate of
`x`; so by the generalized Baumslag lemma (`CokernelBGGen.baumslag_gen`) finite order of the image
of `x` in `Q/⟨⟨φ(sY2)⟩⟩` forces it to be `1`, the cokernel is cyclic, and TH05 Theorem 1⁺
(`pair_metabelian_cokernel`) applies (`not_obstructs_of_y2_torsion`).

The word `RL = y⁻²x⁻²y²·x·y⁻²xy²·x⁻²·y⁻²xy²·x` (the image under `x ↔ y` of the length-20 word
`XXYYxxyXXyxxYYXXyxxy`, which lies in `F₂''`; it is one of the two length-20 classes for which no
BG-elliptic image was found) equals `c⁻² x c x⁻² c x` with `c = y⁻² x y²`, hence `RL = x` modulo
`sY2` (`RL_eq_X_mod`).  Therefore **AK(3) is AC-trivial in `⟨x, y | RLᵐ⟩` for every `m ≥ 1`**
(`ak3_acTrivial_RL`).  In the free group `RL = [k, x⁻¹ k x]` with `k = [x, y²]`, so
`RL ∈ F₂''` (`RL_mem_second_derived`).

Modulo `sY2`, `[x², y²] = x⁻² y⁻² x² y² = x⁻² c²` (`RX2_eq`), and `g = x⁻² c²` satisfies
`g⁻¹ x g = x⁴`; so `gᵐ = 1` forces `x^(4ᵐ - 1) = 1` (`torsion_of_conj_four`), hence `x = 1` by the
generalized Baumslag lemma.  Therefore **AK(3) is AC-trivial in `⟨x, y | [x², y²]ᵐ⟩` for every
`m ≥ 1`** (`ak3_acTrivial_x2y2`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round27.CokernelL20

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round27.CokernelBG ACResearch.Round27.CokernelBGGen ACResearch.Round27.CokernelY2Cert
open scoped commutatorElement

theorem mk_sY2 : FreeGroup.mk sY2 =
    Y⁻¹ * X⁻¹ * Y * Y * X⁻¹ * Y⁻¹ * Y⁻¹ * X * Y * Y * X * X * Y⁻¹ := by decide
theorem mk_tY2 : FreeGroup.mk tY2 = Y * X * X * Y⁻¹ * X⁻¹ * X⁻¹ * Y⁻¹ * X⁻¹ := by decide

/-- `(x, x⁻¹ y⁻¹)`: a basis with the exponent sums of `(sY2, tY2)`. -/
def pqY2 : Fin 2 → Cert.Word := ![[Cert.x], [Cert.X, Cert.Y]]
def movesPQ2 : List Cert.Move := [.inv 1, .inv 0, .mul 1 0, .inv 0]
theorem check_pqY2 : Cert.check pqY2 ![[Cert.x], [Cert.y]] movesPQ2 = true := by decide
theorem acEquiv_pqY2 : ACEquiv (Cert.decode pqY2) (Cert.decode ![[Cert.x], [Cert.y]]) :=
  Cert.check_sound check_pqY2
theorem mk_pY2 : FreeGroup.mk (pqY2 0) = X := by decide
theorem mk_qY2 : FreeGroup.mk (pqY2 1) = X⁻¹ * Y⁻¹ := by decide

theorem ev_sY2 : ev (FreeGroup.mk sY2) = ev (FreeGroup.mk (pqY2 0)) := by
  rw [mk_sY2, mk_pY2]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide
theorem ev_tY2 : ev (FreeGroup.mk tY2) = ev (FreeGroup.mk (pqY2 1)) := by
  rw [mk_tY2, mk_qY2]; simp only [ev_mul, ev_inv, ev_X, ev_Y]; decide

/-- In any image of `F₂` killing `sY2`, `c = y⁻² x y²` satisfies `c⁻¹ x c = x²`. -/
theorem y2_relation {M : Type*} [Group M] (ρ : F2 →* M) (hs1 : ρ (FreeGroup.mk sY2) = 1) :
    ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)⁻¹ * ρ X * ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y) =
      ρ X ^ 2 := by
  have hrel : (ρ Y)⁻¹ * (ρ X)⁻¹ * ρ Y * ρ Y * (ρ X)⁻¹ * (ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y *
      ρ X * ρ X * (ρ Y)⁻¹ = 1 := by
    rw [mk_sY2] at hs1
    simpa only [map_mul, map_inv] using hs1
  -- `c⁻¹ x c x⁻²` is the conjugate of `sY2⁻¹` by `y x⁻²` (an identity in the free group)
  have e : ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)⁻¹ * ρ X * ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y) *
      (ρ X * ρ X)⁻¹ = (ρ Y * (ρ X)⁻¹ * (ρ X)⁻¹)⁻¹ * ((ρ Y)⁻¹ * (ρ X)⁻¹ * ρ Y * ρ Y * (ρ X)⁻¹ *
      (ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y * ρ X * ρ X * (ρ Y)⁻¹)⁻¹ * (ρ Y * (ρ X)⁻¹ * (ρ X)⁻¹) := by
    simp only [mul_assoc, mul_inv_rev, inv_inv, mul_inv_cancel_left, inv_mul_cancel_left]
  rw [hrel, inv_one, mul_one, inv_mul_cancel] at e
  rw [pow_two]
  exact mul_inv_eq_one.mp e

/-- **Theorem (coordinate `sY2`).**  If the image of `x` in `Q/⟨⟨φ(sY2)⟩⟩` has finite order,
then `φ` does not obstruct AK(3). -/
theorem not_obstructs_of_y2_torsion {Q : Type*} [Group Q] (φ : F2 →* Q)
    (hφ : Surjective φ) {n : ℕ} (hn : 0 < n)
    (htor : (QuotientGroup.mk' (Subgroup.normalClosure {φ (FreeGroup.mk sY2)})) (φ X) ^ n = 1) :
    ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  set s := φ (FreeGroup.mk sY2) with hs
  set t := φ (FreeGroup.mk tY2) with ht
  set p := φ (FreeGroup.mk (pqY2 0)) with hp
  set q := φ (FreeGroup.mk (pqY2 1)) with hq
  have h1 : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) ![s, t] := by
    have := acEquiv_Y2.map φ
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h3 : ACEquiv ![p, q] (φ ∘ basis 2) := by
    have := acEquiv_pqY2.map φ
    rw [Cert.decode_basis] at this
    convert this using 1
    funext i; fin_cases i <;> rfl
  have h2 : ACEquiv ![s, t] ![p, q] := by
    apply pair_metabelian_cokernel
    · -- `(p, q)` generates `Q`
      have hXY := closure_image_XY φ hφ
      have hp' : p = φ X := by rw [hp, mk_pY2]
      have hq' : q = (φ X)⁻¹ * (φ Y)⁻¹ := by rw [hq, mk_qY2, map_mul, map_inv, map_inv]
      rw [eq_top_iff, ← hXY, Subgroup.closure_le]
      have hpm : p ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      have hqm : q ∈ Subgroup.closure ({p, q} : Set Q) := Subgroup.subset_closure (by simp)
      rintro _ (rfl | rfl)
      · rw [← hp']; exact hpm
      · have : φ Y = (p * q)⁻¹ := by rw [hp', hq']; group
        rw [this]
        exact Subgroup.inv_mem _ (Subgroup.mul_mem _ hpm hqm)
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_sY2)
      rwa [map_mul, map_inv] at this
    · have := map_mem_commutator φ (mem_commutator_of_ev_eq ev_tY2)
      rwa [map_mul, map_inv] at this
    · -- `(s, t)` normally generates `Q`
      have hF := acEquiv_Y2.normalClosure_eq
      rw [ak3_normalClosure, range_pair] at hF
      have := congrArg (Subgroup.map φ) hF
      rw [Subgroup.map_top_of_surjective φ hφ, Subgroup.map_normalClosure _ φ hφ,
        Set.image_pair] at this
      exact this.symm
    · -- the cokernel `Q/⟨⟨s⟩⟩` is cyclic
      set S := Subgroup.normalClosure ({s} : Set Q)
      set ρ : F2 →* Q ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
      have hρs : Surjective ρ := (QuotientGroup.mk'_surjective S).comp hφ
      have hs1 : ρ (FreeGroup.mk sY2) = 1 := by
        rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
        exact Subgroup.subset_normalClosure rfl
      have hgen : Subgroup.closure ({ρ X, ρ Y} : Set (Q ⧸ S)) = ⊤ := closure_image_XY ρ hρs
      have hc := y2_relation ρ hs1
      have htor' : ρ X ^ n = 1 := htor
      have hX1 : ρ X = 1 := by
        refine baumslag_gen hc (g := (ρ Y)⁻¹ * (ρ Y)⁻¹) (j := 1) ?_ hn htor'
        rw [zpow_one]
        simp only [mul_assoc, mul_inv_rev, inv_inv]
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

/-! ### The tower of `RL = swap(XXYYxxyXXyxxYYXXyxxy)` -/

/-- `RL = YYXXyyxYYxyyXXYYxyyx`. -/
def RL : F2 := Y⁻¹ * Y⁻¹ * X⁻¹ * X⁻¹ * Y * Y * X * Y⁻¹ * Y⁻¹ * X * Y * Y * X⁻¹ * X⁻¹ *
  Y⁻¹ * Y⁻¹ * X * Y * Y * X

/-- `k = [x, y²] = x⁻¹ y⁻² x y²`; then `RL = [k, x⁻¹ k x] ∈ F₂''`. -/
def kL : F2 := X⁻¹ * Y⁻¹ * Y⁻¹ * X * Y * Y

theorem RL_eq_comm : RL = ⁅kL⁻¹, (X⁻¹ * kL * X)⁻¹⁆ := by
  simp only [RL, kL, commutatorElement_def, mul_inv_rev, inv_inv, mul_assoc, mul_inv_cancel_left]

theorem RL_mem_second_derived : RL ∈ ⁅commutator F2, commutator F2⁆ := by
  have hk : kL ∈ commutator F2 := by
    have : kL = ⁅X⁻¹, (Y * Y)⁻¹⁆ := by
      simp only [kL, commutatorElement_def, mul_inv_rev, inv_inv, mul_assoc]
    rw [this]; exact mem_commutator_of _ _
  have hk2 : X⁻¹ * kL * X ∈ commutator F2 := by
    have := (inferInstance : (commutator F2).Normal).conj_mem _ hk X⁻¹
    simpa using this
  rw [RL_eq_comm]
  exact Subgroup.commutator_mem_commutator (Subgroup.inv_mem _ hk) (Subgroup.inv_mem _ hk2)

theorem RL_eq_X_mod {M : Type*} [Group M] (ρ : F2 →* M) (hs1 : ρ (FreeGroup.mk sY2) = 1) :
    ρ RL = ρ X := by
  have hc := y2_relation ρ hs1
  -- `RL = c⁻¹ (c⁻¹ x c) x⁻² c x` with `c = y⁻² x y²` (an identity in the free group)
  have e : ρ RL = ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)⁻¹ *
      (((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)⁻¹ * ρ X * ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)) *
      (ρ X)⁻¹ * (ρ X)⁻¹ * ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y) * ρ X := by
    simp only [RL, map_mul, map_inv, mul_assoc, mul_inv_rev, inv_inv, mul_inv_cancel_left]
  rw [e, hc, pow_two]
  simp only [mul_assoc, mul_inv_rev, inv_inv, mul_inv_cancel_left, inv_mul_cancel_left,
    mul_inv_cancel, inv_mul_cancel, mul_one, one_mul]

/-- **AK(3) is AC-trivial in `⟨x, y | RLᵐ⟩` for every `m ≥ 1`.** -/
theorem ak3_acTrivial_RL {m : ℕ} (hm : 0 < m) :
    ACEquiv (QuotientGroup.mk' (Subgroup.normalClosure {RL ^ m}) ∘ Cert.decode QnUniformCert.ak3)
      (QuotientGroup.mk' (Subgroup.normalClosure {RL ^ m}) ∘ basis 2) := by
  set N := Subgroup.normalClosure ({RL ^ m} : Set F2)
  set φ := QuotientGroup.mk' N
  have hφ : Surjective φ := QuotientGroup.mk'_surjective N
  apply not_obstructs_of_y2_torsion φ hφ hm
  set S := Subgroup.normalClosure ({φ (FreeGroup.mk sY2)} : Set (F2 ⧸ N))
  set ρ : F2 →* (F2 ⧸ N) ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk sY2) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hR : φ (RL ^ m) = 1 := by
    rw [QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hRm : ρ (RL ^ m) = 1 := by rw [hρ, MonoidHom.comp_apply, hR, map_one]
  have : ρ X ^ m = 1 := by
    rw [← RL_eq_X_mod ρ hs1, ← map_pow]; exact hRm
  exact this

/-! ### The tower of `[x², y²] = x⁻² y⁻² x² y²`

Modulo `sY2`, `[x², y²] = x⁻² c²` with `c = y⁻² x y²`; conjugation by `g = x⁻² c²` sends `x` to
`x⁴`, so `gᵐ = 1` forces `x^(4ᵐ - 1) = 1` (modulus argument), and then `x = 1` by the generalized
Baumslag lemma. -/

/-- `RX2 = [x², y²] = x⁻² y⁻² x² y²` (the word `XXYYxxyy`). -/
def RX2 : F2 := X⁻¹ * X⁻¹ * Y⁻¹ * Y⁻¹ * X * X * Y * Y

theorem conj_pow_pow {G : Type*} [Group G] {a g : G} {k : ℕ} (hg : g⁻¹ * a * g = a ^ k)
    (j : ℕ) : (g ^ j)⁻¹ * a * g ^ j = a ^ (k ^ j) := by
  induction j with
  | zero => simp
  | succ j ih =>
    calc (g ^ (j + 1))⁻¹ * a * g ^ (j + 1)
        = g⁻¹ * ((g ^ j)⁻¹ * a * g ^ j) * g := by
          rw [pow_succ, mul_inv_rev]; simp only [mul_assoc]
      _ = g⁻¹ * a ^ (k ^ j) * g := by rw [ih]
      _ = (g⁻¹ * a * g) ^ (k ^ j) := (conj_pow' g a _).symm
      _ = a ^ (k ^ (j + 1)) := by rw [hg, ← pow_mul, pow_succ, mul_comm]

/-- If `c⁻¹ a c = a²` and `(a⁻² c²)ᵐ = 1`, then `a^(4ᵐ - 1) = 1`. -/
theorem torsion_of_conj_four {G : Type*} [Group G] {a c : G} (hc : c⁻¹ * a * c = a ^ 2) {m : ℕ}
    (hR : (a⁻¹ * a⁻¹ * (c * c)) ^ m = 1) : a ^ (4 ^ m - 1) = 1 := by
  have h2 : c⁻¹ * a ^ 2 * c = a ^ 4 := by
    rw [← conj_pow', hc, ← pow_mul]
  have hg4 : (a⁻¹ * a⁻¹ * (c * c))⁻¹ * a * (a⁻¹ * a⁻¹ * (c * c)) = a ^ 4 := by
    have e : (a⁻¹ * a⁻¹ * (c * c))⁻¹ * a * (a⁻¹ * a⁻¹ * (c * c)) =
        c⁻¹ * (c⁻¹ * a * c) * c := by
      simp only [mul_inv_rev, inv_inv, mul_assoc, mul_inv_cancel_left]
    rw [e, hc, h2]
  have h := conj_pow_pow hg4 m
  rw [hR, inv_one, one_mul, mul_one] at h
  have h1 : a ^ (4 ^ m - 1) * a = 1 * a := by
    rw [← pow_succ, Nat.sub_add_cancel (Nat.one_le_pow _ _ (by norm_num)), ← h, one_mul]
  exact mul_right_cancel h1

theorem RX2_eq {M : Type*} [Group M] (ρ : F2 →* M) :
    ρ RX2 = (ρ X)⁻¹ * (ρ X)⁻¹ * (((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y) *
      ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y)) := by
  simp only [RX2, map_mul, map_inv, mul_assoc, mul_inv_cancel_left]

/-- **AK(3) is AC-trivial in `⟨x, y | [x², y²]ᵐ⟩` for every `m ≥ 1`.** -/
theorem ak3_acTrivial_x2y2 {m : ℕ} (hm : 0 < m) :
    ACEquiv (QuotientGroup.mk' (Subgroup.normalClosure {RX2 ^ m}) ∘ Cert.decode QnUniformCert.ak3)
      (QuotientGroup.mk' (Subgroup.normalClosure {RX2 ^ m}) ∘ basis 2) := by
  set N := Subgroup.normalClosure ({RX2 ^ m} : Set F2)
  set φ := QuotientGroup.mk' N
  have hφ : Surjective φ := QuotientGroup.mk'_surjective N
  have h4 : 0 < 4 ^ m - 1 := by
    have : 4 ≤ 4 ^ m := by
      calc 4 = 4 ^ 1 := by norm_num
        _ ≤ 4 ^ m := Nat.pow_le_pow_right (by norm_num) hm
    omega
  apply not_obstructs_of_y2_torsion φ hφ h4
  set S := Subgroup.normalClosure ({φ (FreeGroup.mk sY2)} : Set (F2 ⧸ N))
  set ρ : F2 →* (F2 ⧸ N) ⧸ S := (QuotientGroup.mk' S).comp φ with hρ
  have hs1 : ρ (FreeGroup.mk sY2) = 1 := by
    rw [hρ, MonoidHom.comp_apply, QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hR : φ (RX2 ^ m) = 1 := by
    rw [QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact Subgroup.subset_normalClosure rfl
  have hRm : ρ (RX2 ^ m) = 1 := by rw [hρ, MonoidHom.comp_apply, hR, map_one]
  have hc := y2_relation ρ hs1
  have hR' : ((ρ X)⁻¹ * (ρ X)⁻¹ * (((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y) *
      ((ρ Y)⁻¹ * (ρ Y)⁻¹ * ρ X * ρ Y * ρ Y))) ^ m = 1 := by
    rw [← RX2_eq, ← map_pow]; exact hRm
  have : ρ X ^ (4 ^ m - 1) = 1 := torsion_of_conj_four hc hR'
  exact this

#print axioms not_obstructs_of_y2_torsion
#print axioms ak3_acTrivial_RL
#print axioms RL_mem_second_derived
#print axioms ak3_acTrivial_x2y2

end ACResearch.Round27.CokernelL20
