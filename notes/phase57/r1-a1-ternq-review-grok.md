# R1-A1-TernQ-Grok review of W1-A1-TernQ

**Reviewer.** R1-A1-TernQ-Grok (`Grok 4.7`), cross-provider review of `W1-A1-TernQ` (`Sol xhigh`).

**Audited files.** [Lane note](w1-a1-ternary-language-sol.md) and [verifier](../../scripts/phase57_w1_a1_ternary_sol.py). Cross-read against [Phase 56 recurrence](../../NormalityChecker/Phase56ClassicalRecurrence.lean), [Phase 56 ternary note](../phase56/w1-ternary-quadratics-astra.md), [Phase 51 interval theorem](../phase51/w1-a2-quadratics-words-deg-astra.md), and [Phase 51 Wave II](../phase51/w2-exchange-quadratics-degree-d-astra.md).

**Status.** Cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. No file other than this review was edited. No commit was made.

## Verdict

**Accept.**

No Critical, Major, or Minor defect. The uniform length-`13k` caps, the four explicit controls after every genuine prefix of depth at least 20, and the stated bridge and large-root carry limitations re-derive. The executable certificate replays on Windows and on Hail with the recorded hashes. Prescribed ternary recurrence of the digit 1, including `OB-02`, stays **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

**N-1. The sampled two-cut congruence is an identity of every base-3 integer.** In `control_checks`, at even absolute depth `m = 2n` with `q = 3^n` and `h = q^2`, the test

```text
M^2 ≡ 2 q P V + V^2  (mod h),    V = M mod q,    P = floor(M / q)
```

holds for every integer `M`. It does not use the row polynomial. The substantive finite checks are the exact floor transport, the centered transport, the companion-carry enclosure, the residue bands, and the centered congruence (2). The identity is correctly stated in §1; it does not constrain the control.

## Replay

Windows 11, CPython 3.13.13, and Hail, Linux, CPython 3.14.4. Both hosts ran

```text
python -I -B scripts/phase57_w1_a1_ternary_sol.py
python -I -B -O scripts/phase57_w1_a1_ternary_sol.py
```

on the same source bytes. Each process exited 0. Stdout was byte-identical ASCII, 547 bytes, 6 LF, zero CR. Stderr was empty. Hail executed those bytes and removed its temporary copy.

- Source SHA-256 `941f5d6688a639c22b462f2d7ffc51f02e40b0a39f5defc7ff51f27bac9d2873` (18,448 bytes, LF, zero CR).
- Stdout SHA-256 `ad2f9ba60c37e18b4b539735bef55683d2600b1266206f4723ec0fe319319ab8`.
- Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

These are the hashes printed in §7.

An independent `ast` walk found zero `ast.Div`, zero `ast.Assert`, zero `float` or `complex` constants, and zero `float`, `complex`, `eval`, or `exec` names. Every power is an integer power whose exponent is a nonnegative integer literal or a name bound only to a nonnegative depth, gap, or index. The embedded audit rejects the six mutations named in §7. The printed line `AST mutants rejected: 6; suffix endpoint worst-cell checks: 4` matches that count and the four rows.

The printed certificate is

| Row | Cap of 8192 | Stable states | Max rank | Graft cells | Tail lengths at depths 20, 21, 28, 56 | Centered pairs |
|---|---:|---:|---:|---|---|---:|
| √5 | 2106 | 3515/4000 | 10 | [3005, 3401) | 967, 972, 941, 969 | 3639 |
| φ−1 | 1893 | 13486/16000 | 10 | [1005, 1401) | 971, 988, 972, 972 | 5103 |
| √2 | 2130 | 15732/16000 | 10 | [20, 1336) | 941, 953, 953, 958 | 5224 |
| √8 | 2658 | 3962/4000 | 8 | [20, 1336) | 925, 941, 929, 931 | 3834 |

The excluded counts in §2 are the complements `8192 − C`: `6086`, `6299`, `6062`, and `5534`. A second call to the same control and checker reproduced the four centered-pair totals as sums over the four depths.

## 1. Uniform late-cut sieve

Work in the pairs `x = φ − 1`, `y = √5`, `K_0 = 1`, and `x = √2`, `y = √8`, `K_0 = 0`, so `y = 2x + K_0`. The coefficient pairs `(B, C)` in the order √5, φ−1, √2, √8 are `(0, −5)`, `(1, −1)`, `(0, −2)`, `(0, −8)`. Integer translation identifies the fractional trits of `φ` with those of `φ − 1`, and the two norm values agree after that translation. The caps below are therefore the caps for `φ`, √5, √2, and √8.

The floor and centered transports re-derive from `F_y(2X + K_0) = 4 F_x(X)`. For `c ∈ {0, 1}` one has `c^2 = c`, which is the extra `+1` in the floor-norm identity. The centered shift `δ` keeps the square term. Both normalized identities are the first-order expansion of `Q_t` along the root. The suffix identity (1) is polynomial algebra and does not use the root equation. On a symbolic value `z_*` the mixed-term discrepancy is exactly `q^2 F_t(z_*)`. Direct evaluation of both pairs through depth 40 produced no transport or parity failure.

The balanced congruence (2) is the expansion of `A_j = 3^g A_i + b_j` together with `A_i ≡ b_i (mod 3)`. For `g ≥ 1` and `i ≥ 1` the terms in `B`, `C`, and `3^{2g}` vanish modulo `3^{g+1}`. Opposite signs give residue `3^g`; equal signs give `2 · 3^g`. For an irrational, `|τ| < 1/2`, so the sign and gap bounds on `τ_i` are strict. The ordinary digit is 1 exactly when a nonzero balanced digit has the same sign as the next nonzero balanced digit. A balanced zero forces an ordinary digit in `{0, 2}`.

Under a hypothetical outer-only tail, a leading 0 means `0 < v < 1/3` and `s = 2 − w` with `w = μ v − κ v^2/h` strictly increasing and strictly inside `(0, 2)`. The closed bands sit inside the resulting strict margins for every `h ≥ 3^{20}`:

- `s > 2 − μ/3` cuts off `G`;
- the window `(2 − 2μ/9 + κ/(9h), 2 − μ/9)` forces the second trit to be 1 and contains `J`;
- a leading 00 forces `c_x = 0` and `s_y = 2 s_x mod 2 > L_y`, with `L` equal to `1006/1000` on the golden pair and `742/1000` on the Pell pair;
- a leading 000 forces `v_y < 2/27 < 1/9`, so the companion starts with 00 and inherits `G_y ∪ J_y`.

The integer brackets `4472135954999/10^{12} < √20 < 4472135955000/10^{12}` and `5656854249492/10^{12} < √32 < 5656854249493/10^{12}` were rechecked by squaring. Each displayed endpoint satisfies the verifier’s strict linear inequality. The same check gives the companion floors. The φ−1 and √2 bands are slightly inside the margin proved for their partners; they remain valid exclusions.

For a block of 13 outer trits after any genuine depth `n ≥ 20`, split the block into a 7-trit phase dictionary and a 6-trit tested tail. The exact increment of the circle state equals `κ` times the suffix value times the sum of the two floor endpoints plus `B`. Both endpoints lie in the anchor cylinder of width `3^{-n}`, and the rational bracket for `μ` is within `10^{-12}`. With suffix value at most `3^{12} − 1`,

```text
|true state − nominal state| ≤ (2 κ / 3^n + 10^{-12}) (3^{12} − 1) < 1/1000.
```

The inequality is strict at `n = 20` and only smaller for larger `n`. Trimming each own band by `1/1000`, and trimming each doubled companion preimage by the same amount on the original circle, which is `2/1000` after doubling, marks only words whose true state hits a forbidden band. Half-open endpoint ties are tallied together, so the sweep reads the coverage of each half-open atom. The minimum over the circle is therefore a uniform upper bound on the number of surviving 13-trit words, for every anchor and every starting state. The dictionary trits are not themselves band-tested; they only move the phase. That is the sieve the note defines, and it is what the caps bound.

The four caps are `2106`, `1893`, `2130`, and `2658`, each strictly below `2^{13} = 8192`. Iterating nonoverlapping blocks gives at most `C^k` words of length `13k`. No step of this count depends on a special prefix. The finite witness check at one minimum-coverage phase agrees with the sweep on each row, which is the printed count of four suffix checks.

## 2. Controls after every deep prefix

The digit-2 step adds a shift in `α ± 50/10^6` modulo 2, where `α` is `944270/10^6` on the golden pair and `1313700/10^6` on the Pell pair. The anchor and square terms contribute at most `4 κ 3^{-n}`. At depth 20 the four strict slacks, in units of `10^{-12}`, are `48088852`, `48087704`, `41498718`, and `41499866`. Deeper anchors are tighter. Digit 0 is exact tripling. The 4000-cell graph encloses every successor, omits a zero whose cell meets a closed own band, and, on a small row, refuses a second zero after an unsafe first zero or after two zeros. A large row is grafted so that `M_y − K_0 h ≡ 1 (mod 2)`. Since `h` is odd this is `c_x = 1`. Every later outer trit is even, so the same congruence keeps `c_x = 1`. Section 4 then gives the paired small root only the digits `{1, 2}`, and a companion 0-start test has no eligible cut.

The predecessor rule keeps a state only when some legal move lands entirely inside the target set. The eight-step mask table and the rank function, capped at 32, are descending and finite. At stability every retained state has an eight-step return that uses both outer letters and a path to a cell at which both moves stay inside the set. The certified maximum ranks are 10, 10, 10, and 8, all below the cap, so the rank cutoff removes nothing further. The longest tag-zero runs are exactly the four graft intervals in the table.

Every 4-trit value `Z ∈ {0, …, 80}` is allowed, so the bridge may contain a 1. One parity is required on a large row. The cyclic gaps of `λ Z (mod 2)`, including the wrap, are strictly smaller than the graft interval after removing `1/10000` from each end, and the 4-trit error is strictly smaller than `1/10000` for every `n ≥ 20`. Every genuine anchor therefore lands in the stable set at tag zero. The least accepted bridges on the replayed anchors include `0001` for √5 at depths 20, 28, and 56, for φ−1 at depth 20, and for √8 at depth 28. The other replayed bridges are `0000`. Tests begin at cut `n + 4`. The note’s refusal of an immediate-onset statement, and of the opposite large-row parity, matches the argument.

Each later round is an eight-step mixed block, a strict rank descent, and one branch. Certified rank at most 10 makes the round length at most 19, which lies inside the stated range from 9 to 41. The enforced mixed block contains both outer letters. Over 97 rounds the emitted tails have lengths 925 through 988 and contain no 1. Thus both ordinary counts grow linearly, and gaps between occurrences of each ordinary letter are bounded. Every round contains a transition, so the avoiding row has bounded balanced gaps and alternating balanced signs. Bounded gaps are `o(i)`. The same bound passes to the companion: a small avoider puts a companion 1 on every transition, and a large avoider identifies the small balanced support with the ordinary 0-support of the large row.

On the replayed prefixes every checked large-row companion carry equals 1 (947, 952, 921, and 949 positions on √5; 905, 921, 909, and 911 on √8). Small-row carries take both values 0 and 1, as required when the carry is the indicator of a following 2. The centered congruence, residue test, and 000/00 tests in the checker agree with (2) and with §2 on those prefixes. The infinite tail stays on the certified graph, so the same tests persist. Bounded ordinary gaps also give the pair lower bound (3): an interval of length `L ≥ ε N` contains `≫ L` copies of either outer letter in a middle quarter, and those pairs alone contribute `≫ L^2`.

The first branch differs from the genuine trit at that position. Later branches diagonalize against every eventually periodic word on `{0, 2}` by preperiod, period, and lexicographic order. One disagreement makes the tail not eventually periodic. A rational ternary expansion is eventually periodic, including each of the two expansions of a triadic rational, so the control is irrational and is not the quadratic. The row polynomial enters the tail only through the norm and residue tests already checked.

Ordinary and balanced positions are not collapsed. For an avoiding small root, §4 identifies nonzero balanced digits with the transitions `02` and `20` only, and it states that (3) does not give those transitions a square-root count. For an avoiding large root the carry is constant, the small balanced support equals one ordinary support of the large root, and that identification is stated separately. The exchange tuple `(h, M_x, M_y, A_x, A_y, c, δ, s_x, s_y)`, the three-trit band interface, the ordinary sums `V_ee` and `V_ef`, the transition counts `T_02` and `T_20`, and the balanced sums `W_{σσ'}` keep those observables separate. The six legal carry rows and the identity `e_i = 2 a_i + c_i − 3 c_{i−1}` re-derive by subtracting the floor recurrences. Joint omission of the digit 1 freezes the carry and then freezes the small digit, which is rational.

## 3. Counts, labels, and the open step

Under eventual omission, Ridout supplies `j − i = o(i)` for the ordinary support of either outer letter. The interval argument in §3 then gives `V_ee(I) ≥ |I| − o(N)` uniformly for subintervals of `[0, N]`. The mod-8 tripling cycles are `(0)`, `(4)`, `(1, 3)`, `(2, 6)`, and `(5, 7)`. With the representative 8 for a positive multiple of 8, every cycle has mean at least 2, and the geometric column weight is at most `1/2`. A linear deficit is impossible. The Fourier step is the Phase 50/51 specialization at `κ = 1`. Centering the uniform measure on `[0, 1]` at 1 gives `U(2π) = 0` and `|U'(2π)| = 1/(2π)`. The excess of the full convolution over that uniform measure has mass `d = K^2 − 1` and support in an interval of length 2, hence in `[-1, 1]` after centering. Differentiating `T^2 = U + R` produces `1/(2π) ≤ K √d + d`, so `d ≥ 1/(4π(π + 1))` and

```text
liminf C_e(N) / √N ≥ √(1 + 1/(4π(π + 1))).
```

The quarter-disk comparison gives the matching upper-limit constant `2/√π`. Phase 51 Wave II’s stronger constant `√β_2 > √(110369/100000)`, under `C_1(N) = o(√N)`, is correctly cited and is not reproved here. Eventual omission implies that hypothesis. The controls meet (3) by bounded gaps, without Ridout.

The Phase 56 sparse control at `m_k = 28 · 2^k` has `O(log N)` ordinary twos and balanced gap `m_k − 1`, so it misses both the square-root scale and the `o(i)` balanced-gap requirement. Rebuilding the bounded-gap Thue–Morse control from nearest integer 1, first sign `+1`, and gaps `1 + (popcount(k) mod 2)` gives ordinary digits `2, 0, 2` at positions 36, 37, and 38. Its square residue is exactly

```text
24484479667245778 / 150094635296999121 = 24484479667245778 / 3^{36},
```

and `5/100 ≤` this value `≤ 45/100`. The same word satisfies (2) for all four row polynomials on the tested alternating pairs. These are finite residue rejections. They are not a property of the new controls.

Evidence labels match the arguments. Section 1’s algebraic identities are **Paper proof**. Ridout’s gap input is **External input**. The band calculus is **Paper proof** under the avoidance hypothesis, and the sweep is a **Finite certificate**, so the cap is conditional. Section 3 is a **Paper proof given Ridout**. The carry table is **Paper proof**. The recurrence equivalence is the kernel theorem `ternary_outer_recurrence_iff` at `Phase56ClassicalRecurrence.lean:213`: both outer digits recur in `x` if and only if 1 recurs in `2x`. Forcing a recurrent 1 in √5 therefore forces recurrent 0 and 2 in `φ`, and likewise for √2 and √8. It does not by itself force a recurrent 1 in the small root. The graph, graft gaps, and replayed paths are **Finite certificate** inside a **Paper proof** that the infinite words exist for every `n ≥ 20`. Section 6 correctly marks the target **Open**.

The benchmark file still records `OB-02` with evidence `Open`. This note does not change that status, nor any other benchmark status. The constructions show that the listed necessary tests survive after arbitrarily deep genuine prefixes, so those tests do not force a late ternary 1.

Cross-provider AI review is not independent human peer review.
