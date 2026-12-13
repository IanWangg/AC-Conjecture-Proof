# Round 29 — `fourlabel`: four-label null sectors, integer constants and the sector structure

2026-12-13. Track `fourlabel` of the [Round 29 plan](round-29-plan.md). Conventions, the disproof
standard and the labels (**proved**, **computed**, **computed (one CAS)**, **conjectured**,
**heuristic**, **external**, **open**) are those of the [Round 24 plan](round-24-plan.md). Notation
follows [round-28-charp](round-28-charp.md): King's ideal I (relations BE = 2-3, N = U, L̃ = T1,
t² = 1), weight-free CRT charts A (deg w = 1, deg W = −1), self-odd classes, the self-odd ideal 𝔰,
D(W_c)-charts A/(W_c − 1) (grading lemma), class names |a b c; f e d| (PAIRS order (a,b,d,c,e,f)).

**No disproof is claimed.** Every point found satisfies TV(Y7) = TV(B³), and wherever a chart was
closed, TV(Y7) − TV(B³) lies in the chart ideal (so nilpotents are covered too).

## 0. Summary

1. **Sector structure theorem, decoupled half [proved].** At every point (any field, any label set,
   self-odd or not):
   * the support splits into *triad components*; the restriction V_i of V to a component is itself a
     solution and Z_V = Σ_i Z_{V_i} (Lemma 2.1; this proves Round 28's observed additivity, also over
     rings);
   * the bubble weight B is constant on each component (Lemma 2.2, from the BE relations alone:
     W_K·(B(τ_i) − B(τ_j)) ∈ (BE));
   * hence Round 26's sector Z_β is the state sum of the sub-solution Σ_{β_i = β} V_i. The null sector
     is the state sum of a **pure-null solution** V₀ (B ≡ 0 on its support), and every other
     component is of type (i), so it depends only on (π₁, χ) (Theorem 2.3).
   * Refinement (pull-back along a surjection of label sets) preserves solutions and state sums
     (Lemma 2.4). This explains all positive-dimensional families met so far.
   * Open: whether every connected pure-null solution is a refinement of the null sector of a
     spherical fusion category (Conjecture 2.5). All pure-null components found in Rounds 27–29 are
     Fib5, Ver₇⁺, refinements of them or Deligne products of these, except the sign-twisted
     Fib5 ⊠ VecZ2 of item 4 [computed].
2. **Integer constants [computed (one CAS) + second check].** For two labels, N_c = J_c ∩ ℤ with
   J_c = I + (W_c − 1) is 2 or 10 for every self-odd class, so self-odd points exist only at p = 5
   (Fib5) among odd primes, for all p at once.
   * Three labels: the ℤ-basis and the lift did not finish (**open**).
   * Four labels, Ver₁₁⁺ sub-charts: N_c ∈ {1, 2, 5, 10, 14, 35, 70} for the 18 of 21 classes that
     finished, so the only odd primes are 5 and 7, exactly where Fib5 and Ver₇⁺ embed. The results
     agree with F_p-bases at p = 3, 5, 7, 11, 13 (§3.4).
3. **Four labels.**
   * The full triv4 (+++−) chart at p = 7 (280 variables, 25 372 generators) and its unit-rule
     sub-chart (91 variables, 3 261 generators) exceed 3 GB in Singular, also with the pure-null
     generators and with Rabinowitsch inverses. These are **open**.
   * **Ver₁₁⁺ sub-charts at p = 11 [computed (one CAS)].** For all four 4-subsets of the five
     Ver₁₁⁺ labels that contain the unit, every D(W_c)-chart (37 self-odd classes in total) is the unit
     ideal, 𝔰 is idempotent, and TV(X) − TV(B³) lies in the chart ideal for every contractible test
     spine X. So these charts carry no self-odd point at p = 11 and Y7 ≡ B³ over every F₁₁-algebra.
   * **Triangle-rule (SO(3)-type) four-label charts (+++−) and (+−+−) at p = 5 and 7 [computed (one
     CAS)].**
     * 𝔰 is idempotent and is covered by one or two D(W_c)-pieces.
     * TV(X) − TV(B³) vanishes in R/𝔰 and in every piece for all contractible test spines X,
       Y7 and Y9 included. So Y7 ≡ B³ over every F_p-algebra in these ansätze (§4.3–4.4).
     * One point of each of their 924 components is checked and classified in §5.2.
4. **No separating point.** Every point found satisfies the move equations and gives Y7 the B³
   value. All but one kind of pure-null component are known:
   * Fib5, Ver₇⁺, refinements of them, or the Deligne products Fib5 ⊠ VecZ2 and Fib5 ⊠ Fib5;
   * two null sectors can share labels;
   * all other components are type-(i).

   The exception is a **sign-twisted form of Fib5 ⊠ VecZ2** at p = 5 in the (+++−) chart (96
   components). It has the fusion rules, |V|, w and, on 17 polyhedra, the state sums of
   Fib5 ⊠ VecZ2, but t is not multiplicative and one V-sign differs. It passes both derivations of
   the move equations, and it is a new test case for Conjecture 2.5 (§5.2).

## 1. Setting

* A *point* is a solution (V, w, t) of King's relations over a field k with trivial involution, in
  King's normalisation (edge weights absorbed). A *vertex class* K is a colouring of the edges of the
  tetrahedral graph up to symmetry; its four *node triads* are {a,b,d}, {a,c,e}, {b,c,f}, {d,e,f}.
* The bubble weight is B(τ) = Σ_{x,y,z} w(x)w(y)w(z)V(τ,x,y,z)² (Round 26 Lemma 1.2).
* Supp(V) is the set of triads that are a node triad of some class K with V(K) ≠ 0.
* By Round 26 Theorem 1, Z = Σ_β Z_β, and for contractible special polyhedra P, P'' with ≥ 2 true
  vertices Z(P) − Z(P'') = Z₀(P) − Z₀(P'') (null sector).

## 2. Structure results

### 2.1 Triad components and decoupling

Call two triads of Supp(V) *linked* if they are node triads of one class K with V(K) ≠ 0, and let
T₁, …, T_r be the classes of the equivalence relation generated by linking (*triad components*).
Put V_i(K) = V(K) if all node triads of K lie in T_i and V_i(K) = 0 otherwise, with the same w, t.

**Lemma 2.1 (decoupling) [proved].** Over any commutative ring ("≠ 0" meaning non-zero in the ring):
(a) V = Σ_i V_i; (b) every V_i satisfies all of King's relations; (c) Z_V(P) = Σ_i Z_{V_i}(P) for
every connected special polyhedron P with at least one true vertex. Components may share labels.

*Proof.* (a) A class with V(K) ≠ 0 has its four node triads linked, so it lies in exactly one T_i.
(b) Each of King's relations is indexed by a boundary colouring and equates two sums of monomials;
every monomial is a product of weights, signs and the vertex variables of a connected configuration
of 1, 2 or 3 vertices (BE: 2 = 3, N: 1 = 2, L̃: 1 = 3; `king_ideal` in
`experiments/round25_kingtv_core.py`). No side has zero vertices, and every boundary edge ends at a
vertex of the configuration. A monomial with all vertex classes non-zero has all its triads in one
component (adjacent vertices share an edge triad), and that component contains the boundary triads.
So if the boundary triads lie in T_i, the non-zero monomials for V and for V_i coincide on both
sides; otherwise every monomial for V_i vanishes. Thus each relation for V_i is the one for V or
0 = 0. (c) The singular graph of a connected special polyhedron is connected (each 2-cell is
attached along one closed curve). A colouring with non-zero weight therefore has all edge triads in
one component T_i; its weight under V equals its weight under V_i and is 0 under V_j, j ≠ i. ∎

### 2.2 The bubble weight is constant on components

**Lemma 2.2 (B-constancy) [proved; computed checks].** For every class K with node triads
τ₁, …, τ₄ and all i, j, W_K·(B(τ_i) − B(τ_j)) lies in the ideal generated by King's BE relations
alone (any weights, over ℤ). Hence at a point, B takes one value β_i on each triad component T_i.

*Proof.* Work in the dual picture: a true vertex v with colouring K is a tetrahedron Δ, and the
four edges at v are its faces. Inserting a bubble on the edge e_i close to v is inserting a pillow on
the face t_i: two tetrahedra Δ₁, Δ₂ glued along the three faces through a new interior vertex v*.
By Round 26 Lemma 1.2 the local weight is W_K·B(τ_i) = Σ_{x,y,z} w(x)w(y)w(z) W_K V(τ_i;x,y,z)².
Δ and Δ₁ share t_i. One BE relation (with fixed boundary colours) replaces W_K·V(Δ₁) by the sum over
the colour of the new edge from v* to the vertex of Δ opposite t_i, weighted by w, of the three
tetrahedra around that edge. Together with Δ₂ these are the four tetrahedra of the stellar (1-4)
subdivision of Δ at v*. So W_K·B(τ_i) ≡ S(K) mod (BE), with
S(K) = Σ_{x₁,…,x₄} Π_j w(x_j) Π_{faces F of Δ} V(F; x), which is invariant under the symmetries
of Δ. It does not depend on i. At a point, V(K) ≠ 0 is invertible, so linked triads have equal B. ∎

*Checks [computed, one CAS for the ideal membership; independent check at points].*
`experiments/round29_fourlabel_bconst.py` writes the 11 (two labels) or 153 (three labels) test
polynomials W_K·(B(τ_i) − B(τ_j)) and reduces them modulo Gröbner bases. All reduce to 0:
* the BE-only ideal for two labels over Q (`round29_fourlabel_beonly.py`; GB 134 elements);
* King's full charts for two labels, all four sign classes, over Q and over F₅;
* three-label charts (++−) and (−+−) at p = 3, 5, 7, including the D(W65)-piece of (++−) at p = 5
  and 7 (6 charts, 153 tests each).
Independently, `round29_fourlabel_points.py` computes B on every triad of every point it meets (in
Python, from the point's values). B was constant on every component at all 80 + 32 points of §5.1
and at the 924 component points and the 288 fully checked points of §5.2.

### 2.3 Sector theorem

**Theorem 2.3 (sector structure) [proved].** Let V be a point over a field, with triad components
T_i and bubble values β_i. Then for every β:
* Z_β = Σ_{i: β_i = β} Z_{V_i}. In particular the null sector is Z₀ = Z_{V₀}, the state sum of the
  solution V₀ = Σ_{β_i = 0} V_i, whose bubble weight vanishes on its whole support (*pure-null*).
* For β_i ≠ 0, Z_{V_i}(P) = β_i^{χ(P)} φ_i(π₁(P)) (type (i)).
* For contractible special polyhedra P, P'' with ≥ 2 true vertices,
  Z_V(P) − Z_V(P'') = Z_{V₀}(P) − Z_{V₀}(P'').

*Proof.* By Lemma 2.1(c) the triad measure μ_{P,e}(τ) of Round 26 §2, for τ ∈ T_i, only receives
colourings supported in T_i, so it equals the triad measure of V_i. Summing over the triads with
B(τ) = β and using Lemma 2.2 gives the first claim. V_i is a solution (Lemma 2.1(b)) with
B ≡ β_i ≠ 0 on its support, so Round 26 Theorem 1(3) applies to it. The last claim follows. ∎

So the decoupled half of the requested structure theorem holds at every point, self-odd or not, with
label sharing allowed. In particular the observations of Round 28 §3.5 (Fib5 plus a Z/2-type sector
that shares a label) are instances of Theorem 2.3. The AC-relevant part of any point is a pure-null
solution V₀, and V₀ is a sum of connected pure-null solutions.

### 2.4 Refinement

**Lemma 2.4 (refinement) [proved; computed checks].** Let (V, w, t) be a solution on L and
π: L' → L a surjection. Put V' = V∘π, t' = t∘π and choose w' with Σ_{x' ∈ π⁻¹(x)} w'(x') = w(x).
Then (V', w', t') is a solution on L' and Z_{V'}(P) = Z_V(P) for every special polyhedron P.

*Proof.* Every relation and every state sum is a sum over the labels of internal 2-cells of products
of local factors. These depend on a label x' only through π(x'), apart from the face weight w'(x')
(the sign t'(x') = t(π x') also depends only on π x'). Summing over a fibre replaces w' by w. ∎

*Checks [computed].* `python3 -B experiments/round29_fourlabel_refine.py`: Fib5 (p = 5) refined in
3 ways and Ver₇⁺ (p = 7) in 3 ways. U, T1, L̃ (729 or 4096 equations) and the written-out T (19 683 or
262 144 equations) give 0 violations. The state sums agree with the unrefined point on 12
polyhedra. Round 28's (++−) p = 5 components 21–24 ("Fib5 with its unit mixed with the dead label")
are refinements of Fib5 (§5.1).

### 2.5 What remains: connected pure-null solutions

**Conjecture 2.5 [conjectured].** Every connected pure-null point over a field of characteristic
p ≥ 3 is, up to gauge, a refinement (Lemma 2.4) of the null sector of a spherical fusion category of
dimension 0 (Fib at p = 5, Ver_p⁺, …).

Together with Theorem 2.3 and the Bobtcheva–Quinn law for fusion null sectors (Round 27
Conjecture 4.7, gap G1), Conjecture 2.5 would close the null-sector route at all points. Evidence:
* every pure-null component at every point found in Rounds 27–29 is Fib5, Ver₇⁺, a refinement, or
  a Deligne product Fib5 ⊠ VecZ2 or Fib5 ⊠ Fib5 [computed: §5]. The one exception is the
  sign-twisted Fib5 ⊠ VecZ2 of §5.2. Its identification is the sharpest open test of the conjecture:
  it holds if that component is the null sector of some (possibly non-product) Z/2-extension of
  Fib5;
* two pure-null triad components can share labels (Fib5 ⊠ VecZ2 with a second Fib5 on its odd
  labels). By Lemma 2.1 they decouple, so the conjecture is to be read for each triad component;
* two labels: the only self-odd points at odd p are Fib5 at p = 5 (§3.2, for all p);
* four-label Ver₁₁⁺ sub-charts: no self-odd point at p = 11 (§4.2), as Ver₁₁⁺ needs all five labels.

Conjecture 2.5 is the precise form of the missing half. It is a reconstruction problem: given a
pure-null solution, build a fusion category. Theorem 2.3 at least shows that nothing except V₀ can
matter.

## 3. Integer constants: which primes carry self-odd points

### 3.1 Principle [proved]

Let J ⊂ ℤ[x₁, …, x_n] be an ideal with J ∩ ℤ = (N), N ≠ 0. Then J ⊗ F_p ≠ (1) iff p | N.
*Proof.* If p ∤ N, N is a unit mod p. If p | N but J + (p) = (1), then p is a unit in
A = ℤ[x]/J; write N = p^k m with p ∤ m; then m = p^{−k}N = 0 in A, so N | m, a contradiction. ∎

Apply this to J_c = I + (W_c − 1) in the weight-free chart. By the grading lemma
(round-28-charp §3.1), A/(W_c − 1) is the D(W_c)-piece of every weight normalisation at once, and
a point of it over F̄_p is exactly a point with W_c ≠ 0 (rescale with the grading). So **p carries a
point with W_c ≠ 0 iff p | N_c**, for all p at once. An upper bound that is easier to compute is a
lift over Q: if D·W_c = Σ a_i g_i with a_i ∈ ℤ[x] and g_i ∈ I, then N_c | D (since W_c ≡ 1 mod J_c),
and for p ∤ D the class W_c even vanishes identically on the chart over every F_p-algebra.

### 3.2 Two labels [computed (one CAS) + second check]

`round29_fourlabel_dchart.py <chart> zconst:W_c` computes a standard basis of J_c over ℤ
(Singular, `ring … = integer`) and prints its constant. All self-odd classes of all sign charts of
F = {0, 1} (trivial involution):

| sign chart | self-odd classes | N_c |
|---|---|---|
| (+−) | W4, W7 | 2 |
| (+−) | W9, W10 | 10 |
| (−+) | W0, W1 | 10 |
| (−+) | W2, W3 | 2 |
| (−−) | W0, W1, W2, W3, W4, W7, W9, W10 | 2 |
| (++) | none | — |

So **for two labels, self-odd points exist at no odd prime except p = 5**, and at p = 5 only on the
classes carrying Fib5 (W9, W10 for (+−), i.e. W0, W1 for (−+)). The (−−) chart has no self-odd point
at any odd p. p = 2 is outside the CRT framework (Proposition A needs p ≠ 2).

*Second check.* `round29_fourlabel_liftcert.py make/check` writes cofactors over Q with Singular's
`lift` for the w(0) = 1 chart of (+−), and multiplies the identity out in exact rational arithmetic
(Python Fractions, no Gröbner basis). It verifies W10 ∈ I ⊗ ℤ[1/10] (D = 10 = 2·5) and
W9 ∈ I ⊗ ℤ[1/30] (D = 30). Both agree with N_c = 10; the extra factor 3 in the W9 certificate is
removed by the ℤ-basis (N = 10).

### 3.3 Three labels [not completed]

* The ℤ-basis of J_c is expensive for three labels: zconst:W65 for (++−) ran for 8.5 CPU minutes at
  about 1 GB without finishing and was stopped to keep within the one-heavy-job rule.
* Instead, `liftcert.py make` lifts all self-odd classes of a chart at once (one call of Singular's
  `lift` over Q per chart, w(0) = 1 charts; by the colour symmetry the four charts (++−), (−++), (+−−),
  (−+−) at w(0) = 1 cover all sign classes and weight normalisations, as in Round 28).
* The (++−) lift (ten self-odd classes, one `lift` call) did not finish within its 900 s limit
  (`results/round29_fourlabel_lift3.log`), and the other three sign charts were not started.
* So for three labels the primes that carry self-odd points are known only prime by prime: closed
  at p = 3 and 7, mostly at p = 5 (Round 28). A prime-free statement for three labels remains
  **open**. A cheaper route is in Lead 3.

### 3.4 Four labels: the Ver₁₁⁺ sub-charts [computed (one CAS) + consistency check]

The Ver₁₁⁺ sub-charts of §4.2 are small enough for the ℤ-basis of J_c = I + (W_c − 1)
(`zconst`, 240 s limit per class).
* The charts are weight-free and no weight is inverted, so N_c also counts points with some
  w(x) = 0. The constant with inverted weights divides N_c, and the set of primes can only get
  smaller.
* Labels are chart labels: subset {0,a,b,c} ↦ 0,1,2,3.

| Ver₁₁⁺ subset | t-signs | class (chart labels): N_c |
|---|---|---|
| {0,1,3,4} | (+−−+) | W5 = 011111: 5; W12 = 022222: 5; W16 = 111111: 10; W17 = 111222: 10; W18 = 111223: 10; W19 = 111233: 10; W20 = 111333: 10; W22 = 122222: 1; W28 = 222222: 10 |
| {0,1,2,4} | (+−++) | W5 = 011111: 35; W17 = 111111: time-out (240 s); W18 = 111112: 70; W19 = 111122: 14; W20 = 111222: 14; W21 = 111333: 2 |
| {0,2,3,4} | (++−+) | W15 = 022222: 35; W25 = 112122: time-out (240 s); W29 = 112222: 14; W32 = 112322: 5; W36 = 122222: 70; W39 = 222222: time-out (240 s) |

* **Consistency check (a different computation in the same CAS).** The D(W_c)-charts were also
  computed over F_p for p = 3, 5, 7, 13 (charts regenerated with `--char p`, `dchart:W_c`) and for
  p = 11 (§4.2). For every class with a computed N_c (18 classes), D(W_c) ⊗ F_p is a proper ideal
  exactly when p | N_c (`results/round29_fourlabel_zconst_4label_fpcheck.txt`).
* For the three classes that timed out over ℤ, the F_p-bases show 35 | N_c and 3, 11, 13 ∤ N_c:
  W17 = (1⁶) of {0,1,2,4}, and W25 = (1,1,2,1,2,2) and W39 = (2⁶) of {0,2,3,4}.
* **Reading.** For every computed class, the only odd primes are 5 and 7, which are exactly the
  primes of the null sectors that embed in these ansätze:
  * Fib on {0, a} needs t(a) = −1 and the triad (a,a,a) (Ver₁₁⁺ labels 1 or 3);
  * Ver₇⁺ on {0, a, b} needs t(a) = −1, t(b) = +1 and the triads (a,a,b), (a,b,b) (Ver₁₁⁺ {0,1,2}
    and {0,3,2}).
* So, for all p at once, these four-label ansätze carry self-odd points only at p = 5 and p = 7,
  apart from the classes that timed out (p = 2 is outside the framework).
* The triangle-rule charts of §4.3 are too large for this method: the ℤ-basis of D(W70) of the
  (+++−) chart did not finish within 420 s, and the (+−+−) runs were not started.
* The class W22 = (1,3,3,3,3,3) (Ver₁₁⁺ labels) of {0,1,3,4} has N_c = 1. So it is nilpotent in
  the chart ring over ℤ, by the grading lemma, and hence over every ring.

## 4. Four-label charts

All charts are weight-free CRT charts (`--wvals x,x,x,x`) written by
`experiments/round29_fourlabel_gen.py`, a wrapper of `round26_nilpotent_gen.py` that adds admissibility
rules. They contain the 19 core state sums of Round 26. The test differences are TV(X) − TV(B³) with
B³ = `V2_2_thick`, for the contractible or acyclic spines X = Y7 (AK(3)), Y3, Y5, `V2_9_thick`,
`V2_10_thick`, `V2_15_tw3` and the Poincaré spine P120, and for the controls (Z/2-, Z/3-, Z/4-, Z/5-,
Z/6-, Z/7-homology polyhedra, L(7,2), L(8,3)). Y9 is reduced separately (§4.4). The splitting is that
of round-28-charp: `sq` tests 𝔰 ⊆ I + 𝔰² (idempotence), `cover:W` tests 𝔰 ⊆ I + (W), `free` is
R/𝔰, and `dchart:W_c` is A/(W_c − 1), which is R[W_c⁻¹] for every weight normalisation.

### 4.1 The full triv4 chart and the unit rule: out of reach [computed: resource limits]

* triv4 (+++−) at p = 7 has 280 variables and 25 372 generators (20 self-odd classes, W275 = (3⁶)).
  slimgb on D(W275) stops at the 2.9 GB limit after 84 s; with the 816 pure-null generators
  W_K·B(τ) added it stops after 128 s.
* The unit rule (label 0 a strict unit: no (0,0,x≠0), no (0,a,b) with a ≠ b) leaves 87 classes and
  3 261 generators (11 self-odd classes, W90 = (3⁶)). D(W90) stops at the memory limit after 273 s,
  and after 307 s with w(1), w(2) inverted by Rabinowitsch variables.
* So the full four-label sign classes remain **open**. The obstacle is the size of the D(W_c)-pieces,
  which contain positive-dimensional families (dead labels with free weight, decoupled trivial sectors,
  refinements) and the sign gauge group (Z/2)^{#triads}.

### 4.2 Ver₁₁⁺ sub-charts at p = 11 [computed (one CAS)]

Ver₁₁⁺ has labels 0–4 (spins 0, 1, 2, 3, 4 of SO(3) at level 9; t(i) = (−1)^i) and the triads
{i,j,k} with the triangle inequality and i + j + k ≤ 9. It has no proper fusion-closed subset other
than {0}, so "closed under fusion" cannot be imposed. The rule `ver11_<subset>` keeps the Ver₁₁⁺
triads inside a 4-subset of labels containing 0:

| subset | t-signs | variables | generators | self-odd classes | 𝔰 idempotent | R/𝔰: GB, dim | D(W_c) for all self-odd c |
|---|---|---|---|---|---|---|---|
| {0,1,2,3} | (+−+−) | 75 | 2 052 | 16 | yes | 392, 4 | unit ideal (16/16) |
| {0,1,2,4} | (+−++) | 38 | 476 | 6 | yes | 104, 4 | unit ideal (6/6) |
| {0,1,3,4} | (+−−+) | 33 | 396 | 9 | yes | 98, 4 | unit ideal (9/9) |
| {0,2,3,4} | (++−+) | 44 | 802 | 6 | yes | 172, 4 | unit ideal (6/6) |

* So every self-odd class vanishes on these charts over every F₁₁-algebra (𝔰 ⊆ I: an idempotent
  that is nilpotent is 0). There is no self-odd point at p = 11 in these ansätze.
* In R = R/𝔰, TV(X) − TV(B³) reduces to 0 for X = Y7, Y3, Y5, `V2_9_thick`, `V2_10_thick`, `V2_15_tw3`
  and P120. Only the homology controls (and L(8,3)) are separated.
* Hence **Y7 ≡ B³ over every F₁₁-algebra in all four Ver₁₁⁺ sub-charts** (nilpotents included).
* Reading: Ver₁₁⁺ itself needs all five labels; four labels of it carry no null sector at p = 11.
  This is consistent with Conjecture 2.5. The full five-label chart was not attempted (the generator
  has no five-label colour set).

### 4.3 Triangle-rule (SO(3)-type) four-label charts at p = 5 and 7 [computed (one CAS)]

The rule `ver11_0123` is the triangle rule on {0,1,2,3}: all triads with the triangle inequality,
which is the unit rule of §4.1 minus the triad (1,1,3). It contains Fib on {0, a} for every a with
t(a) = −1 and Ver₇⁺ on {0, a, b} whenever t(a) = −1, t(b) = +1, b ≤ 2a and a ≤ 2b (for (+++−): on
{0, 2, 3}). These are therefore four-label charts at p = 5, 7 that contain the known null sectors.
75 variables, 2 048 (+++−) or 2 052 (+−+−) generators; self-odd classes: 8 for (+++−), 16 for
(+−+−).

| chart | 𝔰 idempotent | cover | R/𝔰: GB, dim | D(W_c): GB, dim (non-zero self-odd classes) | contractible diffs |
|---|---|---|---|---|---|
| (+++−), p = 7 | yes | 𝔰 ⊆ I + (W70) | 1 286, 4 | W70: 355, 1 (W22, W59, W64, W67, W69, W70) | all 0 |
| (+++−), p = 5 | yes | 𝔰 ⊆ I + (W70) | 1 286, 4 | W70: 1 897, 2 (W22, W50, W59, W64, W69, W70) | all 0 |
| (+−+−), p = 7 | yes | 𝔰 ⊆ I + (W23, W70) | 392, 4 | W23: 82, 1; W70: 82, 1 | all 0 |
| (+−+−), p = 5 | yes | 𝔰 ⊆ I + (W23, W70) | 392, 4 | W23: 624, 2; W70: 617, 2 | all 0 |

(W23 = (1⁶), W70 = (3⁶); "contractible diffs" are TV(X) − TV(B³) for X = Y7, Y3, Y5,
`V2_9_thick`, `V2_10_thick`, `V2_15_tw3`, P120, reduced in R/𝔰 and in every D(W_c)-piece. Each run
takes 12–105 s.)

* With the cover, R = R/𝔰 × R[e⁻¹], and R[e⁻¹] is covered by the listed D(W_c)-pieces. The
  differences vanish on every piece, hence in R. So **TV(Y7) − TV(B³) lies in the chart ideal for
  the triangle-rule charts (+++−) and (+−+−) at p = 5 and p = 7**, over every F_p-algebra, nilpotents
  included. Only the homology controls and the lens spaces are separated.
* The D(W_c)-pieces are positive-dimensional (dimension 1 at p = 7, 2 at p = 5): they contain
  families with free weights (dead labels, decoupled trivial sectors). Their points are classified in
  §5.2.
* The (+−+−) triangle chart is the Ver₁₁⁺ sub-chart {0,1,2,3} of §4.2, so it is closed at p = 11 too.
* The other 14 sign patterns of the triangle rule were not run (time). This is a restricted ansatz:
  solutions whose support uses a triad outside the triangle rule, for example (1,1,3) or
  (0,a,b) with a ≠ b, are not covered.

### 4.4 Y9

`round29_fourlabel_dchart.py` skips the Y9 state sum by default (27 MB for the full triv4 chart).
For the charts of §4.2–4.3 it is small, and `round29_fourlabel_y9.py` reduces TV(Y9) − TV(B³)
modulo the stored bases (R/𝔰 and every D(W_c)-piece). **TV(Y9) − TV(B³) reduces to 0 in all of
them**: R/𝔰 of the four Ver₁₁⁺ sub-charts (whose D(W_c)-pieces are zero), and R/𝔰, D(W23), D(W70)
of the four triangle-rule charts (14 bases) [computed (one CAS)]. So Y9 ≡ B³ in every closed chart of
§4.2–4.3, as for Y7.

## 5. Points and their identification

`experiments/round29_fourlabel_points.py` takes the zero-dimensional primes printed by the chart
drivers and, for every point over F_p or F_{p²}, checks independently of the Gröbner basis:
(a) the move equations in two derivations: the Round 25 templates U, T1, L̃ (m⁶ colourings) and the
written-out T (m⁹), and King's relations BE, N, L̃ regenerated by `round25_kingtv_core` and evaluated
in Python; (b) triad components and B on every supported triad (Lemma 2.2); (c) identification of every
component (trivial sector V(x⁶) = 1/w(x); Fib5; Ver₇⁺; at p = 5 with four labels also the Deligne
products Fib5 ⊠ VecZ2 and Fib5 ⊠ Fib5 of Round 28 Proposition 5.1; up to label maps, t, w and the sign
gauge, solved over F₂; refinements are detected by merging labels with identical V-columns); (d) state sums of the
abalone, Bing's house, Y7 (two encodings), Y3, Y5, Y9, the FQW spine, the B³ spines, the Poincaré spine
and the controls, for the point and for each component (additivity check).
`experiments/round29_fourlabel_comps.py` produces such primes also for positive-dimensional
D(W_c)-charts: minimal associated primes, and for each positive-dimensional prime the slices with its
independent variables set to 2 and to 3 (generic points of the component).

### 5.1 Calibration on Round 28 data [computed]

* (++−), p = 5 (Round 28 `facstd` points, 80 points over F₂₅): all satisfy the templates and the T
  equations; B is constant on every component; Z is additive; Z(Y7) = Z(B³) at all 80. Classification
  by components:

| points | pure-null component (B = 0) | type-(i) components (B ≠ 0) |
|---|---|---|
| 32 | refinement of Fib5 on {0,1,2} (21 classes; unit split into two labels) | — |
| 4 + 4 | Fib5 on {0,2} or {1,2} | — |
| 8 + 8 | Fib5 on {0,2} or {1,2} | one component on {0,1,2}, 11 classes, B = −2 (shares labels with Fib5, τ included) |
| 4 + 4 | Fib5 on {1,2} or {0,2} | Z/2-type component on {0,1} (3 classes), B = 2 |
| 4 + 4 | Fib5 on {0,2} or {1,2} | component on {1,2} or {0,2} (3 classes), B = 1 |
| 2 × 4 | Fib5 on {0,2} or {1,2} | trivial sector V(x⁶) = 1/w(x) on the third label, B = ±2 |

  This refines Round 28 §3.5: components 21–24 are refinements of Fib5 (Lemma 2.4), and every other
  point is Fib5 plus type-(i) components (Theorem 2.3).
* (++−), p = 7, D(W65) (Round 28's 16 primes, 32 points over F₄₉): all pass both derivations of the
  move equations, B is constant on components and Z is additive. 16 points are Ver₇⁺ on all three
  labels (unit = label 0 or label 1, up to gauge), with Z(Y7) = Z(B³) = Z(P120) = −1. The other 16
  are Ver₇⁺ plus a trivial sector V(y⁶) = 1/w(y), B = 2, on Ver₇⁺'s label Y (t = +1): a type-(i)
  component that **shares a label with Ver₇⁺**, with Z = −1 + 2 = 1 on all χ = 1 test spines. This is
  the p = 7 analogue of the label sharing of Round 28 §3.5.

### 5.2 Four-label points of the triangle-rule charts [computed]

`round29_fourlabel_comps.py` decomposes every D(W_c)-piece of §4.3 (after removing the variables that
occur linearly; the decomposition of the full 75-variable ring overflows in Singular's Hilbert-series
routine) and slices the positive-dimensional components:

| D(W_c)-piece | components (dim 0 / 1 / 2) | primes |
|---|---|---|
| (+−+−), p = 7, W23 | 16 (8 / 8 / 0) | 24 |
| (+−+−), p = 7, W70 | 16 (8 / 8 / 0) | 24 |
| (+++−), p = 7, W70 | 192 (144 / 48 / 0) | 240 |
| (+−+−), p = 5, W23 | 118 (96 / 18 / 4) | 140 |
| (+−+−), p = 5, W70 | 102 (80 / 18 / 4) | 124 |
| (+++−), p = 5, W70 | 480 (292 / 156 / 32) | 660 |

Two passes of `round29_fourlabel_points.py`:
* **full checks** on the first 48 points of each piece: U, T1, L̃ and the written-out T (262 144
  colourings) from the Round 25 templates, King's BE, N, L̃ regenerated and evaluated in Python, B per
  triad, identification, state sums on 17 polyhedra and the additivity check;
* **identification** of one point (first root of the first prime) of *every* component, with the
  U, T1, L̃ templates (`--percomp --noT --nosums --noking`).

**p = 7.** All 224 component points (16 + 16 + 192) satisfy the U, T1, L̃ templates, and B is
constant on every triad component. All 144 fully checked points (48 per piece) also satisfy the
written-out T and King's relations, Z is additive, and Z(Y7) = Z(B³) = Z(P120) at every one of them
(values −1, 0, 1, −2). **Every component has exactly one pure-null triad component, and it is Ver₇⁺**
(17 classes, up to gauge), on {0, 1, 2} (W23-piece of (+−+−)), on {0, 3, 2} (W70-pieces), or on
{1, 3, 2} with label 1 as its unit ((+++−)). The rest are type-(i) components:
* trivial sectors V(x⁶) = 1/w(x) (B = 2 or −3), also on Ver₇⁺'s label Y;
* Z/2-type components with 3 classes (triads (y,y,y), (y,z,z)) on two labels, B ∈ {−3, −2, 1};
* an 11-class component on three labels with B = −2, and a refinement of a trivial sector to two
  labels (11 classes, B = −3);
* several of these at once, sharing labels with Ver₇⁺ and with each other.

| piece | components: pure-null part + type-(i) parts (number of components) |
|---|---|
| (+−+−) W23 | Ver₇⁺{0,1,2} alone (4); + trivial on Y (4); + Z/2-type on {2,3}, B = −3 (8) |
| (+−+−) W70 | Ver₇⁺{0,3,2} alone (4); + trivial on Y (4); + Z/2-type on {1,2}, B = −3 (8) |
| (+++−) W70 | Ver₇⁺{0,3,2} or Ver₇⁺{1,3,2}, alone or with one or two type-(i) components among those above (192 in 23 patterns) |

**p = 5, (+−+−).** All 220 component points (118 + 102) satisfy the U, T1, L̃ templates and B is
constant on components. The 96 fully checked points also satisfy T and King's relations, Z is
additive and Z(Y7) = Z(B³) = Z(P120) at each of them. **Every pure-null triad component is
identified**, and each is the null sector of a spherical fusion category:
* Fib5 on a pair of labels {unit, τ} (unit 0 or 2), sometimes two disjoint copies
  (Fib5{0,1} + Fib5{2,3}, Fib5{0,3} + Fib5{2,1});
* the Deligne product **Fib5 ⊠ VecZ2** (19 classes, connected, on all four labels);
* the Deligne product **Fib5 ⊠ Fib5** (33 classes, connected, on all four labels; 32 components in each
  of the two pieces);
* Fib5 ⊠ VecZ2 together with a second pure-null Fib5 on its two odd labels {(1,g), (τ,g)} (16
  components in each piece). Here two null sectors share labels: the Fib5 copy uses exactly the triads of odd
  g-parity, which the product does not use.

The type-(i) parts are trivial sectors and Z/2-type or 11-class components with B ∈ {−2, 1, 2}, as
at p = 7. Round 28's Proposition 5.1 (products) and Theorem 2.3 give Z(Y7) = Z(B³) for all of these
directly.

**p = 5, (+++−).** All 480 component points satisfy the U, T1, L̃ templates, and B is constant on every triad
component. Every component has exactly one pure-null triad component; since only label 3 has
t = −1, τ = 3 throughout:
* Fib5 on a pair {u, 3} (256 components);
* refinements of Fib5, with the unit split into two or three labels (128 components). The
  automatic merge test found 64 of them. The other 64 (21 classes on {1, 2, 3}, unit split into
  {1, 2}) share labels 1, 2, 3 with an 11-class type-(i) component (B = 2). Because the test was run
  on the whole point, the shared labels hid them. On the restricted component they are identified as
  refinements of Fib5 (`round29_fourlabel_identfix.py`). Their V-values are exactly the pull-back of
  Fib5 along 1, 2 ↦ unit, 3 ↦ τ, and their state sums equal those of Fib5 on all 17 polyhedra
  (`round29_fourlabel_refcomp.py`);
* **a 19-class component on all four labels that is not identified (96 components).**

Each component also has 0–2 type-(i) parts:
* trivial sectors (B ∈ {±1, −2});
* 3-class Z/2-type components (B ∈ {1, ±2});
* 10-, 11- or 18-class components on 2–4 labels (B ∈ {±1, ±2}), some of them refinements.

By Theorem 2.3 these depend only on (π₁, χ).

*The twisted component.* Its triads are 000, 011, 022, 033, 123, 223, 333, so its fusion rules are
those of Fib ⊗ Z/2 with g = 1, τ = 3, τg = 2. It has w = (1, 1, −2, −2), so w(x)/w(0) is
multiplicative (d_g = 1, d_τ = d_τg = 3 = φ mod 5), and t = (+, +, +, −).
* It is not a product solution: a product has t(τg) = t(τ)t(g) = −t(g), but here
  t(τg) = t(g) = +1.
* Compare it with Fib5 ⊠ VecZ2 (ε = 1) under 0 ↦ 0, g ↦ 1, τ ↦ 3, τg ↦ 2 (`round29_fourlabel_twist.py`).
  The 19 V-values agree except on one class, (g, τ, τg, τg, τ, τg) (chart class (1,2,3,3,2,2)), where
  the sign is opposite. The sign gauge cannot remove this sign, and t(τg) is flipped.
* So the component is the product with a **Hamiltonian-path sign twist** at τg: flip t(τg), and
  negate V on the classes whose τg-edges form a Hamiltonian path of the tetrahedral graph (here
  exactly one class).
* This is not a general symmetry of King's relations (`round29_fourlabel_twistrule.py`). Applied to
  Fib5 ⊠ VecZ2 at the label τg it gives a solution again (0 violations of U, T1, L̃, T). Applied at g
  or at τ, or to Fib5 ⊠ Fib5 at τ⊠τ, it violates U, and for Fib5 ⊠ Fib5 also T1, L̃ and T.
* The 48 fully checked points of this piece all contain the twisted component. All of them satisfy
  both derivations of the move equations (templates U, T1, L̃, T, and King's BE, N, L̃ regenerated),
  Z is additive, and the acyclic spines (abalone, Bing, Y7 in two encodings, Y3, Y5, Y9,
  `V2_9_thick`, P120) all take the B³ value [computed].
* The state sums of the twisted component alone equal those of Fib5 ⊠ VecZ2 on all 17 test
  polyhedra, controls included [computed (one implementation)].

Notes on the reference list:
* The reference VecZ2 with ω = −1 (V(0,g,g,g,g,0) = −1) in `points.py` is not a solution in King's
  normalisation (7 U and 10 T violations), and neither are its products with Fib5.
* So the products compared against are Fib5 ⊠ VecZ2 with ε = ±1 (ε does not change V) and
  Fib5 ⊠ Fib5.

Reading [heuristic]. The twisted component has the fusion rules, the |V|-values, the weights and,
on 17 polyhedra, the state sums of Fib5 ⊠ VecZ2. Only t and one sign differ. Two explanations fit:
* it is a second presentation of the same TQFT, with t changed by a twist that exists only for
  this support;
* or it is the null sector of a Z/2-extension of Fib5 that is not a product.

In characteristic 0, the Z/2-extensions of Fib are only Fib ⊠ Vec^ω_{Z/2}, because
BrPic(Fib) = 1 (Etingof–Nikshych–Ostrik). That classification needs nonzero global dimension, and
Fib5 has global dimension 0, so it does not apply here [external + heuristic]. If the component comes
from no fusion category, it is a counterexample to Conjecture 2.5. In every case it gives Y7 the B³
value.

## 6. Status of the decisive questions

| question | status |
|---|---|
| 1. four-label charts at p = 5, 7 | full sign classes **open** (memory); triangle-rule charts (+++−), (+−+−) closed at p = 5 and 7, with TV(Y7) − TV(B³) ∈ I [computed (one CAS)]; Ver₁₁⁺ sub-charts closed at p = 11 |
| 2. integer certificates | two labels complete (for all p, with a second check); three labels **open** (time-outs); four labels: Ver₁₁⁺ sub-charts, only the odd primes 5 and 7 (18 of 21 classes; consistent with F_p-bases at p = 3, 5, 7, 11, 13) |
| 3. structure theorem | decoupled half **proved** (Theorem 2.3, any field, label sharing allowed); fusion half = Conjecture 2.5, **open**; test case: the twisted component of §5.2 |
| 4. new points | one new pure-null component (sign-twisted Fib5 ⊠ VecZ2, p = 5), checked by both derivations, with Y7 = B³ at all its points; no separating point |

The disproof standard is not met: no state sum separating Y7 from B³ was found, and in every closed
chart TV(Y7) − TV(B³) lies in the chart ideal.

## Reproduction

All heavy commands ran as `nice -n 10 bash -c 'ulimit -v 3000000; …'`, single-threaded. Scratch:
`/tmp/claude-0/s/481689775154/scratchpad/fourlabel/`.

Charts (`E = experiments`):
```
python3 -B E/round29_fourlabel_gen.py --char 11 --wvals x,x,x,x --polys core --rule ver11_0134 -- triv4 +--+ ver11_0134_p11.sing
   # likewise ver11_0123 (+-+-), ver11_0124 (+-++), ver11_0234 (++-+)
python3 -B E/round29_fourlabel_gen.py --char 7 --wvals x,x,x,x --polys core --rule ver11_0123 -- triv4 +++- tri_pppm_p7.sing
   # likewise p = 5 and the signs +-+-;  --list prints the rules
python3 -B E/round26_nilpotent_gen.py --char 7 --wvals x,x,x,x --polys core -- triv4 +++- triv4_pppm_wxxxx_p7.sing   # full chart
python3 -B E/round29_fourlabel_gen.py --char 7 --wvals x,x,x,x --polys core --rule unit -- triv4 +++- triv4u_pppm_p7.sing
```
Splitting, per chart (self-odd list from the chart's class table; `out` = output directory):
```
python3 -B E/round29_fourlabel_dchart.py <chart> sq        out --so <SO list>
python3 -B E/round29_fourlabel_dchart.py <chart> cover:W70 out --so <SO list>
python3 -B E/round29_fourlabel_dchart.py <chart> free      out --so <SO list>
python3 -B E/round29_fourlabel_dchart.py <chart> dchart:W70 out --so <SO list> --points
python3 -B E/round29_fourlabel_comps.py out/<chart>_stripped.sing out/<chart>_dchart_W70.gb comps.out --slices 2,3
python3 -B E/round29_fourlabel_points.py <chart> comps.out +++- --maxpts 48 --json points.jsonl       # full checks
python3 -B E/round29_fourlabel_points.py <chart> comps.out +++- --percomp --noT --nosums --noking --json ident.jsonl
python3 -B E/round29_fourlabel_y9.py <chart> out/<chart>_free.gb out/<chart>_dchart_W70.gb
```
Integer constants and certificates:
```
python3 -B E/round29_fourlabel_dchart.py triv2_pm_wxx_Q.sing zconst:W10 out --so W4,W7,W9,W10
python3 -B E/round29_fourlabel_liftcert.py make  triv2_pm_w1x_Q.sing W9,W10 lift
python3 -B E/round29_fourlabel_liftcert.py check triv2_pm_w1x_Q.sing W10 lift/triv2_pm_w1x_Q_lift_W10.txt
python3 -B E/round29_fourlabel_gen.py --char 0 --wvals x,x,x,x --polys core --rule ver11_0134 -- triv4 +--+ ver11_0134_Q.sing
python3 -B E/round29_fourlabel_dchart.py ver11_0134_Q.sing zconst:W5 zout --so W5,W12,W16,W17,W18,W19,W20,W22,W28 --timeout 240
python3 -B E/round29_fourlabel_gen.py --char 5 --wvals x,x,x,x --polys core --rule ver11_0124 -- triv4 +-++ ver11_0124_p5.sing
python3 -B E/round29_fourlabel_dchart.py ver11_0124_p5.sing dchart:W5 out --so W5,W17,W18,W19,W20,W21   # F_p check of N_c (p = 3, 5, 7, 13)
```
The (+++−) p = 5 components (§5.2; run in the directory of the chart and its D(W70) components):
```
python3 -B E/round29_fourlabel_twist.py     tri_pppm_p5.sing out/tri_pppm_p5_dchart_W70_comps.out 1        # vs. products, state sums
python3 -B E/round29_fourlabel_twistrule.py                                                                # the twist rule on products
python3 -B E/round29_fourlabel_refcomp.py   tri_pppm_p5.sing out/tri_pppm_p5_dchart_W70_comps.out 125 21   # 21-class refinement
python3 -B E/round29_fourlabel_identfix.py  tri_pppm_p5.sing out/tri_pppm_p5_dchart_W70_comps.out ident_tri_pppm_p5_dchart_W70.jsonl +++-
```
Structure checks:
```
python3 -B E/round29_fourlabel_bconst.py <chart> --run            # W_K (B(tau_i) - B(tau_j)) mod the chart
python3 -B E/round29_fourlabel_bconst.py <chart> --gb <stored GB>  # reuse a stored basis
python3 -B E/round29_fourlabel_beonly.py triv2 0 be_triv2_Q.sing; Singular -q be_triv2_Q.sing   # BE only
python3 -B E/round29_fourlabel_refine.py                           # Lemma 2.4 checks
python3 -B E/round29_fourlabel_points.py triv3_ppm_wxxx_p5.sing <Round 28 facstd primes> ++- --json ...
```
Files written in this round (all new):
* programs: `experiments/round29_fourlabel_{gen,dchart,comps,points,y9,bconst,beonly,refine,liftcert,msolve,twist,twistrule,refcomp,identfix}.py`
  (`msolve.py` is an msolve runner for D(W_c)-charts that was prepared but not used for any result);
* results: `results/round29_fourlabel_ver11_p11.jsonl` (§4.2), `…_tri_p57.jsonl` (§4.3),
  `…_tri_points.jsonl.gz`, `…_tri_ident.jsonl.gz` and `…_tri_comps.log` (§5.2), `…_full_unit_p7_oom.jsonl`
  (§4.1), `…_zconst_2label.txt` (§3.2), `…_zconst_4label.jsonl` and `…_zconst_4label_fpcheck.txt` (§3.4), `…_bconst.txt` (§2.2),
  `…_refine.log` (§2.4), `…_r28_points_p5.jsonl.gz`, `…_r28_points_p7.jsonl` (§5.1), `…_y9.txt` (§4.4),
  `…_lift3.log` (§3.3), `…_twist.txt` (§5.2: the twisted component, the twist rule, the 21-class
  refinement and the re-identification);
* certificates: `certificates/round29_fourlabel_gb.tar.gz` (Gröbner bases of R/𝔰 and of every
  D(W_c)-piece of §4.2–4.3, component files, ℤ-basis outputs, lift cofactors).

## Leads for Round 30

1. **Identify the sign-twisted Fib5 ⊠ VecZ2 (§5.2), then attack Conjecture 2.5.** By Theorem 2.3,
   Conjecture 2.5 is now the only structural gap between the null-sector route and gap G1, at all
   points and for all label sets, and this component is its sharpest test. Concrete steps:
   (a) Decide whether the twist preserves every state sum. The twisted and untwisted solutions
   differ only in t(τg) and in the sign of one class, so a sign-cocycle argument on coloured special
   polyhedra might show Z' = Z everywhere. Alternatively, evaluate more polyhedra: lens spaces,
   S¹ × S², and the FQW census.
   (b) Look for a non-product Z/2-extension of Fib5 in characteristic 5 that realises the
   component. Such an extension can exist only because dim Fib5 = 0 there, so ENO's classification
   does not apply.
   (c) If neither works, the component is a pure-null solution that comes from no fusion category.
   Then compute its state sums on every available balanced presentation of the trivial group,
   AK(n) and the Miller–Schupp family, because this is where a separation could still live.
   For the conjecture in general: show that a connected pure-null solution has a unit up to
   refinement (using N and L̃), read off a multiplicity-free fusion ring, and show that BE + N are
   the pentagon and orthogonality of an F-symbol. Two small fixes to `round29_fourlabel_points.py`
   should be carried over: run the merge test on the restricted component, and replace the ω = −1
   VecZ2 references, which are not King solutions.
2. **Four labels without dead labels and refinements.** The full four-label D(W_c)-pieces are too big
   because they contain dead labels with free weights, decoupled trivial sectors and refinements, all
   of which are harmless by Lemmas 2.1 and 2.4. Restrict to *primitive* connected solutions: choose a
   spanning set of linking classes of one triad component and invert it (Rabinowitsch), add the
   pure-null generators W_K·B(τ), and quotient the sign gauge (fix one sign per triad). Each such chart
   is much smaller; the triangle rule (§4.3) shows that four-label charts close in minutes once the
   support is constrained. The other 14 sign patterns of the triangle rule are the cheapest next step.
3. **Integer constants for three labels and for the triangle rule.** The ℤ-bases of the Ver₁₁⁺
   sub-charts take seconds to minutes per class (§3.4), but the three-label charts did not finish.
   Use per-class lifts of W_c in the D(W_c)-chart with the pure-null generators added, or a modular
   approach that certifies the unit ideal over F_p for all p not dividing an explicit D (a lift with
   tracked denominators). Then compute J_c ∩ ℤ for the triangle-rule charts, whose F_p-bases have
   82–1 897 elements. This would show, for all p at once, whether any prime other than 5 and 7
   carries self-odd points with three labels or in the SO(3)-type four-label ansätze.
