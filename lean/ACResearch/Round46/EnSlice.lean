/-
Round 46, track en: the combinatorial core of the exact f₀ slice enumeration (research/round-46-en.md, Proposition 4.1).

(1) Pruned breadth-first search is complete for monotone costs: if every split step does not decrease the cost, then every
    node reachable from the root by splits whose cost is ≤ C is reachable through nodes of cost ≤ C
    (`pruned_complete`).  Applied with the split relation e ↦ (u, 0, e − u) on residue sequences, root the key K₀ and the
    cost c′ (monotone under splits = non-increasing under merges).
(2) The offsets off(σ, τ) = A(σ) + B(τ) between consecutive y-letters (σ = true for y, false for Y):
    off(+,+) = n − 1, off(−,−) = 1 − n, off(+,−) = off(−,+) = 0, A(σ) − B(σ) = n − 1, and the merge identity
    off(σ₁, σ₂) + off(σ₃, σ₄) = A(σ₂) + B(σ₃) + off(σ₁, σ₄) used to replace y^σ₂ x^d y^σ₃ (residue 0) by x^(A(σ₂)+B(σ₃)),
    with |A(σ) + B(σ)| = n − 1 and A(σ) + B(τ) = 0 for σ ≠ τ.
-/
import Mathlib.Logic.Relation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ACResearch.Round46.EnSlice

/-- Nodes reached from `r0` by `R`-steps through nodes of cost `≤ C` (the pruned search). -/
inductive Pruned {α : Type*} (R : α → α → Prop) (c : α → ℕ) (C : ℕ) (r0 : α) : α → Prop
  | root : c r0 ≤ C → Pruned R c C r0 r0
  | step {y z : α} : Pruned R c C r0 y → R y z → c z ≤ C → Pruned R c C r0 z

/-- Completeness of the pruned search for a cost that does not decrease along steps. -/
theorem pruned_complete {α : Type*} (R : α → α → Prop) (c : α → ℕ) (C : ℕ) (r0 : α)
    (mono : ∀ y z, R y z → c y ≤ c z) {x : α} (hx : Relation.ReflTransGen R r0 x) (hc : c x ≤ C) :
    Pruned R c C r0 x := by
  induction hx with
  | refl => exact Pruned.root hc
  | tail _ hyz ih => exact Pruned.step (ih (le_trans (mono _ _ hyz) hc)) hyz hc

/-- `A n σ`: the a-exponent that `ν(y^σ)` puts before its `b` (σ = true: `ν(y) = x^(n-1) y`). -/
def A (n : ℤ) : Bool → ℤ
  | true => n - 1
  | false => 0

/-- `B n σ`: the a-exponent that `ν(y^σ)` puts after its `b` (σ = false: `ν(Y) = Y x^(1-n)`). -/
def B (n : ℤ) : Bool → ℤ
  | true => 0
  | false => 1 - n

/-- The offset between consecutive y-letters `y^σ x^d y^τ`: the residue is `d + off n σ τ`. -/
def off (n : ℤ) (s t : Bool) : ℤ := A n s + B n t

theorem off_pp (n : ℤ) : off n true true = n - 1 := by simp [off, A, B]
theorem off_mm (n : ℤ) : off n false false = 1 - n := by simp [off, A, B]
theorem off_pm (n : ℤ) : off n true false = 0 := by simp [off, A, B]
theorem off_mp (n : ℤ) : off n false true = 0 := by simp [off, A, B]

theorem A_sub_B (n : ℤ) (s : Bool) : A n s - B n s = n - 1 := by
  cases s <;> simp [A, B]

/-- The merge identity: deleting `y^σ₂ x^d y^σ₃` and inserting `x^(A σ₂ + B σ₃)` keeps the merged residue. -/
theorem merge_identity (n : ℤ) (s1 s2 s3 s4 : Bool) :
    off n s1 s2 + off n s3 s4 = A n s2 + B n s3 + off n s1 s4 := by
  cases s1 <;> cases s2 <;> cases s3 <;> cases s4 <;> simp [off, A, B]

/-- Equal signs: the replacement exponent has absolute value `n - 1`. -/
theorem replacement_abs_eq (n : ℤ) (hn : 1 ≤ n) (s : Bool) : |A n s + B n s| = n - 1 := by
  cases s
  · simp only [A, B]
    rw [abs_of_nonpos (by linarith)]
    ring
  · simp only [A, B]
    rw [abs_of_nonneg (by linarith)]
    ring

/-- Different signs: the replacement exponent is `0`. -/
theorem replacement_ne (n : ℤ) (s t : Bool) (h : s ≠ t) : A n s + B n t = 0 := by
  cases s <;> cases t <;> simp_all [A, B]

end ACResearch.Round46.EnSlice

#print axioms ACResearch.Round46.EnSlice.pruned_complete
#print axioms ACResearch.Round46.EnSlice.off_pp
#print axioms ACResearch.Round46.EnSlice.off_mm
#print axioms ACResearch.Round46.EnSlice.off_pm
#print axioms ACResearch.Round46.EnSlice.off_mp
#print axioms ACResearch.Round46.EnSlice.A_sub_B
#print axioms ACResearch.Round46.EnSlice.merge_identity
#print axioms ACResearch.Round46.EnSlice.replacement_abs_eq
#print axioms ACResearch.Round46.EnSlice.replacement_ne
