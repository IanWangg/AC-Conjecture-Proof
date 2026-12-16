import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 48, track exact: the arithmetic of the σ = 3 reduction (research/round-48-exact.md §1)

Setting (Rounds 45–47): `W` is C(7), not P3, `2P₂ < n`; `u` is strongly reduced (Dehn-reduced, no 3-site); `v` is a Dehn-reduced
partner of `u` with `|v| ≤ L`; `M` is a reduced annular diagram for `(u, v)`; a *shell* is a region with exactly one boundary
edge, on `v`, and three interior edges, so its `v`-arc is a 3-site of `v` of length `≥ a := n - P₃`; shell arcs are pairwise
disjoint arcs of `v`.  The diagram facts (Lyndon–Schupp V, Rounds 45–47 §1) are on paper; this file checks the counting:

* `shells_le_three`: if `L < 4a` the diagram has at most three shells;
* `nonshell_length_le`: the `v`-length outside the shell arcs is at most `L - 3a` when there are three shells;
* `lam0_arcs_exact`: if `L = 3a` (λ₃ = 0) the three shell arcs have length exactly `a` and cover `v`;
* `lam0_bead_corner_two`, `lam0_bead_corners_high`, `lam0_bead_one_region`, `lam0_copy_edge`, `lam0_hanging_disc_corner_two`,
  `lam0_hanging_disc_corner_high`: with λ₃ = 0 every singular configuration is excluded (a corner region, a one-region bead, a copy
  edge or a bubble's corner region would put non-shell `v`-length `≥ 1` on `v`; corners of degree `≥ 3` cost `≥ 3` each);
* `annulus_defect_three`, `at_most_one_high_vertex`: in the non-singular annulus with three shells the non-shell cells carry total
  defect exactly `3`, so at most one `v`-vertex has degree `≥ 4` (defect `≥ 2` each);
* `lam0_compatible_junctions`: hence at least two of the three junctions of `v = a₁ a₂ a₃` are vertices of degree 3, i.e.
  compatible junctions (the shared side edge reads `λ` after `a_j` and `λ⁻¹` before `a_{j+1}`).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round48.ExactS3

/-- Disjoint shell arcs of length `≥ a` inside `v` (`|v| ≤ L < 4a`): at most three shells. -/
theorem shells_le_three (σ a v L : ℕ) (harcs : σ * a ≤ v) (hv : v ≤ L) (hL : L < 4 * a) : σ ≤ 3 := by
  by_contra h
  have h4 : 4 ≤ σ := by omega
  have : 4 * a ≤ σ * a := Nat.mul_le_mul_right a h4
  omega

/-- With three shells (arcs `a₁, a₂, a₃ ≥ a`) the rest `g` of `v` (non-shell arcs and copy edges) has length `≤ L - 3a`. -/
theorem nonshell_length_le (a a₁ a₂ a₃ g L : ℕ) (h₁ : a ≤ a₁) (h₂ : a ≤ a₂) (h₃ : a ≤ a₃) (hv : a₁ + a₂ + a₃ + g ≤ L) :
    g + 3 * a ≤ L := by omega

/-- **λ₃ = 0.**  If `L = 3a`, the three shell arcs have length exactly `a` and nothing else lies on `v`. -/
theorem lam0_arcs_exact (a a₁ a₂ a₃ g : ℕ) (h₁ : a ≤ a₁) (h₂ : a ≤ a₂) (h₃ : a ≤ a₃) (hv : a₁ + a₂ + a₃ + g ≤ 3 * a) :
    g = 0 ∧ a₁ = a ∧ a₂ = a ∧ a₃ = a := by omega

/-- A bead corner of bead-degree 2 has a corner region holding an `α`-edge and a `β`-edge: it has a `v`-edge but two boundary
edges, so it is not a shell, and its `v`-arc (length `≥ 1`) is non-shell `v`-length: impossible when `g = 0`. -/
theorem lam0_bead_corner_two (g arc : ℕ) (harc : 1 ≤ arc) (hg : arc ≤ g) (h0 : g = 0) : False := by omega

/-- Both corners of a bead of degree `≥ 3` cost `≥ 3` each (Round 46 `corner_degree_two`); the bead budget
`#shells(B) = Σ costs + Σ defects` (all summands `≥ 0`) then needs `≥ 6 > 3` shells. -/
theorem lam0_bead_corners_high (shells cp cq rest : ℤ) (hp : 3 ≤ cp) (hq : 3 ≤ cq) (hr : 0 ≤ rest)
    (hbud : shells = cp + cq + rest) (hσ : shells ≤ 3) : False := by linarith

/-- A one-region bead is a relator `αβ⁻¹` with `|β| = n/2 ≥ 1` on `v` and no shell: non-shell `v`-length `≥ 1`. -/
theorem lam0_bead_one_region (g β : ℕ) (hβ : 1 ≤ β) (hg : β ≤ g) (h0 : g = 0) : False := by omega

/-- A copy edge (an edge on `u` and on `v` with no region) is non-shell `v`-length `≥ 1`. -/
theorem lam0_copy_edge (g e : ℕ) (he : 1 ≤ e) (hg : e ≤ g) (h0 : g = 0) : False := by omega

/-- A disc hanging off `v` at a vertex of disc-degree 2: the region holding both boundary edges at the attachment vertex has two
`v`-arcs (split by the marked vertex), so it is not a shell, and its arcs are non-shell `v`-length `≥ 2`. -/
theorem lam0_hanging_disc_corner_two (g arcs : ℕ) (harcs : 2 ≤ arcs) (hg : arcs ≤ g) (h0 : g = 0) : False := by omega

/-- A disc hanging off `v` at a vertex of disc-degree `≥ 3`: Gauss–Bonnet `Σ_Z κ = 6` with the attachment vertex `≤ 0`, at most
three shells (`+1` each) and every other term `≤ 0` gives `6 ≤ 3`. -/
theorem lam0_hanging_disc_corner_high (attach shells others : ℤ) (ha : attach ≤ 0) (hs : shells ≤ 3) (ho : others ≤ 0)
    (hGB : attach + shells + others = 6) : False := by linarith

/-- **Defect budget of the annulus.**  `Σ κ = 0` (`χ = 0`, no copy edge); the positive terms are exactly the shells (`+1`
each; Rounds 45–47: interior regions `i ≥ 7`, regions with one `u`-edge `i ≥ 4` since `u` has no 3-site, regions with one `v`-edge
`i ≥ 3` with equality exactly for shells, regions with `e ≥ 2` boundary edges `i ≥ e`, vertices of degree `≥ 3`).  With three
shells the non-shell cells carry total defect `3`. -/
theorem annulus_defect_three (shells nonshell : ℤ) (hs : shells = 3) (hGB : shells + nonshell = 0) : -nonshell = 3 := by
  linarith

/-- A vertex of degree `d ≥ 4` has `κ = 6 - 2d ≤ -2`; two such `v`-vertices would need defect `≥ 4 > 3`. -/
theorem at_most_one_high_vertex (d₁ d₂ rest : ℤ) (h₁ : 2 ≤ d₁) (h₂ : 2 ≤ d₂) (hr : 0 ≤ rest) (htot : d₁ + d₂ + rest = 3) :
    False := by linarith

/-- **Compatible junctions.**  The three `v`-vertices of `v = a₁ a₂ a₃` (a set `J` of three junctions) contain at most one
vertex of degree `≥ 4` (a set `H`); the others have degree 3 and are compatible.  So at least two junctions are compatible. -/
theorem lam0_compatible_junctions {α : Type*} [DecidableEq α] (J H : Finset α) (hJ : J.card = 3) (hH : H.card ≤ 1) :
    2 ≤ (J \ H).card := by
  have := Finset.le_card_sdiff H J
  omega

end ACResearch.Round48.ExactS3

#print axioms ACResearch.Round48.ExactS3.shells_le_three
#print axioms ACResearch.Round48.ExactS3.nonshell_length_le
#print axioms ACResearch.Round48.ExactS3.lam0_arcs_exact
#print axioms ACResearch.Round48.ExactS3.lam0_bead_corner_two
#print axioms ACResearch.Round48.ExactS3.lam0_bead_corners_high
#print axioms ACResearch.Round48.ExactS3.lam0_bead_one_region
#print axioms ACResearch.Round48.ExactS3.lam0_copy_edge
#print axioms ACResearch.Round48.ExactS3.lam0_hanging_disc_corner_two
#print axioms ACResearch.Round48.ExactS3.lam0_hanging_disc_corner_high
#print axioms ACResearch.Round48.ExactS3.annulus_defect_three
#print axioms ACResearch.Round48.ExactS3.at_most_one_high_vertex
#print axioms ACResearch.Round48.ExactS3.lam0_compatible_junctions
