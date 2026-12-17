# Phase 68 · Power bounds for digit changes and prediction errors

**The ternary expansion of the golden ratio must change digits at least on the scale of the sixth root of the number of places.** We have an explicit kernel-checked theorem at every cut. This moves beyond the earlier elementary logarithmic count. It still leaves open which particular trit recurs infinitely often.

No new fixed digit is proved recurrent or eventually absent in a base of at least three for any of the five leaders. Ternary 1 in $e$ and ternary 1 in $2e$ are separately **Open**. Thus neither recurrence of both outer trits of $e$ nor its full ternary alphabet has been established. No claim from the parallel Lambert audit enters these results.

## The strongest full-constant result

Let $\varphi=(1+\sqrt5)/2$. For fractional ternary digits $d_i$, write $T(N)=\#\{1\le i<N:d_i\ne d_{i+1}\}$. For a real $y$, put $R_j=\lfloor3^jy+1/2\rfloor$ and $W_y(N)=\#\{1\le j\le N:R_j\ne3R_{j-1}\}$. The latter counts nonzero balanced corrections and excludes the initial integer.

For every integer $N\ge0$ the following hold, **Kernel-verified** in [Golden.lean](C/Golden.lean) and [Changes.lean](C/Changes.lean).

$$
N\le78(T(N+1)+1)^6,\qquad
N\le78(W_y(N)+1)^6\quad(y=\varphi,2\varphi).
$$

The corresponding **paper proofs** improve the leading constants:

$$
\liminf_{N\to\infty}\frac{T(N)}{N^{1/6}}\ge 6^{1/6},\qquad
\liminf_{N\to\infty}\frac{W_y(N)}{N^{1/6}}\ge 24^{1/6}.
$$

The arithmetic input is the exact square $(2\varphi-1)^2=5$. We use reduction at five because it divides that square to the first power and is invertible in base three. This controls cancellation between signed coefficients. [Proof](C/Inert.md) · [Review](Reviews/StrongLift.md) · Theorem-first draft (archived separately)

**Worked example.** The first two nearest integers for $\varphi$ are 2 and 5. Thus the series for $2\varphi-1$ begins with coefficients 3 and $-2$. The next integer carry vanishes, so counting nonzero carries alone would lose this position. Rescaling by the inverse of three modulo 25 changes the coefficients to 3 and 16. The lifted partial sums modulo five are 3 and 4. The two witness products at the lost position contribute $3\cdot4+6\cdot3=30\equiv5\bmod25$. One unit product could not supply that residue. This is the source of the factor two in the sharper paper count.

## Comparison by constant

| Target | Earlier input | Phase 68 conclusion | Still missing |
|---|---|---|---|
| $e$ and $2e$ | Phase 67's one-unit test and separated-window counterfamily | [Exact signed criterion](B/Sign.lean) **Kernel-verified** for irrational inputs. [Paper reduction](A/Doubled.md) at the actual convergents of $(e-1)/2$. The sign ledger corrects the endpoint statements. | For one fixed multiplier, an arbitrarily late certified two-sign band. Neither finite hits nor identification of the inverse imply this. |
| $\sqrt2$ | Phase 66's $W/N^{1/3}$ lower limit above 1.9862 on paper, and effective ternary doubling windows | Ordinary ternary changes $\gg N^{1/4}$, and $N(1-D_N)\gg N^{1/4}(\log N)^{3/4}$ in base three. [Paper proofs](D/Power-gap.md) using the multiplier descent, without Ridout. | The sign of the orbit, or the three-lag bound below. The balanced-support result remains stronger for its own observable. |
| $\varphi$ | Effective all-index windows and logarithmic support in Phase 67, with a corrected window count here | Sixth-root theorems above. In ternary and binary $N(1-D_N)\gg N^{1/6}(\log N)^{5/6}$ on paper. | A quantitative shortfall between the absolute sum and the unsigned sum on unbounded cuts. |
| $\ln2$ | GF-524 for rational affine images, using earlier external inputs | $W_y(N)/\log N\to\infty$ for $y=\ln2,2\ln2$ by the [transfer](D/Orbits.md), **Paper proof** with **External input**. The [multi-cut obstruction](D/Boundary.md) applies to the exact Taylor heads with nonzero suffix sums. | Opposite signs or a linear matching of separated endpoints. |
| $\pi$ | Same restricted approximation interface and earlier BBP denominator bound | Same growth for $y=\pi,2\pi$ and an all-span obstruction for bounded BBP combinations with every suffix nonzero, **Paper proof** with **External input**. | The denominator estimate does not bound the actual fractional numerator. |
| $\sqrt[3]2$, $\sqrt2+\sqrt3$ | Existing nonzero and reflected-digit estimates | [Corrected algebraic extension](C/Projection.md) gives binary **changes** $\gg N^{1/5}$ and $\gg N^{1/8}$ respectively, on paper. | These are unsigned change counts. They do not give simple normality. |
| Euler product squared, BC-29 | Membership in the discrepancy kernel and GF-74 frequencies for constant words | [Sign-pairing analysis](F/Square.md) and [corrections](Reviews/Square.md). Equality of the numbers of opposite signs does not balance the preceding lengths. | Signed weighted cancellation or persistent imbalance. |
| Stoneham product, BC-50 | $D^-=0,\ D^+\le4/11+2.85\cdot10^{-45}$ | [Integer primary plateau test](F/Primary.md). No nonempty integral plateau found before $3^{121}$ in the stated **Finite certificate**. | The two actual index valuations at unbounded depths. The upper bound is unchanged. |

## What prediction now rules out

A deterministic machine guesses the next digit, sees the actual digit and updates its state. Even choosing the machine separately for each prefix, every machine of fixed size makes polynomially many errors on the two quadratic constants in ternary. With at most three states the exponent is at least $1/6$ for both. The [state theorem](B/State-cost.md) also covers growing machines with $\log S=o(\sqrt{\log N})$. This is a **Paper proof**. The proof uses the rational values of the future sequences the machine would generate if all subsequent guesses were correct.

There is an exact finite-lag boundary. A binary word using just 0 and 2 can imitate ternary uniform agreement rates at the first three lags, but not all four. For the two quadratics arithmetic makes the three-lag boundary useful. Let $H(N)$ be the sum over length-four windows of their numbers of unordered equal pairs, less $2(N-3)$. For each trit $d$ one has
$$
H(N)+8C_d(N)\gg_x N^{\alpha_x},\qquad
\alpha_{\sqrt2}=1/6,\quad\alpha_\varphi=1/10 .
$$
In particular $\liminf H(N)/N^{\alpha_x}\le0$ would give the full alphabet. [Proof and extremal construction](B/Lags.md). This upper estimate on $H$ is **Open**. A power lower bound on mistakes is far from proving that guesses succeed at most half the time. See [Prediction](Prediction.md) for the exact distinction.

**A separate rare-event route.** An unbounded $V_N-|S_N|$ sees even zero-frequency recurrence. For $\varphi$ and $2\varphi$, eventual omission implies $\liminf |S_N|/N^{1/6}\ge24^{1/6}/\sqrt2$. These are alternative sufficient tests, not established cancellations. Typical points on a missing-digit Cantor set can satisfy the entire family of two-sided finite-prime approximation estimates on their rational affine images. That [limitation](D/Boundary.md) explains why simply reusing the known approximation quality cannot settle the named digit.

## Evidence and credit

Decision (archived separately) · [Claims and corrections](Claims.md) · [Verification](Verification.md) · [Benchmark overlay](Benchmark-delta.md) · [Literature](Literature.md) · Later integration (archived separately)

The supplied brief proposed the prediction, collision, sine and balanced-support tests. Earlier project work supplied the signed quadratic carries, effective windows and Padé obstructions. Claude Code Opus and Sonnet and Gemini Carbon and Neon carried the main investigations, Lean implementation and counterexample searches. One GPT Astra specialist took the difficult golden-ratio obstruction and supplied the mod-five lift and its support-preserving iteration. The coordinator developed the finite-state potential, shifted argument, block concentration bound, three-lag arithmetic test, polynomial-projection repair and independent verification. Claude Code formalized the ramification and both golden-ratio modules. Gemini began the support proof, which Claude repaired. Claude also formalized the signed test. See the contribution map (archived separately) for details. Cross-model review is internal AI review. There has been no independent human peer review or public release.
