# Research round 24 plan: disproof-directed round

2026-12-12. From this round on, the project aims to **disprove** the Andrews–Curtis conjecture, in its ordinary (fixed-rank) or stable form. Each round runs five independent researchers. They share this brief and the repository, and they do not coordinate.

## Starting point

- **This lineage (Rounds 1–23).** No trivialization of AK(3) = ⟨x,y | x³y⁻⁴, xyxy⁻¹x⁻¹y⁻¹⟩ is known, and no obstruction. The results are necessary conditions on any ordinary trivialization: cyclic peak ≥ 33/34, at least nine single-generator conjugations (Round 23), at least six products from each energy-17 minimum, and free-instruction distance ≥ 21. None of these is an invariant. [README](../README.md), [Round 22](round-22.md), [Round 23 reports](round-23-ac-disproof.md).
- **The parallel lineage** (branch `claude/hopeful-ptolemy-g105xq`, read-only checkout at `/home/user/ac-lineage-hopeful`). Its Rounds 1–6 map where a quotient obstruction could live. Finite, solvable, virtually solvable, simple and periodic quotients cannot obstruct. An obstruction is insensitive to central, abelian, solvable and finite normal subgroups. For AK(n), y must map to an element of infinite order. That lineage also isolates a "chirality" route: the stabilizer Ŝ(C4) ⊆ GL₂(ℤ) of the C4 class contains D₆. If Ŝ(C4) = D₆ exactly, the AC conjecture is false. See its notes TH05, TH08, TH10, N, TH02, H, E, B and I.
- **Public status as of December 2026.** No accepted counterexample or proof exists. Shehper et al. (arXiv 2408.15332) and Lisitsa (arXiv 2501.18601) claim AK(3) is *stably* AC-trivial. This repository has cited a later correction disputing that claim, and the question needs settling. Recent public items: Gilman–Myasnikov "Andrews–Curtis groups" (2506.23031), Lackenby (2606.06122, thickenable ⇒ AC-trivial), Carreras (2607.23611), "Fake surfaces for some potential AC counterexamples" (2611.31420), the SAIR Andrews–Curtis challenge (closed 2026-11-30), and Barmak, "A counterexample to a strong version of the AC conjecture".

## Disproof standard

A disproof needs a function on n-tuples, proved **invariant under every AC move at unbounded length**, that takes different values on a balanced presentation of the trivial group and on the standard presentation. For the stable conjecture it must also be invariant under stabilization. It must be computed exactly on both. Every step needs a written proof, and every computation needs an independent second check: a second implementation, a Lean proof, or both. Lower bounds on path length, failed searches, and success in a quotient are not disproofs. Reports must keep proved, computed and conjectured statements visibly separate.

## The five Round 24 tracks

| Slug | Track | Question |
|---|---|---|
| `literature` | Public frontier and stable status | What exactly is publicly known up to December 2026? Is AK(3) stably AC-trivial by a replayable certificate? Which invariant classes are already proved useless? |
| `quotients` | Infinite obstructing quotients | Can a surjection F₂ ↠ Q onto an infinite group that survives every no-go filter separate AK(3), or another frontier presentation, from the basis? Close each candidate by an explicit path, or obstruct it with proof. |
| `chirality` | Chirality and basis-sensitive invariants | Is Ŝ(C4), or the stabilizer of another frontier class, provably finite? Can one exhibit an infinite-order element of the stabilizer and close the route? |
| `deformation` | 3-deformation invariants beyond simple homotopy | Is there a computable invariant of Q**-classes (3-deformations), for any group, finer than simple homotopy type? Such an invariant would detect a stable counterexample through free products with a fixed presentation. Covers TQFTs, Hopf algebras, Barmak, Metzler, Bobtcheva–Quinn and Bobtcheva–Piergallini. |
| `lean` | Lean-verified obstruction framework | Formalize AC moves, the quotient principle and the no-go theorems that prune whole invariant classes. Find any gap in them, since a gap would reopen a route. |

## Conventions

- Reports go in `research/round-24-<slug>.md`, programs in `experiments/round24_<slug>_*`, machine results in `results/round24_<slug>_*`, certificates in `certificates/round24_<slug>_*`, and Lean files in `lean/ACResearch/Round24/`.
- Researchers create only new files with their own prefix. They do not edit existing files or run git; the coordinator commits after the round.
- Compute is shared: 4 vCPU and 15 GB RAM for five researchers. A heavy job uses one core at `nice -n 10`, at most 3 GB RAM and at most 90 minutes.
- Lean 4 (v4.37.0-rc2) and a prebuilt Mathlib live in `lean/`. Compile a file with `export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round24/<File>.lean`. Nothing with `sorry` counts as verified.
