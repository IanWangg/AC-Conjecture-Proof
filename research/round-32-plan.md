# Research round 32 plan

2026-12-13. This is the ninth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 31 synthesis](round-31.md).

## What Round 31 settled

- **Chirality.**
  - τ: x ↦ xY, y ↦ YxY stabilises (x^kYX^{k−1}Y, (xY)^jY^{j+1}) for all k, j (Lean), so Ŝ(G_k), Ŝ(H_k) are infinite; E273 and E438 belong to this family and are eliminated (29 order-4 survivors remain). The mechanism (two central twists, two hub collapses) is proved not to apply to U₁₈ᵃ and V20a.
  - In the Round 30 census every escaping class has a consecutive torus family T(p,p+1); no class without one has a known escape. Ten escaping classes have no collapse state. Four of them (E23, E115, E228, E279) are AC-trivial, and the F(a,a−3,2,1) escapes (a = 10–13) are skeleton escapes through hidden reflections of their T(2,3) family (Round 30); the certified bridges of E72 and E334 need a second mechanism.
  - Family length 2: an exact test finds the G₃–G₅ bridges. V20a has no chain with a frame outside D within its bounds. For U₁₈ᵃ at partner length 18, 563 of 1412 candidates are refuted, 26 have a first half that no representation of index ≤ 11 separates, and 823 are untested.
  - (E_c) holds for all c ≥ 3; for c ≢ 1 (mod 3), Ŝ(F_c) is finite iff no bridge escapes. F₃ = R107 is closed at cap 32 inside D₆. Its family-length-1 bridges are refuted except one question: is x⁴yX³y conjugate to (x⁴YX³Y)^{±1} in ⟨x,y | XXXYxxxYXyyxYXXXYxxxy⟩? A positive answer eliminates F₃.
- **Quotients of AK(3).** Level 2 of L24_53 and level 3 of L22_2, L22_4, L22_5 are Lean theorems; levels 2–3 are closed for every listed orbit except level 3 of L24_53. Every closure so far is an instance of criterion S2 (finite p-group frame), which does not reach m = 4.
- **Stable route.** Certified special spines of C4 (8 vertices), R107 (12), R137, U₁₈ᵃ, V20a, V20b, V20c, V22, F₈ all give Fib5 = 2 and Ver₇⁺ = 1, the B³ values. Gap G1 (the Bobtcheva–Quinn law for Fib5 and Ver_p⁺) is reduced to a local identity (L_p).

## Round 32 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `conj` | One-relator conjugacy questions that block eliminations (theory + exact computation) | Decide the F₃ question above (Magnus–Moldavanskii HNN splitting with Collins' criterion, Britton's lemma, SL₂ character-variety points over finite fields and number fields, own Knuth–Bendix). A conjugator eliminates F₃ = R107 after a certified bridge; non-conjugacy closes family length 1 for F₃. Decide the 26 U₁₈ᵃ first halves that index ≤ 11 does not separate; any first half that connects must be followed by its second half, and a full chain with frame outside D eliminates U₁₈ᵃ. |
| `bridge3` | Bridges of family length 2 and 3 for U₁₈ᵃ, V20b, V20c, V22, F₃ (computation) | Finish the 823 untested U₁₈ᵃ candidates at partner length 18 (SL₂(F_p) traces, low-index representations of index 12–14), push U₁₈ᵃ and V20a to partner length 20–22 with higher teleport caps, run V20b, V20c, V22 and F₃. Extend the test to family length 3 (two middle states), calibrated on E120's Round 30 chain. Any chain with a frame outside D must become a full certificate. |
| `mech2` | The second escape mechanism and the type-set heuristic (theory + census) | Find the bridge mechanism of the two certified bridges without collapse states (E72, E334, from their certificates), prove it uniformly where possible (as τ for G_k), and test whether it can start at U₁₈ᵃ, V20a, V20b, V20c, V22. Build the collapse graph of generalised hubs. Test "no consecutive torus family ⇒ no escape" on a larger census of T(2,m)+T(2,m′) classes (length > 24). An escape in a class without a consecutive family refutes the heuristic; a mechanism reaching a candidate eliminates it. |
| `levels` | Tower level 3 of L24_53, level 4, and obstructions | Close level 3 of L24_53 (larger v-lists, A-side flips, larger coset enumerations), or find the reason it resists. At m = 4: decide the S1 recursions (y_N = 1 in the frame truncations) with nilpotent quotients (GAP `nq`, now installed), rewriting, or coset enumeration of ⟨y_N⟩; finish the variety test of the L22_5 witness at m = 4, 5. Any obstruction needs a complete proof. |
| `stable` | New state sums on the certified spines (stable route) | Search for state sums beyond Fib5 and Ver₇⁺: connected pure-null solutions without ℤ/2-grading (Conjecture 2.5_AC) in four- and five-label charts modulo grading twists, and higher Verlinde points Ver₁₇⁺, Ver₁₉⁺, all evaluated on the 8-vertex C4 and 12-vertex R107 spines. Search for Matveev-move simplifications of the C4 and R107 spines. If time allows, prove (L_p) for p = 5. A state sum separating a certified spine from B³ disproves stable AC. |

## Tools now available

Everything listed in the [Round 31 plan](round-31-plan.md), plus the following.
- Lean: `lean/ACResearch/Round31/HubsGk.lean` (`tau_mem_stab`, `stab_matrices_infinite`, E273/E438 corollaries), `LevelsR31.lean` and its certificate files (`level2_L2453`, `level3_L222/L224/L225`).
- GAP: the `nq` package (nilpotent quotients) is now installed; KBMAG and ACE are not available.
- Engines:
  - `experiments/round31_bridge2_fl2.cpp` (family-length-2 test with S_n, SL(2,p) and low-index filters, frozen-path decision), `round31_bridge2_{lis,sep,sepgroup}.g`, `round31_bridge2_check.py`, `round31_bridge2_famspec.py`;
  - `experiments/round31_hubs_{gkcert,transport,keys,hubfam}.py` (G_k certificates, transport along automorphisms, collapse-state key test and census), `round31_hubs_e120sl2.py` (SL₂(F_p) separation);
  - `experiments/round31_levels_*` (S1/S2 criteria, side-B screens, PGL(2) variety test);
  - `experiments/round31_family_*` (A-half checks, F_c pipelines, Lemma D candidate separation);
  - `experiments/round31_spines_*` (spine construction for odd P, certification against the presentation complex, bucket-elimination evaluator); the certified spines (disk words) are in `results/round31_spines_spines.json`.
- Certificates: `certificates/round31_hubs_*` (11 escapes), `certificates/round31_bridge2_sep_u18a.txt`, `certificates/round31_levels_*`, `certificates/round31_family_sep_{f3,f5}.txt`.
