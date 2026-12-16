import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Order.Group.Abs
import Mathlib.Algebra.Group.Even

/-!
# Round 47, track en: the arithmetic core of the f₀ slice for all n (research/round-47-en.md §1)

Notation: `h = n - 1`, `P = 2h + 1`.  The f₀ slice words of length `≤ 2h + 24` (frame I, `R_n` frozen) are decomposed into
the pair forest of the free-product reduction of `ν(s)` in `ℤ/P ∗ ℤ/2` (§1.2).

* Charges (Lemma 1.1): the subword strictly inside a cancelling pair has even `χ = 2e_x - e_y`, congruent to `1`, `-1` or `0`
  modulo `P` (pair types `++`, `--`, mixed).  `even_one_mod_abs`: an even integer `≡ 1 (mod P)` has absolute value `≥ 2h`;
  `even_zero_mod_abs`: a non-zero even multiple of `P` has absolute value `≥ 2P`.
* The bound `c''` (Lemma 1.2): `merge_cost` (the triangle step of a merge) and `merge_zero_case` (when the merged exponent
  would vanish between y-letters of opposite sign, the three old exponents already cost `≥ 2h = P - 1`).
* Specialness and descent (Lemma 1.4): `pp_values` (an `x`-power of a `++` pair of length `≤ 2h + 24` is `-h` or `h + 1`),
  `special_congr` (a special value `α h + β` with `α - α₀ = 2(β - β₀)` is `≡ α₀ h + β₀ (mod 2h + 1)` for *every* `h`, so the
  congruences survive `h ↦ h - 1`), `special_unique`, `sum_alpha_eq` (`Σ α = 2t` from the size bound), `chi_descent`
  (`χ = -1 + 2t(2h + 1)` becomes `-1 + 2t(2(h - 1) + 1)`), `alpha_le_two`, `three_leaves`, `large_run`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round47.EnDescent

/-- Charge of a same-sign pair: an even integer congruent to `1` modulo `2h + 1` has absolute value at least `2h`. -/
theorem even_one_mod_abs (h v : ℤ) (hh : 1 ≤ h) (he : Even v) (hm : (2 * h + 1) ∣ (v - 1)) : 2 * h ≤ |v| := by
  obtain ⟨t, ht⟩ := hm
  obtain ⟨w, hw⟩ := he
  rcases lt_trichotomy t 0 with h1 | h1 | h1
  · have ht1 : t ≤ -1 := by omega
    have hv : v ≤ -2 * h := by nlinarith
    rw [abs_of_neg (by linarith)]
    linarith
  · subst h1
    simp at ht
    omega
  · have ht1 : 1 ≤ t := by omega
    have hv : 2 * h + 2 ≤ v := by nlinarith
    rw [abs_of_pos (by linarith)]
    linarith

/-- Charge of a mixed pair: a non-zero even multiple of `2h + 1` has absolute value at least `2(2h + 1)`. -/
theorem even_zero_mod_abs (h v : ℤ) (hh : 1 ≤ h) (he : Even v) (hv0 : v ≠ 0) (hm : (2 * h + 1) ∣ v) :
    2 * (2 * h + 1) ≤ |v| := by
  obtain ⟨t, ht⟩ := hm
  obtain ⟨w, hw⟩ := he
  rcases lt_trichotomy t 0 with h1 | h1 | h1
  · have ht1 : t ≠ -1 := by
      rintro rfl
      omega
    have ht2 : t ≤ -2 := by omega
    have hv : v ≤ -2 * (2 * h + 1) := by nlinarith
    rw [abs_of_neg (by linarith)]
    linarith
  · subst h1
    simp at ht
    exact absurd ht hv0
  · have ht1 : t ≠ 1 := by
      rintro rfl
      omega
    have ht2 : 2 ≤ t := by omega
    have hv : 2 * (2 * h + 1) ≤ v := by nlinarith
    rw [abs_of_pos (by linarith)]
    linarith

/-- The triangle step of a merge: replacing `y x^d₀ y` (with `|A + B| ≤ |d₀|`) by `x^(A+B)` does not increase the
x-length of the merged run. -/
theorem merge_cost (du d0 dv ab : ℤ) (h0 : |ab| ≤ |d0|) : |du + ab + dv| ≤ |du| + |d0| + |dv| := by
  have h1 : |du + ab + dv| ≤ |du + ab| + |dv| := abs_add_le _ _
  have h2 : |du + ab| ≤ |du| + |ab| := abs_add_le _ _
  linarith

/-- The exceptional merge: if the merged exponent `du + ab + dv` vanishes, with `|ab| = h ≤ |d₀|`, then the three old
exponents cost at least `2h`, so replacing the merged run by `x^(±P)` (cost `2h + 1`) loses at most one letter while two
y-letters disappear: `c''` still does not increase. -/
theorem merge_zero_case (h du d0 dv ab : ℤ) (hab : |ab| = h) (hd0 : h ≤ |d0|) (hsum : du + ab + dv = 0) :
    2 * h ≤ |du| + |d0| + |dv| := by
  have h1 : |du + dv| ≤ |du| + |dv| := abs_add_le _ _
  have h2 : du + dv = -ab := by linarith
  rw [h2, abs_neg, hab] at h1
  linarith

/-- An `x`-power of a `++` pair is `M = -h + t(2h + 1)`; if `|M| ≤ 2h + 24` and `h ≥ 24` then `t ∈ {0, 1}`, i.e.
`M ∈ {-h, h + 1}`. -/
theorem pp_values (h M t : ℤ) (hh : 24 ≤ h) (hM : M = -h + t * (2 * h + 1)) (hb : |M| ≤ 2 * h + 24) :
    t = 0 ∨ t = 1 := by
  have hb' := abs_le.mp hb
  rcases lt_trichotomy t 0 with h1 | h1 | h1
  · have : t ≤ -1 := by omega
    nlinarith
  · left; exact h1
  · rcases (show t = 1 ∨ 2 ≤ t by omega) with h2 | h2
    · right; exact h2
    · nlinarith

/-- Special values carry their congruence class for every `h`: if `α - α₀ = 2(β - β₀)` then
`α h + β ≡ α₀ h + β₀ (mod 2h + 1)`. -/
theorem special_congr (α β α₀ β₀ h : ℤ) (hrel : α - α₀ = 2 * (β - β₀)) :
    (2 * h + 1) ∣ (α * h + β) - (α₀ * h + β₀) :=
  ⟨β - β₀, by linear_combination h * hrel⟩

/-- Uniqueness of the special form: `A h + B = t(2h + 1)` with `|t - B| < h` forces `A = 2t` and `B = t`. -/
theorem special_unique (A B t h : ℤ) (hh : 0 < h) (heq : A * h + B = t * (2 * h + 1)) (hs : |t - B| < h) :
    A = 2 * t ∧ B = t := by
  have key : (A - 2 * t) * h = t - B := by linarith
  have hs' := abs_lt.mp hs
  have hA : A = 2 * t := by
    rcases lt_trichotomy (A - 2 * t) 0 with h1 | h1 | h1
    · have : A - 2 * t ≤ -1 := by omega
      nlinarith
    · linarith
    · have : 1 ≤ A - 2 * t := by omega
      nlinarith
  refine ⟨hA, ?_⟩
  rw [hA] at key
  linarith

/-- `Σ α = 2t` (§1.3, step (e)): `(S - 2t) h = R` with `|R| < h` forces `S = 2t`. -/
theorem sum_alpha_eq (S t h R : ℤ) (hh : 0 < h) (heq : (S - 2 * t) * h = R) (hR : |R| < h) : S = 2 * t := by
  have hR' := abs_lt.mp hR
  rcases lt_trichotomy (S - 2 * t) 0 with h1 | h1 | h1
  · have : S - 2 * t ≤ -1 := by omega
    nlinarith
  · linarith
  · have : 1 ≤ S - 2 * t := by omega
    nlinarith

/-- The descent keeps `χ` in its class: with `Σ α = 2t` and `χ = -1 + 2t(2h + 1)`, the descended word has
`χ - 2 Σ α = -1 + 2t(2(h - 1) + 1)`; in particular slice words (`t = 0`, `χ = -1`) go to slice words. -/
theorem chi_descent (h t A χ : ℤ) (hA : A = 2 * t) (hχ : χ = -1 + 2 * t * (2 * h + 1)) :
    χ - 2 * A = -1 + 2 * t * (2 * (h - 1) + 1) := by
  subst hA hχ
  ring

/-- `|α_S| ≤ 2` for a node sum `S = α h + β` with `|β| ≤ 4` and `|S| ≤ 2h + 24`, once `h ≥ 29`. -/
theorem alpha_le_two (α β S h : ℤ) (hh : 29 ≤ h) (hS : S = α * h + β) (hβ : |β| ≤ 4) (hL : |S| ≤ 2 * h + 24) :
    |α| ≤ 2 := by
  have hβ' := abs_le.mp hβ
  have hL' := abs_le.mp hL
  rw [abs_le]
  constructor
  · by_contra hc
    have : α ≤ -3 := by omega
    nlinarith
  · by_contra hc
    have : 3 ≤ α := by omega
    nlinarith

/-- At most two leaves: three leaves (each a run of length `≥ h` between two y-letters) plus the 11 surviving y-letters
already exceed `2h + 24` once `h ≥ 8`. -/
theorem three_leaves (h : ℤ) (hh : 8 ≤ h) : 2 * h + 24 < 11 + 3 * (h + 2) := by omega

/-- A large run exists: three runs of one sign summing to at least `h - 4` (`h ≥ 11`) contain one of length `≥ 3 > 2`. -/
theorem large_run (x1 x2 x3 h : ℤ) (hh : 11 ≤ h) (hs : h - 4 ≤ x1 + x2 + x3) : 3 ≤ x1 ∨ 3 ≤ x2 ∨ 3 ≤ x3 := by
  omega

end ACResearch.Round47.EnDescent

#print axioms ACResearch.Round47.EnDescent.even_one_mod_abs
#print axioms ACResearch.Round47.EnDescent.even_zero_mod_abs
#print axioms ACResearch.Round47.EnDescent.merge_cost
#print axioms ACResearch.Round47.EnDescent.merge_zero_case
#print axioms ACResearch.Round47.EnDescent.pp_values
#print axioms ACResearch.Round47.EnDescent.special_congr
#print axioms ACResearch.Round47.EnDescent.special_unique
#print axioms ACResearch.Round47.EnDescent.sum_alpha_eq
#print axioms ACResearch.Round47.EnDescent.chi_descent
#print axioms ACResearch.Round47.EnDescent.alpha_le_two
#print axioms ACResearch.Round47.EnDescent.three_leaves
#print axioms ACResearch.Round47.EnDescent.large_run
