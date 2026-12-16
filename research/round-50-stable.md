# Round 50 — `stable` track: H_Σ is always separable, so finite certificates are complete and freeness of Γ(P) is decidable; R107's last 10,042 classes are non-free; A₅ / S₅ quotients along moves; V20a's class descends to 11 vertices and V20b's to 13

No disproof is claimed. No candidate is eliminated as a stable counterexample and none is separated from B³'s class.

Labels: **Lean** (theorem name), **proved**, **computed** (command + independent second check), **conjectured**,
**heuristic**, **external** (citation), **open**. Scratch `S=/tmp/claude-0/s/481689775154/scratchpad/stable50`.
Notation as in [round-48-stable](round-48-stable.md) and [round-49-stable](round-49-stable.md): P a contractible
special polyhedron with V vertices and k = tw(P) ≥ 1 twisted cells; N° the compact 3-manifold of Round 48 §1.1 with
∂N° = Σ ⊔ R₁ ⊔ … ⊔ R_k (R_i ≅ RP², Σ connected); Γ = Γ(P) = π₁(N°); H_Σ ≤ Γ the image of π₁(Σ); "free" means
Γ ≅ (ℤ/2)^{*k}. Theorem D (Round 48): Γ is free iff H_Σ = Γ. Corollary 1.4 (Round 36): a candidate is stably
AC-trivial iff its 3-deformation class contains a P′ with Γ(P′) free. A *finite certificate* is a finite Γ-set on which
H_Σ has more orbits than Γ (Theorem D (iv′) fails; Round 48's checker).

## 0. Summary

1. **Q3 — Theorem S: H_Σ is separable in Γ(P) for every contractible special P with tw ≥ 1 (proved, modulo
   residual finiteness of 3-manifold groups (Hempel; Perelman); algebraic core in Lean `Round50.StableSep`).**
   Double N° along Σ: π₁ of the double is Γ ∗_{H_Σ} Γ (van Kampen; Σ may be compressible) and is residually finite;
   in a residually finite double the two copies of g ∉ H_Σ are separated by a finite quotient, which then separates g
   from H_Σ (Long–Niblo's argument, applied to the image of a boundary component). Consequences:
   * **finite certificates are complete:** Γ(P) is not free iff some finite Γ-set is a certificate (Round 49's
     profinite question is answered: no proper H_Σ is profinitely dense);
   * **freeness of Γ(P) is decidable** (coset enumeration in parallel with the search for certificates);
   * **Corollary S3:** a candidate is a stable counterexample iff every member of its 3-deformation class has a finite
     certificate. A quotient "surviving every move" in this weak sense is exactly the conjecture's negation.
   No bound on the certificate degree follows (every certificate line found in Rounds 48–50 has degree ≤ 6, all of
   this round's have degree 5; open whether the degree is bounded).
2. **Q1 — R107's last 10,042 classes are non-free (computed).** `walk49 dtest --degn 6` gives a degree-5 certificate
   for every one; Round 48's line checker accepts all 10,042 (images A₅: 1,237, S₅: 8,805, boundary image always
   intransitive), and since tw = 2 and A₅, S₅ are not dihedral, Round 49's Proposition 4.4 gives a second proof.
   With Round 49, every one of the 2,439,316 classes met in the seven candidates' classes is proved non-free; no
   free Γ, no tw = 0 class.
3. **Q1 — quotients along moves (proved + computed).** T preserves (Γ, H_Σ), so every certificate persists along T;
   along N and L̃ the transport rule for a representation is explicit (a choice of an involution t for the new
   generator, subject to one condition per cell through the vertex), but Σ changes (χ(Σ) = 2 − tw) and the boundary
   image must be recomputed. An exhaustive census of A₅ and S₅ quotients (`quot50`) shows: in the V ≤ V₀ + 1
   components of R107, AK3 and C4 **every** class with tw ≤ 4 (199 classes) has both an A₅ and an S₅ quotient with
   intransitive boundary image on the 5 points (degree-5 certificates of both kinds; for tw ≥ 5 only partial witness
   searches) — nothing met refutes persistence there; in B³'s V ≤ 4 component 645 of the 649 non-free classes with
   tw ≤ 4 have an A₅ quotient with proper boundary image and 591 such an S₅ quotient,
   while the 1,405 free ones have none (as they must); explicit single N moves join a free class to one with A₅, S₅
   and S₃ certificates, in both directions (line-checked): **certificates do not persist along N, and membership in
   𝒬_G is not a 3-deformation invariant for any G**. A persistent A₅ quotient on R107's class is open (it would make
   R107 a stable counterexample).
4. **Q2 — downward searches (computed).** With all six moves and tw unrestricted, every candidate spine is locally
   minimal at V₀ + 1 (AK3, C4, R137, R107, U18a, V20c, V22, V20a, V20b, F8, E562) and at V₀ + 2 where finished (AK3,
   C4, R137, R107, U18a, V20c, V22; E562 and F₈ show no drop in 1.6 and 1.8 million classes, not exhausted), while
   the AK(2) control drops at once. **Exceptions: V20a and V20b** (Round 33's searches at V₀ + 2 had stopped at
   150 s for both). V20a's class contains a 12-vertex and an **11-vertex** special
   polyhedron (30-move path from V20asmall; certificate `certificates/round50_stable_v20a_13to11.path`), V20b's class
   a **13-vertex** one (29-move path from V20bsmall; `certificates/round50_stable_v20b_14to13.path`); every step of
   both paths is confirmed in both directions by Round 32's independent Python engine and Round 31's certifier accepts
   all four ends. V20a11 (tw = 7, Δ₃ = 8) is locally minimal at slack 1, 2 and 3 (4,093,469 classes, least V 11);
   V20b13 (tw = 6, Δ₃ = 3) at slack 1 and 2 (1,690,918 classes, least V 13). Both Γ are non-free. No class
   with V ≤ 6 (Fagan–Qiu–Wang's range) was reached.
5. **Lean** `ACResearch.Round50.StableSep` (9 theorems, standard axioms): the double `G ∗_H G` (Mathlib
   `Monoid.PushoutI`), `separable_of_double`, `cert_of_separable`, `resFin_of_finiteIndex`, `cert_of_double_cover`.


## 1. Theorem S: H_Σ is separable in Γ(P) (Q3)

### 1.1 Statement

**Theorem S (proved, modulo the external theorems named in the proof; algebraic core in Lean).** Let P be a
contractible special polyhedron with tw(P) = k ≥ 1. Then H_Σ is closed in the profinite topology of Γ(P): for every
g ∈ Γ ∖ H_Σ there is a homomorphism q: Γ → Q onto a finite group with q(g) ∉ q(H_Σ).

**Corollary S1 (finite certificates are complete).** Γ(P) is not free **iff** some finite Γ(P)-set is a certificate.
Equivalently: if Γ(P) is not free, the finite transitive Γ-set X = Q/q(H_Σ) of Theorem S has a point (the coset
q(H_Σ)) fixed by H_Σ and moved by g, so H_Σ is not transitive on X, and the pullback of X to the Σ graph has more
components than Γ has orbits on X (Round 48's checker accepts it). Round 49's open question (Prop. 4.3 (iii): a finite
certificate exists iff H_Σ is not profinitely dense) is answered: a proper H_Σ is never dense.

**Corollary S2 (freeness of Γ(P) is decidable).** Run in parallel (a) a coset enumeration of H_Σ in Γ (it closes with
index 1 iff H_Σ = Γ; equivalently, enumerate the consequences of the relators until every generator of Γ is written
as a word in the generators of H_Σ) and (b) the enumeration of homomorphisms Γ → S_n, n = 2, 3, …, with Round 48's
pullback test. By Theorem D exactly one of them halts, (a) iff Γ is free, (b) iff Γ is not free (Corollary S1).

**Corollary S3 (what a stable obstruction is).** For a candidate with 3-deformation class 𝒞 the following are
equivalent: (1) the candidate is **not** stably AC-trivial; (2) no P′ ∈ 𝒞 has Γ(P′) free; (3) every P′ ∈ 𝒞 with
tw(P′) ≥ 1 has a finite certificate, and no P′ ∈ 𝒞 has tw(P′) = 0. ((1) ⇔ (2) is Corollary 1.4 (a tw = 0 member is
a B³ spine, Round 33 Proposition 2.1); (2) ⇔ (3) is Theorem D with Corollary S1.) So "a finite quotient that survives
every move" in the weak sense (each member has *some* certificate) is **exactly** stable non-triviality, and no
finite computation can establish it; a single member without a certificate refutes it, and is then a free member.

### 1.2 Proof

1. **Setting** (Rounds 36, 47, 48). N° is a compact 3-manifold with ∂N° = Σ ⊔ R₁ ⊔ … ⊔ R_k, R_i ≅ RP², and Σ is
   connected (Round 48 Lemma 1.1). With a base point b ∈ Σ, Γ = π₁(N°, b) and H_Σ = im(π₁(Σ, b) → Γ)
   (Round 48 Lemma 1.2).
2. **The double.** Let D = N° ∪_Σ N°′ be two copies of N° glued along Σ by the identity. D is a compact 3-manifold
   with ∂D = 2k projective planes. Van Kampen (two open thickenings of the copies, meeting in a collar of the
   connected surface Σ) gives π₁(D, b) as the pushout of Γ ← π₁(Σ) → Γ′ (Γ′ a copy of Γ, the second map the copy of
   the first). Both maps factor through the same surjection π₁(Σ) → H_Σ, so the defining relations are h = ι(h)
   (h ∈ H_Σ, ι: Γ → Γ′ the copy) and **π₁(D) = Γ ∗_{H_Σ} Γ′**, an amalgamated free product in which H_Σ injects into
   both factors. Σ may be compressible in N° (it is whenever Γ is free and k ≥ 2, Round 48 §1.4): only the image H_Σ
   enters, not π₁(Σ).
3. **Residual finiteness** (external). D is non-orientable (it has RP² boundary components). Its orientation double
   cover D̃ is a compact orientable 3-manifold with 2-sphere boundary components; capping them with balls gives a closed
   orientable 3-manifold D̂ with π₁(D̂) = π₁(D̃). The fundamental group of every compact 3-manifold is residually
   finite (J. Hempel, *Residual finiteness for 3-manifolds*, Ann. of Math. Studies 111 (1987) 379–396, for Haken and
   geometric pieces; with Perelman's geometrisation for all closed orientable prime 3-manifolds; free products of
   residually finite groups are residually finite (Gruenberg 1957); see M. Aschenbrenner, S. Friedl, H. Wilton,
   *3-Manifold Groups*, EMS Series of Lectures in Mathematics, 2015, on residual finiteness). A group with a
   residually finite subgroup of index 2 is residually finite (**Lean** `resFin_of_finiteIndex`). So π₁(D) is
   residually finite.
4. **Separation in the amalgam** (**Lean** `separable_of_double`). Write of₀, of₁: Γ → Γ ∗_{H_Σ} Γ′ for the two
   inclusions. For g ∉ H_Σ the elements of₀(g) and of₁(g) differ: of₀(Γ) ∩ of₁(Γ) = (image of H_Σ) by the normal form
   theorem (Mathlib `Monoid.PushoutI.inf_of_range_eq_base_range`), and of₀(g) in that image would force g ∈ H_Σ
   (of₀ is injective, `Monoid.PushoutI.of_injective`). By residual finiteness some finite quotient p of π₁(D) has
   p(of₀ g) ≠ p(of₁ g). Put q(x) = (p(of₀ x), p(of₁ x)) ∈ Q × Q (Q = image of p), a homomorphism of Γ to a finite group.
   For h ∈ H_Σ we have of₀(h) = of₁(h), so q(h) = (y, y) for some y; if q(h) = q(g) then p(of₀ g) = y = p(of₁ g), a
   contradiction. So q(g) ∉ q(H_Σ). ∎

This is Long and Niblo's doubling argument (D. D. Long, G. A. Niblo, *Subgroup separability and 3-manifold groups*,
Math. Z. 207 (1991) 209–215, for incompressible boundary subgroups), applied to the image of a possibly compressible
boundary component; the only change is that the amalgam is taken over the image H_Σ. (Decidability of
"H_Σ = Γ" also follows from the solvability of the membership problem for finitely generated subgroups of 3-manifold
groups, S. Friedl and H. Wilton, *The membership problem for 3-manifold groups is solvable*, Algebr. Geom. Topol. 16
(2016); Theorem S adds that every negative answer has a finite, line-checkable witness of the kind already used in
Rounds 48–49.)

**What Theorem S does not give.** No bound on the degree of a certificate: residual finiteness is not effective
here. The degree needed is a function d(P) < ∞. Every certificate line found so far (Round 48's degree-3 and -4
certificates, the B4/B5/B6 verdicts of Round 49, the 10,042 of §3) has degree ≤ 6 (computed); the other non-free
classes were decided by counting criteria (Theorem C; the dihedral counts Δ₃, Δ₅, Δ₇ of Round 36 Prop. 5.2), which do
not exhibit a certificate, so their d(P) is not known (the two N-move examples of §2.2 have degree-3 certificates).
Whether d is bounded on a 3-deformation class (or by a function of V) is **open**.

### 1.3 Lean

`lean/ACResearch/Round50/StableSep.lean` (namespace `ACResearch.Round50.StableSep`; no `sorry`, no `native_decide`;
`nice -n 5 lake env lean ACResearch/Round50/StableSep.lean`, 6 s, no warnings; `#print axioms` for all nine):

| theorem | statement | axioms |
|---|---|---|
| `of_eq_of_mem` | in the double `G ∗_H G` (Mathlib `Monoid.PushoutI` over `Bool`) both copies of h ∈ H coincide | propext, Classical.choice, Quot.sound |
| `of_false_ne_of_true` | for g ∉ H the two copies of g differ (normal forms) | propext, Classical.choice, Quot.sound |
| `separable_of_double` | if `G ∗_H G` is residually finite then H is separable in G (step 4) | propext, Classical.choice, Quot.sound |
| `cert_of_separable` | H separable, g ∉ H ⟹ a finite set X, an action σ: G →* Perm X and x₀ with σ(h)x₀ = x₀ (h ∈ H), σ(g)x₀ ≠ x₀ | propext, Classical.choice, Quot.sound |
| `cert_of_double`, `cert_of_proper` | the composites: residual finiteness of the double ⟹ every g ∉ H, and every proper H, has a finite certificate | propext, Classical.choice, Quot.sound |
| `resFin_of_finiteIndex` | a group with a residually finite subgroup of finite index is residually finite (step 3: from the orientation double cover of D to D) | propext, Classical.choice, Quot.sound |
| `cert_of_double_cover` | the algebraic chain of steps 3–4 and Corollary S1: if a finite-index subgroup of `G ∗_H G` is residually finite, every g ∉ H has a finite certificate | propext, Classical.choice, Quot.sound |
| `fold_of` | the folding map `G ∗_H G → G` is the identity on both copies (the retraction of Long–Niblo; not needed by the proof above) | propext, Classical.choice, Quot.sound |

Not formalised: the topology (van Kampen for D, residual finiteness of 3-manifold groups, Round 48's identification
of Γ and H_Σ).

## 2. Finite quotients along T, N and L moves (Q1, second part)

### 2.1 What each move does to (Γ, H_Σ) and to a representation

Write the six sheets (corners) of a vertex v as in Round 36 §2.1 (`a = {A,B}, b = {A,C}, c = {B,C}, f = {C,D},
e = {B,D}, d = {A,D}`), c_v(f) for the number of corners of a cell f at v, and r_f for the boundary word of f.

* **T (proved; Rounds 35–36).** T preserves the orbifold O(P), hence N° and its boundary component Σ, so it
  preserves the pair (Γ, H_Σ) up to isomorphism (H_Σ up to conjugacy). Every homomorphism ρ: Γ(P) → G is carried
  to one of Γ(TP) with the same image and a conjugate boundary image; **every finite certificate persists along T**,
  and for every finite group G the class set 𝒬_G = {P : some ρ: Γ(P) ↠ G has ρ(H_Σ) ≠ G} is a union of T-classes.
* **N_v (Round 36 Proposition 2.1 (a)).** Γ(N_v P) = ⟨Γ-generators of P, y | y², r̂_f^{1+tw′(f)} (f old)⟩, where
  tw′(f) ≡ tw(f) + c_v(f) (mod 2) and r̂_f is r_f with y inserted at each corner of f at v on the sheets c, d; the new
  bigon is twisted. **Transport rule (proved, from that presentation):** for ρ ∈ Hom(Γ(P), G), the homomorphisms
  of Γ(N_v P) that agree with ρ on the old generators are exactly (ρ, t) with t ∈ G, t² = 1 and
  ρ(r̂_f(t))^{1+tw′(f)} = 1 for every cell f through v (the other cells impose nothing new). In particular
  (ρ, 1) is a homomorphism iff ρ(r_f) = 1 for every **twisted** cell f with c_v(f) odd (those become untwisted).
  Conversely (ρ₀, t) ∈ Hom(Γ(N_v P), G) restricts to Hom(Γ(P), G) iff ρ₀(r_f)^{1+tw(f)} = 1 for every f through v;
  for t = 1 this says ρ₀(r_f) = 1 for every cell untwisted in P with c_v(f) odd. So a representation can die in
  either direction, and t ≠ 1 can be forced.
* **L̃_v (Round 36 Proposition 2.1 (b)).** The same with y inserted on the sheets b and f, tw′(f) ≡ tw(f) + [f
  contains the corner c of v], one new twisted and one new untwisted bigon; the same transport rule with these
  insertions and flips.
* **The boundary changes.** χ(Σ) = 2 − k for every contractible P (χ(∂N°) = 2χ(N°) = 2 and the k projective planes
  contribute k; equivalently Σ has 4V triangles, 6V edges and 2V + 2 − k vertices, one per end of an untwisted cell
  and one per twisted cell). So N_v changes χ(Σ) by −Δtw, Δtw = 1 + Σ_f ±[c_v(f) odd] ∈ {−5, …, 7} (Round 36), and
  Σ, π₁(Σ) and H_Σ change with it; there is no transport rule for H_Σ comparable to the one for Γ, and whether a
  transported ρ keeps ρ(H_Σ) proper has to be computed.
* **Uniform persistence is the conjecture itself (Corollary S3).** "Every member of a candidate's class has a finite
  certificate" is equivalent to the candidate being a stable counterexample. A *fixed* group G with 𝒞 ⊆ 𝒬_G
  (one quotient type for all members) would be a 3-deformation invariant obstruction of the shape asked for; it is
  T-invariant by the first bullet, and the open points are N and L̃ (T^{±1} and N^{±1} already connect any two
  special spines of one class with ≥ 2 vertices, Matveev; Round 49 §3.2). B³'s class is never contained in 𝒬_G
  (its free members admit no certificate at all).

### 2.2 Census of A₅ and S₅ quotients with proper boundary image

`experiments/round50_stable_quot.cpp` (binary `quot50`) enumerates **all** homomorphisms Γ(P) → S₅ (Γ with the BFS
tree gauge of walk49; the first free generator runs over one representative of each conjugacy class, so every
conjugacy class of homomorphisms is met), and for each with image A₅ or S₅ computes ρ(H_Σ) as the subgroup generated by
the holonomies of the closed walks of the Σ graph at the triangle (0, 0). Every surjection onto A₅ or S₅ appears in
this list up to conjugacy, so Q_{A₅}(P) and Q_{S₅}(P) (P ∈ 𝒬_{A₅}, P ∈ 𝒬_{S₅}) are decided exactly when the
enumeration finishes (status OK). For tw ≥ 5 the full enumeration is too large (it grows roughly like 26^tw, 26 =
number of elements of order ≤ 2 in S₅; heuristic); there
`--stop 2` only looks for a witness (status STOP), with a leaf limit (status LIM: undecided).
Regions: every class of the V ≤ V₀ + 1 components of §4 (R107small, AK3, C4; U18asmall), all moves, tw unrestricted, and
the B³ control (Bing's house, V ≤ 4, all moves; `walk49 dsearch … --sample FILE --sampleprob 1`, which also records
walk49's verdict for each class).

**Results (computed; `bash experiments/round50_stable_runs.sh census S`; outputs `results/round50_stable_census.txt.gz`).**

| region | classes (tw ≤ 4, exhaustive) | in 𝒬_{A₅} | in 𝒬_{S₅} | in neither | tw ≥ 5: witnesses found |
|---|---|---|---|---|---|
| R107small, V ≤ 11 (147 classes) | 18 (tw 2: 9, tw 4: 9) | 18 | 18 | 0 | 129 classes (tw 5: 57, 6: 39, 8: 33), first witness only, ≤ 300,000 leaves; the run was stopped for time after 52: 33 with an S₅ witness (tw 5: 28, 6: 4, 8: 1), 19 undecided (tw 6: 5, 8: 14) |
| AK3, V ≤ 8 (285) | 105 (tw 2) | 105 | 105 | 0 | 180 (tw 5, 7, 9): not run |
| C4, V ≤ 9 (166) | 76 (tw 3: 15, tw 4: 61) | 76 | 76 | 0 | 90 (tw 5, 7, 9): not run |
| U18asmall, V ≤ 11 (388) | 56 (tw 4): only 2 finished (≈ 30 s per class), both in both sets | – | – | – | 332: not run |
| *control* Bing's house (B³), V ≤ 4 (2,207) | 2,104 (tw 0: 50, 1: 254, 2: 656, 3: 750, 4: 394) | 645 | 591 | 1,457 (50 tw = 0, 1,405 free, 2 D₇) | 103: not run |

* **Candidates.** In the V ≤ V₀ + 1 components of R107, AK3 and C4 **every** class with tw ≤ 4 (199 classes) lies
  in 𝒬_{A₅} ∩ 𝒬_{S₅} (exhaustive), and in every one of them some surjection onto A₅ and some surjection onto S₅ has a
  boundary image that is **intransitive** on {1, …, 5} (so each class has degree-5 certificates with image A₅ and
  with image S₅). For tw ≥ 5 the search is partial: of R107's first 52 high-tw classes, 33 have an S₅
  witness and 19 (tw 6, 8) are undecided — in the tw = 8 ones the first 300,000 leaves give 13,920 homomorphisms onto
  A₅ and 202,438 onto S₅, all with full boundary image. So **no class met refutes the persistence of an A₅ or an S₅
  quotient with proper boundary image**, but the high-tw classes are not settled; it is conceivable that H_Σ grows
  with tw (χ(Σ) = 2 − tw).
* **Control, B³'s class (V ≤ 4).** Here membership changes along moves: of the 2,104 classes with tw ≤ 4 (all decided exhaustively), the 50 with tw = 0 and the
  **1,405 free ones** (Theorem D, GAP index 1, `round48_stable_bdry.py` on all 1,410 cascade survivors; 5 survivors are
  not free, see below) lie in neither set — as they must, a free Γ has no certificate (this is also a consistency
  check of `quot50`: 1,405/1,405). Of the **649 non-free** classes (644 certified by the cascade THMC / D3 / D5 / D7 /
  B4, and 5 tw = 2 survivors on which GAP's low-index search to index 4 finds nothing), 645 lie in 𝒬_{A₅}, 591 in
  𝒬_{S₅}, 647 in at least one (intransitive boundary image: 620 for A₅, all 591 for S₅; in 25 classes every proper
  A₅ boundary image is transitive); the exceptions are 2 tw = 3 classes (B4) in 𝒬_{S₅} only and **2 tw = 2 classes (D7)
  with no surjection onto A₅ or S₅ at all**. The 5 survivors are non-free by their A₅ quotients: each has
  A₅-homomorphisms with boundary image ℤ/3, orbits (1, 1, 3) — degree-5 certificates found by `walk49 dtest --degn 6`
  and accepted by the line checker, `certificates/round50_stable_bing_open5_bcert.txt` — and others with boundary
  image ℤ/5 (proper but transitive).
* **Consequence: single N moves create and destroy all certificates (computed, line-checkable;
  `bash experiments/round50_stable_runs.sh nmove S`, `results/round50_stable_nmove_witness.txt`).** The V ≤ 4
  component of Bing's house contains free classes (no certificate of any kind, so outside every 𝒬_G) and classes of
  𝒬_{A₅} ∩ 𝒬_{S₅}; T preserves membership (§2.1), and explicit N moves cross between them:
  (a) **forward N destroys:** P₂ (V = 2, tw = 3) has A₅- and S₅-quotients with intransitive boundary image (quot50:
  32 resp. 168 such homomorphisms) and a degree-3 certificate (image S₃, boundary orbits (1, 2); Round 48's GAP
  program, accepted by the line checker; walk49 verdict THMC), while its N-neighbour Q₂ = N_v P₂ (V = 3, tw = 2) is
  **free** (Theorem D: GAP's coset enumeration gives H_Σ index 1);
  (b) **forward N creates:** Q (V = 3, tw = 2) is free and P = N_v Q (V = 4, tw = 3) has the same kinds of
  certificates as P₂.
  The moves were found with Round 32's Python engine (`experiments/round50_stable_nwitness.py`) and confirmed with
  the C++ engine (Q's canonical code is among the N-, resp. N⁻¹-neighbours that `mm35 neigh` lists for P). In (a)
  no A₅-representation of Γ(P₂) extends along the move (no admissible t in the transport rule of §2.1): Γ(Q₂) ≅
  ℤ/2 ∗ ℤ/2 has only dihedral finite quotients. So membership in 𝒬_G is **not** a 3-deformation invariant, for any
  G: a proof that a candidate's class lies in 𝒬_{A₅} would have to use the candidate. Whether R107's class lies in
  𝒬_{A₅} (or 𝒬_{S₅}) is **open**; it would imply that R107 is a stable counterexample (Corollary S3), so it is at
  least as hard as the question itself.
* **Observation (computed).** On B³'s V ≤ 4 component, A₅ and S₅ quotients almost decide freeness: a class with
  tw ≥ 1 lies in 𝒬_{A₅} ∪ 𝒬_{S₅} iff Γ is not free, except for the 2 D₇-certified classes above. On the candidates'
  regions every class with tw ≤ 4 is in both sets.
* Round 49's larger per-candidate BFS samples (V up to V₀ + 4) were prepared (`samp/*.lo`) but not run for lack of
  time (Round 51 lead 2).

### 2.3 Second check of the census (computed)

`experiments/round50_stable_gapquot.py` builds Γ(P) and generators of H_Σ with Round 48's Python code (Round 34's
decoder and face tracer; no code shared with `quot50` or `walk49`) and calls GAP 4.12 `GQuotients(K, G)` for
G = `AlternatingGroup(5)` and G = `SymmetricGroup(5)` (the groups actually used), K = `IsomorphismSimplifiedFpGroup`
image of Γ; for each epimorphism (up to Aut(G)) it tests whether the image of H_Σ is proper. Sample: 25 census classes
(stratified, seed 5050): Bing's component 16 (tw = 0; free with tw = 1, 2, 3, 4; non-free D3 with tw = 2, 3, 4), AK3 3
(D5), C4 3 (D3), R107 3 (D7, D7, cascade survivor). One GAP call per class (`bash experiments/round50_stable_runs.sh
gapcheck S`, ≤ 150 s each; all finished). **25/25 agree with `quot50`** on all four questions (an epimorphism onto
A₅ / S₅ exists; one with proper boundary image exists) (computed; `results/round50_stable_gapquot.txt`). Examples:
the free tw = 4 classes of Bing's component have 457 A₅- and 2,631 S₅-epimorphisms up to Aut, **none** with proper
boundary image (as Theorem D requires); a non-free tw = 4 class there has 56 of 719 (A₅) and 188 of 3,172 (S₅) with
proper boundary image; AK3's D5 classes 5/5 and 14/14; R107's survivor 13/13 and 6/6.



## 3. R107's 10,042 undecided classes are non-free (Q1, first part)

Round 49 left 10,042 of the 12,042 cascade survivors of R107's BFS region (V ≤ 14, tw ≤ 6) undecided (all tw = 2;
V = 11: 11, V = 12: 242, V = 13: 912, V = 14: 8,877); its stratified sample of 2,000 was decided by degree-5
certificates. Here `walk49 dtest --degn 6` was run on all 10,042 (the survivor list minus the sample; four resumable
segments of 2,486–2,572 lines; `bash experiments/round50_stable_runs.sh r107 S`).

**All 10,042 are proved non-free (computed), every one by a degree-5 certificate (B5; B6 never needed).**
* **walk49 dtest**: 2,572 + 2,497 + 2,487 + 2,486 = 10,042 classified, all `tw=2 B5` (the B6 test was never
  reached) (`results/round50_stable_r107rest.dt`).
* **Line checker** (Round 48's `round48_stable_bcheck.py`, its own Python decoder; `bash
  experiments/round50_stable_runs.sh r107check S`): `10042 certificate lines, 10042 accepted; accepted by kind
  {'deg5': 10042}; rejections {}` (10 s).
* **Images and boundary images** (`round49_stable_certstat.py`): image A₅ for 1,237 (boundary-image orbits (1,1,3),
  |ρ(H_Σ)| = 3: 152; (1,4), 4: 110; (2,3), 6: 975) and image S₅ for 8,805 ((1,2,2), 4: 3,298; (2,3), 12: 5,507);
  ρ(H_Σ) is intransitive in every case.
* **Second proof (Round 49 Proposition 4.4).** All 10,042 have tw = 2, and the checked homomorphisms are onto A₅ or
  S₅, which are not dihedral, whereas a free Γ with tw = 2 is ℤ/2 ∗ ℤ/2, all of whose finite quotients are dihedral.
  So each is non-free without Theorem D (given the checker's verification of the relators and certstat's images).

With Round 49, **every one of the 2,439,316 classes met in the seven candidates' classes is proved non-free** (THMC,
D3, D5, D7, B4, B5 or B6); the R107 survivors split as 12,042 B5 (2,000 + 10,042). For the 12,042 (all tw = 2 except
228 at tw = 3) Proposition 4.4 of Round 49 gives a second proof without Theorem D whenever the image is not dihedral
(tw = 2): A₅ and S₅ are not generated by two involutions.


## 4. Downward searches from the candidates' spines (Q2)

### 4.1 Local minimality at V₀ + 1 and V₀ + 2

`mm35 search FILE NAME CAP T,Tinv,N,Ninv,L,Linv --target V₀−1 --tw0 1` (Round 33/35's move engine
`experiments/round35_stable_mm.cpp`, unchanged; **all six moves, no bound on tw**; it stops at the first class with
V < V₀ or with tw = 0, and otherwise lists the whole component of the spine in the graph of special polyhedra with
≤ CAP vertices). Spines as in Round 49 §3.1 (AK3: Round 49's new spine; the others Round 33/35/36's reduced spines).
Commands: `bash experiments/round50_stable_runs.sh down S` (computed):

| spine | V₀ | cap V₀ + 1: status, classes, least V, least tw | cap V₀ + 2: status, classes, least V, least tw |
|---|---|---|---|
| AK3 | 7 | exhausted, 285, 7, 2 | exhausted, 31,971, 7, 2 |
| C4 | 8 | exhausted, 166, 8, 3 | exhausted, 16,422, 8, 2 |
| R137small | 9 | exhausted, 29, 9, 4 | exhausted, 24,325, 9, 2 |
| R107small (F₃) | 10 | exhausted, 147, 10, 2 | exhausted, 26,479, 10, 2 |
| U18asmall | 10 | exhausted, 388, 10, 4 | exhausted, 80,492, 10, 3 |
| V20csmall | 10 | exhausted, 33, 10, 5 | exhausted, 4,326, 10, 4 |
| V22small | 13 | exhausted, 627, 13, 6 | exhausted, 115,846, 13, 3 |
| **V20asmall** | **13** | exhausted, 496, 13, 2 | **target: a 12-vertex class after 1,613,578 classes (508 s)** |
| **V20bsmall** | **14** | exhausted, 3,956, 14, 4 | **target: a 13-vertex class (tw 8) after 2,326,548 classes (632 s)** |
| F8small | 16 | exhausted, 1,560, 16, 3 | 600 s limit: 1,821,081 classes (1,753,600 expanded), least V 16, least tw 3 (not exhausted) |
| E562small | 20 | exhausted, 4,596, 20, 7 | 600 s limit: 1,614,044 classes (1,475,328 expanded), least V 20, least tw 4 (not exhausted) |
| *control* AK2 (AC-trivial) | 5 | **target at once: V = 4 after 48 classes** | – |

* Every exhausted count above that Round 33 also computed (with T, N only) is reproduced exactly: C4 166 and 16,422,
  R107small 147 and 26,479, R137small 24,325, U18asmall 80,492, V22small 115,846. So the moves L^{±1} add no class
  to these components (computed), as Round 32 had seen for C4 at cap 10.
* **So all eleven spines are locally minimal at V₀ + 1, and the seven whose cap-V₀ + 2 search finished (AK3, C4,
  R137, R107, U18a, V20c, V22) are locally minimal at V₀ + 2 (computed; tw unrestricted, all moves); V20a and V20b
  are not (§4.2, §4.3); E562 and F8 are undecided at V₀ + 2.** No class with tw = 0 was met; the least tw met at
  cap V₀ + 2 is 2 (AK3, C4, R137, R107), 3 (U18a, V22) or 4 (V20c). The AK(2) control (AC-trivial, same builder as AK3) drops below
  its starting V at once.
* Independent second check (Round 32's Python engine `round32_stable_moves.py search --slack 1`, all six moves, its own
  canonical form) reproduces every count exactly: AK3 285, C4 166, R137small 29, R107small 147, U18asmall 388,
  V20csmall 33, V22small 627, V20asmall 496 (all exhausted, least V = V₀), and for the new spines V20a11 56 (least
  V 11) and V20b13 4,983 (least V 13) (0.7–155 s each; `results/round50_stable_down.txt`). V20bsmall, F8small and
  E562small were not re-run in Python.

### 4.2 V20a's class contains a 12-vertex and an 11-vertex special polyhedron (computed, certified paths)

The cap-15 search from V20asmall (V₀ = 13) reached a 12-vertex class (tw = 7) after 1,546,735 expansions
(1,613,578 classes generated); a descent from it (`mm35 descend … 2`) reached an **11-vertex class V20a11 (tw = 7)**
in 5 more moves:

* **Path certificate** `certificates/round50_stable_v20a_13to11.path` (slot encoding, Round 33's format): 30 moves
  V20asmall (13) → … → V20a12 (12) → … → V20a11 (11), kinds T T N⁻¹ T N⁻¹ T N⁻¹ T T⁻¹ T T⁻¹ T N⁻¹ T T⁻¹ T T⁻¹ T N⁻¹
  T T⁻¹ T N⁻¹ T⁻¹ T⁻¹ (to V = 12) T T⁻¹ T T⁻¹ T⁻¹ (to V = 11); every polyhedron on the path has V ≤ 15.
* **Verification (independent code):** `round33_stable_pathverify.py … --cand V20a` (Round 25/27/31/32 Python only)
  confirms **every one of the 30 steps in both directions**, validates every polyhedron (special, χ = 1, H₁ = H₂ = 0),
  and Round 31's certifier accepts both ends against V20a's presentation (start: 2 attempts; end: 13 attempts,
  relators aBBBBabbb, aaaaaBBBAbbbAAAB after Tietze reduction). Round 33's certificate
  `certificates/round33_stable_path_V20a.txt` (51 moves, Round 31's 28-vertex spine → 13) ends exactly at V20asmall
  (equal canonical codes, checked), so V20a11 lies in the 3-deformation class of V20a's presentation complex.
* V20a11: V = 11, 22 edges, 12 cells, tw = 7; Γ(V20a11) is **not free** (walk49 `dtest`: Δ₃ = 8, verdict D3), as is
  V20a12 (Δ₃ = 8).
* **Local minimality of V20a11:** cap 12 (slack 1): exhausted, 56 classes, least V 11; cap 13 (slack 2): exhausted,
  46,903 classes, least V 11 (least tw 4); cap 14 (slack 3): **exhausted, 4,093,469 classes, least V 11, least
  tw 3** (1,219 s; 7 classes with V = 11). So V20a11 is locally minimal at slack 3; the component of V20a11 among
  polyhedra with ≤ 14 vertices has no class with V ≤ 10 and none with tw = 0.
* So V20a's best known spine drops from 13 (Round 33) to 11 vertices. This does **not** eliminate V20a: an
  elimination needs a member with free Γ, or with V ≤ 6 (then Fagan–Qiu–Wang's tables, arXiv:2412.12293, show that it
  3-deforms to a point; external), or with tw = 0.

The descent used T, T⁻¹, N⁻¹ only: Round 33's T,N search at cap 15 stopped at its 150 s limit (496,069 classes),
before the 1.5 million classes this one needed.

### 4.3 V20b's class contains a 13-vertex special polyhedron (computed, certified path)

The cap-16 search from V20bsmall (V₀ = 14) reached a 13-vertex class (tw = 8) after 2,326,548 classes (1,590,838
expansions, 632 s); `mm35 descend … 2 --order Vtw` then lowered tw to 6 at V = 13 in 4 more moves (T N⁻¹ T N⁻¹).

* **Path certificate** `certificates/round50_stable_v20b_14to13.path`: 29 moves V20bsmall (14) → V20b13 (13), kinds
  T T T⁻¹ T N⁻¹ T N⁻¹ T T⁻¹ T T⁻¹ T N⁻¹ T T⁻¹ T T⁻¹ T T⁻¹ T T⁻¹ T T⁻¹ T⁻¹ N⁻¹ (to V = 13) T N⁻¹ T N⁻¹; every
  polyhedron on the path has V ≤ 16.
* **Verification:** `round33_stable_pathverify.py … --cand V20b` confirms all 29 steps in both directions and
  validates every polyhedron; end V = 13, E = 26, F = 14, χ = 1, H₁ = H₂ = 0, tw = 6; Round 31's certifier accepts the
  start (6 attempts) and the end (1 attempt; relators AbabAAbabABaaBABabA, aBBBBab). Round 33's certificate
  `certificates/round33_stable_path_V20b.txt` (18 moves) ends exactly at V20bsmall (equal canonical codes, checked),
  so V20b13 lies in the 3-deformation class of V20b's presentation complex.
* Γ(V20b13) is not free (walk49 `dtest`: Δ₃ = 3, Δ₅ = 10, verdict D3); likewise the first 13-vertex class (tw 8,
  Δ₃ = 3, Δ₅ = 8).
* **Local minimality of V20b13:** slack 1: exhausted, 4,983 classes, least V 13 (mm35 and Round 32's Python engine
  agree exactly); slack 2 (cap 15): **exhausted, 1,690,918 classes, least V 13, least tw 2** (360 s; 163 classes with
  V = 13, one of them with tw = 2). So V20b13 is locally minimal at slack 2.


## 5. Files and reproduction

Programs (new):
* `experiments/round50_stable_quot.cpp` — `quot50`: exhaustive census of Hom(Γ(P), S₅) with images and boundary images
  (§2.2); includes Round 49's `walk49` source in a namespace (nothing changed).
* `experiments/round50_stable_gapquot.py` — independent GAP check of the census (GQuotients onto A₅, S₅; Round 48's
  Python presentation builder) (§2.3).
* `experiments/round50_stable_nwitness.py` — finds single moves from a class with an intransitive A₅ boundary image
  to a free class (Round 32's Python engine; §2.2).
* `experiments/round50_stable_runs.sh` — every command: `build`, `r107`, `r107check`, `down`, `v20a`, `v20b`,
  `pycheck`, `census`, `nmove`, `gapcheck` (`bash experiments/round50_stable_runs.sh STEP S`, S an absolute scratch
  directory; Round 49's scratch spine files are needed for `build`).
* `lean/ACResearch/Round50/StableSep.lean` (§1.3).

Unchanged programs used: `round49_stable_walk.cpp` (walk49), `round35_stable_mm.cpp` (mm35: `search`, `descend`,
`canon`), `round32_stable_moves.py` (Python BFS), `round33_stable_pathverify.py`, `round48_stable_bdry.py`,
`round48_stable_bcheck.py`, `round49_stable_certstat.py`.

Results and certificates:
* `results/round50_stable_r107rest.dt` (walk49 verdicts of the 10,042 classes, in the order of
  `results/round49_stable_r107_survivors.txt.gz` minus the sample), `results/round50_stable_r107rest_checks.txt`
  (line checker and certstat outputs); `certificates/round50_stable_r107rest_bcert.txt.gz` (10,042 BCERT lines).
* `results/round50_stable_down.txt` (every `mm35 search` / `descend` summary of §4, the V20a and V20b runs, the
  Python re-runs); `certificates/round50_stable_v20a_13to11.path` (30 moves) and
  `certificates/round50_stable_v20b_14to13.path` (29 moves; slot encoding, Round 33's format);
  `results/round50_stable_v20a_verify.txt`, `results/round50_stable_v20b_verify.txt` (pathverify outputs);
  `results/round50_stable_v20a_spines.txt`, `results/round50_stable_v20b_spines.txt` (the new 11-, 12- and 13-vertex
  spines, slot encoding, canonical codes, walk49 verdicts).
* `results/round50_stable_census.txt.gz` (every census line, per region, and every class of each region with its
  walk49 verdict),
  `results/round50_stable_bing_thmD.ver` (Theorem D on the 1,410 survivors of Bing's V ≤ 4 component),
  `certificates/round50_stable_bing_open5_bcert.txt` (the 5 degree-5 certificates, A₅),
  `results/round50_stable_gapquot.txt` (§2.3), `results/round50_stable_nmove_witness.txt` (the two N moves of §2.2
  with their certificates, Theorem D verdicts and the C++ move check).

## 6. Leads for Round 51

1. **Descents below Round 33's spines.** V20a's class went 13 → 11 and V20b's 14 → 13 this round, in both cases
   only because a cap-V₀ + 2 search was allowed 1.5–2.3 million classes (Round 33 had stopped at 150 s): Round 33's
   "reduced" spines are not minimal. Push V20a11 (slack 4) and V20b13 (slack 3) with a disk-backed
   or tw-stratified store, or anneals from the new spines; give E562 and F₈ larger cap-V₀ + 2 budgets. A member with
   V ≤ 6 would make the candidate stably AC-trivial by Fagan–Qiu–Wang (external); a member with free Γ or tw = 0
   likewise (Corollary 1.4).
2. **A persistent quotient for R107's class.** Every tw ≤ 4 class met in the candidates' regions has A₅ and S₅
   quotients with intransitive boundary image, while in B³'s class these properties track freeness. Test 𝒬_{A₅} on
   much larger regions (R107's V ≤ 14 BFS: 189,609 classes, Round 49's prepared samples; a cheap existence search
   suffices for membership) and settle the high-tw classes (19 of R107's first 52 tw ≥ 5 classes undecided; at tw = 8
   every enumerated A₅-homomorphism had full boundary image). The two N moves of §2.2 show that an extension
   statement "every A₅-certificate of P extends along every N_v" is false in general, so a proof that 𝒬_{A₅} contains
   R107's class (the shape of a stable obstruction, Corollary S3) must use the class itself.
3. **Certificate degree.** Theorem S gives existence, not size. Find a non-free Γ(P) needing degree ≥ 7, or prove a
   bound (e.g. via effective residual finiteness of the double, or via the A₅ phenomenon); and formalise the
   covering-space identification of Round 48's checker (the remaining non-Lean part of Theorem D's certificates).

