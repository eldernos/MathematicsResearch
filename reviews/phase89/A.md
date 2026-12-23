# Phase 89 · Package A review (mechanisms of a late statistical transition)

This is a cross-model review by Claude Sonnet 5.6. It is not independent human peer review.

## Exact base

- Reviewed commit: `e395daaab52c8c008f0642d52bf0d14ff6cac18a`, tree `8ef68d5635ddd9198942eba848bf9c132fef49d4`
- Last commit touching `notes/phase89/Transitions/`: `d69d501a`
- Dispatch commit (execution base): `44e76ecf6e7057de095171fda54229e70e298da3`
- Blobs: `README.md` `36e180b5031fe36e68f0053fb9eb85aed593aa46`, `check.py` `2ade8e51f725a07e56309ea84546f4d7aca47bda`, `output.txt` `b78d8dd78a22498b740502f0bd076eae628e17ea`
- Brief: section A of `docs/phase89-dispatch.md`

## Verdict

**Accept after one correction (F1).** The other statements in the note hold under the checks below. F1 is a false boundary case in one sentence of A1. No later result in the note uses it. The note itself is unchanged by this review.

## Required fix

**F1. The exponential gap threshold is wrong at G = 2.** The note says that for every G ≥ 2 a distance at least G first occurs at n = M + ⌈log₂(G−1)⌉, which gives n = M at G = 2. But f(M−1) = M−1 and f(M) = M+1, so for M ≥ 2 distance 2 already occurs at n = M−1. The formula 1 + 2^t for the distance holds only for t ≥ 0. Direct enumeration fails at (M, G) = (2,2), (3,2), (8,2), (20,2) and nowhere else for M ∈ {1,2,3,8,20}, G ≤ 69.

Replace the sentence beginning "A distance at least G≥2 first occurs" and the start of the next one with:

> A distance at least G≥3 first occurs at n=M+⌈log₂(G−1)⌉. A distance at least 2 first occurs at n=max(1,M−1), because f(M)−f(M−1)=2 when M≥2. For G≥3 the width in source steps is logarithmic in G and the distance in output positions from M is ⌈log₂(G−1)⌉+2^⌈log₂(G−1)⌉.

`check.py` does not test this statement.

## Optional strengthening

**S1. The index bound for leading-zero-invariant automata is also sharp.** A2 proves that a first difference occurs at index at most b^{m+n−2}−1. Its example departs from zero at b^{s−2} with s states against one zero state, which attains the witness length but not this index bound. The bound is attained: take states q₀,…,q_{s−1}, send qᵢ to q_{i+1} on digit b−1 for i < s−1 and to q₀ on any other digit, keep q_{s−1} fixed on b−1, and emit 1 only at q_{s−1}. Leading zeros fix q₀, and the first index emitting 1 is b^{s−1}−1 = b^{m+n−2}−1. Checked for b = 2, 3, 10 and 2 ≤ s ≤ 5.

## Reasoning by statement

**Conventions.** Cylinders, start counts, the digit requirement N+k−1, extreme and star discrepancy, change density and Fourier means are distinct and consistent. Transition time, duration, amplitude, recovery and persistence are defined as the brief asks.

**A1, insertion.** Strict monotonicity of f leaves at most one source digit per place, and infinitely many holes make the expansion canonical. The hole count L−K(S+L)+K(S) is exact. For f(n) = n+⌊n²/M²⌋, the test f(n) ≤ N is equivalent to n+n²/M² < N+1, so K(N) = ⌈r(N+1)⌉−1. The short-window bound follows from r′(t) = (1+4t/M²)^(−1/2). The limit 1−2/(1+√(1+4c)) equals one half exactly at c = 2, and K(2M²) = M². The small-o case follows from N−K ≤ (K+1)²/M². For the exponential rule, the two-candidate inverse is correct: t ≤ h is forced, h−1 always fits when h does not, and the bit-length comparison never builds a power above the cutoff. The limit c/(1+c) is right. The exact matched length is correctly stated as source dependent: M−1 is guaranteed, and position M differs only if a_M ≠ 0. P_{0^k} → 1, D_N → 1, the Fourier limits and irrationality for sources with infinitely many nonzero digits follow from K(N) = o(N).

**A1, oscillating rule.** Full de Bruijn periods are exact and the incomplete one costs at most b^{j−k} per word, within the stated b^j. The dyadic mechanical word has segment counts within one of length times p_j. Since S_{j−1}/S_j → 0 and the accumulated error budget is O_b(b^j) = o(S_{j−1}), every interior cutoff is covered and the liminf and limsup are α and β. The all-fair variant is normal at all cutoffs, not only stage ends.

**A1, balanced examples.** The block 1^{q+1}0^{q−1} has one bias 1/(2q), change density 1/q and 00 frequency (q−2)/(2q). The word 01 repeated has balanced digits, change density 1 and no 00 or 11. The third phenomenon is compared through D_N, P_{00} and change density at its fair endpoints. A single table of the three under identical statistics would read better, but no claim is missing its proof.

**A1, recurrence and costs.** The countdown c_n = M−n emits exactly the first M−1 source digits. M is accounted for in initial data, rational height, register states and description length. The bit costs O(B³) (quadratic inverse), O(B) (exponential inverse) and the streaming bounds follow from schoolbook arithmetic, with oracle cost kept separate. Stage index j = O(log H) makes b^j polynomial in H for fixed b, so the oscillating rule is polynomial in index length when the endpoints are.

**A2, finite state bounds.** Partition refinement gives agreement forever after m+n−1 equal emissions, and the zero generator against an (m+n−1)-state chain shows m+n−2 are not enough. Exhaustive enumeration of all binary-output machine pairs with (m,n) = (1,2), (2,2), (2,3), (3,3) gives maximal agreement exactly m+n−2. The index-reading bounds m+n−2 (leading-zero invariant) and m+n−1 (canonical) are correct in both reading orders. The unbounded-counter examples, the r+s matching bound for monic constant-coefficient recurrences, and the warning that a finite candidate class gives identification without a limiting law are correct.

**A2, de Bruijn control.** At order k+1 only b^k of b^{k+1} words occur, so the maximal word error is (b−1)/b^{k+1} and D_N ≥ b^{−k−1} at every N. On b^k consecutive shifts the star and extreme discrepancies are at most b^{−k} and 2b^{−k}. Verified exactly for (b,k) = (2,1), (2,5), (3,3), (4,2), (10,2), including every partial-window word error.

**A3, square-root prefix.** It is genuine: ⌊√(2·10^24)⌋ = 1414213562373, so the first 12 fractional decimal digits of √2 are 414213562373. The checker confirms this by strict integer squares and by digit-by-digit reconstruction, and rejects both neighbouring values.

**A3, splice and complexity.** The shift identity and first-M decomposition give a difference of two signed errors in [−|I|, 1−|I|], so |D_N(x)−D_{N−M}(z)| ≤ M/N, likewise for the star version, and 2M/N for Fourier means. The inside-string start convention, the alignment in base b^d, the description length ⌈M log₂ b⌉, field preservation and the height bound (d+1)H(2b^M)^d are correct. Both tails are explicit and polynomial time, one normal and one with D → 1. The note rightly says a tail onset L₀ becomes N ≥ M+L₀, that worst-case accounting is vacuous at N = M, and that neither splice carries the arithmetic of √2.

**Claim scope.** The note keeps levels 0 and 1 apart from levels 2 to 4 and makes no claim about the actual constant beyond its certified prefix. The comparisons with Phases 15, 18, 30 and the discrepancy manuscript match the cited texts, and the relative link targets exist.

## Replay

On Hail (Python 3.14.4), in a fresh directory `/tmp/p89a-review.3wUisZ`, removed afterwards, with the committed LF blobs transferred by `scp`:

- `python3 -I -B check.py` and `python3 -I -B -O check.py` both reproduce `output.txt` byte for byte.
- SHA-256: `check.py` `dce3fd22b15713784e6d80b2510dbbf79f76a8cfbcefe3051709907b5e69e461`, `output.txt` `7e3d7b1320c121e3c6381dc6c9f686f4654d55c1fdb94d93b15f58672dc771de` (matches the note).
- A separate reviewer script (not committed, SHA-256 `d073aa2fd956b5dfdd355ffae38844562a877d546846048db94a84df11f4be06`) ran the window counts, F1 enumeration, half-hole identity, de Bruijn, Moore, S1, random splice-inequality and height-bound checks. All passed apart from the F1 counterexamples.

These are finite checks. The infinite statements rest on the written arguments.
