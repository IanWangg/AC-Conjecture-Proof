# Research round 33 plan

2026-12-13. This is the tenth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 32 synthesis](round-32.md).

## What Round 32 settled

- **Chirality.**
  - Exact SL₂ traces refute every open family-length-1 question: the F₃ question has the answer *no* (Lean), and every family-length-1 candidate of F₃ and F₅ inside the caps is refuted (Lean). Many separations differ only by the central sign (Lemma 1.1).
  - Family length 2 is closed at the stated bounds for U₁₈ᵃ (1412/1412), V20a and V20c. 63 candidates are open: V20b 25, V22 15, F₃ 23, listed with both halves in `results/round33_coord_open_fl2.txt`. Their frozen relators are Baumslag–Solitar-like; SL₂ traces do not separate them, and a genuine conjugacy is always SL₂-blind.
  - A family-length-3 option exists (validated on E59 only; E72's bridge not reached at the caps used). U₁₈ᵃ and V20a have no family-length-3 candidate left at small bounds.
  - E977 = (x⁶YX³Y, x¹⁰Y⁷) has a certified escape with no consecutive torus family up to cap 41: the type-set heuristic fails. Its escape is the monodromy of a 19-step cycle through non-torus states (certificate states 90–176). Round 28 Theorem 1.1 still forces any escape of U₁₈ᵃ, V20a to import a reflection.
  - E72's escape uses a second T(2,3) relator reached through a fake T(2,5) family (a relator presenting a torus knot group without being Aut-equivalent to a torus word). Possible fake-torus neighbours exist for V20b (base+8) and U₁₈ᵃ (base+12), undecided. E562 (T(2,5)+T(2,7), order 12) is a new trivial-group class with no escape to cap 42.
- **Quotients of AK(3).** No closure. Level 3 of L24_53: the best witnesses A, B (recursion a_{i+2} = (a_i⁻¹a_{i+1})³) have no finite image in any group tried; nilpotent quotients can never decide such witnesses (Proposition N).
- **Stable route.** Ver₁₇⁺, Ver₁₉⁺ = B³ on C4; R107's certified spine reduced to 10 vertices; group type and other small fusion data proved blind; no new pure-null solution in rank ≤ 5.

## Round 33 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `collins` | Deciding SL₂-blind conjugacy in one-relator groups (theory + implementation) | Build a decision procedure (Magnus–Moldavanskii HNN splitting, Collins' criterion, Britton reduction, iterated to the base groups) for "u ~ t^{±1} in ⟨x,y \| W⟩", calibrate it on the known Baumslag–Solitar-type conjugacies of E59/E120, and decide the 63 open family-length-2 candidates. A candidate with both halves conjugate and frame ratio outside D, turned into a certified bridge, eliminates V20b, V22 or F₃. |
| `e977` | E977's mechanism, fake-torus relators, and E562 (theory + computation) | Find where E977's frame change happens and whether the mechanism is uniform in a parameter; test its entry against the base families of U₁₈ᵃ, V20a, V20b, V20c, V22. Decide whether the fake-torus neighbours of V20b and U₁₈ᵃ present torus knot groups, and whether their hidden reflections leave D. Run the chirality battery on E562. |
| `bridge4` | Validated and scaled bridge tests (computation) | Re-find E72's family-length-3 bridge (teleport seeds at caps 27–28) and run E334, so that "no family-length-3 bridge" statements rest on more than E59. Move exact SL₂ traces and low-index representations into the C++ filter, then run U₁₈ᵃ at partner length 20, V20a at 21–22, V20b at 21, F₃ at ≥ 17, and family length 3 for V20b, V22, F₃. Any chain with frame outside D becomes a certificate. |
| `levels` | Level 3 of L24_53 by rewriting, and a fresh obstruction attempt | Decide whether M₃(A) or M₃(B) is cyclic: an own Knuth–Bendix / coset enumeration with lookahead, SL(3,q) and PSU(3,q) character varieties, or a proof that the recursion group is infinite and non-trivial (which kills the witness). A cyclic one closes level 3 of L24_53 in Lean. Then look for any (R, m) with a genuine obstruction. |
| `stable` | Matveev descent and new state sums (stable route) | Push the descent below R107's 10 vertices and from C4, search outward from B³ spines to meet them, and run the descent on R137, U₁₈ᵃ, V20a/b/c, V22, F₈. Decide the three open five-label charts and extend the census beyond rank 5 or to non-commutative rings, evaluating anything new on C4 and the 10-vertex R107 spine. A path to B³ eliminates a candidate (stably); a separating state sum disproves stable AC. |

## Tools now available

Everything listed in the [Round 32 plan](round-32-plan.md), plus the following.
- Lean: `lean/ACResearch/Round32/ConjSL2.lean` (`not_isConj_of_trace`), `ConjF3.lean`, `ConjF3SL2.lean`, `ConjF3c30.lean`, `ConjF5.lean`, `ConjU18a.lean` (generated certificate files), `Mech2Subst.lean`, `Mech2Collapse.lean`.
- Engines:
  - `experiments/round32_conj_{sl2sep.cpp, sl2check.py, sl2check.g, sl2lean.py, sl2var.py, dpstream.py}` (exact SL₂ separator, checkers, Lean generator, streaming Lemma-D candidate generator);
  - `experiments/round32_bridge3_{fl2.cpp, sl2sep.cpp, sl2check.py, halves.py, frozen.cpp, toconj.py}` (family-length-2/3 engine, halves bookkeeping, frozen-path search);
  - `experiments/round32_mech2_*` (anatomy, reflection verification, key tests S and F, census filter, generalised hubs, escape components);
  - `experiments/round32_levels_*` (cokernel census, PGL(2) batch and integer bases, low-index and almost-simple searches);
  - `experiments/round32_stable_*` (Matveev moves, descent, path checks, re-certification, Ver_p⁺ evaluation, fusion-ring census, five-label charts).
- Data: `results/round33_coord_open_fl2.txt` (the 63 open candidates, both halves); `results/round32_stable_spines_R107small.json` (certified 10-vertex R107 spine); `certificates/round32_mech2_e977_escape_0*.json`.
