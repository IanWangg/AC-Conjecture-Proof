# Round 51 — `stable` track: E562's 3-deformation class descends from 20 to 13 vertices; F₈ is locally minimal at V₀ + 2; the A₅ quotient does not persist on R107's class (15 classes at V = 12), S₅ survives every test; a non-free Γ(P) whose least certificate has degree 7; the covering identification in Lean

No disproof is claimed. No candidate is eliminated and none is separated from B³'s class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable51`.
Notation as in [round-48-stable](round-48-stable.md), [round-49-stable](round-49-stable.md) and
[round-50-stable](round-50-stable.md): P a contractible special polyhedron with V vertices and k = tw(P) twisted
cells; Γ = Γ(P) = ⟨non-tree edges | untwisted cell words, squared twisted cell words⟩; Σ = ∂N(P) (the 4V truncation
triangles); H_Σ ≤ Γ the image of π₁(Σ); "free" means Γ ≅ (ℤ/2)^{*k}. Theorem D (Round 48): for k ≥ 1, Γ is free iff
H_Σ = Γ. A *certificate* is a finite Γ-set on which H_Σ has more orbits than Γ (Round 48's checker); Theorem S
(Round 50): Γ is non-free iff a certificate exists. 𝒬_G = {P : some ρ: Γ(P) ↠ G has ρ(H_Σ) ≠ G} (Round 50 §2).
V₀ is the vertex number of the starting spine.

## 0. Summary

1. **E562's class goes down to 13 vertices (computed, verified by independent code).** A 103-move path of T^{±1},
   N⁻¹ moves leads from E562small (20 vertices, the end of Round 34's certified path from E562's presentation
   complex) through new spines with 19, 18, …, 14 vertices to a 13-vertex spine E562v13 (tw 4)
   (`certificates/round51_stable_e562_desc.path`). Round 33's Python verifier confirms every step in both
   directions, and Round 31's certifier reads E562's presentation back from both ends. Every new member has
   non-free Γ (verdicts D3 / B4, least certificate degree 3 or 4) and an A₅ certificate. E562v13 is locally minimal
   at slack 2 (2,237,261 classes, exhaustive). E562 is not eliminated: that needs V ≤ 6, tw = 0 or a free member.
2. **F₈ is locally minimal at V₀ + 2 (computed, two engines).** F8small's cap-18 component has exactly 2,029,002
   classes, least V 16, least tw 3. The new compact store `down51` and Round 35's mm35 agree on its whole (V, tw)
   distribution. V20a11 at slack 4 and V20b13 at slack 3 were explored for 600 s each, least V first (16 and
   17 million classes): no drop (partial).
3. **A₅ does not persist on R107's class; S₅ passes every test (proved + computed).** Lemma 2.1 reduces
   membership in 𝒬_{A₅} / 𝒬_{S₅} to the actions on 5, 6 and 10 points. The constraint search `qfix51` decides it
   exactly, and agrees line by line with Round 50's enumeration on 2,054 classes. R107's 129 high-tw classes (19 of
   them left open by Round 50) are all in 𝒬_{A₅} ∩ 𝒬_{S₅} (258 line-checked certificates); Round 50's "full
   boundary image at tw = 8" was an artefact of enumeration order. AK3's 180 and C4's 90 high-tw classes are in both
   sets; U18asmall's 388 classes are in 𝒬_{A₅} (the 197 tested for S₅ are in 𝒬_{S₅}); E562's new spines are in
   𝒬_{A₅}. But **15 classes of R107's V ≤ 12 component (V = 12, tw = 3) are not in 𝒬_{A₅}**; qfix51, Round 50's
   quot50 and GAP agree. 25,344 of the component's 26,479 classes were decided; the other 25,329 are in 𝒬_{A₅}. These 15 are in 𝒬_{S₅} and non-free (degree-5 certificates), and so are all 2,624 classes of the
   component tested for S₅ (every class with tw ≤ 4, and 202 with tw = 5). So A₅ is not a quotient
   type of R107's whole class; S₅ is open. Any such persistence would make R107 a stable counterexample
   (Corollary S3).
4. **Certificate degree 7 (computed, two programs + line checker).** Two tw = 2, V = 4 classes in B³'s class have
   non-free Γ but **no certificate of degree ≤ 6**. GAP's low-index subgroups and an exhaustive C++ enumeration of
   Hom(Γ, S_d), d ≤ 6, both show this; 296 of the 332 index-7 subgroups give certificates (images S₇, A₇,
   PSL(3, 2), D₇), and both least certificates are accepted by Round 48's checker. So no bound d(P) ≤ 6 holds,
   even at V = 4. In the candidates' explored regions d(P) ≤ 5 (census of 1,008 classes).
5. **Lean (`lean/ACResearch/Round51/StableCover.lean`).** The covering identification is formalised:
   components of the pullback ≃ orbits of the holonomy subgroup (`compEquivOrbits`), and that subgroup's image
   under ρ is the holonomy subgroup of the image labels (`holSubgroup_map`). From these, a certificate forces
   H_Σ ≠ Γ (`ne_top_of_cert`) and every certificate contains a transitive one (`exists_split_orbit`). No `sorry`;
   the axioms are propext, Classical.choice and Quot.sound.

No disproof is claimed. No candidate is eliminated or separated from B³'s class.

## 1. Downward searches (Q1)

### 1.1 A compact exact store and a least-V-first order (`down51`)

`experiments/round51_stable_down.cpp` (binary `down51`) uses Round 35's move engine `mm35` unchanged (moves T, N, L
and inverses, canonical form; `round35_stable_mm.cpp` is included verbatim in a namespace) with a new store:
* a class is kept as a packed record of its canonical code without the 12 invariant bytes (they are functions of
  the polyhedron, so the truncated code is still a complete invariant): 11 bits per half-edge (target index, three of
  the four labels; the fourth is determined because the four labels form a permutation, which is checked on
  packing), 1 + ⌈44·CAP/8⌉ bytes per class (122 at CAP = 22), in an open-addressing table of 32-bit ids with full
  record comparison on every probe (exact: the hash only chooses where probing starts), plus a 32-bit parent and the move kind for the
  path. Memory ≈ 134 bytes per class at CAP = 18 (measured), against ≈ 500 for mm35's string map, so ≈ 20 million
  classes fit under `ulimit -v 3000000`;
* `--order V`: always expand a known class of least V first (FIFO within a V level). On exhaustion the set of
  listed classes is the same as for breadth-first order (the whole component of the start in the graph of special
  polyhedra with ≤ CAP vertices); before exhaustion it explores the low levels first, which is what finds drops.
* Validation (computed): `down51 selftest` (pack → unpack → decode → canon reproduces the code on all 26,479 classes
  of R107small's cap-12 component); component counts equal to mm35's and to Round 32's Python engine: R107small
  cap 12: 26,479 (BFS order; mm35 26,479), V22small cap 15: 115,846 (order V; Rounds 33/50: 115,846).

### 1.2 F₈: locally minimal at V₀ + 2 (computed)

`down51 search small.txt F8small 18 T,Tinv,N,Ninv,L,Linv --target 15 --tw0 1 --order V`: **exhausted, 2,029,002
classes** (V = 16: 136, V = 17: 29,677, V = 18: 1,999,189), least V 16, least tw 3, no tw = 0 class (510 s). So
F8small is locally minimal at slack 2 (Round 50 had stopped at 1.82 million classes). **Second check:** Round 35's
mm35 (string store, breadth-first) on the same component: exhausted, **2,029,002 classes**, the same split by V and
the same (V, tw) distribution, line for line (576 s; `bash experiments/round51_stable_runs.sh mmcheck S`).

### 1.3 E562: a certified descent 20 → 19 → 18 → 17 → 16 → 15 → 14 → 13 (computed)

`down51 search e562.txt E562small 22 … --target 19 --order V` reached a **19-vertex class after 1,065,419 classes
(571,124 expanded, 198 s)**; Round 50's breadth-first mm35 search had met 1.6 million classes of the same component
without reaching it. From there an iterated descent (slack 1, then 2, then 3, order V; `experiments/round51_stable_runs.sh
e562 S`) found:

| step | from V (tw) | search | result | path |
|---|---|---|---|---|
| 1 | 20 (E562small) | cap 22 | target after 1,065,419 classes (198 s) | 17 moves → V = 19, tw 10 |
| 2 | 19 | cap 20: exhausted, 839 classes; cap 21 | target after 1,244,651 classes (106 s) | 27 moves → V = 18, tw 10 |
| 3 | 18 | cap 19: exhausted, 89 classes; cap 20 | target after 592,052 classes (37 s) | 25 moves → V = 17, tw 6 |
| 4 | 17 | cap 18 | target after 805 classes | 5 moves → V = 16, tw 7 |
| 5 | 16 | cap 17 | target after 67,245 classes (14 s) | 21 moves → V = 15, tw 9 |
| 6 | 15 | cap 16 | target after 911 classes | 5 moves → V = 14, tw 5 |
| 7 | 14 | cap 15 | target after 141 classes | 3 moves → V = 13, tw 4 |
| 8 | 13 (tw 4) | cap 14: exhausted, 15,360 classes (least V 13, least tw 4); cap 15: **exhausted, 2,237,261 classes** (V = 13: 281, 14: 42,225, 15: 2,194,755; least tw 2, at V = 15; 495 s); cap 16: stopped by hand after 8 min, no drop | **no drop: E562v13 is locally minimal at slack 2** | – |

* **Verification (independent code).** Every segment path was checked by Round 33's verifier through Round 34's
  E562 wrapper (`round34_e562_pathverify.py results/round34_e562_spine.json PATH --cand E562`; Round 25/27/31/32
  Python only): **every step confirmed in both directions**, every polyhedron special with χ = 1, H₁ = H₂ = 0, and
  Round 31's certifier accepts both ends of every segment against E562's presentation (e.g. the 18-vertex end reads
  back as ⟨a, b | AbaaabAAA, abAbbbAbaBBBaBBB⟩, E562's own relators; the 16- and 13-vertex ends as presentations with
  the relator abbaBBB). The concatenated certificate `certificates/round51_stable_e562_desc.path` (103 moves, kinds T 48, T⁻¹ 33, N⁻¹ 22;
  joined by `experiments/round51_stable_concat.py`, which checks every joint by Round 32's canonical form) was verified
  again **as a whole** by the same verifier: "path: 103 moves, every step confirmed in both directions; V 20 -> 13",
  end polyhedron χ = 1, H₁ = H₂ = 0, tw 4, Round 31's certifier verified=True on both ends
  (`results/round51_stable_e562_verify.txt`). It starts
  at E562small, which is the end of Round 34's certified 97-move path from E562's 29-vertex Round 31 spine
  (`certificates/round34_e562_stable_path.txt`; equal mm35 canonical codes, checked), so **every polyhedron on it lies
  in the 3-deformation class of E562's presentation complex**.
* **The new members are not free** (computed; walk49 `dtest`, cdeg51): V = 19, 18, 17, 16, 15: D3 (Δ₃ = 39, 21, 15,
  15, 3); V = 14, 13: B4 (S₄ certificates). Least certificate degree 3 (V ≥ 15) and 4 (V = 14, 13). No class with
  tw = 0 was met (the searches stop at tw = 0).
* E562's best known spine thus drops from 20 (Rounds 34–50) to 13 vertices. This does not eliminate E562: an
  elimination needs a member with V ≤ 6 (Fagan–Qiu–Wang's complete tables, arXiv:2412.12293, external), tw = 0, or
  free Γ (Round 36 Corollary 1.4).
* The first three drops (20 → 19 → 18 → 17) each need slack 2 (the slack-1 components at V = 20, 19, 18 are
  exhausted with 4,596 (Round 50), 839 and 89 classes); from V = 17 down to 13 every drop is found at slack 1. The pattern (a barrier of height 2 above a
  locally minimal spine, then easy descent) is the one of V20a's 13 → 11 in Round 50.

### 1.4 V20a11 and V20b13 (computed)

Round 50 left V20a11 (V = 11, tw 7) locally minimal at slack 3 (cap 14: 4,093,469 classes, exhausted) and V20b13
(V = 13, tw 6) at slack 2 (cap 15: 1,690,918 classes). The next caps are far beyond 22 million classes, so here they
are explored least-V-first for 600 s each (`bash experiments/round51_stable_runs.sh v20 S`; not exhaustive):

| spine | cap (slack) | classes generated | expanded | classes by V | least V | least tw | drop |
|---|---|---|---|---|---|---|---|
| V20a11 | 15 (4) | 16,019,677 | 405,248 | 11: 7, 12: 978, 13: 53,267, 14: 2,032,145, 15: 13,933,280 | 11 | 3 | none |
| V20b13 | 16 (3) | 17,249,719 | 441,600 | 13: 95, 14: 13,630, 15: 723,201, 16: 16,512,793 | 13 | 3 | none |

In order V a class is expanded only when no known class of smaller V is waiting, so at the limit every known class
with V ≤ 13 (V20a11 run: 54,252 of the 405,248 expansions) resp. V ≤ 14 (V20b13 run: 13,725 of 441,600) had been
expanded, and none has a neighbour below V₀ within the cap; but classes reachable only through unexpanded
higher-V classes are not covered. So **no drop below V₀ was found; local minimality
at these slacks remains open** (computed, partial). This does not decide anything about the classes (Round 50
§4.2–4.3).

### 1.5 Second checks

* **down51's store** against mm35's (different store, same move code, which Round 50 checked against Round 32's
  Python engine on seven components): R107small cap 12 (26,479), V22small cap 15 (115,846), F8small cap 18
  (2,029,002, identical (V, tw) distribution); pack/unpack self-test on 26,479 classes.
* **E562's descent:** Round 33's Python verifier on every segment and on the whole 103-move path (§1.3); its start
  is the end of Round 34's certified path (equal canonical codes); the new spines' non-freeness by two programs
  (walk49 `dtest`, cdeg51), and each of them has a line-checked A₅ certificate (§2.2).
* **𝒬_{A₅}, 𝒬_{S₅}:** qfix51 against Round 50's quot50 line by line on 2,054 classes; every witness line-checked (§2).
* **d = 7:** GAP against cdeg51 and the line checker (§3.2).

## 2. 𝒬_{A₅} and 𝒬_{S₅} on the candidates' regions (Q2)

### 2.1 Exact membership by a constraint search with boundary propagation (`qfix51`)

**Lemma 2.1 (proved).** Let G = A₅. Then P ∈ 𝒬_G iff for one of the three transitive actions of A₅ on the cosets of
a maximal subgroup M (A₄: 5 points; D₁₀: the 6 points of P¹(F₅); S₃: the 10 two-element subsets of {1..5}) there is
a homomorphism ρ: Γ → A₅ ≤ S_m onto A₅ with ρ(H_Σ) fixing the point 0. For G = S₅ the same holds with M ∈ {S₄
(5 points), AGL(1, 5) (6 points, PGL(2, 5) on P¹(F₅)), S₃ × S₂ (10 points)}, plus the index-2 case M = A₅, which is a
degree-2 certificate (H_Σ inside an index-2 subgroup of Γ).

*Proof.* ρ(H_Σ) ≠ G iff ρ(H_Σ) ≤ M for a maximal M, iff ρ(H_Σ) fixes the point M of G/M; the maximal subgroups of A₅
and S₅ are the ones listed, and the actions on G/M are faithful (except G/A₅ for S₅). ∎

A homomorphism with ρ(H_Σ) fixing 0 is the same as a labelling λ of the 4V Σ-triangles by points with λ(0, 0) = 0
and λ(w, π_h(i)) = ρ(e)(λ(v, i)) across every Σ-arc over an edge e (Round 48 Lemma 1.2: H_Σ is the holonomy of the
closed Σ-walks at (0, 0)). `experiments/round51_stable_qfix.cpp` (binary `qfix51`) searches (ρ, λ) together: walk49's
edge order and forced edges (Round 49's degree-n test, included verbatim), cells checked when complete, and λ
propagated across every Σ-arc whose edge label is known (tree edges: λ constant); a conflict prunes. A complete
consistent assignment is accepted if its labels generate G. The search is exhaustive (no symmetry reduction) unless a
node limit is hit. Found ρ are written as BCERT lines (Round 48 format, n = 5, 6 or 10). The index-2 case of S₅
(ρ(H_Σ) ≤ A₅) is not searched; it needs H_Σ inside an index-2 subgroup of Γ, i.e. a degree-2 certificate, and every
class tested below has none (r₂ = 0, §3.3), so the S₅ verdicts are exact there.

**Validation (computed).** On every class with tw ≥ 1 of B³'s V ≤ 4 component (2,054 classes, the exhaustive part of
Round 50's census) `qfix51` agrees with Round 50's Hom(Γ, S₅) enumeration `quot50` **line by line** on both questions
(𝒬_{A₅}: 645, 𝒬_{S₅}: 591, neither: 1,407 = 1,405 free + 2 D₇ classes), in 21 s. On R107's 18 tw ≤ 4
classes of the V ≤ 11 region both are in 𝒬_{A₅} ∩ 𝒬_{S₅}; the 36 certificate lines are accepted by Round 48's line
checker.

### 2.2 The high-tw classes are settled: all in 𝒬_{A₅} ∩ 𝒬_{S₅} (computed)

Round 50 left 19 of R107's 129 tw ≥ 5 classes (V ≤ 11 region) undecided and noted that at tw = 8 the first 300,000
leaves of the unconstrained enumeration gave 13,920 A₅-homomorphisms, all with full boundary image. With boundary
propagation every one of the 129 is decided at once:

| tw | classes | in 𝒬_{A₅} | in 𝒬_{S₅} | search nodes to the first A₅ witness (min – max) | to the first S₅ witness |
|---|---|---|---|---|---|
| 5 | 57 | 57 | 57 | 244 – 44,013 | 1,373 – 1,190,311 |
| 6 | 39 | 39 | 39 | 373 – 67,313 | 2,274 – 1,036,976 |
| 8 | 33 | 33 | 33 | 846 – 780,412 | 5,552 – 123,055,218 |

(`qfix51 R107small_c11.hi`, 151 s in all, at most 29 s per class.) Every witness is on 5 points (ρ(H_Σ) inside a
point stabiliser). All **258 certificate lines** (129 with image A₅, 129 with image S₅) are accepted by Round 48's
line checker; `round49_stable_certstat.py` gives ρ(H_Σ) = A₄ (a full point stabiliser) for 120 of the A₅ witnesses
(orbits (1, 4); 7 have ρ(H_Σ) ≅ ℤ/3, 2 of order 4) and S₄ for 118 of the S₅ witnesses (11 of order 8).

So Round 50's observation at tw = 8 was an artefact of enumeration order: witnesses exist (found after 846–780,412
search nodes for A₅ on 5 points), and **every class of R107's V ≤ 11 region (147 classes) is in 𝒬_{A₅} ∩ 𝒬_{S₅}**
(computed), whereas in B³'s V ≤ 4 component 1,407 of 2,054 tw ≥ 1 classes are in neither.

**The other census regions (computed; `bash experiments/round51_stable_runs.sh qfix S`).** Round 50 had decided
the tw ≤ 4 classes of AK3, C4 (all in 𝒬_{A₅} ∩ 𝒬_{S₅}) but not the tw ≥ 5 ones:

| region | tw ≥ 5 classes (tw: count) | in 𝒬_{A₅} | in 𝒬_{S₅} | time | certificate lines (accepted) |
|---|---|---|---|---|---|
| AK3, V ≤ 8 | 180 (5: 87, 7: 90, 9: 3) | 180 | 180 | 47 s, ≤ 5 s per class | 360 (360) |
| C4, V ≤ 9 | 90 (5: 51, 7: 36, 9: 3) | 90 | 90 | 68 s, ≤ 21 s per class | 180 (180) |
| U18asmall, V ≤ 11 (all 388 classes) | 388 (tw 4–11) | 388 | 197 of the first 197 (S₅ not run on the other 191) | 600 s (both groups, first 197 in file order; one class 152 s) + 3 s (A₅, the other 191) | 585 (585) |
| E562's seven new spines (§1.3) | 7 (tw 4 … 10) | 7 | E562v19: yes; others not run | 1.2 s (A₅) | 7 (7) |

Every A₅ witness on AK3 and C4 has ρ(H_Σ) = A₄ exactly (orbits (1, 4)); on E562's spines ρ(H_Σ) = A₄ (4) or of order
4 (3).

### 2.3 R107's complete V ≤ 12 component: 15 classes outside 𝒬_{A₅} (computed, three programs)

The V₀ + 2 component of R107small (cap 12, all moves, tw unrestricted: 26,479 classes, V = 10: 3, 11: 568,
12: 25,908, as in Rounds 33 and 50; dumped by `down51 --dumptw 99`) was tested for 𝒬_{A₅} with qfix51 (A₅ only,
classes sorted by (V, tw), 900 s; `bash experiments/round51_stable_runs.sh r107c12 S`):

| V | tw | classes | in 𝒬_{A₅} | not in 𝒬_{A₅} | undecided (node limit) | not reached (time limit) |
|---|---|---|---|---|---|---|
| 10 | 5 | 3 | 3 | – | – | – |
| 11 | 2 | 35 | 35 | – | – | – |
| 11 | 4 | 20 | 20 | – | – | – |
| 11 | 5 | 212 | 212 | – | – | – |
| 11 | 6 | 77 | 77 | – | – | – |
| 11 | 7 | 151 | 151 | – | – | – |
| 11 | 8 | 58 | 58 | – | – | – |
| 11 | 9 | 11 | 11 | – | – | – |
| 11 | 10 | 2 | 2 | – | – | – |
| 11 | 11 | 2 | 2 | – | – | – |
| 12 | 2 | 906 | 906 | – | – | – |
| 12 | 3 | 54 | 39 | 15 | – | – |
| 12 | 4 | 1,407 | 1,407 | – | – | – |
| 12 | 5 | 4,575 | 4,575 | – | – | – |
| 12 | 6 | 5,217 | 5,217 | – | – | – |
| 12 | 7 | 4,984 | 4,984 | – | – | – |
| 12 | 8 | 5,705 | 5,705 | – | – | – |
| 12 | 9 | 1,550 | 1,550 | – | – | – |
| 12 | 10 | 1,280 | 375 | – | – | 905 |
| 12 | 11 | 164 | 0 | – | – | 164 |
| 12 | 12 | 66 | 0 | – | – | 66 |
| all | | 26,479 | 25,329 | 15 | 0 | 1,135 |

(qfix51, 739 s of search in all, at most 6.4 s per class; the 1,135 classes with V = 12, tw ≥ 10 at the end of the
sorted list were not reached in 900 s.)

**15 classes of R107's class are not in 𝒬_{A₅}** (computed): all have V = 12 and tw = 3 (15 of the 54 classes with
V = 12, tw = 3); for each of them the three actions (5, 6, 10 points) were searched to exhaustion (3.9·10⁴ – 6.5·10⁵
nodes per action, ≤ 0.7 s per class), with no witness. Every other decided class has a witness: **25,329
certificate lines, all accepted by Round 48's line checker** (`certificates/round51_stable_qfix_r107c12_bcert.txt.gz`;
25,324 on 5 points with ρ(H_Σ) = A₄ (22,869), of order 4 (1,092) or ℤ/3 (1,363), and 5 on the 6 points of P¹(F₅)
with ρ(H_Σ) dihedral of order 10).

* **Independent check (Round 50's quot50: all of Hom(Γ, S₅), first generator up to conjugacy, no leaf limit hit):**
  for each of the 15 classes, 336 homomorphisms have image A₅ and **none of them has ρ(H_Σ) ≠ A₅** (status OK);
  so the 15 are outside 𝒬_{A₅} by two programs. The same run finds 676 homomorphisms onto S₅, 108 or 112 of them
  with intransitive boundary image (ρ(H_Σ) = S₄, orbits (1, 4), or of order 12, orbits (2, 3)): **all 15 are in
  𝒬_{S₅}** (`results/round51_stable_qfix.txt`).
* **They are not free:** walk49 `dtest --degn 6`: Δ₃ = Δ₅ = Δ₇ = 0, no Theorem C, no degree-4 certificate, verdict
  **B5** for all 15; cdeg51: r₂ = r₃ = r₄ = 0, r₅ = 1, so d(P) = 5. Their degree-5 certificates have image S₅
  (ρ(H_Σ) = S₄ or S₃ × S₂; line-checked, in `certificates/round51_stable_qfix_bcert.txt.gz`), and qfix51 `--groups
  S5` finds an S₅ witness for each.
* **Third check (GAP 4.12, `experiments/round51_stable_gq.py`):** on the simplified presentation of Γ (4 or 5
  generators), `GQuotients` finds for each of the 15 classes 28 epimorphisms onto A₅ up to automorphisms, and for
  **every one of them the images of the generators of H_Σ generate A₅**; and 68 onto S₅, 11 of them with ρ(H_Σ) of
  order 12 or 24. Three programs (qfix51, quot50, GAP) agree. (Non-membership has no line-checkable certificate;
  it rests on these three exhaustive computations. The input lines are in `results/round51_stable_qfix.txt`.)
* The 15 classes split into two groups by their counts (quot50: 108 resp. 112 S₅-homomorphisms with intransitive
  boundary image), consistent with T moves preserving (Γ, H_Σ) (Round 50 §2.1).

**S₅ on the low-tw part of the component (computed).** qfix51 `--groups S5` on every class with tw ≤ 4 (2,422:
V = 11: 55, V = 12: 2,367, including the 15) and, until the 360 s limit, on 202 of the 215 classes with tw = 5 and
V ≤ 11 (classes sorted by (tw, V)): **all 2,624 are in 𝒬_{S₅}** (2,624 certificate lines, all accepted; in
`certificates/round51_stable_qfix_bcert.txt.gz`). The S₅ test of the V = 12 classes with tw ≥ 5 was not run.

So **𝒬_{A₅} does not persist on R107's class**: it holds on the whole V ≤ 11 part of the component (571 classes)
and on all but 15 of the decided V = 12 classes, and fails for 15 classes at V = 12. Since these 15 classes are
non-free (verdict B5, above), this says nothing about R107's status (Corollary S3 asks only for *some* certificate
per member); it removes A₅ as a candidate for a quotient type shared by the whole class.

### 2.4 Persistence: A₅ fails on R107's class, S₅ is open (computed / discussion)

* **Status (computed).** 𝒬_{A₅} holds on every class of the census regions (R107, V ≤ 11: 147; AK3: 285; C4: 166;
  U18asmall: §2.2), on E562's new spines and on 25,329 of the 25,344 decided classes of R107's V ≤ 12 component, and
  **fails on 15 classes of R107's class** (V = 12, tw = 3; §2.3, three programs). 𝒬_{S₅} holds wherever it was
  tested: the census regions, the 15, and 2,624 classes of the V ≤ 12 component (every class with tw ≤ 4, and 202 with tw = 5). So a quotient type shared by all of R107's class cannot be A₅; whether it can be S₅
  is **open** (the S₅ test of the 26,479 classes was not run: S₅ searches take 10–100 times longer than A₅ ones).
  In B³'s V ≤ 4 component 1,407 of the 2,054 tw ≥ 1 classes are in neither set (the 1,405 free ones must be; the
  other 2 are the d = 7 classes of §3.2).
* **Why persistence would be hard to prove (proved / heuristic).** (i) "R107's class ⊆ 𝒬_G" for one finite G
  implies that R107 is a stable counterexample (Corollary S3), so it is at least as hard as the question itself. (ii) Membership is not a
  3-deformation invariant: Round 50's explicit N moves in B³'s class go from 𝒬_{A₅} ∩ 𝒬_{S₅} to a free class and
  back, and T moves preserve it; so an argument must use something specific to R107's class, not to the moves.
  (iii) The tested regions are V₀ + 1 or V₀ + 2 neighbourhoods of the starting spines; B³'s free members are already
  numerous at V ≤ 4 because B³'s class contains V = 1, 2 spines, while a candidate's class has, by Fagan–Qiu–Wang,
  no member with V ≤ 6 unless it is stably AC-trivial (external). (heuristic) The contrast B³ / candidates is
  therefore what any candidate would show near a locally minimal spine, and does not single out R107.
* **What an inductive proof would need (open).** A rule that turns a witness ρ_P (ρ_P: Γ(P) ↠ G, ρ_P(H_Σ) proper)
  into a witness for every move-neighbour of P (G = S₅ is the remaining single-group candidate on R107's region). T moves carry witnesses to witnesses, and T^{±1}, N^{±1} connect any
  two special spines of a class with ≥ 2 vertices (Matveev; Round 50 §2.1), so only N matters. Along N_v,
  representations transport by Round 50's rule (ρ ↦ (ρ, t), t² = 1, one condition per cell through v), but H_Σ does
  not (χ(Σ) = 2 − tw changes by −Δtw). A finite, checkable intermediate statement: *every N-edge of R107's explored
  graph is witness-transportable* (some witness ρ of P has an admissible t with (ρ, t) a witness of N_v P, and
  conversely). It fails in B³'s class (Round 50's N moves) and, for A₅, in R107's class (some move reaches the 15
  classes of §2.3, which have no A₅ witness). For S₅ its truth on R107's region would be the first evidence of a
  mechanism; its failure would show that R107's witnesses, though present on every class tested, are unrelated
  across moves. Not computed in this round.
* **Shape of the witnesses (computed).** On R107's tw ≥ 5 classes the first witness found has ρ(H_Σ) = A₄ (a point
  stabiliser of the 5-point action, orbits (1, 4)) in 120 of 129 cases: the index-5 subgroup L = ρ⁻¹(A₄) ⊇ H_Σ has
  core quotient A₅, and the corresponding degree-5 cover of N° has a boundary component mapping homeomorphically
  onto Σ (Round 48 §1: Σ-components of the pullback ↔ H_Σ-orbits, here {0} and the other four points).

## 3. The degree of certificates (Q3)

### 3.1 The least degree d(P)

For non-free Γ(P) let d(P) be the least size of a certificate. A certificate of size n splits into Γ-orbits, and
some Γ-orbit O is not a single H_Σ-orbit (**Lean** `exists_split_orbit`, §3.4), so O (|O| ≤ n) is a transitive
certificate; conversely a certificate can be padded with fixed points of Γ (one more Γ-orbit and, Σ being
connected, one more pullback component). So d(P) = least index of a subgroup L ≤ Γ with H_Σ L ≠ Γ, and "no
certificate of size n" is decided by the size-n test alone.

Two independent programs:
* `experiments/round51_stable_degree.py` (GAP 4.12): `LowIndexSubgroupsFpGroup(Γ, n)` lists all subgroups of index
  ≤ n up to conjugacy; for each, the orbits of H_Σ on the coset space (coset table, right action) decide whether it is
  a certificate; the least one is written as a BCERT line;
* `experiments/round51_stable_cdeg.cpp` (no GAP): Round 49's exhaustive enumeration of Hom(Γ, S_d) with the
  Σ-pullback count (`bdry_degn`, included verbatim) for every d = 2, …, 6, whatever the earlier verdicts.

### 3.2 Two classes with d(P) = 7 (computed)

B³'s V ≤ 4 component (Round 50's census region: Bing's house, all moves, tw unrestricted) contains two tw = 2, V = 4
classes (walk49 verdict D7: Δ₃ = Δ₅ = 0, Δ₇ = 2) with no homomorphism onto A₅ or S₅ at all (Round 50). For both:
* **GAP** (`round51_stable_degree.py --nmax 7`): Γ has 3, 1, 3, 1, 3 conjugacy classes of subgroups of index
  2, 3, 4, 5, 6, **none of them a certificate** (H_Σ is transitive on every coset space), and 332 of index 7, of which
  **296 are certificates** (coset-action images S₇: 238, A₇: 42, PSL(3, 2): 14, D₇: 2). So d(P) = 7.
* **Independent check without GAP** (`cdeg51`, exhaustive enumeration of Hom(Γ, S_d), d = 2, …, 6, no leaf limit
  hit): no certificate of size ≤ 6 (r₂ = … = r₆ = 0, 0.1 s).
* **Certificates:** the least-degree certificate of each class (image S₇, boundary orbits (1, 1, 1, 4) and
  (1, 1, 2, 3)) is accepted by Round 48's line checker (`certificates/round51_stable_deg7_bcert.txt`, 2/2 accepted;
  `round49_stable_certstat.py` recomputes the images).
* Γ simplifies (GAP `IsomorphismSimplifiedFpGroup`, first class) to ⟨a, b, t | a², b², b t⁻³ a b t⁴ a⟩. Every
  transitive quotient of degree ≤ 6 is dihedral (coset-action images of order 2, 4, 6, 8, 10, 12) and on each of
  them H_Σ is transitive. At degree 7 the images S₇, A₇ and PSL(3, 2) appear (Γ ↠ S₇ alone shows Γ ≇ D_∞ =
  (ℤ/2)^{*2}, i.e. Γ is not free), and 2 of the 296 degree-7 certificates have dihedral image D₇ (ρ(H_Σ) of order 2,
  orbits (1, 2, 2, 2)), matching walk49's verdict D7 (dihedral defect Δ₇ = 2). So the least degree is forced by
  the dihedral and the non-dihedral quotients alike: nothing of degree ≤ 6 sees that Γ ≠ H_Σ.

**Result (computed, two independent programs + line checker):** there are non-free Γ(P) with d(P) = 7, already at
V = 4 (in B³'s class, not a candidate's). Round 49's lead ("the least certificate degree is ≤ 5 on everything
tested") does not extend: no bound d(P) ≤ 5 or ≤ 6 holds for all P, even at V = 4.

### 3.3 d(P) on complete regions (computed)

`cdeg51 --stopfirst 1` (exhaustive per degree; stops at the least d with a certificate) on whole regions:

| region (all moves, tw unrestricted) | classes | tw = 0 | free | non-free | d = 3 | d = 4 | d = 5 | d = 6 | d = 7 |
|---|---|---|---|---|---|---|---|---|---|
| B³: Bing's house, V ≤ 4 (Round 50 census) | 2,207 | 50 | 1,405 | 752 | 592 | 127 | 31 | 0 | **2** |
| R107small, V ≤ 11 | 147 | 0 | 0 | 147 | 129 | 9 | 9 | 0 | 0 |
| AK3, V ≤ 8 | 285 | 0 | 0 | 285 | 174 | 111 | 0 | 0 | 0 |
| C4, V ≤ 9 | 166 | 0 | 0 | 166 | 163 | 3 | 0 | 0 | 0 |
| U18asmall, V ≤ 11 | 388 | 0 | 0 | 388 | 388 | 0 | 0 | 0 | 0 |
| E562's new spines V = 19 … 13 (§1.3) | 7 | 0 | 0 | 7 | 5 | 2 | 0 | 0 | 0 |
| R107: the 15 classes outside 𝒬_{A₅} (§2.3) | 15 | 0 | 0 | 15 | 0 | 0 | 15 | 0 | 0 |

(B³ row: the 1,405 free classes have no certificate (Theorem D, Round 50), the 5 non-free cascade survivors have
d = 5 (A₅), the two D7 classes d = 7 (§3.2, GAP for d = 7); in the candidates' regions every class is non-free.)
So in the candidates' explored regions d(P) ≤ 5, with d = 5 only for 9 of R107's tw = 2 classes (A₅ / S₅,
Rounds 49–50) and for the 15 classes of §2.3 (image S₅).
**Open:** whether d is bounded on a candidate's class (a stable counterexample needs a certificate for every member,
Corollary S3, but not a bounded one), and any bound in terms of V; the two d = 7 classes show that a bound would have
to be at least 7 at V = 4. No class with d ≥ 6 was found in a candidate's class.

### 3.4 Lean: the covering identification

`lean/ACResearch/Round51/StableCover.lean` (namespace `ACResearch.Round51.StableCover`; self-contained, Mathlib only;
no `sorry`, no `native_decide`; `nice -n 5 lake env lean ACResearch/Round51/StableCover.lean`, 7 s, no warnings;
`#print axioms` for every main theorem). Round 49's `StableD` had the pullback count under "onto" with holonomies in
Sym(X); the identification of the components with orbits of ρ(Γ) and ρ(H_Σ) was not formal. Here walks carry
holonomies in an arbitrary group, so in Γ itself:

| theorem / definition | statement | axioms |
|---|---|---|
| `holSubgroup` | the holonomies of the closed walks at b₀ form a subgroup (inverse arcs) | – |
| `walkHol_map`, `holSubgroup_map` | for labels ρ(γ) (ρ: Γ →* M) the walks of the image labels are the images of Γ-walks; the holonomy subgroup of the image labels is `(holSubgroup).map ρ` | propext, Quot.sound |
| `comp_rel_iff` | (b₀, x), (b₀, y) lie in one component of the pullback iff x ∈ (holonomy subgroup)·y | propext, Classical.choice, Quot.sound |
| `compEquivOrbits` | **the covering identification**: for a connected graph, components of the pullback on N × X ≃ orbits of the holonomy subgroup at b₀ on X | propext, Classical.choice, Quot.sound |
| `card_comp_eq_card_orbits`, `card_comp_eq_card_orbits_map` | Nat.card (components) = Nat.card (orbits of ρ(H)), H the Γ-holonomy subgroup at b₀ | propext, Classical.choice, Quot.sound |
| `ne_top_of_cert` | the checker's conclusion: if closed walks of the singular graph at v₀ represent every γ ∈ Γ and the Σ-pullback has more components than the G-pullback, then H_Σ ≠ ⊤ (π₁(Σ) → Γ not onto) | propext, Classical.choice, Quot.sound |
| `exists_split_orbit` | H ≤ K ≤ Sym(X) with more H-orbits than K-orbits ⟹ some K-orbit is not an H-orbit (every certificate contains a transitive one; §3.1) | propext, Classical.choice, Quot.sound |

With Round 49's `not_onto_of_cert` this makes the combinatorial part of Round 48's certificates formal: the only
non-formal inputs are that the two graphs and their labels are those read off P (Round 48 §1, the face tracer, and
that π₁(G, v₀) → Γ is onto, i.e. Γ is presented on the non-tree edges) and Theorem D's topological direction.

## 4. Files and reproduction

All commands: `bash experiments/round51_stable_runs.sh STEP S` (STEP = build, f8, e562, e562verify, v20, qfix,
r107c12, degree, mmcheck; heavy jobs under `nice -n 10`, `ulimit -v 3000000`, one at a time).

Programs (new):
* `experiments/round51_stable_down.cpp` — `down51`: Round 35's move engine with a packed exact store, `--order V`,
  path output, component dump (§1.1);
* `experiments/round51_stable_concat.py` — joins descent segments into one path, joints checked by canonical form
  (§1.3);
* `experiments/round51_stable_qfix.cpp` — `qfix51`: exact 𝒬_{A₅} / 𝒬_{S₅} membership by constraint search with
  boundary propagation, BCERT output (§2.1);
* `experiments/round51_stable_gq.py` — GAP `GQuotients` onto A₅ and S₅ with boundary images (third check, §2.3);
* `experiments/round51_stable_degree.py` — GAP low-index subgroups: least certificate degree, BCERT output (§3.1);
* `experiments/round51_stable_cdeg.cpp` — `cdeg51`: certificates of every degree 2…6 by Round 49's exhaustive test
  (§3.1);
* `experiments/round51_stable_qa5.py` — a first GAP version of the 𝒬_{A₅} test (low-index subgroups containing
  H_Σ); too slow (minutes per class), **not used for any result**;
* `experiments/round51_stable_runs.sh` — every command.

Lean: `lean/ACResearch/Round51/StableCover.lean` (§3.4).

Results: `results/round51_stable_down.txt` (every search summary of §1), `results/round51_stable_e562_verify.txt`
(the whole-path verification), `results/round51_stable_e562_spines.txt` (the seven new E562 spines, slot encoding,
canonical codes, walk49 and cdeg51 verdicts), `results/round51_stable_qfix.txt` (§2: validation, per-class
verdicts, the 15 classes outside 𝒬_{A₅} with the quot50, GAP, walk49 and cdeg51 checks, line-checker output),
`results/round51_stable_qfix_bing.txt.gz` and `results/round51_stable_qfix_r107c12.txt.gz` (per-class qfix51 lines
for B³'s region and R107's cap-12 component), `results/round51_stable_degree.txt` (§3.2: GAP, cdeg51, checker),
`results/round51_stable_cdeg.txt` (§3.3: per-class least degrees), `results/round51_stable_lean.txt` (§3.4).

Certificates: `certificates/round51_stable_e562_desc.path` (103 moves, E562small (20) → E562v13 (13)),
`certificates/round51_stable_deg7_bcert.txt` (the two degree-7 certificates), `certificates/round51_stable_qfix_bcert.txt.gz`
(4,080 lines: every A₅ / S₅ witness of §2.2 and §2.3 and the 15 degree-5 certificates of §2.3) and
`certificates/round51_stable_qfix_r107c12_bcert.txt.gz` (25,329 lines: the A₅ witnesses of R107's cap-12 component);
check with `python3 -B experiments/round48_stable_bcheck.py FILE` after `gunzip` (all accepted).

## 5. Leads for Round 52

1. **Continue E562's descent (the most promising elimination route).** E562's class now has a 13-vertex spine;
   an elimination needs V ≤ 6 (Fagan–Qiu–Wang), tw = 0 or a free member. E562v13 is locally minimal at slack 2
   (2,237,261 classes); the slack-3 component (cap 16) is probably of order 10⁸ classes (extrapolating 15,360 →
   2,237,261 from slack 1 to 2; heuristic) and needs a disk-backed store or a
   bidirectional/beam search ordered by (V, tw) — the 120 tw = 2 classes at V = 15 of the slack-2 component are
   natural seeds. The same height-2-barrier-then-easy-descent pattern (V20a 13 → 11 in Round 50, E562 20 → 13 here)
   suggests running order-V slack-3 searches from every other locally minimal spine (F8small: slack 2 exhausted
   here; AK3, C4, R107, U18a, V20c, V22, R137 at slack 3).
2. **S₅ on R107's class (§2.3–2.4).** A₅ fails on 15 classes (V = 12, tw = 3) of R107's V ≤ 12 component, which
   are in 𝒬_{S₅}. Test 𝒬_{S₅} on the whole 26,479-class component (qfix51 `--groups S5`; about ten times the A₅
   time) and on the 1,135 classes with tw ≥ 10 not reached here. If S₅ holds, test witness transport along the
   N-edges of the region (§2.4); if it fails somewhere, neither A₅ nor S₅ is a quotient type of R107's class.
3. **The degree of certificates.** d(P) = 7 occurs at V = 4 for tw = 2 (§3.2); is d unbounded on tw = 2 classes
   (Γ = ⟨a, b, t | a², b², w⟩ with only dihedral small quotients)? On candidates' regions d ≤ 5 so far: run cdeg51
   on R107's 26,479-class V ≤ 12 component to look for d ≥ 6 in a candidate's class; and formalise Theorem D's
   topological direction, the last non-formal input of the certificate pipeline (§3.4).
