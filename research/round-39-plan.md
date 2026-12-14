# Research round 39 plan

2026-12-14. This is the sixteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 38 synthesis](round-38.md).

## What Round 38 settled

- **Chirality.**
  - Frozen moves are not symmetric, so the closures of Rounds 33–37 searched a directed graph. The undirected search is exact for C′(1/6) frozen words (Theorem 1′), and the undirected F₃ bwl 21 closure adds 39 states, all ending in D ([coverage](round-38-coverage.md)).
  - W₂'s two families are distinct. (TW∞) is reformulated in Lean; a frame test on 14,917 classes has 0 violations; a certified (K_adj) test leaves one candidate pair open ([twinf](round-38-twinf.md)).
  - A Lean locality lemma closes the largest recurring shape for every K, and the W2_k partner families collapse to P(a,+)^{±1} by free-group identities (Lean). An identity that pairs two partners on frames outside D would be an elimination ([uniform](round-38-uniform.md)).
  - C1 survives randomized screens of nine large groups; σ_n maps B_n to B_{n+1}; L is not virtually cyclic ([census](round-38-census.md)).
- **Stable route.** Freeness and non-freeness of Γ(P) are both certified line by line, and the battery is exact on B³ at caps 4–5 ([stable](round-38-stable.md)).

## Round 39 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `kadj` | (K_adj) and (TW∞) (theory + certified tests) | (1) Decide the open pair: is ⟨XXXXYYxYXyyyXyyyXYxxxxy, XXXyxxy⟩ trivial, and is u = XXXyxxy conjugate to XXXXyxxxy^{±1} in G_W? (2) Extend the certified (K_adj) test to all 794 candidates and all 14,917 classes, with the undirected frozen search. (3) Prove (TW∞) in the Dehn-twist case (no base partner has a Dehn-twist symmetry) and a bound on \|t\| in minimal frames (≤ 17 observed), which would make L(c₀) effective. |
| `undirected` | Exact families beyond C′(1/6), undirected reruns (computation + algorithms) | (1) A partner bound for C′(1/4)–T(4) frozen words (52,406 of F₃ bwl 21's non-C′(1/6) lines meet the C′(1/4) piece condition) or a conjugator-length bound for free-by-cyclic G_W; descent of long start words. (2) Make the family test's `frozen_connect` undirected. (3) Rerun V20b, V22 and E562 closures undirected at their Round 36–37 bounds, then push V20b to bwl 26 and E562 to bwl 32; separate every case with checker-verifiable certificates. |
| `collapse` | Family collapse by free-group identities; uniform separation of the remaining shapes | (1) For each recurring shape (93 multi-K shapes), mine identities u = W·g v g⁻¹ (free-group, K-uniform) between partner templates, as `P_identity` does for W2_k; prove them in Lean. A collapse that pairs two partners whose frames differ by an element outside D is an elimination and needs a full certificate. (2) Test the U1 group (shift + 3-cycle, degree 2K+1) in every frame y = x^c·τ against all multi-K shapes and port hits to Lean with `sep_of_local`. (3) Shapes 1 and 2 (259 cases): SL(2,p) traces per K; P(m) vs P(m+30) on W2_k uniformly in k. |
| `census` | L, B_n and C1 | (1) Prove b¹⁰ = 1, or b¹⁰ central, in L = ⟨a, b \| a², u⁵, v²⟩ by Knuth–Bendix or rewriting (install the GAP package kbmag if the network allows; otherwise an own implementation); with Round 37 §3 this gives the triviality half of Theorem E. (2) Prove that the closure moves of E(n) commute with σ_n when every x-run is ≤ 4 or ≥ n − 4: a B_n bridge lemma for all n ≥ 9. (3) C1 for every PSL(4,q), PSp(4,q), PSU(4,q) at once by a PGL(4) character-variety computation. (4) If time permits: the order of q in H₄ = ⟨p, q \| p²qp⁻² = q², (p⁻¹q)⁴⟩ (levels, not run since Round 35). |
| `stable` | Residual-energy search and the standard final test (stable route) | (1) Use the prover's residual (total relator length after greedy simplification; 0 iff freeness is certified) as the search energy at every twist, starting from V22's tw = 2 members (regenerate them) and C4's, R107's and R137's lowest-score classes. (2) Apply the standard final test (battery with S₄ to k ≤ 6, then the prover, then GAP and Whitehead) to every low-twist member met. A certified free member makes its candidate stably AC-trivial (not a disproof); a persistent residual is a bound. (3) Explain the thinning of B³'s free members with twist (none of 1,198 tw = 6 classes at cap 5 is free): is there a twist bound for free members of a class? |

## Tools now available

Everything listed in the [Round 38 plan](round-38-plan.md), plus the following.
- Lean: `lean/ACResearch/Round38/{TwInf, UniformLocal, UniformShape0, UniformW2Conj, UniformW2SL2}.lean`.
- Engines:
  - `experiments/round38_coverage_open.cpp` (undirected frozen search `--symbfs`, `--symballs`, `--famballs2`, C′(1/6) exact caps `--c16exact`), `round38_coverage_{run, validate, scanfollow}.sh`, `round38_coverage_{sigcompare, symscan}.py`;
  - `experiments/round38_twinf_*` (partners, frame test `twrun`, infinite-stabiliser scan, (K_adj) sampling and separation, frozen BFS, W₂ structure and characters);
  - `experiments/round38_uniform_{classify, models, shape0, cover, certs, verify0, w2m, sl2m}.py`, `round38_uniform_msearch.c`;
  - `experiments/round38_census_{mscan.c, eshift2.py, bnshift.py, Lquot.g, Lkernel.g, Linf.g, Lrs.py, Lorder.g, Lnq.g}`;
  - `experiments/round38_stable_{freeproof.py, freecheck.py, gapfree.g, whitehead.py, low.cpp, residual.py, tv3.py}`.
- Data: `results/round38_*`, `certificates/round38_*`.
