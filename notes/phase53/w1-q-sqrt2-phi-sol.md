# Phase 53 W1-Q — Binary self-convolution and ternary sign repetitions for √2 and φ

1. **(a) Quantified target.** For each $\alpha\in\{\sqrt2,\varphi\}$ and each binary digit $e\in\{0,1\}$, is $\limsup_{N\to\infty}C_e(N;\alpha)/\sqrt N>\sqrt{8/\pi}$? For each of these two constants, do infinitely many pairs of consecutive nonzero balanced-ternary digits have equal signs?
2. **(b) Closest existing theorem.** Binary equality forces $S(N)\sim\sqrt{8/\pi}\sqrt N$, $\sum_{j\le N}|r_j-2|=o(N)$, and normalized squared-error limsup at least $2$ above every fixed column cutoff. Theorem G converts the ternary target to infinite occurrence of digit $1$. [Phase 52 Q1](../phase52/w1-q1-quadratic-rigidity-sol.md) · [Phase 52 sector exchange, §5](../phase52/w2-ex-q-sectors-degree-d-sol.md#5-w1-q1-saturation-and-the-true-squared-tail) · [Phase 52 Theorem G](../phase52/w1-t-ternary-phi-opus.md#2-theorem-g--the-sixth-band-trichotomy-exact-form-of-the-gf-470-triple)
3. **(c) First missing implication.** On the binary side, the quadratic links between cuts have yet to bound the squared error of growing but sub-$\sqrt N$ multiplicities. On the ternary side, an arbitrary aperiodic alternating tail need not furnish a long complementary copy between two cuts.
4. **(d) Proposed arithmetic input.** At binary cuts retain the signed integer norm, the true prefix square and the actual cross products, and use the same support in every reflected representation fiber. At ternary cuts $n,n+p$, complementary digits approximate an integer multiple of the actual quadratic at denominator $3^n(3^p+1)$. For $\varphi$ the denominator excludes small norms by congruences. For $\sqrt2$ the power of three in the denominator gives a lower bound on the exponent of any norm-one Pell unit.
5. **(e) Strongest counterexample.** The synthetic binary model BA-237 has the right counting profile and obeys the affine carries, pair caps and parity, with square-root absolute error and linear squared error. The true split-bit convolution makes $r_j=2$ on density one, with a linear absolute-error surplus. Section 1 starts with an explicit aperiodic alternating ternary model of exponential word complexity. It has short repeats at every fixed shift and long complementary copies at growing shifts.
6. **(f) Smallest useful success.** Binary saturation requires unbounded $\sqrt N$-normalized absolute error above every fixed cutoff, with a positive amount of squared error below every fixed multiple of $\sqrt N$. For both named quadratics, explicit complementary-copy ceilings exclude the model in (e) already at a single cut $n\ge3$. The golden ceiling has an additional odd-shift improvement.

The two targets in (a) remain **Open**. The starting revision was fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8. No benchmark status changed. This work was self-reviewed. Self-review and cross-model review are not independent human peer review.

## 1. An aperiodic test for balanced sign alternation

**Paper proof.** Write the ordinary ternary digits of a model $z\in(0,1)$ as $2b_i$ with $b_i\in\{0,1\}$. For an irrational model the nearest integer to $3^nz$ is $\lfloor 3^nz\rfloor+b_{n+1}$. The balanced digit in position $n+1$ is therefore $b_{n+2}-b_{n+1}$. Consecutive nonzero signs alternate at each change of the bits. Also the Gray letters of Theorem G are $0$ on the zeros of this difference and $1$ on the nonzeros. A fixed Gray letter run is thus a constant or two-periodic ordinary digit run, up to an endpoint.

Here is an explicit model. Let $\tau_i$ be the parity of the binary digit sum of $i$, with indexing from $0$. Start with no bits, and let $e_{k-1}$ be the length so far at stage $k\ge1$. Set $n_k=4^{k+2}+4e_{k-1}$. Append a prefix of $\tau$ of length $n_k-e_{k-1}-k2^k$, then append all binary words of length $k$ in lexicographic order. At the cut $n_k$ append $W_k\overline W_k W_k$, where $W_k$ is the length-$n_k$ prefix of $\tau$ and the bar complements each bit. This ends at $e_k=4n_k$. The ordinary ternary word has all $2^k$ binary-alphabet factors of length $k$, so it is aperiodic and irrational. The balanced word has at least $2^{k-1}$ length-$(k-1)$ factors since a difference word and its first bit recover the original word.

For each fixed shift $d>0$, every sufficiently long block of $\tau$ fails to have period $d$. To see this, take $m$ with $2^m>d$ and $m-\operatorname{popcount}(d-1)$ even. At $i=2^m-d$ the bit is $0$, while $\tau_{i+d}=1$. This unequal pair occurs in each aligned block of length $2^{m+1}$, since the common high bits change both parities equally. The bound holds for complemented blocks too. In the model a late $d$-periodic block cannot contain a whole long piece of $\tau$ or its complement. It can cross at most one of the lexicographic payloads, with length then at most $k2^k+O_d(1)$ and starting cut at least $n_k-k2^k-O_d(1)$. Otherwise its length is bounded in terms of $d$. Thus fixed-period ordinary runs have length $o(n)$ at cut $n$. This supplies short constant and alternating runs in the ordinary word and short single-letter Gray runs. The construction tests an aperiodic family beyond periodic and linear-complexity exclusions.

At cuts $n_k$ and $2n_k$, the next $2n_k$ ternary digits are coordinatewise complementary. The next digit at both compared positions is $0$, so the complementary-copy length there is exactly $2n_k$. At the doubled shift the ordinary same-digit comparison starting at $n_k$ has length $n_k$. These copies provide a growing-shift test for the quadratic norm.

## 2. Quadratic ceilings for complementary copies

**Paper proof.** Let $x$ be one of the two named quadratics, and suppose the ordinary ternary digits following cuts $n\ge1$ and $n+p$, $p\ge1$, are complementary for $\ell$ places, meaning that the paired digits sum to $2$. Then

- For $x=\varphi$, $\ell\le n+p-1$. For odd $p\ge3$, $\ell\le n+p-2$.
- For $x=\sqrt2$, $\ell\le n+p-1$ whenever $n+p+2\le3^{n-1}$ (which leaves out $n\le2$ since $3^{n-1}\le3 < n+p+2$).

Write $q=3^n(3^p+1)$, $a=\lfloor3^nx\rfloor+\lfloor3^{n+p}x\rfloor+1$, and $u=qx-a$. Summing the two fractional prefixes of length $\ell$ gives $1-3^{-\ell}$. Their two remainders belong to $(0,3^{-\ell})$, so $|u|<3^{-\ell}$. The same approximation holds for complementary balanced digits, with $a$ the sum of the two nearest-integer prefixes, since the paired signed prefixes cancel and the two centered remainders have magnitude less than $3^{-\ell}/2$.

Use $P(X)=X^2+BX+C$ with $(B,C)=(0,-2)$ for $\sqrt2$ and $(-1,-1)$ for $\varphi$. Then $D=2x+B$ is respectively $\sqrt8$ or $\sqrt5$, and

$$
Q=a^2+Baq+Cq^2=-Dqu+u^2\ne0 .
\tag{1}
$$

If $\ell\ge n+p$, then $D<20/7$, $3^{-p}\le1/3$ and $\ell\ge2$ give $|Q|<(20/7)(4/3)+3^{-4}<4$. Because $3\mid q$, if $3\mid a$ then $9\mid Q$, and otherwise $Q\equiv1\pmod3$. The only possibilities are $1,-2$. The denominator $q$ is even. When $a$ is even the norm is divisible by $4$, and when $a$ is odd the norm is odd. This excludes $-2$.

For $\varphi$, if $p$ is even then $q\equiv2\pmod4$, and $Q\equiv3\pmod4$ for odd $a$. If $p$ is odd then $q\equiv4\pmod8$, and $Q\equiv5\pmod8$ for odd $a$. In both cases $Q=1$ is excluded. For the sharper case $p\ge3$ odd and $\ell\ge n+p-1$, use $D<56/25$ to obtain

$$
 |Q|<\frac{56}{25}\,3\left(1+\frac1{27}\right)+3^{-6}<7.
$$

The congruence at $3$ now leaves $-5,-2,1,4$. For $q\equiv4\pmod8$, $Q\equiv a^2-aq\pmod{16}$ belongs to $\{0,5,12,13\}$, excluding all four values.

For $\sqrt2$, $Q=1$ would give a positive unit $a+q\sqrt2=(3+2\sqrt2)^h$ with $h\ge1$. Indeed, divide by a power of $g=3+2\sqrt2$ to put the norm-one unit into $[1,g)$. The quotient still has integer coefficients since $g^{-1}=3-2\sqrt2$. Its coefficient of $\sqrt2$ is $(v-v^{-1})/(2\sqrt2)\in[0,2)$, where $v$ is the quotient. Coefficient $1$ would require the constant coefficient squared to be $3$, so the quotient is $1$.

The coefficient of $\sqrt2$ in $g^h$ is prime to $3$ for odd $h$, since $g\equiv2\sqrt2\pmod3$ and $g^2\equiv-1\pmod3$. For $h=2m$ its $3$-adic valuation is $1+v_3(m)$. In fact $g^2=17+12\sqrt2$, where the coefficient has valuation $1$. If $\beta=A+U\sqrt2$ with $3\nmid A$ and $v_3(U)\ge1$, the binomial expansion gives the same valuation for the coefficient of $\beta^b$ when $3\nmid b$. Cubing gives coefficient $3A^2U+2U^3$, increasing the valuation by exactly one. These operations keep the constant coefficient prime to $3$. Therefore $3^n\mid q$ forces $h\ge2\cdot3^{n-1}$. Put $m_0=3^{n-1}$. Since $g^2>6$,

$$
q=\frac{g^h-g^{-h}}{2\sqrt2}>
\frac{6^{m_0}-1}{3}>3^{m_0-1}.
$$

This contradicts $q<3^{n+p+1}$ when $n+p+2\le m_0$. This proves the $\sqrt2$ ceiling. The verifier also checks the analogous coefficient valuation in the golden system, where the generator is $1+\varphi$ and its square is $2+3\varphi$. The golden ceiling uses the congruences above directly.

For every $n\ge3$, $p=n$ lies in the range of both ceilings. Thus both quadratics already exclude the Section 1 model (and any model with a copy of length $2n$ at cuts $n,2n$) at a single cut $n\ge3$, which is stronger than requiring arbitrarily large $n$. **Open.** Eventual sign alternation alone supplies no such copies. A mechanism deriving these copies or a different forbidden configuration from arbitrary alternation is still missing.

## 3. Difference multiplicities and the binary tail

For the digit $1$ take $a_i$ from the binary fractional part of $\alpha$. For the digit $0$ take $a_i$ from its complement. Let $E=\{i\ge1:a_i=1\}$, $S(N)=|E\cap[1,N]|$ and $r_s=\#\{(i,j)\in E^2:i+j=s\}$, with ordered pairs. Set $A=E\cap[1,N]$ and

$$
D_N=\max_{h\ge1}\#\{i:i,i+h\in A\},
\qquad
H_N=\sum_{\substack{j\le2N\\r_j>2}} r_j .
$$

**Paper proof (finite inequalities).** For a fixed $h>0$, let $A_h=\{i:i,i+h\in A\}$. Each ordered $(i,j)\in A_h^2$ with $i\ne j$ yields two distinct unordered pairs $\{i,j+h\}$ and $\{j,i+h\}$ at the same sum. They can have at most one diagonal between them, so their column has at least three ordered pairs. Sending $(i,j)$ to the ordered pair $(i,j+h)$ is injective. Since their sums are at most $2N$,

$$
D_N(D_N-1)\le H_N\le3\sum_{j\le2N}(r_j-2)_+.
\tag{2}
$$

For $s\le N$ the reflection fiber $F_s=\{i\in E:s-i\in E\}$ lies in $A$ and has size $r_s$. If $s<t\le N$, $i\mapsto s-i$ sends $F_s\cap F_t$ injectively to $A_{t-s}$. Thus for each set of $m$ distinct centers,

$$
\sum_s r_s\le S(N)+\binom m2D_N .
\tag{3}
$$

Finally every nondiagonal representation uses one entry strictly between $s/2$ and $s$, and each entry in that interval supplies at most two orders. Hence

$$
r_s\le 1+2\big(S(s-1)-S(\lfloor s/2\rfloor)\big).
\tag{4}
$$

**Conditional (binary saturation).** Write $c=\sqrt{8/\pi}$, and suppose the limsup equals $c$ for one of the four orientations. The Phase 52 hypotheses give $S(N)\sim c\sqrt N$ and $\sum_{s\le N}|r_s-2|=o(N)$. In fact the following argument applies to every genuine binary support with these two asymptotics. Equation (2) gives $D_N=o(\sqrt N)$, uniformly over all shifts $h>0$, including shifts depending on $N$.

Fix $\epsilon>0$. The number of centers $s\le N$ with $r_s\ge\epsilon\sqrt N$ is bounded in terms of $\epsilon$ for large $N$. Otherwise choose a fixed integer $m>c/\epsilon$ of them and apply (3). For all these centers together, (3) then bounds their total multiplicity by $c\sqrt N+o(\sqrt N)$. Equation (4) bounds their maximum by $\kappa\sqrt N+o(\sqrt N)$, where $\kappa=(2-\sqrt2)c$. To see uniformity for $s\le N$, split off finitely many small $s$ and bound the $o(\sqrt s)$ error by an arbitrarily small constant times $\sqrt N$ on the remaining range.

Here $c/2<\kappa<c$. For a nonnegative vector of sum at most $c$ and maximum $M\le\kappa$, its squared sum is at most $\kappa^2+(c-\kappa)^2$. For $M\le c/2$ it is at most $Mc\le c^2/2$. For $M\ge c/2$ it is at most $M^2+(c-M)^2$, increasing for $M\in[c/2,\kappa]$. Apply this to subsequential limits of the bounded-length vectors of scaled multiplicities, padding with zeros as needed. For every $\epsilon>0$ this gives

$$
\limsup_{N\to\infty}\frac1N
\sum_{\substack{s\le N\\r_s\ge\epsilon\sqrt N}} (r_s-2)^2
\le M_*=\frac8\pi(9-6\sqrt2)<2.
\tag{5}
$$

The replacement of $r_s^2$ by $(r_s-2)^2$ is harmless since the sum of the scaled multiplicities is bounded. The strict comparison also follows from $\pi>3$ and $\sqrt2>7/5$.

Subtract (5) from the Phase 52 squared-tail limsup, using a subsequence for that lower bound and the eventual upper bound in (5). For every fixed $K\ge2$ and every $\epsilon>0$ this yields

$$
\limsup_{N\to\infty}\frac1N
\sum_{\substack{s\le N\\K<r_s<\epsilon\sqrt N}}(r_s-2)^2
\ge 2-M_*.
\tag{6}
$$

On these columns $(r_s-2)^2\le\epsilon\sqrt N(r_s-2)$. The normalized absolute tail thus has limsup at least $(2-M_*)/\epsilon$ for every $\epsilon>0$. In particular

$$
\forall K\ge2,\qquad
\limsup_{N\to\infty}\frac1{\sqrt N}
\sum_{\substack{s\le N\\r_s>K}}(r_s-2)=+\infty .
\tag{7}
$$

This excludes every genuine support with the critical counting profile and $O(\sqrt N)$ absolute error. It also excludes a gap in multiplicity measured at the column's own scale. Suppose that for some $K\ge2$ and $\eta>0$, every sufficiently large $s$ with $r_s>K$ satisfies $r_s\ge\eta\sqrt s$. On each dyadic interval $2^{j-1}<s\le2^j$, these high columns lie above the threshold $(\eta/\sqrt2)\sqrt{2^j}$. By (5) their squared error on the interval is at most $(M_*+1)2^j$ for large $j$. Summing up to the next power of two shows that the squared tail above $K$ through $X$ is $O(X)$. But in (6) any such $s$ with $r_s<\epsilon\sqrt N$ satisfies $s<(\epsilon/\eta)^2N$. After division by $N$ its whole contribution, summed with the other such columns, is $O((\epsilon/\eta)^2)$, with constants independent of $\epsilon$. For small $\epsilon$ this contradicts (6). Thus for every $K\ge2$ and $\eta>0$ there are infinitely many $s$ with $K<r_s<\eta\sqrt s$.

The same infinite-limsup statement holds for the carry absolute tail $\sum_{j\le N:\,|T_j-2|>K}|T_j-2|$ for every fixed $K\ge1$ in an actual quadratic orientation. Write $D_j'=T_j-2$. The recurrence gives $r_j-2=2D_{j-1}'-D_j'-Ba_j$. For $r_j-2>3K+|B|$, at least one of the two deviations has magnitude greater than $K$. Their weighted absolute sum over the deviations above $K$ then exceeds $K$, and bounds $r_j-2$ after multiplication by $1+(3K+|B|)/K$. Sum this estimate and use (7). The initial carry adds at most a fixed term.

## 4. Discriminating tests and the binary polynomial

**Paper proof.** The four polynomial pairs $(B,C)$ are $(2,-1)$ for $\sqrt2-1$, $(-4,2)$ for its complement, $(1,-1)$ for $\varphi-1$, and $(-3,1)$ for its complement. For any canonical binary word of value $y\in[0,1)$, put $P(X)=X^2+BX+C$, $b=2^k$, $p=\lfloor by\rfloor$, $u=by-p$, $q_h=\lfloor2^hu\rfloor$, and $X_k=\sum_{i=1}^k a_iq_{k-i}$. For the true convolution define $T_0^*=-C$ and advance $T^*_j=2T^*_{j-1}-r_j-Ba_j$. With $Q_k=p^2+Bbp+Cb^2$ and $L_k=p^2-b\sum_{j\le k}r_j2^{k-j}$, the exact prefix identities are

$$
L_k=Q_k+bT_k^*,\qquad
T_{2k}^*=-Q_k-Bq_k-2X_k .
\tag{8}
$$

The first follows by unrolling the carry at $k$. At $2k$ the true prefix-prefix product contributes $p^2$, the cross terms contribute $2X_k$, and two indices past $k$ cannot contribute. This gives the second identity. The analytic tail $U_m=\sum_{j>m}(r_j+Ba_j)2^{m-j}$ has $|U_m|=O(m+1)$ by the pair cap and satisfies $T_m^*-U_m=-2^mP(y)$. The carry initialized at the required $-C$ equals this true analytic tail exactly when $P(y)=0$.

- **BA-237.** The model's $\widetilde r_s$ obeys the stated diagonal, affine and cap conditions. The combinatorial normalization in (4) alone also permits its peak height $2^{j-1}-2$ at $s\in[4^j,2\cdot4^j]$ for large $j$. If $\widetilde r_s$ were a true convolution of its scheduled support, (2) would give $D_N=o(\sqrt N)$. In the full annulus with $N=2\cdot4^j$, the $1024$ peaks have total multiplicity $1024(2^{j-1}-2)$, contrary to (3), which bounds it by $S(N)+o(\sqrt N)$. These peaks also violate (5), since their normalized squared error along these annuli tends to $128$, and (7) fails because their total absolute error is $O(\sqrt N)$. The exact injection and common support in (2)–(3) are the steps unavailable for the synthetic columns. For the actual scheduled binary word the recurrence initialized at $-C$ differs at all sufficiently large cuts from its synthetic polynomially bounded states. The scheduled word differs from the named root, so its $P(y)\ne0$ and (8) gives the exponentially growing discrepancy with the $O(m+1)$ analytic tail. [Phase 52 construction](../phase52/w1-q1-quadratic-rigidity-sol.md#4-a-sharp-boundary-for-tests-on-linked-recurrence-states)
- **True split bits.** Take $E=(P_0\cup2P_0)\setminus\{0\}$, where $P_0$ consists of integers with binary ones only at even places, counting the units place as $0$. Equations (2)–(4) hold outright. At $N=4^j-1$, there are at least $2^{j-1}-1$ positive pairs $(i,i+1)$ in $P_0\cap[1,N]$, from the admissible $i>0$ with units digit $0$. The sum $s=(4^j-1)/3$ also has at least $2^j-2$ same-side ordered representations. The ordered mass up to $N$ is at least $3(2^j-1)^2$, from the cross pairs and the $P_0$-side pairs. Thus $D_N$ can have square-root order and the absolute defect is linear along these cuts. The hypotheses of (5)–(7) fail even though the ordinary columns have density one. Its binary word has ones at positions $1,2$ and value at least $3/4$, outside all four quadratic roots used here. Equation (8) holds algebraically for its genuine products, and $T_m^*$ has an exponential component inconsistent with the required quadratic tail.

**Open.** The binary norm identities separate the actual arithmetic from each model. The new tail obstruction itself uses true convolution and the saturation asymptotics. It remains compatible with growing multiplicities below $\epsilon\sqrt N$ and super-square-root, sublinear absolute error. A bound on that part of the tail for the actual polynomial would be needed to deduce strictness from (6).

## 5. Replay and scope

**Finite certificate.** The [standalone verifier](../../scripts/phase53_q_sqrt2_phi_sol.py) audits its own AST for assertions, true division, inexact literals, forbidden numeric constructors and non-whitelisted imports. It uses integers and $\texttt{Fraction}$ for the exact arctangent enclosures of the BA-237 schedule. The run begins with the aperiodic model's first three stages, checks the two unit recurrences through exponent $360$ and the norm residues, and checks complementary copies within $384$ true ternary digits at shifts $1$ through $36$. There are $6127$ eligible cut pairs for $\sqrt2$, $6246$ for $\varphi$, and $2941$ golden odd-shift sharpenings. The binary run checks all $512$ subsets of $[1,9]$, with $87552$ fiber intersections, and split-bit depths $2$ through $7$. It reconstructs each BA-237 orientation through $131072$ places with $1024$ peaks of height $126$ in a single annulus. For every orientation the maximum actual multiplicity at those pulse cuts is $12$. It also checks the genuine linked products for the roots and the failure of the purported quadratic states for the two models. These are finite measurements and identity checks. The conclusions in Sections 1–4 follow from the paper arguments.

    python -I -B scripts/phase53_q_sqrt2_phi_sol.py
    python -I -B -O scripts/phase53_q_sqrt2_phi_sol.py

Windows AMD64, CPython 3.13.13. Both processes exited $0$ with empty stderr. Raw stdout was byte-identical at $714$ bytes (11 CRLF line endings; LF-terminated output on Linux/Hail is $703$ bytes, with its LF digest recorded in `notes/phase53/verification.md`). The script bytes were stable across both runs.

- Script SHA-256 `42b2ddf3dccf050fadab01ebd438bc6e88ba3a74e81e449c8eab092c9d295574`
- Stdout SHA-256 (Windows CRLF, 714 bytes) `0a67802c4ad147db0f353a3ea2d7b0c7d57998bb640c9e360e034f29536d5486`
