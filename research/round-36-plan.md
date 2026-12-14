# Research round 36 plan

2026-12-14. This is the thirteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 35 synthesis](round-35.md).

## What Round 35 settled

- **Chirality.**
  - With Proposition 1 as a filter, every chain the engines produce at the new bounds is refuted: V20b at partner WL ≤ 21 (21,963 candidates), V22 at family length 3 (14,267) and the FL1-open halves of E(5)–E(7) (427). No candidate was eliminated ([scale](round-35-scale.md)).
  - E562's closure grid closes up to (bwl 30, L 32) with nothing outside D, but does not stabilise in bwl, and WL peaks are necessary (excess ≤ 4). Theorem R reduces Ŝ(U) = D to a local peak-reduction property PR(c, c₀) plus a consistent exhaustive closure of the region c ≤ c₀; its combinatorial core is in Lean (`ACResearch.Round35.ClosurePeak`). E562 has frame rigidity: F μ(Stab W) F⁻¹ ⊆ D for every class met ([closure](round-35-closure.md)).
  - The cross-family test (Lemma D across components) finds no connection. All 673 cases of V22, V20a, V20b and U₁₈ᵃ are separated by finite quotients. **F₃ has 63 open cases** (13 separated, 3 not separated by the standard list, 60 not reached by GAP).
  - U₁₈ᵃ, V20b and F₃ do not close because of torus re-entry, not because non-torus relators grow.
  - Lemma H (Lean) removes the hub x^{k+1}yx^{−k}y^{−4} for every k. (E_n) holds on the T(2,2n−1) side for all n ≥ 4; the T(2,5) side is computed for n ≤ 18. C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴) and C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) are the only undecided order-12 census classes; they have no PSL(2,F) image ([family](round-35-family.md)).
- **Quotients of AK(3).** Level 3 is closed in Lean for every listed orbit. For the 8 root coordinates of L24_53 and L20_5, level m is closed iff q has finite order in H_m; m = 4 is open, and solvable quotients cannot decide it ([levels](round-35-levels.md)).
- **Stable route.** A special polyhedron is stably AC-trivial iff its 3-deformation class contains a member P′ with orbifold group Γ(P′) ≅ (ℤ/2)^{∗tw(P′)} (Theorem 1.3 and Corollary 1.4, modulo external theorems; the equivariant loop theorem for orientation-reversing involutions is flagged). About 63,000 low-twist members of the candidate components fail it within the caps; B³'s component meets it in most low-twist classes ([stable](round-35-stable.md)).

## Round 36 tracks

The tracks concentrate on the chirality finiteness question and on the stable criterion. The levels track and the larger seed-to-seed chirality runs are paused this round; their leads stay in the Round 35 synthesis.

| Slug | Track | Decisive question |
|---|---|---|
| `fthree` | F₃'s open cross-family cases and separations that need no fibration (computation-first) | (1) Decide the 63 open cross-family cases of F₃ (`results/round35_closure_famsep.txt`, Part 3), including the three that resist the standard quotient list: frozen BFS at larger caps, coset actions of low-index subgroups, PSL(2,q) and other simple quotients beyond the list, metabelian covers (Proposition 1) and the Fox-free test of Round 34 (`round34_twisted_direct.g`) for relators that are neither fibred nor ascending. A connection eliminates F₃ (with a certificate); a separation keeps it. (2) Decide the tenth Round 34 HUBOPEN case (F₃, hub x⁶y²xy²) uniformly if possible. (3) Run the cross-family test on E(5), E(6), E(7) and V20c, and look for a uniform separation of the recurring pairs (a torus partner and a hub partner of one W). |
| `torus` | Exact torus-family re-entry and closure of the non-closing classes | Replace the BFS inside torus families of the open-end closure (`experiments/round35_closure_open.cpp`) by R30 Theorem T plus the conjugacy theorem for ⟨x⟩ ∗_{x^P = y^{−Q}} ⟨y⟩, which enumerates exactly the non-torus partners of WL ≤ bwl in a torus family. Validate against the BFS version and the positive controls. Then close U₁₈ᵃ, V20b and F₃ (and V20c at L ≥ 28, V22 at L 30), run the cross-family test on every new closure, and report the largest bounds at which each closure is closed. Any element outside D must become a certificate. |
| `peak` | A peak-reduction statement for E562 (theory first) | Find a complexity c and a level c₀ with the local peak-reduction property PR(c, c₀) of Theorem R for E562's frozen-family graph, or prove it for a restricted class of paths. Test candidate complexities on the grid's chains (`results/round35_closure_grid_e562.txt`). Prove E562's frame rigidity F μ(Stab W) F⁻¹ ⊆ D intrinsically. Formalise what can be formalised. A proved PR plus the computed closure would give Ŝ(E562) = D, a disproof of ordinary AC, so it must meet the full standard. |
| `family` | Uniform theorems and the last census classes | (1) Prove the T(2,5) half of (E_n) for every n (the key 4·(332)^{n−2}·33·4·(322)^{n−2}·3; only the mixed-sign slopes 2 < α/β ≤ 5/2 remain), giving (E_n) for all n. (2) Decide C1 and C2: show the groups infinite (or non-trivial), or that one is trivial, which makes it a new order-12 candidate. (3) Theorem E via b^{10} central in L. (4) Extend the census past total length 32 and look for further infinite families with fixed T(2,5) or T(2,7) partners. |
| `orbifold` | The orbifold criterion in practice and in theory (stable route) | (1) Use the criterion Γ(P′) ≅ (ℤ/2)^{∗tw} in the stable descents and anneals at tw ≤ 4 and caps 12–13 for C4, R107, R137 and the V-family; a hit makes a candidate stably trivial, persistent absence is a structural difference from B³'s class. (2) Determine how Matveev's moves T, N, L̃ act on the orbifold O(P), and look for an invariant of 3-orbifolds with isolated cone points (e.g. a ℤ/2-equivariant invariant of the double cover with its involution) that is unchanged by them and differs on a candidate from ♮^k cone(RP²); that would disprove stable AC. (3) Re-check the flagged external input of Theorem 1.3 (equivariant loop theorem for orientation-reversing involutions). |

## Tools now available

Everything listed in the [Round 35 plan](round-35-plan.md), plus the following.
- Lean:
  - `lean/ACResearch/Round35/ClosurePeak.lean` (`peak_reduction`, `label_eq_of_peakReduction`);
  - `FamilyHub.lean` (Lemma H for all k);
  - `LevelsL2453Cert.lean`, `LevelsL2453L3.lean` (`level3_L2453`, `level_of_coordinate`).
- Engines:
  - `experiments/round35_closure_{open.cpp (--sig, --famtest, --famshow, --chains, --chaing), chaincert.py, famcases.py, lowindex.g, multidc.py, peak.py, sigcmp.py}`;
  - `experiments/round35_scale_{metadrv.py, status.py, collect.py}` (filter pipeline: index ≤ 9, SL(2,p), metabelian covers on a greedy cover);
  - `experiments/round35_family_{hubsep.py, efam.py, ecsym.py, ecsym_m3.py, psl2.py, resultant.py, c12.g, hce.g, hquot.g, L.g, Lchar.py, quotcheck.py, quotcheck.g}` ((E_n) analysis, census PSL(2) search, C1/C2 screens, the group L of Theorem E);
  - `experiments/round35_stable_{homcount.cpp, cover.py, cover.g, filter.py, join.py, tclasses.py, thmcheck.py, subchart.py, mm.cpp}` (orbifold groups, Hom counts, GAP certificates);
  - `experiments/round35_levels_{bgderiv.py, widthscan.py, rootscan.py, rootdecide.py, h4.g}`.
- Data:
  - `results/round35_closure_{famsep, grid_e562, grid_others, hicap, nonclosing, regression_controls}.txt`;
  - `certificates/round35_closure_e334_loop.json` (and `_elem.json`);
  - `certificates/round35_family_census_psl2.txt`, `certificates/round35_family_hubsep_sl2.txt`;
  - `results/round35_stable_{covers, thmcheck}.txt`.
