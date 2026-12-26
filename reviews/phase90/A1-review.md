# Phase 90 A1 independent referee report

**REVISE.** At `b8b66dd512bc61ca457226ee4174c6f2fbbe287a`, both scaled discrepancies of ordinary binary Champernowne have limit set $[M,2/3]$, where $M=\min_t\Psi(t)$ and $\Psi(t)=\max_z H(t,z)$ on the closed unit square. The stated strict rational enclosure, duality gap and descending chain survive. **The proposed level-four maximizing endpoint is false.** The global level-five improvement survives even this counterexample.

This is an independent agent audit. Cross-model review is not independent human peer review. The continuum arguments are **Paper proof**. The finite covers are **Finite certificate** with paper deductions. No kernel verification, external source, private seed or human review is claimed.

| Claim in the [note](../../notes/phase90/Profile/README.md) | Verdict | Scope |
| --- | --- | --- |
| Continuum reduction, §§1–2.2 | ACCEPT | Both discrepancies, all integer cutoffs, common lower limit and full limit set |
| Rational enclosure, §§3–4 | ACCEPT | Exact $l<M<h<1/3$ and width below $8.59\cdot10^{-17}$. See Minor 1 on digit language. |
| Duality gap, §2.3 | ACCEPT | $M-M'>4.123\cdot10^{-6}$. Correct the stated witness as in Major 1. |
| Six-level strict cascade, §5.1 | ACCEPT | $1/3>\Psi(t^{(1)})>\cdots>\Psi(t^{(5)})$. The extra maximizer identification is rejected. |
| Sturmian drift obstruction, §§5.2–5.3 | REVISE | Eventual fixed-endpoint drift passes. The explicit threshold needs strengthening. The stated isolated-maximizer inference is incomplete. |
| Global gain in §5.2 | ACCEPT | $\Psi(t^{(5)})<H(t^{(4)},z^{(4)})-2^{-750}<\Psi(t^{(4)})-2^{-750}$ |

## Findings

### Blocker 1 — REJECT the equality at level four

The table and lines 382, 405 identify $H(t^{(4)},z^{(4)})=\Psi(t^{(4)})$. [CHECK 10](../../notes/phase90/Profile/certify_minimax.py#L1251) checks equality with a sampled **lower** bound. It leaves a positive interval above that value. Here is an explicit counterexample, independent of the search.

Write $t=t^{(4)}, z=z^{(4)}$, and $D_n=2^n[A(t,z+2^{-n})-A(t,z)]$. The 62 iterates of $z$ visit the three open branches of $c_t$ in §3.1 respectively 41, 20 and 1 times. Their distances from $0,1/2,(1+t)/2,1$ all exceed $1/32$, by integer comparison of the 62 cyclic shifts. The sum of slopes in one period is

~~~math
41(1+t)+20(t-3)+(t-1)=62t-20
=\frac{22024862843009}{36028797018963952}>0.
~~~

All 56 distinct iterates of $t$ are more than $1/100$ from $z$. Thus $S(t,\cdot)$ is affine throughout the perturbations below. For $n=62q+4$, each of the first $62q$ iterates moves by at most $1/32$ with no branch change. Its contribution to $D_n$ is exactly its slope. The last four moving $c_t$ terms cost at worst $-12$ in total by periodic 3-Lipschitz continuity. For $i\ge n$ the orbits coincide. The entire $-S$ contribution costs at worst $-2$. Consequently

~~~math
D_{1860004}\ \ge\ 30000(62t-20)-14>0.
~~~

This proves strict improvement at a genuine rational endpoint. A shorter check gives $D_{71}\in(-0.274346,-0.274345)$ by summing just the 71 moving terms and the geometric $S$ slope. Prepending 449 intact periods gives $D_{27909}=D_{71}+449(62t-20)>0$. Neither calculation depends on a floating comparison. Replace the equality by a lower witness throughout. The point is not even a local maximum in $z$.

### Major 1 — The printed reversed witness fails

Section 2.3 and the comment at line 719 give $575663/2^{20}$. At $t=1323/4096$ its value is exactly $470766497/1420558336<0.331397121$. The executable actually uses $\lfloor123\cdot2^{20}/224\rfloor=575780$. With this correction the 85 lower leaves and 50 upper leaves give respectively

~~~math
l'=\frac{1010902532380423781}{3050426411402919936},\qquad
h'=\frac{5517349}{16646016}.
~~~

I get $l-h'>0.00000412340067359$. The gap uses only the upper bound for $M'$.

### Major 2 — Fixed-endpoint drift and minimax drift have different hypotheses

The eventual expansion in §5.2 is sound. Put $n=p_0+mP$ and $d=2^{-n}$. The $S$ tail starting at $n$ is unchanged. Before $n-m_0P$ every change is $\pm d(\chi_i-z_0)$ in $S$. The last $m_0P$ changes divided by $d$ are independent of $m$ by periodicity, including any wraps. The preperiod, the $m_0$ removed cycles, the one-sided $C$ slope and the normalization term $\mp H(t_0,z_0)$ all enter the constant. Thus the coefficient of $m$ in the scaled difference is indeed $\mp(N_<-Pz_0)$.

* **Threshold.** Line 390 controls only the orbit in $S$. Enlarge $m_0$ to avoid all nonzero distances from $t_0$ to the finitely many $C$ breakpoints $(2\{2^jz_0\}-1)_+$, or state the identity for sufficiently large $m$. For $t_0=1/3$, $z_0=1283/1536$, $p_0=0$, $P=2$, the displayed condition admits $m_0=2$. For the plus sign the proposed constant $(1+t_0+d)[H(t_0+d,z_0)-H(t_0,z_0)]/d+m(2-2z_0)$ is $563/4608$ at $m=3$ and $-589/4608$ at $m=4$. The $C$ kink is real.
* **Quantifiers.** Lowering $H(\cdot,z_0)$ alone does not lower the maximum. An isolated maximizer may have another, distant co-maximizer. Section 5.3 neither excludes ties nor controls neighboring endpoints. Reject this inference as written. A sufficient restricted argument for a **unique** maximizer is to take a closed neighborhood preserving all finite orbit comparisons and the strict sign of $N_<-Pz$, uniformly bounded away from zero. The same $m_0$ then works there for $S$. The $C$ change is uniformly at most $2d$, directly from its slopes in $t$, and the normalization change in the numerator is bounded by $2d/3$. The linear drift dominates all bounded multiples of $d$ uniformly. Outside this neighborhood compactness gives a strict gap preserved by uniform continuity. For ties this argument needs control at every active peak with the same perturbation direction. This restriction is a referee suggestion, absent from the pinned proof.
* **Application.** The level-four orbit has preperiod 5 and period 51. The other orbit has period 62. Coprimality of the odd period factors and the nontrivial odd denominator exclude ties, also during the preperiod. The count 29 is correct, but the exact numerator in line 402 must be $-2573485501354569$ over $4611686018427387903$. The decimal sign and approximate size survive. The decreasing direction is negative. Level five uses a repeated 58-bit period after a 673-bit prefix. Its first differing bit from level four is 732. It is not the single dyadic perturbation of the lemma. Its proof is the separate full cover below.

### Major 3 — Precision and exact extrema beyond the available evidence

The claim of agreement with $M$ beyond 200 decimal places in line 382 has no matching global lower certificate. A tiny difference between two candidate values supplies no such bound. Delete or label this claim as speculative. The same applies to optimizer localization from close values alone. The verifier's line 1244 only bounds $\Psi(1/3)$ above by $1/3+10^{-24}$. The two exact point values do not imply the exact maximum. An independent finite argument is supplied below. The strict chain itself needs only the point lower bound at level zero. Neither irrationality nor Sturmian symbolic structure follows.

### Minor findings

1. The displayed $l,h$ have different sixteenth decimal digits, even after rounding. Their floors after multiplication by $10^{16}$ are $3314557452181703$ and $3314557452181704$. Say “width below $10^{-16}$” for this certificate. The additional in-memory check below resolves the digit. Line 1149 guards only $10^{-15}$, so keep the exact output comparison or strengthen the guard.
2. In §3.3 line 295 the claimed equality for $\{2^it\}$ on an open interval is a strict lower bound. This strengthens the required comparison. Line 305 compresses the run estimate, detailed below. The $z$ bound is an upper bound with no claim of optimality warranted by the computation.
3. CHECK 04 compares both discrepancy intervals with **only** the upper endpoint of the model and uses the looser extreme error for both. A rigorous two-sided check uses $\max(D_{\rm hi}-B_{\rm lo},B_{\rm hi}-D_{\rm lo})$ for unnormalized discrepancy and model intervals. Recomputing with both model endpoints for all 50 cutoffs gives ratios below $0.105112$ for star against $r^2+3r$ and $0.072851$ for extreme against $2r^2+6r$. The continuum proof is unaffected.
4. The discovery and verification paths share the lower-line builder and minimum routine. They are not two independent implementations of that part. The AST guard also does not by itself exclude integer true division, and the callable verifier does not type-check every supplied tail or reference as rational. The pinned self-generated inputs are exact. Rejection 9 fails already at $l<h$. It does not exercise the upper cover. None of these limitations invalidates the actual replay.

## Proof obligations that passed

**Dependency chain.** [Dispatch A](../../docs/phase90-dispatch.md) fixes the conventions. [GF-564, §§2–3](../../notes/phase65/w1-x-wildcard-opus.md) supplies the uniform residual. [GF-639, (1)–(2)](../../notes/phase89/Persistence/Profile.md), the [sign repair](../phase89/Sharp.md) and the [final audit](../phase89/CH-final.md) give the profile and an alternate grid route. The sign and normalization yield the continuum functional before any search. The finite bounds use that functional and the independent cell inequalities below. There is no dependence on finite digit samples for a limit assertion.

**Identity and sign.** In binary, $g_{\rm GF564}=-\|\cdot\|$, $G_{1+t}=B(t,\cdot)$ and the sweep kernel is $K(\{2^it\},z)$. Combining absolutely uniformly convergent sums gives $A=-F$. Both wrapped kernels agree at their two ends, jointly with the other parameter. The three $c_t$ branches agree at both internal cuts, including degenerate branches at $t=0,1$. Hence the series is jointly continuous. At $z=0,1$ it vanishes, and $H(0,z)=H(1,z)=T(z)$. I recover $B(1/2,3/4)=1/8$ and the first three weighted combined terms $-1/16,1/8,7/32$ at $(3/4,7/8)$. For $g(y)=2y(1-y)$ the excess of $c_t(y)$ over $g(y)-g(\{2y\})/2$ is at least $y(1-2y)$ on the lower half and zero on the upper half. Telescoping leaves $g(z)$ in the limit, dominating $S\le2z(1-z)$. Subtracting the nonnegative upper-half excess from $(1+t)T$ gives $H\le T\le2/3$ by pairing adjacent terms. Equality occurs at $t=0,1$, $z=1/3$. The slice $H(t,1/2)=1/2-T(t)/(2(1+t))$ gives the stated sharp slice minimum by splitting at $1/3$.

**Cutoffs.** Put $L=2^{r-1}$ and let $a$ be the number of completed width-$r$ integers. The integer containing digit $N+1$ is $L+a$, so $t=a/L$ and $N=L(r(1+t)-2)+1+f$, $0\le f<r$. GF-564's strict error budget sums the lower-depth errors $3+2(r-\lambda)$, the top depth, the fragment, the series tail and the leading correction to at most $r^2+3r-1/2$. This is uniform, including the zero residual at $z=1$. Alternatively GF-639 with $k=\lfloor r/2\rfloor$ gives the stated $O(r2^{r/2})$ after adding the initial residual, $N/2^k$ and the modulus $O(k2^{-k})$ times $L$ from truncation. The star and oscillation functionals cost respectively one and two uniform errors. The limiting profile has minimum zero and maximum $\Psi(t)$ after sign reversal and division by $1+t$. For $r\ge4$, $N>(r-2)L(1+t)$ and $|r-\log_2N|\le\log_2r$ give precisely the vanishing error in lines 200–204. Taking $a=\min(\lfloor Lt\rfloor,L-1)$ and any allowed fragment gives actual increasing integer cutoffs, also at $t=1$. Compactness gives the reverse inclusion and continuity gives the full interval.

**Tails and slopes.** Reindexing keeps $t$ fixed in $C$ and $z$ fixed in $S$. Thus

~~~math
-2^{1-n}z(1-z)\le A-A_n\le (1+t)(2/3)2^{-n}.
~~~

The upper normalized error is attained at $t=0,1$, $z=1/(3\cdot2^n)$. These bounds imply both dispatch bounds. The $t$ slopes of the weighted costs lie between $-2^{-i}/2$ and $2^{-i}$ and those of the negative sweep are $z-1$ or $z$. Summation gives $n+2-2^{1-n}$, approached at the stated near-one points. In $z$ the cost slopes are $1+t,t-3,t-1$ with sweep contribution at most $2-2^{1-n}$ in absolute value. For the sharper estimate set $a=1-t$. Relative to slope $-2$, a run of $k$ steep branches loses $ka<k2^{1-k}\le1$. A nonterminal run is followed by a lower branch recovering at least 3. Any other nonsteep branch recovers at least 1. Thus only a run occupying the entire word can leave a deficit, at most $n2^{1-n}$. Positive slopes are at most 2 per term. This proves line 308 on affine pieces and then everywhere by continuity. No sharp $z$ estimate is needed for the certificate.

**Closed covers.** For $i<d$ the open depth-$d$ cell has no projected integer or half-integer inside. At a right wrap use the continuous value at 1. The upper-half kink has an upward slope jump of 2, so it preserves convexity. Each negative sweep is convex in $z$ even at a kink. Keeping the full sweep and truncating only $C$ gives an endpoint maximum for the retained convex function. The omitted cost vanishes at both endpoints and costs at most $(2/3)2^{-d}$ in $H$ throughout. No concavity of the full profile is needed.

On a depth-$k$ time cell, $q_i=\lfloor a/2^{k-i}\rfloor$ gives a valid continuous lift in $[0,1]$ for $i<k$. At 1 the sweep is zero. For a dyadic $z$ the cost sum terminates, and the omitted negative sweep requires **subtracting** $2^{1-k}z(1-z)$. Each branch chosen from a negative minimum gives a global lower line on this cell. In the code the cost denominator is $2^{2d-1}$ and the sweep intercept denominator is $2^{k-1+d}$, with slope denominator $2^d$. The chain factors cancel as required. The common positive denominator $1+t$ preserves crossing locations. On each interval between crossings a single active quotient is monotone or constant. Endpoints and pairwise intersections suffice, including ties and parallel lines.

The 151 time leaves reach depth 52. Different witnesses can even be active within a leaf. The 227 endpoint leaves reach depth 62 at the **same** $t=2905636956621461/2^{53}$. Exact cursors run from 0 to 1 with neither holes nor interior overlaps. Rechecking all surviving and pruned leaves proves the strict inequalities regardless of discovery caps. For $M'$ only the upper cover varies $t$ by endpoint cell, while its lower cover fixes one $z$ throughout. The scaled discovery arithmetic uses $2^{204}$ for $A$ and rounds the positive third upward. The verifier recomputes both dyadic sums with denominators $2^{k+2d-1}$ and $2^{2k+d-1}$ when nonempty. This explains why the small adaptive covers suffice.

## Independent exact checks

All scratch calculations ran in memory with integers and rational fractions. The following specifies the checks for reproduction without the author's evaluators. I read $l,h$ as rational strings from the [frozen output](../../notes/phase90/Profile/certify_minimax_expected.txt) and checked them against lines 29–33. For a rational orbit with preperiod $p$ and period $r$, use weights $2^{-i}$ before $p$ and $2^{-i}/(1-2^{-r})$ on one cycle thereafter. I used $K(u,z)=\min(u(1-z),z(1-u))$ and $c_t(y)=(1+t)\|y\|-K(t,(2y-1)_+)$.

* **Lower check.** Bisect from the closed unit interval. At depth $k$, center $m$, radius $e=2^{-k-1}$, evaluate $A(m,z)$ exactly by the orbit rule. The sweep terminates after $k+1$ terms. Accept at target $b$ if for any witness

~~~math
A(m,z)-b(1+m)>(k+3+b)e+e/2.
~~~

  The full cost has time Lipschitz bound 2, the retained sweep bound is $k+1$, and its omitted tail costs at most $e/2$. With $z^{(4)},123/224,4/7,2/7,1/3,2/3,3/7,11/28$ this certified $b=l$ in 5,516 leaves to depth 59. The same test at $0.3314557452181704048292$ took 10,352 leaves to depth 80. With only $575780/2^{20}$ it certified the reversed lower target $0.331397121$ in 1,885 leaves to depth 32.
* **Upper check.** At both endpoints of each depth-$d$ cell sum $C$ through $d-1$ and subtract only sweep terms through $d+7$. Discarding further nonnegative sweep terms raises the result. Divide by $1+t$, take the larger result and add $2^{-d}$, using the elementary cost bound $(1+t)/2$ per unweighted term. Accept only for a strict upper comparison, otherwise bisect both children. This uses no sorted periodic sweep, no priority queue and no assumed peak location. At $t^{(3)}$ this proved $M<h$ in 303 leaves to depth 55. For the reversed upper target $0.331451622$ I reused only the witness numerators proposed by the executable over $2^{15}$, rebuilding the cover in 71 leaves to depth 14. The numerators were

~~~text
4425 5286 9363 9547 9555 10578 10581 10645 10666 10837 10901
10923 10955 11051 11061 11093 11095 11611 11627 13750 14191
~~~

* **Cascade.** The prefix/period conversion gives exactly the four listed nontrivial rational inputs through level four. I used the specified 673-bit prefix followed by repeating $B_{58}$ for level five. The following strict upper tests used the preceding rule. Here $w=1019/1792-2^{-80}$.

| Fixed time | Strict upper target | Leaves | Maximum depth |
| --- | --- | ---: | ---: |
| $10/31$ | $1/3$ | 56 | 9 |
| $1311/4064$ | $H(t^{(1)},w)$ | 150 | 20 |
| $167809/520192$ | $H(t^{(2)},w)$ | 175 | 26 |
| $t^{(4)}$ | $H(t^{(3)},z^{(4)})$ | 464 | 78 |
| $t^{(5)}$ | $H(t^{(4)},z^{(4)})-2^{-750}$ | 4,013 | 745 |

Each target involving $H$ is bounded above by the preceding maximum, sufficient for strict descent. I also enclosed levels 1–4 between the printed truncated decimals and the next unit in the last quoted place, using $z^{(4)}$ for the lower values and 465, 452, 459 and 625 upper leaves respectively. At level three the 128-term difference $H_{128}(t,w)-H_{128}(t,1019/1792)$ remains greater than $0.0000874\cdot2^{-80}$ after subtracting $2^{-128}(2w(1-w)/(1+t)+2/3)$. This excludes that specific endpoint. The separate level-four comparison excludes the time itself.

**Exact level-zero check, additional referee argument.** For $t=1/3$ the two cycle weights of $S$ are $4/3,2/3$. The two point values at $2/7,4/7$ are both $1/3$. To bound $C$, on third $j=0,1,2$ consider $9C(t,z)\le sz+b$. The initial lines for $4+9S$ are $(10,4),(-2,8),(-8,12)$. The following closed collection suffices, in order of thirds.

~~~text
0  (-2,8) (10,4) (10,6) (16,4) (22,2) (34,6)
1  (-14,16) (-8,12) (-2,8) (10,4)
2  (-26,32) (-20,24) (-14,16) (-8,12) (-2,8)
~~~

For each line split the third into sixths $h=2j,2j+1$. Write $9c_t(z)=rz+g$ there, using $(12,0)$ for $h<3$, $(-24,18)$ for $h=3$ and $(-6,6)$ otherwise. The transformed line on third $h\bmod3$ has $s'=s-r$, $b'=2(b-g)+\lfloor h/3\rfloor s'$. In all 30 cases it is listed or its two endpoint values are at least 8, which dominates $9C$ by the Takagi bound. The positive excess over a line is at most half the largest positive excess by the doubling equation, hence zero. At a wrap use $C(t,1)=C(t,0)$. This proves the exact tie independently of the tolerance.

## Code and replay

**Periodic upper bound.** With $D=2^p(2^r-1)$ the sorted time routine stores weights multiplied by $D$, respectively $2^{p-i}(2^r-1)$ and $2^{r-j}$ on the prefix and cycle. Orbit keys are also multiplied by $D$, so division by $D^2$ is correct. Either side at equality gives the same $K$. The cost denominator at depth $d$ is $D2^{2d-1}$ for nontrivial endpoints. In strict-cap mode both root intervals enter the heap above the cap. Every split covers both closed children. A discarded child's full upper bound enters the running maximum, and every enqueued child is at or above the cap. A pop limit with any such live child would fail the strict comparison. Here the heap exhausted after 2,678 splits to depth 744. I obtained $\lfloor2^{756}(H(t^{(4)},z^{(4)})-\mathrm{ub}_5)\rfloor=166>64$. The printed bit-length test is conservative since a positive numerator of bit length $a$ is at least $2^{a-1}$ and its denominator of bit length $b$ is strictly below $2^b$. No peak or unsigned remainder is missing.

**Replay record.** Clean checkout at the audited commit, Windows 11 AMD64, CPython 3.13.13. I ran both commands with byte capture in memory and compared each with the frozen stdout. Both exited 0, empty stderr, 1,474 matching bytes, about 9.3 seconds each. Source and output hashes were unchanged before and after.

~~~text
python -I -B notes/phase90/Profile/certify_minimax.py
python -I -B -O notes/phase90/Profile/certify_minimax.py
source SHA-256  7a21a44354c4d5f212bca9964b7b190a28f9eb7e27aa28dca4b3486be1c5e857
stdout SHA-256  fee39e476328ee1c54f4af5b9169bf1e8260441537b36cf4a8baf0ffead7aa32
~~~

The 49,651-byte source has zero assertion statements. I traced true divisions to rational operands on the executed certificate paths and found no floating arithmetic. The ten explicit corruptions all raised the required certificate exception in both modes. They cover three time gaps, a time overlap, an endpoint gap, both missing tails, an inflated intercept, the reversed upper substitution and an invalid time. The AST node count is interpreter-dependent. Finite shift comparisons use sufficient lookahead and half-open counts. These controls test the implementation and do not establish the infinite reduction.

**Disposition.** Retain the bounds, gap, strict cascade and global improvement. Remove the false peak equality and unsupported precision claims, correct the reversed witness and drift numerator, and narrow or prove the general obstruction before acceptance of the package as written.
