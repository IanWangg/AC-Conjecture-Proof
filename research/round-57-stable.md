# Round 57 — `stable` track: a cone-class calculus for the steps that change Γ (the Return Lemma; group steps in Lean); it does not decide (b) by itself (1,922 of 3,750 raised tw-4 exits of AK3's tw-2 members have a pair quotient without A₅), but no excursion realises a bad return: every explored tw-4 component returns one Γ-type (AK3 and B³), and 449 N-excursion components of AK3's class return 255,197 distinct tw-2 classes in 10 A₅-types, all with A₅, none with tw ≤ 1 (AK3's class has ≥ 12 tw-2 components; the weakest types 376/1 and 616/3 are never left); R107small's slack-3 tw-2 stratum: 65,957 classes, nine types, (a) and (b) hold; E562's type pairs are discovered in parallel blocks

No disproof is claimed. No candidate is eliminated and none is separated from B³'s class. Properties (a) and (b)
remain unproved and unrefuted for AK3's class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable57`;
every command is a step of `experiments/round57_stable_runs.sh` (`bash experiments/round57_stable_runs.sh STEP S`).
Notation as in [round-56-stable](round-56-stable.md): P a contractible special polyhedron, tw(P) its number of
twisted cells, Γ(P) = ⟨X | r_f (f untwisted), r_f² (f twisted)⟩ (X the non-tree edges of a spanning tree of the
singular graph), the **cone element** κ_f = r_f of a twisted cell f and its **cone class** (the normal closure
⟨⟨κ_f⟩⟩); T, N, L̃ the moves of Round 35's engine and their inverses; a *tw-k component* is a component of the
graph on the tw-k members of a class under T^{±1} and the twist-preserving L̃^{±1} (Γ with its cone classes is
constant on it: Round 56, Theorem 2.1 and Corollary 2.2). An **excursion** from a tw-2 member P is a path that
leaves tw 2 by one move (to a member Q of a tw-k component C, k ≠ 2), moves inside C, and comes back to tw 2 by one
move; the tw-2 class reached is a **return**. Properties (Round 55): (a) no tw-2 member of the class has a neighbour
with tw ≤ 1; (b) every tw-2 member lies in 𝒬_{A₅}, i.e. (Round 56, Lemma 1.1) Γ maps onto A₅. Γ-types are written
`|Hom(Γ, A₅)|/#Epi(Γ, A₅)/Aut` (e.g. 376/1: one A₅ class), with a third entry for PSL(2, 7) where used.

## 0. Summary

1. **The Return Lemma (proved, given Round 36's Proposition 2.1 and Round 56's Theorem 2.1; group steps in Lean
   `Round57.StableCone`; §1).** Let C be a tw-k component with group Γ(C) and cone classes κ₁, …, κ_k, and let P′
   be a tw-2 polyhedron one move away from a member of C. Then (i) after a lowering L̃⁻¹ (k = 4),
   Γ(P′) ≅ Γ(C)/⟨⟨κ_i, κ_j⟩⟩ for some pair i ≠ j; (ii) after N⁻¹ at a vertex where neither twisted cell of P′ has an
   odd number of corners, Γ(P′) ≅ Γ(C)/⟨⟨κ(S)⟩⟩ for some S with |S| = k − 2; (iii)/(iv) after N⁻¹ with one such
   cell, or after N with no newly twisted cell, Γ(P′) has a one-cone quotient Γ(P′)/⟨⟨κ⟩⟩ ≅ Γ(C)/⟨⟨κ(S)⟩⟩ with
   |S| = k − 1, so #Epi(Γ(P′), G) ≥ #Epi(Γ(C)/⟨⟨κ(S)⟩⟩, G). So **the tw-2 groups one lowering move below a tw-4
   component are among its six "pair quotients"**, and an A₅-count calculus for exits and returns is a count of
   epimorphisms of Γ(C) sorted by which cone elements they kill (the **cone profile**; Lean `homKillEquiv`).
2. **The calculus alone does not prove (b) (computed; §2).** Cone profiles of all 4,426 exits with tw 3, 4, 5 of 72
   representatives of the eight A₅-types of AK3's slack-3 tw-2 stratum: every exit group maps onto A₅, but **1,922
   of the 3,750 raised tw-4 exits have a pair quotient with no A₅ quotient** (18 of 52 tw-3 exits and 589 of 624
   tw-5 exits have a (k − 2)-cone quotient without one), and no (k − 1)-cone quotient maps onto A₅ for 49 / 3,599 /
   441 of them. Every A₅- and PSL(2, 7)-epimorphism of every tw-2 member tested sends both cone elements to
   involutions (mask ∅; AK3's spine, the 72 representatives, three members of each of E562's eight types). So (b)
   cannot follow from Γ(C) alone: it would need that the bad pairs are never killed by a realisable move.
3. **Rigidity of L̃-excursions (computed; conjectured in general; §3.1).** 120 tw-4 components raised from AK3's
   tw-2 members (1,500 members each, V ≤ 14) have 42,956 returns (26,848 distinct tw-2 classes), all by L̃⁻¹, and
   **every component returns exactly one Γ-type**: the bad pairs are never realised. The same holds in B³'s class
   (24 of 60 components of P_7's members with tw-2 returns; one type each). Conjecture R: an L̃-excursion never
   changes Γ, so Γ changes only along N-excursions. In the control, one of B³'s 60 tw-4 components also has 74
   returns to tw 1 (N and N⁻¹); AK3's 120 have none.
4. **N-excursions in AK3's class (computed; §3.2–3.3).** 222 odd-tw components (all 52 tw-3 exits, 80 / 60 / 30
   sampled tw-5 / 7 / 9 exits; 1,500 members each, V ≤ 14): 200,162 returns, **156,042 distinct tw-2 classes, none
   with tw ≤ 1, all with an A₅ quotient**, in **ten A₅-types**: the eight of Round 56 and two new ones, 1456/8 (184
   classes) and 1216/6 (6), reached through tw-3 components from types 1816/13 and 1096/5. With PSL(2, 7) counts the
   type 616/3 splits further (members with 0, 4 and 9 PSL(2, 7) classes; GAP second check), **so AK3's class has at
   least twelve tw-2 components**. The two weakest A₅-types are closed in the data: every return from 376/1 (via tw
   5, 7, 9; 9,785 returns) and from 616/3 (via tw 3, 5, 7, 9; 31,649) has the starting A₅-type. A second generation
   (§3.3) from the least members of 1456/8, 1216/6, 376/1 and 616/3 (227 components, 800 members each, V ≤ 15):
   104,715 distinct tw-2 classes (255,197 with those of §3.2), none with tw ≤ 1, all in known A₅-types; 1456/8
   returns to 1816/13 and 1216/6 to 1096/5, while 376/1 and 616/3 again return only themselves (31,242 and 43,521
   returns).
5. **E562's eight types (computed; §4; the pairing is not explained).** Every A₅- and PSL(2, 7)-epimorphism of
   three members of each type sends both cone elements to involutions. In the order in which Round 56's search met
   them, the type-I and type-II classes come in consecutive blocks of equal length (I273 II273, I264 II264, I324
   II324, …), and likewise III/IV and V/VI: the two types of a pair are found in parallel. A pair is not one
   excursion apart: the first nine type-I and nine type-II classes have no common neighbour (all 18 have the same
   166-neighbour profile), and all 278 N-excursion components started from three members of each type return only
   their own type (139 + 139), with different component sizes on the two sides. Heuristic: an involution of the
   search tree (two parallel subtrees that differ in a region the later moves do not touch) that changes Γ.
6. **Slack data (computed; §5).** R107small at slack 3 rerun with a tw-2 dump: exhausted in 3,968 s with exactly
   Round 54's counts (781,783 stored, 17,420,632 at V = 13, least V 10, least tw 2). Its **65,957 tw-2 classes**
   (72 / 3,014 / 62,871 at V = 11 / 12 / 13) fall into **nine A₅-types, all with an A₅ quotient** (least: 736/3,
   340 classes), and **none has a one-move neighbour with tw ≤ 1**; so (a) and (b) hold on R107small's slack-3 tw-2
   stratum, which has at least nine tw-2 components. E562v13 at slack 3, segment 3 (40 minutes from Round 56's
   checkpoint): 12 new tw-2 members (V = 16), **6 of type I and 6 of type II** — again a balanced pair — none with a
   neighbour of tw ≤ 1; E562's class now has 5,249 known tw-2 members; least V still 13.
7. **Lean (§6).** `lean/ACResearch/Round57/StableCone.lean`: `tietzeTwist` (the substitution step of Round 56's
   Theorem 2.1), `lowerPair` (Proposition 2.3 / Return Lemma (i)), `killBigon` (the N-correspondence), `unsquare`,
   `homKillEquiv` and `homKillEquiv_surjective` (the cone-profile identity); standard axioms only.

## 1. The Return Lemma

**Setting.** For a set S of twisted cells write Γ_S(P) = Γ(P)/⟨⟨κ_f : f ∈ S⟩⟩; by `unsquare` (iterated),
Γ_S(P) = ⟨X | r_f (f untwisted or f ∈ S), r_f² (f twisted, f ∉ S)⟩, the group of P with the cells of S declared
untwisted. Round 36, Proposition 2.1(a): N_v replaces v by v1, v2 and creates a twisted bigon x with cone element
y = e2; the old cells keep their corner sequences away from v, f flips iff c_v(f) is odd, and
Γ(N_v Q) = ⟨X, y | y², r̂_f^{1+tw′(f)}⟩ where r̂_f is r_f with y inserted at the corners of f at v on the sheets c, d.
Round 36, Proposition 2.1(b) and Round 56, Proposition 2.3: a raising L̃ (corner cell f₂ untwisted) gives
Γ(L̃P) = ⟨X, y | y², (u y)², r_f^{1+tw(f)} (f ≠ f₂)⟩ (u a rotation of r_{f₂}), with cone elements y (bigon g) and u y
(cell f₂).

**Lemma 1.1 (N-correspondence; proved given Proposition 2.1(a); group step Lean `killBigon`, `unsquare`).** Let
Q′ = N_v Q, F the cells with c_v(f) odd, F₋ = F ∩ twisted(Q), F₊ = F ∩ twisted(Q′), U = twisted(Q) ∖ F. For every
S ⊆ U,
  Γ(Q′)/⟨⟨y, κ(F₊ ∪ S)⟩⟩ ≅ Γ(Q)/⟨⟨κ(F₋ ∪ S)⟩⟩ ≅ ⟨X | r_f (f ∉ U ∖ S), r_f² (f ∈ U ∖ S)⟩.

*Proof.* Killing y deletes the inserted letters (`killBigon`: ⟨X, y | y, y², R̂⟩ ≅ ⟨X | kill(R̂)⟩, and
kill(r̂_f) = r_f), so Γ(Q′)/⟨⟨y⟩⟩ = ⟨X | r_f^{1+tw′(f)}⟩. The old cells split into those untwisted in both, F₋
(untwisted in Q′), F₊ (untwisted in Q) and U (twisted in both). Unsquaring (`unsquare`) the relators of F₊ ∪ S on the
left and of F₋ ∪ S on the right leaves on both sides r_f for every old cell outside U ∖ S and r_f² on U ∖ S. □

**Return Lemma 1.2 (proved given Proposition 2.1 and Round 56's Theorem 2.1; group steps Lean `lowerPair`,
`killBigon`, `unsquare`, `homKillEquiv`).** Let C be a tw-k component (k ≥ 3), Γ(C) its group with cone classes
κ₁, …, κ_k (well defined: T keeps the orbifold, and the isomorphism of Theorem 2.1 carries the cone classes of L̃P
bijectively to those of P), and P′ a tw-2 polyhedron obtained from a member Q′ of C by one move. Then one of:
 (i) L̃⁻¹ (k = 4): Γ(P′) ≅ Γ(C)/⟨⟨κ_i, κ_j⟩⟩ for the two cone classes of the bigon g and the corner cell f₂ of Q′;
 (ii) N⁻¹ (Q′ = N_w P′) with F₋ = ∅: Γ(P′) ≅ Γ(C)/⟨⟨κ(S)⟩⟩ with S = {y} ∪ F₊, |S| = k − 2;
 (iii) N⁻¹ with F₋ = {f}: Γ(P′)/⟨⟨κ_f⟩⟩ ≅ Γ(C)/⟨⟨κ(S)⟩⟩, |S| = k − 1;
 (iv) N (P′ = N_v Q′) with F₊ = ∅: Γ(P′)/⟨⟨y⟩⟩ ≅ Γ(C)/⟨⟨κ(S)⟩⟩, S = F₋, |S| = k − 1;
 (v) N with |F₊| = 1, or N⁻¹ with |F₋| = 2: the correspondence relates two trivial groups (no information).
In (iii) and (iv), #Epi(Γ(P′), G) ≥ #Epi(Γ(C)/⟨⟨κ(S)⟩⟩, G) for every group G.

*Proof.* (i) Prop. 2.3 (`lowerPair`: ⟨X, y | y², (u y)², y, u y, R⟩ ≅ ⟨X | u, R⟩) and Γ(Q′) ≅ Γ(C) with cone classes.
(ii)–(v): Lemma 1.1 with S = ∅, applied to (Q, Q′) = (P′, Q′) for N⁻¹ and to (Q′, P′) for N, with the counts
tw(N_v Q) = tw(Q) + 1 + |F₊| − |F₋| (Round 55, Lemma 1.1): for N⁻¹, k = 3 + |F₊| − |F₋|; for N, 2 = k + 1 + |F₊| − |F₋|,
so F₊ = ∅ forces |F₋| = k − 1, and |F₊| = 1 forces F₋ = all k cone classes (the trivial group π₁ = 1 on both sides).
The inequality: an epimorphism of the one-cone quotient is an epimorphism of Γ(P′) (`homKillEquiv`,
`homKillEquiv_surjective`). □

**Corollary 1.3 (the A₅-count calculus).** For a tw-k component C let its **A₅ cone profile** be the function
m ↦ #{ρ : Γ(C) ↠ A₅ with {i : ρ(κ_i) = 1} = m}/|Aut A₅| on subsets m. Then the number of A₅-epimorphisms (up to
Aut) of the group of a return of type (i) or (ii) is Σ_{m ⊇ S} profile(m) for the killed set S (|S| = k − 2), and
for types (iii), (iv) that sum (|S| = k − 1) is a lower bound. In particular: *if every (k − 2)-cone quotient of
Γ(C) maps onto A₅, every return of type (i)/(ii) from C satisfies (b); if every (k − 1)-cone quotient does, so does
every return of type (iii)/(iv)*. Type (v) returns are not controlled.

**What is not covered.** Which S occur is a question about the polyhedra in C (realisability), not about Γ(C):
the lemma bounds the set of possible return groups by Γ(C) and its cone classes, and says nothing about returns of
type (v) or about the part of #Epi(Γ(P′), A₅) where the new cone element y is not killed.

## 2. Cone profiles of the exits of AK3's tw-2 members (computed; step `profiles`)

`experiments/round57_stable_cone.cpp` (`cone57`) enumerates every homomorphism Γ → G of a presentation written by
Round 56's `gamma.py` (the depth-first search of `round56_stable_epi.cpp`, copied) and sorts the epimorphisms by
their kill mask over the twisted relators (which `gamma.py` keeps in cell order); `--profile 1` adds, for each k,
the least count over k-sets and the list of (tw − 2)-sets with count 0. Second check: on all 72 representatives and
the AK3 spine the mask totals equal `epi56`'s epis/Aut, and for the explored tw-4 exits the pair counts contain the
count of the tw-2 member they were raised from (Prop. 2.3).

Representatives: 12 random members (seed 5701) of each A₅-type of AK3's 81,830 slack-3 tw-2 members (all 6 of
376/1 and of 1576/11; 72 in all). Their one-move exits (`nbr56`, no cap): T 1,391 and Tinv 34 and L 482 to tw 2; L
3,750 to tw 4; N 51 / 595 / 1,044 / 429 to tw 3 / 5 / 7 / 9; Ninv 1 / 29 / 17 to tw 3 / 5 / 7; nothing below tw 2.
(Unlike the 376/1 members of Round 56, members of types 616/3, 1096/5 and 1816/13 do have N-exits to tw 3.)
Cone profiles (A₅) of the 4,426 distinct exits with tw 3, 4, 5 (`results/round57_stable_ak3_exit_cone.txt.gz`):

| exit tw | exits | Γ(Q) ↠ A₅ | some (k − 2)-cone quotient without A₅ | all (k − 1)-cone quotients without A₅ |
|---|---|---|---|---|
| 3 | 52 | 52 | 18 | 49 |
| 4 | 3,750 | 3,750 | **1,922** | 3,599 |
| 5 | 624 | 624 | 589 | 441 |

Example (exit 21, tw 4, V 12, raised from a 376/1 member): masks {∅: 673, {1}: 30, {2}: 30, {1,2}: 1, {3}: 33,
{1,3}: 4, {2,3}: 4, {4}: 32, {3,4}: 3}: the six pair quotients have 1, 4, 4, 3, 0, 0 A₅ classes; the pair {1, 2}
(one class) is Γ of the 376/1 member below, and the pairs {1, 4}, {2, 4} have no A₅ quotient at all. A lowering of
type (i) that killed {1, 4} anywhere in this component would give a tw-2 member of AK3's class outside 𝒬_{A₅}.

At tw 2 every A₅- and PSL(2, 7)-epimorphism of every member tested kills neither cone element (mask ∅ only): AK3's
spine (5 A₅, 14 S₅, 8 PSL(2, 7) classes), all 72 representatives (`results/round57_stable_ak3_reps_cone.txt`), and
three members of each of E562's eight types (`results/round57_stable_e562_typecone.txt`). So the one-cone quotients
("half groups") Γ/⟨⟨κ_i⟩⟩ of these members have no A₅ or PSL(2, 7) quotient, and Corollary 1.3's (k − 1)-criterion is
unavailable for most exits. The representatives also show that the A₅-type 616/3 is not one Γ-type: rows 7, 10, 13
(all V = 10) have 4, 0, 9 epimorphisms onto PSL(2, 7) up to Aut (eight, three and one of the twelve 616/3
representatives); GAP's `GQuotients(S, PSL(2,7))` (GAP's PSL(2, 7), degree 8) on Round 48's presentation gives 4, 0, 9
(`results/round57_stable_gapcheck.txt`). No other A₅-type splits among the 72 (PSL(2, 7) counts: 376/1 0, 1096/5 8,
1216/7 2, 1336/8 5, 1336/9 4, 1576/11 4, 1816/13 8).

## 3. Excursions (computed)

`experiments/round57_stable_comp.cpp` (`comp57`): for each start class (tw k) a breadth-first search over its tw-k
component (moves T, Tinv and the twist-preserving L, Linv; V ≤ cap; at most `maxmem` members), and from every member
every move of the six kinds; each distinct result with tw ≤ 2 is a return (with `--paths`, the move path from the
start as canonical codes). Types of returns by `gamma.py` + `epi56`, tables by `experiments/round57_stable_exctab.py`.

### 3.1 L̃-excursions: one type per component (step `lexc`, control `lexcb3`)

| class | tw-4 components (raised exits) | members explored | returns (all L̃⁻¹) | distinct tw-2 returns | return types per component | returns with tw ≤ 1 |
|---|---|---|---|---|---|---|
| AK3 | 120 of 3,750 (seed 5702) | 1,500 each (V ≤ 14) | 42,956 | 26,848 | **1 in all 120** | 0 |
| B³ (P_7) | 60 of 1,757 (seed 5705) | 1,500 each (V ≤ 14) | 3,982 (24 components) | 2,863 | **1 in all 24** | **74** (N 72, Ninv 2; all in one component) |

The 26,848 AK3 returns cover all eight known types (1096/5: 7,147; 1816/13: 6,346; 616/3: 3,773; 1216/7: 3,248;
1336/9: 3,012; 1576/11: 1,853; 376/1: 800; 1336/8: 669), each component returning one of them (A₅-types; the
PSL(2, 7) refinement of §2 was not computed for the returns). Five further tw-4 components raised from 376/1 members
(4,000 members each) returned 2,173 classes, all of type 376/1: every realised pair has exactly one A₅ class, so the
pairs with no A₅ class (exit 21 has two) are never the realised ones in the data.
**Conjecture R (rigidity; computed evidence only).** Every tw-2 member one lowering L̃⁻¹ below a tw-4 component C₄
has the same Γ (up to isomorphism); equivalently a tw-4 component is adjacent by L̃ to tw-2 components of one group
only. If R holds, Γ changes only along N-excursions (a sharpening of Round 56's Corollary 2.2), and the A₅ question
(b) lives entirely in the N-steps. A proof would need an invariant pairing of the cone classes of a raised component
(the pair (g, f₂) created by L̃ has product u, a cell word: Prop. 2.3); not found (**open**).

### 3.2 N-excursions in AK3's class (step `nexc`)

Starts: all 52 tw-3 exits and random samples (seed 5703) of 80 tw-5, 60 tw-7 and 30 tw-9 exits of the 72
representatives; components to 1,500 members, V ≤ 14. **200,162 returns (N 120,175, Ninv 79,987), 156,042 distinct
tw-2 classes, none with tw ≤ 1**; 206 components return one type, 16 return two. Types of the distinct returns:
1816/13 48,102; 1096/5 47,326; 616/3 23,131; 1216/7 11,564; 1576/11 8,830; 1336/9 7,746; 376/1 7,155; 1336/8 1,998;
**1456/8 184** and **1216/6 6** (new; GAP second check on one member each: 8 and 6). All ten have A₅ quotients; the
least is 376/1 (one class). By Round 56's Corollary 2.2 distinct Γ-types are distinct tw-2 components, so with the
three PSL(2, 7)-subtypes of 616/3 (§2) **AK3's class has at least twelve tw-2 components** (membership: the starts
are one move from members of Round 55's slack-3 stratum of AK3's class; three move paths to each new type, start →
member of the component → return, in `results/round57_stable_newtype_paths.txt`, members in
`results/round57_stable_newtype.lt.gz`).

Return types (A₅) by the type of the starting member (its |Hom(Γ, A₅)|) and the tw of the excursion; each entry
counts returns, distinct within a component (`results/round57_stable_excursions.txt`):

| from type | via tw 3 | via tw 5 | via tw 7 | via tw 9 |
|---|---|---|---|---|
| 376/1 | (no tw-3 exit) | 376/1: 8,502 | 376/1: 969 | 376/1: 314 |
| 616/3 | 616/3: 9,972 | 616/3: 13,603 | 616/3: 5,855 | 616/3: 2,219 |
| 1096/5 | 1096/5: 16,438; **1216/6: 6** | 1096/5: 31,270 | 1096/5: 7,412 | 1096/5: 1,341 |
| 1216/7 | – | 1216/7: 6,547; 1096/5: 12 | 1216/7: 5,667; 1096/5: 1,656 | 1216/7: 1,723 |
| 1336 (/8, /9) | – | 1336/9: 317 | 1336/9: 7,618; 1336/8: 1,671 | 1336/9: 1,684; 1336/8: 327 |
| 1576/11 | – | 1576/11: 6,932; 1096/5: 79 | 1576/11: 4,002; 1096/5: 597 | 1576/11: 999 |
| 1816/13 | 1816/13: 28,190; 1096/5: 561; **1456/8: 187** | 1816/13: 28,236 | 1816/13: 4,094 | 1816/13: 1,162 |

So in the explored region the type graph of AK3's tw-2 components is: 1216/7, 1576/11, 1816/13 ↔ 1096/5 (the
spine's type), 1336/9 ↔ 1336/8, 1096/5 → 1216/6, 1816/13 → 1456/8; the weakest types 376/1 and 616/3 are not left
(computed; a bound for the explored components, not a statement about the class).

### 3.3 Second generation (step `gen1`)

Representatives: the four members of least V of each of 1456/8 (V = 12), 1216/6 (V = 14), 376/1 (V = 10) and 616/3
(V = 9) among the returns of §3.2. Their N / Ninv exits: 27 / 183 / 189 / 141 by N to tw 3 / 5 / 7 / 9, 8 / 4 by Ninv
to tw 3 / 5; 547 distinct starts. Components to 800 members, V ≤ 15; for time only rows 1–227 were run (all 32 tw-3
and all 185 tw-5 starts and 10 tw-7 starts; every component reached 800 members). **166,948 returns (N 111,956,
Ninv 54,992), 104,715 distinct tw-2 classes, none with tw ≤ 1, all with an A₅ quotient, no new A₅-type**: 1456/8
32,237; 616/3 25,121; 1216/6 22,719; 376/1 17,142; 1096/5 4,442; 1816/13 3,054. 194 components return one type, 33
two.

| from type | via tw 3 | via tw 5 | via tw 7 |
|---|---|---|---|
| 1216/6 | 1216/6: 8,330; 1096/5: 318 | 1216/6: 25,584; 1096/5: 4,805 | – |
| 1456/8 | 1456/8: 26,203; 1816/13: 3,030 | 1456/8: 23,410; 1816/13: 505 | – |
| 376/1 | (no tw-3 exit) | 376/1: 31,242 | – |
| 616/3 | – | 616/3: 37,749 | 616/3: 5,772 |

So the A₅-type graph found so far (computed, explored region only) has three parts: {1096/5 (the spine's type),
1216/7, 1576/11, 1816/13, 1216/6, 1456/8}, {1336/9, 1336/8}, and the two closed types 376/1 and 616/3, which no
excursion has left (376/1: 9,785 + 31,242 returns; 616/3: 31,649 + 43,521). They are in AK3's class (Round 55's
search), but how they are joined to the spine's type is not seen within one excursion at these caps (sampled exits,
components cut at 1,500 or 800 members, V ≤ 14 or 15); heuristic: the joining paths change tw more than twice between
visits to tw 2, or need larger V. This is a computed bound, not a statement about the class.

## 4. E562's eight types (computed; steps `e562pair`, `pair`)

Types (Round 56's numbering; |Hom(Γ, A₅)|/#Epi up to Aut, #Epi onto PSL(2, 7) up to Aut): I 616/1, 0; II 736/4, 1;
III 496/1, 2; IV 736/4, 2; V 1216/7, 2; VI 496/2, 4; VII 1216/8, 3; VIII 376/1, 3.

**Cone masks.** For three members of each type (`cone57 … A5,L27`), every epimorphism onto A₅ and onto PSL(2, 7)
has mask ∅: both cone elements go to involutions (`results/round57_stable_e562_typecone.txt`). So the one-cone
quotients Γ/⟨⟨κ_i⟩⟩ of E562's tw-2 members have no A₅ or PSL(2, 7) quotient, and the types are not told apart by
their half groups at these two targets.

**Discovery order.** Run lengths of the types in the order in which Round 56's search dumped them: segment 1
(4,593 classes) `I9 II9 I9 II9 I273 II273 I264 II264 I324 II324 I314 II314 I303 II303 I203 II199 I159 II159 I82 II82
I52 II52 III171 IV174 I21 II18 I18 II18 I26 II26 I18 II18 I10 II10 I12 II12 I8 II17 I9 II9 I6 III3 IV3 III3 IV3`;
segment 2 (644 classes) mostly runs of 3 (55 runs), 6 (20) and 9 (10), with `V33 VI33`, `I27 II27`, `III9 IV9`
twice, `V6 VI6` four times. So the classes of the two types of a pair are met in consecutive blocks of equal length
(the four unequal blocks I203/II199, III171/IV174, I21/II18, I8/II17 make segment 1's totals I 2,120 / II 2,116), and
the blocks of 3 are the three N-moves at one vertex of one tw-odd parent (Round 56: each tw-7 parent of type II has
exactly three moves to tw 2, all N, all of type II; by the Return Lemma 1.2 (iv) each of the three groups modulo its
new cone element y is Γ(parent) modulo six of its seven cone classes).

**Pairs are not one excursion apart.** (i) The first nine type-I and the first nine type-II classes (V = 15) have
**no common neighbour** (pair k with k + 9; 166 neighbours each), while all 18 have the same neighbour profile (T 29
and L 4 to tw 2, L 86 to tw 4, N 6 / 24 / 15 to tw 5 / 7 / 9, Ninv 2 to tw 7). (ii) N-excursions from three type-I
and three type-II members (all their N / Ninv exits: per member 6, 24, 15 to tw 5, 7, 9 and 2 to tw 7 by Ninv; 278
distinct starts; components to 400 members, V ≤ 17): 18,926 N and 27,442 Ninv returns, 14,348 distinct tw-2 classes,
**none with tw ≤ 1**; types (A₅ and PSL(2, 7), all 14,348 typed): I 6,700 and II 7,648, nothing else; **every
component returns one type, its own**: 139 components only I (from the type-I members), 139 only II. (iii) The
complete components on the two sides have different sizes (e.g. 97 complete
components on the type-I side with 32 to 361 members; 85 on the type-II side with 32 to 367), so the pairing is not an
isomorphism of the move graphs near the two types.

**Reading (heuristic).** Equal consecutive blocks mean that the search expands two families of parents in step,
each parent of one family giving as many new tw-2 classes of one type as its partner gives of the other: an
involution of the search tree (two subtrees that differ in a region the later moves do not touch) that changes Γ.
I could not identify the region (**open**); the parent pointers of Round 56's checkpoint would decide it (trace a
type-I class and its block partner back to E562v13 and compare the two paths).

## 5. Slack data (computed)

**R107small at slack 3 (step `r107`).** `down55` with Round 54's parameters plus `--dumptw 2`: **status exhausted**
after 3,968.5 s, with exactly Round 54's numbers (stored 781,783, V = 13 level 17,420,632, expanded 429,613, every
(V, tw) count equal; `results/round57_stable_r107seg.txt`), least V 10, least tw 2, and **65,957 tw-2 classes**
(72 / 3,014 / 62,871 at V = 11 / 12 / 13; `results/round57_stable_r107_tw2.lt.gz`). Step `r107an`: Γ by
`gamma.py`, A₅ counts by `epi56` (all 65,957 complete, Σ a Klein bottle for every class), and the drop test
`nbr56 --twmax 1` (all six move kinds, no cap): **0 neighbours with tw ≤ 1**. The A₅-types:

| type (Hom/Epi up to Aut) | 1816/13 | 1216/7 | 976/6 | 2416/16 | 736/3 | 1696/10 | 1336/7 | 2056/15 | 1336/9 |
|---|---|---|---|---|---|---|---|---|---|
| classes | 36,466 | 19,191 | 6,871 | 2,975 | 340 | 51 | 39 | 21 | 3 |
| of them at V = 11 / 12 | 42 / 1,736 | 24 / 862 | 5 / 285 | 1 / 121 | 0 / 10 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

So **(a) and (b) hold on all 65,957 tw-2 classes of R107small's slack-3 stratum** (computed), and by Round 56's
Corollary 2.2 R107small's class has at least nine tw-2 components, the weakest with three A₅ classes. Second check
of the counts: GAP's `GQuotients(S, AlternatingGroup(5))` on Round 48's independent presentation (`structure`,
`IsomorphismSimplifiedFpGroup`) of one representative of each type gives 13, 16, 7, 6, 10, 9, 7, 3, 15, equal to
`epi56`'s (step `gapcheck`; `results/round57_stable_gapcheck.txt`, with AK3's 1456/8, 1216/6 and 376/1: 8, 6, 1).

**E562v13 at slack 3, segment 3 (step `e562seg3`).** Round 56's checkpoint (728 MB) copied, resumed with
`--timelimit 2400` at cap 16 (the copy deleted after loading), new checkpoint `$S/down/E562v13_c16_s3.ck` (821 MB,
kept in the scratch directory for Round 58). Status timelimit after 6,900.5 s in all: stored 2,954,747, V = 16 level
18,020,914, expanded 302,208, queue 1,512,948 at V = 15; least V 13 (target 12 not reached), least tw 2. The dump
lists 656 tw-2 classes: Round 56's 644 classes of segment 2, met again after the resume, and **12 new ones (V = 16):
6 of type I and 6 of type II**. Step `e562an`: all 656 typed (A₅ and PSL(2, 7); types I 201, II 201, III 51, IV 51,
V 73, VI 73, VII 3, VIII 3), Σ a Klein bottle for all, and `nbr56 --twmax 1`: **0 neighbours with tw ≤ 1**. So E562's
class has 5,249 known slack-3 tw-2 members (the (V, tw) counts (15, 2) 160 + (16, 2) 5,089), in the same eight types,
all with A₅ quotients, none with a drop (`results/round57_stable_e562seg3.txt`,
`results/round57_stable_e562_tw2_s3.txt.gz`). The new members again come as a balanced I/II pair.

AK3 at slack 4 (cap 11) was not run (one heavy job at a time; the slot went to R107small and E562); the
excursion searches of §3 explore AK3's class around 120 + 222 + 227 components (V ≤ 14, 14, 15) instead.

## 5a. Property (a): what the calculus says (proved) and what was not done

A one-move drop from a tw-2 member P is (Round 55, Lemma 1.1) an L̃⁻¹ to tw 0, an N at a vertex with (a, b) = (2, 0),
or an N⁻¹. (1) **L̃⁻¹ drop (proved, given Prop. 2.3; the two group steps are Lean `killBigon` and `unsquare` + `tietzeTwist`):** if P = L̃P″ with tw(P″) = 0 then
Γ(P) = ⟨X, y | y², (u y)², R ∖ {u}⟩ with ⟨X | R⟩ = π₁(P″) = 1, and both half groups are the same group:
Γ(P)/⟨⟨y⟩⟩ ≅ ⟨X | u², R ∖ {u}⟩ ≅ Γ(P)/⟨⟨u y⟩⟩. So a tw-2 member whose two half groups are not isomorphic has no
L̃⁻¹ drop. (2) **N and N⁻¹ drops:** by Lemma 1.1 they relate Γ(P) modulo cone classes to trivial groups, or (N⁻¹ with
F = ∅ onto tw 1) give Γ(P)/⟨⟨y⟩⟩ ≅ Γ(P″) for the tw-1 polyhedron P″; no condition on Γ(P) alone follows. So property
(a) is not a statement about Γ, as Round 56 said, and no invariant of the two twisted cells (such as their boundary
curves on the Klein bottle Σ) was found or tested this round (**open**). The half-group criterion (1) is not usable at
A₅ or PSL(2, 7) on the data, since every epimorphism there has mask ∅ (both half groups have none). Data (computed):
no drop among AK3's 255,197 + 26,848 excursion returns, E562's 14,348 + 656, R107small's 65,957, against 74 returns
to tw 1 in one of B³'s 60 tw-4 components.

## 6. Lean

| file | theorems | axioms |
|---|---|---|
| `lean/ACResearch/Round57/StableCone.lean` | `tietzeTwist`, `lowerPair`, `killBigon`, `unsquare`, `homKillEquiv`, `homKillEquiv_surjective` (and helpers `lift_emb`, `kill_emb`, `hom_mk`, `lift_of_eq_mk`, `lift_some_eq`, `quot_mk`, `quot_surjective`) | propext, Classical.choice, Quot.sound |

Command: `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round57/StableCone.lean`
(5–13 s; output in `results/round57_stable_lean.txt`). The statements are about arbitrary presentations: generators
`Option α` (`none` = the new cone element y), `emb = FreeGroup.map some`, `kill = lift (none ↦ 1, some a ↦ a)`.
Not formalised: Round 36's move formulas and Round 56's Theorem 2.1 (topology), and the computations.

## 7. Files

* Programs: `experiments/round57_stable_cone.cpp` (cone profiles), `experiments/round57_stable_comp.cpp`
  (components and returns), `experiments/round57_stable_exctab.py` (excursion tables),
  `experiments/round57_stable_e562x.py` (E562's excursion types), `experiments/round57_stable_runs.sh` (every command).
* Results: `results/round57_stable_ak3_exit_cone.txt.gz` (cone profiles of the 4,426 exits),
  `results/round57_stable_ak3_reps_cone.txt` (cone masks of the 72 representatives, A₅ and PSL(2, 7)),
  `results/round57_stable_e562_typecone.txt`, `results/round57_stable_excursions.txt` (every excursion table),
  `results/round57_stable_newtype_paths.txt`, `results/round57_stable_newtype.lt.gz` (the 190 classes of the two new
  types), `results/round57_stable_r107seg.txt`, `results/round57_stable_r107_tw2.lt.gz`,
  `results/round57_stable_r107_tw2_A5.txt.gz`, `results/round57_stable_gapcheck.txt` (GAP second checks),
  `results/round57_stable_e562seg3.txt`, `results/round57_stable_e562_tw2_s3.txt.gz` (segment 3 and its types),
  `results/round57_stable_lean.txt`.
* Lean: `lean/ACResearch/Round57/StableCone.lean`.

## 8. Leads for Round 58

1. **Prove Conjecture R** (an L̃-excursion never changes Γ). With R, Γ changes only along N-excursions, where
   Lemma 1.1 is an isomorphism of quotients; then property (b) for AK3 reduces to the N-steps. Approach: the pair of
   cone classes created by a raising L̃ (bigon g and corner cell f₂, product u = a cell word) should be an invariant
   pairing of the four cone classes on the tw-4 component (in the data each component realises only pairs with the
   starting member's type); test it by recording which pair each L̃⁻¹ return kills (`cone57` masks of the return's
   pair, the profile of the component).
2. **A lifting invariant for (b).** In every tw-2 member tested (AK3, E562) every A₅- and PSL(2, 7)-epimorphism sends
   both cone elements to involutions (mask ∅). Prove that an epimorphism with mask ∅ survives an N-excursion (lift
   ρ through Lemma 1.1 with the new cone element y ↦ an involution), or find the excursion where it fails; extend the
   type graph from the weakest types (376/1, the three PSL(2, 7)-subtypes of 616/3, and the new 1456/8, 1216/6) with
   PSL(2, 7) typing of the returns and larger caps.
3. **Slack data.** Trace a type-I class of E562 and its block partner back to E562v13 through the checkpoint's parent
   pointers (the pairing); continue E562v13 from the segment-3 checkpoint; run AK3 at slack 4 (cap 11) with a tw-2 dump
   (not run this round), and the same N-excursion tables for R107small's nine types.
