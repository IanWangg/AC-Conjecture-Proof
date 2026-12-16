# Round 53 — `stable` track: R137small and U18asmall locally minimal at slack 3; S₅ is not a quotient type of C4's class (a 12-vertex member of C4's class has no S₅ quotient at all, with a verified path); S₅ holds on every other class tested (the slack-2 components of AK3, C4, R137small, U18asmall and 7,979 walk classes); least certificate degree 11 for 16 members of B³'s class (V = 6, 7) and the groups Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩; d = p criterion and Γ_n ↠ D_{2n+1} in Lean

No disproof is claimed. No candidate is eliminated and none is separated from B³'s class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable53`;
every command is a step of `experiments/round53_stable_runs.sh`.
Notation as in [round-50-stable](round-50-stable.md) … [round-52-stable](round-52-stable.md): P a contractible
special polyhedron with V vertices and tw(P) twisted cells; Γ = Γ(P) = π₁ of the complement of P in its thickening N;
Σ = ∂N; H_Σ ≤ Γ the image of π₁(Σ); a *certificate* is a finite Γ-set on which H_Σ has more orbits than Γ, i.e. a
transitive Γ-set on which H_Σ is not transitive (*split*), checked line by line by Round 48's
`round48_stable_bcheck.py`; d(P) is the least size of a certificate (= min{[Γ : L] : H_Σ L ≠ Γ}, Lean
`Round52.StableDegree.exists_split_iff`); 𝒬_G = {P : some ρ: Γ(P) ↠ G has ρ(H_Σ) ≠ G}; the *slack-s component* of a
spine with V₀ vertices is its component in the graph of special polyhedra with ≤ V₀ + s vertices under all six moves
T^{±1}, N^{±1}, L^{±1} (tw unrestricted). Every move is a 3-deformation, so a component lies in one
3-deformation class.

## 0. Summary

1. **Q1 — R137small and U18asmall are locally minimal at slack 3 (computed).** R137small (Round 52's `down52`,
   transient top level, cap 12): **exhausted, 5,120,029 classes** (V = 9: 12, 10: 1,498, 11: 126,502,
   12: 4,992,017), least V 9, least tw 2 (811 s). U18asmall (`down53`, new: down52 with checkpoint / resume, validated
   by 8 chained segments reproducing one run exactly; cap 13): **exhausted, 7,121,227 classes** (V = 10: 18,
   11: 2,142, 12: 168,515, 13: 6,950,552), least V 10, least tw 2 (1,132 s). Neither component has a class with fewer
   vertices than its spine or with tw ≤ 1. With AK3, C4 and V20csmall (Round 52), five spines are now locally minimal
   at slack 3. R107small, V22small, E562v13 at slack 3 and AK3 at slack 4 need 10⁷–10⁸ top-level classes and were
   not attempted (§1.4).
2. **Q2 — S₅ is not a quotient type of C4's class (computed: two programs + independently verified path).** A
   random walk (`walk53`, new) from C4's 8-vertex spine reaches a special polyhedron **C4w12** (V = 12, tw = 2)
   whose Γ has **no epimorphism onto S₅ at all** (GAP `GQuotients`: none; qfix52: the S₅ actions on 5, 6 and 10
   points searched to exhaustion) although it has 9 onto A₅ (all with proper boundary image) and a D₃ certificate
   (d = 3, so C4w12 is not free). The loop-erased 176-move path C4 → C4w12 is confirmed **step by step in both
   directions by Round 33's independent Python verifier**, so C4w12 lies in C4's 3-deformation class. Hence, as for
   A₅ on R107's class (Round 51), **S₅ is removed as a candidate quotient type for C4's class**.
3. **Q2 — S₅ holds everywhere else tested (computed, every witness line checked).** All classes of the slack-2
   components of AK3 (31,971), C4 (16,422), R137small (24,325) and U18asmall (80,492) lie in 𝒬_{S₅} (153,210 witness
   lines, all on 5 points, all accepted by Round 48's checker); V22small's was not run. Random walks in the classes
   of R107, AK3, C4, R137, U18a, V20c, V22, E562, V20a, V20b up to V₀ + 5 (R107: V₀ + 6) met 30,239 distinct classes; all 7,980 of
   them with tw ≤ 5 were decided for both groups: **7,979 lie in 𝒬_{S₅}** (all but C4w12) and 7,964 in 𝒬_{A₅}; the 16
   outside 𝒬_{A₅} are **new members of R107's class, all with tw = 3, V = 13 … 16** (Round 51's 15 had tw = 3,
   V = 12); 15,943 witness lines accepted; GAP confirms "no A₅ quotient with proper boundary image" for 10 of the 16.
4. **Q3 — least certificate degree 11 in B³'s class (computed: cdeg51, GAP low index, GAP dihedral quotients,
   line checker).** B³'s V ≤ 6 component (from Bing's house, exhaustive: **1,795,452 classes**) has 238,176 classes
   with tw = 2; dihedral defects: 7,626 at p = 3, 1,276 at 5, 183 at 7, 217 Theorem C, and among the 228,874 others
   **exactly two (V = 6) have a dihedral defect, Δ₁₁ = 2**, none at 13 … 41. For both: no certificate of degree ≤ 6
   (cdeg51, exhaustive), every subgroup of index 2 … 10 supplemented by H_Σ (GAP low index on the simplified
   presentation: 3, 1, 3, 1, 3, 1, 3, 1, 3 conjugacy classes, the numbers of ℤ/2 ∗ ℤ/2, none a certificate), and a
   split D₁₁ quotient (certificate lines accepted): **d = 11** (Round 52's maximum at V ≤ 5 was 7). Also 142 classes
   with d = 7 at V ≤ 6 (D₇ certificates 142/142 accepted). Beyond V = 6 (tw ≤ 2, V ≤ 7, partial search): **14 more
   classes with d = 11** (V = 7; the same three computations), so 16 in all; three classes with Δ₁₃ = 2 have d = 4.
5. **The groups Γ_n (proved; Lean for the key step).** 14 of the 16 d = 11 classes have Γ ≅ Γ₅ (the other two a
   variant relator with the same dihedral quotients) and 20 of 22 inspected d = 7 classes Γ ≅ Γ₃, where **Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩**; killing a (or b) leaves exactly D_{2n+1}
   (**Lean** `gamma_rel_dihedral`, `dihedral_satisfies`), which explains Δ_{2n+1} = 2. Conjecture: B³'s class contains
   spines with Γ ≅ Γ_n for every n, with d = 2n + 1 when 2n + 1 is prime; then d is unbounded on B³'s class.
6. **Lean** (`lean/ACResearch/Round53/StableDihedral.lean`, no sorry, no native_decide): `degree_eq_of_low`,
   `not_transitive_of_card_lt`, `split_of_transitive_small`, the dihedral action on ZMod p, `dihedral_split` (a
   surjection onto D_p mapping H into {1, sr i} is a certificate of degree p), **`degree_eq_of_dihedral`** (the plan's
   criterion: all subgroups of index < p supplemented + split dihedral quotient on p points ⇒ d = p),
   `gamma_rel_dihedral`, `dihedral_satisfies`.

No candidate's class produced a member with V ≤ 6, with tw = 0 or with free Γ: the searches of §1 stay at V ≥ V₀ and
tw ≥ 2, the 30,239 walk classes have tw ≥ 2, and every class tested for 𝒬_{S₅} / 𝒬_{A₅} carries a checked
certificate (the 22,259 walk classes with tw ≥ 6 were not tested). No disproof is claimed. No candidate is
eliminated or separated from B³'s class.

## 1. Downward searches (Q1)

### 1.1 Checkpoint / resume (`down53`)

`experiments/round53_stable_down.cpp` (`down53`) is Round 52's `down52` (transient top level: classes with V = CAP
are kept only as 64-bit fingerprints and expanded at once; everything below is stored exactly) with one addition:
on a time limit, `--ckpt FILE` writes the complete search state (stored records with parents and move kinds, the
fingerprint table, every queue bucket in order, the (V, tw) counts, minV / minTw / best, the counters) atomically;
`--resume FILE` continues from it (cap, record size, order, transient, fpbits, maxtw, moves and the start's canonical
code are checked). Everything that decides the search is down52's code.

**Validation (computed, step `ckval`).** R107small, cap 12, order Vtw, transient top level: one run vs. 8 segments of
0.3 s chained by checkpoints: identical output (26,479 classes, 571 expansions, the same (V, tw) table) apart from
the timing line (`results/round53_stable_down.txt`).

### 1.2 R137small at slack 3 (computed)

`down52 search small.txt R137small 12 T,Tinv,N,Ninv,L,Linv --target 8 --tw0 1 --order Vtw --transient 1 --fpbits 25`
(Round 52 had stopped at 600 s with 15,603 V = 11 classes queued): **status exhausted** after 811 s (128,012
expansions; 112,475 top-level classes stored as parents).

| V | 9 | 10 | 11 | 12 (top level, transient) | all |
|---|---|---|---|---|---|
| classes | 12 | 1,498 | 126,502 | 4,992,017 | **5,120,029** |
| tw occurring | 4, 6, 7, 9 | 3–11 | 2–12 | 2–13 | |
| tw = 2 | 0 | 0 | 71 | 2,812 | |

**R137small (9 vertices) is locally minimal at slack 3**: the component of its spine in the graph of special
polyhedra with ≤ 12 vertices has no class with V ≤ 8 and none with tw ≤ 1. Consistency checks: the slack-2
component (dumped by down51, cap 11) has 24,325 classes (as in Rounds 33 and 50), of which 4 have V = 9 and 588 have
V = 10; at slack 3 these levels grow to 12 and 1,498 (eight more 9-vertex classes, reached only through 12-vertex
polyhedra). The search order (least V, then least tw) would have reached any class with V ≤ 8 or tw ≤ 1 first. The
transient top level was validated against exact stores in Round 52 (R107 cap 12, AK3 cap 10). No independent second
program was run on the slack-3 components (down51, down52, down53 share the move engine and canonical form, which
were checked against Round 33's Python verifier in earlier rounds); the label is *computed, one program*.

### 1.3 U18asmall at slack 3 (computed)

`down53 search small.txt U18asmall 13 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --order Vtw --transient 1 --fpbits 26
--timelimit 2400 --ckpt U18a_c13.ck` (Round 52 had stopped at 642 s with 53,466 V = 12 classes queued): **status
exhausted** after 1,132 s in one segment (170,675 expansions; the checkpoint was not needed).

| V | 10 | 11 | 12 | 13 (top level, transient) | all |
|---|---|---|---|---|---|
| classes | 18 | 2,142 | 168,515 | 6,950,552 | **7,121,227** |
| tw occurring | 4, 6, 7 | 4–11 | 2–13 | 2–14 | |
| tw = 2 | 0 | 0 | 1 | 51 | |

**U18asmall (10 vertices) is locally minimal at slack 3**: no class with V ≤ 9 and none with tw ≤ 1 in the
component of its spine with ≤ 13 vertices. Consistency: the V = 10 and V = 11 levels (18 and 2,142) and the tw = 2
classes (one at V = 12, 51 at V = 13) are those Round 52's partial run had already met; the slack-2 component
(dumped by down51, cap 12: 80,492 classes; V = 10: 16, V = 11: 1,865) has smaller levels, as it must. Same label as
§1.2: computed, one program.

### 1.4 What was not run

R107small (cap 13: Round 52 met 6.2 million classes in 900 s with 223,680 V = 12 classes queued), V22small (cap 16),
E562v13 (cap 16: 9.6 million met in 45 min, the V = 15 level above 1.1 million) and AK3 at slack 4 (cap 11, of the
order of 10⁸ top-level classes, a fingerprint table of 2²⁷ slots = 1 GB) each need several hours of one core; with
one heavy job at a time they did not fit beside Q2 and Q3. `down53` makes them possible in resumable segments
(heuristic estimate: R107small cap 13 needs 2–4 hours at the observed 130–190 expansions per second).

## 2. 𝒬_{S₅} beyond V₀ + 2 (Q2)

### 2.1 The slack-2 components (computed, steps `dump2`, `qfix2`)

The components were dumped with `down51 … --dumptw 99` (counts as in Rounds 33/50: AK3 cap 9: 31,971; C4 cap 10:
16,422; R137small cap 11: 24,325; U18asmall cap 12: 80,492; V22small cap 15: 115,846) and tested with Round 52's
`qfix52` (randomised restarts; S₅ acting on 5, 6, 10 points, which suffices by Round 51's Lemma 2.1;
`--maxnodes 5·10⁷ --restart 10⁵ --seed 53`):

| component | classes | in 𝒬_{S₅} | not in 𝒬_{S₅} | undecided | witness lines accepted (Round 48's checker) | time |
|---|---|---|---|---|---|---|
| AK3, slack 2 | 31,971 | **31,971** | 0 | 0 | 31,971 / 31,971 (all on 5 points) | 410 s |
| C4, slack 2 | 16,422 | **16,422** | 0 | 0 | 16,422 / 16,422 (all on 5 points) | 212 s |
| R137small, slack 2 | 24,325 | **24,325** | 0 | 0 | 24,325 / 24,325 (all on 5 points) | 631 s |
| U18asmall, slack 2 | 80,492 | **80,492** | 0 | 0 | 80,492 / 80,492 (all on 5 points) | 1,218 s |
| V22small, slack 2 | 115,846 | not run (time) | | | | |

With Round 52's R107 slack-2 component (26,479 / 26,479), every class of these components that was tested lies in
𝒬_{S₅}, always with a witness on 5 points (ρ(H_Σ) inside a point stabiliser S₄).

### 2.2 Random walks beyond V₀ + 2 (computed, steps `walks`, `walkq`, `r107gap`)

`experiments/round53_stable_walk.cpp` (`walk53`; Round 35's move engine mm35 included verbatim): at each step a
move kind is chosen uniformly among the kinds with an application inside the cap, then a move of that kind
uniformly; with `--mu m` a move changing tw by Δ is accepted with probability min(1, e^{−mΔ}) (a bias towards low
tw). Ten walks of 4,000 steps per run, a class recorded every 20 steps; caps V₀ + 5 (R107small: V₀ + 6 = 16; AK3 12,
C4 13, R137small 14, U18asmall 15, V20csmall 15, V22small 18, E562v13 18, V20a11 16, V20b13 18), mu = 0 and mu = 1
(R107 also mu = 2; V20a11 and V20b13 mu = 0 only): **30,239 distinct classes** (V = 7 … 18; tw = 2: 1,832, tw = 3:
460, tw = 4: 3,268, tw = 5: 2,420, tw ≥ 6: 22,259). No class with tw = 0 and none with fewer vertices than its spine
was met.

All 7,980 classes with tw ≤ 5 were decided for 𝒬_{A₅} and 𝒬_{S₅} (qfix52 with both groups; a negative answer is an
exhaustive search):

| class of | classes (tw ≤ 5) | V range | in 𝒬_{S₅} | in 𝒬_{A₅} |
|---|---|---|---|---|
| R107small | 1,973 | 10–16 | 1,973 | 1,957 (**16 not**: tw = 3; V = 13: 3, 14: 6, 15: 5, 16: 2) |
| AK3 | 1,633 | 7–12 | 1,633 | 1,633 |
| C4 | 1,362 | 8–13 | **1,361 (C4w12 not)** | 1,362 |
| R137small | 667 | 9–14 | 667 | 667 |
| U18asmall | 504 | 10–15 | 504 | 504 |
| V20csmall | 929 | 10–15 | 929 | 929 |
| V22small | 161 | 15–18 | 161 | 161 |
| E562v13 | 718 | 13–18 | 718 | 718 |
| V20a11 | 10 | 14–15 | 10 | 10 |
| V20b13 | 23 | 14–18 | 23 | 23 |
| all | **7,980** | | **7,979** | **7,964** |

All 15,943 witness lines are accepted by Round 48's checker. Second check of the 16 new non-A₅ members of R107's
class (GAP `GQuotients` via `experiments/round51_stable_gq.py`, 600 s limit, 10 of 16 finished): each has 28
epimorphisms onto A₅ up to automorphisms, **all with ρ(H_Σ) = A₅**, and 68 onto S₅, 11 of them with proper boundary
image — the same numbers for all ten, and the same 28 as for Round 51's 15 non-A₅ classes (V = 12). The 22,259 classes with tw ≥ 6 were not tested this round (in all earlier
rounds every class with tw ≥ 4 tested lay in both sets).

### 2.3 C4w12: a member of C4's class with no S₅ quotient (computed, step `c4w12`)

* **The class.** V = 12, tw = 2 (`results/round53_stable_c4w12.lt`). qfix52: an A₅ witness on 5 points (accepted by
  the checker); the three S₅ actions searched to exhaustion (1.1·10⁶, 6.3·10⁵, 3.0·10⁵ nodes), no witness. cdeg51:
  no split action of degree 2 (r₂ = 0), one of degree 3 (d = 3; walk49: Δ₃ = 2), so the index-2 case of Lemma 2.1
  (ρ(H_Σ) ≤ A₅, which would be a degree-2 certificate) does not arise: **C4w12 ∉ 𝒬_{S₅}**.
* **Second check (GAP).** Γ simplifies to 3 generators; `GQuotients` finds 9 epimorphisms onto A₅ up to
  automorphisms, with boundary images of orders 6, 4, 10, 10, 10, 10, 10, 6, 6 (all proper), and **no epimorphism
  onto S₅**: C4w12 is outside 𝒬_{S₅} because S₅ is not a quotient of its Γ at all.
* **Membership in C4's class (computed, independent verifier).** `walk53 … --target … --path` replays the walk
  (seed 2, mu = 1, walk 6, step 1,769) and loop-erases it: 176 moves (T 63, T⁻¹ 61, N 16, N⁻¹ 26, L 8, L⁻¹ 2) from
  C4's spine (V = 8) to C4w12, all inside V ≤ 13 (`certificates/round53_stable_c4w12.path`). **Round 33's verifier**
  (`round33_stable_pathverify.py --cand C4`, Python only, independent of the C++ move engine): "path: 176 moves, every
  step confirmed in both directions; V 8 → 12"; end polyhedron χ = 1, H₁ = H₂ = 0, tw = 2; Round 31's certifier
  accepts the start against C4's presentation (its randomised AC search does not reduce the end's read-back
  presentation ⟨a, b | bAbbbABaBaBA, bABaaBA⟩ within 3,000 attempts; membership rests on the verified moves).
* **Consequence.** 𝒬_{S₅} is not constant on C4's class: its slack-2 component lies in 𝒬_{S₅}, C4w12 does not. A
  fixed-S₅ persistence argument for C4 (Round 51's Corollary S3 with G = S₅) is impossible. C4w12 itself has a
  degree-3 certificate, so nothing changes for C4's status.

### 2.4 Discussion (heuristic)

A₅ fails on R107's class at tw = 3 (Round 51 and 16 new members here), S₅ fails on C4's class at tw = 2, each time
at V₀ + 2 … V₀ + 6 and at the lowest tw met. On every class with tw ≥ 4 tested so far both quotients occur: many
twisted cells mean many generators of Γ and an abundance of homomorphisms onto any small group, so membership there
carries little information; the low-tw members decide, and among them single quotient types fail. This is what one
expects if no fixed finite group is a quotient type of a whole candidate class: certificates then vary from member
to member (Corollary S3 allows that), and persistence would need an invariant of the class that produces a
certificate on each member, not a fixed quotient. No such invariant was found; for C4 and S₅ none exists.

## 3. The certificate degree in B³'s class (Q3)

### 3.1 B³'s V ≤ 6 component and its dihedral defects (computed, step `bing6`)

`down51 search b3.txt Bing 6 T,Tinv,N,Ninv,L,Linv --dumptw 2`: **exhausted, 1,795,452 classes** (V = 1: 2, 2: 17,
3: 239, 4: 4,676, 5: 109,080, 6: 1,681,438; 281 s); tw = 0: 7,105, tw = 1: 61,288, tw = 2: 238,176. walk49 `dtest`
(dihedral defects by linear algebra mod p, Theorem C) on the tw = 2 classes:

| V | tw = 2 classes | Δ₃ > 0 | Δ₅ > 0 (Δ₃ = 0) | Δ₇ > 0 (Δ₃ = Δ₅ = 0) | Theorem C | none of these |
|---|---|---|---|---|---|---|
| 2 | 6 | 1 | 0 | 0 | 1 | 4 |
| 3 | 89 | 5 | 2 | 0 | 0 | 82 |
| 4 | 1,468 | 68 | 8 | 2 | 10 | 1,380 |
| 5 | 23,387 | 749 | 148 | 13 | 0 | 22,477 |
| 6 | 213,226 | 6,803 | 1,118 | 168 | 206 | 204,931 |
| all | 238,176 | 7,626 | 1,276 | 183 | 217 | 228,874 |

On the 228,874 survivors, dtest at p = 11, 13, 17, 19, 23, 29, 31, 37, 41: **exactly two classes have a dihedral
defect, Δ₁₁ = 2, both with V = 6** (`results/round53_stable_d11.lt`); none at any other of these primes. The 61,288
tw = 1 classes have no dihedral defect at p ≤ 41 and none satisfies Theorem C.

### 3.2 Two classes with d = 11 (computed, step `d11`)

For both classes:
* **No certificate of degree ≤ 6** (cdeg51: exhaustive enumeration of the transitive actions of degree 2 … 6).
* **Every subgroup of index 2 … 10 is supplemented by H_Σ** (`experiments/round53_stable_lowidx.py`: Round 48's Γ
  and H_Σ, GAP `IsomorphismSimplifiedFpGroup` (3 generators), `LowIndexSubgroupsFpGroup` up to index 10, the H_Σ-orbits
  on every coset space; 1 min 49 s for both): conjugacy classes of subgroups of index 2, …, 10: **3, 1, 3, 1, 3, 1, 3,
  1, 3, none a certificate**. These are the numbers for ℤ/2 ∗ ℤ/2 (index m even: ⟨(ab)^{m/2}⟩ and two dihedral
  classes; m odd: one); since Γ maps onto ℤ/2 ∗ ℤ/2 (§3.5), every transitive Γ-set of degree ≤ 10 comes from the
  infinite dihedral quotient, and H_Σ is transitive on all of them. For the first class the same program up to index
  11 (14 min): 96,616 classes of index 11, **92,820 of them certificates** (images: S₁₁ 67,518, A₁₁ 25,190, M₁₁ 66,
  PSL(2, 11) 44, D₁₁ 2), still none below 11.
* **A degree-11 certificate**: GAP `GQuotients` onto D₁₁ (on 11 points) gives 3 epimorphisms; for two of them ρ(H_Σ)
  has order 2 (orbits 1, 2, 2, 2, 2, 2): split. Their BCERT lines (images of all edges in terms of the original
  generators) are **accepted by Round 48's line checker** (`certificates/round53_stable_d11_bcert.txt`, rows 1–2).
  D_p for p = 13, 17, 19, 23: one epimorphism each, H_Σ transitive.
* Hence **d = 11 for both classes** (computed inputs; the step from them to d = 11 is **Lean**
  `degree_eq_of_dihedral`). Round 52's maximum on B³'s V ≤ 5 component was 7.
* Γ (simplified): ⟨g₁, g₂, g₄ | g₁², g₂², g₂ g₄⁻⁵ g₁ g₂ g₄⁶ g₁⟩ and ⟨g₁, g₂, g₄ | g₁², g₂², g₄⁵ g₂ g₁ g₄⁻⁶ g₂ g₁⟩,
  i.e. Γ ≅ Γ₅ (§3.5); H₁(Γ) = (ℤ/2)².

### 3.3 The d = 7 classes at V ≤ 6 (computed, step `d7`)

Of the 183 classes with Δ₇ > 0 = Δ₃ = Δ₅ (and no Theorem C), cdeg51 finds a degree-5 certificate for 41 and **no
certificate of degree ≤ 6 for 142** (V = 4: 2, V = 5: 9, V = 6: 131). All 142 have a split D₇ quotient (GAP; 142 / 142
certificate lines accepted, `certificates/round53_stable_d7_bcert.txt`), so **d = 7 for all 142** (none of degree
≤ 6, one of degree 7; no low-index computation is needed). Simplified presentations: of 22 inspected (Round 52's ten
at V ≤ 5 and the first twelve of the 142, which overlap), 20 are Γ₃ = ⟨a, b, t | a², b², b t⁻³ a b t⁴ a⟩ after
renaming, inversion, cyclic permutation, t ↦ t⁻¹ and the substitutions t ↦ t b or b ↦ b a; two have other relators
((b a t⁻¹ a b t)³ b t, and one with a single visible involution); whether those two are isomorphic to Γ₃ was not
decided.

### 3.4 Beyond V = 6 (computed, step `dsearch`; partial)

`experiments/round53_stable_dsearch.cpp` (`dsearch53`): breadth-first search over all six moves inside V ≤ CAP and
tw ≤ 2 (polyhedra with more twisted cells are not entered), testing every tw = 2 class for dihedral defects at
p = 3 … 41 (walk49's dtest, included verbatim). From the two Δ₁₁ classes with CAP = 7 (stopped by hand after 470 s
and 2.47 million classes; everything reached lies in B³'s class): 58 classes whose least defect prime is ≥ 11
(V = 6: 10, V = 7: 48):

| defect | V | classes | no certificate of degree ≤ 6 (cdeg51) | d |
|---|---|---|---|---|
| Δ₁₁ = 2 | 6 | 8 | 2 (the pair of §3.2) | 11 (2); 4 (6) |
| Δ₁₁ = 2 | 7 | 47 | **14** | **11** (14); 4 (33) |
| Δ₁₃ = 2 | 6, 7 | 2 + 1 | 0 | **4** |

All 16 classes without a small certificate have a split D₁₁ quotient (16 / 16 BCERT lines accepted,
`certificates/round53_stable_d11_bcert.txt`) and simplified presentations that are Γ₅ up to the operations of §3.3 (14) or
⟨a, b, t | a², b², (t a b t⁻¹ a b)⁵ t⟩ (2), which also maps onto D₁₁ with a ↦ 1 (killing a: s = t b t⁻¹ b satisfies
t = s⁻⁵ and b s b = s⁻¹, hence b t b = t⁻¹, s = t², t¹¹ = 1). For the 14 new ones (V = 7) GAP low index up to index
10 (11 min 34 s) gives, for every class, 3, 1, 3, 1, 3, 1, 3, 1, 3 conjugacy classes of index 2 … 10 and no certificate;
with the D₁₁ certificates, **d = 11 for all 16** (two with V = 6, fourteen with V = 7). The three Δ₁₃ classes have
Γ = ⟨a, b, t | a², b², (a b t⁻² a b t³)² a b t⁻² a b t⟩ (V = 6) or a 4-generator group (V = 7), and a degree-4
certificate: **a dihedral defect at p does not force d = p** (it gives a certificate of degree p; smaller ones may
exist).

### 3.5 The groups Γ_n (proved; conjectured)

Let **Γ_n = ⟨a, b, t | a², b², b t⁻ⁿ a b tⁿ⁺¹ a⟩** (n ≥ 1). Abelianised, the relator gives t = 0, so
Γ_n^{ab} = (ℤ/2)².

**Proposition 3.1 (proved; the key steps in Lean: `gamma_rel_dihedral`, `dihedral_satisfies`).**
Γ_n/⟨⟨a⟩⟩ ≅ D_{2n+1} ≅ Γ_n/⟨⟨b⟩⟩. *Proof.* Killing a leaves ⟨b, t | b², b t⁻ⁿ b tⁿ⁺¹⟩. With c(x) = b x b⁻¹:
c(tⁿ) = tⁿ⁺¹, so tⁿ = c(c(tⁿ)) = c(tⁿ⁺¹) = tⁿ⁺¹ c(t), i.e. c(t) = t⁻¹; then tⁿ⁺¹ = c(tⁿ) = t⁻ⁿ, so t^{2n+1} = 1: the
dihedral relations (Lean: in any group). Conversely sr 0, r 1 ∈ D_{2n+1} satisfy the relations (Lean), so the
quotient is D_{2n+1}. Inverting the relator and exchanging a and b gives the same for b. ∎

**Proposition 3.2 (proved).** a ↦ x, b ↦ y, t ↦ (xy)⁻² defines a surjection of Γ_n onto ℤ/2 ∗ ℤ/2 = ⟨x, y | x², y²⟩
for every n. *Proof.* With r = xy one has x r x = y r y = r⁻¹ and y x = r⁻¹; for t ↦ r^k the relator maps to
r^{nk} (y x y) r^{(n+1)k} x = r^{nk−1} y r^{(n+1)k} x = r^{−k−2}, which is 1 for k = −2; x and y generate. ∎

So for every prime p dividing 2n + 1, Γ_n has two dihedral quotients D_p (a ↦ 1 or b ↦ 1) besides those through
ℤ/2 ∗ ℤ/2: these give the dihedral defect Δ_{2n+1} = 2 observed for n = 3 and n = 5; in all classes computed
ρ(H_Σ) has order 2 in them (split), a certificate of degree 2n + 1 when 2n + 1 is prime (**Lean** `dihedral_split`).
For n = 5 the low-index counts of §3.2 show that every transitive Γ₅-set of degree ≤ 10 factors through
ℤ/2 ∗ ℤ/2; there H_Σ is transitive as soon as its image in ℤ/2 ∗ ℤ/2 is everything.

**Conjecture 3.3.** For every n ≥ 3, B³'s class contains special spines with Γ ≅ Γ_n (observed: n = 3 from V = 4,
n = 5 from V = 6), and for those with 2n + 1 = p prime, d = p. Then the least certificate degree is unbounded on B³'s
class (Round 52 expected this heuristically). **Open:** an explicit construction of such spines for all n (the data
suggest one more vertex per step of n), and a proof that every subgroup of Γ_n of index ≤ 2n factors through
ℤ/2 ∗ ℤ/2 and that H_Σ maps onto it (computed for n = 5).

### 3.6 Lean (`lean/ACResearch/Round53/StableDihedral.lean`)

Namespace `ACResearch.Round53.StableDihedral`, imports `ACResearch.Round52.StableDegree` and Mathlib's dihedral
groups; no `sorry`, no `native_decide`, no warnings. `lake build ACResearch.Round52.StableDegree`, then
`nice -n 5 lake env lean ACResearch/Round53/StableDihedral.lean` (`results/round53_stable_lean.txt`).

| theorem | statement | `#print axioms` |
|---|---|---|
| `degree_eq_of_low` | every subgroup of finite index < p supplemented by H, and a G-set with exactly p points carrying a split orbit ⇒ split finite G-sets with ≤ n points exist iff p ≤ n (d = p) | propext, Classical.choice, Quot.sound |
| `not_transitive_of_card_lt` | if the image of H in Perm X has fewer elements than X, no H-orbit is all of X (helper `orbit_card_le`) | propext, Classical.choice, Quot.sound |
| `split_of_transitive_small` | a transitive action on a finite X in which H has fewer than \|X\| images is split | propext, Classical.choice, Quot.sound |
| `dihMulAction`, `r_smul`, `sr_smul` | D_p acts on ZMod p by r i • x = x + i, sr i • x = −i − x | (definitions) |
| `dihedral_split` | p ≥ 3, φ : G ↠ D_p with φ(H) ⊆ {1, sr i}: the action on ZMod p through φ is transitive and split | propext, Classical.choice, Quot.sound |
| `degree_eq_of_dihedral` | **the plan's criterion**: all subgroups of index < p supplemented + a split dihedral quotient on p points ⇒ d = p | propext, Classical.choice, Quot.sound |
| `gamma_rel_dihedral` | in any group, b² = 1 and b t⁻ⁿ b tⁿ⁺¹ = 1 imply b t b⁻¹ = t⁻¹ and t^{2n+1} = 1 | propext, Quot.sound |
| `dihedral_satisfies` | sr 0, r 1 ∈ D_{2n+1} satisfy b² = 1 and b t⁻ⁿ b tⁿ⁺¹ = 1 | propext, Classical.choice, Quot.sound |

## 4. Files and reproduction

`bash experiments/round53_stable_runs.sh STEP S`, STEP = build, ckval, slack3, dump2, qfix2, walks, walkq, c4w12,
r107gap, bing6, d11, d7, dsearch, lean; heavy jobs under `nice -n 10`, `ulimit -v 3000000`, one at a time. Inputs:
Round 52's stable scratch (spine files; E562v13).

Programs (new): `experiments/round53_stable_down.cpp` (`down53`, §1.1), `experiments/round53_stable_walk.cpp`
(`walk53`, §2.2–2.3), `experiments/round53_stable_dsearch.cpp` (`dsearch53`, §3.4),
`experiments/round53_stable_lowidx.py` (least certificate degree by GAP low index on a simplified presentation;
`--dihedral p` certificates, §3.2), `experiments/round53_stable_pres.py` (simplified presentations),
`experiments/round53_stable_runs.sh`.

Lean: `lean/ACResearch/Round53/StableDihedral.lean`.

Results: `results/round53_stable_down.txt` (§1), `results/round53_stable_qfix.txt` and
`results/round53_stable_qfix_lines.txt.gz` (§2.1–2.2, per-class qfix lines), `results/round53_stable_walk.txt` and
`results/round53_stable_walk_low.lt.gz` (§2.2, the 7,980 tested classes), `results/round53_stable_c4w12.txt` and
`results/round53_stable_c4w12.lt` (§2.3), `results/round53_stable_degree.txt` (§3), class lists
`results/round53_stable_d11.lt` (2), `results/round53_stable_d7.lt` (142), `results/round53_stable_c7_d11.lt` (16),
`results/round53_stable_d13.lt` (3), `results/round53_stable_lean.txt`.

Certificates (check with `python3 -B experiments/round48_stable_bcheck.py FILE`, after `gunzip` where compressed; all
lines accepted): `certificates/round53_stable_qfix_slack2_S5_bcert.txt.gz` (72,718 lines; AK3, C4, R137small
slack 2), `certificates/round53_stable_walk_low_bcert.txt.gz` (15,943), `certificates/round53_stable_d11_bcert.txt`
(16), `certificates/round53_stable_d7_bcert.txt` (142), `certificates/round53_stable_qfix_U18a_S5_bcert.txt.gz`
(80,492; U18asmall slack 2); `certificates/round53_stable_c4w12.path` (176
moves C4 → C4w12; check with `python3 -B experiments/round33_stable_pathverify.py FILE --cand C4`).

## 5. Leads for Round 54

1. **Unbounded certificate degree in B³'s class.** Find the moves that take a Γ₃ spine (V = 4) to a Γ₅ spine (V = 6
   or 7) and iterate them, to get spines P_n with Γ(P_n) ≅ Γ_n for all n; then prove that every subgroup of Γ_n of
   index ≤ 2n factors through ℤ/2 ∗ ℤ/2 (Proposition 3.2) and that H_Σ maps onto it, so that d(P_n) = 2n + 1 for prime
   2n + 1 by `degree_eq_of_dihedral`. A Γ₆ spine (Δ₁₃ = 2 and no certificate below 13; the Δ₁₃ classes found here
   are not of this kind) is the next data point.
2. **Quotient types are not class invariants (A₅ on R107, S₅ on C4).** Test the other candidates' classes at low tw
   (walks biased to tw ≤ 3 at V₀ + 4 … V₀ + 8) for members outside 𝒬_{S₅}, and test which groups survive on all
   low-tw members found (PSL(2, 7), PSL(2, 8), PSL(2, 11), A₆ by qfix-style searches). Persistence now needs an
   invariant that produces a possibly different certificate on each member.
3. **Slack 3 with checkpoints.** Five spines are locally minimal at slack 3; continue with R107small (cap 13),
   V22small (cap 16), E562v13 (cap 16) using `down53` in 60–90-minute segments; AK3 at slack 4 needs a disk-backed
   fingerprint table.
