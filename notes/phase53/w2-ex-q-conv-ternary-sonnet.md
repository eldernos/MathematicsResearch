# Phase 53 W2-Ex-Q — Convolution tail rates, finite bases, and the ternary Gray-copy bridge

**Lane:** `W2-Ex-Q` (Sonnet 5.5). **Base revision:** `fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8`. **Owned files:** this note and [`scripts/phase53_w2_ex_q_sonnet.py`](../../scripts/phase53_w2_ex_q_sonnet.py). No Lean file, registry entry, README, benchmark status or Hail run was touched; nothing was committed.

Evidence labels follow `AGENTS.md`: `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. No benchmark status changes. The reasoning below is self-review. Self-review and cross-model review are not independent human peer review.

## 0. Received inputs, common setup, results, first failed inferences

**Received.**

- [W1-Q](w1-q-sqrt2-phi-sol.md) (Paper proof): for every genuine binary support with $S(N)\sim c\sqrt N$ ($c=\sqrt{8/\pi}$) and $\sum_{j\le N}|r_j-2|=o(N)$, the pair-count inequality (2), the center inequality (3), the pair cap (4), the vector bound (5) with $M_*=\tfrac8\pi(9-6\sqrt2)<2$, and the tail divergence (7). Its ternary part is the norm ceiling for signed copies at cuts $n,n+p$.
- [Phase 52 W1-Q1](../phase52/w1-q1-quadratic-rigidity-sol.md) §3: under $S(N)\sim c\sqrt N$ alone the normalized squared error has limsup at least $2$ (radial Fourier argument, infinite supports only).
- [Phase 52 W2-Ex-Q](../phase52/w2-ex-q-sectors-degree-d-sol.md) §§3, 5: the finite-basis transfer $\limsup n_2(k)/k^2<1000/2297$, and the observation that every bounded test function sees $r_j-2$ only through $\sum|r_j-2|$.
- [Phase 52 W1-T](../phase52/w1-t-ternary-phi-opus.md): Theorem G (Gray letters $g_{n+1}=\lfloor6\|3^nx\|\rfloor$), Theorem Z, Corollary C, Theorem S, Proposition A.

**Common setup.** Both lanes live on the same two constants, `BC-01` ($\sqrt2$) and `BC-04` ($\varphi$). The binary strand uses the columns $r_s$ of the bits $a_i$ of $\alpha$ or its complement. The ternary strand uses the balanced digits $t_j$ and Gray letters $g_j$ of $\alpha$ at the same position index $j$. There is no arithmetic link between a binary column and a ternary position other than $\alpha$. The exchange is therefore structural: in both strands a finite combinatorial inequality on the true object (fibers $F_s$ for convolutions, signed copies for digit words) is fed into an integer-norm or Diophantine input.

**Main results (all `Paper proof` unless labelled).**

- **B1** (Abel rigidity). For a genuine $E\subset\mathbb N_{\ge1}$, $\sum_{j\le N}|r_j-2|=o(N)$ alone forces $S(N)\sim c\sqrt N$. The counting hypothesis in W1-Q and Phase 52 is redundant.
- **B2** (quantitative tail exchange). The W1-Q divergence (7) has the explicit rate $\ge c_0\,\eta^{-a/2}$ for every $a<\tfrac12$ along a subsequence, with $\eta=\Lambda(2N)/N$. Consequently $\Lambda(N):=\sum_{j\le N}|r_j-2|\ge c_aN^{(1+a)/(2+a)}$ infinitely often, hence $\gg N^{4/7}$ (and $N^{3/5-\delta}$ for every $\delta>0$), strictly above the parity bound $\sqrt N$. It is compatible with $o(N)$.
- **B3** (finite 2-bases). Rigidity, and (after removing $0$ at cost $O(\sqrt n)$) the difference/center inequalities and upper vector bound transfer to finite sets. The squared-tail Fourier transfer does not. The first failed inference is explicit (§1.4).
- **T1** (Gray bridge, one-way). Agreement of Gray windows at two cuts implies a signed balanced digit copy $t_{j+p}=\sigma t_j$ (the converse fails on finite windows because the last nonzero Gray letter reads the next nonzero digit outside the window). Hence the norm ceilings of W1-Q extend from identical/complementary ordinary digits to Gray words.
- **T2** (ceilings). Liouville ceiling $L\le n+p+1$ for both signs, for $\varphi$ and $\sqrt2$. W1-Q's ceilings for $\sigma=-1$. Both are `Paper proof` and checked on $6719$ and $6591$ true copies.
- **T3** (Subspace, uniform in $p$). **External input.** For every algebraic irrational $x$ and $\delta>0$ only finitely many $(n,p,\sigma)$ have signed copies of length $\ge\delta(n+p)$ (including fixed $p$ via the 2D Subspace Theorem / Ridout for both signs).
- **T4** (triple). The $(\varphi,\varphi+\tfrac12)$ coupling gives a common sign choice $\sigma$ on equal Gray windows, and the shared denominator $q=3^n(3^p-\sigma)$ is even so $\|q(\varphi+\tfrac12)\|=\|q\varphi\|$ and $\|q\sqrt5\|=\|2q\varphi\|\le2\|q\varphi\|$ (while balanced copies need not transfer to $\sqrt5$): the triple adds **no** independent approximation constraint.
- **T5** (genericity, sharp barrier). Almost every alternating-sign model satisfies $\mathrm{LCE}(n,n+p)<3\operatorname{bitlength}(n+p)$ for all but finitely many $(n,p)$ (passing every eventual sublinear repeat-length test such as T3). The first false inference for aperiodic alternating models is "alternation $\Rightarrow$ infinitely many repeats of length growing faster than $\log(n+p)$".

**Two sharp boundary findings.** (i) At the designated cuts $n=64,1280,21504$, differencing W1-Q's model drops one digit locally ($2n-1=n+p-1$), yet the Gray bridge **does** exclude W1-Q's model via shifted cuts (e.g. $(n,p)=(62,64)$ gives Gray and complementary balanced length $129>125$, as found in cross-provider review `R2-Ex-Q-Astra`; moreover, alternating signs tighten Lemma 2.1 to $|u|<3^{-(L+1)}$ even at the designated cuts). (ii) Theorem Z adds nothing to signed-copy ceilings beyond zero-run bookkeeping in the regime $k\ge4p+1$ (§2.5).

## 1. Binary exchange

Notation as in W1-Q §3: $E\subset[1,\infty)$ genuine, $S(x)=|E\cap[1,x]|$, ordered $r_s$, $A=E\cap[1,N]$, $D_N=\max_{h\ge1}\#\{i:i,i+h\in A\}$, $\Lambda(N)=\sum_{j\le N}|r_j-2|$, $\kappa=(2-\sqrt2)c$. Inequalities (2)–(4) of W1-Q are used as stated there.

### 1.1 Abel rigidity of $L^1$-near-2 supports

**Theorem B1 (Paper proof).** If $\Lambda(N)=o(N)$ then $S(N)=(c+o(1))\sqrt N$ with $c=\sqrt{8/\pi}$, and $(2N)^{-1/2}\sum_{i\in E,i\le N}\delta_{i/N}\to dt/\sqrt{\pi t}$ on $[0,1)$.

*Proof.* Pairs from $E\cap[1,N/2]$ have sums at most $N$, so $S(N/2)^2\le\sum_{j\le N}r_j\le2N+\Lambda(N)$. Thus $S(x)=O(\sqrt x)$ and $\mu_N=(2N)^{-1/2}\sum_{i\le N}\delta_{i/N}$ has bounded mass and subsequential weak limits $\mu$ on $[0,1]$. The measure $\mu_N*\mu_N$ equals $\tau_N+\tau_N'$, where $\tau_N=(2N)^{-1}\sum_{j\le N}r_j\delta_{j/N}$ comes from all pair sums $\le N$ and $\tau_N'$ lives on $(1,2]$. Comparing $\tau_N$ in total variation to the uniform grid measure $N^{-1}\sum_{j=1}^N\delta_{j/N}$ gives variation error at most $\Lambda(N)/(2N)\to0$, and the grid measure converges weakly to $dt$ on $[0,1]$ by Riemann sums; testing against continuous functions supported inside $[0,1)$ eliminates $\tau_N'$ and gives $(\mu*\mu)|_{[0,1)}=dt$. Let $\mu_1=\mu|_{[0,1)}$ and $a=dt/\sqrt{\pi t}$ on $[0,1)$ (extended by zero), so $a*a=dt$ on $[0,1)$ by the beta integral. Setting $U=\mu_1-a$ and $V=\mu_1+a$, we have $U*V=0$ on $[0,1)$ and $\inf\operatorname{supp}V=0$ by positivity. By Titchmarsh's convolution support theorem (**External input**, e.g. Hörmander Theorem 4.2), if $U\ne0$ then $\inf\operatorname{supp}U\ge1$, impossible for a measure supported in $[0,1)$; hence $\mu_1=a$ identically on $[0,1)$ (any atom at $1$ is invisible). Distribution functions converge at every $t\in(0,1)$ to $2\sqrt{t/\pi}$. Given $M$, apply this with $N=\lceil2M\rceil$ and $t=1/2$: $S(M)/\sqrt{2N}\to2\sqrt{1/(2\pi)}$ gives $S(M)\sim\sqrt{8/\pi}\sqrt M$. $\square$

Hence the saturation hypotheses of Phase 52 collapse to the single condition $\Lambda(N)=o(N)$, and every genuine support with this property has the Abel profile at every scale $t<1$. This was not stated in W1-Q, whose hypothesis lists both asymptotics.

### 1.2 What the tail looks like, and a rate

**Lemma M (Paper proof).** Let $S=S(N)>0$, $D=D_N$, and $C_m=\#\{s\le N:r_s\ge m\}$. For every integer $1\le M\le C_m$, $Mm\le S+\binom M2D$. Consequently, if $4m^2>9SD$ then $C_m<3S/m$.

*Proof.* The fibers $F_s=\{i\in E:s-i\in E\}\subset A$ have $|F_s|=r_s$, and $F_s\cap F_t$ injects into $\{i:i,i+(t-s)\in A\}$ (W1-Q (3)). Bonferroni gives $\sum|F_{s_i}|\le|\bigcup F_{s_i}|+\sum_{i<j}|F_{s_i}\cap F_{s_j}|$. For the consequence, put $M_0=\lceil3S/m\rceil$. If $C_m\ge M_0$ then $m\le S/M_0+(M_0-1)D/2\le m/3+3SD/(2m)$, i.e. $4m^2\le9SD$. $\square$

With $\rho_N=D_N/\sqrt N$, W1-Q (2) gives $D_N\le1+\sqrt{3\Lambda(2N)}$, hence $\rho_N\le2\sqrt{3\Lambda(2N)/N}$ for large $N$ (because $\Lambda(2N)\ge S(N)\gg\sqrt N$). Under $\Lambda=o(N)$, $\rho_N\to0$.

**Theorem B2 (Paper proof; uses Phase 52 W1-Q1 §3 as input).** Let $E$ be genuine with $\Lambda(N)=o(N)$, let $K\ge2$, and let $a\in(0,\tfrac12)$. Put $\varepsilon_N=\rho_N^{\,a}$ and $\delta_1=(2-M_*)/2>0$. There are infinitely many $N$ such that
$$
\sum_{\substack{s\le N\\K<r_s<\varepsilon_N\sqrt N}}(r_s-2)^2\ \ge\ \delta_1N,
\qquad
\frac1{\sqrt N}\sum_{\substack{s\le N\\r_s>K}}(r_s-2)\ \ge\ \frac{\delta_1}{\varepsilon_N}\ \ge\ c_a\Big(\frac N{\Lambda(2N)}\Big)^{a/2},
$$
and for every such $N$, $\Lambda(2N)\ge c_a'N^{(1+a)/(2+a)}$, where $c_a,c_a'>0$ depend on $a$ only. In particular $\Lambda(N)\ge N^{4/7}$ for infinitely many $N$ (take $a=1/3$) and $\Lambda(N)\ge N^{3/5-\delta}$ infinitely often for each $\delta>0$.

*Proof.* By B1, $S(s)=c\sqrt s(1+o(1))$ at every scale. By Phase 52 W1-Q1 §3 (limsup at least $2$ for the normalized squared error under $S\sim c\sqrt N$) and $(r-2)^2\le\max(2,R-2)|r-2|$ for $r\le R$, the truncated sums $N^{-1}\sum_{r_s>K}(r_s-2)^2$ have limsup at least $2$. Choose $N$ along that subsequence with value $\ge2-\gamma$.

Columns with $r_s\ge m:=\varepsilon_N\sqrt N$: since $4m^2=4\rho_N^{2a}N>9c\rho_N\,N(1+o(1))$ when $\rho_N$ is small ($2a<1$), Lemma M gives $C_m<3S/m\le4c/\varepsilon_N$. Apply the inequality of Lemma M to all of them: their scaled multiplicities $x_i=r_{s_i}/\sqrt N$ satisfy
$$
\sum x_i\le c(1+o(1))+O(\rho_N/\varepsilon_N^2)=c+o(1),
$$
because $\rho_N/\varepsilon_N^2=\rho_N^{1-2a}\to0$. By the pair cap (4), $\max x_i\le\kappa+o(1)$. The vector bound of W1-Q (5) (sum $\le c+\theta$, maximum $\le\kappa+\theta$, $\kappa>c/2$, extremal value $M_*$, continuous in $\theta$) gives $\sum_{r_s\ge m}(r_s-2)^2\le\sum r_s^2\le(M_*+o(1))N$. Subtracting from $(2-\gamma)N$ yields the first display with $\delta_1$. On those columns $(r_s-2)^2\le\varepsilon_N\sqrt N(r_s-2)$, which gives the second display, and $\rho_N^{-a}\ge(2\sqrt3)^{-a}(N/\Lambda(2N))^{a/2}$ gives the third.

Finally $\Lambda(2N)\ge\sum_{s\le N}|r_s-2|\ge\delta_1\sqrt N/\varepsilon_N\ge c\sqrt N(N/\Lambda(2N))^{a/2}$, so $\Lambda(2N)^{1+a/2}\ge c\,N^{(1+a)/2}$. For $a=1/3$ the exponent is $4/7$, and as $a\uparrow\tfrac12$ it tends to $3/5$. $\square$

**Reading of B2.**

- *Answer to the divergence-rate question.* The W1-Q divergence (7) has an explicit rate in terms of the defect: if $\Lambda(2N)\le N^{1-\theta}$ at a good $N$, the normalized tail is at least $N^{a\theta/2}$, i.e. the absolute high-multiplicity tail is $\gg N^{1/2+a\theta/2}$, up to $N^{1/2+\theta/4-}$. No explicit rate in $N$ alone is obtainable, because the good $N$ come from a limsup and $\Lambda=o(N)$ has no modulus.
- *Conflict with $o(N)$.* The tail is at most $\Lambda$, so $1/2+a\theta/2\le1-\theta$ asymptotically on good cuts, i.e. $\theta\le1/(2+a)$ (where $1/(2+a)>2/5$ for $a<1/2$, tending down to $2/5$ as $a\uparrow1/2$). The rate and the $o(N)$ hypothesis conflict only if $\Lambda$ could be shown to be $\le N^{3/5-\delta}$ along the good $N$. Nothing in W1-Q, Phase 52, or the sector duals gives such a bound. The window $N^{3/5-}\ll\Lambda\ll N$ is open (this is a limsup-exponent restriction, not an all-cut two-sided asymptotic).
- *What the duals see.* A bounded test function (Fourier, sector or quadratic projection) detects $r_j-2$ only through $\Lambda(N)/N$ (Phase 52 §5, (5)). B2 says a genuine saturated support has defect limsup exponent at least $3/5$, so any convolution-dual approach trying to contradict B2 via an upper bound on $\Lambda$ would need a **power-saving rate** $\Lambda(N)\le N^{3/5-\delta}$ along good cuts, not merely $o(N)$.
- *Shape.* Under $\Lambda=o(N)$: the scaled measures tend to the Abel measure on $[0,1)$ (B1); at moving threshold $\varepsilon_N\sqrt N$, at most $4c/\varepsilon_N=O(\rho_N^{-a})$ columns satisfy $r_s\ge\varepsilon_N\sqrt N$ (and $O_\varepsilon(1)$ columns exceed any fixed multiple $\varepsilon\sqrt N$), carrying together at most $(M_*+o(1))N<2N$ of the squared error; along the good cuts, the remaining $\ge(2-M_*)N/2$ of squared error lies on columns of multiplicity tending to infinity but $<\varepsilon_N\sqrt N$.

**Existence.** Whether a genuine $E$ with $S\sim c\sqrt N$, $\Lambda=o(N)$ exists is **Open**. B1 and B2 are necessary conditions only. In particular the strict binary inequality for `BC-01`, `BC-04` is not obtained.

### 1.3 Finite sets and the additive-basis transfer

**Theorem B3 (Paper proof).** Let $A_n\subset[0,n]$ be finite with $|A_n|=O(\sqrt n)$ and $\sum_{j\le n}|r_j-2|=o(n)$ (ordered counts of $A_n+A_n$, with $0\in A_n$ allowed). Then $|A_n\cap[1,tn]|\sim c\sqrt{tn}$ for each fixed $t\in(0,1)$ (uniformly on compact interior scales including the left endpoint). Furthermore, after deleting $0$ to form $A_n^+=A_n\cap[1,n]$ (which changes positive-index counts by $2\,\mathbf 1_{s\in A_n^+}$ at total defect cost $O(\sqrt n)$), inequalities (2), (3), (4), Lemma M, and the upper vector bound hold for $A_n^+$ at $N=\lfloor n/2\rfloor$ with $S=|A_n^+\cap[1,N]|$ (retaining $0\in A_n$ would break (3)–(4) verbatim, e.g. $A=\{0,s\}$ has $r_s=2$ while the right side of (4) is $1$).

*Proof.* The proof of B1 applies because every pair sum $\le n$ uses elements $\le n$, so all of $\tau_n$ is controlled. Deleting $0$ puts $A_n^+\subset\mathbb N_{\ge1}$, and the finite inequalities use only sums $\le2N\le n$. $\square$

So every sequence of finite near-unique-representation sets, in particular every sequence of near-extremal additive 2-bases with representation excess $o(n)$, is Abel-rigid on $[0,n)$ and (after deleting $0$) has the same multiplicity structure as in §1.2 at scale $\lfloor n/2\rfloor$.

### 1.4 The first failed inference for finite bases

Phase 52 §3 obtains the squared-tail limsup $\ge2$ from $\|F^2\|_1=\|F\|_2^2=F(t^2)$ and $F(s)\sim\sqrt2(1-s)^{-1/2}$ for the **infinite** series $F$. For a finite $A_n$ the polynomial $F^2$ also has coefficients $r_j$ for $n<j\le2n$, where the hypothesis says nothing, and where the interior Abel profile already places pair mass of order $n$ (at least the excess $4/\pi-1$ in the normalized limit, plus any possible atom at $1$). The reverse triangle step $\|H\|_1\ge\|F^2\|_1-\|2z/(1-z)\|_1-\|R\|_1$ with $R=\sum_{j>n}r_jz^j$ fails to close because the available bound $\|R\|_1\le\|R\|_2\ll n^{3/4}$ (nonnegative coefficients, sum of order $n$, maximum of order $\sqrt n$) exceeds $S(n)\asymp\sqrt n$. Hence squared error can be hidden beyond $n$, B2's squared-tail input is unavailable, and **no lower bound above the elementary parity bound $\Lambda(n)\ge|A_n\cap[1,n/2]|\gg\sqrt n$ follows from this Fourier transfer** for finite near-extremal bases (no counterexample to a finite power bound is constructed here). The extremal basis problem (Phase 52 §§1–3, $\beta_2>2297/2000$) is unaffected, and `BC` statuses are unchanged. A finite-basis version of B2 would need either $\|R\|_1=o(\sqrt n)$ or a squared-tail lower bound on $[0,n]$ proved by other means. Both are **Open**.

**Finite certificate.** The verifier checks (2), (3), (4) and the contrapositive of Lemma M on seven deterministic supports ($N=1500$: two pseudo-random $c/(2\sqrt x)$-density sets, split bits, a two-scale set, the $\lceil355j^2/904\rceil$ schedule, squares, an interval): $7$ instances of (2), $420$ of (3), $10493$ of (4), $216$ multiplicity levels of Lemma M of which $156$ have the hypothesis of the contrapositive active. It also checks $M_*<8/5$ and the exponent table $(4/7,7/12,29/49)$ for $a=(1/3,2/5,9/20)$ against the balance identity $\tfrac12+\tfrac{a\theta}2=1-\theta\Leftrightarrow\theta=\tfrac1{2+a}$. These are finite checks of the inequalities. B1–B3 are paper arguments.

## 2. Ternary exchange

For $x$ irrational put $r_n=3^nx-\operatorname{round}(3^nx)\in(-\tfrac12,\tfrac12)$ and let $t_j\in\{-1,0,1\}$ be its balanced digits: $r_n=\sum_{j>n}t_j3^{n-j}$, admissible so tails are strictly inside $(-\tfrac12,\tfrac12)$. A **signed copy of length $L$ at $(n,p,\sigma)$**, $\sigma=\pm1$, means $t_{j+p}=\sigma t_j$ for $n<j\le n+L$. (Here $\sigma=-1$ is the complementary copy of W1-Q and $\sigma=+1$ is the identical copy of W1-T.) Put $q=3^n(3^p-\sigma)$ and $a=\operatorname{round}(3^{n+p}x)-\sigma\operatorname{round}(3^nx)$, so $u=qx-a=r_{n+p}-\sigma r_n$.

**Lemma 2.1 (Paper proof).** A signed copy of length $L$ gives $|u|<3^{-L}$. *Proof.* $u=\sum_{j>n+L}(t_{j+p}-\sigma t_j)3^{n-j}$ and each coefficient has absolute value $\le2$, so $|u|\le\sum_{k>L}2\cdot3^{-k}=3^{-L}$, with strictness because digit tails are admissible. $\square$

### 2.1 The Gray bridge

**Theorem T1 (Paper proof; Finite certificate).** Let $g_j=\lfloor6\|3^{j-1}x\|\rfloor$ be the Gray letters of Theorem G. Suppose $g_{j}=g_{j+p}$ for $n<j\le n+L$. Then there is $\sigma\in\{\pm1\}$ with $t_{j+p}=\sigma t_j$ for $n<j\le n+L$.

*Proof.* By Theorem G, $g_j=0$ iff $t_j=0$; otherwise $g_j=2$ iff the next nonzero digit equals $t_j$ and $g_j=1$ iff it is opposite. So the zero patterns of the two windows agree. Let $j_1<\dots<j_k$ be the nonzero positions in the first window. For $i<k$ the letter $g_{j_i}$ determines the sign ratio $t_{j_{i+1}}/t_{j_i}$, and the same letters sit at $j_i+p$. Hence all ratios agree, and $t_{j_i+p}/t_{j_i}$ is constant $=\sigma$. If the window has no nonzero digit take $\sigma=1$. $\square$

No alternation hypothesis is used: the Gray word of $x$ together with one sign encodes all balanced digits. Letters of $x+\tfrac12$ are $2-g$ (§2.4), and an alternating tail is the case $g\in\{0,1\}$ (Corollary C of W1-T).

**Finite certificate.** For $\varphi$ and $\sqrt2$ the verifier computes the exact nearest integers $\operatorname{round}(3^j x)$, $j\le780$, from integer square roots, re-certifies $g_{n+1}=\lfloor6\|3^nx\|\rfloor$ directly at $n\le300$ with $80$ guard digits, and enumerates all $179690$ pairs $(n,p)$, $1\le n\le340$, $p\le700-n-1$. It finds $6719$ pairs with $L\ge3$ for $\varphi$ and $6591$ for $\sqrt2$ and checks the signed copy in each case.

### 2.2 Ceilings

**Theorem T2 (Paper proof; Finite certificate).** Let $x\in\{\varphi,\sqrt2\}$, with $P(X)=X^2+BX+C$, $(B,C)=(-1,-1)$ resp. $(0,-2)$. A Gray window of length $L$ at cuts $n$, $n+p$ ($p\ge1$) satisfies

1. $L\le n+p+1$ for both $\sigma$ (Liouville). Indeed $Q=a^2+Baq+Cq^2\ne0$ is an integer with $Q=-Dqu+u^2$, $D<3$, so $3^L\le|Q|3^L\le Dq+1$.
2. If $\sigma=-1$: $L\le n+p-1$ for $\varphi$, with $L\le n+p-2$ for odd $p\ge3$; and $L\le n+p-1$ for $\sqrt2$ whenever $n+p+2\le3^{n-1}$ (W1-Q §2; its proofs use only $|u|<3^{-L}$ with $q=3^n(3^p+1)$, which is Lemma 2.1).

**Finite certificate.** For every one of the $6719+6591$ copies the verifier recomputes $a$ and $q$ exactly, checks $Q\ne0$ and $3^L|Q|\le3q$, and checks the ceilings: $3333$ $\sigma=-1$ checks of W1-Q's ceilings for $\varphi$ and $3114$ for $\sqrt2$ (within its stated range). Within the script's restricted scan ($n\le340$, windows truncated at $700$), the longest Gray agreements are $10$ places for both constants (at $(n,p)=(70,361)$ for $\varphi$ and $(5,11)$ for $\sqrt2$), far below the ceilings; a full-prefix scan through $700$ in `R2-Ex-Q-Astra` finds maximum $10$ for $\varphi$ and $13$ for $\sqrt2$ (at $(n,p)=(557,38)$). These are finite measurements.

This answers the first coupling question *as far as elementary norms go*: the quadratic-norm ceilings extend from W1-Q's identical/complementary ordinary digits to **all** Gray repetitions, i.e. every direct or sign-flipped repeat of the signed word, with sign chosen by the window.

### 2.3 Designated-cut endpoint drop vs shifted-cut exclusion of the W1-Q model

**Finite certificate & correction (via `R2-Ex-Q-Astra`).** The verifier rebuilds the W1-Q model (three stages) and its Gray word $w_j=\mathbf 1[b_j\ne b_{j+1}]$ (its balanced digits are $b_{j+1}-b_j$, with alternating signs; checked). At the **designated** cuts $n=64,1280,21504$ the ordinary complementary length at shift $n$ is $128,2560,43008$ ($=2n$), while the Gray window at $(n,p=n)$ has length $127,2559$ (and $\ge43006$ on the finite prefix): a local 1-digit endpoint drop caused by the first mismatch $t_{3n}=-(1-\tau_{n-1})$ vs $t_{4n}=-\tau_{n-1}$.

**Exclusion through the Gray bridge (`Paper proof` + `Finite certificate`).** That local 1-digit drop at the designated cuts does **not** mean W1-Q's model survives the Gray bridge. As shown in `R2-Ex-Q-Astra`, the designed complementary ordinary match at Stage 1 extends two places to the left ($b_{62},b_{63}=0,1$ vs $b_{126},b_{127}=1,0$), so at the shifted cuts $(n,p)=(62,64)$ the Gray words agree and the balanced digits are complementary for **$129$ places**, violating both quadratic ceilings ($n+p-1=125$, with $62+64+2\le3^{61}$). Moreover, even at the designated cuts, an oriented Gray match preserves residual signs (tightening Lemma 2.1 to $|u|<3^{-L}/2$), and in an alternating-sign model every residual has magnitude $<1/3$, giving $|u|<3^{-(L+1)}$ so $L=n+p-1$ already yields the forbidden exponent $n+p$! Thus T2 through the Gray bridge (and independently T3) **excludes** W1-Q's model.

### 2.4 The triple $(\varphi,\varphi+\tfrac12,\sqrt5)$

**Proposition T4 (Paper proof; Finite certificate).** (a) $g(\varphi+\tfrac12)=2-g(\varphi)$ letterwise. (b) An equal Gray window of $\varphi$ at $(n,p)$ admits a **common sign choice** $\sigma\in\{\pm1\}$ making it a signed copy for both $\varphi$ and $\varphi+\tfrac12$ simultaneously. (c) $q=3^n(3^p-\sigma)$ is even, so $\|q(\varphi+\tfrac12)\|=\|q\varphi\|$ and $\|q\sqrt5\|=\|2q\varphi\|\le2\|q\varphi\|$ ($\sqrt5=2\varphi-1$; balanced digit copies need not transfer to $\sqrt5$, e.g. $(n,p,L)=(1,10,3)$): the triple supplies **no** independent Diophantine approximation. Hence the coupling of Theorem G transfers W1-Q's norm ceiling to nothing beyond T2.

*Proof.* (a) $\|3^n(\varphi+\tfrac12)\|=\tfrac12-\|3^n\varphi\|$ because $3^n$ is odd, so $\lfloor6(\tfrac12-s)\rfloor=2-\lfloor6s\rfloor$ off ties. (b) Put $e_m=\operatorname{sgn}r_m(\varphi)$: a Gray letter $1$ flips $e_m$ at the next step while $0,2$ preserve it, and the balanced digits are $t_{m+1}(\varphi)=e_m\mathbf 1_{g_{m+1}\ne0}$ and $t_{m+1}(\varphi+\tfrac12)=-e_m\mathbf 1_{g_{m+1}\ne2}$ (using $g(\varphi+\tfrac12)=2-g(\varphi)$). Equal Gray windows therefore preserve the ratio $\sigma=e_{n+p}/e_n$ throughout, giving a simultaneous signed copy with the same $\sigma$ for both $\varphi$ and $\varphi+\tfrac12$. (c) is parity. $\square$

**Finite certificate.** Gray flip checked on $700$ places (with the direct definition at $n\le200$); $212$ signed copies for $\varphi$ with $n\le150$, $p\le40$ have the same sign for $\varphi+\tfrac12$.

This pinpoints where the triple coupling is vacuous for copies: the shared denominator is even. (Its only arithmetic asymmetry remains Proposition A of W1-T, which concerns forcing primes, not copies.)

### 2.5 Theorem Z coupling

**Remark (Paper proof).** If the Zeckendorf lowest index is $k=k(3^n)\ge4p+1$, Theorem Z gives $\Phi(3N)=3\Phi(N)$ at each of the first $p$ steps (levels stay $\ge5$ since drops are $\le4$, and $|3\Phi|<3\lambda^5<1/2$), i.e. $r_{n+p}=3^pr_n$ exactly. A signed copy then has $|r_n|(3^p-\sigma)\le3^{-L}$, and $|r_n|>\lambda^{k+2}$ gives $L<(k+2)\log_3\varphi-\log_3(3^p-\sigma)$, with $\log_3\varphi=0.438017879\ldots<0.4381$. This is the statement that the copy lies inside a zero run of balanced digits of length $\asymp0.438k$; the level drop $2$ or $4$ per step of Theorem Z is just the decrement of the zero-run length by one digit ($\log_\varphi3\approx2.28$). Combined with Ridout ($k=o(n)$) it re-proves $L=o(n)$ only for $p\le k/4$, which T3 supersedes. **Conclusion:** Theorem Z adds no constraint on signed copies beyond zero-run bookkeeping in the regime $k\ge4p+1$. No verifier line is spent on it; it is a paper remark.

### 2.6 Subspace theorem: uniform ceilings

**Theorem T3 (External input: Schlickewei's $p$-adic Subspace Theorem, e.g. Evertse Thm. 1.1 / Adamczewski–Bugeaud Thm. E; derivation Paper proof).** Let $x$ be algebraic irrational, $\delta>0$. Then only finitely many triples $(n,p,\sigma)$, $n,p\ge1$, admit a signed copy of length $L\ge\delta(n+p)$.

*Derivation.* Fix $\sigma\in\{\pm1\}$ and put $X=(X_1,X_2,X_3)=(3^{n+p},3^n,a)$. Take $S=\{\infty,3\}$, and at each place three independent forms: at $\infty$, $X_1$, $X_2$, $L_3=xX_1-\sigma xX_2-X_3$; at $3$, $X_1,X_2,X_3$. Here $|L_3|=|u|<3^{-L}$ by Lemma 2.1, and with $d=\gcd(3^n,a)$ (a power of $3$) the projective height satisfies $H(X)=\|X\|_\infty/d\le\|X\|_\infty\asymp_x 3^{n+p}$ while the unnormalized product is invariant under dividing by $d$:
$$
\prod_{v\in S}\prod_i|L_{v,i}(X)|_v\ \le\ 3^{2n+p}\,3^{-L}\cdot3^{-(2n+p)}\cdot1=3^{-L}<H(X)^{-\epsilon}
$$
for $0<\epsilon<\min(\delta,1)$ and large $n+p$ when $L\ge\delta(n+p)$ (giving normalized product $\le H(X)^{-3-\epsilon}$). The $p$-adic Subspace Theorem places all solutions in finitely many proper rational subspaces $c_1X_1+c_2X_2+c_3X_3=0$. Fix one with infinitely many solutions. If $c_3\ne0$ then $a/q=-(c_13^p+c_2)/(c_3(3^p-\sigma))=:R_p$ and $|x-R_p|=|u|/q<3^{-L}/q\to0$; if $p$ is unbounded then $R_p\to-c_1/c_3\in\mathbb Q$, while if $p$ repeats infinitely often then $x=R_p\in\mathbb Q$, contradiction. If $c_3=0$, then $c_13^p=-c_2$ fixes $p$ (yielding no equation for $a$); we close this fixed-$p$ branch for both signs $\sigma=\pm1$ by the two-dimensional Subspace Theorem / Ridout applied to $(3^n,a)$ with $\alpha=(3^p-\sigma)x\notin\mathbb Q$ (forms $Y_1,\alpha Y_1-Y_2$ at $\infty$ and $Y_1,Y_2$ at $3$, raw product $|u||a|_3\le 3^{-\delta n}$), whose rational exceptional lines fix $a/3^n\to\alpha$, contradiction. $\square$

*Scope.* Derived here from the $p$-adic Subspace Theorem (Evertse Thm. 1.1; Adamczewski–Bugeaud Thm. E), recorded as `External input`. The result is ineffective and supplies no computable cutoff.

**Corollary T3.1.** (i) For fixed $p$ and either sign $\sigma=\pm1$, $L=o(n)$ by Ridout applied to $(3^p-\sigma)x$. (ii) For $\varphi,\sqrt2$ and any algebraic irrational: every Gray repetition $\mathrm{LCE}(n,n+p)$ is $<\delta(n+p)$ except for finitely many $(n,p)$. This **uniform-in-$p$** statement strengthens W1-T Theorem S (Ostrowski windows, fixed $p$) and W1-Q's elementary ceilings for the exponential-complexity family in §1 of W1-Q (excluding also any family with copies of length $\ge\delta(n+p)$ for any $\delta>0$).

### 2.7 Where aperiodic alternating models survive

**Theorem T5 (Paper proof; Finite certificate).** Let $w\in\{0,1\}^{\mathbb N}$ be uniform i.i.d. and $x_w=\sum t_j3^{-j}$ with $t_j=0$ where $w_j=0$ and the nonzero digits alternating in sign. Almost surely $x_w$ is irrational, its Gray word is $w$, and $\mathrm{LCE}(n,n+p)<3\operatorname{bitlength}(n+p)$ for all but finitely many $(n,p)$.

*Proof.* Even for overlapping windows, the $L$ equality constraints $w_j=w_{j+p}$ form a forest of paths, giving $L$ independent binary constraints of total probability $2^{-L}$, and $\sum_{s\ge2}(s-1)s^{-3}<\infty$; apply Borel–Cantelli. $\square$

By Theorem G such $x_w$ has no ternary digit $1$ beyond a fixed index (a Cantor-type set, uncountable). Thus every **eventual** sublinear repeat-length ceiling in this note (T3, and the asymptotic form of T2; though not every small cut such as $n=p=1$ where $w_2=\dots=w_6=1$ occurs with probability $1/32$) holds almost surely for these alternating avoiders. The exact first false inference for aperiodic alternating-sign models is

> *alternation of balanced signs $\Rightarrow$ infinitely many signed repeats of length growing faster than $\log(n+p)$ (such as $\ge\delta(n+p)$ in T3 or $\ge n+p$ in T2)*.

Alternation gives only repeats of length about $\log_2(n+p)$ by pigeonhole on $\{0,1\}$-windows (and these are genuine signed copies by T1). The gap between $\log(n+p)$ and $\delta(n+p)$ is unspanned by every input in W1-Q, W1-T Theorems S/Z/Corollary C, T1–T4. The only external structure on the avoider is superlinear word complexity of ordinary base expansions (Adamczewski–Bugeaud), which a generic $x_w$ also satisfies.

**Finite certificate.** Pseudo-random Gray word of length $1300$ (LCG, bit $20$): maximum common extension $20$ at $(n,p)=(325,471)$, no pair with $\mathrm{LCE}\ge3\operatorname{bitlength}(n+p)$ on $n<650$ (and confirmed across the full prefix in `R2-Ex-Q-Astra`); $\sum_{s\le400}(s-1)/s^3+1/400<1$ in exact arithmetic. For comparison, the true $\varphi,\sqrt2$ Gray words give $10$ on the script's restricted scan $n\le340$ (and $10$ for $\varphi$, $13$ for $\sqrt2$ across all cuts $\le700$). This is a finite measurement and not a statement about the digits of $\varphi$ or $\sqrt2$.

## 3. Exchange summary and open items

- **Binary.** The W1-Q divergence is quantified (B2): Hypothesis $\Lambda=o(N)$ forces $\Lambda(N)\gg N^{4/7}$ (and $N^{3/5-\delta}$) infinitely often. The saturation hypothesis is simplified (B1). Existence of a genuine saturated $E$ is **Open**; no conflict with $o(N)$ arises. The remaining window is $N^{3/5-\delta}\ll\Lambda\ll N$.
- **Finite bases.** B1, and (after deleting $0$) Lemma M and the upper vector bound transfer; B2's Fourier transfer does not, with the hidden-mass obstruction of §1.4. **Open:** a finite-basis lower bound on $\sum_{j\le n}|r_j-2|$ above the $\Omega(\sqrt n)$ parity bound.
- **Ternary.** Forward Gray repetition bounds (T1, T2) and, using the Subspace Theorem (`External input`), the uniform bound (T3, with fixed-$p$ branch closed). The triple (T4) and Theorem Z (§2.5) add no independent approximation constraint for copies. W1-Q's model is excluded through the Gray bridge at shifted cuts $(62,64)$ (length $129>125$, `R2-Ex-Q-Astra`), while generic aperiodic alternating models survive every eventual sublinear repeat ceiling (T5); `OB-02` ($\sqrt2$, `BC-01`) and ternary digit-$1$ recurrence for $\varphi$ (`BC-04`) stay **Open**.

| statement | label |
| --- | --- |
| B1 Abel rigidity of $\Lambda=o(N)$ | Paper proof (Titchmarsh convolution theorem) |
| Lemma M, B2 ($N^{4/7}$, $N^{3/5-\delta}$, rate $\eta^{-a/2}$) | Paper proof; input Phase 52 W1-Q1 §3 |
| B3 finite transfer; §1.4 obstruction | Paper proof |
| finite checks of (2)–(4), Lemma M, exponents | Finite certificate |
| T1 Gray $\Rightarrow$ signed copy; Lemma 2.1; T2; T4; §2.5 remark | Paper proof; Finite certificate (6719 + 6591 copies; 212 transfers; model cuts) |
| T3 uniform ceilings $L<\delta(n+p)$ | External input (Subspace Theorem); derivation Paper proof; literature statement not re-verified |
| T5 genericity of avoiders | Paper proof; Finite certificate (measurement) |
| existence of saturated $E$; strict binary inequality; digit $1$ in $\varphi,\sqrt2$ | Open |

No benchmark status changes. No registry or README entry is made.

## 4. Replay

Run from the repository root.

```text
python -I -B  scripts/phase53_w2_ex_q_sonnet.py
python -I -B -O scripts/phase53_w2_ex_q_sonnet.py
```

Windows AMD64, CPython 3.13.13, base revision `fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8`. Both processes exited $0$ with empty stderr. The raw stdout of both runs was byte-identical, $1033$ bytes (8 CRLF line endings; LF-normalized $1025$ bytes). The script uses only `int`, `fractions.Fraction`, `math.isqrt` and `math.comb`; its embedded AST audit rejects assertions, true division (`ast.Div`), float or complex literals, `float`/`complex`/`eval`/`exec`, and imports outside `ast`, `fractions`, `math`, `sys`, and the audit is clean. Not run on Hail (this lane was instructed not to use it); no `lake build`.

- Script SHA-256 `a623fd7fc80b8dcbb972ad6c54728234d20db5ff1f7a17dc3f51a5e10621a910`
- Stdout SHA-256 (Windows CRLF, 1,033 bytes) `428e8893610edd231d420e92431cd129884fe7ca328e7868386af039f8649430`
- Stdout SHA-256 (LF-normalized, 1,025 bytes) `5fc2f52471184721f835ded4ab4c526a877fa623079d9b29d08a00e26a4ddbce`

Self-review only. This is not independent human peer review.
