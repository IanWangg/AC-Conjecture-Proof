# Round 37 — track `census`: C1, C2, bridges of E(n), Theorem E

No disproof is claimed.

Labels: **Lean** (checked by Lean), **proved** (complete argument written here or cited), **computed** (program
output; reproduction command given; "+2" = independently re-checked by a second program), **conjectured**,
**heuristic**, **external** (earlier rounds / literature), **open**. Finite searches are bounds, never finiteness.
Repository paths are relative to the repository root; scratch files were in
`/tmp/claude-0/s/481689775154/scratchpad/census37` (not needed for reproduction: every command below rebuilds them).

## 0. Results

| # | Claim | Label |
|---|-------|-------|
| 1 | **C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) is non-trivial: it maps onto Steinberg's triality group ³D₄(2)** (order 211,341,312 = 2¹²·3⁴·7²·13). Explicit images X, Y ∈ Sym(819) in `certificates/round37_census_C2_3D4_2.txt`. So C2 is not a presentation of the trivial group and leaves the candidate list; **C1 is now the only undecided order-12 census class.** | **Lean** (`lean/ACResearch/Round37/CensusC2.lean`, theorem `C2_nontrivial`, axioms propext, Classical.choice, Quot.sound only) + computed +2 (GAP; independent pure-Python/sympy check; identification as ³D₄(2) by GAP and sympy order) |
| 2 | C1 has no non-trivial homomorphism to McL, PSU(6,2), Co3, Suz, Co2, Fi22, PSL(5,4) (new; McL had exhausted GQuotients' memory in R35), nor to M22, M23, M24, J1, HS (independent re-check of R35's GQuotients) | computed (exhaustive involution screens; Co3 by GAP and by the compiled scanner) |
| 3 | C1, C2 have no non-trivial homomorphism to PGL(3, F) or GL(3, F) for **any** field F, characteristics 2, 3, 7, 11, 13 included (R36 had left ℓ ∣ 462 / 546 open) | proved (reduction, §1.3) + computed (norms; independently re-checked by the screens of PSL(3,9), PSL(3,11), PSL(3,13), PSL(3,16), PSU(3,13)) |
| 4 | Own Todd–Coxeter (Felsch and HLT) on H1, T1, H2, T2 over ⟨x⟩, ⟨y⟩, 1 and over four dihedral subgroups each: every run stops at the limit of 1.2·10⁸ cosets | computed (bounds only) |
| 5 | E(n) = 1 for every n ≤ 20 with 5 ∤ 2n−1; E(n) for n = 4,…,7, 9,…,12, 14,…,17 directly by own Felsch over ⟨x⟩ (≤ 5.6·10⁷ cosets), all n (incl. 19, 20) through L/⟨⟨b^{2n−1}⟩⟩ = 1 | computed +2 (own enumerator and GAP; agrees with R34's n ≤ 24) |
| 6 | Reduction: if ⟨b^m⟩ ⊴ L for one m whose prime factors lie in {2, 5}, then E(n) = 1 for all n with 5 ∤ 2n−1 | proved (§3), the hypothesis is open |
| 7 | Bridges of E(n), n = 4…8: no state with both relators non-torus at excess < 2n+6; at excess exactly 2n+6 there is exactly one, B_n (formula in §2.2), the same shape for every n | computed (r25orb, bounds in §2) |
| 8 | Exact open closures of E(5)…E(12) at matched bounds: no escape, no frame coincidence outside D, no torus-partner pair outside D·{f₀, f₁}; B_n is met (depth 1–2) and family-tested for every n = 5…12; the closure is identical for n = 9…12 (same node/class counts; 1896–1897 of 1920 frozen classes matched by the n-shift) | computed |
| 9 | The closure of E(n) is n-stable for n ≥ 9 (bridges come in families B_n-like, uniformly in n) | conjectured (evidence 8) |

## 1. C1 and C2

Setting (external, R35/R36): x^p and y^q are central and G is perfect, so G = 1 iff H = 1, where
H1 = ⟨x,y | x⁷, y¹¹, (x⁻³y)², (y⁻⁴x)²⟩ for C1 and H2 = ⟨x,y | x⁷, y¹³, (x⁻²y)², (y⁻⁶x)²⟩ for C2. In a non-trivial
simple quotient S of C the central elements x⁷, y^q die, so every homomorphism C → S with S non-abelian simple
factors through H, and x has order exactly 7 (x ↦ 1 forces y² = y^q = 1, y = 1).

### 1.1 C2 ↠ ³D₄(2) (claim 1)

Method (exhaustive "involution screen", `experiments/round37_census_invscreen.g`): x runs over representatives of
the classes of elements of order 7 of S, s over **all** involutions of S, y := x^b s (so x^{−b}y = s); test
y^q = 1 and (y^{−d}x)² = 1 (C1: b, q, d = 3, 11, 4; C2: 2, 13, 6). Up to conjugacy every homomorphism is found,
because s = x^{−b}y is an involution (s = 1 would give y = x^b, x^{bq} = 1, x = 1).

For S = ³D₄(2) (primitive of degree 819) the screen finds 147 solutions; the first one generates S and satisfies
the **original** relators of C2. All 147 generate S, all have x in the order-7 class with |C(x)| = 49 (none in the
three classes with |C(x)| = 1176), so there are exactly 3 epimorphisms C2 ↠ ³D₄(2) up to inner automorphisms
(computed, `experiments/round37_census_c2epi.g`; |Out ³D₄(2)| = 3, so possibly a single one up to Aut). Checks of the certificate `certificates/round37_census_C2_3D4_2.txt`:

* GAP (`experiments/round37_census_c2ident.g`): X⁵YX⁻²Y = 1, XY⁷XY⁻⁶ = 1, |⟨X,Y⟩| = 211341312, IsSimple = true,
  `IsomorphismTypeInfoFiniteSimpleGroup` = ³D₄(2); `GroupHomomorphismByImages` from the finitely presented group
  ⟨a,b | a⁵ba⁻²b, ab⁷ab⁻⁶⟩ succeeds and is surjective.
* Independent check without GAP (`experiments/round37_census_c2cert.py verify … --order`): pure-Python evaluation
  of both relators (identity), X ≠ 1, orders 7 and 13, transitivity on 819 points, and |⟨X,Y⟩| = 211341312 by
  sympy's Schreier–Sims.
* The compiled scanner (§1.4) reproduces the count of 147 solutions.
* **Lean** (`lean/ACResearch/Round37/CensusC2.lean`, generated from the certificate by
  `experiments/round37_census_genlean.py`): `theorem C2_nontrivial : NC2 ≠ ⊤`, where `NC2` is the normal closure of
  {x⁵yx⁻²y, xy⁷xy⁻⁶} in F₂ = FreeGroup (Fin 2). Proof: `FreeGroup.lift` to `Equiv.Perm (Fin 819)` (x ↦ i ↦ i^{X⁻¹},
  y ↦ i ↦ i^{Y⁻¹}, since GAP composes left to right), both relators checked pointwise and x ↦ non-identity, all by
  `decide +kernel` on permutations stored as binary lookup trees; no `sorry`, no `native_decide`;
  `#print axioms` gives propext, Classical.choice, Quot.sound. Check: `cd lean && lake env lean
  ACResearch/Round37/CensusC2.lean` (30 s). The file is not imported by `ACResearch.lean` (shared file, not edited).

Non-triviality needs only the relators and X ≠ 1 (what the Lean proof checks). ³D₄(2) is outside
PSL(2) and PGL(3); its smallest non-trivial complex character degree is 26 (ctbllib) and its Schur multiplier is
trivial (ATLAS, external), so it is invisible to the rigid PGL(4..7, ℂ) screens of R36 as well. This also explains the coset enumerations of H2 (claim 4):
|H2 : ⟨x⟩| ≥ 211341312/7 = 30,191,616.

Reproduce:
```
nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2500m experiments/round37_census_invscreen_run.g < /dev/null'   # 3D4(2) line: 22 s
python3 -B experiments/round37_census_c2cert.py verify certificates/round37_census_C2_3D4_2.txt --order
nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g experiments/round37_census_c2ident.g < /dev/null'
```

### 1.2 Screens recorded (every quotient tested this round)

All exhaustive in the sense above; output in `results/round37_census_screen.txt`.

| census class | group S | |S| | order-7 classes | involutions | solutions |
|---|---|---|---|---|---|
| control (4,3,8,5) | PSL(2,13) | 1092 | 3 | 91 | 14 (generating, original relators hold) |
| C1 | M22 | 443520 | 2 | 1155 | 0 |
| C1 | M23 | 10200960 | 2 | 3795 | 0 |
| C1 | M24 | 244823040 | 2 | 43263 | 0 |
| C1 | J1 | 175560 | 1 | 1463 | 0 |
| C1 | HS | 44352000 | 1 | 21175 | 0 |
| C1 | McL | 898128000 | 2 | 22275 | 0 |
| C1 | PSU(6,2) | 9196830720 | 1 | 312543 | 0 |
| C1 | Co3 | 495766656000 | 1 | 2778975 | 0 (GAP and compiled scanner) |
| C1 | Suz | 448345497600 | 1 | 2915055 | 0 (compiled scanner) |
| C1 | Co2 | 42305421312000 | 1 | 29771775 | 0 (compiled scanner) |
| C1 | Fi22 | 64561751654400 | 1 | 37706175 | 0 (compiled scanner) |
| C1 | PSL(5,4) | 258492255436800 | 2 | 21999615 | 0 (compiled scanner) |
| C1 | PSL(3,11) | 212427600 | 2 | 16093 | 0 |
| C2 | PSL(2,13) | 1092 | 3 | 91 | 0 |
| C2 | PSL(3,9), PSL(3,13), PSL(3,16), PSU(3,13) | | 2, 3, 2, 11 | 7371, 30927, 69615, 26533 | 0 |
| C2 | Sz(8) | 29120 | 3 | 455 | 0 |
| C2 | G2(3) | 4245696 | 1 | 7371 | 0 |
| C2 | **³D₄(2)** | 211341312 | 4 | 69615 | **147** |
| C2 | G2(4) | 251596800 | 1 | 69615 | 0 |
| C2 | PSp(6,3) | 4585351680 | 1 | 196911 | 0 |

Elementary exclusions (proved): 11 ∤ |Sz(q)| for every q = 2^{2m+1} (2 has order 10 mod 11 and 4m+2 ≢ 5 mod 10),
so no Suzuki group is a quotient of C1. Not tested (cost or size): HN, Ly, ON, J4,
Co1, Fi23, the Monster/Baby, A_n for n ≥ 19 (A_n, n ≤ 18, are excluded by R35's LowIndex ≤ 18), PSL(4,q)/PSp(4,q)
with q ≡ ±1 mod 11 and 7 ∣ |S| (PSL(4,23), PSp(4,43), …), PSL(4,11), G2(11), PSU(5,7), PSU(7,2), PSL(6,3),
Ω⁻₁₀(2), PSp(10,2), ²E₆(2), G2(q)/³D₄(q) with q ≡ ±1 mod 11, Ree(3⁵) (all have 7·11 ∣ |S|; the smaller
Lie-type groups with this property outside PGL(3), PSU(6,2) and PSL(5,4), are screened).

### 1.3 PGL(3, F) for every field F (claim 3)

R36 excluded absolutely irreducible images in PGL(3, F̄_ℓ) for ℓ ∤ 462 (C1) / 546 (C2) using the entries of
E = 3g² − tr(g²)I, which vanish identically modulo 3. Here (`experiments/round37_census_pgl3char3.py`, same
triples and Galois orbits as R36) the fourth relation (y^{−d}x)² = scalar is tested through the eight entries
g²_{ij} (i ≠ j), g²₁₁ − g²₂₂, g²₁₁ − g²₃₃, which all lie in a prime P iff g² is scalar mod P, in every
characteristic. For each Galois orbit the norms of these entries are computed and their gcd taken:

* C1: 1575 hypergeometric triples, 28 Galois orbits, gcd = 1 in every orbit;
* C2: 2310 triples, 42 orbits, gcd = 1 in every orbit;
* control (5,4,7,4): 52 orbits, 5 with gcd = 2812664781782894485727281 = 109¹² (as in R36).

Reduction (proved; standard, valid over any algebraically closed field K): let ρ: H → PGL(3, K) be absolutely
irreducible with a = image of x^{−b} (order 7) and c = image of y (order q), ac an involution. Scott's formula for
the adjoint module M₃(K) (dim 9, C_M(G) = scalars by Schur, trace form non-degenerate in every characteristic)
gives Σ dim C(g) ≤ 11 over g ∈ {a, c, (ac)⁻¹}; an involution of PGL(3, K) has dim C = 5 (diag(−1,1,1), or a
transvection in characteristic 2), so a and c are regular and ac = ε·(pseudo-reflection). Levelt's theorem (pure
linear algebra) then puts a, c⁻¹ in companion form, determined by the eigenvalues, which are roots of unity of
order dividing 2pq after normalisation; in characteristic 7 resp. q the corresponding element is regular
unipotent. Every such pair is the reduction modulo a prime P ∣ ℓ of a characteristic-0 pair of the R36 list
(roots of unity reduce surjectively; distinct eigenvalue sets reduce to distinct sets or give a reducible pair).
The relation holds mod P iff all eight entries lie in P, so ℓ would divide the gcd: gcd = 1 excludes every ℓ.
Images that are not absolutely irreducible lie in a parabolic subgroup; G is perfect and has no non-trivial
PSL(2, F) image for any field F (R35, exact resultant 1; external), and PGL(2, K) = PSL(2, K) for K algebraically
closed. The image in the Levi quotient GL(2, K) is therefore scalar, hence trivial (perfect), and then the image
lies in the abelian unipotent radical, hence is trivial.

### 1.4 Compiled scanner (claims 2, 1)

`experiments/round37_census_scan.c` does the same exhaustive screen for groups too large for the GAP loop:
involution classes are enumerated by breadth-first search of the conjugation action (Schreier tree, elements
rebuilt from the cached ancestor chain, 64-bit hash set); the number of elements found is compared with the
class size computed by GAP (equality certifies that the whole class was scanned; a hash collision could only
lower the count). Controls: C2 → ³D₄(2) gives 147 solutions (as GAP), C1 → Co3 gives 0 over 2,778,975
involutions (as GAP, 7 s instead of 546 s). Inputs are written by `experiments/round37_census_invscreen_run2.g`.

```
gcc -O2 -march=native -o scan experiments/round37_census_scan.c
nice -n 10 bash -c 'ulimit -v 3000000; ./scan exp_Suz.txt 3 11 4'     # exp_*.txt written by invscreen_run2.g
```

Results (C1), every involution class complete: Suz 0 solutions over 2,915,055 involutions (42 s); Co2 0 over
29,771,775 (11 min); Fi22 0 over 37,706,175 (22 min); PSL(5,4) (degree 341, export by
`experiments/round37_census_invscreen_run3.g`, 7 | 4³−1 and 11 | 4⁵−1) 0 over 21,999,615.

### 1.5 Enumerations (claim 4) and status of C1

Own enumerator `experiments/round37_census_tc.c` (Felsch with deduction stack and full completion check;
HLT+lookahead; Holt–Eick–O'Brien coincidence handling; final verification that the table is complete and every
relator closes at every coset). Validated on (2,3,8;4) (order 336), a trivial group, and (2,3,7;8) (order 10752).
All C1/C2 runs (H, T over the cyclic subgroups and 1; four dihedral subgroups ⟨u,v⟩ of involutions each, where
index 1 would give H solvable and perfect, hence trivial) reach the limit of 1.2·10⁸ cosets with almost no
coincidences (`results/round37_census_tc.txt` §3–4). For C2 this is now explained by the ³D₄(2) quotient.

Status of C1: **open.** Evidence for non-triviality is indirect: the orbifold Euler characteristic of the
(2,7,11)-type presentation is positive (18/77), so curvature arguments fail and quotient counts heuristically
decay like |S|^{−χ}; the C2 case shows that this decay does not preclude a quotient of moderate size.
Heuristic expected numbers of screen solutions (involutions × Prob(y¹¹ = 1) × Prob(second relation)) are 0.2–3
for the groups of §1.2, about 2 for Co2 and 4 for Fi22 (all found 0), so the zero counts are weak evidence of
triviality at most (heuristic). Calibration: the same estimate gives about 20 for C2 → ³D₄(2), where 147 were found.

## 2. Bridges of E(n) uniformly in n

Pipeline (`experiments/round37_census_ebridge.sh`, output `results/round37_census_bridges.txt`):
(1) r25orb closures modulo Aut(F₂) in the canonical frame E(n) ≅ (W′, x y^n x y^{1−n}) with REF = D and
classification of every orbit (`experiments/round37_census_eclass.py --fast`; torus test against the two base
relators in all 8 signed letter frames; agreed with the full Whitehead classification on E(8), excess ≤ 14);
(2) exact open closures with torus re-entry (`experiments/round37_census_open.cpp` = round36_torus_open.cpp, with
the abort on Whitehead-minimal words longer than the torus levels replaced by a counter; 0–2 such words per run,
treated as non-torus); (3) n-shift comparison (`experiments/round37_census_eshift.py`); (4) B_n check
(`experiments/round37_census_bnopen.py`).

```
cd SCRATCH   # containing the binaries r25orb (experiments/round25_c4_orbit.cpp) and open37c (experiments/round37_census_open.cpp)
nice -n 10 bash -c 'ulimit -v 3000000; bash REPO/experiments/round37_census_ebridge.sh REPO/experiments' > REPO/results/round37_census_bridges.txt
```

### 2.1 Excess structure (computed, bounds: cap = base + excess shown, store = cap + 2 ≤ 58)

base = 2n+17. All coincidences and stabiliser elements lie in D; the group generated by REF and the recovered
matrices has size 12 for every n = 4…12. The first non-base orbit sits at excess min(2n−5, 10): an f₀ move
(on the T(2,2n−1) relator) costs 2n−5 and an f₁ move (on W′ ~ T(2,5)) costs 10. Counts of states with the
T(2,2n−1) partner (f₀) at relative excess k = e − (2n−5) are 1, 3, 8, 12, 5n+20, 37, 17n+60 for k = 0…6 and
n = 6, 7, 8 (k ≤ 5 for n = 9, the cap); states with the T(2,5) partner (f₁) at excess 10, 12, 14, 16 are 1, 3,
5n+1 (n = 6…12), 17n+14 (n = 7…10). For n = 5 the two families interact (2n−5 = 5) and the counts deviate. Counts at the top two excess levels of a run grow when the
cap is raised (e.g. f₁ at excess 18 for n = 8: 319 at cap base+22 against 16n+38 = 166 at cap base+18), so these are
counts within the stated bounds, not orbit counts of the AC class.

### 2.2 The first bridge B_n (computed, n = 4…8)

No state with both relators non-torus occurs at excess < 2n+6 (n = 4…8; n = 9, 10 up to excess 18; n = 11, 12 up
to excess 14). At excess exactly 2n+6 there is exactly one such state for each n = 4…8:

B_n = ( x^{n−1} y x^{2−n} y³ x y³ x y⁻¹ x⁻¹ y⁻³ ,  x^n y² x^{2−n} y³ x y³ x y⁻¹ x⁻¹ y⁻² ),  word lengths 2n+11, 2n+12

(literally this word pair for n = 5…8; for n = 4 the canonical representative differs and the relator classes
were matched by Aut-canonical forms). Its relators are non-torus of lengths N(2n+11), N(2n+12). For n ≥ 9 the
excess 2n+6 needs words longer than r25orb's 58-letter key limit.

Both relators of B_n are frozen classes of the exact open closure for every n = 5…12 (first depth 1 or 2), and the
family test of those classes finds no torus-partner pair with g outside D (§2.3). So B_n is a bridge between
torus layers only through D-related frames, uniformly in the tested n.

### 2.3 Exact open closures (computed; wl = bwl = 2n+20, L = 2n+22, seeds = orbits within excess 12)

| n | nodes | classes | torus states met | family-test triples | outside D |
|---|---|---|---|---|---|
| 5 | 5147 | 2093 | T(2,5) 342, T(2,9) 1935 | 2109 | 0 |
| 6 | 3976 | 1932 | T(2,11) 1775, T(2,5) 354 | 1942 | 0 |
| 7 | 3191 | 1922 | T(2,13) 1765, T(2,5) 356 | 1929 | 0 |
| 8 | 2803 | 1921 | T(2,15) 1764, T(2,5) 356 | 1923 | 0 |
| 9, 10 | 2775 | 1921 | T(2,2n−1) 1764, T(2,5) 356 | 1923 | 0 |
| 11, 12 | 2774 | 1921 | T(2,2n−1) 1764, T(2,5) 356 | 1923 | 0 |

No escapes, no frame coincidences outside D, only the two base torus types. n-shift (runs of length ≥ n−3
lengthened by one): E(9)→E(10) matches 1896 of 1920 frozen classes, E(10)→E(11) and E(11)→E(12) 1897, each with word
length +2 and identical depth; the 23–24 unmatched classes have identical (WL − 2n, depth) distributions on both
sides (rule limitations, e.g. the x^{2n−1}y² torus re-entry class). E(7)→E(8): 1650, E(8)→E(9): 1869.
Conjecture (claim 9): for n ≥ 9 the bounded closure is n-stable, and every bridge of E(n) in it is D-related.
No family needed a certificate (no torus partners outside D·{f₀, f₁}).

## 3. Theorem E (E(n) = 1 iff 5 ∤ 2n−1)

Computed (`results/round37_census_tc.txt` §1–2):
* own Felsch over ⟨x⟩ (max 10⁸): index 1 for n = 4, 5, 6, 7, 9, 10, 11, 12, 14, 15, 16, 17 (max live cosets
  59,375 … 55,637,295), every table verified; limit reached for n = 8, 13, 18 (non-trivial, external: R35/R36) and
  n = 19, 20 (undecided by this route);
* GAP: E(n) over ⟨x⟩ index 1 for n = 4, 5, 6, 7, 9, 10, 11; L/⟨⟨b^{2n−1}⟩⟩ = 1 for every n ≤ 20 with
  5 ∤ 2n−1 (k = 7, 9, …, 39), fails for k = 5, 15, 25, 35. With R35 §4 (L/⟨⟨b^{2n−1}⟩⟩ = 1 ⇒ E(n) = 1) this
  gives E(n) = 1 for all n ≤ 20 with 5 ∤ 2n−1 (agrees with R34: n ≤ 24).

Reduction (proved): L = ⟨a, b | a², u⁵, v²⟩ with x = b⁻², y = ba, u = xy³, v = y⁻³x⁻¹y⁻³x⁻¹y⁻¹ has L^ab = ℤ/2
(a = b). Suppose ⟨b^m⟩ ⊴ L with all prime factors of m in {2, 5}. Let k = 2n−1 with 5 ∤ k and L_k = L/⟨⟨b^k⟩⟩.
Since gcd(m, k) = 1, ⟨b⟩ = ⟨b^m⟩ is normal in L_k; in L_k/⟨b⟩ we have x = 1, y = a, u = a³ = a, so u⁵ = 1 gives
a = 1. Hence L_k = ⟨b⟩ is cyclic, so L_k = L_k^ab, a quotient of ℤ/2 in which b^k = b, i.e. b = 1: L_k = 1 and
E(n) = 1 (R35 §4). So the triviality half of Theorem E reduces to the normality of one subgroup ⟨b^m⟩ (open; the
stronger "b¹⁰ central in L" was R35 §4's reduction, unchanged in R36).

## 4. Files written this round

* `research/round-37-census.md` (this file)
* `experiments/round37_census_tc.c`, `round37_census_En.g`, `round37_census_En_tc.sh`,
  `round37_census_invscreen.g`, `round37_census_invscreen_run.g`, `round37_census_invscreen_run2.g`,
  `round37_census_c2ident.g`, `round37_census_c2cert.py`, `round37_census_scan.c`,
  `round37_census_pgl3char3.py`, `round37_census_eclass.py`, `round37_census_eshift.py`,
  `round37_census_open.cpp`, `round37_census_ebridge.sh`, `round37_census_bnopen.py`,
  `round37_census_invscreen_run3.g`, `round37_census_genlean.py`, `round37_census_c2epi.g`
* `results/round37_census_tc.txt`, `results/round37_census_screen.txt`, `results/round37_census_bridges.txt`
* `certificates/round37_census_C2_3D4_2.txt`
* `lean/ACResearch/Round37/CensusC2.lean` (C2 non-trivial; `experiments/round37_census_genlean.py` regenerates it)

## 5. Leads for Round 38

1. **C1 quotients beyond the present reach.** The compiled scanner makes exhaustive screens of groups with ~10⁸
   involutions feasible; extend it with centraliser-orbit reduction (x fixed, s up to C_S(x)) and 32-bit points, and
   run HN, Ly, ON, J4 (or matrix representations), and the smallest Lie-type candidates with
   7·11 ∣ |S|: PSL(4,11), G2(11), PSL(4,23), PSp(4,43), PSL(6,3), PSU(7,2). C2 shows such quotients exist in this
   census family.
2. **Bridge lemma for B_n.** Prove that the frozen families of B_n (both relators) have all torus partners in
   D·{f₀,f₁} for every n (the computation shows it for n = 5…12 at depth ≤ 2), and turn the observed n-stability of
   the closure for n ≥ 9 into a statement with an explicit n-shift map (the 23–24 unmatched classes need a second
   shift rule).
3. **Theorem E via normality.** Prove ⟨b^m⟩ ⊴ L for some m = 2^i5^j (e.g. by a coset enumeration of L over ⟨b^m⟩
   to test whether it has a finite-index normal core, or a rewriting argument); with §3 this gives the triviality
   half of Theorem E for all n.
