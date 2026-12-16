# Round 52 — track en: the inputs of Theorem 1.12, frozen-word family tests, raised caps

**No disproof is claimed.** Nothing in this report eliminates a candidate: every end state, coincidence and family-test
element met lies in D, and the finite searches are bounded computations, not finiteness statements.

Labels: **Lean** (theorem name), **proved** (argument written here), **computed** (command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**.

## 0. Summary

| # | Result | Label | § |
|---|--------|-------|---|
| 1 | Round 50's segment-cost tables c₊, c₋ (stretch letter x / X, modes 0 / 1) at the full budget 221 are reproduced **exactly** (every length l ≥ 1, maximal lengths 42 / 41 / 43 / 42) by a second implementation with a different algorithm (excursion grammar + Dijkstra, 30 ms per table) | computed (`round52_en_costgram.cpp`; programmatic diff, 0 differences) | 1.1 |
| 2 | A third implementation (uniform-cost search on exact stack states) agrees with Round 50 on every entry of cost ≤ B for B = 40, 60, 80, 100, 120, all four tables, including the length-0 entry | computed (`round52_en_costdij.cpp`) | 1.1 |
| 3 | Bridge table: j = 0, …, 4 cost 144, 126, 126, 162, 198 for x and X (= Round 51); no bridge of cost ≤ 215 for 5 ≤ j ≤ 12; exact costs j = 5, …, 9: 234, 270, 306, 342, 378; j ≥ 7 (x), j ≥ 8 (X) also excluded by the mode-0 table. So "j = 4: 198" and "> 215 for every j ≥ 5" hold by a second implementation | computed (`round52_en_costgram.cpp … bridge`) + proved (Proposition 1.1) | 1.2 |
| 4 | Stack semantics in Lean: frame lemma, factor-congruence, pumping at a literal x / X, periodic concatenation, the seven bridge witnesses (exact reductions to P^j, costs) | Lean (`Round52.EnStack.frame`, `runAbove_congr`, `pump_x`, `pump_X`, `periodic`, `bridge_x_j0`–`j4`, `bridge_X_j3`, `bridge_X_j4`, `bridge_costs`) | 4 |
| 5 | **Correction to Round 51 §2.2:** `round51_en_frozen.py` read the *least partner* of each component (4th field of the C lines), not the frozen relator (3rd field). The "242 frozen words, 105 Lemma F, 117 others" are least partners; reproduced exactly with `--field 3` | computed (`round52_en_frozen2.py`) | 2.1 |
| 6 | Corrected census. Cl(9, 0): 1,921 frozen class words = 2 torus + 1,455 type F (G_W = F_r ⋊ ℤ, rank = deg Δ in all) + 102 A₊ + 110 A₋ + 252 N; Δ non-cyclotomic for all but 4 (type N, Δ = 1, listed). The 62 cap-L signatures of Round 51: 51,791 frozen words (18 torus, 39,837 F, 1,899 A₊, 1,966 A₋, 8,071 N) | computed (`round52_en_frozen2.py`, exact Fox calculus of Round 51) | 2.2 |
| 7 | For type F frozen words: s ~ t^{±1} in G_W ⟺ the K-parts are ψ-twisted conjugate in K = F_r (one sign fixed by φ) | proved (§2.3); decidability external (BMMV 2006); not implemented | 2.3 |
| 8 | Finite-quotient family test, Cl(9, 0): of 68,655 candidate torus partners (Aut·x⁵y² ∪ Aut·x¹⁷y², length ≤ 48, det ±1, not end states) of the 1,921 classes, **52,531 are separated** from the node partner by homomorphisms to S₅ / S₆ / S₇ (32,957 / 4,895 / 14,679), S₈ separates 10,440 more (all 62,971 certificates re-checked by an independent line checker, 0 failures); **5,684 remain open**; positive control: 0 of the 2,120 known end states separated. The open ones matter: **5,104 of them would carry a hidden reflection outside D** (engine's own `refl_U`), so any one of them in Fam(W, [s]) would eliminate E(9); none of the 68,655 candidates transports into f₁ / f₀ | computed (`round52_en_permsep.cpp`, `round52_en_permcheck.py`, `round52_en_candrefl.cpp`, `round52_en_candframe.py`) | 2.4 |
| 9 | Cl(9, 6) (cap L + 6 = 46): 159,525 nodes, 104,618 classes, 111,481 distinct T(2,·) end states; all reflections in D, 0 frame coincidences, 104,635 family-test triples with g outside D: 0. Whitehead test: every end state in Aut(F₂)·{W_E, R₉}, 222,962 (end state, α) pairs with transported partner in f₁ / f₀ and transported frame in one D-coset. **No elimination** | computed (guarded engine + `round51_en_whitehead.py`) | 3.1 |
| 10 | Cl(10, 6) (cap 48): 164,283 nodes, 108,896 classes, 115,915 end states, same picture (all in Aut·{W_E, R₁₀}, partners in f₁ / f₀, frames in D, 0 coincidences, 0 of 108,911 family-test triples outside D). Cl(9, 8) does not fit in 90 minutes (stopped at 143,000 of ≥ 354,848 nodes); a partial run (first 150,000 nodes, depth ≤ 6; not a closure) shows the same picture on 104,785 end states | computed | 3.1 |
| 11 | f₀ slice (Round 47, n = 9..20 and the steps 30 → 31, 39 → 40, 59 → 60): every word of S₀(n + 1) but two fixed words is S₀(n) with one x-run and one X-run lengthened (two independent checks; flag-free relation, §1.3). Pumping of stored closures: c = 0 class sets pump bijectively by a run rule for n = 9 → 14; c = 2 counts are n-independent but the run pumping is a bijection only from n = 11 on; c = 4 and c = 6 class counts grow with n (≈ 1,150 resp. 4,278 per step; skeleton families grow) | computed (`round52_en_pump.py`, `round52_en_f0depump.py`, `round52_en_skelcount.py`) | 1.3, 3.3 |
| 12 | Theorem U⁺, raised-cap U⁺: **open**; precise statements and what remains | — | 3.4 |

## 1. The computed inputs of Theorem 1.12

Theorem 1.12 (Round 51) derives S(n + 1) = Pump(S(n)) from Lemmas 1.9–1.16 and three computed inputs besides S(9),
E⁺(10), E⁺(11): Round 50's tables c₊ (stretch letter x), c₋ (stretch letter X) at budget 221, the bridge table, and the
bound "> 215 for j ≥ 5". Only Round 50's memoised branch and bound had produced the tables at full budget.

### 1.1 Segment-cost tables: two new implementations

*Definitions (Round 50 §1.3, restated).* Q = ℤ/5 ∗ ℤ/2, syllables a¹..a⁴ (codes 1–4), b (code 5), weights 1, 2, 2, 1, 1;
φ(x) = a³ba²ba³b, φ(X) = ba²ba³ba², φ(y) = ba², φ(Y) = a³b (letter weights 9, 9, 3, 3). For a stretch letter s with
image P and a phase p₀, a segment is a suffix of a letter image (first syllable of the type of P[p₀]), full letter images,
and optionally a proper prefix of a letter image (consecutive letters not inverse), reduced left to right on an empty
stack; it is valid for l if the result is P^∞[p₀ .. p₀ + l − 1] and no stretch letter of it is an unexcused literal letter
(literal = its six syllables survive untouched; mode 0: none excused; mode 1: the first and last letters and letters
between y and Y are excused). cost = loss + 6·#(y-letters), loss = weight in − weight out; c(l) = least cost.

**Second implementation** `experiments/round52_en_costgram.cpp` (written from the definitions, not from
`round50_en_xfree.cpp`). It rests on the following decomposition (**proved**, by induction on the input; not formalised).
In the reduction of a segment with result F, every final entry F[i] has a *creator* (the input syllable whose push put
the entry at position i for the last time), possibly followed by *merges* (a-syllables combining with it, never reaching
the value 0), and between consecutive creator/merge events the input consists of *excursions*: strings pushed above the
current top entry and removed completely without touching it. An excursion over an entry of factor f is a concatenation
of primitives; a primitive pushes one syllable of the other factor and kills it — a b-entry by inner excursions followed
by a cancelling b, an a^v-entry by inner excursions alternating with merges until the value is 0. Excursions therefore
form a context-free grammar over the 24 input positions (letter, index ≥ 1) and (letter, 0, previous letter); the least
cost of every nonterminal (loss of an excursion = its whole input weight, + 6 per y-letter started) is the least fixed
point of a monotone system, computed by Bellman–Ford sweeps (14 sweeps). The main search is Dijkstra over states
(matched length, value of the top entry, next input position, literal-candidate status, previous letter, first-letter flag,
pending X flag) with transitions create / merge / excursion / end. A stretch letter is literal iff all six of its
syllables are creators (for X additionally no later merge into its last syllable a²).

*Result (computed).* `costgram x|X 221 0|1` reproduces all four Round 50 tables at budget 221 value by value
(programmatic comparison with `results/round50_en_xfree.txt`, lengths 1..maxlen, 0 differences; maximal lengths
x: 42 (mode 1), 41 (mode 0); X: 43, 42); 10⁴ states, 30–40 ms per table (Round 50: 6·10⁷ nodes per table).
The tables also agree at B = 40, 60, 80, 120, 160.

**Third implementation** `experiments/round52_en_costdij.cpp`: uniform-cost search over exact stack states (matched
length, junk above it, last letter, pending status, lowest unexcused literal letter) with two sound prunings (junk:
cost + 2w(Z′) + RT(Z′) > B with an exactly computed return table RT; intact letter). It agrees with Round 50 on every
entry of cost ≤ B for B = 40, 60, 80, 100, 120 in all four tables, including the length-0 entry 0:8
(`results/round52_en_cost.txt` §4–6). It does not reach B = 221 (13·10⁶ states at B = 160). Its first version
recorded, in mode 0 only, segments ending with an intact stretch letter (c(11) = 0 instead of 12); fixed (the last letter is
excused only in mode 1). Mode 1 — the mode used in Theorem 1.6 / 1.12 — was not affected.

So the c± tables at full budget now have two independent full computations and a third partial one (**computed**).

### 1.2 The bridge table

A bridge for s (Round 51 Lemma 1.5) is a non-empty reduced word B such that in s B s both copies of s are literal: the
reduction of φ(B) started on a stack whose top is the last syllable of φ(s) never touches it and ends with exactly P^j,
and no letter s of B is literal; cost = loss + 6f = 9(e + f) − 9j. `costgram x|X B bridge 12` (base entry = P[5], no
merge into it; j = 0 by a pure excursion; j ≥ 1 by the main search, closed by a possibly empty trailing excursion — the
witnesses of Round 51 end with such an excursion, which the first version of the bridge mode omitted, giving 180 / 216 for
j = 3 / 4 until fixed):

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | ≥ 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| min cost, x and X | 144 | 126 | 126 | 162 | 198 | 234 | 270 | 306 | 342 | 378 | > 400 |

(budget 215: j = 0..4 as above and no bridge for j = 5..12; budget 400: the full row). **Proposition 1.1 (proved, given the
tables).** Every bridge with j ≥ 5 costs > 215. *Proof.* A bridge B for s is a mode-0 segment for s of phase 0 and length
6j: its first syllable is pushed onto the base without touching it, so it has the type of P[0]; by the frame lemma (§4,
`frame`) its reduction on the empty stack performs the same operations and ends with P^j; no letter s of B is literal; and
both costs are loss + 6·#y. Hence cost(B) ≥ c₀(6j). The mode-0 tables at budget 221 end at l = 41 (x) and l = 42 (X), so
cost(B) > 221 for 6j ≥ 42 (x, j ≥ 7) and 6j ≥ 43 (X, j ≥ 8). The remaining cases j = 5, 6 (x) and j = 5, 6, 7 (X) have the
exact values 234, 270, 306 > 215 from the bridge search at budget 400. ∎ The values 144, …, 198 agree with Round 51's
exhaustive branch and bound; the witnesses are checked in Lean (§4).

### 1.3 What remains of Theorem 1.12

The computed inputs (c± at 221, the bridge table, j ≥ 5) now have independent second implementations. Still not
independently re-derived: S(9), E⁺(10), E⁺(11) (Round 49/51 enumerations; coordinator check at n = 21). The lemma chain
1.9–1.16 is formalised only in its stack-semantic core (§4): the frame lemma, pumping at a literal letter whose right
context never touches its last syllable, periodic concatenation and the bridge witnesses. Not formalised: the loss
accounting that turns a cost bound into "the right context never touches the letter" (Lemma 1.2 charges, c-literal
letters), the existence of c-literal letters from the tables, and the f₁ membership criterion (Round 48 Lemma 4.3).

**Pumping of the f₀ slice (computed).** On Round 47's exact f₀ slices S₀(n) (C = L = 2n + 22, n = 9..20, |S₀(n)| = 19,274 + 1,004(n − 9)) the strict run rule of §3.3 is injective but is not the right rule (the pieces of split
x-runs are short; 842 … 10,780 images fall outside S₀(n + 1)). The relation of Lemma 1.9 without c-literal flags —
lengthen one x-run and one X-run by one letter — gives, for every step n → n + 1 with 9 ≤ n ≤ 19 and for n = 30, 39, 59: every word of S₀(n + 1)
except the two n-independent words XYYYXYYYXyxyyyxy (a rotation of W_E) and XYXYYXYXYxyyxyxyyxY (one of the two 19-letter
words of the raised-cap end states, §3.2) is such a lengthening of a word of S₀(n); every word of S₀(n) except these two has
such a lengthening in S₀(n + 1); and a matching of size |S₀(n)| − 2 exists (`round52_en_pump.py --words --subsets 0`;
second check in the deletion direction with its own canonical form, `round52_en_f0depump.py`: the same two exceptions at
every step; `results/round52_en_pump.txt` (e)). So S₀(n + 1) ∖ {2 fixed words} ⊆ Var(S₀(n)) at all these steps: the depumping half
of Theorem 1.12 has an f₀ analogue on this range, in this relaxed (flag-free) form. Not shown: that the flagged pumping
(c-literal letters in the f₀ frame) maps S₀(n) into S₀(n + 1); the f₀ count formula itself is proved (Round 47).
The pumping of closure class sets is §3.3.

## 2. Frozen words and family tests

### 2.1 Correction: Round 51's "frozen words" are least partners

In a closure signature a component line reads `C id W s size …` with W = CL[cls].w, the frozen relator of the class (the
relator kept fixed by the frozen family search `ffam(K.w, …)` and written as the first word of every end-state line
`E W|t`), and s = Comp.minw, the least partner word of the component (`experiments/round40_en_open.cpp`, signature
writer). `round51_en_frozen.py` keys its census on `f[3]` = s. Running `round52_en_frozen2.py --field 3` on the same 62
signatures reproduces Round 51 exactly (242 words: 20 torus, 105 F, 68 N, 32 A₊, 17 A₋, i.e. 105 Lemma F + 117 others),
and `--field 2` gives the frozen relators (§2.2) (**computed**). Hence Round 51's item 10 and Round 52's question 2, as
posed ("the 105 Lemma-F frozen words"), concern the groups G_s of partner words, not the groups G_W in which the families
Fam(W, [s]) live. Proposition 2.1 of Round 51 (no central element with φ ≠ 0 when Δ is not cyclotomic) is a statement
about any one-relator group and remains true; its application must be to the frozen relators, done below.

### 2.2 Census of the frozen relators (computed)

Brown's criterion on the cyclic φ-path of W (φ: G_W → ℤ, φ(x) = e_y(W), φ(y) = −e_x(W)): **F** = unique maximum and unique
minimum (ker φ finitely generated, hence free; G_W = F_r ⋊ ℤ), **A₊ / A₋** = only the minimum / maximum unique (ascending
HNN extension of a finitely generated free group), **N** = neither.

* Cl(9, 0) (en48 rerun r17, 1,921 classes; `round52_en_frozen2.py --delta`, 262 s): 2 torus; **1,455 F** (Δ non-cyclotomic
  in all, rank r = deg Δ in all); 102 A₊; 110 A₋ (all Δ non-cyclotomic); 252 N (248 non-cyclotomic, **4 with Δ = 1**:
  XXXXXXXXXYXyyyxyXYYYxxxxxxxxyxyxyXYxY, XXXXXXXXXYYYXyxyyyXYxxxxxxxxYxYXyxyxy, XXXXXXXXYXYYYxyXyyyxxxxxxxxYxyXyXyxxY,
  XXXXXXXXYxxxxxxxyxyyyxyyXYxYYXYYYXYxy, all with e(W) = (0, ±1)). By Round 51 Proposition 2.1, 1,915 of the 1,919
  non-torus frozen groups have no central element with φ ≠ 0.
* The 62 cap-L signatures of Round 51 (n = 5–20, 30; no Δ): 51,791 frozen words up to rotation, inversion and signed
  permutation: 18 torus, 39,837 F, 1,899 A₊, 1,966 A₋, 8,071 N (`results/round52_en_frozen2.txt`, full list
  `results/round52_en_frozen2_62.txt.gz`). Most class words carry two long runs x^{≈n}, X^{≈n}, so the words differ across n
  (§3.3 relates them).

### 2.3 Type F: families are twisted-conjugacy classes (proved)

Let W be of type F, K = ker φ ≅ F_r, τ ∈ G_W with φ(τ) = 1 and ψ(k) = τkτ^{−1}. Every partner s of a state (W, s) has
φ(s) = ±1 (the pair presents the trivial group, so det(ab W, ab s) = ±1, and φ(s) is that determinant). For g = uτ, h = vτ
(u, v ∈ K) and c = wτ^m: c^{−1} g c = ψ^{−m}(w^{−1} u ψ(w)) τ, and ψ(u) = u^{−1}·u·ψ(u) is a ψ-twisted conjugate of u.
Hence **g ~ h in G_W ⟺ u ~_ψ v in F_r** (v = w^{−1} u ψ(w) for some w ∈ F_r). Since φ is a class function, a candidate t
with φ(t) = φ(s) can only be conjugate to s, and one with φ(t) = −φ(s) only to s^{−1}. So Fam(W, [s]) ∩ {φ = 1} is a single
ψ-twisted conjugacy class of F_r. The twisted conjugacy problem in free groups, equivalently the conjugacy problem in
free-by-cyclic groups, is decidable (**external**: O. Bogopolski, A. Martino, O. Maslakova, E. Ventura, *Free-by-cyclic
groups have solvable conjugacy problem*, Bull. LMS 38 (2006) 787–794), via train tracks; an implementation for the ranks met here
(r = 9–148 in Cl(9, 0)) was not attempted. Computing ψ explicitly (Magnus–Moldavanskii rewriting of W over the
φ-levels) is straightforward and is the first step of a Round 53 implementation.

### 2.4 Finite-quotient family test on Cl(9, 0) (computed)

Candidates. `round52_en_torusorbit.py` lists the Aut(F₂)-orbits of x⁵y² (= Aut·W_E) and x¹⁷y² (= Aut·R₉) up to length 48
by breadth-first search with signed permutations and the eight elementary Nielsen moves (complete by peak reduction):
850 and 142 cyclic words. `round52_en_famcand.py` pairs every class W of Cl(9, 0) with every listed t having
det(ab W, ab t) = ±1: 68,655 pairs (W, t) that are not end states of the closure ("candidates") and 2,120 that are (the
complete set of end states of Cl(9, 0): positive controls).

Test. `round52_en_permsep.cpp` enumerates all homomorphisms G_W → S_K, K = 5, 6, 7, up to conjugacy (x ↦ one representative
per cycle type, y ↦ every permutation, keep W(a, b) = 1) and separates t from the node partner s if t(a, b) and s(a, b) have
different cycle types (then t ≁ s^{±1}, i.e. (W, t) ∉ Fam(W, [s])). Certificates: `certificates/round52_en_permsep_n9c0.txt.gz`
(lines `t sep K a b`), re-verified from scratch by `round52_en_permcheck.py` (composition, relator, cycle types):
**52,531 verified, 0 failed**; controls: **0 of 2,120 separated** (as they must not be). A second pass with K = 8 on the
16,124 pairs left open (`certificates/round52_en_permsep_n9c0_s8.txt.gz`, 22 min): **10,440 more separated, all verified**.

| | candidates | separated S₅ | S₆ | S₇ | open |
|---|---|---|---|---|---|
| Cl(9, 0), 1,921 classes | 68,655 | 32,957 | 4,895 | 14,679 | 16,124 |
| S₈ on those 16,124 | | | | S₈: 10,440 | **5,684** |

The 5,684 pairs open after S₈ (lengths 7–48) are not decided. Raising the cap does not add
partners to these classes: every end state of a Cl(9, 0) class in Cl(9, 2), Cl(9, 4), Cl(9, 6) is one of the 2,120 end
states of Cl(9, 0) (`results/round52_en_famtest.txt`). Interpretation: for each class the torus partners of length ≤ 48
in the two relevant Aut-orbits are either already end states (frames in D), or separated (92 % of the candidates), or
open (8 %).

**What an open candidate would give (computed).** Two tests that do not need membership:

* *Transport* (Round 51's Whitehead test applied to (W, t), `round52_en_candframe.py`): for **none** of the 68,655
  candidates, open or separated, does any certified α with α(S) ~ t^{±1} carry W into f₁ or f₀, whereas all 2,120 end
  states pass. An open candidate in Fam(W, [s]) would therefore be a torus state outside both known torus families.
* *Reflection* (`round52_en_candrefl.cpp`, which includes the engine source unchanged and calls its `torus_info`,
  `refl_U`, `in_ref`): the hidden reflection R = F·loc(t)·F⁻¹ that the state (W, t) would carry in the frame F of W's
  components. Calibration: R ∈ D for all 2,120 end states (as the engine reports). Open candidates: **R ∈ D for 1,421,
  R ∉ D for 14,703** (for every component frame); after S₈: **580 open with R ∈ D, 5,104 open with R ∉ D**
  (`round52_en_opentally.py`). Separated candidates: R ∉ D for 48,706 + 9,599 of 62,971.

By Round 28 Theorem 1.1 (an AC-reachable T(2,·) relator with hidden reflection outside D makes Ŝ infinite), **each of the
5,104 open pairs with R ∉ D is decisive: if t ~ s^{±1} in G_W, then R ∈ Ŝ(E(9)) ∖ D and E(9) is eliminated** (the node
(W, s) is AC-reachable by the closure's chain). Conversely, the finite-quotient tests are what removed 58,305 such pairs.
This is where, inside this finite slice, an elimination could still hide; deciding these pairs is the sharpest form of
question 2. Membership searches (`round52_en_conn.sh`: the guarded engine's undirected frozen-family connect search from
s to t, cap 56 = L + 16, 3·10⁵ states) for the 1,334 decisive pairs with |t| ≤ 19: **none connected** (each ≤ 3 s). This
decides nothing, but together with Cl(9, 6) (whose exhausted cap-46 family balls of these classes contain no new end state)
it says that a membership witness, if any, must pass through partner words longer than 46 letters.

### 2.5 The other frozen words

Types A± (G_W an ascending HNN extension of a finitely generated free group): we did not establish (and did not look up)
a decision procedure for conjugacy there; **open**. Type N (ker φ not finitely generated) and the four Δ = 1 words: no
structure beyond Proposition 2.1 was found. These 1,919 − 1,455 = 464 classes of Cl(9, 0) are the part of the family test
with no exact method in sight (**open**); for them only the finite-quotient test of §2.4 is available.

## 3. Raised caps

### 3.1 Runs (computed)

Guarded 128-bit engine (`round40_en_open.cpp` rebuilt by `round48_en_guard.py`, aborting on words > 60 letters — none
occurred apart from the two exact torus start words, which the guarded engine processes unpacked), Round 40 run script with
wl = bwl = 2n + 20 + c, L = 2n + 22 + c, family test at L + 4, `--symbfs --symconnect --descend`, seeds `en{n}_s12.seeds`
of Round 48. Each run under `nice -n 10`, `ulimit -v 3000000`, at most 90 minutes.

| run | cap L | nodes | classes | T(2,·) end states (distinct) | reflections outside D | frame coincidences outside D | family-test triples with g ∉ D | FAMESC / FAMOPEN | hub tests | time |
|---|---|---|---|---|---|---|---|---|---|---|
| Cl(9, 6) | 46 | 159,525 | 104,618 | 111,482 (111,481) | 0 | 0 | 0 of 104,635 | 0 / 0 | 1, separated exactly | 822 s |
| Cl(10, 6) | 48 | 164,283 | 108,896 | 115,916 (115,915) | 0 | 0 | 0 of 108,911 | 0 / 0 | 1, separated exactly | 1,201 s |
| Cl(9, 8) full | 48 | stopped by me after 1,327 s at 143,000 of ≥ 354,848 nodes (frontier still growing; projected > 90 min) | | | | | | | | |
| Cl(9, 8) `--maxnodes 150000` (partial, NOT a closure: 715,856 spawns refused) | 48 | 150,000 (depth ≤ 6) | 99,815 | 104,801 (104,785) | 0 | 0 | 0 of 99,866 | 0 / 0 | 1, separated exactly | 836 s |

Cl(9, 6): torus states T(2,17) 90,669, T(2,5) 20,813; 243 torus re-entry nodes; two exact torus families with start words
of 90 and 168 letters processed unpacked (Round 48 guard); 8 long start words descended to length ≤ L.
Cl(10, 6): torus states T(2,19) 93,779, T(2,5) 22,137; 253 re-entry nodes; start words of 99 and 188 letters processed
unpacked; VmHWM 659 MB. Full logs: `results/round52_en_capr.txt`.

### 3.2 Whitehead end-state test (computed)

`round51_en_whitehead.py 9 sig_en9_undd6.txt` (34 s): all 111,481 end states lie in Aut(F₂)·{W_E, R₉} (90,668 Aut·R₉,
20,191 + 622 Aut·W_E); every one of the 222,962 (end state, α) pairs (two certified α each) transports the partner into
f₁ (T(2,5) type) resp. f₀ (T(2,17) type) and the frame into the single D-coset ((−2,1),(−3,1)) of the run. The 622
end states that are not signed-permutation images use exactly two 19-letter torus words, XYXYYXYXYxyyxyxyyxY (×407) and
XYxYxYYxYxYXyyXyXyy (×215), both with orbit key XXXXXYY = key(W_E) (`round52_en_othertorus.py`) — the same extra words as
Round 50's d2 / d4 runs. Cl(10, 6) (43 s): all 115,915 end states in Aut(F₂)·{W_E, R₁₀} (93,778 Aut·R₁₀, 21,481 + 656
Aut·W_E), 231,830 (end state, α) pairs, partners in f₁ / f₀, frames in the single D-coset ((−2,1),(−3,1)); the 656 extra
end states use the same two 19-letter words (×429, ×227). Partial Cl(9, 8) (25 s): all 104,785 end states in
Aut(F₂)·{W_E, R₉}, 209,570 pairs, partners in f₁ / f₀, frames in D; 64 extra end states, the same two words. **No end state
outside the two families, no frame outside D: no elimination.**

### 3.3 Do the stored closure skeletons pump? (computed)

`round52_en_pump.py` (stored signatures Cl(n, c), n = 9–14, c = 0, 2, 4, Round 45 capr runs):

* **c = 0: yes, exactly.** pump_n(W) = W with every maximal cyclic x- or X-run of length ≥ n − 4 lengthened by one
  (x⁵y² fixed, x^{2n−1}y² ↦ x^{2n+1}y²) maps the 1,921 classes of Cl(n, 0) bijectively onto those of Cl(n + 1, 0) for
  n = 9 → 10 → … → 14 (node and end-state counts 2,791 and 2,120 for every n); skeleton counts (runs ≥ 3 replaced by a
  marker) identical for n = 9..14 (1,907 skeletons).
* **c = 2: counts are n-independent (8,047 classes, 11,789 nodes, 8,791 end states for n = 9..14), but the class sets are
  not run-pumped for small n.** The strict rule fails on 173 / 146 classes; the weak rule (each run ≥ 5 lengthened by 0 or
  1, maximum bipartite matching) is a perfect matching for 11 → 12 → 13 → 14 but leaves 149 (9 → 10) and 4 (10 → 11)
  classes unmatched; the skeleton counts are identical for n = 11..14 (7,604 skeletons) and differ at n = 9, 10 in 62
  skeletons. Example: the profiles (a, b) of the skeleton x^{n−1} y X^a (yyXyyyXyyyXYYxYYYxY) X^b y are {(7,3), (6,4), (5,5)},
  {(8,3), (7,4)}, {(8,4)} for n = 9, 10, 11. So c = 2 closures stabilise (as pumped families) only from n = 11.
* **c = 4: class counts grow** (29,550 / 30,716 / 31,855 / – / 34,130 / 35,268 for n = 9, 10, 11, 13, 14; Cl(12, 4) not stored),
  by ≈ 1,140–1,170 per step; 1,547 of 27,079 skeletons change their class count, typically growing affinely
  (e.g. 0, 1, 1, 2, 3 at n = 9, 10, 11, 13, 14). Consistent with "affine profiles" (Round 51 (iv)), but not a pumping
  bijection.
* **c = 6** (this round, n = 9, 10): 104,618 → 108,896 classes, 159,525 → 164,283 nodes; strict pumping leaves 5,530
  images that are not classes and 9,808 classes not reached; 89,868 of 94,370 skeletons keep their class count.

So the answer to "does every stored closure skeleton pump?" is **yes at c = 0 (all n ≥ 9), yes from n = 11 at c = 2,
no at c = 4 and c = 6** (new skeleton members appear at every n). A symbolic description of Cl(n, c) for c ≥ 4 needs families of
profiles with growing size, not a bijection.

### 3.4 Raised-cap U⁺ and U⁺: precise statements and status

**Raised-cap U⁺(n, c) (conjectured).** In Cl(n, c): (i) every end state (W, t) has t ∈ Aut(F₂)·{W_E, R_n}; (ii) for every
certified α with α(S) ~ t^{±1}, α^{−1}(W) ∈ f₁ (S = W_E) or f₀ (S = R_n); (iii) every transported frame, frame coincidence
and family-test element lies in D.

*Status (computed):* (i)–(iii) hold, for everything the closures meet, on all 91 stored closures (Round 51) and on
Cl(9, 6), Cl(10, 6) and the partial Cl(9, 8) (this round). (iii) for family tests is only the closure's internal test (pairs of components of one
class related by τ ∈ Stab(W); cap L + 4); partners outside the explored balls are not covered (that is §2.4 and item (a)).

**U⁺ (the statement that would give Ŝ(E(n)) = D for every n ≥ 9; conjectured).** For every n ≥ 9 and every c ≥ 0,
raised-cap U⁺(n, c) holds, and moreover for every frozen class W of Cl(n, c) every torus word t with (W, t) ∈ Fam(W, [s])
(of any length) satisfies (i)–(iii). By Round 45 (Ŝ(E(n)) = D iff every Cl(n, c) is consistent) this is what is needed.

*What remains (open):* (a) an exact family test for the frozen relators — for type F the twisted-conjugacy test of §2.3
(BMMV), for A±, N no method; the finite-quotient test (S₅–S₈) leaves 5,684 of 68,655 short candidates open already at Cl(9, 0), 5,104 of them decisive;
(b) a symbolic description of the class sets of Cl(n, c) in n and c — at c = 0 it is a pumping bijection (§3.3), at c ≥ 4
it is not; (c) the dependence on c: the number of classes grows by a factor ≈ 3.5 per +2 of cap (1,921, 8,047, 29,550,
104,618 for c = 0, 2, 4, 6 at n = 9), so no finite c can be the last one without an argument that families close up.
Nothing found in this round contradicts U⁺.

## 4. Lean

`lean/ACResearch/Round52/EnStack.lean` (builds with `lake build ACResearch.Round52.EnStack`; no `sorry`, no `native_decide`).
Syllables as in the Python programs (1–4 = a^k, 5 = b), stacks as lists (top first), `push`/`run` the left-to-right
reduction, `runAbove b top v` the reduction of v on a stack part above a base entry b that fails as soon as it would touch b.

| theorem | statement | axioms |
|---|---|---|
| `frame` | runAbove b top v = some top′ → ∀ base, run (top ++ b :: base) v = top′ ++ b :: base | propext |
| `runAbove_congr` | runAbove b depends on b only through its factor (a or b) | propext, Classical.choice, Quot.sound |
| `pump_x`, `pump_X` | if the rest v never touches the last syllable of a literal x (X), inserting one more x (X) inserts exactly its image untouched into the final stack (core of Round 51 Lemmas 1.9, 1.10) | propext, Classical.choice, Quot.sound |
| `periodic` | if u reduces on a base e without touching it to τ (top factor = factor of e), then u^N reduces to τ^N on that base for every N (core of Lemma 1.15(a)) | propext, Classical.choice, Quot.sound |
| `bridge_x_j0` … `bridge_x_j4`, `bridge_X_j3`, `bridge_X_j4` | the bridge witnesses reduce above the base to exactly P^j (by `decide`) | none |
| `bridge_costs` | their costs 9·(letters) − 9j are 144, 126, 126, 162, 198 | none |
| `bridge_x_j3_any` | the j = 3 witness on any stack with top b (via `frame`) | propext |

`#print axioms` output: `results/round52_en_lean.txt`.

## 5. Files and reproduction

* `experiments/round52_en_costgram.cpp` — §1.1, §1.2 (`g++ -O2 -std=c++17`; `costgram x|X 221 0|1`, `costgram x|X 215|400 bridge 12`).
* `experiments/round52_en_costdij.cpp` — §1.1 (`costdij x|X B 0|1 [D [RTCAP]]`).
* `experiments/round52_en_frozen2.py` — §2.1–2.2 (`--delta`, `--field 2|3`).
* `experiments/round52_en_torusorbit.py`, `round52_en_famcand.py`, `round52_en_permsep.cpp`, `round52_en_permcheck.py`,
  `round52_en_famxref.py`, `round52_en_candframe.py`, `round52_en_candrefl.cpp` (includes `round40_en_open.cpp`; build in
  `experiments/`), `round52_en_opentally.py` — §2.4.
* `experiments/round52_en_conn.sh` — §2.4 (membership searches).
* `experiments/round52_en_othertorus.py` — §3.2 (non-signed-permutation torus end states and their orbit keys).
* `experiments/round52_en_pump.py`, `round52_en_skelcount.py` — §3.3; `round52_en_pump.py --words --subsets 0` and `round52_en_f0depump.py` on Round 47's f₀ slices (scratch en47/f0/all_n{n}_C{2n+22}.txt) — §1.3.
* `results/round52_en_cost.txt`, `round52_en_frozen2.txt`, `round52_en_frozen2_62.txt.gz`, `round52_en_famtest.txt`,
  `round52_en_candframe_n9c0.txt.gz`, `round52_en_candrefl_open_n9c0.txt.gz` (per open candidate: P, R, in / out of D),
  `round52_en_capr.txt`, `round52_en_pump.txt`, `round52_en_lean.txt`.
* `certificates/round52_en_permsep_n9c0.txt.gz` (52,531 separations, 16,124 open lines),
  `certificates/round52_en_permsep_n9c0_s8.txt.gz` (S₈ on those: 10,440 separations, 5,684 open lines),
  `certificates/round52_en_permsep_n9c0_controls.txt.gz` (2,120 controls, all open).
* `lean/ACResearch/Round52/EnStack.lean`.
* Raised-cap runs: scratch `en52/capr/one.sh n c BIN [flags]` = `WD=… WLX=2n+20+c LX=2n+22+c TAGX=dc bash
  experiments/round40_en_run.sh experiments n und [flags]` with the guarded binary; signatures stay in scratch
  (Cl(9, 6): 46 MB).

## 6. Leads for Round 53

1. **Decide the decisive open pairs of §2.4** (open candidates whose hidden reflection would lie outside D; any one in
   its family eliminates E(9)): larger quotients (PSL(2, p), S₉ on the remaining classes), membership searches (frozen
   bidirectional BFS beyond cap 46), and for the 1,455 type F classes the exact test: ψ on K = F_r by Magnus–Moldavanskii
   rewriting, then ψ-twisted conjugacy (BMMV / train tracks). A proof that every reachable torus state transports into
   f₁ / f₀ (true for all 2,120 end states, false for every candidate) would settle all of them at once.
2. **Symbolic closures at c ≥ 4.** c = 0 pumps bijectively and c = 2 from n = 11; find the growing profile families of
   Cl(n, 4) (1,547 varying skeletons) and prove an affine law; this is what a proof of U⁺ in n needs.
3. **A cap-independent argument** for the frozen families: the class count grows ×3.5 per +2 of cap, so U⁺ needs a
   reason why frozen families met at large cap still close up in Aut·{W_E, R_n} with frames in D (e.g. via the f₀ / f₁
   pumping machinery of Theorem 1.12 applied to frozen relators with long runs).
