import Mathlib.Data.ZMod.Basic

/-!
# Round 55, track exact: a PSL(2, 11) separation certificate (research/round-55-exact.md §3, §4)

`W = xxxxxxyxYYxyXXXXXy`, `u = xxyxxyxxyxYxy` (V20b bwl 27's 140-line pair).  The two T₃-tileable words that the Lemma 1L′ / S0
program leaves OPEN at σ = 3 are `v₁ = XXYXyyXYYXyyXYxyxYYxyyxYYxy` and `v₂ = XXyyXYxyxYYxyxyxYYxyxYXyyXY`.  With
`A = [[0, 10], [1, 2]]`, `B = [[1, 0], [3, 1]]` in `SL(2, 11)` (upper-case letters = inverses, words read left to right):

* `det_A`, `det_B` — `A, B ∈ SL(2, 11)`;
* `rel_W` — `W(A, B) = I`, so `x ↦ A, y ↦ B` defines a homomorphism `⟨x, y | W⟩ → PSL(2, 11)`;
* `tr_u`, `tr_v₁`, `tr_v₂` — `tr u(A, B) = 10`, `tr v₁(A, B) = 9`, `tr v₂(A, B) = 2`;
* `sep_v₁`, `sep_v₂` — `9 ≠ ±10` and `2 ≠ ±10` in `ZMod 11`.

Since `±tr` is a class function on `PSL(2, p)` and `tr X⁻¹ = tr X` in `SL(2)`, `v₁, v₂` are conjugate neither to `u` nor to `u⁻¹`
in `⟨x, y | W⟩` (Lemma SL, §3.1; that step is on paper).  Only the arithmetic is checked here, by `decide` (kernel evaluation).
-/

namespace ACResearch.Round55.ExactSep

/-- a 2 × 2 matrix over `ZMod 11`, row-major `[[a, b], [c, d]]` -/
structure M2 where
  a : ZMod 11
  b : ZMod 11
  c : ZMod 11
  d : ZMod 11
  deriving DecidableEq

def mul (x y : M2) : M2 :=
  ⟨x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d, x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d⟩

def one : M2 := ⟨1, 0, 0, 1⟩
def negOne : M2 := ⟨10, 0, 0, 10⟩
def det (x : M2) : ZMod 11 := x.a * x.d - x.b * x.c
def tr (x : M2) : ZMod 11 := x.a + x.d

def A : M2 := ⟨0, 10, 1, 2⟩
def B : M2 := ⟨1, 0, 3, 1⟩
/-- inverses of determinant-one matrices: `[[d, -b], [-c, a]]` -/
def Ai : M2 := ⟨2, 1, 10, 0⟩
def Bi : M2 := ⟨1, 0, 8, 1⟩

/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y -/
def img : Fin 4 → M2
  | 0 => A
  | 1 => Ai
  | 2 => B
  | 3 => Bi

def ev (w : List (Fin 4)) : M2 := w.foldl (fun r c => mul r (img c)) one

/-- `W = xxxxxxyxYYxyXXXXXy` -/
def W : List (Fin 4) := [0, 0, 0, 0, 0, 0, 2, 0, 3, 3, 0, 2, 1, 1, 1, 1, 1, 2]
/-- `u = xxyxxyxxyxYxy` -/
def u : List (Fin 4) := [0, 0, 2, 0, 0, 2, 0, 0, 2, 0, 3, 0, 2]
/-- `v₁ = XXYXyyXYYXyyXYxyxYYxyyxYYxy` -/
def v₁ : List (Fin 4) := [1, 1, 3, 1, 2, 2, 1, 3, 3, 1, 2, 2, 1, 3, 0, 2, 0, 3, 3, 0, 2, 2, 0, 3, 3, 0, 2]
/-- `v₂ = XXyyXYxyxYYxyxyxYYxyxYXyyXY` -/
def v₂ : List (Fin 4) := [1, 1, 2, 2, 1, 3, 0, 2, 0, 3, 3, 0, 2, 0, 2, 0, 3, 3, 0, 2, 0, 3, 1, 2, 2, 1, 3]

theorem inv_A : mul A Ai = one ∧ mul Ai A = one := by decide
theorem inv_B : mul B Bi = one ∧ mul Bi B = one := by decide
theorem det_A : det A = 1 := by decide
theorem det_B : det B = 1 := by decide
theorem rel_W : ev W = one := by decide
theorem nonabelian : mul A B ≠ mul B A := by decide
theorem tr_u : tr (ev u) = 10 := by decide
theorem tr_v₁ : tr (ev v₁) = 9 := by decide
theorem tr_v₂ : tr (ev v₂) = 2 := by decide
theorem sep_v₁ : tr (ev v₁) ≠ tr (ev u) ∧ tr (ev v₁) ≠ -tr (ev u) := by decide
theorem sep_v₂ : tr (ev v₂) ≠ tr (ev u) ∧ tr (ev v₂) ≠ -tr (ev u) := by decide

/-- the word lists are the words of the certificate (lengths 18, 13, 27, 27) -/
theorem lengths : W.length = 18 ∧ u.length = 13 ∧ v₁.length = 27 ∧ v₂.length = 27 := by decide

end ACResearch.Round55.ExactSep

#print axioms ACResearch.Round55.ExactSep.rel_W
#print axioms ACResearch.Round55.ExactSep.sep_v₁
#print axioms ACResearch.Round55.ExactSep.sep_v₂
#print axioms ACResearch.Round55.ExactSep.det_A
#print axioms ACResearch.Round55.ExactSep.det_B
#print axioms ACResearch.Round55.ExactSep.inv_A
#print axioms ACResearch.Round55.ExactSep.inv_B
#print axioms ACResearch.Round55.ExactSep.nonabelian
#print axioms ACResearch.Round55.ExactSep.tr_u
#print axioms ACResearch.Round55.ExactSep.tr_v₁
#print axioms ACResearch.Round55.ExactSep.tr_v₂
#print axioms ACResearch.Round55.ExactSep.lengths
