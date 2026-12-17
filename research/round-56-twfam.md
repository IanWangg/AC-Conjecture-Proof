# Round 56 — twfam: survivor 2 made explicit, members at scale, nearly SL(2)-blind members

**No disproof is claimed.** E562 is not eliminated. No conjugacy t₂ ~ T^{±1}, t₂ ~ t^{±1} or t ~ T^{±1} was found in any
G_w = ⟨x, y | w⟩. Every member examined this round has all three pairs separated, by SL(2, p) / PSL(2, p), S₅–S₇
or PSL(3, 3) / PSU(3, 3) (computed; independently checked certificates exist for every late member and for samples). The checker `experiments/round36_coord_sepcheck.py` returns "102 MAT OK, 31 PERM OK,
ALL OK" on the combined certificate file (§5). There is no Lean file this round.

Notation as in Rounds 53–55 (`research/round-55-twfam.md`). T = x⁵y², t = XYYYXyy, φ = (x ↦ yxx, y ↦ x),
Ḡ₅ = ℤ/5 ∗ ℤ/2 = ⟨a⟩ ∗ ⟨b⟩, ρ̄₅ = (x ↦ a, y ↦ b), ρ̄₅φ = (x ↦ ba², y ↦ a), C = ρ̄₅(c₅). For a third partner
(t₂, β, P′): N₃ = ⟨⟨t₂⟩⟩, H₁ = ρ̄₅(N₃), H₂ = ρ̄₅φ(N₃), K_i = [Ḡ₅, H_i], Gt_i = Ḡ₅/K_i, r = ρ̄₅φ(t₂).
nf k₀.k₁.….k_n denotes a^{k₀} b a^{k₁} b ⋯ b a^{k_n}. "Separated" means: not conjugate, up to inversion, in G_w.

## Results

| # | Result | Label |
|---|---|---|
| 1 | **Survivor 2 (t₂ = XXXYXXXYXXYXXYXXYXXYXXY, P′ = 5) has an explicit member**: frame 0 (Xy, YxYxx), data row (ε₃, k) = (1, 0), **203,116 letters**, ab = (−7, −3). Round 55 listed survivor 2 as the last census partner without an explicit member, so all 13 census partners with members now have explicit ones. The member is not short: no shortening was done. | **computed**: `round53_twfam_verify.py` (three key implementations, both frames of the partner) all True; `certificates/round56_twfam_members.txt.gz` |
| 2 | **The missing side-2 ingredient.** Explicit m ∈ N₃ with ρ̄₅φ(m) exactly (ab)² = 1.1.0, 2.2.0, 3.3.0, 4.4.0 (644, 1,314, 2,000 and 2,630 letters). Round 55's beam found no N₃ element whose image has ≤ 4 b's. Method: H₂ is free of rank 4 with an explicit basis γ₁..γ₄ (§1.1). Stallings folding of 150 conjugates of t₂ and of Round 55's six short N₃ elements gives the bouquet, so they generate H₂. A tracked Nielsen reduction writes each γ_j as a product of 12–13 of these conjugates. | **proved** (§1.1: rank, basis, \|Gt₂\| = 50) + **computed** (each m re-checked: exact image, N₃ membership in frame 0; `certificates/round56_twfam_s2_n3.txt`) |
| 3 | **Survivor 2's member is separated.** One pair (A, B) ∈ SL(2, 13) with w(A, B) = ±I separates t₂/T, t₂/t and t/T (P kind). | **computed**: 3 MAT lines; checker "3 MAT OK, ALL OK" |
| 4 | **The modified Todd–Coxeter enumeration** (`round56_twfam_mtc.py`) records a proof for every table entry and coincidence. It is correct on test presentations: D₁₀, the trivial group and order 60, with every recorded proof re-evaluated. It does **not** scale to survivor 2. Over ⟨a, b ; a⁵, b², r⟩, a group of order 10 (cosets of 1), it passed 200k cosets / 4.5 GB; the self-test now stops at 50k cosets. With Round 55's six short relators added (order 1200), the stored proofs exhausted memory. Item 2 replaces it. | **computed** (negative result; `python3 experiments/round56_twfam_mtc.py --selftest`) |
| 5 | **Members at scale.** There are 1,200 insertion members w′ = cred(w·n), n = g[[uTu⁻¹, vtv⁻¹], z t₂ z⁻¹]g⁻¹ ∈ N_T ∩ N_t ∩ N₃ ∩ [F₂, F₂], on 4 bases (survivor 3 twice, TRI3582, TRIB9334, A262), plus 600 on four further census members (§2.1), 1,800 in all. Each member is ranked by the first prime p ≤ 43 (53) at which SL(2, p) / PSL(2, p) separates t₂/T, t₂/t and t/T. Between 0 % and 1.6 % of the members of a run are not fully separated by p = 43. | membership of every insertion in N_T ∩ N_t ∩ N₃: **proved** (n is a product of commutators of elements of these normal subgroups) and **computed** (re-checked by the script; keys of base and of sample members re-checked); ranks **computed** (`round56_twfam_scale.py`, logs `results/round56_twfam_scale_logs.txt.gz`) |
| 6 | **Every late member is separated** (table in §3). The latest SL(2) primes are 47 and 53. Member #120 of survivor 3 (seed 1, 9,902 letters) has **no** SL(2, p) / PSL(2, p) separation of any pair for p ≤ 53, but S₇ separates all three pairs. Member #26 (seed 2, 9,910 letters): S₇ separates t₂/T and t/T; S₅–S₇ fail on t₂/t, which is separated in SL(2, 47). Member #118 needed PSL(3, 3) (item 9). | **computed**: MAT and PERM lines in `certificates/round56_twfam_sep.txt.gz`; checker ALL OK (§5) |
| 7 | **Nearly SL(2)-blind members.** For #120, every irreducible SL(2, 𝔽_p) representation with p ≤ 53 has tr x = tr y = 0. There are 6 of them at each of p = 13, 29, 41 and 43, exactly the primes ≡ ±1 (mod 7) up to 53, and none at the other 11 primes; 6 = 3 characters × 2 sign choices, and \|Δ_w(−1)\| = 7. Such representations have binary dihedral, hence metabelian, image and never separate (Lemma M′, §4). The other late members show the same thin SL(2) picture: a few dihedral-type points, or a constant family with image of order 24 (A286, TRIB #228), and the first separating irreducible representations appear only at p = 37–53. | Lemma M′ **proved**; census **computed** (`round56_twfam_escalate.py`, `round56_twfam_irrshow.py`, `round56_twfam_alex.py`) |
| 8 | **Decisive question 3: theory.** (a) Lemma M′. (b) The irreducible SL(2, ℂ)-characters of G_w are cut out by 3 equations in the 3 coordinates (tr x, tr y, tr xy). Nothing forces a curve, unlike for knot groups. The irreducible 𝔽_p-point counts of the late members stay bounded (at most 20) while the reducible ones grow like p, so the suggested deformation along a curve through a metabelian character has, in these cases, no curve to follow. (c) If all irreducible SL(2, ℂ)-characters of a member are binary dihedral, then no SL(2, ℂ)-representation separates any pair. The same holds for SL(2, 𝔽_q)-points that lift to characteristic 0. #120 is evidence that such members exist, so a member-uniform separation probably cannot use SL(2) alone (S₇ worked for #120, PSL(3, 3) for #118). | (a) **proved**; (b) **computed** counts + **heuristic** reading (not a proof for any member); (c) **proved** as a conditional statement; that #120 satisfies its hypothesis is **heuristic** |
| 9 | **The hardest member needed PSL(3, 3).** Member #118 of XXYXXYXyxxyXY (frame-0 base, seed 2; 19,214 letters; keys True in all four frames, three implementations). S₇ separates t₂/T and t/T. t₂ vs t is **not** separated by SL(2, p) / PSL(2, p) for p ≤ 53; at p = 47 and 53 there is no irreducible SL(2, 𝔽_p)-point at all. Nor is it separated by S₅–S₇ cycle types, and G_w has no epimorphism onto PSL(2, q) for q = 8, 9, 16, 25, 27, 32. The unique epimorphism onto **PSL(3, 3)** (13 points) separates it, and so does PSU(3, 3). No conjugacy search was needed. | **computed**: PERM line, checker OK; GAP `GQuotients` + `IsConjugate` (`round56_twfam_gquot.g`); `results/round56_twfam_m118.txt` |
| 10 | **Rank-2 targets separate every SL(2)-hard pair tested.** PSL(3, 3) (13 points) or PSU(3, 3) separates the hardest pair of each of six late members: #120 t/T (PSL(3, 3)), A286 t/T (PSU(3, 3)), TRIB #228 t₂/T (PSL(3, 3)), S3 seed 2 #26 t/t₂ (PSU(3, 3)), TRI #26 t/T (both) and #118 t₂/t (both). Each of these pairs needed p ≥ 37 in SL(2, p) or was never separated there. **But on a whole run they are not special:** over all 250 members of the A262 run, PSL(3, 3) or PSU(3, 3) separates t/T for 154 (62 %), at about the same rate whatever the first SL(2) prime of the member (§3.1). On 61 TRI3582 members, all three pairs are separated for 19 (31 %). So they act as one more independent family of quotients, not a uniform separation. | **computed**: 7 PERM lines (PSU(3, 3) restricted to its 63-point orbit), checker OK. Run statistics: GAP (`results/round56_twfam_rank2.txt`, `results/round56_twfam_rank2_tri.txt`); separations of a 3-member sample re-checked by the Python checker (5 PERM OK) |

## 1. Survivor 2: an explicit member

### 1.1 Structure of H₂ and Gt₂ (proved)

For survivor 2, r = ρ̄₅φ(t₂) has 16 b's and a-exponent sum 46 ≡ 1 (mod 5). H₂ = ⟨⟨r⟩⟩ has index 10 with
Q = Ḡ₅/H₂ ≅ D₁₀ (Rounds 54–55).

* **M = ker(Ḡ₅ → ℤ/2, a ↦ 0, b ↦ 1)** is ⟨p, q⟩ with p = a and q = bab, and M ≅ ℤ/5 ∗ ℤ/5 (Reidemeister–Schreier, transversal {1, b}).
  H₂ ⊂ M is the kernel of M → ℤ/5, p ↦ 1, q ↦ −1. This map is injective on every conjugate of the two free factors, so
  H₂ is free by Kurosh. Its Euler characteristic is 5·χ(M) = 5·(1/5 + 1/5 − 1) = −3, so its rank is 4.
* **Basis.** With transversal {p^s}, the Schreier generators are γ_s = p^s q p^{1−s} (s = 0..4). The single relation, from q⁵ = 1,
  is γ₀γ₄γ₃γ₂γ₁ = 1. So γ₁, …, γ₄ is a free basis and γ₀ = γ₁⁻¹γ₂⁻¹γ₃⁻¹γ₄⁻¹. Also (ab)² = a·bab = pq = γ₁.
* **|Gt₂| = 50.** H₂(Ḡ₅) = 0, so the 5-term sequence gives 0 → H₂(Q) → H₂/K₂ → ker(ℤ/10 → Q^{ab}) → 0. With Q = D₁₀
  (Schur multiplier 0, Q^{ab} = ℤ/2) this gives |H₂/K₂| = 5 and |Gt₂| = 50. In particular [Ḡ₅′ : K₂] = 5.
  GAP's coset enumeration of Gt₂ did not finish, so this argument replaces it.

### 1.2 Short N₃ elements with prescribed images (`experiments/round56_twfam_h2fold.py`)

The rewriting `to_h2` maps h ∈ H₂ (a normal form) to a reduced word in γ₁..γ₄. The generators are the conjugates
g·s^{±1}·g⁻¹ of s ∈ {r, ρ̄₅φ(e₁), …, ρ̄₅φ(e₆)}, where e₁..e₆ are Round 55's six short N₃ elements and g runs over a ball of
radius 1. Each generator is rewritten, and the Stallings folding of the 150 resulting words is the one-vertex bouquet with
4 loops, so they generate H₂. A greedy Nielsen reduction that records every product (cap 600 letters) then writes
γ₁..γ₄ as products of 12, 13, 13 and 12 generators. A target h is a word in the γ's, and so a product of
conjugates. Each factor lifts to F₂ as lift(g)·M^{±1}·lift(g)⁻¹, with M = t₂ or e_i, which lies in N₃. The script asserts that
the product has ρ̄₅φ-image exactly h, and re-checks N₃ membership.

| target (nf) | element | conjugates | \|m\| |
|---|---|---|---|
| 1.1.0 | (ab)² = γ₁ | 12 | 644 |
| 2.2.0 | (a²b)² | 25 | 1,314 |
| 3.3.0 | (a³b)² | 38 | 2,000 |
| 4.4.0 | (a⁴b)² | 50 | 2,630 |

Without the six short elements, the conjugates of r alone at radius 1, 2 and 3 fold to 375 vertices, 1,344 vertices and a
MemoryError: at these radii they do not generate H₂. Expressions read off the folding tags instead of the Nielsen record had
28,281 conjugates (2 million letters), so the Nielsen record is the step that makes this work.

### 1.3 The member

`EXACT3=1 python3 experiments/round55_twfam_build.py OUT XXXYXXXYXXYXXYXXYXXYXXY:Xy:YxYxx:xxy:xxyx:5 1 0 --m1 0.0 --mw2 certificates/round56_twfam_s2_n3.txt --R 1 --Rg 2`
(Round 55's exact builder; it reads only the four `M` lines, which are the elements of §1.2). The builder starts from a
184-letter w₀ with e₁ = e₂ = 1. Re-running this command, and the h2fold command of §6 from the certificate's `S` lines,
reproduces the four `M` lines and the 203,116-letter word exactly (`results/round56_twfam_build.txt`).

* Side 1: the builder finds an N₃ element with ρ̄₅-image b (205 letters). 250 atoms fold to 1 vertex; h has 72 b's; the atom word
  has 57 atoms.
* Side 2: 490 atoms fold to 5 vertices, which equals [Ḡ₅′ : K₂] = 5, as it must. h has 144 b's; the atom word has 101 atoms.
* The member has |w| = 203,116 and ab = (−7, −3), and its keys are True. The independent verifier (`round53_twfam_verify.py`,
  three implementations, both frames) gives all True.
* Separation: `round55_twfam_sepfast.py` gives the first separation of all three pairs at p = 13: 24 representations, 4 separating
  each pair. The Alexander polynomial has degree 162 and Δ(−1) = 7.

## 2. Members at scale (`experiments/round56_twfam_scale.py`, `round56_twfam_late.sh`)

**Construction.** n = g[[uTu⁻¹, vtv⁻¹], z t₂ z⁻¹]g⁻¹, with random short u, v, z, g. The inner commutator lies in N_T ∩ N_t
(a commutator of elements of two normal subgroups lies in both), and the outer one in (N_T ∩ N_t) ∩ N₃, so
n ∈ N_T ∩ N_t ∩ N₃ ∩ [F₂, F₂]. For A262, which has no third partner, n = g[uTu⁻¹, vtv⁻¹]g⁻¹. Then
w′ = cred(w n) satisfies w′ ≡ w modulo each of N_T, N_t and N₃ and has the same ab. So it has the same keys (Lemma K,
R38/R53), and it is a member for the same partners and frames. The script re-checks every insertion and the keys of a sample.
For each prime, the base word is evaluated once on all trace-triple representatives (A, B). Each member then costs only its
insertion, since w′(A, B) is conjugate to w(A, B)·n(A, B).

**Batch 1** (computed; N members, members still not fully separated after each prime):

| base (\|w₀\|) | N, seed | p=3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| survivor 3 (9,800) | 200, 1 | 200 | 187 | 128 | 92 | 68 | 49 | 34 | 26 | 16 | 8 | 5 | 5 | 3 | 2 | **1** |
| survivor 3 (9,800) | 250, 2 | 250 | 225 | 166 | 120 | 94 | 57 | 41 | 32 | 23 | 15 | 13 | 9 | **4** | | |
| TRI3582 (3,582) | 250, 2 | 250 | 232 | 182 | 129 | 103 | 60 | 44 | 25 | 11 | 5 | 2 | 2 | **1** | | |
| TRIB9334 (9,334) | 250, 2 | 250 | 233 | 175 | 112 | 77 | 55 | 38 | 24 | 14 | 7 | 6 | 4 | **1** | | |
| A262 (262, no t₂) | 250, 2 | 206 | 179 | 108 | 57 | 35 | 25 | 17 | 13 | 9 | 8 | 7 | 2 | **2** | | |

The unseparated count falls roughly geometrically, by a factor of about 0.6–0.75 per prime, as if each prime separated each
remaining member independently with probability about 0.3. This is the quantitative side of Round 52's
`no_uniform_separation` (Lean) and Round 53's triple version: no fixed quotient separates all members of an insertion
component, so late members must occur. The open question is only whether each single member is separated by some quotient.

### 2.1 Batch 2

Four further census members (N = 150, seed 2, p ≤ 43; computed). The batch was stopped after these four bases to leave
time for the follow-ups. The other bases of the list (XXYXXYXyxxyXY f1, XXYXXYXXYXyXY, XXXXXXXYY, XXXXYXXYXXYXXYXXY f0–f3,
XXXXXXYXY) were not run.

| base (\|w₀\|) | N | p=3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XYYXYYXyxyyxy f0 (11,018) | 150 | 150 | 134 | 94 | 67 | 40 | 27 | 22 | 14 | 10 | 8 | 4 | 2 | **1** |
| XXYXXYXyxxyXY f3 (15,284) | 150 | 150 | 136 | 91 | 63 | 48 | 31 | 19 | 11 | 6 | 4 | 2 | 1 | **0** |
| XXYXXYXyxxyXY f2 (16,306) | 150 | 150 | 130 | 73 | 51 | 37 | 23 | 18 | 11 | 9 | 5 | 3 | 3 | **1** |
| XXYXXYXyxxyXY f0 (19,134) | 150 | 150 | 141 | 96 | 64 | 42 | 30 | 23 | 14 | 6 | 6 | 4 | 2 | **1** |

Late members of batch 2 (all in the table of §3): XYYXYYXyxyyxy #98 (11,096 letters; first p = 3S, none, 3S); XXYXXYXyxxyXY f2
#62 (16,416 letters; none, none, none); XXYXXYXyxxyXY f0 #118 (19,214 letters; none, none, none).
Over both batches, 1,800 members, 0–1.6 % of the members of a run are late.

## 3. The late members

"Late" means some pair is not separated by SL(2, p) / PSL(2, p) for p ≤ 43 (seed-1 run: p ≤ 53). For each late member,
`round52_en_permsep.cpp` ran: every homomorphism to S₅, S₆ and S₇, up to conjugation. A pair counts as separated there when the two cycle types differ, and "S₅–S₇ fail" means no cycle types differ. Pairs still open then went to
`round56_twfam_escalate.py` (SL(2, p), p ≥ 47, with a census of the irreducible points). Members of the same run are
numbered by their insertion index.

| member | \|w\| | first p (t₂/T, t₂/t, t/T) | Δ(−1) | follow-up | status |
|---|---|---|---|---|---|
| S3 seed 1 #120 | 9,902 | none, none, none (p ≤ 53) | 7 | S₇: all three pairs (11, 19 and 121 homomorphisms to S₅, S₆, S₇ up to conjugation) | separated (PERM) |
| S3 seed 1 #101 | 9,900 | 53P, 53P, 53P | 7 | SL(2, 53): 4 irreducible points, all separating | separated (MAT) |
| S3 seed 1 #143 | 9,914 | 47S, 47S, 47S | −1 | SL(2, 47): 8 irreducible points, all separating | separated (MAT) |
| S3 seed 2 #26 | 9,910 | none, none, none (p ≤ 43) | −1 | S₇: t₂/T, t/T; S₅–S₇ fail on t₂/t; SL(2, 47) S: t₂/t (4 irreducible points, all separating) | separated |
| S3 seed 2 #235 | 9,940 | none, 19S, 19S | −17 | S₇: t₂/T | separated |
| S3 seed 2 #156 | 9,908 | none, 7S, 7S | 17 | S₇: t₂/T | separated |
| S3 seed 2 #215 | 9,904 | 13S, none, 13S | 7 | S₇: t₂/t | separated |
| TRI3582 seed 2 #26 | 3,668 | 37P, none, 37P | 77 | S₇: t₂/t, t₂/T; S₅–S₇ fail on t/T; SL(2, 37) P: t/T | separated |
| TRIB9334 seed 2 #228 | 9,450 | none, 3S, 3S | 1 | S₅–S₇ fail on t₂/T; SL(2, 47) S: t₂/T | separated |
| A262 seed 2 #145 = #189 (A286) | 286 | t/T: none (p ≤ 43) | 9 | S₅–S₇ fail; SL(2, 47) S | separated |
| XYYXYYXyxyyxy f0 seed 2 #98 | 11,096 | 3S, none, 3S | | S₅: t₂/t | separated (PERM) |
| XXYXXYXyxxyXY f2 seed 2 #62 | 16,416 | none, none, none | | S₇: all three pairs | separated (PERM) |
| XXYXXYXyxxyXY f0 seed 2 #118 | 19,214 | none, none, none | −77 | S₇: t₂/T, t/T; S₅–S₇ fail on t₂/t; SL(2, 47), SL(2, 53): no irreducible point at all; no epimorphism onto PSL(2, q), q = 8, 9, 16, 25, 27, 32; **PSL(3, 3)** (13 points): t₂/t | separated (PERM) |

The two A262 members are the same word: the same insertion yxxxxxyyXXYYYXyyxYYXXXXXXYYxyyyxxY = y[T, XtX⁻¹]Y, cyclically
reduced into the base. They count once.

**Irreducible census of the late members** (computed; "dihedral type" = tr x = tr y = 0):

* **#120:** for p ≤ 53, irreducible points occur only at p = 13, 29, 41 and 43, 6 each, all of dihedral type. These are exactly
  the primes p ≡ ±1 (mod 7) up to 53, as expected for binary dihedral characters with values in ℚ(ζ₇)⁺ (|Δ(−1)| = 7,
  (7 − 1)/2 = 3 characters, × 2 signs). So every irreducible SL(2, 𝔽_p)-point of #120 for p ≤ 53 is explained by Δ.
* **TRI #26** (pair t/T): p = 13: 6 dihedral; 23: 10 dihedral; 29: 6 dihedral; no other irreducible points for p ≤ 31. At p = 37,
  4 non-dihedral points, all separating.
* **S3 seed 2 #26** (pair t₂/t): Δ(−1) = −1, so there are no binary dihedral characters. At p = 47 there are 4 irreducible points,
  non-dihedral and all separating.
* **A286:** at every p = 3, …, 61 there are 4 non-dihedral irreducible points with image of order 24 (tr x = 0, tr y = ±1:
  SL(2, 3) = 2T, a constant finite quotient, present for every p) plus 2–8 dihedral points (Δ(−1) = 9). The only separation is
  at p = 47: 12 non-dihedral points, 8 separating.
* **XXYXXYXyxxyXY f0 #118** (pair t₂/t): Δ(−1) = −77 = −7·11, so there are 38 binary dihedral characters. Their values lie in
  real cyclotomic fields of conductor 7, 11 or 77, so none is 𝔽_p-rational at p = 47 or 53. At both primes there is no
  irreducible point at all (46 and 54 reducible representations). This is the strongest SL(2)-poor case found. Its t₂/t pair
  was separated only by a group of Lie rank 2, PSL(3, 3).
* **TRIB #228:** for p = 3, …, 23 there are 4 irreducible points with image of order 24 (tr y = 0, tr x = ±1). They separate t₂/t and
  t/T but not t₂/T. Δ(−1) = 1. At p = 47 there are 8 non-dihedral points, 4 of which separate t₂/T.

So the late members are not separated late by accident: at small p their irreducible SL(2, 𝔽_p)-points are dihedral (never
separating) or come from one fixed finite quotient. The first separating irreducible points appear at p = 37–53.

### 3.1 Rank-2 targets (GAP, `experiments/round56_twfam_gquot.g`)

For the hardest pair of six late members, all epimorphisms onto PSL(3, 3) and PSU(3, 3) were computed (`GQuotients`), and the
images of the two elements were tested for conjugacy up to inversion (`IsConjugate`). Times are 1–30 s per group even for
19,214 letters.

| member, pair | PSL(3, 3): epimorphisms / separating | PSU(3, 3) |
|---|---|---|
| #118, t/t₂ | 1 / 1 | 1 / 1 |
| #120, t/T | 1 / 1 | 0 |
| A286, t/T | 0 | 2 / 2 |
| TRIB #228, t₂/T | 2 / 1 | 0 |
| S3 seed 2 #26, t/t₂ | 0 | 2 / 2 |
| TRI #26, t/T | 1 / 1 | 1 / 1 |

For #118, G_w has no epimorphism onto PSL(2, q) for q = 8, 9, 16, 25, 27, 32. Every member of the table has an epimorphism onto
PSL(3, 3) or PSU(3, 3), and each such epimorphism except one of TRIB #228's two separates. On these six members, rank-2
groups of order 5,616 and 6,048 do what SL(2, p) does only for large p or not at all.

**A whole run (computed, GAP; `experiments/round56_twfam_gquot_batch.g`, `results/round56_twfam_rank2.txt`).** To see whether
this is more than luck, the same test was run on all 250 members of the A262 seed-2 run (pair t/T, 284–330 letters,
under 2 s per member). 175 members have an epimorphism onto PSL(3, 3) or PSU(3, 3); t/T is separated by PSL(3, 3) for 78,
by PSU(3, 3) for 104 and by one of them for 154 (62 %). 21 members have an epimorphism but no separating one. The rate does
not depend on how late SL(2) separates the member:

| first SL(2, p) separation of t/T | p = 3 | 5–7 | 11–13 | 17–23 | 29–43 | none (A286, twice) |
|---|---|---|---|---|---|---|
| separated by PSL(3, 3) or PSU(3, 3) | 21/44 | 65/98 | 48/73 | 13/22 | 5/11 | 2/2 |

So PSL(3, 3) and PSU(3, 3) behave like one more family of quotients that separates about 60 % of members, independently of
SL(2). This fits the geometric decay of §2 and Round 52's `no_uniform_separation`: they are useful extra targets for late
members, not a uniform separation. The 6/6 above is a small sample. Second check: the 5 separating epimorphisms of members
1, 4 and 18 are PERM lines in `certificates/round56_twfam_rank2_sample.txt` (checker: "5 PERM OK, ALL OK"); the epimorphism
counts themselves come from GAP alone.

**Three pairs at once (computed, GAP; `experiments/round56_twfam_gquot_pairs.g`, `results/round56_twfam_rank2_tri.txt`).**
On the first 61 members of the TRI3582 seed-2 run (3,634–3,714 letters, 10–13 s per member; the job was stopped at its time limit),
39 have an epimorphism onto PSL(3, 3) or PSU(3, 3). The pairs t₂/T, t₂/t and t/T are separated for 34, 26 and 35 members,
and all three for 19 (31 %), for 17 of them by a single epimorphism. Over all 57 epimorphisms the separation patterns
(t₂/T, t₂/t, t/T) are 111: 22, 101: 19, 011: 9, 110: 5, 000: 2. Of the 7 members whose last SL(2) prime is ≥ 29, 4 are
fully separated by these two groups. So for whole members the rank-2 rate (about 0.3) is like that of one SL(2, p): one
more independent family.

## 4. Decisive question 3 (a separation valid for every member): theory

**Lemma M′ (proved).** Let F be a field of characteristic ≠ 2, and let ρ: G_w → SL(2, F) satisfy tr ρ(x) = tr ρ(y) = 0. Then
ρ(G_w) is metabelian, so ρ separates none of the pairs.
*Proof.* A = ρ(x) and B = ρ(y) satisfy A² = B² = −I (Cayley–Hamilton). So A⁻¹ = −A, B⁻¹ = −B and (AB)⁻¹ = B⁻¹A⁻¹ = BA. Hence
A(AB)A⁻¹ = −BA⁻¹ = BA = (AB)⁻¹ and B(AB)B⁻¹ = BA = (AB)⁻¹. So N = ⟨AB, −I⟩ is an abelian normal subgroup of ⟨A, B⟩. Modulo N,
A has order ≤ 2 (A² = −I) and B = A⁻¹·AB ≡ A⁻¹ ≡ A, so ⟨A, B⟩/N is cyclic of order ≤ 2, and ρ(G_w) is metabelian. By Round 54's
Lemma M (applied to the quotient ρ(G_w)), all elements of ρ(G_w) over the image of T^{±1} in the abelianization are conjugate.
t, T and t₂ all map to ±1 in G_w^{ab} = ℤ, so their images are conjugate up to inversion, and tr is a class function with
tr X⁻¹ = tr X in SL(2). ∎

**No curve of characters (computed counts, heuristic reading).** G_w is a one-relator group whose relator is not a proper power
(ab w is primitive). Its presentation complex is aspherical with χ = 0, so dim H¹(G_w; Ad ρ) = dim H²(G_w; Ad ρ) at every
irreducible ρ. Write w(A, B) = f₀I + f₁A + f₂B + f₃AB with f_i polynomials in (tr x, tr y, tr xy). For irreducible (A, B),
the matrices I, A, B, AB are a basis, so w(A, B) = ±I if and only if f₁ = f₂ = f₃ = 0. That is 3 equations in 3 unknowns. Knot groups
(also χ = 0) always have curves of characters, forced by the peripheral torus. Nothing comparable is known for G_w.
The Heusener–Porti–Suárez deformation at a simple root of Δ_w, suggested in the plan, follows a curve of irreducible characters
out of a reducible metabelian one. The data show no such curves. Wherever it was counted (§3 and the census lines of
`results/round56_twfam_scale.txt`), a late member has at most 20 irreducible 𝔽_p-points for p ≤ 61, while its reducible points
grow like p. A curve of irreducible characters over ℚ would give
about p points (Lang–Weil). So for these members the irreducible characters behave like a finite set, and the first-order
variation of tr t − tr T along a curve is not available. **Not proved for any particular member.**

**Consequence (proved as a conditional statement).** Suppose every irreducible SL(2, ℂ)-character of G_w is of dihedral type.
Then no ρ: G_w → SL(2, ℂ) separates any pair: reducible ρ are metabelian (Lemma M), and irreducible ρ have binary dihedral
image (Lemma M′). The same holds for every SL(2, 𝔽_q)-point that is the reduction of a characteristic-0 point.

**Heuristic for #120.** #120 has no non-dihedral irreducible 𝔽_p-point for any of the 15 primes 3 ≤ p ≤ 53. Suppose it had a
Galois orbit of non-dihedral characters over ℚ. By Chebotarev, the proportion of primes with a rational point equals the
proportion of elements of the Galois group with a fixed point. That is about 0.63 for a symmetric group, and missing 15 primes
would then have probability about 0.37¹⁵ ≈ 3·10⁻⁷. For a small cyclic Galois group of
order d the proportion is only 1/d, and the evidence is weak. So #120 is evidence, not proof, that members exist that SL(2)
cannot separate. Points mod p that do not lift to characteristic 0, or characters over larger fields, could still separate such
a member. A member-uniform separating family would then need other targets, such as S₇, which separated #120, or PSL(3, 3), which
separated #118's t₂/t after every SL(2, p) with p ≤ 53 had failed.

**What this means for the plan's Q3 suggestion.** The first-order deformation of tr t − tr T at simple roots of Δ is unlikely to be
the uniform mechanism (heuristic). It needs a character curve, and the data show none. Even where a curve exists, it would give
characteristic-0 separations, and #120 suggests these can be absent altogether. The rank-2 data of §3.1 point to SL(3)-type targets
as complementary separators: the same six hard pairs are all separated by PSL(3, 3) or PSU(3, 3), although on a whole run
these groups separate only about 60 % of members.

## 5. Certificates and checks

* `certificates/round56_twfam_members.txt.gz`: the survivor-2 member, with the build and verify commands in its header.
* `certificates/round56_twfam_s2_n3.txt`: the four N₃ elements of §1.2 (`M rho5phi nf len m`) and Round 55's six short elements (`S`
  lines). All 10 have exact ρ̄₅φ-images and lie in N₃ (frame 0), re-checked with `round53_twfam_lib.in_normal`.
* `certificates/round56_twfam_sep.txt.gz`: all MAT and PERM lines of this round, with member names. Sections: survivor 2's member
  (3 MAT, p = 13); late members (PERM from S₅–S₇, MAT at p = 3–53); sample MAT lines (the first 3 members of every scale run).
  It also has the rank-2 lines of §3.1 (PSL(3, 3) on 13 points, PSU(3, 3) on 63 points, found by `round56_twfam_gquot.g`). Check:
  `zcat certificates/round56_twfam_sep.txt.gz > X.txt; python3 experiments/round36_coord_sepcheck.py X.txt` gives
  "102 MAT OK, 31 PERM OK, ALL OK". As a control, the checker rejects the survivor-2 line with one letter of W changed
  ("W not killed").
* `certificates/round56_twfam_rank2_sample.txt`: 5 PERM lines (PSL(3, 3), PSU(3, 3)) for members 1, 4 and 18 of the A262 run,
  the second check of §3.1's run statistics. Checker: "5 PERM OK, ALL OK".

## 6. Reproduction

```
# survivor 2: N3 elements.  EXTRA = Round 55's six short elements as 'M' lines:
sed -n 's/^S /M /p' certificates/round56_twfam_s2_n3.txt > EXTRA.txt
EXTRA=EXTRA.txt RX=1 python3 experiments/round56_twfam_h2fold.py OUT 1 1.1.0 2.2.0 3.3.0 4.4.0
EXACT3=1 python3 experiments/round55_twfam_build.py MEMBER XXXYXXXYXXYXXYXXYXXYXXY:Xy:YxYxx:xxy:xxyx:5 1 0 --m1 0.0 \
    --mw2 certificates/round56_twfam_s2_n3.txt --R 1 --Rg 2
python3 experiments/round53_twfam_verify.py FILE XXXYXXXYXXYXXYXXYXXYXXY:Xy:YxYxx:xxy:xxyx XXXYXXXYXXYXXYXXYXXYXXY:Yx:XXyXy:XXY:XXYX
zcat certificates/round56_twfam_members.txt.gz > MEMBER
python3 experiments/round55_twfam_sepfast.py MEMBER S2 3 31 1 XXXYXXXYXXYXXYXXYXXYXXY:xxxxxyy XXXYXXXYXXYXXYXXYXXYXXY:XYYYXyy XYYYXyy:xxxxxyy
# members at scale (BASE: a file whose first non-comment line ends with the base member, e.g. a member of
# certificates/round55_twfam_* or the 9,800-letter survivor-3 member; SPEC lines from results/round53_twfam_frames9.txt)
python3 experiments/round56_twfam_scale.py BASE XXYXYXXYxyxyxxyxyxY 200 1 53 OUT --cert 3 --frames SPEC...
bash experiments/round56_twfam_late.sh BASEDIR OUTDIR 250 2 43 NAME...    # BASEDIR/base_NAME.txt
python3 experiments/round56_twfam_escalate.py WORDFILE CLS 47 113 u:v ...
python3 experiments/round56_twfam_irrshow.py WORDFILE T2 13,29      # traces and image orders of the irreducible points
python3 experiments/round56_twfam_alex.py WORDFILE...               # Alexander polynomial (Fox calculus)
python3 experiments/round56_twfam_mtc.py --selftest                 # self-test of the proof-recording Todd-Coxeter
gap -q -o 2g DRIVER.g < /dev/null    # DRIVER sets WFILE, U, V, GROUPS, then Read("experiments/round56_twfam_gquot.g")
gap -q -o 2g DRIVER.g < /dev/null    # one word per line in WFILE; Read("experiments/round56_twfam_gquot_batch.g")
gap -q -o 2g DRIVER.g < /dev/null    # several pairs (PAIRS); Read("experiments/round56_twfam_gquot_pairs.g")
```

The late-member words are the W fields of the certificate lines (#118 also in `results/round56_twfam_m118.txt`). The base
words are members of Rounds 52–55, found verbatim in the certificate files named in the header of
`results/round56_twfam_scale.txt`.

## 7. Limits

* The survivor-2 member is long (203,116 letters). The insertion shortener restricted to N_T ∩ N_t ∩ N₃ was not run this round.
* The ranks in §2 are computed by one implementation (numpy SL(2, p) evaluation). Certificates were written for 3 sample members
  per run and for every late member, and those were checked independently.
* §4's statement about curves reads computed point counts. It is not a theorem about these G_w. The SL(2)-blindness of #120 is a
  heuristic.
* The irreducible censuses use one representative per trace triple. This is complete for absolutely irreducible
  representations defined over 𝔽_p, but it does not see characters defined only over extensions 𝔽_{p^k}.

## 8. Leads for Round 57

1. **Rank-2 targets as extra separators.** PSL(3, 3) or PSU(3, 3) separated all six SL(2)-hard pairs tested (§3.1),
   including #118's t₂/t, which no SL(2, p) with p ≤ 53, no S₅–S₇ cycle type and no PSL(2, q) (q ≤ 32) separated. On a whole
   run they separate about 60 % of members, independently of SL(2) (§3.1), so they are not a uniform separation. The useful
   step is a combined escalation for every late member: SL(2, p) up to p ≈ 60, S₅–S₇, then GQuotients onto PSL(3, q),
   PSU(3, q) and other small simple groups of rank 2 (`round56_twfam_gquot.g`; under 30 s per group even at 19,214 letters),
   plus an SL(3, p) / SU(3, p) search, the analogue of `round55_twfam_sepfast.py` with conjugacy decided by characteristic
   polynomials. Under independence, a member that survives k families with rates about 0.3–0.6 each is rare, but each
   survivor still needs its own certificate. `results/round56_twfam_m118.txt` and the W fields of the certificate file are
   the test set.
2. **SL(2)-blind members.** Decide whether #120's (or #118's) SL(2, ℂ) character variety has only binary dihedral irreducible
   characters. Use a resultant / Gröbner computation on f₁, f₂, f₃ of a short member with the same behaviour: search the A262
   insertion walk for members with no non-dihedral irreducible 𝔽_p-point for p ≤ 50. A286 (286 letters; t/T first separated
   at p = 47, S₅–S₇ fail) is the shortest late member found. If SL(2)-blind members exist, a member-uniform separation must
   use other targets.
3. **Shorten survivor 2's member** (203,116 letters) and finish "every partner explicit and short". Use weighted Nielsen
   (minimize total letters, not the count of conjugates) and the N_T ∩ N_t ∩ N₃ insertion shortener. Also explain the constant
   order-24 (SL(2, 3)) family seen in A286 and TRIB #228.
