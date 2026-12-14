# One-unit stability at the doubled Euler Padé scale

Fix a positive integer multiplier $s$. At every admissible index $k$, let $m_k$ be the greatest integer $m\ge0$ with $2s3^m\le Q_kQ_{k+1}$, where $E_k,Q_k$ are the initialized Euler Padé rows. The counts of 1s among the first $m_k$ fractional ternary digits of $sE_k/Q_k$ are unbounded **if and only if** 1 occurs infinitely often in $se$. On any band ending at $m_k$, the Padé count differs by at most one from the genuine count on that band. For $s=2$, the Phase 56 carry theorem makes unboundedness equivalent to recurrence of both 0 and 2 in $e$. Unboundedness for both multipliers is equivalent to recurrence of the full ternary alphabet of $e$. [Lean proof](Suffix.lean)

This reduction leaves the unbounded-count question open for $s=1$ and $s=2$. The scale $m_k$ differs from $\log_3(Q_kQ_{k+1})$ by a bounded amount for fixed $s$, so it reaches about twice the logarithmic scale of the Phase 66 individually recovered trits.

## Suffixes and signed corrections

Let $A=\lfloor 3^m sE_k/Q_k\rfloor$ and $B=\lfloor3^m se\rfloor$ at any admissible cut $m$. For a left cut $N\le m$, write $w=m-N$. The last $w$ trits of an integer $z$ are the width-$w$ ternary representation of $z\bmod 3^w$ with leading zeroes. For $z=\lfloor3^m x\rfloor$, they give the greedy fractional positions $N+1,\ldots,m$ of $x$. Euclidean division of $\lfloor3^{n+1}x\rfloor$ by 3 gives $\lfloor3^nx\rfloor$ with remainder the next digit. Lean identifies the integer suffix count with the difference of the project's actual greedy word counts.

Adding one changes a trailing run of 2s to 0s and increments the first non-2 trit if it lies inside the band. Borrowing changes a trailing run of 0s to 2s and decrements the first nonzero trit. These runs contain no 1s before or after the operation. Only the stop of the carry or borrow can change whether its trit equals 1. A carry or borrow across the left cut or the radix point obeys the same rule. With all 2s on addition or all 0s on subtraction, the whole suffix wraps and both counts are zero. The width-zero suffix is empty and always has count zero.

The Phase 65 initialization is $Q_0=Q_1=E_0=1$, $E_1=3$. Both rows obey $V_{k+1}=(4k+2)V_k+V_{k-1}$ for $k\ge1$. The determinant and strict error estimate are
$$
E_{k+1}Q_k-E_kQ_{k+1}=2(-1)^k,\qquad |Q_ke-E_k|<2/Q_{k+1}.
$$
The signed integral gives $Q_ke-E_k=(-1)^kJ_k$ with $J_k>0$. At $k=0,1$ the signs also follow from $1<e<3$. The scaled real error has absolute value strictly below $2s3^m/(Q_kQ_{k+1})\le1$. Taking floors gives $B\in\{A,A+1\}$ at even $k$ and $B\in\{A,A-1\}$ at odd $k$. Two rational ones force at least one genuine one in the **same** band. A rational 1 outside the possible carry or borrow stop persists at its position for either floor. The stop can be determined from the rational suffix alone. [Phase 65 signed proof](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/ClassicalDigitObstructions.lean#L165-L215)

Let $C_w=\{0,2\}^w$ with words encoded modulo $3^w$. The following are the exact rational suffix languages permitting omission under the indicated two-floor ambiguity.

| Sign at $k$ | Language permitting omission | Additional words beyond $C_w$ |
|---|---|---|
| Even, increment allowed | $C_w\cup(C_w-1)$ | $u1\,2^j$ with $u\in\{0,2\}^{w-j-1}$ and $0\le j<w$ |
| Odd, decrement allowed | $C_w\cup(C_w+1)$ | $u1\,0^j$ with $u\in\{0,2\}^{w-j-1}$ and $0\le j<w$ |

The powers in the word column mean repeated symbols. Each additional word has a unique 1 at the stop, which the signed correction erases. For $w=0$ both languages consist of the empty word. A rational word outside its language forces a genuine 1. Within the language, the actual correction decides whether the band is free of 1s. For example, within a width-four band $0122$ becomes $0200$ on increment, and $2100$ becomes $2022$ on decrement. In $1122$ the leftmost 1 survives increment, and in $1100$ the leftmost 1 survives decrement. These are examples of the carry rule.

## Remainders and adjacent columns

Write $T=s3^m$, $q=Q_k$, $r=TE_k-qA$, and $\delta=T(qe-E_k)$. Then $0\le r<q$ and
$$
B=A+\left\lfloor\frac{r+\delta}{q}\right\rfloor.
$$
At even $k$ the correction is $+1$ exactly when $r+\delta\ge q$. At odd $k$ it is $-1$ exactly when $r+\delta<0$. Both endpoint conventions follow from the floor.

The rational suffix $a=A\bmod 3^w$ is determined by the least residue $R=TE_k\bmod(q3^w)$ through $R=qa+r$. Each block $qa\le R<q(a+1)$ has fixed $a$. For the actual value of $\delta$, the exact omission conditions on a block are as follows.

- Even $k$. Either $a\in C_w$ and $0\le r<q-\delta$, or $(a+1)\bmod 3^w\in C_w$ and $q-\delta\le r<q$.
- Odd $k$. Either $a\in C_w$ and $-\delta\le r<q$, or $(a-1)\bmod 3^w\in C_w$ and $0\le r<-\delta$.

At one common cut with scale $T$, write $a_j=\lfloor TE_j/Q_j\rfloor$ and $r_j=TE_j-Q_ja_j$ for $j=k-1,k,k+1$. The determinant gives
$$
Q_{j+1}r_j-Q_jr_{j+1}=Q_jQ_{j+1}(a_{j+1}-a_j)-2(-1)^jT .
$$
In particular $Q_{j+1}r_j\equiv-2(-1)^jT\pmod{Q_j}$. At $k\ge1$, put $c=4k+2$. Substitution into the row recurrences gives
$$
r_{k+1}-cr_k-r_{k-1}=cQ_k(a_k-a_{k+1})+Q_{k-1}(a_{k-1}-a_{k+1}).
$$
When comparing with a shorter cut, divide the longer quotient by the corresponding power of 3 using integer division.

There is a two-column sufficient test. The two adjacent real approximants at the same scaled cut straddle $3^m se$. Their absolute difference is $2T/(Q_kQ_{k+1})\le1$. Thus their floors either coincide and give the exact genuine prefix, or are consecutive with the genuine prefix equal to one of the two. If both endpoint suffixes contain a 1 then a specific 1 common to both survives, because a one-unit correction can change membership in the set of 1-positions at only one position. The row identities and these tests do not exclude eventual membership in the sign-specific languages along the initialized trajectory.

The factorial forms follow from the same initialization. Set
$$
P_k(X)=\sum_{j=0}^k C(k,j)X^j,\qquad C(k,j)=\frac{(2k-j)!}{j!(k-j)!}.
$$
Each coefficient equals $\binom{k}{j}(2k-j)!/k!$. The initial polynomials are $P_0=1$ and $P_1=2+X$. For $k\ge1$ and $0\le j\le k$, multiplying the coefficient recurrence by $(k+1-j)/C(k,j)$ reduces it to
$$
(2k+2-j)(2k+1-j)=(4k+2)(k+1-j)+j(j-1).
$$
Use zero for coefficients outside the degree range. At $j=k+1$ the coefficient on each side is 1. This gives $P_{k+1}=(4k+2)P_k+X^2P_{k-1}$ and hence $E_k=P_k(1)$ and $Q_k=P_k(-1)$. The suffix test needs control of $TE_k\bmod(Q_k3^w)$ or equivalent joint information about the quotient and remainder. The coefficient identity supplies the two formulas. A growing-modulus estimate strong enough for the suffix test remains missing.

## Unboundedness

The recurrence and positivity give $Q_{k+1}\ge k+1$. For each fixed $M$, eventually $2s3^M\le Q_kQ_{k+1}$ and $m_k\ge M$. At an inadmissible index the Lean width and count default to zero. On admissible indices the Padé count and genuine count through $m_k$ differ by at most one. If there are finitely many genuine 1s, this bounds all the rational counts. If 1 recurs, choose a prefix containing arbitrarily many genuine 1s. Eventually every $m_k$ covers it, so the rational counts beat every fixed bound. Subtracting counts at any fixed $N$ leaves the equivalence valid. Finding at least two rational 1s in a chosen band with its left cut tending to infinity would also suffice.

## Evidence and replay

The standalone module imports the Phase 65 mathematics at [3d6cdd17fec4052534dc342a7fe4e061d44367da](https://github.com/eldernos/MathematicsResearch/tree/3d6cdd17fec4052534dc342a7fe4e061d44367da). That revision and the [Phase 65 receipt](https://github.com/eldernos/MathematicsResearch/commit/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd) have identical files under NormalityChecker. The module uses the existing signed integral and ternary prefix identity with `import all` and applies the existing Phase 56 outer-digit theorem. The verified Phase 66 archive supplied the corrected preceding-scale comparison and the scope of the surrogate in `Phase66/Ternary.md`. Its SHA-256 is `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`. The standalone proof depends only on the Phase 65 Lean environment.

Run the following from a built Phase 65 checkout with Lean 4.36.0.

```sh
lake env lean /absolute/path/to/A/Suffix.lean
```

The Hail replay passed. All printed dependencies were `propext`, `Classical.choice` and `Quot.sound`. The band stability, exact signs and omission languages, two-one test, executable Padé count identity and recurrence equivalences are **Kernel-verified**. The numerator residue characterization, two-column check and factorial coefficient derivation are **Paper proof**. The reduction establishes no benchmark status.
