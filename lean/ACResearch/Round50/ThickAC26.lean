import Mathlib.Tactic

/-!
# Round 50, track thick: the third wave-free-only S³ orbit U₂₆

research/round-50-thick.md §2.

* **U₂₆ is AC-trivial.**  U₂₆ = (xYYZXZy, xyzyyXzYz, xyxYYZXzYz) (minimal length 26, a single Whitehead-minimal
  representative with a single diagram, which is wave-free: computed) is carried to the free basis (x, y, z) by the
  21 elementary AC moves of `certificates/round50_thick_ac_U26.json` (found by `experiments/round47_thick_acpath.py`
  inside the orbit's own length, accepted by `experiments/round24_coordinator_acverify.py`).  So its group is
  trivial and its diagram is a genus-3 Heegaard diagram of S³ (external: Perelman); it is the only wave-free-only S³
  orbit with m ∈ {25, 26} found by this round's classification, and the third counterexample to Round 47's W3.
* The word/move machinery is copied from `ACResearch/Round49/ThickAC24.lean` (itself from Round 48's
  `ThickAC.lean`) so that this file is self-contained.

No `sorry`, no `native_decide` (the AC computation is checked by `decide`).
-/

namespace ACResearch.Round50.ThickAC26

/-- A letter: generator index (0, 1, 2 = x, y, z) and inversion flag (`true` = inverse). -/
abbrev Letter := Fin 3 × Bool
/-- A word in the free group F(x, y, z). -/
abbrev Word := List Letter

/-- The inverse letter. -/
def linv (a : Letter) : Letter := (a.1, !a.2)

/-- One step of stack-based free reduction (the stack holds the reduced prefix, reversed). -/
def push (acc : Word) (a : Letter) : Word :=
  match acc with
  | b :: t => if b = linv a then t else a :: b :: t
  | [] => [a]

/-- Free reduction. -/
def red (w : Word) : Word := (w.foldl push []).reverse

/-- The inverse word. -/
def winv (w : Word) : Word := (w.map linv).reverse

/-- `pw true w = w⁻¹`, `pw false w = w`. -/
def pw (s : Bool) (w : Word) : Word := if s then winv w else w

/-- One elementary Andrews–Curtis move on a list of relators. -/
inductive Step : List Word → List Word → Prop
  | inv (t : List Word) (i : Nat) : Step t (t.set i (winv (t.getD i [])))
  | mulR (t : List Word) (i j : Nat) (s : Bool) (h : i ≠ j) :
      Step t (t.set i (red (t.getD i [] ++ pw s (t.getD j []))))
  | mulL (t : List Word) (i j : Nat) (s : Bool) (h : i ≠ j) :
      Step t (t.set i (red (pw s (t.getD j []) ++ t.getD i [])))
  | conj (t : List Word) (i : Nat) (g : Word) : Step t (t.set i (red (g ++ t.getD i [] ++ winv g)))
  | swap (t : List Word) (i j : Nat) : Step t ((t.set i (t.getD j [])).set j (t.getD i []))

/-- Moves as data. -/
inductive Move
  | inv (i : Nat)
  | mulR (i j : Nat) (s : Bool)
  | mulL (i j : Nat) (s : Bool)
  | conj (i : Nat) (g : Word)
  | swap (i j : Nat)

/-- The effect of a move (a product with `i = j` is ignored). -/
def apply (t : List Word) : Move → List Word
  | .inv i => t.set i (winv (t.getD i []))
  | .mulR i j s => if i = j then t else t.set i (red (t.getD i [] ++ pw s (t.getD j [])))
  | .mulL i j s => if i = j then t else t.set i (red (pw s (t.getD j []) ++ t.getD i []))
  | .conj i g => t.set i (red (g ++ t.getD i [] ++ winv g))
  | .swap i j => (t.set i (t.getD j [])).set j (t.getD i [])

/-- Run a list of moves. -/
def run (t : List Word) (ms : List Move) : List Word := ms.foldl apply t

theorem apply_reach (t : List Word) (m : Move) : Relation.ReflTransGen Step t (apply t m) := by
  cases m with
  | inv i => exact Relation.ReflTransGen.single (Step.inv t i)
  | mulR i j s =>
    by_cases h : i = j
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.refl
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.single (Step.mulR t i j s h)
  | mulL i j s =>
    by_cases h : i = j
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.refl
    · simp only [apply, h, ↓reduceIte]; exact Relation.ReflTransGen.single (Step.mulL t i j s h)
  | conj i g => exact Relation.ReflTransGen.single (Step.conj t i g)
  | swap i j => exact Relation.ReflTransGen.single (Step.swap t i j)

/-- Running any list of moves is a chain of elementary AC moves. -/
theorem run_reach (ms : List Move) : ∀ t : List Word, Relation.ReflTransGen Step t (run t ms) := by
  induction ms with
  | nil => intro t; exact Relation.ReflTransGen.refl
  | cons m ms ih =>
    intro t
    exact (apply_reach t m).trans (ih (apply t m))


/-- U₂₆ = (xYYZXZy, xyzyyXzYz, xyxYYZXzYz). -/
def u26 : List Word :=
  [[(0, false), (1, true), (1, true), (2, true), (0, true), (2, true), (1, false)],
   [(0, false), (1, false), (2, false), (1, false), (1, false), (0, true), (2, false), (1, true), (2, false)],
   [(0, false), (1, false), (0, false), (1, true), (1, true), (2, true), (0, true), (2, false), (1, true), (2, false)]]
/-- The 21 moves of the certificate (21 from `round47_thick_acpath.py`, 0 Nielsen moves). -/
def cert_u26 : List Move :=
  [.conj 0 [(0, false), (2, false), (0, false), (2, false), (1, false), (1, false), (0, true)],
   .mulR 2 0 true,
   .conj 0 [(0, false), (1, true), (1, true), (2, true), (0, true), (2, true), (0, true)],
   .conj 2 [(2, true), (0, false), (2, false), (1, false), (1, false), (0, true), (1, true), (0, true)],
   .mulR 0 2 false,
   .conj 2 [(0, false), (1, false), (0, false), (1, true), (1, true), (2, true), (0, true), (2, false)],
   .conj 2 [(2, true), (1, false), (2, true), (0, false), (2, false), (1, false), (1, false), (0, true), (1, true), (0, true)],
   .mulR 1 2 true,
   .conj 2 [(0, false), (1, false), (0, false), (1, true), (1, true), (2, true), (0, true), (2, false), (1, true), (2, false)],
   .conj 0 [(0, false), (1, false), (1, false), (0, true)],
   .mulR 1 0 false,
   .conj 0 [(0, false), (1, true), (1, true), (0, true)],
   .conj 0 [(1, true), (2, false)],
   .conj 1 [(0, true)],
   .conj 2 [(0, false), (2, false), (1, false), (1, false), (0, true), (1, true), (0, true)],
   .mulR 2 1 true,
   .mulR 2 0 true,
   .mulR 1 2 true,
   .mulR 0 1 false,
   .mulL 0 1 false,
   .mulL 0 2 true]
def final_u26 : List Word := [[(0, false)], [(1, false)], [(2, false)]]

theorem run_cert26 : run u26 cert_u26 = final_u26 := by decide

/-- The final tuple is the free basis (x, y, z). -/
theorem final_is_basis : final_u26 = [[(0, false)], [(1, false)], [(2, false)]] := by decide

/-- **U₂₆ is AC-trivial**: it is carried to the free basis (x, y, z) by elementary AC moves. -/
theorem u26_ac : Relation.ReflTransGen Step u26 [[(0, false)], [(1, false)], [(2, false)]] := by
  have h := run_reach cert_u26 u26
  rw [run_cert26, final_is_basis] at h
  exact h

end ACResearch.Round50.ThickAC26

#print axioms ACResearch.Round50.ThickAC26.run_reach
#print axioms ACResearch.Round50.ThickAC26.run_cert26
#print axioms ACResearch.Round50.ThickAC26.final_is_basis
#print axioms ACResearch.Round50.ThickAC26.u26_ac
