import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 49, track exact: the counting behind the tiling filter (research/round-49-exact.md §1, Theorem G)

Setting (Rounds 45–48): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced; `v` a Dehn-reduced partner; `M` a reduced annular
diagram for `(u, v)` with exactly `σ` *v-shells* (regions with one boundary edge, on `v`, and three interior edges).  Curvature:
`κ(x) = 6 - 2 d(x)` for a vertex, `κ(D) = 6 - i(D) - 2 e(D)` for a region.  The diagram facts (Lyndon–Schupp V, Round 47 §1.2–1.4)
are on paper; this file checks the arithmetic used in §1:

* `pocket_shells`, `pocket_exact`: a region with two `v`-edges cuts off a disc `Z` along a path of `k ≥ 1` of its edges; the
  cut-off count is `Σ_Z κ_M = 2 + k`, so `Z` holds `≥ 3` shells, and with `σ ≤ 3` exactly `k = 1` and `Z` is otherwise flat;
* `two_pockets_impossible`: a region with three `v`-edges cuts off two disjoint pockets: `≥ 6 > 4 ≥ σ` shells;
* Lemma NP (no pockets for `σ ≤ 3` when `2 g_max < n`): `pocket_neighbour_flat`, `pocket_neighbour_gap` (the region across the
  pocket path is a flat `(0,2)` region with `≥ n - P₂ > n/2` non-shell letters), `shared_corner_sigma3` (a bead region holding both
  corners has `e = 3`, `i = 1`, so it cuts off a pocket), `hanging_disc_sigma3_gap` (a hanging disc has `≥ n - m > g_max` non-shell
  letters);
* `pocket_region_cost`: a `(0,2)` region with `i = 2` has its two `v`-arcs of total length `≥ n - 2m`; so if `n - 2m > g_max` it
  cannot occur and every region with two `v`-edges has defect `≥ 1` (cost `1/2` per tile in the doubled bookkeeping);
* `bead_shells`, `bead_corner_cost_nonneg`: in a bead with both corners of bead-degree 2 and distinct corner regions with `e = 2`,
  `#shells(B) = (i_p - 1) + (i_q - 1) + rest` (the uniform corner cost `i - 1`);
* `wild_corner_shells`: a bead corner of bead-degree `≥ 3` forces `#shells(B) ≥ 3` (cost `3`, doubled `6`);
* `shared_corner_shells`: a bead region holding both corners (`e ≥ 3`, `i ≥ 1`) forces `#shells(B) ≥ 3`;
* `hanging_disc_sigma3`, `hanging_disc_sigma4`: a disc hanging off `v` holds `≥ 3` shells and its corner region has `e = 2` and
  `i = 1` (σ = 3) resp. `i ≤ 2` (σ = 4); its two `v`-arcs then have length `≥ n - m` resp. `≥ n - 2m`;
* `one_region_bead`: a one-region bead puts `n/2` letters on `v` outside the shells;
* `shell_middle_one_piece`, `B_cost_bound`, `column_cost`, `corner_cost`: the per-tile costs;
* `annulus_budget`, `tiling_budget`: the doubled tile and vertex costs sum to at most `2σ`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round49.ExactTile

open Finset

/-- **Pocket count.**  `Z` is cut off by a region `D` with two `v`-edges along a path of `k ≥ 1` edges of `D`.  Bookkeeping (Round 47
§1.2): each of the `k` path edges becomes a boundary run of a `Z`-region (`s - 2ρ = -1` each), the two corners lose one edge
(`+2` each), so `6 = Σ_Z κ_Z = Σ_Z κ_M - k + 4`, i.e. `Σ_Z κ_M = 2 + k`.  Shells count `+1`, everything else `≤ 0`. -/
theorem pocket_shells (shells rest k : ℤ) (hk : 1 ≤ k) (hrest : rest ≤ 0) (hZ : shells + rest - k + 4 = 6) : 3 ≤ shells := by
  linarith

/-- With at most three shells the pocket path is a single edge and `Z` is otherwise flat. -/
theorem pocket_exact (shells rest k : ℤ) (hk : 1 ≤ k) (hrest : rest ≤ 0) (hZ : shells + rest - k + 4 = 6) (hσ : shells ≤ 3) :
    k = 1 ∧ rest = 0 ∧ shells = 3 := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Two disjoint pockets (a region with three `v`-edges) need `≥ 6` shells: impossible for `σ ≤ 4`. -/
theorem two_pockets_impossible (s₁ s₂ σ : ℤ) (h₁ : 3 ≤ s₁) (h₂ : 3 ≤ s₂) (hσ : s₁ + s₂ ≤ σ) (hσ4 : σ ≤ 4) : False := by
  linarith

/-- **Lemma NP, the pocket neighbour.**  With `σ ≤ 3` the pocket is flat apart from its three shells, `k = 1`, and the two ends of the
pocket path have degree 3; so the region `Y` across the path edge has a `v`-edge at each end.  One arc would make `Z = {Y}` (no shell),
so `e(Y) ≥ 2`; `Y` is then not a shell, hence flat: `e = 2`, `i = 2`. -/
theorem pocket_neighbour_flat (i e : ℤ) (he : 2 ≤ e) (hi : 1 ≤ i) (hflat : 6 - i - 2 * e = 0) : e = 2 ∧ i = 2 := by
  omega

/-- The flat `(0,2)` region `Y` is two `v`-arcs and two pieces: its `b ≥ n - P₂` letters are non-shell, `b ≤ g_max`; with `2P₂ < n` and
`2 g_max < n` this is impossible. -/
theorem pocket_neighbour_gap (n P2 b gmax : ℕ) (hb : n ≤ b + P2) (hg : b ≤ gmax) (hP : 2 * P2 < n) (hgap : 2 * gmax < n) :
    False := by
  omega

/-- A bead region holding both corners with `σ ≤ 3`: `e = 3`, `i = 1`, every other cell of the bead flat; so it is one `v`-`u`-`v` arc and
one interior edge, which cuts off a pocket (the `u`-`v`-`u` arc would leave the bead without `v`-shells). -/
theorem shared_corner_sigma3 (shells rest i e : ℤ) (he : 3 ≤ e) (hi : 1 ≤ i) (hrest : 0 ≤ rest) (hσ : shells ≤ 3)
    (h : 6 = 2 + 2 + (6 - i - 2 * e) + shells - rest) : e = 3 ∧ i = 1 ∧ rest = 0 := by
  omega

/-- A disc hanging off `v` with `σ ≤ 3`: its corner region has `i = 1`, so `b ≥ n - m` non-shell letters; `m ≤ P₂`. -/
theorem hanging_disc_sigma3_gap (n m P2 b gmax : ℕ) (hb : n ≤ b + m) (hm : m ≤ P2) (hg : b ≤ gmax) (hP : 2 * P2 < n)
    (hgap : 2 * gmax < n) : False := by
  omega

/-- A `(0,2)` region with `i = 2`: relator `β₁ s β₂ s'` with pieces `s, s'` (`≤ m` letters each), so `|β₁| + |β₂| ≥ n - 2m`; both arcs
are non-shell `v`-length `≤ g_max`.  Hence `n - 2m > g_max` excludes `i = 2`: such a region has `i ≥ 3`, defect `i - 2 ≥ 1`. -/
theorem pocket_region_cost (n m b₁ b₂ s s' gmax : ℕ) (hs : s ≤ m) (hs' : s' ≤ m) (hrel : b₁ + s + b₂ + s' = n)
    (hg : b₁ + b₂ ≤ gmax) (hgap : gmax + 2 * m < n) : False := by
  omega

/-- **Bead identity.**  Both corners of bead-degree 2 (`κ = 2` each), distinct corner regions with `e = 2` (`κ = 2 - i`), shells `+1`,
all other cells `-rest ≤ 0`: `6 = 2 + 2 + (2 - i_p) + (2 - i_q) + shells - rest`. -/
theorem bead_shells (shells rest ip iq : ℤ) (h : 6 = 2 + 2 + (2 - ip) + (2 - iq) + shells - rest) :
    shells = (ip - 1) + (iq - 1) + rest := by linarith

theorem bead_corner_cost_nonneg (ip : ℤ) (h : 1 ≤ ip) : 0 ≤ ip - 1 := by linarith

/-- **Wild corner.**  A corner `p` of bead-degree `d ≥ 3` (`κ(p) = 6 - 2d ≤ 0`), the other corner of degree 2 with corner region
`i_q ≥ 1`: `#shells(B) ≥ 3`; and `= 3` forces `d = 3`, `i_q = 1` and every other cell flat. -/
theorem wild_corner_shells (shells rest d iq : ℤ) (hd : 3 ≤ d) (hq : 1 ≤ iq) (hrest : 0 ≤ rest)
    (h : 6 = (6 - 2 * d) + 2 + (2 - iq) + shells - rest) : 3 ≤ shells ∧ (shells = 3 → d = 3 ∧ iq = 1 ∧ rest = 0) := by
  refine ⟨by linarith, fun h3 => ⟨by linarith, by linarith, by linarith⟩⟩

/-- **Shared corner region.**  One region `D` holds both corners (`e ≥ 3` boundary edges, `i ≥ 1`): `κ(D) = 6 - i - 2e ≤ -1`,
`6 = 2 + 2 + κ(D) + shells - rest`, so `#shells(B) = 2 + (i + 2e - 6) + rest ≥ 3`. -/
theorem shared_corner_shells (shells rest i e : ℤ) (he : 3 ≤ e) (hi : 1 ≤ i) (hrest : 0 ≤ rest)
    (h : 6 = 2 + 2 + (6 - i - 2 * e) + shells - rest) : shells = 2 + (i + 2 * e - 6) + rest ∧ 3 ≤ shells := by
  refine ⟨by linarith, by nlinarith⟩

/-- **Hanging disc, σ = 3.**  A leaf block `Z` on `v` attached at `p` of `Z`-degree 2 (`κ = 2`); its corner region has `e ≥ 2`,
`i ≥ 1`; `6 = 2 + (6 - i - 2e) + shells - rest`.  With `shells ≤ 3`: `i = 1`, `e = 2`. -/
theorem hanging_disc_sigma3 (shells rest i e : ℤ) (he : 2 ≤ e) (hi : 1 ≤ i) (hrest : 0 ≤ rest) (hσ : shells ≤ 3)
    (h : 6 = 2 + (6 - i - 2 * e) + shells - rest) : i = 1 ∧ e = 2 := by
  constructor <;> nlinarith

/-- **Hanging disc, σ = 4.**  Same count with `shells ≤ 4`: `e = 2` and `i ≤ 2`. -/
theorem hanging_disc_sigma4 (shells rest i e : ℤ) (he : 2 ≤ e) (hi : 1 ≤ i) (hrest : 0 ≤ rest) (hσ : shells ≤ 4)
    (h : 6 = 2 + (6 - i - 2 * e) + shells - rest) : e = 2 ∧ i ≤ 2 := by
  constructor <;> nlinarith

/-- The corner region of a hanging disc has relator `β₁ β₂ S` with `S` a product of `i` pieces (`≤ i·m` letters): its two `v`-arcs
(both non-shell) have total length `≥ n - i·m`; so `n - i·m > g_max` excludes the disc. -/
theorem hanging_disc_gap (n m i b S gmax : ℕ) (hS : S ≤ i * m) (hrel : b + S = n) (hb : b ≤ gmax) (hgap : gmax + i * m < n) :
    False := by
  have : n ≤ gmax + i * m := by omega
  omega

/-- A one-region bead `αβ⁻¹` (`u`, `v` Dehn-reduced, so `|α|, |β| ≤ n/2`) has `|β| = n/2`, all of it non-shell. -/
theorem one_region_bead (n a b gmax : ℕ) (ha : 2 * a ≤ n) (hb : 2 * b ≤ n) (hrel : a + b = n) (hg : b ≤ gmax)
    (hgap : 2 * gmax < n) : False := by omega

/-- A shell (`i = 3`) whose end vertices both have degree 3: complement = (right edge)(middle)(left edge), so the middle is exactly
one interior edge, a single nonempty piece. -/
theorem shell_middle_one_piece (i sides middle : ℕ) (hi : i = 3) (hs : sides = 2) (hsum : sides + middle = i) : middle = 1 := by
  omega

/-- A `(0,1)` region with `i ≥ 4`: the middle `i - 2` edges cover a word needing `k` pieces, so `k ≤ i - 2` and the defect `i - 4` is
`≥ max(0, k - 2)`; defect `≤ 3` gives `k ≤ 5`. -/
theorem B_cost_bound (i k : ℕ) (hi : 4 ≤ i) (hk : k ≤ i - 2) (hd : i - 4 ≤ 3) : k - 2 ≤ i - 4 ∧ k ≤ 5 := by omega

/-- A column with `i₁, i₂ ≥ 1` side edges: `κ = 6 - (i₁ + i₂) - 4`, defect `i₁ + i₂ - 2 ≥ 0`. -/
theorem column_cost (i₁ i₂ : ℤ) (h₁ : 1 ≤ i₁) (h₂ : 1 ≤ i₂) : 0 ≤ -(6 - (i₁ + i₂) - 2 * 2) := by linarith

/-- A bead corner region (`e = 2`, `i ≥ 1`): uniform cost `(i - 2) + 1 = i - 1 ≥ 0` (its defect plus one per held corner). -/
theorem corner_cost (i : ℤ) (hi : 1 ≤ i) : -(6 - i - 2 * 2) + 1 = i - 1 ∧ 0 ≤ i - 1 := by constructor <;> linarith

/-- **Budget (annulus).**  `Σ κ = 0`; shells `+1` each (`σ` of them); every other cell has defect `d ≥ 0`: `Σ d = σ`.  Tiles carry
doubled costs `c ≤ 2 d` of their regions (a region with two tiles splits its share) and `v`-vertices of degree `≥ 4` cost
`4 ≤ 2·(2 deg - 6)`: the sum of all tile and vertex costs is `≤ 2σ`. -/
theorem annulus_budget {ι : Type*} (cells : Finset ι) (d c : ι → ℤ) (σ : ℤ)
    (hc : ∀ x ∈ cells, c x ≤ 2 * d x) (hsum : ∑ x ∈ cells, d x = σ) : ∑ x ∈ cells, c x ≤ 2 * σ := by
  calc ∑ x ∈ cells, c x ≤ ∑ x ∈ cells, 2 * d x := Finset.sum_le_sum hc
    _ = 2 * ∑ x ∈ cells, d x := by rw [Finset.mul_sum]
    _ = 2 * σ := by rw [hsum]

/-- **Budget (bead chain).**  `Σ_B #shells(B) = σ` and in every bead the uniform costs (corner costs `i - 1`, defects of the other
cells) sum to `#shells(B)`; doubled tile costs `c ≤ 2·cost`: total `≤ 2σ`. -/
theorem tiling_budget {β ι : Type*} (beads : Finset β) (cells : β → Finset ι) (cost c : ι → ℤ) (shells : β → ℤ) (σ : ℤ)
    (hc : ∀ b ∈ beads, ∀ x ∈ cells b, c x ≤ 2 * cost x) (hb : ∀ b ∈ beads, ∑ x ∈ cells b, cost x = shells b)
    (hσ : ∑ b ∈ beads, shells b = σ) : ∑ b ∈ beads, ∑ x ∈ cells b, c x ≤ 2 * σ := by
  calc ∑ b ∈ beads, ∑ x ∈ cells b, c x ≤ ∑ b ∈ beads, ∑ x ∈ cells b, 2 * cost x :=
        Finset.sum_le_sum fun b hb' => Finset.sum_le_sum fun x hx => hc b hb' x hx
    _ = ∑ b ∈ beads, 2 * shells b := Finset.sum_congr rfl fun b hb' => by rw [← Finset.mul_sum, hb b hb']
    _ = 2 * σ := by rw [← Finset.mul_sum, hσ]

end ACResearch.Round49.ExactTile

#print axioms ACResearch.Round49.ExactTile.pocket_shells
#print axioms ACResearch.Round49.ExactTile.pocket_exact
#print axioms ACResearch.Round49.ExactTile.two_pockets_impossible
#print axioms ACResearch.Round49.ExactTile.pocket_neighbour_flat
#print axioms ACResearch.Round49.ExactTile.pocket_neighbour_gap
#print axioms ACResearch.Round49.ExactTile.shared_corner_sigma3
#print axioms ACResearch.Round49.ExactTile.hanging_disc_sigma3_gap
#print axioms ACResearch.Round49.ExactTile.pocket_region_cost
#print axioms ACResearch.Round49.ExactTile.bead_shells
#print axioms ACResearch.Round49.ExactTile.bead_corner_cost_nonneg
#print axioms ACResearch.Round49.ExactTile.wild_corner_shells
#print axioms ACResearch.Round49.ExactTile.shared_corner_shells
#print axioms ACResearch.Round49.ExactTile.hanging_disc_sigma3
#print axioms ACResearch.Round49.ExactTile.hanging_disc_sigma4
#print axioms ACResearch.Round49.ExactTile.hanging_disc_gap
#print axioms ACResearch.Round49.ExactTile.one_region_bead
#print axioms ACResearch.Round49.ExactTile.shell_middle_one_piece
#print axioms ACResearch.Round49.ExactTile.B_cost_bound
#print axioms ACResearch.Round49.ExactTile.column_cost
#print axioms ACResearch.Round49.ExactTile.corner_cost
#print axioms ACResearch.Round49.ExactTile.annulus_budget
#print axioms ACResearch.Round49.ExactTile.tiling_budget
