import ACResearch.Round39.CollapseIds

/-!
# Round 41, track `kfree`: periodic blindness of Q8 (shape 77) and Q9 (shape 78)

Report: `research/round-41-kfree.md` §4.  Shape 77: `W = zTTXtttZxTT`, Q8 roots `u = tzXTTTTZ`, `v = tzXTTTxTTTTZx`.
Shape 78: `W = zTTZxTTXttt`, Q9 roots `u = TZxTTXTzX`, `v = TZxTTTTTTz`.  (`z = x^K`.)

* `Q8_periodic` (any group `G`, any `K`, any `ρ : F₂ →* G` with `ρ(W) = 1`): if `ρ(x)^K = ρ(x)` (for instance
  `ρ(x)` of finite order dividing `K - 1`), then `ρ(u)` is conjugate to `ρ(v)⁻¹`.
* `Q9_periodic`: the same for Q9 when `ρ(x)^K = 1` (for instance `ρ(x)` of finite order dividing `K`).
* `Q8_K1_conj`, `Q9_K0_conj`: the collapses `u ~ v⁻¹` in `G_1` (Q8) and in `G_0` (Q9), as `QC` statements.

In both cases the specialised relator says `x y² x⁻¹ = y` (the group `G_1`, resp. `G_0`, is `BS(1,2)`), and the
conjugator is `y⁻¹¹`.  Consequence (report §4): no finite family of finite quotients separates Q8 (resp. Q9) for
every `K ≥ 2`: with `L` the lcm of the orders of `x` in the family, every member is blind at `K = L + 1`
(resp. `K = 2L`).  Axioms: see the `#print axioms` lines at the end.
-/

namespace ACResearch.Round41.KFreePeriodic

/-- close a group identity `a = b` through `a * b⁻¹ = 1` (avoids a normal-form gap of `group`, `y * y` vs `y ^ 2`) -/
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

/-- `x y⁻² x⁻¹ = y⁻¹` gives `x⁻¹ yⁿ x = y²ⁿ` -/
theorem bs_pow (X Y : G) (hA : X * Y⁻¹ * Y⁻¹ * X⁻¹ = Y⁻¹) (n : ℕ) : X⁻¹ * Y ^ n * X = Y ^ (2 * n) := by
  have h1 : X⁻¹ * Y * X = Y ^ 2 := by
    calc X⁻¹ * Y * X = X⁻¹ * (X * Y⁻¹ * Y⁻¹ * X⁻¹)⁻¹ * X := by rw [hA, inv_inv]
      _ = Y ^ 2 := by grp
  have e := conj_pow (a := X⁻¹) (b := Y) (i := n)
  rw [inv_inv] at e
  rw [← e, h1, ← pow_mul]

/-- Q8 with `x^K` replaced by `x`: the relator `x y⁻² x⁻¹ y³ x⁻¹ x y⁻²` forces `u ~ v⁻¹` (conjugator `y⁻¹¹`) -/
theorem Q8_core (X Y : G) (hW : X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y * X⁻¹ * X * Y⁻¹ * Y⁻¹ = 1) :
    ∃ k : G, k * (Y * X * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X⁻¹) * k⁻¹ =
      (Y * X * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X⁻¹ * X)⁻¹ := by
  have hA : X * Y⁻¹ * Y⁻¹ * X⁻¹ = Y⁻¹ := by
    calc X * Y⁻¹ * Y⁻¹ * X⁻¹ = (X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y * X⁻¹ * X * Y⁻¹ * Y⁻¹) * Y⁻¹ := by grp
      _ = Y⁻¹ := by rw [hW, one_mul]
  have h9 := bs_pow X Y hA 9
  refine ⟨(Y ^ 11)⁻¹, ?_⟩
  calc (Y ^ 11)⁻¹ * (Y * X * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X⁻¹) * (Y ^ 11)⁻¹⁻¹
      = (Y ^ 14)⁻¹ * (X⁻¹ * Y ^ 9 * X) * X⁻¹ * Y ^ 2 := by grp
    _ = (Y ^ 14)⁻¹ * Y ^ (2 * 9) * X⁻¹ * Y ^ 2 := by rw [h9]
    _ = (Y * X * X⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * X⁻¹ * X)⁻¹ := by grp

/-- Q9 with `x^K` replaced by `1`: the relator `y⁻² x y⁻² x⁻¹ y³` forces `u ~ v⁻¹` (conjugator `y⁻¹¹`) -/
theorem Q9_core (X Y : G) (hW : Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y = 1) :
    ∃ k : G, k * (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y⁻¹ * X⁻¹) * k⁻¹ =
      (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹)⁻¹ := by
  have hA : X * Y⁻¹ * Y⁻¹ * X⁻¹ = Y⁻¹ := by
    calc X * Y⁻¹ * Y⁻¹ * X⁻¹ = (Y * Y) * (Y⁻¹ * Y⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * Y) * (Y * Y * Y)⁻¹ := by grp
      _ = Y⁻¹ := by rw [hW]; grp
  have h10 := bs_pow X Y hA 10
  refine ⟨(Y ^ 11)⁻¹, ?_⟩
  calc (Y ^ 11)⁻¹ * (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * X⁻¹ * Y⁻¹ * X⁻¹) * (Y ^ 11)⁻¹⁻¹
      = (Y ^ 12)⁻¹ * (X * Y⁻¹ * Y⁻¹ * X⁻¹) * Y⁻¹ * (X⁻¹ * Y ^ 10 * X) * (Y ^ 6)⁻¹ *
          (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹)⁻¹ := by grp
    _ = (Y ^ 12)⁻¹ * Y⁻¹ * Y⁻¹ * Y ^ (2 * 10) * (Y ^ 6)⁻¹ *
          (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹)⁻¹ := by rw [hA, h10]
    _ = (Y⁻¹ * X * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹ * Y⁻¹)⁻¹ := by grp

/-- **Q8 is blind in every quotient with `x^K = x`** (every `K`, any group) -/
theorem Q8_periodic (K : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 K s77_W) = 1) (hK : ρ gx ^ K = ρ gx) :
    ∃ k : G, k * ρ (toF2 K q8_u) * k⁻¹ = (ρ (toF2 K q8_v))⁻¹ := by
  have eW : ρ (toF2 K s77_W) = ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gy * ρ gy * ρ gy * (ρ gx)⁻¹ * ρ gx *
      (ρ gy)⁻¹ * (ρ gy)⁻¹ := by
    simp only [toF2, ltrF2, s77_W, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  have eu : ρ (toF2 K q8_u) = ρ gy * ρ gx * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ := by
    simp only [toF2, ltrF2, q8_u, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  have ev : ρ (toF2 K q8_v) = ρ gy * ρ gx * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * (ρ gy)⁻¹ *
      (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gx := by
    simp only [toF2, ltrF2, q8_v, map_mul, map_inv, map_pow, mul_one, hK]
    grp
  rw [eu, ev]
  rw [eW] at hW
  exact Q8_core (ρ gx) (ρ gy) hW

/-- **Q9 is blind in every quotient with `x^K = 1`** (every `K`, any group) -/
theorem Q9_periodic (K : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 K s78_W) = 1) (hK : ρ gx ^ K = 1) :
    ∃ k : G, k * ρ (toF2 K q9_u) * k⁻¹ = (ρ (toF2 K q9_v))⁻¹ := by
  have eW : ρ (toF2 K s78_W) = (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gy * ρ gy * ρ gy := by
    simp only [toF2, ltrF2, s78_W, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  have eu : ρ (toF2 K q9_u) = (ρ gy)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ := by
    simp only [toF2, ltrF2, q9_u, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  have ev : ρ (toF2 K q9_v) = (ρ gy)⁻¹ * ρ gx * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gy)⁻¹ *
      (ρ gy)⁻¹ := by
    simp only [toF2, ltrF2, q9_v, map_mul, map_inv, map_pow, mul_one, one_mul, inv_one, hK]
    grp
  rw [eu, ev]
  rw [eW] at hW
  exact Q9_core (ρ gx) (ρ gy) hW

/-- **No finite family separates Q8**: in any quotient of `G_(L+1)` in which `x^L = 1` (for a family of finite
quotients: `L` = the lcm of the orders of `x`), `u ~ v⁻¹` -/
theorem Q8_blind_at_lcm (L : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 (L + 1) s77_W) = 1) (hL : ρ gx ^ L = 1) :
    ∃ k : G, k * ρ (toF2 (L + 1) q8_u) * k⁻¹ = (ρ (toF2 (L + 1) q8_v))⁻¹ :=
  Q8_periodic (L + 1) ρ hW (by rw [pow_succ, hL, one_mul])

/-- **No finite family separates Q9**: in any quotient of `G_(2L)` in which `x^L = 1`, `u ~ v⁻¹` -/
theorem Q9_blind_at_lcm (L : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 (2 * L) s78_W) = 1) (hL : ρ gx ^ L = 1) :
    ∃ k : G, k * ρ (toF2 (2 * L) q9_u) * k⁻¹ = (ρ (toF2 (2 * L) q9_v))⁻¹ :=
  Q9_periodic (2 * L) ρ hW (by rw [pow_mul', hL, one_pow])

end group

/-- **Q8 collapses at `K = 1`**: `u ~ v⁻¹` in `G_1 = ⟨x, y | W_1⟩` -/
theorem Q8_K1_conj : QC (toF2 1 s77_W) (toF2 1 q8_u) (toF2 1 q8_v) := by
  obtain ⟨k, hk⟩ := Q8_periodic 1 (QuotientGroup.mk' (NC (toF2 1 s77_W)))
    ((QuotientGroup.eq_one_iff _).mpr (W_mem _)) (pow_one _)
  obtain ⟨g, rfl⟩ := QuotientGroup.mk'_surjective (NC (toF2 1 s77_W)) k
  refine ⟨g, Or.inr ((QuotientGroup.eq_one_iff _).mp ?_)⟩
  have e := congrArg (· * QuotientGroup.mk' (NC (toF2 1 s77_W)) (toF2 1 q8_v)) hk
  simp only [inv_mul_cancel] at e
  rw [← e]
  simp

/-- **Q9 collapses at `K = 0`**: `u ~ v⁻¹` in `G_0 = ⟨x, y | W_0⟩` -/
theorem Q9_K0_conj : QC (toF2 0 s78_W) (toF2 0 q9_u) (toF2 0 q9_v) := by
  obtain ⟨k, hk⟩ := Q9_periodic 0 (QuotientGroup.mk' (NC (toF2 0 s78_W)))
    ((QuotientGroup.eq_one_iff _).mpr (W_mem _)) (pow_zero _)
  obtain ⟨g, rfl⟩ := QuotientGroup.mk'_surjective (NC (toF2 0 s78_W)) k
  refine ⟨g, Or.inr ((QuotientGroup.eq_one_iff _).mp ?_)⟩
  have e := congrArg (· * QuotientGroup.mk' (NC (toF2 0 s78_W)) (toF2 0 q9_v)) hk
  simp only [inv_mul_cancel] at e
  rw [← e]
  simp

end ACResearch.Round41.KFreePeriodic

#print axioms ACResearch.Round41.KFreePeriodic.Q8_periodic
#print axioms ACResearch.Round41.KFreePeriodic.Q9_periodic
#print axioms ACResearch.Round41.KFreePeriodic.Q8_K1_conj
#print axioms ACResearch.Round41.KFreePeriodic.Q9_K0_conj
#print axioms ACResearch.Round41.KFreePeriodic.Q8_blind_at_lcm
#print axioms ACResearch.Round41.KFreePeriodic.Q9_blind_at_lcm
