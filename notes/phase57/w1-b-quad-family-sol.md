# Phase 57 Track B · Binary quadratic families and aligned radix transfer

- **Target quantifiers.** Every real monic irreducible quadratic over the integers, its larger root's binary ones and its smaller root's binary zeros, and every fixed aligned radix $2^k$ with $k\ge2$.
- **Previous best.** Phase 56 proved the $N^{1/10}$ excess with coefficient $K_0$ for the ones of $\sqrt2$ and $\varphi$. Phase 51 bounded the signed nonpositive-tail loss by $o(N)$ using Ridout.
- **First missing implication.** The carry charge must survive arbitrary integer parts and trace. In the signed orientation the missing estimate concerns the zero carries at scale $N^{3/5}$.
- **New input.** Uniform positive-carry normalization, a signed stability inequality with sharp zero-run charge, and the modulo-four restriction on odd sum columns of paired bits.
- **Surviving control.** The BA-257 shared-column mechanism survives across arbitrarily many separate regular runs at the level of exact finite pair geometry. Genuine signed roots can have long zero-carry intervals even on prefixes satisfying the upper envelope.
- **Smallest worthwhile theorem.** The full monic family extension with the same $K_0$, and its complementary and aligned-radix consequences.

Base receipt `4b81542ecccd4a93427e3f1e45fbecca6b431c0b`. This is a **Paper proof**, with a separate **Finite certificate** below. Audit provenance is self-review. Cross-model review does not constitute independent human peer review. All headline implications use zero external arithmetic inputs. [Phase 56 excess](../phase56/w2-ex-quad-rescaling-astra.md) · [Phase 54 endpoint defect](../phase54/w1-q-quadratic-sol.md#2-binary-saturation-at-the-endpoint-exponent) · [Phase 51 signed tails](../phase51/w1-a1-quadratics-extremal-sol.md#s02-reconstructing-the-interval-estimate-and-the-old-constants)

## 1. Family theorem and normalization audit

**Paper proof.** Let $\alpha>\alpha'$ be the roots of $X^2-sX+p$, with $s,p\in\mathbb Z$ and the polynomial irreducible over $\mathbb Q$. Count fractional digits with the greedy floor convention, including for negative inputs. Put

$$
c=\sqrt{8/\pi},\qquad \gamma=(40\sqrt3)^{-4/5}2^{-3/5},\qquad K_0=\frac{\gamma}{6c}.
$$

Then $K_0>1/480$ and

$$
\limsup_{N\to\infty}\frac{C_1(N;\alpha,2)-c\sqrt N}{N^{1/10}}\ge K_0,
\qquad
\limsup_{N\to\infty}\frac{C_0(N;\alpha',2)-c\sqrt N}{N^{1/10}}\ge K_0.
\tag{1}
$$

The same statements hold for primitive real irreducible integer quadratics of positive leading coefficient a power of two. Section 4 gives an aligned base-4 improvement already at the leading square-root coefficient.

Write $a=\lfloor\alpha\rfloor$, $y=\alpha-a$, and $\Delta=s^2-4p$. Irreducibility makes $\Delta$ nonsquare, and $\Delta>0$ and $\Delta\equiv0,1\pmod4$ give $\Delta\ge5$. Thus $0<y<1$, and

$$
y^2+By=C,\qquad B=2a-s=\sqrt\Delta-2y>0,\qquad C=-f(a)=y(y+B)>0.
$$

Both coefficients are integers, and $0<C<B+1$ gives $C\le B$. This uses the floor even when $\alpha<0$. In fact $\lfloor\alpha'\rfloor=s-a-1$ and $\{\alpha'\}=1-y$ for every integer trace, including $s<0$. If $m>0$ is nonsquare, $s=0$, $p=-m$ gives $B=2\lfloor\sqrt m\rfloor$ and $C=m-\lfloor\sqrt m\rfloor^2$. For $m=8,12,18,32$ the respective $(B,C)$ are $(4,4),(6,3),(8,2),(10,7)$.

For base $b\ge2$ and every $n\ge0$, $b^ny$ is nonintegral, so
$$
\lfloor b^n(1-y)\rfloor=b^n-1-\lfloor b^ny\rfloor.
$$
Successive floor differences give digit $b-1-d$ in $\alpha'$ at every position with digit $d$ in $\alpha$. This proves $C_0(N;\alpha',2)=C_1(N;\alpha,2)$ exactly, including at $N=0$.

### Leading coefficients other than one

For a primitive equation $A X^2+B_0X+C_0=0$ with $A>0$, the translated coefficients are $B=2Aa+B_0$ and $C=-f(a)$ in $Ay^2+By=C$. Here $B=\sqrt{B_0^2-4AC_0}-2Ay$ can have either sign. The integer recurrence has $A r_n$ in place of $r_n$. Even positive carries supply a lower bound of $2$, and the monic argument at reference multiplicity $2$ needs a carry of at least $2A$. For example, $3X^2-1$ has fractional prefix `100`, and $(T_0,T_1,T_2,T_3)=(1,2,1,2)$. Column 3 has zero bit and no diagonal, but $T_3<2A$. Dividing the recurrence by $A$ can destroy integrality.

For $A=2^r$, $A\alpha$ and $A\alpha'$ solve the monic irreducible equation $X^2+B_0X+AC_0=0$. Multiplication by $2^r$ deletes exactly the first $r$ fractional bits, even for negative inputs. For either digit $d$, $C_d(N+r;x,2)=C_d(r;x,2)+C_d(N;2^r x,2)$, and the bounded count correction and shift preserve (1). This normalization reaches exactly the quadratic algebraic integers over $\mathbb Z[1/2]$. Indeed, they satisfy monic equations over that ring, and clearing denominators and applying the primitive polynomial divisibility lemma gives a power-of-two primitive leading coefficient. Conversely a primitive equation with $A=2^r$ can be made monic over the ring. General odd parts of $A$ require a different argument. Phase 51 uses average carry bounds for residue cycles for such polynomials, with **External input** in the signed gap argument. Equation (1) for arbitrary odd parts remains **Open** here.

## 2. Positive carries and the endpoint exponent

Let $a_n\in\{0,1\}$ be the binary bits of $y$ at positions $n\ge1$, $E=\{n:a_n=1\}$, $S(N)=|E\cap[1,N]|$, and $r_n=|\{(i,j)\in E^2:i+j=n\}|$, with ordered pairs including the diagonal. For an integer interval $I=(l,u]\subseteq[0,N]$ define

$$
 V_I=\sum_{n\in I}r_n,\quad H_I=\sum_{n\in I}(2-r_n)_+,\quad
 \Lambda_I=\sum_{n\in I}|r_n-2|,\quad A_B(N)=(8+2B)S(N)+2B+5.
$$

**Paper proof.** The carry and its exact bounds are

$$
T_n=\sum_{h\ge1}2^{-h}(r_{n+h}+Ba_{n+h}),\quad T_0=C,\quad
T_n=2T_{n-1}-r_n-Ba_n,\qquad 1\le T_n\le S(n)+B+2.
\tag{2}
$$

Absolute convergence holds since $r_j\le j-1$. The root identity gives $T_0=C$ by the Cauchy product. The recurrence gives integrality, and infinitely many ones supply strict positivity. Each $r_{n+h}$ is bounded by $S(n)+h$ by counting possible first endpoints. The upper bound uses $\sum_{h\ge1}h2^{-h}=2$. In particular it also holds at $n=0$ for arbitrary $C$. If $n>0$ and $T_n$ is odd, the recurrence forces either $a_n=1$ or $n=2i$ for an $i\in E$. The pairing of $(i,j)$ with $(j,i)$ accounts for the entire parity exception. The index zero is counted separately, with no parity hypothesis on $C$.

Put $s_n=T_n-2$, $e_n=\mathbf1_{T_n=1}$, and $d_n=(2-r_n)_+$. If $r_n\le1$, the recurrence and $s_{n-1}\ge-e_{n-1}$ give $s_n\ge d_n-2e_{n-1}-Ba_n$. If $r_n\ge2$, use $s_n\ge-e_n$. Hence $s_n\ge d_n-2e_{n-1}-e_n-Ba_n$. Also

$$
V_I-2|I|=\sum_{n\in I}s_n+2(s_l-s_u)-B\sum_{n\in I}a_n.
$$

We have $\sum_{0\le n\le N}e_n\le1+2S(N)$ and $2(s_l-s_u)\ge-2(S(N)+B+1)$. These give, for every interval including the empty one,

$$
V_I-2|I|\ge H_I-A_B(N),\qquad
\Lambda_I\le3(V_I-2|I|)+2A_B(N).
\tag{3}
$$

Write $V(N),\Lambda(N)$ for the initial interval and $D(N)=\max_{0\le j\le N}(S(j)-c\sqrt j)_+$. Extend $S(t)$ to real $t\ge0$ by flooring. Summing first over $i\in E\cap[1,N]$ gives $V(N)\le c\sum_i\sqrt{N-i}+D(N)S(N)$. The finite layer identity $\sum_i\sqrt{N-i}=\int_0^{\sqrt N}S(N-u^2)\,du$ and the quarter-circle integral $\int_0^{\sqrt N}\sqrt{N-u^2}\,du=\pi N/4$ give

$$
V(N)\le2N+2c\sqrt N\,D(N)+D(N)^2,\qquad
\Lambda(N)\le6c\sqrt N\,D(N)+3D(N)^2+2A_B(N).
\tag{4}
$$

### Phase 54 saturation input and its constant

**Conditional · Paper proof.** For any binary support as above, $\Lambda(N)=o(N)$ implies that $\Lambda(2X)\ge (40\sqrt3)^{-4/5}X^{3/5}$ for infinitely many integer $X$. The proof below records the dependencies needed for Lean. [Phase 54 proof, §2](../phase54/w1-q-quadratic-sol.md#2-binary-saturation-at-the-endpoint-exponent)

1. Put $F(z)=\sum_{i\in E} z^i$. Abel summation of $|r_n-2|$ gives $F(t)^2\sim2/(1-t)$ as $t\uparrow1$. For each integer $j\ge0$, the $j$th moment of $X^{-1/2}\sum_{i\in E}e^{-i/X}\delta_{e^{-i/X}}$ tends to $\sqrt{2/(j+1)}$. This follows by applying the series limit at $t=e^{-(j+1)/X}$. These are the moments of the pushforward under $v\mapsto e^{-v}$ of $\sqrt{2/\pi}e^{-v}v^{-1/2}dv$ on $(0,\infty)$, by the Gaussian integral. Polynomial approximation on $[0,1]$ and the bounded zeroth moments give convergence against continuous functions. Approximate $x^{-1}\mathbf1_{[e^{-1},1]}(x)$ from both sides by continuous functions, using zero limit mass at the jump, to get $S(X)\sim c\sqrt X$.
2. With normalized arc measure on $|z|=t$, $\|F^2\|_1=F(t^2)$, while $\|2z/(1-z)\|_1=O(1+\log(1/(1-t)))$. For the latter, use $|1-te^{i\theta}|^2=(1-t)^2+4t\sin^2(\theta/2)$ and $\sin(|\theta|/2)\ge |\theta|/\pi$ for $|\theta|\le\pi$. The reverse triangle inequality and $L^2\ge L^1$, followed by orthogonality of exponentials, give $\liminf_{v\uparrow1}(1-v)\sum_{n\ge1}(r_n-2)^2v^n\ge2$, where $v=t^2$. If the partial squared sum were eventually bounded by $bX$ with $b<2$, summation by parts would give Abel upper limit at most $b$. Columns with $r_n\le2$ contribute at most $2\Lambda(X)=o(X)$ to the squares. Thus infinitely many $X$ have squared energy at least $19X/10$ on columns with $r_n>2$.
3. Let $J=\max_{h\ge1}|\{i:i,i+h\in E\cap[1,X]\}|$. Two distinct such $i,j$ at a fixed shift give the different unordered representations $\{i,j+h\},\{j,i+h\}$. The ordered representation $(i,j+h)$ injectively records the ordered choice. Such a column has $r_n\ge3$, and $r_n\le3|r_n-2|$ there. Thus $J(J-1)\le3\Lambda(2X)$ and $J\le3\sqrt{\Lambda(2X)}$, using $\Lambda(2X)\ge2$ from the empty first column. In particular $J=o(\sqrt X)$, and $J\ge1$ for large $X$.
4. Put $m=16\sqrt{J\sqrt X}$. Two distinct sum fibers have intersection at most $J$, by reflecting a common endpoint in their two sum centers. Any $M$ fibers with $r_n\ge m$ through $X$ therefore satisfy $Mm\le S(X)+\binom M2 J$. Taking $M=\lceil3S(X)/m\rceil$ yields a contradiction since $4m^2>9S(X)J$ for large $X$. For the contradiction divide by $M$, using $S(X)/M\le m/3$ and $(M-1)J/2<3S(X)J/(2m)<2m/3$. Hence the actual number of such fibers is less than $3S(X)/m$. The same inclusion-exclusion bound on their total multiplicity gives at most $S(X)+9S(X)^2J/(2m^2)$. After division by $\sqrt X$ this is eventually less than $17/10$, since $c<8/5$. Also $r_n\le1+2(S(n-1)-S(\lfloor n/2\rfloor))\le((2-\sqrt2)c+o(1))\sqrt X$ uniformly for $n\le X$. The uniformity follows by bounding the profile error by $\epsilon\sqrt X$ after a fixed initial segment. The coefficient is less than $1$, using $\sqrt2>7/5$ and $c<5/3$.
5. Entries between $0$ and $1$ of total at most $17/10$ have squared sum at most $1+(7/10)^2<3/2$ by moving mass between two interior entries until one is $0$ or $1$. Applied to $r_n/\sqrt X$ for the high fibers, this bounds their squared defect by $3X/2$ for large $X$ (when $m>2$). On the good cuts from step 2 the intermediate columns $2<r_n<m$ have energy at least $2X/5$. Consequently $\Lambda(2X)\ge (2/5)X/m=X^{3/4}/(40\sqrt J)$. Step 3 gives $\Lambda(2X)^{5/4}\ge X^{3/4}/(40\sqrt3)$ as required.

Now assume an eventual upper envelope $S(n)\le c\sqrt n+K n^{1/10}$ with $K>0$. Then $D(N)\le K N^{1/10}+M$ for a finite $M\ge0$ absorbing the initial range. By (4), $\Lambda(N)=o(N)$ and $\limsup \Lambda(N)/N^{3/5}\le6cK$. The endpoint contradicts every $K<K_0$. This formulation by eventual upper envelopes includes the case of an infinite limsup. It proves (1). For the strict rational bound, use $40\sqrt3<70$, $70^4<30^5$, $2^{3/5}<8/5$, and $c<5/3$. The rational bound $\pi>157/50>25/8>72/25$ follows from $\pi=16\arctan(1/5)-4\arctan(1/239)$ by taking the first two alternating terms for $\arctan(1/5)$ and the first term for $\arctan(1/239)$. The identity follows from the tangent addition formula, with both angles on the branch in $(0,\pi/2)$.

The limsup coefficient is uniform. The carry-term crossover is effective and need not be uniform. For example, for $N\ge1$ the excess of the upper bound (4) over $6cK N^{3/5}$ is at most $H\sqrt N$, where
$$
H=6cM+3(K+M)^2+2(8+2B)(c+K+M)+4B+10.
$$
It is at most $\epsilon N^{3/5}$ when $N\ge\max(1,(H/\epsilon)^{10})$. At a cut satisfying $D(N)\le K N^{1/10}$ for $0\le K\le1$, one may set $M=0$ and replace $K$ by $1$ in $H$. This gives an explicit $N_0(B,C;\epsilon)$ for the finite error, through $B$ alone. The root and its finite segment can affect $M$ for an eventual envelope. The endpoint lemma is an infinitely-often result, so this crossover supplies no effective onset for overshoot witnesses.

## 3. Same-root zeros and the cost of sharing a column

### B2. A signed stability inequality with a sharp zero-run term

**Paper proof.** For the zeros of the same larger root use $z=1-y$, whose ones solve $z^2-Lz=-(B+1-C)$ with $L=B+2>0$. In this subsection use $a_n,E,S,r_n,V_I,H_I,\Lambda_I,D$ for the bits of $z$, and write $Z_I=|\{n\in I:T_n=0\}|$ for their signed carry. Put $h_L=\min\{h\ge1:2^h\ge L\}$. For all integer intervals $I\subseteq[0,N]$ in the convention of §2,

$$
\begin{aligned}
R_L(N)&=(L+4)\bigl(5S(N)+2+2h_L(S(N)+1)\bigr)+2(L+S(N)+2),\\
 V_I-2|I|&\ge H_I-4Z_I-R_L(N),\\
\Lambda_I&\le 3(V_I-2|I|)+8Z_I+2R_L(N).
\end{aligned}
\tag{5}
$$

Indeed, the signed recurrence is $T_n=2T_{n-1}-r_n+La_n$. We have $-L\le T_n\le S(n)+2$. If $T_n<0$, then $\{2^nz\}\ge1/L$ from $T_n\ge-L\{2^nz\}$ and integrality. With no one among the next $h_L$ bits, irrationality gives $\{2^nz\}<2^{-h_L}\le1/L$. Charge the negative carry either to one of the at most $S(N)$ occupied positions within distance $h_L$ through $N$, or to the last $h_L$ cuts through $N$. The count of negative carries in $[0,N]$ is at most $h_L(S(N)+1)$. The parity bound on $T_n=1$ remains $1+2S(N)$.

For $s_n=T_n-2$ and $d_n=(2-r_n)_+$, exclude columns with $a_n=1$, or with $T_{n-1}$ or $T_n$ negative or equal to 1. Each excluded column has $d_n-s_n\le L+4$, and the number excluded is at most $5S(N)+2+2h_L(S(N)+1)$. At any remaining column with $T_n=0$, $d_n-s_n\le4$. At a remaining column with $T_n\ge2$, the recurrence forces $T_{n-1}\ge2$ since $a_n=0$. For $r_n\le1$ it gives $s_n\ge2-r_n$, and for $r_n\ge2$ use $s_n\ge0$. Summing, $V_I-2|I|=\sum_{n\in I}s_n+2(s_l-s_u)+L\sum_{n\in I}a_n$, where $2(s_l-s_u)\ge-2(L+S(N)+2)$. This proves (5).

Write $Z(N)=Z_{(0,N]}$. Combining (5) with the same Abel volume bound gives the unconditional dichotomy

$$
\limsup_{N\to\infty}\left(6c\frac{D(N)}{N^{1/10}}+8\frac{Z(N)}{N^{3/5}}\right)\ge\gamma.
\tag{6}
$$

If the limsup on the left is finite, both summands are eventually bounded. Then (5) gives saturation and its upper bound on $\Lambda(N)/N^{3/5}$ differs from the expression in (6) by $o(1)$. Apply the endpoint lemma. In particular an eventual envelope with $0<K<K_0$ forces $\limsup Z(N)/N^{3/5}\ge(\gamma-6cK)/8$. On each zero-bit interval the zero carries form at most one run. The recurrence with $a_n=0$ prevents leaving a nonpositive value for a positive value, or leaving a negative value for zero. Thus at most $S(N)+1$ zero-bit stretches and at most $S(N)$ occupied columns account for $Z(N)$. On two successive zero-carry cuts in a zero-bit stretch the second pair column is empty. Under this upper envelope, infinitely many prefixes must contain a run of at least a positive constant times $N^{1/10}$ such cuts. Conversely $Z(N)=o(N^{3/5})$ under the envelope would prove the same-root zero-count excess with $K_0$. Negative carries and carries equal to 1 already contribute $O_L(S(N)+1)=o(N^{3/5})$ there. The required bound on zero carries for a fixed signed quadratic remains **Open**.

**Paper proof · Sharp local obstruction.** For each integer $m\ge2$, take the smaller root $z_m$ of $X^2-2^mX+1$. The discriminant lies strictly between $(2^m-1)^2$ and $2^{2m}$. Writing $L=2^m$, the root lies between $1/L$ and $2/L$ by evaluating the quadratic at these endpoints. Its identity $z_m-1/L=z_m^2/L<4/L^3\le1/L^2$ gives exactly one occupied position through $2m-1$, at $m$. The recurrence starts at $-1$, reaches $0$ at $m$, and stays at $0$ through $2m-1$. On $I=(m,2m-1]$ there is no bit, pair, or endpoint correction, and

$$
\Lambda_I-3(V_I-2|I|)=8|I|=8Z_I.
$$

The complement is the fractional larger root of $X^2+(L-2)X-(L-2)$. The signed prefix here satisfies $S(n)\le c\sqrt n$ at every cut under consideration. This attains the zero-run charge at arbitrary finite lengths by varying $L$. It leaves open the zero-run loss as $N\to\infty$ for any one fixed $L$, including $\sqrt2$ and $\varphi$.

### B1. Separate regular runs can still point to one column

**Paper proof · Finite geometric obstruction.** A positive-orientation overshoot beyond the exponent $1/10$ would follow from $\Lambda(N)\gg N^\theta$ infinitely often for some $3/5<\theta<1$ under the corresponding envelope, by (4). Counting run endpoints alone does not give distinct columns. The following modification of the BA-257 empty-fiber control retains the tightened window even at cuts from different regular runs.

Take $t\ge8$ divisible by $8$, set $a=8t$, $b=a+t/4$, $v=t/2$, $H=20t+1$, and use the support

$$
E=\{v,5t,H+1\}\ \cup\ [11t+1,15t]\ \cup\ \{2m+1-v:a\le m<b,\ m-a\text{ odd}\},
$$

where intervals contain integers. At every cut $a\le m\le b$, in all columns $2m<n<H$ the pair with old endpoint $5t$ and new endpoint $n-5t$ exists. The extra sites are in $(15t,16t)$, and the only additional sums in $(16t,H]$ come from pairing one of these sites with $v$. Indeed $v+[11t+1,15t]$ ends before $16t$, while $5t$ plus any extra site is above $H$, and two endpoints above $11t$ also sum above $H$. All pairs in $(2m,H)$ are mixed with new endpoint at most $2m$. Column $H$ is empty. The first missing mixed column is $H$ for every cut, with $H-2m=g_{2m}-1\le2g_m$ since the next occupied positions after $2m$ and $m$ are $H+1$ and $11t+1$ respectively.

For steps $a\le m<b$, all three bits at $m+1,2m+1,2m+2$ are zero. The pair columns at $2m+1,2m+2$ are $2,2$ on even offsets $m-a$ and $4,2$ on odd offsets. Thus $t/8$ separate regular runs point to the same column $H$. This is an exact finite support control. A bound for arithmetic supports must use more than this mixed-fiber geometry, the two gaps, and regularity of the leading columns. The control does not impose saturation or a quadratic's clean-carry identity. The next exponent under those additional hypotheses remains **Open**. [BA-257 and the tightened window](../phase56/w1-quad-discrete-dual-sol.md) · [Regular-step transport](../phase56/w2-ex-quad-rescaling-astra.md#2-repeated-first-holes-at-genuine-quadratic-cuts)

## 4. Higher radices and a strict base-4 alignment bound

**Paper proof · Grouping corollary.** For fixed $k\ge2$ let $A_k(N;x)=N-C_0(N;x,2^k)$ count aligned nonzero digits. Grouping greedy bits gives $k A_k(N;x)\ge C_1(kN;x,2)$ because each block contributes at most $k$ ones. Suppose the binary limsup in (1) holds for $x$. For each $0<\epsilon<K_0$ there are unbounded bit cuts $n$ with $C_1(n;x,2)-c\sqrt n\ge(K_0-\epsilon)n^{1/10}$. Pad to $kN$ with $N=\lceil n/k\rceil$. The count cannot decrease, $0\le kN-n<k$, and $\sqrt{kN}-\sqrt n=O_k(n^{-1/2})$. Since $n/(kN)\to1$, on these padded cuts

$$
\limsup_{N\to\infty}\frac{A_k(N;x)-(c/\sqrt k)\sqrt N}{N^{1/10}}\ \,\ge\ \,K_0 k^{-9/10}.
\tag{7}
$$

The exponent $-9/10$ comes from $k^{1/10}$ in the numerator's scale and division by $k$. For the smaller conjugate, apply the same assertion to $-\alpha'$, the larger root of the reflected polynomial. Its nonzero digits are exactly the departures from $2^k-1$ of $\alpha'$ by the floor identity. This applies to both leading-coefficient classes of (1), whether or not the original two conjugates have integer trace.

**Paper proof · Alignment theorem.** For every monic larger root as in (1), and also every larger root with primitive leading coefficient a power of two,

$$
\limsup_{N\to\infty}\frac{A_2(N;\alpha)}{\sqrt N}>\frac{c+1/12}{\sqrt2}.
\tag{8}
$$

Apply (8) to $-\alpha'$ to obtain the same bound for departures from digit $3$ of $\alpha'$. In particular the limsup in (7) for $k=2$ is $+\infty$ for those two orientations.

For the proof use $M=2N$, $U=C_1(N;\alpha,4)+C_2(N;\alpha,4)$, and $P=C_3(N;\alpha,4)$. Thus $S(M)=U+2P$ and $2A_2(N)=S(M)+U$. Digits $1,2$ give singleton bits of opposite parity. An odd column involving only complete `11` blocks is at $2(i+j)-1$ for block indices $i,j\in[1,N]$. Each ordered block representation contributes two ordered bit pairs, so away from a diagonal block sum its pair multiplicity is divisible by four. There are at most $P$ exceptional diagonal block sums. A singleton bit can form an odd column with one opposite-parity endpoint from each complete block, and there are at most $u_o u_e$ further pairs of opposite-parity singletons, where $u_o+u_e=U$. Consequently

$$
\Lambda(M)\ge 2(N-P-UP-u_o u_e)\ge M-2P-U S(M)+U^2/2.
\tag{9}
$$

This parity argument works for any binary support. For monic larger roots (4) supplies the arithmetic constraint it needs. For $A=2^r$ in the nonmonic case, the same asymptotic constraint follows by shifting from the bits of the monic larger root $A\alpha$. Deleting the first $r$ bits and translating left by $r$ changes comparison of pair columns by the shift $2r$ and by $O_r(S(M)+1)$ total pairs through $M$ involving deleted bits. Explicitly, with $S_*$ and $\Lambda_*$ for $A\alpha$, the original defect through $M\ge2r$ is at most $4r+2rS(M)+\Lambda_*(M-2r)$. Also $D_*(M-2r)\le D(M)+c\sqrt r$ using the shifted count formula and $\sqrt{j+r}-\sqrt j\le\sqrt r$. Thus if $S(M)\le(c+O(1))\sqrt M$ and $\limsup D(M)/\sqrt M\le d$, the bound $\limsup\Lambda(M)/M\le6cd+3d^2$ holds in both classes.

Assume the limsup in (8) is at most $(c+d)/\sqrt2$ for $d=1/12$. Then $S(M)+U\le(c+d+o(1))\sqrt M$ at even $M$, and padding an odd cut by one gives $D(M)\le(d+o(1))\sqrt M$ on the full sequence. By (1) and one-bit padding, there are unbounded even $M$ with $S(M)/\sqrt M\ge c-o(1)$. On a subsequence let $s$ and $u$ be limits of the bounded $S(M)/\sqrt M$ and $U/\sqrt M$. We have $c\le s\le c+d$, $0\le u\le c+d-s$, and $us\le cd$, since $s(c+d-s)$ is decreasing for $s\ge c>d$. Equations (4) and (9) imply $1\le7cd+3d^2$. Yet $7(8/5)/12+3/12^2<1$ and $c<8/5$, a contradiction. As a separate conditional word consequence, if $\Lambda(M)=o(M)$ then (9) and the Abel profile force $\liminf U/\sqrt{2N}\ge1/c$. At least one of base-4 digits $1,2$ then has limsup count divided by $\sqrt{2N}$ at least $1/(2c)$.

## 5. Wave II exchange at cuts

**Paper proof · Exact interface for Track A.** Use the same records for the positive and signed orientations by writing $y^2+By=C$ with signed integers $B,C$. Send the root specification $(s,p,\text{orientation})$, the floor of the selected root, translated $(B,C)$, the cut range and the ordered-pair convention. For each pair of cuts $m<n\le2m$ send $p_m=\lfloor2^my\rfloor$, $q_{m,n}=\lfloor2^ny\rfloor-2^{n-m}p_m$, $S(m),S(n),S(2m)$, and the carries $T_m,T_n,T_{2m}$. Include $r_j,d_j$ and the ordered counts in each requested column for both endpoints at most $m$, exactly one above $m$, and both above $m$. Record the diagonal separately.

For $F_j^{(h)}=\{i\in E\cap[1,h]:j-i\in E\cap[1,h]\}$ define $L_{m,n}=\sum_{j=n+1}^{2m}2^{2m-j}|F_j^{(m)}|$ and $X_{m,n}=\sum_{j=m+1}^n2^{n-j}|(F_j^{(n)}\setminus F_j^{(m)})\cap[1,m]|$. Then the exact finite checksum is

$$
2^{2m-n}(T_n+Bq_{m,n}+2X_{m,n})=-Q_m+L_{m,n},\qquad Q_m=p_m^2+B2^mp_m-C2^{2m}.
$$

In the recurrence unrolled at $n$, the old-old weighted pair contribution is $(p_m^2-L_{m,n})/2^{2m-n}$. Every new pair through $n$ has exactly one endpoint above $m$, giving $2X_{m,n}$. Above $2m$ send the actual sets $\{i\in E: i\le m,\ m<2m+h-i\le2m,\ 2m+h-i\in E\}$ and their sizes $f_m(h)$, the next-bit offsets $g_m,g_{2m}$, and the first missing *absolute* column. The mixed weight is $W_m=\sum_{h=1}^m2^{-h}f_m(h)$. With $z_j=\{2^jy\}$, split the tail into mixed pairs with new endpoint at most $2m$, pairs with both endpoints above $m$, and mixed pairs with new endpoint above $2m$. This gives

$$
T_{2m}=2W_m+z_m^2+(B+2p_m/2^m)z_{2m}.
$$

At a regular step the mixed endpoint sets stay the same and both leading mixed columns contain exactly one pair. Thus $W_{m+1}=4W_m-3$, $T_{2m+2}=4T_{2m}-6$, and the first missing absolute column is unchanged. Exchange the interval endpoints and $V_I,H_I,\Lambda_I$, plus $Z_I$ for the signed case. These fields allow shared-column charges to be deduplicated and comparison against (3), (5), and (9). [Phase 54 two-cut norm](../phase54/w1-q-quadratic-sol.md#the-norm-at-pairs-of-cuts) · [Phase 55 signed identity](../phase55/w2-ex-q-conv-exchange-astra.md#3-a-missing-reflected-fiber-at-almost-every-saturated-positive-orientation-cut)

## 6. Wave III Lean 4 blueprint

**Paper proof · Formalization plan.** Use the following definitions and dependency graph. Names in backticks in the graph are proposed new lemmas unless identified as existing. The final statement can use a frequently formulation to avoid invoking finiteness of real-valued `limsup`.

1. **Root and digit layer.** State the core for integers `s p`, real roots `α α'`, `Irrational α`, `α + α' = s`, `α * α' = p`, and `α' < α`. Add a wrapper for a nonsquare positive discriminant, or an irreducible quadratic via the monic rational-root criterion. Define `a : ℤ := ⌊α⌋`, `y : ℝ := Int.fract α`, `B : ℤ := 2*a-s`, `C : ℤ := -(a^2-s*a+p)`. `root_translate_positive` proves `0 < y`, `y < 1`, `0 < B`, `0 < C`, and the translated equation. `trace_fract` proves `Int.fract α' = 1-y`. For arbitrary base and one-digit words use existing `wordAt_neg_add`, proving nonintegrality at the next phase by irrationality, then use `Int.fract_add_intCast`. [Existing word and shift definitions](../../NormalityChecker/SimpleNormalityKernel.lean#L65)
2. **Carry layer.** Use existing `binaryCoefficient y` (zero at index zero), `squareCoefficient`, `binaryOnes`, and `binaryPairs`. Set `T n := quadraticCarry (binaryCoefficient y) (-B) (-C) n`. Apply `binaryCoefficient_hasSum` and `quadraticTail_eq_carry`. Prove `squareCoeff_le_ones_add` by the finite endpoint count, `positiveCarry_bounds`, `oddCarry_count_le` with separate index zero, and `interval_carry_stability` as (3). Define interval sums by `Finset.Ioc l u`, `pairDefect a N := ∑ n ∈ Finset.Ioc 0 N, |squareCoefficient a n - 2|`, with absolute value in `ℤ`, and `maxExcess a N : ℝ` as the maximum of `0` and the finite real excesses on `Finset.range (N+1)`. Cast subtraction in `ℤ` or `ℝ`, including at empty intervals. Reuse `quadraticCarry_parity` and the argument behind `sum_quadraticCarry_eq_pairs`. [Existing carry declarations](../../NormalityChecker/ClassicalDigitBounds.lean#L639)
3. **Envelope layer.** `pairMass_le_abel_envelope` proves the first inequality of (4) via the finite layer identity and the quarter-circle area, or cumulative domination of two finite measures. `pairDefect_le_envelope` composes it with step 2. These lemmas are separate from the analytic saturation input.
4. **Saturation layer.** For arbitrary `a : ℕ → ℤ` with `a 0 = 0` and `a n = 0 ∨ a n = 1`, state `Saturated a := Tendsto (fun N : ℕ => (pairDefect a N : ℝ) / N) atTop (𝓝 0)`. Prove `abel_series_limit`, `abel_profile_of_saturated`, and `squared_pair_energy_frequently` in the order of §2. The moment step only needs polynomial approximation and continuous upper and lower approximants of one cutoff function. For the energy step first prove orthogonality for finite partial sums, then pass to the limit for fixed radius by uniform geometric convergence. The finite steps use `shift_overlap_le_defect`, `fiber_intersection_le_shift`, and `high_fiber_energy_le` with a real threshold `m`. The statement of `saturation_endpoint_frequently` is `∃ᶠ X : ℕ in atTop, (40 * Real.sqrt 3) ^ (-(4/5 : ℝ)) * (X : ℝ) ^ (3/5 : ℝ) ≤ (pairDefect a (2*X) : ℝ)`. State each eventual $o(1)$ estimate separately so the frequent intersection uses one threshold per estimate.
5. **Output layer.** `quad_ones_excess_frequently` should conclude, for every real `K < K₀`, `∃ᶠ N : ℕ in atTop, c * Real.sqrt N + K * (N : ℝ) ^ (1/10 : ℝ) < (binaryOnes (binaryCoefficient y) N : ℝ)`. Failure gives an eventual envelope, and one can raise $K$ to a positive value below $K_0$ before applying (4). Compose with `trace_fract` and the word complement lemma for the smaller conjugate. Derive the bound for dyadic leading coefficients by a phase shift. Prove `aligned_nonzero_leading_bound` separately using (9) and one-bit padding. For (7) reuse the finite block sum and popcount proof in `DigitMassTransfer.lean` (the relevant lemmas are private, so extract them or derive the block identity from equal floor prefixes). Change indices along `k*((n+k-1)/k)` for padding and use `rpow_mul` or explicit positive-base power laws in the coefficient calculation. [Existing popcount derivation](../../NormalityChecker/DigitMassTransfer.lean#L2236)

The dependency graph is `root_translate_positive → positiveCarry_bounds → interval_carry_stability → pairDefect_le_envelope`, combined with `abel_series_limit → abel_profile_of_saturated` and `squared_pair_energy_frequently → saturation_endpoint_frequently` through the finite shift and fiber lemmas. These feed `quad_ones_excess_frequently → trace and aligned transfer`. The base-4 branch additionally uses the finite modulo-four lemma. The analytic step is a formalization obligation and should be proved inside Lean, using classical measure and series infrastructure. The graph requires no Ridout, finite quadrature certificates, imported digit-distribution theorems, or unproved saturation axiom. The signed inequality and dichotomy can sit downstream of the same endpoint lemma without a signed zero-count overshoot declaration.

## 7. Exact replay

**Finite certificate.** See the [standalone verifier](../../scripts/phase57_w1_b_quad_sol.py). It uses exact quadratic floor isqrt enclosures with integer arithmetic, `Fraction` for independently weighted tails and cut bounds, and self-checks its AST before executing the verifier. The replay covers explicitly selected quadratics and finite supports and does not establish their asymptotic behavior.

Run `python -I -B scripts/phase57_w1_b_quad_sol.py` and `python -I -B -O scripts/phase57_w1_b_quad_sol.py` from the repository root. On Hail the executable was `python3`. Both invocations on Windows (Python 3.13.13) and Hail (Python 3.14.4) returned `0` with empty stderr and identical 302-byte stdout. No random sampling was used. The checks covered 15 monic polynomials and both orientations, 251,550 intervals through 128 bits, 62,400 two-cut norms, 120 packing cuts, four dyadic leading coefficients, the odd leading control, seven signed zero-run controls, and four shared-hole controls. The aligned grouping widths were $2,3,4,5,7$.

- Script SHA-256 `0a0fa605b9562ca86d5bec5081e8b122451866bb7bf984a086e76dd58d34d2df`
- Stdout SHA-256 `b00ff2ec30ba11ecdcebc00f74116a8232b7c8ed2cd37d315171868fff65cc1e`
