# Changes and first repetitions in the digits of Euler’s number

Internal review draft, 13 December 2026. Number the fractional digits from one. For every integer $n\ge2$ the decimal digits of $e$ in places $n+1,\ldots,2n$ include a change. Among the first $N\ge3$ digits there are at least $2+\lfloor\log_2(N-2)\rfloor$ adjacent changes. These two earlier statements are [Kernel-verified](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65DecimalEulerEffective.lean#L723-L755).

Here is an unrestricted conclusion in **every fixed integer base** $b\ge2$. Slide a length-$n$ window along the first $2n+\lfloor h(n)\rfloor$ fractional digits. For each prescribed nonnegative function $h(n)=o(n)$, all the windows are distinct for a set of lengths of natural density one. This includes the very first window and permits arbitrary overlaps. With no extra digits the number of exceptional lengths up to $X$ is $O_b(\log^2(2X))$. The finite bounds and the [density-one theorem for arbitrary nonnegative integer allowances](Limit.lean) are kernel-verified. The real version follows by taking floors. The exceptional set may depend on both $b$ and $h$.

## 1. Exact bounds

For offsets $0\le i<j$, write $L(i,j)$ for the number of consecutive matching digits starting at $i+1$ and $j+1$. This is finite by irrationality. Put $r_b(n)=n+\min\{j:\exists i<j,\ L(i,j)\ge n\}$. The minimum exists by the pigeonhole principle. In the project's notation $r_0(n)=r_b(n)-n$. Write $E_b(X,K)$ for the number of positive integers $n\le X$ with $r_b(n)\le 2n+K$.

For integers $X\ge1$, $K\ge0$ and $a\ge1$, set $Y=X+K$ and $H=\lfloor\log_2(32b+128)\rfloor+\lfloor\log_2 Y\rfloor+2$. Then

$$
E_b(X,K)\le 320(1+\lfloor\log_2Y\rfloor)(K+H),
$$

$$
E_b(X,K)\le 7\lfloor Y/a\rfloor+(a+4)(K+H).
$$

See [AllBases.lean](AllBases.lean) and [Density.lean](Density.lean), using [R1.lean](R1.lean). Both bounds count lengths. Neither assumes parity, a bound on the lag, a lower bound on the first offset or an unproved distribution assertion. The coefficient 320 is a convenient coding bound.

## 2. The ceiling from two Padé columns

Use $Q_0=Q_1=E_0=1$, $E_1=3$ and $V_{k+1}=(4k+2)V_k+V_{k-1}$ for both rows. Their adjacent determinant has magnitude 2 and $|Q_ke-E_k|<2/Q_{k+1}$. These are prior [Lean inputs](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/ClassicalDigitObstructions.lean). Take any positive integer $q$ and let $t$ be maximal with $Q_t\le4q$. Since $Q_t\ge2^{t-1}$, $t\le3+\log_2 q$. For a nearest integer $p$ to $qe$, at least one of $qE_s-pQ_s$, $s=t,t+1$, is nonzero. For either column $q|Q_se-E_s|<1/2$. Hence for the nonzero one $Q_s|qe-p|>1/2$. Use $Q_s\le4q(4t+3)$ to get

$$
C(q)=q\|qe\|>1/(32\log_2 q+120).
$$

A match of length $n$ puts the two fractional parts in one half-open interval of length $b^{-n}$. Subtracting them gives $\|(b^j-b^i)e\|<b^{-n}$, so $n<j+\log_b(32j\log_2 b+120)$. In Lean the integer parameter $h$ in the denominator bound satisfies $q\le2^h$. Taking $h=bj$ yields $b^n<(32bj+120)b^j$ and thus $n<j+H$ for every $j\le Y$. This slight rounding loss is included in both displayed bounds.

## 3. Why nearby witnesses collapse to one interval

This step works for any word with the strict ceiling $L(i,j)<j+H$ up to $Y$. Use half-open **zero-based** coordinate intervals in this proof. Take witnesses of lengths $n,m$ with second offsets $j\le J\le Y$, lags $p_1,p_2$ and $j\le n+K$, $J\le m+K$. Put $\Delta=J-j$. If

$$
7\Delta+4K+3H\le j,
$$

then the first pair matches for at least $\Delta+m$ letters. In particular $\Delta+m<j+H$.

**Proof.** Let $M=\min(n-\Delta,m)$. We have $4M\ge3(J+H)$, by $M\ge j-K-\Delta$. The overlap starting at $J$ has length $M$. If the lags are equal, the two intervals of equality meet and concatenate. Otherwise write $p<P$ for the sorted lags. There are copies of the overlap at offsets $J-P$ and $J-p$, whence $M<J-p+H$. Put $A=J+H-M$. Thus $p<A\le M/3$. The overlap has period $p$ because its copy begins $p$ places earlier. Transport this period to the copy at $J-P$. The length $M-p$ match there has second offset $J-P+p$, so $M-p<J-P+p+H$. Therefore $P<A+2p\le M$.

To extend the older equality, process each index $x$ from $j+n$ up to $J+m-1$ in order. If there are none the result already holds. Both $x$ and $x-p_1$ are at least $J$ and below $J+m$. Shift both back by $p_2$ using the second equality. Since $x-p_2\ge j$ and $x-p_2<x$, the older equality already holds at that index. This gives equality at $x$. The proof works even when neither lag is a minimal period. It uses no maximal-run argument. This resolves the objections in [the preliminary review](Review-lags.md) about nonprimitive lags and the mixed case. The formal steps are **bothShort**, **extendLetters** and **cluster**.

**Counting.** For the first bound group second offsets by octave and then split each octave into eight equal parts. Within one part $8J\le9j$. If the displayed condition holds then $n,m$ differ by less than $K+H$. If it fails then $j<32K+24H$, so both lengths are less than $40(K+H)$. A length can therefore be encoded by the octave and part of its earliest second offset and its residue modulo $40(K+H)$. This is injective and yields the first bound.

For the second bound, discard lengths below $7\lfloor Y/a\rfloor+4(K+H)$. Their count is at most that threshold. Divide the possible second offsets into at most $a$ groups by the quotient on division by $\lfloor Y/a\rfloor+1$. In one group $\Delta\le\lfloor Y/a\rfloor$. Since $n<j+H$, the displayed condition holds for any two remaining witnesses there. All their lengths lie in $[j_{\min}-K,j_{\min}+H)$, so at most $K+H$ survive per group.

## 4. Consequences and limits

For $0\le K\le\log_b X$ the first estimate proves Appendix A with its exponential term removed. For arbitrary $h=o(n)$ as above take $K=\max_{1\le n\le X}\lfloor h(n)\rfloor$. This is $o(X)$ by separating the finite prefix from $h(n)\le\epsilon n$ on the tail. Divide the second estimate by $X$ and hold $a$ fixed. The upper limit is at most $7/a$ for every $a$, hence zero. This proves the opening assertion, even for nonmonotone $h$. For example $h(n)=n/\log(2n)$ is allowed. No fixed positive linear gain follows.

A sharper **paper bound** is available. For $S=K+H$, offsets below $32S$ cost at most $33S$ lengths. From $32S$ to $Y$ use consecutive intervals of ratio $9/8$. Each costs at most $S$ by the cluster lemma. Thus

$$
E_b(X,K)\le S\left(34+\max(0,\log_{9/8}(Y/(32S)))\right).
$$

For proportional allowances there is also a direct upper-density estimate. Fix $0<\delta<1/3$, set $k=\delta/(1+\delta)$ and choose $1<q<1+(1-4k)/7$. Order the distinct **earliest** second offsets with $r_b(n)\le(2+\delta)n$. Two sufficiently late ones cannot have $j<J\le qj$. Indeed $n\ge(1-k)j$, $m\ge(1-k)J$, so $M\ge (1-k)j-\Delta$ and $4M\ge3(J+H_J)$ for large $j$ with $H_J=O_b(\log J)$. Extension would witness length $m$ at $j$, contradicting minimality. Each such offset accounts for at most $kj+H_j+1$ lengths. Summing the geometric progression backwards from $(1+\delta)X$ gives upper density at most $\delta q/(q-1)$. Letting $q$ increase to the stated endpoint gives $(8+o(1))\delta$ as $\delta$ tends to zero. This does not prove density zero at fixed $\delta$.

**Quadratic irrationals.** For $x=\sqrt2$ or $\varphi$, use its monic quadratic and conjugate $x'$. For $p$ nearest to $qx$, the nonzero integer $(p-qx)(p-qx')$ has modulus at least one. Thus $q\|qx\|\ge1/(|x-x'|+1/2)>1/4$. Consequently $L<j+\log_b4\le j+2$. With $H=2$ the same proofs give $O((K+2)\log(2X))$ exceptions for $K\le X$, and the sharper paper bound with $S=K+2$. For $b\ge4$, even $L\ge j+1$ is impossible. No Ridout input is needed for these counts.

**General scope.** If $L(i,j)\le j+o(j)$ uniformly in $i$, the same proof works with $H(Y)=1+\max(0,\max_{i<j\le Y}(L(i,j)-j))=o(Y)$. This covers any number of irrationality exponent 2 by the rational approximation with denominator $b^j-b^i\ge b^{j-1}$. It also covers abstract words with $\liminf r(n)/n\ge2$. For the latter, $r(L)\le j+L$ at a positive match, so $j\ge(1-o(1))L$ as $L\to\infty$.

The proof supplies neither a last exceptional length nor $o(\log^2 X)$ for fixed allowance in $e$. It does not increase a global factor complexity coefficient. A few extremely sparse near-doubling lengths can still determine the lower repetition exponent. See [the controls](Controls.md).

## 5. Decimal evidence and attribution

The [signed decimal floor](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65EulerVariableLags.lean#L1053-L1056) gives $C(9\cdot10^n)>418/5$ for every $n\ge449$ in Lean. For $2\le n\le448$ the same floor has a [finite certificate](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/w2-ex-e1e2-astra.md#6-reverse-transfer-to-the-decimal-floor). The independent all-index decimal change theorem already closes its finite part in Lean. A constant doubling window would imply $C(9\cdot10^n)\le81$ by the geometric sum for its digit. The floor applies to lag one. The actual decimal match $(i,j,L)=(1,5,4)$ survives for a different lag.

The even-base Lean exclusion for large $j$ needs $16(bj+4)<2^i$ at $w=1$. The separate [decimal finite cutoff](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/NormalityChecker/Phase65EulerVariableLags.lean#L764-L772) uses its own height condition. With height $10j+3$ one has $32(10004)<2^{19}$ at the worst endpoint, so all 982 blocks of length 1000 beginning at places 20 through 1001 differ. The baseline audit (archived separately) distinguishes the stronger paper estimates. Earlier worked examples and the decimal witness list remain in the [Phase 65 draft](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/draft-euler-note.md).

The supplied Appendix A, credited here to the brief and Dot, proposed the unrestricted count. Phase 65 E1, E2, E1–E2 and E2–E3 supplied the arithmetic motivation. Astra's R1 development formalized the Padé ceiling, bridge and even case. The coordinator devised the all-lag propagation, mixed-lag estimate, finite counts and sublinear extension. Sol formalized a separate arbitrary-alphabet version. See [the literature review](Literature.md) for comparisons. No claim of historical priority is made.
