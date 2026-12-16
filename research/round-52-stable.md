# Round 52 — `stable` track: AK3's spine is locally minimal at slack 3 (2.1 million classes, exhaustive, with a transient top level); E562v13 at slack 3 (partial, no drop); S₅ holds on every class of R107's V ≤ 12 component (A₅ on all but Round 51's 15), so d(P) ≤ 5 there, but witnesses do not transport along N-edges; in B³'s V ≤ 5 component the largest least certificate degree of a tw = 2 class is exactly 7; the least degree as a subgroup index (Lean)

No disproof is claimed. No candidate is eliminated and none is separated from B³'s class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable52`.
Notation as in [round-48-stable](round-48-stable.md) … [round-51-stable](round-51-stable.md): P a contractible
special polyhedron with V vertices and k = tw(P) twisted cells; Γ = Γ(P); Σ = ∂N(P); H_Σ ≤ Γ the image of π₁(Σ);
"free" means Γ ≅ (ℤ/2)^{*k}; a *certificate* is a finite Γ-set on which H_Σ has more orbits than Γ; d(P) is the least
size of a certificate; 𝒬_G = {P : some ρ: Γ(P) ↠ G has ρ(H_Σ) ≠ G}; a *witness* for P ∈ 𝒬_G is such a ρ. V₀ is the
vertex number of the starting spine; "slack s" means the component of the spine in the graph of special polyhedra
with ≤ V₀ + s vertices (all six moves T^{±1}, N^{±1}, L^{±1}, tw unrestricted). "R107's component" is R107small's
component at slack 2 (≤ 12 vertices; 26,479 classes; Rounds 33, 50, 51).

## 0. Summary

1. **Below V₀ at slack 3 (Q1; computed).** `down52` stores only the classes with V < CAP and handles the top level
   (V = CAP, which is joined only to lower classes) as 64-bit fingerprints expanded at once; it reproduces R107's
   component (26,479 classes, same (V, tw) table) and AK3's slack-2 component (31,971 classes, as Round 50).
   * **AK3 at slack 3** (cap 10): **exhausted, 2,130,541 classes, none with V ≤ 6 and none with tw ≤ 1** (204 s;
     the same count and (V, tw) table with Round 51's exact store down51, 216 s). AK3's certified 7-vertex spine is
     locally minimal at slack 3; a member with V ≤ 6 would have made AK(3) stably AC-trivial (Fagan–Qiu–Wang,
     external).
   * **E562v13 at slack 3** (cap 16, order (V, tw), 45 min, not exhaustive): 1,727,830 classes with V ≤ 15 stored
     and 8,431,426 with V = 16 expanded, **no class with V ≤ 12 and none with tw ≤ 1** (least tw 2: 158 classes at
     V = 15, 4,167 at V = 16); 13 vertices remains E562's best.
   * **C4** (cap 11: 1,801,776 classes) and **V20csmall** (cap 13: 489,725) are exhausted without a drop: also
     locally minimal at slack 3. **R137small, R107small, U18asmall** (caps 12, 13, 13) stopped at 10–15-minute
     limits after 4.5–6.2 million classes each, with every class met below V₀ + 2 expanded and no drop.
2. **S₅ on R107's whole V ≤ 12 component (Q2; computed, two checkers).** `qfix52` (Round 51's constraint search
   with randomised value order and restarts) decides all 26,479 classes in 11.6 minutes (Round 51's deterministic
   search left 1,135 classes unreached in 900 s; on sampled tw = 10 classes it needs 15–82 s for S₅ or fails at
   2·10⁷ nodes per action, where qfix52 needs ≤ 0.2 s). **Every class is in 𝒬_{S₅}**, with a witness on 5 points
   (ρ(H_Σ) in a point stabiliser S₄); **every class except Round 51's 15 is in 𝒬_{A₅}** (the 15 again exhaustively
   outside). All 52,943 certificate lines are accepted by Round 48's line checker and by an independent gauge-free
   holonomy check. A 5-point witness is a degree-5 certificate, so **d(P) ≤ 5 on the whole component** (Q3).
3. **No witness transport along N-edges (Q2; computed).** The component's move graph has 15,361 T-components inside
   the cap, 7,960 after joins through common T-neighbours at V = 13, 14 (each verified by exact codes); no
   T-component mixes tw, and the 15 non-A₅ classes form 9 whole T-components (a consistency check of qfix52 against
   T-invariance). With Round 50's transport rule, every witness goes to a witness along T (positive control: 400 of
   400 edges, S₅ and A₅), but along N **none** does: 0 of 150 N-edges with **all** 5-point S₅ witnesses of the
   source enumerated (79,272 witness–edge pairs, 131,568 homomorphisms (ρ, t), none a witness), 0 of 39 N⁻¹-edges,
   0 of 300 random N^{±1}-edges. S₅ is present on every class, but not by transport from its neighbours.
4. **Certificate degree (Q3; computed).** In B³'s V ≤ 5 component (60,399 classes) all 12,669 tw = 2 classes are
   decided: 11,879 free (Theorem D), and the 790 non-free ones have d ≤ 3 (D3: 564), d ∈ {3, 4} (THMC: 11), d ≤ 5
   (D5: 118; 87 survivors with degree-5 certificates from Theorem D's run) or **d = 7** (the 10 D7 classes: Round 51's two at V = 4
   and eight at V = 5; GAP low-index and cdeg51). **So the largest least degree there is exactly 7**, and no
   dihedral defect at p = 11, …, 29 occurs. In the candidates' regions no class needs d ≥ 6 (item 2). No bound on d
   is known; it is expected to be unbounded (heuristic, §3.4).
5. **Lean (`lean/ACResearch/Round52/StableDegree.lean`, 9 theorems, no sorry).** d is a subgroup index: a finite
   Γ-set with ≤ n points carrying a split orbit exists iff some L of index ≤ n has H L ≠ Γ (`exists_split_iff`,
   `split_quotient_iff`); padding (`split_option`, `exists_split_succ`); invariance under isomorphisms of pairs
   (`exists_split_map_iff`: d and 𝒬_G are constant on T-components) and monotonicity under quotient pairs
   (`split_of_comap`); Round 51's Lemma 2.1 (`ne_top_iff_exists_coatom`, `le_iff_fixes_base`, `map_ne_top_iff`).

No disproof is claimed. No candidate is eliminated or separated from B³'s class.

## 1. Downward searches (Q1)

### 1.1 A transient top level (`down52`)

Every move changes V by ±1 or ±2 (mm35: T, N +1; L +2; inverses −1, −2), so in the graph of special polyhedra with
≤ CAP vertices a class with V = CAP is joined only to classes with V < CAP. `experiments/round52_stable_down.cpp`
(`down52`; Round 35's engine and Round 51's packed exact store copied verbatim) therefore does not store top-level
classes: with `--transient 1` each is remembered by a 64-bit fingerprint (an FNV-type hash of its packed canonical
code, independent of the store's hash) in a fixed table of 2^fpbits slots and is **expanded at once** when first met
(its down-moves T⁻¹, N⁻¹, L⁻¹ are applied, every new result is stored and queued); a top-level class is stored (not
queued) only when it is the parent of a new class, so paths can be written. The classes with V < CAP are stored and
compared exactly as in down51. Orders: `V` (least V first) or `Vtw` (least V, then least tw). The stored part is
exact; two top-level classes with equal fingerprints would make the second one skipped, with probability < n²/2⁶⁵
for n top-level classes (< 10⁻⁵ here); a found path would be checked by Round 33's verifier anyway.

**Validation (computed).** R107small cap 12: `--transient 0`: exhausted, 26,479 classes; `--transient 1`: exhausted,
571 classes with V ≤ 11 stored and 25,908 top-level classes (495 stored as parents), the **same (V, tw) table** as
down51 / mm35 / Round 32's Python engine (Rounds 33, 50, 51).

### 1.2 E562v13 at slack 3

`down52 search e562_13.txt E562v13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26
--timelimit 2700 --maxstates 14000000` (`bash experiments/round52_stable_runs.sh e562 S`; 45 min under `nice -n 10` on
a shared machine): **status timelimit** (computed).

| | V = 13 | V = 14 | V = 15 | V = 16 (top level, transient) |
|---|---|---|---|---|
| classes met | 281 | 20,705 | 1,167,446 | 8,431,426 (all expanded; 539,398 stored as parents) |
| expanded | 281 | 20,705 | 113,478 | – |
| tw occurring | 4–11 | 4–13 | 2, 4–15 | 2, 4–15 |
| tw = 2 | 0 | 0 | 158 | 4,167 |

* **No class with V ≤ 12 and no class with tw ≤ 1** was met (either would have stopped the search). tw = 3 does not
  occur among the 9.6 million classes met.
* In order (V, tw) every class met with V ≤ 14 had been expanded at the limit. The 281 classes with V = 13 are
  exactly the V = 13 level of the slack-2 component (Round 51), so no new 13-vertex class was reached through
  16-vertex classes in the explored part; but the slack-2 component has 42,225 classes with V = 14, so even the
  V = 14 level is incomplete here (the 1,053,968 queued V = 15 classes lead to more). The stored part grew by about
  640 classes per second; the slack-3 component's V ≤ 15 part is several times larger than the 1.7 million met
  (heuristic), beyond the 3 GB limit of this store.
* **So E562v13 (13 vertices) remains the least known spine of E562's class; slack 3 is not exhausted.** The 158 + 4,167
  tw = 2 classes (V = 15, 16) are the natural seeds for a (V, tw)-beam search or a disk-backed store in Round 53.

### 1.3 AK3 at slack 3

AK3's certified 7-vertex spine (Round 49 §3.1; tw 2) is locally minimal at slack 2 (Round 50: cap 9, 31,971 classes).
A member with V ≤ 6 of its 3-deformation class would 3-deform to a point (Fagan–Qiu–Wang's tables, arXiv:2412.12293;
external, as used in Rounds 50–51) and so make AK(3) stably AC-trivial; so would a member with tw = 0 or free Γ.
`down52` reproduces the slack-2 count with the transient top level (cap 9: exhausted, 11 + 972 classes with V = 7, 8
stored, 30,988 with V = 9 transient: 31,971 in all, the same as Round 50; 3.5 s) and then runs cap 10
(`bash experiments/round52_stable_runs.sh ak3 S`):

`down52 search ak3.txt AK3 10 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order Vtw --transient 1 --fpbits 25`:
**exhausted in 204 s** (computed).

| V | 7 | 8 | 9 | 10 (top level, transient) | all |
|---|---|---|---|---|---|
| classes | 11 | 1,005 | 63,841 | 2,065,684 | **2,130,541** |
| tw occurring | 2 | 2–9 | 2–10 | 2–11 | |
| tw = 2 | 11 | 284 | 5,884 | 75,651 | 81,830 |

* **AK3's 7-vertex spine is locally minimal at slack 3**: the component of AK3's spine in the graph of special
  polyhedra with ≤ 10 vertices (all six moves, tw unrestricted) has 2,130,541 classes, none with V ≤ 6 and none
  with tw ≤ 1. From slack 2 to slack 3 the classes with V = 8 grow from 972 to 1,005 and those with V = 9 from
  30,988 to 63,841, while the 11 classes with V = 7 stay the same (no new 7-vertex class appears through 10-vertex
  classes). So no sequence of moves through
  special polyhedra with ≤ 10 vertices leads from AK3's spine below 7 vertices or to tw ≤ 1; AK(3) is not
  eliminated.
* The stored part (117,772 classes, 52,915 of them top-level parents) is 5.5 % of the component; the rest was handled
  as 64-bit fingerprints, so the same search at slack 4 (cap 11, of the order of 10⁸ classes by the growth
  31,971 → 2,130,541; heuristic) is limited by the fingerprint table and by time, not by the stored part.
* Second check: down51 (Round 51's program, every class stored exactly, no fingerprints, order V) on the same cap:
  exhausted, 2,130,541 classes, the same counts by V and by (V, tw) (216 s). The slack-2 count (31,971) agrees with
  Round 50's mm35 run. (Both programs use Round 35's move engine; Rounds 50–51 checked that engine against Round 32's
  independent Python engine on seven components.)

### 1.4 Other locally minimal spines at slack 3

The same search (`bash experiments/round52_stable_runs.sh slack3 S`: `down52 search FILE NAME V₀+3 … --target V₀−1
--tw0 1 --order Vtw --transient 1 --fpbits 25`, one run at a time, time limits 600–900 s, all runs ended by a
wall-clock deadline at 17:36 UTC), after C4 at slack 2 as a further validation (cap 10: exhausted, 16,422 classes,
as Round 50):

| spine | V₀ | slack 2 (Round 50) | cap (slack 3) | status | classes met, by V (the cap level transient) | all | least V | least tw | time |
|---|---|---|---|---|---|---|---|---|---|
| AK3 | 7 | 31,971 | 10 | **exhausted** | 7: 11, 8: 1,005, 9: 63,841, 10: 2,065,684 | 2,130,541 | 7 | 2 | 204 s |
| C4 | 8 | 16,422 | 11 | **exhausted** | 8: 8, 9: 708, 10: 49,189, 11: 1,751,871 | 1,801,776 | 8 | 2 | 188 s |
| R137small | 9 | 24,325 | 12 | **timelimit** (15,603 queued, V = 11) | 9: 12, 10: 1,498, 11: 126,221, 12: 4,402,401 | 4,530,132 | 9 | 2 | 600 s |
| R107small | 10 | 26,479 | 13 | **timelimit** (223,680 queued, V = 12) | 10: 44, 11: 5,121, 12: 341,651, 13: 5,840,970 | 6,187,786 | 10 | 2 | 900 s |
| U18asmall | 10 | 80,492 | 13 | **timelimit** (53,466 queued, V = 12) | 10: 18, 11: 2,142, 12: 165,546, 13: 4,906,817 | 5,074,523 | 10 | 2 | 642 s |
| V20csmall | 10 | 4,326 | 13 | **exhausted** | 10: 1, 11: 127, 12: 11,199, 13: 478,398 | 489,725 | 10 | 3 | 58 s |

* **C4 and V20csmall are locally minimal at slack 3** (exhausted; no class below V₀, none with tw ≤ 1), as is AK3
  (§1.3). C4's slack-3 component has 8 classes with V = 8 (slack 2: 5): new 8-vertex members appear only through
  11-vertex classes.
* **R137small and R107small** stopped at their time limits with only classes of V = V₀ + 2 left in the queue: every
  class met with V ≤ V₀ + 1 had been expanded, and none of the 4.5 resp. 6.2 million classes met has V < V₀ or
  tw ≤ 1. Not exhaustive. R107's slack-3 search meets 44 classes with V = 10 (slack 2: 3), among them one with
  tw = 3 (slack 2: least tw 5 at V = 10).
* **U18asmall** stopped at its time limit (642 s, the time left before the deadline) in the same state (53,466
  classes with V = 12 queued, everything met with V ≤ 11 expanded): 5.1 million classes met, none with V < 10 or
  tw ≤ 1; it meets tw = 2 classes (one at V = 12, 51 at V = 13), the first found in U18a's class (slack 2 and Round
  49's BFS to V = 14: least tw 3).
* So no drop below V₀ was found for any of the seven spines searched at slack 3 (computed; exhaustive for AK3, C4,
  V20csmall).

## 2. S₅ on R107's class (Q2)

### 2.1 The move graph and its T-components (`graph52`)

`experiments/round52_stable_graph.cpp` (`graph52`, mm35 included verbatim) reads a class list, checks that every
code is canonical, applies every move within the cap to every class and looks the canonical result up in the list.
On R107's component (`r107c12.sorted.lt`, Round 51's dump; 3.4 s): 12,376 T, 18,834 N, 180 L, 147,900 T⁻¹, 150,096
N⁻¹, 720 L⁻¹ moves, **none leaving the list** (as it must be for a complete component). Since T preserves the pair
(Γ, H_Σ) up to isomorphism (Rounds 35–36, Round 50 §2.1) and every property used here depends only on that pair
(**Lean** `exists_split_map_iff` for d; likewise 𝒬_G and freeness), the classes fall into T-components on which all
of them are constant:

| T-edges used | T-components | sizes |
|---|---|---|
| inside the cap (V ≤ 12) | 15,361 | 15,153 singletons (no T^{±1} move within the cap) … largest 1,805 |
| + common T-neighbours at V = 13 (exact codes; 497,966 classes at V = 13) | 8,173 | 5,830 singletons … largest 1,853 |
| + common T-neighbours two levels up (V = 14; 7,789,055 classes, joins verified by exact codes) | 7,960 | 5,641 singletons … largest 1,865 |

No T-component contains classes of different tw (tw is a T-invariant, χ(Σ) = 2 − tw). All N- and L-edges inside the
list join different T-components at cap level; 210 of 169,830 lie inside a component after the joins above the cap.

### 2.2 Randomised restarts (`qfix52`) and the whole component (computed)

`experiments/round52_stable_qfix.cpp` (`qfix52`) is qfix51 (Round 51 §2.1: a homomorphism ρ: Γ → G ≤ S_m searched
edge by edge with the boundary labelling λ propagated, ρ(H_Σ) fixing the point 0) with two changes: the labels of
each free edge are tried in a random order (a random permutation per edge, new at each restart), and each action is
restarted with node budgets 10⁵, 2·10⁵, 4·10⁵, … up to `--maxnodes`. A found ρ is a complete consistent assignment
exactly as in qfix51 and is written as the same BCERT line; R = 0 (no witness) is reported only if one restart
finished within its budget, i.e. after an exhaustive search. Test: one representative of each cap-level T-component
not decided by Round 51 (13,968; `experiments/round52_stable_reps.py`), a 1-in-280 sample (50 classes), Round 51's
deterministic qfix51 for S₅: 45 classes need ≤ 10 s, but the five with tw = 10 need 15–82 s each, two of them only
on 6 points after the 5-point action hit 2·10⁷ nodes, and one stays undecided at 2·10⁷ nodes per action; qfix52 finds
5-point S₅ witnesses for all five after 104–58,764 nodes (≤ 0.2 s). The deterministic order (identity label first)
was the source of the heavy tail.

**Run** (`qfix52 r107c12.sorted.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 52`, 11 min 38 s wall,
8 min CPU, machine shared):

| V | tw | classes | in 𝒬_{S₅} (5-point witness) | in 𝒬_{A₅} | most nodes to the S₅ witness | most restarts (any action) |
|---|---|---|---|---|---|---|
| 10 | 5 | 3 | 3 | 3 | 938 | 1 |
| 11 | 2, 4–11 | 568 | 568 | 568 | 1,424,965 (tw 2) | 4 |
| 12 | 2 | 906 | 906 | 906 | 5,656,716 | 6 |
| 12 | 3 | 54 | 54 | **39** (15 outside, exhaustive) | 2,377,531 | 6 |
| 12 | 4 | 1,407 | 1,407 | 1,407 | 1,746,165 | 5 |
| 12 | 5 | 4,575 | 4,575 | 4,575 | 4,655,112 | 6 |
| 12 | 6 | 5,217 | 5,217 | 5,217 | 25,902,161 | 9 |
| 12 | 7 | 4,984 | 4,984 | 4,984 | 5,573,873 | 6 |
| 12 | 8 | 5,705 | 5,705 | 5,705 | 1,568,209 | 5 |
| 12 | 9 | 1,550 | 1,550 | 1,550 | 825,220 | 4 |
| 12 | 10 | 1,280 | 1,280 | 1,280 | 1,756,089 | 5 |
| 12 | 11 | 164 | 164 | 164 | 702,658 | 4 |
| 12 | 12 | 66 | 66 | 66 | 300,093 | 3 |
| all | | **26,479** | **26,479** | **26,464** | | |

* **Every class of R107's V ≤ 12 component is in 𝒬_{S₅}**, with a witness on 5 points (ρ onto S₅, ρ(H_Σ) inside a
  point stabiliser S₄). **Every class except 15 is in 𝒬_{A₅}** (26,461 witnesses on 5 points, 3 on the 6 points of
  P¹(F₅)); in particular the 1,135 classes with V = 12, tw ≥ 10 that Round 51 did not reach are in both sets. The
  15 classes outside 𝒬_{A₅} (each of the three actions searched to exhaustion within one restart; 3.9·10⁴ – 1.3·10⁶
  nodes per action, earlier unfinished restarts included) have exactly the codes of Round 51's 15 (V = 12, tw = 3).
* **Certificates (two independent checkers).** All 52,943 BCERT lines (26,479 S₅, 26,461 + 3 A₅) are accepted by
  Round 48's line checker (`round48_stable_bcheck.py`, 49 s: `52943 accepted; rejections {}`). Independently,
  `transport52` (§2.3) re-checks every 5-point line gauge-free — cell relations, the holonomy group of the singular
  graph at vertex 0 equal to G (onto), the holonomy group of the Σ graph at the triangle (0, 0) a proper subgroup —
  with its own code (no pullback counting): 26,479 S₅ and 26,461 A₅ lines accepted, 0 rejected.
* **Consistency with T-invariance.** The 15 non-A₅ classes form 9 T-components (6 singletons and three of size 3
  after the joins above the cap), and every member of these components is outside 𝒬_{A₅}: no T-join links an A₅
  class to a non-A₅ class (qfix52 and graph52 are independent programs).
* So **𝒬_{S₅} holds on all of R107's explored region**, A₅ fails exactly on Round 51's 15 classes. This is the
  outcome that keeps S₅ as a candidate quotient type for R107's class (it does not prove anything about the whole
  class: Corollary S3).

### 2.3 Do witnesses transport along N-edges? (computed)

`experiments/round52_stable_transport.cpp` (`transport52`, walk49's / mm35's engine included verbatim) re-derives
each move with mm35's replacement (`replace_map` = mm35's `replace_conf` with the half-edge map recorded), checks
that the canonical code of the result is the edge's target (0 mismatches in every run below), and transports a
witness ρ of the source (a BCERT line, all edges labelled):
* **T (positive control):** the moved edge is gauged to label 1 at its far end, the other edges keep their labels
  and the three new edges get label 1 (T preserves (Γ, H_Σ), so this must give a witness of TP);
* **N (P → N_v P):** the edges at v keep their labels on the corresponding half-edges, and the two edges of the new
  twisted bigon get (1, t) or (t, 1), t ∈ G — Round 50's extensions (ρ, t), in the gauge where either bigon edge is
  the tree edge (Round 50 §2.1); every such labelling is tested for being a homomorphism of Γ(N_v P) and a witness;
* **N⁻¹ (P → Q, P = N_v Q):** ρ is gauged so that one of the two bigon edges has label 1 (both choices) and the
  remaining labels are restricted to Q (Round 50's converse rule).

| test | edges | witnesses of the source used | edges with a homomorphism (ρ, t) / restriction | edges where some witness gives a witness |
|---|---|---|---|---|
| T, random (control), S₅ / A₅ | 400 / 400 | the first found (qfix52) | 400 / 400 | **400 / 400** |
| N, random among all N^{±1} edges | 25 | the first found | 2 | **0** |
| N⁻¹, random | 275 | the first found | 20 | **0** |
| N, source tw ≤ 4 (random 150 of 1,815) | 150 | **all** S₅ witnesses on 5 points fixing 0 (exhaustive enumeration, 48–2,160 per class; 91 sources) | 90 | **0** |
| N⁻¹, source tw ≤ 4 (random 150 of 13,704) | 39 with enumerated sources | all (as above) | 25 | **0** |

(For the last two rows 79,272 witness–edge pairs gave 131,568 homomorphisms of the target's group, none of them a
witness.) **So no tested witness transports along an N-edge in either direction, while every
witness transports along T.** In the forward direction the homomorphism condition is often met (90 of the 150
N-edges have extensions (ρ, t), 129,456 in all), but none of the extensions is a witness. On these edges tw changes
by an odd amount (tw(target) − tw(source) = +1, +3, +5, +7 for N; −1, +1, +3, +5 for N⁻¹), so Σ, with χ(Σ) = 2 − tw,
changes topologically along every N-edge, whereas T preserves the pair (Γ, H_Σ).

The witnesses of the source were enumerated exhaustively by `qfix52 --all 1` (one exhaustive run per class, node
limit 3·10⁸; the run was stopped after 91 of the 196 source classes, so the N⁻¹ rows use 39 of 150 edges). The
transport test is a statement about these witness sets; N-edges whose source has tw ≥ 5 were tested only with the
first witness. The N and N⁻¹ rules have no positive control of their own (no successful N-transport is known
anywhere); they share the move re-derivation (checked against the target's canonical code on every edge) and the
witness test with the T control, and only the labels of the bigon edges differ.

### 2.4 What this says (heuristic / discussion)

* S₅ survives on every class of the region (26,479 classes, V₀ … V₀ + 2), where A₅ fails on 15 and where, in B³'s
  class, these sets track freeness (Round 50). As evidence for a stable counterexample this is weak: (i) Corollary
  S3 needs a certificate on every member of the infinite class, and (ii) the region is a V₀ + 2 neighbourhood of a
  locally minimal spine, where a candidate's class has no member with V ≤ 6 unless it is stably AC-trivial (Fagan–
  Qiu–Wang, external), so the contrast with B³'s V ≤ 4 component is expected.
* The transport test answers Round 51's question (§2.4 there) negatively on the tested edges: the S₅ witnesses of
  neighbouring classes are **not** related by Round 50's rule. A proof that S₅ persists along N-moves cannot work
  witness by witness; whatever makes every class of the region lie in 𝒬_{S₅} is not visible edge by edge. A
  persistent quotient type that a proof could use would need a different source (e.g. a quotient defined on the
  3-deformation class itself rather than on Γ(P), which changes along N).

## 3. The certificate degree (Q3)

### 3.1 Lean: d(P) is a subgroup index

`lean/ACResearch/Round52/StableDegree.lean` (namespace `ACResearch.Round52.StableDegree`, Mathlib only, no `sorry`, no
`native_decide`; `nice -n 5 lake env lean ACResearch/Round52/StableDegree.lean`, 5 s, no warnings):

| theorem | statement | axioms |
|---|---|---|
| `split_quotient_iff` | H splits the coset space G ⧸ L (two points of one G-orbit not joined by H) iff H does not supplement L (HL ≠ G) | propext, Classical.choice, Quot.sound |
| `exists_split_iff` | a finite G-set with ≤ n points carrying a split orbit exists iff some subgroup L of finite index ≤ n has HL ≠ G: **d(Γ, H) = min{[Γ : L] : H L ≠ Γ}** | propext, Classical.choice, Quot.sound |
| `split_option`, `exists_split_succ` | padding: a split orbit on X gives one on Option X (one more point), so certificates exist in every size ≥ d | propext (+ Classical.choice, Quot.sound) |
| `split_of_comap` | for a surjection φ with φ(H) ≤ H′: if H′ does not supplement L′ then H does not supplement φ⁻¹(L′), same index — d(Γ, H) ≤ d(Γ′, H′) | propext, Classical.choice, Quot.sound |
| `exists_split_map_iff` | invariance under isomorphisms of pairs (Γ, H) ≅ (Γ′, H′); with T-invariance of (Γ, H_Σ), d is constant on T-components | propext, Classical.choice, Quot.sound |
| `ne_top_iff_exists_coatom` | (Lemma 2.1, first half) in a finite group, K ≠ ⊤ iff K lies in a maximal subgroup | propext, Classical.choice, Quot.sound |
| `le_iff_fixes_base` | (Lemma 2.1, second half) K ≤ M iff K fixes the base point of G ⧸ M | propext, Classical.choice, Quot.sound |
| `map_ne_top_iff` | ρ(H) ≠ G iff ρ(H) fixes the base point of G ⧸ M for some maximal M: the reduction of 𝒬_G to coset actions used by qfix51 / qfix52 | propext, Classical.choice, Quot.sound |

With Round 51's `StableCover` (components of the pullback ≃ orbits of the holonomy subgroup) this makes the passage
"certificate ⇔ subgroup of index d not supplemented by H_Σ ⇔ GAP's `LowIndexSubgroups` test" formal; the remaining
non-formal inputs are the identification of Γ and H_Σ with the polyhedron's graphs and Theorem D's topology.

### 3.2 Candidates' regions: d ≤ 5 on R107's whole component (computed)

Every 5-point S₅ witness of §2.2 is a degree-5 certificate (Γ transitive on 5 points, H_Σ fixing 0), accepted by Round
48's checker. Hence **d(P) ≤ 5 for all 26,479 classes of R107's V ≤ 12 component**; no class of a candidate's
explored region needs d ≥ 6 (Round 51: d ≤ 5 on the census regions of AK3, C4, U18a, E562's spines).

### 3.3 B³'s V ≤ 5 component: the largest least degree of a tw = 2 class is 7 (computed)

`down51 search b3.txt Bing 5 … --dumptw 2`: exhausted, **60,399 classes** (V = 1: 2, 2: 17, 3: 239, 4: 4,477, 5:
55,664; 7 s), 17,217 with tw ≤ 2. On the 12,669 classes with tw = 2, walk49 `dtest` gives D3: 564, D5: 118, D7: 10,
THMC: 11, SURV: 11,966, and on the 11,966 survivors no dihedral defect at p = 11, 13, 17, 19, 23, 29 (walk49 `dtest
--primes`; the verdict names the first test that fires, in the order Theorem C, then p = 3, 5, 7).

* **The 10 D7 classes** (2 with V = 4 — Round 51's two — and 8 with V = 5; graph52: 3 T-components inside the cap,
  of sizes 1, 4, 5): cdeg51 finds no certificate of degree ≤ 6 (exhaustive), GAP's `LowIndexSubgroupsFpGroup` gives
  the same profile for all ten — conjugacy classes of subgroups of index 2, …, 8: 3, 1, 3, 1, 3, 332, 1,123, of
  which 0, 0, 0, 0, 0, 296, 980 are certificates — so **d = 7 for all ten**; the ten least-degree certificates are
  accepted by Round 48's checker (`certificates/round52_stable_deg7_v5_bcert.txt`).
* **All tw = 2 classes decided (computed).** Theorem D (Round 48's `round48_stable_bdry.py`: GAP coset enumeration of
  H_Σ in Γ, then low-index overgroups of H_Σ up to index 8) on all 11,966 survivors: **11,879 FREE_THM_D** (H_Σ = Γ,
  so Γ is free and there is no certificate) and **87 NONFREE_SUB_5** (an overgroup of H_Σ of index 5: a degree-5
  certificate; 87 BCERT lines accepted by Round 48's checker, `certificates/round52_stable_bing5_sub5_bcert.txt`);
  no OPEN row (5 min). Second check of the free verdicts: Round 48's independent kernel test
  (`round48_stable_kerfree.py`: ker of the orientation character free by Reidemeister–Schreier and Tietze, no
  boundary surface) on a 1-in-40 sample: 297 of 297 free. The 11 THMC classes (Theorem C: non-free, no certificate
  exhibited) have d = 3 (10 classes) and d = 4 (one), by cdeg51.
* **So, among the 12,669 tw = 2 classes of B³'s V ≤ 5 component: 11,879 are free and the 790 non-free ones have
  d ≤ 3 (D3: 564), d ∈ {3, 4} (THMC: 11), d ≤ 5 (D5: 118; NONFREE_SUB_5: 87) or d = 7 (D7: 10).** The largest
  least degree is 7, attained exactly by the ten D7 classes (computed; Round 51's d = 7 at V = 4 recurs at V = 5,
  and nothing larger appears).

### 3.4 Is d bounded? (discussion)

* **What is known (proved / Lean).** By `exists_split_iff`, d(P) = min{[Γ : L] : H_Σ L ≠ Γ}; by Theorem S
  (Round 50; Corollary S1) d(P) < ∞ iff Γ(P) is not free, and for a given contractible P, d(P) is computable
  (Corollary S2 decides freeness; then test the finitely many subgroups of index 2, 3, … in turn). For each n there are
  finitely many special polyhedra with V ≤ n, so D(n) = max{d(P) : P contractible, V(P) ≤ n, Γ(P) not free} is
  finite, and D(n) ≥ 7 for n ≥ 4 (Round 51; §3.3). No explicit bound for D(n) is known: Theorem S rests on residual
  finiteness, which is not effective here, and computing D(n) would also need to decide which special polyhedra are
  contractible. The computations above find no d ≥ 8 at V ≤ 5 in B³'s class among the classes they decide.
* **Why d should be unbounded on tw = 2 (heuristic).** Γ(P)/⟨⟨w₁, w₂⟩⟩ = π₁(P) = 1 for the twisted cell words w₁,
  w₂, which have order ≤ 2 in Γ, so Γ is normally generated by two elements of order ≤ 2; its dihedral quotients
  D_p (p an odd prime) and the corresponding certificates on p points are counted by Round 36's Δ_p, which Round 36
  Prop. 5.2 ties to p-torsion in H₁ of the double covers P_J. A dihedral quotient on p points is a degree-p
  certificate when it splits; when moreover every subgroup of index < p is supplemented by H_Σ (as for the ten D7
  classes, where all 11 conjugacy classes of subgroups of index 2–6 are supplemented), d(P) = p. Torsion primes of
  double covers are expected to be unbounded over all P, and nothing known forces a small non-dihedral certificate,
  so one expects classes with d = p for arbitrarily large primes p (conjectured: D(n) → ∞). In B³'s V ≤ 5 component
  no tw = 2 class has its least dihedral defect at a prime p ∈ {11, …, 29} (§3.3); V = 6, 7 is the next test.
* None of this bears directly on the candidates' classes, where d ≤ 5 on everything computed (Round 51; §3.2).

## 4. Files and reproduction

All commands: `bash experiments/round52_stable_runs.sh STEP S` (S an absolute scratch directory; STEP = build, graph,
qfix, check, transport, down, e562, ak3, slack3, bing, bingthd, lean). Heavy jobs under `nice -n 10`,
`ulimit -v 3000000`, one at a time. Inputs: Round 51's scratch (spine files, `deg/r107c12.sorted.lt`,
`down/e562_13.txt`), as stated at the top of the script.

Programs (new):
* `experiments/round52_stable_down.cpp` — `down52`: least-(V, tw)-first search with a transient top level (§1);
* `experiments/round52_stable_graph.cpp` — `graph52`: move graph of a class list and its T-components (`--tup 1|2`:
  joins through common T-neighbours above the cap, verified by exact codes) (§2.1);
* `experiments/round52_stable_qfix.cpp` — `qfix52`: qfix51 with randomised value order and restarts, `--actions`,
  `--all 1` (enumerate every witness) (§2.2);
* `experiments/round52_stable_transport.cpp` — `transport52`: gauge-free witness check, and witness transport along
  T (control), N and N⁻¹ edges (§2.3);
* `experiments/round52_stable_reps.py` — one representative per T-component not yet decided (sampling, §2.2);
* `experiments/round52_stable_runs.sh` — every command.

Lean: `lean/ACResearch/Round52/StableDegree.lean` (§3.1).

Results: `results/round52_stable_down.txt` (§1: validations, E562v13, AK3, the other slack-3 runs, the down51
check), `results/round52_stable_graph.txt` (§2.1), `results/round52_stable_qfix.txt` (§2.2: the sample, the table,
both checkers, the T-invariance check), `results/round52_stable_qfix_r107c12.txt.gz` (per-class qfix52 lines, in the
order of Round 51's `r107c12.sorted.lt`), `results/round52_stable_transport.txt` (§2.3, every tested edge),
`results/round52_stable_degree.txt` (§3.3), `results/round52_stable_lean.txt` (§3.1).

Certificates (check with `python3 -B experiments/round48_stable_bcheck.py FILE`, after `gunzip` for .gz; all
accepted): `certificates/round52_stable_qfix_r107c12_bcert.txt.gz` (52,943 lines: an S₅ and an A₅ witness for every
class of R107's component, no A₅ line for the 15), `certificates/round52_stable_deg7_v5_bcert.txt` (the ten degree-7
certificates), `certificates/round52_stable_bing5_sub5_bcert.txt` (the 87 degree-5 certificates of Theorem D's run).

## 5. Leads for Round 53

1. **Finish slack 3 and start slack 4 with the transient top level.** `down52` exhausts slack 3 for V₀ ≤ 10 in
   minutes (AK3, C4, V20csmall here, §1.3–1.4); finish R137small (cap 12, 15,603 queued classes left), R107small and
   U18asmall (cap 13) and V22small (cap 16), and run AK3 at slack 4 (cap 11, of the order of 10⁸ classes: the
   fingerprint table needs a disk-backed or two-pass version). For E562v13 (and V20b13, F8small) slack 3 needs a
   disk-backed store for V < CAP or a (V, tw)-beam search seeded with the 158 + 4,167 tw = 2 classes of §1.2. Any
   member with V ≤ 6, tw = 0 or free Γ eliminates a candidate (certify with Round 33's verifier and Round 31's
   certifier).
2. **𝒬_{S₅} beyond V₀ + 2, and what replaces transport.** Every class of R107's V ≤ 12 component is in 𝒬_{S₅}, but
   witnesses do not transport along N (§2.3). Test 𝒬_{S₅} with qfix52 (≤ 0.2 s per class) along long random N/L walks
   in R107's class up to V ≈ 16, and on the other candidates' slack-2 components (AK3 31,971, C4 16,422, R137 24,325,
   U18a 80,492, V22 115,846 classes): one class outside 𝒬_{S₅} removes S₅ as a quotient type; if none appears, a
   persistence proof needs an invariant of the 3-deformation class, not of Γ(P) edge by edge.
3. **Certificate degree above 7.** At V ≤ 5 the maximum over B³'s tw = 2 classes is exactly 7 (§3.3). Search B³'s
   class at V = 6, 7 (transient search, walk49 `dtest` at p ≥ 11, GAP low-index on the survivors that Theorem D does
   not declare free) for d ≥ 8, and formalise "all subgroups of index < p supplemented and a split dihedral
   quotient on p points ⇒ d = p" on top of `exists_split_iff`; an explicit family with d → ∞ would settle §3.4.
