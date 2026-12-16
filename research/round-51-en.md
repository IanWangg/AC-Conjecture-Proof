# Round 51 — track en (E(n) family): run-locality, the pumping ascent of S(n) for every n, frames for the frozen words, an Aut(F₂)-invariant end-state test

**No disproof is claimed.** E(n) = (R_n, W_E), R_n = xⁿyX^{n−1}y, W_E = xyXYYYXYYYXyxyyy, cap L = C = 2n + 22. Nothing in
this round is a disproof or an elimination: no frame, coincidence or family-test element outside D was found.

Notation as in Rounds 48–50: Q = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, frame φ: x ↦ a³ba²ba³b, y ↦ ba² (X ↦ ba²ba³ba², Y ↦ a³b),
syllable weights |a^k| = min(k, 5 − k), |b| = 1 (letter weights 9, 9, 3, 3); the cyclic key
T(n) = P₊^{n−2} J₁ P₋^{n−3} J₂ (P₊ = φ(x), P₋ = φ(X), J₁ = a³ba⁴ba³ba², J₂ = ba²ba³ba⁴ba³b) of weight K = 18n − 23;
S(n) = the exact f₁ slice = {V cyclically reduced, |V| ≤ C, φ(V) ~ T(n), p − q = −1} (Round 48 Lemma 4.3, Round 50 §2.1).
Budget identity: 9C − K = 221 = Λ + 6f + 9(C − |V|), Λ = w(V) − K the cyclic loss, f the number of y^{±1}-letters; f ≥ 2
(a word with f ≤ 1 has only one kind of stretch), so Λ ≤ 209.

## Summary

| # | Result | Status | § |
|---|---|---|---|
| 1 | **Junction losses** (Lemma 1.1): φ(x)^k is reduced; x·X cancels completely (cost exactly 18); the junctions xy, yx, XY, YX lose 6, xY, Yx, Xy, yX lose 0; an image a-syllable merging with any a-syllable loses ≥ 1, two image a-syllables ≥ 3 (but a·a = a² is free) | **Lean** (`EnRun.loss_xy`, …, `xX_cancels`, `image_merge_loss`, `merge_loss`, `free_merge`) | §1.1 |
| 2 | **Run-locality** (Lemma 1.2, Corollary 1.3): in a maximal run s^ℓ (s = x^{±1}) the non-literal letters are a prefix (q_L letters fully consumed at push time, each costing exactly 18, then ≤ 1 partial) and a suffix (q_R letters fully popped later, ≥ 18 each, then ≤ 1 partial); Σ_runs 18(q_L + q_R) ≤ Λ ≤ 209, so q_L + q_R ≤ 11: **a junction reaches at most 12 periods into a run**, and a run of length ≥ 15 keeps ≥ 2 literal letters | **proved**; arithmetic **Lean** (`run_locality`, `reach_le_12`, `two_literal`); computed check: max(non-literal left + right) = 5 on all runs of all clean rotations of S(10), S(14), S(20) | §1.2 |
| 3 | **Round 50's slot formulation of the ascent is false as stated** (Proposition 1.4): uncrossed period boundaries also occur next to x-runs of length 1, 2 and next to no literal letter (20,369 + 2,000(n − 10) of them), and 1,152 words of S(n) have rotation-dependent slot sets (n = 10, 14, 20) | computed (`round51_en_slots.py`) | §1.3 |
| 4 | **Bridge bound** (Lemma 1.5): a segment B between two literal stretch letters s with N(B) = P^j and no literal s inside costs ≥ 144, 126, 126, 162, 198 for j = 0, …, 4 and > 215 for j ≥ 5 (both s = x, X); so a word of S(n) has at most one bridge (2·126 > 221) | computed (exhaustive branch and bound `round51_en_bridge.cpp`, budgets 190 and 215; entries j ≤ 3 and "≥ 162 for j ≥ 3" confirmed by an independent Python search `round51_en_bridgecheck.py`, budget 161) + **Lean** `one_bridge` | §1.4 |
| 5 | **c-literal letters and the pumping lemma** (Lemmas 1.9, 1.10, 1.15): the rotation of V ending with a c-literal letter has a clean linear reduction whose literal flags are the c-literal flags; inserting x next to a c-literal x and X next to a c-literal X maps S(n) into S(n + 1), keeps every literal flag and makes the new letters c-literal; deleting such letters (good deletion) maps S(n + 1) into S(n) | **proved**; computed checks (`round51_en_period.py`, `round51_en_clit.py`) | §1.5–1.6 |
| 6 | **Theorem 1.11 (lower bound for every n):** Pump^k(S(9)) ⊆ S(9 + k) and \|Pump^k(S(9))\| = 4,904 + 500k | **proved**, given the computed configuration data of S(9) (3,092 configurations; the 500 split ones are single chains); count in **Lean** (`chain_card`, `count_formula`) | §1.6 |
| 7 | **Theorem 1.13 (E⁺(n) for n ≥ 12):** every V ∈ S(n) has an x-run with two c-literal x and an X-run with two c-literal X | **proved** from Round 50's computed tables c₊, c₋ and the computed bridge table (item 4), via Lemma 1.14 (periodic regime of φ(V^N): from copy 2 on every copy performs the same operations and loses exactly Λ; proved, computed check on all 91,848 words of S(9)–S(20)) and Lemma 1.16 (cost accounting in the periodic regime, proved); arithmetic **Lean** (`eplus_x`, `eplus_X`); for n ≥ 15 only the doubly checked bridge bounds are needed (`eplus_x_weak`, `eplus_X_weak`); E⁺(n) computed for 9 ≤ n ≤ 20 | §1.5, §1.7 |
| 8 | **Theorem 1.12 (two-sided ascent and count for every n):** S(n + 1) = Pump(S(n)) for every n ≥ 9, so S(n) = Pump^{n−9}(S(9)), its configurations are the 3,092 of S(9), each of the 500 split configurations gains one profile per step, and **\|S(n)\| = 4,904 + 500(n − 9) for every n ≥ 9** | **proved** from items 5–7, conditional only on computed inputs (S(9) and its configurations, E⁺ at n = 10, 11, Round 50's tables c₊, c₋, the bridge table); computed directly for n ≤ 20: Pump(S(n)) = S(n + 1) for 9 ≤ n ≤ 19 | §1.6–1.7 |
| 9 | **No central-kernel frame for the non-torus frozen words** (Proposition 2.1): if the Alexander polynomial Δ_s is not a product of cyclotomic polynomials, G_s has no central element z ≠ 1 with φ(z) ≠ 0, so no epimorphism onto ℤ/p ∗ ℤ/q, a triangle group or any group with a central kernel injecting into G_s^{ab} (Round 50 §2.1's frame type) exists; under Lemma F, Z(G_s) = 1 | **proved** | §2.1 |
| 10 | The 242 frozen words of the 62 stored cap-L closures: 20 torus (Aut-equivalent to x²y⁵ or x²y^{2n−1}), 222 non-torus; 221 of these have non-cyclotomic Δ (so item 9 applies), 105 satisfy Lemma F (G_s = F_r ⋊ ℤ, rank = deg Δ in all 105; 104 with Z(G_s) = 1); partner sets of the 105 are ψ-twisted conjugacy classes | computed (`round51_en_frozen.py`, exact integer Fox calculus) + Proposition 2.1 + Round 47 Lemma F | §2.2 |
| 11 | **Aut(F₂)-invariant end-state test** (Whitehead's algorithm, certified by explicit automorphisms): in all 91 stored closure signatures (n = 5–20, 30; caps L, L + 2, L + 4, f2 variants) all **787,879** end states (W, t) have t ∈ Aut(F₂)·{W_E, R_n}; all 1,575,758 (end state, α) pairs have the transported partner α^{−1}(W) in f₁ resp. f₀ and the transported frame in D. W_E itself is Aut-equivalent to R₃ (orbit key x⁵y²) | computed; every positive answer certified by α with α∘α^{−1} = id and α(S) ~ t^{±1} checked; agrees with Round 50's per-run counts | §3 |
| 12 | Raised-cap Theorem U⁺ (stated in §3.3) and Theorem U⁺ | **open**; the f₁ input is now symbolic by Theorem 1.12 (given its computed inputs), the torus end states are classified Aut-invariantly; the non-torus node types remain the obstacle (item 9 rules out central-kernel frames for them) | §3.3 |

## 1. Question 1: run-locality and the ascent of S(n)

### 1.1 Junction losses (Lean)

All reductions are left-to-right stack reductions of syllable sequences (b·b cancels; a^h a^s merges into a^{h+s},
popped if h + s ≡ 0 mod 5). Lemma 1.1 collects the local facts used below (`lean/ACResearch/Round51/EnRun.lean`):
φ(x)³ has weight 27 (`run_xx`, `run_XX`: powers of a stretch letter are reduced); `red(φ(x)φ(X)) = []`
(`xX_cancels`): a letter is consumed completely only by its inverse image, at cost exactly 9 + 9 = 18; the eight mixed
junctions lose 6 (xy, yx, XY, YX) or 0 (xY, Yx, Xy, yX) (`loss_xy`, …, `free_yX`); an image a-syllable (a², a³)
merging with any a-syllable loses ≥ 1 (`image_merge_loss`), two image a-syllables ≥ 3 (`merge_loss`), a group of m ≥ 2
image a-syllables merged into one syllable loses ≥ 2 (`group_merge_loss`), while two *merged* syllables can merge for
free (a·a = a², `free_merge`). (The last point corrects a shortcut: "every merge costs ≥ 1" is false; costs must be
charged per group, as in Round 50 Lemma 1.4.)

### 1.2 Run-locality (proved)

**Lemma 1.2.** Let U be a freely reduced word and s^ℓ (s ∈ {x, X}) a maximal run of U. In the left-to-right reduction
of φ(U) call a letter *literal* if none of its syllables is ever cancelled or merged. Then the non-literal letters of
the run are the first q_L letters (each consumed completely when pushed, each costing exactly 18), at most one more
letter partially consumed when pushed (cost ≥ 1), the last q_R letters (each removed completely later, cost ≥ 18) and at
most one more letter partially touched later (cost ≥ 1); all letters in between are literal. The costs of different runs
and ends involve disjoint sets of syllables.

*Proof.* Push s₁, s₂, … in order. A letter is consumed completely at push time only if each of its six syllables cancels
exactly against the top entry; for s = x the six top entries must read b a² b a³ b a² (bottom to top) = φ(X), so the
loss is exactly 2·9 = 18 (`xX_cancels`). The first letter that is not consumed completely either interacts with its first
syllables (cancellations remove ≥ 2, a merge of its image syllable ≥ 1 — `image_merge_loss`) and then pushes the rest
of its image, or pushes cleanly; in both cases the top is now the last syllable of φ(s), and since φ(s)φ(s) is reduced
every later letter of the run pushes cleanly. Later letters of U touch the stack only from the top, so the letters of
the run touched later form a suffix: the completely removed ones and at most one partially touched letter. An entry of
weight w removed by later syllables u₁, …, u_r (merges, then a final cancellation, or merges summing to 0) loses
w + Σ|u_i| ≥ 2w (triangle inequality: the u_i multiply to the inverse of the entry), and every later syllable takes part
in the history of exactly one entry; so a completely removed letter costs ≥ 2·9 = 18 and the charges of different letters
are disjoint. ∎

**Corollary 1.3.** For V ∈ S(n), applied in the periodic regime of φ(V^N) (Lemma 1.14), where the events of one copy
lose exactly Λ ≤ 221 − 6f ≤ 209: Σ_runs (q_L + q_R) ≤ 11 (Lean `run_locality`); a junction consumes at most 11 periods
completely plus one partially, i.e. **reaches at most 12 periods into a long run** (`reach_le_12`); a run of length
≥ 15 has ≥ 2 literal letters (`two_literal`).

*Computed check* (`round51_en_slots.py`, linear reductions of all clean rotations, results file `round51_en_slots.txt`):
on 215,760 (n = 10) and 417,396 (n = 14) runs not cut by the rotation, and likewise at n = 20, the literal letters of a
run always form one block, no run of length ≥ 15 lacks a literal letter, and the largest number of non-literal letters
(left + right) is **5** (distribution at n = 10: (1,1) 114,989, (0,1) 63,606, (1,0) 29,896, …, (4,1) 90). The actual
reach is far below the a-priori 12.

### 1.3 The slot formulation of Round 50 §3 is false as stated (Proposition 1.4, computed)

Round 50 §3 reduced the ascent to: *the uncrossed period boundaries of a skeleton word lie inside (or at the ends of) its
long runs, so that Ins acts on profiles by p ↦ p + e, p + e′ and creates no new skeleton.* `round51_en_slots.py`
(independent re-implementation of clean rotations and uncrossed boundaries, conventions of `round50_en_insert.py`)
tests the refined hypothesis H′(n): (a) every uncrossed P₊ (P₋) period boundary of every clean rotation is adjacent to an
x-run (X-run) of length ≥ 3; (b) all clean rotations of a word have the same slot sets; (c) slot sets depend only on
the skeleton. Results for n = 10, 14, 20 (119,225 / 223,609 / 440,185 clean rotations):

* (a) fails: slot runs of length 1 (13,009 / 18,305 / 26,249) and 2 (34,344 / 47,576 / 67,424), and
  **20,369 / 28,369 / 40,369 uncrossed period boundaries adjacent to no literal stretch letter** (e.g. in
  xxxxxxxYYYXYYYXyxyyyxyxxyXXXXXXXXXy the split piece x² carries slots);
* (b) fails for exactly **1,152 words at each n** (e.g. xxxxxxxxYYYXYYYXyxyyyxyxyXXXXXXXXXy);
* for the 4,252 (n = 10) words with consistent slot sets, (c) holds and the 500 two-direction skeletons are single
  chains, but slot insertion alone misses 1,152 words of S(n + 1).

So insertion at uncrossed boundaries is not run-local in the naive sense, although the count 4,904 + 500(n − 9) is
right. The proof below replaces slots by c-literal letters, which are rotation-independent.

### 1.4 Bridges (Lemma 1.5, computed)

A *bridge* for the stretch letter s is a non-empty freely reduced word B such that in s B s both copies of s are literal:
the reduction of φ(B), started on a stack whose top is the last syllable of φ(s), never touches that base and ends with
normal form exactly P^j (j ≥ 0), and no letter s of B is literal. Its cost is loss + 6·#y-letters = 9(e + f) − 9j.

**Lemma 1.5.** The minimal bridge costs are (both s = x and s = X): j = 0: 144 (B = W_E^{±1} up to the letter s), j = 1:
126 (YxyyyxyyyxYXYYY), j = 2: 126 (xyxyyyxyXYYYXYYY), j = 3: 162, j = 4: 198, j ≥ 5: > 215. Hence every word of S(n)
contains at most one bridge (2·126 > 221, Lean `one_bridge`).

*Computation* (`experiments/round51_en_bridge.cpp`, exact branch and bound with the junk bound and the intact-letter
bound of Round 50 §1.3; ≤ 63 letters, which the budget implies): budget 190: 43.6M / 46.8M nodes, 33 s / 18 s; budget
215: 427.6M / 457.6M nodes, 248 s / 180 s (x / X). Same minima at both budgets; witnesses in
`results/round51_en_bridge.txt`. Second check: budgets 130 and 160 (same file) give the same minima for every j
reachable within the budget. Independent second check (`round51_en_bridgecheck.py`, a fresh Python depth-first search with
only the junk and intact-letter bounds — no dominance, no return-cost tables; exhaustive, its length cap 63 is never
reached): at budget 161 it finds the same minima 144, 126, 126 for j = 0, 1, 2 with the same witnesses and no bridge
with j ≥ 3 (s = x: 3,138,675 nodes, 69 s; s = X: 3,482,605 nodes, 77 s). The entries 198 (j = 4) and "> 215 for j ≥ 5"
rest on the C++ search alone (see the remark after Theorem 1.13).

### 1.5 c-literal letters (definition, Lemmas 1.14, 1.15, 1.8)

**Definition 1.7.** An occurrence of a letter in the cyclic word V is *c-literal* if, in the third of five copies, it is
literal in the left-to-right reduction of φ(V⁵).

**Lemma 1.14 (periodic regime; proved).** Let n ≥ 8, V ∈ S(n), N ≥ 3, and let w_k be the stack after the first k copies
in the left-to-right reduction of φ(V^N). For every k ≥ 1:
(a) the run of copy k + 1 on w_k (its operations — push, merge, cancellation — with their heights relative to |w_k|) is
the run of copy 2 on w₁; copy k + 1 adds |τ| syllables of weight K (τ the cyclically reduced conjugate of φ(V), a rotation
of T(n)) and loses exactly Λ = 9|V| − 6f − K ≤ 221 − 6f;
(b) copy k + 2 never touches an entry left by a copy ≤ k;
(c) the literal flags of the copies 2, …, N − 1 coincide; in particular they are the c-literal flags.

*Proof.* Let g = φ(V) = g₁⋯g_m (normal form), r maximal with g_{m+1−i} = g_i^{−1} for all i ≤ r < m/2, c = g₁⋯g_r and
g′ = g_{r+1}⋯g_{m−r}. As g ~ T(n) has infinite order, |g′| ≥ 2, and either (i) the end syllables of g′ lie in different
factors, N(g^k) = c g′^k c^{−1} as written and τ = g′; or (ii) they are a-syllables s₁, s_m with s_m s₁ ≠ 1 (b·b = 1 is
excluded by the maximality of r), g′ = s₁ u s_m, N(g^k) = c s₁ (u (s_m s₁))^{k−1} u s_m c^{−1} as written and
τ = u (s_m s₁). In both cases |w_{k+1}| − |w_k| = |τ| and w(w_{k+1}) − w(w_k) = K for k ≥ 1. A push loses nothing and a
merge or cancellation loses the drop in weight, so the loss of a copy is its input weight 9|V| − 6f minus its weight
gain: Λ for every copy k + 1 ≥ 2, and Λ ≤ 9C − 6f − K = 221 − 6f. All w_k (k ≥ 1) end with the same word Z (Z = g′c^{−1},
resp. u s_m c^{−1}) of weight ≥ K − 1.
Let E be the depth (from the top of w₁) of the deepest entry of w₁ that is ever on top during copy 2. The E − 1 entries
above it are removed by copy 2, which costs at least twice their weight (the charging argument of Lemma 1.2: an entry of
weight w removed by syllables u₁, …, u_t loses w + Σ|u_i| ≥ 2w, and each syllable belongs to the history of one entry), so
the top E entries of w₁ weigh ≤ Λ/2 + 2 ≤ 112.5 < K − 1 (n ≥ 8). Hence they lie in Z and are also the top E entries of
every w_k. The operation applied to a syllable depends only on the current top entry, which is either an entry written
during the copy or the old entry just below the ones touched so far; by induction over the syllables the runs of copy
k + 1 on w_k and of copy 2 on w₁ coincide. This is (a). (b) Let D be the number of old entries touched (popped or merged)
by a copy ≥ 2, the same for all these copies by (a). After copy k + 1 the entries left by copies ≤ k occupy positions
≤ |w_k| − D, while copy k + 2 touches only positions > |w_{k+1}| − D = |w_k| − D + |τ|. (c) By (b) a letter of copy k is
touched, if at all, by copy k or copy k + 1, whose runs and relative positions do not depend on k for 2 ≤ k ≤ N − 1; the
c-literal flags are those of copy 3 of V⁵. ∎

*Computed check* (`round51_en_period.py`, all 91,848 words of S(9)–S(20), N = 11): the runs of copies 2–11 are identical,
every copy ≥ 2 adds weight exactly K, the deepest old entry ever on top lies at depth ≤ 21 (the entries down to it weigh
≤ 32, against the bound Λ/2 + 2), and the flags of copies 2–10 are the c-literal flags; 0 exceptions. (A first version of
the check compared copies 3–9 of V¹¹ with copy 3 of V⁵ and the per-copy weight increments on copies 3–9; also 0 exceptions.)

**Lemma 1.15 (clean rotations; proved).** (a) Let U be cyclically reduced, let the last letter of U be literal in the
linear reduction of φ(U), and suppose that this reduction, started on a base entry equal to the last syllable e of
N(φ(U)), never touches the base. Then the reduction of φ(U^N) is the concatenation of N copies of the linear reduction,
the literal flags of every copy (in particular the c-literal flags of U) are the linear flags of U, and N(φ(U)) is
cyclically reduced. (b) For V ∈ S(n), n ≥ 8, the rotation V′ of V that ends with a c-literal letter satisfies (a); so
its linear reduction is clean, N(φ(V′)) is a rotation of T(n), and its linear flags are the (rotated) c-literal flags.

*Proof.* A run that never touches its base entry e performs exactly the operations it performs on an empty stack: when it
is down to e, the next syllable is pushed (one of e's factor would merge with or cancel e). (a) Induction over the copies:
copy k + 1 starts on the literal last letter of copy k, whose top syllable is e, and acts as the linear reduction; so it
never touches copy k, and nothing of a copy is touched by later copies. The first syllable of N(φ(U)) is pushed on e
without interaction, so the two end syllables of N(φ(U)) lie in different factors. (b) In the periodic run of
Lemma 1.14 a middle copy of the c-literal letter is pushed cleanly and never touched, so the letters after it never touch
its top entry; hence the next V′ (which ends with the next middle copy of that letter, again never touched) performs the
linear reduction of φ(V′) on that base without touching it. ∎
*Computed check* (`round51_en_period.py`, every c-literal letter of every word of S(9)–S(20), 2,340,362 rotations): N(φ(V′)) is cyclically
reduced of weight K and the linear flags of V′ are the rotated c-literal flags; 0 exceptions.

**Lemma 1.8 (interpretation; not used in the proofs).** In the tree picture, an occurrence is c-literal iff its image lies on the axis of φ(V) and the boundary
edge after it is never crossed again by the later bi-infinite path (the *forward* notion). It is **not** the two-sided
notion "both boundary edges crossed exactly once": in x y x the second x is literal from the left only, and the
left-to-right and right-to-left flags differ on 3,480 of the 4,904 words of S(9) (`round51_en_bidir.py`). The forward
notion is exactly what pumping needs.

**Lemma 1.6 (alignment).** The images of x and X occur in the cyclic key T(n) only at the period-aligned positions of
P₊^{n−2} and P₋^{n−3} (proved: Round 50 Lean `img_phase`, `mplus_ends`, `mminus_ends`; computed n = 5–200,
`round51_en_bidir.py --align 5 200`). So a c-literal x is a full aligned period of the P₊ stretch.

### 1.6 Pumping, configurations and the lower bound

**Lemma 1.9 (pumping; proved).** Let V ∈ S(n), let x_j be a c-literal x and X_k a c-literal X of V, and let V⁺ be V with
one x inserted next to x_j and one X next to X_k. Then (a) V⁺ ∈ S(n + 1); (b) every letter of V has the same c-literal
flag in V⁺; (c) the two new letters are c-literal.

*Proof.* By Lemma 1.15 take the rotation V′ of V ending with x_j: its linear reduction is clean and its flags are the
c-literal flags, so x_j and X_k are literal in it. Reduce φ(V′) and φ(V′⁺) side by side (V′⁺ = V′ with the two letters
inserted, a rotation of V⁺). Up to the first inserted letter the operations coincide. When the new X arrives, the top is
the last syllable a² of the literal X_k, so φ(X) = ba²ba³ba² is pushed cleanly and leaves a² on top again (likewise the
new x after x_j: top b, φ(x) begins with a³). In the reduction of φ(V′) the syllables after X_k never touch X_k's
entries, so they only see the content above them; in V′⁺ they see the same top syllable and perform the same
operations above the new X, which is never touched. So all old operations coincide, every old letter keeps its linear
flag, the new letters are literal, and N(φ(V′⁺)) is N(φ(V′)) with φ(X) inserted after the image of X_k and φ(x) after
that of x_j. The run of φ(V′⁺) on a base b never touches it (before the first insertion it is the run of φ(V′); after
it, the untouched new entries separate it from the base), so Lemma 1.15(a) applies to V′⁺: its c-literal flags are these
linear flags, which gives (b) and (c). By Lemma 1.6 the images of x_j and X_k are aligned periods of P₊^{n−2}, P₋^{n−3},
so the cyclic key becomes P₊^{n−1} J₁ P₋^{n−2} J₂ = T(n + 1). Inserting a letter into a run keeps V⁺ cyclically reduced,
|V⁺| = |V| + 2 ≤ C(n + 1), and the exponent sums do not change, so V⁺ ∈ S(n + 1). ∎

**Lemma 1.10 (depumping, configurations; proved).** Let V ∈ S(n + 1) and let x_j, X_k be c-literal letters whose
deletion is good (the result V⁻ is cyclically reduced of length |V| − 2; automatic inside runs of length ≥ 2). Then
V⁻ ∈ S(n) and every remaining letter keeps its flag. Consequently, if x_j and X_k lie in runs containing a second
c-literal letter, V ∈ Pump(V⁻). Pumping and such depumping preserve the *configuration* (V with the lengths of its
*token runs* — the maximal x- and X-runs containing a c-literal letter — erased) and move the *profile* (the vector of
token-run lengths) by ±(e_i + e_j).

*Proof.* Lemma 1.9 backwards, in the rotation V′ ending with x_j (Lemma 1.15(b)): x_j and X_k were pushed cleanly on a b
resp. an a-syllable and never touched, so without them all other operations are the same; N(φ(V′⁻)) is N(φ(V′)) without the two
images (aligned periods, Lemma 1.6), ending with the b below x_j; the run of φ(V′⁻) on that base never touches it (before
X_k it is the run of φ(V′); afterwards the untouched entries below X_k separate it from the base — they are non-empty,
since φ(X) begins with b and could not be pushed on the base b). So Lemma 1.15(a) applies to V′⁻: its flags are
inherited, its cyclic key is T(n), and |V⁻| ≤ 2n + 22. ∎

**Configurations of S(n) (computed, `round51_en_clit.py`, `results/round51_en_clit.txt`).** For every n = 9, …, 20:
E(n) holds (every word has a c-literal x and a c-literal X with good deletion); there are exactly **3,092
configurations**, the same set at every n: 2,592 with one x-token run and one X-token run (one word each), 250 with one
x-token and two X-token runs, 250 with two x-token runs and one X-token run; for each of the 500 split configurations the
profile set is a single chain {p + s(e_{j1} − e_{j2}) : 0 ≤ s ≤ c} along the difference of its two token runs. Words per
kind at level n: 2,592; 1,031 + 250(n − 9); 1,281 + 250(n − 9). No configuration is symmetric.

**Theorem 1.11 (lower bound for every n; proved given the S(9) data).** For every k ≥ 0, Pump^k(S(9)) ⊆ S(9 + k) and
|Pump^k(S(9))| = 4,904 + 500k. Hence |S(n)| ≥ 4,904 + 500(n − 9) for every n ≥ 9.

*Proof.* Lemma 1.9 gives the inclusion and shows that Pump acts on (configuration, profile) by p ↦ p + e_i + e_j (i an
x-token, j an X-token run); distinct pairs are distinct words. A configuration with one token run per stretch keeps
|P| profiles; for a split configuration with chain P₉ of c + 1 profiles, P₉ + {k e_i + a e_{j1} + (k − a) e_{j2}} is a
chain of c + 1 + k profiles (Lean `chain_sumset`, `chain_card`). Summing: 4,904 + 500k (`count_formula`). ∎

**Computed two-sided ascent.** **Pump(S(n)) = S(n + 1) exactly for n = 9, …, 19** (both inclusions; S(10)–S(15) are the
direct enumerations of Round 49, S(16)–S(20) Round 50's Ins(S(n − 1))), and the configuration sets at n and n + 1
coincide. This is an independent recomputation: Pump uses c-literal letters, the stored slices were produced by the
clean-cut enumerator and by insertion at uncrossed boundaries.

### 1.7 E⁺ and the ascent for every n

**E⁺(n):** every V ∈ S(n) has an x-run containing two c-literal x and an X-run containing two c-literal X.
Computed for n = 9, …, 20 (`round51_en_bidir.py`; every word, 0 exceptions).

**Lemma 1.16 (cost accounting in the periodic regime; proved).** Let n ≥ 9, V ∈ S(n), N ≥ 8, and let R = M₊ a⁴ M₋ a⁴ be
a period of the final normal form of φ(V^N) written by the copies 4, …, N − 3 (Lemma 1.14), beginning with a full stretch
region M₊ (Round 50 §1.1). Cut M₊ at the images of the c-literal x lying in it (aligned periods, Lemma 1.6) into two *end
pieces* and the *inner factors*. Then:
(a) the inner factor between two consecutive c-literal x is N(φ(B)), B the word of letters strictly between them, and the
global run reduces φ(B) as on an empty stack; B is a bridge (Lemma 1.5) unless the two letters lie in one x-run;
(b) every end piece P has a segment Σ_P (Fact A) without an intact x, so cost(Σ_P) ≥ c̄₊(|P|) (Round 50 §1.3);
(c) Σ_P cost(Σ_P) + Σ_B cost(B) ≤ 215.
The same holds for X, M₋ and c̄₋ (with R = M₋ a⁴ M₊ a⁴).

*Proof.* (a) Both letters are pushed cleanly and never touched; the syllables of φ(B) act above the top entry b of the
first one and never touch it, hence as on an empty stack (proof of Lemma 1.15), and the second letter is pushed on
N(φ(B)) and protects it, so the inner factor is N(φ(B)), a factor of P₊^∞ between aligned periods: P₊^j. A letter x of B
literal in this reduction would be pushed and never touched in the global run, i.e. c-literal (Lemma 1.14(c)), and would
lie between the two; so B has no literal x, and unless the two letters share a run, B is non-empty and not a power of x.
(b) Fact A (Round 50 §1.2; its proof is verbatim for any stack reduction): Σ_P reduces on an empty stack to P with the
global operations, so an intact x of Σ_P would be a c-literal x with image in P. Hence Σ_P is one of the segments
enumerated by Round 50's search (mode 1 excuses a superset of letters). (c) Segments of consecutive factors are disjoint
and in order (Fact A); so are Σ_R and the segment of the next period, which is Σ_R shifted by one copy (Lemma 1.14(a)).
Hence Σ_R lies in a window I of one copy's syllables, whose operations lose exactly Λ (the loss sequence is periodic on
the copies ≥ 2), and all losses are ≥ 0. The two a⁴ are not image syllables, so their segments lose ≥ 3 each (Round 50
Lemma 1.4, Lean `EnAlign.a4_merge_loss`). So Σ Λ(Σ_P) + Σ Λ(φ(B)) ≤ Λ − 6. The y-letters meeting the Σ_P and the words B
are distinct (consecutive ones are separated by a full c-literal x) and are letters of one copy: a letter meeting the
start of I has its translate meeting I only in I's last syllable, which comes after the segments of the two a⁴. So they
number ≤ f, and the total is ≤ Λ − 6 + 6f ≤ 221 − 6 = 215 (budget identity). ∎

**Theorem 1.13 (E⁺(n) for every n ≥ 12).** *Proved from Round 50's computed tables c₊, c₋ and the computed bridge table
of Lemma 1.5, via Lemmas 1.14 and 1.16; arithmetic in Lean (`eplus_x`, `eplus_X`).*

*Proof.* Suppose no x-run of V contains two c-literal x, and take R as in Lemma 1.16. Every c-literal x of V has exactly one
translate whose image lies in the M₊ of R (Lemma 1.6, Lemma 1.14). Between two consecutive c-literal x of M₊ there is a
bridge (Lemma 1.16(a)), of cost ≥ 126 and with j ≤ 4 (Lemma 1.5); two bridges would cost > 215, so M₊ contains at most two
c-literal x, and by Lemma 1.16(b), (c) the end pieces satisfy Σ_P c̄₊(|P|) + cost(bridge) ≤ 215.
Three cases: no c-literal x — one piece of length 6n − 7 ≥ 65 > 42;
one c-literal x — two end pieces of total length ≥ 6n − 13 ≥ 59 > 54; two c-literal x and a bridge with N(B) = P₊^j —
end pieces of total cost ≤ 215 − cost(bridge) and length ≥ 6n − 19 − 6j, impossible for n ≥ 12 because the tables give
total length ≤ 31, 25, 24 for end-piece budgets 89, 53, 17 (j ≤ 2, j = 3, j = 4). The same with c₋ for X (≤ 43, 55;
32, 26, 25). Lean: `eplus_x`, `eplus_X` (with `px215`, `px89`, `px53`, `px17`, `pX…`, `costx_big`, `costX_big`). ∎

**Remark (doubly checked inputs).** For n ≥ 15 the proof needs only: a bridge with N(B) = P^j costs ≥ 126 for j ≤ 2 and
≥ 162 for 3 ≤ j ≤ 7 (both confirmed by two independent exhaustive searches, Lemma 1.5), and ≥ c̄±(6j) for j ≥ 8 (φ(B)
is one of the segments of Round 50's search, of length 6j ≥ 48, so it costs ≥ 222 by Round 50's table): Lean
`eplus_x_weak`, `eplus_X_weak` (end-piece budgets 89 and 53). As E⁺(n) is computed for n ≤ 20, Theorem 1.12 below rests
only on doubly checked bridge bounds; the entries 198 (j = 4) and "> 215 for j ≥ 5" of Lemma 1.5 are needed only for
the sharper threshold n ≥ 12.

**Theorem 1.12 (two-sided ascent and count for every n).** For every n ≥ 9: S(n + 1) = Pump(S(n)); hence
S(n) = Pump^{n−9}(S(9)), the configurations of S(n) are the 3,092 configurations of S(9), each of the 500 split
configurations gains exactly one profile per step (its chain grows at both ends), and
**|S(n)| = 4,904 + 500(n − 9).**

*Proof.* ⊇ is Lemma 1.9. ⊆: let V ∈ S(n + 1). By E⁺(n + 1) (computed for n + 1 ≤ 20, Theorem 1.13 for n + 1 ≥ 12) V has
a c-literal x in an x-run with a second c-literal x and a c-literal X in an X-run with a second c-literal X; deleting
them is good (runs of length ≥ 2). By Lemma 1.10, V⁻ ∈ S(n), its two runs still contain c-literal letters, and
V ∈ Pump(V⁻). The configuration statement and the count follow from Lemma 1.10 and Theorem 1.11. ∎

**Status.** Theorem 1.12 is a proof for every n, conditional only on computed inputs — S(9) and its configuration
analysis, E⁺ at n = 10, 11, Round 50's tables c₊, c₋ and this round's bridge table; Lemmas 1.14–1.16 are proved
(§1.5, §1.7), not assumed. It does not use Round 50's A_n or the insertion map, so it is an
independent route to the exact slice; agreement with Round 50's Corollary 1.7 is computed for n ≤ 20. What is proved
outright for every n: Lemmas 1.1, 1.2, 1.9, 1.10, 1.14, 1.15, 1.16 and Theorem 1.11 (given S(9)).

## 2. Question 2: family tests for the non-torus frozen words

### 2.1 Central-kernel frames exist only for cyclotomic Alexander polynomials (proved)

For a cyclically reduced relator s with exponent sums (e_x, e_y), gcd = 1, let φ = (e_y, −e_x): G_s → ℤ and let
Δ_s ∈ ℤ[t^{±1}] be the gcd of the two Fox derivatives under φ (the Alexander polynomial of (G_s, φ)).

**Proposition 2.1.** (a) If Δ_s is not (up to units) a product of cyclotomic polynomials, then G_s has no central element
z with φ(z) ≠ 0. (b) If moreover s satisfies Lemma F of Round 47 (G_s = F_r ⋊_ψ ℤ, r ≥ 2), then Z(G_s) = 1. (c) Hence
under (a) there is no epimorphism π: G_s → H with nontrivial central kernel meeting [G_s, G_s] trivially — the frame
type of Round 50 §2.1, whose exactness rests on "the centre maps injectively to the abelianisation" — and under (b)
every epimorphism with central kernel is an isomorphism; as ℤ/p ∗ ℤ/q and triangle groups have finite abelianisation,
no frame onto them with central kernel exists.

*Proof.* (a) Let A = H₁(ker φ), a finitely generated ℤ[t^{±1}]-module (t acts by conjugation by any g with φ(g) = 1).
If z is central with φ(z) = k ≠ 0, write z = g^k h with h ∈ ker φ; conjugation by z is trivial and conjugation by h acts
trivially on A, so (t^k − 1)A = 0. If A is generated by m elements, (t^k − 1)^m lies in the Fitting ideal of A, so
Δ_s (its gcd) divides (t^k − 1)^m and is a product of cyclotomic polynomials (if A were not torsion, the Fitting ideal
would be 0 while containing (t^k − 1)^m). (b) A central z with φ(z) = 0 lies in F_r and commutes with F_r, so z = 1.
(c) A central kernel K meeting [G, G] trivially has φ injective on K, so K = 1 by (a); under (b) K ⊆ Z(G_s) = 1. ∎

(With Pietrowski's classification of one-relator groups with non-trivial centre — external: S. Pietrowski, Math. Z.
136 (1974) 95–106; K. Murasugi, Math. Ann. 155 (1964) 246–251 — the trivial-centre conclusion should extend to all
non-torus-type relators; not used.)

### 2.2 The frozen words of the closures (computed)

`round51_en_frozen.py` on the 62 stored cap-L signatures (n = 5–20, 30; `results/round51_en_frozen.txt`): 242 distinct
frozen words (C-line relators, up to rotation, inversion and signed letter permutation).

* **20 torus words**, identified by Whitehead orbit keys (§3.1): the T(2,5) class (W_E's orbit, = Aut·x²y⁵, three
  representatives, two of them the short words of n = 5) and R_n's class Aut·x²y^{2n−1} for every n present.
* **222 non-torus words** (12 per n for n = 5–8 and 18–20, 30; 14 for n = 9–17), all with gcd(e_x, e_y) = 1.
  **221 have a non-cyclotomic Δ**, so Proposition 2.1(a)/(c) applies: no central-kernel frame of Round 50's type exists
  for them. **105 satisfy Lemma F** (unique top and bottom of the φ-path; rank r = w + 1 − |φ(x)| − |φ(y)| = deg Δ in all
  105, a second check), and 104 of these have non-cyclotomic Δ, so Z(G_s) = 1. The single exception is one 152-letter
  frozen word at n = 10 (one C line, Whitehead-minimal length 39, Lemma F with r = 26, Δ cyclotomic of degree 26), of the
  kind produced by the packed-key defect U1 of Round 48 §1.1; it is undecided by Proposition 2.1.

For a Lemma-F relator s and an element t with φ(t) = 1, G_s = F_r ⋊_ψ ⟨t⟩ (ψ = conjugation by t); for f, g ∈ F_r one
has f t ~ g t in G_s iff g = h ψ^m(f) ψ(h)^{−1} for some h, m, iff g ~_ψ f (since ψ(f) = f⁻¹ · f · ψ(f⁻¹)⁻¹ ~_ψ f).
So **a family Fam(s, [u]) with φ(u) = 1 is a ψ-twisted conjugacy class of F_r, times t** (proved; Round 47 §4.1). Twisted conjugacy in free groups is
decidable (external: Bogopolski, Martino, Maslakova, Ventura, Bull. LMS 38 (2006) 787–794, via the solvability of the
conjugacy problem in free-by-cyclic groups), so an exact family test exists in principle for these 105 words; it is
**not implemented**, and Fact A / the segment search of the clean-cut method do not transfer, because they need a
hyperbolic image of G_s in a free product with an injective-on-centre kernel, which Proposition 2.1 rules out.
For the 117 non-Lemma-F non-torus words no structure is known. **This remains the main obstacle to U⁺.**

## 3. Question 3: an Aut(F₂)-invariant end-state test

### 3.1 Whitehead's algorithm (implemented, certified)

`round51_en_whitehead.py`: (1) greedy reduction of the cyclic word t by the eight elementary Nielsen moves (in F₂ these
and the inner automorphisms are all Whitehead automorphisms of type II), reaching the minimal length of Aut·t
(Whitehead); (2) breadth-first search of the minimal level under type I (signed letter permutations) and type II moves;
two minimal words lie in one orbit iff they are joined there (Whitehead), so the least canonical word of the level is an
orbit key. A **positive** answer is certified independently of (2): α = A_t^{−1} π σ A_S is built explicitly (images of x
and y, and of α^{−1}), and α∘α^{−1} = α^{−1}∘α = id and α(S) ~ t^{±1} are checked by cyclic comparison. Orbit keys:
W_E, R₃ = xxxyXXy and x⁵y² share the key XXXXXYY (minimal length 7, 12 minimal words), so **the T(2,5) family is Aut·R₃**;
R₉ has minimal length 19 (key x¹⁷y², 36 minimal words); the two 19-letter words of Round 50's cap-raised runs reduce to
XXXXXYY.

### 3.2 Results on all stored closures (computed)

On all 91 stored closure signatures of Rounds 48–50 (n = 5–20, 30; caps L, L + 2 (d2), L + 4 (d4), f2 variants; some
files are copies of the same run), `results/round51_en_whitehead.txt`:

* **787,879 end states**; for every one t ∈ Aut(F₂)·{W_E, R_n}: 617,868 in Aut·R_n (all signed-permutation images of
  R_n), 169,061 + 950 in Aut·W_E; the 950 that are not signed-permutation images are the extra torus words of Round 50
  (14 at n = 5, 14 in each d2 run, 66 in each d4 run, now including the cap-raised runs n = 18–20 of Round 49).
* For each end state two certified α (one per signed permutation fixing the minimal word), **1,575,758 (end state, α)
  pairs: every transported partner α^{−1}(W) lies in f₁ (T(2,5) type, exact invariant of Round 50 §2.1) resp. f₀
  (T(2,2n−1) type), and every transported frame F·μ(α^{−1})^{−1} lies in D** (one D-coset, represented by min D, in all
  182 (run, type) groups). No end state outside the two families, no frame outside D: **no elimination.**
* Cross-check: the per-run counts (e.g. Cl^K(9, 0): 580 → f₁, 2,248 → f₀; Cl⁺(9, 0): 539, 2,207) agree with Round 50's
  signed-permutation test; the 950 extra end states agree with Round 50's greedy-reduction transport (which did not
  search the minimal level and was therefore not a complete Aut-test).

### 3.3 Raised-cap U⁺

**Statement (raised-cap U⁺, conjectured).** For every n ≥ 9 and c ∈ {0, 2, 4}, in the closure Cl(n, c) (cap L + c):
(i) every end state (W, t) has t ∈ Aut(F₂)·{W_E, R_n}; (ii) for every certified α with α(S) ~ t^{±1}, α^{−1}(W) lies in f₁
(S = W_E) or f₀ (S = R_n), whose exact slices are known for every n (Theorem 1.12 for f₁, Round 47 for f₀);
(iii) all transported frames, coincidences and family-test elements lie in D; (iv) the class sets are given for every n
by skeletons with affine profiles, as in U⁺.

**Status.** (i)–(iii) for end states are computed on all stored runs (n = 9–20, 30; c = 0, 2, 4; §3.2) with 0 failures;
the transport identity Fam(t, [W]) = α(Fam(S, [α^{−1}(W)])) is proved (α induces G_S ≅ G_t). (iv) and (iii) for
coincidences and family tests of non-torus nodes are **open** — they need exact family tests for the non-torus frozen
words (§2), and spawn commutation (Round 48 §3.4 item 1). Theorem U⁺ itself: **open**; its f₁ input (item 3) is now
symbolic for every n by Theorem 1.12 (given its computed inputs), and its torus part is classified Aut-invariantly.

## 4. Lean

`lean/ACResearch/Round51/EnRun.lean` (compiled with `lake env lean`, no `sorry`, no `native_decide`; `#print axioms`
for every main theorem in `results/round51_en_lean.txt`: only propext, Classical.choice, Quot.sound or none):
junction losses `loss_xy`, `loss_XY`, `loss_yx`, `loss_YX`, `free_xY`, `free_Xy`, `free_Yx`, `free_yX`; `xX_cancels`,
`Xx_cancels`, `run_xx`, `run_XX`; `image_merge_loss`, `merge_loss`, `group_merge_loss`, `free_merge`; `budget_identity`,
`key_weight`; `run_locality`, `reach_le_12`, `two_literal`; `one_bridge`; `chain_sumset`, `chain_card`,
`count_formula`; `costx_big`, `costX_big`, `px215`, `px89`, `px53`, `px17`, `pX215`, `pX89`, `pX53`, `pX17`,
`eplus_x`, `eplus_X`, `eplus_x_weak`, `eplus_X_weak` (the tables `costx`, `costX` are copied verbatim from Round 50's
`EnAlign`).

## 5. Files and reproduction

Slice word lists (scratch): `zcat results/round49_en_f1slice_words.txt.gz results/round50_en_f1slice_words.txt.gz |
awk '/^# n = /{n=$4; sub(",","",n); f="S" n ".txt"; next} {print > f}'`.

- `experiments/round51_en_slots.py n S(n) [S(n+1)]` — §1.2 check, §1.3 (Proposition 1.4) → `results/round51_en_slots.txt`
  (n = 10, 14, 20; 20–98 s each).
- `experiments/round51_en_bridge.cpp` — Lemma 1.5; `g++ -O2 -std=c++17 -o bridge …; bridge x|X BUDGET 63` →
  `results/round51_en_bridge.txt`.
- `experiments/round51_en_bridgecheck.py x|X 161` — independent second check of Lemma 1.5 (≈ 70 s per letter) →
  `results/round51_en_bridge.txt` (appended).
- `experiments/round51_en_clit.py n S(n) [S(n+1)]` — c-literal letters, E(n), configurations, Pump(S(n)) = S(n + 1)
  → `results/round51_en_clit.txt` (n = 9–20, ≤ 8 s each).
- `experiments/round51_en_bidir.py S(n)…` and `--align 5 200` — remark after Lemma 1.8, E⁺(n), Lemma 1.6 →
  `results/round51_en_bidir.txt`.
- `experiments/round51_en_period.py S(n)…` — checks of Lemmas 1.14 and 1.15 → `results/round51_en_period.txt` (≈ 1 min per n).
- `experiments/round51_en_whitehead.py n SIG…` (`--words W…` for orbit keys) — §3 → `results/round51_en_whitehead.txt`
  (91 signatures `sig_en{n}_und*.txt` under the coordinator scratch `en48/`, `en49/`, `en50/`, ≈ 4 min in total).
- `experiments/round51_en_frozen.py SIG…` — §2.2 → `results/round51_en_frozen.txt` (the 62 cap-L signatures
  `sig_en{n}_und.txt`, ≈ 3 min).
- `lean/ACResearch/Round51/EnRun.lean` → `results/round51_en_lean.txt`.

Independent second checks: the c-literal pumping (round51_en_clit.py) against slices produced by two other methods
(Round 49 enumerator, Round 50 insertion); the slot code re-implements Round 49/50's insertion independently; the
Whitehead test against Round 50's signed-permutation and transport counts and by explicit α; the Lemma F ranks against
deg Δ.

## 6. Leads for Round 52

1. **Certify the computed inputs of Theorem 1.12 and formalise the ascent.** The proof for every n now rests only on
   S(9) with its configuration analysis, E⁺(10), E⁺(11), Round 50's tables c₊, c₋ and the bridge table: recompute the
   tables and the bridge minima with a second, independent implementation (or certificates checkable in Lean), and
   formalise Lemmas 1.9, 1.10, 1.14–1.16 (stack-reduction semantics in Lean). The same pumping method (c-literal letters,
   clean rotations, configurations, bridges) should give the f₀ slice and the skeleton ascent of the closure classes
   (spawn commutation, Round 48 §3.4 item 1).
2. **Exact family tests for the 105 Lemma-F frozen words** via ψ-twisted conjugacy in F_r (compute ψ from the collapse
   of Lemma F; Bogopolski–Maslakova / train-track normal forms), and decide the 117 non-Lemma-F words (other characters
   χ: G_s → ℤ satisfying Brown's criterion, or HNN structure). Proposition 2.1 shows central-kernel frames are impossible
   for 221 of the 222.
3. **Aut-invariant closures with raised caps**: put the Whitehead end-state test into the engine and run Cl(n, c) with
   c = 6, 8 at n = 9–12, looking for a torus end state outside Aut·{W_E, R_n} or a transported frame outside D (an
   elimination candidate), and test raised-cap U⁺ (iv).
