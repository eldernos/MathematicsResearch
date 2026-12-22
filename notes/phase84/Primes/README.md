# Phase 84 F · Short dyadic revisits in half-prefix prime pools

**PAUSE.** The full-permanent bound below reduces the Phase 83 target to counting low-loss shifts of an explicit modular statistic. The count is small for most full-period CRT seeds, including after a common random dilation of the prescribed seeds. The uniform count for the prescribed seeds remains open. [Phase 84 dispatch, §F](../../../docs/phase84-dispatch.md#f--prime-pool-revisit-bound) · [GF-612, §6](../../phase83/Primes/README.md#6-first-missing-lemma)

| Claim | Evidence |
| --- | --- |
| Full adjacent-matching bound and all-cut reduction | Paper proof |
| Joint CRT mask counts, full-period tail, and randomly dilated seed bound | Paper proof |
| Numerical insufficiency of block escape and CRT rarity alone | Paper proof, abstract CRT model |
| Simultaneous pair and terminal-slot cases, short-orbit revisit ratios, and exact modular and coupled identities | Finite certificate |
| Uniform short-orbit bound at the prescribed seeds | Open |

## 1. Full-permanent reduction

Set $\kappa=k-1\ge3$. The pools $\mathcal P_{\kappa,v}$ consist of all primes in the binary class with the same initial $\lfloor\kappa/2\rfloor$ bits. Put $m_v=|\mathcal P_{\kappa,v}|$, $s_v=\lfloor m_v/2\rfloor$, $E_v=\kappa\sum_{w>v}m_w$ and $g_\kappa(p)=2^{2\kappa-1}(2^\kappa-1)/p$. Write $\|x\|$ for the distance to the nearest integer. At frequency $\xi$ use all $s_v$ disjoint adjacent slot pairs, indexed from the last pair by $j=0,\ldots,s_v-1$. Define

$$
\mu_v(\xi)=\sum_{j=0}^{s_v-1}\frac{1}{\binom{m_v}{2}}
\sum_{\{p,r\}\subset\mathcal P_{\kappa,v}}
\mathbf 1\{\|\xi 2^{2\kappa j}(g_\kappa(p)-g_\kappa(r))\|\ge1/4\},
\qquad L_q(A)=\sum_v\min(1,\mu_v(q2^{A+E_v})).
$$

Use $\mu_v=0$ for $m_v<2$. All terms can be evaluated by integer modular arithmetic and rational addition. Let $X_v$ count the indicated far swaps for one uniform slot assignment. Then $\mathbb E X_v=\mu_v$. For two different slot pairs the four assigned primes are sampled without replacement. For two independently sampled ordered pairs, the probability of disjointness is $(m_v-2)(m_v-3)/(m_v(m_v-1))$. Conditioning on disjointness increases the probability of the joint far event by at most the reciprocal, which is at most $6$ for $m_v\ge4$. Thus $\mathbb E X_v^2\le\mu_v+6\mu_v^2$. This inequality also holds when there is at most one swap.

The average over the disjoint-swap orbit has modulus equal to a product of absolute cosines. Each far swap contributes a factor at most $1/\sqrt{2}\le4/5$. Hence $|\Psi_{\kappa,v}(\xi)|\le\mathbb E(4/5)^{X_v}$ by the triangle inequality. Bernoulli's inequality gives $(4/5)^x\le 4/(4+x)$ for integer $x\ge0$. Applying Cauchy–Schwarz to $\sqrt{X_v/(4+X_v)}$ and $\sqrt{X_v(4+X_v)}$ gives, for $\mu_v>0$,

$$
1-|\Psi_{\kappa,v}(\xi)|\ge\mathbb E\frac{X_v}{4+X_v}
\ge \frac{\mu_v^2}{4\mu_v+\mathbb E X_v^2}
\ge\frac{\mu_v}{5+6\mu_v}\ge\frac{\min(1,\mu_v)}{11}.
$$

The last bound also holds when $\mu_v=0$. The full class product is at most $\exp(-L_q(A)/11)$. Put $b=44\log k$ with the natural logarithm. For every $q\ge1$ and every $\ell\ge1$ we obtain

$$
\mathcal A_\kappa(q;\ell)
\le \frac{\#\{0\le A<\ell:L_q(A)\le b\}}{\ell}+ k^{-4}.
$$

Consequently an $O_h(\ell/k^3)$ count for $q=h(2^d-1)$, $1\le h\le8$, $1\le d<k^3$, and $\lfloor2^k/k^5\rfloor\le\ell\le k m_k$ suffices. Here $m_k$ is the number of primes of binary length $k$. This count includes every shift. Phase 83 (2.4) retains the active kernel from the pools meeting $t$ through $t+d$, with the true incoming offsets. When both shifts lie in class $k$, the completed class $\kappa$ factors have the frequencies above by (2.5). The bound applies through a partial active pool and at a cut inside a slot. Class-straddling lags retain their separate treatment in Phase 83 (3.5). [Coupled factorization](../../phase83/Primes/README.md#21-global-coupled-correlation-factorization-across-partial-pools-and-un-dilated-active-pool-contraction)

For each coprime nonsingleton pool, Phase 83's $2\kappa-1$-shift escape applies to every pair in every row, with the row exponent absorbed into the starting shift. Over every such window $I$, $\sum_{A\in I}\mu_v(q2^{A+E_v})\ge s_v$, so $\sum_{A\in I}L_q(A)\ge R(q)$, where $R(q)$ counts those pools. This controls total loss inside a window. The open count concerns how often that loss can concentrate on a small subset of shifts over many windows. [Phase 83, Theorem 2.2](../../phase83/Primes/README.md)

## 2. Full-period counts and short-orbit barrier

Fix the slot assignments in all pools. The far test in a row has the form $\|q2^A c/n\|\ge1/4$, where $c/n$ is the reduced fraction for that row including the exponent $E_v+2\kappa j$. Its odd denominator $n$ divides $pr$ and is at least $5$. Indeed, $p\ne r$ and at most one of those primes divides $2^\kappa-1$. All row denominators are pairwise coprime because the rows use disjoint primes. A uniform full-period residue modulo $D_\kappa=\prod_{p\in\mathcal P_\kappa(2)}p$ therefore produces independent uniform reduced row residues. At one shift the near count is $1+2\lfloor n/4\rfloor$, so the near fraction is at most $3/5$.

For a finite set of test shifts $J$, each row gives a mask of which shifts in $J$ are far. Its integer histogram is obtained by testing $2^A x\bmod n$ for $x=0,\ldots,n-1$, with $A\in J$. The joint histogram factors across rows by CRT, with a common multiplicity $D_\kappa/\prod n$. Within each pool, combine row masks by union to record shifts with any far swap. Summing the numbers of set bits in these pool masks gives the total number of failing pool-shift pairs. Thus the joint count is computable from row histograms even when the time coordinates within each row are dependent.

For any $b>0$, whenever $L_q(A)\le b$ holds for all $A\in J$, the expected number of failing pool-shift pairs over the common random slot assignments is at most $|J|b$. This follows from $\mathbb P(X_v\ge1)\le\min(1,\mu_v)$. Markov's inequality gives probability at least $1/2$ of at most $2|J|b$ failures. The resulting upper bound on the full-period measure of simultaneous low loss at $J$ is twice the slot-assignment average of the corresponding CRT mask fractions.

At one shift a useful closed bound follows. Let $R$ be the number of nonsingleton pools. For a fixed assignment and a uniform full-period seed, a pool passes all rows with probability at most $(3/5)^{s_v}$. If $Y$ counts failing pools, independence gives $\mathbb E 2^{-Y}\le(4/5)^R$. Therefore $\mathbb P(Y\le2b)\le2^{2b}(4/5)^R$. Averaging over assignments and using the preceding low-loss implication yields

$$
\mathbb P_{q\bmod D_\kappa}(L_q(A)\le b)\le 2^{1+2b}(4/5)^R.
$$

In particular, a union bound over $\ell$ shifts multiplies this bound by $\ell$. There is also a version uniform over the prescribed modes and lags when the seed is $\lambda h(2^d-1)$ for a common uniform $\lambda\bmod D_\kappa$. For each $h,d$, discard the pools meeting any prime divisor of $h(2^d-1)$. There are at most $B=\lceil(k^3+3)/(\kappa-1)\rceil$ discarded pools, because these prime divisors are at least $2^{\kappa-1}$. On the retained prime coordinates multiplication by $h(2^d-1)$ preserves uniformity. Removing pools only decreases the loss. The fraction of multipliers with any low-loss shift at $b=44\log k$ among all $1\le h\le8$, $1\le d<k^3$, and $0\le A<k m_k$ is at most

$$
\min\{1,\ 8 k^3(k m_k)\,2^{1+2b}(4/5)^{\max(0,R-B)}\}.
$$

Outside this exceptional set the class product is bounded by $k^{-4}$ at every tested shift. The multiplier required by GF-612 is the fixed value $\lambda=1$.

**Barrier to combining the two estimates as numerical inequalities.** Fix a block length $M\ge2$, an observation length $\ell\ge M$, and any desired rarity $\eta>0$. Take distinct primes $P_i>\max(2^\ell,(\ell+1)/\eta)$ and define functions on the corresponding residue groups. Set $f_i(0)=1$, and set $f_i(2^a\bmod P_i)=1$ for $0\le a<\ell$ with $a\not\equiv0\pmod M$. Set $f_i=0$ elsewhere. The order of doubling exceeds $\ell$, so there is no ambiguity. Every $M$ consecutive shifts from any unit hit a zero in each coordinate. The full-period mean of the squared product is at most $\eta^R$ by CRT, where $R$ is the number of coordinates. Yet at the seed $1$ the short mean is $1-\lceil\ell/M\rceil/\ell$. These are abstract CRT factors supported on selected orbit points. The construction leaves open the revisit count for the prime-pool statistic $L_q$.

## 3. BA-332 and finite replay

The checker constructs the Phase 83 simultaneous terminal-pair CRT frequency, with the pool suffix offsets included, at widths $8$ and $10$. It checks every terminal pair through $\lfloor9\kappa/8\rfloor$ and finds a far deeper swap at shift zero in each class. It separately constructs the pigeonhole CRT witness at terminal width three and checks the signed-coordinate and phase-radius bounds. These tests illustrate why the terminal-pair obstruction cannot be substituted for a bound on the full matching. For the arbitrary width-$8$ CRT frequency, the full-matching loss is at most $1$ on 10 of 387 shifts, all in the first of 26 blocks. The width-$10$ frequency has zero such shifts among 1,507. The arbitrary CRT frequencies and the three prescribed-seed samples have separate rows in the output.

The two-pool test enumerates the reduced CRT period of a fixed matching with one row per pool. It factors the three-time masks at shifts $0,9,18$ and compares the complete histogram to direct residue enumeration. One row loses its Mersenne prime from its reduced denominator. Both rows are near at all three times for 51 of 12,673 full-period residues. The matching test on the $q=1$ short orbit has zero such hits in 24 starting shifts. These ratios count fixed-matching events. The other orbit checks count the aggregate loss $L_q$, including truncated final blocks, and check the sliding escape inequality in every clean pool. The small coupled test uses reversed orders in the actual pools, all intra-class shift pairs and all eight modes. It checks the exact phase split with 2,096 partial end cuts among 2,400 identities. All computations use integers or exact rational arithmetic. [Checker](check_revisits.py) · [Inputs](inputs.json) · [Expected output](expected_output.txt)

The finite cases carry no asymptotic claim at the macroscopic lengths for $k\ge23$. The bounds concern the random within-pool permutation model. Increasing natural prime order is deterministic, and the Copeland–Erdős decimal (`BC-48`) uses a different construction. Discrepancy, dimension, natural-order statements, and benchmark statuses retain their Phase 83 status. Cross-model review is internal and is not independent human peer review.

### Hail replay receipt

On 2026-12-22 at 03:45 UTC, `ssh -o BatchMode=yes hail` ran the checker on Linux 7.0.0-43-generic x86_64 with Python 3.14.4. The private `umask 077` directory `/tmp/p84_F.cRLc7M` was created by `mktemp -d /tmp/p84_F.XXXXXX` and removed by the exit trap. A separate SSH call confirmed cleanup. Both `python3 -I -B check_revisits.py` and `python3 -I -B -O check_revisits.py` exited successfully. `cmp` confirmed that both outputs were byte-identical to each other and to `expected_output.txt`. All three files had SHA-256 `0a54f8ffa1dd9cc8c9727a2dc231e3346abd6e8d5c29850da7636d8b8f6a2c59`.
