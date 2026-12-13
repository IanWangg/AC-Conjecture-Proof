#!/usr/bin/env python3
"""Round 29, track `family`: generator of lean/ACResearch/Round29/FamilyW.lean (Theorem W of Round 28 for every m).

Theorem W (research/round-28-escape.md, Section 1): for every m, W_m = (x^3 YXyXY, x y^m x Y^{m+1}) satisfies
W_m ~AC H_m(W_m) with mu(H_m) = [[-1,-13],[0,1]], and Shat(W_m) is infinite.

The only m-independent free-group / trefoil-group facts needed are computed and asserted here:
  * theta: x -> xYXX, y -> YXYXYXX, theta^-1: x -> xxxY, y -> yXXXyXY;  theta(x^3 YXyXY) = x^3 y^2 = R exactly;
  * P1 = XYXYXYYXYXYY, q1 = yyxyxyyxyxyxyXYYXYXYY, c = xyXyxyXyXyx;
    theta0: x -> P1, y -> q1 is an automorphism (explicit inverse by Nielsen reduction);
  * (G1)  x^3 c theta(x)^-1 c^-1 q1      in <<R>>   (i.e. q1    = c theta(x) c^-1 z^-1 in G = <x,y|R>, z = x^3)
    (G2)  x^6 c theta(y)^-1 c^-1 P1^-1   in <<R>>   (i.e. P1^-1 = c theta(y) c^-1 z^-2 in G),
    each with an explicit product of conjugates of R^{+-1} (normal form of Round 27 TorusNF with relator bookkeeping);
  * the frame of the T(2,3) relator and its hidden reflection (conjugators found by free reduction).
Every identity is asserted here by free reduction before the Lean file is written; Lean re-checks each one by `decide`.

usage: python3 -B experiments/round29_family_wlean.py lean/ACResearch/Round29/FamilyW.lean
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round24_chirality_tools as T  # noqa: E402
from round27_newcand_cert import TorusNF, wit_word, conj_witness  # noqa: E402

red, inv = T.red, T.inv


def sub(w, X_, Y_):
    m = {'x': X_, 'X': inv(X_), 'y': Y_, 'Y': inv(Y_)}
    return red(''.join(m[c] for c in w))


def nielsen_inverse(a, b):
    """words (u, v) with sub(u, a, b) = x and sub(v, a, b) = y (Nielsen reduction with tracking)"""
    A_, B_, U, V = red(a), red(b), 'x', 'y'
    while len(A_) + len(B_) > 2:
        best = None
        cands = [(red(A_ + B_), B_, red(U + V), V), (red(A_ + inv(B_)), B_, red(U + inv(V)), V),
                 (red(B_ + A_), B_, red(V + U), V), (red(inv(B_) + A_), B_, red(inv(V) + U), V),
                 (A_, red(B_ + A_), U, red(V + U)), (A_, red(B_ + inv(A_)), U, red(V + inv(U))),
                 (A_, red(A_ + B_), U, red(U + V)), (A_, red(inv(A_) + B_), U, red(inv(U) + V))]
        for c in cands:
            if len(c[0]) + len(c[1]) < len(A_) + len(B_) and (best is None or len(c[0]) + len(c[1]) < len(best[0]) + len(best[1])):
                best = c
        assert best is not None, 'not a basis'
        A_, B_, U, V = best
    out = {}
    for L, W in ((A_, U), (B_, V)):
        out[L.lower()] = W if L in 'xy' else inv(W)
    assert sub(out['x'], a, b) == 'x' and sub(out['y'], a, b) == 'y'
    return out['x'], out['y']


LET = {'x': 'lx', 'X': 'lX', 'y': 'ly', 'Y': 'lY'}


def lw(w):
    """Lean term for a word"""
    if w == '':
        return '(1 : F2)'
    return 'FreeGroup.mk [' + ', '.join(LET[c] for c in w) + ']'


def main():
    out_path = sys.argv[1]
    A = 'XYYXYXYY'
    P1 = 'XYXY' + A
    q1 = red(inv(P1)[:7] + red('xyxyxy' + A))
    assert P1 == 'XYXYXYYXYXYY' and q1 == 'yyxyxyyxyxyxyXYYXYXYY'
    cc = 'xyXyxyXyXyx'
    th = ('xYXX', 'YXYXYXX')
    thi = ('xxxY', 'yXXXyXY')
    R = 'xxxyy'
    rW = 'xxxYXyXY'
    assert sub(sub('x', *thi), *th) == 'x' and sub(sub('y', *thi), *th) == 'y'
    assert sub(sub('x', *th), *thi) == 'x' and sub(sub('y', *th), *thi) == 'y'
    assert sub(rW, *th) == R and sub(R, *thi) == rW
    t0i = nielsen_inverse(P1, q1)
    assert sub(P1, *t0i) == 'x' and sub(q1, *t0i) == 'y'
    # hidden reflection of rW: theta^-1 beta_3 theta, beta_3: x -> x, y -> Y X^3
    beta3 = ('x', 'YXXX')

    def h1(u):
        return sub(sub(sub(u, *th), *beta3), *thi)
    eta, g1 = conj_witness(h1(rW), rW)
    assert eta == -1 and red(g1 + inv(rW) + inv(g1)) == h1(rW)
    # witnesses (G1), (G2)
    nfo = TorusNF(3, 2)
    E1 = red('xxx' + cc + inv(th[0]) + inv(cc) + q1)
    E2 = red('xxxxxx' + cc + inv(th[1]) + inv(cc) + inv(P1))
    wits = []
    for E in (E1, E2):
        k, syl, Nw = nfo.nf(E)
        assert k == 0 and syl == []
        assert red(E) == wit_word(Nw, R)
        wits.append(Nw)
    # exponents e(theta x), e(theta y) with e(g) = -e_x(g) + 2 e_y(g)
    def ab(w):
        return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
    e1 = -ab(th[0])[0] + 2 * ab(th[0])[1]
    e2 = -ab(th[1])[0] + 2 * ab(th[1])[1]
    assert (e1, e2) == (-1, -2) and 2 * e1 - e2 == 0
    stats = f'witness sizes: (G1) {len(wits[0])} conjugates, {sum(2 * len(h) + 5 for h, _ in wits[0])} letters; ' \
            f'(G2) {len(wits[1])} conjugates, {sum(2 * len(h) + 5 for h, _ in wits[1])} letters'
    print(stats, file=sys.stderr)
    print(f'theta0^-1 = ({t0i[0]}, {t0i[1]}); hidden reflection conjugator g1 = {g1}', file=sys.stderr)

    def witlean(Nw):
        return '[' + ',\n    '.join(f'({lw(h)}, {"true" if e == 1 else "false"})' for h, e in Nw) + ']'

    src = TEMPLATE
    rep = {
        '@RW@': lw(rW), '@THX@': lw(th[0]), '@THY@': lw(th[1]), '@THIX@': lw(thi[0]), '@THIY@': lw(thi[1]),
        '@P1@': lw(P1), '@Q1@': lw(q1), '@CC@': lw(cc), '@T0IX@': lw(t0i[0]), '@T0IY@': lw(t0i[1]),
        '@G1@': lw(g1), '@WIT1@': witlean(wits[0]), '@WIT2@': witlean(wits[1]), '@STATS@': stats,
    }
    for k, v in rep.items():
        src = src.replace(k, v)
    with open(out_path, 'w') as f:
        f.write(src)
    print(f'wrote {out_path}', file=sys.stderr)


TEMPLATE = r'''import ACResearch.Round24.Chirality
import Mathlib.Data.Set.Finite.Basic

set_option maxRecDepth 100000

/-!
# Round 29, track `family`: Theorem W (Round 28) for every `m`, in Lean

Report: `research/round-29-family.md` §2.1; the paper proof is `research/round-28-escape.md` §1.

`W_m = (x³ y⁻¹ x⁻¹ y x⁻¹ y⁻¹, x y^m x y^{-(m+1)})` (`rW`, `sW m`).  For **every** `m : ℕ`:

* `W_escape m` : `H m ∈ stab (rW, sW m)` and `matOf (H m) = (-1, -13, 0, 1)`, i.e. `W_m ~AC H_m(W_m)` with
  `μ(H_m) = [[-1,-13],[0,1]]`;
* `stabW_matrices_infinite m` : `{matOf σ | σ ∈ stab (rW, sW m)}` (that is, `Ŝ(W_m)`) is infinite.

Proof (as in Round 28 §1.2, with the `m`-dependence isolated in pure group algebra):
1. `θ : x ↦ xYXX, y ↦ YXYXYXX` maps `rW` to `R = x³y²` exactly (`theta_rW`).
2. In `G = F₂/⟨⟨R⟩⟩` the class `Z` of `x³` is central (`Zq_central`).  Two fixed identities, each an explicit
   product of conjugates of `R^{±1}` checked by `decide` (`G1_mem`, `G2_mem`), say
   `q₁ = c θ(x) c⁻¹ Z⁻¹` and `P₁⁻¹ = c θ(y) c⁻¹ Z⁻²` in `G`.  By `central_twist`, for every `u`,
   `ψ(u) = c θ(u) c⁻¹ Z^{-e_x(u) - 2 e_y(u)}` in `G`, where `ψ : x ↦ q₁, y ↦ P₁⁻¹`.
   Since `ev (sW m) = (2, -1)` for every `m`, the exponent vanishes: `ψ(sW m) = c θ(sW m) c⁻¹` in `G`
   (`key_identity`), and `ψ(sW m) = w_m := q₁ P₁^{-m} q₁ P₁^{m+1}`.
3. Frozen moves (`frozen_partner`) give `(R, θ(sW m)) ~AC (R, w_m)`, and `w_m` is conjugate to the twisted
   T(2, 2m+1) word `P₁^{m+1} q₁ P₁^{-m} q₁` in the basis `θ₀ : x ↦ P₁, y ↦ q₁` (`twistWord θ₀ (m+1) m`).
   Its hidden reflection `ρ_m` (Round 27 `twist_hidden_mem_stab`) has matrix
   `M (1, -1, 0, -1) M⁻¹ = (-6, 5, -7, 6)` for every `m` (`matOf_twist_hidden`).
4. `H m = θ⁻¹ ρ_m θ ∈ stab W_m` (`mem_stab_act`), with matrix `μ(θ)⁻¹ (-6,5,-7,6) μ(θ) = (-1,-13,0,1)`.
5. With the hidden reflections `h₁` of `rW` (matrix `(2,3,-1,-2)`) and `h₂ m` of `sW m` (matrix `(-1,0,1,1)`),
   `σ₁ = H m * (h₁ * h₂ m * h₁)` has matrix `(1, -10, 0, 1)` for every `m`, so its powers give infinitely many
   matrices.

@STATS@.
Generated by `python3 -B experiments/round29_family_wlean.py lean/ACResearch/Round29/FamilyW.lean`.
Imports only `Round24/Chirality.lean`; the Round 27 `TwistedSlopes` lemmas used are copied locally (that module has
no build artefact).  No `sorry`, no `native_decide`; every `decide` is a kernel evaluation.
-/

namespace ACResearch.Round29.FamilyW

open ACResearch.Round24.Chirality

/-! ### Local copies of Round 27 `TwistedSlopes` (unchanged statements and proofs) -/

/-- `φ_b : x ↦ x, y ↦ x^{-b} y` (inverse `y ↦ x^b y`), for `b : ℤ` -/
def phiZ (b : ℤ) : MulAut F2 :=
  autOf gx ((gx ^ b)⁻¹ * gy) gx (gx ^ b * gy)
    (by simp only [endo_x]) (by simp only [map_mul, map_inv, map_zpow, endo_x, endo_y]; group)
    (by simp only [endo_x]) (by simp only [map_mul, map_zpow, endo_x, endo_y]; group)

theorem phiZ_x (b : ℤ) : phiZ b gx = gx := by
  simp only [phiZ, autOf_apply, endo_x]

theorem phiZ_y (b : ℤ) : phiZ b gy = (gx ^ b)⁻¹ * gy := by
  simp only [phiZ, autOf_apply, endo_y]

/-- the twist automorphism `θ = θ₀ ∘ φ_b` -/
def twistAut (θ₀ : MulAut F2) (b : ℤ) : MulAut F2 := θ₀ * phiZ b

theorem phiZ_torus (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    phiZ b (gx ^ n * gy ^ 2) = gx ^ a * gy * (gx ^ b)⁻¹ * gy := by
  have e : gx ^ n = gx ^ a * gx ^ b := by
    rw [← zpow_natCast, h, zpow_add]
  rw [map_mul, map_pow, map_pow, phiZ_x, phiZ_y, e, sq]
  group

theorem twist_torus (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    twistAut θ₀ b (gx ^ n * gy ^ 2) =
      (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy := by
  rw [twistAut, MulAut.mul_apply, phiZ_torus n a b h]
  simp only [map_mul, map_inv, map_zpow]

theorem betaN_rel' (n : ℕ) :
    betaN n (gx ^ n * gy ^ 2) = (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (gx ^ n * gy ^ 2)⁻¹ *
      (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)⁻¹ := by
  simp only [betaN_apply, sq, map_mul, map_pow, endo_x, endo_y]
  group

/-- the twisted word `p^a q p^{-b} q` -/
def twistWord (θ₀ : MulAut F2) (a b : ℤ) : F2 :=
  (θ₀ gx) ^ a * θ₀ gy * ((θ₀ gx) ^ b)⁻¹ * θ₀ gy

theorem twist_hidden_rel (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) (twistWord θ₀ a b) =
      twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹) * (twistWord θ₀ a b)⁻¹ *
        (twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹))⁻¹ := by
  have hw : twistWord θ₀ a b = twistAut θ₀ b (gx ^ n * gy ^ 2) := by
    rw [twist_torus θ₀ n a b h, twistWord]
  rw [hw, MulAut.mul_apply, MulAut.mul_apply, MulAut.inv_apply_self, betaN_rel']
  simp only [map_mul, map_inv]

theorem twist_hidden_mem_stab (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) (s : F2) :
    twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹ ∈ stab (s, twistWord θ₀ a b) :=
  hidden_mem_stab₂ (twistAut θ₀ b) n (twistWord θ₀ a b) 1
    (twistAut θ₀ b (gx ^ n * gy⁻¹ * (gx ^ n)⁻¹)) s
    (Or.inl (by rw [twist_torus θ₀ n a b h, twistWord]; group))
    (Or.inr (twist_hidden_rel θ₀ n a b h))

theorem ev_zpow (u : F2) (k : ℤ) : ev (u ^ k) = k • ev u := by
  simp only [ev, map_zpow, toAdd_zpow]

theorem ev_npow (u : F2) (m : ℕ) : ev (u ^ m) = m • ev u := by
  simp only [ev, map_pow, toAdd_pow]

theorem matOf_mid (n : ℕ) (b : ℤ) :
    matOf (phiZ b * betaN n * (phiZ b)⁻¹) = (1, 2 * b - n, 0, -1) := by
  have hx : (phiZ b * betaN n * (phiZ b)⁻¹) gx = gx := by
    simp only [MulAut.mul_apply, phiZ, autOf_inv_apply, autOf_apply, betaN_apply, endo_x]
  have hy : (phiZ b * betaN n * (phiZ b)⁻¹) gy =
      gx ^ b * (((gx ^ b)⁻¹ * gy)⁻¹ * gx⁻¹ ^ n) := by
    simp only [MulAut.mul_apply, phiZ, autOf_inv_apply, autOf_apply, betaN_apply,
      endo_x, endo_y, map_mul, map_inv, map_pow, map_zpow]
  simp only [matOf, hx, hy, ev_mul, ev_inv, ev_zpow, ev_npow, ev_x, ev_y]
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext ?_ ?_)) <;> simp
  ring

theorem matOf_twist_hidden (θ₀ : MulAut F2) (n : ℕ) (a b : ℤ) (h : (n : ℤ) = a + b) :
    matOf (twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹) =
      mm (mm (matOf θ₀) (1, b - a, 0, -1)) (matOf θ₀⁻¹) := by
  have e : twistAut θ₀ b * betaN n * (twistAut θ₀ b)⁻¹ =
      θ₀ * (phiZ b * betaN n * (phiZ b)⁻¹) * θ₀⁻¹ := by
    simp only [twistAut]
    group
  rw [e, matOf_mul, matOf_mul, matOf_mid]
  have e2 : (2 * b - (n : ℤ)) = b - a := by rw [h]; ring
  rw [e2]

/-! ### Words, normal closures, explicit witnesses -/

abbrev lx : Fin 2 × Bool := (0, true)
abbrev lX : Fin 2 × Bool := (0, false)
abbrev ly : Fin 2 × Bool := (1, true)
abbrev lY : Fin 2 × Bool := (1, false)

/-- `R = x³y²` -/
def R : F2 := gx ^ 3 * gy ^ 2

/-- the normal closure of `R` -/
abbrev N : Subgroup F2 := Subgroup.normalClosure ({R} : Set F2)

/-- `∏ hᵢ r^{±1} hᵢ⁻¹` -/
def prodConj (r : F2) : List (F2 × Bool) → F2
  | [] => 1
  | (h, true) :: l => h * r * h⁻¹ * prodConj r l
  | (h, false) :: l => h * r⁻¹ * h⁻¹ * prodConj r l

theorem prodConj_mem (r : F2) :
    ∀ l : List (F2 × Bool), prodConj r l ∈ Subgroup.normalClosure ({r} : Set F2)
  | [] => Subgroup.one_mem _
  | (h, true) :: l => Subgroup.mul_mem _
      (Subgroup.normalClosure_normal.conj_mem _ (Subgroup.subset_normalClosure rfl) h) (prodConj_mem r l)
  | (h, false) :: l => Subgroup.mul_mem _
      (Subgroup.normalClosure_normal.conj_mem _
        (Subgroup.inv_mem _ (Subgroup.subset_normalClosure rfl)) h) (prodConj_mem r l)

/-- the T(2,3) relator `x³ y⁻¹ x⁻¹ y x⁻¹ y⁻¹` of `W_m` -/
def rW : F2 := @RW@
/-- the T(2, 2m+1) relator `x y^m x y^{-(m+1)}` of `W_m` -/
def sW (m : ℕ) : F2 := gx * gy ^ m * gx * (gy ^ (m + 1))⁻¹

def thx : F2 := @THX@
def thy : F2 := @THY@
def thix : F2 := @THIX@
def thiy : F2 := @THIY@

/-- `θ : x ↦ xYXX, y ↦ YXYXYXX` (inverse `x ↦ xxxY, y ↦ yXXXyXY`) -/
def theta : MulAut F2 := autOf thx thy thix thiy (by decide) (by decide) (by decide) (by decide)

/-- `P₁ = XYXYXYYXYXYY` -/
def P1 : F2 := @P1@
/-- `q₁ = yyxyxyyxyxyxyXYYXYXYY` -/
def q1 : F2 := @Q1@
/-- `c = xyXyxyXyXyx` -/
def cc : F2 := @CC@

/-- the twist basis `θ₀ : x ↦ P₁, y ↦ q₁` (explicit inverse from Nielsen reduction) -/
def theta0 : MulAut F2 := autOf P1 q1 (@T0IX@) (@T0IY@) (by decide) (by decide) (by decide) (by decide)

theorem theta_gx : theta gx = thx := by simp only [theta, autOf_apply, endo_x]
theorem theta_gy : theta gy = thy := by simp only [theta, autOf_apply, endo_y]
theorem theta0_gx : theta0 gx = P1 := by simp only [theta0, autOf_apply, endo_x]
theorem theta0_gy : theta0 gy = q1 := by simp only [theta0, autOf_apply, endo_y]

/-- `θ(rW) = R` exactly -/
theorem theta_rW : theta rW = R := by decide

/-- witness for `(G1)`: `x³ c θ(x)⁻¹ c⁻¹ q₁ = ∏ hᵢ R^{±1} hᵢ⁻¹` -/
def wit1 : List (F2 × Bool) :=
  @WIT1@

/-- witness for `(G2)`: `x⁶ c θ(y)⁻¹ c⁻¹ P₁⁻¹ = ∏ hᵢ R^{±1} hᵢ⁻¹` -/
def wit2 : List (F2 × Bool) :=
  @WIT2@

theorem G1_eq : gx ^ 3 * cc * thx⁻¹ * cc⁻¹ * q1 = prodConj R wit1 := by decide

theorem G2_eq : gx ^ 6 * cc * thy⁻¹ * cc⁻¹ * P1⁻¹ = prodConj R wit2 := by decide

theorem G1_mem : gx ^ 3 * cc * thx⁻¹ * cc⁻¹ * q1 ∈ N := by
  rw [G1_eq]; exact prodConj_mem R wit1

theorem G2_mem : gx ^ 6 * cc * thy⁻¹ * cc⁻¹ * P1⁻¹ ∈ N := by
  rw [G2_eq]; exact prodConj_mem R wit2

/-! ### The trefoil group `G = F₂/⟨⟨x³y²⟩⟩`: `Z = x³` is central, and the `m`-uniform identity -/

/-- `G = F₂ / ⟨⟨R⟩⟩` -/
abbrev Gq := F2 ⧸ N

/-- the class of `x³` -/
def Zq : Gq := ((gx ^ 3 : F2) : Gq)

theorem mk_R : ((R : F2) : Gq) = 1 :=
  (QuotientGroup.eq_one_iff R).mpr (Subgroup.subset_normalClosure rfl)

theorem Zq_comm_x : Commute Zq ((gx : F2) : Gq) := by
  rw [Zq, QuotientGroup.mk_pow]
  exact (Commute.refl _).pow_left 3

theorem Zq_comm_y : Commute Zq ((gy : F2) : Gq) := by
  have h2 : Zq * ((gy : F2) : Gq) ^ 2 = 1 := by
    rw [Zq, ← QuotientGroup.mk_pow, ← QuotientGroup.mk_mul]
    exact mk_R
  rw [eq_inv_of_mul_eq_one_left h2]
  exact ((Commute.refl _).pow_left 2).inv_left

/-- `Z` is central in `G` -/
theorem Zq_central (u : F2) : Commute Zq ((u : F2) : Gq) := by
  induction u using FreeGroup.induction_on with
  | one => exact Commute.one_right _
  | of i =>
    rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
    · subst h; exact Zq_comm_x
    · subst h; exact Zq_comm_y
  | inv_of i hi =>
    rw [QuotientGroup.mk_inv]
    exact hi.inv_right
  | mul u v hu hv =>
    rw [QuotientGroup.mk_mul]
    exact hu.mul_right hv

/-- the exponent of `Z` in the central twist -/
def Eexp (e1 e2 : ℤ) (u : F2) : ℤ := e1 * (ev u).1 + e2 * (ev u).2

theorem Eexp_one (e1 e2 : ℤ) : Eexp e1 e2 1 = 0 := by simp [Eexp, ev_one]
theorem Eexp_mul (e1 e2 : ℤ) (u v : F2) : Eexp e1 e2 (u * v) = Eexp e1 e2 u + Eexp e1 e2 v := by
  simp only [Eexp, ev_mul, Prod.fst_add, Prod.snd_add]; ring
theorem Eexp_inv (e1 e2 : ℤ) (u : F2) : Eexp e1 e2 u⁻¹ = -Eexp e1 e2 u := by
  simp only [Eexp, ev_inv, Prod.fst_neg, Prod.snd_neg]; ring
theorem Eexp_x (e1 e2 : ℤ) : Eexp e1 e2 gx = e1 := by simp [Eexp, ev_x]
theorem Eexp_y (e1 e2 : ℤ) : Eexp e1 e2 gy = e2 := by simp [Eexp, ev_y]

theorem conj_mk_one (θ : MulAut F2) (c : F2) : ((c * θ 1 * c⁻¹ : F2) : Gq) = 1 := by
  rw [map_one, mul_one, mul_inv_cancel, QuotientGroup.mk_one]

theorem conj_mk_mul (θ : MulAut F2) (c u v : F2) :
    ((c * θ (u * v) * c⁻¹ : F2) : Gq) = ((c * θ u * c⁻¹ : F2) : Gq) * ((c * θ v * c⁻¹ : F2) : Gq) := by
  rw [← QuotientGroup.mk_mul, map_mul]
  congr 1
  group

theorem conj_mk_inv (θ : MulAut F2) (c u : F2) :
    ((c * θ u⁻¹ * c⁻¹ : F2) : Gq) = (((c * θ u * c⁻¹ : F2) : Gq))⁻¹ := by
  rw [← QuotientGroup.mk_inv, map_inv]
  congr 1
  group

theorem comm_aux {G : Type*} [Group G] (A B Zu Zv : G) (h : Commute Zu B) :
    A * Zu * (B * Zv) = A * B * (Zu * Zv) := by
  rw [mul_assoc A, ← mul_assoc Zu, h.eq, mul_assoc B, ← mul_assoc A]

/-- **central twist**: if `ψ(g) = c θ(g) c⁻¹ Z^{e_g}` in `G` for the two generators, then
`ψ(u) = c θ(u) c⁻¹ Z^{e₁ e_x(u) + e₂ e_y(u)}` in `G` for every `u`. -/
theorem central_twist (ψ : F2 →* F2) (θ : MulAut F2) (c : F2) (e1 e2 : ℤ)
    (hx : ((ψ gx : F2) : Gq) = ((c * θ gx * c⁻¹ : F2) : Gq) * Zq ^ e1)
    (hy : ((ψ gy : F2) : Gq) = ((c * θ gy * c⁻¹ : F2) : Gq) * Zq ^ e2) (u : F2) :
    ((ψ u : F2) : Gq) = ((c * θ u * c⁻¹ : F2) : Gq) * Zq ^ (Eexp e1 e2 u) := by
  induction u using FreeGroup.induction_on with
  | one =>
    rw [map_one, QuotientGroup.mk_one, conj_mk_one, Eexp_one, zpow_zero, mul_one]
  | of i =>
    rcases Fin.exists_fin_two.mp ⟨i, rfl⟩ with h | h
    · subst h
      have e : (FreeGroup.of (0 : Fin 2) : F2) = gx := rfl
      rw [e, Eexp_x]; exact hx
    · subst h
      have e : (FreeGroup.of (1 : Fin 2) : F2) = gy := rfl
      rw [e, Eexp_y]; exact hy
  | inv_of i hi =>
    have hz := (Zq_central (c * θ (FreeGroup.of i) * c⁻¹)).zpow_left (Eexp e1 e2 (FreeGroup.of i))
    rw [map_inv, QuotientGroup.mk_inv, hi, conj_mk_inv, Eexp_inv, zpow_neg, mul_inv_rev]
    exact hz.inv_inv.eq
  | mul u v hu hv =>
    have hz := (Zq_central (c * θ v * c⁻¹)).zpow_left (Eexp e1 e2 u)
    rw [map_mul, QuotientGroup.mk_mul, hu, hv, conj_mk_mul, Eexp_mul, zpow_add]
    exact comm_aux _ _ _ _ hz

/-- `ψ : x ↦ q₁, y ↦ P₁⁻¹` -/
def psi : F2 →* F2 := endo q1 P1⁻¹

theorem psi_x : ((psi gx : F2) : Gq) = ((cc * theta gx * cc⁻¹ : F2) : Gq) * Zq ^ (-1 : ℤ) := by
  rw [psi, endo_x, theta_gx, zpow_neg, zpow_one, Zq, ← QuotientGroup.mk_inv, ← QuotientGroup.mk_mul]
  apply QuotientGroup.eq.mpr
  have e : q1⁻¹ * (cc * thx * cc⁻¹ * (gx ^ 3)⁻¹) = (gx ^ 3 * cc * thx⁻¹ * cc⁻¹ * q1)⁻¹ := by group
  rw [e]; exact Subgroup.inv_mem _ G1_mem

theorem psi_y : ((psi gy : F2) : Gq) = ((cc * theta gy * cc⁻¹ : F2) : Gq) * Zq ^ (-2 : ℤ) := by
  have e6 : (gx ^ 3 : F2) ^ (-2 : ℤ) = (gx ^ 6)⁻¹ := by group
  rw [psi, endo_y, theta_gy, Zq, ← QuotientGroup.mk_zpow, e6, ← QuotientGroup.mk_mul]
  apply QuotientGroup.eq.mpr
  have e : P1⁻¹⁻¹ * (cc * thy * cc⁻¹ * (gx ^ 6)⁻¹) = (gx ^ 6 * cc * thy⁻¹ * cc⁻¹ * P1⁻¹)⁻¹ := by group
  rw [e]; exact Subgroup.inv_mem _ G2_mem

theorem ev_sW (m : ℕ) : ev (sW m) = (2, -1) := by
  simp only [sW, ev_mul, ev_inv, ev_npow, ev_x, ev_y]
  refine Prod.ext ?_ ?_ <;> simp

/-- `w_m = q₁ P₁^{-m} q₁ P₁^{m+1}` -/
def wW (m : ℕ) : F2 := q1 * (P1 ^ m)⁻¹ * q1 * P1 ^ (m + 1)

theorem psi_sW (m : ℕ) : psi (sW m) = wW m := by
  simp only [psi, sW, wW, map_mul, map_inv, map_pow, endo_x, endo_y, inv_pow, inv_inv]

/-- **the `m`-uniform identity**: `w_m = c θ(sW m) c⁻¹` in `G = ⟨x, y | x³y²⟩`, for every `m` -/
theorem key_identity (m : ℕ) : (cc * theta (sW m) * cc⁻¹)⁻¹ * wW m ∈ N := by
  have h := central_twist psi theta cc (-1) (-2) psi_x psi_y (sW m)
  have e0 : Eexp (-1) (-2) (sW m) = 0 := by rw [Eexp, ev_sW]; norm_num
  rw [psi_sW, e0, zpow_zero, mul_one] at h
  exact QuotientGroup.eq.mp h.symm

/-! ### The escape -/

/-- the twisted T(2, 2m+1) word `P₁^{m+1} q₁ P₁^{-m} q₁` -/
theorem twistWord_eq (m : ℕ) :
    twistWord theta0 ((m : ℤ) + 1) m = P1 ^ (m + 1) * wW m * (P1 ^ (m + 1))⁻¹ := by
  simp only [twistWord, theta0_gx, theta0_gy, wW]
  rw [show ((m : ℤ) + 1) = ((m + 1 : ℕ) : ℤ) by push_cast; ring, zpow_natCast, zpow_natCast]
  group

/-- the hidden reflection of the twisted partner -/
def rho (m : ℕ) : MulAut F2 := twistAut theta0 m * betaN (2 * m + 1) * (twistAut theta0 m)⁻¹

theorem rho_mem (m : ℕ) : rho m ∈ stab (R, twistWord theta0 ((m : ℤ) + 1) m) :=
  twist_hidden_mem_stab theta0 (2 * m + 1) ((m : ℤ) + 1) m (by push_cast; ring) R

/-- `θ(W_m) ~AC (R, P₁^{m+1} q₁ P₁^{-m} q₁)` -/
theorem chain (m : ℕ) : ACEquiv (act theta (rW, sW m)) (R, twistWord theta0 ((m : ℤ) + 1) m) := by
  have e : act theta (rW, sW m) = (R, theta (sW m)) := by
    show (theta rW, theta (sW m)) = _
    rw [theta_rW]
  rw [e]
  have h1 : ACEquiv (R, theta (sW m)) (R, cc * theta (sW m) * cc⁻¹ * ((cc * theta (sW m) * cc⁻¹)⁻¹ * wW m)) :=
    (frozen_partner (key_identity m) (theta (sW m)) cc).1
  rw [show cc * theta (sW m) * cc⁻¹ * ((cc * theta (sW m) * cc⁻¹)⁻¹ * wW m) = wW m by group] at h1
  have h2 : ACEquiv (R, wW m) (R, P1 ^ (m + 1) * wW m * (P1 ^ (m + 1))⁻¹) :=
    ACEquiv.step (ACStep.conj₂ R (wW m) (P1 ^ (m + 1)))
  rw [twistWord_eq]
  exact h1.trans h2

/-- `H_m = θ⁻¹ ρ_m θ` -/
def H (m : ℕ) : MulAut F2 := theta⁻¹ * rho m * theta

theorem H_mem (m : ℕ) : H m ∈ stab (rW, sW m) := by
  have h : rho m ∈ stab (act theta (rW, sW m)) := by
    rw [stab_eq_of_equiv (chain m)]
    exact rho_mem m
  exact (mem_stab_act (rW, sW m) theta (rho m)).mp h

theorem matOf_theta : matOf theta = (-1, -4, -1, -3) := by decide
theorem matOf_theta_inv : matOf theta⁻¹ = (3, -4, -1, 1) := by decide
theorem matOf_theta0 : matOf theta0 = (-5, 2, -7, 3) := by decide
theorem matOf_theta0_inv : matOf theta0⁻¹ = (-3, 2, -7, 5) := by decide

theorem matOf_rho (m : ℕ) : matOf (rho m) = (-6, 5, -7, 6) := by
  rw [rho, matOf_twist_hidden theta0 (2 * m + 1) ((m : ℤ) + 1) m (by push_cast; ring)]
  rw [show (m : ℤ) - ((m : ℤ) + 1) = -1 by ring, matOf_theta0, matOf_theta0_inv]
  decide

/-- **Theorem W (Lean), every `m`**: `W_m ~AC H_m(W_m)` and `μ(H_m) = [[-1,-13],[0,1]]` -/
theorem W_escape (m : ℕ) : H m ∈ stab (rW, sW m) ∧ matOf (H m) = (-1, -13, 0, 1) := by
  refine ⟨H_mem m, ?_⟩
  rw [H, matOf_mul, matOf_mul, matOf_theta_inv, matOf_rho, matOf_theta]
  decide

/-! ### `Ŝ(W_m)` is infinite for every `m` -/

/-- frame of `rW`: `θ⁻¹(x³y²) = rW` -/
theorem thetaInv_R : theta⁻¹ (gx ^ 3 * gy ^ 2) = 1 * rW * 1⁻¹ := by decide

/-- hidden reflection of the T(2,3) relator `rW` -/
def h1 : MulAut F2 := theta⁻¹ * betaN 3 * theta⁻¹⁻¹

theorem h1_mem (m : ℕ) : h1 ∈ stab (rW, sW m) :=
  hidden_mem_stab theta⁻¹ 3 rW 1 (@G1@) (sW m) (Or.inl thetaInv_R) (Or.inr (by decide))

theorem matOf_h1 : matOf h1 = (2, 3, -1, -2) := by decide

/-- `x ↔ y` -/
def swapAut : MulAut F2 := autOf gy gx gy gx (by decide) (by decide) (by decide) (by decide)

theorem matOf_swap : matOf swapAut = (0, 1, 1, 0) := by decide
theorem matOf_swap_inv : matOf swapAut⁻¹ = (0, 1, 1, 0) := by decide

/-- hidden reflection of the T(2, 2m+1) relator `sW m` -/
def h2 (m : ℕ) : MulAut F2 := twistAut swapAut ((m : ℤ) + 1) * betaN (2 * m + 1) * (twistAut swapAut ((m : ℤ) + 1))⁻¹

theorem sW_conj (m : ℕ) : twistWord swapAut m ((m : ℤ) + 1) = gx⁻¹ * sW m * gx⁻¹⁻¹ := by
  simp only [twistWord, swapAut, autOf_apply, endo_x, endo_y, sW]
  rw [show ((m : ℤ) + 1) = ((m + 1 : ℕ) : ℤ) by push_cast; ring, zpow_natCast, zpow_natCast]
  group

theorem h2_mem (m : ℕ) : h2 m ∈ stab (rW, sW m) := by
  have h := twist_hidden_mem_stab swapAut (2 * m + 1) m ((m : ℤ) + 1) (by push_cast; ring) rW
  rw [sW_conj] at h
  rw [stab_eq_of_equiv (ACEquiv.step (ACStep.conj₂ rW (sW m) gx⁻¹))]
  exact h

theorem matOf_h2 (m : ℕ) : matOf (h2 m) = (-1, 0, 1, 1) := by
  rw [h2, matOf_twist_hidden swapAut (2 * m + 1) m ((m : ℤ) + 1) (by push_cast; ring)]
  rw [show ((m : ℤ) + 1) - (m : ℤ) = 1 by ring, matOf_swap, matOf_swap_inv]
  decide

/-- `σ₁ = H_m (h₁ h₂ h₁)`, matrix `(1, -10, 0, 1)` for every `m` -/
def sigma1 (m : ℕ) : MulAut F2 := H m * (h1 * h2 m * h1)

theorem sigma1_mem (m : ℕ) : sigma1 m ∈ stab (rW, sW m) :=
  Subgroup.mul_mem _ (H_mem m) (Subgroup.mul_mem _ (Subgroup.mul_mem _ (h1_mem m) (h2_mem m)) (h1_mem m))

theorem matOf_sigma1 (m : ℕ) : matOf (sigma1 m) = (1, -10, 0, 1) := by
  rw [sigma1, matOf_mul, matOf_mul, matOf_mul, (W_escape m).2, matOf_h1, matOf_h2]
  decide

theorem unip_pow (σ : MulAut F2) (c : ℤ) (h : matOf σ = (1, c, 0, 1)) (k : ℕ) :
    matOf (σ ^ k) = (1, c * (k : ℤ), 0, 1) := by
  induction k with
  | zero => simpa using matOf_one
  | succ k ih =>
    rw [pow_succ, matOf_mul, ih, h]
    simp only [mm, Prod.mk.injEq]
    push_cast
    refine ⟨?_, ?_, ?_, ?_⟩ <;> first | trivial | ring

theorem unip_inj (c : ℤ) (hc : c ≠ 0) :
    Function.Injective (fun k : ℕ => ((1, c * (k : ℤ), 0, 1) : M2Z)) := by
  intro k l hkl
  simp only [Prod.mk.injEq] at hkl
  have h2 := hkl.2.1
  have : (k : ℤ) = l := mul_left_cancel₀ hc h2
  exact_mod_cast this

/-- **`Ŝ(W_m)` is infinite for every `m`** -/
theorem stabW_matrices_infinite (m : ℕ) :
    Set.Infinite {M : M2Z | ∃ σ ∈ stab (rW, sW m), matOf σ = M} := by
  refine Set.infinite_of_injective_forall_mem (unip_inj (-10) (by decide)) ?_
  intro k
  exact ⟨sigma1 m ^ k, Subgroup.pow_mem _ (sigma1_mem m) k, unip_pow (sigma1 m) (-10) (matOf_sigma1 m) k⟩

end ACResearch.Round29.FamilyW

#print axioms ACResearch.Round29.FamilyW.W_escape
#print axioms ACResearch.Round29.FamilyW.stabW_matrices_infinite
#print axioms ACResearch.Round29.FamilyW.key_identity
'''

if __name__ == '__main__':
    main()
