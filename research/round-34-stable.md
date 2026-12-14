# Round 34 — `stable` track: twisted cells, equivariantisation, rank-6 state sums

**No disproof is claimed.** Nothing here separates a candidate from B³ in the stable (3-deformation)
sense, and nothing eliminates a candidate.

Labels: **proved** (argument written here), **computed** (command + independent second check),
**conjectured**, **heuristic**, **external**, **open**. Scratch directory used below:
`S=/tmp/claude-0/s/481689775154/scratchpad/stable34` (inputs there can be regenerated, see §6).

## Summary

1. **Twisted cells (Q1).** The twist cochain is a coboundary. Write `H(P)` for the 3-dimensional handlebody
   that thickens the singular graph `S(P)`. Then `tw = δ w₁(H(P))`: a 2-cell is twisted iff its attaching
   curve reverses the orientation of `H(P)` (**proved**, Lemma 1.1; the slot encoding agrees on all 45,108
   classes of three exhaustive components and on 4 spines, **computed**). Consequences: `[tw] = 0` in
   `H²(P;F₂)` for every special polyhedron. For contractible `P` the twist cochain and `w₁(H(P))` determine
   each other, and `tw = 0` iff `P` is a spine of a 3-manifold (**proved**). So every mod-2 cohomological
   candidate vanishes. The branched orientation double cover and the capped boundary surface carry only the
   number `tw` (**proved** / **computed**). T keeps `tw` (**proved**). N changes it by an odd amount and L̃
   by an even one (**computed**). No 3-deformation invariant bounding `tw` from below was found. §1 lists
   why the natural candidates fail.

   **New computed lead (§1.7):** look beyond homology, at `π₁(P̃)` of the classes with `tw = 2`.
   - In the B³ component, every class tested with torsion-free cyclic covers has `π₁(P̃) ≅ ℤ` (Tietze, 60
     of 60); its thickening is then a solid torus.
   - In C4's component (cap 10), none of the 168 classes with `tw = 2` has `π₁(P̃) ≅ ℤ` (torsion in a
     cyclic cover).
   - In R107small's component (cap 12), all 941 classes with `tw = 2` have torsion-free 2- and 3-fold
     cyclic covers. Yet `π₁(P̃)` maps onto A₅ in all 345 classes tested (13 epimorphism classes each), so
     `π₁(P̃) ≠ ℤ` for those.

   A heuristic sketch (§1.6) suggests that a class containing a `tw = 2` polyhedron with `π₁(P̃) = ℤ` (or a
   `tw = 1` polyhedron with simply connected `P̃`) is stably trivial.
2. **Equivariantisation (Q2), answered.** Theorem 2.1 (**proved**; the last step is an exact finite check):
   for every connected special polyhedron X,
   `Z_new(X) = ½ · 2^{−χ(X)} · Σ_{a ∈ H¹(X;F₂)} Z_Fib5(X̃_a)`,
   where `Z_new` is Round 33's r5p5 solution on (Fib⊠Fib)^{ℤ/2} (all 64 chart points) and `X̃_a` is the
   double cover. The proof builds, from Fib5 alone, an explicit King datum `V_orb` whose state sum is the
   right-hand side. All 64 chart points are triad sign-gauge transforms of `V_orb`. Independent check:
   `V_orb = new = RHS` on all 5,288 test polyhedra (145 with `H¹ ≠ 0`), with two readings, and `V_orb`
   satisfies King's equations on all templates. Corollary: if `H¹(X;F₂) = 0` then
   `Z_new = 2^{−1−χ}·Z_Fib5²`, so `Z_new = ¼·Z_Fib5²` on contractible X. Round 33's `c^χ` with `c = ¼` holds
   only at `χ = 1`. A cover sum of any King solution over principal G-bundles is a 3-deformation invariant
   that reduces to `Z_A(X)^{|G|}/|G|` on simply connected X (**proved**). So equivariantisations that
   localise to cover sums are blind on contractible polyhedra whenever the parent solution is. That this
   holds for every equivariantisation is **conjectured**.
3. **Rank-6 state sums (Q3).** Two independent enumerators (C++ and Python) find the same 3, 6, 10 and
   **20** multiplicity-free, commutative, self-dual fusion rings of ranks 3, 4, 5 and 6 (ranks 3–5 also
   agree with Round 32). Among the 20 rank-6 rings, 12 are non-product, ungraded and carry a dimension-0
   function (determinant criterion). King charts with a strict unit and t free were run at the primes that
   ramify in the field of FP dimensions: ring 9/p3, ring 2/p13, ring 3/p13, ring 11/p7, ring 8/p37,
   ring 5/p229 and ring 6 (Ver₁₂⁺)/p3 with dims (1,1,2,2,1,2). **Every one is the unit ideal**, so there is no King solution for any
   t-pattern (**computed**). Six of them have Gröbner certificates re-verified in pure Python; the Ver₁₂⁺
   one has six terms. The one chart that stays **open** is Ver₁₂⁺ at p = 3 with the reduced FP dimensions
   (1,2,2,1,1,1): 28 of its 32 t-patterns are unit ideals and 4 are open (§3.5). No new state sum appeared.
4. **R137small at cap 12 (Q4).** Exhaustive: 5,120,029 classes, least V = 9 (the start), least `tw` = 2.
   This is a **computed bound**, not an elimination. The exhaustive candidate components (C4 cap 10–11,
   R107small cap 12, R137small cap 12) never contain a polyhedron with `tw ≤ 1`. The B³ component at cap 4
   has 254 classes with `tw = 1` (§1.6).

---

## 1. Twisted cells (Q1)

### 1.1 Setting

Let P be a special polyhedron with V vertices, E = 2V edges (the singular graph `S(P)`) and F 2-cells, so
`χ(P) = F − V`. It has a CW structure with these cells: each 2-cell is attached along a closed path in
`S(P)`. Let `H(P)` be the regular neighbourhood of `S(P)`: one 3-ball `B_v` per vertex and one 1-handle per
edge. It is a 3-dimensional handlebody, possibly non-orientable. `P ∩ ∂H(P)` is a disjoint union of simple
closed curves `γ_f`, one per 2-cell.

In the slot encoding (Rounds 25/33), `B_v` has four slots (the edge-ends at v). The 2-cells near v are the
cones over the six arcs of a tetrahedron with vertices 0, 1, 2, 3. A half-edge `h = (v, s)` is glued to
`(v′, s′)` by the bijection `φ_h: {0,1,2,3} → {0,1,2,3}`, `s ↦ s′`, `t ↦ perm[h][t]`. A 2-cell f is
**twisted** iff a side of f, carried around `∂f` by the side transport, comes back reversed. Equivalently,
the band neighbourhood of `γ_f` in `∂H(P)` is a Möbius band (the two sides of f near `∂f` are the two sides
of `γ_f` in `∂H(P)`).

### 1.2 The twist cochain is `δw₁` (Lemma 1.1)

Define `w ∈ C¹(S(P);F₂)` by `w(e) = 1` iff `φ_e` is an **even** permutation. Orient every `B_v` by its slot
order 0123.

**Lemma 1.1 (proved).** `w` is the orientation character `w₁(H(P))`, and for every 2-cell f,
`tw(f) = Σ_{e ∈ ∂f} w(e) (mod 2)`, counted with multiplicity. In other words `tw = δw` in `C²(P;F₂)`.

*Proof.* (a) The rotation group A₄ of the oriented tetrahedron acts transitively on the slots, and the
stabiliser of a slot s acts on the other three slots by 3-cycles. So on the oriented sphere `∂B_v` the three
sheets leave s in the cyclic order `(t₁, t₂, t₃)` for which `(s, t₁, t₂, t₃)` is even (with one global
convention). A 1-handle glued along disks around s and s′ extends the orientations iff the gluing reverses
the boundary orientation, that is, iff it reverses the cyclic order of the three sheets, that is, iff
`φ_e` is odd. So `w₁(H(P))(e) = [φ_e even] = w(e)`. (b) `γ_f ⊂ ∂H(P)`. The outward normal identifies the
local orientations of `∂H` with those of `H`. So the band neighbourhood of `γ_f` in `∂H` is a Möbius band iff
`γ_f` reverses the orientation of `H`, iff `⟨w₁(H), γ_f⟩ = Σ_{e ∈ ∂f} w(e) = 1`. ∎

*Computed check.* `experiments/round34_stable_twist.py` compares the side-transport bit of the slot encoding
with `δw`:

- spines C4, R107, R137, F4ctl;
- every class of three components: B³ cap 4 (2,207), C4 cap 10 (16,422), R107small cap 12 (26,479).

There are 0 violations. In 109 classes both `[φ even]` and `[φ odd]` fit: there every 2-cell has even
length, and the two cochains differ by `δ𝟙(f) = |∂f| mod 2`. In all other classes only the "even"
convention fits, as the proof predicts. Results: `results/round34_stable_twist.json`.

**Corollary 1.2 (proved).**

- (a) `[tw] = 0 ∈ H²(P;F₂)` for every special polyhedron.
- (b) `tw ≡ #{e : w(e) = 1} (mod 2)`, because each edge lies on three 2-cell sides. Re-orienting one ball
  flips w on its 4 edge-ends, so this parity depends on P alone.
- (c) If `H¹(P;F₂) = H²(P;F₂) = 0` (for example, P contractible), then
  `δ: H¹(S(P);F₂) = C¹/δC⁰ → C²(P;F₂)` is an isomorphism. So the twist cochain and `w₁(H(P))` determine each
  other, and `tw = 0` ⇔ `H(P)` is orientable ⇔ P is the spine of a 3-manifold (for contractible P, of a
  homotopy ball, hence of B³).

Part (c) restates Round 33's Prop 2.1 (stable AC-triviality ⇔ the class contains an untwisted polyhedron):
the question is whether the 3-deformation class contains a polyhedron whose singular-graph thickening is
orientable. A lower bound for `tw` over the class is therefore a lower bound for `|δ w₁(H(P))|` that survives
3-deformations.

### 1.3 Moves (Prop 1.3)

**T and T⁻¹ preserve `tw` (proved).** The move is supported in a 3-ball, where everything is orientable.
Every surviving 2-cell keeps its value `⟨w₁, γ_f⟩`, and the new triangle lies in the ball.

**N, N⁻¹, L̃, L̃⁻¹ (computed).** Sample: 65 random classes from B³ cap 4 and C4 cap 10, plus C4 itself, with
all their neighbours. Script: `experiments/round34_stable_movetw.py`, output
`results/round34_stable_movetw.txt`. Changes of `tw`:

| move | changes of `tw` (number of neighbours) |
|---|---|
| T | 0 (733) |
| T⁻¹ | 0 (19) |
| N | −5 (9), −3 (76), −1 (390), +1 (467), +3 (239), +5 (18) |
| N⁻¹ | −5 (2), −3 (16), −1 (21), +1 (11), +3 (2) |
| L̃ | 0 (1264), +2 (1157) |
| L̃⁻¹ | −2 (1), 0 (3) |

N always changes the parity of `tw`, so neither `tw mod 2` nor the parity in Cor 1.2(b) is a 3-deformation
invariant.

### 1.4 Branched orientation double cover (Prop 1.4)

Define `P̃` with vertices `(v, ε)`, `ε ∈ F₂`, gluing `(v, ε, s)` to `(v′, ε + w(e), s′)` by `φ_e`. Its
singular-graph thickening is the orientation double cover of `H(P)`. Over an untwisted 2-cell lie two
2-cells; over a twisted one lies one 2-cell of double length. So `P̃ → P` is a double cover branched at one
point of each twisted 2-cell.

**Proved:** `P̃` is untwisted, and `χ(P̃) = 2χ(P) − tw`. The deck involution `ι` has `tw` isolated fixed
points.

**Computed:** for every class of the three components and the spines, `H₁(P̃;ℤ) = ℤ^{tw−1}` (no torsion) and
`H₂(P̃) = 0`; for `tw = 0`, `P̃` has two components. Smith normal form in `round34_stable_twist.py`;
histogram in `results/round34_stable_twist.json`. Here `tw` ranges over 0..5 (B³), 2..11 (C4) and 2..12
(R107small).

So for `tw ≥ 1` the oriented thickening `M̃(P)` of `P̃` is a ℤ-homology handlebody of genus `tw − 1`
(connected boundary, since `b₂ = 0`), with an orientation-reversing involution that has `tw` isolated fixed
points (**computed** homology + standard 3-manifold topology). Its homology
carries no information beyond `tw`.

### 1.5 Capped boundary surface (proved)

Let `M_u = H(P) ∪` (3-dimensional 2-handles along the annular neighbourhoods of the untwisted `γ_f`), and
`P_u = S(P) ∪` (untwisted 2-cells). Assume P is contractible.

- From the pair `(P, P_u)`: `H²(P_u;F₂) = 0`. So `H₁(M_u, ∂M_u;F₂) ≅ H²(M_u;F₂) = 0`, and `∂M_u` is
  connected.
- `χ(∂M_u) = 2χ(M_u) = 2(χ(P) − tw) = 2 − 2tw`.
- The twisted `γ_f` have Möbius-band neighbourhoods in `∂M_u`. Replacing these by disks gives a closed
  connected surface `F(P)` with `χ(F(P)) = 2 − tw`, and `∂M_u = F(P) # tw·RP²`.

Again only `tw` is visible.

### 1.6 Why the natural candidates vanish (proved unless marked)

1. **ℤ/2 classes built from twisting.** `[tw] = 0` (Cor 1.2a). `w₁(H(P))` lives on `S(P)`, which is not an
   invariant of the 3-deformation class, and its image in `H¹(P;F₂) = 0` vanishes.
2. **Stiefel–Whitney classes.** Every 4- or 5-dimensional thickening W of a contractible P is contractible,
   so `w_i(W) ∈ H^i(W;F₂) = 0` for i > 0.
3. **Quadratic forms and 4-thickenings.** `H₂(W) = 0`, so the intersection form is empty. `∂W` is a homology
   sphere bounding a contractible manifold, so its homology-cobordism invariants vanish (Rokhlin μ, d,
   …). Other invariants of `∂W` depend on the thickening, and 3-deformations do not preserve it
   (**heuristic** for "nothing else survives").
4. **Covers and surfaces.** These are determined by `tw` (§1.4–1.5).
5. **Local invariants.** These are King state sums, covered in §2–3.

**Remark (heuristic, proof sketch only, not checked).** Suppose `tw(P) = 1` and `P̃` is simply connected.
Then `M̃(P)` is a 3-ball, and `ι` is an involution with one isolated fixed point. By Livesay's theorem on the
double this involution is standard, so `M̃/ι = cone(RP²)`. This space collapses onto P (equivariant regular
neighbourhood) and onto a point, so P would 3-deform to a point. Then, in a component without a B³-spine,
every polyhedron with `tw = 1` would have a non-simply-connected homology-ball cover `P̃`. In the exhaustive
candidate components, `tw ≥ 2` throughout (§4); the B³ component at cap 4 has 254 classes with `tw = 1`.

The same sketch for `tw = 2`: if `π₁(P̃) ≅ ℤ`, then `M̃(P)` is a solid torus. If `ι` is the standard
orientation-reversing involution with two fixed points, `(θ, z) ↦ (−θ, −z)`, then `M̃/ι` is a disk bundle
over an arc with two folded end fibres. It collapses onto its core arc, so again P would 3-deform to a
point. In general, a class containing a P whose `M̃(P)` is a handlebody with a standard involution should be
stably trivial (**heuristic**).

### 1.7 Beyond homology: `π₁` of the cover at `tw = 2` (computed; lead)

For `tw(P) = 2`, `P̃` is untwisted with `H₁(P̃) = ℤ`, so `M̃(P)` is a homology solid torus.
`experiments/round34_stable_alex.py` takes the generator of `H¹(P̃;ℤ)`, builds the n-fold cyclic covers of
`P̃`, and computes their `H₁` by Smith normal form. The torsion is `|Π_{ζⁿ=1, ζ≠1} Δ(ζ)|` for the Alexander
polynomial Δ. Nonzero torsion implies `π₁(P̃) ≇ ℤ`. With `--gap` it writes presentations of `π₁(P̃)`;
GAP's `SimplifiedFpGroup` then decides `≅ ℤ` (one generator, no relator), and `GQuotients` finds
non-abelian quotients, which prove `≇ ℤ`. Results: `results/round34_stable_alex.txt`.

| component | classes with `tw = 2` | cyclic-cover torsion (n = 2, 3, (4), 5) | `π₁(P̃)` |
|---|---|---|---|
| B³, cap 4 | 656 | none in 595; ℤ/3², ℤ/5² or ℤ/7² at n = 2 in 61 | ≅ ℤ in 60 of 60 tested torsion-free classes (Tietze) |
| C4, cap 10 | 168 | **torsion in every class**: ℤ/5² at n=2 (116), (ℤ/2)⁴ at n=3 (43), ℤ/3² at n=2 (9) | **≇ ℤ in all 168** |
| R107small, cap 12 | 941 | none at n = 2, 3 (all 941); none at n = 5 (first 300) | not simplified to ℤ (60 tested); low index ≤ 3 inconclusive; **an A₅ quotient (13 classes of epimorphisms) in all 345 classes tested (the first 345 in dump order) and a PSL(2,7) quotient in the first 10, hence ≇ ℤ for these 345** |

So in both candidate components every tested class with `tw = 2` has `M̃(P)` different from a solid torus:
for C4 by torsion in all 168 classes, for R107small by an A₅ quotient in 345 of 345 tested (the other 596 were not tested). The R107small
covers look like complements of knots with Alexander polynomial 1. In the B³ component, solid tori are
common. This is **not** an invariant: it is a statement about the members of a component below a cap, and
B³'s component also contains classes with `tw = 2` and `π₁(P̃) ≠ ℤ` (the 61 with torsion). It is consistent
with the heuristic of §1.6 and suggests lead 1 of §8.

---

## 2. Equivariantisation (Q2)

### 2.1 Statement

`A = Fib5` is Round 27's two-label King solution over F₂₅ (`fib5_point`: `w = (2,1)`, `t = (1,−1)`).
`Z_new` is the King state sum of Round 33's r5p5 solution on (Fib⊠Fib)^{ℤ/2}, with labels
`0 = (00,+)`, `4 = (00,−)`, `2 = (11,+)`, `3 = (11,−)`, `1 = {01,10}`. For a connected special polyhedron X
and `a ∈ H¹(X;F₂)`, `X̃_a` is the double cover (`X̃_0 = X ⊔ X`, so `Z_A(X̃_0) = Z_A(X)²`).

**Theorem 2.1 (proved; the last step is an exact finite computation).**
`Z_new(X) = ½ · 2^{−χ(X)} · Σ_{a ∈ H¹(X;F₂)} Z_A(X̃_a)`.

### 2.2 Proof

Use the CW structure of X with cells `S(X)` and the 2-cells. A cocycle `α ∈ Z¹ ⊂ C¹ = F₂^E` (`α(∂f) = 0`)
defines `X̃_α` with cells `(v,s)`, `(e,s)`, `(f,s)`. The 2-cell `(f, s′)` meets vertex `(v, s)` at corner κ iff
`s′ = s + τ_α(κ)`, where `τ_α(κ)` is the sum of α along `∂f` from its start corner to κ. Lifts of twisted
2-cells are twisted. Since `|B¹| = 2^{V−1}`,

`Σ_{a ∈ H¹} Z_A(X̃_a) = 2^{1−V} Σ_{α ∈ Z¹} Z_A(X̃_α)`.

**Step 1 (2-cell states).** A state of `X̃_α` gives each 2-cell f a pair `(x_f, y_f)` (colours of its two
lifts). Call f *fixed* if `x_f = y_f` (colour 00 or 11) and *free* otherwise. For a free 2-cell, put
`ρ_f(κ) = x_f + τ_α(κ)`: vertex sheet ε then sees colour `ε + ρ_f(κ)` at corner κ. The pair
(state of f, α along `∂f`) corresponds one-to-one to `ρ_f` on the corners of f with
`ρ_f(κ₂) − ρ_f(κ₁) = α(e)` along each edge of `∂f`. Twist factors: a fixed 2-cell has `t(x)² = 1`; a free one
has `t(0)t(1) = −1` per twist.

**Step 2 (relaxing the cocycle condition).** The weight of a fixed 2-cell does not depend on how its lifts
are labelled, so it is defined for every `α ∈ C¹`. Write `Σ_{α ∈ Z¹} = Σ_{α ∈ C¹} Π_f [α(∂f) = 0]`. For free
2-cells the condition is built into `ρ_f`. For fixed 2-cells insert
`[α(∂f) = 0] = ½ Σ_{β_f ∈ F₂} (−1)^{β_f α(∂f)}`. A fixed 2-cell then becomes one of the labels
`(c, β) ∈ {00,11} × F₂`, that is, 0, 4, 2, 3, each with a factor ½. A free 2-cell becomes label 1.

**Step 3 (summing out α edge by edge).** Fibonacci admissibility of both vertex sheets forces, at a node
(edge-end) with free sides:

- fixed colour 0 and two free sides: equal ρ;
- fixed colour 1 and two free sides: opposite ρ;
- three free sides: all ρ equal.

So all free sides of an edge give the same ρ-difference. Then:

- If e has a free side, α(e) is forced, equal to that difference `ζ_e`, and contributes `(−1)^{ζ_e B_e}`
  with `B_e = Σ` of β over the fixed sides.
- If all sides of e are fixed, α(e) is free and gives `2[B_e = 0]`, that is, `√2` and a β-parity rule at
  each of the two nodes.

The ρ-values at different corners are now independent variables.

**Step 4 (localising the signs).** `(−1)^{ζ_e B_e} = (−1)^{B_e ρ_g(κ₁)} (−1)^{B_e ρ_g(κ₂)}` for a free side
g, which is a product of node factors whenever g is determined locally. Cases:

- e has one free side (fixed sides 2 or 3): g is unique.
- Sides (4, 1, 1): both free sides have the same ρ.
- Sides (3, 1, 1), i.e. fixed colour 11 with `β = 1`: the free sides have opposite ρ. At each node take as
  reference the free side with `ρ = 0`, so the node factor is +1. The product over the two ends is then
  `(−1)^{μ_e}`, with `μ_e = [the two references are different sheets of e]`.

At every other node of a 3-labelled 2-cell f, the reference is the other side with the smaller label. That
label is the same at both ends of e, so `μ_e = 0` there. Transport a side once around `∂f` and count
reference switches at corners (`μ_κ`, which is local to the vertex) and along edges (`μ_e`). This gives
`Σ_{e ∈ ∂f} μ_e ≡ tw(f) + Σ_{κ ∈ f} μ_κ`. So a 3-labelled 2-cell carries the twist factor
`t_orb(3) = −t_{A⊠A}(11) = −1`, plus local corner signs that go into `V_orb`.

**Step 5 (normalisation).** `½ · 2^{−χ} · 2^{1−V} = 2^{−F}` puts ½ on every 2-cell. Result:
`w_orb(l) = ¼ · w_A(c₁) w_A(c₂) · (2 if l = 1)` = `(1, 1, −1, −1, 1)`, `t_orb = (1, −1, 1, −1, 1)`, and

`V_orb(l) = (√2)^{#all-fixed nodes} · [β even at all-fixed nodes] · Σ_{z ∈ F₂^{free arcs}} V_A(c¹) V_A(c²) · (−1)^{local signs}`.

The code is `experiments/round34_stable_orbpoint.py:v_orb`; the comments there spell out the sign rules.
Steps 1–5 prove `RHS(X) = Z_orb(X)` for every connected X. Only the Fibonacci fusion rules of A are used.

**Step 6 (exact computation).** Every one of the 64 chart points satisfies
`V_new(col) = V_orb(col) · Π_nodes h(node triad)` for some `h: supported triads → {±1}`. The system was
solved over F₂ for each point. Such a gauge preserves all state sums, because both ends of an edge carry the
same triad. Result: 64/64 (`results/round34_stable_orbpoint_gauge.txt`). Hence `Z_new = Z_orb = RHS`. ∎

### 2.3 Independent checks (computed)

- **Cover sum against the chart points.** `experiments/round34_stable_orbifold.py` enumerates `H¹(X;F₂)` and
  builds the double covers. It compares `RHS` with Round 33's chart points 0, 1, 40 and 63 on all 5,288
  polyhedra of Round 27's test set plus enumerations (5,143 with `H¹ = 0`, 145 with `H¹ ≠ 0`; covers checked
  to have doubled V, F, χ and `tw`). Result: 5,288/5,288 agree, and the two readings (VE on SP arcs,
  FacePairing) agree (`results/round34_stable_orbifold.{txt,json}`, 70 s). Round 33's normalisation `c^χ`
  with `c = ¼` (`--norm c4`) fails on 78 of the 145 polyhedra with `H¹ ≠ 0`.
- **`V_orb` as a King solution.** It has 78 non-zero classes and is S₄-symmetric (0 violations). King's U,
  T1 and L̃ equations hold on all 3·15,625 templates, and T on 20,000 random instances (0 violations).
  `Z_orb = Z_new = RHS` on all 5,288 polyhedra, with both readings (`results/round34_stable_orbpoint.txt`,
  59 s).

### 2.4 Consequences

- **Corollary 2.2 (proved).** If `H¹(X;F₂) = 0`, then `Z_new(X) = 2^{−1−χ(X)} Z_Fib5(X)²`. For χ = 1
  (all candidates and their spines), `Z_new = ¼ Z_Fib5² = −Z_Fib5²` in F₂₅. So `Z_new` separates a
  contractible X from B³ only if Fib5 does (up to sign). Round 33's observation that `Z_new` takes the B³
  value on all 8 candidates is explained.
- **Proposition 2.3 (proved).** Let A be any King solution and G a finite group. Then
  `X ↦ Σ_{[P → X]} Z_A(P)/|Aut P|`, summed over principal G-bundles with total space P, is invariant under
  T^{±1}, N^{±1} and L̃^{±1}. Each move is supported in a contractible region over which every bundle is
  trivial, so it lifts to |G| moves of P, and bundles correspond bijectively. On simply connected X the sum
  is `Z_A(X)^{|G|}/|G|`.
- **Answer to Q2.** Theorem 2.1 shows that the permutation orbifold of A⊠A is this cover sum for G = ℤ/2,
  rescaled by `½·2^{−χ}`. **Conjectured:** for G acting on a solution C by label symmetries, the state sum of
  C^G is `λ^χ Σ_P Z_C^{twisted}(X,P)/|Aut P|`; any extra cocycle data lives in positive-degree cohomology,
  which vanishes on contractible X. If so, no equivariantisation of a known blind solution can be non-blind
  on contractible polyhedra. The proof covers the permutation orbifold of any Fibonacci-type two-label
  solution.

---

## 3. New state sums beyond rank 5 (Q3)

### 3.1 Census (computed)

`experiments/round34_stable_rings6.cpp` enumerates multiplicity-free, commutative fusion rings with all
labels self-dual, by backtracking over triads up to relabelling. It checks associativity once all
participating triads are decided and also checks non-degeneracy.

Counts by rank 3/4/5/6: 3/6/10/20 (rank 6: 2,438,817 nodes, 1.2 s). Ranks 3–5 agree with Round 32's
`round32_stable_rings.py`.

**Second check:** `experiments/round34_stable_rings6_check.py` is an independent Python enumerator. It
differs in language and code path, and it uses Round 32's `canon_T`, `ring_N` and `associative`. It finds
3/6/10/20 rings at ranks 3–6 (rank 6: 4,875,174 nodes, 267 s), and the same 20 canonical rank-6 rings as
the C++ enumerator (`results/round34_stable_rings6_check.txt`).

`experiments/round34_stable_census6.py` then computes, for each ring:

- `det M` with `M = Σ N_a²`, and its primes;
- dimension functions mod p of global dimension 0 (Round 32's criterion);
- gradings;
- Frobenius–Perron dimensions;
- whether the ring is a product.

Results are in `results/round34_stable_rings6.txt` and `results/round34_stable_census6.json`.

| ring | FP dims | det M | dim-0 functions | remarks |
|---|---|---|---|---|
| 0 | (1, 4.148, 3.907, 3.439, 2.771, 1.942) | 13⁵ | p=13: (1,7,5,9,3,11) | Ver₁₃⁺ (known) |
| 1 | (1, 3.636, 2.916, 2.247, 1.802, 1.618) | 300125 | – | Fib⊠Ver₇⁺ (product) |
| 2, 3 | (1, (5+√13)/2, (3+√13)/2 ×4) | 767637 | p=3: (1,2,1,1,1,1); p=13: (1,9,8,8,8,8) | twin rings, Haagerup-type numbers |
| 4 | (1, 3.236, 2, 1.618, 1.618, 1) | 162000 | p=5: two | Fib⊠Rep(S₃) (product) |
| 5 | (1, 3.935, 3.935, 3.681, 2.935, 1) | 234496 | p=229: (1,79,79,50,78,1) | cubic field |
| 6 | (1, 2+√3, 2+√3, 1+√3, 1+√3, 1) | 248832 | p=3: (1,1,2,2,1,2), (1,2,2,1,1,1) | Ver₁₂⁺ = even part of SU(2)₁₀ |
| 7 | (1, 1+√6, 1+√6, 2, 2, 1) | 192000 | p=3: (1,1,1,2,2,1) | |
| 8 | (1, 3.170, 3.170, 2.709, 2.709, 1) | 303104 | p=37: (1,5,5,14,14,1) | |
| 9 | (1, 1+√3, 1+√3, 1, 1, 1) | 98304 | p=3: (1,1,1,1,1,1) | invertibles ℤ/2×ℤ/2 |
| 10 | (1, 1+√3, 1+√3, 1, 1+√3, 2) | 314928 | p=3: (1,1,1,1,1,2) | |
| 11 | (1, (1+√21)/2, 2, 2, (1+√21)/2, 1) | 210000 | p=3: (1,2,2,2,2,1); p=7: (1,4,2,2,4,1) | |
| 12 | Ver₇ | 153664 | p=7: two | graded, product |
| 13 | Rep(S₃)⊠ℤ/2 | 82944 | p=3: two | graded, product |
| 14, 16 | (1,2,1,2,2,2) | 236196 | p=3: (1,2,1,2,2,2) | character degrees of D₉ and (ℤ/3)²⋊ℤ/2 (heuristic identification) |
| 15 | (1, 2, 1, 1+√3 ×3) | 314928 | p=3: (1,2,1,1,1,1) | |
| 17 | Fib⊠Ising-type | 128000 | – | graded, product |
| 18 | (1,2,2,1,√5,√5) | 160000 | – | graded |
| 19 | Ising⊠ℤ/2-type | 65536 | – | graded, product |

The triads of each ring are in `results/round34_stable_census6.json`.

**Candidates for King charts** (non-product, ungraded, with a dimension-0 function): rings 2, 3, 5, 6, 7,
8, 9, 10, 11, 14, 15, 16. Rings 14 and 16 are group-type (Rep of order-18 groups), and their state sums are
expected to be Dijkgraaf–Witten-like, so they are a low priority. The interesting primes are those that
ramify in the field of FP dimensions: rings 2/3 at 13, ring 11 at 7 (and 3), ring 8 at 37, ring 5 at 229,
rings 6/9/10/15 at 3 (ring 6 = Ver₁₂⁺). These are analogous to Ver_p⁺ at p, the source of all earlier Verlinde solutions.

### 3.2 Chart pipeline

`experiments/round34_stable_charts6.py` writes Round 33's chart cache (`round33_stable_chart.py gen --m 6`:
templates U, T1 and L̃ plus T, `w` = the dimension function mod p, `t_i² = 1`). It then runs Singular with
one inverse variable per θ-class (strict unit), staged, first with t free. If that times out, it runs the
32 fixed t-patterns, unless `--no-patterns` is given.

### 3.3 Chart results (computed)

| ring | p | dims | classes / θ / local eqs / T eqs | result (t free, all 32 t-patterns at once) |
|---|---|---|---|---|
| 9 | 3 | (1,1,1,1,1,1) | 65 / 30 / 405 / 896 | unit ideal (stage 1 zero-dimensional, 152 GB elements; the T equations kill it; 291 s) |
| 2 | 13 | (1,9,8,8,8,8) | 322 / 62 / 2828 / 18774 | unit ideal already from U, T1, L̃ (11 s) |
| 11 | 7 | (1,4,2,2,4,1) | 103 / 39 / 754 / 2061 | unit ideal already from U, T1, L̃ (0 s) |
| 8 | 37 | (1,5,5,14,14,1) | 150 / 44 / 1167 / 4449 | unit ideal already from U, T1, L̃ (5 s) |
| 6 (Ver₁₂⁺) | 3 | (1,1,2,2,1,2) | 189 / 47 / 1531 / 7715 | unit ideal already from U, T1, L̃ (0 s) |

So none of these five (ring, p, dimension function) triples has a King solution with a strict unit, for
any t-pattern (**computed**; `results/round34_stable_charts6.txt`).

**Second check (certificates).** For every chart that is the unit ideal already at stage 1, Singular's
`lift` gives polynomials `M_i` with `Σ M_i g_i = 1`, where `g_i` are the generators of `Iloc` (U, T1, L̃,
`t_i² = 1` and the inverse variables of the θ-classes). `experiments/round34_stable_certcheck.py` re-reads the
generators from the chart script, multiplies out in pure Python over F_p, and confirms that the sum is
exactly 1. Charts checked: ring 2/p13, ring 3/p13, ring 5/p229, ring 6/p3, ring 8/p37, ring 11/p7.
Certificates: `certificates/round34_stable_unitideal_*.txt`; check log:
`results/round34_stable_certcheck.txt`. Ring 9 is not a stage-1 unit ideal (its T equations are needed)
and has no certificate.

The Ver₁₂⁺ certificate (dims (1,1,2,2,1,2), p = 3) has only six terms and can be checked by hand. Write
`x = V044553` (a θ-class, so x is invertible), `y = V033554`, `z = V033445`, `s = V345543`. Its generators
say:

- `x(1+s) = 0`, so `s = −1`;
- `2x² + s = 0` and `2y² + s = 0`, so `x² = y² = 2`;
- `2zx + y = 0` and `zy + x = 0`, so `y = zx` and `z² = −1`;
- hence `y² = z²x² = (−1)·2 = 1 ≠ 2`. ∎

No new state sum was found, so nothing needed evaluating on C4 or R107small.

### 3.4 Second chain of charts (computed)

| ring | p | dims | classes / θ / local eqs / T eqs | result |
|---|---|---|---|---|
| 3 | 13 | (1,9,8,8,8,8) | 318 / 62 / 2822 / 18719 | unit ideal already from U, T1, L̃ (6 s); certificate verified |
| 5 | 229 | (1,79,79,50,78,1) | 250 / 52 / 2113 / 13910 | unit ideal already from U, T1, L̃ (16 s); certificate verified |
| 6 (Ver₁₂⁺) | 3 | (1,2,2,1,1,1) = reduction of the FP dims | 189 / 47 / 1531 / 7715 | t-free run timed out (420 s); 28 of 32 t-patterns are unit ideals, **4 open** (§3.5) |

Not run (stopped for time): ring 7/p3, ring 10/p3, ring 15/p3, rings 2, 3 and 11 at p = 3, and the
group-type rings 14 and 16.

### 3.5 Ver₁₂⁺ at p = 3 with the reduced FP dimensions

This chart is the analogue of Ver_p⁺ at p, the source of the earlier Verlinde solutions, and it is the only
one here that did not finish. Ring 6 has no non-trivial automorphism, so all 32 t-patterns are distinct.
All 32 patterns were then run separately with a 60 s limit each
(`round34_stable_charts6.py ring6b ... --patterns-only --tl 60`, `results/round34_stable_charts6_ring6b.txt`,
686 s):

- **28 patterns are the unit ideal** (12–19 s each, already at stage 1), including the all-plus pattern
  that matches the Frobenius–Schur indicators of integer spins (one Singular run each, no certificate);
- **4 patterns are open** (time limit): `t = (+,+,+,−,+)`, `(+,+,+,−,−)`, `(−,+,−,−,+)`, `(−,+,−,−,−)`,
  with t indexed by the labels 1..5. A 600 s run of `(+,+,+,−,+)` also timed out, before stage 1 (U, T1, L̃)
  finished.

A strict-unit King solution for Ver₁₂⁺ at p = 3 can therefore exist only with one of these four sign
patterns. This is the most concrete open chart of this round.

---

## 4. Exhaustive (V, tw) components (Q4)

**R137small, cap 12 (computed, exhaustive).** Moves T, T⁻¹, N, N⁻¹ under cap 12, starting from Round 33's
9-vertex spine `R137small` (`results/round33_stable_spines_small.json`). 5,120,029 classes:

- by V: 9: 12, 10: 1,498, 11: 126,502, 12: 4,992,017;
- least V = 9 (no 8-vertex polyhedron);
- least `tw` = 2, first reached at V = 11. At V = 9 the values are `tw` ∈ {4, 6, 7, 9}.

Full (V, tw) histogram: `results/round34_stable_R137small_cap12.txt` (941.5 s). Second check of the
engine: Round 33's `round33_stable_mmcheck.py`, which compares the C++ moves and canonical forms with the
Python ones. Together with Round 33 (C4 cap 11, R107small cap 12), no exhaustive candidate component
contains a polyhedron with `tw ≤ 1`. These are computed bounds.

---

## 5. Status table

| claim | label | reproduction / second check |
|---|---|---|
| Lemma 1.1 `tw = δw₁(H(P))` | proved; computed | `round34_stable_twist.py` on 45,108 classes and 4 spines, 0 violations |
| Cor 1.2 (`[tw] = 0`; contractible: `tw ↔ w₁(H)`) | proved | — |
| T preserves `tw` | proved; computed (752 neighbours) | `round34_stable_movetw.py` |
| N changes `tw` by odd amounts, L̃ by even | computed (sample) | `round34_stable_movetw.py` |
| `P̃` untwisted, `χ(P̃) = 2χ − tw` | proved; computed | `round34_stable_twist.py` |
| `H₁(P̃) = ℤ^{tw−1}`, torsion-free, `H₂ = 0` | computed (all classes of 3 components) | same script, SNF |
| `F(P)` connected, `χ = 2 − tw` | proved | — |
| tw = 1 with simply connected `P̃` ⇒ stably trivial; tw = 2 with `π₁(P̃) = ℤ` (standard ι) ⇒ stably trivial | heuristic (sketch) | — |
| `tw = 2` covers: C4 cap 10 all 168 `≇ ℤ` (torsion); R107small cap 12: 345 of 345 tested `≇ ℤ` (A₅ quotient); B³ cap 4: 60 of 60 torsion-free tested `≅ ℤ` | computed (SNF torsion; GAP Tietze / `GQuotients`) | `round34_stable_alex.py CODES --n 2,3,5 [--gap OUT]` + GAP scripts in §6 |
| Theorem 2.1 (orbifold formula) | proved + exact finite check | `round34_stable_orbpoint.py --gauge` (64/64); independent: `round34_stable_orbifold.py` (5,288/5,288), `round34_stable_orbpoint.py --enum --templates` |
| Cor 2.2 (`H¹ = 0`: `Z_new = 2^{−1−χ} Z_Fib5²`) | proved | — |
| Prop 2.3 (cover sums are invariants, trivial on π₁ = 1) | proved | — |
| Every equivariantisation is blind if the parent is | conjectured | — |
| Rank-6 ring count 20 (same 20 rings) | computed, two enumerators (C++, Python) | `rings6 6`; `round34_stable_rings6_check.py 6` |
| No strict-unit King solution: ring 2/p13, ring 3/p13, ring 5/p229, ring 6/p3, ring 8/p37, ring 11/p7 | computed: Singular std, plus a `lift` certificate re-checked in pure Python | `round34_stable_charts6.py NAME --p P --dims D --triads T --dir DIR --no-patterns`; `round34_stable_certcheck.py SCRIPT CERT P` |
| No strict-unit King solution: ring 9/p3 | computed (one Singular run; no certificate) | same |
| Ver₁₂⁺ at p = 3 with reduced FP dims (1,2,2,1,1,1): 28 of 32 t-patterns unit ideal, 4 open | computed (one run each) / open | `round34_stable_charts6.py ring6b ... --patterns-only --tl 60` |
| R137small cap 12: least V 9, least tw 2 | computed bound | `mm search small.txt R137small 12 T,Tinv,N,Ninv --target 8 --tw0 1` |

## 6. Reproduction

From the repository root, with `S` the scratch directory:

```
g++ -O2 -march=native -std=c++17 -I experiments -o $S/mm experiments/round33_stable_mm.cpp
python3 -B experiments/round33_stable_export.py spines $S/spines.txt
python3 -B experiments/round33_stable_export.py spines $S/r107s.txt --inp results/round32_stable_spines_R107small.json
python3 -B experiments/round33_stable_export.py spines $S/small.txt --inp results/round33_stable_spines_small.json
# b3.txt: write_poly(f,'Bing',poly_from_faces(BING)), same for ABALONE (round25_statesum_core, round32_stable_moves, round33_stable_export)
cd $S && ./mm search b3.txt Bing 4 T,Tinv,N,Ninv --dump b3cap4.codes \
      && ./mm search spines.txt C4 10 T,Tinv,N,Ninv --dump c4cap10.codes \
      && ./mm search r107s.txt R107small 12 T,Tinv,N,Ninv --dump r107cap12.codes
python3 -B experiments/round34_stable_twist.py --slots $S/spines.txt --names C4,R107,R137,F4ctl
python3 -B experiments/round34_stable_twist.py $S/b3cap4.codes --json OUT       # also c4cap10, r107cap12
python3 -B experiments/round34_stable_movetw.py --mm $S/mm --dir DIR --codes b3cap4.codes:40,c4cap10.codes:25 --spines $S/spines.txt --names C4
python3 -B experiments/round34_stable_orbifold.py results/round33_stable_chart_r5p5_t10.txt --points 0,1,40,63 --enum --json OUT   # 70 s
python3 -B experiments/round34_stable_orbpoint.py results/round33_stable_chart_r5p5_t10.txt --enum --templates                   # 59 s
python3 -B experiments/round34_stable_orbpoint.py results/round33_stable_chart_r5p5_t10.txt --gauge                              # 1 s
g++ -O2 -std=c++17 -o rings6 experiments/round34_stable_rings6.cpp && ./rings6 6 > rings_r6.txt
python3 -B experiments/round34_stable_rings6_check.py 6                      # independent count, 267 s
python3 -B experiments/round34_stable_alex.py $S/c4cap10.codes --n 2,3,5    # also b3cap4 (--n 2,3,4,5), r107cap12 (--n 2,3)
python3 -B experiments/round34_stable_alex.py $S/r107cap12.codes --n 2,3 --gap r107all.g
#   GAP: F/rels -> SimplifiedFpGroup -> GQuotients(H, AlternatingGroup(5))   (scripts as in results/round34_stable_alex.txt)
python3 -B experiments/round34_stable_census6.py rings_r6.txt --json OUT
python3 -B experiments/round34_stable_charts6.py ring9 --p 3 --dims 1,1,1,1,1,1 --triads 111,112,113,122,124,125,222,223,345 --dir DIR --tl-free 300
#   the other charts: same with the (ring, p, dims, triads) of §3.3 and --no-patterns --tl-free 420
#   certificates: Singular script = lines of NAME_free.sing up to 'ideal G0', then
#   'matrix M = lift(Iloc, ideal(1));' and write the non-zero M[i,1]; check:
python3 -B experiments/round34_stable_certcheck.py DIR/ring11_p7_free.sing certificates/round34_stable_unitideal_ring11_p7.txt 7
cd $S && ./mm search small.txt R137small 12 T,Tinv,N,Ninv --target 8 --tw0 1 --timelimit 5100           # 942 s
```

Heavy jobs were run as `nice -n 10 bash -c 'ulimit -v 3000000; ...'`.

## 7. Files written

- `research/round-34-stable.md` (this file)
- `experiments/round34_stable_twist.py`, `round34_stable_movetw.py`, `round34_stable_alex.py`,
  `round34_stable_orbifold.py`, `round34_stable_orbpoint.py`, `round34_stable_rings6.cpp`,
  `round34_stable_rings6_check.py`, `round34_stable_census6.py`, `round34_stable_charts6.py`,
  `round34_stable_certcheck.py`
- `results/round34_stable_twist.json`, `round34_stable_movetw.txt`, `round34_stable_alex.txt`,
  `round34_stable_orbifold.{txt,json}`, `round34_stable_orbpoint.txt`, `round34_stable_orbpoint_gauge.txt`,
  `round34_stable_rings6.txt`, `round34_stable_rings6_check.txt`, `round34_stable_census6.json`,
  `round34_stable_charts6.txt`, `round34_stable_charts6_ring6b.txt`, `round34_stable_certcheck.txt`,
  `round34_stable_R137small_cap12.txt`
- `certificates/round34_stable_unitideal_{ring2_p13,ring3_p13,ring5_p229,ring6a_p3,ring8_p37,ring11_p7}.txt`.
  These are Gröbner certificates for the unit ideals, not AC eliminations.

No Lean files. Nothing was eliminated.

## 8. Leads for Round 35

1. **Covers of low-twist polyhedra (§1.6–1.7).** By Lemma 1.1 the question is whether a 3-deformation
   can make the singular-graph thickening orientable. Concrete targets:
   - Prove the heuristic: a polyhedron with `tw = 1` and simply connected `P̃`, or with `tw = 2` and
     `π₁(P̃) = ℤ`, 3-deforms to a point. The ingredients are an equivariant collapse
     `M̃ ↘ P̃` and the classification of the involution.
   - Extend the `π₁(P̃)` test to all `tw ∈ {2, 3}` classes of C4 cap 11, R107small cap 12–13, R137small
     cap 12 and the other candidates. An exhaustive component with no handlebody cover is the computed
     input.
   - Look for an invariant of `(M̃(P), ι)` modulo the lifts of N and L̃. For R107small every tested
     `tw = 2` class has an A₅ quotient with the same epimorphism count (13), which hints at a common
     structure; an A₅-representation count of `π₁(P̃)` is a candidate.
2. **Beyond the rank-6 strict-unit charts.** Every ramified (ring, p) chart run here is the unit ideal
   (§3.3, §3.5). Remaining work:
   - **Ver₁₂⁺ at p = 3 with dims (1,2,2,1,1,1)** (§3.5): the 4 open t-patterns `(+,+,+,−,±)` and
     `(−,+,−,−,±)` with long time limits. This is the closest analogue of the Ver_p⁺ solutions;
   - ring 7, 10 and 15 at p = 3, rings 2, 3 and 11 at p = 3;
   - a second check of the unit ideals by a Gröbner certificate (`lift`), verified outside Singular;
   - rank 7 (the C++ enumerator scales);
   - the cases the chart pipeline does not cover yet: non-commutative rings, multiplicities > 1, non-strict
     units.

   Any solution must be evaluated on C4 and R107small with two evaluators.
3. **The general localisation theorem.** Prove that King state sums of C^G are cover sums of
   twisted-sector state sums, so that equivariantisation is excluded as a source of non-blind invariants.
   Then concentrate the state-sum search on solutions that are not equivariantisations and not Verlinde-type
   (non-commutative rings, multiplicities > 1).
