# Round 31 — `spines`: special spines of all nine chirality candidates (C4, R107, R137, U₁₈ᵃ, V20a, V20b, V20c, V22, F(4,1,9,8)), each certified 3-deformation equivalent to its presentation complex; Fib5 and Ver₇⁺ take the B³ value on every one. The Bobtcheva–Quinn law holds on 1 090 further acyclic polyhedra of the new family. No disproof

2026-12-13. Track `spines` of the [Round 31 plan](round-31-plan.md). Conventions, the disproof standard and the labels (**Lean**, **proved**, **computed**, **conjectured**, **heuristic**, **external**, **open**) are those of the [Round 24 plan](round-24-plan.md). Notation for state sums follows [round-27-nullsector](round-27-nullsector.md) and [round-30-nullsector](round-30-nullsector.md).

**No disproof is claimed.** Every state sum evaluated on every spine built here equals its value on the special spines of B³. This is exactly what the Bobtcheva–Quinn (BQ) law predicts, so the null-sector route now depends entirely on gap G1 (§5).

## 0. Summary

1. **Construction [proved + computed].** FM's model of the Fagan–McCammond spines (the Möbius band M glued to a circle S by a degree-3 map, one disc attached along a loop γ of straight arcs across M) is extended to every odd P ≥ 3:
   * the P-fold circle is resolved into triple lines by a swept trivalent tree, encoded as a triangulation Δ(s) of a P-gon. Δ(s) undergoes P − 3 diagonal flips, one true vertex each, between the fan at a vertex a and the fan at a − 1, which matches the monodromy;
   * the second relator is a loop γ of m straight arcs across M (FM's strip sequences with P strips). At each vertex time, γ crosses one triple line for each triangle on the dual path between the two leaves it connects.

   `experiments/round31_spines_build.py` builds the disk words. For P = 3 it reproduces FM's Y₃, …, Y₁₁ (same counts, face lengths, twisted cells and state sums; §1.4). Lemma 1.2 gives the class of γ in ⟨u, v | u² = v^P⟩ as an explicit product of u^{±1} and powers of v. A search over strip sequences, pruned by the syllables of the target in the amalgam normal form, realises the second relator of every candidate (§2).
2. **Spines of the candidates [computed, certified by an independent route].** Special spines with χ = 1 and H₁ = H₂ = 0 were built for the following presentations:

   | candidate | presentation (as used) | P | vertices | 2-cells | twisted cells |
   |---|---|---|---|---|---|
   | C4 = F₂ | (x⁴yXy, xy³xY²) | 5 | 8 | 9 | 4 |
   | R107 = F₃ | (x⁴yXy, y⁴xY³x) | 5 | 12 | 13 | 2 |
   | R137 | (x³YX²Y, xy²xY⁵) | 5 | 17 | 18 | 10 |
   | V20b = F₅ | (x⁴yXy, y⁶xY⁵x) | 5 | 18 | 19 | 4 |
   | U₁₈ᵃ | (x³YX²Y, xy³xY⁶) | 5 | 21 | 22 | 10 |
   | V22 = F₆ | (x⁴yXy, y⁷xY⁶x) | 5 | 23 | 24 | 2 |
   | V20c | (x³YX²Y, xy⁴xY⁷) | 5 | 26 | 27 | 12 |
   | V20a | (x⁴YX³Y, xy³xY⁶) | 7 | 28 | 29 | 10 |
   | F₈ | (x⁴yXy, y⁹xY⁸x) | 5 | 29 | 30 | 4 |
   | controls F₄, F₇ (π₁ of order 120) | (x⁴yXy, y⁵xY⁴x), (x⁴yXy, y⁸xY⁷x) | 5 | 15, 25 | 16, 26 | 4, 4 |

   Each spine is certified 3-deformation equivalent to the presentation complex of its candidate without using the construction. The cellular presentation is read off the disk words and Tietze-reduced to two generators by Q\*\*-eliminations. Whitehead reduction then gives an automorphism of F₂ that takes one relator to u²v^{−P}. Finally the other relator is shown, by normal forms in the amalgam ℤ *_ℤ ℤ, to be conjugate to φ(r₂)^{±1} in ⟨u, v | u² = v^P⟩ (Proposition 1.3). Each candidate presentation is the one in [round-27-newcand](round-27-newcand.md) or the F(4,1,c+1,c) form of [round-29-family](round-29-family.md); C4's spine has only 8 vertices.
3. **Evaluations [computed, two evaluators, exact arithmetic].** On every spine, Fib5 = 2 and Ver₇⁺ = 1, which are the B³ values; Ver₁₁⁺ = 1 on C4, R107, R137, and on C4 also Ver₁₃⁺ and the Round 29/30 derived points take the B³ value (§3, Table 3.1). Every value was computed by two independent evaluators (backtracking and face-pairing; for Ver₇⁺ on the three largest spines, a new variable-elimination engine on two independent readings), and they agree everywhere. By Round 30 Corollary 1.7 this covers every known pure-null component on these polyhedra. So **no known state sum separates any chirality candidate's spine from B³.**
4. **The BQ law on the new family [computed].** All 1 090 distinct polyhedra "resolved M(2,5) + one disc" with at most 5 arcs are special, χ = 1 and acyclic, and 1 085 of them have twisted cells. On every one of them Fib5 and Ver₇⁺ equal the BQ prediction, which here is the B³ value (§4).
5. **Gap G1 (§5) [open; partial reduction].** The BQ law for Ver_p⁺ on ℤ-acyclic polyhedra would follow from three ingredients: a local identification (L_p) of King's Ver_p⁺ data with the mod-𝔭 reduction of Turaev's shadow state sum for SO(3)_{p−2}; Turaev's shadow formula [external]; and the congruence τ'_p(Σ) ≡ 1 mod (ζ_p − 1) for integral homology spheres [external, Murakami]. The boundary of a 4-thickening of a ℤ-acyclic 2-complex is a ℤ-homology sphere [proved]. On untwisted cells (L_p) is Round 27's computed reduction. The open part is the twisted-cell factor, i.e. the dictionary between King's t(j) = (−1)^j and the half-integer gleam phase. This is sharper than Round 27's Conjecture 4.7: it needs only mod-𝔭 local data and no chain-mail identity in characteristic 0. It is not proved here.
6. **Conjecture 2.5_AC**: not attempted.

## 1. The construction

### 1.1 Model

The coordinates follow FM (arXiv 2611.31420) and `round25_kingtv_ym.py`.
* S = ℝ/2ℤ and M = [0,1] × ℝ modulo g(x, y) = (1 − x, y + P), with P odd.
* A boundary point (x, y) of M has boundary coordinate β = y + Px (mod 2P). It lies over s = β mod 2 in S, on the sheet ("leaf") ⌊β/2⌋ mod P.
* The boundary circle of M (length 2P) covers S P times, so M ∪ S is the double mapping cylinder M(2,P) of ℤ/2 ← ℤ → ℤ/P. Moving once around S shifts leaf k to leaf k + 1.

*Resolution of the P-fold line.* Over each s, replace the cone on the P sheets by a trivalent tree with P leaves. Encode the tree as a triangulation Δ(s) of a P-gon: side q = {q, q+1} is leaf q, triangles are internal tree vertices (triple lines), and diagonals are internal edges (internal sheets).
* Δ is constant between flip times; a flip (diagonal exchange in a quadrilateral) is a true vertex.
* The monodromy requires Δ(2⁻) = ρ⁻¹(Δ(0⁺)) with ρ(q) = q + 1.
* We take Δ(0⁺) = fan(a) and flip (a, a+P−2), (a, a+P−3), …, (a, a+2), in that order, ending at fan(a−1). Each diagonal is born at a flip and dies at the same flip one turn later, so every internal sheet is a disc.
* For P = 3 there is one triangle and no flip, which is FM's model.

*The disc.* γ consists of m straight arcs A_i across M; the code takes FM's strip arcs from (x_i, i/m − j_i + ε) to (1 − x_i, (i+1)/m − j_i + ε), with strips j_i ∈ {0, …, P−1}, x_i ≡ i + j_i (mod 2) and ε = 1/(2m). The shift ε is an isotopy that moves the vertex times off s = 0.
* The arcs must be pairwise disjoint in M; this is checked on lifts, as in FM's code.
* Consecutive arcs end and start over the same vertex time c_i ∈ S. There γ passes through the tree Δ(c_i) from the leaf of A_{i−1}'s end to the leaf of A_i's start. It crosses one triple line per triangle on the dual path. Each crossing is a true vertex: the link of a transverse crossing of a triple line by the attaching curve of a disc is the θ-graph of the line plus one chord joining two of its arcs, which is K₄.
* The disc D is attached along γ.

*Faces.*
* D.
* The pieces of the internal sheets: each diagonal's sheet is cut by the γ-segments that cross it, and ends at the flip vertices where the diagonal is born and dies.
* The m regions of M between consecutive arcs. Each region is extended through the leaf collars up to the triple lines, so its two sides follow "the triple line of the triangle containing leaf ⌊β/2⌋" as β increases.

The code builds these faces by a sweep over s ∈ [0, 2). The cut at s = 0 is glued back through ρ: segment and piece identifications use union–find.

**Proposition 1.1 [proved for the construction; computed for each instance].** When the arcs are disjoint, the vertex times are distinct, no vertex is a U-turn (leaf in ≠ leaf out) and every internal sheet is cut (no annular sheet), the output is a special polyhedron, with V = (P − 3) + Σ_i (number of triangles on the i-th dual path).

*Proof sketch.*
* Every edge has exactly three wings:
  * a triple-line segment bounds the three sheets of its triangle's edges (internal pieces and leaf collars);
  * a γ-segment across a diagonal bounds D and the two pieces of that diagonal on either side;
  * an arc segment bounds D and the two M-regions on either side.
* Every vertex is a flip vertex or a transverse crossing of γ with a triple line, and both have link K₄.
* Faces are discs:
  * M-regions lie between consecutive parallel arcs of a Möbius band;
  * internal pieces are strips between two cuts;
  * D is a disc.

Each instance is in any case checked by `round25_kingtv_core.from_matveev` / `round27_nullsector_core.SP`: every edge has three occurrences, every vertex sees every pair of slots once as a corner, and χ is computed. ∎

### 1.2 The class of γ

**Lemma 1.2 [proved].** Put n(x, y) = (β − y)/P, with β normalised to [0, 2P); this is an integer with n ≡ x (mod 2). In π₁(M(2,P)) = ⟨u, v | u² = v^P⟩ (u = core of M, v = S), γ is conjugate to Π_i u^{m_i} v^{k_i}. Here m_i = n(start A_i) − n(end A_i) and k_i = (β(end A_i) − β(start A_{i+1}))/2, which equals the leaf of A_i's end minus the leaf of A_{i+1}'s start.

*Proof.*
* Base point at β = 0. For s ∈ [0, 2) let p_s be the path along S from 0 to s, and let ζ_β be the path along ∂M from β = 0 forward to β.
* In M(2,P), ∂M is identified with S, so ζ_β ≃ v^{⌊β/2⌋}·p_{β mod 2}.
* A passage through S between two sheets over the same s is a constant path in M(2,P). Hence γ ≃ Π_i p_{s(start)} A_i p_{s(end)}^{−1}.
* Lift ζ_{β_a} A_i ζ_{β_b}^{−1} to the universal cover [0,1] × ℝ of M (deck group ⟨g⟩, with g = u because ζ_{2P} lifts to g² and maps to v^P). The lift of A_i starting at (0, β_a) is g^{n_a}(A_i). It ends at g^{n_a − n_b}(0, β_b), so the loop is u^{n_a − n_b}.
* Therefore p_{s_a}A_i p_{s_b}^{−1} = v^{−⌊β_a/2⌋} u^{m_i} v^{⌊β_b/2⌋}, and consecutive v-factors combine to v^{k_i} because β(end A_i) ≡ β(start A_{i+1}) (mod 2). ∎

Lemma 1.2 is used only to *find* strip sequences. The certification in §1.3 does not depend on it.

### 1.3 Certification of 3-deformation type

**Proposition 1.3 [proved, from standard facts].** Let X be a special polyhedron with cellular presentation 𝒫_X: generators are the edges outside a spanning tree of the singular graph, and relators are the disk words. Suppose a sequence of
* Tietze eliminations of a generator occurring exactly once in some relator,
* free and cyclic reductions,
* an automorphism α of F₂,
* and the replacement of a relator r₂′ by a conjugate of r₂′^{±1} multiplied by conjugates of the other relator r₁^{±1}

transforms 𝒫_X into (r₁, r₂). Then X is 3-deformation equivalent to the presentation complex K(r₁, r₂).

Consequently, if Z is a state sum invariant under Matveev's moves and X has ≥ 2 vertices, Z(X) ≠ Z(B³) would show that K(r₁, r₂) does not 3-deform to a point, i.e. that (r₁, r₂) is not stably AC-trivial (Wright).

*Proof.*
* A 2-complex 3-deforms to the quotient by a spanning tree of its 1-skeleton, so X 3-deforms to K(𝒫_X) [external, standard: Hog-Angeloni–Metzler, *Two-dimensional homotopy and combinatorial group theory*, LMS LN 197, Ch. I].
* Q\*\*-transformations induce 3-deformations [same reference]. Each listed step is a Q\*\*-sequence:
  * the elimination of g from r = g·w (w free of g) is the automorphism g ↦ g w^{−1}, followed by deletion of g from the other relators by multiplications with conjugates of g^{±1}, followed by destabilisation;
  * the last step is a Q\*\*-sequence by definition;
  * and r₂ ≡ h r₂′^{±1} h^{−1} modulo ⟨⟨r₁⟩⟩ holds iff r₂ = h r₂′^{±1} h^{−1}·Π_j g_j r₁^{±1} g_j^{−1} in F₂.
* Conjugacy in ⟨u, v | u² = v^P⟩ (an amalgam ℤ *_ℤ ℤ with central amalgamated subgroup) is decided by cyclically reduced normal forms (syllables u and v^b, 1 ≤ b ≤ P−1, times a central power c^e, c = u² = v^P). Two cyclically reduced elements of syllable length ≥ 2 are conjugate iff their central exponents agree and their syllable sequences are cyclic rotations of each other [external, standard: Magnus–Karrass–Solitar, Thm. 4.6; Lyndon–Schupp IV.2.8]. ∎

`verify_spine` in `round31_spines_build.py` implements this:
* the cellular presentation, with a deterministic spanning tree first and then random spanning trees and elimination orders until the two-generator stage succeeds;
* Q\*\*-eliminations;
* greedy Whitehead reduction followed by a breadth-first search at minimal length, to find α with α(r_i) cyclically equal to (u²v^{−P})^{±1};
* the normal-form conjugacy test for the other relator against φ(r₂)^{±1}.

Here φ is the hand-chosen automorphism with φ(r₁) cyclically equal to (u²v^{−P})^{±1}; the run checks this as a word identity:
* x ↦ v, y ↦ u v^{−(k−1)} for x^kYX^{k−1}Y (P = 2k − 1);
* x ↦ v, y ↦ v u^{−1} for x⁴yXy (P = 5).

*Calibration.* For P = 3 the builder reproduces FM's Y_{2n+1}. The verification proves Y₇, Y₉ and Y₁₁ to be spines of AK(3), AK(4) and AK(5) by this route, independently of FM's argument. For AK(1) and AK(2) Tietze mixes the relators and no torus relator remains, which does not matter for those trivial cases.

### 1.4 Agreement with FM for P = 3 [computed]

For n = 1, …, 5, `build_spine(3, strip_arcs(3, FM sequence))` and `round30_nullsector_lib.build_trefoil_disc` agree on:
* the number of vertices (2n+1);
* the multiset of face lengths;
* the number of twisted cells (2, 2, 2, 4, 4);
* homology and χ = 1;
* Fib5 = 2 and Ver₇⁺ = 1, from both evaluators.

## 2. The spines of the candidates [computed]

`python3 -B experiments/round31_spines_run.py build` (then `reverify` for V22, F₇, V20a, whose deterministic spanning tree gets stuck), output `results/round31_spines_spines.json`. The JSON records, for each candidate:
* the strip sequence, fan vertex and flip times;
* the disk words;
* the class of γ;
* the cellular presentation;
* the two-generator relators after Tietze;
* the automorphism α;
* the conjugacy evidence.

| candidate | strips (j₀…j_{m−1}) | fan a | flip times | V | F | tw | Tietze → (s₁, s₂) | α (a, b ↦) |
|---|---|---|---|---|---|---|---|---|
| C4 | 02024 | 2 | 7/30, 11/30 | 8 | 9 | 4 | (BABaaBABaba, AAAbaab) | a ↦ v, b ↦ uVV |
| R107 | 0203024 | 2 | 3/14, 11/14 | 12 | 13 | 2 | (aBabABAbaBabAb, baaabAA) | a ↦ v, b ↦ Uvv |
| R137 | 0132104 | 0 | 1/2, 19/14 | 17 | 18 | 10 | (bAbABAAbbaBaBa, BabbaBB) | a ↦ uVV, b ↦ v |
| U₁₈ᵃ | 012432104 | 0 | 1/36, 3/2 | 21 | 22 | 10 | (bbaBBBaabAbAbaBAA, baabAAA) | a ↦ v, b ↦ uVV |
| V20b | 02031413024 | 2 | 3/22, 19/22 | 18 | 19 | 4 | (aBabABabbaBAbABBAbaBabAb, baBBabb) | a ↦ Uvv, b ↦ v |
| V20c | 01230432104 | 0 | 1/44, 27/22 | 26 | 27 | 12 | (bAbABBaabAAAAbbaBaBa, BabbaBB) | a ↦ uVV, b ↦ v |
| V22 | 0203142413024 | 0 | 31/26, 47/26 | 23 | 24 | 2 | (abABBAbabABabaBABabbaBABabABAba, ABAbababAB) | a ↦ vvvU, b ↦ uVV |
| V20a | 012432106 | 0 | 1/54, 1/27, 3/2, 23/12 | 28 | 29 | 10 | (abAAABBBABAbbbaaa, abbbbaBBB) | a ↦ Uvvv, b ↦ v |
| F₈ | 02031420302413024 | 2 | 35/34, 59/34 | 29 | 30 | 4 | (AbaBBabABabAbaBBBabAbaBAbbABaBAbbbABaBAbaBBabAb, AbbABaBBaBAbb) | a ↦ vUvvUvv, b ↦ Uvv |
| F₄ (control) | 020313024 | 4 | 1/6, 7/18 | 15 | 16 | 4 | (aBAbABaBAbaBabAbaBBabAb, aBaBabAbAb) | a ↦ vUvv, b ↦ Uvv |
| F₇ (control) | 020314202413024 | 4 | 1/10, 23/30 | 25 | 26 | 4 | (baBBabaBAbbABaBAbbABAbabABAbaBBabA, AbbbABB) | a ↦ uVV, b ↦ v |

Notes.
* Numbers of strip sequences realising the target (pruned search, cap 400): C4 25, R107 35, U₁₈ᵃ 45, V20a 63. The table reports the sequence and resolution with the fewest vertices (exhaustive over fan vertices and flip placements between vertex times).
* The number of arcs equals the number of u-syllables of φ(r₂): 5, 7, 7, 11, 9, 13, 11, 9, 17 for C4, R107, R137, V20b, U₁₈ᵃ, V22, V20c, V20a, F₈. For F_c this is 2c + 1.
* Every spine has χ = 1, H₁ = 0, H₂ = 0 and ≥ 8 vertices, so King's theorem applies.
* For the eight trivial-group candidates the spines are contractible special polyhedra in the 3-deformation class of the candidate. **A state sum separating any of them from B³ would disprove the stable AC conjecture for that candidate.** F₄ and F₇ present the binary icosahedral group (order 120; Round 27 newcand). Their spines are acyclic and not simply connected; they serve as controls for the BQ law beyond the contractible case.

## 3. Evaluations [computed]

Commands in §7. Fib5 and Ver₇⁺ on all spines; Ver₁₁⁺ on C4, R107, R137; Ver₁₃⁺ and the derived points of Rounds 29/30 on C4.

Every value is computed twice, with no shared code beyond the disk words:
* Round 27's backtracking evaluator `statesum(SP(disks), point)`;
* Round 30's face-pairing evaluator `facepairing_from_disks(disks).statesum(point)`, which does its own corner tracing, cell reconstruction, twistedness and vertex colourings.

Reference values (V2_2_thick, Bing, abalone): Fib5 = 2, Ver₇⁺ = 1, Ver₁₁⁺ = Ver₁₃⁺ = 1, twisted = Fib5 ⊠ VecZ2 = 1, Fib5 ⊠ Fib5 = −1.

**Table 3.1.** BT = Round 27 backtracking evaluator, FP = Round 30 face-pairing evaluator (both on the disk words, exact arithmetic). VE = `experiments/round31_spines_ve.py`, a bucket-elimination contraction (greedy min-scope order, sparse factors) run on *two* readings of the same spine: Round 27's `SP` arcs/twists and Round 30's `FacePairing` vertex cells/twists. Entries "a/b" give the two evaluators of that column; ✓ means both readings give the B³ value. Reference values: Fib5 = 2, Ver₇⁺ = Ver₁₁⁺ = Ver₁₃⁺ = 1.

| spine | V | tw | Fib5 BT/FP | Ver₇⁺ BT/FP (secs) | Fib5, Ver₇⁺ VE SP/FP | Ver₁₁⁺ VE SP/FP | further points (BT/FP) |
|---|---|---|---|---|---|---|---|
| C4 | 8 | 4 | 2/2 | 1/1 (0.0) | ✓ | 1/1 | Ver₁₁⁺ 1/1, Ver₁₃⁺ 1/1, twisted 1/1, Fib5⊠VecZ2 1/1, Fib5⊠Fib5 −1/−1 |
| R107 | 12 | 2 | 2/2 | 1/1 (0.1) | ✓ | 1/1 | |
| F₄ (control) | 15 | 4 | 2/2 | 1/1 (0.3) | ✓ | — | |
| R137 | 17 | 10 | 2/2 | 1/1 (0.8) | ✓ | 1/1 | |
| V20b | 18 | 4 | 2/2 | 1/1 (1.9) | ✓ | (out of memory) | |
| U₁₈ᵃ | 21 | 10 | 2/2 | 1/1 (9.9) | ✓ | — | |
| V22 | 23 | 2 | 2/2 | 1/1 (39.7) | ✓ | — | |
| F₇ (control) | 25 | 4 | 2/2 | 1/1 (128.6) | ✓ | — | |
| V20c | 26 | 12 | 2/2 | not run (BT too slow) | ✓ | — | |
| V20a | 28 | 10 | 2/2 | not run | ✓ | — | |
| F₈ | 29 | 4 | 2/2 | not run | ✓ | — | |

* **Every entry equals the B³ value, and every pair of evaluators agrees.**
* Ver₇⁺ on V20c, V20a and F₈ comes from VE only, on the two independent readings (maximal factor scope 18–19 variables, at most 11 s). The VE engine itself agrees with both backtracking evaluators on all eight spines where both were run and on the three references, so this is a genuine second check of the contraction, but it shares the point data (vertex tensors) with BT/FP.
* Ver₁₁⁺ (5 labels) by VE exceeded the 3 GB memory cap at V20b (scope 14); it was not pursued further.
* By Round 30 Corollary 1.7, Fib5 and Ver₇⁺ cover every known pure-null component on these contractible polyhedra. Hence no known King-type pure-null state sum separates any of the eight trivial-group candidates from B³.
* Logs: `results/round31_spines_eval_main.{txt,json}` (BT/FP, Fib5 and Ver₇⁺; the run was stopped during V20c's Ver₇⁺), `results/round31_spines_eval_fib5big.{txt,json}` (BT/FP Fib5 on F₇, V20c, V20a, F₈), `results/round31_spines_eval_small.{txt,json}` (C4, all points), `results/round31_spines_eval_ve.{txt,json}` (VE, Fib5 and Ver₇⁺, all spines), `results/round31_spines_eval_ve11.{txt,json}` (VE with Ver₁₁⁺; ends with the MemoryError at V20b).

## 4. The BQ law on the family "resolved M(2,P) + one disc" [computed]

`python3 -B experiments/round31_spines_family.py --P 5 --mmax 5` enumerates every FM strip sequence with m ∈ {3, 5} arcs on the resolved M(2,5) base (fan vertex 0, two flips). It keeps the sequences with disjoint arcs and no U-turn and removes duplicates (same disk words up to rotation and inversion). Each polyhedron is checked against the full BQ law, Z = c·t₁^{−2} if b₂ = 0 and p ∤ t₁ and Z = 0 otherwise, for Fib5 and Ver₇⁺, with both evaluators.
* Result: **1 090 distinct special polyhedra** (up to 17 vertices), all with χ = 1 and H₁ = H₂ = 0, and 1 085 of them with twisted cells (hence non-thickenable).
* There are **0 violations** of the BQ law, so every value is the B³ value, and **0 evaluator disagreements**.
* The family consists of 2-complexes of presentations (T(2,5) relator, any second relator of FM type), so it contains the spines of the P = 5 candidates' cousins. That every member is acyclic matches the abelianisation of Lemma 1.2's word.

* Log: `results/round31_spines_family.txt` (the JSON dump was not produced in this round; rerun with `--json` to obtain it).

## 5. Gap G1: what a proof of the BQ law needs

After §3, gap G1 (the BQ law for Fib5 and Ver_p⁺ on contractible special polyhedra) is the whole remaining content of the null-sector route for every known component (Round 30 Corollary 1.7). We record a reduction that is sharper than Round 27's Conjecture 4.7.

**Lemma 5.1 [proved].** Let W be a compact oriented 4-manifold that collapses onto a ℤ-acyclic 2-complex X (for instance a 4-thickening of X, or Turaev's W(X, gl)). Then ∂W is an integral homology 3-sphere and σ(W) = 0.

*Proof.* H_*(W) = H_*(pt). By Lefschetz duality H_k(W, ∂W) ≅ H^{4−k}(W), which is ℤ for k = 4 and 0 otherwise. The long exact sequence of (W, ∂W) gives H_k(∂W) = H_k(S³). σ(W) = 0 because H₂(W) = 0. ∎

**Proposition 5.2 [conditional; the external inputs are cited, not re-proved].** Let p ≥ 5 be prime, 𝒱 = SO(3)_{p−2} the modular category of U_q(sl₂) at q = e^{πi/p} restricted to integer spins 0, …, (p−3)/2, and 𝔭 a prime above p in a cyclotomic ring O containing all the data. Assume:

* **(L_p)** for every special polyhedron X there are a gleam gl_X (half-integers with Turaev's ℤ/2-reduction) and a unit u with Z_{Ver_p⁺}(X) = u^{χ(X)}·(⟨X, gl_X⟩_𝒱 mod 𝔭), where ⟨X, gl⟩_𝒱 is Turaev's shadow state sum (6j-symbols of 𝒱 at vertices, quantum dimensions and gleam phases v_c^{2gl(f)} on cells).

Then Z_{Ver_p⁺}(X) = Z_{Ver_p⁺}(B³) for every ℤ-acyclic special polyhedron X with ≥ 2 vertices. In particular the BQ law holds on all contractible ones, and every known pure-null component is AC-blind.

*Proof (outline).*
* Turaev's shadow formula [external: V. Turaev, *Quantum invariants of knots and 3-manifolds*, de Gruyter 1994, Ch. IX–X] expresses ⟨X, gl⟩_𝒱 as an explicit unit (powers of D and of the Gauss-sum phase Δ, depending only on χ(X) and σ(W)) times τ_𝒱(∂W(X, gl)).
* By Lemma 5.1, ∂W is a ℤ-homology sphere and σ = 0.
* For the SO(3) invariant at a prime root of unity, normalised to 1 on S³, τ′_p(Σ) ∈ ℤ[ζ_p] and τ′_p(Σ) ≡ 1 mod (ζ_p − 1) for every ℤ-homology sphere Σ [external: H. Murakami, Math. Proc. Cambridge Philos. Soc. 117 (1995) 237–249; integrality also G. Masbaum, J. Roberts, Math. Proc. Cambridge Philos. Soc. 121 (1997) 443–454].
* Calibrate the unit on W = B⁴ (X = abalone). ∎

*What is known about (L_p).*
* Quantum integers reduce as [n]_q ≡ ±n mod 𝔭. For admissible spins at level p − 2 every quantum factorial in the Racah formula has argument ≤ p − 1, hence is a 𝔭-unit. So the quantum 6j-symbols and dimensions reduce mod 𝔭 to the classical SO(3) 6j-symbols mod p and to w(j) = 2j + 1. This is the content of Round 27 §3.3–3.4: exact for p = 5, up to signs for p = 7, classical description for p ≤ 13.
* On untwisted cells the gleam can be 0. On spines of 3-manifolds (no twisted cell), ⟨X, 0⟩ is the Turaev–Viro spine sum (Turaev–Walker), and (L_p) is Round 27's reduction statement.
* **The open part is the twisted-cell factor**: whether King's twist sign t(j) = (−1)^j of Ver_p⁺ equals the reduction of the half-integer gleam phase v_j^{±1} mod 𝔭, possibly after a gauge that couples t to the vertex signs.
  * Naive conventions give v_j ≡ 1 mod 𝔭 for integer spins, which does not match t(1) = −1.
  * A triad sign gauge cannot change t (it cancels along every edge).
  * Round 30's grading twists do not apply, since Ver_p⁺ has no ℤ/2-grading.
  * So (L_p) needs either a sign convention in which v_1 ≡ −1, or a gauge of King's normalisation not yet described (compare Round 30 §4: the gauge group of King's normalisation is not known).
* **open.** Proposition 5.2 replaces Conjecture 4.7, a characteristic-0 chain-mail identity for a 4-thickening, by the local mod-𝔭 identity (L_p). (L_p) involves finitely many vertex and cell weights per p, plus a choice of gleam rule compatible with King's moves.

*Remarks.*
1. For thickenable polyhedra (spines of 3-manifolds), Proposition 5.2 is unconditional modulo the external results: Turaev–Walker plus Murakami's congruence give the BQ law on ℤ-acyclic 3-manifold spines. This is AC-irrelevant, since contractible 3-manifold spines are spines of B³ and are T-move equivalent to its standard spines (Perelman; Matveev–Piergallini).
2. The computations of §3–4 and of Rounds 27 and 30 are consistent with (L_p) on every twisted polyhedron tested: values ≡ 1 mod (ζ − 1) after normalisation.
3. A disproof through Ver_p⁺ would need (L_p) to *fail*, and in a way that survives every gauge. Since all twisted evaluations obey the BQ law, this looks unlikely (**heuristic**).

## 6. Status of the decisive questions

| question | status |
|---|---|
| 1. special spines of two-torus-relator candidates | **done** for C4, R107, R137, U₁₈ᵃ, V20a, V20b, V20c, V22, F₈ (and the controls F₄, F₇): special, χ = 1, H₁ = H₂ = 0, certified 3-deformation equivalent to the presentation complex (Prop. 1.3) [proved + computed]. The general construction is Prop. 1.1 and Lemma 1.2 [proved] |
| 2. Fib5, Ver_p⁺ on them | Fib5 = 2 and Ver₇⁺ = 1 (the B³ values) on all spines; Ver₁₁⁺, Ver₁₃⁺ and the derived points on the small ones; two evaluators agree [computed]. No separation |
| 3. gap G1 | **open**; reduced to the local mod-𝔭 identity (L_p) plus external theorems (Prop. 5.2, outline); 1 090 new acyclic, mostly twisted polyhedra obey the BQ law [computed] |
| 4. Conjecture 2.5_AC | not attempted |

The disproof standard is not met.

## 7. Reproduction

All heavy runs used `nice -n 10 bash -c 'ulimit -v 3000000; …'`, single-threaded.

```
# build + certify (about 4 min; V20a's resolution search dominates)
python3 -B experiments/round31_spines_run.py build --only C4,R107,R137,U18a,V20b,V20c,V22,F4ctl,F7ctl,F8,V20a
python3 -B experiments/round31_spines_run.py reverify --only V22,F7ctl,V20a
# evaluations
python3 -B experiments/round31_spines_run.py eval --points Fib5,Ver7 --json results/round31_spines_eval_main.json \
        > results/round31_spines_eval_main.txt
python3 -B experiments/round31_spines_run.py eval --only F7ctl,V20c,V20a,F8 --points Fib5 \
        --json results/round31_spines_eval_fib5big.json > results/round31_spines_eval_fib5big.txt
python3 -B experiments/round31_spines_run.py eval --only C4 --big 13 \
        --points Fib5,Ver7,twisted,Fib5xVecZ2,Fib5xFib5,Ver11,Ver13 --json results/round31_spines_eval_small.json \
        > results/round31_spines_eval_small.txt
# variable elimination on both readings (about 30 s)
python3 -B experiments/round31_spines_ve.py --points Fib5,Ver7 --json results/round31_spines_eval_ve.json \
        > results/round31_spines_eval_ve.txt
python3 -B experiments/round31_spines_ve.py --points Fib5,Ver7,Ver11 --json results/round31_spines_eval_ve11.json \
        > results/round31_spines_eval_ve11.txt   # MemoryError at V20b under the 3 GB cap
# family test of the BQ law (about 3 min)
python3 -B experiments/round31_spines_family.py --P 5 --mmax 5 > results/round31_spines_family.txt
```

Files written (all new):
* programs:
  * `experiments/round31_spines_build.py`: model, sweep builder, Lemma 1.2, amalgam normal forms, Tietze, Whitehead, verification, strip search, resolution optimiser;
  * `experiments/round31_spines_run.py`: candidates, build, reverify, eval;
  * `experiments/round31_spines_family.py`: §4;
  * `experiments/round31_spines_ve.py`: variable-elimination state sums on the SP and FacePairing readings;
* results: `results/round31_spines_spines.json` (spines, certificates), `results/round31_spines_eval_main.{txt,json}`, `results/round31_spines_eval_fib5big.{txt,json}`, `results/round31_spines_eval_small.{txt,json}`, `results/round31_spines_eval_ve.{txt,json}`, `results/round31_spines_eval_ve11.{txt,json}`, `results/round31_spines_family.txt`.
* No Lean files and no certificates directory entries were written this round; the certificates of Prop. 1.3 (Tietze logs, Whitehead automorphisms, conjugacy data) are stored in `results/round31_spines_spines.json`.

## 8. Leads for Round 32

1. **Prove (L_p) for p = 5 (Fib5).** Write Turaev's shadow state sum for the Fibonacci/SO(3)₃ category with explicit gleams in King's normalisation (vertex 6j-symbols, cell weights, edge factors). Determine the gleam rule (½·tw or another) and the sign convention or gauge under which its reduction mod (√5) is Fib5. With Proposition 5.2 this proves the BQ law for Fib5 on every ℤ-acyclic special polyhedron and closes the Fib5 part of the route. Then do the same for Ver₇⁺ (p = 7: exact signs of V are needed, Round 27 §3.3).
2. **Use the spines for other invariants.** The certified spines (C4 with only 8 vertices, R107 with 12) are now the smallest known contractible special polyhedra in the 3-deformation classes of the candidates. They suit any further local state sum, e.g. new pure-null solutions (Conjecture 2.5_AC counterexamples) and higher Verlinde points Ver₁₇⁺, Ver₁₉⁺ on C4. They also suit Matveev-move simplification searches: a T/L-move path from C4's 8-vertex spine to a B³ spine would prove C4 stably AC-trivial.
3. **Conjecture 2.5_AC.** Search for connected pure-null solutions without ℤ/2-grading in four-label charts modulo grading twists (Round 30 Lead 1), evaluating every new component on C4's and R107's spines.
