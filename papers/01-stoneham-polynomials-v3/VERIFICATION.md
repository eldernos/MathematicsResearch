# Verification of Paper I, version 3.0

## Reproduce

Run `python3 -B independent_check.py` from this directory. Only the Python standard library is required. In a checkout of 3a5340bcc04018353848c9b7a4bef005eb28b91f run `lake env lean papers/01-stoneham-polynomials-v3/check.lean` after preparing the imported modules and copying this revision directory into the checkout. For the historical computations through degree 120, degree 128 and the old sixteen pairs, the posted edition records the executable flags and observed outputs. [Posted verification record](../01-stoneham-polynomials-v2/VERIFICATION.md)

| Evidence label | Assertion in this revision |
|---|---|
| Kernel-verified | The qualitative coprime c>2 scalar and joint theorems, inherited special cases, and the generic normality implication under retention. |
| Lean-supported paper proof | Normality for every rational polynomial of the three new individual degrees and nine new degree families. The explicit scalar exponent in the ordinary case also uses written analysis. |
| Paper proof | Digit recurrence, stronger variation bound, cubic reduction, cyclic descent, compactness of cuts and the uniform witness for each fixed degree. |
| Finite certificate | Complete interval partitions, six closed row sets, primality checks and three exhaustive modular subgroup tests. |
| Conditional | The generic implication requires retention. Whole-degree normality outside the established degrees follows if its full-shell nonvanishing test is supplied; the open-plateau criterion in §5 is also sufficient. |
| External input | Prior S08 and Manai statements for historical comparison. The quantitative section uses the cited exponential-sum literature and Erdős–Turán. The nine new families use no external analytic theorem beyond the verified transfer. |
| Open | The all-degree classification and normality of α(b,2)² − 2α(b,2) at each fixed odd radix. |

The Hail statement check used `cd ~/phase62-multibase-verified.lKYRE0 && PATH=$HOME/.elan/bin:$PATH lake env lean /tmp/paper-i-v3.CZgUNK/papers/01-stoneham-polynomials-v3/check.lean` (exit 0). The 83 transitively imported repository source modules, Lean toolchain and Lake manifest match publication base 3a5340bcc04018353848c9b7a4bef005eb28b91f byte for byte. This was a targeted check with prepared Lean objects. Seventeen declarations passed the axiom filter allowing propext, Classical.choice and Quot.sound. The Boolean descent31 check reports propext only, and its word theorem reports propext and Quot.sound. The earlier full-kernel checkpoint is documented in the [posted verification map](../01-stoneham-polynomials-v2/VERIFICATION.md).

### Full Phase 44 producer on Hail

Working directory `/tmp/paper-i-v3.CZgUNK` contained byte-for-byte copies of `scripts/phase44_general_discovery_sol.py` and its `phase44_classical_intrinsic_sol.py` dependency from the publication base. The degree-256 option was enabled explicitly. Wall times are seconds as recorded by GNU time.

```sh
cd /tmp/paper-i-v3.CZgUNK
/usr/bin/time -f 'elapsed=%e exit=%x' python3 -Bu phase44_general_discovery_sol.py --degree-256
```

```text
G1/G5 mixed cubic frequency and signed gap identities
G2 exact local drift and order-two core replay
G3–G5 Euler residue laws and zero-row replays
H1 discrepancy in units of 10^-24: 211806683357029269532497 211806683357029269532498
H2 substitution frequencies and extremal prefixes
H3 composite single-clock unit fibers in radices 3 and 243
H4 weighted Stern/Gould and Gould discrepancy at all odd powers in the replay
J two closed degree-four descent orbits and reciprocal comparison barrier
J degree 256: 582 dyadic cells, loss 1801..2049, maximum at 2129/2048
elapsed=215.00 exit=0
```

### Earlier producers on Hail

From the same directory (with the four named modules copied from `scripts/`), the following standard-input invocation ran their Stoneham entry points. The Phase 45 sample cuts are supplementary to its exhaustive subgroup tests and the all-r proof.

```sh
/usr/bin/time -f 'elapsed=%e exit=%x' python3 -Bu - <<'PY'
import phase40_cyclotomic_classical_sol as a
import phase41_stoneham_classical_sol as b
import phase42_joint_crossapp_sol as c
import phase45_hj_phases_chains_sol as d
a.check_dyadic()
b.check_stoneham()
c.check_dyadic_mass()
c.check_cyclic_descent()
d.stoneham_retention_replay()
PY
```

```text
K3 dyadic: 65 (leaves, min loss, max loss, first maximizer) (198, 333, 403, Fraction(131073, 131072))
K3 dyadic: 96 (leaves, min loss, max loss, first maximizer) (259, 550, 650, Fraction(2127, 2048))
K3 dyadic: 129 (leaves, min loss, max loss, first maximizer) (414, 783, 916, Fraction(524289, 524288))
M1: three closed nonzero orbits ((3, 2731, 1270), (4, 43691, 67643), (4, 262657, 42454)) and the third-order zero residue
Degree 130: 331 leaves, losses 791..920, first maximum at 259/256
Cyclic descent: degree 4, prime 178481, 27100 nonzero reachable rows
Stoneham retention verified at 9 cuts per family for r=1,2,3
elapsed=308.08 exit=0
```

### Standalone checker on Hail

```sh
cd /tmp/paper-i-v3.CZgUNK
/usr/bin/time -f 'elapsed=%e exit=%x' python3 -Bu independent_check.py
```

```text
degree 129: 389 cells, losses 783..916, first maximum 524289/524288
degree 130: 381 cells, losses 791..920, first maximum 259/256
degree 256: 582 cells, losses 1801..2049, first maximum 2129/2048
seed (3,2731): 1270 reachable rows, all nonzero
seed (4,43691): 67643 reachable rows, all nonzero
seed (4,262657): 42454 reachable rows, all nonzero
seed (4,178481): 27100 reachable rows, all nonzero
seed (4,616318177): 109562 reachable rows, all nonzero
seed (4,164511353): 147977 reachable rows, all nonzero
cubic seed 1103: subgroup order 29, 900 nonzero tests
cubic seed 2089: subgroup order 29, 900 nonzero tests
cubic seed 178481: subgroup order 23, 576 nonzero tests
elapsed=268.38 exit=0
```

The standalone checker applies the same Kraft bound to all three degrees. The original checkers used different state bounds for 129 and 130. Both implementations prove coverage of the full octave and agree on all three pairs of extrema and all first maximizing cuts.

## Typesetting

On Hail, with the repository layout and the TinyTeX bin directory on PATH, running `bash papers/build.sh 01-stoneham-polynomials-v3` twice from fresh disposable copies (`SOURCE_DATE_EPOCH=1795547923 FORCE_SOURCE_DATE=1 TZ=UTC`) produced byte-identical 19-page US Letter PDFs (496,856 bytes, 0 final-pass warnings/overfulls, 0 BibTeX warnings, SHA-256 `ad8cf6c98a5149779de342afbc498654ac6a82b4e5286f2a45d258465e3f0eb7`). [Paper](paper.pdf)

## Lean source lines

All PDF Lean targets were checked at their pinned source lines. The inherited anchors also resolve at checkpoint e4809cf561573aef588e6ffc491a35cdb79fd9ec.

| Module | Source line and declaration |
|---|---|
| AlternateBaseStoneham | 385 square_nonnormal_48 |
| DyadicMassCells | 151 quartic_grid_profile |
| DyadicQuartic | 16 shiftedBinaryPower, 80 binary_polynomial_normal_of_retention, 109 quartic_polynomial_normal |
| ParameterTwoQuadraticOrbits | 16 normal_iff_upper_denominator |
| ParameterTwoSquare, ParameterTwoSquareProfile | 20 square_normal, 155 exact_profile, respectively |
| PeriodicPolynomialMass | 28 periodicGeometricValue_not_isIntegral, 174 periodic_upper_mass_nonzero |
| PeriodicPolynomialNormal | 145 coprime_polynomial_normal, 166 coprime_polynomial_statement_checked, 170 coprime_joint_powers |
| Phase16StonehamBounds | 126 quadratic_upper_den_eq_quadZ |
| Phase17DiscrepancyBounds | 311 jointUniform_of_echelon_degrees, 563 descent31Check_true, 579 descent31_all_words_nonzero |
| QuantitativeCompositeDenominators | 52 polynomial_prefix_denominators |
| QuantitativeStonehamDiscrepancy | 237 dyadic_prefix_bound |
| QuantitativeStonehamExponents | 12 differencing_margin |
| QuantitativeStonehamGaps | 86 clean_length_moment |
| QuantitativeStonehamSupport | 49 discrepancy_of_denominator_range |
| QuantitativeStonehamTail | 104 product_tail_bound |
| SmoothOrbit | 207 fixed_support_orbit_estimate |
| StonehamOddDegree | 63 odd_prime_power_degree_polynomial_normal |
| StonehamPolynomial | 107 same_prime_sum_normal |
| StonehamPolynomialRetention | 14 RetainsDenominator, 161 rational_sum_normal_of_retention |
| StonehamSquare | 251 exact_profile |
| StonehamStatements | 31 CoprimePolynomialNormality |
