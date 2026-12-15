import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith

/-!
# Round 44, track exact: combinatorial core of Proposition B (research/round-44-exact.md §1)

Proposition B concerns a reduced annular diagram `M` over a C(7) relator `W` (length `n`) between a strongly reduced outer word `u`
(Dehn-reduced, no 3-site) and a Dehn-reduced inner word `v`, obtained from a shell-free core `N` (a ladder or a brick wall between `u`
and a word `w`) by attaching regions `D` with one boundary arc each along paths `π ⊂ w`.  The diagram facts (the interior vertices of
`π` are the junctions of `N` on `w`, an arc of `N` between two consecutive junctions that lies inside `π` is covered by `D` alone, the
covered column then has one boundary arc and three interior edges) are on paper.  Here:

* `exists_consecutive_inside` — if an interval `(a, b)` contains two elements of a finite set `J` of junction positions, it contains
  two *consecutive* elements of `J` (no element of `J` strictly between them), i.e. a whole arc of the core between two junctions;
* `arc_gt_half` — a region whose arc is the complement of a product of at most two pieces has an arc longer than `n / 2` when
  `2 P₂ < n` (so it cannot lie on a Dehn-reduced word);
* `attached_region_needs_two_junctions` — the counting step of Proposition B: `i(D) = 1 + #(junctions inside π)`, the arc of `D` is
  at most `n / 2`, the attaching path has length at most `P_{i(D)}`; with `2 P₂ < n` this forces two junctions inside `π`;
* `disc_shell_count` — the curvature count of a disc component `Y` (Σ = 6): the δ-shells and the corner regions pay for the
  regions with only a π-arc (each `≤ -1`);
* `disc_component_bound` — with at most two corner regions of term `≤ 3`: #(π-only regions) ≤ #(δ-shells);
* `double_cap_balance` — the double cap of §1.3 is curvature-neutral.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round44.ExactShell

open Finset

/-- Two elements of `J` inside `(a, b)` give two consecutive elements of `J` inside `(a, b)`. -/
theorem exists_consecutive_inside (J : Finset ℤ) (a b : ℤ)
    (h : 2 ≤ (J.filter (fun z => a < z ∧ z < b)).card) :
    ∃ z ∈ J, ∃ z' ∈ J, a < z ∧ z < z' ∧ z' < b ∧ ∀ w ∈ J, ¬ (z < w ∧ w < z') := by
  set S := J.filter (fun z => a < z ∧ z < b) with hS
  have hne : S.Nonempty := by
    rw [← Finset.card_pos]; omega
  set z := S.min' hne with hz
  have hzS : z ∈ S := Finset.min'_mem S hne
  have hT : (S.erase z).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem hzS]; omega
  set z' := (S.erase z).min' hT with hz'
  have hz'S : z' ∈ S.erase z := Finset.min'_mem _ hT
  have hz'S0 : z' ∈ S := Finset.mem_of_mem_erase hz'S
  have hz'ne : z' ≠ z := Finset.ne_of_mem_erase hz'S
  have hzle : z ≤ z' := Finset.min'_le S z' hz'S0
  have hzlt : z < z' := lt_of_le_of_ne hzle (Ne.symm hz'ne)
  rw [hS, Finset.mem_filter] at hzS hz'S0
  refine ⟨z, hzS.1, z', hz'S0.1, hzS.2.1, hzlt, hz'S0.2.2, ?_⟩
  intro w hw hzw
  have hwS : w ∈ S.erase z := by
    rw [Finset.mem_erase, hS, Finset.mem_filter]
    exact ⟨ne_of_gt hzw.1, hw, by linarith [hzS.2.1, hzw.1], by linarith [hz'S0.2.2, hzw.2]⟩
  have := Finset.min'_le (S.erase z) w hwS
  linarith [hzw.2]

/-- `2 P₂ < n`: the complement of a product of at most two pieces is longer than half of the relator. -/
theorem arc_gt_half (n c p P2 : ℤ) (hn : c + p = n) (hp : p ≤ P2) (h2 : 2 * P2 < n) : n < 2 * c := by
  linarith

/-- The counting step of Proposition B.  `k` = number of junctions strictly inside the attaching path, `i = 1 + k` the number of
interior edges of the attached region `D`, `c` its arc (on the Dehn-reduced word, `2 c ≤ n`), `p = n - c` the attaching path, which
is a product of `i` pieces (`p ≤ Pi`), and `Pi ≤ P₂` whenever `i ≤ 2`.  If `2 P₂ < n`, then `k ≥ 2`. -/
theorem attached_region_needs_two_junctions (n c p k P2 Pi : ℤ) (hk : 0 ≤ k) (hn : c + p = n) (hc : 2 * c ≤ n)
    (hp : p ≤ Pi) (hPi : 1 + k ≤ 2 → Pi ≤ P2) (h2 : 2 * P2 < n) : 2 ≤ k := by
  by_contra hlt
  have hlt' : k < 2 := not_le.mp hlt
  have : Pi ≤ P2 := hPi (by omega)
  linarith

/-- Curvature count for a disc component `Y` (total `6`): if vertex terms are `≤ 0`, regions with only a π-arc are `≤ -1`,
δ-shells `≤ 1`, corner regions `≤ cc D` and all other regions `≤ 0`, then
`#(π-only regions) + 6 ≤ #(δ-shells) + Σ_{corners} cc`. -/
theorem disc_shell_count {α β : Type*} (Vs : Finset α) (Fs : Finset β) (kv : α → ℤ) (kf : β → ℤ) (cc : β → ℤ)
    (pionly shell corner : β → Prop) [DecidablePred pionly] [DecidablePred shell] [DecidablePred corner]
    (htot : (∑ v ∈ Vs, kv v) + (∑ D ∈ Fs, kf D) = 6)
    (hv : ∀ v ∈ Vs, kv v ≤ 0)
    (hpi : ∀ D ∈ Fs, pionly D → kf D ≤ -1)
    (hsh : ∀ D ∈ Fs, shell D → kf D ≤ 1)
    (hco : ∀ D ∈ Fs, corner D → kf D ≤ cc D)
    (hoth : ∀ D ∈ Fs, ¬ pionly D → ¬ shell D → ¬ corner D → kf D ≤ 0)
    (hd1 : ∀ D ∈ Fs, pionly D → ¬ shell D ∧ ¬ corner D)
    (hd2 : ∀ D ∈ Fs, shell D → ¬ corner D) :
    ((Fs.filter pionly).card : ℤ) + 6 ≤ ((Fs.filter shell).card : ℤ) + ∑ D ∈ Fs.filter corner, cc D := by
  have hvs : (∑ v ∈ Vs, kv v) ≤ 0 := Finset.sum_nonpos hv
  have hbound : ∀ D ∈ Fs, kf D ≤ (if shell D then 1 else 0) + (if corner D then cc D else 0) - (if pionly D then 1 else 0) := by
    intro D hD
    by_cases hP : pionly D
    · obtain ⟨hS, hC⟩ := hd1 D hD hP
      simp only [hP, hS, hC, ite_true, ite_false]; linarith [hpi D hD hP]
    · by_cases hS : shell D
      · have hC := hd2 D hD hS
        simp only [hP, hS, hC, ite_true, ite_false]; linarith [hsh D hD hS]
      · by_cases hC : corner D
        · simp only [hP, hS, hC, ite_true, ite_false]; linarith [hco D hD hC]
        · simp only [hP, hS, hC, ite_false]; linarith [hoth D hD hP hS hC]
  have hsum := Finset.sum_le_sum hbound
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_filter, ← Finset.sum_filter, ← Finset.sum_filter] at hsum
  have c1 : (∑ D ∈ Fs.filter shell, (1 : ℤ)) = ((Fs.filter shell).card : ℤ) := by
    rw [Finset.sum_const, nsmul_eq_mul, mul_one]
  have c2 : (∑ D ∈ Fs.filter pionly, (1 : ℤ)) = ((Fs.filter pionly).card : ℤ) := by
    rw [Finset.sum_const, nsmul_eq_mul, mul_one]
  rw [c1, c2] at hsum
  linarith

/-- Corollary of `disc_shell_count`: a disc component has at most two corner regions, each with term `≤ 3`, so the regions
with only a π-arc are at most as many as the δ-shells. -/
theorem disc_component_bound {α β : Type*} (Vs : Finset α) (Fs : Finset β) (kv : α → ℤ) (kf : β → ℤ) (cc : β → ℤ)
    (pionly shell corner : β → Prop) [DecidablePred pionly] [DecidablePred shell] [DecidablePred corner]
    (htot : (∑ v ∈ Vs, kv v) + (∑ D ∈ Fs, kf D) = 6)
    (hv : ∀ v ∈ Vs, kv v ≤ 0)
    (hpi : ∀ D ∈ Fs, pionly D → kf D ≤ -1)
    (hsh : ∀ D ∈ Fs, shell D → kf D ≤ 1)
    (hco : ∀ D ∈ Fs, corner D → kf D ≤ cc D)
    (hoth : ∀ D ∈ Fs, ¬ pionly D → ¬ shell D → ¬ corner D → kf D ≤ 0)
    (hd1 : ∀ D ∈ Fs, pionly D → ¬ shell D ∧ ¬ corner D)
    (hd2 : ∀ D ∈ Fs, shell D → ¬ corner D)
    (hcorner : (Fs.filter corner).card ≤ 2) (hcc : ∀ D ∈ Fs, corner D → cc D ≤ 3) :
    ((Fs.filter pionly).card : ℤ) ≤ ((Fs.filter shell).card : ℤ) := by
  have h := disc_shell_count Vs Fs kv kf cc pionly shell corner htot hv hpi hsh hco hoth hd1 hd2
  have hs : (∑ D ∈ Fs.filter corner, cc D) ≤ ∑ D ∈ Fs.filter corner, (3 : ℤ) :=
    Finset.sum_le_sum (fun D hD => hcc D (Finset.mem_filter.mp hD).1 (Finset.mem_filter.mp hD).2)
  rw [Finset.sum_const, nsmul_eq_mul] at hs
  have h2 : ((Fs.filter corner).card : ℤ) ≤ 2 := by exact_mod_cast hcorner
  linarith

/-- The double cap (two adjacent 3-shells `D'`, `D''` over one column `C`, between the partially covered columns `C_j`, `C_{j+2}`):
terms `6 - i - 2e` = `+1, +1` (shells `(1,3)`), `0` (`C`: `(1,4)`), `-1, -1` (`C_j`, `C_{j+2}`: `(2,3)`), all vertices of degree 3. -/
theorem double_cap_balance :
    (6 - 3 - 2 * 1 : ℤ) + (6 - 3 - 2 * 1) + (6 - 4 - 2 * 1) + (6 - 3 - 2 * 2) + (6 - 3 - 2 * 2) = 0 := by
  norm_num

end ACResearch.Round44.ExactShell

#print axioms ACResearch.Round44.ExactShell.exists_consecutive_inside
#print axioms ACResearch.Round44.ExactShell.arc_gt_half
#print axioms ACResearch.Round44.ExactShell.attached_region_needs_two_junctions
#print axioms ACResearch.Round44.ExactShell.disc_shell_count
#print axioms ACResearch.Round44.ExactShell.disc_component_bound
#print axioms ACResearch.Round44.ExactShell.double_cap_balance
