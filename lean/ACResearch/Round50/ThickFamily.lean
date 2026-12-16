import Mathlib.Tactic

/-!
# Round 50, track thick: the meridian-family landscape (Proposition F of research/round-50-thick.md §3)

For a genus-3 Heegaard diagram, fix α and β_i, β_k and let β_j vary over the meridian curves of the solid torus
V_j = H_β cut along the discs of β_i, β_k (the *meridian family* of β_j).  With c, a, b the dual letters of β_j, β_i,
β_k, the reduced dual readings of the members are θ_u(R^∨), u ∈ ℤ⁴, θ_u : a ↦ c^{-u₀} a c^{u₁}, b ↦ c^{-u₂} b c^{u₃},
c ↦ c (Proposition F.1, on paper), and the total length is

  F(u) = const + Σ_g |e_g + u_{p_g} − u_{q_g}|        (one term per gap between consecutive a/b-letters).

The subset moves u ↦ u ± 1_T are exactly the Whitehead automorphisms (A, c^{±1}) with A ⊆ {a^{±1}, b^{±1}}.  This file
proves the arithmetic core of Proposition F.2:

* `exch_abs`: for x < y, |e + (x+1)| + |e + (y−1)| ≤ |e + x| + |e + y|;
* `term_exchange`, `exchange`: for u, v ∈ ℤ⁴ with M = max(v − u) attained on T = {p : v p − u p = M},
  F(u + 1_T) + F(v − 1_T) ≤ F(u) + F(v)  (the L-convex exchange inequality, for any list of gap terms);
* `descent`: if v minimises F, M > 0 and F(v − 1_T) > F(v) (true for a minimiser v closest to u, since v − 1_T is
  closer), then F(u + 1_T) < F(u): a non-minimal point has a strictly descending subset move;
* `descent_neg`: the mirror statement for the minimum of v − u (moves u − 1_T);
* `cut_component_le`: the bond refinement count (a reducing cut can be shrunk to a component without increasing the
  cut value), on edge multisets.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round50.ThickFamily

/-- The one-term exchange inequality behind L-convexity. -/
theorem exch_abs (e x y : ℤ) (h : x < y) : |e + (x + 1)| + |e + (y - 1)| ≤ |e + x| + |e + y| := by
  simp only [abs_eq_max_neg]; omega

/-- A gap term (e, p, q) contributes |e + u p − u q|. -/
abbrev Term := ℤ × Fin 4 × Fin 4

/-- Value of one term at u. -/
def termVal (u : Fin 4 → ℤ) (t : Term) : ℤ := |t.1 + (u t.2.1 - u t.2.2)|

/-- The landscape F(u) = Σ |e + u p − u q| (the constant number of a/b-letters is omitted). -/
def F (ts : List Term) (u : Fin 4 → ℤ) : ℤ := (ts.map (termVal u)).sum

/-- u + s·1_T with T = {p : v p − u p = M}. -/
def shiftT (u v : Fin 4 → ℤ) (M : ℤ) (base : Fin 4 → ℤ) (s : ℤ) : Fin 4 → ℤ :=
  fun i => base i + if v i - u i = M then s else 0

theorem term_exchange (u v : Fin 4 → ℤ) (M : ℤ) (hM : ∀ i, v i - u i ≤ M) (t : Term) :
    termVal (shiftT u v M u 1) t + termVal (shiftT u v M v (-1)) t ≤ termVal u t + termVal v t := by
  obtain ⟨e, p, q⟩ := t
  have hp' := hM p
  have hq' := hM q
  simp only [termVal, shiftT, abs_eq_max_neg]
  split_ifs <;> omega

/-- The exchange inequality for the whole landscape. -/
theorem exchange (ts : List Term) (u v : Fin 4 → ℤ) (M : ℤ) (hM : ∀ i, v i - u i ≤ M) :
    F ts (shiftT u v M u 1) + F ts (shiftT u v M v (-1)) ≤ F ts u + F ts v := by
  induction ts with
  | nil => simp [F]
  | cons t ts ih =>
    simp only [F, List.map_cons, List.sum_cons] at ih ⊢
    have := term_exchange u v M hM t
    linarith

/-- Strict descent: if v is a minimiser, M = max (v − u) > 0 is attained, and the move v − 1_T strictly increases F
(which holds for a minimiser closest to u in ℓ¹), then u + 1_T strictly decreases F. -/
theorem descent (ts : List Term) (u v : Fin 4 → ℤ) (M : ℤ) (hM : ∀ i, v i - u i ≤ M)
    (hstrict : F ts v < F ts (shiftT u v M v (-1))) :
    F ts (shiftT u v M u 1) < F ts u := by
  have := exchange ts u v M hM
  linarith

/-- u − s·1_T with T = {p : v p − u p = m} (the minimum side). -/
def shiftB (u v : Fin 4 → ℤ) (m : ℤ) (base : Fin 4 → ℤ) (s : ℤ) : Fin 4 → ℤ :=
  fun i => base i + if v i - u i = m then s else 0

theorem term_exchange_neg (u v : Fin 4 → ℤ) (m : ℤ) (hm : ∀ i, m ≤ v i - u i) (t : Term) :
    termVal (shiftB u v m u (-1)) t + termVal (shiftB u v m v 1) t ≤ termVal u t + termVal v t := by
  obtain ⟨e, p, q⟩ := t
  have hp' := hm p
  have hq' := hm q
  simp only [termVal, shiftB, abs_eq_max_neg]
  split_ifs <;> omega

theorem exchange_neg (ts : List Term) (u v : Fin 4 → ℤ) (m : ℤ) (hm : ∀ i, m ≤ v i - u i) :
    F ts (shiftB u v m u (-1)) + F ts (shiftB u v m v 1) ≤ F ts u + F ts v := by
  induction ts with
  | nil => simp [F]
  | cons t ts ih =>
    simp only [F, List.map_cons, List.sum_cons] at ih ⊢
    have := term_exchange_neg u v m hm t
    linarith

theorem descent_neg (ts : List Term) (u v : Fin 4 → ℤ) (m : ℤ) (hm : ∀ i, m ≤ v i - u i)
    (hstrict : F ts v < F ts (shiftB u v m v 1)) :
    F ts (shiftB u v m u (-1)) < F ts u := by
  have := exchange_neg ts u v m hm
  linarith

/-- Closer: the moved minimiser v − 1_T is strictly closer to u in ℓ¹ when M > 0 (so a minimiser closest to u
satisfies the hypothesis `hstrict` of `descent`). -/
theorem closer (u v : Fin 4 → ℤ) (M : ℤ) (hM : ∀ i, v i - u i ≤ M) (hpos : 0 < M) (i : Fin 4) :
    |shiftT u v M v (-1) i - u i| ≤ |v i - u i| := by
  have := hM i
  simp only [shiftT, abs_eq_max_neg]
  split_ifs <;> omega

/-- Bond refinement, counting form: if the vertex set S splits as S₁ ⊔ S₂ with no edge between S₁ and S₂, then the
cut of S₁ is at most the cut of S.  Edges are given with multiplicities as a list of endpoint pairs on six holes. -/
def cutOf (E : List (Fin 6 × Fin 6)) (S : Fin 6 → Bool) : ℕ :=
  (E.filter (fun e => S e.1 != S e.2)).length

theorem cut_component_le (E : List (Fin 6 × Fin 6)) (S S₁ : Fin 6 → Bool)
    (hsub : ∀ v, S₁ v = true → S v = true)
    (hno : ∀ e ∈ E, ¬ (S₁ e.1 = true ∧ S e.2 = true ∧ S₁ e.2 = false) ∧
                    ¬ (S₁ e.2 = true ∧ S e.1 = true ∧ S₁ e.1 = false)) :
    cutOf E S₁ ≤ cutOf E S := by
  unfold cutOf
  induction E with
  | nil => simp
  | cons e E ih =>
    have he := hno e (by simp)
    have ih' := ih (fun e' h' => hno e' (by simp [h']))
    have h1 := hsub e.1
    have h2 := hsub e.2
    simp only [List.filter_cons]
    cases hS1a : S₁ e.1 <;> cases hS1b : S₁ e.2 <;> cases hSa : S e.1 <;> cases hSb : S e.2 <;>
      simp_all <;> omega

end ACResearch.Round50.ThickFamily

#print axioms ACResearch.Round50.ThickFamily.exch_abs
#print axioms ACResearch.Round50.ThickFamily.term_exchange
#print axioms ACResearch.Round50.ThickFamily.exchange
#print axioms ACResearch.Round50.ThickFamily.descent
#print axioms ACResearch.Round50.ThickFamily.term_exchange_neg
#print axioms ACResearch.Round50.ThickFamily.exchange_neg
#print axioms ACResearch.Round50.ThickFamily.descent_neg
#print axioms ACResearch.Round50.ThickFamily.closer
#print axioms ACResearch.Round50.ThickFamily.cut_component_le
