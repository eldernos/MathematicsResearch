# Reciprocal Stoneham coefficients and the binary reciprocal

**Paper proof.** Let $c\ge2$, $d_j=(c^j-1)/(c-1)$, $A(u)=\sum_{j\ge0}c^{-j}u^{d_j}$ and $G(u)=1/A(u)$, and write $G(cu)=\sum_{n\ge0}h_nu^n$. The integer sequences $h_n$ and $H_r=c^r[z^r]\sum_{c\nmid m}(1-G(z^m))$ have exact eventual periods modulo every $p^t$ with $p\mid c$. In particular their common minimal eventual period modulo $c^t$, for $c\ge3$, is $\mathrm{lcm}(2,c^{\max(0,t-c+1)})$, and the first index of the $H_r$ cycle is exactly $2t-1$. For $c=2$ the period modulo $2^t$ is $2^{\max(0,t-2)}$.

**Paper proof.** The Lambert generating function has the unit circle as a natural boundary for every $c\ge2$. Its value $C_{3,2}$ at $1/4$ remains **Open** for irrationality. A separate Stoneham prefix argument gives the binary reciprocal $1/\alpha(2,3)$ a run bound $N/2+O((\log N)^2)$ after position $N$. Its normality remains **Open**.

The inputs are the [Phase 27 Track C note](../phase27/reciprocal-stoneham-and-algebras.md), the [Priority #5 reciprocal section](../../NormalityChecker/ExpansionArchitecture.lean), and the [GF-58 and GF-61](../../docs/registry/GF.toml) and [ST-11](../../docs/registry/ST.toml) entries. New statements carry the labels **Paper proof**, **Finite certificate**, **External input** or **Open**. Cross-model review is not independent human peer review. Finite digit measurements have finite scope.

## C1. The lifted root, exact period and exact starting index

**Paper proof.** Fix $p^e\parallel c$, $t\ge1$, $R=\mathbb Z/p^t\mathbb Z$, and put

```math
s=e(c-1),\qquad k=\left\lfloor\frac{t-1}{e}\right\rfloor,\qquad
A_t(u)=1+u+\sum_{j\ge2,\ e(d_j-j)<t} a_j u^{d_j},\quad a_j=c^{d_j-j}\bmod p^t.
```

The weights $w_j=e(d_j-j)$ increase strictly because $w_{j+1}-w_j=e(c^j-1)$. Each retained $a_j$ is nonzero. Let $D_t=\deg A_t$, including $D_t=1$ when $t\le s$. Formal coefficient comparison gives $h_0=1$ and $h_n=-\sum_{j\ge1,\ d_j\le n}c^{d_j-j}h_{n-d_j}$, so $h_n\equiv(-1)^n\pmod c$. The sequence modulo $p^t$ satisfies that recurrence with the retained lags only, of depth $D_t$ with maximal lag present, using $h_i=0$ for $i<0$. This describes a recurrence from the first coefficient. On the cycle its depth is one.

Reduction modulo $p$ gives $A_t(u)=1+u$. For a solution $x$ modulo $p^i$, $1\le i<t$, one has $A_t(x+p^i y)\equiv A_t(x)+p^i y A_t'(x)\pmod{p^{i+1}}$. The derivative is $1\pmod p$, so exactly one choice of $y\pmod p$ lifts the solution. This proves compatibility and uniqueness of the roots $r_t$. Every $r_t$ is a unit. Put $\lambda=r_t^{-1}$. Polynomial division by the monic polynomial $u-r_t$ gives

```math
A_t=(1-\lambda u)B,\qquad B(0)=1,\qquad B\equiv1\pmod p.
```

The degree of $B$ is exactly $D_t-1$ since the coefficient of $u$ in $1-\lambda u$ is a unit. For $i\ge1$, back substitution from the highest degree gives

```math
[u^i]B=-\sum_{j:\ d_j>i}a_j r_t^{d_j-i}.
```

Here the sum runs over retained $j\ge2$, since $i\ge1$. In particular every coefficient of $B-1$ is divisible by $p^s$. Set

```math
C=\sum_{i=0}^{t-1}(1-B)^i=\sum_{i=0}^{\lfloor(t-1)/s\rfloor}(1-B)^i,
\qquad K=C(r_t).
```

The telescoping product gives $BC=1$ in $R[u]$, and $K\equiv1\pmod p$ is a unit. Thus $G(cu)=C/(1-\lambda u)$ as a formal series over $R$. Write $D=\deg C$. Coefficient extraction gives $h_n=K\lambda^n$ **at every $n\ge D$**, including $n=D$. Alternatively divide $C-K$ by $1-\lambda u$. If $D>0$ the quotient has degree exactly $D-1$ with leading coefficient $-[u^D]C/\lambda\ne0$. This is the polynomial difference between $G(cu)$ and $K/(1-\lambda u)$, so the geometric formula fails at $D-1$. If $D=0$, it holds at all $n\ge0$.

Any eventual period $P$ has $\lambda^P=1$ by comparison at sufficiently large indices and cancellation of units. Conversely the order of $\lambda$ is a period on the geometric tail. If a period started at an earlier index, translation by a sufficiently large multiple of $P$ would force agreement with the tail formula there as well. The **minimal onset** is therefore exactly $N_h=\deg C$. The following bounds hold, with all degrees taken after reduction in $R$:

```math
N_h\le\min\left\{\left\lfloor\frac{t-1}{s}\right\rfloor(D_t-1),
\left\lfloor\frac{ck}{c-1}\right\rfloor\right\}.
```

For the second bound, a contribution from lag $d_j$ to a factor of $1-B$ has degree at most $d_j-1$ and weight $e(d_j-j)$. Since $d_j-1\ge c(j-1)$, one has $(c-1)(d_j-1)\le c(d_j-j)$, with equality exactly at $j=2$. A surviving product has total weight at most $t-1$. If $D_t\le c+1$, the only possible nonlinear lag is $d_2=c+1$, and the top term in the highest surviving power is unique and nonzero. Hence in that range $N_h=c\lfloor k/(c-1)\rfloor$. For $c=2$ the same top-degree argument works at every precision. Degree $2(t-1)$ uses $t-1$ copies of the degree-two term from $j=2$ and has no competing product of weight below $t$. Thus $N_h=2(t-1)$ for all $t\ge1$. The finite polynomial recipe gives the exact onset also when several lags survive for general $c$.

### Root valuation and order

**Paper proof.** For an integer polynomial, $A_t(x)-A_t(y)=(x-y)E(x,y)$ with $E(x,y)\equiv1\pmod p$. The first nonzero term at $-1$ has weight $s$ and coefficient $c^{c-1}(-1)^{c+1}$. Consequently $r_t+1\equiv0\pmod{p^{\min(s,t)}}$, and $v_p(r_t+1)=s$ when $t>s$. Here and below a valuation of a residue means a valuation strictly below the working precision, in which case it is independent of the representative. Equivalently the exact valuation holds for the compatible lift. At smaller precisions the stated congruences are the applicable statements.

For $c=2$ the evaluation $A(2)$ is in the $2$-adic sense. The first terms of $A(2u)$ are $1+u+2u^3+16u^7$, and the remaining weights start at $11$. Therefore $A(2)\equiv4\pmod8$ and $A(2)\equiv4\pmod{16}$, so $v_2(A(2))=2$. Evaluation of the same divided difference at $r_t$ and $1$ gives $r_t\equiv1\pmod{2^{\min(t,2)}}$, and $v_2(r_t-1)=2$ for $t>2$. At $t=1$ the entire reciprocal sequence is constant. At $t=2$ the cycle is constant, with its exact starting index $2$ as above.

For completeness, if $x=1+p^a v$ with $p\nmid v$, and $a\ge1$ for odd $p$ or $a\ge2$ for $p=2$, the binomial expansion of $x^p-1$ has its first term of exact valuation $a+1$ and every remaining term of valuation at least $a+2$. If $m$ is positive and prime to $p$, the first term of $x^m-1$ has valuation $a$ and every remaining term has valuation at least $2a$. Induction on the $p$-part of the exponent gives $v_p(x^m-1)=a+v_p(m)$ for every $m\ge1$. The order of the inverse of a unit equals the order of that unit. For odd $p$, $-r_t$ has principal-unit valuation $s$ and $r_t\equiv-1\pmod p$, so the exponent must be even and must have $p$-part at least $p^{(t-s)_+}$. For even $c\ge4$, $s\ge3$, so at sufficiently high precision $v_2(r_t-1)=1$ and $v_2(r_t^2-1)=s+1$. An exponent must be even for $t\ge2$, as $r_t\equiv-1\pmod4$. Applying the binomial result to $r_t^2$ gives the required even order. All uses of high precision can be proved by computing a compatible root at precision $\max(t,s+2,3)$ and reducing it.

The exact local formula, with $x_+=\max(x,0)$, is

```math
T_c(p,t)=
\begin{cases}
2p^{(t-s)_+} & p\text{ odd},\\
2^{(t-2)_+} & c=2,\\
1 & p=2,\ c\ge4,\ t=1,\\
2^{1+(t-s-1)_+} & p=2,\ c\ge4,\ t\ge2.
\end{cases}
```

For $c=p$ odd this is $2p^{(t-p+1)_+}$, and for $1\le t\le p-1$ the sequence is exactly $(-1)^n$ from $n=0$. For arbitrary supported moduli combine the local periods by least common multiple and the local onsets by maximum. In particular modulo $c^t$ for $c\ge3$ the formula is $\mathrm{lcm}(2,c^{(t-c+1)_+})$. The odd-prime factors follow by substituting local precision $e_p t$. When $c$ is even, the $2$-part is $2^{\max(1,e_2(t-c+1))}$, including $t=1$ because either $v_2(c)\ge2$ or an odd prime supplies the factor $2$.

### Lean 4 blueprint for H1

**Paper proof.** This is a finite-ring specification and proof order. Use `stonehamLag`, `recipCoeff_succ`, `recipCoeff_modEq` and `lambertCoeffInt` from `ExpansionArchitecture`. The following are intended declaration shapes. `finiteA` has parameters `c p t`, and the coefficients in each signature are taken in `ZMod (p ^ t)`.

```lean
-- Use Mathlib's Polynomial, PowerSeries and ZMod.
-- The bound d_j - j >= j - 1 discards every j > t when p | c.
def finiteA (c p t : ℕ) : Polynomial (ZMod (p ^ t)) :=
  1 + ∑ j ∈ Finset.Icc 1 t,
    Polynomial.C ((c : ZMod (p ^ t)) ^ (stonehamLag c j - j)) *
      Polynomial.X ^ stonehamLag c j

def EventuallyPeriod {S : Type*} (a : ℕ → S) (P : ℕ) : Prop :=
  0 < P ∧ ∃ N, ∀ n ≥ N, a (n + P) = a n

-- For hc : 2 ≤ c, hp : p.Prime, hpc : p ∣ c, ht : 0 < t:
-- root_exists_unique : ∃! r : ZMod (p ^ t), (finiteA c p t).eval r = 0
-- root_isUnit : IsUnit r
-- root_factor : finiteA c p t = (1 - C λ * X) * B ∧ B.coeff 0 = 1
-- geom_inverse : B * (∑ i ∈ Finset.range t, (1 - B)^i) = 1
-- tail_formula (hn : Cpoly.natDegree ≤ n) :
--   (recipCoeff c n : ZMod (p ^ t)) = λ^n * Cpoly.eval r
-- onset_sharp (hD : 0 < Cpoly.natDegree) :
--   at n = Cpoly.natDegree - 1 the tail formula fails
-- eventual_period_iff : EventuallyPeriod (fun n => (recipCoeff c n : ZMod (p ^ t))) P ↔
--   0 < P ∧ orderOf λ ∣ P
```

1. Prove the weight cutoff and compute the mod-$p$ derivative from `stonehamLag_succ`. Prove the lift using integer representatives $x+p^i y$ with $0\le y<p$. The polynomial binomial congruence reduces existence and uniqueness to the equation $A_t(x)/p^i+y=0$ in `ZMod p`, with exact integer division applied to a chosen integer lift. Use casts through divisibility at each reduction. A representative coprime to $p$ is coprime to $p^t$, so use the corresponding `ZMod` unit construction and retain $\lambda$ as a unit when cancelling.
2. Divide by the monic `X - C r` and multiply the quotient by `-C r` to obtain $B$. Prove its coefficient formula by descending induction. For the geometric inverse, expand the finite telescoping sum and prove $(1-B)^t=0$ coefficientwise using integer multiples of $p$. This needs no domain hypothesis on the polynomial ring.
3. Build the series with coefficient `fun n => (recipCoeff c n : ZMod (p ^ t))`. Use the recurrence to show its product with the polynomial series is $1$. The series of $1-\lambda X$ has inverse with coefficients $\lambda^n$, by the two-term convolution. For onset sharpness multiply the quotient of $C-K$ by $1-\lambda X$ and compare its highest nonzero coefficient using the invertible linear coefficient. With the geometric formula, eventual periods reduce to powers of the unit, and CRT yields the composite statement.
4. State valuations for an integer representative at precision greater than the claimed valuation, or replace each exact valuation by a pair of divisibility and nondivisibility statements. The binomial proof above then gives the order formulas through integer modular equalities. For `lambertCoeffInt`, isolate the summand at $n=r$ and compare the remaining weights as in C2. This blueprint has no dependency on $p$-adic completions.

## C2. Transfer to the normalized Lambert coefficients

**Paper proof.** For $r\ge1$ let $c_r=-\sum_{n\mid r,\ c\nmid r/n}g_n$, where $g_n=c^{-n}h_n$. Then

```math
H_r=-h_r-\sum_{n\mid r,\ n<r,\ c\nmid r/n}c^{r-n}h_n.
```

For a proper divisor $n$, $r/n\ge2$, so $r-n\ge\lceil r/2\rceil$. In particular $H_r=-h_r\pmod{c^t}$ already at $r\ge2t-1$. More precisely, let $q_0$ be the least divisor of $r$ greater than $1$ with $c\nmid q_0$. If there is none, $H_r=-h_r$ as integers. Otherwise the unique lowest-valuation term is the one at $n=r/q_0$, since all $h_n$ are units at $p\mid c$ and the powers $r-n$ are strictly ordered. Thus

```math
v_p(H_r+h_r)=e(r-r/q_0).
```

In particular $e\lceil r/2\rceil\ge t$ suffices modulo $p^t$. When $c=2$ the admissible quotient has to be odd and is at least $3$. This identity also gives the exact pointwise test for any growing precision $t=t(r)$.

### Exact onset and residue laws

**Paper proof.** For $c\ge3$, let $k=\lfloor(t-1)/e\rfloor$. If $k\ge1$ the largest possible index where the correction survives modulo $p^t$ is $2k$. At that index, quotient $2$ is admitted, and its unique smallest weight is $ek<t$. By C1 $N_h\le\lfloor ck/(c-1)\rfloor\le2k$, so at $2k$ the $h$ sequence already agrees with the geometric tail. For $k=0$ the correction always vanishes, and $h$ is geometric from $0$. This proves $N_H=2k+1$ for $c\ge3$, counting $H$ from $1$. Modulo $c^t$ it gives $N_H=2t-1$.

For $c=2$, write $k=t-1$. If any proper correction survives, its last index is $3\lfloor k/2\rfloor$, from quotient $3$. The last $h$ transient is at $2k-1$ when $k\ge1$. For $k=1$ and $k\ge3$, this is strictly later than the correction, so $N_H=2k$ there. At $t=1$ the onset is $1$. At $t=3$ the two last indices coincide. Modulo $8$, $r_t=\lambda=5$, $K=5$, $h_2=1$, $h_3=-3$, $H_2=-1$, and $H_3=-1$. The Lambert sequence coincides with $-K\lambda^r$ at $3$ and differs at $2$, giving the exceptional onset $3$. In all cases $N_H$ is the first index at which the geometric cycle applies forever, since any eventual repetition translates earlier indices into that cycle. From $r=N_H+1$ onward the order-one recurrence is $H_r=\lambda H_{r-1}$, which is minimal among homogeneous depths since the values are units. Applying CRT gives the corresponding recurrence modulo any product of the supported prime powers.

Each residue in the local cycle $-K\langle\lambda\rangle$ occurs exactly once per minimal period, and all other residues have frequency zero. For $h$ use $K\langle\lambda\rangle$. The subgroup is explicit:

- For odd $p$, the union of the residue classes $\pm1$ modulo $p^{\min(t,s)}$. The order of $-\lambda$ is the cardinality of the principal kernel, so it generates that kernel.
- For $c=2$, the kernel of reduction to $2^{\min(t,2)}$, by the same order and cardinality argument.
- For even $c\ge4$ at $p=2$, the classes $1$ and $\lambda$ modulo $2^{\min(t,s+1)}$. Powers of $\lambda^2$ exhaust the principal kernel at this precision. At $t=1$ the two classes coincide.

For a tuple of local orbit values across coprime supported moduli, let $a_i\bmod T_i$ be the unique time phase for each target, measured from a common starting index after the transients. The tuple occurs if and only if $a_i\equiv a_j\pmod{\gcd(T_i,T_j)}$ for all $i,j$. Indeed this is precisely the compatibility condition for the generalized CRT on the time index, obtained by matching the residues at each prime power dividing the $T_i$. Each compatible tuple occurs once per global cycle, so it has limiting frequency $1/\mathrm{lcm}_i T_i$. This also shows why pairwise coprimality of the coefficient moduli does not imply independence of their phases. A window wholly within the cycle differs from its expected count for any one tuple by less than one occurrence, by counting the appropriate arithmetic progression.

Under moving precision the bounds are pointwise. For example, $t(r)\le1+e\lfloor(c-1)r/c\rfloor$ guarantees the geometric formula for $h_r$, and $t(r)\le1+e\lfloor(r-1)/2\rfloor$ guarantees it for $H_r$. For $c=2$ one can use the sharper onset above directly. The roots, inverses, and $K$ reduce compatibly because the truncated $A_t$, its factorization and the polynomial inverse do. For growing $t$, cycle periods eventually grow exponentially in $t$, so a linear onset does not give a whole cycle in a window of comparable length. These are coefficient residue laws. Real radix digits require a carry analysis, and fixed-modulus periodicity alone gives neither irrationality nor a real digit law for $C_{c,b}$.

## C3. The Lambert function and the value at $1/4$

### Exact identities and the Mahler input

**Paper proof.** Write $\alpha(b,c)=\sum_{j\ge1}c^{-j}b^{-c^j}$, $f=1-G$, $L(z)=\sum_{c\nmid m}f(z^m)$, where $m\ge1$, and $z_0=b^{-(c-1)}$. For $|z|<1$, $A$ is nonvanishing because $|A(z)-1|\le |z|/(c-1)<1$. The Taylor series for $G$ converges there. On every smaller closed disc one can sum $\sum_m\sum_{n\ge1}|g_n||z|^{mn}$ using $\sum_m|z|^{mn}\le |z|^n/(1-|z|)$. Hence

```math
L(z)=-\sum_{n\ge1}g_n\left(\frac{z^n}{1-z^n}-\frac{z^{cn}}{1-z^{cn}}\right)
=\sum_{r\ge1}c_r z^r.
```

These identities include $c=b=2$. Exactly,

```math
A(z_0^m)=1+b^m\alpha(b^m,c),\qquad
G(z_0^{cm})=\frac{1}{c b^{cm}\alpha(b^m,c)},\qquad
C_{c,b}=L(z_0)=\sum_{c\nmid m}\frac{b^m\alpha(b^m,c)}{1+b^m\alpha(b^m,c)}.
```

The second identity follows by splitting the first term of $\alpha(b^m,c)$. Also $A(u)=1+(u/c)A(u^c)$ gives the degree-one Riccati law

```math
G(u)=\frac{cG(u^c)}{cG(u^c)+u},\qquad
G(u^c)=\frac{uG(u)}{c(1-G(u))}.
```

The latter map has determinant $cu$, which is nonzero at each iterate of a nonzero algebraic point in the unit disc. An elementary proof of irrationality at $z_0$ is already available from Stoneham prefixes. The prefix with denominator $c^K b^{c^K}$ has positive error less than twice the next summand, eventually below $1/(v c^K b^{c^K})$ for any fixed candidate denominator $v$. Thus $\alpha(b,c)$ and its rational Möbius image $G(z_0)$ are irrational.

**External input.** Coons, *An arithmetical excursion via Stoneham numbers*, Appendix A, Corollary A.3, gives transcendence of $\sum_{j\ge1}c^{-j}\xi^{c^j}$ for every algebraic $0<|\xi|<1$, via Mahler's theorem as presented by Nishioka. For any algebraic $0<|u|<1$ choose $\xi^{c-1}=u$ and use $\xi A(u)=\xi+\sum_{j\ge1}c^{-j}\xi^{c^j}$. Thus $A(u)$ and $G(u)$ are transcendental there. For $c\ge3$, $G(z_0)$ has irrationality exponent $c$ by the GF-61 prefix estimate and Möbius invariance. [Coons, Appendix A](https://doi.org/10.1017/S1446788713000682) · [Nishioka's monograph](https://doi.org/10.1007/BFb0093672) · [GF-61 proof](../phase27/reciprocal-stoneham-and-algebras.md#21-prefix-arithmetic-and-exact-irrationality-exponents)

### The natural boundary

**Paper proof.** For $c\ge3$ use $\sum_{n\ge1}|g_n|\le1/(c-2)$. This follows by summing the absolute coefficient recursion and bounding the sum of the nonconstant coefficients of $A$ by $1/(c-1)$. For a primitive $q$-th root of unity $\xi$, dominated convergence in the Lambert expansion gives

```math
R_q=\lim_{\rho\uparrow1}(1-\rho)L(\rho\xi)
=-\sum_{q\mid n}\frac{g_n}{n}+\sum_{q\mid cn}\frac{g_n}{cn}.
```

The domination is $(1-\rho)\rho^m/|1-\rho^m\xi^m|\le1/m$, and the limit of each summand vanishes unless $q\mid m$. Define $b_n=g_n/n-\mathbf1_{c\mid n}g_{n/c}/n$. Then $R_q=-\sum_{q\mid n}b_n$ and $\sum_n\tau(n)|b_n|<\infty$ because $\tau(n)\le n$, with $\tau$ the divisor count. Möbius inversion on multiples therefore gives $b_q=-\sum_{j\ge1}\mu(j)R_{qj}$ by absolute rearrangement and $\sum_{j\mid n}\mu(j)=\mathbf1_{n=1}$. If all large $R_q$ were zero, all large $b_q$ would be zero. But for $q\equiv1\pmod c$ one has $b_q=g_q/q\ne0$ by the unit congruence.

Primitive roots of any unbounded sequence of orders are dense. In an interval of angles of normalized length $\delta>0$, inclusion-exclusion counts $\delta\varphi(q)+O(2^{\omega(q)})$ fractions with coprime numerator. The ratio $\varphi(q)/2^{\omega(q)}$ tends to infinity, since its prime-power factors are $p^{a-1}(p-1)/2$, all at least one except for $2^1$, and a bounded product permits only finitely many primes and exponents. Thus the infinitely many orders with $R_q\ne0$ give a dense set of singularities.

For $c=2$ put $a_n=(-1)^n g_n$. All $d_j$ for $j\ge1$ are odd, so $G(-z)=1/(1-\sum_{j\ge1}2^{-j}z^{d_j})$ and $0<a_n\le1$. Positivity follows from the lag-one term in the renewal recursion, and the upper bound follows by induction using $\sum_j2^{-j}=1$. Since $\sum_j2^{-j}d_j=\infty$, the difference quotient of $1-\sum_j2^{-j}\rho^{d_j}$ divided by $1-\rho$ tends to infinity by taking arbitrary finite partial sums. It follows that $(1-\rho)\sum_{n\ge0}a_n\rho^n\to0$. Now

```math
-L(-z)=\sum_{n\ge1}\frac{a_n z^n}{1-z^{2n}}.
```

At a primitive root $\xi$ of odd order $q$, the terms with $q\nmid n$ have denominators uniformly bounded away from zero for fixed $q$ and $0<\rho<1$ along $z=\rho\xi$. Their contribution after multiplying by $1-\rho$ tends to zero by the previous limit. The terms with $q\mid n$ are nonnegative real along that radius, and the $n=q$ term alone has normalized limit $a_q/(2q)>0$. This proves singularity at each such $\xi$ for $L(-z)$ and hence a dense set of singularities for $L(z)$.

For every $c\ge2$, $L$ is therefore transcendental over $\mathbb C(z)$. Indeed an algebraic branch can fail to continue only at the finite set comprising zeros of the leading coefficient and discriminant of a squarefree defining polynomial, by the analytic implicit function theorem. In particular $L$ has radius exactly one and $L(cx)=\sum_r H_r x^r$ has its natural boundary at radius $1/c$.

### Irrationality routes and their limits

**Paper proof.** Put $B=b^{c-1}$ and $M=cB$. In the real series $C_{c,b}=\sum_{r\ge1}H_r/M^r$, for every $p\mid c$, the terms have valuation $-r v_p(M)$, so they fail to tend to zero $p$-adically. For $p\mid b$, $p\nmid c$, use $0<|H_r|\le c^r/(c-2)$ for $c\ge3$ and $0<|H_r|\le r2^r$ for $c=2$. These follow from the bounds on the $g_n$ in the boundary proof. Here $p^{v_p(M)}>c$, so $v_p(H_r)-r v_p(M)\to-\infty$. For $p\nmid M$, convergence is equivalent to $v_p(H_r)\to+\infty$, by the nonarchimedean Cauchy criterion. A prime dividing an individual $H_r$ gives no such estimate. In the target $M=12$ this rules out the termwise series in both $\mathbb Q_2$ and $\mathbb Q_3$.

For the usual single-prefix approach write $E_n=M^n(C_{c,b}-\sum_{r\le n}H_r/M^r)$. If $C_{c,b}=u/v$, then $vE_n$ is an integer. But the boundary proof gives $\limsup |H_r|^{1/r}=c$. The displayed coefficient bounds give $\limsup |E_n|^{1/n}\le c$, and $H_{n+1}=M E_n-E_{n+1}$ forces the reverse inequality. Thus the scaled tails have exact limsup growth $c$ and grow exponentially on a subsequence. This rules out convergence to zero of the unmodified scaled tails. It leaves open a specially engineered small-tail subsequence or different approximants.

The direct Erdős divisor-gap criterion at $1/M$ requires a block of coefficients divisible by increasing powers of $M$. Every $H_r$ is a unit at all $p\mid c$, so even the first divisibility requirement is impossible. At $1/B$ the unnormalized coefficients $c_r$ have growing denominators. Neither argument handles a method based on cancelling several signed carries. Borwein's explicit rational forms use the one-step identity for $\sum_{n\ge1}x/(q^n-x)$ under $x\mapsto qx$ and do not apply to the reciprocal Stoneham weights. [Duverney, criterion and Borwein comparison](https://danielduverney.fr/documents/theorie-des-nombres/TokyoNT.pdf) · [Borwein's paper](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/on-the-irrationality-of-certain-series/2C16AFBB2ECE3A21B3F32EA727FB7F11)

The elementary Mahler identity for the unrestricted sum is $U(z)-U(z^c)=L(z)$ with $U(z)=\sum_{m\ge1} f(z^m)$. Termwise use of the Riccati law gives $L(z)=\sum_{c\nmid m}z^m/(cG(z^{cm})+z^m)$. This leaves infinitely many distinct index orbits $m,c m,c^2m,\ldots$. The identities supply no finite system for unscaled $L$. In the normalized variable there is a direct impossibility result. If $F(x)=L(cx)$ satisfied a homogeneous linear $k$-Mahler equation with polynomial coefficients for any integer $k\ge2$, normalize the earliest shift to index zero. This normalization follows by writing each coefficient polynomial in residue classes of powers modulo $k^j$ when the earliest index is $j$, and selecting a nonzero residue-class component of that coefficient. The positive shifts are analytic for $|x|<(1/c)^{1/k}$, so the equation would extend $F$ meromorphically past its radius except at the finitely many zeros of the zeroth coefficient. More generally a polynomial equation for $F(x)$ whose coefficients are rational expressions in $x$ and positive shifts $F(x^{k^i})$ cannot survive substitution of those shifts as a nonzero polynomial. Such a polynomial would make $F$ algebraic over meromorphic functions on the larger disc. Take its squarefree part over that field. On the compact boundary circle of $F$, the coefficients, leading term and discriminant have only finitely many poles or zeros relevant to continuation, and the implicit function theorem extends the branch across the remaining points. Both conclusions contradict the natural boundary. The argument leaves open equations for unscaled $L$. Natural-boundary transcendence of a function alone gives no transcendence statement at an interior point, and specialization theorems require a functional system and a regular point. [Adamczewski–Faverjon on Nishioka's theorem](https://doi.org/10.5802/crmath.458) · [Bell–Bugeaud–Coons on Mahler approximation](https://doi.org/10.1112/plms/pdv016)

The coefficient and pointwise residue laws themselves admit a rational-value counterexample. Since $0<C_{c,b}<1$ by the positive grouped series and $1-G(z)\le z/(c-1)$ on $0<z<1$, take base-$B$ digits $d_r$ for $1-C_{c,b}$. The integer coefficients $H_r+c^r d_r$ have the exact same residues modulo $c^t$ for $r\ge t$, and the same geometric tail laws at their prescribed onsets. Their series evaluated at $1/M$ is $1$. The modification obeys the same exponential coefficient growth bound from above. Its exact carry structure can change the value with no change to the residue data at those precisions.

### Finite exclusion and Padé checks

**Finite certificate.** For the target, $|c_r|\le1$. If $S_N=\sum_{r\le N}H_r/12^r$, then $|C_{3,2}-S_N|\le1/(3\cdot4^N)$. Use the closed interval with these endpoints. Remove the common integer floor of both endpoints and invert, reversing the endpoints, until the interval contains an integer; then take its smallest integer and undo the common continued-fraction terms. This gives the minimum reduced denominator in the original interval. To see this, after the common terms a candidate reduced terminal fraction $a/d$ has $d\ge1$ and $a\ge a_0$, where $a_0$ is the first integer in the terminal interval. If the lower endpoint exceeds $a_0-1\ge0$, this uses $a>(a_0-1)d\ge a_0-1$. If the lower endpoint is $a_0$, the inequality is direct. Under the common continued-fraction prefix the denominator is $q a+q' d$ with $q,q'\ge0$, and the unimodular change preserves coprimality. So it is minimized at $(a_0,1)$. The enclosure is also cross-checked against the positive grouped sum by bounding each $A(z_0^m)$ between its truncation and that truncation plus a geometric majorant for its tail, and bounding the omitted outer tail by $\sum_{m>m_0}4^{-m}/2$.

```text
C_3,2: 0.0993541815541476848549125336141134335581... (N=384, shared interval CF terms=221)
C_3,2: all positive reduced denominators below 29787993949314621104959098188922677805948995463094208369038860207461225404092861326751481761798742861668624068156189 excluded
```

The same coefficient cutoff encloses the radial limits in the boundary proof using the remaining absolute $g_n$ mass divided by $N+1$, with a factor $1+1/3$ for the two sums. A negative sign below denotes a negative limit for the positive order given by its magnitude.

```text
C_3 Lambert radial limits, certified signed orders 1..16: [1, -2, -3, 4, -5, 6, -7, -8, -9, -12, 13, -14, 15]
```

**Paper proof.** There is a systematic shifted Hankel degeneracy modulo powers of $p\mid c$. For $s_0\ge N_H$ the matrix $(H_{s_0+i+j})$ factors modulo $p^t$ as the outer product of a geometric row and column, with unit entry at $(0,0)$. For a square of size $m$, subtract integer lifts of the corresponding multiples of row zero from the other rows. This proves that its determinant is divisible by $p^{t(m-1)}$. It does not control the real size of the determinant or the rational heights. A value irrationality criterion based on rational approximants $u_j/v_j$ would require, for example, $0<|v_j C_{3,2}-u_j|\to0$. Simply observing nonzero determinant or high order of formal cancellation does not prove that. The nonrationality of the series proves the infinite Hankel matrix has infinite rank over $\mathbb Q$. Indeed a dependence of a finite initial set of infinite columns would give a constant-coefficient recursion and a rational generating function, so no such dependence exists. This supplies nonsingular minors of arbitrarily large size without a bound on their evaluated Padé linear forms. [Hankel and Padé criteria in the presence of Mahler structure](https://doi.org/10.1093/imrn/rnv185)

**Finite certificate.** Set $H_0=0$ and solve the order-$j$ linear system to kill degrees $j,\ldots,2j-1$ of $Q(x)L(3x)$ with $Q(0)=1$. Take the lower degrees for $P(x)$ and evaluate $P/Q$ at $1/12$ as a reduced $u/v$. The determinant is that of the corresponding initial Hankel matrix in the column order used by the script. The exact enclosure separates each reported approximant from $C_{3,2}$ and decides whether $v|C_{3,2}-u/v|<1$ in the finite range.

```text
Pade orders 1..16: nonsingular=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
Pade orders 1..16: determinant v_3=[0, 1, 3, 8, 14, 18, 26, 36, 46, 59, 72, 88, 104, 123, 142]; 0 < v*error < 1 at [2, 3, 4, 5]
```

**Open.** The irrationality and real digit distributions of $C_{3,2}$ and of the general values $C_{c,b}$ remain unresolved here. The finite denominator cutoff and the singularities of $L$ are independent statements with different scopes.

## C4. A binary run bound from the next Stoneham term

**Paper proof.** Let $y=1/\alpha(2,3)$. For all $N\ge1$,

```math
\|2^N y\|\ge 2^{-N/2-O((\log(N+2))^2)}.
```

Here $\|x\|$ is distance to the nearest integer. Every constant binary run after position $N$ has length at most $N/2+O((\log(N+2))^2)$. This sharpens the $(3/2)N+O(\log N)$ Phase 27 estimate in base two. The proof uses a smaller-index norm of a scaled reciprocal, through one extra Stoneham term.

### Prefix separation with an auxiliary power of three

Let $\alpha=\alpha(2,3)$, $Q_k=3^k2^{3^k}$, $P_k/Q_k=\sum_{i=1}^k1/(3^i2^{3^i})$, and $\tau_k=\alpha-P_k/Q_k$. The prefix numerator is coprime to $6$, since its last summand over the common denominator has numerator $1$, and each other numerator is a multiple of $6$. For $k\ge2$ it is greater than $1$. One has $1<y<24$ and $0<\tau_k<2/(3^{k+1}2^{3^{k+1}})$, from the first summand and the geometric bound on the tail. Write $y_j=y/3^j$ and $\delta_j(N)=\|2^N y_j\|$. For $k\ge2$ and $N\le2\cdot3^k-5$, the distance of $2^N Q_k/(3^jP_k)$ from every integer is at least $1/(3^jP_k)$, since the denominator retains the odd factor $P_k$. Moreover

```math
3^jP_k\left|2^N y_j-\frac{2^N Q_k}{3^jP_k}\right|
=\frac{2^N Q_k\tau_k}{\alpha}<16\cdot2^{N-2\cdot3^k}\le\frac12.
```

Thus $\delta_j(N)>1/(2\cdot3^jP_k)\ge 2^{-3^k-2(j+k)-1}$, using $P_k<Q_k$ and $3<4$.

### Reduction to an earlier index

For a given $N\ge32$, choose the largest $k$ with $2\cdot3^k\le N+5$. Let $m=3^k$, $s=N+5-2m$, so $0\le s<4m$, $m\ge9$, and $4(s+1)\le3(N+1)$. Define $E=Q_k\tau_{k+1}$. Splitting the next term gives

```math
Q_k\alpha=P_k+\frac{1}{3\cdot2^{2m}}+E,\qquad 0<E<\frac{2}{9}2^{-8m}.
```

For an integer $a$ nearest to $2^N y_j$, write $d=a-2^N y_j$, $v=(j-k)_+$, and $j'=j+1-v=\min(j,k)+1$. Multiplying by $3^v Q_k\alpha$ and subtracting the $d$ contribution of the displayed middle term gives the identity

```math
3^v(P_k+E)d=I+2^{s-5}y_{j'}+3^v a E,\qquad
I=3^v a P_k-3^{k+v-j}2^{N+m}\in\mathbb Z.
```

The term $2^{s-5}y_{j'}$ gives a lower bound $2^{-5}\delta_{j'}(s)$ for its distance to an integer, because $\|32x\|\le32\|x\|$. The factor of $d$ is bounded above by $3^{\max(j,k)}2^m$, as $P_k+E<Q_k\alpha<Q_k$. The perturbation $3^v|a|E<2^{3+2J+N-8m}$ whenever $0\le j\le J$, using $|a|\le25\cdot2^N$.

### Uniform induction

Fix a maximum index $N_*\ge32$ and set $J=1+\max\{k\ge0:2\cdot3^k\le N_*+5\}$. For $u\ge0$ let $\ell(u)$ be the least integer $l\ge0$ with $(4/3)^l\ge u+1$, and let $F(u)=40(J+1)(1+\ell(u))$. We prove simultaneously for $0\le j\le J$ and $0\le N\le N_*$ that

```math
\delta_j(N)\ge2^{-N/2-F(N)}.
```

For $N<32$ the prefix with $k=3$ gives this bound by prefix separation. For other $N$, $j'\le k+1\le J$, $s<N$, and $\ell(s)\le\ell(N)-1$, so the induction hypothesis applies and $F(N)-F(s)\ge40(J+1)$. Let $\Delta=4m-s$, so $N=6m-\Delta-5$.

- If $\Delta\le F(s)+4J+10$, apply prefix separation with $k+1$, valid since $N<6m-5$. Its exponent is bounded by $3m+4J+1=N/2+(\Delta+5)/2+4J+1\le N/2+F(N)$.
- If $\Delta>F(s)+4J+10$, then $(3/2)\Delta\ge F(s)+2J+4$. The perturbation is at most $2^{-6-s/2-F(s)}$ by substituting $N=s+2m-5$ above. The earlier norm term contributes at least $2^{-5-s/2-F(s)}$, leaving at least half of that. Dividing by the upper bound $2^{m+2J}$ on the factor of $d$ gives $\delta_j(N)\ge2^{-m-s/2-F(s)-6-2J}$. Since $m+s/2=(N+5)/2$, its exponent is again bounded by $N/2+F(N)$.

Taking $N_*=N$ and $j=0$ makes $F(N)=O((\log(N+2))^2)$ as required. A run of $L$ zeros or ones makes $\delta_0(N)\le2^{-L}$. If $t_i$ denotes a transition position, the resulting gap bound gives $t_{i+1}\le(3/2)t_i+O((\log(t_i+2))^2)$. For every $\epsilon>0$, this is eventually bounded by $(3/2+\epsilon)t_i$. Iteration and $\epsilon\downarrow0$ yield

```math
\chi_N(y;2)\ge\left(\frac{1}{\log_2(3/2)}-o(1)\right)\log_2 N.
```

A transition $01$ or $10$ corresponds to an orbit point $x\in[1/4,3/4)$. Its circular distance from its successor $2x\bmod1$ is $\min(x,1-x)\ge1/4$. A circular interval of length less than $1/4$ must omit at least one point of each such pair, and each index belongs to at most two pairs. An interval of length at least $1/4$ has positive discrepancy at most $3/4$. The negative discrepancy of an interval equals the positive discrepancy of its circular complement. This gives $1-D_N(y;2)\gg(\log N)/N$ for interval discrepancy. The transition estimate remains logarithmic, so it does not imply $D^+<1$.

### Relation to coefficient periodicity

**Paper proof.** In the dense expansion $y=24\sum_{n\ge0}h_n/192^n$, shifting the prefix through degree $n\ge1$ by $2^{6n}$ leaves exact reduced denominator $3^{n-1}$, since the scaled integer numerator before cancellation is $h_n\equiv(-1)^n\pmod3$. For $n\ge2$ its binary period is $2\cdot3^{n-2}$, via the binomial order proof applied to $2^2=4$. This property depends on the denominator. Refining the numerator modulo powers of $3$ with C1 cannot shorten that period. The Phase 27 dense-window obstruction still applies: the exponent $\mu(y)=3$ and the height bound $192^n$ give an upper bound linear in $n$ on the number of bits governed in the sense of absolute prefix error, while the period is exponential. The run bound above uses the separate sparse prefixes plus transfer to an earlier position. It requires no complete period from either kind of approximation. [GF-61 dense-window proof](../phase27/reciprocal-stoneham-and-algebras.md#35-the-dense-insertion-barrier-paper-proof-objective-4)

**Finite certificate.** The script checks the smaller-index identity at finite rational prefixes, the auxiliary separation inequalities and the stability of the displayed digit sample in a two-sided rational enclosure. The observed maximum has finite scope.

```text
Binary reciprocal prefix: digits=8000, transitions=3944, max observed run=15
```

**Open.** A sublinear run bound, positive asymptotic transition density, $D^+<1$, simple normality and full normality of this binary reciprocal remain unresolved here.

## C5. Rational images and the protected denominator

**Paper proof.** Let $R=P/Q\in\mathbb Q(X)$ be nonconstant in reduced form, with $P,Q$ integral after common scaling and degrees $a$ and $d_Q$. Let $d=\max(a,d_Q)$ and let $P^h,Q^h$ be the degree-$d$ homogenizations. Use the Stoneham prefixes $U_K/V_K$ with $V_K=c^Kb^{c^K}$ and $\gcd(U_K,bc)=1$. The denominator of $R(U_K/V_K)$ after reduction is $v_K$ for all sufficiently large $K$. By transcendence $Q(\alpha)\ne0$, and the prefix approaches $\alpha$.

Write $p_a,q_{d_Q}$ for the leading coefficients. For each prime $p\mid bc$ one has, for all sufficiently large $K$,

```math
v_p(v_K)=\max\big(0,(a-d_Q)v_p(V_K)+v_p(q_{d_Q})-v_p(p_a)\big).
```

In $P^h(U_K,V_K)$, take out $V_K^{d-a}$. The leading term $p_a U_K^a$ of the remaining expression has valuation $v_p(p_a)$, and for large $K$ every competing term has higher valuation from an additional $V_K$ factor. Do the same for $Q^h$ and subtract the numerator valuation, taking the positive part. This determines exactly what survives of the protected primes on ordinary prefixes. For $a<d_Q$ those primes eventually disappear from the denominator. For $a=d_Q$ the valuations stabilize. For $a>d_Q$ they grow at rate $a-d_Q$ in the prefix valuations.

There is also a prime-to-$bc$ cofactor of size $\asymp V_K^{d_Q}$ in $v_K$. To see this, $|Q^h(U_K,V_K)|\asymp V_K^d$. The part supported on $bc$ has size $\asymp V_K^{d-d_Q}$ by the same leading-term calculation before reduction. The common divisor of the two homogeneous values divides a fixed nonzero integer. Indeed $P^h,Q^h$ are coprime with no common projective root. In the two affine charts, Bézout identities for the dehomogenized polynomials, with denominators cleared and then homogenized, express fixed nonzero integer multiples of powers of each coordinate as linear combinations of $P^h,Q^h$. At $(U_K,V_K)$ a common divisor must divide both multiples, and the coordinates are coprime. This bounds cancellation by a fixed integer. The cofactor thus grows whenever $R$ has a genuine denominator. In the example $R=1/X$, the new cofactor is $U_K$, and the protected factors of $V_K$ move to the numerator.

For $d<c$ this cofactor gives a tractable restricted-denominator result for all genuine denominators. Let the radix $B$ have all its prime divisors in $bc$. Every constant run of $R(\alpha)$ after $N$ in base $B$ has length

```math
L\le\frac{cd}{c-d}N+O(\log(N+2)).
```

A run gives a rational $w$ with denominator dividing $(B-1)B^N$ and $|R(\alpha)-w|\le B^{-N-L}$. The prime-to-$bc$ cofactor of $v_K$ eventually exceeds $B-1$, so $w\ne R(U_K/V_K)$ for large $K$. Since $R$ is Lipschitz near $\alpha$, choose the least sufficiently large $K$ for which $(c-d)c^K\log b-(d-1)K\log c\ge N\log B+C$ for a fixed adequate constant $C$. The Stoneham tail bound then gives $|R(\alpha)-R(U_K/V_K)|\le1/(2(B-1)B^N v_K)$, using $v_K\ll V_K^d$. Rational separation gives the reverse bound $|R(\alpha)-w|\ge1/(2(B-1)B^N v_K)$. Hence $L\le d c^K\log b/\log B+O(K+1)$. Minimality of $K$ bounds $c^K\log b$ by $cN\log B/(c-d)+O(K+1)$ and $K=O(\log(N+2))$. This proof includes all nonaffine Möbius images, with the sharper base-two reciprocal bound proved separately in C4.

**Kernel-verified input.** ST-11 proves normality of every nonconstant rational-coefficient polynomial in the single generator when $c>2$ and $\gcd(b,c)=1$. This covers rational expressions that simplify to polynomials, including rational-affine maps of the polynomial images. [ST-11 proof and fixed-support estimate](../phase13/composite-polynomials.md#uniform-denominator-growth-and-the-normality-criterion)

**Paper proof.** If a rational function agrees at $\alpha$ with a polynomial in $\alpha$ over $\mathbb Q$, clearing denominators and using transcendence forces a polynomial identity. The prefix valuation statement above locates the obstruction to applying ST-11's fixed-prime-support short-orbit estimate to rational images of ordinary prefixes. With a genuine denominator, those prefixes acquire a growing prime-to-$bc$ part. Even when the projection at the protected primes is controlled, the full Weyl phase is the product of the protected and cofactor phases by CRT. A small exponential sum for the protected phase alone gives no bound for this product. The denominator computation leaves open schemes with different approximants or full-orbit estimates.

**Finite certificate.** For the listed families the denominator prime to $bc$ is exactly $V_K^{d_Q}+U_K^{d_Q}$, since the denominator has constant term one and is coprime to $U_KV_K$. The script checks the residual cofactor and the supported valuations directly from reduced rational evaluations.

```text
Rational image families checked: x^a/(1+x^d), (a,d)=(0,1),(1,1),(2,1),(4,2),(1,3)
```

**Open.** The analysis gives no new base-$b$ normality theorem for a genuine rational denominator at an ST-11 generator. In particular $R(X)=1/X$ remains open for $\alpha(2,3)$.

## Reproduction

**Finite certificate.** Run `python -B scripts/phase28_reciprocal_stoneham.py` from the repository root. The [script](../../scripts/phase28_reciprocal_stoneham.py) uses Python integers and `Fraction`. The tokenizer accepts integer numeric tokens only, and the AST audit rejects float and complex literals and conversions, floating-point math calls and true division. The checks cover local root lifts, polynomial inverses, onset failures, orbit supports, CRT phases, moving precision, the value and pole-limit enclosures, shifted and initial Hankel data, binary prefix arithmetic and rational-function denominators.

```text
Audit: AST and tokenizer passed (zero float literals, conversions, or true division).
A(2): mod 8 = 4, mod 16 = 4, mod 32 = 20
Local c=2, p=2, t=1..9 (T, N_h, N_H): [(1, 0, 1), (1, 2, 2), (2, 4, 3), (4, 6, 6), (8, 8, 8), (16, 10, 10), (32, 12, 12), (64, 14, 14), (128, 16, 16)]
Local c=3, p=3, t=1..6 (T, N_h, N_H): [(2, 0, 1), (2, 0, 3), (6, 3, 5), (18, 3, 7), (54, 6, 9), (162, 6, 11)]
Local c=4, p=2, t=1..9 (T, N_h, N_H): [(1, 0, 1), (2, 0, 1), (2, 0, 3), (2, 0, 3), (2, 0, 5), (2, 0, 5), (2, 4, 7), (4, 4, 7), (8, 4, 9)]
CRT c=6, t=7: local periods=[4, 18], T=36, N_H=13
CRT c=35, t=36: local periods=[50, 98], T=2450, N_H=71
Exact checks: local=10963, CRT=262, moving=10317, value=7, Pade=1708, runs=794, functions=215
Total exact checks: 24266
```
