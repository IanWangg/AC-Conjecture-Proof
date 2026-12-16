/-
Round 50, track `twfam` (research/round-50-twfam.md §2, §4): the letter-level core of Proposition PQ (exact length
of the inversion funnel) and the homology types of the members of W_t.

Proposition PQ.  P = 2m + 1, Ḡ_P = ℤ/P ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, p = a^m b, q = a^(m+1) b.  Since m + 1 ≡ −m (mod P),
every letter u ∈ {p, q, p⁻¹, q⁻¹} is a^(m·lead u) b a^(m·trail u) with
  p = a^m b,  q = a^(−m) b,  p⁻¹ = b a^(−m),  q⁻¹ = b a^m,
so the a-exponent between the b's of two consecutive letters u v of a word in p, q is m·(trail u + lead v).
* `segment_table`: for a reduced pair (v ≠ u⁻¹) this is 0 if u is positive and v negative, ω v if both are
  positive, ω u if both are negative, ω u + ω v if u is negative and v positive; ω p = ω q⁻¹ = 1, ω q = ω p⁻¹ = −1.
  (Each positive letter puts its weight on its left, each negative letter on its right.)
* `omega_sign_change`, `chain_weight`, `chain_sum`: across a sign change the weights agree, so along a reduced
  sign-alternating list of ℓ letters (a chain) all weights are equal and the total weight is ±ℓ.
* `chain_zero_iff`: (2m + 1) ∣ m·ℓ ↔ (2m + 1) ∣ ℓ: a chain segment vanishes in ℤ/P iff P ∣ ℓ.
* `inrun_nonzero`: the in-run segments ±m and the (−,+) segments ±2m never vanish (m ≥ 1).
Homology (R41 notation: T = x⁵y², t = XYYYXyy, c = c₅, d = φ⁻¹(c₅)):
* `homology_typeA`, `homology_typeB`: ab w ∈ ab(c^{±1}) + ℤ·ab T and ab w ∈ ab(d^{±1}) + ℤ·ab t have the unique
  solutions ±(−7, −3) (equal signs, type A) and ±(3, 1) (opposite signs, type B);
  `typeB_frame`: for v = (3, 1) the Farey parents are (2, 1) and (1, 0), so the arc B₀ = [2, 3, ∞] contains ∞.
-/
import Mathlib.Tactic

namespace ACResearch.Round50.TwFamPQ

/-- letters of a word in p, q: 0 = p, 1 = q, 2 = p⁻¹, 3 = q⁻¹ -/
abbrev Letter := Fin 4

/-- positive letters p, q -/
def pos (u : Letter) : Bool := decide (u.val < 2)

/-- formal inverse: p ↔ p⁻¹, q ↔ q⁻¹ -/
def linv (u : Letter) : Letter := u + 2

/-- a-exponent before the b, as a multiple of m (p = a^m b, q = a^(-m) b) -/
def lead (u : Letter) : ℤ := if u = 0 then 1 else if u = 1 then -1 else 0

/-- a-exponent after the b, as a multiple of m (p⁻¹ = b a^(-m), q⁻¹ = b a^m) -/
def trail (u : Letter) : ℤ := if u = 2 then -1 else if u = 3 then 1 else 0

/-- the weight of a letter -/
def omega (u : Letter) : ℤ := if u = 0 ∨ u = 3 then 1 else -1

/-- the segment between the b's of consecutive letters u v (multiple of m) -/
def seg (u v : Letter) : ℤ := trail u + lead v

theorem segment_table : ∀ u v : Letter, v ≠ linv u →
    seg u v = (if pos u = true ∧ pos v = false then 0
      else if pos u = true ∧ pos v = true then omega v
      else if pos u = false ∧ pos v = false then omega u
      else omega u + omega v) := by
  decide

theorem omega_sign_change : ∀ u v : Letter, v ≠ linv u → pos u ≠ pos v → omega u = omega v := by
  decide

/-- reduced and sign-changing adjacency -/
def Alt (a b : Letter) : Prop := b ≠ linv a ∧ pos a ≠ pos b

/-- a list in which consecutive letters are reduced and change sign (a chain) -/
def AltList : List Letter → Prop
  | [] => True
  | [_] => True
  | a :: b :: l => Alt a b ∧ AltList (b :: l)

theorem chain_weight : ∀ (u : Letter) (l : List Letter), AltList (u :: l) → ∀ v ∈ u :: l, omega v = omega u
  | u, [], _ => by
    intro v hv
    rw [List.mem_singleton.mp hv]
  | u, b :: l, h => by
    simp only [AltList] at h
    obtain ⟨hab, hl⟩ := h
    have hba : omega u = omega b := omega_sign_change u b hab.1 hab.2
    have ih := chain_weight b l hl
    intro v hv
    rcases List.mem_cons.mp hv with rfl | hv'
    · rfl
    · rw [ih v hv', hba]

theorem chain_sum : ∀ (u : Letter) (l : List Letter), AltList (u :: l) →
    ((u :: l).map omega).sum = ((u :: l).length : ℤ) * omega u
  | u, [], _ => by simp
  | u, b :: l, h => by
    simp only [AltList] at h
    obtain ⟨hab, hl⟩ := h
    have hba : omega u = omega b := omega_sign_change u b hab.1 hab.2
    have ih := chain_sum b l hl
    simp only [List.map_cons, List.sum_cons, List.length_cons] at ih ⊢
    rw [ih, hba]
    push_cast
    ring

/-- q = a^(m+1) b = a^(-m) b in ℤ/(2m+1): m + 1 ≡ -m -/
theorem succ_eq_neg (m : ℤ) : (2 * m + 1 ∣ (m + 1) - (-m)) := ⟨1, by ring⟩

theorem chain_zero_iff (m l : ℤ) : (2 * m + 1 ∣ m * l) ↔ (2 * m + 1 ∣ l) := by
  have hc : IsCoprime (2 * m + 1) m := ⟨1, -2, by ring⟩
  constructor
  · intro h
    exact hc.dvd_of_dvd_mul_left h
  · intro h
    exact Dvd.dvd.mul_left h m

theorem inrun_nonzero (m : ℤ) (hm : 1 ≤ m) : ¬ (2 * m + 1 ∣ m) ∧ ¬ (2 * m + 1 ∣ 2 * m) := by
  constructor
  · intro h
    have := Int.le_of_dvd (by omega) h
    omega
  · intro h
    have := Int.le_of_dvd (by omega) h
    omega

/-- type A: w ≡ c mod N₁ and w ≡ d mod N₂ (or both inverted) -/
theorem homology_typeA (i j : ℤ) (h1 : -2 + 5 * i = -1 + (-2) * j) (h2 : -1 + 2 * i = 0 + (-1) * j) :
    i = -1 ∧ j = 3 ∧ -2 + 5 * i = -7 ∧ -1 + 2 * i = -3 := by
  omega

/-- type B: w ≡ c mod N₁ and w ≡ d⁻¹ mod N₂ (or the reverse) -/
theorem homology_typeB (i j : ℤ) (h1 : -2 + 5 * i = 1 + (-2) * j) (h2 : -1 + 2 * i = 0 + (-1) * j) :
    i = 1 ∧ j = -1 ∧ -2 + 5 * i = 3 ∧ -1 + 2 * i = 1 := by
  omega

/-- the Farey parents of (3, 1) are (2, 1) and (1, 0) = ∞ -/
theorem typeB_frame : ((3 : ℤ) - 2, (1 : ℤ) - 1) = (1, 0) ∧ (3 : ℤ) * 1 - 1 * 2 = 1 ∧ (2 : ℤ) * 0 - 1 * 1 = -1 := by
  norm_num

end ACResearch.Round50.TwFamPQ

#print axioms ACResearch.Round50.TwFamPQ.segment_table
#print axioms ACResearch.Round50.TwFamPQ.omega_sign_change
#print axioms ACResearch.Round50.TwFamPQ.chain_weight
#print axioms ACResearch.Round50.TwFamPQ.chain_sum
#print axioms ACResearch.Round50.TwFamPQ.succ_eq_neg
#print axioms ACResearch.Round50.TwFamPQ.chain_zero_iff
#print axioms ACResearch.Round50.TwFamPQ.inrun_nonzero
#print axioms ACResearch.Round50.TwFamPQ.homology_typeA
#print axioms ACResearch.Round50.TwFamPQ.homology_typeB
#print axioms ACResearch.Round50.TwFamPQ.typeB_frame
