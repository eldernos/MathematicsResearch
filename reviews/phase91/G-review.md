# Phase 91 G · Independent mathematical and verifier review

**REVISE** — 2 blockers, 4 major findings, 2 minor findings.

I audited [Package G](../../notes/phase91/Logs/README.md) at `6d69c273eab327605db90d81cecd7b3a034e1321` on a clean checkout. The fixed-label rank reduction, finite examples, positive-measure overlap and balanced truncated-mean loss survive scrutiny. The proposed universal retirement of the two methods does not follow. In particular, the mixed score cutoff fails a volume check, and the proposed cost-free dimension regression admits a counterexample. **BC-09 remains Open.** Cross-model review is not independent human peer review.

Line references below refer to that revision of the note and [verifier](../../notes/phase91/Logs/verify.py). I compared [dispatch G](../../docs/phase91-dispatch.md#g--two-unresolved-inputs-for-the-actual-logarithm), [Phase 90](../../notes/phase90/Logarithms/README.md), its [repair review](../phase90/C-recheck.md), [History D2](../../notes/phase89/History/README.md#d2--one-minor-at-several-qualities), [CrossBase F3](../../notes/phase89/CrossBase/README.md#mixed-tuple-obstruction) and [Interpolation §§2–4](../../notes/phase88/Interpolation/README.md#4-optimizing-the-weighted-average).

| Sub-claim | Verdict | Decisive check |
| --- | --- | --- |
| G1 Thm 2.1 | ACCEPT WITH MINOR NOTES | Unitriangular over the rationals. Fixed-set rank is invariant for nonzero parameters. |
| G1 Thm 2.2 & Prop 2.3 | REVISE | Finite separations and determinant identities pass. Mixed cutoff, containment and asymptotic closure fail. |
| G2 Thm 3.1 Multi-Window Overlap | REVISE | Signed coupling and measure bound pass. The stated residue conclusion needs a further argument. |
| G2 Thm 3.2 Beta Valuation Regression | REVISE | Identity and balanced loss pass for the relaxed selection. Part 3 needs balance and the dimension inference fails as stated. |
| Scope & Controls | REVISE | Correct onset distinctions and open benchmark. Correct the discrepancy limit and withdraw the claims of impossibility. |
| Code & Replay | ACCEPT WITH MINOR NOTES | All 12 runs passed. One advertised matching check is absent. |

## Findings

### Blocker 1 — Mixed score normalization and forced labels (lines 109–126)

Write $z=\lim \tau_H/H$. Counting labels and equating the leading volume to the row volume gives

~~~math
\frac{z^{m+1}}{\lambda\prod_i\nu_i}=\frac{K\theta^m}{v_0},
\qquad z=g y_0,\qquad
y_0^{m+1}=\frac{\lambda K\theta^m}{v_0 g}.
~~~

Line 109 divides by $g^m$ in the last equation. Its cutoff supplies only $g^{1-m}$ times the required volume. Even homogeneous qualities must recover Phase 88's single power of $\nu$. The identity on line 116 also requires this correction. At finite $H$ a cutoff through a tie needs a rule selecting exactly $M$ labels.

There is a second problem even with the corrected normalization. Containing the forced $j=0$ labels requires $z\ge\theta\max_i\nu_i$ and $z\ge\lambda/v_0$ in the limit. The column cap $w\cdot b\le H$ throughout the low simplex requires $z\le\min_i\nu_i$. In the actual Phase 88 §3 family with History D2's balanced $1+(1\pm 1/20)/d$ qualities, write $t=1/(100d)$. Then $g=1+100t+O(t^2)$, $\theta=1-2t+O(t^2)$ and $y_0=(\lambda\rho/(g w_0))^{1/(m+1)}=1-t+O(t^2)$ since $w_0=(1-t+t^2)^{-m}$ and $\rho=1/2$. Hence

~~~math
\theta\nu_{\max}=1+103t+O(t^2)>z=1+99t+O(t^2)>\nu_{\min}=1+95t .
~~~

For large fixed admissible $d$ and then large $H$, axis labels near the heavy-quality jet intercept are missing. Axis labels near the light-quality score intercept have zero $B$ rows. Thus the literal lowest set fails both rank tests in this family. This does not quantify the replacement cost.

The claimed margin at line 126 also fails under the printed definition. Take $m=10$, homogeneous $\nu=3/2$, $\theta=9/10$, $K=40$, $v_0=1$, $w_0=1/100$. Then $\rho<1$ and $\lambda K/v_0<\theta\nu^{10}$, so the printed $y_0<\theta$. Yet after subtracting the row offset the stated relaxed score gives $a_*-1+40\lambda/12>0$ even at $a_*=0$. With corrected normalization the homogeneous $y_0\le\theta$ test gives $\lambda K/v_0\le\nu\theta$. Use a weak inequality at that step.

### Blocker 2 — Cost-free dimension inference (lines 258, 291–295)

The Beta means minimize separately over all labels, with $K$ copies for the centre index, equivalently $M/K$ per centre asymptotically. Without copies the printed $M$-subset of the displayed simplex has fraction $\rho$, not $\rho/K$. The relaxed minima give lower bounds on surviving minima after the row offsets. An upper bound on those relaxed numbers cannot upper-bound actual surviving valuations. This is precisely the distinction retained in Phase 90 §4.

Even in the relaxed test, dropping both right-hand costs of Phase 88 (*) removes the argument forcing $v_0>2$ and then $v_0\gg\min(m,d^2)$. For even $m=d\to\infty$ take $K=w_0=2$, $\rho=\theta=1/2$, $v_0=8\,2^{-m}$ and $\nu=1+1/d$. These satisfy the volume relation, allow arbitrarily separated positive weights and give fixed $q_*=1/4$. Each balanced Beta variable tends in mean square to $1/2$, so conditioning on a set of probability $1/4$ still gives mean tending to $1/2$ by Cauchy–Schwarz. The homogeneous $y_0=(\lambda\rho/(\nu w_0))^{1/(m+1)}$ tends to 1. Consequently

~~~math
a_{2,*}+a_{3,*}+\nu y_0-1-\nu\theta m/(m+2)\longrightarrow 1/2>0 .
~~~

This passes the stated cost-free inequality at $m=d$. It makes no claim of success with the original denominator allowance. Even with parameter restrictions, the Phase 88 headroom estimate already uses $a_*\le x_0$. A loss measured from 1 cannot simply be subtracted again from that estimate. State and prove a comparison with the full remaining score under explicit hypotheses or retain only the balanced relaxed loss.

### Major 1 — Finite separation does not close History D2 (lines 101–131, 289–295)

The difference powers vanish by the minimum local weight, assuming $w_i/\theta\ge v_0$ for $U_i-V$. Separation pushes a high-weight term of each difference power out of the low set. This excludes those individual supported relations only. The product argument needs both the $b_i$ intercepts and $z/\lambda<K/v_0$. Even in the homogeneous case the latter requires $y_0>\theta$, absent from line 113. When $y_0<\theta$, the low set reaches beyond $KH/v_0$ on the $V$ axis and misses forced $b$ labels. Also $U(U-1)$ in the example ceases to lie in the ideal as soon as $H>25$ because the first $U$ derivative is then tested. At $H=25$ the relation reduces high powers to lower ones. It does not exclude a high power from every basis. A growing-degree family and a count of independent relations are needed for asymptotic cost.

For fixed $b$ the column cap grows quadratically, but this gives no simultaneous rank conclusion for growing collections of $b$. The Hermite family proves full $A$ rank, and the shifted binomial identity proves a local determinant. Neither supplies a cheap common basis at separated parameters. The $H=9$ example has successive ratios 2, far below History D2's separation requirement. Three tested relations and two finite mixed scores cannot establish the universal negative assertion on line 290. The reduction treats zero tails. Any transfer to the original minor must account for the omitted Taylor terms or justify an exact full-row change preserving the determinant and the required estimates.

### Major 2 — Integer matching is incomplete (line 129)

The lower order condition is correct. The coefficient in Phase 88 §2 also needs $s-l\le\sum_i(T_i-1)(b_i-\beta_i)$, in particular $l=s$ for $b=\beta$. The continuum dilation has Jacobian one and the proposed first moment, but $l\le s$ omits the charge $|b|-|\beta|$. At $s=0$ every row forces $(b,l)=(\beta,0)$, whereas the dilation moves every nonzero $\beta$. More generally it fails whenever $(1-\gamma^{-m})s<(\gamma-1)|\beta|$. For fixed weights this region persists as $H$ grows. No distinct integral reassignment of these rows together with the other rows, rounding near the column cap, or uniform cost comparison with the dimension margin is supplied. Phase 90's two-constraint Hall argument does not impose these constraints. Retain the necessary incidence condition and leave the matching cost open.

### Major 3 — Residue quantifiers and overlap scope (lines 165–224, 284)

The integral proves the stated positive measure for the specified gaps. It does not by itself give the exact residue range or variation claimed in line 182. In the initial cell near zero both numerators can vanish, even for irrational points. With floors, $q\,3^{-\lfloor\alpha n\rfloor}$ can exceed $q^{1-\alpha}$, and similarly the binary contribution has a rounding factor. To justify the existential claim, give a separate restriction of the boxes controlling both magnitude and separation of residues, with its own positive-measure estimate. The assertion is existential, so the zero cell alone does not refute it.

The witness at $\alpha=1/4$ is a separate finite example. Its end scale $59>2\cdot15$ and $(5/4)^4>2$ place it outside Theorem 3.1. It shares a prefix with $\ln 2$. The theorem allows a different real for every finite configuration. [GF-642](../../notes/phase89/CrossBase/README.md) gives a single computable irrational in each open interval at infinitely many stages. Neither the stronger quantifiers nor the phrase “no multi-window compatibility loss” follow from the finite existence result.

### Major 4 — Large deviations require balanced mixing (lines 252–258, 271)

Part 3 uses $p=t=m/2$ throughout its proof. State that restriction explicitly. For $m=4,p=1,t=3,q_*=10^{-12}$, the ternary $\mathrm{Beta}(3,3)$ CDF at $10^{-5}$ is at most $10(10^{-5})^3<q_*$. Thus $u_{3,*}>10^{-5}$ alone exceeds the proposed upper bound $1-\sqrt{1-\sqrt6\,10^{-6}}<3\cdot10^{-6}$. In the balanced case the central-term proof gives a one-sided bound. The expansion at $x_0=1-t_0$ requires $\log(m+2)/m=o(t_0)$ for the displayed leading term and a matching reverse estimate to claim equality for the deficit.

### Minor 1 — Local proof and control corrections

* Line 46 should give $\limsup D_N=1$ for GF-634. The [stationary-law control](../../notes/phase89/Sparse/Backgrounds.md#one-orbit-with-every-stationary-law-as-a-subsequential-limit) also has a subsequence tending to zero. The limit set is $[0,1]$.
* The row change in 2.1 is rational unitriangular, with $C_{2,1}=-1/2$. It has determinant one without preserving the integer lattice. Decreasing both degree orders in 2.3 gives block **lower** triangular form. Neither point changes the absolute determinant.
* In lines 196–200 use the actual $p=4km_k\ge4$ and integral $p/\varepsilon$ in the application. The displayed tail comparison is not valid uniformly from $p=2$. Line 219 loses a factor $1/4$ in an equality. Replacing that equality by an upper bound suffices.
* In line 262 the half-point CDF is $1/2+\binom{2k+1}{k}2^{-(2k+1)}$ by symmetry. The extra factor $1/2$ on the correction is erroneous. At $k=1$ the value is $7/8$. The required strict inequality survives.

### Minor 2 — Verifier coverage (lines 375–377, 408–445, 545–581 of verify.py)

The first separation appears only in comments. The Hungarian call tests the 24-row equality instead. For the stated 48-row example, taking homogeneous $21/20$ and $\lambda=347/1000$, I obtained maximum total $b$ degree 3 among the cheapest 48 even allowing cutoff ties. The $j=0$ row at $\beta=(4,0),r=0$ forces degree 4. Add that check with explicit costs. The greedy routine should check that it actually selected 24 independent columns. Also document why the finite search box and rational approximation to $\lambda$ certify the true mixed cutoff.

## Independent checks that passed

**Fixed-set algebra.** The initial segments in $s$ permit exact inversion of the logarithm substitution. With $\varepsilon_i=-e_i/q_i$, the row factors are $\varepsilon^{-\beta}x^{-r}$ and column factors $\varepsilon^b x^l$. Only rank and vanishing are invariant. The divided derivatives at $(j,\ldots,j)$ impose $b\ge\beta$, $l\ge r$ and exact equality at zero. The local complements are lower sets of monomials, and distinct point ideals are comaximal, giving dimension $M$. For the 30 terms the $B$ determinant is $-1/(l_1!l_2!)$ and swapping orders reverses the $A$ factor $l_2-l_1$. This cancels the mixed coefficient, consistently with $e^{2x}(\varepsilon_1-\varepsilon_2)$. Confluent divided jets give the stated Hermite product. Multiplication by a shifted monomial at 1 is triangular with diagonal 1 in local coordinates.

**Finite ranks.** I independently enumerated the 64 rows and 79 columns and reduced both matrices modulo 1000003, obtaining ranks 64 and 64 for each pair. The sets of 64 cheapest labels agree at $\lambda=0.346573,0.346574,0.347$. The first two enclose $(\log 2)/2$ by the dyadic series. Affine score differences preserve the separated cutoff between them. The 64th scores are below 8, while omitted $l\ge25$ or $2b_1+4b_2>9$ cost more than 8. These are finite certificates only.

**Overlap.** Substitution gives the multiplier $2^{m_2-m_1}3^{n_2-n_1}$ and correction $+r_2 C_2-q_2 C_3$ with endpoint subscripts. Dividing by $q$ weights the binary error by $r/q$. Zero carries give the claimed ceiling. The normalized convolution has mass $\varepsilon/p$ and sup norm at most one. The first gaps make each last nonzero frequency dominate its predecessors in its own radix. A nonzero resonance must then have magnitude at least $2^{m_1}3^{n_1}>2^{2m_1}/3$, excluded by the final gap. Summing the high-frequency tails costs at most $2k4^{2k-1}3^{-p}$, eventually below half the main term. This proves the measure bound for fixed $k,\alpha$. I independently reconstructed all four strictly nested rational intersections inside $[2839/4096,2840/4096)$ and checked $|j_i|^4\le 2^{3m_i}$.

**Beta arithmetic.** I used scratch Python with exact fractions, expanding $(1-s)^{t+1}$ and integrating termwise. With $h=0,1$ the moments used were

~~~math
I_h(u)=\frac{(m+1)!}{(p-1)!(t+1)!}
\sum_{j=0}^{t+1}(-1)^j\binom{t+1}{j}\frac{u^{p+h+j}}{p+h+j}.
~~~

All 864 ratios $I_1/I_0$ agreed exactly with line 242 at $q_*=I_0$, for $1\le p,t\le12$ and $u$ in $\{1/16,1/4,1/3,2/5,1/2,7/8\}$. For even $m=2,4,\ldots,32$ and $48,64,96,128$, 36 rational bisections on $[0,1/2]$ gave upper median endpoints $b$. Every $D=1-2I_1(b)/I_0(b)$ was positive with $100mD^2>1$. For the uniform proof, monotonicity reduces to the median. In the near-half case the correction exceeds $3/(10\sqrt{2m})>1/(5\sqrt m)$, and $m/(2(m+2))\ge1/4$ suffices after doubling. The far case follows from the quantile itself.

**Controls.** The incomplete wait lies in $[1,g_J]$, giving the minimum at $n_{J+1}$. A gap contributes $(g_j-w)_+$ zero windows. GF-648 at $v\ge400$ gives $v/\lfloor v/20\rfloor<21$, excluding constant 21-bit windows there and forcing positive lower transition density and nonnormality. BA-351 has superlinear onset and permits vanishing density. GF-632/634 use numerical exception budgets. Dyadic displacement preserves later carries while losing the initial value and exponential centre. The repaired Taylor normalization is correct. The Phase 90 withdrawals on surviving minors and valuations must remain in force.

## Replay record

From the package directory I ran `python -I -B verify.py` and `python -I -B -O verify.py` on CPython 3.13.13, Windows AMD64, then checked each `--negative` argument in both modes with raw byte capture. All four package files had unchanged SHA-256 hashes across replay. The verifier was 40,824 bytes with SHA-256 `b99b75a550106a2f7bde93526a5d65a5553c10cadd82ec827da55f7e0c81c2ed`. AST inspection found zero assertions, floating literals or references to `float`. Both positive exits were 0, stderr empty, stdout identical to [expected.txt](../../notes/phase91/Logs/expected.txt), 462 LF bytes with SHA-256 `aad80b976a308b5d348f5942f84f8445d85ed09e74d703c209fcfffe745b4e3f`.

Each negative exited 1 with zero stdout bytes and exactly the indicated stderr plus one LF in both modes.

| Argument | Exact diagnostic |
| --- | --- |
| incomplete-wait | `REJECT omitted incomplete wait` |
| g1-collinear-rank | `REJECT collinear degree collision has rank 2 not 3` |
| g2-reversed-weight | `REJECT reversed Bezout weight fails on j=1 anchor` |
| g2-beta-no-loss | `REJECT Beta slice loses more than 1/(10*sqrt(m))` |
| control-linear-onset | `REJECT linear onset excludes 21-bit constant runs` |

**Recommended disposition.** Keep the successful finite checks and restricted paper results. Record a stop for this investigation with the common-basis cost and surviving valuations still open. No ordinary-time estimate for $\ln 2$ follows.
