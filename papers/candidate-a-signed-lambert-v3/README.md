# Candidate A, version 3.0 · Signed Lambert series (unreleased candidate)

**Status:** unreleased candidate, 14 December 2026. Not a GitHub release, not an alphaXiv posting, not a journal publication. It supersedes the unreleased candidate v2.0 (`../candidate-a-signed-lambert-v2/`), which stays unchanged, as does v1.0.

**Main result (Part I).** Let *B* = 2<sup>*k*</sup> with *k* ≥ 1. Consider five sums, each indexed by *n* ≥ 1: *E*(*B*) = Σ 1/(*B*<sup>*n*</sup> − 1), *E*<sub>odd</sub>(*B*) (odd *n* only), *E*<sub>+</sub>(*B*) = Σ 1/(*B*<sup>*n*</sup> + 1), and *E*\*(*B*) and *E*<sub>+</sub>\*(*B*) (squarefree *n* only). The binary expansion of each value has a limiting word law in which every finite word has positive frequency. In that law the digit zero has frequency strictly greater than 1/2. So none of the five values is simply normal in any base 2<sup>ℓ</sup>. This depends on the arithmetic transfer in Stefan Ringer, *The Erdős–Borwein constant and the digits of Lambert series*, Hexagon 2612.01141v1 (Theorem 3.6). That preprint also proves the *E* and *E*\* intervals at *B* = 2 and the *E*<sub>+</sub> word law.

| *B* = 2 | Binary zero frequency | Interval due to |
|---|---|---|
| *E* | [0.50754291, 0.50754579] | Ringer, Thm A |
| *E*<sub>odd</sub> | [0.510826248421, 0.510826610768] | this paper |
| *E*<sub>+</sub> | [0.522164474511, 0.522166157499] | this paper (law: Ringer, Cor 3.15) |
| *E*\* | [0.5140071734829, 0.5140071734830] | Ringer, Cor 3.14 |
| *E*<sub>+</sub>\* | [0.532339118328, 0.532339118470] | this paper |

Part II is v2's signed-weight method, which does not use Ringer's transfer. Its scope statements have been corrected.

## Files

- `paper.tex`, `byline.tex`, `references.bib`: the source. Ringer's entries are `Rin26` and `Rin26Lean`.
- `data/stretch-1-19-zero-intervals.csv`: the outward enclosures for 5 rows × 19 stretches from the second implementation, plus three discrepancy rows. `data/lowstretch-table.tex` is generated from it and inlined into Table 4.
- `checks/replay_certificates.py`: the v2 checks plus the Part I checks, including deliberate-failure controls.
- `metadata.toml`, `LEDGER.md` (claim ledger), `VERIFICATION.md` (verification map), `CHANGES.md` (version history and the internal review and response).

## Reproduce

```bash
python3 -I checks/replay_certificates.py
SOURCE_DATE_EPOCH=1795547923 FORCE_SOURCE_DATE=1 latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex
```

Finite computations here certify properties of the limiting probability models. They are not measurements of digit prefixes. Cross-model review is not independent human peer review.


[Updated verification map and review response](VERIFICATION.md)
