# Phase 86 G2 · Late reader check of LS-61–64, CC-76 and CC-77

**Revise the LS-64 blurb; ACCEPT LS-61–63.** The LS-64 mathematics and evidence label pass, but its second sentence hides which condition and which algorithm apply. CC-76 and CC-77 state the correct boundary between them; two optional clarity edits are given below. No status or benchmark pointer needs to change.

Reviewed at `0d52a373c2b0ddee4124ef04d2100eabd6fa0928` under [dispatch G](../../../docs/phase86-dispatch.md#g--a-results-library-people-can-read), as a separate AI first-reader and benchmark pass. I read the six records in [LS.toml](../../../docs/registry/LS.toml) and [CC.toml](../../../docs/registry/CC.toml) and their digest entries against the [endpoint note](../../../notes/phase86/Endpoints/README.md), [harmonic extension](../../../notes/phase86/Endpoints/Harmonic.md), [harmonic recheck](../E-harmonic-recheck.md) and [initialized orbit note](../../../notes/phase86/Logarithm/Literal.md). I did not reprove the results or rerun the finite checkers. Cross-model review is not independent human peer review.

| ID | Verdict |
| --- | --- |
| LS-61 | ACCEPT |
| LS-62 | ACCEPT |
| LS-63 | ACCEPT |
| LS-64 | Revise the blurb |
| CC-76 | Boundary ACCEPT; optional wording |
| CC-77 | Boundary ACCEPT; optional wording |

## LS-64: required wording change

Current second sentence: "This works almost surely and with a separate algorithm for nonempty proper unions, leaving the totals open."

- "For nonempty proper unions" reads as a property of the algorithm. It is the hypothesis of the whole conclusion, in both histories.
- The quantifier over seven separately chosen sets is missing, although LS-61 states it for five.
- "Separate algorithm" has no antecedent. A reader coming from LS-61 can infer that its deterministic labelling also gives seven values. The harmonic estimate is not proved on EqualRate86; it uses the modified selector Harmonic86.

Replacement (263 characters):

> Harmonic-weighted selections add two values to five for ln 2, π² and ζ(3). For any seven separately chosen nonempty proper label sets, all are jointly normal in every integer base, almost surely and for a new deterministic labelling. The totals’ digits stay open.

The title, statement, scope, `paper` status and quantifiers `limit-law`, `almost-every` agree with the note and recheck. The `Harmonic.md` blob at the reviewed commit is the one the recheck pins (`5bdcec2b`). The scope correctly leaves polynomial tests of the two harmonic inputs open.

## LS-61–63

- **LS-61.** Five values, every integer base, separately chosen nonempty proper sets and no digit law for the totals are all stated. "One labelling" is true as an existence claim. The random-law and EqualRate86 quantifiers are explicit in the statement. Control: at the full set every construction returns the original totals.
- **LS-62.** The counts 2, 6 and 14, attainment and the restriction to formal coefficients in the polynomial construction match E2. Control: one complementary pair in the additive allocation recovers all three totals, so the blurb rightly begins "In the polynomial construction".
- **LS-63.** The shared bound, fixed nonzero frequency and direct prefix comparison are all named. The conclusion is a limitation of that transfer only, as the scope says; signed or head-sensitive estimates remain open.

## CC-76 and CC-77: boundary

CC-76 is the unconditional part: order log *N* visits at the fixed thresholds (and, in its statement, order log *N* / log log *N* at shrinking margins). CC-77 adds divergence in every proportional window and a count larger than log *N* by using Krisman's unrefereed estimate. It concerns the fixed thresholds and each fixed recursion level, not varying depth. Neither gives positive density, a hit at the limiting threshold or infinitely many ternary ones. The registry, blurbs and README row keep these apart, and the CC-77 blurb names the unrefereed input first. The cited Theorem 1.2 matches the [input register](../../../docs/data/external-inputs.toml), where it is still `preprint`.

Optional edits:

- **CC-76.** "The triple" has no clear antecedent, particularly beside results about three constants. Replacement (210 characters):

  > Among the first N binary shifts of ln 2, at least a constant times log N have fractional part between 106/257 and 151/257 while 3·2ⁿ ln 2 stays at least 61/257 from every integer. Positive density remains open.

- **CC-77.** "The simultaneous distance tests" is undefined when the entry is read alone. Replacement (267 characters):

  > Using Krisman’s unrefereed estimate, for each fixed ε>0 the number of n from p to (1+ε)p with 2ⁿ ln 2 and 3·2ⁿ ln 2 at least 106/257 and 61/257 from the integers, respectively, tends to infinity with p. The count up to N outgrows log N. Positive density remains open.

## Benchmark pointers

In [classical constants](../../../docs/benchmarks/classical-constants.toml), BC-09 links CC-76, CC-77 and LS-61–64; BC-12 and BC-22 link LS-61–64. These are the constants the results name. A parsed comparison with `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41` found no change to any field of that suite other than `registry_ids`, so no status or evidence label moved. The arithmetic-family, occurrence and open-problem suites do not link these six IDs. None of the results establishes a digit law for ln 2, π² or ζ(3) themselves.
