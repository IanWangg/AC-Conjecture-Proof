# Research round 26

2026-12-13. This is the third disproof-directed round ([plan](round-26-plan.md)). Five independent researchers (Opus, maximum effort) worked in one 4 vCPU / 15 GB workspace. **No disproof of the ordinary or stable Andrews–Curtis conjecture was found.**

The round produced two strong negative theorems:
- AK(3) is AC-trivial in **every** ⟨x,y | [x,y]ⁿ⟩, and in every quotient where [x,y] has finite order (Lean-verified for all n).
- Ŝ(U₁₇) is **infinite** (Lean), so the new candidate U₁₇ is out.

It also closed most of the remaining room for state-sum invariants:
- King's full quotient for F = {0,1,2} is computed over Q.
- No nilpotents appear anywhere they could be decomposed.
- Every characteristic-0 state-sum component found depends only on (π₁, χ).

## Track reports

| Track | Result |
| --- | --- |
| [Nilpotents in King's quotient](round-26-nilpotent.md) | **Lemmas H and H\*** (proved; Lean core): in every weight-free CRT component, relation (N) gives 𝔫 = 𝔫² for 𝔫 = (6j-variables). So the zero-6j locus is a separate component, and reducedness and membership can be decided on the charts w_x = 1 without saturation. **F = {−1,0,1}:** all four components are radical over Q (24 binomial primes, two algorithms, no embedded primes, including over the special weight loci). **F = {0,1,2}:** King's full quotient was computed over Q for the first time. tv(Y7) = tv(Y9) = tv(Y5) = tv(Poincaré spine) = tv(B³); only the Z/2 and Z/3 controls differ. Seven of the eight sign components are proved reduced; (+++) is open, and its generic fibres are 160 reduced points. **\|F\| = 4** under SO(3)₆ and Fib⊠Fib fusion rules: the quotients are reduced, and Y7 ≡ P120 ≡ B³. Genuine TV data (Fibonacci, SO(3)₄) violate King's (N). |
| [No-go theory](round-26-nogo.md) | **Theorem 1** (proved, not formalized): inserting a theta-sphere ("bubble") on an edge gives P ∨ S² up to 3-deformation and multiplies each wing colouring by a weight B. The state sum splits into sectors by the value of B, and every sector with B ≠ 0 depends only on (π₁, χ). So contractible polyhedra can only be separated in the null sector B = 0. Real solutions with positive face weights, hence unitary ones, never separate. **Every characteristic-0 component computed has B ≠ 0 on its support:** two labels (Conjecture 6 now proved), four three-label patterns, oriented labels {a, a\*}, and King's full {−1,0,1} system (24 components, all polyhedra). Null-sector solutions exist only with global dimension 0 in positive characteristic: characteristics 2 and 3, Fibonacci mod 5, and Ver₇⁺ in characteristic 7. The mod-5 solution is constant (Z = 2) on all 72 acyclic χ = 1 test polyhedra, including Y7. On χ = 1 with finite H₁ it fits 2·(\|H₁\|/5) (conjectured), consistent with Bobtcheva–Quinn's mod-p theorem. |
| [Frozen families](round-26-families.md) | **Ŝ(U₁₇) is infinite** (Lean, `stabU17_matrices_infinite`). A 64-letter T(2,7) partner inside the frozen family of U₁₇'s T(2,3) relator has hidden reflection [[19,−40],[9,−19]] ∉ D₆. It is realised by a certified 4,001-move path, which a closed search to cap 31 cannot see. **C4** ~AC (x⁸y⁵, xᵃyX^{a−3}y) for all a ≡ 4, 7 (mod 8) (Lean). So C4's class meets infinitely many torus families, all with reflection in D₆. Progression-type junctions are decidable and harmless for every known C4 family; every escape seen (U₁₇, C3, AK(3)) is a *twisted* T(2,·)→T(2,·) junction. Closed searches: C4 to cap 33 (3.0·10⁷ orbits, 1.4·10⁸ coincidences, all in D₆); U₁₈ᵃ to cap 36 (all in G₁₂). Census of C4's whole closed cap-33 component: exactly four junction orbits and six torus families, one of them a T(3,4) family reached only through non-torus states. U₁₈ᵃ's only junction is itself. A memory-lean C4 skeleton rerun at partner length 150 was not run. |
| [Q₈ and relator-targeted search](round-26-qn.md) | **Theorem U** (proved; Lean for all n): if φ: F₂ ↠ Q sends [x,y] to an element of finite order, φ does not obstruct AK(3). In particular AK(3) is AC-trivial in every Qₙ = ⟨x,y \| [x,y]ⁿ⟩. The proof uses a 74-move free-group path from AK(3) to (C′, A) with C′ = c³x⁻¹y² and c = x⁻¹y⁻¹xy. Then F₂/⟨⟨C′⟩⟩ ≅ BS(3,4), every quotient of it in which c has finite order is metabelian, and Round 24's `pair_metabelian_cokernel` finishes. So an obstruction for AK(3) must give [x,y] infinite order modulo ⟨⟨C′⟩⟩. A relator-targeted search (completeness proved for its path class) closed Q₈–Q₁₁ (certificates). ⟨b⁷⟩, ⟨c^m⟩ (m ≥ 5) and ⟨(x³y⁻⁴)^m⟩ remain open. |
| [Literature and route audit](round-26-routes.md) | No 2024–2026 item settles AK(3) or any presentation of length ≤ 14. The SAIR challenge is unchanged: AK(3), AK(4), P1, P2 unsolved, 0 teams. **The 4D route is a reformulation, not a disproof route:** thickenings of one 3-deformation class are related by 2-deformations, crossing changes and framing changes, and Mazur manifolds show that separating one thickening from B⁴ says nothing about the spine. A spine invariant must come from a unimodular cocommutative Hopf algebra in a symmetric category (Bobtcheva). **Theorem 3.6** (proved): every finite group scheme, of any characteristic and any height, and every unimodular finite supergroup scheme gives 1 on every balanced presentation of the trivial group. **U₁₈ᵇ is AC-trivial** (28-move certificate). All eight public Carreras certificates replay; his Theorems 1–2 are chirality statements. U₁₇, U₁₈ᵃ, C4 and R325 are on no public list. |

## Coordinator checks

- **Lean.** Every new file compiles, and the headline theorems depend only on `propext`, `Classical.choice` and `Quot.sound`:
  - `QnUniform` + `QnUniformCert`: `ak3_acTrivial_Qn`, `not_obstructs_of_commutator_torsion`, `not_obstructs_of_cokernel_torsion`;
  - `FamiliesU17`: `stabU17_matrices_infinite`, `escape` (87 s);
  - `FamiliesC4`: `periodic_equiv`, `hidden_progression_mem_stab`, and others;
  - `NilpotentWeights` and `NilpotentIdempotent`.

  The statements were read against the Round 24 definitions:
  - `ACEquiv` is generated by inversion, left and right multiplication, and conjugation by arbitrary elements;
  - `Qn n` is F₂ modulo the normal closure of ⁅X,Y⁆ⁿ, and `ak3` decodes to (x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹);
  - `stab U` = {σ : σ(U) ~AC U}, and the U₁₇ relators match.
- **AC certificates** ([coordinator verifier](../experiments/round24_coordinator_acverify.py)), all `ok`:
  - qn's free-group path AK(3) → (C′, A), after format conversion;
  - the U₁₇ escape certificate (4,001 moves);
  - C4 → (x⁸y⁵, x⁴yXy), after conversion;
  - U₁₈ᵇ → basis;
  - all eight Carreras certificates.

  The elementary U₁₇ certificate (1,049,620 moves) passes the [chirality replay](../experiments/round24_coordinator_chirality_replay.py) with matrix [[19,−40],[9,−19]].
- **Quotient certificates.** Q₈, Q₉, Q₁₀ and Q₁₁ replay in the [coordinator quotient replay](../experiments/round24_coordinator_quotient_replay.py), with Dehn/Newman substitution checks.
- **Nilpotent.** The F = {−1,0,1} component (−+) was regenerated from scratch, giving a Gröbner basis of 47 elements (the same as Round 25). The basis check holds, and Singular's `radical` returns the ideal itself.
- **No-go.** The researcher's own checks were re-run and reproduce the reported numbers:
  - bubble test: 438 instances, 0 mismatches;
  - mod-5 solution: all move equations hold in both derivations, with 0 invariance violations and Z = 2 on the acyclic sample;
  - oriented equations: identical to Round 25's sets; the Z/3 model gives |H²(·;Z/3)| on 329 polyhedra with 0 mismatches.

## What is now ruled out, and what is left

- **Quotients of AK(3)** (ordinary route).
  - Any obstructing quotient must give [x,y] infinite order modulo ⟨⟨C′⟩⟩, a quotient of BS(3,4).
  - The Qₙ tower and all its quotients are out, as are all quotients where the commutator has finite order.
  - Further Baumslag–Solitar-type coordinates in AK(3)'s free component could close more towers in one step (⟨bᵐ⟩, ⟨cᵐ⟩).
- **Chirality** (ordinary route).
  - U₁₇ is out (Ŝ infinite, Lean).
  - C4, U₁₈ᵃ and R325 remain, with all searches inside their finite groups: C4 to cap 33, U₁₈ᵃ to cap 36.
  - The obstruction to an invariance proof is now identified: a *twisted* T(2,·)→T(2,·) junction. It is realized for U₁₇, C3 and AK(3), and never observed for C4 or U₁₈ᵃ.
- **State sums and King's invariants** (stable route).
  - Any separating local state sum must live in the null sector B = 0, which in every characteristic-0 component found is empty, or in nilpotents, of which none were found.
  - The remaining room: King's (+++) component for F = {0,1,2}; general \|F\| ≥ 4 without fusion rules; positive-characteristic null-sector solutions at χ = 1 (conjecturally homological by Bobtcheva–Quinn).
- **4-dimensional and Hopf-algebraic invariants.** Group schemes and supergroup schemes are blind (Theorem 3.6). Only Verlinde-type symmetric categories without fibre functors (Ver_p, p ≥ 5) remain open.

## Leads for Round 27

1. **Twisted junctions for C4 and U₁₈ᵃ.** Decide whether any twisted T(2,·)→T(2,·) junction exists in their classes. That is the only mechanism seen to escape a finite group. Use a targeted search over frozen families at large L_t, and try to prove that the twist is invariant for U₁₈ᵃ, whose class meets only its own two families.
2. **More metabelian-cokernel coordinates for AK(3)** (generalising Theorem U), to close ⟨bᵐ⟩, ⟨cᵐ⟩ and ⟨(x³y⁻⁴)ᵐ⟩ uniformly. Any quotient search must use the filter "[x,y] has infinite order modulo ⟨⟨C′⟩⟩".
3. **Null-sector state sums in positive characteristic.** Prove that every B ≡ 0 solution is homological on χ = 1. That would close local state sums on special polyhedra in every characteristic. Settle King's (+++) component.
4. **Symmetric categories without fibre functor** (Ver_p, Ver_{p^n}). Prove they are blind on balanced presentations of the trivial group, or compute a counterexample. This is the last open piece of the functorial 4D/Hopf route.
5. **Infinite-order quotient candidates for AK(3).** Use the new necessary condition to choose targeted infinite quotients, e.g. quotients of BS(3,4)-type groups in which c has infinite order, or hyperbolic quotients satisfying the filter. Test them with the targeted search.
