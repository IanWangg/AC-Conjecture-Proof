import ACResearch.Round24.LeanMoves
import Mathlib.GroupTheory.FreeGroup.Reduce

/-!
# Round 24 (`lean` track): a verified checker for rank-`n` AC-path certificates, with stabilization

This generalizes `LeanCert.lean` from pairs to `n`-tuples of words over `n` generators. It covers
the repository format `rank-three-ac-elementary-v1` (see `experiments/round04_stable_proof_paths.py`,
function `replay`). There the start is typically `(AK(3), z)`, i.e. the one-fold stabilization of
the rank-two pair `AK(3)`.

* `CertN.check start target moves : Bool` replays `inv i`, `mul i j` (`r_i ← r_i r_j`, `i ≠ j`)
  and `conj i g` (`r_i ← g r_i g⁻¹`, `g` any word) on freely reduced words, then compares the
  result with the reduced target.
* `CertN.check_sound`: `check start target ms = true → ACEquiv (decode start) (decode target)`
  in `FreeGroup (Fin n)`.
* `CertN.stablyACEquiv_of_check`: if the start is the stabilization `(U₀, U₁, z)` of a rank-two
  pair `U` (written with the letters `x, y` only), a passing check proves
  `StablyACEquiv ⟨2, decode U⟩ ⟨3, decode target⟩` in the sense of `LeanMoves.lean`.
* `CertN.stablyACTrivial_of_check`: if moreover the target is `(x, y, z)`, then `U` is stably
  AC-trivial: `StablyACEquiv ⟨2, decode U⟩ ⟨2, basis 2⟩`.

Concrete instances are discharged by `decide` (kernel evaluation); no `native_decide`, no `sorry`.
-/

namespace ACResearch.Round24

open Function

/-- AC-equivalence at a fixed level is stable AC-equivalence. -/
theorem ACEquiv.to_stably {n : ℕ} {U V : Fin n → FreeGroup (Fin n)} (h : ACEquiv U V) :
    StablyACEquiv ⟨n, U⟩ ⟨n, V⟩ := by
  induction h with
  | refl => exact Relation.EqvGen.refl _
  | tail _ hst ih => exact Relation.EqvGen.trans _ _ _ ih (Relation.EqvGen.rel _ _ (StableStep.ac hst))

namespace CertN

/-- Words over `Fin n`; `(i, true)` is the generator `i`, `(i, false)` its inverse. -/
abbrev Word (n : ℕ) := List (Fin n × Bool)

/-- The primitives of a certificate. -/
inductive Move (n : ℕ)
  | inv (i : Fin n)
  | mul (i j : Fin n)
  | conj (i : Fin n) (g : Word n)

variable {n : ℕ}

/-- One primitive on (reduced) words; `none` if the move is malformed (`mul i i`). -/
def step : Move n → (Fin n → Word n) → Option (Fin n → Word n)
  | .inv i, r => some (update r i (FreeGroup.reduce (FreeGroup.invRev (r i))))
  | .mul i j, r => if i = j then none else some (update r i (FreeGroup.reduce (r i ++ r j)))
  | .conj i g, r => some (update r i (FreeGroup.reduce (g ++ r i ++ FreeGroup.invRev g)))

/-- Replay a list of primitives. -/
def run : List (Move n) → (Fin n → Word n) → Option (Fin n → Word n)
  | [], r => some r
  | m :: ms, r =>
    match step m r with
    | some r' => run ms r'
    | none => none

/-- The checker: replay, then compare with the reduced target, coordinatewise and in order. -/
def check (start target : Fin n → Word n) (ms : List (Move n)) : Bool :=
  match run ms start with
  | some r => decide (∀ i, r i = FreeGroup.reduce (target i))
  | none => false

/-- The meaning of a tuple of words. -/
def decode (r : Fin n → Word n) : Fin n → FreeGroup (Fin n) := fun i => FreeGroup.mk (r i)

theorem decode_update (r : Fin n → Word n) (i : Fin n) (w : Word n) :
    decode (update r i w) = update (decode r) i (FreeGroup.mk w) := by
  funext k
  by_cases h : k = i
  · subst h; simp [decode]
  · simp [decode, update_of_ne h]

theorem step_sound {m : Move n} {r r' : Fin n → Word n} (h : step m r = some r') :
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

theorem run_sound : ∀ (ms : List (Move n)) {r r' : Fin n → Word n}, run ms r = some r' →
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

/-- **Soundness of the rank-`n` certificate checker.** -/
theorem check_sound {start target : Fin n → Word n} {ms : List (Move n)}
    (h : check start target ms = true) : ACEquiv (decode start) (decode target) := by
  unfold check at h
  cases hr : run ms start with
  | none => rw [hr] at h; exact absurd h (by simp)
  | some r =>
    rw [hr] at h
    have h' := of_decide_eq_true h
    have : decode r = decode target := by
      funext k
      simp only [decode]
      rw [h' k, FreeGroup.reduce.self]
    exact (run_sound ms hr).trans (ACEquiv.of_eq this)

/-! ### Stabilization -/

/-- Rename the letters of a rank-two word into rank three (`x ↦ x`, `y ↦ y`). -/
def liftWord (w : Word 2) : Word 3 := w.map fun a => (Fin.castSucc a.1, a.2)

/-- The stabilized start `(U₀, U₁, z)`. -/
def stabStart (U : Fin 2 → Word 2) : Fin 3 → Word 3 := ![liftWord (U 0), liftWord (U 1), [(2, true)]]

theorem decode_stabStart (U : Fin 2 → Word 2) :
    decode (stabStart U) = stabilize (decode U) := by
  funext k
  rcases k with ⟨_ | _ | _ | k, hk⟩
  · simp [decode, stabStart, stabilize, liftWord, FreeGroup.map.mk]
  · simp [decode, stabStart, stabilize, liftWord, FreeGroup.map.mk]
  · simp [decode, stabStart, stabilize]; rfl
  · omega

/-- A passing rank-three check from a stabilized start is a stable AC-equivalence. -/
theorem stablyACEquiv_of_check {U : Fin 2 → Word 2} {target : Fin 3 → Word 3}
    {ms : List (Move 3)} (h : check (stabStart U) target ms = true) :
    StablyACEquiv ⟨2, decode U⟩ ⟨3, decode target⟩ := by
  have h1 : StablyACEquiv ⟨2, decode U⟩ ⟨3, stabilize (decode U)⟩ :=
    Relation.EqvGen.rel _ _ (StableStep.stabilize _)
  have h2 := (check_sound h).to_stably
  rw [decode_stabStart] at h2
  exact Relation.EqvGen.trans _ _ _ h1 h2

theorem stabilize_basis_two : stabilize (basis 2) = basis 3 := by
  funext k
  rcases k with ⟨_ | _ | _ | k, hk⟩
  · simp [stabilize, basis]
  · simp [stabilize, basis]
  · simp [stabilize, basis]
  · omega

/-- The basis `(x, y, z)` as words. -/
def basis3 : Fin 3 → Word 3 := ![[(0, true)], [(1, true)], [(2, true)]]

theorem decode_basis3 : decode basis3 = basis 3 := by
  funext k
  rcases k with ⟨_ | _ | _ | k, hk⟩
  · rfl
  · rfl
  · rfl
  · omega

/-- **Stable AC-triviality from a rank-three certificate**: start `(U₀, U₁, z)`, target `(x, y, z)`. -/
theorem stablyACTrivial_of_check {U : Fin 2 → Word 2} {ms : List (Move 3)}
    (h : check (stabStart U) basis3 ms = true) :
    StablyACEquiv ⟨2, decode U⟩ ⟨2, basis 2⟩ := by
  have h1 := stablyACEquiv_of_check h
  rw [decode_basis3] at h1
  have h2 : StablyACEquiv ⟨2, basis 2⟩ ⟨3, basis 3⟩ := by
    rw [← stabilize_basis_two]
    exact Relation.EqvGen.rel _ _ (StableStep.stabilize _)
  exact Relation.EqvGen.trans _ _ _ h1 (Relation.EqvGen.symm _ _ h2)

/-! ### Controls -/

-- `(xy, y, z)`: invert `y`, multiply, invert `y` gives `(x, y, z)`; as a stabilized start this
-- proves stable AC-triviality of `(xy, y)`.
example : check (stabStart ![[(0, true), (1, true)], [(1, true)]]) basis3
    [.inv 1, .mul 0 1, .inv 1] = true := by decide
example : StablyACEquiv ⟨2, decode ![[(0, true), (1, true)], [(1, true)]]⟩ ⟨2, basis 2⟩ :=
  stablyACTrivial_of_check (ms := [.inv 1, .mul 0 1, .inv 1]) (by decide)
-- negative controls
example : check (stabStart ![[(0, true), (1, true)], [(1, true)]]) basis3 [] = false := by decide
example : check (stabStart ![[(0, true), (1, true)], [(1, true)]]) basis3 [.mul 2 2] = false := by
  decide
example : check (stabStart ![[(0, true), (1, true)], [(1, true)]]) basis3
    [.inv 1, .mul 0 1] = false := by decide

end CertN

end ACResearch.Round24

#print axioms ACResearch.Round24.CertN.check_sound
#print axioms ACResearch.Round24.CertN.stablyACEquiv_of_check
#print axioms ACResearch.Round24.CertN.stablyACTrivial_of_check
