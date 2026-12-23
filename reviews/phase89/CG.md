# Phase 89 review of C and G: persistence and initialization

Reviewed head: `e395daaab52c8c008f0642d52bf0d14ff6cac18a`. Scope: packages C and G of the [dispatch](../../docs/phase89-dispatch.md), the [persistence note](../../notes/phase89/Persistence/README.md), the [Champernowne note](../../notes/phase89/Persistence/Champernowne.md), the [certificate note](../../notes/phase89/Certificates/README.md) and both checkers. This is a cross-model review, not independent human peer review.

## Verdict

**The mathematics is accepted. The claimed benefit of the certificate needs qualification before it is quoted.**

- The all-prefix contraction theorem, count bound (1), recurrence (2) and initialized bound (3) are correct as paper proofs. No counterexample or endpoint error was found.
- The binary seed at N₀ = 63·2⁶⁴ + 1 = 1162144876643701751809 is correct, including its last seven overlapping starts.
- The seed strictly improves the note's own seed-free estimate at every later cutoff. The gain is transient, the advertised 1/9 cap holds without a seed, and a small seed-free refinement beats the seeded bound from the end of width 65 onward (finding 1).
- G is only partly delivered. There is no Phase 89 persistence or certificate module in Lean, and the constant certificates have no transfer to later prefixes.

## Reconstruction

**Contraction.** Floor halving from M gives n_{i+1} = 2n_i or 2n_i + 1. Adding one point changes D_n by at most 1/(n+1), so an odd step costs at most 1/(2n_i+1). Unrolling the last K steps gives ρᴷ + max g/(1−ρ). The stated choices make each term at most ε/2. The condition M ≥ 2ᴷH keeps every scale used at or above H. This needs the recurrence at every integer n ≥ N₀. Dyadic endpoints alone do not suffice, as the note says and its drift example shows. The additive criterion, its integral tail, the seed-band bound and the telescoping variable-factor bound also check.

**Bound (1).** Take a column with d digits left in a width-r integer, 1 ≤ d < r. The orbit point lies in the cell given by the residue modulo bᵈ, whatever digits follow, so a crossing or carry needs no special case. A full residue cycle has centered error at most 2 for a half-open interval, and an incomplete one has error at most bᵈ−1. Summing over d and adding the leading column gives λ_b A_r + Q_r. Fragments cost at most one per digit.

**Recurrence (2).** From T_{r+1} = bT_r + b^{r+1} − 1, the range [n,2n) ends in width at most r+1. It contains at most n/r whole integers and at most two fragments. The bound h_b(n), the constant K_b and the threshold ε/4 follow, starting at n = T₁ with no exceptions.

**Bound (3) and the 1/9 cap.** Because N₀ ends a complete width, B(0,M) = B(0,N₀) + B(N₀,M) exactly. For the cap, R = r(M−1) is the right index: M−1 is the last start. The three terms 3/65, 4/63 and 65/T₆₄ are valid and sum below 1/9. At M = N₀ the cap follows from e₀ < 3/65.

## Counting audit

| Item | Result |
| --- | --- |
| Starts and digits | Starts 0,…,N₀−1 with word length 8 need N₀+7 digits. The seven extra digits are `1000000`, the head of 2⁶⁴. |
| Complete width | c_w = 2^{r−8}(ones(w) + (r−8)/2). The total over w is r·2^{r−1}, the number of starts in the width. |
| Crossings | With a digits left, the count is 2^{r−8} exactly when digit a+1 of w is 1. Independence of residue and successor prefix needs r ≥ 8. |
| Carry | Replacing successor 2ʳ by 2^{r−1} preserves both the all-ones predecessor residue and the prefix 10…0. |
| Widths below 8 | T₇ starts are read literally with seven lookahead digits, which covers words meeting more than two integers. |
| Incomplete words and integers | No unread start is counted. Partial integers in [N₀,M) are charged to F. M = N₀+1 costs at most 1. |
| Arbitrary intervals | The range of S_j is the largest grid error of either sign. Inner and outer grid intervals add at most 2/256. |

The exact seed bound is e₀ = 5460236245818027279277/297509088420787648463104 ≈ 0.018353, of which 0.0078125 is grid loss. The seed-free value is U₀ ≈ 0.079365.

## Findings

### 1. The benefit is real but short-lived, and mostly recovers slack (correct the wording)

The gain N₀(U₀−e₀)/M decays like 1/M, while the bound itself has order 1/log M. The seed does not improve the asymptotic rate or the contraction modulus.

| End of width | Gain in D bound | Share of the seed-free bound |
| ---: | ---: | ---: |
| 64 | 0.0610 | 77% |
| 65 | 0.0300 | 38% |
| 66 | 0.0148 | 19% |
| 70 | 0.00087 | 1.2% |
| 80 | 7.4·10⁻⁷ | 0.0012% |

**The 1/9 cap needs no certificate.** Use U₀ in (3) and keep the minimum with M−N₀. The peak in width 65 is at most 0.10902 < 1/9, and later peaks are smaller. The seeded curve has a peak bound of 0.09944, in width 70. The note concedes that the coarse cap may lose the improvement. It does not say that the cap is available seed-free, so 1/9 must not be cited as a consequence of initialization.

**A better seed-free bound overtakes the seed.** In a complete width, A_r = (b−1)b^{r−1} is divisible by every bᵈ with d < r. All incomplete-cycle costs vanish, so Q_r can be dropped there. In binary this gives, with no histogram,

```math
D_{T_u}\le\frac{3(2^u-1)}{T_u}.
```

| Bound from N₀ onward | At N₀ | End of width 65 | Peak bound |
| --- | ---: | ---: | ---: |
| Note, seed-free | 0.07937 | 0.07812 | 0.10902 |
| Note, seeded | 0.01835 | 0.04810 | 0.09944 |
| Complete widths credited, seed-free | 0.04762 | 0.04688 | 0.07830 |
| Complete widths credited, seeded | 0.01835 | 0.03247 | 0.07202 |

The seed still helps after this refinement, by N₀(0.04762−0.01835)/M. Recommended change: credit complete widths in (1), compare against that baseline, and state a uniform cap that the seed-free curve does not meet, or state none.

### 2. The seed is an arithmetic calculation, not an observed prefix (clarify)

The histogram comes from the closed count for complete widths and uses the same succession rule as the tail proof. The same formula gives a seed at every T_u, so a later T_u can replace this one at negligible cost. The example shows that (3) accepts a certified state. It is not evidence that observing digits adds information beyond this generator's rule.

### 3. Two rejection tests are weaker than described (minor)

- The histogram corruption runs after the two counts have been compared and changes the total. Moving 2⁶⁰ counts from bin 0 to bin 255 keeps the total, and `grid_bound` accepts it, returning about 0.01935. The preceding equality check would catch such a change if it were applied earlier. Add that case.
- The lookahead rejection uses the toy string `01010101`, not the width-64 seed.

### 4. The certificate package does not meet the G2 interface (omission)

- The checker certifies finite windows for π, *e*, ln 2 and others. It has no inherited state or transfer rule, which its note states plainly. Its onset and cutoff rejections test standalone comparison helpers, not fields of a certificate.
- The only instantiated transfer is the prose and special-purpose script for Champernowne. G2 asks for the weighted update, a general propagation lemma and one instance in Lean. None is present at this head.
- The certificate note says its replays are unverified. Both modes now reproduce the frozen output (below), so that sentence can be updated.

## Matched bad tails

Each tail agrees with the first N₀+7 digits, so it has the same histogram and the same valid e₀.

1. **Zeros forever.** At least N₀−7 of the first 2N₀ orbit points are zero, so D_{2N₀} ≥ (N₀−7)/(2N₀) ≈ 0.5. Recurrence (2) would allow only about 0.057. This confirms the note. The same lower-bound test already exceeds (3) after about 0.0525·N₀ further starts.
2. **Increasing integers with gaps.** After width 64, concatenate in order only the multiples of 2^{⌊r/2⌋} in each width r ≥ 65. The first is 2⁶⁴, so the lookahead agrees. Every block is an ordinary integer expansion and the blocks increase. The trailing ⌊r/2⌋ digits of each block are zero and later widths eventually dominate the prefix, so every fixed zero word has lower frequency at least 1/2. Hence limsup D_N ≥ 1/2. The proof fails where it should: these integers do not run through residue cycles. Correct width, order and carry format are therefore not enough. Consecutive succession is the essential field.
3. **Late collapse.** Follow the true expansion through T_{64+J}, then append zeros. For any fixed J this passes every check confined to that range. Verifying (2) at finitely many scales cannot replace its proof.

The finite seed alone therefore gives no permanent gap. The conclusion comes from the seed together with (1) for the actual generator.

## Tests

All runs used an isolated scratch directory on Hail (Linux, Python 3.14.4), since removed. Sources were taken from the reviewed head.

- Both checkers returned 0 and matched their frozen output byte for byte, normally and under `-O`. All four source and output hashes match the notes. The three malformed persistence inputs returned 1 in both modes with the documented messages.
- A separate script (SHA-256 `5cdd57c5ae575c45333a3c254a5064d0076cda9e4bce6e8b94aa2d6687244334`, not committed) compared (1) with extreme discrepancy over all intervals on 3,120 start ranges in each of bases 2 and 3. It also checked (2) at every n from T₁ through 350 and the one-step bound through 700. Points used 40 binary or 26 ternary lookahead digits, with tolerance 10⁻⁶.
- Closed histograms matched literal counts at every T_u for u = 8,…,13. For u = 8,…,12 the measured discrepancy lay between the grid value and e₀, and below the refined seed-free bound.
- The script recomputed e₀ and U₀ exactly and produced the tables above. Peak values are upper bounds computed for widths 65–399. Beyond that both curves are far below 1/9.

These finite tests support the proofs but do not replace them.

## Not reviewed

The Becher–Graus citation was not checked against the publication. The sharp word envelopes and slow-drift example in C1 and C3 were read and replayed, but not independently retested. The arithmetic series behind the constant certificates were read and replayed, not rederived in a separate implementation. No Lean build, site build or phase verification was run.
