import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.List.GetD

/-!
# Round 50, track en: the arithmetic of the alignment theorem (A_n for every n ≥ 11)

(research/round-50-en.md §1.)  Notation as in Round 49 (`ACResearch.Round49.EnF1Slice`): `Q = ℤ/5 ∗ ℤ/2`, syllables
`0` = `b`, `k ∈ {1,2,3,4}` = `a^k`, weights `|a^k| = min(k, 5 − k)`, `|b| = 1`; letter images
`x ↦ a³ba²ba³b`, `X ↦ ba²ba³ba²`, `y ↦ ba²`, `Y ↦ a³b`; the key `T(n) = P₊^{n−2} J₁ P₋^{n−3} J₂` (Round 49 Lemma 2.0).

* `mplus_ends`, `mminus_ends`: the maximal factor `M₊` of the cyclic key that is a factor of `P₊^∞` is
  `(ba³b) P₊^{n−2} (a³b)` (length `6(n−2)+5`), and `M₋ = (ba³ba²) P₋^{n−3} (ba²ba³b)` (length `6(n−3)+9`): the J-blocks
  match `P₊^∞` / `P₋^∞` on exactly 3 + 2 resp. 4 + 5 syllables.
* `img_phase`: the image of `x` (resp. `X`) occurs in `P₊^∞` (resp. `P₋^∞`) only at phase 0, so a literal stretch letter
  is a period of the stretch.
* `a4_not_image`, `a4_merge_loss`: `a⁴` is not an image syllable; a group of `m ≥ 2` image `a`-syllables merged into `a⁴`
  loses `2m − 1 ≥ 3` (the two `a⁴` of `J₁`, `J₂` cost `≥ 6` outside `M₊ ∪ M₋`, so the pieces have budget `221 − 6 = 215`).
* `weight_triangle`: `|a^r| ≤ |a^e| + |a^{r−e}|` (the junk bound `2 w(z)` of the local search, §1.3).
* `pair_bound_x`, `pair_bound_X`, `single_bound_x`, `single_bound_X`: from the minimal-cost tables of the exhaustive local
  search (`results/round50_en_xfree.txt`, budget 221, MODE 1): two pieces without a good literal letter and total cost
  `≤ 215` have total length `≤ 54` (resp. `55`); one piece has length `≤ 42` (resp. `43`).
* `threshold`: for `n ≥ 11`, `|M₊| > 42`, `|M₊| − 1 > 54`, `|M₋| > 43`, `|M₋| − 1 > 55`, so both regions contain a
  good literal letter in every clean rotation (Theorem 1.6).

All proofs use `decide`, `omega` and `simp` (kernel-checked; no `sorry`, no `native_decide`).
-/

namespace ACResearch.Round50.EnAlign

/-- Syllables: `0` = `b`, `k ∈ {1,2,3,4}` = `a^k`. -/
def sylw (s : ℕ) : ℕ := if s = 0 then 1 else min (s % 5) (5 - s % 5)

def imgx : List ℕ := [3, 0, 2, 0, 3, 0]
def imgX : List ℕ := [0, 2, 0, 3, 0, 2]
def imgy : List ℕ := [0, 2]
def imgY : List ℕ := [3, 0]
def J1 : List ℕ := [3, 0, 4, 0, 3, 0, 2]
def J2 : List ℕ := [0, 2, 0, 3, 0, 4, 0, 3, 0]

/-- `P^∞` read from phase `ph`, first `k` syllables. -/
def perStr (P : List ℕ) (ph k : ℕ) : List ℕ := (List.range k).map (fun i => P.getD ((ph + i) % 6) 0)

/-- `l` is a factor of `P^∞` (some phase). -/
def isFactor (P l : List ℕ) : Bool := (List.range 6).any (fun ph => perStr P ph l.length == l)

/-- The ends of `M₊`: the last 3 syllables of `J₂` and the first 2 of `J₁` continue `P₊^∞` across the stretch
(`J₂` ends at phase 5, `J₁` starts at phase 0), and one more syllable on either side does not. -/
theorem mplus_ends :
    J2.drop 6 = perStr imgx 3 3 ∧ isFactor imgx ((J2.drop 5) ++ imgx) = false ∧
    J1.take 2 = perStr imgx 0 2 ∧ isFactor imgx (imgx ++ J1.take 3) = false := by decide

/-- The ends of `M₋`: the last 4 syllables of `J₁` and the first 5 of `J₂` continue `P₋^∞`. -/
theorem mminus_ends :
    J1.drop 3 = perStr imgX 2 4 ∧ isFactor imgX ((J1.drop 2) ++ imgX) = false ∧
    J2.take 5 = perStr imgX 0 5 ∧ isFactor imgX (imgX ++ J2.take 6) = false := by decide

/-- The lengths: `3 + 6(n−2) + 2` and `4 + 6(n−3) + 5`. -/
theorem m_lengths (n : ℕ) (_h : 3 ≤ n) :
    3 + 6 * (n - 2) + 2 = 6 * (n - 2) + 5 ∧ 4 + 6 * (n - 3) + 5 = 6 * (n - 3) + 9 := by omega

/-- The image of `x` occurs in `P₊^∞` only at phase 0; that of `X` in `P₋^∞` only at phase 0. -/
theorem img_phase :
    (∀ ph < 6, perStr imgx ph 6 = imgx → ph = 0) ∧ (∀ ph < 6, perStr imgX ph 6 = imgX → ph = 0) := by decide

/-- `a⁴` is not a syllable of any letter image (so the `a⁴` of `J₁` and of `J₂` are merged syllables). -/
theorem a4_not_image : (imgx ++ imgX ++ imgy ++ imgY).all (fun s => s != 4) = true := by decide

/-- Image `a`-syllables are `a²` or `a³` (weight 2); a merge of two of them gives `a⁴` only from `a² · a²`, with loss 3. -/
theorem a4_merge_loss :
    (∀ i ∈ [2, 3], ∀ j ∈ [2, 3], (i + j) % 5 = 4 → sylw i + sylw j - sylw 4 = 3) ∧
    (∀ m : ℕ, 2 ≤ m → 3 ≤ 2 * m - 1) := by
  refine ⟨by decide, fun m hm => by omega⟩

/-- The weight on `ℤ/5` is a norm: `|a^r| ≤ |a^e| + |a^{r−e}|` (used for the junk bound `2 w(z)`). -/
theorem weight_triangle : ∀ r < 5, ∀ e < 5, sylw r ≤ sylw e + sylw ((r + 5 - e) % 5) := by decide

/-- Minimal cost of a P₊^∞-factor of length `l` without a good literal `x` (exhaustive local search, budget 221, MODE 1;
lengths `≥ 43` cost more than 221, encoded as 222). Non-decreasing, so it equals its own suffix minimum. -/
def costx (l : ℕ) : ℕ :=
  if l ≤ 12 then 0 else
  [48, 60, 60, 70, 70, 70, 84, 94, 94, 94, 106, 106, 120, 130, 130, 130, 142, 142, 156, 166, 166, 166, 178, 178,
   192, 202, 202, 202, 214, 214].getD (l - 13) 222

/-- The same for `P₋^∞` and `X` (lengths `≥ 44` cost more than 221). -/
def costX (l : ℕ) : ℕ :=
  if l ≤ 12 then 0 else
  [12, 60, 60, 68, 68, 68, 68, 92, 92, 92, 92, 104, 104, 128, 128, 128, 128, 140, 140, 164, 164, 164, 164, 176, 176,
   200, 200, 200, 200, 212, 212].getD (l - 13) 222

theorem costx_mono : ∀ l < 50, costx l ≤ costx (l + 1) := by decide
theorem costX_mono : ∀ l < 50, costX l ≤ costX (l + 1) := by decide

theorem costx_big (l : ℕ) (h : 43 ≤ l) : costx l = 222 := by
  unfold costx
  have h1 : ¬ l ≤ 12 := by omega
  simp only [h1, ite_false]
  exact List.getD_eq_default _ _ (by simp; omega)

theorem costX_big (l : ℕ) (h : 44 ≤ l) : costX l = 222 := by
  unfold costX
  have h1 : ¬ l ≤ 12 := by omega
  simp only [h1, ite_false]
  exact List.getD_eq_default _ _ (by simp; omega)

theorem pair_bound_x_fin : ∀ l1 < 43, ∀ l2 < 43, costx l1 + costx l2 ≤ 215 → l1 + l2 ≤ 54 := by decide
theorem pair_bound_X_fin : ∀ l1 < 44, ∀ l2 < 44, costX l1 + costX l2 ≤ 215 → l1 + l2 ≤ 55 := by decide

/-- **Split case, x side.** Two pieces of total cost `≤ 215` without a good literal `x` have total length `≤ 54`. -/
theorem pair_bound_x (l1 l2 : ℕ) (h : costx l1 + costx l2 ≤ 215) : l1 + l2 ≤ 54 := by
  by_cases h1 : 43 ≤ l1
  · rw [costx_big l1 h1] at h; omega
  by_cases h2 : 43 ≤ l2
  · rw [costx_big l2 h2] at h; omega
  exact pair_bound_x_fin l1 (by omega) l2 (by omega) h

/-- **Split case, X side**: total length `≤ 55`. -/
theorem pair_bound_X (l1 l2 : ℕ) (h : costX l1 + costX l2 ≤ 215) : l1 + l2 ≤ 55 := by
  by_cases h1 : 44 ≤ l1
  · rw [costX_big l1 h1] at h; omega
  by_cases h2 : 44 ≤ l2
  · rw [costX_big l2 h2] at h; omega
  exact pair_bound_X_fin l1 (by omega) l2 (by omega) h

/-- **Contiguous case.** One piece of cost `≤ 215` without a good literal letter has length `≤ 42` (x), `≤ 43` (X). -/
theorem single_bound_x (l : ℕ) (h : costx l ≤ 215) : l ≤ 42 := by
  by_contra hc
  rw [costx_big l (by omega)] at h; omega

theorem single_bound_X (l : ℕ) (h : costX l ≤ 215) : l ≤ 43 := by
  by_contra hc
  rw [costX_big l (by omega)] at h; omega

/-- The budget: `9C − K = 221` (`C = 2n + 22`, `K = 18n − 23`), minus the two `a⁴` merges (`≥ 3` each). -/
theorem budget (n : ℕ) (h : 2 ≤ n) : 9 * (2 * n + 22) - (18 * n - 23) = 221 ∧ 221 - 2 * 3 = 215 := by omega

/-- **Theorem 1.6, arithmetic.** For `n ≥ 11` neither the contiguous nor the split case can avoid a good literal letter:
`|M₊| = 6(n−2)+5`, `|M₋| = 6(n−3)+9`; a split region loses at most one (split) syllable. -/
theorem threshold (n : ℕ) (h : 11 ≤ n) :
    42 < 6 * (n - 2) + 5 ∧ 54 < 6 * (n - 2) + 5 - 1 ∧ 43 < 6 * (n - 3) + 9 ∧ 55 < 6 * (n - 3) + 9 - 1 := by omega

/-- Combined: for `n ≥ 11`, a region `M₊` split into two pieces `l1 + l2 ≥ |M₊| − 1` (resp. contiguous, `l = |M₊|`) cannot
have both (resp. its) pieces without a good literal `x` within the budget 215; the same for `M₋` and `X`. -/
theorem align_x (n l1 l2 : ℕ) (hn : 11 ≤ n) (hl : 6 * (n - 2) + 5 - 1 ≤ l1 + l2) :
    215 < costx l1 + costx l2 := by
  by_contra hc
  have := pair_bound_x l1 l2 (by omega)
  omega

theorem align_X (n l1 l2 : ℕ) (hn : 11 ≤ n) (hl : 6 * (n - 3) + 9 - 1 ≤ l1 + l2) :
    215 < costX l1 + costX l2 := by
  by_contra hc
  have := pair_bound_X l1 l2 (by omega)
  omega

theorem align_x_single (n : ℕ) (hn : 11 ≤ n) : 215 < costx (6 * (n - 2) + 5) := by
  by_contra hc
  have := single_bound_x (6 * (n - 2) + 5) (by omega)
  omega

theorem align_X_single (n : ℕ) (hn : 11 ≤ n) : 215 < costX (6 * (n - 3) + 9) := by
  by_contra hc
  have := single_bound_X (6 * (n - 3) + 9) (by omega)
  omega

end ACResearch.Round50.EnAlign

#print axioms ACResearch.Round50.EnAlign.mplus_ends
#print axioms ACResearch.Round50.EnAlign.mminus_ends
#print axioms ACResearch.Round50.EnAlign.img_phase
#print axioms ACResearch.Round50.EnAlign.a4_not_image
#print axioms ACResearch.Round50.EnAlign.a4_merge_loss
#print axioms ACResearch.Round50.EnAlign.weight_triangle
#print axioms ACResearch.Round50.EnAlign.costx_mono
#print axioms ACResearch.Round50.EnAlign.costX_mono
#print axioms ACResearch.Round50.EnAlign.pair_bound_x
#print axioms ACResearch.Round50.EnAlign.pair_bound_X
#print axioms ACResearch.Round50.EnAlign.single_bound_x
#print axioms ACResearch.Round50.EnAlign.single_bound_X
#print axioms ACResearch.Round50.EnAlign.budget
#print axioms ACResearch.Round50.EnAlign.threshold
#print axioms ACResearch.Round50.EnAlign.align_x
#print axioms ACResearch.Round50.EnAlign.align_X
#print axioms ACResearch.Round50.EnAlign.align_x_single
#print axioms ACResearch.Round50.EnAlign.align_X_single
