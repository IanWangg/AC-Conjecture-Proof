#!/usr/bin/env python3
"""Round 39, track collapse: write lean/ACResearch/Round39/CollapseW2SL2.lean, the k = 5 and k = 6 analogues of
Round 38's ACResearch.Round38.UniformW2SL2 (k = 3), from the representations of certificates/round39_collapse_w2m_sl2.txt.
Usage: python3 experiments/round39_collapse_w2lean.py OUT.lean
"""
import sys

DATA = [  # k, p, A, B, n = ord B   (A, B row-major; from round39_collapse_w2sl2.c, REP lines p = 83 and p = 113)
    (5, 83, (1, 36, 11, 65), (0, 82, 1, 7), 42),
    (6, 113, (1, 16, 90, 85), (0, 112, 1, 104), 14),
]


def mul(x, y, p):
    return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
            (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)


def inv(x, p):
    return (x[3], -x[1] % p, -x[2] % p, x[0])


def mat(x):
    return f'!![{x[0]}, {x[1]}; {x[2]}, {x[3]}]'


def section(k, p, A, B, n):
    Ai, Bi = inv(A, p), inv(B, p)
    assert mul(A, Ai, p) == (1, 0, 0, 1) and mul(B, Bi, p) == (1, 0, 0, 1)
    c = 30 % n
    M = f'M{p}'
    return f'''
namespace K{k}

abbrev {M} := Matrix (Fin 2) (Fin 2) (ZMod {p})

def Am : {M} := {mat(A)}
def Ai : {M} := {mat(Ai)}
def Bm : {M} := {mat(B)}
def Bi : {M} := {mat(Bi)}

theorem hA1 : Am * Ai = 1 := by decide
theorem hA2 : Ai * Am = 1 := by decide
theorem hB1 : Bm * Bi = 1 := by decide
theorem hB2 : Bi * Bm = 1 := by decide

def uA : {M}ˣ := ⟨Am, Ai, hA1, hA2⟩
def uB : {M}ˣ := ⟨Bm, Bi, hB1, hB2⟩

@[simp] theorem val_uA : (uA : {M}) = Am := rfl
@[simp] theorem val_uB : (uB : {M}) = Bm := rfl
@[simp] theorem val_uA_inv : ((uA⁻¹ : {M}ˣ) : {M}) = Ai := rfl
@[simp] theorem val_uB_inv : ((uB⁻¹ : {M}ˣ) : {M}) = Bi := rfl

theorem val_inv_pow (u : {M}ˣ) (n : ℕ) : (((u ^ n)⁻¹ : {M}ˣ) : {M}) = ((u⁻¹ : {M}ˣ) : {M}) ^ n := by
  rw [← inv_pow, Units.val_pow_eq_pow_val]

/-- the representation `x ↦ A`, `y ↦ B` into `SL(2, {p})` (as units of the matrix ring; `det A = det B = 1`) -/
def ρ : F2 →* {M}ˣ := FreeGroup.lift (fun i => if i = 0 then uA else uB)

@[simp] theorem ρ_gx : ρ gx = uA := by simp [ρ, gx]
@[simp] theorem ρ_gy : ρ gy = uB := by simp [ρ, gy]

theorem det_A : Matrix.det Am = 1 := by decide +kernel
theorem det_B : Matrix.det Bm = 1 := by decide +kernel

theorem ρ_W2 : ρ (W2 {k}) = 1 := by
  apply Units.ext
  simp only [W2, map_mul, map_inv, map_pow, ρ_gx, ρ_gy, Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow,
    val_uA, val_uB, val_uA_inv, val_uB_inv, Units.val_one]
  decide +kernel

theorem uB_{n} : uB ^ {n} = 1 := by
  apply Units.ext
  rw [Units.val_pow_eq_pow_val, val_uB, Units.val_one]
  decide +kernel

theorem uB_zpow (m : ℤ) : uB ^ m = uB ^ (m % {n}).toNat := by
  have h0 : 0 ≤ m % {n} := Int.emod_nonneg m (by norm_num)
  have h1 : ((m % {n}).toNat : ℤ) = m % {n} := Int.toNat_of_nonneg h0
  calc uB ^ m = uB ^ (m % {n} + {n} * (m / {n})) := by congr 1; omega
    _ = uB ^ (m % {n}) * (uB ^ ({n} : ℤ)) ^ (m / {n}) := by rw [zpow_add, zpow_mul]
    _ = uB ^ (m % {n}) := by rw [show uB ^ ({n} : ℤ) = 1 by rw [zpow_ofNat, uB_{n}], one_zpow, mul_one]
    _ = uB ^ (((m % {n}).toNat : ℕ) : ℤ) := by rw [h1]
    _ = uB ^ (m % {n}).toNat := zpow_natCast _ _

/-- the matrix of `P(m,+)` for `m ≡ r (mod {n})` -/
def matP (r : ℕ) : {M} := Am ^ {k} * Bm * Ai * Bm ^ r * Ai ^ {k} * Bm

/-- the matrix of `P(m,+)⁻¹` for `m ≡ r (mod {n})` -/
def matPi (r : ℕ) : {M} := Bi * Am ^ {k} * Bi ^ r * Am * Bi * Ai ^ {k}

theorem ρ_P (m : ℤ) : ((ρ (P {k} m 1) : {M}ˣ) : {M}) = matP (m % {n}).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, Units.val_mul,
    Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uB, val_uA_inv, matP]

theorem ρ_P_inv (m : ℤ) : (((ρ (P {k} m 1))⁻¹ : {M}ˣ) : {M}) = matPi (m % {n}).toNat := by
  simp only [P, map_mul, map_inv, map_pow, map_zpow, ρ_gx, ρ_gy, zpow_one, uB_zpow m, mul_inv_rev, inv_inv,
    Units.val_mul, Units.val_pow_eq_pow_val, val_inv_pow, val_uA, val_uA_inv, val_uB_inv, matPi, mul_assoc]

/-- the finite check: for every residue `r` mod {n}, the traces differ (`30 ≡ {c} mod {n}`) -/
theorem trace_check : ∀ r : ℕ, r < {n} →
    Matrix.trace (matP r) ≠ Matrix.trace (matP ((r + {c}) % {n})) ∧
      Matrix.trace (matP r) ≠ Matrix.trace (matPi ((r + {c}) % {n})) := by
  decide +kernel

theorem mem_ker (x : F2) (h : x ∈ Subgroup.normalClosure ({{W2 {k}}} : Set F2)) : ρ x = 1 := by
  have hle : Subgroup.normalClosure ({{W2 {k}}} : Set F2) ≤ ρ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    exact ρ_W2
  exact hle h

theorem trace_conj (a b : {M}ˣ) : Matrix.trace ((a * b * a⁻¹ : {M}ˣ) : {M}) = Matrix.trace (b : {M}) := by
  rw [Units.val_mul, Units.val_mul, Matrix.trace_mul_cycle, Units.inv_mul, one_mul]

/-- **In `G_{k}`, `P(m,+)` is conjugate neither to `P(m+30,+)` nor to its inverse, for every `m ∈ ℤ`.** -/
theorem sep_P30 (m : ℤ) (g : F2) :
    g * P {k} m 1 * g⁻¹ * (P {k} (m + 30) 1)⁻¹ ∉ Subgroup.normalClosure ({{W2 {k}}} : Set F2) ∧
      g * P {k} m 1 * g⁻¹ * P {k} (m + 30) 1 ∉ Subgroup.normalClosure ({{W2 {k}}} : Set F2) := by
  obtain ⟨c1, c2⟩ := trace_check (m % {n}).toNat (by omega)
  have hr : ((m + 30) % {n}).toNat = ((m % {n}).toNat + {c}) % {n} := by omega
  constructor
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv, map_inv] at h1
    have h2 : ρ (P {k} (m + 30) 1) = ρ g * ρ (P {k} m 1) * (ρ g)⁻¹ := (mul_inv_eq_one.mp h1).symm
    apply c1
    have h3 := congrArg (fun u : {M}ˣ => Matrix.trace (u : {M})) h2
    simp only [trace_conj] at h3
    rw [ρ_P, ρ_P, hr] at h3
    exact h3.symm
  · intro h
    have h1 := mem_ker _ h
    rw [map_mul, map_mul, map_mul, map_inv] at h1
    have h2 : (ρ (P {k} (m + 30) 1))⁻¹ = ρ g * ρ (P {k} m 1) * (ρ g)⁻¹ := (mul_eq_one_iff_eq_inv.mp h1).symm
    apply c2
    have h3 := congrArg (fun u : {M}ˣ => Matrix.trace (u : {M})) h2
    simp only [trace_conj] at h3
    rw [ρ_P_inv, ρ_P, hr] at h3
    exact h3.symm

/-- the sign `−` as well: `P(m,−)` is conjugate neither to `P(m+30,−)` nor to its inverse in `G_{k}` -/
theorem sep_P30_minus (m : ℤ) (g : F2) :
    g * P {k} m (-1) * g⁻¹ * (P {k} (m + 30) (-1))⁻¹ ∉ Subgroup.normalClosure ({{W2 {k}}} : Set F2) ∧
      g * P {k} m (-1) * g⁻¹ * P {k} (m + 30) (-1) ∉ Subgroup.normalClosure ({{W2 {k}}} : Set F2) := by
  obtain ⟨a, ha⟩ := P_conj {k} (m - 3)
  obtain ⟨b, hb⟩ := P_conj {k} (m - 3 + 30)
  have e1 : m - 3 + 3 = m := by ring
  have e2 : m - 3 + 30 + 3 = m + 30 := by ring
  rw [e1] at ha
  rw [e2] at hb
  obtain ⟨s1, s2⟩ := sep_P30 (m - 3) (b * g * a⁻¹)
  set N := Subgroup.normalClosure ({{W2 {k}}} : Set F2)
  have hN : N.Normal := Subgroup.normalClosure_normal
  set p := P {k} (m - 3) 1
  set p' := P {k} (m - 3 + 30) 1
  set q := P {k} m (-1)
  set q' := P {k} (m + 30) (-1)
  constructor
  · intro h
    apply s1
    have key : b * g * a⁻¹ * p * (b * g * a⁻¹)⁻¹ * p'⁻¹ =
        ((b * g * a⁻¹) * (a * q * a⁻¹ * p⁻¹)⁻¹ * (b * g * a⁻¹)⁻¹) * (b * (g * q * g⁻¹ * q'⁻¹) * b⁻¹) *
          (b * q' * b⁻¹ * p'⁻¹) := by group
    rw [key]
    exact N.mul_mem (N.mul_mem (hN.conj_mem _ (N.inv_mem ha) _) (hN.conj_mem _ h _)) hb
  · intro h
    apply s2
    have key : b * g * a⁻¹ * p * (b * g * a⁻¹)⁻¹ * p' =
        ((b * g * a⁻¹) * (a * q * a⁻¹ * p⁻¹)⁻¹ * (b * g * a⁻¹)⁻¹) * (b * (g * q * g⁻¹ * q') * b⁻¹) *
          (p'⁻¹ * (b * q' * b⁻¹ * p'⁻¹)⁻¹ * p'⁻¹⁻¹) := by group
    rw [key]
    exact N.mul_mem (N.mul_mem (hN.conj_mem _ (N.inv_mem ha) _) (hN.conj_mem _ h _))
      (hN.conj_mem _ (N.inv_mem hb) _)

end K{k}
'''


def main():
    out = sys.argv[1]
    head = '''import ACResearch.Round38.UniformW2Conj

/-!
# Round 39, track collapse: `P(m,±)` and `P(m+30,±)` are not conjugate in `G_5` and `G_6`, for every `m` (Lean)

Report: `research/round-39-collapse.md` §4.2.

`G_k = ⟨x, y | W2_k⟩`, `W2_k = x^k y x⁻¹ y⁻³ x y x^{-k} y²`, `P(m, ε) = x^k y^ε x⁻¹ y^m x^{-k} y^ε` (Round 38).
Round 38 proved the separation of `P(m,+)` from `P(m+30,+)^{±1}` for every `m` at `k = 3`
(`ACResearch.Round38.UniformW2SL2`), and at `k = 5`, `6` only outside the classes `m ≡ 1419 (mod 2871)` and
`m ≡ 15 (mod 63)` (computed).  Those classes are exactly `2m + 33 ≡ 0` modulo the odd orders of `y` used there.
Here one representation with `y` of **even** order closes each `k` for every `m`:
- `k = 5`: `x ↦ (1 36; 11 65)`, `y ↦ (0 82; 1 7)` in `SL(2, 83)`, `ord y = 42`;
- `k = 6`: `x ↦ (1 16; 90 85)`, `y ↦ (0 112; 1 104)` in `SL(2, 113)`, `ord y = 14`.
Both were found by `experiments/round39_collapse_w2sl2.c`; the coordinator-format certificate is
`certificates/round39_collapse_w2m_sl2.txt` (56 MAT lines).  The proofs are those of Round 38's `sep_P30` and
`sep_P30_minus` with the numbers changed: finite trace checks by `decide +kernel`, trace invariance by
`Matrix.trace_mul_cycle`, and `P_conj` (`P(m,−) ~ P(m−3,+)`) for the sign `−`.

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round39.CollapseW2SL2

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round38.UniformW2Conj
'''
    body = ''.join(section(*d) for d in DATA)
    tail = '\nend ACResearch.Round39.CollapseW2SL2\n\n'
    for d in DATA:
        k = d[0]
        tail += f'#print axioms ACResearch.Round39.CollapseW2SL2.K{k}.sep_P30\n'
        tail += f'#print axioms ACResearch.Round39.CollapseW2SL2.K{k}.sep_P30_minus\n'
    open(out, 'w').write(head + body + tail)
    print('wrote', out)


if __name__ == '__main__':
    main()
