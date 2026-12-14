# Round 36, track `fthree`: F₃'s cross-family cases, the tenth hub, the recurring pair

**No disproof is claimed.** No element of Ŝ(U) outside D was found for any candidate, and no finiteness statement is
proved. Everything below is either a separation, which keeps a candidate alive, or a uniform lemma that closes one
escape mechanism at every bound.

Sections:
- §0 results
- §1 the separation pipeline
- §2 F₃: the 76 cases, the resistant three, larger runs (L 28, bwl 20, bwl 21), re-entry
- §3 the tenth hub
- §4 the recurring pair (Lemmas R and R′)
- §5 the routine family test on E(5), E(6), E(7), V20c, and a regression of Round 35
- §6 what is and is not shown
- §7 reproduction and files
- §8 leads

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **F₃ case list rebuilt.** Rerunning Round 34 run Z (no re-entry, depth 40) with the family test reproduces Round 35's 76 FAMOPEN cases exactly (same set). Each case question was checked independently: u = τ(s₁), with τ an automorphism that fixes W up to cyclic permutation and inversion (a signed permutation; from bwl 21 on also products with Whitehead maps). 1,465 (Round 36) + 750 (Round 35) FAMOPEN lines were checked, with 0 failures, and every one of them is answered by a certificate case (coverage check). | computed (`results/round36_fthree_runs.txt`; checkers `round36_fthree_taucheck.py`, `round36_fthree_coverage.py`) |
| 2 | **All 76 F₃ cases are separated; none is open.** 64 are separated by cycle types in a transitive permutation representation of G_W of degree ≤ 9, and 12 by the cover-homology invariant I₂ at index 5–8 (§1). No τ(s₁) ~ s₂^{±1} holds, so none of these triples gives an element of Ŝ(F₃) outside D. | computed. Two independent checkers: GAP `round36_fthree_covercheck.g` confirms 76/76, and Round 31 `round31_bridge2_check.py` confirms the 64 perm lines. For the 12 cover cases GAP also builds the finite quotient G_W/core(H₁) and checks non-conjugacy there: 12/12 |
| 3 | **The three resistant cases** (8, 10, 15) are **not conjugate**, so no conjugator exists. Example, case 10: W = x³yx⁻¹y⁻³xyx⁻³y², u = x⁴y⁻¹x⁻³y⁻¹, v = x⁴yx⁻³y. **Structural reason for cases 10 and 15:** the binary icosahedral representation x ↦ [[0,−1],[1,0]], y ↦ [[0,1+ω],[ω,φ]] (ω² + ω + 1 = 0, φ the golden ratio) kills W and gives tr u = −φ, tr v = φ. So u and v differ by the central sign of SL(2,5) = 2·A₅. In the A₅ = PSL(2,5) image they are conjugate; Round 35's PSL(2,q)-type list could not see the sign (heuristic explanation). **All 37** F₃ cover cases (run Z, bwl 20, re-entry) also have exact SL(2,p) trace certificates; in 35 of them tr u = −tr v (a pure central sign). Primes: 28 at p = 5, the S₇-type case 8 at p = 37, four re-entry cases at p = 41. In the finite quotients, case 8 is separated in 2¹²·S₇ (order 20,643,840; orders 12 and 12, different classes of size 53,760), and cases 10 and 15 in 2⁷·A₅ (order 7680). | **proved** for 10, 15 (exact sympy computation `round36_fthree_exact2I.py`); computed: SL(2,p) certificates `round36_fthree_sl2sep.txt` (Round 32 checker 37/37), quotient structure `round36_fthree_q2struct.g` |
| 4 | **Larger F₃ runs.** (a) **L 28**: 6,840 nodes, closes at depth 6, no escape; 72 FAMOPEN, all among the 76. (b) **bwl 20** (non-torus frozen relators up to WL 20 instead of 18): **closes at depth 11**, 42,024 nodes, 23,039 classes, no budget hit, all 22,956 T(2,·) end states with R ∈ D, **no escape**. It has 261 FAMOPEN, of which **185 are new; all 185 are separated** (172 by cycle types at degree ≤ 9, 13 by I₂ at index 6–8). (c) **bwl 21**: **closes at depth 25**, 137,952 nodes, 77,686 classes, no budget hit, all 77,162 T(2,·) end states with R ∈ D, **no escape**. It has 926 FAMOPEN, of which **628 are new; all 628 are separated** (561 by cycle types at degree ≤ 9, 66 by I_ℓ at index 4–9 with ℓ ∈ {2, 3, 7}, and one, f3b21_383, only by SL(2,19) traces: none of its 13 transitive permutation representations of degree 3–10 separates it, by cycle types or by I_ℓ with ℓ ≤ 7). Caveat for (b), (c): the family test skipped 1 resp. 4 classes whose Stab(W) orbit was infinite or too large (“Stab infinite/large”), so their cases were not posed. | computed. bwl 20: GAP 185/185 (13/13 in explicit finite quotients), Round 31 172/172. bwl 21: GAP 627/627 (66/66 in finite quotients), Round 31 561/561, Round 32 SL(2) checker on `round36_fthree_f3b21_sl2sep.txt` 613/613 (it contains the line for f3b21_383) |
| 5 | **F₃ with torus re-entry** (re-entered torus relators up to length 30; Round 35's re-entry attempt did not finish in 300 s): finishes in 610 s. 11,977 nodes (2,529 torus re-entries), 5,655 classes, last new node at depth 20, **no escape**, all 5,798 T(2,·) end states with R ∈ D. 441 hub tests: 297 with R ∈ D, 140 separated exactly in Ḡ, 4 HUBOPEN (as in run Z). 127 FAMOPEN: 76 equal to run Z's cases, **51 new, all separated** (39 perm, 12 cover). **Caveat:** 371 frozen-family searches hit the BFS budget (20,000), so this run is **not exhaustive** at its bounds. | computed. GAP 51/51 (12/12 in finite quotients); Round 31 39/39 |
| 6 | **Hub tests** (§2.6). The five F₃ runs leave 37 HUBOPEN lines. 22 are of the tenth-hub type (covered by 7). 15 are of the Lemma-H type (H₃ = x⁴yx⁻³y⁻⁴, s = xy⁻¹xy⁻⁶, partners t₁, t₂, t₃), covered by Round 35 `FamilyHub.hub_sep`. | Lean + computed classification (`round36_fthree_hubcheck.py`) |
| 7 | **Tenth hub, all classes and all bounds.** Let W = x⁶y²xy² and t = xy²xy⁻¹. For every s with x ∈ ⟨⟨W, s⟩⟩, s is conjugate to neither t nor t⁻¹ in G_W. This covers every state (W, s) of a presentation of the trivial group, so this hub is never an escape route. The proof uses a single A₅ image that kills W and t but not x. | **Lean** `ACResearch.Round36.FThreeHub.hub10_sep_general` (also `hub10_sep`, `hub10_not_conj` for R34's word s) |
| 8 | **Lemma R (recurring pair, every k ≥ 0).** In G_{W_k}, W_k = x^{k+1}yxyx^{−k−1}yx⁻¹y⁻², the torus partner a_k = x^{k+1}yx^{−k}y is conjugate to neither b_k nor b_k⁻¹, where b_k = x^{k+1}yx^{−k}y⁻⁴ is the hub partner. The same holds modulo every relator killed by the degree-(2k+3) representation ρ_k, e.g. W′_k = x^{k+1}y²x^{−k}y⁻³x⁻¹y². **Lemma R′:** modulo such a relator, b_k is conjugate to neither u nor u⁻¹ for every u with ρ_k(u)^{2k+2} = 1. Instances: c_k = x^{k+1}yx^{−k−1}yx⁻¹y⁻³ and d_k = x^k yx^{−k}y⁻³x⁻¹y. These lemmas close 14 of the 1,361 cases of all runs for every k (F₃ k = 3, V20b k = 5, V22 k = 6): 7 literally, 7 via the kernel form after a computed check of ρ_k(W) = 1 and ρ_k(u)^{2k+2} = 1. | **Lean** `ACResearch.Round36.FThreeRecPair.recpair_sep_all` (k ≥ 1), `recpair_sep_mod2` (k even, hence k = 0), `recpair_sep_of_kill`, `recpair_sep_all2`, `hubpartner_sep`, `recpair_sep_ck`, `recpair_sep_dk`; also `recpair_sep_mod4/8`. Numeric check k ≤ 300; coverage from `round36_fthree_recpair.py uniform` |
| 9 | **Routine family test.** **E(5), E(6), E(7):** closures at depth 5/4/4 (3,721 / 770 / 161 nodes); all T(2,·) end states in D; **0** family-test triples with g ∉ D. With torus re-entry: 5,451 / 1,211 / 226 nodes; 4,248,385 / 280,545 / 8,670 triples; again **0** with g ∉ D (21 / 14 / 9 new frozen states were skipped because the old relator exceeded length 120 in the new frame). **V20c** with re-entry: closes at depth 14 (3,595 nodes); 525 hub tests, all separated exactly in Ḡ; **3** cases with g ∉ D, all separated by one degree-7 permutation representation. | computed. V20c certificates: GAP 3/3, Round 31 3/3 |
| 10 | **Regression.** The 418 distinct Round 35 cases of V22, V20a, V20b and U₁₈ᵃ (674 FAMOPEN lines) are all re-decided by the same uniform pipeline: 388 by cycle types (degree ≤ 10) and 30 by I_ℓ (ℓ ∈ {2, 3, 5, 7}, index 5–8). Round 35 needed a target list plus one index-9 coset action. | computed. GAP 418/418 (30/30 in finite quotients); Round 31 388/388 |
| 11 | **Calibration.** On 228 + 555 + 153 + 1,884 = 2,820 true conjugates r·u^{±1}·r⁻¹ (with conjugates of W inserted; F₃ run Z, bwl 20, re-entry, bwl 21), tested with exactly the separating representations of the certificates, the result is 2,820 NOSEP: no false separation. | computed |
| 12 | **A second certificate type for everything: SL(2,p) traces.** 726 of the 733 cases of the first five certificate files (all except bwl 21) also have an exact SL(2,F_p) trace separation: 724 with p ≤ 61, two more (f3re_41, r35_other_342) at p = 79. Primes used: p = 5 in 316 cases, p = 7 in 184, the rest up to 79. In 311 of them tr u = −tr v (pure central sign). For the 7 cases without one, none was found with p ≤ 101 (120 s per case); they keep their perm certificates. Of the 628 bwl 21 cases, 613 have one with p ≤ 61 (304 a pure central sign; `certificates/round36_fthree_f3b21_sl2sep.txt`, Round 32 checker 613/613); 15 have none within 3 s per case. So SL(2) characters separate almost every cross-family case, a possible route to uniform statements as in Lemma H. | computed (`round36_fthree_sl2fast.c`; Round 32 checker `round32_conj_sl2check.py` 726/726; file `certificates/round36_fthree_all_sl2sep.txt`) |

In total, all **1,361** distinct cross-family cases met in this round are separated. They come from F₃ runs Z, bwl 20, re-entry and bwl 21 (76 + 185 + 51 + 628), V20c (3) and the Round 35 regression (418). Every perm and cover certificate passes the GAP checker. Every perm certificate also passes the Round 31 checker. Every cover certificate is also confirmed as non-conjugacy in an explicit finite quotient. The single SL(2)-only case (f3b21_383) passes the Round 32 checker.

## 1. The separation pipeline (one uniform routine)

**The question.** A FAMOPEN case is a triple (W, u, v), with u = τ(s₁) and v = s₂. It asks whether u ~ v^{±1} in
G_W = ⟨x, y | W⟩.
- A yes would put (W, s₂) and τ(W, s₁) in one frozen family (Lemma D). Then g = F₂ μ(τ) F₁⁻¹ ∉ D would lie in Ŝ(U),
  which eliminates the candidate.
- A no (a separation) removes the triple.

**Step 1: representations.** `round33_bridge4_lowindex.cpp` lists all transitive permutation representations of G_W
of degree ≤ 8 (≤ 11 where needed), i.e. all subgroups of index ≤ 8. It hit no budget, so the lists are complete.

**Step 2: invariants** (`round36_fthree_coversep.py`). Two invariants are compared: the cycle type of ρ(u) against
that of ρ(v), and a cover-homology invariant over the representation.

**Lemma C (proved).** Let ρ: G → Sym(Ω) be transitive (right action), H = Stab(ω₀), and t_ω a transversal with
ω₀·t_ω = ω. For w ∈ G and a cycle of ρ(w) of length k through ω, put h = t_ω w^k t_ω⁻¹ ∈ H. Then the multiset
I_ℓ(w) = {(k, [h] ∈ H^ab ⊗ F_ℓ) : cycles of ρ(w)} is a conjugacy invariant of w, and I_ℓ(w⁻¹) = −I_ℓ(w).

*Proof.*
- Moving the base point to ω·w^j replaces t_ω by h′t_ω w^j with h′ ∈ H, so h becomes h′hh′⁻¹.
- For v = gwg⁻¹, the bijection ω ↦ ω·g⁻¹ carries the cycles of ρ(w) to those of ρ(v), with t_{ω·g⁻¹} = h″t_ω g⁻¹.
  So v's element is h″(t_ω w^k t_ω⁻¹)h″⁻¹.
- Inverting w reverses each cycle and inverts h. ∎

I_ℓ factors through the finite group G/core(H₁), where H₁ = ker(H → H^ab ⊗ F_ℓ). So an I_ℓ-separation is a separation
in that finite quotient.
- H^ab is computed by Reidemeister–Schreier, with relators W read from every coset, and exact row reduction over F_ℓ.
- With ℓ = 2 this is Round 34's Proposition 1 idea (metabelian covers) over a non-abelian base. No Fox calculus is
  needed.

**Step 3: independent checks.**
- `round36_fthree_covercheck.g` recomputes everything in GAP: the homomorphism, the stabiliser preimage in the fp
  group, `MaximalAbelianQuotient`, and the images of u^k. With `MODE := "quotient"` it also builds G/core(H₁) by
  `FactorCosetAction` and tests `IsConjugate` there.
- The perm lines are checked again by the Round 31 checker.
- `round36_fthree_taucheck.py` checks that each case poses the right question (§0.1).
- `round36_fthree_calib.py` produces the positive controls (§0.11).

## 2. F₃

### 2.1 The 76 cases of run Z
Run Z: command in `results/round36_fthree_runs.txt`, 87 s. It has 6,804 nodes, 3,838 classes and 4,567 triples, of
which 76 have g ∉ D.
- Certificates: `certificates/round36_fthree_f3_famsep.txt`, numbered as Round 35's `run_f3_Z40_ft_k`.
- Perm separations, by degree 4/5/7/8/9: 13/16/18/15/2.
- Cover separations (ℓ = 2), by index 5/6/7/8: 1/7/1/3. These are cases 8, 10, 15, 16, 17, 20, 23, 26, 27, 28, 47 and 59.
- Orders of their finite quotients:
  - 7680: cases 10, 15, 16, 17, 20, 23, 59;
  - 20,643,840: case 8;
  - 5,160,960: cases 26, 27, 47;
  - 320: case 28.

### 2.2 The resistant three (question 2)
In Round 35, cases 8, 10 and 15 were not separated by the target list (A_n, S_n, PSL(2,q), …).

**Cases 10 and 15: structural argument (proved).** W = x³yx⁻¹y⁻³xyx⁻³y². Case 10 is u = x⁴y⁻¹x⁻³y⁻¹ against
v = x⁴yx⁻³y. Case 15 is u = x⁴yx⁻³y against v = x³yx⁻¹y⁻¹x⁻¹y³xy⁻¹x⁻³y⁻¹.
- Put ρ(x) = [[0,−1],[1,0]] and ρ(y) = [[0,1+ω],[ω,φ]], with ω² + ω + 1 = 0 and φ = (1+√5)/2.
  - The traces are tr ρ(x) = 0, tr ρ(y) = φ, tr ρ(xy) = 1. The image is the binary icosahedral group 2·A₅ ≅ SL(2,5).
  - Exact computation in ℚ(√5, √−3) (`round36_fthree_exact2I.py`, sympy): ρ(W) = I.
  - Case 10: tr ρ(u) = −φ and tr ρ(v) = φ. Case 15: tr ρ(u) = φ and tr ρ(v) = −φ.
- The trace is a class function and tr A⁻¹ = tr A in SL(2). So u is conjugate to neither v nor v⁻¹ in G_W. ∎
- Meaning: the images of u and v in A₅ = PSL(2,5) are conjugate, so the A₅ representation of degree 6 gives equal
  cycle types. Their lifts to SL(2,5) differ by the central element −1, with orders 5 and 10 (GAP brute force: 240
  surjections G_W → SL(2,5), each mapping u, v to orders {5, 10}). A PSL(2,q) image of this representation cannot see
  the sign. This plausibly explains why Round 35's list failed (heuristic: other PSL(2,q) quotients were not ruled out
  by an argument).
- The I₂-cover certificate (degree-6 representation x ↦ [0,1,3,2,5,4], y ↦ [1,3,0,4,2,5]; H^ab = ℤ ⊕ ℤ/2 ⊕ ℤ/3 ⊕ ℤ/4²;
  finite form 2⁷·A₅ of order 7680, where u and v have order 10 in different classes of size 192) detects the same
  phenomenon through a larger 2-extension.

**SL(2,p) certificates for all cover cases** (`experiments/round36_fthree_sl2search.py` and its C version
`round36_fthree_sl2fast.c`; exact arithmetic mod p).
- **All 37** cover-kind F₃ cases (run Z, bwl 20, re-entry) have an SL(2,p) trace separation.
  - 28 at p = 5, 2 at p = 7, 1 at p = 17, 1 at p = 29.
  - The five S₇-type cases need larger primes: case 8 at p = 37, and f3re_4, 7, 9, 10 at p = 41. None of these five
    has a certificate with p ≤ 31.
- Certificates: `certificates/round36_fthree_sl2sep.txt`. The Round 32 checker `round32_conj_sl2check.py` accepts
  37/37.
- So every case that cycle types do not decide is separated by an SL(2) trace. In 35 of the 37 certificates
  tr u = −tr v exactly. These separations are invisible in PSL(2,p) and appear only in the double cover SL(2,p).

**Case 8** (W = x³yx⁻¹y⁻³x⁻²y⁻¹xy², u = y⁴x⁻¹y⁻³x⁻¹, v = x⁴y⁻¹x⁻³y⁻¹).
- The representation has degree 7 and image S₇; H^ab = ℤ² ⊕ ℤ/2 ⊕ ℤ/3.
- In 2¹²·S₇ (order 20,643,840), u and v have order 12 and lie in different classes of size 53,760.
- Exact SL(2,37) certificate (p = 37). A numerical sample of the SL(2,ℂ) character variety shows irreducible
  characters with tr ρ(u) = −tr ρ(v) ≠ 0 (e.g. ±0.867, ±1.905, ±4.158). So the same central-sign mechanism very
  likely acts over a larger trace field (heuristic).

(Labels: proved for 10 and 15; computed, with checkers, for the rest.)

### 2.3 Larger runs: L 28, bwl 20 and bwl 21
- **L 28** (frozen ball 28, family-test cap 32): 6,840 nodes, 3,871 classes, closes at depth 6, no escape. Its 72
  FAMOPEN cases are all among the 76. (computed)
- **bwl 20** (non-torus frozen relators up to word length 20), 524 s, no budget hit:
  - 42,024 nodes; nodes per depth 1–11: 896, 13,102, 19,670, 5,809, 1,770, 506, 189, 48, 20, 9, 5. 23,039 classes.
  - Torus states: T(2,5) 20,236, T(2,7) 2,720. All 22,956 end states have R ∈ D, and no frame coincidence lies
    outside D.
  - Hub tests: 21, of which 13 have R ∈ D and 8 are HUBOPEN (§2.6).
  - Family test: 42,444 triples, **261** with g ∉ D. 76 of these are the run-Z cases and **185 are new**.
  - All 185 are separated (`certificates/round36_fthree_f3b20_famsep.txt`):
    - perm separations, by degree 4/5/6/7/8/9: 20/55/11/37/48/1;
    - cover separations (ℓ = 2), by index 6/7/8: 1/2/10.
  - The hardest case, f3b20_117 (W = x⁴yx⁻⁴yx³yx⁻³y⁻²), needed degree 9.
  - All 13 cover cases are also non-conjugate in explicit finite quotients, of orders 672 to 1,321,205,760.

(computed; GAP 185/185, Round 31 172/172, 555 controls all NOSEP)

- **bwl 21** (non-torus frozen relators up to word length 21), 716 s, no budget hit:
  - 137,952 nodes, 77,686 classes, 81,435 frozen-family searches (none hit the budget). Nodes per depth 1–25:
    896, 30,375, 60,046, 30,039, 9,860, 3,575, 1,385, 667, 371, 261, 157, 97, 74, 56, 33, 17, 7, 8, 5, 6, 5, 4, 2, 4, 2.
    The closure ends at depth 25 with a thin tail.
  - Torus states: T(2,5) 70,580, T(2,7) 6,582. All 77,162 end states have R ∈ D; no frame coincidence outside D.
  - Hub tests: 78, of which 61 have R ∈ D and 17 are HUBOPEN (§2.6).
  - Family test: 150,700 triples, **926** with g ∉ D. 298 of these are cases already certified (76 run Z, 182 bwl 20,
    40 re-entry) and **628 are new**. All 628 are separated (`certificates/round36_fthree_f3b21_famsep.txt`):
    - perm separations, by degree 4/5/6/7/8/9: 70/149/15/141/185/1;
    - cover separations by index 4/5/6/7/8/9: 1/5/25/14/20/1 (ℓ = 2 in 58 cases, ℓ = 3 in 5, ℓ = 7 in 3); the finite
      quotients G_W/core(H₁) have orders from 320 to 84,557,168,640;
    - **f3b21_383** (W = x³yx²y³x⁻¹y⁻¹x⁻¹y⁻¹x⁻³y⁻³xy, u = x²y³xy⁻³xy, v = x⁴y⁻³x⁻²y⁻¹x⁻¹y³): none of the 13 transitive
      representations of degree 3–10 separates it (complete low-index enumeration, no budget hit). SL(2,19) does:
      X = [[0,18],[1,11]], Y = [[1,2],[10,2]] satisfy W(X,Y) = I and tr u ≠ tr v
      (its line in `certificates/round36_fthree_f3b21_sl2sep.txt`; Round 32 checker 613/613 on that file). Since tr is a class function and
      tr A⁻¹ = tr A in SL(2), this proves u ≁ v^{±1} in G_W. Here tr u = 16 and tr v = 10, both of order 18: this is
      not a central sign. The images in PSL(2,19) are elements of order 9 in different conjugacy classes, which have
      the same cycle type (1², 9²) on the projective line, the smallest faithful action (degree 20). That explains
      why low-index actions miss it (heuristic explanation).
  - Five more cases needed degree 9 or 10 (f3b21_380–382 by I₇ at index 7, f3b21_572 by cycle types at degree 9,
    f3b21_591 by I₂ at index 9).
  - The number of cases does not saturate: 76 → 261 → 926 distinct case lines from bwl 18 → 20 → 21.

(computed; GAP 627/627 with 66/66 in finite quotients, Round 31 561/561, Round 32 613/613, 1,884 controls all NOSEP)

**Caveat (bwl 20, bwl 21).** The program skips, in the family test, classes whose Stab(W)-orbit computation is
infinite or exceeds its cap (“Stab infinite/large”): 1 class at bwl 20, 4 at bwl 21, 0 in the other F₃ runs. Cases on
those classes were not posed, so the statement “all cases are separated” refers to the cases the program posed.

### 2.4 F₃ with torus re-entry
Command: run Z plus `--reenter --twl 30`; 610 s.
- **Size:** 11,977 nodes (9,448 plain, 2,529 torus re-entries) and 5,655 classes. New nodes stop after depth 20; the
  deep tail is a corridor of single nodes. T(2,5) 5,209 and T(2,7) 589 states, all 5,798 end states with R ∈ D, no
  escape.
- **Hub tests:** 441, of which 297 have R ∈ D, 140 are separated exactly in Ḡ, and 4 are HUBOPEN (§2.6).
- **Family test:** 212,651 triples, 127 with g ∉ D: the 76 run-Z cases plus **51 new**. All 51 are separated
  (`certificates/round36_fthree_f3re_famsep.txt`): 39 by cycle types (one at degree 9, f3re_22 on W′₃ = x⁴y²x⁻³y⁻³x⁻¹y²)
  and 12 by I₂ (quotients of order 7680, 322,560 and 2688).
- **Caveat:** 371 of the 6,277 frozen-family searches hit the BFS budget of 20,000. The program does not break these
  down by family type. By analogy with U₁₈ᵃ in Round 35 they are probably re-entered torus families (heuristic). So
  this run is a bounded exploration, **not** an exhaustive closure at its bounds. (computed)

### 2.5 The resistant shape recurs: a second relator family (evidence for a uniform statement)
The relator of the resistant cases is W2_k = x^k yx⁻¹y⁻³xyx^{−k}y² with k = 3. It recurs in V20b (k = 5, Round 35
cases r35_other_306–319) and in V22 (k = 6, r35_other_104–117). The partners met on it have uniform shapes:
- T^± = x^{k+1}y^{±1}x^{−k}y^{±1};
- P(m, ε) = x^k y^ε x⁻¹y^m x^{−k}y^ε with m ∈ {2, −2, ±3, ±5, ±8};
- Q = x^k yx⁻¹y⁻¹x⁻¹y³xy⁻¹x^{−k}y⁻¹, and Q′ (the y ↦ y⁻¹ image).

Two facts:
- In G_W, P(−3, +) ~ (T⁺)⁻¹ (proved: x^k yx⁻¹y⁻³ = y⁻²x^k y⁻¹x⁻¹ by the relator).
- `experiments/round36_fthree_fam2.py` writes, for k = 1..12, all 33 pair shapes that occur plus 2 controls. All
  **420** cases are separated (`results/round36_fthree_fam2.txt`; GAP checker 420/420).
  - Even k always separate by cycle types (degree ≤ 8; k = 12 needs degree 9 for 17 pairs).
  - Odd k ≤ 7 need the I₂ cover for some pairs (13 / 17 / 4 / 13 pairs at k = 1 / 3 / 5 / 7). From k = 9 on, cycle
    types suffice.

This is **computed for k ≤ 12 only**, which is evidence that a uniform Lemma-R-type statement exists for this shape;
it is not a proof. The obvious analogue of ρ_k fails:
- the degree-(2k+1) representation (x ↦ shift on ℤ/2k, y ↦ (∞, 0, k)) kills W2_k;
- but it maps T⁺ and T⁻ both to X, and it cannot distinguish P(m, ε) from P(m+3, ε).

Lead 2.

### 2.6 Hub tests of the F₃ runs
- Runs Z, L 28 and re-entry each leave the same 4 HUBOPEN lines: the tenth hub with R34's s, and Lemma H's three
  partners at k = 3.
- bwl 20 leaves those 4 plus 4 more tenth-hub lines with longer s (length 30).
- bwl 21 leaves 17: 14 of the tenth-hub type (longer s) and Lemma H's three partners.
- All 37 lines are covered: the 22 tenth-hub ones by `hub10_sep_general` (§3), the 15 others by Round 35 `hub_sep`
  (k = 3).
  `round36_fthree_hubcheck.py` does the classification and a direct A₅ evaluation (ρ(H) = ρ(t) = 1 ≠ ρ(s)).

(Lean + computed)

## 3. The tenth hub (question 3)

**Theorem** (Lean `ACResearch.Round36.FThreeHub.hub10_sep_general`). Let W = x⁶y²xy² and t = xy²xy⁻¹. If s ∈ F₂
satisfies x ∈ ⟨⟨W, s⟩⟩, then for every g ∈ F₂ neither g s g⁻¹ t⁻¹ nor g s g⁻¹ t lies in ⟨⟨W⟩⟩.

*Proof.*
- Let ρ: F₂ → A₅ map x ↦ (1,2,5,3,4)⁻¹ and y ↦ (1,2,3)⁻¹. This is R34's A₅ image, written for the left action.
- Then ρ(W) = ρ(t) = 1 and ρ(x) ≠ 1 (`decide` on Perm (Fin 5)).
- If gsg⁻¹t^{∓1} ∈ ⟨⟨W⟩⟩, then ρ(s) = 1, so ρ kills ⟨⟨W, s⟩⟩ ∋ x. Contradiction. ∎

Every state (W, s) reached from a candidate presents the trivial group. So **at every bound and in every class, the hub
x⁶y²xy² gives no Lemma-S coincidence with partner t**: R34's tenth HUBOPEN case is closed uniformly.

`hub10_not_conj` is the IsConj form for R34's word s = (x²y)⁵xyxy. Side remarks (computed, GAP):
- ⟨x, y | W, t⟩ has order 120.
- For x^a y²xy² with partner t, |H₁⟨W, t⟩| = |a − 7|. The cases a = 6 and a = 8 need a non-abelian quotient (A₅,
  resp. PSL(2,7)).

## 4. The recurring pair: Lemmas R and R′ (question 3)

**Setting.** A frozen relator W is met with a torus partner and a hub partner whose frames lie in different double
cosets:
- the relator W_k = x^{k+1}yxyx^{−k−1}yx⁻¹y⁻²;
- the torus partner a_k = x^{k+1}yx^{−k}y;
- the hub partner b_k = x^{k+1}yx^{−k}y⁻⁴.

It occurs in F₃ (k = 3, case 7) and in V22 (k = 6, case r35_other_0). Relatives with the same b_k are F₃ case 25 (a₃ on
W′₃), V22/V20b cases 118–119, 269, 320–321 and 338 (partners c_k, d_k on W_k, W′_k and a third relator), and the
long-partner cases f3b20_10 and r35_other_1–3 and 339.

**Lemma R** (Lean `recpair_sep_all`, `recpair_sep_of_kill`, `recpair_sep_all2`).

*Construction.* Let k ≥ 1 and Ω = ℤ/(2k+2) ∪ {∞}. Let X be the shift by 1 fixing ∞, Y the 3-cycle ∞ → 0 → k+1 → ∞,
and Z = X^{k+1}.

*Proof steps.*
1. Y³ = 1, Z² = 1, XZ = ZX and YZY = Z. Hence ZYZ = Y⁻¹, ZY⁻¹Z = Y and (X^k)⁻¹ = XZ.
2. The representation kills both relators:
   - ρ(W_k) = ZYXYZYX⁻¹Y = ZYX(YZY)X⁻¹Y = ZYXZX⁻¹Y = ZYZY = Z(YZY) = Z² = 1;
   - ρ(W′_k) = ZY⁻¹ZY⁻¹ = YY⁻¹ = 1.
3. ρ(a_k) = ZY(XZ)Y = (ZYZ)XY = Y⁻¹XY, of order 2k+2.
4. ρ(b_k) = ZY(XZ)Y⁻¹ = Y⁻¹XY⁻¹ = Y⁻¹(XY)Y. Here (XY)^j(∞) = j for 1 ≤ j ≤ k+1 and (XY)(k+1) = ∞, so XY has cycle type
   (k+2, k+1). Since (2k+2) mod (k+2) = k ≠ 0, ρ(b_k)^{2k+2} ≠ 1.
5. Orders are class invariants and ρ(b_k⁻¹) has the same order. So a_k ≁ b_k^{±1} modulo any relator killed by ρ. ∎

**Lemma R′** (Lean `hubpartner_sep`). Modulo any relator killed by ρ_k, b_k ≁ u^{±1} for every u with
ρ_k(u)^{2k+2} = 1. This holds for every k ≥ 1, with the same proof as Lemma R.
- c_k = x^{k+1}yx^{−k−1}yx⁻¹y⁻³ satisfies ρ(c_k) = (ZYZ)YX⁻¹ = X⁻¹ (`recpair_sep_ck`).
- d_k = x^k yx^{−k}y⁻³x⁻¹y satisfies ρ(d_k) = X^k(YZY) = X^{2k+1} (`recpair_sep_dk`).

**Coverage and checks.**
- k = 0 is covered by `recpair_sep_mod2` (degree 4, all even k).
- Numeric check independent of Lean: `round36_fthree_recpair.py lemmaR 300`.
- `round36_fthree_recpair.py uniform` lists the 14 cases of all runs that these lemmas close for every k: 7 by literal
  shape, and 7 through the kernel form, where ρ_k(W) = 1 and ρ_k(u)^{2k+2} = 1 are checked by the script.
- So the mechanism "torus or shift-like partner against the hub partner b_k of a relator in ker ρ_k" is closed for the
  whole shape at every bound.
- The first, computer-found route is superseded: 15 periodic residue-class certificates
  (`certificates/round36_fthree_recpair.txt`), covering 97.1 % of residues mod 2520.

## 5. The family test as a routine step (question 4) and a regression

- **E(5), E(6), E(7).**
  - Seeds: Round 34's (`round34_e562_ckptseeds.py` on the r25orb closures, cap 44/48/48).
  - Options: `--wl 30 --bwl 30 --L 32 --budget 50000 --depth 40 --hub --famtest 36`, with and without `--reenter`.
  - Results are in §0.9: no triple with g ∉ D arises in any run. This matches E562's frame rigidity: all
    coincidences lie in D.
  - With re-entry, E(5) and E(6) each meet one hub class (306 resp. 75 hub nodes) and E(7) meets none. All these
    partner tests are separated exactly in Ḡ.
  - (computed; bounded: wl/bwl 30, L 32, cap 36)
- **V20c** (seeds `v20c_f0_c28`, `v20c_f1_c28` from `results/round30_bridgelemma_seeds.tar.gz`; wl 21, bwl 22, L 26,
  re-entry, depth 40). Results are in §0.9. The 3 cases have W = x⁶y²x⁻¹y⁻²x⁻⁵y²x⁻¹y⁻², and all three are separated
  by one degree-7 representation (`certificates/round36_fthree_v20c_famsep.txt`). (computed)
- **Regression of Round 35** (`certificates/round36_fthree_r35_famsep.txt`; §0.10). No target list and no per-case
  choice is needed. (computed)

## 6. What is and is not shown

**Shown** (computed, with two independent checkers each):
- In every explored region, every frozen family met twice with frames in different double cosets is separated. The
  regions are:
  - F₃: run Z, L 28, bwl 20, bwl 21 and re-entry (1,034 distinct F₃ cases in all: 76 + 185 + 51 + 628, plus the
    L 28 cases, which are among the 76);
  - V20c and E(5)–E(7);
  - the Round 35 runs of V22, V20a, V20b and U₁₈ᵃ.
- So none of these coincidences gives an element of Ŝ outside D, and F₃ stays a candidate.

**Shown** (Lean): two mechanisms are closed at every bound, the tenth hub and the recurring pair (Lemmas R and R′).

**Not shown:** finiteness of Ŝ(F₃), or of any Ŝ(U).
- The F₃ runs are bounded: partner WL ≤ 16, non-torus frozen relators WL ≤ 18, 20 or 21, frozen balls L ≤ 26/28,
  family-test cap 30/32, torus re-entry only up to length 30.
- The family test skipped 1 (bwl 20) and 4 (bwl 21) classes with an infinite or too large Stab(W) orbit (§2.3).
- The re-entry run has 371 budget hits (§2.4).
- From bwl 18 to bwl 20 to bwl 21 the number of classes grew 3,838 → 23,039 → 77,686 and the number of family-test
  case lines 76 → 261 → 926. The case count does not saturate.
- Each case found is separated, but a bridge lemma controlling all bridges is still missing.

**No connection was found.** No run produced FAMESC, HUBESC or ESCAPE, and no case was answered "conjugate". So no AC
certificate had to be built, and the coordinator verifiers (`round24_coordinator_acverify.py`,
`round24_coordinator_chirality_replay.py`) had nothing to check.

## 7. Reproduction and files

**Build:** `g++ -O2 -o open35 experiments/round35_closure_open.cpp`; `g++ -O2 -o lowindex experiments/round33_bridge4_lowindex.cpp`.
Run every heavy step as `nice -n 10 bash -c 'ulimit -v 3000000; …'`.

**Steps.**
1. Runs: the commands are printed above each block of `results/round36_fthree_runs.txt`. Times: F₃ run Z 87 s, L 28
   151 s, bwl 20 524 s, bwl 21 716 s, re-entry 610 s, V20c 70 s, each E(n) under 10 s.
2. Cases: `python3 experiments/round35_closure_famcases.py cases.g RUN.txt`, then the list of W.
3. Representations: `./lowindex 8 < W.txt > W8.lis`, and degree 9–11 for the few NOSEP cases (f3b20_117, f3re_22;
   for bwl 21 `./lowindex 10` on the 6 NOSEP cases, with ELLS 2,3,5,7). The last bwl 21 case, f3b21_383, was decided
   by `./sl2fast 61 W u v` (`gcc -O2 -o sl2fast experiments/round36_fthree_sl2fast.c`).
4. Separation: `python3 experiments/round36_fthree_coversep.py cases.g W8.lis 2,3 8`. For the r35 regression, use
   ELLS 2,3,5,7 and degree ≤ 10.
5. All checks: `nice -n 10 bash -c 'ulimit -S -v 3000000; bash experiments/round36_fthree_checkall.sh' >
   results/round36_fthree_checks.txt 2>&1` (a few minutes; the Lean step lifts the soft memory limit). Sections:
   case questions, coverage, Round 31 checker, GAP checker with quotients, quotient structure, SL(2) certificates,
   controls, recurring pair, hub lines, Lean.

**Files written** (all new):
- `experiments/`:
  - producer `round36_fthree_coversep.py` and GAP checker `round36_fthree_covercheck.g`;
  - `round36_fthree_taucheck.py`, `round36_fthree_coverage.py`, `round36_fthree_hubcheck.py`, `round36_fthree_calib.py`, `round36_fthree_recpair.py`,
    `round36_fthree_q2struct.g`, `round36_fthree_fam2.py`, `round36_fthree_checkall.sh`;
  - `round36_fthree_sl2search.py` and `round36_fthree_sl2fast.c` (SL(2,p) trace search), and
    `round36_fthree_exact2I.py` (exact binary icosahedral check).
- `certificates/`:
  - `round36_fthree_{f3,f3b20,f3re,f3b21,v20c,r35}_famsep.txt` (CASE + SEP lines, 76 + 185 + 51 + 628 + 3 + 418 =
    1,361 cases; f3b21 also has one SL2SEP line);
  - `round36_fthree_{f3,f3b20,f3re,f3b21,v20c,r35}_permsep.txt` (Round 31 format);
  - `round36_fthree_sl2sep.txt` (37 SL(2,p) certificates for the cover cases of run Z, bwl 20, re-entry),
    `round36_fthree_all_sl2sep.txt` (726 SL(2,p) certificates for the 733 cases of the other five files) and
    `round36_fthree_f3b21_sl2sep.txt` (613 of the 628 bwl 21 cases, among them f3b21_383), all in Round 32 format;
  - `round36_fthree_recpair.txt` and `round36_fthree_recpair_base.txt`.
- `results/`: `round36_fthree_runs.txt` (commands, summaries, all FAMOPEN and HUBOPEN lines),
  `round36_fthree_checks.txt` and `round36_fthree_fam2.txt` (§2.5).
- `lean/ACResearch/Round36/`: `FThreeHub.lean` and `FThreeRecPair.lean`.
  - No sorry, no native_decide.
  - `#print axioms` gives [propext, Classical.choice, Quot.sound] for: `hub10_sep`, `hub10_sep_general`,
    `hub10_not_conj`, `recpair_sep_mod2/4/8`, `recpair_sep_all`, `recpair_sep_of_kill`, `recpair_sep_all2`,
    `hubpartner_sep`, `recpair_sep_ck`, `recpair_sep_dk`.
  - Compile with `cd lean; lake env lean ACResearch/Round36/FThreeHub.lean`, and the same for FThreeRecPair. Neither
    file imports another new file.

## 8. Leads for Round 37

1. **A bridge lemma for F₃, not more cases.** Each cap increase multiplies the cross-family cases (76 → 261 → 926
   case lines from bwl 18 to 20 to 21; +51 with re-entry). All of them are separated, almost always at degree ≤ 8;
   the first case beyond degree 10 (f3b21_383) appeared at bwl 21 and fell to SL(2,19). Two approaches:
   - Find uniform separating families for recurring W shapes, as Lemma R does.
     - SL(2) characters are the natural tool: 726/733 + 613/628 cases have an SL(2,p) trace separation.
     - SL(2,5) alone handles 316, among them the resistant cases 10 and 15 (central sign).
     - A Lemma-H-style statement would say that, for a whole W shape, a k-dependent SL(2,ℂ) representation gives
       tr τ(s₁) = −tr s₂ ≠ 0.
   - Prove complexity monotonicity for frozen families, e.g. by exact torus-family re-entry via R30 Theorem T plus
     amalgam normal forms (Round 35 §7), so that the closure becomes a finite certificate.
2. **Uniform lemmas for the recurring relator families.** Several relator shapes recur across F₃ (k = 3), V20b (k = 5)
   and V22 (k = 6), including the resistant family W2_k (§2.5).
   - Lemma R′ shows how one k-dependent representation can decide a whole partner family modulo every relator in its
     kernel.
   - For W2_k, the 420 separations at k ≤ 12 suggest such a family. It would need ρ(y) of order > 3, since P(m) and
     P(m+3) must be told apart, and an F₂-cover for odd k, since T⁺ and T⁻ must be told apart.
   - A proof for all k and all m would close the resistant mechanism in all three candidates at once.
3. **Exhaustive re-entry runs.** The F₃ re-entry run now finishes but has 371 budget hits, and V20b with re-entry is
   still unfinished. An exact torus re-entry (R30 Theorem T) would remove the budget dependence. The family test plus
   `coversep` is ready to decide every case such runs produce.
