# Round 39 — track `census`: b¹⁰ = 1 in L, and Theorem E in Lean

No disproof is claimed. **Theorem E is now a Lean theorem:** for every n ≥ 1, E(n) = (xⁿ y x^{1−n} y, W)
presents the trivial group iff 5 ∤ 2n − 1 (`ACResearch.Round39.CensusThmE.E_iff`). So E562 = E(4), E(5), E(6),
E(7), E(9), … are all balanced presentations of the trivial group, with the order-12 local group of Round 34.
This makes them AC candidates. It does not show that any of them is AC-nontrivial: whether Ŝ(E(n)) is finite is
still the open bridge question. Also in Lean: b has order exactly 10, b⁵ is central and u is conjugate to b²
in L. The questions on the B_n bridge lemma (Q2) and C1 in PGL(4) (Q3) were not worked on this round. Q4
(levels) has only a reformulation (§5).

## 0. Summary of claims

| # | Claim | Label |
|---|-------|-------|
| 1 | **b¹⁰ = 1 in L = ⟨a, b ∣ a², u⁵, v²⟩** (u = b⁻¹ababa, v = aBaBabaBaBabaB): b¹⁰ is an explicit product of 132,328 conjugates of relators (a²: 115,441; u⁵: 2,598; v²: 14,289) | **Lean** `ACResearch.Round39.CensusB10.b10_mem` (`gb ^ 10 ∈ NL`) and `b10_of_rel` (in every group, a² = u⁵ = v² = 1 ⟹ b¹⁰ = 1); **computed**: certificate `certificates/round39_census_b10.slp` verified by the generator and by an independent checker (negative control fails) |
| 2 | b has order **exactly 10** in L | **Lean** `CensusThmE.orderOf_b` (b¹⁰ = 1 from 1; b^m ≠ 1 for 0 < m < 10 in a degree-12 image C₂ × A₆) |
| 3 | **Theorem E, triviality half:** if 5 ∤ 2n − 1, then E(n) = 1 | **Lean** `CensusThmE.E_trivial` (k = n − 1, `k % 5 ≠ 2 → NE k = ⊤`), via the abstract `CensusThmE.trivial_of_rel`; `E562_trivial` (n = 4) |
| 4 | **Theorem E:** E(n) = 1 ⟺ 5 ∤ 2n − 1 | **Lean** `CensusThmE.E_iff` (with Round 34's `E_nontrivial`) |
| 5 | In the index-12 subgroup H of L (preimage of a Borel subgroup 11:5 under L ↠ PSL(2,11)), H = ⟨b, b′⟩ with b′ = (aba)b(aba)⁻¹, and H has the 3-relator presentation ⟨b, b′ ∣ b′⁵b⁵, b′⁵b⁻⁵, b⁻¹b′bb′b⁻¹b′⁻¹bb′bb′⁻¹⟩. In particular aba centralises b⁵, and b⁵ is central in H | **computed** (GAP, `experiments/round39_census_idx12.g`); the first two relators (as the rotations S4S1⁻⁵S4⁴, S4⁴S1⁵S4) are nodes of the certificate of claim 1, hence proved consequences of the relators of L; b¹⁰ is their quotient X⁻¹Y |
| 6 | **b⁵ is central in L**: [a, b⁵] is an explicit product of 136,960 conjugates of relators (index-330 subgroup ⟨a⟩K; the b¹⁰ certificate is reused inside). So Z(L) ∋ b⁵ ≠ 1 and L/⟨b⁵⟩ = ⟨a, b ∣ a², b⁵, u⁵, v²⟩ | **Lean** `ACResearch.Round39.CensusB5.ab5_mem`, `b5_comm_of_rel`; **computed**: `certificates/round39_census_ab5.slp`, generator + independent checker, negative control fails |
| 6′ | **u is conjugate to b² in L**: g u g⁻¹ = b² with g = ab⁻¹abab⁻²a (a product of 2,553 conjugates of relators) | **Lean** `ACResearch.Round39.CensusUB2.ub2_mem`, `u_conj_b2_of_rel`; **computed**: `certificates/round39_census_ub2.slp`, generator + independent checker, negative control fails. The conjugator was found by BFS in the image of L in Sym(12) × Sym(12) |
| 6″ | A general tool: `experiments/round39_census_rsproof.py` proves any identity T = 1 of L that becomes visible in a finite-index subgroup U (given the action on L/U), with growth-minimising Tietze eliminations, involution normalisation and reuse of earlier certificates. As a cross-check it re-derives b¹⁰ = 1 with a certificate about 13 times smaller (10,256 factors), on another Tietze path | **computed** (both certificates pass the independent checker) |
| 7 | Knuth–Bendix (kbmag `autgroup`, shortlex on a, b, B) on L fails: "Maximum number of word-differences exceeded" (default and `-large`) | **computed** (negative; scratch build, not in the repository) |
| 8 | Q2 (B_n bridge lemma for all n ≥ 9), Q3 (C1 in PGL(4)) | **open** (not worked on) |
| 9 | Q4 (levels): H₄′ = ⟨x, y ∣ TxT⁻¹ = x⁴, TyT⁻¹ = y⁴⟩, T = y²x²yx (x = q), so ord q < ∞ iff ord x < ∞ there; the order of q is still undecided | reformulation **proved** (by hand); the question is **open** |

## 1. b¹⁰ = 1 in L

### 1.1 Where it is visible

Round 38 showed that L is infinite and not virtually cyclic, so no coset enumeration over ⟨b^m⟩ can terminate.
Its finite-index subgroups are a different matter (`experiments/round39_census_kpres.g`,
`round39_census_idx12.g`, `round39_census_lowidx.g`; outputs in `results/round39_census_thmE.txt` §1):

* U = preimage of ⟨b̄⟩ ≅ C₅ under L ↠ PSL(2,11) (index 132; the subgroup of R38 §3.3): GAP's simplified
  presentation has 4 generators and 8 relators, **b ↦ F1, and F1¹⁰ is one of the relators**.
* H = preimage of the Borel subgroup 11:5 (index 12; b fixes a point of the projective line over F₁₁): the
  simplified presentation is ⟨F1, F2 ∣ F2⁵F1⁵, F2⁵F1⁻⁵, F1⁻¹F2F1F2F1⁻¹F2⁻¹F1F2F1F2⁻¹⟩ with F1 = b and
  F2 = ababABA = (aba)b(aba)⁻¹. The first two relators say (aba)b⁵(aba)⁻¹ = b⁻⁵ and = b⁵, so b¹⁰ = 1.

These GAP presentations are not certificates. Claim 1 rests on §1.2.

### 1.2 The certificate (computed, two independent checks)

`experiments/round39_census_bderiv.py --free OUT` redoes the computation of H with **proof tracking**:

1. L acts on the 12 points (hard-coded permutations, checked against the relators). A BFS Schreier
   transversal gives 13 Schreier generators and 36 non-trivial rewritten relators t_c R t_c⁻¹.
2. Tietze moves (eliminate a generator occurring once; replace a subword w of R_j by c⁻¹ when R_i = wc and
   |w| > |c|; remove duplicates). Each relator carries a proof DAG: leaf = a conjugate of a relator of L,
   conj / inv / product nodes. Nothing is expanded during the search.
3. After 41 moves the presentation has the two generators S1 = b and S4 = ababABA and the 4 relators
   S1⁻¹S4S1S4S1⁻¹S4⁻¹S1S4S1S4⁻¹, S4S1⁻⁵S4⁴, S4⁻¹⁰, S4⁴S1⁵S4. Two of them, X and Y, satisfy X⁻¹Y = S1^{±10}.
4. The proof of X⁻¹Y is written as a straight-line program (566 nodes; lines `k L g r e` = g R_r^e g⁻¹,
   `k C h j`, `k I j`, `k T j1 j2 …`), expanded (132,328 factors, 123,572,962 letters before reduction, maximal
   conjugator length 879) and freely reduced: the result is `bbbbbbbbbb`.

Checks (`results/round39_census_thmE.txt` §2):
* `python3 -B experiments/round39_census_bcheck.py certificates/round39_census_b10.slp` — an independent
  checker. It rebuilds the relators from their definitions, expands the SLP with an explicit stack and streams
  free reduction. Output: `reduced product = TARGET: True`, exit 0, 18 s.
* Negative control `… --negative` (u⁵ replaced by u⁴): `False`, exit 1.
* Determinism: a re-run of the generator reproduces the certificate byte for byte
  (sha256 `6d3b7634…f6d4`, 25 s).

### 1.3 b⁵ is central, and u ~ b² (claims 6, 6′)

GAP's simplified presentation of U₃₃₀ = preimage of ⟨ā⟩ under L ↠ PSL(2,11) (index 330, so U₃₃₀ = ⟨a⟩K with K
the kernel; U₃₃₀ contains a and b⁵) has 8 generators. In it a ↦ F1, b⁵ ↦ F7F3F7⁻¹, and F3 commutes with every
generator. To certify this:
* `experiments/round39_census_act330.g` exports the action on the 330 cosets (`results/round39_census_act330.txt`).
* `experiments/round39_census_rsproof.py --use certificates/round39_census_b10.slp results/round39_census_act330.txt
  abbbbbABBBBB OUT` runs RS with proof tracking: 331 Schreier generators, 990 rewritten relators, plus b¹⁰ = 1
  rewritten as S3² with its proof from the b¹⁰ certificate. The target [a, b⁵] is carried along as a goal word.
  - 302 growth-minimising eliminations leave 29 generators, and the goal is S1S3S1⁻¹S3⁻¹ with S1 = a, S3 = b⁵.
  - Involution normalisation (S1², S3² are relators) turns the goal into S1S3S1S3. That is literally a
    normalised relator (the image of (S1⁻⁵S3)²), so it is deleted.
  - Certificate: 1,680 nodes, 136,960 factors (a²: 119,488; u⁵: 2,750; v²: 14,722), 49 s.
* Independent checker: `TARGET: True` (exit 0); negative control: `False` (exit 1).
* Lean: `lean/ACResearch/Round39/CensusB5.lean` is generated by `experiments/round39_census_b10lean.py --ab5`
  and imports `CensusB10`. It proves `ab5_mem : ga * gb ^ 5 * ga⁻¹ * (gb ^ 5)⁻¹ ∈ NL` and
  `b5_comm_of_rel : a² = u⁵ = v² = 1 → a b⁵ = b⁵ a`.

Since b⁵ commutes with a and with b, it is central (trivial). It is non-trivial by `orderOf_b`.

The same tool certifies **u ~ b²** (claim 6′). BFS in the image of L in Sym(12) × Sym(12) gives the conjugator
g = aBabaBBa (`experiments/round39_census_ub2search.py`). Then `rsproof.py` on the 12-point action reduces the
goal g u g⁻¹ b⁻² (length 30 in the Schreier generators) to the empty word by relator substitutions. Result:
383 nodes, 2,553 factors, 18 s, checker True, negative control False. Lean: `CensusUB2.ub2_mem`,
`u_conj_b2_of_rel`, 31 s.

### 1.4 Lean (claims 1, 2)

`experiments/round39_census_b10lean.py certificates/round39_census_b10.slp lean/ACResearch/Round39/CensusB10.lean`
turns each SLP node into `def wk : List ℕ` (the reduced word) and `theorem mk : FreeGroup.mk (toW wk) ∈ NL`.
Each theorem is proved by one conjugation, inversion or product step (`Subgroup.Normal.conj_mem`, `inv_mem`,
`mul_mem`) followed by a word equality decided by `decide +kernel`. Long products are split into binary
suffix steps to avoid kernel deep recursion. The file has 711 word definitions and 718 theorems, no `sorry` and
no `native_decide`, and compiles in 2 min 14 s. `#print axioms` for `b10_mem` and `b10_of_rel` gives
`[propext, Classical.choice, Quot.sound]`.

`CensusThmE.orderOf_b : orderOf (QuotientGroup.mk' NL gb) = 10`: the lower bound uses the degree-12 image
a ↦ [1,0,4,6,2,7,3,5,10,11,8,9], b ↦ [1,3,0,7,8,2,5,10,4,6,11,9] (0-based; group C₂ × A₆, order 720;
`experiments/round39_census_ord10.g`). All checks are by `decide`.

## 2. Theorem E (claims 3, 4)

`lean/ACResearch/Round39/CensusThmE.lean` (imports `CensusB10` and `Round34.E562Family`; build first with
`lake build ACResearch.Round39.CensusB10 ACResearch.Round34.E562Family`):

* `trivial_of_rel {G} (X Y : G) (k) (hk : k % 5 ≠ 2) (hgen : closure {X, Y} = ⊤) (hE : X^(k+1) Y X^(−k) Y = 1)
  (hW : W(X, Y) = 1) : X = 1 ∧ Y = 1`. Proof:
  1. Z = X^{2k+1} is central.
  2. With P = XY³ and R = Y⁻³X⁻¹Y⁻³X⁻¹Y⁻¹, the free-group identity `thetaW_free` (θ(x⁵y²) = W up to
     conjugation, by `decide`) gives P⁵R² = 1. Then Y and X are words in P and R, so P⁵ is central.
  3. In G / ⟨Z, P⁵⟩, a = X^{−k}Y and b = X^k satisfy a² = 1, u = Z⁻¹P, so u⁵ = 1, and v = R, so v² = 1.
     By `b10_of_rel`, b¹⁰ = X^{10k} is central in G.
  4. Hence X⁵ = Z⁵X^{−10k} is central. By Bézout (5 and 2k + 1 coprime, `bezout5`), X is central, so G is
     abelian.
  5. The relators become XY² = 1 and X⁻¹Y⁻¹ = 1, so X = Y = 1.
* `E_trivial (k) (hk : k % 5 ≠ 2) : NE k = ⊤`: apply this to G = F₂/NE k. `E_iff (k) : NE k = ⊤ ↔ k % 5 ≠ 2`
  adds R34's `E_nontrivial`. `E562_trivial : NE 3 = ⊤`.
* `#print axioms` for `trivial_of_rel`, `E_trivial`, `E_iff`, `E562_trivial` and `orderOf_b`:
  `[propext, Classical.choice, Quot.sound]` (compile time 8 s after the build).

Consequences for the programme:
* Every E(n) with n ≢ 3 (mod 5) is a balanced presentation of the trivial group: E(4) = E562, E(5), E(6), E(7),
  E(9), …, |E(n)| = 2n + 17.
* The R37 plan's consequence reads: "by R28 Theorem 1.1 and (E_n), if every T(2,·) relator AC-reachable from
  E(n) lies in D·{f₀, f₁} (base-family uniqueness), then Ŝ(E(n)) is finite and E(n) is a counterexample to AC
  (for every n for which E(n) presents the trivial group)". The parenthetical condition now holds exactly for
  n ≢ 3 (mod 5). The hypotheses (E_n) (R34: computed for n = 4–7 and 9–12, conjectured in general) and
  base-family uniqueness are unchanged.
* The remaining gap is the bridge statement (Q2 and the R37/R38 base-family uniqueness), not group triviality.
* E562's triviality was previously known only from GAP; `E562_trivial` is its first Lean proof in the
  repository.

## 3. Structure of L (claims 2, 5, 6, 6′)

* ord(b) = 10 (Lean), ord(a) = 2, L^ab = ℤ/2 (R38). L is infinite and not virtually cyclic (R38).
* b⁵ is central of order 2 (Lean, claim 6). So L is a central extension of L̄ = ⟨a, b ∣ a², b⁵, u⁵, v²⟩ by ℤ/2
  (L̄ is infinite as well).
* H (index 12) = ⟨b, b′⟩ with b′ = (aba)b(aba)⁻¹ (claim 5).
* u is conjugate to b² (Lean, claim 6′; g = ab⁻¹abab⁻²a, from `experiments/round39_census_ub2search.py`). It
  was predicted by the finite images (`experiments/round39_census_conjtest.g`, 24 images including all
  transitive images of degree ≤ 12: always u ~ b², and also u ~ b³, b⁷, b⁸ when ord b = 5). So the relator u⁵ is
  conjugate to b¹⁰ in L. In the four degree-12 images with ord b = 10, the group is C₂ × A₆ and b⁵ is the
  central involution.

## 4. What did not work

* kbmag `autgroup` on L (built in the scratch directory) stops after 197 or 463 equations with too many
  word-differences.
* The C₂ * ℤ mode of the derivation (`--gamma`: a² built in, relators u⁵, v² only) stalls at 4 generators. Not
  used.

## 5. Q4 (levels): the order of q in H₄ — only a reformulation

Not decided. Two small observations for the next attempt:

* **Index-4 presentation** (proved, Reidemeister–Schreier by hand). Use the transversal 1, p, p², p³ and put
  x = q, y = pqp⁻¹, t = p⁴. The derived subgroup N = H₄′ (index 4, the kernel of p ↦ 1 ∈ ℤ/4) is
      N = ⟨x, y ∣ T x T⁻¹ = x⁴, T y T⁻¹ = y⁴⟩,  T = y²x²yx  (= p⁴).
  The four rewritten copies of R1 = p²qp⁻²q⁻² give q₂ = q₀², q₃ = q₁², tq₀t⁻¹ = q₂², tq₁t⁻¹ = q₃². The copies
  of (p⁻¹q)⁴ are cyclic conjugates of t⁻¹q₃q₂q₁q₀.
  - So q has finite order in H₄ iff x has finite order in this 2-generator, 2-relator group.
  - Conjugation by T acts as x ↦ x⁴, y ↦ y⁴, and p acts by x ↦ y, y ↦ x².
  - N^ab = (ℤ/3)², as computed in R35. This is a consistency check of the presentation.
* The preimage of ⟨q̄⟩ under H₄ ↠ H₄/⟨⟨q⁹⟩⟩ (order 972) has index 108. GAP simplifies it to 4 generators and
  30 relators with q ↦ F1, and no relator is visibly a power of F1 (computed). So, unlike b¹⁰ in L, no
  finite-order identity for q is visible at this level.
* `experiments/round39_census_rsproof.py` would certify such an identity at once if one became visible. The
  relators of L are hard-coded in it, so it needs a small change to take H₄'s relators.

## 6. Files

* `experiments/round39_census_bderiv.py`: RS + Tietze with proof DAG; writes the SLP certificate.
* `experiments/round39_census_bcheck.py`: the independent SLP checker (`--negative` control).
* `experiments/round39_census_b10lean.py`: SLP → Lean generator.
* `experiments/round39_census_rsproof.py`: the general tool (any target identity, any finite-index action,
  `--use` earlier certificates).
* `experiments/round39_census_{kpres,idx12,lowidx,conjtest,ord10,act330}.g`: GAP discovery, structure,
  sharpness and action-export scripts.
* `experiments/round39_census_ub2search.py`: BFS for the conjugator of u and b² in the finite images.
* `certificates/round39_census_b10.slp`: the certificate (566 nodes, 21 KB).
* `certificates/round39_census_ab5.slp`: the [a, b⁵] certificate (1,680 nodes).
* `certificates/round39_census_ub2.slp`: the g u g⁻¹ b⁻² certificate (383 nodes).
* `results/round39_census_act12.txt`, `results/round39_census_act330.txt`: the coset actions used.
* `results/round39_census_thmE.txt`: all outputs (GAP, derivation, checks, Lean, kbmag).
* `lean/ACResearch/Round39/CensusB10.lean` (generated): `b10_mem`, `b10_of_rel`.
* `lean/ACResearch/Round39/CensusB5.lean` (generated, imports `CensusB10`): `ab5_mem`, `b5_comm_of_rel`.
* `lean/ACResearch/Round39/CensusUB2.lean` (generated, imports `CensusB10`): `ub2_mem`, `u_conj_b2_of_rel`.
* `lean/ACResearch/Round39/CensusThmE.lean`: `trivial_of_rel`, `E_trivial`, `E_iff`, `E562_trivial`,
  `orderOf_b`.

Reproduce:
```
python3 -B experiments/round39_census_bderiv.py --free /tmp/b10.slp      # 25 s; identical to the certificate
python3 -B experiments/round39_census_bcheck.py certificates/round39_census_b10.slp   # True
python3 -B experiments/round39_census_bcheck.py certificates/round39_census_b10.slp --negative   # False
python3 -B experiments/round39_census_b10lean.py certificates/round39_census_b10.slp lean/ACResearch/Round39/CensusB10.lean
python3 -B experiments/round39_census_rsproof.py --use certificates/round39_census_b10.slp results/round39_census_act330.txt abbbbbABBBBB /tmp/ab5.slp   # 49 s
python3 -B experiments/round39_census_bcheck.py certificates/round39_census_ab5.slp   # True (and --negative: False)
python3 -B experiments/round39_census_b10lean.py --ab5 certificates/round39_census_ab5.slp lean/ACResearch/Round39/CensusB5.lean
python3 -I experiments/round39_census_ub2search.py                       # conjugator aBabaBBa
python3 -B experiments/round39_census_rsproof.py --use certificates/round39_census_b10.slp results/round39_census_act12.txt aBabaBBaBababbbABAbABB /tmp/ub2.slp   # 18 s
python3 -B experiments/round39_census_bcheck.py certificates/round39_census_ub2.slp   # True (and --negative: False)
python3 -B experiments/round39_census_b10lean.py --ub2 certificates/round39_census_ub2.slp lean/ACResearch/Round39/CensusUB2.lean
cd lean; lake build ACResearch.Round39.CensusB10 ACResearch.Round34.E562Family
nice -n 5 lake env lean ACResearch/Round39/CensusThmE.lean
nice -n 5 lake env lean ACResearch/Round39/CensusB5.lean    # 2 min
nice -n 5 lake env lean ACResearch/Round39/CensusUB2.lean   # 31 s
lake build ACResearch.Round39.CensusThmE ACResearch.Round39.CensusB5 ACResearch.Round39.CensusUB2   # all build (3 min)
```

## 7. Leads for Round 40

1. **E(n) as candidates.** Theorem E is now in Lean, so for every n ≢ 3 (mod 5), base-family uniqueness (with
   (E_n)) implies that Ŝ(E(n)) is finite and E(n) is a counterexample. Finish the B_n bridge lemma uniformly in n
   (Q2, R38 §2.4: σ_n commutes with the closure moves on words with x-runs ≤ 4 or ≥ n − 4). Together with
   Theorem E, this would reduce the whole family to the remaining uniform hypotheses ((E_n) for all n, and
   base-family uniqueness).
2. **Reuse the RS/Tietze-with-proofs tool** (`experiments/round39_census_rsproof.py`). It certifies identities
   in infinite groups that become visible in a finite-index subgroup (b¹⁰ = 1, [a, b⁵] = 1 and u ~ b² here,
   each within a minute).
   - (a) H₄: generalise the hard-coded relators, then search the subgroups of H₄ and of N = H₄′ (§5) for a
     visible power of q.
   - (b) Any future family whose triviality reduces, as Theorem E does, to an identity in one fixed infinite
     group.
3. **C1 in PGL(4)** (Q3, untouched): the character-variety computation for T1 = ⟨a, c ∣ a⁷, c¹¹, (ac)²,
   (c⁻⁴a²)²⟩ in dimension 4 is still the decisive finite computation for C1, the last undecided order-12 census
   class.
