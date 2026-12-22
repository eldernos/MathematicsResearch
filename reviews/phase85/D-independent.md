# Phase 85 · D · Blind independent challenge on mixed character estimates and joint normality

*Wave 1 independent reconstruction and control audit, written by Gemini Neon (High) as an AI reviewer. Base commit `dcde1c9b03b48c7392775475128fd01a527c7ad1`, tree `81dae210ece594f944c87769b5c52e0122e94411`, both verified before any edit. No Phase 85 Package C or Package D draft existed at this commit, and nothing outside this worktree was searched for one. **Cross-model review is not independent human peer review.** Finite numerical checks certify finite instances only. No benchmark status changes, and nothing here establishes normality or algebraic independence of unchanged $\ln 3$, $\ln 2$, or $\pi$.*

[Dispatch §D](../../docs/phase85-dispatch.md#d--joint-normality-across-sources) · [Common-series packet](../../docs/phase85-common-series.md#d1-a-joint-theorem-by-isolating-the-latest-active-window) · [LS-29 partitions](../../notes/phase81/Partitions/README.md) · [LS-31 nonlinear](../../notes/phase82/Nonlinear/README.md) · [LS-42 transfer](../../notes/phase84/Transfer/README.md)

## 0. Verdict and first unproved estimate

**Verdict.** The proposed latest-active-window reduction for mixed linear characters (**D1**) and the multi-source polynomial/rational descent on the product affine space (**D2**) **both survive independent reconstruction**, conditional on C's common-law moving-block cancellation estimate and two verified external inputs. No obstruction was found inside D1 or D2 once five sharp interface and algebra traps (listed below) are handled properly.

**First unproved estimate.** On the common odd-index shell $m \in [N, 3N)$ ($N = 3^r$), D1 and D2 reduce every mixed character average and regular nonlinear test to the deterministic moving-block shell average
~~~math
\lim_{r\to\infty}\ \sup_{\delta\le|\xi|\le D_*}\ \frac1N\sum_{n\in\mathcal R_r(q,b)}\bigl|M_n^{(q)}(\xi)\bigr|=0,
\qquad
M_n^{(q)}(\xi)=\frac1{w_r}\sum_{m\in J_n}e(\xi b^n a_{q,m}),
\tag{$\mathrm H_{C,\mathbb R}$}
~~~
for every fixed $q\in\mathcal Q=\{2,3,5\}$ (more generally every prescribed $q$ in a finite family of distinct ratios), integer base $b\ge2$, and fixed $0<\delta\le D_*$, with shell-varying scale factor $\beta_r(q)=q^{\lfloor\log_q N\rfloor}/N\in(1/q,1]$ and schedule $q_{\max}^{2K_r}\le\sqrt N$. Linear joint normality (D1) needs only the integer-frequency restriction $(\mathrm H_{C,\mathbb Z})$ ($\xi\in\mathbb Z\setminus\{0\}$); nonlinear descent and rational images (D2) require the full real-frequency bound $(\mathrm H_{C,\mathbb R})$. At `dcde1c9b03b48c7392775475128fd01a527c7ad1`, Package C has not yet been built or verified in the repository. Although our sketch check in §5 indicates that LS-42 §3's Dirichlet mesh and endpoint-rounding proof should transfer to $v\in[1,3]$ uniformly in $\beta_r(q)\in(1/q,1]$, **$(\mathrm H_{C,\mathbb R})$ (and $(\mathrm H_{C,\mathbb Z})$) is the first unproved estimate in the D pipeline**.

| # | Claim (on one shared partition $\lambda$, fixed $\mathcal Q=\{2,3,5\}$, $C$ compact $\overline\dim_B C=0$, countable field $F\ni\ln3,\ln2,\pi$) | Independent verdict | Evidence status at `dcde1c9b` | § |
|---|---|---|---|---|
| 1 | Faster-source mixed tail bound $b^n\sum_{m>l_n}|a_{q,m}|<T_q q_0^2 q_0^{2K}(q_0/q)^{l_n}$ for $q>q_0$ on retained $q_0$-starts (preserving full signed Machin pairs) | **Proved** unconditionally from LS-42 §1 | Paper proof (independent reconstruction) | §2.2 |
| 2 | D1 linear joint absolute normality: fixed-label triple $(W_{2,i_2},W_{3,i_3},W_{5,i_5})$, shared proper union $(W_2(E_S),W_3(E_S),W_5(E_S))$, separate nonconstant patterns, and multi-coordinate tuples with no all-constant character row (including vector backgrounds $y\in C_0^L$) | **Succeeds** conditionally | **Conditional** on $(\mathrm H_{C,\mathbb Z})$ + External inputs (Azuma–Hoeffding, Weyl) | §2.3–§2.5 |
| 3 | Marginal-only reasoning (e.g. $(W_2(E_S),W_2(E_S))$) and exhaustive tuples (e.g. $(W_q(E_S),W_q(E_{\mathbb N\setminus S}))_{q\in\mathcal Q}$) | **Counterexample / exact equivalence**: marginal normality does not imply joint u.d.; exhaustive tuple u.d. in base $b$ is equivalent to joint base-$b$ u.d. of $(\ln3,\ln2,\pi)$ | Paper proof (unconditional direction); **Conditional** on $(\mathrm H_{C,\mathbb Z})$ (converse) | §4.2–§4.3 |
| 4 | Candidate affine space $A=\prod_{q\in\mathcal Q}(S_q v_0^{(q)}+V_q)$ has no extra linear or algebraic identities over $F$ despite shared labels | **Succeeds** conditionally (proved minimal via algebraic independence of $t$) | **Conditional** on $(\mathrm H_{C,\mathbb R})$ + External input (Azuma–Hoeffding) | §3.1, §3.3 |
| 5 | D2 polynomial images $y+P(X)$, pole-safe rational images $y+P(X)/Q(X)$ ($Q|_A\not\equiv0$, nonconstant on $A$), and joint nonlinear/monomial/rational tuples (without assuming algebraic independence of $\ln3,\ln2,\pi$) | **Succeeds** conditionally, **only after** reducing $P|_A/Q|_A$ to lowest terms in $F[T]$ before selecting $q_0$ | **Conditional** on $(\mathrm H_{C,\mathbb R})$ + External inputs (Azuma–Hoeffding, Weyl) | §3.2–§3.4 |
| 6 | Deterministic / computable common partition for D1–D2 ($C=\{0\}$) | **Open** at dispatch; conditional shell-level Azuma bound survives for every fixed past (exponential LS-39 search), while polynomial complexity requires A+C compatibility | **Open** (requires C2 + LS-39 transfer or A) | §3.5 |
| 7 | Countable family of distinct integer ratios $q\ge2$ | **Conditional** (finitely many sources per test only; needs $K_r=o(r)$ diagonalized against $H_{r,q}$) | **Open** / **Conditional** on C2 stretch | §3.5 |
| 8 | Normality or algebraic independence of unchanged $\ln3,\ln2,\pi$ | **Untouched** | **Open** | §4.2, §4.3 |

**Earliest traps discovered by independent reconstruction.**

1. *Unreduced rational cancellation before selecting $q_0$ (§3.4, §4.5).* For $f(x_2,x_3)=(x_2 x_3)/x_2$ on $A=\mathbb R^2$, both numerator and denominator formally involve $q=2$, yet $\partial_{x_2} f\equiv0$. Selecting $q_0=2$ from the unreduced pair fails regularity; one must reduce $\tilde P/\tilde Q=\tilde P_0/\tilde Q_0$ to lowest terms in the UFD $F[T]$ **before** picking $q_0$.
2. *Premature source switch when $\nabla_{q_0} P(X)=0$ (§4.5).* Dropping a slower source $q<q_0$ merely because its partial derivative vanishes at a realized point causes exponential tail blowup in the faster clock: for $P(x_2,x_5)=x_2^2+x_5$ at $X_2=0$ in the $q_0=5$ clock, $b^n(X_{2,u_n})^2\asymp(5/4)^x\to\infty$. Slower sources may be eliminated only when **formally absent** on $A$; vanishing of the first active derivative on $A$ is instead ruled out by least-degree descent at zero.
3. *Missing $q>q_0$ columns in the shell restriction union bound (§2.3, §4.4).* Even though faster sources $q>q_0$ sit inside the $\mathcal F_{l_n}$-measurable head $X_{q,l_n}$, their earlier shell-$r$ slots (including their own active windows) carry labels up to $w_r-1$. Union-bounding only over $\tilde c_{q_0}|_{[0,w_r)}$ fails for adaptive $q>q_0$ patterns; the martingale union bound must charge the **joint** restriction across all $q\ge q_0$, of size $(2H+1)^{d_{\ge q_0} w_r}$.
4. *Replacing exact intercept $L_n$ by shell head $R$ (§3.2, §4.4).* In the $q_0=2$ clock on shell $r$, $q=3$ and $q=5$ have active slots inside $[N,l_n)$. Dropping $X_{q,l_n}-X_{q,N-1}$ from the intercept creates a scaled phase error $\sim(8/3)^N\to\infty$, whereas keeping $f(L_n)$ exact and freezing only the slope $\nabla_{q_0} f(R)$ yields a Taylor error $O(q_0^{-N}q_0^{2K}/N)\to0$.
5. *Nonzero constant translations when a character eliminates the latest clock (§2.1, §4.2).* A row like $(1,1,1)$ on $(W_2(E_S),W_2(E_{\mathbb N\setminus S}),W_3(E_S))$ eliminates $q=2$ not to $0$ but to $\ln3$. Even at zero background $C=\{0\}$, the countable translation set $\sum_q\mathbb Z S_q\subset F$ must be included in the countable intersection before drawing $\omega$.

---

## 1. Common law, quantifier order, and imported C interface

### 1.1 Sources, weights, and exact tail bound

Let $\mathcal Q=\{q_1<q_2<\dots<q_L\}\subset\mathbb Z_{\ge2}$ be a prescribed finite family of distinct dominant geometric ratios; for the three designated classical series, $\mathcal Q=\{2,3,5\}$. For positive odd integers $m\in\mathcal O=\{1,3,5,\dots\}$,
~~~math
a_{2,m}=\frac{2}{m2^m},\qquad
a_{3,m}=\frac{2}{m3^m},\qquad
a_{5,m}=(-1)^{(m-1)/2}\left(\frac{16}{m5^m}-\frac{4}{m239^m}\right),
~~~
with endpoints $S_2=\ln3$, $S_3=\ln2$, and $S_5=\pi$. Each weight has the LS-42 form $a_{q,m}=c_q\sigma_{q,m}(1-\rho_{q,m})/(mq^m)$ with $(c_q,\sigma_{q,m},\rho_{q,m})=(2,1,0)$ for $q\in\{2,3\}$ and $(16,(-1)^{(m-1)/2},\frac14(5/239)^m)$ for $q=5$. Note $0<\rho_{5,m}\le\frac14(5/239)<1/128$ for all odd $m\ge1$, so $|a_{5,m}|<16/(m5^m)$ while preserving the whole signed Machin pair. For every integer $t\ge0$ and every $q\in\mathcal Q$,
~~~math
\sum_{m>t,\;m\in\mathcal O}|a_{q,m}|
\le T_q\frac{q^{-t}}{t+1},
\qquad T_q=\frac{c_q}{q-1}
\quad (T_2=2,\ T_3=1,\ T_5=4).
\tag{1.1}
~~~
Indeed, summing all integers $m>t$ gives $c_q(t+1)^{-1}\sum_{m>t}q^{-m}=T_q q^{-t}/(t+1)$ (and summing odd $m>t$ alone is even sharper since $q/(q^2-1)<1/(q-1)$).

### 1.2 Common index-shell law (C2)

Fix a compact set $C\subset\mathbb R$ of upper box dimension zero, set $C_0=C\cup\{0\}$, and fix a countable real field $F\subset\mathbb R$ containing $\{S_q:q\in\mathcal Q\}$ (for $\{2,3,5\}$, $F\supseteq\mathbb Q(\ln3,\ln2,\pi)$). No algebraic independence of $\{S_q\}$ over $\mathbb Q$ is assumed.

For shell $r\ge1$, set $N=3^r$ (always odd) and partition the $N$ odd indices $N+2k$ ($0\le k<N$) of $[N,3N)$ into $Q_0=\lfloor N/w_r\rfloor$ full blocks $\beta_{r,j}=\{N+2k:jw_r\le k<(j+1)w_r\}$ of width $w_r=\max(1,\lfloor K_r/3\rfloor)$, followed by a deterministic remainder of $s_r=N-Q_0 w_r<w_r$ slots starting at $E_r=N+2Q_0 w_r=3N-2s_r$. Put $\lambda(1)=0$ on shell $0=\{1\}$, assign remainder slot $E_r+2k$ label $k$, and on each full block draw an independent uniform bijection $\pi_{r,j}:\{0,\dots,w_r-1\}\to\beta_{r,j}$ setting $\lambda(m)=\pi_{r,j}^{-1}(m)$. The **same** labelling $\lambda:\mathcal O\to\mathbb N$ defines $D_i=\lambda^{-1}(i)$ and $W_{q,i}=\sum_{m\in D_i}a_{q,m}$ for every $q\in\mathcal Q$. Because $N=3^r$ is odd, all shells have identical odd parity and no parity shift occurs.

Put $q_{\max}=\max\mathcal Q$ ($=5$ here) and $H_r=\ln N_{\rm net}(C_0,q_{\max}^{-4N})=o(N)$. Choose a nondecreasing integer schedule $K_r\to\infty$ satisfying
~~~math
q_{\max}^{2K_r}\le\sqrt N=3^{r/2}\quad\text{eventually},
\qquad
K_r(H_r+\ln N+1)=o(N).
\tag{$\mathrm S_C$}
~~~
For $\mathcal Q=\{2,3,5\}$, the first condition is $K_r\le\frac{\ln 3}{4\ln 5}r\approx 0.17065155\,r$ eventually (e.g. $K_r=\max(3,\lfloor r^{1/3}\rfloor)$ for $C=\{0\}$, or $K_r=\max(3,\lfloor r/6\rfloor)$). By LS-29 Theorem 2.1, deterministically for every $\omega$, the classes $D_i$ partition $\mathcal O$, each $D_i$ is infinite of density zero uniformly in $i$, and every index $m<3N$ carries a label $<w_r$ by monotonicity of $w_r$.

### 1.3 Clocks, cuts, and imported C premises

For fixed $q\in\mathcal Q$ and integer observation base $b\ge2$, put $\alpha_q=\log_q b>0$. The $q$-clock observations of shell $r$ are $\mathcal N_r(q,b)=\{n\in\mathbb N:N\le x=\alpha_q n<3N\}$ (at most $2N/\alpha_q+1$ starts). Define
~~~math
s=\lfloor\log_q N\rfloor,\qquad
\beta=\beta_r(q)=\frac{q^s}{N}\in\Bigl(\frac1q,1\Bigr],\qquad
B_n=2\Bigl\lfloor\frac{x-s}{2}\Bigr\rfloor,\qquad
\theta_n=x-s-B_n\in[0,2),
~~~
~~~math
l_n=B_n-2K_r,\qquad u_n=B_n+K_r,\qquad W_n=(l_n,B_n]\cap\mathcal O=\{B_n-(2i+1):0\le i<K_r\}.
~~~
Retain $n\in\mathcal R_r(q,b)$ when $l_n\ge N$ and $u_n<E_r$. Check the edges:
- *Parity and fresh block.* Since $N=3^r$ is odd and $l_n$ is even, $l_n\ge N$ implies $l_n+1\ge N+2$, with integer slot coordinate $k_0=(l_n+1-N)/2\ge1$. The least multiple of $w_r$ at or above $k_0$ is at most $k_0+w_r-1$; since $K_r\ge3w_r\ge2w_r-1$ (for $K_r\ge3$), the full block $J_n$ starting there lies entirely inside $W_n\subset(l_n,B_n]$ and strictly before $E_r$.
- *Rejected starts.* Lower-edge rejections satisfy $x<N+s+2K_r+2$, costing at most $(s+2K_r+2)/\alpha_q+1=O_{q,b}(r+K_r+1)$ starts. Upper-edge rejections satisfy $x\ge 3N-2s_r-K_r+s$. Under $(\mathrm S_C)$, for $q_{\max}=5$ we have $K_r+2s_r<\frac53 K_r\le\frac5{12}r\log_5 3$, while $s=\lfloor r\log_5 3\rfloor$, so upper-edge rejections vanish identically on late shells (margin ratio $\log_5 3 / (\frac53\cdot\frac{\ln 3}{4\ln 5})=2.4>1$). Even without this margin, upper rejections cost at most $(2w_r+K_r)/\alpha_q+1=O_{q,b}(K_r)$.
- *Filtration.* Set $\mathcal F_t=\sigma(\pi_{r',j}:\min\beta_{r',j}\le t)$. Every index $m\le l_n$ has $\lambda(m)$ $\mathcal F_{l_n}$-measurable; $J_n$ has $\min J_n>l_n$, so $\pi_{J_n}$ is independent of $\mathcal F_{l_n}$ and revealed by $\mathcal F_{u_n}$.

**Imported premises from Package C:**
- $(\mathrm H_{C,\mathbb Z})$: For each $q\in\mathcal Q$, $b\ge2$, and $k\in\mathbb Z\setminus\{0\}$, $\lim_{r\to\infty}N^{-1}\sum_{n\in\mathcal R_r(q,b)}|M_n^{(q)}(k)|=0$.
- $(\mathrm H_{C,\mathbb R})$: For each $q\in\mathcal Q$, $b\ge2$, and $0<\delta\le D_*$, $\lim_{r\to\infty}\sup_{\delta\le|\xi|\le D_*}N^{-1}\sum_{n\in\mathcal R_r(q,b)}|M_n^{(q)}(\xi)|=0$.

**Quantifier order.** Fix $(\mathcal Q, C, F, (K_r))$ before the probability space $\Omega$. Construct one probability-one event $\Omega^*\subset\Omega$ by a countable intersection over $(q_0, (d_q)_{q\ge q_0}, H, b, h, f, \varepsilon)$ (and vector-background characters $\mathbf h$ for $C_0^L$). Only **after** drawing $\omega\in\Omega^*$ are chosen the dimensions, integer column patterns $(v_i^{(q)})$ (possibly $\omega$-dependent and noncomputable), rational tests $f=P/Q$ over $F$, backgrounds $y\in C_0$ (or $C_0^L$), bases $b\ge2$, and integer characters. Uniformity of Weyl averages holds only within a fixed test and separated stratum $(d,H,u,v,\eta,\rho)$, never over unrestricted patterns.

---

## 2. Same-index mixed phase and linear joint normality (D1)

### 2.1 Per-source aggregation and active clock selection

Given $M\ge1$ linear coordinates $X^{(j)}=\sum_{i\ge0}c_i^{(j)}W_{q(j),i}$ with $q(j)\in\mathcal Q$ and $c^{(j)}\in[-H,H]^{\mathbb N}$, and a nonzero integer character $\mathbf h=(h_1,\dots,h_M)\in\mathbb Z^M\setminus\{0\}$, first group all coordinates sharing the same source $q$:
~~~math
\sum_{j=1}^M h_j X^{(j)}=\sum_{q\in\mathcal Q}\sum_{m\in\mathcal O}\tilde c_{q,\lambda(m)}a_{q,m},
\qquad
\tilde c_{q,i}:=\sum_{j:\,q(j)=q}h_j c_i^{(j)}.
~~~
Put $\tilde H_q=\sum_{j:q(j)=q}|h_j|H\le\|\mathbf h\|_1 H$. Let $\mathcal Q_{\rm act}=\{q\in\mathcal Q:\tilde c_q\text{ is nonconstant}\}$.
- If $\mathcal Q_{\rm act}=\varnothing$, then every $\tilde c_q\equiv\kappa_q\in\mathbb Z$ is constant and $\sum_j h_j X^{(j)}=\sum_{q\in\mathcal Q}\kappa_q S_q$ is a deterministic constant independent of $\lambda$. No active clock exists; D1 cannot assert cancellation for such a row.
- Otherwise, let $q_0:=\min\mathcal Q_{\rm act}$ be the **smallest** radix with a nonconstant effective pattern $\tilde c_{q_0}$. Every $q<q_0$ has constant $\tilde c_q\equiv\kappa_q$ and contributes only the exact fixed translation $\tau_{<q_0}=\sum_{q<q_0}\kappa_q S_q\in\sum_q\mathbb Z S_q\subset F$. Write $X_q=\sum_{m\in\mathcal O}\tilde c_{q,\lambda(m)}a_{q,m}$ and $X_{q,t}=\sum_{m\le t}\tilde c_{q,\lambda(m)}a_{q,m}$ for $q\ge q_0$.

### 2.2 Exact faster-source tail bound in the $q_0$-clock (Paper proof)

Work in shell $r$ in the **$q_0$-clock**: $N\le x=n\log_{q_0} b<3N$, with $b^n=q_0^x=\beta N q_0^{\theta_n}q_0^{B_n}=\beta N q_0^{\theta_n}q_0^{l_n+2K_r}$.

**Lemma 2.1.** *For every $q\in\mathcal Q$ with $q>q_0$ and every retained start $n\in\mathcal R_r(q_0,b)$ (so $l_n\ge N$),*
~~~math
b^n\sum_{m>l_n,\;m\in\mathcal O}|a_{q,m}|
< T_q q_0^2\,q_0^{2K_r}\left(\frac{q_0}{q}\right)^{l_n}
\le T_q q_0^2\,q_0^{2K_r}\left(\frac{q_0}{q}\right)^{N}.
\tag{2.1}
~~~
*Moreover, $b^n\sum_{m>u_n}|a_{q_0,m}|<T_{q_0}q_0^2 q_0^{-K_r}$.*

*Proof.* By (1.1), $\beta\le1$, $q_0^{\theta_n}<q_0^2$, and $N/(l_n+1)<1$ (from $l_n\ge N$),
~~~math
b^n\sum_{m>l_n}|a_{q,m}|
\le \bigl(\beta N q_0^{\theta_n} q_0^{l_n+2K_r}\bigr)\cdot T_q\frac{q^{-l_n}}{l_n+1}
= T_q\beta q_0^{\theta_n}\frac{N}{l_n+1}\,q_0^{2K_r}\left(\frac{q_0}{q}\right)^{l_n}
< T_q q_0^2\,q_0^{2K_r}\left(\frac{q_0}{q}\right)^{l_n}.
~~~
Since $q>q_0$ implies $q_0/q<1$ and $l_n\ge N$, the second inequality follows. Because $q_0<q$, the constant $T_q q_0^2<T_q q^2$ depends only on $q$. For $q=q_0$ at $u_n=B_n+K_r>N$, replacing $l_n$ by $u_n$ gives $b^n q_0^{-u_n}/(u_n+1)=\beta q_0^{\theta_n}\frac{N}{u_n+1}q_0^{-K_r}<q_0^2 q_0^{-K_r}$. $\square$

Under $(\mathrm S_C)$, $q_0^{2K_r}\le\sqrt N$, while $(q_0/q)^N\le (q_0/(q_0+1))^N$ decays exponentially in $N$ (for $\{2,3,5\}$, $\max(q_0/q)=2/3$, giving $2^{2K_r}(2/3)^N\le\sqrt N(2/3)^N$). The Machin secondary term is already strictly absorbed into $|a_{5,m}|<16/(m5^m)$.

### 2.3 Truncation, conditional expectation, and joint restriction union bound

Fix $q_0\in\mathcal Q$, $b\ge2$, coefficient bound $\tilde H\ge1$, fixed translation $\tau\in\sum_{q<q_0}\mathbb Z S_q$ (more generally $\tau\in F$), integer vector-background character $\mathbf h_y\in\mathbb Z^L$ (with $y'=(y'_q)\in C_0^L$ from the $q_{\max}^{-4N}$ product net of size $e^{L H_r}$), and a **deterministic joint restriction** $(\bar c_q)_{q\ge q_0}\in([-\tilde H,\tilde H]^{w_r})^{|\mathcal Q_{\ge q_0}|}$ with witness disagreement $\bar c_{q_0,u}\ne\bar c_{q_0,v}$ (for late shells $r\ge r_0(u,v)$ where $w_r>\max(u,v)$ and $K_r\ge3$). Define
~~~math
Z_n^{\rm tr}:=e\Bigl(b^n\Bigl(\mathbf h_y\cdot y'+\tau+\sum_{q>q_0}X_{q,l_n}+X_{q_0,u_n}\Bigr)\Bigr),
\qquad
A_n:=\mathbb E\bigl[Z_n^{\rm tr}\bigm|\mathcal F_{l_n}\bigr].
~~~
Check all four ingredients:
1. *Same-index active labels.* Every $m\le u_n<3N$ has $\lambda(m)<w_r$, so $Z_n^{\rm tr}$ depends on $(\tilde c_q)_{q\ge q_0}$ solely through the joint restriction $(\bar c_q)_{q\ge q_0}$.
2. *Truncation and net error.* For actual $Z_n=e(b^n(\mathbf h_y\cdot y+\tau+\sum_{q\ge q_0}X_q))$, Lemma 2.1 and $b^n<q_0^{3N}\le q_{\max}^{3N}$ give
   ~~~math
   |Z_n-Z_n^{\rm tr}|
   \le 2\pi\Bigl(\|\mathbf h_y\|_1 q_{\max}^{-N}+\tilde H T_{q_0}q_0^2 q_0^{-K_r}+\sum_{q>q_0}\tilde H T_q q_0^2 q_0^{2K_r}(q_0/q)^N\Bigr)
   \longrightarrow 0
   ~~~
   uniformly in $\omega$, $y\in C_0^L$, and all patterns with $|\tilde c_q|\le\tilde H$.
3. *Conditional expectation.* Every $X_{q,l_n}$ ($q>q_0$) and $X_{q_0,l_n}$, as well as every block straddling $l_n$ (first index $\le l_n$), is **$\mathcal F_{l_n}$-measurable**. Therefore
   ~~~math
   e\Bigl(b^n\Bigl(\mathbf h_y\cdot y'+\tau+\sum_{q>q_0}X_{q,l_n}\Bigr)\Bigr)
   ~~~
   pulls straight outside $\mathbb E[\cdot\mid\mathcal F_{l_n}]$ as a known complex unit. The remaining blocks starting in $(l_n,u_n]$ are mutually independent and independent of $\mathcal F_{l_n}$, and contribute ONLY through source $q_0$. Every block other than $J_n$ has expectation of modulus $\le1$, while $J_n$ is a complete fresh block of $q_0$ with nonconstant $\bar c_{q_0}$. By the LS-29 §3 finite sampling lemma (picking modal value $c_*$ of $\bar c_{q_0}$ with multiplicity $f_*\ge w_r/(2\tilde H+1)$, choosing the least $i_*$ with $\bar c_{q_0,i_*}\ne c_*$, putting $d=\bar c_{q_0,i_*}-c_*\in[-2\tilde H,2\tilde H]\setminus\{0\}$, and averaging over exposures before Cauchy–Schwarz), at **every** $\omega$,
   ~~~math
   |A_n|\le\max_{1\le|d|\le2\tilde H}\bigl|M_n^{(q_0)}(d)\bigr|+\sqrt{\frac{2\tilde H+1}{w_r}}.
   \tag{2.2}
   ~~~
4. *Martingale concentration.* Put $V_n=Z_n^{\rm tr}-A_n$ ($|V_n|\le2$). Using integer stride $p=\lceil(3K_r+2)/\alpha_{q_0}\rceil$, we have $B_{n+p}-B_n\ge\alpha_{q_0} p-2\ge3K_r$, so $u_n\le l_{n+p}$ and $\mathcal F_{u_n}\subseteq\mathcal F_{l_{n+p}}$. By the tower property, each residue progression mod $p$ is a martingale difference sequence with at most $2N/(\alpha_{q_0}p)+1\le2N/(3K_r)+1\le N/K_r$ steps (for $3K_r\le N$), and $p\le(5+\alpha_{q_0})K_r/\alpha_{q_0}$. Applying Azuma–Hoeffding (**External input**: Zhao, MIT 18.226 Fall 2022, Thm 9.2.8, PDF p. 4, locator verified in Phase 81) to the 4 signed real/imaginary components at threshold $s=\varepsilon N/(\sqrt2 p)$ and union-bounding over $\le 2N/\alpha_{q_0}+1$ progression endpoints, $e^{L H_r}$ net points, and $(2\tilde H+1)^{|\mathcal Q_{\ge q_0}|w_r}$ **joint restrictions across all sources $q\ge q_0$** yields shell failure probability
   ~~~math
   \Pr(E_r)
   \le 4\Bigl(\frac{2N}{\alpha_{q_0}}+1\Bigr)\exp\Bigl(L H_r+|\mathcal Q_{\ge q_0}|w_r\ln(2\tilde H+1)-c_{q_0,b}\frac{\varepsilon^2 N}{K_r}\Bigr),
   \qquad
   c_{q_0,b}=\frac{\alpha_{q_0}^2}{16(5+\alpha_{q_0})^2}.
   \tag{2.3}
   ~~~
   Under $(\mathrm S_C)$, $K_r w_r=O(r^2)=o(N)$ and $K_r(L H_r+\ln N+1)=o(N)$, so $\sum_r\Pr(E_r)<\infty$.

Intersecting the Borel–Cantelli events over the countable tuples $(q_0, b, \tilde H, \tau\in F, \mathbf h_y\in\mathbb Z^L, \varepsilon\in\mathbb Q_{>0})$ gives one probability-one event $\Omega^*_{\rm lin}$. On $\Omega^*_{\rm lin}$, assuming $(\mathrm H_{C,\mathbb Z})$, every late shell prefix of $\sum Z_n$ is $o(N)$ uniformly on each stratum $(q_0, \tilde H, u, v)$, and summing geometric shells $\sum_{r\le R}3^r\le\frac32\alpha_{q_0} M$ yields $M^{-1}\sum_{n<M}Z_n\to0$.

### 2.4 Multidimensional Weyl criterion and verdicts on named D1 families

Applying the multidimensional Weyl criterion (**External input**: Kuipers and Niederreiter, *Uniform Distribution of Sequences*, Wiley 1974, Ch. 1 §6, Thm 6.2, Eq. (6.2), p. 48) on $\Omega^*_{\rm lin}$ under $(\mathrm H_{C,\mathbb Z})$ yields:
- **Every fixed-label triple** $(W_{2,i_2},W_{3,i_3},W_{5,i_5})$ (including $i_2=i_3=i_5$): for any $\mathbf h=(h_2,h_3,h_5)\ne0$, $q_0=\min\{q:h_q\ne0\}$ has nonconstant $\tilde c_{q_0}=h_{q_0}\mathbf 1_{\{i_{q_0}\}}$. **Jointly absolutely normal** in every integer base $b\ge2$ (and with any translation $(y_2,y_3,y_5)\in C_0^3$).
- **Every shared nonempty proper union** $(W_2(E_S),W_3(E_S),W_5(E_S))$, with $S\subsetneq\mathbb N$ chosen **after** $\lambda$: for any $\mathbf h\ne0$, $q_0=\min\{q:h_q\ne0\}$ has nonconstant $\tilde c_{q_0}=h_{q_0}\mathbf 1_S$ with witnesses $u\in S$, $v\notin S$. **Jointly absolutely normal** in every base $b\ge2$. Worked example $\mathbf h=(1,-1,1)$: $X_2-X_3+X_5$ runs on $q_0=2$, with $-X_{3,l_n}+X_{5,l_n}$ inside the exact $\mathcal F_{l_n}$-measurable phase and tail error $<(4\cdot1\cdot(2/3)^N+4\cdot4\cdot(2/5)^N)\cdot 2^{2K_r}\to0$.
- **Arbitrary separate bounded nonconstant patterns** $(c^{(2)},c^{(3)},c^{(5)})$ chosen after $\lambda$: same argument, **jointly absolutely normal** in every base $b\ge2$ (with any $(y_2,y_3,y_5)\in C_0^3$).

### 2.5 Comparison: single shared partition vs. independent partitions

With three **independent** partitions $(\lambda_2,\lambda_3,\lambda_5)$ on separate block laws (as in LS-42), one could condition on $(\lambda_3,\lambda_5)$ completely before evaluating $\lambda_2$, treating $X_3$ and $X_5$ as fixed deterministic backgrounds—which works for $(W_2(E_S),W_3(E_S),W_5(E_S))$ ONLY if $S$ is fixed before $(\lambda_3,\lambda_5)$, or if one enlarges the background net to cover the full image of $(X_3,X_5)$. On a **single shared partition** $\lambda$, the three series share every block permutation, so conditioning on the full path of $X_3$ would reveal all of $\lambda$ and destroy the randomness of $X_2$. The latest-active-window reduction succeeds precisely because for $q>q_0$, the **causal** history $X_{q,l_n}$ is already $\mathcal F_{l_n}$-measurable while the future tail $X_q-X_{q,l_n}$ is super-exponentially negligible at scale $b^n\asymp q_0^{l_n+2K_r}$, leaving $\pi_{J_n}$ fresh for $q_0$ without ever assuming independence across sources.

---

## 3. Multi-source nonlinear descent and rational images (D2)

### 3.1 Candidate affine space and affine coordinates

After observing $\lambda$, for each $q\in\mathcal Q$ choose $d_q\ge0$, integer bound $H\ge1$, and columns $v_i^{(q)}\in[-H,H]^{d_q}$ ($i\ge0$), giving $X^{(q)}=\sum_i v_i^{(q)}W_{q,i}\in\mathbb R^{d_q}$ and $X=(X^{(q)})_{q\in\mathcal Q}\in\mathbb R^d$ ($d=\sum_q d_q$). Set
~~~math
p^{(q)}:=S_q v_0^{(q)}\in F^{d_q},\qquad
V_q:=\mathrm{span}_{\mathbb R}\{v_i^{(q)}-v_0^{(q)}:i\ge0\}\subseteq\mathbb R^{d_q},\qquad
A_q:=p^{(q)}+V_q,\qquad
A:=\prod_{q\in\mathcal Q}A_q=p+\bigoplus_{q\in\mathcal Q}V_q.
~~~
Since $\sum_{i\ge0}W_{q,i}=S_q$, we always have $X\in A$. Let $k_q=\dim V_q$ and choose $k_q$ linearly independent integer column differences $v_{i_{q,\alpha}}^{(q)}-v_0^{(q)}$ ($1\le\alpha\le k_q$) as columns of $U_q\in\mathbb Z^{d_q\times k_q}$, with a rational left inverse $L_q\in\mathbb Q^{k_q\times d_q}$ ($L_q U_q=I_{k_q}$). Then $X^{(q)}=p^{(q)}+U_q t^{(q)}$ where $t^{(q)}=L_q(X^{(q)}-p^{(q)})\in\mathbb R^{k_q}$, and $t=(t^{(q)})_{q\in\mathcal Q}\in\mathbb R^k$ ($k=\sum_q k_q$). **Minimality of $A$ is not assumed here**; §3.3 proves that $t$ is algebraically independent over $F$, which rules out any extra polynomial (in particular, any extra affine) identity over $F$ despite the shared labels.

### 3.2 Multi-source regular-point theorem on $\mathcal Q_{\ge q_0}$

Fix $q_0\in\mathcal Q$ and consider a test function $f:\mathbb R^{d_{\ge q_0}}\to\mathbb R$ depending **only** on $X_{\ge q_0}=(X^{(q)})_{q\ge q_0}$ (all slower sources $q<q_0$ having been formally eliminated). Assume $f$ is $C^2$ on a neighborhood of the box $\mathcal B=\prod_{q\ge q_0}[-H T_q,H T_q]^{d_q}$ with $\|\nabla f\|_2\le G$ and $\|\nabla^2 f\|_{\rm op}\le J$ on $\mathcal B$. Put $D_q=H\sqrt{d_q}$.

In shell $r$ on the $q_0$-clock, define the shell head $R=(X_{N-1}^{(q)})_{q\ge q_0}$, the exact cut head $L_n=(X_{l_n}^{(q)})_{q\ge q_0}$, the mixed upper truncation $U_n=(X_{u_n}^{(q_0)},(X_{l_n}^{(q)})_{q>q_0})$, and the purely $q_0$-supported increment $Y_n=U_n-L_n=(Y_n^{(q_0)},0)$.
1. *Truncation error.* By the mean value theorem and Lemma 2.1,
   ~~~math
   b^n|f(X_{\ge q_0})-f(U_n)|
   \le G q_0^2\Bigl(D_{q_0}T_{q_0}q_0^{-K_r}+\sum_{q>q_0}D_q T_q\,q_0^{2K_r}\Bigl(\frac{q_0}{q}\Bigr)^N\Bigr)\longrightarrow 0.
   ~~~
2. *Frozen-slope Taylor error.* Put $g=\nabla_{q_0}f(R)$ ($\mathcal F_{N-1}$-measurable, fixed across shell $r$). For every $q\ge q_0$, (1.1) gives $\|X_{l_n}^{(q)}-X_{N-1}^{(q)}\|_2\le D_q T_q q\cdot q^{-N}/N\le D_q T_q q\cdot q_0^{-N}/N$ (since $q\ge q_0$ and $N\ge2$). Also $b^n\|Y_n^{(q_0)}\|_2\le D_{q_0}T_{q_0}q_0^2 q_0^{2K_r}$. Integrating along $L_n+t Y_n$ gives
   ~~~math
   b^n\bigl|f(U_n)-f(L_n)-g\cdot Y_n^{(q_0)}\bigr|
   \le J\bigl(\|L_n-R\|_2+\tfrac12\|Y_n\|_2\bigr)\,b^n\|Y_n\|_2
   \le J C_{\rm Tay}\,q_0^2\,\frac{q_0^{-N}q_0^{2K_r}}{N}\longrightarrow 0,
   \tag{3.1}
   ~~~
   where $C_{\rm Tay}=D_{q_0}T_{q_0}\bigl(\sum_{q\ge q_0}D_q T_q q+\frac12 D_{q_0}T_{q_0}\bigr)$. Crucially, $f(L_n)$ keeps the **exact** cut heads $X_{l_n}^{(q)}$ for all $q\ge q_0$ (see §4.4).
3. *Stratum separation and real-frequency sampling.* On any realized path satisfying the $q_0$-regularity premise $|\nabla_{q_0}f(X_{\ge q_0})\cdot(v_u^{(q_0)}-v_v^{(q_0)})|\ge\eta>0$, we have $\|X_{\ge q_0}-R\|_2=O(q_0^{-N}/N)$, so eventually $|g\cdot(v_u^{(q_0)}-v_v^{(q_0)})|\ge\eta/2$. Choosing a modal $q_0$-column $v_*$ among $(v_i^{(q_0)})_{0\le i<w_r}$ (multiplicity $f_*\ge w_r/(2H+1)^{d_{q_0}}$) and the first $i_*\in\{u,v\}$ with $|g\cdot(v_{i_*}^{(q_0)}-v_*)|\ge\eta/4$, the LS-31 §4 exposure and sampling lemma gives
   ~~~math
   |A_n|\le\max_{\xi\in\Xi_r}\bigl|M_n^{(q_0)}(\xi)\bigr|+\frac{(2H+1)^{d_{q_0}/2}}{\sqrt{w_r}}+O\Bigl(\frac{q_0^{-N}q_0^{2K_r}}{N}\Bigr),
   ~~~
   where $\Xi_r=\{h\,g\cdot a:a\in[-2H,2H]^{d_{q_0}}\cap\mathbb Z^{d_{q_0}},\;|g\cdot a|\ge\eta/4\}$ is a shell-frozen list of size $\le(4H+1)^{d_{q_0}}$ inside $[\delta,D_*]=[|h|\eta/4,2|h|D_{q_0}G]$. Under $(\mathrm H_{C,\mathbb R})$, $N^{-1}\sum_{n\in\mathcal R_r}|A_n|\to0$.
4. *Martingale concentration.* For $Z_n^{\rm tr}=e(hb^n(y'+f(U_n)))$ and $V_n=Z_n^{\rm tr}-A_n$, the exact same Azuma–Hoeffding argument of §2.3 applies over all $(2H+1)^{d_{\ge q_0}w_r}$ joint restrictions on $\mathcal Q_{\ge q_0}$ and $e^{H_r}$ net points of $C_0$, giving failure probability (2.3) with $L=1$ and $d_{\ge q_0}$ in place of $|\mathcal Q_{\ge q_0}|$.

Intersecting over all countable tuples $(q_0,(d_q)_{q\ge q_0},H,b,h,f\in\mathcal T_{F,\ge q_0},\varepsilon\in\mathbb Q_{>0})$ (where $\mathcal T_{F,\ge q_0}$ comprises all polynomials $P\in F[x_{\ge q_0}]$ and all pole-regularized rational functions $f_\rho=P\,g_\rho(Q)$ with $P,Q\in F[x_{\ge q_0}]$ and $\rho\in\mathbb Q_{>0}$, using the degree-$\le5$ Hermite $C^2$ splice $g_\rho$ of LS-31 §6.1) yields a single probability-one event $\Omega^*$.

### 3.3 Least-degree descent at zero and algebraic independence over $F$

**Proposition 3.1** (*Conditional on $(\mathrm H_{C,\mathbb R})$ + Azuma–Hoeffding*). *On $\Omega^*$, for every choice of columns $(v_i^{(q)})$, the affine coordinates $t=(t^{(q)})_{q\in\mathcal Q}\in\mathbb R^k$ are algebraically independent over $F$. In particular, $A=\prod_{q\in\mathcal Q}A_q$ is the minimal affine space over $F$ containing $X$.*

*Proof.* Suppose a nonzero polynomial $Q\in F[T^{(q)}:q\in\mathcal Q]$ vanishes at $t$, and choose $Q$ of **least total degree** $\deg(Q)\ge1$. Let
~~~math
q_0:=\min\bigl\{q\in\mathcal Q:Q\text{ formally depends on some variable }T_\alpha^{(q)}\bigr\}.
~~~
Then $Q\in F[(T^{(q)})_{q\ge q_0}]$ is **identically free** of all $q<q_0$. Because $\mathrm{char}(F)=0$ and some $T_\alpha^{(q_0)}$ appears with positive degree in $Q$, the formal partial derivative $\partial Q/\partial T_\alpha^{(q_0)}$ is a nonzero polynomial of strictly smaller total degree $\le\deg(Q)-1$. By minimality of $\deg(Q)$,
~~~math
\frac{\partial Q}{\partial T_\alpha^{(q_0)}}(t)\ne 0.
~~~
Lift $Q$ to $P_Q(x_{\ge q_0}):=Q\bigl((L_q(x^{(q)}-p^{(q)}))_{q\ge q_0}\bigr)\in F[x_{\ge q_0}]$ (using $S_q\in F$ and $L_q$ rational). By the chain rule and $L_{q_0}(v_{i_{q_0,\alpha}}^{(q_0)}-v_0^{(q_0)})=e_\alpha$,
~~~math
\nabla_{q_0}P_Q(X_{\ge q_0})\cdot\bigl(v_{i_{q_0,\alpha}}^{(q_0)}-v_0^{(q_0)}\bigr)=\frac{\partial Q}{\partial T_\alpha^{(q_0)}}(t)\ne 0.
~~~
Applying §3.2 on $\Omega^*$ to $P_Q$ in the $q_0$-clock with $y=0$, $b=2$, $h=1$, witnesses $(i_{q_0,\alpha},0)$, and a rational $\eta$ below $|\partial Q/\partial T_\alpha^{(q_0)}(t)|$ forces $M^{-1}\sum_{n<M}e(2^n P_Q(X_{\ge q_0}))\to0$. This contradicts $P_Q(X_{\ge q_0})=Q(t)=0$, whose Weyl mean is identically $1$. $\square$

Notice that $S_2,S_3,S_5$ enter only as fixed scalars in $F$ via $p^{(q)}=S_q v_0^{(q)}$; no algebraic independence of $\ln3,\ln2,\pi$ is ever used.

### 3.4 Polynomials, pole-safe rational images, and joint nonlinear tuples

- **Polynomials.** Let $P\in F[x]$ be nonconstant on $A$. Write $\tilde P(T)=P(p+UT)\in F[T]$ and let $q_0=\min\{q:\tilde P\text{ formally depends on }T^{(q)}\}$. Then $\tilde P\in F[(T^{(q)})_{q\ge q_0}]$ has some nonzero formal partial $\partial\tilde P/\partial T_\alpha^{(q_0)}\in F[(T^{(q)})_{q\ge q_0}]$, which is **nonzero at $t$** by Proposition 3.1. Lifting $\tilde P$ to $P_0(x_{\ge q_0})=\tilde P((L_q(x^{(q)}-p^{(q)}))_{q\ge q_0})\in F[x_{\ge q_0}]$ satisfies $P_0(X_{\ge q_0})=P(X)$ and passes §3.2 in the $q_0$-clock for every $y\in C_0$, $b\ge2$, $h\ne0$. Hence $y+P(X)$ is absolutely normal.
- **Rational functions (critical reduction step).** Let $f=P/Q$ over $F$ with $Q|_A\not\equiv0$ and $f|_A$ nonconstant. By Proposition 3.1, $Q(X)\ne0$. Write $\tilde P=P|_A$, $\tilde Q=Q|_A\in F[T]$, and **reduce $\tilde P/\tilde Q=\tilde P_0/\tilde Q_0$ to lowest terms in the UFD $F[T]$ first** ($\gcd(\tilde P_0,\tilde Q_0)=1$). Set
  ~~~math
  q_0:=\min\bigl\{q\in\mathcal Q:\tilde P_0\text{ or }\tilde Q_0\text{ formally depends on some }T_\alpha^{(q)}\bigr\}.
  ~~~
  Then $\tilde P_0,\tilde Q_0\in F[(T^{(q)})_{q\ge q_0}]$. Some $T_\alpha^{(q_0)}$ has nonzero formal quotient derivative $\tilde N:=(\partial_\alpha\tilde P_0)\tilde Q_0-\tilde P_0(\partial_\alpha\tilde Q_0)\ne0$: otherwise, working over $K=F(\text{other variables})$ where $\gcd(\tilde P_0,\tilde Q_0)=1$ by Gauss's lemma, $\tilde P_0'\tilde Q_0=\tilde P_0\tilde Q_0'$ forces $\tilde P_0\mid\tilde P_0'$ and $\tilde Q_0\mid\tilde Q_0'$ (since $\tilde P_0\ne0$ as $f|_A$ is nonconstant), hence $\tilde P_0'=\tilde Q_0'=0$ in characteristic $0$ for every $\alpha$, contradicting the choice of $q_0$. By Proposition 3.1, $\tilde Q_0(t)\ne0$ and $\tilde N(t)\ne0$. Lift $\tilde P_0,\tilde Q_0$ to $P_0,Q_0\in F[x_{\ge q_0}]$, choose rational $\rho\in(0,|Q_0(X_{\ge q_0})|)$, and apply §3.2 to the globally $C^2$ regularized test $f_\rho=P_0 g_\rho(Q_0)\in\mathcal T_{F,\ge q_0}$. On late shells $\|X_{\ge q_0}-U_n\|,\|X_{\ge q_0}-R\|=O(q_0^{-N}/N)$, so $f_\rho$ agrees with $P_0/Q_0$ near $X_{\ge q_0}$ with directional derivative $\tilde N(t)/\tilde Q_0(t)^2\ne0$. Hence $y+f(X)$ is absolutely normal for every $y\in C_0$.
- **Joint nonlinear/rational tuples and monomials.** For rational functions $f_1,\dots,f_m$ over $F$ with denominators nonzero on $A$ such that every nonzero $\mathbb Z$-combination $\sum_j h_j f_j$ is nonconstant on $A$, applying the scalar rational theorem at $y=0,h=1$ to each $\sum_j h_j f_j$ and invoking Kuipers–Niederreiter Thm 6.2 yields joint uniform distribution mod 1 of $(b^n f_1(X),\dots,b^n f_m(X))$ for every $b\ge2$. Distinct nonconstant monomials in the independent affine coordinates $t$ (e.g. $(X_2,X_3,X_5,X_2 X_3,X_2^2)$ for a shared proper union) satisfy this hypothesis automatically.

### 3.5 Deterministic/computable version and countable-family stretch

- *Deterministic/computable version ($C=\{0\}$).* Because every progression in shell $r$ starts at $l_{n_1}\ge N$, we have $\mathcal F_{N-1}\subseteq\mathcal F_{l_{n_1}}$, so the Azuma–Hoeffding shell bound (2.3) holds **conditional on every fixed past** $\mathcal F_{N-1}$. Thus an LS-39-style exhaustive shell search over the $(w_r!)^{Q_0}$ permutations using certified interval approximations of $a_{2,m},a_{3,m},a_{5,m}$ and $\ln3,\ln2,\pi$ can in principle select one computable partition satisfying D1 and D2 over $\mathbb Q(\ln3,\ln2,\pi)$, **conditional on C2's effective bounds**. Its bit complexity is super-exponential in $N$; polynomial bit complexity remains **Open** pending a fresh A+C compatibility analysis.
- *Countable family of distinct integer ratios.* Every finite test touches a finite subset $\mathcal Q_0\subset\mathcal Q$ (countably many such subsets). Replacing $q_{\max}^{2K_r}\le3^{r/2}$ by $K_r=o(r)$ diagonalized against the per-$q$ net entropies $H_{r,q}=o_q(N)$ (e.g. $K_r=\max(3,\lfloor r^{1/3}\rfloor)$ at $C=\{0\}$) supports countable intersection over all finite subsets $\mathcal Q_0$. Infinite linear combinations across infinitely many sources simultaneously are not covered.

---

## 4. Tests of all five named controls

Every control below was reconstructed directly from the mixed phase before any Package D draft existed; finite numerical figures were checked with exact integer/rational arithmetic and floating-point logs in a scratch script (finite checks certify finite numbers only).

### 4.1 Control 1 · A signed pair

We test three distinct manifestations of a signed pair.

1. *Paired signed Machin weights $a_{5,m}=(-1)^{(m-1)/2}(16/(m5^m)-4/(m239^m))$ coupled with $q=2,3$.*
   - **Faster role ($q_0\in\{2,3\}$):** All Machin pairs with $m\le l_n$ remain intact inside $X_{5,l_n}\in\mathcal F_{l_n}$. Dropping $-4/(m239^m)$ from the head $X_{5,l_n}$ is **fatal**: the $m=1$ term alone shifts the phase by $b^n\cdot 4/239\to\infty$. In the tail $m>l_n$, keeping the pair together gives $|a_{5,m}|=16(1-\rho_{5,m})/(m5^m)<16/(m5^m)$ (e.g. $\rho_{5,1}\approx5.23\times10^{-3}$, $\rho_{5,3}\approx2.29\times10^{-6}$), so $b^n\sum_{m>l_n}|a_{5,m}|<4q_0^2 q_0^{2K_r}(q_0/5)^N$ ($<16\cdot2^{2K_r}(2/5)^N$ for $q_0=2$, $<36\cdot3^{2K_r}(3/5)^N$ for $q_0=3$).
   - **Active role ($q_0=5$, e.g. character $(0,0,1)$):** On $N=3^r$ shells, $b^n a_{5,m}=(-1)^{B_n/2-1}(-1)^i\cdot 80\cdot 25^i(1-\rho_{5,m})\cdot(\beta_r(5)5^{\theta_n})/(m/N)$ for $m=B_n-(2i+1)\in J_n$. The factor $(-1)^{B_n/2-1}$ conjugates $p_{I_n}$ without changing $|p_{I_n}|$; $(-1)^i$ keeps positive (even $i$) and negative (odd $i$) frequencies disjoint and orthogonal; dropping $\rho_{5,m}$ inside $J_n$ costs $\le\frac{100\pi|\xi|}{119}5^{2K_r}(5/239)^N\to0$. Across $r=1,\dots,100$, exact rational evaluation confirms $\beta_r(5)\in[0.204277,0.993279]\subset(1/5,1]$ (minimum at $r=41,s=27$), showing why C2's mesh constants must be uniform down to $t_n>1/(3q)$.
2. *Signed mixed character $(1,-1)$ or $(1,-1,1)$ on a shared proper union $S$.* At each index $m$, the coupled weight is $\mathbf 1_S(\lambda(m))(a_{2,m}-a_{3,m}+a_{5,m})$. In the $q_0=2$ clock, $-X_{3,l_n}+X_{5,l_n}$ enters the exact $\mathcal F_{l_n}$-measurable unit phase with its signs preserved, while the tail of $-a_{3,m}+a_{5,m}$ for $m>l_n$ (including inside $J_n$ itself) is bounded by $4\cdot2^{2K_r}(2/3)^N+16\cdot2^{2K_r}(2/5)^N$ ($<10^{-315}$ even at $r=6,K=3$, and $<10^{-6.6\times10^{16}}$ at $r=36,K=6$).
3. *Adversarial negative control: same dominant ratio with alternating sign.* Take $a_m=2/(m3^m)$ and $a'_m=(-1)^{(m-1)/2}2/(m3^m)$ on the same $\lambda$ and shared union $S$. For $\mathbf h=(1,1)$, $a_m+a'_m=0$ identically on all $m\equiv3\pmod4$, so both sources share the same clock $q=3$ and the latest-active-window reduction cannot separate them. Distinct dominant ratios $q_1<\dots<q_L$ are mandatory.

### 4.2 Control 2 · A coefficient row eliminating the latest clock

1. *Zero leading entry:* $\mathbf h=(0,h_3,h_5)$ with $h_3\ne0$ on $(X_2,X_3,X_5)$. Here $\tilde c_2\equiv0$. Evaluating in the $q=2$ clock fails completely: $b^n(|X_3-X_{3,l_n}|+|X_5-X_{5,l_n}|)=O(2^{2K_r}(2/3)^N)\to0$, leaving $|A_n|=1-o(1)$ and zero cancellation. Switching to $q_0=\min\mathcal Q_{\rm act}=3$ puts $X_3$'s active block in $J_n$ while keeping $X_5$'s tail $O(3^{2K_r}(3/5)^N)\to0$.
2. *Nonzero entries on $q=2$ summing to a nonzero constant:* Take $(W_2(E_S),W_2(E_{\mathbb N\setminus S}),W_3(E_S))$ and $\mathbf h=(1,1,1)$. Although $h_1=h_2=1\ne0$, aggregation gives $\tilde c_2=\mathbf 1_S+\mathbf 1_{\mathbb N\setminus S}\equiv1$, so $W_2(E_S)+W_2(E_{\mathbb N\setminus S})=\ln3$ identically. The active clock drops to $q_0=3$ with exact deterministic translation $\tau=\ln3$. Even for $C=\{0\}$, the phase $e(b^n(\ln3+X_3))$ differs from $e(b^n X_3)$ in its martingale sum, so $\tau\in\sum_q\mathbb Z S_q\subset F$ **must** be enumerated in the countable intersection of §2.3 before drawing $\omega$.
3. *Exhaustive all-constant row:* For $(W_q(E_S),W_q(E_{\mathbb N\setminus S}))_{q\in\{2,3,5\}}$ and $\mathbf h=(\kappa_2,\kappa_2,\kappa_3,\kappa_3,\kappa_5,\kappa_5)\ne0$, every $\tilde c_q\equiv\kappa_q$ is constant, $\mathcal Q_{\rm act}=\varnothing$, and the sum is $\kappa_2\ln3+\kappa_3\ln2+\kappa_5\pi$. All non-equal rows pass D1; hence joint base-$b$ u.d. of the 6-tuple on $\Omega^*_{\rm lin}$ is equivalent to joint base-$b$ u.d. of $(\ln3,\ln2,\pi)$, which is Open.

### 4.3 Control 3 · A repeated source and counterexample to marginal-only reasoning

1. *Identical repeated coordinate (counterexample to marginal-only reasoning):* $(W_2(E_S),W_2(E_S))$ has both marginals absolutely normal on $\Omega^*_{\rm lin}$, yet lies on $x_1=x_2$ and fails the nonzero character $\mathbf h=(1,-1)$ (Weyl average $\equiv1$). Likewise $(W_2(E_S),W_2(E_{\mathbb N\setminus S}))$ has both marginals absolutely normal, yet $\mathbf h=(1,1)$ gives $\ln3$ (Open). Thus coordinatewise absolute normality does not imply joint normality.
2. *Repeated source with genuinely independent patterns:* $(W_{2,0},W_{2,1},W_{3,0})$ (or $(W_2(E_{S_1}),W_2(E_{S_2}),W_3(E_{S_3}))$ with nonempty disjoint $S_1,S_2$, $S_1\cup S_2\ne\mathbb N$). For every $\mathbf h=(h_1,h_2,h_3)\ne0$: if $(h_1,h_2)\ne(0,0)$, aggregation gives $\tilde c_2=h_1\mathbf 1_{S_1}+h_2\mathbf 1_{S_2}$, which is nonconstant (value $0$ outside $S_1\cup S_2$, nonzero on $S_1$ or $S_2$), so $q_0=2$ succeeds; if $(h_1,h_2)=(0,0)$, then $h_3\ne0$ and $q_0=3$ succeeds. Repeated sources are admissible precisely when $\mathbf h\mapsto(\tilde c_q)_{q\in\mathcal Q}$ produces no all-constant tuple for $\mathbf h\ne0$, i.e. $\dim V=\sum_q\dim V_q$ matches the coordinate count (no $\mathbf h\perp\bigoplus_q V_q$).
3. *Same-endpoint presentation caveat:* Rewriting one classical endpoint in two different series (e.g. $\ln2=\sum 1/(n2^n)=\sum_{\rm odd}2/(m3^m)$) never makes the endpoints independent; the exhaustive sums always satisfy $x_{\rm bin}-x_{\rm tern}=0$, and two copies of the same series $a_{3,m}$ share ratio $q=3$ and fail distinctness.

### 4.4 Control 4 · Earlier blocks containing other sources' active slots

In the $q_0=2$ clock on shell $r$ ($N=3^r$, $x=n\log_2 b\in[N,3N)$), the active windows of $q=3$ and $q=5$ for the **same** observation $n$ sit near $m_3\approx x\log_3 2\approx0.63093\,x$ and $m_5\approx x\log_5 2\approx0.43068\,x$. Whenever $x>N/\log_5 2\approx2.3219\,N$, **both** $m_3$ and $m_5$ lie strictly inside $[N,l_n)$—that is, inside **earlier full blocks of the very same shell $r$**!

Concrete finite audit at $b=2$ ($\alpha_2=1$, $n=x=\lfloor2.5N\rfloor$), testing both a miniature shell ($r=6$, $N=729$, $K=3$, $w=1$) and the **first** shell where $K=6,w=2$ satisfies the C2 schedule $5^{2K}\le\sqrt{3^r}$ ($r=36$, $N=3^{36}=150{,}094{,}635{,}296{,}999{,}121$, since $24\ln 5/\ln 3\approx35.16$):

| Quantity at $q_0=2, b=2, n=\lfloor2.5N\rfloor$ | Miniature $r=6, K=3, w=1$ | First $w=2$ admissible shell $r=36, K=6, w=2$ | Role in proof |
|---|---|---|---|
| $s_2$, $B_n$, $l_n$, $u_n$ | $9$, $1812$, $1806$, $1815$ ($l_n\ge N$, $u_n<E_6$) | $57$, $\approx2.5N-58$, $B_n-12$, $B_n+6$ (retained) | Valid $q_0=2$ window in shell $r$ |
| $q=3$ active center $m_3/N$ | $1.5769$ ($m_3\approx1149.6\in(N,l_n)$) | $1.5773\in(1,l_n/N)$ | Inside earlier blocks of shell $r$ |
| $q=5$ active center $m_5/N$ | $1.0764$ ($m_5\approx784.7\in(N,l_n)$) | $1.0767\in(1,l_n/N)$ | Inside earlier blocks of shell $r$ |
| $\log_{10}(b^n\sum_{m>l_n}|a_{3,m}|)$ | $\le -315.61$ | $\le -6.61\times10^{16}$ | Negligible faster tail (Lemma 2.1) |
| $\log_{10}(b^n\sum_{m>l_n}|a_{5,m}|)$ | $\le -715.67$ | $\le -1.49\times10^{17}$ | Negligible Machin tail (Lemma 2.1) |
| $\log_{10}(b^n|X_{3,l_n}-X_{3,N-1}|)$ | $\approx +197.79$ | $\approx +4.13\times10^{16}$ | **Blows up** if dropped from intercept |
| $\log_{10}(b^n\cdot\text{slope-freeze Taylor error from }X_3)$ | $\approx -347.80$ | $\approx -7.16\times10^{16}$ | **Negligible** in frozen slope (3.1) |

Four structural consequences verified by this control:
1. *Conditional expectation survives:* Even though $m_3,m_5$ lie in shell $r$, the gap $l_n-x\log_3 2\ge N(1-\log_3 2)-O(r)\approx0.369N-O(r)>0$ places every active block of $q=3,5$ strictly below $l_n$, hence inside $\mathcal F_{l_n}$.
2. *Martingale survives without independence:* The blocks around $m_3,m_5$ are random variables of shell $r$ (and were earlier $q_0=2$ active blocks for smaller $n'<n$ in the same shell!), so $Z_n^{\rm tr}$ is **not** independent of earlier shell-$r$ terms. Martingale centering relies only on $\mathcal F_{u_{n-p}}\subseteq\mathcal F_{l_n}$, which still holds identically.
3. *Joint restriction union bound is mandatory:* Those earlier shell-$r$ blocks carry labels up to $w_r-1$, so adaptive patterns on $q=3,5$ require union-bounding over all $(2H+1)^{d_{\ge q_0}w_r}$ joint restrictions (§2.3, §3.2).
4. *Exact intercept vs. frozen slope:* Replacing $L_n$ by $R$ in $f(L_n)$ fails catastrophically ($\sim 10^{+4.13\times10^{16}}$ at $r=36$), whereas freezing only the slope $g=\nabla_{q_0}f(R)$ works because the unscaled displacement $\|X_{l_n}^{(q)}-X_{N-1}^{(q)}\|_2\le O(q^{-N}/N)\ll q_0^{-N}/N$ multiplies only $b^n\|Y_n^{(q_0)}\|_2=O(q_0^{2K_r})$, yielding $\sim10^{-7.16\times10^{16}}$.

### 4.5 Control 5 · The nonlinear derivative at zero

1. *Formal absence vs. pointwise vanishing.* For $P(x_2,x_3)=x_2^2+x_3$:
   - If $v^{(2)}\equiv0$, then $A=\{0\}\times\mathbb R$, $P|_A(0,t_3)=t_3$ is **formally free** of $q=2$, so $q_0=3$ and $\partial_{t_3}(t_3)=1\ne0$ succeeds.
   - If $A=\mathbb R^2$ (e.g. mixed-sign nonconstant $c^{(2)}$ where $X_2$ could a priori vanish), then $P|_A=t_2^2+t_3$ formally depends on $q=2$, so $q_0=2$. Its partial $\partial_{t_2}P=2t_2$ vanishes at $t_2=0$.
2. *Failure of premature source switching.* Suppose one tried to switch active clock from $q=2$ to $q_0=5$ on $P(x_2,x_5)=x_2^2+x_5$ assuming $X_2=0$ (so $\partial_{x_2}P(0,X_5)=0$). In the $q_0=5$ clock at $b=5,x=n=2N$, since $X_2=0$ implies $X_{2,u_n}=-(X_2-X_{2,u_n})$, the truncation discrepancy scales like
   ~~~math
   b^n\bigl|P(X)-P(X_{u_n})\bigr|\approx 5^x (X_{2,u_n})^2\asymp 5^x \frac{4}{u_n^2\,4^{x-s_5+K}}\asymp\frac{4^{s_5-K+1}}{u_n^2}\left(\frac54\right)^x\longrightarrow\infty
   ~~~
   ($\approx10^{+135.57}$ at $r=6,K=3$ and $\approx10^{+2.91\times10^{16}}$ at $r=36,K=6$). Thus one can **never** drop a slower source merely because its derivative vanishes at a realized point; a slower source may be dropped only when it is formally absent on $A$.
3. *How descent at zero resolves this without circularity.* In Proposition 3.1, $X_2=0$ is itself a degree-$1$ polynomial relation $Q(t_2)=t_2=0$ over $F$, whose derivative $Q'(t_2)=1\ne0$ does not vanish at $0$; hence $X_2\ne0$ on $\Omega^*$. More generally, in a least-degree relation $Q(t)=0$ with first active source $q_0$, the nonzero formal partial $\partial_{T_\alpha^{(q_0)}}Q$ has strictly smaller degree and therefore cannot vanish at $t$—ruling out $Q(t)=0$ directly on the $q_0$-clock without ever changing active source. Once algebraic independence holds, every nonconstant polynomial $P|_A$ has a nonzero formal partial in its first active source $q_0$, which is automatically nonzero at $t$.
4. *Unreduced rational cancellation.* For $f(x_2,x_3)=(x_2 x_3)/x_2$ on $A=\mathbb R^2$, $\partial_{x_2}f\equiv0$ everywhere even though $x_2$ appears in both $P$ and $Q$. Reducing $\tilde P/\tilde Q=\tilde P_0/\tilde Q_0=x_3/1$ in $F[T]$ first removes $x_2$ formally and sets $q_0=3$ (§3.4).
5. *Early-shell zero head and non-uniformity.* For $P(x)=x^2$ and a late-born singleton $c=\mathbf 1_{\{L\}}$, the shell head satisfies $R=X_{N-1}=0$ (hence $\nabla P(R)=0$) on all shells before label $L$'s birth. This does not break pointwise convergence: late shells $r\ge r_1(\omega,L,\eta)$ have $|2R|\ge|2X|-O(q_0^{-N}/N)\ge\eta/2>0$, and the finitely many early shells contribute $O(1)/M\to0$. However, the onset $r_1$ depends on $L$ and $\eta$, confirming that uniformity holds only inside fixed separated strata $(d,H,u,v,\eta,\rho)$.

---

## 5. Open premises and verification checklist for Package C/D integration

1. **First unproved estimate (Open premise from C2):** $(\mathrm H_{C,\mathbb R})$ (and $(\mathrm H_{C,\mathbb Z})$ for linear D1) on the common $N=3^r$ odd shells for $q\in\{2,3,5\}$ (including paired Machin $q=5$) with $\beta_r(q)=q^{\lfloor\log_q N\rfloor}/N\in(1/q,1]$.
   - *Independent feasibility check of C2's mesh:* On $v\in[1,3]$, $T_z(v)=\beta q^{\theta(v)}/v\in(1/(3q),q^2)$ has at most $|A'|+1$ interior resets (interval length $2$), $T_z'=T_z g_0$ with $g_0=A'\ln q-1/v$, $g_0'=1/v^2\ge1/9$. For $|A'|\ge4$, $|g_0|\ge|A'|/4$ and $|T_z'|\ge|A'|/(12q)$ across $\le2|A'|$ pieces; for $|A'|<4$, the stationary set $\{|g_0|<K^{-1/2}\}$ has length $\le18K^{-1/2}$ and outside it $|T_z'|\ge K^{-1/2}/(3q)$ across $\le12$ pieces. Together with $\beta\le1$ in the total variation bound and $q^{2K_r}\le\sqrt N$, this gives $O_{q,b,\delta,D_*}(K_r^{-1/8})\to0$ uniformly in $\beta_r(q)\in(1/q,1]$—matching C2's specification, pending full formalization and audit in Package C.
2. **External inputs:**
   - Azuma–Hoeffding one-sided real tail: Zhao, MIT 18.226 (Fall 2022), Lectures 18–23, Thm 9.2.8, PDF p. 4 (locator verified in Phase 81).
   - Multidimensional Weyl criterion: Kuipers and Niederreiter, *Uniform Distribution of Sequences*, Wiley 1974, Ch. 1 §6, Thm 6.2, Eq. (6.2), p. 48 (locator verified in Phase 81).
3. **Checklist when auditing Package D against this independent reconstruction:**
   - Verify exact alignment of C's shell parity ($N=3^r$ odd), retention rule ($l_n\ge N$, $u_n<E_r$), schedule $(\mathrm S_C)$ ($q_{\max}^{2K_r}\le\sqrt N$), and net radius ($q_{\max}^{-4N}$) with D.
   - Verify that D1 enumerates constant endpoint translations $\tau\in\sum_q\mathbb Z S_q\subset F$ before the countable intersection and union-bounds over **all** active columns across $q\ge q_0$, not just $q_0$.
   - Verify that D2 selects $q_0$ by **formal** dependence on $A$ (never by pointwise derivative nonvanishing), reduces rational functions $\tilde P/\tilde Q$ to lowest terms in $F[T]$ before choosing $q_0$, retains the exact cut head $L_n$ in the intercept, and imports $(\mathrm H_{C,\mathbb R})$ (not merely integer-frequency $(\mathrm H_{C,\mathbb Z})$).
   - Verify that no claim assumes algebraic independence of $(\ln3,\ln2,\pi)$, alters any benchmark status, or asserts polynomial bit complexity for a deterministic common partition without a dedicated A+C proof.
