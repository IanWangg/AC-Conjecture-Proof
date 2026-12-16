import Mathlib.Data.Set.Lattice.Order
import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith


/-!
# Round 46, track en: the torus-ball closure (research/round-46-en.md §1–§2)

* `cl`, `cl_mono`, `cl_le_of_seeds_le` — the closure of a seed set under a monotone step operator is monotone in the seeds
  (the abstract form of Proposition 2.2: every Round 40 seed state lies in a base torus ball, so the Round 37-cap closure
  `Cl(n, 0)` is contained in the torus-ball closure `Cl⁺(n, 0)`, whatever the step operator of the engine is, as long as it is
  monotone); `cl_saturated` — a seed set that is closed under the extra (torus-ball) step gives a closure closed under the
  combined step (the fixed-point form of torus saturation, §2.3).
* `f0_exp_n`, `f0_exp_nm1` — the residues used in the f₀ key (§1.2): `1 - n ≡ n` and `-n ≡ n - 1` modulo `P = 2n - 1`.
* `f0_wt_big`, `f0_wt_one`, `f0_weight`, `f0_margin` — the f₀ Lemma E weight: the cyclic normal form of `ν(W_E)` has 11
  x-syllables with symmetric residues `-(n-1)` (6 times), `n - 1` (3 times), `-1` (2 times) and 11 y-syllables; with
  `wt r = min r (P - r)` its weight is `9 n + 4`, which exceeds the cap `L = 2 n + 22` by `7 n - 18 > 0` for `n ≥ 3`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round46.EnBall

section closure

variable {α : Type*}

/-- The closure of the seed set `S` under the step operator `step`: the least `T ⊇ S` with `step T ⊆ T`. -/
def cl (step : Set α → Set α) (S : Set α) : Set α :=
  ⋂₀ {T | S ⊆ T ∧ step T ⊆ T}

theorem seeds_subset_cl (step : Set α → Set α) (S : Set α) : S ⊆ cl step S := by
  intro x hx
  simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq]
  intro T hT
  exact hT.1 hx

/-- Monotone in the seeds: no hypothesis on `step` is needed for this direction. -/
theorem cl_mono (step : Set α → Set α) {S S' : Set α} (h : S ⊆ S') : cl step S ⊆ cl step S' := by
  intro x hx
  simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq] at hx ⊢
  intro T hT
  exact hx T ⟨h.trans hT.1, hT.2⟩

/-- If the step operator is monotone, the closure is closed under it. -/
theorem step_cl_subset (step : Set α → Set α) (hmono : Monotone step) (S : Set α) :
    step (cl step S) ⊆ cl step S := by
  intro x hx
  simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq]
  intro T hT
  have hsub : cl step S ⊆ T := by
    intro y hy
    simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq] at hy
    exact hy T hT
  exact hT.2 (hmono hsub hx)

/-- Proposition 2.2 (abstract form): if every seed of `S` lies in the seed set `B` (the base torus balls), the closure of `S`
is contained in the closure of `B`. -/
theorem cl_le_of_seeds_le (step : Set α → Set α) {S B : Set α} (h : S ⊆ B) : cl step S ⊆ cl step B :=
  cl_mono step h

/-- Torus saturation (§2.3, fixed-point form): if the closure `C = cl step S` is closed under a second monotone step `tstep`
(the torus-ball step), then `C` is the closure of `S` under the combined step `step ∪ tstep`. -/
theorem cl_saturated (step tstep : Set α → Set α) (hmono : Monotone step) (S : Set α)
    (hsat : tstep (cl step S) ⊆ cl step S) :
    cl (fun T => step T ∪ tstep T) S = cl step S := by
  apply Set.Subset.antisymm
  · intro x hx
    simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq] at hx
    exact hx (cl step S) ⟨seeds_subset_cl step S,
      Set.union_subset (step_cl_subset step hmono S) hsat⟩
  · intro x hx
    simp only [cl, Set.mem_sInter, Set.mem_ofPred_eq] at hx ⊢
    intro T hT
    exact hx T ⟨hT.1, (Set.subset_union_left).trans hT.2⟩

end closure

section f0

/-- `1 - n ≡ n (mod 2n - 1)`. -/
theorem f0_exp_n (n : ℤ) : (1 - n) ≡ n [ZMOD (2 * n - 1)] := by
  apply Int.ModEq.symm
  rw [Int.modEq_iff_dvd]
  exact ⟨-1, by ring⟩

/-- `-n ≡ n - 1 (mod 2n - 1)`. -/
theorem f0_exp_nm1 (n : ℤ) : (-n) ≡ (n - 1) [ZMOD (2 * n - 1)] := by
  apply Int.ModEq.symm
  rw [Int.modEq_iff_dvd]
  exact ⟨-1, by ring⟩

/-- Lemma E weight of an x-syllable with residue `r ∈ [0, P)`. -/
def wt (P r : ℕ) : ℕ := min r (P - r)

/-- The residues `n - 1` and `n = P - (n - 1)` both have weight `n - 1` when `P = 2n - 1`. -/
theorem f0_wt_big (n : ℕ) (hn : 1 ≤ n) : wt (2 * n - 1) (n - 1) = n - 1 ∧ wt (2 * n - 1) n = n - 1 := by
  constructor <;> simp only [wt] <;> omega

/-- The residue `P - 1` (i.e. `-1`) has weight `1` when `P ≥ 2`. -/
theorem f0_wt_one (P : ℕ) (hP : 2 ≤ P) : wt P (P - 1) = 1 := by
  simp only [wt]; omega

/-- The f₀ key weight: six syllables of residue `n` (`≡ -(n-1)`), three of residue `n - 1`, two of residue `P - 1`, and
eleven y-syllables. -/
theorem f0_weight (n : ℕ) (hn : 2 ≤ n) :
    6 * wt (2 * n - 1) n + 3 * wt (2 * n - 1) (n - 1) + 2 * wt (2 * n - 1) (2 * n - 1 - 1) + 11 = 9 * n + 4 := by
  have h1 := f0_wt_big n (by omega)
  have h2 := f0_wt_one (2 * n - 1) (by omega)
  rw [h1.1, h1.2, h2]
  omega

/-- The f₀ weight exceeds the closure cap `L = 2n + 22` by `7n - 18`, positive for `n ≥ 3`. -/
theorem f0_margin (n : ℤ) (hn : 3 ≤ n) : (9 * n + 4) - (2 * n + 22) = 7 * n - 18 ∧ 0 < 7 * n - 18 := by
  constructor <;> omega

end f0

end ACResearch.Round46.EnBall

#print axioms ACResearch.Round46.EnBall.cl_mono
#print axioms ACResearch.Round46.EnBall.step_cl_subset
#print axioms ACResearch.Round46.EnBall.cl_le_of_seeds_le
#print axioms ACResearch.Round46.EnBall.cl_saturated
#print axioms ACResearch.Round46.EnBall.f0_exp_n
#print axioms ACResearch.Round46.EnBall.f0_exp_nm1
#print axioms ACResearch.Round46.EnBall.f0_wt_big
#print axioms ACResearch.Round46.EnBall.f0_wt_one
#print axioms ACResearch.Round46.EnBall.f0_weight
#print axioms ACResearch.Round46.EnBall.f0_margin
