# Weighted score differences for binary Champernowne

**Paper proof.** At any rational global minimizer, no two distinct active endpoints can occur at denominator $d=3^e$, for either numerator parity. Since there must be two, this excludes those cuts altogether. In the early singleton family R2 the denominator must now be **squarefree** with $\gcd(P,d)=1$. In the multiple-visit family R4 a repeated prime power $d=r^e$ requires $r>2^{N-1}$, where $N\ge 67\,108\,864$ is the forward agreement length. Both families remain open in general.

For each surviving pair we also give an **exact sign test**. One residue uses the endpoint period, the other uses the sweep period and a correction for their common factors. Given the endpoint words and sweep data, at most $2\,\mathrm{bitlength}(d)+3$ initial rotation times suffice to resolve the remaining integer ambiguity. For short enough separation the two divisibility tests alone characterize a local score tie. This includes every R2 pair with a full orbit of units.

Phase 95 F2, base `76e855a872779cce7d218b7ae7ef26040db4c1df`. The [finite certificate](verify.py) tests the arithmetic independently of the universal arguments. No Lean claim or benchmark change. Cross-model review is not independent human peer review.

## 1. Candidate and conventions

Write $Sx=\{2x\}$, taking terminating expansions at binary endpoints. For $t,z\in[0,1]$ set

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad K(u,z)=\min(u,z)-uz,
~~~
~~~math
C(t,z)=\sum_{i\ge0}2^{-i}c_t(S^iz),\qquad W(t,z)=\sum_{i\ge0}2^{-i}K(S^it,z).
~~~

The cut $t$ has profile $\Psi(t)=\max_z (C(t,z)-W(t,z))/(1+t)$, with attaining set $Z(t)$. The minimum is $M=\min_t\Psi(t)$. The supporting lines $L_j z+\beta_j$ of the convex sweep $-W(t,\cdot)$ give

~~~math
G(L)=\max_z(C(t,z)+Lz),\qquad
\mathcal S_j=G(L_j)+\beta_j,\qquad (1+t)\Psi(t)=\max_j\mathcal S_j.
~~~

Assume a rational global minimizer. We use [GF-650](../../phase91/Binary/README.md), [GF-661 §§1–5](../../phase92/Binary/README.md), [GF-673 §§3–5](../../phase93/Binary/README.md) and especially [GF-682 §§1–5](../../phase94/Binary/README.md). The following restrictions apply **together**, for each pair at this same cut.

* The reduced fraction is $t=a/d$ with **preperiod $p=0$**, $d$ odd, $P=\mathrm{ord}_d(2)$, $Q=2d/\gcd(a+d,2d)<4P$. Write $B=2^P-1$, $E=2^Q-1$, $v=Q(1+t)/2$, $n=v^{-1}\bmod Q$ with $1\le n<Q$. Thus $Q=d$ for odd $a$ and $Q=2d$ for even $a$.
* The GF-682 localization is $2^{50}t\in[363204619577674,363204619577687]$ and $2^{50}Z(t)\subset[640229913544984,640229913545000]$. Use the variable $N$ of GF-682 §1 and $H_b=N-40$. The active hull has width at most $2^{-N}$ and $d>2^{N-1040384}$. All intermediate maximizing words away from kinks agree with the reference on their first $N$ and last $H_b$ bits.
* Take distinct active $z_r<z_s$ in the interiors of their respective sweep pieces. Put $u_i=S^it=x_i/d$, $w_i=2^{P-i}$ for $0\le i<P$. The set $I=\{i:z_r<u_i<z_s\}$ has size $\nu\ge1$ and contains an early visit $P-i\ge H_b$. R1, R3 and R5 are excluded without further conditions. R2 means $\nu=1$, R4 means $\nu\ge2$. Across the whole active set both signs of $z-\#\{i:u_i<z\}/P$ occur. One need not assume opposite signs for every pair.

Use **integers** $T_j=BdL_j$ and $U_j=-Bd\beta_j$ for the two pieces. From the actual visits,

~~~math
T_j=\sum_{i=0}^{P-1} w_i(x_i-d\mathbf1_{u_i>z_j}),\qquad
U_j=\sum_{u_i<z_j}w_i x_i.
~~~

Thus $T_s-T_r=d\sum_I w_i$, $U_s-U_r=\sum_I w_i x_i$, $T_j\equiv Pa\bmod d$ and $U_s-U_r\equiv\nu a\bmod d$. We keep $0<L_s-L_r\le 2^{-39}$ and the inherited carry, gap and cyclic-count conditions.

## 2. A residue from each period

Put $\alpha=(3-7t)/5$ and $Y=(Q/2)(L-\alpha)$. The whole tilt interval starts in row zero of the [five-interval lift](../../phase93/Binary/README.md#3-a-five-interval-formula-for-the-maximizing-word). The phase $(L-\alpha)\bmod 2$ advances by $1+t$ modulo 2. The successive open rows cut out by

~~~math
0,\ 2t,\ 4t,\ 1+t,\ 1+3t,\ 2
~~~

emit $1,0,1,0,0$. The second action threshold is strictly above $\alpha+2t$ and below $\alpha+4t$ on the localization interval. The other three rows lift below $\alpha$, so only the first threshold contributes kinks here. For $j<Y<j+1$, let $N_j$ be the integer of the $Q$ emitted bits, most significant first. The maximizing slope is $N_j/E$. Put $K_0=10B$, $f=5Q/d$. Use the **actual** coordinates

~~~math
K_0Y_r=fT_r-(Q/d)B(3d-7a)=K_0j+b,\qquad
K_0Y_s=fT_s-(Q/d)B(3d-7a)=K_0(j+D)+c.
~~~

Here $0<b,c<K_0$, $nb\equiv nc\equiv10P\bmod d$, and $1\le D<1+Q/2^{40}$ with $32(D+1)\le Q$. In particular $N_j=Ez_r$, $N_{j+D}=Ez_s$. Write $X=2^n$. GF-673 gives $32(X-1)N_j\equiv 5 X^{j+1}\bmod E$, with $X-1$ a unit. Also $4\nmid Q$, so $5$ and $f$ are units modulo $E$.

Define the **left minus right** difference $F=BdE(\mathcal S_r-\mathcal S_s)$. Integrating the constant slopes gives

~~~math
fF=fE(U_s-U_r)-K_0\sum_{i=0}^{D-1}N_{j+i}+bN_j-cN_{j+D}.
~~~

Consequently with $A=X^D(K_0-c+cX)-(K_0-b+bX)$,

~~~math
32f(X-1)^2F\equiv -5 X^{j+1} A\pmod E. \tag{1}
~~~

This is the GF-682 four-power test with the sign and unit retained.

At cell boundary $i\in(j,j+D]$ the kink tilt is $\xi_i=\alpha+2i/Q$. Its first changed digit has zero-based time $m_i=(-ni\bmod Q)$, since $i+m_iv\equiv0\bmod Q$. The seam replaces 01100 by 10001. The common prefix and suffix keep the five bits inside the period, so

~~~math
e_i=Q-5-m_i,\qquad N_i-N_{i-1}=5\cdot2^{e_i},\qquad e_i\equiv ni-5\pmod Q.
~~~

Integrating by parts gives an integer expression with **positive** kink weights,

~~~math
F=E(U_s-U_r)-(T_s-T_r)N_j
-\sum_{i=j+1}^{j+D}\big[5T_s-B(3d-7a+10di/Q)\big]2^{e_i}. \tag{2}
~~~

Indeed the bracket is $5Bd(L_s-\xi_i)>0$. In particular $F$ is integral. Put $h=\gcd(P,Q)$, $g=2^h-1=\gcd(B,E)$ and $J_1=\sum_{i=j+1}^{j+D}i2^{e_i}$. Telescoping yields

~~~math
F=E(U_s-U_r)-T_sN_{j+D}+T_rN_j
+B\left[(3d-7a)\frac{N_{j+D}-N_j}{5}+\frac{10d}{Q}J_1\right]. \tag{3}
~~~

Thus a tie forces equality of $EU-TN$ **modulo the whole $B$** at the two pieces. Reduction modulo $d$ recovers $\nu E\equiv P(N_{j+D}-N_j)\bmod d$. For the stronger residue modulo $Bg$ use (3) with

~~~math
J_1\equiv\sum_{r'=0}^{h-1}2^{((nr'-5)\bmod h)}
\sum_{i\in I_{r'}}i\pmod g, \tag{4}
~~~

where $I_{r'}$ consists of indices in $(j,j+D]$ congruent to $r'$ modulo $h$. Each inner sum is an arithmetic progression. This follows from $2^h\equiv1\bmod g$ and $h\mid Q$. At $h=1$ the correction modulo $g=1$ is vacuous.

## 3. A denominator exclusion from the sweep residue

**Theorem.** No rational minimizing cut has $d=3^e$.

Put $H=3^{e-1}$, so $P=2H$, $2^H\equiv-1\bmod d$ and $H\mid Q$. Indeed $4-1$ has 3-adic valuation one, and cubing a number congruent to 1 modulo 3 raises the valuation of its difference from 1 by one. This gives the order, and the unique element of order two follows by factoring $x^2-1$ modulo the odd prime power. Write $G_0=2^H-1$, a divisor of both $B$ and $E$ coprime to $d$. We have $e\ge3$ by localization.

For either endpoint $z$ define the binary sequence $b_i(z)=\mathbf1_{1-z<u_i<z}$. The visits $u_i,u_{i+H}$ sum to 1. As $z>1/2$ and neither visit equals $z$, their contributions to $T$ combine modulo $G_0$ to give

~~~math
T\equiv d\,R(z)\pmod{G_0},\qquad
R(z)=\sum_{i=0}^{H-1}2^{((P-i)\bmod H)} b_i(z).
~~~

The exponents are the least nonnegative residues. The sequence has period $H$ since the interval is symmetric. It contains both digits. Indeed all units modulo $d$ occur in the orbit, the middle interval contains $(d-1)/(2d)$ and misses $1/d$ by localization. Thus $0<R(z)<G_0$.

Equation (3) at a tie gives $T_sN_{j+D}\equiv T_rN_j\bmod G_0$. The word $N_j$ is a unit modulo $E$ by the transport identity in §2. Cancelling it and $d$ gives

~~~math
2^{nD}R(z_s)\equiv R(z_r)\pmod{G_0}. \tag{5}
~~~

This is a rotation of $H$ binary digits, so the two words have equal numbers of ones. But the intervals are nested. Hence the words coincide digit by digit. Already this contradicts any intervening visit, since $u_i\in(z_r,z_s)$ contributes a new one in the sequence at $i\bmod H$.

There is a second obstruction even to a rotation of a single such word onto itself. Equality would force invariance under shift $nD$, with $H\nmid nD$ since $\gcd(n,Q)=1$ and $0<D\le Q/32<H$. As $H$ is a power of 3, the shifts generated include $H/3$.

In particular the sequence is invariant under $2H/3$. Multiplication by $2^{2H/3}$ has order three modulo $d$ and is 1 modulo $d/3$. Each triple of visits under that shift therefore consists of all three lifts of a unit modulo $d/3$, spaced by $1/3$ on the circle. They cannot all lie in an interval of length $2z-1<1/3$. This contradicts the presence of a one and proves the theorem for **every** number of intervening visits.

### Remaining denominator shapes

* **R2.** GF-682 §5 excludes repeated prime powers except powers of three with even numerator. The theorem removes that exception. If two primes $r<s$ occur, then $Q=d$, $P=\varphi(d)/2$ by GF-682 §4. Since $\mathrm{ord}_r(2)>1$ divides $r-1$ and is coprime to $d$, the singleton count condition forces $r\nmid P$. Thus $r$ occurs once and $r\nmid s-1$. If $s^2\mid d$, then $s\mid P$ would require $\mathrm{ord}_s(2)\mid d$, impossible since $\gcd(s-1,d)=1$. Hence $s$ occurs once, and $s\nmid P$ as well. In all cases $d$ is squarefree and $\gcd(P,d)=1$. The only possibilities are a prime, or two primes with odd numerator and the stated index and coprimality restrictions.
* **R4.** For $d=r^e$, $e\ge2$, we now have $r>3$. GF-682 gives $\varphi(d)/P\le3$, so $r^{e-1}\mid P$. The order modulo $r$ cannot divide $2r^e$, since that would force $r\mid 2^2-1$. Thus $r^{e-1}\mid\nu$ by the cyclic count. Distinct grid points give $r^{e-1}-1\le\nu-1<d\,2^{-N}$, hence $r>2^{N-1}$. All inherited restrictions still apply also to two-prime denominators.

## 4. An exact sign test without summing every kink

Let $\ell=\gcd(B,E/g)$. The two residues (1) and (3)–(4) determine $F$ modulo

~~~math
L_*=\mathrm{lcm}(E,Bg)=BE/\ell .
~~~

Indeed $\gcd(E,Bg)=g\ell$. If $R_E,R_B$ are the residues modulo $E,Bg$ respectively, write $F=R_E+Ek$. Then

~~~math
\frac E{g\ell}k\equiv\frac{R_B-R_E}{g\ell}\pmod{B/\ell}.
~~~

The right side is integral and the left coefficient invertible. Omitting $\ell$ can give a false uniqueness claim. For instance $P=6,Q=18$ gives $B=g=63$ and $\ell=3$.

In fact $\ell\mid Q/h$. For every prime $r\mid\ell$, $r\mid g$, so $r$ is odd and $v_r(E/g)=v_r(Q/h)$. To see this, start from $2^h=1+g$ and raise it successively to the prime factors of $Q/h$. The binomial expansion preserves the valuation of the difference from 1 at primes of the exponent other than $r$, and raises it by one at each factor $r$. This proves the bound using only primes shared by $B$ and $E$.

Write $\mathrm{bits}(x)$ for the binary length of a positive integer. Set

~~~math
m_*=\mathrm{bits}(d)+\mathrm{bits}(\ell)+2\le 2\,\mathrm{bits}(d)+3.
~~~

In (2) retain only terms with $m_i<m_*$, calling the result $F_0$. Find them directly by testing $i=(-mv\bmod Q)$ for $0\le m<\min(m_*,Q)$ against $j<i\le j+D$ (row zero lies within $[0,Q)$). Since $L_s-L_r\le2$ even in the model sweep and each time occurs at most once,

~~~math
0\le F_0-F \le 10Bd\sum_{m\ge m_*}2^{Q-5-m}
=\frac58 Bd\,2^{Q-m_*}<\frac{BE}{4\ell}.
~~~

The last inequality uses $Q>5$ and $2^{m_*}>4d\ell$. Therefore for **any** representative $R_*$ of the combined residue,

~~~math
F=F_0-\big((F_0-R_*)\bmod L_*\big), \tag{6}
~~~

taking the least nonnegative remainder. This determines both the sign and equality, even when the two residues vanish. In that case a tie is equivalent to $0\le F_0<L_*/4$. The count of short rotation tests excludes computing the input words, the sweep, the $h$ sums in (4) and the large integer operations. There is no logarithmic runtime claim.

**When divisibility suffices.** For placed endpoints enclosing the intervening visits, the average slope and the weighted visit barycenter both lie between $z_r$ and $z_s$. Thus

~~~math
|F|\le BE\,d(L_s-L_r)(z_s-z_r).
~~~

Whenever $\ell d(L_s-L_r)(z_s-z_r)<1$, simultaneous vanishing modulo $E$ and $Bg$ is equivalent to a local score tie. In R2 we have $h=1$ for odd numerator and $h=2$ for even numerator (then $d$ is prime and $P=d-1$). Hence $\ell=1$ in either case, since in the second case only 3 divides $g$ and $3\nmid Q/h=d$. The correction (4) needs at most two classes.

More generally for a full orbit of units we have $P=\varphi(d)$, so $d$ is a prime power by GF-682. Its prime $r$ exceeds 3 and cannot divide $E$ by the same order argument as in §3. Since $\ell$ is odd and divides $Q/h$, this gives $\ell=1$. Successive units are at most two grid steps apart, whence $d(z_s-z_r)\le 2(\nu+1)$ by bracketing with the neighboring units. The size test holds for $\nu+1<2^{38}$ by the tilt bound, including R2. This equivalence assumes actual placement and the localized score formula. It supplies no example of a simultaneous solution.

## 5. Finite certificate

The [verifier](verify.py) reuses the [GF-682 census and controls](../../phase94/Binary/verify.py). It enumerates every proper divisor $1<d<2^P-1$ of exact order $P\le12$, retaining all pointed cycles. As in GF-682 §6, each unit residue gives the largest reduced four-bit lift in $1/5<t<1/3$, and each pure cut in that window is included. There are 28 denominators. Placement requires nonintegral row-zero tilts and both words strictly inside their assigned sweep pieces. These are model tests outside the localization, with no assumption of actual optimality.

| Model | Cuts | Pairs | Integral length | Pass (1) at zero | Placed | Placed opposite |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-bit lifts | 2,998 | 382,284 | 82,191 | 2,998 | 87 | 0 |
| Pure | 400 | 28,750 | 4,953 | 400 | 14 | 3 |

Here the four-power column for lifts uses the inherited congruence on $A$, with the preperiod retained. Every hit is a complete turn. For the 4,398 pure pairs with both tilts strictly in row zero and off boundaries, the verifier compares direct cell integration, (2), both residues and reconstruction (6). Of these, 3,934 cross a cell boundary, 2,473 have $\ell>1$ and 3,909 have a nonzero omitted tail. Two pass modulo $B$, one passes modulo $Bg$. The signs of $F$ are 384 negative, zero ties and 4,014 positive. The three placed opposite cases all have one intervening visit and fail both the four-power and sweep tests.

| Cut | Pieces | $D$ | $b$ | $c$ | $F\bmod B$ | Higher model score |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| $109/341$ | 5, 6 | 21 | 5450 | 8860 | 841 | Right |
| $187/585$ | 6, 7 | 36 | 4200 | 27600 | 2077 | Right |
| $262/819$ | 6, 7 | 103 | 39630 | 15060 | 2325 | Right |

The only additional orbit experiment targets (5). At $d=3^e$, $3\le e\le6$, take one numerator of each parity and the interval $(3/7,4/7)$. Check the folded tilt, all 712 shifts $1\le D<H$ over the eight cuts, and the returning shift $D=H$. For $4\le e\le6$ also compare the nested intervals at $7/13$ and $4/7$ for all 702 shifts $0\le D<H$. These tests use true sweep tilts without assuming activity. The inherited odd-modulus controls through 799 also check the singleton denominator deductions and [Fact (8)](../../../reviews/phase94/G1-review.md) for 1,828 triples, including all 364 with the prime dividing the divisor $H$ in that fact.

The controls include seven full denominators, the same-piece and mesh tests, the true same-sign twins at $1/3$, and two artificial four-power collisions failing the tilt residue. Three synthetic integers of different signs with both residues zero test the lift in (6). Twenty deliberate corruptions test the source audit, denominators, weights, graph, transport, modular compatibility, tail bound, sign and rotation tests. These arithmetic examples do not assert that a sweep realizes the synthetic data.

For each command copy only [verify.py](verify.py) into a fresh empty directory and run there.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

Each must exit zero with empty stderr and stdout byte-identical to [expected.txt](expected.txt). The source audit disallows CR, removable assertions, true division and floating or complex literals and constructors.

## 6. Stop rule and Profile v2

1. A congruence solution alone can leave an integer ambiguity. Formula (6) resolves it for a specified pair.
2. A local tie means equal scores for two actual pieces with their prescribed optimizing words. No such surviving pair is produced here.
3. Two globally active peaks at the cut additionally require comparison against **every** sweep piece. Opposite active drifts imply a strict local minimum by GF-661 §5.
4. Global minimization still requires comparison over all cuts. The missing uniform step is to exclude equal top scores in the remaining R2/R4 configurations, or control cuts realizing such scores against competing cuts. Neither the sign algorithm on given data nor a longer census supplies this step.
5. Uniqueness among irrational minimizing cuts remains open.
6. Irrationality of the **value** $M$ is separate and remains open.

**No correction to Profile v2 is required by these results.** For `2612.signed-discrepancy-binary-champernowne` v2, the [dispatch record](../../../docs/phase95-dispatch.md#i1-reconcile-publication-state-first), [GF-682 scope](../../phase94/Binary/README.md#7-boundary-and-editorial-impact) and [G1 review](../../../reviews/phase94/G1-review.md) identify the inherited boundary. The new restrictions strengthen necessary conditions under that same rational-minimizer hypothesis. They preserve the cross-piece caveat and all distinctions above. This is an offline mathematical impact check. No public PDF was fetched or reauthenticated.
