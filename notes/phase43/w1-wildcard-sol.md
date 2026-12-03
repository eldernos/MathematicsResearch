# Two-term discrepancy gaps for powers of lacunary series

Phase 43 Wave I · Campaign VI · Protected Wildcard #1 · `W1-W1-Wildcard-Sol`

**Theorem 1 (Paper proof).** Fix integers $a\ge1$, $b\ge2$, and $k\ge1$. Define $e_0=0$, $e_1=1$, and $e_{j+1}=ae_j+e_{j-1}$, and let $\lambda=(a+\sqrt{a^2+4})/2$. Put $X=(\sum_{j\ge2}b^{-e_j})^k$. The case $a=1$ uses the distinct positive Fibonacci exponents, and $a=2$ uses the Pell exponents starting at 2. Write $D_N(X;b)$ for the extreme interval discrepancy of the fractional parts of $b^n X$, $0\le n<N$. With natural logarithms and $T=\log N$,

$$
1-D_N(X;b)=
\frac{T^{k+1}-2kT^k\log T+O_{a,b,k}(T^k)}
{N\,k!\,(\log\lambda)^k\log b}.
\tag{1}
$$

The same formula holds for $(\sum_{j\ge0} b^{-c^j})^k$ with $\lambda=c$, for every integer $c\ge2$. In each case $X$ is irrational, belongs to $K_b$, and has word frequency 1 for $0^\ell$ and 0 for every other length-$\ell$ word. The frequency error is $O_{a,b,k,\ell}((1+\log N)^k/N)$ for the recurrence family, with $a$ replaced by $c$ for the geometric family.

**Theorem 2 (Paper proof).** The coefficient multiset in each dyadic shell of the square $(\sum_{j\ge0}q^{2^j})^2$ can be preserved exactly while changing the second coefficient in (1). For the rearrangement in §4, evaluated at $q=1/b$, the coefficient $-4$ becomes $-2$. Thus the shell counts and shell loads alone do not determine the second term, even for bounded positive coefficients.

Cross-provider AI review is not independent human peer review.

## §W3 Opportunity Selection Record

1. **Mathematical observation.** An extreme discrepancy gap for a positive sparse series counts shifts within a logarithmic distance of the next raw coefficient. In a power of the series, many such shifts are counted repeatedly when a small exponent is added to the same larger exponents. The number of small exponents grows like $\log\log N$ at the scale of the optimizing interval.
2. **Connection to repository tools.** GF-02 uses coefficient support, digit width and isolation to extract a leading gap constant. Here a finite bound keeps the whole union of intervals preceding the raw coefficients. The next-exponent estimate works before carrying, and the separation inequality for nonconsecutive recurrence indices controls the union to second order. The sharp translation identity also identifies the gap with maximal discrepancy change, though the proofs here do not require it. [GF-02 registry](../../docs/registry/GF.toml) · [Coefficient transfer](../phase20/coefficient-transfer.md) · [Sub-threshold width law](../phase21/radix-lambert.md)
3. **Known prior work and provisional attribution.** Nonconsecutive Fibonacci representations are classical. Daykin treats generalized Fibonacci representations, and Shallit describes several representations of the binary Kempner number. Those are adjacent to the separation argument and the geometric example. The finite estimates and two-term formulas below are proved directly. The searches for Fibonacci-exponent series, Kempner powers and sparse digit discrepancy did not identify the two-term law. Priority remains provisional. [Daykin, 1960](https://doi.org/10.1112/jlms/s1-35.2.143) · [Shallit, 2013](https://arxiv.org/abs/1303.1685)
4. **Exact target.** Compute the first two terms of the discrepancy gap through all integer cutoffs and every fixed power, including radices in which the raw coefficients produce carries. Distinguish the correction from one inferred only from the number or total mass of coefficients per shell.
5. **Weakest useful intermediate result.** Establish the interval union asymptotic for the Fibonacci square in the range $L\asymp\log N$, with error $O(L\log N)$. This already detects the loss from small summands before doing the discrepancy optimization.
6. **Falsifications tested.** At $N=16384$ and $L=16$ the dyadic square and its shell-preserving rearrangement have union sizes 896 and 1280. Theorem 2 establishes a corresponding asymptotic failure of a count-only prediction. The single term $2\cdot2^{-1}$ shows why an unguarded raw mark need not place an orbit point away from zero. The pair $2\cdot2^{-11}-2^{-10}$ shows why the lower bound cannot simply be applied to signed coefficients.
7. **Outcome and escalation.** Theorems 1 and 2 give unconditional distribution and limitation results, with a finite interval bound that can be formalized separately. Wave II can isolate the $T^k/N$ remainder or look for signed versions with precise cancellation hypotheses. Wave III can assess a manuscript centered on the two-term law and the matched-shell counterexample after specialist literature and proof review.

## 1. From coefficient positions to discrepancy

Let $x=\sum_{s\ge1}A_s b^{-s}$ with integer $0\le A_s\le B$, $B\ge1$. Write $S=\{s:A_s>0\}$, and define

$$
U_N(L)=\#\{0\le n<N:S\cap(n,n+L]\ne\varnothing\}.
$$

Equivalently, $U_N(L)$ is the integer length of the union of intervals $[s-L,s)\cap[0,N)$ over $s\in S$. In particular this counts each covered shift once even when many sources contribute. Let $d(n)=\min\{s-n:s\in S,\ s>n\}$, with $d(n)=\infty$ for an empty tail. The terms up to $n$ contribute an integer to $b^nx$, and for finite $d(n)$ the remaining uncarried sum $R_n$ satisfies

$$
b^{-d(n)}\le R_n\le \frac{B}{b-1}b^{1-d(n)} .
\tag{2}
$$

Set $R_n=0$ for the empty tail. Its fractional part is the orbit point. Choose an integer $g\ge1$ such that $B b^{-g}/(b-1)\le 1/2$. If $d(n)>g$, then $R_n\le1/2$ and there is no wrap at 1.

**Finite interval bound (Paper proof).** For every positive integer $H_2$ set $\eta=b^{-H_2}$, $C=1+B/(b-1)$, and define

$$
E_+(N)=\min_{0\le L\le H_2}\left(C b^{-L}+\frac{U_N(L)}{N}\right),\qquad
E_-(N)=\min_{0\le L\le H_2}\left(b^{-L-1}+\frac{U_N(L)}{N}\right).
$$

The gap is at most $E_+(N)$. If $\eta\le1/4$ and $E_+(N)<\min(1/2,1-U_N(H_2+g)/N)$, then

$$
E_-(N)-\eta-\frac{U_N(g)}N
\ \le\ 1-D_N(x;b)\ \le\ E_+(N).
\tag{3}
$$

*Proof.* When $C b^{-L}<1$, the interval $[0,Cb^{-L})$ contains all shifts with $d(n)>L$ by (2). When $C b^{-L}\ge1$, the corresponding upper bound is automatic.

For the lower bound, regard the unit interval as a circle. The complement of a half-open interval is a half-open circular arc, so the extreme discrepancy is the supremum of positive excess over all half-open arcs. The gap is the infimum of arc length plus the fraction of excluded points. By (2), at least $1-U_N(H_2+g)/N$ of the points lie in $[0,\eta)$. The strict hypothesis allows the infimum to be taken over arcs of length $t<1/2$ that meet $[0,\eta)$ at a sample point. Such an arc is contained in $[0,t+\eta)$, or, if it wraps, in $[0,t+\eta)\cup(1/2,1)$. Take $L=\lfloor\log_b(1/(t+\eta))\rfloor$, between 0 and $H_2$. Every point with $g<d(n)\le L$ lies in $[b^{-L},1/2]$ by (2), so the arc excludes at least $U_N(L)-U_N(g)$ shifts. Also $t>b^{-L-1}-\eta$. Taking the infimum proves (3). ∎

## 2. Counting the covered shifts

Let $S$ be the set of all sums of $k$ exponents from Theorem 1, allowing repetitions. The raw coefficient at a column is the number of ordered representations. For both exponent families there are $\log Y/\log\lambda+O(1)$ exponents at most $Y$ for $Y\ge1$. For the recurrence this follows from $e_j=(\lambda^j-(-1/\lambda)^j)/(\lambda+\lambda^{-1})$, verified by the initial values and recurrence. In both families $e_{j+2}\ge2e_j$ on the index range used in the series.

The coefficients are uniformly bounded for fixed $k$. In a representation of a positive column $s$, a largest term is in $[s/k,s]$. On either parity of indices, the number of terms in this interval is at most $1+\lfloor\log_2 k\rfloor$, since each second term grows by at least 2. With $R=2(1+\operatorname{bitlength}(k))$, there are at most $kR$ choices for a position and value of the largest term. Inductively the remaining $k-1$ terms have at most $(k-1)!R^{k-1}$ ordered representations, with the empty representation counted once if its target is zero. This gives the uniform bound $B=k!R^k$. All coefficients on $S$ are positive, and $\#(S\cap[1,Y])=O((1+\log Y)^k)$ by counting multisets. Absolute convergence of the series justifies the power expansion.

**Coverage formula (Paper proof).** For any fixed positive constants $c_1,c_2$ with $c_1<c_2$, uniformly for integers $c_1\log N\le L\le c_2\log N$,

$$
U_N(L)=\frac{L}{k!}\!
\left(\frac{\log N-\log L}{\log\lambda}\right)^k
+O\bigl(L(\log N)^{k-1}\bigr).
\tag{4}
$$

*Lower bound.* For recurrence exponents choose $h\ge2$ first with $e_{h-1}\ge L$. Consider sums of $k$ distinct, pairwise nonconsecutive indices at least $h$, whose individual exponents are at most $N/k$. Any two such sums differ by at least $e_{h-1}$. To prove this, remove their shared indices and let $m$ be the largest remaining index, on the side of the putatively larger sum. Every index $j$ still on the other side is less than $m$. Its contribution is $e_j=(e_{j+1}-e_{j-1})/a$. The intervals $[e_{j-1},e_{j+1}]$ have disjoint interiors because the indices are nonconsecutive, and they fit in $[e_{h-1},e_m]$. Thus the entire opposite sum is at most $(e_m-e_{h-1})/a$, leaving a difference of at least $e_{h-1}$.

For geometric exponents choose $h$ first with $c^h\ge L$ and use the same class of subsets. Distinct subsets give distinct sums because the largest differing power exceeds the sum of all smaller powers. All these sums are multiples of $c^h$, giving separation at least $L$.

In either family every selected sum lies in $[L,N]$ and its interval $[s-L,s)$ is disjoint from those of the other selected sums. The number $m_-$ of available indices is $(\log N-\log L)/\log\lambda+O(1)$. The number of nonconsecutive $k$-subsets in a run of $m_-$ indices is $\binom{m_- -k+1}{k}$, by subtracting $i-1$ from the $i$-th selected index in increasing order. Multiplying by $L$ gives the lower bound of (4).

*Upper bound.* Call an index at least $h$ high. For any sum with a visible interval, all its exponents are at most $N+L$. There are $m_+=(\log N-\log L)/\log\lambda+O(1)$ eligible high indices, so sums made entirely of high terms contribute at most $L\binom{m_++k-1}{k}$ shifts, allowing repeats. In the other sums, fix the partial sum of the high terms. There are $O((1+\log N)^{k-1})$ possible multisets of at most $k-1$ high indices. Each remaining exponent is $O(L)$ by the choice of $h$ and bounded successive ratios. For geometric exponents with $h=0$ there are no low terms. For each fixed high multiset, varying the low exponents puts all the corresponding intervals inside one interval of length $O_k(L)$, with the fixed recurrence parameter allowed in the constant. Summing yields the upper bound in (4). ∎

## 3. Optimizing the interval length

Use $H_2=2\lceil\log_b N\rceil$ in (3). The candidate $L=\lceil\log_b N\rceil$ gives $E_+(N)=O(T^{k+1}/N)$, using $U_N(L)\le L\#(S\cap[1,N+L])$. Also $U_N(H_2+g)/N=o(1)$, the lower-bound error $U_N(g)/N$ is $O(T^k/N)$, and $\eta\le N^{-2}$. The minimizing $L$ in either expression of (3) is at least $\tfrac12\log_b N$ for all sufficiently large $N$. Below this length the exponential penalty alone is at least a fixed positive multiple of $N^{-1/2}$, which exceeds the bound from the candidate. Therefore (4) applies uniformly to both minimizers.

On that range, $\log L=\log T+O(1)$. Define

$$
A_N=\frac{T^k-kT^{k-1}\log T}{k!(\log\lambda)^k}.
$$

Equation (4) gives $U_N(L)=L A_N+O(T^k)$ uniformly. After multiplying (3) by $N$, both minima reduce, up to $O(T^k)$, to minimizing $N\gamma b^{-L}+L A_N$, with fixed $\gamma=C$ or $1/b$. As a function of real $L$ the unique minimum is at $L_*=\log_b(N\gamma\log b/A_N)$, since the derivative is $A_N-N\gamma(\log b)b^{-L}$. This point lies strictly inside the allowed range for large $N$. Rounding to a nearest integer costs $O(A_N)$, as $N\gamma b^{-L_*}=A_N/\log b$ and either term changes by $O(A_N)$ over one step. The minimum is

$$
A_N\frac{T-k\log T}{\log b}+O(T^k).
$$

Expanding proves (1). One $kT^k\log T$ contribution comes from optimizing the length, and the other comes from (4), where exponents smaller than $L$ generate overlapping intervals.

For the word law, take fixed $\ell\ge1$. If $d(n)>\ell+g$, then (2) puts the orbit point below $b^{-\ell}$, so its next $\ell$ digits are all zero. The number of exceptions is at most $U_N(\ell+g)=O((1+\log N)^k)$. This gives simple nonnormality and the claimed word rates using the canonical base-$b$ expansion. Membership in $K_b$ follows from (1). If the number were rational, its digit string would be eventually periodic by long division. The zero frequency result for all nonzero digits would force termination. A terminating expansion has all but finitely many orbit points equal to zero, hence $1-D_N=O(1/N)$ by testing arbitrarily small intervals at zero. This contradicts (1), proving irrationality. ∎

## 4. A rearrangement that preserves shell counts and loads

For the dyadic square the shell $[2^j,2^{j+1})$, $j\ge1$, has coefficient 1 at $2^j$ and coefficient 2 at $2^j+2^i$, $0\le i<j$. This follows by splitting the product into diagonal pairs and pairs of distinct powers. Keep the shells $j<8$ unchanged, and for $j\ge8$ keep the coefficient 1 in place but move the coefficients 2 to

$$
2^j+i\,2^{\lfloor j/2\rfloor},\qquad 1\le i\le j .
$$

The sites are distinct and in their shell since $j+1\le2^{\lceil j/2\rceil}$ for $j\ge8$, by the initial checks at 8 and 9 and an induction in steps of two. Within each rearranged shell the gaps are $2^{\lfloor j/2\rfloor}$, and the gap after its last mark is at least as large. The original multiset of coefficients in every shell is therefore preserved. Let $Y_b$ denote the resulting series at $q=1/b$.

The number of sites up to $N$ is $T^2/(2(\log2)^2)+O(T)$, by summing $j+1$ up to the last full shell and charging $O(T)$ for a partial shell. For $L\asymp T$ the shells with $2^{\lfloor j/2\rfloor}<L$, together with the finitely many unchanged shells, contribute only $O((1+\log L)^2)$ sites. All later sites have disjoint preceding intervals of length $L$. Among the later sites $s\le N$ the intervals are full since their first shell starts at $s\ge L$. The extra sites in $(N,N+L]$ are in at most two shells for large $N$ and contribute at most $O(LT)$. It follows that

$$
U_N(L)=\frac{L T^2}{2(\log2)^2}+O(T^2)
$$

uniformly on that range. Indeed the error from the early shells is $O(L(1+\log L)^2)=O(T^2)$. Apply (3) with $B=2$, then optimize as in §3 with $A_N=T^2/(2(\log2)^2)$. This gives

$$
1-D_N(Y_b;b)=
\frac{T^3-2T^2\log T+O_b(T^2)}
{2N(\log2)^2\log b}.
$$

The dyadic square has $-4T^2\log T$ in that numerator by Theorem 1. The difference in the gaps is positive for all sufficiently large $N$, in spite of identical counts of coefficients 1 and 2 in each shell. At $N=16384,\ L=16$, direct integer counts of $U_N(L)$ give 896 and 1280 respectively. The finite witness illustrates the coverage difference, and the displayed asymptotics establish the limitation. ∎

## 5. Evidence and next waves

- **Paper proof.** Theorems 1 and 2, including the bounded coefficient estimate, interval bound, nonconsecutive separation, two asymptotic terms and limiting word laws. They concern the explicit evaluation radix $b$. No change to classical benchmark statuses is implied.
- **Finite certificate.** The [exact verifier](../../scripts/phase43_wildcard_sol.py) checks 700 interval-union cases across $a\in\{1,2,4\}$ and $c\in\{2,3\}$, degrees 1–4, clipped and partial cutoffs, and several window lengths. It independently replays the square coefficients, the matched shell multisets and both finite coverage counts. It computes the truncated orbit gap by sorting exact residues and uses an upper bound on the omitted tail to certify inequalities for the infinite series. A circular displacement of at most $\varepsilon$ moves discrepancy by at most $2\varepsilon$, by expanding arcs at both ends and then exchanging the two samples. The script uses integers and rational fractions and audits its AST for inexact arithmetic. The finite checks do not estimate the asymptotic coefficients.
- **External input.** Daykin and Shallit are cited for context only. The recurrence bound and the digit argument use no external theorem.
- **Conditional.** No conditional conclusion is used in either theorem.
- **Open.** Subtract the two displayed numerator terms of (1) from $N k!(\log\lambda)^k(\log b)(1-D_N)$ and divide the difference by $T^k$. Wave II can ask whether this bounded sequence converges or has a cluster set described by lattice effects in the exponent count and integer optimization. A separate challenge is whether a signed series admits a replacement for (2) that preserves a second term. Wave III can formalize (3) and the separation argument and compare the manuscript against the published sparse digit-distribution literature. The signed cancellation control precludes using support alone for that extension.
