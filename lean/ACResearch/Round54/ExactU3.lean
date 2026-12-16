import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Round 54, track exact: arithmetic of the second reading of Lemma NF₄ and of the U3SITE tiling filter (research/round-54-exact.md)

Setting (Rounds 45–53): `W` C(7), not P3, `2P₂ < n`; `v` Dehn-reduced; `M` a reduced annular diagram (or a bead of one) for
`(u, v)` with `σ` v-shells.  Curvature `κ(x) = 6 - 2 d(x)`, `κ(D) = 6 - i(D) - 2 e(D)`.  On a U3SITE pair `u` is Dehn-reduced with
a 3-site, and `M` may contain `τ` u-shells (one run on `u`, `i = 3`, `κ = +1`).

* `pocket_forest_count` — the forest count of the fold pocket, re-derived for the second reading from Euler's formula for the
  disc `Z` and the degree sum (inner vertices of degree 3, one edge into `Z` at each spoke junction and each non-switch inner
  vertex of `π`): `|V(G)| = 2 (m + n_I - 1)` and `|V(G)| - |E(G)| = k - 1 - h - n_I`;
* `pocket_components_of_faces` — if every interior region is a bounded face of `G`, `G` has `k - 1 - h` components;
* `interior_on_pi_impossible` — an interior region with an edge on `π` would leave `c(G) ≤ 0` with `|V(G)| > 0` for `k ≤ 3`;
* `u3_budget` — with `τ ≤ 1` u-shells the doubled cost of an explicit choice is at most `2 σ + 2`;
* `u3_two_urun` — a region with two runs on `u` cuts off a disc on the `u` side with `6 = S + 4 - k`, `k ≥ 1`; one u-shell
  (`S ≤ 1`) cannot pay for it;
* `u3_corner`, `u3_corner_u_side` — Lemma NP₄ (ii) with the bead identity `s(B) + τ(B) = 2 + Σ defects`;
* `u3_engine_costs` — the cost enumerations of Round 49's engine (`k ≤ 5` for DL / DR, `i₁ + i₂ ≤ 6` for columns, `k ≤ 6` for B)
  cover every doubled cost `≤ 8 = 2·3 + 2`;
* `hang_v20b_b27` — for the 140-line pair of V20b bwl 27 (`n = 18`, `n - P₃ = 6`, `L = 27`) the σ = 3 tiling filter is not
  applicable to words of length 27: `g_max = 27 - 3·6 = 9` and `2 g_max = n`.

The planar statements are proved in the report only.  No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round54.ExactU3

/-- Forest count of the pocket `Z`: Euler `V - E + F = 1` for the disc `Z` (vertices: `V_in` inner, `m + 1` on `σ_Z` (the `m - 1`
spoke junctions and the two ends of `π`), `k - 1` inner vertices of `π`; edges: `m` runs, `k` π-edges, `E` edges of `G`; faces:
`m + n_I` regions) and the degree sum of `G` give `|V(G)| = 2 (m + n_I - 1)` and `|V(G)| - |E(G)| = k - 1 - h - n_I`. -/
theorem pocket_forest_count (Vin m k E nI h : ℤ)
    (euler : (Vin + (m + 1) + (k - 1)) - (m + k + E) + (m + nI) = 1)
    (degree : 2 * E = 3 * Vin + (m - 1) + (k - 1 - h)) :
    Vin + (m - 1) + (k - 1 - h) = 2 * (m + nI - 1) ∧
    (Vin + (m - 1) + (k - 1 - h)) - E = k - 1 - h - nI := by
  constructor <;> linarith

/-- With `b` bounded faces, a plane graph has `c = V - E + b` components; if the bounded faces are exactly the `n_I` interior
regions, `c = k - 1 - h`. -/
theorem pocket_components_of_faces (VG E nI k h c : ℤ) (hVE : VG - E = k - 1 - h - nI) (hc : c = VG - E + nI) :
    c = k - 1 - h := by
  linarith

/-- An interior region with an edge on `π` is not a bounded face of `G`, so `b ≤ n_I - 1` and `c ≤ k - 2 - n_I` (with `h = 1`);
for `k ≤ 3` and `n_I ≥ 1` this gives `c ≤ 0` although `|V(G)| = 2 (m + n_I - 1) > 0`. -/
theorem interior_on_pi_impossible (VG E nI k b c m : ℤ) (hk : k ≤ 3) (hnI : 1 ≤ nI) (hm : 1 ≤ m)
    (hVE : VG - E = k - 2 - nI) (hb : b ≤ nI - 1) (hc : c = VG - E + b) (hV : VG = 2 * (m + nI - 1))
    (hpos : 0 < VG → 1 ≤ c) : False := by
  have : 0 < VG := by linarith
  have := hpos this
  linarith

/-- Annulus budget with u-shells: the non-shell defect is `σ + τ`; an explicit choice charges at most twice that, so with
`τ ≤ 1` its doubled cost is at most `2 σ + 2`. -/
theorem u3_budget (σ τ D c : ℕ) (hD : D = σ + τ) (hc : c ≤ 2 * D) (hτ : τ ≤ 1) : c ≤ 2 * σ + 2 := by
  omega

/-- A region with two runs on `u` and its pocket on the `u` side: Euler gives `6 = S + 4 - k` (`S` the curvature sum of the
pocket, `k ≥ 1` path edges); the pocket's only positive cells are u-shells, `S ≤ τ ≤ 1`: impossible. -/
theorem u3_two_urun (S k : ℤ) (hS : S ≤ 1) (hk : 1 ≤ k) (h : 6 = S + 4 - k) : False := by
  linarith

/-- Lemma NP₄ (ii) with u-shells: a bead region holding both corners with `i ≥ 1` interior edges in `j ≥ 1` paths forces
`s(B) + τ(B) ≥ i + 2 j`; with `s(B) + τ(B) ≤ 4` (σ = 3, τ ≤ 1, or σ = 4, τ = 0) only `j = 1`, `i ≤ 2` remain. -/
theorem u3_corner (s τ i j : ℕ) (hb : i + 2 * j ≤ s + τ) (h4 : s + τ ≤ 4) (hi : 1 ≤ i) (hj : 1 ≤ j) :
    j = 1 ∧ i ≤ 2 := by
  omega

/-- The disc cut off on the `u` side holds no v-shell; its positive curvature is at most `τ ≤ 1 < 2 + i`. -/
theorem u3_corner_u_side (τ i : ℕ) (hτ : τ ≤ 1) (h : 2 + i ≤ τ) : False := by
  omega

/-- Round 49's engine enumerates DL / DR costs `2 (k - 1)` for `k ≤ 5`, column costs `2 (i₁ + i₂ - 2)` for `i₁ + i₂ ≤ 6`, and
B costs `2 (k - 2)` for `k ≤ 6`: every cost `≤ 8` (the U3SITE budget at σ = 3) is reached within these ranges. -/
theorem u3_engine_costs (k t kb : ℕ) :
    (2 * (k - 1) ≤ 8 → 1 ≤ k → k ≤ 5) ∧ (2 * (t - 2) ≤ 8 → 2 ≤ t → t ≤ 6) ∧ (2 * (kb - 2) ≤ 8 → 2 ≤ kb → kb ≤ 6) := by
  omega

/-- V20b bwl 27, pair `W = xxxxxxyxYYxyXXXXXy` (`n = 18`, `n - P₃ = 6`): at `σ = 3` and `|v| = L = 27`, `g_max = 9` and
`2 g_max = n`, so Theorem G's hypothesis `2 g_max < n` (no one-region bead) fails; for `|v| ≤ 26` it holds. -/
theorem hang_v20b_b27 : (27 - 3 * 6) = 9 ∧ ¬ (2 * (27 - 3 * 6) < 18) ∧ (∀ N : ℕ, N ≤ 26 → 18 ≤ N → 2 * (N - 3 * 6) < 18) := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  intro N h1 h2
  omega

/-- The u-shell bound: distinct u-shells have disjoint u-runs, each a 3-site occurrence; if no two 3-site occurrences are
disjoint, `τ ≤ 1` (pigeonhole on a family of pairwise disjoint occurrences). -/
theorem tau_le_one (τ maxDisjoint : ℕ) (h : τ ≤ maxDisjoint) (hm : maxDisjoint ≤ 1) : τ ≤ 1 := by
  omega

end ACResearch.Round54.ExactU3

#print axioms ACResearch.Round54.ExactU3.pocket_forest_count
#print axioms ACResearch.Round54.ExactU3.pocket_components_of_faces
#print axioms ACResearch.Round54.ExactU3.interior_on_pi_impossible
#print axioms ACResearch.Round54.ExactU3.u3_budget
#print axioms ACResearch.Round54.ExactU3.u3_two_urun
#print axioms ACResearch.Round54.ExactU3.u3_corner
#print axioms ACResearch.Round54.ExactU3.u3_corner_u_side
#print axioms ACResearch.Round54.ExactU3.u3_engine_costs
#print axioms ACResearch.Round54.ExactU3.hang_v20b_b27
#print axioms ACResearch.Round54.ExactU3.tau_le_one
