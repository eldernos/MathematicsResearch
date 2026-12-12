# Phase 48 · W1-B2 · Rational binary frequencies of Lambert chains

**Paper proof.** The rational frequency $10/17$ is attained. There are infinitely many frequencies outside Theorem D2.3 from each of three mechanisms: a universal fixed residual, a two-block residual cycle, and a finite stem that lowers the denominator before entering a universal fixed residual. The fixed residuals and prescribed periodic residual tails have exact arithmetic criteria. The exact replay is a **Finite certificate**. Cross-model review is not independent human peer review. [Verifier](../../scripts/phase48_b2_lambert_constructions_sol.py)

## 1. Block identities and convergence

Use the chain, frequency formula, and ruler law of [Phase 46, §G2](../phase46/w1-fg-partitions-lambert-general-sol.md#g2-weighted-periodic-layers-and-the-initial-binary-period-two) and [Phase 47, §§2.1–2.4](../phase47/w1-d-transfer-wildcard-neon.md#part-2--wildcard-discovery-exact-2-adic-ruler-law-and-spectrum-structure-of-gf-432). Write $u_r=U_{4r}$, $b=b_0$, $p=b_1b_2$, $j=b_3$, $M=bpj$, and $K=(p+1)j-c_r$. Then

$$
u_r=\frac{K+u_{r+1}}{M},\qquad u_{r+1}=M u_r-K,\qquad
f=\frac12+\frac1{a_3}-\frac{2-u_1}{a_4}.
$$

Here $a_3=2m_1m_2$ and $a_4=a_3m_3$. For target residuals $u=A/B$ and $v$ with $Bv=C\in\mathbb Z$, put

$$
H=B-p(bA-B),\qquad jH=Bc-C.
$$

This is exactly $u=F(v)$. In particular the fixed-point multiplier is $j=(Bc-A)/H$ when it is admissible. The ruler law takes the form $c_r=1+v_2(r+\theta)$ with $\theta=1+\Omega/4\in\mathbb Z_2$ and $\theta\equiv2\pmod4$. The construction evaluates $c_r$ from the known prefix, using $v_2(w_{4r}+4)-1$ with precision $a_{4r}$ from D2.1. Every prescribed finite valuation of $r+\theta$ occurs infinitely often, since it specifies one residue class modulo a power of two.

For any bounded sequence of prescribed residuals satisfying these block identities, telescope over the resulting causal choices to obtain

$$
f_{\rm target}-\left(\frac12+\sum_{k=1}^{4R+3}\frac{1-t_k}{a_{k+1}}\right)
=\frac{u_{R+1}}{a_{4R+4}}\longrightarrow0.
$$

The same argument from any later block identifies every assigned residual with the actual series remainder. All explicit positive constructions below have $0<u_r<5/8$ and error below $5/(8a_{4R+4})$. For arbitrary chains, $|U_{4r}|\le 4r+1$ follows by summing $|1-t_k|\le k$ against the geometric doubling bound. D2.4 gives the sharper upper bound $U_{4r}<(1+1/p)/b\le5/8$ via the negative last term and the subsequent positive-term budget. Later residuals can be negative and unbounded below. On the all-2 chain, $U_{4r}<5/8-(c_r-5/8)/16$ and $c_r$ takes arbitrarily large values.

## 2. All universal fixed residuals

**Theorem B2.1.** Let $u=A/B\in(0,5/8)$ be reduced. The following criterion is necessary and sufficient for keeping $u$ fixed with adaptive multipliers for every integer $c\ge1$, and for keeping $U_{4r}=u$ on every block of any one infinite tail:

$$
\text{There is a composite }p\mid B-1\text{ such that }A\mid B+(B-1)/p.
$$

If the criterion holds, take $b=(B+(B-1)/p)/A$, factor $p=b_1b_2$, and take $j=Bc-A$. In fact these same first three multipliers send any prescribed next residual $C/B\in(0,5/8)$ back to $u$ upon taking $j=Bc-C$.

*Proof.* The fixed identity and the upper bound $u<1$ force $H>0$. For any prime divisor of $\gcd(B,H)$, the relation $H\mid Bc-A$ contradicts $\gcd(A,B)=1$. Dirichlet's theorem gives arbitrarily large $c$ with $Bc-A$ prime. At such a block $j\ge2$ forces $H=1$, even with all four multipliers adaptive. For a true constant tail, the ruler law supplies a block with any such $c$. The equality $H=1$ is $p(bA-B)=B-1$ and gives the stated condition. Conversely, the formula produces $b\ge2$, $B\ge5$, and $Bc-C>3B/8$, so $j\ge2$ for any indicated successor. Causality and the telescoping identity finish the construction. [Dirichlet's theorem, MIT 18.785, Theorem 18.1](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec18.pdf#page=1)

The denominator spectrum here is exactly the set of $B$ with $B-1$ composite, since $A=1$ always works in that case. The criterion includes $2/7$, $3/11$, and $9/17$. For the last, use $(m_1,m_2,m_3)=(2,2,5)$ and repeat the residual $9/17$ with $(b_0,b_1,b_2,b_3)=(2,4,4,17c_r-9)$. The prefix gives $f=10/17$. The D2.3 control $3/5$ uses $(2,2,9)$, residual $1/5$, and blocks $(6,2,2,5c_r-1)$.

## 3. Explicit families strictly beyond D2.3

**Theorem B2.2.** Each row below specifies infinitely many distinct frequencies in $\mathcal S\cap\mathbb Q$ missed by D2.3. Use the initial multipliers $(2,2,5)$, so $f=23/40+u_1/40$.

1. **Fixed residuals with odd denominator.** For every odd $B\ge7$, take $u_r=(B+1)/(2B)$, $b_0=2$, $p=B-1$, and $b_3=Bc_r-(B+1)/2$. This gives $f=47/80+1/(80B)$. The witness $B=17$ is $10/17$.
2. **Fixed residuals with even denominator.** For $n\ge1$, choose $p=(6n+1)^2$, $B=7p+1$, and $A=(B+7)/3$. Take $u_r=A/B$, $b_0=3$, $b_1=b_2=6n+1$, and $b_3=Bc_r-A$. The numerator is integral and coprime to $B$, since $3A-B=7$ and $B\equiv1\pmod7$. This gives $f=7/12+7/(120B)$.
3. **Adaptive two-block cycles.** Choose any composite $p\ge4$ and odd $z\ge3$, and set $B=2pz-1$, $A=(B+z)/2$. At odd $r$ take $(u_r,u_{r+1})=(A/B,1/B)$ and use $b_0=2$, $b_1b_2=p$, $b_3=2$. This uses $c_r=1$ and $H=(B-1)/2$. At even $r$ take $(u_r,u_{r+1})=(1/B,A/B)$ and use $b_0=B+1$, $b_1b_2=B-1$, $b_3=Bc_r-A$. This gives $f=47/80+z/(80B)$, distinct as $z$ varies with $p$ fixed. The starting residual is reduced since $\gcd(B,z)=1$. It fails B2.1 because $u_r>1/2$ forces $b_0=2$ in any identity with $H=1$, and $z\nmid B-1=2pz-2$.
4. **One-block stem with denominator drop.** For every $B\equiv1\pmod4$ with $B\ge9$, prescribe $u_1=(9B+1)/(16B)$. Use $(2,2,2,2)$ at $r=1$, where $c_1=1$, giving $u_2=1/B$. For $r\ge2$ apply D2.3's fixed block with $p=B-1$ and the true $c_r$. This gives $f=377/640+1/(640B)$. The reduced denominator changes from $8B$ to $B$, because $\gcd(9B+1,16B)=2$ under the given congruence.

*Proof of strict novelty at the frequency level.* All the frequencies above exceed $7/12$, so $a_3<1/(f-1/2)<12$ forces $a_3=8$ in any representation. If the same frequency had a D2.3 representation with third multiplier $m$, its first residual would be $2-m(2-u_1)/5$. In cases 1, 3, and 4, $1/2<u_1\le4/7$. Thus $m\le6$ gives a residual strictly above $1/5$, and $m\ge7$ gives a nonpositive residual. In case 2, $1/3<u_1<4/7$, so $m\le5$ gives a residual above $1/5$, and $m\ge7$ gives a negative residual. The sole remaining $m=6$ gives $14/(5B)$, whose reduced numerator is $7$ because $B$ is even and coprime to $7$. D2.3 requires a unit fraction at most $1/5$. The identities and strict causality from §1 apply to every block in all four cases. ∎

**Longer periods and aperiodic choices.** For odd $B\ge7$, both $A/B=(B+1)/(2B)$ and $1/B$ satisfy B2.1. Start at $A/B$ and prescribe either state at every later block. Use its $H=1$ block with the chosen successor. This produces any least residual period $h\ge2$ by repeating one $A/B$ followed by $h-1$ copies of $1/B$. Taking the high state precisely at powers of two instead gives a non-eventually-periodic residual sequence with the same frequency and stabilized denominator $B$. In case 3 the high state can be inserted at any subset of odd positions containing the first one. Use the prescribed odd block at each such position and use the low state's $H=1$ rule everywhere else. This gives least periods $2h$ for all $h\ge1$ and aperiodic examples for the same new frequencies as case 3.

## 4. Exact criterion for periodic tails and finite stems

**Theorem B2.3.** Fix a finite stem ending just before block $R$, whose period length $a_{4R}$ fixes $\theta$ modulo $2^e$. Fix a proposed residual period $h$, with $e=v_2(h)$, and a proposed cyclic list of reduced residuals $A_i/B$ for $0\le i<h$, all below $5/8$. The following tests characterize realization of this residual list by a continuation of the stem. Each phase has block indices $r\equiv R+i\pmod h$.

- If $R+i+\theta\equiv0\pmod{2^e}$, require $B-1=p(bA_i-B)$ for a composite $p$ and $b\ge2$. Use $j=Bc_r-A_{i+1}$.
- Otherwise let $c=1+v_2(R+i+\theta)\le e$. Require a positive divisor $H$ of $Bc-A_{i+1}$ with quotient $j\ge2$, and solve $B-H=p(bA_i-B)$ with a composite $p$ and $b\ge2$.

Here $B\ge2$ and the index $i+1$ is cyclic. A stem fixes the necessary residue of $\theta$ whenever $a_{4R}\ge e+2$, since all omitted terms in $\Omega$ then vanish modulo $2^{e+2}$. For an odd period every phase uses the first test. For an even period and a period-two list beginning at block $1$, the first test applies to the even phase, and the other test uses $c=1$.

*Proof.* Denominator divisibility (§5) forces equal denominators around a cycle. A phase in the first test encounters every $c\ge e+1$ infinitely often, by solving the valuation congruence together with $r\equiv R+i\pmod h$. The odd factor of $h$ imposes an independent congruence. Since $\gcd(A_{i+1},B)=1$, Dirichlet's theorem provides a prime $Bc-A_{i+1}$ with $c\ge e+1$. This forces $H=1$ at an occurrence in that phase. Conversely the first test implies $B\ge5$ and works for every actual $c$, even for a negative successor. For other phases the valuation is constant, and the second test is precisely the block equation. Both tests are finite by factoring $|B-H|$ and checking $bA_i=B+(B-H)/p$. The case $H=B$ cannot occur because the successor is reduced with denominator $B>1$. The bounded cyclic list telescopes. ∎

Consequently the denominators that support any periodic residual tail are exactly the fixed-point denominators $B$ with $B-1$ composite. For a **given rational frequency**, the following arithmetic procedure characterizes the frequencies with an eventual periodic residual representation, including every finite-prefix plus universal fixed-point construction.

1. Put $g=f-1/2$. Enumerate composite $a_3/2$ with $8\le a_3<1/g$, its factorizations, and integers $m_3\ge2$ with $0<2-m_3(1-a_3g)<5/8$. Set $u_1=2-m_3(1-a_3g)$.
2. Enumerate stems to any proposed block $R$. At block $r$, try successors $v=C/B$ of $u=A/B$ in the finite range $|v|\le4(r+1)+1$ and $v<5/8$, excluding integers by §5. The divisor test of B2.3 uses the known $c_r$ and also works when $v$ reduces to a proper divisor of $B$. Keep the actual prefixes for evaluating $c_r$.
3. Try a period $h$ with $a_{4R}\ge v_2(h)+2$. At stabilized denominator $B$ the list can be drawn from the finite range $-e/15\le A_i/B<5/8$. Indeed if its minimum $x$ is nonpositive, it occurs at a constant-$c$ phase, since an $H=1$ phase has positive input. Then $x=(K+x_{\rm next})/M\ge(-e+x)/16$, giving $x\ge-e/15$. Apply B2.3 and require the first entry to match the stem. For a universal fixed target simply take $h=1$ and apply B2.1.

The search for any fixed stem length and candidate period is finite. The union over lengths and periods is exact for eventually periodic residuals, since a periodic tail can always be entered later, after the required bits of $\theta$ become causal. This gives a sufficient condition on general rational $f$ by finite certificates. It leaves unrestricted rational membership open and does not require the greedy irrational inverse selection of D2.2 to survive a rational cut point.

The two-block test also classifies odd-block returns to a prescribed $u=A/B$ when each allowed intermediate is required to admit a universal return edge. Test the finitely many reduced $v=C/B\in(0,5/8)$ from B2.1 against the $c=1$ divisor test for $u\to v$. Any such $v$ supports a return on every even block, and any nonempty set of passing intermediates can be selected using the next causal $c_{2s}$ already known at block $2s-1$. For example, at odd $B\ge7$ and $u=(B+1)/(2B)$ one can choose the intermediate to be $1/B$ when $c_{2s}=2$ and $u$ when $c_{2s}>2$. This criterion covers selectors with universal return edges. Selectors that rely on intermediate states usable only at selected even inputs are outside this classification.

## 5. Denominator stabilization for arbitrary rational chains

**Proposition B2.4.** If the frequency is rational and $d_r$ is the reduced denominator of $U_{4r}$, then $d_{r+1}=d_r/\gcd(d_r,M_r)$. Thus $d_r$ stabilizes at some $d_*$ and each sufficiently late multiplier is coprime to $d_*$. The seven denominators $1,2,3,4,6,8,12$ cannot be the stabilized value. In particular no block residual can have one of these denominators because every divisor of each is on the list.

*Proof.* The prefix equation makes the initial residual rational, and the integer inverse map gives the formula. Even though a general chain can have negative residuals, it has arbitrarily late adjacent positive residuals starting at an odd block. To see this, for $E\ge3$ choose $q_E\in[2^E,2^{E+1})$ with $q_E+\theta\equiv0\pmod{2^E}$. For $1\le j<2^E$ we have $c_{q_E+j}=1+v_2(j)$. For $r=q_E+1$ or $q_E+2$, discarding positive terms after the first one gives

$$
b_0 U_{4r}\ge1-\frac18\sum_{\ell\ge0}\frac{c_{r+\ell}}{16^\ell}.
$$

For $0\le\ell<2^{E-1}$, $c_{r+\ell}\le\ell+3$, and $\sum_{\ell\ge0}(\ell+3)/16^\ell=736/225<8$. The remaining series tends to zero using $c_{r+\ell}\le4(r+\ell)+2$ and $r\le2^{E+1}+1$. Both residuals are therefore positive for large $E$, and $q_E+1$ is odd since $\theta$ is even. At that block $c_r=1$ and the positive successor gives $U_{4r}>1/b_0$. If $s$ is the least integer $\ge2$ coprime to $d_*$, the upper bound is $U_{4r}<(1+1/s^2)/b_0$. These inequalities exclude the listed denominators as follows.

- Denominator $1$ has no positive candidate below $5/8$. For $2$ the upper bound $10/27$ excludes $1/2$.
- For $3$ the only candidate is $1/3$, which needs $b_0\ge4$ and hence lies above the upper bound $5/16$.
- For $4$ only $1/4$ is below $10/27$. It needs odd $b_0\ge5$, giving upper bound $2/9$.
- For $6$ and $12$, the upper bound $26/125$ leaves only $1/6$ and $1/12$, respectively. The strict lower inequality requires $b_0\ge7$ or $b_0\ge13$, giving upper bounds $26/175$ and $26/325$.
- For $8$, the upper bound $10/27$ leaves only $1/8$. It needs odd $b_0\ge9$, giving upper bound $10/81$.

Stabilization alone imposes no eventual periodicity on the residual sequence, as the explicit aperiodic schedules show. The criterion $B-1$ composite classifies periodic tails. For arbitrary rational chains the coprimality and positivity argument above supplies necessary conditions on $d_*$.

**Small target checks.** The frequencies $4/7$, $6/11$, $7/13$, $8/13$, $9/17$, $11/18$, $10/19$, $11/19$, and $11/20$ already occur in D2.3. The reduced denominators $8$ and $14$ have no interior target. D2.4 excludes $7/12$ and $9/16$. For the additional exclusion $13/24$, the only pairs $(a_3,u_1)$ with $0<u_1<5/8$ are $(12,1/2)$, $(16,1/3)$, $(18,1/2)$, $(18,1/4)$, $(20,1/2)$, $(20,1/3)$, and $(20,1/6)$. All fail the denominator condition. The residuals $1/4$, $1/6$, $1/8$, and $1/12$ therefore cannot occur even after a finite stem. The nonunit examples $2/7$ and $3/11$ pass the universal test.

## 6. Exact replay

**Finite certificate.** The replay builds 71 chains through 384 blocks each and checks 550 further all-2 blocks, for 27,814 blocks total. It obtains 111,472 trailing-run valuations directly from the word recursion modulo $2^{128}$, checks them against the final ruler residue, and also computes 524 of them from full word integers with bit-count checks on the corresponding prefixes. The replay checks 151 periodic phases, 960 causal lookahead inputs, five strict denominator drops, and 59 construction witnesses representing 19 distinct frequencies missed by D2.3. It checks all 13 reduced interior targets at the requested small denominators and the separate $3/5$ control. Exact constructed inputs reach $c_r=10$, and the shortest final $a_{4R+4}$ has 2,437 bits. The output is identical in ordinary and optimized Python on Windows and Hail. [Verifier](../../scripts/phase48_b2_lambert_constructions_sol.py)
