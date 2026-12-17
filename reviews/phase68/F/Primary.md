# Closing the primary-shape valuation identity

**Paper proof using a pinned project result.** The last isometry question in the [initial Stoneham note](Stoneham.md) follows directly from the definitions in [Phase 17 §§D2 and D4](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase17/mixed-product-orbits.md). This resolves a translation of an earlier result, not the remaining discrepancy question.

For the own prime $p$ and the opposite prime $q$, set $x_i=q^{-i}2^{-q^i}$, $S_m=\sum_{i=1}^m x_i$ and $A_m=q^m2^{q^m}S_m$. The primary shape is
$$
G_{1,1}(m)=S_{m-1}+p x_m,\qquad
q^m2^{q^m}G_{1,1}(m)=A_m+p-1 .
$$
The multiplier is a $p$-adic unit. At $(p,q)=(5,3)$ the numerator $A_m$ is $U_m$. At $(p,q)=(3,5)$ it is $W_m$. The pinned interpolation gives, on the corresponding sheet $m=1+u k$ with $u=4,2$ respectively,
$$
v_p(A_{1+uk}+p-1)=1+v_p(k-\zeta_{p,1,1}).
$$
It also gives the difference law for distinct nonnegative $k,k'$. Indeed $G_{1,1}(1+uk)-G_{1,1}(1+uk')$ has valuation $1+v_p(k-k')$. The two unit multipliers differ by a multiple of $p^{1+v_p(k-k')}$. For the factor $q^m$ this follows by lifting $q^u-1$. For the factor $2^{q^m}$, $q^{m'}-q^m$ is divisible by the order of 2 modulo $p$ and by $p^{1+v_p(k-k')}$, giving at least the same precision. Multiplication of this difference by the second $G$ gains another factor of $p$. Thus the leading difference cannot cancel. Off the specified sheets the expressions are units. The pinned sheet assumptions can be checked from the first $u$ terms of $S$: for $p=3$ the first two partial sums modulo 9 are 4 and 6, and for $p=5$ the four partial sums modulo 25 are 24, 21, 17 and 15.

The integer-plateau test therefore asks for **both**
$$
k\equiv\zeta_{5,1,1}\pmod{5^{L-1}},\quad
z\equiv\zeta_{3,1,1}\pmod{3^{K-1}},
\qquad K=1+4k,\quad L=1+2z
$$
on a geometrically active primary plateau. For fixed depth $h\ge1$ each condition selects one residue class of the original exponent modulo $u p^{h-1}$. Up to a finite cutoff its count differs from the cutoff divided by that period by less than one. Exact division is valid only for complete periods.

The [finite replay](../Verification/run2.log) excludes nonempty integral plateaus for $8\le n<3^{121}$ and primary ones for the tested exponent ranges. Before the first term, $n<8$, the partial sum is zero and hence integral. The valuations of the two numerator sequences show no failure on the tested ranges. No conclusion about the growth of the least nonnegative representatives at the required unbounded depths follows. In particular the error beyond $4/11$ at BC-50 is still present.
