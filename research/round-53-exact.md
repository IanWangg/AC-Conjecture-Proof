# Round 53 — track `exact`: Lemma NF₄ (R52's open case removed by a topological lemma), the σ = 4 level-A rules and Lemma 1L′ at σ = 4 (positive controls; 195 of 206 T₄ survivors dead), the first certified σ_max = 4 lines (90 pairs), E562 bwl 34 λ₃ = 4 through T₃, and U3SITE through Theorem S′

**No disproof is claimed.** Everything below is about *exactness* of closure lines (whether every Dehn-reduced partner v of u with
|v| ≤ L lies in u's closure component): a certified pair removes a possible escape route, it never eliminates a candidate. No
Dehn-reduced partner outside the families was found.

Notation as in Rounds 47–52 (R52 §0): W C(7) with P₆ < n, not P3, 2P₂ < n (P_k = longest product of k pieces); u strongly
reduced (no 3-site) except on U3SITE pairs; v a Dehn-reduced partner, |v| ≤ L; M a reduced annular diagram (outer label v, inner
label u) with σ v-shells; κ(D) = 6 − i(D) − 2e(D), κ(x) = 6 − 2d(x), boundary runs counted as single edges, Σκ = 6χ. Tiles,
junctions, explicit choices X, the doubled cost c(X), the doubled budget b = 2σ (per bead 2 s(B)) and r = b − c(X) are those of
R49 Theorem G and R50–R52.

## 0. Results

| # | result | label |
|---|---|---|
| 1 | **Lemma T** (§1.1): the pocket cut off by a band (or by one region) from v to v, on the side away from u, has closure disjoint from u (resp. from α_B in a bead). So R52's open case of Lemma NF at σ = 4 (a fold pocket whose path π meets u at a degree-4 vertex) does not occur, and R52's step (2) needs no defect count at any σ | **proved** (planar topology; on paper) |
| 2 | **Lemma NF₄** (§1.2): no folds at σ = 4 for explicit choices with r ≤ 2; Lemma 1L′ and Lemma S0 hold at σ = 4 with no escape (R52 §3.4's sketch written out: k ≤ 4, cases k = 2, 3, 4) | **proved** on paper; arithmetic **Lean** `Round53.ExactNF4` (10 theorems) + `Round52.ExactFold` |
| 3 | Level-A rules at budget 8 (§2.1): the only change is the upgrade count ⌊(b − c)/4⌋ (two upgrades at c = 0, one next to a wild junction); hanging-disc condition dropped (NP₄); wild corners d = 3, charge exact | **proved**; **Lean** `upgrade_*`, `wild_corner_*` |
| 4 | σ = 4 Lemma 1L′ program (`round53_exact_nf4.py`): controls 16 OPEN / 2 NA as R52; **positive controls at σ = 4** (2-fold covers of genuine σ = 2 partners): 7/7 applicable covers OPEN; σ = 3 regression 44/44 | **computed** |
| 5 | σ = 4 program on R52's 206 T₄-kept words of the 32 S4-OPEN pairs (§2.3): **195 DEAD, 0 OPEN**, 11 TIMEOUT; **σ = 4 part closed for 25 of 32 pairs (174 lines)** | **computed** (validity: rows 2–3) |
| 6 | **First σ_max = 4 lines certified exact** (§4): weak C3 now runs from the known DR₂^full (side-file engine); then T₃ and Lemma 1L′ (σ = 3); σ = 4 by R52's T₄. **90 distinct pairs CERT-S4MAX: V22 bwl 24 (L = 28) 69 pairs / 72 lines, V20b bwl 26 (L = 26) 21 / 357, V20b bwl 25 21 / 118** (σ ≤ 2 EXACT1; σ = 3 every weak C3 candidate T₃-DROP or Lemma-1L′-DEAD; σ = 4 S4-NONE); certificate file | **computed** + second implementation of C3/T₃ (R49 `tile cand`, 4 pairs) |
| 7 | E562 bwl 34 (§3): λ₃ = 7 **148 of 185 pairs exact** (R52: 136); λ₃ = 4 (new): weak C3 + T₃ complete, **287 of 963 pairs exact** (54 EXACT1, 223 CERT-T3, 10 CERT-A); in total 1,773 of 2,488 pairs (3,817 of 5,705 lines); 2,989 T₃-tileable words still to run; nothing OPEN | **computed** |
| 8 | U3SITE (§5): Theorem S′ uses strong reducedness of u only through R47's (F2) ("a u-region with one edge has i ≥ 4"); hence DR₂^full with the 3-site stop removed covers all σ ≤ 2 partners without a u-shell. On the 70 U3SITE pairs of V20b bwl 27: **DR₂^full = {u} on all 70**. T₃ does use 3-sites at the word level (needs relaxation) | **proved** (by reading) + **computed** |
| 9 | No Dehn-reduced partner outside u's closure component was found anywhere; no disproof | — |


## 1. Lemma NF at σ = 4

### 1.1 The open case of Round 52 does not occur: the pocket side never meets u

Round 52 (§1.3, "simple paths", step (2)) showed by a defect count that the inner vertices of the path π of a pocket are not on
u, and (§3.4) found this count tight at σ = 4: a fold pocket whose path π meets u at a vertex w of degree 4, the far-side region
then being a column with e = 2, i = 4, gives total defect exactly 4 = σ. This configuration needs no argument, because the pocket
never meets u at all:

**Lemma T (topology of the pocket).** Let γ ⊂ M be an arc whose two ends lie in the interiors of v-edges and whose interior lies in
the open cells int X ∪ int ε ∪ int Y (resp. int P, int D) of a band (X ∪ ε ∪ Y in Lemma NF (ii); the region P from its run to the
pinch point in NF (i); the region D between its two runs in NP / NP₄ (i)). (a) Non-singular annulus (u ∩ v = ∅): M ∖ γ has two
components, an annulus A ⊇ u and a disc Δ, and cl(Δ) ∩ u = ∅. (b) Bead B (boundary α_B β_B⁻¹, corners p, q): B ∖ γ has two
components, one containing α_B; the other, Δ_B, satisfies cl(Δ_B) ∩ α_B = ∅. Hence the pocket Z (the cells of M in Δ, resp. Δ_B)
has no vertex on u (on α_B), and in particular no vertex of its boundary path π lies on u.

*Proof.* (a) γ is a properly embedded arc with both ends on the boundary circle v, so M ∖ γ has exactly two components, and the
one not containing the other boundary circle u is a disc; u is connected and disjoint from γ (γ meets ∂M only at its two ends,
which lie on v, and u ∩ v = ∅), so u lies in A. cl(Δ) = Δ ∪ γ, and Δ ∩ u ⊂ Δ ∩ A = ∅, γ ∩ u = ∅, so cl(Δ) ∩ u = ∅. Every
cell of Z, and every edge of π (an edge of ∂X ∪ ∂Y ∪ ∂Z on the Δ-side of γ), lies in cl(Δ). (b) The same in the disc B: γ joins two interior points of the arc β_B (they lie
in the interiors of v-edges of the two runs), so the β-interval I between them contains neither corner; B ∖ γ has two components,
the one bounded by γ ∪ I is Δ_B, the other contains α_B ∖ {p, q} and p, q. cl(Δ_B) = Δ_B ∪ γ is disjoint from α_B. ∎

So R52's step (2) ("inner vertices of π are not on u, resp. α_B") holds at every σ, by Lemma T and without any defect count; the
pocket side is by definition the side away from u (R52 §1.3: "cuts off a disc Z on the side away from u"), which is Δ. In the
configuration that R52 §3.4 left open (π through a vertex w ∈ u of degree 4) the disc containing w would be the component A that
contains u, not the pocket; the configuration is therefore not a fold pocket at all. (R52's defect count for (2) is correct at
σ ≤ 3; it is simply not needed, and at σ = 4 it does not suffice: Lean `u_vertex_tight`.)

### 1.2 Lemma NF₄

**Lemma NF₄.** Let σ(M) ≤ 4 and let X be an explicit choice with r ≤ 2 (annulus or bead, 2 g_max < n). Then (i) no v-tile
touches v at a vertex outside its run; (ii) no edge ε has v-tiles on both sides unless ε is the spoke of a degree-3 junction;
hence (iii) no arc of a sector path has a v-tile below it (no fold), and Lemma 1L′ (r = 0) and Lemma S0 (r = 2, t = 0) hold at
σ = 4 with no escape.

*Proof.* (i) is Lemma NP₄ (i) (R52 §3.1). (ii) follows R52 §1.3 verbatim with NP₄ (i) in place of NP (i) and Lemma T in place of
the defect count of step (2): the ends of ε are inner vertices (an end on v is a v-pinch); X = Y is excluded (an inessential loop
bounds a disc of inner cells with Σκ = 4 + k > 0; an essential one gives a fold pocket as below); X, Y adjacent on v at a junction
j with the pocket on j's side is excluded as in R52 (σ is not used there). The paths π are simple, their inner vertices are inner
vertices of M (not on v by (i), not on u by Lemma T), X and Y pass once through each (the convention of R47–R52, as at σ ≤ 3). So
the fold pocket Z (σ_Z ⊂ v between the runs of Y and X, π from Y's run along ∂Y to the end z of ε, then along ∂X to X's run, k
edges) has exactly F = 3 far-side edges and the pocket identity gives Σ_Z κ_M = k; with Σ_Z κ_M = s_Z − D_Z (s_Z ≤ σ ≤ 4 shells
in Z, D_Z ≥ 0 the defect of the other cells of Z) and k ≥ 2 (z ∉ v): **2 ≤ k ≤ 4, D_Z ≤ 4 − k ≤ 2** (Lean `nf4_pocket_k`). In a
bead, s_Z ≤ s(B) ≤ 4 and the same bounds hold.

*Degrees.* Inner vertices of M are not charged by X, so at r ≤ 2 they have degree 3; this covers the inner vertices of Z and of π
(z included). A junction q of degree ≥ 4 on σ_Z or at an end of π has a region P of Z in an angle between two interior edges at q;
P touches v at q outside any run of P, so by (i) P has no v-run, and P does not meet u (Lemma T), so P is interior: defect ≥ 2
(q) + 1 (P) = 3 > D_Z (Lean R52 `nf4_no_wild`, R53 `nf4_wild_on_sigmaZ`). So every vertex of Z has degree 3, every junction on σ_Z is a
degree-3 junction with one spoke into Z, the ends of π and z have no edge into Z, every other inner vertex of π has one (h = 1
switch). Every region of Z with a run on σ_Z has exactly one run (NP₄ (i)); the others are interior (κ ≤ −1).

*Forest count* (R52 §1.2): with m regions along σ_Z and n_I interior regions, the graph G of edges inside Z has
|V(G)| = 2(m + n_I − 1) and V(G) − E(G) = k − 1 − h − n_I; an interior region cannot have an edge on π (if it had, G would have
c(G) = k − 2 − n_I + b(G) components with b(G) < n_I, which gives c(G) ≤ 0 for k ≤ 3 while V(G) > 0 — for k = 2, 3; for k = 4,
n_I = 0), so the interior regions are exactly the bounded faces of G and **c(G) = k − 2** components.
- k = 2: c(G) = 0, so V(G) = 0, m = 1, n_I = 0: Z is one region with i = 2, a 2-site of v. Impossible (2P₂ < n, v Dehn-reduced).
- k = 3, D_Z ≤ 1: n_I ≤ 1. n_I = 0: G is one tree whose leaves are the m − 1 spokes and one π-leaf y; R52's cherry argument (m = 2:
  a gap with i = 2; m = 3: the star's middle gap; m ≥ 4: two disjoint cherries, one avoids y) gives a region with i = 2 (checked
  by brute force on 2,077,770 configurations in R52). n_I = 1: the interior region R_I has i = 7 (defect 1), everything else is
  flat, s_Z = 4; G is connected and unicyclic, with 7 disjoint subtrees hanging off the 7-cycle (an edge into R_I or two joined
  subtrees would give another bounded face). A subtree with ≥ 2 leaves not containing y has a cherry of two consecutive spokes (a
  gap with i = 2). Otherwise the six subtrees without y are single edges at six consecutive cycle vertices, and the five gaps between
  them have i = 1 + 1 + 1 = 3 and no π-edge: five shells in Z, more than s_Z = 4 (Lean R52 `nf4_unicyclic`).
- k = 4, D_Z = 0: n_I = 0, G is a forest with two trees A, B; their leaves are the m − 1 spokes and the two π-leaves (k − 1 = 3 inner
  vertices of π, one of them z). The region separating A from B has two boundary segments on ∂Z and only one v-run, so one segment
  lies in π and A, B hold one π-leaf each, at the ends of their blocks. A tree with ≥ 3 leaves has a cherry or a star gap between two
  spokes (i = 2; two disjoint cherries cannot both contain the π-leaf or the wrap-around pair). If both trees are single edges,
  m = 3 (Lean `nf4_k_four_trees`), π is cut by the two π-leaves into segments of a, b, c ≥ 1 edges (a + b + c = 4, the switch in
  one of them), and the two end regions have i = 1 + a and i = 1 + c, one of which is 2 (Lean `nf4_k_four_end_gap`).
Every case gives a region of Z with one v-run and i ≤ 2, a 2-site of v: impossible. (iii) as in R52: a fold is an arc edge whose
lower side is a v-tile, which (ii) excludes; the program consults folds only at r < 4. ∎

**Status:** proved on paper (this author; R52's sketch of §3.4 written out and its open case removed by Lemma T); arithmetic in Lean
(`Round53.ExactNF4`, `Round52.ExactFold` `nf4_*`); the planar steps are not machine-checked; the convention on region boundaries is
assumed as in R47–R52. Not yet read by a second person.

### 1.3 Side remark: Lemma T also simplifies Lemma NF (σ ≤ 3) and NP₄

R52's step (2) is used in Lemma NF (σ ≤ 3), in Lemma NP₄ (i) ("π ⊂ ∂D avoids u as in §1.3 (2)") and in the v-pinch case. In all
three the disc is cut off by an arc γ through the open cells of one region or a band, from v to v, on the side away from u, so
Lemma T applies verbatim; the defect counts R52 gave there become unnecessary (they were correct at σ ≤ 3).

## 2. The level-A rules at σ = 4 (budget 8) and the escape-free Lemma 1L′ program at σ = 4

### 2.1 What changes between budget 6 and budget 8

The one-layer program of R51/R52 (`round51_exact_onelayer.py`, with the fold matcher off in `round52_exact_nofold.py`) uses the
level-A lemmas of R50 (Lemma V, Lemma A, Col, corner Col, the bead lemmas). Re-reading them at σ = 4 (doubled budget b = 8, per
bead 2 s(B) ≤ 8), item by item:

* **Tile list and junction costs** (Theorem G): unchanged; by Lemma NP₄ (R52 §3.1) no P / DL* / DR* tile and no hanging disc occur at
  σ = 4 under 2 g_max < n either, so the tile list is the σ ≤ 3 one. The applicability condition n − 2m > g_max of R49's model
  (hanging discs) is dropped by NP₄ (iii); only 2 g_max < n (no one-region bead) remains (`applicable_np4`). *proved (R52 NP₄).*
* **Col / corner Col, Lemma A** (arcs of Γ between consecutive attachment points are relator subwords, read from the two adjacent
  regions): σ-independent statements about one region. *proved (R50), unchanged.*
* **Lemma V and the upgrade rule.** A vertex of Γ that the tiling does not make an attachment point — the lower end w_k of the spoke
  of a degree-3 junction, the vertex q_k of a wild junction (marked 'N' in R50's code) — becomes one only if its degree exceeds the
  degree the tiling charged, and every extra edge costs 2 (doubled 4) in the curvature count. So an explicit choice of doubled cost
  c admits **at most ⌊(b − c)/4⌋ upgraded vertices** (Lean `upgrade_count`). At b = 6 this is exactly R50's rule "one upgrade, only
  if c ≤ 2, i.e. no wild junction" (`upgrade_rule_b6`); at b = 8 it allows two upgrades at c = 0, one upgrade at c ≤ 4 — in
  particular one next to a wild junction (q_k of degree 5, or a second degree-4 vertex: Lemma V at σ = 4) — and none at c ≥ 5
  (`upgrade_rule_b8`). R50's code allowed one upgrade with no wild junction; this is the only change of the arc lemma. *proved.*
* **Bead lemmas.** Per-bead budget 2 s(B); Lemma BB (wild corners): at σ ≤ 4 a wild corner has bead-degree d = 3 (d ≥ 4 needs
  s(B) ≥ 2d − 4 + i_q ≥ 5), and its charge 6 is exact (`wild_corner_sigma4`, `wild_corner_charge`). *proved.*
* **Ring lemma I** (R50) is a statement about the σ = 3 shape SSS and is never applied at σ = 4. **Lemma 1L′ (r = 0)** and
  **Lemma S0 (r = 2, t = 0)** use only the edge counts of the explicit choice and Lemma NF; with Lemma NF₄ (§1.2) they hold at
  σ = 4 with no fold escape. *proved (R51/R52 arguments, σ-independent given NF₄).*

So the σ = 4 program is the σ ≤ 3 program with (1) `applicable_np4` and (2) the upgrade count ⌊(b − c)/4⌋ in place of R50's single
upgrade. `experiments/round53_exact_nf4.py` implements exactly this (`arcs_ok_k`, `run_unit_k`); everything else is imported from
R51/R52 unchanged.

### 2.2 Controls (computed; `python3 experiments/round53_exact_nf4.py controls|cover|regress FILE`)

| check | expected | result |
|---|---|---|
| R46's 18 genuine σ = 2 partners, at σ = 2 (`controls`) | = R52 (16 OPEN, 2 NA) | 16 OPEN, 2 NA |
| **positive controls at σ = 4** (`cover`): for each of the 18 genuine σ = 2 partners (u, v), the 2-fold cyclic cover of its annular diagram is a reduced annular diagram for (u², v²) with exactly 4 v-shells; the σ = 4 check runs on (W, u², v²) | every applicable cover OPEN | 7 applicable, **7/7 OPEN** (6 by a full-budget Lemma 1L′ sector choice, 1 closed-ok); 11 NA (2 g_max ≥ n) |
| σ = 3 regression on R52's 44 escape-dependent candidates (`regress`): new run_unit vs R52's | identical verdicts (b = 6: same upgrade rule) | 44/44 agree (all DEAD) |

The cover controls are the first positive controls of the one-layer program at σ = 4: a program that wrongly killed genuine σ = 4
diagrams would have to kill some applicable cover. (Covers of σ = 2 partners are a special family: every one of their choices is
4-periodic. Controls that exercise the new two-upgrade rule do not exist among them; the rule is proved, not tested.)

### 2.3 Lemma 1L′ at σ = 4 on R52's T₄ survivors (computed)

R52's rigorous T₄ left 209 T₄-kept words in 33 S4-OPEN pair entries (197 lines; 32 distinct pairs, 206 distinct words — one pair
occurs in both E562 files). `round53_exact_nf4.py test s4/open4.txt 4 20` (σ = 4 program of §2.1, 20 s per word, pairs with fewest
words first, one 15-minute run): **195 DEAD, 0 OPEN, 0 NA, 11 TIMEOUT** (words of length 31–34, all in E562 bwl 34 pairs). Most
deaths are at the arc lemma (level A) with the budget-8 upgrade rule; a few at the cost level. Per pair: **the σ = 4 part of 25
of the 32 S4-OPEN pairs is now closed** (every T₄-kept word dead; 174 lines, including V20b bwl 27's pair W = xxxxxxyxYYxyXXXXXy,
u = xxyxxyxxyxYxy with 140 lines), 7 E562 bwl 34 pairs (22 lines) keep 1–3 TIMEOUT words each. *computed* (per-word lines in
`results/round53_exact_s4.txt.gz`); validity rests on Lemma NF₄ (§1.2, *proved on paper*) and the budget-8 rules (§2.1, *proved*),
with the positive controls of §2.2. These pairs are not yet certified: their σ = 3 parts are open (§8).

## 3. E562 bwl 34 (L = 34, σ_max = 3)

Pipeline as in R51/R52: DR₂^full + weak C3 (`round48_exact_dr3 --full certify3`) → T₃ (`round49_exact_tile test`, tallied by
`round49_exact_tally.py`) → escape-free Lemma 1L′ / S0 program at σ = 3 (R52's `round52_exact_nofold.py`, here run through
`round53_exact_nf4.py test FILE 3 30`, which installs R52's code unchanged and adds a per-candidate time limit of 30 s; a candidate
over the limit gets TIMEOUT = no verdict) → per-pair verdict (`round51_exact_pipetally.py`; NF-* read as OL-*).

**λ₃ = 7** (185 pairs / 443 lines; R52: 136 pairs / 297 lines exact, 49 pairs not reached, 666 T₃-tileable candidates of those
pairs not yet run). This round: 109 of the 666 candidates run (one 12-minute segment), **all DEAD**
(level A or Lemma 1L′; no OPEN, no TIMEOUT). Tally with R52's verdicts: **148 of 185 pairs (338 of 443 lines) exact** (EXACT1 5,
CERT-T3 41, CERT-A 99, CERT-1L 3); 37 pairs (105 lines) still have candidates that were not run (557 candidates). *computed*
(`round53_exact_runs.sh e562` segments `lam7`, tally `e562tally`).

**λ₃ = 4** (963 pairs / 2,598 lines; not reached in R52). The DR₂^full step was done in R51 (`--noc3` build, 40 min); this round
the weak C3 step was run *on its own* from R51's DR₂ output, with a side-file option of the engine (`round53_exact_c3side.py`:
`certify3 --dr2side FILE` reads DR₂^full(u; L) from FILE instead of recomputing it; everything else is R48's code; 35 s for all 963
pairs; the side file carries R51's DR₂^full words — none besides u on EXACT1 pairs, the further words on R51's 8 MULTI pairs;
sanity check: on the first pair the output equals R51's certify3 line). Result: **54 EXACT1 (95 lines), 909 CAND3 (2,503 lines),
80,083 weak C3 candidates**. T₃ on all 80,083 (one 18-minute run): **77,641 DROP, 2,442 KEEP**; per pair: **223 CERT-T3 (712
lines)**. Lemma 1L′ at σ = 3 on the 2,442 T₃-tileable words (queue sorted by pair size, λ₃ = 4 first): 11 run, **10 DEAD**
(all at level A; these close **10 more pairs, CERT-A, 10 lines**), 1 TIMEOUT at 30 s (W = xxxxxxxyXyyyXYxYYYxYXXXXXyXXXXyyy,
u = xxxxYXXXY, v = (XXXXyyyxxy)³XXXy; no verdict). MULTI pairs: R51's mincap runs join all 8 (NON-EXACT 0). Tally:
**287 of 963 pairs (817 of 2,598 lines) exact at λ₃ = 4** (EXACT1 54 / 95, CERT-T3 223 / 712, CERT-A 10 / 10); 675 pairs (1,780
lines) have T₃-tileable candidates not yet run (2,431 words), 1 pair has the TIMEOUT candidate. *computed* (`e562` segments `c3lam4`,
`t3lam4`, `s3`; tally `e562tally`). No candidate is OPEN, no Dehn-reduced partner outside a closure component was found.

**E562 bwl 34 in total** (λ₃ = 1, 4, 7; 2,488 pairs / 5,705 lines, 2 of them U3SITE at λ₃ = 1): λ₃ = 1 1,338 pairs exact (R52),
λ₃ = 7 148, λ₃ = 4 287: **1,773 pairs (3,817 lines) exact**; open work: 2,989 T₃-tileable candidates without a verdict (2,988 not
run, 1 TIMEOUT) in 713 pairs, for the σ = 3 Lemma 1L′ program (at ≈ 4 s per candidate, about 3.5 hours in segments).

## 4. The σ = 3 part of σ_max = 4 lines, and the first certified σ_max = 4 lines

R52 decided the σ = 4 part of the seven σ_max = 4 closure files (rigorous T₄: S4-NONE on 258 pairs / 1,224 lines, counting the
two E562 files separately); the σ = 3 part was blocked
because the weak C3 generator (R48's `certify3`, which also recomputes DR₂^full at the full L) did not finish at λ₃ ≥ 7 (R49).
**Generator that finishes.** DR₂^full of these pairs is already known (R49/R50 runs, `results/round50_exact_dr2.txt`,
`round49_exact_q3*.txt`, `round49_exact_sigma4_b27.txt`); with the side-file option of §3 the engine skips the DR₂ step and runs
only the weak C3 enumeration (`certify3 --full --maxsig 4 --dr2side SIDE`, plus `--steps N` to bound one pair). Run times:
E562 bwl 32 (L = 32, λ₃ = 8) 7.5 min for 13 pairs (232,298 candidates); V20b bwl 25 and bwl 26 (L = 26, λ₃ = 8) 2.6 and 2.9 min
(123,751 candidates each; the two files have the same pairs at the same L); V22 bwl 24 (L = 28, λ₃ = 7) 4 min for 123 pairs at
5·10⁶ steps per pair (four pairs at 2·10⁷): 98 CAND3 pairs, all S4-NONE and DR₂-EXACT1 (286,311 candidates), 12 SKIP-BUDGET
(step budget), 8 NO-DR2 (R49's DR₂ step had hit its step budget on these), 9 U3SITE. *computed* (`round53_exact_runs.sh s4c3`).

Then T₃ (σ = 3 tiling filter) on the candidates, and R52's escape-free Lemma 1L′ / S0 program at σ = 3 on the T₃-tileable ones,
exactly as for σ_max = 3 lines; the σ = 4 part is R52's T₄ (S4-NONE), or Lemma 1L′ at σ = 4 (§2) on R52's T₄-kept words.
A pair is **certified exact at σ_max = 4** (`round53_exact_s4cert.py`, status CERT-S4MAX) when DR₂^full(u; L) = {u} (σ ≤ 2,
Theorem S′), every weak C3 candidate is T₃-DROP or Lemma-1L′-DEAD (σ = 3), and R52's T₄ left nothing (or Lemma 1L′ at σ = 4
kills what it left) (σ = 4); σ ≥ 5 does not occur at this L (σ ≤ ⌊L/(n − P₃)⌋ = 4).

**Result at V22 bwl 24 (W of length 18–24, L = 28, σ_max = 4, λ₃ = 7).** T₃ on the 98 CAND3 pairs, smallest first (one 15-minute
segment, 145,070 of 286,311 candidates; 79 pairs complete): **144,318 DROP, 752 KEEP**. Lemma 1L′ at σ = 3 on the KEEP words,
pairs with fewest KEEP words first (a 12-minute segment and 36 more words): **486 run, 485 DEAD** (level A or Lemma 1L′; none
OPEN), 1 TIMEOUT at 60 s (W = xxxxyXXXYxYXXXXYxyxYxyyy, u = xyyyyxY, v = XYXYYXyXYXYYXyXYXYxYxyXYYXy: no verdict). Per pair
(`round53_exact_s4cert.py`):

| V22 bwl 24, σ_max = 4 (127 pairs / 131 lines) | pairs | lines |
|---|---|---|
| **CERT-S4MAX: σ ≤ 2 EXACT1, σ = 3 all candidates DROP/DEAD, σ = 4 S4-NONE** | **69** | **72** |
| open: candidates not yet T₃-tested (19 pairs, 141,241 candidates); T₃-tileable words not yet run (10 pairs, 264 words; 1 TIMEOUT) | 29 | 29 |
| C3 SKIP-BUDGET (step budget of the weak C3 run) | 12 | 12 |
| NO-DR2 (R49's DR₂ step over budget) / U3SITE | 8 / 9 | 9 / 9 |

These are **the first σ_max = 4 closure lines certified exact**: for each of the 69 pairs every Dehn-reduced partner v with
|v| ≤ 28 lies in u's closure component. *computed*; certificate `certificates/round53_exact_s4max.txt.gz` (per pair: the T4R line,
the certify3 line with all its weak C3 candidates, and one verdict line per candidate; 111 pair records — V22 69, V20b 21 in each
of its two files — with 343,572 verdict lines: 342,046 T₃ DROP, 1,526 Lemma-1L′ DEAD).
Labels of the parts: σ ≤ 2 — Theorem S′ (*proved*, R45–R47) + DR₂^full enumeration (*computed*, R49 `round49_exact_q3.txt`);
σ = 3 — weak C3 (*proved* reduction, R48) + T₃ (*proved* Theorem G, R49; *computed*) + Lemma 1L′ / level A (*proved*, R50–R52;
*computed*); σ = 4 — Lemma NP₄ + Theorem G at σ = 4 (*proved*, R52) + rigorous T₄ (*computed*, R52, C++ and Python agree).

*Second checks* (`round53_exact_runs.sh pycheck`): R49's `tile cand` — separate code (the CandGen generator of
`round49_exact_tile.cpp`, which enumerates the weak C3 candidates itself and tests each with T₃) — on four certified pairs
reproduces the candidate count and the T₃-kept set exactly: W = xxxxxxyXXXXYxyyyxyXy 295 / 2, xxxxxxyXYxyxYYxxxxxxyy 305 / 0,
xxxxxxyXXXXYxYXYYYXy 324 / 2 (the same two words, both Lemma-1L′ DEAD), xxxxxxxxyXXXXyXYYxYXY 507 / 0. Its node count equals the
certify3 step count on the first pair, so it follows the same enumeration scheme: this checks the code, not the design of the weak
C3 reduction (which is R48's proved lemma). The T₃ verdicts are R49's C++ program, which R49 checked against its Python model; a
Python re-run of all 343,572 candidate verdicts (≈ 0.3–1 s each) was not done this round. *computed*.

**Result at V20b bwl 26 and bwl 25 (L = 26, σ_max = 4, λ₃ = 8; the two files share their 22 S4-NONE / DR₂-EXACT1 CAND3 pairs and
the candidate sets).** T₃ on all 123,751 candidates (two runs, 76 s + 6.3 min): **122,807 DROP, 944 KEEP**. Lemma 1L′ at σ = 3,
pairs with fewest KEEP words first (2.5 min + an 8-minute box): **886 of the 944 run, all DEAD** (no OPEN, no TIMEOUT); the 58
words not reached belong to one pair (410 KEEP words). Per pair: **21 of the 22 pairs CERT-S4MAX — V20b bwl 26: 21 pairs /
357 lines (among them W = xxxxxxyXXXXyxYxYYXY, u = xyxYxYxYxY with 125 lines); V20b bwl 25: the same 21 pairs / 118 lines**.
Not certified: that one pair, 6 U3SITE pairs, and 4 (bwl 26) / 3 (bwl 25) pairs whose DR₂ step had hit its step budget in R50
(NO-DR2). *computed*; certificate in the same file.

**Total, first σ_max = 4 certification: 90 distinct pairs — V22 bwl 24 69 pairs / 72 lines, V20b bwl 26 21 / 357, V20b bwl 25
21 / 118 (547 closure lines, counted per file).** E562 bwl 32: weak C3 complete (232,298 candidates), T₃ not run this round (§8).

## 5. U3SITE pairs: Theorem S′ needs strong reducedness of u only through (F2)

**Claim (proved by reading; second reading of R45–R47 for this one point).** In the σ ≤ 2 theory (Theorem S of R45–R47 and its
full form S′ used by the DR₂^full enumeration), strong reducedness of u (no 3-site) is used only through R47's fact
(F2): *a region with one edge, on u, has i ≥ 4* (else its arc is a 3-site of u).

*Reading.* R47 §1.1 states that every bound of the theory uses the four facts (F1)–(F4) and nothing else about the words: (F1) an
interior region has i ≥ 7 (C(7)); (F2) as above; (F3) a region with one edge on v has i ≥ 3, with equality exactly for a shell
(v Dehn-reduced, 2P₂ < n); (F4) a region with e ≥ 2 boundary edges has i ≥ e. Of these only (F2) involves the 3-sites of u. I
checked the places where R45–R47 invoke u's reducedness directly: the "(1, 3) column" and "run over a whole column" steps of R45
§1.2–1.3, Lemma 0 (hanging discs on u: "every other region is ≤ 0 by (F1), (F2), (F4)", R47 §1.4), the core statements (a), (b) of
R47 §1.5 ("no region of Z is a shell (Z avoids v)", which with (F2) gives κ ≤ 0 off v) and the covering step of R46 §1: each is
an instance of (F2) (a u-region with i ≤ 3) or of Dehn-reducedness of u (i ≤ 2), never of the 3-sites themselves. The DR₂^full
enumeration (`round48_exact_dr3`, `round47_exact_*`) never tests 3-sites of u; only the `certify` modes stop at U3SITE.

**Consequence.** For a U3SITE pair (u Dehn-reduced with a 3-site), Theorem S′ holds verbatim for every partner v that has a σ ≤ 2
diagram *without a u-shell* (a region with one run on u and i = 3): such diagrams satisfy (F1)–(F4). So DR₂^full(u; L), computed
with the U3SITE stop removed, lists all of these partners. What remains on a U3SITE pair: (i) σ ≤ 2 diagrams with a u-shell
(τ = 1 in 177 of 178 pairs, R52 §5); (ii) σ = 3 — here T₃ (Theorem G (b)) *does* use the absence of 3-sites at the word level (the
column / DL / DR conditions "S₁ t S₂ is not a product of ≤ 3 pieces" for tiles touching u), so even the diagrams without a
u-shell need T₃ with those conditions relaxed at the known 3-site occurrences; (iii) σ = 4 likewise.

**Implementation and run.** `round53_exact_c3side.py patch` now also writes the option `--ignore-u3` (certify3 continues past a
3-site of u, still requires u Dehn-reduced, marks the line U3IGN); the DR₂^full words of such a line cover exactly the case
"σ ≤ 2, no u-shell". Run on the 70 U3SITE pairs of V20b bwl 27 (σ_max = 3, L = 27, 116 lines; `round53_exact_runs.sh u3`, 1.5 min):
**DR₂^full(u; 27) = {u} on all 70 pairs** — no Dehn-reduced partner other than u has a σ ≤ 2 diagram without a u-shell, and none
outside u's component was found. *computed* (Theorem S′ via (F2): *proved by reading*, above). All 70 have weak C3 candidates
(58,300; λ₃ = 3: 23 pairs, λ₃ = 6: 47 pairs; weak C3 does not use u's reducedness, R52 §5 (a)), which T₃ cannot test until (ii)
is done. So on these 70 pairs what remains is
exactly: σ ≤ 2 diagrams with one u-shell, and σ = 3. Not run: the other 108 of R52's 178 U3SITE pairs (other closure files; 37 of them in σ_max = 4
files).

## 6. Lean

`lean/ACResearch/Round53/ExactNF4.lean` (namespace `ACResearch.Round53.ExactNF4`; compiled with
`lake env lean ACResearch/Round53/ExactNF4.lean`, 5 s; no `sorry`, no `native_decide`; `#print axioms` for every theorem gives
`[propext, Classical.choice, Quot.sound]`): the arithmetic of §1–2.

| theorem | content |
|---|---|
| `upgrade_count` | c + 4j ≤ b ⇒ j ≤ (b − c)/4 (each upgraded vertex of Γ costs ≥ 4) |
| `upgrade_rule_b6` | b = 6: j ≤ 1, and j = 0 when c ≥ 4 (R50's rule) |
| `upgrade_rule_b8` | b = 8: j ≤ 2, j = 2 only at c = 0, j ≤ 1 when c ≥ 4 |
| `wild_corner_sigma4` | a wild corner of bead-degree d ≥ 3 in a bead with s ≤ 4 shells has d = 3 |
| `wild_corner_charge` | its charge 6 equals 2s − 2(i_q − 1) − 2D exactly (Lemma BB exact at σ ≤ 4) |
| `nf4_pocket_k` | fold pocket: s_Z − D_Z = k, 2 ≤ k, s_Z ≤ 4 ⇒ k ≤ 4, D_Z ≤ 4 − k ≤ 2 |
| `nf4_k_four_end_gap` | a + b + c = 4 with a, b, c ≥ 1 ⇒ a = 1 or c = 1 (an end region with i = 2) |
| `nf4_k_four_trees` | k = 4, h = 1: m − 1 + k − 2 = 4 leaves ⇒ m = 3 for two single-edge trees |
| `nf4_wild_on_sigmaZ` | a wild junction on σ_Z costs ≥ 3 > D_Z |
| `u_vertex_tight` | R52's defect count for a vertex of π on u is tight at σ = 4 (why Lemma T is needed) |

The planar statements (Lemma T, the forest structure of the pocket, the cherry arguments) are proved in §1 on paper only; R52's
`Round52.ExactFold` (33 theorems) carries the k = 3 arithmetic (`nf4_k_bounds`, `nf4_no_wild`, `nf4_unicyclic`, `cherries`, ...).

## 7. Files and reproduction

Written this round (track `exact` only):
- `research/round-53-exact.md` (this report);
- `experiments/round53_exact_nf4.py` — the escape-free Lemma 1L′ / S0 program at σ = 4 (§2) and the σ ≤ 3 runs (R52's program
  with a per-candidate time limit); modes `test`, `controls`, `cover`, `regress`;
- `experiments/round53_exact_c3side.py` — patch of R48's `round48_exact_dr3.cpp`: `--dr2side FILE` (weak C3 from a known DR₂^full)
  and `--ignore-u3` (§5); mode `side` makes side files from certify3 outputs;
- `experiments/round53_exact_s4cert.py` — selection, S4-OPEN word lists, per-pair σ_max = 4 verdicts and certificates (§4);
- `experiments/round53_exact_runs.sh` — reproduction of every run (sections `build controls e562 e562tally s4c3 s4open s4cert
  pycheck u3 lean`);
- `lean/ACResearch/Round53/ExactNF4.lean` (§6);
- `results/round53_exact_e562.txt.gz` (§3: per-pair verdicts, weak C3 summary and all 80,083 T₃ verdicts at λ₃ = 4, Lemma 1L′
  verdicts), `results/round53_exact_s4.txt.gz` (§4: weak C3 summaries of the four σ_max = 4 files, V22 per-pair verdicts, T₃ and
  Lemma 1L′ verdicts, the σ = 4 run, the second-implementation checks), `results/round53_exact_nf4ctl.txt` (§2.2),
  `results/round53_exact_u3.txt` (§5: the 70 U3SITE lines with the 3-site stop off, candidate lists stripped);
- `certificates/round53_exact_s4max.txt.gz` — for every certified σ_max = 4 pair: R52's T4R line, the certify3 line with all weak
  C3 candidates, one verdict line per candidate.

**Compute note.** Heavy jobs ran as `nice -n 10` with `ulimit -v 3000000`, one at a time, each ≤ 18 minutes (the longest: T₃ at
λ₃ = 4, 18 min; T₃ on V22, 15 min; σ = 4 Lemma 1L′, 14 min) — none near the 90-minute limit. Deviations: four short tests
(σ = 4 controls 20 s, covers 2.5 min, σ = 3 regression 3 min, a 6 s weak C3 test) and the 35 s weak C3 run at λ₃ = 4 ran while
the λ₃ = 4 T₃ job was running (two jobs at once for a few minutes). Runs stopped by PID (by me, my own jobs only): the λ₃ = 7 and
σ = 3-queue Lemma 1L′ segments (to start other work; resumable), two V22 weak C3 runs (restarted with a smaller step budget), the
second V22 Lemma 1L′ segment (after 36 words, to run V20b first). The machine was shared with the other tracks, so the rates quoted
are wall-clock rates under load. Lean: one compile, 5 s.

## 8. Leads for Round 54

1. **Finish the σ_max = 4 certification.** The pipeline now runs end to end (side-file weak C3 → T₃ → Lemma 1L′ at σ = 3; R52's
   T₄ or Lemma 1L′ at σ = 4) and certified 90 pairs this round. Remaining, in order of cost: V22 bwl 24 — 264 T₃-tileable words
   without a verdict and T₃ on the 19 largest pairs (141,241 candidates, ≈ 14 min); V20b bwl 25/26 — 58 words of one pair;
   E562 bwl 32 — T₃ on 232,298 candidates (≈ 25 min); then the σ = 3 parts of the files not yet started
   (V20b bwl 27, F₃ bwl 21, E562 bwl 34 at σ_max = 4) — in particular V20b bwl 27's pair W = xxxxxxyxYYxyXXXXXy (140 lines), whose
   σ = 4 part was closed in §2.3; the C3 step-budget stops (12 V22 pairs, 2 of them S4-OPEN pairs now closed at σ = 4) need a larger
   budget, one pair at a time.
2. **E562 bwl 34 and the σ = 4 timeouts.** The 2,989 T₃-tileable words of E562 bwl 34 without a verdict (σ = 3, ≈ 3.5 h in
   segments) are the last step for that file; the 11 σ = 4 TIMEOUT words (§2.3, E562 bwl 34, lengths 31–34) need a larger time
   limit. Both are routine runs of existing programs.
3. **U3SITE.** With (F2) identified as the only use of strong reducedness in Theorem S′ (§5), the U3SITE pairs need (a) the
   σ ≤ 2 families with exactly one u-shell (budget 2σ + 2; the u-shell's run is one of the listed 3-site occurrences) and (b) T₃ /
   T₄ with the column / DL / DR conditions relaxed at those occurrences. The `--ignore-u3` DR₂^full output (§5) is the first part.
   A second reading of Lemma T / Lemma NF₄ (§1) by another track would also be useful: it is the only new proof this round.
