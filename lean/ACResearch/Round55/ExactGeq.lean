import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 55, track exact: arithmetic of Theorem G at equality `2 g_max = n` (research/round-55-exact.md §1)

Setting (Rounds 45–54): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced; `v` Dehn-reduced; `M` a reduced annular diagram for
`(u, v)` with exactly `σ` v-shells, `1 ≤ σ ≤ 3`; `g_max = |v| - σ (n - P₃)`.  Curvature `κ(x) = 6 - 2 d(x)`,
`κ(D) = 6 - i(D) - 2 e(D)`; a bead is a disc (`Σ κ = 6`).  Round 49's Theorem G assumed `2 g_max < n`, used only (a) to exclude a
one-region bead and (b) in Lemma NP (i), (iii) as `n - P₂ > n/2 > g_max`, `n - m > n/2 > g_max`.

* `one_region_bead_half` — a one-region bead (`∂D = α β⁻¹`) has `|α| = |β| = n/2` (both sides Dehn-reduced);
* `geq_nonshell_on_bead` — at `2 g_max = n` such a bead carries every non-shell letter of `v`: `g = |β|`;
* `vertex_wild` — a corner of bead-degree `≥ 3` has `κ ≤ 0`;
* `region_two_runs` — a region with `e ≥ 2` runs separated by interior edges (`i ≥ e`) has `κ ≤ 0`;
* `wild_corners_shells` — a bead whose two corners are wild and whose other cells have `κ ≤ 0` except the shells holds `≥ 6` shells;
* `geq_one_region_bead_impossible` — hence at `2 g_max = n` and `σ ≤ 3` no one-region bead occurs (σ ≥ 1);
* `np_equality`, `np_hanging_equality` — Lemma NP (i), (iii) need only `2 g_max ≤ n`;
* `np_go`, `u3_geq_bead`, `u3_corner_disc`, `sigma_le_two_pocket`, `hanging_u_one_ushell` — Theorem G^O, T₃^U at equality, the
  second reading of the u-shell argument and Proposition G^{U,O} (σ ≤ 2, τ ≤ 1);
* `p140_geq` — V20b bwl 27, 140-line pair (`n = 18`, `n - P₃ = 6`): at `|v| = 27`, `g_max = 9`, `2 g_max = n` (Theorem G= applies),
  and `|v| ≤ 26` gives `2 g_max < n` (Round 49's Theorem G applies).

The planar statements are proved in the report only.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round55.ExactGeq

/-- A one-region bead: `|α| + |β| = n` with `2|α| ≤ n` (`u` Dehn-reduced) and `2|β| ≤ n` (`v` Dehn-reduced) forces `2|β| = n`. -/
theorem one_region_bead_half (n a b : ℕ) (hab : a + b = n) (ha : 2 * a ≤ n) (hb : 2 * b ≤ n) : 2 * b = n ∧ 2 * a = n := by
  omega

/-- At `2 g_max = n`: the non-shell length `g` satisfies `g ≤ g_max`; the bead side `β` (non-shell, `2|β| = n`) is part of it, so
`g = |β|`: every letter of `v` outside `β` lies on a shell arc, and every shell arc has the minimal length `n - P₃`. -/
theorem geq_nonshell_on_bead (n g gmax b : ℕ) (hg : g ≤ gmax) (heq : 2 * gmax ≤ n) (hb : 2 * b = n) (hbg : b ≤ g) :
    g = b ∧ gmax = b := by
  omega

/-- Shell arcs at equality: `|v| = g + Σ shell arcs`, each arc `≥ n - P₃`, `g = g_max = |v| - σ (n - P₃)`; so the arcs sum to
exactly `σ (n - P₃)` (each is minimal). -/
theorem geq_shells_minimal (v g gmax σ c S : ℕ) (hv : v = g + S) (hgmax : gmax + σ * c = v) (hg : g = gmax) :
    S = σ * c := by
  omega

/-- A corner of bead-degree `d ≥ 3` has `κ = 6 - 2d ≤ 0`. -/
theorem vertex_wild (d : ℤ) (hd : 3 ≤ d) : 6 - 2 * d ≤ 0 := by
  linarith

/-- A region with `e ≥ 2` boundary runs, separated by interior edges (`i ≥ e`), has `κ = 6 - i - 2e ≤ 0`. -/
theorem region_two_runs (i e : ℤ) (he : 2 ≤ e) (hi : e ≤ i) : 6 - i - 2 * e ≤ 0 := by
  linarith

/-- Bead identity with two wild corners: `6 = κ(p) + κ(q) + s + rest` with `κ(p), κ(q) ≤ 0` and `rest ≤ 0` (every non-shell
cell, since no region runs through a corner) gives `s ≥ 6` shells. -/
theorem wild_corners_shells (kp kq s rest : ℤ) (h : 6 = kp + kq + s + rest) (hp : kp ≤ 0) (hq : kq ≤ 0) (hr : rest ≤ 0) :
    6 ≤ s := by
  linarith

/-- Theorem G at equality: a bead other than the one-region bead, whose `v`-side consists of shell arcs only, holds `≥ 6` shells,
which exceeds `σ ≤ 3`.  (Its corners are wild: a corner of bead-degree 2 lies on a region with a `u`-letter and a `v`-letter,
which is not a shell.)  So no one-region bead occurs. -/
theorem geq_one_region_bead_impossible (σ sB : ℕ) (hσ : σ ≤ 3) (hsB : sB ≤ σ) (h6 : 6 ≤ sB) : False := by
  omega

/-- The same count with `σ ≤ 5`: the argument excludes one-region beads at `2 g_max = n` for every `1 ≤ σ ≤ 5`. -/
theorem geq_one_region_bead_impossible_five (σ sB : ℕ) (hσ : σ ≤ 5) (hsB : sB ≤ σ) (h6 : 6 ≤ sB) : False := by
  omega

/-- Lemma NP (i) at equality: the neighbour `Y` (two `v`-arcs, two pieces) has `≥ n - P₂` non-shell letters, and
`n - P₂ > g_max` already follows from `2 P₂ < n` and `2 g_max ≤ n`. -/
theorem np_equality (n P2 gmax : ℕ) (hP2 : 2 * P2 < n) (heq : 2 * gmax ≤ n) : gmax < n - P2 := by
  omega

/-- Lemma NP (iii) at equality: the corner region of a hanging disc has `≥ n - m` non-shell letters, `m ≤ P₂`. -/
theorem np_hanging_equality (n m P2 gmax : ℕ) (hm : m ≤ P2) (hP2 : 2 * P2 < n) (heq : 2 * gmax ≤ n) : gmax < n - m := by
  omega

/-- The 140-line pair of V20b bwl 27 (`W = xxxxxxyxYYxyXXXXXy`, `n = 18`, `n - P₃ = 6`, `L = 27`): words of length 27 are exactly at
equality (Theorem G=), shorter ones (odd lengths 19..25) are below it (Round 49's Theorem G). -/
theorem p140_geq : (27 - 3 * 6) * 2 = 18 ∧ ∀ N : ℕ, 18 ≤ N → N ≤ 26 → 2 * (N - 18) < 18 := by
  refine ⟨by norm_num, ?_⟩
  intro N h1 h2
  omega

/-- Theorem G^O (one-region beads as O tiles): Lemma NP (i), (iii) only need `g_max < n - P₂` (the flat neighbour, resp. the
hanging corner region, has `≥ n - P₂`, resp. `≥ n - m ≥ n - P₂`, non-shell letters). -/
theorem np_go (n P2 m gmax y : ℕ) (hm : m ≤ P2) (hg : gmax < n - P2) (hy : n - P2 ≤ y ∨ n - m ≤ y) : gmax < y := by
  omega

/-- T₃^U at equality: with `τ ≤ 1` u-shells the bead with two wild corners needs `6 ≤ s(B) + τ(B) ≤ σ + τ ≤ 4`. -/
theorem u3_geq_bead (σ τ sB tB : ℕ) (hσ : σ ≤ 3) (hτ : τ ≤ 1) (hs : sB ≤ σ) (ht : tB ≤ τ) (h6 : 6 ≤ sB + tB) : False := by
  omega

/-- Lemma NP (ii) with u-shells (second reading, (U2)): a bead region holding both corners has `κ(D) ≤ -1`, so the bead holds
`s(B) + τ(B) ≥ 2 - κ(D) ≥ 3`; each interior path of `D` cuts off a disc needing `2 + k ≥ 3` positive curvature inside it, which a
u-side disc (`≤ τ ≤ 1`) cannot have. -/
theorem u3_corner_disc (k S τ : ℕ) (hk : 1 ≤ k) (hS : S ≤ τ) (hτ : τ ≤ 1) (h : S = 2 + k) : False := by
  omega

/-- Proposition G^{U,O} (σ ≤ 2, τ ≤ 1): a pocket on the `v` side needs `2 + k ≥ 3` v-shells, more than `σ ≤ 2`. -/
theorem sigma_le_two_pocket (k s σ : ℕ) (hk : 1 ≤ k) (hσ : σ ≤ 2) (hs : s ≤ σ) (h : s = 2 + k) : False := by
  omega

/-- R46's Lemma 0 off `u` with one u-shell: `6 ≤ 2 + 1 + τ` is impossible for `τ ≤ 1`. -/
theorem hanging_u_one_ushell (τ : ℕ) (hτ : τ ≤ 1) (h : 6 ≤ 2 + 1 + τ) : False := by
  omega

end ACResearch.Round55.ExactGeq

#print axioms ACResearch.Round55.ExactGeq.one_region_bead_half
#print axioms ACResearch.Round55.ExactGeq.geq_nonshell_on_bead
#print axioms ACResearch.Round55.ExactGeq.geq_shells_minimal
#print axioms ACResearch.Round55.ExactGeq.vertex_wild
#print axioms ACResearch.Round55.ExactGeq.region_two_runs
#print axioms ACResearch.Round55.ExactGeq.wild_corners_shells
#print axioms ACResearch.Round55.ExactGeq.geq_one_region_bead_impossible
#print axioms ACResearch.Round55.ExactGeq.geq_one_region_bead_impossible_five
#print axioms ACResearch.Round55.ExactGeq.np_equality
#print axioms ACResearch.Round55.ExactGeq.np_hanging_equality
#print axioms ACResearch.Round55.ExactGeq.p140_geq
#print axioms ACResearch.Round55.ExactGeq.np_go
#print axioms ACResearch.Round55.ExactGeq.u3_geq_bead
#print axioms ACResearch.Round55.ExactGeq.u3_corner_disc
#print axioms ACResearch.Round55.ExactGeq.sigma_le_two_pocket
#print axioms ACResearch.Round55.ExactGeq.hanging_u_one_ushell
