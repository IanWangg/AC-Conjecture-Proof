# Round 25, track `statesum`: the local move equations for state sums on special polyhedra, validated three ways; every two-label solution over every commutative ring, and four three-label families, take the same value on the AK(3) fake surface Y7 as on Bing's house — no disproof

2026-12-13. Researcher slug `statesum`. **No disproof is claimed. No separation was found.**

## Summary

The task: find new state-sum invariants of 3-deformation (labels on 2-cells, weights at true vertices, true edges and 2-cells, extra data for twisted 2-cells) that escape the known reductions to homology, and evaluate them on a contractible special polyhedron for AK(3). Findings:

1. **Move equations (§1, proved; checked by computer).** I write out the exact polynomial system a state sum must satisfy to be invariant under four moves:
   - T: the 2-3 move, Matveev T2;
   - U: Fagan–Qiu–Wang's U = King's N = Matveev T3;
   - Matveev's V-move T1;
   - King's L̃.

   This is done for an arbitrary finite label set L with the trivial involution, optional edge weights, and twisted 2-cells weighted by w(c)t(c) with t² = 1. The **twist factors** are determined and proved:
   - U multiplies by t(x)·t(a)t(b)t(c)t(d)t(e)t(f);
   - L̃ multiplies by t(g)t(c);
   - T and T1 have no twist factor.

   Four validations:
   - (a) a substitution identity on random polyhedra (0 mismatches in 276 move instances);
   - (b) my twistedness test agrees with the Fagan–Qiu–Wang (FQW) flags on all 4,934 fake surfaces of complexity 1–4;
   - (c) an independent second implementation (dual face pairings of tetrahedra) agrees on 548 state-sum polynomials, and a negative control is caught;
   - (d) classical data. Under Fibonacci fusion rules, the Fibonacci (SO(3)₃) Turaev–Viro 6j-symbols (w₁ = φ, V(τ⁶) = −1/φ²) appear as components of the solution set of the T-equations. They violate the U-equations for every choice of twist signs, as expected for 3-manifold invariants. The Z/2 homological models satisfy every equation.
2. **Two labels, every commutative ring (§3.1–3.2, computed).** Take the ideal I_TU of the T- and U-equations with |L| = 2: 93 generators plus t_i² − 1, in 15 variables.
   - Over Q it is radical, of dimension 2, with 29 minimal primes.
   - It already contains every T1- and L̃-equation, so it is King's full ideal for these conventions.
   - Over **Z** (strong Gröbner basis), the following lie in I_TU:
     - TV(Y7) − TV(abalone), where Y7 is the 7-vertex fake surface that Fagan–McCammond prove 3-deformation equivalent to the AK(3) presentation complex;
     - TV(Bing) − TV(abalone);
     - the same difference for nine FQW surfaces, including the acyclic but non-contractible dodecahedral spine 5.28.136 of the Poincaré sphere.

     The same holds with **edge weights** (19 variables), over Q and over Z.
   - It also holds over Z with an **independent twisted-cell weight u**, i.e. dropping t² = 1, both without and with edge weights (§3.2b). This uses the complete U-system over all ways the six sheets at a vertex can lie on 2-cells. A deliberately incomplete U-system fails the same test even for Bing's house against the abalone, so the membership test is not vacuous.
   - Hence: for **every commutative ring R** — including F_p[ε]/(ε²), Z/p^k and other non-reduced rings — and every |L| = 2 solution, the value on Y7 equals the value on Bing's house. No invertibility, symmetry or unitarity is assumed.
3. **Two labels are mod-2 homological (§3.3, computed; general statement conjectured).** I enumerated special polyhedra with one or two true vertices as face pairings of tetrahedra, keeping 306 of them with 22 integral homology types. On these, the normal form of the state sum modulo I_TU is exactly
   NF(P) = V000000·w₀^{χ+1} + V011111·[(w₀+w₁)^{χ+1} − w₀^{χ+1} − w₁^{χ+1}] + V111111·w₁^{χ+1} + (2^{h₂} − 1)(V001100 + V011110 − 2V011111)·w₁^{χ+1},
   with h₂ = dim H₂(P; Z/2). So the invariant is determined by χ and the mod-2 Betti numbers: 10 classes and 10 normal forms. It cannot see π₁, and t never appears.
4. **Three labels under admissibility ansätze (§3.4, computed).** I used four fusion-rule patterns (Ising, Rep(S₃), Fibonacci ⊕ an invertible label, SO(3)₅-type), imposing only the T- and U-equations and King's "V vanishes on inadmissible triads".
   - Every ideal is radical over Q.
   - TV(P) − TV(abalone) lies in the ideal **over Z** for every test polyhedron, including Y7 and the Poincaré spine.
   - Caveat: the Ising pattern admits only the zero colouring on these polyhedra, so that test is vacuous. The SO(3)₅ test is not: its Y7 polynomial has 64 terms.
5. **What this rules out, and what it does not.** All statements concern state sums that satisfy the *local* move equations — equivalently, King's ideal Turaev–Viro invariant for these label sets. A state sum that is invariant without satisfying the local equations is not excluded. Also open:
   - the generic three-label system without an ansatz (66 vertex orbits);
   - labels with a non-trivial involution;
   - twisted-face weights not of the form w·t with t² = 1 for three or more labels (for two labels this case is covered in §3.2b).

## 0. Setting and conventions

**Special polyhedra.** A special polyhedron (fake surface) has true vertices whose links are K₄, triple edges, and open-disk 2-cells; I assume at least one true vertex. I encode it as in FQW (arXiv 2412.12293 and github lucasfagan/fake-surfaces): a list of 2-cells, each a cyclic word in signed edge labels.
- The **ends** of edge e are (e,0) = tail and (e,1) = head.
- Each corner of a 2-cell joins the arrival end of one letter to the departure end of the next.
- A **true vertex** is a class of ends under corners. A polyhedron is special iff every class has 4 ends and the 6 corners at it form K₄ (implementation A: `experiments/round25_statesum_core.py`, class `Poly`).
- The link K₄ of a vertex v has **nodes** = the 4 ends at v and **arcs** = the 6 sheets of 2-cells through v.

**Twisted 2-cells.** The neighbourhood of the boundary curve of a 2-cell is a T-bundle (Y × [0,1] glued by a permutation of the two non-cell wings). The 2-cell is *twisted* iff this gluing is the transposition. These are King's twisted 2-strata (Habilitation, Jena) and FQW's non-trivial T-bundles. Implementation A computes the holonomy corner by corner (`Poly.twisted`). Implementation B (`experiments/round25_statesum_dual.py`) computes it as "the dual tetrahedron edge class is glued to itself with reversed orientation", using union-find with a parity bit.

**State-sum data** (label set L = {0,…,m−1}, trivial involution, coefficients in a commutative ring R):
- V: {S₄-orbits of colourings of the 6 arcs of K₄ by L} → R (the vertex weight);
- w: L → R (2-cell weight); t: L → R with t(i)² = 1 (twist weight);
- optionally E: {multisets of 3 labels} → R (edge weight).

For a colouring c of the 2-cells:

  Z(P) = Σ_c Π_{2-cells f} w(c_f) t(c_f)^{[f twisted]} · Π_{true vertices v} V(c|link(v)) · Π_{true edges e} E(c|wings(e)).

*Why S₄ and S₃ symmetry are forced (proved).* The star of a true vertex is the cone on K₄, and every automorphism of K₄ is realised by a self-homeomorphism of the star. So a weight that depends only on the polyhedron must be invariant under all of Aut(K₄) = S₄. Likewise, a triple edge has the theta graph as link, so E must be S₃-symmetric. A twisted and an untwisted 2-cell are distinguished intrinsically, so they may carry different weights; I write the twisted weight as w·t.

*On t² = 1.* Let r(c) be the ratio of twisted to untwisted weight. The U-move flips the twistedness of each sheet through the vertex (§1). Writing the U-equation once with sheet c untwisted before the move and once with it twisted gives r(c)·S = r(c)^{−1}·S for the relevant right-hand-side sum S. Hence (r(c)² − 1)S = 0 for every S that occurs. **In an integral domain, r(c)² = 1 is therefore forced** whenever some such S ≠ 0. Over rings with zero divisors it is a genuine restriction. For |L| = 2 it is removed in §3.2b, where the twisted weight u is an independent variable.

*On edge weights.* Over an algebraically closed field, E can be absorbed: put V′(colouring) = V(colouring)·Π_{4 nodes} √E(node triad). Every true edge has exactly two ends and both see the same wing triple, so Z_{V,w,t,E} = Z_{V′,w,t}. Each move equation with E is equivalent to the same equation for V′, because the boundary nodes contribute the same √E factors on both sides. Over Z or non-reduced rings no square roots need exist, so I keep E in §3.2.

**Notation for vertex weights.** V(a b c; f e d) is the weight of the colouring of K₄ with nodes A, B, C, D and a = AB, b = BC, c = AC, f = CD, e = AD, d = BD. This is King's |a b c; f e d|. The node stars, i.e. the triads at the four ends, are A: {a,c,e}, B: {a,b,d}, C: {b,c,f}, D: {d,e,f}.

## 1. The move equations (proved)

Each move replaces a neighbourhood N of one or two true vertices by a new local piece N′. N and N′ have the same boundary. 2-cells meeting ∂N keep their colours, and N′ contains new 2-cells ("internal colours").

**Lemma 1 (locality).** Fix colours on all 2-cells meeting ∂N. Then Z(P) and Z(P′) differ only in three things:
- the product of vertex and edge weights inside N, versus inside N′;
- the weights w (and t) of the new 2-cells of N′, summed over their colours;
- for each 2-cell f through N, the factor t(c_f)^{δ_f}, where δ_f ∈ Z/2 is the change of twistedness of f.

*Proof.* Every other factor of Z refers to vertices, edges or 2-cells outside N, or to 2-cells whose colour and twistedness are unchanged. ∎

**Lemma 2 (twist parities are local constants).** For each move template, every sheet s through N has a parity δ_s ∈ Z/2 depending only on the position of s in the template. The twistedness of a 2-cell f changes by δ_f = Σ_{sheets s of f through N} δ_s.

*Proof.* The T-bundle holonomy of f is the composite, along ∂f, of the local wing transports at the corners of f. The move replaces the transport across N, from the entry end to the exit end of each sheet, by the composite transport along the new path in N′. Both are bijections between the same two pairs of boundary wings, which are boundary data. So they differ by a permutation of 2 elements, determined by the template alone. ∎

The constants δ_s were computed once per template and then confirmed on every random instance of §2(a):
- U: δ = 1 on all six sheets, and the new bigon is twisted;
- T1: δ = 0 everywhere, and both new 2-cells are untwisted;
- L̃: the new 2-cell g is twisted, h is untwisted, the sheet c flips, the others do not;
- T: δ = 0, and the new triangle is untwisted.

Since t² = 1, the factor for a 2-cell meeting N in several sheets is the product of the per-sheet factors.

**Proposition 3 (the equations).** Let (V, w, t, E) satisfy the following identities in R for all labels.

**(T)** For j ∈ L³ (the wings of the internal edge) and c^u, c^w ∈ L³ (the other arcs at the two vertices):

  V(K_u)·V(K_w)·E(j₀,j₁,j₂) = Σ_{J∈L} w(J) · Π_{i=0}^{2} V(K_{z_i}) · Π_{i=0}^{2} E(J, c^u_{i+1,i+2}, c^w_{i+1,i+2}).

Here:
- K_u is the K₄ on ends {e, t₀, t₁, t₂} with arcs (e,t_i) = j_i and (t_i,t_k) = c^u_{ik}; K_w is the same with h_i and c^w.
- K_{z_i} has ends {t_i, h_i, g_{i+1}, g_{i+2}} (indices mod 3) with arcs (t_i,h_i) = j_i, (t_i,g_{i+1}) = c^u_{i,i+1}, (t_i,g_{i+2}) = c^u_{i,i+2}, (h_i,g_{i+1}) = c^w_{i,i+1}, (h_i,g_{i+2}) = c^w_{i,i+2}, and (g_{i+1},g_{i+2}) = J.

This is the Biedenharn–Elliott identity in symmetric form; §2(d) checks it with the Fibonacci 6j-symbols.

**(U)** For all a,…,f:

  V(a b c; f e d) = Σ_{x∈L} w(x) t(x) t(a)t(b)t(c)t(d)t(e)t(f) · V(b f a; x d c) · V(e f a; x c d) · E(x,a,f) E(x,c,d).

This is King's N-equation (Habilitation eq. (3)) for the trivial involution. Matching node stars confirms it: {a,b,d}, {b,c,f}, {a,f,x}, {c,d,x} for the first factor, and {a,c,e}, {d,e,f}, {a,f,x}, {c,d,x} for the second.

**(T1)** For all a,…,f:

  V(a b c; f e d) = Σ_{g,h} w(g)w(h) V(p₁)V(p₂)V(p₃) E(a,e,g)E(b,f,g)E(a,b,h)E(e,f,h).

Here:
- p₁ on ends (B, D, P_A, P_C) has arcs BD = d, BP_A = a, BP_C = b, DP_A = e, DP_C = f, P_AP_C = g;
- p₂ on ends (P_A, P_C, Q_B, Q_D) has arcs P_AQ_B = a, P_CQ_B = b, P_AQ_D = e, P_CQ_D = f, P_AP_C = g, Q_BQ_D = h;
- p₃ on ends (Q_B, Q_D, A, C) has arcs AQ_B = a, CQ_B = b, AQ_D = e, CQ_D = f, AC = c, Q_BQ_D = h.

**(L̃)** For all a,…,f:

  V(a b c; f e d) = Σ_{g,h} w(g)w(h) t(g)t(c) V(v₁)V(v₂)V(v₃) E(a,e,g)E(b,f,g)E(b,e,h)E(a,f,h).

Here:
- v₁ = p₁;
- v₂ on ends (e₁,e₂,e₃,e₄) has arcs g = e₁e₂, h = e₃e₄, e = e₁e₃, a = e₁e₄, b = e₂e₃, f = e₂e₄;
- v₃ on ends (e₃, e₄, A, C) has arcs b = e₃C, e = e₃A, c = AC, f = Ce₄, a = Ae₄, h = e₃e₄.

This is King's eq. (4). Its first right-hand symbol, rendered as "fa eb dg" in the PDF text layer, is |a b g; f e d|.

Then Z is invariant under T^{±1}, U^{±1}, T1^{±1} and L̃^{±1} respectively.

*Proof.* By Lemma 1, Z(P′) is obtained from Z(P) by replacing the local weight by the sum over internal colours of the new local weights. Lemma 2 supplies the twist factors. The identities above say exactly that the two local weights agree for every boundary colouring. Inverse moves follow by reading the identity backwards. ∎

The templates are implemented in `experiments/round25_statesum_equations.py` (functions `lhs_vertex`, `rhs_U`, `rhs_T1`, `rhs_Lt`, `lhs_T`, `rhs_T`). The combinatorial moves are implemented in core (`move_T`, `move_U`, `move_T1`, `move_Lt`).

**Corollary 4 (3-deformation invariance).** If (T), (U) and (L̃) hold, then Z is an invariant of 3-deformation type for special polyhedra with at least two true vertices.
- *Status:* this rests on an external theorem. King, Habilitation, Theorem 13 and its proof: "for special 2-polyhedra with at least two true vertices, 3-deformation equivalence is generated by the moves T, N and L̃".
- The same theorem in Matveev's form is restated by Dynnikov (arXiv 2608.23331, §4.3, Lemma 4.11): T1^{±1}, T2^{±1}, T3^{−1} suffice for non-embeddable polyhedra, with T1 = V-move, T2 = T, T3 = U.
- I impose all four families wherever possible. For |L| = 2, the T1- and L̃-equations are consequences of T and U (§3.1).
- Results stated for the T+U ideal alone are *stronger* blindness statements, because the solution set of the full system is contained in that of T+U.

**Caveat (necessity).** Proposition 3 gives sufficient conditions. Following King, the universal invariant of this form is the coset TV(P) + I in Z[V, w, t, E]/I, where I is generated by the local equations. A function that is invariant without satisfying the local identities is not covered by any result below.

## 2. Validation of the equations and implementations (computed)

All commands run from `/home/user/ac-conjecture-proof/experiments`. Use `python3 -B` so no `__pycache__` is written. FQW data are read from the CSV files of github.com/lucasfagan/fake-surfaces, cloned to a scratch directory given by the environment variable `FQW_DATA`; their code was never executed.

**(a) Substitution identity**, `python3 -B round25_statesum_equations.py` (about 1 s). Polyhedra are grown from the abalone and Bing's house by random T and U moves. For each instance of each implemented move, Z(P′) computed from scratch, with twistedness recomputed, is compared mod p = 1000003 with Z(P) with the local weight replaced by the right-hand side of Proposition 3. Random values are used for all variables.

| labels | edge weights | T | U | T1 | L̃ | mismatches |
|---|---|---|---|---|---|---|
| m = 2 | no | 4 | 7 | 34 | 51 | 0 |
| m = 2 | yes | 2 | 3 | 47 | 44 | 0 |
| m = 3 | no | 3 | 10 | 33 | 38 | 0 |

The cells give the number of instances: 276 in total (`TOTAL MISMATCHES 0`). Random values do not satisfy the equations, so this checks the templates and twist factors against the move implementations. It is not a check that the moves are solved.

**(b) Twistedness and acyclicity versus FQW**, `FQW_DATA=<clone>/data python3 -B round25_statesum_twistcheck.py`. Over all 4,934 fake surfaces of complexity 1–4 (FQW tables), my twistedness agrees with FQW's trivial-T-bundle flags, the vertex count and connectivity agree, and all surfaces are acyclic. Output: `checked 4934 surfaces; mismatches 0`.

**(c) Independent second implementation**, `FQW_DATA=... python3 -B round25_statesum_dual.py`.

*How implementation B works.* It never uses A's corner and stripe machinery. It converts the polyhedron to its dual face pairing: one tetrahedron per true vertex, one glued face pair per true edge. It then recovers 2-cells as edge classes and twisted 2-cells via a parity union-find. It evaluates V on the colouring of the six tetrahedron edges, using the fact that tetrahedron edge {k,l} is dual to the link arc {i,j} = complement.

*What was compared.*
- Polyhedra: abalone, Bing's house, Y7, all 258 FQW surfaces of complexity 1–3, and 20 polyhedra after two random moves.
- Label sets: |L| = 2 with edge weights, and |L| = 3, with size caps.

*Result.* `implementation A vs B: compared 548 polynomials, mismatches 0`.

*Negative control* (recorded in the checks file). Flipping B's twist flags makes the Y7 polynomials differ, as they should. The Y7 polynomial for |L| = 2 with edge weights has 130 monomials and both implementations give twisted flags [T,T,F,F,F,F,F,F].

**(d) Classical data** (Singular script `fib.sing`, written by `round25_statesum_driver.py gen`; see §4).

*Fibonacci.* I impose the Fibonacci fusion rules on the T-equations: V vanishes unless every node star is one of the triads 000, 011, 111. I normalise w₀ = 1 using the symmetry (V, w) ↦ (λV, λ^{−1}w), which preserves (T). The resulting ideal has 44 minimal primes. Four of them contain w₁² − w₁ − 1, one per choice of (t₀, t₁); they are

  w₁² − w₁ − 1 = 0, V(000000) = 1, V(000111)² = w₁ − 1, V(011110) = V(011111) = w₁ − 1, V(111111) = w₁ − 2.

At w₁ = φ these are the symmetric Fibonacci 6j-symbols: 1/√φ, 1/φ, 1/φ and −1/φ². The Galois conjugate w₁ = (1−√5)/2 is the Yang–Lee solution. This confirms the T-template against the Turaev–Viro data.
- On these four components, 7, 3, 7 and 3 of the U-generators, respectively, do not lie in the component. So **the classical Turaev–Viro data satisfy T but not U, for every choice of twist signs.** This is consistent with Turaev–Viro invariants being 3-manifold invariants and not 3-deformation invariants.
- The other 40 components fall into three groups (all with V(011111) = 0):
  - Z/2-type solutions: w₁ = 1, V(000111) = ±1, V(011110) = 1;
  - semion-type solutions: w₁ = −1, V(000111)² = −1;
  - degenerate solutions supported on one or two orbits.
- Exactly 15 components satisfy U. These are the degenerate ones and some Z/2-type ones; no semion-type or Fibonacci component does. Per-component details are in `fib.out`.

*Z/2 homological models.* `python3 -B round25_statesum_z2model.py` takes V = 1 if every node star has even sum and 0 otherwise, w ≡ 1, t ≡ 1 or t(c) = (−1)^c, and E = indicator of even triples or no E. All 704 equations (T, U, T1, L̃) hold in each of the four variants. A proof by hand:
- In (U), x is forced to be a + f = c + d mod 2.
- Admissibility gives a+b+c+d+e+f ≡ x, so the t-product is (−1)^{2x} = 1.

These models evaluate to Z(P) = |H₂(P;Z/2)| with t ≡ 1: admissible colourings are mod-2 2-cycles. With t(c) = (−1)^c, Z(P) = |H₂(P;Z/2)| if the twisted-cell functional vanishes on H₂(P;Z/2), and 0 otherwise.

**(e) The AK(3) polyhedron.** Y7 is encoded from Fagan–McCammond, arXiv 2611.31420, Table 1:
- the 1-skeleton is the Cayley graph of Z/7 with generators 1 and 2;
- the 2-cells are [4 5 0 1]=[4 6 1], [2 3 5]=[2 4 5], [5 6 1 3]=[5 0 2 3], [1 2 4 6]=[1 3 5 6], [6 0 2]=[6 1 2], [3 4 6 0]=[3 5 0], [0 1 3 4]=[0 2 4], and the 7-gon e₀⋯e₆ (`Y7()` in core).

Computed properties:
- special, with 7 vertices, 14 edges and 8 2-cells (lengths 5,4,6,6,4,5,5,7), so χ = 1;
- acyclic, with exactly two twisted 2-cells (the 5-gons [4 5 0 1]=[4 6 1] and [3 4 6 0]=[3 5 0]);
- **π₁(Y7) = 1** by GAP coset enumeration: `python3 -B round25_statesum_y7pi1.py > y7.g && gap -q y7.g` prints `Size of pi1(Y7): 1`.

So the encoded Y7 is contractible. By Fagan–McCammond Theorem A (external), Y7 is 3-deformation equivalent to the AK(3) presentation complex. They also note that every contractible fake surface with at most six vertices 3-deforms to a point (FQW).

## 3. Results

Variable names: V followed by the canonical representative of the S₄-orbit of a colouring, listed in the arc order 01, 02, 03, 12, 13, 23 of the four ends. For |L| = 2 the 11 orbits are:

| name | label-1 arcs form |
|---|---|
| V000000 | no arcs |
| V000001 | one arc |
| V000011 | two adjacent arcs |
| V001100 | two opposite arcs |
| V000111 | a triangle |
| V001011 | a star |
| V001101 | a path |
| V001111 | triangle plus pendant arc |
| V011110 | a 4-cycle |
| V011111 | all but one arc |
| V111111 | all six arcs |

The test polyhedra (file `tv2.sing`) are:
- abalone (1 vertex) and Bing's house (2 vertices);
- Y7;
- FQW 1.1.2, 2.1.1, 2.1.13, 3.1.1, 3.4.14, 4.1.1, 4.9.35, 5.1.1, all contractible;
- 5.28.136, the dodecahedral spine of the Poincaré homology sphere, which is acyclic with non-trivial π₁ (FQW: π₁ maps onto A₅).

### 3.1 Structure of the two-label ideal (computed; `run2.sing`)

The T-equations give 74 distinct generators. T+U gives 93, T+U+T1 gives 112, T+U+L̃ gives 121, and all four give 140. In every case t₀² − 1 and t₁² − 1 are added. The ring has 15 variables over Q, without edge weights.

- dim I_T = dim I_TU = dim I_all = 2.
- Every T1- and every L̃-generator lies in I_TU, and every Gröbner basis element of I_all lies in I_TU. Hence **I_all = I_TU**.
- radical(I_TU) = I_TU: I_TU is radical.
- I_TU has 29 minimal primes, 16 of dimension 1 and 13 of dimension 2.

On each prime, the state sum of every test polyhedron reduces to the same element. Over the 29 primes these elements are 0, w₀, w₁, 2w₁ and w₀ + w₁ (`run3.sing`).

### 3.2 Two labels: blindness over every commutative ring (computed)

For every test polyhedron P, TV(P) − TV(abalone) reduces to **0** modulo a Gröbner basis of I_TU in each of these cases:
- over Q (`run3`);
- over F₂, F₃, F₅, F₇ (`runp2`, `runp3`, `runp5`, `runp7`; Gröbner basis sizes 69, 69, 104, 69);
- over **Z** (`runZ`; Singular strong Gröbner basis over `integer`, 110 elements, 53 s).

The same holds for the edge-weight ideal (93 generators plus t-relations, 19 variables): over Q (`runE_q`: dimension 6, 193 Gröbner basis elements, about 60 s) and over **Z** (`runE_z`: dimension 7, 442 Gröbner basis elements, 2 s).

**Corollary 5 (computed).** Let R be any commutative ring. Take any m = 2 data (V, w, t, E) over R, with E possibly absent and no invertibility assumed, satisfying (T), (U) and t² = 1. Then

  Z_R(Y7) = Z_R(Bing) = Z_R(abalone) = Z_R(P) for all P in the test list, including the Poincaré spine.

*Proof.* The difference lies in the ideal generated over Z by the move polynomials, so it vanishes under every ring homomorphism Z[variables] → R that kills those generators. ∎

The trust base is Singular 4.3.2's strong Gröbner basis and normal form over Z; there is no cofactor certificate (see §5). In particular, non-reduced rings such as F_p[ε]/(ε²) and Z/p^k give nothing new for two labels.

### 3.2b Two labels with an independent twisted weight (computed)

`experiments/round25_statesum_general.py` replaces w·t by an independent variable u (u₀, u₁), with no relation between u and w. Twisted 2-cells carry u and untwisted ones carry w.

*The U-equations in this model.* When the U-move is applied at a vertex v, a 2-cell that meets v in k sheets flips its twistedness iff k is odd (Lemma 2), and its weight occurs once. So for every boundary colouring and every partition of the six sheets into monochromatic blocks (sheets on the same 2-cell), we impose

  V(a b c; f e d) · Π_{odd blocks B} W_{σ_B}(c_B) = Σ_x u(x) V(b f a; x d c) V(e f a; x c d) [E(x,a,f)E(x,c,d)] · Π_{odd blocks B} W_{1−σ_B}(c_B),

with W₀ = w, W₁ = u, and σ ranging over all twistedness states of the odd blocks. Even blocks cancel, as in King's convention. The T-equations are as before, since T changes no twistedness.

*Size.* This gives 596 U-generators plus 74 T-generators in 15 variables. With edge weights (`--E`) the counts are the same, in 19 variables.

*Check of the state sum.* With u = w·t and t = ±1, the new state sum agrees numerically with the t-model on Y7 and Bing's house, with and without E.

*Result over Z.* `round25_statesum_general.py DIR --full` followed by `Singular -q DIR/rungen_z.sing` gives dimension 5, 198 Gröbner basis elements, about 4 s. **TV(P) − TV(abalone) reduces to 0 for every test polyhedron**, Y7 and the Poincaré spine included.

*With edge weights.* `--full --E` (19 variables): dimension 9, 1166 Gröbner basis elements, 93 s. Again **every difference reduces to 0 over Z**.

*Negative control.* Without `--full` (`round25_statesum_general.py DIR`), only the partition into six distinct 2-cells is imposed: 262 U-generators. This system is not sufficient for invariance; the abalone's vertex, for instance, has its six sheets on two 2-cells. In that ideal, TV(Bing) − TV(abalone) and TV(1.1.2) − TV(abalone) do **not** reduce to 0 over Z, and neither does the difference for Y7. This shows that the membership test is sensitive to missing equations.

**Corollary 5b (computed).** Take the most general two-label local data: V, w, an independent twisted weight u and edge weights E, over an arbitrary commutative ring R, satisfying the complete T- and U-systems, with no other relation and no invertibility. Then Z_R(Y7) = Z_R(Bing) = Z_R(abalone), and the same holds for every other test polyhedron, including the Poincaré spine.

### 3.3 Two labels: the invariant is mod-2 homological (computed on 306 polyhedra; conjectured in general)

*The sample.* `python3 -B round25_statesum_enum.py n out.json` for n = 1, 2 enumerates every face pairing of n tetrahedra, keeps the connected special duals, and records their integral homology and #Hom(π₁, G) for G = Z/2, Z/3, S₃, A₄. It keeps at most 3 polyhedra per class of (multiset of 2-cell lengths, twisted pattern, homology). The result is 33 one-vertex and 273 two-vertex polyhedra (`results/round25_statesum_enum{1,2}.json`). They cover 22 integral homology types, with χ from −1 to 4 and H₁ ranging over 0, Z, Z², Z/2 to Z/8, and others. They also include pairs with equal homology but different π₁; for example, b₁ = 1 with #Hom(π₁, A₄) = 36 versus 12.

*The test.* All 306 state sums are reduced modulo I_TU over Q (`hom.sing`; grouping by `round25_statesum_driver.py homparse`).

*The result.* There are 10 distinct normal forms, and they correspond bijectively to the 10 values of (χ, h₂), where h₂ = dim H₂(P;Z/2) = χ − 1 + dim H₁(P;Z/2). Explicitly,

  NF(P) = V000000·w₀^{χ+1} + V011111·[(w₀+w₁)^{χ+1} − w₀^{χ+1} − w₁^{χ+1}] + V111111·w₁^{χ+1} + (2^{h₂} − 1)·(V001100 + V011110 − 2·V011111)·w₁^{χ+1}.

This was checked against all 10 printed normal forms. For example:
- (χ, h₂) = (−1, 0) gives V000000 − V011111 + V111111;
- (1, 0), which includes every acyclic polyhedron, gives V000000w₀² + 2V011111w₀w₁ + V111111w₁²;
- (4, 3) gives the coefficient 7 = 2³ − 1.

No homology type carries two normal forms, the twist variables never occur, and torsion of odd order is invisible. Since I_TU is radical, two different normal forms are separated by some Q̄-point, and equal normal forms agree on all Q-algebra points. So on this sample, **the universal two-label invariant is exactly (χ, |H₂(P;Z/2)|)**, a homology invariant. It is not multiplicative in any useful sense beyond that of |H₂(·;Z/2)|.

*Conjecture 6.* The formula holds for every special polyhedron.

### 3.4 Three labels, admissibility ansätze (computed)

`python3 -B round25_statesum_admissible.py 3 NAME TRIADS PREFIX [char]` builds the T+U equations with V set to zero on colourings with an inadmissible node triad (King's simplifying assumption). The full three-label system has 66 vertex orbits and was not attempted.

| ansatz (admissible triads) | V orbits | generators | variables | dim over Q | radical | minimal primes | GB size over Z | TV(P) − TV(abalone) |
|---|---|---|---|---|---|---|---|---|
| Ising (000, 011, 022, 112) | 8 | 44 | 14 | 3 | yes | 28 | 30 | 0 over Q and Z for all P (vacuous: only the zero colouring is admissible on the test polyhedra) |
| Rep(S₃) (000, 011, 022, 122, 222) | 11 | 70 | 17 | 3 | yes | 44 | 82 | 0 over Q and Z for all P |
| Fib ⊕ invertible (000, 011, 111, 022, 122) | 11 | 64 | 17 | 3 | yes | 70 | 68 | 0 over Q and Z for all P |
| SO(3)₅-type (000, 011, 022, 111, 112, 122) | 17 | 158 | 23 | 3 | yes | 72 | 169 | 0 over Q and Z for all P (Y7 polynomial has 64 terms) |

On every minimal prime, each test polyhedron, Y7 and the Poincaré spine included, gives the same value as the abalone. Examples of these values: 0, w_i, 2w₂, w₁ + w₂, w₀ + w₂, w₂/2.

### 3.5 Structural remark (external, plus Lemma 1)

FQW reduce every contractible fake surface of complexity at most 6 to the abalone by T^{±1} and U^{±1} moves, and their certificates are public. Therefore *any* T+U-invariant, local or not, is constant on contractible special polyhedra with at most 6 vertices. Y7 has 7 vertices, so it is the first contractible test that is not automatic. The Poincaré spine 5.28.136 is acyclic but not contractible; that every family above gives it the abalone's value shows these invariants see neither π₁ nor simple homotopy type.

## 4. Reproduction

From `/home/user/ac-conjecture-proof/experiments`. Every Singular run is single-threaded; run them under `nice -n 10` with `ulimit -v 3000000`. The |L| = 2 runs and the general-model runs were repeated under this cap, and the outputs were identical. The three-label ansatz runs, which are small, were run before the cap was introduced.

```
python3 -B round25_statesum_equations.py               # §2(a)
FQW_DATA=<fake-surfaces clone>/data python3 -B round25_statesum_twistcheck.py   # §2(b)
FQW_DATA=... python3 -B round25_statesum_dual.py        # §2(c)
python3 -B round25_statesum_z2model.py                  # §2(d), Z/2 models
python3 -B round25_statesum_y7pi1.py > y7.g && gap -q y7.g   # §2(e)
python3 -B round25_statesum_enum.py 1 e1.json; python3 -B round25_statesum_enum.py 2 e2.json  # §3.3 (32 s)
FQW_DATA=... python3 -B round25_statesum_driver.py gen DIR e1.json e2.json   # writes all Singular inputs
cd DIR && ulimit -v 3000000 && for s in run2 run3 runZ runp2 runp3 runp5 runp7 fib hom runE_q runE_z; do
    nice -n 10 Singular -q $s.sing > $s.out; done
python3 -B round25_statesum_driver.py homparse DIR      # §3.3 grouping
python3 -B round25_statesum_admissible.py 3 SO3_5 000,011,022,111,112,122 DIR/a3Z_SO3_5 integer   # §3.4, likewise for the others
python3 -B round25_statesum_general.py G1 --full && (cd G1 && Singular -q rungen_z.sing)          # §3.2b
python3 -B round25_statesum_general.py G2 --full --E && (cd G2 && Singular -q rungen_z.sing)      # §3.2b with E
python3 -B round25_statesum_general.py G0 && (cd G0 && Singular -q rungen_z.sing)                 # §3.2b negative control
```

For §3.4, the Singular script for each ansatz loads `<prefix>_ring.sing`, `<prefix>_ideal.sing` and `<prefix>_tv.sing`, computes `std(I)`, and reduces `TVS[i]-TVS[1]`. Over Q it also runs `radical` and `minAssGTZ` (primdec.lib).

Recorded outputs:
- `results/round25_statesum_singular_outputs.txt.gz`: all Singular outputs, including the char-0 ansatz runs, the general model and its negative control, and the `homparse` summary;
- `results/round25_statesum_checks.txt`: outputs of §2(a)–(e). The regenerated ideal and test-polynomial files are byte-identical to those of the original runs. The enumeration data are in `results/round25_statesum_enum1.json` and `results/round25_statesum_enum2.json`.

Run times on the shared machine:
- every |L| = 2 Singular script except runZ, runE_q and run2 finishes in seconds;
- runZ and runE_q take about a minute each, and run2 (radical plus primary decomposition) about 5 minutes (319 s);
- the ansatz runs over Z take ≤ 10 s;
- the general model takes 4 s, or 93 s with edge weights.

## 5. What remains open, and limits of this report

- **No separation, no disproof.** All families examined are blind on contractible and even acyclic special polyhedra. This is a finite exploration of small label sets; it says nothing about larger L.
- **Generic three labels**: 66 vertex orbits plus w, t, with no ansatz, was not attempted. Its Gröbner basis over Q is probably out of reach on this machine; it would need modular or F₄ methods, or symmetry reduction.
- **Non-trivial involutions**, King's general setting with dual labels and oriented sheets, are not implemented. My twist rules are derived for the trivial involution only.
- **Twisted weights beyond t² = 1** are covered only for two labels (§3.2b). The three-label ansatz runs use the t-model.
- **No integer cofactor certificate.** The integer membership results rely on Singular's Gröbner bases over Z; they are cross-checked over Q and F₂, F₃, F₅, F₇, but with the same CAS. An integer `lift` was attempted, exceeded 3 GB of memory, and was stopped at the coordinator's request; it was not rerun.
- **No Lean formalisation.** The second check is the independent Python implementation of the state sum (§2(c)), not a second CAS or a Lean proof.
- **Not evaluated separately: the AK(2) fake surface.** AK(2) is AC-trivial (Myasnikov, as cited in FM), so any invariant must agree on it. Every family here is already constant on all tested contractible polyhedra.
- **Conjecture 6** (the closed formula for all special polyhedra) is unproved. A proof would show that every two-label local state sum is the mod-2 homology invariant.

## Leads for Round 26

1. **A non-trivial involution with twisted 2-cells.** Labels {0, 1, 1*} with 1 ↔ 1* (a Z/3 Dijkgraaf–Witten-like pattern) need oriented sheets. Twisted 2-cells then interact with orientation reversal, and Y7 has exactly two twisted 2-cells. This is the one place in King's framework not covered here where a non-homological contribution is structurally possible.
   - Concrete task: extend Proposition 3 and Lemma 2 to oriented labels (King's −a), then rerun §3.2 and §3.3 over Z.
2. **The general model (independent u, E, no invertibility) for three labels, over Z or F_p.** For two labels this model is blind over every ring (§3.2, §3.2b). The three-label version needs the full sheet-partition U-system of `round25_statesum_general.py` with m = 3. That system has 3⁶ colourings, a few thousand generators and 66 + 9 + 10 variables. A modular or F₄ Gröbner basis should be tried first under the admissibility ansätze of §3.4, where it is small.
3. **Prove Conjecture 6, or find the general theorem behind it.** A structural proof would show that local two-label state sums equal |H₂(P;Z/2)| up to χ. Ideally it would extend to "every local solution whose T+U ideal is radical is homological" and would explain the uniform blindness observed in §3.4. The 29 minimal primes of I_TU (`run2.out`) and the closed formula are the data to start from. A negative answer for some larger label set — a normal form not determined by (χ, mod-p Betti numbers) on the enumerated sample — is the computational test to run first. It costs seconds per label set once the ideal is in hand, and should be run before any AK(3) evaluation.

## References

- R. Fagan, J. McCammond, fake surfaces for the Akbulut–Kirby presentations: arXiv 2611.31420. Theorem A (AK_n is 3-deformation equivalent to a fake surface), Table 1 (Y7).
- R. Fagan, Y. Qiu, Z. Wang, classification of acyclic fake surfaces of complexity ≤ 6: arXiv 2412.12293. Data and T/U certificates: https://github.com/lucasfagan/fake-surfaces (CSV data read; code not executed).
- S. King, "Ideal Turaev–Viro invariants", arXiv math/0509187; S. King, Habilitation (Jena): https://users.fmi.uni-jena.de/~king/pub/Habilitation.pdf. Section 3: equations (3) N and (4) L̃, and Theorem 13.
- I. Dynnikov, arXiv 2608.23331, §4.3 and Lemma 4.11: restatement of Matveev's moves T1 (V), T2 (T), T3 (U) and their generation theorem.
- S. V. Matveev, *Algorithmic Topology and Classification of 3-Manifolds*, 2nd ed., Defs. 1.2.3, 1.2.6, 1.3.7 (as cited by Dynnikov). Also Matveev, "Transformations of special spines and the Zeeman conjecture", Izv. Akad. Nauk SSSR 1987.
- I. Bobtcheva, F. Quinn, numerical presentation-complex invariants (cited in King's Habilitation and in research/round-24-deformation.md): semisimple TQFT invariants of 2-complexes are determined by homology.
- M. Khovanov, V. Krushkal, J. Nicholson, arXiv 2312.07429: unitary and semisimple TQFTs cannot separate stable equivalence from 3-deformation.
- Project context: research/round-24-deformation.md and research/round-24.md.
