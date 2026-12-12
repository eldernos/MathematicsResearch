# Binary and all-radix digit counts of quadratic irrationals, version 7

**Theorem H (Kernel-verified).** Let *x*′ < *x* be the real roots of a quadratic *aX*² − *sX* + *p* with integer coefficients, *a* > 0, irreducible over the rationals. For integer *b* ≥ 2 let *A*<sub>*b*</sub>(*N*; *x*) count the nonzero digits among the first *N* greedy fractional base-*b* digits of *x*. Let *M*<sub>*b*</sub>(*N*; *x*′) count the digits of *x*′ different from *b* − 1. For nonnegative integers *u*, let *w*<sub>*b*</sub>(*u*) count nonzero base-*b* digits. Let *W* be the largest *w*<sub>*b*</sub>(*md*) for 1 ≤ *d* < *b*, where *m* > 0 and *a* divides *m* times a power of *b*. Both counts strictly exceed

```math
\frac{\sqrt{(23/20)K_b^+}}{W}\sqrt{N}
```

at every sufficiently large *N*, and both exceed *h*√*N* at arbitrarily large common cuts for every *h* < 2√(*K*<sub>*b*</sub><sup>+</sup>/π)/*W*.

Put *D*<sub>*b*</sub> = *b*³ − 2(*b* − 1)² − 1, and read *K*<sub>*b*</sub> below as *K*<sub>*b*</sub><sup>+</sup>.

For even *b*,

```math
K_b=\frac{3b-2}{2(b-1)},
```

and for odd *b*,

```math
K_b=\frac{b^2+D_b}{(b-1)(2b+3)/2+D_b}.
```

(The paper writes *K*<sub>*b*</sub><sup>+</sup>.) Then *K*<sub>2</sub> = 2, *K*<sub>3</sub> = 1, *K*<sub>4</sub> = 5/3, *K*<sub>5</sub> = 117/118, *K*<sub>8</sub> = 11/7, *K*<sub>9</sub> = 227/228 and *K*<sub>10</sub> = 14/9.

In binary the ones of *x* and the zeros of *x*′ both strictly exceed

```math
\frac{\sqrt{8N/\pi}+K_0 N^{1/10}}{w_2(m)}
```

at arbitrarily large common cuts, where *K*₀ > 1/480 is given in Theorem F. The same divisor applies to both terms. Take *m* = 1 when *a* divides a power of the radix. The weight can be minimized over multiples of *a*, as in *a* = 11 with *m* = 33 and *w*₂(33) = 2 < 3 = *w*₂(11). The full binary leading coefficient for arbitrary odd leads remains **Open**. [Manuscript, Theorem H and §7.5](paper.pdf) · [Lean statement](../../NormalityChecker/Phase59NonMonicQuadratic.lean) · [Proof](../../notes/phase59/w1-d-quad-nonmonic-sol.md) · [Hail receipt](../../notes/phase59/w3-lean-nonmonic-sol.md)

The proof uses an all-real multiplication bound at every cut, including for negative inputs and terminating expansions. With *L* the largest *w*<sub>*b*</sub>(*j*) for 0 ≤ *j* < *m*,

```math
A_b(N;mz)\le W A_b(N;z)+L.
```

The fixed initial prefix pays the carry allowance simultaneously for both roots. The 435-leaf **Finite certificate** and **Paper proof** improve the normalized lower-limit coefficient to strictly above √((585561/500000)*K*<sub>*b*</sub><sup>+</sup>)/*W*. The monic binary coefficient is √585561/500 > 1.530439. [Mass certificate](../../notes/phase55/w2-hail-engine-sol.md) · [Standalone checker](independent_check.py)

## Other results and evidence

- **All-radix monic theorem and binary endpoint.** Theorem G provides the monic coefficients, including the base-four and base-eight lower bounds 1.45673 and 1.41449 on the respective limsups. Theorem F gives the full binary excess for power-of-two leads and the aligned base-2<sup>*k*</sup> excess with coefficient *K*₀*k*<sup>−9/10</sup>. Both are **Kernel-verified**. [All-radix proof](../../notes/phase58/w1-c-allradix-quad-sol.md) · [Saturation endpoint](../../NormalityChecker/Phase58SaturationEndpoint.lean)
- **Opposite orientation.** Ridout is an **External input** for the signed interval bounds. The **Paper proof** reduces the fixed-root excess to controlling zero carries at the *o*(*N*<sup>3/5</sup>) scale under the square-root envelope. A fixed-support countermodel limits the single-predecessor argument. The observed zero cuts for reflected √2 and φ are **Finite certificates**. The opposite-orientation excess is **Open**. [Signed carry proof](../../notes/phase59/w1-d-quad-nonmonic-sol.md#d2-fixed-root-signed-carries-and-the-required-scale)
- **Higher degree and discrepancy.** Theorems A–E give lower counts for both binary digits of algebraic integers, convolution-mass estimates and exactness in a restricted class. The discrepancy theorem gives a lower bound on the gap from maximal interval discrepancy in every integer base. The digit-count and discrepancy deductions use restricted rational approximation where specified. [Proofs in the manuscript](paper.pdf)
- **Ternary and norm results.** The Phase 59 backward trit triggers, moving-cut Pell agreement and cylinder exclusions are **Paper proofs**. The two-cut gcd estimate uses the published *p*-adic Subspace Theorem as **External input**. The radical limits are **Conditional** on rational *abc*. OB-02, EOP-13 and EOP-14 remain **Open**. [Backward triggers](../../notes/phase59/w1-a1-ternary-multicut-sol.md) · [Pell cuts](../../notes/phase59/w1-a2-pell-early-astra.md) · [Gcd proof](../../notes/phase59/w2-ex-ternary-a1c2-astra.md) · [Radical module](../../NormalityChecker/Phase59AbcRadicals.lean)
- **Primary texts and priority.** Dubickas gives the pair-density-to-limsup implication, Adamczewski–Faverjon the effective all-radix baseline, and Rivoal the binary multiplier precedent and class-S comparison. Global priority is **Open**. [Priority and readiness](PRIORITY_AND_READINESS.md)

[Build and replay receipt](VERIFICATION.md) · [LaTeX source](paper.tex)
