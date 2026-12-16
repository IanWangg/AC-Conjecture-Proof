import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.List.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 45, track exact: combinatorial core of Theorem S (research/round-45-exact.md §1)

Theorem S classifies the reduced annular diagrams `M` over a C(7) relator `W` (length `n`, `2 P₂ < n`, not P3) between a strongly
reduced outer word `u` and a Dehn-reduced inner word `v` that have at most two shells (`σ ≤ 2`, which holds when
`|v| < 3 (n - P₃)`): the regions touching `u` form a ladder `N` (the core, inner word `w`; possibly with one empty rung), and the
rest is empty, one *staggered strip* (a one-layer disc attached along an arc of `w`), or one annular layer on `w`.  The diagram facts (Euler's formula for the
attached disc `Y`, which regions and vertices exist, that interior edges are pieces, the covering lemma of Round 44) are on paper.
Here are the counting steps:

* `segments_ge_two_mul` — the attaching arc of a disc component with `J ≥ 1` junctions has at least `2J` segments (end columns
  `≥ 1`, fully covered columns `≥ 2` by the covering lemma);
* `two_shells_of_gauss_bonnet` — Gauss–Bonnet for the attached disc gives `Σ κ ≥ 2 + (P - 2J) + 2xα + 2xβ + V`; every region has
  `κ ≤ 1`, with `κ ≤ 0` unless it is a shell: so the disc contains at least two shells;
* `equality_of_two_shells` — with exactly two shells every slack vanishes (`P = 2J`, `xα = xβ = 0`, `V = 0`, non-shells flat);
* `BT.cherry_of_internal` — a planar binary tree with an internal node has a *cherry* (a node with two leaf children); in the
  diagram a cherry of two top leaves encloses a region with two interior edges, a 2-shell, impossible when `2 P₂ < n`;
* `strip_counting` — the forest/segment counting of the equality case: `J = c + 1` and `t = J + ι`; with `ι = 0` (no cherry) every
  tree is one edge and the disc is a one-layer strip of `t = J` regions;
* `strip_region_types` — in that strip both end regions straddle one junction (3-shells) and every middle region straddles one
  junction (a flat `(1,4)` region);
* `strip_balance` — a staggered strip (and a strip with extra fan shells over columns) is curvature-neutral for every length;
* `lens_needs_three_shells` — an interior region between the two layers forces at least three shells;
* `pocket_needs_three_shells` — a region meeting `v` twice encloses a pocket with at least three shells;
* `sigma_le_two` — shells have disjoint arcs of length `≥ n - P₃` on `v`, so `|v| < 3 (n - P₃)` gives `σ ≤ 2`;
* `defect_budget`, `defect_each_le` — in the curvature identity (total `0`, every term `≤ 1`, positive only for shells) the
  defects of all other cells add up to at most `σ`;
* `strip_length_budget` — the length budget of a strip that bounds the enumeration (uncovered part `U ≤ L - 2 (n - P₃)`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round45.ExactStrip

open Finset

/-- The attaching arc of a disc component with `J ≥ 1` junctions in its interior: the two end columns carry at least one segment
each, every one of the `J - 1` fully covered columns at least two (covering lemma); hence at least `2J` segments. -/
theorem segments_ge_two_mul (J sα sβ : ℕ) (full : List ℕ) (hlen : full.length + 1 = J)
    (hα : 1 ≤ sα) (hβ : 1 ≤ sβ) (hfull : ∀ x ∈ full, 2 ≤ x) :
    2 * J ≤ sα + sβ + full.sum := by
  have key : ∀ l : List ℕ, (∀ x ∈ l, 2 ≤ x) → 2 * l.length ≤ l.sum := by
    intro l
    induction l with
    | nil => intro _; simp
    | cons a t ih =>
      intro h
      have ha : 2 ≤ a := h a (by simp)
      have ht : 2 * t.length ≤ t.sum := ih (fun x hx => h x (List.mem_cons_of_mem a hx))
      simp only [List.length_cons, List.sum_cons]
      omega
  have := key full hfull
  omega

/-- Gauss–Bonnet for a disc component `Y` attached along an arc with `P` segments and `J ≥ 1` junctions: the region terms sum to
at least `2 + (P - 2J) + 2xα + 2xβ + V` (`V ≥ 0` the vertex terms, `xα, xβ ≥ 0` extra edges at the ends).  Every region has
`κ ≤ 1`, and `κ ≤ 0` unless it is a shell.  Hence `Y` contains at least two shells. -/
theorem two_shells_of_gauss_bonnet {ι : Type*} (Y : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell]
    (P J xα xβ V : ℤ) (hP : 2 * J ≤ P) (hxα : 0 ≤ xα) (hxβ : 0 ≤ xβ) (hV : 0 ≤ V)
    (hGB : 2 + (P - 2 * J) + 2 * xα + 2 * xβ + V ≤ ∑ D ∈ Y, κ D)
    (hκ : ∀ D ∈ Y, κ D ≤ if shell D then 1 else 0) :
    2 ≤ (Y.filter shell).card := by
  have hsum : ∑ D ∈ Y, κ D ≤ ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) := Finset.sum_le_sum hκ
  have hcard : ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) = ((Y.filter shell).card : ℤ) := by
    rw [← Finset.sum_filter]; simp
  have : (2 : ℤ) ≤ ((Y.filter shell).card : ℤ) := by linarith
  exact_mod_cast this

/-- The equality case: a disc component with exactly two shells has no slack at all. -/
theorem equality_of_two_shells {ι : Type*} (Y : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell]
    (P J xα xβ V : ℤ) (hP : 2 * J ≤ P) (hxα : 0 ≤ xα) (hxβ : 0 ≤ xβ) (hV : 0 ≤ V)
    (hGB : 2 + (P - 2 * J) + 2 * xα + 2 * xβ + V ≤ ∑ D ∈ Y, κ D)
    (hκ : ∀ D ∈ Y, κ D ≤ if shell D then 1 else 0)
    (htwo : (Y.filter shell).card = 2) :
    P = 2 * J ∧ xα = 0 ∧ xβ = 0 ∧ V = 0 ∧ ∑ D ∈ Y, κ D = 2 := by
  have hsum : ∑ D ∈ Y, κ D ≤ ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) := Finset.sum_le_sum hκ
  have hcard : ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) = ((Y.filter shell).card : ℤ) := by
    rw [← Finset.sum_filter]; simp
  rw [htwo] at hcard
  push_cast at hcard
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- In the equality case every non-shell region is flat (`κ = 0`): the region terms are bounded by the shell indicator and sum
to the number of shells. -/
theorem nonshell_flat {ι : Type*} (Y : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell]
    (hκ : ∀ D ∈ Y, κ D ≤ if shell D then 1 else 0)
    (hsum : ∑ D ∈ Y, κ D = ((Y.filter shell).card : ℤ)) :
    ∀ D ∈ Y, κ D = if shell D then 1 else 0 := by
  have hcard : ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) = ((Y.filter shell).card : ℤ) := by
    rw [← Finset.sum_filter]; simp
  have heq : ∑ D ∈ Y, κ D = ∑ D ∈ Y, (if shell D then (1 : ℤ) else 0) := by rw [hsum, hcard]
  exact (Finset.sum_eq_sum_iff_of_le hκ).mp heq

/-- Planar binary trees: the part of a dividing tree of the disc hanging from its landing point on `w`; internal nodes have two
children (degree 3), leaves are top vertices on `v`. -/
inductive BT
  | leaf : BT
  | node : BT → BT → BT

namespace BT

/-- number of internal nodes -/
def internal : BT → ℕ
  | leaf => 0
  | node l r => internal l + internal r + 1

/-- number of leaves -/
def leaves : BT → ℕ
  | leaf => 1
  | node l r => leaves l + leaves r

/-- a node with two leaf children -/
def hasCherry : BT → Prop
  | leaf => False
  | node leaf leaf => True
  | node l r => hasCherry l ∨ hasCherry r

theorem leaves_eq (t : BT) : t.leaves = t.internal + 1 := by
  induction t with
  | leaf => rfl
  | node l r ihl ihr => simp only [leaves, internal]; omega

/-- A binary tree with at least one internal node has a cherry.  In the strip disc a cherry of two top leaves encloses a region
whose boundary is its arc on `v` and two interior edges: a 2-shell, impossible when `2 P₂ < n` and `v` is Dehn-reduced. -/
theorem cherry_of_internal (t : BT) (h : 1 ≤ t.internal) : t.hasCherry := by
  induction t with
  | leaf => simp [internal] at h
  | node l r ihl ihr =>
    cases l with
    | leaf =>
      cases r with
      | leaf => simp [hasCherry]
      | node a b =>
        have : (node a b).hasCherry := ihr (by simp [internal])
        simp only [hasCherry]
        exact Or.inr this
    | node a b =>
      have : (node a b).hasCherry := ihl (by simp [internal])
      cases r with
      | leaf => simp only [hasCherry]; exact Or.inl this
      | node c d => simp only [hasCherry]; exact Or.inl this

end BT

/-- The counting of the equality case.  A disc with `t` regions, each with one arc on `v`; `t - 1` top vertices, each the leaf of
one dividing edge; `k` landing points on `w`; `ι` internal vertices of degree 3; `c` dividing trees; `g` dividing edges;
`P = J + 1 + k` segments on `w`; region terms: two 3-shells and `t - 2` regions with four interior edges (`Σ i = 4t - 2 = 2g + P`);
equality `P = 2J`.  Then `J = c + 1` and `t = J + ι`. -/
theorem strip_counting (t J k ι c g P : ℤ)
    (hforest : g = (t - 1 + k + ι) - c) (hdeg : 2 * g = (t - 1 + k) + 3 * ι)
    (hseg : P = J + 1 + k) (heq : P = 2 * J) (hsum : 2 * g + P = 4 * t - 2) :
    J = c + 1 ∧ t = J + ι := by
  constructor <;> linarith

/-- With no internal vertex (`ι = 0`, by the cherry lemma) the strip has `t = J` regions and `c = t - 1` dividing trees, each a
single edge from a top vertex to a landing point. -/
theorem strip_one_layer (t J k c g P : ℤ)
    (hforest : g = (t - 1 + k) - c) (hdeg : 2 * g = (t - 1 + k))
    (hseg : P = J + 1 + k) (heq : P = 2 * J) (hsum : 2 * g + P = 4 * t - 2) :
    t = J ∧ c = t - 1 ∧ k = t - 1 ∧ g = t - 1 := by
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Region types in the one-layer strip: an end region has `i = 1 + (1 + J_s)` interior edges, a middle region
`i = 2 + (1 + J_s)`, with `J_s ≤ 1` (covering lemma) and `i ∈ {3, 4}` (no 2-shell, equality case).  So end regions straddle exactly
one junction (3-shells), and if the two ends are the only shells, every middle region straddles one junction. -/
theorem strip_region_types (Js i : ℕ) (hJ : Js ≤ 1) (hi3 : 3 ≤ i) (hi4 : i ≤ 4) :
    (i = 2 + Js → Js = 1 ∧ i = 3) ∧ (i = 3 + Js → i ≠ 3 → Js = 1 ∧ i = 4) := by
  constructor
  · intro h; omega
  · intro h h3; omega

/-- A staggered strip is curvature-neutral for every number of regions `t ≥ 2`: two end shells `+1`, `t - 2` flat middle
regions, `t - 1` fully covered columns with two segments (flat), two partially covered end columns `-1`.  With `z` extra fan
shells over the covered columns (a middle region straddling no junction) the columns pay `-z` and the balance stays `0`. -/
theorem strip_balance (t z : ℤ) :
    (2 + z) + 0 * (t - 2) + (0 * (t - 1) - z) + 2 * (-1) = 0 := by ring

/-- The lens: an interior region `X` (at least 7 interior edges) between the core ladder and the top layer meets the core in at
most two segments (one junction at most: covering lemma), so at least five of its edges are shared with top regions; the top
regions whose whole lower side is one of the inner `t_X - 2` of these segments are 3-shells. -/
theorem lens_needs_three_shells (iX bX tX shells : ℕ) (hi : 7 ≤ iX) (hb : bX ≤ 2) (hsplit : iX = bX + tX)
    (hsh : tX - 2 ≤ shells) : 3 ≤ shells := by omega

/-- A pocket: a region meeting `v` twice cuts off a disc attached along `k ≥ 1` of its edges; Gauss–Bonnet for the pocket gives a
region sum of at least `2 + k`, and only shells have positive terms (at most `+1`). -/
theorem pocket_needs_three_shells (k S shells : ℤ) (hk : 1 ≤ k) (hGB : 2 + k ≤ S) (hS : S ≤ shells) : 3 ≤ shells := by
  linarith

/-- Shells have pairwise disjoint arcs of length at least `n - P₃` on `v`: if `|v| ≤ L < 3 (n - P₃)` there are at most two. -/
theorem sigma_le_two (σ a v L : ℕ) (hdisj : σ * a ≤ v) (hv : v ≤ L) (hL : L < 3 * a) : σ ≤ 2 := by
  by_contra h
  have h3 : 3 ≤ σ := by omega
  have : 3 * a ≤ σ * a := Nat.mul_le_mul_right a h3
  omega

/-- The defect budget (report §1.2): in the curvature identity of a reduced annular diagram (total `0`) every term is at most `1`,
and only shells can have a positive term; hence the total defect of the other cells (the sum of `-κ`) is at most the number `σ` of
shells. -/
theorem defect_budget {ι : Type*} (S : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell]
    (hsum : ∑ x ∈ S, κ x = 0) (hsh : ∀ x ∈ S, shell x → κ x ≤ 1) :
    ∑ x ∈ S.filter (fun x => ¬ shell x), (-κ x) ≤ ((S.filter shell).card : ℤ) := by
  have h1 : ∑ x ∈ S.filter shell, κ x ≤ ((S.filter shell).card : ℤ) := by
    calc ∑ x ∈ S.filter shell, κ x ≤ ∑ _x ∈ S.filter shell, (1 : ℤ) := by
          apply Finset.sum_le_sum; intro x hx; rw [Finset.mem_filter] at hx; exact hsh x hx.1 hx.2
      _ = ((S.filter shell).card : ℤ) := by simp
  have h2 : ∑ x ∈ S.filter shell, κ x + ∑ x ∈ S.filter (fun x => ¬ shell x), κ x = 0 := by
    rw [Finset.sum_filter_add_sum_filter_not]; exact hsum
  have h3 : ∑ x ∈ S.filter (fun x => ¬ shell x), (-κ x) = - ∑ x ∈ S.filter (fun x => ¬ shell x), κ x := by
    rw [Finset.sum_neg_distrib]
  linarith

/-- Each single defect is at most `σ` (report §1.2): with `σ ≤ 2` no vertex of degree `≥ 5` (defect `≥ 4`) and no interior region
with `≥ 9` edges occur, and a vertex of degree 4 (defect 2) uses the whole budget. -/
theorem defect_each_le {ι : Type*} (S : Finset ι) (κ : ι → ℤ) (shell : ι → Prop) [DecidablePred shell]
    (hsum : ∑ x ∈ S, κ x = 0) (hsh : ∀ x ∈ S, shell x → κ x ≤ 1) (hns : ∀ x ∈ S, ¬ shell x → κ x ≤ 0)
    (y : ι) (hy : y ∈ S) (hny : ¬ shell y) : -κ y ≤ ((S.filter shell).card : ℤ) := by
  have hb := defect_budget S κ shell hsum hsh
  have hle : -κ y ≤ ∑ x ∈ S.filter (fun x => ¬ shell x), (-κ x) := by
    apply Finset.single_le_sum (f := fun x => -κ x)
    · intro x hx
      rw [Finset.mem_filter] at hx
      have := hns x hx.1 hx.2
      linarith
    · rw [Finset.mem_filter]; exact ⟨hy, hny⟩
  linarith

/-- Length budget of a strip (report §1.5): `|v| = U + |δ₁| + |δ_t| + Σ_middle |δ_s| ≤ L` with end shells of length `≥ a = n - P₃`
and `t - 2` middle regions of length `≥ 1` leaves `U + (t - 2) ≤ L - 2a` for the uncovered part `U` of the core word. -/
theorem strip_length_budget (U a L t mid e1 e2 : ℤ) (hv : U + e1 + e2 + mid ≤ L) (h1 : a ≤ e1) (h2 : a ≤ e2)
    (hmid : t - 2 ≤ mid) : U + (t - 2) ≤ L - 2 * a := by
  linarith

end ACResearch.Round45.ExactStrip
