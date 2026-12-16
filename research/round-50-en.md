# Round 50 — track en (E(n) family): the alignment property A_n for every n, the torus end-state families, U⁺

No disproof is claimed. Nothing in this report is an elimination (no frame, coincidence or family-test element outside D
was found).

Notation as in Rounds 44–49: E(n) = (R_n, W_E), R_n = xⁿyX^{n−1}y, W_E = xyXYYYXYYYXyxyyy, cap L = C = 2n + 22;
f₀ = Fam(R_n, [W_E]) (R_n frozen), f₁ = Fam(W_E, [R_n]) (W_E frozen); S(n) = S(n, 2n + 22) is the f₁ slice (f₁ words
of length ≤ L up to rotation and inversion); Cl^K(n, 0) is the slice-seeded closure of Rounds 46–49. Q = ℤ/5 ∗ ℤ/2 =
⟨a⟩ ∗ ⟨b⟩, frame φ: x ↦ a³ba²ba³b, y ↦ ba² (so X ↦ ba²ba³ba², Y ↦ a³b), syllable weights |a^k| = min(k, 5 − k), |b| = 1,
letter weights 9, 9, 3, 3. The cyclic key is T(n) = P₊^{n−2} J₁ P₋^{n−3} J₂ (Round 49 Lemma 2.0) with P₊ = φ(x),
P₋ = φ(X), J₁ = a³ba⁴ba³ba², J₂ = ba²ba³ba⁴ba³b, of weight K = 18n − 23; the budget of a word V of S(n) is
9C − K = 221 = Λ + 6f + 9(C − |V|) (Λ = cyclic loss of φ(V), f = number of letters y^{±1}). No group computation with
GAP's SL(2, q) is used in this report; the only groups are Q, ℤ/P ∗ ℤ/2 and the torus-knot groups of §2.

## 0. Results

| # | Result | Label | § |
|---|---|---|---|
| 1 | **Fact A (segments).** For a factor R of the linear normal form N(V′), the input segment Σ_R (from the syllable that creates R's first entry to the last syllable merged into R's last entry) reduces on an empty stack to R with the same merges; the loss of V′ is at least the sum of the losses of the Σ_R over any factorisation of N(V′) | proved | §1.2 |
| 2 | **Cost accounting (Lemma 1.4).** In a clean rotation V′ of V ∈ S(n), the pieces of the two stretch regions M₊ (length 6(n − 2) + 5) and M₋ (length 6(n − 3) + 9) cost (loss + 6 per y-letter) at most 215 in total | proved; arithmetic in Lean (`EnAlign.budget`, `a4_not_image`, `a4_merge_loss`, `weight_triangle`, `mplus_ends`, `mminus_ends`, `img_phase`) | §1.1, §1.2 |
| 3 | **Local search.** Minimal cost c₊(l), c₋(l) of an input segment whose reduction is a factor of length l of P₊^∞ (P₋^∞) without a *good* literal x (X): within budget 221 the longest such factor has 42 (43) syllables; two such factors of total cost ≤ 215 have total length ≤ 54 (55) | computed (exact branch and bound `round50_en_xfree.cpp`, 59–61 M nodes, 2–3 min); second checks: plain DFS and an independent Python brute force agree at small budgets, and 75,572,389 real segments of the 98,129 clean rotations of S(9) all respect the tables | §1.3, §1.5 |
| 4 | **Theorem 1.6: A_n holds for every n ≥ 11.** Every clean rotation of every word of S(n) has a good literal x inside the P₊ stretch and a good literal X inside the P₋ stretch | **proved** from Round 49 Lemma 1.1, Fact A, Lemma 1.4 and the computed tables of item 3; the arithmetic in **Lean** (`EnAlign.pair_bound_x`, `pair_bound_X`, `single_bound_x`, `single_bound_X`, `threshold`, `align_x`, `align_X`, `align_x_single`, `align_X_single`) | §1.4 |
| 5 | **Corollary 1.7: S(n) = Ins^{n−9}(S(9)) for every n ≥ 9** — the exact f₁ slice at every n, by iterated insertion of literal periods (Round 49 Lemma 2.2) | **proved** (Round 49 Corollary 2.3 + A₁₀, computed in Round 49, + Theorem 1.6), conditional on the computed S(9), A₁₀ and the tables | §1.6 |
| 6 | n = 15, 16, 17 out of sample: the enumerator gives \|S(15)\| = 7,904 = 4,904 + 500·6, \|S(16)\| = 8,404, \|S(17)\| = 8,904; A₁₅ holds for all 7,904 words; Ins(S(14)) = S(15), Ins(S(15)) = S(16), Ins(S(16)) = S(17) exactly | computed (enumerator, 1.4–1.9·10⁹ DFS nodes each; insertion and deletion checks) | §1.6 |
| 7 | S(n) for n = 16–20 from the insertion map (exact by item 5): see §1.6; the 3,746 skeletons of the f₁ slice and their two-sided ascent persist through n = 20 | computed | §1.6 |
| 8 | \|S(n)\| = 4,904 + 500(n − 9) for every n | conjectured (computed for n ≤ 20); open | §3 |
| 9 | **Torus end states.** In all 62 stored cap-L closure runs (Cl^K(n, 0), Cl⁺(n, 0) and seed variants, n = 5–20 and 30, including the seeded runs of Rounds 49–50), every torus end state lies exactly in f₀ (T(2, 2n − 1)-type) or f₁ (T(2, 5)-type) for n ≥ 6, and all frames of a family lie in one D-coset. The 85 T(2,5)-type and 40 T(2,2n−1)-type balls of Round 46 are cap-L pieces of f₁ and f₀. (Cap-raised closures Cl(n, 2), Cl(n, 4) contain 14 resp. 66 end states with two other torus words t ~ α(W_E), α an explicit automorphism of F(x, y); all 456 lie in α(f₁) with transported frames in D.) | computed; each membership is an exact conjugacy test in a torus-knot group (§2.1, proved); independent second checks with Round 48's f₁ test and Round 47's f₀ slice on 69 runs, and with explicit α, α^{−1} on the 14 cap-raised runs: 0 failures | §2 |
| 10 | **Exact slices of the torus end-state families** = the f₀ slice (Round 47, every n ≥ 9) and S(n) (item 5, every n ≥ 9), each with a completeness proof; seeded into Cl^K(n, 0) for n = 9–20 (n = 9–12 Round 49, n = 13–20 this round): no closure changes, no element outside D | proved (slices) / computed (seeding) | §2.3 |
| 11 | Theorem U⁺ | **open**. Its f₁ input (Round 48 §3.4 item 3) is now proved for every n; the torus end-state families are identified. Remaining: spawn commutation and family-test commutation for the non-torus node types (no frame known), and the symbolic skeleton ascent of S(n) (500 split skeletons; computed to n = 20) | §3 |

## 1. The alignment property A_n for every n

### 1.1 The two stretch regions

Cyclically T(n) = M₊ · a⁴ · M₋ · a⁴ with

  M₊ = (ba³b) P₊^{n−2} (a³b), a factor of P₊^∞ of length 6(n − 2) + 5,
  M₋ = (ba³ba²) P₋^{n−3} (ba²ba³b), a factor of P₋^∞ of length 6(n − 3) + 9,

(the last 3 syllables of J₂ and the first 2 of J₁ continue P₊^∞; the last 4 of J₁ and the first 5 of J₂ continue P₋^∞;
the a⁴ of J₁ and of J₂ separate them; 6(n − 2) + 5 + 6(n − 3) + 9 + 2 = 12n − 14 = |T(n)|). Lean: `mplus_ends`,
`mminus_ends`, `m_lengths`; `round50_en_mregions.py` re-derives the block form by direct reduction of φ(R_n) and checks the
two lengths and that the full images φ(x), φ(X) occur in the cyclic key only at the stretch periods, n = 9–40. The image
a³ba²ba³b occurs in P₊^∞ only at phase 0 (Lean `img_phase`; likewise φ(X) in P₋^∞), and the phase-0 positions of M₊
with six syllables of room are exactly the n − 2 periods of the stretch. Hence **a literal x whose image lies in M₊ is a period of the P₊^{n−2} stretch**
(and likewise for X and M₋).

A letter of a clean rotation V′ (Round 49 §1.2: N(V′) is a rotation of T(n) or its split form a^j τ[1..] a^k) is
*literal* if no syllable of its image is ever cancelled or merged while φ(V′) is reduced (Round 49 §2.2). Call it *good*
if it is literal, is not the first or the last letter of V′, and its two neighbours are not mutually inverse (for x the
only bad neighbourhoods are y·x·Y and Y·x·y). A_n (Round 49 Corollary 2.3) says: every word of S(n) has a clean rotation
with a good literal x inside the P₊ stretch and a good literal X inside the P₋ stretch. (Deleting two good letters keeps
the word freely reduced, also when they are one letter apart, and keeps the first and last letters.)

### 1.2 Fact A and the cost accounting

Reduce the syllable sequence σ of φ(V′) letter by letter with a stack (b·b cancels; a^i·a^j merges into a^{i+j}, popped if
i + j ≡ 0). Every stack entry has a *creator* (the input syllable that pushed it) and a *group* (the creator and every
input syllable merged into it later).

**Fact A.** Let τ = N(V′) (the final stack) and R = τ[i..j]. Let c be the creator of τ[i] and g the last member of the
group of τ[j], and Σ_R = σ[c..g]. Then the reduction of Σ_R on an empty stack performs exactly the operations that the
reduction of σ performs between c and g, and ends with R.

*Proof.* When c is pushed, τ[i]'s entry is created directly above τ[i − 1]'s entry; τ[i] survives, so from then on the
entries τ[0..i − 1] are never on top and are never touched; the operations between c and g therefore only involve entries
above position i − 1 and are the same on an empty stack. At time g the entry τ[j] is on top and complete (g is the last
member of its group), and the entries τ[i..j − 1] below it are final. ∎

If τ = R₁R₂⋯R_k, the segments Σ_{R_r} are disjoint and in order; the syllables between them (and before Σ_{R₁}, after
Σ_{R_k}) are pushed on a complete entry and removed among themselves, so they reduce to the empty word. With
Λ(u) = w(u) − w(N(u)) (w = sum of syllable weights), Λ is additive over concatenation through normal forms
(Λ(uv) = Λ(u) + Λ(v) + Λ(N(u)N(v))), hence **Λ(σ) ≥ Σ_r Λ(Σ_{R_r})**. Define for a segment Σ

  cost(Σ) = Λ(Σ) + 6 · #{letters y^{±1} with a syllable in Σ}.

**Lemma 1.4 (cost accounting).** Let n ≥ 8, V ∈ S(n) and V′ a clean rotation. Factor the linear normal form N(V′) into
the *pieces* of M₊ and M₋ (the maximal factors lying in M₊ or M₋, at most two per region, at the two ends of N(V′) when
the cut of the rotation falls inside the region), the a⁴ syllables and, in the split case, the split first syllable.
Then the pieces of M₊ have total length ≥ |M₊| − 1 (likewise M₋), and

  Σ_{pieces P} cost(Σ_P) ≤ 221 − 6 = 215.

*Proof.* 9|V| − 6f − Λ_cyc = K, where Λ_cyc = w(σ) − K is the linear loss plus, in the split case, the merge loss
|a^j| + |a^k| − |a^{j+k}| ≥ 0 of the first and last syllable; so Λ_cyc + 6f = 9|V| − K ≤ 9C − K = 221 (Lean `budget`).
By Fact A the linear loss is at least the sum of the losses of the segments of the factorisation. An a⁴ of τ is not an
image syllable (Lean `a4_not_image`), so its group has m ≥ 2 image a-syllables, each of weight 2, and its segment loses
≥ 2m − 1 ≥ 3 (Lean `a4_merge_loss`); if the split syllable is an a⁴, its two groups (m_j, m_k ≥ 1) and the cyclic merge
lose ≥ (2m_j − |a^j|) + (2m_k − |a^k|) + (|a^j| + |a^k| − 1) = 2m_j + 2m_k − 1 ≥ 3. A split syllable inside M₊ or M₋ is
left out of the pieces (hence total length ≥ |M| − 1; M₊ and M₋ begin and end with b, so a split a-syllable is interior
and leaves two pieces) and contributes ≥ 0 (triangle inequality, Lean `weight_triangle`).
Letters y^{±1}: an image of y^{±1} has two syllables and the segment of an a⁴ has at least two, so no y-letter meets the
segments of two pieces of different regions, and the two pieces of one region lie at the two ends of σ; so the y-letters
charged to the pieces are distinct and 6f ≥ their total charge. Altogether Σ cost(Σ_P) + 6 ≤ Λ_cyc + 6f ≤ 221. ∎

### 1.3 The local search

For the stretch letter s = x (P = P₊) or s = X (P = P₋), `experiments/round50_en_xfree.cpp` enumerates the segments
Σ = (suffix of a letter image starting at a syllable of the type of P[φ₀]) (full letter images) (prefix of a letter image),
consecutive letters not inverse, for each phase φ₀ = 0..5, whose reduction on an empty stack is the factor of P^∞ of some
length l starting at phase φ₀ and in which no letter s is *unexcused intact*. Intact: its six image syllables are on the
final stack, never merged. Excused (mode 1): it is the first or the last letter of Σ, or it sits between y and Y (Y and y).
Mode 0 excuses nothing (a stronger statement, used as a cross-check). Output: for every l the minimal cost c(l) of such a
segment, among those of cost ≤ B = 221, and the largest l.

*Why every real piece is covered.* Let P be a piece of M₊ in a clean rotation V′ without a good literal x in the P₊
stretch. An intact x of Σ_P is literal in V′ (by Fact A the reduction of Σ_P is the reduction of σ in that window, and the
entries of P are never touched afterwards) and its image lies in P ⊆ M₊, so it is a stretch period (§1.1); by assumption
it is not good. If it is not the first or last letter of Σ_P, it is not the first or last letter of V′ and its neighbours
in V′ are its neighbours in Σ_P, so these are y and Y (or Y and y): in every case it is excused. Hence Σ_P is one of the enumerated segments and **cost(Σ_P) ≥ c̄₊(|P|) := min_{l ≥ |P|} c₊(l)**.
(The relaxations — the first letter of Σ unconstrained on its left, first and last letters of Σ excused — only enlarge
the search.)

*Exactness of the branch and bound.* Each rule discards only branches without a completion of cost ≤ B, or branches
dominated by an explored state.
1. *Junk bound.* If the stack is a matched prefix of P^∞ plus junk z on top (the first mismatching a-syllable may still
   be corrected by a merge and is not counted), every completion costs ≥ cost + 2w(z): an a-syllable a^r removed by merges
   with incoming syllables s₁, …, s_t (Σ s_i ≡ −r) loses |a^r| + Σ|s_i| ≥ 2|a^r| by the triangle inequality (Lean
   `weight_triangle`); a b is removed by one cancellation, loss 2.
2. *Return cost.* In ℤ/5 ∗ ℤ/2 two normal forms cancel only by exact inverses, with at most one partial merge at the
   end; so the rest of the segment must reduce on its own to a word beginning with the inverses ρ of the top D junk
   syllables (D = min(10, |junk|)), at cost ≥ RC′(ρ, ℓ) = the minimal cost of a letter sequence (first letter ≠ ℓ^{−1},
   the last one possibly a prefix of an image) whose reduction begins with ρ — computed exactly by a nested branch and
   bound (same junk bound; it stops at the first moment the prefix is reached, which is no later than in any completion)
   and memoised with exact values and lower bounds. The split point is a letter boundary, so no y-letter is charged twice.
3. *Intact-letter bound.* An unexcused intact letter s at stack index d must be destroyed (its last syllable b popped),
   which first needs every entry above it removed: cost ≥ 2(w(above) + 1).
4. *Dominance.* States with the same phase φ₀, the same min(k, 90) (k = matched length), the same junk string, the same
   last letter, the same excuse status of a pending top letter and the same depth (below the top) of the lowest
   unexcused intact letter: the one with lower cost and larger k dominates. For k < 90 the two stacks coincide syllable
   by syllable and the future depends only on the listed data. For k ≥ 90 the stacks coincide in their top part (popping
   90 syllables of P^∞, weight 135, costs > 221) and the phase of the top is fixed by the depth of the lowest unexcused
   intact letter (intact letters sit at phase 0); such a letter exists in every reached state with k ≥ 90, since k grows
   only by pushes onto a junk-free stack, where the state is recorded, and the recorded maximum is 43 < 90. A dominated
   continuation reappears with length larger by k_A − k_B and smaller cost, which can only lower the suffix minimum c̄
   used below.
5. *Letter cap 2,000 per segment*: never reached (largest segment 32 letters, 0 cap prunes in every run).

**Results** (`results/round50_en_xfree.txt`; mode 1, B = 221, 2–3 minutes per run):

| l | ≤ 12 | 13 | 14–15 | 16–18 | 19 | 20–22 | 23–24 | 25 | 26–28 | 29–30 | 31 | 32–34 | 35–36 | 37 | 38–40 | 41–42 | 43 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c₊(l) (x, P₊) | 0 | 48 | 60 | 70 | 84 | 94 | 106 | 120 | 130 | 142 | 156 | 166 | 178 | 192 | 202 | 214 | > 221 |

| l | ≤ 12 | 13 | 14–15 | 16–19 | 20–23 | 24–25 | 26–29 | 30–31 | 32–35 | 36–37 | 38–41 | 42–43 | 44 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| c₋(l) (X, P₋) | 0 | 12 | 60 | 68 | 92 | 104 | 128 | 140 | 164 | 176 | 200 | 212 | > 221 |

So within the budget a P₊ factor without a good literal x has at most 42 syllables (witness segment
xxyxyyyxyyXYYXYXYYXYXYYXYXYYXYX, cost 214), a P₋ factor at most 43 (XXYXYYYXYYxyyxyxyyxyxyyxyxyyxyx, cost 212); in mode 0
(no excuses) 41 and 42. Covering a period of a stretch without a good literal letter costs about 30, i.e. about 5 per
syllable, against the ≈ 0.5 per syllable that Round 49's counting sketch (n ≥ 411) could guarantee. The tables are
non-decreasing (Lean `costx_mono`, `costX_mono`), so c̄ = c for l ≥ 1.

### 1.4 Theorem 1.6

**Theorem 1.6.** For every n ≥ 11, every clean rotation V′ of every V ∈ S(n) has a good literal x inside the P₊^{n−2}
stretch and a good literal X inside the P₋^{n−3} stretch. In particular A_n holds for every n ≥ 11.

*Proof.* A clean rotation exists by Round 49 Lemma 1.1 (n ≥ 8). Suppose V′ has no good literal x in the P₊ stretch. By
Lemma 1.4 the pieces of M₊ — one piece of length 6(n − 2) + 5, or two of total length ≥ 6(n − 2) + 4 — have total cost
≤ 215, and by §1.3 each costs at least c̄₊ of its length. Lean `single_bound_x` / `pair_bound_x`: one piece of cost
≤ 215 has length ≤ 42, two pieces of total cost ≤ 215 have total length ≤ 54. For n ≥ 11, 6(n − 2) + 5 ≥ 59 > 42 and
6(n − 2) + 4 ≥ 58 > 54 (Lean `threshold`, `align_x`, `align_x_single`): contradiction. The same with X, M₋ (length
6(n − 3) + 9 ≥ 57), the bounds 43 and 55 (Lean `single_bound_X`, `pair_bound_X`, `align_X`, `align_X_single`). ∎

At n = 10 the contiguous case is excluded (53 > 42) but the split case is not (52 ≤ 54), so A₁₀ rests on Round 49's
computation (all 5,404 words). The proof is **conditional on the computed tables c₊, c₋** (exhaustive search, §1.3, with
the second checks of §1.5); the arithmetic from the tables to the threshold is in Lean.

### 1.5 Second checks of the tables

1. *Plain DFS.* `round50_en_xfree_plain.cpp` (no memo, no return cost, its own literal test) gives identical tables at
   B = 40, 60, 80 in both modes (`results/round50_en_xfree.txt`, check 1; during development also B = 100 in mode 0 and
   B = 120 in mode 1).
2. *Independent brute force.* `round50_en_xfree_brute.py` (Python, re-reduces every prefix from scratch with its own
   stack and origin bookkeeping) gives identical tables at B = 40 in mode 0 (check 2; during development also B = 60).
3. *Real segments.* `round50_en_segcheck.py 9 S(9) results/round50_en_xfree.txt`: for all 4,904 words of S(9), all of
   their clean rotations, and every factor R of a piece of M₊ or M₋ whose segment has no good literal stretch letter
   strictly inside, cost(Σ_R) (computed from the actual reduction) is ≥ c(|R|): 98,129 clean rotations, 75,572,389 such
   factors, **0 violations**, minimal slack 0 on both sides (the table values are attained by real segments), longest such
   factor 30 syllables on both sides (`results/round50_en_segcheck.txt`).
4. *Out of sample.* A₁₅ holds for all words of the enumerated S(15), and the enumerated S(16), S(17) equal the inserted
   ones (§1.6).

### 1.6 Consequences: the f₁ slice for every n

**Corollary 1.7.** S(n) = Ins^{n−9}(S(9)) for every n ≥ 9, where Ins is Round 49's insertion of x and X at uncrossed
period boundaries of the two stretches (Lemma 2.2).

*Proof.* Round 49 Corollary 2.3 gives S(n) = Ins(S(n − 1)) whenever A_n holds; A₁₀ is computed (Round 49) and A_n for
n ≥ 11 is Theorem 1.6. ∎ (Conditional on the computed S(9) — Round 49 Theorem 1.4, exhaustive — A₁₀ and the tables.)

*n = 15, out of sample* (`round49_en_f1slice.cpp`, `f1slice 15 52 OUT 14 100`, 295 s, 1,442,070,568 DFS nodes): 7,904
words = 4,904 + 500·6; by length 31:1, 41:2, 43:6, 45:151, 47:537, 49:1,110, 51:6,097 (on the affine laws of Round 49);
by number of y-letters 2:1, 11:22, 13:812, 14:84, 15:3,360, 16:1,966, 17:1,412, 18:240, 19:6, 20:1. `round49_en_f1checks.py
align 15 S(15) S(14)`: A₁₅ holds for all 7,904 words and every deletion lands in S(14); `ascent 15 S(14) S(15)`:
1,182,039 insertion pairs, 7,904 distinct results, 0 outside S(15), 0 words of S(15) not reached. With the skeleton code of
Round 48 (`round48_en_skeleton.py 3`, words canonicalised by `round49_en_f1checks.py canon`): 3,746 skeletons on
n = 9–15, all present at n = 9, two-sided ascent P(n + 1) = (P(n) + e) ∪ (P(n) + e′) at every step (3,226 with e = e′
and two long runs, 20 with e = e′ and three, 500 with e ≠ e′ and three long runs). All computed.

*n = 16–20 by insertion.* By Corollary 1.7 the insertion map computes S(n) exactly. `round50_en_insert.py 14 S(14) 20`:

| n | \|S(n)\| | 4,904 + 500(n − 9) | insertion pairs | by length (L − 21, L − 11, L − 9, …, L − 1) | time |
|---|---|---|---|---|---|
| 15 | 7,904 | 7,904 | 1,182,039 | 1, 2, 6, 151, 537, 1,110, 6,097 | 61 s |
| 16 | 8,404 | 8,404 | 1,470,138 | 1, 2, 6, 161, 571, 1,174, 6,489 | 102 s |
| 17 | 8,904 | 8,904 | 1,801,405 | 1, 2, 6, 171, 605, 1,238, 6,881 | 126 s |
| 18 | 9,404 | 9,404 | 2,178,840 | 1, 2, 6, 181, 639, 1,302, 7,273 | 164 s |
| 19 | 9,904 | 9,904 | 2,605,443 | 1, 2, 6, 191, 673, 1,366, 7,665 | 190 s |
| 20 | 10,404 | 10,404 | 3,084,214 | 1, 2, 6, 201, 707, 1,430, 8,057 | 202 s |

(lengths L − 21 = 2n + 1, L − 11, L − 9, L − 7, L − 5, L − 3, L − 1; the counts at L − 7, …, L − 1 grow by 10, 34, 64, 392
per unit n, as in Round 49). Every word of S(n − 1) has a clean rotation; all results have length ≤ L. The inserted S(15)
equals the enumerated S(15) word for word. Skeletons (`round48_en_skeleton.py 3` on n = 9–20): still 3,746, all present at
n = 9, the two-sided ascent holds at every step n = 9 → 20 with one pair (e, e′) per skeleton (3,226 + 20 with e = e′,
500 with e ≠ e′), and the class counts are 4,904 + 500(n − 9) for n = 9–20. Independent checks (computed, `./f1slice 16 54 OUT 14 100` and `./f1slice 17 56 OUT 14 100`, 1.68·10⁹ and 1.94·10⁹ DFS nodes, 3–5 min; results file Parts 6, 6b): the enumerator gives 8,404 words at n = 16 and 8,904 at n = 17, identical word for word to the inserted S(16) and S(17). Words:
`results/round50_en_f1slice_words.txt.gz` (n = 15–20; n = 9–14 in Round 49's file). Computed (exact by Corollary 1.7).

## 2. The torus end-state families

### 2.1 Exact invariants (proved)

An end state of a closure run is a pair (W, t) with t a torus word: after a signed letter permutation p, p(t) is a
rotation of W_E^{±1} (T(2,5)-type) or of R_n^{±1} (T(2,2n−1)-type), and the family of the end state is
Fam(p(t), [p(W)]) = {V : V^{±1} is conjugate to p(W) in G_{p(t)} = ⟨x, y | p(t)⟩}. Both groups are torus-knot groups,
and conjugacy in them is decided exactly by a central-extension invariant:

* T(2,5): G_{W_E} has centre Z ≅ ℤ and G_{W_E}/Z ≅ Q through φ (Round 48 §4, Lemma 4.3); its abelianisation is ℤ via
  (p, q) ↦ p − q (exponent sums of x and y; W_E has exponent sums (−1, −1)).
* T(2, P), P = 2n − 1: the automorphism ν: x ↦ x, y ↦ x^{n−1}y of F(x, y) maps R_n to x^P y², so G_{R_n} ≅ ⟨x, y | x^P y²⟩,
  with centre ⟨x^P⟩ and quotient ℤ/P ∗ ℤ/2 (x ↦ a, y ↦ b); its abelianisation is ℤ via (p, q) ↦ 2p − q (R_n has
  exponent sums (1, 2)).

In both cases g and h are conjugate iff their images in the free product are conjugate (cyclic normal forms equal up to
rotation) and their abelian coordinates agree: if ḡ = k̄h̄k̄^{−1} then g = khk^{−1}z with z central, and z = 1 because the
centre maps injectively to the abelianisation ℤ (otherwise G → ℤ would factor through the free product, whose
abelianisation ℤ/5 × ℤ/2 resp. ℤ/P × ℤ/2 is finite — the argument of Round 48 Lemma 4.3). With inversion, the invariant
(rotation class of the cyclic normal form, abelian coordinate) is compared jointly up to inversion. f₁ = the class of
R_n in G_{W_E}, f₀ = the class of W_E in G_{R_n} (`experiments/round50_en_torusfam.py`). Sanity check
(`round50_en_torusfam_check.py`): all 4,904 words of S(9) have the f₁ invariant, 0 of 2,000 random single-letter mutants
do, and 5,000 of 5,000 R₉-frozen seed words of Cl^K(9, 0) have the f₀ invariant.

### 2.2 Results (computed)

`round50_en_torusfam.py sig_en{n}_und.txt n` on the signature files of every stored closure run of Rounds 48–50
(`results/round50_en_torusfam.txt`):

| run | n | end states | T(2,5)-type → family | T(2,2n−1)-type → family | D-cosets per family |
|---|---|---|---|---|---|
| Cl^K(9,0) (R46 `sl9`, R48 rerun `w09_sl`, R49 seeded with S(9)) | 9 | 2,828 | 580 → f₁ | 2,248 → f₀ | 1 / 1 |
| Cl^K(10,0) (R48 `f1x10_sl`, R49 seeded) | 10 | 3,010 | 634 → f₁ | 2,376 → f₀ | 1 / 1 |
| Cl^K(11,0), Cl^K(12,0) (R48 `f1x11_sl`, `f1x12_sl`, R49 seeded) | 11, 12 | 3,192; 3,374 | 688; 742 → f₁ | 2,504; 2,632 → f₀ | 1 / 1 |
| Cl^K(13,0) (R48 `g13_sl`, `w13_sl`; seeded with S(13)) | 13 | 3,556 | 796 → f₁ | 2,760 → f₀ | 1 / 1 |
| Cl^K(14,0) (R48 rerun of R47 `fix14`; seeded with S(14)) | 14 | 3,738 | 850 → f₁ | 2,888 → f₀ | 1 / 1 |
| Cl^K(n,0), n = 15–20, 30 (R48 `r56`, `r60`, `w17_sl`–`w20_sl`, `w30_sl`; n = 15–20 also seeded with S(n)) | 15–20, 30 | 3,920 … 4,830; 6,650 | 904 … 1,174; 1,714 → f₁ | 3,016 … 3,656; 4,936 → f₀ | 1 / 1 |
| Cl⁺(9, 0), the torus-ball closure of Round 46 whose end states make the 85 + 40 balls (R48 rerun `r16_n9`) | 9 | 2,746 | 539 → f₁ | 2,207 → f₀ | 1 / 1 |
| other Cl⁺, cap and seed variants (R48 `g13_tb`, `w18_tb`–`w20_tb`, `w30_tb`, reruns `r03`–`r64`, `test9`), n = 5–17 | 5–17 | 2,120 – 4,102 | all → f₁ | all → f₀ | 1 / 1 |

In every run all end states are of the two types and land in f₁ resp. f₀, except at n = 5 (`r03`), where 14 end states
carry other torus words (outside the range n ≥ 9). Every end state admits exactly two valid signed permutations, and all
(end state, permutation, frame) entries of a family lie in a single D-coset (0 mismatches). The family keys have weight
18n − 23 (f₁) and 9n + 4 (f₀). Round 46's torus saturation (§2.3 there) grouped the 2,746 end states of Cl⁺(9, 0) into
125 balls B(t*; W; L), 85 with t* ~ W_E and 40 with t* ~ R_n; since every one of these end states lies in f₁ resp. f₀
(run `r16_n9`), **the 85 T(2,5)-type balls are cap-L pieces of the single family f₁ and the 40 T(2,2n−1)-type balls are
cap-L pieces of f₀** — there is no third family, and the exact slice of each ball's family is S(9) resp. the f₀ slice.
Each identification is an exact membership proof (§2.1); the statement "every torus end state is in f₀ ∪ f₁" is computed
for the runs listed, not proved for all n.

*Independent second check* (`experiments/round50_en_torusfam_check2.py SIG n F0SLICE`, `results/round50_en_torusfam.txt`
part 5): on all 69 stored undirected closure runs with n ≥ 9 (the runs above plus the cap-raised d2/d4/f2 variants of
Round 45's Cl(n, c)), all 182,324 (end state, permutation) pairs of T(2,5)-type pass Round 48's own f₁ membership test
(`round48_en_f1test.py`, Lemma 4.3), and of the 691,410 pairs of T(2,2n−1)-type the 498,988 whose word has length ≤ L all
lie in Round 47's enumerated f₀ slice (19,274 + 1,004(n − 9) words); the other 192,422 (cap-raised runs, words longer than
L) are covered only by the exact invariant. 0 failures.

*Cap-raised closures.* Part 6 of the results file applies the exact invariant to all 73 stored undirected runs, including
the 17 cap-raised variants (Round 45's Cl(n, 2), Cl(n, 4) and the f2 runs, word lengths up to L + 4). There, besides the
f₀/f₁ end states (again one D-coset per family, 0 mismatches), **in each of the 9 runs with cap L + 2 (d2) 14 end states,
and in each of the 5 runs with cap L + 4 (d4) 66 end states, carry two other torus words** (the 3 f2 runs have none), XYXYYXYXYxyyxyxyyxY and XYxYxYYxYxYXyyXyXyy (length 19, up to rotation and inversion), which are not
W_E or R_n under a signed letter permutation; at n = 5 (cap L) 14 end states carry four short ones. The engine reported
their T(2,·) reflections in D (Round 48 reruns, 0 outside D), so they are no elimination. `round50_en_whred.py`
(part 7): two or three elementary Nielsen transformations carry each of them (and the four short ones of n = 5) to the
same 7-letter word as W_E (XXXYxxY up to rotation, inversion and signed letter permutation; W_E itself needs three), so
they are automorphic images of W_E, of T(2,5)-type.

*Transport to f₁ (computed; results file parts 8–9).* For such an end state (W, t), the reduction gives automorphisms
A_t, A_E of F(x, y) and a signed letter permutation π with A_t(t) ~ π(A_E(W_E))^{±1}, so α = A_t^{−1}πA_E satisfies
α(W_E) ~ t^{±1}; α induces an isomorphism G_{W_E} → G_t, hence Fam(t, [W]) = α(Fam(W_E, [α^{−1}(W)])) (proved, by
definition). `round50_en_torusfam_other.py SIG n` tests V = α^{−1}(W) with the exact f₁ invariant of §2.1 and transports the
engine's frame F of W to F·μ(α^{−1})^{−1}, exactly as `round50_en_torusfam.py` treats the signed permutations. On the 14
cap-raised runs with n ≥ 9 (9 × 14 + 5 × 66 = 456 end states, 912 (end state, π) pairs) and on n = 5 (14 end states,
28 pairs): **every pair has α^{−1}(W) ~ R_n^{±1} in G_{W_E}, so every extra end state lies in α(f₁)**, and all 940
transported frames lie in D, the D-coset of the run's ordinary f₁ entries — no element outside D, so no elimination.
Control: the same transport applied to 300 ordinary T(2,5)-type end states of the n = 9 d4 run returns f₁ and D for all
732 pairs. Independent second check (`round50_en_torusfam_other_check.py SIG n`): it builds α and α^{−1} explicitly as
pairs of reduced words, verifies α∘α^{−1} = α^{−1}∘α = id and α(W_E) ~ t^{±1} by comparing cyclic words, and tests
α^{−1}(W) with Round 48's f₁ test (Lemma 4.3): 940 of 940 pairs pass. For the two 19-letter words,
α = (x ↦ xyXyyX, y ↦ xYY) for t = xyXyXyyXyXyxYYxYxYY ~ XYxYxYYxYxYXyyXyXyy and α = (x ↦ YYXY, y ↦ yxy) for
t = xyxyXYYXYXYYXyxyxyy ~ XYXYYXYXYxyyxyxyyxY (each with a second α′ = αβ, β(W_E) ~ W_E^{±1}). So these end states form
no third family: they are automorphic images of f₁ with frames in D. They do not occur in any cap-L closure with n ≥ 6,
so they do not affect Cl^K(n, 0) or Cl⁺(n, 0).

### 2.3 Exact slices, seeding, closure

The exact cap-L slices of the torus end-state families are therefore the f₀ slice (Round 47, Theorems 1.6–1.7: exact for
every n ≥ 9, 19,274 + 1,004(n − 9) words) and the f₁ slice S(n) (Corollary 1.7: exact for every n ≥ 9), both with
completeness proofs: f₀ through ν and Round 30's Theorem T (Round 46 Proposition 4.1, Round 47 §1); f₁ by the clean-cut
method (Round 49 Lemma 1.1 and Theorem 1.4 at each fixed n, Theorem 1.6 here for the step n − 1 → n at every n). No
separate enumeration is needed for the torus balls: each ball is a subset of one of these two slices. The f₀ slice is part of the seeds of Cl^K(n, 0) since Round 46. S(n) was seeded for n = 9–12 in
Round 49 (no change); this round seeds S(13)–S(20) (S(13), S(14) of Round 49, S(15) enumerated, S(16)–S(20) by insertion)
with `round49_en_f1seed.sh` into the stored Cl^K(n, 0) (engine of Round 48, 256-bit, 41–74 s per run):

| n | slice words added (lengths) | nodes stored / seeded | classes | end states in D / outside | triples (outside D) | FAMESC / FAMOPEN | re-entry nodes |
|---|---|---|---|---|---|---|---|
| 13 | 2,986 (45: 332, 47: 2,654) | 7,090 / 7,090 | 3,002 / 3,001 | 3,556 / 0 both | 3,007 / 3,003 (0) | 0 / 0 | 166 → 0 |
| 14 | 3,206 (47: 352, 49: 2,854) | 7,376 / 7,376 | 3,142 / 3,141 | 3,738 / 0 both | 3,147 / 3,143 (0) | 0 / 0 | 176 → 0 |
| 15 | 3,426 (49: 372, 51: 3,054) | 7,662 / 7,662 | 3,282 / 3,281 | 3,920 / 0 both | 3,287 / 3,283 (0) | 0 / 0 | 186 → 0 |
| 16 | 3,646 (51: 392, 53: 3,254) | 7,948 / 7,948 | 3,422 / 3,421 | 4,102 / 0 both | 3,427 / 3,423 (0) | 0 / 0 | 196 → 0 |
| 17 | 3,866 (53: 412, 55: 3,454) | 8,234 / 8,234 | 3,562 / 3,561 | 4,284 / 0 both | 3,567 / 3,563 (0) | 0 / 0 | 206 → 0 |
| 18 | 4,086 (55: 432, 57: 3,654) | 8,520 / 8,520 | 3,702 / 3,701 | 4,466 / 0 both | 3,707 / 3,703 (0) | 0 / 0 | 216 → 0 |
| 19 | 4,306 (57: 452, 59: 3,854) | 8,806 / 8,806 | 3,842 / 3,841 | 4,648 / 0 both | 3,847 / 3,843 (0) | 0 / 0 | 226 → 0 |
| 20 | 4,526 (59: 472, 61: 4,054) | 9,092 / 9,092 | 3,982 / 3,981 | 4,830 / 0 both | 3,987 / 3,983 (0) | 0 / 0 | 236 → 0 |

(`results/round50_en_seed.txt`.) Exactly the pattern of Round 49 at n = 9–12: the 126 + 10(n − 9) torus re-entry nodes of
the stored run (bookkeeping class W = xxxxxyy, the T(2,5) torus word, hence one class and four triples less) are replaced
by the same number of start nodes whose W has length 2n + 19; the node sets agree otherwise (6,924, 7,200, 7,476, 7,752,
8,028, 8,304, 8,580, 8,856 common nodes for n = 13–20).
The seeded runs' end states again land in f₀ / f₁ with one D-coset each (`results/round50_en_torusfam.txt`, part 1).
Computed.

No closure changes, no end state, coincidence or family-test element outside D: **no elimination**.

## 3. Theorem U⁺: what is proved and what remains

Round 48 §3.4 lists three inputs for a symbolic Theorem U⁺ (the class sets of Cl^K(n, 0) are given for every n ≥ 9 by the
2,188 skeletons with their base profiles at n = 9 and ascent pairs (e, e′), and every family-test element is in D):

1. *Spawn commutation*: the children of a state with skeleton σ and profile p (frame change, torus test, frozen-family
   BFS up to L) are the states with the child skeletons and profiles p_child(p), affine in p and commuting with
   p ↦ p + e, p + e′.
2. *Family-test commutation*: the family-test elements of a pair of components depend only on the skeleton (constant
   in n) and lie in D.
3. *f₁ input*: the f₁ slice.

Status after this round:

* **Item 3 is proved** for every n ≥ 9 (Corollary 1.7, conditional on computed S(9), A₁₀ and the tables of §1.3), and
  the slice is computable at any n by iterated insertion.
* **The torus part of items 1–2 is identified**: in all stored cap-L runs (n = 9–20, 30) the torus test of every end state
  lands in f₀ or f₁ with one D-coset per family (§2.2), the slices of both families are exact for every n (§2.3), and
  seeding the exact f₁ slice changes no closure for n = 9–20. What is not proved is that no *other* torus family can
  appear at some larger n; with item 1 this would follow, since an end state is a child of a spawned state. (In the
  cap-raised closures Cl(n, 2), Cl(n, 4) two other torus words t ~ α(W_E) do appear, §2.2; their end states lie in α(f₁)
  with frames in D, so a raised-cap version of U⁺ would need the family test up to automorphisms of F(x, y).)
* **The f₁ skeleton ascent** (the "500 split skeletons" of Round 49 §1.7): Corollary 1.7 reduces it to a statement about
  the insertion map alone. Needed: for each of the 3,746 skeletons σ of S(n) and every n ≥ 9, the uncrossed period
  boundaries of a skeleton word with profile p lie inside (or at the ends of) its long runs, so that Ins acts on profiles
  by p ↦ p + e and p ↦ p + e′ and creates no new skeleton. This gives |S(n)| = 4,904 + 500(n − 9) for all n. It is
  computed for n ≤ 20 (§1.6), **not proved**. A symbolic proof (lead 1 of §6) can use the same cost argument as §1.3:
  interactions at a junction reach at most a bounded depth into a long run (each cancelled period costs ≥ 18), so the
  reduction of a skeleton word is *run-local* once its long runs exceed that depth, and membership in S(n) then reduces
  to linear conditions on the run lengths plus a finite check of short runs.
* **Items 1–2 for the non-torus node types** (the frame change and the frozen-family BFS in Fam(W, [s]) for the frozen
  words W of the non-torus skeletons among the 2,188, in particular those with an inserted piece): **open**. The clean-cut method needs
  a hyperbolic image of G_W in a free product with small middle weights; for the torus words W_E and R_n it exists
  (φ and ν), for the other frozen words no such frame is known. This is the main obstacle to Theorem U⁺.

Theorem U⁺ is therefore **not proved**; the computed data (n = 9–20, 30) remain consistent with it.

## 4. Lean

`lean/ACResearch/Round50/EnAlign.lean` (no `sorry`, no `native_decide`; `lake env lean` about 10 s; axioms in
`results/round50_en_lean.txt`): `mplus_ends`, `mminus_ends`, `m_lengths`, `img_phase`, `a4_not_image`, `a4_merge_loss`,
`weight_triangle`, `costx_mono`, `costX_mono`, `costx_big`, `costX_big`, `pair_bound_x`, `pair_bound_X`, `single_bound_x`,
`single_bound_X`, `budget`, `threshold`, `align_x`, `align_X`, `align_x_single`, `align_X_single`. The axioms are
`propext`, `Classical.choice`, `Quot.sound` (or none). The cost tables `costx`, `costX` are transcribed from
`results/round50_en_xfree.txt`; the search itself, Fact A and the reduction arguments are not formalised.

## 5. Files and reproduction

* `experiments/round50_en_xfree.cpp` — the local search of §1.3 (`round50_en_xfree x|X B KCAP RCD MODE`; report runs
  `221 90 10 1` and mode 0); `experiments/round50_en_xfree_plain.cpp` — plain DFS check; `experiments/round50_en_xfree_brute.py`
  — Python brute force; `experiments/round50_en_threshold.py` — Theorem 1.6's thresholds from the tables;
  `experiments/round50_en_run_xfree.sh BUILD_DIR OUT` — runs all of these (about 15 min) and writes
  `results/round50_en_xfree.txt`.
* `experiments/round50_en_mregions.py` — §1.1 (n = 9–40); `experiments/round50_en_segcheck.py n SLICE results/round50_en_xfree.txt`
  — §1.5 check 3 (`results/round50_en_segcheck.txt`).
* `experiments/round50_en_insert.py n0 SLICE n1 OUTDIR` — S(n) by iterated insertion (§1.6; `results/round50_en_f1slice.txt`,
  words in `results/round50_en_f1slice_words.txt.gz`).
* The n = 15 (n = 16) enumeration: `g++ -O2 -o f1slice experiments/round49_en_f1slice.cpp; ./f1slice 15 52 OUT 14 100`
  (`./f1slice 16 54 OUT 14 100`, `./f1slice 17 56 OUT 14 100`, compared with the inserted S(16), S(17) as sets), then
  `python3 experiments/round49_en_f1checks.py align 15 OUT S14` and `… ascent 15 S14 OUT` (S14 from
  `results/round49_en_f1slice_words.txt.gz`).
* `experiments/round50_en_whred.py WORD…` — §2.2, Nielsen reduction of torus words;
  `experiments/round50_en_torusfam_other.py SIG n [control]` and its second check
  `experiments/round50_en_torusfam_other_check.py SIG n` — §2.2, transport of the extra torus end states to f₁ (parts 8–9);
  `experiments/round50_en_torusfam.py SIG n`, `experiments/round50_en_torusfam_check.py SLICE9 SEEDS9`,
  `experiments/round50_en_torusfam_check2.py SIG n F0SLICE` — §2 (`results/round50_en_torusfam.txt`; SIG = the
  `sig_en{n}_und*.txt` files of the Round 48 reruns and of the Round 49/50 seeded runs, F0SLICE = Round 47's f₀ slice
  `all_n{n}_C{L}.txt` from `round47_en_f0slice.cpp`).
* Seeding (§2.3): `SC=<scratch> BIN=<256-bit open40 of Round 48> bash experiments/round49_en_f1seed.sh n SLICE BASE STORED`
  with BASE = the Cl^K(n, 0) seed file (Round 47 `sl13`, `fixK/fix14`, `sl15`, `sl16`, `fixK/fix17`, `sl18`, `sl19`,
  Round 48 `n20/sl20`) and STORED = its Round 48 rerun (`g13_sl`, `r51`, `r56`, `r60`, `w17_sl`–`w20_sl`)
  (`results/round50_en_seed.txt`).
* `lean/ACResearch/Round50/EnAlign.lean`, `results/round50_en_lean.txt`.

## 6. Leads for Round 51

1. **Symbolic skeleton ascent of S(n) (the 500 split skeletons) and the affine count.** With Corollary 1.7 only the
   insertion map is left: prove run-locality (§3) with the cost bounds of §1.3 — a junction can cancel at most
   ⌊221/18⌋ = 12 periods of a long run — then decide membership of a skeleton word by linear conditions on its long runs
   plus a finite enumeration of short-run cases. This would prove |S(n)| = 4,904 + 500(n − 9) and the two-sided ascent
   for every n (computed to n = 20), and is the model for the closure skeletons.
2. **Exact family tests for the non-torus frozen words** (the main obstacle to U⁺, §3). For f₀ and f₁ the test is exact
   because G_W is a central extension of a free product (φ, ν). For the frozen words of the split closure skeletons, look
   for epimorphisms G_W → ℤ/p ∗ ℤ/q or to triangle groups: with central kernel the clean-cut argument (Round 49
   Lemma 1.1) and the local search of §1.3 transfer verbatim; otherwise they still give exact *lower* bounds on the
   frozen-family slices that can be compared with the engine's BFS.
3. **An automorphism-invariant end-state test.** §2.2 shows that the only torus end states outside f₀ ∪ f₁ (cap-raised
   closures, n = 5) are α-images of f₁ with frames in D. Make this the general test: decide for any end-state relator t
   whether t ∈ Aut(F)·{W_E, R_n} (Whitehead's algorithm instead of the greedy Nielsen reduction used here), then transport
   the partner and the frame as in §2.2. This is what a raised-cap U⁺ needs. More generally, reuse Fact A plus the exact
   segment search wherever a slice is generated by inserting literal periods.
