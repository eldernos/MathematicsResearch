# Phase 94 Package C sign-off

**ACCEPT WITH MINOR NOTES — 0 Blocker / 0 Major / 1 Minor.**

All four major and six minor findings in the [recheck](C-recheck.md) are closed. The one new note concerns the description of a finite test. I found no regression in the paper arguments or the executable checks. For a binary orbit, a positive lower depth-one split ratio requires positive lower densities of both changes and repeats. For ln 2 the fixed positive margin remains **Open**. The interpolation experiment closes a method without ruling out other transfers.

I reviewed commit `3c4b1191b5a0913ecd10abc66ab274d917ec5111` (tree `86f6151867f7c405896b43faf65139df8807a76a`) in a clean checkout. I inspected the commit diff, the four [Structure](../../notes/phase94/Structure/) files, dispatch §C and the dependencies below. The package matches the repair tree at `886c56db`. The coordinator identified Gemini 4 Neon as the repair model. This was a fresh, informed GPT-6.3 Astra review across model families relative to the repair. The prior recheck also used Astra. Cross-model review is not independent human peer review.

## One minor note

**[README line 231](../../notes/phase94/Structure/README.md#L231), finite coverage.** The phrase “both ensembles” follows an additional parenthetical Weyl-sum example using Champernowne. [Check 2](../../notes/phase94/Structure/verify.py#L552) tests the flipped-bit dyadics at *N* = 16, 32 and the digit statistic on the atoms 0 and 1/3 at *N* = 4, 16, 64. It never evaluates the Champernowne mixture. Name those two tested examples explicitly and leave the parenthetical variant as a paper observation. The exact mean 1/(2*N*) belongs to the digit example. The Weyl variant needs only convergence for each fixed nonzero frequency.

## Major findings

1. **Closed, transfer** ([README lines 229–231](../../notes/phase94/Structure/README.md#L229)). For each flipped-bit sample the distance is below 2⁻⁽ᴺ⁻¹⁾. Summing the chord estimate and averaging costs less than 4π|*h*|/*N* for fixed nonzero *h*. Neither sample matches bit *N*. For even *N*, the zero-digit deviation is 1/2 at zero and zero at 1/3. An atom of mass 1/*N* can therefore carry the entire error. The text now asks for a statistic-specific estimate and gives longer coupling as one sufficient approach.
2. **Closed, I7 and I8** ([matrix](../../notes/phase94/Structure/README.md#L318)). Binary normality covers powers of two. [Slow](../../notes/phase93/Effective/Slow.md#L3) violates I8b's rate premise at power one and leaves I8a unproved. Both premises remain unproved for binary Champernowne. For the metric control, the two Wronskian coefficients vanish together only at *m* = 0. GF-665 supplies scalar absolute normality for the countable family of nonzero integer powers. The projection (−1, 1) gives the ternary Cantor variable and precludes joint uniformity. I8b explicitly depends on the [safe-cylinder rate argument](../../notes/phase94/Typicality/README.md#L62).
3. **Closed, all-base deficit and evidence** ([definition](../../notes/phase94/Structure/README.md#L96), [LS-83 row](../../notes/phase94/Structure/README.md#L338)). Expanding the squared deviations of the *b* child counts from their parent count divided by *b* gives *E*(*d*+1) − *E*(*d*)/*b*. Dividing by *E*(*d*) gives the stated nonnegative deficit. Under the two word laws the normalized energies tend to *b*⁻ᵈ and *b*⁻⁽ᵈ⁺¹⁾. Uniform ternary data thus give zero. [guard_main_theorem](../../NormalityChecker/Phase90GuardTheorem.lean#L430) specialized to the identity polynomial supplies [NormalIn](../../NormalityChecker/Basic.lean#L23) for positive lengths. The empty word has count *T*. The energy limit is correctly labelled a Lean-supported paper proof. I checked the Lean statements without rebuilding them.
4. **Closed, signed cancellation** ([C3.1](../../notes/phase94/Structure/Interpolation.md#L75), [closure](../../notes/phase94/Structure/Interpolation.md#L172)). For the full nonzero support, separate upper budgets suffice. Any extra harmonics contribute the tail identified at line 76. On [0, 1/6) the cosine exceeds 1/2. On both orbit points it equals −1/2. The scaled square thus majorizes the indicator while its constant term 3*A*/4 cancels exactly against −3*A*/4. Check 4a obtains ±15/2 at *A* = 10. No necessity claim about a particular bridge remains. The unchanged external preprint is background to these local arguments. I did not re-audit its main theorem.

## Minor findings from the recheck

1. **Closed, peaks** (README line 215, Check 1f). The first block gives densities 1 and 1/2. For *j* ≥ 1 the preceding endpoint has 2ʲ − 1 visits. Adding 2ʲ gives peak (2·2ʲ − 1)/(3·2ʲ − 2), equal to 3/4 at *j* = 1 and tending to 2/3. The miss block still forces a normalized endpoint cost above 1/8.
2. **Closed, prefix scope** ([C3.3](../../notes/phase94/Structure/Interpolation.md#L146), Check 4e). A depth-*d* split reads bit *T* + *d*. At *T* = 2 the strings 000 and 001 give 0 and 2 ordered splits. The zero character agrees, while (1, 1) separates distinct histories. The geometric chord bound works simultaneously for fixed finite lists. [GF-633](../../notes/phase89/Sparse/Backgrounds.md#L37) supplies the opposite limits. The finite test uses 64-bit completions for the chord check and longer strings for the 256 versus 24 transitions.
3. **Closed, menu and cut** (README lines 293, 302, 311). Requiring 11 forces error 1/4 on Fibonacci. The two words 01 and 10 alone each have error 1/12 on 0100 at *M* = 3. A cut through *M* + *r* − 1 covers every start for the longest word.
4. **Closed, finite controls** (README line 291, Checks 1f, 3, 4d). The first two models are labelled illustrative. Independently generating [BA-351](../../notes/phase90/Logarithms/README.md#L296) by comparing *s* + 4 with powers of the form 2^(2^j) gave counts (322, 95, 95, 0) at 512, hence 190 changes and ratio 30590/91457. Bits 33–64 encode 1108378657, clearing the required threshold at shift 32. For the compact jet test, 40 + 2·42 + 44 = 168 and the alternating sums at π/2 vanish, giving (4, 168, 0, 0, 0, 0). The tripled alternating cells lie within 1/4 of 1 and 2 respectively.
5. **Closed, state and citation** (README lines 278, 283). [CC-90](../../docs/registry/CC.toml#L1915) permits both multipliers 1 and 3. Each tripled hit forces a repeat in two positions, with multiplicity at most two. The counter is finite per width and unbounded overall. Only the numerator residue lives in the quotient ring.
6. **Closed, endpoints** (README lines 255–262). The partial parametrization ends at *T*ᵤ − 1. The complete-width identity covers *T*ᵤ. Depth zero is handled separately before counting *d* − 1 seam offsets.

## Independent replay and regression checks

On Windows AMD64, CPython 3.13.13, I ran `python -I -B` and `python -I -B -O` with the absolute path to [verify.py](../../notes/phase94/Structure/verify.py), once without arguments and once per `--negative` case in each mode. Each process started and ended in its own empty temporary directory. All four package files matched the pinned Git blobs before and after. Both positives exited 0 with empty stderr and exactly **1,754 bytes, 23 LF, zero CR**, identical to [expected.txt](../../notes/phase94/Structure/expected.txt). Wall times were 230 and 239 ms respectively.

| Input or output | SHA-256 |
| --- | --- |
| verify.py | d72f6ff7710905c5990d46b065105a54d2a12b624433f3ed4486bcb4a1b61e20 |
| expected.txt and each positive stdout | 77b967c7a737fe1dcfc0fcd198934e6e03967c063789f0922f238e651a6af1bb |

All eight corruptions exited 1 with empty stdout and one LF-terminated REJECT line naming the fault. Diagnostics were byte-identical across modes.

| Fault | Stderr bytes | Rejected mismatch |
| --- | ---: | --- |
| pair-divergence | 60 | 4162 versus 4160 |
| champernowne-potential | 49 | 1 versus 1/2 |
| fejer-duality | 235 | 5/8 versus 3/4 |
| hermite-conditioning | 58 | 174 versus 175 |

AST and arithmetic inspection found zero asserts, float or complex literals or constructors. Both true divisions use Fraction operands. Integer powers have nonnegative exponents.

I independently checked the endpoint and pair identities on all 16,380 binary strings of lengths 2–13. The continuation variance and product identities passed on all 4,096 binary strings of length 12 and 6,561 ternary strings of length 8 through depth three. Direct integer concatenation reproduced all complete-width word counts through width 12 for depths zero through the width and the potential bound at every cut through 45,057. A separate 30-term expansion of twice atanh(1/3) with geometric tail gave ln 2 pair counts (10, 14, 14, 22) at 60 and the shorter-coupling distance bound for both choices at every *N* from 2 through 63. For the eight-site Hermite optimizer I checked equal first moments modulo four and equal residue masses after adding a unit at zero for *k* = 1, 2, 5, 10, 25, 12345. The dual slack of 16 at either endpoint forces both endpoint weights to vanish at optimal mass 4*T* + 15.

These computations are finite certificates only. No benchmark status changes follow.
