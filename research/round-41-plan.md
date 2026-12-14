# Research round 41 plan

2026-12-14. This is the eighteenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 40 synthesis](round-40.md).

## What Round 40 settled

- **(TW∞) is false; the route to statement (a) now runs through (TW∞_fam)** ([twcase](round-40-twcase.md)).
  - Proposition C (core in Lean): t is a second base-type partner iff c_P ~ ψ⁻¹(c_{P′})^{±1} in Q_t = ⟨x, y | x^P y², t⟩.
  - An explicit Whitehead-minimal base partner of length 658 has frames differing by F = (5, −2, 7, −3) ∉ D. Its two families differ, so it eliminates nothing.
  - Proposition 6.3′: (TW∞_fam) ∧ (K_adj) ⇒ (a); a counterexample to (TW∞_fam) would be an element of Ŝ ∖ D.
  - The census |t| ≤ 24 has 48 coincidences. Residue covers cannot prove (TW∞) case 1 (profinite obstruction), but they can treat (TW∞_fam) one t at a time.
  - Lemma H separates 769 of the 814 open (K_adj) pairs; 45 pairs remain.
- **Theorem 3** ([exact](round-40-exact.md)): under P3 the exact partner cap is max(|s|, |s′|) + E\* with E\* ≤ 4m − 1 (arithmetic in Lean). Exact shares rise to 32.5 % (F₃ bwl 21) and 19.4 % (V20b bwl 25); every scanned pair is SAME; the undirected reruns of V20a, V20c and U₁₈ᵃ match the directed runs; all 299 FAMOPEN cases are certified.
- **Collapse** ([kfree](round-40-kfree.md)): Theorem S1 (both shape-1 questions) and Q54 are in Lean for every K. 115 of the 120 questions are separated for every K ≥ 2. Open: the SL(2)-blind Q8, Q9, Q85, Q107 (75 of 96 pairs with K ≤ 25 have PERM lines) and Q76 at K = 2.
- **E(n)** ([en](round-40-en.md)): Round 37's closures had skipped spawns at a 120-letter cap; the corrected closures (cap 2000) and the undirected closures of E(5)–E(17) have nothing outside D. B_n's frozen families are determined for every n ≥ 9 (symbolic, uniform in n). σ_n maps the closures onto each other for n = 9…16. C1 type (4,4,10) is excluded in every characteristic; types (4,6,8) and (6,4,8) fail in characteristic 0.
- **Stable route** ([stable](round-40-stable.md)): all special polyhedra with V ≤ 5 are enumerated; Conjecture 4.1 holds for V ≤ 5 (1,931 certificates); every class with tw ≤ 4 in R107's walk carries a non-freeness certificate. 2,379 contractible V = 5 classes lie outside B³'s cap-6 component.

## Round 41 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `twfam` | (TW∞_fam) on the coincidence sets, a \|t\| bound, the last (K_adj) pairs (theory + certified tests) | (1) For each of the 48 coincidences t, decide (TW∞_fam) on W_t: find w ∈ W_t with t ~ T^{±1} in G_w (an element of Ŝ ∖ D, which must become a full certificate), or exclude all of W_t by one finite quotient per t. (2) A structural criterion for coincidences and a \|t\| bound for second partners of Whitehead-minimal base partners, which would make (TW∞_fam) a finite list. (3) The 45 open (K_adj) pairs (depth-2 holonomy layers, base actions of degree 9–12, PSL(2,q)); then the base classes of V20b and V22. |
| `exact` | Exact families everywhere and larger closures (computation + algorithms + proofs) | (1) Make the remaining P3 lines of F₃ bwl 21 and V20b bwl 25/26 exact; try to prove that the excess is 0 on P3 partners (E\* = 2m for brick walls), which would make the caps L-independent. (2) Proved caps for C(7) and other non-P3 classes via bounded annular diagrams (one tested class needs excess 3), each validated by a falsification test. (3) V20b to bwl 27–28 and V22 beyond bwl 24 undirected, separating every cross-family case with checker-verifiable certificates. |
| `kfree` | The last collapse questions and K-free separation proofs (theory + exact computation + Lean) | (1) Q76 at K = 2: separate it (larger actions, PSL(2,q), SL(3), homological invariants) or certify a conjugacy. (2) Q8, Q9, Q85, Q107: prove the trace identity behind SL(2)-blindness and find a separator uniform in K (SL(3) or SU(2,1) curves, families of quotients, a profinite argument), in Lean where feasible. (3) Lean ports of shape 7, U and S2 (and the arcs if possible); classify the 433 NEWTEMP and 1,059 NOSHAPE cases of Question 3. |
| `en` | E(n) closures and the C1 / Levelt route (computation + representation theory + proofs) | (1) Justify the family test at L + 2 or build a two-parameter symbolic engine; run the symbolic engine on the whole closure to prove σ-stability for all n ≥ 9 (or find where it fails, which would be an elimination candidate). (2) C1 types (4,6,8) and (6,4,8) in every characteristic ℓ, their 6,160 degenerate data, and type (4,4,8). (3) H₄ beyond the current bound. |
| `stable` | Stable route through special polyhedra (census + invariants + proofs) | (1) The 2,379 contractible V = 5 classes outside B³'s cap-6 component: BFS at caps 6–7, the battery, the prover, twisted ones first; any class that stays separate is a new stable-AC candidate. (2) R107's Γ₂ (or another invariant beyond A₅ counts) and how the N and L̃ moves act on it. (3) Conjecture 4.1 via superadditivity or another structural route, and the V = 6 all-twisted census. |

## Tools now available

Everything listed in the [Round 40 plan](round-40-plan.md), plus the following.
- Lean: `lean/ACResearch/Round40/{TwCaseCoin, ExactCaps, KFreeS1, KFreeS1C2, KFreeQ54}.lean`.
- Engines:
  - `experiments/round40_twcase_{coin, coingap, witness, wpartners, sigma, gamma0, sigcount}.py` and `round40_twcase_hol.c` (holonomy-layer separator);
  - `experiments/round40_exact_open.cpp` (`--pieceinfo`, `--p3scan`, `--p3exact`, `--thm3check`, `--ballcheck`), `round40_exact_{p3caps, coverperm, stagecheck}.py`, `round40_exact_{process, runs}.sh`;
  - `experiments/round40_kfree_*` (arc solver and replay with `--kmode`, `s7.py`, `s7check.py`, `permsep.py`, `classify.py`, the Lean generators `s1lean.py`, `q54lean.py`);
  - `experiments/round40_en_*` (`open.cpp`, `run.sh`, the symbolic engine `bnsym.py`, `bnball.py`, `shift.py`, `pgl4modp.py`, `pgl4rigid.py`, `pgl4hyp.py`, `h4sub.g`, `h4psub.g`);
  - `experiments/round40_stable_{enum, a5, bruteval}.cpp`, `round40_stable_{lookahead, census_gap, corecount, cellstats}.py`, `round40_stable_runs.sh`;
  - `experiments/round40_coord_r107cover.py` (coverage check of R107's walk).
- Data: `results/round40_*`, `certificates/round40_*`.
