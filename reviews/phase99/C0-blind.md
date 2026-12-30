# C0 · Independent first pass on the three-quarter threshold

2026-12-30 · Base `c6f2d20bc2556c0b878c7ab413f9f6dca94cfe67` (Phase 98 receipt, HEAD checked before reading). Pre-comparison. Inputs used were GF-715, [Mixed traces, E1–E3](../../notes/phase98/MixedTraces/README.md) and [GF-714, D1](../../notes/phase98/HalfThreshold/README.md). No later material or other reviews used.

**Verdict — a norm $-1$ unit is unnecessary.** For every fixed irrational $x\in\mathbb Q(\sqrt{34})$ and every integer $N\ge5$, a deterministic algorithm polynomial in $N$ emits an integer $b_N\ge2$ with

~~~math
\ell(b_N)=O_x(N^2\log N),\qquad D_N(x;b_N)>\frac34+\frac1{8N}.
~~~

Here $\ell$ is binary length and $D_N$ is the supremum of the absolute difference between empirical mass and interval length over half-open subintervals of $[0,1)$, for $\{b_N^i x\}$ at $0\le i<N$. More generally the proof works in any fixed real quadratic field with an element of field norm $-1$, given a positive norm-one unit greater than one. I give both quartic steering and an independent search-free construction. The latter removes the analytic steering dependency.

**Evidence.** Paper proof with finite arithmetic checks below. No kernel verification, priority claim or benchmark change. Cross-model review is not independent human peer review.

## 1. The arithmetic distinction

Write $s=\sqrt{34}$, use a bar for conjugation, and write $\nu$ for the field norm. The full integer ring is $\mathbb Z[s]$. Indeed an integral $r+ts$ with rational $r,t$ has $2r$ and $34(2t)^2$ integral by trace and norm. Squarefreeness forces $2t$ integral. Writing the element as $(a+bs)/2$, its norm requires $a^2\equiv 2b^2\bmod4$, forcing both even. The reverse inclusion follows from $s^2=34$.

The fundamental positive unit is $u=35+6s$, since $35^2-34\cdot6^2=1$. For any unit $1<v=a+bs\le u$, its conjugate is $\pm1/v$, so $0<b<(u+1)/(2s)<7$. For $b=1,\ldots,6$ the numbers $34b^2$ are $34,136,306,544,850,1224$. Among their neighbors at distance one the only square is $1225$, giving $v=u$. Reduction by a power of $u$ into $[1,u)$, after changing sign if necessary, accounts for every unit. Hence the negative Pell equation $a^2-34b^2=-1$ has no integral solution.

Yet with $a=5+s$, $c=3$ one has

~~~math
\nu(a)=-9,\qquad \nu(c)=9,\qquad \eta=a/c,\qquad
\nu(\eta)=-1,\qquad \bar\eta=-1/\eta .
~~~

The denominator 3 is minimal among positive integer denominators clearing such a field element. Denominator 1 is excluded above, and $p^2-34t^2=-4$ forces $p,t$ even modulo four, reducing to negative Pell. An **integral** element of norm $-1$ would automatically be a unit. Here $\eta$ is nonintegral, with trace $10/3$. Even $\mathrm{Tr}(\eta u)=758/3$ fails integrality.

In a real quadratic field $K$, the exact two-frequency condition is the existence of nonzero integral $a,c$ with $\nu(a)=-d$, $\nu(c)=d$ for some integer $d>0$. Their quotient has norm $-1$. Conversely clear a fixed denominator $h$ of a norm-$-1$ element and use $a=h\eta,c=h,d=h^2$. Choose the signs so $a,c>0$ in the working embedding. For $K=\mathbb Q(\sqrt D)$ this rational norm condition is equivalent to $D$ being a sum of two rational squares, by rearranging $p^2-Dt^2=-h^2$ as $D=(p/t)^2+(h/t)^2$ and reversing. A negative norm alone is insufficient. For instance in $\mathbb Q(\sqrt3)$, $p^2+h^2=3t^2$ forces $3\mid p,h$ and then $3\mid t$, contradicting primitivity. This exclusion concerns the matched pair only.

## 2. Two traces with integral coefficients

Fix a positive integer $A$ making $Ax$ integral. For integers $q,k\ge1$, $m\ge N$, put $z=u^k$ with $\nu(u)=1$, $u>1$, and set

~~~math
F(Z)=aZ+\bar a Z^{-1}+c Z^m+\bar c Z^{-m},\qquad
b=Aq F(z)=Aq\big(\mathrm{Tr}(a u^k)+\mathrm{Tr}(c u^{km})\big).
~~~

Both traces are integral. For sufficiently large $z$ the leading term dominates, giving $b\ge2$. Neither exponent needs a parity condition. Equivalently for the denominator construction the two arguments before clearing $h$ are $\eta z$ and $z^m$. Raising $\eta z$ to $m$ in the second slot would introduce powers of the denominator and invalidate this fixed-coefficient analysis.

Write $F^i=\sum C_t Z^t$. Then $C_t$ is integral in $K$ and $C_{-t}=\bar C_t$. In particular $C_0$ is a rational integer. For $1\le i<N$ the following subtraction is exact, with $M_i\in\mathbb Z$ by integrality of its trace arguments.

~~~math
M_i=A^{i-1}q^i\sum_{t>0}\mathrm{Tr}((Ax)C_t z^t),\qquad
b^i x-M_i=(Aq)^i C_0 x+(Aq)^i(x-\bar x)\sum_{t>0}\bar C_t z^{-t}.
~~~

Choose fixed integers $B>\max(1,|x-\bar x|)$ and $H>|a|+|\bar a|+|c|+|\bar c|$. The last term has modulus $<B(AqH)^N/z$ by convolution. For $\sqrt{34}$ itself take $A=1,B=12,H=18$.

For $i<m$, a net large step cannot be balanced by at most $i-1$ small steps. Each pair balances separately, so odd powers have zero constant term. At $i=2j$ the count with $l$ of each small step gives

~~~math
C_0=\sum_{l=0}^j\frac{(2j)!(-d)^l d^{j-l}}{l!^2(j-l)!^2}
=d^j\binom{2j}{j}[v^j](1-v^2)^j .
~~~

Thus among $0\le i<N$ precisely $4\nmid i$ vanish, and $C_0=-12d^2=-972$ at four for the displayed pair. In general the square has constant term $2(\nu(a)+\nu(c))$ for $m>2$, proving necessity of the norm match for this specific cancellation. The GF-715 sum-of-squares obstruction for real symmetric Laurent coefficients does not apply to conjugate coefficients. Substituting $\bar a=a$ would lose the negative sign.

## 3. Steering, strictness and cost

Set $w=1/(32N)$. Apply GF-714 Lemma D1 with degree four, width parameter 32 and the **fixed** quadratic irrational $\alpha=-12d^2 A^4 x$. It is integral since $Ax$ is. D1 gives $0<\{\alpha q^4\}<w$ with $1\le q\le3\cdot2^{245} C N^{24}$, where $C=2+\lfloor|\alpha-\bar\alpha|\rfloor$ for this monic quadratic. For $x=s$ and the displayed pair, $C=11337$. Using $-12x$ without the scale would steer the wrong quantity. The scan uses exact quadratic comparisons in $O_x(N^{24}\log^2 N)$ bit operations.

After selecting $q$, take $m=N$ or the next even integer at least $N$. Choose a fixed positive integer $L$ with $u^L>2$ and use $k=L\ell(32NB(AqH)^N)$, increased by a fixed constant if needed for leading-term dominance. Then $z>32NB(AqH)^N$, so the trace error is $<w$. Every $4\nmid i$ has circular distance $<w$ from zero. Time four has distance $<2w$ by the triangle inequality.

The number of designated points is $h_N=N-\lceil N/4\rceil+1$. This counts zero among the excluded multiples of four and restores only time four. In residues $0,1,2,3$ the values of $4h_N-3N$ are $4,1,2,3$. Choose $\rho$ strictly between the maximum designated distance and $2w$. The interval $[\rho,1-\rho)$ contains at most $N-h_N$ points, so

~~~math
D_N\ge h_N/N-2\rho>h_N/N-1/(8N)\ge 3/4+1/(8N).
~~~

The strict step matters at $N\equiv1\bmod4$, starting at $N=5$. With $q=1$ and no fourth hit assumed, the same proof using radius $<w$ gives $D_N>3/4-13/(16N)$ for $N\ge2$.

Here $k=O_x(N\log N)$ and $\ell(b)=km\log_2 u+\log_2(Aq)+O_x(1)$. For fixed integral $g$, $T_j=\mathrm{Tr}(g u^j)$ satisfies $T_{j+2}=\mathrm{Tr}(u)T_{j+1}-T_j$ with $T_0=\mathrm{Tr}(g),T_1=\mathrm{Tr}(gu)$. Iterating to $km$ costs $O_x(N^4\log^2 N)$ bit operations by fixed-integer multiplication and addition. Without steering $k=O_x(N)$ and the output uses $O_x(N^2)$ bits.

## 4. A search-free alternative

One can force the fourth term by a second trace calculation. Start with the same matched $a,c$ and define

~~~math
P(X)=c(1+X-X^2)+aX^5,\qquad
R(X)=P(X)^2\bar P(X^{-1})^2 ,
~~~

where the bar acts on coefficients. The coefficients of $P^2$ at degrees $0,1,2,3,4$ are $c^2(1,2,-1,-2,1)$, at $5,6,7$ they are $2ac(1,1,-1)$, and at $10$ the coefficient is $a^2$. Thus

~~~math
[X^0]R=\sum_j\nu([X^j]P^2)=11d^2-12d^2+d^2=0.
~~~

Take $Y=u^r$, $p=P(Y)$ and $S=\nu(p)\in\mathbb Z$. Then $R(Y)=S^2$, and $R_{-j}=\bar R_j$ for its coefficients. Fix an integer $J>\max(3c+a,3|\bar c|+|\bar a|)$, so $\sum_j |R_j|\le J^4$. Subtracting $\sum_{j>0}\mathrm{Tr}((A^4x)R_jY^j)$ from $A^4 x S^2$ leaves exactly $A^4(x-\bar x)\sum_{j>0}\bar R_jY^{-j}$. Consequently

~~~math
\|{-12d^2 A^4 x S^2}\|<12d^2 A^4 B J^4/Y .
~~~

Here double bars denote distance to the nearest integer. Take $r=L\ell(32N\cdot12d^2 A^4 B J^4)$, enlarged by a fixed constant if needed so $p>0$ and $S>0$. Indeed $p/Y^5\to a>0$ and $\bar p\to\bar c>0$. This makes the last distance $<w$ with $r=O_x(\log N)$.

Use the outer construction with $q=1$, $m=N$, replacing $a,c$ by $ap,cp$. Their norms are $-dS,+dS$. The fourth constant term is now exactly $-12d^2S^2$. The absolute coefficient sum is bounded by $HJY^5$, since both embeddings of $p$ have modulus $\le JY^5$. It suffices to take

~~~math
k=5rN+L\ell\big(32NB(AHJ)^N\big).
~~~

This absorbs the full $Y^{5N}$ growth and keeps the outer error $<w$. Leading-term dominance is uniform since $p/Y^5$ is bounded below and $\bar p$ stays bounded for large $Y$. Both $r$ and $k$ allow fixed padding. The count in §3 applies unchanged. The variable trace seeds have $O_x(\log N)$ bits. The same recurrence with fixed multiplier gives $O_x(N^4\log^2 N)$ bit operations overall and $O_x(N^2\log N)$ output bits. This route uses no D1 and does not require a side prediction.

## 5. Finite checks and objections

I recomputed the examples for $x=s$ in integer pairs using $(e,f)(g,h)=(eg+34fh,eh+fg)$ and trace $2e$. To bypass the trace-error prediction in checking orbits, for $T=10^{10}$ I evaluated

~~~math
v_i=\lfloor\sqrt{34(Tb^i)^2}\rfloor\bmod T .
~~~

Thus $v_i/T<\{b^i s\}<(v_i+1)/T$. A plus or minus below means the bracket is in the initial or terminal arc of width $1/(16N)$, and a dot means interior. For §3 the least $q$ was 91 in each row, found by testing the integer square root of $34(32N\cdot972q^4)^2$ modulo $32N$ for residue $32N-1$. The central fractional part at time four lies between $4114395/T$ and $4114396/T$, and $v_4=4114395$. I used $L=1$, no padding and the even choice of $m$.

| N | k | m | Bits | Orbit from time zero |
|---:|---:|---:|---:|:---|
| 5 | 65 | 6 | 2399 | .-+-+ |
| 6 | 76 | 6 | 2803 | .-+-++ |
| 7 | 87 | 8 | 4274 | .-+-++- |
| 8 | 98 | 8 | 4814 | .-+-++-+ |
| 9 | 108 | 10 | 6628 | .-+-++-+. |
| 17 | 195 | 18 | 21521 | .-+-++-+.-+-.+-+. |

For $N=8$ the ordered-by-time cells were $(8309518948,9999999999,0,9999999999,4114395,0,9999999999,0)$. The interval $[4114396/T,9999999999/T)$ has just one point, so $D_8>0.874588$. Sorting the brackets and bounding both $j/8-y_{(j)}$ and $y_{(j)}-(j-1)/8$ for ranks $1\le j\le8$ gives $D_8^\star<0.499589$. This example directly checks the distinction between extreme and star discrepancy.

For §4 use $J=20,L=1,m=N$ with no padding. For $N=5,6,7,8,9$, respectively, I found $r=39$, $\ell(S)=1201$, $k=(1029,1233,1436,1640,1844)$ and base lengths $(32734,46543,62809,81613,102917)$. All five direct orbit checks have $v_4=0$ and all designated points in the stated arcs. At $N=5$ the base ends in 8379586964 and the cells are $(8309518948,9999999999,0,9999999999,0)$. A zero cell is a small positive fractional part.

**Failure controls.** Keep $N=m=8,k=64,q=1$ in §2 except as specified.

- With the correct pair, $v_4=3147582103$. Cancellation alone does not supply the extra point.
- Using $c=1$ with $a=5+s$ gives square constant term $-16$ and $v_2=7047696824$. Using $a=c=3$ gives $36$ and $v_2=9142682144$. Both miss the required arc.
- With the correct pair but $m=6$, the seventh constant term acquires $21(a^6+\bar a^6)$ from the two resonant arrangements with seven placements each. Here $v_7=6202320611$.
- The unscaled rational trace fails integrality already at $k=1$ as in §1. Rounding a trace would change powers of the base and has no error justification here.

## 6. Remaining dependencies and limits

The field, embeddings and integral data are fixed, with an explicit norm-one unit in the example. The first route invokes the paper steering lemma D1. The second uses only the displayed integer and trace identities. The finite checks support individual instances only. No uniform cost in a variable field discriminant is claimed.

The norm-$-1$ field condition is necessary for the two matched nonzero coefficients in §2. Its necessity for arbitrary constructions remains open here. The argument preserves the formal three-quarter ceiling and gains one additional observation by approximation. It gives no fixed positive margin independent of $N$, general star threshold, bound $b_N\le2^N$ or fixed-base digit law. A permutation claim would additionally use the scheduling argument of GF-697 §4. No scheduling assumption enters the discrepancy bound.
