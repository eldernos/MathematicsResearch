# Euler’s middle trits and the spacing of long gaps

**Phase 71, D. Paper proof with separate finite checks.** For $i\ge1$ let $d_i(x)=\lfloor3\{3^{i-1}x\}\rfloor$ and let $C(x;N)$ count $i\le N$ with $d_i(x)=1$. Write $S_z(N)=C(z;N)+C(2z;N)$. Then
$$
 \boxed{S_z(N)>\log_2 N\quad(z=e,e/2,\quad N\ge1,\ N\ne2).}
$$
At $N=2$ there is equality for both pairs. This replaces the weight two on the first count in [GF-566](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/reviews/phase69/Euler/README.md) by one and removes its additive loss. In particular, if 1 eventually disappears from $2e$, then $C(e;N)\ge\log_2 N-O(1)$, doubling the previous leading lower bound on this branch.

There is an additional arithmetic restriction. If the next occupied position after $n$ in either pair is within $n^\delta$ of $2n$ for some fixed $0<\delta<1/32$, then **each pair** must supply $\gg_\delta\log n$ further occupied positions in a short interval just after that return. In particular, neither of the two logarithmically sparse GF-566 examples can reproduce this behavior. [The product estimate](Separation.md) extends the earlier Phase 66 exponent $1/62$ to $1/32$ and accounts for arbitrary small rational denominators at the restart.

**Open.** No individual trit is proved recurrent in $e$ or $2e$. No occurrence, normality, nonnormality or frequency status changes. No claim of independent human peer review is made. Input [08e3993e](https://github.com/eldernos/MathematicsResearch/tree/08e3993e78bb142a4778ea21fd77c720bedaba0f).

## 1. Exact comparison at the initialized inverse

Use $P_0=Q_0=Q_1=1$, $P_1=3$, $Z_{k+1}=(4k+2)Z_k+Z_{k-1}$ for $Z=P,Q$. The determinant $P_kQ_{k-1}-P_{k-1}Q_k=2(-1)^{k+1}$ follows by induction. All entries are odd. Adjacent denominators are coprime, as are $P_k,Q_k$. Reducing the recurrence modulo three gives $Q_k\bmod3$ repeating $1,1,1,2,2,2$ since the coefficient has period three and the first pair repeats at six.

For completeness,
$$
 Q_ke-P_k=(-1)^k I_k,\qquad I_k=\int_0^1 [x(1-x)]^ke^x\,dx/k! .
$$
Indeed $I_0=e-1$, $I_1=3-e$, and integrating the second derivative of $[x(1-x)]^{k+1}/(k+1)!$ against $e^x$ gives $I_{k+1}=I_{k-1}-(4k+2)I_k$ for $k\ge1$, since the function and first derivative vanish at both ends. Hence consecutive fractions strictly bracket $e$ and $|P_k/Q_k-e|<2/(Q_kQ_{k+1})$.

For $k\ge2$ set $Q=Q_k$, $n=n_k=\lfloor\log_3 Q\rfloor$ and $T=3^n$. Then $T<Q<3T$, $n_{k+1}-n_k\ge2$ and $12T<Q_{k+1}$, the latter because $12\cdot3<71$ at $k=2$ and $4k+2\ge14$ later. For any $0\le d\le n$, set
$$
 r_d=\left(4(-1)^{k+1}3^{n-d}\overline{Q_{k-1}}\bmod Q\right)
     =\left(2\cdot3^{n-d}P_k\bmod Q\right).
$$
The residue is a unit in $1,\ldots,Q-1$. The rational phase $2\cdot3^{n-d}P_k/Q$ differs from the true phase by less than $4T/(QQ_{k+1})<1/(3Q)$. Its distance to any third is at least $1/(3Q)$ since $Q\nmid 3r_d$. This also excludes zero and integer wrap. Consequently
$$
 d_{n-d+1}(2e)=1\quad\Longleftrightarrow\quad Q<3r_d<2Q .
$$
The same comparison for $e$ divides the error by two. For $e/2$ divide the error by four and use the reduced denominator $2Q$ and distance $1/(6Q)$. The rows $k=0,1$ have denominator one and are excluded.

**A finite group of depths.** Given $r_0$, the unique lift $0\le j<3^d$ solving $r_0+jQ\equiv0\bmod 3^d$ gives $r_d=(r_0+jQ)/3^d$. At $k=2$, $Q=7$, $r_0=2$, $r_1=3$, so naive division would read 0 in place of 1. For a fixed $D\le n$, a hit for some $0\le d\le D$ occurs exactly when $\lfloor3^{D+1}r_D/Q\rfloor$ written in $D+1$ ternary places contains a 1. Indeed advancing by powers of three reads those places in order. Boundaries are impossible by coprimality. Rows with $4k+2\ge3^{D+1}$ give disjoint successive groups, since the next increment is at least $D+1$. For $D=4$ use $k\ge61$. The [modulo-nine obstruction](EXCHANGE-Log.md) shows that even all $n+1$ nonnegative backward cuts fall short of a complete period on every row. Grouping instead with $D_k=n_k-n_{k-1}-1$ for $k\ge3$ partitions all positions from $n_2+2$ onward without duplication. This variable-width version is equivalent to searching the entire orbit.

**Signed test.** For $t_k=2TP_k/Q$, $c=\cos(2\pi t_k)$,
$$
 F(t_k)=-2(2c+1)(1-c)^2\le8.
$$
It is positive exactly on the target. Thus a positive $\sum_{k=A}^B F(t_k)/k$ for arbitrarily large $A$ suffices, as does unbounded limsup of the weighted prefixes. A single hit can be obscured by negative terms, so the exact union above is the weaker target. For instance $F(1/4)=-2$ whereas $F(1/3+\epsilon)$ tends to zero from above. Sparse successes at $k=2^j$ alone cannot give unbounded weighted prefixes.

**Exchange obstacle.** With $\Delta_k=n_{k+1}-n_k$ the determinant gives
$$
 t_{k+1}-3^{\Delta_k}t_k=4(-1)^k3^{n_{k+1}}/(Q_k Q_{k+1}).
$$
On one increment class this only multiplies the original phase by the same integer and adds a known rational. For arbitrary phases satisfying the exact relation and $t'_k/3^{n_k}\to y$, subtraction gives $t'_k-t_k=3^{n_k}(y-2e)$. If $Q_i t'_i,Q_j t'_j$ are integral at $i<j$ with coprime denominators, then $3^{n_j}(y-2e)$ is integral by Bézout. In fact $3^{n_i}(y-2e)$ is integral since $Q_i$ is a unit modulo three. This fixes the later phases but $y=2e+1/3$ is still possible. Infinitely many raw integrality constraints are unnecessary. Without integrality the same identity admits every replacement orbit with the original errors.

For comparison, splitting a real number into two summands with first two trits encoded by ninth-cell indices $U,V$ gives the total index $D=U+V+c\bmod9$ with $c\in\{0,1\}$. Its variable $D-U$ absorbs the incoming carry. Here the inverse uniquely determines the lift, unlike separate ninth-cell marginals. In both settings dropping the extra integer changes a digit. Even perfect information about increment frequencies supplies no lower bound on hits at the prescribed inverses. The missing estimate is positivity of
$$
 \sum_{k=K}^{2K-1}\mathbf1\{Q_k<3r_d(k)<2Q_k\text{ for some }0\le d\le D\}
$$
for unbounded $K$ and some fixed $D$. This would imply infinitely many ones in $2e$, hence both outer trits recurring in $e$ by GF-566.

## 2. Counting each middle trit once

**Paper proof.** For irrational $z$ let $A_i=\lfloor3^i z+1/2\rfloor$. The two middle-trit events are disjoint. In terms of $u=\{3^{i-1}z\}$ they are $(1/3,2/3)$ and $(1/6,1/3)\cup(2/3,5/6)$. All endpoints are rational. Their union on this orbit is precisely $\|3^{i-1}z\|>1/6$, equivalent to $|A_i-3A_{i-1}|=1$. Call this an occupied place. An infinite unoccupied tail would repeatedly triple a nonzero rounding error of modulus below $1/2$, which is impossible.

If $t$ is the first occupied place strictly after any $n\ge0$, scaling the nearest integers through $t-1$ gives
$$
 \|3^n z\|<\tfrac32\,3^{n-t}.
$$
For $z=e/h$, $h=1,2$ and $n\ge1$, put $q=3^n$ and choose the first $k$ with $Q_{k+1}>4q$. Then $k\ge2$ because $Q_2=7$, and $1<Q_k\le4q$. The reduced denominator $Q_k$ is prime to three, so $P_k/Q_k\ne p/q$ for every integer $p$. By §1,
$$
 |qe-p|\ge\frac1{Q_k}-q\left|e-\frac{P_k}{Q_k}\right|>\frac1{2Q_k}\ge\frac1{8q}.
$$
Taking $p=hA_n$ gives $3^{t-2n}<12h\le24<27$, hence $t\le2n+2$. Only the initialized rows were used. This elementary bound is sufficient even though earlier Euler sieves give stronger asymptotic floors.

Write $a_j$ for the $j$th occupied place. The first seven places give the lists $1,3,4,5,6,7$ for $e$ and $1,3,4,6,7$ for $e/2$. These can be checked by substituting the two bounds $\sum_{i=0}^{14}1/i!$ and that sum plus $1/(14\cdot14!)$ into the rounding formula, as in [independent.py](independent.py). For $j\ge5$ the gap estimate gives $a_{j+1}+2\le2(a_j+2)$, so $a_{j+1}+2\le9\cdot2^{j-4}$ since $a_5\le7$. In particular $a_{j+1}\le2^j$ for $j\ge5$, and the same holds at $j=2,3,4$ by the lists. Taking $j=S_z(N)$ gives $N<a_{j+1}$, proving the stated bound including the unique exception by checking $N=1,2$ directly. In fact $S_z(N)>\log_2(16(N+2)/9)$ for $N\ge7$.

It follows simultaneously that
$$
 C(e;N)+\min\big(C(e/2;N), C(2e;N)\big)>\log_2 N\qquad(N\ne2,\ N\ge1).
$$
If either neighbor eventually omits 1, the central count is at least $\log_2 N-O(1)$. If the central count is bounded, both neighbors satisfy that lower bound. These are implications about named numbers. They do not select a branch.

## 3. How a late return forces more trits

**Paper proof.** All assertions about a power margin below are for $n$ sufficiently large depending on the chosen exponent. We do not give effective values of these constants. Suppose $n$ is large and $t$ is the first occupied place after $n$ in either pair. Set $d=(2n-t)_+$ and $H=n^{1/32}(\log n)^{31/32}$. In [Theorem S, (S1)](Separation.md#5-consequence-for-actual-rational-approximations) take base three, $s=1$, $p=hA_n$, $A_0=3$ and $v=1$. The preceding bound gives all hypotheses on $R=3^n e-p$ and $t$. Thus for every integer $0\le m\le cH-d$,
$$
 -\log_3\|3^{t+m} e\|\le C(\log n+d+m).
$$
Since $\|x\|\le 2\|x/2\|$, the same upper bound with an extra $\log_3 2$ holds for $e/2$. If the next occupied place of either chosen pair after $t+m$ is $t+m'$, then §2 gives
$$
 m'-m\le C'(\log n+d+m).
$$
For $d\le cH/2$ put $W=\lfloor cH/2\rfloor$, $B=\log n+d$. For each pair separately start at $m_0=0$ and iterate the next occupied place until passing $W$. Then $B+m_{j+1}\le(1+C')(B+m_j)$ as long as $m_j\le W$. If $J_z$ counts occupied positions in $(t,t+W]$, this yields
$$
 J_z>\frac{\log(1+W/B)}{\log(1+C')}-1,\qquad z=e,e/2 .
$$
In particular for each $0<\delta<1/32$ and $d\le n^\delta$, both counts are $\gg_\delta\log n$. The count of ones of $e$ in this interval plus the lesser of the two neighboring counts has the same bound. For arbitrarily large such starts, both pairs therefore have $\limsup S_z(N)/\log_2 N>1$ by applying §2 at $t$ and adding the new counts. Equivalently, if either pair satisfies $S_z(N)\le(1+o(1))\log_2 N$, then **both** pairs have $t<2n-n^\delta$ for every sufficiently large $n$ for each such $\delta$. This excludes an actual sparse mechanism under the indicated count hypothesis. The constants and starting threshold have not been evaluated.

**Growing initial periods and a restriction on all three orbits.** The same conclusion holds if the first occupied place hypothesis is replaced by
$$
 \left|3^n e-\frac ps\right|\le 3^{n-t},\qquad
 2n-n^\delta\le t\le2n,\qquad 1\le s\le 3^{n^\delta},
$$
where $p,s,t$ are integers. Indeed (S1) includes $2\log_3 s$ in its cost, so the proof above works with $B=\log n+d+2\log_3 s$. Even multiplying the right side of the approximation by any fixed constant, or allowing $s\le 2\cdot3^{n^\delta}$, preserves the conclusion. Consequently, if either pair has $S_z(N)\le(1+o(1))\log_2N$, then for every $0<\delta<1/32$ and every sufficiently large $n$, **none of $e/2,e,2e$ has a block of period $1\le j\le n^\delta$ and length at least $n-\lfloor n^\delta\rfloor$ starting at place $n+1$**. Indeed repeat the first $j$ trits forever. This gives a rational of denominator $3^j-1$ for the fractional part after the cut, with error at most $3^{-n+\lfloor n^\delta\rfloor}$. Restoring the integer part and scaling back to $e$ costs at most two in denominator and error. Take $t=2n-\lfloor n^\delta\rfloor$. The resulting extra counts would contradict the assumed upper bound. In particular a recurring family of these nearly full-length short-period blocks, even all in just one of the three orbits, would force a strict limsup gain for both pairs. No existence claim is made about these blocks.

The restart multiplier in (S1) gives a further local restriction. Two equal length-$L$ words of $e$ starting at positions $t+m+1$ and $t+m+j+1$, $j\ge1$, imply $\|(3^j-1)3^{t+m}e\|<3^{-L}$. Thus $L\le C'(\log n+d+m+j)$ when $d+m+j\le cH$. The same holds for $e/2$ by the factor two inequality, and for $2e$ by taking twice the multiplier and reducing $c$. This uses the actual Padé errors at all the required indices.

## 4. Adversarial checks and scope

* In GF-566 model 01, $z=\sum_{r\ge0}3^{-2^r}$, doubling produces only 0 and 2. Occupied places are $2^r$. In model 02, the successive runs of 2 and 0 have lengths $1,2,4,\ldots$, so $z$ omits 1 and $2z$ has ones precisely at $2^r-1$ for $r\ge1$ by the outer-switch rule of GF-566. Both satisfy its run bound, both give $S_z(N)=\log_2 N+O(1)$, and the first permits no reduction of the new coefficient on $C(z;N)$. At an occupied place $n$ the next is $2n$ or $2n+1$ and no further one occurs in the next $o(n)$ places. This contradicts §3 for each model. The new ingredient there is Theorem S, which needs the actual integral errors, beyond a bound on single runs.
* Adding $1/2$ to either model preserves the doubled orbit modulo one. It can turn the undoubled number into one with many ones, so a large combined count alone cannot force a doubled hit. None of these models or half-shifts can reproduce the genuine all-row inverse phases. For example the first would imply a doubled hit at place 1 by the $k=2,d=1$ test despite its omission. More generally, the models and their rational shifts and doubles have restricted trits or sparse explicit transitions, but the exclusion from the initialized row assumptions need not rely on unknown recurrence. Each model with sparse occupied places violates §3, and shifting it by $1/2$ gives $2\cdot3^n z$ the same approximation at those gaps up to a changed integer numerator. Apply (S1) with $s=2$ to that approximation if the shifted model were $e$ up to a ternary rational. At $t$ the original model is again exponentially close to a half-integer or integer after doubling, contradicting (S1) with $v=2$.
* In the [Phase 67 T2 §7](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/reviews/phase67/T2/proof.md) separated-window control, exact recurrence, determinant and a true anchor denominator permit all-zero or alternating 02 blocks on a different orbit. The single window does not supply the actual consecutive denominator pair with its initialized inverse, or the global identity $Q_ke-P_k=(-1)^k I_k$ used in §3. Even when the determinant and anchor denominator are fixed, replacing the preceding denominator changes the inverse. These controls defeat claims based only on local recurrence and hit-free windows. There is no assertion that a single observed long gap must meet the hypotheses of §3.
* The two signs in the true adjacent relation do not supply random residues. Phase 70's nonintegral error control puts a 2 at place 7 followed by ten zeros, so its cut at depth 6 is within $3^{-11}$ above $2/3$. The true fourth-row error is negative and larger in modulus, as certified by the sixth-row bracket. Adding it can falsely move this phase into the middle third. The rational separation in §1 is what blocks this counterfeit.

## 5. Finite certificate and reproduction

Run both Python files with `python3 -I -B` and again with `python3 -I -B -O`. The [main checker](euler.py) uses a Taylor enclosure independent of the recurrence, verifies the selected inverse and neighboring identity, and compares ordinary and balanced digits through 14,541 places. At $k=2,\ldots,2000$ the ordered counts for $2e$ are $(671,655,673)$, for $e$ $(647,670,682)$ and for $e/2$ $(642,692,665)$. Among 9,700 distinct positions at $61\le k\le2000$, $0\le d\le4$, there are 3,187 middle trits of $2e$. Naive division fails at 5,336 sampled row-depth pairs over all eligible depths through four starting at $k=2$. These integers describe only the stated finite tests.

[Independent checks](independent.py) verify the early lists, the exponent arithmetic with cleared denominators, and 270 product and restart identities with factorial rows and a rational stand-in for the real in the algebra. The independent file also checks the [modulo-nine period exclusion](EXCHANGE-Log.md). The six mutations corrupt the series, inverse sign, lift, count, coefficient budget and squared multiplier. Both modes detect all six. The algebra tests do not verify the asymptotic analytic estimates. Internal AI review is not independent human peer review.
