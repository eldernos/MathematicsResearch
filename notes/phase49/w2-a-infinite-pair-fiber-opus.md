# Phase 49 · W2-A · Continuum `11`-frequency fibres over a fixed one-frequency

Let $\mathcal L$ be the set of binary divisibility-chain Lambert sums $x=\sum_{i\ge1}(2^{a_i}-1)^{-1}$ with $a_1=2$ and $a_{i+1}=m_ia_i$, $m_i\ge2$. For $x\in\mathcal L$ let $f(x)$ and $p_{11}(x)$ be the limiting frequencies of the digit `1` and of the overlapping word `11` in the canonical binary expansion of $x$. Both limits exist over all prefix lengths ([W1-A1 Proposition 4](w1-a1-pair-separation-opus.md#2-limiting-frequencies-through-all-prefixes)). For a real $y$ put

$$\Pi(y)=\{\,p_{11}(x):x\in\mathcal L,\ f(x)=y\,\}.$$

**Theorem A.**

1. **At $10/17$ (Lean-supported paper proof).** $\Pi(10/17)$ contains a Cantor set $K$. $K$ is the image of an injective, continuous, lexicographically order-reversing map $\{2,4,8\}^{\mathbb N}\to\mathbb R$, lies in $[0.32579026196,\,0.32580857257]$, is Lebesgue-null and has Hausdorff dimension at most $\log3/\log204800<0.0899$. Hence $|\Pi(10/17)|=2^{\aleph_0}$ exactly.
2. **Infinite rational families (Lean-supported paper proof).** Let $(A,B,b,P)$ satisfy $PbA+1=(P+1)B$, $B-A\ge2$, $b\ge2$, with $P$ composite and not a prime square. Then for every stem $(m_1,m_2,m_3)$, $\Pi\bigl(\tfrac12+\tfrac1{a_3}-\tfrac{2-A/B}{a_4}\bigr)$ contains a Cantor set. This covers $f=\tfrac{47}{80}+\tfrac1{80B}$ for every odd $B\ge7$, the D2.3 values $\tfrac{23}{40}+\tfrac1{40(P+1)}$ for every such $P$, and the even family whenever $6n+1$ is composite. By residual branching, every $f=\tfrac12+\tfrac1{a_3}-\tfrac{9}{5a_4}$ is also covered; this includes $3/5$, where $P=4$ allows no factorization swap.
3. **Irrationals (Lean-supported paper proof with Finite certificate input).** There is an explicit union $W$ of 176 open intervals with rational endpoints and total length $2557/34359738368<7.442\cdot10^{-8}$. Each interval lies inside one of the five intervals $(y^*-8\cdot10^{-5},\,y^*+3\cdot10^{-5})$ with $y^*\in\{47/80,\ 83/140,\ 831/1400,\ 191/320,\ 3/5\}$. For every irrational $y\in(1/2,5/8)\setminus W$, $\Pi(y)$ contains a Cantor set. $W$ is an outer cover of the unresolved targets, not their exact set: it also contains targets that are already resolved (§7.3). The five centres $y^*$ are rational, and their fibres also contain Cantor sets (§7.4).
4. **Delayed switching alone (Lean-supported paper proof).** A single switch $9/17\to1/17$ at an odd block $R$ gives chains $x_R$ with $f(x_R)=10/17$. Their values satisfy $p_{11}(x_1)>p_{11}(x_3)>p_{11}(x_5)>\dots\to p_{11}(x_A)$. This is a countably infinite family, and it gives no continuum by itself.

**Carry invariance (Paper proof).** Let two chains first differ at the denominator $L$, the smaller of the two differing values; their later multipliers may be arbitrary. Then $v_2(\theta-\theta')=L-2$. The carries $c_r$ differ on exactly the class $r\equiv-\theta\pmod{2^{L-2}}$, and the pair $(c_r,\beta_r)$ differs on exactly the class $r\equiv-\theta\pmod{2^{L-3}}$ (Proposition 2.2). A change of the first factor at block $r_0$, such as the swap $(q,P/q)\leftrightarrow(P/q,q)$, has $L\ge4a_{4r_0}$. So $(c_r,\beta_r)$ is unchanged at the branching block and at every block $r<r^{**}$, where $r^{**}\ge2^{4r_0}-1$, but infinitely many later carries change. Whether later *multipliers* agree depends on the rule. Our rules choose $(b,p,j)$ from the residual and the carry only, so they keep later multipliers equal until the carry data differ. A rule that reads the swapped factor could change the next block at once. No proof here needs later multipliers to agree. Every construction chooses $j_r$ from the true carry, and every bound is uniform over all carries in the residue class.

**What is not proved.** We do not settle every irrational point of $W$. Settling them needs an escape statement for the residuals near $1/5$, $2/5$ and $3/5$ from below, together with reachability of those neighbourhoods (§7.3). We do not settle rational frequencies outside the listed families. We do not know whether any $\Pi(y)$ contains an interval or has positive measure.

**Evidence labels.** The digit-level foundation is **Kernel-verified** in Phase 49. [`LambertActualDigits.lean`](../../NormalityChecker/LambertActualDigits.lean) proves the floor identity and the all-prefix one-frequency for every chain. [`LambertPairSeparation.lean`](../../NormalityChecker/LambertPairSeparation.lean) proves the pair-count edit recursion, the actual overlapping `11`-frequency limit under both prefix conventions, and the separation of the two explicit witnesses $x_A$, $x_B$ at $10/17$ (§9).

Parts 1, 2 and 4 are therefore **Lean-supported paper proofs**. The block grouping, carry law, uniform bounds, separations and Cantor arguments are paper arguments on kernel-verified foundations. The verifier checks their finitely many rational inequalities exactly. Part 3 is a **Lean-supported paper proof with Finite certificate input**. The certificate is a complete exact verification of finitely many interval inclusions in rational arithmetic, not a finite digit statistic. Propositions 2.1 and 2.2 are **Paper proofs**; Lean covers the carry classes and causality. The decimal enclosures are a **Finite certificate** from [the verifier](../../scripts/phase49_a_infinite_pair_fiber_opus.py).

A cross-provider adversarial AI review ([r-a-fiber-review-astra.md](r-a-fiber-review-astra.md)) found no Critical issue. This revision repairs its three Major findings and its Minor findings (§11). Cross-model and cross-provider AI review is not independent human peer review.

## 0. Conventions

Notation follows [W1-A1 §0](w1-a1-pair-separation-opus.md#0-conventions). $B_k=2^{a_k}$, $w_1=1$, $w_{k+1}=w_k(1+B_k+\dots+B_k^{m_k-1})+1$, $D_k$ is the padded binary word of $w_k$, $t_k=v_2(w_k+1)$, and $C_k$ and $N_k$ are the counts of `11` and `1` in $D_k$. The **stem** is $(m_1,m_2,m_3)$, with $a_3=2m_1m_2$ and $a_4=a_3m_3$. **Block** $r\ge1$ is $(b,q_1,q_2,j)=(m_{4r},m_{4r+1},m_{4r+2},m_{4r+3})$, with $p=q_1q_2$. Thus

$$a_{4r+1}=a_{4r}b,\quad a_{4r+2}=a_{4r}bq_1,\quad a_{4r+3}=a_{4r}bp,\quad a_{4r+4}=a_{4r}bpj .$$

Write $c_r=t_{4r+3}-1$ (Lean `blockCarry`). Let $\beta_r\in\{0,1\}$ be the bit of W1-A1 §1.4, and put $\delta_r=\beta_r-c_r$. The verifier is cited as `[n]` for its section $n$.

## 1. Block recursions, valid for every chain

**Lemma 1.1 (residue table for every chain).** For every chain and every $k\ge2$, $w_k\equiv k+4\pmod{16}$. Consequently the table of W1-A1 §1.4 holds for every chain, not only for $m_1=2$:

| $k$ | $\Delta_k=C_{k+1}-m_kC_k$ | $1-t_k$ |
| --- | --- | --- |
| $4r$ | $0$ | $1$ |
| $4r+1$ | $[r\text{ even}]$ | $0$ |
| $4r+2$ | $1$ | $1$ |
| $4r+3$ | $\delta_r$ | $-c_r$ |

The carry classes are as follows. For odd $r$, $c_r=1$, with $\delta_r=0$ when $r\equiv1$ and $\delta_r=-1$ when $r\equiv3\pmod4$. For $r\equiv0\pmod4$, $c_r=2$. For $r\equiv2\pmod4$, $c_r\ge3$.

*Proof.* $w_2=1+4+\dots+4^{m_1-1}+1\equiv6\pmod{16}$ for every $m_1\ge2$, and $a_2=2m_1\ge4$. So W1-A1 Lemma 1(3) gives $w_k\equiv w_2+(k-2)\pmod{16}$. The derivation in W1-A1 §1.4 used only this congruence, the edit lemma (W1-A1 Lemma 3) and $4r+5\le a_{4r}$. ∎

**Lemma 1.2 (block recursions).** For a chain define

$$V_r=\frac{[r\text{ even}]}{bq_1}+\frac1{bp}+\frac{\delta_r+V_{r+1}}{bpj},\qquad
U_r=\frac1b+\frac1{bp}-\frac{c_r-U_{r+1}}{bpj},$$

in the parameters of block $r$. These are the absolutely convergent sums $V_r=a_{4r}\sum_{k\ge4r}\Delta_k/a_{k+1}$ and $U_r=a_{4r}\sum_{k\ge4r}(1-t_k)/a_{k+1}$. Then

$$p_{11}(x)=\frac{C_4+V_1}{a_4},\qquad f(x)=\frac12+\frac1{a_3}-\frac{2-U_1}{a_4}.$$

*Proof.* W1-A1 Proposition 4 gives $p_{11}=C_4/a_4+\sum_{k\ge4}\Delta_k/a_{k+1}$ and $f=N_4/a_4+\sum_{k\ge4}(1-t_k)/a_{k+1}$. Group the four levels of each block using the displayed denominators and Lemma 1.1. Finally, $t_1=1$, $t_2=0$ and $t_3=3$ (since $w_2\equiv6$ and $w_3\equiv7\pmod{16}$) give $N_4/a_4=\tfrac12+\tfrac1{a_3}-\tfrac2{a_4}$. ∎

In these recursions $q_1$ appears only in the even-block term $1/(bq_1)$ of $V_r$. The present $q_1$ cancels from the $U$-recursion: $U_r$ depends on block $r$ only through $(b,p,j,c_r)$ and $U_{r+1}$. That alone does not make $f$ independent of the factorization, because a change of $q_1$ can change later carries (Prop 2.2). In the constructions below, $f$ is equal across branches because each branch follows a constructed residual path (Lemma 1.3). The residual $u_r:=U_r$ is the quantity in Lean `blockMap`. The pair vector is $(p_{00},p_{01},p_{10},p_{11})=(1-2f+p_{11},\,f-p_{11},\,f-p_{11},\,p_{11})$ (W1-A2). Hence at fixed $f$, distinct $p_{11}$ means distinct two-letter laws.

**Lemma 1.3 (bounded residual paths realize the frequency).** Suppose a chain and a bounded sequence $(u_r)$ satisfy $u_r=1/b_r+1/(b_rp_r)-(c_r-u_{r+1})/(b_rp_rj_r)$ for all $r\ge1$, with the chain's own carries. Then $u_1=U_1$, so $f(x)=\tfrac12+\tfrac1{a_3}-\tfrac{2-u_1}{a_4}$.

*Proof.* $U_r-u_r=(U_{r+1}-u_{r+1})/(b_rp_rj_r)$ and $b_rp_rj_r\ge16$. Iterate, using that $U_r=O(r)$ and $(u_r)$ is bounded. ∎

**Lemma 1.4 (uniform tail; first difference).**

1. Suppose that from block $r_1$ on, each block map $V'\mapsto[r\text{ even}]/(bq_1)+1/(bp)+(\delta_r+V')/(bpj)$ sends $[-M,M]$ into itself. Then $|V_r|\le M$ for all $r\ge r_1$.
2. Suppose two chains $x$, $x'$ have the same stem and the same blocks $1,\dots,r_0-1$. Then $(c_r,\beta_r)=(c'_r,\beta'_r)$ for $r\le r_0$, $a_{4r_0}=a'_{4r_0}$, and
$$p_{11}(x)-p_{11}(x')=\frac{V_{r_0}-V'_{r_0}}{a_{4r_0}} .$$

*Proof.* (1) $V_r=\lim_R F_r\circ\dots\circ F_R(0)$, because each $F$ is affine with factor $1/(bpj)\le1/16$ and $V_R=O(R)$. (2) $(c_r,\beta_r)$ is a function of $w_{4r}$, hence of $m_1,\dots,m_{4r-1}$ (W1-A1 §1.4, Lean `blockCarry_causal`). Then $V_1-V'_1=(V_{r_0}-V'_{r_0})/\prod_{r<r_0}b_rp_rj_r$ and $a_4\prod_{r<r_0}b_rp_rj_r=a_{4r_0}$. ∎

The verifier `[1]` compares Lemma 1.1, the telescoped counts, Lemma 1.2 and the exact carry law of §2 with direct big-integer words. It does this for nine chains up to level 11 or 12, including stems with $m_3\in\{5,9\}$, the 3/5 chains and both factorizations of $p=6$. It also checks that the one-frequency residual $R_i=10a_i-17N_i$ follows the per-block pattern $(9,1,q_1,-1)$ on four $10/17$ chains. At level 12, the three choices $q_1=2,4,8$ at $r=2$ give $C_{12}=4483960,\ 4483792,\ 4483708$ with a common $a_{12}=13762560$. The exact shifts are $(1/8)/a_8$ and $(1/16)/a_8$, as Lemma 1.2 predicts.

## 2. The exact carry law and carry invariance

**Proposition 2.1 (exact carry law).** For every chain and every $k\ge1$,

$$w_k=k+\sum_{1\le h<a_k}\nu(h)\,2^h,\qquad \nu(h)=\#\{i:a_i\mid h\}.$$

Put $\Omega=\sum_{h\ge1}\nu(h)2^h\in\mathbb Z_2$ and $\theta=1+\Omega/4$. Then $\theta\equiv2\pmod 4$, $t_k=v_2(k+1+\Omega)$, and for $r\ge1$

$$c_r=1+v_2(r+\theta),\qquad \beta_r=\text{bit }1\text{ of the odd part of }r+\theta .$$

The pair $(c_r,\beta_r)$ depends only on $\theta\bmod2^{c_r+1}$. Hence it depends only on the denominators $a_i\le c_r+2\le4r+4$.

*Proof.* From $w_k=1+(B_k-1)\sum_{i<k}(B_i-1)^{-1}$ (W1-A1 Lemma 2) we get $w_k=1+\sum_{i<k}\sum_{0\le s<a_k/a_i}2^{sa_i}$. The exponent $h=0$ occurs $k-1$ times. An exponent $h\in[1,a_k)$ occurs $\#\{i<k:a_i\mid h\}=\nu(h)$ times, since $a_i\ge a_k>h$ for $i\ge k$. The terms with $h\ge a_k$ in $\Omega$ are divisible by $2^{a_k}$, and $t_k\le k<a_k$, so $t_k=v_2(k+1+\Omega)$.

Since $\nu(1)=\nu(3)=0$ and $\nu(2)=1$, $\Omega\equiv4\pmod{16}$, so $\theta\equiv2\pmod4$. Then $c_r=v_2(4r+4+\Omega)-1=1+v_2(r+\theta)$. By W1-A1 §1.4, $\beta_r=\mathrm{bit}_{c_r+2}(z_r)$ with $z_r\equiv4(r+\theta)\pmod{2^{a_{4r}}}$, which is bit $v+1$ of $r+\theta$ for $v=v_2(r+\theta)$. Both $v$ and that bit are fixed by $\theta\bmod2^{v+2}$, hence by $\nu(h)$ for $h\le v+3=c_r+2$. Finally $c_r=t_{4r+3}-1\le4r+2$. ∎

The residue classes of Lemma 1.1 follow at once. If $m_1=2$ then $\nu(4)=2$, so $\theta\equiv10\pmod{16}$ and $c_2=3$; the verifier checks this for the stems $(2,2,m_3)$ with $m_3<40$. Prop 2.1 agrees with the low-bit model $t_{4r+3}-1$ and with $\beta_r$ for $r<60$ on three chains. It agrees with direct words for every $k\le12$ on nine chains `[1]`, `[2]`.

**Proposition 2.2 (carry invariance and the carry-change law).** Let $x$ and $x'$ be any two chains whose denominator sequences agree before index $k_0$ and differ at $k_0$. Put $L=\min(a_{k_0},a'_{k_0})$ and $e=L-2$. Then $v_2(\theta-\theta')=e$, whatever the later multipliers of either chain, and:

1. $c_r\ne c'_r$ if and only if $r\equiv-\theta\pmod{2^{e}}$.
2. $(c_r,\beta_r)\ne(c'_r,\beta'_r)$ if and only if $r\equiv-\theta\pmod{2^{e-1}}$.
3. The least such $r$, called $r^{**}$, satisfies $4r^{**}+2\ge e$, so $r^{**}\ge(L-4)/4$.

Consider a change of the first factor at block $r_0$, with $b$ unchanged. This covers the transposition $(q,P/q)\leftrightarrow(P/q,q)$ and also changes of factorization such as $(4,4)$ versus $(2,8)$. Here $k_0=4r_0+2$ and $L\ge4a_{4r_0}\ge2^{4r_0+2}$, so $r^{**}\ge2^{4r_0}-1>r_0$. Hence carry and $\beta$ at the branching block, and at every block before $r^{**}$, do not depend on the factorization. Infinitely many later carries do depend on it.

*Proof.* For $h<L$, the denominators dividing $h$ are among the common $a_i$ with $i<k_0$, so $\nu(h)=\nu'(h)$. At $h=L$, say $a_{k_0}=L$. Then $L$ is divisible by $a_1,\dots,a_{k_0}$. On the other chain, $L$ is divisible by $a_1,\dots,a_{k_0-1}$, but not by $a'_{k_0}>L$ or by any later denominator. So $\nu(L)-\nu'(L)=1$ is odd. Therefore $\Omega-\Omega'\equiv2^L\pmod{2^{L+1}}$, whatever happens at $h>L$, and $\theta-\theta'=2^eu$ with $u$ a $2$-adic unit. Put $s=r+\theta$ and $s'=s-2^eu$.

- If $v_2(s)\le e-2$, then $s\equiv s'\pmod{2^e}$, so the valuation and the next bit agree.
- If $v_2(s)=e-1$, the valuations agree, but bit $e$ flips.
- If $v_2(s)\ge e$, exactly one of $v_2(s)$, $v_2(s')$ equals $e$, and the other is larger.

This proves (1) and (2). For (3), at $r^{**}$ one of the two carries is at least $e$, and $c_r\le4r+2$. ∎

*Adaptive rules.* Proposition 2.2 compares the two complete chains, so it needs no agreement of later multipliers. Whether later multipliers agree is a separate question, and the answer depends on the rule.

- In every construction below, block $r$ chooses $(b,p,j)$ from the residual $u_r$ and the true carry $c_r$ only. The factor order is set by a common choice schedule. A first-factor swap leaves the next residual unchanged. So two children with the same later schedule agree, apart from the swapped pair, through block $r^{**}-1$, by induction using (2).
- A deterministic rule that reads the swapped factor itself, for instance one setting $b_{r_0+1}\in\{2,3\}$ according to $q_1$ at $r_0$, could change block $r_0+1$ at once, although the carry data at $r_0+1$ agree.

None of the separation proofs uses agreement after the first difference. Lemma 1.4(2) only uses agreement before it, and the tail bounds hold for each branch with its own later carries.

*Exact examples* `[2]`, for the 10/17 chain $A$. These are changes from $(4,4)$ to $(2,8)$, not transpositions, and Proposition 2.2 applies through the first differing denominator:

| First differing denominator | $e$ | first change of $c$, $r^*$ | first change of $(c,\beta)$, $r^{**}$ |
| --- | --- | --- | --- |
| odd block $r=1$: $a_6=320$ vs $160$ | 158 | 158 bits, $\equiv398113424934\pmod{10^{12}}$ | 155 bits, $\equiv941121857062$ ($\beta$ changes, $c=158$) |
| even block $r=2$: $a_{10}=81920$ vs $40960$ | 40958 | 40958 bits, $\equiv951916533286$ | 40955 bits, $\equiv479842469414$ ($\beta$ changes, $c=40958$) |

Within the horizon $r\le60$ the carries of five branch patterns coincide: $c_1,\dots,c_{16}=1,3,1,2,1,6,1,2,1,3,1,2,1,4,1,2$.

**Why this suffices.** Every construction below sets $j_r$ from the true $c_r$. The fixed points $j=cB-A$ hold for every $c\ge1$. All tail bounds hold for every $\delta_r\in\{-c_r,1-c_r\}$ with $c_r$ in its Lemma 1.1 class. The only thing a separation argument needs is that the two branches share $\delta_{r_0}$ and $j_{r_0}$ at the first differing block, and Lemma 1.4(2) gives exactly that.

## 3. The Cantor set at 10/17

**Theorem 3.1.** Take the stem $(2,2,5)$. For $\sigma\in\{2,4,8\}^{\mathbb N}$, let $x_\sigma$ have block $r$ equal to $(2,q_1,16/q_1,17c_r-9)$, where $q_1=\sigma_{r/2}$ for even $r$, $q_1=4$ for odd $r$, and $c_r$ is the chain's own carry (well defined by causality). Then:

1. $f(x_\sigma)=10/17$ for every $\sigma$.
2. $\Phi(\sigma)=p_{11}(x_\sigma)$ is injective, continuous, and strictly decreasing for the lexicographic order. More precisely, if $\sigma$ and $\sigma'$ first differ at index $n$ with $\sigma_n<\sigma'_n$, then $\Phi(\sigma)-\Phi(\sigma')\ge\gamma/a_{8n}$, where $\gamma=\tfrac{397769}{6528000}=0.0609327\ldots$
3. $K=\Phi(\{2,4,8\}^{\mathbb N})$ is a Cantor set, Lebesgue-null, with $\dim_HK\le\log3/\log204800=0.08983\ldots$

*Proof.* (1) For every $c\ge1$, $(c-\tfrac9{17})/(17c-9)=\tfrac1{17}$, so $\tfrac12+\tfrac1{32}-\tfrac{c-9/17}{32(17c-9)}=\tfrac12+\tfrac1{32}-\tfrac1{544}=\tfrac9{17}$. Lemma 1.3 with $u_r\equiv9/17$ gives $f=\tfrac12+\tfrac18-\tfrac{2-9/17}{40}=\tfrac{10}{17}$.

(2) *Uniform interval.* Let $I=[7/255,\,9/32]$. At an odd block, $c=1$, $j=8$ and $\delta\in\{0,-1\}$, so $V=\tfrac1{32}+\tfrac{\delta+V'}{256}$ maps $I$ into $I$; its lower end is fixed, since $\tfrac1{32}+\tfrac{-1+7/255}{256}=\tfrac7{255}$. At an even block, $c\ge2$, $j=17c-9\ge25$ and $\delta\in\{-c,1-c\}$. Consider $(\delta+V')/j$. The lower quotient $(-c+\tfrac7{255})/(17c-9)$ increases in $c$; its derivative has numerator $9-17\cdot\tfrac7{255}>0$. The upper quotient $(1-c+\tfrac9{32})/(17c-9)$ decreases in $c$; its numerator is $9-17\cdot\tfrac{41}{32}<0$. Both extremes therefore occur at $c=2$: $-\tfrac{503}{6375}$ and $-\tfrac{23}{800}$. Hence, for even $r$,

$$V_r\in J(q_1)=\Bigl[\tfrac1{2q_1}+\tfrac1{32}-\tfrac{503}{204000},\ \tfrac1{2q_1}+\tfrac1{32}-\tfrac{23}{25600}\Bigr]\subset I .$$

Exactly, $J(2)=[7109/25500,\,7177/25600]$, $J(4)=[7843/51000,\,3977/25600]$ and $J(8)=[9311/102000,\,2377/25600]$. Rounded outward, these are $[0.27878431,0.28035157]$, $[0.15378431,0.15535157]$ and $[0.09128431,0.09285157]$. The smallest gap, between $J(8)$ and $J(4)$, is $\gamma=\tfrac1{16}-\tfrac{503}{204000}+\tfrac{23}{25600}$. If $\sigma$ and $\sigma'$ first differ at index $n$, the chains share blocks $1,\dots,2n-1$, so Lemma 1.4(2) applies with $r_0=2n$. Since $J(2)>J(4)>J(8)$ pointwise, the smaller $q_1$ gives the larger $V_{r_0}$, by at least $\gamma$.

For continuity: if $\sigma$ and $\sigma'$ agree before index $n$, then $|\Phi(\sigma)-\Phi(\sigma')|\le|I|/a_{8n}\le2^{-8n}$.

(3) A continuous injection of the compact space $\{2,4,8\}^{\mathbb N}$ is a homeomorphism onto its image, so $K$ is compact, perfect and totally disconnected. An $n$-cylinder fixes blocks $1,\dots,2n+1$, so its image has diameter at most $|I|/a_{8n+8}$. Each pair of blocks (odd with $j=8$, even with $j\ge25$) multiplies $a$ by at least $(32\cdot8)(32\cdot25)=204800$. With $3^n$ cylinders, $\mathcal H^s(K)=0$ for $s>\log3/\log204800$. ∎

*Enclosures* `[3]` (Finite certificate: 30 exact blocks with the tail in $I$, width $<10^{-60}$):

| Pattern | $p_{11}$ |
| --- | --- |
| all $q_1=2$ | 0.32580857256481773161718280504853… |
| $q_1=2$ at $r\equiv2\pmod4$, else $8$ | 0.32580857251159929878167152181323… |
| all $q_1=4$ (chain $A$; matches W1-A1) | 0.32579636549808860315642256312837… |
| $q_1=8$ at $r=2$, else $2$ | 0.32579026201794273161718280504853… |
| all $q_1=8$ | 0.32579026196472403892604244216829… |

These patterns use the stated $q_1$ at odd blocks as well. That changes no $V$-term. It changes no carry with $r\le30$ either, because every odd-block change shifts $\theta$ only modulo $2^{158}$ or higher (Prop 2.2) and $c_r+1\le123$. So the extreme rows enclose $\min K$ and $\max K$. The direct difference $p_{11}(\text{all }2)-p_{11}(8\text{ at }r=2)=1.83\cdot10^{-5}$ exceeds $\gamma/a_8=5.95\cdot10^{-6}$.

## 4. Factorization branching at universal fixed residuals

**Lemma 4.1 (universal fixed residuals).** Let $0<A<B$ with $\gcd(A,B)=1$, $b\ge2$ and $P\ge4$. Suppose every $c\ge1$ admits a positive integer $j(c)$ with $\tfrac1b+\tfrac1{bP}-\tfrac{c-A/B}{bPj(c)}=\tfrac AB$. This holds if and only if $PbA+1=(P+1)B$, and then $j(c)=cB-A$.

*Proof.* Solving gives $j(c)=(cB-A)/D$ with $D=B(P+1)-bPA$. Integrality for $c$ and $c+1$ gives $D\mid B$, and then $D\mid A$, so $D=\pm1$. Positivity forces $D=1$. The converse direction is Lean `adaptive_fixed_map`. ∎

**Theorem 4.2.** Let $(A,B,b,P)$ satisfy $PbA+1=(P+1)B$, $B-A\ge2$, $b\ge2$, and $P=qq'$ with $2\le q<q'$. Fix any stem. For $\sigma\in\{0,1\}^{\mathbb N}$, let block $r$ of $x_\sigma$ be $(b,q_1,q_2,c_rB-A)$, with $(q_1,q_2)=(q,q')$ if $r$ is odd or $\sigma_{r/2}=0$, and $(q',q)$ if $\sigma_{r/2}=1$. Then $f(x_\sigma)=\tfrac12+\tfrac1{a_3}-\tfrac{2-A/B}{a_4}$ for all $\sigma$. The map $\sigma\mapsto p_{11}(x_\sigma)$ is injective, continuous and lexicographically decreasing, and its image is a Lebesgue-null Cantor set with $\dim_H\le\log2/\log1440<0.1$.

*Proof.* The frequency formula follows from Lemmas 4.1 and 1.3, and $j_r=c_rB-A\ge B-A\ge2$. For the *uniform bound* put $\kappa=1/(B-A)\le1/2$. Since $|\delta_r|\le c_r$, we have $|\delta_r|/j_r\le c/(cB-A)\le\kappa$ and $1/j_r\le\kappa$. With $b\ge2$, $q_1\ge2$ and $P\ge6$,

$$|V_r|\le\tfrac14+\tfrac1{12}+\tfrac{\kappa(1+M)}{12}\le\tfrac14+\tfrac1{12}+\tfrac{1+M}{24}=M\quad\text{for }M=\tfrac9{23}.$$

For *separation*, at the first differing even block $r_0$ the two chains share $\delta_{r_0}$ and $j_{r_0}$ (Lemma 1.4(2)). Hence

$$V_{r_0}-V'_{r_0}=\frac{q'-q}{bP}+\frac{V_{r_0+1}-V'_{r_0+1}}{bPj_{r_0}}\ge\frac{1-2M\kappa}{bP}\ge\frac{14}{23\,bP}>0 .$$

The rest follows as in Theorem 3.1. For the dimension bound, each pair of blocks multiplies $a$ by at least $(bP(B-A))(bP(2B-A))\ge24\cdot60$. ∎

**Corollary 4.3 (infinite rational families).** $\Pi(f)$ contains a Cantor set for each $f$ below and for every stem. The displayed values use the stem $(2,2,5)$.

| Family | $(A,B,b,P)$ and swap | $f$ (stem $(2,2,5)$) | Lean one-frequency witness |
| --- | --- | --- | --- |
| odd, $n\ge3$ | $(n+1,\,2n+1,\,2,\,2n)$, $(2,n)\leftrightarrow(n,2)$ | $\tfrac{47}{80}+\tfrac1{80(2n+1)}$ | `odd_denominator_family_mem` |
| D2.3 | $(1,\,P+1,\,P+2,\,P)$, $P$ composite, not a prime square | $\tfrac{23}{40}+\tfrac1{40(P+1)}$ | `d23_family_mem` |
| even, $6n+1$ composite | $(84n^2+28n+5,\ 7(6n+1)^2+1,\ 3,\ (6n+1)^2)$, $(s,P/s)$ for a proper factor $s$ of $6n+1$ | $\tfrac7{12}+\tfrac7{120(7(6n+1)^2+1)}$ | `even_denominator_family_mem` (uses $p=q=6n+1$) |
| $10/17$ | $(9,17,2,16)$, $(2,8)\leftrightarrow(8,2)$ | $10/17$ | `ten_seventeenths_mem` |

The verifier `[4]` checks the identity, $j\ge2$, $M\le9/23$ and separation for 51 instances. They are odd $B=7,\dots,41$, D2.3 with $P\le49$, even $n\in\{4,8,9\}$ (where $6n+1=25,49,55$), and $10/17$. For $f=33/56$ ($B=7$) the two everywhere-constant factorizations give $p_{11}=0.32730822645934506647\ldots$ for $(2,3)$ and $0.32725034820719812943\ldots$ for $(3,2)$.

The exclusions are exactly the prime squares $P$. These are $B=5$ in the odd family (so $u=3/5$), $P\in\{4,9,25,49,\dots\}$ in D2.3, and $6n+1$ prime in the even family. For them $P$ has only the factorization $(\sqrt P,\sqrt P)$, so mechanism (b) is void.

## 5. Residual branching at $1/5$ (the case $P=4$)

**Proposition 5.1.** For every stem, $\Pi\bigl(\tfrac12+\tfrac1{a_3}-\tfrac9{5a_4}\bigr)$ contains a Cantor set. With stem $(2,2,9)$ this is $\Pi(3/5)$; Lean `three_fifths_mem` uses the same stem and residual.

*Construction.* Here $\sigma\in\{0,1\}^{\mathbb N}$ indexes the blocks $r=4n-3$. The residual is $1/5$ by default. The default block is $(6,2,2,5c_r-1)$, which fixes $1/5$ for every $c$ by Lemma 4.1 with $(1,5,6,4)$. If $\sigma_n=1$, block $r$ is $(6,2,2,2)$ and block $r+1$ is $(2,2,2,5c_{r+1}-1)$:

- At $c_r=1$, $\tfrac16+\tfrac1{24}\bigl(1-\tfrac{1-3/5}{2}\bigr)=\tfrac15$, so block $r$ sends $1/5$ to $3/5$.
- For every $c$, $\tfrac12+\tfrac18\bigl(1-\tfrac{c-1/5}{5c-1}\bigr)=\tfrac35$, so block $r+1$ sends $3/5$ back to $1/5$.

Residuals stay in $\{1/5,3/5\}$, so Lemma 1.3 gives the frequency.

*Uniform bound $M=1/2$.* The block types $(b,j,|\delta|/j)$ are:

- $(6,2,0)$, a branch block, with $\delta_r=0$ since $r\equiv1\pmod4$;
- $(6,4,\le\tfrac14)$, an odd block with $c=1$;
- $(6,\ge9,\le\tfrac29)$, an even block;
- $(2,\ge9,\le\tfrac29)$, the return block.

Each satisfies $\tfrac1{2b}+\tfrac1{4b}+\tfrac{|\delta|/j+M/j}{4b}\le\tfrac12$. The worst case, $b=2$, gives $0.375+0.035$.

*Separation.* At the first differing block $r_0=4n-3$, the shared values are $c=1$ and $\delta=0$, and $V_{r_0}=\tfrac1{24}+V_{r_0+1}/(24j)$ with $(j,b_{r_0+1})=(4,6)$ or $(2,2)$. Here $V_{r_0+1}=\tfrac3{4b'}+\tfrac{\delta+V''}{4b'(5c-1)}$ with $c\ge2$, $\delta\in\{-c,1-c\}$ and $|V''|\le\tfrac12$. The quotient $(-c-M)/(5c-1)$ increases in $c$ (numerator $1+5M>0$), and $(1-c+M)/(5c-1)$ decreases (numerator $-4-5M<0$), so the extremes occur at $c=2$. This gives exactly $V_{r_0}\in[1777/41472,\,1781/41472]$ if $\sigma_n=0$ and $[337/6912,\,341/6912]$ if $\sigma_n=1$. Rounded outward, these are $[0.0428481,0.0429447]$ and $[0.0487557,0.0493345]$. The gap is $241/41472>0.0058$. Conclude as in Theorem 3.1. ∎

The verifier `[5]` gives enclosures at $f=3/5$: base $0.347818163246943988\ldots$, branching only at $r=1$ $0.347904349852034299\ldots$, and branching at every $r\equiv1\pmod4$ $0.347904349852799118\ldots$. The proof uses only the residual $1/5$ at the branching blocks. It therefore applies after any finite prefix that brings the residual to $1/5$ (§7.4).

## 6. Delayed switching $9/17\to1/17$ (mechanism (a))

**Proposition 6.1.** For odd $R\ge1$, let $x_R$ have stem $(2,2,5)$ and the following blocks:

- blocks $r<R$ follow chain $A$, i.e. $(2,4,4,17c_r-9)$;
- block $R$ is $(2,3,3,2)$;
- blocks $r>R$ are $(18,4,4,17c_r-1)$.

Then $f(x_R)=10/17$, and, with the common value $a_{4R}$,

$$\frac{164243}{547430400}\le a_{4R}\bigl(p_{11}(x_R)-p_{11}(x_A)\bigr)\le\frac{43501}{1762560}.$$

Rounded outward, the bounds are $0.00030002$ and $0.02468058$, and their ratio is below $83$.

Hence $p_{11}(x_1)>p_{11}(x_3)>\dots\downarrow p_{11}(x_A)$. Here $x_1$ is chain $B$ of W1-A1.

*Proof.* Before $R$ the residual is $9/17$ (§3). At $R$, $c_R=1$ because $R$ is odd, and $\tfrac12+\tfrac1{18}\bigl(1-\tfrac{1-1/17}{2}\bigr)=\tfrac9{17}$, so block $R$ sends $9/17$ to $1/17$. Afterwards $1/17$ is universally fixed, since $16\cdot18\cdot1+1=17\cdot17$. Lemma 1.3 gives the frequency.

In the $1/17$ regime, $V\in[0,\tfrac1{50}]$. The lower bound is $V\ge\tfrac1{288}\bigl(1-\tfrac c{17c-1}\bigr)\ge\tfrac1{288}\cdot\tfrac{15}{16}$. For the upper bound, an odd block gives $\le\tfrac1{288}+\tfrac{1/50}{288\cdot16}$ and an even block gives $\le\tfrac5{288}$.

By Lemma 1.4(2), at block $R$ (shared $c_R=1$ and $\delta_R$),

$$V^R_R-V^A_R=\Bigl(\tfrac1{18}-\tfrac1{32}\Bigr)+\delta_R\Bigl(\tfrac1{36}-\tfrac1{256}\Bigr)+\frac{V^{17}_{R+1}}{36}-\frac{V^A_{R+1}}{256}.$$

The first-order term is $7/288$. When $R\equiv3\pmod4$, $\delta_R=-1$ cancels it down to $7/288-55/2304=1/2304\approx0.00043403$. Block $R+1$ is even. There $V^{17}_{R+1}\ge\tfrac1{72}+\tfrac1{288}-\tfrac{2/33+1/1650}{288}$ and $V^A_{R+1}\le\tfrac5{32}$, which gives the lower bound $164243/547430400>0.00030002$. For the upper bound take $\delta_R=0$. Since $R+1$ is even, $\delta\le-1$ there and the next tail is at most $1/50$, so $V^{17}_{R+1}\le\tfrac5{288}$; also $V^A_{R+1}\ge\tfrac7{255}$. This gives $\tfrac7{288}+\tfrac{5/288}{36}-\tfrac{7/255}{256}=\tfrac{43501}{1762560}$. The first version of this note used the weaker estimate $V^{17}_{R+1}\le1/50$, whose value $24239/979200=0.0247538807\ldots$ slightly exceeds its printed bound $0.02475388$.

*Tail domination over all futures.* Chain $A$ has $a_{4R+8}/a_{4R}=(32\cdot8)(32(17c_{R+1}-9))\ge256\cdot800$. So

$$p_{11}(x_{R+2})-p_{11}(x_A)\le\frac{43501/1762560}{204800\,a_{4R}}<\frac{164243/547430400}{a_{4R}}\le p_{11}(x_R)-p_{11}(x_A).$$

The bounds hold for every carry pattern, including the case where block $R$ changes later carries (Prop 2.2). ∎

The verifier `[6]` replays $R=1,3,5,7,9$. The scaled shifts are $0.02417933,\ 0.00030774,\ 0.02417921,\ 0.00030970,\ 0.02418031$, and the values strictly decrease. $p_{11}(x_3)=0.325796365520449558624671\ldots$

*Why mechanism (a) is only countable.* One switch freezes the path at $1/17$, so the family is indexed by $R$ alone. A continuum needs infinitely many independent binary choices. Mechanism (b) supplies them, and so does residual branching (§5). Mechanism (a) can be combined with (b): after the switch, $P=16$ is again branchable. This gives further Cantor sets inside $\Pi(10/17)$, but nothing beyond Theorem 3.1 in cardinality.

## 7. Irrational frequencies

### 7.1 Steps and certified sets

A block with carry $c$ sends a residual $x=u_r$ to $u_{r+1}=c-jd$, where $w=bx-1$ and $d=1-pw$. This is the $U$-recursion of Lemma 1.2. A legal block needs only integer multipliers $\ge2$. Then $d=(c-u_{r+1})/j>0$ automatically, but $w$ may be negative. The certificate uses only *positive steps*: $b\ge2$, $p$ composite, $j\ge2$, $w>0$, $d>0$ and $0<u_{r+1}<5/8$. For irrational $x$ every output is irrational. Three families of options are used:

- **tiny** ($\tau$). If $0<w<\tau$, take $p$ to be the largest even integer below $1/w$. Then $p\ge1/\tau-2\ge10$, so $p$ is composite and not a prime square; $d\in(0,2w)$; $j=\lfloor c/d\rfloor\ge2$; and the output lies in $(0,d)$. Every $x\in(0,\tau)$ is tiny with $b=\lceil1/x\rceil$, because then $w<x$.
- **small** $(b,p;\kappa)$. If $d\in(0,\kappa)$, then $j=\lfloor c/d\rfloor$ gives an output in $(0,\kappa)$.
- **fin** $(b,p,j)$. A rational interval of $x$ whose exact affine image lies in one piece of the target.

All certified steps have $w>0$, which holds automatically when $c\in\{1,2\}$ because then $j\ge2>c-u_{r+1}$. Steps with $w<0$ exist only at blocks with $c\ge3$. They are not used by the certificate (§7.3).

The certified sets are finite unions of intervals with rational endpoints `[7]`. Here COMP is the set of composites in $[4,64]$, and BR is its subset of non-prime-squares:

| Set | Step | Carry | $p$ | $(\tau,\kappa,j_{\max})$ | Target | Size |
| --- | --- | --- | --- | --- | --- | --- |
| $Y_{\rm comp}$ | some $(b,p)$ has $d\in(0,1/6)$ | — | tiny-$w$ ($w<1/12$) or COMP | — | — | 15 pieces |
| $E'$ | odd | $1$ | COMP | $(1/24,1/12,16)$ | $Y_{\rm comp}$ | 344 witnesses, 51 pieces, $\supset(0,0.19639756)$ |
| $Y_{\rm br}$ | branch even | $2$ exactly | BR | $(1/12,1/6,40)$ | $E'$ | 162 witnesses |
| $S'$ | odd | $1$ | COMP | $(1/24,1/12,40)$ | $Y_{\rm br}$ | 451 witnesses, $\supset(0,0.19640467)$ |
| $Y_3$ | entry even | $3$ exactly | COMP | $(1/24,1/6,60)$ | $S'$ | certified |
| $E_3$ | entry odd | $1$ | COMP | $(1/48,1/24,60)$ | $Y_3$ | certified |

The **repair step** is the even block with an unknown carry $c\ge3$. From $x\in Y_{\rm comp}$, take $j=\lfloor c/d\rfloor\ge18$. The output lies in $(0,d)\subset(0,1/6)\subset S'$ *whatever $c$ is*.

The cycle runs over the blocks $r\equiv1,2,3,0\pmod4$, whose carries are $1$, $\ge3$, $1$ and $2$ (Prop 2.1):

$$E'\xrightarrow{c=1}Y_{\rm comp}\xrightarrow{c\ge3}(0,\tfrac16)\subset S'\xrightarrow{c=1}Y_{\rm br}\xrightarrow{c=2,\ p\text{ branchable}}E'.$$

Every witness is checked exactly `[7]`. The checks cover the image inclusion, the domain conditions and the membership of $p$, and confirm that tiny and small outputs land in $(0,\max(2\tau,\kappa))$, the first target piece, with $c/\max(2\tau,\kappa)\ge2$. Witnesses are checked to be sorted and disjoint.

**Entry.** Put $g=y-\tfrac12\in(0,\tfrac18)$ and $u_1=2-m_3(1-a_3g)$.

- For $g<1/24$, take $a_3\in4\mathbb Z$ with $a_3\ge24$ and $d_0=1-a_3g\in(0,1/6)$, then $m_3=\lfloor2/d_0\rfloor$. This gives $u_1\in(0,d_0)\subset E'$. The intervals $(\tfrac5{6a},\tfrac1a)$ overlap for consecutive $a>20$, so they cover $(0,1/24)$. The stem is $(2,a_3/4,m_3)$.
- For $g\in(1/24,1/8)$, the verifier uses 190 exact witnesses, all with $a_3=2m_1m_2\le240$. There are two kinds.
  - *Fin* entries have $m_3\le80$, with either $u_1\in E'$, or $a_3=8$ and $u_1\in E_3$. Route $E_3$ uses $c_1=1$ and $c_2=3$, then joins the cycle at $r=3$.
  - *Small* entries prescribe $m_3=\lfloor2/(1-a_3g)\rfloor$, which is unbounded as $g\to1/a_3$. The cap $m_3\le80$ applies only to the explicitly enumerated fin candidates.

  The witnesses cover $(1/24,1/8)$ except for 176 open windows of total length exactly $2557/34359738368<7.442\cdot10^{-8}$. Their translate by $1/2$ is $W$. The verifier checks the count, the exact length and the five neighbourhoods. The sweep doubles its step while it finds no witness, so it can step over points that are in fact covered. $W$ is therefore an outer cover of the unresolved set, not that set itself (§7.3).

### 7.2 The theorem

**Theorem 7.1.** For every irrational $y\in(1/2,5/8)\setminus W$, $\Pi(y)$ contains a Cantor set.

*Proof.* Fix $y$ and the entry for $y$. For $\sigma\in\{0,1\}^{\mathbb N}$, build $x_\sigma$ block by block. Each step uses the deterministic witness of its certified set with the chain's true carry. At each branch block $r=4n$ (where $p$ is branchable), put $(q_1,q_2)=(s,p/s)$ if $\sigma_n=0$ and $(p/s,s)$ if $\sigma_n=1$, with $s$ the least prime factor of $p$. Residuals stay in the cycle sets inside $(0,5/8)$, so $f(x_\sigma)=y$ by Lemma 1.3. Later blocks of different $\sigma$ may differ, because carries can change (Prop 2.2), but every block is again one of the certified steps.

*Uniform bound $M=8/15$ from block 3 on.* Odd blocks satisfy $\tfrac18+\tfrac{1+M}{16}\le M$. Repair blocks have $|\delta|/j\le cd/(c-d)\le\tfrac{3D}{3-D}=\tfrac3{17}$ (with $D=1/6$) and $j\ge18$, so $\tfrac14+\tfrac18+\tfrac{3/17+M/18}8\le M$. Branch blocks have $c=2$, $p\ge6$ and $j\ge2$, so $\tfrac14+\tfrac1{12}+\tfrac{2+M}{24}\le M$.

*Separation.* At the first differing branch block $r_0=4n\ge4$, Lemma 1.4(2) gives

$$V_{r_0}-V'_{r_0}\ge\frac{(p/s-s)-2M/j}{bp}\ge\frac{1-8/15}{bp}>0 .$$

Injectivity, continuity and the Cantor property follow as in Theorem 3.1. ∎

**Exact runs in $\mathbb Q(\sqrt2)$** `[8]` (a consistency check of the machinery, not part of the proof). For $y=(3+\sqrt2)/8$, $(1+\sqrt2)/4$ and $(4+\sqrt2)/10$, the verifier runs 16 blocks exactly in $\mathbb Q(\sqrt2)$ with true carries. It checks every block identity and that every residual stays irrational and inside its certified set. The stems are $(3,3,29)$ via $E'$, $(2,2,11)$ via $E_3$, and $(2,6,339)$ via the small entry. Three branch patterns give $p_{11}$ enclosures of width $<2^{-1215}$, $2^{-1501}$ and $2^{-2108}$. They are ordered as predicted: smallest prime, then alternate, then $p$ over the smallest prime. The separation gaps are $>2^{-109}$ and $2^{-315}$; $2^{-142}$ and $2^{-409}$; $2^{-155}$ and $2^{-515}$. The $p_{11}$ values are $0.22030729789793\ldots$, $0.35229076479077\ldots$ and $0.29142084623589\ldots$

### 7.3 What remains inside $W$

1. **$W$ is an outer cover.** $W$ is the complement in $(1/2+1/24,\,5/8)$ of the 190 certified entry intervals. Every unresolved irrational target lies in $W$, but $W$ is not certified to be free of entries. Astra's review exhibits a counterexample, which the verifier now checks `[7]`.
   - Put $D=8284708446142464$. The subinterval $g\in(724341228290242/D,\,724341228611731/D)$ has length $1/25769803776$ and lies inside the window $(724341227647264/D,\,724341228611731/D)$.
   - For stem $(2,2,6)$ it has $u_1=48g-4$ in the certified $E_3$ piece $(16974428889185/86299046313984,\,911077052297/4623163195392)$.
   - So every irrational target there already admits the full branching construction.

   The unresolved set is thus a proper subset of the irrational points of $W$.
2. **Positive-step dead zone.** A positive step has $0<w<1/p\le1/4$, so $x\in(1/b,\,5/(4b))$. For $b\ge2$ these intervals miss $[5/12,1/2]$. Hence no positive step starts in $[5/12,1/2]$, and in particular no block with carry $1$ or $2$ does. Blocks with $c\ge3$ do admit negative-$w$ steps there. For example, $x=9/20$ with $c=3$ and $(b,q_1,q_2,j)=(2,2,2,2)$ gives $\tfrac12+\tfrac18\bigl(1-\tfrac{3-1/5}{2}\bigr)=\tfrac9{20}$, so it outputs $1/5$. Carry $3$ occurs at block $2$ whenever $m_1=2$, and the default blocks of §5 then continue indefinitely. The dead zone is a limitation of the certificate, not of the chains.
3. **The $1/5$ funnel, for positive steps.** Take $x=\rho-\varepsilon$ with $\rho\in\{1/5,2/5,3/5\}$ and $\varepsilon>0$ small. The only positive steps have $p=4=2\cdot2$: they are $b=6,3,2$ respectively, with $d=1/5+\lambda_\rho\varepsilon$ and $\lambda_\rho=24,12,8$. The outputs are the numbers $c-jd\in(0,5/8)$.
   - For $c\in\{1,2\}$ there are exactly three, namely $\rho'-\lambda\varepsilon$ with $\rho'\in\{1/5,2/5,3/5\}$ and $\lambda\ge16$.
   - For larger $c$ they form the progression $\vartheta,\vartheta+d,\dots$ below $5/8$, with $\vartheta=c-\lfloor c/d\rfloor d$. This has three *or four* terms. Astra's example: at $1/5-\varepsilon$ with $c=30$ and $d=2999/14900$, the four values $j=149,148,147,146$ give $1/100$, $787/3725$, $6147/14900$ and $4573/7450$. Taking $d=(c-1/100)/(5c-1)$ for large attainable $c$ gives four outputs as $\varepsilon\downarrow0$, so no single neighbourhood restores a three-output bound uniformly in $c$.
   - Since $p=4$ is a prime square, no factorization swap is available. The position of $\vartheta$ depends on $c\bmod d$, which the certificate does not control uniformly. The certified return cycle never uses these exclusions.
4. **The windows, descriptively.** The table records where the sweep left windows. It shows the stems $(2,2,m_3)$ with $u_1\in(0,5/8)$, their $u_1$-ranges rounded outward, and the accumulation points. This is a description of the uncovered sample region. It does not show that no entry exists there (item 1).

| $g=y-\tfrac12$ (cluster, outward) | $u_1$ by $m_3$ (outward) | Accumulation point |
| --- | --- | --- |
| $[0.087425250,\,0.087500001]$ | $m_3=5$: $[0.497010,0.500001]$; $m_3=6$: $[0.196412,0.200001]$ | $g^*=7/80$, $u_1\to1/5$ |
| $[0.092793072,\,0.092857143]$ | $m_3=6$: $[0.454067,0.457143]$; $m_3=7$: $[0.196412,0.200001]$ | $13/140$ |
| $[0.093494543,\,0.093600341]$ | $m_3=6$: $[0.487738,0.492817]$; $m_3=7$: $[0.235694,0.241620]$ | $131/1400$, $u_1\to6/25$ |
| $[0.096818938,\,0.096875001]$ | $m_3=7$: $[0.421860,0.425001]$; $m_3=8$: $[0.196412,0.200001]$ | $31/320$ |
| $[0.099999999,\,0.100000001]$ | $m_3=7,8,9$: near $3/5$, $2/5$, $1/5$ | $1/10$ |

The first piece of $E'$ ends at $905/4608=0.19639756\ldots$, just below $u_1$-ranges near $1/5$. The point $6/25$ is the $c=1$ preimage of $1/5$ under $(5,2,2,4)$, since $\tfrac15+\tfrac1{20}-\tfrac{4/5}{80}=\tfrac6{25}$.

**Remark (negative-$w$ repair steps; Paper proof, not used in Theorem 7.1).** Let $c\ge3$, and let $x$ be an irrational residual with $0<1-bx<1/24$ for some $b\ge2$, i.e. $x\in((23/24)/b,\,1/b)$. Put $|w|=1-bx$. With $j=2$ we need $d=1+p|w|\in\bigl((c-1/6)/2,\,c/2\bigr)$, i.e. $p|w|\in\bigl((c-2)/2-1/12,\,(c-2)/2\bigr)$. This $p$-interval has length $1/(12|w|)>2$, and its lower end exceeds $(5/12)\cdot24=10$. So it contains an even $p\ge12$, and the block $(b,q_1,q_2,2)$ with $q_1q_2=p$ outputs $c-2d\in(0,1/6)$. For example, every irrational $x\in(1/5-1/120,\,1/5)$ escapes to $(0,1/6)\subset S'$ at every block with carry $\ge3$, whatever that carry is. Whether such steps clear all of $W$ is not checked here.

**Open escape statement.** *For every irrational $y\in W$, there is an admissible residual path, built with the true carries, that reaches the certified cycle: $E'$ at a block $\equiv1\pmod4$, or $S'$ at a block $\equiv3\pmod4$.* A local lemma near $1/5$, $2/5$ and $3/5$ from below would suffice only together with a proof that each remaining entry reaches the neighbourhood that lemma requires. Settling the statement would prove Theorem A.3 for every irrational in $(1/2,5/8)$. It is not proved here.

### 7.4 The centres of $W$ are covered

Each $y^*$ is a $1/5$-type frequency:

- $47/80$, $83/140$, $191/320$ and $3/5$ equal $\tfrac12+\tfrac18-\tfrac{9/5}{8m_3}$ for $m_3=6,7,8,9$;
- $831/1400=\tfrac12+\tfrac18-\tfrac{2-6/25}{56}$, with residual $6/25$ and stem $(2,2,7)$.

So Proposition 5.1 gives a Cantor set in $\Pi(y^*)$ for the first four. For $831/1400$ it applies after the prefix block $(5,2,2,4)$ at $r=1$, where $c_1=1$ and $\delta_1=0$ send $6/25$ to $1/5$, with branching at $r\equiv1\pmod4$, $r\ge5$. This remark is a **Lean-supported paper proof** and is not separately replayed by the verifier. The open part of Theorem A.3 is contained in the irrational points of $W$, and by §7.3 item 1 it is a proper subset of them.

## 8. Scope summary

| Statement | Quantifiers and scope | Cardinality of $\Pi$ | Label |
| --- | --- | --- | --- |
| Theorem 3.1 | $y=10/17$ | $2^{\aleph_0}$; contains a null Cantor set, $\dim\le0.0899$ | Lean-supported paper proof |
| Theorem 4.2 and Corollary 4.3 | every stem and every universal fixed $(A,B,b,P)$ with $P$ not a prime square: infinitely many rationals, including odd $B\ge7$ | $2^{\aleph_0}$ each | Lean-supported paper proof |
| Proposition 5.1 and §7.4 | every stem with residual $1/5$, including $3/5$ and the five $y^*$ | $2^{\aleph_0}$ each | Lean-supported paper proof |
| Theorem 7.1 | every irrational $y\in(1/2,5/8)\setminus W$, where $W$ is an outer cover of the unresolved set | $2^{\aleph_0}$ each | Lean-supported paper proof with Finite certificate input |
| Proposition 6.1 | $y=10/17$, a single switch | countably infinite, strictly decreasing | Lean-supported paper proof |
| Propositions 2.1 and 2.2 | every chain; any two chains with a first differing denominator | — | Paper proof |
| Enclosures and $\mathbb Q(\sqrt2)$ runs | listed instances | — | Finite certificate |

**Open problems.**

1. The escape statement (§7.3), which would give every irrational in $(1/2,5/8)$. The negative-$w$ repair steps of §7.3 are a natural ingredient.
2. Rational frequencies outside these families, e.g. D2.3 with $P\in\{9,25,49\}$ or the even family with $6n+1$ prime. Residual branching in the style of §5 may work there but was not checked.
3. Whether some $\Pi(y)$ contains an interval or has positive measure. All sets built here are null.
4. The exact infimum and supremum of $\Pi(10/17)$.
5. A Lean formalization of the continuum constructions.

## 9. Relation to Lean and prior results

**Lean, Phase 49 bridges (Kernel-verified).** Two Phase 49 modules carry the digit-level foundation of every statement here. Each is replayed with `leanchecker` on Hail and uses only the standard axioms; see the receipts in [r-b-lean-review-opus.md](r-b-lean-review-opus.md) and [r-b-pair-review-opus.md](r-b-pair-review-opus.md).

- [`NormalityChecker/LambertActualDigits.lean`](../../NormalityChecker/LambertActualDigits.lean): `lambertReal_floor_prefix` is the floor identity $\lfloor2^{a_k}x\rfloor=w_k$ (W1-A1 Lemma 2). `tendsto_lambertReal_digitFreq` shows that the actual one-frequency over all prefixes converges to the series `lambertFreq`. Both hold for every valid chain.
- [`NormalityChecker/LambertPairSeparation.lean`](../../NormalityChecker/LambertPairSeparation.lean):
  - `cyclicPairCount_step` is the edit recursion $C_{k+1}=m_kC_k+y_k-(t_k-1)$ (W1-A1 Lemma 3(4)).
  - `tendsto_lambertReal_pairFreq` and `tendsto_lambertReal_pairPrefixFreq` show that the actual overlapping `11`-frequency, under both prefix conventions, converges to `lambertPairFreq` $=\lim C_k/a_k$ (W1-A1 Proposition 4).
  - `chain_pair_separation` shows that $x_A$ and $x_B$ both have one-frequency $10/17$, with $p_{11}$ on opposite sides of $163/500$.

So $f$ and $p_{11}$ in Lemma 1.2 are the actual digit frequencies, with kernel-verified limits. What remains paper here is the block grouping of Lemma 1.2, Propositions 2.1 and 2.2, the uniform bounds and separations, and the Cantor-set arguments; the irrational theorem also uses the finite certificate. Hence the label **Lean-supported paper proof**.

**Lean, Phase 47–48 spectrum module.** The following kernel-verified facts in `NormalityChecker/LambertDivisibilitySpectrum.lean` are reused, and here also reproved or sharpened:

- the carry classes `blockCarry_odd`, `blockCarry_mod4_zero`, `blockCarry_even` and `blockCarry_pos` (Prop 2.1);
- causality, `blockCarry_causal` and `blockCarry_pair_causal` (Props 2.1 and 2.2);
- the residual algebra `blockTail_recursion` and `adaptive_fixed_map` (Lemmas 1.3 and 4.1);
- the one-frequency memberships `adaptive_fixed_mem`, `d23_family_mem`, `three_fifths_mem`, `ten_seventeenths_mem`, `odd_denominator_family_mem`, `even_denominator_family_mem` and `irrational_mem_lambertSpectrum`.

`lambertFreq` is the series $\tfrac12+\sum(1-t_k)/a_{k+1}$. The Phase 49 bridges above identify it, and `lambertPairFreq`, with the actual digit frequencies.

A full Lean version of the present results would still need Lemma 1.2's block grouping, Proposition 2.1, the rational uniform-bound and separation inequalities, and the Cantor-set topology. The tilings of §7 are finite, decidable checks.

**Prior work and contribution.**

- W1-A1 and W1-A2 proved $|\Pi(10/17)|\ge2$ with two explicit chains. This is now kernel-verified as `chain_pair_separation`.
- This note raises that to a Cantor set at $10/17$.
- It extends the result to infinitely many rationals, namely every universal fixed residual whose $P$ is not a prime square, and to the residual-$1/5$ family by residual branching.
- It covers every irrational one-frequency outside an outer cover $W$ of measure $<7.5\cdot10^{-8}$ concentrated near five rationals.
- It describes where the positive-step certificate stops: the prime-square multiplier $p=4$ forced near $1/5$, $2/5$ and $3/5$ from below, together with the positive-step dead zone $[5/12,1/2]$. Negative-$w$ steps at carries $\ge3$ leave the dead zone (e.g. $9/20$) and the left neighbourhood of $1/5$ (§7.3 Remark). Their full use is left for future work.
- It makes the carry dependence exact: invariant at the branching block, and changing on explicit residue classes later, for any two chains with a first differing denominator.

## 10. Replay

```
python -B    scripts/phase49_a_infinite_pair_fiber_opus.py
python -B -O scripts/phase49_a_infinite_pair_fiber_opus.py
```

The verifier uses exact integers, `fractions.Fraction` and $\mathbb Q(\sqrt2)$ pairs only. It has no floats and no `assert` statements; the AST self-audit in section `[9]` confirms this.

Receipts for the revised script (Windows host, Python 3.13.13):

| Item | Value |
| --- | --- |
| exit code | 0 under both `python -B` and `python -B -O`; stderr empty; stdout byte-identical between the two |
| checks | `ALL 38679 CHECKS PASSED`, about 5 s |
| stdout, LF-normalized | 7756 bytes, 88 lines, SHA-256 `2e515a14e4c73a1a87e2369ca679a5f5e5b08fd68aded6e5c26f543b6c69add3` |
| stdout, as captured on Windows (CRLF) | 7844 bytes, SHA-256 `731bc258de4f25f221c80bee908df5fd385206ae22bd5cf5304e84440adc5a34` |
| script | 1345 lines, LF, SHA-256 `cfca636829ed8640a33575e304753c6d2d66dd43c5df91a0e40f479cd5e3a1ed` |

The first version of the script (1306 lines, SHA-256 `eb098a6a…a716ad`, 38461 checks) was replayed by Astra on Windows and on Hail (Python 3.14.4). The LF output, `0247f82e…a008e`, was identical on both. The revised script has not yet been replayed on Hail.

Sections: `[1]` words and laws; `[2]` carry invariance and the change law at the first differing denominator; `[3]` 10/17 Cantor family; `[4]` universal fixed residuals; `[5]` residual branching at $1/5$; `[6]` delayed switching; `[7]` irrational certificate, windows and the non-tightness check; `[8]` exact $\mathbb Q(\sqrt2)$ runs; `[9]` AST audit.

## 11. Revision after the cross-provider review

The review is [r-a-fiber-review-astra.md](r-a-fiber-review-astra.md), an AI review, not independent human peer review. It found no Critical issue and confirmed all four conclusions of Theorem A. The repairs are:

1. **Major 1 (outer cover).** $W$ is now described as an explicit open outer cover of the unresolved set, not the exact set (Theorem A.3, §7.1, §7.3 item 1, §7.4). The verifier checks Astra's covered subinterval of length $1/25769803776$ inside a window. The claim that the open cases are "exactly the irrational points of $W$" is withdrawn. The escape statement now includes reachability.
2. **Major 2 (dead zone and funnel).** The dead zone is restricted to positive steps, with the legal negative-$w$ block at $9/20$ (§7.3 item 2). The funnel output count is corrected to three for $c\in\{1,2\}$ and three or four in general, with Astra's carry-30 example (§7.3 item 3). A short remark records negative-$w$ repair steps near $1/5$.
3. **Major 3 (adaptive rules).** Proposition 2.2 is now stated and proved for any two chains with a first differing denominator, with arbitrary later multipliers. Agreement of later multipliers is no longer claimed for arbitrary adaptive rules (§2).
4. **Minor findings.**
   - Evidence labels are updated for the Kernel-verified Phase 49 bridges (lead, §8, §9).
   - Inequalities are given as exact fractions or rounded outward (§3, §5, §6, §7.3). The §6 upper bound now uses the sharper estimate $43501/1762560$.
   - The verifier has exact predicates for the window count, the exact length $2557/34359738368$ and the five neighbourhoods.
   - The $q_1$-cancellation statement in Lemma 1.2 is narrowed.
   - The $(4,4)$ versus $(2,8)$ examples are labelled as first-differing-denominator changes.
   - The $m_3\le80$ cap is restricted to fin entries (§7.1).
