# Research round 38

2026-12-14. This is the fifteenth disproof-directed round ([plan](round-38-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **The coverage gap was a directedness artefact** ([coverage](round-38-coverage.md)).
  - Lemma 1 (proved): a forward frozen move z = cyc(A·w) that swallows the whole relator has as its inverse a "B-move" z → qZq⁻¹v of length |z| + |W| + 2|q|, which no forward move from z reaches. So every closure since Round 33 explored a directed graph, while a frozen family is a component of the undirected one. At cap 26 the undirected ball holds exactly the partners that the directed search needed caps 32–33 for.
  - Theorem 1 / 1′ (proved, using annular diagrams and Greendlinger's lemma): for a C′(1/6) frozen word W with longest piece m, every partner s′ of s lies in the undirected ball of cap max(|s|, |s′|) + E(W), E(W) ≤ 4m − 1. Round 37's refutation of a one-layer bound came from the directed search.
  - The undirected F₃ bwl 21 closure contains every state of the directed one and adds 39; every new end state is a T(2,5) state with reflection in D, and all 916 cross-family cases are separated. On all 8,106 C′(1/6) component lines the closure's families are exact. A cap-30 coverage test over all 81,015 component lines finds 495 lines that gain partners; closed under the closure's rules they give 558 end states, all in D, and 86 cross-family cases, all separated.
- **W₂'s two families are distinct; (TW∞) is reformulated in Lean** ([twinf](round-38-twinf.md)).
  - A 16-point quotient of order 43,008 (O₂ = 2⁷, quotient PGL(2,7)) separates W₂'s families A and B = τ(A), so W₂ is a two-family coincidence like W₁. G_{W₂} has index 2 in a group Λ in which τ is inner, which explains why SL(2) characters cannot see the difference.
  - Lean `TwInf`: (TW∞) holds iff every base partner's torus partners lie in the six skeleton relators; a Dehn-twist symmetry or a reflection outside D of a base partner refutes it; under (TW∞) each Aut-class has at most 12 base partners.
  - A frame test on 14,917 classes (WL ≤ 34) has 0 violations, including the first 13 classes with partners of both torus types. A first certified (K_adj) test separates 398 of 400 pairs; one candidate (u = XXXyxxy for W = XXXXYYxYXyyyXyyyXYxxxxy) is open.
- **Uniform separation: the largest recurring shape is closed, and a general locality lemma is in Lean** ([uniform](round-38-uniform.md)).
  - Lean `UniformLocal`: any "local permutation + shift" model with decide-checked window data gives a separation for every K. Model S0 kills shape 0, x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y² (504 real cases in F₃, V20b, V22), for every K, and separates 460 of its 462 pair templates for every K ≥ 13 (Lean); the real cases have checked certificates.
  - Lean `UniformW2Conj`: modulo W2_k, P(m,+) ~ P(m+3,−), Q ~ P(0,+), Q′ ~ P(0,−), T^∓ ~ P(0,±)⁻¹. So the W2_k partner families collapse to P(a,+)^{±1}; the 61 real cases reduce to 15 questions, and none pairs equal a (if one did, it would be an element of Ŝ outside D).
  - Lean `UniformW2SL2`: on G₃, P(m,±) ≁ P(m+30,±)^{±1} for every m (SL(2,41)).
- **C1 is still undecided; Theorem E's coset route is closed** ([census](round-38-census.md)).
  - Randomized matrix screens find no homomorphism of C1 into PSL(4,11), PSL(6,3), PSL(4,23), PSp(4,43), G₂(11), HN, O'N, Ly or J4 (miss probabilities bounded by e^{−λ}; the J4 screen is weak). Every non-trivial image of C1 in PGL(4, F) is absolutely irreducible (proved).
  - An explicit n-shift map σ_n maps the 1,920 frozen classes of E(n) onto those of E(n+1) for n = 9, 10, 11, and σ_n(B_n) = B_{n+1}. σ-stability for all n ≥ 9 is conjectured.
  - L = ⟨a, b | a², u⁵, v²⟩ is infinite and not virtually cyclic, so ⟨b^m⟩ has infinite index for every m and the Round 37 route to Theorem E cannot work. b¹⁰ = 1 in L is conjectured.
- **Stable route: freeness certificates close the calibration gap** ([stable](round-38-stable.md)).
  - A freeness prover with line certificates (Tietze, Whitehead automorphisms of ⟨alive | x_i²⟩, absorption) shows that all 19 GAP-undecided B³ tw = 3 classes are free, and certifies 1,405 classes at cap 4 and 41,463 at cap 5.
  - 27 cap-5 classes that passed Round 37's battery are not free (tw = 5, 6, where the S₄ stage was off); with S₄ up to k ≤ 6 the battery is exact on B³'s component at caps 4 and 5.
  - Anneals with the S₃ score from V22, C4, R107, R137, U18a and E562 meet no class with all scores 0. The three-colour state sums are blind at every fixed weight pair tried and not N-invariant.

## Track reports

| Track | Result |
| --- | --- |
| [(TW∞), (K_adj) and the low region](round-38-twinf.md) | **Lean** `Round38.TwInf.{tw_iff_partners, stab_le_of_tw, not_tw_of_stab, not_tw_of_two_partners, frame_unique_of_tw, orbit_inter_finite_of_tw, …}`. **Proved**: (TW∞) implies an (ineffective) a priori bound L(c₀); W₂ = t₂·τ(r₀)⁻¹; G_{W₂} has index 2 in Λ with τ inner there; τ fixes an irreducible character iff the representation extends to Λ. **Computed**: W₂ A ≠ B (16T1842, certificate); frame test on 14,917 classes, 0 violations, 13 cross-type classes; no infinite stabilisers among 34,465 slice words; (K_adj) 398 / 400 pairs separated, one open candidate. **Open**: (TW∞), an effective L(c₀). |
| [Coverage and exact partner bounds](round-38-coverage.md) | **Proved**: Lemma 1 (inverse moves: forward or B-moves); Theorems 1, 1′ (exact partner cap for C′(1/6), external: annular diagrams, Greendlinger). **Computed**: undirected F₃ bwl 21 closure (137,991 nodes, 77,725 classes, 39 new states, 0 outside D, 916 FAMOPEN separated, 4 INFSTAB decided); C′(1/6) families exact; cap-30 coverage test on all 81,015 component lines (558 end states in D, 86 + 41 cases separated); cap 30 is not a bound (one start word of length 42 needs cap 34). **Open**: bounds for the 72,909 non-C′(1/6) lines; V20b bwl 26, E562 bwl 32 not attempted. |
| [Uniform separation, next shapes](round-38-uniform.md) | **Lean** `Round38.UniformLocal` (`kill_of_local`, `sep_of_local`, `modelA_sep_TpTm`), `UniformShape0.S0_sep_all`, `S0_sep_orig`, `UniformW2Conj.{P,Q,Qp,Tm,Tp}_conj`, `UniformW2SL2.sep_P30{,_minus}`. **Computed**: pool of 3,022 cases, 871 shapes, 93 multi-K shapes; 560 PERM + 20 MAT certificates; shapes 8 and 15 partly separated for every K; shapes 1 and 2 have no q-block model in 56 / 42 geometries; P(m) vs P(m+30) for k = 5, 6 except one residue class each. **Open**: P(m) vs P(m+30) uniformly in k; shapes 1, 2. |
| [C1 and the bridges of E(n)](round-38-census.md) | **Proved**: C1's non-trivial images in PGL(4, F) are absolutely irreducible; σ_n separates bounded from growing runs exactly when n ≥ 9; ⟨b^m⟩ has infinite index in L for every m. **Computed**: randomized C1 screens of nine groups (no hit); σ_n bijective on the 1,920 frozen classes for n = 9–11, 1,919 / 1,920 frame cosets preserved (the remaining one is the torus family x^{2n−1}y²); L infinite (index-132 subgroup with abelianisation ℤ² ⊕ ℤ/2 ⊕ ℤ/5); ord(b) | 10 in every quotient tested. **Conjectured**: σ-stability for n ≥ 9; b¹⁰ = 1 in L. |
| [Stable route: exact scores, calibration, three colours](round-38-stable.md) | **Proved**: validity of the prover's moves. **Computed**: 19 + 1,405 + 41,463 freeness certificates (independent checker); 27 non-free flagged cap-5 classes certified at index 4; battery exact on B³ at caps 4–5 with S₄ to k ≤ 6; B³'s free members at cap 5 have tw ≤ 5; S₃-energy anneals (bounds only); tv~_{3,1} at 11 fixed weight pairs blind and not N-invariant. **Open**: the unspecialised three-colour invariant. |

## Coordinator checks

- **coverage.**
  - Lemma 1 was read and is sound. Own test: for 78 constructed cyclically reduced words s = qZq⁻¹v, s → Z is a forward move and Z → s is not; on 36,270 forward edges between random short words there is no asymmetry, as Lemma 1 predicts (case (D) needs a whole relator inside s).
  - `round36_coord_sepcheck.py` on the four certificate files: 912 FTHREE + 4 MAT, 34 FTHREE + 7 MAT, 1 FTHREE, 42 FTHREE + 42 MAT + 2 PERM; ALL OK on each.
  - `round38_coverage_open.cpp` rebuilt (source md5 as recorded); the undirected F₃ bwl 21 closure rerun gives the same counts (137,991 nodes, 77,725 classes, 510,935 states first reached by B-moves, 76,679 end states in D, 0 outside, 916 FAMOPEN), an identical INFSTAB file and an identical signature (only the header's depth parameter differs; the maximal depth is 25).
- **twinf.**
  - `TwInf.lean` recompiled (2.2 s), no sorry, no native_decide; the 8 theorems use only propext, Classical.choice and Quot.sound (four use only propext). They are abstract group-action statements.
  - `round36_coord_sepcheck.py`: W₂ file 4 PERM OK; (K_adj) file 346 MAT + 52 PERM OK; ALL OK.
  - Own GAP check: both 16-point quotients have order 43,008, are transitive and kill W₂; in both, r₀ ≁ τ(r₀)^{±1} and s₀ ≁ t₂^{±1}, with a positive control. W₂ is conjugate in F₂ to t₂·τ(r₀)⁻¹, and τ(W₂) ~ W₂.
- **uniform.**
  - The four Lean files recompiled; all 14 main theorems use only standard axioms, with no sorry and no native_decide. The statements of `P_conj`, `Q_conj`, `Tp_conj` were read (conjugacy modulo the normal closure of W2_k, with explicit conjugators).
  - `round36_coord_sepcheck.py`: 560 PERM OK, 20 MAT OK, ALL OK.
  - Own implementation of model S0 in the original generators: it kills W_K for K = 3–120, 199, 256, and every class-A template has cycle type (1, 2K) and every class-B template (K, K+1) for K = 8–120, 199, 256, with 0 mismatches.
- **census.**
  - Own GAP computation: L ↠ PSL(2,11) (one epimorphism, ord(b) = 5), and the preimage of ⟨b⟩ has index 132 and abelian invariants [0, 0, 2, 5]; so L is infinite and not virtually cyclic.
  - Own implementation of σ_n: σ_n(B_n) = B_{n+1} cyclically for n = 9–39.
  - The PGL(4, F) irreducibility proof was read and is sound (C1 is perfect; a reducible image lies in a solvable extension of images in PGL(k) × PGL(4−k), and C1 has no non-trivial image in PGL(1), PGL(2), PGL(3)).
- **stable.**
  - The freeness checker was read; its moves (Tietze elimination, Whitehead automorphisms that fix or conjugate the involution generators, absorption, new generators, substitution) are valid, and acceptance gives Γ ≅ (ℤ/2)^{∗k}.
  - Freeness certificates: 19 / 19, 1,405 / 1,405 and 41,463 / 41,463 accepted; the negative control rejects all. Round 37's checker accepts the 27 non-freeness certificates (0 under its negative control).
  - No class has both a freeness and a non-freeness certificate (41,463 free codes against 2,320 non-free codes from Rounds 37–38). The 19 Round 37 undecided classes are exactly the 19 codes of the new freeness file.
- **Not rerun:** the twinf frame test on 14,917 classes, the Λ structure and the Singular character variety, the (K_adj) hard-case searches; the coverage track's C′(1/6) exactness check and the cap-30 test over all lines; the uniform classification and model searches for other shapes; the census screens and the 1,920-class shift comparison; the stable anneals and three-colour computations.

## Corrections and clarifications to earlier rounds

- **All closures since Round 33: directed search.** The frozen-family search used forward moves only, so it explored a directed graph; the family of s is a component of the undirected move graph. Statements "closes with nothing outside D" in Rounds 33–37 hold for directed reachability. The undirected F₃ bwl 21 closure adds 39 states, and every new end state is in D; other closures have not been rerun undirected. The family test's `frozen_connect` is still directed (this can only miss connections, i.e. leave cases open, never create false separations; every FAMOPEN case was separated by a finite quotient anyway).
- **Round 37 exact, partner bounds.** "A BFS cap of L does not give all partners of length ≤ L, even for C′(1/6) classes" and the refutation of the one-layer bound came from the directed search. With undirected search, Theorem 1′ gives an exact cap for C′(1/6) words. Of Round 37's 64 coverage states, 36 are in the undirected closure; of the other 28, 3 are genuine misses of the cap-26 search and 25 arise only through words of length 27–30 (Round 37's L = 30 reprocessing rule). None of the 28 has an end state, a coincidence or a family-test element.
- **Round 37 census, Theorem E.** The suggested coset enumeration of L over ⟨b^m⟩ cannot terminate: L is not virtually cyclic, so ⟨b^m⟩ has infinite index for every m.
- **Round 37 bridge, W₂.** "Whether A = B is open" is settled: A ≠ B.
- **Round 37 stable, calibration.** "Flagged" at tw = 5, 6 did not mean "passes S₄" (the stage was off for k > 4); 27 such cap-5 classes are not free. The battery with S₄ up to k ≤ 6 is exact on B³ at caps 4–5.
- **Round 37 bridge, slice checker.** Round 37's slice checker treated infinite stabilisers as trivial; the twinf track found none among the 34,465 minimal slice words, so no result changes.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Cross-family cases: every case met so far is separated, now including the undirected F₃ bwl 21 closure and its cap-30 coverage extension. Shape 0 and W2_k are separated for every K, and the W2_k partner families are known up to conjugacy.
  - Families: exact for torus classes (Lemma E), for infinite-stabiliser classes (Round 37) and for C′(1/6) classes (Theorem 1′, undirected search).
  - Still open:
    - (TW∞) and (K_adj); one (K_adj) candidate pair is undecided;
    - partner bounds for non-C′(1/6) frozen words (72,909 of F₃ bwl 21's component lines);
    - undirected reruns of the other closures (V20a/b/c, V22, U₁₈ᵃ, E562, E(n));
    - P(m) vs P(m+30) on W2_k uniformly in k.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. New candidates: none (C1 would be one if its group is trivial).
- **Quotients of AK(3)** (ordinary route). Not worked on; unchanged since Round 35.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - Freeness and non-freeness of Γ(P) are now both certified line by line; the battery is exact on B³'s classes at caps 4–5.
  - No candidate member passes within the caps and searches; three-colour state sums at fixed weights are blind.

## Leads for Round 39

1. **(K_adj) and (TW∞).** Decide the open pair (is ⟨XXXXYYxYXyyyXyyyXYxxxxy, XXXyxxy⟩ trivial, is u ~ XXXXyxxxy^{±1}?), extend the certified (K_adj) test to all 794 candidates and all 14,917 classes, and prove (TW∞) starting with the Dehn-twist case and a bound on |t| in minimal frames (≤ 17 observed).
2. **Exact families beyond C′(1/6), and undirected reruns.** C′(1/4)–T(4) annular diagrams (52,406 of the non-C′(1/6) lines meet the C′(1/4) piece condition) or conjugator bounds for free-by-cyclic G_W; descent of long start words; an undirected `frozen_connect`; rerun V20b, V22, E562 closures undirected and push V20b to bwl 26, E562 to bwl 32.
3. **Family collapse by free-group identities.** Mine identities u = W·g v g⁻¹ between partner templates of each recurring shape, as `P_identity` does for W2_k; a collapse that pairs equal classes on frames outside D is an elimination. Test the U1 group in every frame against all 93 multi-K shapes; SL(2,p) traces per K for shapes 1 and 2.
4. **Census.** Prove b¹⁰ = 1 (or b¹⁰ central) in L by Knuth–Bendix or rewriting (triviality half of Theorem E); prove that the closure moves commute with σ_n (B_n bridge lemma for all n); settle C1 for every PSL(4,q), PSp(4,q), PSU(4,q) by a PGL(4) character-variety computation.
5. **Stable route.** Use the prover's residual (total relator length after greedy simplification; 0 iff freeness is certified) as the search energy from V22's tw = 2 members and C4's lowest-score classes; standard final test = battery with S₄ to k ≤ 6, then the prover, then GAP and Whitehead.
6. **Levels (ordinary route, not run since Round 35).** Decide the order of q in H₄ = ⟨p, q | p²qp⁻² = q², (p⁻¹q)⁴⟩.
