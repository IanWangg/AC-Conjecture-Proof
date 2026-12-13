# Research round 31 plan

2026-12-13. This is the eighth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 30 synthesis](round-30.md).

## What Round 30 settled

- **Chirality.**
  - Conjecture B as a uniform closed-search bound is very likely false. Six more order-4 survivors and G₇ have certified bridge escapes (31 survivors remain). Along G_k and H_k the bridge height K grows with the T(2,n) type, up to K = 18. The proved skeleton escape of W₄ is invisible to a closed search 16 levels above its base.
  - The only feature in the data that separates every escaping class from U₁₈ᵃ and V20a is a T(2,3) family or a torus family T(p,q) with p, q ≥ 3. Of 63 classes with only T(2,·) families, escapes are known exactly for the 12 with a T(2,3) family; the 51 of type T(2,m)+T(2,m′), m, m′ ≥ 5 (like U₁₈ᵃ, V20a) are clean to K_closed 10–22. E72 and E436 show that a bridge can be based at a T(2,3) family.
  - New exact tools: the family teleport (Theorem T; Lemmas K and P in Lean) and Lemma D for bridges of family length 1. Teleport closures find no frame outside D for U₁₈ᵃ (cap 30), V20a (cap 32), V20b, V20c, V22 (cap 28). All family-length-1 candidates of U₁₈ᵃ and V20c are refuted, but E59 has none either: the shortest bridge of E59 has family length 2.
  - F_c (c ∈ {3, 5, 6, 8, 9, 11, 12}): no T(m ≥ 3,·) junctions; the torus skeleton is complete and inside D₆; only bridges remain. C4: all T(m ≥ 3,·) junctions are listed (44 partner pairs, all m = 5, frames in D₆).
- **Quotients of AK(3).** Level 3 for L20_5 and L22_3 and levels 2–3 for L24_6 and L24_14 are Lean theorems. The L3 witnesses cannot close levels divisible by 5 or 6 (non-cyclic M₅, M₆).
- **Null sectors.** Round 29's twisted component is a grading twist of Fib5 ⊠ VecZ2; grading twists preserve all state sums; on contractible polyhedra every known pure-null component reduces to Fib5 or Ver₇⁺, which equal B³ on all tested AC-relevant polyhedra (FM spines of AK(1)–AK(10), 228 trefoil+disc polyhedra, 200 random ones).

## Round 31 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `bridge2` | Family-length-2 bridges and the B′ search (computation) | Decide whether U₁₈ᵃ or V20a has a bridge of family length 2 (the length of E59's shortest bridge) within stated bounds. Build a C++ test that pairs teleport seeds through a middle state, filters with non-abelian finite quotients, and certifies hits. Calibrate on E59, E120, E209, E363 (G_k), E72, E117, E301. Run a B′ search where moves inside a frozen family are free. A certified bridge with a frame outside D eliminates a candidate. |
| `hubs` | Hub families and the type-set mechanism (theory) | Prove Ŝ(G_k) infinite for all k by a uniform bridge, as R27 did for W_m. Determine which torus relators can be partners of a hub x^a y x^{−(a−1)} y^{−b}, by one-relator (amalgam / HNN / Britton) methods. Decide whether hub families next to the T(2,P) families of U₁₈ᵃ and V20a can change the frame. Explain or refute the type-set observation (escapes need a T(2,3) family or a T(p,q) family, p, q ≥ 3), by proof or by scanning a larger census of T(2,m)+T(2,m′) classes (m, m′ ≥ 5). A proof that T(2,·)-adjacent hub chains preserve D would seed the bridge lemma. |
| `levels` | Tower levels: level 5, side-B searches, structural cokernels | Close level 5 for L20_5 and L22_3 with new witnesses. Run side-B-only searches for L22_2, L22_4, L22_5 at m = 3 and L24_53 at m = 2, and test every hit's cokernel. Classify witnesses whose Reidemeister–Schreier recursion forces a nilpotent or Euclidean frame group (cyclic M_m without coset enumeration), looking for a uniform-in-m mechanism. Any obstruction needs a complete proof. |
| `family` | Bridges for the D₆ family and C4 (L2) | Run teleport-seeded closed searches for F₃ = R107 and F₅ = V20b (and F₆, F₈), the only open layer for them. Prove the A-half of (E_c) and the absence of F-slope T(m ≥ 3) solutions for all c. Prove the C4 chain T(2,n) ↔ T(5,k) closes with frames in {I, R_A}. |
| `spines` | Special spines of the chirality candidates and the BQ law (stable route) | Build special spines of C4, U₁₈ᵃ, V20a, F(4,1,c+1,c) and AK(3) variants (double mapping cylinder model with the P-fold line resolved). Evaluate Fib5 and Ver_p⁺ (p = 7, 11, 13) against B³; by Round 30 Cor. 1.7 nothing else is needed for the known pure-null components. Attack the Bobtcheva–Quinn law for Fib5 and Ver_p⁺ (gap G1) and Conjecture 2.5_AC. A state sum separating a contractible special polyhedron from B³ disproves stable AC. |

## Tools now available

Everything listed in the [Round 30 plan](round-30-plan.md), plus the following.
- Lean: `lean/ACResearch/Round30/BridgeLemmaKey.lean` (Lemmas K, P), `LevelsDeriv.lean` (derivation checker), `LevelsL3.lean` (Theorem L3), `LevelsL24.lean` (`level_of_witness`, L24_6/L24_14 levels 2–3) and six certificate files.
- Engines:
  - `experiments/round30_bridgelemma_famenum.cpp` (exact family teleport), `round30_bridgelemma_{doublepartner,separate,sepcheck,hubfam,frozenbfs,adjacency,shapes,seedshapes,bscheck}.py`, `round30_bridgelemma_pipeline.sh`;
  - `experiments/round30_conjb_{scan,certify,census,classes,pathlen,tables,summarize}.py`, `round30_conjb_junc.cpp`;
  - `experiments/round30_levels_deriv.py` (proof-producing Todd–Coxeter), `round30_levels_*`;
  - `experiments/round30_family_tmsol.py` (exact T(m ≥ 3,·) enumerator with cusp-class lifting), `round30_family_*`;
  - `experiments/round30_nullsector_*` (grading twists, second evaluator, FM spines).
- Certificates: `certificates/round30_conjb_*` (11 escapes), `certificates/round30_bridgelemma_sep_*`, `certificates/round30_levels_*`.
