# Round 55 — `stable` track: from tw 2 one move reaches tw ≤ 1 only by L̃⁻¹, by N at a drop vertex or by N⁻¹ (Lean); no tw-2 member found in AK3's class (30,072, V ≤ 23) has such a move, while 9–23 % of those found in B³'s class do; all 30,072 lie in 𝒬_{A₅} ∩ 𝒬_{S₅}, and all 81,830 tw-2 members of AK3's slack-3 component lie in 𝒬_{A₅}; V22small's slack-3 component is exhausted (least V 13, least tw 2; all 204 tw-2 members in 𝒬_{A₅}, some outside 𝒬_{S₅}); E562v13 itself has PSL(2,7) quotients, none of the 91 known tw-2 members of its class has one; face tracing of the chain spines in Lean for symbolic V; towers by boundary sum

No disproof is claimed. No candidate is eliminated and none is separated from B³'s class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable55`;
every command is a step of `experiments/round55_stable_runs.sh`.
Notation as in [round-50-stable](round-50-stable.md) … [round-54-stable](round-54-stable.md): P a contractible special
polyhedron with V vertices and tw(P) twisted cells; Γ = Γ(P) = π₁(N°) = ⟨edges | tree edges, untwisted cell words,
squared twisted cell words⟩; "free" means Γ ≅ (ℤ/2)^{∗tw} (Round 48); H_Σ the image of π₁(Σ); 𝒬_G = {P : some
ρ: Γ ↠ G has ρ(H_Σ) ≠ G}; c_v(f) the number of corners of the cell f at the vertex v (Σ_f c_v(f) = 6); T, N, L the
moves of Round 35's engine (`mm35`: T 2→3, N 1→2 creating a twisted bigon, L = King's L̃ 1→3) and Tinv, Ninv, Linv
their inverses; the *class* of P is its 3-deformation class (the closure under these six moves); P_V the chain spines
of Round 54 (in B³'s class, tw 2, Γ(P_V) ≅ Γ_{V−1}). A *drop vertex* of P is a vertex v at which every twisted cell has
an odd and every untwisted cell an even number of corners.

## 0. Summary

1. **How the moves change tw (Lemma 1.1; Lean `Round55.StableDrop`, 10 theorems; §1.1).** From Round 36's
   Proposition 2.1 (N at v flips exactly the cells with odd c_v(f) and adds a twisted bigon; L̃ flips the one cell
   through its corner and adds a twisted and an untwisted bigon; T keeps the orbifold): **N and N⁻¹ change the
   parity of tw, L̃ and L̃⁻¹ change tw by 0 or ±2, T keeps it; tw(N_v P) = 1 iff v is a drop vertex; hence from
   tw 2 a single move reaches tw 0 only by L̃⁻¹, and tw 1 only by N at a drop vertex or by N⁻¹.** The engine agrees
   with every instance: the one-move neighbourhoods of 55,174 distinct classes (§1.3) pass all parity and range
   checks of the lemma.
2. **Walks to caps V₀ + 12, V₀ + 14, V₀ + 16 (computed; §1.2).** AK3's class: 50,493 distinct members (V 7–23),
   **none with tw ≤ 1**, 26,791 new tw-2 members (30,072 with Round 54's). Same walks from P_7 in B³'s class:
   51,687 members, 1,997 with tw 0 and 18,468 with tw 1. The contrast of Round 54 persists to V₀ + 16.
3. **No one-move drop in AK3's class (computed; §1.3, §3.4).** For **all 30,072 tw-2 members of AK3's class from the
   walks and all 81,830 of its slack-3 component every one-move neighbour (all six moves, no cap) has tw ≥ 2; none
   has a drop vertex**. The same holds for every tw-2 member found in the classes of E562v13 (91), R137small (106)
   and V22small (204, its whole slack-3 stratum). In B³'s class it fails often:
   690 of P_7's 7,915 tw-2 members (8.7 %) have a neighbour with tw ≤ 1 (47 with tw 0, all by L̃⁻¹), and 9.6 %,
   22.8 %, 17.5 % of Round 54's tw-2 lists from P_7, Bing's house and P_13. The 5,496 tw-3 members met
   in AK3's class have no neighbour with tw ≤ 1 either, while 301 of P_7's 8,876 (3.4 %) do. Within
   two moves (random samples, time-limited): 0 of 510 AK3 tw-2 members reach tw ≤ 1, 25 of 233 of P_7's (10.7 %).
4. **𝒬_{A₅} (computed, line-checked; §1.4, §3.4).** **All 30,072 tw-2 members of AK3's class from the walks lie in
   𝒬_{A₅} and in 𝒬_{S₅}** (60,144 witnesses, all accepted by Round 48's independent checker), and so do, for 𝒬_{A₅},
   **all 81,830 tw-2 members of AK3's slack-3 component** (the exhaustive cap-10 search of Round 52, rerun with a
   tw-2 dump; 81,830 accepted witnesses): **(a) and (b) hold on AK3's whole slack-3 component** (2.13 million
   classes). AK3's class now has 110,934 known tw-2 members, all in 𝒬_{A₅}. Calibration in B³'s class: of 1,000
   random tw-2 members found from P_7, **994 are outside 𝒬_{A₅}** (exhaustive) and 6 inside.
5. **V22small at slack 3: exhausted (computed, one run; §3).** Segment 2 of Round 54's cap-16 search, resumed from
   its checkpoint, **ended with status exhausted** (849 s more): **V22small's 13-vertex spine is locally minimal at
   slack 3** — its component among special polyhedra with ≤ 16 vertices (340,715 classes with V ≤ 15, 18,174,112
   with V = 16) has **least V 13 and least tw 2**, attained only at V = 16 by **204 classes, all in 𝒬_{A₅}** (204
   accepted witnesses) and none with a one-move drop. **So (a) and (b) hold on this whole component** (up to a
   fingerprint collision among the V = 16 classes, probability < 10⁻⁵). **But 10 of the 16 tw-2 members tested lie
   outside 𝒬_{S₅}** (exhaustive search and no degree-2 certificate; the other 6 undecided, none inside; GAP: the
   first three have no epimorphism onto S₅ at all), so the S₅ analogue of (b) is false for V22small's class, as
   for B³'s. E562v13 at cap 16 was not run.
6. **PSL(2,7) on E562's class (computed; §3.3).** Does some member have a PSL(2,7) quotient? **Yes: the spine
   E562v13 itself (V 13, tw 4) has 878 epimorphisms onto PSL(2,7) up to automorphisms, 104 with proper H_Σ
   image** (GAP; the same 878 / 104 with GL(3,2) on 7 points; one explicit epimorphism verified without GAP on the
   original presentation, image perfect of order 168, H_Σ image of order 21:
   `certificates/round55_stable_e562v13_psl27_epi.txt`). So "no member of E562's class has a PSL(2,7) quotient" is
   false, and E562v13 ∈ 𝒬_{PSL(2,7)}. Two tw-3 members have 7 epimorphisms each (all with H_Σ image PSL(2,7)), but
   **none of the 91 known tw-2 members of the class has any epimorphism onto PSL(2,7)** (GL(3,2) on 7 points: 0
   for all 91 as well). Since B³'s class has tw-2
   members with (P_4, P_11) and without such quotients, "no tw-2 member has a PSL(2,7) quotient" is a third class
   property that would separate E562's class from B³'s; it is unrefuted.
7. **Towers (§2.1, sketch, heuristic until written out).** If Q is in a class 𝒞, the special spine R_V of the
   boundary sum of the thickenings of Q and P_V lies in 𝒞 with tw(R_V) = tw(Q) + 2 and Γ(R_V) ≅ Γ(Q) ∗ Γ_{V−1}, so
   every class contains arithmetic towers at tw(Q) + 2 for each member Q, so only towers at the least tw t₀ or at
   t₀ + 1 can be a fingerprint (tw 2 or 3 for AK3's class, where none was looked for).
8. **Theorem A in Lean (§2.2; Lean `Round55.StableChainFaces`, 36 theorems).** The face tracing of the chain spines
   over a symbolic number m = V − 4 of rungs: the corner successor map of Round 54's slot table, the two twisted
   bigons, the head face (10), the rung faces (4), the end face (3) and the long face (2m + 7) as cycles of the
   successor map for every m, their twist labels, and the corner count 6V. The transcription of the table is
   checked against the slot files of P_4 … P_60 (21,888 directed corners, 0 mismatches).

No member with V ≤ 6, with tw = 0 or with free Γ was met in any candidate's class. No disproof is claimed.

## 1. Q1: tw ≥ 2 and 𝒬_{A₅} on AK3's class

Round 54 singled out two class properties that are false for B³'s class and unrefuted for the candidates:
(a) every member has tw ≥ 2 (B³'s class has tw-0 members, the special spines of B³); (b) every tw-2 member lies in
𝒬_{A₅} (P_4, P_6, P_7, … do not). Either one, proved for one candidate class, separates it from B³'s class.

### 1.1 Lemma 1.1: the twisted count under the moves (Lean; proved from Round 36)

Model (as in the Lean file): the cells of P form a finite set, τ(f) says whether f is twisted, and at the vertex v of
a move c_v(f) is the number of corners of f at v, with Σ_f c_v(f) = 6. Round 36 (Proposition 2.1, proved there):
N at v keeps the old cells, flips exactly the cells with c_v(f) odd and adds one twisted bigon; L̃ at the corner c of
v flips exactly the cell through c and adds one twisted and one untwisted bigon; T keeps the orbifold, hence tw.

**Lemma 1.1 (Lean `Round55.StableDrop`).**
(i) `card_odd_even`: an even number of cells have an odd number of corners at v.
(ii) `twN_mod_two`: tw(N_v P) ≡ tw(P) + 1 (mod 2); so N and N⁻¹ change the parity of tw.
(iii) `twN_pos`, `twN_eq_one_iff`: tw(N_v P) ≥ 1, with equality iff v is a drop vertex.
(iv) `twL_cases`: tw(L̃ P) ∈ {tw(P), tw(P) + 2}; so L̃⁻¹ changes tw by 0 or −2.
(v) `N_from_two`, `Ninv_from_two`, `L_from_two`, `Linv_from_two`: if tw(P) = 2, then tw(N_v P) ≤ 1 only at a drop
vertex (and then = 1); N⁻¹ gives odd tw; L̃ gives tw ≥ 2; L̃⁻¹ gives tw 0 or 2.

So **from tw 2 a single move reaches tw 0 only by L̃⁻¹, and tw 1 only by N at a drop vertex or by N⁻¹** (T never
changes tw). A path from a tw-2 member to tw ≤ 1 can also climb first (tw 3, 4, …) and come down by N⁻¹ or by N
at a vertex where all twisted cells are odd and all untwisted even; Lemma 1.1 is bookkeeping, not a proof of (a):
(a) is a statement about all paths, and the moves raise tw freely.

*Engine check (computed).* `experiments/round55_stable_localtab.py` checks, for every class analysed in §1.3, that
the six move kinds of `mm35` respect (ii)–(iv) (T, Tinv keep tw; every N and Ninv result has the other parity;
L results tw or tw + 2; Linv results tw − 2 or tw) and that the number of N moves with result tw 1 is exactly three
times the number of drop vertices (the engine has three N moves at a vertex, and by Proposition 2.1 the flipped
cells depend on v only). All checks pass in all 58,502 analyses (55,174 distinct classes; tw 2 and tw 3). This
is an independent confirmation of Proposition 2.1 as used: the engine computes tw from the slot data, the lemma
from the corner counts.

### 1.2 Walks to V₀ + 12 … V₀ + 16 (computed)

Round 53's tw-biased walker `walk53` (μ = 1.5 seed 551, μ = 2.5 seed 552; 20 walks of 6,000 / 7,000 / 8,000 steps
at caps 19 / 21 / 23, recording every 10 steps), from AK3's spine (V₀ = 7, tw 2) and from P_7 (V 7, tw 2, B³'s
class). Table `results/round55_stable_walks.txt`, tabulated by `experiments/round55_stable_walktab.py`.

| spine, cap | distinct | tw 0 | tw 1 | tw 2 | tw 3 | tw ≥ 4 | V range |
|---|---|---|---|---|---|---|---|
| AK3, 19 | 12,640 | 0 | 0 | 8,373 | 779 | 3,488 | 7–19 |
| AK3, 21 | 16,816 | 0 | 0 | 8,634 | 1,850 | 6,332 | 7–21 |
| AK3, 23 | 21,130 | 0 | 0 | 9,877 | 2,867 | 8,386 | 7–23 |
| AK3, union | 50,493 | 0 | 0 | 26,791 | 5,496 | 18,206 | 7–23 |
| P_7, 19 | 12,962 | 605 | 4,360 | 2,966 | 1,995 | 3,036 | 4–19 |
| P_7, 21 | 17,164 | 494 | 6,189 | 2,705 | 3,293 | 4,483 | 2–21 |
| P_7, 23 | 21,627 | 898 | 7,974 | 2,249 | 3,590 | 6,916 | 6–23 |
| P_7, union | 51,687 | 1,997 | 18,468 | 7,915 | 8,876 | 14,431 | 2–23 |

With Round 54's 3,326 tw-2 members (45 met again) AK3's class now has **30,072 known tw-2 members, V 7–23**
(`results/round55_stable_ak3_tw2.lt.gz`; per V: 10, 102, 350, 614, 882, 1,326, 1,850, 2,366, 2,512, 2,658, 3,261,
3,674, 3,372, 2,605, 2,216, 1,494, 780 for V = 7 … 23). The walks from both spines spread over V in the same way
(step profiles by V in the results file), so the absence of tw ≤ 1 in AK3's class is not explained by walks that
stay low. *Second check:* every tw value of §1.3 is recomputed from the class code by `local55`'s own cell tracing
(a mismatch with the walk's value is fatal; none occurred).

### 1.3 One-move neighbourhoods of the tw-2 members (computed)

`experiments/round55_stable_local.cpp` (`local55`) traces the cells of each class with Round 35's corner-cycle rule,
reports the lengths of the twisted cells, the twisted bigons and the drop vertices, applies every move of the six
kinds (no cap) and records the tw of every result; `round55_stable_localtab.py` tabulates
(`results/round55_stable_local.txt`).

| class (tw-2 members analysed) | V | twisted bigons 0 / 1 / 2 | with a drop vertex | least tw after one move: 0 / 1 / 2 | drops by kind |
|---|---|---|---|---|---|
| AK3 (30,072, all known) | 7–23 | 22,512 / 7,111 / 449 | **0** | 0 / 0 / **30,072** | none |
| AK3, slack-3 component (81,830: all, §3.4) | 7–10 | 67,190 / 14,544 / 96 | **0** | 0 / 0 / **81,830** | none |
| V22small (204: all of the slack-3 component, §3.3) | 16 | 0 / 177 / 27 | 0 | 0 / 0 / 204 | none |
| E562v13 (91, Round 54) | 16–21 | 55 / 28 / 8 | 0 | 0 / 0 / 91 | none |
| R137small (106, Round 54) | 12–17 | 26 / 64 / 16 | 0 | 0 / 0 / 106 | none |
| B³: P_7 walks (7,915) | 4–23 | 5,410 / 2,271 / 234 | 566 | 47 / 643 / 7,225 | L̃⁻¹ 47, N 566, N⁻¹ 185 |
| B³: P_7, Round 54 (1,027) | 6–15 | 668 / 328 / 31 | 74 | 9 / 90 / 928 | L̃⁻¹ 9, N 74, N⁻¹ 43 |
| B³: Bing, Round 54 (798) | 3–10 | 546 / 229 / 23 | 132 | 23 / 159 / 616 | L̃⁻¹ 23, N 132, N⁻¹ 41 |
| B³: P_13, Round 54 (600) | 7–21 | 427 / 153 / 20 | 78 | 6 / 99 / 495 | L̃⁻¹ 6, N 78, N⁻¹ 46 |

So in B³'s class 8.7–22.8 % of the tw-2 members found sit one move above tw ≤ 1, by all three routes of
Lemma 1.1, while **none of the 111,335 tw-2 members found in the four candidate classes does** (AK3: 110,934 distinct
with §3.4), and none has a drop
vertex. Twisted bigons are comparably common in both classes (25 % of AK3's tw-2 members have one, 32 % of P_7's),
so the absence of N⁻¹ / L̃⁻¹ drops is not explained by their absence: in AK3's class no N⁻¹ or L̃⁻¹ move from a
tw-2 member lands at tw ≤ 1.

**tw 3.** The same test on the tw-3 members met by the walks (`results/round55_stable_local.txt`): AK3's 5,496
(V 8–23) have no neighbour with tw ≤ 1 (453 reach tw 2 in one move); of P_7's 8,876 (V 6–23), 301 (3.4 %) do,
289 by L̃⁻¹ to tw 1 and 12 by N⁻¹ to tw 0. (From odd tw, N gives even tw ≥ 2, so by Lemma 1.1 L̃⁻¹ and N⁻¹ are
the only one-move routes below tw 2.)

**Two moves.** `local55 --depth 2` (radius-2 search over classes, all six moves, no cap, so paths that climb to tw 3
or 4 and come back within two moves are included) on random samples (seed 5502) of 800 AK3 and 400 P_7 tw-2 members,
with time limits of 300 s and 150 s: **the 510 AK3 members finished all have least tw 2 within two moves**; of the
233 P_7 members finished, 14 (6.0 %) reach tw ≤ 1 in one move and 25 (10.7 %) within two (12 reach tw 0).

**Heuristic reading.** A proof of (a) for AK3's class would need an invariant that rules out descending
paths of every shape; the data say that the obstruction, if any, is already visible at distance one from every tw-2
member: no drop vertex and no removable twisted bigon, at every V up to 23. A natural target is a property of the
pair of twisted cells of a tw-2 member (lengths, corner parities at vertices) that is preserved by T and by the
tw-preserving L̃^{±1} moves inside the tw-2 stratum and that forbids drop vertices; we did not find one. The
lengths of the two twisted cells do not explain the contrast (computed from the same runs): the shortest twisted cell
has length 1 in 37 % of AK3's and 43 % of P_7's tw-2 members, the four parity patterns of the two lengths occur in
both classes with similar frequencies (AK3: 19 / 19 / 30 / 32 %, P_7: 19 / 19 / 30 / 32 %), and P_7's drop members
are spread over all four patterns (141 / 127 / 202 / 220 of 690).

### 1.4 𝒬_{A₅} and 𝒬_{S₅} on all tw-2 members (computed, line-checked)

`qfix52` (Round 52; exhaustive coset-action search for ρ: Γ ↠ G with ρ(H_Σ) in a point stabiliser, A₅ on 5, 6, 10
points, S₅ on 5, 6, 10 points; maxnodes 5·10⁷, randomised restarts, seed 55) on all 30,072 tw-2 members of AK3's
class: **QA5 = 1 and QS5 = 1 for every one** (0 undecided), with one BCERT witness per class and group. Second check:
**Round 48's independent checker `round48_stable_bcheck.py` accepts all 60,144 lines** (it re-traces the cells from
the code, checks the homomorphism and the Σ-pullback criterion of Theorem D), and `round54_stable_certcover.py` confirms
an A₅ and an S₅ line for each of the 30,072 codes. Certificates:
`certificates/round55_stable_ak3_tw2_bcert.txt.gz`; verdicts `results/round55_stable_ak3_tw2_qfix.txt.gz`.

Calibration in B³'s class (same program, A₅): 1,000 tw-2 members drawn at random (seed 55) from the 7,915 met from
P_7: **994 outside 𝒬_{A₅}** (all three actions exhaustive) and 6 inside (6 witnesses accepted by the checker).
GAP (`GQuotients` onto `AlternatingGroup(5)`, all epimorphisms) confirms that the first five of the 994 have no
epimorphism onto A₅ at all. So property (b) still separates the data: 30,072 of 30,072 versus 6 of 1,000.

### 1.5 Γ at tw-2 members: squared two-generator presentations (computed; observation proved)

GAP's `IsomorphismSimplifiedFpGroup` (via `round53_stable_pres.py`) on Γ of AK3's spine and of the first twelve tw-2
members of V ≤ 8 in Round 54's list (all seven of V 7, the spine among them, and five of V 8;
`results/round55_stable_gap.txt`, section "ak3_pres", where the spine occurs twice, rows 1 and 4) gives two
generators and two squared relators for 5 of these 12 classes (rows 1, 5, 7, 8, 12), three generators for the rest;
for AK3's spine Γ ≅ ⟨x, y | R₁², R₂²⟩ with R₁ = y x⁻¹ y⁻¹ x² y⁻¹ x⁻² y, R₂ = y⁻¹ x² y⁻¹ x⁻¹ y² x⁻¹ y⁻¹.
**Observation (proved for reductions by eliminations; checked on the five rows).** A generator can only be
eliminated by a relator in which it occurs exactly once, and in a squared relator every generator occurs an even
number of times; so such a reduction uses only tree edges and untwisted cells, and the same Tietze moves applied to
π₁(P) give π₁(P) ≅ ⟨x, y | R₁, R₂⟩ = 1. (GAP's simplifier may also combine relators, so for the five two-generator
rows we checked directly that ⟨x, y | R₁, R₂⟩ has order 1, by coset enumeration; `results/round55_stable_gap.txt`.)
Hence such a tw-2 member yields a balanced two-generator presentation ⟨x, y | R₁, R₂⟩ of the trivial group with
Γ = ⟨x, y | R₁², R₂²⟩ (in the candidate's Q**-class when the reduction consists of eliminations, which are
3-deformations); and an epimorphism Γ ↠ A₅ must send R₁ or R₂ to an involution (if both went to 1 it would factor
through the trivial group). This is a
concrete handle on (b) for a family of members, not a proof: (b) concerns all tw-2 members, and GAP's reduction
stops at three generators for the other 7 of the 12.

**The tw = 1 case (open).** For tw 1 "free" means Γ ≅ ℤ/2. Whether every tw-1 polyhedron has free Γ is open here.
If it holds, a tw-1 member would make its class stably trivial (Round 36's Corollary 1.4), so property (a) would be
equivalent to the class being a stable counterexample; without it, (a) is sufficient (tw-0 members are spines of
B³) but perhaps not necessary.

## 2. Q2: arithmetic towers and Theorem A in Lean

### 2.1 Towers by boundary sum (sketch; heuristic until the arch construction is written out)

**Proposition 2.1 (sketch).** Let Q be a member of a class 𝒞 and P a member of B³'s class. Join Q and P by an arch
(a band attached to a cell of each, made special in the standard way); call the result R. Then (1) the thickening of R
is the boundary sum of those of Q and P, so Γ(R) ≅ Γ(Q) ∗ Γ(P), H_Σ(R) is generated by conjugates of H_Σ(Q) and
H_Σ(P), and tw(R) = tw(Q) + tw(P); (2) the moves taking P to a spine of B³ are local and can be performed inside R,
after which the B³ part and the arch collapse, so R ∈ 𝒞; (3) Γ(R) ↠ Γ(Q) (kill Γ(P)) maps H_Σ(R) onto H_Σ(Q), so
every 𝒬_G-witness of Q gives one of R and d(R) ≤ d(Q). With P = P_V (tw 2, Γ(P_V) ≅ Γ_{V−1}, Round 54 Theorem A):
**every class contains members R_V with tw(Q) + 2 twisted cells and Γ(R_V) ≅ Γ(Q) ∗ Γ_{V−1}, a relator exponent
2V − 1 growing along the family.**

Consequences (given the sketch): a class contains periodic families with a growing relator exponent at tw(Q) + 2
for every member Q, in particular at t₀ + 2 where t₀ is its least tw, so "towers exist" is not a fingerprint at
those levels; the informative levels are tw t₀ and t₀ + 1, and higher levels only where the class has no member two
levels lower (in B³'s class t₀ = 0 and the towers P_V sit at
tw 2 = t₀ + 2; in AK3's class, if t₀ = 2, the question is about towers at tw 2 or 3, which were not searched).
Steps (1)–(2) are standard but are not written out here; we label the proposition heuristic.

### 2.2 Face tracing of the chain spines over symbolic V (Lean)

`lean/ACResearch/Round55/StableChainFaces.lean` formalises the face tracing of Round 54's Lemma 1.1 for every m =
V − 4 ≥ 0 at once. Directed corners (v, i, o) ∈ ℕ × Fin 4 × Fin 4; `nxt m` is the successor map transcribed from
Round 54's slot table (head vertices 0, 1, 2; rungs c_k = k + 3; the loop at c_m). Proved for symbolic m (and k):
`F1_cycle`, `F2_cycle` (the two bigons), `Fhead_cycle` (10-cycle), `quad_cycle`, `quad0_cycle` (rung faces Q_k,
4-cycles), `Fend_cycle`, `Fend0_cycle` (end face, 3-cycle; m ≥ 1 and m = 0), `down_iter`, `up_iter`, `end_turn`,
`head_turn`, **`Flong_cycle`: the long face returns after exactly 2m + 7 steps**, `Flong_visits`; the twist test
of Round 35's engine (a slot that is not a sheet of the face is carried around it): `twisted_F1`, `twisted_F2`,
`untwisted_Fhead`, `untwisted_quad`, `untwisted_quad0`, `untwisted_Fend`, `untwisted_Flong`; `corner_count`
(2 + 2 + 10 + 4m + 3 + (2m + 7) = 6(m + 4) = 6V), `face_count`, `rung_corners_distinct`. No sorry, no
native_decide; `#print axioms` for the 15 main theorems shows only propext, Classical.choice, Quot.sound
(`results/round55_stable_lean.txt`).

Not formalised: that the listed orbits are pairwise disjoint as sets of unordered corners at the head (proved on
paper by Round 54's per-vertex table; Lean checks the rung's six pairs), and that `nxt` is the slot table of P_V.
The latter is checked by `experiments/round55_stable_nxtcheck.py`, an independent Python transcription of `nxt`
compared with the slot files of Round 54's builder: **21,888 directed corners of P_4 … P_60, 0 mismatches**, and
its own face tracing finds the V + 1 faces with two twisted bigons for every V ≤ 60
(`results/round55_stable_nxtcheck.txt`).

## 3. Q3: slack 3 and coverage

### 3.1 V22small: regeneration of the tw-2 classes at V = 16 (computed)

`experiments/round55_stable_down.cpp` (`down55`) is Round 53's `down53` with two additions: `--dumptw T --dump FILE`
(every class met for the first time with tw ≤ T is written) and a mode `regen`, which loads a checkpoint, applies
again every up-move to cap from every expanded stored class and lists the distinct results with tw ≤ T. On Round 54's
checkpoint `stable54/down/V22_c16.ck` (V22small, V₀ = 13, cap 16; read only) it gives: expanded stored 204,352,
generated 15,219,919, **distinct 11,457,273 = the checkpoint's top-level count, absent 0**, and **195 classes with
tw ≤ 2, all with tw 2 and V = 16**, the number Round 54's segment reported ((16, 2): 195). 3.5 min.
`results/round55_stable_regen.txt`; list `results/round55_stable_v22_tw2.lt.gz`.

### 3.2 𝒬_{A₅} and 𝒬_{S₅} on V22small's 195 tw-2 members (computed)

`qfix52 --groups A5`: **all 195 in 𝒬_{A₅}** (195 witnesses, all accepted by `round48_stable_bcheck.py`;
`certificates/round55_stable_v22_tw2_A5_bcert.txt.gz`). `qfix52 --groups S5` (maxnodes 5·10⁷ on the first 7, then
2·10⁷ with a 900-s limit, which reached the first 16 classes): **10 of the 16 are exhaustively QS5 = 0**
(classes 1–5, 7, 11, 12, 14, 16 of the list), the other 6 hit the node limit, and **no S₅ witness was found for
any**. `cdeg51 --dmax 2` finds no degree-2 certificate for any of the 195 (exhaustive), so the index-2 case
ρ(H_Σ) ≤ A₅ of S₅, which `qfix52` does not search (Round 51 Lemma 2.1), cannot occur, and QS5 = 0 means P ∉ 𝒬_{S₅}.
Second check (GAP, `GQuotients` onto `SymmetricGroup(5)` on the simplified presentation,
all epimorphisms): classes 1, 2, 3 have **no epimorphism onto S₅ at all** (`results/round55_stable_gap.txt`).
**So V22small's class has tw-2 members outside 𝒬_{S₅}**: the S₅ version of
(b) is false for this candidate class (as it is for B³'s), while the A₅ version holds on every tw-2 member found in
every candidate class (30,072 + 195 + Round 54's; with the 9 tw-2 members met in segment 2, §3.3, all 204 of
V22small's slack-3 component).

### 3.3 V22small exhausted at slack 3; E562v13; PSL(2,7) on E562's class

**V22small, cap 16, segment 2 (computed, one run).** `down55 search … --resume stable54/down/V22_c16.ck --dumptw 2`
(step `segment2`; started after a restart of the machine at 00:42 UTC, from Round 54's checkpoint, which the
restart did not touch; the GAP batch it interrupted was completed afterwards): **status exhausted** after 849 s
(3,549.5 s with Round 54's segment 1): queue empty, no class with V ≤ 12 and none with tw 0 met. The component of
V22small's spine in the graph of special polyhedra with ≤ 16 vertices (moves T, N, L and their inverses) has
**340,715 classes with V ≤ 15** (V = 13: 13, all with tw 7; V = 14: 2,880; V = 15: 337,822, least tw 3 with 326
classes) **and 18,174,112 with V = 16**, 18.5 million in all; **least V = 13; least tw = 2, attained only at
V = 16, by 204 classes**: the 195 of §3.1 and 9 met first in segment 2 (none of the 9 is among the 195). Full
(V, tw) table: `results/round55_stable_v22seg2.txt`.

**So V22small's 13-vertex spine is locally minimal at slack 3**: no sequence of T, N, L moves and their inverses
through special polyhedra with at most 16 vertices reaches one with ≤ 12 vertices or with tw ≤ 1. The 9 new tw-2
members: `qfix52 --groups A5` gives QA5 = 1 for all 9 (9 witnesses, accepted by `round48_stable_bcheck.py`;
`certificates/round55_stable_v22seg2_A5_bcert.txt`, list `results/round55_stable_v22seg2_tw2.lt`), and `local55`
finds no drop vertex and no neighbour with tw ≤ 1. **Hence on this whole component property (a) holds (least tw 2),
property (b) holds (all 204 tw-2 members in 𝒬_{A₅}), and no tw-2 member has a one-move drop.** Exactness, as for
R107small (Round 54 §4.1): the classes with V ≤ 15 are stored exactly; the V = 16 classes are deduplicated by 64-bit
fingerprints (a table of 2²⁶ slots, 27 % full), and a collision (probability < n²/2⁶⁵ ≈ 10⁻⁵ for n = 1.8 · 10⁷)
could skip the expansion of one V = 16 class (and with it whatever is reachable only through that class) and, if it
had tw 2, its listing. Second check: partial only — the regeneration of §3.1 verifies the checkpoint the run resumed
from (no checkpoint is written at exhaustion, so segment 2 itself is not re-checked), and the union of the two tw-2
lists has exactly the 204 classes of the final table; an independent re-run (about an hour) was not done.

E562v13 at cap 16 was not run (one heavy job at a time; the budget went to the walks, the 𝒬 tests and the V22small
segment).

**PSL(2,7) on E562's class (computed).** Round 54 found no PSL(2,7) quotient on ten tw-2 members of E562v13's
class and asked whether *no* member has one. GAP (`round54_stable_gq.py --groups L27 --perclass`: `GQuotients` of the
simplified Γ onto `PSL(2,7)` on 8 points, all epimorphisms up to automorphisms, with the order of ρ(H_Σ) for each;
60-s limit per class) on the two spines and the first six of 37 classes picked across tw 2–11 from Round 54's
E562v13 walk list (`results/round55_stable_e562_test.lt.gz`; the rest was not run for time):

| member | V | tw | epimorphisms onto PSL(2,7) | with proper ρ(H_Σ) |
|---|---|---|---|---|
| E562small (spine) | 20 | 8 | not finished in 60 s | — |
| **E562v13 (spine)** | 13 | 4 | **878** | **104** (ρ(H_Σ) of order 6, 8, 12, 21 or 24) |
| four walk members | 17, 18, 18, 19 | 2 | 0 | — |
| two walk members | 18, 20 | 3 | 7 each | 0 |

**So E562's class has members with a PSL(2,7) quotient, among them its spine E562v13, which even lies in
𝒬_{PSL(2,7)}.** Second checks for the spine: GAP with GL(3,2) as a permutation group on 7 points (another
representation of the same group) gives the same 878 epimorphisms and 104 with proper H_Σ image; and one explicit
epimorphism (the images of the 14 generators of Γ as permutations of 8 points, pulled back from GAP's simplified
presentation) is checked by `experiments/round55_stable_epicheck.py` without GAP on the original presentation of Γ
(Round 48's `structure`): all 14 relators map to 1, the image has order 168, is perfect (hence ≅ PSL(2,7), the only
non-solvable group of order 168) and transitive on 8 points, and the 27 H_Σ words generate a subgroup of order 21.
Certificate: `certificates/round55_stable_e562v13_psl27_epi.txt` (check: `python3 -I -B
experiments/round55_stable_epicheck.py FILE FILE`).

**All 91 known tw-2 members of E562v13's class** (Round 54's walks, V 16–21; 3 or 4 generators after
simplification) were then tested the same way: **0 epimorphisms onto PSL(2,7) for every one** (all finished, 40-s
limit, none hit). Second check: GAP with GL(3,2) on 7 points gives 0 epimorphisms for all 91 as well (89 within 40 s,
classes 61 and 90 rerun with 120 s; `results/round55_stable_gap.txt`). So within the data the tw-2 stratum of E562's class has no PSL(2,7) quotient at all, while
the spine (tw 4) and tw-3 members do. In B³'s class tw-2 members with a PSL(2,7) quotient exist (P_4, P_11; Round 54
§3.4), so **"no tw-2 member has a PSL(2,7) quotient" would separate E562's class from B³'s** — a property of the
same kind as (b), with the opposite sign; open, unrefuted on 91 members.

### 3.4 AK3's slack-2 and slack-3 components: the whole tw-2 strata (computed)

Round 50 (cap 9) and Round 52 (cap 10) exhausted the components of AK3's 7-vertex spine among special polyhedra with
≤ 9 and ≤ 10 vertices and found no member with V ≤ 6 or with tw ≤ 1 — property (a) on both components — but listed
neither tw-2 stratum. `down55 … --dumptw 2` reruns both searches (step `ak3slack`; 2.7 s and 186 s) and lists them;
the start class, AK3's spine, is not dumped and is added by hand.

| component | status | classes (V = 7 / 8 / 9 / 10) | tw-2 members (V = 7 / 8 / 9 / 10) | in 𝒬_{A₅} (accepted witnesses) |
|---|---|---|---|---|
| cap 9 (slack 2) | exhausted | 11 / 972 / 30,988 (31,971 = Rounds 50, 52) | 11 / 283 / 3,560 (3,854) | **3,854 of 3,854** |
| cap 10 (slack 3) | exhausted | 11 / 1,005 / 63,841 / 2,065,684 (2,130,541 = Round 52) | 11 / 284 / 5,884 / 75,651 (81,830 = Round 52) | **81,830 of 81,830** |

`qfix52 --groups A5` gives QA5 = 1 for every one of the 81,830 tw-2 members of the slack-3 component (and of the 3,854
of the slack-2 component, all of them among the 81,830), with one witness each, all accepted by
`round48_stable_bcheck.py`, one per class (`round55_stable_a5cover.py`: 0 missing). `local55` (all six moves, no cap,
so also N from the V = 10 members, which leaves the component) finds **no drop vertex and no neighbour with tw ≤ 1 for
any of the 81,830** (twisted bigons 0 / 1 / 2: 67,190 / 14,544 / 96; every check of Lemma 1.1 passes). **So both (a)
and (b) hold on AK3's whole slack-3 component** (2.13 million classes), as on V22small's (§3.3). Only 968 of the
81,830 were among the 30,072 of §1.2, so AK3's class now has **110,934 known tw-2 members, every one in 𝒬_{A₅}**.
Exactness: the classes with V ≤ 9 are stored exactly; the V = 10 classes are deduplicated by 64-bit fingerprints
(collision probability < n²/2⁶⁵ ≈ 10⁻⁷ for n = 2.1 · 10⁶). Second check: partial — the class counts by V reproduce
Round 50's cap-9 search and Round 52's cap-10 run (the latter with the same search code; including its tw-2 count
81,830), and every 𝒬_{A₅} witness is line-checked by an independent program. (Codes of classes stored below the cap
are written with the 12 header bytes of the canonical code set to 0, so lists are compared after zeroing fields 4–15;
with this, the cap-9 stratum lies in the cap-10 stratum, 3,854 of 3,854.)
`results/round55_stable_ak3slack.txt`; lists `results/round55_stable_ak3_slack2_tw2.lt.gz`,
`results/round55_stable_ak3_slack3_tw2.lt.gz`; certificates `certificates/round55_stable_ak3_slack2_A5_bcert.txt.gz`,
`certificates/round55_stable_ak3_slack3_A5_bcert.txt.gz`.

## 4. Lean

| file | theorems (main) | axioms |
|---|---|---|
| `lean/ACResearch/Round55/StableDrop.lean` | `card_odd_even`, `twN_mod_two`, `twN_pos`, `twN_eq_one_iff`, `twL_cases`, `N_from_two`, `Ninv_from_two`, `L_from_two`, `Linv_from_two` | propext, Classical.choice, Quot.sound |
| `lean/ACResearch/Round55/StableChainFaces.lean` | `Fhead_cycle`, `quad_cycle`, `quad0_cycle`, `Fend_cycle`, `Fend0_cycle`, `Flong_cycle`, `Flong_visits`, `twisted_F1`, `twisted_F2`, `untwisted_Fhead`, `untwisted_quad`, `untwisted_Fend`, `untwisted_Flong`, `corner_count`, `rung_corners_distinct` (and 21 further theorems) | subsets of propext, Classical.choice, Quot.sound |

Both compile with `lake env lean` (no errors, no warnings, no sorry, no native_decide; 6 s and 8 s). Output with
`#print axioms`: `results/round55_stable_lean.txt`. StableDrop models the cells abstractly; its link to polyhedra is
Round 36's Proposition 2.1 (paper) and the engine check of §1.1.

## 5. Files

* `experiments/round55_stable_down.cpp` (down55: `--dumptw`, `--dump`, mode `regen`), `round55_stable_local.cpp`
  (local55: cells, drop vertices, one- and two-move neighbourhoods), `round55_stable_localtab.py` (tables and lemma
  checks), `round55_stable_walktab.py` (walk tables), `round55_stable_nxtcheck.py` (Lean `nxt` versus slot files),
  `round55_stable_epicheck.py` (GAP-free check of an explicit PSL(2,7) epimorphism), `round55_stable_a5cover.py` (one
  A5 witness line per class), `round55_stable_runs.sh` (every command of this report).
* `results/round55_stable_walks.txt`, `round55_stable_local.txt`, `round55_stable_qfix.txt`,
  `round55_stable_regen.txt`, `round55_stable_v22seg2.txt` (segment 2, exhausted), `round55_stable_ak3slack.txt`
  (§3.4), `round55_stable_nxtcheck.txt`, `round55_stable_lean.txt`, `round55_stable_gap.txt`; class lists
  `round55_stable_ak3_tw2.lt.gz` (30,072), `round55_stable_p7_tw2.lt.gz` (7,915), `round55_stable_p7_tw2_sample.lt.gz`
  (1,000), `round55_stable_v22_tw2.lt.gz` (195), `round55_stable_v22seg2_tw2.lt` (9),
  `round55_stable_ak3_slack2_tw2.lt.gz` (3,854), `round55_stable_ak3_slack3_tw2.lt.gz` (81,830),
  `round55_stable_e562_test.lt.gz` (39); verdicts `round55_stable_ak3_tw2_qfix.txt.gz`,
  `round55_stable_p7_tw2_sample_qfix.txt`, `round55_stable_v22_tw2_qfix.txt`.
* `certificates/round55_stable_ak3_tw2_bcert.txt.gz` (60,144 lines), `round55_stable_p7_tw2_sample_A5_bcert.txt` (6),
  `round55_stable_v22_tw2_A5_bcert.txt.gz` (195), `round55_stable_v22seg2_A5_bcert.txt` (9),
  `round55_stable_ak3_slack2_A5_bcert.txt.gz` (3,854), `round55_stable_ak3_slack3_A5_bcert.txt.gz` (81,830),
  `round55_stable_e562v13_psl27_epi.txt` (one epimorphism).
* `lean/ACResearch/Round55/StableDrop.lean`, `lean/ACResearch/Round55/StableChainFaces.lean`.

## 6. Leads for Round 56

1. **An invariant of the tw-2 stratum.** Three tw-2 properties now separate every candidate class tested from B³'s
   class in the data: no one-move drop below tw 2 (Lemma 1.1; 0 of 111,335 candidate members, 9–23 % of B³'s), every
   tw-2 member in 𝒬_{A₅} (111,138 + Round 54's, among them the whole tw-2 strata of the slack-3 components of AK3 and
   V22small, versus 6 of 1,000), and for E562's class no tw-2 member with a PSL(2,7) quotient (0 of 91; B³'s P_4, P_11
   have one). A proof of any of them needs an invariant of the tw-2 stratum under T and the tw-preserving L̃^{±1},
   plus control of paths that climb to tw 3–4 and come back. Look for it in the two twisted cells (corner parities at
   the vertices, their boundary curves on Σ) and test candidates on the 110,934 AK3 members and on P_7's 690 drop
   members first.
2. **Squared presentations.** For tw-2 members reducing to ⟨x, y | R₁², R₂²⟩ (5 of 12 small AK3 members) the
   tw-2 questions become questions about balanced presentations ⟨x, y | R₁, R₂⟩ of the trivial group in the
   candidate's stable class: is there always ρ: F₂ ↠ A₅ with ρ(R₁)² = ρ(R₂)² = 1 and ρ(H_Σ) proper (AK3), and never
   one onto PSL(2,7) (E562)? Reduce E562's 91 tw-2 members to such presentations and look for the reason.
3. **Slack 3, then slack 4, and towers at least tw.** V22small's slack-3 component is exhausted and satisfies (a) and
   (b) (§3.3), as does AK3's (§3.4): re-check V22small's independently (order V, or a fully stored run); dump and test
   R107small's slack-3 stratum (Round 54) the same way; run E562v13 at slack 3 and AK3 at slack 4 (cap 11) with
   `--dumptw 2`. Search the tw-2 members of AK3's class for periodic families with growing relator exponent (with tw 3
   the only levels where towers can be a fingerprint, §2.1), and write out the arch construction of Proposition 2.1.
