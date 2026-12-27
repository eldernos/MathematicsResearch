# Phase 93 · Adversarial recheck of A2 and A3

**REVISE · 1 Blocker, 3 Major, 4 Minor**

Theorem 4.1 survives unchanged. The repaired sparse example works, as do the concentration proof in Lemma 2.3(3) and the exponential-base estimate in Proposition 5.4(1). The blocker concerns a separate lower bound asserted in the §6 summary. It includes a regime where the same note proves almost-sure failure.

Base SHA and audited HEAD SHA were both `7eeb407eb073596225617a0e418a27652800a4a8` in a clean worktree. The review-only commit follows that HEAD. Line references are to [Resonance](../../notes/phase93/Resonance/README.md) and its [verifier](../../notes/phase93/Resonance/verify.py) at that revision. I rederived the disputed steps and compared them with [the prior review](A-review.md). This was a separate model recheck with the prior findings visible. **Cross-model review is not independent human peer review. Finite checks certify only their stated finite inputs.** The general proofs here are paper arguments. No Lean verification or external network lookup was performed.

## Findings at the audited HEAD

**B1 · A3, lines 538–539 and 670.** The lower bound in line 670 is false over the printed window. In the usual Vinogradov notation used in lines 530–533, $\log\log N\ll s_N$ means $\log\log N=O(s_N)$, where $s_N=N\epsilon_N^2$. Take $\epsilon_N=\tfrac12\sqrt{\log\log N/N}$ eventually. Then $s_N=\tfrac14\log\log N$ satisfies both displayed size restrictions. By Proposition 5.2(2), base two fails infinitely often almost surely. At each such length $B_x^*(N,\epsilon_N)=1$, so the asserted liminf is **zero**. Replace the lower endpoint in both summaries by $\log\log N=o(s_N)$ as required by [Shrinking, lines 10–19](../../notes/phase93/Frontier/Shrinking.md#L10-L19). Keep $c<1/\sqrt2$ in the line 83 LIL synopsis. The specific polynomial transition $s_N=c^2\log N$ with fixed $c>0$ is unaffected.

**M1 · A2, line 316.** The final sentence about independence on the multilinear tensor algebra lacks a base restriction and overstates the object. At $K=b=2$, $N=3$, the very product in verifier lines 479–509 has mean $9/32$ against the product of means $1/4$. For $b\ge K+1$, Lemma 2.3(1) gives factorization of expectations for products with one affine factor in $f(b^i x)$ per coordinate, extended linearly. That space need not be closed under multiplication. State this precise consequence separately from the valid all-base non-independence theorem.

**M2 · A2, §6 certificate scope, lines 309, 392, 535, 656–659.** The claimed coverage still exceeds the computation. For $(8,11)$ verifier lines 935–999 check the gap at all three lengths. The actual moment checks are as follows.

| $N$ | $m_N$ | Omitted covariance checked | Retained covariance checked |
| --- | --- | --- | --- |
| 2 | 1 | none | none |
| 3 | 2 | $\tilde p=1/2$ | $\tilde p=1/2,1/3$ |
| 4 | 2 | none | $\tilde p=1/2$ |

Either run all the named combinations or state the table's scope. Likewise the $N=2$ injectivity control runs only $b=2$ (lines 494–502), $(18,27)$ is a direct weighted identity (844–845) outside the eleven enumerated shells, and the lag loop runs only 1 through 8 (1029–1036) before substituting a geometric sum. The binomial grid verifies the algebraic formula and three finite ratios. Convergence, all-lag covariance and universal injectivity require their paper arguments. In §6 item 2 write the inequalities for the convolution **values** at $1/4,3/4$, and specify the endpoint degrees $2,4,8,16,24,36$.

**M3 · A2, verifier lines 570–571.** The claimed Robbins modal control needs $q_m^2\ge 2/(\pi N e^{1/3})$, with $q_m$ the modal probability. Dividing by `pi_hi * cap_n * e_third_hi` tests a **smaller** right-hand side. Use `pi_lo * cap_n * e_third_lo` as in the tail control. With just this substitution a temporary optimized copy passed, with only the source digest line changed. Independently $Nq_m^2>1/2$ in all three cases, sufficient since $\pi>3$ and $e^{1/3}>4/3$. The paper inequality and both tail checks survive. At $N=60$ lines 583–586 test $2\,\mathrm{pass}\le\mu_N$ and $\mu_N\ge e^{-\lambda'N}$, sufficient for separation. They do not test the intervening comparison $2\,\mathrm{pass}\le e^{-\lambda'N}$ in line 441. Treat $\lambda'=2/5$ as a standalone test exponent. With $\lambda=1/2$ the prescription in lines 199–206 would imply $\Delta=3/10$ and $\lambda_0\le3/10$, inconsistent with the fixture's $\lambda_0>0.3389$.

| Minor | Location | Local correction |
| --- | --- | --- |
| m1 | A2 line 315 | The example maps $(K,-1)$ to $b(K-b)$ and $(b-K,0)$ to its opposite. Use $(K-b,0)$. The ceiling/floor construction in line 318 already works. |
| m2 | A3 line 543 | Set $\epsilon_1=1/4$ explicitly since $1/\log 1$ is undefined. The sparse schedule tends to zero without monotonicity, as allowed by line 505. Use $\to$ in the headings. |
| m3 | A3 line 543 | The single cutoff $1/10$ suffices for collapse. To obtain the stated little-oh, repeat the summable estimate at $1/r$ for every positive integer $r$ and intersect. |
| m4 | A3 line 641 | $D_{10}^*(0.99\cdot2^{-10};2)=541/800$. The printed $6921/10240$ is incorrect. The largest gap is $8/10-99/800$ immediately after the eighth point. The verifier checks only $<9/10$, correctly. |

## Disposition of all prior A2 and A3 findings

The identifiers in the right column refer to the findings above. Counts are for distinct current issues.

| Prior item | Disposition | Evidence |
| --- | --- | --- |
| A2 Major 1 | Closed mathematically | Lines 304–309 use the full forbidden interval, the doubled-degree count and the correct ratio. See below for independent calculations and M2 for certificate scope. |
| A2 Major 2 | Partial, M2 | Live endpoint, CLI, asymmetric witness, all-relation and large-shell controls pass. The covariance coverage claim still fails. |
| A2 m1 | Proof closed, adjacent M1 | The maxima argument works even with harmonic cancellation. The last sentence of the statement needs qualification. |
| A2 m2 | Threshold closed, example m1 | At $N=2$ a single nonzero multiplier is injective. For $N\ge3$ the difference vector $(b,-1)$ is realizable iff $b\le2K$, and a zero row can occur for $b\le K$. |
| A2 m3 | Closed | Lines 172–187 give removable singularities, $E'(0)=1/4$, odd inverse $4\epsilon+16\epsilon^3/9+O(\epsilon^5)$, cubic coefficient $-8/135$ in $p_*$ and quartic $4/9$ in $I$. The bounds in line 162 ensure $t\to0$. |
| A2 m4 | Closed | Lines 373 and 420 agree. Bounding $\lvert j-i\rvert\log c$ by $i\log 2+\log K+2$ gives width $2\log 2/\lambda+2(\log K+2)/(\lambda N)$, with one added for counting integers. |
| A2 m5 | Partial, M3 | At $N=10,25,60$ the thresholds are $7,17,42$. Unique modes, elementary bound and both tail comparisons are genuine. The modal enclosure has the wrong direction. |
| A2 m6 | Closed | Line 217 has the right signs. On the fixed interval between $p$ and $1/2$ the sine denominator stays bounded away from zero and the numerator's squared sine averages to $1/2+O_p(1/K)$. |
| A3 Blocker | Collapse closed, m2–m3 | The independent increments give a strict violation infinitely often and frozen growth off the subsequence on the same full-measure event. |
| A3 Major 1 | Obstruction closed, m4 | Shifted prefix, geometric mass and absolute continuity pass. The illustrative unshifted value needs correction. |
| A3 Major 2 | Closed | Lines 521 and 535 correctly invoke inequality (3) for extreme discrepancy, including all small bases and all later lengths. |
| A3 Major 3 | Polynomial case closed, B1 in summary | Line 538 labels the upper side `Open` and gives only a method boundary. The lower side holds at fixed $c>0$ in that example. |
| A3 m1 | Closed | Line 526 uses $\kappa_N\ge8/\sqrt{\omega_N}$ to get $N\sigma_N\ge\sqrt{N\log N}/2$. |
| A3 m2 | Closed | Line 644 supplies a uniform majorant and an explicit summable estimate, checked below. |
| A3 m3 | Closed for the local reduction | Line 564 reflects the square root and matches each exterior Taylor quadratic through the second derivative with positive curvature. This agrees with [Sources](../../notes/phase93/Sources/README.md#L101) and [Images](../../notes/phase93/Images/Sources.md). The optional published input was not re-fetched. |

## Independent proof checks

**Sparse schedule and persistence.** Under Lebesgue measure the first-bit signs of successive iterates are independent, ignoring the null dyadic ambiguity. With $M_1=4$ and $M_k=M_{k-1}^2$, the half-open increment blocks are disjoint and $L_k/M_k=1-1/M_{k-1}\ge3/4$. Pairing signs gives second and fourth moments $L_k$ and $L_k+6\binom{L_k}{2}=3L_k^2-2L_k$. Paley–Zygmund on $\Delta_k^2$ at $9/16$ gives probability at least $(7/16)^2/3=49/768$ for modulus at least $3\sqrt{L_k}/4$. Its square threshold is at least $27M_k/64>9M_k/25$. Second Borel–Cantelli gives infinitely many strict exceedances of $3\sqrt{M_k}/5$. The earlier sum has variance $M_{k-1}$, so its exceptional probabilities at $1/r$ times $\sqrt{M_k}$ are bounded by $r^2/M_{k-1}$, summable for each $r$. First Borel–Cantelli gives the required negligible prefix after countable intersection.

Consequently $D_{M_k}\ge D_{M_k}^*\ge |S_{M_k}|/(2M_k)>1/(4\sqrt{M_k})$ infinitely often by testing $[0,1/2)$. Every moving tail contains a base-two failure, giving range 1 for every starting length. Apply Theorem 5.1 to the **background sequence** $\min(1/4,1/\log N)$ for $N\ge2$ with any admissible first value. Its $\omega_N$ diverges. Intersect its event with the preceding event. Outside the sparse set, freezing uses precisely this background tolerance at every later length, so $\log B_x^*\sim2N/(\log N)^2$. On the sparse set $s_{M_k}=1/16$.

For $s_N/\log\log N\to\infty$, choose $\alpha<1$ positive with $(1+\eta)^2\alpha<1$. Inequality (3) at every $M\ge N$ with $\log b\le2\alpha s_N$ bounds $D_M^2$ by $(1+\eta)^2(\alpha\epsilon_N^2+C_\eta\log\log N/(2N))<\epsilon_N^2$ eventually. This uses eventual decrease of $(\log\log M)/M$. For moving passage use $2\alpha\inf_{M\ge N}s_M$ and apply the instantaneous bound at each $M$. The infimum diverges, excluding collapse. This also checks the exact lower-side delegation in Theorem 5.1(2).

**Covariance and Theorem 4.1.** Put $p=\tilde p$, $a=\Pr(\mathrm{Bin}(N-1,p)\ge m_N)$ and $q=\Pr(\mathrm{Bin}(N-1,p)=m_N-1)$. In the retained product the two initial modes shift by at most $2K$. Separation therefore leaves only the two zero late vectors, giving integral $\int(a+q f)^2$ and mean $a+pq$. Subtraction gives $q^2\mathrm{Var}(f)$. The first Fourier coefficient of the inner trapezoid is nonzero since the trapezoid is a translate of a normalized convolution of boxes of lengths $p_{\rm original}-3\delta/2$ and $\delta/2$, both in $(0,1)$. Fejér smoothing preserves a nonzero first harmonic.

A single nonzero late row is a nonzero multiple of its base. For two rows the geometric tails and $2K<K(b^i+c^j)/(H-1)$ bound the leading mismatch by $2K(b^i+c^j)/(H-1)$. For $H\ge4K+2$ this forces opposite signs. The **interval-count argument** of Theorem 3.1(4) at degree $2K$ now gives at most $C_{2K}^*N^2$ partners per base, without requiring exact zero. These exceptional pairs cost at worst $-(a+pq)^2$ each in the variance lower bound.

Successive mass ratios decrease with the index. At each fixed offset from $m_N-1$ they tend to $\rho=(1-\tau)p/(\tau(1-p))<1$. A geometric majorant with any fixed ratio strictly between $\rho$ and 1 justifies summation. Thus $a/q\to\rho/(1-\rho)$ and $q/(a+pq)\to(\tau-p)/(p(1-p))=40/21$ at $(3/10,7/10)$. Direct integer binomial sums gave ratios truncated to seven decimals of 1.8823446, 1.8991194 and 1.9033489 at 101, 401 and 1601.

I independently propagated coefficients indexed by success count and integer orbit frequency, adding the trial's success spectrum to the next count and subtracting it from the unchanged count. Pairing opposite nonzero frequencies gave the following retained covariances. All corresponding omitted covariances were zero.

| Pair | $(N,m_N)$ | $p=1/2$ | $p=1/3$ |
| --- | --- | --- | --- |
| $(7,8)$ | $(2,1)$ | $0$ | $1/81$ |
| $(5,7)$ | $(2,1)$ | $5/128$ | $17/648$ |
| $(7,9)$ | $(4,2)$ | $37/2048$ | $8/729$ |
| $(8,11)$ | $(2,1)$ | $1/32$ | $2/81$ |
| $(8,11)$ | $(3,2)$ | $1/32$ | $8/729$ |
| $(8,11)$ | $(4,2)$ | $9/512$ | $8/729$ |

The first three gaps are 1, 2 and 2. The last pair has gap 3 at all three lengths. Theorem 4.1 (lines 426–495) uses only omitted trials, Lemmas 2.2, 2.3(1), 2.4 and the exact-zero count. The variance is at most $H_N C_K^*N^2\mu_N$ since each resonant product is bounded by $W_b$. The resulting failure bound $4C_K^*N^2e^{-\Delta N/3}$ is summable. Rational approximation from above and range dominance finish independently of the warning box and Lemma 2.3(3).

**Concentration in Lemma 2.3(3).** The positive translate $g$ has finitely many maxima by the degree-$2K$ polynomial root bound. For the neighborhood in line 318 put $a=\sup_{U^c}g<M$ and take $a<d<M$. The denominator is at least $d^m\,\mathrm{Leb}\{g>d\}$, with positive measure by continuity. The normalized contribution from outside $U$ is $O((a/d)^m)$, and inside it is at most the chosen tolerance. Independence would make the ratio equal to the strictly positive integral of $\phi(g)$, since the continuous nonconstant image cannot lie in a finite set. No particular low moment is needed.

**Proposition 5.4.** For (1), write $d=(\epsilon-\epsilon')/4$. Circular complementation preserves the half-open partition. Outward rounding loses less than $2/g\le2d$ and leaves $L<1-\epsilon'-2d$. The plateau and two half-width ramps have area $L+3\delta/2=L+d/2$. On the closed arc the complementary trapezoid vanishes within $\delta/2$, so the Fejér tail is below $d/4$ for the stated fixed $K$. Discarding $\lfloor\log N\rfloor$ terms costs at most $3d/4$ in the late average eventually. The resulting threshold $L+\epsilon'+d$ lies below 1 and exceeds the mean by $\epsilon'+d/2$. The Bernoulli chord bound and positive optimizing tilt therefore give rate greater than $I(\epsilon')>\gamma$.

All grid parameters are fixed. Every nonzero late frequency is a nonzero integer multiple of $b^{\lfloor\log N\rfloor}$ by lowest-digit divisibility. Fourier decay beats the coefficient norm $C_0^N$ uniformly for $b\ge e^{\eta_0 N}$. After summing over at most $g^2 e^{\lambda N}$ tests and dividing by $e^{-(\gamma-\lambda)N}$, the two terms are bounded by constants times $e^{-(I(\epsilon')-\gamma)N+O(\log N)}$ and $e^{O(N)-\sigma\eta_0 N\lfloor\log N\rfloor}$. Both tend to zero. This proves the exact eventual inequality.

For (2), the geometric mixture is absolutely continuous. Splitting the interval Fourier bound $\min(1,2^m/(\pi|\xi|))$ at $2^m=|\xi|$ gives decay of order at most $|\xi|^{-\gamma}$ for $0<\gamma<1$. For $x<2^{-(N+k)}$ all points lie below $2^{-k}$, so the star excess is at least $1-2^{-k}>\epsilon$. Components $m\ge N+k$ contribute mass $2^{-\gamma(N+k-1)}$. This excludes the proposed tail with $\lambda>\gamma\log 2$ while preserving the Lebesgue almost-sure lower bound by absolute continuity. The singular-image lower bound remains open.

## Isolated replay and coverage

Windows AMD64, Python 3.13.13. Each command ran with only a fresh copy of `verify.py` in its own empty temporary directory. I captured raw streams and compared stdout to the [frozen transcript](../../notes/phase93/Resonance/expected.txt) outside the directory. Both copies remained byte-identical to the source.

| Command | Exit | stdout | stderr |
| --- | --- | --- | --- |
| `python -I -B verify.py` | 0 | 805 bytes, LF only, exact match | empty |
| `python -I -B -O verify.py` | 0 | 805 bytes, LF only, exact match | empty |

- Source SHA-256 `b114ac4e5f1bca0d11aa4bf43dc033e34e4ef59c4f520955ee0c5a3c6d529b13`
- Both stdout streams and expected SHA-256 `0cf63f00748448945c2f9f1c386fc6f0c99d29d728b0ae90f5a160bd5c4f5672`
- Independent AST walk found zero float or complex literals or names and zero `assert` nodes. An in-memory instrumented run guarded 2,433,309 call, unary and binary results without encountering a float or complex result.
- Separate scratch runs all exited 1. Replacing the degree pair by `(99, 99)` at line 819 failed with `asymmetric (10,18) witness`. Passing `verify.py extra` failed before stdout with `unexpected CLI arguments`. Raising the negative leakage cap from $1/4$ to $3/4$ under `-O` triggered `accepted corruption` for `untapered Gibbs leakage`. The built-in CLI control calls `main(["extra"])` and all eleven controls require matching exception labels.
- Lines 309–352 use the signed difference of sine enclosures, positive Fejér weights divided by the harmonic index and sign-aware division by the $\pi$ bracket. Both endpoints are evaluated, with additional off-endpoint checks at degree 24. Lines 817–825 require the degree pair and the actual vectors $((-1,0,1),(-1,-3,0))$, giving $990-990=0$.
- Lines 636–680 retain all vectors per frequency and take every opposite-bucket product. Each relation gets a sign and primitive-tail check before any storage cutoff. The early exits at 705–709 concern only candidate membership. Lines 715–754 count each primitive interval by monotone searches since $v c^j\pm K\sum_{r<j}c^r$ increase for $c\ge2K+2$. The candidate count is tested against a rational **lower** bound for the ceiling, while the two large shells exceed a certified **upper** bound.

I independently counted ordered signed relations by Horner evaluation and summing squared frequency multiplicities, using symmetry under vector negation. Counts include diagonal pairs.

| $(K,N)$ | $H$ in order | Relations in order |
| --- | --- | --- |
| $(1,4)$ | 4, 6, 9 | 116, 176, 266 |
| $(2,3)$ | 6, 8, 11 | 212, 296, 404 |
| $(3,3)$ | 8, 10 | 604, 720 |
| $(3,4)$ | 10 | 4,160 |
| $(1,3)$ | 400 | 4,796 |
| $(2,2)$ | 1,200 | 4,800 |

Total **16,550**. Both large shells test the ceiling non-vacuously since $279<400$ and $16(31+30\log2)<1200$. The latter shell has only diagonal relations. These finite counts agree with §6 item 5. The outstanding certificate issues are M2 and M3.
