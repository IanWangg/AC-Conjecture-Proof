# Round 47, track `twfam`: no alternating triples in the members' funnel words (Lemmas T, P, Proposition A), the 504-member's slice 0, Corollary C′ for both members, and an effective Theorem G (Lemma G*) with the explicit list of c₅'s (i)-cosets

**No disproof is claimed, and E562 is not eliminated.** All work this round went into Question 1 (Corollary C′) for
W_t, t = XYYYXyy: finiteness of the (i)-cosets (ρ̄ψ(w) ~ ρ̄(c₅)^{±1}, ‖·‖ = 34) of the two members (lengths 344 and
504, `results/round41_twfam_short.txt`) and of c₅, in Ḡ = ℤ/5 ∗ ℤ/2 (ρ̄(x) = a, ρ̄(y) = b). Notation as in
`research/round-46-twfam.md` (R46) and `research/round-45-twfam.md` (R45): cosets Σψ ↔ Γμ(ψ); core (28 cosets),
{1,2}-funnel, {2,5/2}-funnel with spine top·R^k and slices top·R^k·L·S′ (k ≥ 0); V = Φ_{S′}(εw),
W_k(V) = V(g^k p, g^{k+1} p), g = a³ba²b, p = a²b; L = (x ↦ x, y ↦ yx), R = (x ↦ yx, y ↦ y) acting on words;
s(V) = number of cyclic sign runs. Question 2/3 (profinite, MC) was not attempted.

## 0. Results

| # | Result | Status |
|---|---|---|
| 1 | **Lemma T (the shape of an alternating triple).** W_k(V) (k ≥ 1) has an alternating triple iff V or V⁻¹ contains, as consecutive sign runs, B_l · Y (xY)^{q₁−1} · xx · Y (xY)^{q₂−1} · xx · Y (xY)^{q₃−1} · B_r with (q₁, q₂, q₃) ∈ {(k, k+1, k), (k+1, k, k+1)}, B_l a positive run of length ≥ 2 ending in x, B_r a positive run of length ≥ 2 starting with x. In particular an alternating triple needs ≥ 7 consecutive *pure* runs (powers of one letter) of types x and Y. | **proved** (§2.1); the letter-level step (reduced sign-alternating segments are x(Yx)^q, X(yX)^q, …) is **Lean** (`block_shape_x`, `block_shape_X`, `redAlt_typeA` in `Round47/TwFamTriple.lean`); detector checked against R46's block code on 3000 random words (0 disagreements) and on 54 planted patterns (54 found) — **computed** |
| 2 | **Lemma P (run calculus for L and R).** Under L every (+,−) junction loses exactly one letter on each side and nothing else cancels; under R the same for (−,+) junctions. Mixed runs stay mixed and keep their first and last letters; a pure run becomes a pure run of the same letter, vanishes, or becomes mixed; pure runs never lengthen; \|L V\| = \|V\| + #_y(V) − s(V), \|R V\| = \|V\| + #_x(V) − s(V). Hence every maximal sequence of consecutive pure x- and Y-runs (an *x/Y-stretch*) is bounded by mixed runs, evolves independently of the rest of the word, and never gains runs. | **proved** (§2.2); the junction cancellations are **Lean** (`L_junction_pm`, `L_junction_mp`, `R_junction_pm`, `R_junction_mp`, `L_run_no_cancel`, `R_run_no_cancel`); abstract one-step rules = concrete L, R on 5426 random (word, letter) pairs, length rule 0 violations — **computed** |
| 3 | **Proposition A.** For both members, all 8 orderings ε, every S′ ∈ {L, R}* and every k ≥ 1, W_k(Φ_{S′}(εw)) has **no alternating triple**. | **proved** from Lemmas T, P and an exact finite search (**computed**: 84 resp. 80 abstract stretch states, no pattern reachable; `round47_twfam_triple.py fsm`). Independent brute force (R46 block code, concrete words, all \|S′\| ≤ 9, 8 × 1023 words per member): 0 alternating triples |
| 4 | **Members, {2,5/2}-funnel, slices k ≥ 1: no (i)-cosets at all.** For every e = top·R^k·L·S′ with k ≥ 1: ‖ρ̄Φ_eε(w)‖ ≥ 4(\|V\| − 2s(V)) ≥ 512 (344-member) resp. 864 (504-member). | **proved** (R46 Lemmas N, N′, S + Proposition A) |
| 5 | **504-member, slice 0.** Box \|2m − 5n\| ≤ 450, \|n\| ≤ 1410 (R46 Corollary N with k₁* replaced by 0): see §3.2 for the counts; every W₀-hit orbit takes two lengths, no W₀-hit orbit is constant. | **computed** (R46 program `round46_twfam_orbits.c` mode `chif`, six resumable segments: 386,024 u, 977 elliptic, 156 W₀-hit orbits, all non-constant); every hit row re-computed by the independent C program `round47_twfam_xorbit.c` (0 mismatches); the independent program re-runs n ≤ 576 (41 % of the u, all elliptic u, all hits) with identical results |
| 6 | **Corollary C′ for both members.** Each member has only finitely many (i)-cosets; by Corollary C′ (R44 #2) this bounds the number of partners, i.e. gives the \|t\| bound for both members. | **proved**, conditional only on exact finite computations (#3, #5, R46 #8, R46 slice-0 box of the 344-member); **non-effective** (Theorem G) |
| 7 | **Lemma G* (effective Theorem G).** For W_k = ∏_j g^{α_j+kδ_j}c_j (g cyclically reduced, ℓ = ‖g‖, all δ_j ≠ 0 after merging): if for each connector there is M_j with red(g^{σ_jM_j} c_j g^{σ_{j+1}M_j}) beginning with g^{σ_j} and ending with g^{σ_{j+1}} (σ_j = sign of δ_j times the direction), then ‖W_k‖ = Σ_j \|α_j + kδ_j\|ℓ + Σ_j(\|T_j\| − 2M_jℓ) exactly for all k beyond the explicit threshold k₀ = max_j ⌈(M_{j−1} + M_j − σ_jα_j)/\|δ_j\|⌉. | **proved** (§4.1) |
| 8 | **c₅: the (i)-cosets are exactly the four of Round 45**: Γ·I (Σ id), Γ·(−I) (Σ ι) and the two orderings of the funnel edge {16/7, 7/3}, Γ·(−7, 16; −3, 7) and Γ·(7, −16; 3, −7). Every orbit of the w_min boxes has a Lemma G* certificate with k₀ ≤ 8 (13,748 loxodromic orbits; 124 elliptic orbits are periodic); the spines have k₀ ≤ 8; the slices k ≥ 3 reduce to 44 words \|V\| ≤ 12. | **proved**, conditional on exact finite computations (**computed**: C certificates; the R46 C program finds the identical hit sets on \|k\| ≤ 8; Python re-derives all 152 box hits and their matrices, re-certifies the orbits (§4.3) and checks one explicit automorphism per coset directly on c₅) |
| 9 | **No unbounded family of bounded length appeared.** All W₀-hit orbits of both members and all orbits of the c₅ boxes take two lengths, so there is nothing to follow to Ŝ(E562) ∖ D. | **computed** |
| 10 | **Members, effective part.** All 581 W₀-hit orbits of the members' {1,2} and slice-0 boxes (both s) have Lemma G* certificates (k₀ ≤ 6) and exactly one hit each (k = 0); with the core (4 hits by direct evaluation), the spines (no hit; k₀ ≤ 16) and all 2 × 3705 elliptic orbits of the boxes (no hit) all (i)-cosets found are the **four core cosets** Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0), for both members. **Conjecture:** these are all of them. | **computed** (C certificates; Python re-derivation of all 581 matrices; core by direct Python evaluation); the conjecture is **open** for the loxodromic non-hit orbits of the boxes (§3.4) |
| 11 | **Open / not attempted.** Effective bounds for the members (explicit \|t\|) need Lemma G* certificates for *every* orbit of the members' boxes, not only the W₀-hit ones (§5). Question 2/3 (profinite, PSL(2, q), Conjecture MC): not attempted. | **open** |

## 1. What had to be shown

R46 left, for the members: (a) slices 1 ≤ k < k₁(V) of the {2,5/2}-funnel where W_k(V) has an *alternating triple*
(three cyclically consecutive degenerate long blocks with values k + β ∈ (0, −1, 0) or (−1, 0, −1)), for \|S′\| > 8;
(b) slice 0 of the 504-member (a finite box, not run). Everything else (core, {1,2}-funnel, spines, slices without an
alternating triple, slice 0 of the 344-member) was proved in R46, non-effectively. For c₅, R46 proved finiteness at
level 34 but gave no list. This round: (a) is settled for *all* S′ by a finite-state argument (§2), (b) by the box
run (§3), and c₅ is made effective by a quantitative form of Theorem G (§4).

## 2. Alternating triples never occur (Lemmas T, P, Proposition A)

### 2.1 Lemma T

Recall (R46 §4.2, `round46_twfam_near52.py blocks`): the *separators* of a cyclic word V are the positions between
two consecutive letters of the same sign; the *blocks* are the segments between consecutive separators, i.e. the
maximal sign-alternating segments. A block of odd length 2q + 1 is *long*, with sign σ (sign of its end letters) and
β = σ·Σ_{letters} sign·[letter ∈ {y, Y}]; it is degenerate at k if k + β ∈ {0, −1}.

*Proof of Lemma T.* In a sign-alternating reduced segment every negative letter determines both neighbours: Y can only
be preceded and followed by x (not y), X only by y. So all negative letters of a block are equal, and likewise all
positive ones: the long blocks are x(Yx)^q, y(Xy)^q (σ = +) and X(yX)^q, Y(xY)^q (σ = −), with β = −q, q + 1, −q,
q + 1 respectively. Since k ≥ 1, only x(Yx)^q and X(yX)^q with q ∈ {k, k + 1} are degenerate (values 0 resp. −1).
Consecutive blocks share a separator, i.e. the last letter of one and the first of the next have the same sign, so
consecutive degenerate blocks have the same σ and, for σ = +, are joined as …x·x… (a run xx). Three consecutive
σ = + degenerate blocks with alternating values are therefore x(Yx)^{q₁} x(Yx)^{q₂} x(Yx)^{q₃} with
(q₁, q₂, q₃) ∈ {(k, k+1, k), (k+1, k, k+1)}; the first x is the last letter of a positive run of length ≥ 2 (a separator
precedes it), the last x the first letter of a positive run of length ≥ 2. Read as runs this is exactly the pattern;
conversely the pattern produces these three blocks. σ = − is the same statement for V⁻¹ (inversion maps X(yX)^q to
x(Yx)^q). The interior runs Y, x, xx, Y, …, Y are pure, at least 7 of them (q = (1, 2, 1)). ∎

*Check* (`round47_twfam_triple.py control 3000 5`): the run-pattern detector agrees with an independent reference
(alternating triples read off R46's `block_seq`, all k) on 3000 random words (67 with ≤ 2 blocks, where the cyclic
reading is used); 54 words with planted patterns (behind 0–3 inverse images of L, R) are all detected.

### 2.2 Lemma P

L maps x ↦ x, y ↦ yx, X ↦ X, Y ↦ XY: images of positive letters end with x, images of negative letters start with X.
At a (+,−) junction (last letter x or y, first letter Y or X; xX, yY excluded since V is reduced) exactly one pair xX
cancels and the new neighbours are (x, Y) or (y, X), which do not cancel. At a (−,+) junction nothing cancels
(X·y…, …Y·x). Inside a run nothing cancels (positive words). So a run of length r becomes a run of length
r + #_y − 1 (one letter lost per (+,−) junction, i.e. one per run), and \|LV\| = \|V\| + #_y(V) − s(V). If a run vanishes
(only x and X under L), its two neighbours, which have the same sign, merge; the merged letters are again a valid
junction (checked case by case: e.g. …XY·x·XY… → …XY·Y…), so no further cancellation occurs. R is the mirror image
(x ↔ y, junction types swapped). Consequences: a mixed run contains both letters of its sign and keeps its first and
last letters (the lost letter is replaced by the same letter); pure runs: x^a →L x^{a−1}, x^a →R x (a = 1) or mixed,
Y^b →R Y^{b−1}, Y^b →L Y (b = 1) or mixed (symmetrically for X, y). A pure x-run can only neighbour Y-runs or mixed runs
(xX is not reduced), so the runs bounding an x/Y-stretch are mixed; mixed runs never vanish, so stretches never merge,
each stretch together with its two bounding mixed runs evolves on its own, and the number of pure runs in a stretch
never increases (vanishing merges, mixing splits). ∎

*Check* (`fsmcheck 3000 1`): the abstract one-step rules (pure runs exact, mixed runs as (sign, first, last)) agree
with concrete L, R on 5426 (word, letter) pairs; the length rule has 0 violations.

### 2.3 Proposition A

By Lemmas T and P, W_k(Φ_{S′}(εw)) has an alternating triple for some S′ and some k ≥ 1 only if some x/Y-stretch of
εw or of (εw)⁻¹ with ≥ 7 pure runs reaches, under some word in L, R, the pattern of Lemma T inside the stretch and its
two bounding runs. With mixed runs abstracted to (sign, first letter, last letter) (all the pattern uses: B_l, B_r need
sign +, length ≥ 2 and the end letter x), the set of states reachable from a stretch is finite (pure lengths never
grow) and `explore()` enumerates it exhaustively (depth-first, all successors under L and R, splitting at runs that
become mixed).

    fsm m344: stretches with >= 7 pure runs: 1 per ordering for the 4 mixed orderings and each side
              (e.g. eps = X,y: [My..x Y1 x2 Y1 x1 Y1 x2 Y1 x1 Y1 Mx..y]); 84 abstract states in all; patterns reachable: 0
    fsm m504: (e.g. eps = X,y: [Mx..x Y1 x1 Y1 x2 Y1 x1 Y1 x2 Y1 x1 Y1 Mx..y], 11 pure runs);
              80 abstract states in all; patterns reachable: 0
    sign-preserving orderings: longest stretch 2 (no state to explore)

So **no Φ_{S′}(εw) of either member has an alternating triple, for any S′ and any k ≥ 1** (proved from an exact
finite search). *Independent check* (`tree m344 9`, `tree m504 9`; concrete words, R46's block code, all k ≥ 1):
for every ordering all 1023 words with \|S′\| ≤ 9 have no alternating triple and no stretch ever lengthens.

Note how close the members come: the stretch Y1 x2 Y1 x1 Y1 x2 Y1 is the core of the k = 1 pattern; it fails only
because the neighbouring runs are x1, not runs of length ≥ 2, and no image under L, R repairs that.

**Corollary (#4).** With R46 Lemma N (k ≥ k₁(V)) and Lemma N′ (1 ≤ k < k₁(V), now unconditional by Proposition A),
‖ρ̄Φ_{top·R^k·L·S′}ε(w)‖ ≥ 4(\|V\| − 2s(V)) ≥ 4(344 − 2·108) = 512 resp. 4(504 − 2·144) = 864 for all k ≥ 1 (both
members are Whitehead-minimal, so \|V\| ≥ \|w\|, and s(V) ≤ s(εw), R46 Lemma S). No coset of length 34 lies there.

## 3. The members: slice 0 and Corollary C′

### 3.1 Reduction (R46 §6)

Slice-0 cosets of length ≤ 34 lie in Theorem R twist orbits through the box \|2m − 5n\| ≤ K, \|n\| ≤ 3(K + 2\|ab w\|₁),
K = 17 + 3s(εw) + 1 = 450 for the 504-member (s ≤ 144, \|ab w\|₁ = 10, so \|n\| ≤ 1410). Elliptic orbits have ≤ 5 cosets;
a loxodromic orbit is either of constant conjugacy class or has only finitely many members of length ≤ 34 (Theorem G,
Corollary G1). A constant orbit through a non-hit has no hit, so only the **W₀-hit orbits need two lengths**.

### 3.2 The box run (computed)

`round46_twfam_orbits.c` mode `chif` (half-plane, ι-pairing; hit test = necklace comparison; for W₀-hit orbits the
lengths at k = −1, 0, 1), run in six resumable segments of n by `experiments/round47_twfam_slice0.sh`:

| segment n | primitive u (half-plane) | elliptic | loxodromic orbits, W₀ not a hit | W₀-hit orbits (non-constant / constant on k ∈ {−1, 0, 1}) | time |
|---|---|---|---|---|---|
| 0..576 | 157,714 | 977 | 313,318 | 156 / 0 | 12 min |
| 577..814 | 65,192 | 0 | 130,384 | 0 / 0 | 14 min |
| 815..997 | 50,252 | 0 | 100,504 | 0 / 0 | 16 min |
| 998..1151 | 42,140 | 0 | 84,280 | 0 / 0 | 15 min |
| 1152..1287 | 37,132 | 0 | 74,264 | 0 / 0 | 15 min |
| 1288..1410 | 33,594 | 0 | 67,188 | 0 / 0 | 14 min |
| **total** | **386,024** | **977** | **769,938** | **156 / 0** | 1 h 26 min |

(2·386,024 − 2·977 = 770,094 = 769,938 + 156 loxodromic orbits. The 156 W₀-hit orbits have 0 < n ≤ 113; typical
lengths 9038, 34, 9866 at k = −1, 0, 1. `results/round47_twfam_slice0_m504.txt`.)

Every printed hit row (all W₀-hit orbits) was recomputed by `round47_twfam_xorbit.c` mode `check`, an independent C
program (own Ḡ arithmetic, Christoffel words by the lattice-path rule, δ_u by the extended Euclidean algorithm, full
cyclic-rotation comparison with ρ̄(c₅)^{±1}): 156 rows (all six segment files), 0 mismatches in the 468 lengths, hit flags 156/156. The same check reproduces all 103 hit rows of the R46
344-member box (`results/round46_twfam_chif_m344.txt`: 103 rows, 0 mismatches).

**Independent re-run of a sub-box** (second check of the *non-hit* verdicts): `xorbit chif 450 0 120` (18 s) against
`orbits chif 450 1 120 0` (23 s): identical summaries (32,888 u, 977 elliptic, 63,666 non-hit loxodromic orbits, 156
W₀-hit orbits, all non-constant) and identical hit rows (156 = 156, 0 differences). Every hit of the whole box has
n ≤ 113, so all hits lie in this sub-box. Extended: `xorbit chif 450 121 576` (8.4 min): 124,826 u, 0 elliptic, 249,652
non-hit orbits, 0 hit orbits; with the sub-box this reproduces the R46-program segment n = 0..576 exactly (157,714 u,
977 elliptic, 313,318 non-hit, 156 hit orbits), i.e. 41 % of the box's u, all its elliptic u and all its hits, by an
independent program. Python (`round47_twfam_members_eff.py ellrows`) independently finds the same u-counts and
elliptic counts where it was run (32,888 u / 977 elliptic for n ≤ 120).

Hence, by Theorem G and Corollary G1, **the 504-member has only finitely many (i)-cosets in slice 0** (proved from a
finite computation; non-effective).

### 3.3 Corollary C′ for both members (#6)

(i)-cosets of a member can lie only in: the 28 core cosets; the {1,2}-funnel (finitely many, R46 #8); the spines
(finitely many, R46 §4.6: they take two lengths); the slices k ≥ 1 (none, #4); slice 0 (finitely many: R46 for the
344-member, §3.2 for the 504-member). So both members have finitely many (i)-cosets, and Corollary C′ (R44 #2:
number of partners ≤ number of cosets satisfying (i) and (ii)) gives the \|t\| bound for both members. The argument
is complete but **non-effective**: the box runs certify non-constancy of the W₀-hit orbits, not where their growth
starts, and orbits through non-hits were not certified at all (they are harmless for finiteness).

### 3.4 The effective part for the members (computed)

`xorbit certlist` puts a Lemma G* certificate on every W₀-hit orbit (both s) of the members' {1,2} boxes (R46:
129 resp. 193 orbits) and slice-0 boxes (103 resp. 156): **all 2 × 581 orbits certified, k₀ ≤ 6, slopes ≥ 5964,
exactly one hit per W₀-hit orbit (at k = 0), none in the partner orbits (other s)**. `round47_twfam_members_eff.py`
adds the core (direct evaluation of the 28 core cosets) and the spines (Lemma G* in Python: k₀ ≤ 16, minimum lengths
582 resp. 814, no hit) and reduces modulo Γ:

    m344: 236 hits = 4 (core) + 129 + 103   ->  4 classes:  Gamma I, Gamma diag(-1, 1), Gamma (2, 1; 1, 0), Gamma (-2, -1; -1, 0)
    m504: 353 hits = 4 (core) + 193 + 156   ->  the same 4 classes

All box hits lie in the four **core** (i)-cosets. The matrices of all 581 box hits were re-derived in Python from
(m, n, s, k) (0 mismatches); the core hits are direct Python evaluations. **Elliptic orbits** (≤ 5 cosets each; the
slice-0 runs skip them and the {1,2} runs test only k = 0): all elliptic u of the four boxes were listed in Python
(`members_eff.py ellrows`: {1,2} 828 resp. 1235 of 71,188 resp. 123,268 half-plane u, matching R46's orbit counts;
slice 0 665 resp. 977, matching the box runs) and `xorbit certlist` scanned k = 0..9 (the period divides 10) for both
s: **no hit in any of the 2 × 3705 elliptic orbits**. The −u half-plane is covered by the ι-pairing (ψ ↦ ιψ maps hits to
hits and Γ·N to Γ·(−N); the four classes are closed under it). What is *not* covered: the loxodromic orbits of the two
boxes whose base point W₀ is not a hit (they may carry hits at k ≠ 0; Theorem G only says finitely many). Hence:

**Conjecture (effective Corollary C′ for the members).** For both members the (i)-cosets are exactly the four core
cosets Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0). (**conjectured**. Established, by proof plus
Lemma G* certificates and direct evaluation, for the core, the spines, the slices k ≥ 1, all W₀-hit orbits and all
elliptic orbits; open for the loxodromic orbits of the {1,2} and slice-0 boxes whose base point is not a hit.)

## 4. Effective Theorem G and the explicit list for c₅

### 4.1 Lemma G* (proved)

Let g ∈ Ḡ be loxodromic and cyclically reduced (first and last syllables in different factors, so g^n is the
concatenation of n copies of g resp. g⁻¹), ℓ = ‖g‖, and W_k = ∏_{j=1}^r g^{m_j(k)}c_j a cyclic product with
m_j(k) = α_j + kδ_j, δ_j ≠ 0 (merge pieces with δ = 0 into the connectors first). Fix a direction d = ±1 and put
σ_j = d·sign δ_j. Suppose that for each j there is M_j ≥ 0 such that T_j := red(g^{σ_jM_j} c_j g^{σ_{j+1}M_j}) has
≥ 2ℓ syllables, begins with the syllables of g^{σ_j} and ends with those of g^{σ_{j+1}}. Then for all k with
d·k ≥ k₀ := max_j ⌈(M_{j−1} + M_j − σ_jα_j)/\|δ_j\|⌉:

    ‖W_k‖ = Σ_j |α_j + kδ_j| ℓ + Σ_j (|T_j| − 2M_jℓ)        (exactly; affine in k with slope Σ_j |δ_j| ℓ).

*Proof.* For such k, σ_j m_j(k) = \|m_j(k)\| ≥ M_{j−1} + M_j, so g^{m_j} = g^{σ_jM_{j−1}} g^{σ_je_j} g^{σ_jM_j} with
e_j = \|m_j\| − M_{j−1} − M_j ≥ 0, and W_k is cyclically the product ∏_j g^{σ_je_j}·T_j. Every junction of this
product is of the form (last syllable of g^{±1})·(first syllable of g^{±1}) with the same sign on both sides (T_j ends
with g^{σ_{j+1}}, which is followed by g^{σ_{j+1}e_{j+1}} and then T_{j+1}, which begins with g^{σ_{j+1}}); since g is
cyclically reduced these two syllables lie in different factors, so nothing merges at any junction, including the
cyclic one. The concatenation is therefore a cyclically reduced normal form, and its syllable count is
Σ_j (e_jℓ + \|T_j\|), which is the formula. ∎

The lemma only needs *some* admissible M_j; the programs search M from \|c_j\|/ℓ + 2 upwards (ten values) and report
NOCERT when none works. NOCERT never occurred in this round. (Heuristic: admissible M_j should exist whenever
c_j ∉ E(g), since by R46 Lemma G0 the axes A and c_jA then overlap in at most ℓ₀ edges; this is not used.)

### 4.2 Application to c₅ via w_min

By Lemma W (R46 §5) the (i)-cosets of c₅ are Σψα for the (i)-cosets Σψ of w_min = xYXXXYxxx, where α is an
automorphism with α(c₅) ~ w_min. `round47_twfam_effc5.py` finds α by tracked greedy Whitehead reduction
(59 → 29 → 19 → 9): α = (x ↦ YxYxY, y ↦ yXyXyyXyyXyXy), μ(α) = (2, −5; −3, 8). For w_min every part of the coset space
is covered with an explicit end (s(εw_min) = 2 for all orderings, K = 24, k₁* = 2):

| part | method | orbits / words | hits of w_min |
|---|---|---|---|
| core | 28 core cosets (R45 representatives, deduplicated mod Γ) | 28 | 0 |
| {1,2}-funnel | all Theorem R orbits with ‖Bu‖₁ ≤ 24 (`xorbit cert12 24`) | 720 u, 1440 orbits: 72 elliptic (k = 0..9), 1368 loxodromic, all with a Lemma G* certificate in both directions (k₀ ≤ 8) | 80 |
| {2,5/2}, slices k ≤ 2 | all orbits with \|2m − 5n\| ≤ 24, \|n\| ≤ 210 (`xorbit certchi 24 210`, both half-planes) | 6216 u, 12432 orbits: 52 elliptic, 12380 loxodromic, all certified (k₀ ≤ 8) | 72 |
| {2,5/2}, slices k ≥ 3 | ‖W_k(V)‖ ≥ 4(\|V\| − 2s(V)) ≥ 4(\|V\| − 4) (Lemma N, k ≥ 2 ≥ k₁(V)), so \|V\| ≤ 12; along the S′-tree lengths never decrease (below), so the tree is cut at \|V\| > 12; then exact affinity from k = 2 | 44 pairs (ε, S′), \|S′\| ≤ 5 | 0 |
| spines top·R^k | one family per ordering; Lemma G* in Python | 8 families, k₀ ∈ {5, 7, 8}; lengths 14, 34, 54, … resp. 24, 24, 24(, 24), 32, 40, … | 2 |

*Monotonicity along the S′-tree* (needed for the cut): by Lemma P, \|LV\| − \|V\| = #_y(V) − s(V) and
\|RV\| − \|V\| = #_x(V) − s(V). For w_min, s(V) ≤ 2 along the whole tree (R46 Lemma S(b)). If s(V) = 0 nothing is
lost. If s(V) = 2 and #_y(V) ≤ 1, then (two runs, reducedness at both junctions) V is x^aY or yX^b up to rotation, and
if #_x(V) ≤ 1 it is y^aX or xY^b: primitive words, impossible in the Aut(F₂)-orbit of the non-primitive w_min
(\|V\| ≥ 9). So lengths never decrease along the tree. (N_long(V) ≥ \|V\| − 4 ≥ 5 ≥ 1 for all these V.)

The 154 hits fall into **4 classes modulo Γ**, which μ(α) maps onto R45's list:

| class of w_min (rep. M) | found by | c₅ coset Γ·Mμ(α) | R45 name |
|---|---|---|---|
| (38, 25; 3, 2) | spine, both boxes (39 hits) | Γ(1, 10; 0, 1) = Γ·I | Σ id |
| (57, 35; 13, 8) | spine, both boxes (39 hits) | Γ(9, −5; 2, −1) = Γ·(−I) | Σ ι |
| (−38, −13; −3, −1) | both boxes (38 hits) | Γ(−37, 86; −3, 7) | funnel {16/7, 7/3}, ordering Y,x: (−7, 16; −3, 7) |
| (−57, −22; −13, −5) | both boxes (38 hits) | Γ(−48, 109; −11, 25) | funnel {16/7, 7/3}, ordering y,X: (7, −16; 3, −7) |

So **c₅ has exactly four (i)-cosets** — those found by R45's depth-16 enumeration. Every hit lies at k ∈ [−2, 3] of its
orbit, and every orbit's growth is certified from \|k\| ≤ 8 on (explicit k₀ for Theorem G).

### 4.3 Checks (computed)

* **Second program.** R46's `round46_twfam_orbits.c` (window \|k\| ≤ 8 ⊇ every [−k₀⁻, k₀⁺]) finds exactly the same
  hit sets (m, n, s, k, ε): 80 = 80 and 72 = 72, 0 differences; its orbit counts (1440 / 72 elliptic, 12432 / 52
  elliptic) agree, and agree with R46 §5.
* **Python, matrices and hits** (`effc5.py mcheck`): all 152 box hits re-derived from (m, n, s, k) with R46's
  Stern–Brocot `prim_basis` (ψ_k = (BX(γ_u, δ_u^sγ_u^k), BY(…)) as words): matrices, lengths and hit tests agree, 0
  mismatches.
* **End to end on c₅** (Lemma W made concrete): for one hit per class, φ = ψ_k∘α is written out and ρ̄φ(c₅) is
  evaluated directly: length 34 and ~ ρ̄(c₅)^{±1} in all four cases:

      phi = (yXYxyxY, yXYXyxyxY)                              mu(phi) = I
      phi = (yxYXyXY, yxYxyXyXY)                              mu(phi) = diag(-1, 1)   (Gamma-equivalent to -I)
      phi = (XYXXXYXXYX, xyxxyxxxyxxyxxyxxyxxxyx)             mu(phi) = (-7, 16; -3, 7)
      phi = (xYxxxYxxYx, XyXXyXXXyXXyXXyXXyXXXyX)             mu(phi) = (7, -16; -3, 7) (Gamma-equivalent to (7, -16; 3, -7))

  (diag(1, −1) ∈ Γ: y ↦ y⁻¹ fixes ρ̄ because b² = 1.) So the four cosets are (i)-cosets of c₅ by direct evaluation,
  independently of the coset bookkeeping.
* **Python, certificates** (`effc5.py gcheck`, independent of the C code: Python group arithmetic, Stern–Brocot
  bases, own cyclic reduction g = t·g̃·t⁻¹, the Python Lemma G* of §4.1, direct scans): **{1,2} box: all 1440
  orbits** (1368 loxodromic, 72 elliptic) re-certified, 0 mismatches in slope, minimum length, number of hits and
  formula; **{2,5/2} box: all 72 orbits with hits + 600 random others** (670 loxodromic, 2 elliptic), 0 mismatches
  (the full {2,5/2} re-certification in Python takes ≈ 50 min and was not run). The thresholds agree in 1360/1368
  resp. 662/670 orbits; where they differ, Python's is larger by one (its connectors are grouped differently, so the
  first admissible M differs) and both are valid certificates.
* The slices k ≥ 3 and the spines are computed in Python only, but every value used past the threshold is evaluated
  directly and compared with the Lemma N / Lemma G* formula (asserted).

## 5. Limits and what is open

* All finiteness statements for the members rest on Theorem G (non-effective) plus exact finite computations. The
  explicit part (§3.4) covers the core, the spines, the slices k ≥ 1, the W₀-hit orbits and the elliptic orbits, but
  not the loxodromic orbits of the two boxes whose base point is not a hit, so neither an explicit list of the
  members' (i)-cosets nor an explicit \|t\| is proved. Closing this needs Lemma G* certificates for **every** orbit of the members' {1,2} and slice-0
  boxes (≈ 2.5·10⁵ + 3.9·10⁵ u for the 504-member, both s, both half-planes or with the ι-pairing); at ≈ 11 evaluations
  per orbit that is ≈ 15 h of C per member box with the present code (`xorbit certchi`/`cert12` do it; they were run
  only on c₅'s small boxes), or a structural argument that every (i)-coset of a box occurs as the base point of some
  orbit in the box (all 581 hits found so far are base points, and they fall into 4 classes).
* The slice-0 box verdicts of *non-hit* orbits (W₀ not ~ ρ̄(c₅)^{±1}) for n > 576 come from one program; the
  independent re-run covers n ≤ 576 (§3.2), not the whole box.
* Lemma P and Proposition A are proved by hand plus an exact finite search; the letter-level steps (block shape,
  junction cancellations) are in Lean (`lean/ACResearch/Round47/TwFamTriple.lean`), the run-level bookkeeping and the
  search are not.
* Questions 2 and 3 (profinite: Δ = 1 members killing PSL(2, q) quotients that separate w′; gTg⁻¹ = t^{±1};
  Conjecture MC) were not attempted.

## 6. Reproduction

Scratch directory WD (any), repository root as working directory; every heavy job niced and with `ulimit -v 3000000`.
`bash experiments/round47_twfam_run.sh WD` runs everything below (`… WD quick` skips the 1.4 h box and the depth-9
trees).

* Triples (seconds, except `tree … 9`: 6.5 min): `python3 experiments/round47_twfam_triple.py stretch m344|m504`,
  `fsm m344`, `fsm m504`, `fsmcheck 3000 1`, `control 3000 5`, `tree m344 9`, `tree m504 9`
  → `results/round47_twfam_triple.txt`.
* 504-member slice 0 (≈ 1.4 h in six segments, resumable): `bash experiments/round47_twfam_slice0.sh WD m504`; then
  `gcc -O2 -o WD/xorbit experiments/round47_twfam_xorbit.c` and `WD/xorbit <m504> yyyX YxYYYxYYY check FILE` for every
  segment file; sub-box re-run `WD/xorbit <m504> yyyX YxYYYxYYY chif 450 0 120` against
  `WD/orbits <m504> yyyX YxYYYxYYY chif 450 1 120 0` → `results/round47_twfam_slice0_m504.txt`.
* Members, effective part: `WD/xorbit <w> yyyX YxYYYxYYY certlist FILE` for the four hit-row files, then
  `python3 experiments/round47_twfam_members_eff.py TAG FILES` and `… mcheck TAG FILES`
  → `results/round47_twfam_members_eff.txt`, certificates `results/round47_twfam_certlist_members.txt.gz`.
* c₅: `WD/xorbit xYXXXYxxx xYY Y cert12 24 > WD/cert12_wmin.txt`, `WD/xorbit xYXXXYxxx xYY Y certchi 24 210 >
  WD/certchi_wmin.txt` (seconds); `python3 experiments/round47_twfam_effc5.py WD/cert12_wmin.txt WD/certchi_wmin.txt`;
  `… effc5.py mcheck WD/cert12_wmin.txt WD/certchi_wmin.txt`; `… effc5.py gcheck WD/cert12_wmin.txt 1000000 1` and
  `… gcheck WD/certchi_wmin.txt 600 47`; R46 cross-check `WD/orbits xYXXXYxxx xYY Y chi 24 8 210`,
  `WD/orbits xYXXXYxxx xYY Y 12 24 8 24` → `results/round47_twfam_effc5.txt`, certificates
  `results/round47_twfam_cert_wmin.txt.gz`.
* Lean: `cd lean; lake env lean ACResearch/Round47/TwFamTriple.lean` (≈ 8 s; axioms: propext, Classical.choice,
  Quot.sound only).

## 7. Files

* `experiments/round47_twfam_triple.py` — Lemmas T, P, Proposition A (fsm), checks (fsmcheck, control, tree).
* `experiments/round47_twfam_xorbit.c` — independent Ḡ orbit program: `check` (re-check of chif rows), `cert12`,
  `certchi`, `certlist` (Lemma G* certificates), `orbit`, `chif` (independent box run).
* `experiments/round47_twfam_effc5.py` — explicit (i)-cosets of c₅ (main), `mcheck`, `gcheck`.
* `experiments/round47_twfam_members_eff.py` — effective part for the members (core, spines, certified hit orbits).
* `experiments/round47_twfam_slice0.sh` — resumable segmented slice-0 box driver; `experiments/round47_twfam_run.sh`.
* `results/round47_twfam_triple.txt`, `results/round47_twfam_slice0_m504.txt`, `results/round47_twfam_effc5.txt`,
  `results/round47_twfam_cert_wmin.txt.gz`, `results/round47_twfam_members_eff.txt`,
  `results/round47_twfam_certlist_members.txt.gz`.
* `lean/ACResearch/Round47/TwFamTriple.lean` — Lean: `redAlt_typeA`, `redAlt_pos_alt`, `block_shape_x`,
  `block_shape_X` (letter-level core of Lemma T: reduced sign-alternating segments are x(Yx)^q, …),
  `L_junction_pm`, `L_junction_mp`, `R_junction_pm`, `R_junction_mp`, `L_run_no_cancel`, `R_run_no_cancel`
  (local form of Lemma P). No sorry, no native_decide.

## 8. Leads for Round 48

1. **Effective Corollary C′ for the members (prove the Conjecture of §3.4).** Either certify every orbit of the
   members' {1,2} and slice-0 boxes with Lemma G* (`xorbit cert12`/`certchi` with the members' words, K = 342/450;
   ≈ 15 h of C per box with the present code, so speed it up first: compute connectors once per u, skip the direct
   scan where a cheap lower bound exceeds 34), or prove that every (i)-coset in a box is the base point (k = 0) of
   some orbit in the box (all 581 hits so far are). Then the members' (i)-cosets are the 4 core cosets and Corollary
   C′ gives an explicit \|t\| bound.
2. **Uniform no-triple criterion.** Lemma T + Lemma P decide "no alternating triple anywhere in the funnel" from the
   runs of εw alone (finite search); prove the clean sufficient condition "every x/Y- and X/y-stretch of εw has < 7
   pure runs, or …" and apply it to the rest of the E562 family; formalize the run-level bookkeeping in Lean.
3. **Questions 2/3 (profinite).** With Corollary C′ complete for both members (non-effectively), the next obstruction
   on this line is profinite: Δ = 1 members killing PSL(2, q) quotients that separate w′; decide gTg⁻¹ = t^{±1};
   Conjecture MC.
