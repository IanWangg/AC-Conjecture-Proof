/-
Round 32 (track conj): the F₃ = R107 family-length-1 question of Round 31 has a negative answer.

Round 31 (research/round-31-family.md §3.3) left three family-length-1 candidates (w, r, t) of F₃ open, and
reduced them by automorphisms of F₂ to one question: is x⁴yX³y conjugate to (x⁴YX³Y)^{±1} in
G = ⟨x, y | XXXYxxxYXyyxYXXXYxxxy⟩ (X = x⁻¹, Y = y⁻¹)?  By Lemma D(a) of Round 30 a positive answer would have
eliminated F₃.  Here: it is not, and the three original candidates are refuted directly as well.

Method.  ρ(x) = [[0,4],[1,0]] and ρ(y) ∈ SL(2,5) kill the relator; ρ(r) is a nontrivial unipotent (order 5) and
ρ(t) is minus a unipotent (order 10), or the reverse.  SL(2,5) is realised as a group of permutations of the 24
nonzero column vectors of F₅² (vector (v₁,v₂) ↦ index 5v₁ + v₂ − 1, matrix acting on the left).  Conjugate
elements a, b satisfy a⁵ = 1 ↔ b⁵ = 1, and (b⁻¹)⁵ = 1 ↔ b⁵ = 1, so t is conjugate to neither r nor r⁻¹.
All finite checks are kernel `decide` (no unproved holes, no native evaluation).
-/
import Mathlib.GroupTheory.PresentedGroup
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.Group.Conj

namespace ACResearch.Round32.ConjF3

open FreeGroup

abbrev F2 := FreeGroup (Fin 2)

def x : F2 := of 0
def y : F2 := of 1

/-- In any group, if a⁵ ≠ 1 and b⁵ = 1 then a and b are not conjugate. -/
theorem not_isConj_of_pow {M : Type*} [Group M] {a b : M} {n : ℕ}
    (ha : a ^ n ≠ 1) (hb : b ^ n = 1) : ¬ IsConj a b := by
  intro h
  obtain ⟨c, hc⟩ := isConj_iff.mp h
  apply ha
  have h1 : a = c⁻¹ * b * c⁻¹⁻¹ := by rw [← hc]; simp [mul_assoc]
  rw [h1, conj_pow, hb, mul_one, inv_inv, inv_mul_cancel]

/-- The matrix [[a,b],[c,d]] over F₅ acting on the left on the nonzero column vectors of F₅²;
the vector (v₁, v₂) ≠ 0 has index 5 v₁ + v₂ − 1 ∈ {0, …, 23}. -/
def act (a b c d : ℕ) (i : Fin 24) : Fin 24 :=
  ⟨(5 * ((a * ((i.val + 1) / 5) + b * ((i.val + 1) % 5)) % 5)
      + ((c * ((i.val + 1) / 5) + d * ((i.val + 1) % 5)) % 5) + 23) % 24,
   Nat.mod_lt _ (by decide)⟩

/-- The permutation of a matrix of SL(2,5), given with its inverse matrix. -/
def permOf (a b c d a' b' c' d' : ℕ) (h1 : ∀ i, act a' b' c' d' (act a b c d i) = i)
    (h2 : ∀ i, act a b c d (act a' b' c' d' i) = i) : Equiv.Perm (Fin 24) :=
  ⟨act a b c d, act a' b' c' d', h1, h2⟩

/-- ρ(x) = [[0,4],[1,0]] (inverse [[0,1],[4,0]]), the same in all four cases. -/
def sX : Equiv.Perm (Fin 24) := permOf 0 4 1 0 0 1 4 0 (by decide) (by decide)

/-- ρ(y) for case 0: [[1,3],[2,2]] (inverse [[2,2],[3,1]]). -/
def sY0 : Equiv.Perm (Fin 24) :=
  permOf 1 3 2 2 2 2 3 1 (by decide) (by decide)

def imgs0 : Fin 2 → Equiv.Perm (Fin 24) := fun i => if i = 0 then sX else sY0

/-- relator XXXYxxxYXyyxYXXXYxxxy -/
def w0 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * x * y⁻¹ * x⁻¹ * y * y * x * y⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * x * y
/-- r = xxxxYXXXY -/
def r0 : F2 := x * x * x * x * y⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹
/-- t = xxxxyXXXy -/
def t0 : F2 := x * x * x * x * y * x⁻¹ * x⁻¹ * x⁻¹ * y

set_option maxRecDepth 100000 in
theorem lift_w0 : FreeGroup.lift imgs0 w0 = 1 := by
  simp only [w0, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r0_pow : (FreeGroup.lift imgs0 r0) ^ 5 = 1 := by
  simp only [r0, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_t0_pow : (FreeGroup.lift imgs0 t0) ^ 5 ≠ 1 := by
  simp only [t0, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem killed0 : ∀ q ∈ ({w0} : Set F2), FreeGroup.lift imgs0 q = 1 := by
  intro q hq
  rw [Set.mem_singleton_iff.mp hq]
  exact lift_w0

/-- The homomorphism ⟨x, y | w0⟩ → SL(2,5) ⊆ Perm (Fin 24). -/
def rho0 : PresentedGroup ({w0} : Set F2) →* Equiv.Perm (Fin 24) := PresentedGroup.toGroup killed0

theorem rho0_mk (v : F2) : rho0 (PresentedGroup.mk _ v) = FreeGroup.lift imgs0 v := rfl

/-- Case 0: in ⟨x, y | XXXYxxxYXyyxYXXXYxxxy⟩ the element xxxxyXXXy is conjugate neither to xxxxYXXXY nor to its inverse. -/
theorem not_conj0 :
    ¬ IsConj (PresentedGroup.mk ({w0} : Set F2) t0) (PresentedGroup.mk ({w0} : Set F2) r0) ∧
    ¬ IsConj (PresentedGroup.mk ({w0} : Set F2) t0) (PresentedGroup.mk ({w0} : Set F2) r0)⁻¹ := by
  constructor
  · intro h
    have h' := rho0.map_isConj h
    rw [rho0_mk, rho0_mk] at h'
    exact not_isConj_of_pow lift_t0_pow lift_r0_pow h'
  · intro h
    have h' := rho0.map_isConj h
    rw [_root_.map_inv, rho0_mk, rho0_mk] at h'
    exact not_isConj_of_pow lift_t0_pow (by rw [inv_pow, lift_r0_pow, inv_one]) h'

/-- ρ(y) for case 1: [[1,3],[2,2]] (inverse [[2,2],[3,1]]). -/
def sY1 : Equiv.Perm (Fin 24) :=
  permOf 1 3 2 2 2 2 3 1 (by decide) (by decide)

def imgs1 : Fin 2 → Equiv.Perm (Fin 24) := fun i => if i = 0 then sX else sY1

/-- relator XXXYxxxyXXXyxYYXyxxxy -/
def w1 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * x * y * x⁻¹ * x⁻¹ * x⁻¹ * y * x * y⁻¹ * y⁻¹ * x⁻¹ * y * x * x * x * y
/-- r = XXXXYxxxY -/
def r1 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * x * y⁻¹
/-- t = XXXXyxxxy -/
def t1 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y * x * x * x * y

set_option maxRecDepth 100000 in
theorem lift_w1 : FreeGroup.lift imgs1 w1 = 1 := by
  simp only [w1, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r1_pow : (FreeGroup.lift imgs1 r1) ^ 5 ≠ 1 := by
  simp only [r1, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_t1_pow : (FreeGroup.lift imgs1 t1) ^ 5 = 1 := by
  simp only [t1, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem killed1 : ∀ q ∈ ({w1} : Set F2), FreeGroup.lift imgs1 q = 1 := by
  intro q hq
  rw [Set.mem_singleton_iff.mp hq]
  exact lift_w1

/-- The homomorphism ⟨x, y | w1⟩ → SL(2,5) ⊆ Perm (Fin 24). -/
def rho1 : PresentedGroup ({w1} : Set F2) →* Equiv.Perm (Fin 24) := PresentedGroup.toGroup killed1

theorem rho1_mk (v : F2) : rho1 (PresentedGroup.mk _ v) = FreeGroup.lift imgs1 v := rfl

/-- Case 1: in ⟨x, y | XXXYxxxyXXXyxYYXyxxxy⟩ the element XXXXyxxxy is conjugate neither to XXXXYxxxY nor to its inverse. -/
theorem not_conj1 :
    ¬ IsConj (PresentedGroup.mk ({w1} : Set F2) t1) (PresentedGroup.mk ({w1} : Set F2) r1) ∧
    ¬ IsConj (PresentedGroup.mk ({w1} : Set F2) t1) (PresentedGroup.mk ({w1} : Set F2) r1)⁻¹ := by
  constructor
  · intro h
    have h' := rho1.map_isConj h.symm
    rw [rho1_mk, rho1_mk] at h'
    exact not_isConj_of_pow lift_r1_pow lift_t1_pow h'
  · intro h
    have h' := rho1.map_isConj h.symm
    rw [_root_.map_inv, rho1_mk, rho1_mk] at h'
    exact not_isConj_of_pow (by rw [inv_pow]; exact fun e => lift_r1_pow (inv_eq_one.mp e)) lift_t1_pow h'

/-- ρ(y) for case 2: [[1,1],[0,1]] (inverse [[1,4],[0,1]]). -/
def sY2 : Equiv.Perm (Fin 24) :=
  permOf 1 1 0 1 1 4 0 1 (by decide) (by decide)

def imgs2 : Fin 2 → Equiv.Perm (Fin 24) := fun i => if i = 0 then sX else sY2

/-- relator XXXXXYxyxxyXYxYXXXyxxxY -/
def w2 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * y * x * x * y * x⁻¹ * y⁻¹ * x * y⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y * x * x * x * y⁻¹
/-- r = XXXXXXYxY -/
def r2 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * y⁻¹
/-- t = XXXXXYxxY -/
def t2 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * y⁻¹

set_option maxRecDepth 100000 in
theorem lift_w2 : FreeGroup.lift imgs2 w2 = 1 := by
  simp only [w2, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r2_pow : (FreeGroup.lift imgs2 r2) ^ 5 = 1 := by
  simp only [r2, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_t2_pow : (FreeGroup.lift imgs2 t2) ^ 5 ≠ 1 := by
  simp only [t2, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem killed2 : ∀ q ∈ ({w2} : Set F2), FreeGroup.lift imgs2 q = 1 := by
  intro q hq
  rw [Set.mem_singleton_iff.mp hq]
  exact lift_w2

/-- The homomorphism ⟨x, y | w2⟩ → SL(2,5) ⊆ Perm (Fin 24). -/
def rho2 : PresentedGroup ({w2} : Set F2) →* Equiv.Perm (Fin 24) := PresentedGroup.toGroup killed2

theorem rho2_mk (v : F2) : rho2 (PresentedGroup.mk _ v) = FreeGroup.lift imgs2 v := rfl

/-- Case 2: in ⟨x, y | XXXXXYxyxxyXYxYXXXyxxxY⟩ the element XXXXXYxxY is conjugate neither to XXXXXXYxY nor to its inverse. -/
theorem not_conj2 :
    ¬ IsConj (PresentedGroup.mk ({w2} : Set F2) t2) (PresentedGroup.mk ({w2} : Set F2) r2) ∧
    ¬ IsConj (PresentedGroup.mk ({w2} : Set F2) t2) (PresentedGroup.mk ({w2} : Set F2) r2)⁻¹ := by
  constructor
  · intro h
    have h' := rho2.map_isConj h
    rw [rho2_mk, rho2_mk] at h'
    exact not_isConj_of_pow lift_t2_pow lift_r2_pow h'
  · intro h
    have h' := rho2.map_isConj h
    rw [_root_.map_inv, rho2_mk, rho2_mk] at h'
    exact not_isConj_of_pow lift_t2_pow (by rw [inv_pow, lift_r2_pow, inv_one]) h'

/-- ρ(y) for case 3: [[0,4],[1,1]] (inverse [[1,1],[4,0]]). -/
def sY3 : Equiv.Perm (Fin 24) :=
  permOf 0 4 1 1 1 1 4 0 (by decide) (by decide)

def imgs3 : Fin 2 → Equiv.Perm (Fin 24) := fun i => if i = 0 then sX else sY3

/-- relator XXXXYxyxyXYxxYXXXyxxxY -/
def w3 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * y * x * y * x⁻¹ * y⁻¹ * x * x * y⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y * x * x * x * y⁻¹
/-- r = XXXXXYxxY -/
def r3 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * y⁻¹
/-- t = XXXXYxxxY -/
def t3 : F2 := x⁻¹ * x⁻¹ * x⁻¹ * x⁻¹ * y⁻¹ * x * x * x * y⁻¹

set_option maxRecDepth 100000 in
theorem lift_w3 : FreeGroup.lift imgs3 w3 = 1 := by
  simp only [w3, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_r3_pow : (FreeGroup.lift imgs3 r3) ^ 5 = 1 := by
  simp only [r3, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

set_option maxRecDepth 100000 in
theorem lift_t3_pow : (FreeGroup.lift imgs3 t3) ^ 5 ≠ 1 := by
  simp only [t3, x, y, _root_.map_mul, _root_.map_inv, FreeGroup.lift_apply_of]
  decide

theorem killed3 : ∀ q ∈ ({w3} : Set F2), FreeGroup.lift imgs3 q = 1 := by
  intro q hq
  rw [Set.mem_singleton_iff.mp hq]
  exact lift_w3

/-- The homomorphism ⟨x, y | w3⟩ → SL(2,5) ⊆ Perm (Fin 24). -/
def rho3 : PresentedGroup ({w3} : Set F2) →* Equiv.Perm (Fin 24) := PresentedGroup.toGroup killed3

theorem rho3_mk (v : F2) : rho3 (PresentedGroup.mk _ v) = FreeGroup.lift imgs3 v := rfl

/-- Case 3: in ⟨x, y | XXXXYxyxyXYxxYXXXyxxxY⟩ the element XXXXYxxxY is conjugate neither to XXXXXYxxY nor to its inverse. -/
theorem not_conj3 :
    ¬ IsConj (PresentedGroup.mk ({w3} : Set F2) t3) (PresentedGroup.mk ({w3} : Set F2) r3) ∧
    ¬ IsConj (PresentedGroup.mk ({w3} : Set F2) t3) (PresentedGroup.mk ({w3} : Set F2) r3)⁻¹ := by
  constructor
  · intro h
    have h' := rho3.map_isConj h
    rw [rho3_mk, rho3_mk] at h'
    exact not_isConj_of_pow lift_t3_pow lift_r3_pow h'
  · intro h
    have h' := rho3.map_isConj h
    rw [_root_.map_inv, rho3_mk, rho3_mk] at h'
    exact not_isConj_of_pow lift_t3_pow (by rw [inv_pow, lift_r3_pow, inv_one]) h'

/-- Summary: all three F₃ candidates left open in Round 31, and their common Aut-reduced form (case 0),
are refuted: t is conjugate to neither r nor r⁻¹ in G_w (Lemma D(a) of Round 30: no family-length-1 bridge). -/
theorem f3_round31_open_candidates_refuted :
    (¬ IsConj (PresentedGroup.mk ({w0} : Set F2) t0) (PresentedGroup.mk ({w0} : Set F2) r0) ∧
     ¬ IsConj (PresentedGroup.mk ({w0} : Set F2) t0) (PresentedGroup.mk ({w0} : Set F2) r0)⁻¹) ∧
    (¬ IsConj (PresentedGroup.mk ({w1} : Set F2) t1) (PresentedGroup.mk ({w1} : Set F2) r1) ∧
     ¬ IsConj (PresentedGroup.mk ({w1} : Set F2) t1) (PresentedGroup.mk ({w1} : Set F2) r1)⁻¹) ∧
    (¬ IsConj (PresentedGroup.mk ({w2} : Set F2) t2) (PresentedGroup.mk ({w2} : Set F2) r2) ∧
     ¬ IsConj (PresentedGroup.mk ({w2} : Set F2) t2) (PresentedGroup.mk ({w2} : Set F2) r2)⁻¹) ∧
    (¬ IsConj (PresentedGroup.mk ({w3} : Set F2) t3) (PresentedGroup.mk ({w3} : Set F2) r3) ∧
     ¬ IsConj (PresentedGroup.mk ({w3} : Set F2) t3) (PresentedGroup.mk ({w3} : Set F2) r3)⁻¹) :=
  ⟨not_conj0, not_conj1, not_conj2, not_conj3⟩

end ACResearch.Round32.ConjF3

#print axioms ACResearch.Round32.ConjF3.not_conj0
#print axioms ACResearch.Round32.ConjF3.f3_round31_open_candidates_refuted
