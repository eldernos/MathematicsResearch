# Phase 44 Campaign I — Track A

**W1-A-ArithmeticBalance-Sol.** Let $x=\ln 2$, let $R_n=\sum_{m=1}^n 2^{n-m}/m$, and put $q_n=\lfloor R_{n+1}\rfloor-2\lfloor R_n\rfloor$ for $n\ge1$. Each $q_n$ belongs to $\{0,1,2\}$. Classify each run of 1s in $(q_n)$ by its first subsequent symbol 0 or 2, scanning forward past the prefix when needed to resolve its terminal run. Every position $n$ in a run ending in 0 contributes a binary 1 at digit $n+1$ of $x$. Runs ending in 2 contribute binary 0s. The remaining binary 1s occur immediately before positive wrap episodes, whose starts number at most $(1+o(1))N/\log_2 N$ through time $N$. Thus the proportion of positions in runs of rational carries ending in 0 has the same lower and upper limits as the binary 1-frequency of $\ln 2$. Section 2 proves this and gives a joint formula using a different positive Taylor expansion for $1-\ln 2$.

The wrap-start bound controls only the correction term in this count. The limiting proportion of positions in runs ending in 0 remains **Open**.

**Paper proof** applies to the new theorems and barriers below. **Finite certificate** applies to the exact instances checked by the [companion verifier](../../scripts/phase44_arithmetic_balance_sol.py). **Conditional** applies when a target-specific asymptotic hypothesis is still required. **External input** applies to Bertrand's postulate in §3. The repository's AC-03 is **Kernel-verified**. This note supplies no new **Kernel-verified** or **Lean-supported paper proof** results. Simple normality of $\ln 2$ and a strict asymptotic frequency interval for it remain **Open** here. Cross-provider AI review is not independent human peer review.

The Taylor orbit used here is classical. Bailey and Crandall use it in a dynamical approach to full normality under their Hypothesis A. The statements below concern first-order digit information and do not assume that hypothesis. [Bailey and Crandall, 2001](https://doi.org/10.1080/10586458.2001.10504441)

## 1. Scalar and pairing criteria (A1)

For $b\ge2$, use greedy digits $d_{n+1}=\lfloor b u_n\rfloor$, where $u_n=\{b^n x\}$ and braces denote fractional part in $[0,1)$. Let $F_{d,N}(x;b)$ be the proportion of digit $d$ in digits 1 through $N$. Its lower and upper limits are $f_d^-,f_d^+$. The binary digit-1 interval is $[1/2,1)$.

**Scalar identity (Paper proof).** For every $a\ge0$ and $L\ge1$,

```math
\sum_{n=a}^{a+L-1} d_{n+1}
  =(b-1)\sum_{n=a}^{a+L-1}u_n+u_a-u_{a+L}.
```

Indeed $d_{n+1}=bu_n-u_{n+1}$. In base 2, the limit points of the prefix 1-frequency and the prefix state mean coincide, including both extremal limits, because the endpoint error is less than 1 before division by $N$. The state mean tends to $1/2$ exactly when $x$ is simply normal in base 2. For every $b>2$, the rational with repeating digits $0,b-1$ has mean state $1/2$ and misses all interior digits.

**Pairing bounds (Paper proof).** In a prefix of $N$ orbit times choose $P$ disjoint unordered pairs, with $U=N-2P$ times unmatched. Write $E=\sum_{\{i,j\}}|u_i+u_j-1|$. Then

```math
\left|F_{1,N}(x;2)-\tfrac12\right|
\le \frac{E+U/2+|u_0-u_N|}{N}.
```

Sum the centered states pairwise and bound each unmatched state by $1/2$ in absolute value. A fixed-point-free involution of the matched indices specifies exactly such a certificate. One can also group into disjoint finite sets $G$, using $|\sum_{n\in G} u_n-|G|/2|$ per group in place of the pair errors. If the witnesses are digits instead of states, let $B$ be the number of pairs with equal digits. Then the bound is $(B+U/2)/N$, by summing the centered digits. This coefficient is sharp when all unmatched digits and all equal pairs have the same digit. Any binary word admits a pairing with $B=0$ and $U=|2N F_{1,N}-N|$ by matching zeros to ones. A search certificate therefore needs an arithmetic rule for generating and checking the pairs, or an independent bound on unmatched times. Pairing a digit table after reading it just restates the count.

Reflection symmetry of the empirical state laws suffices if, for example, there are pairings with $E+U=o(N)$. It is stronger than scalar balance. The rational $11/63=0.\overline{001011}_2$ has three 1s in its six-digit period, and its complemented word 110100 is absent from the rotations of 001011. The orbit therefore has balanced mean and no reflected state in the same orbit. For a non-dyadic point $u$, the digits of $1-u$ are the complements of those of $u$, as proved in §4.

## 2. The Taylor orbit and the two wrap processes (A2)

Set $x=\ln 2$, $r_n=\{R_n\}$, $u_n=\{2^nx\}$ and $\delta_n=1/(n+1)$. Integrating the geometric series on $[0,1/2]$ gives $x=\sum_{m\ge1}2^{-m}/m$. Write

```math
t_n=2^nx-R_n=\sum_{j\ge1}\frac{2^{-j}}{n+j},
\qquad R_{n+1}=2R_n+\delta_n,\qquad t_{n+1}=2t_n-\delta_n.
```

For $y=1-x$ use the independent term formula

```math
S_n=\sum_{m=1}^n\frac{2^{n-m}}{m(m+1)}
    =2^n-R_n-\delta_n,\qquad
v_n=2^n y-S_n=\delta_n-t_n.
```

The partial-sum equality follows by subtracting the sum with $1/(m+1)$ from the sum with $1/m$, shifting its index, and using the recurrence. Dividing by $2^n$ and taking limits identifies the full positive series with $y$. In particular $v_n=\sum_{j\ge1} 2^{-j}/((n+j)(n+j+1))$ and both tails are positive and decreasing. Since the weights $2^{-j}$ sum to 1 and have mean index 2, the inequality $1/z\ge 2/a-z/a^2$ for $z,a>0$, strict for $z\ne a$, gives $t_n>1/(n+2)$. Thus

```math
0<t_n<\frac1{n+1},\qquad 0<v_n<\frac1{(n+1)(n+2)}.
```

We use irrationality of $x$ to rule out dyadic boundaries and an infinite trailing run of carries 1. If $x=a/b$ with positive integers $a,b$, then $e^a=2^b$. To see the contradiction, put $P_k(z)=z^k(a-z)^k/k!$. Its derivatives at zero are integers, since terms of degree $j\ge k$ have coefficients in $\mathbb Z/k!$ and $j!/k!$ is integral. Symmetry gives the same at $a$. Integration by parts shows $\int_0^a e^zP_k(z)\,dz$ is $e^a$ times one integer plus another integer. Since $e^a=2^b$, the integral is a positive integer bounded by $a e^a a^{2k}/k!$, which tends to zero. This uses the same integration-by-parts method as Niven's irrationality proof for $\pi$. [Niven, 1947](https://www2.math.upenn.edu/~deturck/m360/niven.pdf)

### 2.1 Exact rational test and bounds for the signed means

**Two-tail theorem (Paper proof).** For $n\ge1$ define $c_n^+=\lfloor r_n+t_n\rfloor$, $c_n^-=\lfloor\{S_n\}+v_n\rfloor$ and $z_n=\mathbf 1_{r_n>1-\delta_n}$. Then

```math
u_n=r_n+t_n-c_n^+,\qquad
1-u_n=\{S_n\}+v_n-c_n^-,\qquad c_n^++c_n^-=z_n.
```

The first two formulas are floor decompositions, with carries in $\{0,1\}$. The sum of the two rational states is $1-\delta_n$ when $r_n\le1-\delta_n$ and $2-\delta_n$ otherwise. At equality $\{S_n\}=0$, so the test is strict. Adding the equations proves the third formula. Equivalently, $c_n^+=1$ exactly when $u_n<t_n$, and $c_n^-=1$ exactly when $1-u_n<v_n$, by subtracting each positive tail from its true state.

Write $M_N=\sum_{n=1}^N r_n$, $Z_N=\sum_{n=1}^N z_n$ and $W_N^\pm=\sum_{n=1}^N c_n^\pm$. The state sum is $M_N-W_N^++\sum_{n=1}^N t_n$. It lies between $M_N-Z_N$ and $M_N+\sum_{n=1}^N\delta_n$. Applying §1 at times 1 through $N$ introduces an endpoint of absolute value less than 1. Changing from digits 2 through $N+1$ to digits 1 through $N$ costs at most one more digit. In particular

```math
\liminf_N \frac{M_N-Z_N}{N}
\le f_1^-(x;2)\le f_1^+(x;2)
\le \limsup_N \frac{M_N}{N}.
```

**Conditional.** If the rational tests have $Z_N=o(N)$, simple normality of $x$ is equivalent to $M_N/N\to1/2$. More generally it is equivalent to $(M_N-W_N^+)/N\to1/2$. The harmonic bound on the tails controls circle error, while a crossing changes the ordinary fractional representative by nearly 1.

### 2.2 Entries, exits and integer carries

**Wrap-episode theorem (Paper proof).** An episode is a maximal consecutive string of $c_n^+=1$ or, separately, of $c_n^-=1$. Every positive episode is an initial segment of a zero run of the digits $d_{n+1}$, possibly starting at the first time under consideration. Every negative episode is an initial segment of a one run.

A positive wrap implies $u_n<t_n\le1/2$, so the digit is zero. If the previous digit was also zero, then $u_{n-1}=u_n/2<t_{n-1}$ and the preceding time wrapped as well. A negative wrap implies $1-u_n<v_n\le1/2$, so the digit is one. When the previous digit was one, $1-u_{n-1}=(1-u_n)/2<v_{n-1}$. Therefore a wrap forces every earlier time in its run to wrap. In a zero run ending at time $e$ just before a one digit (the first one occurs at digit $e+1$), the positive membership test at time $n<e$ in the run is $2^{n-e}u_e<t_n$.

Let $E_N^\pm$ count episode starts at times 1 through $N$, including a start at time 1 if its wrap is already present. For $1\le M\le N$ let $H=\lfloor\log_2(M+1)\rfloor$. A positive start at $n\ge M$ yields $H$ consecutive zeros starting at digit $n+1$, since $u_n<2^{-H}$. A negative start yields $2H$ consecutive ones, since $1-u_n<2^{-2H}$. The charged digit intervals from distinct starts are disjoint: distinct starts on one side are in different runs, and opposite sides charge opposite symbols. Their union has length at most $N+2H$ even when a charge extends past the prefix. Starts below $M$ contribute weight at most $2(M-1)$, since the two wrap types are disjoint. Consequently

```math
E_N^+ +2E_N^-
\le 2(M-1)+\frac{N+2H}{H}.
```

Taking $M=\lfloor N/(\log_2 N)^2\rfloor$ for large $N$ makes the right side $(1+o(1))N/\log_2 N$. Each exit through the prefix belongs to a start, including a possibly inherited episode. In particular the variation of both wrap flags together is $O(N/\log N)$. The episode lengths still enter the mean.

For the positive process, $q_n=\lfloor 2r_n+\delta_n\rfloor$ and

```math
q_n=d_{n+1}+2c_n^+-c_{n+1}^+.
```

Subtract the identities $\lfloor R_i\rfloor=\lfloor 2^i x\rfloor-c_i^+$ at the two successive times, with weight 2 at time $n$. If $c_n^+=1$, the digit is zero, and $q_n$ is 1 on persistence or 2 on exit. If $c_n^+=0$ and $c_{n+1}^+=1$, the previous digit must be one by the initial-segment proof, so $q_n=0$. If both flags vanish, $q_n=d_{n+1}$. In particular, $q_n=1$ preserves the flag, $q_n=0$ forces the current flag zero, and $q_n=2$ forces it one. An infinite trailing string of 1s in $(q_n)$ would hold the flag constant and give an eventually constant digit string, contradicting irrationality. Hence every run of 1s can be labeled using its next non-1 symbol, and the formula in the opening paragraph holds. For a prefix, one can scan the rational recurrence through the first non-1 at or beyond the final symbol when needed. If the scan is stopped earlier, the unresolved terminal run contributes at most its length to the uncertainty. The number of symbols 2 through $N$ is at most $E_N^+$.

### 2.3 Why wrap duration needs new arithmetic

**Barrier (Paper proof).** Use the same Taylor tails and forcing, but replace the initial state with $R'_0=x'-x$ for $x'\in(0,1)$. Then $R'_n=2^nx'-t_n$. Use for $x'$ the binary string $0^1 1^1 0^2 1^2 0^3 1^3\cdots$. It is simply normal because each complete pair of runs is balanced and the final incomplete pair has length $O(\sqrt N)$. The positive wrap density in the first $N$ times is $1/2+O((\log N)/\sqrt N)$. Indeed in a zero run, any time with at least $\lceil\log_2(N+2)\rceil$ remaining zeros has $u'_n<1/(N+2)\le1/(n+2)<t_n$ for $n\le N$. At most $O(\sqrt N\log N)$ zeros near run ends are omitted, and no one digit wraps. The circle error is bounded by $t_n$ everywhere. Thus the forcing, the tail estimates and even simple normality of an orbit do not by themselves give negligible wrap density. The example changes the initial state and gives no density statement for the rational Taylor states of $\ln 2$.

## 3. Arithmetic involutions and the fixed-offset obstruction (A3)

**Modular certificate (Paper proof).** Let $Q>1$ be odd and suppose $2^h\equiv-1\bmod Q$ for a positive integer $h$. For every nonzero residue $a\bmod Q$, the time map $j\mapsto j+h\bmod 2h$ on one $2h$-block of the orbit of $a/Q$ pairs the states $r/Q$ and $(Q-r)/Q$. To prove this, take $r=2^j a\bmod Q$ in $\{1,\ldots,Q-1\}$. The residue at $j+h$ is $-r\bmod Q=Q-r$, and $2^{2h}\equiv1\bmod Q$ closes the block. The states lie on opposite sides of $1/2$ because $Q$ is odd. Every multiple of $2h$ consecutive times has equal numbers of the two digits. The entire certificate is the modular power and the nonzero initial residue, independent of the number of repeated blocks.

For $Q=3^k$ one may take $h=3^{k-1}$. The base congruence is $2\equiv-1\bmod 3$. Cubing $-1+3^k s$ gives $-1$ modulo $3^{k+1}$. For $Q=2^h+1$ the congruence holds with the displayed $h$. Composite moduli can be tested componentwise using one common exponent. For 15 there is no such exponent: modulo 3 the exponent must be odd and modulo 5 it must be 2 modulo 4. A complementary residue in the full residue ring is useful only when the chosen orbit actually contains it.

**Logarithm-state obstruction (Paper proof, using External input for the last conclusion).** For $h\ge1$, choose a prime $p$ satisfying $n/2<p\le n$ and $p>4+5\cdot 2^h$. Then the reduced denominator of $R_n+R_{n+h}$ is divisible by $p$. Indeed $h<p$, so $n+h<3p<p^2$. The only denominators divisible by $p$ in the two sums come from $m=p$ and, possibly, $m=2p$ in $R_{n+h}$. In $p(R_n+R_{n+h})$ all denominators are prime to $p$, and reduction modulo $p$ gives

```math
2^{n-p}\left(1+2^h+\mathbf 1_{2p\le n+h}\,2^{h-2}\right)\pmod p .
```

When the indicator is 1, its term before reduction is $2^{n+h-2p}/2$ in the unfactored sum. Dividing by $2^{n-p}$ gives $2^{h-p-1}\equiv 2^{h-2}\bmod p$, using $2^{p-1}\equiv1\bmod p$ (multiplication by 2 permutes the nonzero residues). The exponent $h-2$ can be negative and is interpreted by a modular inverse. After multiplication by 4, the parenthetical factor is either $4+4\cdot2^h$ or $4+5\cdot2^h$. Both are strictly between 0 and $p$. If $R_n+R_{n+h}$ had denominator prime to $p$, its product by $p$ would reduce to zero. This proves the obstruction for every supplied prime witness, including $n=p$ when sufficiently large.

By Bertrand's postulate, for all sufficiently large $n$ there is a prime in $(n/2,n]$ (apply the postulate at $\lceil n/2\rceil$). Thus exact reflection $r_n+r_{n+h}=1$ is excluded simultaneously for all $h\ge1$ with $4+5\cdot2^h\le n/2$. This includes any fixed finite collection of offsets eventually. The same scope applies to an exact $r_n+r_{n+h}\equiv0\bmod1$ certificate. Approximate pairings and digit-only pairings can survive the obstruction. [Erdős's proof of Bertrand's postulate](https://acta.bibl.u-szeged.hu/13396/)

Exact reflection of the actual orbit at any two times would imply $(2^i+2^j)x\in\mathbb Z$, hence is impossible for irrational $x$. Across opposite logarithm signs the same-time reflection is automatic and the sum of the two digits is always 1. It imposes no within-orbit balance. The finite-offset Taylor obstruction is stronger for search purposes because rationals may admit exact within-orbit reflection, as the modular certificates show. It is specific to these truncations. A Padé, quadratic or Gaussian representation would need its own arithmetic identity with propagated error to use §1.

**Complementary rays and approximants (Paper proof).** For any odd $Q$ and $0<a<Q$, the two rays started at $a/Q$ and $(Q-a)/Q$ supply opposite digits at every corresponding time. With nonnegative multiplicities $g_j,k_j$ on the two rays at time $j$, their combined signed excess of ones over half the total mass is $\sum_j(g_j-k_j)(d_{j+1}-1/2)$, where $d_{j+1}$ comes from the first ray. Its absolute value is at most $\sum_j|g_j-k_j|/2$. Equal multiplicities give exact balance. As one way to realize both rays within a single orbit, if $Q>1$ divides $2^{2j}+1$ for some $j\ge1$, evaluation at $i=2^j\bmod Q$ defines a map from Gaussian integers to residues, because $i^2=-1$ is preserved. Multiplication by $i^2$ negates each residue, giving the half-turn at offset $2j$.

For the logarithm use the rational approximant $P(z)=2z/(1-z^2/3)$ to $\log((1+z)/(1-z))$. This is a Padé approximant of numerator degree 1 and denominator degree 2: both power series agree through degree 3. Integrating $2/(1-z^2)$ and expanding the rational function gives, for $0<z<1$,

```math
\begin{aligned}
0&<\log\frac{1+z}{1-z}-P(z)\\
 &=2\sum_{k\ge2} z^{2k+1}\left(\frac1{2k+1}-\frac1{3^k}\right)\\
 &\le \frac{2z^5}{5(1-z^2)} .
\end{aligned}
```

The coefficients are positive because $3^k>2k+1$ for $k\ge2$, by induction. At $z=1/3$ the approximant is $9/13$, with a modular half-turn at offset 6. On the quadratic side $7^2-2\cdot5^2=-1$ gives $\sqrt2-7/5=1/(25(\sqrt2+7/5))$, and the fractional model $2/5$ has a half-turn at offset 2. For any such approximant $a/Q$ with $\gcd(2,Q)=1$ and $0<a<Q$, a sufficient transfer condition at time $n$ is $2^n|x-a/Q|<1/(2Q)$ by the boundary margin in §5. With a fixed nonzero error it can certify only finitely many shifts. **Finite certificate.** Exact prefix floors give agreement for the first 9 digits between $\ln 2$ and $9/13$, followed by disagreement at digit 10. They give agreement for the first 4 digits between $\sqrt2-1$ and $2/5$, followed by disagreement at digit 5. These are finite measurements of classical digits.

## 4. Two independent digit-mass budgets (A4)

Let $0<x<1$ be non-dyadic and define $A_N=\lfloor 2^Nx\rfloor$, $B_N=\lfloor 2^N(1-x)\rfloor$. Since $2^Nx$ is nonintegral, $A_N+B_N=2^N-1$. Thus the two $N$-bit words are exact bitwise complements, and $F_{1,N}(1-x;2)=1-F_{1,N}(x;2)$.

**Packet theorem (Paper proof).** At a certified prefix, independently write $A_N$ and $B_N$ as finite sums of nonnegative integer packets. Write $w(m)$ for the number of ones of a nonnegative integer $m$. On each side let $J_N^\pm$ be the sum of the packet weights. Normalize the binary columns by repeatedly replacing two units $2^i$ with one unit $2^{i+1}$. Let $C_N^\pm$ be the total number of these replacements. The procedure terminates, since each replacement reduces the number of units by one and preserves their integer sum. At termination the remaining units give the unique binary expansion. In particular

```math
N(1-F_{1,N}(x;2))=J_N^--C_N^-,\qquad
NF_{1,N}(x;2)=J_N^+-C_N^+.
```

If $U_N^\pm$ are proved upper bounds on $J_N^\pm-C_N^\pm$, these give $1-U_N^-/N\le F_{1,N}(x;2)\le U_N^+/N$. The lower bound uses the independently certified packets for $1-x$. If $\limsup_N U_N^\pm/N\le\alpha_\pm$, the asymptotic interval is $[\max(0,1-\alpha_-),\min(1,\alpha_+)]$. Two budgets at $1/2$ suffice for balance. The interval also gives the frequency bounds for zeros by reflection of its endpoints.

For a positive series $x=\sum_m a_m$ and a finite selected set $I$, write $P_m=\lfloor 2^N a_m\rfloor$ for $m\in I$. The final packet is the floor of $\sum_{m\in I}\{2^N a_m\}+2^N\sum_{m\notin I}a_m$. A rational interval for this residual proves its floor when both ends are in one floor cell. Alternatively, an upper bound $K$ on the packet contributes at most the bit length of $K$ (zero when $K=0$). Carry lower bounds from some columns already improve the upper budgets. The same recipe applies to a different positive series for $1-x$. As usual, a bound at a sequence of lengths $N_j\to\infty$ with $N_{j+1}/N_j\to1$ suffices for asymptotic intervals, since the prefix counts differ by at most $N_{j+1}-N_j$ between successive lengths.

**Taylor packet obstruction (Paper proof).** For both positive series in §2, take the individual ungrouped packets $P_m$ at indices $m\le N$, with no carry deduction. On the $x$ side, each fixed $m=3^k$ with $k\ge1$ contributes $w(\lfloor 2^{N-m}/m\rfloor)=\tfrac12(N-m)+O_m(1)$ once $N\ge m$, by the modular certificate. On the $1-x$ side, use the infinitely many fixed $m=2^j$ for $j\ge1$. Its $m$th term is $2^{-(m+j)}/(2^j+1)$, with balanced period by the same certificate. Each such fixed index also contributes $N/2+O_m(1)$. For any fixed $K$, summing over $K$ members of the relevant subsequence gives $\liminf J_N^\pm/N\ge K/2$, even before adding the remaining packets. Hence both raw budget ratios tend to infinity. This obstruction applies to those uncompressed representations. It allows grouping or substantial deductions for carries.

**Arithmetic applications (Paper proof).** Put $\mathcal F=\{j!:j\ge1\}$ and $X=1/3+\sum_{m\in\mathcal F}4^{-m}$. Its positive complement representation is $\sum_{m\notin\mathcal F}2\cdot4^{-m}+\sum_{m\in\mathcal F}4^{-m}$. For $N=2k$ the omitted tails cannot change the prefix floors because each series has all base-4 coefficients in $\{1,2\}$, so its scaled tail is at most $2/3$. On the $X$ side the uncompressed budget is $k+|\mathcal F\cap[1,k]|$. Each factorial position merges exactly two units within its binary pair, giving $k$ after the carry deduction. The other side has weight $k$ directly. Every pair of digits therefore contains exactly one 1. The base-4 expansion has infinitely many 2s and unbounded gaps between them, so it is not eventually periodic. A rational expansion is eventually periodic by finiteness of the division remainders, which proves irrationality. Adjacent 00 or 11 can occur only at a boundary between different pair types. Factorials have density zero, since $j!\ge2^{j-1}$, so each of these two words has frequency zero. Thus $f_0^-=f_0^+=f_1^-=f_1^+=1/2$ for $X$. The words 000 and 111 never occur because any three consecutive digits contain a complete balanced pair.

For a strict interval without a balance hypothesis, take $Y=\sum_{m\ge1}a_m8^{-m}$ with any coefficients $a_m\in\{1,3\}$. Its positive complement uses the coefficients $7-a_m\in\{6,4\}$. The scaled tails at lengths $3k$ are less than 1 on both sides. The packets occupy disjoint binary triples and have weights at most 2 on either side, yielding the sharp universal interval $[1/3,2/3]$ for each digit, attained at the endpoints by constant sequences. With $a_m=1+2\mathbf 1_{m\text{ is a square}}$, the exact prefix mass at length $3k$ is $k+\lfloor\sqrt k\rfloor$. This irrational arithmetic example has $f_1^-=f_1^+=1/3$ and $f_0^-=f_0^+=2/3$. Irrationality follows again from the unbounded gaps between occurrences of the larger base-8 digit.

## 5. Transfer from balanced local models (A5)

**Transfer theorem (Paper proof).** Fix a radix $b\ge2$ and a digit $d$. For times $0\le n<N$ choose disjoint intervals $I_j=[a_j,a_j+L_j)$ of integer times and a model $y_j\in[0,1)$ on each. Write $V_j=\sum_{i=0}^{L_j-1}\mathbf 1_{J_d}(\{b^iy_j\})$ with $J_d=[d/b,(d+1)/b)$. Let $C=\sum_j L_j$, let $B\ge|\sum_j V_j-C/b|$, and let $E$ bound the number of covered times where the true and model indicators for $J_d$ differ. Then

```math
\max(0,(C/b-B-E)/N)\le F_{d,N}
\le\min(1,(C/b+B+E+N-C)/N).
```

Indeed the count on covered times differs from $\sum_j V_j$ by at most $E$. The uncovered count lies between 0 and $N-C$. Individual block discrepancies can be summed to obtain $B$, or signed deviations can cancel. More generally one may use one bound on the signed total $\sum_{j,i}(\mathbf 1_{J_d}(u_{a_j+i})-\mathbf 1_{J_d}(\{b^iy_j\}))$, which allows widely differing pointwise digits. With coverage $\liminf C/N\ge\rho$ and $\limsup (B+E)/N\le\epsilon$, the asymptotic interval is $[\rho/b-\epsilon,\ 1-(1-1/b)\rho+\epsilon]\cap[0,1]$. For full coverage and vanishing error, it gives simple normality if the test holds for every digit. The construction never requires long words to be uniform. If only complete blocks are used at length $N$, an intersected terminal block is counted among the uncovered times. Alternatively one can use truncated windows with independently controlled $B,E$. The prefix subsequence condition in §4 also applies.

A sufficient certificate for $E$ uses circle distance $\operatorname{dist}_{\mathbb R/\mathbb Z}$ to the boundaries of $J_d$ (including 0 when it is an endpoint). If the model state is farther than $\eta>0$ from both boundaries and the distance to the target is at most $\eta$, the short arc between the states stays in one component of the circle cut by the boundaries. Their indicators agree. Thus $E$ is at most the number of model states within $\eta$ of the boundary plus $\eta^{-1}$ times the total circle error. Boundary equalities are charged in the first term. For a rational model $a/Q$ with $\gcd(b,Q)=1$ and $0<a<Q$, every orbit state has distance at least $1/(bQ)$ from every digit boundary: the distance is an integral multiple of $1/(bQ)$, and a zero distance would give a residue divisible by $Q$. For bounded $Q$ with a vanishing average circle error this yields $E=o(N)$. A rational orbit started at a radix boundary can instead be checked by an exact digit-interval enclosure.

**Sharpness and rigidity (Paper proof).**

- In base 2, for $\rho\in(0,1]$, cover pair $j$ with 01 if $\lfloor j\rho\rfloor-\lfloor(j-1)\rho\rfloor=1$. Filling all other pairs with 00 gives the lower endpoint $\rho/2$. Filling them with 11 gives the upper endpoint $1-\rho/2$. For $\rho=0$ use no covered pairs and take ones exactly at positions $2^j$ for $j\ge1$, or complement that string. There are $O(\log N)$ exceptional digits in the first $N$ positions, giving frequencies 0 and 1. Both strings have infinitely many zeros and ones, so both are greedy expansions.
- On the covered pairs, the phase $1/3$ gives exact indicators. This model has zero finite-state dimension because a two-state bettor can cycle through 01 and bet its whole capital correctly at every step.
- The phases $1/3$ and $2/3$ have equal digit counts on any even-length overlap, with opposite digits at every position. For $x=1/3$, both phases give zero signed count error on every even-length block. The models may therefore switch phases on arbitrarily long overlaps under the aggregate hypothesis. A phase that disagrees with the target at the start has circle error $1/3$ throughout the block.
- AC-03 separates distinct models under small mean circle error and its other hypotheses. Aggregate transfer instead tests signed digit counts. [AC-03 proof](../overlapping-certificates.md#rigidity-on-shared-samples)

**Circle-error barrier (Paper proof).** Fix $m\ge1$, take the balanced model $1/(2^m+1)=0.\overline{0^m1^m}_2$, and take the target $0$. The model states on each half cycle have circle distance to zero at most $2^i/(2^m+1)$ for $0\le i<m$, by the modular reflection formula and the explicit first half. The average circle error per period is less than $1/m$. The covered digit mismatch rate is exactly $1/2$. Already for lengths $L=m2^m$ the period divides $L$ and the denominator $2^m+1$ is at most $L$ for $m\ge2$. Hence a polynomial denominator bound, balance, full coverage and vanishing mean circle error do not alone imply first-order transfer. The digit-boundary count or another guarantee controlling the signed comparison is essential under those hypotheses.

## 6. Certificate interfaces and milestones (A6)

The following are search interfaces for Campaign X Track T4. Every finite receipt holds only at its stated prefix or block scale. An asymptotic promotion needs a uniform proof covering all prefixes, or scales whose successive lengths have ratio tending to one and quantitative bounds that survive interpolation.

1. **Prefix balance and reflection.** Store the radix, prefix or window, exact rationals or signed dyadic state enclosures, and either a disjoint pair list, a parametric involution, or disjoint groups. Check index range, no reuse, and the sum of the error budgets in §1. For a modular generator store $(a,Q,h)$, verify the nonzero residue and the power congruence, and use $2h$ for the covered cycle length. These are finite floor/sum and residue identities. The binary scalar limit follows from a vanishing normalized endpoint bound.
2. **Logarithm wraps.** Store $n$, reduced fractions for $R_n,S_n$ or a recurrence start and length, $q_n$ and the strict flag $z_n$. For a tail bracket sum the first $K$ terms of $t_n$ and add at most $2^{-K}/(n+K+1)$ for the residual. For $v_n$ the corresponding remainder bound is $2^{-K}/((n+K+1)(n+K+2))$. Verify the bracket by summing the remaining geometric weights. Resolve a floor or digit only when the entire interval is contained in its cell, or use the forward label in §2.2 for a run of rational carries, recording the terminal symbol. An unresolved residual or run retains an explicit uncertainty budget. Lean core lemmas are the exact floor decompositions, strict comparison for $z_n$, the carry cases, and the injection from episode starts to disjoint digit intervals.
3. **Two packet ledgers.** Store a prefix length, two positive representation identifiers, finite selected terms and residual brackets, and per-column carry counts or lower bounds. For the fully normalized identity check the integer packet sums by independent floor enclosures, verify carry conservation and verify that the two floor words sum to $2^N-1$. The existing [Lean digit-sum carry identity](../../NormalityChecker/DigitMassTransfer.lean) supplies a starting lemma for normalization.
4. **Local transfer.** Store the disjoint time windows, reduced model phases, digit count vectors and a rational error ledger. Verify exact count, boundary margin and a summed circle-error enclosure, or a signed aggregate indicator difference from digit-interval enclosures. Report coverage, lower and upper bounds, and the sizes of uncovered and unresolved intervals. The finite counting proof in §5 requires only additive counts and endpoint inequalities.
5. **Obstruction receipts.** For a proposed exact log-state reflection return $(n,h,p)$, the two candidate numerators modulo $p$ from §3, and whether $2p\le n+h$. Verify the nonzero residue independently. For carry budgets or local transfer, include the contrasting families in §§4–5 as regressions so successful finite arithmetic cannot silently bypass a necessary hypothesis.

**Paper proof milestones.** The actual logarithm has a rational joint wrap test, an explicit bound for counts of episode starts, and a classification of binary ones via terminal symbols of rational carry runs. The same work excludes exact short-offset Taylor reflections and ungrouped Taylor packet budgets on both sides. For arithmetic series with designed coefficients, the factorial and square examples give intrinsic exact frequencies, and the local transfer bounds give sharp first-order limits even with periodic models.

**Finite certificate milestones.** The verifier tests the identities and boundary cases using integers and rational arithmetic. It certifies 262 ones in the first 512 binary digits of $\ln 2$, with five positive wraps and zero negative wraps among times 1 through 512. It exercises a negative wrap and equality at the joint threshold separately with rational test states. It also checks real floor enclosures, residue involutions, packet normalization and model coverage on their respective witnesses. These checks are finite measurements when applied to classical digits. **Open.** An all-scale balance law for rational carry-run lengths, an all-scale bound for $Z_N$ or an independent two-sided arithmetic budget for $\ln 2$ would progress the classical target. No finite prefix in this note establishes such a law.
