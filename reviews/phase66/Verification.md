# Standalone verification receipt

**Scope** — Standalone files only. No repository build, publication or phase-branch verification is claimed. This is internal AI review and is not independent human peer review.

## Frozen inputs

| Item | Value |
|---|---|
| Phase 65 receipt and remote phase tip | `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd` |
| Mathematics on Hail | `3d6cdd17fec4052534dc342a7fe4e061d44367da` |
| Mathematical tree | `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd` |
| Remote main and merge base at intake | `0d3d79ae960faf15d0d405b69c10f8a70c760d14` |
| Mathlib from lake-manifest.json | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Toolchain | Hail, Linux x86-64, Lean 4.36.0, Python 3.14.4 |
| Prior receipt | [Phase 65](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/verification.md) |

The verified line was retained because main was behind. The local arithmetic catalogue reported a missing data root and no databases. The proofs use no catalogue certificate and infer nothing from that absence. Only the existing Hail build dependencies were read from the frozen tree. All new build products were written to scratch space.

## Lean evidence

[gate.log](gate.log) includes each file hash, the axiom audit, standalone replay and the first two Python checks. The six Lean modules compiled and each passed the separate leanchecker executable. The reported theorem dependencies are subsets of propext, Classical.choice and Quot.sound. The source scan and audit found no admitted proofs or additional axioms. The standalone module Markov is a byte-identical copy of D-Markov.lean. These checks concern the imported Phase 65 environment, not a fresh build of every dependency.

| Source | Checked conclusion |
|---|---|
| [R1](R1.lean) | Padé budget, words and least offsets, even-base explicit count, density, run conversion, exact finite examples |
| [AllBases](AllBases.lean) | All-lag extension and finite bound for every base and allowance |
| [Density](Density.lean) | Finite bound with an arbitrary number of offset intervals |
| [Limit](Limit.lean) | For every integer base at least two and every natural-valued allowance with ratio to length tending to zero, the proportion of lengths with shortest repeat prefix strictly above twice the length plus allowance tends to one |
| [TwoLags](TwoLags.lean) | Separate arbitrary-alphabet counting lemmas assuming a match ceiling |
| [Markov](D-Markov.lean) | Necessary quartic from abstract branch and column hypotheses, and strict comparison. No formal measure construction |

The early referee snapshot used a different rounded height and lacked the later finite examples. Final R1 has budget constant 128, and its basic arithmetic product estimate still uses 120. All dependent modules were recompiled and replayed with the final file. No Phase 66 CI run was requested or started.

## Exact computation

Each included verifier uses explicit checks that survive optimization. Each ran on Hail under both `python3 -I -B` and `python3 -I -B -O` with byte-identical stdout and empty stderr. Hashes of source, output and empty stderr are in [gate.log](gate.log), [adjacent.log](README.md) and [extras.log](README.md). The old exploratory E program includes rounded diagnostics and truncated floors. Only the separately written exact replay is evidence for the finite claims here.

* [check.py](check.py) and [output](check.txt) cover the binary and decimal examples, B2 at lengths 80–512, C2 for both multipliers and indices 2–128 including strict cutoff neighbors, congruence signs, duplicate representations and factorial enclosures. The overlap regression covers all binary words of length 12.
* [adjacent.py](adjacent.py) and [output](adjacent.txt) compare factorial enclosures with adjacent Padé rows, inverse lifts through 64 bits, 29,639 actual binary adjacent pairs below 59,500, and threshold waits on the exact displayed ranges. No half-marked pair with first change at least 64 appeared there. This cannot establish asymptotic sparsity.
* [D-certificate.py](D-certificate.py) and [output](D-certificate.txt) check both matrices, all 834 affine branch images against the specified supporting lines, root isolation and strip inequalities. [affine.py](affine.py) independently checks dependence on the free parameter at 124 branch images for all source knots. [Output](affine.txt).
* [moment.py](moment.py) and [output](moment.txt) check rational brackets, both slope bounds and a deliberately coarser constant term in addition to the main calculation. The last replay incorporates the reviewer's enclosure requests. The continuous measure arguments remain on paper.

To replay, place the included Lean, Python and shell files in the Hail scratch directory `~/p66review` with the frozen build available in `~/phase38-full-gate`. Run there

```sh
bash gate.sh
bash verify-python.sh adjacent.py
bash verify-python.sh moment.py affine.py
```

The scripts [compile.sh](compile.sh), [replay.sh](replay.sh) and [verify-python.sh](verify-python.sh) are called by [gate.sh](gate.sh). A package manifest records the delivered hashes. Historical tests mentioned only in working notes have no new replay claim.

## Integration plan if authorized later

1. Use an isolated research checkout based on the verified line or a verified descendant. Give the six modules stable names under NormalityChecker, update imports and the audit root, and move standalone axiom reports to the project audit. Review any private-helper imports against the pinned toolchain.
2. Register only accepted conclusions, distinguishing finite estimates, the limit, and paper consequences. Update the survey, declaration index, barrier and evidence notes. Retain every permanent identifier and all 50 constants. No benchmark status change is proposed. Leave the manuscript archive alone.
3. On Hail run lake build, index refresh, Audit.lean, all affected leanchecker replays, the full verification script, registry, portal, atlas, inventory, benchmark, paper history and pin checks, site tests and strict build per the prior receipt. Inspect any changed rendered README formulas at wide and narrow widths. Freeze and reverify the mathematical tree before a checkpoint and receipt-only commit.
4. Repository integration and a remote branch push require the separate authority described in the brief. There is no Phase 66 commit, permanent new proof URL, tag, PR, merge or public announcement in this delivery.
