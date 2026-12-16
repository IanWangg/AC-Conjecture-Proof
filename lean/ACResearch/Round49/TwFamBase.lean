/-
Round 49, track `twfam` (research/round-49-twfam.md §3, §2): the integer cores of the base-point lemma and of the
P = 7 box bounds.

Base points.  A twist orbit through a primitive u = (m_u, n_u) is indexed by (s, k), s = ±1, k ∈ ℤ; its occurrence
(u, s, k) has second frame vector d = s·d_u + k·u, where d_u is the Farey parent of u chosen by the Stern–Brocot basis,
so 0 < n_{d_u} < n_u when n_u ≥ 2.  The base points are (s, k) = (1, 0) and (−1, 1) (d = d_u and d = u − d_u).
* `basepoint_iff`: for 0 < r < n, s = ±1: 0 < s·r + k·n < n  ↔  (s, k) ∈ {(1, 0), (−1, 1)}.
  So an occurrence is at a base point iff 0 < n_d / n_u < 1, i.e. (Möbius map ξ ↦ det(d, ξ)/det(u, ξ), which sends
  d ↦ 0, u ↦ ∞, u − d ↦ 1 and ∞ ↦ n_d/n_u) iff ∞ lies in the open arc between d and u − d not containing u.
* `basepoint_den_ge_two`: 0 < n_d < n_u forces n_u ≥ 2 (type I cosets are only met at |n_u| ≥ 2).
* `cross_ratio_identities`: the three values of that Möbius map (as polynomial identities).

P = 7 boxes.
* `slice0_height`: on slice 0 of the {3, 7/2}-funnel (3 ≤ ξ ≤ 10/3), χ₇(u) = n(2ξ − 7) + 2·err with |err| ≤ 10 and
  |χ₇(u)| ≤ K give |n| ≤ 3(K + 20).
* `box_numbers`: K = 12 + 3s* (L = 22) for s* = 108, 144, 164 and K = 18 + 3s* (L = 34) for s* = 164, with the
  slice-0 heights 3(K + 20).
* Γ₇ = ⟨m₁, m₂, m₃⟩ (m₁ = diag(1, −1), m₂ = R₇ = (1, −7; 0, −1), m₃ = (1, 0; 2, −1)) preserves "row 1 ≡ (1, 0)
  mod 7, row 2 ≡ (0, 1) mod 2" (`gamma7_cong`), hence −I ∉ Γ₇ (`neg_one_not_mem_gamma7`): the −u half of every box is
  not Γ₇-equivalent to the +u half and is handled by θ (θ(ρ̄₇c₇) ~ ρ̄₇(c₇)⁻¹, computed).
-/
import Mathlib.Tactic

namespace ACResearch.Round49.TwFamBase

/-- The base-point criterion (integer core). -/
theorem basepoint_iff (n r k s : ℤ) (hs : s = 1 ∨ s = -1) (hr : 0 < r) (hrn : r < n) :
    (0 < s * r + k * n ∧ s * r + k * n < n) ↔ ((s = 1 ∧ k = 0) ∨ (s = -1 ∧ k = 1)) := by
  have hn : 0 < n := lt_trans hr hrn
  constructor
  · rintro ⟨h1, h2⟩
    rcases hs with rfl | rfl
    · left
      refine ⟨rfl, ?_⟩
      rcases lt_trichotomy k 0 with hk | hk | hk
      · exfalso
        have : k * n ≤ -n := by nlinarith
        linarith
      · exact hk
      · exfalso
        have : n ≤ k * n := by nlinarith
        linarith
    · right
      refine ⟨rfl, ?_⟩
      rcases lt_trichotomy k 1 with hk | hk | hk
      · exfalso
        have : k * n ≤ 0 := by nlinarith
        linarith
      · exact hk
      · exfalso
        have : 2 * n ≤ k * n := by nlinarith
        linarith
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · constructor <;> linarith
    · constructor <;> linarith

/-- An occurrence strictly between 0 and n_u forces n_u ≥ 2. -/
theorem basepoint_den_ge_two (nd nu : ℤ) (h1 : 0 < nd) (h2 : nd < nu) : 2 ≤ nu := by omega

/-- det of two integer vectors -/
def det (a b : ℤ × ℤ) : ℤ := a.1 * b.2 - a.2 * b.1

/-- The Möbius map ξ ↦ det(d, ξ)/det(u, ξ): numerator and denominator at d, u − d and ∞ = (1, 0). -/
theorem cross_ratio_identities (u d : ℤ × ℤ) :
    det d d = 0 ∧
    det d (u.1 - d.1, u.2 - d.2) = det d u ∧
    det u (u.1 - d.1, u.2 - d.2) = det d u ∧
    det u u = 0 ∧
    det d (1, 0) = -d.2 ∧ det u (1, 0) = -u.2 := by
  simp only [det]
  refine ⟨by ring, by ring, by ring, by ring, by ring, by ring⟩

/-- Slice 0 of the {3, 7/2}-funnel: the height bound of the box. -/
theorem slice0_height (n ξ χ err K : ℚ) (hχ : χ = n * (2 * ξ - 7) + 2 * err) (hK : |χ| ≤ K)
    (herr : |err| ≤ 10) (_h3 : 3 ≤ ξ) (h103 : ξ ≤ 10 / 3) : |n| ≤ 3 * (K + 20) := by
  have hc1 := abs_le.mp hK
  have he1 := abs_le.mp herr
  by_cases hn : 0 ≤ n
  · rw [abs_of_nonneg hn]
    nlinarith
  · rw [not_le] at hn
    rw [abs_of_neg hn]
    nlinarith

/-- The box parameters used in Round 49. -/
theorem box_numbers :
    12 + 3 * 108 = 336 ∧ 12 + 3 * 144 = 444 ∧ 3 * (336 + 20) = 1068 ∧ 3 * (444 + 20) = 1392 ∧
    12 + 3 * 164 = 504 ∧ 3 * (504 + 20) = 1572 ∧ 18 + 3 * 164 = 510 ∧ 3 * (510 + 20) = 1590 ∧
    (22 : ℕ) / 2 + 1 = 12 ∧ (34 : ℕ) / 2 + 1 = 18 := by
  norm_num

/-- 2 × 2 integer matrices as (a, b, c, d) = (a b; c d). -/
abbrev Mat := ℤ × ℤ × ℤ × ℤ

def mmul (M N : Mat) : Mat :=
  (M.1 * N.1 + M.2.1 * N.2.2.1, M.1 * N.2.1 + M.2.1 * N.2.2.2,
   M.2.2.1 * N.1 + M.2.2.2 * N.2.2.1, M.2.2.1 * N.2.1 + M.2.2.2 * N.2.2.2)

def m1 : Mat := (1, 0, 0, -1)
def m2 : Mat := (1, -7, 0, -1)
def m3 : Mat := (1, 0, 2, -1)

/-- Elements of Γ₇ = ⟨m₁, m₂, m₃⟩: products of generators (the generators are involutions, so the monoid they
generate is the group). -/
inductive InGamma7 : Mat → Prop
  | one : InGamma7 (1, 0, 0, 1)
  | mul1 {M : Mat} : InGamma7 M → InGamma7 (mmul M m1)
  | mul2 {M : Mat} : InGamma7 M → InGamma7 (mmul M m2)
  | mul3 {M : Mat} : InGamma7 M → InGamma7 (mmul M m3)

theorem gens_involutions : mmul m1 m1 = (1, 0, 0, 1) ∧ mmul m2 m2 = (1, 0, 0, 1) ∧ mmul m3 m3 = (1, 0, 0, 1) := by
  decide

/-- The congruence condition: row 1 ≡ (1, 0) mod 7 and row 2 ≡ (0, 1) mod 2. -/
def Cong (M : Mat) : Prop := M.1 % 7 = 1 ∧ M.2.1 % 7 = 0 ∧ M.2.2.1 % 2 = 0 ∧ M.2.2.2 % 2 = 1

theorem gamma7_cong {M : Mat} (h : InGamma7 M) : Cong M := by
  induction h with
  | one => exact ⟨by decide, by decide, by decide, by decide⟩
  | mul1 _ ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    simp only [Cong, mmul, m1]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> omega
  | mul2 _ ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    simp only [Cong, mmul, m2]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> omega
  | mul3 _ ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    simp only [Cong, mmul, m3]
    refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

theorem neg_one_not_mem_gamma7 : ¬ InGamma7 (-1, 0, 0, -1) := by
  intro h
  have := gamma7_cong h
  simp only [Cong] at this
  omega

end ACResearch.Round49.TwFamBase

#print axioms ACResearch.Round49.TwFamBase.basepoint_iff
#print axioms ACResearch.Round49.TwFamBase.basepoint_den_ge_two
#print axioms ACResearch.Round49.TwFamBase.cross_ratio_identities
#print axioms ACResearch.Round49.TwFamBase.slice0_height
#print axioms ACResearch.Round49.TwFamBase.box_numbers
#print axioms ACResearch.Round49.TwFamBase.gens_involutions
#print axioms ACResearch.Round49.TwFamBase.gamma7_cong
#print axioms ACResearch.Round49.TwFamBase.neg_one_not_mem_gamma7
