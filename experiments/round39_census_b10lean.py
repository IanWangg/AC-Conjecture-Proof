#!/usr/bin/env python3
"""Round 39, track census: generate lean/ACResearch/Round39/CensusB10.lean from the SLP certificate
certificates/round39_census_b10.slp (b^10 = 1 in L = <a,b | a^2, u^5, v^2>).

Every SLP node P_k gets its reduced value w_k (a word in a, A, b, B) and a Lean theorem
    m_k : FreeGroup.mk (toW w_k) ∈ NL,
proved from the theorems of its children by one closure step of the normal subgroup NL (conjugation, inverse,
product) and one word identity in the free group, checked by `decide +kernel`.  The last theorem turns the
root into `gb ^ 10 ∈ NL`.

Usage: python3 -B experiments/round39_census_b10lean.py certificates/round39_census_b10.slp OUT.lean
       python3 -B experiments/round39_census_b10lean.py --ab5 certificates/round39_census_ab5.slp OUT.lean
       python3 -B experiments/round39_census_b10lean.py --ub2 certificates/round39_census_ub2.slp OUT.lean
       (--ab5: target [a, b^5] = a b^5 a^-1 b^-5; writes CensusB5.lean, which imports CensusB10 and uses
        the prefixes cw / cm for its word definitions and theorems;
        --ub2: target g u g^-1 b^-2, g = aBabaBBa; writes CensusUB2.lean, prefixes uw / um)
"""
import sys

CODE = {'a': 0, 'A': 1, 'b': 2, 'B': 3}


def word(s):
    return [] if s == '1' else [{'a': 1, 'A': -1, 'b': 2, 'B': -2}[c] for c in s]


def red(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def inv(w):
    return [-x for x in reversed(w)]


def lst(w):
    m = {1: 0, -1: 1, 2: 2, -2: 3}
    return '[' + ','.join(str(m[x]) for x in w) + ']'


def main():
    args = sys.argv[1:]
    ab5 = '--ab5' in args
    if ab5:
        args.remove('--ab5')
    ub2 = '--ub2' in args
    if ub2:
        args.remove('--ub2')
    src, out = args[0], args[1]
    W, M = ('cw', 'cm') if ab5 else (('uw', 'um') if ub2 else ('w', 'm'))
    u = word('Bababa')
    v = word('aBaBabaBaBabaB')
    rel = {0: word('aa'), 1: u * 5, 2: v * 2}
    relname = {0: 'r0_mem', 1: 'r1_mem', 2: 'r2_mem'}
    relexpr = {0: 'ga ^ 2', 1: 'wu ^ 5', 2: 'wv ^ 2'}
    vals = {}
    kids = {}
    thms = []
    aux = []
    root = None
    target = None
    for line in open(src):
        t = line.split()
        if not t or t[0].startswith('#') or t[0] == 'MODE':
            continue
        if t[0] == 'TARGET':
            target = word(t[1])
            continue
        if t[0] == 'ROOT':
            root = int(t[1])
            continue
        k = int(t[0])
        kind = t[1]
        if kind == 'L':
            g = word(t[2])
            r = int(t[3])
            e = int(t[4])
            vals[k] = red(g + (rel[r] if e > 0 else inv(rel[r])) + inv(g))
            hx = relname[r] if e > 0 else f"(NL.inv_mem {relname[r]})"
            x = relexpr[r] if e > 0 else f"({relexpr[r]})⁻¹"
            kids[k] = []
            thms.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                        f"  conj_step {hx} (FreeGroup.mk (toW {lst(g)})) (by decide +kernel)"))
        elif kind == 'C':
            h = word(t[2])
            j = int(t[3])
            vals[k] = red(h + vals[j] + inv(h))
            kids[k] = [j]
            thms.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                        f"  conj_step {M}{j} (FreeGroup.mk (toW {lst(h)})) (by decide +kernel)"))
        elif kind == 'I':
            j = int(t[2])
            vals[k] = inv(vals[j])
            kids[k] = [j]
            thms.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                        f"  inv_step {M}{j} (by decide +kernel)"))
        else:
            js = [int(x) for x in t[2:]]
            w = []
            for j in js:
                w += vals[j]
            vals[k] = red(w)
            kids[k] = js
            if len(js) == 0:
                thms.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                            f"  one_step (by decide +kernel)"))
            elif len(js) == 1:
                thms.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                            f"  eq_step {M}{js[0]} (by decide +kernel)"))
            else:
                # suffix products t_i = w_{j_i} ... w_{j_m}, one binary step each
                suf = vals[js[-1]]
                prev = f"{M}{js[-1]}"
                prevw = f"{W}{js[-1]}"
                for idx in range(len(js) - 2, -1, -1):
                    j = js[idx]
                    suf = red(vals[j] + suf)
                    name = f"{W}{k}_{idx}" if idx > 0 else f"{W}{k}"
                    if idx > 0:
                        aux.append((k, f"def {name} : List ℕ := {lst(suf)}"))
                    thm = f"{M}{k}_{idx}" if idx > 0 else f"{M}{k}"
                    thms.append((k, f"theorem {thm} : FreeGroup.mk (toW {name}) ∈ NL :=\n"
                                f"  eq_step (NL.mul_mem {M}{j} {prev})\n"
                                f"    (show FreeGroup.mk (toW {name}) = FreeGroup.mk (toW {W}{j}) * "
                                f"FreeGroup.mk (toW {prevw}) by decide +kernel)"))
                    prev, prevw = thm, name
                assert suf == vals[k]
    want = red(word('abbbbbABBBBB')) if ab5 else (red(word(UB2_TARGET)) if ub2 else [2] * 10)
    assert vals[root] == target == want
    # nodes needed for the root; in --ab5 mode a node with value b^10 is closed by CensusB10.b10_mem
    short = set()
    needed = set()
    stack = [root]
    while stack:
        k = stack.pop()
        if k in needed:
            continue
        needed.add(k)
        if (ab5 or ub2) and vals[k] == [2] * 10 and k != root:
            short.add(k)
            continue
        stack.extend(kids[k])
    thms = [(k, t_) if k not in short else (k, None) for k, t_ in thms]
    seen_short = set()
    thms2 = []
    for k, t_ in thms:
        if k not in needed:
            continue
        if k in short:
            if k not in seen_short:
                seen_short.add(k)
                thms2.append((k, f"theorem {M}{k} : FreeGroup.mk (toW {W}{k}) ∈ NL :=\n"
                                 f"  eq_step ACResearch.Round39.CensusB10.b10_mem (by decide +kernel)"))
            continue
        thms2.append((k, t_))
    thms = [t_ for k, t_ in thms2]
    aux = [a_ for k, a_ in aux if k in needed and k not in short]
    with open(out, 'w') as f:
        f.write(HEADER_B5 if ab5 else (HEADER_UB2 if ub2 else HEADER))
        for k in sorted(vals):
            if k in needed:
                f.write(f"def {W}{k} : List ℕ := {lst(vals[k])}\n")
        for a_ in aux:
            f.write(a_ + "\n")
        f.write("\n")
        for t_ in thms:
            f.write(t_ + "\n\n")
        f.write((FOOTER_B5 if ab5 else (FOOTER_UB2 if ub2 else FOOTER)).replace("ROOT", str(root)))
    print(f"wrote {out}: {len(needed)} of {len(vals)} nodes ({len(short)} closed by b10_mem)")


HEADER = r'''import Mathlib.GroupTheory.FreeGroup.Basic
import Mathlib.GroupTheory.FreeGroup.Reduce
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.GroupTheory.Subgroup.Centralizer

/-!
# Round 39, track census: `b¹⁰ = 1` in `L = ⟨a, b | a², u⁵, v²⟩`

`u = b⁻¹ababa`, `v = ab⁻¹ab⁻¹abab⁻¹ab⁻¹abab⁻¹` (Round 35 §4, Round 38 census §3).  Main results:

* `b10_mem : gb ^ 10 ∈ NL` — `b¹⁰` lies in the normal closure of `{a², u⁵, v²}` in `F(a, b)`;
* `b10_of_rel` — in every group, `a² = 1`, `u⁵ = 1`, `v² = 1` imply `b¹⁰ = 1`.

The proof replays the straight-line certificate `certificates/round39_census_b10.slp` (566 nodes; generated by
`experiments/round39_census_bderiv.py`, a Reidemeister–Schreier/Tietze computation with proof tracking in the
index-12 subgroup `H = ⟨b, (aba)b(aba)⁻¹⟩`; checked independently by `experiments/round39_census_bcheck.py`).
Node `k` has reduced value `w k` (a word coded `a = 0, a⁻¹ = 1, b = 2, b⁻¹ = 3`), and `m k` proves
`FreeGroup.mk (toW (w k)) ∈ NL` from its children by one closure step of the normal subgroup `NL` plus one
free-group identity checked by `decide +kernel`.  This file is generated by
`experiments/round39_census_b10lean.py`.  No `sorry`, no `native_decide`.
-/

set_option maxRecDepth 10000

namespace ACResearch.Round39.CensusB10

abbrev FG := FreeGroup (Fin 2)

/-- letter codes: `0 = a, 1 = a⁻¹, 2 = b, 3 = b⁻¹` -/
def toL (n : ℕ) : Fin 2 × Bool :=
  match n with
  | 0 => (0, true)
  | 1 => (0, false)
  | 2 => (1, true)
  | _ => (1, false)

def toW (l : List ℕ) : List (Fin 2 × Bool) := l.map toL

def ga : FG := FreeGroup.of 0
def gb : FG := FreeGroup.of 1
/-- `u = b⁻¹ a b a b a` -/
def wu : FG := gb⁻¹ * ga * gb * ga * gb * ga
/-- `v = a b⁻¹ a b⁻¹ a b a b⁻¹ a b⁻¹ a b a b⁻¹` -/
def wv : FG := ga * gb⁻¹ * ga * gb⁻¹ * ga * gb * ga * gb⁻¹ * ga * gb⁻¹ * ga * gb * ga * gb⁻¹

/-- the normal closure of the relators of `L` -/
def NL : Subgroup FG := Subgroup.normalClosure ({ga ^ 2, wu ^ 5, wv ^ 2} : Set FG)

theorem r0_mem : ga ^ 2 ∈ NL := Subgroup.subset_normalClosure (by simp)
theorem r1_mem : wu ^ 5 ∈ NL := Subgroup.subset_normalClosure (by simp)
theorem r2_mem : wv ^ 2 ∈ NL := Subgroup.subset_normalClosure (by simp)

theorem conj_step {x : FG} (hx : x ∈ NL) (h : FG) {y : FG} (e : y = h * x * h⁻¹) : y ∈ NL := by
  rw [e]; exact (Subgroup.normalClosure_normal).conj_mem x hx h

theorem inv_step {x : FG} (hx : x ∈ NL) {y : FG} (e : y = x⁻¹) : y ∈ NL := by
  rw [e]; exact NL.inv_mem hx

theorem eq_step {x : FG} (hx : x ∈ NL) {y : FG} (e : y = x) : y ∈ NL := by
  rw [e]; exact hx

theorem one_step {y : FG} (e : y = 1) : y ∈ NL := by
  rw [e]; exact NL.one_mem

'''

FOOTER = r'''/-- **`b¹⁰` lies in the normal closure of `{a², u⁵, v²}`**, i.e. `b¹⁰ = 1` in `L`. -/
theorem b10_mem : gb ^ 10 ∈ NL :=
  eq_step mROOT (by decide +kernel)

/-- `b¹⁰ = 1` in every group in which `a² = u⁵ = v² = 1`. -/
theorem b10_of_rel {G : Type*} [Group G] (a b : G) (ha : a ^ 2 = 1)
    (hu : (b⁻¹ * a * b * a * b * a) ^ 5 = 1)
    (hv : (a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹) ^ 2 = 1) :
    b ^ 10 = 1 := by
  let φ : FG →* G := FreeGroup.lift (fun i => if i = 0 then a else b)
  have hφa : φ ga = a := by simp [φ, ga]
  have hφb : φ gb = b := by simp [φ, gb]
  have hle : NL ≤ φ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hz
    rcases hz with rfl | rfl | rfl
    · show φ (ga ^ 2) = 1
      rw [map_pow, hφa, ha]
    · show φ (wu ^ 5) = 1
      simp only [wu, map_pow, map_mul, map_inv, hφa, hφb]; exact hu
    · show φ (wv ^ 2) = 1
      simp only [wv, map_pow, map_mul, map_inv, hφa, hφb]; exact hv
  have h10 : φ (gb ^ 10) = 1 := hle b10_mem
  rwa [map_pow, hφb] at h10

end ACResearch.Round39.CensusB10

#print axioms ACResearch.Round39.CensusB10.b10_mem
#print axioms ACResearch.Round39.CensusB10.b10_of_rel
'''

HEADER_B5 = r'''import ACResearch.Round39.CensusB10

/-!
# Round 39, track census: `b⁵` is central in `L = ⟨a, b | a², u⁵, v²⟩`

* `ab5_mem : ga * gb ^ 5 * ga⁻¹ * (gb ^ 5)⁻¹ ∈ NL` — the commutator `[a, b⁵]` lies in the normal closure of
  `{a², u⁵, v²}`;
* `b5_comm_of_rel` — in every group, `a² = 1`, `u⁵ = 1`, `v² = 1` imply `a b⁵ = b⁵ a` (so `b⁵` is central in
  `L`, since it commutes with both generators).

The proof replays the straight-line certificate `certificates/round39_census_ab5.slp` (generated by
`experiments/round39_census_rsproof.py`: Reidemeister–Schreier/Tietze with proof tracking in the index-330
subgroup `⟨a⟩K`, `K` the kernel of `L ↠ PSL(2,11)`; checked independently by
`experiments/round39_census_bcheck.py`), exactly as `CensusB10` does for `b¹⁰`: node `k` has reduced value
`cw k` and `cm k` proves `FreeGroup.mk (toW (cw k)) ∈ NL`.  Generated by
`experiments/round39_census_b10lean.py --ab5`.  No `sorry`, no `native_decide`.
Build first: `lake build ACResearch.Round39.CensusB10`.
-/

set_option maxRecDepth 10000

namespace ACResearch.Round39.CensusB5

open ACResearch.Round39.CensusB10 (FG toW ga gb wu wv NL r0_mem r1_mem r2_mem conj_step inv_step eq_step one_step)

'''

FOOTER_B5 = r'''/-- **`[a, b⁵]` lies in the normal closure of `{a², u⁵, v²}`**, i.e. `a b⁵ = b⁵ a` in `L`. -/
theorem ab5_mem : ga * gb ^ 5 * ga⁻¹ * (gb ^ 5)⁻¹ ∈ NL :=
  eq_step cmROOT (by decide +kernel)

/-- `b⁵` commutes with `a` in every group in which `a² = u⁵ = v² = 1`. -/
theorem b5_comm_of_rel {G : Type*} [Group G] (a b : G) (ha : a ^ 2 = 1)
    (hu : (b⁻¹ * a * b * a * b * a) ^ 5 = 1)
    (hv : (a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹) ^ 2 = 1) :
    a * b ^ 5 = b ^ 5 * a := by
  let φ : FG →* G := FreeGroup.lift (fun i => if i = 0 then a else b)
  have hφa : φ ga = a := by simp [φ, ga]
  have hφb : φ gb = b := by simp [φ, gb]
  have hle : NL ≤ φ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hz
    rcases hz with rfl | rfl | rfl
    · show φ (ga ^ 2) = 1
      rw [map_pow, hφa, ha]
    · show φ (wu ^ 5) = 1
      simp only [wu, map_pow, map_mul, map_inv, hφa, hφb]; exact hu
    · show φ (wv ^ 2) = 1
      simp only [wv, map_pow, map_mul, map_inv, hφa, hφb]; exact hv
  have h : φ (ga * gb ^ 5 * ga⁻¹ * (gb ^ 5)⁻¹) = 1 := hle ab5_mem
  simp only [map_mul, map_inv, map_pow, hφa, hφb] at h
  have h2 : a * b ^ 5 * a⁻¹ = b ^ 5 := mul_inv_eq_one.mp h
  calc a * b ^ 5 = a * b ^ 5 * a⁻¹ * a := (inv_mul_cancel_right _ _).symm
    _ = b ^ 5 * a := by rw [h2]

end ACResearch.Round39.CensusB5

#print axioms ACResearch.Round39.CensusB5.ab5_mem
#print axioms ACResearch.Round39.CensusB5.b5_comm_of_rel
'''


UB2_TARGET = 'aBabaBBaBababbbABAbABB'   # g u g^-1 b^-2 with g = aBabaBBa, freely reduced

HEADER_UB2 = r'''import ACResearch.Round39.CensusB10

/-!
# Round 39, track census: `u` is conjugate to `b²` in `L = ⟨a, b | a², u⁵, v²⟩`

* `ub2_mem : gg * wu * gg⁻¹ * (gb ^ 2)⁻¹ ∈ NL` with `gg = a b⁻¹ a b a b⁻¹ b⁻¹ a`;
* `u_conj_b2_of_rel` — in every group, `a² = 1`, `u⁵ = 1`, `v² = 1` imply `g u g⁻¹ = b²`.

The proof replays the straight-line certificate `certificates/round39_census_ub2.slp` (generated by
`experiments/round39_census_rsproof.py` on the 12-point action; checked independently by
`experiments/round39_census_bcheck.py`): node `k` has reduced value `uw k` and `um k` proves
`FreeGroup.mk (toW (uw k)) ∈ NL`.  Generated by `experiments/round39_census_b10lean.py --ub2`.
No `sorry`, no `native_decide`.  Build first: `lake build ACResearch.Round39.CensusB10`.
-/

set_option maxRecDepth 10000

namespace ACResearch.Round39.CensusUB2

open ACResearch.Round39.CensusB10 (FG toW ga gb wu wv NL r0_mem r1_mem r2_mem conj_step inv_step eq_step one_step)

'''

FOOTER_UB2 = r'''/-- the conjugator `g = a b⁻¹ a b a b⁻¹ b⁻¹ a` -/
def gg : FG := ga * gb⁻¹ * ga * gb * ga * gb⁻¹ * gb⁻¹ * ga

/-- **`g u g⁻¹ b⁻²` lies in the normal closure of `{a², u⁵, v²}`**: `u` is conjugate to `b²` in `L`. -/
theorem ub2_mem : gg * wu * gg⁻¹ * (gb ^ 2)⁻¹ ∈ NL :=
  eq_step umROOT (by decide +kernel)

/-- `g u g⁻¹ = b²` (`g = a b⁻¹ a b a b⁻¹ b⁻¹ a`) in every group in which `a² = u⁵ = v² = 1`. -/
theorem u_conj_b2_of_rel {G : Type*} [Group G] (a b : G) (ha : a ^ 2 = 1)
    (hu : (b⁻¹ * a * b * a * b * a) ^ 5 = 1)
    (hv : (a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹ * a * b⁻¹ * a * b * a * b⁻¹) ^ 2 = 1) :
    (a * b⁻¹ * a * b * a * b⁻¹ * b⁻¹ * a) * (b⁻¹ * a * b * a * b * a) *
      (a * b⁻¹ * a * b * a * b⁻¹ * b⁻¹ * a)⁻¹ = b ^ 2 := by
  let φ : FG →* G := FreeGroup.lift (fun i => if i = 0 then a else b)
  have hφa : φ ga = a := by simp [φ, ga]
  have hφb : φ gb = b := by simp [φ, gb]
  have hle : NL ≤ φ.ker := by
    apply Subgroup.normalClosure_le_normal
    intro z hz
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hz
    rcases hz with rfl | rfl | rfl
    · show φ (ga ^ 2) = 1
      rw [map_pow, hφa, ha]
    · show φ (wu ^ 5) = 1
      simp only [wu, map_pow, map_mul, map_inv, hφa, hφb]; exact hu
    · show φ (wv ^ 2) = 1
      simp only [wv, map_pow, map_mul, map_inv, hφa, hφb]; exact hv
  have h : φ (gg * wu * gg⁻¹ * (gb ^ 2)⁻¹) = 1 := hle ub2_mem
  simp only [gg, wu, map_mul, map_inv, map_pow, hφa, hφb] at h
  have h2 := mul_inv_eq_one.mp h
  simpa only [mul_assoc] using h2

end ACResearch.Round39.CensusUB2

#print axioms ACResearch.Round39.CensusUB2.ub2_mem
#print axioms ACResearch.Round39.CensusUB2.u_conj_b2_of_rel
'''


if __name__ == '__main__':
    main()
