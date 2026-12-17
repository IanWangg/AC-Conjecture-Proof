# Round 55 — twfam: survivor 3 decided, explicit members for the missing partners, the 882,376-letter member separated

**No disproof is claimed.** E562 is not eliminated. In every member tested this round, including Round 54's 882,376-letter
member, the third partner t₂, t and T are pairwise non-conjugate (up to inversion) in G_w, by explicit SL(2,p) certificates.

Notation as in Rounds 53–54 (`research/round-53-twfam.md`, `research/round-54-twfam.md`). T = x⁵y², t = XYYYXyy,
φ = (x ↦ yxx, y ↦ x), Ḡ₅ = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, ρ̄₅ = (x ↦ a, y ↦ b) (kills N_T), ρ̄₅φ = (x ↦ ba², y ↦ a) (kills N_t),
C = ρ̄₅(c₅). For a third partner (t₂, β, P′): N₃ = ⟨⟨t₂⟩⟩, d₂ = β⁻¹(c_{P′}), H₁ = ρ̄₅(N₃), H₂ = ρ̄₅φ(N₃), K_i = [Ḡ₅, H_i],
Gt_i = Ḡ₅/K_i, r₁ = ρ̄₅(t₂), r = r₂ = ρ̄₅φ(t₂), D₁ = ρ̄₅(d₂), D = D₂ = ρ̄₅φ(d₂).
**Theorem C** (Round 53, proved): a member w ∈ W_t with third partner (t₂, β) and data row ab w = ε₃ ab d₂ + k ab t₂ exists
iff D_i^{ε₃} r_i^k ~ C^{e_i} in Gt_i for i = 1, 2 (e₁ = det(ab w, (5,2)), e₂ = det(ab φ(w), (5,2))).
nf k₀.k₁.….k_n denotes a^{k₀} b a^{k₁} b ⋯ b a^{k_n}.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **Survivor 3 decided: t₂ = XXYXYXXYxyxyxxyxyxY (P′ = 5) is a third partner of members, in all four frames and all eight data rows.** Side 1: Ḡ₅/H₁ ≅ D₁₀ (multiplier 0), automatic. Side 2 (Ḡ₅/H₂ is not known to be finite) follows from one exact identity in Ḡ₅: **D = Q·C·(a r a⁻¹)·Q⁻¹** (frame 0), Q = nf 0.3.2.3.3.2.3.3.2.3.3.0. As r is central in Gt₂, D r⁻¹ ~ C there; all other rows follow (§1). | **proved** (Theorem C + the identities) + **computed**, two independent checks of the 8 identities in `certificates/round55_twfam_s3_identities.txt`: normal forms in Ḡ₅ (`round55_twfam_check.py s3`: "8 identities OK; frames 4, every data row of every frame covered") and exact matrices in the Hecke group H₅ ≅ ℤ/2 ∗ ℤ/5, a faithful image of Ḡ₅ (`round55_twfam_hecke.py`: "8 identities OK") |
| 2 | **An explicit survivor-3 member**: 9,800 letters, ab = (−3, −1) (type B), frame 0, row (1, −1). | **computed**: w ∈ C₅, φ(w) ∈ C₅, β(w) ∈ C₅ for all four frames, three key implementations (`round53_twfam_verify.py`) |
| 3 | **Census of the 14 Round-40 parity survivors complete: members for 13, none for XXXXYXXXXYxyxxxxyxY.** (R53: 10 yes, 1 no; R54: survivors 1 and 2 yes; now survivor 3 yes.) | **proved** (Theorem C; R53, R54, #1) |
| 4 | **One GL(2,29) pair certifies that XXXXYXXXXYxyxxxxyxY has no member**: Â = [[0,28],[1,5]], B̂ = [[24,24],[28,5]], Â⁵ = B̂² = I, r(Â,B̂) scalar (so a ↦ Â, b ↦ B̂ factors through Gt₂), and tr(D^{ε₃} r^k) ≠ tr(C^{e₂}) for all 16 rows of all four frames. Replaces Round 53's degree-320 permutation certificate. | **proved** (necessity half of Theorem C) + **computed**, two independent checks: `round55_twfam_check.py sep` ("16 separations OK; frames 4, every data row of every frame separated") and GAP (`round55_twfam_gl2check.sh`: "16 SEP lines OK, 0 bad") |
| 5 | **The 882,376-letter member** (Round 54, survivor 1, t₂ = XXXXYXXYXXYXXYXXYXXYXXY, P′ = 7): **t₂ ≁ T^{±1}, t₂ ≁ t^{±1}, t ≁ T^{±1} in G_w.** A = [[0,10],[1,1]], B = [[5,4],[8,0]] ∈ SL(2,11): w(A,B) = I, tr t₂ = 1, tr T = 0, tr t = 5. | **computed**: `round55_twfam_sepfast.py`; `round36_coord_sepcheck.py` "3 MAT OK, ALL OK"; a separate plain-Python evaluation of w(A,B) agrees |
| 6 | **Explicit members for both partners that had none.** XXYXXYXyxxyXY (A₅ side; K₁ has index 120 in Ḡ₅′): **all four frames**, 19,134 / 22,156 / 16,306 / 15,284 letters. XXYXXYXXYXyxxyxxyXY (P′ = 7, side 2 C₂): 107,476 letters, frame 0, row (1, 0). Methods: short-relator atoms, a conjugator ball, and short N₃ elements (§2). | **computed**: keys True in all four frames of the partner, three implementations, for each member |
| 7 | **Separations in all new members** (table in §3): every pair t₂/T, t₂/t, t/T is separated, first primes 3–31. | **computed**: 18 + 3 MAT lines, `round36_coord_sepcheck.py` ALL OK |
| 8 | **The SL(2,q)∘C₄ test** (a ↦ (A, α), b ↦ (B, 1) into (SL(2,q) × ℤ/4)/⟨(−I,2)⟩ with r central; these factor through Gt_i) reproduces the census: over q ≤ 100 and all 14 partners it separates exactly the 16 side-2 rows of XXXXYXXXXYxyxxxxyxY and no other of the 88 + 88 rows. For survivor 3 (q ≤ 211, 148 representations) it separates nothing (4 undecided, trace ±2). | **computed** (`results/round55_twfam_cent.txt`) |
| 9 | Survivor 3 in E_ψ = Ḡ₅/[Ḡ₅, ker ψ] (the largest central extension through ψ) for its A₆ (two epimorphisms, \|E_ψ\| = 21,600) and PSL(2,11) (\|E_ψ\| = 13,200) images: r central, all 8 rows conjugate (control without r^k: not conjugate). Consistent with #1. | **computed** (GAP, `results/round55_twfam_epsi.txt`) |
| 10 | ⟨a, b \| a⁵, b², r⟩ (survivor 3) has 16 irreducible SL(2,ℂ) characters: 8 in SU(2), 8 non-real, none in SL(2,ℝ). So the rotation-number refinement of Theorem C has nothing to test here. | **computed** (mpmath, 60 digits; `results/round55_twfam_rot.txt`) |
| 11 | **Survivor 2 (XXXYXXXYXXYXXYXXYXXYXXY) still has no explicit member** (existence is proved, Round 54). Side 1 is easy. On side 2 the beam found no N₃ element with image (a^k b)² or any image of ≤ 4 b's. The six elements found with ≤ 6 b's are squares of 3-b elements, and they normally generate a subgroup of index 1200 in Ḡ₅ instead of H₂ (index 10), so their atoms cannot reach h (§4). | **computed** (negative; GAP order 1200) |
| 12 | **Decisive question 3: open.** No member-uniform separating family was found. Elementary reduction: one representation ρ: G_w → SL(2,ℂ) with tr ρ(t) ≠ tr ρ(T) already proves t ≁ T^{±1}; abelian and reducible (metabelian) representations never give it (Lemma M), so irreducible ones are needed (§5). | **open**; the reduction is **proved** (elementary) |

## 1. Survivor 3: the identity that decides it

Survivor 3 is t₂ = XXYXYXXYxyxyxxyxyxY, P′ = 5, with four frames (Round 53, `results/round53_twfam_frames9.txt`):

| frame (β) | D = ρ̄₅φ(d₂) up to conjugacy | data rows (ε₃, k, e₁, e₂) |
|---|---|---|
| 0: (xxxyxxy, YXXYXXXYXXX) | [a, b] = aba⁴b | (1, −1, −1, 1), (−1, 1, 1, −1) |
| 1: (YXXYXXX, xxxyxxxyxxy) | [a, b] | (1, 1, 1, −1), (−1, −1, −1, 1) |
| 2: (xxxyxxy, YXXYXXYXXX) | C | (1, 2, 1, −1), (−1, −2, −1, 1) |
| 3: (YXXYXXX, xxxyxxyxxy) | C⁻¹ | (1, −2, −1, 1), (−1, 2, 1, −1) |

r = ρ̄₅φ(t₂) = nf 3.3.2.2.3.4.3.3.2.3.3.1 (11 b's; cyclic exponents (4,3,2,2,3,4,3,3,2,3,3)); C has 17 b's.

**Side 1.** Ḡ₅/H₁ ≅ D₁₀ (GAP: order 10, `StructureDescription` D10), which has trivial Schur multiplier. So Theorem C's side-1
condition reduces to D₁^{ε₃} ~ C^{e₁} in D₁₀. Both are reflections: C has 17 b's, and D₁^{ε₃} has odd b-count because
(ab w)_y ∈ {±1, ±3} is odd while r₁ ∈ H₁ has even b-count. All reflections of D₁₀ are conjugate, so the condition holds for every
data row (the argument Round 54 used for survivor 2).

**Side 2, the key identity.** In Ḡ₅ (an exact equality, not only modulo K₂), for the frame-0 element D:

  D = Q · C · (a r a⁻¹) · Q⁻¹,  Q = b a³ b a² b a³ b a³ b a² b a³ b a³ b a² b a³ b a³ b  (nf 0.3.2.3.3.2.3.3.2.3.3.0).

In Gt₂ the element r is central, so D = Q (C r) Q⁻¹, that is **D r⁻¹ ~ C**. This is row (1, −1) of frames 0 and 1 (the same D up to
conjugacy); its inverse is row (−1, 1). Next, [a, b] = aba⁴b is conjugate to its inverse ba b a⁴ in Ḡ₅ (same cyclic exponents (1, 4)),
so C r ~ D ~ D⁻¹ ~ (C r)⁻¹ = C⁻¹ r⁻¹ in Gt₂, hence **C r² ~ C⁻¹**. This is row (1, 2) of frame 2 (D ~ C) and row (−1, 2) of frame 3
(D ~ C⁻¹). The remaining two rows are their inverses. So all eight rows satisfy side 2, and by Theorem C members exist. ∎

The certificate file gives, for each of the 8 rows, a conjugator Q and a factor list (C^{e₂} once, and conjugates g r^{±1} g⁻¹
with exponent sum −k) whose product is Q⁻¹ (D^{ε₃} r^k) r^{−k} Q in Ḡ₅. Frames 2 and 3 use two r-faces (g = a and
g = nf 0.2.2.3.2.2.3.2.2.3.3.2.3.3.2.3.3.1). `round55_twfam_check.py` recomputes d₂ = β⁻¹(c₅) from each spec, checks β∘β⁻¹ = id
and β(t₂) ~ T^{±1}, solves the abelian equations for all data rows, and multiplies out every identity in its own Ḡ₅ normal
form. `round55_twfam_hecke.py` evaluates the same identities as exact matrices over ℤ[λ], λ = 2cos(π/5), with a ↦ [[0,−1],[1,λ]],
b ↦ [[0,−1],[1,0]]. These matrices generate the Hecke group H₅ ≅ ℤ/2 ∗ ℤ/5, so the map is faithful (Hecke), and equality up to sign
in PSL(2,ℝ) is equality in Ḡ₅.

How it was found: a one-face search (C^{e}·g r^{s}g⁻¹ ~ V r^{s} in Ḡ₅ for g in a ball, `round55_twfam_s3.py`). The E_ψ and
SL(2,q)∘C₄ tests (#8, #9) had already pointed to "conjugate".

**Explicit member (#2).** The identity gives the side-2 correction as a single commutator n₂ = [t₂^σ, U], where U ∈ N_T lifts
Q⁻¹a under ρ̄₅φ (built from Round 54's N_T elements with exact images a, b; |U| = 1,463). Then ρ̄₅φ(w₀ n₂) ~ C^{e₂} exactly.
Side 1 uses Round 54's folding with atoms ĝ[n_s, m]ĝ⁻¹, but with m ∈ N₃ such that ρ̄₅(m) = (ab)² exactly (98 letters). The 350
radius-1 atoms fold to the 5-vertex graph of K₁ (index 5 in Ḡ₅′), and h₁ has 26 b's. Total time 50 s.

## 2. Explicit members for the partners that had none

`round55_twfam_build.py` extends Round 54's exact construction in three ways:

* **short-relator atoms**: an element m ∈ N₃ whose image is exactly a short relator of the side group (D₁₀: (ab)²; A₅: (ab)³;
  trivial group: b), found once by Round 54's beam search (`round55_twfam_nfind.py`). With m = t₂ alone the atoms have long images
  and do not fold to finite index;
* **short N₃ elements** (`round55_twfam_nfind.py --short`): any m ∈ N₃ whose image has at most MAXB b's;
* **a conjugator ball** (`--Rg`): h = C₀⁻¹ g X g⁻¹ is tried for all g in a ball of Ḡ₅, not only for the rotations of the target
  word. In the A₅ case (|Gt₁| = 1200) no rotation works.

| partner | side groups | what made it work | frame, row | \|w\| | type |
|---|---|---|---|---|---|
| XXYXXYXyxxyXY (P′ = 5) | side 1 A₅ (M = ℤ/2), side 2 D₁₀ | m₁ with ρ̄₅-image (ab)³ (117 letters), m₂ with ρ̄₅φ-image (ab)² (83); radius-3 atoms (4,860 / 4,770); conjugator ball of 530 | 0, (1, −1) | 19,134 | B |
| | | same | 2, (1, 0) | 16,306 | B |
| | | same | 3, (1, 0) | 15,284 | B |
| | | radius 4 (19,490 side-1 atoms fold to 120 vertices, the index of K₁) | 1, (1, 1) | 22,156 | B |
| XXYXXYXXYXyxxyxxyXY (P′ = 7) | side 1 trivial, side 2 C₂ (K₂ = Ḡ₅′) | m₁ with image b (213 letters); four m₂ with images b a^k b a^k (k = 1..4, 116–134 letters); radius 1, both graphs fold to 1 vertex | 0, (1, 0) | 107,476 | B |

At radius 1 (rotations only) and radius 2 (530 conjugators) the A₅ side folded to 63 and 112 vertices and h was not in the
subgroup. At radius 3 the graph has 130
vertices (not 120, so the atoms generate a proper subgroup of K₁), but h lies in it for frames 0, 2 and 3. At radius 4 the
side-1 graph has 120 vertices, consistent with the atoms generating K₁ (completeness of the graph was not checked), and frame 1
works too.

## 3. Separations: the 882k member and the new members

`round55_twfam_sepfast.py` is `round52_twfam_sep_np.py` (same pair enumeration, one (A, B) per trace triple, same MAT output)
with a faster evaluation of long words. The word is read in blocks of 6 letters, using a table of all 972 reduced 6-letter words
for every pair. Each chunk is then multiplied by a balanced tree of vectorised products. On the 882k member the search up to p = 11
takes 15 s; in Round 54 the letter-by-letter evaluation was stopped at the time limit. `--selftest` compares the evaluators on
random words.

| member | \|w\| | type | first separating p (t₂/T, t₂/t, t/T) |
|---|---|---|---|
| XXXXYXXYXXYXXYXXYXXYXXY (survivor 1, P′ = 7), Round 54, frame (y, YYx) | 882,376 | A | (11 S, 11 S, 11 S) |
| XXYXYXXYxyxyxxyxyxY (survivor 3), frame 0, row (1, −1) | 9,800 | B | (23 P, 31 S, 23 P) |
| XXYXXYXyxxyXY, frame 0, row (1, −1) | 19,134 | B | (7 S, 7 P, 7 P) |
| XXYXXYXyxxyXY, frame 2, row (1, 0) | 16,306 | B | (7 P, 7 S, 7 P) |
| XXYXXYXyxxyXY, frame 3, row (1, 0) | 15,284 | B | (31 P, 3 S, 3 S) |
| XXYXXYXyxxyXY, frame 1, row (1, 1) | 22,156 | B | (7 S, 7 S, 7 S) |
| XXYXXYXXYXyxxyxxyXY (P′ = 7), frame 0, row (1, 0) | 107,476 | B | (7 P, 7 P, 7 P) |

K = S: w(A,B) = I and tr u ≠ tr v; K = P: w(A,B) = ±I and tr u ≠ ±tr v. At p = 11 the 882k member has 14 representations
with w = ±I, of which 4 separate each pair.

## 4. Survivor 2 (XXXYXXXYXXYXXYXXYXXYXXY): still no explicit member

Members exist (Round 54, Theorem C; side 2 is D₁₀). Side 1 (Ḡ₅/H₁ = 1) is easy: m ∈ N₃ with ρ̄₅(m) = b exactly (205 letters).
Side 2 (r has 16 b's) fails. No m ∈ N₃ with image (a^k b)², k = 1..4, was found (beam 200, depth 8), and none with an image of at most
4 b's (beam 150, depth 6). With ≤ 6 b's (beam 200, depth 7) six elements of 52–108 letters were found. Their images are
(b a³ b a² b a)², (b a² b a³ b a)² and four similar squares of 3-b elements, which are reflections in D₁₀. GAP shows that
Ḡ₅/⟨⟨these six⟩⟩ has order 1200, so they normally generate a subgroup of index 120 in H₂. Their atoms fold to 231 (radius 1)
and 416 (radius 2) vertices; with t₂ added, 670 (radius 1), and radius 2 with t₂ exceeded 3 GB. With t₂ alone the atoms fold to
488 (radius 1) and 1,885 (radius 2) vertices, not 5. The same
search also found no a^k (k = 1..4) for XXYXXYXXYXyxxyxxyXY, where the short-element mode then succeeded (#6).
**What should work:** a van Kampen diagram for (ab)² over ⟨a, b | a⁵, b², r⟩. The quotient is D₁₀, so the Cayley complex is finite.
A Todd–Coxeter enumeration that records its deductions (as in modified Todd–Coxeter) yields (ab)² as an explicit product of
conjugates of r^{±1}, which lifts to N₃. The b-count beam does not see this structure. A first prototype,
`round55_twfam_vk.py`, uses Reidemeister–Schreier and Tietze elimination with tracked certificates. It removes the 7 Schreier
generators coming from a⁵ and b², then stalls at the 4 free generators of H₂: no conjugate of r contains a generator exactly once.
Its greedy fallback (products of two relators) did not finish in 10 minutes.

## 5. Decisive question 3 (a member-dependent separating family)

* **Reduction (proved, elementary).** If ρ: G_w → SL(2,ℂ) has tr ρ(t) ≠ tr ρ(T), then t ≁ T^{±1} in G_w, because trace is a class
  function and tr X⁻¹ = tr X in SL₂. Reduction modulo primes (Chebotarev) is needed only to turn this into finite certificates. If
  tr ρ(t) ∓ tr ρ(T) are non-zero algebraic numbers, all but finitely many primes of the field of definition give PSL(2, 𝔽_q)
  separations. The same holds for t₂.
* **What cannot work.** G_w^{ab} ≅ ℤ, with T ↦ ±1 and t ↦ ±1. Abelian representations g ↦ diag(λ^{ψ(g)}, λ^{−ψ(g)}) give equal
  traces. Non-abelian reducible ones (Burde–de Rham type, at roots of the Alexander polynomial) are metabelian, so by Lemma M
  (Round 54) they never separate either. A uniform separation needs irreducible representations of G_w that depend on the member.
  Theorem C's quotients cannot supply them: they factor through ρ̄₅ (where T ↦ 1) or ρ̄₅φ (where t ↦ 1), and w is not even
  trivial there. They describe which members exist, not G_w.
* **Evidence.** Every member tested in Rounds 51–55 is separated, now including the 882k member (first prime 11, no later than
  members 10–100 times shorter). The first primes range from 3 to 31 with no pattern.
* **Lead (heuristic).** Deform from a reducible metabelian character at a simple root of the Alexander polynomial into the
  irreducible part (Heusener–Porti–Suárez). If the first-order variation of tr t − tr T is non-zero along that deformation, there
  is a separating irreducible character. Fox calculus for Δ_w is linear in |w|, so this is computable for all members.

## 6. Reproduction

```
cd /home/user/ac-conjecture-proof
# survivor 3: identities, independent checks (normal forms; Hecke group)
python3 experiments/round55_twfam_s3.py --cert certificates/round55_twfam_s3_identities.txt
python3 experiments/round55_twfam_check.py s3 certificates/round55_twfam_s3_identities.txt
python3 experiments/round55_twfam_hecke.py certificates/round55_twfam_s3_identities.txt
# XXXXYXXXXYxyxxxxyxY: GL(2,29) certificate, Python check and GAP check
python3 experiments/round55_twfam_centcert.py 30 XXXXYXXXXYxyxxxxyxY
python3 experiments/round55_twfam_check.py sep certificates/round55_twfam_noP5_gl2.txt
bash experiments/round55_twfam_gl2check.sh certificates/round55_twfam_noP5_gl2.txt
# SL(2,q)oC4 test, characters, E_psi
python3 experiments/round55_twfam_cent.py 211 2 XXYXYXXYxyxyxxyxyxY
python3 experiments/round55_twfam_cent.py 100 2 <the 14 census partners>     # and side 1
python3 experiments/round55_twfam_rot.py 2 XXYXYXXYxyxyxxyxyxY
gap -q -o 4g experiments/round55_twfam_epsi.g < /dev/null    # prepend S3WORDS / LIST (see its header)
# members (EXACT3=1 as in Round 54)
EXACT3=1 python3 experiments/round55_twfam_build.py OUT XXYXXYXyxxyXY:xxy:YXYXX:xyx:XYXXY:5 1 -1 --m1 1.1.1.0 --m2 1.1.0 --R 3 --Rg 3
python3 experiments/round55_twfam_nfind.py M.txt XXYXXYXXYXyxxyxxyXY:xxxy:YXXYXXX:xyx:XYXXYXXY:7 rho5phi 150 6 --short 4 2
EXACT3=1 python3 experiments/round55_twfam_build.py OUT XXYXXYXXYXyxxyxxyXY:xxxy:YXXYXXX:xyx:XYXXYXXY:7 1 0 --m1 0.0 --mw2 M.txt --R 1 --Rg 2
# memberships and separations; coordinator checker
bash experiments/round55_twfam_sep.sh MEMDIR CERT 31
python3 experiments/round55_twfam_sepfast.py --selftest
python3 experiments/round36_coord_sepcheck.py certificates/round55_twfam_sep.txt
zcat certificates/round55_twfam_sep_m882.txt.gz > /tmp/m882.txt; python3 experiments/round36_coord_sepcheck.py /tmp/m882.txt
```

## 7. Files

* `experiments/`: `round55_twfam_cent.py` (SL(2,q)∘C₄ test), `round55_twfam_centcert.py` (GL(2,q) certificates),
  `round55_twfam_check.py` (independent checker, modes s3 / sep), `round55_twfam_hecke.py` (Hecke-group check),
  `round55_twfam_gl2check.sh` (GAP check), `round55_twfam_epsi.g` + `round55_twfam_s3words.g` (E_ψ), `round55_twfam_rot.py`
  (characters, rotation test), `round55_twfam_s3.py` (survivor-3 identities and member), `round55_twfam_build.py`,
  `round55_twfam_nfind.py` (members), `round55_twfam_sepfast.py`, `round55_twfam_sep.sh` (separations), `round55_twfam_vk.py`
  (van Kampen prototype, §4; no output yet).
* `certificates/`: `round55_twfam_s3_identities.txt`, `round55_twfam_noP5_gl2.txt`, `round55_twfam_members.txt.gz` (member
  words), `round55_twfam_sep.txt` (MAT lines of the new members), `round55_twfam_sep_m882.txt.gz` (MAT lines of the 882k member).
* `results/`: `round55_twfam_cent.txt`, `round55_twfam_epsi.txt`, `round55_twfam_rot.txt`, `round55_twfam_build.txt` (build and
  search logs), `round55_twfam_sep.txt` (membership and separation logs).

## 8. Limits

* Theorem C is Round 53's (proved there). This round's existence claims rest on it, together with the doubly checked identities
  (survivor 3) and the doubly checked GL(2,29) pair (non-existence for XXXXYXXXXYxyxxxxyxY). Survivor 3's side 1 uses Theorem C's
  reduction for side groups with trivial multiplier.
* The explicit members are computed objects, verified by three key implementations. Separations are finite-quotient certificates
  and prove only non-conjugacy. No elimination.
* No Lean file this round.

## 9. Leads for Round 56

1. **Make every census partner explicit, and short.** Replace the b-count beam with a coset enumeration over ⟨a, b | a⁵, b², r⟩
   that records its deductions (modified Todd–Coxeter). It yields any element of H_i (e.g. (ab)², a, (ab)³) as an explicit
   product of conjugates of r^{±1}, so there are short-relator atoms for every finite side group. That gives survivor 2's member
   at once. Together with one-face identities (as for survivor 3, where side 2 became a single commutator), it gives members of a
   few thousand letters. The insertion shortener inside N_T ∩ N_t ∩ N₃ asked for this round was not run.
2. **Hunt for late-separating members (decisive question 2).** First separating primes now range from 3 to 31; the survivor-3
   member (t₂/t at 31) and XXYXXYXyxxyXY frame 3 (t₂/T at 31) are the latest. Members are now cheap: 15–100 s each, and
   `round55_twfam_sepfast.py` separates even 882k letters in seconds. Build many members per partner, frame and row and rank them
   by first separating prime. For a member with no separation up to p ≈ 50, search for a conjugacy t₂ ~ T^{±1} or t ~ T^{±1}
   in G_w (e.g. Knuth–Bendix on ⟨x, y | w⟩); a conjugacy would eliminate E562.
3. **Decisive question 3 through metabelian deformations.** Compute Alexander polynomials Δ_w of the members (Fox calculus, linear
   in |w|). At a simple root, deform the reducible metabelian character into irreducible ones and compute the first-order
   variation of tr t − tr T and tr t₂ − tr T. If it is non-zero for structural reasons, for instance for every member of the form
   w₀·(atoms) with a fixed base w₀, this gives the member-uniform separation that Lemma M says must be non-metabelian.
