# Cahen's constant in the Sylvester radices: an exact digit law, a proved window, and where it stops

**Phase 51 Wave I · lane W1-W2 · Campaign VII (Protected Wildcard #2) · Sonnet 5.5 · 2026-12-05.** Branch `research/phase-51-global-arithmetic-constraints`. Replay: `python3 -B scripts/phase51_w2_wildcard_sonnet.py` ([script](../../scripts/phase51_w2_wildcard_sonnet.py)); exit 0, last line `ALL CHECKS PASSED: 5924`, about 8 s, stdout byte-identical under `python -B` and `python -B -O` (SHA-256 `090e18dbd6ed2c44b7dfcf0aa4bbad3382fcba62b957a558e6e3b7bf9b141f10`), zero floats, zero `assert`.

**Naming.** The lane brief calls Cahen's constant `BC-34`. In `docs/benchmarks/classical-constants.toml` it is **`BC-44`** (`BC-34` is $\Theta_3(1/2)^2$). This note uses `BC-44`. **No benchmark status, registry entry, or Lean statement is changed or proposed for change.** The status of `BC-44` stays `open`.

## Evidence labels

| Label | Where used in this note |
| --- | --- |
| Paper proof | Lemma 0, Theorems 1–3, Corollaries 4–5, Proposition 6(a)(b), Remark 9 (Borel–Cantelli count) |
| Finite certificate | Replay S1–S8: exact integer/`Fraction` checks for $k\le 13$ (identities) and $3\le k\le 9$ (digit law); the identity $W_{\rm meas}=m_{\rm out}-2$; order tables |
| External input | Only the definition of Cahen's constant as in `BC-44` and standard complex analysis (Cauchy estimates, Weierstrass M-test). No literature was retrieved in this lane |
| Kernel-verified, Lean-supported paper proof, Conditional | none |
| Open | Normality / simple normality / $D^+<1$ of $C$ in any fixed radix; the asymptotics of the window; boundedness of $e_n$; Julia-set growth rate; both handoff applications |

Cross-model review, where it happens later, is not independent human peer review. The finite digit computations are finite measurements about specific radices; they are not statements about fixed-radix normality.

## Headline

Let $s_0=2,\ s_{j+1}=s_j^2-s_j+1$ be Sylvester's sequence and $C=\sum_{n\ge0}(-1)^n/(s_n-1)=0.64341054\ldots$ Cahen's constant. **Take the radix to be a Sylvester number, $b=s_k$ with $k\ge3$.** Then:

* every earlier term $1/s_j$ ($j<k$) has the single repeating base-$b$ digit $(b-1)/s_j$, so the head of $C$ is a *fixed point of $x\mapsto bx \bmod 1$*;
* every later term is $1/P^{(m)}(b)$ with $P(x)=x^2-x+1$, a Laurent series in $1/b$ whose integer coefficients $e_n$ do **not depend on $k$**;
* hence the first digits of $C$ in base $s_k$ are $A'_k+(-1)^k e_m$ with one universal integer sequence
  $$e_1,e_2,\dots = 1,0,0,1,2,2,1,-1,-4,-7,-8,-5,3,15,27,33,\dots,\qquad |e_n|\le 3\,(7/4)^n,$$
  exactly, for at least $\log_{7/4}\!\big((4b-7)/84\big)-1$ digits (proved), and for $14,28,47,92,177,341,668$ digits (measured, $k=3,\dots,9$).

Example, $b=s_4=1807$, $A'=1161$: the base-1807 digits of $C$ begin `1162 1161 1161 1162 1163 1163 1162 1160 1157 1154 1153 1156 1164 1176 1188 1194 1191 1185 1190 1215 1245 1232 1112 851 500 217 214 628` and the law $1161+e_m$ reproduces all 28 of them. At $m=29$ the law predicts $1388$, the true digit is $1389$: the law's entry at $m=30$ is $2204\ge b$ and carries one unit left.

**What this is, and is not.** It is an exact, infinite family of radix-by-radix digit laws for `BC-44`, with a proved window of length $\Theta(\log b)$, and an exact "no uniform effective rate at logarithmic scale" consequence (Corollary 4). It says nothing about normality in any *fixed* radix: Sylvester radices are doubly-exponentially sparse. §6 states the precise first missing hypothesis for passing to a fixed radix.

## 1. Setup

$P(x)=x^2-x+1$, so $s_{j+m}=P^{(m)}(s_j)$. $Q_k=s_k-1$. Digits $d_m(x;b)$ are base-$b$ digits of $x\in(0,1)$ not ending in $(b-1)^\infty$.

**Lemma 0 (Sylvester identities; Paper proof, Finite certificate S1).**
(a) $Q_k=s_0s_1\cdots s_{k-1}$; in particular $s_j\mid s_k-1$ for $0\le j<k$.
(b) $1/Q_n-1/Q_{n+1}=1/s_n$.
(c) $\sum_{j\ge k}1/s_j=1/Q_k$, so $\sum_{j\ge0}1/s_j=1$ and $\sum_{j<k}1/s_j=1-1/Q_k$.
(d) $C=\sum_{j\ \rm even}1/s_j$, and $1-C=\sum_{j\ \rm odd}1/s_j$. Also $0.6434<C<0.6435$.

*Proof.* (a) $s_{k}-1=s_{k-1}(s_{k-1}-1)$, then induct. (b) $Q_{n+1}=s_nQ_n$ and $s_n-1=Q_n$ give $\frac1{Q_n}-\frac1{s_nQ_n}=\frac{s_n-1}{s_nQ_n}=\frac1{s_n}$. (c) Telescope (b); $Q_n\to\infty$. (d) Pair the terms $n=2j,2j+1$ of the defining series using (b); the odd statement is (c) with $k=0$. The enclosure: $\sum_{j\le4,\,\rm even}1/s_j>0.6434$ and the even tail beyond $s_4$ is $<2/s_6$. ∎

## 2. Statements

Fix $k\ge3$, $b=s_k$, $\varepsilon=(-1)^k$. Put
$$U_k=\sum_{i\ge0}\frac1{s_{k+2i}},\qquad A'_k=\sum_{\substack{j<k\\ j\ \rm even}}\frac{b-1}{s_j}+[k\ \rm odd],\qquad \rho_k=\frac{A'_k}{b-1}.$$

**Theorem 1 (heads are fixed points; Paper proof, Finite certificate S4).**
(i) For $0\le j<k$: $1/s_j=m_j/(b-1)$ with $m_j=(b-1)/s_j<b$, so its base-$b$ expansion is $0.m_jm_jm_j\ldots$
(ii) $C=\rho_k+\varepsilon\,U_k$.
(iii) $(b-1)\rho_k=A'_k\in\mathbb Z$, so $b\rho_k\equiv\rho_k\pmod1$, and $0.6<\rho_k<0.7$.

**Theorem 2 (the universal sequence; Paper proof, Finite certificate S2–S3).** Let $u(t)=\sum_{i\ge0}1/P^{(2i)}(1/t)$ for $0<|t|\le4/7$, $u(0)=0$. Then $u$ is analytic on $|t|<4/7$, its Taylor coefficients $e_n$ are **integers**, $e_0=0$, $e_1=1$,
$$|e_n|\le 3\,(7/4)^n\quad(n\ge0),$$
and for every integer $b\ge3$ (in particular $b=s_k$, $k\ge1$) $\;u(1/b)=\sum_{n\ge1}e_nb^{-n}$ absolutely, with $U_k=u(1/s_k)$. Moreover $e_n=[t^{n-4}]\,(1-2t+2t^2-t^3+t^4)^{-1}$ for $4\le n<16$, so $e_n=2e_{n-1}-2e_{n-2}+e_{n-3}-e_{n-4}$ for $8\le n<16$ (the order-4 recurrence whose characteristic polynomial is $P^{(2)}$).

**Theorem 3 (Sylvester-radix digit law; Paper proof, Finite certificate S5).** Let $a_m=A'_k+\varepsilon e_m$, $\eta_n=21\,(7/4)^n/(4b-7)$, and
$$W_k=\max\{m:\eta_m\le\tfrac14\}=\max\{m:(7/4)^m\le(4b-7)/84\}\ \ge\ \log_{7/4}\!\tfrac{4b-7}{84}-1.$$
(i) $C=\sum_{m\ge1}a_mb^{-m}$, absolutely convergent.
(ii) *(exact window criterion)* If $a_1,\dots,a_N\in[0,b-1]$, the first $N$ base-$b$ digits of $C$ are $a_1\ldots a_N$ **iff** $0\le T_N<1$, where $T_N=\sum_{i\ge1}a_{N+i}b^{-i}=\rho_k+\varepsilon y_N$ and $y_N=\sum_{i\ge1}e_{N+i}b^{-i}$.
(iii) For all $1\le m\le W_k$: $d_m(C;s_k)=A'_k+(-1)^ke_m$, and $|d_m-A'_k|\le3(7/4)^m<b/4$. In particular neither digit $0$ nor $b-1$ occurs among the first $W_k$ digits.

| $k$ | $b=s_k$ bits | proved $W_k$ | measured window | first exit $m_{\rm out}$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 6 | 1 | 14 | 16 |
| 4 | 11 | 7 | 28 | 30 |
| 5 | 22 | 21 | 47 | 49 |
| 6 | 44 | 48 | 92 | 94 |
| 7 | 87 | 101 | 177 | 179 |
| 8 | 174 | 208 | 341 | 343 |
| 9 | 347 | 423 | 668 | 670 |

Here $m_{\rm out}$ is the least $m$ with $a_m\notin[0,b-1]$. The measured window is the exact first mismatch minus one, certified against the true digits of $C$ by an exact tail enclosure (S5). Measured window per bit of $s_k$, in thousandths: $2333, 2545, 2136, 2090, 2034, 1959, 1925$; proved: $166, 636, 954, 1090, 1160, 1195, 1219$.

**Corollary 4 (orbit concentration; no uniform effective rate at logarithmic scale; Paper proof, Finite certificate S6).** For $0\le n\le W_k$, $\{b^nC\}=T_n$ and $|\{b^nC\}-\rho_k|\le\eta_n$. Hence for $1\le N\le W_k+1$,
$$D_N(C;s_k)\ \ge\ 1-2\eta_{N-1}.$$
For $k\ge5$ and $N-1=\max\{n:(7/4)^{2n}\le b\}\ (\approx\tfrac12\log_{7/4}b\approx0.89\ln b)$ one has $\eta_{N-1}^2\,b\le30$, so $D_N(C;s_k)\ge1-11/\sqrt{b}$. Consequently $D_{N_k}(C;s_k)\to1$ with $N_k\sim\log s_k/(2\log(7/4))\approx 0.89\ln s_k$: **any effective normality bound $\psi(N,b)$ for $C$ that is uniform in the radix has carry window at least $c\log b$ along $b=s_k$.**

**Corollary 5 (reflection law; Paper proof on $m\le W_k$, Finite certificate S7 on measured range).** For every $k\ge3$ and $1\le m\le W_k$ (and verified as a **Finite certificate** over the full measured range $1\le m\le\min(W^{\rm meas}_k,W^{\rm meas}_{k+1})$ for $3\le k<9$),
$$d_m(C;s_k)+d_m(C;s_{k+1})=A'_k+A'_{k+1}.$$
So the digit strings of $C$ in consecutive Sylvester radices are reflections of each other about their central digits ($\varepsilon_{k+1}=-\varepsilon_k$ in Theorem 3).

**Proposition 6 (window; Paper proof for (a)(b), Finite certificate for (c)).**
(a) The law cannot hold at any $m$ with $a_m\notin[0,b-1]$; so the true window is $\le m_{\rm out}-1$, unconditionally.
(b) Theorem 3(ii) is an exact criterion for the window; it needs only $T_N$.
(c) For every $3\le k\le9$, the measured window equals $m_{\rm out}-2$ exactly (not proved in general). Mechanism, checked for $3\le k\le9$: the true digit at position $m_{\rm out}-1$ differs from $a_{m_{\rm out}-1}$ by exactly $+1$ when $a_{m_{\rm out}}\ge b$ (carry) and by exactly $-1$ when $a_{m_{\rm out}}<0$ (borrow); the signs for $k=3,\dots,9$ are $-,+,+,-,+,-,+$. Example $k=4$: $a_{30}=2204\ge1807$, and true digit 29 is $1389=1388+1$.

## 3. Proofs

**Proof of Theorem 1.** (i) $s_j\mid Q_k=b-1$ by Lemma 0(a), so $1/s_j=\frac{(b-1)/s_j}{b-1}$; and $\frac{m}{b-1}=\sum_{n\ge1}m\,b^{-n}$ for $0\le m<b-1$. Here $m_j=Q_k/s_j\le Q_k/2<b$. (ii) If $k$ is even, the even indices $\ge k$ are $k,k+2,\dots$, so $C=\sum_{j<k,\rm even}1/s_j+U_k$, and $\sum_{j<k,\rm even}1/s_j=\sum Q_k/s_j\,/(b-1)=A'_k/(b-1)$. If $k$ is odd, the even indices $\ge k$ are $k+1,k+3,\dots$, and by Lemma 0(c) their sum is $1/Q_k-U_k=1/(b-1)-U_k$; adding gives $C=(A'_k)/(b-1)-U_k$ with $A'_k$ including the $+1$. (iii) $(b-1)\rho_k=A'_k$ by definition; $b\rho_k-\rho_k=A'_k\in\mathbb Z$. Finally $0<U_k\le\sum_{j\ge k}1/s_j=1/(b-1)\le1/42$ and $0.6434<C<0.6435$ give $0.619<\rho_k<0.668$. ∎

**Proof of Theorem 2.**
*(a) Conjugacy.* With $z=x-\tfrac12$: $P(x)-\tfrac12=z^2+\tfrac14$. Hence $z_n:=P^{(n)}(x)-\tfrac12$ satisfies $z_{n+1}=z_n^2+\tfrac14$.
*(b) Escape bound.* Let $\zeta_0=\tfrac54$, $\zeta_{n+1}=\zeta_n^2-\tfrac14$; $\zeta$ is increasing because $\zeta^2-\tfrac14>\zeta$ for $\zeta>\tfrac{1+\sqrt2}2\approx1.207$. If $|x|\ge\tfrac74$ then $|z_0|\ge\tfrac54$ and $|z_{n+1}|\ge|z_n|^2-\tfrac14\ge\zeta_n^2-\tfrac14$, so $|z_n|\ge\zeta_n$ and $|P^{(n)}(x)|\ge\zeta_n-\tfrac12>0$.
*(c) Majorant.* $\mu_i:=1/(\zeta_{2i}-\tfrac12)$ with $\mu_0=\tfrac43$, $\mu_1=\tfrac{256}{249}$, $\mu_2\approx0.341$, $\mu_3\approx0.0076$ (exact values in S2). For $n\ge3$, $\zeta_{n+1}-\tfrac12\ge2(\zeta_n-\tfrac12)$ (equivalent to $\zeta_n\ge1+\tfrac{\sqrt3}2$), so $\mu_{i+1}\le\mu_i/4$ for $i\ge3$ and $\sum_{i\ge3}\mu_i\le2\mu_3$. Thus $M:=\sum_i\mu_i\le\mu_0+\mu_1+\mu_2+2\mu_3<3$ (S2).
*(d) Analyticity.* Put $p_m=P^{(m)}$ and $\tilde p_m(t)=t^{2^m}p_m(1/t)$. Then $\tilde p_0=1$, $\tilde p_{m+1}=\tilde p_m^{\,2}-t^{2^m}\tilde p_m+t^{2^{m+1}}\in\mathbb Z[t]$ and $\tilde p_m(0)=1$ (replay S2 compares this recurrence with direct composition for $m\le7$). So $1/P^{(m)}(1/t)=t^{2^m}/\tilde p_m(t)$ is a power series with integer coefficients starting at $t^{2^m}$, analytic where $\tilde p_m\neq0$; by (b) this includes $|t|\le\tfrac47$, and the term with $m=2i$ is $\le\mu_i$ there. By the M-test the series $u$ converges uniformly on $|t|\le4/7$, so $u$ is analytic on $|t|<4/7$. Each degree receives contributions from only the finitely many $i$ with $4^i\le n$, so $e_n\in\mathbb Z$.
*(e) Cauchy.* For $r<\tfrac47$, $|e_n|\le\max_{|t|=r}|u|\,r^{-n}\le3r^{-n}$; let $r\to4/7$.
*(f) Evaluation.* For $b\ge3$, $1/b\le1/3<4/7$, so $u(1/b)=\sum e_nb^{-n}$ absolutely, and $u(1/b)=\sum_i1/P^{(2i)}(b)=\sum_i1/s_{k+2i}=U_k$ when $b=s_k$.
*(g) Start.* For $n<16$ only $i=0,1$ contribute, giving $e_1=1$ and $e_n=[t^{n-4}]1/\tilde p_2$ for $n\ge4$, where $\tilde p_2=1-2t+2t^2-t^3+t^4$. ∎

**Proof of Theorem 3.** (i) By Theorem 1, $C=\rho_k+\varepsilon U_k$; $\rho_k=A'_k/(b-1)=\sum_{m\ge1}A'_kb^{-m}$ and $U_k=\sum e_mb^{-m}$ (Theorem 2). Add.
*Bound on $y_n$.* $|y_n|\le\sum_{i\ge1}3(7/4)^{n+i}b^{-i}=3(7/4)^n\cdot\frac{7}{4b-7}=\eta_n$. Note $\eta_n$ increases in $n$.
*Window.* Suppose $\eta_N\le\frac14$. For $0\le n\le N$, $T_n=\rho_k+\varepsilon y_n\in(0.619-0.25,\,0.668+0.25)\subset[0,1)$. Since $T_{n-1}=(a_n+T_n)/b$ we get $a_n=bT_{n-1}-T_n\in(-1,b)$, so $a_n\in[0,b-1]$ for $1\le n\le N$. Now $b^{m-1}C=I_{m-1}+T_{m-1}$ with $I_{m-1}=\sum_{j<m}a_jb^{m-1-j}\in\mathbb Z$ and $T_{m-1}\in[0,1)$, so $\{b^{m-1}C\}=T_{m-1}$ and $d_m=\lfloor bT_{m-1}\rfloor=\lfloor a_m+T_m\rfloor=a_m$. This proves (iii) for $m\le W_k$.
*Bounds.* $|d_m-A'_k|=|e_m|\le3(7/4)^m$, and $\eta_m\le\frac14$ forces $3(7/4)^m\le(4b-7)/28<b/4$.
(ii) is the same computation with $N$ arbitrary: $C=\sum_{m\le N}a_mb^{-m}+b^{-N}T_N$, the first sum is a $b$-adic rational with digits $a_1\ldots a_N$, and these are the first $N$ digits of $C$ iff $b^{-N}T_N\in[0,b^{-N})$. ∎

**Proof of Corollary 4.** By Theorem 3's proof $\{b^nC\}=T_n$ for $n\le W_k$, so $|\{b^nC\}-\rho_k|=|y_n|\le\eta_n\le\eta_{N-1}$ for $n\le N-1$. All $N$ orbit points lie in an interval of length $2\eta_{N-1}$, giving $D_N\ge1-2\eta_{N-1}$. With $n_*=\max\{n:49^n\le16^nb\}$, $\eta_{n_*}^2b=441\cdot49^{n_*}b/((4b-7)^216^{n_*})\le441b^2/(4b-7)^2\le30$ for $b\ge43$ (S6 checks this exactly for $k=3,\dots,9$ and that $n_*\le W_k$ for $k\ge5$); then $2\eta<11/\sqrt b$. ∎

**Proof of Proposition 6.** (a) digits lie in $[0,b-1]$. (b) is Theorem 3(ii). (c) is the exact replay S5 (digit comparison against the true digits, certified by $(\mathrm{den}-r)\,s_{J+2}\ge2b^{N_d}\mathrm{den}$ where $r/\mathrm{den}$ is the fractional part after $N_d$ digits of the truncated even sum and $2/s_{J+2}$ bounds its tail). ∎

## 4. Replay summary (all exact)

| Group | Content | Checks |
| --- | --- | ---: |
| S1 | Lemma 0 for $k\le13$; alternating partial sums = even Egyptian partial sums; $0.6434<C<0.6435$ | 147 |
| S2 | conjugacy; $\zeta_n$; $M<3$; reversed iterates vs direct composition ($k\le7$) | 68 |
| S3 | $e_1,\dots,e_{14}$; order-4 recurrence; $4^n\lvert e_n\rvert\le3\cdot7^n$ for $n\le1000$; $\max\lvert e_n\rvert$ has 157 digits; independent enclosure $\lvert U_k-\sum_{n\le300}e_nb^{-n}\rvert\le$ tails ($k=3..6$) | 1020 |
| S4 | $1/s_j$ has constant digit $Q_k/s_j$ in base $s_k$ ($j<k\le9$, 30 digits each); $\sum_{j<k}Q_k/s_j=Q_k-1$; $0.6<\rho_k<0.7$ | 105 |
| S5 | digit law on the proved and measured windows, exit index, $W_{\rm meas}=m_{\rm out}-2$, carry/borrow of size one at $m_{\rm out}-1$, no extreme digit, $\lvert d_m-A'\rvert\le3(7/4)^m$ | 3020 |
| S6 | $\lvert\{b^nC\}-\rho_k\rvert\le\eta_n$ for all $n<W_k$; $\eta\le\frac14$; $\eta^2b\le30$ | 828 |
| S7 | reflection law, $k=3..8$, over the measured windows | 711 |
| S8 | order data of §6 | 24 |

Not tested by the replay: the infinite claims (they are the paper proofs above), the behaviour past the measured windows, and any fixed-radix statement.

## 5. Scope, limits, priority

1. **Radices.** Everything is for $b=s_k$. These radices are doubly-exponentially sparse; nothing is claimed for $b=2$ or any fixed radix.
2. **Beyond the window.** Past $m_{\rm out}$ the entries $a_m$ leave $[0,b-1]$, $y_m$ is no longer small, and the digits are governed by carries from terms with $|e_n|\ge b$ (S3 shows $|e_n|$ with 157 digits by $n=1000$). We prove no growth lower bound for $e_n$. **Open:** whether $(e_n)$ is unbounded (numerically $|e_n|\approx\lambda^n$ with $\lambda\approx1.4$; the measured window ratio $\approx1.9$ digits per bit of $s_k$ is consistent with $\lambda\approx1.43$). Heuristically $\lambda=\max\{|x|:x\in J(P)\}$, since $P$ is conjugate to $z^2+\tfrac14$ (parabolic fixed point $x=1$), the roots of every $P^{(m)}$ lie in its Julia set, and the series $u$ should have a natural boundary along $1/J(P)$. This remark is not used in any proof and is not proved.
3. **Not a normality statement.** No fixed-radix distribution property of $C$ follows. The first-moment count (Remark 9) shows that the *family* of radices is atypical for a Lebesgue-typical number; it implies nothing about a fixed radix.
4. **Relation to the registry (priority).** `BC-44` is linked to `GF-28`, `GF-183`, `GF-195`, `GF-196`, `GF-261`, `GF-276`, `GF-320`, `GF-322` and barrier `BA-77`. Those results treat Cahen's constant in a *fixed* radix through Legendre/Farey-neighbour approximation by partial sums with Sylvester denominators, per-correct-digit denominator cost, and protected schedules. A search of `docs/results.md` and `docs/atlas` for Sylvester/Cahen terms found no entry that uses a Sylvester number as the radix or the universal series $u$. Absence from the registry is not proof of novelty in the literature; no external search was run in this lane. The ingredients ($s_j\mid s_k-1$, Cauchy estimates) are classical. The point is their combination: the radix is chosen so that heads are exact fixed points and tails are polynomial in the radix.
5. **Consistency with GF-183.** In base $b=s_k$ the rational $\rho_k+\varepsilon/b$ has denominator $b(b-1)=m\,b^n$ with $m=b-1\le b^n$, $n=1$, and approximates $C$ to within $\approx b^{-4}$. This is the exponent-2 regime that GF-183 allows with an effective constant $c_b>0$; nothing here contradicts it.

**Remark 9 (first-moment count; Paper proof).** For Lebesgue-almost every $x\in(0,1)$ only finitely many integer radices $b$ have their first $N=5$ digits within a spread (max minus min) $\le\sqrt b$. Indeed the first $N$ base-$b$ digits of a uniform $x$ are i.i.d. uniform on $\{0,\dots,b-1\}$ and the probability that their range is $\le w$ is at most $N(w+1)^{N-1}/b^{N-1}$; with $w=\sqrt b$ and $N=5$ this is $\le80\,b^{-2}$, which is summable (Borel–Cantelli). By Theorem 3 with $W_k\ge5$ (true for every $k\ge4$, since $W_4=7$), the first five digits of $C$ in the radix $s_k$ are $A'_k+\varepsilon(1,0,0,1,2)$, a spread of exactly $2\le\sqrt{s_k}$, for infinitely many radices. This only says the family of radices is atypical for a Lebesgue-typical number; it is not evidence about any fixed radix.

## 6. Phase 51 §E4 handoff block

1. **The new mechanism (refined per R1-BC2W-Astra Finding 10).** *Radix-adapted fixed-point shadowing for polynomial-recurrence series.* If the radix is a term $b=a_k$ of an integer recurrence $a_{j+1}=P(a_j)$ for which $a_j\mid a_k-1$ ($j<k$), then every head term $1/a_j$ is an exact fixed point of $x\mapsto bx \bmod1$ (single repeating digit $(b-1)/a_j$), and every tail term $1/P^{(m)}(b)$ is the value at $t=1/b$ of one **radix-independent** integer power series $u(t)$. The first $N$ base-$b$ digits equal $A'+\varepsilon e_m$ **iff** $a_1,\dots,a_N\in[0,b-1]$ and $0\le T_N<1$ (so the first out-of-range entry $m_{\rm out}$ gives only an upper bound $m_{\rm out}-1$; in practice at $b=1807$, entry 30 carries into digit 29).
2. **Exact hypotheses.** (H1) $P\in\mathbb Z[x]$ monic with $P(1)=1=P(0)$ and $a_0\ge2$ (so $a_j\mid a_k-1$; here $P(x)=x^2-x+1$, $a_0=2$). (H2) Uniform escape: there are $R,\kappa$ with $|P^{(n)}(x)|\ge\zeta_n-\kappa$ for $|x|\ge R$ and $\sum_i1/(\zeta_{2i}-\kappa)<\infty$ (here $R=\tfrac74$, $\kappa=\tfrac12$, $\zeta_0=\tfrac54$, $\zeta_{n+1}=\zeta_n^2-\tfrac14$). (H3) The constant is a rational head $\rho_k$ bounded away from $0$ and $1$ plus a tail $\sum_i1/a_{k+2i}$ or its complement $1/(b-1)-\sum_i1/a_{k+2i}$, determined by the parity of $k$. (H4) Radix $b=a_k>R$ (note $a_j\mid b-1$ holds for every $b\equiv 1\pmod{s_k-1}$, while $b=s_k$ specifically aligns the polynomial tail).
3. **Target constant/family where it works.** Cahen's constant $C$ (`BC-44`) and $1-C$ in every radix $s_k$, $k\ge3$ (Theorems 1–3, Corollaries 4–5); by the same proof every constant $\sum_{j\in S}\pm1/s_j$ whose sign/index pattern is eventually of period dividing 2 and whose head $\rho_k$ stays bounded away from $0$ and $1$ (excluding the all-positive sum $= 1$).
4. **At least one plausible harder classical application.**
   (i) `BC-44` itself in a **fixed** radix, e.g. $b=2$.
   (ii) The reciprocal Fermat constant $\sum_j(2^{2^j}+1)^{-1}$ (GF-298 family) in the Fermat radices $F_m=2^{2^m}+1$: here $P(x)=x^2-2x+2$, $P(2)=2=P(0)$, so $F_j\mid F_m-2$ and the head terms equal $m_j/(b-2)$; the orbit of $m/(b-2)$ under $x\mapsto bx\bmod1$ is $\{2^nm/(b-2)\}$, a doubling orbit rather than a fixed point.
5. **The first missing hypothesis in the harder application.**
   For (i): replace "$s_j\mid b-1$" (which forces $b=s_k$) by **polylogarithmic multiplicative order of the fixed radix modulo the heads**: $\operatorname{ord}_{s_j}(b)\le(\log s_j)^{O(1)}$ for all $j$, so that heads have short periods. The replay (S8) measures $\operatorname{ord}_{s_j}(2)=2,3,14,276,1087814$ for $j=1,\dots,5$ (already $s_5/3$ at $j=5$) and $\operatorname{ord}_{s_{k+2}}(s_k)=42,276,155402$ for $k=1,2,3$. The only bounded order is the neighbour relation $\operatorname{ord}_{s_{k+1}}(s_k)=6$, from $s_{k+1}\mid s_k^3+1$ (checked for $k\le10$). This finite data shows rapid growth (without disproving an asymptotic bound with unspecified constants), and the polylogarithmic-order hypothesis remains unproved. (Reviewed and refined per [r1-bc2w-anthropic-review-astra.md](r1-bc2w-anthropic-review-astra.md), which is cross-provider AI review and not independent human peer review.)
   For (ii): a geometric-shadowing lemma controlling $2^nm\bmod(b-2)$ for $\Theta(\log b)$ steps, uniformly over the head numerators $m_j$; no such lemma is available here.

## 7. Evidence ledger

| Item | Label |
| --- | --- |
| Lemma 0, Theorem 1 | Paper proof; Finite certificate S1, S4 |
| Theorem 2 ($\lvert e_n\rvert\le3(7/4)^n$, integrality, evaluation) | Paper proof; Finite certificate S2, S3 |
| Theorem 3, Corollaries 4–5, Proposition 6(a)(b), Remark 9 | Paper proof; Finite certificate S5–S7 |
| Measured windows, $W_{\rm meas}=m_{\rm out}-2$ for $3\le k\le9$ | Finite certificate (finite measurement; the identity is **Open** in general) |
| Order data, §6 item 5 | Finite certificate |
| Julia-set growth rate $\lambda$; unboundedness of $(e_n)$; any behaviour past the window | Open |
| Normality, simple normality, disjunctivity, $D^+<1$ of $C$ in any fixed radix | Open |
| Benchmark and registry impact | None; `BC-44` stays `open` |

## 8. Replay

```
python3 -B    scripts/phase51_w2_wildcard_sonnet.py
python3 -B -O scripts/phase51_w2_wildcard_sonnet.py
```

Both exit 0 with identical stdout (SHA-256 `090e18db…f10`, last line `ALL CHECKS PASSED: 5924`). The script runs an embedded AST audit (no float or complex literal, no `assert`, no true division, imports limited to `ast`, `sys`, `fractions`); every check goes through `require`, which raises under `-O`. The 5,924 checks are not logically independent. Nothing outside the two lane files was edited, no Lean build was run, Hail was not used, and no git write command was issued.
