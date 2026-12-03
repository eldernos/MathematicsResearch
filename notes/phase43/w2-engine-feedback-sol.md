# Phase 43 Wave II §T8 arithmetic engine feedback

The [Phase 43 example job](../../docs/engine/examples/phase43-discovery.json) runs ten inputs through the offline arithmetic engine. The [capability guide](../../docs/engine/capabilities.md#phase-43-discovery) lists the input grammars and replay commands. The checker fingerprint includes the three Wave I replay modules used by the adapters.

## Paper proofs

- Mixed polynomial clocks retain the modular contribution of every pre-cutoff term. In the cancellation control, two opposite cubic streams leave a finite head of residue 2 modulo 3. With a surviving square clock the two-bit law puts mass 1/2 on each of `01` and `10`. With every stream cancelled the same law comes from the rational periodic orbit. The lowest surviving degree determines the radical coordinates.
- Undilated theta strips powers of two and records order-preserving exponent and drift reductions. At denominator 164365 the half-period is 2310 and the exact two-bit counts are all 2668050. The third-width table yields exact order two. A width cap of two yields a certified lower bound of two.
- Both Euler operators have a positive zero-row mass. At binary denominator five the nonzero rows put frequency 1/4 on `01`, so the zero row forces a strict deficit for every nonzero polynomial. The adapter also checks individual polynomials and runs bounded binary classifications by falling-factorial classes. [Mixed clocks, theta and Euler proofs](w1-automata-discrepancy-gemini.md)
- The binary increment-doubling control checks the packed level-four prefix 26472, counter residue 100 modulo 256 and one genuine block carry. The rational digit-one interval contains approximately 0.537010746434566275. Its reflected interval certifies the reciprocal Fermat digit-one frequency. [Increment-doubling proof](w1-wildcard-sonnet.md)

## Finite certificates

At Legendre step 18 the engine certifies 28 distinct consecutive binary words of length 61 for ln 2 and 33 of length 100 for BC-24. Both windows have positive post-clearing slack. The seven-family ln 2 menu verifies 97 transitions over shifts 16 through 360. At the repaired twelve-node cutoff the earlier layer beats the endpoint by one binary place, using the contender threshold with offset 3. [Legendre, transition and endpoint proofs](w1-intrinsic-transfer-sol.md)

The classical certificates apply to the specified shifts and approximants. Positive lower density of certified transitions and whole-value digit laws remain open in this work. Cross-model review is not independent human peer review.

## Verification

On Hail, the Python suite grew from 456 to 469 passing tests. The portal check passed. The example covered ten work units with two workers, and each exported certificate verified through the CLI. Seventy-five additional exact mixed-clock cases agreed with the Wave I reference implementation.
