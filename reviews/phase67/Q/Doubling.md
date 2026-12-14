# Every ternary doubling window of two quadratic irrationals

**Paper proof.** For $x=\sqrt2$ and $x=(1+\sqrt5)/2$, and every integer $n\ge2$, the ordinary ternary digits at positions $n+1,\ldots,2n$ are not constant. Equivalently, there is an adjacent change with left index strictly between $n$ and $2n$. The cutoff is exact because $n=1$ gives a single digit. No asymptotic Diophantine approximation theorem is needed.

Let $q=3^n\ge9$. If all $n$ trits are 0 or all are 2, take $P=\lfloor qx\rfloor$ or $P=\lfloor qx\rfloor+1$, respectively. Then $|qx-P|<1/q$. If all are 1, take the **odd** integer $P=2\lfloor qx\rfloor+1$. Then $|2qx-P|<1/q$, because the length-$n$ cylinder for $11\cdots1$ has center $1/2$ and width $1/q$. These inequalities are strict by irrationality.

For the two roots write $x^2+cx=A$ with $(c,A)=(0,2),(-1,1)$ respectively, and let $\Delta=c^2+4A$. In either case with $a=1$ for outer digits or $a=2$ for the middle, the nonzero integer
$$
N=P^2+ca qP-Aa^2q^2
$$
has $|N|<a\sqrt{\Delta}+1/q^2$ by factoring at the two conjugates. Also $N\equiv P^2\bmod3$.

## Golden ratio

In the outer case $|N|\le2$ and in the middle case $|N|\le4$. In both cases $N$ is odd, since $q$ is odd and for $a=2$ the numerator is odd. The choices $\pm3$ are excluded since $4N$ is a square modulo 5. Reduction modulo 3 leaves only $N=1$.

For $a=1$ we obtain
$$
(2P-q-2)(2P-q+2)=5q^2.
$$
The factors are positive, odd and coprime, with difference four. The only possible unordered pairs are $\{1,5q^2\}$ and $\{5,q^2\}$, and neither works for $q\ge9$. For $a=2$ we get $(P-q-1)(P-q+1)=5q^2$. Again both factors are positive, odd and coprime, this time differing by two. The same exclusion applies.

## Square root of two

For $a=2$ we have $|N|\le5$ and $N\equiv1\bmod8$, so $N=1$. The positive consecutive integers $(P-1)/2$ and $(P+1)/2$ have product $2q^2$. Coprimality requires the pair $\{1,2q^2\}$ or $\{2,q^2\}$, neither consecutive.

For $a=1$ we have $|N|\le2$. Reduction modulo 3 leaves $+1$ or $-2$. The former would require a square congruent to 3 modulo 8. In the latter case $P=2v$ and $q^2-2v^2=1$. Since $q$ is odd, $v$ is even. The coprime consecutive integers $(q-1)/2,(q+1)/2$ have product $2(v/2)^2$. One is a square and the other twice a square. The latter must be $(q+1)/2$, which is 2 modulo 3. Therefore $q+1=4w^2$, so $(2w-1)(2w+1)=3^n$. These factors are coprime. The smaller is 1, forcing $q=3$, a contradiction.

## Consequences and scope

Taking $n=2^k+1$ for $1\le k\le\lfloor\log_2(N-2)\rfloor$ gives disjoint comparison intervals beyond the first two comparisons. For $N\ge3$ both numbers have at least $2+\lfloor\log_2(N-2)\rfloor$ changes among the first $N$ trits. Indeed their first three trits are 121 for the golden ratio and 102 for the square root, each contributing two initial changes. The first three trits can be checked by $27\sqrt2\in(38,39)$ and $27\varphi\in(43,44)$, directly by squaring. There is no claim that the changes involve any particular trit infinitely often.

The general constant ceiling in [the word formalization](../R/General.lean) controls repeated words. The present argument works at the smaller lag-one threshold, using the signed quadratic norm and the prime support of $3^n$. Published subspace results give much stronger eventual growth for algebraic numbers, with a different effectiveness statement. The contribution here is the explicit all-index cutoff and the elementary proof. See [the comparison](../V/Transfers.md).

## Balanced support as a byproduct

For either root put $N_j=\lfloor3^jx+1/2\rfloor$, $u_j=3^jx-N_j$ and $w_j=N_j-3N_{j-1}$ for $j\ge1$. If every correction in positions $n+1$ through $2n$ vanished, then $u_{2n}=3^n u_n$, so $|3^n x-N_n|<1/(2\cdot3^n)$. This is already excluded by the outer-digit norm argument for $n\ge2$. Both roots have $|w_1|=1$. Using the disjoint windows at $n=2,4,8,\ldots$ gives $W_*(N)\ge\lfloor\log_2 N\rfloor$ for $N\ge2$. For the golden ratio this removes the double-logarithmic loss in the elementary estimate in [the working note](proof.md). For the square root the earlier cube-root asymptotic is stronger. No statement about a specific native digit is implicit in this count.

## Removing one more digit

**Paper proof and Finite certificate.** In fact for both roots and every $n\ge3$ the shorter block at positions $n+1,\ldots,2n-1$ already has a change. The cutoff is again exact. This strengthening arose in Opus's review. Here are details of the reductions and both finite sieves, avoiding any classification theorem for perfect powers in recurrences.

The two errors above are now strictly below $3/q$, so $|N|<3a\sqrt\Delta+9/q^2$. Whenever $3\mid N$ we have $3\mid P$ and $9\mid N$. This and the same square-residue tests give the following list for $q\ge27$.

| Root | Outer candidates | Middle candidates |
|---|---|---|
| Square root of two | $-2,7$ | $1,9$ |
| Golden ratio | $1,-5$ | $-5,-9$ |

For the square root use $N\bmod8\in\{2,6,7\}$ on the outside and 1 in the middle. For the golden ratio the outside norm is odd and the middle norm equals $(P-q)^2-5q^2$, hence is 3 or 7 modulo 8. In both orientations $4N$ is a square modulo 5.

The preceding arguments exclude the old cases. In the middle, $9$ for the square root reduces by division by nine to the earlier equation with $q/3$. For the golden ratio $-9$ gives a square congruent to $-1$ modulo 3 after division by nine. For $-5$, write $P-q=5t$, giving $q^2-5t^2=1$. The halves $(q-1)/2$ and $(q+1)/2$ are coprime, with product $5(t/2)^2$. Modulo three the first must be a square and the second five times a square. Thus $q\equiv9\bmod10$ and $n\equiv2\bmod4$. Writing $q=m^2$, the equation $m^2-2v^2=1$ with $m=3^{n/2}$ forces $m=3$ by the earlier argument, impossible for $n\ge3$.

Two outside cases remain.

* For $P^2-2q^2=7$, any positive solution with $q\ge6$ descends to $(3P-4q,3q-2P)$, with positive entries and smaller second entry since $2q^2+7<9q^2/4$. Inspection below 6 leaves seeds $(3,1),(5,3)$. Iterate the inverse $(x,y)\mapsto(3x+4y,2x+3y)$ modulo $27\cdot73$. Each seed returns in 36 steps. No second entry is both divisible by 27 and a power of 3 modulo 73.
* For the other norm $-5$, $2P-q=5t$ gives $q^2-5t^2=4$. Take $t\ge0$. For $q\ge3$ the map $((3q-5t)/2,(3t-q)/2)$ preserves the equation, has integral entries by parity, and decreases $q$ while keeping $q'>0,t'\ge0$. This follows from $q^2=5t^2+4$ and $t\ge1$. It ends at $(2,0)$. The inverse matrix has determinant one and trace three, so the successive first coordinates start $2,3$ and satisfy $a_{j+2}=3a_{j+1}-a_j$. The consecutive pair returns modulo $27\cdot61$ in 180 steps. No entry is both divisible by 27 and a power of 3 modulo 61.

[The integer verifier](sieve.py) checks return to the starting pair, exhausts both cycles and recovers genuine small solutions at the weaker moduli. These period checks are the entire finite input to the extension. The separate check through 4,000 uses integer square roots and is only a measurement.
