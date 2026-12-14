# Research round 38 plan

2026-12-14. This is the fifteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 37 synthesis](round-37.md).

## What Round 37 settled

- **Chirality.**
  - Base-family uniqueness is equivalent to Ŝ = D plus key uniqueness (Lean `bfu_iff`), so it is the target, not a lemma. The real sub-steps are statement (a), one step away from the torus skeleton, which reduces to (TW∞) + (K_adj), and an a priori bound for the low region. λ-caps give no such bound: λ ≤ WL + 16 fails, and Round 35's grid missed 856 skeleton-adjacent classes ([bridge](round-37-bridge.md)).
  - Infinite-stabiliser classes are decided by a program; F₃ closes at bwl 22 and V20b at bwl 25 with every cross-family case separated. The bounded closures are not closed under all partners of length ≤ L (33 of 3,650 sampled components of F₃ bwl 21 miss states; the 64 missing states found so far all end in D), and the one-layer partner bound for C′(1/6) classes is false as stated ([exact](round-37-exact.md)).
  - W2_k is closed for every k (Lean Lemma U1 plus three locality-proved models); 65 further relator shapes recur in the run length ([uniform](round-37-uniform.md)).
  - C2 is non-trivial (³D₄(2), Lean); C1 is the last undecided order-12 census class. E(5)–E(12) close with nothing outside D, and the first bridge B_n has one shape for all n ([census](round-37-census.md)).
- **Stable route.** Non-freeness of Γ(P) is now certified line by line (Kurosh prediction, Lean count lemma, 17,558 checked certificates). No candidate member passes within the caps, and tv~_{2,1} modulo BE has no non-trivial N-stable part ([stable](round-37-stable.md)).

## Round 38 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twinf` | (TW∞), (K_adj) and the low region (theory first) | (1) Prove (TW∞) for E562 = E(4): an automorphism carrying a non-torus partner of one base family onto a non-torus partner of a base family has μ ∈ D. It concerns Aut-coincidences between preimages of conjugacy classes in the torus-knot groups of the two base families; use the Ḡ = ℤ/P ∗ ℤ/Q normal form of Lemma E to describe Whitehead-minimal representatives and try to factor such automorphisms through Stab·D. (2) An a priori bound on the normal-frame length of the skeleton-adjacent states of a class with WL ≤ c₀ (necklace structure), or a proof that none exists. (3) Decide whether W₂'s two families coincide (SL(3,q), PSL(3,q), coset actions of index 11–20, a splitting of G_{W₂}); explain why τ acts trivially on SL(2) characters. |
| `coverage` | Exact closures: coverage and partner bounds (computation + algorithms) | (1) Measure and close the coverage gap: rerun F₃ bwl 21 at L 30, or run the coverage test plus iteration on all components in chunks, and report whether any new state ends outside D. (2) Find a correct partner bound for C′(1/6) frozen words (annular diagrams; the data fit L + ⌊\|W\|/2⌋) or a proved conjugator bound for free-by-cyclic G_W (84 % of classes), and rerun closures with per-class exact caps. (3) Push V20b to bwl 26 and E562 to bwl 32 with the automatic pipeline (closure → infinite-stabiliser decision → separation → checker → hub classification). |
| `uniform` | Uniform separation families, next shapes (Lean-first) | (1) The 115-case shape x^K y⁻¹x⁻¹y⁻¹xy x^{−(K−1)} y² and the 65-, 47-, 46- and 45-case shapes: extract the partner families as functions of K, search k-uniform models (`round37_uniform_msearch.c`), prove them with Lemma L. (2) A general Lean lemma for "local permutation + shift on ZMod n", so that each model becomes a Lean theorem. (3) P(m, ε) against P(m′, ε′) for all m (classification by m mod 30); a conjugacy with frames outside D would be an elimination. |
| `census` | C1 and the bridges of E(n) | (1) Decide C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴): extend the compiled scanner (centraliser-orbit reduction, 32-bit points) to HN, Ly, O'N, J4 and the smallest Lie-type groups with 7·11 dividing the order (PSL(4,11), G₂(11), PSL(6,3), PSU(7,2), …); a trivial group is a new candidate. (2) Prove that the frozen families of B_n have all torus partners in D·{f₀, f₁} for every n, and give an explicit n-shift map for the closures (n ≥ 9). (3) Theorem E via ⟨b^m⟩ ⊴ L for some m = 2^i5^j. |
| `stable` | Low-twist search with exact scores, the calibration gap, three colours (stable route) | (1) Use the index-3 score S₃ (Proposition 1.4) plus a twist penalty as an anneal energy from V22's tw = 2 and E562's tw = 4 members; possibly free members of B³'s class sit at tw ≤ 5. (2) Decide the 19 GAP-undecided B³ tw = 3 classes (S₅ and PSL(2,7) counts, Lemma 1.1 at degree 5–8, or a Tietze proof of freeness) and finish the cap-5 calibration. (3) King's tv~_{3,1} modulo BE on B³'s tw = 1, 2 classes and on the candidates: a functional constant on B³ and not blind would be the first candidate 3-deformation invariant from this family. |

## Tools now available

Everything listed in the [Round 37 plan](round-37-plan.md), plus the following.
- Lean: `lean/ACResearch/Round37/{UniformW2, CensusC2, BridgePlateau, BridgeBFU, StableCount}.lean`.
- Engines:
  - `experiments/round37_exact_open.cpp` (Round 36 closure plus `--infstab`, node-cap reporting, `--famnew`, `--node`, `--fconnect`), `round37_exact_{infstab, infstab_check, census, coverage, coverage_iterate, sep}.py`, `round37_exact_{run, sep_pipeline, infstab_pipeline}.sh`;
  - `experiments/round37_bridge_*` (slice dump, (TW) check, growth, exact λ, path check, W₂ trace ideal);
  - `experiments/round37_uniform_{classify.py, msearch.c, models.py, modelcheck.g, w2cases.py}` (case classification, model search, models, GAP model check);
  - `experiments/round37_census_{scan.c, tc.c, invscreen.g, pgl3char3.py, open.cpp, eshift.py, bnopen.py, c2cert.py}` (compiled involution scanner, Felsch/HLT enumerator, involution screens, the PGL(3) reduction in characteristic 3, E(n) closures and the n-shift comparison, the C2 certificate);
  - `experiments/round37_stable_{exact.cpp, certcheck.py, nfscan.py, nflattice.py, nfpoint.py}`.
- Data: `results/round37_*`, `certificates/round37_*`.
