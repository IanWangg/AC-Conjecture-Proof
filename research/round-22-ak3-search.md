# Ordinary AK(3) search across the cap-33 boundary

**No ordinary trivialization was found.** The cap-52 walks retained 51,696 forward cyclic pairs, including 37,195 above energy 33. None meets any of the 80,965 backward pairs under a simultaneous ambient automorphism, and none can expose a primitive row in one further ordinary product, even with unrestricted conjugations. These decisions apply to the saved pairs. The walks sample a finite menu and do not exhaust a peak-52 component. [Batch counts and energy histograms](../results/round22_ak3_search_batch.json) · [Primitive-product decisions](../results/round22_ak3_search_products.json)

## Entries and calibration

All 41 entries from literal AK(3) passed both strict interpreters with agreement on the target, number of moves and raw peak. In seed order these are nine cap-33 minima, twenty ordinary entries to stable-release endpoints, then twelve Round 21 probes in cyclic and subgroup bundle order. Some targets coincide after cyclic normalization. The reverse input comprises all 14,385 unordered pairs through cyclic energy 40 in the 640 pure Lisitsa–Vernitski ledgers. The replay checked all 443,569 moves against their printed states and each terminal basis. A second reader independently reconstructed the same key set from 444,209 printed states. [Entry and archive builder](../experiments/round22_ak3_search_inputs.py) · [Independent archive receipt](../results/round22_ak3_search_archive.json) · [Archive source](https://doi.org/10.5281/zenodo.23061803)

| Positive control, literal target (x,y) | Guided strict graph, moves | New bidirectional walk, moves | Walk strict cyclic / raw peak |
|---|---:|---:|---:|
| AK(2) | 42 | 190 | 13 / 20 |
| Pure archive control starting at (XyxYY, yX) | 17 | 56 | 7 / 8 |

The guided control regenerated elementary edges among published ledger vertices. The walk control used the production product kernel, independent walks from the two ends and a signed cyclic meet. It allowed 240 reverse walks and at most 2,500 forward walks per control. Both new ledgers reach the literal standard basis. The repository C++ interpreter hardcodes the AK(3) start and its initial lengths. For other starts the control harness changes only those constants in a scratch build. All AK(3) ledgers use the original binary. [Strict ledgers](../certificates/round22_ak3_search_ledgers.json.gz) · [Walk calibration](../results/round22_ak3_search_calibration.json)

## Bidirectional coverage

Each of 24 deterministic batches used 820 walks per side. Every forward seed received 20 walks per batch. Reverse roots were sampled uniformly from the rebuilt catalogue. At each of up to 18 products the sampler tried 32 signed rotated products, with a relative bridge of length at most seven. The second receiver always changes. Later receiver changes have probability 0.58. Selection usually favors a shorter product. The cap bounds the cyclic energy at new product boundaries. Earlier seed entries and raw intermediate words have their own peaks. [Walk implementation](../experiments/round22_ak3_search_walk.py) · [Entry provenance](round-21-c33-probes.md)

| Side | Proposed products | Accepted steps with multiplicity | Distinct indexed pairs | Energy range | Above 33 |
|---|---:|---:|---:|---:|---:|
| AK(3) | 4,440,128 | 119,254 | 51,696 | 17–52 | 37,195 |
| Known trivial | 3,884,608 | 102,686 | 80,965 | 2–52 | 35,338 |

The counts use independent row inversion and cyclic rotation, then unordered row pairs. Reverse counts include the starting catalogue. Both sides retain candidates from depth two onwards. For the first nine forward seeds, the index waits until depth six, except that row seven may enter at depth five if its first energy reaches 36. This is a search preference. A lower bound on products to a primitive does not exclude an earlier meet with a nonprimitive archive pair. The sibling conjugation census requires at least six single-letter conjugations from literal AK(3). The seed ledgers already contain conjugations, so that total gives no new six-conjugation requirement on their suffixes. [Five-product restrictions](round-22-ak3.md) · [Conjugation census](round-22-ac-disproof.md)

| Exact comparison | Forward / reverse inputs | Result |
|---|---:|---|
| Signed cyclic keys, including simultaneous signed alphabet permutations | 51,696 / 80,965 | 0 common keys |
| Simultaneous Whitehead classes of cyclic pairs | 49,260 / 68,785 distinct classes | 0 common classes |
| Arbitrary-tail rank-two subgroup comparison, sampled slice | 128 / 512 pairs | 0 joins |
| Same subgroup comparison, five ranked witnesses against the full reverse frontier | 5 / 80,965 pairs | 0 joins in 24 shards |

The independent ambient test fixes an ordered, oriented pair's unimodular exponent matrix to the identity by Euclidean column operations, applying the same Nielsen substitutions to the words. Two such choices differ only by an inner automorphism because the kernel of Aut(F₂) → GL₂(ℤ) is inner. Row signs and order leave a finite signed-permutation comparison. This test reproduced both Whitehead class counts and the empty intersection. The subgroup slice uses forward energies 34–40 and reverse energies 38–40 with each coordinate at most 31 letters. The intrinsic-basis index and a separate rotation-core/all-tail comparison agreed on both subgroup scans and accepted the basis versus its Nielsen shear. [Ambient audit](../experiments/round22_ak3_search_audit.py) · [Slice and controls](../results/round22_ak3_search_subgroups.json) · [Full reverse comparison for five witnesses](../results/round22_ak3_search_near_join.json)

None of the 39,600 distinct forward coordinates is primitive, by Whitehead descent and the Euclidean slope test. The Round 12 unrestricted last-product scanner and a separate full rotation-product checker also found zero hits on all 51,696 pairs. A positive-length disjoint bridge makes the output longer than the ℓ₁ length of its exponent vector, so only products of intersecting-axis rotations can be primitive. The independent checker compares these with the mechanical word of the required slope up to rotation. Both accepted the AK(2) control producing XyyXyyXy. [Last-product argument](round-12-primitive-step.md) · [Independent implementation](../experiments/round22_ak3_search_product.cpp)

## The surviving five-product corridor from minimum seven

For the first catalogue slot as receiver, the complete distance-four first-bridge menu gives **3,564 distinct first cyclic rows**, all at pair energy 36. Two generators of the menu produced identical sorted-set hashes. Starting once at every such first row, the sampler continued with receivers B,A,B, trying 48 candidates and keeping one at each step. The numbers of distinct ordered outputs after products two, three and four were 3,564, 2,234 and 2,116. The fourth endpoints have energies 22–128. Neither primitive test found a primitive among their 3,307 distinct coordinates. Both last-product implementations exclude an arbitrary fifth product to a primitive from each of the 2,116 endpoints. Only the first layer was enumerated completely at that bridge distance. Other continuations and larger first bridges remain open. [Prefix generator](../experiments/round22_ak3_search_seventh.py) · [Fourth endpoints](../certificates/round22_ak3_search_seventh.tsv.gz) · [Counts by energy](../results/round22_ak3_search_products.json)

## Closest retained frontier pairs

Among forward pairs above 33, compare the homologically normalized cyclic rows with each signed image of a reverse pair. Require one identical row, minimize the absolute length difference of the complementary rows, then maximize the common row length. The best length difference is zero. Four displayed pairs share a normalized row of length 69 and the fifth shares one of length 65. This score is invariant under the allowed ambient and row symmetries. Equal complementary lengths alone do not establish equality or bound the number of remaining AC moves.

| Literal forward cyclic key (unordered) | Seed | Extra products | Full strict cyclic peak | Shared normalized length |
|---|---:|---:|---:|---:|
| `XXXYXXyXYXyyyyyyxyXYXXYxxy`, `XXyXYXyyyxyXY` | 19 | 4 | 39 | 69 |
| `XXXYXyyyxyXYXXYxyyyxyXYXXy`, `XXyXYXyyyxyXY` | 23 | 5 | 39 | 69 |
| `XXXYYYxxyXyXXXyxyXyyxyyXyyxyXY`, `XXXyxyXyyxyXY` | 32 | 6 | 53 | 69 |
| `XXXYYxyyyxyXYXXXyyyxyXYXXy`, `XXyXYXyyyxyXY` | 35 | 3 | 53 | 69 |
| `XXXXYXYXyyXyyxyxyxxYXXYXYXyyyy`, `XXYXYXyyyxy` | 22 | 4 | 41 | 65 |

The first four compare to the same reverse witness, reached six products beyond step 4733 of n4row107. The fifth compares to a three-product continuation from step 4581 of that ledger. The saved proofs run independently from AK(3) and from the standard basis to their respective literal endpoints. The all-tail test excludes a direct subgroup join for every one of these five forward witnesses against the entire indexed reverse set. [Forward strict routes](../certificates/round22_ak3_search_ledgers.json.gz) · [Reverse strict routes](../certificates/round22_ak3_search_reverse.json.gz) · [Exact row strings and pairings](../results/round22_ak3_search_batch.json)

## Runtime and memory

The run used the Round 21 process-group guard at 100 GiB and at most 24 concurrent walk workers. The following measurements are elapsed wall time and sampled process-group RSS in KiB. Sampling can miss short peaks.

| Computation | Seconds | Sampled peak RSS, KiB |
|---|---:|---:|
| Strict inputs and archive replay | 28.18 | 87,040 |
| Bidirectional walks | 10.32 | 906,148 |
| Signed and ambient audits, including ranking | 101.30 | 351,912 |
| Initial subgroup slice and control | 5.86 | 85,556 |
| Seventh-minimum prefixes plus both final-product scans | 11.94 | 44,536 |

The five-witness full reverse comparison took 162.22 seconds. Its timing log records a maximum single-process RSS of 109,888 KiB. Its aggregate sampled peak was not preserved across the session interruption. All 48 per-shard decisions and the combined receipt survived. A second run of the main walks reproduced both frontier TSVs byte for byte.

## Reproduction

Start at repository revision 782ba5299eb07da2667505076c282c84d42377af with this track's files overlaid. Use Bash, Python 3, a C++17 compiler and GNU time. Run from the repository root with a fresh scratch directory for the baseline.

~~~sh
w="$HOME/r22-ak3-search/work/rebuild"
mkdir -p "$w"
curl -fL https://zenodo.org/records/23061803/files/640_simplification_paths.zip -o "$w/pure.zip"
echo "c795b469b8fcd51fa846fe8a3a01d547dd5d86e085319ec658cbbba6a5b1d493  $w/pure.zip" | sha256sum -c -
bash experiments/round22_ak3_search_run.sh "$w"
~~~

To extend the rebuilt checkpoint, keep its inputs, binaries and completed batches. The following adds batches 24–95 at cap 60 and audits their union with the baseline. A completed batch has both TSVs and a valid nonempty statistics file. The original run used Python's standard pseudo-random generator and default cap 52. [Forward checkpoint](../certificates/round22_ak3_search_forward.tsv.gz) · [Reverse checkpoint](../certificates/round22_ak3_search_backward.tsv.gz)

~~~sh
export w
python3 experiments/round21_memory_guard.py 100 bash -ec '
  seq 24 95 | xargs -P 24 -I@ sh -ec '\''
    if test -s "$w/stats@.json" && test -s "$w/f@.tsv" && test -s "$w/r@.tsv"; then exit 0; fi
    python3 -B experiments/round22_ak3_search_walk.py "$w" @ --cap 60 > "$w/stats@.tmp"
    mv "$w/stats@.tmp" "$w/stats@.json"
  '\'''
python3 experiments/round21_memory_guard.py 100 python3 -B \
  experiments/round22_ak3_search_audit.py "$w" > "$w/extended-joins.json"
~~~

## Open directions

The distance-four first layer from minimum seven gives a reproducible point at which to branch. Retaining several distinct second and third outputs per first row would test how much the single retained continuation determined the negative fourth-endpoint result. The five normalized-row witnesses offer another starting point for receiver-changing products on the unmatched row. Their existing ledgers make it possible to compile a subsequent meet from both literal ends.
