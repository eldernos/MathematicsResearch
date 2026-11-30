# Exact arrivals for words in squarefree-index Lambert series

**Conditional word theorem and paper-proof obstruction.** Fix integers $k\ge1$, $\ell\ge2$, a binary word $w$ of length $\ell$ with at least two 1s, and $7/12<\alpha\le1$. In the marked-prime construction for

~~~math
E^*(2^k)=\sum_{a\ge1}\frac{\mu^2(a)}{2^{ka}-1}
        =\sum_{a\ge1}2^{-(ka-\omega(a))},
~~~

one exact arrival is supplied by the designated prime incidence. A single lower bound, (1) below, for the remaining exact arrivals together with truncated avoidance would give $\gg_{k,w,\alpha}H$ occurrences wholly within every sufficiently late window of length $N^\alpha\le H\le N$ after binary place $N$. The existing prime-bank comparison gives the required residual upper bound on that same event, including for several designated offsets. It gives a positive lower bound for the corresponding truncated event. The passage to the exact lower bound remains open in this argument. There is also a finite obstruction to using only a common bound on the omitted counts, even with one exact anchor and with freedom to move the read position. These are written deductions. Cross-model review is not independent human peer review. [Author proof at commit 803f685](https://github.com/eldernos/MathematicsResearch/blob/803f685c8063f902cf4ca5919f03a257dafffd40/notes/phase34/marked-lambert.md) · [Prime-bank comparison](../phase33/mira-audit.md#weighted-prime-counts-with-a-polynomial-terminal-cutoff) · [Many-source collision argument](../phase33/e-star.md)

## The exact event and the missing lower bound

Write $d_0,d_1,\ldots,d_r$ for the distinct positions of the 1s in $w$, where $r\ge1$. Let $x_w=\sum_{i=0}^r2^{-d_i}$ and $\delta=2^{-\ell}$. A source whose true arrival column is $n-1+d_i$ contributes exactly $2^{-d_i}$ at shift $n-1$. The binary cylinder is $[x_w,x_w+\delta)$. With all these sources in place, a complementary sum of fractional parts in $[0,\delta)$ suffices, including for the last cylinder.

Use the author incidence family $b=km\le N^\theta$, $m$ squarefree, $(m,M)=1$, $n=bp-j_0$ with $p$ prime and $j_0=\omega(m)+d_0$. Here $M$ contains $2k$ and may exclude other fixed primes, and $\theta>0$ satisfies the author restrictions relative to $\alpha$. Set $T=\log\log N$. Clip $j_0\le CT$, take $J=\lceil C'T\rceil$ as in the author proof, and write $\mathbb P_{\rm inc}$ and $\mathbb E_{\rm inc}$ for normalized uniform counting over the pairs $(m,p)$ in the window. Conditional on $b$, the primes run over an interval at height $X\asymp N/b$ of length $H/b$. The author calculation gives a positive limiting incidence intensity per start and a bounded second moment of the number of incidences per start. The designated source $a=mp$ has exactly $\omega(m)+1$ distinct prime factors, so it contributes $2^{-d_0}$.

For $j\ne j_0$ put $g_j=(b,j-j_0)$, $\xi_j=(n+j)/g_j$, and let $U_j$ count the eligible prime divisors of $\xi_j$ through the bank cutoff $X^c$. Write $B_j=j+1-U_j$. At a physical source $k\mid n+j$ put $D_j=j+1-\omega((n+j)/k)$. Its fractional part at shift $n-1$ is $C_j=2^{-D_j}$ if $D_j>0$ and is zero otherwise. Set $C_j=0$ at columns with $k\nmid n+j$. For the additional selected offsets use

~~~math
\mathcal J_b=\{j\ne j_0:0\le j\le J,\ |j-T|\le\sqrt T,\
                    j\equiv j_0\bmod k,\ g_j=k\}.
~~~

At these offsets $\xi_j=(n+j)/k$. If $R_j$ counts its prime divisors above $X^c$, then $D_j=B_j-R_j$ exactly. The eligible tests count all prime divisors through $X^c$. A root $p\equiv0$ at a tested prime cannot contain a prime in the sampling interval, and a prime dividing the stripped slope has no root. In particular, $R_j\ge0$ and $R_j\ll_\theta c^{-1}$ deterministically by size.

Fix a large integer $W$ and let $L=e^{20W}$, $M_W=\lceil e^{50W}\rceil$. The central strip is $I_b=\{0\le j\le J:j\ne j_0,\ |j-T|\le L\sqrt T\}$. For an ordered tuple $\mathbf j=(j_1,\ldots,j_r)$ of distinct members of $\mathcal J_b$, let $S$ be its underlying set and define

~~~math
\mathcal A_S=\{|B_j|>W\text{ for all }j\in I_b\setminus S\},
\qquad
E_{\mathbf j}=\mathcal A_S\cap\bigcap_{i=1}^r\{D_{j_i}=d_i\}.
~~~

Put $P_{0,W}=\exp(-(2W+1)\Pr(|G_0|\le L))$, where $G_0$ is standard normal. This is the limiting Gaussian avoidance mass on $I_b$ even after deleting any fixed number of sites. In particular $P_{0,W}\ge e^{-4W}$. The missing estimate is the following for some $a_*>0$ independent of $W$, along arbitrarily large fixed integers $W$.

~~~math
\liminf_{N\to\infty}\ \inf_{N^\alpha\le H\le N}
    \mathbb E_{\rm inc}\sum_{\mathbf j}1_{E_{\mathbf j}}
\ \ge\ a_*P_{0,W}. \tag{1}
~~~

Here and below the limit in $N$ is taken after fixing $W$. One may replace $a_*$ by a positive $a_*(W)$ provided it dominates $(1+\log(W+2))^{2r+2}/W$ by an arbitrarily large factor along the chosen $W$, and the simultaneous exterior trim below is negligible compared with $a_*(W)^2P_{0,W}^2$ divided by the tuple second-moment bound.

## The truncated lower bound and the role of omitted primes

The truncated analogue of (1) holds if $\{D_{j_i}=d_i\}$ is replaced by $\{B_{j_i}=d_i+u_i\}$ for any vector of nonnegative integers $u_i$ fixed with $W$. To see the supply of admissible sites, choose $M$ to exclude the primes through a sufficiently large fixed $P$. Write $\lambda_\infty$ for the author's limiting incidence intensity. Its Euler factors give $\lambda_\infty\gg_{k,\theta}1/\log P$. The unnormalized incidence intensity of $q\mid m$ is $O_{k,\alpha,\theta}(1/q)$ with a constant independent of $P$, by the uniform prime count per cofactor and the harmonic upper bound on multiples. In the strip of width $2\sqrt T$, there are $2\sqrt T/k+O(1)$ offsets in the correct residue class. Apart from $j_0$, each prime $q\mid m$ can disqualify at most $2\sqrt T/(kq)+1$ of them, and only $q\le J$ can do so. The expected fraction lost is therefore

~~~math
\ll_{k,\alpha,\theta}\lambda_\infty^{-1}
   \left(\sum_{q>P}\frac1{q^2}+\frac{1}{\sqrt T}\sum_{q\le J}\frac1q\right).
~~~

Choose $P$ large and then let $N$ grow. A fixed positive proportion of the incidence mass has $\gg_k\sqrt T$ choices for each tuple entry. On these sites, the Gaussian atom at $j_i+1-d_i-u_i$ is $\gg T^{-1/2}$ with an absolute constant for each fixed $W$ and late $N$. The lower Bonferroni comparison with these $r$ stipulated atoms gives a lower bound of half $P_{0,W}$ times the product of their Gaussian atoms, uniformly in the tuple, for large $W$ and then large $N$. In its alternating sums only the other sites contribute forbidden hits. The Gaussian remainder and the arithmetic comparison errors are bounded as detailed below for the upper comparison. Summing proves the truncated analogue.

The exact decomposition instead requires $R_{j_i}=u_i$ on each stipulated atom, and sums the joint weights over all such vectors. Even the one-offset formula includes the conditional factor

~~~math
\Pr_b(\mathcal A_{\{j\}},D_j=d)
 =\sum_{u\ge0}\Pr_b(\mathcal A_{\{j\}},B_j=d+u)\,
      \Pr_b(R_j=u\mid\mathcal A_{\{j\}},B_j=d+u).
~~~

Terms with zero first factor are omitted. The Gaussian weights in this sum vary by $1+o(1)$ in relative terms for bounded $u$ on the selected strip. The conditional factors in the sum concern different events. Their sum need not approximate one.

For a precise obstruction to that deduction, keep the truncated model and every tested residue. Let $P_j$ be the count of tested supplementary prime divisors above $X^c$. Add a hypothetical untested count $H_j=1$ on $B_j-P_j=d$ and zero elsewhere. Then the completed deficit $B_j-P_j-H_j$ misses $d$ identically, while all truncated atoms and tested-prime comparisons are unchanged. The extra count is uniformly bounded, as required of the primes above the last tested cutoff. For several desired deficits, use the first nonnegative displacement placing $B_j-P_j-H_j$ outside their set. The displacement is at most the size of the set. These are countermodels to a deduction from the atom comparisons and displacement budgets. They make no assertion about which assignments can come from actual factorizations.

Even an unconditional exact-hit lower bound would leave a separate issue. In the one-offset version set $H_j=1$ only on $\{B_j-P_j=d\}\cap\mathcal A_{\{j\}}$. In the independent Gaussian atom model with a separate supplementary bank, $\mathcal A_{\{j\}}$ is independent of $(B_j,P_j)$. At fixed $W$ the supplementary count has bounded mean uniformly in $N$ and $j$. The Gaussian maximum bound and its uniform asymptotic at bounded translations show that $\Pr(B_j-P_j=d)=(1+o(1))\gamma_t(j+1-d)$ on the selected strip. The unconditional summed exact-hit mass therefore retains the positive fraction $1-P_{0,W}+o(1)$ of that Gaussian mass, while the same-event sum vanishes. Thus first and second moments and approximate per-deficit Gaussian weights for the tested counts cannot give (1).

## Residual trimming on the exact event

The existing upper comparisons suffice here without a new estimate for true-count atoms. Use the bank proof with $Q$ the even Bonferroni order in $[100W,100W+2]$, provision for $Q+\max(2r,r+1)$ labels, and at most $2r+2$ supplementary tests. For $r=1$ these are the existing four tests. For fixed larger $r$, the proof allows the increase by shrinking the fixed supplementary exponent $\eta$ so that $(2r+2)\eta$ plus the bank exponent budgets fits the progression level. In the comparator, at most $2r+2$ deterministic increments replace trials at forced primes. In the bank induction the endpoint estimate uses $\mu+2r+2$ in place of $\mu+4$, where $\mu$ is the mean bound for that bank. Taking the final bank degree $R_{\rm bank}\asymp_r (Q+\max(2r,r+1))^2W^4$ with a sufficiently large constant gives the same exponentially small endpoint and propagated errors. The extra forced assignments per modulus are bounded by a fixed power of $\log X$ for fixed $r$, so arbitrary fixed log savings in the progression comparison still pay the summed remainder. The terminal cutoff exponent $c$ has $c^{-1}=W^{O_r(1)}$, with implicit constants allowed to depend on the window exponent. These changes give the cited atom bound with relative error $O(e^{-R_{\rm bank}})+o_{N;W}(1)$ in units of comparator mark mass times $T^{-q/2}$ for $q$ stipulated labels, and an additive error exponentially small in $T$ at fixed $W$. [Bank budgets and induction](../phase33/mira-audit.md#weighted-prime-counts-with-a-polynomial-terminal-cutoff)

Let $P_j$ count prime divisors of $\xi_j$ in $(X^c,X^\eta]$, with $W$ large enough that $c<\eta$, and put $G_j=\Omega(g_j)$. At a selected site $R_j\le P_j+C_\eta$ for a fixed constant $C_\eta$, because $\xi_j\ll N$ and $X\gg N^{1-\theta}$. At an arbitrary physical source with $j\ne j_0$, multiplication by $g_j$ and division by $k$ change the distinct-prime count by at most $\omega(g_j)+\omega(k)$ in absolute value. It follows that $|D_j-B_j|\le G_j+P_j+O_{\eta,k}(1)$. If $B_j=v\ne0$, split according to whether this error is less than $|v|/2$. With smaller error the term is integral for $v<0$ and geometrically small for $v>0$. Thus

~~~math
C_j\ll_{\eta,k} 2^{-|v|/2}+(1+G_j+P_j)^2/v^2 .
~~~

On $\{D_{j_i}=d_i,\ R_{j_i}=u_i\}$ one has the fixed truncated atom $U_{j_i}=j_i+1-d_i-u_i$. To upper bound this event on the prescribed atom one can charge $O_\eta(1)(1+P_{j_i})^2/(1+u_i)^2$. Indeed the quotient with $1+P_{j_i}+C_\eta$ in the numerator is at least one on the event. Multiply these inequalities over the selected sites and the cost bound at a distinct residual site $j$. The resulting positive mark, after extracting the deficit weights, is bounded by a fixed multiple of

~~~math
Z_{S,j}=(1+G_j+P_j)^2\prod_{i=1}^r(1+P_{j_i})^2 .
~~~

It uses at most $2r+2$ tests. Its comparator mass $z_{S,j}$ is

~~~math
z_{S,j}\ll_{k,\eta,r}(1+G_j)^2(1+\log(W+2))^{2r+2}.
~~~

In each coordinate the sum of probabilities of eligible tests is at most $\sum_{X^c<q\le X^\eta}1/(q-1)=O(1+\log W)$. A repeated test of a prime at one coordinate is a single test. At different labels the same prime in this range cannot hit both, since it exceeds all shift differences. Dropping compatibility restrictions between distinct primes gives the stated upper bound. No test of a repeated prime power is needed for the squarefree coefficient.

Write $\gamma_t(a)=(2\pi t)^{-1/2}\exp(-(a-t)^2/(2t))$, $t=\log\log X$. For $W<|v|\le M_W$ and stipulated truncated atoms $U_{j_i}=a_i$, the marked Bonferroni upper comparison at a distinct $j\in I_b$ has Gaussian main term bounded by

~~~math
2P_{0,W}\,z_{S,j}\,\gamma_t(j+1-v)\prod_{i=1}^r\gamma_t(a_i).
~~~

The deletion of $S$ is part of the definition of $\mathcal A_S$. Delete $j$ as well when stipulating $B_j=v$, since $|v|>W$. The remaining Gaussian model has forbidden probabilities $p_j=\sum_{|s|\le W}\gamma_t(j+1-s)$. Their sum is at most $3W$ for late $N$, their maximum tends to zero, and deletion of at most $r+1$ sites changes their product of complements by $1+o(1)$. The last Bonferroni term is at most $(3eW/Q)^Q$ times the stipulated Gaussian mass and the mark mass. The bank comparison errors after summing over all forbidden labels and deficits contribute at most

~~~math
\big(\exp[-R_{\rm bank}+O_r(Q\log(WL))]+o_{N;W}(1)\big)
      z_{S,j}\,T^{-(r+1)/2},
~~~

plus an additive error exponentially small in $T$ for fixed $W$. For each order $q$ in the forbidden labels, the number of tuples of such labels is at most $(O(L\sqrt T))^q$, canceled by the factor $T^{-q/2}$ from the atom comparison. The same calculation with $r$ stipulated atoms and no residual mark gives the two-sided comparison used for the truncated lower bound.

Sum over admissible tuples, their aliases $0\le u_i\ll c^{-1}$ with weights $(1+u_i)^{-2}$, and $j,v$ with weights $2^{-|v|/2}+v^{-2}$. The selected Gaussian mass sum is bounded uniformly by $O_r(1)$ for each alias vector by the $O(\sqrt T)$ site count and $O(T^{-1/2})$ maximum atom. The same holds for the selected part of the flat error weight. For the residual site, the incidence-averaged sum of $(1+G_j)^2\gamma_t(j+1-v)$ on the strip is $O_{k,M,\alpha}(1)$, uniformly in $v$, and the corresponding sum for the flat weight $T^{-1/2}$ is $O_{k,M,\alpha}(L)$ in the limit. Indeed $G_j\le\Omega(k)+\omega((m,j-j_0))$. Expand the square by a positive sum over squarefree $h\mid(m,j-j_0)$ with at most two prime factors. Summing first along the stride $j\equiv j_0\bmod h$ gives $O(1/h+T^{-1/2})$ for the Gaussian and $O(L/h+T^{-1/2})$ for the flat weight. Average using the incidence bound $O_{k,M,\alpha}(1/h)$ and $h\le J$ since $j\ne j_0$. This gives a convergent square-denominator sum and a vanishing error. In particular the estimate uses the ambient cofactor law before any exact-hit conditioning.

The geometric and quadratic deficit weights sum to $O(1/W)$. The alias weights have bounded sum in each coordinate. With the chosen bank degree, the flat error multiplied by $L$ is $o_W(P_{0,W})$. The additive errors vanish after the finitely many deficit and alias sums for fixed $W$ and the polynomially many site choices in $T$. Consequently

~~~math
\mathbb E_{\rm inc}\sum_{\mathbf j}1_{E_{\mathbf j}}
      \sum_{j\in I_b\setminus S} C_j\,1_{\{W<|B_j|\le M_W\}}
\ll_{k,M,\alpha,r}
  P_{0,W}\frac{(1+\log(W+2))^{2r+2}}{W}+o_{N;W}(1).
~~~

The upper bound retains the avoidance factor even though the exact lower bound is missing. Replacing the marked comparison by an unconditional estimate for the moderate-deficit residual would lose this factor.

## From (1) to distinct starts

Put $Z=\sum_{\mathbf j}1_{E_{\mathbf j}}$. For the second moment, drop avoidance. On two tuple events with $s$ distinct offsets, the intersection stipulates truncated atoms on those $s$ sites, with at most $(1+O_{\theta,k}(c^{-1}))^s$ alias vectors. Conflicting true targets at a shared offset give an empty intersection. The arithmetic maximum atom bound is $O_r(T^{-s/2})$ for late $N$ at each fixed $W$, and the number of pairs of tuples with this overlap is $O_r(T^{s/2})$. Thus $\mathbb E_{\rm inc}Z^2\ll_{k,\alpha,r}W^{O_r(1)}$. This is an upper estimate, independent of (1).

Assume (1) and take a sufficiently large $W$ along the stated sequence. Discard tuples whose moderate-deficit residual in the previous display is at least $\delta/2$. The weighted upper bound and Markov remove at most $a_*P_{0,W}/4$ in first moment for sufficiently large $W$ and then $N$. The remaining first moment is $\gg a_*P_{0,W}$. Cauchy–Schwarz gives incidence probability $\gg a_*^2P_{0,W}^2/W^{O_r(1)}$ of having at least one remaining tuple.

For the other residual terms it suffices to remove incidences, with no tuple weight. The author's unconditional exterior and far-tail bounds, together with its all-atom upper bound for $|B_j|>M_W$ within the strip, give total mean

~~~math
O_{k,M,\alpha,r}\!\left(L^{-1}+L(1+\log(W+2))^2/M_W\right)+o_{N;W}(1).
~~~

These bounds apply with the modified polynomial cutoff, since $\log(1/c)=O_r(\log W)$ and the exterior comparison uses its own fixed cutoff. The bound includes every such site except $j_0$, so it dominates the exterior and large-deficit complement for every tuple on that incidence. Markov at $\delta/2$ discards $O_{k,M,\alpha,r,w}(e^{-20W})+o_{N;W}(1)$ in incidence probability. This is smaller than the surviving probability for sufficiently large chosen $W$ since $P_{0,W}\ge e^{-4W}$. On the resulting event the total positive complementary sum is strictly less than $\delta$. The selected sources sum to the exact left endpoint. Finally the author incidence intensity and second moment convert positive incidence probability into $\gg H$ distinct starts by Cauchy–Schwarz. At most $\ell-1$ distinct starts are lost at the right edge. In particular (1) for $r=1$ suffices for every prescribed two-1 word, with the same window exponent. [Exterior and tail bounds](https://github.com/eldernos/MathematicsResearch/blob/803f685c8063f902cf4ca5919f03a257dafffd40/notes/phase34/marked-lambert.md#the-complementary-terms-on-the-retained-event)

## A finite obstruction to a bounded-displacement workaround

**Lemma.** Take a finite multiset of binary unit terms $2^e$, allowing repetitions and negative integer exponents. Protect at most one term. Each unprotected term may be independently multiplied by $1$, $2$ or $4$. There is a choice whose sum has no adjacent 1s in its terminating binary expansion.

To prove this, scale by one power of two so all exponents are nonnegative. First carry the input into its canonical binary digits, recording the disjoint groups of original units that form those digits. If a group contains the protected unit, leave that entire group unshifted. Each other group may be doubled or quadrupled as a whole. Decompose the canonical 1s into maximal runs of consecutive exponents. A run $[a,b]$ with movable lowest unit can be collapsed to the unit $2^{b+1}$ by doubling just its lowest unit, since its starting sum is $2^{b+1}-2^a$. If all units of the run are movable it can also be collapsed to $2^{b+2}$ by doubling every unit once more. The usual collapse to $b+1$ for each run yields gaps of at least two. It respects a protected exponent unless that exponent is the lowest of its run.

In the remaining case let the protected exponent be $a$ and its run be $[a,b]$. Leave $2^a$ in place. If $b>a$, collapse $[a+1,b]$ to $b+2$, and collapse each higher run with highest exponent $b'$ to $b'+2$. Collapse every lower run in the usual way. If the nearest lower output is at $a-1$, collapse that run one column higher, to $a$, and carry its unit with the protected unit to $a+1$. The next lower output is at most $a-3$. The first upper output is at least $a+3$ even when $b=a$. In the absence of an output at $a-1$ the protected unit can stay at $a$. All remaining gaps are at least two. This produces the required choices with individual exponent increments at most two.

In the arrival problem, an omitted-prime count moves a truncated arrival to the left by that count and thus increases its unit exponent. The lemma applies to any finite schedule of such arrivals, including a schedule with many units in the same truncated column and one prime-incidence anchor. Whenever the information used on the movable units permits arbitrary displacements in $\{0,1,2\}$, it permits a planted sum that misses $11$ at every read position. The choices also respect every total-displacement upper bound of at least twice the number of movable units. Pigeonholing the displacements may force a repeated true arrival within a large group, as in the Phase 33 collision proof. That repetition can coexist with the digit pattern constructed in the lemma. A zero complementary residual is compatible with a small-residual upper bound. Thus those two kinds of control alone cannot force $11$, even with a bounded search over read positions. The allowance of two matters. With an exact unit $8$ and movable units $1,2$ allowed to move by zero or one column, the possible sums are $11,12,13,14$, all of whose binary expansions contain $11$.

Two exact prime-incidence anchors would instead prescribe two true arrivals directly. In the author parameterization this imposes two prime conditions once the cofactors and their nonzero relative offset are fixed. The existing pair-of-incidences sieve gives an upper bound for that count. Neither it nor the bounded-omission collision argument supplies a lower bound with the remaining columns isolated. Estimate (1) isolates a sufficient arithmetic input with just one prime condition and leaves the second moment and residual estimates available from the current comparisons. [Pair sieve](../phase33/mira-audit.md#affine-prime-incidences-in-the-physical-window) · [Collision completion and its omission budget](../phase33/e-star.md#completing-the-collisions-and-counting-the-bases)
