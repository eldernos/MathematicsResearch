# Phase 86 C · Fresh independent recheck 1

**Verdict: ACCEPT.** At `4398667f1ea8aded50851529ae7f53dff7d109c4`, the coordinator is correct on both disputed objections. The LS-44 unary bound uses **total** degree, so the earlier proposed replacement is only a looser box majorant, not the true worst-case length. The Hermite remainder denominator `(4CV²)^h` does retain `C^h`, and the displayed comparison is correct. No target-side mathematical repair is required. The degree recursion is primitive recursive and noncircular, and the eventual near-single-length digit statement holds as an explicit sufficient cutoff.

| Item | Value |
| --- | --- |
| Reviewed commit | `4398667f1ea8aded50851529ae7f53dff7d109c4` |
| Commit tree | `42ab0e4927528d3330f358b29355a87720149b52` |
| Separation subtree | `2122d3fbf30cad7ab5d69b62c11ac6eae2b5cf97` |
| Disputed repair state | `f32815b5`, contained in the reviewed commit |
| Sources | [Separation README](../../notes/phase86/Separation/README.md), [Log.md](../../notes/phase86/Separation/Log.md), [checker.py](../../notes/phase86/Separation/checker.py), [expected_output.txt](../../notes/phase86/Separation/expected_output.txt) |
| Compared with | [first C review](C-review.md), [coefficient review](C-coefficients.md), [LS-44](../../notes/phase85/Efficient/README.md), [LS-49](../../notes/phase85/Field/README.md) |
| Instructions | [AGENTS.md](../../AGENTS.md), [dispatch §C](../../docs/phase86-dispatch.md#c--from-symbolic-nonvanishing-to-a-precision-bound) |
| Write scope | This report only |

This is a fresh AI mathematical review, not independent human peer review. The result remains **Paper proof**. The LS-44 selector and LS-49 symbolic field theorem are external paper-proof prerequisites; this recheck inspects their required interfaces and constants but does not turn them into kernel-verified results. Finite computations certify only the stated finite controls.

## 1. Adjudication of the two objections

### 1.1 Total degree and the LS-44 template length

**Coordinator upheld; the first review's encoding objection is rejected.** LS-44 §1 and LS-39 §2 specify the following exact syntax: a natural `k` is `1^k0`; a signed integer `a` is the natural `2a` for `a≥0` and `-2a-1` otherwise; a polynomial is a unary term count followed by each signed coefficient and its `d+1` unary exponents in `(z,x_1,...,x_d)`; two polynomials and a natural `j` must consume the string exactly.

For one term with coefficient `|a|≤H` and exponents `e_0,...,e_d`, the exponent encoding has length

```math
\sum_{r=0}^d(e_r+1)=d+1+\sum_{r=0}^de_r\le D+d+1,
```

because the input hypothesis is **total degree** at most `D`. A signed coefficient costs at most `2H+1`. There are at most `m=(D+1)^{d+1}` terms, so

```math
(m+1)+m((2H+1)+(D+d+1))=1+m(2H+D+d+3)=c.
```

The box count `m` is deliberately loose; only exponent tuples in the total-degree simplex occur. The first review instead charged `D+1` independently for every exponent and included the degree-two monomial `zx_1` in the degree-one box. Its `L(d,D,H)` is a safe larger majorant, but not the worst-case length and not a required correction.

At `d=D=H=1`, the allowed monomials are exactly `1,z,x_1`. Their collected polynomial takes 21 bits, the denominator one takes 7 bits, and cutoff zero takes 1 bit. Thus the polynomial template takes 29 bits, within the charged 59 bits. Two copies with `j=2` take 45 bits, within 61. The checker now builds these strings with the actual LS-44 unary syntax rather than merely recomputing `c`.

The onset is sufficient: all binary strings of length at most `ℓ` number less than `2^{ℓ+1}`, and `r_0≥2^{ℓ+1}` places them among the first `r-1` length-lexicographic strings. The same `2c+j+1` bound covers regularized quotients. **No change to `c`, `r_0`, or the numerical instance is needed.**

An independent enumeration, not importing the supplied checker, compared the actual collected simplex encoding with `c` and with the first review's larger box formula for `d,D=0,...,4` and `H=1,...,4`: all 100 cases satisfied `actual≤c≤old_majorant`.

### 1.2 The factor `C^h` in the Hermite remainder

**Coordinator upheld; the first review's remainder objection is rejected.** With `p=2h+1`, direct expansion gives

```math
\frac{CV^p}{(4CV^2)^h}
=\frac{CV^{2h+1}}{(4CV^2)^h}
=\frac{CV}{(4C)^h}
\le\frac{V}{4^h}<\frac12.
```

The middle denominator is `(4C)^h`, so `C^h` has not been dropped. The last inequality uses `C≥1`, `h≥4V^2`, and `4^h>2V`. The first review's alternative `CV/4^h` is also a sufficient looser bound, but its assertion that the original `CV/(4C)^h` comparison was false is incorrect. The factorial-scale value of `ℒ(D,H)` therefore stands without modification.

## 2. Other proof prerequisites

### 2.1 Encoding, clearing, and coefficient-field base cases

The external binary encoding is specified independently of the selector's unary templates. Combining equal monomials and checking expanded formal zero gives the required symbolic input. The exhaustive-enclosure baseline terminates by LS-49 nonvanishing and continuity, while the new recursion never uses an enclosure of the value being separated.

For coefficients in `Q(L)`, multiplication by the product `C(z)` of formally nonzero denominator polynomials produces an expanded integer polynomial. Since `0<L<1`, `|C(L)|≤||C||_1`; hence the extra `bl(||C||_1)` correctly pays for division by `|C(L)|`. Log.md proves every formally nonzero integer polynomial denominator survives at `L`, including actual degree below its cap, zero roots, repeated roots, and nonreal roots.

The Hermite details recheck as follows. The root and path bounds give `|γ_S|≤R` and the weighted integral error at most `CV^p/(p-1)!`. The scaled roots are algebraic integers; full weighted subset sums are rational by symmetry and integral by the symmetric-polynomial theorem. The zero-weight coefficient `c_0` is odd. Since `p` is coprime to `sA(0)c_0`, the nonzero residue proves `|J|≥1` even when `p` is composite. The stated degree bound is safe; in fact, with `r≤m-1`,

```math
\deg f=p-1+pr\le mp-1\le(m+1)p-1\le n-1.
```

Thus `|F(0)|≤n!V^n`, and the final factor comparison and bit-length rounding yield the displayed coefficient bound. Constant nonzero integer polynomials are handled separately.

### 2.2 Full-prefix Fourier cutoff

The constants in section 2 match LS-44 §§5–6 with `h=1`, `B=F=dA`, `δ=1/(4Y)`, `C=9+8Y`, and `D_*=max(1,2FG)`. The conditions `K≥6,d,A`, `w>J`, and `N≥12TF²Y` follow from `K_0` and `r_0`. The nonzero real-frequency mesh is correctly retained; centered sums alone would not imply the full-prefix estimate.

The seven displayed charges majorize the LS-44 remainder. In particular, `w≥K/5`, `9^K≤N`, and `N≥r²` are more than sufficient for the stated simplifications. Conversion from shells to every `M≥4g3^{r_0}` charges at most `2·3^{r_0}` early starts and at most `3αM/2` tested scale, giving modulus below `1/g`.

For the polynomial descent, `g=4`. If `|P|≤2^{-M-2}`, every shift `0≤n<M` has absolute turns at most `1/8`; every real part exceeds `1/2`, contradicting the full average bound `1/4`. The cutoff is chosen from the preceding-degree derivative gap, not from `|P(L,X)|`. This is noncircular.

### 2.3 Affine chart and derivative control

The finite-span hypothesis is essential and is stated. Greedy exact elimination chooses independent column differences without an inverse matrix in the estimates. Absolute convergence puts `X-Lv_a` in their closed finite-dimensional span. Substitution gives

```math
||R||_1\le S(2(d+1)A)^D,\qquad ||R(z,0)||_1\le SA^D.
```

If `R` is independent of `t`, mode one applies Log.md to the nonzero polynomial `R(z,0)`; mode zero, with zero anchor and no `z`, leaves a nonzero integer. Rank zero is included.

Otherwise some chart partial `∂R/∂t_k` is a nonzero polynomial. For the corresponding basis column `v_i-v_a`, the chain rule gives exactly

```math
\frac{\partial R}{\partial t_k}(z,t)
=(v_i-v_a)\cdot\nabla_xP(z,zv_a+U_0t).
```

Thus the chart partial is the restriction of the ambient directional derivative `P'=(v_i-v_a)·∇_xP`. Its degree is at most `D-1`. Each output coefficient is a sum of at most `d` terms bounded by `2ADH`, so the induction height `H'=2AdDH` is valid; the identity chart may use `DH`. Induction supplies the actual-point gap `|P'(L,X)|≥1/Y`. This verifies the derivative premise of LS-44, rather than merely assuming that a nonzero polynomial has a nonzero value.

The polynomial derivative bounds `(V,G,T)=SA^D(1,D,D²)` are valid sums of absolute first and second partials on the box. For the regularized quotient, `G_0=DS`, `T_0=D²S` and the displayed `G_*`, `T_*` are exactly the product-rule bounds obtained from LS-44's `7/a`, `17/a²`, and `38/a³` jets.

### 2.4 Primitive recursion

At fixed `d,A,J,q`, every constant in `E(D,H)` is computed by bounded integer arithmetic, powers, factorials, bit length, maxima, and the single recursive call `E(D-1,H')` with the explicit new height `H'=2AdDH`. This is primitive recursion with parameters. Equivalently, compute the finite successive height list first and unwind it. Log.md's factorial bound is also primitive recursive.

No selector invocation, unbounded enclosure search, zero oracle, or unknown separation of `P(L,X)` occurs in the definition. Base cases `E(0,H)=0`, `d=0`, and constant-on-chart restrictions are covered. **The primitive-recursion claim holds.**

## 3. Evaluation and digit extraction

### 3.1 Quotients and every radix boundary

For a defined pair, formal denominator nonvanishing supplies `|Q|≥δ=2^{-β}`. Leaf approximation errors are at most `2^{-p}`, polynomial errors at most `C2^{-p}`, and `|P|,|Q|≤S`. The displayed choice of `p` therefore gives `|Q̂|≥δ/2` and quotient error strictly below `2^{-t}`.

For irrational `x=P/Q`, `u=b^n`, and a nearest integer `k` to `ux`, the polynomial `uP-kQ` is formally nonzero: formal vanishing would imply the rational value `x=k/u`. Its stated height cap is valid. Separation then gives

```math
\operatorname{dist}(x,u^{-1}\mathbb Z)\ge2^{-β'}/(uS).
```

The quotient enclosure is narrower than this distance, so the floor and hence all base-`b` digits, including negative values and leading zeros, are determined. Rational outputs use exact division. Irrational values in `Q(L)` also terminate computationally, but their normality classification remains `OPEN_F`.

### 3.2 Eventual near-single-length bound

For a formally nonconstant quotient, some derivative numerator `R_i=Q∂_iP-P∂_iQ` is nonzero in characteristic zero. Its degree and height are covered by `2D` and `2DS²`. Since `j=β+1` gives `a=δ/2` and `|Q|≥δ`, the LS-44 regularization agrees with the quotient locally. The directional gap is at least `2^{-ρ}/S²=1/Y`.

Put `h=⌈εn⌉` and `g=⌈16/ε⌉`. If `x` were within `b^{-n-h}` of `k/b^n`, then shifts `n,...,n+h-3` would lie within `b^{-3}≤1/8` of integers. Their real sum over all `h` shifts exceeds

```math
\frac23(h-2)-2\ge\frac h4
```

for `h≥8`, while subtraction of the two full prefix averages gives modulus at most

```math
\frac{2n+h}{g}\le\frac{3h}{16}.
```

This contradiction proves distance greater than `b^{-n-h}`. Taking `t=bl(b^{n+h})+2` in the quotient rule therefore suffices. Since `h=⌈εn⌉` and all remaining terms are fixed for the expression and `ε`, the working precision is `(n+⌈εn⌉)log_2 b+O(1)` bits. **The near-single-length claim holds as a sufficient cutoff, not as a first-digit-change theorem or a practical extraction bound.**

## 4. Exact Hail replay

I extracted `checker.py` and `expected_output.txt` directly as Git blobs from the reviewed commit, transferred only those files over private SSH to a newly created mode-700 temporary directory on Hail, and removed the local and remote temporary directories afterward. Python 3.14.4 ran both documented isolated modes:

```sh
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait "$a"
wait "$b"
cmp plain opt
cmp plain expected_output.txt
sha256sum checker.py expected_output.txt plain opt
```

Both processes exited zero. The outputs matched each other and the expected file byte-for-byte. Evidence:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| checker.py | 5386 | `639b5a5b88a29f292e3349ebe83f08ea1ae4e6c85a663c30e2c993183c90a48b` |
| expected_output.txt | 608 | `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615` |
| plain | 608 | `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615` |
| opt | 608 | `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615` |

These controls exercise actual unary syntax, exact cutoff arithmetic, finite prefix arithmetic, formal cancellation and poles, chart/run inequalities, and composite-order congruences with zero and repeated roots. They do not prove the asymptotic selector, the Hermite remainder, primitive recursion, or any infinite digit statement.

## 5. Precise repairs and final verdicts

1. **Target C proof:** no repair required for either disputed item. Retain the total-degree explanation, the expanded remainder chain, and the new unary controls from `f32815b5`.
2. **First review:** its §§4, 6, and 9 encoding/remainder repair demands are superseded by this recheck. Its larger formulas may be used as loose bounds, but must not be described as the exact unary worst case or as necessary corrections.
3. **Coefficient review, non-target editorial correction:** §1.1 contains an off-by-`p` displayed equality after introducing `r`. Replace that line with `deg f=p-1+pr≤mp-1≤(m+1)p-1`. This strengthens the degree estimate and leaves every subsequent bound and verdict unchanged. No source file outside this report was edited.
4. **C1:** pass — encoding, denominator clearing, uniform rational and `Q(L)` separation, and the non-search majorant are supported.
5. **C2:** pass — chart restriction, derivative control, height inflation, full average, base cases, noncircularity, and primitive recursion are supported, subject to the fixed LS-44/LS-49 paper proofs.
6. **C3:** pass — defined quotients, all radix boundaries, and the eventual near-single-length sufficient precision are supported.
7. **Scope:** no Lean verification, benchmark change, normality result for unchanged `ln 2`, practical extraction claim, or independent human peer review is asserted.
