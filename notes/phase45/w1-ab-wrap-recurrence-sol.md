# Phase 45 Campaign I · Wrap duration and odd-denominator logarithm states

Let $R_n=\sum_{a=1}^n2^{n-a}/a$, $r_n=\{R_n\}$, and $q_n=\lfloor 2r_n+1/(n+1)\rfloor$. Mark time $n\ge1$ when $r_n>1-1/(n+1)$. Each maximal marked interval is entirely a positive or entirely a negative Taylor-wrap episode. Its last carry $q_n$ identifies the sign, so the entire duration can be counted from rational states. For the actual $\ln2$, the number of unwrapped positions through $N$ is at least $(1/(2\ln2\,\ln K)-o(1))(\ln N)^2$. The coefficient is approximately $0.5928$ with $K=3.376664$, using the repository's GF-182 and its prime number theorem input. Applying Marcovecchio's published irrationality exponent to dyadic approximants alone gives approximately $0.5663$ with limiting $K=3.57455391$. The formula is sharp under the corresponding run-end bound alone.

The odd-denominator recurrence gives exact digit guards and a prime-power formula for survival or cancellation of its largest local pole. The protected primes alone leave a full cylinder choice. On an interval of linearly many shifts, the same protected residues and the same updates can coexist with every binary word of that length if the remaining components of the initial residue are free.

**Evidence.** The numbered results are **Paper proof**, using the prior dyadic approximation input identified in §3. The remaining asymptotic hypotheses are **Conditional**. Section 7 reports **Finite certificate** measurements. The new results have no Lean proof here. Binary simple normality, positive lower transition density, positive lower densities for individual digits, and both $D^+(\ln2;2)<1$ and $D^-(\ln2;2)>0$ remain **Open**. Cross-provider AI review is not independent human peer review.

The foundations are GF-300–311, GF-319 and GF-322. [Phase 44 balance proof](../phase44/w1-arithmetic-balance-sol.md) · [Phase 44 intrinsic transfer](../phase44/w1-classical-intrinsic-sol.md) · [Registry](../../docs/registry/GF.toml) · [Lean statements](../../NormalityChecker/ArithmeticBalance.lean)

## 1. Rational duration recovery and signed digit mass (A1, A2)

Write $x=\ln2$, $u_n=\{2^nx\}$, $d_{n+1}=\lfloor2u_n\rfloor$ and $\delta_n=1/(n+1)$. Integrating a geometric series gives $x=\sum_{a\ge1}1/(a2^a)$. For $1-x$ use $S_n=\sum_{a=1}^n2^{n-a}/(a(a+1))$. Subtracting adjacent reciprocal terms gives $R_n+S_n=2^n-\delta_n$. The scaled tails $t_n=2^nx-R_n$ and $v_n=2^n(1-x)-S_n=\delta_n-t_n$ are positive and strictly decreasing. The weights $2^{-j}$, $j\ge1$, have sum 1 and mean index 2. Strict convexity of $1/y$ and of $1/(y(y+1))=\int_0^1 s^{y-1}(1-s)\,ds$ gives their lower bounds. The first denominator gives their upper bounds.

```math
\frac1{n+2}<t_n<\frac1{n+1},\qquad
\frac1{(n+2)(n+3)}<v_n<\frac1{(n+1)(n+2)}.
```

Their recurrences are $t_{n+1}=2t_n-\delta_n$ and $v_{n+1}=2v_n-1/((n+1)(n+2))$. Put $c_n^+=\lfloor r_n+t_n\rfloor$, $c_n^-=\lfloor\{S_n\}+v_n\rfloor$ and $z_n=[r_n>1-\delta_n]$, where brackets denote an indicator. The two corrected states are $u_n=r_n+t_n-c_n^+$ and $1-u_n=\{S_n\}+v_n-c_n^-$, using irrationality. The flags are 0 or 1 and satisfy $c_n^+=[u_n<t_n]$, $c_n^-=[1-u_n<v_n]$. Since $\{S_n\}=1-\delta_n+z_n-r_n$, adding the corrected states gives $z_n=c_n^++c_n^-$, including the strict boundary convention at $r_n=1-\delta_n$.

**Theorem 1.1 (Sign and duration).** The sign is constant on every run of marks $z_n=1$. Every carry before the last mark of a maximal marked interval is 1 for either sign. The last carry alone identifies the sign. An interval whose last mark is $e$ is positive if $q_e=2$ and negative if $q_e=1$.

**Proof.** A positive wrap forces $d_{n+1}=0$. It gives $u_{n+1}<2t_n$, and $2t_n+v_{n+1}=\delta_n+\delta_{n+1}<1$ for $n\ge1$, excluding a negative wrap there. A negative wrap forces $d_{n+1}=1$. It gives $1-u_{n+1}<2v_n$, and $2v_n+t_{n+1}=\delta_n<1$, excluding a positive wrap there. Taking differences of integer parts gives

```math
q_n=d_{n+1}+2c_n^+-c_{n+1}^+.
```

While an episode persists, the identity gives 1 for a positive episode and 1 for a negative episode. At the exit it gives 2 for a positive episode and 1 for a negative episode. An infinite marked episode would be a constant digit tail, excluded by irrationality. Thus looking ahead to the end of the last episode recovers exact occupancy in a finite prefix. Without that lookahead the unknown portion is bounded by the terminal marked run length. During persistence of a positive wrap, the gap $1-r_n$ evolves by doubling and subtracting $\delta_n$, so $t_n-(1-r_n)$ doubles exactly. □

**Corollary 1.2 (Two exact digit counts).** At times $1\le n\le N$, let $W_N^\pm=\sum c_n^\pm$, $B_d(N)=\#\{n:z_n=0,q_n=d\}$ for $d=0,1$, and $J_N=\#\{n:c_n^+=0,c_{n+1}^+=1\}$. The digit counts are

```math
A_1(N)=B_1(N)+W_N^-+J_N,\qquad
A_0(N)=B_0(N)+W_N^+-J_N.
```

On marked times the sign fixes the digit. At an unmarked time $q_n=d_{n+1}$ unless a positive wrap starts next, when $d_{n+1}=1$ and $q_n=0$. This proves both equalities. The Phase 44 start bound gives $J_N=O(N/\log N)$: a late start charges $\lfloor\log_2(\sqrt N+1)\rfloor$ following zeros, and the charges are disjoint because wraps start at the beginning of their run, as shown next. These shifted counts differ from counts of the first $N$ digits by at most one.

## 2. Logarithmic cost per run and the start-count barrier (A1)

**Theorem 2.1 (Clipped run excess).** For a digit run $[a,e)$ let $s=1$ for zeros and $s=2$ for ones. Write $L=e-a$, $H_s(e)=\lfloor\log_2\prod_{i=2}^{s+1}(e+i)\rfloor$, and $y_+=\max(y,0)$. If a prefix includes the first $P\le L$ times of the run, its wrap duration $W$ satisfies, for all sufficiently large $e$,

```math
\min(P,(L-H_s(e))_+)\le W\le\min(P,(L-H_s(e)+s+1)_+).
```

For either sign the sum of the lower expressions differs from the total duration by $O(N/\log N)$. The last run uses its true end $e$, even if it lies beyond the prefix.

**Proof.** Set $\xi=u_e$ for a zero run and $\xi=1-u_e$ for a one run, so $1/2\le\xi<1$. At remaining length $h=e-n$, the distance towards the relevant endpoint is $2^{-h}\xi$. Backwards motion halves the distance while increasing the tail, so wraps form an initial segment. If $h\ge H_s(e)+1$, the distance is less than the lower tail bound at $e$, which also bounds the tail below at $n$. If $h\le H_s(e)-s-1$, then $n+1\ge(e+3)/2$ eventually, since $H_s(e)=O(\log e)$. The upper tail bound is at most $2^s/\prod_{i=2}^{s+1}(e+i)\le2^{s-H_s(e)}\le2^{-h}\xi$. This gives both counts. A nonzero error on a complete run ending at or after $\sqrt N$ requires $L\ge H_s(e)-s\gg\log N$, so there are $O(N/\log N)$ disjoint such runs. Earlier positions contribute $O(\sqrt N)$ and the clipped last run adds at most $s+1$ error once its end is large. □

**Conditional.** Vanishing duration density is equivalent to sublinearity of the sum of clipped excess lengths. A stronger sufficient condition is that the upper fraction of positions in runs of length at least $H$ tends to zero as $H\to\infty$. For each fixed $H$, only finitely many wraps can occur in runs shorter than $H$, by the remaining-length test and the vanishing tails.

**Barrier 2.2 (Start bounds allow maximal wrap density).** Keep the two tails and change the initial heads to $R'_0=x'-x,\ S'_0=x-x'$, so $R'_n=2^nx'-t_n$ and $S'_n=2^n(1-x')-v_n$. All wrap tests and cost inequalities persist. For $0\le\alpha\le1$, concatenate the $k$-th zero and one runs with lengths $1+\lfloor\alpha k^2\rfloor$ and $1+\lfloor(1-\alpha)k^2\rfloor$. The zero fraction tends to $\alpha$ by summing the complete pairs and allowing $O(k^2)$ error out of $\Theta(k^3)$ positions for the last incomplete pair. At most $O(k\log k)$ positions are unwrapped by Theorem 2.1. Thus positive and negative wrap densities tend to $\alpha$ and $1-\alpha$ with sublinear starts. Maximal positive duration and positive duration under simple normality are both possible with this forcing.

In the other direction, concatenate $(0^k1^k)^{2^{k^2}}$ for $k=1,2,\ldots$. The number of positions before stage $k$ is $\sum_{i<k}2i\,2^{i^2}$, asymptotic to $2(k-1)2^{(k-1)^2}$. The remaining length is at most $k$, so the endpoint distance is at least $2^{-k-1}$ and both wraps are eventually absent. The incomplete pair has imbalance at most $k$, giving simple normality. The transition count is $o(N)$ since eventually all runs exceed any fixed length. For each fixed $g$, all but $o(N)$ sampled states begin with $g$ identical digits, so $D^+=1$. These examples change the initial heads. Any prescribed finite prefix can also be programmed using a dyadic translation of $x$, which keeps the modified initial heads rational.

## 3. A quantitative duration bound for the actual logarithm (A1, A5)

**Theorem 3.1 (Squared-logarithmic unwrapped mass).** Suppose every constant run beginning at sufficiently large time $a$ ends by $Ka+O(1)$, with $K>1$. Use the two tail schedules of §1 on this orbit. Then

```math
\liminf_{N\to\infty}\frac{N-W_N^+-W_N^-}{(\ln N)^2}
\ge \frac1{2\ln2\,\ln K}.
```

The coefficient is sharp under the stated run-end bound alone.

**Proof.** Fix $C>K$, $1<\lambda<C/K$ and let $M=\lfloor C^i\rfloor$. Take the first run endpoint $e$ at or after $\lceil\lambda M\rceil$. If it lies later, the run containing $\lceil\lambda M\rceil$ started no later than that time, so $e\le K\lceil\lambda M\rceil+O(1)$. Thus $e\le\lfloor C^{i+1}\rfloor$ for large $i$. Partition $[M,e)$ by its runs, clipping the first on the left. For $h=\lfloor\log_2(M+1)\rfloor-1$, the last $\min(h,l)$ positions of every piece of length $l$ are unwrapped. Their endpoint distance is at least $2^{-h-1}\ge1/(M+1)$, larger than either tail there. Since the pieces have total length $e-M\ge h$, the sum of the minima is at least $h$. The slabs are disjoint. Summing $h=i\ln C/\ln2+O(1)$ over completed slabs gives the stated coefficient with $C$ in place of $K$, and then $C\downarrow K$.

For sharpness choose zero runs starting at $a_i$ and ending at $e_i=\lfloor K a_i\rfloor$, separated by singleton ones, with $a_1$ large. Then $a_{i+1}=K a_i+O(1)$ gives $\ln a_i=i\ln K+O(1)$, by summing the exponentially decreasing logarithmic increment errors. Each completed zero run has $\log_2 e_i+O(1)$ unwrapped positions by Theorem 2.1. The singleton ones contribute $O(\log N)$ altogether and the final clipped run contributes $O(\log N)$ since its end is $O(N)$. Summing gives equality in the limiting coefficient. □

**Application to $\ln2$ (Paper proof using prior bounds).** A constant run of length $l$ beginning at time $a$ gives $\|2^a\ln2\|\le2^{-l}$. The Phase 36 estimate GF-182 at multiplier 1 gives $\|2^a\ln2\|>2^{-(K-1)a}$ eventually for $K=3.376664$, so the run ends by $Ka+O(1)$ and the coefficient is approximately $0.5928$. This route uses the repository's GF-182 with the prime number theorem as **External input**. [Phase 36 approximation theorem](../phase36/w1-log2-analytic-sol.md#1-two-opposite-rational-approximants-at-one-prime)

The published fallback uses Marcovecchio's bound $\mu(\ln2)<3.57455391$ as **External input**. For a nearest dyadic approximant $p/2^a$ the reduced denominator is at most $2^a$ and tends to infinity. The exponent bound therefore gives $\|2^a\ln2\|>2^{-(K-1)a}$ eventually with $K=3.57455391+\epsilon$ for each $\epsilon>0$. Letting $\epsilon\downarrow0$ in Theorem 3.1 gives the coefficient of approximately $0.5663$ with limiting $K=3.57455391$. [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)

If $T(N)$ counts transitions at shifts 1 through $N$, iterating the run-end inequality gives $T(N)\ge\ln N/\ln K-O(1)$. Both digits occur at least $\lfloor(T(N)-1)/2\rfloor$ times within the sampled prefix, by alternating transition orientations and omitting the final pair if it leaves the prefix. These lower count bounds have ratios to $N$ tending to zero.

## 4. Conservation and exact lifts (A2, A3)

**Theorem 4.1 (Weighted conservation).** For weights $a_n$, the corrected mean has the following decomposition.

```math
\begin{aligned}
\sum_{n=1}^N a_n(r_n-c_n^+-1/2)
={}&\sum_{n=1}^N a_n(q_n-c_n^+-\delta_n-1/2)\\
&+a_Nr_{N+1}-a_1r_1+\sum_{n=2}^N(a_{n-1}-a_n)r_n.
\end{aligned}
```

Substitute $r_n=q_n-\delta_n+r_{n+1}-r_n$ and sum by parts. The potential term has absolute value bounded by $|a_1|+|a_N|+\sum_{n=2}^N|a_n-a_{n-1}|$. For unit weights the harmonic correction is $O(\log N)$. For the opposite head $q_n^-=\lfloor2\{S_n\}+1/((n+1)(n+2))\rfloor$, adding the two digit identities gives $q_n+q_n^-=1+2z_n-z_{n+1}$. The corrected head phases $r_n-c_n^+$ and $\{S_n\}-c_n^-$ sum to $1-\delta_n$. Their difference is $2(r_n-c_n^+)-1+\delta_n$, so requiring its sum through $N$ to be $o(N)$ is equivalent to the corrected mean criterion below.

**Conditional (necessary and sufficient signed estimate).** Write $M_N=\sum_{n=1}^N r_n$. Simple normality is equivalent to each of $(M_N-W_N^+)/N\to1/2$ and

```math
B_1(N)-B_0(N)+W_N^--W_N^+=o(N).
```

The first follows from summing $d_{n+1}=2u_n-u_{n+1}$ and $u_n=r_n-c_n^++t_n$, with $\sum t_n=O(\log N)$; the second follows from Corollary 1.2. A positive lower mean of $(B_1+W_N^-)/N$ is exactly the remaining hypothesis for positive lower 1-density, and $(B_0+W_N^+)/N$ gives the corresponding one for 0.

**Lemma 4.2 (Exact lift and protected coefficients).** Summing the geometric weights $2^{n-a}$ over $a\le n\le N$ gives

```math
\sum_{n=1}^N R_n=2R_N-\sum_{a=1}^N\frac1a,\qquad
M_N\equiv2R_N-\sum_{a=1}^N\frac1a\pmod1.
```

The congruence is unchanged by subtracting wrap counts. More generally if $N/2<p\le N$ is an odd prime and $a_n$ are integers, then

```math
p\sum_{n=1}^N a_n r_n\equiv\sum_{n=p}^N a_n2^{n-p}\pmod p.
```

Only the term indexed by $p$ survives reduction modulo $p$ after multiplying the sums by $p$. The same reduction holds after any integer correction. For unit weights the right side is $2^{N-p+1}-1$, and at $N=p$ it is 1. More generally at $N=p$ every window with final weight nonzero modulo $p$ retains that pole, excluding any exact half-integer moment at those endpoints. The congruence for $M_N$ gives its fractional part, and the pole alone supplies no order-$N$ bound on its integer part.

## 5. Odd-state dynamics, guards and protected primes (A4, B1, B2)

**Theorem 5.1 (Common-denominator update).** At shift $j\ge2$ put $k=\lfloor\log_2 j\rfloor$, $m=j-k$, $d_a=a/2^{v_2(a)}$, $L_m=\operatorname{lcm}_{1\le a\le m}d_a$, and $A_j=\sum_{a=1}^m2^{j-a}/a$. Write $\{A_j\}=C_j/L_m$ with $0\le C_j<L_m$. For the next cutoff $m'$ the residue satisfies

```math
C_{j+1}\equiv 2\frac{L_{m'}}{L_m}C_j+
[m'=m+1]\,2^{j+1-m'-v_2(m')}\frac{L_{m'}}{d_{m'}}\pmod{L_{m'}} .
```

Evaluate the entering term only when $m'=m+1$. For every included term $j-a\ge k\ge v_2(a)$, so clearing the common denominator proves the update. Here $m'-m$ is 0 or 1, with a pause when $j+1$ is a power of 2, and $C_2=0,\ L_1=1$. Adding the exact terms with $m<a\le j$ to $C_j/L_m$ before taking the fractional part gives $r_j$.

**Theorem 5.2 (Guarded digit-interval and mass transfer).** Suppose a head phase $\rho$ and rational tail bounds $E_-\le E\le E_+$ satisfy $\{b^j x\}=\{\rho+E\}$ with $b\ge2$. For word length $l\ge1$, put $P=\lfloor b^l(\rho+E_-)\rfloor,\ Q=\lfloor b^l(\rho+E_+)\rfloor$. The actual $l$-digit word, read as an integer, belongs to the residues of $P,\ldots,Q$ modulo $b^l$ by monotonicity of the floor. For any set of words the number of shifts where all candidates belong to the set is a lower bound on its count. The number of shifts with at least one candidate in the set is an upper bound. The same argument with the minimum and maximum of any digit weight over the candidates bounds its total mass. This uses the full candidate range even when the real interval crosses the integer seam.

For the binary schedule the tail is $E=2^k\sum_{t\ge0}2^{-t-1}/(m+1+t)$. Let $M_0=1$ and $M_h=\sum_{i<h}\binom hi M_i$ for $h\ge1$. These are the moments of $2^{-t-1}$, by conditioning on $t=0$ or $t\ge1$ and shifting $t-1$ in the second case. The finite geometric identity gives the two enclosure endpoints

```math
E_h=2^k\sum_{i=0}^{h-1}\frac{(-1)^i M_i}{(m+1)^{i+1}},
\qquad
E_h+(-1)^hW_h,\qquad W_h=\frac{2^k M_h}{(m+1)^{h+1}} .
```

The signed remainder per term is $(-1)^h t^h/((m+1)^h(m+1+t))$, so the width is $O_h(j^{-h})$ by $2^k\le j$ and $m+1\ge j/2$. The order-one transition guard, using the two middle quarter cells, is exactly

```math
z+1/4+W_1\le C_j/L_m+E_1<z+3/4
```

for some integer $z$. For single digits use $l=1$ and the corresponding singleton residue. For alternative radices a first-order conclusion requires the counts for all $b$ digits or $b-1$ independent contrasts and the total count.

**Lemma 5.3 (Interior boundary ambiguity).** For fixed $b,l$, if the lifted enclosures have widths $O(j^{-\eta})$ with $\eta>0$, then at most $O_{b,l,\eta}(N/\log N)$ enclosures through $N$ hit a nonzero boundary of the $b^{-l}$-grid on the circle. At shifts $j\ge\sqrt N$, the actual phase on each hit is within $\epsilon=O(N^{-\eta/2})$ of a nonzero boundary. After $d$ steps with $l\le d\le\lfloor\eta\log_b N/4\rfloor$ the boundary has mapped to 0 and the orbit is within $b^d\epsilon$ of 0, too close to 0 for a second hit. Thus each interval of $\lfloor\eta\log_b N/4\rfloor+1$ shifts has at most $l$ hits. Initial shifts below $\sqrt N$ fit the claimed error. The same proof applies to the two interior endpoints of the transition guard. There is no such separation at the seam 0. To handle binary seam visits directly one can instead use Theorem 1.1 and Corollary 1.2.

**Corollary 5.4 (Strict upper discrepancy criterion).** Let $D_N$ be the extreme interval discrepancy of $u_1,\ldots,u_N$. Then

```math
D_N\le1-\min\left(1/4,\frac{\max(0,T(N)-1)}{2N}\right).
```

It suffices to bound positive excess on circle arcs, since the deficit on a half-open interval equals the excess on its complementary arc. Arcs of length at least $1/4$ have excess at most $3/4$. A shorter arc misses at least one member of each transition pair, whose two phases have circle distance at least $1/4$. There are at least $T(N)-1$ such pairs contained in the sample and each index is charged at most twice, proving the bound. In particular $1-D_N(\ln2;2)\gg(\log N)/N$ eventually by §3. If $T(N)=o(N)$ along a subsequence, then for every fixed $g\ge2$ all but $(g-1)T(N)+O(g)$ states begin with $g$ identical digits. They lie in an arc of length $2^{1-g}$ about 0. Using its complement and then sending $g\to\infty$ gives $D^+=1$.

Thus $D^+<1$ is equivalent to positive lower transition density, and hence by Lemma 5.3 to positive lower density in the explicit order-one moving-interval test. It is also equivalent to $\liminf_N N^{-1}\sum_{n=1}^N\|r_n\|>0$, with $\|\cdot\|$ denoting distance to the nearest integer. Each transition contributes at least $1/4$ to $\|u_n\|$, and the constant-word argument makes this mean tend to zero on any vanishing-transition subsequence. The means differ by at most $N^{-1}\sum t_n$. All three formulations remain **Conditional** for the actual logarithm.

**Theorem 5.5 (Prime-power pole formula).** Let $p$ be an odd prime and $p^a\le m<p^{a+1}$ with $a\ge1$. Put $K_p=\lfloor m/p^a\rfloor$ and $F_K=\sum_{h=1}^K2^{-(h-1)}/h$. Then

```math
p^a A_j\equiv 2^{j-p^a}F_{K_p}\pmod p.
```

The exponent of $p$ in the reduced denominator of $C_j/L_m$ is $a$ exactly when $F_{K_p}\not\equiv0\bmod p$. After scaling only the indices $hp^a$, $1\le h\le K_p<p$, survive. Fermat's theorem reduces $2^{-(h-1)p^a}$ to $2^{-(h-1)}$ using inverses modulo $p$. The integer part of $A_j$ does not affect the residue. The pole always enters at $K_p=1$ and can cancel or return when $K_p$ increases. For instance at $p=5,\ a=1$, $F_2=5/4$ and $F_3=4/3$, so the pole drops at $m=10$ and returns at $m=15$. In the protected range $m/2<p\le m$ the residue is $2^{j-p}\bmod p$, so equality at two shifts separated by $d$ while $p$ is protected requires $2^d\equiv1\bmod p$.

**Barrier 5.6 (Full cylinder freedom at fixed protected residues).** Start at large $j$ with cutoff $m$, let $H=\lfloor m/3\rfloor$, put $m_*=m(j+H)$, and protect all odd primes $m_*/2<p\le m$. There are starting states on the same odd denominator having every prescribed $H$-digit word and identical protected residues at all shifts from $j$ through $j+H$.

**Proof.** Put $s=\lfloor m/2\rfloor$, $Q=L_s$, coprime to all protected primes. The central binomial coefficient $\binom{s}{\lfloor s/2\rfloor}$ divides $\operatorname{lcm}(1,\ldots,s)$: its valuation at each prime is a sum of at most $\lfloor\log_p s\rfloor$ floor differences, each at most one. It is at least $2^s/(s+1)$, and removing the 2-part of the lcm costs at most $s$. Hence $Q\ge2^s/(s(s+1))>2^H$ eventually. The translates of the actual phase by multiples of $1/Q$ form a grid with spacing less than $2^{-H}$, so one translate lies in the interior of each length-$H$ cylinder. Add that rational translation to the odd state at $j$ and its successive doubles at later shifts. It is representable in each subsequent common denominator, preserves the inhomogeneous update, and leaves $pC_{j'}/L_{m(j')}\bmod p$ unchanged for each protected prime at every $j'$. The translated actual phases are obtained by adding the unchanged real tail corrections. □

In particular all zeros and all ones are compatible with these local data. The original numerator on the remaining factors is fixed by the logarithm. Any interval averaging proof that starts with the protected residues must couple them to those other components or exploit an additional property of the original numerator.

## 6. Radices 3, 5, 6 and 10 (B3)

**Theorem 6.1 (Prime-to-radix clearing).** Fix $b=\prod_{p\mid b}p^{e_p}\ge2$ and consider a convergent series $x=\sum_{r\ge1}a_r/(rb^r)$ with integer coefficients. For $j\ge1$ put

```math
\kappa_b(j)=\max_{p\mid b}\left\lceil\frac{\lfloor\log_p j\rfloor}{e_p}\right\rceil,
\qquad m(j)=\max(0,j-\kappa_b(j)).
```

Set $d_r=r/\prod_{p\mid b}p^{v_p(r)}$ and $L_m=\operatorname{lcm}_{r\le m}d_r$, taking $L_0=1$. For $r\le m$ we have $e_p(j-r)\ge v_p(r)$, so the cleared multiplier $b^{j-r}/(r/d_r)$ is integral. The scaled head has denominator dividing $L_m$. Each $\kappa_b$ increases by at most one per step, so $m$ stays put or increases by one. The update of Theorem 5.1 holds with old-residue multiplier $bL_{m'}/L_m$ and entering term $a_{m'}(b^{j+1-m'}/(m'/d_{m'}))(L_{m'}/d_{m'})$ when $m'=m+1$. For $p\nmid b$, the pole formula of Theorem 5.5 becomes $b^{j-p^a}\sum_{h\le K_p}a_{hp^a}b^{-(h-1)}/h\bmod p$, by the same Fermat reduction.

**Theorem 6.2 (Logarithm guards in the four radices).** For $x=\ln(B/A)$, take $1\le A<B<2b$ and $a_r=(b-A)^r-(b-B)^r$. The series follows by subtracting the Taylor series of $-\ln(1-z)$ evaluated at $z=(b-A)/b$ and $z=(b-B)/b$. For $\ln2,\ln3,\ln(3/2)$, respectively, one choice of $(B,A)$ is

- In radix 3, use $(4,2),(3,1),(3,2)$.
- In radix 5, use $(6,3),(6,2),(6,4)$.
- In radix 6, use $(6,3),(6,2),(6,4)$.
- In radix 10, use $(10,5),(12,4),(12,8)$.

The ternary $\ln2$ row has $a_r=2$ at odd $r$ and 0 at even $r$. For $\ln(1+1/k)$ use $(B,A)=(k+1,k)$ whenever $k+1<2b$. For larger $k$ take $b^s$ with $k+1<2b^s$ and convert each certified $b^s$-digit into its $s$ base-$b$ digits with leading zeros retained.

For each $\sigma=b-A$ or $b-B$, the absolute remainder after $M\ge m$ terms is bounded by

```math
\frac{|\sigma|^{M+1}}{(M+1)b^M(b-|\sigma|)}.
```

Replace $1/r$ by $1/(M+1)$ and sum the geometric tail. Append the exact scaled terms between $m+1$ and $M$ to $C_j/L_m$, then apply Theorem 5.2 with the sum of the remainder bounds multiplied by $b^j$ as a symmetric radius. For fixed $j,l$ the guard eventually selects the unique word. Indeed $\ln(B/A)$ is irrational: if it were $D/E>0$ with positive integers $D,E$, $e^D=(B/A)^E$ would be rational. The polynomial $P_k(t)=t^k(D-t)^k/k!$ has integral derivatives of every order at 0 and $D$, by its coefficients and reflection. Repeated integration by parts gives $\int_0^D e^tP_k(t)\,dt$ as an integer plus an integer times $e^D$. Multiplication by a fixed denominator of $e^D$ would give a positive integer tending to zero, since the integral is bounded by $D e^D D^{2k}/k!$. So the phase is off the word boundaries, and the shrinking guard terminates.

For $|\sigma|=1$ also use a fixed-order signed guard. Put $z=\sigma/b$ and $M_i(z)=\sum_{t\ge0}t^i z^t$ with $t^0=1$. Then $M_0(z)=1/(1-z)$, and shifting $t$ gives $(1-z)M_i(z)=z\sum_{h<i}\binom ih M_h(z)$ for $i\ge1$. A finite geometric expansion gives the scaled center $b^{j-m-1}\sigma^{m+1}\sum_{i<h}(-1)^iM_i(z)/(m+1)^{i+1}$ and a symmetric radius $b^{j-m-1}M_h(|z|)/(m+1)^{h+1}$. Subtract the centers and add the radii for a logarithm difference. In ternary $\ln2$, the width is $O_h(j^{-h})$ since $3^{\kappa_3(j)}\le j$. For $|\sigma|>1$ the crude tail bound can grow at the clearing cutoff. The extended-tail guards still work and may require linearly many corrections. These recurrence results give no limiting digit law in the four radices.

## 7. Finite evidence and Lean targets (B4)

**Finite certificate.** The [standalone verifier](../../scripts/phase45_ab_wrap_recurrence_sol.py) uses integers and fractions. It independently encloses reference digits using the positive series $2\sum_{i\ge0}z^{2i+1}/(2i+1)$, where $z=(B-A)/(B+A)$ for $\ln(B/A)$. The reference digits then check the native wrap and conservation identities and the moving-interval guards.

- At native shifts 1–8,192 there were 4,033 ones, 4,207 transitions, and five positive wrap episodes of lengths $1,1,1,2,3$. There were zero negative episodes in this prefix. The floors of one million times the raw and corrected means were 492,309 and 491,333.
- At odd-recurrence shifts 2–8,192 there were 4,206 reference transitions. The orders 1, 2 and 3 certified 4,199, 4,204 and 4,205 respectively. At order 3 the certified counts for single digits were 4,157 zeros and 4,031 ones. The remainder consists of uncertified positions.
- In each of the four radices the three logarithms were checked through shifts 2–96 with exact two-digit enclosures. At the barrier replay's starting shift 128, the cutoff is 121, so $H=\lfloor121/3\rfloor=40$. The replay preserves eight protected primes through shift 168 for five different 40-bit words. Translated binary prefixes check Theorem 2.1 for complete and clipped zero-runs and one-runs, including negative wraps.

**Lean 4 candidates for Phase 45 §6 priorities 1–3.**

1. **Wrap-duration and arithmetic balance criteria.** Extend the Phase 44 wrap criterion and rational carry identity to both signs. Given a finite marked interval and a supplied exit, derive the sign from the exit symbol before summing its duration. A finite formalization of Theorem 2.1 only needs integer powers compared with the denominator products. The weighted conservation identity can be formalized over any finite interval.
2. **Guarded exact digit-interval transfer.** Generalize the Phase 44 transition cylinder lemma to both integer floors of Theorem 5.2, followed by reduction modulo $b^l$ and a finite sum of mandatory and possible indicators. A separate lemma can formalize the no-return window at nonzero grid boundaries.
3. **Odd-denominator recurrence identities.** Lift the Phase 44 odd Taylor residue update to radix $b$ using the divisibility and cutoff hypotheses of Theorem 6.1. Formulate Theorem 5.5 first as a cleared numerator identity in $\mathbb{Z}/p\mathbb{Z}$, then prove its reduced-denominator consequence. For Barrier 5.6, isolate the free grid with hypotheses $Q\mid L_m,\ Q>2^H$ and coprimality to the protected primes before supplying the lcm estimate.

The duration formula reduces the remaining wrap-control question to a sum of excess digit-run lengths. The moving-interval criterion reduces strict discrepancy to a positive lower count on the fixed logarithm orbit. The unwrapped mass bound in §3 addresses the first reduction on a squared-logarithmic scale, and the local pole law identifies which congruence data alone leave the second reduction open.
