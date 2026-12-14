import ACResearch.Round39.CollapseIds

/-!
# Round 41, track `kfree`: question Q76 (shape 7, `C3`/`C4`) at `K = 2` is a conjugacy

Report: `research/round-41-kfree.md` §1.  Shape 7 has relator `s7_W = zTTXttZxTTXtt` (canonical frame, `z = x^K`,
`t = y`); the roots of its components `C3` and `C4` are `q76_u = TTXttXXXTz` and `q76_v = TTXtttzzXX`
(Round 40, `experiments/round40_kfree_questions.py`, question 76).

**Main theorem** `Q76_K2_conj : QC (toF2 2 s7_W) (toF2 2 q76_u) (toF2 2 q76_v)`: at `K = 2`, `u` is conjugate to `v⁻¹`
modulo `W`, by one application of the relator:

  `u = x⁻² · W · x² · (g v⁻¹ g⁻¹)`,  `g = x⁻² y x²`  (an identity in `F₂`, checked by `group`).

This is a collapse at `K = 2` only (the case of Q76 has `K = 5`, where the two classes are separated); it is not an
elimination.  Axioms: see the `#print axioms` lines at the end.
-/

namespace ACResearch.Round41.KFreeQ76

open ACResearch.Round24.Chirality ACResearch.Round38.UniformLocal ACResearch.Round39.CollapseIds

/-- the shape-7 relator `zTTXttZxTTXtt` -/
def s7_W : List Ltr := [.z, .T, .T, .X, .t, .t, .Z, .x, .T, .T, .X, .t, .t]
/-- root of the shape-7 component `C3` (`TTXttXXXTz`) -/
def q76_u : List Ltr := [.T, .T, .X, .t, .t, .X, .X, .X, .T, .z]
/-- root of the shape-7 component `C4` (`TTXtttzzXX`) -/
def q76_v : List Ltr := [.T, .T, .X, .t, .t, .t, .z, .z, .X, .X]

/-- the free-group identity behind the conjugacy (one relator application) -/
theorem q76_K2_id : toF2 2 q76_u =
    (gx⁻¹ * gx⁻¹) * toF2 2 s7_W * (gx⁻¹ * gx⁻¹)⁻¹ *
      ((gx⁻¹ * gx⁻¹ * gy * gx * gx) * (toF2 2 q76_v)⁻¹ * (gx⁻¹ * gx⁻¹ * gy * gx * gx)⁻¹) := by
  apply mul_inv_eq_one.mp
  simp only [toF2, ltrF2, q76_u, q76_v, s7_W]
  group

/-- **Q76 at `K = 2`**: the roots of `C3` and `C4` are conjugate (`u ~ v⁻¹`) in `G₂ = ⟨x, y | W₂⟩` -/
theorem Q76_K2_conj : QC (toF2 2 s7_W) (toF2 2 q76_u) (toF2 2 q76_v) := QC_pm q76_K2_id

/-- the explicit conjugator: `g u g⁻¹ v = h W h⁻¹` with `g = x⁻² y⁻¹ x²`, `h = x⁻² y⁻¹` -/
theorem Q76_K2_explicit :
    (gx⁻¹ * gx⁻¹ * gy⁻¹ * gx * gx) * toF2 2 q76_u * (gx⁻¹ * gx⁻¹ * gy⁻¹ * gx * gx)⁻¹ * toF2 2 q76_v =
      (gx⁻¹ * gx⁻¹ * gy⁻¹) * toF2 2 s7_W * (gx⁻¹ * gx⁻¹ * gy⁻¹)⁻¹ := by
  apply mul_inv_eq_one.mp
  simp only [toF2, ltrF2, q76_u, q76_v, s7_W]
  group

end ACResearch.Round41.KFreeQ76

#print axioms ACResearch.Round41.KFreeQ76.Q76_K2_conj
#print axioms ACResearch.Round41.KFreeQ76.Q76_K2_explicit
