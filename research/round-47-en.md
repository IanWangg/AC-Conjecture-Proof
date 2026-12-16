# Round 47 — track en (E(n) family): the exact f₀ slice for every n ≥ 9

**No disproof is claimed.** Nothing in this round eliminates a frame or separates E(n) from the trivial presentation; every
closure computed this round is consistent (all frames, coincidences and family-test elements in D).

E(n) = (R_n, W_E), R_n = xⁿyx^{1−n}y (T(2, 2n−1)), W_E = xyXYYYXYYYXyxyyy (T(2,5)); h = n − 1, P = 2n − 1 = 2h + 1,
L = 2n + 22, bwl = 2n + 20; D is the local group of order 12; f₀ = Fam(R_n, [W_E]) (R_n frozen, frame I), f₁ = Fam(W_E, [R_n]);
the *f₀ slice* slice(n) is the set of f₀-partners of R_n of length ≤ L (cyclic words up to rotation and inversion); K₀ is the
key of Theorem T (Round 30) and Round 46's Proposition 4.1 (11 residues −h, −1, −h, −h, h, −h, −h, −1, −h, h, h in ℤ/P, χ = −1).

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **The f₀ slice is exactly affine for every n ≥ 9: \|slice(n)\| = 19,274 + 1,004(n − 9)**, by number of splits k = 0, 1, 2, 3: 222, 4,700 + 88(n−9), 11,792 + 676(n−9), 2,560 + 240(n−9); **no member of length ≤ L has 4 or more splits, for every n ≥ 9** (Theorems 1.6, 1.7). | **proved** (§1: Lemmas 1.2–1.5, arithmetic core **Lean** `ACResearch.Round47.EnDescent.*`, 12 theorems) from Round 30's Theorem T and Round 46's `pruned_complete`, plus computation for n = 9–130 (`round47_en_f0slice.cpp`): base case n = 30 of the descent, polynomial identity on n = 61–130; second checks §1.8 |
| 2 | Symbolic description: every member is a configuration (pair forest, signs, node charges (α, β), short runs) with ≤ 2 charged nodes whose ≤ 3 long runs are a composition of \|α\|·h + const: exponents a·n + c. For n ≥ 31 the descent Δ (shrink one long run per charged node by its charge) maps slice(n) into slice(n − 1), and the ascent A is injective with Δ∘A = id (same forest), so every member of slice(n − 1) except the two short words is a descent. Computed: Δ (greedy forest) maps slice(n) onto slice(n − 1) minus the two short words with exactly 1,004 fibres of size 2, the rest of size 1 (n = 20, 31, 40, 60). | proved (Lemma 1.5) + computed (fibres) |
| 3 | Sharper merge-monotone bound c″ (Lemma 1.2): residue 0 between y-letters of opposite sign costs P. The C++ enumerator is ~400× faster than Round 46's (n = 9: 0.3 s vs 128 s, identical slice); n = 9–130 took 23 minutes (niced, shared machine). | proved (Lean `merge_cost`, `merge_zero_case`) + computed |
| 4 | B₀(n) ⊆ slice(n) (a theorem: ball words are f₀-partners of length ≤ L); \|B₀(n)\| = 16,898 + 564(n−9) and \|slice ∖ B₀\| = 2,376 + 440(n−9) (lengths 2n+19, 2n+21, 2n+22) for n = 9–20. | proved (inclusion) + computed (counts) |
| 5 | Height 2 (cap 2n + 24): 69,235 (n = 9), 73,002 + 3,768(n − 10) (n = 10–40 and 60), every level affine; ≤ 4 splits. | computed (bounded) |
| 6 | **The "third torus family" (Rounds 45–46, question 4) is an engine artifact, at every n where it was seen (11, 14, 17).** The Round 40 engine stores the start word of an exact torus family with `pack_w`, which holds at most 60 letters in 128 bits; re-entry start words have hundreds of letters (193 at n = 9, 353 at n = 17), the shifts wrap, and the unpacked word is a different word u. At n = 14 and 17 (and in Round 45's Cl(11, 4)) u Whitehead-reduces to q = x⁷y²x⁷y²x⁷y²x⁵y³x²y² with partner T₃₇ = xy³xy⁴xy³xy⁴xy³xy⁴xy³xy⁵, and u's own key (52 syllables, \|χ\| = 724) *is* family 3's key. So family 3 is not shown to meet E(n) for any n; the only nodes spawned from exact torus families in the runs of n = 9–17 and in Cl(11, 4) are these artifacts. | computed (reproduced with the engine's own `pack_w`/`unpack_w` and Round 44's independent Whitehead canonicaliser, `round47_en_packtest.sh`; closures rerun with the fix, `round47_en_openfix.sh`) |
| 7 | **Cl^K(n, 0) is consistent and exactly affine for n = 9–12, 14–17** with the packing fix: no frame, coincidence or family-test element outside D, FAMESC = FAMOPEN = 0; classes 2,442 + 140(n−9), nodes 5,946 + 286(n−9), T(2,·) end states 2,828 + 182(n−9), family-test triples 2,447 + 140(n−9), new classes 41 + 10(n−9) (the +1/+2/+9 excess at n = 14, 17 was the artifact). Cl⁺(n, 0) is exactly affine too (Round 46's formulas, n = 14, 17 fixed). n = 13 aborts (`std::bad_alloc`, as in Round 46); **n ≥ 18 is outside the engine's range** (`torus_exact_family` refuses L > 56; exit 3). | computed (bounded; engine `round40_en_open.cpp`, fixed copy built by `round47_en_openfix.sh`) |
| 8 | f₁: the residue method does not transfer (no elliptic generator in ℤ/5 ∗ ℤ/2); exact f₁ slice open. | open (obstacle, §2) |
| 9 | Theorem U⁺: its f₀ input is now symbolic (item 1); B₁(n), the spawn steps and the family tests are not. | open (§4) |

## 1. The f₀ slice for every n

### 1.1 Setting

Write a cyclically reduced word as s = ∏_{j<N} y^{σ_j} x^{d_j} (σ_j = ±1; d_j ≠ 0 when σ_j ≠ σ_{j+1}). Its residues are
r_j = d_j + off(σ_j, σ_{j+1}) mod P with off(++) = h, off(−−) = −h, off(+−) = off(−+) = 0. Theorem T (Round 30) in the form of
Round 46 Prop. 4.1: s ∈ f₀ iff the cyclic residue sequence reduces (delete a 0, add its two neighbours) to a rotation of K₀ and
χ(s) = 2e_x − e_y = −1 (K₀⁻¹ and χ = +1 for the inverse word). In G_n = ⟨x, y | R_n⟩ put c = yx^{−h}: R_n is conjugate to
x^P c², so G_n is the torus-knot group with centre ⟨z⟩, z = x^P = c^{−2}; χ is its abelianisation (χ(x) = 2, χ(y) = −1,
χ(z) = 2P), and Ḡ = G_n/⟨z⟩ = ℤ/P ∗ ℤ/2. Two words with the same reduced residue sequence are conjugate in G_n up to a power of
z, so every word whose sequence reduces to K₀ has χ ∈ −1 + 2Pℤ. The *level* k of s is the number of merges, N = 11 + 2k.

### 1.2 Lemma 1.2 (the bound c″ is monotone under merges) — proved

cost(r, σ, τ) = least |d| with d ≡ r − off(σ, τ) (mod P) and d ≠ 0 if σ ≠ τ; i.e. dist_P(r − off) except that a residue 0
between letters of opposite sign costs P. c″(ρ) = N + min over cyclic sign patterns of Σ_j cost(r_j, σ_j, σ_{j+1}) is the least
length of a cyclically reduced word with residue sequence ρ.
**Claim:** if ρ′ comes from ρ by one merge, c″(ρ′) ≤ c″(ρ). *Proof.* Let s realise ρ with |s| = c″(ρ) and let r_j = 0 be the
merged residue: d_j ≡ −off(σ_j, σ_{j+1}) (mod P). Put ab = off(σ_j, σ_{j+1}) ∈ {h, −h, 0}; then |ab| ≤ |d_j| (d_j ≢ 0 for a
same-sign pair, d_j ≠ 0 for a mixed one). In Ḡ the segment y^{σ_j}x^{d_j}y^{σ_{j+1}} equals x^{ab} (ν(y) = a^h b), so replacing
x^{d_{j−1}}y^{σ_j}x^{d_j}y^{σ_{j+1}}x^{d_{j+1}} by x^{d_{j−1} + ab + d_{j+1}} gives a word with residue sequence ρ′ (off(a, b) =
h(a + b)/2 is additive) and, by the triangle inequality (Lean `merge_cost`), length ≤ |s| − 2. If the new exponent is 0 between
letters of opposite sign it must be replaced by ±P: for ab = 0 the old segment already had |d_j| ≥ P; for |ab| = h, Lean
`merge_zero_case` gives |d_{j−1}| + |d_j| + |d_{j+1}| ≥ 2h, so the old segment had length ≥ 2h + 2 > P. Either way the new word
is no longer than s. ∎
With Round 46's Lean `pruned_complete`, the breadth-first split enumeration from K₀ pruned at c″ > C reaches the residue sequence
of every member of length ≤ C; every candidate word is tested by an independent normal-form computation of ν(s) and χ.

### 1.3 Lemma 1.3 (pair forest and charges) — proved

The free-product reduction cancels the y-letters in non-crossing pairs; 11 survive; k pairs. For a pair π = (y_i … y_j) of type
(σ_i, σ_j) let M_π = (sum of the x-runs strictly inside) + Σ_{pairs inside} adj, adj(++) = −1, adj(−−) = +1, adj(mixed) = 0.
By induction over the forest, the inner word equals x^{M_π} in G_n, M_π ≡ −h (++), h (−−), 0 (mixed) (mod P), and the pair
word y^{σ_i}(inner)y^{σ_j} equals x^{m_π} in G_n with m_π = M_π + adj_π. Equivalently χ(inner) = 2M_π is even and ≡ 1, −1, 0
(mod P), so |M_π| ≥ h for same-sign pairs and M_π = 0 or |M_π| ≥ P for mixed pairs (Lean `even_one_mod_abs`,
`even_zero_mod_abs`). For the 11 stretches between consecutive survivors, D_j = (runs in the stretch) + Σ adj (pairs inside) is
the exponent of the merged level-0 word s* = ∏ y^{σ*_j} x^{D_j}, with D_j ≡ δ_j := K₀[j] − off(σ*_j, σ*_{j+1}) (mod P) and
χ(s*) = χ(s). A *node* is a pair or a stretch; its *direct runs* are its runs not inside a child pair, and its node sum S is
their sum; S = X − Σ_{children c} m_c (X = M or D). A leaf (pair without inner pair) is a single run with |d| ≥ h (same sign) or
|d| ≥ P (mixed).

### 1.4 Lemma 1.4 (specialness) — proved

Let s have level k ≤ 5, |s| ≤ 2h + 24 and h ≥ 30 (n ≥ 31). Call v *special* if v = αh + β with small integers (α, β).
(a) Every same-sign pair has M ∈ {−h, h + 1} (++) or {h, −h − 1} (−−); mixed pairs have M ∈ {0, ±(2h + 1)}: since
|M| ≤ (|s| − N) + k ≤ 2h + 24 (Lean `pp_values`, h ≥ 24). Hence |β_m| ≤ 1 for every m_π.
(b) δ_j ∈ {1, 0, −h, h, −1, h − 1} and D_j ∈ δ_j + {0, ±P}, so D_j = α_j h + β_j with |β_j| ≤ 2 (h ≥ 25).
(c) At most 2 leaves (three leaves cost 3h + 17 > 2h + 24 for h ≥ 8, Lean `three_leaves`), so every node has ≤ 2 children and
≤ 3 direct runs.
(d) Every node sum is special: S = α_S h + β_S with α_S = α_X − Σ_c α_{m_c}, |β_S| ≤ 4, and |α_S| ≤ 2 (Lean `alpha_le_two`).
The pair (α, β) of a special value with |β| < h/2 is unique; a special value is ≡ 0 (mod P) iff (α, β) = (2t, t)
(Lean `special_unique`), so **whether a special value is ≡ 0 (mod P) does not depend on h**, and (α, β) satisfying a congruence
at h satisfy it at every h (Lean `special_congr`).
(e) χ = −1 + 2tP with |t| ≤ 1 (|χ| ≤ 2|s| − N), and from 2Σ_j D_j − e_y* = χ:
(Σ_j α_j − 2t)h = t + (e_y* − 1)/2 − Σ_j β_j with |RHS| ≤ 29, so Σ_j α_j = 2t (Lean `sum_alpha_eq`, h ≥ 30). Since α is
additive over the forest, **Σ_nodes α_S = 2t**.
(f) A leaf has α ≠ 0, so Σ|α_S| ≥ 2 for k ≥ 1; for slice words (t = 0) Σ|α_S| = 2 exactly (three units would cost
3h − 12 > 2h + 13), so there are ≤ 2 *charged* nodes (α ≠ 0); all other runs, and the runs of sign −α in charged nodes, are
bounded by 21 in total. The runs of sign α in a charged node (≤ 3, "long") sum to |α|h + O(1) ≥ h − 4, so the largest one
is ≥ 3 > |α| (Lean `large_run`).

### 1.5 Lemma 1.5 (descent and ascent) — proved

**Δ** (h → h − 1): in each charged node shrink its largest run of sign α_S by |α_S| (first index on ties). **A** (h → h + 1): add
α_S to the first-index largest run of sign α_S. For s as in 1.4: every node sum becomes α_S(h − 1) + β_S, hence every M, D keeps
its (α, β); by (d) every pair still cancels and every stretch still has residue K₀(h − 1)[j], so by confluence of the
reduction Δ(s) has the same forest and level and reduces to K₀(h − 1); χ(Δ(s)) = χ(s) − 2Σα_S = −1 + 2t(2(h − 1) + 1) (Lean
`chi_descent`); runs stay non-zero with their signs; |Δ(s)| = |s| − Σ|α_S| ≤ |s| − 2. Slice words go to slice words, level-k
words to level-k words. A, built on the forest of t, is injective and Δ_F(A(t)) = t for that forest F (the enlarged run becomes
the strict maximum), so every member of slice(h) except the two short words is a descent of a member of slice(h + 1). (With Δ
taken on the greedy forest of §1.7, a different forest can be chosen at h + 1 when a partial sum of long runs hits a special
value; Theorems 1.6 and 1.7 do not use surjectivity.) Computed checks
(`round47_en_descent.py`, independent forest code and key test): n = 20 → 19, 31 → 30, 40 → 39, 60 → 59: 0 violations, every
image passes the key test at n − 1, drop exactly 2, max |β| = 2, ≤ 2 children; **the image is slice(n − 1) minus its two short
words** (W_E, length 16, and the length-19 word, which are n-independent); fibres: n = 31: 39,352 of size 1 and 1,004 of size 2
(likewise n = 20, 40, 60).

### 1.6 Theorem 1.6 (≤ 3 splits for every n ≥ 9) — proved

*Every f₀-partner of R_n of length ≤ L = 2h + 24 has at most 3 splits, for every n ≥ 9.* Proof. n ≤ 30: computation (the
pruned enumeration finds no level-5 residue sequence with c″ ≤ L, and no level-4 word with χ = −1; level 4 has 80 + 10(n − 9)
sequences, all of minimal c″ = L; at n = 9 and 12 their length-L realisations have χ = −1 ± 2P). n ≥ 31: a member with ≥ 5 splits gives by
Lemma 1.2 a level-5 sequence ρ with c″(ρ) ≤ L and a realisation of length c″(ρ) (χ ∈ −1 + 2Pℤ); a member with 4 splits is a
level-4 slice word. Apply Δ (Lemma 1.5, h ≥ 30 at each step) down to n = 30: the length stays ≤ 2h + 24 at every step, so n = 30
would have a level-5 sequence with c″ ≤ 82 or a level-4 slice word of length ≤ 82; it has neither. ∎

### 1.7 Theorem 1.7 (exact count for every n ≥ 9) — proved

*|slice(n)| = 19,274 + 1,004(n − 9) for every n ≥ 9, with the per-level formulas of §0.*
Proof. For 9 ≤ n ≤ 130 by computation (§1.8). For h ≥ 30 classify the *rooted* slice words (start at a y-letter; a member has
no rotation symmetry because K₀ is not a proper power, and is not its own inverse because χ = −1, so every member has exactly
N rooted forms) by their *configuration*: the forest produced by the deterministic reduction (scan left to right, cancel the
first zero residue), the signs, the special pairs (α_S, β_S) of the nodes, all short runs, and the positions of the long runs.
Every quantity the reduction tests is a residue of a sum of complete runs and cancelled pairs, i.e. (sum of a set J of long runs)
+ a special constant; it is 0 iff Σ_J d = v(h) for one of finitely many special v. So the set of valid configurations does not
depend on h (Lemma 1.4 (d)), and the rooted words of one configuration are the tuples of compositions of the charged nodes' totals
|α|h + e into p ≤ 3 positive parts, cut by finitely many conditions Σ_J d = v(h) or ≠ v(h). By inclusion–exclusion each count is
a sum of products of binomials C(E(h) − 1, p − 1) with E affine in h (a node has ≤ 3 long runs, so fixing partial sums
leaves compositions of sub-sums), hence a polynomial in h of degree ≤ 2 + 2 = 4 for h ≥ 60 (the constants in these totals are
bounded by 55, so for h ≥ 60 each total is constant, or increasing and ≥ 5, or ≤ −5 with count 0).
So |slice(n)| is a polynomial of degree ≤ 4 in n for n ≥ 61; it equals the affine formula at the 70 points n = 61, …, 130,
so everywhere. The same argument per level gives the per-level formulas. ∎
(The descent fibres of §1.5 show the same growth: 1,004 fibres of size 2 per unit of n.)

### 1.8 Computation (`round47_en_f0slice.cpp`, `results/round47_en_f0slice.txt`)

`g++ -O2 -march=native -std=c++17 -o f0slice experiments/round47_en_f0slice.cpp; ./f0slice n 2n+22 [dump]`; the batch n = 9–130
took 23 minutes. `python3 -B experiments/round47_en_affine.py batch.out`: **all 122 values n = 9–130 satisfy every formula**:

| level k | residue sequences kept | min c″ | members |
|---|---|---|---|
| 0 | 1 | 16 | 222 (2 short n-independent + 220 of length ≥ 2n + 11) |
| 1 | 176 + 22(n−9) | 2n + 14 | 4,700 + 88(n−9) |
| 2 | 3,627 + 346(n−9) | 2n + 17 | 11,792 + 676(n−9) |
| 3 | 3,006 + 368(n−9) | 2n + 20 | 2,560 + 240(n−9) |
| 4 | 80 + 10(n−9) | 2n + 22 = L | 0 |
| 5 | none | | |

Lengths of members: 16, 19 and 2n + 11, …, 2n + 22 (n = 130: 140,758 members, 18.5 s). The letter swap ι maps every slice onto
itself. Second checks: (i) n = 9: the C++ slice equals Round 46's Python slice (independent enumerator with the weaker bound c′)
word for word, and slice ∖ B₀(9) equals Round 46's file of 2,376 missing words; (ii) the descent checker's independent key test
accepts every image (§1.5); (iii) B₀(n) ⊆ slice(n) for n = 9–20 (`round47_en_missing.py`, ball program `round44_en_bball.cpp`),
as it must; (iv) n = 30 (the base case of Theorem 1.6) with Round 46's independent Python enumerator: after levels 0–3 the
cumulative counts are 222, 6,770, 32,758, 40,358, identical to the C++ run; it was stopped during level 4 (614,884 level-3
sequences survive its weaker bound c′, against 10,734 for c″), so its levels ≥ 4 are not an independent check.

Height 2 (cap 2n + 24, `./f0slice n 2n+24`): 69,235 members at n = 9 (Round 46's value), 73,002 + 3,768(n − 10) for
n = 10–40 and n = 60 (n = 40: 186,042; n = 60: 261,402); by level k = 0–4: 222, 6,724 + 88(n−10), 34,668 + 1,352(n−10),
27,928 + 1,968(n−10), 3,460 + 360(n−10); level 5 only at c″ = cap with no member, level 6 empty (computed, bounded; the descent
argument should apply with 2h + 26 in place of 2h + 24 but was not written out).

### 1.9 What the symbolic slice gives

f₀ ∩ {|w| ≤ L} is now known for every n: a finite list of configurations whose long runs are compositions of α·n + c. The
2,376 + 440(n − 9) words outside the ball B₀(n) have lengths 2n + 19 (160 + 40(n−9)), 2n + 21 (1,188 + 216(n−9)),
2n + 22 (1,028 + 184(n−9)) for n = 9–20. Round 46's Cl^K(n, 0) seeds are B₁(n) ∪ slice(n) (∪ ten Round 40 seed lines,
redundant at n = 12); the f₀ part of these seeds is symbolic for every n.

## 2. f₁ (open)

f₁ = Fam(W_E, [R_n]) lives in G_{W_E}/Z = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩. Under the identification, x ↦ a³ba²ba³b (weight 9, cyclic
length 6) and y ↦ a²b (weight 3) — **both generators are hyperbolic**. The f₀ method needs an elliptic generator (x ↦ a): runs
of x become single syllables and residues are additive, which is what makes the pair forest, the charges and the descent work.
For f₁, products φ(X)φ(Y) cancel deeply, the key of R_n has weight 18n − 23 (139 at n = 9) while a word of length 40 can carry
weight up to 360, so the weight gives no length bound; a slice enumerator would have to enumerate cancellation patterns of
hyperbolic syllables (Bass–Serre axis/annulus diagrams). Not done; the exact f₁ slice remains open beyond Round 46's cap 48 at
n = 9. B₁(n) is 2,798 + 280(n − 9) for n = 9–19 (computed, the ball sizes printed by `round46_en_tballseeds.py`).

## 3. Slice-seeded closures beyond n = 12, and the third torus family

### 3.1 Runs

`SC=<scratch> bash experiments/round47_en_clk.sh n BASE` builds Cl⁺(n, 0) (seeds: Round 40 seed lines BASE or "-", and the balls
B₁(n), B₀(n) at cap L) and Cl^K(n, 0) (adds slice(n) ∖ B₀(n) in frame I, via Round 46's `round46_en_slclose.sh`); n = 13–16 used
Round 46's Cl⁺ seed files (`round46_en_slclose.sh` directly), n = 17 the Round 44 base seeds
(`results/round44_en_closure_inputs.tar.gz`), n = 18, 19 none (Round 46: no change in the class set at n = 12).
`SC=<scratch> bash experiments/round47_en_openfix.sh n SEEDS` reruns a closure with the packing fix of §3.2.

| n | seed lines | nodes | classes Cl⁺ → Cl^K | new (WL 2n+19) | T(2,·) end states; outside D | family-test triples; outside D | FAMESC / FAMOPEN | time |
|---|---|---|---|---|---|---|---|---|
| 13 | 27,218 | aborted: `std::bad_alloc` after node 3,000 of 6,990 (ulimit 3 GB) | | | | | | 188 s |
| 14 (engine as is) | 28,502 | 7,378 | 3,053 → 3,143 | 91 | 3,739; 0 | 3,156; 0 | 0 / 0 | 44 s |
| 14 (fixed) | 28,502 | **7,376** | **3,052 → 3,142** | 91 | **3,738**; 0 | **3,147**; 0 | 0 / 0 | 30 s |
| 15 | 29,786 | 7,662 | 3,182 → 3,282 | 101 | 3,920; 0 | 3,287; 0 | 0 / 0 | 43 s |
| 16 | 31,070 | 7,948 | 3,312 → 3,422 | 111 | 4,102; 0 | 3,427; 0 | 0 / 0 | 56 s |
| 17 (engine as is) | 32,354 | 8,236 | 3,443 → 3,563 | 121 | 4,285; 0 | 3,576; 0 | 0 / 0 | 58 s |
| 17 (fixed) | 32,354 | **8,234** | **3,442 → 3,562** | 121 | **4,284**; 0 | **3,567**; 0 | 0 / 0 | 38 s |
| 18 | 33,628 | engine exit 3 (Cl⁺ and Cl^K): `torus_exact_family` returns false for L > 56 | | | | | | 73 s |
| 19 | 34,912 | engine exit 3 (Cl⁺ and Cl^K), same cause (L = 60) | | | | | | 67 s |

In every completed run: seed frame coincidences outside D 0, frame and torus-key coincidences outside D 0, HUBSEP exact, EXIT 0,
and Cl^K(n, 0) = Cl⁺(n, 0) ∪ {new classes} minus the torus class x^{2n−1}y². **With the fix every count is exactly Round 46's
affine formula on n = 9–12, 14–17**: seed lines 22,082 + 1,284(n−9), nodes 5,946 + 286(n−9), classes 2,442 + 140(n−9), end
states 2,828 + 182(n−9), triples 2,447 + 140(n−9), new classes 41 + 10(n−9); likewise Cl⁺(n, 0) (fixed n = 14: 7,194 nodes,
3,052 classes, 3,556 end states, 3,060 triples; n = 17: 7,992, 3,442, 4,042, 3,450 — Round 46's formulas 5,864 + 266(n−9),
2,402 + 130(n−9), 2,746 + 162(n−9), 2,410 + 130(n−9)). At n = 9–12, 15, 16 no spawn came from a corrupted word,
and their counts already satisfied the formulas. **No elimination.** The f₀ half of BL-T at height 0 — every f₀-partner of R_n of length ≤ L in frame I lies in the
consistent closure Cl^K(n, 0) — now holds (computed) for n = 9–12, 14–17.

**Range of the engine.** n ≥ 18 fails inside the engine, not in the data: `torus_exact_family` starts with
`if (N.size() < 2 || L > 56) return false;` (partners are packed into 128 bits), the caller reports "normal form shorter than 2"
and exits with code 3. A larger L needs a wider word store (not attempted). n = 13 is a separate failure (memory, as in Round 46).

### 3.2 The third torus family is an artifact of a packing overflow (question 4)

`torus_exact_family` (Round 36 code, in `round40_en_open.cpp`) begins the family's word list with
`out.push_back(pack_w(canon_cyc(s)))`, s the node's start word; `pack_w` puts letter i at bits 2i, 2i + 1 and the length at
bits 120–127 of a 128-bit integer, so it is exact only for ≤ 60 letters. Torus re-entry nodes start from ν(W) with hundreds of
letters (the f₁ re-entry (x⁵y², W₂(n)) has |W₂(n)| = 20n + 13). The shifts wrap (GCC), the unpacked word u is a different word,
and the caller processes u as a member of the family (`s1 = unpack_w(exf[q])`): a "state" (x⁵y², u) that is not reached by any
move. Reproduced outside the engine with the engine's own `pack_w`, `unpack_w`, `canon_cyc` and Round 44's independent
Whitehead canonicaliser (`WD=… bash experiments/round47_en_packtest.sh SIG:NODE …`, output in `results/round47_en_f0slice.txt`):

| n | \|W₂(n)\| | key of W₂(n) (syllables, χ) | unpacked u | u's key | Whitehead-minimal pair of (u, x⁵y²) |
|---|---|---|---|---|---|
| 11 (Cl(11, 4), Round 45) | 208 | 118, 1 | 247 letters | 52 syllables, \|χ\| = 724 | (q, T₃₇) up to Aut(F₂) |
| 14 | 293 | 154, 1 | 247 letters (same word) | same | (q, T₃₇), q = x⁷y²x⁷y²x⁷y²x⁵y³x²y², T₃₇ = xy³xy⁴xy³xy⁴xy³xy⁴xy³xy⁵ |
| 17 | 353 | 190, 1 | 247 letters (same word) | same | (q, T₃₇) |
| 15 | 313 | 166, 1 | 255 letters | 38 syllables, \|χ\| = 771 | Whitehead length 84 > bwl: no spawn |

The engine then spawns the node (q, T₃₇) (depth 3, the class Round 46 reported at n = 14, with "runs n/2" — they are constant)
and re-enters the T(2,5) relator T₃₇ in its normal frame as "exact torus family 3", whose key is u's key: 52 syllables, χ = −724, Lemma E weight 73. Round 45's
Cl(11, 4) has the same child (q, T₃₇) of a re-entry node whose start word has 208 letters. These are the only nodes spawned from
exact torus families in the runs of n = 9–17 and in Cl(11, 4). So: **family 3 is not known to lie in the AC class of E(n) for any
n**; Round 46's "sporadic class" and the n-dependence question disappear; the corrected closures are exactly affine. A tempting
reading of the raw output — E(11), E(14), E(17) share the state (q, T₃₇), hence are AC-equivalent — is wrong for this reason.
The fix (`round47_en_openfix.sh`): keep the start word only if it has ≤ 60 letters (it is longer than every partner bound
anyway, and its state is recorded by the parent). Other uses of `pack_w` on unbounded words (e.g. the de-duplication set of the
`--descend` branch, `in.insert(pack_w(c0))`) could cause false de-duplications; they did not occur in these runs (descent nodes 0)
but every engine derived from Round 33–40 code should be audited.

## 4. Theorem U⁺ without seed completeness (status)

Proved now: the f₀ input — all f₀-partners of R_n of length ≤ L in frame I — for every n ≥ 9, as an explicit finite list of
configurations with the Δ/A maps between consecutive n (§1). Computed only: |B₁(n)| = 2,798 + 280(n − 9) (n = 9–19) and the
closure Cl^K(n, 0) itself, consistent and exactly affine on n = 9–12, 14–17 once the packing artifact is removed (§3). The
removal matters for any n-uniform statement: the only non-affine data Round 46 saw in Cl⁺(n, 0) was the artifact. A symbolic
Theorem U⁺ needs (i) the f₁ slice or a bound that replaces it (§2); (ii) the spawn steps as maps on configurations — each class of
Cl^K(n, 0) with a configuration whose long runs are compositions of a·n + c, so that spawning commutes with Δ/A (the counts
+140 classes, +286 nodes, +182 end states per unit of n are what such a statement predicts); (iii) the family test on such
configurations. Not attempted beyond this outline.

## 5. Files

* `experiments/round47_en_f0slice.cpp` — exact f₀ slice with the bound c″ (§1.2, 1.8).
* `experiments/round47_en_descent.py` — pair forest, charges, specialness, descent Δ, image and fibre check (§1.3–1.5):
  `python3 -B experiments/round47_en_descent.py n slice_n.txt slice_{n−1}.txt`.
* `experiments/round47_en_affine.py` — checks the batch output against the affine formulas (§1.8).
* `experiments/round47_en_missing.py` — slice ∖ B₀(n) and B₀(n) ⊆ slice(n) (§1.9).
* `experiments/round47_en_clk.sh` — Cl⁺(n, 0) and Cl^K(n, 0) for new n (§3.1).
* `experiments/round47_en_openfix.sh` — builds the Round 40 engine with the `pack_w` fix and reruns a closure (§3.1–3.2).
* `experiments/round47_en_packtest.sh` — reproduces the packing overflow and the artifact class (§3.2).
* `lean/ACResearch/Round47/EnDescent.lean` — 12 theorems (`even_one_mod_abs`, `even_zero_mod_abs`, `merge_cost`, `merge_zero_case`,
  `pp_values`, `special_congr`, `special_unique`, `sum_alpha_eq`, `chi_descent`, `alpha_le_two`, `three_leaves`, `large_run`); no
  sorry, no native_decide; axioms propext, Classical.choice, Quot.sound (`results/round47_en_lean.txt`).
* `results/round47_en_f0slice.txt` — batch n = 9–130 and its check, height 2, slice ∖ B₀ (n = 9–20), descent checks, the Python
  second check at n = 30, closures (as is and fixed), the packing test.

Reproduction (scratch directory SC with `f0slice`, `bball` = `g++ -O2 -std=c++17 experiments/round44_en_bball.cpp`, `open40` =
`g++ -O2 -march=native -std=c++17 experiments/round40_en_open.cpp`): `for n in $(seq 9 130); do ./f0slice $n $((2*n+22)); done`;
`./f0slice n 2n+24` (height 2); `SC=$SC bash experiments/round46_en_slclose.sh n` (n = 13–16, with Round 46's Cl⁺ seed files in
$SC/tb/runs) or `SC=$SC bash experiments/round47_en_clk.sh n BASE`; `SC=$SC bash experiments/round47_en_openfix.sh n SEEDS`.
Every heavy step ran under `nice -n 10` and `ulimit -v 3000000`.

## 6. Leads for Round 48

1. **Audit the engines for `pack_w` on long words.** The third torus family of Rounds 45–46 came from packing a > 60-letter word
   into 128 bits; any closure with `--exacttorus` whose re-entry start words exceed 60 letters can contain such phantom states (in
   the E(n) runs they were the only spawned artifacts, and they produced no frame claim). Rerun the affected Round 45 closures
   (Cl(11, 4)) with the fix.
2. **Symbolic Theorem U⁺ via configurations.** With the artifact gone, Cl^K(n, 0) is exactly affine on 9–12, 14–17; give every
   class a configuration (forest, charges, long runs a·n + c) and prove that spawning and the family test commute with Δ/A. A
   word store for L > 56 (and the n = 13 memory failure) is needed to test n ≥ 18.
3. **f₁ slice:** an enumerator for ℤ/5 ∗ ℤ/2 with two hyperbolic generators (cancellation diagrams on the Bass–Serre tree), or a
   frame in which W_E has an elliptic generator; with it the f₁ half of BL-T at height 0 becomes symbolic like f₀.
