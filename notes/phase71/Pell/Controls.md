# Countermodels and the exact condition that excludes them

These are counterexamples to weakened implications. Neither is a counterexample to recurrence for the specified root. Use the [notation of the reader](README.md). Write $x=\sqrt2$ and $E_s=s/[P(A+2xP)]$.

## 1. Uniform even within each parity, with no middle hits

**Paper proof.** On the actual Pell rows let $U=\log_3(3\tau)$, $z=\{\epsilon(U+1/6)\}$ and $a^*=(z+\beta)/2$ where $\beta=\lfloor\ell/2\rfloor\bmod2$. Within each residue class modulo four $U$ is uniform on the unit interval by the scale proof. Thus $a^*$ is uniform on the circle within each parity, with the true scale law. Yet

$$
 2a^*-\epsilon\tau\equiv\epsilon(U-\tau+1/6)\pmod1 .
$$

Concavity gives $U-\tau\ge-1/3$ by the chord between $1/3$ and 1. Also $\log\tau\le\tau-1$ gives $U-\tau\le1-1/\log3<1/6$, since $1<\log3<6/5$. The upper bound follows already from the first four terms of the exponential series at $6/5$ and the lower from $e<3$. Thus the phase stays uniformly away from the middle third. In particular the correctly weighted direct minorant need not have positive sum even when both separate marginals converge to their anticipated laws.

**Retaining a growing set of congruences.** One can put the fake on the actual $q$-grid, retaining the reduced denominators of both rational coordinates. Let $g=\gcd(t,q)$, $M=\lfloor\sqrt\ell\rfloor!$ and take integers $u\equiv tp\bmod gM$ near $qa^*$. Use $r=(2pu-\epsilon t)\bmod P$. For primes dividing $M$ the congruence keeps the correct fixed prime powers in $u$ and $2pu-\epsilon t$ eventually, including the prescribed factor $g$ at 3. More precisely at 3 both quantities are divisible by $g$, which exhausts the 3-part of $q$ eventually by the unit lemma. At any other prime dividing $q$ and $M$, both are units since their genuine values reduce to $tp$ and $\epsilon t$. Modulo $p$ the second expression always gives $-\epsilon t$.

For each prime $s\mid q$ not dividing $M$, avoid the at most two residue classes of the progression parameter making either quantity zero modulo $s$. With $k$ such primes and $H$ consecutive parameters, inclusion-exclusion leaves at least $H\,3^{-k}-3^k$ choices. Indeed each prime leaves proportion at least $1/3$, and the sum of absolute counting errors is at most $\prod_s(1+2)$. Since $k!\le q$, $k=o(\ell)$. Also $gM=\exp(o(\ell))$. Thus $H=2\cdot9^k$ suffices. Choose such a block inside $[0,q)$ nearest the target, using a one-sided block at an endpoint. This gives $|u/q-a^*|\le\exp(o(\ell))/q$, $\gcd(u,q)=g$ and $\gcd(r,P)=\gcd(t,P)$. Fixed moduli are preserved for the **unreduced** expressions $u$ and $2pu-\epsilon t$ compared with $tp$ and $tA$. No claim is made for arbitrary moduli after reducing $r$ modulo $P$.

The uniform limits and strict avoidance survive. The full congruence $r\equiv\epsilon t\bmod q$ is missing. Requiring both CRT congruences determines the actual $r$ uniquely. The [finite checker](check.py) uses a simpler finite variant with modulus $30g$, twelve quantization intervals for $U$ and direct tests for avoidance, both gcds and failure modulo $q$. This construction does not enforce consecutive updates.

## 2. Every consecutive update and every fixed earlier shift

**Paper proof.** Choose an irrational $y$ whose ordinary ternary expansion uses only 0 and 2 after any desired finite prefix. On every row for $s=3^{j-d}$ set

$$
 a^*_{\ell,d}=\left\{s\left(y/2+p/q-x\right)\right\}.
$$

The correction is **exactly the same** as on the prescribed rows. All Pell difference identities at fixed or varying lags, and all within-row shift identities, hold modulo one. But

$$
 2a^*_{\ell,d}-\epsilon s/P\equiv sy+E_s\pmod1 .
$$

For example take a nonperiodic concatenation of 02 and 20 with no run of length three. Its tails starting with 0 stay below $1/3$ by a fixed margin (at most $25/81$ since a leading 022 must be followed by 0), and those starting with 2 exceed $2/3$. Thus every test at every sufficiently late absolute cut misses, uniformly in the row. This model can agree in the **true digit prefix** for any preassigned depth by splicing those blocks after that depth. It does not agree in the exact initial circle value.

**Even near-resonances at smooth coefficients can be excluded.** A more general control chooses the post-prefix digits independently and fairly from 0 and 2. With probability one the same eventual avoidance holds on every fixed earlier shift. In fact at absolute cut $n$ the probability of an initial 0 followed by at least $\lfloor n/2\rfloor$ twos is summable. Eventually any tail below $1/3$ has distance at least $3^{-\lfloor n/2\rfloor-2}$ from it, larger than $E_s<1/(3P)\le3^{-n-1}$. Tails above $2/3$ remain outside even if they wrap.

Let $\gamma=\log_3 2$. On the random model, uniformly for nonzero integers $b$, arbitrary real translations $w$ and $0<\rho<1/4$,

$$
 \Pr\big(\|b a^*_{\ell,0}+w\|<\rho\big)\ll \rho^\gamma
$$

for late rows. Condition on the prefix through $j$. The remaining ternary tail has the fair Cantor law and the coefficient on it is $b/2$. The Cantor law assigns $O(h^\gamma)$ mass to any interval of length $h$, by covering it with at most two grid cells at a comparable ternary depth. Condition again on enough initial tail digits that the rescaled coefficient has magnitude between $1/3$ and 1. Each conditional event is then covered by a bounded number of intervals of length $O(\rho)$ for a fresh Cantor tail.

For fixed $C,\delta>0$ and finite $S$, the number of coefficients of size $\le P^C$ with stripped part at most $P^\eta$ is $O(P^\eta(1+\log P)^{|S|})$. Take $\eta<\delta\gamma/2$ and $\rho=P^{-\delta}$. The union bound over both coefficients, with $w=c\tau$ and $b\ne0$, is summable in $\ell$. A countable intersection over rational parameters and prime sets shows that almost surely **every** pair with $b\ne0$ and $b_*c_*=P^{o(1)}$ has distance greater than $P^{-\delta}$ eventually for every fixed $\delta>0$. When $b=0$ the scale is unchanged. The same proof allows each coefficient to be a sum of any fixed number of signed $S$-smooth integers bounded by $P^C$, since the number of these sums is polynomial in $\log P$. Thus the full three-coordinate no-collision conclusion of [§4](Separation.md) also survives. The coefficient on $a^*$ for comparisons involving it or the corrected double cannot vanish at distinct pairs, since $3^m\ne2\cdot3^n$ and two distinct powers do not agree. Comparisons solely within $\tau$ are unchanged. The transfer from the corrected double to the underlying irrational $y$ uses the same exponentially small error. This does not establish the full multiplicative exponent for the control.

## 3. Why the exact grid matters

**Paper proof.** At consecutive rows let $k=t_{\ell+1}/t_\ell\in\{3,9\}$ and let the difference of a putative residue from the true one be $\Delta_\ell$ modulo one. The exact update says $\Delta_{\ell+1}=k\Delta_\ell$ on the circle. If both are on their respective $q$-grids, the denominator of $\Delta_{\ell+1}$ divides both $q_\ell$ and $q_{\ell+1}$. The neighboring determinant gives gcd one. Hence $\Delta_{\ell+1}=0$. The same conclusion holds if both grid constraints are exact and the update has circle error strictly less than $1/(q_\ell q_{\ell+1})$, since its error is on that product grid. Equality of residues then propagates on a tail of such pairs.

This explains the split between the controls. The first can retain many local congruences. The second can retain all circle updates and the smooth-frequency exclusion. Combining the exact grids and the precise consecutive update restores the original arithmetic problem.
