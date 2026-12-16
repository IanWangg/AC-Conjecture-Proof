# Round 45 — track thick: Lackenby's thickenability criterion as an exact test on the candidates' AC components

Researcher track `thick`, 2026-12-15. Labels: **Lean** (kernel-checked), **proved** (complete argument written
here), **computed** (reproducible run plus an independent second check), **conjectured**, **heuristic**,
**external** (a published statement read in its source during this round), **open**.

**No disproof is claimed.** No state of any candidate component is thickenable, so the criterion eliminates no
candidate. This is a computed bound, not an obstruction: the components are cut off at a length cap.

## 0. Summary

1. **What Lackenby's Theorem 1.3 covers (external, read verbatim; §1.1).** "Any thickenable balanced presentation
   of the trivial group can be converted to a standard presentation using Andrews-Curtis moves" (arXiv:2606.06122,
   Theorem 1.3; proof via Guo, Waldhausen's theorem and a new commutation lemma, or via Kaneto's theorem).
   *Thickenable* means that the presentation 2-complex embeds in **some** 3-manifold. No orientability, no
   reducedness of the relators and no basis normalisation is assumed. Relators are words in the free semigroup.
2. **Reductions (proved; §1.2–1.5).**
   (i) AC-triviality is invariant under Aut(F₂). The elimination logic is in Lean (`Round45/ThickReduction.lean`).
   (ii) A thickening of a presentation complex of the trivial group is orientable.
   (iii) A two-generator complex is thickenable if and only if its relators, as cyclic semigroup words, are read by
   two disjoint simple closed curves on the boundary of the genus-2 handlebody, with respect to a meridian system.
   (iv) *Reducedness lemma* (wave/bigon argument): if some semigroup realisation of some Aut-image is thickenable,
   then so is the cyclically reduced realisation of some Aut-image. Restricting to cyclically reduced words therefore
   loses nothing.
3. **Exact polynomial test (proved + external + computed; §2).** With Zieschang's theorem (1965; in the form of
   Quintanilha 2017, Theorem 2.31; external, read verbatim) and the disk-busting lemma (proved), the following holds
   for every Aut-orbit of a balanced presentation of the trivial group other than that of (x, y). *Some*
   presentation in the orbit, in any semigroup realisation, is thickenable if and only if *every* Whitehead-minimal
   representative has an admissible planar Whitehead graph.
   A skeleton lemma for 4-vertex plane multigraphs (proved) makes the latter test exact and polynomial. It was
   validated against lineage W's exhaustive tester on **4,238 pairs with 0 disagreements**. **739 positive
   witnesses** were checked by W's evaluator and by a separate own check: **all valid**.
4. **Main computation (computed; §3).** Every stored orbit of the 24 closed components of Round 44 public was
   tested: C4, R107, V20b, V22, R48, R137, U18a, V20a, V20c, F₈, F₉, E(4)–E(7), E(9)–E(12), C1, AK(3), P1, P2, and
   the AK(2) control. The three partial components R325, C3 and U18c were tested as well. In total
   **12.07 million Aut-orbits and 13.14 million minimal representatives**.
   **Result: 0 thickenable orbits in every component except the AK(2) control, which has 43** (including (x, y)).
   Level-set overflows: 0. Zieschang inconsistencies: 0. Minimal representatives with a cut vertex: 0. Non-planar
   Whitehead graphs: impossible in rank 2. Every failure is therefore an "incompatible rotations" failure. Across
   the 20 closed programme components it splits as NO_TX 90.8 %, NO_TY 8.8 %, TRACE 0.4 % (§3.2).
5. **Second checks (computed; §3.3).**
   (a) A test independent of Zieschang's theorem: every Aut-image of length ≤ L_min + 4 of every orbit of C4, R107,
   V20b and V22 was tested directly. That is 1,224,028 longer representatives, **0 thickenable**. On AK(2), 197 of
   460,114 longer representatives are thickenable, and all of them lie in orbits whose minimal representatives are
   thickenable.
   (b) Lineage W's GF(2) parity obstruction, an independent code and criterion, was run on every orbit key, and
   each obstruction was verified by W's certificate checker. Results: C4 **197,112/197,112**, R107
   **188,974/188,974**, V20b **375,869/375,869**, and V22 on its first 200,000 of 554,515 keys **200,000/200,000**
   (time budget). That is 961,955 keys with 0 inconclusive and 4.46·10⁶ verified XOR equations.
6. **Public lists (computed; §3.5).** Of the 83,797 distinct public Aut-orbits, 24 are thickenable. All 24 are
   tagged AC-trivial. None of the 1,155 SAIR-unsolved, 182 unsolved(2024) or 272 MS-benchmark orbits is
   thickenable.
7. **Heuristic (§3.6).** Thickenability is rare even among AC-trivial presentations: 24 of 77,451 AC-trivial public
   orbits. AK(2) and U18b themselves are AC-trivial but not thickenable. The negative result is therefore weak
   evidence about AC status.
8. **Why nothing was found (computed + conjectured; §3.7).** An unbiased census covered every balanced orbit with
   minimal length ≤ 14 and determinant ±1, 4,004 orbits in all. **Every one of the 24 thickenable trivial-group
   orbits reaches (x, y) inside its closed component at cap = its own length.** The other 4 thickenable orbits
   have non-trivial groups (GAP). Three have order 120, presumably genus-2 diagrams of the Poincaré sphere.
   *Conjecture M:* this holds for every thickenable trivial-group orbit.
   Under M the scan of the expanded parts of the components is implied by the absence of (x, y) (proved). So in rank 2, Lackenby's
   criterion can beat direct search only through "hard" thickenable presentations that violate M.

## 1. What Lackenby's theorem covers

### 1.1 Statements (external; arXiv:2606.06122 v1, "The stable Andrews-Curtis conjecture and thickenable presentations of the trivial group", read in the PDF)

* Presentations: "we have viewed the relations in a presentation ⟨x1, …, xn | r1, …, rn⟩ as elements of the free
  semi-group on the generators and their inverses" (§6). The AC moves are (0) insert or remove x x⁻¹, (1) invert a
  relation, (2) replace r_i by r_i r_j or r_j r_i, (3) conjugate by a generator. The standard presentation is
  ⟨x₁,…,x_n | x₁,…,x_n⟩.
* Definition (Introduction): P is *thickenable* if "K embeds in some 3-manifold", where K is the presentation
  2-complex. The paper remarks that "it is easily checked whether or not a group presentation is thickenable, via an
  algorithm of Neuwirth".
* **Theorem 1.3.** "Any thickenable balanced presentation of the trivial group can be converted to a standard
  presentation using Andrews-Curtis moves."
* Proof structure.
  * Theorem 6.3 (Guo's argument). N(K) ∪ B³ = S³, with the natural Heegaard splitting: H₁ is the 0- and 1-handles,
    D₁ the cocores of the 1-handles, D₂ the cores of the 2-handles. By Waldhausen's Theorem 6.1 the splitting is
    standard. Disc slides (Lemma 6.2) then give a "Q*-transformation" (AC moves and Nielsen moves).
  * Theorem 6.4 (new). A Q*-transformation to the standard presentation can be replaced by AC moves alone
    (commutation Lemma 6.5). Kaneto's Theorem 6.6 is an alternative.
  * "Unfortunately, the proof appears to give no information about the number of Andrews-Curtis moves."
* Lackenby's own caveat for free-group relations: "thickenability is not immediately well-defined, since it might
  be possible that one semi-group realisation of the relations is thickenable whereas another is not" (§6).
  Reduction (iv) below settles this for the orbit-level question.
* Relevance to the stable conjecture (Introduction): the stable AC conjecture "is therefore equivalent to the
  assertion that any balanced presentation of the trivial group can be converted into a thickenable presentation
  using stable Andrews-Curtis moves". Theorem 1.2 gives the bound SAC(P) ≤ 2^(2^(cℓ²)), c = 2·10⁶, for
  thickenable P.

### 1.2 Semigroup words versus reduced words (proved)

Move (0) identifies semigroup words with their free reductions, so AC-equivalence in Lackenby's sense, restricted
to free reductions, is ordinary AC-equivalence (moves (1)–(3) on reduced words, followed by free reduction).
AC-triviality is therefore the same notion in both settings. Thickenability is *not* invariant under move (0).
That is what (iv) handles.

### 1.3 Reduction (i): Aut-invariance and the elimination logic (proved; Lean)

If σ ∈ Aut(F₂) and U ~AC V, then U is AC-trivial as soon as σ(V) is.

*Proof.* An endomorphism maps AC paths to AC paths (Round 24 `ACEquiv.map`). Take τ = σ⁻¹. Then V = τ(σ(V)) ~AC
τ(basis). τ(basis) is AC-trivial because τ is a product of Nielsen maps, and each Nielsen map applied to the basis
is a sequence of AC moves (Round 24 `nielsenMul_mem`, `nielsenInv_mem`, `FixesBasisClass.comp`). Nielsen's
generation theorem is classical. ∎

In Lean: `lean/ACResearch/Round45/ThickReduction.lean`.
* `isACTrivial_of_comp` and `isACTrivial_of_state`: the descent along σ with a basis-class-fixing left inverse τ.
* `normalClosure_comp_eq_top`: the transported state still presents the trivial group, so Lackenby's hypothesis
  holds.
* `isACTrivial_of_thick_state`: the full elimination step, with Theorem 1.3 as an explicit hypothesis on an
  abstract predicate `Thick`.

No `sorry`, no `native_decide`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for all four.
Compile: `lake env lean ACResearch/Round45/ThickReduction.lean` takes 4–6 s (rechecked at the end of the round).

### 1.4 Reduction (ii): orientability (proved)

If K = K(P) embeds in a 3-manifold M and π₁(K) = 1, a regular neighbourhood N(K) is a compact 3-manifold with
π₁(N) = 1. A non-orientable manifold has a connected orientation double cover, hence an index-2 subgroup of π₁.
So N is orientable. The regular neighbourhood H ⊂ N of the 1-skeleton (one vertex, two edges) is therefore an
orientable genus-2 handlebody. ∎

### 1.5 Reductions (iii) and (iv): curves on the genus-2 handlebody (proved)

Let H = B ∪ h_x ∪ h_y be the orientable genus-2 handlebody, and let D_x, D_y be the cocores of the 1-handles (a
meridian system). A closed curve on ∂H transverse to ∂D_x ∪ ∂D_y *reads* the cyclic semigroup word that records its
signed crossings.

**(iii)** ⟨x, y | r₁, r₂⟩ (semigroup words) has an orientable thickening ⟺ there are disjoint simple closed curves
c₁, c₂ ⊂ ∂H that read r₁ and r₂ exactly, as cyclic words, including any cancelling pairs.

*Proof.* (⇒) Inside N(K), take H = N(K¹). The rest of N(K) consists of 2-handles, attached along disjoint simple
closed curves c_i ⊂ ∂H. Each time the attaching path of the i-th 2-cell traverses an edge, c_i runs once along the
corresponding 1-handle, in the same direction, and so crosses its cocore once. A traversal x x⁻¹ gives two
consecutive crossings of D_x with opposite signs. So c_i reads r_i letter for letter.

(⇐) Isotope c_i to run straight through the 1-handles. Cone each arc of c_i ∩ ∂B to the centre of B, and each
arc in a 1-handle I × D² to its core. Cone segments from distinct points meet only on the core graph Γ. So
Γ ∪ cone(c₁) ∪ cone(c₂), together with the cores of 2-handles attached along c₁ and c₂, is a 2-complex embedded
in M = H ∪ 2-handles. Its 2-cells are attached along loops that traverse Γ as r₁ and r₂ prescribe, with pauses
at the vertex. Collapsing the paused boundary arcs of a disc gives a disc, so the complex is homeomorphic to K(P).
∎ (This is the standard correspondence; compare Lackenby §6 and Quintanilha §2.)

**(iv) Reducedness lemma.** Suppose disjoint c₁, c₂ read w₁, w₂ with respect to Δ = {D_x, D_y}, and some w_i is
not cyclically reduced. Then one of the following holds:
(a) an isotopy of c₁ ∪ c₂ through disjoint curves lowers |C ∩ ∂Δ| by 2, deleting a cancelling pair from a reading;
(b) there is a meridian system Δ′ = {D′, D_other} with |C ∩ ∂Δ′| < |C ∩ ∂Δ|.

Consequently, after finitely many steps there is a meridian system Δ* for which both readings are cyclically
reduced. The readings w.r.t. Δ* are the cyclic reductions of σ(w₁), σ(w₂), where σ ∈ Aut(F₂) is the change of
basis. Hence **if some semigroup realisation of some Aut-image of P is thickenable, then the cyclically reduced
realisation of some Aut-image of P is thickenable** (by (iii)).

*Proof.* A cyclic cancelling pair D^{±1}D^{∓1} in the reading of c_i gives an arc α ⊂ c_i between two consecutive
crossings of the same ∂D. Both endpoints of α lie on the same copy d⁺ of ∂D in the four-holed sphere
S = ∂H ∖ ∂Δ (cut open). α separates S. Let β, β′ be the two arcs of d⁺ between the endpoints of α.

*Bigon case.* Suppose the side S_β of α containing β contains none of the other three holes. Then S_β is a disc.
Every arc of C inside it has both endpoints on β, since curves are disjoint. An innermost such arc cobounds an
empty bigon with β, and the isotopy across it gives (a). The same applies if S_β′ contains no hole.

*Wave case.* Otherwise both sides contain holes. Cut D along the chord joining the endpoints of α and add a band
along α. This gives two properly embedded discs D′ and D″ with ∂D′ = β ∪ α′ and ∂D″ = β′ ∪ α″, where α′ and α″
are parallel copies of α. Both discs are disjoint from D_other. ∂D′ meets C only in the crossings interior to β,
and ∂D″ only in those interior to β′. Therefore |∂D′ ∩ C| + |∂D″ ∩ C| = |∂D ∩ C| − 2, and each term is smaller
than |∂D ∩ C|.

Let V be H cut along D_other, a solid torus with ∂V ⊃ S. With suitable orientations
[∂D] = [∂D′] − [∂D″] in H₁(∂V). Since [∂D] ≠ 0, one of them, say ∂D′, is homologically non-trivial on the torus
∂V, so it is essential. An essential curve on the boundary of a solid torus that bounds a disc is a meridian.
So D′ is non-separating in V, and {D′, D_other} is a meridian system, which gives (b).

The free homotopy classes of the c_i do not change. A cyclically reduced reading is the cyclically reduced
representative of the class in the dual basis. ∎ (This is the classical Whitehead wave argument, written out
for rank 2.)

## 2. An exact polynomial test

### 2.1 External statements (read verbatim in the sources)

* Quintanilha, *Curves on the boundary of handlebodies* (MSc thesis, Bonn 2017; advisor Hensel).
  * **Definition 2.5.** A multiword Λ = {ω₁,…,ω_n} is geometric "if for some (hence any) [disk system] D, there is
    a multicurve {α₁,…,α_n} with each α_j a geometric realization of ω_j" (ω = ω_α: the curve reads the cyclic
    word exactly). A multicurve is a set of "pairwise disjoint simple closed curves".
  * **Definition 2.13 / Proposition 2.14.** "A ribbon structure on a word graph is admissible if the cyclic orders
    are reversed by the bijections η_i … A multiword Λ in L_g is geometric if and only if there exists an
    admissible planar embedding of Wh(Λ)."
  * **Definition 2.17.** A multiclass is *separable* if F_g = G₁ ∗ G₂ non-trivially with each class having a
    representative in G₁ or G₂; otherwise it is *disk-busting*.
  * **Theorem 2.31 (Zieschang).** "Let A be a disk-busting multiclass of F_g and B° a free basis for F_g such that
    l_{B°}(A) is minimal among all bases. Then A is geometric if and only if Wh_{B°}(A) has an admissible planar
    embedding."
  * Proposition 2.7 warns that a geometric class can have a non-geometric reduced cyclic word in a non-minimal
    basis. Minimality is therefore essential.
* Zieschang, "Simple path systems on full pretzels", Mat. Sb. 66(108) (1965) 230–239 (AMS Transl. (2) 92 (1970)
  127–137). This is the original source. It was not read in this round; the statement is quoted from the thesis.
* Cashen–Manning, arXiv:0904.0724, Theorem 2.3: "[Berge, Heegaard documentation §11] If C is minimal, and w is
  geometric, then W(w, C) is planar" (deduced from Zieschang [Thm 1]). This is the same direction, without
  admissibility.

### 2.2 Disk-busting lemma (proved)

A pair (r₁, r₂) with ⟨⟨r₁, r₂⟩⟩ = F₂ is separable ⟺ its orbit is that of (x, y).

*Proof.* In rank 2 a non-trivial free splitting is F₂ = ⟨a⟩ ∗ ⟨b⟩ with {a, b} a basis. If each r_i is conjugate
into ⟨a⟩ or ⟨b⟩, the abelianisations of r₁, r₂ must generate ℤ². That forces {r₁, r₂} ~ {a^{±1}, b^{±1}}. ∎

The orbit of (x, y) is thickenable. Every other trivial-group orbit is disk-busting, so Theorem 2.31 applies to
every state of every candidate component.

### 2.3 Theorem A (orbit-level criterion; proved from Theorem 2.31)

Let O be the Aut(F₂)-orbit of a balanced pair presenting the trivial group, O ≠ orbit of (x, y). The following
are equivalent:
(a) some presentation whose relators are semigroup words representing (up to conjugacy and inversion) σ(r₁),
σ(r₂) for some (r₁, r₂) ∈ O and σ ∈ Aut(F₂) is thickenable;
(b) some Whitehead-minimal representative of O has an admissible planar Whitehead (word) graph;
(c) every Whitehead-minimal representative of O has one.

*Proof.* (a) ⇒ a cyclically reduced thickenable Aut-image, by (ii) and (iv). By (iii) it is a geometric
multiword, so the multiclass is geometric. By Theorem 2.31, applied to each minimal basis (each minimal
representative is the reading of the multiclass in a minimal basis), (c) holds. (c) ⇒ (b) is trivial.
(b) ⇒ (a) by Proposition 2.14 and (iii). ∎

So *one* test per minimal representative decides thickenability of all Aut-images of a state, in every semigroup
realisation. The R25 checkpoints store exactly one minimal key per orbit. The tester recomputes the whole minimal
level set modulo signed permutations and tests every member. Agreement among them is a consistency check of the
implementation against Theorem 2.31: **0 disagreements in 13.14 M representatives** (computed).

### 2.4 Rank-2 structure (proved)

* **Planarity is never the obstruction.** The Whitehead graph has 4 vertices x, X, y, Y. Its underlying simple
  graph is a subgraph of K₄, which is planar, and multi-edges can be drawn parallel. "Non-planar Whitehead graph"
  therefore never occurs as a failure reason in rank 2. (It does occur in rank ≥ 3.)
* **No cut vertex at a minimal representative.** Let v be a cut vertex of a connected Whitehead graph G, and let Z
  be a component of G − v not containing v⁻¹. Take A = Z ∪ {v}. The classical length formula for the Whitehead
  automorphism (A, v) is |φ(w)| − |w| = |E(A, Aᶜ)| − deg v (Whitehead; external, standard). Here it gives
  −|E(v, Z)| < 0, contradicting minimality. Computed: 0 of 13.14 M minimal representatives have a cut vertex,
  while 11 of the 460,114 longer AK(2) representatives (K = 4, §3.3) do.
* **Loops.** A loop needs a cancelling corner a a⁻¹, so there are none for cyclically reduced words.
* **Skeleton lemma.** In a planar embedding of a connected loopless multigraph G on 4 vertices, call two edges
  between the same pair *parallel* if they bound an empty digon face. The classes of the transitive closure are
  *bands*. The edges of a band are consecutive at both ends, in opposite cyclic orders. Collapsing every band gives
  a plane multigraph S (the skeleton) with no digon face. **S has at most one doubled pair, no tripled pair, and
  if {u, v} is doubled then {w, z} is not an edge.**

  *Proof.* Two non-parallel u–v edges form a closed curve whose two sides each contain a vertex. Otherwise an
  innermost pair of u–v edges inside would bound an empty digon. So w and z are separated, and the edge w–z cannot
  exist. Three u–v edges cut the sphere into three regions needing three further vertices; only two exist. If
  {u, w} were also doubled, its 2-cycle would lie in the closed side of the u–v cycle that contains w, and v and z
  would lie on the same side of it. Its inner side would then contain no vertex, which is impossible as before. ∎

  Consequently S is (a) a connected spanning plane subgraph of K₄ (if all six pairs occur, it is K₄, unique up to
  mirror image), or (b) a doubled pair {u, v} with w, z on opposite sides and edges only among u–w, u–z, v–w, v–z.

### 2.5 The algorithm and its exactness (proved; implementation `experiments/round45_thick_test.cpp`)

1. Enumerate the skeleton embeddings, up to mirror image, compatible with the set of vertex pairs that occur:
   rotation systems on 4 vertices with the component-corrected genus 0, no empty digon, at most one doubled pair.
2. Assign band weights: each band gets the full multiplicity m_uv; a doubled pair splits m_uv = k₁ + k₂ with
   k_i ≥ 1. This fixes the cyclic order of edge types at every vertex.
3. Choose the gluings. The 1-handle of x identifies position p at x with position t_x − p (mod d_x) at X, which
   is orientation reversing (admissible). Likewise t_y. A necessary three-letter filter prunes the twists: the
   multiset of (type of edge at p, type of edge at t − p) must equal the multiset of (previous, next) letters
   around the occurrences of x in the words.
4. Trace the closed curves. The pair is thickenable ⟺ for some choice the traced multiword is exactly
   {r₁, r₂} (cyclic words, up to inversion).

*Exactness.* (⇒) An admissible embedding of the labelled word graph determines skeleton, weights and twists, and
tracing reproduces the words, because each letter occurrence is a handle passage joining the darts η pairs.
(⇐) If tracing gives {r₁, r₂}, labelling each traced edge by the corner it represents yields an embedding of the
labelled word graph. Its η's are the gluings, which are orientation reversing. By Proposition 2.14 and (iii) the
presentation complex thickens. The filter only removes twists that violate a necessary condition. ∎

*Cost.* O(#skeletons · #splits · (d_x² + d_y² + #surviving twists · L)), polynomial in the length L. Measured:
C4's 197,112 orbits in 5.6 s; all 12.07 M orbits in 8.6 min on one core.

*Failure stages* (reported per orbit for the best representative):
* NO_TX: no orientation-reversing x-gluing passes the filter for any skeleton.
* NO_TY: x passes, y does not.
* TRACE: both pass, but no traced system reads the relators.

### 2.6 Validation (computed)

* **Against lineage W's exhaustive tester** (`experiments/thickening_rotations.cpp`, rotation enumeration),
  using `experiments/round45_thick_validate.py`:
  * run 1: all 343 classes of total length ≤ 8 (145 positive), plus 600 random pairs of length 9–12, seed 45;
  * run 2: all 1,849 classes of length ≤ 10 (389 positive), plus 2,000 random pairs of length 11–14, seed 4545.
    On 554 of the random pairs W did not finish within its budget. They are not compared, but the 5 positives
    among them were witness-checked.
  * **4,238 pairs compared, 0 disagreements.**
* **Witnesses.** Every positive carries labelled dart orders in W's numbering. These were checked by
  `experiments/round45_thick_witness_check.py`, which calls W's `analyse_orders` unchanged and adds an
  independent own check (permutation, opposite-order compatibility, face count, genus). Results:
  210 + 462 (validation), 43 (AK(2) component), 24 (public lists): **739 valid, 0 invalid.**
* **Controls (fixed basis).**
  * Thickenable: (x, y); (xxYYY, xxxYYYY), a genus-2 Heegaard diagram of S³ of torus-knot type; (xxx, y);
    (xxxxx, y); (xxxYY, xY); (xyXY, x).
  * Not thickenable, with W agreeing (minimal genus 1): (xxYYY, y); (xxyy, x).
  * Not thickenable: AK(3) (TRACE); C4 (NO_TY).
  * The orientation convention was fixed with x³ alone, a (3,1) torus curve. The opposite convention gives
    genus 0 and the same-order convention genus 1.
  * `--selftest` passes.

## 3. Results

### 3.1 The 56 presentations of `experiments/round44_public_candidates.py` (computed)

Every one is **not thickenable**, both in the given basis and at the orbit level (`results/round45_thick_candidates_initial.txt`).
The stages are:

| stage at orbit level | presentations |
|---|---|
| NO_TY | C4, R107, V20b, V22, R325, U18c, U17, the F_c, MS3 (both forms), P25 |
| NO_TX | U18a, V20a, V20a-decisive, V20c, R137, R48, C1, C2, P1, P2, E(n), B_n |
| TRACE | C3, U18b, AK(3), AK(4), AK(5) |

In the fixed basis as given, V20a-decisive and P25 are not Whitehead-minimal, and both reach TRACE there.

C2, E(8) and E(13) present non-trivial groups and are irrelevant to AC. For them the orbit-level verdict also needs
disk-busting, which §2.2 does not cover. Their minimal Whitehead graphs are 2-connected (K₄ support), which gives
disk-busting by the Whitehead–Stallings cut-vertex criterion (external, recalled, not read in this round).

This settles the INCOMPLETE entries of Round 44's thickening table (`results/round44_public_thickening_initial.txt`).
It agrees with W wherever W finished (C4, R48, AK3, AK4, P1, P2, MS3). U18b is AC-trivial (Round 26) and AK(2) is
AC-trivial, yet neither is thickenable. The converse of Theorem 1.3 fails visibly.

### 3.2 Components (computed; `results/round45_thick_component_reasons.txt`, `results/round45_thick_components.json`)

Components are those of Round 44 public: R25 engine, Aut-quotient AC graph, canonical length ≤ cap expanded,
orbits stored up to cap + 2. Every stored orbit O satisfies γ(K_O) ~AC (source) for some automorphism γ. *orbits*
counts all stored orbits, *expanded* the closed component (length ≤ cap), and *reps* the minimal representatives
modulo signed permutations.

| component | cap | orbits | expanded | reps | thick | NO_TX | NO_TY | TRACE |
|---|---|---|---|---|---|---|---|---|
| C4 = F₂ | 26 | 197,112 | 37,898 | 198,405 | **0** | 180,576 | 14,567 | 1,969 |
| R107 = F₃ | 28 | 188,974 | 34,971 | 190,526 | **0** | 173,845 | 14,043 | 1,086 |
| V20b = F₅ | 32 | 375,869 | 69,675 | 377,170 | **0** | 343,526 | 30,759 | 1,584 |
| V22 = F₆ | 34 | 554,515 | 99,587 | 556,104 | **0** | 503,564 | 49,757 | 1,194 |
| R48 | 27 | 1,000,700 | 140,625 | 1,120,667 | **0** | 919,405 | 77,661 | 3,634 |
| R137 | 28 | 51,601 | 10,011 | 51,694 | **0** | 48,617 | 2,572 | 412 |
| U18a | 30 | 56,206 | 10,435 | 56,230 | **0** | 53,107 | 2,739 | 360 |
| V20a | 32 | 3,996 | 1,046 | 3,996 | **0** | 3,793 | 166 | 37 |
| V20c | 32 | 75,702 | 13,481 | 75,731 | **0** | 71,772 | 3,495 | 435 |
| F₈ | 36 | 151,484 | 26,148 | 151,535 | **0** | 127,483 | 23,446 | 555 |
| F₉ | 38 | 205,909 | 34,691 | 205,966 | **0** | 171,840 | 33,302 | 767 |
| E(4) / E(5) / E(6) / E(7) | 35–41 | 3,295 / 510 / 107 / 13 | 733 / 109 / 25 / 4 | 3,331 / 510 / 107 / 13 | **0** | 3,661 total | 252 total | 12 total |
| E(9)–E(12) | 41–47 | 1 each | 1 each | 1 each | **0** | 0 | 4 | 0 |
| C1 | 34 | 4,350 | 1,061 | 4,350 | **0** | 4,165 | 150 | 35 |
| AK(3) | 21 | 74,703 | 12,970 | 86,090 | **0** | 68,074 | 5,718 | 911 |
| P1 / P2 | 22 | 25,113 / 44,896 | 4,533 / 9,246 | 27,096 / 49,268 | **0** | 64,480 total | 4,772 total | 757 total |
| **AK(2) control** | 16 | 108,091 | 29,572 | 124,385 | **43** | 85,845 | 15,793 | 6,410 |
| R325 (not closed) | 28 | 1,906,680 | 248,523 | 2,032,464 | **0** | 1,790,712 | 112,714 | 3,254 |
| C3 (not closed) | 28 | 3,724,912 | 54,889 | 4,113,125 | **0** | 3,315,322 | 376,041 | 33,549 |
| U18c (not closed) | 30 | 3,313,618 | 40,457 | 3,709,106 | **0** | 2,937,660 | 361,478 | 14,480 |

Every component reports 0 level-set overflows, 0 Zieschang disagreements and 0 cut vertices. All candidate
orbits have K₄ support (all six vertex pairs occur), with these exceptions, which have 4-cycle support
(E4[2222]): 2 R48 orbits, 18 AK(3) orbits, 3 P2 orbits, 358 C3 orbits and 1 U18c orbit. For K₄ support the
skeleton is forced (K₄, unique up to mirror image, no doubled pair), so thickenability reduces to the two twists
t_x, t_y.

**Failure-reason distribution, 20 closed programme components (2,870,347 orbits):**
* non-planar Whitehead graph: 0 (impossible, §2.4);
* cut vertex: 0 (impossible at minimal representatives, §2.4);
* incompatible rotations: 100 %, of which NO_TX 90.77 %, NO_TY 8.81 %, TRACE 0.42 %.

For comparison: the three partial components give NO_TX 89.9 % / NO_TY 9.5 % / TRACE 0.57 %; AK(3), P1 and P2
give 91.6 / 7.3 / 1.2 %; the AK(2) control gives 79.4 / 14.6 / 5.9 %, plus 43 thickenable.

The four primary components (C4, R107, V20b, V22) have **1,316,470 stored orbits**; their per-orbit verdicts are
in `results/round45_thick_orbits_main4.tsv.gz` (6.2 MB).

### 3.3 Second checks (computed)

**(a) Zieschang-independent direct test, K = 4.** By peak reduction, every Aut-image of length ≤ L_min + K is
reachable from the minimal level set through Whitehead moves of length ≤ L_min + K. All of them (cap 200,000 per
orbit, never hit) were tested in the fixed basis.

| component | longer reps tested | thickenable | cut-vertex reps | orbits positive only via longer reps | time |
|---|---|---|---|---|---|
| C4 | 368,933 | 0 | 0 | 0 | 32 s |
| R107 | 303,872 | 0 | 0 | 0 | 29 s |
| V20b | 296,162 | 0 | 0 | 0 | 43 s |
| V22 | 255,061 | 0 | 0 | 0 | 50 s |
| AK(2) control | 460,114 | 197 | 11 | **0** | 44 s |

Lengths up to L_min + 4 therefore do not depend on Zieschang's theorem. On AK(2) the positives are exactly where
Theorem A predicts them: 197 longer positive representatives, all in the 43 positive orbits. (At K = 2: 91 of
187,125, and 2 cut vertices.)

**(b) Lineage W's parity obstruction** (`experiments/planar_link_parity.py` and `verify_link_parity.py`, unchanged,
driven by `experiments/round45_thick_parity_audit.py`). For K₄ charts W writes the comparison bits of an admissible
planar paired rotation as GF(2) unknowns. An inconsistent linear system (a sum of equations giving 1 = 0) is a
certificate that no admissible planar embedding exists. Only PARITY_OBSTRUCTION is a conclusion, and every one
was re-verified by W's certificate checker.

| component | keys audited | PARITY_OBSTRUCTION verified | inconclusive | XOR equations verified | time |
|---|---|---|---|---|---|
| C4 | 197,112 | **197,112** | 0 | 994,751 | 603 s |
| R107 | 188,974 | **188,974** | 0 | 965,936 | 704 s |
| V20b | 375,869 | **375,869** | 0 | 1,655,850 | 2,150 s |
| V22 | first 200,000 of 554,515 | **200,000** | 0 | 841,074 | 1,104 s |

This check uses a different program, a different criterion and a different author. It confirms the negative
verdict on every audited key (the minimal representative stored in the checkpoint). With Theorem 2.31 that
covers whole orbits.

### 3.4 Controls (computed)

* **AK(2)** = (xxYYY, xyxYXY) is AC-trivial but not thickenable (TRACE). Its component contains thickenable
  orbits at every cap tried:

  | cap | stored orbits | thickenable |
  |---|---|---|
  | 11 (its own length) | 765 | 10, including (x, y) |
  | 12 | 1,460 | 13 |
  | 13 | 6,249 | 22 |
  | 14 | 13,117 | 27 |
  | 15 | 55,364 | 38 |
  | 16 | 108,091 | 43 |

  Lengths of thickenable orbits: 2, 6, 8–18. Examples: (x, xyyxYYY), (x, xyxyxYYY), (xxxyy, xxxxyyy),
  (xy, xxyXyyXyxxY), (xxyXy, xxyXyyyXyxxYY). Witnesses: `results/round45_thick_AK2_positives.txt`, 43/43 valid.
* **U18b** (AC-trivial, Round 26) is not thickenable. Its cap-18 component (876,994 orbits) has 79 thickenable
  orbits, including (x, y).
* In both controls (x, y) is already in the component at the presentation's own length, so the thickenable
  orbits give no shortcut there. The pipeline detects thickenable states in AC components of trivial
  presentations, with 0 Zieschang inconsistencies (computed).

### 3.5 Public lists (computed; `results/round45_thick_public_keys.txt`)

All 83,797 distinct public Aut-orbit keys (`results/round44_public_keys_distinct.tsv.gz`) were tested at orbit
level. Best stages: NO_TX 69,805, NO_TY 10,800, TRACE 3,168, **THICKENABLE 24**. There were 0 overflows and
0 Zieschang disagreements, and the 24 witnesses are valid.

| status tag | orbits | thickenable |
|---|---|---|
| AC-trivial | 77,451 | 24 |
| SAIR-solved | 6,569 | 1 |
| SAIR-unsolved | 1,155 | **0** |
| unsolved(2024) | 182 | **0** |
| MS-benchmark | 272 | **0** |

So Theorem 1.3 settles no public open problem.

### 3.6 Heuristic remarks

* **Thickenability is rare among AC-trivial presentations.** It holds for 24 of 77,451 AC-trivial public orbits and
  43 of 108,091 orbits of AK(2)'s component. AK(2) and U18b themselves are not thickenable. Absence in the
  candidates' components is therefore weak evidence.
* **Densities cannot be compared across lengths.** In AK(2)'s component the thickenable density at lengths 14–18 is
  26/106,610 ≈ 2.4·10⁻⁴, but the candidates' components live mainly at lengths 22–36, where the density is unknown.
  The stage profile is likewise length-driven. The TRACE fraction falls with length:
  * AK(2): 10 % at length 14, 4.5 % at length 18;
  * C4's component: 6 % at length 20, 1.4 % at length 26, 0.8 % at length 28;
  * AK(3): 2.1 % at length 18, 1.0 % at length 23.

  So the whole-component figures (5.9 % for AK(2) against 0.4 % for the candidates) do **not** indicate a
  structural difference. Computed from the `orbits.tsv` files; heuristic as an interpretation.

### 3.7 Why the scan finds nothing: length-monotone triviality of thickenable orbits

**Census (computed; `experiments/round45_thick_conjT.py`, `results/round45_thick_conjT.json`).**
1. Enumerate all pairs of cyclically reduced words with |w₁| + |w₂| ≤ L and exponent-sum determinant ±1. This
   determinant condition is necessary for the trivial group.
2. Canonicalise them to Aut-orbits with the R25 engine (`--canon-stdin`).
3. Test each orbit with Theorem A.
4. For each thickenable orbit of minimal length m, build its closed component at cap m (store m + 2,
   prodcap m + 12) and look up (x, y).

| L | orbits | thickenable | reach (x, y) at own length | do not reach (group, GAP) |
|---|---|---|---|---|
| 8 | 11 | 3 | 3 | — |
| 12 | 504 | 13 | 12 | (xxyXy, xyyyyxY): order 120 |
| 14 | 4,004 | 28 | **24** | 4 orbits, listed below |

At L = 14 the four orbits that do not reach (x, y) are:
* (xxyXy, xyyyyxY), (xxyXy, xxxyyyyy) and (xxyXy, xyXYYYXy): order 120;
* (xxyXy, xyyyyyyxY): subgroups of index 7 and 8, so non-trivial. Coset enumeration does not finish in 60 s.

The order-120 groups have subgroups of index 5 and 6. They are presumably the binary icosahedral group, i.e. these
are genus-2 Heegaard diagrams of the Poincaré homology sphere. The index-7 example is consistent with Σ(2,3,7).
These identifications are heuristic.

**So every thickenable presentation of the trivial group with minimal length ≤ 14 (24 orbits) is AC-trivialised
inside its own length.** The same holds for the 35 thickenable orbits of length ≤ 16 found in the public lists and
in the trivial components at caps 16 and 18 (§3.4; checked one by one).

**Conjecture M (conjectured; computed for m ≤ 14).** Every thickenable balanced two-generator presentation of the
trivial group, with Whitehead-minimal length m, lies in the closed cap-m component of (x, y). Equivalently: it is
AC-trivial through Aut-orbits of minimal length ≤ m, using the R25 engine's cyclic-product edges.

**Consequence (proved).** Let C be a candidate's closed cap-c component (prodcap c + 12) that does not contain
(x, y). This holds for every candidate: Round 44's lookup, and directly the scan above, since (x, y) is
thickenable. Suppose M holds for an orbit T of minimal length m ≤ c. T's path to (x, y) uses orbits of length
≤ m ≤ c and products of length ≤ m + 12 ≤ c + 12, so it lies in C's graph. Hence T ∉ C.

Under M, the scan of the expanded part of each component is therefore implied by the absence of (x, y); only the
stored-only orbits (lengths c + 1 and c + 2) carried independent information. **Lackenby's criterion can only beat
direct search through thickenable presentations that violate M**, that is, AC-trivial thickenable presentations
whose trivialisation must pass through longer states. Lackenby's proof gives no length control ("no information
about the number of Andrews-Curtis moves").

*Heuristic support for M.* In a genus-2 Heegaard diagram of S³, the wave theorem of Homma–Ochiai–Takahashi
(external, recalled, not read in this round) provides intersection-reducing moves. A wave on the meridian side is
a Whitehead reduction. A wave on the 2-handle side replaces r₁ by a cyclic subword r₁′ with r₁ = cyc(r₁′·s). It is
a single engine edge when the complementary disc is parallel to the other 2-handle (s = r₂^{±1}); whether the
remaining cases are always avoidable is open.

## 4. Scope and status

* **Proved:** (i) (Lean for the algebraic part), (ii), (iii), (iv); the disk-busting lemma; Theorem A modulo the
  external Theorem 2.31; the rank-2 facts; the skeleton lemma; exactness of the algorithm.
* **External:** Lackenby's Theorem 1.3 (verbatim) and its proof structure; Zieschang's Theorem 2.31 and
  Propositions 2.14 / 2.7 (verbatim from Quintanilha); Cashen–Manning Theorem 2.3; Nielsen's generation
  theorem; Whitehead's length formula; Perelman. Zieschang 1965 itself was not read.
* **Computed:**
  * the scan: reproduction commands below;
  * the second checks: W's tester (validation), W's parity certificates (C4, R107, V20b complete; V22 on
    200,000 of 554,515 keys), the Zieschang-independent K = 4 test, and the witness checks.
* **Conjectured:** Conjecture M (§3.7), computed for every thickenable trivial-group orbit of minimal length ≤ 14.
  The identification of the order-120 and index-7 exceptions as the Poincaré sphere and Σ(2,3,7) is heuristic.
* **Bound, not obstruction.** No stored state of these cap-bounded components has a thickenable Aut-image in any
  semigroup realisation. An AC trivialisation of a candidate could pass through longer states, through
  long-conjugator moves not used by the engine, or (stably) through more generators.
* **Not covered:**
  * non-orientable thickenings of C1, whose group is open (irrelevant to AC if the group is non-trivial);
  * rank ≥ 3, i.e. Lackenby's stable reformulation;
  * explicit AC certificates for positives, since there were no candidate positives. The AC-path replay
    (`round24_coordinator_acverify.py`) was therefore not exercised.
* **Open:** whether some state of a candidate beyond the caps, or after stabilisation, is thickenable.

## 5. Leads for Round 46

1. **Prove or refute Conjecture M (§3.7).** This decides whether thickenability can ever eliminate a candidate in
   rank 2.
   * *Enumerate.* Thickenable trivial-group orbits are exactly the readings of genus-2 Heegaard diagrams of S³ (by
     Theorem A, (iii) and Perelman). Enumerate them directly at lengths 15–30: for K₄ support, by 6 band weights and
     2 twists traced as in §2.5, plus the few other skeleta. This is far cheaper than the brute-force census.
   * *Test.* Check M for each one (cap = own length).
   * *If M fails:* a counterexample is an AC-trivial presentation that needs length growth, provably trivial only
     through Lackenby, and the only kind of state through which thickenability can beat direct search. Such
     presentations would be natural seeds for bidirectional search beyond the caps.
   * *If M can be proved:* for instance by turning Homma–Ochiai–Takahashi waves into engine edges. Then the rank-2
     criterion adds nothing beyond monotone search, and the effort should move to lead 2.
2. **The stable version (Lackenby's reformulation).** Implement the genus-3 test: 6-vertex Whitehead graphs, where
   planarity now matters, plus admissibility; Zieschang's theorem is genus-free and W's parity relaxation extends.
   Apply it to one-step stabilisations (r₁, r₂, z) of candidate components after mixing moves. A thickenable rank-3
   state would make the candidate *stably* AC-trivial, and its absence is the natural computational target for a
   stable counterexample. Also test a rank-3 analogue of M.
3. **Keep the exact test as a nearly free filter of every future component computation.** It costs about 30 µs per
   orbit: the 1.3·10⁶ orbits of the four primary components took under a minute. Within one cap the scan is
   complete, so seeding from thickenable orbits adds nothing at the same cap. Only larger caps, long-conjugator
   edges, other move sets or a failure of M can produce eliminations. Example: the R25 cap-32 C4 region with
   2.4·10⁷ stored orbits would take about 15 min.

## 6. Reproduction

```sh
S=/tmp/claude-0/s/481689775154/scratchpad/thick45     # any scratch directory
C=/tmp/claude-0/s/481689775154/scratchpad/public44/comp   # Round 44 public checkpoints (read only), or regenerate:
g++ -O2 -std=c++17 -o $S/bin/r45thick experiments/round45_thick_test.cpp && $S/bin/r45thick --selftest
g++ -O2 -std=c++17 -o $S/bin/r25orb experiments/round25_c4_orbit.cpp
g++ -O2 -std=c++17 -o $S/bin/w_rot experiments/thickening_rotations.cpp
# components (Round 44 public specs; each < 95 s): name:source:cap as in experiments/round45_thick_collect.py
$S/bin/r25orb --source xxxxyXy,xyyyxYY --cap 26 --ref none --maxorbits 30000000 --timelimit 90 --save $C/C4_c26.ckpt   # etc.
bash experiments/round45_thick_runs.sh $C $S/runs           # all 27 checkpoints, about 9 min, plus witness check
for c in C4_c26 F3_R107_c28 V20b_F5_c32 V22_F6_c34; do $S/bin/r45thick --ckpt $C/$c.ckpt $S/ext/${c}_k4 4; done
for c in C4_c26 F3_R107_c28 V20b_F5_c32 V22_F6_c34; do       # this round: V22 with --limit 200000
  python3 -B experiments/round45_thick_parity_audit.py $S/runs/$c.orbits.tsv $S/parity/$c.json; done
python3 -I -B experiments/round45_thick_collect.py $S/runs $S/ext $S/parity results/round45_thick_components.json \
   results/round45_thick_component_reasons.txt
# validation against lineage W
python3 -B experiments/round45_thick_validate.py $S/bin/r45thick $S/bin/w_rot $S/val1 8 12 600 45 2000000 $S/val1/summary.json
python3 -B experiments/round45_thick_validate.py $S/bin/r45thick $S/bin/w_rot $S/val2 10 14 2000 4545 500000 $S/val2/summary.json
python3 -B experiments/round45_thick_witness_check.py FILE          # any positives / --tsv / --orbit-stdin output
# initial candidates and public lists
python3 -I -B experiments/round44_public_candidates.py > $S/cands.txt
awk '{print $1, $2}' $S/cands.txt | $S/bin/r45thick --orbit-stdin
zcat results/round44_public_keys_distinct.tsv.gz | grep -v '^#' | awk -F'\t' '{print NR, $1}' | $S/bin/r45thick --orbit-stdin
# census for Conjecture M (L = 8, 12, 14; 72 s for L = 14) and GAP check of the exceptions
for L in 8 12 14; do python3 -I -B experiments/round45_thick_conjT.py $S/bin/r25orb $S/bin/r45thick $S/cT $L $S/cT/L$L.json --gap; done
# Lean
cd lean && lake env lean ACResearch/Round45/ThickReduction.lean
```

## 7. Files of this track

* `research/round-45-thick.md` (this report).
* Experiments:
  * `experiments/round45_thick_test.cpp` (exact test; modes `--tsv`, `--orbit-stdin`, `--ckpt`, `--selftest`);
  * `experiments/round45_thick_witness_check.py`;
  * `experiments/round45_thick_validate.py`;
  * `experiments/round45_thick_runs.sh`;
  * `experiments/round45_thick_parity_audit.py`;
  * `experiments/round45_thick_collect.py`;
  * `experiments/round45_thick_conjT.py` (census for Conjecture M).
* Results:
  * `results/round45_thick_components.json` and `results/round45_thick_component_reasons.txt`;
  * `results/round45_thick_orbits_main4.tsv.gz`;
  * `results/round45_thick_candidates_initial.txt`;
  * `results/round45_thick_public_keys.txt`;
  * `results/round45_thick_AK2_positives.txt`;
  * `results/round45_thick_validation.json`;
  * `results/round45_thick_parity_audit.json`;
  * `results/round45_thick_conjT.json`.
* Lean: `lean/ACResearch/Round45/ThickReduction.lean`.
* No certificates, because there were no eliminations.
