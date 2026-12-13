# Round 26 — routes: literature sweep (to 2026-12-13) and audit of disproof routes. No disproof. The 4-dimensional route reduces to cocommutative Hopf algebras in symmetric categories, and every finite group scheme or unimodular finite supergroup scheme is blind on balanced presentations of the trivial group (proved). U₁₈ᵇ is AC-trivial (new certificate). U₁₇, U₁₈ᵃ, C4 and R325 are on no public list

2026-12-13. Track `routes` (Round 26, researcher 5 of 5).

**Labels.**
- **proved**: proof given here.
- **computed**: exact computation; the reproduction command is in §7.
- **external**: published or posted by others; citation with URL and the exact item.
- **external, checked here**: re-verified here.
- **conjectured**, **heuristic**, **open**.

Nothing in this report disproves the ordinary or the stable AC conjecture. Nothing here proves that any presentation is not AC-trivial.

*Terminology.* Bobtcheva, Quinn and Bobtcheva–Messia say "2-equivalence" or "2-deformation" of 2-complexes for what HAMS and this repository call 3-deformation (Q\*\*-equivalence). For 4-dimensional handlebodies, "2-deformation" means handle slides plus creation and cancellation of 0/1- and 1/2-handle pairs.

## Summary

1. **No disproof, and no new claim in the literature.** No item found in the 2024–2026 literature claims to settle AK(3), or any presentation of length ≤ 14, in either direction (§2). The SAIR Andrews–Curtis challenge is unchanged at 2026-12-13T03:25Z:
   - AK(3), AK(4), P1 and P2 are unsolved in both tracks, with 0 teams;
   - no proof-track submission was made after 2026-12-01 (computed).
2. **Public certificates (external, checked here).** All eight public Carreras certificates replay in the coordinator verifier after an independent format conversion: four length-14 equivalences, and four trivializations of the length-17 presentations u066 and u102, which were already known trivial.
   - *New observation (computed):* in his Theorems 1–2, the two presentations have identical canonical forms under signed letter permutations. These theorems are therefore chirality statements, contained in Round 24's Ŝ(P1) = Ŝ(P2) = GL₂(ℤ), and they say nothing new about AC-triviality.
   - Only Theorems 3–4, MS(3, y^{±1}x²y^{±1}) ~AC AK(3), join genuinely different presentations.
3. **The 4-dimensional route (§3).**
   - **Props 3.1–3.3** (proved, standard). 2-deformation of thickenings implies 3-deformation of spines. All thickenings of all complexes in one 3-deformation class are related by 2-deformations, crossing changes and framing changes. Hence a 2-equivalence invariant bears on AC only if it is crossing- and framing-change invariant.
   - **Prop 3.4** (proved from Mazur). Separating one thickening of a complex from B⁴ says nothing about the complex: contractible Mazur manifolds have spines that 3-deform to a point, but they are not 2-equivalent to B⁴.
   - **Prop 3.5.** By Bobtcheva's theorems (arXiv:2309.04830v3: 2CW ≅ 2Alg, and the spine functor is the quotient by τ = id; external), a functorial invariant of 2-handlebodies is a spine invariant iff it kills the ribbon morphism τ. It then comes from a unimodular cocommutative Hopf algebra A in a symmetric category, and its value on a closed presentation is λ^{⊗n}∘W_P∘Λ^{⊗n}.
   - **Theorem 3.6** (proved; new). For every finite group scheme G over any field (any characteristic, any height), this closed value is 1 on every balanced presentation of the trivial group. The same holds for every finite supergroup scheme (characteristic ≠ 2) whose group algebra is unimodular in sVect. This extends Round 24's computations for group algebras and supergroups to all non-semisimple, characteristic-p and infinitesimal cases.
   - **Corollary 3.7.** The same blindness holds in every symmetric tensor category with a fibre functor to Vect or sVect. By Deligne and Coulembier–Etingof–Ostrik this includes:
     - all moderate-growth categories in characteristic 0;
     - all Frobenius-exact moderate-growth categories in characteristics 2 and 3.
   - **What is not covered:** Ver_p (p ≥ 5), Ver_{p^n}, non-moderate-growth categories, Hopf algebras over non-reduced rings, and non-linear targets (Conjecture 3.9, Remark 3.10).
   - **Prop 3.8** (proved from external). If AK(n) is not stably AC-trivial, then Gompf's conjecture holds and 2-equivalence ≠ diffeomorphism. The converse is not implied.
   - **Verdict.** The 4D route is an exact reformulation of the stable problem, not a disproof route.
4. **Candidate table (§4).**
   - U₁₈ᵇ = (xxxyy, xyyyyyyxYYYYY) is AC-trivial: new 28-move certificate, coordinator verifier `ok` (computed). It is also in the public AC-19 list (line 60441).
   - None of U₁₇, U₁₈ᵃ, U₁₈ᶜ, C4, C3, R325 (and its mirror), R48, R107, R137, or either decisive presentation, occurs in any public list searched: the SAIR pool (10,115), AC-19 (140,535), AC-19-extended (156,762), AC-1M (1,136,154) and the 1190 Miller–Schupp benchmark. The search is exact, modulo rotation, relator inversion and order, and the 8 signed letter permutations.
   - The Aut-quotient AC components of U₁₇ and U₁₈ᵃ (cap 28) and of C4 and R325 (cap 24) do not meet AC-19. The AK(2) positive control (cap 20) meets 139,241 of the 140,535 AC-19 entries.
   - The SAIR unsolved entries of length ≤ 14 are 11 pool entries. They fall into at most three AC classes, [AK(3)], [P1] and [P2]; whether these classes coincide is open.
5. **Top leads (§6):**
   - prove Conjecture 3.9; this would close every linear symmetric Hopf target, and with it the functorial 4D route;
   - test non-liftable finite group schemes over Artinian rings, the only linear escape that Theorem 3.6 leaves;
   - run deeper intersections of the AC-trivial component with the components of U₁₇, U₁₈ᵃ, C4 and R325.

## 1. Files created

| File | Content |
|---|---|
| `research/round-26-routes.md` | this report |
| `experiments/round26_routes_public_lists.py` | self-contained exact canonical-form search for 19 candidates in the SAIR pool and snapshots, AC-19, AC-19-extended, AC-1M and 1190MS |
| `experiments/round26_routes_carreras_convert.py` | converts Carreras certificates to the coordinator format, checks his recorded endpoint and appends normalizing moves |
| `experiments/round26_routes_carreras_trivial.py` | converts Carreras's trivialization certificates (target "basis") |
| `experiments/round26_routes_greedy.py` | small best-first AC search that emits coordinator certificates |
| `experiments/round26_routes_groupscheme_check.py` | exact check of Theorem 3.6 on the Frobenius kernels B_(e) of the Borel group |
| `results/round26_routes_groupscheme_check.txt` | its output for (p,e) = (2,1), (3,1), (2,2), (5,1) |
| `experiments/round26_routes_ac19_lookup.py` | intersection of a closed Aut-quotient component (Round 25 engine) with AC-19 |
| `certificates/round26_routes_u18b_trivial.json` | U₁₈ᵇ → basis: 28 moves, peak total length 23 |
| `certificates/round26_routes_carreras_{ms3_yx2y_to_ak3, ms3_Yx2Y_to_ak3, ms2_yx2yX2_to_P2, P1_to_ms2_yx2YX2}.json` | converted Carreras equivalence certificates (75/17/87/40 moves; peaks 22/23/33/27) |
| `certificates/round26_routes_carreras_{u066, u102, twohump_u066, twohump_u102}_trivial.json` | converted Carreras trivialization certificates (167/178/114/97 moves) |
| `results/round26_routes_public_lists.json` | list-search output: hashes, counts, hits, length histograms, SAIR statuses |
| `results/round26_routes_ac19_lookup.json` | component lookups (U₁₇, U₁₈ᵃ, R325, C4, AK(2) control) |
| `results/round26_routes_sair_snapshot_{ac,stable_ac}.json.gz` | SAIR status snapshots 2026-12-13T03:25Z (challenge id, status, best length and team count only) |
| `results/round26_routes_sair_proof_track_reduced.json` | proof-track metadata: 62 submission ids and timestamps, contact fields removed |

## 2. Literature sweep

### 2.1 Method (computed / external)

- **arXiv API queries** on 2026-12-13 (https://export.arxiv.org/api/query):
  - "Andrews-Curtis" (48 results);
  - targeted queries: "balanced presentation", "trivial group", "3-deformation", "simple homotopy", "2-complex", "fake surface", "Zeeman", "Whitehead asphericity", "2-handlebodies", "Akbulut-Kirby", "homotopy 4-sphere";
  - author queries: Bobtcheva, Beliakova, De Renzi, Kerler, Dynnikov, Miller–Schupp, Kawauchi.

  I read the abstract of every hit dated 2024–2026, and the full text of the items marked "read". Every item was grepped against both repositories (`/home/user/ac-conjecture-proof`, `/home/user/ac-lineage-hopeful`); the items in §2.3 are cited in neither.
- **Web searches** for 2025–2026 claims about AK(3), AC counterexamples, the SAIR challenge and ML lists found no claim beyond those listed.
- **Public repositories** cloned read-only (`git clone --depth 1`):
  - github.com/Math-AI-Caltech/ACSolverX, commit 6a12515 (2026-06-23);
  - github.com/SAIRcompetition/Andrews-Curtis, commit a0fd6e6 (2026-09-11);
  - github.com/joe-carr-data/ac-certificates, commit d347fc4 (2026-07-22; no later commits).
- **SAIR live endpoints**: https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac (and `problem=stable_ac`), and https://api.sair.foundation/api/acc/proof/submissions.

### 2.2 Items named in the brief: status on 2026-12-13

| Item | Exact claim | Status | Relevance to a disproof | Checked here |
|---|---|---|---|---|
| Fagan–McCammond, *Fake surfaces for some potential Andrews–Curtis counterexamples*, arXiv:2611.31420 | A (2n+1)-vertex closed fake surface for AK(n), with cyclically symmetric 1-skeleton. "Our 7-vertex fake surface for AK₃ is the simplest fake surface whose Andrews–Curtis status is unknown" (abstract) | v1 only (2026-11-23); unpublished | Supplies a canonical small spine of AK(3); no invariant, no obstruction | abstract and text read; already in R24 |
| Fagan–Qiu–Wang, *Stable Andrews–Curtis conjecture via fake surfaces and Zeeman conjecture*, arXiv:2412.12293 | Every contractible fake surface of complexity < 6 3-deforms to a point (an induction scheme aimed at the affirmative) | v2 (2026-01-08) | Affirmative direction; gives a lower bound on the size of a fake-surface counterexample | abstract; already in R24 |
| Fagan–Qiu–Wang, *Classification of cellular fake surfaces*, arXiv:2406.09439 | Classification of acyclic cellular fake surfaces up to complexity 4 (and of complexity 5 without small disks) | v3 (2026-01-08) | as above | abstract |
| Dynnikov, *On Zeeman's collapsibility conjecture for non-standard polyhedra*, arXiv:2608.23331 | "if Zeeman's collapsibility conjecture holds for standard polyhedra, then it holds in general" (abstract) | v1 only (2026-08-24) | Zeeman implies AC, so a counterexample to (stable) AC would be a counterexample to Zeeman's conjecture for standard polyhedra. No new obstruction | abstract; **new** (not in R24) |
| Shehper et al., *What makes math problems hard for RL*, arXiv:2408.15332 | v2 withdraws the stable AK(3) claim. In the NeurIPS 2025 version (DOI 10.52202/085713-5348) the string "stabl" does not occur; that version says MS(2, yx²yx⁻²) is unsolved and AK(n) ~AC MS(n, y⁻¹x⁻¹yxy) | arXiv v2 (2025-02-11) is the last version; NeurIPS 2025 published | P1, P2 ~AC AK(3) are still claimed without a ledger | NeurIPS PDF grepped here |
| Lisitsa (arXiv:2501.18601v1; J. Comput. Algebra 16 (2025) 100041) | Ordinary P → AK(3) sequences; the stable claim is withdrawn in the journal version | unchanged since R24 | none | replayed in R24 |
| Bridson (arXiv:1504.04187); Lishak (J. Topol. Anal. 9 (2017)) | AC-trivial presentations that need huge numbers of moves | unchanged | explains why search failures are not evidence | — |
| Panteleev–Ushakov, Groups Complex. Cryptol. 11 (2019) 43–60, arXiv:1609.00325 | Conjugacy-search methods; AC-trivializations of some MS presentations | unchanged | none | — |
| SAIR Andrews–Curtis challenge | Pool of 10,115 presentations; AC and stable tracks | Snapshot 2026-12-13T03:25Z: 7,443 solved and 2,672 unsolved in each track, with identical solved sets. Unsolved, 0 teams, in both tracks: AK(3) (ac-00399, 06279, 06945), AK(4) (00472), P1 (00413, 02089, 04376, 05932), P2 (03467, 08126). Proof track: 62 submissions, first 2026-09-12, last 2026-12-01; only public metadata (no titles, problems or statuses) is exposed | none so far | computed (§4.1) |
| Two-Hump (Fagan et al., arXiv:2606.21611, ICML 2026) | AC-19: presentations of length ≤ 19 from an enumeration of 213,946 balanced presentations of the trivial group, kept if GS-Sub solved them (the file has 140,535 lines). AC-1M: automorphic images | unchanged | public AC-trivial list, used in §4 | computed |
| Carreras, arXiv:2607.23611, with the ac-certificates repository | Theorems 1–4 (see R24 literature, row 2) | no new commits after 2026-07-22 | length-14 block structure | **all four replayed** (§4.2) |
| King's and Quinn's invariants | No 2024–2026 work found that extends either to a 3-deformation invariant finer than simple homotopy | — | — | arXiv search |
| Miller–Schupp and Gordon families | No new claims; the MS classes are tabulated in Two-Hump (550 unsolved presentations in 261 classes) | — | — | — |

### 2.3 New items (2024–2026, cited in neither repository)

| Item | Claim (from abstract or text) | Status | Relevance | Checked? |
|---|---|---|---|---|
| I. Bobtcheva, *Algebraic presentation of the bordism category of 2-dimensional CW-complexes*, arXiv:2309.04830 **v3 (2026-09-11)**, read | **Thm A**: 2CW (the bordism category of 2-complexes up to 2-equivalence) ≅ 2Alg, the free symmetric monoidal category on a unimodular cocommutative Hopf algebra. **Thm B / Thm 5.5**: a braided monoidal quotient q: 4Alg → 2Alg with r∘Φ = Ψ∘q, inducing 4Alg/⟨τ = id_H⟩ ≅ 2Alg (p. 2 and §5) | arXiv | **Central for §3**: the stable AC problem *is* a word problem in 2Alg | used in §3 |
| Beliakova–Bobtcheva–De Renzi–Piergallini, *Algebraic presentation of 4-dimensional 2-handlebodies and 3-dimensional cobordisms*, arXiv:2312.15986 v2, read | 4HB ≅ 4Alg (the free braided category on a BP Hopf algebra). P. 4: the τ = id quotient "is designed to study the Andrews–Curtis conjecture … new cocommutative BP Hopf algebras with symmetric braiding and trivial ribbon element need to be constructed" | arXiv | §3: names exactly the class closed by Thm 3.6 | — |
| Faes–Manko, *Non-factorizable ribbon Hopf algebras*, arXiv:2503.19532 v2, read | Prop 5.6: factorizable ⇒ boundary and signature only. Prop 5.7: cosemisimple ⇒ diffeomorphism invariant. Prop 5.8: triangular ⇒ "degenerates to its spine", a consequence of [Bob23]. Thm 5.9: for strongly non-factorizable Nenciu algebras, J_H(W) = J_{H(0)}(W) if k₁ = k₂, and 0 otherwise. Remark 5.10(3): the triangular cases are "incarnations" of supergroups [AEG02] | arXiv | §3: on balanced diagrams the non-symmetric examples collapse to the triangular (supergroup) case | — |
| Beliakova–De Renzi–Faes, *Quantum invariants of ribbon surfaces in 4-dimensional 2-handlebodies*, arXiv:2512.15395 v1, introduction read | Gompf predicted 2-handlebodies ≅ D⁴ that are not 2-deformable to the empty diagram [Go91]; "disproving [AC] would prove that 2-equivalence is different from diffeomorphism" | arXiv | §3, Prop 3.8 | — |
| Décoppet–Haïoun, arXiv:2512.14849 | Invariants of 4-dimensional 2-handlebodies from the Temperley–Lieb category in characteristic p at a 4th root of unity, height 2; they vanish on CP², CP²-bar and S²×S² | arXiv | 4D thickening invariants, non-symmetric; not spine invariants | — |
| De Renzi, arXiv:2609.31449 | Relation between the Kerler–Lyubashenko TQFT J_E and its renormalized version V_E | arXiv | 3-dimensional, i.e. boundary invariants (§3.4) | — |
| Goertz, arXiv:2511.19352; Andreev, arXiv:2607.09601 | Surface skein TQFTs extended to 2-handlebodies; homological (2+1)-TQFTs | arXiv | 3-dimensional or boundary-type | — |
| Freedman–Krushkal–Lidman, *Spineless 5-manifolds and the deformation conjecture*, arXiv:2401.03498 v3 = MRL 31 (2024), read | Thm 1: a PL 5-manifold ≃ ∨₁₁S² with no 2-spine. Prop 1.3: if the deformation conjecture (generalized AC) holds, then simple-homotopy-equivalent 5-manifolds with 2-spines are PL isomorphic, so their boundaries are diffeomorphic. Question (p. 3): are there exotic pairs N_i = ∂M_i with M_i simple-homotopy-equivalent 5-dimensional 2-handlebodies? A positive answer would disprove the deformation conjecture | published | An explicit 5-dimensional disproof route for the *generalized* conjecture. It cannot see AC itself: the 5-dimensional thickening of a contractible 2-complex is B⁵ | — |
| Metzler, arXiv:2102.03212 v3 | The relative generalized AC conjecture fails ("if subcomplexes are required to be kept fix … this is not possible") | arXiv (2021; not in R24) | relative version only; no bearing on absolute AC | — |
| Buchinskiy, arXiv:2612.04029 (2026-12-02) | For partially commutative groups G_Γ, studies the epimorphism FAC_k(G_Γ) → AC_k(G_Γ) | arXiv | AC groups of other groups; no information about AC classes (orbits) | — |
| Kharlampovich–Vdovina, arXiv:2606.00335 v3 and 2608.22599 | Equations in products of free groups; Olshanskii epimorphisms π₁(S_{n+1}) → F_{n+1}×F_{n+1} | arXiv | no AC candidate | — |
| Ivanov, arXiv:2612.00660 (2026-12-01) | A six-cell CW complex X with the homology of S¹ that satisfies D(2) and is not homotopy equivalent to a 2-complex; attaching one 2-cell gives a contractible complex | arXiv | Wall's D(2) problem, not AC: X ∪ e² is 3-dimensional | — |
| Ivanov, arXiv:2612.00596; Bartholdi–Mikhailov, arXiv:2610.10074; Mikhailov, arXiv:2608.20270; Pasku, arXiv:2107.12293 v3 (2026-11-28); Kawauchi, arXiv:2212.02617 and 2303.04368 | Whitehead asphericity. Ivanov settles the G(2,3,7) case for subcomplexes whose π₁ is a 3-manifold group. Bartholdi–Mikhailov and Mikhailov study finite chains of 2-complexes. Pasku and Kawauchi claim full positive answers; Kawauchi's first paper uses the smooth unknotting and 4D Poincaré conjectures as inputs | arXiv; I found no source that accepts the Pasku or Kawauchi claims | asphericity, not AC | — |
| Mcdermott, arXiv:2608.18929 | u-substitutions: trivial-group presentations substituted into ℤ-presentations | arXiv | same mechanism as R24's substitution pairs, which are blind | — |
| Harlander–Rosebrock, arXiv:2511.15212; Hillman, arXiv:2611.21875 | Local indicability under diagrammatic reducibility; Betti-number bounds for virtually solvable groups with balanced presentations | arXiv | none | — |
| Romary–Zupan, arXiv:2304.03196, read | P. 1: the AK(n) presentations come "from a collection H_n of handle decompositions of the 4-sphere, each with two 1-handles and two 2-handles [AK85, Gom91]". Thm 1.2: P(3,2;4/d) is AC-trivial for all d. Question 5.1 (handle-slide triviality of the corresponding R-links) is open | arXiv | a concrete case where AC-triviality of the spine does not settle the 4D handle question (Prop 3.8(b)) | — |
| Cha–Kim, arXiv:2411.10051; Oliveira-Smith, arXiv:2603.23717; Cavallo, arXiv:2605.15095 | Calegari's homotopy 4-spheres and a Dunfield–Gong homotopy 4-sphere are standard; Akbulut–Kirby Mazur manifolds with boundary Σ(2,3,13), Σ(2,5,7) or Σ(3,4,5) | arXiv | 4D background; Cavallo supplies the explicit Mazur boundaries used in Prop 3.4 | — |
| SAGE (Zeng et al., arXiv:2609.30192, NeurIPS 2026) | An LLM long-horizon reasoning method; reports an "8-fold improvement on the Andrews–Curtis problem" | arXiv | no mathematical claim; no new trivialization or list | — |

**Conclusion of §2.** No 2024–2026 source contains an AC-trivialization, ordinary or stable, of any of AK(3), AK(n) for n ≥ 3, P1, P2, C4, U₁₇, U₁₈ᵃ or R325. No source contains an invariant that could separate any of them from the standard presentation. The only new primary mathematics bearing on disproof routes is Bobtcheva's Theorems A and B, analysed in §3.

## 3. The 4-dimensional route: what thickening invariants can and cannot say

**Conventions.**
- A (4-dimensional) *2-handlebody* W has one 0-handle, some 1-handles and some 2-handles. A Kirby diagram consists of dotted unknots and a framed link L in their complement.
- The *spine* K(W) is the 2-complex of cores. Its presentation P(W) has one generator per 1-handle and, for each 2-handle, the word read off its attaching circle. Given orientations and base points, this word is well defined up to conjugation (cyclic permutation) and inversion.
- A *thickening* of a 2-complex K with one 0-cell is any W with K(W) = K.
- *2-equivalence* of 2-handlebodies is generated by isotopy, handle slides (1 over 1, 2 over 2) and creation or cancellation of 0/1- and 1/2-pairs. It implies diffeomorphism.

### 3.1 Spines and thickenings

**Proposition 3.1 [proved; standard — this is Bobtcheva's spine functor r, arXiv:2309.04830 §5].** If W and W′ are 2-equivalent, then P(W) and P(W′) are Q\*\*-equivalent, so K(W) and K(W′) 3-deform to each other.

*Proof.* We check each move.
- *Isotopy* of the attaching link in ∂(0-h ∪ 1-h) = #_n S¹×S² preserves the free homotopy class of each component in π₁ = F_n. So each relator changes only by conjugation and free reduction.
- *Sliding the 2-handle h_i over h_j* replaces r_i by r_i·w r_j^{±1} w⁻¹, where w is read off along the band. This is an AC move.
- *A 1-handle slide* applies an elementary Nielsen automorphism to all relators.
- *A cancelling 1/2-pair* adds a generator z and a relator z·u up to conjugacy, with u free of z. Using AC moves by conjugates of (zu)^{±1}, eliminate z from the other relators. This turns the presentation into the old one plus the relator zu, which is a stabilization up to Q\*-moves.

Conjugation, AC moves, automorphisms and stabilizations are all Q\*\* moves. ∎

**Proposition 3.2 [proved].**
- (a) Every finite 2-complex with one 0-cell has a thickening.
- (b) Two thickenings of the same presentation are related by isotopy, crossing changes of the attaching link (self-crossings and mutual crossings of 2-handle circles) and changes of framing.
- (c) K and K′ 3-deform to each other iff some (equivalently, every) thickening of K is related to some (equivalently, every) thickening of K′ by 2-deformations, crossing changes and framing changes.

*Proof.*
- (a) Every conjugacy class of F_n is represented by an embedded circle in #_n S¹×S². General position makes the circles disjoint, and framings can be chosen freely.
- (b) Two links in #_n S¹×S² whose corresponding components represent the same free homotopy classes are homotopic. A generic homotopy is an isotopy except at finitely many times, at each of which two strands pass through each other: a crossing change. Then adjust the framings.
- (c), "⇐": 2-deformations preserve the Q\*\*-class of the spine (Prop 3.1), and crossing and framing changes do not change P(W) at all.
- (c), "⇒": by Wright (HAMS Ch. I), a 3-deformation between 2-complexes can be written as a Q\*\*-sequence made of AC moves, automorphisms, conjugations and (de)stabilizations. Each move can be realized on any thickening of its source:
  - an AC move by a handle slide along a band that realizes w;
  - an elementary automorphism by a 1-handle slide or a relabelling;
  - a stabilization by adding a cancelling pair;
  - a conjugation by doing nothing.

  The result is *some* thickening of the next presentation, and by (b) it is related to any other thickening of it by crossing and framing changes. Induct along the sequence. ∎

**Corollary 3.3 [proved].** Let Z be an invariant of 2-handlebodies up to 2-equivalence.
- (i) If Z is also invariant under crossing changes and framing changes, then Z(W) depends only on the 3-deformation class of K(W). Only such a Z can separate a stably non-trivial balanced presentation from the standard one.
- (ii) Otherwise, Z(W) ≠ Z(B⁴) for a thickening W of K implies nothing about K. By 3.2(c), K ~3def pt means only that W is connected to B⁴ by moves that include crossing and framing changes.
- (iii) In particular, separating *one* 4-thickening of the AK(3) complex from B⁴ up to 2-deformation would **not** make AK(3) a counterexample. The extra invariance needed is invariance under crossing changes and framing changes, equivalently invariance over all thickenings of all complexes in the 3-deformation class.

**Proposition 3.4 [proved, from external input].** The fibre of the spine map over the point contains 2-handlebodies that are not 2-equivalent to B⁴. Hence an invariant that separates such a handlebody from B⁴ (for example, through its boundary) is not a spine invariant, and cannot be used for AC.

*Proof.*
- A Mazur manifold M has one 1-handle and one 2-handle, whose attaching circle runs geometrically three times, and algebraically once, through the 1-handle.
- Mazur (Ann. of Math. 73 (1961) 221–228) shows that ∂M is a homology sphere with non-trivial π₁ **[external]**. Explicit Akbulut–Kirby Mazur manifolds have boundary Σ(2,3,13), Σ(2,5,7) or Σ(3,4,5) (Cavallo, arXiv:2605.15095, abstract) **[external]**.
- The read-off relator is a word in F₁ = ℤ with exponent sum ±1, so it freely reduces to x^{±1}. Hence P(M) ~Q\*\* ⟨x | x⟩ and K(M) 3-deforms to a point.
- Since ∂M ≠ S³ = ∂B⁴, M is not diffeomorphic to B⁴, hence not 2-equivalent to it. ∎

### 3.2 The algebraic form of the question (Bobtcheva)

**[external] Bobtcheva, arXiv:2309.04830v3.**
- *Theorem A* (p. 1): "Let 2Alg be the symmetric monoidal category freely generated by a unimodular cocommutative Hopf algebra. Then the functor Ψ: 2Alg → 2CW sending the generating Hopf algebra of 2Alg to S¹ is an equivalence of symmetric monoidal categories."
- *Unimodular* (Def. 3.5): there are a two-sided integral form λ: H → 1 and a two-sided integral element Λ: 1 → H with λ∘Λ = id₁.
- In the category P of relative presentations (Thm 4.1), the integral form is the relative presentation ⟨(a); ∅ | a⟩, which caps a circle with a 2-cell. The integral element is ⟨∅; (a) | ∅⟩, a free 1-cell.
- *Theorem 5.5*: there is a braided monoidal quotient q: 4Alg → 2Alg with r∘Φ = Ψ∘q, where r: 4HB → 2CW is the spine functor, and q induces an equivalence 4Alg/⟨τ = id_H⟩ ≅ 2Alg. The proof uses the fact that a unimodular cocommutative Hopf algebra in a symmetric category is a BP Hopf algebra with τ = id_H and w = η⊗η.

**Proposition 3.5 [proved from the external theorems].**
- (a) A closed balanced presentation P = ⟨x₁..x_n | r₁..r_n⟩ is the morphism λ^{⊗n}∘W_P∘Λ^{⊗n}: 0 → 0 of 2Alg ≅ 2CW. Here W_P: H^{⊗n} → H^{⊗n} is the word-map morphism x_j ↦ r_j of the free cocommutative Hopf algebra (Pirashvili; Habiro). Two presentations are Q\*\*-equivalent iff these morphisms are equal.
- (b) For every symmetric monoidal category C and every unimodular cocommutative Hopf algebra A in C, Z_A(P) := λ^{⊗n}∘W_P^A∘Λ^{⊗n} ∈ End_C(1) is a Q\*\*-invariant.
- (c) A braided monoidal functor F: 4HB → C factors through the spine functor r iff F(Φ(τ)) = id. In that case F = G∘r, where G comes from a unimodular cocommutative Hopf algebra on which the braiding of C is symmetric.

*Proof.*
- (a) Compose the generators listed above. Closed 3-deformation classes are exactly the morphisms 0 → 0 of 2CW, and they are exactly the Q\*\*-classes (Wright).
- (b) This is the universal property (Def. 3.6) together with Theorem A.
- (c) By Thm 5.5 and since Φ and Ψ are equivalences, r(f) = r(f′) holds iff q(Φ⁻¹f) = q(Φ⁻¹f′). The latter relation is the congruence generated by τ ~ id_H. A monoidal functor respects that congruence iff it sends τ to id.
  - If it does, F∘Φ = G′∘q for a braided monoidal G′: 2Alg → C, and we set G = G′∘Ψ⁻¹.
  - G′(H) is unimodular and cocommutative, and the braiding on it squares to the identity, because it does so in 2Alg. ∎

So **a functorial 4-dimensional invariant can bear on AC iff it comes from a unimodular cocommutative Hopf algebra in a symmetric category.** This turns into a theorem Round 24's heuristic that quotienting by crossing changes forces symmetric data.

The statement is about functorial invariants. Faes–Manko's Thm 5.9 shows that *closed values* can depend only on the spine without τ = id. However, in their examples, on balanced diagrams, the value equals that of the triangular subalgebra H(0) (Remark 5.10(2)–(3)), so it falls under the cocommutative, supergroup case treated next.

### 3.3 Linear symmetric targets are blind

**Setting.**
- G is a finite group scheme over a field k, with coordinate ring O(G) and group algebra A = O(G)^∨. A is a cocommutative Hopf algebra, and by Cartier duality every finite-dimensional cocommutative Hopf algebra arises this way **[external: Waterhouse, *Introduction to Affine Group Schemes*, GTM 66, §2.4 and Ch. 16]**.
- δ_e ∈ O(G) is the two-sided integral of the commutative algebra O(G): f·δ_e = ε(f)δ_e.
- ∫ ∈ A is a nonzero left integral (a Haar functional on O(G)), normalized so that ∫(δ_e) = 1.
  - This normalization is possible: ∫ is a Frobenius form on O(G) (Larson–Sweedler). If ∫(δ_e) were 0, then ∫(fδ_e) = ε(f)∫(δ_e) = 0 for all f, contradicting non-degeneracy.
  - In Bobtcheva's notation λ = δ_e and Λ = ∫.
- ρ_P: G^n → G^n is the relator map g ↦ (r_j(g))_j.

Dualizing the Hopf operations (copying and multiplication on A correspond to multiplication and comultiplication on O(G)) gives W_P^A = (ρ_P^\*)^∨. Hence

  Z_G(P) = ∫^{⊗n}( ρ_P^\*(δ_e^{⊗n}) ),  and Z_G(std) = 1.

For a constant group G, Z_G(P) = #Hom(π₁(P), G).

**Theorem 3.6 [proved].**
- (a) Let k be any field, G any finite group scheme over k, and P any balanced presentation of the trivial group. Then Z_G(P) = 1.
- (b) The same holds for a finite supergroup scheme over a field of characteristic ≠ 2 whose integral δ_e is even. Evenness is exactly what makes λ a morphism of sVect, i.e. what makes A unimodular in sVect in the sense of [Bob23, Def. 3.5].

*Proof.* Base change to an algebraic closure changes neither side, so assume k is algebraically closed.

1. **The fibre is a reduced point.** Let I ⊂ O(G^n) be the augmentation ideal, and let X_P = ρ_P^{-1}(e) be the subscheme cut out by J = ρ_P^\*(I)·O(G^n).
   - For every commutative k-algebra R, X_P(R) = {g ∈ G(R)^n : r_j(g) = e for all j}.
   - Because π₁(P) = 1, each x_i equals, in F_n, a product of conjugates of relators. Evaluating this identity in the group G(R) gives g_i = e.
   - So X_P(R) = {e} for all R. By Yoneda X_P = Spec k, i.e. J = I.
2. **ρ^\* maps integrals to integrals.** For h ∈ I we have ρ^\*(h)·ρ^\*(δ_e^{⊗n}) = ρ^\*(h·δ_e^{⊗n}) = 0.
   - So ρ^\*(δ_e^{⊗n}) lies in Ann(J) = Ann(I), the space of integrals of the Hopf algebra O(G^n), which is 1-dimensional.
   - Hence ρ^\*(δ_e^{⊗n}) = c·δ_e^{⊗n} for a scalar c, and Z_G(P) = c.
3. **Localize at e.** Write O(G^n) = O_e × O′, where O_e = O(G°)^{⊗n} is the local factor at the k-point e.
   - Since ε(1_{O′}) = 0, we get 1_{O′}·δ_e^{⊗n} = 0, i.e. δ_e^{⊗n} ∈ O_e.
   - Since ρ(e) = e, the composite of ρ^\* with the projection to O_e factors through a local homomorphism ρ_e^\*: O_e → O_e, and c·δ_e^{⊗n} = ρ_e^\*(δ_e^{⊗n}).
   - O_e is a local Frobenius algebra with nilpotent maximal ideal 𝔪. Its socle Ann(𝔪) is 1-dimensional and contains 𝔪^N ≠ 0, where N is the largest integer with 𝔪^N ≠ 0. Hence soc(O_e) = 𝔪^N = k·δ_e^{⊗n}.
4. **Only the linear part matters.** ρ_e^\* preserves the 𝔪-adic filtration. On 𝔪^N (where 𝔪^{N+1} = 0) it therefore acts through gr_N(ρ_e^\*).
   - gr(O_e) = ⊕𝔪^j/𝔪^{j+1} is generated in degree 1, so gr(ρ_e^\*) is determined by L = gr₁(ρ_e^\*) acting on 𝔪/𝔪² = V⊗kⁿ, where V is the cotangent space of G° at e.
   - At (e,e) the differential of multiplication is addition, and the differential of inversion is −1. So L = id_V ⊗ Eᵀ, where E ∈ GL_n(ℤ) is the exponent-sum matrix of P (det E = ±1).
5. **The top degree carries a character of GL_n.**
   - The filtration by powers of the augmentation ideal makes gr(O(G°)) a graded Hopf algebra generated by the primitives V. Hence gr(O(G°)) = S(V)/K, with K a homogeneous Hopf ideal for the primitive coproduct.
   - For any M ∈ GL_n(k), consider the algebra map Φ_M: v^{(j)} ↦ Σ_i M_{ij} v^{(i)} on S(V)^{⊗n} = S(V⊗kⁿ). On the j-th factor it is the iterated coproduct followed by the scalings ⊗_i[M_{ij}].
   - Therefore Φ_M preserves the ideal ΣK_i that defines gr(O_e) = gr(O(G°))^{⊗n}, and M ↦ Φ_M is an algebraic action of GL_n(k) by graded automorphisms. Since gr(ρ_e^\*) and Φ_{Eᵀ} agree on generators, gr(ρ_e^\*) = Φ_{Eᵀ}.
   - On the 1-dimensional top degree gr_N, GL_n(k) acts by a polynomial character, which must be det^a for some a ≥ 0. Thus c = det(E)^a.
   - *Computing a.* By Waterhouse, Thm 14.4 **[external]**, O(G°) ≅ k[X₁..X_d]/(X_j^{p^{e_j}}) for G° connected in characteristic p, with the X_j mapping to a basis of V. This presentation is monomial, hence homogeneous, so gr(O(G°)) has the same form.
   - The top monomial Π_{i,j}(X_j⊗e_i)^{p^{e_j}−1} is scaled by diag(t₁..t_n) by the factor Π_i t_i^{Σ_j(p^{e_j}−1)}. So a = Σ_j (p^{e_j} − 1).
   - In characteristic 0, G is étale (Cartier), O_e = k and c = 1 trivially.
6. **Conclusion.** c = det(E)^a with det E = ±1. For p odd, each p^{e_j} − 1 is even, so a is even. For p = 2, ±1 = 1 in k. In every case c = 1.
7. **Super case.**
   - Here O(G°) ≅ O(G°_ev) ⊗ ∧(W) as superalgebras (Masuoka, J. Pure Appl. Algebra 202 (2005) 284–312 **[external]**). Steps 1–5 go through verbatim with supersymmetric algebras.
   - The top degree acquires the extra factor det^{dim W} from ∧(W⊗kⁿ), so a = Σ_j(p^{e_j} − 1) + dim W (in characteristic 0 the first sum is empty).
   - The top element δ_e has parity dim W, so evenness of δ_e forces dim W to be even. Hence c = 1. ∎

*Remarks on Theorem 3.6.*
- Steps 1–2 use neither unimodularity nor the move-invariance of Z. The theorem is a statement about the closed evaluation formula itself, valid for every balanced presentation of the trivial group.
- It contains Round 24's count #Hom (constant groups) and its supergroup sums T_{G,V} = 1 (characteristic 0, G° purely odd).
- It adds every non-semisimple characteristic-p case. Infinitesimal group schemes of every height (e.g. Frobenius kernels) are the source of non-semisimple Quinn-type and Hennings-type data in characteristic p. Bobtcheva–Quinn's Cor 1.2 (χ ≥ 1 ⇒ determined by homology) covers only semisimple data.
- Without the evenness condition the closed value is det(E_P)^{dim W} = ±1. That value flips sign when one relator is inverted, so it is not an invariant. This is why such algebras are excluded: their λ is odd, hence not a morphism of sVect.

**Computed check of Theorem 3.6 (second, independent route: direct polynomial computation).**
- Script: `experiments/round26_routes_groupscheme_check.py`.
- Group scheme: the non-commutative, non-unimodular Frobenius kernels B_(e) of the "ax+b" Borel group, O = F_p[t,b]/(t^q, b^q) with q = p^e.
- The script computes ρ_P^\*(δ⊗δ) in O(G²) exactly, for (p,e) = (2,1), (3,1), (5,1) and (2,2).
- Trivial-group presentations tested: std, AK(2), AK(3), each of these with one relator inverted (det E = −1), U₁₈ᵇ, U₁₇ and C4. In every case ρ^\*(δ⊗δ) = 1·(δ⊗δ), exactly as predicted (`results/round26_routes_groupscheme_check.txt`).
- Controls (presentations of ℤ, ℤ², ℤ/2∗ℤ/3, and of the trefoil group with a repeated relator) give 0, i.e. a non-reduced fibre. The one exception is ℤ/2∗ℤ/3 at p = 5, which gives 1. This agrees with the proof: the order of G is coprime to 6, so the fibre is again a reduced point, and det E = 6 ≡ 1 (mod 5).
- This checks Steps 1–6 on examples. It is not a proof.

**Corollary 3.7 [proved, modulo the cited classification theorems].** Let C be a symmetric tensor category over an algebraically closed field that admits a symmetric tensor functor F: C → sVect (or to Vect). Let A be a unimodular cocommutative Hopf algebra in C. Then Z_A(P) = 1 for every balanced presentation P of the trivial group.

*Proof.*
- F(A) is a finite-dimensional, unimodular, cocommutative Hopf (super)algebra, and F preserves closed values: Z_A(P) = Z_{F(A)}(P) ∈ End(1) = k.
- Apply Theorem 3.6 to the finite (super)group scheme Spec(F(A)^∨). Its integral is even because λ is a morphism. ∎

**[external] Categories with such fibre functors.**
- Every moderate-growth symmetric tensor category in characteristic 0 (Deligne, *Catégories tensorielles*, Mosc. Math. J. 2 (2002) 227–248).
- In characteristic p, every Frobenius-exact moderate-growth category has a fibre functor to Ver_p (Coulembier–Etingof–Ostrik, arXiv:2107.02372, abstract). Since Ver₂ = Vect and Ver₃ = sVect, Corollary 3.7 covers all Frobenius-exact moderate-growth categories in characteristics 2 and 3.

**What is not covered (open).**
- (i) Ver_p for p ≥ 5, and Ver_{p^n} (Benson–Etingof–Ostrik, Duke Math. J. 172 (2023) 105–200, arXiv:2003.10499).
- (ii) Non-moderate-growth categories, e.g. Deligne's Rep(S_t) and Rep(GL_t).
- (iii) Hopf algebras over commutative rings that are not fields.
- (iv) Non-linear or non-abelian symmetric monoidal targets.

**Conjecture 3.9 [conjectured].** Theorem 3.6 holds for finite group schemes in every symmetric tensor category. Consequently Corollary 3.7 holds for every symmetric tensor category.

*Evidence and sketch.*
- Steps 1, 2, 4 and 5 are categorical:
  - Yoneda works for commutative algebras in Ind(C);
  - finite Hopf algebras in rigid braided categories have an invertible object of integrals and are Frobenius (Takeuchi; Fischman–Montgomery–Schneider);
  - the Hopf-ideal stability of ΣK_i holds verbatim;
  - an algebraic GL_n(k)-action on an invertible object is a character det^a.
- What is missing:
  - a splitting of O(G) into the local factor at e and a complement (Venkatesh's Harish-Chandra pairs in Ver_p are the natural tool);
  - the identification soc(O(G°)) = 𝔪^N;
  - control of the sign det(E)^a.
- On the sign: λ∘S = λ holds in 2Alg, because ⟨x | x⁻¹⟩ and ⟨x | x⟩ are equivalent. One can also stabilize to n ≥ 3, where every character of GL_n(ℤ) factors through det.
- **[heuristic]** For Rep(S_t)-type interpolation categories:
  - closed values of uniformly defined Hopf algebras are rational functions of t;
  - specializing at t = n ≫ 0 gives Hopf algebras in Rep(S_n), which are blind by Cor 3.7;
  - so Z_t(P) − Z_t(std) vanishes at infinitely many integers, hence identically.

  This needs integral forms and specialization functors, which have not been checked.

**Remark 3.10 [proved].** Consider Hopf algebras over a commutative ring R that are finite projective R-modules, i.e. finite flat group schemes.
- Base change to every residue field and Theorem 3.6 give Z_G(P) − 1 ∈ nil(R). Rescaling the integrals so that λΛ = 1 does not change Z on balanced presentations.
- If G, together with normalized integrals, lifts to a reduced ring R̃ that maps onto R, then Z_G(P) = 1.
- So the only linear escape left is through *non-liftable* finite flat group schemes over non-reduced rings. Whether any of them has Z_G(P) ≠ 1 for some balanced trivial-group P is **open**. If one does, Prop 3.5(b), applied in R-modules, would make P stably non-trivial (Lead 2).

### 3.4 Boundary-type invariants and the AK(n) thickenings

- **Factorizable data.** Kerler–Lyubashenko-type functors J₄ factor as J₃^σ∘∂ when the ribbon category is factorizable, so they see only (∂W, σ(W)). Source: Beliakova–De Renzi, *Kerler–Lyubashenko functors on 4-dimensional 2-handlebodies* [BD21, Thm 1.2], as quoted in arXiv:2205.11385 p. 2 and in Faes–Manko Prop 5.6 **[external]**.
- **Cosemisimple data** give diffeomorphism invariants (Faes–Manko Prop 5.7, citing [BdR23, App. C]) **[external]**.
- **The AK(n) thickenings.** W_n has two 1-handles and two 2-handles (Akbulut–Kirby, Topology 24 (1985) 375–390). W_n is diffeomorphic to B⁴ for every n **[external]**:
  - the closed manifolds H_n have no 3-handles and are diffeomorphic to S⁴ (Gompf, *Killing the Akbulut–Kirby 4-sphere*, Topology 30 (1991) 97–115; Gompf's account in arXiv:0908.1914 §1; Romary–Zupan p. 1);
  - so W_n = H_n minus a 4-handle is B⁴.
- **[proved from external]** Hence every diffeomorphism invariant takes the same value on W_n and on B⁴; in particular every factorizable or cosemisimple invariant does, since ∂W_n = S³ and σ = 0.

**Proposition 3.8 [proved from external].**
- (a) If AK(n) is not stably AC-trivial, then W_n ≅ B⁴ but W_n is not 2-equivalent to B⁴. This is Gompf's conjecture for W_n, and it shows that 2-equivalence ≠ diffeomorphism (Beliakova–De Renzi–Faes, introduction; Faes–Manko Conj 5.4, the "generalized Gompf conjecture").
- (b) The converse is not implied. W_n could fail to be 2-equivalent to B⁴ even if AK(n) is stably AC-trivial, because Prop 3.2(c) needs crossing and framing changes. Romary–Zupan's P(3,2;4/d) shows the gap concretely: those presentations are AC-trivial, while the handle-slide question for their R-links is open.

*Proof.*
- (a) By Prop 3.1, a 2-equivalence W_n → B⁴ would give a Q\*\*-trivialization of P(W_n) = AK(n).
- (b) This is Corollary 3.3(ii). ∎

Note also (BdR, arXiv:2205.11385 p. 2): finitely many stabilizations by S²×D² make any two diffeomorphic 2-handlebodies 2-equivalent. On spines this is the 4-dimensional shadow of the known 2-complex fact that K ∨ kS² ~3def L ∨ kS² for simple-homotopy-equivalent K and L (Bobtcheva–Messia, introduction; KKN Remark 4.4, as recorded in round-24-deformation.md). So neither question survives boundary-connected sum with S²×D², i.e. wedge with S².

**Verdict on the 4D route.**
1. Separating a 4-thickening of AK(3) from B⁴ up to 2-deformation would prove Gompf's conjecture for that thickening. It would prove nothing about AC (Cor 3.3, Prop 3.4).
2. To reach AC, an invariant must be invariant under crossing and framing changes. For functorial invariants this means τ ↦ id, i.e. a unimodular cocommutative Hopf algebra in a symmetric category (Prop 3.5).
3. All linear examples with a (super) fibre functor are blind on balanced presentations of the trivial group (Thm 3.6, Cor 3.7), and Conjecture 3.9 predicts blindness in every symmetric tensor category.

So the route is **not viable as a disproof route** with present tools. It is an exact reformulation (Bobtcheva's Theorem A). Its only open algebraic frontiers are items (i)–(iv) of §3.3.

## 4. Candidate table

### 4.1 Table

Lengths are total cyclically reduced lengths. "Lists" means the SAIR pool (10,115), AC-19 (140,535), AC-19-extended (156,762), AC-1M (1,136,154) and 1190MS (1,190). Matching is exact, modulo rotation, relator inversion and order, and the 8 signed letter permutations (computed, §7). Such a match proves AC-equivalence up to an automorphism, which suffices for AC-triviality.

| Candidate | Presentation (length) | Ordinary AC | Stable AC | What is known | Public lists (this round) | Deciding questions |
|---|---|---|---|---|---|---|
| **AK(3)** | ⟨x,y \| x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹⟩ (13) | open | open (R24: not publicly established; the Shehper v1 claim was withdrawn) | ~AC P (length 25), P₃ (14), MS(3,yx²y) and MS(3,y⁻¹x²y⁻¹) (Carreras; **replayed here**); Ŝ(AK3) = GL₂(ℤ) (R24, certified); quotient searches non-obstructive (R24, R25); 7-vertex fake surface (Fagan–McCammond); the thickening W₃ ≅ B⁴ (Gompf) | SAIR ac-00399, 06279, 06945: unsolved, 0 teams, both tracks; not in AC-19, AC-1M or 1190MS | an AC (or stable) path, or an invariant outside the scope of Thm 3.6 and Conj 3.9; stable non-triviality would imply Gompf's conjecture for W₃ (Prop 3.8) |
| AK(n), n ≥ 4 | ⟨x,y \| xⁿy^{−(n+1)}, xyxy⁻¹x⁻¹y⁻¹⟩ | open | open | AK(n) ~AC MS(n, y⁻¹x⁻¹yxy) (MMS02) and ~AC P(n,k) (Shehper Thms 4, 6, 7); Lackenby 2026 lists AK(k), k ≥ 3, as potential stable counterexamples; (2n+1)-vertex fake surfaces (Fagan–McCammond) | AK(4) = SAIR ac-00472: unsolved, 0 teams | as for AK(3) |
| P1 = MS(2, x⁻²y⁻¹x²y) | (XyyxYYY, xYXXyxx) (14) | open | open | Ŝ(P1) = GL₂(ℤ) (R24); ~AC its signed-permutation twin MS(2,yx²y⁻¹x⁻²) (Carreras Thm 1, replayed; **same canonical form, computed**); Two-Hump label 142, distinct from AK(3)'s label 131; P1 ~AC AK(3) claimed by Shehper et al. without a ledger | 1190MS lines 701, 1060; SAIR ac-00413, 02089, 04376, 05932: unsolved, 0 teams | is P1 ~AC AK(3)? A yes would merge two of the three length-14 blocks |
| P2 = MS(2, x⁻²y⁻¹x²y⁻¹) | (XyyxYYY, xyXXyxx) (14) | open | open | same pattern: Carreras Thm 2 with its twin MS(2,yx²yx⁻²) (same canonical form); Two-Hump label 141 | 1190MS lines 803, 879; SAIR ac-03467, 08126: unsolved | is P2 ~AC AK(3)? is P1 ~AC P2? |
| MS(3, y^{±1}x²y^{±1}) | (XyyyxYYYY, xYXXY) (14) | ~AC AK(3) (Carreras Thms 3–4, replayed) | as AK(3) | the two presentations are signed-permutation twins (same canonical form, computed) | SAIR ac-02842, 06556 (canonical form XXXXYxxxy/XYXyy): unsolved, 0 teams | as AK(3) |
| **C4** | (xxxxyXy, xyyyxYY) (15) | open | open | Ŝ(C4) ⊇ D₆, and = D₆ in all closed searches through canonical length 32 (R25); Ŝ(C4) = GL₂(ℤ) ⟺ T_y(C4) ~AC C4 (R24) | on no list; AC-19 ∩ component at cap 24 (29,043 orbits) = ∅ | is T_y(C4) ~AC C4? A torus-triangle invariant would disprove ordinary AC (R25) |
| **U₁₇** | (xxxyXYXy, xyyyyxYYY) (17) | open | open | Ŝ ⊇ D of order 12 (Lean, R25); counterexample iff (yxyxyxYXXYx, yxxxxxyXX) ≁AC U₁₇; closed search at cap 33: 5.0M orbits, nothing outside D (R25); presents the trivial group (GAP, R25) | on no list, nor the decisive presentation; AC-19 ∩ component at cap 28 (13,853 orbits) = ∅ | the decisive equivalence |
| **U₁₈ᵃ** | (xxxyXXy, xyyyyyyxYYY) (18) | open | open | Ŝ ⊇ G₁₂ (Lean, R25); decisive presentation (xYxYxyXyXy, xyyyyyxYYYY); closed search at cap 34: 2.1M orbits, nothing outside G₁₂ (R25) | on no list, nor the decisive presentation; AC-19 ∩ component at cap 28 (9,391 orbits) = ∅ | the decisive equivalence |
| U₁₈ᵇ | (xxxyy, xyyyyyyxYYYYY) (18) | **AC-trivial** (new certificate: 28 moves, peak 23; computed) | trivial | Ŝ infinite (R25), consistent with triviality | **AC-19 line 60441, AC-19-extended line 67703** (independent confirmation: GS-Sub solved it) | closed |
| U₁₈ᶜ | (xxyXy, xyyyyyyyxYYYY) (18) | open | open | Ŝ infinite (R25), so there is no chirality lever; greedy search at cap 26 closed after 276 states with no path (computed; not evidence) | on no list | an AC path (likely trivial) |
| **R325** | (xxyXYXy, xyXyyXYYY) (16) | open | open | Ŝ = G₃₂₅ (finite) in closed searches through canonical length 30 (R25); decisive presentation: the mirror (XXyxYxy, XyxyyxYYY) | on no list, nor the mirror; AC-19 ∩ component at cap 24 (22,169 orbits) = ∅ | is R325 ~AC its mirror? |
| R48, R107, R137 | (xxxyXXy, xyXYYYXy), (xxxxyXy, xyyyyxYYY), (xxxyXXy, xyyyyyxYY) | open | open | listed with C4 and R325 in R24's excess-8 chirality survey | on no list | chirality questions as for R325 |
| C3 | (xxxxyyyyyyy, xxyXy) (16) | open | open | Ŝ = GL₂(ℤ) (R24) | on no list | an AC path |

**The length ≤ 14 frontier.**
- *Computed:* the unsolved SAIR pool members of canonical length ≤ 14 are exactly 11 entries, with four canonical forms: those of AK(3), P1 and P2, and the MS(3) form.
- By Carreras's Thms 3–4 (replayed), and with Ŝ(AK3) = GL₂(ℤ) absorbing the signed permutations, these entries fall into at most three AC classes: [AK(3)], [P1], [P2]. Whether any two of these coincide is open; the Two-Hump labels and Carreras's GS bottleneck bounds are consistent with three distinct classes, but they prove nothing.
- *Why the signed permutations are absorbed (proved):* suppose α(U) ~AC U with ab(α) = ab(σ). Then σ = α∘ι with ι inner, because IA(F₂) = Inn(F₂). An inner automorphism conjugates all relators by the same element, which is an AC move, so σ(U) ~AC U.
- No public source certifies P1 ~AC AK(3) or P2 ~AC AK(3).

### 4.2 Checks of public certificates (external, checked here)

Carreras's four certificates (sha256 prefixes in §7) were converted with `round26_routes_carreras_convert.py`:
- his move "cycle i k" is conjugation by the inverse of the current length-k prefix;
- the replay was checked against his recorded "reached" pair;
- inv/conj/swap moves were then appended to reach his "target" exactly.

All four return `"ok": true` in `experiments/round24_coordinator_acverify.py`.

| File | Start → target | Moves | Peak |
|---|---|---|---|
| ms3_yx2y_to_ak3 | (XyyyxYYYY, Xyxxy) → (xyxYXY, xxxYYYY) | 75 | 22 |
| ms3_Yx2Y_to_ak3 | (XyyyxYYYY, XYxxY) → AK(3) | 17 | 23 |
| ms2_yx2yX2_to_P2 | (XyyxYYY, XyxxyXX) → (XyyxYYY, XXXYxxY) | 87 | 33 |
| P1_to_ms2_yx2YX2 | (XyyxYYY, YxxyXXX) → (XyyxYYY, XyxxYXX) | 40 | 27 |

*Computed:* the start and target of each of the last two certificates have the same canonical form (XXXYxxY/XYYYxyy and XXXYxxy/XYYYxyy respectively). They are pure-AC realizations of a signed letter permutation, i.e. chirality certificates.

The same repository also contains four AC-*trivialization* certificates. They were converted with `round26_routes_carreras_trivial.py` (target "basis"), and all four return `"ok": true`:

| File | Presentation | Moves | Peak |
|---|---|---|---|
| carreras_u066_trivial | u066 = MS(3, yxy³x⁻¹y) = (XyyyxYYYY, XyxyyyXy) (17) → basis | 167 | 18 |
| carreras_twohump_u066_trivial | same presentation; Two-Hump's expanded path | 114 | 23 |
| carreras_u102_trivial | u102 = MS(3, y⁻¹xy⁻³x⁻¹y⁻¹) = (XyyyxYYYY, XYxYYYXY) (17) → basis | 178 | 18 |
| carreras_twohump_u102_trivial | same presentation; Two-Hump's expanded path | 97 | 23 |

Carreras's own RESULTS.md records that both presentations were already solved by Two-Hump (u102 also by Shehper et al.). So these certificates add no new trivial presentation, only independent replays.

### 4.3 Component intersections with AC-19 (computed)

Method (`round26_routes_ac19_lookup.py`):
- build the closed Aut-quotient AC component of U with the Round 25 engine (`--ref none`, all frames);
- look up every AC-19 line as an Aut-orbit.

A hit would give α(P′) ~AC U for some AC-trivial P′, hence U would be AC-trivial, since AC-triviality is Aut-invariant.

| Run | Cap | Orbits stored / expanded | Frame group | AC-19 hits |
|---|---|---|---|---|
| U₁₇ | 28 | 13,853 / 2,529 | finite, order 12 | 0 |
| U₁₈ᵃ | 28 | 9,391 / 1,771 | finite, order 12 | 0 |
| R325 | 24 | 22,169 / 3,298 | finite, order 12 | 0 |
| C4 | 24 | 29,043 / 5,764 | finite, order 12 | 0 |
| AK(2) (positive control) | 20 | 7,245,953 / 1,897,154 | infinite | 139,241 of 140,535 |

The control shows that at cap 20 the AC-trivial component already contains 99.1% of AC-19. At these caps the candidates' components are small and closed (pending = 0), and they are disjoint from AC-19. **Absence of a hit is not evidence of non-triviality.** It only says that no AC path of peak ≤ cap (in the Aut-quotient sense) joins a candidate to a listed trivial presentation.

## 5. What remains open

- The ordinary and stable AC status of AK(3), AK(n) (n ≥ 4), P1, P2, C4, U₁₇, U₁₈ᵃ, U₁₈ᶜ, R325, R48, R107, R137 and C3: all open.
- Whether P1 or P2 is AC-equivalent to AK(3). Shehper et al.'s claim has no public ledger.
- Conjecture 3.9 (blindness for finite group schemes in every symmetric tensor category), in particular for Ver_p (p ≥ 5) and Ver_{p^n}.
- Remark 3.10: does some non-liftable finite flat group scheme over an Artinian ring have Z_G(P) ≠ 1 for a balanced presentation P of the trivial group?
- Gompf's conjecture for W_n. It is implied by stable non-triviality of AK(n) (Prop 3.8), but does not imply it.
- Romary–Zupan's Question 5.1. It concerns presentations that are already AC-trivial, so it is a purely 4-dimensional question.
- The FKL 5-dimensional question. It concerns the generalized deformation conjecture, not contractible complexes.

## 6. Leads for Round 27

1. **Prove Conjecture 3.9**, a "Hopf blindness theorem" for all symmetric tensor categories.
   - Needed: (a) a splitting O(G) = O(G°) × O′ for finite group schemes in Ver_p, via Venkatesh's Harish-Chandra pairs; (b) soc(O(G°)) = 𝔪^N; (c) control of the sign.
   - Payoff: every linear functorial 4D or Hopf route would be closed, and future rounds should then stop proposing "non-semisimple symmetric" invariants.
   - Cheap first step: compute Ver₅ examples, such as S(L₃) in Ver₅, by hand or with a small script.
2. **Non-liftable deformations (Remark 3.10).** This is the only linear escape from Theorem 3.6 identified here. The expectation is c = 1, but it has never been checked.
   - Find a finite flat group scheme G over R = F_p[ε]/(ε²) or ℤ/p² that does not lift to a reduced base.
   - Compute Z_G(P) for AK(2) and for the standard presentation (both must give 1: a sanity check), then for AK(3).
   - Small cases (G of order p², p = 2, 3) are finite linear algebra over R.
3. **Intersect the AC-trivial component with the candidates at larger caps.**
   - The AK(2) component at cap 20 already contains 99.1% of AC-19; at deeper caps it becomes a large atlas of known-trivial presentations.
   - Intersect it with the closed components of U₁₇ and U₁₈ᵃ (R25 caps 33/34), C4 (cap 32) and R325 (cap 30), rebuilding the Round 25 checkpoints if they are no longer available, and using `--lookup`.
   - A hit would *close* a candidate as AC-trivial, which is worth knowing before more chirality work.
4. **Is P1 or P2 ~AC AK(3)?** Shehper et al.'s claim has no ledger, and Carreras shows that GS-paths would need length ≥ 27. A targeted bidirectional Aut-quotient search between [P1] and [AK(3)] at caps 28–30 would either merge blocks (shrinking the length-14 frontier to fewer classes) or give a stronger lower bound.
5. **Do not pursue:**
   - boundary-sensitive or diffeomorphism-type 4D invariants: factorizable or cosemisimple BdR invariants, Kerler–Lyubashenko, Décoppet–Haïoun, De Renzi (Cor 3.3, Prop 3.4, §3.4);
   - one-thickening separations, which bear on Gompf's conjecture, not on AC;
   - FKL's 5D question as a route to AC, since 5-dimensional thickenings of contractible 2-complexes are B⁵.

## 7. Reproduction

All commands are run from `/home/user/ac-conjecture-proof`. EXT is a scratch directory holding the three public clones (§2.1).

```bash
# Public clones (read-only data)
git clone --depth 1 https://github.com/Math-AI-Caltech/ACSolverX.git $EXT/ACSolverX
git clone --depth 1 https://github.com/SAIRcompetition/Andrews-Curtis.git $EXT/sair
git clone --depth 1 https://github.com/joe-carr-data/ac-certificates.git $EXT/carreras

# §4.1 exact list search (about 7 minutes, one core)
(ulimit -v 3000000; nice -n 10 python3 -I -B experiments/round26_routes_public_lists.py $EXT/ACSolverX/data \
  $EXT/sair/competition/problems/ac.jsonl results/round26_routes_sair_snapshot_ac.json.gz \
  results/round26_routes_sair_snapshot_stable_ac.json.gz /tmp/out_public_lists.json)

# §4.2 certificate verification
for f in certificates/round26_routes_*.json; do python3 -B experiments/round24_coordinator_acverify.py $f; done
# conversion of Carreras certificates (sources in $EXT/carreras/certs)
python3 -B experiments/round26_routes_carreras_convert.py $EXT/carreras/certs/cert_ms3_yx2y_equiv_ak3.json /tmp/converted.json
python3 -B experiments/round26_routes_carreras_trivial.py $EXT/carreras/certs/cert_u066.json /tmp/u066.json

# U18b certificate (seconds)
python3 -B experiments/round26_routes_greedy.py xxxyy xyyyyyyxYYYYY 24 200000 /tmp/u18b.json
python3 -B experiments/round24_coordinator_acverify.py /tmp/u18b.json

# §4.3 component lookups (Round 25 engine; the AK2 control takes about 10 minutes)
g++ -O2 -std=c++17 -o /tmp/r25orb experiments/round25_c4_orbit.cpp
(ulimit -v 3000000; nice -n 10 python3 -B experiments/round26_routes_ac19_lookup.py /tmp/r25orb \
  $EXT/ACSolverX/data/AC19.txt /tmp/lk /tmp/lookup.json \
  U17:xxxyXYXy,xyyyyxYYY:28 U18a:xxxyXXy,xyyyyyyxYYY:28 R325:xxyXYXy,xyXyyXYYY:24 \
  C4:xxxxyXy,xyyyxYY:24 AK2:xxYYY,xyxYXY:20)

# Theorem 3.6 check on Frobenius kernels of the Borel group (about 1 minute in total)
for pe in "2 1" "3 1" "2 2" "5 1"; do python3 -B experiments/round26_routes_groupscheme_check.py $pe; done

# SAIR snapshot refresh (public endpoint)
curl -s 'https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac' > snap_ac.json
```

**Hashes.**
- Data files (sha256): AC19.txt f72df134…, AC19_extended.txt d028cd4d…, AC1M.txt.gz 39b98e52…, 1190MS.txt 81323166…, SAIR pool ac.jsonl 0a3cc8dc…. Full values are in `results/round26_routes_public_lists.json`.
- Carreras source certificates (sha256 prefixes): ms3_yx2y 9cfeff76a1ec2e81, ms3_yinvx2yinv 20d9fd3db1847a7e, idx0_equiv_mirror 6f55a391077991fd, sym_equiv_orphan1 b8ead47e6f40801c, u066 b8a0a57590e5a883, u102 04f3d83beb910f94, twohump_u066 1743530094f8911b, twohump_u102 91a027e001daee11.

## References

**4-dimensional handlebodies and Hopf algebras**
- I. Bobtcheva, *Algebraic presentation of the bordism category of 2-dimensional CW-complexes*, arXiv:2309.04830v3 (2026-09-11): Thm A (p. 1), Def. 3.5–3.6, Thm 4.1, Thm 5.5. https://arxiv.org/abs/2309.04830
- A. Beliakova, I. Bobtcheva, M. De Renzi, R. Piergallini, arXiv:2312.15986v2, p. 4. https://arxiv.org/abs/2312.15986
- A. Beliakova, M. De Renzi, *Refined Bobtcheva–Messia invariants of 4-dimensional 2-handlebodies*, arXiv:2205.11385, p. 2 (quoting [BD21, Thm 1.2]). https://arxiv.org/abs/2205.11385
- A. Beliakova, M. De Renzi, Q. Faes, arXiv:2512.15395, §1. https://arxiv.org/abs/2512.15395
- Q. Faes, M. Manko, arXiv:2503.19532v2: Props 5.6–5.8, Thm 5.9, Remark 5.10, Conj. 5.4. https://arxiv.org/abs/2503.19532
- I. Bobtcheva, R. Piergallini, JKTR 21 (2012) 1250110.
- I. Bobtcheva, M. G. Messia, AGT 3 (2003) 33–87, arXiv:math/0206307. Cor. 2.17 is quoted in research/round-24-deformation.md.
- I. Bobtcheva, F. Quinn, Fund. Math. 188 (2005) 21–43.

**4-manifolds**
- R. Gompf, Topology 30 (1991) 97–115; R. Gompf, *More Cappell–Shaneson spheres are standard*, AGT 10 (2010), arXiv:0908.1914.
- S. Akbulut, R. Kirby, Topology 24 (1985) 375–390; S. Akbulut, Ann. of Math. 171 (2010) 2171–2175.
- B. Mazur, Ann. of Math. 73 (1961) 221–228; A. Cavallo, arXiv:2605.15095.
- T. Romary, A. Zupan, arXiv:2304.03196: p. 1, Thm 1.2, Question 5.1.
- M. Freedman, V. Krushkal, T. Lidman, arXiv:2401.03498 (MRL 31 (2024)): Thm 1, Prop 1.3, Question on p. 3.

**Tensor categories and group schemes**
- P. Deligne, Mosc. Math. J. 2 (2002) 227–248.
- V. Ostrik, arXiv:1503.01492.
- K. Coulembier, P. Etingof, V. Ostrik, arXiv:2107.02372.
- D. Benson, P. Etingof, V. Ostrik, Duke Math. J. 172 (2023) 105–200, arXiv:2003.10499.
- W. C. Waterhouse, *Introduction to Affine Group Schemes*, GTM 66, Thm 14.4.
- A. Masuoka, J. Pure Appl. Algebra 202 (2005) 284–312.
- S. Montgomery, *Hopf Algebras and Their Actions on Rings*, CBMS 82.

**Fake surfaces and Zeeman**
- L. Fagan, J. McCammond, arXiv:2611.31420.
- L. Fagan, Y. Qiu, Z. Wang, arXiv:2412.12293v2 and arXiv:2406.09439v3.
- I. Dynnikov, arXiv:2608.23331.

**Machine learning lists and certificates**
- A. Shehper et al., arXiv:2408.15332v2 and NeurIPS 2025 (DOI 10.52202/085713-5348).
- J. Carreras, arXiv:2607.23611.
- L. Fagan et al., arXiv:2606.21611.

**Other 2024–2026 items**
- arXiv:2612.04029, 2606.00335, 2608.22599, 2102.03212, 2612.00660, 2612.00596, 2610.10074, 2608.20270, 2608.18929, 2611.21875, 2511.15212, 2512.14849, 2609.31449, 2511.19352, 2607.09601, 2107.12293, 2212.02617, 2303.04368, 2411.10051, 2603.23717, 2609.30192.

**SAIR**
- https://github.com/SAIRcompetition/Andrews-Curtis
- https://api.sair.foundation/api/acc/discoveries/snapshot?problem=ac
