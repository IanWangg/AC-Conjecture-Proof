# Round 40, track `en`: the E(n) family uniformly in n, C1 in PGL(4), levels

**No disproof is claimed.** Nothing in this report proves that a balanced presentation of the trivial group is not
AC-trivial. Every finite search below is a bound, not a finiteness statement.

Labels: **Lean** (theorem name), **proved** (argument written here), **computed** (exact computation; reproduction
command and a second check named), **conjectured**, **heuristic**, **external** (literature), **open**.

Notation (Round 37–39): E(n) = (xⁿyx^{1−n}y, xyx⁻¹y⁻³x⁻¹y⁻³x⁻¹yxy³) = (R_n, W_E), trivial iff 5 ∤ 2n − 1 (Lean, R39
`E_iff`). R_n = xⁿyx^{1−n}y is a T(2, 2n−1) word, W_E (cyclically xyXYYYXYYYXyxyyy) a T(2,5) word; D is the local
group (order 12, REF list `REFC` of `experiments/round40_en_run.sh`); f₀, f₁ are the frames of the T(2,2n−1) and
T(2,5) torus layers of E(n). The bridge B_n = (r1, r2) with r1 = x^{n−1}yx^{2−n}y³xy³xy⁻¹x⁻¹y⁻³ (length 2n+11)
and r2 = xⁿy²x^{2−n}y³xy³xy⁻¹x⁻¹y⁻² (length 2n+12). σ_n is the n-shift: an x-run of length an + b (−n/2 < b ≤ n/2)
becomes a(n+1) + b; y-runs are fixed.

## 0. Results

| # | Result | Label |
|---|---|---|
| 1 | **The Round 37 E(n) closures were incomplete at the spawn cap.** Rerun with the Round 37 flags, the directed closures reproduce Round 37 exactly (n = 5…12), but they skip 21, 98, 318, 530, 1217, 1552, 1918, 1942 spawns (n = 5…12) whose rewritten relator is longer than 120 letters (`--mcap 120`; not reported in Round 37, the same cap that Round 39 flagged for E562). With the cap raised to 2000 nothing is skipped; nodes become 5147, 3979, 3212, 2839, 2791 (n = 5, 6, 7, 8, ≥ 9; was 5147, 3976, 3191, 2803, 2775/2774), family-test triples 1927 for n ≥ 8 (was 1923); frozen classes, states and end states are unchanged; still no escape, no frame coincidence outside D, no torus partner outside D·{f₀, f₁} | computed (§2.1; second check: the undirected mode gives the identical counts) |
| 2 | **Undirected closures** (`--symbfs --symconnect --descend`, spawn cap 2000) of E(5)…E(17): equal to the directed (cap 2000) closures in every count for n = 5…12; for n = 9…17 always 2791 nodes, 1921 frozen classes, 13715 states, 2120 T(2,·) end states (all in D), 1927 family-test triples, 0 outside D, 0 open or escaping cases. n ≥ 18 is beyond the program's 60-letter word packing | computed (§2.1) |
| 3 | **σ_n on the closures, n = 9…16.** All 1921 frozen classes map literally (1919 by the run rule, x⁵y² fixed, x^{2n−1}y² ↦ x^{2n+1}y²), depth preserved, WL + 2; all 2120 end states map as multisets; 2771 of 2791 nodes map literally, 4 more up to the affine frame (1, −n, 0, −1); the other 16 are T(2,5)-frame re-entry leaves (depth 3, component of x⁵y²) whose start words, E(n)'s relator rewritten in the T(2,5) frame, have a number of periods that grows with n. B_n's relators are frozen classes for n = 9…16 | computed (§2.2; two programs: class dumps with `round38_census_eshift2.py`, signature files with `round40_en_shift.py`) |
| 4 | No cross-family case (frame coincidence or torus partner outside D·{f₀,f₁}) occurs in any closure, so no separation certificate was needed | computed |
| 5 | **Lemma A** (forward moves are the maximal agreement intervals; every interval either contains a start-aligned pair of runs or is the overlap of a single pair of runs) and **Lemma B** (exact length change of the 8 Whitehead automorphisms of F₂ from 2-letter counts; all 8 positive and more than two syllables ⇒ not a torus word, not primitive) | proved (§1.2, §1.3; Lemma B also tested on 72,660 random words, 0 mismatches) |
| 6 | **B_n frozen families for all n.** For every n ≥ 9 (cap 2n+22) and every n ≥ 10 (cap 2n+24) the family of r1 (frozen r1, start r2) has exactly 60 resp. 111 words and the family of r2 exactly 33 resp. 43, all of them specialisations of fixed symbolic words; no B-move is possible; the torus words are exactly R_n and W_E (family of r1) and R_n (family of r2), literally E(n)'s own relators; every other word is strictly Whitehead-minimal with more than two syllables | computed, uniform in n (§1.4: `round40_en_bnsym.py`, every comparison decided for all n ≥ N₀; second check: brute-force balls at n = 9…13, 17, 23, 31 equal the specialised symbolic balls; third: the C++ closure's components of frozen r1, r2 have 60 and 33 states for n = 9…17) |
| 7 | Consequence of 6: at caps 2n+22 and 2n+24 the torus partners of both B_n families are E(n)'s own relators, so their frames are f₀ and f₁, for every n ≥ 7 (n ≥ 9 resp. 10 from 6; n = 7, 8 and n = 9 at cap 2n+24 by brute force, where the n = 9 family of r1 has 112 words) | proved from 6 and the brute-force data (§1.5), under the convention that a torus partner's frame depends only on the torus word |
| 8 | **The run hypothesis of the planned bridge lemma is false at the family-test cap.** At cap 2n+26 = L + 4 the family of r1 has 10n + 166 words (n = 11…30) and contains x-runs of every length 6, …, n − 6; the symbolic engine stops with the reason (W_E has length 16 = cap − |r1| + 1, so a one-letter overlap with the run X^{n−2} of r1 is a move at every offset). Its torus words are still only R_n and W_E (n ≤ 30). (At caps L and L + 2 the bound is also not literally "≤ 4 or ≥ n − 4": constant x-runs of length 5 resp. 6 occur, harmless for σ_n when n ≥ 11 resp. 12.) | computed (§1.6, §1.4) |
| 9 | **C1 in PGL(4): reduction.** Every non-trivial homomorphism from the group of C1 to PGL(4, F) (F any field; in particular every PSL(4,q), PSp(4,q), PSU(4,q) image through its natural projective representation) factors through T1 = ⟨a,c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ with absolutely irreducible image; Scott's bound leaves exactly the types (dim C(a), dim C(c), dim C(ac)) = (4,4,10), (4,6,8), (6,4,8), (4,4,8) | proved (§3.1; uses R35's triangle form and R38 claim 2) |
| 10 | **Type (4,4,10) (hypergeometric: a, c regular, ac a pseudo-reflection or transvection) does not occur in any characteristic, 0 included**: 4200 Levelt pairs in 28 Galois orbits over Q(ζ₆₁₆); in each orbit the 15 entries that must vanish have norms with gcd 1, and none is 0 | computed (§3.2; two independent methods: mpmath norms, and exact norms by modular arithmetic and CRT with a rigorous size bound) |
| 11 | **Types (4,6,8), (6,4,8) in characteristic 0**: every rigid triple of these types that Katz's algorithm builds (one middle convolution from the rank-3 hypergeometric pairs; 67,760 of the 69,300 local data of type (4,6,8), 133,980 of the 138,600 of type (6,4,8)) has (c⁻⁴a²)² far from scalar (relative defect ≥ 0.50 resp. ≥ 0.34); the remaining 1,540 resp. 4,620 local data are degenerate for both reductions (an eigenvalue coincidence) and are not decided. Characteristic ℓ > 0 for these types, and type (4,4,8) | computed (double precision, char 0 only; no second check) / open |
| 12 | **Levels, H₄**: no relator of a TzGoGo-simplified presentation is a power of the image of q, for the 13 conjugacy classes of subgroups of the solvable quotient H₄/⟨⟨q⁹⟩⟩ (order 972) that contain q̄ (preimages of index ≤ 108), nor for the 5 classes of subgroups of index ≤ 16 with a conjugate containing q. **H₄′**: the 16 classes of subgroups of index ≤ 12 (indices 1, 3, 9 only); for each of x, y, T = y²x²yx and each class with a conjugate containing it (22 pairs) no relator is a power of its image | computed (bounds; §4) |
| 13 | `rsproof.py` generalised (`--rels`, full transversal) with an independent checker that reads the relators from the certificate | computed (tested on an identity of H₄; §4.3) |

## 1. The B_n bridge (decisive question 1)

### 1.1 What was asked, and what is shown

The plan asks for: every closure move commutes with σ_n on words whose x-runs are ≤ 4 or ≥ n − 4 (WL ≤ 2n + 20);
then, with the n = 9–12 data, all frozen families of B_n have torus partners in D·{f₀,f₁}. Shown here:

* The frozen families of B_n are determined **for all n at once** at caps 2n+22 = L (the closure's word bound) and
  2n+24, by a computation whose every step is uniform in n (result 6). Their torus partners are E(n)'s own relators.
* At the family-test cap L + 4 = 2n + 26 the families grow linearly in n and contain x-runs of every length, so the
  run-length formulation of the lemma is false there (result 8). Any proof of σ-stability of the closure at the
  Round 37 bounds has to treat the family test separately (§1.6, lead 1).
* For the whole closure (not only B_n) the σ-equivariance is computed for n = 9…17 (§2) and is not proved.

### 1.2 Lemma A (proved): forward moves as maximal agreement intervals

Let u, W be cyclically reduced cyclic words, U = u⁻¹, V = W^ε (ε = ±1). A forward move multiplies a rotation z of u
by a rotation v of V and reduces cyclically: t = cyc(z·v). Cancellation happens at the two junctions; the letters
cancelled form an interval S on which the periodic words U^∞ and V^∞ agree (for the alignment fixed by the
junction), and S is maximal: the first letters after S (and before S) differ, otherwise more would cancel. Conversely
every maximal agreement interval S with |S| < min(|u|, |W|) is realised by the rotations that put a junction inside S,
and the result is t = (U∖S)⁻¹·(V∖S), cyclically reduced (its two junctions are the letters just after and just
before S, which differ by maximality), of length |u| + |W| − 2|S|. A move with |S| = 0 has length |u| + |W|.

**Case split.** If S contains two consecutive positions p − 1, p where U changes letter, then V changes letter at p
too (the letters agree), so a run of U and a run of V start at p: S contains a *start-aligned* pair of runs.
Otherwise S lies inside one run of U and one run of V, and by maximality S is exactly their overlap (its ends are
the ends of the two runs; if both runs end together the next letters differ, otherwise S would continue).
So the move set is: Case 1, extend maximally to both sides from every start-aligned pair of runs with the same letter;
Case 2, the overlaps of every pair of runs with the same letter at every non-start-aligned offset (an end-aligned
offset counts only if the next letters differ). For |t| ≤ C one needs 2|S| ≥ |u| + |W| − C.

B-moves (insertion of q W^{±1} q⁻¹, Round 38 Lemma 1) need a word of length ≤ C − |W| in the ball; the programs
check that none occurs (then the forward-move ball is the undirected ball).

### 1.3 Lemma B (proved): Whitehead length changes

For a ∈ {x, x⁻¹, y, y⁻¹}, b the other generator (B = b⁻¹, A = a⁻¹), and a cyclically reduced cyclic word w with
#c = number of letters c and #(cd) = number of cyclic 2-letter subwords cd:

* φ: b ↦ ba (B ↦ AB): |φ(w)| − |w| = #b + #B − 2#(bA) − 2#(aB);
* ψ: b ↦ a⁻¹b (B ↦ Ba): |ψ(w)| − |w| = #b + #B − 2#(ab) − 2#(BA).

Proof for φ: substitution adds one letter per b or B; an inserted a (after b) cancels iff the next letter is A, an
inserted A (before B) cancels iff the previous letter is a; after such a cancellation the new neighbours are an
original letter and the first letter of the next image, and no image starts with the inverse of b or ends with the
inverse of B, so nothing cascades; the two kinds of cancellation never involve the same inserted letter. ψ is
symmetric. (Also tested: 72,660 random words, 0 mismatches.)

These eight maps are, up to inner automorphisms and letter permutations/inversions, all Whitehead automorphisms of
F₂. **Corollary.** If all eight changes are > 0 and w has more than two syllables, then w is not automorphic to
x^p y^q (p, q ≥ 2) and not primitive. Proof: by Whitehead's theorem w is of minimal length in its orbit, and the
minimal words of an orbit are connected by length-preserving Whitehead moves; from w only permutations/inversions of
letters preserve length, and these keep all eight changes positive and the syllable count; x^p y^q itself is
minimal (all eight changes ≥ min(p, q) > 0), so it would lie in the minimal level of w, which has no 2-syllable word.

### 1.4 The symbolic computation (computed, uniform in n)

`experiments/round40_en_bnsym.py N0 OFF [n ...]`. Words are cyclic sequences of runs (letter, a·n + b). A comparison
of a₁n + b₁ with a₂n + b₂ is accepted only if its sign is the same for every n ≥ N₀ (difference monotone in n and of
the right sign at N₀); otherwise the program stops. Canonical forms: the least rotation of w or w⁻¹ starts at the
first letter of a run of the smallest letter, so it suffices to compare rotations at run starts (symbolic
lexicographic comparison). The move set is Lemma A, Cases 1 and 2 (Case 2 between runs of different growth with a
long enough overlap would give a family of moves parametrised by an offset ∼ n: the program stops; between runs of
equal growth the qualifying offsets are constants, enumerated in [−80, 80] with a check at the ends). Then BFS from the
start word, the B-move check, and the torus test (R_n and W_E literally; every other word must satisfy Lemma B's
corollary with all eight changes > 0 for all n ≥ N₀).

| family | cap | N₀ (smallest that is uniform) | words | B-moves | torus words | other words |
|---|---|---|---|---|---|---|
| frozen r1, start r2 | 2n+22 | 9 | 60 | none | R_n, W_E | 58, strictly Whitehead-minimal, > 2 syllables |
| frozen r2, start r1 | 2n+22 | 9 | 33 | none | R_n | 32, idem |
| frozen r1, start r2 | 2n+24 | 10 | 111 | none | R_n, W_E | 109, idem |
| frozen r2, start r1 | 2n+24 | 10 | 43 | none | R_n | 42, idem |

(N₀ = 9 at cap 2n+24 fails on one comparison, 6 vs 2n − 12; indeed at n = 9 the brute-force family of r1 has 112
words, one more than for every n ≥ 10, with the same two torus words.)

Second check (computed): `experiments/round40_en_bnball.py` enumerates all rotations of u and W^{±1} by brute force
(no run structure); its balls at n = 9, 10, 11, 12, 13, 17, 23, 31 (cap 2n+22) and n = 10, 11, 12, 13, 17, 23, 31
(cap 2n+24) are equal, as sets of canonical words, to the specialised symbolic balls (`results/round40_en_bnsym.txt`).
It also gives the same sizes for all n = 11…30 and σ_n(Ball_n) = Ball_{n+1} from n = 11 resp. 12 on, and for
n = 5…10 at caps 2n+22, 2n+24, 2n+26 the torus words are again exactly R_n and W_E (family of r1) and R_n
(family of r2); B-moves are impossible there except for n ≤ 7 at some caps (`results/round40_en_bnball.txt`).

Third check (computed, a different program): in the C++ closures of §2 (cap L = 2n+22), the component with frozen
r1 has start partner W_E and exactly 60 states, and the component with frozen r2 has start partner R_n and exactly
33 states, both with frame coset (1,−1,0,−1), for every n = 9…17 (`results/round40_en_shift.txt`, part 4).

What this establishes: for all n ≥ 9 (cap 2n+22) and n ≥ 10 (cap 2n+24) the B_n families are the specialisations of
four fixed symbolic sets, and their torus words are R_n and W_E. The symbolic x-runs are n + b with |b| ≤ 3 or
constants ≤ 5 (cap 2n+22) resp. ≤ 6 (cap 2n+24), so σ_n's rule classifies every run correctly and maps the family
at n onto the family at n + 1 for n ≥ 11 resp. 12 (the brute-force check finds the same thresholds). It is a
computer-assisted statement about infinitely many n, resting on Lemma A, Lemma B and the correctness of the program;
the brute-force agreement at eight values of n is the independent check.

### 1.5 Frames of the torus partners (proved from 1.4)

The torus words met in the B_n families are R_n (the T(2,2n−1) relator of E(n)) and W_E (the T(2,5) relator of E(n)),
literally, as cyclic words up to inversion. A torus partner's frame is the class of automorphisms taking the torus
word to its normal form, so these partners have the frames f₀ and f₁ of E(n)'s own torus layers, for every n ≥ 7
at caps 2n+22 and 2n+24 (uniformly for n ≥ 9 resp. 10, by brute force below). This settles the B_n part of the
bridge statement at these caps. At the family-test cap
2n+26 the same holds for 8 ≤ n ≤ 30 (computed; no B-move possible there) and inside the full closure for n ≤ 17
(end states, §2), not for all n.

### 1.6 Why the run hypothesis fails at cap 2n+26 (computed)

The symbolic engine stops at cap 2n+26 (N₀ = 12 and N₀ = 30) with "runs of different growth may overlap in a
family": for u = W_E (length 16) and W = r1, |u| + |r1| − C = 1, so any one-letter overlap is a move, and the one
letter X of W_E⁻¹ overlaps the run X^{n−2} of r1 at n − 2 offsets. The brute-force families have 10n + 166 words
(n = 11…30, from 276 to 466), with x-runs of every length from 6 to n − 6, and are not σ-equivariant. So the
hypothesis "x-runs ≤ 4 or ≥ n − 4" cannot hold for the family test at L + 4; the torus words there are still only
R_n and W_E (n ≤ 30). Two ways forward (lead 1): run the family test at cap L + 2 (where the engine is uniform) and
show this suffices for the closure's purposes, or extend the engine by a second parameter (the offset) so that the
linear families become finitely many symbolic families with a parameter. Evidence for the first (computed): the
undirected closures of E(9), E(13), E(17) with the family test at cap L + 2 give exactly the same outcome as at L + 4
(1927 family-test triples, 0 with g outside D, 0 open or escaping; `results/round40_en_closures.txt`, last block).

## 2. Undirected E(n) closures with the spawn cap raised (decisive question 2)

### 2.1 Runs (computed)

Program: `experiments/round40_en_open.cpp` = `round39_undirected_open.cpp` with one change: a Whitehead-minimal word
longer than the precomputed torus levels (60 letters) gets the exact torus test `torus_info` instead of `exit(3)` (it
happened 0–2 times per run, never a torus word). Script: `experiments/round40_en_run.sh` (Round 37 bounds wl = bwl =
2n+20, L = 2n+22, famtest L+4, hub, re-entry, exact torus families; seeds = orbits within excess 12, from r25orb for
n ≤ 13 and from `experiments/round40_en_seeds.py` for n ≥ 13, identical to r25orb for n = 9…13). Every run took
2–36 s.

```
g++ -O2 -march=native -std=c++17 -o open40 experiments/round40_en_open.cpp      # in a work directory WD, with r25orb
WD=. bash experiments/round40_en_run.sh experiments n dir                      # Round 37 setting, spawn cap 120
WD=. TAGX=m bash experiments/round40_en_run.sh experiments n dir --mcap 2000   # directed, cap 2000
WD=. bash experiments/round40_en_run.sh experiments n und                      # undirected, cap 2000 (MCAP=...)
```

| n | R37 nodes | skipped at cap 120 | nodes, cap 2000 (dir = und) | classes | states | end states (in D / outside) | triples | outside D |
|---|---|---|---|---|---|---|---|---|
| 5 | 5147 | 21 | 5147 | 2093 | 16822 | 2277 / 0 | 2109 | 0 |
| 6 | 3976 | 98 | 3979 | 1932 | 14026 | 2129 / 0 | 1942 | 0 |
| 7 | 3191 | 318 | 3212 | 1922 | 13741 | 2121 / 0 | 1929 | 0 |
| 8 | 2803 | 530 | 2839 | 1921 | 13716 | 2120 / 0 | 1927 | 0 |
| 9 | 2775 | 1217 | 2791 | 1921 | 13715 | 2120 / 0 | 1927 | 0 |
| 10 | 2775 | 1552 | 2791 | 1921 | 13715 | 2120 / 0 | 1927 | 0 |
| 11 | 2774 | 1918 | 2791 | 1921 | 13715 | 2120 / 0 | 1927 | 0 |
| 12 | 2774 | 1942 | 2791 | 1921 | 13715 | 2120 / 0 | 1927 | 0 |
| 13–17 (und) | – | – | 2791 | 1921 | 13715 | 2120 / 0 | 1927 | 0 |

FAMOPEN, FAMESC, HUBOPEN, ESCAPE/HUBESC/COINC, INFSTAB: 0 in every run. Torus states met (n ≥ 9): T(2,2n−1) 1764,
T(2,5) 356. n = 18, 19, 20 stop with exit 3 ("exact torus family: normal form shorter than 2"): L = 58 reaches the
60-letter packing of the program; this is a program limit, not a finding. Full table: `results/round40_en_closures.txt`.

Comparison with Round 37: the directed cap-120 runs reproduce Round 37's node and class counts exactly, so the
difference is entirely the skipped spawns. The new nodes create no new frozen class and no new end state; the
conclusions of Round 37 (no escape, no coincidence or partner outside D) stand at the corrected closure.

### 2.2 σ_n on the closures (computed, n = 9…16)

* Classes (`round38_census_eshift2.py` on the class dumps): for each n = 9…16, all 1921 classes are matched, the
  images equal the listed representatives of E(n+1) literally, WL + 2 (0 for x⁵y²), depth preserved; component
  records: 1919 with the same frame D-coset and size, the other two are the torus components x⁵y² (coset (1,−3,0,−1))
  and x^{2n−1}y² (coset (1,−n,0,−1), affine in n). (n = 9: x⁵y² is unmatched by the run rule because 5 ≥ n − 4.)
* Signature files (`round40_en_shift.py`, record by record): end states 2120 = 2120 as multisets (reflections only
  (1,−1,0,−1) and (2,−1,3,−2)); nodes 2771 equal, 4 equal up to the affine frame, 16 different. The 16 are kind-1
  re-entry leaves of the T(2,5) component (class x⁵y², depth 3) whose start partner is the E(n) relator rewritten in
  the T(2,5) frame, a word of length 20n − 10 (node 117; 20n − 22 for node 193) made of about n periods
  (xxxxxyxxyxxy…); σ_n is not defined on them by the run rule. All x-runs with |b| > 4 occur in these words only.
* B_n's two relators are frozen classes of every undirected closure n = 9…16, σ_n(B_n) = B_{n+1} literally
  (`round38_census_bnshift.py`, range extended).

Second check: two programs on two different outputs of the closure (class dumps and signature files) agree.

### 2.3 Status of question 2

Separating certificates were to be produced for every cross-family case; there is none (result 4). The claim "the
closure of E(n) is σ-stable for all n ≥ 9" remains **conjectured**; it is computed for n = 9…17 at the corrected
(cap 2000) closure, and §1 proves the B_n part at caps L and L + 2.

## 3. C1 in PGL(4) (decisive question 3)

### 3.1 Reduction (proved)

C1 = (x⁴yx⁻³y, xy⁷xy⁻⁴), G its group. R35: with a = x⁻³, c = y, G/Z = T1 = ⟨a,c ∣ a⁷, c¹¹, (ac)², (c⁻⁴a²)²⟩ for
central Z, and G is perfect. R38 claim 2: every non-trivial ρ: G → PGL(4, F) has absolutely irreducible image. A
perfect absolutely irreducible subgroup of PGL(4, F̄) has trivial centraliser (a centralising element defines a
character of the group into F̄^×, trivial by perfectness, so a lift commutes with all lifts and is scalar by Schur);
so ρ kills Z and factors through T1. Images of PSL(4,q), PSp(4,q), PSU(4,q) composed with their natural projective
representations (absolutely irreducible, dimension 4) are such ρ. ρ(a), ρ(c), ρ(ac) are ≠ 1 (otherwise the image is
cyclic, hence trivial).

Scott's bound for the adjoint module M = M₄(F̄) (dim 16, C_M(ρ(T1)) = scalars, also for the dual) and the triple
(a, c, (ac)⁻¹) with product 1: Σ dim C_M(g) ≤ 3·16 − 2·15 = 18. dim C_M(g) ≥ 4 with equality iff g is regular, and
all values are even (4, 6, 8, 10 for the possible eigenvalue/Jordan types of 4×4 matrices with g⁷, g¹¹ scalar).
ρ(ac) is a non-trivial projective involution: eigenvalues ±λ with multiplicities (1,3), (2,2), (3,1), dim C = 10, 8,
10 (in characteristic 2: transvection, 10, or Jordan type (2,2), 8). Hence (dim C(a), dim C(c), dim C(ac)) ∈
{(4,4,10), (4,6,8), (6,4,8), (4,4,8)}. The first three have Σ = 18 = n² + 2 (rigid in Katz's sense); (4,4,8) has
Σ = 16 (a two-parameter family).

### 3.2 Type (4,4,10) excluded in every characteristic (computed, two methods)

In type (4,4,10), ρ(ac) is a scalar times a pseudo-reflection (eigenvalue −1; a transvection in characteristic 2).
Normalise lifts A⁷ = 1 and C so that AC is the pseudo-reflection. Levelt's theorem (external: Beukers–Heckman,
Invent. Math. 95 (1989), Thm 3.5; the proof — a cyclic vector in the intersection of the translates of the
reflection hyperplane — works over any algebraically closed field and allows repeated eigenvalues) and
irreducibility (eigenvalues of A⁻¹ and C disjoint) put the pair in companion form: A = comp(α)⁻¹, C = comp(β) with α
four distinct 7th roots of unity, β = μ·(four distinct 11th roots of unity), ∏β = −∏α. Every characteristic-ℓ pair
(ℓ = 2, 7, 11 included: there the 7th or 11th roots collapse to 1 and A or C becomes regular unipotent) is the
reduction modulo a prime P | ℓ of such a characteristic-0 pair. There are 4200 pairs (α, β) (each arises from 11
choices of μ·ζ₁₁^t), in 28 Galois orbits under (ℤ/616)^×.

The fourth relation says g² is scalar for g = C⁻⁴A²: the 12 off-diagonal entries of g² and g²₀₀ − g²_kk (k = 1, 2, 3)
must vanish mod P. If all 15 lie in P then ℓ divides each of their norms N_{Q(ζ₆₁₆)/Q}. Result: in each of the 28
orbits no norm is 0 and the gcd of the 15 norms is 1 (norms have 230–273 digits). So no prime ℓ and no
characteristic-0 field carries a type-(4,4,10) image.

* Method 1 (`experiments/round40_en_pgl4hyp.py`): numerical conjugates with mpmath at precision max log₁₀|N| + 60
  digits, product over the 240 embeddings, integrality checked to 0.1.
* Method 2 (`experiments/round40_en_pgl4modp.py`, independent, exact): since A⁷ = 1 and C¹¹ = μ¹¹, g = μ⁻¹¹·comp(β)⁷
  comp(α)⁵, so the entries are units times those of h² with h = comp(β)⁷comp(α)⁵ (no inverse needed). Norms mod 548
  primes p ≡ 1 (mod 616) below 2³⁰ (products of the 240 embeddings ζ ↦ w^t in F_p), recombined by CRT; the bound
  |N| ≤ (2·7²⁴)²⁴⁰ (companion matrices have row-sum norm ≤ 7) makes the recovered integers exact. Same 28 gcds = 1,
  digit counts agree with method 1. Run time 35 s. Output: `results/round40_en_pgl4hyp.txt`.

### 3.3 Types (4,6,8) and (6,4,8) in characteristic 0 (computed), and what remains (open)

`experiments/round40_en_pgl4rigid.py 468|648` builds the rigid triples by Katz's algorithm: twist a and c by the inverses
of their eigenvalues of maximal multiplicity, convolve with λ (the inverse of the removed eigenvalue of the twisted
ac); the rank drops by 1 + 2 + 2 − 4 = 1 and the spectral type (1111, 211, 22) becomes (111, 111, 21), which is
hypergeometric, i.e. given by Levelt companion matrices A₁′ = −comp(p)⁻¹, A₂′ = comp(q). The rank-4 triple is then
(t_a·B₁, t_c·B₂) with (B₁, B₂) = MC_{1/λ}(A₁′, A₂′) (Dettweiler–Reiter's algebraic middle convolution on V²/(K + L)).
Each triple is verified (eigenvalues of a, c and s = ac, s² = 1, a⁷ = 1, the double eigenvalue semisimple); if the
first reduction is degenerate the other eigenvalue of s is removed instead. Normalisation: a⁷ = 1, s² = 1 with
eigenvalues (1,1,−1,−1), c = μ·(11th roots) with μ⁴ fixed by det s = 1 (4 choices).

| type | local data | triples built and verified | not built (both reductions degenerate) | relative defect of (c⁻⁴a²)² from a scalar |
|---|---|---|---|---|
| (4,6,8) | 69,300 | 67,760 | 1,540 | min 0.503, max 1.19 |
| (6,4,8) | 138,600 | 133,980 | 4,620 | min 0.345, max 1.21 |

So in characteristic 0 no triple of these types that the algorithm produces satisfies the fourth relation of T1.
Controls (computed, 72 sample triples of type (4,6,8)): the same defect measure gives ≤ 4·10⁻¹³ for the relations
that hold by construction ((ac)², a⁷, c¹¹ scalar), and a, c generate all of M₄ (absolutely irreducible).
Limits: double precision (the smallest defect is far from 0, so rounding is not an issue for the conclusion "not
scalar", but the construction itself is not verified exactly); the degenerate local data (in each of them one
reduction meets λ = 1 or intersecting rank-3 eigenvalues and the other a drop of the MC dimension, i.e. an eigenvalue
coincidence of determinant type on a 2-dimensional sub-datum) are not decided; characteristic ℓ > 0 needs the exact
version (traces 4·tr(g²h) − tr(g²)·tr(h) for a spanning set of words h are basis-free algebraic integers of
Q(ζ₆₁₆); their norms play the role of the 15 entries in §3.2, but reduction modulo P of the MC model and the
characteristics 2, 7, 11 need an argument).

What remains open: the characteristic-ℓ question for types (4,6,8)/(6,4,8) and their 6,160 degenerate local data
(above), and type (4,4,8) (spectral type (1111, 1111, 22): Σ dim C = 16, a 2-dimensional family, not reducible by a
middle convolution; its trace ideal for (c⁻⁴a²)² has to be computed, with the eigenvalue data as in §3.2).
A hit in any type would be a non-trivial finite image (a Lean non-triviality theorem by explicit matrices); if all
types are empty, C1 has no PSL(4)/PSp(4)/PSU(4) image at all.

## 4. Levels (decisive question 4)

### 4.1 H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩ (computed)

`experiments/round40_en_h4sub.g` (GAP 4.12). For a subgroup U containing q, `PresentationSubgroupMtc` on the primary
generators [q, generators of U] with `TzInitGeneratorImages`, `TzGoGo`, and the relators are tested for cyclic
conjugates of powers of the image word of q (the image of q survives as a generator in every case below).

* (a) The solvable quotient Q = H₄/⟨⟨q⁹⟩⟩ (order 972; R35): all 13 conjugacy classes of subgroups with a member
  containing q̄; their preimages have index 108, 54, 36 (×3), 18 (×3), 12, 6, 4, 2, 1. No visible power.
* (b) `LowIndexSubgroupsFpGroup(H₄, 16)`: 8 classes, 5 with a conjugate containing q (index 1, 2, 4, 6, 12). No
  visible power.

Output: `results/round40_en_h4sub.txt`. A first version picked the wrong conjugate (U^{t⁻¹} instead of U^t); the
reported runs are after the fix.

### 4.2 H₄′ = ⟨x, y ∣ TxT⁻¹ = x⁴, TyT⁻¹ = y⁴⟩, T = y²x²yx (computed)

`experiments/round40_en_h4psub.g`: subgroups of index ≤ 12 (`LowIndexSubgroupsFpGroup`), elements x, y and T, same
test. There are 16 conjugacy classes, of index 1, 3 and 9 only. A conjugate containing the element exists in 22
(class, element) pairs (x: 5, y: 5, T: 12); in none is a relator a power of the element's image (8 s). A run to index
15 did not finish `LowIndexSubgroupsFpGroup` in 11 minutes and was stopped. Output: `results/round40_en_h4sub.txt`.

### 4.3 Generalised certificate tools (computed)

`experiments/round40_en_rsproof.py --rels R0,R1,… ACTION TARGET OUT` runs Round 39's `round39_census_rsproof.py`
unchanged on disk after five textual substitutions (relators from `--rels`, letters a/b, p/q or x/y; BFS transversal
over a^{±1}, b^{±1}; all relators rewritten; relators written into the certificate as `REL` lines; the pointer to
the Round 39 checker removed).
`experiments/round40_en_bcheck.py CERT` is an independent checker (reads the `REL` lines, evaluates the SLP in the free
group, compares with `TARGET`). Test (computed): H₄ acting on the 4 cosets of ⟨⟨q⟩⟩ (p a 4-cycle, q trivial), target
p²q²p⁻²q⁻⁴: certificate `certificates/round40_en_h4test.slp` (9 nodes), checker: ROOT value = TARGET.
No visible power was found, so there is nothing further to certify.

## 5. Files

* `research/round-40-en.md` (this report).
* Programs: `experiments/round40_en_open.cpp`, `round40_en_run.sh`, `round40_en_seeds.py`, `round40_en_shift.py`,
  `round40_en_bnball.py`, `round40_en_bnsym.py`, `round40_en_pgl4hyp.py`, `round40_en_pgl4modp.py`,
  `round40_en_pgl4rigid.py`, `round40_en_h4sub.g`, `round40_en_h4psub.g`, `round40_en_rsproof.py`, `round40_en_bcheck.py`.
* Results: `results/round40_en_closures.txt`, `round40_en_shift.txt`, `round40_en_bnball.txt`, `round40_en_bnsym.txt`,
  `round40_en_pgl4hyp.txt`, `round40_en_pgl4rigid.txt`, `round40_en_h4sub.txt`.
* Certificates: `certificates/round40_en_h4test.slp` (test of the generalised tools only).
* No Lean file was written this round (nothing reached the stage of a formal statement).

## 6. Leads for Round 41

1. **Close the bridge lemma at the family-test cap.** Either show that the family test at cap L + 2 (uniform, §1.4)
   gives the same frames as at L + 4 (the linear families at L + 4 all pass through W_E and contain no new torus
   word for n ≤ 30; the closures of E(9), E(13), E(17) with the family test at L + 2 already give identical outcomes),
   or add the overlap offset as a second symbolic parameter to `round40_en_bnsym.py`. Then apply the
   same engine to the whole closure of E(n) (2791 nodes, the same run structure), which would turn result 3 into a
   statement for all n ≥ 9.
2. **C1, all characteristics for types (4,6,8)/(6,4,8), then type (4,4,8).** Make §3.3 exact: run the same middle
   convolution over F_p (p ≡ 1 mod 616), compute the basis-free trace invariants 4·tr(g²h) − tr(g²)·tr(h) for words h
   spanning M₄, and take norms by CRT as in `round40_en_pgl4modp.py`; settle the 6,160 degenerate local data and the
   reduction of the MC model modulo P (ℓ = 2, 7, 11 separately). Type (4,4,8) (spectral type (1111, 1111, 22), not
   reducible by MC) needs a two-parameter trace computation. Together with §3.2 this decides every PSL(4,q),
   PSp(4,q), PSU(4,q) image of C1.
3. **H₄ beyond solvable and low-index quotients**: q has no visible power in the 18 subgroup classes tested; the
   next step is a perfect quotient of K₉ (R35) or KBMAG on H₄′; the certificate tools of §4.3 are ready.
