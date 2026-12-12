# Specialist review packet

Read §4 through the last paragraph of §4.2 for the additions. Proposition 4.2 states the certificate, Theorem 4.3 the scalar conclusion and Corollary 4.4 the application to joint distributions. The lower quadratic pivot has additional hypotheses. [Manuscript](../paper.pdf)

1. Check the half-open cylinder bound, truncation after the eth one, and the two cubic formulas. Run `python3 -B independent_check.py` in the manuscript directory. The expected extrema, first maximizers, orbit sizes and subgroup orders are in the [verification map](../VERIFICATION.md).
2. Check the passage from the formal series identity to evaluation at 2 in the residue field. At 2 the denominators are units. Check that normalization of the argument contributes 2^(ej).
3. Check compactness for each fixed degree, including strict left limits, and the normalized prefix congruence. Examine the 2^d change of model and the divisibility for **every** positive n with sufficiently large ⌊log₂ n⌋. Compare the hypotheses and conclusion with [DyadicQuartic.lean](../../../NormalityChecker/DyadicQuartic.lean#L80).
4. Check novelty relative to the sixteen posted pairs and the odd-prime-power theorem. Assess the historical comparison with S08 and Manai v4. The revision makes no decision on α²−2α. [Deduplication](../CHANGES.md) · [Priority and readiness](../PRIORITY_AND_READINESS.md)

The source and checker were developed with AI assistance. Independent human specialist review is outstanding.
