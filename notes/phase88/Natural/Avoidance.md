# Signed avoidance for natural-order reciprocal primes

**Paper proof.** The exact reduced denominator, every new-prime residue of the numerator, and a positive fraction of the final class's slots retained through their contribution modulo a base power together leave class intervals with opposite outcomes for any fixed denominator cap. The ambiguity holds at every sufficiently large length in each fixed base. It concerns the stated arithmetic data when the remaining quotient is free. The true increasing-order numerator is fixed, and whether its minima are unbounded remains **Open**.

## 1. The intervals and their overlap

Fix an integer $b\ge2$. List the primes increasingly as $p_i$, let $k_i$ be their base-$b$ lengths, and put $S_i=\sum_{j\le i}k_j$, with $S_0=0$. Define $V_i$ as the sum through $i$ of the terms $b^{-S_{j-1}}b^{k_j-1}/p_j$, and $U_b=\lim_i V_i$. Class $k$ contains the primes in $[b^{k-1},b^k)$, written $p_{k,0},\ldots,p_{k,m_k-1}$. Use
\[
s_k=\sum_{j<k}jm_j,\quad W_k=b^{km_k},\quad
P_k=\prod_{\substack{p\ \text{in class }k\\p\nmid b}}p,\quad
D_k=\prod_{j<k}P_j,\quad
F_k=\sum_{j=0}^{m_k-1}b^{-kj}\frac{b^{k-1}}{p_{k,j}}.
\]
Write $C_k=D_k b^{s_k}$ and $I_k=C_k V_{\pi(b^{k-1}-1)}$. This is the full initialized integer, including its integer part at scale $b^{s_k}$. Every off-base prime in the prefix divides $D_k$ once. Every base-dividing prime is cleared by the positive exponent $s_k-S_{i-1}+k_i-1$. Thus $I_k$ is integral, and its reduction modulo any $p\mid D_k$ has exactly one nonzero term. In particular $\gcd(I_k,D_k)=1$.

Put $c=1-1/b$, and use the dispatch's $Y_k=D_k(F_k+F_{k+1}/W_k)$, $\rho_k=D_k/(W_kW_{k+1})$, $J_k=(Y_k+\rho_k/b,Y_k+\rho_k)$ and $Q_k=\min\{v\ge1:vJ_k\cap\mathbb Z\ne\varnothing\}$, with integer $v$. A head $b^{m-1}/p$ with $p>b$ is strictly between $1/b$ and $1-b^{-m}$. The upper bound follows from $p\ge b^{m-1}+1$ and $b^m>b^{m-1}+1$. Summing the upper comparison telescopes, so the remainder after a retained string, normalized at its end, belongs to $(1/b,1)$ when the omitted primes all exceed $b$. This also holds if one inserts finitely many such heads before a substitute terminal value in $(1/b,1)$. A prime equal to the base has head 1, so the strict upper bound can fail at its start. Binary class 1 is empty. The arguments below about large classes use only pairs beyond these exceptions.

Consequently $U_b$ belongs to the nested normalized intervals $(I_k+J_k)/C_k$, of width $c b^{-s_{k+2}}$. Indeed moving one class forward adds known heads after the old retained string, and the new terminal interval maps strictly inside the old one. Define
\[
R_k=P_k W_k=\frac{C_{k+1}}{C_k},\qquad
L_k=D_{k+1}W_kF_k,\qquad I_{k+1}=R_k I_k+L_k.
\]
Here $L_k$ is an integer by the same clearing argument as for $I_k$. The two shifted candidates $R_k(I_k+r_k)$ and $I_{k+1}+r_{k+1}$, with $r_j\in J_j$, both belong to the open interval
\[
I_{k+1}+D_{k+1}\big(F_{k+1}+W_{k+1}^{-1}(1/b,1)\big)
\]
of width $w_{k+1}=cD_{k+1}/W_{k+1}$. A discrepancy between them for reduced $r_j=n_j/q_j$ is at least $\gcd(R_k,q_k)/(q_kq_{k+1})$. Thus if $Q_kQ_{k+1}w_{k+1}\le1$ eventually, the normalized least-denominator candidates agree from some cut onward. Their interval widths tend to zero, so that rational is $U_b$.

For completeness $w_k\to0$ follows from the same prime number theorem input as [Arcs §5](../../phase87/Natural/Arcs.md#5-an-all-period-dichotomy-from-two-consecutive-classes), $\vartheta(x)=x+O(x/\log^3 x)$. With $B=b^k$,
\[
\log D_k=B/b+O_b(B/\log^3 B),
\qquad
\log W_k=cB+\frac{1-(1+\log b)/b}{\log B}B
              +O_b(B/\log^2 B).
\]
For the second estimate integrate $\log B/\log t$ against $d\vartheta(t)$ on $[B/b,B]$, then expand the integrand at $t=Bu$ for $1/b\le u\le1$. The second coefficient is the positive integral of $-\log u$ on that range, which handles $b=2$ when the leading terms cancel in $\log(W_k/D_k)$. The prime number theorem is the sole external input. [Johnston and Yang, Corollary 1.2 and Table 1](https://arxiv.org/pdf/2204.01980#page=2).

If $U_b$ is rational with off-base reduced denominator part $d$, then eventually $C_kU_b-I_k$ has reduced denominator $f=d/\mathrm{rad}(d)$. The base part is cleared, and $D_k$ removes one power of each off-base prime. Once $|J_k|<1/f^2$, every other rational with denominator at most $f$ is too far from that point to be in $J_k$. Therefore $Q_k=f$ eventually. If $U_b$ is irrational, $Q_kQ_{k+1}>1/w_{k+1}$ infinitely often by the overlap comparison. Equivalently, unbounded minima along some subsequence suffice for irrationality, with no progression requirement on the lengths. For every cap $H$ the target is a pair avoiding all $1\le v\le H$. To infer irrationality from failures of stabilization requires arbitrarily late failures.

## 2. A residue obstruction with the actual prime-position terms

Take $k$ large enough that both classes are nonempty and contain only off-base primes. Put $P=P_kP_{k+1}$, $\gamma=2k+1$, and $T=W_kW_{k+1}/b^\gamma$. The exact numerator $A$ is given by
\[
A=D_k\sum_{(p,\ell,t)} \frac{P}{p}
     b^{s_{k+2}-s_k-t+\ell-1-\gamma},
\qquad Y_k=\frac{A}{TP},
\]
where a term in the two classes has prime $p$, length $\ell$, and start $t$ digits after the beginning of class $k$. The final exponent is zero, since its slot length is $k+1$. Every preceding exponent is positive. Modulo a prime dividing $b$, only the final term remains and is a unit. Modulo each new prime $p$, precisely its own contribution remains and is a unit. Thus $\gcd(A,TP)=1$. The exact spacing $1/(TP)$ has ratio to $|J_k|$ equal to $b^\gamma/(c D_kP)$, which tends to zero.

For a rational $n/v$, set $E=nTP-vA$. The two strict inequalities are exactly
\[
\frac{vD_kP}{b^{\gamma+1}}<E<\frac{vD_kP}{b^\gamma}.
\]
In particular a nonzero residue at a prime gives no bound near the far edge of this range. The following obstruction quantifies what remains when both the complete new-prime congruences and a substantial part of the final class are imposed.

**Proposition.** For integers $e,H$ with $H\ge1$, suppose $1\le e\le \log_b T$ and $b^{\gamma+e}<cD_k$. Keep the congruence $A'\equiv A\pmod{Pb^e}$ and form $J'_k=(A'/(TP)+\rho_k/b,A'/(TP)+\rho_k)$. Every prescribed real point belongs to at least one such $J'_k$. All these representations have the same reduced denominator $TP$. If $|J_k|<1/(2H)$, this same family has an interval that avoids every fraction with denominator at most $H$ and another that contains an integer.

**Proof.** The lower edges form an arithmetic progression of step $\delta=b^e/T$ while the width is $c\rho_k=cD_k/(b^\gamma T)>\delta$. For a specified point $x$, the permitted integers $A'$ occupy the open interval
\[
\big(TP(x-\rho_k),\,TP(x-\rho_k/b)\big).
\]
Its length is strictly greater than the modulus $Pb^e$, so it intersects the specified residue class even with open endpoints. The congruence preserves units modulo every prime dividing $TP$. For the integer case take $x=j$ integral. For avoidance take $x=j+1/(2H)$, which has distance $1/(2H)$ to the edges of $(j,j+1/H)$. The interval containing it is shorter than this distance and hence lies strictly between those edges. Every rational of denominator at most $H$ in $(j,j+1)$ is at least $j+1/H$. For either choice of $x$, one can take $j$ so that $|x-Y_k|\le1/2$, and any center of an interval containing $x$ then has $|A'/(TP)-Y_k|<1/2+\rho_k$. At width exactly $\delta$, the adjacent open intervals miss their common endpoints. For width smaller than $\delta$, consecutive intervals leave open gaps. This proves the threshold for covering arbitrary real points. It gives no guarantee about any particular small-denominator point once the threshold fails.

For $p$ in the final class with exactly $i$ slots after it, the exponent in $A$ is $(k+1)i$. Thus retaining the last $r<m_{k+1}$ contributions and reducing modulo $b^{(k+1)r}$ discards only terms divisible by that power. Even the latest preceding-class term has exponent $(k+1)m_{k+1}-2\ge (k+1)r$. One may take $r=\lfloor e/(k+1)\rfloor$ with $e$ the largest integer satisfying $b^{\gamma+e}<cD_k$. For large $k$, this $e$ is below $\log_b T$. Since $\log D_k\sim b^{k-1}$ and $\log W_{k+1}\sim c b^{k+1}$, the fraction of the last class retained this way satisfies
\[
\frac{r}{m_{k+1}}\longrightarrow\frac{1}{b(b-1)}.
\]
It is one half in binary and $1/90$ in decimal. The synthetic numerator can be written as the exact retained contribution plus an altered multiple of $b^{(k+1)r}$. It preserves the residue of every actual prime-position term modulo its own prime even after that change. Such synthetic numerators need not be sums arising from any prime order.

For this relaxation the missing datum is explicit. Write $A=a+Pb^e u$ with $0\le a<Pb^e$. Modulo one the center depends on $u\bmod(T/b^e)$. The obstruction applies to methods that retain only $a$, that exact denominator, and the stated local suffix residue. When $H\rho_k<1$, take the representative $r_v=(-vA)\bmod TP$ in $[0,TP)$. For each $v\le H$ the sole possible signed hit is $r_v$ in the open range for $E$ above. The first test for a stronger method is to bound the actual $r_1$ outside that range on an infinite family of lengths using information about the quotient $u$. A proof for unbounded caps would need simultaneous bounds for all $v\le H$ at a common cut. Merely taking a longer suffix past the mesh threshold ends the covering proof and leaves the location question open.

## 3. Stabilization checked by pulling back the true numerator

Assume $Q_k=q$ eventually. For large $k$, $|J_k|<1/q^2$ gives uniqueness, and $w_{k+1}<1/q^2$ forces equality across the overlap. In terms of the full numerators this gives
\[
n_{k+1}=R_k n_k-qL_k.
\]
For $n_k=q j_k+u_k$, $0\le u_k<q$, this splits as
\[
u_{k+1}=R_ku_k\bmod q,\qquad
j_{k+1}=R_k j_k+\left\lfloor R_ku_k/q\right\rfloor-L_k.
\]
The floor retains the integer carry, and $L_k$ is the initialized increment, computed from the actual class. Since $n_k/q$ is reduced, the propagated fraction has reduced denominator $q/\gcd(R_k,q)$. Consequently fixed reduced $q$ eventually requires $\gcd(q,b)=1$, and for each fixed such $q$ the newly encountered primes are eventually prime to it.

An alternative check is to anchor at a single sufficiently late $K$. A proposed numerator $n_K$ determines the rational $x=(n_K+qI_K)/(qC_K)$ and forces all later numerators to be
\[
n_k=(C_k/C_K)(n_K+qI_K)-qI_k.
\]
This also handles higher powers. For a prime $p\nmid b$ dividing $q$ and an anchor beyond $p$, the numerator of $x$ before reduction is a unit at $p$ and the reduced denominator has $p$-exponent $1+\nu_p(q)$. For $p\mid D_K$ and $p\nmid q$, the sole power survives exactly when $p\nmid n_K+qI_K$. For a prime newly encountered after $K$ and prime to $q$, the compatibility equation $n_k\equiv-qI_k\pmod p$ when $p\mid D_k$ is automatic, with $I_k$ a unit at $p$. More generally, if $p^a\mid C_k/C_K$ then $n_k+qI_k\equiv0\pmod{p^a}$ automatically. These congruences are consequences of the pullback identity. They give no additional condition once an anchor is fixed. For any finite anchored segment, membership at the final cut implies membership at every earlier cut in the segment by nesting. Eternal membership gives $x=U_b$. This route locates the missing assertion in real interval membership for the actual prime sums.

To see where the relaxed incoming grid loses information, write $K_k=J_k/D_k$. Testing whether $v(I_k/D_k+K_k)$ contains an integer is equivalent to finding a numerator $n\in vJ_k$ with $n+vI_k\equiv0\pmod{D_k}$. Varying the incoming numerator on the whole grid instead asks only for some $n\in vJ_k$ divisible by $\gcd(v,D_k)$. The defining test for $Q_k$ drops even that common-factor constraint. An unrestricted real phase can cancel any point of the unscaled tail interval. None of these relaxations supplies the initialized congruence at a prescribed cut. A period $h$ with the preperiod already over implies the initialized test with $v=b^h-1$. The old circular-travel route needed cuts on progressions selected by $h$. The bounded-denominator dichotomy uses overlap to remove that progression requirement.

## 4. Finite certificates and scope

[Checker](avoidance.py) · [Expected stdout](avoidance_expected.txt). A sieve and independent trial division agree for each input prime list, with largest sieve range $2\le p<10\,000$. The code independently sums the scaled past and retained slots by the forward recurrence and the exponent formula. It verifies the reduced denominator and every new-prime residue of the actual $A$. The reduced fraction in each interval has a determinant-one enclosing pair of parents $a/b'<c'/d'$ containing both interval endpoints in its closed bracket. Every rational strictly inside has positive integer coordinates in that basis and denominator at least $b'+d'$. Their mediant attains the bound. A descent jump skips only mediants on or outside the relevant endpoint. At each finite-endpoint move the denominator sum strictly grows, while the target contains a fixed rational that bounds it above. While the infinite endpoint remains, the other parent advances by at least 1 per move and stays below the target. This proves termination. Direct integer counts $\lceil v\,\sup J\rceil-\lfloor v\,\inf J\rfloor-1$ check all smaller denominators when $Q\le10\,000$ and at least $1\le v\le64$ when $Q>64$. Five hand cases cover excluded integral endpoints, equality with mediants, and intervals crossing zero or a positive integer.

| Base | First class $k$ | Start $s_k$ | Certified minimum $Q_k$ |
| --- | ---: | ---: | ---: |
| 2 | 3 | 4 | 143 |
| 2 | 4 | 10 | 23,193 |
| 2 | 5 | 18 | 230,713,654 |
| 2 | 6 | 43 | 525,630,188,922,377 |
| 3 | 3 | 7 | 1,042,129,935,299,316 |
| 10 | 2 | 4 | $10^{234}\le Q_2<10^{235}$ |
| 10 | 3 | 46 | $10^{2319}\le Q_3<10^{2320}$ |

In binary at $k=3$ the actual numerator is $A=1\,697\,811$, with $T=128$, $P=5005$, $D_3=3$, and $I_3=56$. The least fraction is $379/143$. Its signed integer $E=15\,587$ verifies $2\,147\,145<256E<4\,294\,290$. The incoming grid admits residue $1/3$ at this multiplier. The true residue $2/3$ fails. The artificial rational $505/432$ at this anchor retains denominator 9 after multiplying by $C_k$ and subtracting $I_k$ at both tested cuts. This checks the repeated-prime mechanism separately from interval membership.

In binary at $k=5$ the genuine least numerator is $3\,353\,966\,819\,299$, and $I_5=4\,809\,427\,328$. Carrying it forward with $q=230\,713\,654$ predicts $n_6=20\,295\,943\,369\,023\,474\,688$ at that same multiplier. The fraction reduces by 2 and misses the genuine next interval. The analogous genuine decimal $k=2$ survivor misses the next interval even with no reduction at the carry. Its actual initialized numerator is $I_2=112\,450$. Stdout gives compact sizes and SHA-256 of larger integers over their unsigned decimal encodings, with a leading minus sign if negative. The code computes and uses the entire integers. Reversing only the first class preserves the exact reduced denominator and width of each tested pair while changing the binary and decimal minima. For the residue obstruction, the binary $k=6$ and decimal $k=3$ controls retain respectively $e=22$ and $e=28$ base digits in the cleared numerator, including the last three and seven slot contributions in the stated modular sense. At each cut one synthetic interval contains an integer, another excludes the 64 denominators, and the next coarser mesh has an explicit gap.

These tests separate changes in location, a lost initialized congruence, and compatibility across a carry. They yield finite exclusions and no classification of $U_b$. The largest actual center numerator tested has 8,963 decimal digits. There is no numerical truncation. Each prime denominator enters once and the exact bit count for the center denominator is bounded above by $\log_2 W_k+\log_2 W_{k+1}+\sum_{p\mid P}\log_2 p+1$. The largest two class lengths tested are 3 and 4 in decimal. Longer classes were unnecessary for the selected controls.

## Prior comparison and replay

[Phase 87 GF-616–619](../../phase87/Natural/README.md), [Arcs §§4–7](../../phase87/Natural/Arcs.md#4-one-terminal-interval-with-the-signs-retained), and the [independent arc check](../../../reviews/phase87/B-arcs.md) already contain the signed interval, exact reduced denominator, insufficient denominator spacing, two-class dichotomy, and stabilization. [GF-595 §§2.1 and 3.3](../../phase80/Primes/README.md) supplies the earlier tail bounds and initialized versus moving-offset distinction. The added proof gives a sharp mesh obstruction even after retaining the complete new-prime residues and the stated final slot contributions, plus the anchor formula for checking the full numerator. The [public reciprocal preprint](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations) concerns restricted permutations and poses the natural-order question, as recorded in the Phase 87 notes. The live text was inaccessible in this run. The [pinned comparison of Theorems 1 and 2](../../../reviews/phase87/C1-check.md) identifies the preprint version and its permutation results. No preprint theorem is used. Cross-model review is not independent human peer review.

Base commit: e0efcd96f4e8be9f894417cde778efa8a09c8466, tree 7c69529d0ff7ba877c6d77c5bd275047f6d79342. Phase 88 dispatch source: bfd69d2580c3eaf79b5a867c2144812a8d22ba29. Verified the checked-in AGENTS.md and the Phase 87 receipt ancestry from a clean starting worktree. Reproduce from byte-identical LF copies of both files in a fresh Hail directory.

~~~sh
set -eu
python3 -I -B avoidance.py > normal.out 2> normal.err
python3 -I -B -O avoidance.py > optimized.out 2> optimized.err
cmp avoidance_expected.txt normal.out
cmp avoidance_expected.txt optimized.out
test ! -s normal.err
test ! -s optimized.err
sha256sum avoidance.py avoidance_expected.txt normal.out optimized.out
~~~

Source SHA-256: 9c142363138a22e7c89c83b38d3b6cad42261337f8c640ad4ed33cdca5ac0c50. Expected stdout SHA-256: 57ec4c30b3b37089ddf36067d02b749d784d03cdbe279472d71fc088f3dceb9d.

Hail replay used Linux x86-64, AMD Ryzen 7 7730U and Python 3.14.4. The ordinary and optimized runs exited zero in 2.38 s and 2.41 s. Both wrote 3,009 bytes, matched the expected SHA-256 and fixture byte for byte, and had empty stderr. The source hash was unchanged.
