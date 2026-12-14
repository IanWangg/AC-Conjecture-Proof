# Research round 40 plan

2026-12-14. This is the seventeenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 39 synthesis](round-39.md).

## What Round 39 settled

- **Theorem E** is a Lean theorem: E(n) presents the trivial group iff 5 ∤ 2n − 1, so every such E(n) is a candidate with the order-12 local group ([census](round-39-census.md)).
- **(K_adj) and (TW∞).**
  - Round 38's open (K_adj) pair is separated (Lean); metabelian quotients can never separate (K_adj) pairs (Lemma M).
  - 139,878 of 140,692 class pairs are separated by certificates; 814 are open.
  - E562's base partners have no Dehn-twist symmetry (Theorem TW) ([kadj](round-39-kadj.md)).
- **Closures.**
  - The family test is undirected. V22, V20b and E562 were rerun undirected with nothing outside D.
  - V20b closes at bwl 26; E562 closes at bwl 32, except for 134 long spawns.
  - Round 38's exact cap holds under the three-piece condition P3 (Theorem 2) ([undirected](round-39-undirected.md)).
- **Collapse.** 241 K-uniform identities (Lean) reduce the 93 recurring shapes to 226 questions. Shapes 1, 2 and W2_k are separated for every K by explicit SL(2) curves (proved, not in Lean); 120 questions remain ([collapse](round-39-collapse.md)).
- **Stable route.**
  - No candidate member is free in about 1.2 million walk classes and 426,002 final-test members.
  - Free members of B³'s class satisfy tw ≤ V at caps 4–6.
  - Conjecture 4.1, that all-twisted members are never free, is open ([stable](round-39-stable.md)).

## Round 40 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twcase` | (TW∞) case 1, a \|t\| bound, and the open (K_adj) pairs (theory + certified tests) | (1) (TW∞) case 1: two base partners (or two transporters of one base partner) whose frames differ outside D, with finite stabiliser. Reduce it, as Proposition T did for twists, to explicit families of subgroups or elements of the torus-knot groups, and exclude them by residue-class covers of finite quotients. Alternatively, find a counterexample, which would be an element of Ŝ outside D and must become a full certificate. (2) A bound on \|t\| for the torus partners of Whitehead-minimal base partners, e.g. by peak reduction in the ℤ/P ∗ ℤ/2 normal form, which would make L(c₀) effective. (3) The 814 open (K_adj) pairs: a fast non-metabelian separator (p-layers and hyperplane layers over A_n or PSL(2,q) images, in C). Then run the (K_adj) test on the base classes of V20b and V22. |
| `exact` | Exact families at scale and larger closures (computation + algorithms) | (1) Make the P3 caps usable: a per-class excess from the longest products of 2, 3 and 4 pieces (sharpening E(W) = max(2m, 10m − \|W\|, 16m − 2\|W\|)), and a packed ball enumerator, so that P3 component lines are exact inside the closures. (2) Rerun V20a, V20c and U₁₈ᵃ undirected at their Round 36–37 bounds. (3) Push V20b to bwl 27 (or 28), and E562 to bwl 34 with the 120-letter spawn cap removed (descent first), separating every cross-family case with checker-verifiable certificates. (4) If time permits: bounded annular diagrams for non-P3 families. |
| `kfree` | The remaining 120 collapse questions and Lean ports of U, S1, S2 (Lean-first) | (1) Apply the K-free curve method of Theorems S1 and S2 to the 63 framed and 57 unframed open questions: eliminate to a plane curve with a rational formula for B, solve the angle condition φ = Kθ by a sign change, and show the traces differ by interval arithmetic or a resultant. (2) Port Theorems U, S1 and S2 to Lean: ideal memberships by `linear_combination` with Singular's coefficients, the cyclotomic step, and the intermediate value theorem from Mathlib. Alternatively, give finite-field versions with `decide`-checkable certificates for the real K. (3) Classify the cross-family cases of new closures (V20b bwl 26) into the 247 components. A pair inside one component with frames outside D is an elimination candidate with a Lean conjugacy. |
| `en` | The E(n) family uniformly in n | (1) Since every E(n) with 5 ∤ 2n − 1 is now a candidate, prove the B_n bridge lemma for all n ≥ 9: σ_n commutes with the closure moves on words whose x-runs are ≤ 4 or ≥ n − 4. Rerun the E(5)–E(12) closures undirected, with the spawn cap removed. (2) C1 in PGL(4): the character-variety computation for T1 = ⟨a, c \| a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩. (3) Levels: generalise `rsproof.py` and search finite-index subgroups of H₄ and H₄′ for a visible power of q. |
| `stable` | Conjecture 4.1 and the residual floor (stable route) | (1) Prove or refute Conjecture 4.1 (all cells twisted ⇒ Γ not free; equivalently, ♮^k cone(RP²) has no special spine with k − 1 vertices), e.g. via the branched double cover P̃ (2V vertices, V + 1 cells, each rotated by the deck involution). Extend the evidence to all contractible special polyhedra with V ≤ 5. (2) Extract the relator cores on which the greedy prover stalls for the candidates; look for a feature that is constant along walks (a candidate stable invariant), calibrated on B³'s 313 free classes with positive residual. (3) Finish R107's final test (about 113,000 untested classes; the A₅ stage). |

## Tools now available

Everything listed in the [Round 39 plan](round-39-plan.md), plus the following.
- Lean: `lean/ACResearch/Round39/{CensusB10, CensusB5, CensusUB2, CensusThmE, CollapseIds, CollapseModels, CollapseW2SL2, KadjOpen, KadjTwist, UndirT4}.lean`.
- Engines:
  - `experiments/round39_undirected_open.cpp` (closure with `--symconnect`, `--descend`, `--symbfs`, `--c16exact`, `--e1prime`, `--famballs2`, `--conncheck`), `round39_undirected_{run, process}.sh`, `round39_undirected_{t4, p3}.py`;
  - `experiments/round39_kadj_*` (degree-30 action, `permsep.c`, `permbt.c`, `sl2sep.c`, `symbfs.cpp`, `twist.py`, `hardgap*.g`, `assemble.py`);
  - `experiments/round39_collapse_*` (identity mining `mine.py`, models, `sl2res.c`, `w2sl2.c`, the Singular families `w2fam`, `w2kfree`, `s1family`, `s2family`, checks `s1check.py`, `s2verify.py`, `w2uniform.py`, `kfreenum.py`);
  - `experiments/round39_census_{rsproof, bderiv, bcheck, b10lean}.py` (certified identities in finite-index subgroups, straight-line certificates, Lean generation);
  - `experiments/round39_stable_resid.cpp` (residual engine, walks, `bfs`), `round39_stable_{runs, final}.sh`, `round39_stable_pick.py`.
- Data: `results/round39_*`, `certificates/round39_*`.
