# Independent Analytic Review: B1–B3, S1–S2, A1/A3, `A/Doubled.md`, and `B/Sign.lean`

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Independent analytic critic (Gemini, cross-model internal AI review; **not independent human peer review**).
**Scope:** Reconstruction and sharpness audit of Brief §§4–6 (B1–B3, S1–S2, A1, A3), and line-by-line audit of [A/Doubled.md](../A/Doubled.md) (with [A/doubled.py](../A/doubled.py), SHA-256 `02c0fb28b783a0c1038e77112b4ffc820a7c93d8010ec3c7f93a5e2ba2dd89d3`) and [B/Sign.lean](../B/Sign.lean) (SHA-256 `adcaf544a0f4d91c11e330a01d80198ef75d351fc737cd98ed526a6111d7645c`, with [B/Sign.md](../B/Sign.md)) against Brief.md (archived separately) and read-only pinned `T2/proof.md` (`2637db3b8255e4ab45e32ef093d5310ae35d345d`).
**Benchmark impact:** Zero. All results reviewed are deterministic reductions, equivalences, or obstructions; no new digit recurrence or benchmark status change is established.

---

## Executive Verdict

1. **`B/Sign.lean`: Sound, clean formalization of S1, with three tracked omissions and one evidence-label downgrade.** Every theorem in `Phase68.Sign` is mathematically valid, uses the project's exact `TernaryRecurs y 1` predicate (`NormalityChecker.Phase56ClassicalRecurrence`), and has no `sorry`/`axiom` placeholders. However, it omits the finite-$N$ count bound $\sqrt{3}\lfloor C_1(N)/2\rfloor$, the rational error-budget bridge, and the $\cos(2\pi 3^j y)$ rewrite (all noted in `B/Sign.md`). Because `leanchecker` replay has not been run yet, `B/Sign.md`'s label `Kernel-verified` is premature under Brief §11.5–6 and must be downgraded to `Lean-elaborated (pending leanchecker replay)`.
2. **`A/Doubled.md`: Core identities A-D1–A-D3 and A-D5 hold; four substantive defects require repair.**
   - **Internal contradiction & resolution on Prop 5.1(b) (Quadratic test):** Prop 5.1's theorem statement and §5 title assert `(b)` is *equivalent* to recurrence, while its own proof (§5, p. 82) and Claim Ledger A-D4 say `(b)` is *sufficient only* because 2-index bands can fail. In fact, **Prop 5.1(b) IS lossless (equivalent)** via an adaptive band $[j_1, m^*)$ between consecutive flips, with a *uniform* margin $> 0.3106$ (fixed padding $h=3$ suffices!). By contrast, the **prefix** quadratic test (Brief S1.3 / `B/Sign.lean`) is **strictly sufficient only** (counterexample constructed below).
   - **Off-by-one endpoint error in §5 (lines 80, 82):** `A/Doubled.md` states S1.3 holds on "one-signed bands" $[a,m)$. False: on a 1-index band $\{a\}$ with $\{3^a y\}\approx 1/2$, $[a,a+1)$ is trivially one-signed yet $\sqrt{2}B - |S| \approx \sqrt{2}-1 \approx 0.414 > 1/4$. S1.3 requires $u_a,\dots,u_m$ (including $u_m$) to share one sign, i.e., no trit $1$ in places $a+1,\dots,m$ (not $a+1,\dots,m-1$).
   - **Factual endpoint error in Lemma 6.1 (line 94):** Lemma 6.1 states the Hurwitz partial quotients $4t+2$ ($j \le t \le b-2$) "end at a convergent with denominator $Q'_k = Q_k$ at the anchor." In T2 §7, $j < k < b$, so the block *passes through* $Q'_k = Q_k$ (at $4k-2$) and continues to $Q'_{b-1}$ (in fact $Q'_b$, since $t=b-1$ also holds!). The author conflated T2 §5's one-sided witness (tested in C11) with T2 §7's two-sided window.
   - **Overstated consequence in §6 (lines 15, 100):** T2 §7 constrains trits of $2y$ only on a $1/95$-density union of disjoint blocks, leaving infinitely many intervening places unconstrained. Thus T2 §7 rules out proving a trit $1$ *inside the T2 late blocks* (or simple normality) from windowed Hurwitz blocks alone; it does **not** prove that every recurrence proof must read gap partial quotients (a proof could in principle locate a trit $1$ in the unconstrained places).
3. **Closed open remark from `A/Doubled.md` §5 (line 88):** The crude-endpoint cosine test $\sum_{a\le j<m} G(3^j y) > 2$ is **provably not lossless** (explicit irrational counterexample $y = \sum_{r\ge 1} 3^{-n_r}$ with growing gaps gives $\sup_{a<m} \sum_{j=a}^{m-1} G(3^j y) < 1.501 < 2$).

---

## 1. Reconstruction and Sharpness Audit of Brief B1–B3, S1–S2, and A1/A3

### B1 · Fixed-memory prediction
* **Exact statement:** Fix base $b\ge 2$ and alphabet $A=\{0,\dots,b-1\}$. For a prefix $x_1\dots x_N$ ($N>r$) and sliding counts $C(wd) = \#\{1\le i\le N-r : x_i\cdots x_{i+r-1}=w,\, x_{i+r}=d\}$ with row totals $C_-(w)=\sum_{d\in A} C(wd)$, define $\rho_r(N) = (N-r)^{-1}\sum_{w\in A^r} \max_{d\in A} C(wd)$. Then:
  1. For every fixed $r\ge 0$, $\rho_r(N) \ge 1/b$, and **$\lim_{N\to\infty}\rho_r(N) = 1/b$ if and only if every $(r+1)$-word has limiting frequency $b^{-(r+1)}$** (normality of order $r+1$). Consequently, $\rho_r(N)\to 1/b$ for all $r\ge 0$ (or along any unbounded sequence of $r$) iff $x$ is base-$b$ normal.
  2. For every $r\ge 0$ and $d\in A$, $\#\{r<i\le N : x_i=d\} \ge (N-r) - (b-1)P_r(N)$; at $r=0$, $\min_d C_d \ge N-(b-1)M$ ($M=\max_d C_d$).
* **Proof & sharpening over Brief:** Write $E_r(w) = \max_d C(wd) - b^{-1}C_-(w) \ge 0$. For every $w\in A^r$ and $d\in A$,
  $$-\,(b-1)E_r(w) \le C(wd) - \frac{1}{b}C_-(w) \le E_r(w),$$
  since $b^{-1}C_-(w) - C(wd) = \sum_{d'\ne d}(C(wd') - b^{-1}C_-(w)) \le (b-1)E_r(w)$. Summing $E_r(w)$ gives $|C(wd) - b^{-1}C_-(w)| \le (b-1)(N-r)(\rho_r(N)-1/b)$. Because $|C(w)-C_-(w)|\le 1$, $\rho_r(N)\to 1/b$ forces $C(wd)/N - b^{-1}C(w)/N \to 0$. Moreover, ignoring the oldest symbol shows $P_r(N) \ge P_{r-1}(N) - 1$, hence $\rho_r(N) \ge \rho_{r-1}(N) - O_r(1/N) \ge 1/b$. Thus $\rho_r(N)\to 1/b$ for a *single* $r$ automatically forces $\rho_k(N)\to 1/b$ for all $0\le k\le r$, and induction on $k=0,\dots,r$ gives $C(u)/N \to b^{-|u|}$ for all $|u|\le r+1$.
* **Sharpness & role of higher memory:** $\min_d C_d \ge N-(b-1)M$ is exact whenever the $b-1$ largest counts tie. Because $P_r(N) \ge P_0(N)-r$, higher memory $r\ge 1$ can never tighten single-digit missing-symbol detection beyond $r=0$ (up to boundary loss $r$); it detects higher-order bias invisible to $r=0$ (e.g., $012012\dots$ has $\rho_0\to 1/3$ but $\rho_1 = 1$).

### B2 · Entropy and the cost of omitting a digit
* **Exact statement:** At width $1$, for empirical frequencies $p_0,\dots,p_{b-1}$ with $p=p_d$:
  $$H_1 \le h_2(p) + (1-p)\log_2(b-1),$$
  with equality iff all $b-1$ other symbols occur with equal frequency $(1-p)/(b-1)$. Writing $k=C_d=pN$, the total entropy excess $\Delta_1(N) = N(H_1 - \log_2(b-1))$ satisfies $\Delta_1(N) \le 0$ for $k=0$, and for $1 \le k \le N$:
  $$\Delta_1(N) \le k\log_2\!\left(\frac{eN}{k(b-1)}\right) = k\log_2 N + O_{k,b}(1).$$
  Consequently, $\limsup_{N\to\infty} \Delta_1(N)/\log_2 N = \infty$ forces infinite recurrence of every digit $d\in A$.
* **Sharpness at the $O(\log N)$ boundary:** The $O(\log N)$ barrier is **sharp**. Prepending $k$ copies of $1$ to $020202\dots$ yields an expansion with only $k$ ones and $\Delta_1(N) = k\log_2 N + k\log_2(e/(2k)) + O(k^2/N)$. Hence $\Delta_1(N)\to\infty$ or even $\Delta_1(N) \ge c\log_2 N$ for fixed $c>0$ does *not* force recurrence.
* **Width-$r$ conventions (aligned vs sliding):** If $d$ occurs $k$ times in $[1,N]$, at most $k$ aligned blocks ($M=\lfloor N/r\rfloor$) and at most $rk$ sliding blocks ($M=N-r+1$) contain $d$. Letting $q=B/M$, $H_r \le r\log_2(b-1) + h_2(q) + q\log_2((b/(b-1))^r - 1)$, giving total excess $\le k\log_2 N + O_{k,r,b}(1)$ (aligned) and $\le rk\log_2 N + O_{k,r,b}(1)$ (sliding). A positive lower entropy rate $\liminf H_r/r > \log_2(b-1)$ forces positive lower frequency of $d$-containing blocks, hence positive lower frequency of $d$.
* **Subword complexity:** A binary normal sequence mapped via $\{0,1\}\to\{0,2\}$ omits $1$ completely while achieving $2^n$ distinct length-$n$ words (far above $n+1$) and entropy $1$ bit/trit.

### B3 · Collisions without reconstructing the whole distribution
* **Width-1 ternary bound:** With $C = \sum_{d=0}^2 (C_d/N)^2$ (including diagonal) and $p=C_d/N$, Cauchy–Schwarz on the other two symbols gives $C \ge p^2 + (1-p)^2/2 = 1/2 - p + \frac{3}{2}p^2$. Dropping $\frac{3}{2}p^2\ge 0$ yields $C_d \ge N(1/2-C)$.
  - **Sharpness:** First-order sharp as $C\to 1/2^-$. Keeping the quadratic term tightens this to $p \ge (1-\sqrt{6C-2})/3$ for $1/3 \le C \le 1/2$ (exact at $C=1/3$, where linear gives $1/6$ vs exact $1/3$). In general base $b$, $p \ge \frac{1-(b-1)C}{2}$.
* **Sparse width-$r$ bound:** On $M$ distinct starts with $C_r = M^{-2}\sum_{w\in A^r} M_w^2$ (including diagonal) and $B$ sampled words containing $d$:
  $$(M-B)^2 = \Bigl(\sum_{w\in (A\setminus\{d\})^r} M_w\Bigr)^2 \le (b-1)^r \sum_{w\in A^r} M_w^2 = (b-1)^r M^2 C_r \implies 1 - \frac{B}{M} \le \sqrt{(b-1)^r C_r}.$$
  Each digit-$d$ position lies in at most $r$ sampled words, yielding $\ge \lceil B/r \rceil$ distinct $d$-positions. Since the diagonal forces $C_r \ge 1/M$, achieving $C_r < (b-1)^{-r}$ requires $M > (b-1)^r$. (Sharp at $B=0$, $C_r=(b-1)^{-r}$; when all $M$ words are distinct, $C_r=1/M$ and pigeonhole $B\ge M-(b-1)^r$ strictly beats Cauchy–Schwarz for $M > (b-1)^r+1$.)
* **Few-lag counterexample:** On $020202\dots$, every odd lag $\ell$ has collision rate $0 < 1/3$, yet trit $1$ never appears; even lags have collision rate $1$, preserving the all-pairs average $C=1/2$.

### S1 · Exact coding by sign
For irrational $y$ (minimal hypothesis: $y \notin \mathbb{Z}[1/3]$, i.e., $3^j y \notin \mathbb{Z}$ for all $j\ge 0$), $u_j=\sin(\pi 3^j y)$, $S_{a,m}=\sum_{a\le j<m} u_j$, $V_{a,m}=\sum_{a\le j<m}|u_j|$, $B_{a,m}=\sum_{a\le j<m} u_j^2$:
1. **Parity & flip coding:** $u_j = (-1)^{\lfloor 3^j y\rfloor}\sin(\pi\{3^j y\})$ with $\sin(\pi\{3^j y\}) > 0$, and $\lfloor 3^{j+1} y\rfloor = 3\lfloor 3^j y\rfloor + d_{j+1}(y)$. Hence $u_j u_{j+1} < 0 \iff d_{j+1}(y) = 1$, and $d_{j+1}(y)=1 \implies |u_j| > \sqrt{3}/2$.
2. **Item 1 (prefix mass):** $V_{a,m}-|S_{a,m}| = 2\min(P_{a,m},Q_{a,m})$ holds for all $y\in\mathbb{R}$. Let $C_1(N) = \#\{0\le j<N : d_{j+1}(y)=1\}$. Because every flip *start* $j_1 < \dots < j_{C_1}$ lies in $[0,N)$ (without needing $u_N$) and consecutive flip starts alternate in sign, at least $\lfloor C_1(N)/2\rfloor$ lie in each sign class, giving
   $$V_{0,N} - |S_{0,N}| \ge \sqrt{3}\,\lfloor C_1(N)/2\rfloor \qquad (\forall N\ge 0).$$
   - **Sharpness of $\sqrt{3}$:** **Asymptotically sharp.** On irrational orbits repeating $(1,1,0^L)$ with $L\to\infty$, the two $1$s flip sign out and immediately back, so all $0$s fall in the majority sign while each pair adds only one term $|u_{j_2}| = \sin(\pi/3 + O(3^{-L})) \to \sqrt{3}/2$ to the minority mass; hence $(V_{0,N}-|S_{0,N}|)/\lfloor C_1(N)/2\rfloor \to \sqrt{3}$.
   - **Equivalence:** $V_{0,N}-|S_{0,N}|$ is unbounded iff $d_{j+1}(y)=1$ recurs infinitely often.
3. **Item 2 (single band):** $V_{a,m} > |S_{a,m}|$ forces both signs in $[a,m)$, hence a flip start $j\in [a, m-2]$, i.e., a trit $1$ at a one-based place in **$a+1,\dots,m-1$** (requires $m\ge a+2$).
4. **Item 3 (two-harmonic quadratic substitute):** From $u_{j+1} = 3u_j - 4u_j^3$, for $v_j = \pm u_j$,
   $$\sqrt{2}\,v_j^2 - v_j = -v_j(v_j - 1/\sqrt{2})^2 + \frac{v_j - v_{j+1}}{4}.$$
   If $d_{j+1}(y)\ne 1$ for all $a\le j<m$ (one-based places **$a+1,\dots,m$**, *including* $m$), then $u_a,\dots,u_m$ all share one sign; taking $v_j = |u_j| > 0$ on $[a,m]$ gives $\sqrt{2}B_{a,m} - |S_{a,m}| \le (v_a - v_m)/4 < 1/4$.
   - **Sharpness:** The slope $\sqrt{2}$ is **sharp** (equality $0$ on the alternating $02$ orbit $v_j = 1/\sqrt{2}$). The additive constant $1/4$ is **strictly unsharp** on every nonempty no-$1$ band ($a<m$): since $d_{a+1}\ne 1$, $v_a < \sqrt{3}/2$ immediately tightens $1/4$ to $\sqrt{3}/8 \approx 0.2165$, and retaining $-v_a(v_a-1/\sqrt{2})^2$ tightens it further to $< 0.1952$.
   - **Lossless vs sufficient:** The **prefix** test (`∀C ∃N, √2 B_{0,N} - |S_{0,N}| > C`) is **strictly sufficient only (NOT lossless)**; the **band** test (`∀A ∃a≥A, m>a, √2 B_{a,m} - |S_{a,m}| > 1/4`) **IS lossless (equivalent)** — both proved in §4 below.

### S2 · Balanced-ternary support lower bounds
* **Exact statement (generalized to arbitrary bands $[a,m)$):** For irrational $y$, $R_j = \lfloor 3^j y + 1/2\rfloor$, $r_j = \|3^j y\|\in(0,1/2)$, $w_{j+1} = R_{j+1}-3R_j \in \{-1,0,1\}$, and $W_{a,m} = \sum_{a\le j<m}|w_{j+1}|$:
  $$V_{a,m} \ge \frac{W_{a,m}}{\sqrt{2}} - \left(\frac{1}{\sqrt{2}}-\frac{1}{2}\right),\qquad B_{a,m} \ge \frac{W_{a,m}}{2} - \frac{1}{4}\qquad (\forall\,0\le a\le m).$$
* **Proof verification:** $|w_{j+1}|=1 \iff r_j > 1/6$, and $|u_j|=\sin(\pi r_j)$. Partition $I = \{j\in[a,m): r_j > 1/6\}$ into $H = \{r_j \ge 1/4\}$ and $L = \{1/6 < r_j < 1/4\}$. Every $j\in L$ has $r_{j+1} = 1 - 3r_j \in (1/4, 1/2)$, so $j+1 \in H$ whenever $j+1 < m$, and no two pairs $\{j, j+1\}$ ($j\in L$) can overlap because $j+1 \notin L$.
  - Each paired $\{j, j+1\}$ carries **2** units of $W_{a,m}$. On $[1/6, 1/4]$: $f(r)=\sin(\pi r)+\sin(3\pi r)$ is strictly concave ($f''(r) < 0$) with $f(1/6)=3/2 > \sqrt{2} = f(1/4)$, so $|u_j|+|u_{j+1}| \ge \sqrt{2} = 2/\sqrt{2}$. For squares, $\sin^2(\pi r)+\sin^2(3\pi r) = 1 - \cos(4\pi r)\cos(2\pi r) \ge 1 = 2/2$ since $\cos(2\pi r)\ge 0$ and $\cos(4\pi r)\le 0$ on $[1/6,1/4]$.
  - Each unpaired $h\in H$ carries 1 unit of $W_{a,m}$ and contributes $|u_h| \ge 1/\sqrt{2}$, $u_h^2 \ge 1/2$.
  - At most one index in $L$ is unpaired, namely $j = m-1$ (if $a<m$ and $r_{m-1}\in(1/6,1/4)$), contributing $> 1/2$ to $V_{a,m}$ and $> 1/4$ to $B_{a,m}$, producing the exact additive deficits $-(1/\sqrt{2}-1/2)$ and $-1/4$ (and $0$ deficit whenever $a=m$ or $r_{m-1}\notin(1/6,1/4)$).
* **Sharpness:**
  - Slopes $1/\sqrt{2}$ and $1/2$ are **sharp** (attained on the alternating $02$ orbit $r_j=1/4$, where $W_{a,m}=m-a$).
  - Additive constants $-(1/\sqrt{2}-1/2) \approx -0.2071$ and $-1/4 = -0.25$ are **sharp for band length $1$** ($m=a+1$, $r_a\to 1/6^+$), and **strictly unsharp for $m-a \ge 2$**: forcing $r_{m-1}\to 1/6^+$ forces $r_{m-2}\to 1/18, 5/18,$ or $7/18$, which strictly reduces the worst-case deficit to $\sin(5\pi/18)+1/2-\sqrt{2}\approx -0.1482$ (for $V$) and $\sin^2(\pi/18)+1/4-1/2 \approx -0.2198$ (for $B$).

### A1 and A3 · Modular-inverse formula and cosine criterion
* **A1:** With $P_0=Q_0=Q_1=1$, $P_1=3$, $Z_{k+1}=(4k+2)Z_k+Z_{k-1}$ ($k\ge 1$), $P_k Q_{k-1} - P_{k-1} Q_k = 2(-1)^{k+1}$, both rows are odd, $\gcd(Q_k, Q_{k-1})=1$, and $Q_k \bmod 3$ has period $6$ equal to $(1,1,1,2,2,2)$ (so $3\nmid Q_k$ for all $k\ge 0$). For $k\ge 2$ ($Q_k>1$), $a_k = (P_k-Q_k)/2$ is the unique least nonnegative representative of $(-1)^{k+1}Q_{k-1}^{-1}\bmod Q_k$, with $\ell_k = 1$ always, so $u_j(z_k) = (-1)^s\sin(2\pi s 3^j a_k / Q_k)$ (representative-independent; non-vanishing for $k\ge 2, s\in\{1,2\}$).
* **A3:** With $c=\cos(2\pi t)$, $G(t)=1-4\cos(2\pi t)+3\cos(4\pi t) = 2(3c+1)(c-1)$, and $g(t) = G(t)+\cos(2\pi t)-\cos(6\pi t) = 1-3\cos(2\pi t)+3\cos(4\pi t)-\cos(6\pi t) = 4(-c-1/2)(1-c)^2 \le 8\cdot \mathbf{1}_{(1/3,2/3)}(t)$ (strictly positive iff $t\in(1/3,2/3)$). Telescoping gives $8C_1(a,m;y) \ge \sum_{j=a}^{m-1} G(3^j y) + \cos(2\pi 3^a y) - \cos(2\pi 3^m y) \ge \sum_{j=a}^{m-1} G(3^j y) - 2$.
  - Since $|G'(t)| \le 20\pi$ (actual $\max |G'| \approx 17.955\pi$) and admissible $(k,m,h)$ gives $|y-z_k| < 3^{-m-h}$, $\sum_{j=a}^{m-1} 3^j |y-z_k| < 3^{-h}/2$, so $\sum_{j=a}^{m-1} G(3^j z_k) > 2 + 10\pi 3^{-h}$ forces $\sum G(3^j y) > 2$, hence $C_1(a,m;y)\ge 1$. **Brief A3's threshold $2+10\pi 3^{-h}$ is verified.**
  - At $h=0$, $|\lfloor 3^m y\rfloor - \lfloor 3^m z_k\rfloor| \le 1$, and adding $1$ to an integer changes the count of ternary digit $1$ on *any* slice $[a+1, m]$ by at most $1$ (carry chains turn $2\dots 2$ into $0\dots 0$, changing at most one pivot digit to/from $1$). Hence $\sum G(3^j z_k) > 10 \implies C_1(a,m;z_k) \ge 2 \implies C_1(a,m;y) \ge 1$. **Verified.**

---

## 2. Audit of `A/Doubled.md` (and `A/doubled.py`)

| Claim | Verdict | Audit Notes / Gaps |
|---|---|---|
| **A-D1** (Lemma 2.1, Cor 2.2, sign formula) | **Accepted (minor scope fix)** | Closed form $a_k=(P_k-Q_k)/2$, $\ell_k=1$, $a_k/Q_k = [0;1,6,10,\dots,4k-2]$ ($k\ge 2$, canonical), and $\theta=(e-1)/2=[0;1,6,10,14,\dots]$ all verified. Line 43 ("The sine never vanishes") must restrict to $k\ge 2$ ($Q_k>1$), since $k=1$ has $Q_1=1$, $z_1=6$, $u_j(z_1)=0$ (and $m_1=0$). |
| **A-D2** (§3, reciprocity) | **Accepted with caveat** | Exact zero-wrap identity $a_{k+1}/Q_{k+1} - a_k/Q_k = (-1)^k/(Q_k Q_{k+1})$ verified. However, line 57 dismisses "sparse averages over $k$" by fixing $j$, missing Brief A2.2's intended *moving* scale $j=j(k)$; also an $h=0$ admissible row does not automatically match the true trit at every $j<m_k$ (carry chains affect $m_k-6\dots m_k$ as C9 itself shows). |
| **A-D3** (§4, Lemma 4.1 nesting) | **Accepted (scope sharpened)** | Nesting $J_{k+1}\subsetneq J_k$ and $\bigcap_{k=k_0}^K J_k = J_K$ are exact and cleanly answer A2.1 for true rows. The "no intermediate regime" dichotomy (line 67) holds specifically between nested true intervals $J_k$ and T2's exact-anchor surrogates, not over arbitrary weakened overlap models. |
| **A-D4** (§5, Prop 5.1) | **Repaired (3 defects)** | (1) **Contradiction:** Prop 5.1 statement & §5 heading claim `(b)` is equivalent, while proof (line 82) & ledger claim `(b)` is sufficient only; in fact `(b)` **IS lossless** (proved in §4 below). (2) **Endpoint bug (lines 80, 82):** S1.3 requires $u_a,\dots,u_m$ one-signed (no $1$ in $a+1,\dots,m$), not $[a,m)$ one-signed. (3) **Lipschitz slack in (c):** $g(t)=1-3\cos 2\pi t+3\cos 4\pi t-\cos 6\pi t$ has $|g'|\le 24\pi$ (actual max $\approx 20.871\pi$), not $28\pi$ (valid but unsimplified). Also C8 certifies the direct cylinder test, not Test A or (c) directly. |
| **A-D5** (§5, A3 threshold & remark) | **Accepted (remark now proved)** | $G=2(3c+1)(c-1)$, threshold $2+10\pi 3^{-h}$, and single-index boundary layer $c\in[(1-\sqrt{7})/3,-1/2)$ verified. The unproved remark (line 88) that the crude test is not lossless is proved below (§4). |
| **A-D6** (§6, Lemma 6.1 & consequence) | **Repaired (2 defects)** | (1) **Factual endpoint error (line 94):** In T2 §7 ($j<k<b$), the Hurwitz block $4t+2$ ($j\le t\le b-2$, and in fact up to $t=b-1$ via $Q'_b\varepsilon_{b-1}+Q'_{b-1}\varepsilon_b=1$) does **not** end at $Q'_k=Q_k$; it *contains* $Q'_k=Q_k$ (after $4k-2$) and runs through $Q'_{b-1}$ (or $Q'_b$). C11 inspects the finite rational $\alpha'_k/Q_k\bmod 1$ of T2 §5's one-sided witness, not the infinite CF of $\theta'$ in T2 §7. (2) **Overstated consequence (lines 15, 100):** T2 §7 leaves infinitely many positions unconstrained between its $1/95$-density blocks, so it excludes proofs forcing a trit $1$ *in the T2 late blocks* (or simple normality) without gap partial quotients — **not** every recurrence proof. |
| **§7** (A2.3) | **Minor wording fix** | Line 104 ("A congruence modulo $M$ coprime to $Q_k$ fixes nothing about the floor") should specify: fixing $(P_k,Q_k)\bmod M$ alone constrains neither $P_k\bmod Q_k$ nor $\lfloor 3^j s P_k/Q_k\rfloor \bmod M$ when $Q_k \ge M$. |

* **`A/doubled.py` verification:** Uses pure `int` and `Fraction`, no `float` or trig, explicit `check()` surviving `-O`, and strict factorial enclosure `ELO < e < EHI` (tail $< 1/(400\cdot 400!)$). Sound as a finite check; carries no asymptotic proof weight.

---

## 3. Audit of `B/Sign.lean` (and `B/Sign.md`)

* **Soundness & alignment:** All 14 public theorems (`p_succ`, `digit_eq_one_iff_parity`, `u_pos_iff`, `u_neg_iff`, `flip_iff`, `abs_u_ge_of_digit_one`, `V_sub_abs_S_eq`, `bounded_of_not_recurs`, `mass_ge_of_flip_starts`, `unbounded_iff_recurs`, `band_flip`, `recurs_of_late_bands`, `two_harmonic_band`, `two_harmonic_bounded_of_not_recurs`, `recurs_of_two_harmonic_unbounded`) and helper lemmas (`tele_bound`, `exists_flip_between`, `flip_start_of_parity`, `parity_frozen`) are mathematically sound and directly target `Phase56ClassicalRecurrence.TernaryRecurs y 1`.
* **Endpoints checked:**
  - `band_flip`: `|S y a m| < V y a m → ∃ j, a ≤ j ∧ j + 1 < m ∧ wordAt 3 1 y j = 1` (one-based places $a+1,\dots,m-1$). Exact, handles $m\le a+1$ vacuously.
  - `two_harmonic_band`: `a ≤ m → (∀ j, a ≤ j → j < m → wordAt 3 1 y j ≠ 1) → √2 * B y a m - |S y a m| ≤ 1 / 4` (one-based places $a+1,\dots,m$, correctly including $m$ so `0 < v m` in `tele_bound`). Exact.
* **Gaps vs Brief S1:**
  1. **Missing finite-$N$ count bound:** `mass_ge_of_flip_starts` proves only `TernaryRecurs y 1 → ∀ K, ∃ N, K * √3 ≤ V y 0 N - |S y 0 N|`, not the per-$N$ bound `√3 * ⌊C_1(N)/2⌋ ≤ V y 0 N - |S y 0 N|`.
  2. **Missing bridges:** No rational error-budget band theorem (S1 item 2), no `B = (m-a)/2 - (1/2)∑ cos(2π 3^j y)` identity, no explicit contrapositive band lemma for `two_harmonic_band`, and no alternating-orbit sharpness witness.
  3. **Non-sharp constants (valid, not bugs):** `2 * A` in `bounded_of_not_recurs` and `1/4` in `two_harmonic_band` (sharpenable to $\sqrt{3}/8$ for $a<m$).
  4. **Evidence label:** `B/Sign.md` line 6 claims `Kernel-verified` while stating `leanchecker` replay is left to the parent. Under Brief §11.5–6, downgrade to **`Lean-elaborated (pending leanchecker replay)`** until `leanchecker` completes on `Phase68.Sign`.

---

## 4. Lossless vs. Sufficient Matrix & Missing Proofs

| Criterion (for irrational $y$, or $y=2e$ with admissible $(k,m,h)$) | Direction | Proof / Counterexample |
|---|---|---|
| Prefix `V_{0,N} - |S_{0,N}|` unbounded (S1.1, `Sign.lean`) | **Lossless ($\iff$)** | Proved (`unbounded_iff_recurs`). |
| Band Test A: `V_{a,m}(z_k) - |S_{a,m}(z_k)| > π 3^{-h}` (Prop 5.1(a)) | **Lossless ($\iff$)** | 2-index band with variable $h$; or adaptive band $[j_1,m^*)$ with universal $h=2$. |
| **Band Quadratic Test (Prop 5.1(b)):** `√2 B_{a,m}(z_k) - |S_{a,m}(z_k)| > 1/4 + (1+√2)π 3^{-h}/2` | **Lossless ($\iff$)** | **Repairs `A/Doubled.md`.** Adaptive band $[j_1, m^*)$ achieves $> \frac{3\sqrt{2}}{4}-\frac{1}{2} \approx 0.5607$, with universal $h=3$ (proof below). |
| **Prefix Quadratic Test (S1.3, `Sign.lean`):** `√2 B_{0,N}(y) - |S_{0,N}(y)|` unbounded | **Sufficient only ($\implies$)** | **Counterexample below:** $(0022)^{L_r}$ blocks + $(1,1)$ pairs has recurring $1$s yet $\to -\infty$. |
| Exact-endpoint cosine test `g({3^j z_k}) > 24π 3^{j-m-h}` (Prop 5.1(c)) | **Lossless ($\iff$)** | Single-index, requires $h$ adapted to $g(\{3^j y\}) > 0$. |
| **Crude-endpoint cosine test (A3):** `∑ G(3^j y) > 2` (or rational `> 2+10π 3^{-h}`, `> 10`) | **Sufficient only ($\implies$)** | **Closes `A/Doubled.md` remark:** $y=\sum 3^{-n_r}$ gives $\sup_{a<m} \sum G < 1.501 < 2$ (proof below). |

### Proof 1 · Band Quadratic Test (Prop 5.1(b)) is Lossless (with uniform $h=3$)
Let $y$ be irrational with recurring trit $1$, and fix any $A\ge 0$. Take consecutive flip starts $A \le j_1 < j_2$ ($d_{j_1+1}=d_{j_2+1}=1$, no trit $1$ strictly between). By sign symmetry, assume $x := u_{j_1} > 0$; then $u_k < 0$ for every $k \in \{j_1+1,\dots,j_2\}$, with $x \in (\sqrt{3}/2, 1]$ and $|u_{j_2}| > \sqrt{3}/2$. Set $Q(m) = \sum_{k=j_1+1}^{m-1} |u_k|$ for $j_1+1 \le m \le j_2+1$. Since $Q(j_1+1)=0$ and $Q(j_2+1) \ge |u_{j_2}| > \sqrt{3}/2 > 1/2 \ge x/2$, let $m^* \in \{j_1+2,\dots,j_2+1\}$ be minimal with $Q(m^*) \ge x/2$, and put $w := |u_{m^*-1}|$. Notice $S_{j_1,m^*} = x - Q(m^*)$.
* If $Q(m^*) \le x$, then $|S_{j_1,m^*}| = x - Q(m^*) \le x/2 \le 1/2$ and $B_{j_1,m^*} \ge x^2 > 3/4$, so
  $$\sqrt{2}B_{j_1,m^*}(y) - |S_{j_1,m^*}(y)| > \frac{3\sqrt{2}}{4} - \frac{1}{2} \approx 0.56066.$$
* If $Q(m^*) > x$, then $Q(m^*-1) < x/2$ gives $|S_{j_1,m^*}| = Q(m^*-1) + w - x < w - x/2$, while $B_{j_1,m^*} \ge x^2 + w^2$ (since $m^*-1 > j_1$). Using $\sqrt{2}w^2 - w \ge -1/(4\sqrt{2})$,
  $$\sqrt{2}B_{j_1,m^*}(y) - |S_{j_1,m^*}(y)| > \left(\sqrt{2}x^2 + \frac{x}{2}\right) + (\sqrt{2}w^2 - w) > \frac{3\sqrt{2}+\sqrt{3}}{4} - \frac{1}{4\sqrt{2}} \approx 1.31690.$$

In both cases, $\sqrt{2}B_{j_1,m^*}(y) - |S_{j_1,m^*}(y)| - 1/4 > \frac{3\sqrt{2}-3}{4} \approx 0.31066 > (1+\sqrt{2})\pi 3^{-3} \approx 0.28091$. Taking $h=3$ and any $k$ admissible at $(m^*, 3)$ shifts $\sqrt{2}B - |S|$ by $< (1+\sqrt{2})\pi 3^{-3}/2$, hence $\sqrt{2}B_{j_1,m^*}(z_k) - |S_{j_1,m^*}(z_k)| > 1/4 + (1+\sqrt{2})\pi 3^{-3}/2$. ∎

*(The same adaptive band $[j_1, m^*)$ gives $V_{j_1,m^*}(y) - |S_{j_1,m^*}(y)| = 2\min(x, Q(m^*)) \ge x > \sqrt{3}/2 > 2\pi 3^{-2}$, so Test A also succeeds with uniform padding $h=2$.)*

### Proof 2 · Prefix Quadratic Test is NOT Lossless (counterexample)
Construct an irrational $y\in(0,1)$ whose ternary expansion concatenates blocks $(0022)^{L_r}, 1, 1$ with strictly increasing $L_r$ (e.g., $L_r = 20\cdot 2^r$). Each $(1,1)$ pair flips the sign of $u_j$ twice, so every $(0022)^{L_r}$ block has $u_j > 0$. Inside each block, away from its endpoints, $\{3^j y\}$ shadows the 4-cycle $(1/10, 3/10, 9/10, 7/10)$, on which
$$\sum_{t\in\{1/10,3/10,9/10,7/10\}}\bigl(\sqrt{2}\sin^2(\pi t) - \sin(\pi t)\bigr) = \frac{3\sqrt{2}}{2} - \sqrt{5} \approx -0.11475 < 0.$$
Each $(1,1)$ pair adds only one negative term and $O(1)$ to $\sqrt{2}B_{0,N} - |S_{0,N}|$, while $P_{0,N} \asymp N$ and $Q_{0,N} = O(\log N)$ ensure $S_{0,N} > 0$ for all large $N$. Hence trit $1$ recurs infinitely often while $\sqrt{2}B_{0,N}(y) - |S_{0,N}(y)| \to -\infty$ (numerically verified on $N=2450$: 8 ones, max $\approx 0.0134$, final value $\approx -60.82$). ∎

### Proof 3 · Crude-Endpoint Cosine Test is NOT Lossless (counterexample)
Let $y = \sum_{r=1}^\infty 3^{-n_r}$ with gaps $n_{r+1} - n_r = L_r + 1$ strictly increasing and $L_r \ge 10$ (so $y$ is irrational with ternary digits $1, 0^{L_1}, 1, 0^{L_2}, \dots$ and infinitely many $1$s). Every $0$-position has $t_j = \{3^j y\} < 1/9 + 3^{-10} < 0.304$, where $\cos(2\pi t_j) > -1/3$ and hence $G(t_j) < 0$. Every $1$-position has $t_j = 1/3 + O(3^{-10})$, so $G(t_j) < 1.501$. Immediately preceding every $1$-position after the first sit $t_{j-1} = 1/9 + O(3^{-10})$ ($G \approx -1.543$) and $t_{j-2} = 1/27 + O(3^{-10})$ ($G \approx -0.216$), whose combined sum is $< -1.75 < -1.501$. Thus any band containing $\ge 2$ ones has strictly smaller $G$-sum than a single $1$, giving $\sup_{0\le a<m} \sum_{j=a}^{m-1} G(3^j y) < 1.501 < 2$ (verified on $N=369$, 18 ones: max band sum $= 1.500034 < 2$). ∎

---

## 5. Shortest Correct Replacement Statements

1. **Prop 5.1 of `A/Doubled.md` (repaired):**
   > For $y=2e$, recurrence of trit $1$ is equivalent to each of: (a) for all $A$, there exist admissible $(k,m,h)$ and $A\le a<m$ with $V_{a,m}(z_k)-|S_{a,m}(z_k)|>\pi 3^{-h}$ (in fact with $h=2$); (b) for all $A$, there exist admissible $(k,m,h)$ and $A\le a<m$ with $\sqrt{2}B_{a,m}(z_k)-|S_{a,m}(z_k)| > 1/4 + (1+\sqrt{2})\pi 3^{-h}/2$ (in fact with $h=3$; forces a trit $1$ in places $a+1,\dots,m$); (c) for all $A$, there exist admissible $(k,m,h)$ and $A\le j<m$ with $g(\{3^j z_k\}) > 24\pi 3^{j-m-h}$. By contrast, the prefix test $\sqrt{2}B_{0,N}(y)-|S_{0,N}(y)|$ unbounded and the crude cosine test $\sum_{j=a}^{m-1} G(3^j y) > 2$ are sufficient only.
2. **Lemma 6.1 & consequence of `A/Doubled.md` (repaired):**
   > Under T2 §7's window hypotheses on $[j-1, b+1]$ (with $j < k < b$), $\alpha'_t/Q'_t$ for $j-1 \le t \le b$ are consecutive convergents of $\theta'=(x'-1)/2$, and the partial quotients $4t+2$ for $j \le t \le b-1$ occur consecutively in the continued fraction of $\theta'$, passing through the anchor convergent with denominator $Q'_k = Q_k$ (reached after $4k-2$) and continuing to $Q'_b$. Consequently, no argument using only a finite prefix of $\theta$ together with T2's windowed Hurwitz blocks can force a trit $1$ inside the T2 late blocks $[i_{k_\nu}+1, i_{k_\nu}+L_\nu]$ or prove simple normality of $2e$ (though T2 §7 leaves the intervening gap places unconstrained).
3. **Finite-$N$ count supplement for `B/Sign.lean` (missing from current file):**
   > For irrational $y$ and every $N\in\mathbb{N}$, with $C_1(N) = \#\{j\in[0,N) : \text{wordAt }3\,1\,y\,j = 1\}$, we have $\sqrt{3}\,\lfloor C_1(N)/2\rfloor \le V_{0,N}(y) - |S_{0,N}(y)|$. (And label `B/Sign.lean` `Lean-elaborated (pending leanchecker replay)` until `leanchecker` finishes.)
