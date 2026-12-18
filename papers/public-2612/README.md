# Three preprints posted in December 2026

Christopher Anderson posted these three preprints on alphaXiv (AI Track, alphaXiv non-exclusive hosting license). All three were live on 15 December 2026. alphaXiv screening is not peer review. Cross-model review is not independent human peer review.

| Preprint | Public record | Posted PDF | SHA-256 of the upload copy | Results |
| --- | --- | --- | --- | --- |
| Normal subsums of the logarithm series at iterated-logarithm cost, version 1.4 | [2612.normal-subsums-logarithm](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm) | [paper.pdf](normal-subsums/paper.pdf), 16 pages | `670a4264ecae882e70c2b856f187807035ab854d085146df43b15cdd9c9c411d` | [LS-12](../../docs/results.md#ls-12), [LS-13](../../docs/results.md#ls-13), [LS-14](../../docs/results.md#ls-14); [Phase 75 notes](../../notes/phase75/Results.md) |
| Normal subsums for every nonempty proper union in a partition of the logarithm series | [2612.normal-partitions-logarithm](https://www.alphaxiv.org/abs/2612.normal-partitions-logarithm) | [paper.pdf](normal-partitions/paper.pdf), 8 pages | `6cec5091ce53b23d8618691c1636af8d3f6de69f21670c1d3e8a9ae9a13c2df0` | [LS-15](../../docs/results.md#ls-15), [LS-16](../../docs/results.md#ls-16); [Phase 76 notes](../../notes/phase76/Results.md) |
| First-order discrepancy of the Copeland–Erdős decimal, version 1.1 | [2612.copeland-erdos-discrepancy](https://www.alphaxiv.org/abs/2612.copeland-erdos-discrepancy) | [paper.pdf](prime-decimal/paper.pdf), 12 pages | `db3d5faaae1c604884ff866b66d5552b9dd70577592083441e4627a370ffb8e5` | [CC-70](../../docs/results.md#cc-70); [Phase 76 notes, §5](../../notes/phase76/Results.md#5-the-prime-decimal-first-order-profile); [programs](../../notes/phase76/prime-first-order/README.md) |

The directory also holds the posted copy of a fourth December preprint, [A sharp lower bound for the gap from maximal discrepancy of radix orbits, with applications to π and log 2](https://www.alphaxiv.org/abs/2612.radix-discrepancy-gap) (Paper S, posted 12 December 2026): [radix-discrepancy-gap/paper.pdf](radix-discrepancy-gap/paper.pdf), 11 pages, SHA-256 `5c12216b0474a199b77905f7f2a2cfbed93f5cf32e29619c3b947c6ef703439e`. Its source is the internal draft [candidate-s-radix-discrepancy-gap-v1](../candidate-s-radix-discrepancy-gap-v1), whose PDF differs from the posted one in the page-1 byline ([GF-524](../../docs/results.md#gf-524)).

All four posted copies are carried in release [`manuscripts-v2.1.0`](../RELEASES.md).

Each `paper.pdf` is the owner's local upload copy, imported byte for byte. Its hash matches the one recorded when the papers were posted. A later conversion on the platform was not compared. These files are the record of what was posted. Nothing in this directory is to be edited. A revision goes in a new directory and is recorded in [alphaxiv-records.toml](../alphaxiv-records.toml).

## Relation of each posted PDF to its source

The posted PDFs were assembled after typesetting, so none of them is byte-identical to a build of its source. The extracted text was compared page by page for this import.

- **Normal subsums.** The source is in [normal-subsums/source](normal-subsums/source): `Iterated.tex`, `Extensions.tex`, `Joint.tex`, the reproducible `build.sh` and `CHANGELOG.md`. `Iterated.pdf` is the TeX build, SHA-256 `d87f6fd7…`. The posted PDF has the same 16 pages and the same text, except that the author's name was added under the title on page 1.
- **Normal partitions.** This paper was typeset with Matplotlib, not TeX. The page content is [partition.txt](normal-partitions/source/partition.txt), and it is drawn by the helper [layout.py](normal-partitions/source/layout.py) (`python layout.py partition.txt`, Matplotlib 3.10.1, STIX and DejaVu fonts). The posted PDF records Matplotlib 3.10.1 as its producer. It was not rebuilt for this import.
- **Prime decimal.** The source is in [prime-decimal/source](prime-decimal/source): `Primes.tex`, `build.sh`, the exact checker `verify.py`, the policy search `Constants.py` and `README.md`. `Primes.pdf` is the TeX build: 9 pages, headed "private manuscript v1.0", with an anonymous byline. The posted PDF has the same text on pages 1–9 with three changes. The page headers read "preprint / v1.1", the author's name replaces "Anonymous", and page 1 points to three appended pages, 10–12, of digit intervals and global bounds. The source and `README.md` are kept as built, including their v1.0 wording. The appended pages are in the posted PDF only. Their table comes from the endpoint computations of the Phase 76 prime review.

The scripts that stamped bylines and appended pages are not imported. They depend on a local helper module that is not in the repository.

## Verification bundle

[Preprint-Verification.zip](Preprint-Verification.zip), SHA-256 `45a166e902a0d91e1b40e83b9989d1f1d90868e0f7201fccf89fa537bd9ccf7b`, is the companion code bundle the owner prepared, kept byte for byte. It contains:

- nine Lean modules: `Phase75Bridge`, `Phase75Cancel`, `Phase75Diagonal`, `Phase75Gram`, `Phase75Normal`, `Phase76Pool`, `Phase76Partition`, `Phase76Union` and `Phase76Thin`;
- an inventory driver and a `replay.sh`;
- four prime programs, with `lean-toolchain`, `LICENSE-code` (MIT), `README.md` and `SHA256SUMS`.

The library versions of these modules are in [NormalityChecker](../../NormalityChecker). The bundle does not redistribute Mathlib or the cited literature.

## Post-posting check

The Phase 77 review compared the three upload copies with their proofs and formal statements. It found no substantive error that would require a public correction. It also drafted optional wording for a future revision:

- in Partitions, state the shell inequality *M* ≥ *p*<sup>16*R*</sup> > *m*<sub>*u*</sub> + *m*<sub>*v*</sub> explicitly;
- in Subsums, say that the additive constant may depend on *D*;
- in Prime decimal, point to the supplement for the enclosures, and replace an internal identifier with the Champernowne comparison.

The Phase 77 repair ([LS-19](../../docs/results.md#ls-19), [Phase77Repair.lean](../../NormalityChecker/Phase77Repair.lean)) is not an erratum to the Partitions preprint. [Section 4 of the Phase 77 notes](../../notes/phase77/Results.md#4-repairing-a-thin-partition) says that it and the earlier all-pattern statement are alternatives. The repair makes every class thin, but only for patterns that are eventually constant on the residual class.

[SHA256SUMS](SHA256SUMS) lists every file in this directory except this README.
