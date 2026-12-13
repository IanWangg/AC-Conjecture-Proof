/-
Round 25, towers track: the algebraic core of Proposition 3.1 of research/round-25-towers.md.

For a 2×2 matrix A over a commutative ring with det A = 1 (Cayley–Hamilton: A² = tr(A)·A − I):
* tr A = 0  →  A² = −I, so A has order dividing 2 in PSL₂;
* tr A = 1  →  A³ = −I, so A has order dividing 3 in PSL₂.
Hence every marked PSL₂(R)-quotient of F(x,y) with tr φ(x) ∈ {0, 1} factors through ⟨x,y | x²⟩ or
⟨x,y | x³⟩, and AC distances there are bounded by the distances in those free products.
No `sorry`, no `native_decide`.
-/
import Mathlib

namespace ACResearch.Round25.TowersElliptic

open Matrix

variable {R : Type*} [CommRing R]

/-- Cayley–Hamilton for 2×2 matrices, in the form A·A = tr(A)•A − det(A)•1. -/
theorem mul_self_eq (A : Matrix (Fin 2) (Fin 2) R) :
    A * A = A.trace • A - A.det • (1 : Matrix (Fin 2) (Fin 2) R) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;> ring

/-- Trace 0 and determinant 1: A² = −1. -/
theorem mul_self_eq_neg_one_of_trace_zero (A : Matrix (Fin 2) (Fin 2) R)
    (hd : A.det = 1) (ht : A.trace = 0) : A * A = -1 := by
  rw [mul_self_eq, hd, ht]
  simp

/-- Trace 1 and determinant 1: A³ = −1. -/
theorem cube_eq_neg_one_of_trace_one (A : Matrix (Fin 2) (Fin 2) R)
    (hd : A.det = 1) (ht : A.trace = 1) : A * A * A = -1 := by
  have h : A * A = A - 1 := by
    rw [mul_self_eq, hd, ht]
    simp
  rw [h, sub_mul, one_mul, h]
  abel

/-- The same statements in the special linear group: the square (resp. cube) is central (= −1). -/
theorem sl2_sq_eq_neg_one_of_trace_zero (A : Matrix.SpecialLinearGroup (Fin 2) R)
    (ht : (A : Matrix (Fin 2) (Fin 2) R).trace = 0) :
    ((A * A : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1 := by
  rw [Matrix.SpecialLinearGroup.coe_mul]
  exact mul_self_eq_neg_one_of_trace_zero _ A.2 ht

theorem sl2_cube_eq_neg_one_of_trace_one (A : Matrix.SpecialLinearGroup (Fin 2) R)
    (ht : (A : Matrix (Fin 2) (Fin 2) R).trace = 1) :
    ((A * A * A : Matrix.SpecialLinearGroup (Fin 2) R) : Matrix (Fin 2) (Fin 2) R) = -1 := by
  rw [Matrix.SpecialLinearGroup.coe_mul, Matrix.SpecialLinearGroup.coe_mul]
  exact cube_eq_neg_one_of_trace_one _ A.2 ht

end ACResearch.Round25.TowersElliptic
