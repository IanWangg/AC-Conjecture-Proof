# Round 31 — track `hubs`: hub families and the type-set mechanism

2026-12-13. Ordinary (rank-2) AC only. **No disproof is claimed.**

Labels: **Lean** (theorem name), **proved** (paper proof here), **computed** (reproduction command, second check), **conjectured**, **heuristic**, **external**, **open**.

Notation as in research/round-30-bridgelemma.md and research/round-28-finiteness.md: Ŝ(U) = μ({σ ∈ Aut F₂ : σU ~AC U}); a *state* is a balanced pair up to cyclic permutation and inversion of each relator; Fam(r, [c]) is the frozen family of r; G_w = ⟨x, y | w⟩. Throughout, for fixed k,

  **W(a, b) := x^k y^a x^{1−k} y^b**   (four syllables, exponent sum of x equal to 1).

The R29 hub (a, b) = X^aY^bx^{a−1}y is, up to y ↦ Y and inversion, W(1, −b) with k = a. The first relator of G_k, H_k, U₁₈ᵃ, V20a is r_k = x^kYX^{k−1}Y = W(−1, −1).

## 0. Summary

| # | Result | Label |
|---|---|---|
| 1 | **Theorem 1 (uniform hub bridge).** For all integers k, j, the automorphism τ: x ↦ xY, y ↦ YxY (independent of k and j) lies in the AC-stabiliser of G_k^{(j)} := (x^kYX^{k−1}Y, (xY)^jY^{j+1}), and μ(τ) = [[1,1],[−1,−2]] (det −1, trace −1, hyperbolic). Hence **Ŝ(G_k^{(j)}) is infinite for all k, j**; in particular for every G_k = G_k^{(3)} and every H_k = G_k^{(4)}. This includes H₆ (clean to the engine limit K_closed 20 in R30) and all G_k, k ≥ 8, which no closed search had reached. | **Lean** `ACResearch.Round31.HubsGk.tau_mem_stab`, `matOf_tau`, `stab_matrices_infinite` (axioms: propext, Classical.choice, Quot.sound) |
| 2 | Explicit certificates for G₃–G₇ and H₃–H₆ (generated from the uniform construction; 222–1158 moves) pass the coordinator AC verifier; the elementary expansions of G₃, G₇, H₃, H₆ (4,551–37,267 moves) pass the chirality replay, all with matrix [[1,1],[−1,−2]]. Also checked (scratch): G₈, G₁₂, (k, j) = (3,5), (5,6). The internal identity checks pass for all 0 ≤ k ≤ 9, 1 ≤ j ≤ 6. | **computed** (two verifiers) |
| 3 | **Anatomy.** The bridge has family length 2. Torus end 1: (R, T₁), R = W(1,−j) (hub (k, j)), T₁ = (xy^{−j})^{j−1}xy (type T(j, j+1)). Middle (non-torus) state (R, W(1−j, 1)) ≅_ι (W(−j,1), W(1,1−j)) = (Q, P), P the hub (k, j−1). Torus end 2: (T₂, P), T₂ = (xy^{1−j})^j xy (type T(j+1, j)). The two torus ends are Aut-images of the base state of the T(j, j+1)-family by *central twists* (θ₀, σ₂ below); the two frozen moves are *hub collapses*: in G_{W(β,c)}, x^k y^β x^{−k} = y^{−c}x^{−1}, so W(nβ, b) = (y^{−c}x^{−1})^n x y^b. | **proved** (and Lean, steps A–C5) |
| 4 | **Prop A (hub collapse partners).** In G_{W(β,c)}, W(nβ, b) = u^{n−1}y^{b−c} with u = y^{−c}x^{−1}; such a partner forms a unimodular pair with W(β,c) only if it is a torus relator of type T(p, \|β\|p ± 1), p = \|n−1\|. Genuine hubs (\|β\| = 1) collapse only onto *consecutive* types T(p, p±1). | **proved**; Lean `collapse` (β = 1) |
| 5 | **Lemma Z (where hubs come from).** If y^q is central in G_t (t = (xy^m)^p y^q), the T(p,q)-family of (r_k, t) contains, up to Aut, the hub states W(−ε, −ε + sq), s ∈ ℤ, ε = ±1: the hubs (k, b) with b ≡ −1 (mod q) (hub (k,b) = X^kY^bx^{k−1}y ≅ W(−1, b) ≅ W(1, −b)). This explains every hub R30 recorded: (k,3),(k,2) on G_k; (k,4),(k,3) on H_k; (3,3) on E63 and (4,3) on E122 (q = 4); and the (3,8)/(4,8) hubs of U₁₈ᵃ/V20a (q = 9; 8 is the smallest positive b ≡ −1 mod 9). | **proved** (Lean for the instance in Theorem 1: `twist_hom`, `stepA`) |
| 6 | **Prop B (two-hub collapse bridges).** For an ι-parallel two-hub collapse bridge (the shape of Theorem 1) with hubs W(β₁,·), W(e,·), the torus ends have types T(p₁, \|e\|p₂) and T(p₂, \|β₁\|p₁) with \|e\|p₂ − \|β₁\|p₁ = ±1. Corollaries: with genuine hubs both ends are consecutive; **if both ends are of type T(2,·), one end is T(2,3)** (any β₁, e). So no ι-parallel two-hub collapse bridge joins two T(2,m) families with m ≥ 5. In the "same-side" variant both ends are the same relator, of type T(2, 2\|β\|±1) (T(2,3) for genuine hubs; for U₁₈ᵃ/V20a excluded by row 7). | **proved** |
| 7 | **Key test.** No base torus family of U₁₈ᵃ (T(2,5), T(2,9)) or V20a (T(2,7), T(2,9)) contains a state adjacent by one hub collapse to a "double-W" state (W(β,c), W(nβ,b)) — for any k′, β, c, n, b (finite by a length argument). Positive controls G_k^{(j)} (8 cases): contained. These are the only torus families met in R30's censuses of U₁₈ᵃ (canonical length ≤ 36) and V20a (≤ 42), so no chain of collapse bridges can start in that region. The consecutive survivors E63, E122, E141, E252, E253 also contain none. In the 75-class R30 census, 15 classes have a collapse state in a base family, and all 15 have infinite Ŝ. | **computed** (`experiments/round31_hubs_keys.py`; positive controls; key agrees with R26's) |
| 7′ | **The hub families of U₁₈ᵃ/V20a are dead ends for collapse.** For every hub state (T_s, h_s), h_s = W(−ε, −ε−9s), s ∈ ℤ, that Lemma Z puts into their T(2,9) families, Fam(h_s, [T_s]) contains no collapse state of h_s. So the Theorem-1 mechanism is excluded for U₁₈ᵃ and V20a in both directions. | **proved** (explicit ρ into SL₂(F₅), SL₂(F₇) plus a periodicity argument in s; independent GAP check) |
| 8 | **Sharpened type-set observation.** In the 75 trivial-group classes of the R30 scans, all 25 classes with infinite Ŝ known (23 from R30, plus E273, E438 from row 9) have a *consecutive* torus family T(p, p+1). None of the 24 classes without one has a known escape, including the 15 with a T(p,q) family, p, q ≥ 3, that R30's weaker form allowed. | **computed** (as a statement about all AC classes: **heuristic**) |
| 9 | **Two R30 survivors resolved.** E273 = (x³YX²Y, (xY)⁵Y⁶) is G_3^{(5)} letter for letter; E438 = (xyXyXyxYxY, x⁷y⁶) = α(G_3^{(6)}) up to rotation and inversion, α: x ↦ Yx, y ↦ x. Both have infinite Ŝ. | **Lean** `e273_stab_matrices_infinite`, `e438_mem_stab`, `e438_stab_matrices_infinite`; certificates pass both verifiers |
| 10 | **Q4: all four open E120 family-length-1 candidates are refuted** by homomorphisms G_w → SL₂(F₇) (onto) with tr ρ(r) = 2 ≠ 5 = tr ρ(t). Small permutation quotients cannot see this: ρ(r) and ρ(t) differ by the central sign −I, and every transitive action of SL₂(F₇) of degree ≤ 12 kills −I (R30's S_n, n ≤ 7, and GAP low-index subgroups up to index 12 found nothing). All 14 E120 candidates are now refuted. | **proved** per candidate (explicit ρ; independent GAP check) |

**Bottom line for U₁₈ᵃ and V20a.** The bridge mechanism behind every G_k/H_k escape (twist → hub collapse → ι → hub collapse → twist) is now understood exactly and is excluded for U₁₈ᵃ and V20a. Their torus families contain no collapse state (rows 4, 7). The hub families their T(2,9) families reach (the (k,8) hubs, forced by Lemma Z) contain none either (row 7′). And no two-hub collapse bridge can join T(2,m) families with m ≥ 5 (row 6). What remains open is the bridge layer for *other* mechanisms: the ten census escapes without collapse states show that such mechanisms exist. This is evidence, not a proof, for finiteness of Ŝ(U₁₈ᵃ), Ŝ(V20a).

Not attempted: the computational part of Q3 (a census of T(2,m)+T(2,m′) classes longer than 24 with an enlarged r25orb key).

## 1. Theorem 1: a uniform bridge for G_k and H_k

### 1.1 Statement

Let r_k = W(−1,−1) = x^k y^{−1} x^{1−k} y^{−1} and s_j = (xy^{−1})^j y^{−(j+1)} (a T(j, j+1) relator: x ↦ xy maps it to x^jy^{−(j+1)}). Put

- p = xy^{−j}, q = xy^{1−j}, T₁ = p^{j−1}xy = p^j y^{j+1}, T₂ = q^j xy = q^{j+1}y^j (torus relators of types T(j, j+1), T(j+1, j));
- R = W(1, −j), P = W(1, 1−j), Q = W(−j, 1), M = W(1−j, 1);
- θ₀: x ↦ xy^{−(j+1)}, y ↦ y^{−1} (an involution); ι: x ↦ x^{−1}, y ↦ y^{−1}; σ₂: x ↦ y^j x^{−1}, y ↦ y^{j−1}x^{−1}.

**Theorem 1.** For all k, j ∈ ℤ: ι θ₀ (r_k, s_j) ~AC σ₂ (r_k, s_j). Consequently τ := conj(y^{−j}) ∘ (ιθ₀)^{−1} σ₂, which is x ↦ xy^{−1}, y ↦ y^{−1}xy^{−1}, lies in the AC-stabiliser of (r_k, s_j), and μ(τ) = [[1,1],[−1,−2]]. Ŝ(r_k, s_j) is infinite.

### 1.2 Proof

Seven steps; each is an exact identity in F₂ or in a one-relator quotient, uniform in k and j.

- **A (central twist at T₁).** θ₀(s_j) = (xy^{−j})^j y^{j+1} = T₁ in F₂. In G_{T₁}, T₁ = p^j y^{j+1}, so Z = y^{j+1} = p^{−j} commutes with p and y, hence is central. Since θ₀(x) = xZ^{−1} and θ₀(y) = y^{−1}, the endomorphism κ: x ↦ x, y ↦ y^{−1} satisfies κ(u) = θ₀(u)·Z^{e_x(u)} in G_{T₁} for every u (induction on u, Z central). With e_x(r_k) = 1 and κ(r_k) = x^k y x^{1−k} y = R·Z in F₂ we get θ₀(r_k) = R in G_{T₁}. So (θ₀r_k, T₁) ~AC (R, T₁) by a frozen move.
- **B (hub collapse in G_R).** R = 1 gives x^k y x^{−k} = y^j x^{−1}, hence x^k y^a x^{−k} = (y^jx^{−1})^a and W(a, b) = (y^jx^{−1})^a x y^b in G_R. For a = 1−j, b = 1: M = (xy^{−j})^{j−1}xy = T₁. So (R, T₁) ~AC (R, M).
- **C1 (ι).** ι(W(a,b)) = x^{−k} W(b,a)^{−1} x^k in F₂. So ι(R, M) = (x^{−k}Q^{−1}x^k, x^{−k}P^{−1}x^k) ~AC (Q, P).
- **C2 (hub collapse in G_P).** P = 1 gives x^k y x^{−k} = y^{j−1}x^{−1}; so Q = W(−j, 1) = (xy^{1−j})^j xy = T₂ in G_P. So (Q, P) ~AC (T₂, P).
- **C3.** σ₂(s_j) = y^j (xy^{1−j})^{j+1} = y^j T₂ y^{−j} in F₂; conjugate.
- **C4 (central twist at T₂).** In G_{T₂}, Z′ = y^j = q^{−(j+1)} is central. σ₂(x) = Z′x^{−1}, σ₂(y) = y^{j−1}x^{−1}, so with λ: x ↦ x^{−1}, y ↦ y^{j−1}x^{−1} we get σ₂(r_k) = λ(r_k)·Z′ = x^{1−k}y^{1−j}x^k y = g P g^{−1} (g = x^{1−k}y^{1−j}) in G_{T₂}. So (σ₂s_j, P) ~AC (σ₂s_j, σ₂r_k).
- **C5.** Swap the relators: (σ₂s_j, σ₂r_k) ~AC σ₂(r_k, s_j).

Applying ι to A–B and concatenating with C1–C5 gives ιθ₀(r_k, s_j) ~AC σ₂(r_k, s_j). Then (ιθ₀)^{−1}σ₂ ∈ stab, and inner automorphisms are in stab. μ(θ₀) = [[1,0],[−(j+1),−1]], μ(ι) = −I, μ(σ₂) = [[−1,−1],[j, j−1]], so μ(τ) = −μ(θ₀)μ(σ₂) = [[1,1],[−1,−2]] for every j. Its square [[0,−1],[1,3]] has trace 3, so the powers τ^{2n} have pairwise distinct matrices (their (2,1) entries are F_{2n}, strictly increasing). ∎

Compared with the engine bridges: the matrix agrees with R30's G₇ certificate ([[1,1],[−1,−2]], automorphism x ↦ Yx, y ↦ YxY, a conjugate of τ) and, up to ±I and the reference group, with E59, E209 ([[−1,−1],[1,2]]), E363, E117, E301 ([[−2,−1],[1,1]]). The hubs on the bridge, (k, j) and (k, j−1), are exactly the hubs R30 saw: (k,3), (k,2) along G_k and (k,4), (k,3) along H_k.

### 1.3 Lean

File `lean/ACResearch/Round31/HubsGk.lean` (imports only `Round24/Chirality.lean`; no sorry, no native_decide; compile log `results/round31_hubs_lean_compile.log`, exit 0, no warnings; about 6 s).

- `tau_mem_stab (k j : ℤ) : tau ∈ stab (rG k, sG j)`
- `matOf_tau : matOf tau = (1, 1, -1, -2)`
- `stab_matrices_infinite (k j : ℤ) : Set.Infinite {M | ∃ σ ∈ stab (rG k, sG j), matOf σ = M}`
- Census corollaries (§3.4): `e273_stab_matrices_infinite`, `e438_mem_stab`, `e438_stab_matrices_infinite`.
- `#print axioms` for all six: `[propext, Classical.choice, Quot.sound]`.
- Definitions: `rG k = gx ^ k * gy⁻¹ * gx ^ (1 - k) * gy⁻¹`, `sG j = (gx * gy⁻¹) ^ j * gy ^ (-(j + 1))`; `rG_three`, `sG_three`, `sG_four` check by `decide` that `rG 3`, `sG 3`, `sG 4` are the words xxxYXXY, xYxYxYYYYY, xYxYxYxYYYYYY.
- Proof structure: `stepA` (central twist, via the general `twist_hom` and `Z1_central`), `collapse` (the hub collapse, general a, b, c), `stepB`, `stepC2`, `stepC4` (`Z2_central`), `part1`, `part2`, `chain`, `alpha_sigma2_mem_stab`, `tau_eq`. Infinitude: `matOf_tau_sq_pow` (the powers of τ² are (u_{n+1} − 3u_n, −u_n, u_n, u_{n+1}), u_{n+2} = 3u_{n+1} − u_n) and `useq_strictMono`.

### 1.4 Certificates

`experiments/round31_hubs_gkcert.py --k K --j J --out PREFIX` builds the same seven steps as explicit AC moves (frozen moves as products of conjugates; the central-element steps by explicit commutator witnesses, O(k²) conjugates), maps part 1 by θ₀^{−1} = θ₀ and part 2 by (ιθ₀)^{−1}, and appends conjugation by y^{−j}, so that the target is τ(start) letter for letter.

| file | class | moves (elementary) | AC verifier | chirality replay |
|---|---|---|---|---|
| `certificates/round31_hubs_g3_escape.json` (+`_elem`) | G₃ = E59 | 222 (4,551) | ok | OK, [[1,1],[−1,−2]] |
| `…_g4_escape.json` | G₄ ~ E120 | 384 | ok | — |
| `…_g5_escape.json` | G₅ = E209 | 594 | ok | — |
| `…_g6_escape.json` | G₆ ~ E363 | 852 | ok | — |
| `…_g7_escape.json` (+`_elem`) | G₇ | 1,158 (37,267) | ok | OK |
| `…_h3_escape.json` (+`_elem`) | H₃ = E117 | 228 (5,844) | ok | OK |
| `…_h4_escape.json` | H₄ = E301 | 390 | ok | — |
| `…_h5_escape.json` | H₅ ~ E460 | 600 | ok | — |
| `…_h6_escape.json` (+`_elem`) | H₆ | 858 (30,930) | ok | OK |

Log: `results/round31_hubs_cert_verify.txt`. Reproduce:
```
for kj in "3 3 g3" "7 3 g7" "3 4 h3" "6 4 h6"; do set -- $kj
  python3 -B experiments/round31_hubs_gkcert.py --k $1 --j $2 --out /tmp/x_$3; done
python3 experiments/round24_coordinator_acverify.py certificates/round31_hubs_h6_escape.json
python3 experiments/round24_coordinator_chirality_replay.py certificates/round31_hubs_*_elem.json
python3 -B experiments/round31_hubs_gkcert.py --selftest 9 6
export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round31/HubsGk.lean
```

### 1.5 What this calibrates

- The closed-search height K of these bridges grows with k (R30: K = 4, 7, 11, 14, 18), but the bridge itself is one uniform two-family construction: K measures the barrier climbs needed to reach the hub states inside a capped search, not the complexity of the mechanism. In the frozen-family metric (B′) the bridge's non-torus part is a single state (R, W(1−j,1)) ≅ (Q, P) of length about 4k + 2j.
- Every ingredient is exact and uniform: two *central twists* (an automorphism carrying the base torus relator to T₁ or T₂, in whose group a power of y is central, so that r_k becomes a hub modulo the centre) and two *hub collapses* (in a one-relator group G_{W(1,c)} conjugation by x^k sends y to y^{−c}x^{−1}, so every W(a, b) collapses to a short word).

## 2. Hub partners (decisive question 2)

Throughout, a *generalised hub* is a four-syllable relator W(β, c) = x^k y^β x^{1−k} y^c (k ∉ {0, 1}); a *hub* is one with |β| = 1. Every four-syllable relator with an exponent sum ±1 in some generator is, up to inversion, cyclic permutation and the swap x ↔ y, a generalised hub (if the x-exponents sum to −1, invert). Note that r_k = W(−1, −1) is itself a hub (R29's hub (k, −1)).

### 2.1 Hub collapse (Prop A)

**Lemma (collapse).** In G_{W(β,c)}, x^k y^β x^{−k} = u := y^{−c}x^{−1}. Hence x^k y^{nβ} x^{−k} = u^n and, since x = u^{−1}y^{−c},

  W(nβ, b) = u^n x y^b = u^{n−1} y^{b−c}   (in G_{W(β,c)}).

(u, y) is a basis of F₂. [**Lean** `collapse (k a b c)` for β = 1: `W k a b = (gy^(−c) * gx⁻¹)^a * gx * gy^b` in F₂ ⧸ ⟨⟨W k 1 c⟩⟩; general β: same proof, **proved**.]

**Prop A.** Put N = n − 1, M = b − c. Then (W(β,c), W(nβ,b)) ~AC (W(β,c), t) with t = u^N y^M, a torus relator of type T(|N|, |M|). The abelianised determinant of (W(β,c), t) is ±(M + βN) (W(β,c) ↦ (1, β + c), u ↦ (−1, −c)). So if the pair lies in a trivial-group class, M = ±1 − βN and t has type **T(p, |β|p ± 1), p = |N|**. For a hub, t has consecutive type T(p, p ± 1). For t of type T(2, P), P ≥ 5, one needs |β| = (P ± 1)/2 ≥ 2. ∎ [**proved**]

Examples. (i) The base state of G_k^{(j)} is a collapse state: with r_k = W(−1,−1), u = yx^{−1} and s_j = u^{−j}y^{−(j+1)}, so G_k^{(j)} ~AC (r_k, W(j−1, −j−2)), a state with two four-syllable relators. (ii) In Theorem 1, (R, T₁) and (T₂, P) are collapse states (steps B, C2). (iii) The partner xy³xY⁶ of U₁₈ᵃ/V20a has type T(2,9); by Prop A it is not a collapse partner of the hub r_k.

### 2.2 Central twists put hubs into torus families (Lemma Z)

**Lemma Z.** Let t = (xy^m)^p y^q with gcd(p, q) = 1. In G_t, Z = y^q = (xy^m)^{−p} is central. For s ∈ ℤ and ε = ±1 let φ: x ↦ x y^{sq}, y ↦ y^ε. Then φ(t) has the same shape (y^q central in G_{φ(t)}), and for every word w, φ(w) = ψ(w)·Z^{s·e_x(w)} in G_{φ(t)}, where ψ: x ↦ x, y ↦ y^ε. For r_k (e_x = 1): φ(r_k) = W(−ε, −ε + sq) in G_{φ(t)}. Hence the torus family of (r_k, t) contains, after the automorphism φ, the hub state (φ(t), W(−ε, −ε + sq)). Since hub (k, b) ≅ W(−1, b) ≅ W(1, −b) (R29 notation; y ↦ Y), these are the hubs (k, b) with **b ≡ −1 (mod q)** (ε = 1: b = sq − 1; ε = −1: b = −1 − sq); b = −1 is r_k itself. [**proved**; the general identity is `twist_hom` in HubsGk.lean, the instance used in Theorem 1 (t = s_j = (xy^{−1})^j y^{−(j+1)}, q = −(j+1), s = 1, ε = −1, i.e. φ = θ₀, hub W(1, −j) = R) is `stepA`.]

This accounts for all hubs R30 recorded next to torus families (research/round-30-conjb.md §11, item 2):

| class | torus partner, central power | hubs predicted (smallest \|b\|) | R30 observed |
|---|---|---|---|
| G_k = (r_k, (xY)³Y⁴) | y⁴ (T(3,4)); T₂-end y³ | (k,3); (k,2) | (k,3), (k,2) |
| H_k = (r_k, (xY)⁴Y⁵) | y⁵; T₂-end y⁴ | (k,4); (k,3) | (k,4), (k,3) |
| E63 = (r₃, (xY³)³y⁴), E122 = (r₄, same) | y⁴ | (3,3), (4,3) | (3,3), (4,3) |
| U₁₈ᵃ, V20a = (r_k, (xy³)²y⁻⁹) | y⁹ (T(2,9)) | (k,8), then (k,17), (k,−10), … | only (3,8)/(4,8) (X⁸Y³xy² up to signed permutation ≅ W(−1,8)) |

So the "b = 8 hubs" of U₁₈ᵃ/V20a are not an accident of the search: 8 ≡ −1 (mod 9) is forced by the T(2,9) partner, exactly as 3 ≡ −1 (mod 4) is forced by the T(3,4) partner of G_k and E63.

### 2.3 Can a hub family touch a T(2,P) family of U₁₈ᵃ or V20a?

1. **Yes, via central twists (proved).** By Lemma Z the T(2,9) families of U₁₈ᵃ and V20a contain the hub states (φ(t), W(−ε, −ε − 9s)) (q = −9 for t = (xy³)²y^{−9}); here φ: x ↦ xy^{−9s}, y ↦ y^ε, T_s := φ(t) = (xy^{3ε−9s})²y^{−9ε}, and the frames are those of φ: μ(φ) = [[1, 0], [−9s, ε]] (columns = exponent vectors of φ(x), φ(y)), composed with the family's own frames (Theorem T). Twisting the other family instead (frozen r_k, central power Z = x^{2k−1} in G_{r_k}, φ: y ↦ yZ^s) turns the partner into x^{1−3s(2k−1)}y³xy^{−6} (cyclically), whose exponent sums (2 − 3s(2k−1), −3) are never ±1: no generalised hubs arise there.
2. **No hub collapse is possible there (proved for hubs, computed for generalised hubs).** At those hub states the torus relator φ(t) has type T(2,9), which by Prop A is not a collapse partner of a hub. More strongly, the key test (§3.3) shows that none of the four base families of U₁₈ᵃ and V20a contains *any* collapse state (W(β,c), t) — for any generalised hub, any k′, β, c, n, b. So the mechanism of Theorem 1 (twist → collapse → ι → collapse → twist) cannot start at U₁₈ᵃ or V20a. In R30's terms: the (3,8)/(4,8) hub families are reached, but from there no collapse leads back to a torus family.
3. **The hub families reached this way contain no collapse state either (proved, §2.4).** For every s ∈ ℤ and ε = ±1, and k = 3, 4, no collapse partner of h_s = W(−ε, −ε−9s) (in either of its two W-structures) is conjugate to T_s^{±1} in G_{h_s}. So the hub route of Theorem 1 is closed at U₁₈ᵃ and V20a in both directions: no collapse from the torus families (item 2), and no collapse out of the hub families that the torus families reach by twists.
4. **What is not decided.** Hub families reached in other ways (Aut-images of h_s that are other four-syllable words, or hubs not produced by Lemma Z), and bridges through non-hub families. [**open**]

Remark (structure of G_h; **external** criterion, check **proved** here). For h = W(1, −b), b ≥ 2, let φ: G_h → ℤ, x ↦ d = b − 1, y ↦ 1 (the abelianisation). Along the cyclic word h the φ-values are 0, d, …, kd, kd+1, (k−1)d+1, …, d+1, d, …, 1, so the maximum kd+1 and the minimum 0 are each attained once; by Brown's criterion (K. S. Brown, Invent. Math. 90 (1987)) ker φ is finitely generated and free, so G_h is free-by-cyclic and its conjugacy problem is solvable. A decision procedure for "is the torus word u^N y^M conjugate to φ(t)^{±1} in G_h" is therefore available in principle; it was not implemented.

### 2.4 The Lemma-Z hub families of U₁₈ᵃ and V20a (proved)

Fix k ∈ {3, 4}, ε = ±1, s ∈ ℤ, and let T_s = (xy^{3ε−9s})²y^{−9ε} and h_s = W(−ε, −ε−9s) = x^k y^{b₁} x^{1−k} y^{c₁} (b₁ = −ε, c₁ = −ε−9s), so that (T_s, h_s) is the state of Lemma Z. A *collapse state of h_s* is (h_s, u^N y^M) with u^N y^M a collapse partner for one of the two W-structures of h_s (the cyclic rotations with x-exponent sum 1): S1 (k, β = b₁, u = y^{−c₁}x^{−1}, M + b₁N = ±1) or S2 (1−k, β = c₁, u = y^{−b₁}x^{−1}, M + c₁N = ±1).

**Proposition 2.4.** For all k ∈ {3, 4}, ε = ±1 and s ∈ ℤ, Fam(h_s, [T_s]) contains no collapse state of h_s: no u^N y^M as above is conjugate to T_s^{±1} in G_{h_s}.

*Proof.* For each (k, ε, s ∈ {1, 2}) and each structure there is an explicit ρ: G_{h_s} → SL₂(F_p) (p = 5 for k = 3, p = 7 for k = 4; ρ(x) = [[0,−1],[1,2]]) such that tr ρ(T_s) differs from tr ρ(u^N y^{d−βN}) for d = ±1 and all N in a full period lcm(ord ρ(u), ord ρ(y)); conjugate elements have equal traces and tr g^{−1} = tr g. In every case ord ρ(y) ∈ {3, 6}. All the quantities involved (ρ(h_s), ρ(T_s), ρ(u), and y^{−βN} in S2, where β = c₁ = −ε − 9s) depend on s only through 9s mod ord ρ(y), and 9s mod 6 is 0 for even s and 3 for odd s. So the representation found for s = 2 (resp. s = 1) works for every even (resp. odd) s. ∎ [**proved**; the representations are in `results/round31_hubs_hubfam.txt` (search over all s with 1 ≤ |s| ≤ 6, all excluded) and were re-checked independently in GAP for s = 1, 2 (`results/round31_hubs_hubfam_gapcheck.txt`, 16/16 true, orders 3 or 6)]

Positive control: the same test never excludes the true collapse partner T₁ of the hub R of Theorem 1 (even after conjugating it), over 196 representations for (k, j) = (3,3), (4,3), (3,4).

Scope: this covers collapse states whose hub is h_s itself. Other four-syllable words in the Aut-orbit of h_s are not covered (the torus-family key test of §3.3 is Aut-invariant; this test is not).

Reproduce:
```
python3 -B experiments/round31_hubs_hubfam.py 31 6      # all (k, eps, s), 1 <= |s| <= 6, seconds
gap -q -o 1g experiments/round31_hubs_hubfam_check.g < /dev/null
```

## 3. The type set (decisive question 3)

### 3.1 Two-hub collapse bridges

Theorem 1's bridge has the shape: torus state → (collapse in hub h₁) → middle state of two generalised hubs → ι → (collapse in hub h₂) → torus state. In general: the middle state is (W(β₁, c₁), W(n₁β₁, e)); its ι-image is, up to conjugation and inversion, (W(c₁, β₁), W(e, n₁β₁)), and the second collapse is in the generalised hub h₂ = W(e, n₁β₁), which requires c₁ = n₂e. (Theorem 1: β₁ = e = 1, c₁ = −j, n₁ = 1 − j, n₂ = −j.)

**Prop B.** With p₁ = |n₁ − 1|, p₂ = |n₂ − 1| (≥ 2 for genuine torus ends), the two torus ends are

  t₁ = u₁^{n₁−1} y^{e(1−n₂)}  of type T(p₁, |e|p₂),   t₂ = u₂^{n₂−1} y^{β₁(1−n₁)}  of type T(p₂, |β₁|p₁),

where u₁ = y^{−c₁}x^{−1}, u₂ = y^{−n₁β₁}x^{−1}. The pair is unimodular iff e(1 − n₂) + β₁(n₁ − 1) = ±1 (the same condition at both ends), which forces **|e|p₂ − |β₁|p₁ = ±1** (both terms are ≥ 2 in absolute value). [**proved**: Prop A at each end.]

**Corollary B1.** If both h₁ and h₂ are hubs (|β₁| = |e| = 1), the ends are T(p₁, p₂) and T(p₂, p₁) with |p₁ − p₂| = 1: both consecutive (Theorem 1: T(j, j+1), T(j+1, j)).

**Corollary B2.** If both ends have type T(2, ·), one end is T(2,3). Proof: write q₁ = |e|p₂, q₂ = |β₁|p₁, |q₁ − q₂| = 1. If p₁ = p₂ = 2, q₁ and q₂ are both even: impossible. If q₁ = q₂ = 2: impossible. If p₁ = 2 and q₂ = 2, then |β₁| = 1 and q₁ ∈ {1, 3}, so end 1 is T(2,3) (q₁ = 1 would make t₁ primitive). If q₁ = 2 and p₂ = 2, symmetrically end 2 is T(2,3). ∎ [**proved**]

**Same-side variant.** If instead the middle state is (h₁, h₂) with each relator a collapse partner of the other (no ι), then β₂ = n₁β₁, β₁ = n₂β₂, so n₁ = n₂ = −1 (n = 1 gives t = y^M); both ends are the *same* cyclic word T = x y^{c₁} x y^{c₂} of type T(2, 2|β₁| ± 1) — a bridge between two families of one T(2,·) relator, T(2,3) if β₁ = ±1. For U₁₈ᵃ's T = xy³xY⁶ it would need |β₁| ∈ {4, 5}; the key test excludes it. [**proved** / **computed**]

**Consequence for U₁₈ᵃ and V20a.** Starting from a T(2,P) family (P = 5, 7, 9), Prop B allows only ends T(P, P ± 1) (if |e| = 1) or, for P = 9, T(3, 8), T(3, 10) (if |e| = 3); no two-hub collapse bridge returns to a T(2, ·) family. Together with the key test (no collapse state in the base families at all), the whole Theorem-1 mechanism, and its generalised-hub variants of family length 2, are excluded for U₁₈ᵃ and V20a. This is a *partial bridge lemma for one mechanism*, not for all bridges whose non-torus relators are four-syllable words: chains of length ≥ 3 through non-collapse states, and bridges using other non-torus families, are not covered. [**proved** + **computed**; general statement **open**]

Remark (generalised hubs give non-consecutive ends). With |β₁| = 2, |e| = 3, Prop B allows ends T(4, 9) and T(3, 8), or T(5, 9) and T(3, 10). So "consecutive" is a property of genuine hubs, not of collapse bridges as such; no instance of such a bridge is known.

### 3.2 Data: escapes and consecutive torus families (computed)

Source: the 75 trivial-group classes of the R30 closed-search scans (`results/round30_conjb_scan_*.jsonl.gz`; extracted, with untruncated source words, to `results/round31_hubs_r30_classes.tsv`), with R30's torus-type sets.

| | classes | with a known escape (R30, or Theorem 1 here) |
|---|---|---|
| some torus family T(p, p+1) | 51 | 25 (23 from R30, plus E273 and E438, §3.4) |
| no consecutive torus family | 24 | 0 |
| — of these, a T(p,q) family with p, q ≥ 3 | 15 (E13, E109, E129, E203, E204, E219, E220, E238, E289, E352, E373, E378, E379, E416, E491) | 0 |

So R30's observation ("every escape has a T(2,3) family or a T(p,q) family with p, q ≥ 3") sharpens to: **every escaping class in this census has a consecutive torus family T(p, p+1)**. The 15 classes in the last row, which R30's form allowed, have no known escape. Prop A gives a reason for the sharpening at the level of the hub mechanism: genuine hubs collapse only onto consecutive types. [**computed** for the census; as a statement about all classes it is a **heuristic**]

Reproduce: `python3 -B experiments/round31_hubs_keys.py --types results/round31_hubs_r30_classes.tsv` (prints the table; E273 and E438 counted as escaping).

### 3.3 Key test: which torus families contain a collapse state? (computed)

`experiments/round31_hubs_keys.py`.

- *Key.* For a torus family Fam(f, [g]) with f of type T(p,q), choose a basis (A, B) with f ~ A^pB^q (the script finds it by length-reducing Nielsen moves, tracking g) and take the conjugacy class of the image of g in ℤ/p ∗ ℤ/q, up to inversion and automorphisms of the two factors. Two states of one family (or of Aut-images of one family) have the same key: an automorphism carrying one torus relator to the other induces an automorphism of G_f / Z(G_f) = ℤ/p ∗ ℤ/q, and for p ≠ q every automorphism of ℤ/p ∗ ℤ/q is an inner automorphism composed with factor automorphisms. This key is coarser than the R26/R28 key (it forgets χ and the frame), so "different key ⇒ not in the family" is safe. (Check: for U₁₈ᵃ's T(2,5) family the script's key equals R26's key 2,2,4,3,3,3,3,3,4 up to the unit −1.)
- *Collapse states.* (W(β,c), u^N y^M) with {|N|, |M|} = {p, q}, β = (±1 − M)/N (unimodularity, Prop A), c mod |M|, and k′ ∈ [−30, 30]. In ℤ/p ∗ ℤ/q, x̄ = ū^{−1}ȳ^{−c} and the image of W(β, c) is a cyclic word with exactly 2|k′ − ½| syllables of the ū-factor when c ≢ 0 (and ≤ 1 when c ≡ 0). So k′ ∈ [−30, 30] covers every key of length < 58; the script asserts this for each target. Thus the enumeration is **complete** for every family with key length < 58.
- *Targets.* (a) Positive controls G_k^{(j)} for (k,j) = (3,3), (4,3), (5,3), (6,3), (7,3), (3,4), (6,4), (8,5): each T(j, j+1) family contains collapse states (16 parameter tuples each, including the state (T₁, R) of Theorem 1). (b) U₁₈ᵃ: T(2,9) family (key length 10), T(2,5) family (18); V20a: T(2,9) (14), T(2,7) (18): **no collapse state**. (c) The R30 survivors with a consecutive family E63, E122, E141, E252, E253 (both base families each): **no collapse state**.
- *Coverage for U₁₈ᵃ and V20a.* R30's censuses `results/round30_conjb_u18a_c36_census.txt.gz` (2,322,528 orbits, canonical length ≤ 36) and `results/round30_conjb_v20a_c42_census.txt.gz` (2,401,270 orbits, ≤ 42) meet exactly two torus families each, the base families tested here. So within those caps **no torus family of U₁₈ᵃ or V20a contains a collapse state**.
- *Census of all 75 classes* (`--census-tsv results/round31_hubs_r30_classes.tsv`, output `results/round31_hubs_collapse_census.txt`, ≈ 6 min): a base family contains a collapse state for 15 classes — E59, E117, E120, E209, E222, E301, E363, E436, E460, F3_0_9_8, F3_0_10_9, F3_0_11_10, F3_0_12_11 (all escaping in R30) and E273, E438 (survivors in R30; both are G_3^{(j)}, §3.4). Every one of the 15 has infinite Ŝ. No base family of the other 60 classes contains one (the T(2,3) families of E244 and E405 have keys of length 58 and 70, beyond the census bound; rerun separately with k′ up to 33 and 39: none either, so all 150 base families are decided). Ten of those 60 escape (E23, E72, E115, E228, E279, E334 and the four F_{k}_… T(2,3)+T(2,·) classes): collapse states are sufficient in this census, not necessary. The named candidates of earlier rounds are among the 60 without collapse states: C4 = E13, R107 = E35, R137 = E41, U₁₇ = E67 (identified by the example words of `results/round27_newcand_enum24.jsonl`), U₁₈ᵃ = E95, V20a = E168, and E173, E185, E309 (R30's type-and-length matches of V20b, V20c, V22).

Reproduce:
```
python3 -B experiments/round31_hubs_keys.py                       # targets (a)-(c), ~1 min
python3 -B experiments/round31_hubs_keys.py --census-tsv results/round31_hubs_r30_classes.tsv   # ~6 min
python3 -B experiments/round31_hubs_keys.py --one E244 xxxYXyXY,xyyyyyxYYYYYY          # long keys, adaptive bound
python3 -B experiments/round31_hubs_keys.py --one E405 xxxYXyXY,xyyyyyyxYYYYYYY
```
Second check: the controls (a) are independent evidence that the enumeration finds collapse states when they exist (the state (T₁, R) is known from Theorem 1, Lean); the U₁₈ᵃ T(2,5) key agrees with R26's independently computed key.

### 3.4 Two R30 survivors resolved by Theorem 1

The census flags two R30 survivors whose base families contain collapse states:

- **E273 = (xxxYXXY, xYxYxYxYxYYYYYYY) = G_3^{(5)}** letter for letter (s₅ = (xY)⁵Y⁶; type T(2,5)+T(5,6)). **Lean** `e273_stab_matrices_infinite` (via `sG_five`, `decide`). Certificate `certificates/round31_hubs_e273_escape.json` (238 moves; elementary 7,175 moves), automorphism x ↦ xY, y ↦ YxY, matrix [[1,1],[−1,−2]].
- **E438 = (xyXyXyxYxY, x⁷y⁶) ≅ G_3^{(6)}**: with α: x ↦ Yx, y ↦ x, α(r₃) = YxYxYXyXyX ~ (xyXyXyxYxY)^{−1} and α(s₆) = Y⁶X⁷ = (x⁷y⁶)^{−1}. So Ŝ(E438) = μ(α)Ŝ(G_3^{(6)})μ(α)^{−1} is infinite. **Lean**: `e438_equiv` (the three AC moves, with `u438a_eq`, `u438b_eq` checked by `decide`), `e438_mem_stab` (ατα^{−1} ∈ stab E438, via `stab_eq_of_equiv` and `mem_stab_act`), `e438_stab_matrices_infinite`. Certificate `certificates/round31_hubs_e438_escape.json` (248 moves; elementary 7,017), obtained by transporting the G_3^{(6)} certificate by α (`experiments/round31_hubs_transport.py`); automorphism x ↦ XY, y ↦ X (= ατα^{−1}), matrix [[−1,−1],[−1,0]] (det −1, trace −1).

Both certificates pass the coordinator AC verifier and the chirality replay (`results/round31_hubs_cert_verify.txt`). R30 listed E273 and E438 among the consecutive-type classes without a known escape; with them, every class of the census that has a collapse state escapes.

### 3.5 What this does and does not show for the type-set question

- **Proved:** genuine hubs collapse only onto consecutive torus types (Prop A); central twists put the hubs (k, b), b ≡ −1 mod the central power, into torus families, which accounts for every hub R30 recorded (Lemma Z; that hubs arise *only* this way is not claimed); an ι-parallel two-hub collapse bridge with two T(2,·) ends has a T(2,3) end (Prop B, B2), and a same-side one only joins two families of a single T(2, 2|β|±1) relator; the Lemma-Z hub families of U₁₈ᵃ/V20a contain no collapse state (Prop 2.4).
- **Computed:** no torus family of U₁₈ᵃ (cap 36) or V20a (cap 42) contains a collapse state for any generalised hub, so no chain of collapse bridges of any length can start there; the census pattern (collapse state in a base family ⇒ infinite Ŝ, 15 of 15; escapes ⇒ consecutive family, 25 of 25).
- **Not shown:** that every bridge is a chain of collapse bridges. Escapes without base collapse states exist (E23, E72, E115, E228, E279, E334, F10–F13), so other mechanisms exist; R28's E334 escape passes through 149–185 non-torus states. A general bridge lemma for U₁₈ᵃ/V20a remains **open**, and the type-set rule remains a **heuristic**.

## 4. The four open E120 family-length-1 candidates (decisive question 4): all refuted

research/round-30-bridgelemma.md §4.4 left 4 of E120's 14 family-length-1 candidates open: (w, r, t) with w ∈ {x⁻⁴y³x³y⁻⁴, x⁻⁴y⁻³x³y⁴, x⁻⁴y⁴x³y⁻³, x⁻⁴y⁻⁴x³y³} (generalised hubs W(±4, ∓3), W(±3, ∓4) with k = 4, after inversion), r ∈ {x⁻⁴y^{∓1}x³y^{∓1}}, t ∈ {x⁻¹y⁻⁴x⁻¹y³, x⁻¹y⁻³x⁻¹y⁴} as listed in `results/round30_bridgelemma_separate.txt`. The question is whether t is conjugate to r^{±1} in G_w.

**Result (proved per candidate).** For each candidate there is a homomorphism ρ: G_w → SL₂(F₇), onto (|image| = 336), with ρ(x) = [[0,6],[1,2]] and ρ(y) = [[1,1],[3,4]] (first and fourth candidate) or [[0,3],[2,5]] (second and third), such that tr ρ(r) = 2 and tr ρ(t) = 5. Conjugate elements have equal traces and tr g^{−1} = tr g in SL₂, so t is not conjugate to r^{±1} in G_w. All 14 E120 candidates are now refuted: E120 has no family-length-1 bridge among R30's candidates.

Why the earlier searches missed these: ρ(r) is unipotent (trace 2) and ρ(t) is minus a unipotent (trace 5 = −2), so their images in PSL₂(F₇) are conjugate; the separating information is the central sign. SL₂(F₇) has no faithful transitive permutation action of degree ≤ 12: a subgroup of index ≤ 12 has order ≥ 28, hence even order (the odd divisors of 336 are 1, 3, 7, 21), hence contains −I, the unique involution of SL₂(F₇). So this quotient is invisible to permutation searches of small degree (R30: S_n, n ≤ 7; here: GAP low-index subgroups of G_w up to index 12, 34 subgroups, no separation, `results/round31_hubs_e120_lowindex.txt`). Lesson: for generalised-hub relators, use linear quotients SL₂(F_p) with traces, not only permutation quotients.

Reproduce and second check:
```
python3 -B experiments/round31_hubs_e120sl2.py 31          # numpy search, re-checks each rho with integer arithmetic
gap -q -o 1g experiments/round31_hubs_e120sl2_check.g < /dev/null   # independent GAP check: w -> I, traces, |image|
```
Output: `results/round31_hubs_e120_sl2.txt`.

## 5. Leads for Round 32

1. **Collapse graph of generalised hubs.** Enumerate all trivial-group "double-W" states (W(β₁,c₁), W(β₂,c₂)) (same k) and their collapse neighbours on both sides (keys of the torus ends, Prop B). This gives an exact, cheap graph whose components are the families joinable by collapse bridges of any length. Questions: is every component containing a frame change hit by a consecutive family? Can generalised hubs (|β| ≥ 2, non-consecutive ends such as T(4,9)–T(3,8), Prop B remark) be realised in a trivial-group class at all? A realisation joining two T(2,·) families would contradict nothing proved here but would refute the heuristic.
2. **Beyond collapse.** The escapes without base collapse states (E23, E72, E115, E228, E279, E334, F10–F13) need a second mechanism. Extract their bridges (R27/R28 certificates) and test whether their non-torus states are collapse states for six-syllable "hubs" (relators with three x-syllables whose exponents sum to ±1); if one mechanism explains all of them, rerun the key test for that mechanism on U₁₈ᵃ/V20a.
3. **Linear quotients for bridge exclusion.** SL₂(F_p) traces separated what S_n could not (§4), and closed the Lemma-Z hub families of U₁₈ᵃ/V20a for all s at once (§2.4). Extend Prop 2.4 to all four-syllable words in the Aut-orbits of the h_s, and to the six-syllable relators that occur next to U₁₈ᵃ/V20a's families in R30's censuses (`nt_syl6` counts in `results/round30_conjb_census_d8.jsonl.gz`). Each such exclusion is a finite check per representation, by the same periodicity argument.

Also: formalise Prop A/B (short) and Prop 2.4 (explicit SL₂(F_p) representations; the periodicity argument is elementary) in Lean.

## 6. Files written (all new; nothing of other tracks or earlier rounds was edited)

- `research/round-31-hubs.md` (this report)
- `lean/ACResearch/Round31/HubsGk.lean` — Theorem 1 (`tau_mem_stab`, `matOf_tau`, `stab_matrices_infinite`) and the E273/E438 corollaries (`e273_stab_matrices_infinite`, `e438_mem_stab`, `e438_stab_matrices_infinite`); log `results/round31_hubs_lean_compile.log` (exit 0, no warnings, ≈ 5 s)
- `experiments/round31_hubs_gkcert.py` — certificate generator for G_k^{(j)} (with `--selftest`)
- `experiments/round31_hubs_transport.py` — transports a G_k^{(j)} certificate along an automorphism (E273, E438)
- `experiments/round31_hubs_keys.py` — key test for collapse states, census mode
- `experiments/round31_hubs_hubfam.py`, `experiments/round31_hubs_hubfam_check.g` — Prop 2.4 (hub families of U₁₈ᵃ/V20a) and its GAP re-check
- `experiments/round31_hubs_e120sep.g` (low-index search), `experiments/round31_hubs_e120sl2.py` (SL₂(F_p) search), `experiments/round31_hubs_e120sl2_check.g` (GAP re-check)
- `certificates/round31_hubs_{g3,g4,g5,g6,g7,h3,h4,h5,h6,e273,e438}_escape.json`; elementary versions `…_{g3,g7,h3,h6,e273,e438}_escape_elem.json`
- `results/round31_hubs_cert_verify.txt`, `results/round31_hubs_collapse_census.txt`, `results/round31_hubs_r30_classes.tsv`, `results/round31_hubs_e120_lowindex.txt`, `results/round31_hubs_e120_sl2.txt`, `results/round31_hubs_hubfam.txt`, `results/round31_hubs_hubfam_gapcheck.txt`
