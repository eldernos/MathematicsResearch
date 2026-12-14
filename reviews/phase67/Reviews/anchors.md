# Phase 67 T2: Independent reconstruction and hostile audit of the fixed-orbit anchor bounds

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

Reviewer: Gemini 4 Carbon (High), single-pass independent reconstruction and audit. Cross-model review is internal AI review, not independent human peer review. No repository file or T2 draft was edited; only this review file was written.

## 0. Verdict and required edits

**The sharp fixed-orbit limitation in `T2/proof.md` §§6–7 is mathematically valid.**

1. **Upper bound (`Paper proof`, using `Kernel-verified` Euler Padé determinant/error bounds and elementary arithmetic only; no Kloosterman input).** For every fixed real $y \in (5/2, 3) \setminus \{e\}$, all sufficiently large anchors $k$ admitting a finite Padé window on $[k - \lfloor k/20 \rfloor - 1,\ k + \lfloor k/10 \rfloor + 1]$ with exact $Q'_k = Q_k$, odd denominators (implied by mod-6 congruence), positivity and strict increase of denominators, the recurrence $(4t+2)$ on $[k - \lfloor k/20 \rfloor,\ k + \lfloor k/10 \rfloor]$, adjacent determinant $2(-1)^t$, and strict signed errors $0 < (-1)^t(Q'_t y - E'_t) < 2/Q'_{t+1}$ on $[k - \lfloor k/20 \rfloor - 1,\ k + \lfloor k/10 \rfloor]$ have pairwise disjoint recurrence intervals $[k - \lfloor k/20 \rfloor,\ k + \lfloor k/10 \rfloor]$. Consecutive anchors above an explicit threshold $K_0(y)$ satisfy the exact affine growth inequality $\ell - 17/3 \ge (22/19)(k - 17/3)$, yielding at most $\frac{\log K}{\log(22/19)} + O_y(1) = O_y(\log(2K))$ admissible anchors $k \le K$.
2. **Attainment lower bound (`Paper proof` with `External input`: Weil–Kloosterman bound, Iwaniec–Kowalski Corollary 11.12).** There exists a pre-selected anchor sequence $(k_\nu)_{\nu \ge 1}$ with $18 k_\nu \le k_{\nu+1} \le 19 k_\nu$ (hence $\ge \frac{\log K}{\log 19} - O(1)$ anchors up to $K$) whose disjoint late blocks $[i_{k_\nu}+1,\ i_{k_\nu}+L_\nu]$ ($L_\nu = \lfloor (\log_3 Q_{k_\nu})/5 \rfloor$) have lower natural density at least $1/95$, such that for **every** simultaneous assignment of trits on those blocks, a single irrational $y \in (5/2, 3) \setminus \{e\}$ realizes all prescribed trits in $2y$ and satisfies all finite-window constraints at every $k_\nu$ (plus any prescribed finite prefix of $2e$ and finite family of initialized strict error bounds at $e$).
3. **Global status (`Open`).** As `T2/proof.md` §6 and headline state, no new recurring digit of $e$ or benchmark status change follows; the limitation refutes local/separated-anchor surrogate forcing while leaving $\forall N\,\exists i \ge N,\ \{2\cdot 3^i e\} \in (1/3, 2/3)$ open.

### Audit findings in §§1–5

- **Defect 1 (Required fix — §1 line 22 numerical example hits equality in the strict second hypothesis).** In §1 (third bullet, line 22), the illustrative tuple $(\alpha, \gamma, \delta, \beta) = (1/10, 0, 1/10, 3/10)$ satisfies the discounted first inequality ($0.3 + 0.3\log_3 2 \approx 0.48928 < 1/2$, vs. undiscounted $3/5 > 1/2$), **but hits exact equality** in the second strict inequality:
  $$
  3\beta + 4\gamma + \delta = 3\left(\frac{3}{10}\right) + 4(0) + \frac{1}{10} = 1.
  $$
  As line 22 correctly notes, the $\log_3 2$ omission discount applies to the **first inequality alone** (it lowers $\sum |\widehat G(n)|$ from $3^L$ to $2^L$, whereas bump decay in §4 still has scale $P = 3^L = q^{\beta+o(1)}$, so §5's nonresonance cutoff at $|n| \le q^{2\eta} 3^L$ requires $3(\beta+\gamma+3\eta) + (\delta+\gamma+3\eta) = 3\beta + 4\gamma + \delta + 12\eta < 1$ for some $\eta > 0$). Strictness `< 1` is therefore essential.
  - **Verified replacement ($\beta = 0.29 = 29/100$).** With $(\alpha, \gamma, \delta, \beta) = (1/10, 0, 1/10, 29/100)$:
    1. Undiscounted first sum: $2(1/10) + 0 + 1/10 + 29/100 = 59/100 = 0.59 > 1/2$ (still exceeds $1/2$, so the omission discount remains active).
    2. Discounted first sum: $3/10 + (29/100)\log_3 2 = 0.4829696285\dots < 1/2$ (slack $\approx 0.01703$; certified purely in integers without floating point because $3/10 + (29/100)\log_3 2 < 1/2 \iff 29\log_3 2 < 20 \iff 2^{29} < 3^{20}$, and $2^{29} = 536{,}870{,}912 < 3{,}486{,}784{,}401 = 3^{20}$).
    3. Second sum: $3(29/100) + 4(0) + 1/10 = 97/100 = 0.97 < 1$ (strict slack $3/100$, permitting any $0 < \eta < 1/400$ in §5).
- **Defect 2 (Minor local proof slip — §5 lines 119–121 inline triangle-inequality constant; stated bound is true, zero downstream impact).** Line 119 states $|b r_e - a q| \ge q/((8k+4)b)$ for $0 < b < q$, $a \in \mathbb{Z}$. The inequality itself is **true** for all $k \ge 2$ (in fact $|b r_e - a q| \ge q/(4kb)$ for $k \ge 3$ and $\ge q/(7b)$ for $k = 2$; see §3.5 below). However, the two-sentence inline argument takes the first convergent $p'/q'$ with $q' > 2b$, giving $q' \le (4k-1)q'' \le (8k-2)b \le 8kb$ and $q'|b r_e - a q|/q \ge |b p' - a q'| - b|q' r_e/q - p'| \ge 1 - b/q' > 1/2$, which divides out to $q/((16k-4)b)$ rather than $q/((8k+4)b)$ (one factor of $2$ was dropped). Either writing $q/(16kb)$ in line 119 or using the first convergent $q_i > b$ in the unimodular basis $(q_{i-1}, p_{i-1}), (q_i, p_i)$ makes the inline proof exact. Line 128 immediately absorbs the $O(k)$ factor into $q^{-o(1)}$, so no exponent or theorem is affected.
- **All other dependencies, real margins, window endpoints, and exponents in §§1–7 pass hostile audit.**

---

## 1. Independent reconstruction of the fixed-orbit upper bound (§§6–7)

Fix $y \in (5/2, 3)$ with $y \ne e$. Let $Q_0 = Q_1 = E_0 = 1$, $E_1 = 3$, and $V_{t+1} = a_t V_t + V_{t-1}$ for $a_t = 4t + 2$ ($t \ge 1$), $V \in \{Q, E\}$. Call an integer $k \ge 2$ an **admissible anchor** for $y$ if, setting
$$
m = \lfloor k/20 \rfloor,\qquad j = k - m \ge 2,\qquad b = k + \lfloor k/10 \rfloor,
$$
there exist integer sequences $(Q'_t)_{t=j-1}^{b+1}$ and $(E'_t)_{t=j-1}^{b+1}$ satisfying:
1. $Q'_k = Q_k$, and $Q'_t \equiv Q_t \pmod 6$, $E'_t \equiv E_t \pmod 6$ for $j-1 \le t \le b+1$;
2. $0 < Q'_{j-1} < Q'_j < \dots < Q'_{b+1}$ (and similarly for $E'_t$, though the upper bound only needs denominator positivity and strict increase);
3. $Q'_{t+1} = a_t Q'_t + Q'_{t-1}$ and $E'_{t+1} = a_t E'_t + E'_{t-1}$ for every recurrence index $t \in [j, b]$;
4. $Q'_t E'_{t+1} - E'_t Q'_{t+1} = 2(-1)^t$ for $j-1 \le t \le b$;
5. $0 < (-1)^t(Q'_t y - E'_t) < 2/Q'_{t+1}$ for $j-1 \le t \le b$.

### Step 1.1 · Denominator comparability on $[j, b+1]$ (and why $t = j-1$ must be excluded)

For any admissible window at anchor $k$, we claim
$$
\frac{1}{2} Q_t < \frac{10}{11} Q_t < Q'_t < \frac{11}{10} Q_t < 2 Q_t \qquad \text{for all } t \in [j, b+1].
$$

- **At $t = k$:** $Q'_k = Q_k$.
- **Backward from $k$ ($j \le t \le k-1$):** Expanding the recurrence from $t$ up to $k-1$ gives $Q_k = Q'_k = H_t Q'_t + C_t Q'_{t-1}$ and $Q_k = H_t Q_t + C_t Q_{t-1}$, where $(C_{k-1}, H_{k-1}) = (1, a_{k-1})$ and $(C_{s-1}, H_{s-1}) = (H_s, C_s + a_{s-1} H_s)$ for $j+1 \le s \le k-1$. By backward induction, $0 < C_t/H_t = 1/(a_t + C_{t+1}/H_{t+1}) \le 1/a_t = 1/(4t+2) \le 1/10$ (since $t \ge j \ge 2$). Because $u' = Q'_{t-1}/Q'_t \in (0, 1)$ and $u_e = Q_{t-1}/Q_t \in (0, 1)$,
  $$
  \frac{Q'_t}{Q_t} = \frac{1 + (C_t/H_t) u_e}{1 + (C_t/H_t) u'} \in \left(\frac{4t+2}{4t+3},\ \frac{4t+3}{4t+2}\right) \subseteq \left(\frac{10}{11},\ \frac{11}{10}\right).
  $$
  *(Endpoint audit: restricting shared indices in §§6–7 to **recurrence indices** $t \ge j$ is essential. At the non-recurrence left tail $t = j-1$, $Q'_{j-1}/Q'_j$ can vary across $(0,1)$ while $Q_{j-1}/Q_j \approx 1/(4j-2)$, so $Q'_{j-1}/Q_{j-1}$ can approach $4j-2 > 2$ or $0$.)*
- **Forward from $k$ ($k+1 \le t \le b+1$):** Write $q = Q_k$, $r = Q'_{k-1} \in (0, q)$, and $r_e = Q_{k-1} \in (0, q)$. Since the recurrence holds through $b$, for every $t \in [k+1, b+1]$ we have $Q'_t = \alpha_t q + \beta_t r$ and $Q_t = \alpha_t q + \beta_t r_e$, where $(\alpha_{k+1}, \beta_{k+1}) = (a_k, 1)$ and $(\alpha_{s+1}, \beta_{s+1}) = a_s(\alpha_s, \beta_s) + (\alpha_{s-1}, \beta_{s-1})$ for $k+1 \le s \le b$. Inductively $0 < \beta_t / \alpha_t \le 1/a_k = 1/(4k+2) \le 1/10$, whence
  $$
  \frac{Q'_t}{Q_t} = \frac{1 + (\beta_t/\alpha_t)(r/q)}{1 + (\beta_t/\alpha_t)(r_e/q)} \in \left(\frac{4k+2}{4k+3},\ \frac{4k+3}{4k+2}\right) \subseteq \left(\frac{10}{11},\ \frac{11}{10}\right).
  $$

### Step 1.2 · Rigidity under a single shared recurrence index

Suppose two admissible windows at anchors $2 \le k < \ell$ (with rows $(Q', E')$ on $[j_k-1, b_k+1]$ and $(Q'', E'')$ on $[j_\ell-1, b_\ell+1]$) have intersecting recurrence intervals $[j_k, b_k] \cap [j_\ell, b_\ell] \ne \emptyset$. Because $j_{s+1} - j_s \in \{0, 1\}$ and $b_{s+1} - b_s \in \{1, 2\}$, we always have $j_k \le j_\ell$ and $b_k < b_\ell$, so non-disjointness is equivalent to $j_\ell \le b_k$. Pick any $t \in [j_\ell, b_k]$.

1. **Exact fraction match at $t$:** Since $t$ is a recurrence index for both windows, $Q'_{t+1} = a_t Q'_t + Q'_{t-1} > (4t+2) Q'_t$ and $Q''_{t+1} > (4t+2) Q''_t$. Combining hypothesis (5) at $t$ for the same real $y$ with Step 1.1 gives
   $$
   \left|\frac{E'_t}{Q'_t} - \frac{E''_t}{Q''_t}\right|
   \le \left|y - \frac{E'_t}{Q'_t}\right| + \left|y - \frac{E''_t}{Q''_t}\right|
   < \frac{2}{Q'_t Q'_{t+1}} + \frac{2}{Q''_t Q''_{t+1}}
   < \frac{2}{4t+2}\left(\frac{1}{(Q'_t)^2} + \frac{1}{(Q''_t)^2}\right).
   $$
   Using only $Q_t/2 < Q'_t, Q''_t < 2 Q_t$ as in `T2/proof.md` §6, the right-hand side is $< \frac{16}{(4t+2)Q_t^2} \le \frac{1}{4 Q_t^2} < \frac{1}{Q'_t Q''_t}$ for all $t \ge 16$ (and using $\frac{10}{11} Q_t < Q'_t, Q''_t < \frac{11}{10} Q_t$, $\frac{2}{4t+2}(\frac{Q''_t}{Q'_t} + \frac{Q'_t}{Q''_t}) \le \frac{2}{10} \cdot \frac{242}{100} = \frac{121}{250} < 1$, so it holds already for **every** $t \ge 2$). Since $|E'_t Q''_t - E''_t Q'_t|$ is a nonnegative integer strictly below $1$, $E'_t / Q'_t = E''_t / Q''_t$.
2. **Reducedness and predecessor match at $t-1$:** From $Q'_t E'_{t+1} - E'_t Q'_{t+1} = 2(-1)^t$ and $Q'_t \equiv Q_t \equiv 1 \pmod 2$, $\gcd(Q'_t, E'_t) = 1$ (and similarly $\gcd(Q''_t, E''_t) = 1$). Since $Q'_t, Q''_t > 0$, we obtain $Q'_t = Q''_t =: D_t$ and $E'_t = E''_t$. Now inspect the adjacent pair $(t-1, t)$. Even at the extreme boundary $t = b_k = j_\ell$, we have $t-1 = b_k - 1 \in [j_k - 1, b_k]$ and $t-1 = j_\ell - 1 \in [j_\ell - 1, b_\ell]$, so hypothesis (4) holds at $t-1$ in **both** windows:
   $$
   Q'_{t-1} E'_t - E'_{t-1} D_t = 2(-1)^{t-1} = Q''_{t-1} E'_t - E''_{t-1} D_t.
   $$
   Reducing modulo $D_t$ and cancelling the unit $E'_t \bmod D_t$ gives $Q'_{t-1} \equiv Q''_{t-1} \pmod{D_t}$. By strict increase (hypothesis 2), $0 < Q'_{t-1} < D_t$ and $0 < Q''_{t-1} < D_t$, forcing $Q'_{t-1} = Q''_{t-1}$ and hence $E'_{t-1} = E''_{t-1}$.
3. **Propagation across the union to $k$ and $\ell$:** Because $j_k \le j_\ell \le b_k < b_\ell$, the union $[j_k, b_k] \cup [j_\ell, b_\ell] = [j_k, b_\ell]$ is a single contiguous integer interval containing both $k$ and $\ell$. Because $(Q'_{t-1}, Q'_t) = (Q''_{t-1}, Q''_t)$ and the two-step recurrence $V_{s+1} = a_s V_s + V_{s-1}$ is invertible over $\mathbb{Z}$ ($V_{s-1} = V_{s+1} - a_s V_s$), the two denominator rows agree on $[j_\ell - 1, b_k + 1]$ and glue into a single solution $\widetilde Q_s$ of $\widetilde Q_{s+1} = a_s \widetilde Q_s + \widetilde Q_{s-1}$ for all $s \in [j_k, b_\ell]$. Put $\Delta_s = \widetilde Q_s - Q_s$ on $[j_k - 1, b_\ell + 1]$. Then $\Delta_{s+1} = a_s \Delta_s + \Delta_{s-1}$ on $[j_k, b_\ell]$ with $\Delta_k = Q'_k - Q_k = 0$ and $\Delta_\ell = Q''_\ell - Q_\ell = 0$. If $\Delta_{k+1} > 0$ (respectively $< 0$), positivity of $a_s$ propagates $\Delta_s > 0$ (respectively $< 0$) inductively for all $k+1 \le s \le \ell$, contradicting $\Delta_\ell = 0$. Hence $\Delta_{k+1} = 0$, and invertibility forces $\widetilde Q_s = Q_s$ on all of $[j_k - 1, b_\ell + 1]$.
4. **Numerator identification:** On $[j_k - 1, b_k]$, subtracting $Q_s E_{s+1} - E_s Q_{s+1} = 2(-1)^s$ from $Q_s E'_{s+1} - E'_s Q_{s+1} = 2(-1)^s$ yields $Q_s(E'_{s+1} - E_{s+1}) = (E'_s - E_s) Q_{s+1}$. Since $\gcd(Q_s, Q_{s+1}) = 1$, $(E'_s - E_s)/Q_s = n \in \mathbb{Z}$ is constant on $[j_k - 1, b_k + 1]$. At $s = k$ ($k \ge 2$, so $Q_k Q_{k+1} \ge 7 \cdot 71 = 497$), both $y, e \in (5/2, 3)$ satisfy $|y - e| < 1/2$, so
   $$
   |n| \le |y - e| + \left|e - \frac{E_k}{Q_k}\right| + \left|y - \frac{E'_k}{Q_k}\right| < \frac{1}{2} + \frac{4}{Q_k Q_{k+1}} \le \frac{1}{2} + \frac{4}{497} < 1,
   $$
   forcing $n = 0$ (even without invoking $6 \mid n$ from $E'_k \equiv E_k \pmod 6$). Thus $E'_s = E_s$ on $[j_k - 1, b_k + 1]$ (and likewise $E''_s = E_s$ on $[j_\ell - 1, b_\ell + 1]$).

### Step 1.3 · Threshold $K_0(y)$ and exact logarithmic upper bound

When $2 \le k < \ell$ overlap as above, both $y$ and $e$ obey the same signed strict inequality $0 < (-1)^s(Q_s x - E_s) < 2/Q_{s+1}$ for all $s \in [j_k - 1, b_\ell]$, in particular at $s = k$ (and even at $s = b_\ell$). Because both lie inside the same open interval of length $2/(Q_k Q_{k+1})$ with endpoint $E_k/Q_k$,
$$
0 < |y - e| < \frac{2}{Q_{b_\ell} Q_{b_\ell + 1}} < \frac{2}{Q_k Q_{k+1}}.
$$
Define the finite threshold
$$
K_0(y) := \min\left\{k \ge 2 : \frac{2}{Q_k Q_{k+1}} \le |y - e|\right\}.
$$
Then **no two admissible anchors $K_0(y) \le k < \ell$ can have $j_\ell \le b_k$**. Every consecutive pair $K_0(y) \le k < \ell$ must therefore satisfy $k + \lfloor k/10 \rfloor \le \ell - \lfloor \ell/20 \rfloor - 1$. Using the exact floor bounds $\lfloor k/10 \rfloor \ge (k - 9)/10$ and $\lfloor \ell/20 \rfloor \ge (\ell - 19)/20$:
$$
\frac{11}{10} k - \frac{9}{10} \le k + \lfloor k/10 \rfloor \le \ell - \lfloor \ell/20 \rfloor - 1 \le \frac{19}{20} \ell - \frac{1}{20}
\implies \ell \ge \frac{22}{19} k - \frac{17}{19}
\iff \ell - \frac{17}{3} \ge \frac{22}{19}\left(k - \frac{17}{3}\right).
$$
Letting $K_1(y) = \max(6, K_0(y))$ so $K_1(y) - 17/3 \ge 1/3 > 0$, any chain $K_1(y) \le k_1 < k_2 < \dots < k_R \le K$ satisfies $K - 17/3 \ge (22/19)^{R-1}(K_1(y) - 17/3)$. Including at most $K_1(y) - 2$ anchors in $[2, K_1(y) - 1]$, the total count of admissible anchors $k \le K$ for $K \ge 1$ is bounded by
$$
\#\{2 \le k \le K : k \text{ admissible for } y\}
\le K_1(y) - 1 + \max\left(0,\ \frac{\log(3K - 17)}{\log(22/19)}\right)
= \frac{\log K}{\log(22/19)} + O_y(1)
= O_y(\log(2K)).
$$
*(Note: writing $\log(2K)$ rather than $\log K$ makes the big-$O$ bound positive at $K = 1$; the leading slope $1/\log(22/19) \approx 6.8178$ is absolute, while $y \ne e$ enters solely through $K_0(y) \asymp \frac{\log(1/|y-e|)}{\log\log(3 + 1/|y-e|)}$.)*

### Audit of §6 general two-anchor rigidity and one-anchor test

- **General $U = 2\cdot 3^N$ and $\|U(x' - x'')\| < 1/(8 Q_t^2)$ (`T2/proof.md` lines 172–181):** For infinite forward surrogates (§1), comparability $Q_t/2 < Q'_t, Q''_t < 2 Q_t$ holds at every common recurrence index $t \ge \max(j_1, j_2)$. Once $16 U / (4t+2) < 1/8$ (i.e. $4t + 2 > 128 U$), $\|U(E'_t/Q'_t - E''_t/Q''_t)\| < 1/(8 Q_t^2) + 1/(8 Q_t^2) = 1/(4 Q_t^2) < 1/(Q'_t Q''_t)$, forcing $U(E'_t/Q'_t - E''_t/Q''_t) \in \mathbb{Z}$. Here $\gcd(Q'_t, 6) = 1$ (from $Q'_t \equiv Q_t \pmod M$ with $6 \mid M$) is genuinely needed so that multiplication by $U = 2\cdot 3^N$ preserves reducedness $\gcd(U E'_t, Q'_t) = 1$. That forces $Q'_t = Q''_t$ and $U(E'_t - E''_t) \equiv 0 \pmod{Q'_t} \implies E'_t \equiv E''_t \pmod{Q'_t}$. Even when $j_2 > k$ (so the second surrogate is undefined at $k$), common recurrence on $[\max(j_1, j_2), \infty) \ni \ell$ gives $Q'_\ell = Q''_\ell = Q_\ell$, so the **first** surrogate alone vanishes against $Q_s$ at both $k$ and $\ell$, forcing $Q'_s = Q_s$ on $[j_1 - 1, \infty)$ and then $Q''_s = Q_s$ on $[j_2 - 1, \infty)$ by invertibility. Finally, if $2x', 2x''$ (both irrational) share $B$ trits after cut $N$, then $\{U x'\}$ and $\{U x''\}$ lie in the open interior of the same $3^{-B}$-cylinder, so $\|U(x' - x'')\| \le |\{U x'\} - \{U x''\}| < 3^{-B} \le 1/(8 Q_t^2)$ strictly whenever $3^B \ge 8 Q_t^2$. Verified.
- **One-anchor test (line 182):** Under $\lfloor 2x' \rfloor = 5$ and an early true prefix of length $D$, $|x' - e| < 3^{-D}/2$, while $|x' - p/q| < 2/(q Q'_{k+1}) < 2/((4k+2)q^2)$ and $|e - E_k/q| < 2/((4k+2)q^2)$. Thus $|p - E_k|/q < 3^{-D}/2 + 4/((4k+2)q^2) < M/q \implies |p - E_k| < M$; since $p \equiv E_k \pmod M$, $p = E_k$, and $r E_k \equiv d \equiv r_e E_k \pmod q$ with $\gcd(E_k, q) = 1$ and $0 < r, r_e < q$ forces $r = r_e$. Furthermore (line 184), setting $r = r_e$ at a single anchor forces $p = E_k + n_0 q$ ($M \mid n_0$), $E'_{k-1} = (r_e p - d)/q = E_{k-1} + n_0 r_e$, and hence $x' = e + n_0$, so $\{3^i(2x')\} = \{3^i(2e)\}$ identically for all $i \ge 0$. Verified.

---

## 2. Independent reconstruction of fixed-orbit attainment and real-margin audit (§7)

### Step 2.1 · Parameter regime and uniform pre-selection of anchors

Fix $s = 2$, $M = 6$ ($\gamma = 0$), $\alpha = 1/20$, $\delta = 3/20$, $\beta = 1/5$, and at anchor $k$:
$$
m = \lfloor k/20 \rfloor,\quad j = k - m,\quad b = k + \lfloor k/10 \rfloor,\quad D = \left\lfloor \frac{3}{20}\log_3 Q_k \right\rfloor,\quad L = \left\lfloor \frac{1}{5}\log_3 Q_k \right\rfloor.
$$
The two strict exponent inequalities of §1/§5 evaluate to
$$
2\alpha + 2\gamma + \delta + \beta = \frac{2}{20} + 0 + \frac{3}{20} + \frac{4}{20} = \frac{9}{20} < \frac{1}{2},\qquad
3\beta + 4\gamma + \delta = \frac{12}{20} + 0 + \frac{3}{20} = \frac{3}{4} < 1,
$$
with strict slacks $1/20$ and $1/4$.

**Word-independence of good anchors:** In §5 (with $f_D = f_L = 0$ for fully specified words $W_D \in \{0, \dots, 3^D-1\}$ and $W_L \in \{0, \dots, 3^L-1\}$), the smoothed 1-periodic densities $F$ and $G$ have Fourier moduli $|\widehat F(h)| = |\widehat\psi(h/(12\cdot 3^D))|$ and $|\widehat G(n)| = |\widehat\psi(n/3^L)|$, where $\psi$ is the fixed smooth bump supported in $(1/4, 3/4)$. Thus $|\widehat F(h)|$, $|\widehat G(n)|$, their $L^1$ norms, and their truncation tails outside $|h| \le H_0, |n| \le N_0$ are **completely independent** of $(W_D, W_L, c)$. Likewise, the nonresonance condition $h + n T_k M \not\equiv 0 \pmod{Q_k}$ on the $q^\eta$-enlarged box depends only on $k$ and holds outside $O(\log(2K))$ indices $k \le K$. Therefore there exists $K_*$ such that every non-exceptional $k \ge K_*$ realizes **all** $3^{D+L}$ word pairs $(W_D, W_L)$. Since $[18 k_\nu, 19 k_\nu]$ contains $k_\nu + 1$ integers while at most $O(\log(38 k_\nu))$ are exceptional, one can recursively pre-select good anchors $(k_\nu)_{\nu \ge 1}$ with $18 k_\nu \le k_{\nu+1} \le 19 k_\nu$ before seeing any prescribed trits.

Disjointness of row windows and late blocks is immediate for large $k_1$: $b_{k_\nu} + 1 \le \frac{11}{10} k_\nu + 1 < 17.1 k_\nu - 1 \le j_{k_{\nu+1}} - 1$, and $i_{k_\nu} + L_\nu = (\frac{6}{5} + o(1)) i_{k_\nu} < (18 + o(1)) i_{k_\nu} \le i_{k_{\nu+1}}$.

### Step 2.2 · Audit of all four real-number margins on $I_\nu = [x'_\nu - q_\nu^{-5/2},\ x'_\nu + q_\nu^{-5/2}]$

At stage $\nu$ ($k = k_\nu$, $q = Q_k$, $T = 2\cdot 3^{i_k} \in [q/6, q/2)$), given an early word $W_D$ and prescribed late word $W_L$, §5 produces a witness $(r, p)$ and an **infinite** forward surrogate $(Q'_t, E'_t)_{t \ge j-1}$ with limit $x' = x'_\nu$. Check every margin on the closed interval $I_\nu = [x' - q^{-5/2},\ x' + q^{-5/2}]$:

1. **Signed error inequalities on $j-1 \le t \le b$:** In the infinite forward surrogate, consecutive fractions satisfy $E'_{s+1}/Q'_{s+1} - E'_s/Q'_s = (-1)^s \beta_s$ with $\beta_s = 2/(Q'_s Q'_{s+1})$ for all $s \ge j-1$. Since $s+1 \ge j \ge 2$ is a recurrence index of the infinite surrogate, $Q'_{s+2} = a_{s+1} Q'_{s+1} + Q'_s > (4(s+1)+2) Q'_s + Q'_s \ge 11 Q'_s > 6 Q'_s$, so $\beta_{s+1}/\beta_s = Q'_s/Q'_{s+2} < 1/11 < 1/6$. By alternating series bounds,
   $$
   \beta_t - \beta_{t+1} < (-1)^t\left(x' - \frac{E'_t}{Q'_t}\right) < \beta_t - \beta_{t+1} + \beta_{t+2} \qquad (j-1 \le t \le b).
   $$
   The real-unit distance of $x'$ from both endpoints of $0 < (-1)^t(y - E'_t/Q'_t) < \beta_t$ is at least $\min(\beta_t - \beta_{t+1},\ \beta_{t+1} - \beta_{t+2}) > \frac{5}{6} \beta_{t+1} > \frac{1}{2} \beta_{b+1} = \frac{1}{Q'_{b+1} Q'_{b+2}}$ for every $t \in [j-1, b]$. Applying Step 1.1 comparability to the infinite §5 surrogate at $t = b+1$ and $t = b+2$, together with $\log Q_n = n\log(4n/e) + O(1)$ and $b = (11/10)k + O(1)$, gives
   $$
   \log Q'_{b+1} = \log Q_{b+1} + O(1) = \left(\frac{11}{10} + o(1)\right)\log q,\qquad
   \frac{1}{Q'_{b+1} Q'_{b+2}} = q^{-11/5 + o(1)} = q^{-2.2 + o(1)} \gg q^{-2.5}.
   $$
   *(Dependency audit: $Q'_{b+2}$ belongs to the infinite §5 surrogate used only to measure $x'$'s slack; once $y \in I_\nu$ is certified, truncating $(Q'_t, E'_t)$ to $[j-1, b+1]$ retains $0 < (-1)^t(Q'_t y - E'_t) < 2/Q'_{t+1}$ for all $j-1 \le t \le b$ with exponent margin $5/2 - 11/5 = 3/10 > 0$.)*
2. **Late block trit margin:** Positive weight $G(T p/q) > 0$ means $T p/q = N_{\text{int}} + (W_L + z)/3^L$ with $N_{\text{int}} \in \mathbb{Z}$ and $z \in (1/4, 3/4)$. Since $T < q/2$, $3^L \le q^{1/5}$, and $Q'_{k+1} = (4k+2)q + r > (4k+2)q$, the real-unit distance from $x'$ to the walls of the open cylinder $\{y : N_{\text{int}} + W_L/3^L < T y < N_{\text{int}} + (W_L+1)/3^L\}$ is at least
   $$
   \frac{1}{4 T 3^L} - \left|x' - \frac{p}{q}\right|
   > \frac{1}{4(q/2) q^{1/5}} - \frac{2}{(4k+2) q^2}
   = \frac{1}{2} q^{-6/5} - o(q^{-2}) \gg q^{-5/2}
   $$
   (exponent margin $5/2 - 6/5 = 13/10 > 0$). Thus every $y \in I_\nu$ places $T y$ strictly inside that open cylinder.
3. **Early block trit margin:** Positive weight $F(y_0/q) > 0$ selects the unique lift $p$ satisfying $2 p/q = 5 + (W_D + z')/3^D$ with $z' \in (1/4, 3/4)$, so $p/q$ lies inside the early cylinder $J_{D, W_D} = [\frac{5 + W_D/3^D}{2},\ \frac{5 + (W_D+1)/3^D}{2}]$ at distance $> \frac{1}{4 \cdot 2 \cdot 3^D} = \frac{1}{8 \cdot 3^D}$ from both endpoints. Subtracting $|x' - p/q| < \frac{2}{q Q'_{k+1}}$ leaves slack
   $$
   \frac{1}{8\cdot 3^D} - \frac{2}{q Q'_{k+1}} \ge \frac{1}{8} q^{-3/20} - o(q^{-2}) \gg q^{-5/2}
   $$
   (exponent margin $5/2 - 3/20 = 47/20 > 0$). Hence $I_\nu \subset \operatorname{int}(J_{D_\nu, W_{D_\nu}})$.
4. **Cross-stage cylinder nesting and the $-27/10$ super-exponential check:** At stage $\nu + 1$, the early cylinders partition $[5/2, 3]$ into cells of length $h_{\nu+1} = 1/(2\cdot 3^{D_{\nu+1}})$. Because $\log Q_n = n\log(4n/e) + O(1)$ grows **super-exponentially** in $n$, $k_{\nu+1} \ge 18 k_\nu$ implies
   $$
   \frac{\log Q_{k_{\nu+1}}}{\log Q_{k_\nu}}
   = \frac{k_{\nu+1}}{k_\nu}\cdot \frac{\log(4 k_{\nu+1}/e) + O(1/k_{\nu+1})}{\log(4 k_\nu/e) + O(1/k_\nu)}
   = \frac{k_{\nu+1}}{k_\nu}\left(1 + \frac{\log(k_{\nu+1}/k_\nu)}{\log(4 k_\nu/e)} + O\left(\frac{1}{k_\nu \log k_\nu}\right)\right)
   \ge 18 + o(1)
   $$
   (indeed strictly $> 18$ for all large $k_\nu$ since $\log 18 > 0$). Multiplying by $\delta = 3/20$ gives $18 \times (3/20) = 27/10$, so
   $$
   2 h_{\nu+1} = 3^{-D_{\nu+1}} = Q_{k_{\nu+1}}^{-3/20 + o(1)} \le q_\nu^{-27/10 + o(1)} < 2 q_\nu^{-5/2} = |I_\nu|
   $$
   with strict exponent margin $27/10 - 5/2 = 1/5 > 0$. Any interval of length $> 2h$ inside $[5/2, 3]$ contains an entire closed $h$-grid cell $[\frac{5 + W/3^{D_{\nu+1}}}{2},\ \frac{5 + (W+1)/3^{D_{\nu+1}}}{2}]$ (take $W = \lceil (2(x'_\nu - q_\nu^{-5/2}) - 5) 3^{D_{\nu+1}} \rceil$), and by Margin (3) at stage $\nu + 1$, $I_{\nu+1} \subset \operatorname{int}(J_{D_{\nu+1}, W}) \subset I_\nu$.

### Step 2.3 · Limit, $y \ne e$, irrationality, anchor count, and lower density $\ge 1/95$

- **Initialization and $y \ne e$:** Because $2e$ is irrational and all finite initialized error bounds $0 < (-1)^t(Q_t e - E_t) < 2/Q_{t+1}$ are strict, any requested finite prefix of $2e$ together with finitely many strict initialized inequalities and $5/2 < x < 3$ defines an open neighborhood $V_0 \ni e$. Choosing a nonempty open subinterval $U_0 \subset V_0 \setminus \{e\}$ and starting $k_1$ large enough that $2 h_1 < |U_0|$ places $J_{D_1, W_{D_1}} \subset U_0$, ensuring $y \in I_1 \subset \operatorname{int}(J_{D_1, W_{D_1}}) \subset U_0$, hence **$y \ne e$ even if one prescribes the exact trits of $2e$ on every late block**.
- **Irrationality:** Compactness of $I_1 \supset I_2 \supset \cdots$ with $|I_\nu| = 2 q_\nu^{-5/2} \to 0$ defines a unique $y = \bigcap_{\nu=1}^\infty I_\nu$. At each $k_\nu$, $0 < |Q_{k_\nu} y - E'_{k_\nu}| < 2/Q'_{k_\nu+1} \to 0$; a rational $y = A_0/B_0$ would make $B_0|Q_{k_\nu} y - E'_{k_\nu}|$ a positive integer below $2 B_0 / Q'_{k_\nu+1} < 1$, impossible. Thus $y$ and $2y$ are irrational, eliminating terminating/repeating ternary ambiguity and certifying every prescribed late word of $2y$.
- **Logarithmic lower bound:** Since $k_{\nu+1} \le 19 k_\nu$, $k_\nu \le k_1 \cdot 19^{\nu-1}$, so at least $1 + \lfloor \log_{19}(K/k_1) \rfloor = \frac{\log K}{\log 19} - O(1)$ admissible anchors occur up to $K$, matching $O_y(\log(2K))$ in order.
- **Lower density $\ge 1/95$ under super-exponential $Q_k$:** Because $i_k = \log_3 Q_k + O(1) = \frac{k\log(4k/e)}{\log 3} + O(1)$ and $18 \le k_{\nu+1}/k_\nu \le 19$,
  $$
  \frac{i_{k_{\nu+1}}}{i_{k_\nu}}
  = \frac{k_{\nu+1}}{k_\nu}\left(1 + \frac{\log(k_{\nu+1}/k_\nu)}{\log(4 k_\nu/e)} + O\left(\frac{1}{k_\nu \log k_\nu}\right)\right)
  \le 19 + O\left(\frac{1}{\log k_\nu}\right)
  = 19 + o(1),
  $$
  because the additive $\log 19$ in $\log k_{\nu+1} = \log k_\nu + \log(k_{\nu+1}/k_\nu)$ is divided by $\log(4 k_\nu/e) \to \infty$. On $[i_{k_\nu}, i_{k_{\nu+1}}]$, the covered fraction $|S \cap [1, N]|/N$ strictly increases across the active block $[i_{k_\nu}+1, i_{k_\nu}+L_\nu]$ (once $|S \cap [1, i_{k_\nu}]| < i_{k_\nu}$, which holds for all $\nu \ge 2$) and strictly decreases across the gap $[i_{k_\nu}+L_\nu, i_{k_{\nu+1}}]$, so local minima occur only at block starts $N = i_{k_{\nu+1}}$. Retaining just the single completed block $\nu$ of length $L_\nu = (\frac{1}{5} + o(1)) i_{k_\nu}$ gives
  $$
  \liminf_{N \to \infty} \frac{|S \cap [1, N]|}{N}
  = \liminf_{\nu \to \infty} \frac{|S \cap [1, i_{k_{\nu+1}}]|}{i_{k_{\nu+1}}}
  \ge \liminf_{\nu \to \infty} \frac{(1/5 + o(1)) i_{k_\nu}}{(19 + o(1)) i_{k_\nu}}
  = \frac{1}{95}.
  $$
  Prescribing all zeros on $S$ forces digit-0 density $1$ on blocks $[i_{k_\nu}+1, i_{k_\nu}+L_\nu]$ of length $\sim \frac{1}{5} i_{k_\nu}$, whereas prefix zero density $Z(N)/N \to 1/3$ would force $(Z(i_{k_\nu}+L_\nu) - Z(i_{k_\nu}))/L_\nu \to (\frac{6}{5}\cdot\frac{1}{3} - \frac{1}{3})/(1/5) = 1/3$, precluding simple ternary normality of $2y$. Verified.

---

## 3. Audit of §§1–5 dependencies, margins, endpoints, and exponents

### 3.1 · §1 quantifiers and the $\beta = 0.30 \to 0.29$ verification

- **Cut scale $T$:** $i_k \ge 0$ least with $q \le 6 T$ ($T = 2\cdot 3^{i_k}$) gives $i_2 = 0, T = 2 \in [7/6, 7/2)$ at $k = 2$ ($q = 7$), and for all $k \ge 3$ ($q \ge 71 > 12$), $i_k \ge 1$ and $2T < q \le 6T \implies q/6 \le T < q/2$.
- **Numerical example defect and repair (line 22):**
  | Parameter tuple $(\alpha, \gamma, \delta, \beta)$ | Undiscounted 1st sum $2\alpha+2\gamma+\delta+\beta$ | Discounted 1st sum $2\alpha+2\gamma+\delta+\beta\log_3 2$ | 2nd sum $3\beta+4\gamma+\delta$ | Status against `< 1/2` and `< 1` |
  |---|---:|---:|---:|---|
  | Proposed $(1/10, 0, 1/10, 3/10)$ | $3/5 = 0.60 > 1/2$ | $0.30 + 0.30\log_3 2 \approx 0.48927893 < 1/2$ | $9/10 + 0 + 1/10 = \mathbf{1}$ | **Fails** strict 2nd inequality (`1 < 1` false) |
  | Repaired $(1/10, 0, 1/10, 29/100)$ | $59/100 = 0.59 > 1/2$ | $0.30 + 0.29\log_3 2 \approx 0.48296963 < 1/2$ | $87/100 + 0 + 1/10 = \mathbf{97/100}$ | **Passes** all conditions strictly |

  Exact rational/integer certificate for the repaired tuple: $3/10 + (29/100)\log_3 2 < 1/2 \iff 29 \ln 2 < 20 \ln 3 \iff 2^{29} < 3^{20}$, which holds since $2^{29} = 536{,}870{,}912 < 3{,}486{,}784{,}401 = 3^{20}$; and $3(29/100) + 1/10 = 97/100 < 1$.

### 3.2 · §2 continuants, open/equal-tail endpoints, and transition asymptotics

- **Continuant interval (lines 27–36):** $\begin{pmatrix}A & B \\ C & H\end{pmatrix} = \prod_{t=k-1,\dots,j}\begin{pmatrix}0 & 1 \\ 1 & a_t\end{pmatrix}$ has determinant $(-1)^m$ and maps $(Q'_{j-1}, Q'_j)^T$ to $(r, q)^T$. Inverting gives $Q'_{j-1} = (-1)^m(H r - B q)$ and $Q'_j - Q'_{j-1} = (-1)^m((A+B)q - (C+H)r)$, so $0 < Q'_{j-1} < Q'_j$ holds if and only if $r$ lies strictly between $q B / H$ and $q(A+B)/(C+H)$, with width $W = q/(H(C+H))$. At $m = k - 1$ ($j = 1$), the initialized row has $Q_0 = Q_1 = 1$ ($u = 1$), placing $r_e$ exactly on the second endpoint $q(A+B)/(C+H)$, matching line 36 and `check.py` line 35.
- **Lattice and unit counts (lines 38–43):** Open-interval count $\lceil (h - r_e)/M \rceil - \lfloor (l - r_e)/M \rfloor - 1$ equals $1$ iff $r_e - M \le l$ and $r_e + M \ge h$, in particular when $W \le M$. Sieving divisors of $q$ with $\gcd(M, q) = 1$ yields $(W/M)\varphi(q)/q + O(\tau(q))$. Ordering prime factors $p_1 < \dots < p_\omega$ of $q$ gives $p_i \ge i+1$, so $\varphi(q)/q \ge \prod_{i=1}^\omega \frac{i}{i+1} = \frac{1}{\omega+1} \ge \frac{1}{1+\log_2 q}$.
- **Stirling and sharp threshold (lines 44–48):** Since $2^n \prod_{t=1}^{n-1}(2t+1) = (2n)!/n!$, $\prod_{t=1}^{n-1}(4t+2) = \frac{(2n)!}{2\cdot n!}$, and $Q_{t+1}/(a_t Q_t) = 1 + O(t^{-2})$ gives $\log Q_n = n\log(4n/e) + O(1)$. From $q = H Q_j + C Q_{j-1}$ with $0 \le C \le H$ and $0 < Q_{j-1} \le Q_j$, we have $q/(2 Q_j) \le H \le q/Q_j$ and $H \le C + H \le 2H$, whence $Q_j^2/(2q) \le W \le 4 Q_j^2/q$, i.e. $|\log W - (2\log Q_j - \log q)| \le \log 4$ uniformly for all $1 \le j \le k$. Substituting $j = \theta k + c k/\log k + o(k/\log k)$ with $\theta = (1+\gamma)/2 \in [1/2, 1)$ gives $2\log Q_j = 2\theta k\log k + 2\theta k\log(4/e) + 2\theta k\log\theta + 2ck + o(k)$, so subtracting $(1+\gamma)\log Q_k + o(k) = 2\theta k\log k + 2\theta k\log(4/e) + o(k)$ yields $\log(W/M) = 2k(c + \theta\log\theta) + o(k)$ exactly. At $M = 1, m = \lfloor k/2 \rfloor$ ($\theta = 1/2, c = 0$), $\log W = -(\log 2)k + o(k) \to -\infty$, giving eventual uniqueness.

### 3.3 · §3 numerator signs, positivity, single rectangle, and Shparlinski refutation

- **Parity, mod-3 cycle, and trit-1 equivalence (line 52):** $Q_{t+1} \equiv Q_{t-1} \pmod 2$ keeps $Q_t$ odd; modulo $3$, $a_1, \dots, a_6 \equiv 0, 1, -1, 0, 1, -1$ produces $(Q_0, \dots, Q_5) \equiv (1, 1, 1, -1, -1, -1)$ and $(Q_6, Q_7) \equiv (1, 1)$, confirming $\gcd(Q_t, 6) = 1$ for all $t \ge 0$. From $Q_{k-1} E_k - E_{k-1} Q_k = 2(-1)^{k-1} = 2(-1)^{k+1} = d$, we get $r_e E_k \equiv d \pmod q$. Under $6 s 3^i < Q_{k+1}$ (which forces $k \ge 2, q \ge 7$), $|s 3^i e - s 3^i E_k/q| < \frac{2 s 3^i}{q Q_{k+1}} < \frac{1}{3q}$, while $A = s 3^i E_k \bmod q$ satisfies $\gcd(A, q) = 1$ and $3 \nmid q$, so $A/q$ lies at distance $\ge 1/(3q)$ from $\{0, 1/3, 2/3, 1\}$. Thus $\{s 3^i e\} \in (1/3, 2/3) \iff q < 3A < 2q$.
- **Positivity and strict increase of backward numerators (lines 56–60):** With $p/q \ge 5/2$, $|x' - p/q| < \frac{2}{(4k+2)q^2} \le \frac{1}{245}$ ($k \ge 2$) gives $x' > 2$. For every $t \ge j-1$, $t+1 \ge j$ implies $Q'_{t+1} > Q'_{j-1} \ge 1$, so $Q'_{t+1} \ge 2$ and $|E'_t - Q'_t x'| < 2/Q'_{t+1} \le 1$. Hence $E'_t > Q'_t x' - 1 > 1 \implies E'_t \ge 2 > 0$, and $E'_{t+1} - E'_t > (Q'_{t+1} - Q'_t)x' - 2 \ge x' - 2 > 0$. This confirms strict positivity and increase of $E'_t$ all the way down to $j-1$.
- **Shparlinski counterexample and Kloosterman rectangle (lines 62–80):** At odd prime $p$, $I = \{2, \dots, p\}$ ($X = p-1$) and variable intervals $J_x = \{x^{-1} \bmod p,\ (x^{-1} \bmod p) + 1\}$ ($Y = 2$) yield $p - 2$ solutions to $x y \equiv 1 \pmod p$ versus main term $\frac{p-1}{p} \cdot \frac{2(p-1)}{p} < 2$, refuting the variable-translate print of equation (10) in Shparlinski, *Modular Hyperbolas* v4, pp. 13–14. For fixed intervals $I, J$, expanding both indicators over $(-q/2, q/2] \cap \mathbb{Z}$ and applying Iwaniec–Kowalski Cor. 11.12 ($|S(u, c_0 v; q)| \le \tau(q)\sqrt{q\gcd(u, c_0 v, q)}$ with $\gcd(c_0, q) = 1$ and $q$ odd) bounds $u \ne 0$ by $\tau(q)\sqrt{q}\left(\sum_{u \ne 0} \frac{\sqrt{\gcd(u,q)}}{|u|}\right) O(1+\log q) = O(q^{1/2+o(1)})$ and $u = 0, v \ne 0$ symmetrically, leaving $\varphi(q) X Y / q^2 + O(q^{1/2+o(1)})$.

### 3.4 · §4 missing-trit Fourier product and Ramanujan zero mode

- **Cosine product and shifted 3-way lift (lines 85–91):** Writing $W/3^b = \sum_{t=1}^b d_t 3^{-t}$, a free digit $d_t \in \{0, 2\}$ contributes $|\frac{1 + e^{-4\pi i n / 3^t}}{2}| = |\cos(2\pi n / 3^t)|$. Lifting $r \bmod 3^{t-1}$ to $r + \theta_0 + j\cdot 3^{t-1}$ ($j \in \{0, 1, 2\}$, arbitrary real shift $\theta_0$) shifts earlier phases $u < t$ by $2\pi j \cdot 3^{t-1-u} \in 2\pi\mathbb{Z}$ (preserving $|\cos|$) and evaluates the $t$-th cosine at $\phi_0 + 2\pi j/3$, whose three values sum to $0$ and therefore satisfy $\sum_{j=0}^2 |\cos(\phi_0 + 2\pi j/3)| \le 2$. Grouping $h \in \mathbb{Z}$ modulo $B$ (so $\nu = h/B = n + h_0/B$ has common shift $\theta_0 = h_0/B$) immediately gives $\sum_{h \in \mathbb{Z}} |\widehat F(h)| \ll B \cdot 3^{b-f} 2^f$ with decay $(1 + |h|/(BP))^{-A}$.
- **Ramanujan sum in both divisor regimes (lines 98–104):** From $c_q(n) = \sum_{a \mid \gcd(q,n)} a \mu(q/a)$, $|c_q(n)| \le \sum_{a \mid q, a \mid n} a$. For each $a \mid q$:
  - if $a \le 3^L$, then $a \sum_{h \ge 1} (1 + h a / 3^L)^{-2} \le a(1 + 3^L/a) \le 2\cdot 3^L$;
  - if $a > 3^L$, then $a \sum_{h \ge 1} (1 + h a / 3^L)^{-2} < a \sum_{h \ge 1} (3^L/(ha))^2 = \frac{\pi^2}{6}\frac{3^{2L}}{a} < \frac{\pi^2}{6} 3^L$.
  Thus $\sum_{n \ne 0} |\widehat G(n) c_q(n)| \ll \tau(q) 3^L$ unconditionally, and $2\alpha + \gamma + \beta\log_3 2 < 1/2 \implies \beta < \frac{1}{2\log_3 2} \approx 0.7925 < 1$ ensures $3^L = o(q^{1-\epsilon})$, making both errors $o((X/q)\varphi(q))$ and cylinder margin $\frac{1}{4\cdot 3^L} > \frac{1}{q}$ eventually.

### 3.5 · §5 Diophantine denominator estimate, joint lift, sumset packing, and retained prefix

- **Continued-fraction lower bound (lines 118–121 — Defect 2 detail and self-contained repair):** For $k \ge 3$, $r_e/q = [0; a_{k-1}, \dots, a_2, a_1 + 1]$ has partial quotients $\le \max(4k - 2, 7) = 4k - 2$. Let $p_0/q_0 = 0/1, \dots, p_s/q_s = r_e/q$ be its convergents, and for $0 < b < q$ take the first $i \ge 1$ with $q_i > b$, so $q_{i-1} \le b < q_i \le (4k - 1) q_{i-1}$. In the unimodular $\mathbb{Z}$-basis $(q_{i-1}, p_{i-1}), (q_i, p_i)$ (determinant $p_i q_{i-1} - p_{i-1} q_i = (-1)^{i-1}$), the continued-fraction tail writes $(q, r_e) = \alpha(q_i, p_i) + \beta(q_{i-1}, p_{i-1})$ with integers $\alpha \ge 1$ and $0 \le \beta \le \alpha$ ($\beta = 0$ if $i = s$), while $(b, a) = u(q_{i-1}, p_{i-1}) + v(q_i, p_i)$ with $u, v \in \mathbb{Z}$. Because $0 < u q_{i-1} + v q_i < q_i$ and $q_{i-1}, q_i > 0$, either $v = 0, u \ge 1$ or $u, v$ are nonzero with opposite signs; in both cases $|b r_e - a q| = |\alpha u - \beta v| = \alpha|u| + \beta|v| \ge \alpha$. Since $q = \alpha q_i + \beta q_{i-1} \le \alpha(q_i + q_{i-1}) \le 4k\,\alpha\,q_{i-1} \le 4k\,\alpha\,b$, we obtain
  $$
  |b r_e - a q| \ge \frac{q}{4k\,b} \quad (k \ge 3), \qquad \text{and for } k = 2\ (r_e/q = 1/7),\quad |b - 7a| \ge 1 \ge \frac{7}{7b} > \frac{q}{(8k+4)b}.
  $$
  Thus line 119's bound $q/((8k+4)b)$ holds with a factor $> 2$ to spare (confirmed exhaustively on $2 \le k \le 6$: minimum of $|b r_e - a q| \cdot (8k+4)b / q$ is $2.3577\dots$, and minimum of $|b r_e - a q| \cdot 4kb / q$ on $3 \le k \le 6$ is $1.0881\dots$). As noted in §0, the author's inline `q' > 2b` triangle-inequality proof drops the $1/2$ from $1 - b/q' > 1/2$ (proving $q/((16k-4)b)$ instead), which has zero effect on line 128's $q^{1 - 2\sigma - c(1+\sigma) - o(1)}$.
- **Elimination and denominator words (lines 123–137):** All exponents in $|u' v q' - R u v' q| \ll q^{\sigma+\rho+c(1+\sigma+\rho)+o(1)}$ and $b = u' v B \le q^{2\sigma+c(1+\sigma)+o(1)}$ check out; $3\sigma + \rho < 1$ permits small $c > 0$ with $3\sigma + \rho + c(2 + 2\sigma + \rho) < 1$. In the denominator-word corollary ($n = \lceil \log_3 q \rceil$), $3^{n-1} < q < 3^n$ and $q/6 \le 2\cdot 3^{i_k} < q/2$ ($k \ge 2$) imply $n - i_k \in \{2, 3\}$, so $3^{n-i_k} \in \{9, 27\}$ is indeed a bounded positive integer.
- **Joint CRT lift and sumset bound (lines 138–163):** For $y_0 \equiv M^{-1} p \pmod q$ and $M a \equiv E_k \pmod q$, writing $p = E_k + M(y_0 - a + m_0 q)$ gives $\frac{y_0}{q} + m_0 = c + \frac{W_D + z'}{s M 3^D}$ with $B = sM \ge 12$ and $c = a/q + (5 - s E_k/q)/(sM)$. Because $0 < (W_D + z')/(s M 3^D) < 1/(sM) \le 1/12 < 1$, at most one integer $m_0$ exists for each $y_0 \bmod q$, pinning $\lfloor 2p/q \rfloor = 5$ uniquely. With $H_0 = q^\eta s M 3^D$, $N_0 = q^\eta 3^L$, and $J = \lfloor q^\eta / 3 \rfloor$, differences in the $J$-fold sumset $J\cdot S$ have coordinates $\le 2 J H_0 \le \frac{2}{3} q^\eta H_0 < q^\eta H_0$ and $\le 2 J N_0 < q^\eta N_0$, strictly inside the $q^\eta$-enlarged box. Nonresonance on that enlarged box holds for $n_* = 0$ since $q^{2\eta} s M 3^D = q^{\gamma + \delta + 2\eta + o(1)} < q$ (as $\gamma + \delta \le 3\beta + 4\gamma + \delta < 1 - 12\eta$), and for $n_* \ne 0$ with $v = |n_*|M \le q^{2\eta} 3^L M \le q^{\beta+\gamma+3\eta} = q^\sigma$ and $|h_*| \le q^{2\eta} s M 3^D \le q^{\delta+\gamma+3\eta} = q^\rho$ whenever $3\beta + 4\gamma + \delta + 12\eta < 1$. Lexicographic ordering on $\mathbb{Z}^2$ gives $|J\cdot S_{a_0}| \ge J(|S_{a_0}| - 1) + 1$, and injectivity into $a_0 \mathbb{Z} / q\mathbb{Z}$ gives $a_0(|S_{a_0}| - 1) < q/J$, bounding nonzero in-box pairs by $\tau(q) q / J = q^{1-\eta+o(1)} = o(\varphi(q))$.
- **Retained initialized errors (lines 164–167):** For the true sequence $b_t = 2/(Q_t Q_{t+1})$, even at $t = 0$ ($Q_0 = Q_1 = 1, Q_2 = 7$) we have $b_{t+1}/b_t = Q_t / Q_{t+2} \le 1/7$ (and $\le 1/71$ for $t \ge 1$), giving slack $> \frac{6}{7} b_{t+1} > \frac{1}{2} b_{t+1} \ge q^{-2\lambda - o(1)}$ uniformly on $0 \le t \le \lambda k$, which absorbs $|x' - e| < 3^{-D}/2 = q^{-\delta+o(1)}$ whenever $0 < 2\lambda < \delta$.

---

## 4. Summary ledger

| Section / Claim | Evidence label | Verdict | Action for `T2/proof.md` |
|---|---|---|---|
| §1 Interval width $W = q^{1-2\alpha+o(1)}$ & unit transition (§2) | `Paper proof` | **Accepted** | None |
| §1 One-block word & discounted omission realization (§§3–4) | `Paper proof` + `External input` (Kloosterman) | **Accepted** | None |
| §1 Two-block realization & numerical example $(\alpha,\gamma,\delta,\beta)$ | `Paper proof` + `External input` (Kloosterman) | **Theorem accepted; example repaired** | **Required (line 22):** Replace $\beta = 3/10$ by $\beta = 29/100$ (and undiscounted sum $3/5$ by $59/100$), since $\beta = 3/10, \delta = 1/10, \gamma = 0$ hits $3\beta + 4\gamma + \delta = 1$ |
| §3 Refutation of Shparlinski v4 variable-translate (10) | `Paper proof` + `Finite certificate` | **Accepted** | None |
| §5 CF bound $\|b r_e - a q\| \ge q/((8k+4)b)$ & nonresonance | `Paper proof` | **Accepted** (minor inline proof polish) | **Optional (lines 119–121):** Change $(8k+4)b$ to $16kb$ for the `q' > 2b` argument, or state the $q_i > b$ unimodular-basis step giving $q/(4kb)$ ($k \ge 3$) |
| §6 Two-anchor rigidity & one-anchor resolution test | `Paper proof` (using `Kernel-verified` Euler bounds) | **Accepted** | None |
| §7 Fixed-orbit upper bound $O_y(\log(2K))$ ($y \in (5/2,3)\setminus\{e\}$) | `Paper proof` (using `Kernel-verified` Euler bounds; no Kloosterman) | **Accepted** | None |
| §7 Fixed-orbit attainment ($\Omega(\log K)$ anchors, lower density $\ge 1/95$) | `Paper proof` + `External input` (Kloosterman) | **Accepted** | None |
