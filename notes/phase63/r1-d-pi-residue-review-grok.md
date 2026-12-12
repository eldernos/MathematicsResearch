# Review of the degree-64 minorant for one residue class of π

**Verdict.** Accept with minor fixes.

**Reviewer.** Grok 4.7 (xhigh), provider xAI, task `R1-D-PiResidue-Grok`. Independent replay on Windows AMD64, Python 3.13.13, at repository head `03e83e6d96c58511c3ecadd76b2fac546b3adad3`, with the two lane files untracked in the working tree.

Cross-provider AI review is internal review, not independent human peer review.

## Replay

Both of the following exited 0, wrote nothing to stderr, and produced byte-identical stdout:

~~~sh
python -I -B scripts/phase63_w1_d_pi_residue_sol.py
python -I -B -O scripts/phase63_w1_d_pi_residue_sol.py
~~~

The stdout is the note's transcript: 13 AST fixtures; mean `1629056`, weight `3140151872`, first moment `100811302592`; 124 odd and 132 even rounded quotients on the 256 even rows through 512; guarded even positions `146, 202, 250, 412, 490, 498` with base-4 positions `292, 404, 500, 824, 980, 996` and next hexadecimal digits `3, 2, 5, 4, 4, 5`; no literal crossings; two synthetic crossing fixtures; translation seed 128 with 3-primary part 729 and 80 rejections; synthetic two-row seed 66430 with 256 patterns.

| Artifact | Bytes | CR bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `scripts/phase63_w1_d_pi_residue_sol.py` | 18,600 | 0 | `82ea13bcd295cd4c0e1d3b614d53b3c0f630040f5ca0e944eea53179dadb7509` |
| `notes/phase63/w1-d-pi-residue-sol.md` | 18,875 | 0 | `b2cab7404c43375e82b610b8c38cd1da0758c227575fabf40720fa7ce03bfb09` |
| Stdout, each run | 678 | 0 | `b74e35220023a1ab6578af627b4f8f17c7f5aa21087358537868963cc0b3a9bf` |
| Stderr, each run | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The source and stdout hashes in the note match these bytes. An independent `ast.walk` of the verifier found 0 `ast.Div` nodes, 0 `ast.Assert` nodes, 0 float constants, 0 complex constants, and no `Name` or `Attribute` equal to `float`, `complex`, `eval`, `exec`, `compile`, or `__import__`. The 13 negative fixtures in `audit_self` are the cases the note lists, and `expect_failure` invokes each sample before the loop variable changes. Optimization leaves those paths in place: the checks raise `ValueError`, and the two stdouts match.

## Degree 64 and the edge of length 1/64

The coefficient identity was cleared directly for `0 ≤ j < 40`: the four-term BBP combination equals `(120j^2+151j+47)/((2j+1)(4j+3)(8j+1)(8j+5))`. The denominator is odd, so `E_n` is odd.

For `j ≥ 1` the product of the four linear factors is `j^4(2+1/j)(4+3/j)(8+1/j)(8+5/j)`, and the product of the parentheses is decreasing and equals `3·7·9·13 = 2457` at `j = 1`. Thus the denominator is at most `2457 j^4`. Exact expansion gives

\[
15\cdot(2j+1)(4j+3)(8j+1)(8j+5) - 64j^2(120j^2+151j+47)
= 5696j^3+7672j^2+2910j+225.
\]

Every coefficient on the right is positive, so `c_j < 15/(64j^2)`. Combined with the denominator bound and `120j^2+151j+47 > 120j^2`, one has `120/(2457j^2) < c_j`. The geometric majorant `∑_{m≥1} 16^{-m} = 1/15` then yields `τ_n < 1/(64(n+1)^2)`. The first omitted term alone exceeds `1/(512(n+1)^2)`, because `120·512 = 61440 > 39312 = 16·2457`. Both inequalities in (1) are strict. The displayed cubic matches this expansion.

Let `c = 5/64` and `I = [9/128, 11/128]`, an interval of length `1/64`. For circular distance at least `1/128`, the reduced angle `|2π(θ-c)|` in `[0, π]` is at least `π/64`. Two Machin terms at 5 and one at 239 give the rational lower sum `281476/89625 > 157/50`, and the alternating remainders keep the upper sum below 4, so `157/50 < π < 4`. The Taylor polynomial `1 - t^2/2 + t^4/24` is an upper bound for `cos t` on `[0, 1]` and is strictly decreasing there. Evaluating it at `157/3200 < π/64` and clearing the positive denominator `24·3200^4` gives the strict integer comparison of `2500` times that polynomial with `2497`. Hence `2500 cos x - 2497 < 0` off the open interval and at its endpoints, and `m ≤ 0` there.

On the closed arc of radius `1/256`, `|x| ≤ π/128 < 1/32` because `π < 4`. Then `2500 cos x ≥ 2500(1 - x^2/2) > 2500(1 - 1/2048) > 2497`. Also `63·π/128 < π/2` because `126 < 128`, so every factor `cos((j-1)x)` is positive. The weights `p_j = j(65-j)` are positive, the vector sum has positive real part, and `m > 0` on that arc. Positivity of `m` forces `θ` into the interior of `I`. That is the hexadecimal guard: the representative of `X_n` modulo 16 lies in `(1, 3/2)`, so the ordinary digit is 1.

The autocorrelation `R_k = ∑_{j=1}^{64-k} p_j p_{j+k}` was summed directly and compared with the closed form. With `t = 65 - k` and `n = t - 1`,

\[
\sum_{j=1}^{n} j(t-j) = t(t^2-1)/6, \qquad \sum_{j=1}^{n} j^2(t-j)^2 = t(t^4-1)/30,
\]

and the summand identity `p_j p_{j+k} = j^2(t-j)^2 + 65k j(t-j)` produces `30 R_k = t^5 - t + 325k(t^3 - t)`. Direct summation agrees for every `k = 0, …, 65`. In particular `R_0 = 38676352`, `R_1 = 38630592`, `R_63 = 4096`, and `R_64 = 0`. The cosine multiplication rule gives `b_k = 1250(R_{|k-1|} + R_{k+1}) - 2497 R_k`. Then `b_0 = 1629056`, every `b_k` for `1 ≤ k ≤ 64` is positive, `b_64 = 1250·4096 = 5120000`, `∑_{k=1}^{64} b_k = 3140151872`, and `∑_{k=1}^{64} k b_k = 100811302592`. The constant term is the integral, so `∫_0^1 m = 1629056 > 0`. All 64 cosine coefficients are positive, so the maximum is `b_0 + 2∑ b_k = 6281932800`, attained at `c`, and this equals `3(∑ p_j)^2` because the prefactor equals 3 when `cos x = 1`. Division by that maximum is a pointwise minorant of the indicator of `I`.

Minimality at length `1/64` is the equality case of the sampling obstruction, and it holds. The 64-point grid `9/128 + j/64` for `j = 0, …, 63` is 64 distinct points on the circle. Its only meetings with the closed interval are the two endpoints. For a trigonometric polynomial of degree at most 63, the grid mean equals the integral: every frequency `k` with `1 ≤ |k| ≤ 63` sums to zero over the 64th roots of unity, for any offset. A continuous function that is nonpositive off the open interval is nonpositive at the endpoints as well, so every grid sample is ≤ 0 and the integral is ≤ 0. The endpoints lie on the grid, and the sign condition forces those samples to be nonpositive. That is what closes the edge `δ = 1/64`. If the endpoints were allowed to equal 1, the grid mean would be bounded by `1/32`, which leaves room for a positive integral in degree 63. The note uses the stronger sign condition, the constructed `m` satisfies it, and `b_64 > 0`, so degree 64 is necessary and achieved. The verifier checks the same weights, the Taylor comparison, and that this grid misses the open interval.

The conditional Fourier criterion is one-sided in the right direction. `∑_{j=1}^M m(θ_{2j}) = M(μ - E_H(N))`. If this is at least `Mε`, negative samples increase the mass that the positive samples must supply, and each sample is at most `μ + 2W`, so there are at least `Mε/(μ+2W)` rows where `m > 0`. Those rows are guarded even rows. A vanishing margin needs an unbounded unnormalized excess; a bounded excess can come from finitely many hits. The triangle threshold `μ/(2W) = 89/343111` is the common entrywise bound, and the note keeps the sharper directed sum (3) for cancellation between frequencies. This remains a sufficient condition for the literal sequence. It is labeled Conditional, and the cofinal estimate is labeled Open.

## Indexing

For `n ≥ 1`, `u_n = ⌊16^n π⌋ mod 16` is the hexadecimal digit at one-based fractional place `n`, and the same digit sits at zero-based offset `n-1`. An independent BBP enclosure `H_n < 16^n π < H_n + β_n`, with no Machin input, pins the first twenty digits as `243F6A8885A308D31319`, the ordinary expansion. Place 1 is 2 and place 2 is 4, which is the verifier's anchor on `rows[1]` and `rows[2]`. The place index is `n` on both the one-based and the shifted zero-based reading.

Because `4^{2n} = 16^n` and `0 ≤ {16^n π} < 1`, the one-based base-4 digits at places `2n-1` and `2n` are `(⌊u_n/4⌋, u_n mod 4)`. Under the guard, `u_n = 1`, so the pair is `(0, 1)`. The six even pairs in the note are exactly the even `n ≤ 512` at which the head residue lies in `[9/8, 11/8]`. The same BBP enclosure pins their next hexadecimal digits as `3, 2, 5, 4, 4, 5`. Place 19 is hexadecimal 1 and lies outside the guard, so the guard is a proper subset of the digit-1 rows. The verifier's check that some successor digit differs from 1 agrees with those six successors.

## Unadjusted clearance and BA-290

The truncation rule keeps the 5-series at an even number of terms and the 239-series at an odd number, and it stops at the least such orders with `a^{2K_a+1} ≥ 2^{14}·16^n(n+1)^3`. The alternating remainders are positive and strictly smaller than the first omitted term, so `0 < 16^n π - 16^n T_n < σ_n = 1/(512(n+1)^3)`. The crude width is at most `20/(16384(n+1)^3) < σ_n`. From (1), `τ_n > (n+1)σ_n`, so the gap `G_n = 16^n T_n - H_n` lies in `(0, β_n)`.

At an even seed, `P = 3^{v_3(E_n)}`. For the largest `r ≥ 1` with `3^{2r} ≤ 8n+1`, the index `j = (3^{2r}-1)/8` is an integer in `1, …, n` and `8j+1 = 3^{2r}`. The slot `8j+4` then has valuation exactly 1, while `8j+5` and `8j+6` have valuation 0. The ultrametric inequality on the four-term combination gives `v_3(c_j) = -2r`. Direct checks for `r = 1, …, 8` agree, and the reduced valuation is exactly `2r`. Hence `P ≥ 3^{2r} > (8n+1)/9`. In the other direction, `v_3` of a reduced denominator is at most the maximum slot valuation among `8j+1`, `8j+4`, `8j+5`, and `8j+6`. Those odd parts are at most `8n+5`. A scan of the running maximum for every `n ≤ 4000` found `P ≤ 8n+5` and the matching lower bound throughout. The note's one-sentence appeal to the combined denominator is the maximum-slot bound just stated.

A nonzero compatible translate changes the head by `16^j Δ` with `|Δ| ≥ 16/P`. The absolute displacement is at least `16/(8n+5)`. This exceeds `β_n`, because `1024(n+1)^2 - (8n+5) = 1024n^2 + 2040n + 1019 > 0`, and `β_n ≥ β_{n+j}`. The literal gap sits in an open interval of length `β_{n+j}`, so every nonzero translate leaves that interval. Joint translation of the Machin sum leaves the gap unchanged. The rejection is the test that keeps `T_{n+j}` on the literal row. The cylinder argument shows that the raw congruences and the recurrence leave both the guarded digit and the sign of `m` free. The verifier realizes 16 cylinders at seed 128, preserves the raw classes through row 132, and records `16·5 = 80` unadjusted rejections. The synthetic seed `(3^{12}-1)/8 = 66430` has 3-power `3^{12} > 16^4` and rejects all 256 two-row patterns. That sample illustrates the general uniqueness statement. The statement imposes no positive lower density of literal hits by itself.

The separation from BA-278 matches the registered barrier. The control `y_8` meets the two-sided and smooth-denominator hypotheses while `D_N(y_8; 2) → 1` and `D_N(y_8; 16) → 1`, and the literal series is separated by the unadjusted term `16^n(π - y_8)`. The local BA-290 translates and this global model test different hypotheses. The wording of the counts on `y_8` is Minor 2 below.

The coupling estimate (5) follows from `|e(ku)-e(kv)| ≤ 2π k |u-v|` and `∑_{j≥1} β_{2j}/16 < 1/4096`. The comparison `(2j+1)^2 > 4j(j+1)` turns the series into a telescoping sum equal to `1/4096`. Thus `M|E_T - E_H| < π W_1/1024`. Since `π < 4`, this is `< W_1/256`. Replacing `2π` by 8 produces the rational allowance `W_1 ∑ G_{2j}`. The Machin tail is summable, and summability alone does not force `M(μ - E_T) → +∞`. The note keeps that estimate conditional.

## The parity fallback and both crossing corrections

The rounding `[z] = ⌊z+1/2⌋` has signed error in `[-1/2, 1/2)`. For `n ≥ 1`, `0 < c_n < 1/2`, and both `d_n` and `g_n` lie in `[-8, 8]`. The relation `16 z_{n-1} = g_n - h + z_n` holds because `16h/15 = h + h/15`, and `|z_n| ≤ 1/2 + 7/15 = 29/30 < 1`. Whenever `g_n ≠ h`, the integer gap is at least 1 and determines `sgn(z_{n-1})`. Identity (6) is `w_{n-1}(g_n - h) = |g_n - h|`. The ordinary digit formula with `κ_j = 1_{e_j<0}` matches `⌊X_n⌋ = m_n - κ_n`.

A crossing is a half-integer in `(H_j, X_j]`, so the fractional part of `X_j` is `1/2 + v` with `0 < v < β_j`. For `l ≥ 1`, `16^l/2` is an integer. If `16^l β_j ≤ 1/2`, the fractional part at row `j+l` equals `16^l v < 1/2` and that row is not a crossing. Discarding the first `⌈√N⌉` rows leaves a minimal gap of order `log N`, so the crossing count through `N` is `O(N/log N)`. At the successor, `0 < 16v < 1/4` and the tail is `< 1/64`, and both heads round to `16⌊X_j⌋ + 8`. Thus `(d_{j+1}, g_{j+1}) = (8, -8)`. On a guarded digit-1 row the head residue lies in `[1.125, 1.375]`, the tail stays below `1/2`, `χ_n = 0`, and `d_n ≡ 1 (mod 16)` with `d_n ∈ [-8, 8]` forces `d_n = 1`. A predecessor crossing would force `d_n = 8`, so the predecessor is not a crossing, and `g_n = 1`.

The odd class `E_n ≤ 2a_n < 3E_n` is the representative in `[1/2, 3/2)`, which is where the nearest integer of the mod-2 residue equals 1. Let `O` count that class on even rows `2 ≤ n ≤ N` and let `V = M - O` with `M = ⌊N/2⌋`. Summing (6) over even rows whose BBP parity is opposite `h` loses a guaranteed unit only when the current crossing makes `g_n = h`. A predecessor crossing has `g_n = -8`, which differs from every `h ∈ [-7, 7]`, and the signed correction in (6) has magnitude 16. The successor of a crossing has `χ_n = 0`, so the parity of `m_n` remains the parity of `r_n`. The current-endpoint correction has magnitude 1 and can change that parity. The two endpoint sums `X_+` and `X_-` charge disjoint rows and are `O(N/log N)`, hence `o(N)`. For the BBP counts themselves the crossings do not reduce the bound: `d_n ≡ r_n (mod 2)`, so `A_0(0, N) ≥ O(N)` and `min_{|h|≤7} A_h(0, N) ≥ min(O(N), V(N))`.

Along cofinal cuts, `8 min(O, V) ≥ N` gives `L_N/N ≥ 1/8` and `C_N/N ≥ 1/8` in the sense of Phase 60. Those equivalences then give `D^-(π; 16) < 1` and `D^-(π; 2) < 1`. A positive upper density of the odd class alone gives the binary equivalence. Balance of the two parities leaves the hexadecimal digit free. Replacing `(-1)^{r_n}` by `(-1)^{m_n}` changes the even-row character sum by `-2 ∑ (-1)^{r_n} χ_n`, of magnitude at most `2X_+ = o(N)`, so a linear deficit for one sum is a linear deficit for the other. The criterion stays Conditional, and the note marks the cofinal share Open. The verifier's empty literal crossing lists, the score lower bound `min(scores) ≥ min(odd, even)` when there are no current crossings, and the two synthetic crossings at rows 20 and 21 agree with this bookkeeping. Each synthetic edge rejects omission of the nonzero endpoint for all fifteen modes.

Section 5's absolute gate (8), the sufficient Machin inequality (9), and the lattice recovery (10) match the gap `0 < E_n G_n < 16Q`. The half-integer test on `Y_n` certifies `χ_n` when the Machin interval lies entirely on one side of `r_n + 1/2`, and the remaining case is the refinement the verifier runs. A joint translate preserves the gap and can flip both the parity and the guard, so a translation-invariant relative-gap statement is short of (8)–(10).

## Evidence labels

External input is confined to the BBP formula, Machin's identity, and irrationality of π as the reason absolute refinement terminates. The minorant, the index identities, the clearance rejection, the crossing corrections, and the lattice gate are Paper proof. The cofinal Fourier bound and `8 min(O, V) ≥ N` are Conditional sufficient criteria. The positive-density statements are Open. The verifier and the six even hits are a Finite certificate, and the note calls those hits finite measurements. There is no kernel-verified claim and no benchmark-status claim. The registered anchors used by the note are at the cited lines: `GF-540` at `docs/registry/GF.toml` line 8265, `BA-278` at `docs/atlas/barriers.toml` line 4471, and `BA-290` at line 4663.

## Findings

### Critical

None.

### Major

None.

### Minor

1. **Even-row census read as a complete list.** The six pairs `(146, 292)`, `(202, 404)`, `(250, 500)`, `(412, 824)`, `(490, 980)`, and `(498, 996)`, with next digits `3, 2, 5, 4, 4, 5`, are exactly the even guarded digit-1 rows for `1 ≤ n ≤ 512`. The same BBP enclosure finds six odd guarded digit-1 rows in that range: `17, 77, 299, 335, 403, 461`. Place 17 is hexadecimal 1 in the ordinary expansion `243F6A8885A308D31319`. The verifier skips odd `n` before it records a witness, which fits the even-row sum (3). The sentences "the six guarded hits" and "the six guarded pairs" read as a census of the certified range. Name them as even rows.

2. **BA-278 counts grow.** The paragraph separates `y_8` from the literal series by the unadjusted term `16^n(π - y_8)`, and it says that both limiting discrepancies are maximal. Both of those statements match the registered barrier. The barrier also has `1 - D_N = O((log N)^3/N)` in bases 2 and 16, with superlogarithmic divergence of the active counts on proportional windows, and Phase 61 confines the nonzero pairs `(0, 1)` and `(8, -8)` to that spike set. The odd-increment count tends to infinity. The alphabet `{0, 8}` omits hexadecimal digit 1. Replace the sentence that both the guarded 1 count and the odd count are bounded with this growth.

### Nit

1. **Display (1) has an unmatched vertical bar.** The lower bound is the positive quantity `1/(512(n+1)^2)`. The opening `|` before the fraction has no closing bar.

## Conclusion

The degree-64 trigonometric minorant has positive mean, is nonpositive off the open guard, and is minimal in that sign class, including at length `1/64`. The one-based hexadecimal place `n` and the base-4 places `2n-1, 2n` agree with the ordinary expansion. Every nonzero BA-290 translate on a fixed literal Machin row fails the unadjusted gap. The parity criterion `8 min(O, V) ≥ N` survives both crossing corrections, each of which is `o(N)`. The dual-mode replay, the hashes, and the AST restrictions agree with the note. The two minor items are wording in the finite census and in the BA-278 paragraph.

Cross-provider AI review is internal review, not independent human peer review.
