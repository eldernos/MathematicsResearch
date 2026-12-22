# Phase 86 G2 · CC and LS summaries

Reviewed every current blurb in the CC and LS families at `5e1a73305135da63baa3c482d9ce3e201b3d8d7e`, the Phase 86 entries included, against the registry title, statement, scope, status and inputs. Counts: CC 77, LS 60; 137 summaries, none missing. 17 replacements are proposed and 120 pass. The replacements are in `fixes/CCLS-math.json`; this file does not rewrite the registry.

`python3 scripts/reader_schema.py import fixes/CCLS-math.json --replace`, without `--write`, accepts all entries (dry run). That is a mechanical check only.

This is a source comparison of the summaries with the registered records. Proof notes or Lean statements were opened only where a record left a point unclear (among them CC-35, CC-63, CC-73, LS-11, LS-21 and LS-52); no input or proof was re-established. It is the mathematical pass only: no first-reader clarity pass, and not the additional independent pass that provisional and benchmark-facing claims require. Cross-model review is not independent human peer review.

A blurb may select one registered consequence if the decisive hypotheses of that consequence survive. Paper results are not described as kernel-checked.

## Provisional entries

Records with an unsettled `input_sources` entry: LS 59, CC 51-62 64-66 68-70 73-75 77. Their blurbs, including the replacements for CC-64 and CC-73, keep the dependence in words.

## Corrections

**CC-23 — Fix.** “Gives smallest … rates” did not say that 5/12 and 13/30 are the two smallest of all representations, or that the denominator is reduced.

> Write ln 2 as finite rational combinations of real parts of logarithm series at ±2⁻ᵏ or (±1±i)/2ᵗ. Keeping powers of size at least 2⁻ᴺ and scaling by 2ᴺ, the two smallest limits of the log reduced denominator divided by N are 5/12 and 13/30.

**CC-24 — Fix.** The blurb gave only the component identity. The registered conclusion is the joint power-saving cancellation; the replacement states it with its primes, order condition and windows.

> Take a fixed number of primes p from 2X/5 to 9X/20 with order of 2 above the cube root of X. Their p-parts of the two-stride prefix of 2ⁿ ln 2 jointly equidistribute with a power saving on index windows within X to 11X/10 of length at least a fixed power of X.

**CC-25 — Fix.** The blurb gave only the open diagonal. Restore the cancellation for most prime sets off the diagonal and keep the diagonal open.

> Split the two-stride prefix of 2ⁿ ln 2 modulo one into a fixed number of prime parts and a remainder. For most prime choices, unequal small frequencies on the two give power-saving cancellation on short windows; equal frequencies restore the original phase and stay open.

**CC-35 — Fix.** “A positive multiple of H minus four” reads as c(H − 4). The proof note gives cH − 4. The unverified external dependence is unchanged.

> Assuming Mira Cult’s unverified word counts, the Erdős–Borwein radial deficit grows by at least c times H, minus four, for a positive c on late windows after N whose length H is between N raised to a and N, with fixed a above 7/12 and at most one.

**CC-43 — Fix.** A logarithmic trace prefix reduces to logarithm prefixes, not to the logarithms.

> Suppose every root of a monic integer polynomial is a root of unity times the same nonnegative rational power of two. At integer scaling exponents above that power, each homogeneous logarithmic trace prefix reduces to real and Gaussian dyadic logarithm prefixes.

**CC-64 — Fix.** The rate also uses the linear-forms source bugeaud-2022, which the register keeps as a preprint. Name it beside Ringer.

> Using Ringer’s unrefereed preprint and Bugeaud’s linear-forms bound, add a/3ʲ with a coprime to 3 to the sum of 1/(2ᵏⁿ−1) over positive n. As j grows with positive k = o(log j/log log j), limiting binary discrepancy times 3ʲ tends to zero, without a sampling onset.

**CC-73 — Fix.** The blurb did not name the number whose model law is meant. The all-prefix onset stays confined to the synthetic block model; the transfer stays provisional.

> In an independent-block model for the sum of 1/(2¹⁰⁰⁰ʳ−1) plus 3⁻⁷, with high probability all prefixes from 5 × 10¹⁰ have 10-bit total variation at most 0.01 from the model law. Transfer to the sum uses an unrefereed preprint; an effective onset there is open.

**LS-17 — Fix.** “The odd series” did not identify ln 2.

> Given a countable field of reals containing ln 2, split the odd series for ln 2 into two positive sums, one transcendental over the field. Every weighting by distinct rational coefficients is normal in bases divisible by three after any shift algebraic over the field.

**LS-30 — Fix.** “Its odd series” read as a series of the field.

> For a fixed countable real field containing ln 2, random block permutations of the odd ln 2 series with widths small compared with the square root of the shell scale almost surely make the countably many class sums algebraically independent over that field.

**LS-31 — Fix.** “Vary as rational functions” was not the condition. It is nonconstancy on the attainable affine space with a denominator not identically zero there.

> With entropy-controlled random blocks of the odd ln 2 series, almost surely rational functions over a fixed countable field containing ln 2 give all-base normal values at bounded integer weighted sums if nonconstant, with nonzero denominator, on their affine space.

**LS-32 — Fix.** “The specified compact sets” named nothing. They are two fixed sets of grouped leftovers and their union.

> For two fixed compact sets of grouped leftover sums, or their union, a random partition of the odd ln 2 series uses o(X/log-star X) indices per class up to X. Almost surely every bounded nonconstant integer weighting is normal in every base after shifts from the set.

**LS-35 — Fix.** “The odd series” did not identify ln 2.

> Fix a countable real-closed field F containing ln 2. Under an entropy-controlled random partition of the odd ln 2 series, almost surely every real number algebraic over F and all bounded integer weighted sums is normal in every base if it lies outside F.

**LS-36 — Fix.** The entropy condition is on the block widths, chosen relative to the set. It is not a condition the set C may fail. The countable field must contain ln 2.

> Fit the block widths of a random partition of the odd ln 2 series to a compact set C of upper box dimension zero. Almost surely its bounded integer weighted sums have only affine algebraic relations over a fixed countable real field containing ln 2, enlarged by C.

**LS-38 — Fix.** “Its odd series” was ambiguous, and “including π if present” went beyond the registered field, which contains the benchmark roster. State π as a hypothesis and that no digit law of a follows.

> Fix a countable real field containing ln 2 and π. For an entropy-controlled random partition of the odd ln 2 series, almost surely each nonempty proper union sum z and nonzero a in the field give a jointly normal pair z, a/z in every base, with no digit law of a.

**LS-54 — Fix.** Mathematical error: “the bound can be enormous” describes the exponent B, while the registered lower bound on the absolute value is 2 to the minus B, which is small.

> For one computable partition of the odd ln 2 series, degree, coefficient height and label bounds give an explicit positive lower bound for the absolute value of every formally nonzero integer polynomial in distinct class sums. This lower bound can be extremely small.

**LS-57 — Fix.** “The transition” and “each side” were undefined. State the budget condition and that it is per partial sum at each large scale.

> For rational replacements of the two partial sums for ln 2, kept low digits and restored terms share one budget. Once that budget times the log of the base exceeds the start index by a fixed proportion, each large scale allows at most one replacement per sum, maybe none.

**LS-60 — Fix.** The bounds are lower bounds separating nonzero polynomial values from zero; “bounds on polynomial values” did not say so.

> For four deterministic partitions of the odd ln 2 series, explicit lower bounds for nonzero polynomial values give enough precision for quotients and digit extraction. Moving early labels and recomputing later choices require different estimates.

## Passes

CC (70): 1-22 26-34 36-42 44-63 65-72 74-77.

LS (50): 1-16 18-29 33-34 37 39-53 55-56 58-59.

## Observations on passing entries and records

No replacement is proposed for these.

- **CC-15.** The record is labelled `lean`, while its scope calls the O(T^(2/3)) bound a written deduction from the formal block bound. The blurb claims no verification.
- **CC-30.** The blurb says “packed sum” without “modulo 2³²”. Reduction cannot increase total variation distance, so the lower bound for the sum follows from the registered one for the residue.
- **CC-35.** The `statement` field has the same ambiguity about “minus four” as the old blurb.
- **CC-63.** The blurb restricts to positive λ; the Lean cosine identity behind it holds for every real λ. The narrower claim is correct.
- **LS-21.** The gap form “bounded by an even number G” matches Corollary 4.3 of the partitions note.
