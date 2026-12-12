import Mathlib.GroupTheory.FreeGroup.Basic

/-! Shared definitions for Andrews–Curtis research formalizations. -/

namespace ACResearch

/-- An `n`-tuple of relators in the free group on `Fin n`. -/
abbrev Relators (n : ℕ) := Fin n → FreeGroup (Fin n)

end ACResearch
