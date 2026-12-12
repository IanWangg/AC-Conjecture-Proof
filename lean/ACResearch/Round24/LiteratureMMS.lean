/-
Round 24 (literature track): MMS02 Theorem 1.4 is false as printed.

Myasnikov–Myasnikov–Shpilrain, "On the Andrews–Curtis equivalence" (Contemp. Math. 296,
2002; arXiv:math/0302080), Theorem 1.4 states that every presentation
  ⟨x, y, z | x = z·[[y⁻¹,x⁻¹],z],  y = x·[[y⁻¹,x⁻¹],z⁻¹]·[z⁻¹,x],  w⟩
with w of total exponent sum ±1 presents the trivial group ([a,b] = a b a⁻¹ b⁻¹).
We exhibit w = x y x y⁻¹ y⁻¹ (exponent sum 1) and a homomorphism to Perm (Fin 5)
killing all three relators with x ↦ (2 3 4) ≠ 1, so the presented group is nontrivial.
No `sorry`; `decide` only (no `native_decide`).
-/
import Mathlib.GroupTheory.PresentedGroup
import Mathlib.Data.Fintype.Perm

namespace ACResearch.Round24.LiteratureMMS

open FreeGroup

abbrev F3 := FreeGroup (Fin 3)

def gx : F3 := of 0
def gy : F3 := of 1
def gz : F3 := of 2

/-- commutator convention of MMS02: [a,b] = a b a⁻¹ b⁻¹ -/
def cm (a b : F3) : F3 := a * b * a⁻¹ * b⁻¹

/-- relator form of x = z·[[y⁻¹,x⁻¹],z] -/
def r1 : F3 := gx⁻¹ * (gz * cm (cm gy⁻¹ gx⁻¹) gz)
/-- relator form of y = x·[[y⁻¹,x⁻¹],z⁻¹]·[z⁻¹,x] -/
def r2 : F3 := gy⁻¹ * (gx * cm (cm gy⁻¹ gx⁻¹) gz⁻¹ * cm gz⁻¹ gx)
/-- the killing word w = x y x y⁻² -/
def w : F3 := gx * gy * gx * gy⁻¹ * gy⁻¹

/-- (2 3 4), (1 2 3), (0 2 1) as products of transpositions -/
def X : Equiv.Perm (Fin 5) := Equiv.swap 2 3 * Equiv.swap 3 4
def Y : Equiv.Perm (Fin 5) := Equiv.swap 1 2 * Equiv.swap 2 3
def Z : Equiv.Perm (Fin 5) := Equiv.swap 0 2 * Equiv.swap 2 1

def imgs : Fin 3 → Equiv.Perm (Fin 5) := fun i => if i = 0 then X else if i = 1 then Y else Z

/-- total exponent sum, as a homomorphism to Multiplicative ℤ -/
def expSum : F3 →* Multiplicative ℤ := FreeGroup.lift (fun _ => Multiplicative.ofAdd 1)

theorem expSum_w : expSum w = Multiplicative.ofAdd 1 := by
  simp only [expSum, w, gx, gy, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r1 : FreeGroup.lift imgs r1 = 1 := by
  simp only [r1, cm, gx, gy, gz, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r2 : FreeGroup.lift imgs r2 = 1 := by
  simp only [r2, cm, gx, gy, gz, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem lift_w : FreeGroup.lift imgs w = 1 := by
  simp only [w, gx, gy, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem X_ne_one : X ≠ 1 := by decide

/-- The relator set of the MMS02 family member with w = x y x y⁻². -/
def rels : Set F3 := {r1, r2, w}

theorem rels_killed : ∀ r ∈ rels, FreeGroup.lift imgs r = 1 := by
  intro r hr
  rcases hr with rfl | rfl | rfl
  · exact lift_r1
  · exact lift_r2
  · exact lift_w

/-- The presented group ⟨x,y,z | r1, r2, w⟩ is nontrivial. -/
theorem presented_nontrivial : Nontrivial (PresentedGroup rels) := by
  refine ⟨⟨PresentedGroup.of 0, 1, fun h => X_ne_one ?_⟩⟩
  have := congrArg (PresentedGroup.toGroup rels_killed) h
  simpa [PresentedGroup.toGroup.of, imgs] using this

/-- MMS02 Theorem 1.4 as printed is false: some w of exponent sum 1 gives a nontrivial group. -/
theorem mms02_theorem_1_4_false :
    ∃ v : F3, expSum v = Multiplicative.ofAdd 1 ∧
      Nontrivial (PresentedGroup ({r1, r2, v} : Set F3)) :=
  ⟨w, expSum_w, presented_nontrivial⟩

end ACResearch.Round24.LiteratureMMS
