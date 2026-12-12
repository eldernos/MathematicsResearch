# Phase 46 R3 · Adversarial audit of W1-FG, W1-O, S0-Audit and S0-Hexagon

Reviewer: `claude-sonnet-5-5` (high), read-only audit of the four sol notes and their verifiers at `b8830da`. **Cross-provider AI review is not independent human peer review.** Nothing here upgrades an evidence label, a benchmark status or a registry entry. I changed no audited file.

## Verdicts

| Track | Verdict | Critical | Moderate | Minor |
| --- | --- | --- | --- | --- |
| W1-FG | **Pass.** Every headline claim reproduces. All of them rest on the Phase 45 inputs that the note imports, which I did not re-audit. | 0 | 1 | 3 |
| W1-O | **Pass.** The mathematics holds and the Barriers are stated honestly. | 0 | 0 | 3 |
| S0-Audit | **Pass.** The GF-385 correction is right but has not yet reached the public surfaces. | 0 | 1 | 1 |
| S0-Hexagon | **Pass as a conditional audit.** The deductions hold given the Hexagon theorems. Those theorems and the Lean replay stay unverified. | 0 | 1 | 1 |

There are no Critical findings. I found no false theorem, no wrong constant and no evidence-label inflation.

## Method

1. I ran all four verifiers under `python` and `python -O`. All four exit 0 with identical output.
2. I ran every verifier under an AST guard that routes every `/`, `**`, `//` and `%` through a float check. There was no float operand or result in 8,021,997 (FG), 60,162 (O), 207,011 (S0 audit) and 819,140 (S0 Hexagon) checked operations. The scripts contain no float literals, no `assert` statements and no `__debug__` use, so `-O` cannot disable a check. The verifiers raise explicitly.
3. I mutation-tested the verifiers with 14 single-constant mutations, run under `-O`.
   - Eleven were killed. Examples are the radix-8 weights, the `188/225` ratio, the theta table, the head recurrence, the ones-count recursion, the biased-head digits, the 16-carry edge, the corridor exponent and the decoder margin.
   - Three survived. All three only shrink coverage (chain depth, octal primes, 2-adic range), so survival is expected.
4. I re-derived the central claims independently with scratch code that does not import the audited scripts. It is not committed, and the results are quoted below.

## W1-FG

**Theorem 1, partition deadline.** The note states the bound as `RN·max{R, 2^55 B^6 s^2}`, which is `O(N (log N)^6 (log log N)^2)`.

- I rechecked every inequality of the proof: the `|A_t| ≤ H/8` count, both Chernoff estimates (`ln 2 < 3/4` and `ln 2 > 2/3` are the right slack), the failure bound `2Cp e^{-H/(24C)} < 1`, the energy mean `8bCr²log X/X ≤ δ²/8192`, and the constant `2·3·4·2^50 ≤ 2^55`.
- The `log log` exponent is correct as claimed. The saving comes from replacing Phase 45's cyclic colouring by a random one. A random colour thins `A_t` by `1/C`, so `δ` loses its factor `C` and `X` drops from `b^5 C^3 s` to `b^5 C s`. With `C = Θ(s)` this gives `s^2` rather than `s^4`. I found no hidden extra factor. The bank size `H` and the union bound have margin of order `2^43 b^5` against a requirement of order `b`.
- Imported and not re-audited: the Phase 45 jointly quantized shift lemma (its sign-coding count), the elementary prime count `H ≥ X/(8 log X)`, and the descent invariant. The note states these dependencies, and the ordinary-prime argument is only as strong as they are.

**Theorem 9, binary period-two chains.**

- All of the following hold. The identity `f = 1/2 + Σ (1−t_k)/a_{k+1}`, with `w_k ≡ k mod 4`, `t_3 = 3` and `t_k = 0` for even `k`. The loss budget `Σ (6+4m)/a_{8+4m} ≤ 188/(225 a_5)`, whose constant I recomputed independently as `(1/8)(6·16/15 + 4·(1/16)/(15/16)²) = 188/225`. The lower bound `1/2 + 37/(225 a_5)`. The upper bound `1/2 + 1/a_3 − 4/(3 a_4) < 5/8`. The indexing is consistent with S0: both notes use one-based `a_5`, and the note's "zero-based `a_0 = 2`" remark is correct.
- I tested 2,000 random chains (ratios in `{2,3,4,5,8}`, depth 10). Every exact level frequency lies inside the stated enclosure, once the proved tail error `Σ j/a_{j+1}` is allowed. The verifier itself only exercises depth 5 with ratios up to 4. A depth-7 replay of the verifier's own checks also passes.
- I computed the actual binary expansion of `x = Σ 1/(2^{a_k}−1)` for several chains. Both endpoints are sharp: `a = (2,4,8,2^14,…)` gives `0.62492`, approaching `5/8`, and `a = (2,2^12,…)` gives `0.50003`, approaching `1/2`. Neither endpoint is attained.
- The Liouville argument for `a_{k+1} = a_k^{k+1}` is valid. The error is positive and at most `2/a_{k+1}` along even `k`, against denominators dividing `a_k`.

**Theorem 10, the new theta core `90,040,545 = 3^3·5·7·151·631`.** I did not use the verifier's code path.

- Enumeration. I recomputed the GF-333 cores as iterated `gcd(Σ 2(−1)^n 2^{−n²}, m)` over a doubled period. The order-180 family gives 493 stable cores, of which exactly 239 have `ord_g(2) ≡ 0 mod 4`, matching the note. The order-84 family has 34 stable cores and none has order divisible by 4.
- Order test. I measured the largest width at which the exact row model is uniform, for widths 1 to 5. The core `90040545` is the only core with width 2 uniform and width 3 non-uniform, so its exact order is 2. All other cores have order exactly 1.
- Not order 3. The exact width-3 counts are `(2048, 2002, 2048, 2002, 2002, 2048, 2002, 2048)` out of 16,200, against 2,025 each for uniform. The row model closes, because `h_{n+90} = h_n`.
- Direct digit check. I expanded `φ(−1/2)/90040545` to 3·10^6 bits. The width-2 frequencies are within `2.2·10^−4` of `1/4`. The width-3 frequencies show the same high/low pattern as the table, with deviations up to `1.8·10^−3`. The comparison is only qualitative, since the O(√N) convergence is slow.
- Distinctness. The earlier core is `164365 = 5·71·463`, which is a different integer. Its width-3 bias is far smaller and is not resolvable at this depth, whereas the new core's bias is about 1.2% of the table and visible directly.

**Theorem 12 and the radix-8 witness.**

- Weights `(0,8,1,1,4,0,2,0)/16` have multipliers `bp`: `4` (digit 1), `1/2` (digits 2, 3), `2` (digit 4) and `1` (digit 6). The least and greatest greedy cycles have multipliers `4` and `1`, both ≥ 1. The sub-unit cycles are interior. The support is `[1/7, 6/7]`.
- Hand check. `13/56 = 0.1\overline{6}` in radix 8, so `F(13/56) = 1/2` and `F − x = 15/56`. Also `F(1/7) = 0`, so `F − x = −1/7`. The discrepancy is `15/56 + 1/7 = 23/56`.
- Global check. A 8^7-point grid computes `max(F−x) = 0.2678571` (enclosure width `4.8·10^−7`) and `min = −0.1428571`. This agrees with the verifier's policy iteration, which I treat as having been checked independently.

**Other items.**

- **Theorem 6, polynomial phases.** For `p = 3, 5, 7, 11, 13` and `e ≥ 2` there are 28 admissible `(p, e, s)`. In all of them the interpolation-product valuations vary across the rectangle, as the proof requires. The degree-9 radix-3 length-20 witness has all ten valuations equal to 4.
  - I also scanned every 10-point subset of each window of length 14 to 19, with both endpoints included. None has all-equal valuations, and length 20 is the first window that does. So this witness technique cannot narrow the interval 14–19, and the note's "between 14 and 19 inclusive" is the honest statement.
- **Theorem 11, Euler powers.** The quadratic-form argument is correct. `24n + A + B = Ax² + By²`, and primes `ℓ` with `−AB` a non-residue force `ℓ² | …`. The density product diverges to zero.
- **Proposition 4.** The width-two closed form `[c + c_11, 1 − c − c_00]` is correct.
- **Theorem 3.** The inequality `f_1^- ≥ s + (10/11) f_101^- + f_11^-` follows from `r_0 ≥ (Σ min(m,11) + 10 s_0)/11` and `n_1 = r_1 + n_11`. It is a correct deduction from the imported Phase 45 budget.
- **Theorem 7 and Theorem 13.** I read these and found no error, but I did not re-derive the polytope-volume and GF-262 inputs. They are inherited.

## W1-O

- **Theorem 7 and the non-chain family.** The coupling proof of (3) is correct. Orbit residues are units mod `Q`, so every orbit point is at distance ≥ `1/(b^L Q)` from the cylinder boundaries. The union bound `(m_K + L + 1/(b−1))σ_K` and Markov's inequality both check.
  - For the explicit family `{2, 3, 101, …}`: `10/21` has binary period `011110` with ones proportion `2/3`. At `K = 2`, `m_2 = 5`, `L = 1`, `b = 2` and `σ_2 ≤ 2/101`, so the ones frequency is at least `2/3 − 14/101 ≈ 0.528 > 1/2`.
  - The growth condition `a_{K+1} > K²(1 + Σ a_i)` gives `m_K σ_K ≤ 2/K² → 0`. The word frequencies are therefore computable for computable `A`, and the exponent `3 < 4·2` at `K = 1` is exempt because the bounds are imposed from `K = 2`.
  - Nonnormality for every reciprocal-summable support follows from `E dist(F, b^{P_K}F) ≤ 2σ_K/(b−1) → 0`, against `1/4` under a uniform law.
- **Proposition 6.** The Roth step is valid. The functional equation `z f(z) − (1+2z) f(z²) + (1+z) f(z⁴) = 0` is exact, because it equals `z(f(z)−f(z²)) − (1+z)(f(z²)−f(z⁴))`. The first-order relation `f(z) = f(z²) + z/(1−z)` already puts the ratio-2 tail inside Mahler's method. The note's `4 b^{−a_{K+1}}` tail constant and the `D_K` bound are right.
- **Theorem 1, #68 and #264.** The tail bounds `3/q_{H+1}^{k+1}` and `3/q_{L+1}` are correct. The equivalence "rational ⟺ eventual success" is proved correctly, and the propagation conditions are correct. Lemma 2 (Wilson protection) is correct, since `h! ≡ (−1)^{h+1}` has only the solution `h = 1` below the stated size. The Maynard clusters supply infinitely many such blocks.
  - Barrier 3 and Barrier 5 are correct as stated. The N-smooth part of `q_N + s_N` divides `s_N`, so `q_N + s_N ∤ q_N`.
  - Theorem 4 is correct: bounded shifts are decoded from the value, so noncomputable shifts give transcendental sums.
- **Theorem 8, #406.** All three parts are correct, and I confirmed them independently.
  - The multiplication-by-16 carry graph has edges `0 →1/1→ 5`, `5 →1/0→ 7`, `7 →0/1→ 2`, `2 →1/0→ 6`, `6 →0/0→ 2`, `6 →1/1→ 7`. The accepted length-14 prefixes are exactly the 86 prefixes of `0*·110·(10|110)*`, plus the all-zero word.
  - No positive `x < 3^13` with digits in `{0,1}` has `16x` in the same set.
  - `2^n` can only have ternary digits in `{0,1}` if `n` is even, so exponent gap 4 is excluded.
  - Whether the gap-4 exclusion is "Abram–Lagarias's" is a citation. The note derives it directly and credits the automaton, which is the right treatment.
- **Barrier 9.** The order of 2 mod `3^k` and the powers of 3 mod `2^r` (exactly the residues `≡ 1, 3 mod 8`) are right, and the extension needs at most eight ones.
- **Theorem 10, Mahler.** The equivalence is exactly what the note says. Removing the integer part and shifting past the last occurrence gives two or fewer digits. A one-digit tail is rational. The map for a digit pair is rational affine with nonzero slope, so the degree is preserved. The note's statement about the binary case and the single digit is also correct.
- **External input.** Saye's bound is real: the arXiv preprint 2202.13256 reports the result for `16 ≤ n ≤ 2·3^45`, and the paper is JIS 25, Art. 22.3.4. The note describes it as a finite computation that was not replayed, which is correct. The Dimitrov–Howe, Lagarias, Cook, Kovač–Tao and Tao–Teräväinen citations and Yu's November preprint (`arXiv:2611.35742`) were not independently reachable here.

## S0-Audit

- All nine families survive under the stated hypotheses. I rechecked the `37/(225 a_5)` bound, the `3/7 > 1/b` bound for `b ≥ 3`, and the GF-348 coefficients `0.5928` and `0.5663`, which are `1/(2 ln 2 ln K)` for `K = 3.376664` and `K = 3.57455391`.
- **GF-385 effective-access distinction.** The correction is correct. The branch construction `a_1 = 3, a_2 = 6`, then a choice `a_{k+1} ∈ {2a_k, 4a_k}` at even `k`, then `a_{k+2} = 32(k+2)a_{k+1}`, gives two disjoint ranges: `[15/(32 a_k), 17/(32 a_k)]` against `[15/(64 a_k), 17/(64 a_k)]`, in units of one-edit contributions. So there are uncountably many frequency values and hence noncomputable ones. The formula itself still holds for every strict chain.
- The Wave IV wording items are right. The R8 repair account and the Euler–Frobenius regression statement are consistent with the cited commit.

## S0-Hexagon

- **The theorem statement and the Hexagon IDs.** The two documents are `hexagonmath.org/2612.00356v3` (Yu) and `hexagonmath.org/2612.00426v1` (Krisman). Nowhere in the repository are they labelled as arXiv IDs. The arXiv items the note cites (Liu–Jiang–Zhang `2610.10192`, which exists; the OpenAI September 2026 preprint) are separate. I could not independently locate the Hexagon pages, hashes or Lean releases, so everything the note reports about them (PDF hashes, pinned commits, axiom transcripts, the partial Hail replay) is **External input** and unverified by me.
- **The deductions.** The following all check out. Given `H_b(x)` for every `b`, the support reduction with `k = ⌊E/J⌋ + 1` and `B = ∏ s^{⌊e_s/k⌋+1}` gives `q^{−1−ε} < |x − p/q|`. Fixed periods are excluded by `q = (b^h − 1) b^a`. Run lengths are `o(a)`, transitions are superlogarithmic, and the affine transfer is correct. The counter-example `(01)^{2^j}00` correctly shows that a single `H_2` cannot exclude period-two blocks.
- **`U_N/(log N)² → ∞`.** Given `H_2(ln 2)`, every `K > 1` is an admissible run-end ratio. The slab argument then gives `liminf U_N/(ln N)² ≥ 1/(2 ln 2 ln K)`, and letting `K ↓ 1` sends the coefficient to infinity. The slab count `Σ h_i = (ln C/(2 ln 2)) j² + O(j)` and the unwrapped criteria `2^{−h−1} ≥ 1/(M+1) > tails` are correct.
- **Wrap count.** I recomputed the `ln 2` flags exactly to shift 383. The result agrees with the script's 5 wrapped and 378 unwrapped shifts. A naive strict comparison also shows a sixth wrap at shift 1, which is an artefact of truncating two tails (there `u_1 = t_1`).

## Findings

### Moderate

- **M-1 · GF-385 "computable" wording is still published (S0-Audit, Wave IV).** `README.md:32`, `docs/principal-results.md:10`, `docs/registry/GF.toml:5734` and `docs/results.md:4633` still say GF-385 gives "computable word frequencies" for every strict chain. The S0 correction (formulas always, computability only with effective access to the chain) is mathematically right, but it is a pending follow-through. Until it is applied the surfaces overclaim. The W1-FG and W1-O notes themselves use the corrected scope.
- **M-2 · Wrong inference in a side bound (W1-FG, Proposition 5).** The note says the squarefree analogue gives "the weaker bound `m ≥ 2^52` uniformly in `a ≥ 2`". The displayed argument, `2τ(u) ≤ 4√u`, gives only `m ≥ 2^50` at `a = 2` and `m ≥ 2^54/9` for `a ≥ 3`. The bound `2^52` is numerically larger than `2^54/9`, so "weaker" is also wrong. The statement is true, because `1 + ω(u) ≥ 26` forces `u` to be a product of at least 25 odd primes. The verifier line `2**52 <= Fraction(9,4)*Fraction(2**54, 9)` is an identity (both sides equal `2^52`), not a check of this step. The proof step should be corrected.
- **M-3 · Evidence-label hygiene (S0-Hexagon).** The headline verdict uses "Unverified", which is not one of the seven standing labels. Sections 1 to 4 ("Downstream deductions") carry no inline **Conditional** or **External input** tag. Each deduction is stated under an explicit hypothesis `H_b(x)`, and the header says "kept Conditional", so the substance is correct, but a reader who lands on section 3 sees `U_N/(ln N)² → +∞` without a label. The Hexagon theorems, the PDF/hash/commit facts and the Lean axiom claims should be tagged **External input**, and the deductions **Conditional**.

### Minor

- **m-1 · Colour rotation looks redundant (W1-FG, Theorem 1).** For one label `(p, e)` and stages `i < i'`, the exponent `v_i = iP − ⌊log₂ q⌋` advances by exactly `(i'−i)P ≥ P = 2^255 ≫ r`. A collision `2^{v_i} k j = 2^{v_{i'}} k' j'` then forces `j = 2^{(i'−i)P} j' > r`, which is impossible, whatever the colours. If that holds, `C = 1` would suffice and the exponent of `log log N` could drop to 1. I could not find a reason in the note for the rotation, and I did not re-audit the Phase 45 structure. The stated bound is valid either way. I suggest the authors either use the sharpening or say why the rotation is needed.
- **m-2 · Tautological check (W1-O verifier).** `abs(shift) % gcd(denominator, factorial(n)) == 0` always holds, since `gcd(q + s, q) = gcd(s, q)` divides `s`. The preceding `factorial(n) % denominator != 0` is a real check, so no claim depends on the tautology.
- **m-3 · Coverage limits (W1-FG verifier).** The binary-chain replay covers levels up to 5 with ratios in `{2,3,4}`. The `t_k ≤ k` and `k ≡ 3 mod 4` losses beyond `k = 5` rest on the written proof, and `188/225` is only the series arithmetic. The S0 check `-2 <= corrections[2] <= -1` is weaker than the exact value `−2` that the text derives. The parameter checks (`2^36·9·16 < 2^50`, `s ∈ [9,100]`) match the proof's inequalities but are not tied to the objects of the construction. My independent depth-7 and random-chain replays (W1-FG section) cover the depth gap.
- **m-4 · List numbering (S0-Audit).** The Wave IV list item "3." sits after the "Replay receipt" section, outside its list.
- **m-5 · Novelty scope (W1-O, Theorem 1).** "Unshifted powers alone can extend the reach of GF-367 at fixed shifted head" is correct, but GF-367 already covers every increasing schedule by letting `H_i` grow. The gain is only that the shifted head need not be sampled further. The note should state the scope that way.
- **m-6 · Unverified external facts (all notes).** I could not independently access Yu's `arXiv:2611.35742`, the Hexagon pages, or the Dimitrov–Howe, Cook and Tao–Teräväinen statements. All stay **External input**.

## Scope

I reproduced finite computations and re-derived proofs, but did not rebuild any Lean package, did not run `lake`, and did not use Hail. Phase 45 lemmas imported by W1-FG (the shift lemma, the prime count, the descent invariant) and the GF-262, GF-333, GF-341, GF-380 and GF-134 inputs are inherited and were not re-audited. No claim here is independent human peer review, and no benchmark or registry status should change on the strength of this note.
