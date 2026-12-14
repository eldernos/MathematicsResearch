# Divisor series, prime supports and changes of radix

**14 December 2026 · CC-57 and the scope of CC-55.** For integers $b,r\ge2$ and $k\ge1$ let $d_r(n)$ count ordered factorizations of $n$ into $r$ positive factors, including ones. Then
$$
\sum_{n\ge1} d_r(n)b^{-kn}
$$
is normal in base $b$ exactly when $r$ and $b$ are multiplicatively independent. For example, $d_3$ works at every binary stretch, whereas $d_4$ gives a nonnormal number with a positive limiting frequency for every binary word. The latter conclusion alone does not decide its one-bit balance. The [separate carry calculation](Fourth.md) proves strict zero bias in this fourth-order case.

These are applications of Stefan Ringer's [Hexagon preprint 2612.01141v1](https://hexagonmath.org/2612.01141v1), especially [Corollary 9.1](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/applications.tex#L15-L36). The arithmetic input and its classification are Ringer's. The evidence here is a **paper proof with external input**. The [separate five-series replay](lambert/README.md) does not constitute a fresh kernel replay of these extensions. No independent human peer review is claimed.

## Keeping the number fixed

Take $B=b^k$. At a prime power $p^v$ the coefficient is $\binom{v+r-1}{r-1}$ by distributing the exponent. In particular its value at each prime is $r$. Corollary 9.1 applies at parameter and radix $B$. Dependence with $B$ is equivalent to dependence with $b$. By Lemma A.3(b), normality of a fixed value in one of $b,b^k$ is equivalent to normality in the other. This also handles every observation radix $b^\ell$, $\ell\ge1$.

In the dependent case write $B=c^s$, $r=c^t$. The remaining factor after extracting the power of $c$ need not be coprime to composite $c$. For the binary-stretch assertion take $b=c=2$ and $r=2^t$. Now extracting powers of two leaves odd units, and the polynomial growth in $v$ gives both the required exponent and unit bounds. With every prime active, [Theorem 3.6 and Lemma 3.7](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/binary_digit_laws.tex#L536-L658) give positive limiting probabilities for all base-$B$ words. The same argument applies to $\sum_{n\ge1} b^{\omega(n)}b^{-kn}$ for every $b\ge2$. Here $\omega$ counts distinct prime factors, $c=b$, the exponent at every occupied prime is one, and the remaining unit is one even when $b$ is composite. This value is nonnormal in base $b$.

To descend a positive word law to $b$, write each base-$B$ digit as exactly $k$ base-$b$ digits, retaining leading zeros. At a fixed offset in the group each specified word corresponds to a nonempty disjoint union of complete base-$B$ cylinders. Average their limiting masses over the $k$ offsets. In each case this gives positive natural word frequencies and hence disjunctivity. Nonnormality in base $b$ does not imply a strict single-digit bias. In particular, the [five specific bias calculations](README.md) cannot simply be reused for every $r=2^t$.

## Independent parameters and rate

For $b\ge3$, the choice $r=b-1$ always gives independence, by coprimality. The five Lambert families in CC-51, evaluated at $b^k$, are normal in base $b$ precisely when $b$ is not a power of two. In BF-18 the filter $n\equiv0\pmod q$ gives $E(b^q)$, and the filter $n\equiv q/2\pmod q$ for even $q$ gives the odd-index series at $b^{q/2}$. Arbitrary residue filters are not covered by these identifications.

In the independent cases the prime-power factors for $d_r$ have the prescribed growth and are active at every prime. The five Lambert tables have all odd primes active. Thus the applicable active-prime harmonic-sum estimate follows from the prime harmonic series with at most a finite omission. [Theorem F.19 and Corollary F.20](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/integer_word_rates.tex#L14-L58) bound the maximum absolute word-frequency error in the matching radix by a constant times
$$
(\log\log\log N)^{-\gamma}(\log\log\log\log N)^{1/3},
\qquad \gamma=0.02641672\ldots
$$
Here the multiplier and sufficient onset depend on the local data, with the source's effectiveness requirements. At fixed $b,k$ the same order holds after descent to base $b$. For any word length and offset there are at most $b^{2(k-1)}$ possible completions at the two ends. The uniform measure assigns the resulting event the expected base-$b$ word probability. Sum the error over these cylinders, count starts by offset among the first $N$ positions and use the bound at $\lfloor N/k\rfloor$ and $\lceil N/k\rceil$. This use of a rate is restricted to independent parameters. It supplies no rate for the resonant binary frequencies in CC-52.

## Prime support and Erdős problem 257

For an infinite set $A$ let $X_A=\sum_{a\in A}(2^a-1)^{-1}$. The [two necessary conditions](README.md) are compatible with the following stronger examples, all due to Ringer.

* For a set of primes, binary normality of $X_A$ is equivalent to divergence of the reciprocal sum by [Theorem 7.3](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/pisot_bases.tex#L102-L118). Indeed the expanded coefficient counts those prime divisors in $A$. Corollary 9.18 gives the plus-denominator version. For all primes these sums are normal.
* For fixed nonzero integer $s$, every infinite subset of the positive indices $p+s$ with $p$ prime gives an irrational, binary nonnormal $X_A$. The subset assertion uses the [proof of Corollary 9.7](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/applications.tex#L268-L287). The nonnegative count of large supported divisors can only decrease under restriction. The vanishing fractional moment in Theorem 9.6 therefore persists, and infinite support excludes membership in the rational field. The hypothesis $s\ne0$ matters.
* Taking the complement of the squares yields an irrational and binary nonnormal sum by Corollary 9.8 and Remark 9.10. The squares have convergent reciprocal sum. The nonsquares' irrationality predates the preprint. The general infinite-support question is still open.
* For fixed $j\ge1$ the squarefree indices with exactly $j$ prime factors give coefficients $\binom{\omega(n)}j$ by counting divisors. Theorem E applies to this polynomial profile as in Section 9.1. This gives normality in the matching integer radix. In contrast, summing over **all** squarefree indices gives $2^{\omega(n)}$ and the nonuniform binary law at parameter two.
* [Corollary F.39](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/normality_proofs.tex#L3474-L3502) gives normality in base $B$ of $\sum_p E(B^p)$ for all integer $B\ge2$. It also treats subsets of primes under explicit prime-mass conditions, for example the primes congruent to 1 modulo 4. No assertion for arbitrary subsets follows.

## Boundaries of the comparison

At inert primes the character divisor sums in BC-40 and BC-41 vanish. They are not the fully active five-series tables. The BF-15 through BF-17 hypotheses are different, and no blanket extension is recorded. [Corollary 9.17](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/applications.tex#L682-L699) concerns the actual reciprocal Fibonacci sum $\sum_{n\ge1}1/F_n$ in the **golden radix**. Its Parry frequencies do not settle the integer bases in BC-42. For BC-43 the prime coefficient $\sigma(p)=p+1$ is unbounded. Its [earlier valuation-displacement obstruction](../phase28/modular-reciprocal-boundaries.md) is an internal limitation of one method. No digit-frequency law for that sum is inferred.
