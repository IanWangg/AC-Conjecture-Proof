import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases

/-!
# Round 45, track en: the n-uniform algebraic cores of Theorem U's inputs (research/round-45-en.md §2)

Matrix convention of the programme: `(a, b, c, d) = [[a, b], [c, d]]`, `μ(σ)` has columns `ab(σ x)`, `ab(σ y)`.

* `reflection_formula` — Round 44 §1.3: for `φ = (y ↦ x^{-b} y)`, `μ(φ) = [[1, -b], [0, 1]]` and
  `B₀ = [[1, -(a - b)], [0, -1]]` (the hidden reflection of `x^{a-b} y²`) satisfy `B₀ μ(φ) = μ(φ) [[1, -(a+b)], [0, -1]]`,
  i.e. the hidden reflection of `x^a y x^b y` in its own frame depends on `a + b` only (stated without inverses).
* `torus_famtest_big`, `torus_famtest_five`, `frame_big_invol` — §2.2: the family-test elements of the two torus classes of the
  E(n) closure: frame `F = [[1, -n], [0, -1]]` of the class `x^{2n-1} y²` (Round 40 §2.2) and `F = [[1, -3], [0, -1]]` of `x⁵y²`;
  `F⁻¹ = F` and `F B₀ F⁻¹ = [[1, -1], [0, -1]]` for every integer `n` (an element of D), with `B₀ = [[1, -(2n-1)], [0, -1]]`
  resp. `[[1, -5], [0, -1]]`; `F (-1) F⁻¹ = -1` is trivial.  So these elements are the same matrix for every n.
* `t25_margin`, `t25_margin_eq`, `t25_margin_c2` — the T(2,5) Lemma E margin (§2.1, §1.6): bound `18 n - 23` (computed, junction certificates)
  minus the cap `L = 2 n + 22` equals `16 n - 45 > 0` for every `n ≥ 3` (in particular for `n ≥ 12`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round45.EnTorus

/-- `M a b c d = [[a, b], [c, d]]` over `ℤ`. -/
def M (a b c d : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![a, b; c, d]

theorem M_mul (a b c d e f g h : ℤ) :
    M a b c d * M e f g h = M (a * e + b * g) (a * f + b * h) (c * e + d * g) (c * f + d * h) := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [M, Matrix.mul_apply, Fin.sum_univ_two]

theorem M_one : M 1 0 0 1 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> rfl

/-- Round 44's reflection formula, without inverses. -/
theorem reflection_formula (a b : ℤ) :
    M 1 (-(a - b)) 0 (-1) * M 1 (-b) 0 1 = M 1 (-b) 0 1 * M 1 (-(a + b)) 0 (-1) := by
  rw [M_mul, M_mul]
  congr 1 <;> ring

/-- The frame `[[1, -n], [0, -1]]` of the torus class `x^{2n-1} y²` is an involution. -/
theorem frame_big_invol (n : ℤ) : M 1 (-n) 0 (-1) * M 1 (-n) 0 (-1) = 1 := by
  rw [M_mul, ← M_one]
  congr 1 <;> ring

/-- Family-test element of the torus class `x^{2n-1} y²`: constant in `n`. -/
theorem torus_famtest_big (n : ℤ) :
    M 1 (-n) 0 (-1) * M 1 (-(2 * n - 1)) 0 (-1) * M 1 (-n) 0 (-1) = M 1 (-1) 0 (-1) := by
  rw [M_mul, M_mul]
  congr 1 <;> ring

/-- The frame `[[1, -3], [0, -1]]` of the torus class `x⁵y²` is an involution, and its family-test element is
`[[1, -1], [0, -1]]`. -/
theorem torus_famtest_five :
    M 1 (-3) 0 (-1) * M 1 (-3) 0 (-1) = 1 ∧
      M 1 (-3) 0 (-1) * M 1 (-5) 0 (-1) * M 1 (-3) 0 (-1) = M 1 (-1) 0 (-1) := by
  constructor
  · rw [M_mul, ← M_one]; norm_num
  · rw [M_mul, M_mul]; norm_num

/-- The T(2,5) margin: `(18 n - 23) - (2 n + 22) = 16 n - 45`. -/
theorem t25_margin_eq (n : ℤ) : (18 * n - 23) - (2 * n + 22) = 16 * n - 45 := by ring

/-- The T(2,5) Lemma E bound `18 n - 23` exceeds the cap `2 n + 22` for every `n ≥ 3`. -/
theorem t25_margin (n : ℤ) (h : 3 ≤ n) : 2 * n + 22 < 18 * n - 23 := by linarith

/-- The same at the raised cap `L = 2 n + 24` of the closures `Cl(n, 2)` (§1.6): margin `16 n - 47 > 0` for `n ≥ 3`. -/
theorem t25_margin_c2 (n : ℤ) (h : 3 ≤ n) : 2 * n + 24 < 18 * n - 23 := by linarith

end ACResearch.Round45.EnTorus

#print axioms ACResearch.Round45.EnTorus.reflection_formula
#print axioms ACResearch.Round45.EnTorus.frame_big_invol
#print axioms ACResearch.Round45.EnTorus.torus_famtest_big
#print axioms ACResearch.Round45.EnTorus.torus_famtest_five
#print axioms ACResearch.Round45.EnTorus.t25_margin_eq
#print axioms ACResearch.Round45.EnTorus.t25_margin
#print axioms ACResearch.Round45.EnTorus.t25_margin_c2
