# Phase 49 · Lane W1-D · Consecutive-Gap Linear-Shift Recurrence, Unconditional Single-Digit Recurrence, and Sharp Two-Gap Obstructions for $\alpha_{3,5}$ in Base 6

Let $x = \alpha_{3,5} = \sum_{i \ge 1} (5^i 3^{5^i})^{-1}$ be the classical Stoneham constant, read in base $6$. At level $k \ge 1$, put $q = q_k = 5^k$, $D_k = q_k 3^{q_k}$, $A_1 = 1$, $A_{k+1} = 1 + 5 \cdot 3^{4 q_k} A_k$, $P_k = A_k / D_k$, $s_k = \min\{s \in \mathbb{N} : 6^s \ge D_k\}$, and $g_k = q_k - s_k$. The **pre-clearing gap** at level $k$ is the shift interval $[s_k, q_k)$ of length $g_k \sim (\log_6 2) q_k \approx 0.38685\,q_k$, where the digit at shift $n$ is $\lfloor 6\{6^n x\}\rfloor$. For a prescribed base-6 digit $d \in \{0,1,2,3,4,5\}$ or digit pair $P \in \{\{0,1\},\{2,3\},\{4,5\}\}$, let $C_k(d)$ or $C_k(P)$ count its occurrences at shifts $s_k \le n < q_k$.

**Baseline and novelty.** Prior to Phase 49, all unconditional positive digit-frequency results for $\alpha_{3,5}$ in base $6$ (**GF-365**: full-prefix $D^+ \le \frac{5}{4}\log_6 2 < 1/2$, lower word frequency $\ge \rho / 6^L$) came exclusively from the *cleared* periodic windows $[q_{k-1}, s_k)$. Inside the pre-clearing gaps $[s_k, q_k)$, **GF-418** and **GF-444** established unbounded digit changes and the absence of macroscopic repeated factors ($R_{\max}(k) = o(q_k)$, using Schlickewei's $p$-adic Subspace Theorem as external input), while **GF-446** and **GF-453** (**BA-220**) proved that level-wise matched models can omit any prescribed digit pair $\{0,1\}$, $\{2,3\}$, or $\{4,5\}$ on $[s_k, q_k - r_k)$ (or all of $[s_k, q_k)$ at $r = 0$) while satisfying all shallow matched residue data and the full cross-clearance repeat exclusion of **GF-444**. Consequently, even whether a single specified base-6 digit or digit pair occurs in infinitely many actual pre-clearing gaps was explicitly **Open** (Phase 47 W1-A2 §6.2; **GF-445**; **GF-453**).

Here we exploit the **consecutive-level numerator recurrence** $A_{k+1} = 1 + 5 \cdot 3^{4q_k} A_k$ together with the 5-adic congruence $\rho_{k+1} \equiv \rho_k \pmod{q_k}$ to establish both:
1. **Unconditional, elementary, effective syndetic occurrence** of **every single base-6 digit** $d \in \{0,1,2,3,4,5\}$ and **every digit pair** $\{0,1\}, \{2,3\}, \{4,5\}$ (and $\ge 3$ occurrences of each pair inside a single gap infinitely often) on the actual pre-clearing gaps $[s_k, q_k)$ of $\alpha_{3,5}$, with **zero external inputs** (not even the Subspace Theorem); and
2. **Two proved two-gap obstructions** showing that neither the **GF-445** two-level quintic $\Phi_k$ on matched dyadic fibres nor the single-step linear-shift *difference* congruence alone can rule out simultaneous pair omission on two consecutive gaps ($L = 2$), together with a countermodel audit reconciling **GF-453**/**BA-220** and isolating why bulk gap density ($\limsup_k C_k / g_k > 0$, $\liminf_k C_k / g_k > 0$) remains **Open**.

**Evidence labels.** *Paper proof*: proved here elementarily by hand (no external theorems). *Finite certificate*: exact integer replay in [`scripts/phase49_d_stoneham_twogap_neon.py`](../../scripts/phase49_d_stoneham_twogap_neon.py) (zero floats, zero true division, zero `assert`, byte-identical stdout and exit code $0$ under `python -B` and `python -B -O`). *Barrier*: a proved limitation on a class of arguments. *Open*: not settled. Finite digit counts on small levels are finite measurements only. Cross-provider AI review is not independent human peer review.

---

## 0. Summary of Main Results

| Result | Scope & Evidence | Quantitative Conclusion |
|---|---|---|
| **Theorem 1** (Consecutive-gap linear-shift recurrence & least period) | Paper proof; elementary, no external input | For every $k \ge 1$ and $1 \le m \le g_k$, $5\xi_{k+1} \equiv \xi_k - a_k + C_{m,k} \pmod{6^m}$ with $a_k = (\rho_{k+1}-\rho_k)/5^k \in \{0,1,2,3,4\}$ (the $k$-th base-5 digit of $\omega = -\zeta_4/4 \in \mathbb{Z}_5$) and $C_{m,k} = 5^{-k}(2^{5^{k+1}}-2^{5^k}) \bmod 6^m$. On $5^k \ge m$, $C_{m,k}$ has **least positive period** $P(m) = 1$ ($C_{m,k} \equiv 192 \pmod{6^m}$) for $m \le 3$ and $P(m) = 2 \cdot 3^{m-3}$ for every $m \ge 4$. At arbitrary offset $0 \le r \le g_k - m$, $5v_{k+1}(r) \equiv v_k(r) + \kappa_{k,r} + c_{\mathrm{mid}}(k,r,m) \pmod{6^m}$ with $\kappa_{k,r} \in \{-4,\dots,1\}$. |
| **Theorem 2** (All-phase bounded-gap occurrence for every digit pair) | Paper proof + Finite certificate; elementary, effective, no external input | For **all** $k \ge 2$ (and for every $\omega \in \mathbb{Z}_5$), every **10** consecutive gaps hit $\{4,5\}$, every **13** consecutive gaps hit $\{0,1\}$, and every **10** consecutive gaps hit $\{2,3\}$ **even within their last 7 base-6 digits** $[q_j - 7, q_j)$ (at $m=5$: every $17, 15, 15$ gaps in last $5$ digits; at $m=6$: every $12, 13, 11$ gaps in last $6$ digits). |
| **Theorem 3** (Syndetic occurrence for every single base-6 digit $d \in \{0,\dots,5\}$) | Paper proof + Finite certificate; elementary, effective, no external input | For every single digit $d \in \{0,1,2,3,4,5\}$ and every $k \ge 3$ with $k \equiv 3 \pmod{4374}$, at least one gap in $[k, k + t_d]$ ($t_d = 78, 92, 95, 75, 91, 108$ for $d = 0,\dots,5$) contains $d$ **within its last 10 base-6 digits** $[q_j - 10, q_j)$. Hence every single base-6 digit occurs in infinitely many actual pre-clearing gaps with uniform bounded gap $\le 4374 + t_d \le 4482$ between consecutive hitting levels. |
| **Theorem 4** (Carry-coupled multi-hit guarantee) | Paper proof + Finite certificate; elementary, effective, no external input | Using $27$ disjoint $6$-digit blocks in $[q_j - 162, q_j)$ at $k \equiv 4 \pmod{2 \cdot 3^{159}}$, for every pair $P \in \{\{0,1\},\{2,3\},\{4,5\}\}$, infinitely many (syndetically many) single actual pre-clearing gaps satisfy $C_k(P) \ge 3$ even inside their last $162$ digits. |
| **Theorem 5** (Two-gap obstructions & countermodel audit) | Paper proof (Barrier) | **(a)** Under the **GF-445** two-level quintic $\Phi_k$ on matched dyadic fibres, incrementing skeleton $c_j \mapsto c_j + 1$ ($j \ge 2$) shifts output skeleton $c'_j$ by $+1 \pmod 3$; hence depth-$r=1$ two-gap omitting unit pairs exist for every $k \ge 2$ and every pair $P$, and full-gap ($r=0$) pairs exist whenever $c_1^* \ne c_{\mathrm{fix}}$ (e.g., all 3 pairs at $k=2,3,6,9,11,12$). **(b)** Under the single-step linear-shift *difference* congruence $5w_1 \equiv w_0 - a + C_{m,k} \pmod{6^m}$ alone (dropping both absolute endpoint dictionaries, matched fibres, quintic, and fixed next suffix), at least $2^m$ solutions $(w_0,w_1) \in \mathcal{O}_m(P)^2$ exist for every $k, m, a, P$. **(c)** Fixed-depth `GF-453`(a) models ($r_k = \min(r_0, g_k)$) preserve every edge through $m = r_0$ while keeping $C_k(P) \le r_0$, obstructing $\limsup C_k / g_k > 0$ from fixed-depth suffixes. |
| **Open** | Open | $\limsup_k C_k / g_k > 0$, $\liminf_k C_k / g_k > 0$, $\limsup_k C_k = \infty$, $D^-(\alpha_{3,5}; 6) > 0$, and simple normality (**GF-414**). |

---

## 1. Exact Consecutive-Gap Linear-Shift Recurrence and Least Period

Recall from **GF-445** (Phase 47 W1-A2 Lemma 1.1 and Theorem 1.3; W2-A Proposition 5.1) that for every $k \ge 1$:
- $A_k \equiv (q_k - 1)/4 \pmod{q_k}$, and $A_1 = 1$ while $A_k \equiv 1 \pmod{3^{4 q_k / 5}}$ for every $k \ge 2$.
- Setting $N_k = \lfloor 2^{q_k} A_k / q_k \rfloor$, $\rho_k = (2^{q_k} A_k) \bmod q_k \in [0, q_k)$, and $\xi_k = N_k \bmod 6^{g_k}$, the base-6 digits of $\alpha_{3,5}$ on the pre-clearing gap $[s_k, q_k)$ are **identically** the $g_k$ base-6 digits of $\xi_k$ (from most significant at shift $s_k$ to least significant at shift $q_k - 1$). The tail guard $0 < 6^{q_k}(x - P_k) < 2 \cdot 6^{q_k}/(5 q_k 3^{5 q_k}) < 1/q_k$ holds for all $k \ge 1$ because $12 \cdot 6^{q_k} < 5 \cdot 3^{5 q_k}$ (already at $q_1 = 5$, $12 \cdot 6^5 = 93{,}312 < 5 \cdot 3^{25}$).
- For every $k \ge 1$ ($q_k = 5^k \ge 5$), we have $2^{q_k} \ge 6 q_k$, so $6^{q_k - 1} = (2^{q_k}/6) 3^{q_k} \ge q_k 3^{q_k} = D_k$, which gives $s_k \le q_k - 1$ and hence $g_k = q_k - s_k \ge 1$. In the opposite direction, $6^{q_k/5} = 2^{q_k/5} 3^{q_k/5} < 3^{q_k} < q_k 3^{q_k} \le 6^{s_k}$ gives $s_k > q_k / 5$ and hence $1 \le g_k < 4 q_k / 5 < q_k$ for **every** $k \ge 1$.
- Hence $2^{g_k} \mid 2^{q_k}$ and $3^{g_k} \mid (A_k - 1)$ for all $k \ge 1$, giving the exact gap dictionary congruence:
  $$
  q_k \xi_k + \rho_k \equiv 2^{q_k} \pmod{6^{g_k}} \qquad (\forall\, k \ge 1). \tag{1}
  $$

**Theorem 1 (Exact Consecutive-Gap Linear-Shift Identity and Least Period; Paper proof).**
1. *(Exact 5-adic step.)* For every $k \ge 1$, $\rho_k = (-2^{q_k - 2}) \bmod q_k$ satisfies $16 \rho_k^2 + 1 \equiv 0 \pmod{q_k}$ and $\rho_{k+1} \equiv \rho_k \pmod{q_k}$. Thus there is a unique integer $a_k \in \{0, 1, 2, 3, 4\}$ (the $k$-th base-5 digit of the 5-adic integer $\omega = -\zeta_4 / 4 \in \mathbb{Z}_5$, where $\zeta_4^2 = -1$ and $\zeta_4 \equiv 2 \pmod 5$) such that
   $$
   \rho_{k+1} = \rho_k + a_k q_k. \tag{2}
   $$
2. *(Full-gap linear-shift recurrence.)* For every $k \ge 1$ and every $1 \le m \le g_k$,
   $$
   5 \xi_{k+1} \equiv \xi_k - a_k + C_{m, k} \pmod{6^m}, \qquad C_{m, k} := 5^{-k}\big(2^{5^{k+1}} - 2^{5^k}\big) \bmod 6^m. \tag{3}
   $$
   In particular, at $m = 1$ the last gap digits $d_1(k) = \xi_k \bmod 6$ satisfy $d_1(k) + d_1(k+1) \equiv a_k \pmod 6$.
3. *(Carry-coupled offset-$r$ slice recurrence.)* For every $k \ge 1$, $m \ge 1$, and offset $0 \le r \le g_k - m$, write the length-$m$ base-6 slice at positions $[q_k - r - m, q_k - r)$ as $v_k(r) := \lfloor \xi_k / 6^r \rfloor \bmod 6^m$ and $c_{\mathrm{mid}}(k, r, m) := \lfloor C_{r+m, k} / 6^r \rfloor \bmod 6^m$. Then there exists an integer carry $\kappa_{k, r} \in \{-4, -3, -2, -1, 0, 1\}$ such that
   $$
   5 v_{k+1}(r) \equiv v_k(r) + \kappa_{k, r} + c_{\mathrm{mid}}(k, r, m) \pmod{6^m}. \tag{4}
   $$
4. *(Exact least period of $C_{m, k}$.)* Fix $m \ge 1$ and let $k_{\min}(m) := \min\{k \ge 1 : 5^k \ge m\}$ (note $g_k \ge m$ automatically implies $5^k > g_k \ge m$, so $k \ge k_{\min}(m)$). On $k \ge k_{\min}(m)$:
   - If $m \in \{1, 2, 3\}$, then $C_{m, k} \equiv 192 \pmod{6^m}$ is **constant** (least positive period $P(m) = 1$: values $0, 12, 192$ for $m = 1, 2, 3$).
   - If $m \ge 4$, then $C_{m, k}$ is purely periodic in $k$ with **least positive period** $P(m) = 2 \cdot 3^{m-3}$.

*Proof.*
**(1)** Since $4 A_k \equiv -1 \pmod{q_k}$ and $q_k = 5^k \ge 5$, we have $4 \rho_k \equiv 4 \cdot 2^{q_k} A_k \equiv -2^{q_k} \pmod{q_k}$, so $\rho_k \equiv -2^{q_k - 2} \pmod{q_k}$ because $\gcd(4, q_k) = 1$. Since $\varphi(5^{k+1}) = 4 \cdot 5^k = 4 q_k$, Euler's theorem gives $2^{4 q_k} \equiv 1 \pmod{5 q_k}$, whence
$$
\rho_{k+1} \equiv -2^{5 q_k - 2} = -2^{q_k - 2} \cdot 2^{4 q_k} \equiv -2^{q_k - 2} \pmod{5 q_k}.
$$
Reducing modulo $q_k$ gives $\rho_{k+1} \equiv \rho_k \pmod{q_k}$. Because $0 \le \rho_k < q_k$ and $0 \le \rho_{k+1} < 5 q_k$, the quotient $a_k = (\rho_{k+1} - \rho_k)/q_k$ lies in $\{0,1,2,3,4\}$. Moreover $v_5(2^{2 \cdot 5^k} + 1) = v_5(5) + v_5(5^k) = k + 1$ by LTE at $p = 5$ (and $2^{5^k} \equiv 2 \pmod 5$), giving $16 \rho_k^2 + 1 \equiv 2^{2 q_k} + 1 \equiv 0 \pmod{q_k}$.

**(2)** Since $q_k^4 \ge 625 > 30$, we have $6^{s_{k+1}} < 6 D_{k+1} = 30 q_k 3^{5 q_k} < q_k^5 3^{5 q_k} = D_k^5 \le 6^{5 s_k}$, so $s_{k+1} < 5 s_k$ and thus $g_{k+1} > 5 g_k > g_k \ge m$ for all $k \ge 1$. Therefore (1) holds modulo $6^m$ at both $k$ and $k + 1$:
$$
q_k \xi_k + \rho_k \equiv 2^{q_k} \pmod{6^m}, \qquad 5 q_k \xi_{k+1} + \rho_{k+1} \equiv 2^{5 q_k} \pmod{6^m}.
$$
Subtracting the first from the second and substituting $\rho_{k+1} - \rho_k = a_k q_k$ yields $q_k (5 \xi_{k+1} - \xi_k + a_k) \equiv 2^{5 q_k} - 2^{q_k} \pmod{6^m}$. Multiplying by $q_k^{-1} = 5^{-k} \pmod{6^m}$ gives (3). At $m = 1$, $5 \equiv -1 \pmod 6$ and $C_{1, k} = 0$, giving $d_1(k) + d_1(k+1) \equiv a_k \pmod 6$.

**(3)** Set $u_k = \xi_k \bmod 6^r$, $u_{k+1} = \xi_{k+1} \bmod 6^r$, and $c_{\mathrm{low}} = C_{r+m, k} \bmod 6^r$. Applying (3) at depth $r + m \le g_k$ gives
$$
5\big(u_{k+1} + 6^r v_{k+1}(r)\big) \equiv \big(u_k + 6^r v_k(r)\big) - a_k + \big(c_{\mathrm{low}} + 6^r c_{\mathrm{mid}}(k, r, m)\big) \pmod{6^{r+m}}.
$$
Rearranging shows $6^r \mid (u_k - 5 u_{k+1} - a_k + c_{\mathrm{low}})$, so $\kappa_{k, r} := (u_k - 5 u_{k+1} - a_k + c_{\mathrm{low}})/6^r \in \mathbb{Z}$ satisfies (4). Using $0 \le u_k, u_{k+1}, c_{\mathrm{low}} \le 6^r - 1$ and $0 \le a_k \le 4$:
$$
-5 \cdot 6^r + 1 = -5(6^r - 1) - 4 \le u_k - 5 u_{k+1} - a_k + c_{\mathrm{low}} \le 2(6^r - 1) < 2 \cdot 6^r,
$$
forcing $-4 \le \kappa_{k, r} \le 1$.

**(4)** For $5^k \ge m$, both $2^{5^k}$ and $2^{5^{k+1}}$ are multiples of $2^m$ (indeed $v_2(2^{5^{k+1}} - 2^{5^k}) = 5^k$), so $C_{m, k} \equiv 0 \pmod{2^m}$. It remains to determine the periodicity of $C_{m, k}$ modulo $3^m$.
- *Case $m \le 3$:* Let $E = 5^k$ (odd). Writing $2^E = -(1 - 3)^E \equiv 3E - 1 \pmod 9$ and $2^{4E} - 1 = (1 + 3)^{2E} - 1 \equiv 6E + 9\binom{2E}{2} = 6E + 9E(2E - 1) \pmod{27}$, we obtain modulo $27$:
  $$
  2^{5E} - 2^E = 2^E(2^{4E} - 1) \equiv (3E - 1)\big(6E + 9E(2E - 1)\big) \equiv 18E^2 - 6E - 18E^2 + 9E = 3E \pmod{27}.
  $$
  Dividing by $E = 5^k$ gives $C_{3, k} \equiv 3 \pmod{27}$ for all $k \ge 1$. Combined with $C_{3, k} \equiv 0 \pmod 8$ ($5^1 \ge 3$), CRT gives $C_{3, k} = 192 \pmod{216}$, hence $C_{2, k} = 12$ and $C_{1, k} = 0$.
- *Upper bound ($P(m) = 2 \cdot 3^{m-3}$ is a period for $m \ge 4$):* Put $P = 2 \cdot 3^{m-3}$, $E = 5^k$, and $E' = 5^{k+P} = 5^P E$. By LTE at $p = 3$, $v_3(5^P - 1) = v_3(5^2 - 1) + v_3(3^{m-3}) = m - 2$, and $5^P - 1$ is even; write $5^P - 1 = 2 \cdot 3^{m-2} w$ with $3 \nmid w$. For every nonzero term with $2 \le j \le 3^{m-2}$ and $m \ge 4$, $v_3\!\left(\binom{3^{m-2}}{j} 3^j\right) = (m - 2) + j - v_3(j) \ge m$ (check $j = 2$: $m$; $j = 3$: $m$; $j \ge 4$: $j - v_3(j) \ge 3 > 2$). Therefore $(1 + 3)^{3^{m-2}} \equiv 1 + 3^{m-1} \pmod{3^m}$, whence $2^{E'} = 2^E (1 + 3)^{3^{m-2} w E} \equiv 2^E(1 + 3^{m-1} w E) \pmod{3^m}$ and $2^{5E'} \equiv 2^{5E}(1 + 3^{m-1} w \cdot 5E) \pmod{3^m}$. Subtracting gives
  $$
  2^{5E'} - 2^{E'} \equiv (2^{5E} - 2^E) + 3^{m-1} w E \big(5 \cdot 2^{5E} - 2^E\big) \equiv (2^{5E} - 2^E) + 2 \cdot 3^{m-1} w E \pmod{3^m},
  $$
  since $2^{5E} \equiv 2^E \equiv 2 \pmod 3$. On the other hand, $5^P(2^{5E} - 2^E) = (2^{5E} - 2^E) + 2 \cdot 3^{m-2} w (2^{5E} - 2^E)$, and $2^{5E} - 2^E \equiv 3E \pmod 9$ yields the identical term $2 \cdot 3^{m-1} w E \pmod{3^m}$. Dividing by $E'$ proves $C_{m, k+P} = C_{m, k}$.
- *Lower bound (minimality for all $m \ge 4$, following the divided-difference argument recorded in cross-provider review `r-d-stoneham-review-astra.md`):* Let $T \ge 1$ be any period of $C_{m, k}$ on $k \ge k_{\min}(m)$. At $m = 4$, the six residues of $C_{4, k} \bmod 81$ for $k = 1, \dots, 6$ are $(30, 3, 3, 57, 57, 30)$, which has least period $6$; by reduction, $6 \mid T$ (in particular $2 \mid T$) for every $m \ge 4$. For odd positive $X$, set $F(X) = (2^{5X} - 2^X)/X = (-(1-3)^{5X} + (1-3)^X)/X$. Expanding both binomials to degree $5E'$ (where $E = 5^k$, $E' = 5^{k+T}$), after cancelling $X$ every term of index $n \ge 4$ has polynomial coefficients of 3-adic valuation $\ge n - v_3(n!) \ge 3$ (check $n=4$: $3$; $n=5$: $4$; $n=6$: $4$; $n \ge 7$: $n - \lfloor(n-1)/2\rfloor \ge 4$), while the $n = 1, 2, 3$ terms reduce coefficientwise modulo $27$ (in $\mathbb{Z}_{(3)}[X]$) to $12 + 18 X^2$. With $h = E' - E = (5^T - 1) E$ (so $3 \mid h$ since $2 \mid T$, while $3 \nmid E$), the divided difference satisfies
  $$
  \frac{F(E') - F(E)}{h} \equiv 18(2E + h) \pmod{27},
  $$
  whose 3-adic valuation is exactly $2$. Hence $v_3(F(E') - F(E)) = 2 + v_3(h) = 2 + v_3(5^T - 1) = 3 + v_3(T)$ by LTE at $p = 3$ (for even $T$). Since $F(E') \equiv F(E) \pmod{3^m}$, we must have $3 + v_3(T) \ge m$, i.e. $3^{m-3} \mid T$. Combined with $2 \mid T$, this forces $2 \cdot 3^{m-3} \mid T$, proving that $P(m) = 2 \cdot 3^{m-3}$ is the exact least positive period. (The occurrence proofs in Theorems 2–4 need only the upper bound that $P(m)$ is a period.) ∎

*Remark (universality over $\mathbb{Z}_5$).* Neither Theorem 1(2)–(4) nor the finite-automaton arguments in Theorems 2–4 ever use the quadratic identity $16\rho_k^2 + 1 \equiv 0 \pmod{q_k}$ beyond $a_k \in \{0,1,2,3,4\}$. Consequently, Theorems 2–4 hold identically for the synthetic sequence $\xi_k(\omega) := ((2^{5^k} - (\omega \bmod 5^k)) 5^{-k}) \bmod 6^{g_k}$ associated to **every** 5-adic integer $\omega \in \mathbb{Z}_5$.

---

## 2. Unconditional Bounded-Gap Occurrence for Every Digit Pair

Fix an omitted digit pair $P \in \{\{0,1\}, \{2,3\}, \{4,5\}\}$ and a suffix width $m \ge 1$. Let $\mathcal{O}_m(P) \subset \mathbb{Z}/6^m\mathbb{Z}$ be the $4^m$-element set of residues whose $m$ base-6 digits (padded with leading zeros to width $m$) all lie outside $P$.

**Automaton reduction (Paper proof).** Fix $m \in \{5, 6, 7\}$ (so $g_k \ge g_2 = 7 \ge m$ for **every** $k \ge 2$). Let $P(m) = 2 \cdot 3^{m-3}$ be the period from Theorem 1(4), and for each phase $p_0 \in \{0, \dots, P(m)-1\}$ define the exact forward reachable avoiding sets $S_t(p_0) \subseteq \mathcal{O}_m(P)$ inductively by $S_0(p_0) = \mathcal{O}_m(P)$ and
$$
S_{t+1}(p_0) := \Big\{ 5^{-1}\big(w - a + C_{m, 2 + p_0 + t}\big) \bmod 6^m : w \in S_t(p_0),\ a \in \{0, 1, 2, 3, 4\} \Big\} \cap \mathcal{O}_m(P).
$$
By induction on $t$ using Theorem 1(2), if there exist $t + 1$ consecutive levels $k, k+1, \dots, k+t$ (with $k \ge 2$ and $k \equiv 2 + p_0 \pmod{P(m)}$) all omitting $P$ on their last $m$ gap digits, then $\xi_{k+t} \bmod 6^m \in S_t(p_0)$. Therefore, if $S_t(p_0) = \emptyset$, at most $t$ consecutive gaps starting in phase $p_0$ can avoid $P$ on their last $m$ digits, and hence **at least one** of the $t + 1$ consecutive gaps $k, k+1, \dots, k+t$ contains a digit from $P$ inside $[q_j - m, q_j)$. Setting $T_{\max}(m, P) := \max_{0 \le p_0 < P(m)} \min\{t : S_t(p_0) = \emptyset\}$, **every** block of $T_{\max}(m, P) + 1$ consecutive pre-clearing gaps starting at any $k \ge 2$ contains at least one occurrence of $P$ in its last $m$ digits.

*Width heuristic vs actual core vanishing:* Under an independence heuristic for a single transition of width $m$, the expected per-step branching factor is $5 \cdot (4/6)^m = 5 \cdot (2/3)^m$, which first falls below $1$ at width **$m = 4$** ($5 \cdot 16 / 81 = 80/81 < 1$; note this *width* heuristic is distinct from the *number-of-levels* heuristic discussed in §5.2). Because successive base-6 carries are correlated, the deterministic core at $m = 4$ is still nonempty, and the exact core first vanishes across all phases at width **$m = 5$**. Exhaustive exact integer evaluation of $S_t(p_0)$ over **all** $P(m)$ phases (`scripts/phase49_d_stoneham_twogap_neon.py`, Section 3) proves:

**Theorem 2 (Uniform Bounded-Gap Occurrence for All Three Digit Pairs; Paper proof + Finite certificate, elementary, effective, no external input).** For **every** integer $k \ge 2$:
1. *(Last $5$ digits, $m = 5$, $P(5) = 18$.)* Every $17$ consecutive pre-clearing gaps contain $\{4,5\}$, every $15$ contain $\{0,1\}$, and every $15$ contain $\{2,3\}$ inside $[q_j - 5, q_j)$.
2. *(Last $6$ digits, $m = 6$, $P(6) = 54$.)* Every $12$ consecutive pre-clearing gaps contain $\{4,5\}$, every $13$ contain $\{0,1\}$, and every $11$ contain $\{2,3\}$ inside $[q_j - 6, q_j)$.
3. *(Last $7$ digits, $m = 7$, $P(7) = 162$.)* Every **$10$** consecutive pre-clearing gaps contain $\{4,5\}$, every **$13$** contain $\{0,1\}$, and every **$10$** contain $\{2,3\}$ inside $[q_j - 7, q_j)$.

| Width $m$ | Period $P(m)$ | Valid range | $T_{\max}$ for $\{4,5\}$ (first worst phase) | $T_{\max}$ for $\{0,1\}$ (first worst phase) | $T_{\max}$ for $\{2,3\}$ (first worst phase) | Guaranteed hit window |
|---|---|---|---|---|---|---|
| $5$ | $18$ | all $k \ge 2$ | $16$ ($p_0 = 9$) | $14$ ($p_0 = 8$) | $14$ ($p_0 = 2$) | $17, 15, 15$ gaps |
| $6$ | $54$ | all $k \ge 2$ | $11$ ($p_0 = 36$) | $12$ ($p_0 = 8$) | $10$ ($p_0 = 10$) | $12, 13, 11$ gaps |
| $7$ | $162$ | all $k \ge 2$ | $9$ ($p_0 = 21$) | $12$ ($p_0 = 62$) | $9$ ($p_0 = 20$) | **$10, 13, 10$ gaps** |

*Note on $k = 1, 2$:* Direct evaluation gives gap $1$ = `0` (`hist=[1,0,0,0,0,0]`) and gap $2$ (`g_2 = 7`) has `hist=[3,3,0,1,0,0]`, so gaps $k = 1$ and $k = 2$ actually **both** omit $\{4, 5\}$ in $\alpha_{3,5}$; from $k = 3$ (`g_3 = 45`, `hist=[10,6,3,6,13,7]`) and $k = 4$ (`g_4 = 238`, `hist=[35,39,44,43,37,40]`) onward, all six digits appear in our measured levels.

---

## 3. Unconditional Syndetic Occurrence for Every Single Base-6 Digit

For a **single** forbidden digit $d \in \{0,1,2,3,4,5\}$, $|\mathcal{O}_m(\{d\})| = 5^m$, so the width heuristic $5 \cdot (5/6)^m$ first drops below $1$ at $m = 9$ ($5^{10}/6^9 \approx 0.969$) and reaches $0.808$ at $m = 10$. Storing all $P(10) \cdot 5^{10}$ states is unnecessary for two elementary reasons:
1. **Single-phase syndeticity:** Fixing one starting phase $k \equiv k_0 \pmod{P(m)}$ ($k_0 = 3$, where $g_3 = 45 \ge 10$ and $P(10) = 2 \cdot 3^7 = 4374$), if no $t + 1$ consecutive avoiding gaps exist starting at $k_0 \pmod{P(10)}$, then for **every** $n \ge 0$ the block $[3 + 4374 n, 3 + 4374 n + t]$ contains a hitting gap. Since every interval of $4374 + t$ consecutive integers $\ge 3$ contains such a block (the least $3 + 4374 n \ge K$ satisfies $3 + 4374 n \le K + 4373$, so $3 + 4374 n + t \le K + 4373 + t$), every single digit hits with uniform bounded gap $\le 4374 + t$.
2. **Sound progressive-lifting over-approximation (Paper proof):** Define a nondecreasing sequence of moduli $m_0 \le m_1 \le \dots \le m_T$ (here $m = 6 \to 7 \to 8 \to 9 \to 10$) and sets $\widetilde{S}_t \subseteq \mathcal{O}_{m_t}(\{d\})$ starting from $\widetilde{S}_0 = \mathcal{O}_{m_0}(\{d\})$:
   - Whenever $m$ increases from $m$ to $m + 1$ before step $t$, replace $\widetilde{S}$ by its full allowed lift $\{x + b \cdot 6^m : x \in \widetilde{S},\ b \in \{0,\dots,5\} \setminus \{d\}\}$.
   - At step $t \to t + 1$ at modulus $m$, set $\widetilde{S}_{t+1} = \{5^{-1}(w - a + C_{m, k_0 + t}) \bmod 6^m : w \in \widetilde{S}_t,\ a \in \{0,\dots,4\}\} \cap \mathcal{O}_m(\{d\})$.

   *Soundness:* Suppose $(\xi_{k}, \xi_{k+1}, \dots, \xi_{k+T})$ all avoid digit $d$ on their last $m_T$ digits with $k \equiv k_0 \pmod{P(m_T)}$ and $k \ge 3$ (so $g_k \ge 45 \ge m_T$). We verify by induction on $t$ that $\xi_{k+t} \bmod 6^{m_t} \in \widetilde{S}_t$: at $t = 0$ this is trivial; on lifting $m \to m + 1$, since $\xi_{k+t} \bmod 6^{m+1}$ reduces modulo $6^m$ to $\xi_{k+t} \bmod 6^m \in \widetilde{S}_t$ and its $(m+1)$-th digit is $\ne d$, it belongs to the lifted set; and on each transition, Theorem 1(2) at modulus $6^{m}$ plus $C_{m, k+t} = C_{m, k_0 + t}$ (since $P(m) \mid P(m_T)$) places $\xi_{k+t+1} \bmod 6^m$ in $\widetilde{S}_{t+1}$. Hence $\widetilde{S}_T = \emptyset$ **strictly implies** that no $T + 1$ consecutive gaps starting at $k \equiv k_0 \pmod{P(m_T)}$ can all avoid digit $d$ on their last $m_T$ digits.

Executing this exact integer over-approximation (`scripts/phase49_d_stoneham_twogap_neon.py`, Section 4) with schedule $(6, 8) \to (7, 10) \to (8, 12) \to (9, 25) \to (10, 90)$ kills **all six** single digits at $m = 10$:

**Theorem 3 (Unconditional Syndetic Occurrence of Every Single Base-6 Digit; Paper proof + Finite certificate, elementary, effective, no external input).** For **every** single base-6 digit $d \in \{0, 1, 2, 3, 4, 5\}$ and every $n \ge 0$, at least one pre-clearing gap among $[3 + 4374 n,\ 3 + 4374 n + t_d]$ contains digit $d$ inside its last $10$ base-6 digits $[q_j - 10, q_j)$, where:

| Single digit $d$ | Terminal modulus $m$ | Period $P(10)$ | Killing step $t_d$ (from $k \equiv 3$) | Uniform bounded gap ($\forall\,k \ge 3$) |
|---|---|---|---|---|
| $0$ | $10$ | $4374$ | $78$ | $\le 4452$ consecutive gaps |
| $1$ | $10$ | $4374$ | $92$ | $\le 4466$ consecutive gaps |
| $2$ | $10$ | $4374$ | $95$ | $\le 4469$ consecutive gaps |
| $3$ | $10$ | $4374$ | $75$ | $\le 4449$ consecutive gaps |
| $4$ | $10$ | $4374$ | $91$ | $\le 4465$ consecutive gaps |
| $5$ | $10$ | $4374$ | $108$ | $\le 4482$ consecutive gaps |

In particular, every single base-6 digit $d \in \{0,1,2,3,4,5\}$ occurs in infinitely many actual pre-clearing gaps $[s_k, q_k)$ of $\alpha_{3,5}$ (with positive lower density $\ge 1/(4374 + t_d)$ of hitting levels $k$). ∎

---

## 4. Carry-Coupled Disjoint-Offset Multi-Hit Guarantee

To obtain **multiple** guaranteed occurrences inside a *single* gap, we apply Theorem 1(3) across $J$ disjoint $m$-digit blocks at offsets $r_j = j m$ ($0 \le j < J$). On each block $[q_k - r_j - m, q_k - r_j)$, the slice $v_k(r_j)$ satisfies $5 v_{k+1}(r_j) \equiv v_k(r_j) + \kappa_{k, r_j} + c_{\mathrm{mid}}(k, r_j, m) \pmod{6^m}$ with $\kappa_{k, r_j} \in \{-4, -3, -2, -1, 0, 1\}$. For digit pairs $P$ at $m = 6$, the carry-coupled width heuristic is $6 \cdot (2/3)^6 = 384/729 \approx 0.527 < 1$. If for a common starting phase $k \equiv k_0 \pmod{P(Jm)}$ (with $g_{k_0} \ge Jm$) every block $0 \le j < J$ dies in at most $L$ steps under all $6$ carries $\kappa \in \{-4, \dots, 1\}$, then across the $L + 1$ consecutive gaps $k, \dots, k + L$ each of the $J$ disjoint blocks contributes at least $1$ occurrence of $P$, so $\sum_{i=0}^{L} C_{k+i}(P) \ge J$, and by pigeonhole at least one gap in $[k, k + L]$ satisfies $C_{k+i}(P) \ge \lceil J / (L + 1) \rceil$.

Evaluating $J = 27$ disjoint $6$-digit blocks (last $162$ digits; valid for all $k \equiv 4 \pmod{2 \cdot 3^{159}}$ since $g_4 = 238 \ge 162$) in Section 5 of the script gives:

**Theorem 4 (Multi-Hit Guarantee in a Single Gap; Paper proof + Finite certificate, elementary, effective, no external input).** For every $n \ge 0$ and $k = 4 + 2 \cdot 3^{159} n$:
- Among the $10$ consecutive gaps $[k, k + 9]$, at least one gap contains **$\ge 3$** occurrences of $\{4, 5\}$ inside its last $162$ digits (worst offset step $L = 9$, $\lceil 27 / 10 \rceil = 3$).
- Among the $13$ consecutive gaps $[k, k + 12]$, at least one gap contains **$\ge 3$** occurrences of $\{0, 1\}$ inside its last $162$ digits (worst offset step $L = 12$, $\lceil 27 / 13 \rceil = 3$).
- Among the $11$ consecutive gaps $[k, k + 10]$, at least one gap contains **$\ge 3$** occurrences of $\{2, 3\}$ inside its last $162$ digits (worst offset step $L = 10$, $\lceil 27 / 11 \rceil = 3$). ∎

---

## 5. Two-Gap Obstructions and Countermodel Audit against GF-453 / BA-220

We now establish two explicit two-gap existence barriers proving that **two** consecutive gaps ($L = 2$) cannot rule out simultaneous pair omission using either (a) the **GF-445** two-level quintic $\Phi_k$ on matched dyadic fibres alone, or (b) the single-step linear-shift *difference* congruence (3) alone (without the absolute endpoint dictionaries). We then audit **GF-453** / **BA-220** against Theorems 1–4.

### 5.1 Two-Gap Obstruction for the GF-445 Quintic $\Phi_k$

Recall from **GF-445** (Phase 47 W2-A Proposition 5.1) the cross-level quintic $\Phi_k(w) := ((q_k w + \rho_k)^5 - \rho_{k+1})(5 q_k)^{-1} \pmod{6^{g_k}}$ on the matched dyadic fibre $q_k w + \rho_k \equiv 0 \pmod{2^{g_k}}$ and unit locus $3 \nmid (q_k w + \rho_k)$. Write base-6 digits from the least significant end ($j = 1, \dots, g_k$) as $d_j = p_j + 2 c_j$ with parity $p_j \in \{0,1\}$ and skeleton $c_j \in \{0,1,2\}$.

**Lemma 5.1 (Triangular Skeleton-Shift Lemma; Paper proof).** Fix $k \ge 2$ and any $w \in [0, 6^{g_k})$ with $q_k w + \rho_k \equiv 0 \pmod{2^{g_k}}$ and $3 \nmid (q_k w + \rho_k)$. Let $w' = \Phi_k(w) \bmod 6^{g_k}$ with digits $d'_j = p'_j + 2 c'_j$. Then:
1. *(Linearized skeleton shift for $j \ge 2$.)* Conditioned on digits $1, \dots, j - 1$ of $w$, both parities $p_j$ and $p'_j$ are fixed, and as $c_j$ varies over $\{0, 1, 2\}$ (with higher digits refilled dyadically if needed), the output skeleton $c'_j$ satisfies
   $$
   c'_j \equiv c_j + \delta_j \pmod 3,
   $$
   where $\delta_j \in \mathbb{Z}/3\mathbb{Z}$ depends only on digits $1, \dots, j - 1$ of $w$.
2. *(Involution on $\mathbb{Z}/3\mathbb{Z}$ and restriction at $j = 1$.)* At $j = 1$, $p_1 = \rho_k \bmod 2$ and $p'_1 = \rho_{k+1} \bmod 2$ are fixed. Define the affine involution $f_k : \mathbb{Z}/3\mathbb{Z} \to \mathbb{Z}/3\mathbb{Z}$ by
   $$
   f_k(c) := (\sigma_k - c) \bmod 3, \qquad \sigma_k := (p_1 + p'_1 - a_k) \bmod 3,
   $$
   which has unique fixed point $c_{\mathrm{fix}} \equiv -\sigma_k \pmod 3$. The unit condition $3 \nmid (q_k(p_1 + 2 c_1) + \rho_k)$ restricts the input domain of $f_k$ to $\{0,1,2\} \setminus \{c_1^*\}$, where $c_1^* \equiv p_1 + (-1)^k \rho_k \pmod 3$, and for every unit skeleton $c_1 \ne c_1^*$ we have $c'_1 = f_k(c_1)$. (Note: when $c_1^* \ne c_{\mathrm{fix}}$, the restricted domain $\{0,1,2\} \setminus \{c_1^*\}$ is not $f_k$-invariant, as the non-fixed unit maps to $c_1^*$.)

*Proof.* **(1)** Fix digits $1, \dots, j - 1$ of $w$. Since $q_k w + \rho_k \equiv 0 \pmod{2^j}$, the parity $p_j$ is forced, and $5 q_k w' + \rho_{k+1} \equiv (q_k w + \rho_k)^5 \equiv 0 \pmod{2^j}$ forces $p'_j$ independently of $c_j$. Any dyadically admissible lower prefix extends upwards by successively choosing the forced parity and any skeleton. Replacing $c_j$ by $c_j + 1$ adds $\Delta = 2 \cdot 6^{j-1} = 2^j 3^{j-1}$ to $w$, adding $q_k \Delta$ to $y = q_k w + \rho_k$. Since $j \ge 2$ implies $2(j - 1) \ge j$,
$$
(y + q_k \Delta)^5 \equiv y^5 + 5 y^4 q_k \Delta \pmod{3^j}.
$$
Dividing by $5 q_k$ (invertible mod $3^j$) gives $w'_1 - w' \equiv y^4 \Delta \equiv \Delta = 2^j 3^{j-1} \pmod{3^j}$, because $3 \nmid y$ implies $y^4 \equiv 1 \pmod 3$ by Fermat's little theorem. Since $w'_1$ and $w'$ agree modulo $6^{j-1}$ and share parity $p'_j$, we also have $w'_1 - w' \equiv 2(c'_{1,j} - c'_j) 6^{j-1} = (c'_{1,j} - c'_j) 2^j 3^{j-1} \pmod{6^j}$. Cancelling $2^j 3^{j-1} \bmod 3^j$ gives $c'_{1,j} - c'_j \equiv 1 \pmod 3$.

**(2)** At $j = 1$, $y = q_k(p_1 + 2 c_1) + \rho_k \equiv (-1)^k(p_1 - c_1) + \rho_k \pmod 3$, which vanishes iff $c_1 \equiv p_1 + (-1)^k \rho_k = c_1^* \pmod 3$. Since $y^5 \equiv y \pmod 3$ for all $y$, $5 q_k(p'_1 + 2 c'_1) + \rho_{k+1} \equiv q_k(p_1 + 2 c_1) + \rho_k \pmod 3$. Substituting $5 \equiv -1 \pmod 3$, $2 \equiv -1 \pmod 3$, and $\rho_{k+1} - \rho_k = a_k q_k$, and dividing by $q_k$ gives $-(p'_1 - c'_1) + a_k \equiv p_1 - c_1 \pmod 3$, i.e. $c'_1 \equiv \sigma_k - c_1 = f_k(c_1) \pmod 3$. ∎

**Theorem 5(a) (Two-Gap Quintic Obstruction; Paper proof, Barrier).** Fix $k \ge 2$ and any two-symbol skeleton alphabets $A, B \subset \{0,1,2\}$ ($|A| = |B| = 2$, corresponding to omitting any prescribed digit pairs on gaps $k$ and $k+1$ respectively).
1. At every digit $j \ge 2$, since $|A| = |B| = 2$, the pigeonhole principle gives $|(A + \delta_j) \cap B| \ge 1$. Hence for **every** $k \ge 2$ and **every** pair $P \in \{\{0,1\},\{2,3\},\{4,5\}\}$, there exists a depth-$r=1$ two-gap unit pair $(w_k, w_{k+1})$ matching the dyadic fibres, $3 \nmid (q_k w_k + \rho_k)$, the true last digit of $\xi_k$ (hence also of $\xi_{k+1}$), and the exact **GF-445** quintic $w_{k+1} \equiv \Phi_k(w_k) \pmod{6^{g_k}}$, while omitting $P$ on the entire free intervals $[s_k, q_k - 1)$ and $[s_{k+1}, q_{k+1} - 1)$ (the upper $g_{k+1} - g_k$ digits of $w_{k+1}$ are unconstrained by $\Phi_k \bmod 6^{g_k}$ and extended inductively by forced parity and any allowed skeleton in $B$).
2. At zero freeze depth ($r = 0$, omitting $P$ on **all** of $[s_k, q_k)$ and $[s_{k+1}, q_{k+1})$), a full-gap two-level omitting unit quintic pair exists **if and only if** either $c_1^* \ne c_{\mathrm{fix}}$ (when $(c_{\mathrm{fix}}, c_{\mathrm{fix}})$ omits either non-fixed symbol and the allowed non-fixed pair $(u, c_1^*)$ omits $c_{\mathrm{fix}}$, so all three pairs work; verified e.g. at $k = 2, 3, 6, 9, 11, 12$) or $c_1^* = c_{\mathrm{fix}}$ and the forbidden skeleton equals $c_{\mathrm{fix}}$ (when the two allowed inputs exchange under $f_k$ and avoid a common forbidden symbol iff it is $c_{\mathrm{fix}}$; the other two skeletons are blocked purely at $j = 1$, verified e.g. at $k = 4, 5, 7, 8, 10$).

*Remark (three-gap extinction at $k = 3$).* For three consecutive levels $(w_k, \Phi_k(w_k), \Phi_{k+1}(\Phi_k(w_k)))$, the independence branching heuristic drops from $3 \cdot (2/3)^2 = 4/3 > 1$ to $3 \cdot (2/3)^3 = 8/9 < 1$. At $k = 3$, exhaustive prefix-tree verification in Section 2 of the script confirms **zero** three-gap unit quintic survivors, extinguishing at depths $j = 1, 6, 1$ for forbidden pairs $\{0,1\}, \{2,3\}, \{4,5\}$ respectively.

### 5.2 Two-Gap Obstruction for the Single-Step Difference Congruence Alone

Observe carefully the difference between imposing *both* absolute endpoint dictionaries (1) at levels $k$ and $k + 1$ versus imposing only their **difference congruence** (3). Writing candidate suffixes as $w_i \equiv \xi_{k+i} + e_i \pmod{6^m}$ ($i \in \{0, 1\}$):
- Requiring *both* original endpoint congruences $q_k w_0 + \rho_k \equiv 2^{q_k} \pmod{6^m}$ and $5 q_k w_1 + \rho_{k+1} \equiv 2^{5 q_k} \pmod{6^m}$ forces $e_0 \equiv e_1 \equiv 0 \pmod{6^m}$, pinning both suffixes uniquely to the true words $(\xi_k, \xi_{k+1}) \bmod 6^m$.
- Differencing those two equations to form (3) retains only the **single-step difference congruence** $5 w_1 \equiv w_0 - a + C_{m, k} \pmod{6^m}$ (equivalently $5 e_1 \equiv e_0 \pmod{6^m}$ when $a = a_k$), which imposes neither absolute endpoint dictionary, nor the matched dyadic fibres, nor the quintic $\Phi_k$, nor the actual next-gap suffix.

The following theorem proves that this single-step difference congruence **alone** never rules out two-gap pair omission:

**Theorem 5(b) (Two-Gap Difference-Congruence Obstruction; Paper proof, Barrier).** For every $k \ge 1$, every $1 \le m \le g_k$, every $a \in \{0,1,2,3,4\}$, and every omitted digit pair $P \in \{\{0,1\},\{2,3\},\{4,5\}\}$, the single-step difference congruence
$$
5 w_1 \equiv w_0 - a + C_{m, k} \pmod{6^m}
$$
has **at least $2^m$** solutions $(w_0, w_1) \in \mathcal{O}_m(P)^2$. (These solutions are counted for the difference congruence alone; no claim is made that they satisfy either absolute endpoint dictionary, the matched dyadic fibres, the quintic, or the actual next-gap suffix.)

*Proof.* Let $D = \{0,1,2,3,4,5\} \setminus P$ ($|D| = 4$). For every residue $s \in \mathbb{Z}/6\mathbb{Z}$, $|D \cap (s - D)| \ge |D| + |s - D| - 6 = 2$ (equivalently, $(x, y) \mapsto (5y - x) \bmod 6 = -(x + y) \bmod 6$ covers $\mathbb{Z}/6\mathbb{Z}$ with multiplicities $(2,2,3,4,3,2)$ for $D = \{0,1,2,3\}$, $(3,4,3,2,2,2)$ for $\{2,3,4,5\}$, and $(3,2,2,2,3,4)$ for $\{0,1,4,5\}$). Construct $(w_0, w_1)$ inductively from digit $j = 0$ to $m - 1$: given partial sums $w_0^{(j)}, w_1^{(j)} \in [0, 6^j)$ matching $C_{m, k} - a \pmod{6^j}$, the incoming remainder $(C_{m,k} - a - (5 w_1^{(j)} - w_0^{(j)}))/6^j \bmod 6$ is matched modulo $6$ by at least $2$ distinct pairs $(x_j, y_j) \in D \times D$. Distinct digit lifts yield distinct pairs $(w_0, w_1) \in \mathcal{O}_m(P)^2$, giving at least $2^m$ solutions. ∎

*Heuristic note on longer chains ($L \ge 3$):* Treating digit restrictions across $L$ successive levels as independent gives a heuristic expected survivor count in $\mathcal{O}_m(P)^L$ of $4^m \cdot 5^{L-1} \cdot (4/6)^{(L-1)m} = 5^{L-1} \cdot \big(4(2/3)^{L-1}\big)^m$, whose exponential base $4(2/3)^{L-1}$ first falls below $1$ at $L = 5$ ($64/81 < 1$, versus $8/3, 16/9, 32/27$ for $L = 2, 3, 4$). **This $L = 5$ crossover is purely heuristic** (the deterministic recurrence has correlated carry restrictions); it provides neither a proof of survival for all cases at $L = 3, 4$ nor an extinction proof at $L = 5$. What is proved rigorously is $L = 2$ survival for the difference congruence (Theorem 5(b)) and extinction at $L = 10$–$17$ across all phases (Theorem 2).

### 5.3 Countermodel Audit against GF-453 / BA-220

Testing Theorems 1–4 against the Phase 48 **GF-453** / **BA-220** omitting models gives an exact reconciliation:
1. **Single-level vs multi-row `GF-453`(b) ($r = 0$, full-gap omission):**
   - For a **single-level** Phase 48 translate $x'_k = x + z_k / 3^{q_k}$ at level $k$ (which preserves the *true* next gap $\xi_{k+1}$, so $e_{k+1} = 0$), the edge congruence (3) modulo $6^m$ holds iff $e_k := 2^{q_k} z_k \equiv 0 \pmod{6^m}$, i.e., iff $3^m \mid z_k$. Thus every nontrivial $r = 0$ translate with $3^5 \nmid z_k$ violates (3) modulo $6^5$ against the true next gap (verified in script Section 2D at $k = 3, z_3 = 1$).
   - By contrast, for a sequence assembled from **separately translated** $r = 0$ rows with errors $e_i := 2^{q_i} z_i \bmod 6^m$, the exact edge criterion for (3) modulo $6^m$ is $5 e_{k+1} \equiv e_k \pmod{6^m}$. Failure of the one-row numerator congruence $3^m \mid z_i$ does **not** force failure of a single edge: for example (pointed out in cross-provider review `r-d-stoneham-review-astra.md` and verified in script Section 2D), at $k = 3, m = 5$, canonical translation parameters $z_3 = 3, z_4 = 42$ give errors $e_3 = 4416$ and $e_4 = 7104 \pmod{7776}$, both numerators remain units modulo $3$, both violate the depth-$5$ match $3^5 \mid z_i$, yet $5 \cdot 7104 - 4416 = 31104 = 4 \cdot 7776 \equiv 0 \pmod{7776}$, preserving the single edge (3).
   - The valid **global** conclusion is proved directly by Theorem 2: any *entire* full-gap-omitting sequence across a certified window (length $10$–$17$ at $m = 5, 6, 7$) must violate at least one inter-row edge (3) inside every certified window. Because **GF-453** / **BA-220** never enforces those inter-row linear-shift edges across consecutive rows, its omission and cross-clearance repeat-exclusion results stand fully consistent with Theorems 1–4.
2. **Fixed freeze depth `GF-453`(a) ($r_k = \min(r_0, g_k)$) obstructs bulk density from fixed-depth suffixes:** For any constant $r_0 \ge 1$ (e.g. $r_0 = 10$), taking $r_k = \min(r_0, g_k)$ makes every row error divisible by $6^{r_0}$ for all $g_k \ge r_0$, so **every** inter-row edge (3) holds through depth $m = r_0$ (verified in script Section 2D at $k = 3, r_0 = 10$) while each row omits $P$ on $[s_k, q_k - r_k)$ and thus satisfies $C_k(P) \le r_0$ for all $k$. Consequently, any argument using (3) only up to a fixed depth $m \le r_0$ cannot force $C_k(P) > r_0$ and cannot establish $\limsup_k C_k(P) / g_k > 0$.
3. **A sufficient bulk condition for $\limsup_k C_k(P) / g_k > 0$:** One *sufficient* arithmetic input beyond fixed-depth suffixes is the existence of fixed integers $m, L \ge 1$ and a constant $c > 0$ such that, along infinitely many levels $k$, at least $c\,g_k$ bulk offsets $r \in [0, g_k - m]$ have killing $L$-tuples $(c_{\mathrm{mid}}(k+i, r, m))_{0 \le i < L}$ under the carry-coupled recurrence (4). Selecting a maximal disjoint subset of length-$m$ blocks loses a factor of at most $m$ (yielding $\ge (c/m) g_k$ disjoint killing blocks); pigeonhole over the $L + 1$ gaps $k, \dots, k + L$ together with $g_{k+i} = O_L(g_k)$ (as $g_{k+1}/g_k \to 5$) then gives $\limsup_k C_k(P) / g_k \ge c / (m (L + 1) 5^L) > 0$. Necessity of this particular input is not proved here, and establishing such a bulk base-6 digit property for $C_{g_k, k} = 5^{-k}(2^{5 q_k} - 2^{q_k}) \bmod 6^{g_k}$ remains **Open**.

---

## 6. Distinction of Scope: Gap Recurrence vs Bulk Gap Density vs Full-Prefix Density vs Simple Normality

To avoid any conflation of distinct properties for $\alpha_{3,5}$ in base $6$:
1. **Gap occurrence / syndetic hitting (proved here, Theorems 2–4; Paper proof + Finite certificate, elementary, zero external inputs):** Every single base-6 digit $d \in \{0,1,2,3,4,5\}$ and every digit pair $\{0,1\}, \{2,3\}, \{4,5\}$ occurs in infinitely many actual pre-clearing gaps $[s_k, q_k)$ with explicit uniform bounded gaps between consecutive hitting levels ($\le 10, 13, 10$ for pairs in the last $7$ digits; $\le 4482$ for all single digits in the last $10$ digits), and every pair achieves $C_k(P) \ge 3$ in infinitely many single gaps.
2. **Bulk gap density ($\limsup_k C_k / g_k > 0$, $\liminf_k C_k / g_k > 0$, and $\limsup_k C_k = \infty$):** Remains **Open**. Theorems 2–4 establish hits inside fixed-width terminal suffixes ($m = 7, 10, 162$) whose relative weight $m / g_k \to 0$.
3. **Full-prefix digit/word density (**GF-365**, Lean-supported paper proof):** Already proved unconditionally for all base-6 words $w$ of length $L$: $\liminf_N f_w(N) \ge \rho / 6^L$ ($\rho = 1 - \frac{5}{4}\log_6 2$) and $\limsup_N f_w(N) \ge \sigma / 6^L$ ($\sigma = 1 - \frac{1}{4}\log_3 2$). That bound comes exclusively from the cleared periodic windows $[q_{k-1}, s_k)$ and gives zero information on $[s_k, q_k)$.
4. **Simple normality and full normality (**GF-414**, Open):** Equivalent to the uniform gap-prefix equidistribution test $\max_{1 \le j \le g_k} |H_{k, d}(j) - j/6| = o(q_k)$ (and its word-length-$L$ analogue). Remains **Open**; no benchmark status changes in `docs/benchmarks/`.

---

## 7. Finite Certificate and Verification Replay

The exact verifier [`scripts/phase49_d_stoneham_twogap_neon.py`](../../scripts/phase49_d_stoneham_twogap_neon.py) (SHA-256 `95ffad1d2ba6763c6cc2859bedc7bc19d3b5a04354c649249fcdd4679c7510cf`) uses exact Python `int` arithmetic only. AST inspection confirms zero float/complex literals, zero true-division `/` operators, and zero `assert` statements (all checks raise `RuntimeError` via `check`). Running under both `python -B` and `python -B -O` produces byte-identical stdout (4,100 bytes, SHA-256 `fbd57d91856d4c5c5e4a25fb7e2d60dbeac9e6c15796775eaa83d6d2f72672c9`), empty stderr, and exit code `0` (runtime ~15 s per run).

Verified sections:
1. **Section 1 (Baseline & exact identities):** Computes levels $k = 1..5$ and runs baseline assertions at $k = 1..4$ (using level $k+1$ up to $k = 5$ as the next endpoint): verifies $12 \cdot 6^{q_k} < 5 \cdot 3^{5 q_k}$, $A_k \bmod q_k = (q_k - 1)/4$, $A_k \equiv 1 \pmod{3^{4 q_k / 5}}$ ($k \ge 2$), $\rho_k = (-2^{q_k-2}) \bmod q_k$, $16\rho_k^2 + 1 \equiv 0 \pmod{q_k}$, $N_k \bmod 6^{g_k} = \xi_k$, exact floor agreement with $P_{k+1}$ at $q_k$, $\rho_{k+1} = \rho_k + a_k q_k$, $d_1(k) + d_1(k+1) \equiv a_k \pmod 6$, full-gap linear-shift identity (3) at $m = g_k$ for $k = 1, 2, 3, 4$ ($g_k = 1, 7, 45, 238$), carry-coupled offset-$r$ identity (4) with $\kappa_{k,r} \in [-4, 1]$ at every offset $0 \le r \le g_k - 6$ for $k = 2, 3, 4$, exact minimal periods $P(1..3) = 1$ ($C_{3,k} = 192$) and $P(m) = 2 \cdot 3^{m-3}$ for $m = 4..8$, and periodicity $P(10) = 4374$ sampled across $20$ shifts (general minimality for all $m \ge 4$ is proved in Theorem 1(4)).
2. **Section 2 (Two-gap obstructions & countermodels):** Exhaustive verification of Lemma 5.1(1) on all $1{,}458$ unit elements of the $k = 2$ matched dyadic fibre ($8{,}748$ skeleton-shift checks); exact $j = 1$ involution classification for $k = 2..12$; explicit construction of two-gap quintic omitting unit pairs to the common depth $g_k$ at $k = 2, 3, 4$ ($r = 0$ where unblocked, $r = 1$ always; extension to the upper $g_{k+1} - g_k$ places is the paper argument in Theorem 5(a)); three-gap unit quintic extinction at $k = 3$ (depths $1, 6, 1$ for $\{0,1\}, \{2,3\}, \{4,5\}$); verification of Theorem 5(b) residue multiplicities $\ge 2$ and explicit full-gap ($m = g_k$) two-gap difference-congruence witnesses at $k = 2, 3, 4$ for all $3$ pairs; and **GF-453** / **BA-220** countermodel checks (single-row $r = 0$ breaks mod $6^5$ against true $\xi_4$; two-row $z_3 = 3, z_4 = 42$ preserves the single edge mod $6^5$ while both rows violate depth-$5$ match; fixed $r = 10$ preserves mod $6^{10}$).
3. **Section 3 (All-phase pair certificates, $m = 5, 6, 7$):** Exhaustive forward reachability over all $18, 54, 162$ phases for all $3$ pairs (reproducing the Theorem 2 table), plus negative control confirming fixed points $w = 0$ ($a = 0$) and $w = 6^m - 1$ ($a = 4$) survive forever when $C_{m, k}$ is replaced by $0$.
4. **Section 4 (Single-digit syndetic certificates, $m = 10$, $k_0 = 3$):** Exact progressive-lifting over-approximation $m = 6 \to 7 \to 8 \to 9 \to 10$ killing all six digits $d \in \{0,1,2,3,4,5\}$ at $t_d = 78, 92, 95, 75, 91, 108$, plus $C = 0$ fixed-point negative controls at $m = 10$.
5. **Section 5 (Carry-coupled multi-hit certificates, $m = 6$, $27$ disjoint offsets, $k_0 = 4$):** Verifies all $27$ disjoint $6$-digit offsets in $[q_k - 162, q_k)$ die in $\le 9, 12, 10$ steps for $\{4,5\}, \{0,1\}, \{2,3\}$, certifying $C_k(P) \ge 3$ in infinitely many single gaps.

### Milestone Checkpoint Card

| Item | Label | Evidence | Registry / Benchmark impact (not edited here) |
|---|---|---|---|
| Exact consecutive-gap linear-shift recurrence $5\xi_{k+1} \equiv \xi_k - a_k + C_{m,k} \pmod{6^m}$, carry-coupled offset-$r$ slice law, and least period $P(m) = 2 \cdot 3^{m-3}$ ($m \ge 4$) | Paper proof | Theorem 1; script Section 1 | Candidate new GF entry (elementary, no external input) |
| Uniform bounded-gap occurrence of every digit pair $\{4,5\}, \{0,1\}, \{2,3\}$ (every $10, 13, 10$ gaps in last $7$ digits, all $k \ge 2$) and every single base-6 digit $d \in \{0,\dots,5\}$ (every $\le 4482$ gaps in last $10$ digits, all $k \ge 3$), plus $C_k(P) \ge 3$ i.o. | Paper proof + Finite certificate | Theorems 2–4; script Sections 3–5 | Resolves specified-digit gap recurrence (Phase 47 W1-A2 §6.2; GF-453 open item); no benchmark status change |
| Two-gap obstructions for the GF-445 quintic $\Phi_k$ (Triangular Skeleton-Shift Lemma + $j=1$ involution) and the single-step linear-shift difference congruence alone ($\ge 2^m$ solutions) | Paper proof (Barrier) | Lemma 5.1, Theorem 5(a)–(b); script Section 2 | Candidate new BA entry refining **BA-220** across two consecutive levels |
| Bulk gap density $\limsup C_k / g_k > 0$, $\liminf C_k / g_k > 0$, $\limsup C_k = \infty$, $D^- > 0$, simple normality | Open | Section 5.3, Section 6 | Remains Open |

Cross-provider AI review is not independent human peer review.
