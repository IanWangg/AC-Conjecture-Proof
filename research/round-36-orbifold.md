# Round 36 — `orbifold` track: the cover criterion without the equivariant loop theorem, Matveev's moves on the orbifold, and the criterion inside the searches

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation) sense, and
nothing eliminates a candidate.

Labels: **Lean**, **proved** (argument written here; "modulo" lists the external theorems), **computed** (command +
independent second check), **conjectured**, **heuristic**, **external** (citation), **open**. Scratch directory:
`S=/tmp/claude-0/s/481689775154/scratchpad/orbifold36` (everything there can be regenerated, §6).
Notation as in [round-35-stable](round-35-stable.md) §1: P special polyhedron, `tw = tw(P)`, `H(P)` the
thickening of the singular graph, `O(P)` the orbifold (ordinary 2-handles on untwisted cells, `cone(RP²)` on twisted
ones), `Γ(P) = π₁^{orb} O(P)` (twisted relators squared), `P̃`, `M̃(P)` the orientation double covers with involution ι.

## Summary

1. **Q4, the flagged input, is removed (proved; §1).** Theorem 1.3′: for a contractible special polyhedron P
   with `tw = k ≥ 1` the following are equivalent: (i) `π₁(P̃)` is free; (ii) `Γ(P) ≅ (ℤ/2)^{*k}`;
   (iii) `O(P) ≅ ♮^k cone(RP²)`; and then `P ↗ O(P) ↘ pt`. The new proof works in the 3-manifold
   `O°(P) = O(P) − (open cone neighbourhoods of the cone points)` and uses only the **classical** loop theorem (valid
   for non-orientable 3-manifolds), van Kampen, Kurosh, Karrass–Pietrowski–Solitar, the Poincaré conjecture and the
   one-fixed-point case already used in Round 35 (Livesay). The equivariant loop theorem of Meeks–Yau for an
   orientation-reversing involution, flagged in Round 35, is no longer used; Hempel 5.2 / Kneser–Milnor are not needed
   either, and the hypothesis `H₂(P̃) = 0` is redundant for contractible P. So Corollary 1.4 (P is stably AC-trivial iff
   its 3-deformation class contains P′ with `Γ(P′) ≅ (ℤ/2)^{*tw(P′)}`) now rests on classical inputs only.
   The literature status of the old input is recorded in §1.4.
2. **Q2, how N and L̃ act (proved from the move configurations; computed check with 0 violations; §2).**
   *N at a vertex v* creates a twisted bigon and flips the twisting of **exactly the cells with an odd number of
   corners at v**; *L̃ at v* creates one twisted and one untwisted bigon and flips **exactly the cell through the corner
   c = {B,C} of v**. On the orbifold group: `Γ(N_v P) = ⟨Γ-generators, y | y², r̂_f^{1+tw′(f)}⟩`, where `r̂_f` is the
   boundary word of f with `y` inserted at each passage through the opposite sheet pair c = {B,C}, d = {A,D}
   (Proposition 2.1; L̃: y inserted on the sheets b = {A,C}, f = {C,D}). Consequences: N is not a local operation on
   `O(P)` (it changes handle types of cells far away), `O(N P) ≇ O(P) ♮ cone(RP²)` in general, and the change of `tw`
   is `1 + Σ_f ±[c_v(f) odd] ∈ {−5, …, 7}` (observed: −5 … 7).
3. **Q2, the "orbifold Matveev conjecture" is false (Theorem 3.1: proved modulo King's T-invariance of the
   Biedenharn–Elliott normal form, with exact Singular/GAP computations; §3).** In B³'s component the 49 untwisted
   classes with ≥ 2 vertices are one T-class (Matveev; BFS at T-cap 5). The 254 classes with `tw = 1`, all with
   `O(P) ≅ cone(RP²)`, fall into 4 T-classes with ≥ 2 vertices (sizes 235, 9, 8, 1) at T-caps 6 and 7; King's state
   sum `tv~_{2,1}` reduced modulo the Biedenharn–Elliott ideal alone is a T-invariant, takes **exactly these 4 values**
   (plus one on the 1-vertex class), and is constant on the 49 spines of B³ (control). So the four T-classes are
   genuinely different although their orbifolds are homeomorphic. At `tw = 2` the 590 FREE classes
   (`O ≅ ♮² cone RP²`) lie in 34 T-classes at T-cap 6 carrying 12 distinct normal forms.
4. **Q1, the criterion inside the searches (computed bounds; §4).** New engine `round36_orbifold_mm.cpp`
   (Round 35's moves and canonical form included verbatim) tests every class with `tw ≤ 4` met by a search with
   exact counts `|Hom(Γ, G)|` against the free values `(1 + #involutions)^{tw}` for G = S₃, D₅, S₄, A₅; the B³
   calibration reproduces Round 35 exactly. Pruned BFS (`tw ≤ 5`) and anneals made **≈ 755,000 class tests
   with `tw ≤ 4`** (distinct within each run; not counting the two R137 reruns of §4.4) in the components of C4 (caps 12–13), R107 (13–14), R137 (12–13), U₁₈ᵃ, V20a/b/c, F₈ (complete
   pruned searches for U₁₈ᵃ cap 13, V20c cap 14, F₈ cap 18, and R137 cap 12 in §4.4), E562 (anneal from `tw = 8` down to 4) and V22 (anneals
   from `tw = 7`). 182 passes of S₃, D₅, S₄ (181 distinct classes, all `tw = 4`; R107, R137, V20a); **every one of them is certified not free**
   by an exact computation (index-2 homology, A₅ count or GAP; 65 by two methods), and so are the classes the final
   binary left undecided (node limit). So **no member of a candidate
   component met the criterion** within these bounds (a computed bound, not a statement about the components).
5. **Q3, invariants (§5).** No separating invariant. **Proposition 5.2 (proved; computed check on 3,304 classes):**
   for odd primes p, `|Hom(Γ(P), D_p)| = 1 + Σ_{J ≠ ∅} p^{|J| + dim H₂(P_J; F_p)}` over the `2^{tw} − 1` branched double
   covers `P_J`; so `|Hom(Γ, D_p)| ≥ (1+p)^{tw}` always, the S₃/D₅ stages are linear algebra, and the integral version
   is a strictly stronger, polynomial-time non-freeness test (it explains Round 35's "592 passes, 590 FREE" and
   certifies 106 of the 182 candidate passes, all by 7- or 11-torsion). Recorded: the constraints an invariant must
   meet, and why the natural ℤ/2-equivariant candidates (Borel cohomology, normalised hom counts, torsions of `M̃`)
   are not invariant under N or are blind.

---

## 1. Theorem 1.3′: the cover criterion from classical 3-manifold topology (Q4)

### 1.1 Statement

**Theorem 1.3′ (proved, modulo the external theorems named in the proof).** Let P be a contractible special
polyhedron with `tw(P) = k ≥ 1`. The following are equivalent:
- (i) `π₁(P̃)` is free;
- (ii) `Γ(P) ≅ (ℤ/2)^{*k}`;
- (iii) `O(P) ≅ ♮^k cone(RP²)`.

If they hold, `O(P)` is collapsible and `P ↗ O(P) ↘ pt` is a 3-deformation; in particular, if P is in the
3-deformation class of the presentation complex of a balanced presentation of the trivial group, the presentation is
stably AC-trivial (Wright, as in round-33-stable Prop 2.1).

Compared with Round 35's Theorem 1.3 (contractible case): the hypothesis `H₂(P̃) = 0` is dropped (it follows), and the
proof of (ii) ⇒ (iii) no longer uses the equivariant loop theorem, Hempel 5.2 or the Kneser–Milnor decomposition.

### 1.2 Group theory: (i) ⇔ (ii)

Recall (round-35-stable Lemma 1.1): `w: Γ → ℤ/2` with `ker w = π₁(P̃)`, and `Γ/⟨⟨∂f : f twisted⟩⟩ = π₁(P) = 1`, the
`∂f` being involutions; `H₁(Γ) = (ℤ/2)^k` (the relation matrix of P is unimodular, so doubling k rows gives cokernel
`(ℤ/2)^k`).

*(ii) ⇒ (i).* `ker w` is torsion-free (every involution of `(ℤ/2)^{*k}` is conjugate into a factor, and w is
non-trivial on each factor because the factor involutions are conjugates of the `∂f`, see below), so by Kurosh it
is free.

*(i) ⇒ (ii).* Γ is a finite extension of the finitely generated free group `π₁(P̃)`, hence the fundamental group
of a finite graph of finite groups [external: Karrass–Pietrowski–Solitar, J. Austral. Math. Soc. 16 (1973)]. A finite
subgroup meets `ker w` trivially, so has order ≤ 2. Contract the edges whose group equals an adjacent vertex group
(not loops). What is left: vertex groups 1 or ℤ/2, trivial groups on non-loop edges, and loops at ℤ/2-vertices with
group ℤ/2 (HNN with the identity automorphism, giving `ℤ/2 × ℤ`) or with trivial group (a free generator). So
`Γ ≅ *_v (ℤ/2 × F_{n_v}) * F_r` (with `ℤ/2 × F_0 = ℤ/2`). Killing all torsion gives `*_v F_{n_v} * F_r`; this is a
quotient of `Γ/⟨⟨∂f⟩⟩ = 1`, so all `n_v = r = 0` and `Γ ≅ (ℤ/2)^{*a}`, `a = dim H₁(Γ;F₂) = k`. Each factor
generator is an involution, so `w = 1` on it. ∎

*Rank bookkeeping.* Under (ii), `ker w` has index 2 in `(ℤ/2)^{*k}`, whose rational Euler characteristic is
`1 − k/2`, so `ker w ≅ F_{k−1}`; since `χ(P̃) = 2χ(P) − k = 2 − k = 1 − (k−1) + b₂(P̃)`, `H₂(P̃) = 0` follows.

### 1.3 Topology: (ii) ⇒ (iii) via the quotient manifold

Let `O° = O(P) − ⋃_f int(c_f)`, where `c_f` is a small closed cone neighbourhood of the cone point `x_f`. Then:
- `O°` is a compact connected 3-manifold (O(P) is a manifold away from the cone points);
- `∂O° = R_1 ⊔ … ⊔ R_k ⊔ Σ` with `R_f = ∂c_f ≅ RP²` and `Σ = ∂O(P)`; Σ is connected: `Σ = ∂M̃/ι` and `∂M̃` is
  connected because `b₂(M̃) = b₂(P̃) = 0` (§1.2) and `H₃(M̃, ∂M̃) = ℤ → H₂(∂M̃) → H₂(M̃) = 0`;
- `π₁(O°) = Γ` (Lemma 1.1: the cone points have codimension 3), and the image of `π₁(R_f)` is generated by the core
  of the Möbius band `A_f`, i.e. by `∂f`; so the `π₁(R_f)` normally generate Γ;
- `χ(O°) = χ(O(P)) = χ(P) = 1` (`O(P) = O° ∪ ⋃ c_f` glued along the `R_f`, and `χ(cone RP²) = χ(RP²) = 1`; `O(P) ↘ P`).

So (iii) follows from Proposition A (cone off the `R_f` again).

**Proposition A (proved, modulo the classical loop theorem, Kurosh, the Poincaré conjecture and the
one-fixed-point theorem below).** Let N be a compact connected 3-manifold with `∂N = R_1 ⊔ … ⊔ R_k ⊔ Σ`, where
`k ≥ 1`, each `R_i ≅ RP²`, and Σ is a connected closed surface. Suppose `π₁(N) ≅ (ℤ/2)^{*k}`, the images of the
`π₁(R_i)` normally generate `π₁(N)`, and `χ(N) = 1`. Then `N̂ = N ∪ ⋃_i cone(R_i) ≅ ♮^k cone(RP²)`.

*Proof.* Induction on k.

*k = 1.* `χ(Σ) = 2χ(N) − χ(R_1) = 1`, so `Σ ≅ RP²`. The orientation character of N is non-trivial on
`π₁(R_1) = π₁(N) = ℤ/2` (a collar of the non-orientable boundary component `R_1`), so the orientation double cover
`Ñ` is simply connected with boundary two 2-spheres; by the Poincaré conjecture [external: Perelman]
`Ñ ≅ S² × [0,1]`. Coning the sphere over `R_1` gives `B³` with an involution with exactly one fixed point, whose
quotient is `N̂`. By the one-fixed-point theorem used in Round 35 (round-35-stable §1.3 Step 2, case g = 0: Smith
theory, the free involution of `S² = ∂B³` is conjugate to the antipodal map [Kerékjártó], Livesay's theorem for the
coned involution of `S³` [external: Livesay, Ann. of Math. 78 (1963)] and uniqueness of equivariant regular
neighbourhoods) the involution is conjugate to `−id`, so `N̂ ≅ cone(RP²)`.

*k ≥ 2.* Now `χ(Σ) = 2 − k ≤ 0`. Every subgroup of `(ℤ/2)^{*k}` is a free product of copies of ℤ/2 and a free group
(Kurosh), hence virtually free, while the fundamental group of a closed surface with `χ ≤ 0` is not (it contains ℤ²
or is one-ended). So `π₁(Σ) → π₁(N)` is not injective, and by the loop theorem [external: Stallings, Ann. of Math. 72
(1960); Hempel, *3-Manifolds*, Thm 4.10 — no orientability assumption] there is a properly embedded disc
`D ⊂ N`, `∂D ⊂ Σ`, with `∂D` not bounding a disc in Σ. If D did not separate N, then
`π₁(N) ≅ π₁(N − D) * ℤ` would surject onto ℤ, impossible since `H₁((ℤ/2)^{*k})` is finite. So `N = N_1 ∪_D N_2` and
`π₁(N) = π₁(N_1) * π₁(N_2)`. By Kurosh `π₁(N_j) ≅ (ℤ/2)^{*a_j} * F_{r_j}`; abelianising, `r_1 = r_2 = 0` and
`a_1 + a_2 = k`. Each `R_i` lies in `N_1` or `N_2`, and those in `N_j` normally generate `π₁(N_j)` (kill them in the
free product). A set of involutions normally generating `(ℤ/2)^{*a_j}` meets all `a_j` conjugacy classes of
involutions, so `N_j` contains at least `a_j` of the `R_i`; there are `k = a_1 + a_2` in all, so exactly `a_j`.
Next, `χ(N) = χ(N_1) + χ(N_2) − 1` and `χ(N_j) = 1 + b₂(N_j) ≥ 1` (`b₁ = b₃ = 0`), so `χ(N_j) = 1`. The surface
`Σ_j = (Σ ∩ N_j) ∪ D` is connected. If `a_j = 0`, `N_j` is simply connected with `χ = 1` and connected boundary, so
`∂N_j = Σ_j ≅ S²` and `N_j` is a ball (Poincaré); then `∂D` bounds a disc in Σ, a contradiction. Hence `1 ≤ a_j < k`,
the induction hypothesis gives `N̂_j ≅ ♮^{a_j} cone(RP²)`, and `N̂ = N̂_1 ∪_D N̂_2` is their boundary connected sum
(well defined: the boundaries `#^{a_j} RP²` are connected and non-orientable). ∎

*Proof of Theorem 1.3′.* (i) ⇔ (ii) is §1.2. (iii) ⇒ (ii): van Kampen. (ii) ⇒ (iii): Proposition A applied to
`O°` (its hypotheses were checked above). The last assertions are Round 35's Lemma 1.2 (`♮^k cone(RP²)` is
collapsible; `O(P) ↘ P`). ∎

*Remarks.* (1) Nothing equivariant is used beyond the one-fixed-point case `k = 1` of the base, which Round 35 already
needed; in particular no loop theorem for an orientation-reversing involution. (2) Round 35's Corollary 1.4 is
unchanged in statement and now rests on: Perelman, the classical loop theorem, Kurosh, Karrass–Pietrowski–Solitar
(only for (i) ⇒ (ii)), the one-fixed-point theorem (Livesay, Kerékjártó, equivariant regular neighbourhoods) and
Wright. (3) For non-contractible P the same induction, with ℤ free factors (non-separating discs), gives Round 35's
general form; it is not needed for the AC question and is not written out.

### 1.4 The old input (literature check)

Round 35 used: *an orientation-reversing involution ι of a handlebody of genus ≥ 1 with isolated interior fixed points
has an essential disc D with `ιD = D` or `ιD ∩ D = ∅`* (citing Meeks–Yau 1981). What I could check:
- Edmonds, *A topological proof of the equivariant Dehn lemma*, Trans. AMS 297 (1986) 605–615: the abstract claims "a
  completely general version" of the equivariant Dehn lemma; the visible text reduces to connected and then orientable
  manifolds and to orientation-preserving actions (its §3) [external; abstract and fragments only].
- Kalliongis–McCullough, *Orientation-reversing involutions on handlebodies*, Trans. AMS 348 (1996) 1739–1755,
  classify orientation-reversing involutions of handlebodies (Theorem 3.6, as cited by Pantaleoni–Piergallini,
  arXiv:0806.0904); their decomposition theorem (Theorem 5.1, quoted in arXiv:2404.17062) explicitly allows point
  components of the fixed set [external; statements as quoted by others].
- Pantaleoni–Piergallini obtain invariant or disjoint discs (orientation-preserving case) from Gordon–Litherland
  (*Incompressible surfaces in branched coverings*, 1984, Thm 3).

So the old input is very probably true as used, but I did not read a statement covering it verbatim. §1.3 makes the
question moot.

---

## 2. How N and L̃ act on twisting, on `Γ(P)` and on `O(P)` (Q2)

### 2.1 Statement

Write the six corners (sheets) of a vertex v in King's notation for a chosen labelling A, B, C, D of its four edge-ends:
`a = {A,B}, b = {A,C}, c = {B,C}, f = {C,D}, e = {B,D}, d = {A,D}` (round25_kingtv_core `PAIRPOS`). For a cell f let
`c_v(f)` be the number of corners of f at v.

**Proposition 2.1 (proved from the configurations `N_NEW`, `L_NEW`; computed check below).**
- (a) *N.* `N_v` replaces v by vertices `v1, v2`, internal edges `e1 = v1B–v2A`, `e2 = v1C–v2D`, and a bigon
  `x` with `∂x = e1 e2^{−1}`; the old cells keep their corner sequences away from v. Then x is twisted and, for every
  old cell f, `tw′(f) ≡ tw(f) + c_v(f) (mod 2)`. With the spanning tree `T ∪ {e1}` and `y := e2`,
  `Γ(N_v P) = ⟨ Γ-generators of P, y | y², r̂_f^{1 + tw′(f)} (f old) ⟩`,
  where `r̂_f` is the boundary word of f with y inserted at each corner of f at v lying on the sheets c or d (the sheets
  routed through `e2`; sheets a, f pass `e1`, sheets b, e stay inside `v1`, resp. `v2`).
- (b) *L̃.* `L̃_v` replaces v by `v1, v2, v3` with internal edges `ε1 = v1B–v2C`, `ε2 = v2B–v1C`, `ε3 = v2A–v3B`,
  `ε4 = v2D–v3D` and two bigons `g` (`ε1, ε2`) and `h` (`ε3, ε4`). Then g is twisted, h is untwisted, and
  `tw′(f) ≡ tw(f) + [f contains the corner c of v]`. With the tree `T ∪ {ε1, ε3}`,
  `Γ(L̃_v P) = ⟨ Γ-generators, y | y², r̂_f^{1 + tw′(f)} ⟩` with `y := ε2` inserted at the corners on the sheets b and f
  (`ε4 = 1` by the untwisted bigon h). (Routing: a passes ε1, ε4; b passes ε2, ε3; f passes ε2, ε4; e passes ε1, ε3;
  c stays in `v3`, d in `v1`. The flip rule and the bigon types of (b) are computer-checked below, this group formula
  only by hand.)
- (c) *T* preserves every `tw(f)`, `Γ` and `O(P)` (round-35-stable).

*Proof.* Routing: read off `N_NEW = {v1: [f,c,x,d,a,b], v2: [f,a,e,c,d,x]}`, `N_INT_NEW`, `N_EXT` (and `L_NEW`, …)
in `experiments/round25_kingtv_core.py`: e.g. sheet c sits at the corner `{A,C}` of `v1` (A = external old C, C = e2)
and at `{C,D}` of `v2` (D = e2, C = external old B), so it passes `e2`; the other sheets likewise. The words
`r̂_f` follow by taking the tree `T ∪ {e1}`. Twisting: `w(e) = [φ_e even]` (round-34-stable Lemma 1.1); from the
generated tables `PLAN_N` the internal gluings have `w(e1) = 1`, `w(e2) = 0` (so x is twisted), and the external
relabellings `λ_X` are even at the old ends A, B and odd at C, D. A passage of a cell through v along the sheet `{X,Y}`
changes its contribution to `w(∂f)` by `[X ∈ {C,D}] + [Y ∈ {C,D}] + w(internal edges used)`, which is 1 for all six
sheets (a: 0+0+w(e1); b: 0+1; c: 0+1+w(e2); f: 1+1+w(e1); e: 0+1; d: 0+1+w(e2)). Hence `tw′(f) = tw(f) + c_v(f)`.
For L̃ the same computation with `PLAN_L` gives `w(ε1) = 1`, `w(ε2) = w(ε3) = w(ε4) = 0` and the flip set `{c}`. ∎

*Computed check (independent of the hand computation).* `orbmm nstudy` applies every N and L̃ move to a sample (the
polyhedron and its T/N neighbours), maps old cells to new cells through their corners away from v, and solves for
the set S of sheets with `flip(f) = #(corners of f on S) mod 2` on every move: the **unique** consistent set is all six
sheets for N and `{c}` for L̃; the created bigon of N is always twisted, and exactly one of the two created cells of L̃
is twisted. Sample sizes: B³ (Bing, depth 2): 357 N, 714 L̃ moves; C4 (depth 1): 1104 N, 2208 L̃; R107small (depth
1): 1680 N, 3360 L̃; the N rule (flip iff `c_v(f)` odd, one twisted bigon) had 0 violations, and the sheet-set
solver left exactly the sets above. With Proposition 2.1(b) itself as the L̃ predicate (final binary) the reruns
report 0 violations for both moves (§2.3 and `results/round36_orbifold_moves.txt`). Formula (a) for Γ against `Γ(N_v P)` computed from `N_v P` itself (exact counts
`|Hom(·, S₃)|`, `|Hom(·, D₅)|`): 714 comparisons on the B³ sample, 0 mismatches; see §2.3 for C4, R107, R137, V20c and the
negative control.

### 2.2 Consequences for the orbifold

- N changes `tw` by `1 + Σ_f ε_f`, `ε_f = ±1` for each cell with `c_v(f)` odd (`+1` if it was untwisted). The cells
  with odd `c_v(f)` are an even number ≤ 6, so `Δtw ∈ {−5, −3, …, 7}`; observed −5, −3, −1, 1, 3, 5, 7 (R107small).
  L̃ changes `tw` by 0 or 2. This explains Round 34's table.
- N is **not** a local operation on `O(P)`: the cells with odd `c_v(f)` change from ordinary to orbifold 2-handles
  (or back) along their whole length. Even when no cell flips, `Γ(N_v P)` is the free product `Γ(P) * ℤ/2` only after
  the y-insertions can be removed, which is not the case in general (a cell meeting v on c and on a gets one y). So
  `O(N_v P) ≇ O(P) ♮ cone(RP²)` in general (certainly whenever `Δtw ≠ 1`: the numbers of cone points differ); locally, the 0-handle `B_v` is replaced by `cone(RP²)`: the regular
  neighbourhood of the new configuration is a solid Klein bottle (two balls, the 1-handles `e1` with `w = 1` and `e2`
  with `w = 0`) with an orbifold handle along the Möbius band of `∂x`; its double cover is a solid torus plus a
  2-handle along a curve meeting a meridian disc once (the lift of `∂x` runs once around), i.e. a ball with an involution with one fixed point, so the quotient is
  `cone(RP²)` (one-fixed-point theorem, §1.3). Its boundary `RP²` carries the old link K₄.
- In the double cover: N joins the two lifts of v by an ι-equivariant 1-handle whose centre is the new fixed point,
  and reconnects the lifted arcs of every passage through v crosswise (the old ends C, D change sheets), so
  `χ(M̃)` drops by `Δtw`.
- **Answer to "which operations on orbifolds generate 3-deformation" (proved, given Matveev and Theorem 3.1).** None
  that act on `O` alone: 3-deformation classes (≥ 2 vertices) are pairs `(O, P)` — an orbifold with a special spine
  through its cone points — modulo T (spine moves inside a fixed `O`, whose classes are strictly finer than `O` by
  Theorem 3.1) and N (a surgery of `O` at a vertex of the spine, whose effect depends on the cells through that vertex,
  Proposition 2.1). So the orbifold reformulation does not reduce the stable question beyond Corollary 1.4.
- In presentation language the stable question becomes: starting from `(F; r_f; w)` with `π = ⟨F | r_f⟩ = 1`, can
  T-moves (which preserve Γ) and the operation of Prop 2.1(a) reach a datum with `⟨F | r_f^{1+w(r_f)}⟩ ≅ (ℤ/2)^{*tw}`?

### 2.3 Formula check on candidate samples (computed)

`orbmm nstudy FILE NAME --depth D --formula S3D5 [--negctl 2]` compares, for every N move of the sample, the exact
counts `|Hom(·, S₃)|` and `|Hom(·, D₅)|` of the presentation of Proposition 2.1(a) (built from P alone) with the
counts of `Γ(N_v P)` computed from the polyhedron `N_v P` (its own spanning tree, its own twisting). The negative
control puts y on the sheets a, b instead of c, d (a wrong formula); the variant `--negctl 1` puts y on a, f, which
is the same group for the other tree `T ∪ {e2}` and must agree.

| sample | N moves | comparisons | mismatches | negative control (y on a, b) |
|---|---|---|---|---|
| Bing (B³), depth 2 | 357 | 714 | **0** | 161 mismatches |
| C4, depth 0 | 24 | 48 | **0** (variant a, f: 0) | 38 |
| R107small, depth 0 | 30 | 60 | **0** | 36 |
| R137small, depth 0 | 27 | 54 | **0** | 37 |
| V20csmall, depth 0 | 30 | 60 | **0** (3 comparisons undecided: node limit of the direct count) | 44 |

With the rules of Proposition 2.1 as predicates (N: flip iff `c_v(f)` odd, one twisted bigon; L̃: flip iff f runs
through the corner c, two created cells of which exactly one is twisted) the final binary reports **0 rule
violations** on Bing depth 2 (357 N, 714 L̃), C4 depth 1 (1,104 N, 2,208 L̃), R107small depth 1 (1,680 N, 3,360 L̃)
and the depth-0 samples; the Bing formula check is repeated there (714 comparisons, 0 mismatches, 0 aborted). (Cells
all of whose corners lie at v cannot be matched through corners away from v and are not checked; the created-cell
statement is checked on the moves without such cells, e.g. 261 of Bing's 357 N moves.) The earlier nstudy runs used the pre-registered guess
"L̃ flips nothing" as the L̃ predicate, which is what the sheet-set solver refuted; their L̃ "violations" are those of
the guess, not of Proposition 2.1(b).

---

## 3. T-classes and orbifolds: the "orbifold Matveev conjecture" (Q2)

Conjecture (Round 35 lead 2): special polyhedra with ≥ 2 vertices and homeomorphic orbifolds are T-equivalent. Test:
partition the classes of B³'s component at cap 4 with a given `tw` into T-classes (components of the T^{±1}-graph at
T-cap c), `experiments/round36_orbifold_tclass.py` (BFS with Round 35's engine restricted to T,Tinv).

### 3.1 T-classes by BFS (computed)

| tw | classes (cap 4) | orbifold | T-cap 5 | T-cap 6 | T-cap 7 |
|---|---|---|---|---|---|
| 0 (control) | 50 (49 with V ≥ 2) | B³ | **1 T-class** for V ≥ 2 (+ the 1-vertex class) | 1 (+1) | 1 (+1) |
| 1 | 254 (253 with V ≥ 2) | `cone(RP²)` (all FREE, Round 35; Theorem 1.3′) | 22 (+1) | **4 (+1)**: 235, 9, 8, 1 | **4 (+1)**: 235, 9, 8, 1 |
| 2 | 656 | 590 FREE (`♮² cone RP²`), 66 not | 177 | 47: the 590 FREE classes lie in **34**; the 2 non-free cascade passes (§5.2) are 2 singleton T-classes | not run |

(Computed; the cascade passes and failures never share a T-class, as T-invariance of Γ requires; the 590 FREE
classes and the 2 non-free passes never share one either.) The T-components
at T-cap 6 of the four `tw = 1` T-classes have 41,649, 1,747, 1,128 and 95 polyhedra (least V 2, 2, 3, 4). By
Matveev's theorem the untwisted control must merge, and it does at the first cap; the `tw = 1` classes, whose
orbifolds are all `cone(RP²)`, do not merge between T-caps 6 and 7. BFS alone cannot settle the question (Matveev's
theorem gives no bound on the extra vertices); §3.2 does, with a T-invariant.

### 3.2 A T-invariant finer than the orbifold: the conjecture is false

**Theorem 3.1 (proved modulo the T-invariance of King's state sum modulo the Biedenharn–Elliott ideal [external:
S. King, *Ideal Turaev–Viro invariants*, arXiv math/0509187, Topology Appl. 154 (2007): the BE relations are the
relations of the T move ("3-manifold version", round-25-kingtv §3), the N, L̃ and t² = 1 relations those of the
other moves (King's Theorem 13)]; implementation calibrated in Round 25; the inputs are exact computations:
Singular normal forms, GAP coset enumeration).** There are four special polyhedra
`P_1, …, P_4` with 4, 2, 3, 4 vertices in B³'s 3-deformation class, each with `tw = 1` and `O(P_i) ≅ cone(RP²)`,
no two of which are T-equivalent. Hence *homeomorphic orbifolds do not imply T-equivalence*, even with ≥ 2
vertices, and the "orbifold Matveev conjecture" is false. Likewise the 590 FREE `tw = 2` classes of B³'s component
at cap 4 (all with `O ≅ ♮² cone RP²`) lie in at least 12 different T-classes.

*Invariant.* King's state sum `tv~_{2,1}` (colours {1, 2}, King's simplifying assumptions, variables A, B, C, D,
`w₂` and `t₁, t₂` for twisted cells; `experiments/round25_kingtv_core.py`), reduced modulo a Gröbner basis of the
ideal generated by the **Biedenharn–Elliott relations only** (no N or L relations). A T move replaces a neighbourhood
of an edge (two vertices) by three vertices around a new untwisted triangle; colourings of the old cells correspond,
and the difference of the two local contributions is a Biedenharn–Elliott generator, so `Z(P) − Z(T P) ∈ I_BE` and
the normal form `NF(P)` is a T-invariant (twisted cells only contribute factors t, untouched by T). Round 25's
calibration checks the generators against King's printed list and the normal forms of King's lens-space spines.

*Checks of the invariance (computed, `round36_orbifold_tvtclass.py`).* (i) Matveev's theorem: the 49 special spines
of B³ with 2–4 vertices at cap 4 all have the same normal form `D²w₂³ − C² + CD + 1` (the 1-vertex spine, to which
Matveev's theorem does not apply, has another). (ii) The normal form is constant on each of the 47 T-classes (656
polyhedra) of §3.1 at `tw = 2`, and on each of the 5 T-classes (254 polyhedra) at `tw = 1`.

*Separation (computed).* On the 254 `tw = 1` classes the normal form takes exactly 5 values, on sets of sizes 235, 9,
8, 1, 1 — precisely the T-classes found by BFS at T-caps 6 and 7 (each value class contains exactly one T-class
representative), with
`NF(P_1) = D²w₂³t₂ − C²t₂ + CDt₂ + t₁`, `NF(P_2) = D²w₂³t₂ − C²t₁ + CDt₁ + 2C²t₂ − CDt₂ + t₁`,
`NF(P_3) = D²w₂³t₂ + C²t₁ − 3C²t₂ + 2CDt₂ + t₁`, `NF(P_4) = D²w₂³t₂ + CDt₁ + t₁` (and `Dw₂²t₂ + Cw₂t₂ + t₁` for the
1-vertex class). So the T-classes at T-cap 6 are the true T-classes here: no larger cap merges them.
For each representative GAP's coset enumeration gives `|Γ(P_i)| = 2`, so `Γ ≅ ℤ/2` and Theorem 1.3′ gives
`O(P_i) ≅ cone(RP²)`. At `tw = 2` the 34 T-classes of FREE classes carry 12 different normal forms. ∎

*Consequences.* (1) T-classes carry information beyond the orbifold; the natural "orbifold Matveev" reduction of
the stable question (replace T-equivalence by homeomorphism of `O(P)`) is not available. (2) The normal forms
modulo `I_BE` are T-invariants that N changes; adding King's N and L relations turns them into 3-deformation
invariants (King's ideal TV invariants, Round 25's track), so this gives no new separating invariant. (3) A
refined criterion: P is stably trivial iff its class contains a member of one of the T-classes of B³'s class with
free Γ, e.g. the tw = 1 T-class of `P_1`; whether a candidate's class meets *which* T-classes could be probed with
the same normal forms (lead 2).

*Candidates (computed; first use of lead 2).* The `tw = 2` members of three candidate components were dumped by
pruned BFS without the cascade (`round35_stable_mm search FILE NAME CAP T,Tinv,N,Ninv --maxtw 5 --dumptw 2`: R107small
cap 13, 120 s, 770,878 states; R137small cap 12, **exhausted** in 9 s, 58,972 states; C4 cap 12, 60 s) and their
normal forms computed: R107's 1,729 `tw = 2` classes with V ≤ 12 carry 27 distinct normal forms, R137's 407 (all
`tw = 2` classes of the pruned graph at cap 12) 23, C4's 318 with V ≤ 11 15. **None of these 65 normal forms equals
any of the 21 normal forms of B³'s 656 `tw = 2` classes at cap 4.** So no member in these samples is T-equivalent to a
`tw = 2` class of B³'s class at cap 4. For the FREE ones this already followed from Γ; it is new for B³'s
non-FREE T-classes, in particular the 5 classes (T-classes 21, 22, 23, 31, 32; normal forms #18, #13, #19 of the
results file) with `S₃ = 16, D₅ = 36, S₄ = 100, A₅ > 256`, the same cascade pattern as most R107/R137 members.
All 65 normal forms (and B³'s) have the shape `D²w₂³t₂² + t₁² + Σ (a_{ij}C² + b_{ij}CD) t_i t_j`; the candidates'
coefficients are larger in size (heuristically, because V is larger). Between candidates one normal form is shared (R107–C4: 11 R107 classes with
V = 12, one C4 class with V = 11); GAP's low-index fingerprint of Γ separates them (index-2 subgroups with
abelianisation `(ℤ/2)² ⊕ ℤ/7` in R107 against `(ℤ/2)²` in C4), so that coincidence does not merge the two classes.
Not a separation: the normal form is not N-invariant, and B³'s class has infinitely many T-classes (only those met
at cap 4 were compared). Output: `results/round36_orbifold_tvtclass.txt` (end).

---

## 4. The criterion inside the searches (Q1)

### 4.1 Engine and calibration

`experiments/round36_orbifold_mm.cpp` includes Round 35's engine `round35_stable_mm.cpp` unchanged (moves T, N, L̃ and
inverses, canonical form) and adds:
- `orbsearch FILE NAME CAP MOVES [--maxtw T --orbtw K --timelimit S --maxstates N --out PASSFILE]`: BFS over
  isomorphism classes with `V ≤ CAP`, optionally pruned to `tw ≤ T` (polyhedra with more twisted cells are discarded
  before canonisation, so the search is **not exhaustive** in the component, only in the pruned graph);
- `orbanneal FILE NAME CAP MOVES [--temp --lam --seed --timelimit --orbtw --out]`: Metropolis walk on
  `E = tw + λ·max(0, V − V₀)`;
- `orbtest LTFILE [--orbtw K --ka5 K --maxnodes N]`: the cascade on a list of classes;
- the cascade, applied to every class with `tw ≤ 4` met by a search: exact `|Hom(Γ, S₃)|`, then `|Hom(Γ, D₅)|`,
  `|Hom(Γ, S₄)|`, `|Hom(Γ, A₅)|` with early abort as soon as the count exceeds the free value `6^{tw}`, `10^{tw}`,
  `16^{tw}` (`(1 + #involutions)^{tw}`). A class passing all stages is written out (code included) for exact
  certification; in the final binary a count that hits the node limit makes the class "undecided" and it is written
  out too.

Calibration (computed): `orbsearch b3.txt Bing 4 T,Tinv,N,Ninv --orbtw 4` finds the 2,207 classes of B³'s
component at cap 4 (with L, Linv added: the same 2,207) and cascade passes `50, 254, 592, 466, 102` at `tw = 0..4`, Round 35's numbers. Second check:
`orbtest` on Round 35's dump (`--dumptw 5`) gives the same stage counts, and Proposition 5.2 (§5) reproduces all 2,104
exact S₃ counts and all 1,585 capped D₅ counts of that list from homology of double covers.

### 4.2 Runs (computed bounds)

BFS: moves T, Tinv, N, Ninv (they generate 3-deformation for ≥ 2 vertices, Matveev), `--maxtw 5 --orbtw 4`; anneals:
moves T, Tinv, N, Ninv, L, Linv, `--temp 0.8 --lam 0.5`, `--orbtw 4`.
Stage counts are over distinct classes tested (`tw ≤ 4`). All runs except the V22 anneals used the first binary,
which had no A₅ stage at `tw = 4` (so its `tw = 4` "passes" passed S₃, D₅, S₄ only) and counted a node-limit abort as
a failure (this can only turn a pass into a failure, never the converse; see 4.4).

| candidate | run | size | tested (tw 2 / 3 / 4) | fail S₃ | fail D₅ | fail S₄ | fail A₅ | passed S₃,D₅,S₄ (all tw 4) |
|---|---|---|---|---|---|---|---|---|
| C4 | BFS cap 12, 421 s | 1,014,105 states | 6,902 / 55,543 / 416,732 | 461,654 | 17,113 | 410 | – | **0** |
| C4 | anneal cap 13, 150 s | 453,632 steps | 9,673 / 5,311 / 15,920 | 20,286 | 4,393 | 6,220 | 5 | **0** |
| R107small | BFS cap 13, 350 s | 8,496 states | 1,162 / 18 / 1,601 | 273 | 54 | 1,222 | 1,180 (all tw 2, 3) | 52 |
| R107small | anneal cap 14, 151 s | 31,744 steps | 1,455 / 49 / 349 | 150 | 27 | 123 | 1,473 | 80 |
| R137small | BFS cap 12, 243 s | 36,705 states | 177 / 0 / 22,234 | 21,365 | 183 | 699 | 139 | 25 |
| R137small | anneal cap 13, 154 s | 244,736 steps | 744 / 167 / 6,964 | 6,936 | 100 | 294 | 542 | 3 |
| R137small | BFS cap 12 rerun, 254 s (final binary, A₅ at tw 4; §4.4) | 37,727 states | 226 / 0 / 22,535 | 21,614 | 192 | 702 | 251 | **0** (2 undecided, then certified, see 4.4) |
| R137small | BFS cap 12, **exhausted**, 1,444 s (final binary, A₅ at tw 4; §4.4) | 58,972 states | 407 / 70 / 33,031 | 27,620 | 1,112 | 4,014 | 725 | **0** (37 undecided, all certified by GAP, see 4.4) |
| U₁₈ᵃsmall | BFS cap 13, **exhausted** | 57,804 states | 0 / 129 / 43,966 | 44,095 | 0 | 0 | 0 | **0** |
| V20csmall | BFS cap 14, **exhausted** | 596,110 states | 0 / 405 / 100,770 | 101,175 | 0 | 0 | 0 | **0** |
| V20csmall | anneal cap 14, 121 s | 4,614,144 steps | 2 / 1,428 / 32,045 | 32,186 | 1,276 | 13 | 0 | **0** |
| V20asmall | BFS cap 15, 341 s | 5,426 states | 1,051 / 0 / 583 | 126 | 3 | 432 | 1,051 | 22 |
| V20bsmall | BFS cap 16, 198 s | 13,216 states | 0 / 0 / 9,902 | 12 | 9,890 | 0 | 0 | **0** |
| F₈small | BFS cap 18, **exhausted** | 62,121 states | 0 / 659 / 9,291 | 9,944 | 6 | 0 | 0 | **0** |
| E562small | anneal cap 24, 168 s (start tw 8) | 50,176 steps | 0 / 0 / 2,498 | 445 | 1,614 | 439 | – | **0** |
| V22small | BFS cap 16 | start tw 7 > 5: nothing tested | – | – | – | – | – | – |
| V22small | anneal cap 17, 212 s (start tw 7; final binary, A₅ at tw 4) | 162,816 steps | 0 / 3,426 / 1,336 | 3,468 | 658 | 635 | 0 | **0** (1 undecided, then certified, see 4.3) |
| V22small | anneal cap 17, 241 s, seed 366 (final binary) | 83,968 steps | 0 / 1,147 / 977 | 1,193 | 158 | 771 | 0 | **0** (2 undecided, then certified, see 4.3) |
| E562small | BFS cap 22 | start tw 8 > 5: nothing tested | – | – | – | – | – | – |

("exhausted": the pruned graph `V ≤ cap, tw ≤ 5` reachable from the start was searched completely.)

### 4.3 Certification of the 182 passes of S₃, D₅, S₄ (181 classes; computed, two independent methods)

The 182 entries are 181 distinct classes (one R107 class was met by both R107 runs: entries 6 and 131 of the
per-class list). All have `tw = 4` and `V ∈ {11, …, 15}` (the 52 R107 BFS classes also have the free values `H₁(Γ) = (ℤ/2)⁴`,
`H₁(P̃) = ℤ³`, by `round35_stable_cover.py`). Each is certified
`Γ ≇ (ℤ/2)^{*4}` by at least one exact computation:
- **index-2 homology** (Proposition 5.2, `round36_orbifold_dncover.py --integral`): for 106 of them some double cover
  `ker φ` has `H₁(ker φ) ≠ ℤ^{|J|−1} ⊕ (ℤ/2)^{2(4−|J|)}` (the value for a free product), including all 22 of V20a;
- **A₅ counts** (`orbmm orbtest --ka5 4`, default node limit, then `--maxnodes 4e9` on the undecided ones): 76 of the
  77 BFS classes of R107/R137 have `|Hom(Γ, A₅)| > 65,536 = 16⁴` (9 of them needed the larger node limit); the
  remaining one (R107 BFS entry 14) aborted at the default limit already at S₄, which it had passed inside the search
  (node counts depend on the generator order of the presentation, so an abort is "undecided", never a
  contradiction); at 4·10⁹ nodes its S₄ count completes (10⁴) and A₅ is still undecided, so it is certified by GAP
  only; of the 23 anneal classes not certified by index-2 homology, 22 have `|Hom(Γ, A₅)| > 65,536` (at 4·10⁹
  nodes) and one is undecided at 4·10⁹ nodes;
- **GAP** (`round35_stable_cover.g`, Round 35's certificate: a subgroup of index ≤ 4 of `π₁(P̃)` whose abelianisation
  has torsion or the wrong rank, so `π₁(P̃)` is not free and, by Theorem 1.3′, Γ is not free): 35 of the 52 R107 BFS
  classes NOTFREE (index 4: 32, index 3: 2, index 2: 1); the A₅-undecided anneal class NOTFREE (index 4, abelian
  invariants `ℤ⁹ ⊕ ℤ/2`); the 25 R137 BFS classes NOTFREE (index 4: 22, index 3: 3); none FREE. (GAP on the other
22 anneal classes was stopped for time; they carry A₅ certificates.)

Every one of the 182 entries therefore has at least one exact non-freeness certificate (index-2 homology 106, A₅ 98,
GAP 61), and 65 entries (65 distinct classes) have two independent ones (different methods); per-class list: `results/round36_orbifold_passes.txt`. All 106 index-2 certificates are
odd torsion in a double cover: 7-torsion (83 classes) or 11-torsion (23), invisible to the D₃, D₅ stages
(Proposition 5.2) but seen by `D₇`, `D₁₁`.

So **no member of any candidate component met the criterion** in these runs (a computed bound: pruned or timed
searches at the caps listed, not a statement about the components). Persistent features of the explored regions
(heuristic, not invariants):
- at `tw = 2` most members met in R107, R137 and V20a pass S₃, D₅ and S₄ and fail only A₅: all 1,162 + 1,455 of
  the R107 runs and all 1,051 of V20a; in R137 139 of 177 (BFS; 38 fail D₅) and 542 of 744 (anneal; 201 fail S₃,
  1 fails D₅); together 4,349 of 4,589. In the larger `tw = 2` dumps of §3.2 (no cascade during the search): R107
  with V ≤ 12, 1,707 of 1,729 (10 fail D₅, 12 fail S₄); R137 at cap 12 (complete pruned graph), 369 of 407 (38 fail
  D₅); C4 with V ≤ 11, none (304 fail D₅, 14 fail S₄). Since Γ is generated by involutions and `H₁(Γ) = (ℤ/2)²`, the excess
  `|Hom(Γ, A₅)| − 16²` equals the number of **epimorphisms Γ ↠ A₅** (proved: an image generated by involutions is
  1, ℤ/2, V₄, S₃, D₅ or A₅, and the counts into the proper ones agree with those of `ℤ/2 * ℤ/2`, whose finite
  quotients are dihedral). B³'s component has such members too (5 of its 656 `tw = 2` classes at cap 4), so this is
  not a separating feature, but in the R107, R137 and V20a regions it is the typical behaviour;
- C4's `tw = 2` members mostly fail D₅ (6,515 of 6,902 in the BFS), i.e. by Proposition 5.2 some branched double
  cover `P_J` has `H₂(P_J; F₅) ≠ 0`;
- U₁₈ᵃ and V20c: every class tested in the complete pruned searches already fails S₃ (by Proposition 5.2: 3-torsion
  or excess rank in some double cover); F₈: all but 6, which fail D₅.

The three classes left undecided (node limit) by the V22 anneals (`tw = 4`, V = 17, 16, 16) are each certified not
free twice: a double cover with `H₁ = (ℤ/2)⁵ ⊕ ℤ/26` (13-torsion) and, at node limit 4·10⁹, `|Hom(Γ, S₄)| > 10⁴`.

### 4.4 Caveats

- Pruned BFS at `tw ≤ 5` cannot reach classes that are only connected to the start through `tw ≥ 6`; anneals are
  random walks. V22 and E562 (start at `tw = 7, 8`) were covered by anneals only.
- Node-limit aborts in the first binary were counted as failures, so the "fail" columns may contain undecided
  classes; passes are unaffected. The final binary records them (stage 4). To size this effect, R137's BFS at cap 12
  was rerun with the final binary and the A₅ stage at `tw = 4` (`--ka5 4`; 254 s, 37,727 states, 22,761 classes
  tested; output appended to `results/round36_orbifold_searches.txt`). Stages: `tw = 2`: 38 fail D₅, 188 fail A₅;
  `tw = 4`: 21,614 fail S₃, 154 fail D₅, 702 fail S₄, 63 fail A₅, **2 undecided** (both `V = 12`, S₃, D₅, S₄ at
  the free values, A₅ at the node limit 2·10⁸). So in this run no count aborted at S₃, D₅ or S₄, and the 65 classes
  passing S₃, D₅, S₄ (the old run, with fewer states, had 25) all fail A₅ or are undecided. The 2 undecided
  classes, which are not in the old run's pass list, are certified not free: `|Hom(Γ, A₅)| > 65,536` at node limit 4·10⁹
  (`orbtest --ka5 4 --maxnodes 4e9`, < 1 minute); the integral index-2 test is consistent with free for both
  (`H₁(Γ) = (ℤ/2)⁴`, `H₁(P̃) = ℤ³`, the free values); GAP (`round35_stable_cover.g`): both NOTFREE (a subgroup of
  `π₁(P̃)` of index 3 with abelianisation `ℤ⁷ ⊕ ℤ/2`, resp. of index 4 with `ℤ⁹ ⊕ ℤ/2`). So each is certified twice.
- R137's pruned graph at cap 12 (`V ≤ 12`, `tw ≤ 5`) was then searched **completely** with the final binary
  (`--ka5 4 --timelimit 1500`: status exhausted, 58,972 states, 33,508 classes with `tw ≤ 4` tested, 1,444 s). No
  class passed; stages `tw = 2`: 38 fail D₅, 369 fail A₅; `tw = 3`: 70 fail S₃; `tw = 4`: 27,550 fail S₃, 1,074 D₅,
  4,014 S₄, 356 A₅, **37 undecided** (A₅ at node limit 2·10⁸; S₃, D₅, S₄ at the free values; they include the 2
  above). All 37 are certified not free by GAP (`round35_stable_cover.g`: a subgroup of `π₁(P̃)` of index 3 (3
  classes) or 4 (34) with torsion or rank ≠ the free value); the integral index-2 test is consistent with free for
  all 37, so these are caught only at index 3–4 (lead 1). Codes and per-class GAP output:
  `results/round36_orbifold_searches.txt` (end). A₅ counts at 4·10⁹ nodes were not run for the 35 new ones (one
  certificate each).

---

## 5. Invariants (Q3)

No invariant separating a candidate's class from B³'s was found. This section records one proved structural result
about the hom-count tests (Proposition 5.2) and the constraints any separating invariant must meet.

### 5.1 Constraints

By Matveev (≥ 2 vertices) a 3-deformation invariant of special polyhedra is the same as a function invariant under
T^{±1} and N^{±1}. T preserves `O(P)` and `Γ(P)`; N acts by Proposition 2.1(a). Hence:
- (a) an invariant that factors through the orbifold, `I(P) = J(O(P))`, must take one value on all orbifolds of
  B³'s class: `J(B³) = J(cone RP²) = J(♮² cone RP²)` (Round 35 certified FREE members at `tw = 1, 2`; Theorem 1.3′
  identifies their orbifolds), and also on the orbifolds of the 66 non-free `tw = 2` members, whose Γ differ. So J must
  be blind to adding `cone(RP²)` summands and to the non-free orbifolds of B³'s class;
- (b) hom counts `|Hom(Γ, G)|`, and normalised counts `|Hom(Γ, G)|/(1 + i(G))^{tw}`, are not invariant: they vary
  inside B³'s class (e.g. `|Hom(Γ, S₃)| ∈ {16, 28}` at `tw = 2`, cap 4). The criterion is an *existence* statement
  over the class, not the value of an invariant;
- (c) equivariant cohomology of `(M̃, ι)`: by the localisation theorem `H^n_{ℤ/2}(M̃; F₂) ≅ H^n(Fix; F₂)` for large n,
  `Fix` = tw points, so it records `tw`, which N changes; the relative version `H^*_{ℤ/2}(M̃, Fix; F₂) ≅
  H^*(|O(P)|, cone points; F₂)` is determined by `H^*(P)` and `tw` (blind);
- (d) torsions of `M̃` twisted by representations of Γ are T-invariant (simple homotopy type of `(M̃, ι)` and of
  `O°`), but N changes `M̃` (`χ(M̃)` drops by `Δtw`) by re-routing the lifted cells through a new equivariant 1-handle
  (§2.2); I found no formula relating the torsions before and after N, so no invariant results;
- (e) the dihedral counts are homological (Proposition 5.2): they are F_p-Betti numbers of the `2^{tw} − 1` branched
  double covers, which N changes (it changes `tw` and the covers). This is the precise sense in which the "ℤ/2-
  equivariant versions of blind invariants" tried so far are not 3-deformation invariants;
- (f) T-invariants finer than the orbifold do exist (Theorem 3.1: King's state sums modulo the Biedenharn–Elliott
  ideal), but N moves between their values (e.g. B³'s class contains all four `tw = 1` T-classes of §3.2); imposing
  invariance under N and L̃ is exactly King's ideal `I^{AC}`; in every component Round 25 computed, the resulting
  invariant reduces to finitely many numerical state sums (round-25-kingtv Remark F).

### 5.2 Proposition 5.2: dihedral counts are double-cover homology

For a contractible special polyhedron P with twisted cells `f_1, …, f_k` and `J ⊆ {f_1, …, f_k}`, let `P_J` be the
double cover of P branched at the cone points (cell centres) of the cells in J, unbranched elsewhere, determined by
the homomorphism `φ_J: Γ → ℤ/2` with `φ_J(∂f_i) = [f_i ∈ J]` (so `P_{all} = P̃`).

**Proposition 5.2 (proved; computed check).** (1) `J ↦ φ_J` is a bijection from subsets of the twisted cells to
`Hom(Γ, ℤ/2)`. (2) For every odd prime p,
`|Hom(Γ, D_p)| = 1 + Σ_{J ≠ ∅} p^{|J| + h_J(p)}`, where `h_J(p) = dim H₂(P_J; F_p) ≥ 0`, and
`dim H₁(ker φ_J; F_p) = |J| − 1 + h_J(p)`. (3) Hence `|Hom(Γ, D_p)| ≥ (1 + p)^k`, with equality iff
`H₂(P_J; F_p) = 0` for all `J ≠ ∅`. (4) If `Γ ≅ (ℤ/2)^{*k}` then `H₁(ker φ_J; ℤ) ≅ ℤ^{|J|−1} ⊕ (ℤ/2)^{2(k−|J|)}` for all
`J ≠ ∅`.

*Proof.* (1) `H₁(Γ) = (ℤ/2)^k` and the classes of the `∂f_i` generate it (the `∂f_i` normally generate Γ, since
`Γ/⟨⟨∂f_i⟩⟩ = π₁(P) = 1`), so they form a basis and `φ` is determined by the values `φ(∂f_i)`, which are arbitrary.
(2) A homomorphism `ρ: Γ → D_p = ℤ/p ⋊ ℤ/2` lies over `φ = ρ mod ℤ/p`. Over `φ = 0` only the trivial one
(`H¹(Γ; ℤ/p) = 0`). Over `φ ≠ 0` they correspond to 1-cocycles `Z¹(Γ; ℤ/p_φ)` (ℤ/p with Γ acting through φ by ±1);
`B¹ ≅ ℤ/p` (no invariants, p odd), so their number is `p·|H¹(Γ; ℤ/p_φ)|`. By Shapiro's lemma and
`ℤ/p[Γ/ker φ] = ℤ/p ⊕ ℤ/p_φ` (2 invertible), `H¹(ker φ; ℤ/p) ≅ H¹(Γ; ℤ/p) ⊕ H¹(Γ; ℤ/p_φ) = H¹(Γ; ℤ/p_φ)`.
Topologically `ker φ_J = π₁^{orb}` of the double cover `O_J` of `O(P)`; its underlying space `|O_J|` is the branched
double cover of `|O(P)|` at the |J| cone points of J (there the local group maps onto ℤ/2, so the preimage is one
manifold point), and has `2(k − |J|)` cone points. Removing their cone neighbourhoods does not change `π₁`, and
re-coning does not change `F_p`-homology (`H̃_*(RP²; F_p) = 0`), so `H_*(ker φ_J; F_p)` in degree 1 and
`H_*(|O_J|; F_p) = H_*(O_J°; F_p)` agree. Now `|O_J| ↘ P_J` (lift the collapse `|O(P)| ↘ P` of round-35-stable
Lemma 1.2: the branch points lie in P and are never removed, so every elementary collapse lifts to two),
`χ(P_J) = 2χ(P) − |J| = 2 − |J|`, `H₀ = F_p`, and `H₃(|O_J|; F_p) = H₃(O_J°; F_p) = 0` (compact 3-manifold with
non-empty boundary), so `dim H₁ − dim H₂ = |J| − 1`. Summing over φ gives (2), and (3) follows. (4) Kurosh: `ker φ_J` contains two conjugates
of each factor `⟨t_i⟩` with `i ∉ J` and none of the others, and by the Euler characteristic
(`χ(ker φ_J) = 2(1 − k/2)`) its free part has rank `|J| − 1`. ∎

*Computed check (independent implementations).* `round36_orbifold_dncover.py` (Reidemeister–Schreier for the
`2^k − 1` index-2 kernels, rank mod p, Smith normal form) against `round36_orbifold_mm` (backtracking hom counts):
B³ cap 4 (2,104 classes with `tw ≤ 4`): all 2,104 exact S₃ counts and all 1,585 capped D₅ counts agree; C4 sample
(1,200 classes at cap 11, `tw = 2, 3, 4`): 1,200 / 400 agree; the inequality `dim H₁(ker φ_J; F_p) ≥ |J| − 1` held
in every case.

*Consequences.* (i) The S₃ and D₅ stages of the cascade test exactly `H₂(P_J; F₃) = H₂(P_J; F₅) = 0` for all J; they
can be replaced by polynomial-time linear algebra and extended to all odd primes and to ℤ at once via (4) — no node
limits, any `tw`. (ii) The integral test (4) is strictly stronger than the S₃/D₅/S₄ stages: it certifies 2 of
B³'s 592 cascade passes at `tw = 2` (cap 4) as not free (double covers with `H₁ = ℤ/2 ⊕ ℤ/14`, i.e. 7-torsion),
which is exactly Round 35's discrepancy "592 passes, 590 FREE by GAP", now explained independently; and it certifies
106 of the 182 candidate passes of §4.3. (iii) For `k ≥ 1`, `|Hom(Γ, S₃)| ≥ 4^k` for every contractible special
polyhedron (observed throughout Round 35 and here; now proved).

---

## 6. Reproduction

Scratch `S`; inputs copied from Round 35's scratch (`b3.txt` = Bing, Abalone; `spines.txt` = C4 etc.; `small.txt` =
R137small, V20a/b/csmall, U18asmall, V22small, F8small; `r107s.txt` = R107small; `e562.txt` = E562small; all are the
reduced spines of results/round33_stable_spines_small.json and results/round34_e562_spine.json in slot encoding).

```
cd $S
g++ -O2 -march=native -std=c++17 -I $REPO/experiments -o orbmm $REPO/experiments/round36_orbifold_mm.cpp
g++ -O2 -march=native -std=c++17 -o mm35 $REPO/experiments/round35_stable_mm.cpp
# §2: move rules and the Gamma(N_v P) formula (+ negative control)
./orbmm nstudy b3.txt Bing --depth 2 --formula S3D5 [--negctl 2]
./orbmm nstudy spines.txt C4 --depth 0 --formula S3D5 [--negctl 1|2]      # also r107s.txt R107small, small.txt R137small, V20csmall
./orbmm nstudy spines.txt C4 --depth 1 --formula none                    # rules only, larger sample
# §3: T-classes of B^3's component at cap 4
./mm35 search b3.txt Bing 4 T,Tinv,N,Ninv --dumptw 5 --dumpfile b3cap4.lt
./orbmm orbsearch b3.txt Bing 4 T,Tinv,N,Ninv --orbtw 4 --out b3cap4_pass.lt     # cascade passes at cap 4
python3 -B $REPO/experiments/round36_orbifold_tclass.py ./mm35 b3cap4.lt 7 --tw 1 --scratch tc --reps tc_b3_tw1_reps.lt
python3 -B $REPO/experiments/round36_orbifold_tclass.py ./mm35 b3cap4.lt 6 --tw 1 --scratch tc --members tc_b3_tw1_members.txt
python3 -B $REPO/experiments/round36_orbifold_tclass.py ./mm35 b3cap4.lt 6 --tw 2 --scratch tc --pass b3cap4_pass.lt \
        --members tc_b3_tw2_members.txt
# §3.2: King's tv~_{2,1} modulo the Biedenharn-Elliott ideal (needs Singular)
awk '$1==0' b3cap4.lt > b3_tw0.lt; awk '$1==1' b3cap4.lt > b3_tw1.lt
python3 -B $REPO/experiments/round36_orbifold_tvtclass.py b3_tw0.lt
python3 -B $REPO/experiments/round36_orbifold_tvtclass.py b3_tw1.lt
python3 -B $REPO/experiments/round36_orbifold_tvtclass.py tc_b3_tw1_members.txt --members
python3 -B $REPO/experiments/round36_orbifold_tvtclass.py tc_b3_tw2_members.txt --members --pass b3_tw2_free.lt
#   (b3_tw2_free.lt = the tw = 2 lines of b3cap4_pass.lt minus the 2 that dncover --integral certifies non-free)
#   |Gamma| of the tw = 1 representatives: round35_stable_cover.py --gap on them, then GAP Size(F/rels) per record
# §3.2 Candidates: tw = 2 dumps without the cascade, normal forms, comparison with B^3, GAP fingerprints
./mm35 search r107s.txt R107small 13 T,Tinv,N,Ninv --maxtw 5 --dumptw 2 --dumpfile r107_tw2.lt --timelimit 120
./mm35 search small.txt R137small 12 T,Tinv,N,Ninv --maxtw 5 --dumptw 2 --dumpfile r137_tw2.lt --timelimit 60
./mm35 search spines.txt C4 12 T,Tinv,N,Ninv --maxtw 5 --dumptw 2 --dumpfile c4_tw2.lt --timelimit 60
awk '$2<=12' r107_tw2.lt > r107_tw2_v12.lt; awk '$2<=11' c4_tw2.lt > c4_tw2_v11.lt
python3 -B $REPO/experiments/round36_orbifold_tvtclass.py r107_tw2_v12.lt --out tv_r107.txt   # same for r137_tw2.lt, c4_tw2_v11.lt
python3 -B $REPO/experiments/round36_orbifold_nfcompare.py $REPO/results/round36_orbifold_tvtclass.txt tv_r107.txt
./orbmm orbtest r107_tw2_v12.lt --orbtw 4                                       # cascade stages of the dumped classes
python3 -B $REPO/experiments/round35_stable_cover.py shared12.lt --tw 2 --n "" --gap shared12.g   # the R107/C4 shared-NF classes
gap -q -o 2g <<< 'Read("shared12.g"); IDX:=4; Read("'$REPO'/experiments/round36_orbifold_fp.g");'
# §4: searches (about 50 minutes, sequential), then certification of the passes
nice -n 10 bash -c 'ulimit -v 3000000; bash $REPO/experiments/round36_orbifold_runs.sh ./orbmm . runs > runs/log.txt'
cat runs/*_pass.lt > allpass.lt
python3 -B $REPO/experiments/round36_orbifold_dncover.py allpass.lt --primes 3,5,7,11,13 --integral --verbose
./orbmm orbtest allpass.lt --orbtw 4 --ka5 4 --maxnodes 4000000000
./orbmm orbanneal small.txt V22small 17 T,Tinv,N,Ninv,L,Linv --temp 0.8 --lam 0.5 --seed 367 --timelimit 200 \
        --orbtw 4 --ka5 4 --out v22_pass.lt                                    # and --seed 366 --timelimit 240
./orbmm orbsearch small.txt R137small 12 T,Tinv,N,Ninv --maxtw 5 --orbtw 4 --ka5 4 --timelimit 240 \
        --maxstates 6000000 --out r137u2.lt                                   # §4.4 rerun; then dncover/orbtest/GAP on r137u2.lt
#   complete run: the same with --timelimit 1500 --out r137full.lt (exhausted, about 25 min); then
#   round35_stable_cover.py r137full.lt --tw 4 --n "" --gap r137full.g and GAP with round35_stable_cover.g as above
python3 -B $REPO/experiments/round35_stable_cover.py runs/r107_c13_t5_pass.lt --tw 4 --n "" --gap r107p.g
gap -q -o 2g <<< 'OUTNAME:="r107p.res"; Read("r107p.g"); Read("'$REPO'/experiments/round35_stable_cover.g");'
# §5: Proposition 5.2 against the backtracking counts
./orbmm orbtest b3cap4.lt --orbtw 4 --ka5 3 > b3cap4_orbtest.txt
python3 -B $REPO/experiments/round36_orbifold_dncover.py b3cap4.lt --primes 3,5 --check b3cap4_orbtest.txt
python3 -B $REPO/experiments/round36_orbifold_dncover.py b3cap4_pass.lt --primes 3 --integral --verbose
```

## 7. Files written

- `research/round-36-orbifold.md` — this report.
- `experiments/round36_orbifold_mm.cpp` — orbifold-criterion search engine (orbsearch, orbanneal, orbtest, nstudy) on
  top of Round 35's engine.
- `experiments/round36_orbifold_runs.sh` — the run sequence of §4.2.
- `experiments/round36_orbifold_tclass.py` — T-classes (§3).
- `experiments/round36_orbifold_dncover.py` — Proposition 5.2: dihedral counts from double covers, integral
  index-2 non-freeness certificates.
- `experiments/round36_orbifold_tvtclass.py` — King's state sum modulo the Biedenharn–Elliott ideal as a T-invariant
  (Theorem 3.1).
- `experiments/round36_orbifold_nfcompare.py` — compares candidates' normal forms with B³'s (§3.2, Candidates).
- `experiments/round36_orbifold_fp.g` — GAP low-index fingerprint of Γ (§3.2, Candidates).
- `results/round36_orbifold_searches.txt` — logs and stage histograms of §4.2, verdicts of §4.3.
- `results/round36_orbifold_passes.txt` — the 182 passes (181 classes) of §4.3 (codes) with their certificates.
- `results/round36_orbifold_moves.txt` — nstudy outputs (§2).
- `results/round36_orbifold_tclasses.txt` — T-class outputs (§3.1).
- `results/round36_orbifold_tvtclass.txt` — normal forms and checks of Theorem 3.1 (§3.2).
- `results/round36_orbifold_dncover.txt` — checks of Proposition 5.2 (§5).

No Lean files and no certificates (nothing was eliminated).

## 8. Leads for Round 37

1. **Replace the hom-count cascade by exact homological and low-index tests and push to higher `tw`.** By
   Proposition 5.2 the S₃/D₅ stages are linear algebra on the `2^{tw} − 1` double covers; the integral test (4) is
   stronger (it caught 7-, 11- and 13-torsion that S₃/D₅/S₄ missed), and index-4 kernels (Γ → (ℤ/2)², Γ → S₃,
   Γ → D₄) are the next layer (GAP's certificates were mostly at index 4). This removes node limits and makes
   `tw = 5–8` testable, which V22 (start `tw = 7`) and E562 (start `tw = 8`) need; here they were only annealed. Then
   run long anneals/descents on all candidates with a non-freeness score (e.g. `Σ_J h_J` over primes) as the energy
   instead of `tw`.
2. **T-classes as the finer invariant (after Theorem 3.1).** Label the T-classes of B³'s class at `tw = 1, 2, 3` by
   their Biedenharn–Elliott normal forms (and by other colour sets), and record which of these T-classes the
   candidates' classes reach (at a given cap the candidates' tw = 1, 2 members, when they exist, can be compared
   directly). First data (§3.2, Candidates): none of the 65 normal forms of R107's, R137's and C4's `tw = 2`
   samples occurs among B³'s cap-4 ones; the next step is B³'s `tw = 2` classes at caps 5–6 (does any candidate
   normal form appear there, and with the same Γ? then a T-path search between the two is an elimination
   attempt). A structural reason why a candidate's class avoids every T-class of B³'s class with free Γ would be
   the shape of a separation; conversely the N-moves between B³'s four `tw = 1` T-classes (they are all in one
   3-deformation class) show what such a reason has to survive.
3. **The A₅-structure of the R107/R137/V20a regions.** Most `tw = 2` members met there (4,349 of 4,589 in the
   cascade runs; all of them in the R107 and V20a runs) admit epimorphisms `Γ ↠ A₅` (§4.3). Determine whether this persists along whole classes (e.g. an obstruction built from
   `Hom(Γ(P), A₅)` and the effect of Proposition 2.1(a) on it: N adds an involution y and inserts it in the cells
   through the sheets c, d), and compare with the 5 such members of B³'s class at cap 4 and their N-neighbours.
