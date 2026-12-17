# Round 57 — twfam: one fixed escalation, SL(2)-poor members are not SL(2, ℂ)-blind, survivor 2 four times shorter

**No disproof is claimed.** E562 is not eliminated. No member survived the fixed escalation, so there was no conjugacy
candidate and no conjugacy t₂ ~ T^{±1}, t₂ ~ t^{±1} or t ~ T^{±1} was found in any G_w = ⟨x, y | w⟩. Every pair of every
member examined this round is separated: Round 56's 1,800 insertion members and 82,200 fresh ones. Every separation that is
written as a certificate line passes `experiments/round36_coord_sepcheck.py` (§6). There is no Lean file this round.

Notation as in Rounds 53–56 (`research/round-56-twfam.md`): T = x⁵y², t = XYYYXyy, t₂ the third partner,
W_t = {w : w ≡ g c₅^{±1} g⁻¹ mod N_T and w ≡ h d^{±1} h⁻¹ mod N_t}, N_T = ⟨⟨T⟩⟩, N_t = ⟨⟨t⟩⟩, N₃ = ⟨⟨t₂⟩⟩, Ḡ₅ = ℤ/5 ∗ ℤ/2,
ρ̄₅φ, H₂ = ρ̄₅φ(N₃). Insertion members are w′ = cred(w·n) with n ∈ N_T ∩ N_t ∩ N₃ ∩ [F₂, F₂] (Round 56, Lemma K: same partners,
frames and keys as w). "Separated" means: not conjugate up to inversion in G_w. Kinds of an SL(2, p)-separation: **S** (w(A, B) = I,
tr u ≠ tr v) and **P** (w(A, B) = ±I, tr u ≠ ±tr v, i.e. a PSL(2, p)-separation). An irreducible SL(2)-point is of *dihedral
type* when tr x = tr y = 0 (Round 56, Lemma M′: binary dihedral image, separates nothing). A member is *SL(2)-late* when some pair
is not separated by SL(2, p) / PSL(2, p) for any prime p ≤ 61.

## Results

| # | Result | Status |
|---|---|---|
| 1 | **No survivor, so no conjugacy search was triggered.** One fixed escalation — SL(2, p) / PSL(2, p) for all 17 primes 3 ≤ p ≤ 61, then all homomorphisms (not only epimorphisms) into 22 finite groups: S₅–S₈, A₇, A₈, PSL(2, q) for q = 8, 16, 25, 27, 32, 49, PSL(3, 3), PSU(3, 3), PSL(3, 4), PSp(4, 3), PSU(3, 4), PSU(3, 5), PSL(3, 5), M₁₁, M₁₂, Sz(8) — separates every pair of every member: Round 56's 1,800 members and 82,200 fresh insertion members on 8 bases (272 to 56,704 letters). | **computed**: `round57_twfam_escal.c`; second checks: the SL(2) stage reproduces Round 56's per-prime counts exactly, the group stage reproduces every PSL(3, 3) / PSU(3, 3) separation of Round 56's GAP run (§1); certificate lines for every SL(2)-late member and for samples, checker ALL OK (§6) |
| 2 | **Round 56's 1,800 members: SL(2, p ≤ 61) alone separates every pair of every member.** The three members of Round 56 with no SL(2) separation of some pair up to p = 53 (survivor 3 #120; XXYXXYXyxxyXY f0 #118 and f2 #62) are separated at p = 59 and 61. The 22 groups alone separate all pairs of 1,798 of the 1,800 members; the two exceptions (XXYXXYXyxxyXY f2 #78: no homomorphism at all into 20 of the 22 groups; f0 #143, one pair) are separated in SL(2, 13). S₈ alone separates all pairs of 1,560 members (87 %), M₁₂ 1,438, A₈ 1,249. | **computed** (`--permall` run, §2) |
| 3 | **Fresh runs: 82,200 members, 58 SL(2)-late (0.07 %), each separated by a permutation group.** The thinnest: XYYXYYXyxyyxy #1034 (11,098 letters; of the 22 groups only PSL(2, 27) and PSL(3, 3) separate, all three pairs) and A262 seed 12 #1576 (346 letters; only PSL(2, 49), PSU(3, 3), PSU(3, 4), PSU(3, 5), M₁₁, M₁₂, Sz(8); no homomorphism into S₅–S₈, A₇, A₈), A262 seed 13 #32198 (384 letters; only S₈ and A₈). No member was late for both SL(2) and the 22 groups. | **computed** (§3) |
| 4 | **Lemma H (Hensel).** If an SL(2, 𝔽_p)-point (A₀, B₀) of G_w (p odd) is smooth — the differential of (A, B) ↦ w(A, B) on the tangent space of SL(2)² has rank 3 — it lifts to (A, B) ∈ SL(2, ℤ_p)² with w(A, B) = ±I, and its character is an isolated point of the SL(2, ℂ)-character variety, defined over a number field. Trace inequalities mod p (irreducibility, non-dihedral type, S- or P-separation of a pair) hold for the lift and under every complex embedding. | **proved** (§4.1) |
| 5 | **No SL(2)-poor member examined is SL(2, ℂ)-blind.** For each of Round 56's 13 late members, the 20 A262 seed-11 members whose first SL(2) separation is at p ≥ 47, and the 4 SL(2)-late A262 seed-12 members, every non-dihedral irreducible 𝔽_p-point at the first separating prime(s) is smooth (rank 3), and these points together separate all pairs of the member. By Lemma H each of these G_w has SL(2, ℚ̄)- (or PSL(2, ℚ̄)-) representations separating each of its pairs. This refutes Round 56's heuristic reading of #120 as probably blind: #120 has 8 such points at p = 59 and 8 at p = 61. | Lemma H **proved**; points **computed** (`round57_twfam_census.c`, rank by dual numbers); second check: 160 of these points (all of them for the 13 Round 56 members, 8 of the 20 seed-11 and the 4 seed-12 members) Newton-lifted to p³⁰ or p⁴⁰ by `round57_twfam_padic.py` (exact w(A, B) = ±I, det B = 1), none failed |
| 6 | **The sparsest member.** A262 seed 12 #1576 (346 letters) has no absolutely irreducible SL(2, 𝔽_p)-representation at all — not even of dihedral type — for p ≤ 83; brute force over all of SL(2, p)² agrees for p = 5, 7, 11. The first ones are at p = 89 (8 points), then 101, 107, 109 (4 each), all smooth and separating; at p = 3 and 7 it has characters with values in 𝔽₂₇ and 𝔽₄₉ instead (homomorphisms into PSL(2, 27) and PSL(2, 49)). Its characters have degree > 72 over ℚ or height > 10⁸⁰ (`algdep` on the 89-adic lift to 89³⁰⁰⁰ finds nothing below the LLL bound), so the representations have infinite image. | **computed** (census + brute force; p-adic lift + PARI `algdep`) |
| 7 | **No argument from H₁ alone can give a non-dihedral character.** BS(1, 2) ≅ ⟨x, y \| xyXYxY⟩ has H₁ = ℤ, and every irreducible SL(2, ℂ)-representation of it has binary dihedral image of order 12 with tr x = tr y = 0. Whether some member of W_t is SL(2, ℂ)-blind stays **open**; no proof that a non-dihedral irreducible character always exists was found. | **proved** (§4.3) / **open** |
| 8 | **The order-24 family is an epimorphism onto SL(2, 3) ≅ 2T.** Its character is rational and 2T ⊂ SL(2, 𝔽_p) for every odd p, hence the same points at every prime. Mod ±I the image is A₄, which is metabelian, so it never P-separates (Lemma M); it S-separates only by the sign of a trace (elements of order 3 against order 6): TRIB #228's t₂/t and t/T from p = 3 on, never t₂/T; nothing for A286. The insertion creates it (the bases A262 and TRIB9334 have none). It is common: 18.0 % of 5,000 A262 members and 24.3 % of 2,000 TRIB9334 members have one, always on exactly 96 of the 384 generating pairs of SL(2, 3). | explanation **proved** (§5.2); frequencies **computed** (`round57_twfam_sl23freq.py`) |
| 9 | **Survivor 2 has a member of 56,504 letters** (Round 56: 203,116), keys True in both frames. The four N₃ elements with ρ̄₅φ-image (ab)^k, k = 1..4, have 85, 180, 259 and 344 letters (Round 56: 644, 1,314, 2,000, 2,630): a Nielsen reduction in H₂ that minimises total letter length, over conjugates of P5 = (xxy)⁵ and Q2 = (xxyx)² and commutators [g, P5^{±1}], [g, Q2^{±1}], all in N₃. One pair (A, B) ∈ SL(2, 11) separates all three pairs of the member. All 200 insertion members of it (56,596–56,704 letters) are separated in SL(2, p ≤ 61). | **computed**: exact images and N₃ membership asserted by the script and again by `round55_twfam_build.py`; `round53_twfam_verify.py` (lib / R38 / R52 key implementations) all True in both frames; 3 MAT lines OK |

## 1. The fixed escalation (`experiments/round57_twfam_escal.c`, `round57_twfam_groups.g`)

The engine reads a base member w and insertions n (lines `INS i n`) and treats the members w′ = cred(w·n). Since w′(a, b) is
conjugate to w(a, b)·n(a, b), the base is evaluated once per target pair (a, b) and each member costs only its insertion.

* **SL(2, p) / PSL(2, p), 3 ≤ p ≤ 61.** One pair (A, B) per trace triple (x, y, z) ∈ 𝔽_p³, A = [[0, −1], [1, x]] and B found by
  searching B₂₂ ∈ 𝔽_p (exactly `round55_twfam_sepfast.pairs`). Every absolutely irreducible 𝔽_p-character occurs: A is not
  scalar, hence GL(2, 𝔽_p)-conjugate to its companion matrix; the character is realised over 𝔽_p because the Brauer group of a
  finite field is trivial; and two absolutely irreducible pairs with the same trace triple are conjugate. Kinds S and P as in
  Round 55. Check: on Round 56's A262 run the numbers of members still unseparated after each prime are 206, 179, 108, 57, 35,
  25, 17, 13, 9, 8, 7, 2, 2 — exactly Round 56's.
* **Permutation groups.** `round57_twfam_groups.g` exports each group G (GAP: `SymmetricGroup(n)`, `AlternatingGroup(n)`,
  `PSL(2, q)`, `PSL(3, q)`, `PSU(3, q)`, `PSp(4, 3)`, `MathieuGroup(n)`, `SuzukiGroup(IsPermGroup, 8)`, then
  `SmallerDegreePermutationRepresentation`) as: a base of a stabiliser chain, the base images and class of every element, and one
  pair (a, b) per orbit of G on {(a, b) : [a, b] ≠ 1} under simultaneous conjugation (class representatives a, double coset
  representatives b). An element is determined by its base images, so the engine identifies the class of u(a, b) exactly;
  (u, v) is separated when class(u) ∉ {class(v), class(v⁻¹)}. These are the groups named, not GL-images (the Round 36
  correction concerns `IsomorphismPermGroup(SL(2, q))`, not used here). Degree / number of pairs: S₅ 5/122, S₆ 6/809,
  S₇ 7/5,409, S₈ 8/42,846, A₇ 7/2,550, A₈ 8/20,587, PSL(2, 8) 9/495, PSL(2, 16) 17/4,063, PSL(2, 25) 26/7,800, PSL(2, 27)
  28/9,830, PSL(2, 32) 33/32,703, PSL(2, 49) 50/58,806, PSL(3, 3) 13/5,688, PSU(3, 3) 28/6,368, PSL(3, 4) 21/20,195, PSp(4, 3)
  40/28,063, PSU(3, 4) 65/63,775, PSU(3, 5) 50/126,466, PSL(3, 5) 31/373,812, M₁₁ 11/7,959, M₁₂ 12/95,534, Sz(8) 65/29,151.
  Check against Round 56's GAP run (`results/round56_twfam_rank2.txt`, `GQuotients` + `IsConjugate`, A262 seed 2, 250
  members): every one of its PSL(3, 3) (78) and PSU(3, 3) (104) separations of t/T is reproduced; with all homomorphisms
  instead of epimorphisms the engine finds 138 and 178 (210 members by either).
* **Order and output.** Default: SL(2) first, the groups only on SL(2)-late members; `--permall`: the groups on every member.
  `.tab` gives per member the first prime and kind per pair and, per group, the number of homomorphisms and the separated pairs;
  `.wit` the witnesses. A member is a **survivor** when some pair is separated by no family; survivors would have gone to the
  conjugacy search (none occurred).

## 2. Round 56's 1,800 members through the escalation

All nine Round 56 runs (`--permall`, Round 56's own `.ins` files): 0 survivors, **0 SL(2)-late at p ≤ 61**. The Round 56 tail
ends at: S3 seed 1 #120 (59S, 59P, 59P), #101 (53P ×3), #143 (47S ×3); S3 seed 2 #26 (47S ×3), #156 (59S, 7S, 7S), #215 (13S,
47S, 13S), #235 (53P, 19S, 19S); TRI3582 #26 (37P, 53S, 37P); TRIB #228 (47S, 3S, 3S); A262 #145 = A286 (47S); XYYXYYXyxyyxy #98
(3S, 53S, 3S); XXYXXYXyxxyXY f2 #62 (61S ×3), f0 #118 (61S ×3). The groups separating them, per pair, are in
`results/round57_twfam_runs.txt.gz`; e.g. #120: S₇, S₈, A₇, A₈, PSL(2, 8), PSp(4, 3), PSU(3, 5), M₁₂ (and others) on every
pair; #118: S₈, PSL(3, 3), PSU(3, 3), Sz(8) on every pair.

**Per-group rates** (members whose three pairs are all separated by the group, of 1,800): S₈ 1,560, M₁₂ 1,438, A₈ 1,249,
M₁₁ 1,201, PSp(4, 3) 1,105, PSU(3, 5) 1,075, PSL(3, 5) 1,060, S₇ 1,041, PSL(2, 49) 891, PSU(3, 3) 827, A₇ 787, PSL(3, 4) 621,
PSL(3, 3) 618, PSL(2, 25) 525, PSU(3, 4) 512, PSL(2, 16) 456, S₆ 428, Sz(8) 371, PSL(2, 8) 276, PSL(2, 32) 271, S₅ 239,
PSL(2, 27) 192. **The rates depend at most weakly on SL(2)-lateness.** Binned by the member's last SL(2) prime (3–5, 7–13, 17–29,
31–61), S₈ separates all pairs of 69/71, 137/144, 23/26, 9/9 members (A262), 11/13, 108/119, 40/52, 10/16 (S3 seed 1),
21/25, 117/131, 52/71, 21/23 (S3 seed 2); the other groups behave alike (`round57_twfam_tab.py --rates`). Conversely the two
members that the 22 groups miss are SL(2)-early (p = 13). The SL(2) family and the group family fail on different members.

## 3. Fresh runs

Insertions from `round57_twfam_insgen.py`: n = g·c·g⁻¹ with c an iterated commutator of atoms u T^{±1} u⁻¹, v t^{±1} v⁻¹,
z t₂^{±1} z⁻¹ in the shapes [[a, b], c], [c, [a, b]], [[a, c], b], [[b, c], a] (without a third partner: [a, b], [a, b]²,
[a, b][a′, b′]); conjugators random of length ≤ LMAX, K insertions per member. n ∈ N_T ∩ N_t ∩ N₃ ∩ [F₂, F₂] is proved (a
commutator of elements of two normal subgroups lies in both), and every insertion is re-checked with the Round 53 library (N₃ in
every frame of the partner). Default mode (the groups on SL(2)-late members only).

| run (base, seed, LMAX, K) | members | \|w′\| | SL(2)-late | survivors | late members: first family per pair |
|---|---|---|---|---|---|
| A262, 11, 4, 1 | 5,000 | 272–390 | 0 | 0 | — |
| A262, 12, 3, 2 | 5,000 | 300–464 | 4 | 0 | #1576 PSL(2, 49); #2210 S₅; #3171 S₅; #4297 S₇ |
| TRI3582, 11, 4, 1 | 3,000 | 3,626–3,742 | 11 | 0 | 10 with one or two pairs unseparated in SL(2) (then S₅–S₈ or PSL(2, 25)); #2454 none in SL(2): S₈, S₇, S₇ |
| survivor 3 (XXYXYXXYxyxyxxyxyxY f0), 11, 5, 1 | 3,000 | 9,878–10,014 | 4 | 0 | #265 13S, S₇, 13S; #617 13S, 13S, S₈; #2716 7P, S₇, 7P; #2904 S₅ ×3 |
| TRIB9334, 11, 4, 1 | 2,000 | 9,412–9,530 | 3 | 0 | #237 S₆, 7S, 7S; #321 S₈ ×3; #1232 19S, S₈, 19S |
| XYYXYYXyxyyxy f0, 11, 4, 1 | 2,000 | 11,068–11,192 | 3 | 0 | #821 S₈, S₇, S₇; #1034 PSL(2, 27) ×3; #1591 S₆ ×3 |
| XXYXXYXyxxyXY f3, 11, 4, 1 | 1,000 | 15,348–15,454 | 0 | 0 | — |
| XXYXXYXXYXyXY f0, 11, 4, 1 | 1,000 | 22,998–23,104 | 0 | 0 | — |
| survivor 2 (the 56,504-letter member of §5.1), 11, 4, 1 | 200 | 56,596–56,704 | 0 | 0 | — (last: #140, t/T at p = 61) |
| A262, 13, 3, 2 | 40,000 | 296–476 | 27 | 0 | S₈ 10, S₇ 6, S₆ 4, S₅ 3, PSp(4, 3), PSL(2, 8), PSL(3, 3), PSL(2, 49) 1 each; #32198 only S₈, A₈ |
| A262, 14, 4, 3 | 20,000 | 334–604 | 6 | 0 | S₇ 3, S₅ 2, S₈ 1 |

In TRI3582 the pair t₂/t (XYYYYXyyy vs XYYYXyy) is the late one in 8 of the 11 late members. The per-prime decay is as in
Round 56 (survivor 3: 3,000 → 2,847 → 2,078 → 1,509 → … → 30 after p = 43 → 4 after p = 61), and 0–0.4 % of a run is still
unseparated after p = 61 — the tail that Round 52's `no_uniform_separation` (no fixed quotient separates all members) forces.
The 22 groups, which fail on other members, close it.

## 4. SL(2)-poor members are not SL(2, ℂ)-blind (decisive question 2)

### 4.1 Lemma H

**Lemma H.** Let p be an odd prime, w ∈ F(x, y), and (A₀, B₀) ∈ SL(2, 𝔽_p)² with w(A₀, B₀) = εI, ε = ±1. Suppose the linear
map δ : sl₂(𝔽_p)² → sl₂(𝔽_p), (X, Y) ↦ ε·(d/ds) w(A₀(I + sX), B₀(I + sY))|_{s=0} has rank 3. Then there are A, B ∈ SL(2, ℤ_p)
reducing to A₀, B₀ with w(A, B) = εI.

*Proof.* Let F : M₂(ℤ_p)² ≅ ℤ_p⁸ → ℤ_p⁵, F(A, B) = (det A − 1, det B − 1, W₁₂, W₂₁, W₁₁ − W₂₂) with W = w(A, B), the letters
A⁻¹, B⁻¹ replaced by the adjugates (so F is polynomial and agrees with the definition on SL(2)²). At (A₀, B₀) the directions
(A₀X, B₀Y), X, Y ∈ M₂(𝔽_p), span 𝔽_p⁸. The derivative of (det A, det B) in direction (A₀X, B₀Y) is (tr X, tr Y), of rank 2;
it vanishes on the directions with tr X = tr Y = 0, and there the derivative of W is εZ with Z = δ(X, Y), which by hypothesis
ranges over all of sl₂; and (Z₁₂, Z₂₁, Z₁₁ − Z₂₂ = 2Z₁₁) are coordinates on sl₂ because p is odd. So DF mod p has rank 5.
Choose 5 coordinates whose 5 × 5 minor is a unit, fix the other 3 at lifts of their values, and apply Hensel's lemma for a
square system with Jacobian invertible mod p: F has a zero in ℤ_p⁸ reducing to (A₀, B₀). Then det A = det B = 1 and W = λI
with λ² = det W = 1 and λ ≡ ε (mod p); since p is odd, λ = ε. ∎

**Consequences.** (i) Traces of words in (A, B) reduce mod p to those in (A₀, B₀), so κ = x² + y² + z² − xyz − 4 ≠ 0
(irreducibility), (x, y) ≠ (0, 0) and tr u ≠ tr v, resp. tr u ≠ ±tr v, hold in ℤ_p. (ii) Rank 3 means the representation variety
is smooth of dimension 6 − 3 = 3 at the point, which is the dimension of the conjugation orbit of an irreducible representation:
the component of the representation variety through the point is the closure of its conjugation orbit, so the character is an
isolated point of the character variety X(G_w), which is defined over ℚ. So it is defined over a
number field K ⊂ ℚ_p, and every embedding K → ℂ gives an irreducible SL(2, ℂ)-representation (projective when ε = −1 and the
sign cannot be absorbed) satisfying the same trace inequalities, which are inequalities between elements of K. (iii) A
separating representation has non-metabelian image (Lemma M), so it is not binary dihedral. A finite non-metabelian image would
be 2T, 2O or 2I, whose traces have degree ≤ 2 over ℚ; for #120 and #1576 `algdep` excludes degree ≤ 40 resp. ≤ 72, so their
separating representations have infinite image.

### 4.2 The census

`round57_twfam_census.c` lists, for a member and a prime, the reducible, dihedral-type and non-dihedral irreducible
𝔽_p-points with w(A, B) = ±I, and for every non-dihedral one the rank of δ (dual numbers, six directions) and the pairs it
separates. At the first separating prime of each SL(2)-poor member (computed; `results/round57_twfam_census.txt`):

| member | \|w\| | p | non-dihedral irreducible points | rank 3 | separates |
|---|---|---|---|---|---|
| S3 seed 1 #120 | 9,902 | 59 / 61 | 8 / 8 (0 dihedral) | all | all three pairs |
| S3 seed 1 #101 / #143 | 9,900 / 9,914 | 53 / 47 | 4 / 8 | all | all three |
| S3 seed 2 #26, #156, #215, #235 | 9,904–9,940 | 47, 59, 47, 53 | 4, 8, 4, 4 | all | all three |
| TRI3582 #26 | 3,668 | 37 / 53 | 4 / 4 | all | t₂/T, t/T / all three |
| TRIB9334 #228 | 9,450 | 47 | 8 | all | all three |
| XYYXYYXyxyyxy #98 | 11,096 | 53 | 12 (and 14 dihedral) | all | all three |
| XXYXXYXyxxyXY f2 #62 / f0 #118 | 16,416 / 19,214 | 61 | 4 / 4 | all | all three |
| A286 (A262 #145) | 286 | 47 | 12 (4 of them the SL(2, 3)-family) | all | t/T (8 points) |
| 20 A262 seed-11 members, first SL(2) prime ≥ 47 | 286–380 | 47–61 | 4–12 | all | t/T |
| A262 seed-12 #1576, #2210, #3171, #4297 | 346–396 | 89, 67, 67, 67 | 8, 8, 4, 4 | all | t/T |

Per point: at TRI #26's p = 37 the 4 points separate t₂/T and t/T only; of #120's 16 points (p = 59, 61) 10 separate all
three pairs and all 16 at least one; TRIB #228: 4 of 8 all three, 6 at least one; XYYX #98: 8 of 12 all three; A286: 8 of
12 separate t/T (the other 4 are the 2T family of §5.2); #2210: 4 of 8; all other listed points separate all pairs of their
member (for the 12 seed-11 members without a detail file only the counts are recorded: all points smooth, some separating).
Below these primes the members have only dihedral-type points, non-separating constant families (§5.2), or no irreducible
point at all; e.g. #412, #603, #2240, #2325, #2374 (A262 seed 11) have no non-dihedral point for p ≤ 43 and #1233 none for
p ≤ 53. Second check: `round57_twfam_padic.py` (an independent Newton iteration in Python integers, in another gauge) lifts all
136 non-dihedral points of the detail files of the 13 Round 56 late members and of 8 seed-11 members to p³⁰, and the 24 of
the 4 seed-12 members to p⁴⁰, with w(A, B) = ±I and det B = 1 exactly; none failed.

**A286, the test case.** What is known exactly of its irreducible SL(2, ℂ)-characters (x, y, z) = (tr x, tr y, tr xy): the
binary dihedral ones are (0, 0, ζ + ζ⁻¹) for ζ ≠ 1 of order dividing |Δ_w(−1)| = 9 up to inversion (z = −1 and the three
conjugates 2cos(2πk/9), k = 1, 2, 4; Δ_w by `round56_twfam_alex.py`, the count (|Δ(−1)| − 1)/2 = 4 as in Round 56) — this matches
the census exactly (2 dihedral points at p ≢ ±1 mod 9, 8 at p ≡ ±1 mod 9, counting both signs); the 2T characters (0, ±1, ±1)
of §5.2 (exhaustive search over SL(2, 3)²); and at least one Galois orbit of non-dihedral characters, seen as the 8 smooth
separating points at p = 47 (and at no other p ≤ 61), of infinite image: separating excludes binary dihedral images, and
tr x ≡ ±10, ±15 (mod 47) is not the trace of an element of 2T, 2O or 2I (0, ±1, ±2, ±√2 ≡ ±7; (±1 ± √5)/2 ∉ 𝔽₄₇). The full variety (equations of degree about 286) was not
computed.

**#1576.** For p ≤ 83 the census finds no irreducible point (dihedral or not); a brute-force search over all (A, B) ∈ SL(2, p)²
(`round57_twfam_brute.py`, no trace-triple representatives) finds no absolutely irreducible solution for p = 5, 7, 11 (and, as a
test of the brute force, exactly the census's 6 trace triples for A286 at p = 7). At p = 89 there are 8 points, all smooth and
separating, then 4 at each of p = 101, 107, 109, and none at 97, 103, 113, 127. The 89-adic lift of one point to 89³⁰⁰⁰ has no algebraic relation of degree
≤ 36, 56 or 72 below the LLL bound (PARI `algdep`: the polynomials returned have height 10⁵³, 10¹⁰³, 10⁸⁰, equal to the bound),
so its character field has degree > 72 or the relation has height > 10⁸⁰. For #120 the same holds up to degree 40 at 59⁴⁰⁰.
Part of the explanation is the residue degree: #1576 has no binary dihedral representation (|Δ_w(−1)| = 1 by `round56_twfam_alex.py`; deg Δ_w = 45), but it
has 6 homomorphisms into PSL(2, 27) and 4 into PSL(2, 49), one of which separates t/T (§3) — absolutely irreducible
characters with values in 𝔽₂₇ and 𝔽₄₉, invisible to a prime-field census. Why no residue degree one occurs at any of the 22
odd primes p ≤ 83, while a field of degree > 72 would by Chebotarev usually have degree-one primes over most p, is not
explained — **open**.

### 4.3 What a general proof cannot use

**Proposition.** G = ⟨x, y | xyXYxY⟩ ≅ BS(1, 2) has H₁(G) = ℤ (x, y ↦ 1), and every irreducible ρ : G → SL(2, ℂ) has binary
dihedral image of order 12 with tr ρ(x) = tr ρ(y) = 0.

*Proof.* With a = yX and t = x (a Nielsen change of free basis), t a t⁻¹ a⁻² = x·yX·X·xY·xY = xyXYxY, so G = ⟨a, t | tat⁻¹ = a²⟩.
Let A = ρ(a), T = ρ(t). If A = ±I then A = A² forces A = I and the image ⟨T⟩ is abelian. If A ≠ ±I is parabolic, its unique
eigenline is also the unique eigenline of A² = TAT⁻¹, so T preserves it and ρ is reducible. Otherwise A has eigenvalues
λ^{±1} ≠ ±1 and {λ, λ⁻¹} = {λ², λ⁻²} gives λ³ = 1: A has order 3 and TAT⁻¹ = A⁻¹, so T swaps the eigenlines of A (if it
preserved them it would commute with A). In an eigenbasis A = diag(λ, λ⁻¹), T = [[0, s], [−s⁻¹, 0]], so T² = −I, ⟨A, T⟩ is binary
dihedral of order 12, and T = ρ(x) and AT = ρ(y) are anti-diagonal: trace 0. ∎

So H₁ = ℤ, deficiency one and a non-trivial Alexander polynomial (here t − 2) do not force a non-dihedral irreducible character;
a member-uniform proof would have to use more of the structure of W_t. Lemma H turns non-blindness of a single member into a
finite check (one smooth separating 𝔽_p-point), which is how §4.2 settles it member by member.

## 5. Survivor 2 shortened, and the order-24 family (decisive question 3)

### 5.1 Survivor 2 (t₂ = XXXYXXXYXXYXXYXXYXXYXXY, frame β = (Xy, YxYxx), P′ = 5)

β⁻¹ = (xxy, xxyx), so P5 = (xxy)⁵ and Q2 = (xxyx)² satisfy β(P5) = x⁵, β(Q2) = y². Hence g P5^e g⁻¹ · h Q2^e h⁻¹ (e = ±1) and
the commutators [g, P5^{±1}], [g, Q2^{±1}] lie in N₃ = β⁻¹(N_T) (**proved**: their β-images have trivial ρ̄₅-image and
abelianisation in ℤ(5, 2), which is the Round 53 membership test for N_T, exact because G_T is the (5, 2) torus-knot group, whose
centre ⟨x⁵⟩ is the kernel of G_T → Ḡ₅ and embeds in H₁). Their ρ̄₅φ-images lie in H₂ (free of rank 4, Round 56 §1.1).
`round57_twfam_s2short.py` takes these for conjugators in a ball of radius R, with Round 55's six short N₃ elements and their
conjugates by t₂, and runs a tracked Nielsen reduction that keeps, for each element of H₂ reached, the expression of least total
letter length (Round 56 minimised the number of conjugates). For R = 4 (cap 1,500) the targets (ab)^k, k = 1..4, get elements
m_k ∈ N₃ of 85, 180, 259, 344 letters (R = 3: 101, 240, 404, 589; R = 5: 87, 180, 265, 358). The script asserts the exact image
and N₃ membership of every m_k; `round55_twfam_build.py` asserts both again.

`EXACT3=1 python3 experiments/round55_twfam_build.py OUT XXXYXXXYXXYXXYXXYXXYXXY:Xy:YxYxx:xxy:xxyx:5 1 0 --m1 0.0 --mw2
certificates/round57_twfam_s2_n3.txt --R 1 --Rg 2` builds the member: **|w| = 56,504**, ab = (−7, −3), keys True; the
independent verifier `round53_twfam_verify.py` (lib / R38 / R52 key implementations) returns True in both frames of the partner.
Side 1 still uses the builder's 205-letter element (a search over products of ≤ 3 short P5/Q2 elements, R = 3..5, found no N₃
element with the needed ρ̄₅-image). Separation: SL(2, 11), A = [[0, 10], [1, 1]], B = [[2, 1], [10, 0]], w(A, B) = I, separates
t₂/T, t₂/t and t/T (kind S; 3 MAT lines). A fresh run of 200 insertion members of this member (§3; 56,596–56,704 letters; every insertion re-checked in
both frames of the partner) has no SL(2)-late member: the last one, #140, is separated at p = 61 (t/T).

### 5.2 The order-24 family

In A286 and TRIB #228 the census shows, at every prime, the same non-dihedral points (x, y, z) = (0, ±1, ±1) (for A286 of rank 3
except at p = 7). They are epimorphisms onto SL(2, 3) ≅ 2T, the binary tetrahedral group: an exhaustive search over SL(2, 3)²
gives 4 conjugacy classes, 96 generating pairs, for each of the two members, and none for the bases A262 and TRIB9334.
**Explanation (proved).** 2T has rational traces (0, ±1, ±2) and embeds in SL(2, 𝔽_p) for every odd p (Dickson), so one
epimorphism G_w → 2T gives the same trace triple at every odd prime: a constant family. Its image mod ±I is A₄, which is
metabelian, so by Lemma M it never separates up to inversion in PSL(2, p) (no P-separation). In SL(2, p) it can separate only by
the sign of a trace, i.e. elements of order 3 (trace −1) against order 6 (trace 1): for TRIB #228 the rows with w = I have
(tr T, tr t, tr t₂) = (−1, 1, −1) and (1, −1, 1), so the family S-separates t₂/t and t/T at every p ≥ 3 — the "3S, 3S" of
Round 56 — and never t₂/T; for A286 the w = I rows have tr T = tr t and the w = −I rows tr T = −tr t, so nothing.
**Frequency (computed).** Of 5,000 fresh A262 members 901 (18.0 %), and of 2,000 TRIB9334 members 486 (24.3 %), have an
epimorphism onto SL(2, 3), always on exactly 96 of its 384 generating pairs.

## 6. Certificates and checks

`certificates/round57_twfam_sep.txt.gz` (format of `experiments/round36_coord_sepcheck.py`; every line was produced by
`round57_twfam_wit2cert.py`, which restricts PERM lines to an orbit of ⟨a, b⟩ and checks each line with the checker's own
functions; the checker reads plain text, so unzip first): 650 lines, 570 MAT and 80 PERM: the first SL(2) witness per pair of Round 56's 13 late members and the S₈ lines of
#118 (40 lines); for each of the 9 fresh runs the first witness per pair of 20 sample members and of every SL(2)-late
member (534 lines, PERM where SL(2, p ≤ 61) fails, including all seven group witnesses of #1576); survivor 2's member
(3 MAT lines); the two large A262 runs (73 lines, samples and all 33 SL(2)-late members). The checker on the whole file:
"570 MAT OK, 80 PERM OK, ALL OK".

`certificates/round57_twfam_members.txt.gz`: survivor 2's 56,504-letter member, with the build and verify commands.
`certificates/round57_twfam_s2_n3.txt`: the four m_k (M lines: image, length, word) and the six S lines they were built from.

## 7. Reproduction

```
# groups (GAP 4): a driver sets OUTDIR and GROUPS := [["S5", SymmetricGroup(5)], ...] and reads the exporter
gap -q driver.g                    # driver ends with Read("experiments/round57_twfam_groups.g"); QUIT;
gcc -O3 -march=native -o escal experiments/round57_twfam_escal.c
gcc -O3 -march=native -o census experiments/round57_twfam_census.c
# Round 56's members (its .ins files; base words as in Round 56)
./escal base_A262.txt A262_s2.ins GROUPDIR S5,S6,...,Sz8 61 out XYYYXyy:xxxxxyy --permall
# fresh runs: insertions + escalation + summary line
bash experiments/round57_twfam_run.sh BASEDIR GROUPDIR OUTDIR 5000 11 4 1 61 S5,S6,...,Sz8 A262
python3 experiments/round57_twfam_tab.py OUTDIR/*.tab [--rates] [--ids "RUN:i,j"]
python3 experiments/round57_twfam_permagg.py runA/*.tab
# certificates
python3 experiments/round57_twfam_wit2cert.py BASE INS WIT NAME OUT u:v ... --ids I,J --first
zcat certificates/round57_twfam_sep.txt.gz > F && python3 experiments/round36_coord_sepcheck.py F   # reads plain text
# census with Hensel rank, p-adic lift, brute force, SL(2,3) frequency
./census base_A262.txt m1576.ins 3 109 detail m1576.cen XYYYXyy:xxxxxyy
python3 experiments/round57_twfam_padic.py base_A262.txt m1576.ins m1576_89.cen 0 3000 [--gp 72]
python3 experiments/round57_twfam_brute.py base_A262.txt m1576.ins 1576 11
python3 experiments/round57_twfam_sl23freq.py base_A262.txt A262_s11_l4_k1.ins
# survivor 2
EXTRA=S6.txt WITHT2=1 python3 experiments/round57_twfam_s2short.py s2m.txt 4 1500
```

## 8. Limits

* No disproof and no conjugacy: the conjugacy search was never needed. Separating all pairs of finitely many members says nothing
  about a member-uniform separation (Round 52: none exists for a fixed quotient).
* The escalation is fixed but finite: SL(2, p) for p ≤ 61 over 𝔽_p only (characters with values in 𝔽_{p²}, and PGL(2, p)-type
  images, are seen only through PSL(2, 25), PSL(2, 49) and the like); no SL(3, p) / SU(3, p) beyond the six rank-2 groups of Lie
  type listed (q ≤ 5). Run tables and rates are from one implementation; the second checks are Round 56's counts (SL(2) stage),
  Round 56's GAP separations (PSL(3, 3), PSU(3, 3)) and the certificate checker (all late members, samples).
* Non-blindness (§4) is established member by member, for the SL(2)-poor members listed; whether a blind member exists is open.
  The exact character variety of A286 was not computed (its trace equations have degree about 286); what is computed is its
  𝔽_p-point census for p ≤ 61, its rational 2T characters and its smooth points.
* Survivor 2's member is shorter but still 56,504 letters; side 1's 205-letter element was not shortened.

## 9. Leads for Round 58

1. **The joint failures are the only conjugacy candidates.** SL(2, p ≤ 61) and the 22 groups fail on different members: none of
   84,000 members failed both. If the two failures were independent (rates 0.7·10⁻³: 58 of 82,200 SL(2)-late, and 1.1·10⁻³: 2 of 1,800 missed by all 22 groups; heuristic),
   joint failures would occur about once per 10⁶ members; a run of that size with the cheap engine (Round 56's members cost
   milliseconds each) is feasible and would either find candidates for the conjugacy search or measure the correlation.
2. **Non-blindness for all members.** Lemma H reduces non-blindness to one smooth separating point. A Casson–Lin-type signed count
   of irreducible SU(2)-characters for two-generator one-relator groups, if it could be computed from the keys of a member, would
   prove non-blindness member-uniformly (BS(1, 2) shows that H₁ alone cannot). #1576, with no 𝔽_p-point up to p = 83, is the
   test case: are its characters non-integral at the small primes (Bass: a non-integral trace gives a splitting of G_w along
   which the representation acts on a tree), which would explain the empty census?
3. **Survivor 2.** Shorten side 1 (205 letters) with the same total-length Nielsen reduction, and run insertion walks on the
   56,504-letter member (its 200 insertion members are all SL(2)-separated) to shorten it further.
