#!/usr/bin/env python3
"""Round 37, track census: generate lean/ACResearch/Round37/CensusC2.lean (C2 is non-trivial, kernel-checked) from
certificates/round37_census_C2_3D4_2.txt.  Permutations become binary lookup trees (logarithmic kernel evaluation).
usage: python3 -B experiments/round37_census_genlean.py lean/ACResearch/Round37/CensusC2.lean
check: cd lean && lake env lean ACResearch/Round37/CensusC2.lean   (about 30 s; prints the axioms of C2_nontrivial)
"""
import sys
cert = '/home/user/ac-conjecture-proof/certificates/round37_census_C2_3D4_2.txt'
P = {}
for line in open(cert):
    if line.startswith('#') or not line.strip(): continue
    t = line.split(); P[t[0]] = [int(v) - 1 for v in t[1:]]
X, Y = P['X'], P['Y']
n = len(X)
def inv(p):
    r = [0]*len(p)
    for i, a in enumerate(p): r[a] = i
    return r
Xi, Yi = inv(X), inv(Y)
def tree(vals, depth):
    # LSB-first binary tree over indices 0..2^depth-1
    def build(idxs, d):
        if d == 0:
            return f'.lf {vals[idxs[0]] if idxs[0] < len(vals) else 0}'
        ev = [i for i in idxs if (i >> (depth - d)) % 2 == 0]
        od = [i for i in idxs if (i >> (depth - d)) % 2 == 1]
        return f'.nd ({build(ev, d-1)}) ({build(od, d-1)})'
    return build(list(range(2**depth)), depth)
D = 10
# Mathlib: (f * g) i = f (g i).  GAP: i^(p*q) = (i^p)^q.  g |-> (GAP perm)^-1 is a homomorphism into Mathlib's Perm,
# so the image of x is the permutation i |-> i^(X^-1): toFun = Xi, invFun = X.
out = []
out.append('''import Mathlib.GroupTheory.Perm.Basic
import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.Algebra.Group.Subgroup.Basic

/-!
# Round 37, track census: the census class C2 = (x⁵yx⁻²y, xy⁷xy⁻⁶) is non-trivial

An explicit homomorphism `F₂ → Sym(819)` kills both relators of C2 and sends `x` to a non-identity permutation, so
the normal closure of the relators is a proper subgroup of `F₂` (the presented group is non-trivial).  The
permutations are those of `certificates/round37_census_C2_3D4_2.txt` (images of `x`, `y` generate a group isomorphic
to Steinberg's triality group ³D₄(2) of order 211341312, by GAP and sympy; that identification is not needed here).
GAP composes left to right, Mathlib right to left, so `x` is sent to the permutation `i ↦ i^(X⁻¹)`.
Permutations are stored as binary lookup trees so that kernel evaluation is logarithmic per point.
No `sorry`, no `native_decide`: every finite check is `decide +kernel`.
-/

namespace ACResearch.Round37.CensusC2

/-- binary lookup tree on the bits of the index, least significant bit first -/
inductive BT where
  | lf : Nat → BT
  | nd : BT → BT → BT

/-- lookup of index `i` -/
def BT.get : BT → Nat → Nat
  | .lf v, _ => v
  | .nd l r, i => if i % 2 = 0 then l.get (i / 2) else r.get (i / 2)
''')
for name, vals in (('tXi', Xi), ('tX', X), ('tYi', Yi), ('tY', Y)):
    out.append(f'def {name} : BT := {tree(vals, D)}\n')
out.append('''
def fXi (i : Fin 819) : Fin 819 := ⟨tXi.get i.val % 819, Nat.mod_lt _ (by decide)⟩
def fX (i : Fin 819) : Fin 819 := ⟨tX.get i.val % 819, Nat.mod_lt _ (by decide)⟩
def fYi (i : Fin 819) : Fin 819 := ⟨tYi.get i.val % 819, Nat.mod_lt _ (by decide)⟩
def fY (i : Fin 819) : Fin 819 := ⟨tY.get i.val % 819, Nat.mod_lt _ (by decide)⟩

theorem fX_fXi : ∀ i : Fin 819, fX (fXi i) = i := by decide +kernel
theorem fXi_fX : ∀ i : Fin 819, fXi (fX i) = i := by decide +kernel
theorem fY_fYi : ∀ i : Fin 819, fY (fYi i) = i := by decide +kernel
theorem fYi_fY : ∀ i : Fin 819, fYi (fY i) = i := by decide +kernel

/-- image of `x`: `i ↦ i^(X⁻¹)` in GAP's notation -/
def xP : Equiv.Perm (Fin 819) := ⟨fXi, fX, fun i => fX_fXi i, fun i => fXi_fX i⟩
/-- image of `y`: `i ↦ i^(Y⁻¹)` in GAP's notation -/
def yP : Equiv.Perm (Fin 819) := ⟨fYi, fY, fun i => fY_fYi i, fun i => fYi_fY i⟩

theorem xP_inv_apply (i : Fin 819) : xP⁻¹ i = fX i := rfl
theorem yP_inv_apply (i : Fin 819) : yP⁻¹ i = fY i := rfl
theorem xP_apply (i : Fin 819) : xP i = fXi i := rfl
theorem yP_apply (i : Fin 819) : yP i = fYi i := rfl

/-- first relator `x⁵ y x⁻² y`, pointwise -/
theorem rel1_pt : ∀ i : Fin 819, fXi (fXi (fXi (fXi (fXi (fYi (fX (fX (fYi i)))))))) = i := by decide +kernel
/-- second relator `x y⁷ x y⁻⁶`, pointwise -/
theorem rel2_pt : ∀ i : Fin 819,
    fXi (fYi (fYi (fYi (fYi (fYi (fYi (fYi (fXi (fY (fY (fY (fY (fY (fY i)))))))))))))) = i := by decide +kernel
theorem xP_ne_one_pt : fXi 0 ≠ 0 := by decide +kernel

abbrev F2 := FreeGroup (Fin 2)
def gx : F2 := FreeGroup.of 0
def gy : F2 := FreeGroup.of 1
/-- the relators of C2 -/
def relA : F2 := gx ^ 5 * gy * gx⁻¹ * gx⁻¹ * gy
def relB : F2 := gx * gy ^ 7 * gx * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹ * gy⁻¹
abbrev NC2 : Subgroup F2 := Subgroup.normalClosure ({relA, relB} : Set F2)

def psi : F2 →* Equiv.Perm (Fin 819) := FreeGroup.lift (fun i => if i = 0 then xP else yP)
theorem psi_x : psi gx = xP := by simp [psi, gx]
theorem psi_y : psi gy = yP := by simp [psi, gy]

theorem relA_ker : relA ∈ psi.ker := by
  rw [MonoidHom.mem_ker]
  simp only [relA, map_mul, map_pow, map_inv, psi_x, psi_y]
  ext i
  simp only [Equiv.Perm.mul_apply, pow_succ, pow_zero, one_mul, xP_inv_apply, xP_apply, yP_apply, Equiv.Perm.one_apply]
  exact congrArg Fin.val (rel1_pt i)

theorem relB_ker : relB ∈ psi.ker := by
  rw [MonoidHom.mem_ker]
  simp only [relB, map_mul, map_pow, map_inv, psi_x, psi_y]
  ext i
  simp only [Equiv.Perm.mul_apply, pow_succ, pow_zero, one_mul, yP_inv_apply, xP_apply, yP_apply, Equiv.Perm.one_apply]
  exact congrArg Fin.val (rel2_pt i)

/-- **C2 is non-trivial**: the normal closure of `{x⁵yx⁻²y, xy⁷xy⁻⁶}` is a proper subgroup of `F₂`. -/
theorem C2_nontrivial : NC2 ≠ ⊤ := by
  have hle : NC2 ≤ psi.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    rcases hz with rfl | hz
    · exact relA_ker
    · rw [Set.mem_singleton_iff] at hz; rw [hz]; exact relB_ker
  intro htop
  have h : gx ∈ psi.ker := hle (htop ▸ Subgroup.mem_top gx)
  rw [MonoidHom.mem_ker, psi_x] at h
  exact xP_ne_one_pt (by rw [← xP_apply, h]; rfl)

end ACResearch.Round37.CensusC2

#print axioms ACResearch.Round37.CensusC2.C2_nontrivial
''')
open(sys.argv[1], 'w').write('\n'.join(out))
