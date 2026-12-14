/-
Round 39, track `kadj` (research/round-39-kadj.md §3): elementary core of Lemma A and Proposition T (twist case of (TW∞)).

* `twist_fixes_A`: the Dehn twist D_k = (x ↦ x, y ↦ y xᵏ) fixes every element of A = ⟨x, y x y⁻¹⟩ (for every k).
  So any base partner that lies in A has the infinite-order symmetry D_k; this is the direction used to build twist
  configurations.
* `A_le_normalClosure`, `y_ne_one_of_mem_normalClosure`: if both relators of a two-relator presentation lie in the normal
  closure of x (for instance both conjugate into A), then the image of y in ⟨x, y | t, s⟩ is not trivial, so the
  presentation does not present the trivial group.  This is the step of Lemma A that excludes "t and s both fixed".
* `chi7`, `chi5`: the primitive vectors with χ = 2e_x − P e_y = 1 are ab(p₀) + n·(P, 2), with ab(p₀) = (4, 1) for P = 7 and
  (3, 1) for P = 5.  This is the parametrisation of the twist-fixed subgroups K(n, ε) in Proposition T.

The cited facts used in §3 (fixed classes of a Dehn twist; primitive elements with equal abelianisation are conjugate; bases
containing a primitive element) are not formalised here.  No sorry, no native_decide.
-/
import Mathlib.GroupTheory.PresentedGroup
import Mathlib.Tactic

namespace ACResearch.Round39.KadjTwist

open FreeGroup

abbrev F2 := FreeGroup (Fin 2)

def x : F2 := of 0
def y : F2 := of 1

/-- the fixed subgroup of the Dehn twist y ↦ y xᵏ -/
def A : Subgroup F2 := Subgroup.closure {x, y * x * y⁻¹}

/-- the Dehn twist D_k : x ↦ x, y ↦ y xᵏ (as an endomorphism of F₂) -/
def D (k : ℤ) : F2 →* F2 := FreeGroup.lift (fun i => if i = 0 then x else y * x ^ k)

theorem D_x (k : ℤ) : D k x = x := by simp [D, x]

theorem D_y (k : ℤ) : D k y = y * x ^ k := by simp [D, y]

theorem D_conj (k : ℤ) : D k (y * x * y⁻¹) = y * x * y⁻¹ := by
  rw [_root_.map_mul, _root_.map_mul, _root_.map_inv, D_x, D_y]
  group

/-- every element of A = ⟨x, y x y⁻¹⟩ is fixed by every Dehn twist D_k -/
theorem twist_fixes_A (k : ℤ) : ∀ a ∈ A, D k a = a := by
  intro a ha
  have h : A ≤ MonoidHom.eqLocus (D k) (MonoidHom.id F2) := by
    rw [A, Subgroup.closure_le]
    intro g hg
    rcases hg with rfl | hg
    · exact D_x k
    · rw [Set.mem_singleton_iff.mp hg]; exact D_conj k
  exact h ha

/-- A lies in the normal closure of x -/
theorem A_le_normalClosure : A ≤ Subgroup.normalClosure ({x} : Set F2) := by
  rw [A, Subgroup.closure_le]
  intro g hg
  have hx : x ∈ Subgroup.normalClosure ({x} : Set F2) := Subgroup.subset_normalClosure (Set.mem_singleton _)
  rcases hg with rfl | hg
  · exact hx
  · rw [Set.mem_singleton_iff.mp hg]
    exact (Subgroup.normalClosure_normal).conj_mem _ hx _

/-- the homomorphism F₂ → ℤ killing x and sending y to 1 -/
def kx : F2 →* Multiplicative ℤ := FreeGroup.lift (fun i => if i = 0 then 1 else Multiplicative.ofAdd 1)

theorem kx_normalClosure : ∀ g ∈ Subgroup.normalClosure ({x} : Set F2), kx g = 1 := by
  intro g hg
  have h : Subgroup.normalClosure ({x} : Set F2) ≤ kx.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    rw [Set.mem_singleton_iff.mp hz]
    simp only [SetLike.mem_coe, MonoidHom.mem_ker]
    simp [kx, x]
  exact h hg

/-- If t and s both lie in the normal closure of x, then y is not trivial in ⟨x, y | t, s⟩. -/
theorem y_ne_one_of_mem_normalClosure (t s : F2) (ht : t ∈ Subgroup.normalClosure ({x} : Set F2))
    (hs : s ∈ Subgroup.normalClosure ({x} : Set F2)) :
    PresentedGroup.mk ({t, s} : Set F2) y ≠ 1 := by
  intro h
  have hrel : ∀ r ∈ ({t, s} : Set F2), kx r = 1 := by
    intro r hr
    rcases hr with rfl | hr
    · exact kx_normalClosure _ ht
    · rw [Set.mem_singleton_iff.mp hr]; exact kx_normalClosure _ hs
  have h2 : PresentedGroup.toGroup hrel (PresentedGroup.mk ({t, s} : Set F2) y) = 1 := by
    rw [h]; exact _root_.map_one _
  have h3 : PresentedGroup.toGroup hrel (PresentedGroup.mk ({t, s} : Set F2) y) = kx y := rfl
  rw [h3] at h2
  simp [kx, y] at h2

/-- Lemma A, last step: if t and s are both in A (e.g. after conjugation, both fixed by a power of one twist), the
presentation ⟨x, y | t, s⟩ is not a presentation of the trivial group. -/
theorem nontrivial_of_mem_A (t s : F2) (ht : t ∈ A) (hs : s ∈ A) :
    PresentedGroup.mk ({t, s} : Set F2) y ≠ 1 :=
  y_ne_one_of_mem_normalClosure t s (A_le_normalClosure ht) (A_le_normalClosure hs)

/-- primitive vectors of χ-degree 1 for P = 7: (a, b) = (4, 1) + n (7, 2) -/
theorem chi7 (a b : ℤ) (h : 2 * a - 7 * b = 1) : ∃ n : ℤ, a = 4 + 7 * n ∧ b = 1 + 2 * n :=
  ⟨(b - 1) / 2, by omega, by omega⟩

/-- primitive vectors of χ-degree 1 for P = 5: (a, b) = (3, 1) + n (5, 2) -/
theorem chi5 (a b : ℤ) (h : 2 * a - 5 * b = 1) : ∃ n : ℤ, a = 3 + 5 * n ∧ b = 1 + 2 * n :=
  ⟨(b - 1) / 2, by omega, by omega⟩

end ACResearch.Round39.KadjTwist

#print axioms ACResearch.Round39.KadjTwist.twist_fixes_A
#print axioms ACResearch.Round39.KadjTwist.y_ne_one_of_mem_normalClosure
#print axioms ACResearch.Round39.KadjTwist.nontrivial_of_mem_A
#print axioms ACResearch.Round39.KadjTwist.chi7
#print axioms ACResearch.Round39.KadjTwist.chi5
