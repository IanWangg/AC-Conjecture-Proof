/-
Round 24, track `deformation` (research/round-24-deformation.md, Propositions 4 and 7).

Fox calculus over the group ring `ℤ[G]`, evaluated through a map `ρ` from the
generators to a group `G`, and the identities behind the "linear blindness"
of the free-product/substitution route:

* `fox_append`   : ∂(uv) = ∂u + ρ(u) ∂v                       (Fox's product rule)
* `fox_invW`     : ∂(u⁻¹) = -ρ(u)⁻¹ ∂u
* `fox_mulMove`  : if ρ(r) = ρ(s) = 1 then ∂(r w s w⁻¹) = ∂r + ρ(w) ∂s
                   (an AC multiplication move is a left-elementary row operation)
* `fox_conjMove` : if ρ(r) = 1 then ∂(w r w⁻¹) = ρ(w) ∂r
* `fox_invMove`  : if ρ(r) = 1 then ∂(r⁻¹) = -∂r
* `fox_subst`    : chain rule in the degenerate case used by the substitution
                   principle: if every image word `ψ b` satisfies ρ(ψ b) = 1, then
                   ∂(ψ(r))/∂x_i = Σ_b (exponent sum of b in r) • ∂(ψ b)/∂x_i,
                   i.e. the rows of the substituted relators are INTEGER
                   combinations of the rows of the image words.

Words are lists of letters `(a, true)` = a and `(a, false)` = a⁻¹ (not freely
reduced; all statements hold for unreduced words).  `fox_reduce` shows that
deleting a cancelling pair a a⁻¹ or a⁻¹ a does not change the Fox derivative, so
everything descends to the free group.

Status: fully checked by Lean, no `sorry`, no `native_decide`.
-/
import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel

open MonoidAlgebra

namespace ACResearch.Round24.DeformationFox

variable {α β G : Type*} [Group G]

/-- A word: a list of letters, `(a, true)` for `a`, `(a, false)` for `a⁻¹`. -/
abbrev Word (α : Type*) := List (α × Bool)

/-- Evaluation of a word in `G` under `ρ`. -/
def evalW (ρ : α → G) : Word α → G
  | [] => 1
  | (a, true) :: w => ρ a * evalW ρ w
  | (a, false) :: w => (ρ a)⁻¹ * evalW ρ w

/-- The formal inverse of a word. -/
def invW : Word α → Word α
  | [] => []
  | (a, b) :: w => invW w ++ [(a, !b)]

theorem evalW_append (ρ : α → G) (u v : Word α) :
    evalW ρ (u ++ v) = evalW ρ u * evalW ρ v := by
  induction u with
  | nil => simp [evalW]
  | cons x u ih =>
    obtain ⟨a, b⟩ := x
    cases b <;> simp [evalW, ih, mul_assoc]

theorem evalW_invW (ρ : α → G) (u : Word α) : evalW ρ (invW u) = (evalW ρ u)⁻¹ := by
  induction u with
  | nil => simp [evalW, invW]
  | cons x u ih =>
    obtain ⟨a, b⟩ := x
    cases b <;> simp [evalW, invW, evalW_append, ih, mul_inv_rev]

variable [DecidableEq α]

/-- The image in `ℤ[G]` of the Fox derivative `∂w/∂x_i`. -/
noncomputable def fox (ρ : α → G) (i : α) : Word α → MonoidAlgebra ℤ G
  | [] => 0
  | (a, true) :: w => (if a = i then 1 else 0) + of ℤ G (ρ a) * fox ρ i w
  | (a, false) :: w => (if a = i then -of ℤ G (ρ a)⁻¹ else 0) + of ℤ G (ρ a)⁻¹ * fox ρ i w

theorem fox_append (ρ : α → G) (i : α) (u v : Word α) :
    fox ρ i (u ++ v) = fox ρ i u + of ℤ G (evalW ρ u) * fox ρ i v := by
  induction u with
  | nil => simp only [List.nil_append, fox, evalW, map_one, one_mul, zero_add]
  | cons x u ih =>
    obtain ⟨a, b⟩ := x
    cases b <;>
    · simp only [List.cons_append, fox, evalW, ih, map_mul, mul_add, add_assoc, mul_assoc]

theorem of_mul_of_inv (g : G) : of ℤ G g * of ℤ G g⁻¹ = 1 := by
  rw [← map_mul, mul_inv_cancel, map_one]

theorem of_inv_mul_of (g : G) : of ℤ G g⁻¹ * of ℤ G g = 1 := by
  rw [← map_mul, inv_mul_cancel, map_one]

theorem fox_invW (ρ : α → G) (i : α) (u : Word α) :
    fox ρ i (invW u) = -(of ℤ G (evalW ρ u)⁻¹ * fox ρ i u) := by
  induction u with
  | nil => simp [fox, invW]
  | cons x u ih =>
    obtain ⟨a, b⟩ := x
    have hof1 : of ℤ G ((evalW ρ u)⁻¹ * ρ a) * of ℤ G (ρ a)⁻¹ = of ℤ G (evalW ρ u)⁻¹ := by
      rw [← map_mul, mul_assoc, mul_inv_cancel, mul_one]
    have hof2 : of ℤ G ((evalW ρ u)⁻¹ * (ρ a)⁻¹) * of ℤ G (ρ a) = of ℤ G (evalW ρ u)⁻¹ := by
      rw [← map_mul, mul_assoc, inv_mul_cancel, mul_one]
    have hof3 : of ℤ G (evalW ρ u)⁻¹ * of ℤ G (ρ a)⁻¹ = of ℤ G ((evalW ρ u)⁻¹ * (ρ a)⁻¹) :=
      (map_mul _ _ _).symm
    cases b
    · have e1 : invW ((a, false) :: u) = invW u ++ [(a, true)] := rfl
      have e2 : (evalW ρ ((a, false) :: u))⁻¹ = (evalW ρ u)⁻¹ * ρ a := by
        simp [evalW, mul_inv_rev]
      rw [e1, fox_append, ih, e2, evalW_invW]
      simp only [fox, mul_zero, add_zero]
      split_ifs with h
      · rw [mul_add, mul_neg, ← mul_assoc, hof1, mul_one]
        abel
      · rw [mul_zero, add_zero, zero_add, ← mul_assoc, hof1]
    · have e1 : invW ((a, true) :: u) = invW u ++ [(a, false)] := rfl
      have e2 : (evalW ρ ((a, true) :: u))⁻¹ = (evalW ρ u)⁻¹ * (ρ a)⁻¹ := by
        simp [evalW, mul_inv_rev]
      rw [e1, fox_append, ih, e2, evalW_invW]
      simp only [fox, mul_zero, add_zero]
      split_ifs with h
      · rw [mul_add, mul_one, ← mul_assoc, hof2, mul_neg, hof3]
        abel
      · rw [mul_zero, add_zero, zero_add, ← mul_assoc, hof2]

/-- Fox derivatives ignore a cancelling pair at the front. -/
theorem fox_cons_cancel (ρ : α → G) (i : α) (a : α) (b : Bool) (v : Word α) :
    fox ρ i ((a, b) :: (a, !b) :: v) = fox ρ i v := by
  cases b
  · simp only [Bool.not_false, fox]
    split_ifs with h
    · rw [mul_add, ← mul_assoc, of_inv_mul_of, one_mul, mul_one]
      abel
    · rw [zero_add, zero_add, ← mul_assoc, of_inv_mul_of, one_mul]
  · simp only [Bool.not_true, fox]
    split_ifs with h
    · rw [mul_add, mul_neg, of_mul_of_inv, ← mul_assoc, of_mul_of_inv, one_mul]
      abel
    · rw [zero_add, zero_add, ← mul_assoc, of_mul_of_inv, one_mul]

/-- **Free reduction invariance**: deleting a cancelling pair anywhere does not change `fox`. -/
theorem fox_reduce (ρ : α → G) (i : α) (u v : Word α) (a : α) (b : Bool) :
    fox ρ i (u ++ (a, b) :: (a, !b) :: v) = fox ρ i (u ++ v) := by
  rw [fox_append, fox_append, fox_cons_cancel]

/-- An AC multiplication move `r ↦ r w s w⁻¹` acts on Fox rows (for `ρ` killing `r` and `s`) as
the left-elementary row operation `row_r ↦ row_r + ρ(w) row_s`. -/
theorem fox_mulMove (ρ : α → G) (i : α) (r s w : Word α)
    (hr : evalW ρ r = 1) (hs : evalW ρ s = 1) :
    fox ρ i (r ++ w ++ s ++ invW w) = fox ρ i r + of ℤ G (evalW ρ w) * fox ρ i s := by
  simp only [fox_append, evalW_append, fox_invW, hr, hs, one_mul, mul_one, map_one]
  rw [mul_neg, ← mul_assoc, of_mul_of_inv, one_mul]
  abel

/-- Conjugation `r ↦ w r w⁻¹` multiplies the Fox row on the left by `ρ(w)`. -/
theorem fox_conjMove (ρ : α → G) (i : α) (r w : Word α) (hr : evalW ρ r = 1) :
    fox ρ i (w ++ r ++ invW w) = of ℤ G (evalW ρ w) * fox ρ i r := by
  simp only [fox_append, evalW_append, fox_invW, hr, mul_one]
  rw [mul_neg, ← mul_assoc, of_mul_of_inv, one_mul]
  abel

/-- Inversion `r ↦ r⁻¹` negates the Fox row. -/
theorem fox_invMove (ρ : α → G) (i : α) (r : Word α) (hr : evalW ρ r = 1) :
    fox ρ i (invW r) = -fox ρ i r := by
  rw [fox_invW, hr, inv_one, map_one, one_mul]

/-- Substitution `y_b ↦ ψ b` applied to a word in the `y`'s. -/
def subst (ψ : β → Word α) : Word β → Word α
  | [] => []
  | (b, true) :: r => ψ b ++ subst ψ r
  | (b, false) :: r => invW (ψ b) ++ subst ψ r

/-- Exponent sum of the letter `b` in a word. -/
def expSum [DecidableEq β] (b : β) : Word β → ℤ
  | [] => 0
  | (c, true) :: r => (if c = b then 1 else 0) + expSum b r
  | (c, false) :: r => (if c = b then -1 else 0) + expSum b r

/-- **Degenerate chain rule.**  If all image words are killed by `ρ`, the Fox row of a
substituted word is the integer combination, with the exponent sums as coefficients, of the
Fox rows of the image words.  (Stated over a finite set `S` of letters containing all letters
of `r`.) -/
theorem fox_subst [DecidableEq β] (ρ : α → G) (i : α) (ψ : β → Word α)
    (hψ : ∀ b, evalW ρ (ψ b) = 1) (S : Finset β) :
    ∀ r : Word β, (∀ x ∈ r, x.1 ∈ S) →
      fox ρ i (subst ψ r) = ∑ b ∈ S, (expSum b r : ℤ) • fox ρ i (ψ b) := by
  intro r
  induction r with
  | nil => intro _; simp [subst, fox, expSum]
  | cons x r ih =>
    intro hS
    obtain ⟨c, e⟩ := x
    have hc : c ∈ S := hS (c, e) (List.mem_cons_self ..)
    have hr : ∀ x ∈ r, x.1 ∈ S := fun x hx => hS x (List.mem_cons_of_mem _ hx)
    cases e
    · simp only [subst, fox_append, fox_invW, evalW_invW, hψ, inv_one, map_one, one_mul, ih hr,
        expSum, add_smul, Finset.sum_add_distrib]
      simp only [ite_smul, zero_smul, Finset.sum_ite_eq, ite_eq_left hc, neg_smul, one_smul]
    · simp only [subst, fox_append, hψ, map_one, one_mul, ih hr, expSum, add_smul,
        Finset.sum_add_distrib]
      simp only [ite_smul, zero_smul, Finset.sum_ite_eq, ite_eq_left hc, one_smul]

end ACResearch.Round24.DeformationFox

#print axioms ACResearch.Round24.DeformationFox.fox_mulMove
#print axioms ACResearch.Round24.DeformationFox.fox_conjMove
#print axioms ACResearch.Round24.DeformationFox.fox_invMove
#print axioms ACResearch.Round24.DeformationFox.fox_subst
#print axioms ACResearch.Round24.DeformationFox.fox_reduce
