# Round 25, track `kingtv`: King's ideal Turaev–Viro invariants do not separate the Fagan–McCammond AK(3) fake surface Y7 from the 3-ball class — exactly (over Q) for all colour sets of size ≤ 2 and for F = {−1,0,1}, and in every computed component for F = {0,1,2}; on all 41 test polyhedra they see only χ and homomorphism counts into Z/2, Z/3 (S₃)

2026-12-13. Researcher slug `kingtv`. **No disproof is claimed.** Nothing here bears on the AC status of AK(3) either way: a negative result for a family of invariants is not evidence that Y7 is AC-trivial.

## 0. Summary

* **Definitions settled.** King's ring R_F, ideal I_F^AC (relations (1) Biedenharn–Elliott, (3) N, (4) L̃ and t(f)² − 1 of Habilitation Ch. 6 §3) and modified state sum TV_F were extracted and encoded exactly, including the 6j convention of his Fig. 2 and twisted 2-strata. King's Theorem 13 (external): for special polyhedra with ≥ 2 true vertices, TV_F(P) + I_F^AC is a 3-deformation invariant.
* **Calibration (computed).** For King's tv~_{2,1} our generators equal his 12 printed ones, the Gröbner basis has his size 22, and his normal forms of L(8,3)#L(8,3), L(8,3)#L(7,2) are reproduced exactly; his printed single lens-space values contain an evident misprint (his L(7,2) value contradicts his own ε-specialisation; ours agrees with it).
* **Polyhedra (computed).** Y7 from FM Table 1; independently the family Y_m was rebuilt from FM's geometric description, reproducing Table 1 exactly for m = 7 and giving Y3 (AK(1)), Y5 (AK(2)), Y9 (AK(4)). All 19 acyclic special polyhedra with ≤ 2 vertices (4 are special spines of B³) and 16 non-acyclic controls were enumerated.
* **Second implementation (computed).** Identical state-sum polynomials and identical generator sets of I_F^AC for all colour sets of size ≤ 3 tested.
* **|F| ≤ 2, full ideal, exact (computed).** For F = {0}, {0,1}, {+,−}: Y7, Y3, Y5, Y9, all 19 acyclic ≤ 2-vertex polyhedra and moved versions have the same coset. Certified by cofactor certificates checked by the independent implementation: 48 on the full ideal for {0} and {+,−}, and per CRT component for {0,1} and {+,−} (Y7 against B³; with Proposition A this certifies the equality in the full quotient over Q).
* **What |F| = 2 sees (computed).** On all 41 χ = 1 polyhedra tested, tv_{{0,1}} = NF₀ + (|H¹(P;Z/2)| − 1)(W5 + W8 − 2W9)w1² and tv_{{+,−}} is constant: only χ and |H¹(·;Z/2)|, no twisting information. Every CRT component of these ideals is *radical* (exact primary decomposition over Q, weights as variables): R_F/I_F^AC embeds into the product of the function fields of finitely many families of numerical solutions; the Z/2 information lives exactly on the solution families over the line w(0) = w(1).
* **Structure (proved).** (A) CRT splitting over sign patterns of t (core checked in Lean); (B) parity reduction: Z/2-graded admissibility assumptions (King's tv_k, k ≤ 4) are useless on contractible complexes; (C) monotonicity in F; (E) normalising one weight is exact up to saturation; (F) in a reduced component the coset is determined by numerical (field-valued) solutions (ideal form checked in Lean); (G) for G = Z/2, Z/3 the explicit "cycle-counting" assignment is a numerical solution of King's equations (verified exactly on all generators) with value |H₂(P;G)| = |H¹(P;G)| on χ = 1 polyhedra.
* **Proposition D (proved, conditional on a computable hypothesis (H_ε) about the ideal, verified in every component tested):** on polyhedra with H²(P;Z/2) = 0 the twisted-stratum factors t(f) contribute nothing, so the one feature of Y7 that 3-manifold state sums cannot see (its 2 twisted 2-cells) is invisible here too.
* **|F| = 3 (computed, §7).** Full Gröbner bases of I_F^AC for F = {0,1,2} or {−1,0,1} were out of reach (Singular `std`/`slimgb`, ≤ 3 GB, ≤ 25 min per run). By Proposition A the coset splits over the 8 (resp. 4) sign patterns of t. In all 36 weight-specialised components (weights equal, "random", or equal to the quantum dimensions of Rep S₃ and Ising; over F_32003/F_32009) **Y7 has the same normal form as the B³ spine** (as do Y3, Y5, Y9 and all 19 acyclic polyhedra). **For F = {−1,0,1} all four CRT components were computed exactly over Q with the weights as variables (reduced Gröbner bases of 42, 47, 70, 506 elements; the runs over F_32003 and F_32009 give the same sizes, partitions and normal forms), so tv_{{−1,0,1}}(Y7) = tv_{{−1,0,1}}(B³) holds in King's full quotient over Q**; there tv records exactly (|H¹(·;Z/2)|, |H¹(·;Z/3)|) on the 41 test polyhedra. At random weights the components are constant on all 41 χ = 1 polyhedra; at special weights they detect |H¹(·;Z/2)|, |H¹(·;Z/3)| and, at the Rep S₃ weights, a count consistent with |Hom(π₁, S₃)|: Dijkgraaf–Witten-type information, constant on contractible complexes.
* **Reducedness (computed + Remark F, proved).** Every zero-dimensional specialised component tested is a *reduced* finite algebra (19 zero-dimensional components, 21 runs incl. two in a second characteristic, with 1 to 416 geometric points; vdim = number of points in every case), and every difference it detects is detected by a point. So in these components King's coset is equivalent to finitely many *numerical* state sums; the non-numerical ("ideal") structure through which King hoped to escape the Bobtcheva–Quinn reduction would have to be nilpotent, and no nilpotent occurred.
* **Why nothing separates (analysis).** I_F^AC is never the unit ideal (TV(B³) ≠ 0 in most components), so the invariants do not collapse. Wherever we could compute the structure, the quotient is reduced, i.e. a finite collection of numerical state sums (Remark F); the only ones that distinguish anything are the abelian cycle-counting solutions of Proposition G (|H¹(·;Z/2)|, |H¹(·;Z/3)|) and, at the Rep S₃ weights, an S₃-type count — homotopy invariants, constant on contractible complexes. In the components whose structure we computed, separating Y7 from B³ would therefore require nilpotent (non-reduced) structure, which never occurred; elsewhere (larger F, components not decomposed) it could also come from a numerical solution that is non-constant on contractible polyhedra, but we met none (§8, items 3–4).

## 1. King's invariant, made precise

*(external: King, Habilitation, Ch. 6 §3, pp. 50–55; our conventions are spelled out so that each can be checked.)*

**Special polyhedra.** Vertices are cones on the 1-skeleton of a tetrahedron; at a vertex the four edge-ends ("slots") are A, B, C, D = 0, 1, 2, 3 and the six wings are the 2-subsets of slots. E = 2V, χ = F − V.

**Colourings and 6j-symbols.** F is a finite set with an involution x ↦ −x; a colouring φ assigns colours to oriented 2-cells with φ(−C) = −φ(C). King's symbol at a vertex is |a b c; f e d| with (arrows of his Fig. 2) a = colour of the corner B→A, b: A→C, c: C→B, f: D→C, e: B→D, d: D→A (corner X→Y: the 2-cell passing the vertex from edge-end X to edge-end Y; the reversed corner carries the negated colour). King imposes |a b c; f e d| = |b c a; −e −d f| = |a −d −e; −f −c −b|: these relabellings are the 3-cycle (A B C) and the transposition (C D), so the symbol is S₄-invariant. Variables of R_F: the S₄-classes of symbols, weights w(x) = w(−x), twist variables t(x) = t(−x).

**Twisted 2-cells.** Along the boundary of a 2-cell c the other two sheets at each edge form a band; at a corner X→Y of c the side "Z" passes from the sheet {X,Z} to the sheet {Y,Z} (in the planar K₄ the edge XY borders the triangles XYZ and XYZ'). c is twisted (ε(c) = 1) if the sides are exchanged after one turn. P thickens to a 3-manifold iff no 2-cell is twisted (King p. 51, Matveev).

**State sum, ideal.** TV_F(P) = Σ_φ Π_C w(φ(C)) t(φ(C))^{ε(C)} Π_v |…|_v. I_F^AC is generated by, for all colours:
* (BE) |j1 j2 j3; j9 j8 j7|·|j4 j5 j6; −j9 −j8 −j7| − Σ_j w(j)|j j1 j2; j7 −j5 −j4|·|j j2 j3; j9 −j6 −j5|·|j j3 j1; −j8 −j4 −j6|;
* (N) |a b c; f e d| − Σ_x w(x)t(a)t(b)t(c)t(d)t(e)t(f)t(x)|f c −x; −d a b|·|f −a e; c d x|;
* (L̃) |a b c; f e d| − Σ_{g,h} w(g)w(h)t(g)t(c)|a b g; f e d|·|b e g; a f h|·|b c e; −a h f|;
* t(x)² − 1.

**Theorem 13 (King, external).** For special polyhedra with ≥ 2 true vertices, tv_F(P) = TV_F(P) + I_F^AC depends only on the 3-deformation type. (3-deformation of such polyhedra is generated by T, N, L̃ (Matveev; King §3.2); each move contributes one family of generators.) The identity TV(P) − TV(P') ∈ I holds over Z, so every coefficient field (Q, F_p) gives a legitimate invariant.

**Our moves.** T (2→3 vertices), N (1→2 vertices + twisted bigon x; the six wing strata flip), L̃ (1→3 vertices; bigon g twisted, h straight; c flips) are implemented as local replacements (`experiments/round25_kingtv_core.py`), matching King's Figs. 4, 8 and relations (3), (4).

## 2. Encodings and validated polyhedra

* `round25_kingtv_core.py`: slot encoding (half-edge 4v+s, partner, sheet bijections), Matveev codes → slot encoding with full validation, faces, twistedness, cellular homology (Smith normal form), π₁ presentation, local moves.
* **Y7** (`round25_kingtv_data.py`, from FM Table 1, e_i ↦ i+1, s_i ↦ 8+i): V,E,F = 7,14,8; χ = 1; H₁ = H₂ = 0; π₁ = 1 (GAP coset enumeration); special at every vertex; 2 twisted 2-cells. Tietze: ⟨a,b | a²b⁻¹a⁻¹b⁻¹a⁻¹b, b²a⁻¹b⁻¹ab⁻¹a⁻¹⟩ (length 14).
* **Y_m rebuilt from geometry** (`round25_kingtv_ym.py`). FM model: S = R/2Z, M = [0,1]×R/((x,y) ~ (1−x,y+3)), (0,y) ↦ y mod 2 ∈ S. γ runs through the strips σ₀…σ_{m−1} (first n+1 letters a prefix of (r s t)^∞, last n+1 a suffix of (t s r)^∞, FM Remark 4.7); e_i is the segment from (x_i, i/m − j_i) to (1 − x_i, (i+1)/m − j_i), j_i the strip index, x_i ≡ i + j_i (mod 2), so v_i sits at c_i = i/m + (i mod 2) ∈ S; the faces are the m regions between consecutive lifts plus the m-gon along γ. With r, s, t ↦ 0, 2, 1 the output for m = 7 equals FM Table 1 (cyclic words up to rotation/inversion, same numbering). Computed: Y3 (AK(1)): 3 vertices, faces 3,4,4,7, 2 twisted; Y5 (AK(2)): 5 vertices, faces 4,4,5,5,6,6, 2 twisted; Y9 (AK(4)): 9 vertices, faces 4,4,5,5,5,5,5,6,6,9, 4 twisted. All special, χ = 1, H₁ = H₂ = 0. GAP's Tietze reduction kills the presentations of Y3 and Y5 (π₁ = 1); Y9 reduces to 2 generators, length 16.
* **Status of Y3, Y5 (external).** FM's argument for Def. 4.1 (replacing an attaching map by a homotopic one is a 3-deformation) works for all n ≥ 1, so Y_m ~₃ AK(n) complex. AK(1) is AC-trivial; AK(2) is stably AC-trivial (Gersten, unpublished; Myasnikov–Myasnikov–Shpilrain 2003; Fernández, arXiv 1912.00115). So Y3, Y5 are in the 3-ball class: a consistency test with twisted 2-cells.
* **Acyclic polyhedra with ≤ 2 vertices** (`round25_kingtv_enum.py` → `results/round25_kingtv_small_polyhedra.json`): exhaustive over slot encodings, χ = 1, H₁ = 0, brute-force canonical forms: 2 with one vertex, 17 with two; π₁ = 1 for all (GAP). Thickenable (hence special spines of B³: a contractible thickenable special polyhedron is a spine of a homotopy 3-ball, = B³): indices 1 (abalone) and 2, 9, 10 (two vertices; Bing's house among them). The others have 1–3 twisted 2-cells.
* **Hypotheses of Theorem 13, checked for every polyhedron used (computed).** All polyhedra are given by validated slot encodings: every vertex link is the 1-skeleton of a tetrahedron, every triple line joins two vertex ends (no triple circles), and the 2-cells are the corner cycles, attached as discs — so each is a special polyhedron, with χ = F − V checked. True vertices: Y3, Y5, Y7, Y9 have 3, 5, 7, 9; the 17 two-vertex acyclic polyhedra and the reference B³ spine `V2_2_thick` (index 2) have 2. The one-vertex polyhedra (V1_0, the abalone V1_1, and the controls C1_*) do **not** satisfy the hypothesis; their values are reported as data only and play no role in any conclusion. The B³ class is well defined: special spines of B³ with ≥ 2 vertices are related by T-moves (Matveev–Piergallini), hence all lie in one 3-deformation class, which contains the 2-vertex spines 2, 9, 10 (all three have the same values in every computation). The ideal is generated exactly by the move relations of §1 (calibration §3, second implementation §4).
* **Controls** (`round25_kingtv_enum_torsion.py` → `results/round25_kingtv_torsion_polyhedra.json`): one representative per (H₁, #twisted) with ≤ 2 vertices, χ = 1, H₁ finite ≠ 0: H₁ ∈ {Z/2, (Z/2)², Z/3, Z/4, Z/5, Z/6, Z/7, Z/8} (16 polyhedra); plus King's spines of L(7,2), L(8,3).

## 3. Calibration against King's tv~_{2,1}

`python3 experiments/round25_kingtv_calibrate.py` (computed). F = {1,2}, trivial involution; symbols with a slot meeting exactly two wings of colour 1 vanish; w(1) = |1 1 1;1 1 1| = 1; BE relations only (3-manifold version).
* Our 12 BE generators are King's 12 (read from 300 dpi renderings of p. 11; `pdftotext` loses exponents); the ideals reduce to zero modulo each other's Gröbner bases; both bases have 22 elements (King: 22).
* L(8,3)#L(8,3) → D²w₂³ + 3B² + 7C² − 6CD + 1 and L(8,3)#L(7,2) → D²w₂³ + B² + 9C² − 6CD + 1, exactly King's values.
* Singles: ours L(7,2) → D²w₂³ + 2C² − CD + 1 (King prints this for L(8,3)); L(8,3) → D²w₂³ + B² + C² − CD + 1; King prints L(7,2) → w₂³D² − C² + DC + 1. At King's ε-point (A = ε^{−1/2}, B = C = ε^{−1}, D = −ε^{−2}, w₂ = ε, ε² = ε+1) both our values equal 1+ε (King's stated ε(L(7,2)) = ε(L(8,3)) = 1+ε), King's printed L(7,2) gives 1; products give (1+ε)². So King's printed single values contain a misprint; everything else matches.

## 4. Independent second implementation

`experiments/round25_kingtv_second.py` (computed): vertices rebuilt from the Matveev code by BFS on edge-end adjacency (no slot encoding); King's symbol read directly off Fig. 2; canonicalisation by closure under King's two literal identities; twistedness by following sheets through face occurrences; own Fraction arithmetic.
* `compare <cs>`: identical TV polynomials and twisted counts for Y7, L(7,2), L(8,3) and the 19 small polyhedra, cs ∈ {triv1, triv2, inv2, triv3, inv3} (22/22 each).
* `ideals triv1 triv2 inv2 inv3 triv3`: numbers of 6j-classes (1, 11, 4, 42, 66) and generator sets of I_F^AC up to sign (4, 123, 51, 1956, 2340 generators) coincide exactly.
* `certify <cert.json>`: checks membership certificates against independently recomputed state sums and generators.
* **Second CAS (computed).** `PYTHONPATH=<sympy> python3 experiments/round25_kingtv_sympycheck.py <cs> -- <signs> <weights>` takes ideal generators and state sums from this second implementation, specialises t and w, and computes the Gröbner basis and the reductions with sympy over GF(32003) — independent of `round25_kingtv_core.py` and of Singular. (sympy is not installed system-wide here; it was installed into a scratch directory with `pip install --target`.) Results: triv2 (++) at w = (1,1): TV(Y7) − TV(B³) → 0, TV(second B³ spine) − TV(B³) → 0, Z/2-control → nonzero, Z/3-control → 0, TV(B³) → S000000 + 2·S011111 + S111111 (exactly Singular's NF₀ at w = 1); inv2 (+) at w = 3: all differences → 0, TV(B³) → 36·S(1,1,−1,1,1,1) (= 4w²·W2). Both agree with Singular. A sympy run on a size-3 component (inv3 (−+) at (1,2): 1954 specialised generators in 42 variables) was stopped after about a minute to save shared compute, so at |F| = 3 the Gröbner computations rest on Singular alone (with the inputs — generators and state sums — cross-checked by the two implementations).

## 5. Results for |F| ≤ 2 (full ideal, exact over Q)

Gröbner bases (Singular, dp, Q): triv1 3 elements; inv2 9 (dim 2); triv2 69 (dim 2): `results/round25_kingtv_groebner_F12.json`; normal forms: `results/round25_kingtv_nf_{triv1,inv2,triv2}.json`.

| colour set | value on Y7, Y3, Y5, Y9 and all 19 acyclic ≤2-vertex polyhedra | other χ = 1 polyhedra |
|---|---|---|
| {0} | W0·w0² | same |
| {+,−}, swap | 4·W2·w0² | same (incl. L(8,3), H₁ = (Z/2)²) |
| {0,1}, trivial | NF₀ = W0w0² + 2W9w0w1 + W10w1² | NF₀ for odd torsion (Z/3, Z/5, Z/7, L(7,2)); NF₀ + (W5+W8−2W9)w1² for H₁⊗Z/2 = Z/2 (Z/2, Z/4, Z/6, Z/8, L(8,3)); NF₀ + 3(W5+W8−2W9)w1² for (Z/2)² |

So tv_{{0,1}}(P) = NF₀ + (|H¹(P;Z/2)| − 1)(W5+W8−2W9)w1² on every polyhedron tested (computed; conjectured in general), whatever the number of twisted 2-cells (W5 = |0 0 1;0 0 1|, W8 = |0 1 1;0 1 1|, W9 = |0 1 1;1 1 1|, W10 = |1 1 1;1 1 1|).

**Certificates.** `python3 experiments/round25_kingtv_cert.py <cs> certificates/round25_kingtv_lift_<cs>.json` then `python3 experiments/round25_kingtv_second.py certify certificates/round25_kingtv_lift_<cs>.json`: for cs = triv1, inv2 all 24 differences TV(P) − TV(small2) (P ∈ {Y7, Y3, Y5, Y9, L(7,2), L(8,3)} ∪ the other 18 small polyhedra; small2 a 2-vertex B³ spine) are verified members — "ALL OK". For triv2 on the full ideal, Singular's `lift`/`liftstd` exceed 2.5 GB even over F_32003. Per CRT component, however (t := ε substituted, weights kept as variables), `lift` is instant: `python3 experiments/round25_kingtv_certcomp.py make triv2 -- <signs> <out.json>` and `python3 experiments/round25_kingtv_certcomp.py check <out.json> ...` show that for all four sign patterns TV(Y7) − TV(B³) (B³ = the 2-vertex spine small2 = V2_2_thick) is a member of I_F^AC + (t − ε) over Q, with 70, 60, 80, 77 nonzero cofactors. The checker re-derives every generator and recomputes both state sums in the independent implementation, then expands the identity exactly. So by Proposition A, **tv_{{0,1}}(Y7) = tv_{{0,1}}(B³) over Q is certified**; the same holds for {+,−} (5 and 10 cofactors), independently of the full-ideal certificates. The certificates are `certificates/round25_kingtv_comp_{triv2_pp,triv2_pm,triv2_mp,triv2_mm,inv2_p,inv2_m}.json` ("ALL OK"). Negative controls: `lift` refuses TV(L(8,3)) − TV(B³) in triv2 (++) ("2nd module does not lie in the first"), and a certificate with one altered cofactor is rejected by the checker. For |F| = 3 the same component `lift` exceeds the 2.9 GB cap within about 70 s even in the smallest component (inv3 (−−), over F_32003), so the F = {−1,0,1} result rests on Singular's Gröbner bases, computed in three characteristics (Q, F_32003, F_32009) with identical results, on top of the two implementations' agreement on all generators and state sums.

**Move tests.** `python3 experiments/round25_kingtv_eval.py <cs> <gbfile> <dir> --moves 4 --seed 7 --maxV 8 --nomoved 25`: random T/N/L̃ sequences (up to 8 vertices, creating twisted 2-cells) never change the normal form (inv2, triv2); L(8,3) keeps its distinct triv2 value.

## 6. Structural results (proved)

**Proposition A (CRT splitting).** Let char k ≠ 2. For ε ∈ {±1}^{twist variables} let I_{F,ε} be I_F^AC with t := ε (in the ring R'_F without t's). Then R_F/I_F^AC ≅ Π_ε R'_F/I_{F,ε} via TV ↦ (TV|_{t=ε})_ε. Hence tv_F(P₁) = tv_F(P₂) iff TV(P₁)|_{t=ε} − TV(P₂)|_{t=ε} ∈ I_{F,ε} for all ε.

*Proof.* t² − 1 ∈ I and (t+1) − (t−1) = 2 is a unit, so I + (t−1) and I + (t+1) are comaximal with intersection I (as (t−1)(t+1) ∈ I); CRT gives R/I ≅ R/(I+(t−1)) × R/(I+(t+1)), and R/(I+(t−e)) ≅ R'/I|_{t=e}. Induct on the twist variables. ∎

For triv2 the components have Gröbner bases of 53, 16, 16, 11 elements (≈ 0.1 s each instead of 3 s) and reproduce §5 componentwise (the (−,−) component kills every state sum). Colour permutations permute components, so for {0,1,2} with trivial involution 4 of the 8 sign patterns suffice.

**Proposition B (parity reduction).** Let F = F₀ ⊔ F₁ with the involution preserving the parts; let J be generated by the classes having a slot with an odd number of wings coloured in F₁. If H₂(P; Z/2) = 0 (e.g. P contractible) then TV_F(P) ≡ TV_{F₀}(P) (mod J), and I_{F₀}^AC ⊆ I_F^AC + J. Consequently tv_F mod J separates two such polyhedra only if tv_{F₀} does.

*Proof.* Modulo J a colouring contributes only if at each edge an even number of the three wing occurrences carry odd colours, i.e. the odd 2-cells form a mod-2 cellular 2-cycle; as P has no 3-cells, Z₂(P;Z/2) = H₂(P;Z/2) = 0, so only F₀-valued colourings survive. For the ideal, compare each generator of I_{F₀} with the generator of I_F having the same external colours: the extra summands have an odd summation colour and each contains a symbol with a slot carrying exactly one odd colour — (BE) |x j1 j2; j7 −j5 −j4|, slot A = {x, j1, j4}; (N) |f c −x; −d a b|, slot B = {f, −x, a}; (L̃) g odd: |a b g; f e d|, slot B = {a, g, e}; g even, h odd: |b e g; a f h|, slot A = {b, e, h} — hence lie in J. ∎

King's tv_k assumptions (colours 0, ½, …, (k−1)/2; slot triples must have integer sum and satisfy weakened triangle inequalities) are Z/2-graded by "half-integer", and for k ≤ 4 the inequalities follow from parity. By Proposition B, on contractible polyhedra tv_3, tv_4 carry no more than the {0,1}-part (a quotient of triv2, which does not separate). The argument extends to any abelian grading. Useful simplifying assumptions must be non-abelian (fusion-rule-like).

**Proposition C (monotonicity; King's "partial evaluation").** For F' ⊂ F closed under the involution, killing all classes with a colour outside F' sends tv_F to tv_{F'}; same proof as B. Larger colour sets are at least as strong.

**Proposition D (twisting is invisible on Z/2-acyclic polyhedra, conditional).** Fix a sign pattern ε: F → {±1} (ε(x) = ε(−x)) and suppose (H_ε) every 6j-class having a slot (wing colours x, y, z at one edge-end) with ε(x)ε(y)ε(z) = −1 lies in I_{F,ε}. Then for every special polyhedron P with H²(P; Z/2) = 0, TV_F(P)|_{t=ε} ≡ TV_F(P)|_{t=1} (mod I_{F,ε}).

*Proof.* Let τ ∈ C²(P; Z/2) be the cochain of twisted 2-cells. Since P has no 3-cells, τ is a cocycle, and H²(P; Z/2) = 0 gives τ = δσ for some σ ∈ C¹(P; Z/2), i.e. τ(C) = Σ_{e} σ(e)·(number of occurrences of e in ∂C) mod 2. Modulo I_{F,ε}, by (H_ε) only colourings φ with ε(φ(C₁))ε(φ(C₂))ε(φ(C₃)) = 1 at every edge (C₁, C₂, C₃ the three wing occurrences there) contribute. For such φ, Π_C ε(φ(C))^{τ(C)} = Π_e (ε(φ(C₁))ε(φ(C₂))ε(φ(C₃)))^{σ(e)} = 1. ∎

(H_ε) is a statement about the ideal; it holds (computed, `python3 experiments/round25_kingtv_oddtest.py <cs> <signs> [p] [weights]`) in all components of F = {0,1} and {+,−} (exact, over Q: 8, 8, 11 resp. 4 odd classes all reduce to 0) and in the weight-specialised triv3 components tested in §7. So, wherever (H_ε) holds, King's twisted-stratum factors t(f) contribute nothing on contractible polyhedra: the only feature of Y7 that is invisible to 3-manifold-type state sums (its twisted 2-cells) is invisible to these invariants too.

**Proposition G (the abelian "cycle-counting" solutions; formula proved, solution property computed exactly).** Let F = G be Z/2 = {0,1} (trivial involution) or Z/3 = {−1,0,1} (x ↦ −x). Define φ_G on King's ring by φ_G(w(x)) = φ_G(t(x)) = 1 and, for a 6j-class with corner colours col(i→j), φ_G(W) = 1 if at every slot s the sum Σ_{j≠s} col(s→j) vanishes in G, and 0 otherwise. Then (computed, exact rational arithmetic: `python3 experiments/round25_kingtv_cyclepoint.py triv2` / `inv3`) φ_G kills all 123 (resp. 1956) generators of I_F^AC, so it is a numerical solution of King's equations; and for every special polyhedron P (proved) φ_G(TV_F(P)) = |H₂(P; G)|, which for χ(P) = 1 equals |H¹(P; G)|.

*Proof of the formula.* A colouring contributes 1 if the slot condition holds at every vertex and 0 otherwise. The three corners at a slot s of a vertex are the three sheets along the edge e ending at s, and Σ_{j≠s} col(s→j) is, up to a global sign, the coefficient of e in ∂c for the 2-chain c = Σ_C φ(C)·C (a 2-cell traversing the corner s→j runs along e towards the vertex; the reversed corner carries the negated colour). The conditions at the two ends of e coincide up to sign, so contributing colourings are exactly the cellular 2-cycles, and Z₂(P;G) = H₂(P;G) as P has no 3-cells. If χ(P) = 1 and H₁(P) is finite, then H₂(P;Z) = 0, so H₂(P;G) ≅ Tor(H₁(P), G), which has the same order as Hom(H₁(P), G) = H¹(P;G). ∎

On the 41 test polyhedra φ_{Z/2}(TV) takes the values 1, 2, 4 and φ_{Z/3}(TV) the values 1, 3, exactly as |H¹(·;Z/2)|, |H¹(·;Z/3)|. (Consistency with §5: φ_{Z/2} sends W0 = |0 0 0;0 0 0| ↦ 1, W5 ↦ 0, W8 ↦ 1, W9 ↦ 0, W10 ↦ 0 and w ↦ 1, so it maps the triv2 normal form NF₀ + (|H¹(P;Z/2)| − 1)(W5 + W8 − 2W9)w1² to exactly |H¹(P;Z/2)|.) These two points account for all the separating power seen at |F| ≤ 2 (the equal-weight components of §6bis) and for the Z/2- and Z/3-detection at |F| = 3 (§7); being homotopy invariants, they are constant on contractible polyhedra. The Z/2-point is the {0,1}-shadow of King's tv_3/tv_4 parity structure (Proposition B). The colour set {+,−} has no colour fixed by the involution, so it cannot carry a group structure with x ↦ −x — consistent with tv_{{+,−}} being constant on all test polyhedra.

## 6bis. What the |F| = 2 quotient really is (computed)

`python3 experiments/round25_kingtv_structure.py triv2 -- "<signs>"` (and `inv2`): treat the weights as parameters, i.e. work in Q(w)[W] ("generic weights").
* triv2, components (++), (+−), (−+), (−−): zero-dimensional and **reduced**, with 8, 2, 2, 1 points (vdim = vdim of the radical = number of minimal primes). inv2: component (−) is one point (the origin W = 0); component (+) is 1-dimensional with 2 minimal primes.
* Over Q(w) every one of the 41 χ = 1 polyhedra (contractible or not, any torsion, any twisting) has the same normal form in every component. At generic weights the invariant is therefore a finite list of ordinary numerical state sums, and these are constant on χ = 1.
* The only extra information, |H¹(P;Z/2)|, is w-torsion: in component (++) the annihilator of the difference (W5 + W8 − 2W9)w1² in Q[w0, w1] is generated by w0 − w1 (Singular `quotient` + `eliminate`). It lives on the equal-weight locus w(0) = w(1), where the Z/2 "gauge theory" (Dijkgraaf–Witten type) solution sits.

* **Weight-free primary decomposition (computed, exact over Q):** `python3 experiments/round25_kingtv_primdec.py triv2 -- "<signs>"` (and `inv2`), weights as variables. *Every* CRT component of F = {0,1} and {+,−} is a **radical** ideal (no nilpotents at all). triv2 (++) has 20 minimal primes: 8 of dimension 2 dominating the weight plane (the 8 generic points above) and 12 of dimension 1 lying over the line w0 = w1; (+−) and (−+) have 2 + 2 (two over w0 = w1); (−−) one prime, on which every state sum vanishes; inv2 (+) has 2 primes and (−) one, all dominating. The differences TV(Q) − TV(B³) for the Z/2-controls (H₁ = Z/2, (Z/2)², L(8,3)) are nonzero exactly on the components over w0 = w1, and zero on all others; TV(Y7) − TV(B³) and TV(Y5) − TV(B³) vanish on every minimal prime (`results/round25_kingtv_primdec_F2.json`).

So for |F| ≤ 2 the structure is completely transparent: R_F/I_F^AC is reduced, hence embeds in the product of the function fields of its minimal primes (Remark F, §7); each is a family of *numerical* solutions of King's equations; the generic families give constants on χ = 1, and the families that exist only at equal weights w0 = w1 give |H¹(·;Z/2)| (the cycle-counting solution φ_{Z/2} of Proposition G, which separates the Z/2-controls, necessarily lies on one of them). King's ideal invariant is, for |F| ≤ 2, a repackaging of numerical state sums.

## 7. |F| = 3

Colour sets: triv3 = {0,1,2} with trivial involution (66 classes, 3 weights, 3 twist variables, 2340 generators; 2310 after t := ε) and inv3 = {−1,0,1} with −(±1) = ∓1 (42 classes, weights w(±1), w(0), twist variables t(±1), t(0); 1956 generators; 1926 after t := (−,−)).

**Full ideal.** Singular `std` over F_32003 on the whole inv3 ideal ran 25 min with a growing pair queue (> 270 000 pairs, > 13 000 basis elements) and was stopped; on the single triv3 component (+++) `std` did not finish in 20 min and `slimgb` exceeded 2.5 GB; the same component with only w(0) := 1 (exact up to saturation by Lemma E) was stopped after 15 CPU-minutes without finishing. (Computed; these are resource statements, not mathematical ones.)

**Lemma E (normalising one weight is exact up to saturation; proved).** I_{F,ε} is homogeneous for the grading deg W = 1, deg w = −1 (each relation (BE), (N), (L̃) has degree 2, 1, 1 on both sides), and TV_F(P) is homogeneous of degree V − F = −χ(P). For homogeneous f: f ∈ I_{F,ε} + (w(x₀) − 1) iff w(x₀)^N f ∈ I_{F,ε} for some N. *Proof.* "If" is clear. Conversely the dehomogenisation D(p) = Σ_e p_e w(x₀)^e (p_e the degree-e part) is a ring map R → (R[w(x₀)^{−1}])₀ killing w(x₀) − 1 and sending I into I·R[w(x₀)^{−1}]; so f = g + (w(x₀)−1)h with g ∈ I gives f w(x₀)^{deg f} = D(g) ∈ I·R[w(x₀)^{−1}]. ∎ Fixing *all* weights to numbers, as below, is a genuine quotient (one-directional test).

**Weight-specialised CRT components (computed; quotients of King's ring, so only a difference would be conclusive).** `python3 experiments/round25_kingtv_batch.py [--char p] -- <cs> <dir> <signs,...> <weights;...>` (the `--` is needed when a sign string starts with `-`); every component reduces the state sums of all 41 test polyhedra (Y3, Y5, Y7, Y9, the 19 acyclic V ≤ 2 polyhedra, 16 controls, L(7,2), L(8,3)) modulo its Gröbner basis. Colour permutations act on (signs, weights) simultaneously, so at weights (1,1,1) the patterns (+++), (−++), (−−+), (−−−) cover all 8; at (1,1,2) and (1,√2,1) the patterns listed cover all 8 up to the symmetry of the weight vector; at (3,5,7) only the four listed patterns were computed. For inv3 the signs are (t(±1), t(0)) and the weights (w(±1), w(0)). The weight vectors are: equal weights; (3,5,7), (3,5), (2,1) as "random" weights; and the quantum dimensions of known spherical categories with three simple self-dual objects, (1,1,2) (Rep S₃) and (1,√2,1) (Ising/SU(2)₂; √2 = 8047 in F_32009), as natural candidates for special weight loci carrying extra solution families. Results (`results/round25_kingtv_F3_components.json`, table by `python3 experiments/round25_kingtv_mktable.py results/round25_kingtv_F3_components.json`):

| colour set | t-signs | weights | char | GB size | dim_W | #classes | Y7 = B³ | Y5 = B³ | all acyclic equal | classes (H₁ of the controls in each class) |
|---|---|---|---|---|---|---|---|---|---|---|
| triv3 | +++ | 1,1,1 | 32003 | 900 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | +++ | 3,5,7 | 32003 | 546 | 0 | 1 | True | True | True | constant |
| triv3 | -++ | 1,1,1 | 32003 | 118 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | -++ | 3,5,7 | 32003 | 74 | 0 | 1 | True | True | True | constant |
| triv3 | --+ | 1,1,1 | 32003 | 76 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | --+ | 3,5,7 | 32003 | 66 | 0 | 1 | True | True | True | constant |
| triv3 | --- | 1,1,1 | 32003 | 66 | 0 | 1 | True | True | True | constant |
| triv3 | --- | 3,5,7 | 32003 | 66 | 0 | 1 | True | True | True | constant |
| triv3 | +++ | 1,1,2 | 32009 | 993 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | ++- | 1,1,2 | 32009 | 137 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | +-+ | 1,1,2 | 32009 | 140 | 0 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| triv3 | +-- | 1,1,2 | 32009 | 69 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | --+ | 1,1,2 | 32009 | 76 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | --- | 1,1,2 | 32009 | 66 | 0 | 1 | True | True | True | constant |
| triv3 | +++ | 1,8047,1 | 32009 | 661 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | +-+ | 1,8047,1 | 32009 | 92 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | ++- | 1,8047,1 | 32009 | 83 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | +-- | 1,8047,1 | 32009 | 69 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| triv3 | -+- | 1,8047,1 | 32009 | 66 | 0 | 1 | True | True | True | constant |
| triv3 | --- | 1,8047,1 | 32009 | 66 | 0 | 1 | True | True | True | constant |
| inv3 | ++ | 3,5 | 32003 | 253 | 3 | 1 | True | True | True | constant |
| inv3 | ++ | 1,1 | 32003 | 302 | 3 | 2 | True | True | True | 3,6 / [acyclic] 2,4,5,7,8,2x2,L72,L83 |
| inv3 | ++ | 1,2 | 32003 | 360 | 3 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | ++ | 2,1 | 32003 | 253 | 3 | 1 | True | True | True | constant |
| inv3 | +- | 3,5 | 32003 | 43 | 1 | 1 | True | True | True | constant |
| inv3 | +- | 1,1 | 32003 | 43 | 1 | 1 | True | True | True | constant |
| inv3 | +- | 1,2 | 32003 | 58 | 2 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | +- | 2,1 | 32003 | 43 | 1 | 1 | True | True | True | constant |
| inv3 | -+ | 3,5 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -+ | 1,1 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -+ | 1,2 | 32003 | 45 | 0 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | -+ | 2,1 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -- | 3,5 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -- | 1,1 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -- | 1,2 | 32003 | 42 | 0 | 1 | True | True | True | constant |
| inv3 | -- | 2,1 | 32003 | 42 | 0 | 1 | True | True | True | constant |

dim_W is the Krull dimension in the 6j variables (for weights "none": in the 6j and weight variables, so dim_W = number of weights means "finite over the weight space"). In the class column, n stands for the controls with H₁ = Z/n (2x2 = (Z/2)²), L72, L83 for King's lens-space spines; [acyclic] marks the class of the 23 acyclic polyhedra (Y3, Y5, Y7, Y9, the 19 small ones). Controls with the same H₁ but different numbers of twisted 2-cells (0 to 3) always lie in the same class (checked by the script for every row).

**Weight-free CRT components (computed, exact over Q, F_32003 and F_32009; char 0 = Q).** Here the weights stay variables, so each row is a direct factor of King's quotient over the given field (Proposition A), not a further quotient. Commands: `python3 experiments/round25_kingtv_batch.py --char 0 --timeout 900 -- inv3 <dir> "--,-+,+-,++" none` (likewise `--char 32009`; over F_32003 the first three rows came from the same command with "--,-+,+-", and (++) from `python3 experiments/round25_kingtv_admiss.py inv3 none <dir> --tsign=++ --char 32003` (66 s), with `--wvals 1,x` resp. `--wvals x,1` for the two normalised runs); triv3 rows: `python3 experiments/round25_kingtv_admiss.py triv3 none <dir> --tsign=<signs> --wvals 1,x,x --char 32003 --timeout 600` (stored: `results/round25_kingtv_F3_exact.json`):

| colour set | t-signs | weights | char | GB size | dim_W | #classes | Y7 = B³ | Y5 = B³ | all acyclic equal | classes (H₁ of the controls in each class) |
|---|---|---|---|---|---|---|---|---|---|---|
| inv3 | -- | none | 32003 | 42 | 2 | 1 | True | True | True | constant |
| inv3 | -+ | none | 32003 | 47 | 2 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | +- | none | 32003 | 70 | 3 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | ++ | none | 32003 | 506 | 5 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| inv3 | ++ | 1,x | 32003 | 465 | 4 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| inv3 | ++ | x,1 | 32003 | 476 | 4 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| inv3 | -- | none | 32009 | 42 | 2 | 1 | True | True | True | constant |
| inv3 | -+ | none | 32009 | 47 | 2 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | +- | none | 32009 | 70 | 3 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | ++ | none | 32009 | 506 | 5 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| inv3 | -- | none | 0 | 42 | 2 | 1 | True | True | True | constant |
| inv3 | -+ | none | 0 | 47 | 2 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | +- | none | 0 | 70 | 3 | 3 | True | True | True | [acyclic] 3,5,7,L72 / 2,4,6,8,L83 / 2x2 |
| inv3 | ++ | none | 0 | 506 | 5 | 5 | True | True | True | 3 / 2,4,8,L83 / [acyclic] 5,7,L72 / 2x2 / 6 |
| triv3 | --- | none | 32003 | — | — | did not finish in 900 s | — | — | — | — |
| triv3 | --- | 1,x,x | 32003 | — | — | did not finish in 600 s | — | — | — | — |
| triv3 | --+ | 1,x,x | 32003 | — | — | did not finish in 600 s | — | — | — | — |
| triv3 | -++ | 1,x,x | 32003 | — | — | did not finish in 600 s | — | — | — | — |

In inv3 every acyclic polyhedron has normal form 0 in (−−), W41·w(0)² in (−+) and 4·W22·w(±1)² in (+−) (W41 = |0 0 0; 0 0 0|, W22 = |1 −1 1; 1 −1 −1|); the Z/2-controls differ, as in the specialisation at (1,2) (and unlike those at (1,1), (2,1), (3,5)), so their difference is w-torsion supported on a special weight locus.

**Result for F = {−1,0,1} (computed, exact over Q; Proposition A).** All four CRT components were computed with the weights as variables, over Q and, independently, over F_32003 and F_32009, so by Proposition A this is the full King quotient R_F/I_F^AC ⊗ Q (and ⊗ F_32003, ⊗ F_32009): **tv_F(Y7) = tv_F(B³)**, and likewise for Y3, Y5, Y9 and all 19 acyclic polyhedra. On the 41 test polyhedra tv_F has exactly five values, separated by the (++) component: Z/3 / {Z/2, Z/4, Z/8, L(8,3)} / {acyclic, Z/5, Z/7, L(7,2)} / (Z/2)² / Z/6 — i.e. tv_F records exactly the pair (|H¹(·;Z/2)|, |H¹(·;Z/3)|) here. The (++) normal form of every acyclic polyhedron is 4·W22·w(±1)² + 4·W39·w(±1)w(0) + (2·W21 + 2·W36 − 4·W39 + W41)·w(0)² (W21 = |1 −1 0; −1 1 0|, W36 = |1 0 0; 0 0 0|, W39 = |1 0 1; 1 0 −1|). The two runs with one weight normalised to 1 give the same partition (a consistency check of Lemma E). As the full ideal with t free could not be done (§7, first paragraph), this is the CRT splitting doing real work: 4 Gröbner bases of 42–506 elements (about 1 min each over Q) instead of one that did not finish. The three characteristics give identical Gröbner-basis sizes, identical partitions and identical normal forms of B³ in every component. King defines R as a polynomial ring over a field and takes the field to be Q "in most cases" (Habilitation Ch. 6; *Ideal Turaev–Viro invariants* §2: "In this paper we will have F = Q"), so this is his invariant in his own standard setting. (Over Z, which is not King's definition, a Z-torsion difference — invisible over Q, F_32003 and F_32009 — is not excluded.)

**F = {0,1,2}.** The weight-free component (−−−) did not finish within 900 s (although every weight-specialised version of it is trivial: its Gröbner basis consists of the 66 variables). With w(0) := 1 (Lemma E: exact up to saturation) the components (−−−), (−−+) and (−++) did not finish within 600 s each either (table above); (+++) had already failed with all weights free and with w(0) := 1 (first paragraph of this section). Up to the colour-permuting S₃-symmetry these are all four sign classes. So for F = {0,1,2} only the 20 weight-specialised components are available: none separates Y7 from B³, but each is a further quotient of King's ring, so this is weaker than the F = {−1,0,1} result.

**The specialised components are reduced: everything they see is seen by numerical solutions (computed + elementary proof).** `python3 experiments/round25_kingtv_reduced.py [--char p] -- <cs> <signs> <weights>` computes, for a zero-dimensional component A = k[W]/I (k = F_p), vdim A and vdim A_red, where rad I = I + (squarefree parts of the univariate polynomials returned by `finduni`) (Seidenberg's lemma; k is perfect, so vdim A_red = number of points over k̄); and for 14 test polyhedra P (Y5, Y7, Y9, a 3-twisted acyclic one, 8 controls, L(7,2), L(8,3)) whether TV(P) − TV(B³) vanishes in A and in A_red. Two inv3 (+−) components are positive-dimensional and were not tested. Results (`results/round25_kingtv_F3_reduced.json`):

| colour set | t-signs | weights | char | dim_W | vdim A | #points (vdim A_red) | reduced | TV(B³) = 0 in A | tests with TV ≠ TV(B³) in A | of these, nilpotent differences |
|---|---|---|---|---|---|---|---|---|---|---|
| triv3 | +++ | 1,1,1 | 32003 | 0 | 416 | 416 | yes | no | 6 of 14 | 0 |
| triv3 | +++ | 1,1,2 | 32009 | 0 | 376 | 376 | yes | no | 6 of 14 | 0 |
| triv3 | +++ | 1,8047,1 | 32009 | 0 | 200 | 200 | yes | no | 6 of 14 | 0 |
| triv3 | +++ | 3,5,7 | 32003 | 0 | 160 | 160 | yes | no | 0 of 14 | 0 |
| triv3 | +-+ | 1,1,2 | 32009 | 0 | 32 | 32 | yes | no | 7 of 14 | 0 |
| triv3 | +-+ | 1,8047,1 | 32009 | 0 | 20 | 20 | yes | no | 6 of 14 | 0 |
| triv3 | -++ | 1,1,1 | 32003 | 0 | 40 | 40 | yes | no | 6 of 14 | 0 |
| triv3 | -++ | 1,1,2 | 32003 | 0 | 32 | 32 | yes | no | 7 of 14 | 0 |
| triv3 | -++ | 1,1,2 | 32009 | 0 | 32 | 32 | yes | no | 7 of 14 | 0 |
| triv3 | -++ | 3,5,7 | 32003 | 0 | 8 | 8 | yes | no | 0 of 14 | 0 |
| triv3 | --+ | 1,1,1 | 32003 | 0 | 6 | 6 | yes | no | 6 of 14 | 0 |
| triv3 | --+ | 1,1,2 | 32003 | 0 | 6 | 6 | yes | no | 6 of 14 | 0 |
| triv3 | --+ | 1,1,2 | 32009 | 0 | 6 | 6 | yes | no | 6 of 14 | 0 |
| triv3 | --+ | 3,5,7 | 32003 | 0 | 2 | 2 | yes | no | 0 of 14 | 0 |
| triv3 | --- | 1,1,1 | 32003 | 0 | 1 | 1 | yes | yes | 0 of 14 | 0 |
| triv3 | --- | 3,5,7 | 32003 | 0 | 1 | 1 | yes | yes | 0 of 14 | 0 |
| inv3 | +- | 1,1 | 32003 | 1 | — | — | not tested | no | 0 of 14 | — |
| inv3 | +- | 1,2 | 32003 | 2 | — | — | not tested | no | 6 of 14 | — |
| inv3 | -+ | 1,1 | 32003 | 0 | 2 | 2 | yes | no | 0 of 14 | 0 |
| inv3 | -+ | 1,2 | 32003 | 0 | 4 | 4 | yes | no | 6 of 14 | 0 |
| inv3 | -+ | 3,5 | 32003 | 0 | 2 | 2 | yes | no | 0 of 14 | 0 |
| inv3 | -- | 1,1 | 32003 | 0 | 1 | 1 | yes | yes | 0 of 14 | 0 |
| inv3 | -- | 3,5 | 32003 | 0 | 1 | 1 | yes | yes | 0 of 14 | 0 |

*Remark F (proved).* Let A be a finite-dimensional reduced algebra over a perfect field k. Then A ↪ A ⊗ k̄ ≅ k̄^{Spec A(k̄)} (Nullstellensatz and Chinese remainder theorem), so two elements of A are equal iff they have the same value at every k̄-point. More generally, a reduced Noetherian ring A embeds in Π_𝔭 κ(𝔭) over its finitely many minimal primes (the nilradical, which is 0, is the intersection of the minimal primes), so two elements are equal iff they agree in every residue field κ(𝔭), i.e. at every generic point. (The ideal form used with the primary decompositions — for a radical ideal I, x ∈ I iff x ∈ 𝔭 for every minimal prime 𝔭 of I; and x ∉ 𝔭 for one minimal prime implies x ∉ I without any hypothesis — is checked in Lean: `lean/ACResearch/Round25/KingtvReduced.lean`, no `sorry`, axioms propext, Classical.choice, Quot.sound.) A k̄-point of a component of R_F/I_F^AC is precisely a *numerical* solution φ of King's equations (numbers for the 6j-symbols, weights and twists satisfying (BE), (N), (L̃), t² = 1), and P ↦ φ(TV_F(P)) is a numerical 3-deformation invariant of special polyhedra with ≥ 2 vertices. Hence, in every component of the table above that is zero-dimensional, King's coset is *equivalent to finitely many numerical state sums*; the "ideal" (non-numerical) structure that King hoped would carry non-multiplicative information would have to be nilpotent, and no nilpotent appears in any component computed. (For a non-reduced A the coset could carry more; we did not find one.)

**Summary of §7 (computed).** In every component computed — the 36 weight-specialised ones and the weight-free ones listed — **Y7 has the same normal form as the B³ spine**, as do Y3, Y5 (AC-trivial; consistency) and Y9, and all 19 acyclic polyhedra agree. The non-acyclic controls show what these quotients see:
* constant on all 41 polyhedra: at the "random" weights (3,5,7) (triv3), (3,5) and (2,1) (inv3); in inv3 (+−) and (−+) at (1,1); and in the components where every state sum vanishes (triv3 (−−−) at every weight vector, (−+−) at (1,√2,1); inv3 (−−));
* exactly |H¹(P;Z/2)| (classes H₁ ⊗ Z/2 = 0 / Z/2 / (Z/2)²): in all other triv3 components at (1,1,1), (1,√2,1) and (1,1,2), except (+,−,+) at (1,1,2); and in inv3 (++), (+−), (−+) at (1,2);
* exactly |H¹(P;Z/3)| (H₁ = Z/3, Z/6 versus the rest): inv3 (++) at (1,1), i.e. colours = Z/3 with equal weights (Proposition G's point φ_{Z/3} lies there);
* at (1,1,2) with signs (+,−,+) (Rep S₃ dimensions): five classes, Z/3 / {Z/2, Z/4, Z/8, L(8,3)} / {acyclic, Z/5, Z/7, L(7,2)} / (Z/2)² / Z/6 — exactly the values of |Hom(π, S₃)| (1, 3, 4, 6, 10) for these cyclic and Klein groups π, and equally of the pair (|H¹(;Z/2)|, |H¹(;Z/3)|).
Twisting is never seen; hypothesis (H_ε) of Proposition D holds in all triv3 components tested (48, 55, 66 odd classes reduce to 0 in (−++), (−−+), (−−−) at both (1,1,1) and (3,5,7)). This is exactly the behaviour of Dijkgraaf–Witten-type (finite gauge group) state sums, which are constant on contractible polyhedra.

## 8. What remains open

1. **The exact |F| = 3 cosets.** For F = {−1,0,1} the full quotient over Q was computed (all four CRT components, weights free; the same results over F_32003 and F_32009): Y7 ≡ B³ (§7). For F = {0,1,2} no weight-free component was completed: (−−−) timed out at 900 s, and with w(0) := 1 (Lemma E) (−−−), (−−+) and (−++) did not finish within 600 s each. Up to the S₃-symmetry permuting the three colours the sign patterns are +++, ++− (~ −++), +−− (~ −−+) and −−−; the largest, (+++), was only computed with all weights specialised. Specialised components are further quotients, so for F = {0,1,2} we only know that none of the 20 computed quotients separates Y7 from B³; each F_p-version is itself a legitimate invariant (Theorem 13 holds over any coefficient field), but equality over F_p does not imply equality over Q.
2. **|F| ≥ 4** was not attempted (triv4 has several hundred 6j-classes and tens of thousands of generators).
3. **Is every numerical solution of King's equations constant on contractible special polyhedra?** Every solution we met is (the generic families, the cycle-counting solutions of Proposition G, all points of the specialised |F| = 3 components). This is the real question behind the King approach: a numerical solution that is non-constant on contractible special polyhedra with ≥ 2 vertices would be a candidate stable-AC invariant in its own right (it would separate two contractible polyhedra, at least one of them not 3-deformable to a point), while a proof that all are constant — together with the absence of nilpotents — would close the approach.
4. **Non-reduced structure.** Remark F shows that only nilpotents could give King's invariants more power than numerical state sums. For |F| ≤ 2 there are none (every CRT component is radical, exact over Q). For |F| = 3 we tested reducedness only at the chosen weight vectors (all 19 zero-dimensional components reduced); the primary decomposition of the weight-free inv3 component (−+) (Singular `minAssGTZ` over F_32003, weights as variables) did not finish within 20 min; embedded components along other special weight loci were not searched for.
5. The AC status of Y7 (equivalently, of AK(3) stably) is untouched.

## 9. Leads for Round 26

1. **Search for nilpotents, not for more colours.** By Remark F, in any component that is reduced, tv_F is equivalent to finitely many numerical state sums, which on everything we tested are Dijkgraaf–Witten-type and constant on contractible complexes. The only place where King's construction can beat numerical state sums is a *non-reduced* component. Concrete task: primary decomposition of the weight-free CRT components (inv3 (−+), (+−) are small: Gröbner bases of 47 and 70 elements in Q[W, w], weights as variables; Singular's `minAssGTZ` on (−+) did not finish in 20 min, so decompose fibrewise over the weight plane first, e.g. over Q(w(0)/w(1)), or use another engine), find embedded primes and the weight loci they lie over, and test Y7 against B³ in A/𝔮 for the primary components 𝔮 with nonzero nilradical.
2. **Finish |F| = 3 exactly and reach |F| = 4 with better engines,** using Proposition A (sign-pattern components — this is what made F = {−1,0,1} feasible: four bases of 42–506 elements in about 3 minutes, where the unsplit ideal ran out of time), Lemma E (set one weight to 1, saturate afterwards) and colour permutations; candidate engines msolve / F4 (not installed here), Singular `modStd` over several primes with rational reconstruction for results over Q. For {0,1,2} the weight-free components are the bottleneck ((+++): GB ≈ 900–1000 elements even with all weights fixed).
3. **Prove the no-go (or find its failure):** show that a numerical solution of King's equations (BE, N, L̃, t² = 1) defines, on special polyhedra with ≥ 2 vertices, an invariant that depends only on π₁ through homomorphism counts into a finite group (as for all solutions found here), e.g. by reconstructing a spherical-category-like structure from the solution and invoking the Bobtcheva–Quinn reduction. Together with lead 1 this would reduce the King approach to the existence of nilpotents.
4. **Non-abelian simplifying assumptions at |F| ≥ 4** (fusion rules; Proposition B rules out abelian/parity ones): `round25_kingtv_admiss.py --rule unit|so3_4|…` is ready; with fusion-rule zeros the ideals are much smaller, and such quotients remain valid one-directional tests.
5. **Y_m family.** `round25_kingtv_ym.py` builds Y_m for any n; Y9 (AK(4), 9 vertices, 4 twisted 2-cells) and larger are available as test inputs for any 3-deformation invariant.

## 10. Reproduction

All commands from the repository root; Python 3, Singular 4, GAP 4; heavy runs single-threaded under `nice -n 10`, memory capped at 2.9 GB by the scripts.
* Calibration (§3): `python3 experiments/round25_kingtv_calibrate.py`
* Polyhedra (§2): `python3 experiments/round25_kingtv_enum.py` (≈ 2.5 min); `python3 experiments/round25_kingtv_enum_torsion.py` (≈ 3 min); `python3 experiments/round25_kingtv_ym.py results/round25_kingtv_ym_surfaces.json` (prints the Table 1 check); `python3 experiments/round25_kingtv_gap.py /tmp/pi1.g && gap -q /tmp/pi1.g`
* Second implementation (§4): `python3 experiments/round25_kingtv_second.py compare triv3` (likewise triv1, triv2, inv2, inv3); `python3 experiments/round25_kingtv_second.py ideals triv1 triv2 inv2 inv3 triv3`
* |F| ≤ 2 (§5): `python3 experiments/round25_kingtv_admiss.py triv2 none <dir>` (full ideal over Q: Gröbner basis and normal forms of all test polyhedra; likewise `triv1`, `inv2`); move tests: `python3 experiments/round25_kingtv_eval.py triv2 <dir>/gb_triv2_none_c0.txt <dir> --moves 4 --seed 7 --maxV 8 --nomoved 25`
* Certificates (§5): `python3 experiments/round25_kingtv_cert.py inv2 certificates/round25_kingtv_lift_inv2.json` and `python3 experiments/round25_kingtv_second.py certify certificates/round25_kingtv_lift_inv2.json` (likewise triv1)
* CRT components (§6, §7): `python3 experiments/round25_kingtv_admiss.py triv2 none <dir> --tsign=+-` (likewise `--tsign=++`, `--tsign=-+`, `--tsign=--`)
* |F| = 3 components (§7): `python3 experiments/round25_kingtv_batch.py --char 32003 --out <f1> -- triv3 <dir> "+++,-++,--+,---" "1,1,1;3,5,7"`; `... --char 32009 --out <f2> -- triv3 <dir> "+++,++-,+-+,+--,--+,---" "1,1,2"`; `... --char 32009 --out <f2> -- triv3 <dir> "+++,+-+,++-,+--,-+-,---" "1,8047,1"`; `... --char 32003 --out <f3> -- inv3 <dir> "++,+-,-+,--" "3,5;1,1;1,2;2,1"`; weight-free: `... --char 32003 --timeout 900 --out <f4> -- inv3 <dir> "--,-+,+-" none` and `-- triv3 <dir> "---,--+,-++" none`; table: `python3 experiments/round25_kingtv_mktable.py <f1> <f2> <f3>` (stored: `results/round25_kingtv_F3_components.json`, `results/round25_kingtv_F3_exact.json`). Single runs: `python3 experiments/round25_kingtv_admiss.py triv3 none <dir> --tsign=+++ --wvals 1,x,x --char 32003` (Lemma E normalisation).
* F = {−1,0,1} exactly (§7): `python3 experiments/round25_kingtv_batch.py --char 0 --timeout 900 --out <f5> -- inv3 <dir> "--,-+,+-,++" none` (over Q, about 4 min in all; likewise `--char 32009` and `--char 32003`); all four rows must show Y7 = B³.
* Component certificates (§5): `python3 experiments/round25_kingtv_certcomp.py make triv2 -- "++" <out.json>` (likewise `+-`, `-+`, `--`, and `inv2 -- "+"`, `"-"`; options such as `--timeout` go before `--`), then `python3 experiments/round25_kingtv_certcomp.py check certificates/round25_kingtv_comp_*.json` (prints "ALL OK", about 6 s).
* Reducedness (§7): `python3 experiments/round25_kingtv_reduced.py --char 32003 --json <f> -- triv3 -++ 1,1,1` (one line per component; stored: `results/round25_kingtv_F3_reduced.json`).
* (H_ε) (§6): `python3 experiments/round25_kingtv_oddtest.py triv3 -++ 32003 1,1,1` (likewise other sign patterns, weights 3,5,7).
* Generic weights (§6bis): `python3 experiments/round25_kingtv_structure.py triv2 -- "++"` (likewise `+-`, `-+`, `--`; `inv2 -- "+"`, `"-"`)
* Lean (§6, Proposition A core): `cd lean && lake env lean ACResearch/Round25/KingtvCRT.lean` (no `sorry`; axioms: propext, Classical.choice, Quot.sound); Remark F, ideal form (§7): `lake env lean ACResearch/Round25/KingtvReduced.lean` (same axioms)
* Cycle-counting solutions (§6, Proposition G): `python3 experiments/round25_kingtv_cyclepoint.py triv2` and `... inv3` (≈ 1 and 3 min)
* Primary decompositions (§6bis, §7): `python3 experiments/round25_kingtv_primdec.py triv2 -- "++"` (likewise `+-`, `-+`, `--`, `inv2 -- "+"`, `"-"`; `--char 32003 -- inv3 "-+"`, `"+-"`)
* Second CAS (§4): `PYTHONPATH=<dir with sympy> python3 experiments/round25_kingtv_sympycheck.py triv2 -- "++" 1,1` (likewise `inv2 -- "+" 3`)

## 11. References

* S. King, *Ideal Turaev–Viro invariants*, arXiv math/0509187; Topology Appl. 154 (2007). Used: §§7–8 (tv~_{2,1}, generators p. 11, lens-space values p. 15).
* S. King, Habilitationsschrift, Jena 2007, https://users.fmi.uni-jena.de/~king/pub/Habilitation.pdf. Used: Ch. 6 §2.4–2.5 (simplifying assumptions, tv_k), §3 (Theorem 12, relations (3), (4), Theorem 13, Figs. 2, 4, 8).
* L. Fagan, J. McCammond, *Fake surfaces for some potential Andrews–Curtis counterexamples*, arXiv 2611.31420 (Nov 2026). Used: Example 1.2, Remarks 2.9, 4.4, 4.7, Defs. 4.1, 4.5, 4.6, Table 1, Theorem A, Remark 1.4.
* S. Matveev, *Algorithmic Topology and Classification of 3-Manifolds*, 2nd ed., Springer 2007 (special polyhedra, moves; cited via King and FM).
* I. Bobtcheva, F. Quinn, *The reduction of quantum invariants of 4-thickenings*, Fund. Math. 188 (2005); arXiv math/0012212 (cited via King and research/round-24-deformation.md).
* M. Khovanov, V. Krushkal, J. Nicholson, *On the universal pairing for 2-complexes*, arXiv 2312.07429 (cited via research/round-24-deformation.md).
* A. D. Myasnikov, A. G. Myasnikov, V. Shpilrain, *On the Andrews–Curtis equivalence* (FM's reference [MMS03], for Gersten's AC-triviality of AK(2)); C. Fernández, arXiv 1912.00115 (AK(2) satisfies AC; cited per the Round 25 brief, not re-read).
* S. Matveev, *Transformations of special spines and the Zeeman conjecture*, Math. USSR-Izv. 31 (1988); R. Piergallini, *Standard moves for standard polyhedra and spines*, Rend. Circ. Mat. Palermo (2) Suppl. 18 (1988) — T-move connectivity of special spines with ≥ 2 vertices (standard; cited from memory, not re-read this round).
* A. Seidenberg's lemma on radicals of zero-dimensional ideals, e.g. M. Kreuzer, L. Robbiano, *Computational Commutative Algebra 1*, Springer 2000, §3.7 (standard).
* R. Dijkgraaf, E. Witten, *Topological gauge theories and group cohomology*, Comm. Math. Phys. 129 (1990) — for the terminology "Dijkgraaf–Witten type" (finite-gauge-group state sums).
* Singular 4 (Decker–Greuel–Pfister–Schönemann; libraries primdec.lib, elim.lib), GAP 4, Lean 4 + Mathlib, sympy 1.14 (second CAS).
