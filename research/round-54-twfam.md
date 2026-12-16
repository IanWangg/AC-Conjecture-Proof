# Round 54 — twfam: explicit members for the new third partners (an exact construction) and the open census survivors

**No disproof is claimed.** E562 is not eliminated. In every member built this round that was tested, the third partner
t₂, t and T are pairwise non-conjugate (up to inversion) in G_w, by explicit SL(2,p)/PSL(2,p) certificates.

Notation as in Rounds 52–53 (`research/round-53-twfam.md`). T = x⁵y², t = XYYYXyy, φ = (x ↦ yxx, y ↦ x), Ḡ₅ = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩,
ρ̄₅ = (x ↦ a, y ↦ b) (kills N_T), ρ̄₅φ = (x ↦ ba², y ↦ a) (kills N_t), C = ρ̄₅(c₅). A third partner (t₂, β, P′) of
w ∈ W_t means β(w) ∈ C_{P′}. Write N₃ = ⟨⟨t₂⟩⟩, d₂ = β⁻¹(c_{P′}), H₁ = ρ̄₅(N₃), H₂ = ρ̄₅φ(N₃) and K_i = [Ḡ₅, H_i].

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **An exact, search-free form of Theorem C's sufficiency proof.** Ḡ₅′ is free on c_s = [a^s, b] (s = 1..4), with an explicit rewriting (§1). The atoms are ĝ[n_s, m]ĝ⁻¹, where n_s ∈ N_T (side 2) or N_t (side 1) has exact image s ∈ {a, b} and m ∈ N₃. Their images lie in K_i ⊆ Ḡ₅′. Stallings folding over F(c₁..c₄) **with tag tracking** writes the correction h_i = π_i(w₀)⁻¹·(conjugate of C^{e_i}) as an explicit product of atoms. A tracked Nielsen reduction and a deduction over the Schreier generators shorten that product. This replaces Round 53's heuristic steering, which stalled. | **proved** (correctness of the folding invariant, §1) + **computed** (every output re-checked by three key implementations) |
| 2 | **Explicit members for five of the seven new third partners.** The first explicit member of **W_t ∩ C₇** (t₂ = XXXXXXXYY, identity frame) has 29,834 letters, type B. Further members: XXXXXXYXY (60,504, B), XXYXXYXXYXyXY (22,934, B), XYYXYYXyxyyxy (11,018, B), and XXXXYXXYXXYXXYXXY, one member per frame (43,840 / 45,466 / 34,720 / 35,374, all type A). The last is the case where Round 53's steering stalled at 23 against 17 b's. For each member, w ∈ C₅, φ(w) ∈ C₅ and β(w) ∈ C_{P′} hold for **all four frames** of the partner, under each of the three key implementations (Round 53 lib, R38 `fullkey`, R52 `check_keys`). | **computed**: `experiments/round54_twfam_many.py` + `round53_twfam_verify.py`; words in `certificates/round54_twfam_members.txt.gz` |
| 3 | **Decisive question 1, the elimination test: no elimination.** In every member of #2 that was tested (7 members, all five partners), t₂ ≁ T^{±1}, t₂ ≁ t^{±1} and t ≁ T^{±1} in G_w. The first separating primes for (t₂/T, t₂/t, t/T) are: XXXXXXXYY (13, 3, 3); XXXXXXYXY (11, 11, 11); XXYXXYXXYXyXY (7, 7, 7); XYYXYYXyxyyxy (7, 23, 7); XXXXYXXYXXYXXYXXY frame 0 (13, 13, 13) and frame 2 (11, 13, 11). | **computed**: 18 MAT lines in `certificates/round54_twfam_sep.txt`; `round36_coord_sepcheck.py` reports 12 MAT OK + 6 MAT OK, ALL OK |
| 4 | **Open survivor 1 decided: XXXXYXXYXXYXXYXXYXXYXXY (P′ = 7) has members.** Ḡ₅/H₂ ≅ C₂ (a hand proof is in §3), so both sides of Theorem C are automatic. An explicit member has 882,376 letters, type A, frame (y, YYx), and keys True under all three implementations for both frames. Its separation test was not completed (§7). | **proved** (§3) + **computed** (GAP: ⟨b⟩ has index 1 and ⟨a⟩ index 2; explicit member) |
| 5 | **Open survivor 2 decided: XXXYXXXYXXYXXYXXYXXYXXY (P′ = 5) has members** in both frames and all rows. Ḡ₅/H₂ has order 10 (⟨a⟩ has index 2, ⟨b⟩ index 5) with abelianisation C₂, so it is D₁₀ (Schur multiplier 0). Ḡ₅/H₁ = 1. In D₁₀ all reflections are conjugate, and C^{e₂} (17 b's) is a reflection, so Theorem C's condition reduces to b-parity, which the abelian data fix. No explicit member was built: the atoms at radius ≤ 2 do not generate K₂. | **proved** (Theorem C) given **computed** (GAP coset enumeration over subgroups); D₁₀ as a quotient was checked by hand |
| 6 | **Open survivor 3 (XXYXYXXYxyxyxxyxyxY) is still open.** Ḡ₅/H₂ is **perfect**. It has no A₅ or A₇ quotient, but maps onto PSL(2,11), A₆ (2 classes), PSL(2,16), PSL(2,19) (2), PSL(2,29) (2) and PSL(2,41) (2). Its subgroups of index ≤ 16 have indices 6, 10, 11, 12, 15. Theorem C's necessary condition D₂^{±1} ~ C^{±1} holds in all ten of these simple images, for every frame. The explicit construction did not find h in the subgroup generated at radius ≤ 2. So it is neither excluded nor shown to exist. | **computed** (`round54_twfam_open3b.g`, `round54_twfam_case3.g`) |
| 7 | **Correction to Round 53.** The "?" in Round 53's census for the three survivors (#11 there) means a coset enumeration over the **trivial** subgroup with a 10⁶-coset limit did not finish. It was not evidence of infiniteness. Over ⟨a⟩ and ⟨b⟩ the enumerations finish at once for two of the three cases. The census of Round 40's 14 parity survivors is now: members exist for **12**, none for 1 (XXXXYXXXXYxyxxxxyxY), and 1 is open (XXYXYXXYxyxyxxyxyxY). | **computed** + **proved** (#4, #5) |
| 8 | **Lemma M (decisive question 3, a limit).** Let Q be any metabelian quotient of G_w (Q″ = 1), w ∈ W_t, and let s ∈ Q^{ab} be the image of T. All elements of Q whose image in Q^{ab} is s (or s⁻¹) are conjugate in Q. So nilpotent, abelian and metabelian quotients **never** separate t from T^{±1}, or t₂ from T^{±1} / t^{±1}, beyond the abelian sign. Any separating family must use non-metabelian groups, such as PSL(2,p). | **proved** (§4) |
| 9 | Two partners still have no explicit member: XXYXXYXXYXyxxyxxyXY (side 2 C₂: no short N₃ element under ρ̄₅φ was found, and at radius 2 the folded graph has 368+ vertices) and XXYXXYXyxxyXY (side 1: Ḡ₅/[Ḡ₅, H₁] of order 1200, so K₁ has index 120 in Ḡ₅′). Existence for both rests on Round 53's Theorem C. | **computed** (negative; `results/round54_twfam_build.txt`) |

## 1. The exact construction (`experiments/round54_twfam_exact.py`, `round54_twfam_build.py`)

**Rewriting.** Let h = a^{k₀} b a^{k₁} b ⋯ b a^{k_n} ∈ Ḡ₅′, so n is even and Σk ≡ 0 mod 5. Put s_j = k₀ + … + k_j and β_s = a^s b a^{−s}.
Then h = β_{s₀}β_{s₁}⋯β_{s_{n−1}}, and β_sβ_u = c_s c_u⁻¹ with c₀ = 1. This writes h in the free basis c₁..c₄ of Ḡ₅′
(`to_c`; it inverts `c_to_nf` on 2,000 random words).

**Atoms.**
* Side 2 (π₂ = ρ̄₅φ): atoms ĝ [n_s^j, m]^{±1} ĝ⁻¹. Here n_s ∈ N_T has π₂(n_s) = s exactly (n_a has 30 letters, n_b 69), m ∈ N₃ (t₂ itself, short elements from a beam search, and exact a/b elements when they exist), j = 1..4, and g ranges over the Ḡ₅-ball of radius R (R = 1 or 2; ĝ is a lift).
* Side 1 (π₁ = ρ̄₅): the same with m_s ∈ N_t of exact images (14 and 31 letters).
* Each atom lies in [N_T, N₃] (resp. [N_t, N₃]), so it is invisible to the other side and to condition (3). Its image lies in K_i.

**Folding with tags.** Every edge carries a tag, a word in the atoms. The invariant is: for a closed path at the base, the
tag product evaluates to the letter product. Folding two equally-labelled edges first applies a gauge transformation at
the non-base endpoint: in-edges get tag·δ, out-edges get δ⁻¹·tag. This gauge is stored in a weighted union-find, so
pending edges that refer to merged vertices are corrected on access. Reading h from the base then gives an explicit atom
product with image h (`Folder.read`). On 50 random subgroups × 100 products, every reconstructed product equals the input.

**Shortening.** The tags can be long. In one case a member had 3,666,874 letters. Two steps shorten them:
* a tracked Nielsen reduction of the atom images (`nielsen`);
* a deduction step (`short_expressions`): an element whose word in the Schreier generators has exactly one unknown generator expresses it.

The same member then has 60,504 letters.

**Member.** w = cred(w₀ · L₂ n₂ L₂⁻¹ · L₁ n₁ L₁⁻¹), where w₀ = d₂^{ε₃} t₂^k (Theorem C step (A)), π_i(n_i) = h_i, and L_i lifts the
cyclic-form conjugator of π_i(w₀). Among the rotations of the target class, the one with the shortest expression is used.
The base gives (3). The atoms keep (3) and do not disturb the other side. π₂(w) and π₁(w) are conjugate to C^{e₂} and
C^{e₁}. By Lemma K this is membership. The construction is exact: it succeeds whenever h lies in the subgroup the atoms
generate, which for finite side groups happens at a finite radius. Every output was re-checked independently (#2).

## 2. Decisive question 1: members and the elimination test

| partner t₂ (P′) | frame, row (ε₃, k) | \|w\| | type | first separating p (t₂/T, t₂/t, t/T) |
|---|---|---|---|---|
| XXXXXXXYY (7), W_t ∩ C₇ | (x, y), (1, −1) | 29,834 | B | 13 P, 3 S, 3 S |
| XXXXXXYXY (5) | (X, Yx), (1, 0) | 60,504 | B | 11 P, 11 P, 11 P |
| XXYXXYXXYXyXY (5) | (xy, YYX), (1, 0) | 22,934 | B | 7 S, 7 S, 7 S |
| XYYXYYXyxyyxy (5) | (xxxyxxy, YXXX), (1, 2) | 11,018 | B | 7 P, 23 S, 7 P |
| XXXXYXXYXXYXXYXXY (5) | (y, YYx), (1, −1) | 43,840 | A | 13 S, 13 S, 13 S |
| XXXXYXXYXXYXXYXXY (5) | (xxxxxy, YXXXXXYXXXXXX), (1, 0) | 34,720 | A | 11 S, 13 P, 11 S |
| XXXXYXXYXXYXXYXXY (5) | (Y, Xyy) / (YXXXXX, xxxxxxyxxxxxy) | 45,466 / 35,374 | A | not run |
| XXXXYXXYXXYXXYXXYXXYXXY (7) | (y, YYx), (1, −1) | 882,376 | A | not tested: the run (p ≤ 13) was stopped at the time limit |

S means SL(2,p) with w ↦ I and tr u ≠ tr v; P means w ↦ −I and tr u ≠ ±tr v. The matrices are explicit numpy matrices from R52 `sep_np`, not GAP images.

All the members satisfy β(w) ∈ C_{P′} for every frame listed for their partner, not just the frame used to build them.
For each, t₂ is a third weight of G_w and (w, t₂) presents the trivial group. Elimination would need t₂ ~ T^{±1} or
t₂ ~ t^{±1} in G_w, and every tested member refutes this. As for all 40 or so earlier members, separation is per member, at
small primes.

## 3. The three open census survivors

**Survivor 1, t₂ = XXXXYXXYXXYXXYXXYXXYXXY: Ḡ₅/H₂ ≅ C₂ (proved).**
* The cyclic word of r = ρ̄₅φ(t₂) is a²ba³ba³ba³b(a²ba³b)⁶.
* E = ker(Ḡ₅/H₂ → ℤ/2, b ↦ 1) is generated by q = a³ and p = (bab)². Note a² = q⁻¹ and ba³b = p⁻¹.
* Reidemeister–Schreier with transversal {1, b} gives the relators r = q⁻¹p⁻¹qp⁻¹(q⁻¹p⁻¹)⁶ and brb = pqp⁻¹q(pq)⁶, plus p⁵ = q⁵ = 1.
* With z = pq, these say z⁶ = (pqp⁻¹q)⁻¹ = q⁻¹pq⁻¹p⁻¹ and z⁶ = q⁻¹p⁻¹qp⁻¹. Hence pq⁻¹ = p⁻¹q, that is p² = q², and so p = (p²)³ = (q²)³ = q.
* Then brb gives p⁴ = 1, so p = q = 1 and a = 1.
* So Ḡ₅/H₂ is a quotient of ⟨b⟩, and b ↦ 1 ∈ ℤ/2 is a quotient since r has 16 b's. Hence Ḡ₅/H₂ ≅ C₂ and M = 0.
* Ḡ₅/H₁ = 1 (Round 53). Both sides of Theorem C are automatic, so members exist for both frames and every row. GAP agrees: ⟨b⟩ has index 1.

The explicit member (#4) confirms this.

**Survivor 2, t₂ = XXXYXXXYXXYXXYXXYXXYXXY: Ḡ₅/H₂ ≅ D₁₀.**
* GAP: ⟨a⟩ has index 2 and ⟨b⟩ index 5, so the order is at most 10.
* By hand, a ↦ ρ, b ↦ σ in D₁₀ kills r: the exponents give ρ^{(2−3)+(3−2)+(3−3)+5(2−3)} = ρ⁻⁵ = 1. So the order is exactly 10.
* M(D₁₀) = 0, and the reflections of D₁₀ form a single class.
* So D₂^{ε₃} ~ C^{e₂} holds whenever both have an odd number of b's, which the abelian data force. Side 1 is trivial.

Therefore members exist (Theorem C). The construction did not reach K₂ (#9). The order bound is computed by a single
program (GAP); a second, GAP-free enumeration was not run.

**A remark that covers all D₁₀ sides.** For every D₁₀ side group with M = 0, Theorem C's condition is automatic, for the
same reason. This explains why all of Round 53's D₁₀ rows passed.

**Survivor 3, t₂ = XXYXYXXYxyxyxxyxyxY.** Ḡ₅/H₂ is perfect: r has 11 b's and exponent sum ≡ 2 mod 5, so (2, 1)
generates ℤ/10. Its simple images found so far all satisfy the necessary condition, for all four frames (#6). The
enumerations over ⟨a⟩, ⟨b⟩, ⟨ab⟩, ⟨a²b⟩ and ⟨abAb⟩ fail at 2–3·10⁶ cosets. It is likely infinite (it has PSL(2,q)
images for several q), but this is not proved. The question remains conjugacy in Ḡ₅/[Ḡ₅, H₂]. Two routes are open:
* a separating finite quotient of Gt₂ that is not a simple image of Ḡ₅/H₂ (such as Round 53's degree-320 cover);
* the explicit construction with richer N₃-atoms.

## 4. Lemma M (proved)

Let Q be a quotient of G_w with Q″ = 1, and put M = Q′ and C = Q/M = Q^{ab}.
1. G_w^{ab} ≅ ℤ, and T ↦ ±1, so C is cyclic, generated by the image s of T.
2. The 5-term sequence H₂(C) → M_C → H₁(Q) → H₁(C) → 0 has H₁(Q) → H₁(C) an isomorphism and H₂(C) = 0 (C is cyclic). So M_C = M/(s−1)M = 0.
3. Fix a lift ŝ of s. For m, m₁ ∈ M, conjugating m₁ŝ by m gives (m₁ + (1 − s)m)ŝ, in additive notation.
4. Since (1 − s)M = M, all of Mŝ is a single conjugacy class. The same holds for Mŝ⁻¹, because 1 − s⁻¹ = −s⁻¹(1 − s).
5. T, t and t₂ all map to ±1 in G_w^{ab} = ℤ (R52 #2; the partner condition gives \|det(ab t₂, ab w)\| = 1).

So in Q, each of them is conjugate to T^{±1} exactly when the abelian signs match. A finite p-group quotient is cyclic,
since it is normally generated by T; in particular every nilpotent quotient is cyclic.

**Consequence for decisive question 3.** Together with `no_uniform_separation(_triple)` (Lean, R52/R53), separation of
a member needs a non-metabelian quotient that depends on the member. In every case seen it is PSL(2,p) or SL(2,p) at a
small prime. A uniform infinite family would have to choose such a quotient from the insertion data. No such family, and
no proof that one exists, was found this round. What remains for W_t is per-member separation with no theorem: every
explicit member tested (Rounds 51–54) is separated, and no argument covers the whole family.

## 5. Reproduction

```
cd experiments
EXACT3=1 python3 round54_twfam_many.py OUT XXXXXXXYY XXXXXXYXY XXYXXYXXYXyXY XYYXYYXyxyyxy \
   XXXXYXXYXXYXXYXXYXXYXXY XXXYXXXYXXYXXYXXYXXYXXY XXYXXYXXYXyxxyxxyXY XXYXXYXyxxyXY XXYXYXXYxyxyxxyxyxY --frames 1 --rows 1
EXACT3=1 python3 round54_twfam_many.py OUT XXXXYXXYXXYXXYXXY --frames 4 --rows 1        # about 1 min per member
python3 round54_twfam_build.py OUT/w.txt XXXXXXXYY:x:y:x:y:7 1 -1                       # one member
(grep SPEC ../results/round53_twfam_frames9.txt; for s in $(cat ../results/round53_twfam_p5specs.txt); do echo "SPEC $s:5"; done) > FR
FRAMES=FR bash round54_twfam_sep.sh MEMDIR CERT 23        # keys (3 implementations) + separations
python3 round36_coord_sepcheck.py CERT                    # ALL OK
cd ..; gap -q -o 2g experiments/round54_twfam_open3.g < /dev/null      # subgroup indices (#4, #5)
gap -q -o 2g experiments/round54_twfam_open3b.g < /dev/null            # survivor 3: quotients, low index
gap -q -o 2g experiments/round54_twfam_case3.g < /dev/null             # survivor 3: necessary condition in its images
```

## 6. Files

* experiments/:
  * `round54_twfam_exact.py`: rewriting, tagged folding, Nielsen, deduction;
  * `round54_twfam_build.py`: one member;
  * `round54_twfam_many.py`: batch;
  * `round54_twfam_sep.sh`: keys and separations;
  * `round54_twfam_gapwords.py`, `round54_twfam_open3.g`, `round54_twfam_open3b.g`, `round54_twfam_case3.g`.
* results/:
  * `round54_twfam_build.txt`: build log, including the failures;
  * `round54_twfam_sep.txt`: key and separation log;
  * `round54_twfam_open3.txt`, `round54_twfam_case3.txt`, `round54_twfam_case3_words.g`.
* certificates/:
  * `round54_twfam_members.txt.gz`: 9 member words;
  * `round54_twfam_sep.txt`: 18 MAT lines with the members embedded.

No Lean file this round.

## 7. Limits

* The membership of the explicit members is computed: three key implementations via Lemma K. The separations are computed certificates.
* #5 rests on one coset enumeration program (GAP) for the order bound.
* Frame completeness for the "none" verdict is Round 53's coordinator argument. Every new verdict here is "yes", which needs no completeness.
* Two partners (#9) and survivor 3 have no explicit member. The separation search on the 882,376-letter member was started (p ≤ 13) but stopped at the time limit, so t₂ ~ T^{±1} / t^{±1} is untested at that member (its keys are verified).

## 8. Leads for Round 55

1. **Survivor 3** (XXYXYXXYxyxyxxyxyxY). Run the exact construction with richer N₃-atoms (elements of N₃ with images of 2–4 b's under ρ̄₅φ, which need a better search than the beam), or find a quotient of Gt₂ = Ḡ₅/[Ḡ₅, H₂] that separates D₂^{ε₃} from C^{e₂}. Central covers of the PSL(2,q), A₆ and PSL(2,16) images are the first candidates. This is the last open entry of the census.
2. **Shorter members and the two missing partners.** Find short N₃ elements (XXYXXYXXYXyxxyxxyXY under ρ̄₅φ; the A₅ side of XXYXXYXyxxyXY) to get members, then shorten all members with an insertion shortener restricted to N_T ∩ N_t ∩ N₃. Run the separation on every frame and row, and on the 882k member to larger p.
3. **A member-dependent separating family.** By Lemma M it must be non-metabelian. Test whether the SL(2,ℂ) character variety of G_w always carries a component on which tr t ∓ tr T and tr t₂ ∓ tr T do not vanish identically. If so, Chebotarev gives infinitely many separating primes per member, as in thick's Proposition Z. Try a proof for members of the form w₀·(atoms) with a fixed base.
