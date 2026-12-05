# Phase 49 · W1-A1 · Two Lambert chains with one-frequency 10/17 and different `11`-frequencies

Phase 49 · Lane A1 (proof) · `claude-opus-5-5`

**Main result (Paper proof).** Two explicit binary divisibility-chain Lambert sums, $x_A$ and $x_B$, both have limiting binary one-frequency exactly $10/17$. Their limiting overlapping frequencies of the word `11` exist and satisfy

$$
p_{11}(x_A)<\frac{3337}{10240}<\frac{163}{500}<\frac{47}{144}<p_{11}(x_B).
$$

So within this family the one-frequency does not determine the two-letter law. The proof works at level 8. The level-11 route in the handoff also closes, with $E_{11}=26$, and two sharper constants are proved in §3. Exact enclosures, labelled **Finite certificate**, are

$$
p_{11}(x_A)=0.325796365498088603156422563128\ldots,\qquad
p_{11}(x_B)=0.326400848922596121768314481068\ldots
$$

Both enclosures have width below $10^{-40}$.

**Evidence labels.** The arguments are **Paper proof**. They are self-contained except for the floor identity of [Phase 46 §G2 Theorem 9](../phase46/w1-fg-partitions-lambert-general-sol.md#g2-weighted-periodic-layers-and-the-initial-binary-period-two) (GF-432, Paper proof), and §1.2 also reproves that identity. The decimal enclosures, the direct level-11 and level-12 counts, and the 60-block replays are a **Finite certificate** from the [exact verifier](../../scripts/phase49_a1_pair_separation_opus.py). No Lean statement covers the pair frequency, $x_B$, or actual digits; see §5. Cross-model review is not independent human peer review.

---

## 0. Conventions

- **Chain.** $a_1=2$ and $a_{i+1}=m_ia_i$ with integers $m_i\ge2$. Put $B_k=2^{a_k}$ and $x=x(\mathbf m)=\sum_{i\ge1}(B_i-1)^{-1}$. Indices are one-based, as in the Lean module, so `chainDenom m k` is $a_k$.
- **Words.** Set $w_1=1$ and $w_{k+1}=w_kS_k+1$, where $S_k=\sum_{0\le i<m_k}B_k^{\,i}$. $D_k$ is the binary word of $w_k$ padded to length $a_k$, most significant digit first, so $D_1=01$. Then $t_k=v_2(w_k+1)$ is the length of the trailing run of ones of $D_k$, and $\operatorname{bit}_e(w)$ is the coefficient of $2^e$ in $w$.
- **Digits.** $d_n=\lfloor 2^nx\rfloor \bmod 2$ for $n\ge1$. These are the canonical (greedy) binary digits. Write $X[n]=d_{n+1}$ with zero-based positions.
- **Counts.** An *overlapping start* of `11` in a finite or infinite word $V$ is a position $n$ with $V[n]=V[n+1]=1$. The *cyclic* count $C(V)$ of a word of length $a$ uses the starts $n=0,\dots,a-1$ with the pair $(V[n],V[(n+1)\bmod a])$. The start $n=a-1$ is the **wrap pair** from the last letter to the first. Put $C_k=C(D_k)$, $N_k=\#\{n: D_k[n]=1\}$, and
  $$P_X(N)=\#\{0\le n<N: X[n]=X[n+1]=1\},\qquad p_{11}(x)=\lim_{N\to\infty}P_X(N)/N .$$
  The cyclic count of a periodic stream $V^\infty$ over one period equals $C(V)$. Every $D_k$ begins with `0` (Lemma 1), so its wrap pair never contributes and $C_k$ also equals the linear count. The verifier checks both counts, and checks a character-string count up to $D_{11}$.
- **Carries.** $c_r=t_{4r+3}-1$, as in Lean `blockCarry`.

## 1. Word lemmas, valid for every chain with $a_1=2$

### 1.1 Recursion, leading zero, level counter and run bound

**Lemma 1.** For every $k\ge1$:

1. $w_k<2^{a_k-1}$, so $D_k$ begins with $0$.
2. $D_{k+1}=D_k^{\,m_k-1}(D_k+1)$ as words of length $a_{k+1}$.
3. $w_{k'}\equiv w_k+(k'-k)\pmod{2^{a_k}}$ for all $k'\ge k$.
4. $t_k\le\rho_k\le k$, where $\rho_k$ is the longest run of ones in $D_k$.
5. For $k\ge2$, $D_k+1$ also begins with $0$. For $k=1$ it does not, since $D_1+1=10$.

*Proof.* (1) The base case is $w_1=1<2$. If $w_k<2^{a_k-1}$, then $w_k+1\le 2^{a_k-1}<B_k$. The top block of $w_{k+1}=w_kS_k+1$ is $w_k$, because $m_k\ge2$ and the $+1$ lands in the lowest block without overflow. Hence $w_{k+1}<2^{a_{k+1}-1}$. (2) Expand $S_k$ and use that the increment fits in the lowest block. (3) Since $S_k\equiv1\pmod{B_k}$, $w_{k+1}\equiv w_k+1\pmod{2^{a_k}}$. Since $a_k\mid a_{k'}$ for $k'\ge k$, induction gives (3). (4) $D_2=(01)^{m_1-1}10$ has $\rho_2=2$, and $\rho_1=1$. For $k\ge2$ every block of $D_{k+1}$ begins with $0$ by (5), so a run never crosses a block boundary. In $D_k+1=u\,1\,0^{t_k}$ the only new run is the trailing run of $u$ extended by one, so $\rho_{k+1}\le\rho_k+1$. (5) $D_k+1$ begins with $1$ only if $D_k=01^{a_k-1}$, which needs $t_k=a_k-1$. For $k\ge2$, $t_k\le k<a_k-1$ because $a_k\ge2^k$. ∎

### 1.2 The words are the actual digits

**Lemma 2 (floor identity; Phase 46 Theorem 9).** For every $k$, $w_k=\lfloor B_kx\rfloor$. Hence the first $a_k$ canonical digits of $x$ form $D_k$, and $X$ is the common limit of the $D_k$.

*Proof.* This is GF-432. A short check follows. Put $P_k=\sum_{i<k}(B_i-1)^{-1}$ and $T_k=\sum_{i>k}(B_i-1)^{-1}$. Each $(B_k-1)/(B_i-1)$ with $i<k$ is a geometric sum, so $w_k=1+(B_k-1)P_k$ by induction from the recursion. Then

$$B_kx=w_k+\bigl[x+(B_k-1)T_k\bigr].$$

Since $1/(B-1)\le2/B$ and $a_{i+1}\ge2a_i$, $T_k\le 4/B_{k+1}\le4/B_k^2$. For $k\ge2$, $B_k\ge16$, so $(B_k-1)T_k<1/4$. For $k=1$, $3T_1\le 3(1/15+4/256)<1/4$. Also $x\le 1/3+1/15+1/64<5/12$. The bracket therefore lies in $[0,2/3)$. The verifier also checks the identity for $k\le7$ by rational enclosure. ∎

### 1.3 The exact edit at one level

**Lemma 3 (edit lemma).** Let $V=D_k^{\,m_k}$, a cyclic word of length $a_{k+1}$, and $V'=D_{k+1}$.

1. $C(V)=m_kC_k$ and $N(V)=m_kN_k$. Each boundary pair between consecutive copies is a copy of the wrap pair of $D_k$.
2. $V$ and $V'$ differ exactly in their last $t_k+1$ letters, so **exactly $t_k+1\le k+1$ bits change per period**.
3. Only the $t_k+2$ cyclic starts $a_{k+1}-t_k-2,\dots,a_{k+1}-1$ can change their pair. This includes the wrap pair.
4. Exactly,
   $$\Delta_k:=C_{k+1}-m_kC_k=y_k-\max(t_k-1,0),\qquad y_k=\operatorname{bit}_{t_k+1}(w_{k+1})\in\{0,1\},$$
   and $N_{k+1}-m_kN_k=1-t_k$. In particular $|\Delta_k|\le\max(1,t_k-1)\le\max(1,k-1)$.

*Proof.* Write the tail of $V$ as $y\,0\,1^{t}$ with $t=t_k$. The tail of $V'$ is $y\,1\,0^{t}$, and $y$ is the unchanged letter just before the edit. The letter $y$ exists and the first letter is not edited, because $a_{k+1}\ge2a_k\ge2(t+1)$. The first letter of both words is $D_k[0]=0$, so both wrap pairs are $0$. Pairs before $y$ agree. In $V$ the tail contributes $\max(t-1,0)$, from the pairs inside $1^t$. In $V'$ it contributes $y$, from the pair $(y,1)$. In $w_{k+1}$ the edited letters are bits $0,\dots,t$, so $y$ is bit $t+1$. ∎

*Subtlety at $k=1$.* For $k\ge2$, $y_k$ lies inside the last block $D_k+1$ and equals $\operatorname{bit}_{t_k+1}(w_k)$. For $k=1$, $D_1=01$ has an empty head, and $y_1$ is the last letter of the previous copy of $D_1$, so $y_1=1$. A formula of the form "$[u$ ends in $1]$" that looks only at the block $D_k$ gives $\Delta_1=0$, which is wrong. The cyclic form above gives $\Delta_1=1$ and $C_2=1$, matching $D_2=0110$. This is the same exception as "thereafter both constituent blocks start with 0" in Phase 46.

### 1.4 Residue law for chains with $m_1=2$

Assume $m_1=2$, so $a_2=4$ and $w_2=6$. Lemma 1(3) with $k=2$ gives

$$w_k\equiv k+4\pmod{16}\qquad(k\ge2).$$

Reading off the low bits gives the following table. The column for $y_k$ uses $w_{k+1}\equiv k+5\pmod{16}$, and that congruence also holds at $k=1$.

| $k$ | $t_k$ | $y_k$ | $\Delta_k$ | $1-t_k$ |
| --- | --- | --- | --- | --- |
| $4r$ ($r\ge1$) | 0 | 0 | 0 | $+1$ |
| $4r+1$ | 1 | $[r\text{ even}]$ | $[r\text{ even}]$ | 0 |
| $4r+2$ | 0 | 1 | 1 | $+1$ |
| $4r+3$ | $c_r+1$ | $\beta_r$ | $\beta_r-c_r$ | $-c_r$ |

In the last row, set $z_r=w_{4r}+4$. Lemma 1(3) gives $w_{4r+3}+1\equiv z_r$ and $w_{4r+4}\equiv z_r\pmod{2^{a_{4r}}}$. Also $4r+5\le a_{4r}$ for $r\ge1$. Therefore

$$c_r=v_2(z_r)-1,\qquad \beta_r=\operatorname{bit}_{c_r+2}(z_r).$$

Equivalently, $\beta_r$ is bit $1$ of the odd part of $z_r$.

Modulo 16, $w_{4r+3}\equiv4r+7$, which gives the carry classes:

- **$r$ odd.** $w_{4r+3}\equiv 11$, so $c_r=1$. Then $w_{4r+4}\equiv4r+8\equiv12$ or $4\pmod{16}$, so $\beta_r=1$ and $\delta_r=0$ for $r\equiv1\pmod 4$, and $\beta_r=0$ and $\delta_r=-1$ for $r\equiv3\pmod 4$.
- **$r\equiv0\pmod4$.** $w_{4r+3}\equiv7$, so $c_r=2$.
- **$r\equiv2\pmod4$.** $w_{4r+3}\equiv15$, so $c_r\ge3$.

**In every case $c_r\ge1$**. These classes agree with Lean `blockCarry_odd`, `blockCarry_mod4_zero`, `blockCarry_even` and `blockCarry_pos`.

**Causality (sharpened).** $c_r$ and $\beta_r$ are functions of $w_{4r}$ alone, hence of $m_1,\dots,m_{4r-1}$. Formally, $c_r$ is defined through $D_{4r+3}$, which is built with $m_{4r},m_{4r+1},m_{4r+2}$. Its value does **not** depend on those three multipliers, and it does not depend on $m_{4r+3}$. This is Lean `blockCarry_causal`. Even more holds. Modulo $2^L$ the class of $w_k$ is $k+\sum_{1\le h<L}\nu(h)2^h$ with $\nu(h)=\#\{i:a_i\mid h\}$, by GF-342 or by summing the geometric quotients in $w_k=1+(B_k-1)P_k$. So $c_r$ depends only on the set $\{a_i<4r+4\}$. The two chains below share $\{a_i<240\}=\{2,4,8,40,80\}$, so **$c_r(x_A)=c_r(x_B)$ for $r\le58$**. The verifier checks this. The common values are $c_1,\dots,c_{12}=1,3,1,2,1,6,1,2,1,3,1,2$.

For any chain with stem $(2,2,5)$, $D_4=0110011101100111011001110110011101101000$, with $C_4=13$ and $N_4=23$. Telescoping Lemma 3(4) with the table gives

$$\frac{C_K}{a_K}=\frac{13}{40}+\sum_{4\le k<K}\frac{\Delta_k}{a_{k+1}},\qquad
\frac{N_K}{a_K}=\frac{23}{40}+\sum_{4\le k<K}\frac{1-t_k}{a_{k+1}}.\tag{1.1}$$

## 2. Limiting frequencies through all prefixes

**Proposition 4.** Let $\ell\in\{1,2\}$ be the pattern length: the letter `1`, or the overlapping word `11`. For every chain with $a_1=2$ the limits $f(x)=\lim N_k/a_k$ and $p_{11}(x)=\lim C_k/a_k$ exist, and they are the limiting frequencies over **all** prefix lengths $N\to\infty$ of the actual digits. Moreover, for every $j\ge1$,

$$\Bigl|p_{11}(x)-\frac{C_j}{a_j}\Bigr|\le\sum_{i\ge j}\frac{|\Delta_i|}{a_{i+1}},\qquad
\Bigl|f(x)-\frac{N_j}{a_j}\Bigr|\le\sum_{i\ge j}\frac{|1-t_i|}{a_{i+1}}.\tag{2.1}$$

*Proof.* Here is the case $\ell=2$; the case $\ell=1$ is identical. By Lemma 3(4), $C_{k+1}/a_{k+1}-C_k/a_k=\Delta_k/a_{k+1}$. With $|\Delta_k|\le k$ and $a_{k+1}\ge2^{k+1}$ the series converges absolutely, so $L=\lim C_k/a_k$ exists and satisfies (2.1).

Let $Y_j=D_j^\infty$. For $n<a_K$, $X[n]=D_K[n]=Y_K[n]$ by Lemma 2. The streams $Y_{k+1}$ and $Y_k=(D_k^{m_k})^\infty$ differ only at positions $\equiv a_{k+1}-t_k-1,\dots,a_{k+1}-1\pmod{a_{k+1}}$. A start $n$ can change its pair only if $n\bmod a_{k+1}$ lies in a window of $t_k+\ell$ residues. Fix $N$ and choose $K$ with $a_K>N$. Then

$$|P_X(N)-P_{Y_j}(N)|\le\sum_{k=j}^{K-1}A_k(N),\qquad A_k(N)\le(t_k+\ell)\,\#\{q\ge0:(q+1)a_{k+1}-t_k-\ell<N\}.$$

If this set is nonempty, then $N>a_{k+1}-t_k-\ell\ge t_k+\ell-1$. The last inequality holds because $a_{k+1}\ge2^{k+1}\ge2(k+1)\ge2(t_k+\ell-1)$. Its size is at most $(N+t_k+\ell-1)/a_{k+1}\le2N/a_{k+1}$. Hence

$$\Bigl|\frac{P_X(N)}N-\frac{P_{Y_j}(N)}N\Bigr|\le\varepsilon_j:=\sum_{k\ge j}\frac{2(t_k+\ell)}{a_{k+1}}\le\frac{2(j+\ell+1)}{a_j}.$$

In addition, $|P_{Y_j}(N)-NC_j/a_j|\le a_j$, since each full period contributes exactly the cyclic count $C_j$. So $\limsup_N$ and $\liminf_N$ of $P_X(N)/N$ lie in $[C_j/a_j-\varepsilon_j,\,C_j/a_j+\varepsilon_j]$ for every $j$. Letting $j\to\infty$ shows that both equal $L$. ∎

This is the deterministic form of [Phase 45 Theorem 3.2](../phase45/w1-hj-phases-chains-sol.md#3-divisibility-chain-orbit-laws-and-exact-counts), equation (3.2), with $L=2$ and the closed form of $\Delta_j$. The one-frequency case is the GF-432 formula $f=\tfrac12+\sum_{k\ge1}(1-t_k)/a_{k+1}$.

## 3. The all-tail error constant

Let $b_i$ be any per-level bound with $|\Delta_i|\le b_i$. Since $a_{i+1}\ge2^{\,i+1-j}a_j$ for $i\ge j$, substituting $n=i+1-j\ge1$ in (2.1) gives $|p_{11}-C_j/a_j|\le a_j^{-1}\sum_{n\ge1}b_{j+n-1}2^{-n}$. The identity $\sum_{n\ge1}(c+n)2^{-n}=c+2$ then gives three bounds:

| Per-level bound | Justification | Tail bound | At $j=11$ |
| --- | --- | --- | --- |
| $b_i=2(i+1)$ | at most $i+1$ bits change (Lemma 3(2)), each in at most 2 starts | $\dfrac{2(j+2)}{a_j}$ | $E_{11}=26$ |
| $b_i=t_i+2\le i+2$ | contiguous window (Lemma 3(3)); this is Phase 45's $\eta_{j,2}$ | $\dfrac{j+3}{a_j}$ | $14$ |
| $b_i=\max(1,t_i-1)\le i-1$ ($i\ge2$) | exact edit (Lemma 3(4)) | $\dfrac{j}{a_j}$ ($j\ge2$) | $11$ |

**Verdict on the handoff constant.** $|p_{11}(x)-C_j(11)/a_j|\le2(j+2)/a_j$ holds for **every** $j\ge1$ and every chain with $a_1=2$, with no off-by-one. The sum starts at $i=j$, and its first term is $2(j+1)/a_{j+1}\le(j+1)/a_j$. The variant $2(j+3)/a_j$ would follow only from the overcount $2(i+2)$ per level. The constant is conservative. The sharp per-level count is $t_i+2$ changed starts, and the net change is at most $\max(1,t_i-1)$. Phase 45 displays the cruder form $\eta_{K,L}\le(K+L+1)/2^K$, which uses $a_K\ge2^K$ in place of $a_K$. For these chains the actual normalized tail $a_{11}\sum_{i\ge11}|\Delta_i|/a_{i+1}$ is $0.0485$ for $A$ and $0.0401$ for $B$ (Finite certificate). That is roughly 500 times smaller than 26.

The verifier checks the three partial-sum identities $\sum_{n\le M}(c+n)2^{-n}=(c+2)-(c+M+2)2^{-M}$ exactly for $1\le j\le40$ and $M\le60$. For every level up to $12$ of both chains it also checks Lemma 3 by direct comparison of $D_k^{m_k}$ with $D_{k+1}$: changed bits, changed starts, $\Delta_k$, and the ones increments.

## 4. The two chains

Both chains have the stem $(m_1,m_2,m_3)=(2,2,5)$, so $(a_1,\dots,a_4)=(2,4,8,40)$. Block $r\ge1$ assigns $(m_{4r},m_{4r+1},m_{4r+2},m_{4r+3})$.

- **$x_A$** uses $(2,4,4,17c_r-9)$ for all $r\ge1$.
- **$x_B$** uses $(2,3,3,2)$ at $r=1$ and $(18,4,4,17c_r-1)$ for $r\ge2$.

**Admissibility.** Since $c_r\ge1$ (§1.4), $17c_r-9\ge8$ and $17c_r-1\ge16$. Every other multiplier is at least $2$. The rule is causal: $m_{4r+3}$ uses $c_r$, which is fixed by $w_{4r}$ before the block starts. For chain $B$ the value $m_7=2$ is not of the form $17c_1-1$, and it needs no carry. Its residual identity still uses the forced value $c_1=1$.

**Exact traces** (verified directly):

| level | $a^A$ | $C^A$ | $a^B$ | $C^B$ |
| --- | --- | --- | --- | --- |
| 4 | 40 | 13 | 40 | 13 |
| 7 | 1280 | 417 | 720 | 235 |
| 8 | 10240 | 3336 | 1440 | 470 |
| 11 | **327680** | **106757** | **414720** | **135365** |
| 12 | 13762560 | 4483792 | 20736000 | 6768248 |

The multipliers are $m^A_{1..11}=(2,2,5,2,4,4,8,2,4,4,42)$ and $m^B_{1..11}=(2,2,5,2,3,3,2,18,4,4,50)$. Both chains have $t_{1..11}=(1,0,3,0,1,0,2,0,1,0,4)$ and $\Delta_{1..11}=(1,1,-2,0,0,1,0,0,1,1,-2)$. Since $c_2=3$ and $\beta_2=1$, $\Delta_{11}=-2$.

**The supplied counts in closed form.** By (1.1) and the table,

$$\frac{C_{11}}{a_{11}}=\frac{13}{40}+\frac1{a_7}+\frac1{a_{10}}+\frac1{a_{11}} .$$

For $A$ this is $(106752+4+1)/327680=106757/327680$. For $B$ it is $(135360+4+1)/414720=135365/414720$. The verifier reproduces both counts four ways: closed form, $\Delta$ recursion, popcount, and character string.

**One-frequency $10/17$.** Put $u_r=a_{4r}\sum_{k\ge4r}(1-t_k)/a_{k+1}$. These are bounded, since $|u_r|\le4r+1$ by the run bound. The table gives

$$f=\frac{23}{40}+\frac{u_1}{40},\qquad
u_r=\frac{a_{4r}}{a_{4r+1}}+\frac{a_{4r}}{a_{4r+3}}+\bigl(u_{r+1}-c_r\bigr)\frac{a_{4r}}{a_{4r+4}} .$$

For **$A$**, $u_r=\tfrac{17}{32}+\tfrac{u_{r+1}-c_r}{32(17c_r-9)}$, so
$$u_r-\tfrac9{17}=\frac{u_{r+1}-\tfrac9{17}}{32(17c_r-9)}.$$
Iterating with bounded $u$ and contraction factor at most $1/256$ gives $u_r=9/17$ for every $r\ge1$. This is the universal fixed point of [Phase 48 B2.1](../phase48/w1-b2-lambert-constructions-sol.md#2-all-universal-fixed-residuals), so $f(x_A)=23/40+9/680=10/17$.

For **$B$** with $r\ge2$, $u_r-\tfrac1{17}=\frac{u_{r+1}-1/17}{288(17c_r-1)}$, so $u_r=1/17$ for $r\ge2$. At $r=1$, $c_1=1$ gives $u_1=\tfrac12+\tfrac1{18}+\tfrac{u_2-1}{36}=\tfrac9{17}$, hence $f(x_B)=10/17$. This is [Phase 48 B1.6](../phase48/w1-b1-lambert-exclusions-opus.md#6-task-b2-targets-1017-35-and-the-controls). The verifier checks the exact identity $\tfrac12+\sum_{k\le4R+3}(1-t_k)/a_{k+1}+u_{R+1}/a_{4R+4}=10/17$ for $0\le R\le59$ on both chains, with the true carries. It also checks every block map.

**Theorem A1 (Paper proof).** For the chains above:

1. Both $x_A$ and $x_B$ have limiting canonical binary one-frequency $10/17$.
2. The limiting overlapping `11`-frequencies exist.
3. $p_{11}(x_A)<\dfrac{3337}{10240}<\dfrac{163}{500}<\dfrac{47}{144}<p_{11}(x_B)$.

*Proof 1 (structural, level 8).* For any chain with stem $(2,2,5)$, put $V_r=a_{4r}\sum_{k\ge4r}\Delta_k/a_{k+1}$. By (2.1) and §3, $|V_r|\le 4r$, so $|V_3|\le12$. By (1.1), $p_{11}=C_8/a_8+V_2/a_8$ with $C_8/a_8=13/40+1/a_7$. The block-2 multipliers and $\Delta_8,\dots,\Delta_{11}=0,1,1,-2$ then give the following.

- **Chain $A$.** $a_7=1280$, $a_8=10240$ and $a_{12}=1344a_8$. So $V_2=\tfrac18+\tfrac1{32}+\tfrac{-2+V_3}{1344}\le\tfrac{55}{336}<1$. Hence $p_{11}(x_A)<\tfrac{417}{1280}+\tfrac1{10240}=\tfrac{3337}{10240}$.
- **Chain $B$.** $a_7=720$, $a_8=1440$ and $a_{12}=14400a_8$. So $V_2=\tfrac1{72}+\tfrac1{288}+\tfrac{-2+V_3}{14400}\ge\tfrac{59}{3600}>0$. Hence $p_{11}(x_B)>\tfrac{47}{144}$.

The comparison $3337\cdot500=1668500<1669120=163\cdot10240$ and $163\cdot144=23472<23500=47\cdot500$ finishes the proof. ∎

The separation happens in block $r=1$. There the only nonzero `11` increment is $\Delta_6/a_7$, which equals $1/1280$ for $A$ and $1/720$ for $B$.

*Proof 2 (handoff route, level 11).* By (2.1) and §3, $|p_{11}-C_{11}/a_{11}|\le26/a_{11}$, and

$$(106757+26)\cdot500=53391500<53411840=163\cdot327680,$$
$$(135365-26)\cdot500=67669500>67599360=163\cdot414720.$$

So $E_{11}=26$ is valid. The largest integer error numerators that still separate are $66$ for $A$ and $166$ for $B$. ∎

## 5. Relation to the Lean development

`NormalityChecker.LambertDivisibilitySpectrum.ten_seventeenths_mem` proves `(10/17 : ℝ) ∈ LambertSpectrum`. That is, *there exists* a valid `m` with `lambertFreq m = 10/17`. It comes from `adaptive_fixed_mem (A:=9) (B:=17) (b:=2) (p:=4) (q:=4)` with seed $(2,2,5)$ through `realize_pairs`. The construction follows chain $A$'s recipe, but the statement is existential. It does not name $\mathbf m$ or assert that it equals chain $A$.

`lambertFreq` is the series $\tfrac12+\sum(1-t_k)/a_{k+1}$, not the actual digit frequency. The bridge is GF-432 Theorem 9, a Paper proof, and Phase 49 Lane B is formalizing it. Chain $B$ is not a Lean witness. Its first block $(2,3,3,2)$ precedes the D2.3 fixed point with $p=16$, while `d23_family_mem` places the fixed residual directly after the stem triple. Nothing in Lean concerns `11`-frequencies. The kernel-verified facts reused here are the carry classes (`blockCarry_*`) and causality (`blockCarry_causal`), and §1.4 reproves both. Once Lane B lands, the one-frequency part becomes **Lean-supported paper proof**. The pair-frequency statement would still need a Lean version of Lemma 3 and Proposition 4.

## 6. Prior results and the exact contribution

- **Elementary in general.** For unrestricted binary sequences, a fixed one-frequency allows many `11`-frequencies. For example, $(01)^\infty$ has $p_{11}=0$ and $(0011)^\infty$ has $p_{11}=1/4$, both at frequency $1/2$. Separations of this kind are familiar and need no proof.
- **In this repository.** GF-342 (Phase 44) and [Phase 45 Theorem 3.2](../phase45/w1-hj-phases-chains-sol.md#3-divisibility-chain-orbit-laws-and-exact-counts) supply exact word-frequency formulas and convergence for every divisibility-chain Lambert sum. Phase 46 G2 Theorem 9 (GF-432) supplies the actual-digit bridge and the one-frequency range $(1/2,5/8)$. Phase 47 and 48 (GF-449, GF-451, GF-452) map the one-frequency spectrum, including the two $10/17$ witnesses ([B2.1](../phase48/w1-b2-lambert-constructions-sol.md), [B1.6](../phase48/w1-b1-lambert-exclusions-opus.md)). [Candidate L v2](../../papers/candidate-l-divisibility-chain-v2/README.md) treats the one-frequency lower bound. None of these compares two chains of equal one-frequency at the level of two-letter words.
- **Literature.** One standard web search found no source on word frequencies inside this family. The closest items are Crandall's work on binary digits of the Erdős–Borwein constant $\sum1/(2^n-1)$ and a Hexagon preprint titled "Frequencies of Digit Blocks in Sparse Lambert Sums". The search surfaced only that title, so I have not read or audited it, and it should be checked before any priority claim. This is not an exhaustive literature review.
- **Contribution.** Inside binary divisibility-chain Lambert sums, the fibre of the one-frequency map over $10/17$ contains at least two distinct `11`-frequencies. They are separated by an explicit rational, $163/500$, and the gap exceeds $6.04\times10^{-4}$. Equivalently, the GF-432 one-frequency does not determine the order-2 digit law on this family. The method also gives a closed per-block formula for $p_{11}$ on every chain with stem $(2,2,5)$:
  $$p_{11}=\frac{13}{40}+\sum_{r\ge1}\Bigl(\frac{[r\text{ even}]}{a_{4r+2}}+\frac1{a_{4r+3}}+\frac{\delta_r}{a_{4r+4}}\Bigr).$$
  Here $\delta_r=0$ for $r\equiv1\pmod4$, $\delta_r=-1$ for $r\equiv3\pmod4$, and $\delta_r=\beta_r-c_r$ for even $r$. This formula is the natural starting point for Wave 2's search for infinitely many `11`-frequencies at one fixed one-frequency.

## 7. Attribution

- **Phase 44 to 48 ingredients.** The reflection formula for $w_k$ and word laws (GF-342) come from Phase 44. Phase 45 Theorem 3.2 supplies the cyclic count recursion and tail $\eta$. Phase 46 G2 Theorem 9 supplies the floor identity, $D_{k+1}=D_k^{m-1}(D_k+1)$, $t_k\le k$ and the one-frequency series. Phase 47 and 48 supply the ruler law (B1.1), the carry classes and causality in Lean, the universal fixed point $9/17$ with chain $A$ (B2.1, GF-451, Lean `ten_seventeenths_mem` as an existential series statement), and chain $B$ (B1.6).
- **Supplied Phase 49 handoff.** The choice of the pair $x_A,x_B$ as a test of order-2 separation, the target $163/500$, the level-11 values $a_{11}$ and $C_{11}$, the tail form $2(j+2)/a_j$, and $E_{11}=26$.
- **This lane.** The closed edit formula $\Delta_k=\operatorname{bit}_{t_k+1}(w_{k+1})-\max(t_k-1,0)$, with the $k=1$ boundary correction. The residue table for $t_k$ and $\Delta_k$, including $\delta_r=-1$ at $r\equiv3\pmod4$. The readout $c_r=v_2(w_{4r}+4)-1$ and $\beta_r=\operatorname{bit}_{c_r+2}(w_{4r}+4)$. The prefix-convergence proof for overlapping pairs. The verification of the $2(j+2)/a_j$ constant and the sharper $(j+3)/a_j$ and $j/a_j$. Closed forms for both supplied counts. The level-8 structural proof with the sharper separating rationals $3337/10240$ and $47/144$. The exact enclosures. The equality $c_r(A)=c_r(B)$ for $r\le58$.

## 8. Subtleties and corrections found

1. **Edit at the block boundary when $k=1$.** See Lemma 3. A block-local formula undercounts $\Delta_1$ by one.
2. **Odd blocks are not all neutral for `11`.** $\Delta_{4r+3}=-1$ when $r\equiv3\pmod4$, since $\beta_r=0$ there. My first draft of the verifier asserted $\Delta_{4r+3}=0$ for all odd $r$, and it failed at $r=3$. The corrected statement is checked for $r<60$.
3. **The level-11 counts do not depend on $c_2$.** $D_{11}$ uses only $m_1,\dots,m_{10}$, so the supplied counts are carry-free. $c_2=3$ first enters through $m_{11}$ and $\Delta_{11}=-2$.
4. **"Causal" can be stated more strongly.** $c_r$ is independent of the whole block $r$, not just of $m_{4r+3}$.
5. **The tail constant is not tight.** $2(j+2)/a_j$ is valid, but it overestimates the true level-11 tail by a factor of about 500.

## 9. Replay

`python scripts/phase49_a1_pair_separation_opus.py` and `python -O scripts/phase49_a1_pair_separation_opus.py` both exit 0 with byte-identical stdout ending `ALL 11361 CHECKS PASSED`. Each run takes about 1.5 s on Windows with Python 3.13.13.

The verifier builds every $D_k$ for $k\le12$ directly as big integers, with $a_{12}$ up to $2.07\times10^7$ bits. It counts by string up to $k=11$. It runs a mod-$2^{4096}$ low-bit model through level 240 with adaptive carries, computed both causally and from $t_{4r+3}$. It checks every multiplier, the residue table, the one-frequency identities, the tail constants, both inequality routes and the enclosures. An AST audit finds no `assert` statements, no float literals and no `float()` calls.
