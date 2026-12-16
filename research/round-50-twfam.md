# Round 50, track `twfam`: w658's slice-0 boxes certified in full (its torus partners are exactly T and t), Proposition PQ (the exact length of every inversion-funnel coset; slice 0 excluded without boxes for all three words), the type II family as a positive pair orbit with exact folding, and the two homology types of members

**No disproof is claimed, and E562 is not eliminated.** This round finishes the certification of R40's 658-letter
witness w658: its slice-0 boxes for P = 5 (531 ≤ n ≤ 1590) and P = 7 (n ≤ 1572) have no hit. Its (i)-cosets are therefore
exactly the four member classes for P = 5 and there is none for P = 7, its torus partners are exactly T and t, and t
is separated from T^{±1} in G_{w658} by R40's degree-10 action. So w658, like m344 and m504 in R48–R49, gives no element of
Ŝ(E562) ∖ D (§1). On the theory side, **Proposition PQ** gives the exact Ḡ_P-length of every coset of the inversion
funnel (spines, slice 0 and slices k ≥ 1 together): ‖ρ̄ψ(w)‖ = 2(|U| − s(U)) unless U has a *zero chain*. An exhaustive
automaton (R47's stretch dynamics) decides which chain lengths occur. With it, **slice 0 of the inversion funnel is
excluded without boxes for all three words (m344, m504, w658) and both P**. This is the part that so far needed the
long boxes. In five of the six cases no zero chain is reachable in slice 0. In the sixth (m344, P = 5) at most one
occurs, and it costs exactly 4. By Proposition PQ alone the whole funnel is excluded in three cases (w658 and m504 at
P = 5, m344 at P = 7). In the other three, zero chains do occur outside slice 0 (on spines, already covered by
R47–R49's lemmas), and there a uniform cascade bound is open (§2). Proposition B′'s type II family is a positive pair
orbit in Ḡ_P² (§3). It **folds exactly**: values along a tail are 2-periodic whenever the twisting element is elliptic.
This explains R49's recurring minima, and it is the precise reason why "minimised at the end points" cannot be proved
by growth along the Stern–Brocot tree. Members of W_t come in two homology types, ab w = ±(7, 3) (all known members)
and ±(3, 1). An explicit type B member of length 1342 is given, but none was shortened or run through the pipeline (§4).

Labels: **Lean** (theorem name) / **proved** / **computed** (reproduction command + independent check) /
**conjectured** / **heuristic** / **external** / **open**.

## 0. Results

| # | Claim | Status |
|---|---|---|
| 1 | **w658, P = 5, slice 0, 531 ≤ n ≤ 1590** (K = 510; two segments): 657,492 orbits, all certified for all k ∈ ℤ (NOCERT 0, no elliptic orbit), 5,917,428 window values, **every one separated from ρ̄₅(c₅)^{±1} by an explicit permutation action** (0 direct evaluations), **0 hits**, in-run self-checks 328, 0 failures. With R49's n ≤ 530 (372 hits, all at base points, four member classes), the P = 5 slice-0 box is certified in full. | **computed** (`round49_twfam_pcert.c`, 624 s + 1416 s; `results/round50_twfam_cert_w658_p5_boxchi_*.txt.gz`); independent Python re-check of samples (§1.2) |
| 2 | **w658, P = 7, slice 0, n ≤ 1572** (K = 504; three segments): 964,372 orbits (1,114 of them elliptic), all certified for all k ∈ ℤ (NOCERT 0), 8,686,634 window values, **every one separated from ρ̄₇(c₇)^{±1} by an explicit permutation action** (0 direct evaluations), **0 hits**, in-run self-checks 479, 0 failures. With R49's {1,2}- and {2,3}-boxes (0 hits) every P = 7 box of w658 is certified in full. (Slice 0 is now also excluded by Corollary #6(a), so these segments are an independent check.) | **computed** (`round49_twfam_pcert.c -P7`; `results/round50_twfam_cert_w658_p7_boxchi_*.txt.gz`); Python re-check of samples of all three segments (§1.2) |
| 3 | **Status of w658.** Its (i)-cosets are exactly the four member classes Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0) for P = 5 (all of type I), and there is none for P = 7. So its torus partners (T(2,5)- and T(2,7)-type) are exactly T and t, and R40's degree-10 action separates t from T^{±1} in G_{w658}. **w658 gives no element of Ŝ(E562) ∖ D.** | **computed** + **proved**. Conditional, like R49 Theorem 1, on exact finite computations and the transferred R45–R49 reductions. Certificate `certificates/round40_twcase_witness_famsep.txt` re-checked this round (§1.3) |
| 4 | **Proposition PQ (exact length of the inversion funnel).** P = 2m + 1, p = a^m b, q = a^{m+1} b. For every positive automorphism Ψ = ι_top∘S (S ∈ {L, R}*: spines, slice 0 and slices k ≥ 1), every ordering ε and U = Ψ(εw) cyclically reduced in F(p, q): ‖U(p, q)‖ = 2(\|U\| − s(U)) **iff no chain of U has length ≡ 0 mod P**, and it is strictly smaller otherwise. A *chain* is the last letter of a sign-run of length ≥ 2, the following c ≥ 0 one-letter sign-runs, and the first letter of the next run of length ≥ 2 (length ℓ = c + 2). | **proved** (§2.1). Letter-level core **Lean** (`segment_table`, `omega_sign_change`, `chain_weight`, `chain_sum`, `succ_eq_neg`, `chain_zero_iff`, `inrun_nonzero` in `Round50/TwFamPQ.lean`). Validated on 1,300 random funnel words (m344, m504, w658; P = 5, 7): formula exact in all 1,276 without a zero chain, 0 mismatches, all 24 with a zero chain strictly below |
| 5 | **Chains come from stretches; the exact list of chain lengths.** One-letter runs of U come exactly from the pure runs xx, Y (x/Y-stretches) and y, XX (y/X-stretches) of Û = S(εw). x and X vanish and merge their neighbours into long runs. By R47 Lemma P, the chain lengths of all funnel words are decided by a finite automaton. Over **all** S ∈ {L, R}* and all 8 orderings the chain lengths (c ≥ 1) are: m344 {3, 4} (sign-preserving orderings) and {3, 4, 5, 6} (mixed); m504 {3, 4} and {3, 6, 7}; w658 {3} and {3, 6, 7}. | **computed**, exhaustive: 1,004 / 1,396 / 1,188 abstract states (`round50_twfam_pq.py chainfsm`); concrete check on 900 random funnel words, every chain length predicted, 0 unpredicted (`chaincheck`) |
| 6 | **Corollary (slice 0 without boxes).** (a) In slice 0 (outermost map L) the reachable chain lengths are {3} for w658 and m504 and {3, 4, 5} for m344. So slice 0 has no zero chain, except for m344 at P = 5. There exactly two abstract states (orderings y,X and Y,x, one window each, realised by S = L) carry one zero chain each, flanked by two negative runs. The cascade then stops after one step (flank letters p⁻¹, p⁻¹: merged segment −2m ≠ 0), so the deficit is exactly 4. Hence **every slice-0 coset of m344, m504 and w658, for P = 5 and P = 7, has ‖ρ̄_Pψ(w)‖ ≥ 2(n − s*) − 4 ≥ 468 > 34**, and no slice-0 box is needed. The boxes of R47–R49 and #1, #2 are now independent checks. (b) For w658 and m504 at P = 5 and m344 at P = 7 no zero chain is reachable anywhere in the funnel. There every inversion-funnel coset (spines and all slices) has ‖·‖ = 2(\|U\| − s(U)) ≥ 2(n − s*) = 988, 720 resp. 472. For the 4 sign-preserving orderings the exact formula holds in all six (word, P) cases for a simpler reason: the trivial bound ℓ ≤ (longest stretch of εw) + 2 ≤ 4 (longest stretches 2, 2, 1). | **proved** from #4, #5, the slice-0 automaton (**computed**, exhaustive: `chainfsm0`, `slice0zero`; concrete: 600 random slice-0 words with 0 zero chains and 0 mismatches, and for m344's two mixed orderings all 2 × 255 slice-0 words with \|S′\| ≤ 7 plus 200 longer ones, where the only zero chains occur at S = L, deficit exactly 4), R46 Lemma S(a) (s non-increasing) and Whitehead-minimality of w |
| 7 | **Where Proposition PQ stops.** Outside slice 0, zero chains are reachable for m344 at P = 5 (ℓ = 5, e.g. spines S = ∅, R) and for m504 and w658 at P = 7 (ℓ = 7, e.g. the spine S = R), only in the mixed orderings. A zero chain whose two flanks have equal outer weight (both negative, or both pure positive) costs exactly 4. Flanked by mixed positive runs, the cancellation can cascade through letters of alternating weight (pattern …y^n x \| x x y^n…; observed deficits 8, 12, 44). A uniform cascade bound is **open**. These cosets (spines, slices k ≥ 1) are covered anyway by R47–R49 (Lemma G*, Propositions 3 and A). | **proved** (cascade rule, §2.4) / **computed** (`round50_twfam_pq.py pq`) / **open** |
| 8 | **The type II family as a positive pair orbit.** In the frame basis (p, q) = (xxy, xxxyxxy) (slopes 2, 5/2) put W = w(p, q)-coordinates (ab W = (−1, −1)) and W′ = W(X, y). The values of Proposition B′'s family at the node with Stern–Brocot path f = f₁…f_n are ‖W′(T_{f₁}⋯T_{f_n}T_R(a^e, a^k b))‖, where e = ±1, k ∈ ℤ/P, T_L(g, h) = (g, gh) and T_R(g, h) = (hg, h). Equivalently V_{fL} = V_f(x, Xy), V_{fR} = V_f(xY, y), V_∅ = W, value ‖V_{fR}(a^e, a^k b)‖. | **proved** (§3.1); the three parametrisations (R49's, the recursion, the pair orbit) give identical value multisets on all 43 nodes and 10 end points tested (m344 P = 5 depth 4; m344 P = 7, m504 P = 5, w658 P = 5, 7 depth 3), 0 disagreements |
| 9 | **Folding lemma.** If the twisting element is elliptic the values are exactly 2-periodic along the tail: value(f R^{j+2}; e, 0) = value(f R^j; e, 0) (h = b is an involution) and value(f L^{j+2}; e, −e) = value(f L^j; e, −e) (g = a^{−e} b a^{e} is an involution). So every minimum recurs at arbitrarily large Stern–Brocot depth. This is R49's "2-periodic towards an end point", and it is why a growth bound along the tree must fail. Off the elliptic twists the values grow (strictly from the second step, linearly in all tests). | **proved** (folding) / **computed** (growth: 32 tails of m344 P = 5 and w658 P = 7, 32 of 32 strictly increasing from j = 2) |
| 10 | **Type II exclusion for the whole family.** "Minimised at the end points" is **open**. The reduction is precise: by #9 it suffices to show growth along every tail whose twisting element is loxodromic, i.e. a tree-uniform version of R47's Lemma G*, which pcert applies orbit by orbit. Minima over internal nodes to depth 3–4: 182 (m344, P = 5: folded copies of the end-point value), 370 (m344, P = 7), 302 (m504, P = 5), 474 resp. 714 (w658, P = 5 resp. 7). At the end points (R49) the minima are 182/182, 250/258 and 270/270. No hit. | **open** / **computed** |
| 11 | **Two homology types of members.** ab w ∈ ±ab(c) + ℤ ab T and ab w ∈ ±ab(d) + ℤ ab t (det(ab T, ab t) = −1) has exactly the solutions ab w = ±(7, 3) (type A: w ≡ c^{±1}, d^{±1} with equal signs; all known members) and ±(3, 1) (type B: opposite signs). For type B the frame is v = (3, 1), d₀ = (2, 1), B₀ = [2, 3, ∞] ∋ ∞. So the identity coset (always an (i)-coset for P = 5) is of **type II**, and Lemma B's base-point shortcut misses it. | **proved**; **Lean** (`homology_typeA`, `homology_typeB`, `typeB_frame`); **computed** (`round50_twfam_pq.py homology`) |
| 12 | **An explicit type B member.** From R41's sections a, b ∈ N₂ (a ≡ x, b ≡ y mod N₁) and c′ = x a⁻¹, d′ = y b⁻¹ ∈ N₁: u_B = c(a, b)·d(c′, d′)⁻¹ ∈ W_t. It is cyclically reduced and Whitehead-minimal of length 1342, ab u_B = (3, 1), and passes R41's independent key check (u_B ∈ C₅, φ(u_B) ∈ C₅). The type A word c(a, b)·d(c′, d′) has length 1344 and ab (−7, −3). | **proved** (membership by construction) / **computed** (`experiments/round50_twfam_typeB.py`). Shortening it and running the pipeline: **open** |

## 1. w658, exactly

### 1.1 The remaining slice-0 segments

Parameters as in R49 §2.4 (s* = 164: K₅ = 18 + 3s* = 510 with slice 0 n ≤ 3(K₅ + 20) = 1590, K₇ = 12 + 3s* = 504 with
n ≤ 1572). The program is R49's `round49_twfam_pcert.c`, unchanged, with frame words yyyX, YxYYYxYYY. Segments run
one at a time, each under `nice -n 10`, `ulimit -v 3000000` and a 90-minute timeout:

| box | n | orbits | elliptic | NOCERT | window values | separated by Q0/Q1/Q2/Q3/Q4 | direct | max k₀ | hits | time |
|---|---|---|---|---|---|---|---|---|---|---|
| P = 5 slice 0 | 531–1060 | 328,672 | 0 | 0 | 2,958,048 | 2,868,418 / 89,304 / 309 / 17 / 0 | 0 | 5 | **0** | 624 s |
| P = 5 slice 0 | 1061–1590 | 328,820 | 0 | 0 | 2,959,380 | 2,867,644 / 91,417 / 297 / 10 / 12 | 0 | 5 | **0** | 1416 s |
| P = 7 slice 0 | 0–524 | 321,816 | 1,114 | 0 | 2,903,630 | 2,729,115 / 174,090 / 355 / 69 / 1 | 0 | 7 | **0** | 553 s |
| P = 7 slice 0 | 525–1048 | 321,076 | 0 | 0 | 2,889,684 | 2,712,367 / 176,812 / 430 / 75 / 0 | 0 | 5 | **0** | 934 s |
| P = 7 slice 0 | 1049–1572 | 321,480 | 0 | 0 | 2,893,320 | 2,716,629 / 176,216 / 411 / 64 / 0 | 0 | 5 | **0** | 1255 s |

Self-checks inside the program (the Christoffel factorisation identity and the in-run orbit checks): 164 + 164 + 159 + 160 + 160
orbits, 0 failures. Together with R49 (P = 5 {1,2}-box: 462 hits; P = 5 slice 0, n ≤ 530: 372 hits; P = 7 {1,2}- and
{2,3}-boxes: 0 hits; all hits at base points in the four member classes), **all five funnel boxes of w658 are now
certified in full for all k ∈ ℤ**.

### 1.2 Independent re-check

R48's Python checker (`round48_twfam_pycheck.py`, on w658 rotated by one letter, whose w′ is cyclically reduced; see R49)
was run on the P = 5 segments, and `round49_twfam_pycheck7.py` on the P = 7 segments. They sample random orbits (30
with ‖g‖ ≤ 300 for P = 7, n ≤ 524. For the large-n segments ‖g‖ ≈ 2n ≥ 1000: 4 random orbits each with ‖g‖ ≤ 3300 for
P = 5; for P = 7, where one Python evaluation of such an orbit takes minutes, 2 resp. 1 random orbits with ‖g‖ ≤ 1080
resp. 2120, i.e. from the low-n end of the segment, under a 540 s timeout, retried once with 1800 s)
and recompute everything with the R46/R47 Python code: the basis, the cyclic reduction, the Lemma G* thresholds (by a
different margin rule), every window value (by re-checking the quotient permutations or by exact evaluation), and the
hit set. These are samples, not a second full certification.

Result (`bash experiments/round50_twfam_run.sh WD py658`, also in `results/round50_twfam_w658.txt`):

    # pycheck7 w658.txt p7_w658_boxchi_0_524.txt: 321816 G lines (C hits 0); header: 5 actions of Z/7*Z/2 re-verified; re-checked in Python (||g|| <= 300): 0 orbits with hits + 30 random orbits (30 loxodromic, 0 elliptic), Python Lemma G* windows max k0 6, 360 window k-values all evaluated exactly; mismatches 0
    # pycheck w658(rotated by 1) p5_w658_boxchi_531_1060 p5_w658_boxchi_531_1060.txt: 328672 G lines; re-checked in Python (||g|| <= 3300): 0 orbits with hits + 4 random others (4 loxodromic, 0 elliptic); window k-values separated by a quotient 48, evaluated directly 0; mismatches 0
    # pycheck w658(rotated by 1) p5_w658_boxchi_1061_1590 p5_w658_boxchi_1061_1590.txt: 328820 G lines; re-checked in Python (||g|| <= 3300): 0 orbits with hits + 4 random others (4 loxodromic, 0 elliptic); window k-values separated by a quotient 48, evaluated directly 0; mismatches 0
    # pycheck7 w658.txt p7_w658_boxchi_525_1048.txt: 321076 G lines (C hits 0); header: 5 actions of Z/7*Z/2 re-verified; re-checked in Python (||g|| <= 1080): 0 orbits with hits + 2 random orbits (2 loxodromic, 0 elliptic), Python Lemma G* windows max k0 6, 24 window k-values all evaluated exactly; mismatches 0

For the P = 7 segment 1049–1572 a 1-orbit sample with ‖g‖ ≤ 2120 did not finish within 540 s; a second attempt
with an 1800 s timeout gave:

    # pycheck7 w658.txt p7_w658_boxchi_1049_1572.txt: 321480 G lines (C hits 0); header: 5 actions of Z/7*Z/2 re-verified; re-checked in Python (||g|| <= 2120): 0 orbits with hits + 1 random orbits (1 loxodromic, 0 elliptic), Python Lemma G* windows max k0 6, 12 window k-values all evaluated exactly; mismatches 0

### 1.3 Status (answer to question 1)

* **(i)-cosets of w658.** P = 5: exactly Γ·I, Γ·diag(−1, 1), Γ·(2, 1; 1, 0), Γ·(−2, −1; −1, 0), all of type I (B(C)
  inside the free side). The core (R49), the spines (Lemma G*, R49), the slices k ≥ 1 (Propositions 3 and A, R49) and
  the five boxes (R49 and #1, #2) leave no other coset. P = 7: none (core, spines and slices k ≥ 1 by R49, boxes by R49
  and #2). The slice-0 cosets (P = 5 and P = 7) are excluded a second time, independently of the boxes, by
  Corollary #6(a).
* **Torus partners.** By R38's partner definition and R48 §3.2, a T(2,P)-partner of w658 comes from an (i)-coset for
  P. So the partners are exactly T = x⁵y² and t = XYYYXyy, exactly as for m344 and m504.
* **Partner pairs and separation.** The only candidate pair is (T, t). R40's certificate
  `certificates/round40_twcase_witness_famsep.txt` (degree 10; its relator is w658 up to rotation) separates t from
  T^{±1} in G_{w658}. Re-run this round: `round36_coord_sepcheck.py` (1 PERM OK, ALL OK), `round39_kadj_permcheck.py --order` (lines OK 1, FAIL 0; |⟨x, y⟩| = 320).
* **Conclusion.** w658 gives **no element of Ŝ(E562) ∖ D**. This is computed + proved, conditional (like R49 Theorem 1)
  on the exact finite computations and on the R45–R49 reductions transferred to w658. The open item of R49 ("type II
  (i)-cosets in the uncertified parts of the slice-0 boxes") is closed: there are none.

## 2. Proposition PQ: the exact length of the inversion funnel

### 2.1 Statement and proof

The inversion funnel of R45 ({2, 5/2} for P = 5, {3, 7/2} for P = 7) consists of the cosets of ψ = ι_top∘S∘ε, where
ε is one of the 8 orderings, S ∈ {L, R}* with L = (x, yx) and R = (yx, y), and ι_top = (x ↦ p, y ↦ qp). Slice k is
ι_top∘R^k∘L∘S′ (x ↦ (qp)^k p, y ↦ (qp)^{k+1} p: R46's W_k), and the spines are ι_top∘R^k. Here ρ̄ = ρ̄_P, p = a^m b,
q = a^{m+1} b, P = 2m + 1, g = qp (R49's `G_P`). So ρ̄ψ(w) = U(p, q) with U = ι_top(Û), Û = Φ_S(εw), cyclically
reduced in F(p, q).

*Letters.* Since m + 1 ≡ −m (mod P): p = a^m b, q = a^{−m} b, p⁻¹ = b a^{−m}, q⁻¹ = b a^{m}. Give each letter the
weight ω(p) = ω(q⁻¹) = +1, ω(q) = ω(p⁻¹) = −1. A positive letter carries m·ω on the left of its b, a negative letter on
the right. So in the cyclic word U(p, q) = ∏ b a^{σ_i}, the segment between the b's of consecutive letters u v is
(**Lean** `segment_table`)

  σ = 0 (u positive, v negative), m ω(v) (both positive), m ω(u) (both negative), m(ω(u) + ω(v)) = ±2m (u negative, v positive).

Across a sign change the weights agree: ω(u) = ω(v) whenever u, v are reduced and of opposite signs (**Lean**
`omega_sign_change`). Hence all letters of a chain have the same weight and a chain of ℓ letters has total weight ±ℓ
(**Lean** `chain_weight`, `chain_sum`).

*Reduction.* In ℤ/P ∗ ℤ/2 a cyclic word ∏ b a^{σ_i} with all σ_i ≢ 0 is cyclically reduced, of length 2·#b. If some
σ_i = 0, the two b's around it cancel and the neighbouring segments merge. The zero segments of U(p, q) are exactly
the s(U)/2 (+,−) junctions. Cancel all of them. Every letter at a (+,−) junction loses its b: the last letter of each
positive run and the first letter of each negative run. |U| − s(U) b's remain. The segment between two consecutive
remaining b's is then either an in-run segment (±m; never 0, **Lean** `inrun_nonzero`), or a (−,+) segment (±2m, never
0), or a *chain segment*: the merge of all segments from the last remaining b of one long run to the first remaining b
of the next. Its exponent is m times the total weight of exactly the ℓ letters of the chain (the last letter of the run
before, the one-letter runs, and the first letter of the run after), so it is ±mℓ. It vanishes iff P ∣ mℓ iff P ∣ ℓ,
because gcd(m, 2m + 1) = 1 (**Lean** `chain_zero_iff`). If no chain has P ∣ ℓ, the word after the first round is
reduced, of length 2(|U| − s(U)). If some chain has P ∣ ℓ, a further cancellation happens and the length drops
strictly. ∎

(If every sign-run has length 1, U(p, q) is a power of a and elliptic. That never happens here, because |U| ≫ s(U).)

*Validation* (**computed**, `round50_twfam_pq.py pq`, `results/round50_twfam_pq.txt`): 1,300 random funnel words
(m344: 400 at P = 5, 300 at P = 7; m504 and w658: 150 at each P; random orderings, spines, slices 0 and k ≥ 1). The
exact length was computed independently as ρ̄(Û) evaluated at (p, qp). The formula is exact in all 1,276 cases without
a zero chain (0 mismatches), and all 24 cases with a zero chain lie strictly below it.

### 2.2 Chains come from stretches

ι_top maps x ↦ p, y ↦ qp, X ↦ p⁻¹, Y ↦ p⁻¹q⁻¹. In Û, cancellation happens only at the junctions x·Y and y·X, one
letter p on each side. So a positive run R of Û has U-length #x + 2#y − 1, and a negative run #X + 2#Y − 1. A run has
U-length 1 iff it is xx, y, XX or Y (pure). It has U-length 0 iff it is x or X; it then vanishes, and its two
neighbours (which contain Y resp. y) merge into a run of U-length ≥ 2. Mixed runs have U-length ≥ 2. So consecutive
one-letter runs of U come from consecutive pure runs of Û, all xx/Y (an x/Y-stretch) or all y/XX (a y/X-stretch). The
y/X-stretches of Û are the x/Y-stretches of Û⁻¹ = Φ_S((εw)⁻¹), with the same two one-letter types xx, Y and the same
vanishing type x. By R47 Lemma P (pure runs never lengthen, mixed runs stay mixed and keep their end letters,
stretches evolve independently and never gain runs) the stretch states reachable under all S form a finite set, which
R47's abstract step `a_step` enumerates exactly. `chainfsm` enumerates them all (1,004 / 1,396 / 1,188 states for
m344 / m504 / w658, both sides, 8 orderings) and reads off every maximal block of one-letter runs. The result is
claim #5, confirmed on concrete words (`chaincheck`: 900 random (ε, S) with |S| ≤ 8, every observed chain length in the
predicted set).

Trivial bound: ℓ ≤ (longest stretch of εw) + 2. For the sign-preserving orderings the longest stretch is ≤ 2 (R47, R49),
so ℓ ≤ 4 < 5 ≤ P.

### 2.3 Consequences (claim #6)

For w658 and m504 at P = 5 and m344 at P = 7, no chain length ≡ 0 mod P is reachable (lengths {3, 6, 7}, {3, 4, 6, 7},
{3, 4, 5, 6}). For every inversion-funnel coset, ‖ρ̄ψ(w)‖ = 2(|U| − s(U)). Further |U| ≥ n = |w| (U lies in the
Aut-orbit of the Whitehead-minimal w), and s(U) ≤ s(Û) ≤ s(εw) ≤ s* (positive maps do not increase s; R46 Lemma
S(a)). So ‖ρ̄ψ(w)‖ ≥ 2(n − s*) = 2(658 − 164) = 988, 2(504 − 144) = 720 and 2(344 − 108) = 472. These exceed the
targets 34 (P = 5) and 22 (P = 7), so no inversion-funnel coset is an (i)-coset. This covers slice 0, which until now
needed the boxes. Smallest values seen in the samples: 1282 (w658), 814 (m504), 582 (m344).

*Slice 0 for all six cases (claim #6(a)).* Slice 0 is Û = L(S′(εw)): its stretch states are the L-images of the
reachable states. `chainfsm0` reads their chains: only ℓ = 3 for w658 and m504, and ℓ ∈ {3, 4, 5} for m344 (slices 1
and 2: ℓ ≤ 3). So slice 0 has no zero chain except m344 at P = 5. `slice0zero` lists all of those: two states, in the
orderings y,X (window 12 of εw) and Y,x (window 11 of (εw)⁻¹), each with one zero chain flanked by two mixed negative
runs that start and end with Y. A negative flank always has p⁻¹ as its next letter inwards. Before the chain this is
the first letter of the last Y's image p⁻¹q⁻¹; after the chain it is the first letter of the image of the run's second
letter, since X ↦ p⁻¹ and Y ↦ p⁻¹q⁻¹. So the merged segment after the first cancellation is m(−1 − 1) = −2m ≠ 0, and
the deficit is exactly 4. Every slice-0 word of m344 therefore has length ≥ 2(n − s*) − 4 = 468. Concretely, among all
slice-0 words of the two orderings with |S′| ≤ 7 and 200 longer ones, the zero chain occurs only at S = L (exact length
760 = formula − 4). Since slices k ≥ 1 and the spines are excluded by R47–R49 (Propositions 3 and A, Lemmas N, N′,
G*), **the inversion funnel of each of m344, m504, w658 has no (i)-coset for P = 5 and P = 7, and the proof uses no
box**. The remaining boxes of the pipeline are those of the full funnels ({1,2} for P = 5; {1,2} and {2,3} for
P = 7).

### 2.4 Zero chains: exactly where it stops (claim #7)

Outside slice 0, zero chains are reachable for m344 at P = 5 (ℓ = 5: three one-letter runs) and for m504 and w658 at
P = 7 (ℓ = 7), always in the mixed orderings. Since ℓ is odd, the runs A before and B after the chain have the same sign. After the
chain segment vanishes, the two flanking remaining b's cancel and the merged segment is (segment before A's last
remaining b) + (segment after B's first remaining b) = m(ω + ω′), with ω, ω′ the weights of the next letters inwards.

* If A and B are pure (x^a, a ≥ 3, or Y^b, b ≥ 2), both weights are equal (+1, +1 for p p; −1, −1 for p⁻¹ p⁻¹). The
  merged segment is ±2m ≠ 0 and the cascade stops: **deficit exactly 4** (proved).
* If A or B is a mixed run, the cascade continues as long as the weights read outwards from the chain are opposite. For
  example, A ending in y^n x (letters read backwards p, q, p, q, …) and B starting with x x y^n (p, p, q, p, q, …)
  cancel pairwise. The mixed runs are abstracted in the automaton, so their inner letters are not tracked there.

Observed (random samples): deficits 4, 8, 12 for m344 at P = 5 (exact lengths 760, 590, 1022), 8 for m504 at P = 7
(1598) and **44** (an 11-step cascade) for w658 at P = 7 on the spine S = R (2050). All of these are far above the
targets, but a uniform cascade bound is **open**. These words are spines or slices k ≥ 1, already excluded by R47–R49
(Lemma G*, Propositions 3 and A), so nothing depends on the bound here. It matters for a box-free pipeline in general.

## 3. The type II family (question 2)

### 3.1 Frame basis and positive pair orbit (claim #8)

For v = ab w = (−7, −3), B₀ = [d₀, v, v − d₀] = slopes [2, 7/3, 5/2]. Every primitive c(r) with r ∈ B₀ is a positive
word in p = c(2) = xxy and q = c(5/2) = xxxyxxy. Write β = (x ↦ p, y ↦ q) and W = β⁻¹(w) (|W| = 1128, ab W = (−1, −1)
for m344). The node with Stern–Brocot path f (from the root v; L towards d₀, R towards v − d₀) has parents
(c(l), c(r)) = Φ_f(x, y), with Φ_{fL} = Φ_f∘λ, Φ_{fR} = Φ_f∘ρ, λ = (x, xy), ρ = (xy, y). The automorphism α = β∘Φ_{fR}
has α(x) = c(node). So R49's family value at the node is ‖(Φ_{fR}⁻¹W)(a^e, a^k b)‖ (e = ±1, k ∈ ℤ/P), which gives the
recursion V_{fL} = λ⁻¹V_f = V_f(x, Xy), V_{fR} = V_f(xY, y). Now λ⁻¹ = ι_x λ ι_x and ρ⁻¹ = ι_x ρ′ ι_x, with ι_x = (X, y)
and ρ′ = (yx, y). So V_f = ι_x Π_f ι_x(W) with Π_f a **positive** automorphism, and evaluation turns composition
around:

  value(f; e, k) = ‖W′(T_{f₁} ∘ ⋯ ∘ T_{f_n} ∘ T_R (a^e, a^k b))‖,  W′ = W(X, y),  T_L(g, h) = (g, gh),  T_R(g, h) = (hg, h).

So the type II family is W′ evaluated on the orbit of the 2P base pairs under the free monoid ⟨T_L, T_R⟩. Since
(a^e, a^k b) = T_L^{ek}(a^e, b), the base pairs are themselves the T_L-orbit of the two standard pairs (a^{±1}, b)
(T_L^P acts trivially on them). So the family is the positive funnel of W′ at the cusp where x ↦ a^{±1} and y ↦ b,
an involution: values ‖ρ̄(ε Π W′)‖, ε ∈ {id, ι_x}, Π a positive automorphism (λ = (x, xy), ρ′ = (yx, y)) whose last
factor applied to the pair is T_R after a power of T_L. Like R45's {1,2}-funnel, which also has an involution at
the cusp, it is not covered by Proposition PQ: y² ↦ b² = 1 collapses. It is the
exact analogue of the inversion funnel, which is w evaluated on the orbit of (p, q) under positive maps. (For P = 5 the
arc B₀ is the inversion-funnel interval itself; heuristically, the type II family is the family of inverses of the
funnel automorphisms. This is not used.)
(All three parametrisations agree on 43 nodes + 10 end points, **computed**.)

### 3.2 Folding (claim #9)

T_R²(g, b) = (b²g, b) = (g, b), and T_R(a^e, a^{−e}b) = (a^{−e} b a^{e}, a^{−e} b), whose first entry is an involution,
so T_L² fixes it. Hence value(f R^{j+2}; e, 0) = value(f R^j; e, 0) and value(f L^{j+2}; e, −e) = value(f L^j; e, −e)
for all f and j ≥ 0 (**proved**). In coset language, the twist about an element mapped to an involution has order 2 on
the coset. Example (m344, P = 5, k = 0 on R-tails from the root): 968, 710, 968, 710, …; from f = LLR on L-tails with
k = −e: 182, 2690, 182, 2690, …, so the end-point minimum 182 recurs at every depth. Other k: (e, 1) on R-tails from
the root gives 2120, 3534, 4948, 6362, … (+1414 per step). In all 32 tested tails (m344 P = 5, w658 P = 7) these grow
strictly from j = 2 on.

### 3.3 Where the end-point claim fails, and what would prove it (claim #10)

First the part of question 2 that is answered. Corollary #6, together with R47–R49's lemmas for the spines and the
slices k ≥ 1, excludes every coset of the inversion funnel, of type I or type II, by an argument, for all three words
and both P. So type II (i)-cosets can only sit in the core (finite, done in R49) or in the full funnels ({1,2};
{2,3}), whose boxes are certified (R48–R49). What follows concerns
an argument for Proposition B′'s family as a whole.

A Lemma N-type statement "the length grows with the Stern–Brocot depth" is **false**: by folding, the minimum recurs at
arbitrarily large depth. Counting letters cannot work either: the y-count F(V_f) of the nodes grows along R-tails while
the folded values stay bounded. So the collapses are unbounded (‖V(a^e, a^k b)‖ = 2F − 4·(collapses), with a collapse
at every segment between two y-letters whose x-exponent sum vanishes mod P after the k-shift). The correct reduction:
(i) fold (proved); (ii) on every tail whose twisting element is loxodromic, show monotone growth from the start of the
tail. (ii) is R47's Lemma G* (windows k ∈ [−k₀⁻, k₀⁺], outside of which the length is ≥ 2ℓ·#twisted blocks) made
uniform over the tree; pcert applies it orbit by orbit. A uniform (ii) would make the end points plus the folded
representatives a finite check. That is **open**. No hit exists in any explored family (minima above).

## 4. Members of W_t (question 3)

* **Homology types (claim #11).** With ab T = (5, 2), ab t = (−2, −1), ab c₅ = (−2, −1), ab d = μ(φ)⁻¹ab c₅ =
  (−1, 0), the two congruences have unique solutions (det = −1): ±(7, 3) for (c, d) and (c⁻¹, d⁻¹), and ±(3, 1) for
  (c, d⁻¹) and (c⁻¹, d). All of m344, m504, w658 and every R41 member are of type A. Every type A member shares (up to
  inversion) the frame (v, d₀) = ((−7, −3), (−2, −1)), the arc B₀ = [2, 5/2], R49's box parameters and this round's
  Proposition PQ / automaton. For type B, v = (3, 1) has Farey parents (2, 1) and (1, 0). So B₀ = [2, 3, ∞] contains
  ∞ = ab x, and the identity coset (an (i)-coset for P = 5 for every member, since ρ̄₅ factors through G₁) is of type
  II. A type B member's boxes are therefore not covered by base-point scans, and the frame-dependent parts of the
  pipeline (Prop B′'s arc, box geometry) must be redone.
* **An explicit type B member (claim #12).** u_B = c(a, b)·d(c′, d′)⁻¹ with R41's sections, length 1342, ab (3, 1),
  Whitehead-minimal, key check passed (`results/round50_twfam_typeB.txt`). Not shortened this round (out of time;
  `round41_twfam_shorten.c` with R41's insertables applies unchanged) and not run through the pipeline.
* **What remains for the whole family.** (a) Per member, the (i)-cosets are determined by a finite computation
  (core, spines, slices k ≥ 1 by R46–R49 lemmas, the inversion funnel by Proposition PQ plus the automaton where no zero
  chain is reachable, otherwise slice-0 boxes; the {1,2}- and {2,3}-funnels by boxes, since the naive analogue of PQ
  fails there: chains like xYx have exponent sum 0). Nothing yet bounds these uniformly over W_t. Members can have
  arbitrary stretches, hence arbitrary chain lengths and zero chains. (b) Per partner pair a separation is needed.
  R43's actions are not actions of G_{w658} (R49), R40's is, and no uniform separating quotient is known (R41
  Conjecture MB predicts none). (c) Type B members: nothing is computed yet. So the route "a member with a new
  (i)-coset whose partner pair no quotient separates" is untested beyond the three type A words m344, m504 and w658,
  all of which are closed.

## 5. Limits

* Claims #1–#3 rest on R49's C certifier (validated in R49 by a byte-identical P = 5 regression and a P = 7 positive
  control) and on R45–R49's reductions transferred to w658. The Python re-checks are sampled, not exhaustive.
* Proposition PQ is proved by hand, with the letter-level core in Lean. Claim #5 is an exhaustive finite computation
  built on R47's abstract step, which R47 validated on 5,426 random (word, letter) pairs. The bounds ℓ ≤ stretch + 2 and
  "no new runs" are R47's Lemma P.
* The type II analysis (claims #8–#10) is structural. It proves no exclusion; the end-point claim stays open.
* Claim #12 shows that a type B member exists. Its (i)-cosets are not computed.

## 6. Leads for Round 51

1. **A box-free pipeline.** The slice-0 boxes are now replaced by Proposition PQ and the automaton (seconds instead
   of about 1.5 h per word). The remaining boxes are those of the full funnels ({1,2} for P = 5; {1,2}, {2,3} for
   P = 7), where the cusp element is an involution (y² ↦ 1, chains like xYx vanish). A weight calculus for these
   funnels, with the folding of §3.2 built in and an automaton over stretch states, would remove all boxes. Then a
   member is decided in seconds, and the whole of W_t (whose members have arbitrary stretches) becomes accessible
   member by member. A cascade bound that tracks the outer letters of mixed flanks would also let PQ cover the spines.
2. **Uniform Lemma G* on the folded type II tree** (§3.3). Fold, then prove growth on loxodromic tails. This turns
   type II exclusion into the end points plus finitely many folded nodes, for every type A member at once.
3. **Type B.** Shorten u_B (R41's shortener) and redo the frame-dependent part of the pipeline for v = (3, 1), where
   the identity coset is of type II. This is the first member whose (i)-coset structure can differ from the four
   classes of type A.

## 7. Reproduction

    bash experiments/round50_twfam_run.sh WD boxes658   # w658 slice-0 segments (P = 5: 2, P = 7: 3; ~10-25 min each)
    bash experiments/round50_twfam_run.sh WD py658      # Python re-checks of samples of every new segment
    bash experiments/round50_twfam_run.sh WD pq         # Proposition PQ, chain automaton, type II family, homology (a few minutes)
    bash experiments/round50_twfam_run.sh WD lean       # lake env lean ACResearch/Round50/TwFamPQ.lean
    python3 experiments/round50_twfam_typeB.py           # the explicit type A and type B members from R41's sections
    python3 experiments/round36_coord_sepcheck.py certificates/round40_twcase_witness_famsep.txt
    python3 experiments/round39_kadj_permcheck.py certificates/round40_twcase_witness_famsep.txt --order

## 8. Files

* `research/round-50-twfam.md` — this report.
* `experiments/round50_twfam_run.sh` — driver (stages boxes658, py658, pq, lean).
* `experiments/round50_twfam_pq.py` — Proposition PQ check (`pq`), chain automaton (`chainfsm`, `chainfsm0`,
  `slice0zero`, `slice0words`, `chaincheck`), type II family in the frame basis (`typeII`, `tail`), homology types.
* `experiments/round50_twfam_typeB.py` — explicit type A / type B members from R41's sections.
* `results/round50_twfam_pq.txt` — outputs of the Proposition PQ / automaton / type II / homology runs.
* `results/round50_twfam_w658.txt` — summaries of the five new segments, Python re-checks, separation re-checks.
* `results/round50_twfam_typeB.txt` — u_B and its checks.
* `results/round50_twfam_cert_w658_p5_boxchi_531_1060.txt.gz`, `…_1061_1590.txt.gz`,
  `results/round50_twfam_cert_w658_p7_boxchi_0_524.txt.gz`, `…_525_1048.txt.gz`, `…_1049_1572.txt.gz` — the full
  certifier outputs (orbit lines, quotient headers, summaries).
* `lean/ACResearch/Round50/TwFamPQ.lean` — Lean core of Proposition PQ and of the homology types (no sorry, no
  native_decide; `#print axioms`: only propext, Classical.choice, Quot.sound; output in
  `results/round50_twfam_lean_axioms.txt`).
