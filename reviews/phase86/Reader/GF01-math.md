# Phase 86 G2 mathematical review of GF-01–GF-120

Reviewed the 120 summaries at `5e1a73305135da63baa3c482d9ce3e201b3d8d7e` against each registry statement and scope, under [dispatch G2](../../../docs/phase86-dispatch.md#g--a-results-library-people-can-read). The checkout matched the full SHA and was clean at intake. This is a specialist comparison of the blurbs with the recorded claims. It does not reprove the inputs. Cross-model review is not independent human peer review.

**Verdict.** 114 summaries pass. Six need replacements, recorded in editorial patch `GF01-math.json` (see [integration](README.md)). The replacements restore a lost construction distinction, two Ostrowski indices, an interval endpoint, and three unrefereed-source qualifications. After those edits, every assigned identifier has a summary that keeps the selected conclusion, its decisive hypotheses, and any provisional dependence used by that conclusion.

A blurb may select one consequence of a multi-part record. Selection is accepted when the surviving claim keeps its own hypotheses. Finite computations in this range are cited only as checks inside paper or Lean-supported records; none of GF-01–GF-120 has status `computation`.

## Extra pass: provisional sources

The pinned register marks four records in this range as provisional: GF-43, GF-53, GF-56 and GF-69. Three further selected claims use the Matomäki–Radziwiłł preprint or the Tao–Teräväinen preprint even though the registry omits `input_sources` on those records: GF-29, GF-74 and GF-79.

| ID | Selected claim | Provisional check |
| --- | --- | --- |
| GF-29 | Lower binary frequency `1/40000` for Euler’s square | **Fix.** The written bound uses Matomäki–Radziwiłł Corollary 1.2(ii) from the 2020 preprint. The current blurb states the bound with no source qualification. |
| GF-43 | Lower frequency `1/(3π)` for constant words | Pass. The blurb names the Matomäki–Radziwiłł preprint used for carry control. |
| GF-53 | Sharpness of `1/(3π)` in the first-order class | Pass. The blurb names the same preprint and does not claim a better unconditional bound. |
| GF-56 | Unconditional `7/12` windows, then shorter GRH windows | **Fix.** The first sentence is the unconditional window theorem. The second sentence uses Dirichlet GRH from an unrefereed formalization and must say so. The Matomäki–Radziwiłł preprint is used only for almost-all explicit constants, which the blurb does not select. |
| GF-69 | `k ≥ 16` discrepancy gap for the plus Lambert sums, plus a separate dyadic claim | Pass. The first sentence is the unconditional sieve theorem. The second sentence names the unrefereed preprint for the squarefree-index dyadic claim. |
| GF-74 | Frequency bound `0.114825293` for Euler’s square | **Fix.** The upgrade depends on GF-43, whose carry control uses the Matomäki–Radziwiłł preprint. The current blurb states the bound with no source qualification. |
| GF-79 | Kernel implication for squarefree-index `E*(4)` | Pass. The Lean statement is conditional. The blurb says the written proof of the collision hypothesis relies on an unrefereed preprint. |

GF-63 lists the published Leinonen–Leinonen–Matala-aho paper. The selected cap-4 and cap-11 constructions use no external analytic input, so the blurb needs no provisional cue. The correction below is a construction mix-up, not a source issue.

## Extra pass: benchmark-facing claims

Most of GF-01–GF-74, together with GF-93, GF-94, GF-101, GF-102, GF-106, GF-107, GF-113, GF-114 and GF-116–GF-119, appear in the classical-constant or arithmetic-family benchmark lists. Each of those blurbs was checked for base, digit or word, limsup versus limit, construction radix versus binary readout, and whether the claim is about a named constant, a scaled image, a transformed series or a constructed number. The six corrections include the benchmark-facing records GF-29, GF-56, GF-63, GF-73 and GF-74. GF-77 is not benchmark-facing; its correction restores the half-open interval in the Lean statement.

## Corrections

**GF-29 — Fix.** The `1/40000` bound uses the Matomäki–Radziwiłł preprint.

> Using a Matomäki–Radziwiłł preprint for carry control, both binary digits of the square of Euler’s product ∏(1−2⁻ᵏ) have lower limiting frequency at least 1/40000.

**GF-56 — Fix.** Keep the unconditional `7/12` windows. Mark the shorter GRH windows as resting on an unrefereed source.

> For nonprincipal character Lambert sums with nonzero additive integer projections, each word occurs in all late windows from N to power a through N when 7/12 is below a ≤ 1. Shorter all-window bounds assume an unrefereed Dirichlet GRH source.

**GF-63 — Fix.** Cap 4 gives ordinary absolute normality of one constructed number. Polynomial normality is a separate construction at cap 11. The current second sentence attaches polynomial normality to “the constructed number” of the first sentence.

> One computable number with continued-fraction partial quotients at most 4 is normal in every integer base. A separate construction with partial quotients at most 11 makes every nonconstant rational polynomial of that number normal in every integer base.

**GF-73 — Fix.** The ground indices are not the same: Ostrowski index 1 for √3, Zeckendorf index 2 for the golden ratio.

> Upper binary discrepancy below 1 is equivalent to positive lower density of Ostrowski index 1 at powers of two for the square root of 3, and of Zeckendorf index 2 for the golden ratio. No new digit bound for either number follows.

**GF-74 — Fix.** The upgraded frequency bound inherits the preprint used in the earlier carry control.

> Using carry control that rests on a Matomäki–Radziwiłł preprint, each binary digit and each block of one repeated digit of the square of Euler’s product has lower frequency at least 0.114825293, and upper frequency at most 1 minus that. Simple normality stays open.

**GF-77 — Fix.** The visit interval is closed at 3/16 and open at 13/16.

> Lean proves that if digit 1 has lower frequency at least α and visits to 3/16 inclusive through 13/16 exclusive have upper frequency at most 2ρ, then the word 1111 has lower frequency at least α − 3ρ.

## Coverage ledger

Pass means the current blurb matches the selected statement and scope, including the extra provisional or benchmark check where it applies.

| ID | Disposition |
| --- | --- |
| GF-01 | Pass. Linear mass and density-zero support give discrepancy tending to 1, and translation by the series changes every input’s discrepancy by a vanishing amount. |
| GF-02 | Pass. The selected prime-constant asymptotic keeps base `b` and the `(log log N)/((log b) log N)` gap. |
| GF-03 | Pass. Constant words `0^L` and `(b−1)^L` have frequency `1/2`; other words have frequency zero, and some never occur. |
| GF-04 | Pass. The cube is disjunctive, with the same two constant-word frequencies `1/2`. |
| GF-05 | Pass. Base 2, the character weights, and the Landau–Ramanujan leading constant are all present. |
| GF-06 | Pass. Positive definite integral binary forms, base `b ≥ 2`, and the stated gap upper bound. |
| GF-07 | Pass. The four odd residue classes modulo 8 share the odd-index discrepancy limits. |
| GF-08 | Pass. Discrepancy-preserving translations need not be closed under squaring. |
| GF-09 | Pass. The Möbius expansion recovers the ordinary Taylor prefixes of ln 2. No digit law for ln 2 is claimed. |
| GF-10 | Pass. All-prime persistence is stated for `W`; every nonconstant rational polynomial in `W` is Liouville and base-`b` normal. |
| GF-11 | Pass. Degree `1` to `d−1` matches `d ≥ r+1` for nonconstant rational polynomials. |
| GF-12 | Pass. After factoring out `1/log b`, the non-power-of-two constant is `1+log 2` times the power-of-two constant. |
| GF-13 | Pass. Polynomial mass and support `o(X/log X)` give discrepancy tending to 1. |
| GF-14 | Pass. Distinct positive valuation orders and total degree `1` to `d−1`. |
| GF-15 | Pass. The quasi-polynomial schedule has consecutive ratios tending to 1, all-prime denominators, and polynomial normality. Liouville status is not claimed. |
| GF-16 | Pass. Odd base, odd numerator, and the factor `1/2` give discrepancy tending to `2/3`. |
| GF-17 | Pass. Truncated Euler reciprocals track only order `√m` extra digits, with periods at least linear in `m`. |
| GF-18 | Pass. `K_b` sits inside `K_{b^k}`, and `1/(b^k−1)` witnesses strictness for `k ≥ 2`. |
| GF-19 | Pass. In every base `b ≥ 3`, discrepancy tending to 1 excludes simple normality. |
| GF-20 | Pass. All-zero words have frequency 1 for the quadratic-form theta values. |
| GF-21 | Pass. Fundamental discriminant and power-of-two bases are both stated. |
| GF-22 | Pass. Nonzero additive maps of nonprincipal character divisor sums give disjunctive values. |
| GF-23 | Pass. The quotient is cyclic of order `(b^k−1)/(b−1)`, generated by `1/(b^k−1)`. |
| GF-24 | Pass. After scaling by a fixed prime power, the low-depth piece preserves discrepancy, so the scaled square shares the tail’s discrepancy limits. |
| GF-25 | Pass. Degree `1` to `d−1` and the rate `(log log N)^{−d/(d−1)}` match the closed short-orbit range. |
| GF-26 | Pass. The two period identities keep the divisibility hypothesis and exclude modulus 1. |
| GF-27 | Pass. Some density-one sets of exponents make the intermediate partition product have lower discrepancy 0. |
| GF-28 | Pass. The binary Kempner number is badly approximable and has discrepancy tending to 1. |
| GF-29 | Fix. See above. |
| GF-30 | Pass. Denominator coprime to the base; in base 2, digit balance is equivalent to an even split of the mass at zero. |
| GF-31 | Pass. Real parts for `k ≥ 4`, imaginary parts for `k ≥ 3`, and positive lower discrepancy. |
| GF-32 | Pass. Binary partition counts modulo `2^L` are 2-automatic. |
| GF-33 | Pass. The reciprocal `p`-part is the `s = 1` weighting, whose square is irrational. |
| GF-34 | Pass. The construction is per base, and the reciprocal discrepancy limits can be confined near any target in `(0,1)`. |
| GF-35 | Pass. Odd-separation products are nonpositive, and four consecutive coefficients multiply to 0. |
| GF-36 | Pass. For `k ≥ 3`, the upper binary 1-frequency is at most `29/(20k)`, and simple normality fails in every power-of-two base. |
| GF-37 | Pass. The selected cluster set of all-zero frequencies is `[1/(m(m−1)), 1/m]`. The unselected `1/26` claim uses the same preprint as GF-29. |
| GF-38 | Pass. In each power-of-two base, convergent reciprocal discrepancies are dense in `[0,1]`. |
| GF-39 | Pass. The selected statement is the computable construction, not the almost-everywhere `{1,2}` theorem. |
| GF-40 | Pass. The BBP prefixes of ln 2 are the binary Taylor prefixes; the dropped-prime mass bound is `4 n^{2/3}`. |
| GF-41 | Pass. The three-column criterion is stated as a conditional implication. |
| GF-42 | Pass. For `k ≥ 3`, both the full and odd minus Lambert sums have `0 < D^−` and `D^+ < 1`. |
| GF-43 | Pass. Extra provisional check as above. |
| GF-44 | Pass. Failure of order-4 binary normality and order-2 base-4 normality, with discrepancy eventually at least `21/500`. |
| GF-45 | Pass. Every target in `[0,1]` is attained, and a computable target has a computable witness. |
| GF-46 | Pass. Bounded partial quotients and polynomial absolute normality, without a numerical cap. |
| GF-47 | Pass. Bounded perturbations preserve the fixed-shift correlations and can make the value dyadic or normal. |
| GF-48 | Pass. Construction-base windows from `N exp(−c √(log N))` to `N`. The GRH extensions are not selected. |
| GF-49 | Pass. The Toeplitz Gram bound and the equality case of successive Fourier powers. |
| GF-50 | Pass. Prime `p`, dimension `1 ≤ r ≤ p`, start `p−r+1`, and valuation `−r`. |
| GF-51 | Pass. `E_+(8)` fails simple normality in base 256. |
| GF-52 | Pass. The three Lambert families, binary words, and the count `N exp(−(37/k)(log log N)^3)`. |
| GF-53 | Pass. Extra provisional check as above. |
| GF-54 | Pass. Cap 14 is elementary; Weil–Estermann lowers the cap to 8. |
| GF-55 | Pass. The run bound `(4/3)N + 4.63 √N + O_b(1)` and logarithmically many transitions. |
| GF-56 | Fix. See above. |
| GF-57 | Pass. All three families are disjunctive in every power-of-two base; for `k ≥ 3` the full minus sum is nonnormal there. |
| GF-58 | Pass. Rational-affine invariance of normality, hence a common normality status in each real quadratic field. |
| GF-59 | Pass. A rational lies in `K_b` exactly when `(b−1)b^k x` is an integer for some `k ≥ 0`. |
| GF-60 | Pass. Distinct fixed multipole expansions can make the combined clearing bound arbitrarily small. |
| GF-61 | Pass. Cap 14 and algebraic images transcendental over the rationals; the selected theorem is the written part. |
| GF-62 | Pass. Quadratic-field normality is shared; exact discrepancy need not survive rational affine maps; √2 remains open. |
| GF-63 | Fix. See above. |
| GF-64 | Pass. Binary disjunctivity in every late window of length at least `N^a` for fixed `a > 1/3`. |
| GF-65 | Pass. Positive lower word frequency for large enough `k` depending on the word; no single threshold and no normality claim. |
| GF-66 | Pass. For `k ≥ 3`, disjunctive nonnormality in every power-of-two base, and simple nonnormality of `E_+(8)` in base 256. |
| GF-67 | Pass. Exact minimal eventual periods of the scaled reciprocal and Lambert coefficients; normality is not claimed. |
| GF-68 | Pass. `D^+(√2; 2) < 1` is equivalent to positive lower density of Pell ground index 1; that density remains open. |
| GF-69 | Pass. Extra provisional check as above. |
| GF-70 | Pass. Cap 11 and algebraic images transcendental over the rationals. |
| GF-71 | Pass. Binary runs of `1/α(2,3)` after position `N` have length at most `N/2 + O((log N)^2)`. |
| GF-72 | Pass. The exponent `3.527898` gives a linear run bound and does not prove `D^+ < 1` for ln 2. |
| GF-73 | Fix. See above. |
| GF-74 | Fix. See above. |
| GF-75 | Pass. The experiments are finite and do not establish asymptotic normality or cryptographic suitability. |
| GF-76 | Pass. The certificate bounds stationary word laws; applying it to a number needs inequalities for that orbit. |
| GF-77 | Fix. See above. |
| GF-78 | Pass. Lean checks the strip counts and certificates; the normality theorem remains a written proof. |
| GF-79 | Pass. Extra provisional check as above. |
| GF-80 | Pass. Base at least 3, any excluded digit, and any irrationality exponent from 2 through infinity. |
| GF-81 | Pass. The run-coverage equivalence, and the open product inequality for the `0.9999` bound. |
| GF-82 | Pass. Lean checks the reduction, the mean-height equivalence is written, and boundedness is open. |
| GF-83 | Pass. Finite Walsh tests and the normalized collision identity. |
| GF-84 | Pass. Scaled error at most `1/b`; the frequency hypotheses remain separate. |
| GF-85 | Pass. At most twice the zero increments, plus 2, and both constants are sharp. |
| GF-86 | Pass. Infinitely many source zeros; exact increment frequencies; Thue–Morse output simply normal. |
| GF-87 | Pass. The two frontier bounds `2/5` and `1/5` force frequencies `1/5` and `2/5`. |
| GF-88 | Pass. For `n ≥ 8`, scaled error between `1/8` and `4/15`; normality of ln 2 is equivalent to normality of the derived pattern. |
| GF-89 | Pass. The refined comparison has disagreement count of order at least `(log N)^2`; the original density remains open. |
| GF-90 | Pass. BBP and factorial error laws, with no digit-frequency claim for π or e. |
| GF-91 | Pass. Return gaps and integer defects; positive lower density remains open. |
| GF-92 | Pass. Under the stated first-passage rule, the next term does not change the integer prefix. |
| GF-93 | Pass. For `k ≥ 6`, a lower frequency of `0000`; at `k = 6` it exceeds `0.110381`. |
| GF-94 | Pass. Computable cap two, algebraic images, and no rate or practical complexity. |
| GF-95 | Pass. Finite residue-word identities; an actual orbit needs extra hypotheses. |
| GF-96 | Pass. The collision hypothesis is explicit, and no such estimate is proved here. |
| GF-97 | Pass. The two clocks for `α(2,7)` and the exact prefixes for `α(2,3)`. |
| GF-98 | Pass. Higher Taylor tails and the all-neutral ternary window relation, with no distribution assumption. |
| GF-99 | Pass. The `O(N/log N)` spacing bound for each `α > 0`; no mean or digit bound for ln 2. |
| GF-100 | Pass. Dyadic-block laws for a normal orbit, and a dyadic profile with no ordinary limiting frequency. |
| GF-101 | Pass. Computable presentation, cap two, new algebraic elements, and a countable tower. |
| GF-102 | Pass. Independent tuples, joint uniformity, and the Lean/paper split. |
| GF-103 | Pass. Binary normality of the input, the shift `2^{32}`, and lower two-bit frequency `0.04887225`. |
| GF-104 | Pass. Joint decimal residual laws for π, infinitely many prefix disagreements for e, and no digit frequencies. |
| GF-105 | Pass. Distinct defects give the `H/√(log H)` window bound; strict discrepancy remains open. |
| GF-106 | Pass. Lower frequency `2^{−17}` for `01` and `10`, hence `D^+ < 1`; simple normality remains open. |
| GF-107 | Pass. For `k ≥ L+1`, the zero-word bound `1−(L+0.436088)/k`, and `0.260666` for `0000` in base 64. |
| GF-108 | Pass. Reduced Taylor corrections and a compensated approximation; normality of the reciprocal is not claimed. |
| GF-109 | Pass. The first drop of the power of 3 is located at every scale; irrationality remains open. |
| GF-110 | Pass. Equal finite-state dimensions for factorial stages and true digits of e; no positive lower rate. |
| GF-111 | Pass. Mutual-information bounds under a shared mark; a classical constant still needs decoding hypotheses. |
| GF-112 | Pass. The sharp length-two collision minimum; no discrepancy bound for a classical constant. |
| GF-113 | Pass. Lower frequency `1/2000` for `01` and `10`, hence upper discrepancy at most `999/1000`. |
| GF-114 | Pass. Positive lower frequency of unequal digits distance `s` apart gives strict upper discrepancy in base `b^s`; applied for `s < k`. |
| GF-115 | Pass. Midpoint term sites of lower density above `1/7000`; completed digits are not claimed. |
| GF-116 | Pass. Upper binary ones frequency strictly below `1/2` for the squarefree-index sum. The selected all-prefix argument is the written many-source proof. |
| GF-117 | Pass. Common values of `kn − ω(n)` force ternary digit mean below 1. |
| GF-118 | Pass. Upper binary discrepancy of ordinary `E(4)` at most `0.9945`; simple normality remains open. |
| GF-119 | Pass. The cycle criterion and its application to some power-of-two Lambert sums. |
| GF-120 | Pass. Neutral windows of ratio `λ` have upper density at most `1 − λ/2.377684` or zero; the `5/16` collision law gives no fixed-width digit gap. |

## Validation

`python -B scripts/reader_schema.py import fixes/GF01-math.json --replace` is the required dry run. It does not write the registry. The six replacements were also checked against the live records with the schema rules, including the provisional cue on GF-56.

No registry statement, status, identifier or evidence label was edited.
