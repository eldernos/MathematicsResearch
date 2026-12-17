# When does being hard to predict force every digit?

**The relevant question is who gets to predict, and by how much they fail.** A fixed formula can generate a normal number exactly. Here a predictor sees the preceding $r$ digits and makes one guess, using the same rule throughout the sample. It can be chosen with hindsight. Even a very long list of mistakes can coexist with a permanently missing digit.

## Normality has an exact prediction threshold

In base $b$, on a prefix of $N>r$ places let $C(wd)$ count sliding words of length $r+1$ with context $w$ and last digit $d$. The best number of correct guesses is
$$
P_r(N)=\sum_{|w|=r}\max_d C(wd).
$$
There are exactly $N-r$ guesses. The expansion is normal **if and only if** $P_r(N)/(N-r)\to1/b$ for every fixed $r\ge0$. The order of the quantifiers matters.

Indeed a normal word gives the correct limit in each row. In the other direction the excess of a row maximum above that row's mean is nonnegative. The sum of these excesses is $o(N)$, so each entry differs from the row mean by $o(N)$, since its deficit is at most $b-1$ times the maximum excess. The empty context starts the induction. For a nonempty context its row total differs by at most one from the number of occurrences of the context itself. Induction now gives the correct limiting frequency of every finite word. This is an elementary all-alphabet version of the supplied test. [Becher, Carton and Figueira](https://arxiv.org/pdf/2406.18383v2#page=2) compare both prediction directions with entropy in the binary setting.

For a single fixed memory size one recovers uniform sliding frequencies through length $r+1$ by truncation and the same row argument. A balanced periodic word 012012… gives success $1/3$ at memory zero and 1 at memory one. Thus the memory-zero test alone cannot establish full normality.

## The cheaper threshold for a missing symbol

Let $M$ be the largest single-digit count. Every symbol occurs at least $N-(b-1)M$ times. A fixed gap below best constant-guess success $1/(b-1)$ on all late prefixes forces positive lower frequencies. On arbitrarily long prefixes the same gap gives positive upper frequencies. An unbounded positive excess in the count already forces recurrence of every symbol. Higher memory is unnecessary for this implication.

If $H$ is the empirical entropy in bits and a specified symbol occurs $k$ times, then with $p=k/N$,
$$
H\le h_2(p)+(1-p)\log_2(b-1).
$$
Condition first on whether the digit is the specified one. For fixed $k>0$, the largest total excess $N(H-\log_2(b-1))$ is $k\log_2 N+O_{b,k}(1)$, by balancing the other counts. With at most $k$ occurrences it is at most $k\log_2 N+O_{b,k}(1)$. Consequently **unbounded excess divided by $\log N$ on some subsequence suffices**. It is not necessary. Any bounded coefficient can be matched or exceeded by a fixed finite number of insertions into an otherwise balanced two-letter word in ternary. At any fixed block width $r$, at most $rk$ sliding starts or $k$ disjoint aligned blocks are affected, giving the same logarithmic order with width-dependent constants. This comparison does not exchange limits in $r$ and $N$.

A ternary coding of a binary normal sequence by $0\mapsto0,\ 1\mapsto2$ has one bit per place, normalized dimension $\log_3 2$, and never uses 1. Strictly larger lower finite-state dimension forces positive lower frequency of every trit by the width-one entropy bound. The standard full lower-dimension criterion gives normality. Conversely a biased Bernoulli law may be arbitrarily close to maximal entropy while giving a nonuniform limiting frequency. A deterministic sample typical for that law is a counterexample to a near-equality assertion. These examples do not assign a probability distribution to any of the five constants.

## Rare digits and arithmetic

Insert a 1 at the square positions in an otherwise all-zero ternary word. The frequency of 1 is zero, yet there are infinitely many hits. An exact test for that phenomenon uses
$$
u_j=\sin(\pi3^j y),\qquad V_N=\sum_{j<N}|u_j|,\qquad S_N=\sum_{j<N}u_j .
$$
For irrational $y$, a sign flip from $j$ to $j+1$ is precisely ordinary digit 1 at place $j+1$. The smaller sign mass is $(V_N-|S_N|)/2$. Flip starts alternate signs and have magnitude at least $\sqrt3/2$, so recurrence is equivalent to **unbounded** $V_N-|S_N|$. [Sign.lean](B/Sign.lean) checks the equivalence. An arbitrarily late band containing both signs is enough. Neither equidistribution nor a linear flip count is required.

For $e$ and $2e$, use the actual initialized inverse in [the Euler analysis](A/Doubled.md). The computed tests only give finitely many successes. For $\sqrt2$ and $\varphi$, [the three-lag estimate](B/Lags.md) rules out some low-collision avoiding patterns by arithmetic. For $\ln2$ and $\pi$, existing approximation inputs give unsigned spread. Even the two-sided finite-prime inequalities can hold on an orbit omitting a digit, by [the Cantor argument](D/Boundary.md).

The new [finite-state lower bound](B/State-cost.md) forces polynomially many mistakes on the two quadratic constants. This is much weaker than nearly random accuracy. In ternary a machine could be wrong $N^{1/6}$ times yet right on a proportion tending to one. The proof does not cross the one-half success threshold for the actual best constant guesses. What remains missing is an upper estimate on the signed sum relative to its unsigned mass, or a comparably strong estimate on actual collisions.
