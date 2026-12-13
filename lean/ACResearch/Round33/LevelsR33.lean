import ACResearch.Round30.LevelsL24
import ACResearch.Round33.LevelsL222m4Cert

/-!
# Round 33 (levels track): level 4 of the L22_2 tower

`R = L22_2 = XXXYYxxyyxYXYXXyyxxYxy`.  Round 31 closed level 3 of this tower; every level `≥ 4` of every
tower was open.  Round 33 finds (Felsch coset enumeration of the Round 31 side-B pairs at `m = 4`) a side-B
witness whose flip cokernel at `m = 4` is cyclic:

* `AK(3) ~AC (W c, v)` in `F₂` with `W = yXXXYYxxyyxYXYXXyyxxYx` (a cyclic conjugate of `R`), `c = x⁻¹`,
  `v = XXYXyy` (`LevelsL222m4Cert.acEquiv_wit`: Round 27 Aut paths to the signed-letter image
  `swap+invy` of AK(3), then 104 side-B moves; certificate `certificates/round33_levels_L22_2_m4_sideB.json`);
* `x⁻¹` is a product of 332 conjugates of `(W c)^{±1}` and `(c⁴)^{±1}` (`LevelsL222m4Cert.deriv_ok`), so
  `M₄ = ⟨x, y | W c, c⁴⟩` is cyclic.  The derivation is the hand proof of `research/round-33-levels.md`
  (Theorem 5.1): with `a_i = y^i x y^{-i}` the Reidemeister–Schreier relation of `W c` reads
  `a_{i+2}⁻¹ a_i² a_{i+2} = a_i² a_{i+1}` (exactly, in `F₂`); in `M₄` all `a_i⁴ = 1`, and in the local group
  `P = ⟨u, b | u², b⁴, (u b⁻¹ u b)⁴, ((u b⁻¹ u b)² b)²⟩` one has `b² = 1`, and `u ↦ a₀², b ↦ a₂` maps `P`
  into `M₄`, whence `a₀² = 1`, `a₁ = 1`, `x = 1` (`experiments/round33_levels_l222deriv.py`).

`level_of_witness` (Round 30) then closes every quotient `φ : F₂ ↠ Q` with `φ(R)⁴ = 1`
(so also every `Q` with `φ(R)² = 1`); `level4_L222_Q` is the case `Q = ⟨x, y | R⁴⟩`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round33.LevelsR33

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round30.LevelsDeriv ACResearch.Round30.LevelsL24

section L222m4
open ACResearch.Round33.LevelsL222m4Cert

abbrev R222 : F2 := FreeGroup.mk RW

/-- **Level 4 of the L22_2 tower** (`c = x⁻¹`, `d = y`, basis `(x⁻¹, x⁻³y)`).  For every group `Q` and
surjection `φ : F₂ ↠ Q` with `φ(R)⁴ = 1`, `φ(AK(3)) ~AC φ(x, y)`. -/
theorem level4_L222 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R222 ^ 4 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X⁻¹ := by decide
  refine level_of_witness 4 φ hφ (e := true) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl)
    W_conj deriv_ok (by decide) (by decide) ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = X⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * X⁻¹ * X⁻¹ * Y := by decide
    rw [hp, hq]
    have hm1 : X⁻¹ ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * X⁻¹ * X⁻¹ * Y ∈ Subgroup.closure ({X⁻¹, X⁻¹ * X⁻¹ * X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    have hx := Subgroup.inv_mem _ hm1
    apply closure_of_mem
    · rw [← inv_inv X]; exact hx
    · have key := Subgroup.mul_mem _ hx (Subgroup.mul_mem _ hx (Subgroup.mul_mem _ hx hm2))
      have e : (X⁻¹)⁻¹ * ((X⁻¹)⁻¹ * ((X⁻¹)⁻¹ * (X⁻¹ * X⁻¹ * X⁻¹ * Y))) = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))
    · exact Subgroup.subset_closure (by simp)

/-- `AK(3)` is AC-trivial in `⟨x, y | R⁴⟩` for `R = L22_2`. -/
theorem level4_L222_Q : ACEquiv (πw (R222 ^ 4) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R222 ^ 4) ∘ basis 2) := level4_L222 _ (πw_surj _) (πw_pow _ 4)

end L222m4

end ACResearch.Round33.LevelsR33

#print axioms ACResearch.Round33.LevelsR33.level4_L222
#print axioms ACResearch.Round33.LevelsR33.level4_L222_Q
