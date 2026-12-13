import ACResearch.Round30.LevelsL24
import ACResearch.Round31.LevelsL2453m2Cert
import ACResearch.Round31.LevelsL222m3Cert
import ACResearch.Round31.LevelsL224m3Cert
import ACResearch.Round31.LevelsL225m3Cert

/-!
# Round 31 (levels track): level 2 of L24_53 and level 3 of L22_2, L22_4, L22_5

Round 29 left `L24_53 = XXYxyXyxYxyXYYXyxyXYxyxY` as the last length-24 F₂″ class open already at
level 2 (no Round 28/29 flip witness, no trivially-cyclic `c` in Round 30).  Round 31 finds a
side-B witness with a *cyclic but not trivially cyclic* cokernel:

* `AK(3) ~AC (R·y⁻¹, v)` in `F₂`, `v = XXYxyy` (`LevelsL2453m2Cert.acEquiv_wit`: Round 27 Aut paths to a
  signed-letter image of AK(3), then 78 side-B moves);
* `y⁻¹` is a product of 674 conjugates of `(R y⁻¹)^{±1}` and `(y⁻²)^{±1}` (`deriv_ok`, extracted from a
  proof-producing coset enumeration of `⟨x⟩` in `M₂ = ⟨x, y | R y⁻¹, y⁻²⟩`, index 1), so `M₂` is cyclic.

`level_of_witness` (Round 30: TH05 Theorem 1⁺ = `pair_metabelian_cokernel`) then closes every
quotient `φ : F₂ ↠ Q` with `φ(R)² = 1`; `level2_L2453_Q` is the case `Q = ⟨x, y | R²⟩`.

Level 3 of `L22_2`, `L22_4`, `L22_5` (open since Round 28): side-B witnesses `AK(3) ~AC (W c, v)` in `F₂`
(`LevelsL22{2,4,5}m3Cert.acEquiv_wit`) whose cokernel `M₃ = ⟨x, y | W c, c³⟩` is cyclic by the Round 30
`L20_5` mechanism: modulo cubes the Reidemeister–Schreier relation is a commutator recursion
`a_{i+2} = [a_i^{±1}, a_{i+1}^{±1}]^{±1}` (`a_i = y^i x y^{-i}`), the frame `(a₁, a₂)` generates a quotient
of a group of order 81, and `a₅ = 1` there; `deriv_ok` is the resulting explicit derivation of `c`
(`experiments/round31_levels_gammaderiv.py`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round31.LevelsR31

open Function ACResearch.Round24 ACResearch.Round26 ACResearch.Round26.QnUniform
open ACResearch.Round30.LevelsDeriv ACResearch.Round30.LevelsL24

section L2453m2
open ACResearch.Round31.LevelsL2453m2Cert

abbrev R2453 : F2 := FreeGroup.mk RW

/-- **Level 2 of the L24_53 tower.**  For every group `Q` and surjection `φ : F₂ ↠ Q` with
`φ(R)² = 1`, `φ(AK(3)) ~AC φ(x, y)`. -/
theorem level2_L2453 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R2453 ^ 2 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = Y⁻¹ := by decide
  refine level_of_witness 2 φ hφ (e := true) (d := X) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_one, FreeGroup.mul_mk]; rfl) W_conj deriv_ok (by decide) (by decide)
    ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = Y⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * Y := by decide
    rw [hp, hq]
    have hm1 : Y⁻¹ ∈ Subgroup.closure ({Y⁻¹, X⁻¹ * Y} : Set F2) := Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * Y ∈ Subgroup.closure ({Y⁻¹, X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ hm2 hm1)
      have e : ((X⁻¹ * Y) * Y⁻¹)⁻¹ = X := by group
      rwa [e] at key
    · rw [← inv_inv Y]; exact Subgroup.inv_mem _ hm1
  · rw [hc]
    apply closure_of_mem
    · exact Subgroup.subset_closure (by simp)
    · rw [← inv_inv Y]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))

/-- `AK(3)` is AC-trivial in `⟨x, y | R²⟩` for `R = L24_53`. -/
theorem level2_L2453_Q : ACEquiv (πw (R2453 ^ 2) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R2453 ^ 2) ∘ basis 2) := level2_L2453 _ (πw_surj _) (πw_pow _ 2)

end L2453m2

section L222m3
open ACResearch.Round31.LevelsL222m3Cert

abbrev R222 : F2 := FreeGroup.mk RW

/-- **Level 3 of the L22_2 tower** (`c = x⁻¹`, basis `(x⁻¹, x⁻¹y)`). -/
theorem level3_L222 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R222 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X⁻¹ := by decide
  refine level_of_witness 3 φ hφ (e := false) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl) W_conj deriv_ok
    (by decide) (by decide) ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = X⁻¹ := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * Y := by decide
    rw [hp, hq]
    have hm1 : X⁻¹ ∈ Subgroup.closure ({X⁻¹, X⁻¹ * Y} : Set F2) := Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * Y ∈ Subgroup.closure ({X⁻¹, X⁻¹ * Y} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ hm1
    · have key := Subgroup.mul_mem _ (Subgroup.inv_mem _ hm1) hm2
      have e : (X⁻¹)⁻¹ * (X⁻¹ * Y) = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · rw [← inv_inv X]; exact Subgroup.inv_mem _ (Subgroup.subset_closure (by simp))
    · exact Subgroup.subset_closure (by simp)

/-- `AK(3)` is AC-trivial in `⟨x, y | R³⟩` for `R = L22_2`. -/
theorem level3_L222_Q : ACEquiv (πw (R222 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R222 ^ 3) ∘ basis 2) := level3_L222 _ (πw_surj _) (πw_pow _ 3)

end L222m3

section L224m3
open ACResearch.Round31.LevelsL224m3Cert

abbrev R224 : F2 := FreeGroup.mk RW

/-- **Level 3 of the L22_4 tower** (`c = x`, basis `(x, x⁻²y⁻¹)`). -/
theorem level3_L224 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R224 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X := by decide
  refine level_of_witness 3 φ hφ (e := false) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl) W_conj deriv_ok
    (by decide) (by decide) ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = X := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * X⁻¹ * Y⁻¹ := by decide
    rw [hp, hq]
    have hm1 : X ∈ Subgroup.closure ({X, X⁻¹ * X⁻¹ * Y⁻¹} : Set F2) := Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * X⁻¹ * Y⁻¹ ∈ Subgroup.closure ({X, X⁻¹ * X⁻¹ * Y⁻¹} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · exact hm1
    · have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ (Subgroup.mul_mem _ hm1 hm1) hm2)
      have e : (X * X * (X⁻¹ * X⁻¹ * Y⁻¹))⁻¹ = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · exact Subgroup.subset_closure (by simp)
    · exact Subgroup.subset_closure (by simp)

/-- `AK(3)` is AC-trivial in `⟨x, y | R³⟩` for `R = L22_4`. -/
theorem level3_L224_Q : ACEquiv (πw (R224 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R224 ^ 3) ∘ basis 2) := level3_L224 _ (πw_surj _) (πw_pow _ 3)

end L224m3

section L225m3
open ACResearch.Round31.LevelsL225m3Cert

abbrev R225 : F2 := FreeGroup.mk RW

/-- **Level 3 of the L22_5 tower** (`c = x`, basis `(x, x⁻¹y⁻¹)`). -/
theorem level3_L225 {Q : Type*} [Group Q] (φ : F2 →* Q) (hφ : Surjective φ)
    (hR : φ R225 ^ 3 = 1) : ACEquiv (φ ∘ Cert.decode QnUniformCert.ak3) (φ ∘ basis 2) := by
  have hc : FreeGroup.mk cW = X := by decide
  refine level_of_witness 3 φ hφ (e := false) (d := Y) acEquiv_wit acEquiv_pq
    (by rw [FreeGroup.mul_mk]; exact FreeGroup.reduce.exact (by decide))
    (by rw [pow_succ, pow_succ, pow_one, FreeGroup.mul_mk, FreeGroup.mul_mk]; rfl) W_conj deriv_ok
    (by decide) (by decide) ?_ ?_ hR
  · have hp : FreeGroup.mk (pqW 0) = X := by decide
    have hq : FreeGroup.mk (pqW 1) = X⁻¹ * Y⁻¹ := by decide
    rw [hp, hq]
    have hm1 : X ∈ Subgroup.closure ({X, X⁻¹ * Y⁻¹} : Set F2) := Subgroup.subset_closure (by simp)
    have hm2 : X⁻¹ * Y⁻¹ ∈ Subgroup.closure ({X, X⁻¹ * Y⁻¹} : Set F2) :=
      Subgroup.subset_closure (by simp)
    apply closure_of_mem
    · exact hm1
    · have key := Subgroup.inv_mem _ (Subgroup.mul_mem _ hm1 hm2)
      have e : (X * (X⁻¹ * Y⁻¹))⁻¹ = Y := by group
      rwa [e] at key
  · rw [hc]
    apply closure_of_mem
    · exact Subgroup.subset_closure (by simp)
    · exact Subgroup.subset_closure (by simp)

/-- `AK(3)` is AC-trivial in `⟨x, y | R³⟩` for `R = L22_5`. -/
theorem level3_L225_Q : ACEquiv (πw (R225 ^ 3) ∘ Cert.decode QnUniformCert.ak3)
    (πw (R225 ^ 3) ∘ basis 2) := level3_L225 _ (πw_surj _) (πw_pow _ 3)

end L225m3

end ACResearch.Round31.LevelsR31

#print axioms ACResearch.Round31.LevelsR31.level2_L2453
#print axioms ACResearch.Round31.LevelsR31.level2_L2453_Q
#print axioms ACResearch.Round31.LevelsR31.level3_L222
#print axioms ACResearch.Round31.LevelsR31.level3_L222_Q
#print axioms ACResearch.Round31.LevelsR31.level3_L224
#print axioms ACResearch.Round31.LevelsR31.level3_L224_Q
#print axioms ACResearch.Round31.LevelsR31.level3_L225
#print axioms ACResearch.Round31.LevelsR31.level3_L225_Q
