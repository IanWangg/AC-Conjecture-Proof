# Round 45, track `en`: the bridge lemma for E(n) made precise; Theorem U's input (b) proved, (c) settled for all n; Theorem U one height up; K₉ searches

> **Erratum (Round 47).** The "third torus family" reported below (the T(2,5) family with a 52-syllable key, χ = −724, weight 73) is an artifact of a packing overflow in the Round 40 engine: start words of more than 60 letters were stored in 128 bits and unpacked as different words. It is not known to meet E(n) for any n. See [round-47-en.md](round-47-en.md) rows 6–7 and §3.2.

No disproof is claimed. Labels: Lean (theorem name) / proved / computed (reproduction command + independent second check) /
conjectured / heuristic / external / open. Programs `experiments/round45_en_*`, outputs `results/round45_en_*`, Lean
`lean/ACResearch/Round45/EnTorus.lean`. `$SC` is any work directory (this round `/tmp/claude-0/s/481689775154/scratchpad/en45`;
the Round 40/44 closure inputs for n = 15, 16, 17 are unpacked from `results/round44_en_closure_inputs.tar.gz` into `$SC/runs`).

Notation as in Rounds 40–44: E(n) = (R_n, W_E), R_n = xⁿyx^{1−n}y (T(2, 2n−1)), W_E = xyXYYYXYYYXyxyyy (T(2,5)); D the local
group (order 12); f₀ = Fam(R_n, [W_E]), f₁ = Fam(W_E, [R_n]) the base torus families; Cl(n, c) the undirected closure of
`experiments/round40_en_run.sh … und` with wl = bwl = 2n + 20 + c, L = 2n + 22 + c, family test at L + 4, seeds of excess ≤ 12
(c = 0 is the closure of Rounds 37–44).

## 0. Results

| # | statement | label |
|---|---|---|
| 1 | **Theorem U input (b), the T(2,5) Lemma E margin, holds for every n ≥ 12.** For every n ≥ 8 the Lemma E weight of the re-entry key of each of the 356 T(2,5) end states, and of the base family f₁'s key, is **exactly 18n − 23**, so for n ≥ 12 the bound exceeds L = 2n + 22 by 16n − 45 ≥ 147 (Round 44 had this at 15 values of n). Corollary: the x⁵y² hub separation holds for every n ≥ 12. | proved (§2.1: Lemma J, a junction lemma for free products, plus junction certificates computed for all 3,560 (end state, n mod 10) cases and for f₁); arithmetic **Lean** `t25_margin`, `t25_margin_eq`; second check: concrete bound and concrete cyclic normal form agree with the symbolic ones at every n ≤ 70 |
| 2 | **Theorem U input (c), the family-test elements, for every n ≥ 12, in a stronger form**: each of the 1,919 non-torus classes has μ(Stab W) = 1 for every n ≥ 12 (symbolic minimal levels of 8 or 16 words, no non-trivial loop, no two level words coincide at any integer n ≥ 12), so their family-test elements are I; the 8 elements of the two torus classes are ±I and ±[[1, −1], [0, −1]] ∈ D for every n. Also **no two of the 1,921 symbolic class words coincide at any n ≥ 12**, so the closure has one component per class for every n (Round 44 compared n = 15, 16, 17). | computed (`round45_en_stabsym.py`; McCool's theorem, external) + **Lean** `torus_famtest_big`, `torus_famtest_five`, `frame_big_invol`; second check: independent string-based level graphs at n = 12–17, 25, 40 |
| 3 | **Theorem U input (a), seed completeness, is not proved**; sharp statement S(n) and its place (the excess-12 slice of the torus-adjacent half BL-T of the bridge lemma) in §2.3. With rows 1–2, **Theorem U rests only on (a)** for n ≥ 14 (S(n) is computed for n ≤ 13). | open (sharp statement) |
| 4 | **The bridge lemma, made precise.** Bridges, heights and the closures Cl(n, c) are defined in §1.1. Proposition 1.1: Ŝ(E(n)) = D ⟺ Cl*(n, c) is consistent for every c ≥ 0. So a bridge lemma strong enough to give Ŝ(E(n)) = D is equivalent to it; a lemma that reduces it to one height must be plateau peak reduction PR plus exhaustiveness EX (Proposition 1.2, via R37 Lean `theoremR_plateau`), and EX reduces to the torus-adjacent statement BL-T. | proved (§1.1–1.3) |
| 5 | **The two naive forms of the bridge lemma are false at the closure's caps.** (i) "Every bridge passes through the closure's 1,919 classes": Cl(n, 2) has 8,047 classes and 8,791 end states, 6,671 of them in classes outside the 1,921 (n = 9–16). (ii) "Cl(n, 0) is exhaustive for its own low region": 366 classes of WL ≤ 2n + 20 lie in Cl(n, 2) but not in Cl(n, 0) for every n = 9–16 (150 with a T(2,5) partner, 216 with T(2, 2n−1) partners only); at c = 4: 509, 632, 753, 992, 1,112 for n = 9, 10, 11, 13, 14. | computed (§1.4; C++ closure engine, own comparison script) |
| 6 | **Where the defect sits: at the torus layer only.** In every computed raised closure every class of WL ≤ 2n + 20 missing from Cl(n, 0) has a torus end state in its own component (0 exceptions in 13 comparisons: c = 2, n = 9–16; c = 4, n = 9, 10, 11, 13, 14). So within these windows the failure of EX is a failure of BL-T, and no BL-N (peak-reduction) violation occurs. The torus families met are f₀, f₁, plus one further T(2,5) family in Cl(11, 4) (separated exactly, no escape). | computed (§1.4–1.5) + proved (the decomposition, §1.3) |
| 7 | **Raised-cap closures, all consistent; Theorem U one height up.** Cl(n, 2), n = 9–16: 8,047 classes, 8,791 end states, 8,054 family-test triples, identical for every n; and **for every n ≥ 12, Cl(n, 2) is one symbolic closure** (23,521 symbolic spawn edges; T(2,5) layer with Lemma E bound exactly 18n − 23 by Lemma J; μ(Stab W) ⊆ {±I}; T(2, 2n − 1) layer: one symbolic key, reflections and coincidence elements constant in D), modulo seed completeness: no bridge of height ≤ 2 carries an element of Ŝ ∖ D for any n ≥ 9. Cl(n, 4), n = 9, 10, 11, 13, 14: 29,550 … 35,268 classes, all consistent, **not n-independent** (≈ 1,138 classes per unit of n); Cl(12, 4) aborted (3 GB limit). | computed (finite bounds, not finiteness; §1.5–1.6) + proved (Lemma J part) + **Lean** `t25_margin_c2` |
| 8 | **K₉ / ord q: not decided.** H₄′ = ⟨x, y ∣ TxT⁻¹ = x⁴, TyT⁻¹ = y⁴⟩, T = y²x²yx (re-derived), and any homomorphism of H₄′ with x⁹ ≠ 1 or y⁹ ≠ 1 proves K₉ ≠ 1. An exhaustive search over 200 finite groups (A₅–A₁₀, PSL(2, r) for all prime powers 4 ≤ r ≤ 127, 13 further simple groups incl. M₁₁, M₁₂, M₂₂, Sz(8), PSL(3,7), and the 142 perfect groups of order ≤ 30,000) finds **no** such homomorphism: all images are 3-groups of order ≤ 81. HLT enumerations of H₄′ over ⟨⟩, ⟨x⟩, ⟨y⟩ overflow at 2·10⁷ cosets. | proved (Lemma 3.1, Corollary 3.2) + computed (GAP, §3.2) + heuristic (overflow) + open |

## 1. The bridge lemma for E(n) (question 1)

### 1.1 Definitions

* **States, frames.** 𝒜₀ = 𝒜₀(E(n)) is the AC class of E(n); states are unordered pairs of cyclic words up to inversion.
  Aut F₂ acts through μ: Aut F₂ → GL₂(ℤ) (IA(F₂) = Inn(F₂)). A state S ∈ Aut·𝒜₀ with γS ∈ 𝒜₀ has the frame Ŝ μ(γ)⁻¹; the
  closures track frames modulo D on the left. Ŝ(E(n)) = μ{σ : σE(n) ~AC E(n)} ⊇ D, and D (order 12) is maximal finite.
* **Families, torus layer.** Fam(W, [s]) = {(W, s′) : s′ ~ s^{±1} in G_W} (R30 Lemma D). A *torus family* has a T(2,·) frozen
  word; it is described exactly by its Lemma K key (Round 30 Theorem T). 𝒯 denotes the set of torus families of 𝒜₀; the base
  families are f₀, f₁.
* **Bridges.** A *bridge* is a sequence of states S₀, …, S_k of Aut·𝒜₀ (consecutive states differ by one elementary AC move,
  frames carried along) such that S₀ and S_k contain a T(2,·) relator and S₁, …, S_{k−1} contain none. It decomposes into
  maximal segments with one relator frozen; the number of non-torus frozen words is its *family length*. Every AC path from
  E(n) to a state of 𝒜₀ is a concatenation of moves inside torus families and of bridges.
* **Height.** A state (W, s) with W frozen and non-torus has complexity κ(W, s) = (WL(W), |s|_W), |s|_W the length of the
  partner in the closure's canonical (Whitehead-minimal) frame of W. The *region* R_c(n) is {κ ≤ (2n + 20 + c, 2n + 22 + c)};
  a bridge has height ≤ c if all its non-torus states lie in R_c(n).
* **Closures.** Cl(n, c) is the closure of `round40_en_run.sh` with these caps; Cl*(n, c) the same without the engine's
  safety limits (depth 60, 3·10⁶ nodes, 2,000-letter spawn cap, family budgets). Every completed run reported here hit none of
  these limits, so Cl(n, c) = Cl*(n, c) for them (Cl(12, 4) aborted for lack of memory and is not used). Cl(n, c) is *consistent* if it reports no end state with reflection outside D,
  no frame or torus-key coincidence outside D, and no family-test element outside D (then FAMOPEN = FAMESC = 0).

### 1.2 Cap exhaustion (proved)

**Proposition 1.1.** (i) If Cl*(n, c) is inconsistent, then Ŝ(E(n)) ⊋ D, so Ŝ(E(n)) is infinite and E(n) is eliminated.
(ii) If Ŝ(E(n)) ≠ D, then Cl*(n, c) is inconsistent for all large c. Hence **Ŝ(E(n)) = D ⟺ Cl*(n, c) is consistent for
every c ≥ 0.**

*Proof.* (i) Each recorded frame is a true frame (every step is an AC move or an automorphism with its μ recorded); an end
state with reflection outside D gives μ of the hidden reflection, an element of Ŝ ∖ D (R28 §1, R37 Lemma Λ); a coincidence
gives two frames of one state, whose ratio lies in Ŝ; a FAMESC connection is Lemma D. D is maximal finite in GL₂(ℤ).
(ii) By R28 Theorem 1.1 some reachable T(2,·) relator t has hidden reflection outside D, in E(n)'s frame. Fix an AC path
E(n) = S₀, …, S_k ∋ t. Moves inside a torus family are enumerated exactly by the closure (Lemma K keys; partners listed up to
normal-frame length L), moves inside a non-torus family Fam(W, ·) are inside the undirected frozen ball of cap L in W's
canonical frame once W is a node, and a change of the frozen relator is a spawn (new frozen word of WL ≤ bwl) or a torus
re-entry. The path has finitely many states, so for c larger than all WL's and partner lengths along it (in the respective
frames) every S_j is recorded with its true frame; the base families are entered by re-entry from the seeds' end states
(both base keys occur in every closure run). The end state carrying t is then reported with its reflection outside D. ∎

So "the bridge lemma" in the form needed for Ŝ(E(n)) = D (every bridge, of every height, keeps the frames in D) **is
equivalent to Ŝ(E(n)) = D**, i.e. to the disproof of AC for E(n) (as Round 37 found for base-family uniqueness). A lemma
*toward* it must reduce the infinitely many heights c to one.

### 1.3 The reduction: peak reduction plus exhaustiveness (proved), and its two halves

Let 𝒱_c = R_c(n) ∪ 𝒯 (torus families count as low: they are decided exactly by keys).

* **PR(n, c₀)** (plateau peak reduction, R37 `PlateauReduction` for κ relative to 𝒯): two vertices of 𝒱_{c₀} joined by a path
  in the family graph of 𝒜₀ are joined by a path inside 𝒱_{c₀}.
* **EX(n, c₀)** (exhaustiveness): Cl*(n, c₀) contains every vertex of 𝒱_{c₀} that is joined to f₀ inside 𝒱_{c₀}.

**Proposition 1.2.** PR(n, c₀) ∧ EX(n, c₀) ∧ (Cl*(n, c₀) consistent) ⟹ Ŝ(E(n)) = D.

*Proof.* R37 Lean `theoremR_plateau` with V the family graph, G = Aut F₂ acting through μ, v₀ = f₀ (κ is Aut-invariant, so
σv₀ ∈ 𝒱_{c₀} for every σ): PR joins f₀ and σf₀ inside 𝒱_{c₀}, EX puts that path into the closure, and consistency is the
labelling hypothesis (i)–(iii) of the theorem; so μ(σ) ∈ D for every σ ∈ Stab_AC(E(n)). ∎

EX itself splits along the torus layer. The closure explores non-torus families exhaustively within the caps by construction
(undirected balls, every spawn with WL ≤ bwl); it enters the non-torus world from 𝒯 only through (1) the seeds, the base-family
states of pair excess ≤ 12 (r25orb), and (2) partners of torus families of *normal-frame* length ≤ L. A neighbour (t, W) of 𝒯
with W non-torus and WL(W) ≤ bwl, short in W's frame but long in t's normal frame and of excess > 12, is in 𝒱_{c₀} but reached
by neither. Hence EX(n, c₀) ⟸ **BL-T(n, c₀)**: *every non-torus W with WL(W) ≤ 2n + 20 + c₀ that is a partner of a torus word
in a family of 𝒯 met by the closure is a class of Cl*(n, c₀)* (seed completeness, input (a) of Theorem U, is the excess-12
part of BL-T). PR(n, c₀) is **BL-N**, peak reduction above the torus layer. So the bridge lemma for E(n), in the only form
that can be a lemma, is **BL-T ∧ BL-N** at one height c₀.

### 1.4 Testing the forms of the lemma at n = 9–16 (computed)

`experiments/round40_en_run.sh … und` with `WLX = 2n + 20 + c`, `LX = 2n + 22 + c` (`$SC/capr/batch.sh`, c = 2, 4), compared
with Cl(n, 0) by `experiments/round45_en_lowcmp.py` (classes, WL, component minima, end states).

* **Naive form (i), "every bridge passes through the closure's 1,919 classes": false.** Cl(n, 0) ⊆ Cl(n, 2) (class sets nested),
  but Cl(n, 2) has 8,047 classes and 8,791 end states; 6,671 end states lie in the 6,126 new classes, i.e. they are reached by
  bridges of height 2 through classes outside the 1,919 (n = 9–16, identical counts).
* **Naive form (ii), "EX(n, 0)": false.** Classes of WL ≤ 2n + 20 in Cl(n, c) but not in Cl(n, 0):

  | c | n = 9 | 10 | 11 | 12 | 13 | 14 |
  |---|---|---|---|---|---|---|
  | 2 | 366 | 366 | 366 | 366 | 366 | 366 |
  | 4 | 509 | 632 | 753 | (aborted) | 992 | 1,112 |

  (c = 2 at n = 15, 16, against the Round 40/44 closures Cl(15, 0), Cl(16, 0): also 366, with the same split.)

  At c = 2 (the same for every n = 9–16) their WL − 2n is 15, 17 or 19 (12 + 44 + 94 = **150 classes with a T(2,5) end state**
  in their component, 120 of them also with a T(2, 2n − 1) one) or 18, 20 (36 + 180 = **216 classes with T(2, 2n − 1) end
  states only**); in every case the least partner of the component has the length of the shortest torus partner (16, resp.
  2n + 1). Example (n = 12): W = x¹¹yX⁸YxYXy³Xy³XYxY²X⁴y (WL = 2n + 17) with the T(2,5) partner xyXyyyXyxYYYxYYY. At c = 4,
  n = 9: 215 T(2,5)-side + 294 T(2, 2n − 1)-only classes.
* **Where the defect sits (BL-T, not BL-N).** In every case above, **every** missing low class has a torus end state in its own
  component (`round45_en_lowcmp.py`: "NOT adjacent to the torus layer: 0"). The torus families the runs meet are the two base
  families f₀, f₁ (every run except Cl(11, 4), which meets one more T(2,5) family, §1.5); every other torus state met is
  reported as a re-entry into a known family. So every low class that the Round 37 caps miss is a direct neighbour of the
  torus layer 𝒯 (for c = 2: of f₀ or f₁): the failure of EX(n, 0) is a failure of BL-T only, and **no BL-N violation** (a low
  class at distance ≥ 2 from 𝒯 reachable only through higher states) occurs in these windows. For the T(2,5)-side neighbours
  |W| + |t| − (2n + 17) = 14, 16, 18 (an upper bound for the pair excess; the seeds have excess ≤ 12); for the T(2, 2n − 1)-side
  ones it is 2n + 2 or 2n + 4, i.e. they are long in every frame in which their torus partner is short.

These are finite computations: they do not prove BL-N, and they show that BL-T needs a genuinely new enumeration (by WL of the
partner, not by normal-frame length or pair excess).

### 1.5 Raised-cap closures (computed; bounds, not finiteness)

`python3 -B experiments/round45_en_caprsum.py $SC/capr/runs 9,10,11,12,13,14 0,d2,d4` (`results/round45_en_capr.txt`) on the runs
of §1.4, and on Cl(15, 2), Cl(16, 2) (work directory `$SC/c2sym`), each under `ulimit -v 3000000`:

| c | n | nodes | classes | T(2,·) end states: T(2, 2n−1) + T(2,5); reflection ∉ D | family-test triples; g ∉ D | exact torus families | time |
|---|---|---|---|---|---|---|---|
| 0 | each of 9–14 | 2,791 | 1,921 | 1,764 + 356 = 2,120; 0 | 1,927; 0 | 2 | 11–21 s |
| 2 | each of 9–16 | 11,789 | 8,047 | 7,010 + 1,781 = 8,791; 0 | 8,054; 0 | 2 | 34–73 s |
| 4 | 9 | 44,237 | 29,550 | 25,552 + 6,196 = 31,748; 0 | 29,560; 0 | 2 | 155 s |
| 4 | 10 | 45,524 | 30,716 | 26,392 + 6,591 = 32,983; 0 | 30,725; 0 | 2 | 174 s |
| 4 | 11 | 46,786 | 31,855 | 27,216 + 6,972 = 34,188; 0 | 31,872; 0 | 3 | 321 s |
| 4 | 12 | aborted: `std::bad_alloc` under the 3 GB limit after 392 s (node 33,500) | | | | | |
| 4 | 13 | 49,304 | 34,130 | 28,864 + 7,731 = 36,595; 0 | 34,139; 0 | 2 | 333 s |
| 4 | 14 | 50,564 | 35,268 | 29,688 + 8,111 = 37,799; 0 | 35,277; 0 | 2 | 355 s |

In every completed run: frame coincidences and torus-key coincidences outside D: 0; FAMESC = FAMOPEN = 0; HUBESC = HUBOPEN = 0;
no node left unprocessed; Cl(n, 0) ⊆ Cl(n, c) as class sets. The c = 0 counts are those of Rounds 40/44.

* Cl(n, 0) has identical counts for n = 9–14 (as Theorem U predicts) and so has Cl(n, 2) for n = 9–16 (§1.6). **Cl(n, 4) is not
  n-independent**: about 1,138 more classes per unit of n (n = 10–14), and the low classes missing from Cl(n, 0) grow by about
  120 per unit of n (509, 632, 753, –, 992, 1,112 for n = 9, 10, 11, 13, 14; all torus-adjacent). The growth sits in classes
  with runs of intermediate length 6 ≤ r ≤ n − 6 (3,572 at n = 13, 4,715 at n = 14, while the classes without such runs stay
  at 30,558 and 30,553), e.g. x^{n−1}yx⁶yX^{n−1}yX⁴y³xy³xYXY³ (n = 14); the range of intermediate lengths grows with n. So at
  cap L + 4 the closure contains families with a second parameter (heuristic reading of these counts), and a symbolic
  Cl(n, 4) needs Round 43's two-parameter engine, unlike Cl(n, 0) and Cl(n, 2) (§1.6).
* **Cl(11, 4) meets a third torus family**: the hub x⁵y² is met at two nodes, in f₁ and in a T(2,5) family with a Lemma K key
  of 52 syllables, Lemma E weight 73 and χ = −724 (f₁: 118 syllables, weight 175 at n = 11); in both, the Lemma-S partner
  xyxyxY (R ∉ D) is separated exactly (HUBSEP: keys differ). This is consistent (no elimination), but it shows that the torus
  layer met at larger caps is not only {f₀, f₁}: BL-T must be stated for every torus family met, and that family is not
  met at n = 9, 10, 13, 14 (c = 4).
* The bound these runs give: no bridge of height ≤ 2 (n = 9–16) or ≤ 4 (n = 9, 10, 11, 13, 14) carries an element of
  Ŝ ∖ D. They prove nothing about larger heights (Proposition 1.1).

### 1.6 Cl(n, 2) for every n (computed, symbolic)

Cl(n, 2) has the same counts for n = 9–16 (§1.5). Round 44's symbolic machinery was run at the raised caps on Cl(14, 2),
Cl(15, 2), Cl(16, 2), with n₀ = 16 (the largest n that the engine's 60-letter family test allows at c = 2) and N₀ = 12
(`results/round45_en_c2sym.txt`). `round45_en_capsym.py` substitutes only the cap constants into R44's `spawnsym` and
`torussym`; with the Round 37 caps it reproduces `results/round44_en_spawn_L.txt` exactly (regression, same file).

* **Components, spawns, seeds** (`round45_en_capsym.py $SC/c2sym/sigs 16 12 24 22`, 650 s): all 8,045 non-torus class words
  are symbolic (literal at n = 14, 15; frame cosets constant), every component is region-uniform for n ≥ 12, the 8,791 torus
  words are 7,010 T(2, 2n − 1) words (a + b constant) and 1,781 constant T(2,5) words, all **23,521 spawn edges** land in the
  symbolic target component (for every attaining level automorphism), and the 4 seed nodes are matched. No non-uniform
  comparison, no missing class or partner.
* **T(2,5) layer** (`round45_en_t25nf.py $SC/c2sym/sigs 60 16 24`, 80 s): 1,781 end states with 4 torus words t (two of
  length 16 as before, and xyXyXyyXyXyxYYxYxYY, xyxyXYYXYXYYXyxyxyy), all 17,810 (end state, residue) cases certified by
  Lemma J with (A, B) = (18, −23), n₁ ≤ 10: the Lemma E bound is again exactly 18n − 23, and exceeds L = 2n + 24 by 16n − 47 ≥
  145 for n ≥ 12 (**Lean** `t25_margin_c2`). Second check (concrete, n ≤ 60): 0 mismatches.
* **Family tests** (`round45_en_stabsym.py $SC/c2sym/sigs 16 12 12,13,16`, 2 min): no two of the 8,047 class words coincide at
  any n ≥ 12 (23,219 same-necklace pairs); minimal levels of 8 (8,039 classes), 16 (5) or 4 (1) words; μ(Stab W) = 1 except for
  one class (x^{n−2}y³XyxY³xY³X^{n−3}Y³xY³xyXy³ at n₀ = 16) with μ(Stab W) = {±I}; so the 8,046 non-torus triples have g ∈ {±I}
  ⊂ D (+ the 8 torus-class triples of §2.2: 8,054, as the C++ family test counts). Concrete second check at n = 12, 13, 16:
  identical.
* **T(2, 2n − 1) layer** (`round45_en_capsym.py torus $SC/c2sym/sigs 16 12 24`): all 7,010 T(2, 2n − 1) end states have a
  constant reflection in D, they share **one symbolic key** (22 syllables in ℤ/(2n − 1) ∗ ℤ/2, χ = 1), the Lemma E bound exceeds
  L = 2n + 24 for every n ≥ 12, and every key-coincidence element g = F₂′F₁′⁻¹ is a constant matrix in D (590 s).

So, modulo S(n) (as for c = 0) and the same lemmas, **for every n ≥ 12 the cap-raised closure Cl(n, 2) is one symbolic closure,
and it is consistent**; with the direct runs for n = 9–11, no bridge of E(n) of height ≤ 2 carries an element of Ŝ(E(n)) ∖ D,
for any n ≥ 9. This is Theorem U one height up (computed); like Theorem U it bounds heights, it does not prove Ŝ(E(n)) = D
(Proposition 1.1).


## 2. Theorem U's inputs (question 2)

Theorem U (R44): for every n ≥ 12, Cl(n, 0) is the specialisation of one symbolic closure (1,919 non-torus classes and the two
torus classes x⁵y², x^{2n−1}y²; 5,536 spawn edges; 2,120 end states, 1,764 T(2, 2n − 1) + 356 T(2,5); 1,927 family-test
triples), modulo (a) seed completeness, (b) the T(2,5) Lemma E margin, (c) the constancy of the family-test elements.

### 2.1 Input (b): the T(2,5) Lemma E margin (proved)

Setting (R44 §1.4). A T(2,5) end state (W, t) re-enters the torus family of (x⁵y², ν(W)), ν ∈ Aut F₂ with ν(t) = x⁵y². Its
Lemma K key is the cyclic normal form of ν(W) in Ḡ = ℤ/5 ∗ ℤ/2 (with χ), and Lemma E (R36) bounds the length of every member
of the family from below by ℓ(ν(W)) = Σ_{x-syllables x^r} min(r, 5 − r) + #(y-syllables), computed on that cyclic normal
form. Input (b) is ℓ > L = 2n + 22. The 356 end states have symbolic W (x-runs a·n + c, a ≥ 1; y-runs constant) and two
constant torus words t, with fixed ν (found by R44's BFS, checked: ν(t) = x⁵y²):

* t = xyXYYYXYYYXyxyyy (= W_E): ν(x) = XXYxyxxyxxxyxxyxx, ν(y) = XXYXXYXyxx;
* t = xyXyyyXyxYYYxYYY: ν(x) = xyxxyxxyxx, ν(y) = yxx.

**Lemma J (junction lemma; proved).** Let Ḡ = A ∗ B, write nf for the normal form (reduced syllable sequence) and U + V for
the concatenation of syllable sequences. Let H, H′ be cyclically reduced of syllable length ≥ 2, C ∈ Ḡ, m ≥ 1, and
J := nf(H^m C H′^m). Suppose
(J1) nf(H^{m+1} C H′^m) = H + J and (J2) nf(H^m C H′^{m+1}) = J + H′.
Then nf(H^M C H′^{M′}) = H^{M−m} + J + H′^{M′−m} for all M, M′ ≥ m. More generally, let
w = H₁^{N₁}C₁H₂^{N₂}C₂ ⋯ H_k^{N_k}C_k (a cyclic word, indices mod k) with every triple (H_i, C_i, H_{i+1}) satisfying (J1),
(J2) for one m, and N_i ≥ 2m for all i. Then the cyclic normal form of w is the cyclic concatenation
J₁ + H₂^{N₂−2m} + J₂ + ⋯ + J_k + H₁^{N₁−2m}, J_i = nf(H_i^m C_i H_{i+1}^m). Hence its Lemma E weight is exactly
Σ_i wt(J_i) + Σ_i (N_i − 2m) wt(H_i).

*Proof.* A concatenation of normal forms is a normal form iff at each junction the two adjacent syllables lie in different
factors. (J1) says that H + J is reduced (otherwise the last syllable of H and the first of J would merge or cancel and the
normal form would not be the literal concatenation); likewise (J2) for J + H′; H + H and H′ + H′ are reduced because a
cyclically reduced element of syllable length ≥ 2 begins and ends in different factors. So H^{M−m} + J + H′^{M′−m} is reduced;
it represents H^{M−m}(H^m C H′^m)H′^{M′−m} = H^M C H′^{M′}, and normal forms are unique. Cyclic case: conjugating by H₁^m,
w ~ H₁^{N₁−2m}(H₁^mC₁H₂^m)H₂^{N₂−2m}(H₂^mC₂H₃^m) ⋯ (H_k^mC_kH₁^m), the cyclic product of the blocks H_i^{N_i−2m} and J_i. All
junctions H|H, H_i|J_i, J_i|H_{i+1} are reduced as above. If N_{i+1} = 2m, J_i meets J_{i+1}: the last syllable of J_i is not in
the factor of the first syllable of H_{i+1} (J2), the first syllable of J_{i+1} is not in the factor of the last syllable of
H_{i+1} (J1), and these two factors of H_{i+1} differ; with two factors, the last syllable of J_i and the first of J_{i+1} lie in
different factors. So the cyclic concatenation is cyclically reduced, hence (conjugacy theorem for free products) it is the
cyclic normal form up to rotation. The weight is additive over a reduced concatenation. ∎

**Application** (`python3 -B experiments/round45_en_t25nf.py $SC/runs 70`, 18 s, `results/round45_en_t25nf.txt`). For each end
state and each residue ρ of n mod 10: write ν(x) = p h p⁻¹ with h cyclically reduced. If h has syllable length ≥ 2
(hyperbolic), the run x^{an+c} gives the block p h^{an+c} p⁻¹; otherwise (elliptic) it gives p h^{(aρ+c) mod ord h} p⁻¹, a
constant on the residue class; y-runs and short runs are constants. After folding, ν(W) is cyclically ∏ H_i^{N_i} C_i with
N_i = a_i n + c_i. The program finds the least m for which (J1), (J2) (and nf(H^{m+1}CH′^{m+1}) = H + J + H′) hold at every
junction, and returns ℓ = A n + B for n ≥ n₁ := max_i ⌈(2m − c_i)/a_i⌉.

Result: **all 356 end states × 10 residues (3,560 cases) are certified; every case has k = 2 hyperbolic blocks, m ∈ {1, 2, 3},
n₁ ≤ 8 and (A, B) = (18, −23).** The base family f₁ itself (key ν(R_n), R_n = xⁿyx^{1−n}y, ν for t = W_E) gives (18, −23) on
every residue with n₁ = 3.

**Theorem 2.1 (proved; Lemma J + the computed certificates).** For every n ≥ 8, the Lemma E bound of the re-entry family of each
of the 356 T(2,5) end states, and of the base family f₁, is exactly 18n − 23. Hence for every n ≥ 12 the bound exceeds
L = 2n + 22 by 16n − 45 ≥ 147 (Lean `t25_margin_eq`, `t25_margin`): **input (b) holds for every n ≥ 12.**

Second check (independent of Lemma J): at every n ≤ 70 (all residues, n ≥ max(12, n₁)) R44's concrete `gbar_bound_conc` on
ν(W_n) equals 18n − 23, and the explicit word J₁H₂^{N₂−2m} ⋯ is cyclically reduced and equals the concrete cyclic normal form
up to rotation and inversion: 0 mismatches (also for f₁'s key, n = 3–70). The closure runs' own Lemma K key of f₁ (exact torus
family 2 in the logs) has weight 139, 175, 193, 211, 229 = 18n − 23 at n = 9, 11, 12, 13, 14.

**Corollary 2.2 (the x⁵y² hub test for every n).** R44 noted that the hub test (the Lemma-S partner xyxyxY, R ∉ D, is
separated from the hub family because their cyclic syllable lengths in Ḡ differ) holds whenever the hub family's normal form
has more than 6 syllables. The hub family met by every run is f₁, whose key has weight 18n − 23 and therefore at least
(18n − 23)/2 > 6 syllables (each syllable has weight ≤ 2). So the hub separation holds for every n ≥ 12. (proved, given that
the hub family is f₁, which is part of the computed symbolic closure.)

### 2.2 Input (c): the family-test elements, for every n (computed, stronger form)

`python3 -B experiments/round45_en_stabsym.py $SC/runs 17 12 12,13,14,15,16,17,25,40` (`results/round45_en_stabsym.txt`, 2 min):

* **(A) No coincidences of class words.** The 1,921 symbolic class words (parsed at n₀ = 17; literal at n = 15, 16 by R44's spawnsym, rerun in §1.6) are
  grouped by letter necklace; for each of the 2,756 pairs in a common group the program solves the linear conditions "equal
  run lengths after a rotation (and inversion)" over the integers n ≥ 12: **no pair coincides at any n ≥ 12.** So the closure
  has exactly one component per class for every n ≥ 12 (R44 compared n = 15, 16, 17 only).
* **(B) Stabilisers.** For each of the 1,919 non-torus classes the minimal level (the Whitehead-minimal words of Aut·W) is built
  symbolically: vertices the level words, edges the Whitehead automorphisms of length change 0 and the 8 signed permutations;
  μ(Stab W) is generated by the loop elements μ(path(v))⁻¹ μ(e) μ(path(u)) (McCool's theorem, external). Result: levels of 8
  (1,916 classes) or 16 (3 classes) words, **every loop element trivial, μ(Stab W) = 1** — valid for every n ≥ 12 because no two
  level words coincide at any integer n ≥ 12 (checked as in (A)).
* **(C) Family-test elements.** A triple (component, component, τ), τ ∈ Stab W, has g = F μ(τ) F⁻¹ (F the component's frame).
  For the 1,919 non-torus classes μ(τ) = I, so g = I. For the two torus classes μ(Stab x^P y²) = {±I, ±ρ_P}, ρ_P = [[1, −P],
  [0, −1]], with the constant frames F = [[1, −3], [0, −1]] (P = 5) and F = [[1, −n], [0, −1]] (P = 2n − 1) recorded by the
  closure: F ρ_P F⁻¹ = [[1, −1], [0, −1]] ∈ D for every n (**Lean** `torus_famtest_five`, `torus_famtest_big`, with
  `frame_big_invol`: [[1, −n], [0, −1]]² = I). So all 1,919 + 8 = 1,927 triples have g ∈ D for every n ≥ 12.

Second check (independent code: a string-based level graph on the concrete words): at n = 12, 13, 14, 15, 16, 17, 25, 40,
all 1,919 classes have the same μ(Stab W) (trivial) and the same level sizes {8: 1,916, 16: 3}.

### 2.3 Input (a): seed completeness (open; sharp statement)

**Statement S(n).** R37's bounded orbit closure of E(n) modulo Aut F₂ (r25orb, pairs of canonical length ≤ base + 14,
base = 2n + 17) has exactly five orbits of canonical length ≤ base + 12 (excess ≤ 12), namely those written by
`round40_en_seeds.py`: the base pair (W′, t_n), W′ = xxxyxxxyXYXXXYXy, t_n = xyⁿxY^{n−1}, and four pairs (W′, s) with
|s| = 2n + 13, each one frozen move from the base pair (the closure starts from the 4 non-torus classes s, with partner W′;
the other 6 of the 10 seed lines have a torus partner and are skipped).

Known: S(n) for n ≤ 13 (computed, r25orb; its 128-bit key packing limits it to 58 letters, i.e. n ≤ 13 at excess 12). Role:
the seeds are where the closure leaves the base families at small excess; in §1.3 S(n) is the excess-12 slice of BL-T, and the
c = 2, 4 runs show that this slice is not the whole of BL-T (the torus-adjacent classes of §1.4 have excess 14–18 on the
T(2,5) side). What a proof needs: r25orb's bounded orbit BFS in the run calculus (pairs with run lengths a·n + c,
canonicalised by peak reduction for pairs of cyclic words), i.e. a symbolic closure one level below the present one.

**Status of Theorem U.** With 2.1 and 2.2, Theorem U holds for every n ≥ 12 modulo input (a) only (and the correctness of the
programs and of the cited lemmas: Lemmas A, B, K, E, D, Whitehead and McCool). With R40's closures for n = 9–11 (seeds computed
for n ≤ 13), E(n)'s bounded closure yields no elimination candidate for any n ≥ 9, modulo S(n) for n ≥ 14. As before this is a
statement about the bounded closure, not Ŝ(E(n)) = D (§1).

## 3. K₉ in H₄ (question 3)

H₄ = ⟨p, q ∣ p²qp⁻² = q², (p⁻¹q)⁴⟩, Q = H₄/⟨⟨q⁹⟩⟩ (order 972, the largest solvable quotient), K₉ = ker(H₄ → Q) perfect;
ord q = 9 ⟺ K₉ = 1 ⟺ H₄ ≅ Q (R44 Lemma 2.2). **Not decided this round.**

### 3.1 The derived subgroup and a criterion (proved)

**Lemma 3.1 (Reidemeister–Schreier; R39 states it, re-derived here).** H₄′ = ⟨⟨q⟩⟩ = ker(H₄ → ℤ/4, p ↦ 1, q ↦ 0) has the
presentation G′ = ⟨x, y ∣ TxT⁻¹ = x⁴, TyT⁻¹ = y⁴⟩, T = y²x²yx, with x = q, y = pqp⁻¹, T = p⁴.

*Proof.* Transversal 1, p, p², p³; Schreier generators a_i = p^i q p^{−i} (0 ≤ i ≤ 3) and t = p⁴; write a_{i+4} = t a_i t⁻¹.
Conjugates of p²qp⁻²q⁻² give a_{i+2} = a_i² (i = 0, …, 3): a₂ = a₀², a₃ = a₁², t a₀ t⁻¹ = a₂² = a₀⁴, t a₁ t⁻¹ = a₃² = a₁⁴.
The conjugates of (p⁻¹q)⁴ are cyclic permutations of one relator: (p⁻¹q)⁴ = a₋₁a₋₂a₋₃a₋₄t⁻¹ = t⁻¹a₃a₂a₁a₀, i.e.
t = a₃a₂a₁a₀ = a₁²a₀²a₁a₀. Eliminating a₂, a₃, t gives G′. ∎

**Corollary 3.2 (criterion; proved).** If a homomorphism φ from G′ to any group has φ(x)⁹ ≠ 1 or φ(y)⁹ ≠ 1, then q⁹ ≠ 1 in H₄:
K₉ ≠ 1, H₄ ≇ Q, and ord q is ∞ or a proper multiple of 9. Such a φ has φ(x), φ(y) of odd order (x ~ x⁴) and non-solvable
image: a solvable image kills the perfect K₉ ⊂ H₄′, so it is a quotient of H₄′/K₉ = Q′, a 3-group of order 243 in which
x⁹ = y⁹ = 1. (A homomorphism with φ(x) = 1 has T = y³ and so φ(y)³ = 1.)

### 3.2 Exhaustive search over finite groups (computed)

`gap -q -o 2g experiments/round45_en_k9.g` and `experiments/round45_en_k9b.g` (`results/round45_en_k9.txt`): for each group S of
the list, every pair (a, b) with a a representative of a conjugacy class of odd order > 1 and b ∈ S of odd order is tested for
TaT⁻¹ = a⁴, TbT⁻¹ = b⁴ (T = b²a²ba). Up to conjugacy this finds every homomorphism G′ → S with φ(x) ≠ 1, onto S or not.
Sanity check: |G′/⟨⟨x⁹, y⁹⟩⟩| = 243 = |Q′|. Positive control (`experiments/round45_en_k9ctl.g`): the same search inside Q′
(as a permutation group of order 243) finds 324 pairs that generate Q′, with a, b of order 9, so the test is not vacuous.

Groups: A₅–A₁₀; PSL(2, r) for every prime power 4 ≤ r ≤ 127 (odd-order elements of PGL(2, r), SL(2, r), S_n lie in PSL(2, r),
resp. map injectively to it, resp. lie in A_n, so these cover PGL, SL and S_n); PSL(3,3), PSU(3,3), PSL(3,4), PSU(4,2),
PSU(3,4), PSU(3,5), PSL(3,5), PSp(4,4), PSL(3,7), Sz(8), M₁₁, M₁₂, M₂₂; and the 142 perfect groups of order ≤ 30,000 in GAP's library (200 groups in all).

**Result: no homomorphism with φ(x)⁹ ≠ 1 or φ(y)⁹ ≠ 1.** The only images are 3-groups of order 3, 9, 27 or 81 (quotients of
Q′; images of order 81 occur in PSU(4,2), A₉, A₁₀, with φ(x) or φ(y) of order 9). In particular G′ has no non-solvable image in
any of these groups. This extends R35 (no epimorphism H₄ → PSL(2, r), r ≤ 73, A₇, A₈, PSL(3,3), PSU(3,3), PSL(3,4)), R40
(H₄′ has no subgroup of index ≤ 12 other than those of index 1, 3, 9) and R44 Proposition 2.1 (H₄ → PGL(2, F) kills q³): those
concern H₄ or small degrees; this search concerns every homomorphism of H₄′ into the listed groups.

**Coset enumeration (computed; heuristic as evidence).** GAP's HLT enumeration of G′ over ⟨⟩, ⟨x⟩, ⟨y⟩ (indices 243, 27, 27
if K₉ = 1) exceeds 2·10⁷ cosets in each case (about 20 s each). Like R35/R44's overflows over ⟨q⟩, ⟨q, p²⟩, ⟨p²⟩, ⟨q, p⁴⟩ this
proves nothing. (ACE, KBMAG and LPRES are not installed; a Felsch-type enumerator of our own was not written.)

### 3.3 What this means for the H₄ candidate

ord q stays open. The two possible answers and their meaning are unchanged (R35 Corollary 2.3, R44 §2.2): ord q < ∞ ⟺ level 4
closes for the root coordinates of L24_53 and L20_5 by the coordinate route (and ord q = 9 would give a finite certificate, a
coset table); ord q = ∞ ⟺ ⟨q, p²⟩ ≅ BS(1, 2) embeds, and those coordinates cannot close level 4 by any coordinate-route argument.
What this round adds: **a finite-quotient proof of K₉ ≠ 1 would need an image of H₄′ outside every group listed above** (a
non-solvable group generated by two odd-order elements x, y with x ~ x⁴ ~ ⋯ via T = y²x²yx, not embeddable in any listed group).
Together with R35/R40/R44 this makes finite quotients an unpromising route to K₉ ≠ 1 (heuristic): if K₉ ≠ 1 it may well lie in
the finite residual of H₄ (as for Baumslag–Gersten-type groups), and then no finite quotient can show it. The remaining routes are a
completed enumeration (if K₉ = 1) or an infinite-order argument for q (e.g. a normal-form or small-cancellation proof that
⟨q, p²⟩ ≅ BS(1, 2) embeds); both are beyond this round. The E(n) candidates are not affected either way.

## 4. Files and reproduction

Programs (`experiments/`):

* `round45_en_t25nf.py` — §2.1: symbolic cyclic normal forms in ℤ/5 ∗ ℤ/2, junction certificates (Lemma J), the exact Lemma E
  weight A n + B per (end state, n mod 10), the base family f₁, and the concrete second check.
  `python3 -B experiments/round45_en_t25nf.py $SC/runs 70` → `results/round45_en_t25nf.txt` (18 s).
* `round45_en_stabsym.py` — §2.2: (A) class-word coincidences over all n ≥ N₀, (B) symbolic McCool level graphs and μ(Stab W),
  (C) family-test elements; concrete second check. `python3 -B experiments/round45_en_stabsym.py $SC/runs 17 12
  12,13,14,15,16,17,25,40` → `results/round45_en_stabsym.txt` (2 min).
* `round45_en_lowcmp.py`, `round45_en_caprsum.py` — §1.4–1.5: comparison of Cl(n, c) with Cl(n, 0) and run summaries →
  `results/round45_en_capr.txt` (commands in its header); §1.6 → `results/round45_en_c2sym.txt` (commands in its section
  headers). The closures themselves: in a work directory WD containing
  `open40` (`g++ -O2 -march=native -std=c++17 experiments/round40_en_open.cpp`) and `runs/en${n}_s12.seeds`
  (`python3 -B experiments/round40_en_seeds.py $n …`), run
  `WD=… WLX=$((2n+20+c)) LX=$((2n+22+c)) TAGX=d$c bash experiments/round40_en_run.sh experiments $n und` (c = 0: plain).
* `round45_en_capsym.py` — Round 44's symbolic checks with the caps as parameters (§1.6): spawn mode
  (`round44_en_spawnsym.main`) `python3 -B experiments/round45_en_capsym.py SIGDIR n0 N0 OFF BOFF`, torus mode
  (`round44_en_torussym.main`, the T(2, 2n − 1) layer) `… capsym.py torus SIGDIR n0 N0 OFF`. Regression:
  `python3 -B experiments/round45_en_capsym.py $SC/runs 17 12 22 20` reproduces `results/round44_en_spawn_L.txt`.
  `round45_en_t25nf.py SIGDIR NMAX n0 OFF` and `round45_en_stabsym.py SIGDIR n0 N0 …` take the cap-raised signatures as well.
* `round45_en_k9.g`, `round45_en_k9b.g`, `round45_en_k9ctl.g` — §3: `gap -q -o 2g experiments/round45_en_k9.g < /dev/null`
  (2 min; includes the HLT enumerations), `gap -q -o 2g experiments/round45_en_k9b.g < /dev/null` (5 min), positive control
  `gap -q -o 1g experiments/round45_en_k9ctl.g < /dev/null` → `results/round45_en_k9.txt`.

Lean: `lean/ACResearch/Round45/EnTorus.lean` (`reflection_formula`, `frame_big_invol`, `torus_famtest_big`,
`torus_famtest_five`, `t25_margin_eq`, `t25_margin`, `t25_margin_c2`; no `sorry`, no `native_decide`; axioms propext, Classical.choice,
Quot.sound, resp. propext only for `t25_margin_eq`): `export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean
ACResearch/Round45/EnTorus.lean` → `results/round45_en_lean.txt`.

Inputs: `$SC/runs` = `results/round44_en_closure_inputs.tar.gz` unpacked (Round 40 closures for n = 15, 16, 17 and seeds).

## 5. Leads for Round 46

1. **BL-T for E(n) as a symbolic equation in ℤ/P ∗ ℤ/2.** By Lemma K, W is a partner of t in f₁ iff the cyclic normal form of
   ν_t(W) in ℤ/5 ∗ ℤ/2 is f₁'s key (weight 18n − 23, Theorem 2.1) with the right χ. So BL-T for f₁ asks for all cyclic words W
   with |W| ≤ 2n + 20 + c whose image under the fixed map ν_t (t = W_E or xyXyyyXyxYYYxYYY, the T(2,5) words of length 16
   met) has that normal form; with W written in runs (a·n + c), Lemma J turns this into finitely many symbolic junction
   conditions. Likewise for f₀ in ℤ/(2n−1) ∗ ℤ/2 (R44's symbolic keys). The targets are known: at c = 2 the 150 T(2,5)-side
   and 216 T(2, 2n − 1)-side classes of §1.4 (the same for n = 9–16), at c = 4 a set growing by ≈ 120 per unit of n. With
   PR (BL-N) this is the bridge lemma in the form of Proposition 1.2.
2. **Higher heights uniformly in n.** Cl(n, 2) is now symbolic for every n ≥ 12 (§1.6). Cl(n, 4) grows linearly in n, so the
   next height needs Round 43's two-parameter engine (classes with runs of intermediate length) and an engine with a family
   test beyond 60 letters and below 3 GB at n = 12; the third torus family of Cl(11, 4) (key weight 73) should be explained
   first (is it met for all n at some height?).
3. **Input (a), seed completeness S(n), via a symbolic r25orb**: the bounded orbit BFS of pairs (cap base + 14) in the run
   calculus, canonicalised by peak reduction for pairs. This is the last unproved input of Theorem U. (Widening r25orb's
   58-letter key packing only extends the computed range.)
4. K₉: finite quotients look exhausted as a route (§3.3); only a stronger coset enumerator (Felsch/lookahead with ≥ 10⁸
   cosets) or an argument that ⟨q, p²⟩ ≅ BS(1, 2) embeds in H₄ can decide ord q.
