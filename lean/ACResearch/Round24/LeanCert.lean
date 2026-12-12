import ACResearch.Round24.LeanMoves
import Mathlib.GroupTheory.FreeGroup.Reduce

/-!
# Round 24 (`lean` track): a verified checker for rank-two AC-path certificates

Certificates use the repository format `ordinary-ac-elementary-v1` (see
`experiments/elementary_verify.py`): a start pair and a target pair of words in `x, X, y, Y`
(upper case = inverse) and a list of primitives

* `inv i`      : `r_i ← r_i⁻¹`,
* `mul i j`    : `r_i ← r_i r_j` (requires `i ≠ j`),
* `conj i g`   : `r_i ← g r_i g⁻¹` (here `g` may be any word).

`check start target moves : Bool` replays the moves on freely reduced words
(`FreeGroup.reduce`) and compares the endpoint with the reduced target.
`check_sound` proves: `check start target moves = true → ACEquiv (decode start) (decode target)`
in `FreeGroup (Fin 2)`, where `ACEquiv` is the AC-equivalence of `LeanMoves.lean`.
Since `check` is an ordinary computable function, a concrete instance can be discharged by
`decide` (kernel evaluation); no `native_decide` is used in this file or in `LeanCertAK2.lean`.

No `sorry`.
-/

namespace ACResearch.Round24

open Function

namespace Cert

/-- Words over `Fin 2 = {x, y}`; `(i, true)` is the generator `i`, `(i, false)` its inverse. -/
abbrev Word := List (Fin 2 × Bool)

/-- The primitives of an `ordinary-ac-elementary-v1` certificate. -/
inductive Move
  | inv (i : Fin 2)
  | mul (i j : Fin 2)
  | conj (i : Fin 2) (g : Word)

/-- One primitive on (reduced) words; `none` if the move is malformed (`mul i i`). -/
def step : Move → (Fin 2 → Word) → Option (Fin 2 → Word)
  | .inv i, r => some (update r i (FreeGroup.reduce (FreeGroup.invRev (r i))))
  | .mul i j, r => if i = j then none else some (update r i (FreeGroup.reduce (r i ++ r j)))
  | .conj i g, r => some (update r i (FreeGroup.reduce (g ++ r i ++ FreeGroup.invRev g)))

/-- Replay a list of primitives. -/
def run : List Move → (Fin 2 → Word) → Option (Fin 2 → Word)
  | [], r => some r
  | m :: ms, r =>
    match step m r with
    | some r' => run ms r'
    | none => none

/-- The checker: replay, then compare with the reduced target, coordinatewise and in order. -/
def check (start target : Fin 2 → Word) (ms : List Move) : Bool :=
  match run ms start with
  | some r => decide (r 0 = FreeGroup.reduce (target 0) ∧ r 1 = FreeGroup.reduce (target 1))
  | none => false

/-- The meaning of a pair of words: a pair of elements of `F₂`. -/
def decode (r : Fin 2 → Word) : Fin 2 → FreeGroup (Fin 2) := fun i => FreeGroup.mk (r i)

theorem decode_update (r : Fin 2 → Word) (i : Fin 2) (w : Word) :
    decode (update r i w) = update (decode r) i (FreeGroup.mk w) := by
  funext k
  by_cases h : k = i
  · subst h; simp [decode]
  · simp [decode, update_of_ne h]

theorem step_sound {m : Move} {r r' : Fin 2 → Word} (h : step m r = some r') :
    ACEquiv (decode r) (decode r') := by
  cases m with
  | inv i =>
    simp only [step, Option.some.injEq] at h
    subst h
    rw [decode_update, FreeGroup.reduce.self, ← FreeGroup.inv_mk]
    exact ACEquiv.single (ACStep.inv _ i)
  | mul i j =>
    simp only [step] at h
    split_ifs at h with hij
    simp only [Option.some.injEq] at h
    subst h
    rw [decode_update, FreeGroup.reduce.self, ← FreeGroup.mul_mk]
    exact ACEquiv.single (ACStep.mulRight _ i j hij)
  | conj i g =>
    simp only [step, Option.some.injEq] at h
    subst h
    rw [decode_update, FreeGroup.reduce.self, ← FreeGroup.mul_mk, ← FreeGroup.mul_mk,
      ← FreeGroup.inv_mk]
    exact ACEquiv.single (ACStep.conj _ i (FreeGroup.mk g))

theorem run_sound : ∀ (ms : List Move) {r r' : Fin 2 → Word}, run ms r = some r' →
    ACEquiv (decode r) (decode r')
  | [], r, r', h => by
    simp only [run, Option.some.injEq] at h
    subst h
    exact ACEquiv.refl _
  | m :: ms, r, r', h => by
    simp only [run] at h
    cases hm : step m r with
    | none => rw [hm] at h; exact absurd h (by simp)
    | some r'' =>
      rw [hm] at h
      exact (step_sound hm).trans (run_sound ms h)

/-- **Soundness of the certificate checker.** -/
theorem check_sound {start target : Fin 2 → Word} {ms : List Move}
    (h : check start target ms = true) : ACEquiv (decode start) (decode target) := by
  unfold check at h
  cases hr : run ms start with
  | none => rw [hr] at h; exact absurd h (by simp)
  | some r =>
    rw [hr] at h
    have h' := of_decide_eq_true h
    have h0 : decode r 0 = decode target 0 := by
      simp only [decode]; rw [h'.1, FreeGroup.reduce.self]
    have h1 : decode r 1 = decode target 1 := by
      simp only [decode]; rw [h'.2, FreeGroup.reduce.self]
    have : decode r = decode target := by
      funext k
      rcases k with ⟨_ | _ | k, hk⟩
      · exact h0
      · exact h1
      · omega
    exact (run_sound ms hr).trans (ACEquiv.of_eq this)

/-- Letters. -/
abbrev x : Fin 2 × Bool := (0, true)
abbrev X : Fin 2 × Bool := (0, false)
abbrev y : Fin 2 × Bool := (1, true)
abbrev Y : Fin 2 × Bool := (1, false)

/-- The generators of `F₂ = FreeGroup (Fin 2)` (named so that numerals are not elaborated in `ℕ`). -/
abbrev gx : FreeGroup (Fin 2) := FreeGroup.of 0
abbrev gy : FreeGroup (Fin 2) := FreeGroup.of 1

theorem decode_basis : decode ![[x], [y]] = basis 2 := by
  funext k
  rcases k with ⟨_ | _ | k, hk⟩
  · rfl
  · rfl
  · omega

/-- Corollary used for demonstrations: a passing check against the target `(x, y)` proves
AC-triviality of the decoded start pair. -/
theorem isACTrivial_of_check {start : Fin 2 → Word} {ms : List Move}
    (h : check start ![[x], [y]] ms = true) : IsACTrivial (decode start) := by
  have := check_sound h
  rwa [decode_basis] at this

/-! ### Negative controls (the checker rejects wrong certificates) -/

example : check ![[x, y], [y]] ![[x], [y]] [.inv 1, .mul 0 1, .inv 1] = true := by decide
example : check ![[x, y], [y]] ![[x], [y]] [] = false := by decide
example : check ![[x, y], [y]] ![[x], [y]] [.mul 0 0] = false := by decide
example : check ![[x, y], [y]] ![[x], [y]] [.inv 1, .mul 0 1] = false := by decide

end Cert

end ACResearch.Round24

#print axioms ACResearch.Round24.Cert.check_sound
#print axioms ACResearch.Round24.Cert.isACTrivial_of_check
