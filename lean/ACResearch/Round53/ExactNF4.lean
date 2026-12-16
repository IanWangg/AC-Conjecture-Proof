import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 53, track exact: the counting behind Lemma NF₄ and the σ = 4 level-A rules (research/round-53-exact.md §1–2)

Setting (Rounds 45–52): `W` C(7), not P3, `2P₂ < n`; `u` strongly reduced; `v` Dehn-reduced; `M` a reduced annular diagram (or a
bead of one) for `(u, v)` with exactly `σ ≤ 4` v-shells; doubled budget `b = 2σ` (per bead `2 s(B)`); an explicit choice of a
tiling has doubled cost `c`, and `r = b - c` is twice the defect it does not charge.  Curvature `κ(x) = 6 - 2 d(x)`,
`κ(D) = 6 - i(D) - 2 e(D)`.

The planar part of Lemma NF₄ (report §1.2: the pocket on the side of the band away from `u` has its closure disjoint from `u`,
so the open case of Round 52 §3.4 — a fold pocket whose path meets `u` at a vertex of degree 4 — does not occur) is a statement
about arcs in an annulus and is proved in the report only.  This file checks the arithmetic used there and in §2:

* `upgrade_count`, `upgrade_rule_b6`, `upgrade_rule_b8` — Lemma V / Lemma A at doubled budget `b`: each vertex of `Γ` that a
  tiling does not charge but that becomes an attachment point costs `≥ 4`, so at most `(b - c) / 4` of them; at `b = 6` this is
  Round 50's rule (one upgrade, none next to a wild junction), at `b = 8` up to two upgrades, or one next to a wild junction;
* `wild_corner_sigma4`, `wild_corner_charge` — at `σ ≤ 4` a wild corner has bead-degree `d = 3`, and its charge 6 is exactly
  `2 s(B) - 2 (i_q - 1) - 2 D` (Lemma BB stays exact);
* `nf4_pocket_k` — the fold pocket at `σ ≤ 4`: `k = s_Z - D_Z ≤ 4`, `D_Z ≤ 4 - k`;
* `nf4_k_four_end_gap` — `k = 4` with two single-edge trees: one of the two end gaps holds one `π`-edge, so its region has `i = 2`;
* `nf4_k_four_trees` — `k = 4`: the forest has two components and, if both trees are single edges, exactly `m = 3` regions;
* `nf4_wild_on_sigmaZ` — a wild junction on `σ_Z` (or at an end of `π`) costs `≥ 3` inside `Z` (vertex `≥ 2`, interior region
  `≥ 1`), more than `D_Z ≤ 2`;
* `u_vertex_tight` — Round 52's defect count for a vertex of `π` on `u` is tight at `σ = 4` (total `≥ 4 = σ`): the reason why the
  count alone did not close the case, and why the topological argument is used instead.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round53.ExactNF4

/-- Each upgraded vertex costs at least 4 (doubled), so `j` upgrades with cost `c` fit the budget `b` only if `j ≤ (b - c) / 4`. -/
theorem upgrade_count (b c j : ℕ) (h : c + 4 * j ≤ b) : j ≤ (b - c) / 4 := by
  omega

/-- At `b = 6` (σ = 3): at most one upgrade, and none if a wild junction (cost 4) is charged — Round 50's rule. -/
theorem upgrade_rule_b6 (c j : ℕ) (h : c + 4 * j ≤ 6) : j ≤ 1 ∧ (4 ≤ c → j = 0) := by
  omega

/-- At `b = 8` (σ = 4): at most two upgrades; two only at cost 0; one next to a wild junction (`c ≥ 4`) is possible. -/
theorem upgrade_rule_b8 (c j : ℕ) (h : c + 4 * j ≤ 8) : j ≤ 2 ∧ (j = 2 → c = 0) ∧ (4 ≤ c → j ≤ 1) := by
  omega

/-- Wild corner identity `s(B) = 2d - 4 + i_q + D` (Round 51) at `s(B) ≤ 4`: the bead-degree is exactly 3. -/
theorem wild_corner_sigma4 (s d iq D : ℤ) (hd : 3 ≤ d) (hiq : 1 ≤ iq) (hD : 0 ≤ D) (hid : s = 2 * d - 4 + iq + D)
    (hs : s ≤ 4) : d = 3 := by
  omega

/-- The doubled charge 6 of a wild corner (`d = 3`) is exactly what the identity leaves after the other corner and the rest. -/
theorem wild_corner_charge (s iq D : ℤ) (hid : s = 2 * 3 - 4 + iq + D) : 2 * s = 6 + 2 * (iq - 1) + 2 * D := by
  omega

/-- The fold pocket: `Σ_Z κ_M = k` (pocket identity with `F = 3`) and `Σ_Z κ_M = s_Z - D_Z` with `s_Z ≤ 4`. -/
theorem nf4_pocket_k (k s D : ℤ) (hk : 2 ≤ k) (hs : s ≤ 4) (hD : 0 ≤ D) (h : s - D = k) : k ≤ 4 ∧ D ≤ 4 - k ∧ D ≤ 2 := by
  omega

/-- `k = 4`, two single-edge trees: `π` is cut by the two `π`-leaves into segments of `a`, `b`, `c` edges (`a + b + c = 4`, all
`≥ 1`, the switch inside one of them); the two end gaps have `i = 1 + a` and `i = 1 + c`, and one of them is 2. -/
theorem nf4_k_four_end_gap (a b c : ℕ) (h : a + b + c = 4) (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) :
    1 + a = 2 ∨ 1 + c = 2 := by
  omega

/-- `k = 4`: the forest count `c(G) = k - 1 - h` with `h = 1` switch gives two components; the leaves are the `m - 1` spokes and
the `k - 2 = 2` π-leaves; two single-edge trees have four leaves, so `m = 3`. -/
theorem nf4_k_four_trees (k h m : ℕ) (hk : k = 4) (hh : h = 1) (hleaves : (m - 1) + (k - 2) = 4) (hm : 1 ≤ m) :
    k - 1 - h = 2 ∧ m = 3 := by
  omega

/-- A wild junction on `σ_Z` or at an end of `π`: its vertex has defect `≥ 2` and the region of `Z` in its inward wedge is
interior (no v-pinch, and `Z` does not meet `u`), defect `≥ 1`; with `D_Z ≤ 2` this is impossible. -/
theorem nf4_wild_on_sigmaZ (dq dP D : ℤ) (hq : 2 ≤ dq) (hP : 1 ≤ dP) (hD : dq + dP ≤ D) (hD2 : D ≤ 2) : False := by
  omega

/-- Round 52's count for a vertex `w` of `π` on `u` (`d(w) = 4`, far-side region with `e = 2`, `i ≥ 4`): the total defect is at
least `2 + 2 = 4`, which excludes it for `σ ≤ 3` but not for `σ = 4`. -/
theorem u_vertex_tight (dw i e : ℤ) (hdw : dw = 4) (hi : 4 ≤ i) (he : e = 2) :
    (2 * dw - 6) + (i + 2 * e - 6) ≥ 4 := by
  omega

end ACResearch.Round53.ExactNF4

#print axioms ACResearch.Round53.ExactNF4.upgrade_count
#print axioms ACResearch.Round53.ExactNF4.upgrade_rule_b6
#print axioms ACResearch.Round53.ExactNF4.upgrade_rule_b8
#print axioms ACResearch.Round53.ExactNF4.wild_corner_sigma4
#print axioms ACResearch.Round53.ExactNF4.wild_corner_charge
#print axioms ACResearch.Round53.ExactNF4.nf4_pocket_k
#print axioms ACResearch.Round53.ExactNF4.nf4_k_four_end_gap
#print axioms ACResearch.Round53.ExactNF4.nf4_k_four_trees
#print axioms ACResearch.Round53.ExactNF4.nf4_wild_on_sigmaZ
#print axioms ACResearch.Round53.ExactNF4.u_vertex_tight
