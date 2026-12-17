import Mathlib

/-!
# Round 55, track en: solvable and permutation separations of SL(2)-blind decisive pairs; G-bar_{W₁} (research/round-55-en.md)

Setting as in `ACResearch.Round54.EnPerm`: `(W, t)` lies in `Fam(W, [s])` iff `t * (c * s ^ e * c⁻¹)⁻¹ ∈ normalClosure {W}`
for some `c` and `e = ±1` (Round 30 Lemma D); `not_conj_of_perm` (copied verbatim, with `parse`, `letter`, `toFG`, `evalP`, `repP`, `evalP_eq`,
`nfix`, `nfix_conj`, `nfix_inv`, from `ACResearch.Round54.EnPerm`, which is not yet built, so that this file only imports
Mathlib) turns an explicit permutation image into a non-membership theorem.  Permutations act on the left here (Lean composes as functions), so each generator below is the
inverse of the right-action image printed in the report (`toFun` = inverse list, `invFun` = report list).

* `not_conjAff_1`, `not_conjAff_2` (§1): two decisive candidates of `W* = x¹⁰yX⁹yxy³xy³xYXY³XY` (no irreducible
  `SL(2, ℂ)`-representation) separated by epimorphisms onto `AΓL(1, 8) = 2³ : 7 : 3` (order 168, solvable of derived length 3;
  GAP `IdGroup` = [168, 43], not `PSL(2, 7)` = [168, 42]).  Among all transitive actions of degree ≤ 10 these two candidates
  are separated only by these solvable images.
* `not_conjA7_11` (§1): the decisive candidate #11 of `W*`, the one not separated by any level-3 quotient, separated in `A₇`.
* `not_conjW2_1`, `not_conjW2_2` (§2): two decisive candidates of `W₂* = x⁸yxYXy³Xy³XY³X⁸YxYxyXyXyXy` (Cl(9, 4); the second
  relator found without irreducible `SL(2, F_p)`-points for 7 ≤ p ≤ 103), separated in `S₆` and in degree 8.
* `bezout_W1` (§3): `a · Δ_{W₁} + b · Δ_{νW₁} = 1` in `ℤ[t]` (coefficient lists, lowest degree first), so the ideal
  `(Δ_{W₁}, Δ_{νW₁})` is the unit ideal and the kernel of `G-bar_{W₁} = ⟨x, y | W₁, νW₁⟩ → ℤ` is perfect (the identification
  `H₁(ker) = ℤ[t^±]/(Δ_{W₁}, Δ_{νW₁})` is the Fox-calculus argument of the report, not formalised).
* `foxY_W1`, `foxY_nuW1`: the two Δ's are the Fox derivatives `∂/∂y` of `W₁`, `νW₁` (with φ(x) = 3, φ(y) = -2) times
  `(t - 1)/(t³ - 1)`, checked as the coefficient identity `(t - 1) · ∂w/∂y = t^m · Δ · (t³ - 1)` (m = -6, resp. -22).

* `propE_identity` (§4): a free-group identity showing `Ḡ_{W₁} = ⟨x, y | W₁, [W_E, x⁻⁷y³]⟩` (Proposition E).

No `sorry`, no `native_decide`.
-/

namespace ACResearch.Round55.EnSolv

/-! ## §0: infrastructure (copied from `ACResearch.Round54.EnPerm`) -/

/-- letters: 0 = x, 1 = X, 2 = y, 3 = Y -/
def parse : List Char → List (Fin 4)
  | [] => []
  | c :: w => (if c = 'x' then (0 : Fin 4) else if c = 'X' then 1 else if c = 'y' then 2 else 3) :: parse w

def letter : Fin 4 → FreeGroup (Fin 2)
  | 0 => FreeGroup.of 0
  | 1 => (FreeGroup.of 0)⁻¹
  | 2 => FreeGroup.of 1
  | 3 => (FreeGroup.of 1)⁻¹

/-- the free group element of a letter list -/
def toFG (w : List (Fin 4)) : FreeGroup (Fin 2) := (w.map letter).prod

/-- evaluation of a letter list on explicit permutations -/
def evalP {K : ℕ} (a b : Equiv.Perm (Fin K)) : List (Fin 4) → Equiv.Perm (Fin K)
  | [] => 1
  | l :: w => (match l with
      | 0 => a | 1 => a⁻¹ | 2 => b | 3 => b⁻¹) * evalP a b w

/-- the homomorphism `x ↦ a, y ↦ b` -/
def repP {K : ℕ} (a b : Equiv.Perm (Fin K)) : FreeGroup (Fin 2) →* Equiv.Perm (Fin K) :=
  FreeGroup.lift (fun i => if i = 0 then a else b)

theorem evalP_eq {K : ℕ} (a b : Equiv.Perm (Fin K)) (w : List (Fin 4)) : repP a b (toFG w) = evalP a b w := by
  induction w with
  | nil => simp [toFG, evalP]
  | cons l w ih =>
    have e1 : toFG (l :: w) = letter l * toFG w := by simp [toFG]
    rw [e1, map_mul, ih]
    simp only [evalP]
    congr 1
    fin_cases l <;> simp [letter, repP]

/-- number of fixed points -/
def nfix {K : ℕ} (g : Equiv.Perm (Fin K)) : ℕ := (Finset.univ.filter (fun i => g i = i)).card

theorem nfix_conj {K : ℕ} (c g : Equiv.Perm (Fin K)) : nfix (c * g * c⁻¹) = nfix g := by
  unfold nfix
  rw [← Fintype.card_subtype, ← Fintype.card_subtype]
  refine Fintype.card_congr (Equiv.subtypeEquiv c⁻¹ ?_)
  intro i
  simp only [Equiv.Perm.mul_apply]
  exact Equiv.Perm.eq_inv_iff_eq.symm

theorem nfix_inv {K : ℕ} (g : Equiv.Perm (Fin K)) : nfix g⁻¹ = nfix g := by
  unfold nfix
  congr 1
  apply Finset.filter_congr
  intro i _
  rw [Equiv.Perm.inv_eq_iff_eq]
  exact eq_comm

/-- **Permutation separation criterion.** -/
theorem not_conj_of_perm {K : ℕ} (a b : Equiv.Perm (Fin K)) (W s t : List (Fin 4)) (k : ℕ)
    (hW : evalP a b W = 1) (hk : nfix (evalP a b t ^ k) ≠ nfix (evalP a b s ^ k)) :
    ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
      toFG t * (c * toFG s ^ e * c⁻¹)⁻¹ ∈ Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) := by
  rintro ⟨c, e, he, hmem⟩
  have hle : Subgroup.normalClosure ({toFG W} : Set (FreeGroup (Fin 2))) ≤ (repP a b).ker := by
    apply Subgroup.normalClosure_le_normal
    intro w hw
    rw [Set.mem_singleton_iff] at hw
    subst hw
    rw [SetLike.mem_coe, MonoidHom.mem_ker, evalP_eq, hW]
  have h1 := hle hmem
  rw [MonoidHom.mem_ker, map_mul, map_inv, mul_inv_eq_one, map_mul, map_mul, map_inv, map_zpow, evalP_eq,
    evalP_eq] at h1
  apply hk
  rw [h1, conj_pow, nfix_conj]
  rcases he with he | he <;> subst he
  · rw [zpow_one]
  · rw [zpow_neg_one, inv_pow, nfix_inv]

/-! ## Four Cl(9, 0) survivors (Round 53), s = W_E = xyXYYYXYYYXyxyyy (or its mirror for the second) -/

/-! ## §1: W* and AΓL(1, 8) -/

/-- `AΓL(1, 8)` image 1 (degree 8); right-action images `x = [0,3,5,2,1,7,4,6]`, `y = [1,3,0,7,5,4,2,6]` -/
def aA1 : Equiv.Perm (Fin 8) := ⟨![0, 4, 3, 1, 6, 2, 7, 5], ![0, 3, 5, 2, 1, 7, 4, 6], by decide, by decide⟩
def bA1 : Equiv.Perm (Fin 8) := ⟨![2, 0, 6, 1, 5, 4, 7, 3], ![1, 3, 0, 7, 5, 4, 2, 6], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- decisive candidate `t = XYXYXYYXYXYYXYXYXYxyyxyxyyxyxyxyyxyxyyxY` of `W*` (node partner `s = xyXYYYXYYYXyxyyy`):
in the `AΓL(1, 8)` image `t` has 2 fixed points, `s` none. -/
theorem not_conjAff_1 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYXYYXYXYYXYXYXYxyyxyxyyxyxyxyyxyxyyxY".toList) *
      (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm aA1 bA1 _ _ _ 1 (by decide) (by decide)

/-- `AΓL(1, 8)` image 2 (degree 8); right-action images `x = [0,3,1,6,2,7,5,4]`, `y = [1,4,0,5,3,2,7,6]` -/
def aA2 : Equiv.Perm (Fin 8) := ⟨![0, 2, 4, 1, 7, 6, 3, 5], ![0, 3, 1, 6, 2, 7, 5, 4], by decide, by decide⟩
def bA2 : Equiv.Perm (Fin 8) := ⟨![2, 0, 5, 4, 1, 3, 7, 6], ![1, 4, 0, 5, 3, 2, 7, 6], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- decisive candidate `t = XYXYYXYXYYXYYXYXYYXYXYxyyxyyxyxyyxyxyyxyyxY` of `W*` -/
theorem not_conjAff_2 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYXYYXYXYYXYYXYXYYXYXYxyyxyyxyxyyxyxyyxyyxY".toList) *
      (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm aA2 bA2 _ _ _ 1 (by decide) (by decide)

/-- `A₇` image (degree 7; the second `A₇` action of the report); right-action images `x = [1,4,0,5,6,2,3]`,
`y = [1,5,6,0,2,4,3]` -/
def aA7 : Equiv.Perm (Fin 7) := ⟨![2, 0, 5, 6, 1, 3, 4], ![1, 4, 0, 5, 6, 2, 3], by decide, by decide⟩
def bA7 : Equiv.Perm (Fin 7) := ⟨![3, 0, 4, 6, 5, 1, 2], ![1, 5, 6, 0, 2, 4, 3], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- decisive candidate #11 `t = XXYXXYXYXXYXXYxyxyxxyxxyxyxY` of `W*`, the only decisive candidate of `W*` not separated by
the level-3 (solvable) quotients of the report: `t²` has no fixed point in the `A₇` image, `s²` has 4. -/
theorem not_conjA7_11 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXYXXYXYXXYXXYxyxyxxyxxyxyxY".toList) *
      (c * toFG (parse "xyXYYYXYYYXyxyyy".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxxxyXXXXXXXXXyxyyyxyyyxYXYYYXY".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm aA7 bA7 _ _ _ 2 (by decide) (by decide)

/-! ## §2: W₂* -/

/-- `S₆` image; right-action images `x = [0,1,3,4,5,2]`, `y = [2,3,4,0,5,1]` (Round 53's certificate) -/
def aS6 : Equiv.Perm (Fin 6) := ⟨![0, 1, 5, 2, 3, 4], ![0, 1, 3, 4, 5, 2], by decide, by decide⟩
def bS6 : Equiv.Perm (Fin 6) := ⟨![3, 5, 0, 1, 2, 4], ![2, 3, 4, 0, 5, 1], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- decisive candidate `t = XXyyXyyXyyXyy` of `W₂*`, node partner `s = x⁹YX⁸Y` -/
theorem not_conjW2_1 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XXyyXyyXyyXyy".toList) * (c * toFG (parse "xxxxxxxxxYXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyxYXyyyXyyyXYYYXXXXXXXXYxYxyXyXyXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm aS6 bS6 _ _ _ 1 (by decide) (by decide)

/-- degree-8 image; right-action images `x = [0,1,3,4,5,6,7,2]`, `y = [2,3,4,7,6,0,1,5]` (Round 53's S₈ certificate) -/
def aD8 : Equiv.Perm (Fin 8) := ⟨![0, 1, 7, 2, 3, 4, 5, 6], ![0, 1, 3, 4, 5, 6, 7, 2], by decide, by decide⟩
def bD8 : Equiv.Perm (Fin 8) := ⟨![5, 6, 0, 1, 2, 7, 4, 3], ![2, 3, 4, 7, 6, 0, 1, 5], by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- decisive candidate `t = XYxYxYxYYxYxYxYXyyXyXyXyy` of `W₂*` (not separated by the `S₆` image) -/
theorem not_conjW2_2 : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "XYxYxYxYYxYxYxYXyyXyXyXyy".toList) * (c * toFG (parse "xxxxxxxxxYXXXXXXXXY".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({toFG (parse "xxxxxxxxyxYXyyyXyyyXYYYXXXXXXXXYxYxyXyXyXy".toList)} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm aD8 bD8 _ _ _ 1 (by decide) (by decide)

/-! ## §3: the kernel of G-bar_{W₁} → ℤ is perfect (polynomial identities) -/

/-- integer polynomials as coefficient lists, lowest degree first -/
def padd : List ℤ → List ℤ → List ℤ
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: padd p q

def pscale (c : ℤ) : List ℤ → List ℤ := List.map (c * ·)

def pmul : List ℤ → List ℤ → List ℤ
  | [], _ => []
  | a :: p, q => padd (pscale a q) (0 :: pmul p q)

/-- drop trailing zeros -/
def ptrim (p : List ℤ) : List ℤ := (p.reverse.dropWhile (· = 0)).reverse

/-- `Δ_{W₁}` for `W₁ = x⁸yX⁷y³xy³xYXY³` -/
def dW1 : List ℤ := [1, -1, 0, 1, -1, 1, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1]
/-- `Δ_{νW₁}` (same φ) -/
def dN1 : List ℤ := [-1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, 0, -1, 1, -1, 1, -1, 0, 1, -1]
def bzA : List ℤ := [-7, 0, 1, -5, 3, 5, -1, 6, 6, -2, 3, 2, -6, 1, 2, -5, 0, -1, -9, -1, 1, -4, 3, -3, 5, -1, -1, 6]
def bzB : List ℤ := [-8, -1, 0, -5, 3, -2, 6, 0, 0, 7, 0, -1, 6, 0, 0, 6, -3, -6, 0, -6, -5, 3, -3, -3, 5, -1, -1, 6]

/-- **Bezout identity**: `bzA · Δ_{W₁} + bzB · Δ_{νW₁} = 1` in `ℤ[t]`. -/
theorem bezout_W1 : ptrim (padd (pmul bzA dW1) (pmul bzB dN1)) = [1] := by decide

/-- Fox derivative `∂w/∂y` pushed to `ℤ[t^±]` by `x ↦ t^px`, `y ↦ t^py`, as a list of (exponent, coefficient) terms;
`h` is the height (φ-value) of the prefix read so far. -/
def foxY (px py : ℤ) : ℤ → List (Fin 4) → List (ℤ × ℤ)
  | _, [] => []
  | h, l :: w => match l with
    | 0 => foxY px py (h + px) w
    | 1 => foxY px py (h - px) w
    | 2 => (h, 1) :: foxY px py (h + py) w
    | 3 => (h - py, -1) :: foxY px py (h - py) w

/-- coefficient of `t^e` in a term list -/
def coeffT (L : List (ℤ × ℤ)) (e : ℤ) : ℤ := (L.filter (fun p => p.1 = e)).foldr (fun p acc => p.2 + acc) 0

/-- coefficient of `t^e` in a dense list shifted by `t^m` -/
def coeffD (p : List ℤ) (m e : ℤ) : ℤ := if 0 ≤ e - m ∧ e - m < p.length then p.getD (e - m).toNat 0 else 0

/-- `(t - 1) · F` for a term list -/
def tm1 (L : List (ℤ × ℤ)) : List (ℤ × ℤ) := L.map (fun p => (p.1 + 1, p.2)) ++ L.map (fun p => (p.1, -p.2))

/-- the check `(t - 1) · ∂w/∂y = t^m · Δ · (t³ - 1)` on the exponent window `[lo, hi]` (outside it both sides vanish:
the term list has exponents in the window, and so does the shifted dense product) -/
def foxCheck (w : List (Fin 4)) (Δ : List ℤ) (m lo hi : ℤ) : Bool :=
  let L := tm1 (foxY 3 (-2) 0 w)
  let R := pmul Δ [-1, 0, 0, 1]
  (L.all (fun p => lo ≤ p.1 ∧ p.1 ≤ hi)) && (decide (m ≥ lo) && decide (m + R.length - 1 ≤ hi)) &&
    ((List.range (hi - lo + 1).toNat).all (fun i => coeffT L (lo + i) == coeffD R m (lo + i)))

theorem foxY_W1 : foxCheck (parse "xxxxxxxxyXXXXXXXyyyxyyyxYXYYY".toList) dW1 (-6) (-40) 60 = true := by decide

theorem foxY_nuW1 : foxCheck (parse "XXXXXXXXYxxxxxxxYYYXYYYXyxyyy".toList) dN1 (-22) (-60) 40 = true := by decide

/-! ## §4: Ḡ_{W₁} = ⟨x, y | W₁, [W_E, x⁻⁷y³]⟩ (Proposition E of the report)

In the free group, `(xy³)·[W_E⁻¹, Y³x⁷]·(xy³)⁻¹ = R₉⁻¹·(x W₁ X)·R₉·(x⁸ νW₁ X⁸)` with `R₉ = x⁹yX⁸y`; hence, modulo `W₁`,
the relator `νW₁` is equivalent to the commutation of `W_E` with `x⁻⁷y³`.  The two sides are written as letter strings
(the left side `xy³ · W_E⁻¹ · Y³x⁷ · W_E · X⁷y³ · Y³X`, the right side
`R₉⁻¹ · x W₁ X · R₉ · x⁸ νW₁ X⁸`); `toFG` turns concatenation into multiplication. -/

set_option maxRecDepth 100000 in
theorem propE_identity :
    toFG (parse "xyyyYYYXYxyyyxyyyxYXYYYxxxxxxxxyXYYYXYYYXyxyyyXXXXXXXyyyYYYX".toList) =
      toFG (parse ("YxxxxxxxxYXXXXXXXXX" ++ "xxxxxxxxxyXXXXXXXyyyxyyyxYXYYYX" ++ "xxxxxxxxxyXXXXXXXXy" ++
        "xxxxxxxxXXXXXXXXYxxxxxxxYYYXYYYXyxyyyXXXXXXXX").toList) := by
  decide

#print axioms not_conjAff_1
#print axioms not_conjAff_2
#print axioms not_conjA7_11
#print axioms not_conjW2_1
#print axioms not_conjW2_2
#print axioms bezout_W1
#print axioms foxY_W1
#print axioms foxY_nuW1
#print axioms propE_identity

end ACResearch.Round55.EnSolv
