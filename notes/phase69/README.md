# What the Lambert digit law settles

The [earlier model, CC-49](https://github.com/eldernos/MathematicsResearch/blob/17e57702e4cbd6b66a9157636b30ab3802116a4b/notes/phase17/erdos-borwein-bias.md#L26) predicted about **49.25% ones** for the binary expansion of the Erdős–Borwein constant. On 10 December 2026 [Stefan Ringer's preprint](https://hexagonmath.org/2612.01141v1) supplied the arithmetic law. His Theorem A and Corollary 3.9 give the interval [0.49245421, 0.49245709], wholly inside the earlier model interval [0.492450290, 0.492460864]. The earlier calculation concerned independent random columns. The transfer to this particular constant is Ringer's theorem.

## Binary normality and density

Write $E(B)=\sum_{n\ge1}(B^n-1)^{-1}$. Ringer's theorem identifies the limiting doubling-orbit distribution for $E(2)$. For a binary word of length $r$ representing the integer $a$ with leading zeros retained, its overlapping frequency is the law's mass on $[a/2^r,(a+1)/2^r)$. Indeed these are precisely the starting phases that read the word. The law has no atoms, so both endpoints are continuity points. The mass is positive for each word. At $r=a=1$ the upper endpoint of the one-frequency bound is less than $1/2$. Thus both answers to EOP-06 are **no**. Simple normality would require equality, and full normality implies simple normality. This is a written deduction using a named external theorem.

The older [GF-134](../../docs/results.md#gf-134) gives a different guarantee, complete occurrences in short moving windows. That result retains its own hypotheses and credit, including Mira Cult's ordinary case. Captain Sude's earlier disjunctivity work concerns arbitrarily late occurrences. Neither a positive lower frequency nor disjunctivity alone forces an exact limit.

## Which extensions need more arithmetic?

The [proofs, formal statement map and certificates](lambert/README.md) distinguish the following steps.

* **CC-51.** Apply Ringer's joint law and classification to the five coefficient tables. Filter the divisor in the original sum before expanding. Odd indices do not mean odd powers in the expansion. The squarefree sum counts squarefree divisors, so its coefficient is $2^{\omega(m)}$. The local factors at 2 distinguish even the two signed laws.
* **CC-52.** In each fixed dyadic stretch, the strict single-bit inequality follows from the model comparison and tail bounds. Ringer's direct ordinary and squarefree endpoints at stretch one are separate from the additional comparisons. If digits in radix $2^\ell$ were uniform, the corresponding aligned $\ell$-bit blocks would average $\ell/2$ ones. Counting complete blocks loses at most $\ell-1$ bits, contradicting the strict binary inequality.
* **CC-53 and CC-54.** The limiting discrepancy bounds refer to extreme intervals. For the stretch asymptotics take the infinite-digit limit at fixed stretch first. There is no asserted effective onset.

Normality of a fixed value in base $b^2$ implies normality in base $b$. The even orbit is equidistributed, and the odd orbit is its image under multiplication by $b$ modulo one, which preserves Lebesgue measure. This proves the claims for $E(9),E(25),E(100)$ in bases 3, 5 and 10 respectively. It does not change the argument of the Lambert sum.

## The mean carry and the order of the limits

For the squarefree sum at 2, its coefficient $2^{\omega(m)}$ moves each term to position $j=m-\omega(m)$. Write $A_j$ for the number of terms arriving there. Since $\omega(m)\le\log_2m$, the number through $N$ is $N+O(\log(2N))$ and $A_j=O(\log(2j))$. The carry $c_j=\lfloor\sum_{r\ge1}2^{-r}A_{j+r}\rfloor$ has the same logarithmic bound. Sum $A_j+c_j=d_j+2c_{j-1}$ for $1\le j\le N$ and divide by $N$. Both boundary terms vanish after division. Thus the mean carry converges to one minus the one frequency, precisely the zero probability. This proves the strict sign at the critical case.

For clarity, let $U$ denote a mark before thinning, $T_k$ the unwrapped binary model sum, and $a$ the conditional probability that a nonzero mark is negative. The coefficient tables give $a=0$ for the three nonnegative laws and $a=1/3$ for the two signed ones. Stop at the first nonzero jump, ordering simultaneous jumps independently of their values. In units of that column the remaining expected absolute contribution is at most $2\mathbb E|U|/k$. Indeed for Poisson mean $\lambda$ the expected number of additional jumps in the occupied column is $\lambda/(1-e^{-\lambda})-1\le\lambda$, and subsequent columns have total geometric weight one. Reversing or cancelling that first sign costs at least one. Also $\mathbb E|T_k|\le\mathbb E|U|/k$. Thus with error at most $(2+2^r)\mathbb E|U|/k$ the first $r$ binary places are all zero with probability $1-a$ or all one with probability $a$. All other words vanish in the stretch limit. For $0<h<1/2$ the interval $[h,1-h)$ has mass at most $\mathbb E|U|/(kh)$, yielding limiting discrepancy at least $1-2h-\mathbb E|U|/(kh)$. Let $k$ increase first, then let $h$ decrease to zero. This proves CC-54 without exchanging the two limits.

## Necessary conditions in Erdős problem 257

For infinite $A$ put $X_A=\sum_{a\in A}(2^a-1)^{-1}$. Suppose $X_A$ is rational. By [Ringer, Proposition 9.5(ii), Corollaries 7.4 and 9.8, Remark 9.10](https://hexagonmath.org/pdf/2612.01141v1), both
$$
\sum_{a\in A,\ a\ {\rm not\ prime}}1/a
\quad\text{and}\quad
\sum_{n\notin A}1/n
$$
must diverge. For the first, if the nonprime sum converged and the prime sum converged, the entire support would be thin and infinite, contradicting Proposition 9.5(ii). If the prime sum diverged, the support would differ from a divergent prime set by a thin set, and the normality result in Corollary 7.4 would contradict rationality. The complement condition follows by subtracting a thin series from $E(2)$ using Corollary 9.8. In particular omitting all squares leaves an irrational sum because $\sum_m m^{-2}<\infty$. These restrictions do not resolve the arbitrary-support problem. This is **CC-55**, a record of an external consequence.

## Prediction

[CC-56](entropy/README.md) gives a quantitative counterpart to the bias. For example, at parameter 2 every fixed state budget still leaves at least 48.88% errors in the lower limit for the ordinary sum by the [paired entropy bounds](entropy/Separation.md). Predictability here means guessing the next bit from a state updated using the bits seen so far.

## Further families

[Divisor order and prime supports](Families.md) explains the base-power transfer, the independent-case rate, the prime and shifted-prime results and their limits. The golden-radix statement for reciprocal Fibonacci numbers is separate from the integer-base benchmark.

[The fourth divisor series](Fourth.md) provides a further example. At stretch one even the single-bit marginals differ between the two starting parities. The proof gives strict zero bias at all dyadic stretches. This series is distinct from the original five sums.

## Evidence

[External source at the checked commit](https://github.com/StefanRinger/erdos-borwein-lambert-digits/tree/c71cbfc0124c4b0a50bb669d94f092af56ac11f6) · [Paper](https://hexagonmath.org/pdf/2612.01141v1) · [Project certificate record](lambert/README.md)

The registry classifies these entries as paper deductions. External Lean checks use a separate toolchain. The preprint is not a journal publication. Cross-model review is internal AI review, not independent human peer review.
