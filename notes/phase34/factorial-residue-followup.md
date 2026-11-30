# Guarded residue tests for zero factorial blocks

**Paper proof.** Two consecutive zero blocks on the original factorial schedule force the scaled endpoint phase into an anchored interval of width $O_b(m^{-2})$. The signed Euler bracket for a longer zero packet gives two exact mixed-residue tests at its right end and, once the packet reaches roughly twice the starting digit position, leaves at most one integer candidate for each signed Euler residue at its left end. These tests use the actual factorial numerators and Euler convergents. Infinitely many exclusions in any prescribed radix remain **Open**. [Phase 34 starting result at 986f661](https://github.com/eldernos/MathematicsResearch/blob/986f661a7b9f2a5a71f44a5b9b844fd727301537/notes/phase34/factorial-coupling.md)

## A packet with two guard blocks

Fix $b\ge2$ and write $f_i=i!$, $S_i=U_i/f_i$, $T_i=e-S_i$, and $u_i=(i+2)/((i+1)^2 f_i)$. Put $K_i=\lfloor-\log_b u_i\rfloor-1$ and $B_i=b^{K_i}$. The original rational block at stage $i$ is supplied by $S_i$ on positions $(K_{i-1},K_i]$. Use sufficiently late stages so that the block widths are at least four and $b^{-3}<B_iT_i<1/b$. At a block endpoint the true block integer is the rational block integer plus the endpoint carry, modulo the block radix. The carry is 1 whenever the next three true digits are zero. [GF-121 carry and schedule](../phase33/factorial.md#the-rational-digits-and-their-carries)

Let $n\ge m$ and suppose the rational blocks $m+1,\ldots,n+2$ are all zero. Every corresponding true block starts with at least three zeros and has value 0 or 1 as an integer. The carry is therefore 1 at endpoints $m,\ldots,n+1$. The true prefix at $K_m$ is the computable integer $A_m=\lfloor B_mS_m\rfloor+1$, and each of the true blocks $m+1,\ldots,n+1$ ends in a single 1. The final guard block at $n+2$ has value 0 or 1. Consequently

~~~math
 L_{m,n}=\frac{A_m}{B_m}+\sum_{i=m+1}^{n+1}\frac1{B_i},\qquad
 h_n=\frac2{B_{n+2}},\qquad e\in J_{m,n}=[L_{m,n},L_{m,n}+h_n).
~~~

For $n=m$, this puts $B_m e-A_m$ in $[v_m,v_m+2v_m v_{m+1})$, where $v_i=B_i/B_{i+1}\asymp_b1/i$. The interval uses the same two zero blocks as the original $[v_m,2v_m)$ condition. It fixes the prefix integer from $S_m$ and keeps the second guard's restriction on the remaining digits.

## Signed Euler and mixed-residue tests

Write $P_j/Q_j$ for the Euler convergents of $e$. Take the first $j$ with $Q_jQ_{j+1}\ge4B_{n+2}$ and denote the two convergents in increasing real order by $P_-/Q_-$ and $P_+/Q_+$. Their difference is $\Delta=1/(Q_-Q_+)$. More generally, the following tests of intersection are exact for every adjacent pair. [Euler's continued fraction and convergent recurrence](https://arxiv.org/abs/math/0601660)

Put $D_\pm=B_mP_\pm-Q_\pm A_m$, $\theta=B_m L_{m,n}-A_m$, $\eta=B_m h_n$ and $\delta=B_m\Delta$. The open Euler bracket meets $J_{m,n}$ exactly when both inequalities hold:

~~~math
 Q_-(\theta-\delta)<D_-<Q_-(\theta+\eta),\qquad
 Q_+\theta<D_+<Q_+(\theta+\eta+\delta).
~~~

Indeed $D_+/Q_+-D_-/Q_-=\delta$, so the two redundant sides of the inequalities follow from the two endpoint intersection tests. The exact signed determinant gives $Q_-D_+-Q_+D_-=B_m$. In particular, $D_-\equiv -B_mQ_+^{-1}\pmod{Q_-}$, so the two exact, ordered denominators already determine the residue class. The anchor comparison uses the signed representative $B_mP_--Q_-A_m$.

There is also an exact test at stage $n$ using the actual factorial numerator without the Euler numerators. Write $F_{i,\pm}=f_iP_\pm-U_iQ_\pm=Q_\pm f_i(P_\pm/Q_\pm-S_i)$. At the prescribed first pair, $\Delta\le1/(4B_{n+2})$, which is $o(1/(n+1)!)$. Since $T_n>1/(n+1)!$, both mixed determinants are positive. Both are $O_b(Q_\pm/n)$, since $T_n<u_n$ and $f_n\Delta=O_b(n^{-3})$. The denominator bound below implies $Q_\pm/f_n\to0$, so for all sufficiently large $n$ one has

~~~math
 F_{n,\pm}=(-U_nQ_\pm\bmod f_n),\qquad 0<F_{n,\pm}<f_n.
~~~

Set $z=L_{m,n}-S_n$. The packet is excluded by this bracket unless the two least residues satisfy

~~~math
 Q_-f_n(z-\Delta)<F_{n,-}<Q_-f_n(z+h_n),\qquad
 Q_+f_n z<F_{n,+}<Q_+f_n(z+h_n+\Delta).
~~~

These inequalities are equivalent to the signed test at the left end. Each right-end interval has width $\asymp_b Q_\pm/n^3$. The identity $Q_-F_{n,+}-Q_+F_{n,-}=f_n$ couples the two tests. The anchor, the full numerator $U_n$ and the exact pair $Q_-,Q_+$ all enter this form.

## Precision at the left end

At every Euler index $3k-1$ the new denominator grows by a factor of at least $2k$, so $Q_{3k-1}\ge2^k k!$. Since $B_{n+2}<(n+3)!$, minimality gives $j\le3(n+3)-1$. With $a_i$ the Euler coefficients, $Q_j^2\le(a_j+1)Q_{j-1}Q_j<4(a_j+1)B_{n+2}$. Also $Q_{j+1}\le(a_{j+1}+1)Q_j$. Among $a_j,a_{j+1}$ at most one differs from 1, and that coefficient is at most $2(n+3)$. It follows that both denominators are below $2\sqrt{2}(2n+7)\sqrt{B_{n+2}}$.

Each left-end residue interval has width $Q_\pm(\eta+\delta)\le 9Q_\pm B_m/(4B_{n+2})$. The clock gives $B_{n+2}/B_n>(n+2)(n+3)/b$. This follows from $1/(b^2u_i)<B_i\le1/(bu_i)$ and $1/u_i=(i+1)!\,(i+1)/(i+2)$. Therefore both widths are smaller than

~~~math
 \frac{27\sqrt{2b}}2\frac{B_m}{\sqrt{B_n}}.
~~~

In binary, $K_n\ge2K_m+10$ suffices for both intervals to have width below 1. At this precision the test takes the first integer strictly above each lower bound, checks that it lies below the upper bound, and compares it with the exact signed residue. The two proposed integers also have to satisfy the signed determinant. Since $K_i\sim i\log_b i$, the first $n$ with this precision in binary satisfies $n=(2+o(1))m$.

At the right end the width is still large. From $Q_jQ_{j+1}\ge4B_{n+2}$ and $Q_{j+1}\le(a_{j+1}+1)Q_j$ one obtains $Q_j\gg_b n\sqrt{n!}$. Both right-end intervals thus have length $\gg_b\sqrt{n!}/n^2$. Even the reset modulo $n$ given by $U_n\equiv1\pmod n$ leaves many integers in each interval. The full modulus $n!$ yields the unique least residue above. Its location within that modulus is the remaining arithmetic question.

## What the signed recurrences propagate

Define the proposed packet prefix $R_m=A_m$ and $R_{i+1}=(B_{i+1}/B_i)R_i+1$ for $m\le i\le n$. For each Euler index $j$ let $D_{i,j}=B_iP_j-Q_jR_i$ and $H_i=f_iR_i-B_iU_i$. Then the exact recurrences are

~~~math
 D_{i+1,j}=\frac{B_{i+1}}{B_i}D_{i,j}-Q_j,\qquad
 F_{i+1,j}=(i+1)F_{i,j}-Q_j,\qquad
 f_iD_{i,j}=B_iF_{i,j}-Q_j H_i.
~~~

Each signed state also satisfies the Euler recurrence in $j$. In real error coordinates the two stage recurrences describe the same signed difference $P_j/Q_j-e$. Explicitly, $D_{i,j}/(B_iQ_j)-(e-R_i/B_i)=F_{i,j}/(f_iQ_j)-T_i$. Staging the same tests therefore gives a precise limitation. For a fixed $m$ the intervals $J_{m,n}$ are nested as $n$ increases, since $1/B_{n+2}+2/B_{n+3}<2/B_{n+2}$. The chosen Euler brackets are nested because the threshold grows and the Euler index is monotone. Even the elementary factorial enclosures $(S_n,S_n+u_n)$ are nested. Their upper endpoints decrease by the strict inequality $(n+1)(n+3)<(n+2)^2$ after subtracting the next factorial term.

Checking common feasibility against all three interval families through a finite terminal $n$ is consequently equivalent to checking the terminal intersection. The residue identities hold with the specified Euler and factorial states throughout this propagation. For a fixed $m$, bracket intersections for arbitrarily large $n$ imply $e=A_m/B_m+\sum_{i>m}1/B_i$ by taking limits. Conversely this identity places $e$ in every sufficiently late guard interval, since the remaining sum is between $1/B_{n+2}$ and $2/B_{n+2}$. To exclude an eventual zero tail by this method requires an estimate for the actual least residues that excludes arbitrarily late starts. The factorial reset and the signed growth recurrence supply no such estimate here.

## Exact finite replay

**Finite certificate.** On Hail, `python3 -B scripts/phase34_factorial_residues.py` compared both tests at all 448 starts $64\le m\le511$ in each of radices 2, 3, 6 and 10. The old unanchored bracket admitted stage 484 in binary, none in radix 3, stages 138 and 287 in radix 6, and stages 118, 147 and 294 in radix 10. The guarded condition excluded every start in all four radices, even at the old bracket precision. Direct rational block extraction found no consecutive zero blocks in those ranges. The script also compares the brackets with a separately enclosed true prefix.

Five binary packets with left anchors $m=64,96,128,192,256$ and final guard stages $114,171,229,344,459$ tested the signed recurrences through every intermediate stage. The largest left-end interval width, rounded up to thousandths, was $0.037$. All five packets were excluded, and the right-end tests agreed with the left-end tests using the exact factorial least residues. These are finite checks. Cross-model review is not independent human peer review. [Replay script](../../scripts/phase34_factorial_residues.py)
