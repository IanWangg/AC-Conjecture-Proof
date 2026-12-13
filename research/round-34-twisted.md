# Round 34, track `twisted`: deciding the conjugacy questions of the chirality route

2026-12-13. **No disproof is claimed.** No candidate was eliminated: no conjugacy u ~ t^{±1} was found for any
of the 501 questions. Every one of them was answered **no**, by a finite quotient of G_W of derived length ≤ 3.

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | **Proposition 1 (3-step solvable obstruction).** For a fibred (or ascending) one-relator group G = F ⋊_φ ⟨x′⟩, a twisted conjugacy h_t = k h_u φ(k)⁻¹ forces a linear system over F_ℓ[A] to be consistent, for every finite quotient A = F_q[s]/(f) of the Alexander module and every prime ℓ. Inconsistency proves u ≁ t^{±1}. The system is exactly twisted conjugacy in the finite group F/K′K^ℓ, K = ker(F → A). | proved (§2) |
| 2 | Lemma 2 (substitution reduction: r·|A| unknowns → |A| unknowns) and Lemma 3 (ascending HNN case: conjugacy = twisted conjugacy in the base). | proved (§2) |
| 3 | **All 438 FL1-open halves are refuted** (V22 107/107, V20b 156/156, U₁₈ᵃ 37/37, F₃ 138/138). | computed; each refutation is a certificate checked by two independent checkers (§4) |
| 4 | **All 33 open family-length-2 candidates are refuted, both halves each** (V20b 12, V22 10, F₃ 11). With Round 33's 30: **63/63 FL2 candidates refuted, 0 eliminated, 0 open.** | computed, as in 3 |
| 5 | 485 of the 501 refutations are re-proved by a third, method-independent test: non-conjugacy in the finite group G/N′N^ℓ, N = ker(G → A ⋊ C_M), of order |P|·ℓ^{dim V} (e.g. 72·3⁹), by a Reidemeister–Schreier rewriting written from scratch in GAP. It uses no fibre basis, no Fox calculus and not Proposition 1. The other 16 have |A| > 64 and were not run. | computed (§4.3) |
| 6 | Calibration: 0 separations on 46 + 232 + 48 true conjugacies; 6/6 negative controls separated; Proposition 1's equations hold exactly over ℤ[ℤ^r] for the 22 known conjugacies with explicit k; 0 of 448 tampered certificates accepted, by either checker. | computed (§3) |
| 7 | The chirality route of Rounds 30–33, **inside its enumeration bounds**, is now closed: no FL1-open import and no FL2 chain has frame ratio outside D. The bounds that remain are listed in §6. | computed (summary of 3–4 with Rounds 32–33) |
| 8 | Question 2 of the plan (a complete decision procedure) was not needed for these lists and was not implemented. No Lean file was written. | — |

Round 33 proved that metabelian quotients G/G″ (and nilpotent quotients) cannot separate these halves, since
G^ab ≅ ℤ and Δ(1) = ±1. Proposition 1 goes one derived step further. The quotients (F/K′K^ℓ) ⋊ ℤ are
quotients of G/G‴, because G′ = F and K ⊇ F′. Their finite images separate every question left open.

## 1. Setting

Notation as in research/round-33-collins.md, Lemma 1.1 and 1.2. Let W be a relator with G_W^ab ≅ ℤ and
χ: G_W → ℤ. In the Magnus–Moldavanskii basis x′ (χ = 1), y′ (χ = 0), a_i = x′^i y′ x′^{−i}:
- **fibred W:** G = F ⋊_φ ⟨x′⟩, F = F(b_0, …, b_{r−1}), b_i = a_{m+i}, φ(b_i) = b_{i+1} (i < r−1),
  φ(b_{r−1}) = τ;
- **ascending W:** only the top index is unique, and G is the ascending HNN extension of H = F(b_0..b_{r−1})
  along the injective endomorphism φ (same formulas). One relator (F₃'s xxxxxyXYxyxyyXY) is descending, i.e.
  only its bottom index is unique; W⁻¹ (same group, χ ↦ −χ) is then ascending.

An element of χ = ±1 is normalised to h x′ with h ∈ F (or H), inverting it first if χ = −1. Lemma 1.2: u ~ t^{±1}
iff h_t = k h_u φ(k)⁻¹ for some k ∈ F. Φ ∈ M_r(ℤ) is the companion matrix of φ on F^ab = ℤ^r. Its
characteristic polynomial is ±Δ, and det(1 − Φ) = ±Δ(1) = ±1.

## 2. The obstruction

**Fox calculus.** For w ∈ F let ab(w) ∈ ℤ^r and ∂w = ((∂w/∂b_i)^ab)_i ∈ ℤ[ℤ^r]^r (left Fox derivatives,
abelianised; t^v is the group element v ∈ ℤ^r). Then ∂(vw) = ∂v + t^{ab v}∂w and Σ_i ∂w_i (t_i − 1) = t^{ab w} − 1
(fundamental formula). Put σ(t^v) = t^{Φv}, a ring endomorphism of ℤ[ℤ^r], and J_ij = ∂(φ(b_i))_j. The
chain rule reads ∂(φw)_j = Σ_i σ(∂w_i) J_ij.

**Proposition 1 (proved).** Suppose h_t = k h_u φ(k)⁻¹ with k ∈ F, and put κ = ab(k), g = ∂k, η = ab(h_t). Then
1. (1 − Φ)κ = ab(h_t) − ab(h_u), so κ is the unique (integral) solution;
2. (*) g_j − t^η Σ_i σ(g_i) J_ij = ∂(h_t)_j − t^κ ∂(h_u)_j for every j;
3. (cocycle) Σ_i g_i (t_i − 1) = t^κ − 1.

Let π: ℤ^r → A be onto a finite abelian group with π∘Φ = μ∘π, and ℓ a prime. Apply the induced ring map
ℤ[ℤ^r] → F_ℓ[A] (σ becomes t^a ↦ t^{μa}). The result is a linear system over F_ℓ with unknowns
ḡ ∈ F_ℓ[A]^r. If it is inconsistent, then u is conjugate neither to t nor to t⁻¹ in G_W.

*Proof.* (1) Apply ab: ab(φk) = Φκ. (2) ∂(k h_u φ(k)⁻¹) = g + t^κ ∂h_u − t^{κ + ab h_u − Φκ} ∂(φk), and
κ + ab h_u − Φκ = η by (1). Then use the chain rule. (3) is the fundamental formula for k. Ring homomorphisms
preserve the three identities. ∎

The certificates use A = F_q[s]/(f), with b_i ↦ s^i and μ = multiplication by s. Then π∘Φ = μ∘π holds iff
s^r ≡ Σ_i ab(τ)_i s^i mod f, i.e. iff f divides the characteristic polynomial of Φ mod q. The checkers verify
this. Since F_q[s]/(Δ̄) is a cyclic module, every Φ-invariant quotient of ℤ^r/q is of this form, so (q, f)
determines A. The search produced A as the cyclic module spanned by a vector w₀ under w ↦ wΦ; f is the
minimal polynomial of w₀.

**Remark (proved; not needed for soundness; fibred case).** Let K = ker(F → A). The reduced system is consistent iff h_u
and h_t are φ̄-twisted conjugate in the finite group Q = F/K′K^ℓ, of order |A|·ℓ^{1+|A|(r−1)}. Proof sketch:
- 0 → K/K′K^ℓ → F_ℓ[A]^r → F_ℓ[A] → F_ℓ → 0 is exact. It is the relation sequence of F → A tensored with F_ℓ,
  and that stays exact because the augmentation ideal is ℤ-free.
- So the mod-ℓ Magnus map embeds Q into F_ℓ[A]^r ⋊ A, with image cut out by the cocycle condition.
- The A-component of a twisted conjugator is forced to be π(κ), because 1 − s is a unit of A: f(1) divides
  Δ(1) = ±1 in F_q.

Hence each certificate exhibits a finite quotient Q ⋊ C_n of G (any n ≥ 3 divisible by the order of φ̄) in which
u ≁ t^{±1}.

**Lemma 2 (substitution reduction; proved).** J_ij = δ_{j,i+1} for i < r − 1. So (*)_j for j < r − 1 gives
g_0 = c_0 + t^η σ(X) J_{r−1,0} and g_j = c_j + t^η σ(g_{j−1}) + t^η σ(X) J_{r−1,j}, with c_j the right-hand side
and X = g_{r−1}. Each g_j is an affine function of X. Substituting into (*)_{r−1} and the cocycle condition gives
an equivalent system of 2|A| equations in |A| unknowns, instead of (r+1)|A| × r|A|. The searcher's `scan2`
needs σ invertible (fibred W only). The checkers' reduced paths use only forward maps.

**Lemma 3 (ascending case; proved).** Let G = ⟨H, x′ | x′hx′⁻¹ = φ(h)⟩ with φ an injective endomorphism of H.
Every element of exponent 1 is conjugate to some h x′ with h ∈ H, and h x′ ~ h′ x′ iff h′ = k h φ(k)⁻¹ for
some k ∈ H.

*Proof.*
- Since x′h = φ(h)x′, every g ∈ G has the form x′^{−a} k x′^{b} (a, b ≥ 0, k ∈ H). For exponent 1 this is
  conjugate by x′^a to k x′.
- If g(hx′)g⁻¹ = h′x′, replace g by g(hx′)^{−e} (e = exponent of g). Then g = x′^{−a} k x′^{a}, and
  g(hx′)g⁻¹ = x′^{−a}(kφ^a(h)φ(k)⁻¹)x′^{a+1}. This gives φ^a(h′) = k φ^a(h) φ(k)⁻¹.
- For every z we have φ(z) = z⁻¹·z·φ(z⁻¹)⁻¹, so z and φ^a(z) are twisted conjugate. Twisted conjugacy is an
  equivalence relation, hence h′ ~_φ h. ∎

Proposition 1 holds verbatim for H, with σ a ring endomorphism; det(1 − Φ) = ±1 still holds. Elements are
moved above the bottom index by conjugating with x′^c before rewriting.

## 3. Implementation, certificates, calibration

**Searcher** (`experiments/round34_twisted_meta.py`, built on Round 33's `round33_collins_fbc.py`).
- It works with raw χ-heights and reduced Magnus images computed by recurrences. Expanding far-height letters
  into the window is exponential, so it never does that.
- Modules: for each prime q ≤ QMAX and each irreducible factor f of Δ mod q, row vectors w₀ in the left kernel
  of f^e(Φ) mod q (one basis vector and two random elements of that kernel) define quotient maps v ↦ (w₀Φ^j v)_{j<d}. This gives
  A = F_q[s]/(f′), with f′ the minimal polynomial of w₀ and |A| ≤ AMAX.
- It then tests consistency for ℓ in a list of primes, using the full system (`scan`, `asc`) or Lemma 2 (`scan2`).
- Output: one certificate line `METASEP W u t q= f= ell=`.

**Certificate checkers.** They share no code with the searcher or with each other, and trust nothing in the line
beyond W, u, t, q, f, ℓ.
- `experiments/round34_twisted_metacheck.py` (Python/numpy) computes:
  - its own Nielsen basis, heights and fibred/ascending structure;
  - the module-map check (f | charpoly mod q);
  - exact rational κ;
  - the reduced Magnus images;
  - the system, which it solves by two methods, full rank comparison and the Lemma 2 reduction (float64-BLAS
    elimination mod ℓ). Mode `both` requires the two methods to agree.
- `experiments/round34_twisted_metacheck.g` (GAP) is an independent implementation of the same certificate
  semantics (full system via `RankMat` over GF(ℓ); `MODE := "reduced"` for Lemma 2).

**Third check, independent of the method** (`experiments/round34_twisted_direct.g`, GAP).
1. Build A = F_q[s]/(f) and the affine group P = ⟨translations, multiplication by s⟩ on A.
2. Search images x ↦ T_{a_x}S^{±χ(x)}, y ↦ T_{a_y}S^{±χ(y)}. Accept them only if W evaluates to 1 (von Dyck)
   and they generate all of P.
3. With N = ker, compute V = N/N′N^ℓ by Reidemeister–Schreier written out directly (cosets = elements of P,
   breadth-first Schreier tree, rewritten relators p W p⁻¹).
4. u ~ t^{±1} in G/N′N^ℓ iff, for some sign and some c̄ ∈ P with c̄⁻¹ū c̄ = t̄^{±1}, the class
   [c t^{±1} c⁻¹ u⁻¹] lies in span(relators) + span{[z] − [u z u⁻¹]} (z over the Schreier generators).

This is plain linear algebra over F_ℓ. A "DIRECT NO" proves u ≁ t^{±1} in a finite quotient of G. It relies only on
the presentation, so it does not depend on Lemma 1.1, Lemma 1.2 or Proposition 1.

**Calibration and soundness tests** (computed; inputs in `results/round34_twisted_controls.txt`, outputs in
`results/round34_twisted_calibration.txt`):

| test | expected | result |
|---|---|---|
| 22 conjugacies with explicit conjugator k (`results/round33_collins_positive.txt`): k h_u φ(k)⁻¹ = h_t, ab k = κ, (*) and cocycle exactly over ℤ[ℤ^r] (`round34_twisted_checkstar.py`) | all hold | 22/22 |
| 46 fibred true conjugacies (round-32-conj §4.3 (A): halves of the verified chains of E59, E120, E209), `scan` and `scan2` | 0 separations | 46/46 METANOSEP, both solvers |
| 6 negative controls (round-32-conj §4.3 (B)) | separations | 6/6 METASEP (q = 2, ℓ = 2, 3) |
| 232 random true conjugates g u^{±1} g⁻¹ of actual half elements | 0 separations | 226 METANOSEP, 6 not fibred, 0 SEP |
| 48 random true conjugates on the ascending relators (`asc`) | 0 separations | 48/48 METANOSEP |
| 304 + 144 tampered certificates: true conjugacies with genuine (q, f, ℓ) data | all rejected | Python checker 0/304, 0/144 valid; GAP checker 0/304, 0/144 (full and reduced) |
| direct test (§3, Fox-free) on the same tampered lines | never "NO" | 0 NO; all lines in range QCONJ (§4.3) |

## 4. Results

### 4.1 Runs (computed; raw output `results/round34_twisted_runs.txt`)

Input: the 438 FL1-open halves of `results/round34_coord_open1.txt` and the 66 halves of the 33 open FL2
candidates (`results/round33_coord_open_fl2.txt`, open lines of `results/round33_collins_status.txt`).
Together that is 504 entries and 501 distinct halves.
- Run 1, `scan`, q ≤ 13, |A| ≤ 64, ℓ ∈ {2,3,5,7} (about 3 min): 481 separated, 17 not separated, 6 ascending
  (not handled by `scan`).
- Run 2, `scan2` on the 17, q ≤ 61, |A| ≤ 1024, ℓ ≤ 13: 17/17 separated.
  - V22 xxxxxyXXXXXyyXXXY: q = 2, deg f = 9, |A| = 512.
  - V20b xxxxyXyxxxYXXYxYY: q = 17, 19, |A| = 19, 289, 361.
  - F₃ xxxxyXyxxyy: |A| = 256.
- Run 3, `asc` on the 6 ascending halves (V20b xxxxyXXYYXXyxxxyy ×5; F₃ xxxxxyXYxyxyyXY via W⁻¹): 6/6
  separated (q = 2).

Parameters of the 501 certificates:
- q = 2: 325, 3: 22, 5: 57, 7: 43, 11: 28, 13: 16, 17: 2, 19: 8;
- |A| ≤ 8: 107, 9–16: 238, 17–32: 102, 33–64: 38, > 64: 16;
- ℓ = 2: 396, 3: 60, 5: 27, 7: 16, 13: 2.

### 4.2 Certificate checks (computed; `results/round34_twisted_checks.txt`)

`certificates/round34_twisted_meta_sep.txt` holds 501 lines, one per distinct half.
- `python3 experiments/round34_twisted_metacheck.py certificates/round34_twisted_meta_sep.txt both`:
  **501 valid, 0 invalid**, full and reduced systems agreeing on every line (420 s).
- `gap -q -o 2g d.g experiments/round34_twisted_metacheck.g` (data from `round34_twisted_metacheck_gapdata.py`):
  **501 valid, 0 invalid** (45 s; full system where (r+1)|A| ≤ 3000, Lemma 2 otherwise). With
  `MODE := "reduced"` (Lemma 2 on every line), again 501 valid, 0 invalid (44 s).

### 4.3 Direct finite-quotient test (computed)

`gap -q -o 2g data.g experiments/round34_twisted_direct.g` with data from
`round34_twisted_metacheck_gapdata.py`:
- On the certificate file (`MAXA := 64`): **485 DIRECT NO**, 0 QCONJ, 16 skipped (|A| > 64), in 134 s. The
  separating quotients are explicit finite groups of order |P|·ℓ^{dim V}. They range from 20·3⁵ = 4860
  (V20b xxxxxxxyXXXyyXY) and 10·5⁴ = 6250 (U₁₈ᵃ xxxxyxyyxxxYYXXXXYY) up to 4032·2^251 (|P| ≤ 4032,
  dim V ≤ 251). So 485 refutations hold in an explicit finite quotient G/N′N^ℓ. The computation shares nothing with the
  certificate checkers except the input (W, u, t, q, f, ℓ). The 16 skipped lines (|A| = 128–512) rest on the two
  checkers of §4.2.
- On the tampered (true-conjugacy) lines: 0 DIRECT NO (a NO there would be a bug); every line in range gives
  QCONJ. Counts are in `results/round34_twisted_checks.txt` §T5–T6.

### 4.4 Status (computed; `results/round34_twisted_status.txt`, by `experiments/round34_twisted_status.py`)

**FL1-open halves** (one YES would eliminate the candidate, since R ∉ D):

| family | halves | refuted (NO) | YES / eliminated | open |
|---|---|---|---|---|
| V22 | 107 | 107 | 0 | 0 |
| V20b | 156 | 156 | 0 | 0 |
| U₁₈ᵃ | 37 | 37 | 0 | 0 |
| F₃ | 138 | 138 | 0 | 0 |
| total | 438 | 438 | 0 | 0 |

**FL2 candidates** (a chain needs both halves YES):

| family | candidates | refuted R33 | refuted R34 | eliminated | open |
|---|---|---|---|---|---|
| V20b | 25 | 13 | 12 | 0 | 0 |
| V22 | 15 | 5 | 10 | 0 | 0 |
| F₃ | 23 | 12 | 11 | 0 | 0 |
| total | 63 | 30 | 33 | 0 | 0 |

All 66 halves of the 33 Round-34 refutations have a NO certificate, so each refutation is doubly covered. Halves
are matched up to cyclic permutation and inversion of W, u and t.

## 5. The positive direction

No YES was found, so plan questions 2–3 (decision procedure for survivors; turning a YES into an elimination)
did not arise. There were no survivors. The coordinator verifiers (acverify, chirality and quotient replay) were
therefore not needed. Bogopolski–Martino–Maslakova–Ventura / Brinkmann was not implemented.

## 6. What is ruled out, and which bounds remain

**Computed (with Rounds 32–33).** Every chain that the Round 32/33 engines produced inside the bounds below,
after their necessary filters, is now refuted. The candidate lists are computed (one implementation each); each
refutation is a checked certificate. So inside these bounds no chirality chain of the Lemma-D/E72 shapes has
frame ratio outside D:
- FL2 chains (Round 32 bridge3):
  - V20b: teleport seeds cap 28, partner WL ≤ 19, |u| ≤ 22 (11,576 candidates);
  - V22: WL ≤ 21, |u| ≤ 24 (5910);
  - F₃: A₃ c28 / B₃ c32, WL ≤ 16, |u| ≤ 20 (20,208);
  - U₁₈ᵃ, V20a, V20c: already closed in Round 32.
- FL1-open imports (E72 shape, Round 33 bridge4) with end words ≤ 30 and any frozen-run length: the 438 open
  halves are refuted here, the rest in Round 33. Round 33's open-end closure (family length ≤ 4, frozen words
  ≤ 28, partner WL ≤ 20–21, F₃ 16) found nothing outside D.

**Open (bounds that still apply).**
- V20b at WL ≤ 21, |u| ≤ 24: 93,704 FL2 candidates, never processed.
- Family length ≥ 3 for V20b, V22, F₃ beyond Round 32's FL3 runs.
- FL1-open imports with end words > 30.
- FL2-open shapes and hub-family teleports (track `openend`).
- E562 (new candidate of Round 33) is in neither list.
- Larger teleport caps.

These are finite searches. Even an empty result would not show Ŝ(U) finite, so nothing here is a disproof or
a proof of AC for any candidate.

## 7. Reproduction

```
cd /home/user/ac-conjecture-proof
python3 experiments/round34_twisted_meta.py selftest
# runs; inputs extracted from results/round34_twisted_runs.txt
grep '^INPUT ' results/round34_twisted_runs.txt | cut -d' ' -f2- > /tmp/halves.txt
python3 experiments/round34_twisted_meta.py scan  /tmp/halves.txt 13 64 2,3,5,7 > /tmp/run1.txt
awk '/=== Run 1/{f=1} /=== Run 2/{f=0} f && /^METANOSEP/{print $2,$3,$4}' results/round34_twisted_runs.txt > /tmp/surv.txt
python3 experiments/round34_twisted_meta.py scan2 /tmp/surv.txt 61 1024 2,3,5,7,11,13
awk '/=== Run 1/{f=1} /=== Run 2/{f=0} f && /^METANOTFIB/{print $2,$3,$4}' results/round34_twisted_runs.txt > /tmp/asc.txt
python3 experiments/round34_twisted_meta.py asc   /tmp/asc.txt 13 64 2,3,5,7
python3 experiments/round34_twisted_meta.py tof   /tmp/run1.txt      # P= lines -> canonical f= lines
# checks
python3 experiments/round34_twisted_metacheck.py certificates/round34_twisted_meta_sep.txt both
python3 experiments/round34_twisted_metacheck_gapdata.py certificates/round34_twisted_meta_sep.txt /tmp/d.g
gap -q -o 2g /tmp/d.g experiments/round34_twisted_metacheck.g < /dev/null
(cat /tmp/d.g; echo 'MAXA := 64;') > /tmp/d64.g
gap -q -o 2g /tmp/d64.g experiments/round34_twisted_direct.g < /dev/null
python3 experiments/round34_twisted_checkstar.py
python3 experiments/round34_twisted_status.py results/round34_coord_open1.txt results/round33_coord_open_fl2.txt \
        results/round33_collins_status.txt certificates/round34_twisted_meta_sep.txt
```

## 8. Files

- `experiments/round34_twisted_meta.py`: searcher (scan / scan2 / asc / tof / selftest).
- `experiments/round34_twisted_metacheck.py`: independent Python checker.
- `experiments/round34_twisted_metacheck.g`: independent GAP checker.
- `experiments/round34_twisted_metacheck_gapdata.py`: METASEP → GAP data.
- `experiments/round34_twisted_direct.g`: method-independent finite-quotient test.
- `experiments/round34_twisted_checkstar.py`: exact check of Proposition 1 on known conjugacies.
- `experiments/round34_twisted_status.py`: status and tallies.
- `experiments/round34_twisted_mktamper.py`: generator of the tampered certificates (reproduces
  `results/round34_twisted_tamper.txt` exactly).
- `certificates/round34_twisted_meta_sep.txt`: 501 certificates.
- `results/round34_twisted_status.txt`, `results/round34_twisted_runs.txt`, `results/round34_twisted_checks.txt`,
  `results/round34_twisted_calibration.txt`, `results/round34_twisted_controls.txt`,
  `results/round34_twisted_tamper.txt`.

## 9. Leads for Round 35

1. **Move the F_ℓ[A] filter into the C++ enumerators and push the bounds.** It refuted every question here, at
   |A| ≤ 64 for 485/501. Process V20b at WL ≤ 21 (93,704 candidates), FL3 for V20b/V22/F₃, and FL1-open end
   words > 30. Cost per half: one sparse F_ℓ system of size 2|A| × |A| (Lemma 2).
2. **Explain why it always works.** A structural proof that these frozen groups separate u from t^{±1} in
   (F/K′K^ℓ) ⋊ ℤ would close whole families at once, not just bounded lists. Examples: a chirality invariant
   from the twisted Alexander/Reidemeister torsion over F_ℓ[A], or the sign of a Fox-calculus pairing. Compare
   with Round 33's E59/E120/E209 true chains, which pass every filter.
3. **Lean.** The smallest separating quotients have order 4860–6250 (§4.3). Write G/N′N^ℓ for such a line as an
   explicit finite group, i.e. a permutation or affine matrix representation with W = 1 in which u and t^{±1} lie
   in different conjugacy classes. Then check it in Lean without native_decide (heuristic: feasibility not
   tested). Formalising Proposition 1 itself (Fox calculus over F_ℓ[A]) would cover all 501 certificates.
