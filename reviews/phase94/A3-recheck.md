# Phase 94 A3 boundary recheck

**ACCEPT WITH MINOR NOTES — 0 Blocker / 0 Major / 7 Minor.** The rapid-spacing construction gives the exact restricted limsup on the common gap set for all four ranges on both measures. On the subcritical measure the two persistent ranges have full-sequence liminf zero and limsup $I=I(1/16)$. The full-sequence instantaneous upper rates remain **Open**. None of the seven local findings below changes these conclusions.

I reviewed commit `86a6990e86a3c6b04db7f3e36fad928c5ad57e74`, tree `fc09f00bb323ed34dd8d7f3e9ba471a21cf8ff8f`, starting from a clean checkout. I inspected the commit diff and checked the [prior review](A3-review.md) against the [note](../../notes/phase94/Fourier/Boundary/README.md), [verifier](../../notes/phase94/Fourier/Boundary/verify.py) and [transcript](../../notes/phase94/Fourier/Boundary/expected.txt). Line references below use that pin. This was a fresh, informed Codex GPT-6.3 Astra review. The prior review also identifies GPT-6.3 Astra. Cross-model review is not independent human peer review.

## The three principal objections

**B1 closed** (note 651–660, 743–749, 754–767). In both cases $T_j^2=N_j u_j$, with $u_j=\lambda N_j$ or $N_j^\kappa$. Thus $T_j=N_j/16$ or $N_j^{(1+\kappa)/2}$ respectively. Since $\log H_j=u_j+O(e^{-u_j})$, the shell has limiting log endpoints $(1/16,1)$ after division by $T_j^2$. At $N=\lfloor tT_j\rfloor$ the envelope has limiting endpoints $(drt^2,rt^2)$. For fixed admissible parameters and sufficiently large $j$, throughout the rounded closed interval $A_j(r,d)$,

~~~math
\log L_N\ge drN^2/2\ge 9T_{j-1}^2/2>\log(2D_{j-1}),
\qquad
\log U_N<2rN^2\le T_j^2/32<\log(H_j^{s_j}/2).
~~~

The open integer complement between successive intervals leaves both rounded endpoints to the gaps. Intersection of the closed envelopes requires and suffices that $U_N\ge H_j^{s_j}/2$ and $L_N\le2D_j$. It says nothing about the weight of an actual row. Both proposed interior witnesses are strictly between $c_1$ and $C_2$. The first has $rt_1^2=9/256<1/16$, the second $drt_2^2=4>1$. These strict misses survive rounding.

On the critical measure for $I<r\le9/1024$, Pinsker gives $\tau-p<1/15$, hence $\sigma_0<1/480$, $d<1/30$ and $256dr<3/40<1/9$. In fact $T_j/\sqrt{dr}>3N_j$ and $C_2T_j>9N_j$. At $N=2N_j$ the scaled lower endpoint tends to $1024dr<3/10$ and the upper to $1024r>8$. Thus genuine interval overlap extends beyond $N_j$ as claimed.

**M1 closed** (note 680–734, 744–766). The variance constant is fixed before recursion. The [Phase 93 cylinder bound](../../notes/phase93/Frontier/README.md#all-later-lengths-and-package-b) covers the finite window, the square-length tail covers the fixed base cutoff, and the [Lebesgue variance argument](../../notes/phase93/Resonance/README.md) supplies the other nonnegative polynomial. Choosing $N_j$ last places both degrees below the stabilization cutoff. The two summable failure budgets give the simultaneous limit along $M_j$. The added inequalities $M_j\ge\lceil jT_{j-1}\rceil$ and $T_j\ge jM_j$ give $M_j\in G_j$ and $T_j/T_{j-1}\ge j^2$.

For each fixed rational $r>I$, choose the cut once. For $j\ge\max(C_2,1/c_1)$, $G_j\subseteq A_j(r,d)$, including integer endpoints. In the gap the single means equal $a_N$ and far covariances vanish, including rows at $L_N$. The [A2 near-pair count](../../notes/phase94/Fourier/Upper/README.md#4-counting-near-cancellations) and $W_bW_c\le W_b$ give a summable $O_K(N^2 e^{-(r-\lambda')N})$ bound. Intersect the probability-one events over rational rates on the same union $\mathcal G$. The reverse bound follows along $M_j$, yielding a restricted limsup, with no limit asserted throughout the gaps. For each fixed rate the leftover subcritical lengths lie below $N_j$ eventually. Persistence bounds their normalized logarithms by $(N_j^\kappa+\log4)/(c_1T_j)\to0$. This covers the whole sequence before squeezing. No analogous persistence step is used on the critical measure.

**M2 closed** (note 750–753, 767, 775–780). With $m=N-\lfloor dN\rfloor$ and $q=\lceil\tau m\rceil/m$, the modal bound and Chernoff sandwich $a_N$ between $e^{-mD(q\Vert\tilde p)}/(m+1)$ and $e^{-mD(q\Vert\tilde p)}$. Thus its exponent is $(1-d)D(\tau\Vert\tilde p)$. For $z=(1-d)\tau+d\tilde p>\tilde p+1/16$, strict convexity in the first variable (second derivative $1/[z(1-z)]$) and strict increase above $\tilde p$ give

~~~math
(1-d)D(\tau\Vert\tilde p)>D(z\Vert\tilde p)>D(\tilde p+1/16\Vert\tilde p)\ge I.
~~~

The text's weak first inequality suffices. The exponent is also below $\lambda'<r$. Positivity gives both edge coefficients at least $1/(2H_j)$. At the bottom, the next distinct base is at least $H_j^{s_j-1}$ away, higher powers have modulus at least $7H_j^{s_j}$, and the earlier radius is eventually smaller than that spacing. This gives the claimed eventual equality. When the top edge is still in the tail, the log ratio to [A2's sufficient budget](../../notes/phase94/Fourier/Upper/README.md#5-two-fourier-estimates-and-one-variance-argument) is at least $(2\log(6K)+4r)N-u_j-O(1)$. It diverges on the stated subcritical lengths since $u_j=o(N)$, and on the stated critical lengths since $N\ge N_j$ and $4r>\lambda$. For the shorter critical example the exponent can be below $1/100$ by continuity, and $1/400<1/256$. The abstract, theorem and matrix no longer infer a variance lower bound or assume $a_N\asymp e^{-IN}$.

## Original minor findings

| ID | Recheck at the pinned revision |
| --- | --- |
| n1 | Passed, note 698–704. The empty case is explicit. The extended closed plateau supplies the endpoint buffer. Taking the maximum costs at most the union length plus $4R_j\delta_j$, even with overlaps. The multiplier gives $(4/3)(1/8+1/32)=5/24<1/4$. |
| n2 | Passed, 743, 752–753. The upper endpoint is included and still leaves strict count slack. The leakage exponent exceeds $2r$ before $K$ is fixed and $N$ grows. |
| n3 | Passed, 294–300, 338–364. At 512 the intermediate bound is 64. Only the coefficient takes the separate half cap. At 9600 the increasing log comparison pays $\lambda N/4$. |
| n4 | The requested little-oh comparison and dissociation hypotheses pass at 133–134. Differences have digits of modulus at most two for $b\ge3$. Consecutive dyadic powers starting at zero give the Fejér exception. See R2 for the finite factor. |
| n5 | Passed, 88. Cylinder length is distinguished from uniform input precision. A non-dyadic endpoint lies inside a binary cell at every finite depth. |
| n6 | Passed, 590–628. Transfer stops at convolution. $u>\log7$ and $N\ge32$ suffice for both degree bounds. At $N_1=32,\ \kappa=1/5$, $u_1=2$ and $H_1^{s_1}=64$. At $N_2=200^5$, $u_2=200$, $32\log2<50$ and $200N_2/16>\log(10(1+16^{32}))$. The resulting exponent $\kappa/(1+\kappa)>\alpha$ pays every fixed constant eventually. |
| n7 | The infimum argument passes, 349–362, 639–647, 779. At 22,528 the log cost is below $\lambda N/8$, leaving $5\lambda N/8$. Monotonicity gives $A_*\ge5/(128\sqrt2)>1/(32\sqrt2)$ including the empty-set case. The last-place mode forces $c\le\sqrt\lambda$ in this family. [A1 §6](../../notes/phase94/Fourier/Lower/README.md#what-one-fixed-constant-gives) supplies a constant for each strict slack. See R1. |
| n8 | Passed, verifier 884–1008 and transcript 7–8. I independently enumerated the two cosine factors using shifts $0,0,b,-b$ and $0,0,b^2,-b^2$, each list divided by two. At base 2 the raw second moment is $9/16$, mean $5/8$, MSE $3/16$, variance $11/64$. At base 3 the variance is $5/32$. Under separation failure the averaged mass is $55/48$, tilt mass $83/72$, normalized mean $45/83$, raw second moment $275/664$, MSE $81/664$ and variance $6625/55112$. |
| n9 | Substantially repaired, note 794–812. The grid probes nine two-stage modes and all 16 coupled moment pairs. Dictionaries scan stabilization and the 274,624 nonconstant three-stage modes, with three sampled tilts per stage. Spreading visits 648 vectors and tests 640. Controls 1–5 each have a substantive second calculation, including the tilt normalization, opened sum and degree-one product mass. See R3. |
| n10 | The requested guard, degree 25, maximum bound 155,266, penalty inputs and live count pass. I checked the modular order tests, degree and denominator bounds, balanced lifts and 33-mode quotient comparison. See R4–R7 for local issues in the new window material. |

## Seven remaining minor findings

1. **R1. Unit frequencies** (note 308–312). The stronger global comparison includes $h=\pm1$ when $N_1\ge22528$. Its last strict inequality becomes $1<1$. Use $\le$ there or reserve strictness for $|h|>1$. The coefficient vanishes at both unit frequencies and the strict comparison of constants in §3.2 survives.
2. **R2. Fixed versus growing factors** (note 134). A fixed $P_{j,b}$ has finite Fourier support and is Rajchman as a density. Its nonzero supremum $1/2$ rules out decay of those suprema across stages. Attribute failure of Rajchman decay to the infinite unaveraged product, or say that the stage suprema stay at $1/2$.
3. **R3. Method attribution** (note 806–810, verifier 726–744, 953–998). The grid verifies the masses, moments and squared norms. The digit set supplies the 31, 37, 43 and 49 counts, and the dictionary supplies the 25, 29, 31 and 33 mode counts. The grid does not count either set. I reproduced those counts and the clean squared norm $21/512$. Narrow the “both” heading and the comment at 726–727, since only dictionaries also check the uncoupled moments in that loop.
4. **R4. Next-shell justification** (note 767). The critical ratio $T_{j+1}/T_j>700$ alone cannot place the second witness below the next shell for arbitrarily small fixed $d$. Its scaled upper log tends to $4/d$, whereas $700^2/16$ is fixed. Cite $T_{j+1}/T_j\ge(j+1)^2$ from the actual recursion, or drop this extra comparison. Missing the current shell already follows from the lower endpoint.
5. **R5. Degree of the illustrative test** (note 743, 798, verifier 246–265). The finite fixture uses $r=1,d=1/16,K=16$. At this rate $\sigma_0<1/2$ gives $\eta<e^{-6}/2$ and $\rho<1/4$, forcing $K>16$. Label the fixture as envelope arithmetic with a toy degree or use admissible parameters. I checked the same signs with $p=1/4,\tau=1/2,\rho=1/48,\lambda'=1/2$. Then $\tilde p=3/16$, $D(\tau\Vert\tilde p)=\log(64/39)/2<1/2$, $\sigma_0=3/32$, $d=1/16<3/26$ and $K=\lceil256e^{512/15}\rceil$ gives $\log(2K)<42$.
6. **R6. Direction of two interval comparisons** (verifier 279–314). Lines 299 and 314 compare a lower bound for $\log U$ with a **lower** bound for the shell start. Use an upper bound for the shell start, e.g. $s_j(u_j+1)$. The actual comparisons pass. For the two fixtures the start is between 1,048,575 and 1,064,960, below $4096^2$ and $8192^2$. The midpoint lower edge has log at most $255\cdot4097<16{,}777{,}216$, below the shell end. Even using R5's larger degree, $768\cdot769+42<1{,}048{,}575$ and $2047\cdot32768>17{,}039{,}361$ certify the two misses. The gap endpoint 512 also misses below.
7. **R7. False-window control** (verifier 316–318, 1159). The positive path checks the two misses, but the negative branch calls `check(False, ...)`. In a separate in-memory mutation I removed both fixtures from the loop and still got the expected rejection. Make this rejection depend on a nonempty collection of computed counterexamples. The recorded count of 14 matching exceptions is accurate.

## Isolated replay

I ran CPython 3.13.13 on Windows 11 AMD64, with a fresh empty temporary working directory per invocation, absolute paths to the pinned inputs and raw byte capture. Both inputs matched their Git blobs before and after replay. The verifier has 56,888 bytes and 1,197 LF characters, SHA-256 `8f9f2c0c7d3d5466324a500427afd5c48a574c23079106554ed54e359bea7f6f`. The reference and all four successful outputs have 1,044 bytes and 11 LF characters, SHA-256 `e9edf2371a86cc97de0efaed4d77967322e1a302e732c4536801b810bd5685e5`. All have zero CR bytes.

| Command with absolute file paths abbreviated | Plain | With `--check expected.txt` | With altered reference |
| --- | --- | --- | --- |
| `python -I -B verify.py` | 0, exact, 16.70 s | 0, exact, 16.45 s | 1, mismatch |
| `python -I -B -O verify.py` | 0, exact, 16.45 s | 0, exact, 16.09 s | 1, mismatch |

All successes had empty stderr. Flipping the first reference byte by XOR 1 and separately passing an extra positional argument produced exit 1 and empty stdout in both modes. The final stderr lines were respectively `ValueError: transcript mismatch` and `ValueError: unexpected CLI arguments`.

An independent AST walk counted zero float or complex literals, float or complex names, `ast.Assert` and `ast.Div` nodes. Additional `/=`, imaginary-literal and complex-constructor injections were rejected. In separate in-memory traces of both modes I observed 297 completed modular lifts including repeats, the same transcript bytes and all 14 label-matched rejections. Four exercised the AST guard, nine exercised the rate, window, aliasing, single base, separation, bases 3 and 6, fixed observable and independence claims, and one exercised the CLI. R7 limits the diagnostic value of the window rejection.

The analytical conclusions have evidence level **Paper proof**. The **Finite certificate** covers the tested inputs only. It establishes no infinite limit, almost-sure statement or result for an individual constant.
