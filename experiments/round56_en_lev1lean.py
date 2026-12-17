#!/usr/bin/env python3
"""Round 56 en (research/round-56-en.md §1.3): level-1 separations among the GQuotients images (EPI lines of
round56_en_epimods.g output): for each case (W, s, t), every image in which t is conjugate to neither s nor s^-1 because
nfix(t^k) != nfix(s^k) for some k; prints the smallest-degree one per case as a Lean theorem for
ACResearch.Round56.EnSep (criterion not_conj_of_perm of Round 54/55; Lean permutations act on the left, so a generator is
stored as <inverse of the right-action list, right-action list>).
usage: round56_en_lev1lean.py CASES EPIFILE_PATTERN   (pattern with {tag})"""
import sys, re
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round56_en_twfox import parse

def comp(p, q): return tuple(q[i] for i in p)
def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def ev(w, a, b):
    m = tuple(range(len(a))); g = {'x': a, 'y': b, 'X': inv(a), 'Y': inv(b)}
    for c in w: m = comp(m, g[c])
    return m
def ppow(p, k):
    m = tuple(range(len(p)))
    for _ in range(k): m = comp(m, p)
    return m
def nfix(p): return sum(1 for i, v in enumerate(p) if i == v)

out = []
for ln in open(sys.argv[1]):
    tag, Ws, s, t = ln.split()
    if ',' in Ws: continue
    try: epis = parse(sys.argv[2].format(tag=tag))
    except FileNotFoundError: continue
    best = None
    for ep in epis:
        a, b = ep['a'], ep['b']
        if ev(Ws, a, b) != tuple(range(len(a))): continue
        mt, ms = ev(t, a, b), ev(s, a, b)
        for k in range(1, 61):
            if nfix(ppow(mt, k)) != nfix(ppow(ms, k)):
                if best is None or len(a) < len(best[0]): best = (a, b, k, ep['name'], ep['id'])
                break
    if best is None: print('#', tag, 'no level-1 fixed-point separation'); continue
    a, b, k, nm, eid = best; K = len(a)
    print('#', tag, nm, 'epi', eid, 'degree', K, 'k', k, 'nfix t^k', nfix(ppow(ev(t, a, b), k)), 'nfix s^k', nfix(ppow(ev(s, a, b), k)))
    L = lambda p: '![' + ', '.join(map(str, p)) + ']'
    out.append(f'''/-- `{nm}` image of `G_W` (GQuotients, degree {K}); right-action images `x = {list(a)}`, `y = {list(b)}` -/
def a_{tag} : Equiv.Perm (Fin {K}) := ⟨{L(inv(a))}, {L(a)}, by decide, by decide⟩
def b_{tag} : Equiv.Perm (Fin {K}) := ⟨{L(inv(b))}, {L(b)}, by decide, by decide⟩

set_option maxRecDepth 100000 in
/-- open R ∈ D pair `{tag}` of Round 55: `t = {t}` is conjugate to neither `s = {s}` nor `s⁻¹` in `G_W`,
`W = {Ws}`: in the `{nm}` image `nfix(t^{k}) ≠ nfix(s^{k})`. -/
theorem not_conj_{tag} : ¬ ∃ (c : FreeGroup (Fin 2)) (e : ℤ), (e = 1 ∨ e = -1) ∧
    toFG (parse "{t}".toList) * (c * toFG (parse "{s}".toList) ^ e * c⁻¹)⁻¹ ∈
      Subgroup.normalClosure ({{toFG (parse "{Ws}".toList)}} : Set (FreeGroup (Fin 2))) :=
  not_conj_of_perm a_{tag} b_{tag} _ _ _ {k} (by decide) (by decide)
''')
open(sys.argv[3] if len(sys.argv) > 3 else 'lev1.lean.part', 'w').write('\n'.join(out))
