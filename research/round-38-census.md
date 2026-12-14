# Round 38 — track `census`: C1, an explicit n-shift for E(n), Theorem E

No disproof is claimed. C1 remains undecided (the randomized screens of this round found no homomorphism of C1
to any group tested; they are not exclusion proofs), and Theorem E remains open.

## 0. Summary of claims

| # | Claim | Label |
|---|-------|-------|
| 1 | Matrix screens of C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴) with a new compiled screener (`experiments/round38_census_mscan.c`): **no hit** in PSL(4,11), PSL(6,3), PSL(4,23), PSp(4,43), G₂(11), HN, O'N, Ly, J4. Miss exponents λ (expected number of hits per solution orbit) in §1.4: λ ≥ 44 for PSL(4,11), PSL(6,3); λ ≈ 7–8 for PSL(4,23); λ ≥ 5.7 for PSp(4,43); λ ≈ 18 for G₂(11); λ ≥ 10 for HN and O'N; λ ≈ 6 for Ly; λ < 1 for J4. | computed (randomized; exactly uniform samples for PSL(n,p), heuristic uniformity for the walk modes); controls in §1.2 |
| 2 | Any non-trivial homomorphism of C1 to PGL(4, F) (F any field) has absolutely irreducible image, so the screens of PSL(4,11), PSL(4,23), PSp(4,43) cover **all** homomorphisms into these groups, not only surjections | proved (§1.1, from R35/R37: no non-trivial image in PGL(2, F), PGL(3, F)) |
| 3 | **Explicit n-shift map.** σ_n: every maximal x-run of length L = a·n + b (−n/2 < b ≤ n/2) becomes a run of length a·(n+1) + b; y-runs are unchanged. For n = 9, 10, 11, σ_n maps the representative word of each of the 1920 frozen classes of the exact open closure of E(n) **literally** onto the representative word of a frozen class of E(n+1): a bijection, depth preserved, WL + 2 for every class; 1919 of 1920 component records keep frame D-coset and component size (the 1920th is the exact torus family x^{2n−1}y², frame (1, −n, 0, −1)). The 24/23/23 classes (n = 9/10/11) left unmatched by the R37 rule are the torus class x^{2n−1}y² (run grows by 2), 22 classes with an x-run of length n − 4, and for n = 9 one class whose y⁶ run the R37 rule lengthens | computed (two checks: literal word equality, and Aut(F₂)-canonical forms; `results/round38_census_shift.txt`) |
| 4 | σ_n is well defined and injective on the occurring words exactly when n ≥ 9: bounded x-runs have length ≤ 4, growing x-runs have length ≥ n − 4, and the rule separates them iff 4 < n/2 < n − 4 | proved (elementary) + computed (run statistics identical for n = 9, 10, 11) |
| 5 | σ_n(B_n) = B_{n+1} (both relators, literally); both relators of B_n are frozen classes of E(n) for n = 9…12 | proved (by inspection of the runs) + computed |
| 6 | The closure of E(n) is σ-stable for **all** n ≥ 9 (hence the B_n frozen families keep their torus partners in D·{f₀, f₁}) | conjectured; uniform proof open (§2.4) |
| 7 | L = ⟨a,b ∣ a², u⁵, v²⟩ is infinite and not virtually cyclic: the preimage of C₅ under L ↠ PSL(2,11) (index 132) has abelianization ℤ² ⊕ ℤ/2 ⊕ ℤ/5; the kernel (index 660) has ℤ¹⁰ ⊕ ℤ/2 | computed (GAP, two algorithms; independent pure-Python Reidemeister–Schreier with exact rank) |
| 8 | Hence ⟨b^m⟩ has infinite index in L for every m, and **no coset enumeration of L over ⟨b^m⟩ can terminate**: the coset route to Theorem E proposed in R37 is closed | proved (from 7) |
| 9 | If b has finite order 2^i5^j in L (e.g. b¹⁰ = 1), then ⟨b^m⟩ = 1 is normal for m = ord(b), and the triviality half of Theorem E (E(n) = 1 when 5 ∤ 2n−1) follows by the R37 reduction. (Not new in substance: R35 §4 already showed that b¹⁰ **central** in L suffices; b¹⁰ = 1 is a special case.) | proved (trivial) |
| 10 | b has order 5 in all 40 epimorphisms (up to automorphisms) of L onto the 19 simple groups found among 58 tested (A6, PSL(2,q) for q = 11, 16, 19, 25, 29, 41, 59, 61, 71, 79, 101, 109, 121, 131, 139, 149, 151, 199), order dividing 10 in all 15 transitive permutation quotients of degree ≤ 12 and order 10 in L/[K,K] (K the kernels for A6 and PSL(2,11)) and in the nilpotent quotients of class ≤ 4 of the index-132 subgroup containing b; the image of ⟨b⁵⟩ is normal in both L/[K,K] | computed |
| 11 | b¹⁰ = 1 in L (stronger than R35's target "b¹⁰ central") | conjectured (evidence: claim 10 and §3.3) |

## 1. C1: screens of HN, O'N, Ly, J4 and Lie-type groups

### 1.1 Method

H1 = ⟨x, y ∣ x⁷, y¹¹, (x⁻³y)², (y⁻⁴x)²⟩; every homomorphism of C1 to a simple group factors through H1 (R35/R37).
For x running over representatives of the classes of elements of order 7 and s over an involution class, put
y = x³s and test y¹¹ = 1 and (y⁷x)² = 1 (projectively, i.e. up to scalars, for the matrix groups PSL/PSp; exactly for G₂(11) and the sporadic groups); every
hit is then checked on the original relators x⁴yx⁻³y and xy⁷xy⁻⁴ (`test()` in the screener, lines `HIT…`).

The new screener `experiments/round38_census_mscan.c` works with matrices over a prime field (entries < 256,
16-bit accumulation; n·(p−1)² < 65536). Modes:

* `gl` — s = g s₀ g⁻¹ with g uniform in GL(n, p): **exactly uniform** on the GL-class of s₀; valid for SL(n, p)
  (screening PSL(n, p)).
* `walk` — s is moved by a random walk (conjugation by product-replacement elements); uniform only heuristically.
* `fast` — for the large sporadic representations: one walking s₁ and 256 fixed random conjugators h_k;
  y_k = h_k x³ h_k⁻¹ s₁ is filtered by its trace (traces of elements of order 11, from the character table),
  then by v·y_k¹¹ ∝ v and v·(y_k⁷ h_k x h_k⁻¹)² ∝ v for a random vector v; only survivors are tested exactly.
  The samples h_k⁻¹ s₁ h_k are correlated; uniformity is heuristic.
* `bfs` — exhaustive enumeration of an involution class (controls).

Miss exponent. If a solution exists with x fixed, the solutions with this x form orbits of size
c = |C_S(x)| under the centraliser, provided the image of C1 has trivial centraliser in S: in the matrix cases
every non-trivial image is absolutely irreducible (below); in the sporadic cases this holds for surjections onto S
(images in proper subgroups would show up in screens of smaller simple groups and are not the target here). With N uniform samples from a class of
size M, the expected number of hits per orbit is λ = N·c·ℓ/M (ℓ = number of matrix lifts of a projective
involution in the class; ℓ = 1 is used for PSL, which is conservative), and P(miss) ≤ e^{−λ}.

Absolute irreducibility (claim 2, proved). Let ρ: C1 → PGL(4, F) be non-trivial with image G. C1 is perfect, so
G is perfect. If G (over F̄) fixes a subspace of dimension k ∈ {1, 2, 3}, its preimage in GL(4, F̄) is block
triangular and G maps to PGL(k, F̄) × PGL(4−k, F̄) with solvable kernel (block-unitriangular matrices times
scalars). C1 has no non-trivial image in PGL(1), in PGL(2, F̄) = PSL(2, F̄) (R35: no PSL(2, F) image for any
field F) or in PGL(3, F̄) (R37 claim 3), so G is solvable and perfect, hence trivial — a contradiction. So G is absolutely irreducible and its centraliser in PGL(4, F̄) is trivial (Schur).

### 1.2 Controls (all pass; `results/round38_census_screen.txt`)

The census class (4,3,8,5) = (x⁴yx⁻³y, xy⁸xy⁻⁵) maps onto PSL(2,13) (R35); parameters b, q, d = 3, 13, 5.

* `bfs` on PSL(2,13) as 14×14 permutation matrices over GF(5): 14 solutions on one x-class (= R37's GAP count),
  all satisfying the original relators.
* `gl` on SL(2,13) (projective): 3200 / 20000 and 3040 / 20000 hits (two seeds); `walk`: 3003 / 20000; expected
  28/182 ≈ 0.154 per sample (s and −s).
* `fast` on the permutation-matrix control (with a trace line): 3867 and 3943 of 25600, expected 14/91 ≈ 0.154.
* C1 parameters on PSL(2,13), `bfs`: 0 solutions (as expected: 11 ∤ |PSL(2,13)|).

### 1.3 Groups actually used

| group | representation used | x-classes (|C(x)|) | involution classes (size) | source |
|---|---|---|---|---|
| PSL(4,11) | SL(4,11), projective | 2 (|C_GL| = 13300) | GL-classes 237,564,866; 194,725,300 | `round38_census_export2.g` |
| PSL(6,3) | SL(6,3), projective | 1 (|C_GL| = 728) | 72,243,171; 247,690,872 | `round38_census_export2.g` |
| PSL(4,23) | SL(4,23), projective | 2 (|C_GL| = 267,652) | 82,018,598,690; 74,900,003,332 | `round38_census_export3.g` |
| PSp(4,43) | GAP's Sp(4,43), projective | 9 (|C_PSp| = 882 ×3, 1,668,744 ×6) | 3,420,650 (s² = 1); 6,177,693,900 (s² = −1) (matrix classes) | `round38_census_export3.g` |
| G₂(11) | 7-dim Weyl module of G₂ mod 11, generated by x_{±α₁}(1), x_{±α₂}(1) | x, …, x⁶ for one regular x of order 7 (|C| = 133) | one class, 216,145,083 | `round38_census_exportG2.g` |
| HN | ATLAS HNG1-f5r133B0 (133-dim, GF(5)) | 7A (420) | 2A 1,539,000; 2B 74,064,375 | `round38_census_export.g` |
| O'N | ATLAS ONG1-f3r154B0 (154-dim, GF(3)) | 7A (1372), 7B (49) | 2A 2,857,239 | `round38_census_export.g` |
| Ly | ATLAS LyG1-f5r111B0 (111-dim, GF(5)) | 7A (168) | 2A 1,296,826,875 | `round38_census_export.g` |
| J4 | ATLAS J4G1-f2r112B0 (112-dim, GF(2)) | 7A, 7B (840) | 2A 3,980,549,947; 2B 47,766,599,364 | `round38_census_export.g` |

Class representatives for the sporadic groups are powers of the ATLAS `cycW1` class words (power maps from
the GAP character table library); class sizes and the traces of elements of order 11 (O'N {0}, HN {1}, Ly {1},
J4 {0, 1}) from the character tables. For PSp(4,43) the class facts used (one class of s with s² = −1, centraliser
GU(2,q); one class of s² = 1, s ≠ ±1, centraliser Sp(2,q)²) were checked on Sp(4,3) and Sp(4,7) by complete
class lists (`runs/export3.txt` in the scratch log; reproduced by `round38_census_export3.g`).

### 1.4 Results (0 hits everywhere)

| group | mode | samples per (x, s)-class | λ per s-class |
|---|---|---|---|
| PSL(4,11) | gl | 3·10⁷ | 168; 205 |
| PSL(6,3) | gl | 3·10⁷ | 151; 44 |
| PSL(4,23) | gl | 5·10⁷ | 7.4; 8.1 |
| PSp(4,43) | walk | 2·10⁷ | generic x (3 classes): 1.0·10⁴ (s² = 1), 5.7 (s² = −1); other 6 classes: ≥ 1.1·10⁴ |
| G₂(11) | walk | 3·10⁷ (each of x, …, x⁶) | 18.5 |
| HN | fast | 2.0·10⁶ | 546 (2A); 11.3 (2B) |
| O'N | fast | 6.0·10⁵ | 288 (7A); 10.3 (7B) |
| Ly | fast | 6.0·10⁶ + 4.0·10⁷ (two seeds) | 0.78 + 5.2 |
| J4 | fast | 4.0·10⁶ | 0.84 (2A); 0.07 (2B) |

Reproduce (scratch directory with `mscan` built by `gcc -O3 -march=native -o mscan experiments/round38_census_mscan.c -lm`
and the inputs written by the three export scripts; the ATLAS files are downloaded from
http://atlas.math.rwth-aachen.de/Atlas/spor/<G>/{mtx,words}/):

```
nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round38_census_screen1.sh' > screen1.txt   # controls, PSL(4,11), PSL(6,3), HN, O'N
nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round38_census_screen2.sh' > screen2.txt   # Ly, J4
nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round38_census_screen3.sh' > screen3.txt   # PSL(4,23), PSp(4,43), Ly
nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round38_census_screen4.sh' > screen4.txt   # G2(11)
```

G₂(11) (proved facts used): the group generated by the four root elements is G₂(11) by Chevalley's construction (root
subgroups of the simple roots and their negatives generate the Chevalley group; GF(11) is prime, so X_r = ⟨x_r(1)⟩);
the exported module is absolutely irreducible with an invariant form (checked by the MeatAxe; a direct order
computation did not finish). Since 7 divides, among the torus orders q²±q+1, (q±1)², q²−1, only q²+q+1 = 133, every
element of order 7 is conjugate into the cyclic 7-part ⟨x⟩ of one maximal torus, and x (eigenvalues 1 and two
distinct Galois triples) is regular with |C(x)| = 133; G₂(q), q odd, has one class of involutions, |C(s)| = |SL(2,q)|².

Status. These are randomized screens; even λ = 168 is a probability statement, not an exclusion proof, and
none of this decides C1. The strongest statements are PSL(4,11) and PSL(6,3) (exactly uniform sampling). The
J4 and (first) Ly runs are weak. Heuristic prior (this round's estimate with the R37 §1.5 formula, involutions ×
Prob(y¹¹ = 1) × Prob(second relation), divided by |C(x)|): about 2·10⁻³ (HN), 3·10⁻² (O'N), 6·10⁻⁶ (Ly) and
1.5·10⁻⁴ (J4) solution orbits, so negative screens there were expected (R37's calibration on C2 → ³D₄(2)
shows the formula can underestimate by a factor ~7). Not screened: PSU(7,2),
PSU(4,43), PSU(5,7), Ω⁻(10,2), PSp(10,2), ²E₆(2), Co1, Fi23, Fi24′, B, M, A_n (n ≥ 19). No coset
enumeration of C1 was attempted this round (R37: all routes hit their limits), so C1 is not shown trivial and
does not become a new candidate.

## 2. An explicit n-shift map for the closures of E(n)

### 2.1 The rule

Words are written in x, X = x⁻¹, y, Y = y⁻¹; the representative words of the R37 class files are Aut(F₂)-canonical
and carry the long runs on x. Write each maximal x-run (letter x or X) of length L as L = a·n + b with
a = round(L/n), −n/2 < b ≤ n/2, and define σ_n(w) by replacing it with a run of length a·(n+1) + b; y-runs are
unchanged (`experiments/round38_census_eshift2.py`, function `sigma`, mode `x`).

The R37 rule (lengthen every run of length ≥ n − 3) leaves 24, 23, 23 classes unmatched for n = 9, 10, 11
(`experiments/round38_census_r37miss.py`): the torus class x^{2n−1}y², whose run grows by two; 22 classes with an
x-run of length n − 4, e.g. E(10) x¹⁰yX⁶y³xy³xYXY³XYX²y ↦ E(11) x¹¹yX⁷y³xy³xYXY³XYX²y; and, for n = 9, one class
with a bounded run y⁶ = y^{n−3} that the R37 rule lengthens. Transforming y-runs by the affine rule fails for the
same reason (mode `all`: 28, 1, 1 unmatched).

### 2.2 Results (computed; `results/round38_census_shift.txt`)

For n = 9, 10, 11 (closures at the matched bounds WL ≤ 2n + 20 of R37):

* σ_n maps the representative word of every one of the 1920 frozen classes of E(n) to the representative word
  of a frozen class of E(n+1) — **as strings** (1920/1920; no canonicalisation needed) and, independently, after
  Aut(F₂)-canonicalisation with `round37_census_eshift.autcanon` (1920/1920, no collisions). σ_n is injective,
  so it is a bijection of the 1920 classes.
* Depth (first BFS depth at which the class is met) is preserved for all classes; WL increases by exactly 2;
  every class has Σa = 2 (total n-coefficient of its x-runs).
* Component records (relator pair, frame D-coset, component size) of the `.sig` files: 1919 of 1920 map literally
  to a record of E(n+1) with the same frame D-coset (only (1,0,0,−1) and (1,−1,0,−1) occur) and the same size.
  The remaining record is the exact torus family start x^{2n−1}y², whose recorded partner word is not canonical;
  its frame is (1, −n, 0, −1) for n = 9, 10, 11 (affine in n).
* Run statistics (multiset of (a, b) over all x-runs, multiset of y-run lengths) are identical for n = 9, 10, 11:
  x-runs (0, 1…4) and (1, −4…2) and one (2, −1); y-runs of length 1…6.
* For n = 5…8 the same rule matches 1571, 1723, 1883, 1898 classes and the depths change: the closure is not yet
  stable there.

### 2.3 Why n ≥ 9 (proved)

The occurring bounded x-runs have length ≤ 4 and the growing ones length ≥ n − 4 (claim 3 statistics). The
rounding a = round(L/n) assigns a = 0 to every L < n/2 and a ≥ 1 to every L > n/2, so it classifies both kinds
correctly iff 4 < n/2 and n − 4 > n/2, i.e. n ≥ 9; for n = 8 the run X⁴ is exactly n/2 and is ambiguous (36 such
runs in E(8)). L ↦ L + round(L/n) is strictly increasing on these lengths, so σ_n is injective on words.

### 2.4 The bridge B_n and what remains open

σ_n(B_n) = B_{n+1} literally for both relators (x^{n−1} has (a, b) = (1, −1), X^{n−2} has (1, −2), all other runs
are bounded), and both relators are frozen classes of E(n) for n = 9…12 (`experiments/round38_census_bnshift.py`).
So the bridge is σ-equivariant on the computed range.

Open (claim 6): a proof for all n. The natural route is σ-equivariance of the closure algorithm: when every
x-run is bounded (≤ 4) or long (≥ n − 4) and all cancellations in a Nielsen move involve at most bounded
pieces of long runs, each move commutes with σ_n, and the Whitehead minimisation and the torus tests act on run
data that are affine in n. Making "cancellations are bounded" precise (the WL bound 2n + 20 is affine in n, so the
explored region is σ-invariant) would give claim 6 and, with the computed n = 9…12 data, the B_n bridge lemma for
every n ≥ 9 (and, together with R37's exact closures for n = 5…12, for every n ≥ 5). This was not completed.

## 3. Theorem E (E(n) = 1 iff 5 ∤ 2n−1)

R37 reduced the triviality half to: ⟨b^m⟩ ⊴ L for some m = 2^i5^j, where L = ⟨a, b ∣ a², u⁵, v²⟩,
u = b⁻¹ababa, v = aBaBabaBaBabaB (L^ab = ℤ/2). Output: `results/round38_census_thmE.txt`.

### 3.1 L is infinite and not virtually cyclic; the coset route is closed (claims 7, 8)

* GAP (`experiments/round38_census_Linf.g`): for the preimages U of subgroups of PSL(2,11) under an epimorphism
  L ↠ PSL(2,11), the abelian invariants are, by both the reduced Reidemeister–Schreier (Rrs) and the modified
  Todd–Coxeter (Mtc) algorithms: A₅-preimages (index 11) [2, 2]; 11:5 (index 12) [2, 5]; C₁₁ (index 60)
  [2, 11, 11]; D₁₀ (index 66) [2, 2, 2, 2]; **C₅ (index 132) [0, 0, 2, 5]**; trivial subgroup (index 660)
  [0¹⁰, 2] (ten ℤ factors).
* Independent check (`experiments/round38_census_Lrs.py`, pure Python): the exported action of a, b on the 132
  cosets satisfies the relators and is transitive; own Reidemeister–Schreier gives 133 Schreier generators,
  396 relation rows of exact rank 131, so U^ab has torsion-free rank 2.

A finitely generated virtually cyclic group has all finite-index subgroups with abelianization of torsion-free
rank ≤ 1, so L is infinite and not virtually cyclic. Hence every cyclic subgroup ⟨b^m⟩ has infinite index, and a
coset enumeration of L over ⟨b^m⟩ (or over any subgroup in which ⟨b^m⟩ has finite index) never terminates. This
explains R37's and this round's failures (L/⟨⟨b⁵⟩⟩, L/⟨⟨b¹⁰⟩⟩ over ⟨b⟩ and ⟨a⟩ reach 2·10⁷ cosets). Sanity runs:
L/⟨⟨b^k⟩⟩ over ⟨b⟩ has index 1 for k = 2, 7, 9 (own enumerator, `./tc --max 1000000 RELS,b^k b`).

### 3.2 Consistency of the hypothesis (claim 10)

If ⟨b^m⟩ ⊴ L, then in every finite quotient the {2,5}′-part of ⟨b⟩ is normal, and in every non-abelian simple
quotient ord(b) ∣ m. Computed:

* GQuotients of L onto 58 small simple groups (`experiments/round38_census_Lquot.g`): epimorphisms (up to
  automorphisms) onto A6 (2), PSL(2,11) (1), PSL(2,16) (1), PSL(2,19) (2), PSL(2,25) (1), PSL(2,29) (2),
  PSL(2,41) (2), PSL(2,59) (4), PSL(2,61) (2), PSL(2,71) (4), PSL(2,79) (2), PSL(2,101) (2), PSL(2,109) (2),
  PSL(2,121) (1), PSL(2,131) (2), PSL(2,139), PSL(2,149), PSL(2,151) (2 each), PSL(2,199) (4); none onto the other
  39 groups tested (list in the results file). **ord(b) = 5 in all 40 epimorphisms.**
* Kernels (`experiments/round38_census_Lkernel.g`): for L ↠ A6, K^ab = [2, 3⁶] (finite); for L ↠ PSL(2,11),
  K^ab = ℤ¹⁰ ⊕ ℤ/2. In both, b⁵ ∈ K maps to an element of order 2 of K^ab, and ord(b) = 10 in L/[K,K]. For A6
  the conjugates of b⁵ span ⟨b⁵⟩ mod [K,K] (computed). For PSL(2,11) the same holds for a structural reason
  (proved): the conjugates of b⁵ are torsion in K^ab, the torsion subgroup is ℤ/2 and contains the image of b⁵.
* All 15 transitive permutation quotients of degree ≤ 12 (`experiments/round38_census_Lorder.g`, LowIndex ≤ 12):
  ord(b) ∈ {1, 2, 5, 10} (multiplicities 1, 1, 9, 4). Degree ≤ 22 did not finish in 420 s.

### 3.3 A sharper target (claims 9, 11)

R35 §4 showed that "b¹⁰ central in L" implies Theorem E, and recorded b of order 1, 2, 5, 10 in the finite
quotients of K then known. The observations of §3.2 suggest the stronger relation b¹⁰ = 1. If b has finite order 2^i5^j in L, then ⟨b^{ord b}⟩ = 1 is normal and the R37 reduction applies: in
L_k = L/⟨⟨b^k⟩⟩ with gcd(k, 10) = 1, b^k = b^{ord b} = 1 gives b = 1, hence x = b⁻² = 1, y = ba = a, u = xy³ = a, and
u⁵ = 1 gives a = 1; so L_k = 1 and, by R35 §4, E(n) = 1 for k = 2n − 1 with 5 ∤ k. All computed quotients are consistent with **b¹⁰ = 1 in L**. Since L is infinite, b¹⁰ = 1 cannot be
shown by enumeration over the trivial subgroup; it needs a derivation (Knuth–Bendix / rewriting, or a van Kampen
diagram), or a proof in a finite-index subgroup's presentation (b ∈ U, the C₅-preimage of index 132).
Further evidence (computed, `experiments/round38_census_Lnq.g`, nq package): the subgroup U of index 132
(preimage of the C₅ generated by the image of b under L ↠ PSL(2,11); b ∈ U) has a simplified presentation with
4 generators and 8 relators, U^ab = ℤ² ⊕ ℤ/2 ⊕ ℤ/5, and in its nilpotent quotients U/γ_{c+1}(U) of class
c = 1, 2, 3, 4 (Hirsch lengths 2, 3, 5, 8) the image of b has order exactly 10. Class 5 did not finish in 420 s.
None of this proves b¹⁰ = 1; it only fails to refute it.

## 4. Files

* `experiments/round38_census_mscan.c` (matrix screener), `round38_census_export.g` (ATLAS sporadic exports),
  `round38_census_export2.g` (controls; SL(n,p) classes), `round38_census_export3.g` (PSL(4,23), PSp(4,43)),
  `round38_census_exportG2.g` (G₂(11)), `round38_census_screen1.sh` … `round38_census_screen4.sh`;
* `experiments/round38_census_eshift2.py` (n-shift map σ_n, class and component comparison),
  `round38_census_bnshift.py` (B_n under σ_n), `round38_census_r37miss.py` (classes missed by the R37 rule);
* `experiments/round38_census_Lquot.g`, `round38_census_Lkernel.g`, `round38_census_Linf.g`,
  `round38_census_Lrs.py`, `round38_census_Lorder.g`, `round38_census_Lnq.g` (Theorem E);
* `results/round38_census_screen.txt`, `results/round38_census_shift.txt`, `results/round38_census_thmE.txt`.

No Lean file: there was no hit to certify.

## 5. Leads for Round 39

1. **b¹⁰ = 1 (or R35's b¹⁰ central) in L.** One relation in an infinite, explicitly given group would prove the
   triviality half of Theorem E for all n (claim 9); the coset route is closed (claim 8). Try Knuth–Bendix (KBMAG) on L or on the index-132 subgroup, or a hand
   derivation guided by the relators; a finite quotient with ord(b) ∤ 10 would refute it (then test whether the
   {2,5}′-part of ⟨b⟩ is normal there).
2. **σ-equivariance of the E(n) closure for all n ≥ 9.** With σ_n explicit (claims 3–5), prove that the moves of
   the closure algorithm commute with σ_n on words whose x-runs are bounded (≤ 4) or long (≥ n − 4); this gives
   the B_n bridge lemma uniformly in n.
3. **C1 in dimension 4 and beyond, uniformly.** Claim 2 reduces every PSL(4,q), PSp(4,q), PSU(4,q) to absolutely
   irreducible 4-dimensional projective representations; a character-variety (trace) computation for the
   (2,7,11)-generated group T1 = ⟨a,c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ in PGL(4) (as R36/R37 did for PGL(3)) would
   settle all of them at once. Remaining targets: PSU(7,2), PSU(4,43), J4 (stronger screen), ³D₄(q) and G₂(q) for larger q ≡ ±1 mod 11.
