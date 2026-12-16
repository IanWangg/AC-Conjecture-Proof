import Mathlib.Tactic

/-!
# Round 52, track thick: the forced-loop lemma (Lemma T of research/round-52-thick.md §3)

Let α_g be an α-curve of a Heegaard diagram and list the points of α_g ∩ β in their cyclic order along α_g, with
period n = |α_g ∩ β|.  Fix a β-curve β_j and label a point `some s` if it lies on β_j (s = the sign of the crossing,
i.e. whether the letter of r_j there is g or g⁻¹) and `none` otherwise.  Two cyclically consecutive points
`some s`, `some (!s)` bound an α-arc of the β-cut sphere with both ends on the same side of β_j: a loop of the dual
Whitehead graph, which (the reading being cyclically reduced) is a β-wave (research/round-52-thick.md §3.1).

`forced_loop`: if both signs occur on β_j and at most one point of α_g ∩ β lies off β_j, such a consecutive pair
exists, whatever the cyclic order.  (In the reading: g occurs in r_j with both exponents and at most once outside
r_j.)  `run_const` is the induction behind it; `mod_eq` the periodicity bookkeeping.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round52.ThickLoop

/-- A periodic labelling is determined by the residue mod n. -/
theorem mod_eq (n : ℕ) (c : ℕ → Option Bool) (hper : ∀ i, c (i + n) = c i) :
    ∀ i, c i = c (i % n) := by
  intro i
  have key : ∀ q r, c (r + n * q) = c r := by
    intro q r
    induction q with
    | zero => simp
    | succ q ih =>
      have : r + n * (q + 1) = (r + n * q) + n := by ring
      rw [this, hper, ih]
  have h := key (i / n) (i % n)
  rw [Nat.mod_add_div] at h
  exact h

/-- Along a run of `some` labels with no opposite consecutive pair the label is constant. -/
theorem run_const (c : ℕ → Option Bool)
    (hno : ∀ i s, c i = some s → c (i + 1) ≠ some (!s))
    (st : ℕ) (s : Bool) (hs : c st = some s) :
    ∀ k, (∀ j, j ≤ k → c (st + j) ≠ none) → c (st + k) = some s := by
  intro k
  induction k with
  | zero => intro _; simpa using hs
  | succ k ih =>
    intro hnn
    have hk : c (st + k) = some s := ih (fun j hj => hnn j (by omega))
    have h1 : c (st + (k + 1)) ≠ none := hnn (k + 1) le_rfl
    have h2 : c (st + k + 1) ≠ some (!s) := hno (st + k) s hk
    have e : st + (k + 1) = st + k + 1 := by ring
    rw [e] at h1 ⊢
    rcases hc : c (st + k + 1) with _ | t
    · exact absurd hc h1
    · rw [hc] at h2
      cases s <;> cases t <;> simp_all

/-- **Forced loop.**  A periodic labelling (period n ≥ 1) in which both signs occur and at most one residue is
labelled `none` has two consecutive positions labelled `some s`, `some (!s)`. -/
theorem forced_loop (n : ℕ) (hn : 0 < n) (c : ℕ → Option Bool) (hper : ∀ i, c (i + n) = c i)
    (a b : ℕ) (ha : c a = some true) (hb : c b = some false)
    (hone : ∀ p q, p < n → q < n → c p = none → c q = none → p = q) :
    ∃ i s, c i = some s ∧ c (i + 1) = some (!s) := by
  by_contra hcon
  push Not at hcon
  have hno : ∀ i s, c i = some s → c (i + 1) ≠ some (!s) := fun i s h => hcon i s h
  have hm := mod_eq n c hper
  by_cases hnone : ∃ p, p < n ∧ c p = none
  · obtain ⟨p, hp, hcp⟩ := hnone
    -- every residue other than p carries `some`
    have hsome : ∀ i, i % n ≠ p → c i ≠ none := by
      intro i hi h
      have h' : c (i % n) = none := by rw [← hm i]; exact h
      exact hi (hone _ _ (Nat.mod_lt _ hn) hp h' hcp)
    have hap : a % n ≠ p := by
      intro h; have := hm a; rw [h, hcp, ha] at this; exact absurd this (by simp)
    have hn2 : 2 ≤ n := by
      by_contra h
      have : n = 1 := by omega
      subst this
      exact hap (by rw [Nat.mod_one]; omega)
    -- start right after p; the positions p+1, ..., p+n-1 are the other residues
    have hrun : ∀ j, j ≤ n - 2 → c (p + 1 + j) ≠ none := by
      intro j hj
      apply hsome
      intro h
      rcases Nat.lt_or_ge (p + 1 + j) n with hlt | hge
      · rw [Nat.mod_eq_of_lt hlt] at h
        omega
      · have e1 : p + 1 + j = (p + 1 + j - n) + n := by omega
        rw [e1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at h
        omega
    obtain ⟨s, hs⟩ : ∃ s, c (p + 1) = some s := by
      rcases h : c (p + 1) with _ | s
      · exact absurd h (by simpa using hrun 0 (by omega))
      · exact ⟨s, rfl⟩
    have hconst := run_const c hno (p + 1) s hs
    -- the residue of any position other than p is reached as p + 1 + j with j ≤ n - 2
    have reach : ∀ i, i % n ≠ p → c i = some s := by
      intro i hi
      set j := (i % n + n - (p + 1)) % n with hj
      have hjlt : j < n := Nat.mod_lt _ hn
      have hjne : j ≠ n - 1 := by
        intro h
        have hi' : i % n < n := Nat.mod_lt _ hn
        rcases Nat.lt_or_ge (i % n) (p + 1) with hlt | hge
        · have e1 : i % n + n - (p + 1) < n := by omega
          rw [hj, Nat.mod_eq_of_lt e1] at h
          omega
        · have e1 : i % n + n - (p + 1) = (i % n - (p + 1)) + n := by omega
          rw [hj, e1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at h
          omega
      have hjle : j ≤ n - 2 := by omega
      have hval := hconst j (fun j' hj' => hrun j' (by omega))
      have hmod : (p + 1 + j) % n = i % n := by
        have hi' : i % n < n := Nat.mod_lt _ hn
        rcases Nat.lt_or_ge (i % n) (p + 1) with hlt | hge
        · have e1 : i % n + n - (p + 1) < n := by omega
          have : j = i % n + n - (p + 1) := by rw [hj, Nat.mod_eq_of_lt e1]
          rw [this]
          have e2 : p + 1 + (i % n + n - (p + 1)) = i % n + n := by omega
          rw [e2, Nat.add_mod_right, Nat.mod_mod]
        · have e1 : i % n + n - (p + 1) = (i % n - (p + 1)) + n := by omega
          have : j = i % n - (p + 1) := by rw [hj, e1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
          rw [this]
          have e2 : p + 1 + (i % n - (p + 1)) = i % n := by omega
          rw [e2, Nat.mod_mod]
      rw [hm i, ← hmod, ← hm]
      exact hval
    have hbp : b % n ≠ p := by
      intro h; have := hm b; rw [h, hcp, hb] at this; exact absurd this (by simp)
    have e1 := reach a hap
    have e2 := reach b hbp
    rw [ha] at e1
    rw [hb] at e2
    have : true = false := by
      have h1 : s = true := by simpa using e1.symm
      have h2 : s = false := by simpa using e2.symm
      rw [← h1, h2]
    exact absurd this (by simp)
  · push Not at hnone
    have hall : ∀ i, c i ≠ none := by
      intro i h
      exact hnone (i % n) (Nat.mod_lt _ hn) (by rw [← hm i]; exact h)
    obtain ⟨s, hs⟩ : ∃ s, c 0 = some s := by
      rcases h : c 0 with _ | s
      · exact absurd h (hall 0)
      · exact ⟨s, rfl⟩
    have hconst := run_const c hno 0 s hs
    have e1 := hconst a (fun j _ => hall _)
    have e2 := hconst b (fun j _ => hall _)
    simp only [Nat.zero_add] at e1 e2
    rw [ha] at e1
    rw [hb] at e2
    have h1 : s = true := by simpa using e1.symm
    have h2 : s = false := by simpa using e2.symm
    rw [h1] at h2
    exact absurd h2 (by simp)

/-- The determinant parity used in §3.2: a generator occurring exactly three times, all in one relator with the same
sign, has exponent ±3 there and 0 elsewhere, so 3 divides the exponent determinant (expansion along that column). -/
theorem three_dvd_of_column (e d : ℤ) (he : e = 3 ∨ e = -3) : (3 : ℤ) ∣ e * d := by
  rcases he with rfl | rfl
  · exact ⟨d, by ring⟩
  · exact ⟨-d, by ring⟩

end ACResearch.Round52.ThickLoop

#print axioms ACResearch.Round52.ThickLoop.mod_eq
#print axioms ACResearch.Round52.ThickLoop.run_const
#print axioms ACResearch.Round52.ThickLoop.forced_loop
#print axioms ACResearch.Round52.ThickLoop.three_dvd_of_column
