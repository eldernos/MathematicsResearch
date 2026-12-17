# Summary

**R2-Ex-E2E3-Astra · W2-Ex-E2E3 · Revise.** I found **1 Critical / 7 Major / 6 Minor / 2 Nit**. The all-lag endpoint bound, the two principal tail first-repeat bounds, the uniform $35/22$ floor for $k\ge1$ and the exact 2-adic isometry survive scrutiny. Corollary 3.4 overstates what follows about E3a Proposition 5.2(3). The witnesses solve a single congruence with a free index. The proposed equivalent avoidance statement even fails at $t=0$. The numerical regime map and one verifier count also need correction.

I reviewed [the note](w2-ex-e2e3-neon.md) (N, lines 1–339) and [the verifier](../../scripts/phase65_w2_ex_e2e3_neon.py) (S, lines 1–1289) on `research/phase-65-classical-repetitions` at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Both inputs were untracked, so their byte fingerprints below identify the revision. Cross-provider AI review is internal review and **not independent human peer review**.

The requested and host-reported reviewer was Codex `gpt-6.3-astra`, xhigh. I performed the correctness, adversarial, computation, notation, exposition and claims passes and final reconciliation myself, without delegation. I checked the cited Wave I arguments, relevant prior statements and comparison sources. I did not rebuild Lean, repeat the entire upstream E3b polynomial certificate or assess novelty. All records are in this single report.

## Findings and actions

Each row is one retained finding. The references [E2](w1-e2-euler-lags-astra.md), [E3a](w1-e3a-euler-literal-opus.md) and [E3b](w1-e3b-euler-greedy-astra.md) denote the Wave I notes. Repeated claims in the ledger and §4 are grouped with their source. Quoted fragments are search keys. The confidence column measures confidence in the objection.

| ID | Severity | Confidence | Locator and text | Action |
|---|---|---:|---|---|
| C1 | Critical | 1.00 | N28, 284–293, 308, “PURE 2-ADIC / MOD-$2^{g_j}$ EXCLUSION REFUTED” and “all avoid” | Restrict the conclusion to the image of one free column. Remove the claimed exact equivalence and the general exclusion of methods. |
| M1 | Major | 1.00 | N28, 285, 308, “bounded $h = O(1)$” | Keep the eventual $h=1$ argument. Separate the small-product sieve and leave general bounded $h$ unresolved by this argument. |
| M2 | Major | 1.00 | N176, 188, 197, “Every one-pair Padé linear-form method” | State the ceiling for B3 and the specified absolute error estimates. Allow cancellation in the actual remainder. |
| M3 | Major | 1.00 | N177, “$J \asymp \log N$” and “only when” | Use the unconditional lower bound for $J$. State a sufficient threshold or add the missing upper-bound hypothesis. |
| M4 | Major | 0.99 | N186, “$L_e(u, v) \le H_u \le v - u - K$” | Justify the cost directly from the two distances. Remove the unsupported run/first-hit comparison or make it a separate assumption. |
| M5 | Major | 1.00 | N25, 192–199, “$C(q) \asymp_b b^d$”, “**All** $q$”, “fully effective” | Separate deficit conventions, denominator populations, thresholds and evidence by row. |
| M6 | Major | 1.00 | N201–210, S734–795, “Exact 4-regime boundaries” | Rename the proxy quantities, correct the logarithm and remove the claimed universal numerical dominance. |
| M7 | Major | 1.00 | N26, 236–242, “any Padé index” and “any sub-exponential Siegel height budget” | Split the universal lower bound from the balanced upper bound. Specify the available budget and the deficit hypothesis. |
| m1 | Minor | 1.00 | N26, 228–234, 310, S339–350, “35/22 -> 2” in the coefficient comparison | Use the piecewise coefficient below. The theorem's proof already makes the required split. |
| m2 | Minor | 1.00 | S555–576, `best_L_j = -1` | Reject empty start sets before counting endpoints. Correct twelve output cells and regenerate the receipt. |
| m3 | Minor | 0.99 | N131, 146, “$B = 17$ when” | Define the cut and quantify the divisibility condition over all candidate pairs, or restrict the bonus to eligible lags. |
| m4 | Minor | 1.00 | N46, 108–112, “L_e(i, t_j)” | Use $t_j+1$ for the long lag-one match at change $t_j$, with the two-unit adjustment in the deficit. |
| m5 | Minor | 0.99 | N295, S1067–1086, “conservative” | Supply the missing comparison of $g_j$, $h$ and bit length, including the scan's upper endpoint. |
| m6 | Minor | 1.00 | N55, 180, 220, 236, S327–337, 455–458, 671–680, 818–858, 1169–1237 | Count distinct inputs separately from repeated tests and use both enclosure endpoints for a minimum certificate. |
| n1 | Nit | 0.99 | N55–57, 73–77, 106–107, “some $1 \le g \le G$” | Specify integral multipliers, existential starts, rounding and fixed parameter conventions. |
| n2 | Nit | 1.00 | N148, 159, “$j \in (Y/2, Y + K_Y]$” and “sub-logarithmic” | Count all $j\le2Y$ in the dyadic proof and call the initial strip logarithmic. |

# Main mathematical concerns

## C1 and M1 · What the 2-adic argument actually decides

Write $u=t_j$, $v=t_{j+1}$, $g=v-u$, $w=g_{j+1}$. In [E3a, lines 259–279](w1-e3a-euler-literal-opus.md#L259-L279), the index is fixed by $Q_{k'}^2\le2^{v+w}<Q_{k'+1}^2$. The centered residue has absolute value $<3\cdot2^{(v-w)/2}$ for the indicated late adjacent pair. Passing to $h=\lceil(v-w)/2+\log_2 3\rceil$ gives the necessary bit test. Rounding to $2^h$ can weaken the original bound.

**The verified witnesses.** Independently, for each nonnegative $k$ I evaluated the integer sum

$$
(-1)^k\sum_{n=0}^{80}(-1)^n\binom{k}{n}\prod_{i=1}^{n}(k+i)
\pmod {2^{40}}.
$$

The tail vanishes by the coefficient bound proved below. This uses exact binomial coefficients and no modular division or lifting code from S. The centered residues were

| $k$ | $k\bmod4$ | $Q_k$ | $Q_{k+1}$ |
|---:|---:|---:|---:|
| 375937624308 | 0 | 9 | 49449855433 |
| 320274996778 | 2 | −9 | −478515202121 |

Both runs on bits 4 through 39 are real. They refute a prohibition on such residues **over unrestricted indices**. For example at $\lambda=1/2$, $g=40$ gives $u\le80$, $v\le120$. Even the all-start bound $w\le v+1$ gives $v+w\le241$, incompatible with either enormous index. The second-column residues above also show why freely choosing the low bits of a second coordinate after fixing the first is invalid. A fixed class and first residue fix $k\bmod 2^{g-1}$ and hence the next residue as well. GF-469 constrains valuations of sums and differences. Meeting those valuations alone does not realize the joint congruences with the required sizes.

N287 omits the even forbidden residues. Among odd residues only $3,5\bmod8$ are excluded. A run alone does not ensure membership, as $3\bmod 2^{40}$ shows. N291 uses $h\asymp v$ where marking only gives $h\le(1-\lambda)v/2+O(1)$. N292 infers growth of a value from growth of an upper bound. The recurrence preserves congruences but supplies no such lower bound, and the initial size of $\alpha'$ can include a factor of order $k'$.

**Direct failure of N293.** For class $\rho=0$, the allowed small target $1$ has preimage $t=0$ for every $g\ge3$ and $h\ge1$. This lies in every proposed interval. The test even retains fixed small positive indices when $h$ grows. For each admissible $(u,v,w)$ compare the preimage with the **actual** $(k'-\rho)/4\bmod 2^{g-3}$ in the matching class, using the strict centered bound if that is the target. Avoidance over a larger set is at most a sufficient condition. Excluding the necessary bit pattern would exclude the pair. Realizing the bit pattern alone does not construct a pair of changes of $e$. Keep the mixed problem `Open`.

For $h=1$ the only odd centered targets are $\pm1$. Theorem 3.3 gives $v_2(Q_{k'}\mp1)\le1+\log_2(k'+2)$ for $k'\ge2$. This is $o(g)$ for late marked pairs, so this case is excluded. Already at $h=3$ the target $7$ can enter the rounded test. For larger fixed $h$ there are more targets. E2's small-product restriction $|\alpha'\beta'|<9$ is a different condition. A bounded $|\beta'|$ and E3a's $O(k'2^h)$ bound for $|\alpha'|$ do not imply that product restriction. This is a gap for **arbitrary** bounded $h$, regardless of separate exclusions for a few small deficits.

## M2 and M3 · B3 has a cutoff, with a one-sided implication for the chain

For $b=2,3$ the propagated distance before the first hit gives $\eta b^{n-t}\le f_n<b\eta b^{n-t}$. Thus $s\eta b^d\le C(q_n)<sb\eta b^d$. Since $x\log_2(2x)$ increases for $x\ge1$, the B3 cutoff with fixed $C_0$ implies $U=O_b(n/(C_0\log n))$ asymptotically and gives N174. The two scale bounds $Q_k/4\le q\le4UQ_k$ give the stated asymptotic for $k$ in this range. $Q_k\le4q$ alone gives an upper bound only. Keeping $64U^2/k\le U$ or using the sufficient criterion $U_{\rm coord}^2\le k$ explains the limits of these estimates.

The converse about the **actual** $|\Delta_k|$ is false. In [E3a's normalization](w1-e3a-euler-literal-opus.md#L52-L68) take $\alpha=\beta=k$, with $q=k(Q_k+Q_{k+1})/2$ and $P=k(E_k+E_{k+1})/2$. These are integers and $P$ is nearest for large $k$ by the error bound. Put $x=Q_k/Q_{k+1}$, $y=|\varepsilon_{k+1}/\varepsilon_k|$. The determinant and alternating signs give

$$
\Delta_k=2(-1)^k k^2\frac{x-y-2xy}{1+xy}.
$$

The two recurrences give $x=(4k+2+O(1/k))^{-1}$ and $y=(4k+6+O(1/k))^{-1}$. Consequently $|\Delta_k|\to1/4$ while $C(q)\sim k^2/2$. This disproves the claimed inference from the general coordinate estimates. These denominators need not be radix powers. The ceiling for B3 applied to $q_n$ stands.

[E3b, lines 22–40 and 214](w1-e3b-euler-greedy-astra.md#L22-L40) proves $J\gg\log N$ unconditionally and gives $J\le C\log N+1$ **under** a transition-count hypothesis along a subsequence. [GF-550 §6](../phase64/w1-e2-euler-allbases-astra.md#6-actual-greedy-edges) likewise uses the lower bound. For nonnegative deficit threshold $D$, $b^D(D+1)(1+\log^*N)=o(\log N)$ suffices for $o(J)$. Solving this comparison yields N177's diverging margin. It need not be necessary for $o(J)$ if $J$ is larger. Even an upper estimate that is too large cannot prove a lower bound on the true count. The actual GF-550 example $V=X/(\log X)^2$ with $X=\log N$ sits inside the sufficient range.

## M4 · Carry denominators

**Proposition 2.2(1) passes.** Set $D=b^{r-n}$. By the hypotheses $|\Delta|/D<(b+1)/(4b^m)\le3/8$. Hence $q_{\rm lin}>(5/8)q_r$. The prescribed numerator is nearest since the absolute residual is $<1/4$, and the residual is at least $(3/4)|\Delta|f_n$. Multiplication gives a factor $15/32>1/4$ in N183. The upper estimate follows from the opposite triangle inequality and $f_n<b\eta b^{n-t}$. For unbounded $m$, the relevant height is $O_b(n+m)$ since $t\le2n+O_b(1)$. The exponential still wins.

**Proposition 2.2(2) needs a different justification.** E2 (5) supplies only an upper bound on cost. Digits in distinct adjacent cells can be arbitrarily close. Also $H_u$ is the maximal constant run, while $t(u)$ is defined by a distance threshold. Already in binary $u=5$ is exceptional, $H_5=6$ and $t(5)=10<11$. This illustrates failure of the intermediate inference from a single exception, without claiming a counterexample to the full two-exception conclusion.

For late starts a direct replacement is available. Put $a=t(u)-u\le u+O_b(1)$, so $v\ge u+a+K$. Exceptionality at $v$ and the first-hit lower bound give $f_v/f_u<b^{1+a-7v/8}=o(1)$. For $q=b^v-b^u$, the circle triangle inequality gives $s\|qe\|\ge\|sqe\|\ge f_u-f_v\gg_b b^{-a}$. Thus $C(q)\gg_b b^{v-a}\ge b^{u+K}$ up to a fixed factor. This route requires no common run digit. Remove the intermediate claim about $L_e$ unless separately proved.

## M5 and M6 · The four regimes are useful with distinct scopes

| Regime | Checked scope and correction |
|---|---|
| 1. Bounded | [E2 (4), (6), (7)](w1-e2-euler-lags-astra.md#L70-L152) gives a floor with a finite loss, and strict target exclusions under its size and prime-power cuts. The $B=17$ branch needs $3\mid q$. At $c=0$ the minimum prime cut applies for $\gcd(b,30)>1$. Larger $c$ needs its own cut. [E1, lines 18–24](w1-e1-decimal-effective-opus.md#L18-L24) gives the decimal window for $n\ge2$, with finite work, and $418/5$ from $41682$. The $257/2$ liminf is a different statement. The GF-503 binary $353/2$ liminf bound is a `Paper proof` with finite inputs and ineffective threshold. Avoid a blanket “fully effective” or Lean label. |
| 2. Logarithmic | B3 counts all qualifying denominators above cutoff at a **unit** prime. At other primes the all-denominator proof covers noncoincidences and distinct reduced fractions. The $+\log X$ extension counts radix-difference **endpoints**. Late pairs cost $+(\log X)^2$, early pairs can cost quadratically. The similar general-denominator claim remains `Open` with E2 §3.5's `Conditional` obstruction. |
| 3. Consecutive waits | [E3b (1), (6) and §4](w1-e3b-euler-greedy-astra.md#L5-L18) has $b=2,3$, $m\ge0$, $k$ balanced for $t(n)$, and controls the wait from $t(n)+m$. At $k\ge4096$, $1024b^{\max(d,m)}\le z^3$ gives the explicit $78\log_b z$ bound by the upstream 109-polynomial certificate. The asymptotic $c_b n^{1/80}(\ln n)^{79/80}$ result has unspecified constants. The cited BA comparisons concern the reduced restart. Neither is a single-departure count. The $10^{389}$ and $10^{2781}$ estimates concern the displayed proof's constants. |
| 4. Remaining questions | The range between these sufficient strips and linear deficits is a frontier, with no established exact boundary. The sparse-packet control has a square-root deficit on doublings. A $\lambda$-mark only gives $d\le(1-\lambda)n$. An exponential **lower** bound needs an additional $d\ge\delta n$. The control is a different real. Its numerator need not be nearest to $q_ne$, as [E3b, line 259](w1-e3b-euler-greedy-astra.md#L259) explains. |

At N192 the comparison $C(q)\asymp_b b^d$ holds for greedy hits by N165–167 and for literal starts by [E3a Lemma 1.4](w1-e3a-euler-literal-opus.md#L109-L115). General E2 pairs only give $C(q)<b^{j-L}$. Even the lag-one conventions differ by two, since $j=t+1$, $L=g-1$, $j-L=t-g+2$. Thus the eventual binary run cap $H_n\le n-8$ gives $d_{\rm literal}\ge8$ and $d_{\rm E2}\ge10$ at those starts. In the greedy convention $C(q_n)<(2/3)2^d$ and the $353/2$ liminf exclude $d\le8$ eventually. Give the convention beside each numerical cutoff.

**Independent integer reconstruction of S749–795.** Write $L=\lfloor\log_2 n\rfloor$, $k_0=\lfloor n/(2L)\rfloor$. The first two columns of tests use $U=2^d$ with $d\ge0$. A dash means that even $d=0$ fails that test. The third uses $z_0=4k_0$ with $k_0\ge4096$. The fourth and fifth distinguish the coded and printed definitions of the scale.

| $n$ | $600U(d+1)$ test | $2^{44}U(d+1)$ test | Cubic at $k_0$ | $\lfloor(n L^{79})^{1/80}\rfloor$ | $\lfloor(n(\log_2 n)^{79})^{1/80}\rfloor$ | $\lfloor\sqrt n\rfloor$ |
|---:|---:|---:|---:|---:|---:|---:|
| $10^5$ | 4 | — | — | 17 | 18 | 316 |
| $10^6$ | 7 | — | 40 | 21 | 22 | 1000 |
| $10^{12}$ | 25 | — | 96 | 52 | 53 | 1000000 |
| $10^{20}$ | 51 | 18 | 174 | 111 | 112 | 10000000000 |

I bracketed the true logarithm by $T/1000$ and $(T+1)/1000$ with $T=\operatorname{bitlen}(n^{1000})-1$. Integer 80th-power comparisons agree at the endpoints. For the sampled cubic bounds, $k_0\operatorname{bitlen}(4k_0)<n-d/2$ where the test reports a cutoff, so $Q_{k_0}\le 2^{n-d/2}$. The weaker comparison to $2^n$ in S766–767 would not on its own establish balance at positive deficit.

At $10^6$, $600\cdot128\cdot8=614400$ and $600\cdot256\cdot9=1382400$. Also $k_0=26315$ and $2^{50}\le105260^3<2^{51}$. Thus **40 versus 7** is correct for these two proxy tests. The binary direct-spacing choice $D=1,\theta=1,\alpha=1/2$ gives $c_*=1/4$ and $C_0=2048^4=2^{44}$, so 600 alone is not this B3 certificate. Nor is $U=2^d$ forced. For $d=8$ the greedy upper bound allows $U=512/3$, with $600U\log_2(2U)<921600$.

Using the exact recurrence, $Q_{60792},Q_{60793}$ have bit lengths $999962,999980$. At $d=43$ the balancing exponent is $999978.5$, so $k=60792$ and the cubic bound allows **43** for $m\le43$. It fails for $d=44$ and thereafter since $k$ cannot increase. Likewise at $10^5$ the lengths at $7450,7451$ are $99982,99997$, giving **34** at the true index. These are thresholds for candidate data, with no assertion that $e$ realizes them. N210's “on every human-scale horizon” also conflicts with the first row and $40/7>5$. At $n=10^{60}$ the coded scale is 1047, whereas even $k\le n+1$ from $Q_k\ge2^{k-1}$ gives at most 593 for $d\ge0$, well before $z=10^{389}$.

## M7 · The row-height lower bound is uniform

In [E3b, lines 78–97](w1-e3b-euler-greedy-astra.md#L78-L97), $(a,h)=(\beta_{k-1},\alpha_{k-1})$. The row contains $b^{D_-}a^2$ and $b^{D_-}h^2$ up to sign. Theorem 3.1 and $d+(m-d)_+=\max(d,m)$ give

$$
\|L\|_\infty>\frac{35(b-1)}{22(b+1)}b^{\max(d,m)}
$$

for every $k\ge2$, with $7/8$ replacing $35/22$ at $k=1$. The upper estimate uses $Q_k^2\le b^{t(n)}<Q_{k+1}^2$. N240 acknowledges this after N236's universal quantifier. Move it into the statement.

For a counterexample to the unrestricted upper inequality take $b=2,n=20,t=22,m=0,k=2$. The enclosing consecutive convergents used below give $P_n=2850325$, $d=18$, $a=3\cdot2^{20}-P_n=295403$. Then $\|L\|_\infty\ge87262932409>1677721600=64(8+2)^2 2^{18}$. S411–453 only checks balanced indices. Further, $\exp(c\sqrt n)$ is itself subexponential. Compare specifically to the current E3b budget $\exp(O(n^{1/80}(\log n)^{79/80}))$ for the indicated balanced scale. For arbitrary re-indexing a budget expressed in $k$ changes as well.

# Other mathematical concerns

## Lemma 1.1, Theorem 1.2 and Corollary 1.3

**Passed with the conventions in n1.** For integral $g\in[1,G]$, the possible $j$ lie in $(\log_b Q,\log_b Q+\log_b G+1]$. Factor $Q=Q'Q''$ into its part supported on primes of $b$ and the coprime part. Then $Q'\mid b^i$, $Q''\mid b^r-1$ and $r\le\log_b Q''+\log_b G+1$. If $i=0$ then $Q'=1$. If $Q''=1$ there are at most $\lfloor\log_b G\rfloor+1$ positive lags. Otherwise $r$ is a multiple of $d=\operatorname{ord}_{Q''}(b)>\log_b Q''$ with $d\ge1$, giving at most $\lfloor\log_b G\rfloor+2$ lags per endpoint. Multiplication gives the square bound. At $G=1$, the whole-base valuation of $Q$ even determines $i$ uniquely. At $G=\sqrt{k}$ this is $O_b(\log k)$ endpoints and $O_b((\log k)^2)$ pairs, removing the conditional order-$\sqrt{k}$ multiplicity for radix differences.

With $U=b^K$, the early endpoints cost $O_{b,\alpha}(U(K+1))$. Early pairs can cost the square since $i\ge1$. On the late range the height, valuation and injection in N94 have the right direction. For a non-unit prime, including $7\mid Q_2$, select the **largest** height for each coincident column. By [E2 (10)–(11), §§3.4–3.5](w1-e2-euler-lags-astra.md#L194-L210) all its multipliers satisfy $g<H_q\le H_{\max}$. Apply the valuation loss at each representative's own height before taking a minimum. The pair $(1,0)$ then has at most $2D\ell^2$ sublists after the two-step split. Consecutive heights in one split list satisfy $H'\ge2^H$, so $\log_b H\le(\log_b H')/2$ for $H\ge600$. Summing the multiplicity bounds backwards gives $O_b(\log X)$ endpoints and $O_b((\log X)^2)$ pairs per list. No extra $\log^* X$ multiplies that loss.

Substitution gives the claimed $o(X)$ endpoint and $o(X^2)$ pair results for fixed $0<\epsilon<1$. The smaller window gives $o(X)$ pairs. Fixed polylogarithmic windows work too. At $X=t_m$ the unit-prime case gives $o(m)$ since $m\le t_m\le\exp(O_b(m))$. In general the added $\log t_m$ term need not be negligible by the given inputs. For m4, N110 counts endpoints at $t_j$ as written, where lag one has $L_e(t_j-1,t_j)=0$. The literal long run is at $t_j+1$. Apply Theorem 1.2 at $X=t_m+1$ and increase $K$ by two to recover that comparison, with the same asymptotic order.

## Theorem 1.4

**Both principal conclusions pass.** For real $I$ use integral starts $i\ge\lceil I\rceil$, with $j>i$ the absolute second shift. $r_0(n;I)$ is the least such $j$ with $L_e(i,j)\ge n$. For $I=i_*(n;b)$ use the smallest eligible prime cut, equivalently the smallest $i$ for which some $p\mid b$ in $\{2,3,5\}$ satisfies $p^{iv_p(b)}>A(p)(K_b(n)+1)$. The strict inequality, $Q_k<4b^n$ and $A=(8,1,1)$ agree with [E2 (7)](w1-e2-euler-lags-astra.md#L144-L154) and S467–499.

**Independent finite check.** I used $E_{508}/Q_{508}<e<E_{509}/Q_{509}$ and confirmed both scaled floors agree for 1500 fractional digits in each tested base. Sorting suffixes with shifts below $j_0$ and comparing adjacent entries gives the maximal common prefix. I also checked each listed witness and tested distinctness of the length-$n$ slices starting at $i_*(n;b),\ldots,n$ for every $1\le n\le M_0$. The counts below are the equivalent numbers of pair comparisons.

| $b$ | $j_0$ | $M_0$ | Attaining $(i,j)$ | Small-$n$ pairs | Failures |
|---:|---:|---:|---|---:|---:|
| 2 | 969 | 18 | (232,512) | 364 | 0 |
| 3 | 612 | 12 | (122,274) | 220 | 0 |
| 4 | 485 | 9 | (116,256) | 56 | 0 |
| 5 | 418 | 7 | (60,68) | 38 | 0 |
| 6 | 376 | 7 | (25,64) | 35 | 0 |
| 10 | 293 | 4 | (1,5) | 5 | 0 |

For $n>M_0$, every matching pair has $j\ge j_0$ by definition, even when $n<j_0$. If also $j\le n$, then $K_b(j)\le K_b(n)$, the minimum of the nondecreasing prime cuts is nondecreasing, and E2 (7) forces $L_e(i,j)<j\le n$. This closes the junction without a missing interval. Empty ranges pose no problem. For m3 define $i_{B,c}(x;b)$ by [E2 (6)](w1-e2-euler-lags-astra.md#L114-L136) with $A_9=16,A_{17}=32$. For an unrestricted tail all pairs need the same valid choice. Base 2, $c=2$ and base 4, $c=1$ work with $B=9$. Base 2, $c=3$ needs even lag for the cited $B=17$ proof. The free $i,j$ in N131 cannot restrict a minimum already taken over all lags.

For fixed $b\ge2$ and fixed $0<\alpha,\epsilon<1$, on $Y/2<n\le Y$ let $K=\lfloor(1-\epsilon)\log_b Y\rfloor$. A violating witness satisfies $j\le n+K\le2n$, $i\ge 2^{-\alpha}j^\alpha$ and $L_e(i,j)\ge j-K$. The scaled $\theta$ is legitimate by E2 §3.6. The determinant estimate $C(q)>1/(32\log_2 q+120)$ and (5) give $j-K\le n<j+\log_b j+O_b(1)$, uniformly in $i$. Each endpoint serves $O_b(\log Y)$ lengths including possible $j\le Y/2$. Multiplying the endpoint count through $2Y$ by this factor and summing the geometric series yields $O_{b,\alpha,\epsilon}(X^{1-\epsilon}(\log X)^2(1+\log^*X))=o(X)$. No uniformity at $\epsilon=1$ or common exceptional set for moving parameters is needed.

The deleted starts leave only $n+1-i_*(n;b)$ guaranteed distinct factors when the interval is nonempty. Binary $r_0(4)=3$ at $i=0$, and $r_0(5)=6$ at $i=5$. I reproduced the first twelve binary rows. The unrestricted improvement to $r_0$ or $p(n)$ remains a failed branch.

## Theorem 3.1 and m1 · The exception at the first column

Let $R=qe-P$ and $M=\max(|\alpha_k|,|\beta_k|)$. The two coordinate identities imply $2q\le M(Q_k+Q_{k+1})$ and $2|R|<2M(1/Q_{k+1}+1/Q_{k+2})$. The recurrence therefore gives $M^2>A_k q|R|$, where

$$
A_k=2\left(1-\frac1{4k+3}\right)\left(1-\frac1{4k+7}\right).
$$

Both factors increase. **$A_1=120/77<35/22$**, since $2640<2695$. The displayed chain in the ledger and N310 fails. The concern that the *uniform floor itself* fails is dismissed. At $k=1$, $Q_1+Q_2=(8/7)Q_2$ gives $M Q_2\ge7q/4$ (weak), and $Q_3=71>10Q_2$ gives $M/Q_2>(10/11)|R|$ (strict). Their product gives $35/22$. At $k=2$, $A_2=56/33>35/22$. Use $35/22$ at $k=1$ and $A_k$ thereafter, increasing to 2. S346–350 already replaces the first coefficient. For $\alpha=\beta=1$, the determinant and ratios above give $4qR=2(-1)^k+O(1/k)$ and nearestness eventually, proving asymptotic sharpness.

At $k=0$, put $x=e-2$ and $a=P-2q$. Then $M=q+|a|$ and $q|R|\le xq^2+q|a|\le xM^2$, strictly in the last step if $a\ne0$ since $2x>1$. The diagonal attains the minimum $1/x$. Rational enclosure gives $1.39221119<1/x<1.39221120$, inside $(139/100,7/5)$. The prior $7/8$ floor is safe. S327–337 minimizes a **lower** endpoint of ratios. That alone neither orders the actual ratios nor certifies an upper bound. I separately bounded the diagonal above and all off-diagonal ratios below in the 576-case box. The direct argument removes the need to infer a minimum from such a scan.

## Theorem 3.3 and the finite bit test

**Passed.** The [signed sum](../../NormalityChecker/GlobalArithmeticBounds.lean#L1133) at $k=4t+\rho$ has the prescribed parity sign. At $k=-m-1$, replacing each factor by its negative reverses the $2n$ factors and leaves the product unchanged, while the outer sign changes. Termination is at $n=m$ there. The extension therefore agrees with $Q_{-m-1}=-Q_m$.

In any $2n$ consecutive constants, $n$ contribute a factor of 2 and at least $\lfloor n/2\rfloor$ a second factor, including a zero constant whose polynomial is $4t$. Subtracting $v_2(n!)=n-s_2(n)$ leaves $B_n=\lfloor n/2\rfloor+s_2(n)$ coefficientwise. The values at $5,6,7$ are $4,5,6$, and $B_n\ge5$ for $n\ge8$. Since $B_n\to\infty$, the series converges in the coefficient norm and its tail from $n=5$ is zero modulo 16.

I independently evaluated the truncated integer sum through $n=4$ at $t=0,\ldots,8$ and used Newton forward differences to recover the degree-eight polynomials. In increasing degree, the coefficients of **$3P_\rho$** are

~~~text
0       3  -120    -176    2240     2592    -8704    -9216    8192   8192
1       3  -168    -800    1920    10208     4608   -19456  -24576  -8192
2      21  -360   -3488   -5120    17952    64000    76800   40960   8192
3     213   168  -14800  -82880  -194592  -240128  -162816  -57344  -8192
~~~

Thus the exact **truncated** linear coefficients $p_{\rho,1}$ are $-40,-56,-120,56$, all of valuation 3. The higher minima are $4,5,5,4$. For the infinite coefficients $c_{\rho,j}$ the conclusion is congruence modulo 16, sufficient for the same linear valuation and higher valuations at least 4. N273–282 makes this distinction. S967 should label its output $p$.

Factoring $r-s$ out of the series difference leaves the linear coefficient plus a convergent element of $16\mathbb Z_2$. Its valuation is exactly 3, so for all $k\equiv l\bmod4$,

$$
v_2(Q_k-Q_l)=3+v_2((k-l)/4)=1+v_2(k-l).
$$

This includes equality with $v_2(0)=+\infty$, the initial values $1,1,7,71$ and the reflected indices. For instance the four differences at distance 4 starting at $0,1,2,3$ all have valuation 3. I checked all 125000 like-class pairs $-501\le l<k\le500$. Comparing with $l=0,1,-2,-1$ respectively gives the two floor formulas in N257–258. The opposite sign has valuation 1.

Modulo $2^m$, equal values in a class correspond exactly to $t$ equal modulo $2^{m-3}$. The coset has that cardinality, so the map is bijective even for $m=3$. A period in $k$ must preserve the pattern $1,1,7,7\bmod8$, hence be divisible by 4. The isometry then forces divisibility by $2^{m-1}$, which suffices. I also checked full periods by the recurrence for $11\le m\le15$ in addition to S's $3\le m\le10$.

**m5, missing finite bridge.** For $\lambda=1/2$, $g\ge v/3$, $w\ge v/2$, so $g-h\ge(v+w)/18-1-\log_2 3$. With $B=\operatorname{bitlen}(Q_{k'})$, $v+w\ge2(B-1)$ and $B\ge243$ for $k'\ge41$. Hence $g-h\ge\lfloor(B-1)/16\rfloor-2$. For the other endpoint, the [all-start binary cap recorded at OB-15](../../docs/benchmarks/occurrence-benchmarks.toml#L308) gives $g\le u+1$, $w\le v+1$, so $v\ge B-3/2$ and $g\le(v+1)/2$. Balance and $Q_{k'+1}\le(4k'+3)Q_{k'}$ give $3v/4<B+11$ for $k'\le500$. Thus $3\le g\le B$ throughout this range. The actual integer range for $v+w$ at $41\le k'\le500$ is 485 through 9544 by squaring $Q_{41}$ and $Q_{501}$. The quoted 9522 is conservative.

A separate run grouping on the 1102734 bits confirmed the maximum 19 at $k=301$, bits 318–336 all one. The centered drop cannot exceed the longest run, and S's exhaustive centered test attains 19 at $g=337$. For $41\le k'\le500$ even the longest run is at least 3 below the coded threshold in every case. This is a `Finite certificate` only.

# Exposition and organization

The endpoint argument is easy to follow because it separates early endpoints, noncoincidences and coincident reduced fractions. Keep that same separation in the table. For n1, state $g\in\mathbb Z$ explicitly. With real multipliers $b=2,Q=2^{12},G=2,j=13$ allows all thirteen $i=0,\ldots,12$, exceeding nine pairs. The intended divisibility argument already uses integrality. Replace the maximum over possibly empty sets by an existential condition and use $\lceil j-K\rceil$ comparisons for a real threshold when positive. In N106 restrict the smaller window to $0<\epsilon\le1/2$ or invoke monotonicity from $K=0$. In N107 allow the implied constant to depend on fixed $c$. For n2 the strip is $\Theta_b(\log n)$, with leading constant $1/\log\beta(b)$.

# Claim and scope assessment

**Evidence.** The `Kernel-verified` inputs include the [determinant](../../NormalityChecker/ClassicalDigitObstructions.lean#L36), [error inequality](../../NormalityChecker/ClassicalDigitObstructions.lean#L193), signed sum, [3-adic identities](../../NormalityChecker/ComplementaryRadixBounds.lean#L1473) and [private half-integer lemma](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592). I inspected the statements, including the one-index shift. The six-base tail statement correctly separates `Lean-supported paper proof` for $2,3,4,6$ from `Paper proof` for $5,10$ via the 5-adic argument, both depending on a `Finite certificate`. New general deductions remain on paper. N196 needs the qualifications in M5. No conditional obstruction or finite digit sample establishes a benchmark. Git showed no benchmark changes. BC-16 normality/discrepancy, the stronger superlogarithmic binary target, prescribed ternary recurrence, $\mu_*<2$ and cost divergence stay `Open`. OB-15 already records infinite occurrence of both binary digits.

**External input, comparison only.** On 2026-12-13 I checked the primary theorem statements and their translation. [C. S. Davis, *Rational approximations to e*, Theorem 1(2), p. 498 (1978)](https://doi.org/10.1017/S1446788700021480) gives the eventual lower bound on $q\|qe\|$ of order $\log\log q/\log q$. E2 (5) then gives N154 after inversion. For the nonperiodic fractional digits of $e$, the irrationality exponent is 2 and $r(n)=n+r_0(n)$. [Bugeaud and Kim, *A new complexity function*, v3, Theorem 4.2, p. 9](https://arxiv.org/pdf/1510.00279v3#page=9) gives $\liminf r(n)/n\ge2$. Their [*On the b-ary expansion of a real number whose irrationality exponent is close to 2*, v2, Theorem 1.4, p. 3](https://arxiv.org/pdf/2510.02059v2#page=3) gives the $8/7$ and $(1+\sqrt2)/2$ complexity comparisons. These match N154–155. No source copies were retained.

## Windows reproduction and independent verifier audit

I captured raw subprocess bytes from the repository root under Windows 11 build 26300, AMD64, CPython 3.13.13 (Anaconda). There was no random sampling. Inputs were sampled immediately before replay, between runs and after the optimized run.

| Input | Stage | Bytes | LF | CR | SHA-256 |
|---|---|---:|---:|---:|---|
| N | Before | 49808 | 339 | 0 | `3ceb6ab026460a1452828bb858b5c07707612a58f506dbb80235ab371a34ec68` |
| N | After both | 49808 | 339 | 0 | `3ceb6ab026460a1452828bb858b5c07707612a58f506dbb80235ab371a34ec68` |
| S | Before | 53353 | 1289 | 0 | `d88de9453d6c872de065f222d58c3245e894f7ec2978e4a461012cbbc013cbec` |
| S | After both | 53353 | 1289 | 0 | `d88de9453d6c872de065f222d58c3245e894f7ec2978e4a461012cbbc013cbec` |

~~~powershell
python -I -B scripts/phase65_w2_ex_e2e3_neon.py
python -I -B -O scripts/phase65_w2_ex_e2e3_neon.py
~~~

| Mode | UTC start | Seconds | Exit | Stderr bytes | Stdout bytes | LF / CR | Exact checks |
|---|---|---:|---:|---:|---:|---|---:|
| Ordinary | 13:24:49.781 | 7.725 | 0 | 0 | 3604 | 33 / 0 | 1815129 |
| Optimized | 13:24:57.506 | 7.352 | 0 | 0 | 3604 | 33 / 0 | 1815129 |

Both runs completed. Both stdout streams are byte-identical pure-LF ASCII with SHA-256 `00dbdcf81eb46e85b427c39618dcaf2aa21cb55588d361a56d78552cc3d393e2`. Both stderr streams are empty with SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. The intervening target fingerprints also matched.

My separate `ast.parse` and `ast.walk` over the raw script visited 10555 nodes. Float/complex constants, constructors, names, attributes, `ast.Div`, `ast.Assert` and `ast.Pow` each counted zero. The two-argument `pow` is guarded by a nonnegative integer exponent check. The three-argument call performs modular inversion. The guard's twelve negative fixtures and live failure checks run in both modes. The exact factorial enclosure through 2200, strict endpoint rounding and sign checks support the digit and nearest-integer tests. The total counts successful calls to `check`, including guards. Some mathematical cases contribute multiple checks.

**m2, reproducible discrepancy.** At $j=2$ the loop has no $i$ with $i^2\ge j$ and $i<j$. Its sentinel $-1$ nevertheless passes $-1\ge2-K$ for $K=4,8$. In S575 require `i_min < j and best_L_j >= j - K_cut` or use an explicit witness flag. Direct enumeration of eligible starts using the independent digits gave the following counts for $K=0,2,4,8$.

| Base | Correct endpoints | Pairs, unchanged |
|---:|---|---|
| 2 | 0, 2, 5, 7 | 0, 2, 7, 22 |
| 3 | 0, 1, 3, 8 | 0, 1, 4, 19 |
| 4 | 0, 0, 2, 8 | 0, 0, 3, 20 |
| 6 | 0, 0, 3, 7 | 0, 0, 4, 19 |
| 10 | 0, 0, 2, 6 | 0, 0, 3, 17 |
| 7 | 0, 0, 2, 7 | 0, 0, 3, 18 |

**m6, coverage.** S671–676 repeats $7=Q_2$ and $1001=Q_4$, giving 608 visits to 544 distinct triples. Independent enumeration of all 544 gave minimum slack 1 and maximum pair ratio $5/12=15/36$. An additional 450 small cases included $Q=1$ and $G=1$. The split into 17 unit and 8 non-unit primes in [C4] uses direct odd-prime tests and parity for 2. The 2248 row tests are $2\cdot281\cdot4$ choices of base, start and displacement, covering 562 base/start combinations. Independent [D2] enumeration found 32 signed tests on **11** distinct $(b,n,t,r)$, four binary and seven ternary, with no failure. S1169 stops before $t=900$, so [F2] checks 200 internal rows and 199 successor shadow pairs. Its last pass and first failure agree with the stated hybrid control. [F1] checks the constructed packet scales over $320\le j<600$ and [F3] counts finite word pairs at 300, 600, 1200. The reported Fibonacci counts 112, 212, 556 versus three zeros for binary $e$ are confined to those prefixes.

# Questions for the authors

None needed to reproduce these findings. A stronger version of Corollary 3.4 would need a proof controlling the balanced index and the simultaneous residue constraints.

# Suggested revisions

First narrow Corollary 3.4, split Corollary 3.2 and correct the implications in Propositions 2.1–2.2. Then revise the four regime rows and numerical labels, repair [C2], and rerun both modes to update the script and output hashes. Preserve the verified principal bounds and the failed unrestricted branches. The two audited targets were left untouched.

# Overall assessment

**Revise.** The main positive results have independent mathematical support. The current receipt is reproducible, but it also reproduces the erroneous endpoint counts. The exact isometry settles the image question for one column. The stronger claims about exclusion methods and balanced preimages require substantial revision.
