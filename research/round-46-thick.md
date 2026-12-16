# Round 46 — track thick: Conjecture M is a theorem, and the genus-3 (stable) test

**No disproof is claimed.** Nothing in this report disproves the AC conjecture, ordinary or stable.

Labels: **Lean** (theorem name), **proved** (complete argument written here), **computed** (reproduction command
in §6 plus an independent second check), **external** (citation, quoted verbatim where read), **heuristic**,
**open**.

## 0. Summary

1. **Conjecture M of Round 45 is a theorem** (proved, modulo the external theorems of Homma–Ochiai–Takahashi,
   Zieschang and Perelman; §1.3). Take any thickenable two-generator presentation of the trivial group whose orbit
   has Whitehead-minimal length m > 2. Then at *every* minimal representative (r₁, r₂), some r_j contains a rotation
   ρ of r_k^{±1} (k ≠ j) as a cyclic subword: r_j = cyc(ρw). The state (cyc(w), r_k) is again thickenable, presents
   the trivial group, has length < m, and is a single R25 engine edge, wρ·ρ⁻¹ = w. By induction, every such orbit
   reaches (x, y) through orbits of strictly decreasing length. Proof ingredients:
   * Zieschang (minimal representatives are geometric);
   * Perelman (the diagram is a Heegaard diagram of S³);
   * the HOT wave theorem (a wave exists);
   * a new cut-vertex lemma (the wave cannot be on the generator side at a minimal representative);
   * an annulus lemma (the wave cuts off a literal copy of the other relator).

   The combinatorial skeleton is in Lean (`ACResearch.Round46.ThickM.reach_of_wave`, `not_thick_of_closed`).
2. **Consequence (proved): the rank-2 Lackenby criterion can never eliminate a candidate.** A closed cap-c
   component contains a thickenable orbit of length ≤ c iff it contains (x, y). A thickenable orbit stored at length
   c + 1 or c + 2 puts (x, y) into the cap-(c + 2) component. The Round 45 scan and the rank-2 filter requested for
   this round (Q3) are therefore subsumed by the (x, y) lookup that every component run already does. This closes
   Round 45 lead 1. The only route through Lackenby that is left is the stable one (rank ≥ 3).
3. **Direct enumeration of genus-2 Heegaard diagrams of S³** (computed; §2).
   * Method: skeleton, band weights and twists on four holes; every traced 2-curve system with determinant ±1.
   * Agreement with Round 45: at total length ≤ 14 the enumeration reproduces the 28 thickenable orbits of the
     Round 45 brute-force census exactly.
   * At L ≤ 40 (19.6 M traces, 63 s) there are 4,396 non-trivial orbits, all thickenable by the Round 45 exact test.
     2,081 descend to (x, y) by wave steps, and every one of them is π-reducible at every minimal representative, as
     Theorem M predicts. The other 2,315 do not descend.
   * Non-descending orbits have non-trivial groups.
     * Computed: 2,311 of the 2,315 have an explicit non-trivial finite permutation image (GAP low-index subgroups or
       quotients onto PSL(2, q), q ≤ 131, or PSU(3,3)). Each image was re-checked without GAP.
     * Proved by hand: the remaining 4, of minimal length 38–39, map onto the hyperbolic triangle groups Δ(2,7,17)
       and Δ(5,7,17).
   * Certificates: all 2,081 descents were replayed as explicit AC paths by `round24_coordinator_acverify.py`, every
     one with strictly decreasing cyclic length.
4. **Genus-3 exact test** (computed; §3). `experiments/round46_thick_g3.cpp` is the Round 45 method on six holes:
   planarity now matters, plus admissibility and Zieschang at orbit level. Validation:
   * 0 disagreements with an independent Python brute force on 1,955 multiwords;
   * 509/509 forward positive controls;
   * 0 disagreements with the Round 45 rank-2 tester on 4,000 pairs.

   **Stabilised walks** (r₁, r₂, z) with mixing moves at slack 2:
   * No thickenable state was found for any of the nine candidate presentations tested, which include C4,
     F3_R107, U18a, V20a/b/c, V22 and E4_E562.
   * F3_R107's walk is complete at cap 19; the other walks are partial (240 s each).
   * The AK(2) positive control produces 33 thickenable states.
   * A thickenable stabilisation would only remove a candidate as a *stable* counterexample. None was found.
5. **Rank-3 analogue of M** (computed, random sample; §3.5).
   * 1,253 random genus-3 three-curve systems with determinant ±1: 1,250 descend by wave steps. The 3 that do not
     have non-trivial groups.
   * Ochiai's wave-free genus-4 diagram of S³ (external, read) still trivialises monotonically within its own
     length, by general AC and Nielsen moves (15 → 4).
   * No violation of the rank-n analogue of M was found.

## 1. Conjecture M (Round 45 §3.7) is a theorem

### 1.1 External statements (read in the sources this round)

* **Homma, Ochiai, Takahashi**, "An algorithm for recognizing S³ in 3-manifolds with Heegaard splittings of genus
  two", Osaka J. Math. 17 (1980) 625–648 (PDF read; text extracted with `pdftotext`, figures inspected).
  * Standing assumptions: "we assume that every Heegaard diagrams in the paper have the non-empty intersecting
    property (or simply NEI-property). That is in every Heegaard diagram each meridian of one of the two complete
    systems of meridians intersects at least one meridian of the other." "A Heegaard diagram is said to be normal if
    the set of domains contains no domain whose boundary consists of exactly two edges." "We remark that every
    domain with exactly two edges is a 2-disk by the NEI-property." "Hereafter we assume that all Heegaard diagrams
    in this paper are normal, unless otherwise specified."
  * Waves: "A domain U in Ω is called to be distinguished if among the edges that form its boundary there are two
    edges E1 and E2 belonging to a single meridian and their orientations agree in any circuit around the boundary
    of U. … A segment τ inside a distinguished domain joining interior points of the distinguished edges is called
    a wave."
  * Wave-moves: "Let N be a regular neighborhood of y∪τ in F. By the definition of waves, the boundary of N has
    three components. Let y(τ) be the component of ∂N which is not isotopic on F to any meridians in v … We note
    that the wave-moves of a Heegaard diagram are strictly simpler than the original one."
  * **Main Theorem.** "All Heegaard diagrams of genus two of the 3-sphere S³ other than the canonical one are always
    reducible." Reducible means that a sequence of wave-moves leads to the canonical diagram. The introduction
    states the same thing as: "Every Heegaard diagram of genus two of the 3-sphere S³, other than the canonical one,
    alway contains at least one reducible part" (a distinguished domain).
  * Lemma 4 (from Ochiai, Math. Sem. Notes Kobe Univ. 7 (1979) 573–590, not read): every W-graph is of type I, II or
    III (Fig. 3). In type III the vertex x₁⁺ is a cut vertex.
  * π-reducibility: Π(v) "is called to be π-reducible if one of the two words R1 and R2 … is contained in the other
    as a cyclic word."
  * **Corollary 2.** "Let us suppose that M is the 3-sphere S³. If G(v, H) is of type I or II but not III, then
    Π(v) is π-reducible." Its proof: "Since G(v,H) is not of type III, we may assume that the wave τ is associated
    with w1. Then G(w,H) is of type III and so the word R2 is contained in R1 as cyclic word".
* **Ochiai**, "A counterexample to a conjecture of Whitehead and Volodin–Kuznetsov–Fomenko", J. Math. Soc. Japan 31
  (1979) 687–691 (PDF read).
  * It gives a genus-4 Heegaard diagram of S³ with no distinguished domain: "Thus, even though the Heegaard diagram
    … gives S³, it is not reducible. Hence Algorithm (A) is false in the case of genus four."
  * Its dual presentation is ⟨v₂, v₃, v₄, v₅ | v₃²v₄, v₂v₃⁻¹v₄⁻¹v₅v₄⁻¹v₃⁻¹, v₃v₅, v₄v₅⁻¹v₂v₅⁻¹⟩. The presentation
    was transcribed from the page image because the OCR is garbled.
  * "Remark that it remains an open question to determine whether Algorithm (A) is necessary in the case of genus
    three." A genus-3 example is attributed to Morikawa in later literature; this is recalled only, not read.
* Used as in Round 45 (external there, unchanged):
  * Zieschang's Theorem 2.31 and Proposition 2.14 (via Quintanilha's thesis);
  * Lackenby's Theorem 1.3;
  * the classical Whitehead length formula for (A, a): |φ(W)| − |W| = |E(A, Aᶜ)| − deg a;
  * "half lives, half dies" for compact orientable 3-manifolds;
  * Perelman.

### 1.2 Setting

States, orbits, minimal length and Theorem A are as in Round 45 §1–2. For an orbit O ≠ O(x, y) of a pair
presenting the trivial group, *thickenable* means the equivalent conditions (a)–(c) of Theorem A (Round 45 §2.3).

The *engine edges* are those of R25 `products()`. Out of a minimal representative (A, B) they go to
(cyc(rot_i(A)·rot_l(B)^ε), B) and (A, cyc(rot_i(B)·rot_l(A)^ε)), with ε = ±1 and all rotations. An edge is kept if
its length is ≤ prodcap (default c + 12). The *closed cap-c component* of an orbit is everything reachable along
edges out of orbits of length ≤ c. Orbits of length c + 1 and c + 2 are stored but not expanded.

Fix a minimal representative (r₁, r₂) of a thickenable O ≠ O(x, y), with m = |r₁| + |r₂| > 2. Let
H = B ∪ h_x ∪ h_y be the genus-2 handlebody, F = ∂H, and α = {α_x, α_y} the boundaries of the cocores.

* **Step 0 (geometric realisation; from Theorem A(c), Proposition 2.14 and (iii)).** There are disjoint simple
  closed curves c₁, c₂ ⊂ F reading r₁, r₂ letter for letter. So |α ∩ β| = m, where β = {c₁, c₂}.
* **Step 1 (S³; proved).** Let N = H ∪ (2-handles along c₁, c₂).
  * N is compact and orientable, π₁(N) = ⟨x, y | r₁, r₂⟩ = 1, and χ(N) = χ(K) = 1 − 2 + 2 = 1.
  * H₁(N; ℚ) = 0, so by half-lives-half-dies H₁(∂N; ℚ) = 0. Hence every component of ∂N is a sphere.
  * χ(∂N) = 2χ(N) = 2, so ∂N is one sphere.
  * N̂ = N ∪ B³ is closed and simply connected, so N̂ = S³ (Perelman).
  * H′ = (2-handles) ∪ B³ is a genus-2 handlebody in which c₁, c₂ bound a complete system of meridian discs.

  So (F; α, β) is a genus-2 Heegaard diagram of S³ in HOT's sense, with v = α and w = β. HOT's words R_i are the
  r_i, and HOT's W-graph G(v, H) is the Whitehead graph Wh(r₁, r₂), drawn on the four-holed sphere S = F cut along
  α (holes x⁺, x⁻, y⁺, y⁻).

### 1.3 Theorem M

**Lemma 1 (normal, NEI, not canonical; proved).**
* *Normal.* A two-edge domain is a disc bounded by one α-edge and one β-edge (HOT's remark above). Its β-edge is an
  arc of β ∩ S with both ends on the same hole, i.e. a loop of Wh. A loop is a cancelling corner a a⁻¹, and the r_i
  are cyclically reduced. So there are none.
* *NEI.* Both generators occur, since otherwise the group would map onto ℤ, and both r_i are non-empty.
* *Not canonical.* The canonical diagram has |α ∩ β| = 2 < m. ∎

**Lemma 2 (Wh is connected; proved).** Suppose a component Z of Wh contains x⁺ but not x⁻. Then the Whitehead
automorphism (Z, x⁺) changes the length by 0 − deg x⁺ < 0, contradicting minimality. The same holds for y.
Otherwise the components are {x±} and {y±}. Then every corner joins letters of one generator, so each r_i is a power
of one generator, and the trivial group forces O = O(x, y). ∎

Hence every face of Wh in the sphere Ŝ (S with its holes collapsed) is a disc. Domains correspond to faces, and an
α-edge of a domain on hole h corresponds to a corner of the face at the vertex h.

**Lemma 3 (bigon principle; proved).** Let D ⊂ F be a closed disc with ∂D = e ∪ s, where e is an arc of α, s is an
arc of β, and int D ∩ β = ∅. Then D contains a two-edge domain. In particular no such D exists in our diagram.

*Proof.* int D ∩ α consists of arcs with both ends on s. They cannot meet e, and there are no closed α-curves in D,
since α-curves are essential. Either an innermost such arc, or e itself if there is none, cuts off a disc bounded by
one α-arc and one β-arc whose interior misses α ∪ β. That disc is a two-edge domain. ∎

**Lemma 4 (no wave on the generator side; proved; cut-vertex argument).** No distinguished domain has its
distinguished edges on α.

*Proof.*
1. Suppose E₁ ≠ E₂ ⊂ α_x are the distinguished edges of U. "Orientations agree in any circuit around the boundary
   of U" means that U lies on the same side of α_x along E₁ and along E₂. So E₁ and E₂ are two different corners of
   the face U at the same vertex, say x⁺.
2. Join the two corners by an arc in U and close it at x⁺. This gives a simple closed curve ℓ ⊂ Ŝ meeting Wh only
   at x⁺.
3. The two corners split the edges at x⁺ into two non-empty blocks, which lie on different sides of ℓ. There are no
   loops, so each side contains vertices adjacent to x⁺.
4. Let Z be the set of vertices on the side of ℓ that does not contain x⁻. Every edge at a vertex of Z ends in
   Z ∪ {x⁺}.
5. For A = Z ∪ {x⁺}, the length formula gives |φ(r₁r₂)| − m = (deg x⁺ − |E(x⁺, Z)|) − deg x⁺ = −|E(x⁺, Z)| < 0.
   This contradicts minimality.

The same argument applies to α_y. ∎

**Lemma 5 (annulus lemma; proved).** Suppose c_j has a wave τ ⊂ U with endpoints P ∈ E₁ and Q ∈ E₂, where E₁ ≠ E₂
are distinguished edges on c_j, and let k ≠ j. Write c_j = a₁a₂, where a₁ runs from P to Q and a₂ from Q to P. Let
u and v be the words read along a₁ and a₂, so that r_j = cyc(uv).

Then, possibly after exchanging a₁ and a₂, u = s ρ s⁻¹ for some word s, where ρ is a rotation of r_k^{+1} or
r_k^{−1} letter for letter. Moreover a curve c″ ⊂ F ∖ (c₁ ∪ c₂) reads v.

*Proof.* Cut F along β to get the four-holed sphere S′, with holes J⁺, J⁻, K⁺, K⁻, where J⁺ is the side of c_j
containing τ. The arcs of α ∩ S′ are disjoint. τ is an arc from J⁺ to J⁺ missing α. Since E₁ ≠ E₂, both a₁ and a₂
contain points of α. The neighbourhood of J⁺ ∪ τ in S′ is a pair of pants bounded by J⁺, c′ ≃ a₁ ∪ τ and
c″ ≃ a₂ ∪ τ (push-offs; with c_j these are the three components of HOT's ∂N(c_j ∪ τ)). c′ reads u and c″ reads v,
since τ meets no α. Let X′ and X″ be the components of the rest of S′, bounded by c′ and c″.

1. *Each of X′, X″ contains a hole.* Suppose X′ contains none.
   * Then X′ ∪ (collar along a₁) is a disc bounded by a₁ ∪ τ.
   * α-arcs enter it through a₁ and must leave through a₁. An α-arc e with ends on a₁, together with the sub-arc
     s_e ⊂ a₁ between its ends, bounds a disc that avoids τ.
   * This contradicts Lemma 3.

   So one of X′, X″ contains exactly one hole h. Exchanging a₁ and a₂ if necessary, it is X′, and X′ is an annulus
   between c′ and h.
2. *h ≠ J⁻.* Otherwise c′ would be isotopic to c_j. Then the cyclic reduction of u would be r_j^{±1}, because
   readings represent free homotopy classes in H. But |u| < |r_j|.

   So h ∈ {K⁺, K⁻} and c′ is isotopic to c_k.
3. *The arcs in R = X′ ∪ collar.* R is an annulus with outer boundary a₁ ∪ τ and inner boundary h. Every α-arc in R
   joins h to h, a₁ to a₁, or a₁ to h.
   * *h to h.* The arc cuts off a disc of R bounded by an α-arc and an arc of c_k. This contradicts Lemma 3.
   * *a₁ to a₁ (e, with sub-arc s_e).* Either e ∪ s_e bounds a disc avoiding τ, which contradicts Lemma 3, or
     e ∪ s_e is a core of R.
   * *Nesting.* The core-type arcs are nested: e₀ ⊂ … ⊂ e_t, with ends p_t, …, p₀, q₀, …, q_t in this order along
     a₁. Two of them with disjoint sub-arcs would give an inessential one inside the other's complementary disc.
   * *No other arcs between them.* By Lemma 3 and the choice of e₀ (innermost) and e_t (outermost), no further
     α-arcs meet a₁ between consecutive e_i, or between e_t and τ.
   * *Letters at the ends.* Each e_i is a sub-arc of one α-curve α_{g_i} lying on the τ-side of c_j. That curve
     therefore crosses c_j at p_i and q_i in opposite directions, giving the letters g_i^{ε_i} at p_i and
     g_i^{−ε_i} at q_i.
   * *The remaining arcs.* The remaining α-points of a₁, those in (p₀, q₀) (or all of a₁ if t = −1), are the ends
     of arcs running to h. These arcs are parallel in the annulus between e₀ ∪ [p₀, q₀] and h.
   * *Reading ρ.* A core curve γ of that annulus, pushed off e₀, crosses exactly these arcs, once each. A push-off
     of h does the same. Oriented in parallel, both get the same letter from each arc: the name of the α-curve and
     the direction of crossing from one boundary to the other. So the word ρ read along (p₀, q₀) is reading(γ) cut
     at e₀, a rotation of r_k^{±1} letter for letter.

   Hence u = g_t^{ε_t}⋯g₀^{ε₀} · ρ · g₀^{−ε₀}⋯g_t^{−ε_t} = sρs⁻¹. Finally, c″ lies in S′, so it misses c₁ ∪ c₂. ∎

**Theorem M (proved, modulo the externals of §1.1).** Let O ≠ O(x, y) be a thickenable orbit of balanced
two-generator presentations of the trivial group, with minimal length m. Let (r₁, r₂) be *any* minimal
representative. Then:
1. there are j ≠ k, a rotation ρ of r_k^{±1} and a word w with r_j = cyc(ρw), and |cyc(w)| + |r_k| < m;
2. (cyc(w), r_k) is an engine edge out of (r₁, r₂): the rotation of r_j starting after ρ is wρ, ρ⁻¹ is a rotation
   of r_k^{∓1}, and wρ·ρ⁻¹ = w;
3. (cyc(w), r_k) presents the trivial group, and its orbit O′ is thickenable with m(O′) < m.

Consequently O reaches O(x, y) along engine edges through orbits of strictly decreasing minimal length, and every
product used has length < m. In particular O's closed cap-m component contains (x, y). This is Round 45's
Conjecture M; R45 wrote it as "lies in the closed cap-m component of (x, y)", and here edges are read in the
direction from O.

*Proof.*
1. By Steps 0–1 and Lemma 1, (F; α, β) is a normal NEI genus-2 Heegaard diagram of S³ other than the canonical one.
   By HOT's Main Theorem it contains a distinguished domain. By Lemmas 2 and 4 its distinguished edges lie on some
   c_j.
2. Lemma 5 gives r_j = cyc(sρs⁻¹v). So ρ is a cyclic subword of r_j with complement w = s⁻¹vs, and cyc(w) = cyc(v).
3. Lengths: |cyc(w)| + |r_k| ≤ |v| + |r_k| = m − |u| < m.
4. Group: ⟨x, y | cyc(w), r_k⟩ = ⟨x, y | r_j, r_k⟩ = 1, because w is a conjugate of r_j times a conjugate of
   r_k^{∓1}. Hence w ≠ 1, since a one-relator group on two generators is infinite.
5. Thickenability:
   * c″ and c_k are disjoint simple closed curves reading the semigroup words v and r_k. By (iii),
     ⟨x, y | v, r_k⟩ is thickenable.
   * By the reducedness lemma (iv), the cyclically reduced realisation of some Aut-image of (cyc v, r_k) is
     thickenable. That is Theorem A(a) for O′.
6. The engine expands every orbit at its minimal level set, and parts 1–3 of the statement hold at every minimal
   representative. So the induction on m (Lean `reach_of_wave`) gives the path. m(O′) = 2 forces O′ = O(x, y). ∎

*Remarks.*
* Lemma 4 shows that at a minimal representative G(v, H) has no cut vertex, so it is not of type III. HOT's
  Corollary 2 then already yields π-reducibility in HOT's sense ("contained … as a cyclic word").
* Lemma 5 adds what the induction needs:
  * the containment is literal (a rotation of r_k^{±1}, possibly flanked by s and s⁻¹ in u);
  * the complement is the relator read by the wave-moved curve c″;
  * the new orbit is again thickenable.
* The step is exactly HOT's wave-move on the w-side, read as an AC move. The w-side wave cuts the 2-handle disc of
  c_j along τ into the discs of c′ ≃ c_k and of c″.

### 1.4 Consequences (proved)

* **Corollary M1 (the rank-2 criterion is the (x, y) lookup).** Let C be the closed cap-c component of a balanced
  presentation of the trivial group, with prodcap ≥ c.
  * If C contains a thickenable orbit of length ≤ c, then (x, y) ∈ C.
  * If C stores a thickenable orbit of length c + 1 or c + 2, then (x, y) lies in the closed cap-(c + 2) component.

  *Proof.* Theorem M, all of whose products have length < m ≤ c. In Lean this is `not_thick_of_closed`. ∎
* **Corollary M2 (Round 45 and Q3 of this round).** Every candidate component of Rounds 44–45 lacks (x, y). By M1
  it contains no thickenable orbit at its cap, which explains Round 45's zero hits structurally. Running the exact
  rank-2 test on any *new* component data can only fire where the (x, y) lookup of the same run, or the next cap,
  already fires. So no rank-2 elimination is possible, and no rank-2 certificate is needed.
* **Corollary M3 (length-monotone triviality with a move count).** Every Aut-image and every semigroup realisation
  of a thickenable balanced presentation of the trivial group with minimal length m is AC-trivial. The path is
  explicit: at most m − 2 wave steps, each preceded by a Whitehead minimisation, with strictly decreasing minimal
  length. Each wave step removes |u| ≥ |r_k| ≥ 1 letters.

  In the data the number of steps is at most 12 at L ≤ 30. `experiments/round46_thick_cert.py` turns such a
  descent into an AC path in the original basis.

  *Remark (heuristic).* Lackenby's Theorem 1.3 gives no move count ("no information about the number of
  Andrews-Curtis moves"). In rank 2 that information is supplied by HOT plus Lemmas 4–5.

### 1.5 Lean

`lean/ACResearch/Round46/ThickM.lean` (namespace `ACResearch.Round46.ThickM`) formalises the combinatorial part.
The geometric input (Theorem M's wave step) is an explicit hypothesis `hwave` on abstract `E`, `len`, `T`.

* `ReachWithin E len c s u`: a path of E-steps through states of length ≤ c; `ReachWithin.mono`.
* `reach_of_wave`: if every thickenable s ≠ o has an edge to a thickenable t with len t < len s, then every
  thickenable s reaches o within len s. This is Conjecture M from the wave step, by strong induction.
* `mem_of_reach` and `not_thick_of_closed`: Corollary M1 for any set closed under edges out of states of length ≤ c.
* `reach_len_le`.
* `wave_product`: (v·ρ)·ρ⁻¹ = v.
* `wave_product_conj`: the conjugated form, for the flanked subword sρs⁻¹.

No `sorry` and no `native_decide`. `lake env lean ACResearch/Round46/ThickM.lean` exits 0. `#print axioms`:

| Theorems | Axioms |
|---|---|
| `reach_of_wave`, `not_thick_of_closed`, `reach_len_le` | [propext, Classical.choice, Quot.sound] |
| `mem_of_reach`, `ReachWithin.mono` | none |
| `wave_product`, `wave_product_conj` | [propext] |

## 2. Direct enumeration of genus-2 Heegaard diagrams of S³ (computed)

### 2.1 Method (`experiments/round46_thick_heeg.cpp`, mode `--enum LMAX OUT`)

By Theorem A, (iii) and Perelman, the thickenable trivial-group orbits are exactly the orbits of readings of
genus-2 Heegaard diagrams of S³. The program enumerates these diagrams forward. The skeleton enumeration, tracing
and exact test are copied, with attribution, from `round45_thick_test.cpp`.

1. Enumerate all loop-free support patterns (masks 1..63) and their plane skeleta, up to mirror image.
2. Enumerate band weights ≥ 1 with total ≤ LMAX and degree balance d_x = d_X, d_y = d_Y, and all twists.
3. Trace the curves. Keep the systems of exactly two closed curves (4 traced cycles in the doubled
   picture) whose exponent-sum determinant is ±1. This determinant condition is necessary for the trivial group.
4. Canonicalise each multiword to its orbit (Whitehead minimisation, minimal level set, `full_key`).
5. For each orbit, in order of increasing minimal length:
   * rerun the Round 45 exact test (stage 4 = thickenable);
   * record whether a π-reduction (r_j contains a rotation of r_k^{±1}, complement non-empty) exists at all, some or
     none of the minimal representatives;
   * set **descends** = 1 if some π-reduction leads to an orbit already marked descending, or to length ≤ 2.

Output: `OUT.orbits.tsv` (key, minlen, #minreps, exact stage, π-all, π-some, descends, steps, first diagram) and
`OUT.summary.json`.

### 2.2 Results

* **Reproduction of Round 45 (second check of the enumeration).**
  * `--enum 14` gives 28 orbits with determinant ±1, (x, y) included.
  * Their keys, canonicalised by `--keys`, are *identical* to the Round 45 brute-force census list of the 28
    thickenable orbits of `results/round45_thick_conjT.json` (`runs.14.thickenable_list`, (x, y) included). That
    list came from enumerating all pairs of length ≤ 14 and testing them, a completely different method.
  * The 4 Round 45 orbits that do not reach (x, y) are exactly the 4 non-descending ones here.
* **L ≤ 30** (3,689,612 traced systems, 7.8 s):
  * 1,062 orbits, including (x, y). All 1,061 others pass the exact test.
  * 596 descend to (x, y) by π-reductions, and all 596 are π-reducible at every minimal representative.
  * 465 do not descend. One of them, (xxxYYYYY, xxYxxYxxYYYYYxYYYYY) of minimal length 27, is π-reducible at some
    but not all minimal representatives. By Theorem M such an orbit cannot be a trivial-group orbit; its group is
    non-trivial (§2.3).
* **L ≤ 40** (19,575,171 traced systems, 62.9 s):
  * 4,397 orbits. All 4,396 non-trivial ones pass the exact test.
  * **2,081 descend**, all π-reducible at every minimal representative; **2,315 do not descend**.
  * Five non-descending orbits are π-reducible at some but not all minimal representatives, at minimal lengths 27,
    33, 37, 37 and 37.

| minimal length m | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orbits | 1 | 1 | 1 | 3 | 2 | 4 | 7 | 8 | 12 | 8 | 11 | 21 | 27 | 33 | 52 | 34 | 76 | 44 | 106 | 70 | 137 | 86 | 181 | 136 |
| descend | 1 | 1 | 1 | 3 | 2 | 3 | 5 | 7 | 8 | 7 | 11 | 16 | 21 | 20 | 26 | 20 | 42 | 24 | 60 | 45 | 71 | 43 | 89 | 70 |

| m | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| orbits | 238 | 150 | 298 | 209 | 395 | 254 | 490 | 312 | 621 | 368 |
| descend | 111 | 81 | 134 | 93 | 188 | 105 | 218 | 140 | 263 | 152 |

Example: (x, xyxYxyxYxyxYxyxYxyxYxyxYxyxYY), m = 30, descends in 7 wave steps. Example certificate:
(xxxxYYYYYYY, xxxxxxxYYYYYYYYYYYY) has cyclic lengths 30 → 19 → 11 → 8 → 3.

### 2.3 Second checks

* **Non-descending orbits are not trivial-group orbits.**
  * `experiments/round46_thick_gapcheck.py` (GAP 4, `gap -q -o 2g`) uses two stages:
    1. `LowIndexSubgroupsFpGroup(G, 8)` and the permutation action on the cosets of a proper subgroup;
    2. otherwise `GQuotients(G, H)` for H in a fixed list. The list uses GAP's `AlternatingGroup(n)`, `PSL(2,q)`
       (GAP's permutation group PSL(2, q) itself, not an image of SL or GL), `PSL(3,3)`, `PSU(3,3)` and
       `MathieuGroup(11)`.

    It prints permutation images X, Y of x, y.
  * `experiments/round46_thick_homcheck.py` re-checks every image without GAP: both relators evaluate to the
    identity permutation, and the image is non-trivial.
  * **L ≤ 30: 465/465 non-descending orbits have a non-trivial image, and all 465 certificates pass the GAP-free
    check.**
    * Low index, 309: index 5 (49), 6 (106), 7 (100), 8 (54).
    * Quotients, 156: PSL(2,11) 58, PSL(2,13) 40, PSL(2,8) 23, PSL(2,16) 18, PSL(2,19) 11, PSL(2,23) 2,
      PSL(2,25) 2, PSL(2,43) 2.

    File: `results/round46_thick_nondescending_L30.json`.
  * **L 31–40 (1,850 orbits): see the addendum at the end of this section.**
  * Heuristic: these are genus-2 Heegaard diagrams of homology spheres other than S³. The index-5/6 images of
    order-120 type fit the Poincaré sphere, as in Round 45.
* **Certificates for the descents** (`experiments/round46_thick_cert.py`).
  * Independent Python code recomputes each descent from the orbit key: Whitehead steps by transvections, plus wave
    steps.
  * It replays the descent in the original basis as AC moves: conjugations, products r_j ← r_j·(conjugate of
    r_k^{∓1}), and final conjugations to single letters.
  * It asserts strictly decreasing cyclic length.
  * It verifies the path with `experiments/round24_coordinator_acverify.py` (target `basis`).
  * Results: L ≤ 30, **596/596 ok**; minimal lengths 31–40, **1,485/1,485 ok** (each run under 2 minutes). File:
    `certificates/round46_thick_M_descents_L40.json.gz` (2,081 certificates).
  * Re-check of the repository file: all 2,081 certificates extracted from the gzip and re-run through acverify
    one by one pass.

  These certify AC-triviality of the enumerated S³ readings. They are not candidates; they validate the descent
  code against an independent checker.
* **Consistency with Theorem M.** If Theorem M were false, a trivial-group orbit without a wave step would appear as
  a non-descending orbit with trivial group. At L ≤ 40 every one of the 2,315 non-descending orbits has a certified
  non-trivial finite image (2,311) or a hand-proved hyperbolic triangle-group image (4). So no such orbit
  exists.

**Addendum: the GAP check at minimal lengths 31–40 (computed).** There are 1,850 non-descending orbits.

* **1,840** have a non-trivial permutation image from `round46_thick_gapcheck.py`, and all 1,840 pass the GAP-free
  check (`round46_thick_homcheck.py`: `certificates_ok` 1840). File: `results/round46_thick_nondescending_L40.json`.
  * Low index, 1,207: index 5 (145), 6 (409), 7 (395), 8 (258).
  * Quotients, 633: PSL(2,11) 191, PSL(2,13) 124, PSL(2,19) 75, PSL(2,8) 45, PSL(2,16) 45, PSL(2,17) 45,
    PSL(2,23) 33, PSL(2,25) 21, PSL(2,43) 18, PSU(3,3) 14, PSL(2,31) 12, PSL(2,29) 8, PSL(2,37) 2.
* **10** orbits, of minimal lengths 36–40, have no image in that search. They are critical: a trivial-group orbit
  among them would contradict Theorem M.
  * Extended search with `round46_thick_gapcheck2.py`: GQuotients onto PSL(2,q) for the prime powers
    53 ≤ q ≤ 160 not tried before, then index ≤ 12, with 240 s per orbit. File:
    `results/round46_thick_nondescending_L40_extended.json`.
    * Results: PSL(2,131) for two orbits and PSL(2,113) for two more.
    * A targeted run with q = 131 gives PSL(2,131) for (x⁹Y²X²Y²X²Y², (x²y²)²x²Y¹¹).
    * The orbit (x⁵(YX)²Yx⁴(YX)²Y, …) timed out. Its certificate x ↦ X₁₀², y ↦ Y₁₀² is *derived* from the previous
      one through the common triangle quotient Δ(3, 11, 13), as below.
    * All 6 certificates pass the GAP-free check (`certificates_ok` 6).
    * The other four orbits have no finite image within these bounds; for (x⁶YXY, …) a further 200 s run with
      q ∈ {131, 169, 239} also hit its time limit.
  * Six of the ten map onto hyperbolic triangle groups; they are presumably Brieskorn-type homology spheres
    (heuristic). Their non-triviality is also **proved** by hand through explicit triangle-group quotients. Two have
    a relator of torus-knot type:
    * (xxxxYXYXYXYXYXYXY, xxxxxyyyyyyyyyyyyyyyyy) = (x⁴(YX)⁶Y, x⁵y¹⁷);
    * (xxxxxxYXYXYXYXY, xxxxxxxYYYYYYYYYYYYYYYYY) = (x⁶(YX)⁴Y, x⁷y⁻¹⁷).

    For the first, x⁵ = y⁻¹⁷ is central. Killing it gives x⁵ = y¹⁷ = 1, and the first relator becomes
    x⁻¹(YX)⁶Y ~ (YX)⁷. So G maps onto the triangle group Δ(5, 7, 17) = ⟨a, b | a⁵ = b¹⁷ = (ab)⁷ = 1⟩. The map
    x ↦ a, y ↦ b is checked relator by relator. The second orbit reduces in the same way to (YX)⁵ with x⁷ = y¹⁷ = 1,
    again Δ(5, 7, 17). This group is a hyperbolic triangle group (1/5 + 1/7 + 1/17 < 1), hence infinite (external,
    classical).
  * A third orbit, (xxxxxxYXY, xyxYxyxYYxyxYYxyxYYxyxYYxyxYY) = (x⁶YXY, xyxY(xyxYY)⁵), works the same way after
    the substitution u = xy:
    * the first relator becomes u² = x⁷, which is central;
    * modulo it, u = u⁻¹, xyxY ≡ (ux)² and xyxYY ≡ (ux)³, so the second relator becomes (ux)¹⁷.

    So G maps onto Δ(2, 7, 17), again hyperbolic and infinite (proved by hand, modulo the classical fact).
  * A fourth, (xxxxxxYYYYYYXYYYYYY, xyyyyyyxYYYYYYYYYYY) = (x⁶Y⁶XY⁶, xy⁶xY¹¹), works with v = xy⁶:
    * the first relator becomes v² = x⁷;
    * y = (y⁶)²(y¹¹)⁻¹ = (x⁻¹v)²(vx)⁻¹ lies in ⟨x, v⟩, so v² = x⁷ is central.

    Explicitly, x ↦ a, y ↦ (a⁻¹b)³ defines a homomorphism onto Δ(2, 7, 17) = ⟨a, b | a⁷, b², (a⁻¹b)¹⁷⟩. With
    w = a⁻¹b, r₁ ↦ a⁶w⁻¹⁸a⁻¹w⁻¹⁸ = a⁶(ba)a⁻¹(ba) = a⁷ = 1 and r₂ ↦ a w¹⁸ a w⁻³³ = (aw)(aw) = b² = 1.
  * A fifth, (xxxxxxxxxYYXXYYXXYY, xxyyxxyyxxYYYYYYYYYYY) = (x⁹Y²X²Y²X²Y², (x²y²)²x²Y¹¹), works with t = x²y²:
    * the two relators give t² = y⁻²x⁹ = y¹¹x⁻², hence x¹¹ = y¹³, which is central;
    * x ↦ a⁶, y ↦ b⁷ maps onto Δ(3, 11, 13) = ⟨a, b | a¹¹, b¹³, (ab)³⟩;
    * check: r₁ ↦ a⁵⁴(b⁻¹a⁻¹)²b⁻¹ = a⁻¹(ab)⁻²b⁻¹ ~ (ab)⁻³ = 1, and r₂ ↦ (ab)²a b⁻⁷⁷ = (ab)³ = 1.

    PSL(2, 131) contains elements of orders 3, 11 and 13, and GAP finds a quotient onto it (certificate below).
  * The last, (xxxxxYXYXYxxxxYXYXY, xyxyxYYYYYxyxyxYYYYYY) = (x⁵(YX)²Yx⁴(YX)²Y, (xy)²xY⁵(xy)²xY⁶), works with
    u = xy and w = x⁵u⁻³:
    * YXYXY = u⁻³x, so r₁ ~ x⁶u⁻³x⁵u⁻³ = x·w², i.e. x = w⁻² and u³ = w⁻¹¹ (central);
    * x ↦ a, y ↦ a⁻¹b⁻¹ maps onto Δ(3, 11, 13) = ⟨a, b | a¹¹, b³, (ba)¹³⟩;
    * check: YX ↦ b and YXYXY ↦ b³a = a, so r₁ ↦ a⁵·a·a⁴·a = a¹¹ = 1; xyxyx ↦ b⁻²a = ba and Y ↦ ba, so
      r₂ ↦ (ba)¹³ = 1. A PSL(2, q) image needs elements of orders 5, 7 and 17 (for example q = 169 or 239), which lies beyond the search
    bound.
  * By Theorem M every non-descending orbit has a non-trivial group, provided the descent computation of §2.1 is
    correct (proved plus computed). The finite images certify this independently, orbit by orbit.

## 3. The genus-3 test (stable version)

### 3.1 Why rank 3

Lackenby's reformulation: the stable AC conjecture is equivalent to "any balanced presentation of the trivial group
can be converted into a thickenable presentation using stable Andrews-Curtis moves" (Round 45 §1.1).

* If a candidate (c₁, c₂) has a stabilised state (r₁, r₂, r₃), AC-reachable from (c₁, c₂, z), that is thickenable,
  then by Lackenby's Theorem 1.3 the candidate is **stably** AC-trivial.
* That would remove it as a stable counterexample only, *not* as an ordinary one.
* By Theorem M, rank 2 offers nothing beyond the (x, y) lookup. In genus ≥ 3, waves can fail (Ochiai, genus 4), so
  rank ≥ 3 is where thickenability might see further than monotone search.

### 3.2 The tester (`experiments/round46_thick_g3.cpp`)

The Round 45 method is generalised from 4 to 6 holes, with no code shared with lineage W.

* **Fixed basis.**
  * Whitehead graph on the six holes; corner "a b" gives the edge inv(a)–b.
  * Geometric ⟺ there is an admissible planar embedding (Quintanilha Proposition 2.14, external).
  * Embeddings are enumerated as skeleton + band weights + twists:
    * skeleton: a loopless plane multigraph with no empty digon face;
    * per support component, E ≤ 3V − 6 (V ≥ 3), or a single band (V = 2);
    * bands per vertex pair ≤ min(multiplicity, 4), since each further band needs a vertex inside each digon;
    * rotation systems with a genus-0 check (V − E + F = 2) and no empty digon;
    * mirror dedup.
  * A three-letter filter (the multiset of (previous, next) letters around each handle, 36 pairs) prunes twists.
  * Each candidate embedding is traced and compared with the cyclic words.
  * Planarity is a real constraint here: stage NO_SKELETON covers non-planar supports.
* **Orbit level.**
  * Greedy Whitehead minimisation over all 84 Whitehead automorphisms (A, a) of F₃, plus permutations.
  * At a minimal representative there is no cut vertex (the R45 §2.4 length formula holds in every rank).
  * If the graph is connected, the multiword is disk-busting (Stallings and Whitehead), and Zieschang's Theorem 2.31
    (genus-free) makes the fixed-basis test at one minimal representative exact for the whole orbit, in every
    semigroup realisation. The reducedness lemma (iv) is genus-free.
  * If disconnected, the verdict is labelled SEPARABLE. The fixed-basis verdict is exact for that representative
    only. A positive is still a valid thickening.
* **Modes.** `--tsv`, `--orbit-stdin`, `--selftest`, `--stab-walk`, `--forward`, `--descend`. The header of the file
  documents them.

### 3.3 Validation (computed)

* `--selftest` OK: (x, y, z) THICK; (xxYYY, xxxYYYY, z) THICK; AK(3) + z TRACE (not thickenable); C4 + z NO_TWIST;
  (xyxYY, x, z) THICK.
* **Independent brute force** (`experiments/round46_thick_g3brute.py`, Python).
  * Method: enumerate every admissible rotation system directly. The cyclic order at hole g is free; the order at G
    is the reversed η-image. Test planarity by V − E + F = 2C on the ribbon graph.
  * Fixed controls agree: geometric for xxx and (xxYYY, xxxYYYY); not geometric for AK(3), (xxYYY, y) and (xxyy, x).
  * On 1,955 multiwords (1,500 random plus 455 small forward-generated) there are **0 disagreements** (1,313
    geometric, 642 not).
* **Positive controls.** 509 curve systems generated forward (random disjoint curves with 2, 3 or 4 components, read
  off): **509/509 THICKENABLE**.
* **Separable multiwords.** The skeleton bound for two-vertex components is one band. This matters only for
  disconnected graphs. On 400 random multiwords with 2–3 support components (powers of one generator mixed with
  two-generator words), there are **0 disagreements** with the brute force (210 geometric).
* **Rank-2 cross-check.** On 4,000 random pairs (length 4–18), padded with z, there are **0 disagreements** with
  the Round 45 tester (853 positive). All 1,062 Heegaard keys of §2 are THICKENABLE.
* W's parity relaxation (Round 45's second check in rank 2) was not ported to genus 3. The brute force is the
  independent check here.

### 3.4 Stabilised walks of the candidates (computed; `--stab-walk PAIR 2 --maxstates 400000 --timelimit 240`)

* Start: (r₁, r₂, z).
* Moves: r_i ← cyc(rot(r_i)·rot(r_j)^{±1}) for all i ≠ j, which mixes z into the other relators. They are applied
  at the greedily minimised representative, with total length ≤ initial + 2.
* Breadth-first; every state is tested at orbit level.

| name | start pair | cap | states | tested | thickenable | walk |
|---|---|---|---|---|---|---|
| AK2ctrl (control) | xxYYY, xyxYXY | 14 | 27,074 | 7,000 | **33** (26 disk-busting, 7 separable) | partial (240 s) |
| C4 | xxxxyXy, xyyyxYY | 17 | 2,022 | 1,991 | 0 | partial |
| F3_R107 | xxxxyXy, xyyyyxYYY | 19 | 1,393 | 1,393 | 0 | **complete (closed)** |
| U18a | xxxyXXy, xyyyyyyxYYY | 21 | 16,271 | 8,179 | 0 | partial |
| V20a | xxxxYXXXY, xyyyxYYYYYY | 23 | 17,514 | 11,572 | 0 | partial |
| V20b | xxxxYXY, xyyyyyxYYYYYY | 23 | 21,326 | 17,515 | 0 | partial |
| V20c | xxxYXXY, xyyyyxYYYYYYY | 23 | 29,523 | 16,378 | 0 | partial |
| V22 | xxxxYXY, xyyyyyyxYYYYYYY | 25 | 65,500 | 28,506 | 0 | partial |
| E4_E562 | xxxxyXXXy, xyXYYYXYYYXyxyyy | 28 | 30,532 | 9,982 | 0 | partial |
| AK3 | xxxYYYY, xyxYXY | 16 | 2,856 | 2,182 | 0 | partial |

* No INCOMPLETE verdicts occurred (rotation budget 2·10⁷ per pattern was never exceeded).
* Separable states.
  * In the walks of C4 through E4_E562, the single NOT/SEPARABLE state is the start (r₁, r₂, z) itself. It is
    tested first and z is isolated.
  * AK(3) has 24 separable states. In each, z is isolated and (r₁, r₂) has been changed by rank-2 products within
    the slack.
  * Every rank-2 part of such a state lies in the candidate's rank-2 component, which lacks (x, y). By
    Corollary M1 it is not thickenable, consistent with the fixed-basis verdicts.
* **Positive control.** AK(2) (AC-trivial; external, classical) produces thickenable stabilised states within slack
  2. All 33 recorded positives are confirmed GEOMETRIC by the independent brute force
  (`round46_thick_g3brute.py brute`). Example: (yXXXyxxz, Y, z), length 10, disk-busting. So the pipeline detects
  stable triviality when it is there.
* **No candidate has a thickenable state in the explored part of its slack-2 stabilised walk.** For F3_R107 this is
  the entire closed slack-2 walk.

  This is a bound, not an obstruction: larger slack, other move sets (e.g. Aut(F₃) moves on z, longer conjugators)
  and more stabilisations are not covered.

### 3.5 Rank-3 (and rank-4) analogue of M (computed)

* **Random genus-3 diagrams of S³ and of other manifolds.**
  * `--forward 100000 4646 26 4`: random planar loopless rotation systems on 6 holes with 4–9 skeleton edges,
    weights ≤ 4 and random twists, traced. This gives **1,253** three-curve systems with determinant ±1 and length
    ≤ 26.
  * `--descend`: depth-first search for strictly decreasing wave-type steps over up to 64 minimal representatives.
  * Result: **1,250 DESCEND** to the basis.
  * **3 STUCK**, all with non-trivial groups: (xYXyXY, xyyyyxYXY, z), (xzxZZ, xxxxZXZ, Y) and (ZxzxZ, xzXXXzxZ, y)
    have proper subgroups of index 6–8 (GAP `LowIndexSubgroupsFpGroup(G, 8)` indices [1, 8, 7, 7], [1, 6, 5],
    [1, 6, 5]).
  * A smaller run (`--forward 300 46 18 3`): 300/300 descend.
  * So no violation of the rank-3 analogue of M was found, in a random sample (not exhaustive).
* **Ochiai's wave-free genus-4 diagram.**
  * Dual presentation (bbc, aBCdCB, bd, cDaD) with a = v₂, b = v₃, c = v₄, d = v₅; length 15.
  * `experiments/round46_thick_rankn_descent.py` (best-first, AC products with partial cancellation plus Nielsen
    transvections, cap = own length 15) reaches single letters after 11 expansions. Cyclic lengths along the path:
    15 → 14 → 12 → 11 → 9 → 9 → 8 → 8 → 6 → 5 → 4.
  * So even without waves the rank-4 analogue of M holds for this example (computed; path printed in
    `results/round46_thick_ochiai_c15.json`; not replayed by acverify).
* *Heuristic.* Thickenable presentations that need length growth to trivialise would be the only states through
  which Lackenby beats monotone search. In rank 2 there are none (Theorem M). In rank 3 and 4 none were seen.

## 4. Scope and status

* **Proved:**
  * Lemmas 1–5 and Theorem M (§1.3), modulo HOT's Main Theorem, Zieschang's Theorem 2.31 / Proposition 2.14,
    Perelman, the Whitehead length formula and half-lives-half-dies (all external);
  * Corollaries M1–M3.
* **Lean:** `ACResearch.Round46.ThickM.reach_of_wave`, `not_thick_of_closed`, `mem_of_reach`, `reach_len_le`,
  `ReachWithin.mono`, `wave_product`, `wave_product_conj`. Combinatorial skeleton only. The wave step is a
  hypothesis.
* **External, read this round:** HOT (Main Theorem, Corollary 2, definitions; verbatim in §1.1) and Ochiai 1979.
  **Recalled, not read:** Ochiai's Kobe notes (Lemma 4 of HOT cites them) and Morikawa's genus-3 example.
* **Computed:** §2 and §3.
  * §2: enumeration to L ≤ 40; finite-image certificates for 2,311 of the 2,315 non-descending orbits, with 4
    hand proofs for the rest; 2,081 AC certificates.
  * §3: tester validation, stabilised walks, rank-3/4 tests.
  * Every computation has an independent second check, except the Ochiai path (single search).
* **Conclusion for the programme.**
  * In rank 2, thickenability is now provably useless for eliminating candidates beyond the (x, y) lookup.
  * The stable question remains **open**. No candidate has a thickenable rank-3 state in the explored part of its
    slack-2 stabilised walk.
  * A stable counterexample would need *every* stabilised state to be non-thickenable. Our data is a finite
    search and proves nothing either way.
* **Not covered:**
  * genus-3 Heegaard diagrams of S³ enumerated exhaustively (only random samples);
  * stabilised walks beyond slack 2 or beyond 240 s;
  * two or more stabilisations;
  * non-orientable thickenings (irrelevant for trivial groups, R45 (ii)).

## 5. Leads for Round 47

1. **Genus-3 S³ diagrams without monotone descent.**
   * Theorem M fails to generalise only through wave-free diagrams: Ochiai (genus 4), and genus 3 if Morikawa's
     example exists (read it).
   * Enumerate genus-3 diagrams of S³ exhaustively by length with `--forward`, made systematic like §2.
   * Search for trivial-group three-curve systems that are STUCK, i.e. do not trivialise inside their own length.
   * Such a system would be AC-trivial only through length growth. It would be the first place where Lackenby's
     criterion sees further than search, and a natural seed for bidirectional search against stabilised candidate
     components.
2. **Scale the stabilised walks.**
   * Add Aut(F₃)-canonical forms and a product cache to `--stab-walk`. It currently tests about 70 states/s
     because states are not identified up to Aut(F₃).
   * Run C4, F3_R107 and V20–V22 to slack 4–6 to completion.
   * Add z-mixing Nielsen moves, z ↦ z·w.
   * The exact genus-3 test is cheap enough for 10⁶–10⁷ states.
3. **Retire the rank-2 thick filter, keep the Theorem M structure.**
   * Future component runs need only the (x, y) lookup (Corollary M1).
   * Theorem M also gives a fast exact recogniser of rank-2 S³ readings (descent by wave steps). It applies to any
     balanced pair: thickenable ⟺ the exact test, and trivial group plus thickenable ⟺ wave descent.
   * A referee-ready check of Theorem M would read Ochiai's Kobe notes, the source of Lemma 4 as used by HOT.

## 6. Reproduction

```sh
R=/home/user/ac-conjecture-proof; S=/tmp/claude-0/s/481689775154/scratchpad/thick46; B=$S/bin; mkdir -p $B $S/heeg $S/g3 $S/stab
g++ -O2 -std=c++17 -o $B/r46heeg $R/experiments/round46_thick_heeg.cpp && $B/r46heeg --selftest
g++ -O2 -std=c++17 -o $B/r46g3   $R/experiments/round46_thick_g3.cpp   && $B/r46g3 --selftest
g++ -O2 -std=c++17 -o $B/r45thick $R/experiments/round45_thick_test.cpp
# §2 enumeration (7.8 s / 63 s)
$B/r46heeg --enum 14 $S/heeg/L14; $B/r46heeg --enum 30 $S/heeg/L30; $B/r46heeg --enum 40 $S/heeg/L40
# §2.2 comparison with Round 45: canonicalise both key lists and diff
python3 -c "import json; [print(k) for k,m in json.load(open('$R/results/round45_thick_conjT.json'))['runs']['14']['thickenable_list']]" \
  | $B/r46heeg --keys | sort > $S/heeg/r45_keys14.txt
awk -F'\t' '!/^#/ {print $1}' $S/heeg/L14.orbits.tsv | $B/r46heeg --keys | sort > $S/heeg/my_keys14.txt
diff $S/heeg/r45_keys14.txt $S/heeg/my_keys14.txt && echo identical          # prints: identical (28 keys)
# §2.3 non-descending orbits: GAP certificates + GAP-free check
awk -F'\t' 'NR==1 || ($2>2 && $2<=30 && $7==0)' $S/heeg/L40.orbits.tsv > $S/heeg/nd30h.tsv
(cd $S/heeg && python3 -I -B $R/experiments/round46_thick_gapcheck.py nd30h.tsv nd30b.json 8)
python3 -I -B $R/experiments/round46_thick_homcheck.py $S/heeg/nd30b.json
awk -F'\t' 'NR==1 || ($2>30 && $7==0)' $S/heeg/L40.orbits.tsv > $S/heeg/nd40h.tsv
(cd $S/heeg && python3 -I -B $R/experiments/round46_thick_gapcheck.py nd40h.tsv nd40.json 8)          # about 9 min
python3 -I -B $R/experiments/round46_thick_homcheck.py $S/heeg/nd40.json                             # 1840 ok, 10 without certificate
python3 -I -B $R/experiments/round46_thick_gapcheck2.py $S/heeg/nd40.json $S/gap2/nd40x.json 160 12 240   # extended search, 10 orbits
# targeted: q = 131 for the Delta(3,11,13) orbit (o10.json = that single orbit with method NONE); the certificate of
# (xxxxxYXYXYxxxxYXYXY, xyxyxYYYYYxyxyxYYYYYY) is x -> X^2, y -> Y^2 from it (see section 2.3); then
python3 -I -B $R/experiments/round46_thick_gapcheck2.py $S/gap2/o10.json $S/gap2/o10y.json 0 2 150 131
python3 -I -B $R/experiments/round46_thick_homcheck.py $R/results/round46_thick_nondescending_L40_extended.json   # 6 ok, 4 hand proofs
# §2.3 AC certificates of the descents
awk -F'\t' 'NR==1 || ($2>2 && $7==1)' $S/heeg/L40.orbits.tsv > $S/heeg/d.tsv
python3 -I -B $R/experiments/round46_thick_cert.py $S/heeg/d.tsv $S/heeg/certs --verify $R/experiments/round24_coordinator_acverify.py
# §3.3 validation
python3 -I -B $R/experiments/round46_thick_g3brute.py forward 200 46 16 3 > $S/g3/fwd.txt
$B/r46g3 --tsv < $S/g3/fwd.txt | grep -c '^THICKENABLE'                                    # 200
zcat $R/results/round46_thick_g3_validation.json.gz | python3 -c "import json,sys; [print(r[0]) for r in json.load(sys.stdin)['brute_force_comparison']['rows']]" > $S/g3/cmp.txt
python3 -I -B $R/experiments/round46_thick_g3brute.py brute < $S/g3/cmp.txt > $S/g3/cmp_brute.txt
$B/r46g3 --tsv < $S/g3/cmp.txt > $S/g3/cmp_g3.txt     # compare column 1: GEOMETRIC <-> THICKENABLE (0 disagreements of 1,955)
# §3.4 stabilised walks (one per candidate, 240 s each)
$B/r46g3 --stab-walk xxxxyXy,xyyyyxYYY 2 --maxstates 400000 --timelimit 240 --out $S/stab/F3_R107.pos.txt
# §3.5 rank 3 / rank 4
$B/r46g3 --forward 100000 4646 26 4 > $S/g3/f26.txt; $B/r46g3 --descend < $S/g3/f26.txt > $S/g3/f26_desc.txt
python3 -I -B $R/experiments/round46_thick_rankn_descent.py "bbc,aBCdCB,bd,cDaD" 15 20000
# Lean
cd $R/lean && lake env lean ACResearch/Round46/ThickM.lean
```

## 7. Files of this track

* `research/round-46-thick.md` (this report).
* Experiments:
  * `experiments/round46_thick_heeg.cpp`: forward enumeration of genus-2 S³ diagrams; π-reduction and descent
    analysis; modes `--enum`, `--keys`, `--chain`, `--selftest`.
  * `experiments/round46_thick_gapcheck.py`, `experiments/round46_thick_gapcheck2.py` (extended search) and
    `experiments/round46_thick_homcheck.py`: non-triviality certificates and their GAP-free check.
  * `experiments/round46_thick_cert.py`: independent descent, AC replay and acverify.
  * `experiments/round46_thick_g3.cpp`: the genus-3 exact tester, stabilised walks, forward generator and rank-3
    descent.
  * `experiments/round46_thick_g3brute.py`: brute force and forward controls.
  * `experiments/round46_thick_rankn_descent.py`: rank-n monotone AC search.
* Results:
  * `results/round46_thick_heeg_L40.orbits.tsv.gz`;
  * `results/round46_thick_heeg_L30.summary.json` and `results/round46_thick_heeg_L40.summary.json`;
  * `results/round46_thick_nondescending_L30.json`, `results/round46_thick_nondescending_L40.json` and
    `results/round46_thick_nondescending_L40_extended.json` (the 10 hard orbits);
  * `results/round46_thick_g3_validation.json.gz`;
  * `results/round46_thick_stab_walks.txt` and `results/round46_thick_stab_AK2ctrl_positives.txt`;
  * `results/round46_thick_rank3_forward.txt.gz`;
  * `results/round46_thick_ochiai_c15.json`.
* Certificates: `certificates/round46_thick_M_descents_L40.json.gz`.
* Lean: `lean/ACResearch/Round46/ThickM.lean`.
