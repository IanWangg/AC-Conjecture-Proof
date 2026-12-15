# Round 44, track `en`: the E(n) closure uniformly in n (families, spawns, torus layer, family test at L + 4), H₄

No disproof is claimed. Labels: Lean / proved / computed (reproduction command + independent second check) / conjectured /
heuristic / external / open. Programs `experiments/round44_en_*`, outputs `results/round44_en_*`. `$SC` below is any work
directory holding the closure runs (this round: `/tmp/claude-0/s/481689775154/scratchpad/en44`, not needed for reproduction;
the inputs are also in `results/round44_en_closure_inputs.tar.gz`).

## 0. Results

| # | statement | label |
|---|---|---|
| 1 | **Every non-torus component of the E(n) closure is one symbolic family for all n ≥ 12.** The Round 40 undirected closure of E(n) (wl = bwl = 2n + 20, L = 2n + 22) has, for n = 15, 16, 17 (rerun, identical to Round 40), 1,921 classes with one component each; 1,919 classes are non-torus. Every class word and component start word is the specialisation of a fixed word with run lengths a·n + b, and every component at cap L (undirected frozen ball) is the specialisation of a fixed finite set of symbolic words, uniformly for n ≥ 12; sizes are constants (2 to 60); no B-move is possible anywhere. | computed (§1.2; Round 43's two-parameter engine + the (D′) moves of Round 38 Lemma 1; second checks: an independent brute-force ball program gives the specialised balls word for word at n = 15, 16, 17 (5,757 comparisons) and the closure's own component sizes agree (5,757)) |
| 2 | **End states.** The components contain exactly 2,120 torus words, the closure's 2,120 end states: 1,764 of shape x^a y^ε x^b y^ε with a − b = ±(2n − 1) and **a + b constant** (T(2, 2n − 1)) and 356 T(2,5) words with constant runs; every other word is non-torus for all n ≥ 12. The hidden reflection of x^a y x^b y is conjugate by a signed permutation to [[1, −(a+b)], [0, −1]], so all 2,120 end-state reflections are the same matrices for every n ≥ 12, all in D. | computed (§1.2–1.3) + proved (reflection formula, §1.3) |
| 3 | **The class set is closed under spawning, uniformly.** For each of the 5,536 non-torus words w with WL(w) ≤ 2n + 20, K(w) (the closure's class canonical form) is one of the 1,919 symbolic classes and the partner image lies in its symbolic component, for every attaining level automorphism; the other 6,059 non-torus words have WL > 2n + 20 for all n ≥ 12. The 10 seed pairs are affine in n: 6 have a torus partner (skipped, as by the closure), the 4 start nodes land in symbolic components. Frames are products of constant matrices. | computed (§1.3; `round44_en_spawnsym.py`, every comparison decided on n ≥ 12; second checks: the C++ closure at n = 15, 16, 17 and the concrete program `round44_en_spawnconc.py` at n = 25 and 40, beyond the C++ program's range, with the same counts and no class or partner missing) |
| 4 | **Torus layer.** T(2, 2n − 1): all 1,764 end states have one and the same symbolic Lemma K key (one re-entry family; 22 syllables in ℤ/(2n−1) ∗ ℤ/2, χ = 1), their re-entry frames differ by constant elements of D, and the Lemma E bound exceeds L for all n ≥ 12. T(2,5): the 356 re-entry frames are pairwise D-equivalent and constant, so no key coincidence can leave D for any n; the Lemma E bound exceeds L by exactly 16n − 45 at the 15 tested n (12–22, 25, 30, 40, 60). | computed (§1.4; symbolic for T(2, 2n − 1); for T(2,5) the margin is computed at 15 values of n, for all n heuristic) |
| 5 | **Family test and cap L + 4 = 2n + 26.** The 1,927 family-test triples have g ∈ D (n = 15, 16, 17) and g is a constant matrix, so the test never searches, for any n. Independently, all 1,919 components at cap L + 4 are symbolic on n ≥ 18, 9 ≤ k ≤ n − 9 (one k-family: R40's family of r1 of B_n, 336 + 10(n − 17) words), with the same 2,120 torus words as at cap L. | computed (§1.5; second check: brute-force balls at n = 18, 20, 3,838 comparisons, all equal) + argued (g constant) |
| 6 | **Theorem U (σ-stability of the E(n) closure).** For every n ≥ 9 the closure of E(n) has the same shape: n = 9–11 by Round 40's closures, n ≥ 12 as the specialisation of one symbolic closure (rows 1–5). No end state, frame coincidence, torus-key coincidence or family-test element outside D occurs for any n ≥ 9, so **the E(n) closure yields no elimination candidate for any n**. Not proved for general n: the completeness of the seed set (Round 40's affine seed rule; r25orb-verified for n ≤ 13) and the T(2,5) Lemma E margin (row 4); the constancy of g (row 5) is argued. Theorem U concerns the bounded closure, not Ŝ(E(n)) = D (a bridge lemma is missing). | computed, modulo the named inputs (§1.6) |
| 7 | **H₄ in PGL(2, F), every field F**: every homomorphism H₄ → PGL(2, F) kills q³, so it factors through H₄/⟨⟨q³⟩⟩ (order 108, solvable); H₄ has no quotient PSL(2, q) or PGL(2, q) for any prime power q ≥ 4. | proved (§2.1) |
| 8 | **H₄: ord q = 9 ⟺ H₄ ≅ Q (order 972) ⟺ the perfect kernel K₉ is trivial.** K₉ has a 6-generator, 248-relator presentation with trivial abelianisation; Schur's deficiency inequality gives no obstruction to H₄ ≅ Q (M(Q) = M(Q′) = 0 and no subgroup of Q or Q′ violates it); HLT enumerations over ⟨q, p²⟩, ⟨p²⟩, ⟨q, p⁴⟩ (index 18, 162, 36 in Q) overflow at 3·10⁶ cosets. **ord q remains open.** | proved (equivalences) + computed (GAP; presentation, multiplier, enumerations) + heuristic (overflow as evidence for H₄ ≠ Q) + open (§2.2) |

Question 3 (Theorem 1.4 on C1) was not attempted.

## 1. The E(n) closure uniformly in n (question 1)

### 1.1 The closure and what has to be uniform

The closure of E(n) = (xⁿyx^{1−n}y, xyXYYYXYYYXyxyyy) (Round 37 bounds, Round 40 corrections; `experiments/round40_en_open.cpp`
run by `experiments/round40_en_run.sh … und`) consists of nodes (W, s): W the canonical representative of a non-torus Aut-class
(frozen), s a partner, with a frame F. A node's frozen family is searched at cap L = 2n + 22 (undirected: forward moves and
B-moves); every state (W, s′) is recorded with its D-coset of frames; a torus s′ is an end state (reflection R_U(s′) tested
against D; re-entry into the exact torus family of s′, Round 36 Lemmas K and E); a non-torus s′ with WL(s′) ≤ bwl = 2n + 20
spawns the node (K(s′), δ(W)) with δ(s′) = K(s′) the class canonical form and frame F μ(δ)⁻¹; a node whose start word lies in an
explored component is skipped after the frame comparison. The family test compares components of one class (cap L + 4).

Rerun (computed): seeds by `round40_en_seeds.py`, then `WD=$SC bash experiments/round40_en_run.sh experiments n und` for n = 15,
16, 17 (13–16 s each) gives Round 40's counts exactly: 2,791 nodes (2,771 plain, 20 torus re-entry), 1,921 classes, one component
per class, 13,715 recorded states, 2,120 T(2,·) end states all in D, 1,927 family-test triples with g ∈ D, no
FAMOPEN/FAMESC/HUBOPEN/escape/coincidence. Round 40 found the same counts for every n = 9…17; its C++ program cannot run n ≥ 18
(60-letter word packing). Two classes are torus classes (x⁵y² and x^{2n−1}y²); the other 1,919 are the subject of §§1.2–1.3.

### 1.2 Symbolic components at cap L (computed)

`experiments/round44_en_famsym.py SIGDIR n0 OFF N0 M [--check …]` reads the closure signature at n0 = 17, symbolises every
class word W and the least word of its component (runs of length ≥ n0/2 become a·n + b; both letters), checks that the
specialisations at n = 16 and 15 are the closure's class words there literally, and computes the component of the start word in
the undirected frozen graph at cap 2n + OFF with Round 43's two-parameter engine (`round43_en_bnsym2.py`, imported unchanged:
Lemma A cases 1 and 2 on run sequences, every comparison decided on the region R = {n ≥ N0, M ≤ k ≤ n − M}). New:

* **(D′) moves** (Round 38 Lemma 1): when |u| < |W| the partner can be cancelled completely; Round 43's code stops there
  ("S covers a word", "wrap left/right"; 193 of the 1,919 components). `dprime()` enumerates them: for every rotation P of
  u⁻¹ (at run boundaries and inside constant runs) and every occurrence of P in the cyclic word W^{±1} (first run of P a suffix
  of a W-run, middle runs equal, last run a prefix), the move gives cyc(Y), Y the rest of W^{±1}; the Lemma A code is run
  for the other alignments. (A rotation with one run, or a split of a non-constant run, stops the program; it did not occur.)
* **Symbolic torus test**: two syllables ⇒ torus; all eight Whitehead changes > 0 on R and > 2 syllables ⇒ not torus (Lemma B,
  R40); a change < 0 that substitutes a letter with constant runs is applied symbolically and the test recurses; a word with
  only constant runs is decided concretely; x^a y^ε x^b y^ε (|ε| = 1, either letter in either role) is a T(2, |a − b|) relator
  (y ↦ x^{−b}y gives x^{a−b}y²); otherwise the minimal level is explored symbolically (change-0 Whitehead maps and the eight
  signed letter permutations) and the word is non-torus if the level contains no two-syllable and no x^a y^ε x^b y^ε word
  (Whitehead: the minimal words of an orbit are joined by length-preserving Whitehead moves).

Run (`results/round44_en_famsym_L.txt`, 4.3 min on the shared machine):

```
python3 -B experiments/round44_en_famsym.py $SC/runs 17 22 12 0 --check 15,16,17
```

Result: **all 1,919 non-torus components are uniform on n ≥ 12 with one parameter** (no k-family at cap L); every size is a
constant (2 to 60 words; the B_n components have 60 and 33, as in R40); B-moves are impossible in every component (every word
is longer than C − |W| on R); the components contain 2,120 torus words and no undecided word (a few words are decided through
their symbolic minimal level, of 16 words, and are non-torus).

Second checks (computed): (i) `experiments/round44_en_bball.cpp` (independent: all rotation pairs of the concrete words, no run
structure, no Lemma A) computes every component at n = 15, 16, 17 from the specialised start word; the specialised symbolic balls
are equal word for word in all 5,757 cases; (ii) the closure's own component sizes (C++ engine, undirected search with B-moves)
agree in all 5,757 cases; (iii) the specialised class words at n = 15, 16 are literally the closure's class words.

(A bug fixed during the round: `four_syllable_type` gave up when the first-tried letter had long syllables instead of trying the
other letter. It only produced "undecided" outcomes, of which the final runs have none; all outputs in `results/` except
`famsym_L4` are from the fixed code, and the L + 4 run had no undecided word, so the fix cannot change it.)

### 1.3 Spawns, seeds, frames, end states (computed; one proved formula)

`experiments/round44_en_spawnsym.py SIGDIR 17 12` recomputes the 1,919 symbolic components and then, for every word w of every
component:

* **torus words**: 1,764 have the shape x^a y^ε x^b y^ε with a + b a constant (and a − b = ±(2n − 1): T(2, 2n − 1)) and 356
  have constant runs (T(2,5)); total 2,120, the closure's end-state count.
* **non-torus words**: the class canonical form of the closure program (`wcanon`: greedy Whitehead reduction, then the least
  `canon_cyc` over the minimal level; letter order x < X < y < Y) is computed symbolically: a symbolic greedy reduction of the
  pair (w, W) (any length-decreasing map applied to both words; 410 spawning words need it), then the orbit of the pair under
  the level automorphisms (change-0 Whitehead maps of the current word and the eight signed permutations, applied to both
  words), then the least rotation by region-uniform lexicographic comparisons. By peak reduction every automorphism taking w to
  a minimal word differs from the one used by level moves and inner automorphisms, so the orbit contains every (class word,
  partner) pair the closure program can produce. If WL(w) ≤ 2n + 20 on R the program checks that K(w) is one of the 1,919
  symbolic class words and that the partner δ(W) is in the symbolic component of K(w), for every attaining state.
* **seeds** (`round40_en_seeds.py`; the files at n = 15, 16 are the specialisations of those at n = 17, frames included): the
  base pair (W′, t_n), W′ = xxxyxxxyXYXXXYXy, t_n = x yⁿ x Y^{n−1}, and four pairs (W′, s) with |s| = 2n + 13, each also
  reversed. The 5 reversed pairs and (W′, t_n) have a torus partner (W′ is T(2,5) with constant runs; t_n is T(2, 2n − 1), a + b = 1)
  and are skipped by the closure, as at n = 17; for the other 4, K(s) is one of the symbolic classes (classes 0–3 of the
  signature) and every attaining image of W′ lies in its symbolic component (sizes 35, 60, 37, 34).

Result (`results/round44_en_spawn_L.txt`, 2.5 min): **5,536 spawn events, all landing in a symbolic component** (the minimal
level has 8 states for 5,527 of them and 16 for 9; the minimum is attained once each time); 6,059 non-torus words have
WL > 2n + 20 for all n ≥ 12 (no spawn); 4 seed nodes matched; no comparison was non-uniform; the D-coset of every component frame
is the same at n = 15, 16, 17.

Second check beyond the C++ range (computed): `experiments/round44_en_spawnconc.py` redoes the spawn step concretely at n = 25
(cap 72 > the C++ program's 60 letters) with its own Whitehead reduction, level BFS on pairs, torus test and canonical forms
(no run calculus; components from the brute-force ball program). At n = 25 it finds exactly the symbolic counts: 2,120 torus
words; 5,536 spawn events, each with K(w) one of the 1,919 specialised class words and every attaining partner image in the
brute-force component of that class (minimal level of 8 words for 5,527 of them and 16 for 9, one attaining partner each), 410
of them not Whitehead-minimal; 6,059 non-torus words with WL > 2n + 20 (`results/round44_en_spawnconc.txt`, 7.5 min). At
n = 17 (control, where the C++ closure applies) and at n = 40 (cap 102; 20 min) the counts are the same, again with no class
or partner missing.

**Reflections (proved).** For t = x^a y x^b y (after a signed permutation π; the case y⁻¹ is the same with y ↦ y⁻¹), φ = (y ↦
x^{−b} y) maps t to x^{a−b}y², with μ(φ) = [[1, −b], [0, 1]]; with B₀ = [[1, −P], [0, −1]], P = a − b,
μ(φ)⁻¹B₀μ(φ) = [[1, −(a + b)], [0, −1]]. So the hidden reflection of t in its own frame is μ(π)⁻¹[[1, −(a+b)], [0, −1]]μ(π),
independent of n when a + b is constant (t_n itself: a = n, b = −(n − 1), a + b = 1). Node frames are products of the seed frame
and of μ of reduction and level automorphisms (constant matrices) along spawn chains of bounded depth, so R_U(t) =
F μ(φπ)⁻¹ B₀ μ(φπ) F⁻¹ is independent of n for every end state, and lies in D for all n ≥ 12 because it does at n = 17.

### 1.4 The torus layer (computed)

The two torus classes enter the closure through end states: an end state (W, t) re-enters the exact torus family of
(x^P y², ν(W)), ν(t) = x^P y², with frame F μ(ν)⁻¹ (20 re-entry nodes: 4 for T(2, 2n − 1), 16 for T(2,5); R40 found their
start words have ~n periods and left them outside the run calculus). A family is determined by its Lemma K key (cyclic normal
form of ν(W) in Ḡ = ℤ/P ∗ ℤ/2, and χ = 2e_x − P e_y); two end states with equal keys give the coincidence element
g = F₂′F₁′⁻¹ (F′ = F μ(ν)⁻¹), which must lie in D; Lemma E bounds the length of every member from below by Σ min(r, P − r) +
#(y-syllables) over the cyclic normal form. (The choice of ν does not matter: μ(Stab(x^P y²)) = {±I, ±B₀}, and −I and the
reflections lie in D.)

`experiments/round44_en_torussym.py $SC/runs 17 12` (`results/round44_en_torus_L.txt`, 2.5 min) does this symbolically for the
1,764 T(2, 2n − 1) end states: ν = (x ↦ x⁻¹ if needed)∘(y ↦ x^{−b}y)∘π applied to the symbolic W (the y-runs of W are constants,
so ν(W) has run lengths a·n + c), μ(ν) over ℤ[n] (sympy), x-exponents reduced mod 2n − 1 by region-uniform comparisons, cyclic
merging. Result: **all 1,764 reflections are constant matrices in D; all 1,764 end states have the same symbolic key** (22
syllables, χ = 1); for all pairs g = F₂′F₁′⁻¹ is a constant matrix in D; **the Lemma E bound exceeds L for all n ≥ 12** (so the
family has no member of length ≤ L and contributes nothing at cap L, as the closure's enumeration "1 word" says).

`… torussym.py t25 $SC/runs 17 12 12,…,22,25,30,40,60` treats the 356 T(2,5) end states (constant words, so ν is a fixed
automorphism found by BFS): **all reflections are in D, all frames F μ(ν)⁻¹ are pairwise D-equivalent** (constant matrices, so
for every n every key coincidence among them has g ∈ D); the Lemma E bound minus L, minimum over the 356 families, is 147, 163,
179, 195, 211, 227, 243, 259, 275, 291, 307 (n = 12…22), 355, 435, 595, 915 (n = 25, 30, 40, 60), i.e. exactly 16n − 45 at all
15 values. For all n this is heuristic: ν(W) is a product of fixed words raised to powers a·n + b, and in a free product the
normal-form length of such a product is affine in n up to bounded cancellation, which a symbolic Ḡ computation (not done) would
make exact. The x⁵y² hub test (R40: the T(2,3) word xyxyxY with R ∉ D is separated from the hub family by keys) holds whenever
the hub family's normal form is longer than 6, i.e. at least at the tested n.

### 1.5 The family test and cap L + 4 = 2n + 26 (computed)

**The test never searches.** Every class has one component, and the family test triples are (component, component, τ),
τ ∈ Stab(W) read off the minimal level, with g = F μ(τ) F⁻¹-type products of the constant component frame and μ of a level
automorphism (a signed permutation or change-0 Whitehead map): the same matrix for every n. At n = 15, 16, 17 all 1,927 triples
have g ∈ D, hence for every n ≥ 12; a connectivity search at L + 4 runs only for g ∉ D. So FAMOPEN/FAMESC never occur.

**The L + 4 components are symbolic anyway** (robustness; this would be needed if some g left D):

```
python3 -B experiments/round44_en_famsym.py $SC/runs 17 26 18 9 --check 18,20      # 27 min
```

(`results/round44_en_famsym_L4.txt`): all 1,919 components are uniform on n ≥ 18, 9 ≤ k ≤ n − 9; B-moves impossible
everywhere; no undecided word; **the same 2,120 torus words as at cap L** (no new end state appears between caps L and L + 4).
One component has a k-family: class 1, W = r1 = x^{n−1}yx^{2−n}y³xy³xy⁻¹x⁻¹y⁻³ of the bridge B_n (R40), start word
r2 = xyXYYYXYYYXyxyyy (E(n)'s second relator), i.e. R40's "family of r1": 336 + 10(n − 17) words at cap 2n + 26 (60 at cap L,
111 at cap 2n + 24 by R40); every other size is a constant (total 40,503 + 10(n − 17) words against 13,715 at cap L).
Second check: the brute-force program gives the specialised balls word for word at n = 18 and n = 20 (3,838 comparisons;
n ≥ 18 is beyond the C++ closure program).

### 1.6 What is established, and what is not

**Theorem U (computed; second checks in §§1.2–1.5).** For every n ≥ 12 the closure of E(n) (Round 40 bounds) is the
specialisation of one symbolic closure: 1,919 non-torus classes with symbolic components at cap L, the two torus classes x⁵y² and
x^{2n−1}y², the 5,536 spawn edges, the 4 seed start nodes, the 2,120 end states with constant reflections in D, the T(2, 2n − 1)
re-entry family (one key) and the T(2,5) re-entry families with pairwise D-equivalent constant frames, and the 1,927 family-test
triples with constant g ∈ D. With Round 40's closures for n = 9, 10, 11 (same counts): for every n ≥ 9 the closure contains no
end state, frame coincidence, torus-key coincidence or family-test element outside D. Hence **no elimination candidate comes from
the E(n) closure for any n ≥ 9** (so no certificate was produced this round). In R40's terms: σ_n (the run rule a·n + b ↦
a·(n + 1) + b) maps the non-torus classes, components, spawn edges and end states of E(n) onto those of E(n + 1) for every
n ≥ 12 (R40 computed this for n = 9…16); the 16 T(2,5) re-entry leaves do not map literally (their start words have ~n
periods) but have the n-independent frames and reflections of §1.4.

It rests on Lemma A (R40), the (D′) extension (Round 38 Lemma 1), Lemma B and Whitehead's theorem (minimal levels), peak
reduction, Lemmas K and E (R36), the correctness of the programs, and the agreement checks (brute force at n = 15, 16, 17, 18, 20;
C++ closure at n = 15, 16, 17; concrete spawn check at n = 17, 25, 40). It does **not** prove:

1. **the seed set for general n**: the seeds are Round 40's affine rule (each checked to be a state of E(n)); that they are all
   the orbits within excess 12 is computed (r25orb) only for n ≤ 13;
2. **the T(2,5) Lemma E margin for all n** (§1.4: 16n − 45 at 15 values; heuristic in general);
3. (argued, not recomputed symbolically) the Stab(W)-canonicalisation of recorded states and the family-test elements g:
   Stab(W) is read off the symbolic minimal level (fixed elementary maps), so μ(τ) and g are constant matrices; the D-cosets
   were compared at n = 15, 16, 17 only;
4. that the closure's bounds capture every bridge: Theorem U is a statement about the bounded closure (wl, bwl, L), not
   Ŝ(E(n)) = D. The missing step is a bridge lemma (every bridge of E(n) passes through the closure's classes).

So σ-stability of the closure holds for all n up to (1)–(3); E(n) gives no elimination candidate within the closure.

## 2. H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩ (question 2)

Context: R42 Theorem H (no linear representation over any field shows ord q = ∞) and R43 (q has translation length 0 in every
isometric action) exclude linear and geometric proofs of infiniteness. This round adds the projective 2-dimensional case and
the reduction to K₉.

### 2.1 No image in PGL(2, F) beyond the order-108 quotient (proved)

**Proposition 2.1.** For every field F and every homomorphism φ: H₄ → PGL(2, F), φ(q)³ = 1. Hence φ factors through
H₄/⟨⟨q³⟩⟩ (order 108, solvable, R35), and H₄ has no quotient isomorphic to PSL(2, q) or PGL(2, q) for any prime power q ≥ 4.

*Proof.* Work over F̄ (PGL(2, F) ⊂ PGL(2, F̄)); x = φ(q), P = φ(p); x is conjugate to x² (by P²). If x is semisimple,
x = [diag(λ, 1)], and diag(λ, 1) ~ diag(λ², 1) in PGL(2) forces λ² = λ^{±1}, so λ = 1 or λ³ = 1: x³ = 1. Otherwise x is a
non-trivial unipotent, x = [[1, 1], [0, 1]] after conjugation. If char F = 2 then x² = 1 ≁ x. If char F ≠ 2, x² = [[1, 2], [0, 1]]
and ∞ is the only fixed point of x and of x² on P¹; P²xP⁻² = x² gives P²(∞) = ∞, so P² = [[α, β], [0, δ]] with α/δ = 2
(conjugation by P² multiplies the translation by α/δ). As α ≠ δ, P² is semisimple with two fixed points ∞ and c, and P, which
commutes with P², permutes {∞, c}. If P swapped them, P would be anti-diagonal in an eigenbasis of P² and P² would be scalar,
a contradiction; so P(∞) = ∞ and P = [[α′, β′], [0, δ′]] with (α′/δ′)² = 2. The diagonal ratio of P⁻¹x is δ′/α′, and
(P⁻¹x)⁴ = 1 in PGL(2) forces (α′/δ′)⁴ = 1, i.e. 4 = 1: char F = 3 (in characteristic 0 this case is impossible), and then the
unipotent x has order 3. In all cases x³ = 1. For q ≥ 4, PSL(2, q) is not solvable, so it is not a quotient of the group of
order 108. ∎

(This extends R35's 2 × 2 characteristic-0 statement to every field and to projective representations, which R42 Theorem H —
linear representations — does not cover; R35 had excluded PSL(2, r) quotients by brute force for r ≤ 73.)

### 2.2 ord q, K₉, and what ord q means for the programme

Facts (R35): Q = H₄/⟨⟨q⁹⟩⟩ has order 972 and is the largest solvable quotient; its kernel K₉ is perfect; if ord q = N < ∞
then 9 | N.

**Lemma 2.2 (proved).** ord q = 9 ⟺ H₄ ≅ Q (order 972) ⟺ K₉ = 1. If K₉ ≠ 1 then q⁹ ≠ 1, and ord q is either ∞ or a proper
multiple of 9; in that case every finite quotient of H₄ larger than Q has a non-abelian simple composition factor (K₉ perfect),
and none is PSL(2, q) (Proposition 2.1).

*Proof.* q⁹ = 1 in H₄ ⟺ H₄ = H₄/⟨⟨q⁹⟩⟩ = Q ⟺ K₉ = 1; in Q, q has order 9. ∎

Computed (`experiments/round44_en_h4k9.g`, GAP 4.12): `PresentationSubgroup` of K₉ (index 972; 475 generators, 719 relators)
with `TzGoGo` has 6 generators and 248 relators (lengths 291 … 9,016), abelianisation trivial (as it must be). Neither triviality
nor a non-trivial quotient was found: `LowIndexSubgroupsFpGroup` on this presentation exhausted GAP's 2 GB workspace at index 5.

**The deficiency obstruction is void (computed, `experiments/round44_en_h4mult.g`).** Schur: a finite group with a
presentation of g generators and r relators has d(M(G)) ≤ r − g. If H₄ = Q, then (a) M(Q) = 0 (H₄'s presentation is
balanced); (b) every subgroup U of index m in Q satisfies d(M(U)) ≤ m − 1 (Reidemeister–Schreier: m + 1 generators, 2m
relators); (c) H₄′ = Q′ has R39's balanced presentation ⟨x, y ∣ TxT⁻¹ = x⁴, TyT⁻¹ = y⁴⟩, T = y²x²yx, so M(Q′) = 0 and every
subgroup of index m in Q′ has d(M(U)) ≤ m − 1. Any violation would prove H₄ ≇ Q, i.e. q⁹ ≠ 1. GAP (Q as a pc group): M(Q) = 0,
M(Q′) = 0 (|Q′| = 243), and none of the 45 classes of subgroups of Q and of the subgroup classes of Q′ violates (b) or (c).
(Sanity check of R39's presentation: abelianisation (ℤ/3)², quotient by x⁹, y⁹ of order 243 = |Q′|.) So this obstruction
gives nothing.

**Coset enumerations (computed, heuristic as evidence; `experiments/round44_en_h4cosets.g`).** GAP's HLT enumeration of H₄
over ⟨q, p⁻¹qp⟩ closes with index 4 (this is ⟨⟨q⟩⟩ = H₄′, as H₄/⟨⟨q⟩⟩ = ℤ/4); over ⟨q, p²⟩, ⟨p²⟩ and ⟨q, p⁴⟩ it exceeds
3·10⁶ cosets, although their images in Q have index 18, 162 and 36. If H₄ = Q these indices would be 18, 162, 36 in H₄ too.
Like R35's overflow over ⟨q⟩ (index 108 in Q) this points to H₄ ≠ Q but proves nothing (enumerations of small index can
overflow), and **ord q is open**. A proof that
K₉ = 1 (a completed coset enumeration of H₄ over ⟨q⟩, index 108, with a stronger enumerator, or of K₉'s 6-generator
presentation) gives ord q = 9; any finite quotient of K₉ gives q⁹ ≠ 1 (but not ord q = ∞).

**Meaning for the programme.** By R35 Corollary 2.3, for every m the level-m quotient ⟨x, y ∣ u′, R^m⟩ of the root coordinate
u′ is cyclic iff q has finite order in H_m. So: ord q < ∞ in H₄ ⟺ level 4 closes for the root coordinates of L24_53 and L20_5 by
the coordinate route (ord q = 9 would even give a finite certificate: a coset table); ord q = ∞ ⟺ ⟨q, p²⟩ ≅ BS(1,2) embeds and
those coordinates cannot close level 4 by any coordinate-route argument. The E(n) candidates are not affected either way: H₄
concerns the coordinate (level) route, while E(n)'s chirality status is §1.

## 3. Leads for Round 45

1. **The bridge lemma for E(n).** With Theorem U the closure is n-independent; what separates it from Ŝ(E(n)) = D is a
   proof that every bridge of E(n) passes through the closure's classes (or a bound on bridge lengths in terms of the closure's
   caps). The symbolic engine (`famsym`/`spawnsym`) can now test larger caps uniformly (L + 4 took 27 min for all classes).
2. **Close the two inputs of Theorem U**: (a) seeds for all n by an r25orb-type orbit enumeration within excess 12 in the run
   calculus (the seeds differ from the base pair by one frozen move); (b) the T(2,5) Lemma E margin for all n by a symbolic
   normal form in ℤ/5 ∗ ℤ/2 (powers of fixed words with bounded cancellation; the data say 16n − 45).
3. **H₄**: decide K₉ = 1 — a dedicated Todd–Coxeter (ACE-style, HLT + lookahead) enumeration of H₄ over ⟨q⟩ (index 108 if
   H₄ = Q), or KBMAG on K₉'s 6-generator presentation; or a finite quotient of K₉ (it must have a non-abelian simple section
   that is not PSL(2, q), Proposition 2.1, and permutation degree > 16, R40).

## 4. Files and reproduction

Programs (all new this round; `round43_en_bnsym2.py` and `round40_en_*` are imported or run unchanged):

* `experiments/round44_en_famsym.py` — symbolic components at cap 2n + OFF on a region (Round 43 engine + (D′) moves +
  symbolic torus test); `--check n1,…` compares with the brute-force balls (needs the binary `bball` in SIGDIR/..).
* `experiments/round44_en_bball.cpp` — independent brute-force frozen ball (all rotation pairs; input lines "W s C").
* `experiments/round44_en_spawnsym.py` — spawn closure, seeds and frame cosets, symbolically.
* `experiments/round44_en_spawnconc.py` — concrete spawn check at one n (no run calculus).
* `experiments/round44_en_torussym.py` — T(2, 2n − 1) layer symbolically (sympy); mode `t25` for the T(2,5) layer.
* `experiments/round44_en_h4k9.g`, `experiments/round44_en_h4mult.g`, `experiments/round44_en_h4cosets.g` — GAP: K₉'s
  presentation; Schur multipliers; coset enumerations of H₄ over subgroups.

Outputs: `results/round44_en_famsym_L.txt`, `results/round44_en_famsym_L4.txt`, `results/round44_en_spawn_L.txt`,
`results/round44_en_spawnconc.txt`, `results/round44_en_torus_L.txt`, `results/round44_en_h4.txt`,
`results/round44_en_closure_inputs.tar.gz` (closure signatures, class dumps, run logs and seeds for n = 15, 16, 17; unpack in
`$SC` to skip the first step below).

Reproduction (`$SC` any work directory; times on the shared 4-core machine):

```
g++ -O2 -march=native -std=c++17 -o $SC/open40 experiments/round40_en_open.cpp
g++ -O2 -std=c++17 -o $SC/bball experiments/round44_en_bball.cpp
mkdir -p $SC/runs; for n in 15 16 17; do python3 -B experiments/round40_en_seeds.py $n $SC/runs/en${n}_s12.seeds
  WD=$SC bash experiments/round40_en_run.sh $PWD/experiments $n und; done                      # 15 s each
python3 -B experiments/round44_en_famsym.py $SC/runs 17 22 12 0 --check 15,16,17                 # 4.3 min
python3 -B experiments/round44_en_famsym.py $SC/runs 17 26 18 9 --check 18,20                    # 27 min
python3 -B experiments/round44_en_spawnsym.py $SC/runs 17 12                                     # 2.5 min
python3 -B experiments/round44_en_spawnconc.py $SC/runs 17 25 $SC/bball                          # 7.5 min
python3 -B experiments/round44_en_torussym.py $SC/runs 17 12                                     # 2 min
python3 -B experiments/round44_en_torussym.py t25 $SC/runs 17 12 12,13,14,15,16,17,18,19,20,21,22,25,30,40,60
gap -q -o 2g experiments/round44_en_h4k9.g < /dev/null; gap -q -o 2g experiments/round44_en_h4mult.g < /dev/null
gap -q -o 1500m experiments/round44_en_h4cosets.g < /dev/null
```
