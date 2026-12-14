# Round 35 — `stable` track: the cover criterion, orbifold groups on candidate classes, localisation, Ver₁₂⁺

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation)
sense, and nothing eliminates a candidate.

Labels: **proved** (argument written here; "modulo external theorems" lists them), **computed** (command +
independent second check), **conjectured**, **heuristic**, **external**, **open**. Scratch directory:
`S=/tmp/claude-0/s/481689775154/scratchpad/stable35` (everything there can be regenerated, §6).

## Summary

1. **The cover criterion is a theorem (proved, modulo external theorems; §1; the equivariant loop theorem for
   an orientation-reversing involution is flagged for re-checking).** For a special polyhedron P
   with `tw(P) = k ≥ 1`, let `O(P)` be its *orbifold*: the handlebody thickening with ordinary 2-handles on the
   untwisted cells and cones on RP² ("orbifold 2-handles") on the twisted ones. Its orbifold group is
   `Γ(P)` = the presentation of P with every twisted relator squared, and the orientation double cover P̃ has
   `π₁(P̃) = ker(w: Γ(P) → ℤ/2)` (Lemma 1.1). **Theorem 1.3:** if `π₁(P̃)` is free and `H₂(P̃) = 0`, then
   `O(P) ≅ ♮^k cone(RP²) ♮ V_{1−χ(P)}`; for contractible P, `O(P)` is collapsible and `P ↗ O(P) ↘ pt`, so the
   presentation is stably AC-trivial. This settles Round 34's heuristic (`tw = 1`, P̃ simply connected; `tw = 2`,
   `π₁(P̃) ≅ ℤ`) for every `tw`. **Corollary 1.4:** a candidate is stably AC-trivial iff its 3-deformation class
   contains a P′ with `Γ(P′) ≅ (ℤ/2)^{*tw(P′)}`, w non-trivial on each factor (`tw = 0` included). A falsification test on Round 27's test
   set (768 polyhedra processed, 513 with free `π₁(P̃)`) found no contradiction (§2.4).
2. **Candidate components never meet the criterion within the caps (computed, §2.3).** Every `tw ≤ 3` member
   of the exhaustive components C4 (caps 10, 11), R107small (12), R137small (12), U18asmall (12), V20csmall (13),
   V22small (15), E562small (21), and of time-limited runs of V20asmall (15), V20bsmall (16), F8small (18),
   E562small (22) was tested — about 63,000 low-twist classes: no `tw = 1` members at all, no `tw = 2` member
   with `π₁(P̃) ≅ ℤ` (14,672 tested, all certified), and no `tw = 3` member meeting the criterion (`Γ ≇ (ℤ/2)^{*3}`; 48,330 tested,
   all certified), each failure proved by an exact homomorphism count or a GAP certificate.
   In B³'s component at cap 4, 844 of 910 classes with `tw ∈ {1, 2}` and at least 447 of 750 with `tw = 3` meet
   it. These are bounds, not invariants.
3. **Localisation (§3).** Twisted-sector sums `S_{A,G}` of a strict symmetry are 3-deformation invariants and
   equal `Z_A/|G|` on simply connected polyhedra (Prop 3.1, proved); Round 34's r5p5 solution is
   `2^{−χ}·S_{A⊠A,ℤ/2}`. The general localisation theorem holds exactly for King solutions triad-gauge
   equivalent to a dual datum; the only possible failure is a non-dual solution on an equivariantisation ring
   (conjectured absent at rank ≤ 6; open).
4. **Ver₁₂⁺ (§4).** The four open patterns stay open (gauge fixing; label-subset sub-ideals are not the unit
   ideal).

---

## 1. The orbifold of a special polyhedron and the cover criterion

### 1.1 The orbifold `O(P)` and its group `Γ(P)`

Let P be a special polyhedron with singular graph S(P), handlebody thickening H(P) and edge character
`w = w₁(H(P)) ∈ C¹(S(P);F₂)`; by Lemma 1.1 of round-34-stable a 2-cell f is twisted iff `w(∂f) = 1`.
Let `γ_f ⊂ ∂H(P)` be the attaching curve of f. Its neighbourhood in `∂H(P)` is an annulus (f untwisted) or a
Möbius band (f twisted).

*Orbifold 2-handle.* Let `ι₀(z, t) = (−z, −t)` on `D² × [−1, 1]`. The quotient
`h = (D² × [−1,1])/ι₀` is the cone on RP² (the cylinder is convex and symmetric under `−id`). Its
boundary is the disc `(D² × {±1})/ι₀` together with the Möbius band `A = (∂D² × [−1,1])/ι₀`, and it contains
the disc `c = (D² × 0)/ι₀` (the image of the core), with `∂c` = the core of A.

**Definition.** `O(P) = H(P) ∪ (ordinary 2-handles along the annuli of the untwisted γ_f) ∪ (orbifold
2-handles h_f, A_f glued to the Möbius band of each twisted γ_f)`. It is a compact 3-dimensional polyhedron,
a 3-orbifold whose singular set is the `tw` cone points `x_f` (local group ℤ/2 acting by `−id`).
Every homeomorphism of a Möbius band extends over `h = cone(RP²)` (cap it off by a disc and cone), so
`O(P)` is well defined up to homeomorphism. P sits in `O(P)` as the union of the cores.

*The double cover.* Let `P̃` be the branched orientation double cover of round-34-stable §1.4 (vertices
`(v, ε)`, gluing shifted by w), `ι` its deck involution, and `M̃(P)` the orientable 3-manifold thickening of the
untwisted special polyhedron `P̃` (round-33-stable Prop 2.1, steps 1–2). By construction `M̃(P)` is the
orientation double cover `H̃` of `H(P)` with 2-handles attached over the 2-cells of `P̃`: two handles,
swapped by ι, over each untwisted f; one handle `D² × [−1,1]` over each twisted f, on which ι acts as `ι₀`
(it rotates the double-length attaching curve by half a turn and exchanges the two sides of the
annulus, which double covers the Möbius band). So ι extends to an **orientation-reversing involution of
`M̃(P)` with exactly `tw` fixed points, all interior** (one at the centre of each twisted handle), free on
`H̃` and on `∂M̃(P)`, and

  `M̃(P)/ι = O(P)`,  `P̃/ι = P`.

For `tw ≥ 1`, `P̃` and `M̃(P)` are connected: if the double cover of S(P) along w were disconnected, w would
be a coboundary and `tw = δw = 0`.

**Definition.** `Γ(P) = ⟨ edges of S(P) modulo a spanning tree | ∂f for untwisted f, (∂f)² for twisted f ⟩`.

**Lemma 1.1 (proved).** (a) `Γ(P) = π₁^{orb}(O(P))`, and w induces a homomorphism `w: Γ(P) → ℤ/2` with
`ker w = π₁(P̃) = π₁(M̃(P))`. (b) `π₁(P) = Γ(P)/⟨⟨∂f : f twisted⟩⟩`, so for contractible P, `Γ(P)` is normally
generated by the `tw` elements `∂f` (f twisted), each of order exactly 2.

*Proof.* (a) Let `P_u = S(P) ∪ (untwisted 2-cells)`, so `π₁(P_u) = ⟨S(P) mod tree | ∂f, f untwisted⟩`, and
w is a homomorphism `π₁(P_u) → ℤ/2` because `w(∂f) = tw(f) = 0` on the untwisted cells (Lemma 1.1 of
round-34-stable). P minus one interior point of each twisted cell deformation retracts onto `P_u`; the double
cover of `P_u` along w is `P̃` minus the `tw` branch points, and `P̃` is obtained from it by attaching, for each
twisted f, one 2-cell along the (connected, since `w(∂f) = 1`) lift of `(∂f)²`. By van Kampen,
`π₁(P̃) = ker(w: π₁(P_u) → ℤ/2) / N`, where N is the normal closure, in `ker w`, of the lifts of `(∂f)²` at both
sheets. The lifts at the other sheet are the conjugates by elements outside `ker w`, so N is the normal closure
of the `(∂f)²` in `π₁(P_u)`. Hence `π₁(P̃) = ker(w: Γ(P) → ℤ/2)`, with `Γ(P) = π₁(P_u)/⟨⟨(∂f)², f twisted⟩⟩` and w
well defined on it since `w((∂f)²) = 0`. `π₁(M̃(P)) = π₁(P̃)` since `P̃` is a spine of `M̃(P)`. Finally
`Γ(P) = π₁^{orb}(O(P))`: the singular set (isolated points with link RP²) has codimension 3, so the orbifold
group is `π₁(O(P) − {x_f})`; and `h_f − x_f ≅ RP² × (0,1]` retracts onto `∂h_f = RP² = A_f ∪ disc`, so attaching it
along `A_f` adds exactly one disc along `∂A_f`, i.e. the relation `(core of A_f)² = (∂f)² = 1`, while the ordinary
handles add `∂f = 1`. Equivalently `Γ(P)` is the group of deck transformations of the universal cover of
`M̃(P)` over `O(P)`, an extension of `ℤ/2 = ⟨ι⟩` by `π₁(M̃(P))`.
(b) Adding the relators `∂f` of the twisted cells to Γ gives the presentation of P. If `∂f` were trivial in Γ,
w would vanish on it, but `w(∂f) = 1`; and `(∂f)² = 1` in Γ. ∎

So `Γ(P)` is the presentation of P with the twisted relators squared; it is a T-invariant (T happens in a
ball inside an untwisted region; round-34-stable Prop 1.3) but N and L̃ change it.

### 1.2 Collapses

**Lemma 1.2 (proved).** (a) `O(P) ↘ P`. (b) `cone(RP²)` collapses onto any disc in its boundary and onto
any point of its boundary. (c) Any boundary connected sum `♮^k cone(RP²)` (k ≥ 1 copies, joined by 1-handles
along discs in the boundary, along a tree) is collapsible.

*Proof.* (a) Each handle is the mapping cylinder of the projection of its free boundary onto its core, and
this is compatible with the gluings: vertex balls `B_v = cone(∂B_v) ↘ cone(K₄)` relative to the 1-handle
discs; 1-handles `D² × I ↘ Y × I` relative to their ends; ordinary 2-handles
`D² × [−1,1] ↘ D² × 0 ∪ ∂D² × [−1,1]` (collapse from the free faces `D² × {±1}`); for an orbifold handle,
`h = D² × [0,1]/((z,0) ∼ (−z,0))`, the collapse `D² × [0,1] ↘ D² × 0 ∪ ∂D² × [0,1]` from the free face
`D² × 1` never touches `D² × 0`, so it descends to `h ↘ c ∪ A`. (Triangulate so that no simplex meets both
`(z,0)` and `(−z,0)`; then the quotient is a simplicial complex and elementary collapses descend.) Equivalently,
`O(P)` is the mapping cylinder of the map `∂O(P) → P` (two-to-one over the interior of every 2-cell, branched
like `z ↦ z²` at the cone points), and a simplicial mapping cylinder collapses onto its range.
(b) For a cone `aK` and any subcomplex L ⊂ K, `aK ↘ aL` (remove the pairs `(aσ, σ)`, σ ∉ L, in order of
decreasing dimension of σ). With `L = D` a disc in RP²: `cone(RP²) ↘ cone(D) = B³ ↘ D` (a 3-ball collapses
onto a disc in its boundary). With L a vertex: `cone(RP²) ↘` an arc `↘` the vertex.
(c) Induction on k: a leaf summand C attached by a 1-handle `D² × I` along `D' ⊂ ∂C` and `D ⊂ ∂O'`
collapses by (b): `C ↘ D'`, then `D² × I ↘ D² × 0 = D`. So `O ↘ O'`; and `cone(RP²)` is collapsible. ∎

### 1.3 The cover criterion

**Theorem 1.3 (proved, modulo external theorems listed below).** Let P be a special polyhedron with
`tw(P) = k ≥ 1`. If `π₁(P̃)` is free and `H₂(P̃) = 0`, then `O(P)` is a boundary connected sum of k copies of
`cone(RP²)` and a (possibly non-orientable) handlebody of genus `m = 1 − χ(P)`; hence `O(P)` collapses onto a
wedge of m circles, `π₁(P)` is free of rank m, and P 3-deforms to `∨^m S¹`. If P is contractible (m = 0),
`O(P) ≅ ♮^k cone(RP²)` is collapsible and P 3-deforms to a point (`P ↗ O(P) ↘ pt`, all cells of dimension
≤ 3). In particular, if P is in the 3-deformation class of the presentation complex of a balanced
presentation of the trivial group, that presentation is stably AC-trivial.

(A first draft stated "P contractible" without the hypothesis χ(P) = 1; the falsification test of §2.4
found three FREE polyhedra with `π₁(P) ≅ ℤ`, exactly as the general form predicts.)

Special cases: `k = 1` and `P̃` simply connected; `k = 2` and `π₁(P̃) ≅ ℤ` (the two cases of the Round 34
heuristic). The rank is forced: `χ(P̃) = 2χ(P) − k`, so for contractible P, `π₁(P̃)` free means free of rank
`k − 1`.

Equivalent algebraic form (by Lemma 1.1 and Kurosh): **`Γ(P) ≅ (ℤ/2)^{*k}`** with w non-trivial on each
factor, i.e. the presentation of P with its twisted relators squared presents a free product of k
copies of ℤ/2. (The kernel of `(ℤ/2)^{*k} → ℤ/2`, each generator ↦ 1, is free of rank k − 1; conversely the
proof shows `Γ = π₁^{orb}(♮^k cone RP²) = (ℤ/2)^{*k}`.)

*Proof.* **Step 1: `M̃ = M̃(P)` is a handlebody of genus `k − 1`.** `M̃` is a compact orientable 3-manifold with
spine `P̃`, so `π₁(M̃)` is free and `H₂(M̃) = H₂(P̃) = 0`. By the Kneser–Milnor decomposition and the Poincaré
conjecture [external: Perelman], each prime summand with free fundamental group is a handlebody, `S¹ × S²`,
or a punctured 3-sphere [external: Hempel, *3-Manifolds*, Thm 5.2: a compact orientable irreducible
3-manifold with non-empty boundary and free π₁ is a handlebody]. An `S¹ × S²` summand, an extra boundary sphere,
or a connected sum of two summands with non-empty boundary each contributes a non-zero class to `H₂`
(Mayer–Vietoris along the separating sphere). So `M̃` is a single handlebody, of genus
`g = 1 − χ(P̃) = 1 − 2χ(P) + k` (`= k − 1` for contractible P).

**Step 2: equivariant cutting.** We work in the smooth category: `H̃` and the handles carry smooth structures
for which ι is smooth (ι is a deck transformation on `H̃` and linear on each twisted handle); an equivariant
triangulation [external: Illman] returns to PL at the end. Let `(M, ι)` be a handlebody of genus g with an
orientation-reversing involution whose fixed points are isolated and interior, say `k` of them.

*Claim:* `M/ι` is obtained from k copies of `cone(RP²)` and some handlebodies (pieces swapped by ι) by
attaching 1-handles along discs in the boundary, and with `m` = (first Betti number of the resulting graph of
pieces) + (sum of the genera of the handlebody pieces) one has `g = k − 1 + 2m`.

Induction on g. If `g = 0`, M = B³ (or two balls swapped by ι, quotient B³). By Smith theory `Fix(ι)` is
F₂-acyclic, so it is one point, and ι is conjugate to `−id` [external: Livesay, *Involutions with two fixed
points on the three-sphere*, Ann. of Math. 78 (1963), applied to the cone extension of ι to S³ = B³ ∪
cone(S²) (the free involution of ∂B³ is conjugate to the antipodal map by Kerékjártó), together with the
uniqueness of equivariant regular neighbourhoods; for smooth involutions also by the classification of finite
group actions on S³ via equivariant Ricci flow, Dinkelbach–Leeb, Geom. Topol. 13 (2009)]. So
`M/ι = cone(RP²)`. If `g ≥ 1`, ∂M is compressible, and by the **equivariant loop theorem** [external:
Meeks–Yau, *The equivariant Dehn's lemma and loop theorem*, Comment. Math. Helv. 56 (1981)] there is a
compressing disc D with `ιD = D` or `ιD ∩ D = ∅`. (Meeks–Yau work with least-area discs for a G-invariant
metric; the argument does not use that G preserves orientation. This is the one external input of Step 2
that should be re-checked for orientation-reversing ι; the conclusion of the Claim is also a special case of
the classification of orientation-reversing involutions of handlebodies [external: Kalliongis–McCullough,
*Orientation-reversing involutions on handlebodies*, Trans. AMS 348 (1996)].)

- `ιD = D`. `ι|D` is an involution of the disc whose fixed set is finite; it is not the identity, not a
  reflection (fixed arc), and has a fixed point (Brouwer), so it is a rotation by π with one fixed point
  (Kerékjártó). ι reverses the orientation of M and preserves that of D, so it exchanges the two sides of D.
  Take an invariant product neighbourhood `N(D) = D × [−1,1]`, `ι(z,t) = (ρ(z), −t)`. Then
  `N(D)/ι ≅ cone(RP²)` and it meets the rest, `M' = M \ int N(D)`, along the single disc `(D × {±1})/ι`. So
  `M/ι = M'/ι ♮ cone(RP²)`; M' has `k − 1` fixed points and genus `g − 1` (D non-separating) or is two handlebodies
  swapped by ι (D separating; then `k = 1` and `M/ι = M₁ ♮ cone(RP²)` with M₁ a handlebody of genus `g/2`).
- `ιD ∩ D = ∅`. `N(D) ∪ N(ιD)` is a pair of product neighbourhoods swapped by ι, `M' = M \ int(N(D) ∪ N(ιD))`
  keeps all k fixed points, and `M/ι` is `M'/ι` with one 1-handle `N(D)` attached along two discs.

Every piece of M' is a handlebody of smaller genus, invariant (induction) or swapped with another piece
(quotient: one handlebody). The count: Riemann–Hurwitz for isolated branch points gives
`χ(M) = 2χ(M/ι) − k`; with `χ(cone RP²) = 1`, `χ(handlebody of genus h) = 1 − h` and −1 per 1-handle,
`1 − g = 2(k + Σ(1 − h_j) − #handles) − k`, i.e. `g = k − 1 + 2(b₁(graph) + Σ h_j)`. ∎(claim)

**Step 3.** By Steps 1 and 2, `1 − 2χ(P) + k = k − 1 + 2m`, so `m = 1 − χ(P)`. If P is contractible, m = 0:
the graph of pieces is a tree and every swapped piece is a ball, hence `O(P) = M̃/ι ≅ ♮^k cone(RP²)` (balls are
neutral for ♮), which is collapsible (Lemma 1.2c), and `O(P) ↘ P` (Lemma 1.2a). So `P ↗ O(P) ↘ pt` is a
3-deformation. In general the leaf summands `cone(RP²)` and the tree 1-handles collapse away as in Lemma 1.2c,
the handlebody pieces collapse onto graphs, and what remains is a graph with first Betti number m; so
`P ↗ O(P) ↘ ∨^m S¹`. (A 1-handle whose feet lie on one piece may be attached non-orientably — e.g. a free
orientation-reversing involution of a solid torus has a solid Klein bottle as quotient — which changes neither
the count nor the collapse.) The last sentence of the theorem is Wright's theorem as used throughout the
stable route (round-33-stable Prop 2.1). ∎

**Corollary 1.4 (proved, same external theorems).** A contractible special polyhedron P is 3-deformation
equivalent to a point iff its 3-deformation class contains a special polyhedron P′ with either `tw(P′) = 0`,
or `tw(P′) ≥ 1` and `π₁(P̃′)` free with `H₂(P̃′) = 0`; equivalently `Γ(P′) ≅ (ℤ/2)^{*tw(P′)}` with w
non-trivial on every free factor. (⇒: Round 33's Prop 2.1 gives an untwisted P′. ⇐: an untwisted contractible
P′ is a special spine of a homotopy ball, i.e. of B³; otherwise Theorem 1.3.)

So the elimination target of the stable descent is enlarged from "untwisted" to "free orbifold group".
In the B³ component at cap 4 (§2) every one of the 254 classes with `tw = 1` has `P̃` simply connected, and
590 of the 656 classes with `tw = 2` have `π₁(P̃) ≅ ℤ`: the new target is much larger than `tw = 0` there.

*Remarks.* (i) `tw ≤ 2` was the Round 34 heuristic; the theorem removes the restriction on `tw` and on the
involution (Step 2 shows that a handlebody cover forces the standard involution). (ii) The hypothesis is not a
3-deformation invariant: the B³ component contains `tw = 2` classes with `π₁(P̃) ≇ ℤ` (66 at cap 4, §2).
(iii) For contractible P, `H₂(P̃) = 0` was observed in all 45,108 classes of Round 34; it is part of the
hypothesis here. For contractible P and free `π₁(P̃)` of rank r one has `b₂(P̃) = r − k + 1`, so a FREE verdict
of rank exactly `k − 1` (as in every FREE verdict of §2.2) includes `H₂(P̃) = 0`; the test of §2.4 filters
`H₂(P̃) = 0` by Smith normal form.

## 2. Orbifold groups on the low-twist members of candidate classes (computed)

### 2.1 Tools and the tests used

- `experiments/round35_stable_mm.cpp`: Round 33's engine (moves and canonical form unchanged) with
  `--dumptw T --dumpfile F`, which streams every class with `tw ≤ T` as it is found. Its exhaustive counts equal
  Round 33/34's (B³ cap 4: 2,207; C4 cap 10: 16,422; C4 cap 11: 1,801,776 with the identical (V, tw) histogram;
  R107small cap 12: 26,479; U18asmall cap 12: 80,492).
- `experiments/round35_stable_cover.py`: from the slot encoding, the presentation of `Γ(P)` (twisted
  relators squared), the character w on its generators (checked: `w(∂f) = tw(f)` for every cell), `H₁(Γ)`, the
  cover `P̃`, `H_*(P̃)`, cyclic covers, and a GAP record with **two** presentations of `π₁(P̃)`: the kernel of w in
  Γ (Reidemeister–Schreier in GAP) and the direct presentation of the cover.
- `experiments/round35_stable_cover.g`: checks that the two presentations have the same abelian invariants,
  then decides **FREE** (Tietze simplification to `tw − 1` generators and no relator — a proof) or **NOTFREE**
  (torsion, or a subgroup of index ≤ 4 whose abelianisation has the wrong rank or torsion, or a number of
  epimorphisms onto A₅, PSL(2,7), … different from that of a free group of rank `tw − 1` — each a proof).
- `experiments/round35_stable_homcount.cpp` (independent: own decoder, own face tracing, no GAP): the exact
  number `|Hom(Γ(P), G)|` for G = S₃, D₅, D₇, A₄, S₄, A₅, PSL(2,7), by backtracking over edge labels with the
  tree gauge-fixed, and the number of epimorphisms. Sanity: with every cell treated as untwisted (the presentation of P)
  the count is 1 on every class where it was computed (`--plain 1`: B³ cap 4, C4 cap 10, R107 cap 12, V20a
  samples), as it must be for π₁(P) = 1; the cascade runs use `--plain 0` for speed.

**Certificates (proved).** For contractible P, `H₁(Γ)` is an elementary abelian 2-group (Lemma 1.1b). If
`π₁(P̃) ≅ ℤ`, Γ is an extension of ℤ/2 by ℤ containing an involution with finite abelianisation, hence
`Γ ≅ D_∞ = ℤ/2 ∗ ℤ/2`, and `|Hom(Γ, G)| = (1 + i(G))²` (i = number of involutions): 36 for D₅, 64 for D₇,
100 for S₄, 256 for A₅. So **any other count proves `π₁(P̃) ≇ ℤ`** with no external input; an epimorphism
`Γ → A₅` or `Γ → S₄` proves it directly as well (the image of `ker w` has index ≤ 2, so it is non-cyclic). For
`tw = 3`, a count different from `(1 + i(G))³` proves `Γ ≇ (ℤ/2)^{*3}`, hence (Theorem 1.3: its hypothesis
implies `Γ = π₁^{orb}(♮³ cone RP²) = (ℤ/2)^{*3}`) P fails the hypothesis "`π₁(P̃)` free and `H₂(P̃) = 0`"; the GAP
low-index certificates prove non-freeness of `π₁(P̃)` directly. (For contractible P, `π₁(P̃)` free of rank r
forces `b₂(P̃) = r − tw + 1`, so a free `π₁(P̃)` with `H₂(P̃) ≠ 0` would need `rank H₁(P̃) > tw − 1`; this never
occurs in Round 34's 45,108 classes.)

### 2.2 Calibration: the B³ component (cap 4, exhaustive, 2,207 classes)

| tw | classes | GAP | C++ counts |
|---|---|---|---|
| 0 | 50 | (untwisted) | |
| 1 | 254 | **FREE (P̃ simply connected) in all 254** | `|Hom(Γ, A₅)|` = 16 = 1 + 15 in all 254 (Γ = ℤ/2) |
| 2 | 656 | **FREE (π₁(P̃) ≅ ℤ) in 590**; NOTFREE in 66 (A₅ quotients 5; index-2/3/4 subgroups with torsion or the wrong rank) | `|Hom(Γ, A₅)|` = 256 in 592 (the 590 FREE and 2 NOTFREE with ℤ/7 × ℤ/7 in the abelianisation of an index-2 subgroup); 616, 1456, 1696 (with epimorphisms) in 64 |
| 3 | 750 | **FREE (π₁(P̃) free of rank 2) in 447** of the 466 S₄-survivors; UNDECIDED 19 | D₅: 216 (the free value) in 720, 236/256 in 30; S₄ on the 720: 1000 (the free value) in 466, other counts in 254 |

No inconsistency between the two programs (`round35_stable_join.py`: 254 + 656 classes). So in the B³ class the cover criterion
is met by 844 classes with `tw ≤ 2` and at least 447 with `tw = 3` at cap 4, against 50 untwisted ones.

### 2.3 Candidate components

All runs: moves T, T⁻¹, N, N⁻¹ under a vertex cap, from Round 33's reduced spines
(`results/round33_stable_spines_small.json`), with `round35_stable_mm --dumptw 3`; every class with `tw ≤ 3`
was tested. "Certified" = a proof that the member fails the cover criterion: for `tw = 2`, `π₁(P̃) ≇ ℤ`; for
`tw = 3`, `Γ ≇ (ℤ/2)^{*3}`, so P fails the hypothesis of Theorem 1.3 (§2.1). Cascade: `|Hom(Γ, D₅)|` (36 resp. 216 for the free
orbifold group), then S₄ (100 resp. 1000), then A₅ (256) or GAP on the few survivors.

| component (cap) | classes (status) | least tw | tw = 1 | tw = 2: certified / classes | tw = 3: certified / classes |
|---|---|---|---|---|---|
| B³ (4), calibration | 2,207 (exhausted) | 0 | 254, all FREE | 66 / 656 (590 FREE) | 284 / 750 (447 FREE, 19 undecided) |
| C4 (10) | 16,422 (exhausted) | 2 | 0 | **168 / 168** (A₅: 2056×116, 1576×43, 1336×9; GAP 168 NOTFREE) | **564 / 564** (D₅ 236: 480; S₄ 2104/2680: 81; GAP: 3) |
| C4 (11) | 1,801,776 (exhausted) | 2 | 0 | **8,268 / 8,268** (D₅ 76: 3,837; S₄ 172/292/364: 4,431) | **41,356 / 41,356** (D₅ 236/336/356/456: 18,181; S₄: 22,842; on the last 333: A₅ count ≠ 4096 or GAP NOTFREE) |
| R107small (12) | 26,479 (exhausted) | 2 | 0 | **941 / 941** (A₅ 1816 in all; GAP NOTFREE on the 607 it finished) | **54 / 54** (D₅: 15; S₄: 21; GAP: 18) |
| R137small (12) | 5,120,029 (exhausted; = Round 34) | 2 | 0 | **2,883 / 2,883** (D₅ 76: 167; S₄ 484: 1,211; A₅ 736/976/1216/1696: 1,503; GAP, index-2 subgroup with abelianisation [0,13,13]: 2) | **4,681 / 4,681** (D₅ 236/256/456/476: 1,171; S₄: 3,510) |
| U18asmall (12) | 80,492 (exhausted) | 3 | 0 | 0 | **3 / 3** (S₄ 1720; GAP agrees) |
| V20csmall (13) | 489,725 (exhausted) | 3 | 0 | 0 | **148 / 148** (D₅ 236×15, 336×133) |
| V22small (15) | 115,846 (exhausted) | 3 | 0 | 0 | **210 / 210** (S₄ 1720) |
| V20asmall (15, 240 s) | 1,066,339 (time limit) | 2 | 0 | **2,337 / 2,337** (D₅ 36 and S₄ 100 in all; A₅ 496: 2,296; GAP, index-2 subgroup with abelianisation [0,11,11]: 41) | 0 in the run |
| V20bsmall (16, 240 s) | 905,559 (time limit) | 2 | 0 | **243 / 243** (D₅ 76) | **421 / 421** (D₅: 9; S₄ 2584: 409; GAP low index: 3) |
| F8small (18, 240 s) | 970,702 (time limit) | 3 | 0 | 0 | **1,457 / 1,457** (D₅ 336: 1,427; S₄ 2200: 30) |
| E562small (21) | 4,596 (exhausted) | 7 | 0 | 0 | 0 |
| E562small (22, 400 s) | 1,609,631 (time limit) | 4 | 0 | 0 | 0 (`tw = 4`: 115, all certified by D₅ count 1436 ≠ 6⁴) |

**Result (computed).** In no candidate component reached is there a member with `tw = 1`, a member with
`tw = 2` and `π₁(P̃) ≅ ℤ`, or a member with `tw = 3` meeting the criterion (all 63,002 low-twist members certified). In the B³ component at
cap 4, 844 of the 910 classes with `tw ∈ {1, 2}` and 447 of the 750 with `tw = 3` satisfy the criterion. Every "certified" entry is a proof (an
exact count different from the free value, or a GAP low-index/quotient certificate); none of this is a
3-deformation invariant, and the caps are computed bounds.

*Independent checks.* The counts come from `round35_stable_homcount.cpp` (own decoder and face tracing);
the GAP verdicts from `round35_stable_cover.py` + `round35_stable_cover.g` (Python decoder of Round 34,
Reidemeister–Schreier and the direct cover presentation, which are compared). `round35_stable_join.py`
compares the two on every class where both ran (B³ cap 4: 910 classes; C4 cap 10: 168; R107 cap 12: 607): 0
inconsistencies (a FREE verdict always has the free count; a count different from the free value is always
NOTFREE in GAP). Spot checks of the new components: GAP's `GQuotients(Γ, A₅)` (on a Tietze-simplified
presentation) gives 2 classes up to `Aut(A₅)`, i.e. 240 epimorphisms, on three V20a classes (C++: 240), and
4, 6, 8, 12 classes (480, 720, 960, 1440 epimorphisms) on one R137 class of each A₅ count 736, 976, 1216, 1696
(C++: the same).

*T-classes.* `Γ(P)`, `|Hom(Γ, G)|` and the GAP verdict are constant on T-classes (T preserves `O(P)`),
verified with `round35_stable_tclasses.py` on C4 cap 10 (`tw = 2`: the 168 classes fall into 68 T-classes at
T-cap 10 and 14 at T-cap 12; 0 violations). So the C4 data at `tw = 2` concern at most 14 orbifolds `O(P)`.

### 2.4 Falsification test of Theorem 1.3 on non-contractible polyhedra (computed)

Theorem 1.3 in its general form predicts: if `tw ≥ 1`, `π₁(P̃)` is free and `H₂(P̃) = 0`, then `H₂(P) = 0`,
`H₁(P)` is torsion-free and `π₁(P)` is free of rank `b₁(P)`. Round 27's test set (5,288 special polyhedra:
Round 25's enumerations, King's small and torsion polyhedra, lens-space spines, FQW surfaces) gives 4,942
polyhedra with `tw ≥ 1` and `H₂(P̃) = 0` (257 have `tw = 0`, 89 have `H₂(P̃) ≠ 0`). GAP
(`round35_stable_cover.g`, records from `round35_stable_thmcheck.py`) processed the first 768 records (in test-set order; the rest were not reached in the time available):
513 FREE (`(tw, b₁(P))` = (1,0): 142, (1,1): 3, (2,0): 228, (3,0): 123, (4,0): 17), 246 NOTFREE, 6 UNDECIDED,
3 TIMEOUT. Every FREE polyhedron
has `H₂(P) = 0` and torsion-free `H₁(P)` (**0 contradictions**), and for every FREE polyhedron GAP's Tietze
simplification of the presentation of P (relators unsquared) ends at a free group of rank exactly `b₁(P)`
(513 of 513). The FREE polyhedra with `b₁(P) = 1` (three, with `tw = 1`) are the cases with
`O(P) ≅ cone(RP²) ♮ (S¹ × D²)`; they are what showed that the first draft's conclusion "P contractible" needs
`χ(P) = 1`.

## 3. Equivariantisation: twisted sectors and the exact localisation hypothesis

### 3.1 Twisted-sector sums are blind (proved)

Let A be a King solution over a field k (labels L, admissible triads, face weights w, twist factors t on twisted
cells, vertex weights V; King's equations U, T1, L̃, T), and let a finite group G act on L by permutations that
preserve the admissible triads and w, t, V (a *strict symmetry* of A). On a special polyhedron X a *G-connection*
is `α: oriented edges of S(X) → G` with `α(ē) = α(e)⁻¹`; it is *flat* if its holonomy around every 2-cell
(twisted or not) is 1. An *α-twisted labelling* gives every corner κ (a 2-cell at a vertex) a label `c(κ)` such
that crossing an edge e from κ to the next corner κ′ of the same 2-cell gives `c(κ′) = α(e)·c(κ)`. Put

`Z_A(X; α) = Σ_{α-twisted c} Π_f w(c_f) t(c_f)^{[f twisted]} Π_v V(c|_v)`  and
`S_{A,G}(X) = |G|^{−V(X)} Σ_{α flat} Z_A(X; α)`.

(The factors are well defined because w, t, V are G-invariant; flatness makes the label of a 2-cell
consistent around its boundary.)

**Proposition 3.1 (proved).** (a) `Z_A(X; α)` depends only on the gauge class of α. (b) `S_{A,G}` is invariant
under T^{±1}, N^{±1}, L̃^{±1}. (c) If `π₁(X) = 1` then `S_{A,G}(X) = Z_A(X)/|G|`. (d) For the swap action of ℤ/2 on
`A ⊠ A`, `Z_{A⊠A}(X; α) = Z_A(X̃_α)` (the double cover), so `S_{A⊠A,ℤ/2}(X) = ½ Σ_{a ∈ H¹(X;F₂)} Z_A(X̃_a)` is
the cover sum of round-34-stable Prop 2.3, and Round 34's Theorem 2.1 reads `Z_new(X) = 2^{−χ(X)}·S_{A⊠A,ℤ/2}(X)`:
Round 33's r5p5 solution *is* a twisted-sector sum (the factor `2^{−χ}` is a product of local weights).

*Proof.* (a) A gauge `γ: vertices → G` maps α to `α^γ(e) = γ(v)α(e)γ(v′)⁻¹` and c to `γ(v)·c`, a bijection of
twisted labellings preserving every weight. (b) Each move replaces a region R (a regular neighbourhood of one
to three vertices together with the edges between them; a cone over a graph, so contractible) by R′ with the
same frontier. Fix α outside R. The flat extensions of α over the interior edges of R form a torsor under the
gauge group `G^{V_R}` of the interior vertices (R is contractible), and one of them, after a gauge
supported on R ∪ frontier, is trivial inside R. On a region with trivial connection the twisted labellings are
ordinary labellings with the given boundary labels, so the local identity is King's equation for A, which
holds. Summing over the `|G|^{V_R}` extensions on each side and dividing by `|G|^{V}` gives equality. (c) Every flat
connection is gauge-trivial; the gauge orbit of the trivial connection has `|G|^{V}/|G|` elements (the
stabiliser is the constant gauges), so `S = |G|^{−1} Z_A(X)`. (d) An α-twisted labelling of `X` by `A ⊠ A` is
the same as a labelling of `X̃_α` by A: the two A-coordinates are the labels of the two sheets, and α
records which sheet is which. Each class `a ∈ H¹(X;F₂)` contains `2^{V}/2` cocycles (connected X), whence the
factor ½. ∎

So every state sum that *localises* to a twisted-sector sum of a blind solution is blind on contractible
polyhedra (it is `Z_A(X)/|G|` there).

### 3.2 The exact hypothesis for the general localisation theorem

The statement "the King state sum of any equivariantisation `C^G` is a twisted-sector sum" splits into two
parts.

1. **Existence of the dual datum (expected true; proved for the Fibonacci permutation orbifold).** For abelian
   G, insert `[α(∂f) = 1] = |G|^{−1} Σ_{χ_f ∈ Ĝ} χ_f(α(∂f))` and sum out α edge by edge: the result is a
   face-labelled local state sum whose labels are pairs (G-orbit of A-labels, character data), i.e. the
   simple objects of `A^G`. It is in King form (weights at vertices only) once the edge factors
   `Σ_{g: g·(c₁,c₂,c₃) = (c₁′,c₂′,c₃′)} Π χ_f(g)^{±1}` split into node factors. Round 34 §2.2 Steps 3–4 do this
   splitting for the swap on Fib ⊠ Fib (reference sides and the sign rule `Σ μ_e ≡ tw(f) + Σ μ_κ`). In general the
   splitting needs a choice of reference corner per orbit and per node; I have not written it out for all G.
2. **Uniqueness (the exact hypothesis; can fail).** A King solution B on the fusion ring `R(A^G)` with the
   matching twist need not be triad-gauge equivalent to the dual datum: King's equations on a ring can have
   several solutions (Galois conjugates, unrelated categorifications, solutions with no categorical meaning in
   characteristic p). Localisation holds for B **iff** B is triad-gauge equivalent to the dual datum of some
   (A, G). For Round 33's r5p5 chart this was verified exactly: all 64 points are gauge transforms of `V_orb`
   (round-34-stable Step 6). For a ring that is an equivariantisation ring but carries a second,
   non-equivalent solution, nothing above applies, and such a B would have to be treated as a new solution
   (evaluated on the spines). **Conjectured:** for the rings reached by the census (rank ≤ 6) every solution on an
   equivariantisation ring is of dual type; **open** in general.

So the precise form of Q3 that is proved is: *every King solution that is triad-gauge equivalent to a
twisted-sector datum is blind on contractible polyhedra whenever its parent is*; the failure mode is a
non-dual solution on an equivariantisation ring, which is exactly what the chart pipeline would detect as a
new zero-dimensional component.


## 4. New state sums: the open Ver₁₂⁺ patterns (open)

Round 34 left four twist patterns of the rank-6 ring `ring6b` (Ver₁₂⁺, p = 3, dimensions (1,2,2,1,1,1)) open:
`(+,+,+,−,+)`, `(+,+,+,−,−)`, `(−,+,−,−,+)`, `(−,+,−,−,−)` (Singular std did not finish). Two attempts this
round, on `(+,+,+,−,+)`:

1. *Gauge fixing.* Fixing `V000333 = V000444 = V000555 = 1` and `V000222 = V000111` (the free triad gauges on
   the invertible labels and the 2-dimensional pair) did not bring std to its first stage within 420 s.
2. *Label-subset sub-ideals* (`experiments/round35_stable_subchart.py`). For a label set Λ, the generators of
   the chart ideal I whose variables involve only labels in Λ generate `I_Λ ⊂ I`; if `I_Λ = ⟨1⟩`, the pattern has
   no solution. Results: Λ = {0,3,4,5} (the pointed part): dimension 0, vdim 24; {0,1,2,5}: dimension 0, vdim 288;
   {0,1,3,5}: dimension 1; {0,1,3,4}: dimension 3; {0,2,3,4}: dimension 4; {0,1,2,4}, {0,1,2,3}: no answer in
   60 s. **No sub-ideal is the unit ideal**, so these sub-systems give no obstruction; the four patterns remain
   open (no new solution, no exclusion). Rank 7, the other p = 3 charts and non-commutative or multiplicity-two
   data were not reached this round.

## 5. Answers to the decisive questions

| # | question | answer | label |
|---|---|---|---|
| 1 | covers on candidate classes | No candidate component (C4, R107, R137, U18a, V20a/b/c, V22, F8, E562; caps of §2.3) contains a `tw = 1` member or a `tw = 2` member with `π₁(P̃) ≅ ℤ`; no `tw = 3` member meets the criterion (every one of the 14,672 `tw = 2` and 48,330 `tw = 3` members is certified). B³'s component meets the criterion in 844 of 910 low-twist classes at cap 4. | computed (bounds) |
| 2 | the cover heuristic | **Proved** (Theorem 1.3, modulo Perelman, Hempel 5.2, Meeks–Yau, Livesay/Dinkelbach–Leeb, Illman, Wright), for every `tw`, in the form: `π₁(P̃)` free and `H₂(P̃) = 0` ⇒ `O(P) ≅ ♮^{tw} cone(RP²) ♮ V_{1−χ(P)}`; for contractible P, stable triviality. Corollary 1.4: P is stably trivial iff its class contains `P′` with `Γ(P′) ≅ (ℤ/2)^{*tw(P′)}`. Falsification test (768 of 4,942 test-set polyhedra processed, 513 FREE): 0 contradictions. Caveat: Meeks–Yau for orientation-reversing ι should be re-checked (cross-reference: Kalliongis–McCullough). A cover-built 3-deformation invariant was **not** found: the hypothesis is not invariant (B³ has 66 non-free `tw = 2` members at cap 4); `Γ(P)` is a T-invariant only. | proved / computed / open |
| 3 | localisation for equivariantisations | Twisted-sector sums `S_{A,G}` are 3-deformation invariants equal to `Z_A/|G|` on simply connected polyhedra (Prop 3.1); Round 34's `Z_new = 2^{−χ}·S_{A⊠A,ℤ/2}`. The general statement holds exactly for King solutions triad-gauge equivalent to the dual datum of some (A, G); it can fail only for a non-dual solution on an equivariantisation ring. | proved / conjectured / open |
| 4 | new state sums | The four Ver₁₂⁺ patterns remain open (gauge fixing and sub-ideals give no answer); rank 7 not reached. | open |

## 6. Reproduction

`S=/tmp/claude-0/s/481689775154/scratchpad/stable35`, from the repository root; heavy jobs as
`nice -n 10 bash -c 'ulimit -v 3000000; ...'`.

```
g++ -O2 -march=native -std=c++17 -I experiments -o $S/mm35 experiments/round35_stable_mm.cpp
g++ -O2 -march=native -std=c++17 -o $S/homcount experiments/round35_stable_homcount.cpp
python3 -B experiments/round33_stable_export.py spines $S/spines.txt        # C4
python3 -B experiments/round33_stable_export.py spines $S/small.txt --inp results/round33_stable_spines_small.json
# b3.txt (Bing, Abalone) as in round-34-stable §6; e562.txt: write_poly of the last polyhedron of
#   certificates/round34_e562_stable_path.txt (V = 20, tw = 8), name E562small
cd $S
./mm35 search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 3 --dumpfile b3cap4.lt
./mm35 search spines.txt C4 10 T,Tinv,N,Ninv --dumptw 3 --dumpfile c4cap10.lt          # also cap 11 (287 s)
./mm35 search small.txt R107small 12 T,Tinv,N,Ninv --dumptw 3 --dumpfile r107cap12.lt  # likewise R137small 12,
#   U18asmall 12, V20csmall 13, V22small 15; V20asmall 15, V20bsmall 16, F8small 18 and e562.txt E562small 21
#   with --timelimit 240 (partial)
# GAP route (FREE / NOTFREE certificates):
python3 -B EXP/round35_stable_cover.py c4cap10.lt --tw 2 --n "" --gap c4cap10_tw2.g
echo 'OUTNAME:="c4cap10_tw2.res";; Read("c4cap10_tw2.g");; Read("EXP/round35_stable_cover.g");;' | gap -q -o 2g
# counting route (independent):
./homcount A5 c4cap10.lt --tw 2 --plain 1 > c4cap10_A5.hc 2> c4cap10_A5.hist
./homcount D5 c4cap11.lt --tw 3 --plain 0 > c4tw3_D5.hc 2> c4tw3_D5.hist
python3 -B EXP/round35_stable_filter.py c4cap11.lt c4tw3_D5.hc 216 c4tw3_D5surv.lt --tw 3
./homcount S4 c4tw3_D5surv.lt --tw 3 --plain 0 > c4tw3_S4.hc 2> c4tw3_S4.hist          # then GAP on survivors
python3 -B EXP/round35_stable_join.py c4cap10.lt --tw 2 --gapres c4cap10_tw2.res --hc c4cap10_A5.hc
python3 -B EXP/round35_stable_tclasses.py ./mm35 c4cap10.lt 12 --tw 2 --scratch tc      # T-classes
# Theorem 1.3 falsification test:
python3 -B EXP/round35_stable_thmcheck.py thm.g thm_meta.json        # 4,942 records, 6 s
bash EXP/round35_stable_gapchunks.sh thm.g 1 thm.res 150 240     # GAP in chunks; a record that times out is skipped
python3 -B EXP/round35_stable_thmcheck.py --check thm.res thm_meta.json
python3 -B EXP/round35_stable_thmcheck.py --pi1 thm.res pi1.g && gap -q -o 2g pi1.g
# Ver12+ sub-ideals:
python3 -B EXP/round34_stable_charts6.py ring6b --p 3 --dims 1,2,2,1,1,1 ... --fix V000333=1,V000444=1,V000555=1,V000222=V000111
#   (Round 34 §3.3 parameters; scripts ch6/ring6b_gf_{pppmp,pppmm,mpmmp,mpmmm}.sing)
python3 -B EXP/round35_stable_subchart.py ch6/ring6b_gf_pppmp.sing ch6/sub_0,3,4,5.sing --labels 0,3,4,5
Singular -q ch6/sub_0,3,4,5.sing                                       # DIM 0, VDIM 24
```
(`EXP` = `/home/user/ac-conjecture-proof/experiments`.)

## 7. Files written

- `research/round-35-stable.md` (this report)
- `experiments/round35_stable_mm.cpp` (Round 33 engine + `--dumptw`), `round35_stable_cover.py`,
  `round35_stable_cover.g`, `round35_stable_homcount.cpp`, `round35_stable_filter.py`, `round35_stable_join.py`,
  `round35_stable_tclasses.py`, `round35_stable_thmcheck.py`, `round35_stable_subchart.py`,
  `round35_stable_gapchunks.sh`
- `results/round35_stable_covers.txt` (all histograms, GAP verdict counts and joins of §2),
  `results/round35_stable_thmcheck.txt` (§2.4)
- No Lean file and no certificate file this round (nothing is eliminated or separated).

## 8. Leads for Round 36

1. **Use the enlarged target.** Corollary 1.4 makes "`Γ(P′) ≅ (ℤ/2)^{*tw}`" a stable-triviality certificate.
   In B³'s component at cap 4 it is met by at least 1,291 classes (`tw ≤ 3`), against 50 untwisted ones. Put it into the stable descents and
   anneals (pre-filter `|Hom(Γ, D₅)| = 6^{tw}`, `|Hom(Γ, S₄)| = 10^{tw}`, then GAP), at `tw ≤ 4` and caps 12–13,
   for C4, R107, R137 and the V-family. A hit eliminates a candidate from the stable question; a persistent
   absence is the first systematic structural difference between candidate classes and B³'s.
2. **An orbifold Matveev theorem.** T moves preserve `O(P)` (so Γ and all counts are constant on T-classes, as
   observed). Conjecture (untested): special polyhedra with ≥ 2 vertices and homeomorphic orbifolds are
   T-equivalent. Then
   determine how N (Matveev's U move, which creates a twisted bigon, i.e. a new cone point, and can change the
   twisting of the neighbouring cells) and L̃ act on `O(P)`; by Matveev's theorem T and N generate
   3-deformation on polyhedra with ≥ 2 vertices, so this is the whole stable question in orbifold language.
   An invariant of 3-orbifolds with isolated cone points that is unchanged by these
   operations but differs from that of `♮^k cone(RP²)` (e.g. a ℤ/2-equivariant invariant of `(M̃(P), ι)`)
   would separate in the stable sense.
3. **Ver₁₂⁺ and beyond.** Close the four `ring6b` patterns by splitting over the 24 points of the pointed
   sub-ideal `I_{0,3,4,5}` (each point fixes 16 variables) or by modular/`facstd` methods; then the remaining
   p = 3 charts and rank 7. Any solution must be evaluated on C4, the reduced spines and E562's spine.
