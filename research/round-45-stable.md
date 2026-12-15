# Round 45 — `stable` track: π-angle structures obstruct compressing discs (Theorem A), so a π-angle structure on T(P) certifies "Γ(P) not free"; Conjecture 4.1 for all P whose cells have ≥ 3 corners; all 27,094 all-twisted contractible FQW rows with V ≤ 6 have a structure, even a 0/1 one (a second proof of Conjecture 4.1 for V ≤ 6); B³'s `tw = 2` members at V = 8–11 are separated exactly from the candidates' sampled `tw = 2` types

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

## Summary

1. **Half (a) of the π-angle route is proved (Theorem A).** Let T be an ideal triangulation of the interior of a
   compact 3-manifold M. Give every tetrahedron edge an angle in [0, π] so that the angles around every edge of T sum
   to 2π and the three angles at every truncated vertex sum to at most π. **Then ∂M is incompressible in M** (proved;
   the normal-surface normalisation of compressing discs is external and standard). Degenerate angles (0, π) are
   allowed.
   * Round 44 was missing the edge-end disc, which has negative combinatorial area. Lemma 1.2 shows that these 12 discs
     are the **only** normal disc types with negative area; all 410 types are enumerated by computer.
   * Lemma 1.3 (the edge-end move) shows that a compressing disc of least weight contains no edge-end disc.
   * **Corollary A′:** for every contractible special polyhedron P with `tw ≥ 2`, a π-angle structure on T(P) forces
     `Γ(P) ≇ (ℤ/2)^{*tw}`. The proof lifts the structure to `T̃(P)`. If Γ were free, `M̃(P)` would be a handlebody of
     genus `tw − 1` (Round 36 Theorem 1.3′; Karrass–Pietrowski–Solitar is not needed), contradicting Theorem A.
     Labels: proved, modulo Theorem A's external normalisation and Round 44's Lemma 2.2 (`T̃(P)` triangulates
     int `M̃(P)`), which Round 44 proved in outline with computed checks.
   * Falsification tests are all consistent (§1.7):
     * Regina's ideal triangulations of handlebodies of genus 1–3 and of the solid torus, randomised by Pachner
       moves: 0 of 164 carry a structure, while 34 of 82 triangulations of the figure-eight and Whitehead complements
       (positive controls) do;
     * 300 random FQW V = 6 rows for each tw = 0, …, 6: none of the 303 rows with a structure is certified free, and
       all 137 that were tested are certified non-free by `exact37` / A₅ counts (certificates re-checked).
2. **Half (b), existence, is proved for long cells, reduced to a matching inequality, and checked on the complete
   V ≤ 6 lists.**
   * Lemma 2.1 (proved): the uniform assignment θ = π/|f| is a π-angle structure whenever every cell has at least 3
     corners. Hence **Conjecture 4.1 holds for every all-twisted contractible special polyhedron whose cells all have
     ≥ 3 corners, for every V** (proved, modulo the inputs of Theorem A).
   * Lemma 2.2 (proved): existence is equivalent to an explicit family of inequalities Σ_v μ_v(u) ≥ Σ_f u_f, a
     fractional coloured matching on V copies of K₄. Only weights on monogons and bigons can violate it.
   * Computed: **all 27,094 all-twisted contractible FQW rows with V ≤ 6 admit a π-angle structure** (1,931 rows with
     V ≤ 5 and all 25,163 with V = 6; 0 infeasible). Every structure is re-checked by an independent program from
     FQW's raw disk words. With Corollary A′ this is a **second proof of Conjecture 4.1 for V ≤ 6** (Corollary 2.2),
     independent of the public track's cover certificates. That FQW's list is complete is external; it was
     cross-checked against Round 40's census for V ≤ 5.
   * Computed: **every one of these rows even has a 0/1 structure** (a "π-corner system": one corner per cell, chosen
     corners pairwise opposite at every vertex). So does every class of the samples beyond V = 6: 234 V = 7 classes
     from Round 41's enumerator, 1,557 V = 7 N-images of the V = 6 list and 360 V = 8 N-images, which are rich in
     bigons. None of them lacks a structure. Conjecture 2.4 (every all-twisted contractible P has a
     π-corner system) is a purely combinatorial statement that would imply Conjecture 4.1.
   * (b) in general is **open**.
3. **Orbifold coincidences with B³ (Q3): none found, and separation is now exact.**
   * Random T^{±1}, N^{±1} walks from B³'s 11,590 cap-6 `tw = 2` classes reach 7,012 distinct `tw = 2` members
     of B³'s class with V = 8–11.
   * **Every one of them is separated exactly from every sampled class of the candidates' `tw = 2` types.** The
     separation uses the A₅ count of Γ (exact) or the cover signature of `M̃` (H₁ of all covers of degree ≤ 5; exact).
   * Numerically, 148 members have a hyperbolic `M̃` (volume 7.3277 or 9.4068) and the rest a degenerate SnapPy
     solution. No volume is near the candidates' 14.70–21.50.
   * The same exact invariants upgrade Round 44's numerical separations of the matching types to exact ones: C4's
     (1,456, Φ₆) and R107's (1,696, Φ₁₀) vs B³'s 1,456 and 1,696.
   * This is a sample statement, not a separation of the candidates from B³'s class.

Labels: **Lean**, **proved**, **computed** (command + independent second check), **conjectured**, **heuristic**,
**external**, **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable45`. Notation as in
[round-44-stable](round-44-stable.md):
* P is a special polyhedron with V vertices and `tw` twisted cells.
* `Γ(P) = ⟨non-tree edges | untwisted cell words, (twisted cell words)²⟩`; "free" means `Γ ≅ (ℤ/2)^{*tw}`.
* `O(P)` is the orbifold and `M̃(P)` its orientation double cover.
* `T(P)` is the dual pseudo-triangulation: one tetrahedron per vertex, the corner {a, b} of v is the tetrahedron edge
  {0,1,2,3} − {a, b}, and the cells are the edges.
* A *π-angle structure* on T(P) assigns θ(v, c) ∈ [0, π] to every corner, with the three angles at every tetrahedron
  vertex summing to ≤ π and the angles around the edge of a cell f summing to π (twisted) or 2π (untwisted).
* `|f|` is the number of corners of the cell f, counted with multiplicity.

## 1. Theorem A: π-angle structures obstruct compressing discs (Q2a)

### 1.1 Statement

Let M be a compact 3-manifold with ∂M ≠ ∅ and T an ideal triangulation of int M: tetrahedra with faces glued in
pairs, vertices removed. Truncating every tetrahedron at its vertices gives a decomposition of M into truncated
tetrahedra Δ̄ glued along hexagons. ∂M is the union of the truncation triangles, triangulated by them: its vertices are
the endpoints of the *interior edges* (the truncated edges of T), and its edges are the *truncation edges* (hexagon ∩
∂M). An *angle assignment* gives every pair (Δ, ε) of a tetrahedron and one of its edges an angle θ(Δ, ε) ∈ [0, π].

**Definition.** A π-angle structure on T is an angle assignment with
* (E) Σ θ(Δ, ε) = 2π over the incidences (Δ, ε) of every edge e of T;
* (V) θ(Δ, ε₁) + θ(Δ, ε₂) + θ(Δ, ε₃) ≤ π for the three edges ε_i of Δ at each vertex of Δ (the angles of every
  truncation triangle sum to at most π).

**Theorem A (proved; normalisation external).** If T admits a π-angle structure, then ∂M is incompressible in M: every
properly embedded disc D ⊂ M has ∂D bounding a disc in ∂M.

(No component of ∂M is a sphere or a projective plane: by (V) and the Gauss–Bonnet count of §1.2 applied to a vertex
link L, Σ_triangles (π − angle sum) = −2πχ(L) ≥ 0.) The structure may be degenerate: angles 0 and π and triangle sums
equal to π are allowed. Most of the structures found in Round 44 and here are of this kind.

### 1.2 Combinatorial Gauss–Bonnet (Lemma 1.1, proved)

A *normal disc* in a truncated tetrahedron Δ̄ is a properly embedded disc d whose boundary is a simple closed curve
transverse to the 18 edges of ∂Δ̄ (6 interior, 12 truncation edges), meeting each edge at most once and each face in
arcs that join different sides. Its type is given by the set A of vertices of ∂Δ̄ (12 of them) on one side of ∂d.
* k(d) is the number of interior edges it crosses, with angles θ₁, …, θ_k.
* t(d) is the number of its arcs in truncation triangles; these arcs lie on ∂M.
* Its *combinatorial area* is a(d) = Σ_{i ≤ k} (π − θ_i) + π t(d) − 2π.

This is the area formula (n − 2)π − Σ(interior angles) of an n-gon, n = k + 2t, with angle θ_i at each interior-edge
corner and π/2 at each of the 2t corners on truncation edges. A *normal surface* is a properly embedded surface S
that meets every Δ̄ in normal discs.

**Lemma 1.1.** For a normal surface S and an angle assignment satisfying (E): Σ_{discs d of S} a(d) = −2π χ(S).

*Proof.* The discs form a cell decomposition of S. Its vertices are:
* the interior crossings x ∈ S ∩ e, V_int of them; the disc corners at x carry the angles of all incidences of e, which
  sum to 2π by (E);
* the boundary crossings with truncation edges, V_∂ of them, each a corner of exactly two discs (one on each side of
  the hexagon), carrying π/2 + π/2 = π.

Every arc of S in a hexagon is a side of two discs, and every arc on ∂M (E_∂ of them, E_∂ = V_∂) a side of one. Hence
Σ n_d = 2E_int + E_∂ and

Σ a(d) = π(2E_int + E_∂) − 2πF − 2πV_int − πV_∂ = 2π(E − F − V) + π(V_∂ − E_∂) = −2πχ(S). ∎

### 1.3 The disc types (Lemma 1.2, proved; computed check)

**Lemma 1.2.** Let θ satisfy 0 ≤ θ ≤ π and (V) in Δ. Then a(d) ≥ 0 for every normal disc type d in Δ̄ except the 12
*edge-end discs*. An edge-end disc d_{i,j} has A = {v_{ij}}, one vertex of ∂Δ̄: it is the small disc around the point
where the edge {i, j} meets the truncation triangle at i (k = 1, t = 1), and a(d_{i,j}) = −θ_{ij}.

*Proof.* Cases by t.
* t = 0: A is a union of whole truncation triangles, so d is a vertex triangle or a quad.
  * Triangle: a = π − (truncation-triangle sum) ≥ 0.
  * Quad separating {a, b} from {c, d}: by (V) at a and b, θ_ac + θ_ad + θ_bc + θ_bd ≤ 2π − 2θ_ab, so a ≥ 2θ_ab ≥ 0.
* t ≥ 2: every term π − θ_i is ≥ 0 and π t − 2π ≥ 0.
* t = 1: one truncation triangle, say at a, is split. Up to complement A ∩ tri_a = {v_ab}, and each of tri_b, tri_c,
  tri_d lies wholly in A or in B. The single-curve cases are:

| tri_b, tri_c, tri_d in | edges crossed | a(d) ≥ | reason |
|---|---|---|---|
| B, B, B | ab | −θ_ab | the edge-end disc |
| A, B, B | bc, bd | π − θ_bc − θ_bd ≥ θ_ab | (V) at b |
| A, A, B | ac, bd, cd | 2π − θ_ac − (θ_bd + θ_cd) ≥ 0 | θ_ac ≤ π, (V) at d |
| A, B, A | ad, bc, cd | ≥ 0 | symmetric |
| A, A, A | ac, ad | π − θ_ac − θ_ad ≥ θ_ab | (V) at a |
| B, A, B | ab, ac, bc, cd | ≥ π | (V) at a and c |
| B, B, A | ab, ad, bd, cd | ≥ π | (V) at a and d |

∎

*Computed check* (`experiments/round45_stable_disctypes.py`, results/round45_stable_disctypes.txt). The program
enumerates all 2¹¹ − 1 subsets A up to complement and keeps those whose boundary is one simple closed curve: **410
normal disc types**. For each it computes the exact minimum of a(d) over the polytope {θ ≥ 0, (V)}, which is
(k − ν*(S) + t − 2)π with ν* the fractional matching number of the crossed edges in K₄. **Exactly 12 types have a
negative minimum, the 12 edge-end discs, each with minimum −π.** All other minima lie in {0, π, 3π/2, 2π, 5π/2, 3π}.
The 4 vertex triangles and 3 quads have minimum 0.

### 1.4 The edge-end move (Lemma 1.3, proved)

The *weight* w(S) is the number of points of S on interior edges.

**Lemma 1.3.** Let D be a normal compressing disc for ∂M, e an interior edge, p ∈ ∂M an endpoint of e, and x the
point of D ∩ e nearest to p along e. Suppose that for at least one face f ⊃ e, the arc of D ∩ f starting at x ends on
the truncation side of f at p. This holds in particular whenever D contains an edge-end disc at p. Then there is a
compressing disc D′ with w(D′) ≤ w(D) − 1.

*Proof.* Let f₁, …, f_m be the faces around e at p in cyclic order and Δ_i the tetrahedron incidence between f_{i−1}
and f_i. Let J be the set of faces where the arc of D at x ends on the truncation side at p ("corner arcs"); J ≠ ∅.

*No other part of D comes close.* Each corner arc at x cuts off a corner triangle E_f ⊂ f with vertices p, x and the
arc's endpoint. Its interior misses D: no point of D lies on (p, x), and an arc with both ends on the truncation side
would not be normal. If f_{i−1}, f_i ∈ J, the disc of D at x in Δ_i has A = {v_p}, so it is the edge-end disc at p.
Its corner region R_i (between v_p and the disc) misses the rest of D: a disc inside it would have A ⊂ {v_p} and would
cross e between p and x. Conversely, an edge-end disc of D at p in Δ_i that crosses e at x puts f_{i−1}, f_i into J. If it
crosses e at a point x′ ≠ x, then the disc of D at x in Δ_i lies in its corner region, so it has A = {v_p} and is itself an edge-end disc at
x. Hence the hypothesis holds whenever D contains an edge-end disc at p. Edge-end discs farther from p are not touched
by the move; they are removed by repeating it.

*The tent.* Let Z be the union of [p, x], the corner triangles E_f (f ∈ J) and the corner regions R_i. Let U be a
small regular neighbourhood of Z, a 3-ball. Then U ∩ D = T, a regular neighbourhood in D of the corner arcs and the
edge-end discs at x. T is a disc: it is a neighbourhood of a wedge at x of k "fans", one per maximal run of
consecutive faces in J. T meets ∂M in k arcs β₁, …, β_k (one per run) and the frontier of U in k arcs φ₁, …, φ_k,
alternately. Q = U ∩ ∂M is a disc around p; the β_j cut off from Q a central region Q₀ ∋ p whose boundary alternates
between the β_j and arcs γ_j ⊂ ∂Q.

*The move.* T separates U into U_low ⊃ [p, x) and U_high. For each j, the part G_j of the frontier of U on the
boundary of U_low between φ_j and γ_j is a disc. Push G_j slightly into U_low to get T′_j, with ∂T′_j = φ_j ∪ β′_j
and β′_j ⊂ Q₀. Then T′_j misses e and the rest of D. D ∖ T has exactly k components (T meets ∂D in k arcs), so
D′ = (D ∖ T) ∪ ⋃_j T′_j is a disjoint union of k properly embedded discs D′_j. Their weights sum to w(D) − 1: the
point x is gone and no other crossing changes. (For k = 1, D′ is isotopic to D.)

*Some D′_j is a compressing disc.* Write ∂D = ⋃α_j ∪ ⋃β_j and ∂D′_j = α_j ∪ β′_j, with α_j ⊂ ∂M ∖ int Q. Let
R ⊂ Q₀ be the disc bounded by the β_j and β′_j, alternately. Suppose every ∂D′_j bounded a disc E_j ⊂ ∂M. Since
int R misses every ∂D′_j, each E_j either meets R only in β′_j or contains R.
* In the first case for all j, the E_j are pairwise disjoint (a nesting E_i ⊂ E_j would put β′_i ⊂ E_j ∩ R = β′_j).
  So R ∪ ⋃E_j is a disc with boundary ∂D.
* Otherwise some E_j ⊇ R contains every ∂D′_i (each meets ∂R ⊂ E_j and misses ∂E_j). Then ∂D ⊂ E_j, so ∂D bounds a
  disc in E_j.

Both contradict the essentiality of ∂D. ∎

### 1.5 Proof of Theorem A

Suppose ∂M is compressible, and choose a compressing disc D of least weight w. By the standard normalisation, D can be
taken normal without increasing w [external: W. Haken, *Theorie der Normalflächen*, Acta Math. 105 (1961); W. Jaco and
U. Oertel, *An algorithm to decide if a 3-manifold is a Haken manifold*, Topology 23 (1984); S. Matveev, *Algorithmic
topology and classification of 3-manifolds*, 2nd ed., Ch. 3–4]. The normalisation steps are:
* disc swaps along innermost closed curves in faces;
* isotopies across bigons on interior edges (w − 2);
* ∂-compressions along outermost arcs with both ends on one truncation side, keeping an essential half;
* isotopies removing double crossings of an edge.
None increases w, and a secondary complexity decreases. These are the moves of normal surface theory for the cell
decomposition of M into the balls Δ̄.

By Lemma 1.3 and the minimality of w, D contains no edge-end disc. By Lemma 1.2 every disc of D then has a(d) ≥ 0.
But Lemma 1.1 gives Σ a(d) = −2πχ(D) = −2π. Contradiction. ∎

### 1.6 Corollary A′: π-angle structures certify non-freeness (proved)

**Corollary A′.** Let P be a contractible special polyhedron with `tw(P) ≥ 2`. If T(P) admits a π-angle structure,
then:
* `∂M̃(P)`, a closed orientable surface of genus `tw − 1 ≥ 1`, is incompressible in `M̃(P)`;
* `M̃(P)` is not a handlebody;
* Γ(P) is not free.

*Proof.* By round-44-stable Lemma 2.2 (proved in outline, with computed checks), `T̃(P)` is an ideal triangulation of
int `M̃(P)`. Lift the structure:
* both lifts of every tetrahedron carry its angles, so (V) holds;
* a twisted cell lifts to one edge whose incidences are the cell's corners twice, giving 2 · π;
* an untwisted cell lifts to two edges, each with sum 2π.

So `T̃(P)` carries a π-angle structure, and Theorem A applies. If Γ(P) were free, `O(P) ≅ ♮^{tw} cone(RP²)`
(round-36-orbifold Theorem 1.3′, (ii) ⇒ (iii); proved there modulo the loop theorem, Kurosh, the Poincaré conjecture
and Livesay's theorem). The orientation double cover of `♮^k cone(RP²)` is a handlebody of
genus k − 1: each `cone(RP²) = B³/±1` lifts to a ball, and each of the k − 1 gluing discs lifts to two discs. A
handlebody of genus ≥ 1 has compressible boundary. ∎

Consequences:
1. **The free half of Round 44's dichotomy is now a theorem.** Round 44 found that none of 2,775 certified free
   classes with `tw ≥ 2` has a structure: 700 + 2,021 from the census and Q1 paths, and 54 from B³'s cap-6 `tw = 2`
   sample. This is now explained, and in the same way the B³ calibration: its 9 `tw = 2` classes with the free A₅
   count and a structure are non-free, as `exact37` had certified.
2. **Only one direction of KPS-type reasoning is needed.** Round 44's "free ⇔ handlebody" used
   Karrass–Pietrowski–Solitar for ⇐. Corollary A′ uses only ⇒ (Theorem 1.3′). Conjecture 4.1 now follows from
   statement (b) alone (§2), modulo Theorem A's external normalisation and Lemma 2.2's outline proof.
3. The property is one of `O(P)`, so it is invariant under T-moves. If any special spine of `O(P)` (any member of P's
   T-class) carries a π-angle structure, then P is not free.
4. For the candidates nothing new follows: their `tw = 2` members were already non-free (A₅ counts). Theorem A says
   that their `M̃` have incompressible boundary whenever a structure exists, which the numerical hyperbolic volumes of
   Round 44 already suggested.

### 1.7 Falsification tests (computed)

Theorem A predicts two things: no ideal triangulation of a handlebody carries a π-angle structure, and no FQW row
with a structure is free. Both were tested.

1. **Handlebodies (Regina).** `round45_stable_regcheck.py` builds ideal triangulations with Regina 7.4:
   * the handlebodies of genus 1, 2 and 3 (`Example3.handlebody(g)`, then `finiteToIdeal`, `minimiseVertices`,
     `intelligentSimplify`) and the solid torus (`ballBundle`);
   * as positive controls, the figure-eight knot and Whitehead link complements;
   * random Pachner walks from each.

   For every triangulation it decides the π-angle LP exactly. The edge numbering is checked against
   `Edge3.edgeVertex`. Regina's `idealGenusTwoHandlebody` and `cuspedGenusTwoTorus` have finite vertices and were
   skipped. Run as `round45_stable_regcheck.py --walks 40 --steps 8 --seed 45`: each base plus 40 random walks of 8
   Pachner moves, 2 min in all.

   | base | triangulations | with a structure |
   |---|---|---|
   | handlebody, genus 1 / 2 / 3; solid torus (`ballBundle`) | 41 each, 164 in all | **0** |
   | figure-eight knot complement (positive control) | 41 | 14 (base included) |
   | Whitehead link complement (positive control) | 41 | 20 (base included) |

   **Computed: none of the 164 handlebody triangulations carries a π-angle structure, as Theorem A predicts.** The
   positive controls show that the LP does find structures when they exist. That only some triangulations of the
   hyperbolic manifolds carry one is expected: angle structures depend on the triangulation.
2. **FQW's partially twisted V = 6 rows** (`round45_stable_fqwcontrol.py`, 300 random contractible rows for each
   tw = 0, …, 6). The program first checks that the twisting of the programme's own `Poly` rebuilt from the row agrees
   with FQW's columns and that `P.validate()` passes. On the same classes it then runs:
   * Round 39's freeness prover (`resid39`; residual 0 certifies `Γ ≅ (ℤ/2)^{*tw}`);
   * Round 37's non-freeness prover (`exact37`, certificates re-checked by `round37_stable_certcheck.py`) on the first
     40 rows with a structure for each tw.

| tw | rows with a structure | of these certified free (resid 0) | certified non-free (exact37 / A₅ count) | rows without a structure | of these certified free |
|---|---|---|---|---|---|
| 0 | 0 | – | – | 300 | (Γ = 1) |
| 1 | 0 | – | – | 300 | 300 |
| 2 | 3 | **0** | 3 of 3 (2 idx2 + 1 by A₅ count 616 ≠ 256, the free value; idx5 certificate) | 297 | 288 |
| 3 | 14 | **0** | 14 of 14 | 286 | 270 |
| 4 | 40 | **0** | 40 of 40 | 260 | 228 |
| 5 | 81 | **0** | 40 of the first 40 | 219 | 168 |
| 6 | 165 | **0** | 40 of the first 40 | 135 | 106 |

**Computed: none of the 303 rows with a structure is certified free; all 137 that were tested are certified non-free**,
with certificates accepted by the independent checker. None of the 1,360 rows certified free has a structure. The
counting lemma (Lemma 2.3.1) predicts that no row with `tw ≤ 1` has a structure, and indeed none of the 600 does. The
proportion of rows with a structure grows with tw: 1 %, 5 %, 13 %, 27 %, 55 % for tw = 2, …, 6, and 100 % at tw = 7
(§2.2). 9 + 16 + 32 + 51 + 29 rows (tw = 2, …, 6) have neither a structure nor a freeness certificate. The structure is
only a sufficient condition for non-freeness.

*Related work (not used).* For strict angle structures (angles in (0, π)) on ideal triangulations with torus cusps,
irreducibility and boundary incompressibility go back to Casson and Lackenby; see D. Futer and F. Guéritaud, *From
angled triangulations to hyperbolic structures*, Contemp. Math. 541 (2011). Lackenby's *taut* ideal triangulations
(Geom. Topol. 4, 2000) have angles 0 and π. Theorem A allows degenerate angles and higher-genus boundary, which is what
the special-polyhedron setting needs. We did not check whether this exact statement is in the literature.

## 2. Existence of π-angle structures (Q2b) and the complete V ≤ 6 lists (Q1)

### 2.1 Reformulation, the uniform assignment and necessary conditions

Write x_c = θ_c / π. The corner c = {a, b} of v is the tetrahedron edge {0,1,2,3} − {a, b} of Δ_v, and the three
corners of v not containing the end t are the three tetrahedron edges at the tetrahedron vertex t. So (V) is the
degree condition of a *fractional matching* on the disjoint union of V copies of K₄ (the 1-skeleta of the tetrahedra).
(E) asks for total weight n_f on the edges *coloured* f, where an edge is coloured by the cell of its corner, n_f = 1 for
a twisted and n_f = 2 for an untwisted cell. Two corners {a, b}, {c, d} of v are *opposite*; in K₄ they form a perfect
matching.

**Lemma 2.1 (uniform assignment; proved).** x_c = n_{f(c)} / |f(c)| is a π-angle structure iff
Σ_{c ∌ t} n_{f(c)} / |f(c)| ≤ 1 at every end t of every vertex. In particular it is one whenever every cell is twisted
and has at least 3 corners.

*Proof.* (E) holds by construction and x ≥ 0; (V) is the stated inequality, and each of its three terms is ≤ 1/3 in the
second case. ∎

**Corollary 2.1 (Conjecture 4.1 for long cells; proved modulo the inputs of Theorem A).** If P is an all-twisted
contractible special polyhedron in which every cell has at least 3 corners, then Γ(P) is not free, for every V.

*Proof.* tw = V + 1 ≥ 2; Lemma 2.1 and Corollary A′. ∎

**Lemma 2.2 (exact criterion; proved, with an external polyhedral fact).** For an all-twisted P the following are
equivalent:
1. T(P) has a π-angle structure;
2. some x ≥ 0 satisfies (V) and Σ_{c ∈ f} x_c ≥ 1 for every cell f;
3. for every u : cells → ℝ_{≥0}, writing u(c) = u_{f(c)},

   Σ_v μ_v(u) ≥ Σ_f u_f,  where μ_v(u) = max( max_{c, c̄ opposite at v} (u(c) + u(c̄)),  max_{ends t of v} ½ Σ_{c ∋ t} u(c) ).

*Proof.*
* 1 ⇒ 2 is trivial.
* 2 ⇒ 1: divide x on the corners of each cell f by Σ_{c ∈ f} x_c ≥ 1. (V) survives because x only decreases.
* 2 ⇔ 3: the x satisfying x ≥ 0 and (V) form the product over v of the fractional matching polytopes FM(K₄). By Farkas'
  lemma for the covering system, 2 fails iff some u ≥ 0 has max_x Σ_f u_f Σ_{c ∈ f} x_c < Σ_f u_f. The maximum splits
  into one maximum per vertex and is attained at vertices of FM(K₄).
* The vertices of a fractional matching polytope are half-integral, with the edges of value ½ forming disjoint odd
  cycles [external: M. L. Balinski, *Integer programming: methods, uses, computation*, Management Sci. 12 (1965);
  A. Schrijver, *Combinatorial Optimization*, Thm 30.2]. In K₄ they are 0, the six edges, the three perfect matchings
  and the four half-triangles.
* In corner language, a perfect matching is an opposite pair, and the half-triangle avoiding the tetrahedron vertex t
  is ½ on the three corners containing t. For u ≥ 0 single edges are dominated by perfect matchings. ∎

Since μ_v(u) ≥ ⅓ Σ_{c at v} u(c) (the average over the three opposite pairs), any u violating 3 satisfies
Σ_f u_f (|f|/3 − 1) < 0. So **u must be positive on a cell with one or two corners** (a monogon or a bigon). Statement
(b) for all-twisted P is exactly the inequality family 3; it is open when short cells are present.

**Lemma 2.3 (necessary conditions; proved).** Let P be contractible, so it has V + 1 cells.
1. If T(P) has a π-angle structure then `tw ≥ 2`; if `tw = 2`, every inequality (V) is an equality.
2. A monogon (a cell with one corner) at the corner {a, b} of v rules out a structure if it is untwisted. If it is
   twisted, it forces x_{ab} = 1 and x = 0 on the four corners {a, c}, {a, d}, {b, c}, {b, d}.

*Proof.*
1. Summing (E) gives Σ_c x_c = 2(V + 1 − tw) + tw. Every corner avoids exactly two ends, so summing (V) over the 4V
   tetrahedron vertices gives 2 Σ_c x_c ≤ 4V. Hence 2V + 2 − tw ≤ 2V, with equality throughout when tw = 2.
2. (V) at the end c reads x_{ab} + x_{ad} + x_{bd} ≤ 1, and at the end d it reads x_{ab} + x_{ac} + x_{bc} ≤ 1. ∎

Lemma 2.3.1 is consistent with Corollary A′: a structure can never certify anything for `tw ≤ 1`. All 600 sampled
FQW rows with `tw ≤ 1` (§1.7) have none, as it predicts.

### 2.2 The complete lists V ≤ 6 (computed, independently re-checked)

`round45_stable_fqwangles.py REPO C OUT --select alltw --feas --farkas --points` processes FQW's rows in three steps.
1. **Build and check.** It rebuilds the gluing from FQW's signed edge words and checks:
   * every vertex link is K₄ and the induced corner maps are permutations;
   * the cells traced by Round 44's tracer are FQW's disks (as corner multisets);
   * the twisting agrees with FQW's `trivial_j` columns, on every row.
2. **Find a structure.** It tries, in order:
   * the uniform assignment (Lemma 2.1);
   * the monogon-forced assignment (Lemma 2.3.2 at every monogon, then each remaining cell's target spread uniformly
     over its remaining corners);
   * the exact feasibility LP (Round 44's two-phase simplex in rational arithmetic).

   Each assignment is checked exactly against (E) and (V). A Farkas certificate would also be checked exactly.
3. **Independent re-check.** `round45_stable_anglecheck.py` shares no code with step 1 or 2: no gluing, no tracer, no
   LP. It rebuilds (E) and (V) directly from FQW's disk words and `trivial_j` columns, verifies every printed x exactly,
   and compares the set of rows with FQW's own list of all-twisted contractible rows.

| V | all-twisted contractible rows | uniform (strict) | forced | LP | none | re-checked by anglecheck |
|---|---|---|---|---|---|---|
| 1 | 0 | – | – | – | – | – |
| 2 | 2 | 0 | 1 | 1 | **0** | 2 |
| 3 | 13 | 0 | 5 | 8 | **0** | 13 |
| 4 | 156 | 10 (6) | 52 | 94 | **0** | 156 |
| 5 | 1,760 | 65 (54) | 745 | 950 | **0** | 1,760 |
| 6 | 25,163 | 597 (442) | 11,110 | 13,456 | **0** | 25,163 |

"Strict" means every angle is in (0, π) and every (V) is strict. Running times are about 3 min for V = 6. **Computed:
all 27,094 rows have a π-angle structure, and both programs agree on every row.** Round 44 had done V ≤ 5 with the
same LP; V = 6 and the independent re-check are new.

**Corollary 2.2 (second proof of Conjecture 4.1 for V ≤ 6).** Γ(P) is not free for every all-twisted contractible
special polyhedron with V ≤ 6.
* Labels: proved (Corollary A′, with its inputs) + computed (two independent programs) + external (FQW's list is
  complete). For V ≤ 5 the public track found that it agrees exactly with Round 40's census (round-44-public §3). For
  V = 6, Round 44's partial census (74 of 500 parts) is consistent with it (round-44 Corrections).
* The proof is independent of the public track's cover certificates.

Observations (computed, V = 6):
* **0/1 structures.** The LP's solutions are mostly 0/1: 11,871 of the 13,456 LP rows get a structure with every angle
  0 or π, 1,446 a half-integral one and 139 another.
  * For all-twisted P, a 0/1 structure is the same as a **π-corner system**: one corner ("π-corner") per cell, such
    that at every vertex the chosen corners are pairwise opposite (so at most two).
  * Then every cell sum is π, and every truncation triangle contains at most one chosen corner. At a vertex with two
    chosen corners the tetrahedron is *taut* in Lackenby's sense; at a vertex with one it is degenerate.
  * An exhaustive search (`round45_stable_taut01.py`, every system found re-checked against (E) and (V)) **finds a
    π-corner system on every one of the 27,094 rows**: 2 + 13 + 156 + 1,760 + 25,163, in 15 s for V = 6. It also
    finds one on every class of the V = 7 and V = 8 samples (§2.3). (Computed.)
* **Short cells.** The 52 rows without monogons and bigons all get the uniform assignment, as Lemma 2.1 predicts. The
  other rows have 0–5 monogons and 0–6 bigons. Their numbers (monogons/bigons: rows) are: 0/1: 264, 0/2: 532, 0/3: 403,
  0/4: 135, 0/5: 29, 0/6: 2, 1/0: 699, 1/1: 2,109, 1/2: 1,797, 1/3: 910, 1/4: 158, 1/5: 5, 2/0: 2,411, 2/1: 4,391,
  2/2: 2,469, 2/3: 491, 2/4: 31, 3/0: 2,547, 3/1: 2,374, 3/2: 732, 3/3: 41, 4/0: 1,534, 4/1: 707, 4/2: 60, 5/0: 235,
  5/1: 45.
* **Contractibility.** FQW's list of acyclic fake surfaces with V ≤ 6 contains 6 non-contractible rows, one of them
  all-twisted (6.95.5203). It also has a structure (uniform). Contractibility is never used by the test, and in this
  range the test does not detect it.

**Conjecture 2.4 (π-corner systems; conjectured, sharper than (b)).** Every all-twisted contractible special
polyhedron has a π-corner system. By Corollary A′ this implies Conjecture 4.1. It is a purely combinatorial matching
statement, an assignment of V + 1 cells to V vertices with capacity 2 at opposite pairs. It holds for all 27,094 rows
with V ≤ 6 and for the V = 7 and V = 8 samples. A first consequence of the local structure (proved, V ≥ 2): the four corners
adjacent to a monogon's corner lie in cells with at least 3 corners. The monogon is bounded by a loop at {a, b}, so the
cell through {a, c} runs along that loop and returns to v at a corner containing b. If that cell were a bigon, its
second edge would be a loop at the ends {c, d}, and v would carry two loops, which forces V = 1. So the forced zeros of
Lemma 2.3.2 never empty a short cell.

**Lemma 2.5 (π-corner systems as a covering problem; proved).** An all-twisted P has a π-corner system iff one can
choose at every vertex v one of the three pairings of its four ends ({a,b | c,d}, {a,c | b,d}, {a,d | b,c}) so that
every cell has a corner {a, b} at some vertex whose chosen pairing pairs a with b.

*Proof.* Given a system, choose at each vertex the pairing whose two pairs are the chosen corners there (any pairing if
there are none). Every cell's π-corner is then paired. Conversely, given the pairings, let σ(f) be any paired corner of
f. At every vertex the corners σ(f) lie in the two pairs of one pairing, which are opposite. ∎

So Conjecture 2.4 is a constraint-satisfaction statement with V variables (three values each) and V + 1 clauses, one
per cell; a monogon is a unit clause. A uniformly random choice misses a cell of length ℓ through ℓ distinct vertices
with probability (2/3)^ℓ. Short cells are again the only difficulty.

### 2.3 V = 7 and V = 8 samples (computed; samples, not a census)

1. **Round 41's enumerator.** Run as `enumtw41 7 OUT --part R 2000 10` for R = 0, 1, 3, 17, 250, 777, 1234 and 1999,
   75 s each (R = 0: about 2 min); several parts printed nothing in that time. This gives **234 distinct all-twisted
   classes** with V = 7, all of status T (contractible by Tietze). Verdicts (`round45_stable_codeangles.py --taut01`):
   FEAS 124, FORCED 110, **none without a structure**. **All 234 have a π-corner system.**
2. **N-images of the V = 6 list.** One N move (1 → 2 vertices, creating a twisted bigon) applied to 3,000 random
   all-twisted V = 6 FQW rows (`round45_stable_v7n.py`). An N move is a 3-deformation, so the images are contractible;
   only images with V = 7 and tw = 8 are kept. Every image has a bigon, so this sample stresses the hard case.
   The 3,000 sources give 1,578 all-twisted images, **1,557 distinct classes**. Verdicts: FEAS 1,010, FORCED 544,
   UNIFORM_STRICT 3, **none without a structure**, and **all 1,557 have a π-corner system**.
3. **A V = 8 stress sample.** One further N move applied to all 1,557 classes of sample 2 gives 702 all-twisted
   images, **360 distinct classes** with V = 8 and 2–6 bigons each. The most common profiles
   (monogons/bigons) are 2/4: 99, 2/3: 63, 3/2: 60. Verdicts: FEAS 225, FORCED 135, **none without a structure**, and
   **all 360 have a π-corner system**.

All three samples are biased: sample 1 by the enumerator's order within each part, and samples 2 and 3 towards bigons.
The codes of all 2,151 classes are canonical, and the three samples are pairwise disjoint: re-canonicalising them with
`round45_stable_v7n.key_of` gives 234 + 1,557 + 360 distinct keys with no overlaps.
(Computed: `round45_stable_codeangles.py LT --farkas --taut01`; every structure and every system is re-checked
exactly inside the program. Codes and verdicts are in results/round45_stable_v7_angles.txt.gz.)

## 3. B³'s `tw = 2` members at V = 8–11 against the candidates' orbifolds (Q3)

**Why V = 8–11.** By round-44-stable Proposition 2.1, a member Q of B³'s 3-deformation class with `O(Q) ≅ O(P)` for a
`tw = 2` member P of a candidate's class would 3-deform the candidate to B³, and so remove it. The candidates' `tw = 2`
types (round-44-stable §2.3) have hyperbolic `M̃` of volume 14.70–21.50. Round 44's Lemma 2.3 (`vol M̃ ≤ 2V v₃`) shows
that a coincidence needs V(Q) ≥ 8 for the smallest of them and V(Q) ≥ 11 for the largest.

### 3.1 Method

1. **Members.** `round45_stable_b3walk.py` makes random walks of T^{±1} and N^{±1} moves (N with probability 0.6;
   V ≤ 11 and tw ≤ 4 along the way). The walks start at Round 41's 11,590 cap-6 `tw = 2` classes of B³, chosen
   uniformly. Every class met with `tw = 2` and V ≥ 8 is recorded once, up to the programme's canonical form. Every move
   is a 3-deformation, so every recorded class lies in B³'s class.
2. **Invariants of each member Q.** For each recorded Q the program computes:
   * numerically: SnapPy's solution type and volume for `M̃(Q)`, built as in Round 44 (Regina double cover), then
     simplified and randomised up to 16 times;
   * exactly: `H₁(M̃(Q))` and the `H₁` of its 2-fold cyclic covers;
   * exactly: `|Hom(Γ(Q), A₅)|`, the A₅ count, by `a5_40 --countonly 1 --tietze 1`.
3. **Exact comparison.** `round45_stable_q3compare.py` compares each member with every class of Round 44's type
   samples: 6 C4 files and 8 R107 files, 1–6 classes each. A coincidence `O(Q) ≅ O(P)` needs `Γ(Q) ≅ Γ(P)`, hence equal
   A₅ counts, and `M̃(Q) ≅ M̃(P)`, hence equal *cover signatures*. The cover signature is, for k = 2, …, 5, the sorted
   list of `H₁` of all connected k-fold covers of `M̃`. SnapPy computes it from the triangulation's fundamental group,
   with homology by Smith normal form; no floating point is involved. A member is compared with a candidate class one
   degree at a time, and stops at the first degree that differs. **Any difference is an exact certificate that the
   orbifolds differ.**

**Exact upgrade of Round 44's numerical separations (computed).** Round 44 separated the types with equal A₅ counts
only by numerical volume. Cover signatures now separate every sampled class on one side from every sampled class on
the other:
* **Count 1,456.** B³'s 6 classes have 2 distinct signatures, with 14 and 42 four-fold covers. C4's (1,456, Φ₆) has 3
  classes with 1 signature; it has 14 four-fold covers, two of them with `H₁ = ℤ/198 ⊕ ℤ`, which B³'s lack. C4's s₈
  (1,456) has 5 classes with 1 signature. No signature is shared.
* **Count 1,696.** B³'s 6 classes have 1 signature, R107's (1,696, Φ₁₀) has 1 and C4's (1,696, Φ₆) has 2 classes and
  1 signature. R107's and B³'s covers agree up to degree 4, but they have 48 and 40 five-fold covers. No signature is
  shared.
* **Count 1,216.** R107's type 1,216 vs B³'s: the 2-fold covers already differ (`ℤ ⊕ (ℤ/3)²` vs `ℤ`).

So these are different orbifolds (computed, exact). Round 44's "the matching types are different orbifolds"
(round-44-stable §2.3, Consequence 1) no longer depends on numerical geometry.

### 3.2 Results

The walk ran for 1,500 s with seed 45 and recorded **7,012 distinct `tw = 2` members of B³'s class**: 1,084 / 1,731 /
2,344 / 1,853 with V = 8 / 9 / 10 / 11.

| invariant | B³'s members (V = 8–11) | candidates' sampled `tw = 2` types |
|---|---|---|
| `H₁(M̃)` (exact) | ℤ for all 7,012 | ℤ for all |
| `H₁` of the 2-fold cover (exact) | ℤ: 6,230; ℤ ⊕ (ℤ/3)²: 679 (all with count 1,456); ℤ ⊕ (ℤ/5)²: 58 (count 1,696: 43, 1,096: 15); ℤ ⊕ (ℤ/7)²: 45 | ℤ, ℤ ⊕ (ℤ/3)², ℤ ⊕ (ℤ/5)², ℤ ⊕ (ℤ/7)², ℤ ⊕ (ℤ/11)² |
| A₅ count (exact) | 256: 6,120; 496: 3; 616: 145; 856: 7; 1,096: 15; **1,456: 679; 1,696: 43** | 736, 976, 1,216, 1,336, **1,456**, 1,576, **1,696**, 1,816, 2,056, 2,416 |
| SnapPy (numerical) | 148 geometric, volumes 7.3277248 (145) and 9.4067828 (3); 6,864 degenerate | all geometric, 14.6997–21.4962 |

1. **A₅ count (exact).** 6,290 members have A₅ count 256, 496, 616, 856 or 1,096. No candidate type of Round 44's
   list has these counts, so their Γ, and hence their orbifold, differs from every class of those types, sampled or
   not.
2. **Cover signatures (exact).** The remaining 722 members (counts 1,456 and 1,696) were compared with the 11 sampled
   candidate classes of the same count: C4's (1,456, Φ₆), s₈, (1,696, Φ₆) and R107's (1,696, Φ₁₀). Every one of the
   722 differs from every one of these classes in its cover signature. The degree needed was ≤ 3 for 8 members, 4 for
   677 and 5 for 37 (the count-1,696 members against R107's (1,696, Φ₁₀) class, whose covers agree with theirs up to
   degree 4). No pair is left unseparated. This took 15 s (`round45_stable_q3compare.py ... --kmax 5`;
   results/round45_stable_q3compare.txt).
3. **Numerically,** no volume is within 10⁻⁴ of a candidate volume. The largest is 9.4068, below the smallest candidate
   volume 14.6997. This is consistent with the exact result and adds nothing to it.

**Conclusion (computed, exact; a sample).** None of the 7,012 members of B³'s class found has an orbifold
homeomorphic to that of any sampled `tw = 2` class of C4 or R107: 6,290 are separated by the A₅ count and 722 by cover
signatures. So no coincidence exists among these pairs, and nothing is removed. The walks cover a tiny part of B³'s class at
V ≤ 11: 87 % of the members have Γ with the free A₅ count, and the walk never reached a member with a candidate-sized
volume. So this is a bound on a sample, not evidence that no coincidence exists. A coincidence must also respect Lemma
2.3 (V ≥ 11 for R107's (1,696, Φ₁₀) type, volume 21.4962).

## 4. Reproduction, checks and files

All commands run from the scratch directory S with `R=/home/user/ac-conjecture-proof`, `E=$R/experiments`, and
`FQW` the FQW repository copy of round-44-public (`lucasfagan/Fake-Surfaces`; only its CSV files are read, with
`python3 -I`; its code was not run). The driver is `experiments/round45_stable_runs.sh S FQW PART`; the parts and their
running times here are:

| part | what | time |
|---|---|---|
| `build` | `enumtw41`, `resid39`, `exact37`, `a5_40` from the Round 35–41 sources | 1 min |
| `disctypes` | Lemma 1.2's enumeration of the 410 disc types | 2 s |
| `fqw` | §2.2: angles with points for V = 1–6, then `anglecheck` and `taut01` | 4 min |
| `v7`, `v7n` | §2.3: the V = 7 samples (and, by hand, the V = 8 images: `round45_stable_v7n.py v7n/v7n.lt v8n/v8n.lt`) | 11 min, 2 min |
| `controls` | §1.7.2: FQW's partially twisted V = 6 rows, `resid39`, `exact37`, `certcheck` | 2 min |
| `regcheck` | §1.7.1: handlebodies in Regina | 2 min |
| `b3walk`, `q3` | §3: B³'s walk, A₅ counts, cover signatures | 25 min, 1 min |

`b3walk` and `q3` read `TYPES`, a directory with Round 44's type samples (`tar xzf
results/round45_stable_type_samples.tar.gz` gives `types/*.lt`; round44_stable_runs.sh makes them). `PYLIB` is Round
44's SnapPy 3.3.2 / Regina 7.4 path.

**Independent second checks.**
* §2.2: `round45_stable_anglecheck.py` re-checks every structure from FQW's raw disk words with no shared code.
* §1.7.2: non-freeness certificates are re-checked by `round37_stable_certcheck.py`, which recomputes everything from
  the code. Freeness is decided by a separate program (`resid39`).
* Lemma 1.2: the case table of the proof is matched by the program's exact LP minima over all 410 types.
* §3: A₅ counts (C++, `a5_40`) and cover signatures (SnapPy) are independent invariants. A difference in either
  separates two orbifolds.

**Files written.**
* `research/round-45-stable.md` (this report).
* experiments/:
  * `round45_stable_fqwangles.py` (Q1 angles on FQW rows);
  * `round45_stable_anglecheck.py` (independent checker);
  * `round45_stable_taut01.py` (π-corner systems, exhaustive search);
  * `round45_stable_disctypes.py` (Lemma 1.2);
  * `round45_stable_regcheck.py` (Theorem A against Regina's handlebodies);
  * `round45_stable_codeangles.py` (angles for programme codes);
  * `round45_stable_fqwcontrol.py` (controls);
  * `round45_stable_v7n.py` (N-images);
  * `round45_stable_b3walk.py` (B³'s walk, geometry, exact homology);
  * `round45_stable_q3compare.py` (exact Q3 comparison);
  * `round45_stable_runs.sh`.
* results/:
  * `round45_stable_fqw_angles.txt.gz` (all 27,094 rows with V ≤ 6: verdict and the structure x);
  * `round45_stable_anglecheck.txt`;
  * `round45_stable_taut01.txt.gz` (a π-corner system for every row with V ≤ 6);
  * `round45_stable_disctypes.txt`;
  * `round45_stable_v7_angles.txt.gz` (the V = 7 and V = 8 samples: codes and verdicts);
  * `round45_stable_controls.txt.gz` (per row: name, tw, verdict, structure, residual, exact37 lines);
  * `round45_stable_regcheck.txt`;
  * `round45_stable_b3walk.txt.gz` (per member: V, solution, volume, H₁, H₁ of 2-fold cyclic covers, A₅ count,
    code);
  * `round45_stable_q3compare.txt`;
  * `round45_stable_types_inv.txt` (volume, `H₁`, 2-fold covers and A₅ counts of Round 44's type samples);
  * `round45_stable_type_samples.tar.gz` (Round 44's type samples, as LT files).
* certificates/: `round45_stable_controls_nfcert.txt` (the 137 non-freeness certificates of §1.7.2; check with
  `python3 -B experiments/round37_stable_certcheck.py FILE`).

No Lean file was written this round: the new statements are topological (Theorem A) or LP feasibility. Their computed
parts have independent checkers instead.

## 5. Leads for Round 46

1. **Prove Conjecture 2.4 (π-corner systems), which would finish Conjecture 4.1 via Corollary A′.**
   * It is a capacitated matching problem: V + 1 cells into V vertices, at most two per vertex, and two only at an
     opposite pair. By Lemma 2.5 it is a constraint-satisfaction problem with V three-valued variables and V + 1
     clauses. Its Hall-type obstruction is a set F of cells whose corners crowd into too few vertices.
   * It held on all 29,245 classes tested (27,094 with V ≤ 6, 1,791 with V = 7, 360 with V = 8).
   * The local facts above (one loop per monogon, adjacent corners in long cells; for V ≥ 2) and the identity
     Σ|f| = 6V with V + 1 cells leave a lot of room.
   * Attack: an alternating-path / discharging proof. Alternatively, search for a counterexample among all-twisted
     contractible P with many short cells (many loops and double edges), e.g. by N moves from the V = 6 list as in
     §2.3, where every image has a new bigon.
2. **A complete V = 7 census.** Both tests cost about 10 ms per class. A full run of Round 41's enumerator at V = 7 (all
   2000 parts; hours, so it must be split) would extend Corollary 2.2 to V = 7, or produce the first counterexample to
   (b) or to Conjecture 2.4.
3. **Q3 continued, exactly.** The A₅ count and the cover signature of `M̃` separate orbifolds exactly and cheaply. For
   example, they separate C4's (1,456, Φ₆) type from B³'s type-1,456 classes, which Round 44 could only separate
   numerically. Next steps:
   * run the walk with roots stratified by type and to V = 12;
   * also compare with the candidates' *other* `tw = 2` members (Round 42's full cap-11 and cap-13 lists, not only Round
     44's type samples).

   Theorem A also gives a new invariant to compare. A candidate's `tw = 2` member with a structure has `M̃` with
   incompressible boundary, so `M̃` is Haken if it is irreducible. Its JSJ pieces could then be compared with verified
   (Sage) SnapPy.
