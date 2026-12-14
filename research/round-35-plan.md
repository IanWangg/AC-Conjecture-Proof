# Research round 35 plan

2026-12-14. This is the twelfth disproof-directed round. The standard, conventions and compute rules of the [Round 24 plan](round-24-plan.md) carry over unchanged:
- every heavy job uses `nice -n 10`, `ulimit -v 3000000` and at most 90 minutes, with one heavy job per researcher at a time;
- Lean compiles use `nice` but no `ulimit`.

The starting point is the [Round 34 synthesis](round-34.md).

## What Round 34 settled

- **Chirality.**
  - Proposition 1 ([twisted](round-34-twisted.md)) tests twisted conjugacy in the finite groups F/K′K^ℓ. It answers *no* to all 501 open conjugacy questions: the 438 FL1-open halves and both halves of the 33 open family-length-2 candidates. Every chain the Round 30–33 engines produced inside their bounds is refuted, and no candidate is eliminated.
  - The open-end closure (`experiments/round34_openend_open.cpp`) now has hub-family teleport, torus re-entry and closure seeding. It re-finds E334's and E977's escapes and finds nothing outside D for U₁₈ᵃ, V20a, V20b, V20c, V22, F₃ and E562.
    - At depth 20 the closures of E562, V22, V20a and V20c close within their bounds (wl/bwl ≤ 21–22, L 26–30).
    - V20b, U₁₈ᵃ and F₃ do not close.
    - E977 is found only when the closure is seeded by the plain cap-34 closure.
  - E334's second escape is a frame coincidence of one hub family. For the order-12 candidates a loop escape forces a reflection outside D (R28 Theorem 1.1).
  - E562 = E(4) in E(n) = (xⁿyx^{1−n}y, W), W = xyXYYYXYYYXyxyyy. D ⊆ Ŝ(E(n)) for every n (Lean), and the group is non-trivial when 5 ∣ 2n−1.
    - E(5), E(6) and E(7) are new candidates, closed to cap 48/52.
    - 44 census classes of total length ≤ 32 are undecided, 32 of them order-12 two-syllable classes.
- **Quotients of AK(3).**
  - Level 3 of L24_53 is closed by the Baumslag–Gersten coordinate u′ = XYxYXyxyy. The AC part is in Lean; ⟨x,y | u′, R³⟩ ≅ ℤ rests on two computed facts, each checked independently.
  - Levels 2–3 are closed for every listed orbit, and level 4 only for L22_2. The D₈ₖ mechanism (Lean, all k) needs k ≡ m/2 and occurs nowhere else.
- **Stable route.**
  - tw = δw₁(H(P)), so mod-2 characteristic classes cannot bound tw from below.
  - Z_new = ½·2^{−χ}Σ_a Z_Fib5(X̃_a) (permutation orbifold).
  - Six rank-6 strict-unit King charts are unit ideals; 4 Ver₁₂⁺/p3 patterns are open.
  - π₁ of the orientation double cover P̃ is ℤ on all tested tw = 2 classes of the B³ component, and not ℤ on those tested for C4 and R107small.

## Round 35 tracks

| Slug | Track | Decisive question |
|---|---|---|
| `scale` | Chirality at larger bounds, with Proposition 1 as a filter (computation-first) | Put the metabelian-cover test into the bridge pipeline as a cheap filter, then process the bounds no round has reached. (1) V20b at partner WL ≤ 21, \|u\| ≤ 24: 93,704 FL2 candidates (Round 32 bridge3 §2.4). (2) FL3 chains for V20b, V22 and F₃. (3) FL1-open with end words 31–34 and partner WL 28 for all candidates. (4) The full FL1, FL2 and FL1-open battery for E(5), E(6), E(7). A conjugacy that survives every filter is then decided positively (explicit k with h_t = k h_u φ(k)⁻¹), and that eliminates a candidate. |
| `closure` | From closing closures towards a bridge lemma | The closures of E562, V22, V20a and V20c close at depth 20 within fixed bounds. (1) Raise wl, bwl and L step by step and measure whether the closure stabilises, using per-component bookkeeping. (2) Seed with closures 2–4 caps above Round 30's, the mode that found E977 two caps early. (3) Run a cycle search for loops whose frame change lies outside D. (4) Try to prove a peak-reduction or length-monotonicity statement for the frozen-family graph of E562, the smallest closure (26 classes). Even a conditional one would show the bounds suffice. A finite Ŝ(U) needs such a bridge lemma. |
| `family` | Uniform theorems for candidate families, and new families | (1) Prove (E_n) for all n (R28 Theorem A reduces it to finitely many keys) and Theorem E: E(n) is trivial iff 5 ∤ 2n−1 (b^{10} central in K suffices). (2) Prove one separation lemma for the hub x^{k+1}yx^{−k}y^{−4} valid for all k (it occurs in V22, V20b, F₃). (3) Decide the 32 undecided order-12 classes (x^a y x^{−b} y, x y^c x y^{−d}) by small cancellation, triangle-group quotients or coset enumeration. Then look for further infinite families with fixed T(2,5) or T(2,7) partners, extending the census past total length 32. |
| `levels` | Baumslag–Gersten coordinates for higher levels | (1) Finish the Lean closure of level 3 of L24_53: explicit derivations of the two Britton facts and a certificate for q⁷ = 1 in H₃. (2) Use one-relator coordinates with solvable word problem (Baumslag–Gersten, BS-type, other HNN coordinates in the cap-24 component of AK(3)) for level 4 and higher of every tower (L24_53 at m = 4, 6, 9; L22_2 at m = 8; the other orbits at m = 4). The test is a finite local group in which the base generator has finite order. (3) An exact SL(3) Theorem P for K₃. |
| `stable` | Covers of special polyhedra and new state sums (stable route) | (1) Compute π₁(P̃) (orientation double cover) on every low-tw class of each candidate's 3-deformation component, and try to prove the cover heuristic: a tw = 2 member with π₁(P̃) ≅ ℤ, or a tw = 1 member with simply connected P̃, gives an untwisted polyhedron in the class. A candidate class where this fails everywhere is where to look for an obstruction, e.g. representation counts of π₁(P̃) varying along moves in a controlled way. (2) Prove the localisation theorem for equivariantised King solutions in general. (3) Finish the 4 open Ver₁₂⁺/p3 patterns; then rank 7 and the non-commutative and multiplicity cases. Evaluate anything new on C4 and the reduced spines. |

## Tools now available

Everything listed in the [Round 34 plan](round-34-plan.md), plus the following.
- Lean:
  - `lean/ACResearch/Round34/E562Family.lean` (D ⊆ Ŝ(E(n)) for every n, `E_nontrivial`);
  - `LevelsL2453Coord.lean` (`acEquiv_bgcoord`);
  - `LevelsD8k.lean`.
- Engines:
  - `experiments/round34_twisted_{meta.py (scan, scan2, asc: metabelian-cover search), metacheck.py, metacheck.g, direct.g (Fox-free finite-quotient test), checkstar.py, status.py}`;
  - `experiments/round34_openend_{open.cpp (open-end closure with --hub, --reenter, --nodes, --connect), ckpt2nodes.py, hubcases.py, gbarcheck.py}`;
  - `experiments/round34_e562_{ckptseeds.py, censustriv.py, refgroup.py, spine.py, pathverify.py, quotgen.py, groups.g}`;
  - `experiments/round34_levels_{bgnf.py, bgl3.py, bgcheck.py, bgcoord.py, pathcert.py, canon.py, shapescan.py, cascade.py, coordscreen.py, L2453m3.g}`;
  - `experiments/round34_stable_{twist.py (tw, w₁, orientation double cover), alex.py (π₁ of covers, GAP export), orbifold.py, orbpoint.py, charts6.py, certcheck.py, rings6.cpp}`.
- Data:
  - `certificates/round34_twisted_meta_sep.txt` (501 metabelian certificates);
  - `results/round34_openend_candidates.txt` (exact bounds of runs A and C);
  - `results/round34_e562_{census,closures,families.fam}`;
  - `certificates/round34_levels_L2453_m3_coordinate.txt`;
  - `results/round34_stable_{twist.json, alex.txt, census6.json}`.
