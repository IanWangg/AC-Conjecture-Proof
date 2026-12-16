# Round 53 — track `thick`: the 13 open orbits certified from F_q-points of SL(2) character varieties; D3 and M3 to m = 30; m = 31 enumerated; S³ orbits next to D_FAIL

**No disproof is claimed.** Nothing in this report removes an AC candidate, not even as a stable counterexample.
The thickenability route (Lackenby) needs an S³ orbit at which D3 fails; none exists with m ≤ 30, and at m = 31
every D_FAIL orbit examined so far is non-S³ (§2).

Labels: **Lean** (theorem name), **proved**, **computed** (reproduction command + independent second check),
**conjectured**, **heuristic**, **external** (citation), **open**. Reproduction: §7 and `experiments/round53_thick_runs.sh`.
Notation as in Rounds 47–52: lower case = generator, upper case = inverse; *m* = Whitehead-minimal total length of an
Aut(F₃)-orbit; DM = doubly minimal (reading and dual reading Whitehead-minimal, no wave); D_FAIL orbit = every
diagram of every minimal representative is DM (the only possible counterexample to D3, Round 50 Theorem F);
CAND / PRE_D_OK = `--dmfilter` verdicts. "Tight" = no generator occurs exactly once in any relator (then no
generator can be eliminated, and the two-generator reduction below does not apply).

## 0. Results at a glance

| # | result | label |
|---|---|---|
| 1 | **All 13 open D_FAIL orbits of m = 29, 30 have non-trivial groups.** Each maps *onto* PSL(2, q), q = 13, 13, 23, 41, 59, 61, 83, 83, 83, 83, 113, 131, 223. The representations are F_q-points of the SL(2) character variety, computed by Gröbner bases over F_q (two-generator reduction for 7 orbits, the three-generator representation variety for the 6 tight ones) | computed; `round48_thick_permcheck.py` 13/13; second check GAP 4.12 (relators trivial, image order = \|PSL(2,q)\|, transitive); **Lean** `ACResearch.Round53.ThickCert.oK.nontrivial`, K = 1…13 (kernel `decide`, axioms propext, Classical.choice, Quot.sound) |
| 2 | **D3 and M3 hold for every non-separable genus-3 S³ orbit with m ≤ 30**, with no exceptions left | proved modulo Rounds 47–52 and Zieschang, using row 1 |
| 3 | **Proposition Z**: for the reading of a genus-3 Heegaard diagram with exponent determinant ±1, the group is non-trivial iff it has absolutely irreducible SL(2, F_q) representations for a positive density of primes q; so the certification method of row 1 cannot fail on a non-S³ D_FAIL orbit, up to one degenerate case (all three generator pairs reducible, §1.5) | proved modulo external theorems (Zentner, Duke Math. J. 167 (2018); Perelman) |
| 4 | **m = 31 enumerated** in one segment (3,342 s): **9,477 DM diagrams in 5,235 orbits**; filter 2,665 CAND + 2,570 PRE_D_OK; **all 2,665 CAND orbits are D_FAIL** | computed; second check `round51_thick_dmcheck.py`: 9,477/9,477 DM, and 4,252/4,252 listed level-set diagrams of the CAND orbits DM |
| 5 | **m = 31 certification: 2,632 of the 2,665 D_FAIL orbits certified non-trivial** (pslq 2,464; F_q-points: 42 two-generator + 126 tight); 33 tight orbits left uncertified when the scan budget ran out (§2.3) | computed; `round48_thick_permcheck.py` 2,632/2,632 |
| 6 | **Character-variety S³ classifier** (empty irreducible SL(2) variety over F₃₂₀₀₃ ⇔ S³ by row 3, modulo bad primes): EMPTY on all 42 S³ orbits of m = 29, 31 (proved trivial by Tietze or by hand, Todd–Coxeter index 1); NONEMPTY on all 649 orbits certified non-trivial on which it was run; one EMPTY verdict among 685 stuck orbits found a new S³ orbit (proved by hand) | computed + heuristic (emptiness mod one prime is not a proof) |
| 7 | **The 114 undecided PRE_D_OK orbits of m = 27, 28** (Round 52): all NONEMPTY; **83 certified non-trivial** (78 two-generator, 5 tight), 31 tight ones not S³ only heuristically | computed; permcheck |
| 8 | **S³ orbits with DM diagrams at m = 29, 30, 31: 17, 0, 25** (lower bounds, decided by Tietze or by hand + GAP Todd–Coxeter index 1); 31 + 131 PRE_D_OK orbits of m = 27–30 are non-S³ only heuristically (NONEMPTY), 714 stuck orbits of m = 31 are unclassified. With m = 27 (17) and m ≤ 16 (5): **all 64 S³ orbits with DM diagrams found so far have odd m**. In the 16 S³ orbits listed diagram by diagram, every level-set member has a diagram and all members but one (two in one orbit) are non-DM | computed; observation (no explanation) |
| 9 | **Eight S³ orbits that escape Lemmas U, S and T** (S₁₇; S₂₉ᵃ, S₂₉ᵇ; five at m = 31): in each, every DM reading has exactly two level Whitehead neighbours, both with wave diagrams only (17 distinct DM readings in 16 orbits tested, counting rows 1–8 of §3.3: each has a level neighbour without DM diagrams) | computed (`round53_thick_levelnbr.py`); diagram-level version **open** |
| 10 | **Conjecture S₂** (reading-level Lemma S): an S³ orbit with a DM diagram has a level-set member with a relator of length ≤ 2 (64/64), and every DM reading has a level neighbour with a non-DM diagram (17/17); part (b) for all orbits would imply D3∞ | conjectured |
| 11 | Knots of the DM diagrams of the eight escapers: those of S₁₇, S₂₉ᵇ and three of the five m = 31 ones have a non-cyclotomic factor in Δ, so they are **not torus knots**; S₂₉ᵃ's Δ is that of T(5,16). Seven of the eight have tunnel number ≤ 1 for a visible reason; **one m = 31 DM diagram (reading Yx, Y³ZY³ZY²Z, xyzx²zx³zx²zyx²zx) has no visible tunnel-number-one structure** (tunnel number open) | proved from Δ (Fox calculus computed); torus match heuristic |

## 1. The 13 open orbits of m = 29, 30 are non-trivial (decisive question 1)

### 1.1 Method: F_q-points of the SL(2) character variety by Gröbner bases over F_q (`experiments/round53_thick_fqvar.py`)

Round 52's last 13 orbits defeated every *search* in its chain. The new pass does not search: it computes the
SL(2) representation variety modulo a prime q and reads off its F_q-points.

* **Two-generator mode** (`--scan`, 7 orbits): a generator g occurring once in a relator is eliminated, G = ⟨a, b | s, s′⟩.
  As in Round 52's pass 8, A = [[X, 1], [−1, 0]], B = [[Y − u, 1], [(Y − u)u − 1, u]] with u² + (X − Y)u + Z + 2 − XY = 0,
  and ρ(s) = I ⟺ tr(ρ(s)M) = tr M for M ∈ {I, A, B, AB} (a basis of M₂ when κ = X² + Y² + Z² − XYZ − 4 ≠ 0). But
  the eight trace polynomials are now reduced **mod q** and the Gröbner basis, the saturation by κ, the elimination to Z
  and the root extraction (successive substitution of linear factors) are done over F_q (Singular, characteristic q).
  Over ℚ the same computation timed out in Round 52; over F_q it takes 0.1–1 s per prime.
* **Three-generator mode** (`--scan3`, the 6 tight orbits): A = ρ(p₁), B = ρ(p₂) in the normal form above (variables
  u, X, Y), C = ρ(p₃) = [[c₁, c₂], [c₃, c₄]] with c₁c₄ − c₂c₃ = 1, and *all entries* of ρ(r_i) − I for the three
  relators; saturation by κ(A, B); all three ordered pairs (p₁, p₂) are tried (an irreducible representation of the
  whole group can have a reducible pair: in the two orbits with the torus relator y²z⁻⁵, ⟨ρ(y), ρ(z)⟩ is always
  reducible, see §1.3).
* **Certificate.** A point gives matrices over F_q (in two-generator mode B is re-chosen F_q-rationally on the conic
  tr B = Y, tr AB = Z, det B = 1, which always has F_q-points), every ORIGINAL relator is evaluated (must be ±I), and
  the output is the permutation action on the q + 1 points of the projective line (right action), the format of
  `round48_thick_permcheck.py` — exactly as Round 52's torus search. The certificate is independent of the Gröbner
  computation: it is checked from the permutations alone.

### 1.2 Results (computed; `results/round53_thick_open13.txt`, `certificates/round53_thick_nontrivial_open13.json`)

| orbit key | m | type | irreducible variety over F₃₂₀₀₃ | certificate (image) |
|---|---|---|---|---|
| xYYY,xxZZZXZZZyy,xzzzxZZZZZZZZZZ | 30 | 2-gen (x = y³) | vdim 30, eliminant 15 + 15 | PSL(2,131) |
| xYYYYYYY,xxZXzXZxyyy,xzxZXZxzxZZ | 30 | 2-gen (x = y⁷) | vdim 41, eliminant irreducible of degree 41 | PSL(2,83) |
| xYYYYYYY,xzzXzzxZZ,xxxyyyzzXZXzz | 30 | 2-gen (x = y⁷) | vdim 41, degree 41 | PSL(2,83) |
| xYYYYYYYY,xzzxZZZZZ,xxYYYxxZZXZZ | 30 | 2-gen (x = y⁸) | vdim 54, eliminant 18 + 18 + 18 | PSL(2,223) |
| xYYYZyzyZ,xxxyxxyxxy,yzYzyZyzzyZ | 30 | 2-gen | vdim 41, degree 41 | PSL(2,83) |
| xYZyyyZY,xxxyzYYzy,xxxxzxxxxzyz | 29 | 2-gen | vdim 27 | PSL(2,113) |
| xxyXXyxxY,yZZyZZyZZZ,xxYXYxxzyyy | 30 | 2-gen (z eliminated) | vdim 41, degree 41 | PSL(2,83) |
| xYYYYYZXZ,xxyyyyZXZ,xzxZZZZZZZZ | 29 | tight | pairs xz, yz: vdim 88; xy: empty | PSL(2,23) |
| xYYYYYxZZ,xxZZxyyyxz,xxxxxxxZZZ | 29 | tight | vdim 72 (every pair) | PSL(2,13) |
| xYYYYYxZZ,xxxZZXZXZZ,xyyxZZXzXZZ | 30 | tight | vdim 80 | PSL(2,41) |
| xYYxZXZXZ,xYYYxYzxzY,xyXyxzzzzzz | 30 | tight | vdim 98 | PSL(2,13) |
| xxYYXYY,yyZZZZZ,xyyxYYYYYYYYYZZ | 29 | tight | pairs xy, xz: vdim 58; yz: empty | PSL(2,59) |
| xxYYXYY,yyZZZZZ,xyyxYYYYYYYYYZZZ | 30 | tight | pairs xy, xz: vdim 60; yz: empty | PSL(2,61) |

(vdim counts points of the (u, X, Y[, C])-variety with multiplicity, each character twice in the u-parametrisation.)
Checks (computed): `python3 -I -B experiments/round48_thick_permcheck.py certificates/round53_thick_nontrivial_open13.json`
→ 13/13 OK; with Round 52's file: **2,893 / 2,893 D_FAIL orbits of m = 29, 30 certified**, and the keys are exactly
Round 52's D_FAIL list. Second, independent check (GAP 4.12, own script from the JSON): every relator is the identity
permutation, the three images generate a transitive simple group whose order is exactly |PSL(2, q)| = q(q² − 1)/2
for all 13 (so each group maps **onto** PSL(2, q)). Third check (**Lean**, kernel): `lean/ACResearch/Round53/ThickCert.lean`
(generated by `experiments/round53_thick_leangen.py`) defines each group as a Mathlib `PresentedGroup` over `Fin 3`,
builds the homomorphism to `Equiv.Perm (Fin (q+1))` with `PresentedGroup.toGroup`, checks the 39 relator identities
pointwise by `decide +kernel`, and proves `ACResearch.Round53.ThickCert.oK.nontrivial : Nontrivial (PresentedGroup rels)`
for K = 1…13 (axioms: propext, Classical.choice, Quot.sound; no sorry, no native_decide).

### 1.3 Why Round 52 missed them, and the tight orbits with a torus relator (computed + proved)

* `pslq 61 11` is complete for eliminable rows only up to p = 61, and searches tight rows only for p ≤ 11
  (`round48_thick_pslq.cpp`: "three-generator branch p ≤ PMAX3"); pass 4 (p ≤ 211) was stopped after 9 rows; the
  torus search needs a torus relator after elimination; GAP's 50 s `GQuotients` reached PSL(2,17)–PSL(2,37) only. The
  primes found now (13, 23, 41, 59, 61 for tight rows; 83–223 for the others) fall exactly in these gaps.
* For xxYYXYY, yyZZZZZ, xyyxYYYYYYYYYZZ (and its m = 30 sibling with Z³) the pair (y, z) is never irreducible
  (proved): if ⟨ρ(y), ρ(z)⟩ were irreducible, the central element ρ(y)² = ρ(z)⁵ would be ±I, so ρ(y)² = −I (ρ(y) = ±I
  would make the pair abelian); then r₁ = x²y⁻²x⁻¹y⁻² gives ρ(x)² ρ(x)⁻¹ = I, i.e. ρ(x) = I, and r₃ gives
  ρ(y)⁷ρ(z)² = I, i.e. ρ(y) = −ρ(z)⁻², so ρ(y), ρ(z) commute — a contradiction. This is why the three-generator
  mode must try every pair (the (y, z) variety is empty, the (x, y) and (x, z) varieties are not), and why a
  torus-relation search on (y, z) cannot succeed for these two orbits.

### 1.4 Consequence: D3 and M3 to m = 30 (proved modulo Rounds 47–52 and Zieschang)

**Theorem (D3, M3 for m ≤ 30).** Every non-separable genus-3 S³ orbit with m ≤ 30 has a minimal representative with
a diagram that has a wave or a Lemma D curve (D3), and reaches the basis through S³ orbits of strictly decreasing m by
≤ 2-conjugate steps (M3).

*Proof.* Round 52 §2.6 proves this for every orbit except the 13 above, using that every certified D_FAIL orbit has a
non-trivial group (hence is not S³). §1.2 certifies the 13. M3 follows from D3 by induction on m (Round 49). ∎

### 1.5 Completeness of the method for D_FAIL orbits (proved, modulo external theorems)

**Proposition Z.** Let ⟨x, y, z | R⟩ be the reading of a genus-3 Heegaard diagram of a closed 3-manifold M with
exponent determinant ±1 (so M is an integral homology sphere), G = π₁(M). Then G ≠ 1 iff G has an absolutely
irreducible representation into SL(2, F_q) for a set of primes q of positive density; such a representation is an
F_q-point (κ ≠ 0) of the variety computed by `round53_thick_fqvar.py` (for a suitable pair in three-generator mode).

*Proof.* If G = 1 there is nothing to show. If G ≠ 1 then M ≠ S³ (Perelman, external), so by Zentner's theorem
(external: R. Zentner, *Integer homology 3-spheres admit irreducible representations in SL(2,ℂ)*, Duke Math. J. 167
(2018) 1643–1712, arXiv:1605.08530) G has an irreducible ρ: G → SL(2, ℂ). The irreducible characters form a non-empty
quasi-affine variety defined over ℚ, so it has a point over a number field K, with traces (in particular κ ≠ 0) in
O_K[1/N] for some N. For every prime 𝔭 of K of degree 1 not dividing N·κ (a set of rational primes q of positive
density, Chebotarev, external) the reduction is an F_q-point with κ ≠ 0; over a finite field an absolutely
irreducible character is realised by a representation over F_q (the Brauer group of a finite field is trivial),
which is absolutely irreducible, hence non-trivial in PSL(2, q). In three-generator mode some pair is irreducible
unless the three pairwise common eigenlines are distinct; that case is not covered by the normal form (a gap in the
algorithm, not in the statement). ∎

So, for the D3 programme, *non-triviality of a D_FAIL orbit is always certifiable by a PSL(2, q) image* — the 13 were
not special, only outside the searched ranges. Conversely, an orbit whose irreducible character variety is empty over
ℂ is S³ (Zentner + Perelman); emptiness modulo one large prime (vdim 0 over F₃₂₀₀₃) is only a heuristic for that (bad
primes exist), but it is a fast and so far exact S³ detector (§3).

## 2. m = 31 (decisive question 2)

### 2.1 Enumeration (computed)

`dm52 --dmenum 31 31 L31s1 --timelimit 4500` ran in **one segment** (3,342 s wall, 3,081 s in the enumeration loop;
under the 90-minute cap, so the planned split was not needed): 1,261 skeleta (COMPLETE 0 → 1261), 533,632,563 traces,
76,516,365 three-curve arc systems, 2,702,993 with exponent determinant ±1; dual classes: loop 2,250,089, cut vertex
89,932, disconnected 0, reducing cut 334,892, **DM 28,080 traces = 9,477 distinct DM diagrams (= 9,477 DM readings) in
5,235 orbits**; HOT-wave test: 0 waves. **Second check:** `round51_thick_dmcheck.py --cols 3,4` (independent Python
re-tracing of every stored witness, own Whitehead test) — **9,477 / 9,477 DM** (24 s).

Growth (Round 52 for m = 29, 30): DM diagrams 4,853 / 4,281 / **9,477**; orbits 2,792 / 2,437 / **5,235**; traces
265 M / 378 M / 534 M; time 959 s / 2,029 s / 3,342 s. m = 31 has more than twice as many DM diagrams as m = 30, which
had fewer than m = 29: the counts alternate (computed; compare the odd-m pattern of the S³ orbits in §3). Extrapolating, m = 32 needs ≈ 750 M traces,
≈ 5,000–6,000 s, i.e. **two** resumable segments; it was not started (budget).

### 2.2 Filter and D-test (computed)

`dm52 --dmfilter`: **2,665 CAND, 2,570 PRE_D_OK**, 0 level-set overflows. `dm52 --dtest --list` on the 2,665 CAND
orbits (535 s): **all 2,665 are D_FAIL** — as at every length since m = 27, a CAND orbit is always D_FAIL. Second check:
`round51_thick_dmcheck.py --cols 2,3` on all 4,252 diagrams listed for the level sets of the CAND orbits: **4,252 / 4,252
DM**. Consistency with Corollary US″ (computed, `round52_thick_shapes.py --cap 3000`, 7 s): no member of any of the
2,665 D_FAIL orbits has a one-letter relator, a generator occurring exactly twice in two relators, or a forced loop
(U / S / L: 0 / 0 / 0), as at m ≤ 30 (Round 52); 123 of them have a member with a relator of length 2 (S2).

### 2.3 Certification of the 2,665 D_FAIL orbits (computed)

| step | input | certified | groups |
|---|---|---|---|
| `pslq 61 11 --trace` (searches PSL(2,p), p ≤ 61, tight rows p ≤ 11) | 2,665 | **2,464** | PSL(2,p) for p = 5 (1,041), 7 (412), 11 (288), 13 (198), 17 (193), 19 (90), 23 (73), 29 (49), 31 (42), 37 (56), 41 (6), 59 (10), 61 (6) |
| `round53_thick_fqvar.py --scan 13 600 60 90` (two-generator F_q-points) | 201 (42 non-tight, 159 tight) | **42** (all non-tight ones) | PSL(2,q), q = 71, 73, 79, 89, 97, 101, 139, 149, 239, 571 |
| `round53_thick_fqvar.py --scan3 13 200 60 xy,xz,yz T` (three-generator F_q-points, tight orbits; per-orbit limit T = 240 s, then 60 s) | 159 | **126** | PSL(2,13) 70, PSL(2,17) 28, PSL(2,19) 16, PSL(2,23) 1, PSL(2,29) 7, PSL(2,31) 1, PSL(2,101) 1, PSL(2,167) 2 |
| total | 2,665 | **2,632** | |

All certificates are in `certificates/round53_thick_nontrivial_m31.json`; **check:**
`python3 -I -B experiments/round48_thick_permcheck.py certificates/round53_thick_nontrivial_m31.json` →
2,632 / 2,632 OK (an independent checker: it recomputes every relator as a permutation product). Second
check of all 168 F_q-point certificates with GAP 4.12 (own script from the JSON: every relator is the identity,
the image is transitive of order exactly q(q² − 1)/2, so the group maps onto PSL(2, q)): 168 / 168 pass. The
33 uncertified orbits (all tight) are listed in `results/round53_thick_m31.txt`. The three-generator scan was
budget-limited (first run 240 s per orbit, stopped after 5 orbits (all certified); second run 60 s per orbit, total cap 2,820 s: 135 of the remaining 154 orbits attempted, 117 certified; third run (60 s per orbit, cap 330 s) on the 19 orbits the second run did not reach: 7 attempted, 4 certified); a "NONE q<=200" line of `--scan3` means only that no point was found before the
per-orbit time limit, not that none exists for q ≤ 200.

### 2.4 Status of D3 at m = 31

**Proved modulo Rounds 47–52 and Zieschang + computed:** D3 holds for every non-separable genus-3 S³ orbit with
m = 31 **except possibly** at the 33 uncertified tight D_FAIL orbits. Each of those is D_FAIL, so if its group
were trivial it would be the first counterexample to D3 (and would have to be reported with a Todd–Coxeter proof);
by Proposition Z (§1.5) each non-trivial one has an F_q-point certificate for a positive density of primes (unless
all its generator pairs are reducible). Finishing them needs longer `--scan3` runs (121 of the 142 tight orbits
attempted with a 60 s limit were certified within it) and, for some, points over F_{q²} (§6, lead 2). **Open** until then; no
verdict of any kind (not even the heuristic classifier) was computed for these orbits. M3 at m = 31 is conditional
on the same orbits.

## 3. S³ orbits next to D_FAIL (decisive question 3)

### 3.1 A character-variety S³ classifier (computed; heuristic as a classifier, rigorous in each certified case)

`round53_thick_fqvar.py --classify 32003 T` reports, per orbit, whether the irreducible SL(2) variety over F₃₂₀₀₃ is
empty (EMPTY) or not (NONEMPTY). By Proposition Z an S³ orbit has an empty variety over ℂ and a non-S³ orbit a
non-empty one; modulo a single prime this is a heuristic (a bad prime can kill or create points), so every verdict
below is backed by a rigorous decision where one is stated (Tietze / Todd–Coxeter for S³, a permutation certificate
for non-S³).

### 3.2 The PRE_D_OK orbits of m = 27, 28 left undecided by Round 52 (114 orbits)

All 114 are NONEMPTY (`--classify 32003 60`). The F_q-point scan certifies **83** of them (computed; certificates in
`certificates/round53_thick_nontrivial_pre.json`, permcheck OK): all **78 two-generator orbits** by `--scan`
(PSL(2,q), q = 37–139; PSL(2,37) for 28 of them) and **5 of the 36 tight ones** by `--scan3` (PSL(2,13), PSL(2,17) ×3,
PSL(2,19)) before that scan was stopped to free the CPU for m = 31; `pslq 61 11 --trace` finds nothing for the other 31
(it searches tight rows only for p ≤ 11). So 83 are certified not S³, and the 31 others (tight, 10 at m = 27, 21 at
m = 28) are not S³ only heuristically. **The S³ orbits with DM diagrams at m = 27, 28 are Round 52's 17 (all m = 27),
plus at most 31 more** (heuristically none).

### 3.3 The PRE_D_OK orbits of m = 29, 30 (1,377 + 959 = 2,336 orbits)

Pipeline (computed, `experiments/round53_thick_runs.sh` §3): `pslq 13 7 --trace` (1,635 have a PSL(2, p ≤ 13) image:
PSL(2,5) 679, PSL(2,7) 442, PSL(2,11) 238, PSL(2,13) 276); Tietze elimination (`round52_thick_trivial.py`) on the other
701: **16 TRIVIAL (all m = 29)**, 685 stuck; character-variety classifier on the 685: **1 EMPTY, 684 NONEMPTY**. The
EMPTY one, (x, y³z⁻⁵, xy⁻⁷z¹²) (also m = 29), is trivial (proved: with c = y³ = z⁵ central in ⟨y, z⟩, y⁷ = c²y and
z¹² = c²z², so y = z², then c = z⁶ = cz, z = 1, y = 1; GAP Todd–Coxeter: index 1). Todd–Coxeter confirms index 1 for
all 16 + 1. `pslq 31 11 --trace` certifies 436 of the 684 NONEMPTY orbits (PSL(2,17) 241, PSL(2,19) 53, PSL(2,29) 46,
PSL(2,23) 41, PSL(2,11) 32, PSL(2,31) 23: not S³); `pslq 61 11 --trace` on the remaining 248 (173 two-generator,
75 tight) certifies 117 more (PSL(2,37) 43, PSL(2,43) 38, PSL(2,41) 11, PSL(2,53) 7, PSL(2,59) 7, PSL(2,61) 6,
PSL(2,47) 5). **131 orbits (64 at m = 29, 67 at m = 30) remain without a certificate** and are not S³ only
heuristically (NONEMPTY). So there are **17 S³ orbits with DM diagrams at m = 29 and none at m = 30** (modulo those
131 heuristic verdicts), all D_OK (PRE_D_OK by the filter), consistent with D3. Together with Round 52 (17 at m = 27,
none at m = 28), Round 51 (m = 11, 13, 15, 15, 15), the family R_k (m = 2k + 3) and m = 31 (§3.5: at least 25):
**every S³ orbit with a DM diagram found so far has odd m** (64 orbits; computed, no explanation known; the DM
diagram counts of m = 29, 30, 31 alternate too, §2.1).

| | orbit key | m | level set (dm52) | DM diagrams (Round 52 table) | features of some member (U S L S2) | `--dtest --list`: diagrams |
|---|---|---|---|---|---|---|
| 1 | x,xY,xZZZZZZxZZZZZZyzzzzzzzzzzz | 29 | 1014 | 8 | U S L S2 | 8210: 7559 wave, 603 bond, 48 DM |
| 2 | x,xY,xzXZYzxZxzXZYZXzxZxzYZXzxZ | 29 | 51 | 2 | U L S2 | 82: 78 wave, 0 bond, 4 DM |
| 3 | x,xY,xzxZZZxzzzzxZZZxzzzzxZZZyz | 29 | 351 | 2 | U S L S2 | 941: 937 wave, 0 bond, 4 DM |
| 4 | x,xY,xzxZxzxZxzxZxzxZyzxZyZxzyZ | 29 | 20 | 2 | U L S2 | 26: 22 wave, 0 bond, 4 DM |
| 5 | x,xY,xzxZxzxZyzxZyzxZyZxzyZxzyZ | 29 | 20 | 2 | U L S2 | 25: 21 wave, 0 bond, 4 DM |
| 6 | x,xY,xzzXZZZXZZZXzzxZZxzzzzzyZZ | 29 | 651 | 2 | U S L S2 | 3089: 3007 wave, 76 bond, 6 DM |
| 7 | x,xYYYZ,xyzxyZxzxyZxzzyZxzxyZxz | 29 | 16 | 1 | U L S2 | 16: 15 wave, 0 bond, 1 DM |
| 8 | x,yZ,xYYYYYYYYYYYYYzzzzzzzzzzzz | 29 | 169 | 2 | U S S2 | 558: 557 wave, 0 bond, 1 DM |
| 9 | x,yZ,xYYYYZYYYYZYzzyyyzzyyyzzYZ | 29 | 601 | 3 | U S L S2 | not run (time) |
| 10 | x,yZ,xYYYYzyZZyzyZZyzyZZyzyZZyz | 29 | 169 | 2 | U S L S2 | not run (time) |
| 11 | x,yZ,xYYYYzyyyZZZZyyyzYYYYzyyyz | 29 | 169 | 2 | U S L S2 | not run (time) |
| 12 | x,yZ,xYYYZZyzyZZyzyZZyzyZZyzyZZ | 29 | 169 | 2 | U S L S2 | not run (time) |
| 13 | x,yZ,xYYYzzYYzzYYzzYYYzzzYYYzzz | 29 | 169 | 4 | U S S2 | not run (time) |
| 14 | x,yZZZ,xYYYYYYzzzzzzzzzzzzzzzzz | 29 | 144 | 2 | U S S2 | not run (time) |
| 15 | xY,xYYYYYYZ,xxxxxyXzxxxxzyxxxxz | 29 | 19 | 1 | S2 | 33: 32 wave, 0 bond, 1 DM |
| 16 | xY,xxYYYxxZ,xxxYZyyXXyyZYxxxYZY | 29 | 12 | 2 | S2 | 20: 16 wave, 0 bond, 4 DM |
| 17 | x,yyyZZZZZ,xYYYYYYYzzzzzzzzzzzz | 29 | 100 | 2 | U S S2 | not run (time) |

Every one of these 17 orbits, like the 17 of m = 27 and the 5 of m ≤ 16, has a level-set member with a relator of
length 2 (feature S2 of `round52_thick_shapes.py`), and all but two (rows 15, 16) have a member with a one-letter
relator, so D3 holds there by Corollary US (Round 51). `--dtest --list` was run on rows 1–8, 15, 16 (the large level
sets of rows 9–14, 17 were stopped for time): non-DM diagrams outnumber DM ones by 15 : 1 to 400 : 1.

**Non-DM members (the plan's count).** In all 16 S³ orbits with a `--dtest --list` run (rows 1–8 above, S₁₇, S₂₉ᵃ,
S₂₉ᵇ and the five m = 31 escapers of §3.5) *every* level-set member (up to signed permutation) has a diagram, and
exactly one member — two in row 1 — has a DM diagram; all other members are non-DM, almost all with wave diagrams
only. Counts (non-DM members / level set): row 1 1,012 / 1,014 (958 all-wave), row 2 50 / 51, row 3 350 / 351, rows 4,
5 19 / 20, row 6 650 / 651 (641 all-wave), row 7 15 / 16, row 8 168 / 169; S₁₇ 19 / 20, S₂₉ᵃ 18 / 19, S₂₉ᵇ 11 / 12;
m = 31 escapers 24 / 25, 10 / 11, 20 / 21, 7 / 8, 15 / 16 (computed; `results/round53_thick_s3.txt`, last section).
So the DM diagrams of an S³ orbit sit on one (or two) readings of an otherwise wave-dominated level set.

### 3.4 Two more orbits escaping Lemmas U, S, T, and a reading-level Lemma S (computed)

Besides S₁₇ (m = 27), two m = 29 S³ orbits have no level-set member with a one-letter relator, a twice-occurring
generator (Lemma S) or a forced loop (Lemma T):

* **S₂₉ᵃ = (xY, xY⁶Z, x⁵yXzx⁴zyx⁴z)** — level set 34 (19 up to signed permutation), `--dtest --list`: 33 diagrams,
  **32 wave, 1 DM** (reading (Yx, Y⁶Z, x⁴yzx⁵zyx⁵zx), dual (z¹⁵x, XzY⁶z, z²Yz)). It is the next member of S₁₇'s
  pattern (S₁₇: 32 diagrams, 31 wave, 1 DM).
* **S₂₉ᵇ = (xY, x²Y³x²Z, x³YZy²X²y²ZYx³YZY)** — level set 21 (12 up to signed permutation), 20 diagrams,
  **16 wave, 4 DM** (one DM reading (Yx, x²Y³x²yZy, x³Zy³X²y³Zx³Z) with four diagrams).

Knots of the DM diagrams (Fox calculus, `round51_thick_knots.py`; one non-trivial knot each, K₁; factorisation by
sympy): S₂₉ᵃ: Δ = Φ₁₀Φ₂₀Φ₄₀Φ₈₀ (degree 60), the Alexander polynomial of T(5,16) (match heuristic); S₂₉ᵇ: Δ = 1 − t − t² + t⁴
− t⁵ + t⁶ − t⁷ + t⁸ − t¹⁰ − t¹¹ + t¹², irreducible and not cyclotomic, so **not a torus knot** (proved from Δ); S₁₇:
Φ₆ · (irreducible of degree 42), as in Round 52. In all three the reading of the DM diagram has a generator occurring
once in another relator, so the knot has tunnel number ≤ 1 (Round 52 §4.2).

**Level neighbours of the DM readings (`experiments/round53_thick_levelnbr.py`).** For each DM reading R₀ the script
applies all Whitehead automorphisms, keeps the length-preserving ones, and looks the images up (up to signed
permutation) among the listed level-set members:

| orbit | DM reading R₀ | level neighbours (up to signed permutation) | their diagrams |
|---|---|---|---|
| S₁₇ | Yx, Y⁵Z, x³yzx⁵zx⁵zyx | 2 (z → x⁻¹z, z → y⁻¹z type: `x:Z`, `y:Z`) | 1 + 1, **all wave** |
| S₂₉ᵃ | Yx, Y⁶Z, x⁴yzx⁵zyx⁵zx | 2 (`x:Z`, `y:Z`) | 1 + 1, **all wave** |
| S₂₉ᵇ | Yx, x²Y³x²yZy, x³Zy³X²y³Zx³Z | 2 (`x:z`, `y:z`) | 2 + 2, **all wave** |

So at the reading level the answer to the plan's question is **yes** in all three cases: every level Whitehead move
of the DM reading — they are the slides of α_z over α_x or α_y, the two α-curves joined by the length-2 relator
(β₁ meets each of them once) — leads to a reading all of whose diagrams have a wave. Whether that Whitehead move is
realised by a handle slide *of the DM diagram itself* (the diagram-level Lemma S) is **open**; if it is, the slid
diagram has a wave because every diagram of the neighbour reading has one (`--list` enumerates all of them,
Zieschang).

The same test on rows 1–8 of the table (72 DM diagrams, 9 distinct DM readings): every DM reading has a level
neighbour without DM diagrams — for 6 of them a neighbour with only wave diagrams, for 3 (two in row 1, one in
row 6: the two orbits with bond diagrams) only neighbours whose diagrams have waves or reducing bonds (Lemma D
curves). So in all 11 S³ orbits tested, **each of the
12 distinct DM readings is one level Whitehead move away from a reading none of whose diagrams is DM**
(`results/round53_thick_s3.txt`).

The five m = 31 orbits that escape Lemmas U, S, T (§3.5) behave the same way: each has one DM reading, with exactly
two level neighbours, both with wave diagrams only. In total **17 distinct DM readings in 16 S³ orbits** were tested,
and every one is a single level Whitehead move away from a reading that has diagrams and none of them DM.

**Conjecture S₂ (reading-level Lemma S; conjectured).** If a non-separable genus-3 S³ orbit has a DM diagram, then
(a) some level-set member has a relator of length ≤ 2, and (b) every DM reading of the orbit has a level Whitehead
neighbour that has a diagram and no DM diagram. (Evidence: (a) holds for all 64 S³ orbits with DM diagrams known,
m ≤ 31, but only for 123 of the 2,665 D_FAIL orbits of m = 31 — whose level sets are much smaller, so this contrast
is weak evidence that (a) is specific to S³; (b) holds for the 17 DM readings of the 16 orbits tested.) Part (b) implies D3 at the orbit (the neighbour is a
minimal representative with a non-DM diagram, so the orbit is not D_FAIL), so a proof of (b) from the structure of a
DM S³ diagram — for instance by realising the level move as a handle slide of the DM diagram (the diagram-level Lemma S) and showing
that the slid diagram has a wave or a reducing bond — would prove D3∞. Neither part is proved.

### 3.5 S³ orbits at m = 31 (computed; census incomplete)

The same pipeline on the 2,570 PRE_D_OK orbits of m = 31 (`experiments/round53_thick_runs.sh`, section 3.5): `pslq 13 7
--trace` gives a PSL(2, p ≤ 13) image for 1,831 (PSL(2,5) 882, PSL(2,7) 445, PSL(2,11) 262, PSL(2,13) 242); Tietze
elimination (`round52_thick_trivial.py`) on the other 739: **25 TRIVIAL**, 714 stuck (these were not classified:
budget). Second checks: GAP Todd–Coxeter (`CosetTableFromGensAndRels`, ≤ 2·10⁶ cosets) gives **index 1 for all 25**,
and the character-variety classifier gives **EMPTY for all 25** (and for all 17 S³ orbits of m = 29). So **m = 31 has
at least 25 S³ orbits with DM diagrams** (all PRE_D_OK, hence D_OK: consistent with D3).

Shapes (`round52_thick_shapes.py`): all 25 have a level-set member with a relator of length 2 (S2); 20 have a member
with a one-letter relator (U; D3 by Corollary US); **five escape Lemmas U, S and T**:

| orbit key | level set (shapes / dm52) | `--dtest --list` | DM reading (all DM diagrams of the orbit) | level neighbours of the DM reading |
|---|---|---|---|---|
| xY,xYYYYYYZ,xxxxxyXzxxxxxzxxxxxzy | 45 / 25 | 46: 45 wave, 1 DM | Yx,YYYYYYZ,xxxxyzxxxxxxzxxxxxxzyx | 2 (`x:Z`, `y:Z`), 1 + 1 diagrams, all wave |
| xY,xYYYYZ,xxxyXzxxxyXzxxzyxxzyxxz | 19 / 11 | 13: 12 wave, 1 DM | Yx,YYYYZ,xxyzxxxyzxxxzyxxxzyxxxzx | 2 (`x:Z`, `y:Z`), 1 + 1, all wave |
| xY,xYYYZ,xxxxYXzxxxxYYYYxxxzYxxxz | 36 / 21 | 44: 40 wave, 4 DM | Yx,YYYxxxxZxxxx,YXXXXzYYYYzXXXXYz | 2 (`x:z`, `y:z`), 2 + 2, all wave |
| xY,xYYYZxYYYZxYYZ,xxyXzxzxxzxzyxz | 13 / 8 | 8: 7 wave, 1 DM | Yx,YYYZYYYZYYZ,xyzxxzxxxzxxzyxxzx | 2 (`x:Z`, `y:Z`), 1 + 1, all wave |
| xY,xxYYYYYZXXZXXZ,xxxyXXzyxxxYYYY | 28 / 16 | 30: 26 wave, 4 DM | Yx,YYYYYZXXXXZXXXXZ,xyzyxxxYYYYxx | 2 (`x:Z`, `y:Z`), 2 + 2, all wave |

(`dm52 --dtest --list` 49 s for all five; `round53_thick_levelnbr.py` < 1 s; data in `results/round53_thick_s3.txt`.)
Again the DM diagrams are outnumbered by the wave diagrams of the same orbit (6.5 : 1 to 45 : 1), and each DM reading has the
length-2 relator Yx and is one level Whitehead move (of the `x:Z` / `y:Z` type of §3.4) away from readings with only
wave diagrams. The first row
resembles S₁₇ (m = 27) and S₂₉ᵃ (m = 29).

Knots of the five DM diagrams (`round51_thick_knots.py`; factorisation by sympy; `round52_thick_knotid.py --match`):
one non-trivial knot each, K₁ (meridian Yx). Row 1: Δ irreducible of degree 70 and not cyclotomic, so **not a torus
knot** (proved from Δ; unlike S₂₉ᵃ, whose Δ is that of T(5,16)); row 2: Δ = Φ₆Φ₁₂Φ₂₄Φ₄₈ = Δ(T(3,16)) (match
heuristic); row 3: Δ = Φ₆Φ₁₀Φ₁₂Φ₂₀Φ₃₀Φ₆₀ = Δ(T(4,15)) (heuristic); row 4: irreducible, non-cyclotomic, degree 58 —
not a torus knot; row 5: (degree 12)·(degree 14), non-cyclotomic — not a torus knot. In rows 1, 2, 3, 5 another
relator contains a generator exactly once, so K₁ has tunnel number ≤ 1 (Round 52 §4.2, proved). **In row 4 (DM
reading Yx, Y³ZY³ZY²Z, xyzx²zx³zx²zyx²zx) neither of the other two relators contains a generator exactly once**: among
the DM S³ diagrams whose knots have been computed (Rounds 51–53) this is the first whose non-trivial knot has no
*visible* tunnel-number-one structure (the plan's
question "does every DM S³ diagram carry a tunnel-number-one knot?" is open for it; its tunnel number was not
determined — SnapPy was not used, since downloaded code may not be run here).

## 4. Lean: kernel-checked non-triviality of the 13 (Lean)

`lean/ACResearch/Round53/ThickCert.lean` (58 KB, generated by `experiments/round53_thick_leangen.py` from
`certificates/round53_thick_nontrivial_open13.json`; the repository file is byte-identical to the generator output).
For each of the 13 orbits (namespace `oK`, K = 1…13; the doc comment of each namespace names the orbit, m and q):

* `px py pz : Equiv.Perm (Fin (q+1))` — the PSL(2, q) permutations of the certificate as explicit tables (`toFun` = the
  inverse table, `invFun` = the table, `left_inv`/`right_inv` by `decide +kernel`), so the homomorphism
  `FreeGroup.lift ![px, py, pz]` sends g ↦ P_g⁻¹ (the right action turned into a left action);
* `lift_r1`, `lift_r2`, `lift_r3 : FreeGroup.lift f rᵢ = 1` (`simp only [map_mul, map_inv, FreeGroup.lift_apply_of]`,
  then `ext i; revert i; decide +kernel`), `rels_ok`;
* `gen_ne_one : PresentedGroup.of (rels := rels) 0 ≠ 1` (apply `PresentedGroup.toGroup rels_ok`; the image of x moves a
  point);
* **`theorem ACResearch.Round53.ThickCert.oK.nontrivial : Nontrivial (PresentedGroup rels)`** where `rels` is the set of
  the three relators of the orbit's minimal representative (as words in `FreeGroup (Fin 3)`, 0 = x, 1 = y, 2 = z).

No `sorry`, no `native_decide`; `set_option maxRecDepth 200000` (tables up to 224 points). Command:
`export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round53/ThickCert.lean` — exit 0, no
warnings, ≈ 3 min; `#print axioms` for all 13 `nontrivial` theorems: **[propext, Classical.choice, Quot.sound]**.
The file imports only Mathlib. What Lean checks is exactly "the presented group of these three words is non-trivial";
the link from the words to the orbits (enumeration, DM, D_FAIL) is computed, not formalised.

## 5. Assessment

* **The 13 were not hard, only outside the searched ranges.** All 13 groups map onto PSL(2, q) with q between 13 and
  223. The search-based chain missed them because tight rows were searched only for p ≤ 11 and the large primes only
  when a torus relator was present. Computing the F_q-points of the character variety (a Gröbner basis over F_q per
  prime, ≈ 1 s for two generators, several seconds for three) replaces the search; by Zentner's theorem
  (Proposition Z) a certificate of this kind exists for every D_FAIL orbit whose group is non-trivial (the scan finds
  it unless all three generator pairs are reducible, §1.5). So the D3 programme now has a non-triviality test that is
  complete in principle, and the cost of D3 at length m is the enumeration plus a per-orbit scan.
* **D3∞ survives to m = 30 without exceptions, and at m = 31 all but 33 of the 2,665 D_FAIL orbits are
  certified non-S³ (§2).** D_FAIL orbits per length: 829, 816, 1,415, 1,478, 2,665 (m = 27–31). The cost per length is
  now the enumeration (≈ 1 h at m = 31) plus a three-generator scan for each tight D_FAIL orbit left after `pslq`
  (≤ 1 min for 121 of the 142 attempted with that limit; some need more, or extension fields).
* **The S³ side keeps the same shape.** The 59 S³ orbits with DM diagrams found at m = 27–31 (17 + 0 + 17 + 0 + ≥ 25)
  and the 5 with m ≤ 16 all have a level-set member with a relator of length 2, and all but eight have a member with a
  one-letter relator (Lemma U). The eight exceptions (S₁₇, S₂₉ᵃ, S₂₉ᵇ and five at m = 31) are explained at the reading
  level by one level Whitehead move (one of z ↦ x⁻¹z, y⁻¹z, zx, zy: z moved over the two generators of the
  length-2 relator), whose image has only wave diagrams. This is the most concrete handle on D3∞ so far: a proof of
  Conjecture S₂ plus the diagram-level realisation of the move would give D3 for every S³ orbit with a DM diagram,
  i.e. D3∞.
* **No disproof.** Nothing here touches the AC candidates directly; the thickenability route (Lackenby, Theorem 1.3)
  continues to require an S³ orbit at which D3 fails; none exists for m ≤ 30, and at m = 31 only the 33
  uncertified tight D_FAIL orbits are open (no verdict of any kind was computed for them in this round).

## 6. Leads for Round 54

1. **Diagram-level Lemma S (Conjecture S₂).** Implement α-handle slides on `dm52`'s diagram encoding (pairs/rot/t)
   and check whether the level Whitehead move of §3.4 is realised by a slide of the DM diagram in S₁₇, S₂₉ᵃ, S₂₉ᵇ and
   the R_k family; then try to prove: if a genus-3 S³ diagram is DM and its reading has a relator of length 2, sliding
   the third α-curve over one of the two α-curves met once by that β-curve produces a wave. Together with "an S³ orbit
   with a DM diagram has a member with a length-2 relator" (64 / 64 so far), this would prove D3∞.
2. **Finish m = 31, then m = 32, 33 with the complete chain.** First the 33 tight D_FAIL orbits of m = 31
   (`--scan3`; list in `results/round53_thick_m31.txt`). Some have no F_q-point for any q ≤ 151 although their
   variety is non-empty (e.g. xY⁴xZyZ, xYzXYxZxZ, x³zx²zx²zx²z: vdim 84); for these, add F_{q²}-points (images in
   PSL(2, q²) on q² + 1 points, from irreducible factors of degree 2 of the eliminant over F_q), which `fqvar` does
   not do yet. The enumeration is the expensive step (m = 31: 3,342 s; m = 32 ≈ 1.5–2×): run m = 32 in two resumable
   segments (`--from`), then `pslq 61` + `round53_thick_fqvar.py` (at m = 31 these certified 2,506 of the 2,665 D_FAIL
   orbits in 10 minutes; the tight ones are the bottleneck). Also finish the 31 + 131 uncertified PRE_D_OK orbits of m = 27–30 and the
   714 stuck ones of m = 31 with the F_q-point scan, so that the S³ census next to D_FAIL is rigorous at every length.
3. **Use the classifier upstream.** The EMPTY / NONEMPTY verdict over F₃₂₀₀₃ costs ≈ 1 s and has been exact on all
   692 decided cases (42 S³ orbits EMPTY, 649 certified non-trivial orbits NONEMPTY, 1 EMPTY orbit proved trivial); a rigorous version (Gröbner basis over ℚ, or a certificate of emptiness mod several primes plus
   bounds) would turn "S³ iff empty irreducible character variety" (Zentner + Perelman) into an S³ decision procedure
   for genus-3 readings, independent of Tietze luck — useful both for D3∞ and for recognising S³ orbits among walk
   states of the AC candidates' stabilised presentations.

## 7. Files and reproduction

All commands: `experiments/round53_thick_runs.sh` (heavy steps under `nice -n 10`, `ulimit -v 3000000`, one at a time).

* `experiments/round53_thick_fqvar.py` — F_q-points of SL(2) character varieties via Singular (two-generator trace
  ideal and three-generator representation variety; `--classify`, `--scan`, `--scan3`, `--probe`, `--probe3`,
  `--points`, `--cert`); certificates in the permcheck format.
* `experiments/round53_thick_leangen.py` — generates the Lean file from a certificate JSON.
* `experiments/round53_thick_levelnbr.py` — level Whitehead neighbours of DM readings, with the diagram verdicts.
* `experiments/round53_thick_runs.sh` — reproduction script.
* `certificates/round53_thick_nontrivial_open13.json` (13; permcheck 13/13, with Round 52's file 2,893/2,893),
  `certificates/round53_thick_nontrivial_m31.json` (2,632; permcheck 2,632/2,632),
  `certificates/round53_thick_nontrivial_pre.json` (636 PRE_D_OK orbits of m = 27–30; permcheck 636/636).
* `results/round53_thick_open13.txt` (the 13: variety data, groups, GAP check), `results/round53_thick_m31.txt`
  (m = 31 summary and the uncertified list), `results/round53_thick_dfail_m31.tsv.gz` (2,665 D_FAIL orbits with method
  and group), `results/round53_thick_dm_m31.tsv.gz` (9,477 DM diagrams with witnesses),
  `results/round53_thick_dmorb_m31.tsv.gz` (5,235 orbits with filter / D-test verdicts), `results/round53_thick_s3.txt`
  (all S³-census data of §3).
* `lean/ACResearch/Round53/ThickCert.lean` (§4).

Independent second checks used: `round48_thick_permcheck.py` (every certificate), GAP 4.12 (relators and image orders
of the 13; Todd–Coxeter for the 42 S³ orbits), Lean kernel (the 13), `round51_thick_dmcheck.py` (every m = 31 DM
witness and every listed CAND diagram), hand proof (the EMPTY orbit of §3.3).
