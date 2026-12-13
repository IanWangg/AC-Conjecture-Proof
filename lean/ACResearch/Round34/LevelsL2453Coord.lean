import ACResearch.Round26.QnUniformCert

set_option maxRecDepth 100000

/-!
# Round 34 (levels track): AK(3) is AC-equivalent in F₂ to the Baumslag–Gersten coordinate pair of L24_53

`AK(3) ~AC (v', u')` with `u' = XYxYXyxyy` (a Baumslag–Gersten relator) and `v' = XYxxyXXYXyxy`.
The moves are `certificates/round34_levels_L2453_ak3_to_bgcoord.json` (also accepted by
`experiments/round24_coordinator_acverify.py`): the 45 primitives of `Round27.CokernelAutCert.moves_swap`
(AK(3) → swap(AK(3))) followed by the swap image of the path extracted by
`experiments/round34_levels_pathcert.py` from AK(3)'s exhausted cap-24 component (a JSON `mul` with sign −1
becomes `inv j; mul i j; inv j`).  Checked by the Round 24 checker by kernel evaluation (`decide`);
no `native_decide`, no `sorry`.

This is the AC half of the level-3 closure of the L24_53 tower (`research/round-34-levels.md`, Theorem 4.1);
the cyclicity of `⟨x, y | u', R³⟩` is not formalised here.
-/

namespace ACResearch.Round34.LevelsL2453Coord

open ACResearch.Round24 ACResearch.Round24.Cert ACResearch.Round26

/-- `(v', u') = (XYxxyXXYXyxy, XYxYXyxyy)`. -/
def tgt : Fin 2 → Word := ![[X, Y, x, x, y, X, X, Y, X, y, x, y], [X, Y, x, Y, X, y, x, y, y]]

def moves : List Move := [
  .inv 1, .mul 0 1, .conj 0 [X], .mul 0 1, .conj 0 [X], .conj 0 [X], .conj 0 [y], .conj 0 [y],
  .conj 1 [Y], .mul 0 1, .conj 0 [y], .conj 0 [X], .conj 0 [Y], .conj 0 [X], .conj 0 [y], .conj 0 [x],
  .conj 0 [Y], .mul 0 1, .conj 0 [y], .conj 0 [X], .conj 0 [Y], .conj 0 [X], .conj 0 [y], .conj 0 [x],
  .conj 0 [Y], .mul 0 1, .conj 0 [y], .conj 0 [X], .conj 0 [Y], .conj 0 [x], .conj 0 [x], .conj 0 [Y],
  .conj 1 [X], .mul 0 1, .conj 0 [x], .conj 0 [y], .conj 0 [X], .conj 1 [x], .conj 1 [y], .mul 0 1,
  .conj 0 [X], .conj 0 [Y], .conj 0 [x], .conj 0 [x], .conj 0 [x], .inv 0, .conj 0 [y, X, X, X, X],
  .inv 1, .conj 1 [X, Y, X], .inv 1, .mul 0 1, .inv 1, .conj 0 [X, X, X, X, y, y], .inv 0, .mul 1 0,
  .inv 0, .inv 1, .conj 1 [X, X, X, y, X, Y, x, y, x, y], .inv 1, .mul 0 1, .inv 1, .conj 1 [x, y],
  .conj 0 [y, x, y], .inv 0, .mul 1 0, .inv 0, .conj 0 [X, y, X, Y, x],
  .conj 1 [y, X, X, X, y, X, Y, x], .mul 0 1, .conj 1 [X, Y, x, Y, x], .conj 0 [Y, x, y, X, y, x, Y],
  .mul 1 0, .inv 1, .conj 1 [X, y, x, y, x, Y, x, Y, x, Y, X, y], .inv 0, .inv 0, .mul 1 0, .inv 0,
  .inv 1, .conj 1 [y, x, Y, x, Y, x, Y, X, y], .conj 0 [X, y], .mul 1 0,
  .conj 0 [y, y, x, Y, x, Y, x, Y], .conj 1 [Y, x], .inv 1, .mul 0 1, .inv 1, .inv 1,
  .conj 1 [X, y, X, y, X, Y], .inv 0, .conj 0 [Y, X], .inv 0, .mul 1 0, .inv 0,
  .conj 0 [Y, x, Y, x, Y, x, y, X], .inv 1, .conj 1 [Y, Y, x, Y, x, y, X], .inv 1, .mul 0 1, .inv 1,
  .conj 0 [x, Y, x, Y, x, y, X, X, y, X, y, X], .mul 1 0,
  .conj 1 [y, X, X, X, y, X, Y, x, Y, x, y, X, y, X], .conj 0 [X, X, y, X, y], .mul 1 0, .inv 0,
  .conj 0 [Y, x, Y, x, x], .inv 1, .conj 1 [x, Y, x, Y, X, y, X, y, X, Y, x, Y, x, x], .mul 0 1,
  .conj 0 [x, x, x, Y, X, y, X, y, X], .conj 1 [x, Y, X, y, x], .inv 1, .mul 0 1, .inv 1,
  .conj 1 [x, x, Y], .conj 0 [x, x, Y, X, X, y, x, Y, x, Y], .inv 0, .mul 1 0, .inv 0,
  .conj 1 [y, X, Y, x, x, x, Y, X, y], .conj 0 [Y, X, Y, x, y], .inv 0, .mul 1 0, .inv 0, .inv 1,
  .conj 1 [Y, Y, X, Y, x, y, x, x, Y, X, X, y, x]
]

theorem check_ok : check QnUniformCert.ak3 tgt moves = true := by decide

theorem acEquiv_bgcoord : ACEquiv (decode QnUniformCert.ak3) (decode tgt) :=
  check_sound check_ok

end ACResearch.Round34.LevelsL2453Coord

#print axioms ACResearch.Round34.LevelsL2453Coord.acEquiv_bgcoord
