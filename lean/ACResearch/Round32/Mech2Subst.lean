import Mathlib.Tactic.Group
import Mathlib.Algebra.Group.Int.Even
import Mathlib.Tactic.Ring

/-!
# Round 32, track `mech2`: the substitution junction behind E334's T(2,15) import

Report: `research/round-32-mech2.md`, Section 3 (Lemma S).

For `H = x^A y x^B y^(-e)` and the T(2, a+B) relator `t = x^a y⁻¹ x^(-B) y⁻¹`:

* `subst_identity` : in any group,
  `t = (x^a y⁻¹) (x^(-B) y⁻¹ x^(-A) y^e) (x^a y⁻¹)⁻¹ · (x^a y^(-(e+1)) x^A)`.
  The middle factor is a cyclic conjugate of `H⁻¹`, so ONE AC move (multiply `t` by a conjugate of `H^{±1}`)
  turns the state `(H, t)` into `(H, x^a y^(-(e+1)) x^A)`, whose second relator is cyclically
  `x^(a+A) y^(-(e+1))`, a torus relator of type `T(|e+1|, |a+A|)`.
* `unimodular_even` : if the abelianised determinant `(e-1)(a-B) - 2(A+B)` of `(H, t)` is `±1`
  (necessary for a trivial group), then `e` is even; hence `|e+1|` is odd and the junction never joins two
  `T(2,·)` relators.
-/

namespace Round32Mech2

theorem subst_identity {G : Type*} [Group G] (x y : G) (a A B e : ℤ) :
    x ^ a * y⁻¹ * x ^ (-B) * y⁻¹
      = (x ^ a * y⁻¹) * (x ^ (-B) * y⁻¹ * x ^ (-A) * y ^ e) * (x ^ a * y⁻¹)⁻¹
        * (x ^ a * y ^ (-(e + 1)) * x ^ A) := by
  group

/-- `x^(-B) y⁻¹ x^(-A) y^e` is a cyclic conjugate of `H⁻¹ = y^e x^(-B) y⁻¹ x^(-A)`. -/
theorem middle_is_conj_Hinv {G : Type*} [Group G] (x y : G) (A B e : ℤ) :
    x ^ (-B) * y⁻¹ * x ^ (-A) * y ^ e
      = (y ^ e)⁻¹ * (x ^ A * y * x ^ B * y ^ (-e))⁻¹ * (y ^ e) := by
  group

theorem unimodular_even (a A B e : ℤ)
    (h : (e - 1) * (a - B) - 2 * (A + B) = 1 ∨ (e - 1) * (a - B) - 2 * (A + B) = -1) : Even e := by
  rcases Int.even_or_odd e with he | he
  · exact he
  · exfalso
    have h1 : Even (e - 1) := by
      rcases he with ⟨k, hk⟩
      exact ⟨k, by omega⟩
    have h2 : Even ((e - 1) * (a - B)) := h1.mul_right _
    rcases h2 with ⟨m, hm⟩
    rcases h with h | h <;> omega

#print axioms subst_identity
#print axioms middle_is_conj_Hinv
#print axioms unimodular_even

/-- **Prop G** (report §5.5): for a two-hub collapse bridge (R31 Prop B) with ends of types `T(p₁, q₁)` and
`T(p₂, q₂)`, `q₁ = |e| p₂`, `q₂ = |β₁| p₁`, `|q₁ - q₂| = 1`, `p₁, p₂ ≥ 2`: if the two ends have the same type
(as unordered pairs), then `|β₁| = |e| = 1` (both hubs genuine).  Here `b = |β₁|`, `e = |e|` as naturals. -/
theorem same_type_imp_genuine (p1 p2 b e : ℕ) (hp1 : 2 ≤ p1) (hp2 : 2 ≤ p2)
    (h : e * p2 = b * p1 + 1 ∨ b * p1 = e * p2 + 1)
    (hsame : (p1 = p2 ∧ e * p2 = b * p1) ∨ (p1 = b * p1 ∧ e * p2 = p2)) : b = 1 ∧ e = 1 := by
  rcases hsame with ⟨_, h2⟩ | ⟨h1, h2⟩
  · exfalso
    rcases h with h | h <;> omega
  · constructor
    · have : b * p1 = 1 * p1 := by omega
      exact Nat.eq_of_mul_eq_mul_right (by omega) this
    · have : e * p2 = 1 * p2 := by omega
      exact Nat.eq_of_mul_eq_mul_right (by omega) this

#print axioms same_type_imp_genuine

end Round32Mech2
