# Research round 39

2026-12-14. This is the sixteenth disproof-directed round ([plan](round-39-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Theorem E is now a Lean theorem: E(n) presents the trivial group iff 5 ∤ 2n − 1** ([census](round-39-census.md)).
  - b¹⁰ = 1 in L = ⟨a, b | a², u⁵, v²⟩ (u = b⁻¹ababa, v = aBaBabaBaBabaB). The proof is an explicit product of 132,328 conjugates of relators (Lean `CensusB10.b10_mem`). It was found by Reidemeister–Schreier with proof tracking in an index-12 subgroup, where b⁵ is visibly conjugate to both b⁵ and b⁻⁵.
  - Lean `CensusThmE.E_iff` derives Theorem E from b¹⁰ = 1 directly, with Round 34's `E_nontrivial` for the other half. E562 = E(4) is trivial by `E562_trivial`, previously known only by coset enumeration.
  - So every E(n) with 5 ∤ 2n − 1 (n = 4, 5, 6, 7, 9, …) is a balanced presentation of the trivial group with Round 34's order-12 local group: an infinite family of candidates. Whether Ŝ(E(n)) is finite is the open bridge question.
  - Also in Lean: b has order exactly 10, b⁵ is central, and u is conjugate to b² in L.
- **Round 38's open (K_adj) pair is separated; Dehn-twist symmetries of E562's base partners are excluded** ([kadj](round-39-kadj.md)).
  - u = XXXyxxy is conjugate to neither base partner t₇ = XXXXyxxxy nor t₅ = XYxYYYxYXyyyXyyy (nor their inverses) in G_W, W = XXXXYYxYXyyyXyyyXYxxxxy. The witness is a degree-30 action with image 2⁴·A₈ (non-split, order 322,560); Lean `KadjOpen`. So no (K_adj) failure occurs here.
  - Lemma M (proved): if H₁(G) = ℤ, all elements of degree ±1 are conjugate up to inversion modulo G″. So no metabelian quotient, and no reducible SL(2) representation, can separate a (K_adj) pair. This is why SL(2) was blind on these pairs.
  - The certified (K_adj) test now covers whole level sets: 3,520 / 3,520 pairs on the 13 cross-type classes. On all 14,917 classes, 139,878 of 140,692 class pairs are separated; 814 pairs in 262 classes are open.
  - Theorem TW (proved, modulo cited standard facts and a finite computation): no base partner of E562 has a Dehn-twist symmetry, so every base partner has a finite stabiliser. The finite part covers every n by residue classes of a few quotients (GL(2,13), PSL(2,8) for T(2,7); GL(2,5), PSL(2,11) for T(2,5)).
- **Closures rerun undirected; V20b closes at bwl 26 and E562 at bwl 32; exact caps beyond C′(1/6)** ([undirected](round-39-undirected.md)).
  - The family test's `frozen_connect` is now undirected (`--symconnect`, validated on 370 + 360 pairs). It connected none of the 3,313 pairs it was given.
  - Undirected reruns at the Round 36–37 bounds:
    - V22 bwl 24 is identical to the directed closure;
    - V20b bwl 25 gains 74 states and E562 bwl 30 gains 38, all ending in D, with none lost;
    - all cross-family cases are separated.
  - V20b closes at bwl 26: 269,358 classes, every end state in D, 1,424 cross-family cases separated, 9 hub cases covered.
  - E562 closes at bwl 32: 95,167 classes, all in D, no open case. 134 spawned states whose start word exceeds the 120-letter spawn cap were not explored.
  - Theorem 2 (proved): Round 38's exact cap max(|s|, |s′|) + E(W) holds under the three-piece condition P3, which is weaker than C′(1/6). A curvature lemma (Lemma G) replaces Greendlinger's lemma. Lemma T4 (Lean, abstract) shows that the suggested C′(1/4)–T(4) route is empty on every closure met.
  - With descent and exact caps, 9.6 % of F₃ bwl 21's component lines are exact inside the closure.
- **Family collapse: K-uniform identities reduce the 93 recurring shapes to 226 questions; shapes 1, 2 and W2_k are separated for every K** ([collapse](round-39-collapse.md)).
  - 241 free-group identities valid for every K (Lean `CollapseIds`, symbolic K) merge the 456 partner templates into 247 components. No observed pair lies inside one component, so no element of Ŝ outside D arises.
  - Permutation models in the forced frame separate 103 of the 169 framed questions for every K ≥ K₀, and 24 shapes (692 cases) completely; 70 of the separations are in Lean.
  - Theorem U (proved): for every k ≥ 3, P(m,±) ≁ P(m+30,±)^{±1} in G_k, by an explicit real curve of SL(2,ℝ) representations and the intermediate value theorem. Lean covers k = 5, 6 (SL(2,83), SL(2,113)).
  - Theorems S1 and S2 (proved by exact computer algebra and interval arithmetic, not in Lean) separate all 259 cases of shapes 1 and 2 for every K ≥ 3.
- **Stable route: no candidate member is free; free members of B³'s class have tw ≤ V** ([stable](round-39-stable.md)).
  - A C++ residual engine (exact Whitehead step by a closed formula, Lemma 1.1) gives residual 0 on 99.2 % of B³'s free classes at cap 5. Every non-free class there has residual ≥ 8.
  - Residual walks from C4, R107, R137, U18a, V22 (also its tw = 2 region) and E562 visit about 1.2 million classes and never reach residual 0. The landscape is flat at the start values (C4 20 … E562 40), while in B³'s class the same walks reach 0 within a second.
  - The standard final test on 426,002 low-twist candidate members: all fail the battery, with certificates.
  - On B³'s components at caps 4–6, free members satisfy tw ≤ V (some cell untwisted), and the bound is sharp for every V ≤ 6. Round 38's thinning is exactly the all-twisted layer: all 19,568 all-twisted classes at cap 6 are non-free. Conjecture 4.1 (open): all cells twisted ⇒ Γ not free.

## Track reports

| Track | Result |
| --- | --- |
| [(K_adj) and (TW∞)](round-39-kadj.md) | **Lean** `Round39.KadjOpen.{not_conj_u_t7, not_conj_u_t5}`, `KadjTwist.{twist_fixes_A, nontrivial_of_mem_A, chi7, chi5}`. **Proved**: Lemma M (metabelian blindness); G_W ≅ F₁₄ ⋊ ℤ (Magnus–Moldavanskii); Proposition T and Theorem TW (no Dehn-twist symmetry of a base partner; modulo cited facts and a finite cover computed twice); Lemma A (a \|t\| bound excludes twists). **Computed**: 3,520 / 3,520 level-set pairs and 139,878 / 140,692 class pairs separated by certificates; 814 pairs open, listed with what was tried. **Open**: (TW∞) case 1 (two transporters differing outside D, finite stabiliser); the \|t\| bound; 814 (K_adj) pairs. |
| [Undirected closures and partner bounds](round-39-undirected.md) | **Lean** `Round39.UndirT4.{t4_fails_iff, t4_of_no_pattern}` (no axioms). **Proved**: Theorem 2 (exact cap under P3), Lemma G, Lemma T4. **Computed**: undirected `frozen_connect`; undirected reruns of V22 bwl 24, V20b bwl 25, E562 bwl 30 (0 states lost, all new end states in D); V20b bwl 26 and E562 bwl 32 close; every FAMOPEN case separated (sepcheck ALL OK), HUBOPEN covered; P3 census; 397 P3 families exact by `--famballs2`; F₃ bwl 21 with descent and exact caps (9.6 % of component lines exact). **Open**: caps for non-P3 classes; P3 caps of L + 16 to L + 38 are out of reach at scale; the 120-letter spawn cap of the E562 closures. |
| [Family collapse and uniform separation](round-39-collapse.md) | **Lean** `Round39.CollapseIds.*` (241 identities, 209 component memberships, `QC_congr`), `CollapseModels.*_sep` (70 separations for every K ≥ K₀), `CollapseW2SL2.{K5,K6}.sep_P30{,_minus}`. **Proved**: Lemma 1 (one relator application decided by rotation pairs); Lemma W; Theorems U, S1, S2 (computer algebra, interval arithmetic). **Computed**: 247 components, 226 questions, 0 observed pairs inside a component; 103 / 169 framed questions and 24 shapes closed by models; 495 SL(2,p) residue lines (superseded). **Open**: 63 framed and 57 unframed questions; Lean ports of U, S1, S2. |
| [Theorem E, B_n, C1](round-39-census.md) | **Lean** `Round39.CensusB10.{b10_mem, b10_of_rel}`, `CensusB5.{ab5_mem, b5_comm_of_rel}`, `CensusUB2.{ub2_mem, u_conj_b2_of_rel}`, `CensusThmE.{trivial_of_rel, E_trivial, E_iff, E562_trivial, orderOf_b}`. **Proved**: index-4 reformulation of the H₄ level question. **Computed**: three straight-line certificates (566, 1,680, 383 nodes); a general certifier `rsproof.py`; Knuth–Bendix (kbmag) on L fails. **Open**: the B_n bridge lemma for all n ≥ 9; C1 in PGL(4); the order of q in H₄. |
| [Stable route: residual searches, final test, twist bound](round-39-stable.md) | **Proved**: Lemma 1.1 (closed-form Whitehead step); validity of residual 0 as a freeness proof. **Computed**: residual calibration on B³ (gap: no residual 1–7); walks from six candidates (about 1.2 million classes, no residual 0); final test on 426,002 tw ≤ 4 members (all fail, certificates); tw ≤ V exact on B³'s components at caps 4–6 (19,397 new non-freeness certificates; freeness samples at (V, tw) = (6,6), (7,7), (8,8)). **Conjectured**: Conjecture 4.1. **Heuristic**: minimum residual of all-twisted classes is V + 6 for V = 2–8. |

## Coordinator checks

- **census.**
  - Own straight-line-program checker (relators rebuilt from their definitions, free reduction): b10 (566 nodes) reduces to b¹⁰, ab5 (1,680) to [a, b⁵], ub2 (383) to the conjugacy word. Negative controls (u⁴ in place of u⁵; target b⁹) fail.
  - `CensusThmE.lean` read: the derivation from E(n) to L is a direct group-theoretic argument (X^{2k+1} and P⁵ central, L's relators in the quotient, Bézout). `relE`, `relW` are Round 34's E(n) relators. Certificate steps use `decide +kernel` (kernel-checked).
  - Fresh `lake env lean` of `CensusB10` (155 s) and `CensusThmE`, `lake build` of all four modules: all main theorems use only propext, Classical.choice and Quot.sound; no sorry, no native_decide.
- **collapse.**
  - Own checker: all 241 identities hold in F₂ for K = 2–15 after z = x^K, t = y; their u, v are the stated templates and W is the shape relator. Two perturbed identities are rejected.
  - `round36_coord_sepcheck.py`: 56 MAT OK (W2, k = 5, 6). The 495 COV residue lines (a format sepcheck does not know) pass an own checker (det, order of A, W at K = r, traces).
  - Theorem U: own sympy check of the curve identity (A − r)X = B⁻²(A − r), the formula for d² and tr AB = tr AB⁻¹; own mpmath roots L_k for k = 3, 4, 5, 6, 7, 9, 12, 20 with ‖W2_k − I‖ ≤ 10⁻³⁷ and large trace differences.
  - Theorems S1, S2: own mpmath constructions for K = 2–12 (S1, both roots) and K = 3–12 (S2) give representations with ‖W − I‖ ≤ 10⁻³⁰ and tr C0 ≠ tr C1 (≥ 3.05), tr C1 ≠ tr C2. The words C0, C1, C2 match the JSON templates up to cyclic conjugacy. f₈, g₈, f₂₄ are divisible by no Φ_m, m < 400.
  - Fresh `lake env lean` of the three Lean files (9 s, 35 s, 386 s): 0 errors, no sorry, standard axioms on every printed theorem.
- **kadj.**
  - `round36_coord_sepcheck.py`: 4 PERM (open pair); 3,152 MAT + 368 PERM (level sets); 127,296 MAT + 12,582 PERM (all classes); ALL OK.
  - Own GAP check of the degree-30 action: it kills W, is transitive, has order 322,560 with O₂ = 2⁴ and quotient A₈; u fixes 2 points, t₇ and t₅ none.
  - Theorem TW: Proposition T read and sound modulo the cited facts. Own GAP recheck of all 10 TWIST lines, with its own generation of K(n, ε) and class membership by element lists: relators, moduli and blocked residues reproduced exactly; the cover leaves no residue unblocked mod 84 (T(2,7)) and mod 120 (T(2,5)) for both signs.
  - Lemma M read (Wang sequence); sound. Lean files recompiled, standard axioms.
- **undirected.**
  - `round36_coord_sepcheck.py`: V22 bwl 24 (49 FTHREE + 4 MAT), V20b bwl 25 (901 lines), V20b bwl 26 (1,430 lines = 1,424 FAMOPEN + 6 HUBOPEN), F₃ bwl 21 (912 FTHREE + 4 MAT); ALL OK.
  - `round39_undirected_open.cpp` rebuilt (source md5 as recorded); V20b bwl 26 rerun: 568,077 nodes, 269,358 classes, 374,790 end states in D, 0 outside, 1,424 FAMOPEN, and signature and class-dump md5 identical to the recorded ones.
  - Own D check (|D| = 12): all 266,544 end-state lines of bwl 26 have reflection in D, and all 172,535 of the undirected bwl 25 run are contained in bwl 26.
  - Lemma G and the use of P3 in Theorem 2 read: the curvature identity Σ_v(6 − 2d) + Σ_D(6 − i − 2e) = 6 re-derived, and the case analysis is sound; the greedy P3 test is optimal because pieces are closed under subwords. `UndirT4.lean` recompiled (no axioms).
- **stable.**
  - `round37_stable_certcheck.py`: 19,397 / 19,397 (cap-6 all-twisted), 2,323 / 2,323 (walk all-twisted), 8,053 / 8,053 (final-test sample) accepted; 300 perturbed lines: 0 accepted. `round38_stable_freecheck.py`: 200 / 200, 50 / 50, 30 / 30 freeness certificates accepted.
  - Own decoding: the free samples have (V, tw) = (6, 6), (7, 7), (8, 8); every all-twisted certificate has tw = number of cells = V + 1.
  - The residual engine rebuilt and run on three start files against Round 38's Python residual: minima agree or differ by 1. The C++ engine works on canonical representatives with a different greedy choice; the residual is a search heuristic, and zeros are certified separately.
- **Not rerun:** the kadj all-class assembly and the GAP-only cases; the undirected V22, V20b bwl 25, E562 and F₃ runs, the P3 census and the `--famballs2` check; the collapse identity mining, model search and the Singular/interval computations behind S1 and S2; the census Reidemeister–Schreier derivations; the stable walks, the final test outside the sample, and the cap-6 enumeration.

## Corrections and clarifications to earlier rounds

- **Rounds 34–38, Theorem E.** The triviality half (E(n) = 1 when 5 ∤ 2n − 1) was conjectural, reduced in Round 35 to "b¹⁰ central in L". It is now a Lean theorem, and so is E562's triviality, which rested on coset enumeration.
- **Round 38 twinf, (K_adj).** The open candidate u = XXXyxxy is separated (degree-30 quotient, Lean). Round 38's SL(2) failure on it is explained by Lemma M; its frozen search may have missed B-moves, and the undirected search to cap 40 finds no conjugacy either.
- **Round 38 uniform, W2_k.** The residual classes m ≡ 1419 (mod 2871) at k = 5 and m ≡ 15 (mod 63) at k = 6 are closed (Lean), and the question P(m) vs P(m+30) is settled for every k ≥ 3 (Theorem U, not in Lean). The residual classes arose because representations with y of odd order cannot split m ≡ −33/2 (Lemma W).
- **Round 38 coverage, lead 1.** The suggested C′(1/4)–T(4) route is empty on every closure met: no class is C′(1/4)–T(4) without already being C′(1/6) (Lemma T4).
- **Round 38 synthesis, directed closures.** V22 (bwl 24), V20b (bwl 25) and E562 (bwl 30) are now rerun undirected; nothing outside D appears. V20a, V20c, U₁₈ᵃ and E(n) for n ≥ 5 have not been rerun undirected. The family test's `frozen_connect` is undirected from this round on.
- **E562 closures since Round 35: spawn cap.** When a state switches frozen relator, the old relator rewritten in the new frame is not explored if it is longer than 120 letters (`--mcap 120`). This happened 17 times at bwl 30 and 134 times at bwl 32 (0 times in the V20b, V22 and F₃ runs). The E562 closures are complete only up to this cap.
- **Round 38 stable, thinning with twist.** The thinning is exactly the all-twisted layer tw = V + 1: at every V ≤ 6 there are free members with tw = V.

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Cross-family cases: every case met so far is separated, now including V20b bwl 26 and the undirected V22, V20b and E562 closures. The recurring shapes collapse to 247 components; shapes 0, 1, 2, W2_k and 22 more are separated for every K (some only by proofs not in Lean).
  - Families: exact for torus classes (Lemma E), for infinite-stabiliser classes (Round 37), and with a proved cap for P3 classes (Theorem 2; the caps are large for classes beyond C′(1/6)).
  - Statement (a) ⟸ (TW∞) + (K_adj): the Dehn-twist case of (TW∞) is excluded for E562 (Theorem TW); (TW∞) case 1, a \|t\| bound and 814 (K_adj) pairs are open.
  - Still open:
    - caps for non-P3 frozen words;
    - undirected reruns of V20a, V20c, U₁₈ᵃ and E(n);
    - 120 collapse questions without a uniform separation;
    - the B_n bridge lemma for all n.
  - No candidate was eliminated, and nothing shows Ŝ(U) finite. New candidates: all E(n) with 5 ∤ 2n − 1 (Theorem E); C1 would be one if its group is trivial.
- **Quotients of AK(3)** (ordinary route). Not worked on; unchanged since Round 35. The H₄ level question has an index-4 reformulation only.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Spines, orbifolds and covers** (stable route).
  - No candidate member is free within the walks (about 1.2 million classes) and the final test (426,002 members); the residual stays at a per-candidate floor.
  - On B³'s class, free members satisfy tw ≤ V exactly at caps 4–6; whether all-twisted members are never free (Conjecture 4.1) is open.

## Leads for Round 40

1. **(TW∞) case 1, a \|t\| bound, and the open (K_adj) pairs.** Treat case 1 (two base partners whose transporters differ outside D, finite stabiliser) with the Proposition T method: reduce to explicit subgroup families of the torus-knot group and cover the parameter by residue classes. Bound \|t\| via peak reduction in the ℤ/P ∗ ℤ/2 normal form. Separate the 814 open (K_adj) pairs with a fast p-layer / hyperplane-layer separator in C, and run the (K_adj) test on the other candidates' base classes.
2. **Exact families and larger bounds.**
   - Make P3 classes exact at scale: a per-class excess from the longest products of 2–4 pieces, and a packed ball enumerator.
   - Handle non-P3 families by bounded annular diagrams.
   - Rerun V20a, V20c and U₁₈ᵃ undirected.
   - Push V20b to bwl 27–28, and E562 to bwl 34 with the spawn cap raised (descent).
3. **Collapse, the remaining 120 questions, and Lean.**
   - Apply the K-free curve method of S1 and S2 to the 120 remaining questions.
   - Port U, S1 and S2 to Lean: `linear_combination` for the ideal memberships, the cyclotomic step, and the IVT from Mathlib.
   - Classify the FAMOPEN pairs of new closures into the 247 components.
4. **The E(n) family uniformly in n.** Theorem E makes every E(n) with 5 ∤ 2n − 1 a candidate.
   - Prove the B_n bridge lemma for all n ≥ 9 (σ_n commutes with the closure moves) and rerun the E(n) closures undirected.
   - Settle C1 by the PGL(4) character-variety computation.
   - Use `rsproof.py` to search H₄ and H₄′ for a visible power of q.
5. **Stable route.** Prove or refute Conjecture 4.1 (all cells twisted ⇒ Γ not free; equivalently, ♮^k cone(RP²) has no special spine with k − 1 vertices), for instance via the branched double cover. Extract the relator cores on which the greedy prover stalls for the candidates, and look for a feature constant along walks. Finish R107's final test.
