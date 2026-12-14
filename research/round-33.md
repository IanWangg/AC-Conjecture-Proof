# Research round 33

2026-12-13. This is the tenth disproof-directed round ([plan](round-33-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round settled five things:
- **Chirality: the "Baumslag–Solitar-like" frozen groups are free-by-cyclic, and new finite quotients refute half of the open family-length-2 candidates.**
  - 28 of the 29 frozen relators of the 63 open candidates give groups F_r ⋊ ℤ (r = 4–28). The last one gives an ascending HNN extension of F₄. So each Lemma-D half is a twisted-conjugacy question in a free group, which is decidable in principle (Bogopolski–Martino–Maslakova–Ventura 2006), though no implementation exists here.
  - Finite quotients Q ≀ C_p built from periodic orbits of the relator's shift register (degree up to 1.5·10⁷) refute 30 of the 63 candidates. 33 stay open (V20b 12, V22 10, F₃ 11). No half was shown to be conjugate.
- **Chirality: Round 32's family-length-3 test could never have seen an E72-type escape. An exact open-end test now covers that shape.**
  - E72's half-bridge ends in a T(2,3) family that is not an Aut-translate of a base family, so a chain between two base-family states cannot reach it at any teleport cap. Round 32's family-length-3 statements therefore never tested reflection imports.
  - The new open-end frozen closure re-finds the escapes of E72, E334 and E59. On the six candidates it finds nothing outside D up to family length 4.
  - For imports of E72's shape at family length 1, every half of V20a and V20c is refuted. 438 halves stay open: V22 107, V20b 156, U₁₈ᵃ 37, F₃ 138.
- **Chirality: E977's escape is a reflection import after all.**
  - Its frame change is −ρ of a T(2,21) relator sitting inside the frozen family of a non-torus hub x⁴yx³y⁻². Two new certificates realise this reflection directly.
  - Round 32's claim that a substitution junction never joins two T(2,·) families is false. The corrected arithmetic (|a+A| = 2) is in Lean, and the missing side is shown not to attach to any candidate's base family.
  - A uniform key test H finds 28 hub states of the candidates with an outside-D partner reflection. Explicit quotients separate all 28.
  - The fake-torus neighbours of V20b and U₁₈ᵃ do not present torus knot groups.
  - E562 survives the whole battery to cap 44 and is a new candidate.
- **Quotients of AK(3): level 4 of the L22_2 tower is closed (Lean).** This is the first closed tower level ≥ 4 for any orbit.
  - Level 3 of L24_53 now reduces to a single group K₃. No homomorphism from K₃ to any PSL(2, K) is non-trivial (Theorem P, proved), and no finite simple group tried is a quotient of it.
  - No obstruction was found.
- **Stable route.**
  - A candidate is stably AC-trivial iff its 3-deformation class contains a special polyhedron with no twisted cell (Proposition 2.1, from Perelman and Matveev).
  - All candidates now have special spines with 8–16 vertices, and no search met an untwisted polyhedron.
  - The last open five-label charts are decided. One gives a new pure-null King solution, which equals (Fib5)² up to sign on every tested polyhedron with H¹(X; ℤ/2) = 0, so it can only separate where Fib5 does.

## Track reports

| Track | Result |
| --- | --- |
| [Twisted conjugacy and cyclic covers](round-33-collins.md) | **Proved + computed**: Lemma 1.1 (Magnus–Moldavanskii fibration) gives F_r ⋊ ℤ for 28 frozen relators (Brown's criterion) and an ascending HNN extension of F₄ for XXXXYYXXXYxxyyxxY. **Proved**: Lemma 1.2 (a half is a twisted-conjugacy question h_t = k h_u φ(k)⁻¹ in F_r); Lemma 3.1 (a periodic orbit of the shift register over Q gives G → Q ≀ C_p, and cycle types of cycle products separate). **Computed**: F/γ₃ never separates (all 115 fibred halves pass); calibration 0 separations on 46 true conjugacies, 6 of 6 negative controls separated. **Computed (two checkers each)**: 32 of 118 halves refuted by 30 compact certificates (Q = S₃, A₄, S₄, A₅; degree 1,209–14,998,192) and 8 explicit ones; 30 of 63 candidates refuted (V20b 13, V22 5, F₃ 12). **Lean** (`Round33.CollinsV20b.half_refuted`): one V20b half, degree-98 representation. Open: 33 candidates; F₃'s x⁴yx⁻²yxy² (12 halves tried, none separated; det(1 − Λ²Φ) = 1) and two rank-9 V22 relators. |
| [E977, hubs and fake-torus relators](round-33-e977.md) | **Computed**: E977's loop visits the hub o10 = x⁴yx³y⁻² three times in one frozen family, which also contains the Lemma-S partner t₂₁ = x¹⁸y⁻¹x⁻³y⁻¹ (T(2,21)); normalisers give N_C⁻¹N_A = h = −N_A⁻¹ρ_{t₂₁}N_A. Two new certificates (285 and 289 moves, matrix −h, via T(2,21) and T(2,23) relators). **Lean** (`Round33.E977.corS_key`, `corS_values`, `corS_sum_odd`, `v20b_instance`): Corollary S′, t′ is T(2,·) iff \|a+A\| = 2, then t′ is T(2,3) or T(2,5); V20b's Round 30 hub is an instance. **Proved**: the t′ side has key length 2 and attaches to no base family of U₁₈ᵃ, V20b, V20c, V22, F₃, E562. **Computed**: key test H fires on E977 at canonical length 26–27 (plain search: cap 36); on the closed components of the six candidates 28 outside-D hub triples, all separated by explicit quotients (PSL(2,11), PSL(2,25), A₇, A₅). **Proved**: the four fake-torus neighbours are not torus knot groups (\|Hom(G, SL(2,p))\| = 1,320 vs 14,520 for T(2,11); 1,680 vs 5,712 for T(3,7)). **Computed**: E562 to cap 44 (1.96M orbits), no escape, all reflections in its order-12 group. E334 escape 2: monodromy between two visits of the hub x²yx²y⁻², not a product of available reflections (open). |
| [Validated bridge tests](round-33-bridge4.md) | **Computed**: E72's half-bridge ends at (t₁₉, o14), canonical length ≤ 23, and o14 is not a partner class of the cap-23 teleports, so the end state lies in no base family; seed-to-seed tests cannot find E72 at any cap. **Proved + computed**: open-end frozen closure (hidden reflection R_U(t) of every T(2,·) relator met, via Lean `hidden_mem_stab`, plus frame coincidences); controls E72 (family length 1, 2, 3), E334 (h₁ at family length 2), E59, E120. **Computed**: six candidates, family length ≤ 4, frozen words ≤ 28, partner WL ≤ 20–21 (F₃ 16): no escape, no outside-D coincidence; 36 end states re-checked in GAP. Exact traces leave Round 32's V22 filter output unchanged (5910). **Computed + proved per half**: FL1-open test (end words ≤ 30, any frozen-run length): V20a, V20c all 15 halves refuted; open V22 107/862, V20b 156/2206, U₁₈ᵃ 37/980, F₃ 138/1655 (4846 permutation and 434 SL(2,p) certificates). **Proved**: metabelian and nilpotent quotients cannot separate these halves (G^ab ≅ ℤ, Δ(1) = ±1). |
| [Tower levels](round-33-levels.md) | **Lean** (`Round33.LevelsR33.level4_L222`, `level4_L222_Q`): level 4 of L22_2; witness W = yXXXYYxxyyxYXYXXyyxxYx, c = x⁻¹, v = XXYXyy (104 side-B moves), M₄ = ⟨y⟩ by a 332-atom derivation; hand proof through the RS relation a₂⁻¹a₀²a₂ = a₀²a₁ and a local D₁₆. **Proved**: M₃(A) ≅ M₃(B) ≅ ⟨t,a \| a³, t²a⁻¹t⁻²(a⁻¹tat⁻¹)³⟩, so level 3 of L24_53 via A or B holds iff K₃ = ⟨a_i \| a_i³, a_{i+2} = (a_i⁻¹a_{i+1})³⟩ = 1; Theorem P (every K₃ → PSL(2,K) is trivial, any field, via a trace map and the resultants 17, 27, 323, −27); Lemma Q (finite quotients of K₃ ⇔ periodic orbits of (α,β) ↦ (β,(α⁻¹β)³) in a finite simple group). **Computed**: no periodic orbit in 20 simple groups up to A₁₃ and O₈⁺(2); no quotient with t of order ≤ 4; Felsch enumerator (up to 100× fewer cosets than HLT), G overflows at 2·10⁷; screens of 6,570 side-B pairs: at m = 4 only L22_2 pairs are cyclic. **External/proved**: BLM, Guyot, Lustig and Barmak invariants cannot separate AK(3) from (x,y). |
| [Matveev descent and state sums](round-33-stable.md) | **Computed**: C++ move engine, about 100× faster, identical neighbour sets to Round 32 on 32 polyhedra. **Proved (from Perelman, Matveev, Wright)**: Proposition 2.1, an untwisted contractible special polyhedron is a spine of B³; a candidate is stably AC-trivial iff its class contains an untwisted special polyhedron. **Computed bounds**: C4 cap 11 exhaustive (1,801,776 classes), R107 cap 12 exhaustive and ≥ 6.70M classes at cap 13, V20c cap 13 exhaustive, R137 ≥ 4.82M at cap 12: no smaller spine, tw ≥ 2. **Computed**: reduced spines R137 9, U₁₈ᵃ 10, V20c 10, V22 13, V20a 13, V20b 14, F₈ 16 vertices; Metropolis walks (3.9M moves) never below tw = 2. **Computed (one CAS)**: the (1,6,5,5,5) ring at p = 7 and the cubic ring at p = 37 have no strict-unit King solution; (Fib⊠Fib)^{ℤ/2} at p = 5 has 64 F₂₅-points at t = (−,+,−,+), pure-null and ungraded; it gives the B³ value on all eight candidate spines and F₄, and equals (−1)^χ Z_Fib5² on all 5,143 test polyhedra with H¹(X;ℤ/2) = 0 (conjectured in general); no characteristic-0 lift (exact over ℚ for the integral character). (L₅) open. |

## Coordinator checks

- **collins.**
  - All 30 compact certificates pass both the Python/numpy checker and the GAP checker. The 6 control certificates pass the Python checker, and the 8 explicit ones pass the Round 31 checker and the GAP checker.
  - A coordinator matcher (keys up to cyclic order and inversion of W, u, t) reproduces V20b 13/12, V22 5/10, F₃ 12/11 (refuted/open); all 32 certificate keys are used.
  - Brown's criterion recomputed: 28 relators have a unique height maximum and minimum, and XXXXYYXXXYxxyyxxY has its maximum twice.
  - `CollinsV20b.lean` compiles (59 s, standard axioms); its words are those of line 17, half 2.
- **e977.**
  - Both reflection certificates pass the AC verifier and the chirality replay (matrix [[13,24],[−7,−13]]).
  - Normaliser arithmetic recomputed: N_C⁻¹N_A = h, N_A⁻¹[[1,15],[0,−1]]N_A = −h, and the same for the o9 run.
  - An independent script re-checks the separations by PSL(2,25) (V22), PSL(2,11) (V20b) and A₅ (F₃), plus four A₇ cases: the relator holds, and neither v nor v⁻¹ lies in the class of u.
  - |Hom(G, SL(2,p))| recomputed by brute force: 14,520 vs 1,320, 1,320 at p = 11; 5,712 vs 1,680, 1,680 at p = 7; the control o9 agrees with T(2,5) at p = 5. The four words are those of Round 32's fake-adjacency list.
  - `E977CorS.lean` compiles with standard axioms; its statements are the arithmetic of Corollary S′.
- **bridge4.**
  - The Round 31/32 checkers and the coordinator's unified checker accept all 4846 permutation and 434 SL(2,p) certificates.
  - Recount of open FL1-open halves: V22 107/862, V20b 156/2206, U₁₈ᵃ 37/980, F₃ 138/1655, V20a 0/6, V20c 0/9.
  - The E72 control's frozen path was re-checked move by move.
- **levels.**
  - The side-B certificate passes the AC verifier. Its start is the signed swap image (x ↦ y, y ↦ x⁻¹) of AK(3), and its end is (Wc, v).
  - GAP: W is conjugate to R, and [M₄ : ⟨y⟩] = 1 (M₄ ≅ ℤ).
  - `LevelsL222m4Cert.lean` and `LevelsR33.lean` recompiled from scratch, with standard axioms; R is the L22_2 word of Round 31's level-3 file.
  - The four resultants of Theorem P recomputed with sympy.
- **stable.**
  - The move paths of R137, U₁₈ᵃ and V20c were re-verified in both directions by the Python code of Rounds 25–32. Round 31's certifier certifies the R137 end; the U₁₈ᵃ and V20c ends rest on their paths, as reported.
  - All seven reduced spines have integer cellular determinant ±1.
  - The new point was re-checked on two points: 46,875 template equations and 20,000 T equations, B = 0, B³ values on C4 and R107's 10-vertex spine.
- **Not rerun:**
  - the long cyclic-cover searches and the heuristic positive search;
  - E562's cap-44 closure and the candidate hub tests;
  - the open-end closures of the six candidates;
  - the Felsch screens and the periodic-orbit searches;
  - the exhaustive move components and the Metropolis walks;
  - the Singular chart computations and the 5,288-polyhedron comparison.

## Corrections to Round 32

- **Corollary S.** Round 32 stated that the substitution junction of Lemma S "never joins two T(2,·) families". That is false: when |a+A| = 2 the second relator t′ = x^{a+A}y^{−(e+1)} is of type T(2,3) or T(2,5), and V20b's Round 30 hub is an instance. Round 32's Lean lemmas (`subst_identity`, `unimodular_even`) are unaffected. The conclusion that this junction does not attach to the candidates' base families still holds once the t′ side is tested ([e977 §0 row 3](round-33-e977.md)).
- **E977.** Round 32 described E977's escape as the monodromy of a cycle through non-torus states, unlike a reflection import. Round 33 shows the frame change is −ρ of a T(2,21) relator inside the frozen family of the hub x⁴yx³y⁻². The certificate goes around that state without visiting it. So E977 is a reflection import through a hub family, the same mechanism as E334's first escape.
- **Family length 3.** Round 32's "no family-length-3 candidate" statements for U₁₈ᵃ and V20a concern chains between two base-family states only. They do not test E72-type imports ([bridge4 §1](round-33-bridge4.md)).

## What is now ruled out, and what is left

- **Chirality** (ordinary route).
  - Family length 1 between base families: refuted inside the caps for every candidate (Rounds 30–32).
  - Family length 2 between base families: refuted at the stated bounds for U₁₈ᵃ, V20a and V20c. 33 candidates are open: V20b 12, V22 10, F₃ 11. V20b at partner length 21 (93,704 candidates) has not been processed.
  - Reflection imports of E72's shape at family length 1, with end words of length ≤ 30: none for V20a and V20c. 438 halves are open (V22 107, V20b 156, U₁₈ᵃ 37, F₃ 138).
  - Open-end closure to family length 4: nothing outside D for any of the six candidates.
  - Hub-family imports (E977's mechanism, Lemma-S partners): none at the hub states of the candidates' closed components. The fake-torus neighbours carry no torus relator.
  - Every remaining open question is a conjugacy question in a free-by-cyclic (or ascending HNN) one-relator group. These are decidable in principle (BMMV), and none has yet been answered *yes*.
  - E562 is a new order-12 candidate with no escape to cap 44.
- **Quotients of AK(3)** (ordinary route).
  - Levels 2–3 are closed for every listed orbit except level 3 of L24_53, and level 4 is closed for L22_2 (Lean).
  - Level 3 of L24_53 via its best witnesses is equivalent to K₃ = 1. K₃ has no PSL(2) image over any field, and no finite simple quotient among the groups tried.
  - The known invariants of AC classes of generating pairs cannot give an obstruction.
- **Hopf-algebraic invariants** (stable route). Unchanged since Round 29.
- **Local state sums and spines** (stable route).
  - The stable question for each candidate is now: does its 3-deformation class contain an untwisted special polyhedron? A 3-deformation invariant forcing tw ≥ 1 would disprove stable AC.
  - Every known pure-null solution takes the B³ value on all candidates. The new p = 5 solution is (conjecturally) Fib5 squared on contractible polyhedra.

## Leads for Round 34

1. **Decide the remaining conjugacy questions.** These are the 33 open family-length-2 candidates and the 438 FL1-open halves; both lists sit on the same free-by-cyclic frozen relators, e.g. x⁴yx⁻²yxy².
   - First run the cyclic-cover filter (Lemma 3.1) on the 438 halves and put it into the C++ engine. Structured covers (Φ-invariant subspaces of the Alexander module mod q) reach high rank.
   - Then implement twisted conjugacy for free-group automorphisms (BMMV / fixed subgroups) for the survivors. A *yes* eliminates a candidate.
2. **Make the open-end closure the main chirality test.**
   - Add a hub-family teleport (seed Lemma-S partner states with frames) and the FL2-open shape with the new filters, and go to depth ≥ 5.
   - Decide E334's escape-2 mechanism (two visits of the hub x²yx²y⁻²).
   - Process V20b at partner length 21.
3. **Tower levels.**
   - Search all towers for the D_{8k} mechanism found at L22_2 (RS word a_{i+2}⁻¹a_i^k a_{i+2}a_{i+1}⁻¹a_i^{−k}), and run side-B searches on the hits.
   - Decide K₃ (SL(3) trace coordinates, Ree groups, an HNN argument).
   - Run Felsch at larger caps on L24_53's side-B cokernels and at m = 4, 6, 8.
4. **Stable route.**
   - Look for a 3-deformation invariant bounding the number of twisted cells from below. tw ≥ 1 on C4's class would disprove stable AC; the B³ component already shows tw takes every value 0–5 there, so the invariant must see the class.
   - Prove Z_new = c^χ Z_Fib5² when H¹(X;ℤ/2) = 0 (an equivariantisation theorem for King solutions).
   - Extend the census beyond rank 5 and beyond Morita classes.
   - Continue the exhaustive (V, tw) components on the 9–10-vertex spines.
5. **E562.** Give it the full candidate treatment: a certified special spine, state sums, and the bridge tests above.

*(Corrections, Round 34: key test H does not by itself lower the cap at which E977's escape is found; the open-end continuation of the cap-34 closure does ([round-34-openend §2.2](round-34-openend.md)). The conjectured normalisation Z_new = c^χ Z_Fib5² on H¹(X;ℤ/2) = 0 is right exactly when χ = 1; in general Z_new = ½·2^{−χ}·Σ_a Z_Fib5(X̃_a) ([round-34-stable Theorem 2.1](round-34-stable.md)).)*
