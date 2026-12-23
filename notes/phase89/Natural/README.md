# A signed residue test at every reciprocal-prime slot

**Paper proof.** Fix an integer $d\ge1$ coprime to ten. The increasing-order continuing reciprocal-prime sum has reduced off-base denominator dividing $d$ if and only if a specified signed CRT test passes at every sufficiently late prime slot. Two adjacent passing tests force the same rational, even across a decimal length boundary. The test eventually uses the true prime residues and a base-power residue that vanishes identically. If the residues of the last two primes are dropped, the remaining data allow both outcomes at every sufficiently late slot. Irrationality remains **Open**.

## Signed endpoints and the initialized carry

List the primes increasingly as $p_i$. Let $k_i$ be the decimal length of $p_i$, $S_0=0$, and $S_i=\sum_{j\le i}k_j$. Write

$$
a_i=\frac{10^{k_i-1}}{p_i},\qquad
V_i=\sum_{j\le i}10^{-S_{j-1}}a_j,\qquad U=\lim_i V_i .
$$

Every head satisfies $1/10<a_i<1-10^{-k_i}$. The first inequality uses $p_i<10^{k_i}$, and the second uses $p_i\ge10^{k_i-1}+1$ and $10^{k_i-1}+1<10^{k_i}$. The upper bounds telescope after multiplication by the slot scales. Keeping the strict first deficit gives

$$
U\in A_i=\left(V_i+10^{-S_i-1},\,V_i+10^{-S_i}\right).
$$

These are open real intervals, with no reduction modulo one. The same head inequalities imply $A_{i+1}\subset A_i$ by substituting any tail from $(1/10,1)$ at the end of slot $i+1$. The fractional expansion uses the terminating choice at decimal endpoints. No word counts enter the test.

The entire first class has primes $2,3,5,7$. The heads for $2$ and $5$ satisfy the same signed bounds, and their denominators are cleared by the scale. There is no prime equal to the decimal base. In a prime base, a head at the prime equal to the base would be $1$ and could not be treated by the strict upper bound. In decimal, $V_4=2249/4200$, and the first class ends at $S_4=4$.

Let $D_i$ be the product of primes $p_j\le p_i$ other than $2,5$, and set $D_0=1$, $I_i=D_i10^{S_i}V_i$, $I_0=0$. The exact carry, with $P_i=D_i/D_{i-1}$, is

$$
I_i=P_i10^{k_i}I_{i-1}+\frac{D_i10^{2k_i-1}}{p_i}.
$$

The final term is integral even for $p_i=2,5$. Modulo each prime of $D_i$, the one term with that denominator is a unit and every other term vanishes. Thus the reduced denominator of $10^{S_i}V_i$ is exactly $D_i$. At the end of class one, $D_4=21$ and $I_4=112450$.

For comparison with the complete-class convention, $s_k$ is the starting digit position of class $k$, $D_k^{\rm cl}$ and $I_k^{\rm cl}$ are the products and initialized integers at that cut, and $W_k=10^{s_{k+1}-s_k}$. Let $F_k$ be the normalized sum of the heads of class $k$ with their actual scales. Then the two-class interval from Phase 88 is

$$
J_k=D_k^{\rm cl}\left(F_k+W_k^{-1}F_{k+1}
             +(W_kW_{k+1})^{-1}(1/10,1)\right).
$$

If slot $i$ ends at $s_{k+2}$, then $A_i=(I_k^{\rm cl}+J_k)/(D_k^{\rm cl}10^{s_k})$. Substitution at any intervening slot gives the same signed endpoints by nesting. If $U$ is rational and its off-base reduced denominator is $d_0$, then $D_k^{\rm cl}10^{s_k}U-I_k^{\rm cl}$ eventually has reduced denominator $d_0/\mathrm{rad}(d_0)$. The width of $J_k$ tends to zero by the Phase 88 scale estimate, so eventually no different fraction of denominator at most $d_0/\mathrm{rad}(d_0)$ belongs to $J_k$. These are the stabilized minima $Q_k$. [Phase 88 stabilization](../../phase88/Natural/Stabilization.md)

## Local compatibility for a fixed off-base denominator

Fix $d$ as in the theorem and put $c=9/10$. Take any integer $h\ge0$ with $10^h\ge cd$. For slot $i$ put $\ell_i=k_i+h$ and $m_i=S_{i-1}-h$. Consider the grid

$$
\mathcal G_i=\frac{1}{d10^{m_i}}\mathbb Z .
$$

The grids are nested since the $m_i$ increase by integer slot lengths. Call a slot passing if $A_i$ meets $\mathcal G_i$. Such a point is unique since the spacing exceeds $|A_i|$. If adjacent slots pass, both points lie in $A_i$ and both belong to $\mathcal G_{i+1}$. The latter spacing is $10^h/(d10^{S_i})\ge c10^{-S_i}=|A_i|$. The endpoints of $A_i$ are open, so the points coincide even in case of equality. This applies at a length boundary with no change of clock and with any number of matched partial tails inserted between complete-class cuts.

If every slot passes from some point onward, those independently obtained points make one rational. The shrinking intervals contain $U$, so the rational equals $U$ and its reduced off-base denominator divides $d$. Conversely such a rational belongs to all sufficiently late grids, since $m_i\to\infty$. In particular, one failure after any passing slot excludes its candidate. The theorem uses equality forced by lattice spacing before any rationality assumption.

For the exact signed test use $L_i=\mathrm{lcm}(D_i,d)$, $M_i=L_i/d$, and $N_i=(L_i/D_i)I_i$. The condition is the existence of an integer $E$ satisfying

$$
\frac{L_i}{10}<E<L_i,\qquad E\equiv -N_i\pmod{M_i10^{\ell_i}} .
$$

Indeed a candidate has $x=(N_i+E)/(L_i10^{S_i})$, and membership in $\mathcal G_i$ is exactly divisibility of $N_i+E$ by $M_i10^{\ell_i}$. This formula applies even at early cuts with $m_i<0$. It checks the exact initialized integer and all carries.

For $i\ge2$ with $k_{i-1},k_i\ge h+1$, every prime-position exponent in $L_i10^{m_i}V_i$ is nonnegative. The last one is $k_i-1-h$ and the earlier ones are at least $k_{i-1}-h\ge1$. Taking the cut after the first class ensures the latter bound also clears $2$ and $5$. Hence $N_i$ is divisible by $10^{\ell_i}$ at these cuts. Write $E=10^{\ell_i}z$. The remaining moduli are the distinct primes dividing $M_i$, namely the earlier off-base primes outside $d$. The least nonnegative residue $z_i$ modulo $M_i$ is specified by

$$
z_i\equiv -\frac{L_i}{p_j}\,10^{m_i-S_{j-1}+k_j-1}\pmod {p_j}
\qquad(p_j\mid M_i).
$$

Each congruence is a unit. The cut passes exactly when

$$
\frac{L_i}{10^{\ell_i+1}}<z_i<\frac{L_i}{10^{\ell_i}} .
$$

The upper endpoint is below $M_i$ since $10^{\ell_i}>d$. Every contribution is evaluated at its actual position, including primes from previous classes. The magnitude of the cleared numerator beyond these congruences is unnecessary for the test. If the test passes, the formula with $N_i$ recovers the full rational. Adjacent passes then give exactly the initialized carry relation of that rational at both cuts. No prime number theorem or order average is used for this slot criterion.

## Two omitted prime residues allow both outcomes

At a cut where the late formula applies, omit the congruences at a set of primes with product $G\mid M_i$. Retain the actual decimal residue modulo $10^{\ell_i}$ and the actual prime residues modulo $M_i/G$. Put $B=M_i/G$. The remaining possible $z$ in $[0,M_i)$ lie in one class modulo $B$. The signed acceptance interval has length $cdG/10^{\ell_i}$ in units of that spacing.

If only one prime is omitted, there is room for at most one passing lift, since $G\le p_i<10^{k_i}$ and $cd\le10^h$. If the last two primes are omitted, for all sufficiently late cuts $G=p_{i-1}p_i$ and

$$
\frac{cdG}{10^{\ell_i}}
\ge\frac{cd\,p_{i-1}}{10^{h+1}}\longrightarrow\infty .
$$

The region strictly above the upper endpoint and below $M_i$ also has length tending to infinity in the same units, since its length is $G(1-d/10^{\ell_i})$ in those units. Once both lengths exceed $3$, each region contains three consecutive representatives of the class. In any such triple at most one representative is divisible by each omitted prime, since both primes exceed $3$ and $B$ is a unit at both. There is therefore a passing lift and a failing lift with all the required unit residues. The argument works for every class modulo $B$ whose retained residues are units.

To realize either lift $z'$ by a synthetic numerator at this cut, take $\Delta$ with $\Delta\equiv z_i-z'\pmod{M_i}$ and $\Delta\equiv0\pmod d$. Such $\Delta$ exists since $M_i$ is coprime to $d$. Replace $V_i$ by $V_i+\Delta/(L_i10^{m_i})$. The change is an integer multiple of $1/(G10^{m_i})$ since $dB$ divides $\Delta$. It preserves the stated decimal residue, the retained prime residues, and the exact reduced off-base denominator after multiplying by $10^{m_i}$. For that denominator, the $d$-supported part is unchanged by $\Delta\equiv0\pmod d$, and the units at both omitted primes retain their factors. The replacements model one-cut arithmetic data. Their altered prime residues cannot stand for the actual contributions or be assigned independently across a true carry history.

At $p_i=101$ and $d=1$, omitting $97,101$ leaves exactly 9 passing and 9,591 failing unit lifts. The true lift fails. This strengthens the distinction in the Phase 88 free-quotient control. The present obstruction keeps the complete decimal residue needed by the slot test and every old prime residue outside two named omissions. With all the prime residues kept, there is no freedom in this test. [Phase 88 signed avoidance](../../phase88/Natural/Avoidance.md)

## Exact controls and closest comparisons

**Finite certificate.** The checker uses all 28 primes through $107$. It gets the list by sieve and trial division, checks the initialized carries against direct rational summation, and compares the signed modular and lattice tests. At the eligible cuts it reconstructs the signed residue individually from every prime and checks all the unit conditions. It also checks the first class and open endpoints.

- For $d=14121$ and $h=5$, the actual intervals after $97$ and $101$ select the same rational displayed in the fixture. After $103$ there is no survivor, even with the finer grid at that partial cut.
- For $d=7$, the deliberately insufficient choice $h=0$ allows both early slots after $2$ and $3$ to pass with different rationals, $4/7$ and $19/35$. The spacing hypothesis is used in the compatibility argument.
- For $d=1$, the actual tests after $7,11,13,97,101,103,107$ fail. The two-omission enumeration at $101$ independently removes the choices divisible by either omitted prime. Its input consists only of the listed increasing primes, $d=1$, $h=0$, and the two omitted primes.

Phase 80 establishes the exact off-base denominator and the initialized phase. Phase 87 gives signed class-level tests for specified periods and a two-class dichotomy. Phase 88 proves stabilization and shows that a quotient varying freely can defeat a test keeping new-prime residues and a suffix of the final class. Here the grid changes at *every slot* for a fixed divisor bound on the off-base denominator. The compatibility threshold is independent of prime-count asymptotics. The late test can discard the high decimal quotient while still checking the initialized history by its full prime residue system. The closest external comparison is the restricted-permutation preprint as pinned in Phase 87. Its permutation results do not settle the increasing-order case. The live record was inaccessible during this run. [Phase 80 §§1 and 3](../../phase80/Primes/README.md) · [Phase 87 signed intervals](../../phase87/Natural/Arcs.md#4-one-terminal-interval-with-the-signs-retained) · [Pinned preprint comparison](../../../reviews/phase87/C1-check.md) · [Public record](https://www.alphaxiv.org/abs/2612.reciprocal-prime-restricted-permutations)

**Open.** The missing implication is that for every fixed $d$ coprime to ten the actual least CRT residue lies outside the strict acceptance interval at arbitrarily late prime slots. This would exclude every stabilized $q$, including $q=1$, since any rational yielding $q$ has some fixed off-base $d$ with $d/\mathrm{rad}(d)=q$. The finite misses and the two-omission examples give no such infinite estimate. Cross-model review is not independent human peer review.

## Replay and pins

The dispatch and base share commit `44e76ecf6e7057de095171fda54229e70e298da3`, tree `045d59237d26884a4271377d211244062034fa08`. Its parent is the Phase 88 receipt `75c0243a559623b3b23e68ced9c41fbc029798be`. The finite check uses Python's standard library and exact integers and fractions, with an input ceiling of $107$ and fewer than ten thousand lifts in the omission control.

[Checker](check.py) · [Expected LF stdout](expected.txt)

~~~sh
set -eu
python3 -I -B check.py > normal.out 2> normal.err
python3 -I -B -O check.py > optimized.out 2> optimized.err
cmp expected.txt normal.out
cmp expected.txt optimized.out
test ! -s normal.err
test ! -s optimized.err
sha256sum check.py expected.txt normal.out optimized.out
~~~

Hail replay used Linux x86-64 and Python 3.14.4. Both invocations ran from an isolated scratch directory with the checker supplied as inline command source. Both exited zero, gave identical 374-byte stdout, and had empty stderr. The stdout hash matched the LF fixture. A separate inline rational reconstruction on Hail agreed on the cross-boundary survivor, the next miss, the insufficient-spacing control and the lift counts. No worktree files were copied to Hail.

- Checker SHA-256 is `f095c2a23dec35a56e7c9eec95cac186e53828f6cd97803be6ebc4f9bc8d26cb`.
- Fixture and both outputs have SHA-256 `be6ee5c7973cf6f5c4aa43037d484b07833401810932658d50b71e31620e0834`.
