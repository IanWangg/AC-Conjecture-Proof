import ACResearch.Round39.CollapseIds

/-!
# Round 42, track `kfree`: Q8 and Q9 are blind at both `x^K = 1` and `x^K = x`

Report: `research/round-42-kfree.md` §3.  Round 41 (`ACResearch.Round41.KFreePeriodic`) proved that Q8 is blind in
every quotient with `x^K = x` and Q9 in every quotient with `x^K = 1` (the specialised relator is `BS(1,2)`).
Here the two remaining specialisations are added:

* Q8 with `x^K = 1`: the relator `zTTXtttZxTT` becomes `y⁻² x⁻¹ y³ x y⁻²`, i.e. `x⁻¹ y³ x = y⁴` (`BS(3,4)`);
* Q9 with `x^K = x`: the relator `zTTZxTTXttt` becomes `x y⁻⁴ x⁻¹ y³`, i.e. again `x⁻¹ y³ x = y⁴`.

In `BS(3,4)` every element `x⁻¹ yᵃ` is conjugate to every `x⁻¹ yᵇ` (`y⁴ᵐ x⁻¹ yᵃ y⁻⁴ᵐ = x⁻¹ yᵃ⁻ᵐ`); in both cases
the conjugator is `y⁻⁴¹`.  Consequence: in any quotient in which the order of `x` divides `L`, both questions are
blind at every `K ≡ 0` and every `K ≡ 1 (mod L)` (`Q8_blind_mod0`, `Q9_blind_mod1`, with Round 41's `Q8_blind_at_lcm`, `Q9_blind_at_lcm`).

The word lists are copied verbatim from `ACResearch.Round41.KFreePeriodic` (Round 40 question data).
-/

namespace ACResearch.Round42.KFreePeriodic2

/-- close a group identity `a = b` through `a * b⁻¹ = 1` -/
macro "grp" : tactic => `(tactic| (apply mul_inv_eq_one.mp; group))

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds

/-- the shape-77 relator `zTTXtttZxTT` -/
def s77_W : List Ltr := [.z, .T, .T, .X, .t, .t, .t, .Z, .x, .T, .T]
/-- Q8, root `u = tzXTTTTZ` -/
def q8_u : List Ltr := [.t, .z, .X, .T, .T, .T, .T, .Z]
/-- Q8, root `v = tzXTTTxTTTTZx` -/
def q8_v : List Ltr := [.t, .z, .X, .T, .T, .T, .x, .T, .T, .T, .T, .Z, .x]
/-- the shape-78 relator `zTTZxTTXttt` -/
def s78_W : List Ltr := [.z, .T, .T, .Z, .x, .T, .T, .X, .t, .t, .t]
/-- Q9, root `u = TZxTTXTzX` -/
def q9_u : List Ltr := [.T, .Z, .x, .T, .T, .X, .T, .z, .X]
/-- Q9, root `v = TZxTTTTTTz` -/
def q9_v : List Ltr := [.T, .Z, .x, .T, .T, .T, .T, .T, .T, .z]

section group

variable {G : Type*} [Group G]

/-- `x⁻¹ y³ x = y⁴` gives `x⁻¹ y³ⁿ x = y⁴ⁿ` -/
theorem bs34_pow (X Y : G) (h : X⁻¹ * Y ^ 3 * X = Y ^ 4) (n : ℕ) : X⁻¹ * Y ^ (3 * n) * X = Y ^ (4 * n) := by
  have e := conj_pow (a := X⁻¹) (b := Y ^ 3) (i := n)
  rw [inv_inv] at e
  rw [pow_mul, ← e, h, ← pow_mul]

/-- **Q8 with `x^K = 1`** (relator `y⁻² x⁻¹ y³ x y⁻²`, `BS(3,4)`): `u ~ v⁻¹` with conjugator `y⁻⁴¹` -/
theorem Q8_core0 (X Y : G) (hW : Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y * X * Y⁻¹ * Y⁻¹ = 1) :
    ∃ k : G, k * (Y * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹) * k⁻¹ =
      (Y * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X)⁻¹ := by
  have h : X⁻¹ * Y ^ 3 * X = Y ^ 4 := by
    calc X⁻¹ * Y ^ 3 * X = (Y * Y) * (Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y * X * Y⁻¹ * Y⁻¹) * (Y * Y) := by grp
      _ = Y ^ 4 := by rw [hW]; grp
  have h10 := bs34_pow X Y h 10
  refine ⟨(Y ^ 41)⁻¹, ?_⟩
  calc (Y ^ 41)⁻¹ * (Y * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹) * (Y ^ 41)⁻¹⁻¹
      = (Y ^ (4 * 10))⁻¹ * X⁻¹ * Y ^ 37 := by grp
    _ = (X⁻¹ * Y ^ (3 * 10) * X)⁻¹ * X⁻¹ * Y ^ 37 := by rw [h10]
    _ = X⁻¹ * Y ^ 4 * (Y ^ 4) * Y⁻¹ := by grp
    _ = X⁻¹ * Y ^ 4 * (X⁻¹ * Y ^ 3 * X) * Y⁻¹ := by rw [h]
    _ = (Y * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X)⁻¹ := by grp

/-- **Q9 with `x^K = x`** (relator `x y⁻² x⁻¹ x y⁻² x⁻¹ y³`, `BS(3,4)`): `u ~ v⁻¹` with conjugator `y⁻⁴¹` -/
theorem Q9_core1 (X Y : G) (hW : X * Y⁻¹ * Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y = 1) :
    ∃ k : G, k * (Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y⁻¹ * X * X⁻¹) * k⁻¹ =
      (Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X)⁻¹ := by
  have h : X⁻¹ * Y ^ 3 * X = Y ^ 4 := by
    calc X⁻¹ * Y ^ 3 * X = Y ^ 4 * X⁻¹ * (X * Y⁻¹ * Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y) * X := by grp
      _ = Y ^ 4 := by rw [hW]; grp
  have h11 := bs34_pow X Y h 11
  refine ⟨(Y ^ 41)⁻¹, ?_⟩
  calc (Y ^ 41)⁻¹ * (Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y⁻¹ * X * X⁻¹) * (Y ^ 41)⁻¹⁻¹
      = (Y ^ (4 * 11))⁻¹ * X⁻¹ * Y ^ 40 := by grp
    _ = (X⁻¹ * Y ^ (3 * 11) * X)⁻¹ * X⁻¹ * Y ^ 40 := by rw [h11]
    _ = (Y⁻¹ * X⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X)⁻¹ := by grp

/-- **Q8 is blind in every quotient with `x^K = 1`** (every `K`, any group) -/
theorem Q8_periodic0 (K : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 K s77_W) = 1) (hK : ρ gx ^ K = 1) :
    ∃ k : G, k * ρ (toF2 K q8_u) * k⁻¹ = (ρ (toF2 K q8_v))⁻¹ := by
  have eW : ρ (toF2 K s77_W) = (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gy * ρ gy * ρ gy * ρ gx * (ρ gy)⁻¹ *
      (ρ gy)⁻¹ := by
    simp only [toF2, ltrF2, s77_W, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  have eu : ρ (toF2 K q8_u) = ρ gy * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ := by
    simp only [toF2, ltrF2, q8_u, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  have ev : ρ (toF2 K q8_v) = ρ gy * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * (ρ gy)⁻¹ *
      (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx := by
    simp only [toF2, ltrF2, q8_v, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  rw [eu, ev]
  rw [eW] at hW
  exact Q8_core0 (ρ gx) (ρ gy) hW

/-- **Q9 is blind in every quotient with `x^K = x`** (every `K`, any group) -/
theorem Q9_periodic1 (K : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 K s78_W) = 1) (hK : ρ gx ^ K = ρ gx) :
    ∃ k : G, k * ρ (toF2 K q9_u) * k⁻¹ = (ρ (toF2 K q9_v))⁻¹ := by
  have eW : ρ (toF2 K s78_W) = ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ *
      ρ gy * ρ gy * ρ gy := by
    simp only [toF2, ltrF2, s78_W, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  have eu : ρ (toF2 K q9_u) = (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * (ρ gy)⁻¹ * ρ gx *
      (ρ gx)⁻¹ := by
    simp only [toF2, ltrF2, q9_u, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  have ev : ρ (toF2 K q9_v) = (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ *
      (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx := by
    simp only [toF2, ltrF2, q9_v, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  rw [eu, ev]
  rw [eW] at hW
  exact Q9_core1 (ρ gx) (ρ gy) hW

/-- **Q8 is blind at `K ≡ 0 (mod L)`** in any quotient where `x^L = 1` -/
theorem Q8_blind_mod0 (L m : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 (L * m) s77_W) = 1) (hL : ρ gx ^ L = 1) :
    ∃ k : G, k * ρ (toF2 (L * m) q8_u) * k⁻¹ = (ρ (toF2 (L * m) q8_v))⁻¹ :=
  Q8_periodic0 (L * m) ρ hW (by rw [pow_mul, hL, one_pow])

/-- **Q9 is blind at `K ≡ 1 (mod L)`** in any quotient where `x^L = 1` -/
theorem Q9_blind_mod1 (L m : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 (L * m + 1) s78_W) = 1) (hL : ρ gx ^ L = 1) :
    ∃ k : G, k * ρ (toF2 (L * m + 1) q9_u) * k⁻¹ = (ρ (toF2 (L * m + 1) q9_v))⁻¹ :=
  Q9_periodic1 (L * m + 1) ρ hW (by rw [pow_succ, pow_mul, hL, one_pow, one_mul])

end group

/-- **Q8 collapses at `K = 0`**: `u ~ v⁻¹` in `G_0 = BS(3,4)` -/
theorem Q8_K0_conj : QC (toF2 0 s77_W) (toF2 0 q8_u) (toF2 0 q8_v) := by
  obtain ⟨k, hk⟩ := Q8_periodic0 0 (QuotientGroup.mk' (NC (toF2 0 s77_W)))
    ((QuotientGroup.eq_one_iff _).mpr (W_mem _)) (pow_zero _)
  obtain ⟨g, rfl⟩ := QuotientGroup.mk'_surjective (NC (toF2 0 s77_W)) k
  refine ⟨g, Or.inr ((QuotientGroup.eq_one_iff _).mp ?_)⟩
  have e := congrArg (· * QuotientGroup.mk' (NC (toF2 0 s77_W)) (toF2 0 q8_v)) hk
  simp only [inv_mul_cancel] at e
  rw [← e]
  simp

/-- **Q9 collapses at `K = 1`**: `u ~ v⁻¹` in `G_1 = BS(3,4)` (shape 78) -/
theorem Q9_K1_conj : QC (toF2 1 s78_W) (toF2 1 q9_u) (toF2 1 q9_v) := by
  obtain ⟨k, hk⟩ := Q9_periodic1 1 (QuotientGroup.mk' (NC (toF2 1 s78_W)))
    ((QuotientGroup.eq_one_iff _).mpr (W_mem _)) (pow_one _)
  obtain ⟨g, rfl⟩ := QuotientGroup.mk'_surjective (NC (toF2 1 s78_W)) k
  refine ⟨g, Or.inr ((QuotientGroup.eq_one_iff _).mp ?_)⟩
  have e := congrArg (· * QuotientGroup.mk' (NC (toF2 1 s78_W)) (toF2 1 q9_v)) hk
  simp only [inv_mul_cancel] at e
  rw [← e]
  simp

end ACResearch.Round42.KFreePeriodic2

#print axioms ACResearch.Round42.KFreePeriodic2.Q8_periodic0
#print axioms ACResearch.Round42.KFreePeriodic2.Q9_periodic1
#print axioms ACResearch.Round42.KFreePeriodic2.Q8_blind_mod0
#print axioms ACResearch.Round42.KFreePeriodic2.Q9_blind_mod1
#print axioms ACResearch.Round42.KFreePeriodic2.Q8_K0_conj
#print axioms ACResearch.Round42.KFreePeriodic2.Q9_K1_conj
