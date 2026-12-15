# Lambert digit laws at parameter 2<sup>*k*</sup> · proof bridge and exact replay

This folder connects five Lambert sums to Stefan Ringer's pinned Lean release and replays every numerical bound the project uses. It contains the local Lean proofs, the lock file, the replay drivers, the certificate checkers, their committed outputs and deliberate failures. The external release is not vendored.

## The result

For an integer *B* ≥ 2 write

```math
E(B) = \sum_{n \ge 1} \frac{1}{B^n - 1}.
```

*E*<sub>odd</sub>(*B*) keeps only odd *n*. *E*<sub>+</sub>(*B*) uses the denominator *B*<sup>*n*</sup> + 1. *E*<sup>\*</sup>(*B*) and *E*<sub>+</sub><sup>\*</sup>(*B*) keep only squarefree *n* in *E* and *E*<sub>+</sub>. The restriction applies to the original summation index *n*, not to the exponents after expanding each summand. *E*(2) is the Erdős–Borwein constant.

**Theorem (conditional on the external arithmetic transfer).** Let *X* be one of the five numbers at parameter *B* = 2<sup>*k*</sup> for a fixed integer *k* ≥ 1.

1. Every finite binary word has a positive natural limiting frequency in the binary expansion of *X*.
2. The limiting frequency of the binary digit 0 exists and exceeds 1/2.
3. Hence *X* is not simply normal in base 2<sup>ℓ</sup> for any ℓ ≥ 1.

At *k* = 1 the limiting zero frequencies lie in the following intervals.

| Number at *B* = 2 | Binary zero frequency | Evidence for this interval |
|---|---|---|
| *E*(2), ordinary | [0.50754291, 0.50754579] | Kernel-verified with external imports: `Five.ordinary_endpoint` using Ringer's closed theorem |
| *E*<sub>odd</sub>(2), odd indices | [0.510826248421, 0.510826610768] | Paper proof: external transfer plus exact certificate |
| *E*<sub>+</sub>(2), plus | [0.522164474511, 0.522166157499] | Paper proof: external transfer plus exact certificate, supporting Lean witness |
| *E*<sup>\*</sup>(2), squarefree indices | [0.5140071734829, 0.5140071734830] | Kernel-verified with external imports: `Five.squarefree_endpoint` using Ringer's closed theorem |
| *E*<sub>+</sub><sup>\*</sup>(2), squarefree plus | [0.532339118328, 0.532339118470] | Paper proof: external transfer plus exact certificate |

Separately, Ringer's Lean statements give, for every integer *B* ≥ 2, that each of the five numbers at parameter *B* is normal in base *B* exactly when *B* is not a power of two (`Five.named_phaseDiagram`). That classification does not decide whether a single digit is biased.

The limiting binary extreme interval discrepancy, sup *H* − inf *H* for *H*(*t*) = μ([0, *t*)) − *t*, lies in [0.133510888463, 0.135868337935] for *E*(4), [0.257659854724, 0.259966238282] for *E*(8) and [0.029639844263, 0.031592969419] for *E*<sup>\*</sup>(2). These are bounds for a limit, not convergence rates or optimizing intervals.

## Who established what

| Contribution | Source | Date |
|---|---|---|
| Joint arithmetic transfer from the Lambert coefficients to Poisson column laws, direct digit laws for *E*(2) and *E*<sup>\*</sup>(2), the plus word law (Corollary 3.15), the base classification and the Lean release | Stefan Ringer, [*The Erdős–Borwein constant and the digits of Lambert series*, Hexagon 2612.01141v1](https://hexagonmath.org/2612.01141v1) ([PDF](https://hexagonmath.org/pdf/2612.01141v1), [Lean and paper source at `c71cbfc0`](https://github.com/StefanRinger/erdos-borwein-lambert-digits/tree/c71cbfc0124c4b0a50bb669d94f092af56ac11f6)). Preprint, not peer reviewed. | 10 December 2026 |
| All-scale two-point correlation estimate used by the transfer | Ringer's Appendix E. His paper attributes the underlying graph machinery to an unrefereed OpenAI manuscript and cites further published inputs. Follow his acknowledgments for the exact upstream credits. | 10 December 2026 |
| Poisson carry model for *E*(2) with one-bit interval [0.492450290, 0.492460864] | This project, [Phase 17, CC-49](https://github.com/eldernos/MathematicsResearch/blob/17e57702e4cbd6b66a9157636b30ab3802116a4b/notes/phase17/erdos-borwein-bias.md#L26). A model calculation; it did not prove the arithmetic transfer. | 25 November 2026 |
| Local Lean construction of the five coefficient data, the series identities and the bridge to Ringer's exports; the odd, plus and squarefree-plus bias deductions; the all-stretch argument; the discrepancy enclosures; two independent numerical certificates | This project, internal AI-assisted review (December 2026) | 13–14 December 2026 |

Ringer's ordinary one-bit interval [0.49245421, 0.49245709], the complement of Theorem A, lies inside the Phase 17 model interval. The two limiting marked laws are identical by construction (step 5 below). The dates are a record. They establish neither priority nor influence. No independent human peer review of this folder has occurred. Cross-model review is internal AI review, not human peer review.

## Proof map

Labels: **K** kernel-verified in this replay, **E** external theorem (Ringer, Lean replayed from imports), **P** paper proof by this project, **C** finite certificate checked by two programs.

| # | Step | Label | Where |
|---|---|---|---|
| 1 | Each named sum equals the integer power series with coefficients *g*(*m*), absolutely summable, every *B* ≥ 2 | K | `Five.series_identity` in [Rearrangement.lean](lean/Rearrangement.lean); `Five.named_eq` |
| 2 | *g* is multiplicative. For *m* = 2<sup>*v*</sup>*q* with *q* odd, the factor at 2 is *v*+1, 1, 1−*v*, 2<sup>[*v*>0]</sup>, and for squarefree plus 1, 0, −2 when *v* = 0, 1, ≥ 2. Odd primes give *j*+1, or 2<sup>[*j*>0]</sup> in the squarefree rows | K, C | `Five.coefficient_identity` in [Expansion.lean](lean/Expansion.lean); [coefficients.py](checkers/coefficients.py) brute force to *m* ≤ 4096 |
| 3 | These coefficients form valid local data with *c* = 2, *r* = *k*, *t* = 1, *S*<sub>0</sub> = {2}, including the zero convention and size bounds | K | `Five.raw`, `Five.coefficients` in [Five.lean](lean/Five.lean) |
| 4 | Aligned base-2<sup>*k*</sup> word frequencies converge to the model law, all words have positive mass, the law has no atoms, and the base classification | E, K | Ringer Theorem 3.6, 3.13; `Five.named_positiveLaw`, `Five.atomless`, `Five.named_phaseDiagram` in [Bridge.lean](lean/Bridge.lean) |
| 5 | The column law equals the fractional part of *T* = Σ<sub>*i*≥1</sub> 2<sup>−*i*</sup>*S*<sub>*i*</sub>, with *S*<sub>*i*</sub> independent compound Poisson sums of intensity 1/*k*. After removing zero marks the intensity is 3/(4*k*) in the two plus rows | P, C | Reindex *i* = *kj* − ρ; Ringer (3.12); zero-mark density 1/4 checked in coefficients.py |
| 6 | From aligned base-2<sup>*k*</sup> words to all binary offsets: doubling preserves the law, so the *k* shifted subsequences share one limit | P | Mathematics, §4 of the audit (summarized below) |
| 7 | Binary zero bias implies failure of simple normality in every base 2<sup>ℓ</sup>: simple normality would force ℓ/2 ones per aligned block | P | Short argument below |
| 8 | Zero probability exceeds 1/2 for 1 ≤ *k* ≤ 19 | C | Two independent exact programs, 95 of 95 rows, [comparisons.csv](data/comparisons.csv) |
| 9 | Zero probability exceeds 1/2 for *k* ≥ 20; a parity argument already covers *k* ≥ 14 | P | Analytic tail below |
| 10 | Plus series at *k* = 1: strict bias by a 49-state potential | C, K (finite part) | [SignedWitness.lean](lean/SignedWitness.lean), [signed_witness.py](checkers/signed_witness.py) |
| 11 | Ordinary and squarefree endpoints for the original sums at *B* = 2 | K | `Five.ordinary_endpoint`, `Five.squarefree_endpoint` in [Controls.lean](lean/Controls.lean), with *E*<sup>\*</sup> coefficient 2<sup>ω(*m*)</sup> = Σ<sub>*n*∣*m*</sub> μ(*n*)<sup>2</sup> (`Five.star_coeff`) |
| 12 | Three discrepancy enclosures and convergence of the empirical distribution functions | C, P | Grid certificates in [data/blind](data/blind); CDF argument below |

**Step 6.** Let *y*<sub>*n*</sub> = {2<sup>*n*</sup>*X*}. Ringer's word limits give the law μ of *y*<sub>*kj*</sub>. Doubling discards the integral first column and shifts the independent columns, so μ is invariant under *t* ↦ 2*t* mod 1. The continuous maps *t* ↦ 2<sup>ρ</sup>*t* for 0 ≤ ρ < *k* carry each aligned subsequence to the same limit, and averaging gives the full binary orbit law. Atomlessness removes every dyadic endpoint.

**Step 9.** Let δ = 1, or 3/4 in the plus rows. Conditioning on the independent leading column gives *p*<sub>0</sub> − 1/2 = e<sup>−2δ/*k*</sup>(*P*<sub>even</sub> − 1/2), where *P*<sub>even</sub> is the probability that ⌊*T*⌋ is even. An odd carry needs *T* < 0 or *T* ≥ 1. With E|*U*| < 4, Markov's inequality bounds this by 4/*k* in the nonnegative rows and by 1/3 + 7/(3*k*) in the signed rows, so the bias holds from *k* = 14. A separate first-occupied-column argument gives Pr(*T* < 0) + Pr(*T* ≥ 1/2) < 1/3 + 10/(3*k*) ≤ 1/2 for *k* ≥ 20. The finite range 1 ≤ *k* ≤ 19 is certified directly.

**Step 12.** The limit law is continuous, so empirical distribution functions converge uniformly and the arithmetic discrepancies converge to the model discrepancy. Missing mass *m* and tail error ε cost at most *m* + 2ε in either direction, and a depth-*d* grid adds at most 2<sup>−*d*</sup> at each extremum.

**Limits of large stretch.** Take the digit limit first, then *k* → ∞. The zero frequency tends to 1 in the three nonnegative rows and to 2/3 in the two signed rows. The limiting discrepancy tends to 1 in all five. Every fixed *k* still has discrepancy strictly between 0 and 1.

## The 95 comparisons

Two exact programs compute the zero and one probabilities for every case and 1 ≤ *k* ≤ 19, and three grid discrepancies. [Lambert-check.py](checkers/Lambert-check.py) is the supplied checker with trailing output spaces removed. Local source files omit redundant terminal blank lines. The original audit hashes describe the earlier copies. [blind.py](checkers/blind/blind.py) was written by a separate worker from the definitions alone, using a different prime tail, column construction and carry coupling. [compare95.py](checkers/compare95.py) verifies with rational arithmetic:

- 95 of 95 blind zero intervals and 95 of 95 one intervals lie wholly inside the supplied ones, and 3 of 3 discrepancy intervals;
- exact complementation and a zero lower bound above 1/2 in every row of both tables;
- Ringer's two direct intervals lie inside the supplied ones and meet the blind ones. For *E*(2) the blind interval [0.507543991418, 0.507544901147] lies inside Ringer's. For *E*<sup>\*</sup>(2) Ringer's interval is the narrower one.

All endpoints are outward rounded. Truncation only removes nonnegative mass, and missing mass is never renormalized. Negative carries use the floor, so a tiny negative tail has carry −1.

**Signed endpoints at *k* = 1.** Plus: zero [0.522164474511, 0.522166157499], one [0.477833842501, 0.477835525489]. Squarefree plus: zero [0.532339118328, 0.532339118470], one [0.467660881530, 0.467660881672]. The 49-state certificate independently gives Pr(⌊*T*⌋ even) ≥ 2027969581/4000000000 > 1/2 for the plus row, and *p*<sub>0</sub> − 1/2 = e<sup>−3/2</sup>(Pr(⌊*T*⌋ even) − 1/2) > 0.

## Lean bridge

The six local modules compile against Ringer's release at the commit in [LOCK.toml](LOCK.toml), with Lean 4.34.1 and Mathlib `d13f23b7`. The project itself uses a different Lean version. The ordinary project build does not import these files.

| Declaration | What it states |
|---|---|
| `Five.named_eq` | each original sum equals the release's integer series for the constructed data |
| `Five.named_positiveLaw` | at *B* = 2<sup>*k*</sup>, every base-*B* word has a positive natural limiting frequency |
| `Five.atomless`, `Five.notNormal` | the limit law has no atoms; the number is not normal in base 2<sup>*k*</sup> |
| `Five.named_phaseDiagram` | normal in base *B* exactly when *B* is not a power of two, every *B* ≥ 2 |
| `Five.plus_named`, `Five.plus_named_law` | the release's own plus constant is the plus sum here, with its word law |
| `Five.ordinary_endpoint`, `Five.squarefree_endpoint` | natural zero frequency of *E*(2) and *E*<sup>\*</sup>(2) converges into the stated interval |
| `SignedWitness.rows`, `even_lower`, `bias` | the finite 49-state inequality and its implication from explicit probabilistic hypotheses |

Every report lists only `propext`, `Classical.choice` and `Quot.sound` (`SignedWitness.rows` only `propext`). No local axiom, `sorry` or native evaluation is used.

**Not kernel-verified here.** The hypotheses of `SignedWitness.bias` are not discharged in Lean: the probability measure for the truncated transition matrix, its parity and moment identities, and their composition with the arithmetic digit limit are paper steps. The offset transfer (step 6), the odd, plus and squarefree-plus strict biases, the all-stretch estimates and the discrepancy enclosures are paper proofs with certificates. Neither the full five-family bias theorem nor the discrepancy bounds is proved end to end in Lean.

**Inherited formal evidence.** An earlier internal audit of the same release (14 December 2026) bound 6,204 in-release source hashes to rebuilt objects. Of these, 5,250 compiled hashes matched the author's receipt. All 954 mismatches contain the build path, but that association does not prove byte identity. It reproduced 11 of 11 selected alias types and axiom sets, replayed five release modules from imports and ran one fresh replay of `LambertDigits.Distribution.FullyActive` (1,869 release modules plus dependencies). This folder repeats the five module replays and the local compilation. It does not claim 6,204 fresh kernel replays.

## Replay

**Numbers** (Python 3 standard library, any platform with bash):

```bash
bash scripts/replay-numerics.sh /new/empty/dir
```

It checks [SHA256SUMS](SHA256SUMS), runs the blind tests, solver and grid audit, the supplied checker, the signed certificate, the comparison and the coefficient check under both `python3 -I -B` and `python3 -I -B -O`, and compares every output byte for byte with [data](data). The blind solver takes about a minute.

**Lean** (Linux, elan):

```bash
git clone https://github.com/StefanRinger/erdos-borwein-lambert-digits release
git -C release checkout c71cbfc0124c4b0a50bb669d94f092af56ac11f6
(cd release/lean && lake exe cache get || true)   # optional; release modules still build from source
bash scripts/replay-lean.sh release/lean /new/empty/dir --build
```

The driver checks the commit, toolchain, compiler commit and all nine dependency revisions against [LOCK.toml](LOCK.toml) and the release manifest. It builds or confirms the targets, compiles each local module with `lean -o`, rejects any error, `sorry` or axiom outside the allowed list, runs `leanchecker --verbose` on each module and replays five release modules with [ExactReplay.lean](scripts/ExactReplay.lean). A first build of the release and Mathlib takes hours. Without `--build` the targets must already be up to date.

**Deliberate failures.** Each must be rejected, and each replay reports the rejection:

| Test | Expected rejection |
|---|---|
| [WrongSign.lean](negatives/WrongSign.lean): squarefree-plus factor +2 at *v* = 2 | does not compile ([Positive.lean](negatives/Positive.lean) proves the true value with the same tactic) |
| [OffByOne.lean](negatives/OffByOne.lean): ordinary odd-prime factor 1 at *j* = 1 | does not compile |
| [AxiomCanary.lean](negatives/AxiomCanary.lean) | compiles; the axiom gate rejects it |
| [SorryCanary.lean](negatives/SorryCanary.lean) | the `sorry` gate rejects it |
| coefficients.py: wrong sign, plus factor 2 − *v*, squarefree restriction on the exponent | first mismatch at *m* = 4, 1, 4 |
| compare95.py `--negative`: an endpoint moved by 10<sup>−12</sup>; a row without zero bias | complement check; bias check |

**Recorded replay, 14 December 2026.** On Linux x86-64 with Python 3.14.4 and Lean 4.34.1 (compiler `5045d005`), both drivers exited 0 from fresh output directories. Lean: all pins matched, 15,127 target jobs were up to date, the six local modules and the positive control passed compilation, axiom gate and `leanchecker`, the five release modules replayed from imports, and all four Lean negatives were rejected. Numbers: normal and optimized outputs matched the committed data and each other byte for byte, and all five numerical negatives were rejected. The external release was built from source earlier in a private dependency cache. This replay reused a copy of that cache and did not rebuild Mathlib.

## Reuse scope

- Cite Ringer for the transfer, the direct *E*(2) and *E*<sup>\*</sup>(2) laws, the plus word law and the base classification. Keep his preprint status.
- The two named endpoints are kernel-verified relative to the pinned release. The other three intervals and every *k* ≥ 2 bias are project paper deductions from his Theorem 3.6 with exact certificates.
- Finite certificates cover exactly the 95 listed rows and three discrepancies. No digit sample is evidence.
- When B is not a power of two, the matching-base classification gives normality in base B. It does not in general give a binary digit law for that same value. The numerical tables here concern only dyadic parameters.
- The critical squarefree mean follows by summation in [the companion proof](../README.md).

## Files

[lean](lean) local proofs · [negatives](negatives) deliberate failures · [checkers](checkers) numerical programs · [data](data) committed outputs and the [95-row table](data/comparisons.csv) · [scripts](scripts) replay drivers · [LOCK.toml](LOCK.toml) pins · [SHA256SUMS](SHA256SUMS) digests of every file except this README.
