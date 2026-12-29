# A Lean proof of the quadratic trace theorem

**Phase 98 track C · Kernel-verified.** Let $x$ be an irrational root of $Ax^2+Bx+C$ with integers $A\ge1$, $B$, $C$. There is an integer $t_1\ge3$, with traces $T_0=2$, $T_1=t_1$, $T_{k+2}=t_1T_{k+1}-T_k$, such that for every fixed $0<\varepsilon<1/2$ and every sufficiently large $N$ some base $b=AT_k$ with $k\ge1$ satisfies

~~~math
D_N^\star(x;b)>\varepsilon,\qquad D_N(x;b)>\varepsilon .
~~~

The Lean statement is `quadratic_irrational_discrepancy` in [`Phase98QuadraticTrace.lean`](../../../NormalityChecker/Phase98QuadraticTrace.lean). It assumes only that $x$ is irrational and satisfies the quadratic equation. The discrepancies are the repository's `starDiscrepancy` ([`Phase93RangeCore`](../../../NormalityChecker/Phase93RangeCore.lean)) and `radixDiscrepancy` ([`BinaryDiscrepancy`](../../../NormalityChecker/BinaryDiscrepancy.lean)). The paper source is [GF-708 §§1–2](../../phase97/NativeSearch/README.md).

The base changes with $N$. The theorem says nothing about the digits of $x$ in a fixed base, gives no normality or nonnormality verdict, and changes no benchmark status. It also stops short of tolerance $1/2$.

## 1. What is assumed and what is proved

The proof separates arithmetic input from the discrepancy argument.

| Layer | Lean declarations | Hypotheses |
|---|---|---|
| Unit data | `QuadraticUnitData x` | A natural number $A\ge1$, a real $\bar x$, a unit $u>1$ with $u+u^{-1}=t_1\in\mathbb Z$ and $t_1\ge3$, and integers equal to $A(xu^n+\bar xu^{-n})$ for every $n$ |
| (a) Theorem from unit data | `QuadraticUnitData.horizon_discrepancy`, `eventually_discrepancy_gt` | A value of `QuadraticUnitData x` |
| (b) Concrete numbers | `sqrt_two_horizon`, `sqrt_two_eventually`, `phi_horizon`, `phi_eventually` | None |
| (c) Every real quadratic irrational | `exists_unitData_of_quadratic`, `quadratic_irrational_discrepancy` | The quadratic equation and irrationality |

The structure mentions no fractional part, orbit or discrepancy, so it cannot contain the conclusion. Its trace sequence need not be supplied by hand. `QuadraticUnitData.ofInitial` builds it from the two integers $S_0=A(x+\bar x)$ and $S_1=A(xu+\bar xu^{-1})$ by $S_{n+2}=t_1S_{n+1}-S_n$. The structure does not require $x\ne\bar x$, so degenerate rational data are allowed. In that case the odd errors vanish and the bounds remain true.

**Existence of the unit.** Layer (a) does not use it. Layer (c) proves it separately. For the nonsquare discriminant $\Delta=B^2-4AC$, Mathlib's `Pell.exists_of_not_isSquare` gives integers with $a^2-\Delta c^2=1$ and $c\ne0$. The proof takes $u=|a|+|c|\sqrt\Delta$ and $t_1=2|a|$. No unit-existence assumption remains.

### Initial data

| $x$ | $A$ | $\bar x$ | $u$ | $t_1$ | $S_0$ | $S_1$ | Lean |
|---|---:|---|---|---:|---:|---:|---|
| $\sqrt2$ | 1 | $-\sqrt2$ | $3+2\sqrt2$ | 6 | 0 | 8 | `sqrtTwoData` |
| $\varphi=(1+\sqrt5)/2$ | 1 | $(1-\sqrt5)/2$ | $\varphi^2=(3+\sqrt5)/2$ | 3 | 1 | 4 | `phiData` |
| $-\sqrt2$ | 1 | $\sqrt2$ | $3+2\sqrt2$ | 6 | 0 | −8 | `negSqrtTwoData` |
| $\sqrt2/2$ | 2 | $-\sqrt2/2$ | $3+2\sqrt2$ | 6 | 0 | 8 | `halfSqrtTwoData` |
| $\varphi/2$ | 2 | $(1-\sqrt5)/4$ | $\varphi^2$ | 3 | 1 | 4 | `halfPhiData` |

The track's work order listed $S_1=4$ for $\sqrt2$ and $S_1=2$ for $\varphi$. Those values are wrong for the stated units. Direct expansion gives $\sqrt2(3+2\sqrt2)-\sqrt2(3-2\sqrt2)=8$, and $\varphi^3+\bar\varphi^3=4$. Lean accepts the corrected values.

## 2. The odd samples

Write $b=AT_k$ and $i=2m+1$. Pairing the binomial terms $j$ and $i-j$ gives (`odd_pairing`)

~~~math
b^ix=M+\delta_i,\qquad M\in\mathbb Z,
~~~

~~~math
\delta_i=A^i(x-\bar x)\sum_{j=0}^{m}\binom{i}{j}u^{-k(i-2j)} .
~~~

- `sign_oddError`: every $\delta_i$ has the sign of $x-\bar x$.
- `abs_oddError_le_half`: $|\delta_i|\le\frac12(2A)^i|x-\bar x|u^{-k}$. Equality holds at $i=1$ (`abs_oddError_zero`). The weaker bound without $\frac12$ is `abs_oddError_le`.
- `abs_oddError_le_last`: one bound covers all odd exponents through the last one below $N$.
- `odd_samples_one_sided`: for any $0<\delta\le1$ an explicit $k$ puts all $\lfloor N/2\rfloor$ odd samples in $[0,\delta)$ if $x\ge\bar x$, and in $(1-\delta,1)$ if $x<\bar x$.

The index comes from `traceIndex`, the first $k\ge1$ with $T_k\ge R$ for an integer threshold $R$. The search ends by step $\max(1,\lceil\log_2R\rceil)$ (`traceIndex_le`), and the selected trace is at most $t_1R$ (`traceSeq_traceIndex_le`). One pair step uses one multiplication and one subtraction (`traceStep_iterate`).

Samples in $[0,\delta)$ give an excess on that interval. Samples in $[1-\delta,1)$ give a deficit on $[0,1-\delta)$. In both cases the star discrepancy is at least $\lfloor N/2\rfloor/N-\delta$, whatever the even samples and the sample at exponent zero do (`discrepancy_ge_of_errors`).

With guard $\delta=1/(4N)$, an integer $g\ge|x-\bar x|$ and threshold $R=2N(2A)^{N-1}g+1$, `horizon_discrepancy` proves for every $N\ge1$

~~~math
D_N(x;b)\ge D_N^\star(x;b)\ge\frac{\lfloor N/2\rfloor}{N}-\frac1{4N}\ge\frac12-\frac3{4N},
\qquad b\le At_1R .
~~~

For $\sqrt2$ and $\varphi$ take $g=3$. The threshold is then the integer $6N\,2^{N-1}+1$, and no digit of $x$ is read.

## 3. The separate theorem below height $2^N$

This part concerns monic data, $A=1$. Let $b$ be the largest trace at most $2^N$ (`cappedIndex`, `cappedIndex_spec`). `capped_surrogate_eventually` proves for all large $N$ that both true discrepancies exceed $7/16$, and that the [Phase 97](../../../NormalityChecker/Phase97Complexity.lean) test `AcceptsTwoGap` accepts $b$ for **every** $\hat x$ with $|x-\hat x|\le2^{-(N(N-1)+5)}$.

Explicit ranges are $N\ge145$ for $\sqrt2$ (`sqrt_two_capped`) and $N\ge113$ for $\varphi$ (`phi_capped`). The paper's better starting points 137 and 90, and its finite checks at smaller horizons, are not formalized except at $N=100$.

Three inequalities must be kept apart.

| Statement | Status here |
|---|---|
| Surrogate value at $\hat x$ is $>3/8$ | Proved for the capped base |
| True value at $x$ is $>7/16$ | Proved for the capped base |
| True value at $x$ is $>1/2$ | **Not proved** and not implied by acceptance |

`surrogate_accepts_below_half` proves the last remark. At $x=\hat x=1/5$, $b=2$, $N=4$ the test accepts while the true extreme discrepancy is below $1/2$. For an arbitrary accepted input, Phase 97 gives only a true value above $5/16$.

### The horizon $N=100$

| | $k$ | $T_k\le2^{100}$ | $T_{k+1}>2^{100}$ | Lean |
|---|---:|---:|---:|---|
| $\sqrt2$ | 39 | 718626877583933638536009393798 | 4188464385881858665384054620674 | `sqrt_two_hundred` |
| $\varphi$ | 72 | 1242282009792667284144565908482 | 3252336525249732662226888342243 | `phi_hundred` |

Both theorems prove the index, the two comparisons with $2^{100}$, true star and extreme values above $7/16$, and acceptance for every sufficiently accurate input. They use the first 47 odd samples with guard $1/40$.

**Finite computation, not kernel-verified.** A separate Python calculation reproduced the four integers. With 4,000-digit decimal square roots it gave true extreme discrepancies of about 0.4993 for $\sqrt2$ and 0.4968 for $\varphi$. Both are below $1/2$, so acceptance at $N=100$ is not a witness above $1/2$.

### What the finite schedule adds

[GF-697](../../phase96/BinarySearch/README.md) turns a sparse list of requested bases into one permutation of the integers at least two. Its combinatorics are already in Lean. `sqrt_two_schedule` and `phi_schedule` apply them. If request $u$ of a sparse stream carries the capped base for horizon $N$, the permutation reaches a true extreme discrepancy above $1/4$ no later than that request's slot.

The following remain paper arguments:

- the generator and the permutation run in polynomial time on a Turing machine, including bit costs and simulation overhead;
- the resulting description-length and search-complexity conclusions of GF-708;
- the existence of a single stream containing every horizon with the paper's slot formula. The Lean statements take the stream as input.

Lean proves the number of trace steps and the size of the selected trace. It does not define or bound bit time.

## 4. Controls

| Test | Result |
|---|---|
| Negative root | `neg_sqrt_two_control`: for $-\sqrt2$ the errors are negative and the odd samples lie in $(1-\delta,1)$. `neg_sqrt_two_eventually` gives the same discrepancy conclusion. |
| Multiplier two | `half_sqrt_two_eventually` treats $\sqrt2/2$ with $A=2$. |
| Is the multiplier needed? | At $\varphi/2$, yes: with $A=1$ the initial trace is $1/2$ (`half_phi_needs_multiplier`). At $\sqrt2/2$ with this particular unit, no: the traces with $A=1$ are $0,4,\ldots$, already integers. The choice $A=2$ there is sufficient, not necessary. |
| Missing central term | `square_central_term`: at exponent two, $2A^2x$ remains after pairing. The argument does not control even samples. |
| Norm $-1$ | `norm_neg_one_sign_split`: the conjugate weights at exponents one and three have opposite signs, so the one-sided conclusion fails for that sign pattern. |

**Shrinking intervals and fixed bases.** The odd samples enter an interval whose length tends to zero, but at a base chosen anew for each $N$. No single orbit is followed as $N$ grows. The result therefore gives neither a limiting digit frequency nor a limit measure for any fixed base.

## 5. Verification

Checked on Hail, Linux x86-64, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), in a separate source tree at base commit `41e913791ff21c9ea9ff67cb8a41439a82d9032d`.

~~~sh
lake build --wfail NormalityChecker.Phase98QuadraticTrace
lake env lean -DwarningAsError=true NormalityChecker/Phase98QuadraticTrace.lean
lake env leanchecker -v NormalityChecker.Phase98QuadraticTrace
~~~

All three exited zero without warnings. `Lean.collectAxioms`, run over all 241 constants of the module, found only `propext`, `Classical.choice` and `Quot.sound`. The module has 101 public source declarations and 8 private lemmas. Of the 241 constants, 123 are visible after removing private and internal names, and 89 of those are theorems. It contains no `sorry`, `admit`, `native_decide` or new axiom.

The module imports `NormalityChecker.Phase97Complexity` and `Mathlib.NumberTheory.Pell`. It is not yet assigned to a build unit or added to the common audit. Those shared files belong to the integration step.

Kernel checking and cross-model review are not independent human peer review.
