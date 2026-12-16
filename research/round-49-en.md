# Round 49, track en: the exact f₁ slice of E(n), the status of Theorem U⁺, and raised caps at n = 18–20

**No disproof is claimed.** Nothing in this round eliminates E(n): no frame coincidence, no family-test triple and no
end state outside the local group D (order 12) was found.

Notation as in Rounds 44–48: E(n) = (R_n, W_E), R_n = xⁿyX^{n−1}y, W_E = xyXYYYXYYYXyxyyy, cap L = 2n + 22;
f₀ = Fam(R_n, [W_E]) (R_n frozen), f₁ = Fam(W_E, [R_n]) (W_E frozen); Cl^K(n, 0) is the slice-seeded closure of
Rounds 46–48, Cl(n, c) the raised-cap closure of Round 45. Q = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, the frame φ: x ↦ a³ba²ba³b,
y ↦ ba² of Round 48 §4, with syllable weights |a^k| = min(k, 5 − k), |b| = 1.

## 0. Results

| # | Claim | Label | Where |
|---|-------|-------|-------|
| 1 | For n ≥ 8, every f₁-partner V of length ≤ 2n + 22 (or ≤ 2n + 24) has a rotation whose image normal form is *clean* (Lemma 1.1, clean cut) | proved (§1.2); arithmetic core in Lean: `clean_cut_general`, `clean_cut_arith`, `clean_cut_arith_h2`, `img_middle_weights` | §1.2 |
| 2 | Prefix invariant and return-cost bound (Lemmas 1.2, 1.3); the enumerator `round49_en_f1slice.cpp` outputs exactly the f₁ slice of length ≤ C for every n ≥ 8 with 3C < 18n − 23 (Theorem 1.4) | proved (§1.3–1.5); inequalities in Lean: `prefix_budget`, `prefix_budget_test`, `return_cost_budget`, `prefix_length`, `budget_221` | §1.3–1.5 |
| 3 | The exact f₁ slice (up to rotation and inversion) at cap L: 4,904 / 5,404 / 5,904 / 6,404 / 6,904 / 7,404 words for n = 9 / 10 / 11 / 12 / 13 / 14, i.e. 4,904 + 500(n − 9); the skeleton extrapolation from the data of n = 9–12 (resp. 9–13) alone reproduces n = 13 (resp. 14) exactly | computed (exhaustive by Theorem 1.4); second checks §1.6 | §1.6 |
| 4 | The slice equals the set of f₁ words already known (Round 46 B₁(n) plus the cap-raised words of Rounds 46/48): 0 new, 0 missing, n = 9–12. Round 48's "f₁ at cap L+8 not converged" is resolved: the cap-L+8 balls had already found every word | computed | §1.6 |
| 5 | Seeding the exact slice into Cl^K(n, 0), n = 9–12: same nodes (5,946 / 6,232 / 6,518 / 6,804), same end states (2,828 / 3,010 / 3,192 / 3,374, all in D), 0 triples with g outside D, FAMESC = FAMOPEN = 0; the only difference is bookkeeping (126 + 10(n − 9) torus re-entry nodes become start nodes). The closure does not change; no elimination | computed (256-bit engine) | §1.8 |
| 6 | Configurations of the slice: 3,746 skeletons, all present at n = 9; two-sided ascent P(n+1) = (P(n)+e) ∪ (P(n)+e′) holds for all; n = 12, 13, 14 are predicted exactly from the smaller n | computed | §1.7, §1.6 |
| 7 | T(n) := cyclic normal form of φ(R_n) = P₊^{n−2} J₁ P₋^{n−3} J₂ for n ≥ 4 (P₊ = φ(x), P₋ = φ(X), fixed J₁, J₂) | proved (§2.1); checked n = 4–200; block arithmetic in Lean: `jblocks`, `key_length_weight` | §2.1 |
| 8 | Lemma 2.1 (deletion): removing an x and an X whose images are literal periods inside the two periodic stretches maps S(n) into S(n − 1). Lemma 2.2 (insertion): inserting x and X at uncrossed period boundaries of the two stretches maps S(n − 1) into S(n), for every n ≥ 5 | proved | §2.2 |
| 9 | The hypothesis of Lemma 2.1 (the *alignment property* A_n) holds for every word of S(n), n = 9–14; S(n) = Ins(S(n − 1)) exactly for n = 10–14; and S(n) = Ins(S(n − 1)) for every n with A_n (Corollary 2.3) | computed (A_n, equality); Corollary 2.3 proved | §2.3 |
| 10 | Theorem U⁺ (spawning and family test commute with the ascent pairs on the 2,188 skeletons, all n ≥ 9) | **open**; not proved in this round. Its f₁ input is reduced to A_n for n ≥ 15 (§2.4) | §2.4 |
| 11 | Cl(n, 2), n = 18, 19, 20 (256-bit store): 11,789 nodes, 8,047 classes, 8,791 end states (0 outside D), 8,054 triples (0 outside D), FAMESC = FAMOPEN = 0 — Round 45's constant row | computed; second check: class profiles identical across n | §3 |
| 12 | Cl(n, 4), n = 18, 19, 20: nodes 55,604 / 56,864 / 58,124, classes 39,820 / 40,958 / 42,096, end states 42,615 / 43,819 / 45,023 (0 outside D), triples 39,829 / 40,967 / 42,105 (0 outside D), FAMESC = FAMOPEN = 0 — exactly Round 45's affine law | computed; second check: per-n profile growth equals Round 45's 64-bit runs | §3 |
| 13 | Guard/wide store ported to `round43_exact_open.cpp` | not done | §5 |

Finite searches are never a disproof; every statement about n beyond the computed range is labelled.

## 1. The exact f₁ slice

### 1.1 Setting

Round 48 (Lemma 4.3, proved there) reduces f₁-membership to the image in Q: a cyclic word V is an f₁-partner of E(n) iff
φ(V) is conjugate to φ(R_n)^ε and p(V) − q(V) = −ε, where p, q are the exponent sums of x and y. T(n) (the cyclic normal
form of φ(R_n)) is not conjugate to its inverse (checked n = 3–40; for a cyclically reduced element of a free product
of length ≥ 2, conjugacy is cyclic permutation of the cyclic normal form, and the inverse cyclic word is not a rotation
of T(n)). Hence, up to rotation and inversion, the f₁ slice of cap C is

  S(n, C) = { cyclic words V : |V| ≤ C, φ(V) ~ T(n), p(V) − q(V) = −1 }  (all of odd length, Lean `odd_length`).

T(n) has 12n − 14 syllables and weight K = 18n − 23 (n = 9: 94 syllables, K = 139). For a word V with e letters
x^{±1} and f letters y^{±1} the letter weights are 9 (x^{±1}) and 3 (y^{±1}) (Lean `img_weights`); the cyclic loss is
Λ(V) = 9e + 3f − K, and with C = 2n + 22 the budget identity of Round 48 reads 9C − K = 221 = Λ + 6f + 9(C − |V|)
(Lean `budget_221`). The only two-letter junctions with cancellation are xy, yx, XY, YX (Lean `active_junctions`).

### 1.2 Lemma 1.1 (clean cut)

For a linear word P write N(P) for the reduced (syllable) normal form of φ(P). Call a rotation V′ of V *clean* if N(V′)
is either a rotation τ of T(n) (as a linear syllable word), or a^j τ[1..2M−1] a^k with τ[0] = a^{j+k}, j, k ≢ 0 (5)
(a "split" first syllable), where 2M = |T(n)|.

**Lemma 1.1.** Let V be a cyclically reduced word with φ(V) ~ T, of cyclic weight K, and |V| = e + f with 3(e + f) < K.
Then V has a clean rotation. In particular every V ∈ S(n, C) with C = 2n + 22 or 2n + 24 has one as soon as n ≥ 8
(3C < K = 18n − 23).

*Proof.* Let 𝒯 be the Bass–Serre tree of Q (vertices g⟨a⟩ of degree 5 and g⟨b⟩ of degree 2, edges g ∈ Q). Give the
five edges at an A-vertex the pentagon metric d(ga^i, ga^j) = |a^{j−i}| and the two edges at a B-vertex distance 1; a
path that arrives at a vertex along edge f and leaves along edge f′ makes a *turn* of weight d(f, f′). The weight of
the normal form of g ∈ Q is the total turn weight of the geodesic from the base edge e₀ = 1 to g e₀, and the cyclic
weight K of a hyperbolic g is the total turn weight of one period of its axis Ax(g) (turn weight from the incoming to the
outgoing axis edge at each axis vertex).

The four images φ(x), φ(X), φ(y), φ(Y) are cyclically reduced alternating words of 6, 6, 2, 2 syllables (Lean
`img_alternate`, `img_inverses`), so e₀ lies on the axis of each. Write V = v₁⋯v_m, g = φ(V) and e_i = φ(v₁⋯v_i)e₀.
The segment from e_{i−1} to e_i is the translate of the geodesic from e₀ to φ(v_i)e₀; its turns are the syllables of
φ(v_i), the first at an endpoint of e_{i−1}, the last at an endpoint of e_i. The bi-infinite path Π̃ = ⋃_k g^k Π
(Π = the concatenation of the m segments) is g-invariant at bounded distance from Ax(g), so it passes every axis
vertex v: it first arrives at v along the incoming axis edge e_in(v) and finally leaves along the outgoing one
e_out(v); between visits it stays in one branch at v, so the successive (arrival, departure) edges at v form a chain
e_in = f₀, f₁, …, f_r = e_out, and the total turn weight of Π̃ at v is ≥ Σ d(f_{i−1}, f_i) ≥ d(e_in, e_out) (triangle
inequality). (At a letter boundary where the path turns back, the two syllables σ, τ on both sides of e_i become one
turn of weight ≤ |σ| + |τ|, so charging syllable weights only over-counts.) Summing over one period of the axis and
using g-equivariance: K ≤ Σ (weights of the syllables of Π whose turn vertex lies on Ax(g)).

Suppose no boundary edge e_i (i = 0..m) has an endpoint on Ax(g). Then the first and last syllable of every letter
image turn off the axis, so letter v_i contributes at most its *middle* weight: 6 for x^{±1}, 0 for y^{±1} (Lean
`img_middle_weights`). Inside a maximal run x^k (or X^k) the segments concatenate without cancellation (φ(x)φ(x) is
reduced) to a geodesic; its intersection with Ax(g) is connected, so if two letters of the run had a turn on the axis,
the boundary edge between them would lie on the axis — excluded. So each maximal x^{±1}-run contributes ≤ 6, and
K ≤ 6r, where r = number of maximal x^{±1}-runs. In a freely reduced cyclic word, x-runs and X-runs are separated by
y^{±1}-blocks, so r ≤ min(e, f) and K ≤ 6 min(e, f) ≤ 3(e + f), a contradiction (Lean `clean_cut_general`,
`clean_cut_arith`). (If f = 0, V = x^{±k} and φ(V) is a power of φ(x), which is not conjugate to T.)

So some boundary e_i has an endpoint on Ax(g). Cut V there: V′ = v_{i+1}⋯v_m v₁⋯v_i and g′ = φ(V′) (conjugate of g by
φ(v₁⋯v_i)); then e₀ touches Ax(g′). If e₀ ⊆ Ax(g′), the geodesic from e₀ to g′e₀ is one axis period and N(V′) is a
rotation τ of T. Otherwise e₀ is a side edge at an axis vertex u; u is an A-vertex (a B-vertex has degree 2), and the
geodesic e₀ → g′e₀ turns from e₀ onto the axis (a^j), runs one period, and turns off onto g′e₀ (a^k); by
g′-equivariance the axis turn at u is a^{j+k} = τ[0]. ∎

### 1.3 Lemma 1.2 (prefix invariant)

Let V′ = P S be clean (linear word, freely reduced), N(P) = A z and N(S) = z⁻¹ B where z is the longest suffix of N(P)
cancelled by N(S). Then A, except possibly its last syllable (which may merge with the first syllable of B into a
different a-power), is a prefix of N(V′), and with loss(P) = (letter weight of P) − w(N(P)), f(P) = #y^{±1} in P:

  (a) loss(P) + 6 f(P) + 2 w(z) ≤ 9C − K − [loss(S) + 6 f(S)] ≤ 9C − K;
  (b) w(z) + K − w(A) ≤ 9 (C − |P|).

*Proof.* (a) The linear loss of V′ splits as loss(P) + loss(S) + 2w(z) + μ with μ ≥ 0 the merge loss at the junction,
and it is ≤ 9e + 3f − K because w(N(V′)) ≥ K (also in the split case: |a^j| + |a^k| ≥ |a^{j+k}|). Add 6f = 6f(P) + 6f(S)
and use e + f ≤ C. (b) w(N(S)) = w(z) + w(B) ≤ letter weight of S ≤ 9|S| ≤ 9(C − |P|), and w(B) ≥ K − w(A) because
w(N(V′)) ≤ w(A) + w(B). (Lean `prefix_budget`, `prefix_budget_test`, `prefix_length`.) ∎

*Best phase.* The enumerator does not know the rotation τ. It keeps, for every phase (rotation of T), whether the stack
bottom N(P)[0..k−1] matches it (first syllable matched flexibly, so the split case is included), takes k_A = the
largest matched length (plus one if the next syllable is an a-power at an a-position of some matching phase, the
"partial last syllable"), and tests (a), (b) with w(A) := weight of the first k_A stack syllables. Since the true k_A is
at most this one and weights are non-negative, w(z) is under- and w(A) over-estimated: the tests are implied by the true
ones, so no prefix of a clean rotation is pruned.

### 1.4 Lemma 1.3 (return cost)

For a syllable word ρ and a letter ℓ let RC(ρ, ℓ) = min{ loss(S) + 6 f(S) : S freely reduced, first letter ≠ ℓ⁻¹,
N(S) has prefix ρ }. If P (last letter ℓ) is a prefix of a clean V′ and ρ consists of the inverses of the top D
syllables of z (D ≤ |z|, read from the top), then loss(P) + 6f(P) + 2w(z) + RC(ρ, ℓ) ≤ 9C − K.

*Proof.* N(S) = z⁻¹B has prefix ρ, so loss(S) + 6f(S) ≥ RC(ρ, ℓ); insert into (a) (Lean `return_cost_budget`). ∎

RC is computed by branch and bound over S letter by letter (loss increments are ≥ 0, so a branch stops at the first S
reaching the prefix). The bound used at a stack N(S) that first disagrees with ρ at index j: every extension S U with
prefix ρ must cancel the part Y of N(S) above j (junction loss 2w(Y)) and then either merge syllable s = N(S)[j] into
r = ρ[j] (loss |s| + |r − s| − |r| ≥ 0, a-powers only) or cancel s and go deeper (loss ≥ 2|s|), so
cost(SU) ≥ cost(S) + 2w(Y) + min(2|s|, |s| + |r − s| − |r|). Values above a cap (100) are stored as cap + 1, which is
still a lower bound. Memoised, keyed by (ρ, ℓ); D = 14.

*Correction made in this round.* The first version charged 2|s| in both cases; that is not a valid lower bound when s
merges. On 4,000 random (ρ, ℓ) the old and the corrected RC differ in 19 cases, all at the cap (101 against 100). All
slices were recomputed with the corrected program (§1.6); the outputs are identical.

### 1.5 Theorem 1.4 (exhaustiveness)

**Theorem 1.4.** For n ≥ 8 and C with 3C < 18n − 23, `round49_en_f1slice n C OUT 14 100` writes exactly S(n, C)
(one canonical representative per class: the representative with p − q = −1, least rotation in the order x < X < y < Y).

*Proof.* Soundness: a word is recorded only if it is cyclically reduced, has p − q = −1 and its stack is a rotation of T
or the split form of one (checked against the phase bitsets with the exact first syllable, resp. the merged first and
last syllable); then φ(V) ~ T and V ∈ S(n, C) by Lemma 4.3. Completeness: let V ∈ S(n, C). By Lemma 1.1 it has a clean
rotation V′, which is a freely reduced linear word of length ≤ C. The DFS runs over all freely reduced words, letter by
letter, and prunes a prefix P only if (a), (b), the return-cost test, f(P) ≤ 36 or |P| ≤ C fails for the best phase;
by Lemmas 1.2–1.3 and the best-phase remark none of these fails for a prefix of V′ (f ≤ 36 follows from (a)). So every
prefix of V′ is visited and V′ itself is recorded. The stack is updated incrementally (a letter image changes at most
the top 6 syllables; asserted at run time), and the program aborts if K ≠ 18n − 23 or 3C ≥ K. ∎

The proof is a pen-and-paper proof plus the correctness of a 330-line C++ program; the program's outputs are checked
independently in §1.6.

### 1.6 Computation, n = 9–14

Corrected program (§1.4), D = 14, RC cap 100, each run under `nice -n 10`, `ulimit -v 3000000`:

| n | C = L | key syllables | K | DFS nodes | slice words | by length (offset length − 2n: count) | wall |
|---|-------|---------------|---|-----------|-------------|-----------------------------------|------|
| 9 | 40 | 94 | 139 | 446,025,463 | 4,904 | 1:1 11:2 13:6 15:91 17:333 19:726 21:3,745 | 70 s |
| 10 | 42 | 106 | 157 | 566,286,373 | 5,404 | 1:1 11:2 13:6 15:101 17:367 19:790 21:4,137 | 67 s |
| 11 | 44 | 118 | 175 | 703,672,486 | 5,904 | 1:1 11:2 13:6 15:111 17:401 19:854 21:4,529 | 73 s |
| 12 | 46 | 130 | 193 | 859,063,882 | 6,404 | 1:1 11:2 13:6 15:121 17:435 19:918 21:4,921 | 91 s |
| 13 | 48 | 142 | 211 | 1,033,340,641 | 6,904 | 1:1 11:2 13:6 15:131 17:469 19:982 21:5,313 | 128 s |
| 14 | 50 | 154 | 229 | 1,227,382,843 | 7,404 | 1:1 11:2 13:6 15:141 17:503 19:1,046 21:5,705 | 175 s |

By length the counts are 1, 2, 6, 91 + 10(n − 9), 333 + 34(n − 9), 726 + 64(n − 9), 3,745 + 392(n − 9) (offsets 1, 11,
13, 15, 17, 19, 21); by number of y-letters at n = 9: 2:1 11:22 13:548 14:84 15:2,064 16:1,198 17:836 18:144 19:6 20:1
(at most 20 ≤ 36). The first version of the program (invalid RC bound, §1.4) gave the same four files for n = 9–12
(compared with `cmp`); at n = 9 it also gave the same file with (D, cap) = (10, 60) and (18, 120).

*Out of sample, n = 13 and 14* (C = 48 / 50, K = 211 / 229; 1,033,340,641 / 1,227,382,843 DFS nodes, 128 / 175 s):
6,904 and 7,404 words = 4,904 + 500(n − 9), by length 1, 2, 6, 131 / 141, 469 / 503, 982 / 1,046, 5,313 / 5,705 —
every count on the affine laws above. The skeleton extrapolation of §1.7 from n = 9–12 (resp. 9–13) alone predicts each
slice exactly (0 extra, 0 missing); all words pass the Lemma 4.3 test (0 of 504,740 / 570,592 mutants pass); A₁₃, A₁₄
hold and Ins(S(12)) = S(13), Ins(S(13)) = S(14) (§2.3).

Second checks (all computed, independent of the enumerator unless stated):
1. *Known words.* The slice equals the union of Round 46's W_E-frozen cap-L ball B₁(n) (the W_E-frozen seed words of
   `sl<n>`: 2,798 / 3,078 / 3,358 / 3,638) and the words of length ≤ L found in the cap-raised balls (Round 46 n = 9,
   Round 48 n = 10–12): common 4,904 / 5,404 / 5,904 / 6,404, new 0, missing 0.
2. *Membership.* Every slice word passes Round 48's normal-form test (`round48_en_f1test.py`, Lemma 4.3); as a control
   0 of 281,332 / 331,184 / 385,036 / 442,888 single-letter mutants pass.
3. *Random walks* in the W_E-frozen move graph (z ↦ cyc(rot_i(z) rot_j(W_E^{±1})), as `round44_en_bball.cpp`) up to
   length L + 24: 4.18M / 2.93M / 2.96M / 2.35M moves, 1,972 / 1,711 / 1,676 / 1,592 distinct words of length ≤ L met,
   0 outside the slice (a sampling check of completeness that does not use Lemma 1.1).
4. *Return cost.* RC (corrected program) never exceeds the brute-force minimum over all 4,372 suffixes of ≤ 7 letters,
   on 3,000 random (ρ, ℓ); equal in all 3,000.

### 1.7 Configurations

With the skeleton code of Round 48 (`round48_en_skeleton.py`, long-run threshold 3; slice files canonicalised up to
rotation and inversion by `round49_en_f1checks.py canon`): 3,746 skeletons, all already present at n = 9; growth 0 for
3,246 and 1 per unit n for 500; the two-sided ascent P(n+1) = (P(n)+e) ∪ (P(n)+e′) holds for all 3,746 at every step
(3,226 with e = e′ and two long runs, 20 with e = e′ and three long runs, 500 with e ≠ e′ and three long runs); every
e, e′ has two entries 1. The n = 12 slice is predicted exactly from n = 9–11 (6,404 predicted, 6,404 actual, 0 extra,
0 missing), and likewise n = 13 from n = 9–12 and n = 14 from n = 9–13 (§1.6). Computed.

### 1.8 Seeding into Cl^K(n, 0)

`round49_en_f1seed.sh` adds the 2,106 / 2,326 / 2,546 / 2,766 slice words that are not W_E-frozen seeds of Round 46 as
seed lines `W_E,w 1,0,0,1` and reruns Cl^K(n, 0) with the 256-bit engine of Round 48 (`round48_en_rerun.sh`).

| n | nodes stored / seeded | classes | end states (in D / outside) | triples (g outside D) | FAMESC / FAMOPEN | re-entry nodes |
|---|---|---|---|---|---|---|
| 9 | 5,946 / 5,946 | 2,442 / 2,441 | 2,828 / 0 both | 2,447 / 2,443 (0) | 0 / 0 | 126 → 0 |
| 10 | 6,232 / 6,232 | 2,582 / 2,581 | 3,010 / 0 both | 2,587 / 2,583 (0) | 0 / 0 | 136 → 0 |
| 11 | 6,518 / 6,518 | 2,722 / 2,721 | 3,192 / 0 both | 2,727 / 2,723 (0) | 0 / 0 | 146 → 0 |
| 12 | 6,804 / 6,804 | 2,862 / 2,861 | 3,374 / 0 both | 2,867 / 2,863 (0) | 0 / 0 | 156 → 0 |

Node sets (W, s): 5,820 / 6,096 / 6,372 / 6,648 common; the 126 + 10(n − 9) torus re-entry nodes of the stored run
(bookkeeping class W = xxxxxyy, the T(2,5) torus word, which accounts for the one class and four triples less) are
replaced by the same number of start nodes whose W has length 2n + 19. No new class, no end state, coincidence or
triple outside D. Same outcome as Round 48's seeding of the cap-raised words, now with a proof that there are no other
f₁ words of length ≤ L. Computed.

## 2. Theorem U⁺: what is proved and what is open

### 2.1 The key T(n)

**Lemma 2.0.** For n ≥ 4, T(n) = P₊^{n−2} J₁ P₋^{n−3} J₂ (cyclically) with P₊ = a³ba²ba³b = φ(x), P₋ = ba²ba³ba² = φ(X),
J₁ = a³ba⁴ba³ba², J₂ = ba²ba³ba⁴ba³b; |T(n)| = 12n − 14, K = 9(n − 2) + 10 + 9(n − 3) + 12 = 18n − 23.

*Proof.* φ(R_n) = φ(x)ⁿ φ(y) φ(X)^{n−1} φ(y); φ(x)φ(x), φ(X)φ(X) and φ(X)φ(y) are reduced, φ(x)φ(y) cancels b·b and
a³·a² (two syllables of each), the following φ(X) cancels one b and merges a²·a² = a⁴, and the cyclic closure cancels
a² against a³ and b against b and merges a² with a² once more. Every cancellation and merge involves only the first and
the last copy of φ(x) in φ(x)ⁿ and of φ(X) in φ(X)^{n−1}, so for n ≥ 4 the n − 2 and n − 3 inner copies survive intact,
the result is the stated word, and it grows by one P₊ and one P₋ per unit n. Checked by direct reduction for
n = 4–200. ∎

### 2.2 Lemmas 2.1 and 2.2 (deletion and insertion)

Fix a clean rotation V′ of V. A letter of V′ is *literal* if none of the syllables of its image is ever cancelled or
merged while φ(V′) is reduced letter by letter; a letter boundary of V′ is *uncrossed* if no later letter cancels or merges
into a syllable pushed before it, i.e. N(V′) = N(prefix)·N(suffix) as syllable words.

**Lemma 2.1 (deletion).** Let n ≥ 5 and V ∈ S(n, 2n + 22) with a clean rotation V′ containing a literal x whose image
sits inside the P₊^{n−2}-stretch of N(V′) and a literal X whose image sits inside the P₋^{n−3}-stretch. Then the cyclic
reduction of V′ with these two letters deleted lies in S(n − 1, 2n + 20).

**Lemma 2.2 (insertion).** Let n ≥ 5 and W ∈ S(n − 1, 2n + 20) with a clean rotation W′, an uncrossed boundary at a
period boundary of the P₊^{n−3}-stretch of N(W′) (syllables b | a³ on both sides) and an uncrossed boundary at a period
boundary of the P₋^{n−4}-stretch (a² | b). Inserting x at the first and X at the second gives (after cyclic reduction) a
word of S(n, 2n + 22). Ins(S(n − 1)) denotes the set of all such words.

*Proof of both.* A literal image, or an uncrossed boundary, means that the reduction of φ(V′) never acts across it: the
stack below it is final when it is reached, and the part above evolves exactly as the reduction of the remaining letters
on an empty stack (if it ever came back down to the boundary and pushed a syllable of the factor of the syllable below,
that syllable would be cancelled or merged). Hence deleting a literal x removes exactly the 6 syllables a³ba²ba³b from
N(V′), and inserting x at an uncrossed boundary with b | a³ around it inserts exactly these 6 syllables; in both cases
the result is reduced at the gap (b·a³ and b·a³; for X: a²·b and a²·b). A literal image inside a periodic stretch is a
whole period (the word a³ba²ba³b occurs in P₊^∞ only at phase 0; likewise for P₋), and a period boundary inside a
stretch has b | a³ (P₊) and a² | b (P₋) around it, also at the ends of the stretches (J₂ ends with b, J₁ starts with
a³ and ends with a², J₂ starts with b). So the clean form of T(n) loses, resp. the clean form of T(n − 1) gains, one
period in each stretch, which by Lemma 2.0 is a clean form of T(n − 1), resp. T(n). The exponent difference p − q is
unchanged (x and X contribute +1 and −1), the length changes by ∓2, and free or cyclic reduction of the new word
changes neither the image nor p − q and only shortens it. ∎

**Corollary 2.3.** Let A_n be the *alignment property*: every word of S(n, 2n + 22) satisfies the hypothesis of
Lemma 2.1 with two letters that are not the first or the last letter of V′ and whose deletion leaves a freely reduced
word. If A_n holds then S(n) = Ins(S(n − 1)). (Lemma 2.2 gives ⊇. For ⊆, delete the two letters from V′ ∈ S(n). The
result V″ is freely reduced and keeps the first and last letter of V′, which are not inverse, so it is cyclically reduced
and lies in S(n − 1) by Lemma 2.1. The two gaps are uncrossed period boundaries of N(V″) — nothing crossed the deleted
literal images, and the syllables around them are b | a³ and a² | b — so V′ is recovered from V″ by Lemma 2.2's
insertion.) Hence if A_n holds for all n ≥ 10, then S(n) = Ins^{n−9}(S(9)) for all n ≥ 9. (The free-reduction condition
is needed: a literal x can sit between y and Y, as in …y x Y…, and then its deletion also cancels y Y.)

### 2.3 Computed: alignment, deletion and insertion for n = 9–14

* `round49_en_f1checks.py align n S(n) S(n−1)`: every word of S(n) has a clean rotation with a literal x in the
  P₊-stretch and a literal X in the P₋-stretch, neither the first nor the last letter, whose deletion leaves a freely
  reduced word (A_n holds) for n = 9–14 (all 4,904 / 5,404 / 5,904 / 6,404 / 6,904 / 7,404 words), and the deletion
  lands in S(n − 1) in every case (n = 10–14), as Lemma 2.1 predicts.
* `round49_en_f1checks.py ascent n S(n−1) S(n)`: Ins(S(n − 1)) = S(n) exactly for n = 10–14 (284,064 / 401,323 /
  546,750 / 723,345 / 934,108 distinct insertion pairs, 5,404 / 5,904 / 6,404 / 6,904 / 7,404 distinct results, 0 outside
  S(n), 0 words of S(n) not reached).
* `round49_en_f1checks.py descent`: deleting one x from a maximal x-run and one X from a maximal X-run (without the
  literal condition) reaches S(n − 1) from every word of S(n), n = 10–12 (distinct images per word: 1 for 1,200 words, 2
  for 4,056 / 4,556 / 5,056, 3 for 148), and the images cover S(n − 1).

All computed. Together with the skeleton ascent of §1.7 this is the f₁ part of U⁺ for n = 9–14.

### 2.4 Status of Theorem U⁺

Not proved. Proved in this round: Lemmas 1.1–1.3 and Theorem 1.4 (exhaustiveness at each fixed n ≥ 8), Lemma 2.0,
Lemmas 2.1–2.2 and Corollary 2.3. Computed: the f₁ slices for n = 9–14, A_n for n = 9–14, S(n) = Ins(S(n − 1)) for
n = 10–14, the skeleton ascent, and (Rounds 47–48) the f₀ side and the 2,188 closure skeletons for n = 9–20 and 30.
Open, and needed for U⁺ for all n ≥ 9:
1. **A_n for n ≥ 15** (the only missing step for the f₁ slice at every n, by Corollary 2.3). A counting sketch (not
   written out in detail, so labelled heuristic) gives it only for very large n: every interaction at a letter push
   costs loss ≥ 1 (all image syllables are a², a³ or b, so a merge with an image syllable loses ≥ 1 and a cancellation
   ≥ 4 in the a-factor, 2 in the b-factor; Lean `merge_loss_pos`), a push of loss ℓ ≥ 1 makes at most 2ℓ letters
   non-literal, so at most 2Λ + 2 ≤ 444 letters are non-literal; without a literal x the P₊-stretch of 6(n − 2)
   syllables would be covered by ≤ 2f syllables of literal y^{±1}, ≤ 5 surviving syllables per non-literal letter,
   ≤ Λ merged syllables and ≤ 10 syllables of two straddling letters, which fails once 6(n − 2) > 2f + 11Λ + 20, i.e.
   for n ≥ 411. Closing 15 ≤ n ≤ 410 needs a sharper bound — e.g. the minimal loss per period of a stretch covered
   without a literal x (a finite min-mean-cycle problem; all interactions sit at the active junctions xy, yx, XY, YX,
   so non-literal letters cluster around the ≤ 36 letters y^{±1}) — or more exact enumerations.
2. **Affine growth of Ins** (|S(n)| = 4,904 + 500(n − 9) for all n): the insertion map acts on the 3,746 skeletons by the
   ascent pairs (e, e′) of §1.7; a symbolic proof needs that the set of uncrossed period boundaries of a skeleton word is
   periodic in its long runs.
3. **Spawning and the family test** on the 2,188 closure skeletons (commutation with (e, e′)) — not attempted in this
   round; and the exact slices of the torus end-state families (85 T(2,5)-type and 40 T(2,2n−1)-type balls at n = 9,
   Round 46), which enter a complete closure statement.

## 3. Raised caps at n = 18–20 (256-bit store)

256-bit engine of Round 48 (`round48_en_wide.py`), seeds `round40_en_seeds.py n` (all OK), flags of Round 45
(`round40_en_run.sh ... und` with WLX = 2n + 20 + c, LX = 2n + 22 + c), each run a separate segment under
`nice -n 10`, `ulimit -v 3000000` (wall 164–847 s per run).

| c | n | exit | nodes | classes | end states in D / outside | T(2,2n−1) / T(2,5) | triples (g outside D, FAMESC, FAMOPEN) | torus families | hub tests (HUBESC, HUBOPEN) | re-entry | time (s) |
|---|---|------|-------|---------|------|------|------|---|---|---|---|
| 2 | 18 | 0 | 11,789 | 8,047 | 8,791 / 0 | 7,010 / 1,781 | 8,054 (0, 0, 0) | 2 | 1 (0, 0) | 26 | 177.5 |
| 2 | 19 | 0 | 11,789 | 8,047 | 8,791 / 0 | 7,010 / 1,781 | 8,054 (0, 0, 0) | 2 | 1 (0, 0) | 26 | 163.1 |
| 2 | 20 | 0 | 11,789 | 8,047 | 8,791 / 0 | 7,010 / 1,781 | 8,054 (0, 0, 0) | 2 | 1 (0, 0) | 26 | 173.9 |
| 4 | 18 | 0 | 55,604 | 39,820 | 42,615 / 0 | 32,984 / 9,631 | 39,829 (0, 0, 0) | 2 | 1 (0, 0) | 69 | 809.0 |
| 4 | 19 | 0 | 56,864 | 40,958 | 43,819 / 0 | 33,808 / 10,011 | 40,967 (0, 0, 0) | 2 | 1 (0, 0) | 69 | 846.8 |
| 4 | 20 | 0 | 58,124 | 42,096 | 45,023 / 0 | 34,632 / 10,391 | 42,105 (0, 0, 0) | 2 | 1 (0, 0) | 69 | 738.5 |

Round 45's laws (from n = 10, 11 (corrected in Round 48), 13, 14): Cl(n, 2) is constant (11,789 / 8,047 / 8,791 /
8,054 for n ≥ 9); Cl(n, 4) has nodes 45,524 + 1,260(n − 10), classes 30,716 + 1,138(n − 10), end states
32,983 + 1,204(n − 10), triples 30,725 + 1,138(n − 10), T(2,2n−1) 26,392 + 824(n − 10), T(2,5) 6,591 + 380(n − 10).
The values above are exactly these for n = 18, 19, 20 (Cl(n, 2) constant, Cl(n, 4) on the affine law). The single hub test is separated exactly (HUBSEP, the torus word xxxxxyy),
and the two long exact-torus start words are processed unpacked by the Round 48 guard.

Second checks (computed): the class profiles (by WL − 2n and by depth) of Cl(n, 2) agree for n = 18, 19, 20 except for
the n-independent torus class xxxxxyy, and the WL − 2n counts 2,617 (21) and 3,143 (22) are those of Round 45's
independent 64-bit runs at n = 15, 16. For Cl(n, 4) the growth of the class profile by WL − 2n from n = 18 to 19 and
from 19 to 20 is (15: 5, 17: 13, 18: 15, 19: 28, 20: 59, 21: 140, 22: 116, 23: 466, 24: 296), exactly the growth from
n = 13 to 14 of Round 45's 64-bit runs (results/round45_en_capr.txt).

## 4. Lean

`lean/ACResearch/Round49/EnF1Slice.lean` (imports Mathlib only; proofs by `decide`, `ring`, `linarith`, `nlinarith`,
`omega`): `img_weights`, `img_middle_weights`, `img_alternate`, `img_inverses`, `active_junctions` (the letter images,
their weights 9, 9, 3, 3, middle weights 6, 6, 0, 0, alternation, inverses, and the four active junctions),
`clean_cut_general`, `clean_cut_arith`, `clean_cut_arith_h2` (Lemma 1.1, arithmetic core), `prefix_budget`,
`prefix_budget_test`, `prefix_length` (Lemma 1.2), `return_cost_budget` (Lemma 1.3), `budget_221`, `budget_239`,
`odd_length`, `jblocks`, `key_length_weight` (Lemma 2.0: the blocks J₁, J₂ and the length 12n − 14 and weight 18n − 23 of
T(n)), `merge_loss_pos` (every merge with an image syllable loses ≥ 1, every cancellation ≥ 4; §2.4). `#print axioms`:
none, [propext], [propext, Quot.sound] or [propext, Classical.choice, Quot.sound] (results/round49_en_lean.txt). The tree
argument of Lemma 1.1, the reduction in Lemma 2.0 and the enumerator itself are not formalised.

## 5. Files and reproduction

- `experiments/round49_en_f1slice.cpp` — the enumerator. `g++ -O2 -march=native -std=c++17 -o f1slice
  experiments/round49_en_f1slice.cpp; ./f1slice n 2n+22 slice_n<n>.txt 14 100`; `./f1slice --rctest 100` (RC unit test).
- `experiments/round49_en_f1checks.py` — `cmp SLICE KNOWN…` (§1.6 check 1, KNOWN = the W_E-frozen seed words of
  `$E46/sl<n>` and the cap-raised word files), `canon`, `descent`, `align`, `ascent` (§2.3), `rcbrute BIN` (§1.6 check 4),
  `rwalk n CAP SECONDS SLICE SEED` (§1.6 check 3; CAP = L + 24, 60 s at n = 9 and 40 s at n = 10–12, seeds 1–4).
- `experiments/round49_en_f1seed.sh` — seeding into Cl^K(n, 0) and comparison (`SC=<scratch> BIN=<256-bit open40>
  bash experiments/round49_en_f1seed.sh n SLICE $E46/sl$n/runs/en${n}_s12.seeds $E46/sl$n/runs`).
- `results/round49_en_f1slice.txt` (all f₁ outputs), `results/round49_en_f1slice_words.txt.gz` (the slices, n = 9–14),
  `results/round49_en_capr.txt` (§3), `results/round49_en_lean.txt` (axioms).
- `lean/ACResearch/Round49/EnF1Slice.lean`.

Not done: the port of the guard and the 256-bit store to `round43_exact_open.cpp` with a certified closure rerun.

## 6. Leads for Round 50

1. **The alignment property A_n for n ≥ 15** (§2.4 item 1). By Corollary 2.3 it is the only missing step for the exact
   f₁ slice at every n: S(n) = Ins^{n−9}(S(9)). The crude count gives n ≥ 411; a min-mean-cycle bound on the loss per
   period of a P₊-stretch covered without a literal x (all interactions sit at the active junctions next to the ≤ 36
   letters y^{±1}) should bring the threshold down to a range the enumerator can cover (about 1.5–3 minutes per n at
   n = 12–14; the DFS splits by its first letters into independent segments).
2. **Exact slices of the torus end-state families** (85 T(2,5)-type and 40 T(2,2n−1)-type balls at n = 9) with the same
   clean-cut method: the argument of Lemma 1.1 needs only a hyperbolic image in a free product and a bound on the middle
   weights of the letter images that is small against K/C (here 6 per run, 3C < K). Together
   with f₀ (Round 47) and f₁ (this round) these are the inputs of a complete BL-T / U⁺ statement.
3. **U⁺ commutation** on the 2,188 closure skeletons: per skeleton, compare the frozen-move partners at n and n + 1 under
   the ascent pair (e, e′) symbolically (periodic words); Lemmas 2.1–2.2 are the model (insertion of literal periods at
   uncrossed boundaries), starting with the 500 split skeletons.
