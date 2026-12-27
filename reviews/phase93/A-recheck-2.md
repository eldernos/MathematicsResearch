# Phase 93 · Final recheck of A2 and A3

**REVISE · 0 Blockers, 1 Major, 1 Minor**

Six of the [eight findings](A-recheck.md) close. M3 retains a one-sided enclosure error in the finite certificate. The numerical inequality is true and passes a stronger check. M1 has one remaining wording error about the conditional trials. Neither affects the paper proof of Theorem 4.1.

| Revision | SHA |
| --- | --- |
| Base | `d26c77b7c4b1bf09c1c3e2616f3198d6dbaf9970` |
| Audited HEAD | `d26c77b7c4b1bf09c1c3e2616f3198d6dbaf9970` |

The worktree was clean at the audited HEAD. This review-only commit follows it. I checked the [note](../../notes/phase93/Resonance/README.md) and [verifier](../../notes/phase93/Resonance/verify.py) offline with the prior findings visible. Line numbers below refer to that revision. **Finite checks certify only their stated finite inputs. Cross-model review is not independent human peer review.** The general arguments are paper proofs. This targeted recheck included no Lean build or external source review.

## Disposition

| ID | Result | Evidence |
| --- | --- | --- |
| B1 | Closed | Note 538–539 and 670 require $\log\log N=o(s_N)$ with $s_N=N\epsilon_N^2=O(\log N)$ in the polynomial window. This matches [Shrinking, lines 10–19](../../notes/phase93/Frontier/Shrinking.md#L10-L19) and excludes $s_N=\tfrac14\log\log N$. Lines 83 and 539 retain $c<1/\sqrt2$ for LIL collapse. The upper side remains open. |
| M1 | Partial · Minor | Note 314–316 correctly restricts expectation factorization and records the small-base failure. The last clause misapplies the restriction to the representation itself. |
| M2 | Closed | Verifier 939–972 reaches six omitted and six retained covariance checks. Note 309, 392, 535 and 655–659 now distinguish the tested inputs from the paper arguments. The separate enclosure issue in item 4 is counted only under M3. |
| M3 | Partial · Major | Verifier 570 and 579 use lower denominator bounds. Lines 584–590 contain all three requested comparisons, but the middle one does not certify the middle inequality claimed at note 657. |
| m1 | Closed | Note 315 gives $(K-b,0,\dots,0)$. Its frequency $b(K-b)=Kb-b^2$ matches that of $(K,-1,0,\dots,0)$ and $-K\le K-b<0$ in the stated range. |
| m2 | Closed | Note 83 and 503 use $\epsilon_N\to0$. Lines 505 and 543 allow a nonmonotone schedule, set $\epsilon_1=1/4$ and start the logarithmic background at $M=2$. |
| m3 | Closed | At note 543 the exceptional probabilities are at most $r^2/M_{k-1}$, summable for each integer $r\ge1$. Intersecting the resulting countably many full-measure events gives the claimed little-oh. |
| m4 | Closed | At note 641 the maximum positive gap is $8/10-99/800=541/800$ immediately after point eight. The opposite one-sided maximum is $99/102400$. Verifier 1057–1059 only tests the stated bound below $9/10$. |

## Remaining corrections

**M3 · Major · [Verifier 585–589](../../notes/phase93/Resonance/verify.py#L585-L589), [§6 item 4](../../notes/phase93/Resonance/README.md#L657).** At $N=60$, $\lambda'=2/5$ is correctly labelled a standalone test exponent. Write $[L,U]$ for the returned bracket of $e^{-24}$ and $P$ for the upper bound on $e^{-59}$. The code checks `mu_n >= exp_lamp_hi`, `2 * pass_hi <= exp_lamp_hi` and `2 * pass_hi <= mu_n` exactly as requested. The first and third suffice for their claims. The middle test gives $2P\le U$ while $e^{-24}\le U$ as well. Two quantities below the same upper bound need not be ordered. This leaves a gap in the advertised finite certificate even though the separation needed in the proof holds.

Keep both endpoints on line 585 as `exp_lamp_lo, exp_lamp_hi` and use `2 * pass_hi <= exp_lamp_lo` for the middle test. I ran that change in memory with optimization enabled. The binomial checks passed. Exact rational comparisons gave

~~~math
2P < 10^{-25} < 3\cdot10^{-11} < L < U < 4\cdot10^{-11} < \mu_{60}.
~~~

The modal repair is sound. Dividing by `pi_lo * cap_n * e_third_lo` increases the required lower bound on the squared modal mass. I also obtained $Nq_m^2>1/2$ directly at $(N,m)=(10,7),(25,17),(60,42)$.

**M1 · Minor · [Lemma 2.3(3), line 316](../../notes/phase93/Resonance/README.md#L316).** For $b\ge K+1$, reducing at the lowest nonzero digit would force a nonzero multiple of $b$ of magnitude at most $K$. Thus only the zero vector contributes to the integral of a product with one affine factor per coordinate. This extends linearly, with no closure under multiplication. At $K=b=2$, $N=3$, the two extra opposite frequency matches add $2(1/8)^2$ to $1/4$, giving $9/32$.

The final clause says the auxiliary-trial representation itself requires $b\ge K+1$. [Lines 259–266](../../notes/phase93/Resonance/README.md#L259-L266) define it conditionally for every base, including the very example above. Deleting the clause after the closing parenthesis would suffice. The restriction belongs to the uniform guarantee that the average equals the binomial tail.

## Independent coverage checks

I traced lines 960 and 969 on the ordinary path and independently accumulated Fourier coefficients by success count and integer frequency. At each trial I added the success contribution to the next count and subtracted it from the unchanged count. Pairing opposite nonzero frequencies yields the covariance. Each length had minimum mixed gap 3.

| $(N,m_N)$ | Omitted, $p=1/2$ | Omitted, $p=1/3$ | Retained, $p=1/2$ | Retained, $p=1/3$ |
| --- | --- | --- | --- | --- |
| $(2,1)$ | 0 | 0 | $1/32$ | $2/81$ |
| $(3,2)$ | 0 | 0 | $1/32$ | $8/729$ |
| $(4,2)$ | 0 | 0 | $9/512$ | $8/729$ |

The new loop compares covariances directly. It drops the old separate marginal checks at $(3,2,1/2)$. I traced both omitted means to $1/4$ and both retained means to $1/2$. The claimed covariance coverage holds. I also reproduced the retained boundary values $0$, $5/128$ and $37/2048$ for $(7,8),(5,7),(7,9)$ at the stated half-density inputs and $65/5832$ for $(5,7)$ at $(3,2,1/3)$.

- **§6 items 1–3.** Lines 171–231 check the rational comparisons and truncated series coefficients. Lines 323–352 evaluate both untapered endpoints for $K\in\{2,4,8,16,24,36\}$ at all three widths. For width $1/2$ the degree-24 convolution values exceed $9/10$ at $1/4$ and fall below $1/10$ at $3/4$. Lines 494–502 test $N=2$ injectivity at $b=2$ only. The all-base statement follows from the single multiplier.
- **Items 4–5.** Lines 594–634 test 15 rational pairs and finite ratios. Direct binomial sums gave ratios truncated to eight decimal places of 1.88234469, 1.89911944 and 1.90334897 at $N=101,401,1601$. The last is within $1/500$ of $40/21$. Convergence uses the paper proof. Summing products of opposite frequency multiplicities independently gave 16,550 ordered relations over nine small and two large shells. Lines 848–849 check $18^3=8\cdot27^2$ separately outside those shells.
- **Items 6–7.** Lines 1044–1052 enumerate lags 1 through 8 and substitute a geometric sum giving $14/27$. The extension to all lags uses the paper recurrence. The eleven rejection checks require matching exception labels. In optimized in-memory tests a wrong degree pair failed the asymmetric witness check and a relaxed leakage cap made the negative control fail. An extra CLI argument exited 1 with empty stdout.

## Isolated replay

Windows AMD64, Python 3.13.13. Each run started in a separate empty temporary directory containing only a byte-identical copy of `verify.py`. Each copy was unchanged afterward, with no extra files. Both raw outputs matched [expected.txt](../../notes/phase93/Resonance/expected.txt) byte for byte.

| Command | Exit | stdout | stderr |
| --- | --- | --- | --- |
| `python -I -B verify.py` | 0 | 805 bytes, 7 LF, 0 CR | empty |
| `python -I -B -O verify.py` | 0 | 805 bytes, 7 LF, 0 CR | empty |

- Source SHA-256 `56866a4c8029ede7765ef3bb9d1da4cf9362efae92c47a8c39812a32ab11482c`
- Both stdout streams and frozen transcript SHA-256 `02ac995eb11298f6c2b82bff7d15cb5ab4039fcc9a9aa121a66587d80dcdfa35`
- An independent AST walk found zero float or complex literals or names and zero `assert` nodes. A separate instrumented run examined 2,531,929 call, unary and binary results and observed no float or complex values.
