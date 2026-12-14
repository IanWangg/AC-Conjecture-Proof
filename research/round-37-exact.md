# Round 37 — track `exact`: infinite stabilisers decided automatically, exactness of non-torus slices, larger bounds

**No disproof is claimed.** Nothing in this report gives an element of Ŝ(U) outside D. All new statements are bounded
(closures at fixed wl, bwl, L) or concern single frozen classes.

Labels: **proved** (argument written here), **computed** (reproduction command + independent second check),
**external** (literature, hypotheses not re-checked), **heuristic**, **open**. No Lean file was written this round.

## 0. Results

| # | Result | Label |
|---|--------|-------|
| 1 | **Infinite stabilisers are now decided by a program.** `round37_exact_open.cpp --infstab FILE` writes every frozen class whose stabiliser closure exceeds 96 elements (the classes Round 36 skipped) with its McCool generators, components and frames; `round37_exact_infstab.py` decides the family test for such a class (normalisation, HNN splitting, free-by-cyclic model, Collins reduction for y-length-1 components, a homology obstruction that also works when Δ has cyclotomic factors, uniqueness of the twist per component pair, finite-quotient fallback) and lists exactly what stays undecided (§1.2). | proved (method, §1.2), computed (implementation) |
| 2 | **F₃ at bwl 21 is fully decided.** Rerunning Round 36's F₃ bwl 21 closure with the new program reproduces its counts exactly (137,952 nodes, 77,686 classes, 926 FAMOPEN, 4 infinite-stabiliser classes; 715 s). All 4 infinite-stabiliser classes are decided: 10 components, 18 twist solutions in total, every g in D, no undecided triple (§1.3). The 926 FAMOPEN cases are all separated: 926 FTHREE lines, coordinator checker `ALL OK`. | computed, with the decisions proved from computed inputs; second checks (§1.4): α_*-matrix route, explicit frozen paths, W₀ = Round 36 hand result |
| 3 | The low-index quotients (degree ≤ 7) do **not** separate the multiples of their periods (§1.5), so the infinite argument is needed. | computed |
| 4 | **Census of the F₃ bwl 21 classes** (77,686): torus 0, C′(1/6) 8,029 (10.3 %), C′(1/4) 76.8 %, C′(1/4)–T(4) 0, Brown free-by-cyclic 84.2 %, infinite stabiliser 4 (§2.1). | computed |
| 5 | **A BFS cap of L does not give all partners of length ≤ L, even for C′(1/6) classes**, and neither does L + 2·(longest piece) (§2.2). In three families the number of partners of length ≤ 26 grows from 215 to 470, 211 to 466 and 554 to 1,226 when the cap goes from 26 to 32–33 (stable to cap 35). So the one-layer bound I tried to use is wrong as I stated it. Over all 8,102 C′(1/6) components of the F₃ bwl 21 closure, exactly these 3 change between cap 26 and cap 26 + 2m, and their missed partners do no harm: all have WL > 21 and none is a torus word. **The closures are not closed under "all partners of length ≤ L"** (§2.3). In random samples of 3,650 components of F₃ bwl 21, 33 miss non-torus partners of WL ≤ 21 (about 0.9 %). Reprocessing them at cap 30 gives 45 states (class, frame double coset) whose classes the closure lacks entirely. Closed under the closure's rules they grow to 64 states, with 75 end states, all in D, and nothing outside D. | computed; the bound is refuted; exact enumeration and full coverage are open |
| 6 | **V20b at bwl 25 (exact torus re-entry) closes**: 327,856 nodes, 174,671 classes, maximum depth 20, node cap not reached, no BFS budget hit, no reflection or coincidence outside D, no infinite-stabiliser class. The 901 FAMOPEN cases are all separated (57 FTHREE, 842 MAT, 2 PERM), coordinator checker `ALL OK`. The 3 HUBOPEN lines are the Round 36 lines, covered by Lemma H (Lean, Round 35). | computed |
| 7 | **F₃ at bwl 22 (exact torus re-entry) closes**: 498,348 nodes, 218,954 classes, maximum depth 27, node cap not reached, no BFS budget hit, no reflection or coincidence outside D (independent check `round36_torus_dcheck.py`). The 4 infinite-stabiliser classes are the bwl 21 ones, with the same components and frames, and they are decided again (§1). The 1,547 FAMOPEN lines (1,543 distinct cases) are all separated (898 FTHREE, 644 MAT, 1 PERM), coordinator checker `ALL OK`. All 63 HUBOPEN lines are covered by Lean theorems of Rounds 35–36 (60 tenth hub, 3 Lemma H). The first run printed only 49 of them; a rerun with a larger `--hubshow` printed all 63 and otherwise gave identical output (§3.2). | computed |
| 8 | **Caveat found in the closure program**: with the default `--maxnodes 200000`, states beyond the cap were dropped without a message ("nodes not processed" stayed 0). Round 37's program counts them and prints `NOT A CLOSURE` (§3.1). Every Round 36 closure had fewer than 200,000 nodes, so none is affected. | computed |

## 1. Infinite stabilisers

### 1.1 What was skipped

`round36_torus_open.cpp` (and the copy `round36_fthree` used) runs the family test only for classes whose stabiliser closure
in GL₂(ℤ) has at most 96 elements. Larger classes were counted as "Stab infinite/large" and skipped. In F₃'s bwl 21 closure
there were 4 such classes. In `experiments/round37_exact_open.cpp` the skip is replaced by an INFSTAB block (option
`--infstab FILE`): the reference group D, the class word W, its McCool stabiliser generators (sequences of the program's
generators with their matrices) and every component (W, s_i) with its frame F_i.

### 1.2 The decision procedure (`experiments/round37_exact_infstab.py`)

Input: an INFSTAB block. Output per class: `DECIDED: no element outside D`, `ESCAPE` (an element outside D, to be turned into
a full certificate) or `UNDECIDED` with the exact failing item. The steps, all with exact arithmetic:

1. **Normalisation.** v = ab(W) is primitive. A Euclid sequence θ gives μ(θ)v = (±1, 0), so W′ = θ(W) has e_y = 0. The program
   checks that W′ is cyclically a word W″(x₀, x₁) in x₀ = x and x₁ = yxy⁻¹. Then φ_k : x ↦ x, y ↦ yx^k fixes W′ letter for letter.
   **Stab(W′) = ⋃_{δ∈Δ} δU** with U = {φ_k}, Δ = the sign automorphisms x ↦ x^{±1}, y ↦ y^{±1} that fix W′ up to rotation and
   inversion. Proof: an element of Stab(W′) fixes ±(1,0), so its matrix is [[ε₁, k], [0, ε₂]] = μ(δφ_{ε₁k}), and
   ker(Aut F₂ → GL₂ℤ) = Inn F₂ (Nielsen). As an independent check, the McCool generators of the program must lie in this group.
   `UNDECIDED` if W′ is not a word in x₀, x₁.
2. **HNN splitting** (Magnus–Moldavanskii, external). G_{W′} is the HNN extension of A = ⟨x₀, x₁ | W″⟩ with stable letter y and
   yx₀y⁻¹ = x₁. By the Freiheitssatz, ⟨x₀⟩ and ⟨x₁⟩ are infinite cyclic in A. Let ψ: A → ℤ with ψ(W″) = 0, e₀ = ψ(x₀), e₁ = ψ(x₁);
   then e₀ − e₁ = ±1. Take a basis (c, t) of F(x₀, x₁) with ψ(c) = 0, ψ(t) = 1, and write W″ = R(c, t) in c_i = t^i c t^{−i}
   (indices 0..M). If c₀ and c_M each occur once, A ≅ F_M ⋊_α ℤ, and the word problem in A is solved by exact arithmetic in
   F_M ⋊ ℤ. `UNDECIDED` otherwise (not free-by-cyclic).
3. **Homology obstruction (proved).** A/(ker ψ)′ ≅ (ℤ[t^{±1}]/(Δ)) ⋊ ℤ with Δ = ψ(∂R/∂c) (Fox derivative; this is A/A″ when
   Δ(1) = ±1, which holds for every class met).
   *Lemma.* Let B, C ∈ A with ψ(B) = ψ(C) = N ≠ 0 and z_B, z_C their module coordinates. Let P = lcm{k : Φ_k | Δ} (P = 1 if Δ
   has no cyclotomic factor). If (t^{NP} − 1)(z_B − z_C) ≢ 0 mod Δ over ℚ, then B^j ≠ C^j for every j ≠ 0.
   *Proof.* If B^j = C^j, then B commutes with C^j. In the metabelian quotient this gives (t^{Nj} − 1)(z_B − z_C) = 0 in
   ℚ[t^{±1}]/(Δ). So every irreducible factor of Δ that does not divide t^{Nj} − 1 divides z = z_B − z_C, with its full
   multiplicity. A cyclotomic factor Φ_k^{μ} of Δ can absorb at most one factor Φ_k from t^{Nj} − 1, because t^{Nj} − 1 is
   squarefree. So Φ_k^{μ−1} | z, and Δ divides (∏_{Φ_k | Δ} Φ_k)·z, which divides (t^{NP} − 1)z. This contradicts the
   hypothesis. ∎ Only a homomorphism of A onto a metabelian group that kills W″ is used.
4. **Components and Collins' lemma** (Lyndon–Schupp IV.2.5, external). Each θ(s_i) is cyclically Britton-reduced. For y-length 1,
   s ~ a y^ε, and a y ~ b y iff b = x₀^m a x₁^{−m}; a y⁻¹ ~ b y⁻¹ iff b = x₁^m a x₀^{−m}. Since φ_k fixes A pointwise and
   φ_k(y) = y x₀^k: φ_k(s) ~ s iff B^j = C^j with j = ±k, where B = a x₀^{e₁} a⁻¹, C = x₁^{e₀} (ε = −1), or B = a x₁^{e₀} a⁻¹,
   C = x₀^{e₁} (ε = +1). If e₀e₁ = 0, only k = 0 works. Otherwise the obstruction of step 3 gives
   **K(s) = {k : φ_k(s) ~ s} = {0}**. `UNDECIDED` for a component of y-length ≠ 1 (the general Collins system is not
   implemented) or when the obstruction fails.
5. **Cross pairs and uniqueness (proved).** For components i ≤ j and δ ∈ Δ, the sign σ in δφ_k(s_i) ~ s_j^σ is forced by e_y
   (a homomorphism on G_{W′}), and for each k the condition is one equation in A with m fixed by ψ. Since φ_k and δ induce
   automorphisms of G_{W′}, two solutions k ≠ k′ would give φ_{k−k′}(s_i) ~ s_i, which is impossible when K(s_i) = {0}.
   So **each (i, j, δ) has at most one k**. The program searches |k| ≤ KMAX (here 60) with a module filter and verifies each
   candidate exactly in F_M ⋊ ℤ. If no k is found, the remaining k must be excluded by finite quotients: ρ∘φ_k depends only on
   k mod ord(ρ(x)), so a residue class is excluded when the cycle types of ρ(φ_k(s_i)) and ρ(s_j^σ) differ. If the excluded
   classes do not cover ℤ, the triple is `UNDECIDED`.
6. **Elements.** Each solution gives g = F′_j μ(δφ_k) F′_i⁻¹ (F′ = F μ(θ)⁻¹). If g ∉ D, the result is `ESCAPE`.

By steps 1–6, a class reported `DECIDED` has, among all τ ∈ Stab(W) and all component pairs, exactly the listed solutions
(proved, given the computed inputs).

### 1.3 Results for F₃ at bwl 21 (`results/round37_exact_infstab.txt`)

In all four classes θ = id, Δ = {id}, the McCool generators lie in U, ⟨x₀⟩ ∩ ⟨x₁⟩ = 1 (by the obstruction), every component
has y-length 1, and K(s) = {0} for all 10 components.

| class W (WL, components) | W″ (a = x₀, b = x₁) | ψ(x₀), ψ(x₁) | A | Δ | P | twist solutions (pair: k, g) |
|---|---|---|---|---|---|---|
| xxxyXYxyxYXXyXYXyXY (19, 3) = Round 36's W₀ | aaaBabAABAB | 2, 1 | F₆ ⋊ ℤ | −t⁶+t⁵+t²−t+1 | 1 | (0,1): φ₃, g = [[1,−3],[0,−1]]; (0,2): φ₋₁, g = I; (1,2): φ₋₄, g = [[1,−3],[0,−1]] |
| xxxxyXXYXyxYxyXXYXyXY (21, 2) | aaaaBBAbaBBAB | 4, 3 | F₁₀ ⋊ ℤ | t¹⁰−t⁹+2t⁷−t⁶−t⁵+t⁴−t+1 = Φ₆·(deg 8) | 6 | (0,1): φ₂, g = I |
| xxxxxyxYXyXYXXyXYXyXY (21, 3) | aaaaabABAABAB | 2, 1 | F₉ ⋊ ℤ | −t⁹+t⁸+t²−t+1 = Φ₁₀·(t⁵−t³−1) | 10 | (0,1): φ₋₅, g = [[1,−3],[0,−1]]; (0,2): φ₅, g = I; (1,2): φ₁₀, g = [[1,−3],[0,−1]] |
| xxxxyxYxyXXYXyXYXyXXY (21, 2) | aaaabaBBABABB | 4, 3 | F₁₇ ⋊ ℤ | Φ₆·(deg 15) | 6 | (0,1): φ₋₂, g = I |

Plus the 10 trivial solutions (i, i, φ₀). Both [[1,−3],[0,−1]] and I lie in D (F₃'s reference group). **All four classes:
`DECIDED: no element outside D`.** The exact F₃ closure at bwl 22 (§3.2) meets the same four classes, with the same 10
component words and frames, and gets the same decisions, second check and 8 frozen paths (`results/round37_exact_runs.txt`).
The default-mode F₃ bwl 20 run of Round 36 skipped one class. Both runs completed without budget hits under the same other
bounds, so the bwl 20 run's states are among the bwl 21 run's. The skipped class is therefore one of the four with WL ≤ 20,
namely W₀, and its components are among those decided here.

Commands: see the header of `results/round37_exact_infstab.txt`. In short: `open37 … --infstab f3b21.infstab` (the Round 36
command plus `--infstab`), `round33_bridge4_lowindex 7` on the normalised words, `python3
experiments/round37_exact_infstab.py f3b21.infstab --lis f3b21_inf.lis --kmax 60`.

### 1.4 Independent checks

- (a) **W₀** (Round 36 torus report §4.2, decided by hand there): the program finds exactly the hand result (φ₃(s₁) ~ s₂⁻¹,
  φ₋₁(s₁) = s₃, all g ∈ D).
- (b) **Second route** (`experiments/round37_exact_infstab_check.py`): it builds the integer matrix α_* of α on H₁(F_M), checks
  charpoly(α_*) = ±Δ for all 4 classes and (α_*^{NP} − I)([v_B] − [v_C]) ≠ 0 for all 10 components with sympy, and re-checks
  W″ ↦ 1 in F_M ⋊ ℤ. Result: `ALL CHECKS PASSED`.
- (c) **Explicit frozen paths** (`open37 --fconnect`): all 8 non-trivial twist relations are realised by frozen paths of
  length 1–3 (AC certificates of membership, independent of the free-by-cyclic model).

### 1.5 Why finite quotients cannot do this

For a transitive permutation representation ρ, ρ∘φ_k depends only on k mod ord ρ(x). So quotients can exclude residue classes
of twists, but they can never prove K(s) = {0}. In the 112 transitive representations of degree ≤ 7 of the four classes, the
multiples of the periods are not separated (for class 4 no non-zero k up to 30 is separated: 7 representations). The
infinite argument (§1.2, step 3) is needed.

## 2. Exact non-torus slices

### 2.1 Census (`experiments/round37_exact_census.py`, `results/round37_exact_census.txt`)

| F₃ bwl 21 classes | number | share |
|---|---|---|
| all | 77,686 | 100 % |
| torus (Lemma E applies) | 0 | 0 % |
| C′(1/6) | 8,029 | 10.3 % |
| C′(1/4) | 59,631 | 76.8 % |
| C′(1/4)–T(4) | 0 | 0 % |
| C′(1/3) | 74,138 | 95.4 % |
| Brown (free-by-cyclic: ψ-height along W has a unique maximum and minimum) | 65,439 | 84.2 % |
| infinite stabiliser (§1) | 4 | 0.005 % |
| any of: torus, C′(1/6), C′(1/4)–T(4), Brown, infinite stabiliser | 66,823 | 86.0 % |

(computed; the WL table is in the results file.) The larger closures look the same. F₃ bwl 22 (218,954 classes): C′(1/6) 8.6 %,
Brown 85.4 %, infinite stabiliser 4, torus 2 (the re-entered x⁵y², x⁷y²). V20b bwl 25 (174,671 classes): C′(1/6) 13.2 %, Brown
84.9 %, infinite stabiliser 0, torus 2 (x⁵y², x¹¹y²). Each of these structures solves the conjugacy problem in G_W (external:
Dehn/Greendlinger for C′(1/6), Bogopolski–Martino–Maslakova–Ventura for free-by-cyclic groups). But solving conjugacy does
not by itself enumerate the partners of length ≤ L: that needs a bound on the intermediate words of a frozen path, or a list
of candidate words, and the candidate list (all cyclic words of length ≤ 26) is far too large.

### 2.2 The cap needed for C′(1/6) families: a refuted bound

I tried to prove: *if W is C′(1/6) with longest piece m, every partner of length ≤ L lies in the frozen BFS ball of cap
L + 2m.* The idea was to Dehn-reduce both words (length-decreasing frozen moves), take a one-layer annular diagram (which I
believed to be the C′(1/6) conjugacy theorem, Lyndon–Schupp V §5), and replace its regions one at a time, starting after the
maximum of the prefix sums of |b_i| − |a_i|. Every intermediate word then has length ≤ max(|s|, |s′|) + 2m.

**The data refute this bound** (computed: `open37 --famballs`, `--famball`, `--famnew`; `results/round37_exact_famball.txt`):

| W (length, longest piece) | s | partners of length ≤ 26 at caps 26 / 28 / 30 / 32 / 33–35 |
|---|---|---|
| xxxyXYYXyxxYY (13, 2) | xyxYxYxYxY | 215 / 270 / 401 / 470 / 470 |
| xxxyXXyxYYxyy (13, 2) | xyxyxyxyxY | 211 / 261 / 404 / 466 / 466 |
| xxxyXXyyxYYYXy (14, 2) | xxxxyXy | 554 / 599 (cap 27) / 783 (29) / 1,132 (31) / 1,226 (33–35) |

So the reduced annular diagrams of these families are not one layer. A likely explanation (heuristic): C′(1/6) allows
two-layer "brick wall" annuli. In such an annulus each region has four interior edges, so its boundary arc only needs to be
longer than 1/3 of the relator, and R-reduced boundary words (no arc longer than 1/2) do not exclude it. C′(1/8) does exclude
it, and the one-layer theorem I had in mind is probably the C′(1/8) one. But C′(1/8) classes hardly occur here. For WL ≥ 19 the 2|W| > 36 length-3 prefixes
of the symmetrised closure force a piece of length 3 (pigeonhole), so C′(1/8) would need |W| > 24. In F₃ bwl 21 there are
exactly 6 C′(1/8) classes, all of WL 18 (computed). **I do not claim any cap bound.** In
the three families, the counts are stable from cap L + ⌊|W|/2⌋ up to cap 35, the largest cap tested (heuristic). An exact
partner enumeration for non-torus classes stays **open**.

Scan of the whole F₃ bwl 21 closure (computed, `results/round37_exact_famball.txt`):
- All 8,102 components (W, s) of the closure with W C′(1/6): the partner sets (length ≤ 26) at cap 26 and at cap 26 + 2m agree
  in 8,099 cases and differ in exactly the 3 families of the table (all three with m = 2, cap 30). There was no BFS budget hit,
  and the cap-26 balls agree with the component sizes in the signature file (215, 211, 554).
- For these 3 families, `--famnew` at cap 34 lists the missed partners of length ≤ 26 (255, 255 and 672 words). All have
  WL > 21 = bwl and none is a torus word. So none would create a node or a T(2,·) end state, and **the closure is unchanged**
  by them.
- Random sample of 150 components of all structures, cap 30 against cap 26: see §2.3.
- The closure statement of Rounds 33–36 is phrased correctly: "every frozen run staying inside the length-L ball". It is not
  the statement "every partner of length ≤ L", and this section shows the difference is real.

### 2.3 Fraction covered exactly

**Family test.** It is exact for torus classes (Round 36, Lemma E) and for infinite-stabiliser classes (§1: 4 of 4 in F₃ bwl 21,
none in V20b bwl 25). For all other classes the family test is exact *in its use*: every FAMOPEN triple is separated by a
quotient, so deciding it needs no partner enumeration.

**Closure coverage.** This is what is not exact: a partner of length ≤ L that is reachable only through longer words is not
expanded. Random sample (seed 3737) of 150 components of the F₃ bwl 21 closure, all structures, cap 30 against cap 26
(`--famnew W,s,26,30,21,CLASSES`; computed): 149 components miss nothing. One component misses 514 partners of length ≤ 26
(W = xxxxyXXYxyy, WL 11, s = xyxyxyxyxY; ball 2,248 at cap 26, 30,253 at cap 30). 39 of these are non-torus with WL ≤ 21, so
they would be re-frozen into nodes. Their 39 classes all occur in the closure. To check the states as well, the node was
reprocessed with cap 30 and its children (class, frame double coset D F Stab) were recorded without being explored
(`--node W,s,0,1,-1,2 --L 30 --budget 100000 --budget2 1 --depth 2`, a diagnostic option). The control run at cap 26 gives
511 states, all of them in the closure's signature. Cap 30 gives 671 states, and the 160 extra ones are **also all already in
the closure**. So at this node the gap changes nothing (computed). For this family (W is not C′(1/6)) the number of partners of length ≤ 26 is 2,248 / 2,591 /
2,762 / 2,786 at caps 26 / 28 / 30 / 32. It is still growing at cap 32, beyond the cap L + ⌊|W|/2⌋ = 31 at which the three
C′(1/6) families of §2.2 stabilised. The coverage gap is therefore **real in the partner sense**. Its effect on the closure's
states is nil at the one affected node of the sample, and **open** in general.

A second sample of 1,000 components (seed 4242; `experiments/round37_exact_coverage.py`, computed) is less benign. 16
components miss partners at cap 30, and 11 miss non-torus partners of WL ≤ 21. Reprocessing these 11 nodes at cap 30 gives
**29 distinct states that the closure does not have**. Their classes (26 of WL 21, 3 of WL 19) do not occur in the closure at all.
Closing these states under the closure's own rules (`experiments/round37_exact_coverage_iterate.py`: full processing, end-state
test and family test, then children) adds 2 and then 3 more states and stops after 3 rounds. In total there are 34 new states and
22 T(2,·) end states, all with reflection in D, and no frame coincidence or family-test element outside D (computed). So **the F₃
bwl 21 closure is not closed under "all partners of length ≤ 26"**.

A third sample of 2,500 components (seed 5151, 4.5 min; `results/round37_exact_famball.txt` Part 9) confirms this: 41 components
miss partners and 21 miss non-torus partners of WL ≤ 21. They give 22 missing states (6 of them already found above), again with
classes the closure lacks (WL 17–21). The union of the missing states of both samples, 45 states, closed under the closure's rules,
gives 64 new states and 75 T(2,·) end states, all with reflection in D, and no frame coincidence or family-test element outside D
(computed). Over the three samples (3,650 components) 33 components, about 0.9 %, miss non-torus partners of WL ≤ 21. Within the
samples the missing states give nothing outside D. A full check over all 81,435 components (about 2.5 h at this speed) or a closure at L 30
is left for Round 38.
The cheap remedy is a larger L (Round 36 did L 28–30 for small classes). The exact remedy needs §2.2's open bound.

Exactly covered fraction this round: the 4 infinite-stabiliser classes (§1), out of 77,686 F₃ bwl 21 classes. The C′(1/6)
part (10.3 % of the classes) was scanned completely at cap L + 2m, but without a correct bound that scan is evidence, not
exactness.

## 3. Larger bounds

### 3.1 Node-cap caveat

The first V20b bwl 25 run stopped at exactly 200,000 nodes. That is the default `--maxnodes`: spawns beyond the cap were
dropped without a message, and "nodes not processed" stayed 0. `round37_exact_open.cpp` now counts every state dropped at
depth < `--depth` because of the cap and prints `# Round 37: states not expanded because the node cap --maxnodes N was
reached: K`, followed by `(NOT A CLOSURE)` if K > 0. All Round 37 runs use `--maxnodes 3000000` and report K = 0. The capped
run (200,000 nodes, depth ≤ 4, 664 FAMOPEN, 0 outside D, 225 s) is not a closure and is not used.

### 3.2 Runs

Script: `experiments/round37_exact_run.sh tag class bwl L` = `open37 --exacttorus --ref REF --wl WL --bwl BWL --L L --budget 20000 --depth 60 --hub
--hslack 4 --hbudget 30000 --reenter --twl 40 --sig … --famtest L+4 100000 --famtestmax 20000 --famshow 100000 --maxnodes
3000000 --infstab … --dumpclasses … SEEDS` (the Round 36 torus-report flags plus `--infstab` and `--maxnodes`); REF, WL and
seeds as in `results/round36_torus_closures.txt`. Full commands and summary lines: `results/round37_exact_runs.txt`.

| class | wl / bwl / L | status | nodes | classes | max depth | T(2,·) end states in D / outside | HUBOPEN | Stab inf. | FAMOPEN (separated) | time |
|---|---|---|---|---|---|---|---|---|---|---|
| V20b | 21 / 25 / 26 | **closed** | 327,856 | 174,671 | 20 | 210,131 / 0 | 3 (Lemma H, k = 5) | 0 | 901 (901: 57 FTHREE, 842 MAT, 2 PERM) | 503 s |
| F₃ | 16 / 22 / 26 | **closed** | 498,348 (28,842 torus re-entries) | 218,954 | 27 | 227,786 / 0 | 63 (60 tenth hub, 3 Lemma H) | 4 (§1: decided) | 1,547 lines, 1,543 cases (all: 898 FTHREE, 644 MAT, 1 PERM) | 1,745 s |
| F₃ (Round 36 run, default mode, rerun) | 16 / 21 / 26 | closed | 137,952 | 77,686 | 25 | 77,162 / 0 | 17 (14 tenth hub, 3 Lemma H) | 4 (§1: decided) | 926 (926 FTHREE) | 715 s |

F₃ bwl 22 separations: `certificates/round37_exact_f3b22_sep.txt`, checker `898 FTHREE OK / 644 MAT OK / 1 PERM OK / ALL OK`.
898 cases reuse Round 36's F₃ quotient (FTHREE), 2 reuse the quotient of an earlier coordinator line, and the 643 new cases were
searched with the V20b group list: S5 239, G5 138, P5 52, S11 44, G7 28, G11 24, G13 22, P7 22, S7 14, P13 13, S23 12, P11 11,
P37 7, P17 6, P29 5, P19 3, P23 2, S17 2 (counts of the certificate's MAT lines, the 2 copies included), and one case by a
transitive permutation representation of degree 8.
The run used `--hubshow 50`, which printed only 49 of the 63 HUBOPEN lines (the limit counts the HUBSEP line too). A rerun with
`--hubshow 100000` and the same flags otherwise (closure time 2,013 s, 2,078 s wall clock, on the loaded machine) printed all 63. Its summary lines (timings removed)
and its 1,547 FAMOPEN lines are identical to the first run's, and its first 49 HUBOPEN lines are the first run's 49 (computed: the
program is deterministic). `round36_fthree_hubcheck.py` classifies the 63 lines as 60 tenth hub and 3 Lemma H, none uncovered.
The signature file, class dump and INFSTAB file of the two runs have identical md5 sums. The 63 lines and the comparison are in
`results/round37_exact_runs.txt`. Build check: all closure runs used a build of `round37_exact_open.cpp` made before the
diagnostic options were added. A fresh build of the final source gives identical output, signature file and class dump on the
V20b bwl 22, L 26 closure (computed, `results/round37_exact_runs.txt`).

V20b bwl 25 separations: `certificates/round37_exact_v20b25_sep.txt`, checked with `python3
experiments/round36_coord_sepcheck.py certificates/round37_exact_v20b25_sep.txt` → `57 FTHREE OK / 842 MAT OK / 2 PERM OK /
ALL OK`. The matrix groups used (first success, order PSL, SL, GL(2,5), (2,7), (2,11), (2,13), then PSL, SL(2,p),
17 ≤ p ≤ 43): G5 421, P11 127, S5 69, P5 29, G7 17, P7 10, G11 7, G13 3, P13 3, P17 3, P23 3, S11 3, S7 2, P29 1, P43 1
(S = SL(2,p) with W(a,b) = I; P = PSL(2,p), i.e. W(a,b) = ±I and conjugacy up to sign; G = GL(2,p) with W(a,b) = I), plus 143 cases separated by the
quotient of an earlier coordinator line with the same keys. The 2 cases with no matrix quotient are separated by transitive
permutation representations of degree 8.

HUBOPEN lines are classified by `experiments/round36_fthree_hubcheck.py` (computed). Every classified line is covered by a Lean
theorem of an earlier round: the tenth hub x⁶y²xy² by `ACResearch.Round36.FThreeHub.hub10_sep_general`, and the hubs x^{k+1}yx^{−k}y^{−4} by
Lemma H, `ACResearch.Round35.FamilyHub.hub_sep`. V20b bwl 25: 3 lines, all Lemma H (k = 5). F₃ bwl 21: 17 lines, 14 tenth hub
and 3 Lemma H. F₃ bwl 22: 63 lines, 60 tenth hub and 3 Lemma H.

Not attempted for lack of time: V20b at bwl 26 (V20b grew ×3.3 in nodes from bwl 24 to 25, so about 1.1 M nodes and 30 min were
expected) and E562 at bwl 32.

## 4. Files

- `experiments/round37_exact_open.cpp`: closure program (Round 36 torus program plus `--infstab`, the node-cap counter, and the
  diagnostics `--famball`, `--famballs`, `--famnew`, `--budget2`).
- `experiments/round37_exact_infstab.py`: decision procedure (§1.2). `experiments/round37_exact_infstab_check.py`: second check.
  `experiments/round37_exact_fpaths.py`: explicit frozen paths for the twist relations found (§1.4 (c)).
- `experiments/round37_exact_census.py`: structural census. `experiments/round37_exact_famball_sample.py`: random-sample cap test.
  `experiments/round37_exact_coverage.py`, `round37_exact_coverage_new.py`, `round37_exact_coverage_iterate.py`: coverage test
  (§2.3), extraction of the missing states, and their closure under the closure's rules.
- `experiments/round37_exact_sep.py`: FAMOPEN cases → coordinator certificates (cases, reuse, mat, perm, assemble).
- `experiments/round37_exact_run.sh` (one closure run), `experiments/round37_exact_sep_pipeline.sh`,
  `experiments/round37_exact_infstab_pipeline.sh`: the run script and the two pipelines.
- `results/round37_exact_infstab.txt` (§1), `results/round37_exact_census.txt` (§2.1), `results/round37_exact_famball.txt` (§2.2),
  `results/round37_exact_runs.txt` (§3).
- `certificates/round37_exact_f3b21_sep.txt` (926 FTHREE), `certificates/round37_exact_v20b25_sep.txt` (901 lines),
  `certificates/round37_exact_f3b22_sep.txt` (1,543 lines). All pass `experiments/round36_coord_sepcheck.py`.

## 5. Leads for Round 38

1. **Closure coverage and exact partner enumeration.** The bounded closures miss states reachable through partners of length ≤ L
   (§2.3, about 1 % of components). First run F₃ bwl 21 at L 30, or the §2.3 coverage test plus iteration on all 81,435
   components (about 2.5 h), and see whether any new state ends outside D. Then, exactly: the
   C′(1/6) bound L + 2m is wrong as stated (§2.2). Find the correct annular structure theorem (two-layer annuli; the data fit
   L + ⌊|W|/2⌋ for the three C′(1/6) families but not the WL-11 family of §2.3), or use free-by-cyclic conjugacy (85 % of
   classes) with a proved bound on conjugators, and rerun the closures with per-class exact caps.
2. **Generalise §1 to components of y-length > 1** (Collins systems) and to non-free-by-cyclic A (e.g. via the Alexander
   obstruction alone, plus an exact word problem in the one-relator group A). Both are `UNDECIDED` branches today, though none
   occurred so far.
3. **Push the bounds with the now fully automatic pipeline** (closure → INFSTAB decision → FAMOPEN separation → checker →
   HUBOPEN classification): V20b bwl 26 and F₃ bwl 23 need about 30 min and well over an hour; always use a large `--hubshow`.
