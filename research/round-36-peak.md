# Round 36 — track `peak`: peak reduction for the frozen-family graph of E562

**No disproof is claimed.** No escape was found, so nothing was certified (decisive question 4 did not arise). The
results are: one structural lemma, proved with a Lean core; computed facts about E562's explored frozen-family graph;
a correction to Round 35's reading of its own grid; and an exact statement of what remains open.

E562 = E(4) = (xxxxyXXXy, xyXYYYXYYYXyxyyy). Capital letters are inverses. Its first relator x⁴yx⁻³y is a T(2,7)
relator: y ↦ x³y maps it to x⁷y². D is E562's local group of order 12 (Round 33 frame). Notation follows
research/round-35-closure.md §6: families Fam(W,[s]), the family graph Γ (families are vertices, states are edges), the
incidence graph Γ⁺, Proposition A and Theorem R.

## 0. Results

| # | Result | Label |
|---|--------|-------|
| 1 | **Lemma S.** Let W be a cyclic word with ab(W) ≠ 0. If μ(Stab W) is finite, then μ(Stab W) ⊆ {±I, ±ρ} for a single reflection ρ. So the frame-rigidity condition F μ(Stab W) F⁻¹ ⊆ D holds automatically when W has no reflection symmetry, because −I ∈ D. Otherwise it is the single condition FρF⁻¹ ∈ D. For torus relators ρ is the hidden reflection, so this recovers the Round 28 criterion. | proved; Lean core `ACResearch.Round36.PeakStab.{refl_of_det_neg, unipotent_of_det_one, eq_smul_of_finite_order, refl_unique_of_finite}` |
| 2 | **Frame-rigidity census** on all Round 35 E562 grids (bwl 22–30 and the cap-36 run), recomputed with my own stabiliser code: 130,087 (component, τ) checks, **0 violations**. Exactly four classes have a nontrivial stabiliser mod ±I: x⁵y², x⁷y², and two non-torus classes of WL 29, W₁ and W₂ (§2.4). Both pass: FρF⁻¹ = (1,0,−3,−1) and (1,1,0,−1), both in D. Why they pass is not explained. | computed |
| 3 | **W-determinacy.** On every grid, all families with the same frozen class W carry the *same* left D-coset frame: 0 exceptions among 112 multi-family classes at bwl 30 and 38 in the cap-36 run. So on the explored region the frame is a function Φ(W) of the frozen relator alone. | computed |
| 4 | **Torus skeleton.** All 19,530 torus components at bwl 30 have one of two Round 26 keys (one for T(2,5), one for T(2,7)). The same holds for all 19,563 T(2,·) end states (0 unnormalised). By Round 30 Theorem T, every torus family met is an Aut-image of the base families f₀ (T(2,7), Ḡ-length 22) and f₁ (T(2,5), Ḡ-length 34). | computed + R30 Theorem T |
| 5 | **Every explored family lies within distance 2 of the torus skeleton 𝔗₀.** At bwl 30, 19,616 non-torus families are adjacent to 𝔗₀ and 161 are at distance 2; none is farther or unreached. Every short partner (WL ≤ 9) found in a family is a T(2,5) or T(2,7) word. | computed |
| 6 | **Correction to Round 35 (row 6, §6.3).** All 99 classes that Round 35 found reachable "only through WL peaks" are adjacent to 𝔗₀. The connecting state (W,t), with t a torus word, has Gersten complexity λ = 31–37. That is above the caps 30/29 of the Round 34 teleport seeds. Round 35 entered torus families only through those seeds and through bounded BFS re-entry, which hits its budget in these huge families. In the true Γ, where Theorem T supplies the torus families in full, these classes sit at distance 1 from 𝔗₀ and need no WL peak. The "necessity of WL peaks" is an artefact of the seed cap. | computed |
| 7 | **Peak-reduction tests** (necessary condition: bottleneck ≤ max(c, c₀)) on Γ with 𝔗₀ collapsed to one vertex. WL-led complexity: 0 violations at bwl 22–28; 3 violations of excess 1 at bwl 30, at families whose balls contain only long partners. κ = WL(W) + (shortest partner) with c₀ = 41: 0 violations, but this test is weak. If torus families are *not* identified, every complexity fails (c₀ = top of the explored range). | computed |
| 8 | **Plateau obstruction.** The strict local PR of `ClosurePeak.PeakReduction` fails on Γ⁺ for the natural complexities (WL, λ) and (2λ_min+1, 2λ) wherever ties occur at the minimal states of a vertex (§4.6). PR must either tolerate plateaus or be stated on Γ, with an extra bound on states. | proved (for the stated configurations); presence of ties in 𝒜: expected, not checked |
| 9 | **Exact gap (§5).** Ŝ(E562) = D follows from (i) PR for one Aut-invariant complexity with finite low region mod Aut, plus (ii) an exhaustive low closure. (ii) needs *decided* family membership (conjugacy in G_W, both positive and negative) for every low candidate state, plus (iii) rigidity at low vertices. (iii) is reduced by Lemma S and computed. (ii) is computed only within caps, with positive certificates only. (i) is open. Refutation criteria are listed in §5.3. | proved (reduction) / open (PR, exact membership) |

## 1. Setting

Let 𝒜 be the set of states AC-equivalent to σ(E562) for some σ ∈ Aut F₂. Ŝ = μ({σ : σE562 ~AC E562}). The frame
of a state S ~AC σE562 is D μ(σ)⁻¹. It is well defined on 𝒜 iff Ŝ = D. A state {r, s} is an edge of Γ between
Fam(r,[s]) and Fam(s,[r]). Matrices are written (a,b,c,d) = [[a,b],[c,d]]. μ(σ) has columns ab(σx), ab(σy), and
frame(φS) = frame(S) μ(φ)⁻¹. Stab W = {τ ∈ Aut F₂ : τ(W) ~ W^{±1}}.

## 2. Stabilisers and frame rigidity (decisive question 2)

### 2.1 Lemma S (proved)

Let v = ab(W) ≠ 0. For a relator of a balanced presentation of the trivial group, v is primitive. Let Σ = μ(Stab W).

(a) Every M ∈ Σ satisfies Mv = ±v, because ab(τW) = μ(τ) ab(W).
(b) If det M = −1, then M is a reflection: tr M = 0 and M² = I.
(c) If det M = 1, then (M − ε)² = 0 for the eigenvalue ε = ±1, and M has finite order only if M = εI.
(d) If Σ is finite, then Σ ⊆ {±I, ±ρ}. Two det −1 elements M, M′ ∈ Σ have MM′ ∈ Σ of det 1 and finite order, hence
M′ = ±M. If Σ is infinite, it contains a transvection ≠ I fixing ±v (a Dehn-twist-type symmetry of W).

Consequence: when Σ ⊆ ±I, frame rigidity F Σ F⁻¹ ⊆ D is automatic, because −I ∈ D. Otherwise it is the single test
FρF⁻¹ ∈ D. For W = x^P y², Σ = {±I, ±B₀} with B₀ = (1,−P,0,−1), the hidden reflection. So at torus vertices,
rigidity is exactly the Round 28 Theorem 1.1 condition.

### 2.2 Lean

`lean/ACResearch/Round36/PeakStab.lean` imports only Mathlib and contains no `sorry` and no `native_decide`.

- `refl_of_det_neg`: det −1 and an eigenvector with eigenvalue ±1 imply trace 0 and M² = I, entrywise.
- `unipotent_of_det_one`: det 1 implies (M − ε)² = 0, entrywise.
- `eq_smul_of_finite_order`: (M − ε)² = 0 and Mⁿ = 1 with n > 0 imply M = ε • 1. The proof uses
  `one_add_pow_of_mul_self_eq_zero`: (1 + K)ⁿ = 1 + nK when K² = 0, in any ring.
- `refl_unique_of_finite`: two det −1 matrices with a common eigenvector v ≠ 0 (eigenvalues ±1) and (MM′)ⁿ = 1 satisfy
  M′ = M ∨ M′ = −M.

`#print axioms` for all four gives [propext, Classical.choice, Quot.sound]; the log is results/round36_peak_lean.txt.
Step (d) is assembled from these on paper (two lines). The Lean file does not formalise Stab W or ab.

### 2.3 Census (computed)

The script is experiments/round36_peak_rigidity.py. It uses my own Whitehead code (round36_peak_wh.py), which is
independent of round35_closure_open.cpp: the full μ(Stab W) comes from the McCool loops of the Whitehead level set.

| grid | classes | components | checks | violations | classes with \|Σ/±I\| = 2 |
|---|---|---|---|---|---|
| b22 L34 | 26 | 40 | 89 | 0 | x⁵y², x⁷y² |
| b24 L34 | 108 | 211 | 529 | 0 | same |
| b26 L34 | 715 | 1,471 | 3,751 | 0 | same |
| b28 L34 | 3,733 | 7,613 | 19,233 | 0 | same |
| b30 L32 | 19,086 | 39,307 | 97,965 | 0 | same + W₁, W₂ |
| cap 36 | 1,573 | 3,382 | 8,520 | 0 | same + W₁, W₂ |

No class lies in two double cosets D F Σ (as in Round 35). What is independent here: the stabilisers and the products
FρF⁻¹ are recomputed by my own code. The frame cosets F are the Round 35 program's output.

### 2.4 The two symmetric non-torus classes (computed)

- W₁ = xxxyxxxyxxYYYXyyyXYXXXYXXXYXy. Σ = {I, (−1,3,0,1)}, realised by τ = (x ↦ X, y ↦ xxxy). Frame coset
  F = (0,1,−1,0), and FρF⁻¹ = (1,0,−3,−1) ∈ D.
- W₂ = xxxxyXXXYYYXYYYXYxyyyxyyyxyyy. Σ = {I, (−1,0,−3,1)}, realised by τ = (x ↦ XYYY, y ↦ y). F = (1,−1,−3,2), and
  FρF⁻¹ = (1,1,0,−1) ∈ D.

In both cases ρ is *not* the hidden reflection of W's torus partners. Recomputed with round36_peak_wh.stab:
xyyyxYY and xyyyyxYYY (partners of W₁) have Σ ∋ (1,0,1,−1); xxxxyXXXy and xxxyXXy (partners of W₂) have
Σ ∋ (1,−1,0,−1). So these are genuine extra vertex conditions, and they hold.

Whether τ preserves the family (τs ~ s^{±1} in G_W) is undecided. A bounded frozen BFS (caps |s|+4…6, budget 300k
nodes, 4 partners each) did not connect s to τ(s), which proves nothing. Output: results/round36_peak_symmetric.txt.

### 2.5 What remains for question 2

Lemma S proves rigidity intrinsically for every W without reflection symmetry, which is 19,082 of 19,086 classes at
bwl 30. For torus W it is the hidden-reflection condition, settled by the closed torus layers (Round 34) together with
item 4. The open part is a structural reason why the rare symmetric non-torus W met from E562 have FρF⁻¹ ∈ D. If one
fails while τ preserves its family, that is an escape.

## 3. The torus skeleton (computed + Round 30 Theorem T)

experiments/round36_peak_keys.py and round36_peak_ekeys.py compute the Ḡ-necklace keys (Round 26/30, normalised over
rotation, inversion and ι, with χ).

- T(2,5): (5, (1,2,2,3,2,2,3,2,2,1,2,3,3,2,3,3,2), |χ| = 1). Ḡ-length 34. Family f₁.
- T(2,7): (7, (1,3,3,4,3,3,1,3,4,4,3), |χ| = 1). Ḡ-length 22. Family f₀, which contains E562.

At bwl 28 and bwl 30, every torus component and every T(2,·) end state has one of these two keys. Theorem T is valid
at any length, so every torus family met is a single Aut-orbit, namely that of f₀ or f₁. Together with one double
coset and rigidity, these families form a frame-consistent skeleton 𝔗₀.

## 4. Peak-reduction tests (decisive question 1)

### 4.1 What the test measures

For PR(c, c₀) with base B (here 𝔗₀ ∪ seeds), the proof of Theorem R shows that every vertex v has a path from B whose
maximum complexity is ≤ max(c(v), c₀). The test computes the minimax ("bottleneck") value b(v) with a Dijkstra-type
search and reports b(v) > max(c(v), c₀). It can refute PR on the data but cannot confirm it. Missing edges (caps)
create false violations.

### 4.2 Crude test: torus families not identified (computed)

On Γ⁺ built from the Round 35 BFS trees (experiments/round36_peak_bott.py), every complexity tried (WL, WL², λ, λ_W)
needs c₀ equal to the top of the explored range. For bwl 26: WL c₀ = 26, λ c₀ = 51. For bwl 28: 28 and 59. The
violations come from torus re-entries and the seed cap, so this graph is the wrong object.

### 4.3 Γ with the skeleton collapsed (computed)

experiments/round36_peak_famgraph.py builds the graph as follows. Vertices are the non-torus components plus one
vertex T for 𝔗₀. Edges come from BFS parent links. A component is joined to T when its ball contains a torus partner
(all such partners are T(2,5)/T(2,7) words: results/round36_peak_wdet.txt).

| bwl | non-torus families | adjacent to 𝔗₀ | distance 2 | WL-led: violations | κ (c₀ 41) | max(WL, \|minw\|) |
|---|---|---|---|---|---|---|
| 22 | 24 | 24 | 0 | 0 | 0 | 0 |
| 24 | 106 | 105 | 1 | 0 | 0 | 0 |
| 26 | 714 | 706 | 8 | 0 | 0 | 0 |
| 28 | 3,748 | 3,707 | 41 | 0 | 0 | 0 |
| 30 | 19,777 | 19,616 | 161 | 3 (excess 1; c₀ = 29) | 0 | 0 |

The three bwl-30 WL violations (components 31140, 23859, 9671) are WL-28 families whose balls hold only long partners
(size-1 balls at the partner cap). They are the expected edge-of-cap effect, but they are not resolved.

κ(F) = WL(W) + (length of the shortest partner found). On torus families κ = P + 2 + Ḡ-length: 31 for f₀ and 41 for f₁.
{κ ≤ c₀} is finite mod Aut, because W and a partner are both bounded. The κ test is weak: every family adjacent to 𝔗₀
has κ ≤ 30 + 9 < 41, so it only tests the 161 distance-2 families.

### 4.4 W-determinacy (computed)

experiments/round36_peak_wdet.py checks, for each class W, whether all components with frozen W have F₁F₂⁻¹ ∈ D.

| grid | b22 | b24 | b26 | b28 | b30 | cap 36 |
|---|---|---|---|---|---|---|
| classes with ≥ 2 families | 2 | 2 | 3 | 11 | 112 | 38 |
| classes with two D-cosets | 0 | 0 | 0 | 0 | 0 | 0 |

Lemma S gives the same conclusion abstractly. One double coset per class, plus Σ ⊆ {±I, ±ρ} with FρF⁻¹ ∈ D, implies
one left coset per class. So on the explored data the frame is a function Φ(W) of the frozen relator. This is stronger
than Proposition A requires: a family labelling may in principle differ between families of the same W.

### 4.5 λ of skeleton states; the R35 peaks (computed)

experiments/round36_peak_lamskel.py takes each class adjacent to 𝔗₀ (18,935 at bwl 30, L 32) and computes
λ(W,t) − WL(W) for its torus partner t. The value is mostly 9, i.e. t is a minimal T(2,7) word in a jointly minimal
pair. The full range is 7–16. For example, at WL 30 the histogram is {7: 240, 9: 9217, 11: 134, 13: 134}.

For each of the 99 Round 35 peak classes (WL 22–28), λ of its skeleton state is 31–37. Round 35 seeded the torus
families with the Round 34 teleports of caps 30/29 (e562_A_c30, e562_B_c29). Every Aut-image of these states has length
≥ λ ≥ 31, so none is a seed. Bounded BFS re-entry into the torus families did not reach them either. So the program
reached these families only through chains with WL peaks. Their torus partners' families have the base keys (§3), so
by Theorem T they lie in 𝔗₀. With 𝔗₀ complete (Theorem T), WL is monotone along
𝔗₀ → Fam(W). This explains Round 35 row 6 and removes it as evidence against WL-led peak reduction.

### 4.6 Plateaus (proved)

The Lean predicate is `PeakReduction adj c c₀`: for every peak x with c₀ < c x, neighbours y₁ with c y₁ < c x and y₂
with c y₂ ≤ c x, there is a path from y₁ below c x to some z with c z < c x and z = y₂ or z adj y₂. On a bipartite
incidence graph (families or relators on one side, states on the other):

- c = (WL on families, λ on states). Every state is a peak. If a state S above c₀ is the λ-minimal state of one of its
  families F′, the bypass would have to reach F′ through a state of smaller λ, and none exists. **PR fails.**
- c(F) = 2λ_min(F) + 1, c(S) = 2λ(S). Then a state is a peak only if it is non-minimal in both of its families. That
  case is PR-a: bypass through states of smaller λ, which is a reasonable statement. A family F is a peak when entered
  and left through two of its λ-minimal states S, S′. That case is PR-b: S and S′ must be joined below c(F), avoiding
  F. **PR-b fails** whenever the other family of S has the same λ_min as F and S ≠ S′.

Hence PR on Γ⁺ needs plateau tolerance: whole level-M segments are reduced, as Whitehead does with level sets. The
alternative is PR on Γ (families only) with a separate finiteness bound on the states used as edges. The Lean core
`label_eq_of_peakReduction` applies to any relation and any ℕ-valued c, so either form plugs into Theorem R. A
plateau version of `peak_reduction` is a routine generalisation, not yet written.

## 5. What a proof needs (decisive question 3)

### 5.1 Two reductions (proved)

(R-Γ) Round 35 Theorem R: PR(c, c₀) on Γ⁺, with c Aut-invariant and {c ≤ c₀}/Aut finite, plus an exhaustive and
frame-consistent closure of the low component of E562, plus rigidity at low vertices, implies Ŝ = D.

(R-Φ) **Proposition Φ.** Suppose Φ maps the relators occurring in 𝒜 to D\GL₂(ℤ) and satisfies:
- (Φ1) Φ(σW) = Φ(W) μ(σ)⁻¹;
- (Φ2) Φ(r) = Φ(s) for every state {r, s} ∈ 𝒜;
- Φ(x⁴yx⁻³y) = D.

Then Ŝ(E562) = D. Proof: by (Φ2), Φ is constant along AC moves. So if σE562 ~AC E562, then D μ(σ)⁻¹ = Φ(σx⁴yx⁻³y) = D.
(Φ1) contains rigidity, because τ ∈ Stab W forces Φ(W)μ(τ)⁻¹ = Φ(W). Items 2–4 say such a Φ exists on the explored
region.

The natural intrinsic candidate is Φ(W) := the Theorem-T frame of a torus state (t, W) ∈ 𝒜. It is well defined iff
any two torus partners of W give the same frame. That is the cross-family test, which passes on the data.

### 5.2 The gap

The statement that would complete the argument: **(PR)** for some Aut-invariant c with {c ≤ c₀}/Aut finite, every path
in 𝒜 between two vertices of complexity ≤ c₀ can be replaced by one inside {c ≤ c₀}. The plateau-tolerant local form
suffices. A provable version must lead with WL(W) and treat 𝔗₀ as the base. Item 7 supports this up to bwl 28 and up
to one unit at bwl 30. Plus three finite but not yet complete items:

- **(C1) exact family membership.** For each low family, every low candidate partner s′ that presents the trivial group
  with W must be decided: conjugate to s^{±1} in G_W, or not. A positive answer comes with an AC certificate in the
  family. A negative answer needs, for example, a finite quotient of G_W in which they are not ±conjugate.
  Over-approximation does not work. (W, y) with W = x⁴yx⁻³y presents the trivial group and is AC-trivial, so admitting
  unproved candidates pulls the primitive elements into the closure and destroys rigidity (Σ(y) is infinite). For torus
  families, Theorem T decides membership. For non-torus families nothing is decided yet: Round 35's famtest gives only
  positive certificates within caps.
- **(C2) consistency.** Computed within caps: items 2–4.
- **(C3) completeness of the low region.** For κ with c₀ = 41, the low region includes W up to WL 32 with partners up
  to 41 − WL(W). Round 35's grids stop at bwl 30.

### 5.3 What would refute the programme

1. An AC path E562 → σE562 with μ(σ) ∉ D. This eliminates E562 directly.
2. A symmetric class W (|Σ/±I| = 2) met from E562 with FρF⁻¹ ∉ D whose τ preserves the family. This gives an escape
   (§2.5).
3. Two families of the same W with different D-cosets, joined through a family membership. This breaks
   W-determinacy, and frames would then disagree.
4. Against a particular c, not against Ŝ = D: a family reachable from 𝔗₀ only through complexity above max(c, c₀). For
   WL-led c, the three bwl-30 families of §4.3 are the current test cases. One should rerun with partner cap 36–40 to
   see whether their torus partners exist.
5. A family at distance ≥ 3 from 𝔗₀. This would refute the observed "Star(2)" pattern, which is a heuristic, not a
   step of the proof.

## 6. Question 4

No path violating PR with frame change outside D was found. Nothing to certify.

## 7. Reproduction

```
S=/tmp/claude-0/s/481689775154/scratchpad/closure35          # Round 35 sig files (round35_closure_open.cpp --sig)
cd /home/user/ac-conjecture-proof
SIGDIR=$S nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round36_peak_run.sh' > results/round36_peak_analysis.txt
for f in sig_e562_b22_L34 sig_e562_b24_L34 sig_e562_b26_L34 sig_e562_b28_L34 sig_e562_b30_L32 sig_hc_e562_c36; do
  python3 experiments/round36_peak_wdet.py $S/$f.txt; done                 # results/round36_peak_wdet.txt
python3 experiments/round36_peak_symcheck.py                             # results/round36_peak_symmetric.txt
export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round36/PeakStab.lean
```

If the scratch sig files are lost, regenerate them with Round 35's grid.sh / round35_closure_open.cpp commands
(research/round-35-closure.md §4.1). The second check for items 2–4 is that two independent codebases agree:
round35_closure_open.cpp produced the cosets and its own rigidity test, and the round36_peak_* Python code (own
Whitehead, stabiliser and key code) re-derives them.

## 8. Files

- research/round-36-peak.md (this report).
- experiments/round36_peak_wh.py: Whitehead toolkit (minimisation, level sets, μ(Stab), Gersten pair minimum).
- experiments/round36_peak_rigidity.py: frame-rigidity census.
- experiments/round36_peak_frozen.py: frozen BFS.
- experiments/round36_peak_bott.py: crude bottleneck test.
- experiments/round36_peak_keys.py, experiments/round36_peak_ekeys.py: torus keys.
- experiments/round36_peak_famgraph.py: Γ with 𝔗₀ collapsed.
- experiments/round36_peak_lamskel.py: λ of skeleton states.
- experiments/round36_peak_wdet.py: W-determinacy and torus-partner check.
- experiments/round36_peak_symcheck.py: W₁ and W₂.
- experiments/round36_peak_run.sh: driver.
- results/round36_peak_analysis.txt, results/round36_peak_wdet.txt, results/round36_peak_symmetric.txt,
  results/round36_peak_lean.txt.
- lean/ACResearch/Round36/PeakStab.lean.

## 9. Leads for Round 37

1. **Skeleton-based closure.** Seed every Theorem-T torus state up to λ = WL + 16 (not length 30). Then grow
   families to distance 2. Recompute the WL-led bottleneck at bwl 30–32 with partner cap 36–40, which decides the three
   violations, and test plateau-tolerant PR locally at each peak.
2. **Theory.** Prove the restricted statement for families adjacent to 𝔗₀: Φ via Theorem-T frames is well defined
   (the cross-family test), using Round 26 keys and Round 30 Lemma D. Decide whether τ preserves the families of W₁
   and W₂, and find why FρF⁻¹ ∈ D.
3. **Exact membership (C1).** Find finite-quotient non-conjugacy certificates (GAP) for low candidate partners of the
   low non-torus families. Write the plateau version of `peak_reduction` and Theorem R on Γ with κ in Lean.
