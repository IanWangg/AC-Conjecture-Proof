# Round 47 — `stable` track: a label-holonomy parity obstruction to freeness (Theorem C) gives a second proof of Conjecture 4.1 and proves Conjecture 3.4; the normalisation in Theorem A and Round 44's Lemma 2.2 are proved; Theorem B's combinatorial core is in Lean; the tw = V layer is computed on FQW's complete tables

No disproof is claimed. This round proves a new obstruction to freeness, Theorem C (§4). If every untwisted cell of a
contractible P with tw ≥ 1 has even length, Γ(P) is not free. Its proof uses only Theorem 1.3′, Proposition D and van
Kampen. It reproves Conjecture 4.1 (all cells twisted) independently of Theorem A and Theorem B, and it proves
Conjecture 3.4. The round also closes the two inputs of Corollary A′ that earlier rounds had left as an external
citation and an outline. It also formalises the combinatorial part of Theorem B and computes the first layer with an
untwisted cell. Nothing here says anything new about the AC-triviality of the candidates.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable47`. Notation as in
[round-45-stable](round-45-stable.md) and [round-46-stable](round-46-stable.md).

## 0. Summary

0. **Theorem C (new; proved modulo Round 36's Theorem 1.3′; §4).**
   * Transporting the four vertex labels of the dual tetrahedra along edge paths defines hol: π₁(G) → S₄.
   * Lemma 4.1: around a cell f, hol(∂f) = (in out)^{|f|} (c d)^{tw(f)}.
   * So hol descends to Γ(P) iff every untwisted cell has even length.
   * In the free case, π₁(∂O) → Γ is onto and ∂O is connected. Then hol would give a consistent label at each
     vertex, whose triangles form a component of ∂N(P) with V of its 4V triangles. That is impossible.
   * Corollaries:
     * Conjecture 4.1, a second proof;
     * Conjecture 3.4: tw = V and |u| even imply non-free;
     * the tw = 0 case (an odd cell in every special spine of B³; essentially Rubinstein–Tillmann 2015).
   * **Computed check:** exact37 gives a line-checked non-freeness certificate for each of the 471 contractible FQW rows
     with V ≤ 4, tw ≥ 1 and all untwisted cells even. `resid39` certifies none of them free, but 3,695 of the other
     4,310 tw ≥ 1 rows.
1. **Theorem A's normal-surface normalisation (proved; §1.1).**
   * Proposition N: let M be a compact 3-manifold decomposed into truncated tetrahedra. Among compressing discs in
     general position, choose one with lexicographically least complexity (w, b, n), where:
     * w counts crossings with interior edges;
     * b counts crossings of ∂D with truncation edges;
     * n counts components of D ∩ (hexagons).

     Such a disc is normal.
   * The proof is self-contained. It uses four moves (surgery on an innermost compressing disc of the pieces in a
     ball, the bigon isotopy, the ∂-bigon compression, and a short exclusion argument) and only standard PL facts:
     general position, the Schoenflies theorem in S², and Alexander's theorem.
   * Theorem A's proof is restated with this complexity. The edge-end move (Round 45 Lemma 1.3) lowers w, the first
     coordinate, so the contradiction goes through unchanged.
   * The external citation "Haken, Jaco–Oertel, Matveev" is no longer needed. Round 45's statement "least weight w"
     is replaced by "least (w, b, n)". The minimum-weight disc itself need not be normal; one of least complexity is.
2. **Round 44's Lemma 2.2 (proved in full; §1.2).**
   * Proposition D: for a special polyhedron P given by its face-paired tetrahedra, the union N(P) of the truncated
     tetrahedra is the mapping cylinder of a projection ∂N(P) → P. It is homeomorphic to O(P), with:
     * hexagon-to-cell handles that are ordinary 2-handles over untwisted cells and orbifold 2-handles
       cone(RP²) over twisted cells;
     * cone points at the midpoints of the self-reversed edges.
   * Corollary D′: the orientation double cover T̃(P) is an ideal triangulation of int M̃(P); its truncation is M̃(P).
   * Standard inputs: the uniqueness of the local thickenings (cone(K₄) ⊂ B³ and Y × I ⊂ D² × I), the Alexander trick
     on 2-handles, and the uniqueness of branched double covers with given monodromy.
3. **Status of Conjecture 4.1.** With §1, Corollary A′, and hence Round 46's Corollary 1.7 (every contractible special
   polyhedron with all cells twisted has non-free Γ(P)), now rests on:
   * Round 36's Theorem 1.3′ (loop theorem, Kurosh, the Poincaré conjecture, Livesay; all external);
   * Rado's theorem (Round 46 Lemma 1.2, external);
   * Euler's theorem on Euler circuits;
   * standard PL topology.

   No input is an outline any more. **Theorem C gives a second, independent proof** (§4, Corollary 4.3). It uses only
   Theorem 1.3′ (ii) ⇒ (iii), Proposition D and van Kampen. It needs no normal surfaces, Rado or Theorem B.
4. **Theorem B's combinatorial core in Lean** (`lean/ACResearch/Round47/StableB.lean`, 11 main theorems, standard axioms
   only; §2):
   * Lemma 1.3: `endSum_uniform`, `cell_indicator_uniform`;
   * Lemma 1.4 in Euler-circuit form: `finrank_ZU_le`, `graphZU_le_ZU`, `finrank_graphZU_le`;
   * steps 2–4: `card_le_finrank_of_disjoint`;
   * the tree step: `covers_of_connected`, `covering_choice`, and `covers_twice_of_deg` for multiplicity two.

   Rado's theorem and the existence of Euler circuits are not formalised; they remain hypotheses or external inputs.
5. **The tw = V layer, one untwisted cell u (computed and proved; §3).** All contractible rows of FQW's tables with
   tw = V were analysed: 1 + 6 + 62 + 751 + 11,442 + 182,585 = 194,847 rows for V = 1–6.
   * **Lemma 3.1 (proved).** T(P) has a 0/1 π-angle structure iff some choice of pairings covers every twisted cell
     once and u twice (with multiplicity). A rainbow spanning tree of K(P) in which u has degree ≥ 2 gives one.
   * **Computed.** The tree condition is sufficient but not necessary. At V = 5:
     * 5,510 rows have a tree with deg u ≥ 2;
     * 457 more have only a 0/1 structure;
     * 22 more have only a fractional structure;
     * 5,453 have none, each with an exact Farkas certificate.

     The exact characterisation is the LP-dual inequality family (Lemma 3.2). At V = 6 the counts are 93,352,
     6,301, 443 and 82,489 (§3.3).
   * **No row with a π-angle structure is certified free** (V ≤ 6), as Corollary A′ predicts. This is a falsification
     test of Theorem A on 194,847 polyhedra. The free rows (residual 0) and the structured rows are disjoint:
     4 + 39 + 341 + 4,190 + 58,096 free rows at V = 2–6.
   * But **non-free rows without a structure exist** at every V ≥ 4. exact37 certifies 54 at V = 4, 1,186 at V = 5,
     and 1,806 in a 2,017-row sample of the 24,393 open rows at V = 6.
     So "structure ⇔ non-free" is false on this layer, and π-angle structures alone cannot decide freeness here.
   * **|u| even ⇒ non-free (Corollary 4.4, proved; was Conjecture 3.4).** Every certified free tw = V row has |u|
     odd (V ≤ 6). At V ≤ 5 every row with |u| even is also certified non-free independently, either by a structure
     (Corollary A′) or by an exact37 certificate.
6. **Q3 and Conjecture 1.8: not attempted** beyond a consistency check: all 194,847 tw = V rows have a rainbow spanning
   tree, as Theorem B requires.

## 1. Corollary A′'s inputs

### 1.1 The normalisation in Theorem A (proved)

**Setting.**
* M is a compact 3-manifold with ∂M ≠ ∅, decomposed into truncated tetrahedra Δ̄₁, …, Δ̄_m glued in pairs along
  hexagonal faces. Self-gluings are allowed.
* T² is the union of the hexagons and T¹ the union of the *interior edges* (the truncated edges of T); T¹ ⊂ T².
* ∂M is the union of the truncation triangles. A *truncation edge* is a side of a hexagon on ∂M.
* For a properly embedded disc D ⊂ M in general position, the *pieces* of D are the closures of the components of
  D ∖ T², taken in the abstract truncated tetrahedra, i.e. after cutting M open along T². General position means:
  * D is transverse to T² and to T¹;
  * D misses T¹ ∩ ∂M (the 12 vertices of each Δ̄);
  * ∂D is transverse to the truncation edges.

  Every compressing disc can be put in general position by a small isotopy (PL transversality).
* A piece is *normal* if it is a disc whose boundary meets each of the 18 edges of ∂Δ̄ (6 interior, 12 truncation)
  at most once and meets at least one edge. D is *normal* if all its pieces are. This is the notion used in Round 45
  Lemmas 1.1–1.3.
* The *complexity* of D is c(D) = (w(D), b(D), n(D)), ordered lexicographically:
  * w = |D ∩ T¹|, the weight;
  * b = |∂D ∩ (truncation edges)|;
  * n = the number of components of the graph D ∩ T².

**Lemma N0 (ball lemma; proved).** Let B be a 3-ball and F ⊂ B a compact, properly embedded surface, transverse to
∂B, every component of which has non-empty boundary. Suppose some component of F is not a disc. Then there is a disc
E ⊂ int B such that:
* E ∩ F = ∂E ⊂ int F;
* ∂E bounds no disc in F.

*Proof.* Induction on the number of components of F.
1. The circles of ∂F are disjoint in the sphere ∂B. So one of them, c, bounds a disc E₀ ⊂ ∂B whose interior meets no
   other circle of ∂F (Schoenflies). Let F_c be the component of F containing c.
2. **If F_c is not a disc.**
   * Let c′ ⊂ int F_c be parallel to c, cobounding an annulus A ⊂ F_c with c.
   * Push E₀ ∪ A slightly into int B, keeping c′ fixed. This gives E with E ∩ F = ∂E = c′.
   * If c′ bounded a disc in F_c, then F_c would be that disc together with A (the other side of c′ is A), which is a
     disc. So ∂E bounds no disc in F.
3. **If F_c is a disc.**
   * F_c ∪ E₀ is a 2-sphere. It bounds a ball Q ⊂ B (Alexander), and Q is one of the two balls into which the properly
     embedded disc F_c cuts B.
   * Q ∩ F = F_c. Another component F′ meeting Q would lie in int Q, since it misses F_c and E₀. Then ∂F′ ⊂ ∂B ∩ Q = E₀,
     which is impossible.
   * B′ = cl(B ∖ Q) is a ball with ∂B′ = (∂B ∖ int E₀) ∪ F_c, and F ∖ F_c is properly embedded in it, with one component
     fewer.
   * Induction gives a disc E ⊂ int B′ for F ∖ F_c, and E misses F_c ⊂ ∂B′.

∎

**Proposition N (normalisation; proved).** If ∂M is compressible, every compressing disc in general position of least
complexity c is normal.

*Proof.* Let D be such a disc. In each step below, a disc of smaller complexity is built, which is a contradiction.

**(N1) Every piece is a disc.**
1. Fix a truncated tetrahedron Δ̄, an abstract ball, and let F be the union of the pieces of D in it.
   * F is properly embedded and transverse to ∂Δ̄.
   * Its components are planar, being subsurfaces of the disc D.
   * Each component has non-empty boundary, since a closed piece would be a component of D.
2. If some piece X ⊂ Δ̄ is not a disc, Lemma N0 gives a disc E ⊂ int Δ̄ with E ∩ D = ∂E = γ ⊂ int X, with γ
   essential in X.
3. The curve γ bounds a disc D_γ ⊂ int D. D_γ ⊄ X, since γ is essential in X.
   * The frontier of X in D lies in T² ∪ ∂D, and D_γ misses ∂D.
   * So D_γ contains a point of the graph D ∩ T².
   * Since γ ⊂ int X misses T², D_γ contains whole components of D ∩ T², at least one.
4. Let D′ = (D ∖ D_γ) ∪ E, smoothed near γ inside int Δ̄. It is an embedded disc with ∂D′ = ∂D, so a compressing disc,
   and it is in general position. Its complexity:
   * w(D′) = w(D) − |D_γ ∩ T¹| ≤ w(D);
   * b(D′) = b(D);
   * n(D′) ≤ n(D) − 1.

**(N2) No piece meets an interior edge twice.**
1. Suppose a piece d ⊂ Δ̄ has two points on an interior edge ε of Δ̄. All pieces are discs by (N1), so each separates
   the ball Δ̄.
2. Among all triples (d, x, y) with x, y ∈ ∂d ∩ ε consecutive along ε among the points of ∂d ∩ ε (over all pieces in
   Δ̄ and all edges of Δ̄), choose one with the fewest points of D in the open segment a = (x, y) ⊂ ε.
3. If a contains a point of another piece d′, then:
   * d lies on one side of d′;
   * a runs from ∂d to ∂d and crosses the circle ∂d′ transversely in the sphere ∂Δ̄;
   * so a meets d′ an even number of times, at least twice;
   * two consecutive such points form a triple with fewer points inside.

   Hence a ∩ D = ∅.
4. Let b ⊂ d be an arc from x to y with interior in int d. Let B be the component, a ball, of Δ̄ cut along the pieces
   that contains a.
   * a ∪ b is a simple closed curve in ∂B and bounds a disc there.
   * Pushing its interior into int B gives E with E ∩ D = b and E ∩ ∂Δ̄ = ā.
   * E misses ∂M, since a lies in the interior of the edge.
5. Isotoping D across E, past ε, removes x and y. No other crossing changes, ∂D is fixed, and w drops by 2.

**(N3) No piece meets a truncation edge twice.**
1. The same choice as in (N2) gives x, y ∈ ∂d ∩ τ, for a truncation edge τ of Δ̄, with a = (x, y) ⊂ τ, a ∩ D = ∅,
   and E ⊂ B with ∂E = ā ∪ b and E ∩ D = b. Now x, y ∈ ∂D and b is a properly embedded arc of D.
2. ∂-compressing D along E gives two properly embedded discs D₁, D₂:
   * b cuts D into two discs, each completed by a parallel copy of E;
   * their new boundary arcs a₁, a₂ are push-offs of ā into ∂M, one into each of the two truncation triangles adjacent
     along τ.
3. Complexity:
   * E misses T¹, so w(D₁) + w(D₂) = w(D);
   * x and y disappear and a₁, a₂ cross no truncation edge, so b(D₁) + b(D₂) = b(D) − 2, hence b(D_i) ≤ b(D) − 2.
4. One of D₁, D₂ is a compressing disc.
   * ∂D is the band sum of ∂D₁ and ∂D₂ along the strip β ⊂ ∂M between a₁ and a₂.
   * Let S be the component of ∂M containing ∂D. S is not a sphere, since every curve on a sphere bounds a disc.
   * Suppose ∂D_i bounds a disc F_i ⊂ S for i = 1, 2. Since ∂F₁ ∩ ∂F₂ = ∅ and S is not a sphere, F₁ and F₂ are
     disjoint or nested.
     * If they are disjoint, β lies outside both, and F₁ ∪ β ∪ F₂ is a disc bounded by ∂D.
     * If F₂ ⊂ F₁, β lies in the annulus F₁ ∖ int F₂, and F₁ ∖ (int F₂ ∪ β) is a disc bounded by ∂D.
   * Either way ∂D bounds a disc in S, a contradiction. (This is the argument of Round 45 Lemma 1.3, last step.)
5. That disc, perturbed into general position, has smaller complexity: w ≤ w(D) and b < b(D).

**(N4) Every piece meets an edge.**
* If ∂d lay in the interior of a hexagon, the piece on the other side of that hexagon would have ∂d as an inner
  boundary circle and would not be a disc, contradicting (N1).
* If ∂d lay in the interior of a truncation triangle, then d = D, since D is connected and D ∩ ∂M = ∂D. Then ∂D would
  bound a disc in ∂M.

So every piece is a disc whose boundary meets each edge at most once, and some edge. ∎

**Theorem A, restated proof (proved; normalisation no longer external).**
1. Suppose ∂M is compressible. Choose a compressing disc D in general position of least complexity c. By Proposition
   N it is normal.
2. If D contained an edge-end disc, Round 45's Lemma 1.3 would give a compressing disc D′ with w(D′) ≤ w(D) − 1. (D′ is
   in general position after a perturbation that does not change w.) Since w is the first coordinate of c, this
   contradicts the choice of D.
3. So by Round 45's Lemma 1.2 every disc of D has a(d) ≥ 0. Lemma 1.2's case analysis uses only which edges ∂d
   crosses, and that set is determined by the vertex partition A.
4. Lemma 1.1 gives Σ a(d) = −2πχ(D) = −2π, a contradiction. ∎

*Remarks.*
1. **What changed.** Round 45 minimised the weight w alone and asserted that the minimiser "can be taken normal without
   increasing w". With (w, b, n) this becomes a proof. The moves are the classical ones (Haken's disc swaps, bigon
   isotopies and ∂-compressions; Jaco–Oertel; Matveev Ch. 3–4). Here they are adapted to truncated tetrahedra and to a
   compressing disc, which need not be incompressible, by surgering instead of isotoping in (N1).
2. **Literature.** A short search found no statement covering this exact setting:
   * angles in [0, π];
   * (V) with ≤;
   * boundary of any genus.

   Kang–Rubinstein (Algebr. Geom. Topol. 5 (2005)) and the Whitehead-link paper arXiv:1911.04619 treat semi-angle
   structures with torus cusps, where (V) is an equality. Proposition N makes the citation unnecessary.

### 1.2 Round 44's Lemma 2.2 (proved in full)

**Encoding.**
* Every programme of this project encodes P by V abstract tetrahedra Δ_v, with vertices labelled 0–3, and one face
  pairing φ_e per edge e of the singular graph G. φ_e is the affine map from face a of Δ_v to face b of Δ_w given by
  the label map of e, completed by a ↦ b.
* T(P) = ⊔Δ_v / φ.
* In Δ_v let Y_v = {x : the largest barycentric coordinate is attained at least twice}. This is the cone from the
  barycentre over the "Y" graphs of the four faces:
  * Y_v consists of six quadrilateral *sectors*, S_{cd} = {x_c = x_d ≥ the other two}, dual to the tetrahedron edges
    {c, d};
  * its four *triple lines* run from the barycentre to the face barycentres.
* With the corner {a, b} of v identified with the sector S_{cd}, {c, d} = {0,1,2,3} ∖ {a, b}, and end a with the
  triple line towards face a, we have Y(P) := ⊔Y_v / φ = P:
  * the face pairings glue triple lines into the edges of P;
  * the sectors around an edge class of T(P) glue into one cell, the dual cell of that edge.

  This is the definition of the encoding, and of T(P) as dual to P.

**Proposition D (proved).**
1. Truncate every Δ_v at the vertices to get Δ̄_v, and let N(P) = ⊔Δ̄_v / φ. Then N(P) is the mapping cylinder of a map
   ρ: ∂N(P) → P, where ∂N(P) is the union of the truncation triangles. ρ is:
   * 2-to-1 over the interiors of untwisted cells;
   * 2-to-1 over the interior of a twisted cell f except at one point p_f, over which it is 1-to-1, branched like
     z ↦ z²;
   * 3-to-1 over the edges and 4-to-1 over the vertices.
2. N(P) is homeomorphic to Round 35's orbifold O(P), by a homeomorphism that is the identity on P. The cone point of a
   twisted cell is the midpoint of its dual edge, which T(P) identifies with itself reversed.
3. If P has no twisted cell, N(P) is a compact 3-manifold with boundary ∂N(P), and |T(P)| ∖ {vertices} ≅ int N(P).
   That is, T(P) is an ideal triangulation of int N(P).

*Proof.*

**Step 1 (mapping cylinder).** In Δ̄_v let R_i = {x : x_i > x_j for all j ≠ i} be the corner region of vertex i.
1. A ray from vertex i stays in R_i until it meets Y_v, at exactly one point. On the ray from e_i to y in face i,
   x_i = 1 − s and x_j = s·y_j, so it leaves R_i at s = 1/(1 + max_j y_j).
2. So the truncation triangle t_i is mapped homeomorphically, by radial projection from i, onto cl(R_i) ∩ Y_v. This is
   the union of the three sectors dual to the edges at i, a disc.
3. Hence Δ̄_v = Cyl(ρ_v: ⊔_i t_i → Y_v).
4. The face pairings are affine and send vertices to vertices. So on every face they commute with the face-level
   projections, from each face vertex along rays inside the face, and the ρ_v glue to ρ: ∂N(P) → Y(P) = P with
   N(P) = Cyl(ρ).
5. Over a point of a sector (the interior of a cell), ρ has two preimages, one in each adjacent corner region. Over a
   triple line it has three, and over the barycentre four.

**Step 2 (the dual edges and twisting).**
1. Let f be a cell, p_f its centre, and ε_f the edge class of T(P) dual to f. Its incidences are the corners of f in
   cyclic order around p_f.
2. At the incidence (v, {a, b}), the two ends c, d of the tetrahedron edge are the two corner regions R_c, R_d. These
   are the two *sides* of the sheet of f at that corner.
3. Going once around f in P is going once around ε_f in T(P). The orientation of ε_f, a choice of one end, is a choice
   of side of f.
4. So ε_f returns reversed iff the sides of f are exchanged once around it, i.e. iff a neighbourhood of ∂f is a Möbius
   band, i.e. iff f is twisted (round-35-stable §1.1, w(∂f) = 1).

   (Computed check in Round 46: the census uses exactly this criterion, verified on the twisted monogon. Round 44's
   Regina check found exactly tw invalid edges on every tw = 2 class.)
5. ρ^{−1}(p_f) is the pair of endpoints of the truncated ε_f. These are identified iff ε_f is reversed. In that case
   the fibre of the mapping cylinder over p_f is half of ε_f, folded at its midpoint, and ρ^{−1}(f) → f is a branched
   double cover of the disc with one branch point.

**Step 3 (handles).**
1. Let U ⊂ P be a regular neighbourhood of the singular graph S(P), and f° = cl(f ∖ U) the core disc of a cell. Then
   N(P) = Cyl(ρ|_{ρ^{−1}U}) ∪ ⋃_f Cyl(ρ|_{ρ^{−1}f°}).
2. If f is untwisted, ρ^{−1}(f°) is two discs mapped homeomorphically, and the cylinder is f° × [−1, 1], an ordinary
   2-handle. Its attaching region is ∂f° × [−1, 1], an annulus.
3. If f is twisted, ρ^{−1}(f°) is one disc mapped by z ↦ z². The cylinder is D² × [0,1]/((z,1) ∼ (−z,1)), which is
   Round 35's orbifold handle cone(RP²). Its attaching region is (∂D² × [0, 1])/∼, the Möbius band.
4. H := Cyl(ρ|_{ρ^{−1}U}) is a union of balls over the vertex pieces of U (cones on K₄) and 1-handles over the edge
   pieces (Y × I), glued by the label maps of P. Round 35's H(P) is built from the same local models: a ball
   containing cone(K₄) and D² × I containing Y × I, glued along the same maps.
   * The local embeddings are unique up to homeomorphism: K₄ has a unique embedding in S² (Whitney: 3-connected and
     planar), so cone(K₄) ⊂ B³ is unique by coning, and Y × I ⊂ D² × I is unique.
   * So H ≅ H(P), by a homeomorphism that is the identity on U.
   * It takes the attaching annuli and Möbius bands to those of Round 35. Every homeomorphism of an annulus or a
     Möbius band extends over the 2-handle or cone(RP²) (Alexander trick; round-35-stable §1.1).
5. Hence N(P) ≅ O(P).

**Step 3′ (manifold points).**
* Points interior to a Δ̄_v, interior to a hexagon, or on ∂N(P) have ball or half-ball neighbourhoods. The gluing is
  face-to-face, and the truncation triangles meet in pairs along truncation edges.
* A point of a truncated edge ε that is not the midpoint of a reversed edge has a neighbourhood made of the wedges
  around ε, glued in a cycle; this is a ball, or a half-ball at the ends.
* So with no reversed edges N(P) is a compact 3-manifold.
* Finally, Δ_v ∖ {vertices} = Δ̄_v ∪ ⋃_i t_i × (0, 1] radially, compatibly with φ. So
  |T(P)| ∖ {vertices} = N(P) ∪ ∂N(P) × [0, 1) ≅ int N(P) (collar).

∎

**Corollary D′ (Round 44's Lemma 2.2; proved).** Let T̃(P) be the orientation double cover of T(P): tetrahedra (v, ±),
with (v, ε) glued to (w, ε + w(e)) along φ_e, where w(e) = 0 iff φ_e's permutation is odd. This is Regina's
`makeDoubleCover`. Then the truncation of T̃(P) is M̃(P), and T̃(P) is an ideal triangulation of int M̃(P).

*Proof.*
1. The pieces Δ̄_v are simply connected. So the 2-fold cover of N(P) ∖ {cone points} with monodromy w (the orientation
   character, round-35-stable §1.1) is obtained by doubling every piece and gluing as stated. It is oriented, since
   every lifted gluing reverses the induced orientations of the faces.
2. A reversed edge ε_f lifts to a single edge, along which the cover is branched once at the midpoint. That edge is not
   reversed: two half-turns compose to the identity.
3. So the truncation of T̃(P) is a compact orientable 3-manifold N(P̃) with an involution whose quotient is
   N(P) ≅ O(P), branched exactly at the cone points.
4. Round 35's M̃(P) is the 2-fold cover of O(P) branched at the cone points with the same monodromy w on
   O(P) ∖ {cone points}. Over each cone neighbourhood cone(RP²) = B³/±1 the branched double cover is unique.
5. By uniqueness of covering spaces with given monodromy, M̃(P) ≅ N(P̃). Proposition D(3), applied to T̃(P), which has
   no reversed edge, gives the ideal triangulation. ∎

*Checks already on record.*
* Round 44 checked with Regina on every tw = 2 class processed: T(P) has exactly tw invalid edges, and T̃(P) is valid
  with one torus cusp and H₁ = ℤ.
* Round 45 checked that the π-angle structures lift. Twisted edges lift to one edge carrying every incidence twice; an
  untwisted edge lifts to two edges with sum 2π each.

### 1.3 Where Corollary A′ and Conjecture 4.1 now stand

**Corollary A′ (proved).** If P is contractible with tw(P) ≥ 2 and T(P) has a π-angle structure, then:
* ∂M̃(P) is incompressible;
* M̃(P) is not a handlebody;
* Γ(P) is not free.

Its inputs are now:
* Theorem A (§1.1, with Round 45's Lemmas 1.1–1.3; standard PL facts);
* Corollary D′ (§1.2; standard PL facts);
* Round 36's Theorem 1.3′ (external: loop theorem, Kurosh, Poincaré, Livesay).

**Conjecture 4.1 (Round 46 Corollary 1.7) is proved**, modulo these, Rado's theorem and Euler circuits. Every
contractible special polyhedron with all cells twisted has non-free Γ(P).

**Second proof (§4, Corollary 4.3).** Theorem C proves Conjecture 4.1 from Round 36's Theorem 1.3′ (ii) ⇒ (iii),
Proposition D and van Kampen alone. When all cells are twisted, the label holonomy descends to Γ(P) for free, and a free
Γ would give a component of ∂N(P) with only V of its 4V triangles. The two proofs share only Theorem 1.3′ and
Proposition D.

## 2. Lean: Theorem B's combinatorial core

`lean/ACResearch/Round47/StableB.lean` (namespace `ACResearch.Round47.StableB`). It compiles with
`lake env lean ACResearch/Round47/StableB.lean` in about 3 s. There is no `sorry` and no `native_decide`, and
`#print axioms` on all 11 theorems below shows only `propext`, `Classical.choice` and `Quot.sound`
(`covers_of_connected` uses none).

| theorem | content |
|---|---|
| `endSum_uniform` | Lemma 1.3, local form. If the six corner coefficients at a vertex are equal on opposite corners, the four end coefficients (sums over the three corners at an end) are equal. Corner indices follow `PAIRS`. |
| `cell_indicator_uniform` | Lemma 1.3 for the indicator of a set X of cells closed under the three pairing edges at v. |
| `const_of_jump_zero`, `encode_injective` | The core of Lemma 1.4: a chain on an Euler circuit is determined by its value on one traversal and its jumps. On `ZU` the jumps are zero at U-transitions and constant on the transitions of a vertex. |
| `finrank_ZU_le` | Lemma 1.4, circuit form: dim ZU ≤ 1 + \|Uᶜ\|. |
| `graphZU_le_ZU`, `finrank_graphZU_le` | Cycles of the 4-regular graph, uniform on U, in circuit coordinates lie in ZU. Hence any space of them has dim ≤ 1 + \|W\| = V + 1 − \|U\| when τ is onto the V vertices. |
| `card_le_finrank_of_disjoint` | Steps 2–4 of Theorem B: m disjoint non-empty cell sets, injective boundary (H₂(P; F₂) = 0) and boundaries in Z give m ≤ dim Z. |
| `covers_of_connected`, `covering_choice` | Step 6: in a connected graph with ≥ 2 nodes every node is an end of an edge, so a rainbow spanning tree's pairings cover every cell. |
| `covers_twice_of_deg` | Multiplicity two at the untwisted cell, for §3. |

Not formalised:
* Rado's theorem (Lemma 1.2);
* the existence of an Euler circuit in a connected 4-regular multigraph;
* the bookkeeping that assembles the components of K_U into the theorem.

The first is the one deep external input. A direct augmenting-path proof for colour classes of size 3 is still open as
a formalisation target.

## 3. The tw = V layer (one untwisted cell)

### 3.1 Statements

Let P be a special polyhedron with V vertices, V + 1 cells, and exactly one untwisted cell u. Targets are n_f = 1 for
twisted cells and n_u = 2.

**Lemma 3.1 (proved).** The following are equivalent:
1. T(P) has a 0/1 π-angle structure.
2. One can choose a pairing p_v at every vertex such that every twisted cell has at least one corner paired by the
   chosen pairing, and u has at least two such corners, counted with multiplicity (both corners of one pairing may lie
   in u).

A rainbow spanning tree of K(P) in which u has degree ≥ 2 gives (2). In Lean: `covering_choice` with
`covers_twice_of_deg`.

*Proof.*
* (1) ⇒ (2). The chosen corners (angle π) are pairwise opposite at every vertex, so they lie in one pairing.
* (2) ⇒ (1). Select one paired corner for each twisted cell and two for u. Give them angle π and all other corners 0.
  * Cell sums are 1 and 2 as required.
  * At every vertex the selected corners lie in the two opposite corners of p_v, so every truncation triangle contains
    at most one of them.
* The tree. Every cell is a node of the tree. u, of degree ≥ 2, is an end of tree edges of two colours v₁ ≠ v₂, which
  gives two paired corners of u. ∎

**Lemma 3.2 (exact criterion; proved, as Round 45 Lemma 2.2 with targets n_f).** T(P) has a π-angle structure iff for
every weight vector y: cells → ℝ≥0,

  Σ_v μ_v(y) ≥ Σ_f n_f y_f,  where μ_v(y) = max( max over pairings of y(c) + y(c̄),  max over ends t of ½ Σ_{c ∋ t} y(c) ).

The proof is Farkas' lemma over the product of fractional matching polytopes, as in Round 45. With y = 1_S for a set S
of cells this gives a *subset obstruction*, which the program checks exactly.

Necessary conditions:
* |u| ≥ 2: an untwisted monogon kills (E), by Round 45 Lemma 2.3.2;
* tw ≥ 2, i.e. V ≥ 2.

### 3.2 Computation (computed)

`experiments/round47_stable_twv.py` (run with `python3 -I -B`) reads every contractible FQW row with
nontrivial_bundles = V.
* It rebuilds the gluing and the cells with Round 45's checked code; twisting must equal FQW's `trivial_j`.
* It decides exhaustively, over the 3^V pairings:
  * COV2, condition (2) of Lemma 3.1;
  * TREE, whether some rainbow spanning tree exists;
  * TREE2, whether one exists with deg u ≥ 2.
* For rows without COV2 it decides the LP exactly:
  * first by the subset obstructions of Lemma 3.2;
  * otherwise by Round 45's exact feasibility LP (`solve_feas`), with Farkas certificates re-checked exactly.
* The run with subset obstructions reproduces the LP-only run verdict for verdict on all 11,442 rows at V = 5 (md5 of
  the verdict columns identical).

Freeness:
* Round 39's `resid39`: residual 0 certifies Γ ≅ (ℤ/2)^{*V}.
* On the rows without a structure and with residual > 0, Round 37's `exact37` (non-freeness certificates in
  `certificates/round47_stable_twv_nfcert.txt`, checked by `experiments/round37_stable_certcheck.py`).
* On the rest, the A₅ count (`a5_40`; free value 16^V).

| V | rows | TREE2 | COV2 only | fractional only | no structure | of these: free (resid 0) | certified non-free (exact37) | open (exact37 flags) |
|---|---|---|---|---|---|---|---|---|
| 2 | 6 | 1 | 1 | 0 | 4 | 4 | 0 | 0 |
| 3 | 62 | 20 | 2 | 0 | 40 | 39 | 0 | 1 |
| 4 | 751 | 316 | 32 | 0 | 403 | 341 | 54 | 8 |
| 5 | 11,442 | 5,510 | 457 | 22 | 5,453 | 4,190 | 1,186 | 77 |
| 6 | 182,585 | 93,352 | 6,301 | 443 | 82,489 | 58,096 | 1,806 of a 2,017-row sample (§3.3) | 211 of the sample |

(V = 1: the single tw = 1 row has F = 2 cells and no structure, as Lemma 2.3.1 of Round 45 requires.)

**Findings.**
1. **Falsification test passed.** No row with a structure has residual 0, so no certified free row has a structure.
   This is Corollary A′'s prediction, now on every tw = V row with V ≤ 5 (and V = 6, §3.3).
2. **TREE2 is not necessary.** 32 + 457 rows have 0/1 structures but no rainbow tree with deg u ≥ 2. 22 rows (V = 5)
   have only fractional structures.
3. **Structure ⇎ non-free.** At V = 4 and V = 5 there are 54 and 1,186 rows that are certified non-free by exact37
   (idx2 and idx3 covers) and carry no π-angle structure. The tw = V layer cannot be decided by π-angle structures. A
   characterisation of the structured classes is Lemma 3.2 itself:
   * the subset obstructions certify 4,550 of the 5,453 structureless rows at V = 5;
   * the other 903 need fractional weights.
4. **Rainbow trees everywhere.** Every one of the rows has a rainbow spanning tree (TREE = Y). Theorem B requires this,
   since FQW's rows are acyclic, so H₂(P; F₂) = 0. This checks Theorem B on polyhedra with an untwisted cell.
5. **|u| and freeness.** Tabulating by the number of corners |u| of the untwisted cell:
   * every row with residual 0 (certified free) has |u| odd: 39, 341, 4,190 rows at V = 3, 4, 5, with
     |u| ∈ {1, 3, 5, 7, 9};
   * every structureless row with |u| even is certified non-free by exact37;
   * the 1 + 8 + 77 rows that are left open (exact37 flags them) all have |u| ∈ {5, 7, 9}. The A₅ count equals
     the free value 16^V for the 1 + 8 rows at V = 3, 4. **The 77 rows at V = 5 were not A₅-counted.**

**Conjecture 3.4 (now proved: Corollary 4.4 of Theorem C, §4).** If P is contractible with exactly one untwisted
cell u and |u| is even, then Γ(P) is not free.

A natural route is the length-parity homomorphism ψ: Γ → ℤ/2 (every edge ↦ 1). It is well defined exactly when |u| is
even, and then ψ + w is the sign of the face-pairing permutations. That route gave no contradiction with
Γ ≅ (ℤ/2)^{*V}. The proof in §4 uses the full S₄ label holonomy instead of its sign.

### 3.3 V = 6 (computed)

The same pipeline ran on all 182,585 contractible rows with tw = V = 6 (`round47_stable_twv.py`, 21 min; `resid39`,
41 s).

| V | rows | TREE2 | COV2 only | fractional only | no structure | of these: free (resid 0) | no structure, resid > 0 |
|---|---|---|---|---|---|---|---|
| 6 | 182,585 | 93,352 | 6,301 | 443 | 82,489 | 58,096 | 24,393 |

* **Falsification test of Corollary A′ passed again.** All 58,096 certified free rows lie in the "no structure"
  column. No row with a π-angle structure is certified free.
* **Theorem B.** TREE = Y on all 182,585 rows (`grep -c tree=N` gives 0).
* **|u| parity.**
  * All 58,096 free rows have |u| odd.
  * The 60,904 rows with |u| even split into 51,092 with a structure and 9,812 without; none of them is free.

  Corollary 4.4 below proves that all of them are non-free.
* **exact37 on the 24,393 open rows: partial, because of the time budget.**
  * It ran on rows 1–2,000 and 2,001–4,000 of `open6.lt`, with a 600 s cap per chunk, and finished
    1,796 + 221 = 2,017 rows.
  * It produced **1,806 certificates**: idx2 1,519 and idx3 287. `round37_stable_certcheck.py` accepts all of them.
  * It flagged 211 rows.
  * **All 258 rows with |u| even in this sample are certified.** This is an independent check of Corollary 4.4 at
    V = 6.
  * The 211 flagged rows all have |u| odd.
  * The remaining 22,376 open rows were not run.

## 4. Theorem C: a label-holonomy parity obstruction (new)

The following was found while trying to prove Conjecture 3.4. It needs no angle structures and no normal surfaces.

**Setting.**
* Vertex v of P ↔ tetrahedron Δ_v with labels {0, 1, 2, 3}. End i of v is the edge of P at v dual to the face of Δ_v
  opposite label i.
* An edge e of P from end i of v to end j of w carries its face gluing. Extend it to the bijection
  π_e: labels(v) → labels(w) with π_e(i) = j.
* For an edge path γ in the singular graph G of P, hol(γ) is the composite of the π_e along γ (π_e⁻¹ when e is
  traversed backwards). On closed paths at v₀ this is a (anti-)homomorphism hol: π₁(G, v₀) → Sym(labels(v₀)) ≅ S₄.
  This is the "group of projectivities" of the pseudo-triangulation T(P) (Joswig; Rubinstein–Tillmann).

**Lemma 4.1 (proved; computed check).** Start the boundary walk of a cell f at a corner where it enters v at end s and
leaves at end t, and let {c, d} = {0,1,2,3} ∖ {s, t} be the dual tetrahedron edge. Then

  hol(∂f) = (s t)^{|f|} (c d)^{tw(f)},

where |f| is the number of corners of f, and tw(f) = 1 if f is twisted and 0 otherwise.

*Proof.* Let the next edge e go from v (end t) to w (end s′).
* π_e(t) = s′ by definition.
* The tetrahedron edge {c, d} lies in face t, and the gluing carries it to the tetrahedron edge {c′, d′} of Δ_w dual
  to the next corner of f (f is dual to one edge class of T(P)). So π_e{c, d} = {c′, d′}, and hence π_e(s) = t′.

So every step exchanges "entering" and "leaving" and preserves the dual edge. After |f| steps the walk is back at the
starting corner:
* {s, t} is swapped iff |f| is odd;
* {c, d} is swapped iff the edge class returns reversed, which is the definition of a twisted cell (it is what makes
  the midpoint a cone point in Proposition D). ∎

*Computed check.* `experiments/round47_stable_parity.py` retraces every cell walk of every contractible FQW row with
V ≤ 4 (V = 2–4: 17 + 239 + 4,676 rows) and asserts the formula. There were no failures.

**Theorem C (proved, modulo Round 36's Theorem 1.3′, as for Corollary A′).** Let P be a contractible special
polyhedron with tw(P) = k ≥ 1 in which every untwisted cell has an even number of corners. Then Γ(P) ≇ (ℤ/2)^{*k}:
Γ(P) is not free.

*Proof.*
1. **hol descends to Γ.**
   * By Lemma 4.1, hol(∂f) = 1 for every untwisted cell, because |f| is even.
   * hol(∂f)² = 1 for every twisted cell, because (s t) and (c d) commute and are involutions.
   * Conjugating relators by paths from v₀ does not change this. So hol kills the normal closure of
     {∂f (untwisted), (∂f)² (twisted)}, and descends to hol: Γ(P) → S₄.
2. **The boundary surface.** Let Σ = ∂N(P), triangulated by the 4V truncation triangles (v, i). The triangle (v, i)
   is glued to (w, π_e(i)) across each of the three edges e at the ends j ≠ i of v.
   * By Proposition D (§1.2), N(P) ≅ O(P), with the cone points at interior points away from Σ.
   * π₁(N(P) ∖ cone points) = Γ(P), by van Kampen over the truncated tetrahedra (dual 1-skeleton = G; an untwisted
     edge class gives ∂f; a folded edge minus its cone point gives (∂f)²).
   * A loop in Σ through triangle centres, pushed into N, crosses the hexagons of the edges it uses. So its image in
     Γ(P) is the class of its projected edge path γ ∈ π₁(G, v₀).
   * Along that path the label of the current triangle is transported by the π_e. Hence **hol(γ) fixes the label i₀**
     of the base triangle (v₀, i₀).
3. **The free case.** Suppose Γ(P) ≅ (ℤ/2)^{*k}.
   * Theorem 1.3′ (ii) ⇒ (iii) gives O(P) ≅ ♮^k cone(RP²). So Σ ≅ #^k RP² is connected.
   * π₁(Σ) → Γ(P) is onto: each ℤ/2 factor is generated by a loop in its RP² summand, and cone(RP²) minus the cone
     point is RP² × (0, 1].
   * With step 2, every element of hol(Γ(P)) fixes i₀.
4. **A consistent labelling.**
   * Define ℓ(v) = hol(δ)(i₀) for any edge path δ from v₀ to v. This is well defined by step 3, because G is
     connected.
   * Then ℓ(w) = π_e(ℓ(v)) for every edge e from v to w.
   * So the set {(v, ℓ(v))} of V triangles is closed under the adjacency of Σ, and is a union of components of Σ.
   * But Σ is connected and has 4V > V triangles. Contradiction. ∎

**Corollary 4.2 (the general obstruction, proved).** For contractible P with tw ≥ 1 the following hold.
* hol descends to Γ(P) iff every untwisted cell is even (Lemma 4.1).
* In that case Γ(P) is not free.

Equivalently, **in a free row some untwisted cell has odd length.** The hypothesis cannot be weakened within this
method.

**Corollary 4.3 (Conjecture 4.1, second proof).** If every cell of a contractible P is twisted, the hypothesis of
Theorem C is vacuous, so Γ(P) is not free. This is Round 46's Corollary 1.7.

The proof uses only:
* Theorem 1.3′ (ii) ⇒ (iii) (external pieces as in Round 36);
* Proposition D;
* van Kampen.

It does not use Theorem A, normal surfaces, Corollary D′, Rado's theorem or Theorem B. Conjecture 4.1 now has two
independent proofs.

**Corollary 4.4 (Conjecture 3.4 is proved).** If P is contractible with exactly one untwisted cell u and |u| is even,
then Γ(P) is not free. This covers all 1 + 7 + 201 + 3,340 + 60,904 rows with |u| even at V = 2–6, whether or not they carry a π-angle
structure.

*Independent check.* At V = 4 and V = 5 the rows with |u| even split as follows:
* the structured ones (168 and 2,734) are non-free by Corollary A′, a different proof;
* the structureless ones (33 and 606) all have accepted exact37 certificates (§3.2);
* resid39 certifies none of them free.

At V = 6, resid39 certifies none of the 60,904 free. The exact37 sample is in §3.3.

**Corollary 4.5 (tw = 0; external, re-proved here).** Every contractible special polyhedron with tw = 0 has a cell with
an odd number of corners.

*Proof.*
* M = N(P) is a compact contractible 3-manifold.
* H₁(M, ∂M) ≅ H²(M) = 0, so ∂M is connected.
* hol kills every ∂f, so it descends to π₁(P) = 1.
* Step 4 above then applies.

No Poincaré conjecture is needed. In triangulation language: the one-vertex triangulation of S³ dual to a special spine
of B³ is never even. This is a case of Rubinstein–Tillmann's theorem that an even triangulation of a closed 3-manifold
with one vertex has non-cyclic π₁ (external: J. H. Rubinstein and S. Tillmann, *Even triangulations of n-dimensional
pseudo-manifolds*, Algebr. Geom. Topol. 15 (2015) 2947–2982, arXiv:1406.1002; I read only the abstract). Theorem C is
the orbifold version of this idea, with folded edge classes. I have not checked whether their framework already allows
folded edges.

**Computed checks of Theorem C.** The independent check uses non-freeness certificates.
* **Falsification test.** Every contractible FQW row with V ≤ 4 and tw ≥ 1 was split by E = [all untwisted cells
  even] (`round47_stable_parity.py`).
  * E-rows: 3, 20, 448 at V = 2, 3, 4. Of these, `resid39` certifies 0 free.
  * Non-E rows: `resid39` certifies 10 of 11, 175 of 199 and 3,510 of 4,100 free.
* **Independent check.** `exact37` produces a non-freeness certificate for **every** E-row: 3/3, 20/20, 448/448
  (kinds idx2/idx3/idx4: V = 4 has 391/53/4). `round37_stable_certcheck.py` accepts all 471. These certificates are in
  `certificates/round47_stable_parity_nfcert.txt`.
* **Rows with tw = 0 or tw = 1.** Every such row has E false (V ≤ 4). For tw = 0 this is Corollary 4.5.

**Lean status.** Step 4 is in Lean, in `lean/ACResearch/Round47/StableC.lean` (it compiles; no `sorry` or
`native_decide`):
* `labelled_closed` (no axioms): the labelled triangles are closed under reachability;
* `not_connected_of_consistent_label` (`propext`): a consistent labelling means Σ is not connected;
* `not_connected_of_transport` (`propext`): the same, with ℓ consistent with the edge transports π_e.

Not formalised: Lemma 4.1 (finite combinatorics, a good target), the descent of hol to Γ, and the topology
(Theorem 1.3′, Proposition D, π₁(Σ) → Γ onto).

## 5. Q3 and Conjecture 1.8

These were not attempted beyond the consistency checks above, for lack of time. Theorem C gives no AC information.
It decides only freeness of Γ(P), which is an obstruction to the trivial orbifold, not to AC-triviality of a
presentation.

## 6. Files and reproduction

All commands run from the repository root, with `S` as above and `FQW=/tmp/claude-0/s/481689775154/scratchpad/public44/dl_fqw/repo` (untrusted data, parsed only by these scripts with `python3 -I`).
* `experiments/round47_stable_runs.sh`: the full command list. The binaries are built as in Round 45
  (`round45_stable_runs.sh S FQW build`).
* `experiments/round47_stable_twv.py FQW V PREFIX` writes the tw = V tables. `results/round47_stable_twv_v{2,3,4,5}.tab`
  and `results/round47_stable_twv_v6.tab.gz` hold one line per row: FQW name, cov2, tree, tree2, maxdegu, lp, ulen,
  uvert, short, lens, and the obstruction where there is one.
* `experiments/round47_stable_twvjoin.py PREFIX --open OUT.lt` joins the tables with `resid39` and writes the
  (kind, freeness) tallies to `results/round47_stable_twv_tallies.txt`.
* `experiments/round47_stable_parity.py FQW V PREFIX` runs the Lemma 4.1 check and the E/O split. Its tallies are in
  `results/round47_stable_parity_tallies.txt`.
* Certificates, all checked by `python3 -B experiments/round37_stable_certcheck.py FILE`:
  * `certificates/round47_stable_twv_nfcert.txt`: 3,046 non-freeness certificates for the tw = V open rows
    (54 at V = 4, 1,186 at V = 5, 1,806 from the V = 6 sample), all accepted;
  * `certificates/round47_stable_parity_nfcert.txt`: the 471 E-rows.
* `lean/ACResearch/Round47/StableB.lean`: §2. `lean/ACResearch/Round47/StableC.lean`: step 4 of Theorem C (§4).

## 7. Leads for Round 48

1. **Formalise Theorem C in Lean, and push it further.**
   * Formalise Lemma 4.1 and the labelling argument of step 4 (pure combinatorics, with Σ's connectivity and the
     surjectivity as hypotheses).
   * Generalise the obstruction: replace S₄ by other representations attached to the triangulation, for example
     the action on the three pairings or on corners with signs. The aim is to reach rows where some untwisted cell is
     odd, such as the 1 + 8 + 77 flagged tw = V rows with |u| ∈ {5, 7, 9}.
2. **Decide the flagged rows.**
   * The 1 + 8 + 77 tw = V rows with odd |u| are neither certified free nor non-free.
   * Their A₅ counts equal the free value at V = 3, 4; the V = 5 rows have not been counted.
   * Next tools: larger exact37 bounds, PSL(2, q) counts, and the Round 39 residual with more moves.
   * Theorem C says nothing about them, so any of them is a candidate for a free row without odd-cell structure.
3. **Combine Theorems B and C into a classification of the free classes on FQW's tables.**
   * Every free row has an odd untwisted cell (Theorem C) and no π-angle structure (Corollary A′).
   * Test whether "odd untwisted cell and no π-angle structure" is sufficient, by running exact37 on the V = 5, 6
     structureless rows with an odd cell.
   * A counterexample, that is a non-free row of this kind, would point to the next obstruction.
