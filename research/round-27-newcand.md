# Round 27 — track `newcand`: census of torus-pair presentations up to length 24 through the Round 26 filter. The entire D₃-type "W-family" (R48, U₁₇, V21, V23, …) is eliminated by one uniform twisted partner. Four new D₆ classes (V20a, V20b, V20c, V22) and 37 order-4 classes survive every filter applied. No disproof.

2026-12-13. Ordinary (rank-2) AC only. **No disproof is claimed.** Every "survivor" below is only a candidate: it has passed bounded searches, and no invariant separating it from its decisive image is known.

Labels: **proved** (proof given here or cited), **Lean** (machine-checked; no `sorry`, no `native_decide`; axioms `propext`, `Classical.choice`, `Quot.sound`), **computed** (reproduction command in §8), **conjectured**, **external** (with citation).

Notation follows Rounds 24–26:
- Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}) ⊆ GL₂(ℤ).
- T(p,q) means a word Aut-equivalent to x^p y^q.
- ι is x ↦ x⁻¹, y ↦ y⁻¹, with μ(ι) = −I.
- J = [[0,1],[1,0]] and T = [[1,1],[0,1]].
- E-numbers (E63, …) are root indices of merged classes in this round's enumeration (`results/round27_newcand_enum24.jsonl`). R-numbers are Round 24 seed names. V-names are this round's new order-12 classes.
- W_m = (x³YXyXY, x y^m x Y^{m+1}) (types T(2,3) + T(2,2m+1)). F(a,b,c,d) = (x^a y X^b y, y^c x Y^d x).

## Summary

1. **Theory: which local symmetry groups occur, and how many decisive questions they leave (§1, proved).**
   - −I ∈ Ŝ for every torus pair (Lemma 1.1).
   - A hidden symmetry of one relator is a reflection or a transvection in an adapted basis; two hidden reflections of one relator already make Ŝ infinite (Lemma 1.2).
   - Hidden reflections force a non-trivial centre of the one-relator group (Lemma 1.3), so they come only from Pietrowski-type relators. T(p,q) with p, q ≥ 3 has none (Lemma 1.4).
   - For two T(2,·) relators the hidden group is D₆, D₃ or infinite (Lemma 1.5). So the certified groups of torus pairs have order 12, 4 or 2, exactly as observed.
   - A certified group containing a swap-type reflection, which includes every order-4 group here, leaves **one** decisive question (Proposition 1.7).
   - A finite Ŝ containing an order-4 H is one of four explicit groups; for order 12 it is H itself (Proposition 1.8).
2. **Enumeration (computed, §2).**
   - All pairs of torus-type relators of every type T(p,q), total length 10–24, |det| = 1: 8,584 pairs in 524 Aut-classes.
   - These were merged by frozen moves, the certified groups computed, and triviality decided by GAP.
   - 65 merged classes of the trivial group have a finite certified group: 11 of order 12, 47 of order 4 and 7 of order 2.
   - The 11 order-12 classes are C4, R107, R137, U₁₇, U₁₈ᵃ and six new ones: V20a, V20b, V20c, V21, V22, V23.
3. **The W-family is eliminated (computed, verified; Lean for R48 and V21).** The Aut-classes of R48 and U₁₇ are W₂ and W₃ (equal canonical keys), and V21 = W₅, V23 = W₆. For every m = 2, …, 10:
   - the frozen family of the T(2,3) relator of W_m contains the twisted T(2,2m+1) partner
     **v_n = xyxyxy·A(XYXY·A)^{m−1}·Xyxyxy·B(xyxy·B)^{m−2}** (A = XYYXYXYY, B = xyyxyxyy), of length 12n − 20 with n = 2m+1;
   - its hidden reflection gives W_m ~AC H(W_m) with **μ(H) = [[−1,−13],[0,1]] for every m**, outside the order-12 group;
   - all nine certificates are accepted by the coordinator verifier.
   - Full checks (letter-for-letter endpoint, three negative controls, coordinator chirality replay) passed for:
     - V21: 5,885 moves, 874,842 elementary;
     - V23: 8,493 moves, 1,535,381 elementary;
     - R48 = W₂: 949 moves, 50,307 elementary.
   - Lean: `NewcandR48.lean` (`stabR48_matrices_infinite`) and `NewcandV21.lean` (`stabV21_matrices_infinite`) prove that Ŝ is infinite.
   - GAP: W_m is trivial for m = 2, 3, 5, 6, 8, 9 and has order 120 for m = 4, 7, 10. *Conjecture: W_m ~AC H(W_m) for all m ≥ 2.*
   - So **every trivial order-12 class with hidden group D₃ (trace −1) found here is eliminated**. All order-12 survivors are D₆ classes (trace 1) of the family F.
   - V21 and V23 passed the filter at partner length 100 and the closed searches to cap 33/35 with nothing outside G. They escape only at partner lengths 112 and 136, the U₁₇ phenomenon again.
4. **Other eliminations (computed, verified certificates where stated, §4).**
   - E436 = (xyXyxY, x⁹y⁸): twisted escape; certificate of 1,203 moves, all checks passed.
   - E23, E115, E222 and E228 are AC-trivial: certificates of 65, 29, 153 and 71 moves.
   - E59, E120, E279 and E334 have infinite Ŝ by the closed search.
   - E126, E296, E361 and E378 are undecided (orbit budget).
5. **Survivors (computed; Lean, §5).**
   - **Order 12: V20a, V20c, V20b, V22 (ranked).** All four are F-family D₆ classes with a Lean-proved order-12 subgroup (`NewcandSurvey.lean`). Each passes:
     - the torus skeleton to **partner length 300** (exactly the two own families; nothing outside G);
     - closed Aut-quotient searches to cap L+12 with a full junction census of the component (no bridge families). V20a was also run to cap 42, where every orbit of canonical length ≤ 39 (226,428 orbits) was expanded with nothing outside G₁₂;
     - greedy trivialisation searches;
     - Aut-level lookups in all public lists (AC-19, AC-19-ext, AC-1M, 1190 MS, SAIR).
     Each has a single decisive presentation. V20a is the most rigid class seen in four rounds: 1,046 orbits up to canonical length 32 at store 33.
   - **Order 4: 37 classes** with a Lean-proved order-4 subgroup (`NewcandOrder4.lean`), a skeleton clean to partner length 100 (and 150, see §5.2), closed searches clean to cap L+8, and one decisive question each.
6. **Families (computed; conjectured, §6).** F(a,b,c,d) with (a−b)(c−d) = 3 always has hidden group D₆ (proved).
   - F(4,1,c+1,c) (containing C4, R107, V20b, V22) is trivial for c = 2, 3, 5, 6, 8, 9 and has order 120 for c = 1, 4, 7, 10. Conjecture: trivial ⟺ c ≢ 1 (mod 3), the same period as the W-family.
   - The next two trivial members, F(4,1,9,8) and F(4,1,10,9) (lengths 26 and 28), have Lean-proved order-12 subgroups (`NewcandFamily.lean`). They are clean in the skeleton to partner length 200, and their closed components close completely at cap L+6, with 220 and 245 orbits. So the subfamily keeps producing D₆-candidates that all look alike under the filter.

## 1. Theory

### 1.1 Setting (standard)

U = (r, s) is a balanced presentation of the trivial group, and S(U) = {σ ∈ Aut F₂ : σU ~AC U}.
- Inn F₂ ⊆ S(U), and Ker(μ) = Inn F₂ (Nielsen, external).
- So Ŝ(U) ≅ S(U)/Inn F₂ is the stabiliser of the AC class [U] under Out(F₂) = GL₂(ℤ).
- AC-trivial ⇒ Ŝ(U) = GL₂(ℤ) (Round 24 Lemma 1.4). Hence Ŝ(U) ≠ GL₂(ℤ) disproves AC; finiteness is sufficient but not necessary.
- det(ab r, ab s) = ±1, so ab r is primitive and H₁(G_r) ≅ ℤ for G_r = ⟨x, y | r⟩.

### 1.2 Lemma 1.1 (ι inverts every torus relator; proved)

*If r ~ θ(x^P y^Q)^{±1} for some θ ∈ Aut F₂, then ι(r) ~ r⁻¹. Hence −I ∈ Ŝ(U) whenever both relators are of torus type.*

*Proof.*
1. −I is central and Ker μ = Inn, so ιθι⁻¹ = c_g∘θ.
2. ι(x^P y^Q) = x^{−P}y^{−Q} is a cyclic permutation of (x^P y^Q)⁻¹.
3. So ι(r) ~ θ(x^P y^Q)^{∓1} ~ r⁻¹.
4. Inversion and conjugation are AC moves. ∎

(Computed check: for all 524 classes a lift of −I maps each relator to a cyclic permutation of its inverse; field `iota_state`.)

### 1.3 Lemma 1.2 (shape of hidden symmetries; proved)

Call σ a *hidden symmetry* of r if σ(r) ~ r^{±1} and the induced automorphism σ̄ of G_r is inner. Then σ ∈ S(r, s) for every partner s (frozen moves; Round 24 `mem_stab_of_frozen`).

*Claim.* In a basis (v = ab r, w), μ(σ) = [[ε, c],[0, 1]].

*Proof.* μ(σ)v = ±v. Since σ̄ is inner, it acts trivially on Z²/⟨v⟩. ∎

*Consequences.*
- (a) Two different hidden reflections of one r multiply to a transvection of infinite order. So if Ŝ is finite, each relator contributes at most one hidden reflection.
- (b) [[−1,c],[0,1]] is *swap-type* (conjugate to J) iff c is odd. Every hidden reflection of a T(2,n) relator is swap-type, because the (±1)-eigenvectors (1,0) and (n,2) of β̄_n have determinant 2.

### 1.4 Lemma 1.3 (hidden reflections need a centre; proved)

*If r is not primitive and has a hidden symmetry σ with μ(σ) a reflection, then Z(G_r) ≠ 1.*

*Proof.*
1. Every reflection of GL₂(ℤ) is conjugate to diag(1,−1) or J (classical). After a change of basis and an inner correction, σ = ε_y or σ = swap, an involution.
2. Write σ̄ = c_k. Then c_{k²} = σ̄² = id, so k² is central.
3. If Z(G_r) = 1, then k² = 1. G_r is torsion-free, because r is not a proper power since ab r is primitive (Karrass–Magnus–Solitar, external). So k = 1.
4. Then ȳ = ȳ⁻¹ (for ε_y) or x̄ = ȳ (for swap), so G_r is cyclic and G_r ≅ ℤ.
5. A one-relator group that is free of rank 1 has a primitive relator (external: Lyndon–Schupp, Prop. II.5.10), a contradiction. ∎

**Remarks (external).**
- Murasugi (1964): the centre of a non-abelian one-relator group is trivial or infinite cyclic.
- Pietrowski (1974): one-relator groups with non-trivial centre are stem products of cyclic groups, or HNN extensions of such with cyclic associated subgroups (as quoted in arXiv:2501.18306, Thm 1.7.2).
- Gilbert–Howie–Metaftsis–Raptis (2000, quoted ibid.): for abelianisation of rank 1, Out(G) ≅ ℤ/2 except for ⟨a,b | a^m = b^m⟩.
- So hidden reflections come only from Pietrowski-type relators. Torus-knot groups are the two-vertex stem products. Longer stem products (e.g. ⟨a,b,c | a² = b³, b⁵ = c⁷⟩) were not enumerated (Leads).
- Baumslag–Solitar relators y x^a Y x^{−(a±1)} carry hidden transvections, so Ŝ is infinite for any presentation containing one (re-derived).

### 1.5 Lemma 1.4 (no hidden symmetry for T(p,q), p, q ≥ 3; proved)

The four Whitehead maps send x^p y^q to cyclic words of lengths 2p+q, 2p+q−2, p+2q, p+2q−2, all > p+q. By peak reduction (Whitehead; Lyndon–Schupp I.4.17–4.20, external), Stab_Out([x^p y^q]^±) consists of signed permutations, and only ±I fix the word because p ≠ q. ι is not hidden, since it acts as −1 on H₁. ∎

For T(2,n), y ↦ yX preserves length, and the hidden symmetry is β_n. By Lemma 1.2(a), if Ŝ is finite the hidden group of a T(2,n) relator is exactly {I, ρ_r}.

### 1.6 Lemma 1.5 (double-T(2,·) local groups; proved)

*For T(2,·) relators r, s with det(ab r, ab s) = ±1, tr(ρ_rρ_s) = −2 ± αδ with α, δ odd. So ⟨ρ_r, ρ_s⟩ is D₆ (trace 1), D₃ (trace −1) or infinite.*

*Proof.* In the basis (ab r, ab s), Lemma 1.2(b) gives ρ_r = [[−1, ±α],[0,1]] and ρ_s = [[1,0],[±δ,−1]], where the (+1)-eigenvector has determinant ±2 against the (−1)-eigenvector, so α and δ are odd. ∎

**Corollary 1.6 (proved).** With −I, the certified local group of a torus pair is:
- of order 12 or infinite for two T(2,·) relators;
- {±I, ±ρ} for one T(2,·) and one T(p,q) relator with p, q ≥ 3;
- {±I} otherwise;

unless state symmetries or frame comparisons add more. The enumeration's certified orders are exactly 12, 4 and 2. The order-12 classes split by trace: D₆ (trace 1) and D₃ + ι (trace −1).

### 1.7 Decisive questions and possible finite stabilisers

**Proposition 1.7 (one decisive question; proved).** Let H ⊆ Ŝ(U) contain a swap-type reflection ρ, and let P satisfy P⁻¹ρP = J. For every g ∈ H·P M P⁻¹·H with M ∈ {T^{±1}, (Tᵗ)^{±1}}:

  **Ŝ(U) = GL₂(ℤ) ⟺ g(U) ~AC U.**

*Proof.* ⟨J, T⟩ = GL₂(ℤ) (classical), so ⟨H, g⟩ ⊇ P⟨J, M⟩P⁻¹ = GL₂(ℤ). ∎

`experiments/round27_newcand_decisive.py` lists such g and minimises the cyclic length of g(U); the result does not depend on the lift. For C4 it returns length 17, matching Round 24's T_y(C4). For the order-12 classes Round 24's `round24_chirality_decisive.py` gives the same lengths.

**Proposition 1.8 (finite stabilisers containing H; proved from classical facts).**
1. The finite subgroups of GL₂(ℤ) form 13 conjugacy classes; the maximal ones are D₄ = Stab(Farey edge) and D₆ = Stab(Farey triangle) (Newman, *Integral Matrices*; Serre, *Trees*; external).
2. With −I ∈ Ŝ, a finite Ŝ is ⟨−I⟩, C₄, C₆, one of the two D₂, D₄ or D₆.
3. A finite group fixes a vertex of the Farey tree (Serre). If H ∋ ρ is swap-type, with (+1)-eigenvector u and (−1)-eigenvector v, then Fix(ρ) is the path T₁ — e — T₂, where e = {p, q}, p = (u+v)/2, q = (u−v)/2, T₁ = {p, q, u} and T₂ = {p, q, v}. So a finite Ŝ ⊇ {±I, ±ρ} is one of H, Stab(T₁) ≅ D₆, Stab(e) ≅ D₄ or Stab(T₂) ≅ D₆.
4. For |H| = 12 the only finite possibility is H. Order-4 survivors can gain symmetries without being eliminated, so they are "unstable" candidates; order-12 survivors are "stable".

### 1.8 The D₆ family F (proved)

**Proposition 1.9.**
- x^a y X^b y = θ(x^{a+b} y²) with θ: y ↦ x^{−b}y. So it is T(2,a+b) for a+b odd, with hidden reflection [[1, b−a],[0,−1]]; y^c x Y^d x has [[−1,0],[d−c,1]].
- det = (a−b)(c−d) − 4 and trace = (a−b)(c−d) − 2. So a trivial group with a finite hidden group needs (a−b)(c−d) = 3, which gives D₆.
- Members (up to swap and ε_y): C3 = F(2,1,5,2), C4 = ε_y F(4,1,3,2), R107 = F(4,1,4,3), R137 = F(3,2,5,2), U₁₈ᵃ = F(3,2,6,3), V20a = ε_y F(4,3,6,3), V20b = ε_y F(4,1,6,5), V20c = ε_y F(3,2,7,4), V22 = ε_y F(4,1,7,6).

The W-family W_m (first relator T(2,3) = x³YXyXY, hidden reflection [[2,3],[−1,−2]]; second relator x y^m x Y^{m+1}, hidden reflection [[−1,0],[1,1]] for every m) has trace −1, hence D₃, and order 12 with ι. It contains R48 (= W₂ up to Aut), U₁₇ (= W₃), V21 (= W₅) and V23 (= W₆). All are eliminated in §4.1.

## 2. Enumeration (computed)

Method (`experiments/round27_newcand_enum.py`):
1. **Torus words.** All cyclic words of length ≤ 19 Aut-equivalent to x^P y^Q, for P > Q ≥ 2, gcd = 1 and P+Q ≤ 19, found by length-bounded Whitehead BFS (complete by peak reduction): 42 types, 1,544 words.
2. **Pairs.** All pairs with |det| = 1 and total length 10–24: 8,584 pairs.
3. **Aut-classes.** Canonical keys from the Round 25 engine: 524 classes.
4. **Local groups.** Hidden reflections of the T(2,·) relators, the state stabiliser and the closure G_loc. Torus keys of both relators (an exact conjugacy invariant of the transported partner; Round 25 Prop. 3.1).
5. **Merging.** Classes sharing a torus key are related by one frozen move up to Aut (Round 24 Lemma G0); they were merged by union–find. Frames were propagated by BFS, local groups transported to the root frame and frame comparisons added. Result: 303 components, 214 with a finite merged group.
6. **Triviality.** GAP coset enumeration, ≤ 300,000 cosets.

Result: 65 trivial components with a finite certified group (11 of order 12, 47 of order 4, 7 of order 2). Among the non-trivial or undecided components with a finite group there are 15 of order 12, 93 of order 4 and 41 of order 2.

| class | canonical presentation | L | types | trace | family | status (this report) |
|---|---|---|---|---|---|---|
| C4 | (xxYYYYY, xyXyXyXyxY) | 14 | T(2,5)² | 1 | F | Round 24–26 candidate; clean here |
| R107 | (xxYYYYY, xyXyXyXyXyxYxY) | 16 | T(2,5), T(2,7) | 1 | F | clean here |
| R137 | (xxxYXXY, xyyxYYYYY) | 16 | T(2,5), T(2,7) | 1 | F | clean here |
| U₁₇ | (xxYXyXY, xyxyxyxYXYXYXY) | 17 | T(2,3), T(2,7) | −1 | W₃ | eliminated (Round 26) |
| U₁₈ᵃ | (xxxYXXY, xyyyxYYYYYY) | 18 | T(2,5), T(2,9) | 1 | F | clean here |
| **V20a** | (xxxxYXXXY, xyyyxYYYYYY) | 20 | T(2,7), T(2,9) | 1 | F | **survivor** |
| **V20b** | (xxxxYXY, xyyyyyxYYYYYY) | 20 | T(2,5), T(2,11) | 1 | F | **survivor** |
| **V20c** | (xxxYXXY, xyyyyxYYYYYYY) | 20 | T(2,5), T(2,11) | 1 | F | **survivor** |
| V21 | (xxxYXyXY, xyyyyyxYYYYYY) | 21 | T(2,3), T(2,11) | −1 | W₅ | **eliminated (§4.1)** |
| **V22** | (xxxxYXY, xyyyyyyxYYYYYYY) | 22 | T(2,5), T(2,13) | 1 | F | **survivor** |
| V23 | (xxxYXyXY, xyyyyyyxYYYYYYY) | 23 | T(2,3), T(2,13) | −1 | W₆ | **eliminated (§4.1)** |

- The hidden reflections in the source frame are: V20a and V20c [[1,1],[0,−1]], [[−1,0],[3,1]]; V20b and V22 [[1,3],[0,−1]], [[−1,0],[1,1]]; V21 and V23 [[2,3],[−1,−2]], [[−1,0],[1,1]] (plus ι).
- The torus keys of the V-classes differ from each other and from those of C4, R107, R137, U₁₇, U₁₈ᵃ, R48, R325, C3, U₁₈ᵇ, U₁₈ᶜ and AK(3). Whether any two are AC-equivalent up to Aut is open.
- Calibration (length ≤ 18): the merge removes C3, R48, U₁₈ᵇ and U₁₈ᶜ (infinite transported groups). This is consistent with Rounds 24–26 and §4.1.
- Non-trivial order-12 classes (GAP index) include (xxxxYXXXY, xyyxYYYYY) 2184, (xxxxYXY, xyyyyxYYYYY) 120, (xxxYXyXY, xyyyyxYYYYY) = W₄ 120, (xxxxxYXXY, xyyyyxYYYYY) 504 and (xxxYXXY, xyyyyyxYYYYYYYY) 15600.

## 3. The filter (computed)

For each of the 65 components (`experiments/round27_newcand_filter.py`):
1. torus skeleton `--Lt 100 --nocache`;
2. closed framed Aut-quotient search to cap L+8 (store cap+2, prodcap cap+12, ≤ 2.5·10⁶ orbits, ≤ 200 s, `--stop-infinite`) with reference group H.

The order-12 classes surviving this went on to a second stage, skeleton L_t = 150, closed search to cap L+12 with a checkpoint, and the junction census (`round26_families_junctions.cpp`). The four survivors of that stage then went to L_t = 300.

| order | classes | AC-trivial | escape | Ŝ infinite (closed) | undecided | survive |
|---|---|---|---|---|---|---|
| 12 | 11 | 0 | 3: U₁₇ (L_t = 100), V21, V23 (L_t = 150) | 0 | 0 | 8: C4, R107, R137, U₁₈ᵃ, V20a, V20b, V20c, V22 |
| 4 | 47 | 3: E23, E115, E222 | 1: E436 | 3: E59, E120, E279 | 3: E126, E361, E378 | 37 |
| 2 | 7 | 1: E228 | 0 | 1: E334 | 1: E296 | 4: E267, E295, E379, E416 |

Calibration:
- C4 gives 32 skeleton families at L_t = 100, as in Round 26, and stays inside D₆ at cap 22.
- U₁₇'s escape is re-found.
- **V21 and V23 were clean at L_t = 100 and in closed searches to cap 33 and 35** (2,907 and 3,256 orbits, census clean). At L_t = 150 the skeleton finds a third family: a T(2,11), resp. T(2,13), partner of 112, resp. 136, letters, with hidden reflection outside G (`results/round27_newcand_deep_skeletons.txt`).

## 4. Eliminations with certificates

### 4.1 The W-family: Ŝ(W_m) is infinite for m = 2, …, 10 (computed, verified; Lean for m = 2, 5)

**Identification (computed).** `r25orb --canon-stdin` gives R48 = (xxxyXXy, xyXYYYXy) and W₂ = (xxxYXyXY, xyyxYYY) the same canonical key (length 15). U₁₇ and W₃ have the same key (xxxyXYXy, xyyyyxYYY). V21 = W₅ and V23 = W₆ literally.

**The uniform partner (computed).** Take θ with θ(x³YXyXY) = x³y² (θ: x ↦ xYXX, y ↦ YXYXYXX). The skeleton partners in θ-coordinates are, for n = 5 (R48, L_t = 60), 7 (U₁₇, Round 26), 11 (V21) and 13 (V23):

  v_n = xyxyxy · A (XYXY A)^{m−1} · Xyxyxy · B (xyxy B)^{m−2},  A = XYYXYXYY, B = xyyxyxyy, n = 2m+1, |v_n| = 12n − 20.

`experiments/round27_newcand_wfamily.py` takes this formula for every m = 2, …, 10 and checks the following:
- the Round 26 construction (`round27_newcand_cert.py`, a streaming copy of `round26_families_cert.py`) asserts by an explicit normal-form witness that v_n is conjugate in ⟨x,y | x³y²⟩ to θ(x y^m x Y^{m+1}), and that v_n is a T(2,n) word;
- it writes the certificate W_m ~AC H_m(W_m) (path A frozen, the hidden reflection of v_n, path C);
- the coordinator verifier accepts it, the endpoint is H_m(start) letter for letter, and **μ(H_m) = [[−1,−13],[0,1]] for all m**;
- this matrix is not in G_W = ⟨[[2,3],[−1,−2]], [[−1,0],[1,1]], −I⟩ (order 12), and ⟨G_W, μ(H_m)⟩ is infinite.

Output: `results/round27_newcand_wfamily.txt`.

| m | n | \|v_n\| | L(W_m) | GAP order | coordinator moves | full check (replay, controls) |
|---|---|---|---|---|---|---|
| 2 | 5 | 40 | 15 | 1 (R48) | 941 (R48 form: 949) | R48 form: yes (§4.1.1) |
| 3 | 7 | 64 | 17 | 1 (U₁₇) | 2,109 | Round 26 (U₁₇ form) |
| 4 | 9 | 88 | 19 | 120 | 3,757 | — |
| 5 | 11 | 112 | 21 | 1 (V21) | 5,885 | **yes** |
| 6 | 13 | 136 | 23 | 1 (V23) | 8,493 | **yes** |
| 7 | 15 | 160 | 25 | 120 | 11,581 | — |
| 8 | 17 | 184 | 27 | 1 | 15,149 | — |
| 9 | 19 | 208 | 29 | 1 | 19,197 | — |
| 10 | 21 | 232 | 31 | 120 | 23,725 | — |

**Conjecture 4.1.** For every m ≥ 2, v_n lies in the frozen family of the T(2,3) relator of W_m, and W_m ~AC H_m(W_m) with μ(H_m) = [[−1,−13],[0,1]]. A uniform proof would need the conjugacy witness in the trefoil group in closed form; the witnesses grow regularly (1461 relator conjugates for m = 5, 2113 for m = 6).

**Consequence.** Every trivial order-12 class of trace −1 in the census (U₁₇, V21, V23) and R48 has infinite Ŝ. The mechanism (a T(2,3) family whose partner class contains twisted T(2,n) words of every n) is the one that eliminated U₁₇ in Round 26; it is now seen to act uniformly in n.

#### 4.1.1 Full checks and Lean

- **V21** (`certificates/round27_newcand_v21_escape_{coord.json,elem.json.gz}`): 5,885 coordinator moves (peak total length 1,350) and 874,842 elementary moves.
  - `experiments/round27_newcand_verify.py` reports: verifier ok; target = H(start); basis; μ(H) = [[−1,−13],[0,1]]; three negative controls rejected; chirality replay "OK … matrix [[−1, −13], [0, 1]] | failures: 0 of 1" (50 s); μ(H) ∉ G_W and the generated group is infinite. **ALL CHECKS PASSED.**
- **V23** (`certificates/round27_newcand_v23_escape_*`): 8,493 moves (peak 1,644), 1,535,381 elementary; all checks passed (replay 104 s). Log: `results/round27_newcand_v21_v23_verify.log`.
- **R48** (`certificates/round27_newcand_r48_escape_*`, θ chosen for the T(2,3) relator xyXYYYXy, partner v_5 verbatim): 949 moves, 50,307 elementary, μ(H) = [[1,0],[13,−1]]; all checks passed (`results/round27_newcand_r48_verify.log`).
- **Lean.**
  - `lean/ACResearch/Round27/NewcandR48.lean` (676 LeanCert moves for path A, 14 s) proves `escape` and **`stabR48_matrices_infinite`**: σ₁ = H·(h₁h₂h₁) has matrix (1,0,10,1).
  - `lean/ACResearch/Round27/NewcandV21.lean` (generated by `experiments/round27_newcand_wesc_leangen.py V21`) proves `escape` (μ(H) = (−1,−13,0,1) ∉ GV21) and **`stabV21_matrices_infinite`**: g0 = h₁h₂h₁ has matrix (−1,−3,0,1), σ₁ = H·g0 has (1,−10,0,1), and matOf(σ₁^k) = (1,−10k,0,1). Path A has 4,386 LeanCert moves checked by `decide` in 44 chunks. The file is 1,274 lines and compiles in 353 s (peak memory about 2.6 GB); `#print axioms` gives [propext, Classical.choice, Quot.sound] for both theorems (`results/round27_newcand_lean_compile.log`).
  - V23 was not compiled (path A has about 6,300 moves; the generator supports it: `round27_newcand_wesc_leangen.py V23`).

### 4.2 E436 = (xyXyxY, x⁹y⁸): escape (computed, verified)

- Certified group {±I, ±[[0,−1],[−1,0]]} (T(2,3) + T(8,9)).
- The skeleton (L_t = 100) finds two T(2,17) families in the T(2,3) family.
- Certificate from the partner xyXyXyXyXyXyXyXyXyxYxYxYxYxYxYxYxY: 1,203 moves (peak 302), 41,507 elementary, μ(H) = [[−1,−3],[0,1]].
- All checks passed; the product with the certified reflection has trace 3, so Ŝ(E436) is infinite.

### 4.3 AC-trivial classes (computed; certificates verified)

The skeleton finds primitive partners for E23 = (xxYXY, xxxyxYXXYXXYxy), E115 = (xxxYYYYY, xyyyxYYYYYY), E222 = (xxYYYYY, xxYxyXXyXyXXyxY) and E228 = (xxxYYYY, xxxyxYXXYXXYxy). Best-first trivialisations (`round26_routes_greedy.py`) are accepted by the coordinator verifier:

| class | moves | peak | file |
|---|---|---|---|
| E23 | 65 | 24 | `certificates/round27_newcand_e23_trivial.json` |
| E115 | 29 | 19 | `certificates/round27_newcand_e115_trivial.json` |
| E222 | 153 | 33 | `certificates/round27_newcand_e222_trivial.json` |
| E228 | 71 | 28 | `certificates/round27_newcand_e228_trivial.json` |

### 4.4 Eliminated without an extracted certificate (computed)

- E59 = (xxxYXXY, xYxYxYYYYY), E120 = (xxxYYYY, xyxyxyxYXYXYXY), E279 = (xYYxYYYYYYY, xxxxYXYXYXY) and E334 = (xxyXXyXXy, xxxxxYYYYYYYY): the closed search finds Ŝ infinite. Certificates could be extracted with `round24_chirality_orbitpath.py`.
- E126, E296, E361 and E378 reached the orbit budget at cap L+8, with nothing outside H. They are undecided.
- C3, U₁₈ᵇ, U₁₈ᶜ and 149 other classes were removed by the merge (§2).

## 5. Survivors

### 5.1 The four order-12 candidates (ranked)

| rank | class | U | L | Lean (order-12 subgroup) | decisive presentation g(U) (length) |
|---|---|---|---|---|---|
| 1 | **V20a** | (xxxxYXXXY, xyyyxYYYYYY) | 20 | `GV20a_le_mu_stab` | g = [[−1,0],[−1,−1]]: (XYXYXYXyxyxyxy, XYYYYXyyyyy) (25) |
| 2 | **V20c** | (xxxYXXY, xyyyyxYYYYYYY) | 20 | `GV20c_le_mu_stab` | g = [[−1,0],[−1,−1]]: (XYXYXyxyxy, XYYYYYXyyyyyy) (23) |
| 3 | **V20b** | (xxxxYXY, xyyyyyxYYYYYY) | 20 | `GV20b_le_mu_stab` | g = [[1,−1],[−1,0]]: (YxYxYxYxyx, YXXXXYxxxxxxx) (23) |
| 4 | **V22** | (xxxxYXY, xyyyyyyxYYYYYYY) | 22 | `GV22_le_mu_stab` | g = [[1,−1],[−1,0]]: (YxYxYxYxyx, YXXXXXYxxxxxxxx) (25) |

- **Decisive question for each:** *V is a counterexample to AC iff g(V) is not AC-equivalent to V* (Round 24 Theorem 3.1 and Proposition 1.7). No decisive double coset contains a signed permutation matrix (|GEG| = 36), so none of these questions compares isomorphic presentation complexes.
- The fixed Farey triangles are {(0,1),(1,−2),(1,−1)} for V20a and V20c, and {(1,−1),(1,0),(2,−1)} for V20b and V22.

**Coverage (all computed; nothing outside G anywhere):**

| check | V20a | V20c | V20b | V22 |
|---|---|---|---|---|
| skeleton L_t = 150 and 300 (V20a also 200): families / comparisons / hidden reflections | 2 / 4 / 2 at each L_t (186 s, 975 MB at 300) | 2 / 4 / 2 (182 s at 300) | 2 / 4 / 2 (220 s at 300) | 2 / 4 / 2 (205 s at 300) |
| closed search cap L+12 (orbits ≤ cap / stored) | cap 32: 1,046 / 1,959 | cap 32: 13,481 / 32,930 | cap 32: 69,675 / 177,371 | cap 34: 99,587 / 263,281 |
| junction census of that component | 1,043 (other, torus), 2 (other, other), 1 junction (the source); 2 families, none outside the skeleton | 13,477 / 3 / 1; same | 69,665 / 9 / 1; same | 99,586 / 0 / 1; same |
| deeper closed search | cap 42 / store 43 (252 s): all 226,428 orbits of canonical length ≤ 39 expanded; orbit budget (4·10⁶ stored) reached at length 40; 4,354,104 coincidences and 612 stabiliser elements, none outside G₁₂ | not run (time) | not run (time) | not run (time) |
| greedy trivialisation (Round 26 best-first) | cap L+6 exhausted; cap L+18 exhausted (21,529 states) | cap L+6 exhausted; no path in 60,000 expansions at L+18 | same as V20c | same as V20c |
| public lists, Aut-level | absent | absent | absent | absent |

- Public lists searched: 1190MS (1,190 presentations), AC-19 (140,535), AC-19-extended (156,762), AC-1M (1,136,154) and the SAIR pool (10,115).
  - The canonical key is taken over the full Aut(F₂)-orbit, with cyclic words, inversion and relator order (`experiments/round27_newcand_publookup.py`).
  - None of C4, U₁₈ᵃ, R325, R107, R137, R48 or U₁₇ occurs either.
  - Controls: an Aut-image of AC-19 line 1 is found 4/6/31 times in AC-19, AC-19-ext and AC-1M, and AK(3) is found 5 times in SAIR.
- Greedy control: U₁₈ᵇ's 28-move trivialisation is re-found in 9 expansions.
- Lean: `lean/ACResearch/Round27/NewcandSurvey.lean` (generated by `experiments/round27_newcand_leangen.py`, Round 25 scheme) proves `GV20a_le_mu_stab` … `GV23_le_mu_stab`, in 9 s. GV20a = GV20c and GV20b = GV22 as sets. (GV21 and GV23 remain valid order-12 subgroups of Ŝ, which §4.1 shows is infinite.)

**Ranking.** Smaller components mean more rigid classes and cheaper exhaustive searches. Old candidates for comparison: C4 has 7·10⁵ orbits at cap 33, U₁₈ᵃ 3.8·10⁵ at cap 34. V20a's component through canonical length 32 has 1,046 orbits, all but two carrying one of its two own torus families. It is the most rigid class seen in Rounds 24–27.

The older D₆ classes were rerun at L_t = 200 for comparison. U₁₈ᵃ, R107 and R137 each show exactly their two own families, 4 comparisons and 2 hidden reflections, none outside their order-12 groups (47–56 s each). So do the next F(4,1,c+1,c) members, F(4,1,9,8) and F(4,1,10,9) (§6). Of the D₆ classes, only C4 has a large skeleton (32 families at L_t = 100, Round 26).

### 5.2 The 37 order-4 survivors (types T(2,n) + T(p,q))

- Each has a Lean-proved subgroup {±I, ±ρ} (`lean/ACResearch/Round27/NewcandOrder4.lean`, generated by `experiments/round27_newcand_leangen4.py`; 37 theorems `GE…_le_mu_stab`, 25 s).
- Each has a clean skeleton at L_t = 100 and a closed search to cap L+8 inside H. The skeleton was rerun at L_t = 150 for all 37 (`results/round27_newcand_order4_L150.txt`). All are still clean: no primitive partner, and no comparison or hidden reflection outside H. 33 classes have exactly their two own families. The others have more: E65 has 39 families, E203 20, E289 44 and E491 36. These are chains of T(m,·) families (m = 3, 4 for E65; 7 for E203; 5 for E289; 11 for E491) and T(2,·) families, resembling C4's T(5,·)/T(2,·) chain (Round 26 Lemma 3.4); their junction shapes were not classified here. All are inside H. In particular, the eleven classes with a T(2,3) relator (E64, E65, E68, E72, E87, E89, E130, E136, E170, E241, E374) show no analogue of the W-family partner v_n up to length 150.
- By Proposition 1.7 each has one decisive question, the class is a counterexample iff g(U) ≁AC U. By Proposition 1.8, a finite Ŝ would be H or one of three explicit overgroups.

| class | presentation (canonical length) | types | skeleton fam. (L_t=100) | closed cap / orbits | decisive g | g(U) (length) |
|---|---|---|---|---|---|---|
| E63 | (xxxYXXY, xyxYYYxYYY) (17) | T(2,5)+T(3,4) | 2 | 25 / 1,342 | [[-1,-1],[-1,0]] | (YXYXYxyxyx, YXXYxxYxx) (19) |
| E64 | (xxYXY, xyyxYYYxYYYxYYY) (17) | T(2,3)+T(4,5) | 2 | 25 / 11,004 | [[-2,-1],[1,0]] | (yXXyxYx, yXXXXyxyxyx) (18) |
| E65 | (xxYXY, xyxYYYxYYYxYYYxYYY) (17) | T(2,3)+T(4,5) | 21 | 25 / 3,010 | [[-2,-1],[1,0]] | (yXXyxYx, yXXXyxyxyxyx) (19) |
| E68 | (xyXyxY, xxxyxYXXYXXYXXYxy) (17) | T(2,3)+T(3,5) | 2 | 25 / 644 | [[-1,1],[0,-1]] | (XYxxYXy, XXYXyxyxyxyXY) (20) |
| E72 | (xxYXY, xyXyyyXyxYYYxYYxYYY) (17) | T(2,3)+T(3,4) | 2 | 25 / 2,541 | [[-2,-1],[1,0]] | (yXXyxYx, yXYXYXyxyyx) (18) |
| E73 | (xxYYYYY, xyxyxYXYYXY) (17) | T(2,5)+T(3,4) | 2 | 25 / 7,975 | [[-2,-1],[1,1]] | (XyXYxYxYxY, XyXyXXyXyXYxxYxYxYxxY) (31) |
| E87 | (xxYXyXY, xxyxyxxyXYXXYXy) (18) | T(2,3)+T(3,4) | 2 | 26 / 453 | [[-1,1],[0,-1]] | (XXXyxYxy, XYYXYxyxyxY) (19) |
| E89 | (xxYXyXY, xxxyxYXXYXXYXXYxy) (18) | T(2,3)+T(3,5) | 2 | 26 / 125 | [[-1,1],[0,-1]] | (XXXyxYxy, XXYXyxyxyxyXY) (21) |
| E109 | (xxYYYYYYY, xyXyXyyXyXyxYxY) (19) | T(2,7)+T(3,5) | 2 | 27 / 259 | [[-2,-1],[5,3]] | (XyyyXYxYYYxYYYxYYYxYYYxY, XyxYxyXyyXyyXyy) (39) |
| E117 | (xxxYXXY, xYxYxYxYYYYYY) (19) | T(2,5)+T(4,5) | 2 | 27 / 981 | [[-1,-1],[-1,0]] | (YXYXYxyxyx, YYYYxxxxx) (19) |
| E122 | (xxxxYXXXY, xyxYYYxYYY) (19) | T(2,7)+T(3,4) | 2 | 27 / 508 | [[-1,-1],[-1,0]] | (YXYXYXYxyxyxyx, YXXYxxYxx) (23) |
| E129 | (xxxYXXY, xyxyxYYYYYYY) (19) | T(2,5)+T(3,8) | 2 | 27 / 581 | [[-1,0],[1,-1]] | (XyXyXyxYxy, XXXyyyyyyyy) (21) |
| E130 | (xyXyxY, xxxxYXXYXXYXXYXXY) (19) | T(2,3)+T(5,6) | 2 | 27 / 4,249 | [[-1,1],[0,-1]] | (XYxxYXy, XXXXXyxyxyxyxy) (21) |
| E136 | (xxYXyXY, xxyxYXYXYXYXYXYxy) (19) | T(2,3)+T(3,7) | 2 | 27 / 210 | [[-1,1],[0,-1]] | (XXXyxYxy, XYXyyyyyyXY) (19) |
| E141 | (xxxYXYXY, xyyxYYYYYYY) (19) | T(3,4)+T(2,9) | 2 | 27 / 248 | [[-2,-1],[1,1]] | (XyXXyXYxxYxYxxY, XyXyXyXYxYxYxYxYxY) (33) |
| E170 | (xxYXY, xyyyxYYYYxYYYYxYYYY) (20) | T(2,3)+T(4,7) | 2 | 28 / 8,195 | [[-2,-1],[1,0]] | (yXXyxYx, yXXXXXyxxyxxyxx) (22) |
| E203 | (xxxxxxYXY, xyyxyyxYYYYY) (21) | T(2,7)+T(3,7) | 11 | 29 / 1,761 | [[-2,-1],[1,1]] | (XyXXyXXyXXyXXyXYxxY, XyXyXyXXyXyXyXYxYxYxY) (40) |
| E204 | (xYxYYYYYY, xxxxxYXXYXXY) (21) | T(2,5)+T(3,7) | 2 | 29 / 10,543 | [[-2,-1],[5,3]] | length 73 (`results/round27_newcand_decisive.txt`) |
| E209 | (xYxYxYYYYY, xxxxxYXXXXY) (21) | T(3,4)+T(2,9) | 2 | 29 / 154 | [[-1,-1],[-1,0]] | (YYYxxxx, YXYXYXYXYxyxyxyxyx) (25) |
| E219 | (xxxxYXXXY, xyxYYYYxYYYY) (21) | T(2,7)+T(3,5) | 2 | 29 / 59 | [[-1,-1],[-1,0]] | (YXYXYXYxyxyxyx, YXXYxxxYxxx) (25) |
| E220 | (xxxxYXXXY, xyxyxYYYYYYY) (21) | T(2,7)+T(3,8) | 2 | 29 / 60 | [[-1,0],[1,-1]] | (XyXyXyXyxYxYxy, XXXyyyyyyyy) (25) |
| E238 | (xxxYXXYXXY, xyyyyyyyyxY) (21) | T(3,5)+T(2,9) | 2 | 29 / 61 | [[-3,1],[-5,2]] | length 66 |
| E241 | (xxxYXyXY, xxxxxxYYYYYYY) (21) | T(2,3)+T(6,7) | 2 | 29 / 1,136 | [[-1,-1],[0,-1]] | (XXyxYxy, XXXXXyxyxyxyxyxyxy) (25) |
| E252 | (xxxYXYXY, xyyyxYYYYYYYY) (21) | T(3,4)+T(2,11) | 2 | 29 / 244 | [[-2,-1],[1,1]] | (XyXXyXYxxYxYxxY, XyXyXyXyXYxYxYxYxYxYxY) (37) |
| E253 | (xxxYXYXY, xyyxYYYYYYYYY) (21) | T(3,4)+T(2,11) | 2 | 29 / 255 | [[-3,-1],[5,2]] | length 62 |
| E273 | (xxxYXXY, xYxYxYxYxYYYYYYY) (21) | T(2,5)+T(5,6) | 2 | 29 / 1,121 | [[-1,-1],[-1,0]] | (YXYXYxyxyx, YYYYYxxxxxx) (21) |
| E289 | (xxxxxYXXY, xxxxxxxxYYYYY) (22) | T(2,7)+T(5,8) | 26 | 30 / 20,286 | [[0,-1],[-1,-1]] | (YYYYxyyyx, YYYYYYYxyxyxyxyx) (25) |
| E301 | (xxxxYXXXY, xYxYxYxYYYYYY) (22) | T(2,7)+T(4,5) | 2 | 30 / 272 | [[-1,-1],[-1,0]] | (YXYXYXYxyxyxyx, YYYYxxxxx) (23) |
| E352 | (xYxYYYYYY, xxxxxyXXXyXXXy) (23) | T(2,5)+T(3,8) | 2 | 31 / 74,641 | [[-2,-1],[5,3]] | length 79 |
| E363 | (xYxYxYYYYY, xxxxxxYXXXXXY) (23) | T(3,4)+T(2,11) | 2 | 31 / 186 | [[-1,-1],[-1,0]] | (YYYxxxx, YXYXYXYXYXYxyxyxyxyxyx) (29) |
| E373 | (xxxxYXXXY, xyxyxYYYYYYYYY) (23) | T(2,7)+T(3,10) | 2 | 31 / 59 | [[-1,0],[1,-1]] | (XyXyXyXyxYxYxy, XXXyyyyyyyyyy) (27) |
| E374 | (xxxxYXyXY, xxxxxxxxxYYYYY) (23) | T(2,3)+T(5,9) | 2 | 31 / 4,843 | [[-1,-1],[0,-1]] | (XXXyxYxy, XXXXXXXXyxyxyxyxy) (25) |
| E414 | (xxxYXYXY, xyyyxYYYYYYYYYY) (23) | T(3,4)+T(2,13) | 2 | 31 / 317 | [[-3,-1],[5,2]] | length 68 |
| E419 | (xxxYxxxYXY, xyyyyyxYYYYYY) (23) | T(3,4)+T(2,11) | 2 | 31 / 89 | [[-1,1],[1,0]] | (yXyXyXXyXyXyXYX, yxxxxyXXXXXXX) (28) |
| E438 | (xyXyXyxYxY, xxxxxxxyyyyyy) (23) | T(2,5)+T(6,7) | 2 | 31 / 1,319 | [[-1,-1],[0,-1]] | (XYYYXyy, XXXXXXXYXYXYXYXYXYX) (26) |
| E460 | (xxxxxYXXXXY, xYxYxYxYYYYYY) (24) | T(2,9)+T(4,5) | 2 | 32 / 84 | [[-1,-1],[-1,0]] | (YXYXYXYXYxyxyxyxyx, YYYYxxxxx) (27) |
| E491 | (xxxYXXY, xxxxxxYYYYYYYYYYY) (24) | T(2,5)+T(6,11) | 20 | 32 / 18,052 | [[-1,-1],[-1,0]] | (YXYXYxyxyx, YXYXYXYXYXYxxxxxxxxxx) (31) |

The listed presentations are the enumeration's representatives; some are not Whitehead-minimal (E64's has length 20, its canonical length 17).

The four order-2 survivors E267, E295, E379 and E416 have two T(p,q≥3) relators. Their certified group is only {±I}, so they need two questions. They are listed for completeness.

## 6. Families beyond length 24 (computed; conjectured)

GAP triviality of F(a,b,c,d) with (a−b, c−d) ∈ {(1,3), (3,1)} and length ≤ 30 (≤ 400,000 cosets; `results/round27_newcand_ffamily_gap.txt`): of 156 choices, 82 are trivial, 20 non-trivial and 54 undecided.
- **F(4,1,c+1,c)** (C4 = c=2 up to ε_y, R107 = c=3, V20b = c=5, V22 = c=6): trivial for c = 2, 3, 5, 6, 8, 9; order 120 for c = 1, 4, 7, 10. *Conjecture: trivial iff c ≢ 1 (mod 3)* (the same period as W_m, §4.1).
- **F(2,1,c+3,c)** (C3 = c=2): trivial for c = 2–5 and 7–10; index 120 for c = 1, 6.
- **F(3,2,c+3,c)** (R137 = c=2, U₁₈ᵃ = c=3, V20c = c=4): trivial for c = 1–4; index 15600 (c=5) and 205320 (c=6).
- **F(4,3,c+3,c)** (V20a = c=3): trivial for c = 1, 3; index 2184 for c = 2; undecided for c ≥ 4.

The next trivial members of the C4-subfamily, F(4,1,9,8) = (xxxxyXy, y⁹xY⁸x) (length 26) and F(4,1,10,9) (length 28), were run through the skeleton at L_t = 200 and closed searches at cap L+6 (store L+7), with reference D₆ = ⟨[[1,−3],[0,−1]], [[−1,0],[−1,1]], −I⟩ (Proposition 1.9).
- **Skeleton L_t = 200:** both show exactly their two own families (T(2,5) + T(2,17), resp. T(2,5) + T(2,19)), 4 comparisons and 2 hidden reflections, none outside D₆ (53 s and 59 s).
- **Closed search:** both components close completely below the cap, with 220, resp. 245, orbits of canonical length ≤ 32, resp. ≤ 34, 0 pending, and 460, resp. 507, coincidences, none outside D₆ (0.1 s each).
- **Lean:** `lean/ACResearch/Round27/NewcandFamily.lean` (generated by `experiments/round27_newcand_leangen.py`, 3 s) proves `GF4198_le_mu_stab` and `GF41109_le_mu_stab`, order-12 subgroups of Ŝ.
- They pass the same filters as the four survivors (computed, bounded), so they are D₆-candidates of lengths 26 and 28 with the same kind of decisive question. They were not run through greedy searches or public-list lookups. The C4-subfamily therefore supplies candidates of growing length that all look alike under the filter, which supports Lead 3.

## 7. What is and is not shown

- **Proved/Lean:**
  - Ŝ is infinite for R48 and V21 (Lean).
  - Ŝ is infinite for V23 and E436 (verified certificates with replay), and for W₄ and W₇–W₁₀ (coordinator-verified certificates).
  - E23, E115, E222 and E228 are AC-trivial.
  - Order-12 subgroups of Ŝ exist for the four survivors, and order-4 subgroups for the 37 order-4 survivors (Lean).
  - Lemmas 1.1–1.5 and Propositions 1.7–1.9.
- **Computed, bounded:** every survivor statement in §5. No survivor is known to have finite Ŝ, and none is known to be AC-non-trivial.
- **Not shown:** any negative answer to a decisive question. That would need an invariant separating V from g(V), and none is known.

## 8. Reproduction

From the repository root; B = /tmp/claude-0/s/481689775154/scratchpad/newcand. Heavy runs used `nice -n 10` and `ulimit -v 3000000`.

```
g++ -O2 -march=native -std=c++17 -o $B/r25orb experiments/round25_c4_orbit.cpp
g++ -O2 -march=native -std=c++17 -o $B/r26skel experiments/round26_families_skeleton.cpp
g++ -O2 -march=native -std=c++17 -o $B/r26junc experiments/round26_families_junctions.cpp
# enumeration and filter
python3 -B experiments/round27_newcand_enum.py --engine $B/r25orb --lmax 19 --lmin 10 --ltot 24 --finite-only --out $B/enum24.jsonl
python3 -B experiments/round27_newcand_filter.py --enum $B/enum24.jsonl --skel $B/r26skel --orb $B/r25orb \
   --workdir $B/f24 --out $B/filter24_all.jsonl --Lt 100 --capextra 8 --mingroup 2 --timelimit 200
# W-family: uniform partner, certificates, verification (about 5 min); V21/V23 full checks
python3 -B experiments/round27_newcand_wfamily.py 2 10 $B/wfam
python3 -B experiments/round27_newcand_cert.py --source xxxYXyXY,xyyyyyxYYYYYY --torus 0 --partner <v_11> --out $B/cert2/v21_escape
python3 -B experiments/round27_newcand_verify.py certificates/round27_newcand_v21_escape_coord.json \
   certificates/round27_newcand_v21_escape_elem.json.gz --ref "2,3,-1,-2;-1,0,1,1;-1,0,0,-1"
python3 -B experiments/round27_newcand_verify.py certificates/round27_newcand_v23_escape_coord.json \
   certificates/round27_newcand_v23_escape_elem.json.gz --ref "2,3,-1,-2;-1,0,1,1;-1,0,0,-1"
printf "xxxyXXy,xyXYYYXy\nxxxYXyXY,xyyxYYY\n" | $B/r25orb --canon-stdin      # R48 = W_2
# R48 (Round 26 construction) and E436
python3 -B experiments/round26_families_cert.py --source xxxyXXy,xyXYYYXy --torus 1 \
   --partner xyxyxyXYYXYXYYXYXYXYYXYXYYXyxyxyxyyxyxyy --out $B/cert/r48_escape
python3 -B experiments/round27_newcand_verify.py certificates/round27_newcand_r48_escape_coord.json \
   certificates/round27_newcand_r48_escape_elem.json --ref "1,-1,0,-1;-1,0,-3,1;-1,0,0,-1"
python3 -B experiments/round26_families_cert.py --source xyXyxY,xxxxxxxxxyyyyyyyy --torus 0 \
   --partner xyXyXyXyXyXyXyXyXyxYxYxYxYxYxYxYxY --out $B/cert/r436_escape
python3 -B experiments/round27_newcand_verify.py certificates/round27_newcand_r436_escape_coord.json \
   certificates/round27_newcand_r436_escape_elem.json --ref "-1,0,0,-1;0,-1,-1,0"
# trivial classes
python3 -B experiments/round26_routes_greedy.py xxYXY xxxyxYXXYXXYxy 29 200000 certificates/round27_newcand_e23_trivial.json   # etc.
for f in certificates/round27_newcand_e*_trivial.json; do python3 -B experiments/round24_coordinator_acverify.py $f; done
# Lean (from lean/, export PATH=$HOME/.elan/bin:$PATH)
python3 -B experiments/round27_newcand_r48_leangen.py lean/ACResearch/Round27/NewcandR48.lean
python3 -B experiments/round27_newcand_wesc_leangen.py V21 lean/ACResearch/Round27/NewcandV21.lean
python3 -B experiments/round27_newcand_leangen.py V20a=xxxxYXXXY,xyyyxYYYYYY ... > lean/ACResearch/Round27/NewcandSurvey.lean
python3 -B experiments/round27_newcand_leangen4.py E63=xxxYXXY,xyxYYYxYYY:iota ... > lean/ACResearch/Round27/NewcandOrder4.lean
nice -n 10 lake env lean ACResearch/Round27/NewcandR48.lean ; ... NewcandV21.lean ; ... NewcandSurvey.lean ; ... NewcandOrder4.lean
# deep runs (per survivor): skeleton, closed search with checkpoint, census
$B/r26skel --source xxxxYXXXY,xyyyxYYYYYY --Lt 300 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --nocache --maxfam 400
$B/r25orb --source xxxxYXXXY,xyyyxYYYYYY --cap 32 --store 33 --prodcap 44 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" \
   --maxorbits 8000000 --timelimit 1500 --stop-infinite --save V20a_c32.ckpt
$B/r26junc --ckpt V20a_c32.ckpt --lmax 32 --ref "1,1,0,-1;-1,0,3,1;-1,0,0,-1" --skel V20a_L150.out
# decisive presentations, public lists
python3 -B experiments/round24_chirality_decisive.py --group V20a xxxxYXXXY,xyyyxYYYYYY "1,1,0,-1;-1,0,3,1;-1,0,0,-1"
python3 -I -B experiments/round27_newcand_publookup.py $B/r25orb <ACSolverX data dir> <SAIR ac.jsonl> results/round27_newcand_publookup.json V20a=xxxxYXXXY,xyyyxYYYYYY ...
```

## 9. Open problems

1. Decide any order-12 decisive question, e.g. **(XYXYXYXyxyxyxy, XYYYYXyyyyy) ~AC (xxxxYXXXY, xyyyxYYYYYY)?** "No" disproves AC.
2. Prove Conjecture 4.1, which eliminates the whole W-family, by a closed-form conjugacy witness in the trefoil group.
3. Prove that F(4,1,c+1,c) and W_m are trivial iff the parameter is ≢ 1 (mod 3), and identify the order-120 quotient (presumably SL(2,5)).
4. Is there an analogue of v_n for the T(2,5), T(2,7), … families of the F-family? None appears to partner length 300 for the four survivors, but U₁₇ shows the lengths can grow linearly in n.
5. Which D₆ classes are AC-equivalent up to Aut? Are there Pietrowski-type relators with hidden symmetries in balanced trivial-group presentations?

## Leads for Round 28

1. **V20a, the most rigid D₆ class so far.**
   - Its component through canonical length 32 has 1,046 orbits, its skeleton to partner length 300 has only its two own families, and the census finds no bridge family.
   - Push the closed search to the engine's key limit and the skeleton beyond L_t = 300.
   - Try to describe the component completely, e.g. via Bass–Serre normal forms for the two families' partner classes. This is the best place to attempt a proof that Ŝ(V20a) = G₁₂.
2. **Twisted partners as a uniform phenomenon.** The W-family escape is one formula v_n for all n with a constant matrix [[−1,−13],[0,1]].
   - Search the frozen families of the F-family relators (T(2,5) for C4, V20b, V22; T(2,7) and T(2,9) for V20a) for analogous periodic twisted words. A targeted search (only T(2,·) types, parametrised patterns) can go far beyond L_t = 300.
   - Prove Conjecture 4.1 to remove the W-family from the candidate list for good.
3. **The C4-subfamily F(4,1,c+1,c) and the order-4 survivors.**
   - If the triviality conjecture holds and the members keep passing the filter, there are infinitely many D₆-candidates with explicit decisive questions, and an invariant could be sought uniformly in c.
   - For the 37 order-4 survivors: the shortest decisive questions are E64 and E72 (decisive length 18), and the smallest components are E219, E220, E373, E460 and E238 (59–84 orbits at cap L+8). Deeper searches would show whether one gains a D₄/D₆ symmetry or escapes.

## Files (all new)

- `research/round-27-newcand.md` (this report).
- **Experiments:**
  - `experiments/round27_newcand_enum.py`, `experiments/round27_newcand_filter.py` (enumeration, merge, filter);
  - `experiments/round27_newcand_cert.py` (streaming copy of the Round 26 certificate generator);
  - `experiments/round27_newcand_wfamily.py` (uniform W-family escape check);
  - `experiments/round27_newcand_verify.py` (certificate re-verification);
  - `experiments/round27_newcand_r48_leangen.py`, `experiments/round27_newcand_wesc_leangen.py`, `experiments/round27_newcand_leangen.py`, `experiments/round27_newcand_leangen4.py` (Lean generators);
  - `experiments/round27_newcand_decisive.py`, `experiments/round27_newcand_publookup.py`.
- **Results:**
  - `results/round27_newcand_enum24.jsonl`, `results/round27_newcand_filter24.jsonl`, `results/round27_newcand_decisive.txt`, `results/round27_newcand_publookup.json`;
  - `results/round27_newcand_wfamily.txt`, `results/round27_newcand_r48_verify.log`, `results/round27_newcand_v21_v23_verify.log`;
  - `results/round27_newcand_deep_skeletons.txt`, `results/round27_newcand_deep_closed.txt`, `results/round27_newcand_order4_L150.txt`, `results/round27_newcand_ffamily_gap.txt`, `results/round27_newcand_lean_compile.log`.
- **Certificates:**
  - `certificates/round27_newcand_{r48,v21,v23,r436}_escape_*`;
  - `certificates/round27_newcand_e{23,115,222,228}_trivial.json`.
- **Lean:** `lean/ACResearch/Round27/NewcandR48.lean`, `NewcandV21.lean`, `NewcandSurvey.lean`, `NewcandOrder4.lean`, `NewcandFamily.lean` (compile log: `results/round27_newcand_lean_compile.log`).

## References

- Internal: research/round-24-chirality.md (Lemma 1.4, Theorem 3.1, Corollary 3.4); research/round-25-c4.md (survey, Prop. 3.1); research/round-26-families.md (skeleton, census, U₁₇ escape, Prop. 6.7); research/round-26-routes.md (public lists, greedy search).
- J. H. C. Whitehead, On equivalent sets of elements in a free group, Ann. of Math. 37 (1936). R. C. Lyndon, P. E. Schupp, *Combinatorial Group Theory*, Springer 1977 (I.4 peak reduction; II.5.10).
- A. Karrass, W. Magnus, D. Solitar, Elements of finite order in groups with a single defining relation, Comm. Pure Appl. Math. 13 (1960).
- K. Murasugi, The center of a group with a single defining relation, Math. Ann. 155 (1964).
- A. Pietrowski, The isomorphism problem for one-relator groups with non-trivial centre, Math. Z. 136 (1974) 95–106, https://doi.org/10.1007/BF01214345.
- N. D. Gilbert, J. Howie, V. Metaftsis, E. Raptis, Tree actions of automorphism groups, J. Group Theory 3 (2000); quoted from the survey arXiv:2501.18306, §1.7 (https://arxiv.org/abs/2501.18306).
- J.-P. Serre, *Trees*, Springer 1980. M. Newman, *Integral Matrices*, Academic Press 1972.
- Public lists: ACSolverX data (https://github.com/Math-AI-Caltech/ACSolverX) and the SAIR Andrews–Curtis pool (https://github.com/SAIRcompetition/Andrews-Curtis), as downloaded by Round 26 routes.
