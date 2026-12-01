# Phase 36 Wave II Lean kernel results

The results below are **Kernel-verified**. Their scope is local carry arithmetic, integer Lambert coefficients, one polynomial integral, a finite cutoff spectrum, and one affine word transfer. The carry estimates retain their finite-window boundary term. The signed-packet integral is the exact cubic certificate used in the constraint-closure note. [Track A and the cubic certificate](constraint-closure.md) · [Tracks H and I](w1-spectra-transfer-sonnet.md)

## Carry closure

The notation is `bar x = min x M` and `overflow x = (x − M)₊`, with the raw cap `MR` and the carry cap `Mc`. For a transition `R + cIn = d + b*cOut`, the capped slack is `e = d + b*bar cOut − bar R − bar cIn`.

- `split_cap` gives `overflow R + overflow cIn − b*overflow cOut = e` over the integers, for arbitrary natural caps and radix.
- `split_cap_S1` gives `overflow R = e` when the raw cap is attained and both capped carries are strictly below their cap.
- `split_cap_S2` gives `overflow cIn = e` when the incoming carry cap is attained and the capped raw count and outgoing carry are strictly below their caps.
- `split_cap_weighted` gives both exact finite-window identities. For rational weights on a finite set of transitions, the weighted raw overflow is the weighted slack on S₁ plus raw overflow on its complement. The weighted incoming carry overflow is the weighted slack on S₂ plus incoming carry overflow on its complement.
- `immediate_carry_even_cap` gives `R / 2 = min R (2*m) / 2 + (R − 2*m) / 2` with natural division and subtraction.
- `immediate_carry_even_cap_le` keeps the first two divisions floored and replaces the overflow quotient by rational division to obtain a linear upper bound.
- `carry_window_mono` compares two carry recurrences `c i = (R (i+1) + c (i+1)) / b`. Input order on the `w` columns after `j` and carry order at `j+w` imply carry order at `j`.
- `carry_window_overflow` gives, for `b ≥ 2` and `R (i+1) + c (i+1) = d (i+1) + b*c i`,

  ```math
  (c_j-M)_+ \le
  \sum_{i=1}^{w} \frac{(R_{j+i}-(b-1)M)_+}{b^i}
  + \frac{(c_{j+w}-M)_+}{b^w}.
  ```

[Lean declarations](../../NormalityChecker/CarryClosure.lean)

## Signed Lambert coefficients and cubic certificate

- `coefficient m` is the sum of `(-1)^(t−1)` over the positive divisors `t` of `m`.
- `coefficient_valuation` gives `coefficient m = (1−k)*τ(u)` for `m > 0`, with `k = m.factorization 2`, `u = m / 2^k`, and `τ(u) = u.divisors.card`.
- `coefficient_decomposition` gives `coefficient m = 1_{2∤m} τ(m) − 1_{4∣m} τ(m/4)` for `m > 0`. This is the coefficientwise identity for the odd-index contribution minus the ordinary Lambert series evaluated at the fourth power of its argument.
- `coefficient_pos_of_odd`, `coefficient_zero_of_mod_four`, and `coefficient_neg_of_four_dvd` give strict positivity for odd `m`, zero for `m % 4 = 2`, and strict negativity for positive multiples of four.
- `p3 n` is the rational number `(1−n)*(5*n−17)^2/289`. `p3_minorant` gives `p3 0 = 1` and `p3 n ≤ 0` for every natural `n ≥ 1`.
- `p3_falling_factorial` gives `p3 n = 1−n + (120/289)*n*(n−1) − (25/289)*n*(n−1)*(n−2)`, with the subtractions in the rationals.
- `Q3 t` is `1−t + (120/289)*t² − (25/289)*t³`. `Q3_integral` evaluates the integral from `0` to `191/100`, multiplied by `2/3`, as exactly `3526006879/6936000000` and proves it is strictly greater than `1/2`.

The private lemma `coefficient_two_pow_mul` proves the divisor-sum identity at `2^k*u` under `2 ∤ u`.

[Lean declarations](../../NormalityChecker/SignedLambertAsymmetry.lean)

## Cyclotomic odds and affine transfer

- `cutoffResonance p S R t` is `(|R|/(p−1) + |R ∩ [S,t)|)/t` in the rationals.
- `SingleCyclicRun p S R` means that `R` or its complement within `[S,pS)` is a nonempty interval `[a,z)` with `S ≤ a < z ≤ pS`.
- `cutoff_odds` takes natural `p ≥ 2` and `S ≥ 1` and a nonempty proper subset `R` of `[S,pS)`. It gives the least and greatest values `α, β` of `1 − cutoffResonance p S R t` for integer `S ≤ t ≤ pS`, proves `0 < α < β < 1` and `β/(1−β) ≤ p*α/(1−α)`, and proves equality for a single cyclic run.
- `completeWordCount_div_three_001_length13` gives `completeWordCount 2 13 x 1092 N H ≤ 3 * completeWordCount 2 3 (x/3) 1 N H` for every real `x` and all natural window parameters. The checked rows for branches 0, 1, and 2 have (delay, turn) equal to (2, 0), (6, 24), and (10, 728), respectively. Both endpoints of the source cell land strictly inside the target cell in each row.

The private definition `mass p S C t` gives `|C|/(p−1) + |C ∩ [S,t)|`. The helper `mass_mono` gives monotonicity in the cutoff, `mass_pos` gives positivity for a nonempty set and `p > 1`, and `mass_scale` gives the exact factor `p` between the two scale endpoints. When `C = [a,z)` and `D` is disjoint from it, `mass_run` gives `mass C z = p*mass C a` and `mass D z = mass D a`. The lemma `odds_mono` gives monotonicity of `x/(1−x)` for `x < 1`.

[Lean declarations](../../NormalityChecker/CyclotomicSpectra.lean) · [Phase 35 endpoint checker](../../NormalityChecker/Phase35AffineCertificate.lean)

## Hail verification

The Linux rebuild and checks ran in a temporary Hail checkout of `9b5617d` with the Wave II changes overlaid, on Lean 4.36.0.

- `lake build` exited 0 and printed `Build completed successfully (8858 jobs).`
- `lake env lean Audit.lean` exited 0 and printed `Auditing 3270 public theorem declarations.` For the new declarations, `immediate_carry_even_cap` and `carry_window_mono` reported `[propext, Quot.sound]`. Each other newly listed declaration and the generated `p3.eq_1` reported `[propext, Classical.choice, Quot.sound]`. [Axiom audit](../../Audit.lean)
- The three isolated `lake env leanchecker` invocations for `NormalityChecker.CarryClosure`, `NormalityChecker.SignedLambertAsymmetry`, and `NormalityChecker.CyclotomicSpectra` each exited 0 with empty output.
- The source scan for `sorry` and `admit` in the three new Lean files found zero matches.
- After regenerating the dependency map to count 295 Lean modules, `python3 -B scripts/portal.py check` exited 0 and printed `Portal verified: 355 registered results, 300 Markdown files, links, anchors, identifiers, topics and figures.`
