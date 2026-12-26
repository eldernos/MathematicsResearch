# Phase 91 Package C re-check

**ACCEPT** · 0 Blocker, 0 Major, 0 Minor remaining. All 2 Major and 7 Minor findings resolved. No new findings in the revised arguments or fixtures.

I independently checked the [Distance package](../../notes/phase91/Distance/) at clean commit `d76e1ff3af20bfd3d1a3994ec594bb26cd0f487a` against [C-review](C-review.md), comparing the changes since `46d6b47291769a2dbadbe85839c84c62429f7cb6`. Cross-model review is not independent human peer review.

## Major findings

1. **Resolved, Proposition 6.2(2).** Sparse changes affect at most ℓ times the edit count through position N + ℓ − 2, so the raw joint law transfers from B to A. For either canonical row the two off-diagonal frequencies sum to 1/2 + o(1), even without source frequency limits. For either eventually all-ones row the canonical tail is zero, so mismatch differs from the frequency of ones in Y by at most a finite prefix divided by N. Normality makes Y canonical and balanced. In particular, for A = 1∞ and infinitely many sparse zeros in B the canonical A–B distance tends to one. Neither conclusion uses a vanishing canonical A–B distance. The raw laws are explicit hypotheses. Their [Package B](../../notes/phase91/Collatz/Edits/README.md) application remains **Conditional** on B1.
2. **Resolved, Proposition 6.3.** Parity makes the updated intercept integral and multiplication by 1 or 3 preserves odd slope. Forced mismatches are unconditional. At fixed level j ≥ max(2, ℓ), uniform feasibility gives the highest-successful-level rule at least j on every sufficiently late full block. Interior signed errors and edits each cost at most N/j. The fixed initial segment, split sites, fragments and cutoff cost Oⱼ(1) + O((R(N)+1) log(N+2)). Separately, each full block loses ℓ − 1 starts. Before √N there are at most ⌈√N⌉ starts of blocks, and thereafter each consumes at least ⌊(log₂ N)/2⌋ sites. Thus ordinary seams cost O(ℓ N/log N), including zero loss at ℓ = 1. Taking N to infinity before j proves the stated **Conditional** limits. For Tier 1, P + k² + 1 lies strictly between consecutive reservations for k ≥ 1. Counting both schedules still gives O(√N) sites. Tier 2 codec preservation and its decoding overhead are expressly excluded.

## Minor findings

1. **Resolved, §2.** The binary L = 1 exception has canonical distance zero. All retained witnesses have b^(L−1) < b^L − 1 and a canonical repeating block, including ternary L = 1.
2. **Resolved, §§1–2, 6–7 and summary.** The shift witnesses require an irrational member and available translations. Finite edits require dyadic inclusion. The periodicity argument requires infinitely many zeros. The shift asymptotic assumes normality and exclusion requires infinitely many edits. The scope statement draws no conclusion for irrational members of ℚ(ln 2).
3. **Resolved, §4.** Rational c guarantees an actual cycle in the odd family. Even-base negation has reduced slope −1 and g = 2. Only binary fits the coprime maximum family via q = b/2.
4. **Resolved, §5.** The symbolic limit calculation supplies no rate. The revised account separates Fourier restoration from guard certification.
5. **Resolved, §6.4(2).** Tail equality at one triggers a carry and equal tails cause no borrow. Runs start at 1 through N, costing at most one extra start in each bound. The first digit of 3/8 changes on adding 1/8, confirming the endpoint correction. Continuity gives normality before subtraction.
6. **Resolved, §6.4(3).** M ≥ 2L ensures nonempty residue classes. Prefix agreement controls M − L + 1 complete starts. The mask exponent is less than half the concentration exponent at tolerance η/2, leaving a summable bound. The remaining (L − 1)/M fits the other η/2 eventually.
7. **Resolved, §§6.4 and 7.1.** The [registry](../../docs/registry/GF.toml) labels GF-412 a Paper proof and lists the [Lean continuity theorem](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L680) under GF-364. Rauzy's translation result is distinguished from selection. On the common ternary subsequence the residue limits are invariant under the Lth shift power and average to its ergodic Bernoulli measure. Extremality forces the aligned law to be uniform too. This supplies the bridge to the cited general-alphabet disjoint-block convention. The literature results remain External input.

## Finite certificate

From `notes/phase91/Distance/` on Windows AMD64 with Python 3.13.13, both `python -I -B verify.py` (8.75 s) and `python -I -B -O verify.py` (8.86 s) exited 0 with empty stderr. Raw stdout in each run matched [expected.txt](../../notes/phase91/Distance/expected.txt) byte for byte, 574 bytes, seven LF endings and no CR. Inputs were unchanged across both runs.

- Expected and both stdout SHA-256 hashes equal `d191266e2a26e1ffcd0b29327f73a9a7eedf45009f15decb0bc97ee7673584ea`.
- [Verifier](../../notes/phase91/Distance/verify.py) SHA-256 is `297aa780ef2a92d9f989656646f474ae613d4cee5bcc662aa853a68cec24ef42`. AST inspection found zero assert statements, float literals or float references.

At P = 4 and N = 40 each schedule forces five flips. On the all-ones source the ordinary schedule therefore gives 5/40 raw and 35/40 canonical mismatches against B. The four sources and two schedules exercise finite affine recovery. These checks establish neither B1 nor any asymptotic editor law.
