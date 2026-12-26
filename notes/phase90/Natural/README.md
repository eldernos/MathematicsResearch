# Multi-slot carry recursion and a local obstruction for increasing-order reciprocal primes

**Verdict (Honest stop — sharp scoped obstruction and exact reduction).** **Paper proof** with **Finite certificate** ([check.py](check.py), [expected.txt](expected.txt)). For the unmodified increasing decimal prime order, we establish: (i) the exact maximal base-power divisibility $10^{2k_i-1}\parallel I_i$ for all $i\ge4$ (including every length crossing $k_i=k_{i-1}+1$ and the exact 2-adic/5-adic behavior at $p_1=2,p_3=5,p_4=7,p_5=11$), sharpening GF-643's prime-residue reconstruction threshold to $i\ge4,k_i\ge h+1$; (ii) the exact signed one-step and two-step carry recursions for both the GF-643 grid $\mathcal G_i$ and the maximal base-cleared grid $\widehat{\mathcal G}_i$; (iii) an exact unreduced pullback redundancy theorem showing that once $\widehat m_{i_0}>M$ and $k_{i_0}\ge h+1$, every rational $x=K/(d10^M)$ automatically satisfies all prime CRT congruences, unit conditions, exact $2$- and $5$-adic valuations, and algebraic zero-carry recursions for $i>i_0$, while on the true sequence $C_i=0$ for all $i>i_0$ is equivalent to $U\in\mathcal G_{i_0}$ and $C_i\neq0$ infinitely often is equivalent to $U\notin\bigcup_{j\ge i_0}\mathcal G_j$; and (iv) a sharp scoped multi-slot obstruction ($\forall d,h,r\ \exists i_*\ \forall i\ge i_*\ \exists\delta_{\rm pass},\delta_{\rm fail}$) proving that while adjacent-slot compatibility uniformly breaks the two-prime deletion ambiguity ($\Lambda_{i,2}^{(2)}(d)<1$ for every $d$ and $i$, dropping to zero lifts on concrete cuts) and $\widehat{\mathcal G}_i$ has $\widehat\Lambda_i^{(2)}(d)<1$ at crossings for $d=1$ (and eventually for $d\le11$, though intra-class hatted widths can exceed $1$ with multiple passing lifts), omitting $r+1$ preceding primes (or $r+2$ for $\widehat{\mathcal G}_j$) via cut-dependent shifts restores both exact $r$-slot passing chains ($C'_j=0$ at every step, one common rational) and no-wraparound final-slot failures while keeping all $r$ final prime residues, all $r$ heads, all exact denominators $D_j$, and the stated decimal residues unmodified. This rules out any test valid for every completion of those retained data, without precluding invariants of the full initialized prefix, the unique fully initialized CRT representative, or consistency across moving windows. Irrationality — and even non-terminating status ($d=1$) — of the increasing-order continuing reciprocal-prime sum $U$ remains **Open**. This constant is strictly distinct from the Copeland–Erdős constant (`BC-48`, which is untouched) and from reordered or random-permutation reciprocal-prime series.

## 1. Exact signed grid test, exceptional primes, maximal clearing, and $d$ vs. $d/\mathrm{rad}(d)$

List the primes strictly increasingly as $p_1=2,p_2=3,p_3=5,p_4=7,p_5=11,\ldots$, with decimal lengths $k_i=\lfloor\log_{10}p_i\rfloor+1$, cumulative lengths $S_0=0$ and $S_i=\sum_{j=1}^i k_j$, heads $a_i=10^{k_i-1}/p_i$, partial sums $V_0=0$ and $V_i=\sum_{j=1}^i 10^{-S_{j-1}}a_j$, and limit $U=\lim_i V_i$.

### 1.1. Strict bounds, endpoint inclusivity, and exceptional primes $2$ and $5$

For every $i\ge1$, $10^{k_i-1}$ is either $1$ ($k_i=1$) or composite $2^{k_i-1}5^{k_i-1}$ ($k_i\ge2$), so $p_i\neq 10^{k_i-1}$. Hence $10^{k_i-1}+1\le p_i\le 10^{k_i}-1$ and $10^{k_i-1}+1<10^{k_i}$ hold for **every** prime $p_i$ in base $10$, including $p_1=2$ ($a_1=1/2$) and $p_3=5$ ($a_3=1/5$). Consequently, for every $i\ge1$:

$$
\frac{1}{10}<a_i\le\frac{10^{k_i-1}}{10^{k_i-1}+1}<1-10^{-k_i}.
$$

Summing the strict upper bounds telescopes, so the normalized tails $t_i=10^{S_i}(U-V_i)$ satisfy $t_i\in(1/10,1)$ for all $i\ge0$ and the recursion $t_{i-1}=a_i+10^{-k_i}t_i$ for all $i\ge1$. Thus $U\in A_i=(V_i+10^{-S_i-1},\,V_i+10^{-S_i})$ with strict closure nesting $\overline{A_{i+1}}\subset A_i$ for every $i\ge0$.

Fix an integer $d\ge1$ with $\gcd(d,10)=1$, and let $h\ge0$ satisfy $10^h\ge 9d/10$ (equivalently $10^{h+1}\ge 9d$). Because $9\nmid 10^{h+1}$, the inequality is **always strict**: $10^{h+1}>9d$. Put $m_i=S_{i-1}-h$, $\ell_i=k_i+h=S_i-m_i$, and $\mathcal G_i=(d10^{m_i})^{-1}\mathbb Z$. Write $P_i=1$ for $p_i\in\{2,5\}$ and $P_i=p_i$ otherwise, $D_0=1$, $D_i=\prod_{j=1}^i P_j$, $I_i=D_i 10^{S_i}V_i$, $L_i=\mathrm{lcm}(D_i,d)$, $M_i=L_i/d=D_i/\gcd(D_i,d)$, and $N_i=(L_i/D_i)I_i$. Because $D_i$ is squarefree and coprime to $10$, $\gcd(M_i,10d)=1$ and $\gcd(L_i,10)=1$ hold for all $i\ge0$.

A rational $x=(N_i+E)/(L_i 10^{S_i})$ lies in $A_i\cap\mathcal G_i$ if and only if

$$
\frac{L_i}{10}<E<L_i,\qquad E\equiv -N_i\pmod{M_i 10^{\ell_i}}.
$$

Since $M_i 10^{\ell_i}\ge M_i 10^{h+1}>9d M_i=9L_i>L_i$, the unique candidate is the least nonnegative residue $E_i=(-N_i)\bmod(M_i 10^{\ell_i})\in[0,M_i 10^{\ell_i})$. Regarding endpoint inclusivity: $A_i$ is strictly open; $L_i/10$ is never an integer (as $\gcd(L_i,10)=1$); $E_i=L_i$ is strictly excluded. Thus slot $i$ passes if and only if $L_i<10E_i<10L_i$ (equivalently $\lfloor L_i/10\rfloor+1\le E_i\le L_i-1$).

### 1.2. Exact 2-adic and 5-adic valuations of $I_i$ and maximal base-power clearing

The initialized integer obeys $I_0=0$ and $I_i=P_i 10^{k_i}I_{i-1}+(D_i 10^{2k_i-1})/p_i$, with $\gcd(I_i,D_i)=1$ for all $i\ge0$.

**Proposition 1 (Exact base-power valuations and sharpened clearing threshold).**
1. The first five slots have exact valuations $(v_2(I_i),v_5(I_i))$ given by $(0,1)$ at $p_1=2$ ($I_1=5$), $(5,1)$ at $p_2=3$ ($I_2=160$), $(1,0)$ at $p_3=5$ ($I_3=1606$), $(1,2)$ at $p_4=7$ ($I_4=112450$), and $(5,3)$ at $p_5=11$ ($I_5=123716000$).
2. For every $i\ge4$, $10^{2k_i-1}\parallel I_i$ (i.e., $\min(v_2(I_i),v_5(I_i))=2k_i-1$). For every $i\ge6$ — including every length crossing $k_i=k_{i-1}+1\ge3$ — we have the exact congruence
   $$
   I_i\equiv D_{i-1}10^{2k_i-1}\pmod{10^{2k_i}},\qquad v_2(I_i)=v_5(I_i)=2k_i-1,
   $$
   and identical valuations hold for $N_i=(L_i/D_i)I_i$ since $\gcd(L_i/D_i,10)=1$.
3. Consequently, $10^{\ell_i}\mid N_i$ holds whenever $i\ge4$ and $k_i\ge h+1$ (sharpening GF-643's requirement $k_{i-1},k_i\ge h+1$). At all such slots, every exponent $m_i-S_{j-1}+k_j-1$ ($1\le j\le i$) is nonnegative (and at least $1$ for $p_j\in\{2,5\}$), $E_i=10^{\ell_i}z_i$ with $z_i=(-10^{-\ell_i}N_i)\bmod M_i\in[0,M_i)$, and slot $i$ passes if and only if
   $$
   \frac{L_i}{10^{\ell_i+1}}<z_i<\frac{L_i}{10^{\ell_i}}\iff L_i<10^{\ell_i+1}z_i<10L_i.
   $$
   Because $\gcd(L_i,10)=1$ and $\ell_i\ge1$, neither endpoint $L_i/10^{\ell_i+1}$ nor $L_i/10^{\ell_i}$ is an integer.

**Proof.** Parts (1) and $i=4,5$ are direct exact arithmetic; note that at $i=4$, $p_3=5$ leaves $I_3=1606\equiv 1\pmod 5$ so $7\cdot1606+3=11245$ acquires an extra factor of $5$, and at the $1\to2$ length crossing $i=5$, $k_5+(2k_4-1)=3=2k_5-1$ causes $11\cdot11245+21=123716\equiv0\pmod 4$ to gain two extra factors of $2$. At $i=6$ ($p_6=13,k_6=2$), the old term $p_6 10^2 I_5$ has valuation pair $(v_2,v_5)=(7,5)$, both at least $4=2k_6$, so $I_6\equiv D_5 10^3\pmod{10^4}$ and $v_2(I_6)=v_5(I_6)=3=2k_6-1$. For $i\ge7$, induction from $v_q(I_{i-1})=2k_{i-1}-1$ gives $v_q(p_i 10^{k_i}I_{i-1})=k_i+2k_{i-1}-1$ for both $q\in\{2,5\}$. Since Bertrand's postulate ensures $k_i-k_{i-1}\in\{0,1\}$, we have $k_i+2k_{i-1}-1\ge 3k_i-3\ge 2k_i$ whenever $k_i\ge3$, and for $k_i=2$ ($i\ge7$) we have $k_{i-1}=2$ so $k_i+2k_{i-1}-1=5>4=2k_i$. Since $\gcd(D_{i-1},10)=1$, the second term $D_{i-1}10^{2k_i-1}$ dominates modulo $10^{2k_i}$. Part (3) follows immediately since $\ell_i=k_i+h\le 2k_i-1\iff k_i\ge h+1$, and for $j\le i-1$ we check $m_i-S_{j-1}+k_j-1=(S_{i-1}-S_j)+2k_j-1-h\ge 0$ (even at $k_i=h+1,k_{i-1}=h$, where $j=i-1$ gives $2h-1-h=h-1\ge0$ for $h\ge1$). $\square$

### 1.3. Exact distinction between $d$ and the stabilized two-class minimum $d_0/\mathrm{rad}(d_0)$

Once $p_i\ge\max(\{0\}\cup\{p:p\mid d\})$, we have $\gcd(D_i,d)=\mathrm{rad}(d)$, $M_i=D_i/\mathrm{rad}(d)$, and $L_i/D_i=d/\mathrm{rad}(d)=:q_d$. If $U$ is rational with exact reduced off-base denominator $d_0$ (so $U=A/(d_0 2^a 5^b)$ in lowest terms with $\gcd(d_0,10)=1$), then:

- In the initialized slot test with parameter $d$, a permanent passing chain occurs if and only if $d_0\mid d$. Writing the unique grid candidate as $x_i=K_i/(d 10^{m_i})$ (where $M_i K_i=10^{-\ell_i}N_i+z_i$), along any permanent passing tail (where eventual compatibility forces $x_i=U$ identically) the exact off-base denominator is recovered by $d_0=d/\gcd(d,K_i)$. (Mere stabilization of $\gcd(D_i,d)$ does not identify an isolated hit with $U$.)
- In the Phase 87/88 uninitialized two-class test, $D_k^{\rm cl}10^{s_k}U-I_k^{\rm cl}$ eventually has reduced denominator $q_0=d_0/\mathrm{rad}(d_0)$, so the two-class minimum stabilizes at $Q_k=q_0$.
- For **every** fixed $q_0\ge1$ coprime to $10$, the fiber of exact off-base denominators giving $Q_k\to q_0$ is **infinite**: it consists precisely of all integers $d_0=q_0\cdot\mathrm{rad}(q_0)\cdot s$ where $s\ge1$ is squarefree and $\gcd(s,10q_0)=1$.

In particular, $q_0=1$ encompasses **all** squarefree off-base denominators $d_0\in\{1,3,7,11,13,21,33,77,\ldots\}$, whereas the slot test at $d=1$ tests **only** terminating decimals ($d_0=1$). Ruling out a permanent chain for $d=1$ therefore does not even exclude $Q_k\to1$; excluding $Q_k\to q_0$ requires excluding permanent chains across the entire infinite squarefree family $q_0\mathrm{rad}(q_0)s$.

## 2. Signed two-prime carry recursion, length crossings, and the maximal base-cleared grid $\widehat{\mathcal G}_i$

Assume $i\ge5$ and $k_{i-1}\ge h+1$ (so $10^{\ell_{i-1}}\mid N_{i-1}$ and $10^{\ell_i}\mid N_i$). Define the grid spacing $\delta_i=1/(d10^{m_i})$ and the grid coordinate $K_i=(10^{-\ell_i}N_i+z_i)/M_i\in\mathbb Z$, so that $x_i=K_i/(d10^{m_i})=V_i+10^{\ell_i}z_i/(L_i 10^{S_i})\in\mathcal G_i$ is the unique point of $\mathcal G_i$ in $[V_i,V_i+\delta_i)$. Put $\Delta_i=k_i-k_{i-1}\in\{0,1\}$ and define the integer carry $C_i=K_i-10^{k_{i-1}}K_{i-1}$. Since $m_i-m_{i-1}=k_{i-1}$, we have $x_i=x_{i-1}\iff C_i=0$.

### 2.1. Exact one-step and two-step carry recursions

**Proposition 2 (Joint two-prime carry recursion across intra-class steps and length crossings).**
1. *(Main regime, $i\ge5$, $k_{i-1}\ge h+1$, $p_i\nmid 10d$)* Then $L_i=p_i L_{i-1}$, $M_i=p_i M_{i-1}$, $N_i=p_i 10^{k_i}N_{i-1}+L_{i-1}10^{2k_i-1}$, and dividing by $10^{\ell_i}$ yields the exact unconditional identity (holding for both $\Delta_i=0$ and length crossings $\Delta_i=1$):
   $$
   z_i=\widetilde z_i+M_i C_i,\qquad
   \widetilde z_i:=p_i 10^{k_{i-1}}z_{i-1}-L_{i-1}10^{k_i-1-h},\qquad
   C_i=-\lfloor\widetilde z_i/M_i\rfloor.
   $$
2. *(Pre-stabilization prime $i\ge5$, $k_{i-1}\ge h+1$, $p_i\mid d$, $p_i\notin\{2,5\}$)* Then $L_i=L_{i-1}$, $M_i=M_{i-1}$, $N_i=10^{k_i}N_{i-1}+(L_{i-1}/p_i)10^{2k_i-1}$, and $z_i=(10^{k_{i-1}}z_{i-1}-(L_{i-1}/p_i)10^{k_i-1-h})+M_i C_i$.
3. *(Direct algebraic compatibility proof)* Under (1), if slot $i-1$ passes then $L_{i-1}/10^{\ell_{i-1}+1}<z_{i-1}<L_{i-1}/10^{\ell_{i-1}}$. Substituting into $\widetilde z_i$ and using the sharp head bounds $1/10<a_i<1-10^{-k_i}$ yields
   $$
   \left(-\frac{9d}{10^{h+1}}+\frac{d}{10^{k_i+h}}\right)M_i<\widetilde z_i<\frac{9d}{10^{h+1}}M_i<M_i.
   $$
   Hence $C_i\in\{0,1\}$. If $C_i=1$, then $z_i=\widetilde z_i+M_i>(1-\frac{9d}{10^{h+1}})M_i+\frac{L_i}{10^{\ell_i}}>\frac{L_i}{10^{\ell_i}}$, forcing slot $i$ to fail. The sharp term $+10^{-k_i}$ from $a_i<1-10^{-k_i}$ is **sufficient** uniformly for all admissible $d,h,k_i$ (using $1-9d/10^{h+1}>0$); by contrast, the coarse bound $a_i<1$ fails whenever $9d/10^{h+1}+d/10^{k_i+h}\ge1$ (for instance at $d=111,h=2,k_i=3$, inside Proposition 2's range, whereas for $d=11,h=1,k_i=3$ the coarse sum $0.9911$ is already below $1$). Thus adjacent passes force $C_i=0$ and $z_i=\widetilde z_i$.
4. *(Two-step / last-two-primes recursion)* If **$i\ge6$** (so the first cleared index satisfies $i-2\ge4$; at $i=5,d=1,h=0$ we have $10\nmid I_3$), $p_{i-1},p_i\nmid 10d$, and $k_{i-2}\ge h+1$, iterating (1) gives
   $$
   z_i=p_i p_{i-1}10^{k_{i-1}+k_{i-2}}z_{i-2}
       -L_{i-2}\!\left(p_i 10^{2k_{i-1}-1-h}+p_{i-1}10^{k_i-1-h}\right)
       +M_i\!\left(10^{k_{i-1}}C_{i-1}+C_i\right).
   $$

### 2.2. The maximal base-cleared grid $\widehat{\mathcal G}_i$ and $r$-consecutive pass reduction

By Proposition 1, $10^{2k_i-1}\mid N_i$ for all $i\ge4$. Set $\widehat N_i=N_i/10^{2k_i-1}\in\mathbb Z$, $y_i=(-\widehat N_i)\bmod M_i\in[0,M_i)$, $\widehat K_i=(\widehat N_i+y_i)/M_i$, and $\widehat{\mathcal G}_i=(d10^{\widehat m_i})^{-1}\mathbb Z$ where $\widehat m_i=S_i-2k_i+1=S_{i-1}-k_i+1$.

**Proposition 3 (Grid inclusion hierarchy and $r$-slot equivalence).**
1. For all $i\ge5$ with $k_i\ge h+1$, we have $m_{i-1}\le\widehat m_i\le m_i$ (specifically $\widehat m_i-m_{i-1}=h+1-\Delta_i\ge h\ge0$ and $m_i-\widehat m_i=k_i-1-h\ge0$), hence
   $$
   \mathcal G_{i-1}\subset\widehat{\mathcal G}_i\subset\mathcal G_i.
   $$
   For $d=1,h=0$ at every length crossing ($\Delta_i=1$), $\widehat{\mathcal G}_i=\mathcal G_{i-1}$ identically.
2. For $i\ge4,k_i\ge h+1$, $A_i\cap\widehat{\mathcal G}_i\neq\varnothing$ holds if and only if $L_i/10^{2k_i}<y_i<L_i/10^{2k_i-1}$, which in turn holds if and only if both $A_i\cap\mathcal G_i\neq\varnothing$ and $10^{k_i-1-h}\mid z_i$. For **$i\ge5$** and $p_i\nmid 10d$, $y_i$ obeys the $h$-independent recursion
   $$
   y_i=p_i 10^{2k_{i-1}-k_i}y_{i-1}-L_{i-1}+M_i\widehat C_i,\qquad
   \widehat C_i=\widehat K_i-10^{2k_{i-1}-k_i}\widehat K_{i-1},
   $$
   and for $i\ge5$ with $p_i\mid d$ ($p_i\notin\{2,5\}$), $y_i=10^{2k_{i-1}-k_i}y_{i-1}-(L_{i-1}/p_i)+M_i\widehat C_i$. Iterating for $i\ge6$ with $p_{i-1},p_i\nmid 10d$ gives the two-step hatted recursion
   $$
   y_i=p_i p_{i-1}10^{2k_{i-2}+k_{i-1}-k_i}y_{i-2}
       -L_{i-2}\!\left(p_i 10^{2k_{i-1}-k_i}+p_{i-1}\right)
       +M_i\!\left(10^{2k_{i-1}-k_i}\widehat C_{i-1}+\widehat C_i\right).
   $$
3. For any fixed $r\ge1$ and $i\ge r$, adjacent compatibility and interval nesting give an exact equivalence: slots $i-r+1,\ldots,i$ all pass $\mathcal G_j$ if and only if $A_i\cap\mathcal G_{i-r+1}\neq\varnothing$.
   Put $R_{i,r}=S_i-m_{i-r+1}=(S_i-S_{i-r})+h$, $e_{i,r}=(-N_i)\bmod 10^{R_{i,r}}$, and $w_{i,r}=(-10^{-R_{i,r}}(N_i+e_{i,r}))\bmod M_i\in[0,M_i)$. Once $L_i>10^{R_{i,r}+1}$, this holds if and only if
   $$
   \frac{L_i/10-e_{i,r}}{10^{R_{i,r}}}<w_{i,r}<\frac{L_i-e_{i,r}}{10^{R_{i,r}}}.
   $$
   In particular, for $r=2$ with **$i\ge5$**, $k_{i-1}\ge h+1$, and $p_i\nmid 10d$, the first term $p_i 10^{k_i}N_{i-1}$ vanishes modulo $10^{R_{i,2}}=10^{k_i+k_{i-1}+h}$ (since $i-1\ge4$ gives $10^{2k_{i-1}-1}\mid N_{i-1}$ and $k_i+2k_{i-1}-1\ge k_i+k_{i-1}+h$), leaving only the final prime $p_i$:
   $$
   e_{i,2}=(-L_{i-1}10^{2k_i-1})\bmod 10^{k_i+k_{i-1}+h}.
   $$
   At every intra-class step ($\Delta_i=0$), $R_{i,2}=2k_i+h>2k_i-1$, so $e_{i,2}\neq0$. At a length crossing ($\Delta_i=1$), the modulus exponent is $2k_i-1+h$, so $e_{i,2}=0$ holds **if and only if $h=0$** (requiring $d=1$ with minimal height $h=0$; for instance, the admissible non-minimal choice $d=1,h=1$ at $i=26$ gives $e_{26,2}=300000\pmod{10^6}$).

## 3. Attempts on $d=1$ and fixed $d$, Exact Pullback Redundancy, and Deletion Controls

We attempted to rule out a permanent chain first for $d=1$ (terminating decimals) and then for fixed $d$ coprime to $10$ via: (a) 2-adic/5-adic valuation forcing on $z_i$ ($v_2(z_i)=v_5(z_i)=k_i-1-h$, which is an eventual necessary condition under a permanent chain, not an identity for arbitrary true least representatives); (b) non-vanishing of the carry $C_i$ or non-eventual-constancy of the always-convergent sequence $K_i/10^{S_{i-1}}=(d/10^h)x_i$; (c) length-crossing reduction $y_i=y_i\bmod D_{i-2}$ at $d=1$ crossings, which is conditional on a hatted hit (when $A_i\cap\widehat{\mathcal G}_i\neq\varnothing$, $p_{i-1}p_i/10^{2k_i-1}<1$ forces $y_i<D_i/10^{2k_i-1}<D_{i-2}$; unconditionally, at $p_{26}=101$ the true $y_{26}$ already exceeds $D_{24}$); (d) maximal base-cleared single-slot and two-slot CRT congruences modulo $M_i$ and $10^{R_{i,r}}$; and (e) bounded-window ($r$-slot) comparisons keeping the actual final prime residues. Every attempted route was tested against pullback redundancy and the mandatory final-two-residue deletion control; none survives to give an infinite exclusion, for the following three rigorous reasons.

### 3.1. Theorem A (Exact Pullback Redundancy)

**Theorem A.** Fix integers $d\ge1$ with $\gcd(d,10)=1$, $h\ge0$ with $10^{h+1}>9d$, $M\ge0$, and an anchor index $i_0\ge6$ such that $p_i\nmid 10d$ for all $i>i_0$, $\widehat m_{i_0}=S_{i_0}-2k_{i_0}+1>M$, and $k_{i_0}\ge h+1$. For **every** integer $K$, the rational $x=K/(d10^M)$ defines the **unreduced signed pullback** integers $y_i(x)=L_i 10^{\widehat m_i}(x-V_i)=M_i 10^{\widehat m_i-M}K-\widehat N_i\in\mathbb Z$ and $z_i(x)=10^{k_i-1-h}y_i(x)\in\mathbb Z$ which satisfy:
1. *(Algebraic zero-carry recursions for all $i>i_0$)* $y_i(x)=p_i 10^{2k_{i-1}-k_i}y_{i-1}(x)-L_{i-1}$ and $z_i(x)=p_i 10^{k_{i-1}}z_{i-1}(x)-L_{i-1}10^{k_i-1-h}$, across all intra-class steps and length crossings;
2. *(Prime CRT and unit conditions for all $i\ge i_0$)* $y_i(x)\equiv-\widehat N_i\pmod{p_j}$ and $z_i(x)\equiv-10^{-\ell_i}N_i\pmod{p_j}$ for every $p_j\mid M_i$, and $\gcd(y_i(x),M_i)=\gcd(z_i(x),M_i)=1$;
3. *(Base-power congruences and exact valuations for all $i\ge i_0$)* $y_i(x)\equiv-\widehat N_i\pmod{10^{\widehat m_i-M}}$ with $\widehat m_i-M\ge1$, $y_i(x)\neq0$, $z_i(x)\neq0$, $v_2(|y_i(x)|)=v_5(|y_i(x)|)=0$, and $v_2(|z_i(x)|)=v_5(|z_i(x)|)=k_i-1-h$.

Here the zero carries in (1) are algebraic differences of coordinates for one fixed $x$; the unreduced pullbacks $(y_i(x),z_i(x))$ need not lie in $[0,M_i)$ or satisfy the floor selection $C_i=-\lfloor\widetilde z_i/M_i\rfloor$ of the true least residues.

Conversely, on the **true** sequence $(z_i,K_i)$ (defined for $i\ge i_0$ once $i_0\ge4$ and $k_{i_0}\ge h+1$), where $K_i/10^{S_{i-1}}=(d/10^h)x_i$ always converges to $(d/10^h)U$:
- $C_i=0$ for **all** $i>i_0$ holds **if and only if** $U\in\mathcal G_{i_0}$;
- $C_i\neq0$ for **infinitely many** $i$ (equivalently, $K_i/10^{S_{i-1}}$ is not eventually constant) holds **if and only if** $U\notin\bigcup_{j\ge i_0}\mathcal G_j$.

**Proof.** For $i\ge6$, $\widehat m_i-\widehat m_{i-1}=2k_{i-1}-k_i\ge1$ (since $k_{i-1}\ge2$ and $k_i-k_{i-1}\in\{0,1\}$), so $\widehat m_i-M\ge\widehat m_{i_0}-M\ge1$ for all $i\ge i_0$. Likewise $k_i\ge k_{i_0}\ge h+1$ makes $z_i(x)=10^{k_i-1-h}y_i(x)$ integral for all $i\ge i_0$. By Proposition 1(2) and $\gcd(I_i,D_i)=1$ (noting $\gcd(M_i,d)=1$, so $p\mid M_i$ implies $p\nmid L_i/D_i$ even if $p_{i_0}\mid d$), $\widehat N_i$ is a unit at $2$, $5$, and every prime dividing $M_i$. Since $\widehat m_i-M\ge1$, $y_i(x)=M_i 10^{\widehat m_i-M}K-\widehat N_i\equiv-\widehat N_i\pmod{10M_i}$, proving (2) and (3). For every $i>i_0$ we have $p_i\nmid 10d$, so $\widehat N_i=p_i 10^{2k_{i-1}-k_i}\widehat N_{i-1}+L_{i-1}$ and $M_i=p_i M_{i-1}$, giving $y_i(x)+\widehat N_i=p_i 10^{2k_{i-1}-k_i}(y_{i-1}(x)+\widehat N_{i-1})$ and hence (1) for $y_i(x)$ and $z_i(x)$.

On the true sequence, $C_i=0$ for all $i>i_0$ implies $x_i=x_{i_0}\in\mathcal G_{i_0}$ for all $i\ge i_0$; since $x_i\in[V_i,V_i+\delta_i)$ and $\delta_i\to0$, we get $U=\lim V_i=x_{i_0}\in\mathcal G_{i_0}$. Conversely, if $U\in\mathcal G_{i_0}$, then for every $i\ge i_0$ we have $U\in A_i\subset(V_i,V_i+10^{-S_i})\subset[V_i,V_i+\delta_i)$ (as $10^{\ell_i}\ge10^{h+1}>9d>d$) and $U\in\mathcal G_{i_0}\subset\mathcal G_i$, so uniqueness of the grid point forces $x_i=U$ and $C_i=0$ for all $i>i_0$. Applying this equivalence at arbitrary anchors $j\ge i_0$ shows that $C_i$ is eventually zero (equivalently $K_i/10^{S_{i-1}}$ is eventually constant) if and only if $U\in\bigcup_{j\ge i_0}\mathcal G_j$. $\square$

Three anchor conditions are directly tested for sharpness: at $i_0=6$ ($S_6=8,\widehat m_6=5,k_6=2$), taking $d=1,h=0,M=5,K=1$ violates $\widehat m_{i_0}>M$ and gives $v_2(|z_6(x)|)=3\neq1$; taking $d=1,h=2,M=0,K=0$ violates $k_{i_0}\ge h+1$ and gives nonintegral $z_6(x)=-160831031/10$; and at the admissible anchor $d=103,h=2,i_0=27,M=0,K=0$ ($10^{h+1}=1000>927=9d$, $k_{27}=3\ge h+1$, $\widehat m_{27}=S_{27}-5>0$, $p_{27}=103\mid d$), attempting the $p_i\nmid d$ transition *into* $i_0$ fails because $L_{27}=L_{26}$ makes the erroneous expression evaluate to $103y_{27}(0)\neq y_{27}(0)$ with $y_{27}(0)\neq0$.

**Consequence:** No purely modular congruence, base-power valuation, or algebraic carry-vanishing identity on unreduced pullbacks across any number of primes can rule out a permanent chain without using the Archimedean window $L_i/10^{2k_i}<y_i<L_i/10^{2k_i-1}$; and on the true sequence, proving $C_i\neq0$ infinitely often (or non-eventual-constancy of $K_i/10^{S_{i-1}}$) is equivalent to proving $U\notin\bigcup_{j\ge i_0}\mathcal G_j$.

### 3.2. Theorem B (Mandatory Final-Two-Residue Deletion Control: 2-Prime Break vs. 3-Prime Restoration)

At a late cut $i$ with $p_{i-s+1},\ldots,p_i\nmid 10d$, omit the final $s$ prime residues ($G_s=\prod_{j=i-s+1}^i p_j$, $B_s=M_i/G_s=M_{i-s}$) while retaining $M_i$, $e_{i,r}=(-N_i)\bmod 10^{R_{i,r}}$, all earlier prime residues modulo $M_{i-s}$, and the exact unit conditions preserving off-base denominator $D_i$. Note an essential subtlety when $e_{i,r}\neq0$: since $N_i\equiv -(e_{i,r}+10^{R_{i,r}}w_{i,r})\pmod{M_i}$, the true unit condition at each $p_j\mid G_s$ is

$$
e_{i,r}+10^{R_{i,r}}w'\not\equiv0\pmod{p_j}
$$

(not $\gcd(w',G_s)=1$), which still forbids at most one residue class modulo each omitted prime $p_j$.

**Theorem B (Exact deletion-width formula and 2-vs-3 threshold).**
1. For an $r$-consecutive pass ($A_i\cap\mathcal G_{i-r+1}\neq\varnothing$), the acceptance window for $w'\equiv w_{i,r}\pmod{M_{i-s}}$ has length in units of $M_{i-s}$ equal to
   $$
   \Lambda_{i,r}^{(s)}(d)=\frac{9d}{10^{h+1}}\cdot\frac{\prod_{j=i-s+1}^i p_j}{\prod_{j=i-r+1}^i 10^{k_j}}.
   $$
   For the maximal base-cleared grid $\widehat{\mathcal G}_i$ (with $e=0$), the analogous length is $\widehat\Lambda_i^{(s)}(d)=9d\,G_s/10^{2k_i}$.
2. *(Break at $s=2$ for $r=2$ and $\widehat{\mathcal G}_i$)*
   - For $r=1$ ($\mathcal G_i$, GF-643), $\Lambda_{i,1}^{(2)}(d)=\frac{9d}{10^{h+1}}\frac{p_{i-1}p_i}{10^{k_i}}\to\infty$, so omitting $2$ primes always leaves both passing and failing unit lifts.
   - For $r=2$ (adjacent-slot compatibility $A_i\cap\mathcal G_{i-1}$), $\Lambda_{i,2}^{(2)}(d)=\frac{9d}{10^{h+1}}\frac{p_{i-1}p_i}{10^{k_{i-1}+k_i}}<\frac{9d}{10^{h+1}}<1$ for **every** $d\ge1$ coprime to $10$ and **every** $i$. Thus omitting only $2$ primes yields at most one passing lift (and zero on concrete cuts such as $p_{44}=193$).
   - For $\widehat{\mathcal G}_i$, $\widehat\Lambda_i^{(2)}(d)=9d\,p_{i-1}p_i/10^{2k_i}$ is bounded by $9d$ and does **not** stay below $1$ uniformly: by the prime number theorem it tends to $9d$ along the final primes of decimal classes (for instance, at $i=14,d=1,h=0$ the width is $9\cdot41\cdot43/10^4=1.5867$ with $2$ passing unit lifts, and at $i=70,d=11,h=1$ the width is $99\cdot347\cdot349/10^6=11.989197$ with $12$ passing unit lifts). However, $\widehat\Lambda_i^{(2)}(1)<1$ holds whenever $p_{i-1}p_i<10^{2k_i}/9$ — in particular at **every** length crossing unconditionally from the decimal lengths alone (since $p_{i-1}<10^{k_i-1}$ and $p_i<10^{k_i}$ give $\widehat\Lambda_i^{(2)}(1)<9/10<1$). By the prime number theorem, at length crossings $p_{i-1}\sim 10^{k_i-1}$ and $p_i\sim 10^{k_i-1}$, so $\widehat\Lambda_i^{(2)}(d)\sim 9d/100$; hence $\widehat\Lambda_i^{(2)}(d)<1$ also holds for every fixed $d\le11$ at all sufficiently late length crossings.
3. *(Restoration at $s=r+1$, and eventual sufficiency of $s=3$ for $\widehat{\mathcal G}_i$)* Since $p_j/10^{k_j}>1/10$ for every $j$, setting $s=r+1$ gives $\Lambda_{i,r}^{(r+1)}(d)>\frac{9d}{10^{h+1}}p_{i-r}/10^r\to\infty$, and $\widehat\Lambda_i^{(3)}(d)=9d\,p_{i-2}p_{i-1}p_i/10^{2k_i}\to\infty$. Once both this length and the upper complement $G_s(1-d/10^{R_{i,r}})$ exceed $s+1$ (with $p_{i-s+1}\ge s+1$ and $L_i>10^{R_{i,r}+1}$), any $s+1$ consecutive representatives modulo $M_{i-s}$ contain at least one unit lift avoiding all $s$ forbidden prime classes, restoring both passing and failing unit lifts at every sufficiently late $i$. (Theorem B establishes eventual sufficiency of $s=3$ for $\widehat{\mathcal G}_i$, not general necessity of $s=3$ away from crossings.) $\square$

### 3.3. Theorem C (Multi-Slot Exact-Carry Obstruction Keeping All Final $r$ Primes and Heads Unmodified)

Theorem B shows that imposing adjacent-slot compatibility uniformly breaks the $s=2$ final-residue deletion ambiguity and shifts the threshold to $s=3$, while for $\widehat{\mathcal G}_i$ the $s=2$ width drops below $1$ at crossings (for $d=1$ and eventually $d\le11$) and $s=3$ suffices eventually everywhere. Theorem C goes further: it places the omitted primes *before* the $r$-slot window, proving that even keeping all $r$ final prime residues, all $r$ heads, and the stated decimal residues unmodified cannot exclude an exact $r$-slot passing chain.

**Theorem C (Multi-slot exact-carry obstruction).** For every fixed $d\ge1$ with $\gcd(d,10)=1$, every admissible height $h\ge0$ ($10^{h+1}>9d$), and every chain length $r\ge1$, there exists $i_*=i_*(d,h,r)$ such that for every $i\ge i_*$ (including indices where $\{i-r+1,\ldots,i\}$ contains a length crossing $k_j=k_{j-1}+1$), letting $G=\prod_{j=i-2r}^{i-r} p_j$ be the product of the $r+1$ primes immediately preceding the window, $m=S_{i-r}-h=m_{i-r+1}$, and $R=S_i-m$, there exist cut-dependent rational shifts $\delta_{\rm pass},\delta_{\rm fail}\in(G\cdot 10^m)^{-1}\mathbb Z$ such that $V'_j=V_j+\delta$ ($j\ge i-r$) satisfies:
1. every head $a_j=10^{k_j-1}/p_j$ ($j\in\{i-r+1,\ldots,i\}$) is **100% unmodified**, so strict interval nesting $\overline{A'_j}\subset A'_{j-1}$ holds identically;
2. $I'_j=D_j 10^{S_j}V'_j$ is integral with $\gcd(I'_j,D_j)=1$ simultaneously for **all** $j\ge i-r$ (exact reduced off-base denominator $D_j$ preserved everywhere);
3. every prime residue $I'_j\bmod p$ for $p\mid D_j$, $p\nmid G$ — including all earlier primes $p_1,\ldots,p_{i-2r-1}$, all primes dividing $d$, and **all $r$ final primes $p_{i-r+1},\ldots,p_i$** — is **identical** to the true initialized value;
4. the base-power divisibilities $10^{\ell_j}\mid N'_j$ ($j\in\{i-r+1,\ldots,i\}$), $10^{2k_j-1}\mid N'_j$ ($j\in\{i-r+2,\ldots,i\}$), and the exact residue $N'_i\bmod 10^R$ are **identical** to the true initialized values (note that the first slot $i-r+1$ need not retain maximal clearing modulo $10^{2k_{i-r+1}-1}$: e.g., at $i=26,r=2,d=1,h=0$, the passing lift $t=0,\alpha=81872$ changes $N_{25}$ by $800\bmod1000$ while preserving it modulo $100$);
5. for $\delta=\delta_{\rm pass}$, all $r$ consecutive slots $i-r+1,\ldots,i$ pass $\mathcal G_j$ simultaneously with a **single** rational $x'\in A'_i\cap\mathcal G_{i-r+1}$ and exact zero carries $C'_j=0$ at every step $j=i-r+2,\ldots,i$;
6. for $\delta=\delta_{\rm fail}$, slot $i$ fails $\mathcal G_i$.

Moreover, replacing $m$ by $\widehat m_{i-r+1}=S_{i-r}-k_{i-r+1}+1$ and $G$ by the $r+2$ preceding primes $\prod_{j=i-2r-1}^{i-r} p_j$ produces the same conclusion for the maximal base-cleared grids $\widehat{\mathcal G}_j$ (preserving $10^{2k_j-1}\mid N'_j$ and $\widehat C'_j=0$ across all $r$ slots for $\delta_{\rm pass}$, and failing $\widehat{\mathcal G}_i$ at slot $i$ for $\delta_{\rm fail}$, without claiming preservation of arbitrary higher decimal residues).

**Proof.** Take $i$ large enough that $i-2r\ge5$, $k_{i-r+1}\ge h+1$, $p_{i-2r}>\max(\{5,r+2\}\cup\{p:p\mid d\})$, $L_i>10^{R+1}$, and the acceptance window length $\Lambda=\frac{9d}{10^{h+1}}\frac{G}{10^{S_i-S_{i-r}}}$ exceeds $r+2$. (Since each length class eventually has far more than $2r+1$ primes, at most one length crossing occurs in $[i-2r,i]$, so $p_j>10^{k_i-2}$ for all $j\in[i-2r,i-r]$, giving $\Lambda>\frac{9d}{10^{h+1}}10^{k_i-2r-2}\to\infty$.)

For $\delta=\alpha/(G\cdot 10^m)$ with $\alpha\in\mathbb Z$, we have $I'_j=I_j+\alpha(D_j/G)10^{S_j-m}$ for all $j\ge i-r$. Since $S_j-m\ge h\ge0$ and $G\mid D_{i-r}\mid D_j$, $I'_j$ is integral, and for every prime $p\mid D_j$ with $p\nmid G$ we have $p\mid(D_j/G)$ so $I'_j\equiv I_j\pmod p$ (proving (3) and $p\nmid I'_j$). For $p\mid G$, every prime added after $i-r$ does not divide $D_{i-r}$, so $I_j\equiv (D_j/D_{i-r})10^{S_j-S_{i-r}}I_{i-r}\pmod p$ and hence $I'_j\equiv (D_j/D_{i-r})10^{S_j-S_{i-r}}I'_{i-r}\pmod p$ for all $j\ge i-r$. Thus $p\nmid I'_j$ holds simultaneously for **all** $j\ge i-r$ if and only if $p\nmid I'_i$, which is equivalent to $p\nmid E'$ where $E'=e_{i,r}+10^R w'_{i,r}$, since $p\nmid d$ and $N'_i=q_d I'_i\equiv -E'\pmod{M_i 10^R}$.

Since $\Delta N_i=\alpha d(M_i/G)10^R$ is divisible by $10^R$, $(-N'_i)\bmod 10^R=e_{i,r}$ is preserved, and for $j\in\{i-r+1,\ldots,i\}$ we have $S_j-m\ge k_j+h=\ell_j$ (and $S_j-m\ge k_j+k_{j-1}+h\ge 2k_j-1$ for $j\ge i-r+2$), proving (4). Furthermore $w'_{i,r}\equiv w_{i,r}-\alpha d B\pmod{M_i}$ where $B=M_i/G$. Because $\gcd(d,G)=1$, as $\alpha$ varies modulo $G$, $w'_{i,r}$ visits every lift $(w_{i,r}\bmod B)+tB$ ($0\le t<G$).

- *Passing lift (5):* Because $L_i>10^{R+1}$, the open acceptance interval $((L_i/10-e_{i,r})/10^R,(L_i-e_{i,r})/10^R)$ lies strictly inside $(0,M_i)$ and has length $\Lambda B>(r+2)B$, so it contains at least $r+2$ consecutive lifts $t\in[0,G)$. Since every $p\mid G$ satisfies $p\ge r+2$, each of the $r+1$ primes forbids at most one of those $r+2$ consecutive lifts, leaving at least one unit lift with $L_i/10<E'<L_i$. By Proposition 3(3), $A'_i\cap\mathcal G_{i-r+1}\neq\varnothing$ gives a single rational $x'$ passing all $r$ slots with $C'_j=0$.
- *No-wraparound failing lift (6):* Choosing an arbitrary lift in the full upper complement $L_i<E'<M_i 10^R$ does **not** suffice, because the last-slot test reduces $E'$ modulo the smaller modulus $M_i 10^{\ell_i}$, which can wrap back into $(L_i/10,L_i)$ (e.g., at $i=26,r=2,d=1,h=0,G=583573,R=5,\ell_{26}=3,e=0$, the lift $t=5836,\alpha=76036$ has $\gcd(E',G)=1$ and $L_{26}<E'<10^5 M_{26}$, yet $E'\bmod(1000 M_{26})\in(L_{26}/10,L_{26})$ passes $\mathcal G_{26}$). Instead, restrict $E'$ to the open interval **$L_i<E'<2L_i$**, i.e., $w'_{i,r}\in((L_i-e_{i,r})/10^R,(2L_i-e_{i,r})/10^R)$. Because $10^R\ge 10^{\ell_i}\ge 10^{h+1}>9d>2d$, we have $2L_i=2dM_i<M_i 10^{\ell_i}\le M_i 10^R$, so $(L_i,2L_i)$ lies strictly before **both** moduli $M_i 10^{\ell_i}$ and $M_i 10^R$. In units of the progression step $10^R B$, this interval has length $L_i/(10^R B)=dG/10^R=\frac{10}{9}\Lambda>\Lambda>r+2$, so it contains at least $r+2$ consecutive lifts $t\in[0,G)$ and hence at least one unit lift avoiding all $r+1$ primes in $G$. For that lift, $E'_i=(-N'_i)\bmod(M_i 10^{\ell_i})=E'\bmod(M_i 10^{\ell_i})=E'\in(L_i,2L_i)$ with **no wraparound**, so slot $i$ strictly fails $\mathcal G_i$.
- *Maximal base-cleared variant ($\widehat{\mathcal G}_j$):* With $m=\widehat m_{i-r+1}$ and $G=\prod_{j=i-2r-1}^{i-r} p_j$ ($r+2$ primes), $\widehat m_j-\widehat m_{j-1}=2k_{j-1}-k_j\ge0$ ($j\ge5$) implies $S_j-m\ge 2k_j-1$ for all $j\in\{i-r+1,\ldots,i\}$ and in particular $R=S_i-m\ge 2k_i-1$. Take $i$ sufficiently late that $10^{2k_i-1}>2d$, $p_{i-2r-1}\ge r+3$, $L_i>10^{R+1}$, and $\widehat\Lambda=\frac{9d}{10}\frac{G}{10^R}>r+3$ (which holds eventually since $\widehat\Lambda>\frac{9d}{10}\cdot 10^{k_i-2r-3}\to\infty$). Then both the passing interval $L_i/10<E'<L_i$ (length $\widehat\Lambda$) and the no-wraparound failing interval $L_i<E'<2L_i$ (length $\frac{10}{9}\widehat\Lambda$, fitting strictly before $M_i 10^{2k_i-1}\le M_i 10^R$ since $10^{2k_i-1}>2d$) contain at least $r+3$ consecutive lifts, avoiding the $r+2$ omitted primes and giving $\delta_{\rm pass}$ and $\delta_{\rm fail}$ with $\widehat E'_i=(-N'_i)\bmod(M_i 10^{2k_i-1})=E'\in(L_i,2L_i)$ failing $\widehat{\mathcal G}_i$. $\square$

**Scope of obstruction.** The quantifier order in Theorem C is $\forall d,h,r\ \exists i_*\ \forall i\ge i_*\ \exists\delta_{\rm pass},\delta_{\rm fail}$: the shifts may vary with the cut $i$ and need neither come from the initialized prefix nor agree across overlapping windows. Accordingly, Theorems A and C rule out only tests that must be valid for **every completion of the retained data** (the $r$ heads, exact denominators $D_j$, prime residues outside the $r+1$ [or $r+2$] preceding primes, and the stated decimal residues) at individual cuts. They do **not** preclude arguments using another invariant of the true initialized prefix, the unique fully initialized CRT representative across all primes, or consistency across moving windows.

### 3.4. Summary of Deletion-Control Audit

| Proposed mechanism tested | Outcome under pullback / deletion control | Disposition |
| --- | --- | --- |
| Exact 2-adic/5-adic valuations $v_2(z_i)=v_5(z_i)=k_i-1-h$ and $10^{k_i-1-h}\mid z_i$ | Eventual necessary condition under a permanent chain; automatic on unreduced pullbacks of every $x=K/(d10^M)$ once $\widehat m_{i_0}>M,k_{i_0}\ge h+1$ (Theorem A) | Discarded as exclusion; retained as exact clearing reduction (Prop. 1, 3) |
| Carry non-vanishing $C_i\neq0$ i.o. or non-eventual-constancy of $K_i/10^{S_{i-1}}$ | Equivalent to $U\notin\bigcup_{j\ge i_0}\mathcal G_j$ (while $C_i=0\ \forall i>i_0\iff U\in\mathcal G_{i_0}$; Theorem A) | Discarded (merely rewrites rationality) |
| Length-crossing reduction $y_i=y_i\bmod D_{i-2}$ at $d=1$ crossings | Conditional on a hatted hit (at $101$, true $y_{26}>D_{24}$); breaks $s=2$ deletion ambiguity ($\widehat\Lambda_i^{(2)}(1)<9/10<1$), but $s=3$ omissions restore both outcomes (Theorem B) | Retained as sharp $2\to3$ threshold; does not exclude permanent chains |
| Adjacent-slot carry $C_i=0$ on $(i-1,i)$ (or any fixed $r$-slot window) | Breaks $s=2$ deletion ambiguity ($\Lambda_{i,2}^{(2)}(d)<1$ for all $d$), but cut-dependent shifts on $r+1$ preceding primes restore exact $r$-slot passing chains and no-wraparound final-slot failures keeping the $r$ final primes, $r$ heads, and stated decimal residues unmodified (Theorem C) | Proves sharp scoped obstruction (for tests valid on every completion of those retained data); triggers honest stop |

## 4. Exact finite controls, comparisons, and honest stop decision

**Finite certificate.** The standalone exact integer/rational checker [check.py](check.py) (zero `assert` statements; uses explicit `require` checks) generates the first $70$ primes ($p_1=2$ through $p_{70}=349$) independently by sieve and trial division, verifying:

- **Valuations and recursions:** Exact $(v_2(I_i),v_5(I_i))$ at $i=1,\ldots,5$ and $v_2(I_i)=v_5(I_i)=2k_i-1$ for all $6\le i\le70$ (including length crossings $7\to11$ and $97\to101$); the sharpened $10^{\ell_i}\mid N_i$ threshold ($i\ge4,k_i\ge h+1$), hatted checks starting at $i=4$, and CRT reconstructions through $i\le35$; exact one-step ($545$ regular $p_i\nmid d$ checks plus $1$ executed $p_i\mid d$ check at $d=103,h=2,p_{27}=103$ for both $z_i$ and $y_i$) and two-step ($535$ checks for $i\ge6$, verifying both $z_i$ and $y_i$) carry recursions across the eleven tested values $d\in\{1,3,7,9,11,21,63,77,101,103,14121\}$.
- **Finite slot checks:** $d=1$ has **zero** hits on $\mathcal G_i$ ($1\le i\le70$) and $\widehat{\mathcal G}_i$ ($4\le i\le70$); $d=77$ ($h=2$) hits at $p_{67}=331$ ($k=h+1=3$) and misses at $p_{68}=337$; $d=14121$ ($h=5$) has adjacent hits below the clearing threshold at $(97,101)$ whose reconstructed rationals are verified **identical** (`adj_cmp=1`), followed by a miss at $103$. An explicit sweep over all $45$ positive integers $d\le111$ coprime to $10$ at minimal admissible height confirms **zero** true adjacent cleared hits through $p_{70}=349$ (`adj_cleared_scan_45=0`); cleared adjacent-hit $C'_j=0$ and $z'_j=\widetilde z'_j$ identities are verified on all eight Theorem C passing chains.
- **$d$ vs. $d/\mathrm{rad}(d)$ and Theorem A:** Squarefree denominators $1,3,7,21,33,77$ all have $d_0/\mathrm{rad}(d_0)=1$; $9,63,99$ have $d_0/\mathrm{rad}(d_0)=3$; anchored rationals $K/(9\cdot10^m)$ ($K=1,3,9$) verify $d_0=9/\gcd(9,K)$ and reduced denominator $d_0/\mathrm{rad}(d_0)$ of $D_i 10^{S_i}x-I_i$; unreduced pullbacks $y_i(x),z_i(x)$ for $K/(d10^{10})$ ($d\in\{1,3,9\}$ from $i_0=20$ across $97\to101$, and $d=103$ from $i_0=27$ where $p_{27}\mid d$) verify all Theorem A prime CRT, unit, $10$-adic, $v_2/v_5$ valuation, and $i>i_0$ zero-carry identities ($44$ pullback checks).
- **Theorem B (2-vs-3 deletion control):**
  - At $p_{26}=101$ ($97\to101$ crossing, $d=1$): GF-643 $\mathcal G_{26}$ with 2 omissions $(97,101)$ has $9$ passing and $9{,}591$ failing unit lifts; $\widehat{\mathcal G}_{26}$ ($=\mathcal G_{25}$) with 2 omissions $(97,101)$ has **0 passing** and **9,600 failing** unit lifts; $\widehat{\mathcal G}_{26}$ with 3 omissions $(89,97,101)$ restores **8 passing** unit lifts (first $t=1$) and explicit failing lift ($t=9$).
  - At $p_{44}=193$ (intra-class adjacent-slot test $A_{44}\cap\mathcal G_{43}$, nonzero $e_{44,2}$): omitting 2 primes $(191,193)$ leaves **0 passing** lifts for every $d\in\{1,3,7,9,11\}$, while omitting 3 primes $(181,191,193)$ restores $(6,2,4,6,7)$ passing unit lifts respectively.
- **Theorem C (Multi-slot exact-carry obstruction keeping all final $r$ primes and heads unmodified, with no-wraparound failing lifts in $L_i<E'<2L_i$):**
  - $r=2$ across length crossing $(97,101)$, $d=1$, preceding primes $G=79\cdot83\cdot89$ ($e_{26,2}=0$): **6** passing 2-slot chains and **4** no-wraparound failing lifts;
  - $r=2$ intra-class $(191,193)$, $d\in\{1,3,7,9,11\}$, preceding primes $G=173\cdot179\cdot181$ ($e_{44,2}\neq0$): $(5,2,4,4,6)$ passing 2-slot chains and $(6,1,4,5,6)$ no-wraparound failing lifts;
  - $r=3$ intra-class $(61,67,71)$, $d=1$, preceding primes $G=43\cdot47\cdot53\cdot59$: **6** passing 3-slot chains and **6** no-wraparound failing lifts;
  - $r=2$ maximal base-cleared $\widehat{\mathcal G}_j$ across $(97,101)$, $d=1$, preceding primes $G=73\cdot79\cdot83\cdot89$: **36** passing 2-slot $\widehat{\mathcal G}$-chains (with $\widehat C'_{26}=0$ and $C'_{26}=0$) and **40** no-wraparound failing lifts.
- **Negative/corrupt controls:** Strict endpoint exclusion ($E=L/10,L$); insufficient $h=0$ at $d=7$ allowing disagreeing adjacent hits $4/7\neq19/35$; sufficiency vs. necessity of $a_i<1-10^{-k_i}$ ($d=11,h=1$ coarse sum fails at $k=1$ but holds at $k=3$; $d=111,h=2,k=3=h+1$ fails the coarse bound inside Proposition 2's range while the sharp bound holds); deliberate carry corruption ($C_{26}+1$) rejected; distinction between naive $\gcd(w,G)=1$ and true unit condition $\gcd(e_{44,2}+10^6 w,G)=1$ at $p=173$; three Theorem A anchor sharpness controls ($d=1,h=0,i_0=6,M=5,K=1$ giving $v_2=3\neq1$; $d=1,h=2,i_0=6,M=0,K=0$ giving nonintegral $z_6=-160831031/10$; and the admissible $d=103,h=2,i_0=27,M=0,K=0$ giving $L_{27}=L_{26}$ and erroneous incoming transition $103y_{27}(0)\neq y_{27}(0)$); the exact Theorem C wraparound witness ($i=26,r=2,d=1,h=0,t=5836,\alpha=76036$ lying in $L_{26}<E'<10^5 M_{26}$ yet wrapping back into $(L_{26}/10,L_{26})$ modulo $1000 M_{26}$ and passing $\mathcal G_{26}$); M1 scope witnesses (true $y_{26}>D_{24}$, and $t=0,\alpha=81872$ changing $N_{25}$ by $800\bmod1000$ while preserving it modulo $100$); and M2 range/height witnesses ($10\nmid I_3=1606$ at $i=5$, and non-minimal $d=1,h=1,i=26$ giving $e_{26,2}=300000\pmod{10^6}$).

**Comparison with earlier phases.** [Phase 80](../../phase80/Primes/README.md) gives the exact denominator $D_i$ and initialized phase; [Phase 87](../../phase87/Natural/Arcs.md) gives the two-class dichotomy and stabilized minimum $Q_k=d_0/\mathrm{rad}(d_0)$; [Phase 88](../../phase88/Natural/Avoidance.md) proves a class-level free-quotient obstruction retaining new-prime residues and $1/90$ of the final decimal class; [Phase 89 (GF-643)](../../phase89/Natural/README.md) gives the slot-level grid test $\mathcal G_i$ and the single-slot 2-prime deletion obstruction. Here we close this bounded-window relaxation on the genuine initialized carries: adjacent-slot compatibility uniformly raises the single-cut deletion threshold from $2$ to $3$ primes (while $\widehat{\mathcal G}_i$ drops below width $1$ at crossings for $d=1$ and eventually $d\le11$, with $s=3$ eventually sufficient everywhere), and any fixed $r$-slot carry chain is still realizable at individual cuts (with all $r$ final prime residues, $r$ heads, exact denominators, and stated decimal residues unmodified) by cut-dependent shifts on $r+1$ preceding primes.

**Honest stop and first unresolved implication.** Because Theorem C shows that no test valid for every completion of the listed retained data (even keeping all $r$ final prime residues, exact heads, length crossings, and the stated decimal residues) can exclude a permanent chain for $d=1$ or any fixed $d$, we stop cleanly on this line. This obstruction does **not** rule out invariants of the true initialized prefix, the unique fully initialized CRT representative across all primes, or consistency across moving windows. Reopening the increasing-order reciprocal-prime irrationality problem — even for the single case $d=1$ — requires exploiting information destroyed by those cut-dependent shifts so as to prove $E_i=(-N_i)\bmod(M_i 10^{k_i+h})\notin(L_i/10,L_i)$ (equivalently $y_i\notin(L_i/10^{2k_i},L_i/10^{2k_i-1})$, an acceptance interval shrinking exponentially **relative to $M_i$** as $9d/10^{2k_i}$, not in absolute $y_i$ units) for infinitely many $i$. Finite computations establish only finite facts, and cross-model review is not independent human peer review.

## 5. Replay and pins

Base commit: `98e06c4acba3dc9f96c9312e02764edb3f8e833c` (repaired following [E-review.md](../../../reviews/phase90/E-review.md)). All arithmetic uses Python's standard library (`fractions.Fraction`, exact integers, no floating point, no `assert`).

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

Local replay verified with Python 3.13.13 in both `python -I -B` and `python -I -B -O` modes: both exited $0$ with empty stderr and byte-identical 930-byte LF stdout matching `expected.txt`.

- `check.py` SHA-256 (LF): `67f6d5b24238019406f879da703fdd505b820dfc10a4b26cba50355173bb266c`
- `expected.txt` SHA-256 (LF): `f1297eaa27731f091d3d61ac5f1ad33ad316312aded0614c7bd9e7e3d0782843`
