import ACResearch.Round39.CollapseIds
import ACResearch.Round32.ConjSL2

/-!
# Round 41, track `kfree`: why SL(2) is blind on question Q85 (shape 7, `C2`/`C5`), for every `K`

Report: `research/round-41-kfree.md` §3.  Shape 7: `W = zTTXttZxTTXtt`, roots `u = TTXttXTZZx` (`C2`),
`v = TTxtttZZxx` (`C5`).  Write `c = x`, `b = y⁻² x y²`, `z₀ = x^(2K-1)` (here `x^K x^K x⁻¹`).

* `Q85_conj_core` / `Q85_conj_of_central` (any group `G`, any `ρ : F₂ →* G`): if `ρ(z₀)` is central and
  `ρ(z₀)² = 1`, then `ρ(u)` is conjugate to `ρ(v)⁻¹` (conjugator `ρ(b) ρ(z₀)`).  The words satisfy
  `u = b⁻¹ c⁻¹ y⁻¹ z₀⁻¹` and `v = b y z₀⁻¹ c` exactly in `F₂`.
* `z0_comm_b`: if `ρ(W) = 1` then `ρ(z₀)` commutes with `ρ(b)` (`z₀` is central in `H = ⟨c, b⟩`, the torus-knot group
  `T(2, 2K-1)`).
* `Q85_trace_eq` (SL(2, ℂ), every `K`): if `ρ(W) = 1`, `ρ(x)` is diagonal with distinct eigenvalues and
  `ρ(b)₀₁ ≠ 0` (so `ρ|_H` is irreducible), then `ρ(z₀) = ±1` (Schur, done by hand on entries) and
  `tr ρ(u) = tr ρ(v)`.  This is the trace identity behind the SL(2)-blindness of Q85.

The separation of Q85 for every `K` is by Bass–Serre theory (report §2), not in Lean.  Axioms: see the `#print axioms` lines at the end.
-/

namespace ACResearch.Round41.KFreeQ85

/-- close a group identity `a = b` through `a * b⁻¹ = 1` (avoids a normal-form gap of `group`, `y * y` vs `y ^ 2`) -/
macro "grp" : tactic => `(tactic| (apply mul_inv_eq_one.mp; group))

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds
open Matrix

/-- the shape-7 relator `zTTXttZxTTXtt` -/
def s7_W : List Ltr := [.z, .T, .T, .X, .t, .t, .Z, .x, .T, .T, .X, .t, .t]
/-- root of the shape-7 component `C2` (`TTXttXTZZx`) -/
def q85_u : List Ltr := [.T, .T, .X, .t, .t, .X, .T, .Z, .Z, .x]
/-- root of the shape-7 component `C5` (`TTxtttZZxx`) -/
def q85_v : List Ltr := [.T, .T, .x, .t, .t, .t, .Z, .Z, .x, .x]

section group

variable {G : Type*} [Group G]

/-- the conjugacy in any group in which `z₀` maps to a central involution -/
theorem Q85_conj_core (K : ℕ) (X Y : G) (hc : ∀ g : G, (X ^ K * X ^ K * X⁻¹) * g = g * (X ^ K * X ^ K * X⁻¹))
    (h2 : (X ^ K * X ^ K * X⁻¹) * (X ^ K * X ^ K * X⁻¹) = 1) :
    ((Y⁻¹ * Y⁻¹ * X * Y * Y) * (X ^ K * X ^ K * X⁻¹)) *
        (Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * X⁻¹ * Y⁻¹ * (X ^ K)⁻¹ * (X ^ K)⁻¹ * X) *
        ((Y⁻¹ * Y⁻¹ * X * Y * Y) * (X ^ K * X ^ K * X⁻¹))⁻¹ =
      (Y⁻¹ * Y⁻¹ * X * Y * Y * Y * (X ^ K)⁻¹ * (X ^ K)⁻¹ * X * X)⁻¹ := by
  set Z := X ^ K * X ^ K * X⁻¹ with hZ
  set B := Y⁻¹ * Y⁻¹ * X * Y * Y with hB
  have hU : Y⁻¹ * Y⁻¹ * X⁻¹ * Y * Y * X⁻¹ * Y⁻¹ * (X ^ K)⁻¹ * (X ^ K)⁻¹ * X = B⁻¹ * X⁻¹ * Y⁻¹ * Z⁻¹ := by
    rw [hZ, hB]; grp
  have hV : Y⁻¹ * Y⁻¹ * X * Y * Y * Y * (X ^ K)⁻¹ * (X ^ K)⁻¹ * X * X = B * Y * Z⁻¹ * X := by
    rw [hZ, hB]; grp
  have hZi : Z⁻¹ = Z := inv_eq_of_mul_eq_one_right h2
  rw [hU, hV, hZi]
  calc B * Z * (B⁻¹ * X⁻¹ * Y⁻¹ * Z) * (B * Z)⁻¹ = B * (Z * B⁻¹) * X⁻¹ * Y⁻¹ * (Z * Z⁻¹) * B⁻¹ := by grp
    _ = B * (B⁻¹ * Z) * X⁻¹ * Y⁻¹ * B⁻¹ := by rw [hc B⁻¹, mul_inv_cancel, mul_one]
    _ = Z * X⁻¹ * Y⁻¹ * B⁻¹ := by grp
    _ = X⁻¹ * Z * Y⁻¹ * B⁻¹ := by rw [hc X⁻¹]
    _ = X⁻¹ * Z⁻¹ * Y⁻¹ * B⁻¹ := by rw [hZi]
    _ = (B * Y * Z * X)⁻¹ := by grp

theorem rho_u (K : ℕ) (ρ : F2 →* G) : ρ (toF2 K q85_u) =
    (ρ gy)⁻¹ * (ρ gy)⁻¹ * (ρ gx)⁻¹ * ρ gy * ρ gy * (ρ gx)⁻¹ * (ρ gy)⁻¹ * (ρ gx ^ K)⁻¹ * (ρ gx ^ K)⁻¹ * ρ gx := by
  simp only [toF2, ltrF2, q85_u, map_mul, map_inv, map_pow, mul_one]
  grp

theorem rho_v (K : ℕ) (ρ : F2 →* G) : ρ (toF2 K q85_v) =
    (ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * ρ gy * ρ gy * ρ gy * (ρ gx ^ K)⁻¹ * (ρ gx ^ K)⁻¹ * ρ gx * ρ gx := by
  simp only [toF2, ltrF2, q85_v, map_mul, map_inv, map_pow, mul_one]
  grp

/-- **Q85 in any group**: if `ρ(z₀) = ρ(x)^(2K-1)` is a central involution, `ρ(u) ~ ρ(v)⁻¹` -/
theorem Q85_conj_of_central (K : ℕ) (ρ : F2 →* G)
    (hc : ∀ g : G, (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) * g = g * (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹))
    (h2 : (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) * (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) = 1) :
    ∃ k : G, k * ρ (toF2 K q85_u) * k⁻¹ = (ρ (toF2 K q85_v))⁻¹ := by
  refine ⟨((ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * ρ gy * ρ gy) * (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹), ?_⟩
  rw [rho_u, rho_v]
  exact Q85_conj_core K (ρ gx) (ρ gy) hc h2

/-- the relator: `ρ(W) = 1` makes `ρ(z₀)` commute with `ρ(b)`, `b = y⁻² x y²` -/
theorem z0_comm_b (K : ℕ) (ρ : F2 →* G) (hW : ρ (toF2 K s7_W) = 1) :
    (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) * ((ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * ρ gy * ρ gy) =
      ((ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * ρ gy * ρ gy) * (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) := by
  set X := ρ gx
  set Y := ρ gy
  set B := Y⁻¹ * Y⁻¹ * X * Y * Y with hB
  -- ρ(W) = X^K B⁻¹ (X^K)⁻¹ X B⁻¹ = 1, i.e. X^K = B (X⁻¹ X^K) B
  have hW' : X ^ K * B⁻¹ * (X ^ K)⁻¹ * X * B⁻¹ = 1 := by
    rw [← hW, hB]
    simp only [toF2, ltrF2, s7_W, map_mul, map_inv, map_pow, mul_one, X, Y]
    grp
  have key : X ^ K = B * ((X ^ K)⁻¹ * X)⁻¹ * B := by
    have h := hW'
    calc X ^ K = (X ^ K * B⁻¹ * (X ^ K)⁻¹ * X * B⁻¹) * (B * ((X ^ K)⁻¹ * X)⁻¹ * B) := by grp
      _ = B * ((X ^ K)⁻¹ * X)⁻¹ * B := by rw [h, one_mul]
  -- z₀ = X^K X^K X⁻¹ = (B E)(B E) with E = X^(K-1) = ((X^K)⁻¹ X)⁻¹
  have hz : X ^ K * X ^ K * X⁻¹ = (B * ((X ^ K)⁻¹ * X)⁻¹) * (B * ((X ^ K)⁻¹ * X)⁻¹) := by
    calc X ^ K * X ^ K * X⁻¹ = X ^ K * (X ^ K * X⁻¹) := by grp
      _ = (B * ((X ^ K)⁻¹ * X)⁻¹ * B) * (X ^ K * X⁻¹) := by rw [← key]
      _ = (B * ((X ^ K)⁻¹ * X)⁻¹) * (B * ((X ^ K)⁻¹ * X)⁻¹) := by grp
  have hz' : X ^ K * X ^ K * X⁻¹ = (((X ^ K)⁻¹ * X)⁻¹ * B) * (((X ^ K)⁻¹ * X)⁻¹ * B) := by
    calc X ^ K * X ^ K * X⁻¹ = (X ^ K * X⁻¹) * X ^ K := by grp
      _ = (X ^ K * X⁻¹) * (B * ((X ^ K)⁻¹ * X)⁻¹ * B) := by rw [← key]
      _ = (((X ^ K)⁻¹ * X)⁻¹ * B) * (((X ^ K)⁻¹ * X)⁻¹ * B) := by grp
  calc (X ^ K * X ^ K * X⁻¹) * B = (B * ((X ^ K)⁻¹ * X)⁻¹) * (B * ((X ^ K)⁻¹ * X)⁻¹) * B := by rw [hz]
    _ = B * ((((X ^ K)⁻¹ * X)⁻¹ * B) * (((X ^ K)⁻¹ * X)⁻¹ * B)) := by grp
    _ = B * (X ^ K * X ^ K * X⁻¹) := by rw [← hz']

end group

section sl2

open ACResearch.Round32.ConjSL2

abbrev SL2 := SpecialLinearGroup (Fin 2) ℂ

/-- Schur's lemma by hand: a determinant-one matrix commuting with a diagonal matrix with distinct entries and with a
matrix whose `(0,1)` entry is non-zero is scalar, hence central, and its square is `1` -/
theorem scalar_of_comm (Z X B : SL2) (hX01 : (X : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 0)
    (hX10 : (X : Matrix (Fin 2) (Fin 2) ℂ) 1 0 = 0)
    (hX : (X : Matrix (Fin 2) (Fin 2) ℂ) 0 0 ≠ (X : Matrix (Fin 2) (Fin 2) ℂ) 1 1)
    (hB : (B : Matrix (Fin 2) (Fin 2) ℂ) 0 1 ≠ 0) (hZX : Z * X = X * Z) (hZB : Z * B = B * Z) :
    (∀ g : SL2, Z * g = g * Z) ∧ Z * Z = 1 := by
  have mX : (Z : Matrix (Fin 2) (Fin 2) ℂ) * (X : Matrix (Fin 2) (Fin 2) ℂ) =
      (X : Matrix (Fin 2) (Fin 2) ℂ) * (Z : Matrix (Fin 2) (Fin 2) ℂ) := by
    simpa using congrArg (fun M : SL2 => (M : Matrix (Fin 2) (Fin 2) ℂ)) hZX
  have mB : (Z : Matrix (Fin 2) (Fin 2) ℂ) * (B : Matrix (Fin 2) (Fin 2) ℂ) =
      (B : Matrix (Fin 2) (Fin 2) ℂ) * (Z : Matrix (Fin 2) (Fin 2) ℂ) := by
    simpa using congrArg (fun M : SL2 => (M : Matrix (Fin 2) (Fin 2) ℂ)) hZB
  have e01 := congrFun (congrFun mX 0) 1
  have e10 := congrFun (congrFun mX 1) 0
  have f01 := congrFun (congrFun mB 0) 1
  simp only [Matrix.mul_apply, Fin.sum_univ_two, hX01, hX10] at e01 e10 f01
  have hd := Z.2
  rw [Matrix.det_fin_two] at hd
  have hsub : (X : Matrix (Fin 2) (Fin 2) ℂ) 0 0 - (X : Matrix (Fin 2) (Fin 2) ℂ) 1 1 ≠ 0 := sub_ne_zero.mpr hX
  have h01 : (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 0 := by
    have : (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 1 *
        ((X : Matrix (Fin 2) (Fin 2) ℂ) 0 0 - (X : Matrix (Fin 2) (Fin 2) ℂ) 1 1) = 0 := by
      linear_combination -e01
    rcases mul_eq_zero.mp this with h | h
    · exact h
    · exact absurd h hsub
  have h10 : (Z : Matrix (Fin 2) (Fin 2) ℂ) 1 0 = 0 := by
    have : (Z : Matrix (Fin 2) (Fin 2) ℂ) 1 0 *
        ((X : Matrix (Fin 2) (Fin 2) ℂ) 0 0 - (X : Matrix (Fin 2) (Fin 2) ℂ) 1 1) = 0 := by
      linear_combination e10
    rcases mul_eq_zero.mp this with h | h
    · exact h
    · exact absurd h hsub
  have h0011 : (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (Z : Matrix (Fin 2) (Fin 2) ℂ) 1 1 := by
    have : ((Z : Matrix (Fin 2) (Fin 2) ℂ) 0 0 - (Z : Matrix (Fin 2) (Fin 2) ℂ) 1 1) *
        (B : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 0 := by
      rw [h01] at f01; linear_combination f01
    rcases mul_eq_zero.mp this with h | h
    · exact sub_eq_zero.mp h
    · exact absurd h hB
  have hsq : (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 0 * (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = 1 := by
    rw [h01, h10, ← h0011] at hd; linear_combination hd
  have hZm : (Z : Matrix (Fin 2) (Fin 2) ℂ) =
      (Z : Matrix (Fin 2) (Fin 2) ℂ) 0 0 • (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    ext i j
    fin_cases i <;> fin_cases j
    · simp
    · simp [h01]
    · simp [h10]
    · simp [h0011]
  obtain ⟨μ, hμ, hμ2⟩ : ∃ μ : ℂ, (Z : Matrix (Fin 2) (Fin 2) ℂ) = μ • (1 : Matrix (Fin 2) (Fin 2) ℂ) ∧
      μ * μ = 1 := ⟨_, hZm, hsq⟩
  constructor
  · intro g
    ext i j
    simp [hμ]
  · have h1 : (Z : Matrix (Fin 2) (Fin 2) ℂ) * (Z : Matrix (Fin 2) (Fin 2) ℂ) = 1 := by
      rw [hμ, Matrix.smul_mul, Matrix.one_mul, smul_smul, hμ2, one_smul]
    exact Subtype.ext h1

/-- **The SL(2) trace identity of Q85, every `K`**: for every representation `ρ : F₂ → SL(2, ℂ)` with `ρ(W) = 1` in
which `ρ(x)` is diagonal with distinct eigenvalues and `ρ(b)₀₁ ≠ 0` (`b = y⁻² x y²`), `tr ρ(u) = tr ρ(v)`. -/
theorem Q85_trace_eq (K : ℕ) (ρ : F2 →* SL2) (hW : ρ (toF2 K s7_W) = 1)
    (hX01 : ((ρ gx : SL2) : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 0)
    (hX10 : ((ρ gx : SL2) : Matrix (Fin 2) (Fin 2) ℂ) 1 0 = 0)
    (hX : ((ρ gx : SL2) : Matrix (Fin 2) (Fin 2) ℂ) 0 0 ≠ ((ρ gx : SL2) : Matrix (Fin 2) (Fin 2) ℂ) 1 1)
    (hB : (((ρ gy)⁻¹ * (ρ gy)⁻¹ * ρ gx * ρ gy * ρ gy : SL2) : Matrix (Fin 2) (Fin 2) ℂ) 0 1 ≠ 0) :
    trace ((ρ (toF2 K q85_u) : SL2) : Matrix (Fin 2) (Fin 2) ℂ) =
      trace ((ρ (toF2 K q85_v) : SL2) : Matrix (Fin 2) (Fin 2) ℂ) := by
  have hZX : (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) * ρ gx = ρ gx * (ρ gx ^ K * ρ gx ^ K * (ρ gx)⁻¹) := by grp
  obtain ⟨hc, h2⟩ := scalar_of_comm _ _ _ hX01 hX10 hX hB hZX (z0_comm_b K ρ hW)
  obtain ⟨k, hk⟩ := Q85_conj_of_central K ρ hc h2
  rw [← trace_conj k (ρ (toF2 K q85_u)), hk, trace_inv]

end sl2

end ACResearch.Round41.KFreeQ85

#print axioms ACResearch.Round41.KFreeQ85.Q85_conj_of_central
#print axioms ACResearch.Round41.KFreeQ85.z0_comm_b
#print axioms ACResearch.Round41.KFreeQ85.Q85_trace_eq
