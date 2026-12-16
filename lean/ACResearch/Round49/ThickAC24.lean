import Mathlib.Tactic

/-!
# Round 49, track thick: the second wave-free-only S³ orbit U₂₄, the knot structure of O\* and U₂₄, and the hole count of Lemma D

research/round-49-thick.md §2–§3.

* **U₂₄ is AC-trivial.**  U₂₄ = (xYYZY, xZZyZZy, xYzyxZZyZXZY) (minimal length 24, a single Whitehead-minimal
  representative, all of whose diagrams are wave-free: computed) is carried to the free basis (Y, Z, X) by the 21
  elementary AC moves of `certificates/round49_thick_ac_U24.json` (found by `experiments/round47_thick_acpath.py`,
  accepted by `experiments/round24_coordinator_acverify.py`).  The word/move machinery below is copied from
  `ACResearch/Round48/ThickAC.lean` (Round 48, track thick) so that this file is self-contained.
* **Lemma D, hole count.**  A curve in the 2g-holed β-cut sphere that separates the hole sets S and S̄ with
  |S| + |S̄| = 2g and |S|, |S̄| ≥ 1 gives a new relator that is a product of conjugates of r_a^{±1} and of
  min(|S|, |S̄|) − 1 ≤ g − 1 conjugates of the other relators (`lemmaD_count`).

* **O\* and U₂₄ after the Tietze move x = yzyy.**  Explicit AC moves carry O\* to (xYYZY, yzyyZZyZZy, zYY) and U₂₄ to
  (xYYZY, yzyyZZyZZy, yyyZZ) (`ostar_tietze`, `u24_tietze`): the same knot relator yzyyZZyZZy, two meridian words
  (research/round-49-thick.md §4.2).  From the first, the substitution z = y² reaches the basis (`ostar_ac_via_knot`,
  the moves of `certificates/round49_thick_ac_Ostar_knot.json`).

No `sorry`, no `native_decide` (the AC computations are checked by `decide`).
-/

namespace ACResearch.Round49.ThickAC24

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

/-- U₂₄ = (xYYZY, xZZyZZy, xYzyxZZyZXZY). -/
def u24 : List Word :=
  [[(0, false), (1, true), (1, true), (2, true), (1, true)],
   [(0, false), (2, true), (2, true), (1, false), (2, true), (2, true), (1, false)],
   [(0, false), (1, true), (2, false), (1, false), (0, false), (2, true), (2, true), (1, false), (2, true), (0, true), (2, true), (1, true)]]

/-- The 21 moves of `certificates/round49_thick_ac_U24.json`. -/
def cert24 : List Move :=
  [.conj 1 [(0, false), (1, true), (2, false), (2, false), (2, false), (1, true), (2, false), (2, false), (0, true)],
   .mulR 2 1 true,
   .conj 1 [(0, false), (2, true), (2, true), (1, false), (2, true), (2, true), (2, true), (1, false), (0, true)],
   .conj 0 [(0, false), (1, true), (2, false), (1, false), (0, false), (2, true), (2, true), (1, false), (2, true), (0, true), (1, false), (1, false), (0, true)],
   .mulR 2 0 true,
   .conj 0 [(0, false), (1, true), (1, true), (0, false), (2, false), (1, true), (2, false), (2, false), (0, true), (1, true), (2, true), (1, false), (0, true)],
   .conj 2 [(0, false), (2, true), (2, true), (1, false), (0, true), (1, false), (2, false), (0, false), (2, false), (1, true), (2, false), (2, false), (0, true), (1, true), (2, true), (1, false), (0, true)],
   .mulR 0 2 false,
   .conj 2 [(0, false), (1, true), (2, false), (1, false), (0, false), (2, true), (2, true), (1, false), (2, true), (0, true), (2, true), (1, true), (0, false), (1, true), (2, false), (2, false), (0, true)],
   .conj 0 [(1, false), (0, true)],
   .mulR 1 0 false,
   .conj 0 [(0, false), (1, true)],
   .conj 0 [(2, false), (0, true)],
   .conj 1 [(1, true)],
   .conj 2 [(1, true), (0, false), (2, true), (2, true), (1, false), (0, true), (1, false), (2, false), (0, false), (2, false), (1, true), (2, false), (2, false), (0, true), (1, true), (2, true), (1, false), (0, true)],
   .mulL 1 2 false,
   .mulL 0 1 false,
   .mulR 2 0 false,
   .mulL 1 0 false,
   .mulL 2 1 false,
   .mulL 2 1 false]

/-- (Y, Z, X): the inverses of the generators, in another order — a free basis. -/
def basisYZX : List Word := [[(1, true)], [(2, true)], [(0, true)]]

theorem run_cert24 : run u24 cert24 = basisYZX := by decide

/-- **U₂₄ is AC-trivial**: it is carried to the free basis (Y, Z, X) by elementary AC moves. -/
theorem u24_ac : Relation.ReflTransGen Step u24 basisYZX := by
  have h := run_reach cert24 u24
  rw [run_cert24] at h
  exact h

/-- O\* = (xYYZY, xZZyZZy, xYzzXZXyzy) (Round 48). -/
def ostar : List Word :=
  [[(0, false), (1, true), (1, true), (2, true), (1, true)],
   [(0, false), (2, true), (2, true), (1, false), (2, true), (2, true), (1, false)],
   [(0, false), (1, true), (2, false), (2, false), (0, true), (2, true), (0, true), (1, false), (2, false), (1, false)]]

/-- AC moves realising the Tietze move x = yzyy (from r₁) in r₂, r₃ of O\*, then cyclic reduction of r₃. -/
def tz_ostar : List Move := [
  Move.conj 1 [],
  Move.mulL 1 0 true,
  Move.conj 2 [],
  Move.mulL 2 0 true,
  Move.conj 2 [(2, true), (0, true), (1, false), (2, false), (1, false)],
  Move.mulR 2 0 false,
  Move.conj 2 [(1, false), (2, false), (1, false), (1, false), (2, false), (1, false), (2, false), (2, false), (1, true), (1, true), (2, true), (1, true)],
  Move.mulR 2 0 false,
  Move.conj 2 [(1, true)],
  Move.conj 2 [(2, true)],
  Move.conj 2 [(1, true)],
  Move.conj 2 [(1, true)],
  Move.conj 2 [(2, true)],
  Move.conj 2 [(1, true)],
  Move.conj 2 [(2, true)]]
/-- (xYYZY, yzyyZZyZZy, zYY): r₂ is the knot relator, r₃ the meridian z·y⁻² (§4.2). -/
def tz_ostar_end : List Word := [[(0, false), (1, true), (1, true), (2, true), (1, true)], [(1, false), (2, false), (1, false), (1, false), (2, true), (2, true), (1, false), (2, true), (2, true), (1, false)], [(2, false), (1, true), (1, true)]]
/-- The same for U₂₄. -/
def tz_u24 : List Move := [
  Move.conj 1 [],
  Move.mulL 1 0 true,
  Move.conj 2 [],
  Move.mulL 2 0 true,
  Move.conj 2 [(1, true), (2, true), (1, true), (2, true), (1, true)],
  Move.mulL 2 0 true,
  Move.conj 2 [(1, false), (2, false), (1, false)],
  Move.mulR 2 0 false,
  Move.conj 2 [(1, true)],
  Move.conj 2 [(2, true)],
  Move.conj 2 [(1, true)],
  Move.conj 2 [(1, true)],
  Move.conj 2 [(2, true)],
  Move.conj 2 [(2, false), (2, false), (1, true), (1, true)]]
/-- (xYYZY, yzyyZZyZZy, yyyZZ): the same knot relator, meridian y³·z⁻² (§4.2). -/
def tz_u24_end : List Word := [[(0, false), (1, true), (1, true), (2, true), (1, true)], [(1, false), (2, false), (1, false), (1, false), (2, true), (2, true), (1, false), (2, true), (2, true), (1, false)], [(1, false), (1, false), (1, false), (2, true), (2, true)]]


theorem run_tz_ostar : run ostar tz_ostar = tz_ostar_end := by decide

theorem run_tz_u24 : run u24 tz_u24 = tz_u24_end := by decide

/-- **O\* is AC-equivalent to (xYYZY, yzyyZZyZZy, zYY)**: after the Tietze move x = yzyy, O\* is
⟨y, z | yzyyZZyZZy, z = y²⟩ (§4.2). -/
theorem ostar_tietze : Relation.ReflTransGen Step ostar tz_ostar_end := by
  have h := run_reach tz_ostar ostar
  rw [run_tz_ostar] at h
  exact h

/-- **U₂₄ is AC-equivalent to (xYYZY, yzyyZZyZZy, yyyZZ)**: the same two-handle part, the meridian y³z⁻². -/
theorem u24_tietze : Relation.ReflTransGen Step u24 tz_u24_end := by
  have h := run_reach tz_u24 u24
  rw [run_tz_u24] at h
  exact h

/-- The two Tietze-reduced presentations share r₁ and r₂ and differ only in the meridian word. -/
theorem tz_same_pair : tz_ostar_end.take 2 = tz_u24_end.take 2 := by decide

/-- From (xYYZY, yzyyZZyZZy, zYY) to the basis: substitute z = y² in r₂ (leaving y⁻¹), then clear r₃ and r₁. -/
def ac_ostar_end : List Move := [
  Move.conj 1 [(1, true)],
  Move.mulL 1 2 true,
  Move.conj 1 [(2, true), (1, false), (2, true), (2, true), (1, false), (1, false)],
  Move.mulR 1 2 false,
  Move.conj 1 [(1, false), (2, true), (2, true), (1, false), (1, false), (1, false), (1, false)],
  Move.mulR 1 2 false,
  Move.conj 1 [(2, true), (1, false), (1, false)],
  Move.mulR 1 2 false,
  Move.conj 1 [(1, false)],
  Move.mulR 1 2 false,
  Move.inv 1,
  Move.conj 2 [(1, true)],
  Move.mulR 2 1 false,
  Move.conj 2 [(2, false)],
  Move.mulR 2 1 false,
  Move.conj 0 [(1, true), (2, true), (1, true)],
  Move.mulR 0 1 false,
  Move.conj 0 [(2, true), (1, true), (0, false)],
  Move.mulR 0 1 false,
  Move.conj 0 [(0, false)],
  Move.mulR 0 1 false,
  Move.conj 0 [],
  Move.mulR 0 2 false]
/-- The free basis (x, y, z). -/
def basisXYZ : List Word := [[(0, false)], [(1, false)], [(2, false)]]

theorem run_ac_ostar_end : run tz_ostar_end ac_ostar_end = basisXYZ := by decide

/-- **O\* is AC-trivial through its knot structure**: Tietze move x = yzyy, then the meridian substitution z = y². -/
theorem ostar_ac_via_knot : Relation.ReflTransGen Step ostar basisXYZ := by
  have h := run_reach ac_ostar_end tz_ostar_end
  rw [run_ac_ostar_end] at h
  exact ostar_tietze.trans h

/-- The hole count of Lemma D (and of Round 47's Lemma W): a separating curve in the 2g-holed sphere with
`s + s' = 2g`, `1 ≤ s`, `1 ≤ s'` uses at most `g - 1` conjugates of relators other than `r_a`. -/
theorem lemmaD_count (g s s' : Nat) (h : s + s' = 2 * g) (hs : 1 ≤ s) (hs' : 1 ≤ s') :
    min s s' - 1 ≤ g - 1 := by
  omega

/-- Genus 3: at most two conjugates. -/
theorem lemmaD_count_g3 (s s' : Nat) (h : s + s' = 6) (hs : 1 ≤ s) (hs' : 1 ≤ s') : min s s' - 1 ≤ 2 := by
  omega

end ACResearch.Round49.ThickAC24

#print axioms ACResearch.Round49.ThickAC24.run_reach
#print axioms ACResearch.Round49.ThickAC24.run_cert24
#print axioms ACResearch.Round49.ThickAC24.u24_ac
#print axioms ACResearch.Round49.ThickAC24.lemmaD_count
#print axioms ACResearch.Round49.ThickAC24.lemmaD_count_g3
#print axioms ACResearch.Round49.ThickAC24.run_tz_ostar
#print axioms ACResearch.Round49.ThickAC24.run_tz_u24
#print axioms ACResearch.Round49.ThickAC24.ostar_tietze
#print axioms ACResearch.Round49.ThickAC24.u24_tietze
#print axioms ACResearch.Round49.ThickAC24.tz_same_pair
#print axioms ACResearch.Round49.ThickAC24.run_ac_ostar_end
#print axioms ACResearch.Round49.ThickAC24.ostar_ac_via_knot
