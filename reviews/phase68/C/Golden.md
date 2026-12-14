# A kernel-verified sixth-power bound for the balanced ternary corrections of φ

> The coordinator replayed this source and the aggregate declaration audit on Hail. The [final log](../Verification/lean-final.log) supersedes worker status text. See [the decision ledger](../Claims.md).

> Final status: compiled and independently replayed by leanchecker on Hail. The [final log](../Verification/lean-final.log) controls over all earlier checkpoint wording. See [the decision ledger](../Claims.md).

**Kernel-verified.** Let φ = (1 + √5)/2. Write *M*<sub>*j*</sub> = ⌊3<sup>*j*</sup>φ + 1/2⌋ for the nearest integer to 3<sup>*j*</sup>φ. For *j* ≥ 1, put *w*<sub>*j*</sub> = *M*<sub>*j*</sub> − 3*M*<sub>*j*−1</sub>, the balanced ternary corrections. Let *W* = #{1 ≤ *j* ≤ *N* : *w*<sub>*j*</sub> ≠ 0}. Then every *N* ≥ 0 satisfies

```math
N \le 78\,(W+1)^6 ,
```

and every correction satisfies |*w*<sub>*j*</sub>| ≤ 1. In particular

```math
\liminf_{N\to\infty} \frac{\#\{1\le j\le N : w_j\ne 0\}}{N^{1/6}} \;\ge\; 78^{-1/6}.
```

The Lean statements are `Golden.golden_ratio_corrections` and `Golden.nearest_balanced` in [Golden.lean](Golden.lean). Both import the finite inequality `Ramification.finite_support_bound_int` from [Ramification.lean](Ramification.lean). The exponent 6 is the one in [Inert.md](Inert.md). The constant is weaker than the paper constant 24<sup>1/6</sup>, since the formal route counts ordered tuples rather than multisets and omits the unit halving.

## The integer core

`Golden.golden_finite` uses only integer data. Let *M* : ℕ → ℤ and *N* ∈ ℕ satisfy

1. |2*M*<sub>0</sub> − 1| ≤ 4;
2. |*M*<sub>*j*</sub> − 3*M*<sub>*j*−1</sub>| ≤ 2 for 1 ≤ *j* ≤ *N*;
3. the nearest-prefix bound |(2*M*<sub>*N*</sub> − 3<sup>*N*</sup>)² − 5·9<sup>*N*</sup>| ≤ 7·3<sup>*N*</sup>.

Then *N* ≤ 78(*W* + 1)<sup>6</sup>, where *W* counts the indices 1 ≤ *j* ≤ *N* with *M*<sub>*j*</sub> ≠ 3*M*<sub>*j*−1</sub>.

The bridge to φ is short. Put δ = *M*<sub>*N*</sub> − 3<sup>*N*</sup>φ, so |δ| ≤ 1/2. The relation φ² = φ + 1 gives (2φ − 1)² = 5, hence

```math
(2M_N - 3^N)^2 - 5\cdot 9^N = 4\delta\cdot 3^N(2\varphi-1) + 4\delta^2 .
```

Since 1 < φ < 2, the absolute value is at most 6·3<sup>*N*</sup> + 1 ≤ 7·3<sup>*N*</sup>. The floor inequalities place *M*<sub>*j*</sub> − 3<sup>*j*</sup>φ in the half-open interval (−1/2, 1/2]. Hence *w*<sub>*j*</sub> lies strictly between −2 and 2, so |*w*<sub>*j*</sub>| ≤ 1 without any irrationality input. The other hypotheses follow in the same way (`nearest_zero`, `nearest_step`, `nearest_near`).

## Proof of the integer core

**The truncated series.** Let *Y* be the polynomial with *Y*<sub>0</sub> = 2*M*<sub>0</sub> − 1, *Y*<sub>*j*</sub> = 2*w*<sub>*j*</sub> for 1 ≤ *j* ≤ *N*, and *Y*<sub>*j*</sub> = 0 for *j* > *N*. This is *Y* = 2*X* − 1, where *X* is the truncated correction series. Every coefficient satisfies |*Y*<sub>*j*</sub>| ≤ 4. The support of *Y* lies in {0} together with the support of *w*. Thus, with *t* = *W* + 1, we have *s*<sub>*n*</sub> = #{*j* ≤ *n* : *Y*<sub>*j*</sub> ≠ 0} ≤ *t* for every *n*, and the sum *L* of all |*Y*<sub>*j*</sub>| is at most 4*t*.

**The prefix series.** In ℤ⟦*z*⟧ the series *G* = Σ 3<sup>*k*</sup>*z*<sup>*k*</sup> satisfies (1 − 3*z*)*G* = 1. Put *T* = *YG*. Then *T*<sub>0</sub> = *Y*<sub>0</sub> and *T*<sub>*n*+1</sub> = 3*T*<sub>*n*</sub> + *Y*<sub>*n*+1</sub>. Induction gives *T*<sub>*n*</sub> = 2*M*<sub>*n*</sub> − 3<sup>*n*</sup> for *n* ≤ *N*, and *T*<sub>*N*+*k*</sub> = 3<sup>*k*</sup>*T*<sub>*N*</sub> for all *k*.

**The carry.** Put *U* = *YT* − 5*G*. Then

```math
Y^2 - 5 = (1-3z)\,U
```

holds exactly in ℤ⟦*z*⟧. No real number enters here, because division by 1 − 3*z* is exact over the integers in formal power series. Since *Y*<sub>*i*</sub> = 0 for *i* > *N* and 2*N* − *i* ≥ *N* for *i* ≤ *N*,

```math
[z^{2N}]\,YT = \sum_{i\le N} Y_i\, 3^{N-i}\, T_N = T_N^2 ,
\qquad
U_{2N} = (2M_N - 3^N)^2 - 5\cdot 9^N .
```

The nearest-prefix bound therefore gives |*U*<sub>2*N*</sub>| ≤ 7·3<sup>*N*</sup>.

**Telescoping both ways.** Write *q*<sub>*j*</sub> = [*z*<sup>*j*</sup>]*Y*². The identity above gives *U*<sub>*n*+1</sub> = 3*U*<sub>*n*</sub> + *q*<sub>*n*+1</sub>, hence 3|*U*<sub>*n*</sub>| ≤ |*U*<sub>*n*+1</sub>| + |*q*<sub>*n*+1</sub>|. Iterating this backward from 2*N* gives

```math
|U_N| \le 7 + \sum_{N<j\le 2N} |q_j| .
```

Summing it forward over 0 ≤ *n* < *N* gives

```math
2\sum_{j<N} |U_j| \le |U_N| + \sum_{1\le j\le N} |q_j| .
```

Together, using the coefficientwise bound for a product,

```math
2\sum_{j<N}|U_j| \;\le\; 7 + \sum_{j\le 2N}|q_j| \;\le\; 7 + L^2 \;\le\; 7 + 16t^2 .
```

**Counting.** Each nonzero integer has absolute value at least 1. Let *u*<sub>*n*</sub> count the indices *j* ≤ *n* with *U*<sub>*j*</sub> ≢ 0 (mod 25). Then *u*<sub>*N*</sub> ≤ 1 + Σ<sub>*j*<*N*</sub> |*U*<sub>*j*</sub>|, so 2*u*<sub>*N*</sub> ≤ 9 + 16*t*² ≤ 25*t*².

**Reduction at 5.** Assume *N* ≥ 4 and put *m* = ⌊(*N* + 1)/5⌋ − 1, so that 5(*m* + 1) ≤ *N* + 1 ≤ 5(*m* + 1) + 4. The hypotheses of `finite_support_bound_int` hold with *p* = 5, *b* = 3 and *D* = 5. Since *s*<sub>*m*</sub> ≤ *s*<sub>*N*</sub> ≤ *t* and *u*<sub>*m*</sub> ≤ *u*<sub>*N*</sub>, that theorem gives

```math
5(m+1) \le 5u_m + s_m\, s_N^{3}\, u_N \le (5 + t^4)\,u_N .
```

Doubling it and inserting 2*u*<sub>*N*</sub> ≤ 25*t*² gives 2*N* ≤ 125*t*² + 25*t*<sup>6</sup> + 6 ≤ 156*t*<sup>6</sup>. For *N* ≤ 3 the bound is trivial. ∎

The backward telescope replaces the column estimate suggested for *U*<sub>*N*</sub> in the brief. It uses the exact value *U*<sub>2*N*</sub> of the finite carry, so no tail series appears.

## Lean declarations

| Declaration | Content |
|---|---|
| `Golden.golden_ratio_corrections` | *N* ≤ 78(*W* + 1)<sup>6</sup> for *M*<sub>*j*</sub> = ⌊3<sup>*j*</sup>φ + 1/2⌋ |
| `Golden.nearest_balanced` | \|*M*<sub>*i*+1</sub> − 3*M*<sub>*i*</sub>\| ≤ 1 |
| `Golden.golden_finite` | integer core under hypotheses 1–3 |
| `Golden.two_cnt_User_le` | 2·#{*j* ≤ *N* : *U*<sub>*j*</sub> ≠ 0} ≤ 25(*W* + 1)² |
| `Golden.coeff_User_two_N` | *U*<sub>2*N*</sub> = (2*M*<sub>*N*</sub> − 3<sup>*N*</sup>)² − 5·9<sup>*N*</sup> |
| `Golden.fwd_sum`, `Golden.bwd_bound` | forward and backward telescoping |
| `Golden.sum_abs_coeff_mul_le` | Σ<sub>*j*≤*K*</sub> \|[*z*<sup>*j*</sup>]*FH*\| ≤ (Σ<sub>*i*≤*K*</sub> \|*F*<sub>*i*</sub>\|)(Σ<sub>*i*≤*K*</sub> \|*H*<sub>*i*</sub>\|) |
| `Golden.nearest_near` | the nearest-prefix bound for φ |

`#print axioms` output from the Hail compile:

```
'Golden.nearest_balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Golden.golden_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Golden.golden_ratio_corrections' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The imported results `Ramification.finite_support_bound_int`, `step2`, `step3` and `finite_support_bound` report the same three axioms. Neither file contains `sorry`.

## Replay

See [the final kernel log](../Verification/lean-final.log) and [instructions](../Verification.md).

## Scope

- **Formalized:** the bound *N* ≤ 78(*W* + 1)<sup>6</sup> for the genuine nearest-integer corrections of φ in base 3. This covers the real-analytic input, the finite carry bound *u*<sub>*N*</sub> = *O*((*W* + 1)²) and the reduction at 5.
- **Not formalized:** the sharp constant 24<sup>1/6</sup>, the multiset count and the unit halving of Inert.md; the cases 2φ, ordinary-digit changes, other bases coprime to 5 and fixed multipliers; and the 2-adic construction of the section "What the inert prime misses".
- **Status:** no recurrence of a specified digit follows. This is a lower bound on the number of nonzero balanced corrections, not a normality statement.
- **Review:** cross-model review is not independent human peer review.
