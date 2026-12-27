# Phase 93 Package F · Adversarial recheck

**ACCEPT WITH MINOR NOTES** · **0 Blocker, 0 Major, 2 Minor**

The two major repairs pass. For the stated fair random-cut limits, Theorem 3.4 still gives at least $2r-26$ bits for the pair $(3,1),(5,1)$ at every $r\ge4$. Corollary 3.5 retains its fair-input consequences at **Paper proof** level. The biased examples obstruct two separate stationary equations. Full entropy for the actual biased dynamics remains **Open**.

Base SHA and audited HEAD SHA were both `31aee633c9fdaeb996650a0d0db442510bcbfa01` in a clean Windows worktree. I compared the [proof](../../notes/phase93/Coupled/README.md) with `34afac8bdacda8e45d3f0e703d6436583d6d5457`, the revision in the [first review](F-review.md). Line numbers below refer to the repaired revision. The review-only commit follows the audited HEAD.

## Disposition

| Prior item | Result | Recheck |
| --- | --- | --- |
| M1 | Closed | Lines 112–114, 143–185 distinguish balance, uniform height, the stronger aggregate bound and statewise escape. The general violation is detailed below. |
| M2 | Closed | Lines 59, 367–391 fix both slopes at each site, including the two mixture rows. The intercepts remain free across blocks. |
| m1 | Closed | Line 75 separates the nonzero axes, which force $\widehat p=0$, from the nonzero anti-diagonal, which forces $\widehat q_1=0$. Off these sets the coefficients differ by $(1-\omega_1)(1-\omega_2)$ up to sign. |
| m2 | Closed | Lines 158–177 define $P,Y$ and give strict approach to $1/12$ from above at the first scale and decay to zero at the second. |
| m3 | Minor note 1 | Line 191 fixes the zero set and the escape probability. The replacement comparison across the strip fails pointwise. |
| m4 | Closed | Line 241 includes $(\beta,h)=(0,0)$. Both endpoint inequalities at $h=0$ force $\beta=0$. |
| m5 | Closed | Lines 227, 268, 294, 330 separate the local box hypotheses from the large-period choice. |
| m6 | Minor note 2 | Line 397 corrects the drift formula and labels decorrelation a research direction. Line 395 still overstates necessity. |
| m7 | Closed | Raw LF output passes both Windows replays. |
| m8 | Closed | The ceiling, tested grids, collision comparisons, theorem reference, negative controls, box range and digest now agree with the implementation. |

## One-step constraints and escape

The example at line 112 has constant $q_1$ and $x$-independent $q_0$, so both sides of (78) vanish. Conditional on the mixture label the entropies are $\log_2 M$ and $2\log_2 M$. Retaining the label gives the upper bound $(1+t)\log_2 M+h_2(t)$. Take $t=1/12$ or any fixed $0<t<1/2$ for the contradiction. Both physical coordinates are uniform.

Balance forces $\pi_1=p_1/M$ by cyclic harmonicity. Under $\Pr(Z=z)\le C/M$, line 143 therefore bounds every atom by $CK/M^2+2p_1/(KM)$. This gives the required coefficient $3/2$ even at $C=1$ with no lower bound on $p_1$. The stronger inequality $\Pr(Z=z)\le12p_1/M$ itself implies $p_1\ge1/12$ by summation.

Writing $v_+=\max(v,0)$, I get

```math
P(y)/s=M-L+M\big((L-1-y)_++(y+L-M)_+\big).
```

Subtracting $U$ gives nonnegative $V$ with minimum zero at $L-1$. Its cyclic first difference is $U(y+L-1)+U(y-L)-2U(y)$. The profile sums to one. The shear gives independent $Y,Z$ with uniform $Z$, and the axes give uniform physical marginals even for noninvertible $L$. The mass outside the strip is exactly $(M-2L+2)s(M-L)$.

- For $L=\lfloor\sqrt{M\log_2 M}\rfloor$, the outside mass and $p_1$ are $O(1/\log M)$. Entropy inside is at most $\log_2(2L-2)$. Adding the label and $\log_2 M$ gives $3r/2+O(\log r)$, sharp in leading coefficient for uniform $Z$.
- For $L=\lfloor\sqrt{5M}\rfloor$, $(L-1)^2<5(M-1)$ gives $p_1>1/12$ for every even $M\ge16$. The outside mass is $1/6+O(M^{-1/2})$, so the coefficient is at most $1+(5/6)/2+1/6=19/12$. No optimality for this class follows.

**Minor note 1 · Lines 179–191.** The displayed numerical witness is correct but $L=16$ at $M=64$ is neither prescribed scale. The same point works uniformly. Since the starting site is a function of the state, conditioning the escape bound on it is legitimate. Until first disagreement the height stays fixed and the column advances by at most one per step. Stationarity bounds the first-hit mass by the six terms in line 182. At $y=M-3$, in units of $s/M$, these give

```math
\frac{p(x,z)}{4s/M}=\frac{M(L-2)-L}{4}\ge22>8=3\cdot2+2\cdot1+1\cdot0
```

for both choices since $M\ge16$ and $L\ge8$. At $(64,16,61)$ the left side is $220$ and $p_1=7/64$. Thus neither family can come from these fair cut limits. This calculation would also replace line 191's claim that $q_1/p\asymp1/L$ across $I_L$. At $y=L-2$ the ratio is $(M-L+1)/(2M-L)\to1/2$, whereas at $y=M-2$ it is $1/[M(L-1)-L]$. Both points have positive $q_1$. The error affects the explanation only.

## Biased witnesses

Since both multipliers square to one modulo eight and $M$ is even, $x$ and $x-z$ determine the two exponent parities. Multiplying by the fixed initial units gives exactly $(m_{\infty,1}3^x,m_{\infty,2}5^{x-z})\bmod8$. Both intercept choices use this same pair, including at zero and the antipode. A jump $(i,i-j)$ advances the exponents by $(i,j)$, preserving compatibility. There is zero slope mixing. No consistency of successive intercept residues is imposed.

I independently iterated $n\mapsto n/2$ for even $n$ and $n\mapsto(an+1)/2$ for odd $n$ three times from $n=C+mw$ for low-first integers $0\le w<8$. For both intercept pairs and all 16 odd slope pairs I multiplied the three factors $1+(-1)^{w_i}t$ and summed against the difference of odd counts. This equals $8\mathbb E[\Delta Z]$. All constant terms vanished. For the negative witness the maximum linear coefficient was $-6$ and the maximum of $a_1+(a_2)_++(a_3)_+$ was $-4$. For the positive witness the minimum linear coefficient was $6$ and both higher coefficients were nonnegative. Factoring out $t$ proves the two stated bounds on the entire interval $0<t<1$.

At $\alpha=1/3$ I weighted each word by $2^{3-|w|}/27$, with $|w|$ its Hamming weight.

| $\lambda$ | Maximum of $\mathbb E[\lambda^{\Delta Z}]$ at intercepts $(0,1)$ | Maximum of $\mathbb E[\lambda^{-\Delta Z}]$ at $(7,0)$ |
| --- | --- | --- |
| $6/5$ | $9992/10125$ | $178931/182250$ |
| $5/4$ | $3599/3600$ | $17939/18000$ |
| Maximizing slopes in both rows | $(7,7)$ | $(1,5)$ |

For fixed bias the finite family of signed moment derivatives is strictly negative at zero, giving a common contraction. At distance at least three away from zero, folding past the antipode only decreases the unfolded distance. At the antipode a nonzero jump of size at most three reduces distance for every even $M\ge4$, with probability at least $\alpha^3$. The local error $e^{3\theta_*}$ covers crossings near zero. Integrating the drift with the smaller contraction gap and comparing with normalized $e^{-\theta_*\|z\|_M}$ gives $H(Z)=O_\alpha(1)$.

Averaging a finite stationary law over even shifts preserves stationarity. Both physical marginals inherit period two and therefore have maximum at most $2/M$. Each entropy is at least $\log_2 M-1$. The bijective shear gives joint entropy at most $\log_2 M+H(Z)$. The conversion to $r$ uses $M=2^{r-2}$.

**Minor note 2 · Lines 355, 395–397.** Theorem 4.1 excludes deduction from either specified equation separately. It does not establish that every proof must use multi-step carry dynamics. Simultaneous balance with a shared conditional law, or additional constraints beyond the individual relaxations, are untested. Restrict the necessity claim to needing information beyond the respective relaxation. The drift at fixed independent bias is $t$ times the conditional parity mass difference $10$ minus $01$. Moving mass between $00$ and $11$ is invisible. For sufficiently large $M$ the proposed mixed bias lies in the admissible interval and gives geometric length $O(\log M)$, so vanishing drift alone is insufficient.

For the one-step example, the neighboring fluxes $\pi(z)p_+(z)$ and $\pi(z+1)p_-(z+1)$ agree even at the half-weight endpoints. Reflection gives conditional fairness and the geometric normalization gives $\pi(0)=64/255$ at $(\alpha,M)=(1/3,16)$.

For the three-step example I solved the **full 256-state system** in physical coordinates at the same parameters and standard start. I used integer transition weights with row sum 54, integer elimination and rational back substitution. All masses were positive, summed to one and satisfied all 256 incoming equations. I checked slope updates, even-shift invariance and both marginal caps. After summing by column parity and height, the verifier's serialization gave SHA-256 `3753c11e52c75ad730107784747891e768947cd4276bef7779b0faca7436ebd7`. The floors of a million times the masses at height zero, the antipode and distance at most two were respectively 127383, 18490 and 618851. The two marginal maxima gave 63082 and 65179. Even heights had mass between 0.552162 and 0.552163. Both assigned intercept pairs force disagreement at the first bit, so one-step stationarity with those assignments would require exactly half the mass on even heights. This directly distinguishes the two models.

## Fair proof regression check

Relative to the first review pin, lines 278–293, 295–329 and 332–350 are byte-identical. Only the threshold passages at 294 and 330 changed within Theorem 3.4. Its statement, stationary pairing and Corollary 3.5 are intact.

For $M\ge1$ the probability of advancing throughout a block of $M$ steps is at least $(1-2^{-k_*})^M$, enough for finite exit time. At $L=2k_*$ the lower entry height is still at most $z_0-1$, with the reflected upper bound on the opposite face. The cone area and the slice and slope bounds give the same ABP constant. Averaging over columns counts each left column $k_*$ times and the two horizontal faces contribute $2k_*$ rows with the hitting factor $(2k_*-1)/L$. Summing strips by Cauchy–Schwarz and taking $f=p$ gives, for $k_*=3$,

```math
M\|p\|_2\le\sqrt{96/7}\left(108L/\sqrt M+360\sqrt M/L\right)<2048.
```

Here $r\ge10$ gives $M\ge256>144$ and $L/\sqrt M\in\{\sqrt2,2\}$. For $4\le r\le9$ use $\|p\|_2\le1\le2048/M$ and $H_2\ge0\ge2r-26$ directly. The [Phase 92 bridge](../../notes/phase92/Partners/README.md) still applies to all three fair sampling directions with predetermined independent starts. The entropy bound supplies its premise, first-bit flips preserve fair input, and past-conditioning preserves the fair law for the concentration step. Neither obstruction enters this implication.

## Windows replay and finite audit

On Windows 11 AMD64 with CPython 3.13.13, I compared [verify.py](../../notes/phase93/Coupled/verify.py) and [expected.txt](../../notes/phase93/Coupled/expected.txt) with the pinned Git blobs. I copied only the verifier into each of two fresh temporary directories and captured binary pipes with a 90-second timeout. No other files appeared. The 35,422-byte source retained SHA-256 `df01dfb84ce72266b28cd7989418190fc5f13df41b5778398ad3414ed0f4369e`.

| Command | Exit | Seconds | stderr bytes | stdout bytes | LF / CR | Match |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `python -I -B verify.py` | 0 | 1.12 | 0 | 1,682 | 12 / 0 | Exact |
| `python -I -B -O verify.py` | 0 | 1.18 | 0 | 1,682 | 12 / 0 | Exact |

Both streams and the reference had SHA-256 `76913fc238ba4342619fe302e16d9d515437e6e7d88dd9e24012427f744ccd5b`. The AST had zero assertions, zero float or complex literals and zero references to either constructor. A separate in-memory instrumented run returned the same bytes. All 34,948 true divisions across 18 sites returned fractions. The 709 powers returned 702 fractions and seven integers.

I checked the exact ceiling and 5,440-point range, the three direct grids through $M=64$, the reduced recurrence at 256, the strict collision increase and the rejection paths in Checks 1–5. Independently, I checked 8,107 profiles for every even $16\le M\le256$ and $2\le L\le M/2$ for normalization, nonnegativity, recurrence and outside mass. For the $(8,6)$ box I solved in decreasing column and increasing height order, dividing out self-loops. All 96 residuals, nonnegativity, the squared ABP bound and both face inequalities passed. Hashing all 96 potentials and three maxima reproduced the prefix `93d3e4f98bd58ffa`.

Finite checks certify only their stated finite inputs. The infinite conclusions rely on the paper arguments. This was an independent agent recheck informed by the prior review. Cross-model review is not independent human peer review.
