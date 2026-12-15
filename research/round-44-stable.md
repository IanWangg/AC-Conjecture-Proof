# Round 44 — `stable` track: closed twist bands around C4 (`tw ≤ 4`, cap 12) and R107 (`tw ≤ 3`, cap 14), homeomorphic orbifolds give 3-deformations (hyperbolic volumes of every `tw = 2` type), V = 6 census parts 20–73, and π-angle structures for Conjecture 4.1

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

## Summary

1. **Bands (Q1, computed bounds).** C4's `tw ≤ 3` band at cap 12 is closed (255,689 classes, Round 43's M1t
   reproduced), and so is its **`tw ≤ 4` band: 2,807,708 classes, closed at cap 12**, no class with `tw ≤ 1`, no escape
   among its 933,254 classes with `tw ≤ 3`. The `tw ≤ 3` band is not isolated inside it: 48,080 distinct `tw = 4`
   bridges (the first two moves from the roots; replayed) lead to 677,565 further `tw ≤ 3` classes, all inside the same
   finite closure. R107's (1,696, Φ₁₀) classes: **the `tw ≤ 3` band is closed at cap 14** (1,027,237 classes; Round 43
   had 707,780 of them), no escape, no meeting with B³'s type-1,696 classes or their V = 13 lifts. So every cap-12
   (cap-14) path from C4 (R107) to an untwisted class, a greedy-free `tw ≤ 3` class or B³'s matching types passes through
   `tw ≥ 5` (`tw ≥ 4`). Bounds, not separations.
2. **Orbifolds (Q2).** Proposition 2.1 (proved): if `O(P) ≅ O(Q)` then P and Q 3-deform into each other. The dual
   triangulation `T(P)` lifts to an ideal triangulation of the double cover `M̃(P)` (Lemma 2.2), giving the volume bound
   `vol M̃ ≤ 2V v₃` (Lemma 2.3). Computed (SnapPy/Regina, numerical): every C4 and R107 `tw = 2` type has hyperbolic
   `M̃` (volumes 14.70–18.02 and 17.82–21.50, one volume per type), while B³'s cap-6 `tw = 2` classes have volume ≤ 10.06
   or no hyperbolic structure; in particular the "matching" types (C4's (1,456, Φ₆), R107's (1,696, Φ₁₀)) are different
   orbifolds from B³'s types 1,456 and 1,696. The geometry of `M̃` changes along N-moves inside B³'s class, so it is a
   T-invariant, **not a 3-deformation invariant; no invariant survives.** In the closed bands (§2.5) the `tw = 2`
   classes have 5 (C4) resp. 3 (R107) volumes, including a **new C4 type** (A₅ count 1,576, κ = (76, 76), volume
   20.033); C4's types s, s₈ and R107's core type 1,816 are absent, so they are reached only through `tw ≥ 5` (`tw ≥ 4`).
3. **Conjecture 4.1 (Q3).** Lemma 3.1 (proved): T^{±1} and N^{-1} moves whose flipped cells end up untwisted preserve
   freeness, so a minimal counterexample has no such path to a smaller all-twisted class; computed: for V ≤ 4 such paths
   exist only for Round 43's 6 classes (search exhaustive up to `V(P) + 3`), so the induction still does not close.
   A new computed dichotomy (§3.3): **every** known all-twisted contractible class with V ≤ 6 (1,931 + 3,824)
   admits a "π-angle structure" on `T(P)` and **none** of 2,775 certified free classes (2,721 with `tw` 2–6 and
   V 5–7, 54 with `tw = 2` from B³'s sample) does; the converse fails (non-free classes without one exist); for all-twisted P, freeness ⇔
   `M̃(P)` is a handlebody (proved), so a proof that π-angle structures obstruct handlebodies would reduce Conjecture 4.1
   to an LP feasibility statement (open). V = 6 census (§3.2): parts 20–73 give 2,512 classes (2,381 new;
   3,824 known), **all certified non-free and all certified to 3-deform to a point**.


Labels: **Lean**, **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**,
**external**, **open**. Scratch directory `S=/tmp/claude-0/s/481689775154/scratchpad/stable44`. Notation as in
[round-43-stable](round-43-stable.md): P a special polyhedron with V vertices, `tw` twisted cells,
`Γ(P) = ⟨non-tree edges | untwisted cell words, (twisted cell words)²⟩`, "free" means `Γ ≅ (ℤ/2)^{*tw}`, `O(P)` the
orbifold (ordinary 2-handles on untwisted cells, orbifold handles with a `cone(RP²)` point on twisted ones), `M̃(P)`
its orientation double cover with deck involution ι (`π₁(M̃) = ker w`), "type" of a `tw = 2` class = (`|Hom(Γ, A₅)|`,
F) as in Rounds 41–43.

## 1. Twist bands and best-first searches (Q1)

### 1.1 Engine and validation (computed)

`experiments/round44_stable_band.cpp` (`band44`) reuses Round 43's `meet43` store (packed canonical codes, Round 35's
moves T^{±1}, N^{±1}, L̃^{±1} and canonical form; the file is compiled together with `round43_stable_meet.cpp`, whose
`main` is renamed by `sed` in part `build`). Modes:

* `band ALT CAP MOVES --twmax K [--ref REF --reftw R]`: breadth-first closure of the roots among classes with
  `V ≤ CAP` and `tw ≤ K`. Every class with `tw ≤ residtw` is tested for an **escape** (untwisted, or Round 39's greedy
  residual 0, i.e. free); every class is compared with the target set (**meeting**). With a reference set (the closed
  `tw ≤ R` band), a class with `tw ≤ R` that is not in it is **new**; a new class whose BFS parent is old and has
  `tw > R` is an **entry**, and that parent is a **bridge**; a new class with an old parent of `tw ≤ R` would show that
  the reference is not closed (**direct**, must be 0). Status EXHAUSTED (closed: every neighbour within the cap and the
  band was stored), BUDGET (stored-class budget or time limit) or HIT. Escape, meeting and entry paths are written in
  Round 43's path format.
* `best ... --key resid`: best-first search, priority (greedy residual, `tw`, V) for `tw ≤ residtw`, the others last.
* `fp LT`: the T-invariant fingerprint (`tw`, `|Hom(Γ, A₅)|`, sorted κ) of Round 43 §2.4.
* `glue LT`: the gluing data of `T(P)` for §2; `gdescent` for §3.

*Validation.* Round 41's X* (`(5, 5)`, outside B³'s cap-6 component): `band` at cap 6 is EXHAUSTED with 17 classes,
(V, tw) = (5, 5): 1, (6, 4): 9, (6, 5): 7 (Round 41's count); at cap 7 it escapes at length 6 to a free `(7, 3)` class,
and `python3 -B experiments/round43_stable_pathcheck.py val/escape_xs7_1.txt --start X*` replays the path
(`T T Tinv T Ninv N`, start (`tw` 5, V 5), end (`tw` 3, V 7)), 0 accepted under `--negctl`. The `tw ≤ 3` run B3 below
reproduces Round 43's M1t exactly (with Round 43's own `meet43` as the independent count).

### 1.2 C4: the `tw ≤ 3` band and the `tw ≤ 4` band (computed)

`bash experiments/round44_stable_runs.sh S band` (outputs: `results/round44_stable_band.txt`).

**B3 (`tw ≤ 3`, cap 12, moves T^{±1}, N^{±1}; roots: C4's 32 (1,456, Φ₆) classes).** EXHAUSTED after 39 layers with
**255,689 classes** — (V, tw) = (8, 3): 2, (9, 2): 1, (9, 3): 45, (10, 2): 50, (10, 3): 866, (11, 2): 1,548,
(11, 3): 16,131, (12, 2): 25,679, (12, 3): 211,367 — no escape (least greedy residual 21 at (12, 2), 22 at `tw = 3`),
106 s. This is Round 43's M1t class for class (independent count: Round 43's `meet43 meet … --twset 0,1,2,3`). The
closure is dumped (`band/c4_tw3.lt`) and is the reference set of B4. *Independent spot check of closedness*
(`experiments/round44_stable_closurecheck.py`, part `closurecheck`: Round 32's Python moves — T, N forward with all slot
orderings, T^{-1}, N^{-1} by pattern matching — and canonical form, no C++): for 100 random classes of the dump, **all
4,544 neighbours with V ≤ 12 and `tw ≤ 3` are in the dump (0 missing)**; 53,104 neighbours lie outside the band
(V = 13 or `tw ≥ 4`). Most classes have V = 12, where only T^{-1}, N^{-1} stay inside the cap, so the check was repeated
on 30 random classes with V ≤ 11 (forward moves included): **7,904 neighbours, all in the dump**. Negative controls:
with cap 13 the check reports 5,592 missing neighbours for 20 sampled classes (the band's V = 13 frontier), and with
`tw ≤ 4` on 10 classes with V ≤ 11 it reports 408 missing (the `tw = 4` frontier). (With `tw ≤ 4` on 20 classes of
the whole dump it reports none: those classes, mostly V = 12, have no `tw = 4` neighbour inside the cap, so that
variant is not a control.)

**B4 (`tw ≤ 4`, same cap, roots and moves; reference: B3's closure).** **EXHAUSTED: the `tw ≤ 4` band is closed at
cap 12**, with **2,807,708 classes** after 61 layers (959 s):

| V | tw = 2 | tw = 3 | tw = 4 |
|---|---|---|---|
| 8 | – | 2 | 5 |
| 9 | 7 | 80 | 158 |
| 10 | 384 | 2,152 | 4,739 |
| 11 | 9,163 | 48,320 | 115,761 |
| 12 | 134,396 | 738,750 | 1,753,791 |

No class with `tw ≤ 1`; no escape among its 933,254 classes with `tw ≤ 3` (none untwisted, none greedy-free; least
greedy residual 20, at (V, tw) = (9, 2), (10, 2), (11, 2), (11, 3), (12, 2), (12, 3) — below the closed `tw ≤ 3` band's
21/22, so the new regions are "closer" to free by this measure, but nowhere near 0); `tw = 4` classes were not tested for freeness. (The meeting test
against B³'s 7,824 type-1,456 classes is vacuous here: they have V ≤ 6 and the band has V ≥ 8.)

*Bridges.* The `tw ≤ 3` part of the band is **677,565 classes larger than the closed `tw ≤ 3` band**: (V, tw) =
(9, 2): 6, (9, 3): 35, (10, 2): 334, (10, 3): 1,286, (11, 2): 7,615, (11, 3): 32,189, (12, 2): 108,717,
(12, 3): 527,383 new classes, entered 114,308 times (BFS entries) through **48,080 distinct `tw = 4` bridges**
((V, tw) = (8, 4): 5, (9, 4): 73, (10, 4): 2,107, (11, 4): 43,575, (12, 4): 2,320); "direct" = 0, i.e. no new class is
adjacent to the reference band through a `tw ≤ 3` class (the consistency check that B3's closure is closed). The first
bridges are 2 moves from the roots: `python3 -B experiments/round43_stable_pathcheck.py band/paths/entry_B4_1.txt`
replays `Ninv N N` from a root (`tw` 2, V 11) through a (11, 4) bridge to a new (12, 3) class; 20 entry paths are
replayed (all accepted, 0 under `--negctl`). So the closed `tw ≤ 3` band of Round 43 is not an isolated island: it is
one of many `tw ≤ 3` regions glued by `tw = 4` classes, and the union of all of them reachable through `tw ≤ 4` is
again finite at cap 12. *Spot check* (`round44_stable_closurecheck.py` on B4's `tw ≤ 3` part = B3's dump ∪ the
677,565 new classes): for 100 random classes with V ≤ 11, **all 26,236 neighbours with V ≤ 12 and `tw ≤ 3` are in
it** (0 missing); control: with `tw ≤ 4`, 10 classes show 280 missing neighbours (the `tw = 4` classes, not dumped).
The `tw = 4` classes themselves were not dumped (1.87 × 10⁶ classes), so their closedness has no independent check.

**Meaning (computed bound, not a separation).** Every move path at cap 12 from C4's (1,456, Φ₆) classes to an untwisted
class, to a greedy-free class with `tw ≤ 3`, or to B³'s type-1,456 classes (which have V ≤ 6 < 8) **passes through a
class with `tw ≥ 5`** (with Round 43's caveat: one engine, Round 35's move code and canonical form; B3 reproduces
Round 43's independent count, B4 has no independent recount, only the Python spot checks of its `tw ≤ 3` part above).

### 1.3 R107: the `tw ≤ 3` bands of the (1,696, Φ₁₀) classes and of the 736 corridor (computed)

**R3 (`tw ≤ 3`, cap 14, moves T^{±1}, N^{±1}; roots: R107's three (1,696, Φ₁₀) classes; targets: B³'s 1,127 type-1,696
classes and their 1,127 T-lifts to V = 13, as in Round 43's M3t).** **EXHAUSTED: the band is closed at cap 14**, with
**1,027,237 classes** after 41 layers (692 s): (V, tw) = (10, 3): 1, (11, 2): 25, (11, 3): 59, (12, 2): 977,
(12, 3): 1,453, (13, 2): 25,053, (13, 3): 35,234, (14, 2): 402,418, (14, 3): 562,017. No class with `tw ≤ 1`, no
escape (least greedy residual 26 at `tw = 2`, 26–28 at `tw = 3`), **no meeting** with the 2,254 targets (here the test
is not vacuous: the lifted targets have V = 13). Round 43's M3t had reached 707,780 of these classes (layers 0–25)
before its time limit; the closure adds layers 26–40 (the last six have 168, 2,907, 66, 1,187, 8 and 164 classes).

**Meaning (computed bound).** Every move path at cap 14 from R107's (1,696, Φ₁₀) classes to an untwisted class, a
greedy-free `tw ≤ 3` class, or one of B³'s type-1,696 classes or their V = 13 lifts, passes through a class with
`tw ≥ 4` — the same statement as Round 43's for C4 at `tw ≤ 3`, now for both candidates.

**R3c (`tw ≤ 3`, cap 14; roots: the 26 classes of type 736 at the end of Round 43's corridor).** EXHAUSTED with only
**6,983 classes** (11 layers, 4 s): (V, tw) = (12, 2): 10, (13, 2): 385, (14, 2): 6,504, (14, 3): 84; no escape (least
greedy residual 24 at (14, 2)), no meeting. Since a closure is a whole component of the `tw ≤ 3` part of the cap-14
move graph and R3's closure is 147 times larger, **the corridor's `tw ≤ 3` component is a different, small component**:
inside R107small's cap-14 component the 736 classes are separated from the (1,696, Φ₁₀) classes by `tw ≥ 4` classes
(computed).

### 1.4 Best-first searches by residual (computed)

`bash experiments/round44_stable_runs.sh S best`: best-first search over T^{±1}, N^{±1} with priority (greedy residual,
`tw`, V) for classes with `tw ≤ 5` (every such class is tested for an escape), all `tw ≤ 15` allowed, 240 s each.
(The instructions' ordering by the T-invariant fingerprint (`|Hom(Γ, A₅)|`, κ) was implemented as key `novel`
— unseen fingerprints first — but a `tw = 3` fingerprint costs about 1 s and a `tw = 2` one 80 ms, so a fingerprint-led
search sees only a few thousand classes; with the closed bands of §1.2–1.3 it would re-explore known ground, so the
residual key was run instead.)

* **Cres** (C4's 32 (1,456, Φ₆) classes, cap 12): budget reached after 409,600 expansions (1,686,531 classes stored,
  depth 130, `tw` up to 12): **no escape** among 796,770 tested classes; the least residual stays at **21** ((12, 2))
  and 22 for `tw` 3–5 — the residual landscape around C4 is a plateau that best-first search does not descend (the
  `tw ≤ 4` band of §1.2 contains residual-20 classes that this search did not reach in its budget).

* **Rres** (R107's three (1,696, Φ₁₀) classes, cap 14): budget reached after 262,144 expansions (1,493,027 stored,
  depth 118): **no escape** among 651,489 tested classes; least residual **25** (at `tw` 4 and 5; 26 at `tw` 2–3, as in
  the closed band R3).

Neither search descends in the greedy residual: they stall at 21 (C4) and 25 (R107), far from an escape (0). (Computed; budgets, not
bounds — a best-first search proves nothing beyond "no escape among the classes it stored".)

## 2. The double cover as an ideal triangulation; homeomorphic orbifolds (Q2)

### 2.1 Homeomorphic orbifolds give 3-deformations (proved)

**Proposition 2.1 (proved, modulo standard PL facts).** Let P, Q be special polyhedra (any twisting). If the orbifolds
`O(P)` and `O(Q)` are homeomorphic — equivalently, the underlying polyhedra `|O(P)|`, `|O(Q)|` are PL homeomorphic
(the cone points are exactly the non-manifold interior points, so they correspond) — then P and Q are 3-deformation
equivalent. In particular, if some member P of a candidate's class has `O(P) ≅ O(Q)` for a member Q of B³'s class,
the candidate 3-deforms to a point (it is stably AC-trivial).

*Proof.* By round-35-stable Lemma 1.2(a), `|O(P)|` collapses onto P: there is a triangulation `K_P` of `|O(P)|` with
P (subdivided) a subcomplex and `K_P ↘ P`; likewise `K_Q ↘ Q`. A PL homeomorphism `h: |O(P)| → |O(Q)|` is a
simplicial isomorphism `K_P′ → K_Q′` of subdivisions. Collapses survive subdivision (Whitehead: if `K ↘ L` then
`K′ ↘ L′` for every subdivision `K′` of K and the induced subdivision `L′` of L), and a subdivision of a 2-complex is a
3-deformation (stellar moves) [external, standard: J. H. C. Whitehead, *Simplicial spaces, nuclei and m-groups* (1939);
Hog-Angeloni–Metzler, *Geometric aspects of two-dimensional complexes*, in: Two-dimensional homotopy and
combinatorial group theory, LMS LN 197, Ch. I]. Hence `P ~₃ P′ ↗ K_P′ ≅ K_Q′ ↘ Q′ ~₃ Q`, through complexes of
dimension ≤ 3. ∎

This is how round-35/36 use `P ↗ O(P) ↘ pt` for free P (`O(P) ≅ ♮^k cone RP²`, which is collapsible); Proposition 2.1
says that *any* coincidence of orbifolds, not only with a free one, is a 3-deformation. It turns "meeting B³'s class"
into a much coarser test than meeting a class of the move graph: T-classes are strictly finer than orbifolds
(round-36-orbifold Theorem 3.1, round-43-stable §1.2), and every orbifold has infinitely many special spines.
For `tw = 2` the orbifold is determined by `(M̃, ι)`, and `M̃` is a 3-manifold with one torus boundary component
(round-42-stable Theorem 2.1), so hyperbolic geometry can decide coincidences.

### 2.2 The dual triangulation and the volume bound (proved; computed checks)

**Lemma 2.2 (proved in outline; computed checks).** Let `T(P)` be the pseudo-triangulation dual to P: one tetrahedron
per vertex v, face a of tetrahedron v (opposite its vertex a) for the end a of v, the edge of P joining end a of v to
end b of w glued as face a of v to face b of w by the label map of P (completed by `a ↦ b`); the corner `{a, b}` of v is
the tetrahedron edge `{0,1,2,3} − {a, b}`, and the 2-cells of P are the edges of `T(P)`. Then
`|T(P)| − (vertices) ≅ int O(P)` with the cone point of a twisted cell at the midpoint of its dual edge, which `T(P)`
identifies with itself in reverse; and the orientable double cover `T̃(P)` (2V tetrahedra) is an ideal triangulation
of `int M̃(P)`.

*Proof (outline).* `O(P)` is the mapping cylinder of `∂O(P) → P` (round-35-stable Lemma 1.2), so `O(P) − P ≅
∂O(P) × [0, 1)` and P is a special spine of `O(P)` in Matveev's sense; the duality between special spines and ideal
triangulations [external: Matveev, *Algorithmic topology and classification of 3-manifolds*, §1.1] is local at the
vertices and edges of P, where O(P) is a manifold, and gives `T(P)`. Along a twisted cell f the orbifold handle is
`D² × [0,1]/((z,0) ∼ (−z,0))`; the dual edge (the arc `{0} × [0, 1]` doubled) is folded at the cone point `(0, 0)`, i.e.
the edge is identified with itself in reverse. The loop around a twisted cell is orientation-reversing (`w(∂f) = 1`),
around an untwisted one orientation-preserving, so the orientable double cover of `T(P)` lifts every twisted cell to one
edge (a valid edge: two half-turns compose to the identity) and every untwisted cell to two edges: it is the
triangulation dual to `P̃` (round-42-stable), an ideal triangulation of `int M̃(P)`. ∎

*Computed checks* (`experiments/round44_stable_orbcover.py`, Regina 7.4 builds `T(P)` from `band44 glue`, and its
`makeDoubleCover`; SnapPy 3.3.2 reads the isomorphism signature): on every `tw = 2` class processed (§2.3), `T(P)` is
non-orientable with exactly **2 invalid edges** (= the two twisted cells), and `T̃(P)` is valid with **one vertex whose
link is a torus** and `H₁ = ℤ` (round-42-stable Theorem 2.1 predicts genus `tw − 1 = 1` and `H₁ = ℤ ⊕` odd torsion). Independent of
Rounds 41–42's Fox calculus: the 2-fold cyclic cover of `M̃` has `H₁ = ℤ ⊕ (ℤ/3)²` for C4's (1,456, Φ₆) classes
(`|Φ₆(−1)| = 3`) and `ℤ ⊕ (ℤ/5)²` for R107's (1,696, Φ₁₀) classes (`|Φ₁₀(−1)| = 5`), exactly Round 41's GAP values of
`H₁(Γ′)`; the 3-fold cyclic covers give `ℤ ⊕ (ℤ/2)⁴` and `ℤ` (`|Res(Φ₆, Φ₃)|² = 16`, `Res(Φ₁₀, Φ₃) = ±1`).

**Lemma 2.3 (volume bound; proved, external input: straightening).** If `int M̃(P)` (`tw(P) = 2`) carries a complete
hyperbolic metric of finite volume, then `vol M̃(P) ≤ 2 V(P) · v₃` (`v₃ = 1.01494…`, the regular ideal tetrahedron).
Hence every special polyhedron Q with `O(Q) ≅ O(P)` has `V(Q) ≥ vol M̃(P) / (2 v₃)`.

*Proof.* `T̃(P)` is an ideal triangulation of `int M̃(P)` with 2V tetrahedra (Lemma 2.2); straightening its tetrahedra
to ideal geodesic simplices gives a degree-one cover of M̃ by 2V simplices of volume ≤ v₃ [external: Thurston's notes,
Ch. 6; standard]. If `O(Q) ≅ O(P)` then `M̃(Q) ≅ M̃(P)` and the same bound applies to Q. ∎

### 2.3 Every `tw = 2` type, geometrically (computed)

`python3 -I experiments/round44_stable_orbcover.py GLUE --pylib $S/pylib` on samples of B³'s nine types (Round 41's
counts, cap-6 component), C4's five module types (Round 42's cap-11 sample) and R107small's eight count types (Round 42's
cap-13 component). Numerical (SnapPy without Sage has no verified arithmetic): "hyperbolic" means a geometric solution
(all tetrahedra positively oriented, or a solution with some negatively oriented tetrahedra and the same volume),
"degenerate" means SnapPy found no hyperbolic structure.

| set | classes sampled | `M̃`: solution, volume |
|---|---|---|
| B³ 256 (free value of the A₅ count) | 6 | degenerate (free: solid torus) |
| B³ 496 | 1 | hyperbolic, **10.0551095923** |
| B³ 616 | 6 | hyperbolic, **7.3277247534** (= 2 v_oct) |
| B³ 856 | 2 | degenerate, 5.65624… (= 2 vol(5₂): heuristically `5₂ # 5₂*`) |
| B³ 1,096 | 5 | degenerate, 4.05977… (= 2 vol(4₁): heuristically `4₁ # 4₁*`) |
| B³ 1,216 | 1 | hyperbolic, **8.8485976139** |
| B³ 1,456 / 1,696 / 2,296 | 6 / 6 / 3 | degenerate, volume ≈ 0 (heuristically `3₁ # 3₁*`, `5₁ # 5₁*`, `T(3,5) # T(3,5)*`) |
| C4 Φ₁₀ (2,056) / Φ₁₂ (1,576) | 6 / 6 | hyperbolic, **14.6996925313** / **15.5673143152** |
| C4 (1,456, Φ₆) / (1,696, Φ₆) | 3 / 2 | hyperbolic, **16.9127442720** / **16.6781599123** |
| C4 s (1,336) / s₈ (1,456) | 5 / 5 | hyperbolic, **18.0231501031** / **17.1485149410** |
| R107 1,816 (F = 1, the core type) | 6 | hyperbolic, **17.8207610066** |
| R107 1,216 / 976 / 2,416 / 736 | 6 / 6 / 6 / 3 | hyperbolic, 19.0234848325 / 19.3902275320 / 20.0451709802 / 19.6670395245 |
| R107 (1,696, Φ₁₀) / 1,336 / 2,056 | 1 + 3 (R3's roots) / 1 / 1 | hyperbolic, **21.4961552706** / 21.1512048930 / 20.8369856099 |

Observations (computed): within every sampled type all classes give the same volume (T preserves `O(P)`, hence `M̃`);
the isometry signatures of C4's six sampled (1,456, Φ₆) classes coincide, as do those of R107's three (1,696, Φ₁₀)
classes (symmetry group of the C4 one: `ℤ/2 ⊕ ℤ/2`).

**Consequences.**
1. *The matching types are different orbifolds.* C4's (1,456, Φ₆) classes (hyperbolic `M̃`, volume 16.913) and B³'s
   type-1,456 classes (no hyperbolic structure; heuristically the square-knot exterior) have non-homeomorphic `M̃`, so
   their orbifolds differ; likewise R107's (1,696, Φ₁₀) classes (21.496) and B³'s type 1,696 (degenerate). This is a
   T-invariant separation *at the level of orbifolds*, strictly coarser than King's normal form (round-42-stable §2.3):
   these classes are not even spines of the same orbifold. (Computed, numerical.)
2. *No orbifold coincidence with B³'s cap-6 component is possible for these types* (Lemma 2.3, numerical volumes): a
   B³ class with `V ≤ 6` has `vol M̃ ≤ 12 v₃ = 12.179`, below every candidate volume in the table; a coincidence needs a
   member of B³'s class with at least `⌈vol / 2v₃⌉` vertices (C4's Φ₆ type: 9; R107's Φ₁₀ type: 11).
3. *Not a 3-deformation invariant* (calibration): inside B³'s class, `M̃` of `tw = 2` members is a solid torus (free
   members), a manifold for which SnapPy finds no hyperbolic structure (several; heuristically graph manifolds), or
   hyperbolic of volume 7.33, 8.85 or 10.06 — the geometry of `M̃` changes along N-passages exactly
   like the A₅ count and the module.

### 2.4 Scans of the three components (computed)

`bash experiments/round44_stable_runs.sh S orbscan` (data: `results/round44_stable_orbifold_volumes.txt.gz`, one line
per class: name, V, solution type, volume, `H₁(M̃)`). Every processed class has `T(P)` with exactly two invalid edges
and a valid one-cusped double cover with `H₁ = ℤ`.

| component (Rounds 41–42 dumps) | classes processed | volumes of `M̃` found (number of classes) |
|---|---|---|
| C4, cap 11, `tw = 2` (every 4th of 8,268) | 2,067 | 14.69969 (957), 15.56731 (643), 16.67816 (192), 16.91274 (118), 17.14851 (71), 18.02315 (86) |
| R107small, cap 13, `tw = 2` (every 80th of 65,957) | 825 | 17.82076 (456), 19.02348 (239), 19.39023 (86), 19.66704 (5), 20.04517 (39) |
| B³, cap 6, `tw = 2` (every 20th of 11,590) | 580 | none hyperbolic except 7.32772 (55, A₅ count 616) and 8.84860 (2, count 1,216); 4.05977 (11, count 1,096) and 5.65624 (2, count 856) as degenerate solutions; counts 256 / 1,456 / 1,696 / 2,296 (66 / 380 / 57 / 7): no hyperbolic structure |

(18 R107 and 5 B³ classes gave SnapPy solutions with degenerate tetrahedra but the same volume to within 10⁻⁶; within each
C4 value the spread is 0 to 10 digits, within each R107 value at most 6.3 × 10⁻⁷.) So in the
processed samples the six C4 volumes are exactly the six Round 42 types (one volume per type), the smallest candidate
volume is 14.69969 (C4) and 17.82076 (R107), and the largest B³ volume at `V ≤ 6` is 10.05511 (the rare type 496,
§2.3). By Lemma 2.3 an orbifold coincidence between a sampled C4 (R107) class and a member of B³'s class needs that
member to have at least 8 (9) vertices. Each value is a numerical invariant of `M̃`, hence of `O(P)`, and so of the T-class
(T preserves O(P)); the scans are consistent with "volume determines the type" on both candidate components.

**What this does and does not give (Q2).** The geometric invariants of `M̃(P)` (hyperbolic or not, volume, isometry
signature) are invariants of `O(P)`, i.e. of T-moves; Proposition 2.1 makes *equality* of orbifolds a sufficient
condition for 3-deformation, never a necessary one. They are not invariant under N (consequence 3: inside B³'s
class `M̃` ranges over a solid torus, non-hyperbolic (heuristically graph) manifolds and hyperbolic manifolds of volumes
7.33, 8.85, 10.06), so no
3-deformation invariant comes out of `O(P)` or `M̃(P)` this way; the only use for disproof would be through an
invariant of the *pair* (orbifold, N-passages), which we do not have. **No invariant survives; nothing is claimed
beyond the T-level separation of consequence 1.**

### 2.5 The `tw = 2` classes of the closed bands (computed)

`bash experiments/round44_stable_runs.sh S orbband` (data: `results/round44_stable_orbband.txt.gz`): `M̃` for every 4th
of the 143,950 `tw = 2` classes of C4's closed `tw ≤ 4` band (35,988 classes) and every 11th of the 428,473 `tw = 2`
classes of R107's closed `tw ≤ 3` band (38,953), then the fingerprint of up to 3 classes per volume value.

| band | geometric solutions: volume (classes) | fingerprint (`|Hom(Γ, A₅)|`, κ) |
|---|---|---|
| C4, `tw ≤ 4`, cap 12 | 14.69969 (16,432), 15.56731 (10,405), 16.67816 (3,737), 16.91274 (3,121), **20.03327 (2)** | 2,056/(136,136); 1,576/(16,16); 1,696/(76,76); 1,456/(76,76); **1,576/(76,76)** |
| R107, `tw ≤ 3`, cap 14 | 19.02348 (29,510), 20.04517 (5,227), 21.49616 (238) | 1,216/(76,76); 2,416/(136,136); 1,696/(136,136) |

The remaining classes (C4: 2,291; R107: 3,978) gave SnapPy solutions with degenerate tetrahedra, almost all with these
same volumes to 10⁻² (the fingerprints of the samples agree); none has a volume below 14.4 (C4) or 18.4 (R107).

* **A new `tw = 2` type in C4's class**: `|Hom(Γ, A₅)| = 1,576` with κ = (76, 76) and volume 20.03327 (at V = 12),
  different from Round 42's Φ₁₂ type (1,576, κ = (16, 16), volume 15.567). (Computed; the sample is every 4th class;
  `round43_stable_kappacheck.py`, an independent Python count, gives A₅ = 1,576 and κ = [76, 76] for both classes.)
* **Types missing from the bands**: C4's band has no class of Round 42's types s and s₈ (volumes 18.023, 17.149), and
  R107's band none of the core type 1,816 (17.821), nor 976, 736, 1,336, 2,056. Since T preserves the type and the
  bands are closed, every cap-12 path from C4's (1,456, Φ₆) classes to an s or s₈ class passes through `tw ≥ 5`, and
  every cap-14 path from R107's (1,696, Φ₁₀) classes to the core type through `tw ≥ 4` (computed, modulo sampling:
  a type with fewer than about 4 resp. 11 classes in a band could be missed).
* No `tw = 2` class of either band has the volume of a B³ type at V ≤ 6 or lacks a hyperbolic structure in a way that
  resembles B³'s types (degenerate solutions here reproduce the hyperbolic volumes).

## 3. Conjecture 4.1 (Q3)

### 3.1 Freeness-preserving descent (proved) and its reach (computed)

Round 43's descent (Proposition 3.1/3.1′ there) only used N^{-1} moves *at the start*: an all-twisted P has no T^{-1}
and no L̃^{-1} move. Allowing T first enlarges the set of moves that carry freeness along.

**Lemma 3.1 (proved, from round-43-stable Proposition 3.1′ and round-36-orbifold Proposition 2.1(a)).** Call a move
between contractible special polyhedra *freeness-preserving* if it is T or T^{-1}, or an N^{-1} move `P = N_u Q ↦ Q`
such that every cell f of Q with an odd number `c_u(f)` of corners at u is untwisted in Q (in particular: no such
cell, "flip-free"). If P is free and `P ↦ Q` is freeness-preserving, then Q is free. Consequently, if a free all-twisted
P is joined by a sequence of freeness-preserving moves to an all-twisted Q with `V(Q) < V(P)`, then Q is a smaller
counterexample to Conjecture 4.1; **a minimal counterexample has no such path.**

*Proof.* T^{±1} preserve Γ and the number of twisted cells. For N^{-1}: by Proposition 2.1(a) of round-36-orbifold,
`tw_P(f) ≡ tw_Q(f) + c_u(f) (mod 2)` for the old cells and Δtw is odd; m = #{f : `c_u(f)` odd} is even, and the
hypothesis says that the m flipped cells are twisted in P, so the new bigon x is twisted (Δtw = [x twisted] + m is odd).
These are exactly the hypotheses of round-43-stable Proposition 3.1′ (P contractible and free, x twisted, every cell
with odd `c_u(f)` twisted in P), whose conclusion is that Q is free. ∎

The basic example of a new descent: T (V+1 vertices, tw = V+1), flip-free N^{-1} (V, V), T^{-1} (V−1, V): all-twisted
again with one vertex fewer, although P itself may have no flip-free N^{-1} move.

**Computed (`band44 gdescent`, part `gdescent`).** For every all-twisted contractible class P with `V ≤ 4` (Round 40's
census: 2 + 13 + 156 = 171 classes; V = 1 has none), breadth-first search over freeness-preserving moves with
`V ≤ V(P) + c`, goal: an all-twisted class with fewer vertices.

| moves | c = 1 | c = 2 | c = 3 |
|---|---|---|---|
| T^{±1}, flip-free N^{-1} | 6 found (all length 1), 165 closed without | same | same |
| states per closed search (mean / max) | 6.4 / 9 | 45.4 / 80 | 2,167.9 / 3,710 |

The 6 found are the 6 classes (V = 4) of round-43-stable with a flip-free all-twisted N^{-1} child; **none of the other
165 classes (V = 2: 2, V = 3: 13, V = 4: 150) reaches a smaller all-twisted class within `V(P) + 3`**, and every one of
these searches is exhaustive (the reachable set is finite and closed). So the extra moves do not close the induction at
small V either (computed; the engine is Round 35's move code, as in §1).

For all **1,931** all-twisted classes with V ≤ 5 at c = 1: 81 found (V = 4: 6, V = 5: 75, all of length 1 — exactly
Round 43's 81 classes with an all-twisted N^{-1} child), **1,850 closed searches without** (V = 2: 2, 3: 13, 4: 150,
5: 1,685; mean 8.4, max 11 states).

With flips allowed (N^{-1} steps whose flipped cells are untwisted in the child; `--flips 1`, V ≤ 4, c = 2, at most
30,000 states per class) the reachable sets grow much faster: 6 found (the same 6, length 1), 103 closed searches
without (V = 2: 2, 3: 13, 4: 88), and 62 classes with V = 4 stopped at the state budget (open).

### 3.2 The V = 6 census, parts 20–73 (computed, certificates)

Round 43's resumable driver (`experiments/round43_stable_census.sh`, Round 41's enumerator `--part R 500 10`) ran parts
20–73 this round (54 parts, 1.58 × 10⁹ search nodes, 19–100 s per part, 1,817 s in all); with Rounds 41 and 43 now
**74 of the 500 parts** are done. `experiments/round44_stable_q3an.sh` (Round 43's analysis, with the prover-failure
fallback automated) gives:

* 2,512 all-twisted contractible lines (2,507 contractible by Tietze, 5 undecided, all 5 proved trivial by GAP's coset
  enumeration, `round40_stable_census_gap.py`): **2,512 distinct classes, 2,381 of them new** (not among the 1,443 of
  Rounds 41/43), so **3,824 all-twisted contractible V = 6 classes are now known**.
* **All 2,512 are certified non-free** (`exact37 test … --kv4 8 --ka5 0 --ks4 7 --k3 9 --cert`: index 2: 1,887,
  index 3: 612, index 4: 13; greedy residual 12–26, median 19); `round37_stable_certcheck.py` accepts 2,512 of 2,512
  certificates, 0 under `--negctl`. **Conjecture 4.1 holds on all 3,824 known V = 6 classes.**
* 1,691 of the 2,512 are in B³'s cap-6 component (Round 39's certified `(6, 7)` codes). For the other 821, `reach41
  reach … 7` finds a path at cap 7 to a residual-0 class for every one (lengths 1: 442, 2: 80, 3: 260, 4: 16, 5: 17,
  6: 1, 7: 3, 9: 2; 22 s); the prover certifies the end classes free except for 2 (`tw = 4`), for whose start classes
  the move order `Ninv,N,Tinv,T` gives paths to certified free `tw = 5` classes. `round41_stable_q1check.py` accepts
  **821 of 821** PATH lines (0 under `--negctl`) and `round38_stable_freecheck.py` **795 of 795** FREECERTs (end classes
  with `tw` 1–6). These checks were re-run on the packaged repository files (below). So **every all-twisted contractible
  V = 6 class found so far (3,824) is non-free and 3-deforms to a point** (Rounds 41, 43, 44).
* The remaining 426 parts (about 4–5 CPU hours at 20–100 s per part) are **open**; the driver resumes them with
  `bash experiments/round43_stable_census.sh S 74 499 DEADLINE` (parts 0–73 need `.done` markers in `S/q3v6`).

### 3.3 π-angle structures on T(P): a computed dichotomy (computed; conjectured mechanism)

For a special polyhedron P, a **π-angle structure** on the dual triangulation `T(P)` (§2.2) assigns to every corner
(v, {a, b}) of P — i.e. to the tetrahedron edge `{0,1,2,3} − {a, b}` of tetrahedron v — an angle in [0, π] such that
(i) at every vertex t of every tetrahedron v (= end t of v) the three angles at the tetrahedron edges through t sum to at
most π (hyperideal vertices: the vertex link of `T̃(P)` has genus `tw − 1`), and (ii) around the edge of `T(P)` dual
to a cell f the angles sum to π if f is twisted (the edge is folded at its cone point, so a generic point of it sees
every incidence twice) and to 2π if f is untwisted. Lifted to `T̃(P)` this is a (semi-)angle structure with
hyperideal vertices on an ideal triangulation of `int M̃(P)`; *strict* means all inequalities strict.
`experiments/round44_stable_angles.py` decides existence by exact rational linear programming (maximise the common
slack s; STRICT if s > 0, NONSTRICT if only s = 0, NONE if infeasible; every returned point is re-checked exactly, and
every NONE verdict comes with a Farkas certificate — multipliers y ≥ 0 on the inequalities and z on the equations with
`yA + z A_eq ≥ 0` and `yb + z b_eq < 0`, read off the final phase-1 tableau — that is re-checked exactly, independently of
the simplex code; the cells and their twisting are recomputed in Python from the gluing data and agree with `band44` on
all classes).

**Computed.**
* All **1,931** all-twisted contractible classes with V ≤ 5 (Round 40's census) admit a π-angle structure: V = 2: 2
  NONSTRICT; V = 3: 13 NONSTRICT; V = 4: 140 NONSTRICT, 16 STRICT; V = 5: 1,681 NONSTRICT, 79 STRICT. None is NONE.
* All **3,824** known all-twisted contractible classes with V = 6 (Rounds 41, 43 and §3.2) admit one: 3,627 NONSTRICT,
  197 STRICT, none NONE.
* **None** of the **700** certified free classes of Rounds 41/43 with `tw ≥ 2` (FREECERT classes of the V = 6 census
  paths and 300 of Round 41's Q1 escapes; `(V, tw)` from (5, 2) to (7, 6)) admits one: all 700 are NONE. (Of the 700,
  425 have an untwisted monogon, which would need an angle 2π, and 147 more an untwisted bigon, which forces its two
  angles to π; the other 128 are infeasible for less local reasons; `--cells` output.)
* **None** of **2,021 further** certified free classes admits one: this round's census FREECERTs with `tw ≥ 2` (§3.2) and
  the rest of Round 41's Q1 FREECERTs with `tw ≥ 2`, minus the 700 above; (V, `tw`) = (5, 2): 602, (5, 3): 479,
  (5, 4): 169, (5, 5): 16, (6, 2): 22, (6, 3): 15, (6, 4): 51, (7, 2): 10, (7, 3): 86, (7, 4): 93, (7, 5): 148,
  (7, 6): 330 — all NONE (the twist counts recomputed in Python agree with the certificates' `k` and with `band44` on
  all 2,021; 1,526 have an untwisted monogon, 235 more an untwisted bigon, 260 neither).

* Calibration on B³'s cap-6 `tw = 2` sample (580 classes of §2.4; for `tw = 2` condition (i) forces every vertex
  triangle to sum to exactly π): of the 66 classes with the free value 256 of the A₅ count, 57 are NONE — 54 of them
  certified free by `round38_stable_freeproof.py`, 3 unproved — and **9 admit a π-angle structure, and all 9 are
  certified non-free** (`exact37 test …`, `round37_stable_certcheck.py` accepts 9 of 9). The 514 classes with other
  counts (non-free) split 232 with a structure, 282 NONE. So the converse fails: non-free does not imply a structure
  (for `tw = 2`).

**Summary of the data: no certified free class (700 + 2,021 + 54 = 2,775) has a π-angle structure; every all-twisted
contractible class with V ≤ 6 (5,755) has one.** (Computed; exact LP; every structure found and every Farkas
certificate of infeasibility is re-checked exactly.)

On 100 classes of C4's closed `tw ≤ 3` band (every 1,000th; `tw` 2–3, V 11–12; the `tw = 2` ones are non-free by
their A₅ counts) 90 admit a structure (25 strict) and 10 (V = 12, `tw = 3`) do not — again consistent with
"structure ⇒ non-free", and again the converse fails.

**Why this could matter (conjectured).** For an all-twisted contractible P, freeness is equivalent to `M̃(P)` being a
handlebody (genus V): if Γ is free, `O(P) ≅ ♮^{V+1} cone(RP²)` (round-36-orbifold Theorem 1.3′), whose orientation
double cover is a handlebody; conversely if `π₁(M̃) = ker w` is free, Γ is virtually free with all finite subgroups of
order ≤ 2; Γ modulo all its involutions is a quotient of `Γ/⟨⟨twisted cell words⟩⟩ = π₁(P) = 1`, so in a graph-of-groups
decomposition (Karrass–Pietrowski–Solitar) the underlying graph is a tree with vertex groups of order ≤ 2 and Γ is a
free product of copies of ℤ/2, and `H₁(Γ; F₂) = F₂^{V+1}` (all relators are squares) gives `(ℤ/2)^{*(V+1)}`
(proved, modulo the cited structure theorem). A handlebody is ∂-reducible. The standard mechanism by which angle structures
obstruct normal spheres and discs in the cusped case is the combinatorial Gauss–Bonnet identity `Σ_d a(d) = −2π χ(S)`
for normal surfaces [external: Lackenby, *Word hyperbolic Dehn surgery*, Invent. Math. (2000); Luo–Tillmann, *Angle structures and normal
surfaces*, Trans. AMS (2008)]. The identity holds verbatim for normal surfaces in the truncated triangulation (proved
here by the usual count of vertices, edges and discs: a normal disc d with k edge crossings and t arcs on truncation faces has
`a(d) = Σ(π − θ_i) + π t − 2π`), and triangles, quadrilaterals and edge-cutting discs have `a ≥ 0` under (i) (the other disc types that meet truncation
faces were not classified); but the discs cutting off the end of an edge on ∂M have `a = −θ < 0`, so **the implication "π-angle structure ⇒ not free" is not
proved**. If it were, Conjecture 4.1 would follow from the second open statement "every all-twisted contractible P
admits a π-angle structure", which the census supports for V ≤ 6.

## 4. Reproduction, checks and files

All runs: `bash experiments/round44_stable_runs.sh S PART`, PART in `build`, `inputs`, `band`, `best`, `orb`,
`orbscan`, `orbband`, `gdescent`, `angles`, `q3` (census driver), `q3an` (heavy parts under `nice -n 10`,
`ulimit -v 3000000`, one at a time; B3 took 106 s, B4 959 s, R3 692 s, R3c 4 s, the census parts 19–100 s each, the
analysis about 4 minutes). SnapPy and Regina: `pip install --target $S/pylib snappy regina` (SnapPy 3.3.2, Regina 7.4;
used only by parts `orb*`, through `--pylib`). Part `build` also builds Round 43's engines and runs the X* validation.

Independent second checks: all move paths (validation, entries, census) are replayed by Python move code
(`round43_stable_pathcheck.py`, `round41_stable_q1check.py`, each with `--negctl`); census certificates by
`round37_stable_certcheck.py` and `round38_stable_freecheck.py`; B3 against Round 43's independent `meet43` count;
the dual triangulations of §2 are built by Regina from the gluing data and checked (orientability, two invalid edges,
valid one-cusped double cover, `H₁ = ℤ`, cyclic covers against Round 41's GAP values); the angle LPs of §3.3 re-check
every returned point and every Farkas certificate of infeasibility exactly and recompute the cells in Python (twisting
agrees with `band44` on all classes). The
closures B4 and R3 have no independent recount (one engine; Round 35's move code and canonical form, whose paths are
replayed throughout); B3's closure and B4's `tw ≤ 3` part are spot-checked for closedness by Round 32's Python moves
(part `closurecheck`, §1.2, with negative controls), R3's dump holds only its `tw = 2` classes and was not checked.
Volumes are numerical (SnapPy without Sage has no verified arithmetic).

Files written (all new):
- `experiments/round44_stable_band.cpp` (engine `band44`: band, best, fp, glue, gdescent),
  `round44_stable_orbcover.py` (Regina/SnapPy: `T(P)`, `T̃(P)`, volumes), `round44_stable_angles.py` (π-angle
  structures, exact LP), `round44_stable_closurecheck.py` (Python spot check of a dumped closure), `round44_stable_q3an.sh` (census analysis), `round44_stable_runs.sh` (all parts);
- `results/round44_stable_band.txt` (B3, B4, R3, R3c, best-first and validation outputs, path replays, closure spot
  checks),
  `round44_stable_band_paths.tar.gz` (entry and validation paths), `round44_stable_orbifold_volumes.txt.gz` (§2.3–2.4),
  `round44_stable_orbband.txt.gz` (§2.5), `round44_stable_q3_gdescent.txt.gz` (§3.1), `round44_stable_q3_angles.txt.gz`
  (§3.3, with the FREECERTs and non-freeness certificates of the B³ calibration), `round44_stable_q3_v6_census.txt` (§3.2), `round44_stable_q3_v6_alltwisted.lt.gz` (the 2,512 classes);
- `certificates/round44_stable_q3_v6_nonfree.txt.gz` (2,512 non-freeness certificates; check:
  `zcat … > F; python3 -B experiments/round37_stable_certcheck.py F`),
  `round44_stable_q3_v6_manifest.txt.gz` + `round44_stable_q3_v6_paths.tar.gz` + `round44_stable_q3_v6_free.txt.gz`
  (821 paths to 795 certified free classes; check with `tar xzf certificates/round44_stable_q3_v6_paths.tar.gz -C DIR;
  python3 -B experiments/round41_stable_q1check.py certificates/round44_stable_q3_v6_manifest.txt.gz
  certificates/round44_stable_q3_v6_free.txt.gz --base DIR`).
No Lean file this round.

## 5. Leads for Round 45

1. **π-angle structures and Conjecture 4.1 (§3.3).** Prove that a π-angle structure on `T(P)` obstructs freeness
   (equivalently, for all-twisted P, that `M̃(P)` is not a handlebody): the Gauss–Bonnet count works for all normal disc
   types except the discs cutting off an edge end on ∂M, so the task is a normalisation lemma that removes those from a
   minimal essential disc (Matveev's normal surfaces for handle decompositions are the natural setting). Independently,
   prove that every all-twisted contractible P admits a π-angle structure (by LP duality an infeasibility certificate is a
   non-negative combination of edge and vertex constraints, a normal-surface-like object to rule out). Both together prove
   Conjecture 4.1; the data (5,755 all-twisted classes with V ≤ 6 vs 700 free classes) give no counterexample to either.
2. **The `tw ≤ 5` band of C4 at cap 12, and R107's `tw ≤ 4` band at cap 14.** Both `tw ≤ 4` (C4) and `tw ≤ 3`
   (both candidates) bands are closed; the next closures are larger (C4's `tw ≤ 4` band has 2.8 × 10⁶ classes, 67 %
   with `tw = 4`) and need a disk-backed or more compact store. A closed `tw ≤ 5` band without escape would push the
   bound to `tw ≥ 6`; an escape would be a candidate elimination (path certificate as in §3.2).
3. **Orbifold coincidences (Proposition 2.1).** A member of B³'s class whose double cover is isometric (equivariantly
   for ι) to a candidate's `M̃` would give a 3-deformation to a point. B³'s `M̃` at V ≤ 6 have volume ≤ 10.06, the
   candidates' ≥ 14.70; enumerate B³'s `tw = 2` members at V = 8–11 (volume can reach 2V v₃) and compare isometry
   signatures with the six C4 and eight R107 volumes.
