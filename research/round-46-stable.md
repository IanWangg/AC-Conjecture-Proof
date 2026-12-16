# Round 46 — `stable` track: Conjecture 2.4 is true (a rainbow spanning tree in the cell graph), so Conjecture 4.1 holds modulo the inputs of Corollary A′; the complete V = 7 census

No disproof is claimed. This round proves a structural statement about special polyhedra. It says nothing new about the
AC-triviality of the candidates.

## 0. Summary

1. **Theorem B (proved; one step is an external textbook theorem).** Let P be a special polyhedron with
   H₂(P; F₂) = 0. This covers every acyclic P, so every contractible P. Then one can choose one pairing of the four
   ends at every vertex so that every cell has a corner joining two ends that are paired. This is the covering
   condition of Round 45's Lemma 2.5.
   * The proof finds a *rainbow spanning tree* in the **cell graph** K(P). K(P) has the cells as nodes; every vertex
     v adds three edges, one per pairing, each joining the cells of the two opposite corners of that pairing.
   * There are three steps (§1):
     * the rainbow-spanning-tree criterion: Rado's theorem, external;
     * a local lemma: a sum of cells that is closed under the three opposite-pair edges at v has a boundary with the
       same coefficient on the four ends at v;
     * a graph lemma with a three-line proof from an Euler circuit of the 4-regular singular graph.
   * **Consequences.**
     * Round 45's **Conjecture 2.4 holds** (proved). Every all-twisted contractible special polyhedron has a
       π-corner system, that is, a 0/1 π-angle structure on T(P). The proof only needs H₂(P; F₂) = 0, not
       contractibility.
     * With Round 45's Corollary A′, **Conjecture 4.1 holds for every V**: if P is a contractible special polyhedron
       with all V + 1 cells twisted, then Γ(P) is not free. Label: proved, modulo the inputs of Corollary A′. These
       are Theorem A's external normal-surface normalisation, Round 44's Lemma 2.2 (proved in outline, with
       computed checks) and Round 36's Theorem 1.3′ (proved there modulo the loop theorem, Kurosh, the Poincaré
       conjecture and Livesay's theorem).
   * **Computed checks of every step.**
     * The graph lemma, and the exact formula behind its proof, hold for every 4-regular skeleton with V ≤ 7 and
       every vertex subset U.
     * An independent Python program checks Rado's condition, the local lemma, the tree and the resulting π-corner
       system on all 1,760 acyclic classes with V = 5 and 2,000 random acyclic classes with V = 7: 0 failures.
     * The C++ census finds a rainbow tree for every F₂-acyclic all-twisted χ = 1 class with V ≤ 7: 799,104
       classes at V = 7, including all 373,786 acyclic ones (§3.3).
2. **The complete V = 7 census (computed).**
   * 359 four-regular skeleta give **1,687,474 all-twisted classes with χ = 1**. **373,786** of them are acyclic
     (H₁ = 0).
   * **Every one of the 1,687,474 classes has a π-corner system**, acyclic or not. So Corollary A′ certifies
     non-freeness of every contractible one directly. This extends Round 45's Corollary 2.2 (computed structures
     plus Corollary A′) to V = 7, independently of Theorem B.
   * **Validation:**
     * V ≤ 6 agrees with FQW's tables, skeleton by skeleton (2, 13, 156, 1,760, 25,164);
     * all 1,791 of Round 45's V = 7 sample classes occur in the census;
     * 3,000 random V = 7 classes and 1,000 V = 6 classes are re-derived by an independent program;
     * the symmetry and counting prunes are checked against an unpruned run (§2.2).
3. **Sharpness data (computed).**
   * **Rainbow trees can fail when P is not F₂-acyclic.** At V = 4, 5, 6 and 7, 54, 1,037, 14,389 and 261,930
     χ = 1 classes have no rainbow tree. None of them is F₂-acyclic, and all of them still have π-corner systems.
   * **Systems can fail with more cells than V + 1.** With F cells, all-twisted classes without a system exist for
     (V, F) = (3, 5), (3, 7), (5, 7), (5, 9) and (6, 9). There are none for F ≤ V + 1 (V ≤ 6).
   * **Systems can be almost unique.** 4,767 acyclic V = 7 classes have exactly 2 of the 3⁷ covering choices.
4. **V = 8 (partial census, computed).** 599 of the 1,635 skeleta were finished in a 62-minute run; these are
   the skeleta richest in loops and multiple edges, which carry the most short cells.
   * They give 12,528,343 all-twisted χ = 1 classes, 2,789,956 of them acyclic, and **none lacks a π-corner system**.
   * All 295 of Round 45's 360 V = 8 samples whose skeleton was finished are found. The other 65 lie on unfinished
     skeleta.
5. **Q3 (exact orbifold comparison with B³) was not attempted** (§5).

## 1. Theorem B: rainbow spanning trees and π-corner systems

### 1.1 Setting

* P is a special polyhedron (closed, every cell an open disc, at least one vertex) with V vertices and F cells.
* Its singular graph G is a connected 4-regular multigraph with V vertices and 2V edges; loops and multiple edges
  are allowed. G is connected because every cell's boundary lies in one component of G.
* At a vertex v the link is K₄:
  * the four *ends* a, b, c, d are the germs of the edges of G at v;
  * the six *corners* {x, y} are the germs of the six sheets, corner {x, y} lying between ends x and y;
  * corners {a, b} and {c, d} are *opposite*;
  * the three *pairings* of the ends are {a,b | c,d}, {a,c | b,d} and {a,d | b,c}.
* Every corner lies in exactly one cell. A cell with ℓ corners runs ℓ times through vertices.
* The cellular chain complex over F₂ is C₂ = F₂^{cells} → C₁ = F₂^{E(G)} → C₀. The coefficient of ∂f on an edge e
  is the number of sheets along e that belong to f, mod 2.
* Along an edge e with end a at v, the three sheets are the corners {a,b}, {a,c} and {a,d}.

**Definition 1.1.**
* The *cell graph* K(P) has the cells of P as nodes. For every vertex v and every pairing p = {x,y | z,w} at v it has
  one edge e(v, p), joining the cell of corner {x, y} to the cell of corner {z, w}. This edge is a loop when both
  corners lie in one cell. Its *colour* is v, so K has 3V edges in V colour classes of size 3.
* A *rainbow spanning tree* is a spanning tree of K whose edges have pairwise different colours.
* For U ⊆ V(P), K_U is the spanning subgraph of K formed by the edges with colours in U, and c(K_U) is its number of
  components.

**Theorem B.** If H₂(P; F₂) = 0, then K(P) has a rainbow spanning tree. Choose p_v = the pairing of the tree edge of
colour v, or any pairing if v colours no tree edge. Then every cell has a corner {x, y} at some vertex v whose chosen
pairing p_v pairs x with y.

Remarks on the hypothesis:
* H₂(P; F₂) = H₂(P) ⊗ F₂ ⊕ Tor(H₁(P), F₂). So it holds for every acyclic P, in particular every contractible P.
* When χ(P) = 1 (F = V + 1), it is equivalent to H₁(P; ℤ) being finite of odd order.
* It forces F ≤ V + 1, because χ = 1 − b₁(F₂) ≤ 1.

### 1.2 The three lemmas

**Lemma 1.2 (rainbow spanning trees; external).** A multigraph K with edges coloured from a set C has a rainbow
spanning tree iff, for every U ⊆ C, the spanning subgraph K_U formed by the edges with colours in U has at most
|C| − |U| + 1 components. (U = C gives connectivity.)

This is Rado's theorem on independent transversals (R. Rado, *A theorem on independence relations*, Quart. J. Math.
Oxford 13 (1942) 83–89), in its partial-transversal form (L. Mirsky, *Transversal theory*, 1971), applied to the
graphic matroid of K and the colour classes:
* the largest rainbow forest has min over U ⊆ C of [r(K_U) + |C| − |U|] edges;
* r(K_U) = F − c(K_U), where F is the number of nodes.

A rainbow spanning tree has F − 1 edges, so it exists iff c(K_U) ≤ |C| − |U| + 1 for all U. In this form the
criterion is K. Suzuki, *A necessary and sufficient condition for the existence of a heterochromatic spanning tree in
a graph*, Graphs Combin. 22 (2006) 261–269. It is also a case of Edmonds' matroid intersection theorem.

Here C = V(P), so the condition to prove is **c(K_U) ≤ V + 1 − |U| for every U ⊆ V(P)**.

**Lemma 1.3 (uniform boundaries; proved).** Let U ⊆ V(P), let X be a component of K_U (a set of cells), and let
σ_X = Σ_{f ∈ X} f ∈ C₂(P; F₂). Then ∂σ_X is *uniform* at every v ∈ U: it has the same coefficient on the four ends at
v, where a loop at v counts as two ends with its coefficient.

*Proof.* Let v ∈ U have ends a, b, c, d.
* For a corner κ at v, let [κ] be 1 if the cell of κ lies in X and 0 otherwise.
* All three edges e(v, p) are in K_U. So the two corners of each pairing lie in cells of the same component, and
  [ab] = [cd] =: n₁, [ac] = [bd] =: n₂, [ad] = [bc] =: n₃.
* The coefficient of ∂σ_X on the edge at end a counts, mod 2, the sheets along it whose cells lie in X. These are the
  corners {a,b}, {a,c} and {a,d}, so the coefficient is n₁ + n₂ + n₃.
* The same computation at b ({a,b}, {b,c}, {b,d}), at c and at d also gives n₁ + n₂ + n₃.
* An edge with both ends at v (a loop) is computed from either end with the same result, since its three sheets are
  the same.

∎

**Lemma 1.4 (graph lemma; proved).** Let G be a connected 4-regular multigraph (loops allowed) with V vertices and
U ⊆ V(G). Let Z_U be the space of cycles z ∈ Z₁(G; F₂) that are uniform at every vertex of U. Then

  dim Z_U ≤ V + 1 − |U|.

More precisely, dim Z_U = 1 + |W| − rank_F₂ I[U, W], where W = V(G) ∖ U and I is the interlace matrix of an Euler
circuit of G.

*Proof.*
1. G is connected with all degrees even, so it has an Euler circuit. This is a cyclic sequence of traversals
   ε₁, …, ε_{2V} using every edge once. The transition τ_k between ε_k and ε_{k+1} (indices mod 2V) takes place at a
   vertex, and every vertex hosts exactly two transitions.
2. If the transitions at v are τ_k and τ_l, the four ends at v are the ends of ε_k, ε_{k+1}, ε_l and ε_{l+1}. A loop
   traversed as ε_k gives the two transitions τ_{k−1}, τ_k at its vertex.
3. For z ∈ C₁(G; F₂) put d_k = z(ε_k) + z(ε_{k+1}). Then (∂z)(v) = d_k + d_l. Also, z is uniform at v iff
   d_k = d_l = 0 and z(ε_k) = z(ε_l).
4. Hence for z ∈ Z_U the jumps satisfy d_k = δ(v_k) for a function δ on the vertices, where v_k is the vertex of τ_k,
   and δ vanishes on U.
5. z is determined by z(ε₁) and the jumps. So z ↦ (z(ε₁), δ|_W) is injective and linear on Z_U, and
   dim Z_U ≤ 1 + |W| = V + 1 − |U|.
6. The remaining conditions z(ε_k) = z(ε_l) at u ∈ U say Σ_{w ∈ W} δ(w)·[w interlaced with u] = 0. Here w is
   interlaced with u when exactly one visit of w lies between the two visits of u. This gives the exact formula.

∎

**Remark 1.5 (a second proof of Lemma 1.4; proved, with computed checks).** This was the first route found.
* Let W = V(G) ∖ U. Let m be the number of components ("clusters") of G[U], and κ the number of components of G[W].
* Let 𝔅 be the bipartite multigraph with the clusters and the W-components as nodes and one edge per edge of G
  between U and W. 𝔅 is connected. All its degrees are even, since 4|Q| = 2e(Q) + e(Q, W) for every cluster Q, and
  likewise for every W-component.
* Let B be its κ × m biadjacency matrix mod 2. A cycle uniform on U is constant on all edges at a cluster.
  Eliminating these constants gives dim Z_U = |W| + m + κ − e(U, W)/2 − rank_F₂ B.
* Lemma 1.4 then follows from this inequality: e(𝔅)/2 + rank_F₂ B ≥ |V(𝔅)| − 1 for every connected bipartite
  multigraph 𝔅 with even degrees.
* Proof of the inequality. Write the sides of 𝔅 as X and Y.
  * An Euler circuit of 𝔅 passes deg(y)/2 times through every y ∈ Y. Each passage from x to x′ gives the vector
    e_x + e_{x′} ∈ F₂^X.
  * The passages through y sum to the column of B at y.
  * All passages together span the edge space of the closed walk the circuit induces on X, which has dimension
    |X| − 1.
  * Hence |X| − 1 ≤ rank B + Σ_y (deg(y)/2 − 1) = rank B + e(𝔅)/2 − |Y|.
* Computed: the formula equals the direct dim Z_U for every skeleton with V ≤ 7 and every U.

### 1.3 Proof of Theorem B

1. If F = 1, the single cell contains every corner and any choice works. Let F ≥ 2 and U ⊆ V(P).
2. Let X₁, …, X_k be the components of K_U, so k = c(K_U). The chains σ_{X_i} have disjoint non-empty supports, so
   they are linearly independent.
3. P is 2-dimensional, so H₂(P; F₂) = ker ∂₂. This is 0 by hypothesis, so the cycles ∂σ_{X_i} are linearly
   independent.
4. By Lemma 1.3 they lie in Z_U, so Lemma 1.4 gives c(K_U) = k ≤ dim Z_U ≤ V + 1 − |U|.
5. By Lemma 1.2, K has a rainbow spanning tree T.
6. Every cell f is a node of T, and T has F ≥ 2 nodes, so f meets an edge e(v, p_v) of T. That is, f contains one of
   the two corners of p_v at v, and p_v pairs the two ends of that corner.

∎

**Corollary 1.6 (Round 45's Conjecture 2.4; proved).** Every all-twisted special polyhedron with H₂(P; F₂) = 0 has
a π-corner system, and so does every all-twisted contractible special polyhedron. Equivalently, T(P) carries a 0/1
π-angle structure.

*Proof.* Theorem B and Round 45's Lemma 2.5. For all-twisted P, a π-corner system is a 0/1 π-angle structure
(round-45-stable §2.2). ∎

**Corollary 1.7 (Conjecture 4.1; proved modulo the inputs of Corollary A′).** Let P be a contractible special
polyhedron with all V + 1 cells twisted. Then:
* Γ(P) is not free;
* ∂M̃(P), a closed surface of genus V, is incompressible in M̃(P);
* M̃(P) is not a handlebody.

*Proof.* tw(P) = V + 1 ≥ 2. Apply Corollary 1.6 and Round 45's Corollary A′. ∎

* Labels:
  * Theorem B and Corollary 1.6: proved, using Rado's theorem (external, textbook).
  * Corollary 1.7 also depends on Theorem A's external normalisation, Round 44's Lemma 2.2 (outline proof, computed
    checks) and Round 36's Theorem 1.3′ (ii ⇒ iii, with its stated inputs).
* Round 39 reformulated Conjecture 4.1 as: ♮^k cone(RP²) has no special spine with k − 1 vertices.
* Earlier proofs covered small V:
  * V ≤ 5: Round 40's computed certificates, independent of Theorem A;
  * V ≤ 6: Round 45's Corollary 2.2 (computed structures plus Corollary A′).

  The census of §2 gives V = 7 in the same way as Round 45 (Corollary 2.1 below).

### 1.4 Computed checks of the proof

All checks report 0 failures.

| Check | Program | Scope |
|---|---|---|
| Lemma 1.4: dim Z_U ≤ V + 1 − \|U\| | `graphlemma.py zu` | all skeleta V = 1–7 (1+2+4+10+28+97+359), all U |
| Lemma 1.4: exact interlace formula for an Euler circuit | `graphlemma.py euler` | same |
| Remark 1.5: the formula, and the inequality replayed through an Euler circuit | `graphlemma.py zu`, `bip` | same; 250 simple graphs exhaustively, 20,000 random multigraphs |
| Rado's condition, Lemma 1.3 for every U and component, tree, π-corner system | `crosscheck.py tree` | all 1,760 acyclic classes at V = 5; 2,000 random acyclic classes at V = 7 |
| The same on not necessarily acyclic χ = 1 classes | `crosscheck.py tree` | 1,500 random V = 6 classes |
| The same beyond the census: random face pairings, any twisting, χ = 1, H₂(P; F₂) = 0 | `crosscheck.py random` | 5,742 / 1,662 / 1,429 / 286 polyhedra at V = 3 / 4 / 5 / 6, 91–99 % of them with untwisted cells |
| Rainbow tree vs. F₂-acyclicity | `census count --tree` | all χ = 1 classes, V = 4–7 (§3.3) |

The random face pairings show that twisting plays no role in Theorem B: almost all of the tested polyhedra have
untwisted cells, and every one of them has a rainbow tree.

On the 1,500 random V = 6 classes:
* Lemma 1.3 holds for all of them;
* Rado's condition fails for exactly the 225 classes without a rainbow tree, as Lemma 1.2 says;
* none of those 225 is F₂-acyclic (see §3.3).

The Python checker reads only the census's canonical signatures and shares no code with the C++ program.

### 1.5 Scope

* **Where the hypotheses enter.**
  * H₂(P; F₂) = 0 is used only for the independence of the ∂σ_X.
  * "All-twisted" is used only to read the covering choice as a 0/1 π-angle structure.
  * Contractibility is used only in Corollary A′.
* **Not F₂-acyclic P.** Rainbow trees can fail, but in the census π-corner systems never do. This motivates the
  following.

  **Conjecture 1.8 (open; computed evidence).** Every special polyhedron with at most V + 1 cells has a covering
  choice of pairings.

  Evidence: all-twisted classes with F ≤ V + 1 for V ≤ 6 (§3.1), and all 1,687,474 all-twisted χ = 1 classes with
  V = 7. Corollary 1.7 does not need this conjecture.

  A covering choice is exactly a *rainbow edge cover* of K(P): one edge per colour, every node on a chosen edge, and
  a loop covers its node. Spanning trees are the special case used here. For the general case a different matroid
  may be the right tool, for example the bicircular one, whose independent sets have at most one cycle per
  component.
* **Untwisted cells.** For P with untwisted cells, (E) asks for angle sum 2π on every untwisted cell. A rainbow tree
  gives every cell at least one π-corner, which is not enough there. This is the natural next case (§7).

## 2. The census of all-twisted χ = 1 special polyhedra with V ≤ 7

### 2.1 Method

Program: `experiments/round46_stable_census.cpp`. A special polyhedron is given by its singular graph G and, for
every edge of G, one of the six face bijections of the dual pseudo-triangulation T(P):
* one tetrahedron per vertex;
* one face pairing per edge of G;
* cells = edge classes;
* a cell is twisted iff its edge class is identified with itself reversed.

This was checked on the twisted monogon: φ(b) = a, φ(c) = d, φ(d) = c.

1. **Skeleta.** All connected 4-regular multigraphs (loops allowed), each listed once under the canonical form
   "maximal row-by-row adjacency string" (FQW's D(A) order).
   * V = 1–6: 1, 2, 4, 10, 28 and 97 skeleta, **identical to FQW's `one_skeleta.csv` in content and order**.
   * V = 7: 359, the same count from a second generator with a refined canonical form.
   * V = 8: 1,635 (refined generator only).
2. **Search.** On each skeleton the gluings are assigned edge by edge. A union-find on the 6V tetrahedron edges,
   with orientation parity and explicit member lists, gives O(1) undo. Prunes:
   1. **No untwisted closed class.** A class that closes without reversal is an untwisted cell.
   2. **Counting bound.** Let R be the number of unglued edges of G.
      * Every unglued pair of faces carries 6 free edge slots, and every open class has 2. So the number of open
        classes is O = 3R.
      * Let S be the number of open classes with one free slot on each face of one unglued pair. Only these can
        close on their own; every other final class contains at least two open classes.
      * So the final number of classes is at most C + S + ⌊(O − S)/2⌋ (C = closed classes), and this must reach the
        target F.
      * The cheap test C + ⌊O/2⌋ ≥ F (a weaker bound) is tried first.
   3. **Lex-leader symmetry.** Local automorphisms of G act on the gluing vectors:
      * at a loop, transpose its two face labels;
      * on a bundle of parallel edges, transpose two of them at both ends.

      A partial assignment x is cut as soon as some generator g provably gives g(x) < x lexicographically for every
      completion: the first position where x and g(x) differ is already assigned in both. This is sound, because
      the lexicographic minimum of an orbit satisfies x ≤ g(x) for every g in the group, so it is never cut.
   4. **Isomorphism.** Leaves with exactly F classes, all twisted, are reduced to a canonical signature: the
      lexicographic minimum over all 24V BFS relabellings (S₄ includes reflections). Duplicates within a skeleton
      are dropped. Different skeleta give non-homeomorphic polyhedra, since the singular graph is a homeomorphism
      invariant.
3. **Per class.**
   * Acyclicity: |det| = 1 of the (V+1) × (V+1) boundary matrix of the cells on the edges of G outside a spanning
     tree (Bareiss, 128-bit).
   * A π-corner system by depth-first search over the pairings (Lemma 2.5).
   * The (monogon, bigon) profile, the cell lengths and the signature.

### 2.2 Validation (computed)

* **FQW, per skeleton (V = 2–6).**
  * `round46_stable_fqwcount.py` (run with `python3 -I`) reads only FQW's CSV tables (external, untrusted).
  * It compares the census's acyclic counts per skeleton with FQW's count of acyclic fake surfaces with all V + 1
    bundles nontrivial: 2, 13, 156, 1,760, 25,164, with 0 skeleta mismatched.
  * Round 45's "25,163 contractible rows" at V = 6 is this 25,164 minus FQW's one non-contractible all-twisted row
    (6.95.5203).
* **Round 45's V = 7 samples.**
  * The sample is the 1,791 lines with tw = 8, V = 7 in `results/round45_stable_v7_angles.txt.gz`: 234 classes from
    Round 41's enumerator and 1,557 N-images.
  * They are converted from programme codes and given the re-implemented signature (`crosscheck.py member`).
  * **All 1,791 occur among the census's 373,786 acyclic classes.**
* **Independent recheck** (`crosscheck.py recheck`, shares no code with the C++ program):
  * on 3,000 random acyclic V = 7 classes (seed 46) and 1,000 V = 6 classes it decodes the signature;
  * it recomputes the cells (separate union-find), the twisting, H₁ (exact determinant over a different spanning
    tree), the profile, a π-corner system (brute force over all 3^V choices) and the canonical signature;
  * 0 failures.
* **The prunes.**
  * The first binary had no lex-leader symmetry prune, no cheap bound test and a slower union-find. It produced
    identical class sets on every skeleton with V ≤ 6 and on 17 V = 7 skeleta (94,328 classes). At V = 6 the new
    prunes cut 189.7 M nodes to 13.7 M.
  * The final source (`round46_stable_census.cpp` as committed) reproduces the V = 5 and V = 6 class sets exactly
    (6,899 and 104,306 classes).

### 2.3 Results (computed)

| V | skeleta | all-twisted χ = 1 classes | acyclic (H₁ = 0) | without π-corner system |
|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 0 |
| 2 | 2 | 5 | 2 | 0 |
| 3 | 4 | 44 | 13 | 0 |
| 4 | 10 | 521 | 156 | 0 |
| 5 | 28 | 6,899 | 1,760 | 0 |
| 6 | 97 | 104,306 | 25,164 | 0 |
| 7 | 359 | **1,687,474** | **373,786** | **0** |

The V = 7 search took 391.5 M nodes and 5.63 M leaves, about 5.5 minutes on one core.

The (monogons/bigons: number) profile of the 373,786 acyclic V = 7 classes:

0/0: 542, 0/1: 2,559, 0/2: 4,803, 0/3: 4,321, 0/4: 2,184, 0/5: 549, 0/6: 36, 1/0: 5,342, 1/1: 19,930, 1/2: 24,988,
1/3: 14,408, 1/4: 3,802, 1/5: 387, 1/6: 12, 2/0: 22,536, 2/1: 48,770, 2/2: 35,441, 2/3: 12,158, 2/4: 1,476, 2/5: 36,
3/0: 37,850, 3/1: 49,822, 3/2: 21,529, 3/3: 3,082, 3/4: 139, 4/0: 23,867, 4/1: 17,011, 4/2: 3,759, 4/3: 157,
5/0: 8,186, 5/1: 2,902, 5/2: 186, 6/0: 890, 6/1: 126.

The class with the most short cells has 2 monogons and 5 bigons; its cell lengths are 1,1,2,2,2,2,2,30. Only 542
acyclic classes have no monogon and no bigon; Round 45's Lemma 2.1 (uniform angles) covers exactly those.

**Corollary 2.1 (Conjecture 4.1 for V = 7 by computation; proved modulo Corollary A′'s inputs, with computed
census).** Every all-twisted contractible special polyhedron with 7 vertices has a π-corner system. Its homeomorphism
class is one of the 373,786 acyclic classes, all of which have one. So Γ(P) is not free.

Completeness of the census rests on the soundness of the prunes (§2.1) and on the validation in §2.2. Corollary 1.7
supersedes this; it is kept as an independent computed confirmation.

The acyclic list is `results/round46_stable_census_v7_acyclic.txt.gz`. Each line reads `skeleton monogons bigons
cell-lengths signature`. The signature lists, for each tetrahedron in BFS order and face 0..3, 24·(partner) + (index
of the gluing map in S₄ in lexicographic order).

## 3. Further computed facts

### 3.1 More cells than V + 1

The census program with `--cells F` lists the all-twisted special polyhedra with F cells instead of V + 1. Entries are
classes / classes without a covering choice; a blank cell was not computed:

| V \ F | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 14/0 | 11/0 | 5/0 | 0 | 0 | 0 | | | | | |
| 3 | | 504/0 | 221/0 | 44/0 | **11/6** | 2/0 | **1/1** | | | | |
| 4 | | | 14,342/0 | 3,266/0 | 521/0 | 55/0 | 0 | 0 | | | |
| 5 | | | | 364,406/0 | 60,700/0 | 6,899/0 | **599/32** | 34/0 | **4/4** | | |
| 6 | | | | | | 1,145,927/0 | 104,306/0 | 6,998/0 | **261/8** | 10/0 | 0 |

* Every failure has F > V + 1. There H₂(P; F₂) ≠ 0 is forced, since b₂ ≥ χ − 1 = F − V − 1.
* No failure occurs with F ≤ V + 1, in line with Conjecture 1.8.
* Every failing F in the table is odd (an observation, not explained).
* The failures are rich in monogons. Example at (V, F) = (5, 7): profile 4/0, cell lengths 1,1,1,1,5,10,11.

### 3.2 How tight the systems are

For every acyclic class the census counted the covering choices out of 3^V (`census count V FILE`):
* the minimum is 2 at V = 5, 6 and 7;
* at V = 7, 4,767 classes have exactly 2 and 11,832 have exactly 3.

The tight classes we inspected share one pattern:
* a forcing chain starts from a monogon: a cell of length 3 is forced by the monogon's pairing, then one of length 5,
  and so on;
* one bigon pair leaves two solutions;
* one very long cell absorbs the rest.

So the systems can be essentially unique, and no local greedy rule finds them. Theorem B's tree is a global object.

### 3.3 Rainbow trees and F₂-acyclicity

Tallies over all all-twisted χ = 1 classes (`census count V FILE --tree`, which also tests H₂(P; F₂) = 0):

| V | F₂-acyclic, with tree | F₂-acyclic, no tree | not F₂-acyclic, with tree | not F₂-acyclic, no tree |
|---|---|---|---|---|
| 4 | 351 | **0** | 116 | 54 |
| 5 | 3,856 | **0** | 2,006 | 1,037 |
| 6 | 56,147 | **0** | 33,770 | 14,389 |
| 7 | 799,104 | **0** | 626,440 | 261,930 |

Theorem B predicts the zeros in the second column. All 54 + 1,037 + 14,389 + 261,930 classes without a tree still
have π-corner systems (§2.3). Among all χ = 1 classes with V = 7 the fewest covering choices is 1 (3,387 classes),
against 2 among the acyclic ones.

## 4. V = 8: partial census (computed, incomplete)

* **Skeleta.** `census skel2 8` lists 1,635 connected 4-regular multigraphs on 8 vertices in the refined canonical
  form. No second generator checked this count. They are ordered by decreasing number of loops plus multi-edge
  excess, so the skeleta richest in short cells come first.
* **Run.** The census ran for 62 minutes (`runs.sh census 8`, resumable) and finished skeleta 1–599:
  * 3.05 G search nodes and 30.5 M leaves;
  * **12,528,343 all-twisted χ = 1 classes, 2,789,956 acyclic, 0 without a π-corner system**.

  Per-skeleton lines are in `results/round46_stable_v8_partial.txt`. Skeleta 600–1,635 were not done, so this is
  not a census of V = 8.
* **Consistency with Round 45's V = 8 sample** (360 N-images). Each sample's skeleton was located with
  `census canon 8`. The 295 samples on finished skeleta are all found, and the 65 on unfinished skeleta are not
  (`runs.sh` part `v8member`).
* **Independent checks.** 500 random acyclic classes were rechecked independently, and 300 passed the Theorem B
  checks, with 0 failures.
* **What this adds.** By Theorem B, "no acyclic class without a system" holds for every V. So the partial run mainly
  checks the implementation. It also adds evidence for Conjecture 1.8: all 12.5 M classes, acyclic or not, have
  systems.

## 5. Q3 (exact orbifold comparison with B³): not attempted

* The time went to Theorem B and the census.
* Q3 needs B³'s class walked to V = 12, stratified by type, with exact invariants: A₅ counts, and H₁ of covers of
  degree ≤ 5. These would then be compared with the candidates' full `tw = 2` lists: 8,268 classes in
  `results/round42_stable_c4c11_tw2.lt.gz` and 65,957 in `results/round42_stable_r107c13_tw2.lt.gz`.
* These are heavy A₅ jobs. They would have competed with the census for the single heavy-job slot.
* Round 45's sampled comparison (no coincidence, exact separation) remains the latest result.

## 6. Files and reproduction

Written this round:
* `experiments/round46_stable_census.cpp`: skeleta, census, `--cells F`, covering counts, `--tree` tallies.
* `experiments/round46_stable_censussum.py`: totals, profiles, the acyclic list.
* `experiments/round46_stable_fqwcount.py`: per-skeleton comparison with FQW's CSV tables (`python3 -I`).
* `experiments/round46_stable_crosscheck.py`: an independent Python checker with modes `member`, `recheck`, `tree`,
  `random` and `adj`.
* `experiments/round46_stable_graphlemma.py`: Lemma 1.4 and Remark 1.5 checks (`zu`, `euler`, `bip`).
* `experiments/round46_stable_runs.sh`: the job chain, `bash round46_stable_runs.sh S PART`.
* `results/round46_stable_census_v7_acyclic.txt.gz`: the 373,786 acyclic V = 7 classes.
* `results/round46_stable_census.txt`:
  * census totals for V ≤ 7 and per-skeleton lines for V = 7;
  * the FQW comparison, membership and recheck outputs;
  * the F-variant table and the covering-count histograms.
* `results/round46_stable_theoremB_checks.txt`: the outputs of §1.4 and §3.3.
* `results/round46_stable_v8_partial.txt`: the partial V = 8 run (totals, the check against Round 45's samples,
  independent checks, per-skeleton lines, the 1,635 skeleta).

Reproduction, with S a scratch directory, in this order:
```
bash experiments/round46_stable_runs.sh S build
bash experiments/round46_stable_runs.sh S skel
for V in 2 3 4 5 6 7; do bash experiments/round46_stable_runs.sh S census $V; bash experiments/round46_stable_runs.sh S summary $V; done
for V in 2 3 4 5 6; do bash experiments/round46_stable_runs.sh S fqwcheck $V; done     # needs FQW's CSVs
bash experiments/round46_stable_runs.sh S member
bash experiments/round46_stable_runs.sh S recheck 7 3000
bash experiments/round46_stable_runs.sh S tree 7 2000
bash experiments/round46_stable_runs.sh S random
bash experiments/round46_stable_runs.sh S graphlemma
bash experiments/round46_stable_runs.sh S count 7 census/acyc7.txt        # covering-count histogram
bash experiments/round46_stable_runs.sh S count 7 ALL7 --tree              # ALL7: lines '0 0 0 x SIGNATURE', all classes
bash experiments/round46_stable_runs.sh S skel2 8; cp S/census/skel2_8.txt S/census/skel8.txt
bash experiments/round46_stable_runs.sh S census 8           # resumable; about 5 s per skeleton
bash experiments/round46_stable_runs.sh S v8member           # Round 45's V = 8 samples vs the finished skeleta
bash experiments/round46_stable_runs.sh S cells 5 7          # one F-variant
```

No Lean file was written. The new proof uses Rado's theorem and Euler circuits of multigraphs; formalising them was
out of reach within this round's time.

## 7. Leads for Round 47

1. **Close the inputs of Corollary A′.** Conjecture 4.1 now depends only on them:
   * a complete proof, or a precise citation, of the normal-surface normalisation in Theorem A;
   * a full proof of Round 44's Lemma 2.2 (T̃(P) is an ideal triangulation of int M̃(P)).

   Formalising the combinatorial part (Lemmas 1.3 and 1.4 and the tree step) in Lean is feasible. It needs Rado's
   theorem, or a direct augmenting-path proof for colour classes of size 3.
2. **The next layer: one untwisted cell (tw = V).**
   * B³'s class contains free members with tw = V, so no general theorem can hold there.
   * The π-angle route needs angle sum 2 on every untwisted cell. A natural sufficient condition is a rainbow
     spanning tree of K(P) in which every untwisted cell has degree ≥ 2. Each tree edge at v supplies a π-corner
     from v to both of its end cells.
   * Test which tw = V classes of the census-style enumeration carry such structures, against the A₅-certified
     free/non-free split of Rounds 39–45.
3. **Q3 with exact invariants** (§5), and **Conjecture 1.8** (covering choices whenever F ≤ V + 1). For the latter,
   the 225-class sample of §1.4 gives non-F₂-acyclic test cases where the homological argument fails but systems
   exist.
