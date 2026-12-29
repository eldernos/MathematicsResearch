# Binary Champernowne · A lower bound on the active span and exclusions for short kink sums

**Paper proof.** Suppose a reduced rational cut globally minimizes the binary profile below. Let $P$ be its doubling period, $d$ its odd denominator, $b$ the binary length of $d$, $w$ the width of the full active hull and $\nu_*$ the number of doubling visits strictly inside that hull.

* For squarefree $d$ we have $Pw+\nu_*>b/500$. In a full unit orbit this rules out the entire one-visit hull and in fact forces $2\nu_*+1>b/500$. For a proper subgroup, a one-visit hull would have to cross a long gap with **negative drift on the left and positive on the right**.
* For **any** one-visit pair (R2), the last kink time is at least $Q-P-6b-5$. In particular one kink cannot suffice for a proper subgroup or an even numerator. Section 3 gives the exact remaining rank and score conditions, including the case of further peaks outside the pair.
* For $d=r^e$ with $r$ prime and $e\ge2$, **every** distinct active pair (necessarily R4) needs at least two kinks. Section 4 also excludes a range of multiple-kink configurations and gives an independent restriction on the cell distance at the minimum visit count.

A one-visit **pair** need not span the entire active set. These results leave open both the general opposite-drift pair question and the existence of a rational minimizing cut. No change to Profile v2, no Lean claim and no benchmark change. Cross-model review is not independent human peer review.

## 1. Inputs and exact score normalization

Use terminating binary expansions, $Sx=\{2x\}$ and $y_+=\max(y,0)$. For $t,z\in[0,1]$ define

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad K(u,z)=\min(u,z)-uz,
~~~
~~~math
C(t,z)=\sum_{i\ge0}2^{-i}c_t(S^iz),\qquad
W(t,z)=\sum_{i\ge0}2^{-i}K(S^it,z),\qquad A=C-W .
~~~

Write $\Psi(t)=\max_z A(t,z)/(1+t)$, $Z(t)$ for its maximizing endpoints and $M=\min_t\Psi(t)$. In the paper arguments assume $t$ rational with $\Psi(t)=M$. We use the following inputs in succession.

| Input | Consequence used |
| --- | --- |
| [GF-650](../../phase91/Binary/README.md) | Localization, optimal action recursion, drift and uniqueness at each active tilt |
| [GF-661](../../phase92/Binary/README.md) | Two-sided word agreement, carry, cyclic count and opposite-drift cusp |
| [GF-673](../../phase93/Binary/README.md) | Rotation, transport and exclusion of purely preperiodic separation |
| [GF-682](../../phase94/Binary/README.md) | Four circular gaps at most $P+5$, $Q<4P$, no preperiod, early cyclic visit |
| [GF-692](../../phase95/Binary/README.md) | Closest result. Denominator restrictions and the two residues with their exact integer lift |

Write the reduced denominator initially as $2^p d$ with $d$ odd. The sweep period is $P=\mathrm{ord}_d(2)$ and the endpoint period $Q$ is the additive order of $1+t$ modulo 2. A positive $p$ would give $Q=2^{p+1}d\ge4d>4P$. Thus $p=0$, $t=a/d$, $Q=d$ for odd $a$ and $2d$ otherwise. Put $B=2^P-1$, $E=2^Q-1$. There are at least two active endpoints. They avoid all sweep visits $u_i=x_i/d=S^it$ and mesh points $j/P$. The drift $z-\#\{0\le i<P:u_i<z\}/P$ has both signs on $Z(t)$.

For $T=167809/520192$, $\eta=|t-T|>0$ the forward agreement length is

~~~math
N=\left\lfloor\frac{36}{66064384\eta}\right\rfloor
-\left\lfloor\log_2\frac{1}{100\eta}\right\rfloor-404\ge 67108864 .
~~~

All intermediate optimizing words off kinks agree with the reference on the first $N$ and last $N-40$ bits. We have $w\le2^{-N}$, $d>2^{N-1040384}$ and

~~~math
2^{50}t\in[363204619577674,363204619577687],\qquad
2^{50}Z(t)\subset[640229913544984,640229913545000].
~~~

For distinct active $z_l<z_s$ set $I=\{0\le i<P:z_l<u_i<z_s\}$ and $\nu=|I|$. GF-682 §5 gives some $i\in I$ with $P-i\ge N-40$. Only R2 ($\nu=1$) and R4 ($\nu\ge2$) remain. Write $C_I=\sum_{i\in I}2^{P-i}$. The two sweep supports of $-W$ have slopes $L_j=T_j/(Bd)$ and intercepts $-U_j/(Bd)$ where

~~~math
T_j=\sum_{i=0}^{P-1}2^{P-i}(x_i-d\mathbf1_{u_i>z_j}),\qquad
U_j=\sum_{u_i<z_j}2^{P-i}x_i.
~~~

Thus $\Delta T=dC_I$, $\Delta U\equiv\nu a\bmod d$, $T_j\equiv Pa\bmod d$ and $0<\Delta L\le2^{-39}$. With $G(L)=\max_z(C(t,z)+Lz)$ the score of a piece is $\mathcal S_j=G(L_j)-U_j/(Bd)$. The maximum of these scores is $(1+t)\Psi(t)$ by the supporting lines. Set $F=BdE(\mathcal S_l-\mathcal S_s)$.

### Exact reconstruction

Take $v=Q(1+t)/2$, $n=v^{-1}\bmod Q$, $X=2^n$, $\alpha=(3-7t)/5$ and $Y=(Q/2)(L-\alpha)$. The phase $(L-\alpha)\bmod 2$ advances by $1+t$ modulo 2. The intervals cut by $0,2t,4t,1+t,1+3t,2$ emit $1,0,1,0,0$. Let $N_j$ be the $Q$-bit integer emitted in cell $(j,j+1)$, most significant bit first. The localized starting tilts are in the first row. Write

~~~math
K_0=10B,\quad f=5Q/d,\qquad K_0Y_l=K_0j+b_0,\qquad K_0Y_s=K_0(j+D)+c_0 .
~~~

Both offsets lie strictly between zero and $K_0$, since active tilts avoid boundaries. In fact $K_0Y=fT_j-(Q/d)B(3d-7a)$ for the corresponding sweep integer, so $nb_0\equiv nc_0\equiv10P\bmod d$. We have $1\le D<1+Q/2^{40}$, $32(D+1)\le Q$. Write $N_l'=N_j$, $N_s'=N_{j+D}$, so $z_l=N_l'/E$ and $z_s=N_s'/E$.

Across boundary $j<i\le j+D$ put $m_i=(-ni\bmod Q)$, $e_i=Q-5-m_i$. The seam $01100\to10001$ stays inside the word by the agreement lengths. Hence the jump in word integers is $5\cdot2^{e_i}$ and $\Delta N'=N_s'-N_l'=5\sum_i2^{e_i}$. Integrating the step slopes $N_i/E$, once by cells and once by their jumps, gives

~~~math
fF=fE\Delta U-K_0\sum_{i=j}^{j+D-1}N_i+b_0N_l'-c_0N_s',
~~~
~~~math
F=E\Delta U-dC_I N_l'
-\sum_{i=j+1}^{j+D}\left[5T_s-B(3d-7a+10di/Q)\right]2^{e_i}. \tag{1}
~~~

The brackets are positive. In particular $F$ is an integer. Put $h=\gcd(P,Q)$, $g=2^h-1$ and $\ell=\gcd(B,E/g)$. Transport gives $32(X-1)N_i\equiv5X^{i+1}\bmod E$. Applying it to the first sum, and expanding the second, gives residues modulo $E$ and $Bg$ respectively,

~~~math
32f(X-1)^2 F\equiv-5X^{j+1}
\left[X^D(K_0-c_0+c_0X)-(K_0-b_0+b_0X)\right]\pmod E,
~~~
~~~math
F\equiv E\Delta U-T_sN_s'+T_lN_l'
+B\left[(3d-7a)\Delta N'/5+(10d/Q)J_1\right]\pmod{Bg},
~~~
~~~math
J_1\equiv\sum_{i=j+1}^{j+D}i\,2^{((ni-5)\bmod h)}\pmod g.
~~~

Here $4\nmid Q$ and $\gcd(n,Q)=1$, so the first coefficient is invertible. The second residue reduced modulo $d$ gives $F\equiv a(\nu E-P\Delta N')$. Combining both residues gives a representative $R_*$ modulo $L_*=BE/\ell$ since $\gcd(E,Bg)=g\ell$. In (1) keep only kinks with $m_i< b+\mathrm{bits}(\ell)+2$ to form $F_0$. Distinct times and $\Delta L\le2$ bound the omitted positive sum by $(5/8)Bd\,2^{Q-b-\mathrm{bits}(\ell)-2}<L_*/4$. Thus with least nonnegative remainder

~~~math
F=F_0-((F_0-R_*)\bmod L_*). \tag{2}
~~~

### Why the denominator restrictions persist

The index $J=\varphi(d)/P$ is at most three, and equals one for even $a$. With two distinct primes it must be two and $a$ odd, since the least common multiple of the prime-power totients loses at least one factor two per additional prime.

For $d=3^e$ put $H=3^{e-1}$. Cubing successively from $4$ gives $P=2H$ and $2^H\equiv-1\bmod d$. Pairing complementary visits modulo $2^H-1$ reduces $T_j/d$ to the binary mask of $1-z_j<u_i<z_j$ on $0\le i<H$, with exponent $-i\bmod H$. This modulus divides both $B,E$ and is coprime to $d$. The sweep residue at zero and transport rotate one mask to the other since $N_l'$ is a unit modulo $E$. The masks are nonconstant by the full orbit and localization. Nesting and an intervening visit strictly increase the number of ones, a contradiction for either parity and every $\nu$.

For $d=r^e$, $e\ge2$, $r>3$ prime, put $H=r^{e-1}$. Then $H\mid P$, while $r\nmid E$ since the order modulo $r$ cannot divide $2r^e$. Thus $H\mid\nu$ by (1) modulo $d$, so $H-1<d\,2^{-N}$ and $r>2^{N-1}$. For R2 this leaves only primes and the two-prime case. In the latter case write the primes as $r<s$. The order modulo $r$ is greater than one and coprime to $d$, hence $r\nmid P$ by the singleton count. Since $P=\varphi(d)/2$, $r$ occurs once and $r\nmid s-1$. The same order argument now applies to $s$. Thus in R2 $d$ is squarefree and $\gcd(P,d)=1$.

## 2. A finite perturbation bound for the entire active hull

Let $z_0=\min Z(t)$, $w=\max Z(t)-z_0$ and $\nu_*=\#\{0\le i<P:z_0<u_i<z_0+w\}$. Define

~~~math
D_m(z)=mz-\#\{0\le i<m:u_i<z\}.
~~~

**Claim.** For every integer $8P\le m\le10P$,

~~~math
|D_m(z_0)|\le10(Pw+\nu_*)+120+b/20. \tag{3}
~~~

The choice of a finite scale matters. At arbitrarily small scales the opposite drifts already give a strict local minimum.

**Score separation.** Every piece score lies on the grid with denominator $2^{44}BdE$, even outside the active tilt interval. Indeed $|L|\le2$ and the [GF-650 recursion](../../phase91/Binary/README.md#a2-an-exact-branch-recursion) translates the state by $1+t-k$ for $k=0,4,2$ with doubled immediate rewards $0,L+1+t,L+1-t$, respectively. From below or above the invariant interval $[\alpha+1+t-4,\alpha+1+t]$ it enters within four steps by the threshold rule. With fixed tie breaking, compare the trajectory there with its $Q$-step translate. They have equal phases and synchronize within 40 steps by GF-650. The rewards have denominator dividing $Bd$ and repeat thereafter with period dividing $Q$. Summing with weights $2^{-i-1}$ proves the grid claim. In the localized interval (1) gives the sharper grid without the initial factor.

For each sign let $\delta=\pm2^{-m}$ and choose any optimizer $z$ at $t+\delta$. The change in $C$ has magnitude at most $2|\delta|$. The first $m$ sweep summands each change by at most $|\delta|$, by periodic Lipschitz continuity in the first variable. The remaining change is at most $2^{-m-1}$. Since $t$ minimizes $\Psi$ and $0<M<1$,

~~~math
0\le (1+t)M-A(t,z)\le (m+4)2^{-m}=:\epsilon_m .
~~~

Take any sweep piece at $t$ containing $z$. Its score lies within $\epsilon_m$ of the top, hence equals the top by the grid bound. Indeed $\epsilon_m<1/(2^{44}BdE)$ since $Q<4P$, $d<4P$ and $P>2^{66068478}$. Its optimizer $z'$ is active, so its tilt $L$ is in an open cell of §1. The distance to either cell boundary in tilt units is at least $2/(QK_0)\ge1/(10Bd)$. The five-interval rule applies throughout this small neighborhood, since the starting tilt is localized strictly inside row zero. Comparing $C(t,z)+(L\pm1/(10Bd))z$ against the affine continuation of $G$ on that cell gives

~~~math
|z-z'|\le10Bd\,\epsilon_m<1/d .
~~~

This uses the score gap to handle other pieces and then the slope to handle other points on a top piece.

**Counting the errors.** It follows that $|D_m(z)-D_m(z_0)|\le10Pw+10\nu_*+30$. Indeed $m/d<10$, and beyond the hull at most one extra visit on each side per cycle can be crossed. For $i<m$ the actual change of the weighted negative sweep term equals $\delta(z-\mathbf1_{u_i<z})$ unless the move meets $z$ or the wrap. In any case the error is at most $|\delta|$ since the two slopes differ by one.

* For $i<m-b$, the displacement is less than $1/d$. Wraps are impossible and at most three grid points per cycle are within $1/d$ of $z$, costing at most 30 errors.
* Among the last $b$ steps, allow all final 32. In the others a wrap can only **decrease** the change relative to the linear prediction, in either direction, since the slope jumps down there. An upward error requires $|u_i-z|\le2^{-32}$. Two such hits cannot be separated by $1\le k<20$. Otherwise the distance of $(2^k-1)z$ to an integer is at most $(2^k+1)2^{-32}$. Direct substitution of the two endpoints of $[640229913544983,640229913545001]/2^{50}$ containing $z$ rules this out for all 19 integers (see the exact checks). Thus at most $1+b/20$ further upward errors occur.

Consequently $A(t+\delta,z)-A(t,z)\le\delta D_m(z_0)+|\delta|(10(Pw+\nu_*)+120+b/20-1)$, including the cost and tail. The change is at least $\delta M$ since $A(t,z)\le(1+t)M$. Using both signs proves (3). The two optimizing points need not coincide.

### A long run in the orbit

Here is an elementary interval estimate used twice below. For a coset of a subgroup of index at most three in the units modulo a squarefree $d$ with at most two primes, the count in an interval of consecutive residues differs from its length times $P/d$ by at most $9\sqrt d(1+\ln d)$. For a prime modulus $r$ the bound $3\sqrt r(1+\ln r)$ suffices.

Indeed the unnormalized finite Fourier transform of its indicator has squared norm $dP$ by orthogonality. A frequency of additive order $u>1$ lies in an orbit of at least $\varphi(u)/3$ equal coefficients, by subgroup invariance and surjectivity of unit reduction. Hence each coefficient has modulus at most $d\sqrt{3/\varphi(u)}$. The geometric sums over the interval at these frequencies have total modulus at most $u(1+\ln u)$ by summing $u/(2\min(k,u-k))$ for $1\le k<u$. Divide the product by $d$ in Fourier inversion and use $\varphi(u)\ge u/3$ and at most three nontrivial divisors. This proves both estimates.

For squarefree $d$ the estimate and $P>d/4$ imply some $x_i\le2^{\lceil3b/5\rceil}$, since $2^{3b/5}/4>9\sqrt d(1+\ln d)$ at these bit lengths. For a full prime orbit one can simply take $x_i=1$. Starting at $m=8P+i$, the next $\lfloor b/3\rfloor$ visits are below $1/2$, by direct doubling with $d\ge2^{b-1}$. Both ends of this run fall in (3). Across it $D_m(z_0)$ drops by $(1-z_0)\lfloor b/3\rfloor>0.43\lfloor b/3\rfloor$. Therefore

~~~math
0.43\lfloor b/3\rfloor<20(Pw+\nu_*)+240+b/10,\qquad
Pw+\nu_*>b/500. \tag{4}
~~~

This obstruction compares with nearby cuts at a specified scale. It does not contradict the asymptotic cusp of GF-661.

## 3. R2 · The full orbit and the proper subgroup

In a full unit orbit R2 forces $d$ prime. The visits are the whole interior grid, so $dw\le\nu_*+1$. By (4) even $2\nu_*+1>b/500$ is necessary. In particular a one-visit hull is impossible, whether or not the two score residues vanish.

For a proper subgroup with a singleton hull, (4) gives $Pw>b/500-1>1$. The drift increases by $w-1/P>0$ between its two endpoints. No further active endpoint is possible by the intervening-visit theorem. Hence the left drift must be negative and the right positive. The two neighboring gaps around the lone visit must together exceed $d(b/500-1)/P$ in integer grid units.

**Exact pair test.** For any placed singleton pair take the actual orbit $a\langle2\rangle$ modulo $d$. Let $x=x_i$ be the intervening numerator, $k=P-i$, $R_x$ the number of orbit numerators strictly below $x$ and $\rho=Px-dR_x$. Put $A_l=x-dz_l>0$, $A_s=dz_s-x>0$. These distances must fit strictly in the left and right neighboring gaps (use $0,d$ at the edges). The two scaled drifts, multiplied by $Pd$, are exactly

~~~math
\rho-PA_l,\qquad \rho-d+PA_s .
~~~

Thus opposite signs require and suffice that $\rho$ lie **strictly between** $PA_l$ and $d-PA_s$. For a full orbit $\rho=d-x$. For a proper subgroup the rank is the coset rank, and a singleton hull requires $d-PA_s<\rho<PA_l$. Using the full grid in this formula for a proper subgroup can change the verdict.

Here is a version of the exact local equality test that isolates a linear congruence in the actual left sweep integer. Let $V=\gcd(B,\Delta N')$, $Y_0=2^k(Ex-dN_s')$. By (1) modulo $B$ the sweep test at this modulus is exactly

~~~math
V\mid Y_0,\qquad
T_l\equiv (Y_0/V)(\Delta N'/V)^{-1}\pmod{B/V}.
~~~

Use a vacuous second condition if $B=V$. For proper subgroups $Q=d$, $h=g=\ell=1$, so **this test, the zero endpoint residue of §1 and $0\le F_0<BE/4$ are necessary and sufficient for a local tie**. For even numerator in the full orbit use the full $Bg$ test of §1 ($h=2$, $g=3$, $\ell=1$ as $3\nmid d$). In either orbit, if $d\Delta L(z_s-z_l)<2^{\min(k,\min_i e_i)}$, the zero residues suffice. Indeed (1) makes $F$ divisible by this power of two, coprime to $BE$, and the barycenter and average slope both lie in $[z_l,z_s]$, giving $|F|\le BE d\Delta L(z_s-z_l)$. The full prime case always meets this size bound by placement.

**A restriction from both ends of a singleton.** Put $m_-=\min_i m_i$, $m_+=\max_i m_i$. Then

~~~math
m_-<6b,\qquad m_+\ge Q-P-6b-5 . \tag{5}
~~~

Indeed the two endpoints agree for at least $m_-$ initial bits, so the intervening $x/d$ shares them. Every length-$b$ block of the cyclic endpoint word is an itinerary under a rotation with five boundary phases. The first $b$ steps partition the phase circle at at most $5b$ points and the words being used avoid these boundaries. But the $P$ cyclic starts of $x/d$ have distinct $b$-bit blocks by grid spacing. Thus even $6b$ consecutive common bits are impossible, since they contain $5b+1<P$ starts.

At a tie (1) forces $2^{Q-5-m_+}\mid 2^k(Ex-dN_l')$. If $Q-5-m_+-k\ge6b$, the odd-denominator fractions $x/d$ and $N_l'/E$ agree modulo $2^{6b}$. For a purely periodic binary fraction, its negative modulo $2^j$ is the integer of its preceding $j$ cyclic bits, by geometric summation. Hence this would give the same forbidden block count backwards. Since $k\le P$, (5) follows. For a proper subgroup $P\le d/2$, and for even numerator $Q=2d$. In either case $Q-P>12b+5$, excluding $D=1$ even for a pair inside a larger hull.

The rank and equality tests characterize opposite-drift local ties for the specified placed pieces. To test activity one must in addition compare their common score with every other piece. The bound (4) uses the **whole** hull. Applying it to a selected adjacent pair when other peaks are present would lose control of the maximizing point at the perturbed cut.

## 4. R4 · Prime powers and the times of the kinks

Take $d=r^e$ with $e\ge2$, $H=r^{e-1}$, $r>2^{N-1}$ as in §1. Write $\nu=Hk$ with $k\ge1$ and $P=H(r-1)/J$. The orbit modulo $d$ consists of all lifts of a coset of index $J$ modulo $r$. Indeed the reduction kernel has size $H$, a power of $r$, and the subgroup has index $J\le3<r$, so contains that kernel. With $\lambda_z=z_s-z_l$ it follows that

~~~math
|\nu-P\lambda_z|\le A_r=4\sqrt r\,\mathrm{bits}(r).
~~~

Count full blocks of $r$ consecutive integers in $(dz_l,dz_s)$ exactly. For the remaining cyclic interval use the prime estimate of §2 and allow one for rounding the length. In particular $A_r/H<1/1000$ by the repeated-prime floor (the ratio is bounded by $4\,\mathrm{bits}(r)/\sqrt r$).

**An exclusion by the last kink time.** Put $c=Q/d$, $s_0=2^c\in\{2,4\}$, $L=5+\max_i m_i$ and $W_0=\sum_i 2^{L-5-m_i}$. The times are distinct, so $W_0$ is odd. From the actual jumps,

~~~math
\Delta N'=5W_0\,2^{Q-L},\qquad
\lambda_z=\frac{5W_0}{2^L}(1+1/E).
~~~

At a tie the sweep residue of (1) forces $\nu E\equiv P\Delta N'\bmod d$. Divide by $H$, multiply by $J2^L$ and use $2^Q\equiv s_0\bmod r$ since $r^e\equiv1\bmod(r-1)$. Consequently

~~~math
r\mid Jk(s_0-1)2^L+s_0\,5W_0 .
~~~

Subtract the odd multiple $(s_0-1)r\,5W_0$. The difference must be an **odd** multiple of $r$, and is exactly

~~~math
(s_0-1)J2^L(\nu-P\lambda_z)/H
+5W_0+(s_0-1)(r-1)5W_0/E .
~~~

In particular all pairs satisfying the following strict inequality are excluded,

~~~math
(s_0-1)J2^L A_r/H+5W_0\left(1+(s_0-1)(r-1)/E\right)<r . \tag{6}
~~~

This covers multiple kinks, for instance whenever $2^L\le r/2$ since $5W_0<2^L$ and $E>100r$. It also excludes **all single kinks**. Indeed then $W_0=1$, and $P\lambda_z\ge H-A_r$ gives

~~~math
2^L\le\frac{5P(1+1/E)}{H-A_r}<6r .
~~~

Substitution in (6) bounds its left side by $54r/1000+6<r$. This uses the count from the actual weighted score and the length from the actual words. A large visit count alone gives no contradiction.

**An independent exclusion by cell distance.** For any $u\mid\gcd(D,P,Q)$, the sweep residue at a tie gives

~~~math
2^u-1\mid C_I \qquad (d=r^e,\ r>3).
~~~

Indeed $2^u-1$ divides $E,B$ and $\Delta N'$ by transport, and $N_l'$ and $d$ are units there by §1. Hence the remaining term $-d C_I N_l'$ vanishes there. Reducing the $\nu$ powers of two in $C_I$ cyclically modulo $u$ and replacing each equal pair by one power at the next cyclic position preserves the residue. It terminates with a nonempty binary mask, which must be all ones. Therefore $\nu\ge u$, with equality only if the original exponents represent every class once. In particular for even $a$ and $\nu=H$, **$2H\mid D$ is impossible** since $2H\mid P,Q$. For either parity at $\nu=H$, $H\mid D$ requires one intervening visit in each time class modulo $H$. This test uses the sweep weights beyond their count.

## 5. Finite certificate and boundary

[verify.py](verify.py) rebuilds each pointed orbit, both sweep pieces and every intervening cell word by midpoint iteration. It compares direct cell integration to (1), the two modular residues and (2). Every row has a nonzero omitted tail. The sign is left minus right. The piece ranks count visits below the respective piece. These are small rotation models outside the localization, with no assumption of optimality. In particular a row marked unplaced tests only the algebra.

* The full prime $17/53$ and proper subgroup $15/47$ have placed same-sign neighbors. At $35/109$ the placed ranks 20 and 21 have opposite drifts, but the right score is larger. The placed ranks 19 and 21 give a multiple-visit control.
* At $54/169$ the placed ranks 85 and 89 have a negative score difference. The unplaced $6/25$ and $25/121$ examples have positive differences and respectively one and two kinks. The example $8/27$ exercises overlapping period factors.
* At $d=81$ two parities give 54 rejected rotations of nested masks. The script also checks the 19 spacing inequalities, the reduced singleton congruence, the odd difference of §4 and exact changes of prefix counts across runs in three cosets. Fifteen corruptions test the source restrictions, weights, rank, residues, time span, rotation, numerator parity and incompatible residues.

Copy only [verify.py](verify.py) into a fresh empty directory for each invocation. Each must exit zero with empty stderr and stdout identical to [expected.txt](expected.txt).

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

**Open.** The two-residue identity alone does not here give uniform separation. The extra global argument (3) permits a wide active hull, and the parity argument (6) loses its bound when the last time is large. No larger census is used to infer an exclusion. Even a placed local tie must attain the top over all pieces to be active. Opposite active drifts certify a strict local minimum, leaving the comparison over all cuts unresolved. Rationality of a minimizing cut, uniqueness among irrational minimizing cuts and irrationality of the value $M$ remain distinct questions. These deductions preserve the [Profile v2 caveat](../../phase95/Binary/README.md#6-stop-rule-and-profile-v2). No correction was found in this offline mathematical check.
