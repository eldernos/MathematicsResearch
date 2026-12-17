# Polynomial support, digit-change, and finite-state mistake bounds from a ramified prime

> Exploratory derivation. The nonlinear bounded-coefficient step in ?2 is false. [Projection](Projection.md) replaces it and supplies the accepted exponents. The worked-example table and general field claims require the qualifications in [the audit](../Reviews/Algebraic.md). See [the decision ledger](../Claims.md).

**Paper proof, self-reviewed (zero external arithmetic inputs).** Let $b \ge 2$ be an integer radix and $x \in \mathbb{R} \setminus \mathbb{Q}$ be algebraic. Suppose the number field $K = \mathbb{Q}(x)$ contains a subfield $F \subseteq K$ of degree $e = [F : \mathbb{Q}] \ge 2$ in which a prime $p \nmid b$ is totally ramified, $(p)\mathcal{O}_F = \mathfrak{p}_F^e$ with residue degree $f(\mathfrak{p}_F / p) = 1$. Equivalently (Proposition 4.1), there exists a rational polynomial $P \in \mathbb{Q}[t]$ of degree $m = \deg P \ge 1$ such that $y = P(x)$ satisfies a monic integral Eisenstein minimal polynomial $f(y) = 0$ of degree $e$ at $p$. Write
$$
P(t) = \frac{\widetilde{P}(t)}{p^r M_0}, \qquad \widetilde{P} \in \mathbb{Z}[t], \quad r \ge 0, \quad M_0 \in \mathbb{Z}_{\ge 1}, \quad p \nmid M_0,
$$
and let $q = p^{\lceil \log_p e \rceil}$ be the least power of $p$ with $q \ge e$ (so $q = p$ whenever $e \le p$).

1. **Signed support.** For every formal power series $X(z) = \sum_{j \ge 0} x_j z^j \in \mathbb{Z}[[z]]$ with bounded integer coefficients $|x_j| \le B$ and $X(1/b) = x$, the support count $S(N) = \#\{0 \le j \le N : x_j \ne 0\}$ satisfies
   $$
   \liminf_{N \to \infty} \frac{S(N)}{N^{\gamma_0}} > 0, \qquad \gamma_0 = \frac{1}{m \, q^r \, (q + e - 1)}.
   $$
2. **Adjacent digit changes.** Let $x = d_0 + \sum_{j \ge 1} d_j b^{-j}$ ($d_j \in \{0, \ldots, b-1\}$) be the ordinary base-$b$ expansion of $x$, and $T_b(N; x) = \#\{1 \le j < N : d_{j+1} \ne d_j\}$. With $r_1 = r + m \, v_p(b - 1)$,
   $$
   \liminf_{N \to \infty} \frac{T_b(N; x)}{N^{\gamma_1}} > 0, \qquad \gamma_1 = \frac{1}{m \, q^{r_1} \, (q + e - 1)}.
   $$
3. **Finite-state predictor mistakes.** Let $M = (Q, s_0, \delta, \hat d)$ be any deterministic finite-state predictor with $K_{\mathrm{st}} = |Q| \ge 1$ states reading $d_1, d_2, \ldots$ and predicting $\hat d_j = \hat d(s_{j-1}) \in \{0, \ldots, b-1\}$ before updating $s_j = \delta(s_{j-1}, d_j)$. Let $L = L(M) \ge 1$ be the least common multiple of the cycle lengths of the autonomous map $s \mapsto \delta(s, \hat d(s))$ on $Q$, and $E_M(N; x) = \#\{1 \le j \le N : d_j \ne \hat d_j\}$. With $r_L = r + m \, v_p(b^L - 1)$,
   $$
   \liminf_{N \to \infty} \frac{E_M(N; x)}{N^{\gamma_L}} > 0, \qquad \gamma_L = \frac{1}{m \, q^{r_L} \, (q + e - 1)}.
   $$

In particular, for $\sqrt[3]{2}$ (`BC-05`):
- In balanced ternary ($b = 3$, $p = 2$, $e = 3$, $q = 4$), $\liminf_{N \to \infty} W(N) / N^{1/6} \ge \sqrt[3]{2}$, and ordinary ternary changes satisfy $\liminf_{N \to \infty} T_3(N; \sqrt[3]{2}) / N^{1/24} > 0$.
- In binary ($b = 2$, $p = 3$, $e = 3$, $q = 3$), both $\{-1, 0, 1\}$-signed binary support and ordinary binary digit changes satisfy $\liminf_{N \to \infty} S(N) / N^{1/5} \ge 2^{1/5}$ and $\liminf_{N \to \infty} T_2(N; \sqrt[3]{2}) / N^{1/5} \ge 2^{1/5}$. In decimal ($b = 10$, $p = 3$), $S(N) \gg N^{1/5}$ and $T_{10}(N; \sqrt[3]{2}) \gg N^{1/45}$.
- Every base $b \ge 2$ with $6 \nmid b$ admits a power-law lower bound on signed support, digit changes, and finite-state mistakes of $\sqrt[3]{2}$ and $\sqrt{2} + \sqrt{3}$ (`BC-07`).

Conversely (Theorem 4.2), when mixed ramification above $p$ includes an unramified degree-$1$ prime ideal $\mathfrak{q} \mid p$ ($e(\mathfrak{q}/p) = f(\mathfrak{q}/p) = 1$, i.e. $K \hookrightarrow \mathbb{Q}_p$) — which occurs for **every** cubic field where $p$ divides $\Delta_K$ only once, and specifically for the plastic number $\rho$ (`BC-06`, $\rho^3 - \rho - 1 = 0$, $\Delta_K = -23$, $(23)\mathbb{Z}[\rho] = \mathfrak{p}^2 \mathfrak{q}$) — no polynomial transformation $P \in \mathbb{Q}[t]$, no branch-clearing polynomial multiple $F = h \cdot f$, and no fixed-modulus $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$ inequality in $(s_N, u_N^{(p^k)})$ can prove a superlogarithmic lower bound on $S(N)$.

No individual native digit is proved recurrent, and no permanent benchmark status changes.

---

## 1. The finite Eisenstein inequality in arbitrary degree

Let $b \ge 2$ be an integer and $p \nmid b$ be a prime. Let
$$
f(t) = t^e + c_{e-1} t^{e-1} + \cdots + c_1 t + c_0 \in \mathbb{Z}[t] \qquad (e \ge 2)
$$
be Eisenstein at $p$: $p \mid c_i$ for all $0 \le i < e$, and $p^2 \nmid c_0$. Let $q = p^k$ be the least power of $p$ satisfying $q \ge e$. For any formal series $Y(z) = \sum_{j \ge 0} Y_j z^j \in \mathbb{Z}[[z]]$, define
$$
U(z) = \frac{f(Y(z))}{1 - b z} \in \mathbb{Z}[[z]], \qquad
s_n = \#\{0 \le j \le n : Y_j \ne 0\}, \qquad
u_n = \#\{0 \le j \le n : U_j \not\equiv 0 \pmod{p^2}\}.
$$

**Theorem 1.1.** *For every $N \ge q - 1$ and $m = \lfloor (N + 1)/q \rfloor - 1 \ge 0$,*
$$
q(m + 1) \ \le\ q u_m + M_m \binom{s_N + q - e - 1}{q - e} u_N, \tag{1}
$$
*where $M_m \le \binom{s_m + e - 1}{e - 1}$, and $M_m \le \binom{s_m + e - 2}{e - 1}$ whenever $p^2 \mid c_i$ for all $1 \le i \le e - 1$. For $q = e$, read the factor $\binom{s_N - 1}{0}$ as $1$ (including when $s_N = 0$).*

*Proof.* Since $p \nmid b$, $b$ is invertible in $\mathbb{Z}/p^2\mathbb{Z}$. In $(\mathbb{Z}/p^2\mathbb{Z})[[z]]$ substitute $z/b$ for $z$, writing $A(z) = Y(z/b)$, $V(z) = U(z/b)$, and $d = 1 - z$. Then $f(A) \equiv d V \pmod{p^2}$, $\operatorname{supp}(A) \subseteq \operatorname{supp}(Y)$, and $\#\{0 \le j \le n : V_j \not\equiv 0 \pmod{p^2}\} = u_n$.

Set $t_j = [z^j] (A / d) \bmod p \in \mathbb{Z}/p\mathbb{Z}$, and let $H_j \in \{0, \ldots, p - 1\}$ be its canonical integer lift (with $H_{-1} = 0$) and $H(z) = \sum_{j \ge 0} H_j z^j \in \mathbb{Z}[[z]]$. Whenever $Y_j = 0$, we have $A_j \equiv 0 \pmod p$, so $t_j = t_{j-1}$ and hence $H_j = H_{j-1}$ in $\mathbb{Z}$. Putting $B_0 = A - d H$ in $(\mathbb{Z}/p^2\mathbb{Z})[[z]]$, we therefore have
$$
\operatorname{supp}(d H) \subseteq \operatorname{supp}(Y), \qquad
\operatorname{supp}(B_0) \subseteq \operatorname{supp}(Y), \qquad
B_0 \equiv 0 \pmod p. \tag{2}
$$

Modulo $p$, all lower coefficients $c_0, \ldots, c_{e-1}$ vanish, so $A^e \equiv d V \pmod p$ and $A \equiv d H \pmod p$. Because $q = p^k$ is a power of $p$, Frobenius in $\mathbb{F}_p[[z]]$ yields $A^q \equiv (1 - z)^q H^q \equiv (1 - z^q) H(z^q) \pmod p$. Multiplying $V \equiv A^e / d \pmod p$ by $A^{q - e}$ gives
$$
A^{q - e} V \ \equiv\ \frac{A^q}{1 - z} \ \equiv\ (1 + z + \cdots + z^{q - 1}) H(z^q) \pmod p. \tag{3}
$$
For each $0 \le j \le m$ with $H_j \ne 0$, we have $H_j \not\equiv 0 \pmod p$, so (3) has $q$ nonzero coefficients at degrees $q j, q j + 1, \ldots, q j + q - 1 \le q(m + 1) - 1 \le N$. If $q = e$, the left-hand side of (3) is $V \bmod p$, giving $q h_m \le u_N$ for $h_m = \#\{0 \le j \le m : H_j \ne 0\}$. If $q > e$ and $s_N = 0$, then $A \equiv 0$ forces $h_m = 0$ and $\binom{q - e - 1}{q - e} = 0$, so $q h_m \le 0$ holds directly. If $q > e$ and $s_N \ge 1$, the indices in $[0, N]$ of $A^{q - e}$ are sums of $q - e$ elements from $S_N = \operatorname{supp}(Y) \cap [0, N]$ ($|S_N| = s_N$), of which there are at most $\binom{s_N + q - e - 1}{q - e}$ unordered multisets. Every nonzero coefficient of $A^{q - e} V \bmod p$ up to degree $N$ therefore comes from at most $\binom{s_N + q - e - 1}{q - e} u_N$ degree pairs, proving
$$
q \, h_m \ \le\ \binom{s_N + q - e - 1}{q - e} u_N. \tag{4}
$$

Now work modulo $p^2$. From $B_0 \equiv 0 \pmod p$ we have $B_0^2 \equiv 0 \pmod{p^2}$. Since $e \ge 2$, expanding $A^e = (d H + B_0)^e$ modulo $p^2$ leaves only the first two binomial terms:
$$
A^e \ \equiv\ (d H)^e + e (d H)^{e - 1} B_0 \ =\ d \cdot (d H)^{e - 2}\bigl(e A - (e - 1) d H\bigr) \cdot H \pmod{p^2}.
$$
For each $1 \le i \le e - 1$, $p \mid c_i$ and $A^i \equiv (d H)^i \pmod p$ imply $c_i A^i \equiv c_i (d H)^i = d \cdot c_i (d H)^{i - 1} \cdot H \pmod{p^2}$. Substituting these into $c_0 + \sum_{i=1}^e c_i A^i \equiv d V \pmod{p^2}$ and dividing by the unit $d = 1 - z$ in $(\mathbb{Z}/p^2\mathbb{Z})[[z]]$ gives
$$
-\frac{c_0}{1 - z} \ \equiv\ M(z) H(z) - V(z) \pmod{p^2}, \qquad
M(z) := (d H)^{e - 2}\bigl(e A - (e - 1) d H\bigr) + \sum_{i = 1}^{e - 1} c_i (d H)^{i - 1}. \tag{5}
$$
Because $p^2 \nmid c_0$, every coefficient of $-c_0 / (1 - z) \bmod p^2$ is nonzero. By (2), every nonzero index of $M(z)$ in $[0, m]$ is a sum of $r$ elements of $S_m = \operatorname{supp}(Y) \cap [0, m]$ ($|S_m| = s_m$) for some $0 \le r \le e - 1$. Adjoining $e - 1 - r$ copies of a dummy symbol $\star$ injects these sums into $(e - 1)$-multisets drawn from $S_m \cup \{\star\}$ (size $s_m + 1$), giving $M_m := |\operatorname{supp}(M \bmod p^2) \cap [0, m]| \le \binom{s_m + e - 1}{e - 1}$. When $p^2 \mid c_1, \ldots, c_{e-1}$, only $r = e - 1$ survives in (5), giving $M_m \le \binom{s_m + e - 2}{e - 1}$ (which is $0$ if $s_m = 0$ and $e \ge 2$). Counting nonzero coefficients in $[0, m]$ in (5) yields $m + 1 \le M_m h_m + u_m$; multiplying by $q$ and inserting (4) proves (1). $\square$

---

## 2. Carry budget, polynomial subfield projections, and valuation peeling

### 2.1 Archimedean carry bound for arbitrary degree

**Lemma 2.1.** *Let $g(t) = \sum_{k = 0}^d c_k t^k \in \mathbb{Z}[t]$ ($d \ge 1$) and $Y(z) = \sum_{j \ge 0} Y_j z^j \in \mathbb{Z}[[z]]$ with $|Y_j| \le B$ and $g(Y(1/b)) = 0$ in $\mathbb{R}$. Set $U(z) = g(Y(z)) / (1 - b z)$ and $L_n = \sum_{j = 0}^n |Y_j| \le B s_n$. Then $U(z) \in \mathbb{Z}[[z]]$ and for every $n \ge 0$,*
$$
|U_n| \ \le\ B \sum_{k = 1}^d |c_k| \sum_{h = 1}^\infty b^{-h} (L_n + B h)^{k - 1}, \qquad
(b - 1) \sum_{j = 0}^{n - 1} |U_j| \ \le\ |U_n| + \sum_{k = 1}^d |c_k| L_n^k. \tag{6}
$$
*In particular, $\#\{0 \le j \le N : U_j \ne 0\} = O_{b, B, g}\bigl((s_N + 1)^d\bigr)$.*

*Proof.* Write $F_m = [z^m] g(Y(z))$. Since $|Y_j| \le B$, $F_m = O(m^{d-1})$, so $\sum_{m \ge 0} F_m b^{-m}$ converges absolutely to $g(Y(1/b)) = 0$. From $(1 - b z) U(z) = g(Y(z))$ we have $U_n = \sum_{j=0}^n b^{n-j} F_j \in \mathbb{Z}$ and $U_n = -\sum_{h \ge 1} b^{-h} F_{n+h}$. For $1 \le k \le d$ and $h \ge 1$, in $[z^{n+h}] Y^k = \sum_{i_1 + \cdots + i_k = n+h} Y_{i_1} \cdots Y_{i_k}$, each of $i_1, \ldots, i_{k-1}$ lies either in $[0, n]$ (total weight $\sum_{i \le n} |Y_i| = L_n$) or in $[n+1, n+h]$ ($h$ indices, weight at most $B h$), and $i_k = n + h - (i_1 + \cdots + i_{k-1})$ is then fixed with $|Y_{i_k}| \le B$. Thus $|[z^{n+h}] Y^k| \le B(L_n + B h)^{k-1}$, giving the bound on $|U_n|$. For $1 \le j \le n$, $U_j - b U_{j-1} = F_j$ implies $b |U_{j-1}| \le |U_j| + |F_j|$; summing over $1 \le j \le n$ gives $(b - 1)\sum_{j < n} |U_j| \le |U_n| - |U_0| + \sum_{j=1}^n |F_j|$, and $\sum_{j=1}^n |F_j| \le \sum_{k=1}^d |c_k| \sum_{j=0}^n |[z^j] Y^k| \le \sum_{k=1}^d |c_k| L_n^k$. Since $|U_j| \ge 1$ whenever $U_j \ne 0$, $\#\{0 \le j \le N : U_j \ne 0\} \le 1 + |U_N| + \sum_{j < N} |U_j| = O_{b,B,g}((s_N + 1)^d)$. $\square$

When $g = f$ is Eisenstein of degree $e \ge 2$ at $p \nmid b$, combining Theorem 1.1 with Lemma 2.1 gives
$$
N \ =\ O_{b, B, f, p}\!\left((s_N + 1)^{(e - 1) + (q - e) + e}\right) \ =\ O_{b, B, f, p}\!\left((s_N + 1)^{q + e - 1}\right), \qquad
\liminf_{N \to \infty} \frac{s_N}{N^{1/(q + e - 1)}} > 0. \tag{7}
$$

### 2.2 Valuation-peeling descent and rational polynomial projections

When $y = P(x)$ has a factor of $p^r$ in the denominator of $P \in \mathbb{Q}[t]$ (e.g. when $p$ divides the index $[\mathcal{O}_K : \mathbb{Z}[x]]$, or when passing to $(b^L - 1) x$ with $p \mid (b^L - 1)$), clearing denominators gives an integer series evaluating to $p^r M_0 y$ rather than $M_0 y$. We peel one factor of $p$ at a time after grouping blocks of length $o = \operatorname{ord}_p(b)$.

**Lemma 2.2 (Valuation peeling when $\widetilde{b} \equiv 1 \pmod p$).** *Suppose $\widetilde{b} \ge 2$ satisfies $\widetilde{b} \equiv 1 \pmod p$, and let $\tilde y \in \mathbb{R}$ satisfy an Eisenstein equation $\tilde f(\tilde y) = \tilde y^e + \tilde c_{e-1} \tilde y^{e-1} + \cdots + \tilde c_0 = 0$ of degree $e \ge 2$ at $p$. Let $r \ge 1$, and suppose $Z(z) = \sum_{j \ge 0} Z_j z^j \in \mathbb{Z}[[z]]$ has $|Z_j| \le B$ and $Z(1/\widetilde{b}) = p^r \tilde y$. Let $t_j \in \{0, \ldots, p - 1\}$ be the canonical lift of $\sum_{i = 0}^j Z_i \bmod p$ (with $t_{-1} = 0$), and set*
$$
\widetilde{Z}_j \ :=\ \frac{Z_j + \widetilde{b} t_{j - 1} - t_j}{p} \qquad (j \ge 0).
$$
*Then $\widetilde{Z}(z) = \sum_{j \ge 0} \widetilde{Z}_j z^j \in \mathbb{Z}[[z]]$ satisfies $|\widetilde{Z}_j| \le B + \widetilde{b} + 1$, $\widetilde{Z}(1/\widetilde{b}) = p^{r - 1} \tilde y$, and for $m = \lfloor (n + 1)/q \rfloor - 1 \ge 0$ ($q = p^{\lceil \log_p e \rceil}$),*
$$
s_{m + 1}(\widetilde{Z}) \ =\ O_{\widetilde{b}, B, \tilde f, p, r}\!\left(\bigl(s_n(Z) + 1\bigr)^q\right). \tag{8}
$$

*Proof.* Since $\widetilde{b} \equiv 1 \pmod p$ and $t_j \equiv t_{j-1} + Z_j \pmod p$, $Z_j + \widetilde{b} t_{j-1} - t_j \equiv 0 \pmod p$, so $\widetilde{Z}_j \in \mathbb{Z}$ with $|\widetilde{Z}_j| \le (B + (\widetilde{b} + 1)(p - 1))/p \le B + \widetilde{b} + 1$. Writing $T(z) = \sum_{j \ge 0} t_j z^j$, we have $p \widetilde{Z}(z) = Z(z) - (1 - \widetilde{b} z) T(z)$; since $0 \le t_j < p$, $T(1/\widetilde{b})$ converges absolutely and $(1 - \widetilde{b} \cdot \widetilde{b}^{-1}) T(1/\widetilde{b}) = 0$, giving $\widetilde{Z}(1/\widetilde{b}) = Z(1/\widetilde{b}) / p = p^{r-1} \tilde y$.

Now set $F_r(t) = p^{e r} \tilde f(t / p^r) = t^e + \sum_{i = 0}^{e - 1} p^{r(e - i)} \tilde c_i t^i \in \mathbb{Z}[t]$ and $U^{(r)}(z) = F_r(Z(z)) / (1 - \widetilde{b} z) \in \mathbb{Z}[[z]]$. Because $r \ge 1$ and $p \mid \tilde c_i$ for $0 \le i < e$, every lower coefficient $p^{r(e - i)} \tilde c_i$ is divisible by $p^2$, hence vanishes modulo $p$. Using $\widetilde{b} \equiv 1 \pmod p$ and $Z(z) \equiv (1 - z) T(z) \pmod p$, reducing $F_r(Z) = (1 - \widetilde{b} z) U^{(r)}$ modulo $p$ gives $Z(z)^e \equiv (1 - z) U^{(r)}(z) \pmod p$, whence
$$
Z(z)^{q - e} U^{(r)}(z) \ \equiv\ \frac{Z(z)^q}{1 - z} \ \equiv\ (1 + z + \cdots + z^{q - 1}) T(z^q) \pmod p.
$$
Exactly as in (4), $q \cdot \#\{0 \le j \le m : t_j \ne 0\} \le \binom{s_n(Z) + q - e - 1}{q - e} \#\{0 \le j \le n : U_j^{(r)} \not\equiv 0 \pmod p\}$. By Lemma 2.1 applied to $F_r(Z(1/\widetilde{b})) = F_r(p^r \tilde y) = 0$, $\#\{0 \le j \le n : U_j^{(r)} \ne 0\} = O_{\widetilde{b}, B, \tilde f, r}((s_n(Z) + 1)^e)$, so $\#\{0 \le j \le m : t_j \ne 0\} = O((s_n(Z) + 1)^q)$. Finally, for any $1 \le j \le m + 1$ with $Z_j = 0$ and $t_{j-1} = 0$, we have $t_j \equiv 0 \pmod p$ and thus $t_j = 0$, giving $\widetilde{Z}_j = 0$. Therefore $\widetilde{Z}_j \ne 0$ ($1 \le j \le m + 1$) requires either $Z_j \ne 0$ or $t_{j-1} \ne 0$, so $s_{m+1}(\widetilde{Z}) \le 1 + s_{m+1}(Z) + \#\{0 \le j \le m : t_j \ne 0\}$, proving (8). $\square$

**Proof of Headline Claims 1–3.**
1. *(Signed support):* Given $X(1/b) = x$ with $|x_j| \le B$ and $P(t) = \widetilde{P}(t) / (p^r M_0)$ ($\deg \widetilde{P} = m$, $p \nmid M_0$) where $y = P(x)$ has Eisenstein minimal polynomial $f(y) = 0$ of degree $e \ge 2$ at $p \nmid b$, define $Z(z) = \widetilde{P}(X(z)) \in \mathbb{Z}[[z]]$. The original assertion of bounded coefficients fails for nonlinear substitutions, so in this attempted proof its support satisfies $s_N(Z) \le \binom{s_N(X) + m}{m} = O_m((s_N(X) + 1)^m)$, and $Z(1/b) = p^r \tilde y$ where $\tilde y = M_0 y$ satisfies the Eisenstein polynomial $\tilde f(t) = M_0^e f(t / M_0) = 0$ at $p$ (since $p \nmid M_0$). If $r = 0$, (7) applied directly to $Z$ gives $N = O((s_N(Z) + 1)^{q + e - 1}) = O((s_N(X) + 1)^{m(q + e - 1)})$. If $r \ge 1$, let $o = \operatorname{ord}_p(b) \in \{1, \ldots, p - 1\}$ so $\widetilde{b} = b^o \equiv 1 \pmod p$, and form the block-grouped series $Z^{[o]}_0 = Z_0$, $Z^{[o]}_k = \sum_{u = 1}^o b^{o - u} Z_{(k - 1)o + u}$ ($k \ge 1$). Disjointness of the blocks gives $s_{\lfloor N / o \rfloor}(Z^{[o]}) \le s_N(Z)$ and $Z^{[o]}(1 / \widetilde{b}) = Z(1/b) = p^r \tilde y$. Applying Lemma 2.2 $r$ times yields a bounded integer series $\widetilde{Z}^{(r)}$ with $\widetilde{Z}^{(r)}(1 / \widetilde{b}) = \tilde y$ and $s_{N_r}(\widetilde{Z}^{(r)}) = O((s_N(Z) + 1)^{q^r})$ at $N_r \asymp N / (o q^r)$. Applying (7) to $\widetilde{Z}^{(r)}$ gives $N = O((s_N(X) + 1)^{m q^r (q + e - 1)})$, proving Claim 1.
2. *(Adjacent digit changes):* From $x = d_0 + \sum_{j \ge 1} d_j b^{-j}$, subtracting $x$ from $b x = b d_0 + d_1 + \sum_{j \ge 1} d_{j+1} b^{-j}$ gives $(b - 1) x = X^{(1)}(1/b)$ for $X^{(1)}_0 = (b - 1) d_0 + d_1$ and $X^{(1)}_j = d_{j+1} - d_j \in \{-(b - 1), \ldots, b - 1\}$ ($j \ge 1$). Here $s_{N-1}(X^{(1)}) \le 1 + T_b(N; x)$, and $P_1(t) = P(t / (b - 1))$ has degree $m$ and $p$-denominator exponent at most $r_1 = r + m \, v_p(b - 1)$. Claim 1 applied to $X^{(1)}$ and $P_1$ yields Claim 2.
3. *(Finite-state mistakes):* For any $L \ge 1$, expanding $b^L x - x$ gives $(b^L - 1) x = X^{(L)}(1/b)$ with $X^{(L)}_0 = (b^L - 1) d_0 + \sum_{u = 1}^L d_u b^{L - u}$ and $X^{(L)}_j = d_{j + L} - d_j \in \{-(b - 1), \ldots, b - 1\}$ ($j \ge 1$). Let $F : Q \to Q$ be $F(s) = \delta(s, \hat d(s))$ and $L = \operatorname{lcm}$ of the cycle lengths of $F$. Take any $j \ge K_{\mathrm{st}}$ and suppose no mistake occurs at any position $i \in \{j - K_{\mathrm{st}} + 1, \ldots, j + L\}$. Then $s_i = F(s_{i - 1})$ for $j - K_{\mathrm{st}} + 1 \le i \le j + L - 1$, so with $u = s_{j - K_{\mathrm{st}}}$ we have $s_{j - 1} = F^{K_{\mathrm{st}} - 1}(u)$ and $s_{j + L - 1} = F^{K_{\mathrm{st}} - 1 + L}(u)$. In the $(K_{\mathrm{st}} + 1)$-term orbit $u, F(u), \ldots, F^{K_{\mathrm{st}}}(u)$ on $|Q| = K_{\mathrm{st}}$ states, the preperiod before entering a cycle of length $\ell \mid L$ is at most $K_{\mathrm{st}} - \ell \le K_{\mathrm{st}} - 1$, so $F^{K_{\mathrm{st}} - 1 + L}(u) = F^{K_{\mathrm{st}} - 1}(u)$, i.e. $s_{j + L - 1} = s_{j - 1}$. Absence of mistakes at $j$ and $j + L$ then gives $d_j = \hat d(s_{j - 1}) = \hat d(s_{j + L - 1}) = d_{j + L}$, so $X^{(L)}_j = 0$. Contrapositively, every $j \in [K_{\mathrm{st}}, N - L]$ with $X^{(L)}_j \ne 0$ forces a mistake in $[j - K_{\mathrm{st}} + 1, j + L] \subseteq [1, N]$. Each mistake $i \in [1, N]$ lies in at most $K_{\mathrm{st}} + L$ such windows, so
   $$
   s_{N - L}(X^{(L)}) \ \le\ K_{\mathrm{st}} + (K_{\mathrm{st}} + L) \, E_M(N; x). \tag{9}
   $$
   Applying Claim 1 to $X^{(L)}(1/b) = (b^L - 1) x$ with $P_L(t) = P(t / (b^L - 1))$ ($p$-denominator exponent $\le r_L = r + m \, v_p(b^L - 1)$) proves Claim 3. $\square$

---

## 3. Worked examples and explicit constants

1. **Cube root of two $\sqrt[3]{2}$ (`BC-05`, $\Delta_K = -108 = -2^2 \cdot 3^3$, ramified primes $2$ and $3$).**
   - *Odd bases ($2 \nmid b$, $p = 2$, $e = 3$, $q = 4$):* $f(y) = y^3 - 2 = 0$ is Eisenstein at $p = 2$ with $c_1 = c_2 = 0$, giving $\gamma_0 = 1/(4 + 3 - 1) = 1/6$ in every odd base. In balanced ternary ($b = 3$), let $N_j = \lfloor 3^j \sqrt[3]{2} + 1/2 \rfloor$, $Y_0 = 1$, $Y_j = w_j = N_j - 3 N_{j-1} \in \{-1, 0, 1\}$, and $W = \#\{1 \le j \le N : w_j \ne 0\}$. Then $s_N \le W + 1$, $L_N \le W + 1$, and (6) gives $2 \sum_{j < N} |U_j| \le L_N^3 + |U_N| = W^3 + O(W^2 + 1)$, so $u_N \le \frac{1}{2} W^3 + O(W^2 + 1)$. Since $c_1 = c_2 = 0$, Theorem 1.1 gives $M_m \le \binom{s_m + 1}{2} \le \frac{1}{2}(W + 1)(W + 2)$ and $\binom{s_N + 4 - 3 - 1}{4 - 3} = s_N \le W + 1$. Thus
     $$
     N - 2 \ \le\ 4(m + 1) \ \le\ 4 u_m + \frac{1}{2} W^2 \cdot W \cdot \frac{1}{2} W^3 + O\bigl((W + 1)^5\bigr) \ =\ \frac{1}{4} W^6 + O\bigl((W + 1)^5\bigr),
     $$
     yielding $\liminf_{N \to \infty} W(N) / N^{1/6} \ge 4^{1/6} = \sqrt[3]{2}$. For ordinary ternary digit changes, $v_2(3 - 1) = 1$ gives $r_1 = 1$ and $\gamma_1 = 1/(4 \cdot 6) = 1/24$.
   - *Bases coprime to $3$ ($3 \nmid b$, $p = 3$, $e = 3$, $q = 3$):* Setting $Y(z) = X(z) - 2$ shifts only $x_0$, and $y = \sqrt[3]{2} - 2$ satisfies $(y + 2)^3 - 2 = y^3 + 6 y^2 + 12 y + 6 = 0$, which is Eisenstein at $p = 3$. Hence $\gamma_0 = 1/(3 + 3 - 1) = 1/5$ in every base $3 \nmid b$ (including binary $b = 2$ and decimal $b = 10$). In binary ($b = 2$), for any $\{-1, 0, 1\}$-signed tail representation (including ordinary digit differences $X^{(1)}_j = d_{j+1} - d_j \in \{-1, 0, 1\}$, since $2 - 1 = 1$), (6) gives $(2 - 1)\sum_{j < N} |U_j| \le W^3 + O(W^2 + 1)$ and Theorem 1.1 gives $N - 1 \le 3(m + 1) \le 3 u_m + \binom{s_m + 2}{2} \cdot 1 \cdot u_N \le \frac{1}{2} W^5 + O((W + 1)^4)$, proving $\liminf_{N \to \infty} S(N) / N^{1/5} \ge 2^{1/5}$ and $\liminf_{N \to \infty} T_2(N; \sqrt[3]{2}) / N^{1/5} \ge 2^{1/5}$. In decimal ($b = 10$), $v_3(10 - 1) = 2$ gives $T_{10}(N; \sqrt[3]{2}) \gg N^{1/45}$.
2. **Quadratics $\mathbb{Q}(\sqrt{D})$ ($D \in \mathbb{Z} \setminus \{0, 1\}$ squarefree, $e = 2$).**
   - *Odd prime $p \mid D$ with $p \nmid b$:* $y = \sqrt{D}$ (via linear $P \in \mathbb{Q}[t]$) satisfies $y^2 - D = 0$ (Eisenstein at $p$, $q = p$), giving $\gamma_0 = 1/(p + 1)$ (recovering `Inert.md`'s $N^{1/6}$ for $\varphi$ at $p = 5$, where $5$ divides $\Delta_K = 5$ only once). When $p \nmid (b - 1)$ (e.g. $\varphi$ in bases $2, 3, 4$), $\gamma_1 = 1/(p + 1)$ as well.
   - *Ramified $p = 2$ in odd bases ($2 \nmid b$):* When $D \equiv 2 \pmod 4$ (e.g. $\sqrt{2}$), $y = \sqrt{D}$ satisfies $y^2 - D = 0$ ($p = 2, e = 2, q = 2$), giving $\gamma_0 = 1/3$. When $D \equiv 3 \pmod 4$ (e.g. $\sqrt{3}$, `BC-02`), shifting $y = \sqrt{D} + 1$ gives $y^2 - 2 y - (D - 1) = 0$ with $2 \parallel (D - 1)$ (Eisenstein at $p = 2$), again yielding $\gamma_0 = 1/3$ in every odd base (while $p = 3 \mid 3$ gives $\gamma_0 = 1/4$ in every base $3 \nmid b$).
3. **General radicals $x = \sqrt[d]{a}$ ($d \ge 2$, prime $p \nmid b$ with $1 \le v_p(a) < d$).**
   - Even when $v_p(a) > 1$ prevents $t^d - a$ from being Eisenstein (e.g. $x = \sqrt[3]{4}$ at $p = 2$), if $\gcd(v_p(a), d) = 1$, choose integers $\alpha, \beta \ge 1$ with $\alpha v_p(a) - \beta d = 1$; then $P(t) = t^\alpha / p^\beta$ ($m = \alpha \le d - 1$, $r = \beta$) gives $y = P(x) = \sqrt[d]{a^\alpha / p^{\beta d}}$ satisfying $y^d - (a^\alpha / p^{\beta d}) = 0$ with $v_p(a^\alpha / p^{\beta d}) = 1$ (Eisenstein of degree $d$). For $\sqrt[3]{4}$ at $p = 2$, $P(t) = t^2 / 2$ ($m = 2, r = 1$) maps $\sqrt[3]{4} \mapsto \sqrt[3]{2}$, giving $\gamma_0 = 1/(2 \cdot 4 \cdot 6) = 1/48$ in odd bases and (via $(t^2/2) - 2$ at $p = 3$, $r = 0$) $\gamma_0 = 1/(2 \cdot 5) = 1/10$ when $3 \nmid b$. More generally, if $g = \gcd(v_p(a), d) < d$ and $t^d - a$ is irreducible, $x^g = \sqrt[e]{a}$ ($e = d/g \ge 2$) reduces immediately to the coprime valuation case in the degree-$e$ subfield $\mathbb{Q}(x^g)$.
4. **Mixed-inert and split-ramified extensions via subfield projection $P(x)$.**
   - *Biquadratic $x = \sqrt{2} + \sqrt{3}$ (`BC-07`, degree $4$):* In $K = \mathbb{Q}(\sqrt{2}, \sqrt{3})$, $(3)\mathcal{O}_K = \mathfrak{P}^2$ has $e(\mathfrak{P}/3) = 2$ and inert residue degree $f(\mathfrak{P}/3) = 2$, so no generator of $K$ is Eisenstein at $3$. However, the integer polynomial $P(t) = t^2 - 5$ ($m = 2, r = 0$) maps $x \mapsto 2\sqrt{6} \in \mathbb{Q}(\sqrt{6})$, whose minimal polynomial $y^2 - 24 = 0$ is Eisenstein at $p = 3$ ($e = 2, q = 3$), yielding $\gamma_0 = 1/(2 \cdot 4) = 1/8$ in every base $3 \nmid b$ (and $T_2(N; \sqrt{2} + \sqrt{3}) \gg N^{1/8}$ in binary). In odd bases ($2 \nmid b$), $P_2(t) = (t^2 - 5)/2$ ($m = 2, r = 1$) maps $x \mapsto \sqrt{6}$ satisfying $y^2 - 6 = 0$ (Eisenstein at $p = 2$, $e = 2, q = 2$), giving $\gamma_0 = 1/(2 \cdot 2 \cdot 3) = 1/12$ (and $T_3(N; \sqrt{2} + \sqrt{3}) \gg N^{1/48}$).
   - *Split-ramified composites and real cyclotomics:* For $x = \varphi + \sqrt{2}$ in $K = \mathbb{Q}(\sqrt{5}, \sqrt{2})$ (where $(5)\mathcal{O}_K = \mathfrak{P}_1^2 \mathfrak{P}_2^2$ was incorrectly described as split in the draft; see the audit for residue degree two), projecting onto $F = \mathbb{Q}(\sqrt{5})$ via $P \in \mathbb{Q}[t]$ ($\deg P \le 3$) kills the split factor and yields a polynomial bound for every base $5 \nmid b$ (and similarly onto $\mathbb{Q}(\sqrt{2})$ at $p = 2$ for odd bases, leaving multiples of 10 outside both cases). For $x = 2\cos(2\pi / p^s)$ ($p$ odd prime, $p \nmid b$), $y = 2 - x = (1 - \zeta_{p^s})(1 - \zeta_{p^s}^{-1})$ is already a uniformizer in the totally ramified field $\mathbb{Q}(x)$ of degree $e = \frac{p - 1}{2} p^{s - 1}$ ($m = 1, r = 0$).

| Constant $x$ | Field degree & ramified primes | Radix condition | Projection $y = P(x)$ & $(p, e, q, m, r)$ | Signed support $\gamma_0$ | Changes $\gamma_1$ ($b = 2$ or $3$) |
|---|---|---|---|---:|---:|
| $\varphi$ (`BC-04`) | $2$; $p = 5$ ($5 \parallel \Delta_K$) | $5 \nmid b$ | $2x - 1 = \sqrt{5}$ $(5, 2, 5, 1, 0)$ | $1/6$ | $1/6$ ($b = 2, 3$) |
| $\sqrt{2}$ (`BC-01`), $\sqrt{3}$ (`BC-02`) | $2$; $p = 2$ (and $3$ for $\sqrt{3}$) | $2 \nmid b$ | $\sqrt{2}$, $\sqrt{3} + 1$ $(2, 2, 2, 1, 0)$ | $1/3$ | $1/6$ ($b = 3$) |
| $\sqrt[3]{2}$ (`BC-05`) | $3$; $p = 3$ | $3 \nmid b$ | $x - 2$ $(3, 3, 3, 1, 0)$ | $1/5$ | $1/5$ ($b = 2$) |
| $\sqrt[3]{2}$ (`BC-05`) | $3$; $p = 2$ | $2 \nmid b$ | $x$ $(2, 3, 4, 1, 0)$ | $1/6$ | $1/24$ ($b = 3$) |
| $\sqrt{2} + \sqrt{3}$ (`BC-07`) | $4$; $p = 3$ ($e = 2, f = 2$) | $3 \nmid b$ | $x^2 - 5 = 2\sqrt{6}$ $(3, 2, 3, 2, 0)$ | $1/8$ | $1/8$ ($b = 2$) |
| $\sqrt{2} + \sqrt{3}$ (`BC-07`) | $4$; $p = 2$ ($e = 4, f = 1$) | $2 \nmid b$ | $(x^2 - 5)/2 = \sqrt{6}$ $(2, 2, 2, 2, 1)$ | $1/12$ | $1/48$ ($b = 3$) |
| $2\cos(2\pi / p^s)$ ($p$ odd) | $e = \frac{p-1}{2} p^{s-1}$; $p$ | $p \nmid b$ | $2 - x$ $(p, e, q, 1, 0)$ | $1/(q + e - 1)$ | $1/(q^{1 + v_p(b-1)}(q + e - 1))$ |

---

## 4. Mixed ramification, $p \parallel \Delta_K$, and the $\mathbb{Q}_p$-branch barrier

### 4.1 Exact characterization of Eisenstein polynomial projections

**Proposition 4.1.** *Let $K = \mathbb{Q}(x)$ be a number field and $p$ be a prime. There exists a polynomial $P \in \mathbb{Q}[t]$ such that $y = P(x) \notin \mathbb{Q}$ has a monic integral minimal polynomial $f(y) = 0$ over $\mathbb{Q}$ that is Eisenstein at $p$ (of some degree $e \ge 2$) if and only if $K$ contains a subfield $F \subseteq K$ of degree $e \ge 2$ in which $p$ is totally ramified ($(p)\mathcal{O}_F = \mathfrak{p}_F^e$, $f(\mathfrak{p}_F / p) = 1$).*

*Proof.* $(\Leftarrow)$ Choose any $\pi \in \mathfrak{p}_F \setminus \mathfrak{p}_F^2 \subseteq \mathcal{O}_F$. Because $(p)\mathcal{O}_F = \mathfrak{p}_F^e$ with $e = [F : \mathbb{Q}]$ and $f(\mathfrak{p}_F / p) = 1$, $\pi$ generates $F$ over $\mathbb{Q}$ (any proper subfield $E \subsetneq F$ would have $e(\mathfrak{p}_F / \mathfrak{p}_E) \ge 2$, contradicting $v_{\mathfrak{p}_F}(\pi) = 1$), every embedding of $F$ into $\overline{\mathbb{Q}}_p$ sends $\pi$ into the maximal ideal (so all symmetric elementary functions of the conjugates lie in $p \mathbb{Z}_p \cap \mathbb{Z} = p \mathbb{Z}$), and $v_p(N_{F/\mathbb{Q}}(\pi)) = f(\mathfrak{p}_F / p) v_{\mathfrak{p}_F}(\pi) = 1$. Thus the minimal polynomial of $\pi$ over $\mathbb{Q}$ is Eisenstein of degree $e$ at $p$, and $\pi \in F \subseteq \mathbb{Q}(x)$ has the form $\pi = P(x)$ for a unique $P \in \mathbb{Q}[t]$ of degree $< [K : \mathbb{Q}]$.
$(\Rightarrow)$ Conversely, if $y = P(x)$ has Eisenstein minimal polynomial $f \in \mathbb{Z}[t]$ of degree $e \ge 2$ at $p$, then $f$ is irreducible over $\mathbb{Q}_p$, so $F = \mathbb{Q}(y) \subseteq K$ satisfies $[F : \mathbb{Q}] = e$ and $F \otimes_{\mathbb{Q}} \mathbb{Q}_p \cong \mathbb{Q}_p[t]/(f(t))$ is a single totally ramified local field of degree $e$ over $\mathbb{Q}_p$. $\square$

In particular, when $(p)\mathcal{O}_K = \mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_g^{e_g}$ has $g \ge 2$ branches above $p$ and $K$ has no proper subfield of degree $\ge 2$ totally ramified at $p$ (for instance whenever $[K : \mathbb{Q}]$ is prime and $p$ is not totally ramified), *no* $P \in \mathbb{Q}[t]$ produces an Eisenstein minimal relation: over $\mathbb{Z}_p$, the minimal polynomial of every $y \in \mathcal{O}_K$ generating $K$ splits into $g \ge 2$ nonconstant factors, so if all roots lie in the maximal ideal over $\mathbb{Z}_p$, the constant term has $v_p(c_0) = \sum_{j=1}^g f_j v_{\mathfrak{p}_j}(y) \ge g \ge 2$ and violates $p^2 \nmid c_0$.

### 4.2 Exact barrier when $K$ embeds into $\mathbb{Q}_p$ (including $p \parallel \Delta_K$ in cubics and the plastic number $\rho$)

Suppose $p$ divides the field discriminant $\Delta_K$ **only once** ($v_p(\Delta_K) = 1$). Then $p$ is tamely ramified, so $v_p(\Delta_K) = \sum_{\mathfrak{p} \mid p} f(\mathfrak{p}/p)\bigl(e(\mathfrak{p}/p) - 1\bigr) = 1$ forces
$$
(p)\mathcal{O}_K \ =\ \mathfrak{p}_1^2 \, \mathfrak{q}_2 \cdots \mathfrak{q}_g, \qquad
e(\mathfrak{p}_1 / p) = 2,\ f(\mathfrak{p}_1 / p) = 1, \qquad
e(\mathfrak{q}_j / p) = 1 \quad (2 \le j \le g).
$$
- For $[K : \mathbb{Q}] = 2$ (e.g. $\varphi$, $\Delta_K = 5$), $g = 1$ and $(p)\mathcal{O}_K = \mathfrak{p}_1^2$ is already totally ramified (`Inert.md` and Theorem 1.1).
- For $[K : \mathbb{Q}] = 3$, $\sum_i e_i f_i = 2 + \sum_{j \ge 2} f_j = 3$ forces $g = 2$ and $f(\mathfrak{q}_2 / p) = 1$: **every** cubic field with $p \parallel \Delta_K$ has a $\mathbb{Q}_p$-rational unramified branch $K_{\mathfrak{q}_2} = \mathbb{Q}_p$. For the plastic number $\rho$ (`BC-06`, $\rho^3 - \rho - 1 = 0$), $\Delta_K = -23$ has $p = 23$ as its **unique** ramified prime, with $t^3 - t - 1 \equiv (t - 10)^2 (t - 3) \pmod{23}$ and $(23)\mathbb{Z}[\rho] = \mathfrak{p}_1^2 \mathfrak{q}_2$.

Can one clear or absorb the unramified branch $\mathfrak{q}_2$ by choosing a polynomial $P \in \mathbb{Q}[t]$ (such as $\alpha = (\rho - 10)(\rho - 3)$ with $v_{\mathfrak{p}_1}(\alpha) = v_{\mathfrak{q}_2}(\alpha) = 1$, or $\rho - 10$ with $f_0(y) \equiv (y^2 + 368 y + 368)(y + 191) \pmod{23^2}$) and multiplying $f(P(x))$ by an auxiliary factor $h \in \mathbb{Z}[t]$ inside $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$? The theorem below proves unconditionally that **no** fixed-modulus $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$ inequality between $s_N$ and $u_N^{(p^k)}$ can survive whenever $K \hookrightarrow \mathbb{Q}_p$.

**Theorem 4.2 ($\mathbb{Q}_p$-branch barrier).** *Suppose $K = \mathbb{Q}(x)$ admits a field embedding $\iota : K \hookrightarrow \mathbb{Q}_p$ with $\iota(x) \in \mathbb{Z}_p$ (equivalently, when $x \in \mathcal{O}_{K,(p)}$, some prime ideal $\mathfrak{q} \mid p$ of $\mathcal{O}_K$ satisfies $e(\mathfrak{q}/p) = f(\mathfrak{q}/p) = 1$). Fix any radix $b \ge 2$ with $p \nmid b$, any polynomial $\widetilde{P} \in \mathbb{Z}[t]$ of degree $m \ge 1$, any nonzero polynomial $F \in \mathbb{Z}[t]$ of degree $D \ge 1$ such that $F(\widetilde{P}(x)) = 0$ in $K$ (including $F = h \cdot f$ for any branch factor $h \in \mathbb{Z}[t]$), and any prime-power modulus $p^k$ ($k \ge 1$). For any $X(z) \in \mathbb{Z}[[z]]$, define $U(z) = F(\widetilde{P}(X(z))) / (1 - b z) \in \mathbb{Z}[[z]]$ and $u_N^{(p^k)} = \#\{0 \le j \le N : U_j \not\equiv 0 \pmod{p^k}\}$.*

1. *(One-term witness):* *Choosing $\alpha_k \in \{0, \ldots, p^k - 1\}$ with $\alpha_k \equiv \iota(x) \pmod{p^k}$, the constant series $X(z) = \alpha_k$ satisfies $s_N(X) \le 1$ and $u_N^{(p^k)} = 0$ for all $N \ge 0$.*
2. *(Irrational $\{-1, 0, 1\}$-tail witness):* *Let $L_0 = \operatorname{ord}_{p^k}(b) \ge 1$. Then the bounded integer series*
   $$
   X(z) \ =\ \alpha_k + \sum_{r = 1}^\infty \bigl(z^{4^r} - z^{4^r + L_0}\bigr) \ \in\ \mathbb{Z}[[z]]
   $$
   *has irrational evaluation $X(1/b) \in \mathbb{R} \setminus \mathbb{Q}$, tail coefficients in $\{-1, 0, 1\}$, $s_N(X) = \Theta(\log N)$, and*
   $$
   u_N^{(p^k)} \ =\ O_{p, k, m, D}\!\left(\bigl(s_N(X) + 1\bigr)^{m D}\right) \ =\ O_{p, k, m, D}\!\left((\log N)^{m D}\right) \qquad \text{for all } N \ge 0. \tag{10}
   $$

*Proof.* Since $\iota : K \hookrightarrow \mathbb{Q}_p$ is a ring homomorphism and $F(\widetilde{P}(x)) = 0$ in $K$, $\beta := \widetilde{P}(\iota(x)) \in \mathbb{Z}_p$ satisfies $F(\beta) = 0$ in $\mathbb{Z}_p$, hence $F(\widetilde{P}(\alpha_k)) \equiv 0 \pmod{p^k}$. For $X(z) = \alpha_k$, $U_n = b^n F(\widetilde{P}(\alpha_k)) \equiv 0 \pmod{p^k}$ for every $n \ge 0$, proving (1).

For (2), $X(1/b)$ has arbitrarily long runs of $0$s of exponential length $(4^{r+1} - (4^r + L_0)) \to \infty$ punctuated by isolated nonzero digits, so its base-$b$ expansion is non-ultimately-periodic and $X(1/b) \notin \mathbb{Q}$. In $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$, rescaling $z \mapsto z/b$ and using $b^{-L_0} \equiv 1 \pmod{p^k}$ gives
$$
A(z) := X(z/b) \ \equiv\ \alpha_k + (1 - z) Q_0(z) \pmod{p^k}, \qquad
Q_0(z) := \sum_{r = 1}^\infty b^{-4^r} z^{4^r} (1 + z + \cdots + z^{L_0 - 1}),
$$
with $|\operatorname{supp}(Q_0) \cap [0, N]| \le L_0 \, s_N(X)$. By Taylor's polynomial identity around $\alpha_k$, $\widetilde{P}(A(z)) \equiv \widetilde{P}(\alpha_k) + (1 - z) Q_0(z) R_P(A(z)) \pmod{p^k}$ with $\deg R_P \le m - 1$, and then around $\widetilde{P}(\alpha_k)$,
$$
F\bigl(\widetilde{P}(A(z))\bigr) \ \equiv\ F\bigl(\widetilde{P}(\alpha_k)\bigr) + (1 - z) Q_0(z) R_P(A(z)) R_F\bigl(\widetilde{P}(A(z))\bigr) \ \equiv\ (1 - z) Q_0(z) G(A(z)) \pmod{p^k},
$$
where $\deg G \le (m - 1) + m(D - 1) = m D - 1$. Dividing by $1 - z$ in $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$ yields $V(z) = U(z/b) \equiv Q_0(z) G(A(z)) \pmod{p^k}$. Since $|\operatorname{supp}(G(A)) \cap [0, N]| \le \binom{s_N(X) + m D - 1}{m D - 1}$, we obtain $u_N^{(p^k)} \le L_0 s_N(X) \binom{s_N(X) + m D - 1}{m D - 1} = O_{p,k,m,D}((s_N(X) + 1)^{m D})$, matching the exact degree-$m D$ carry budget of Lemma 2.1 while $s_N(X) = \Theta(\log N)$. $\square$

*(Remark on the plastic number $\rho$.)* For $\rho$ (`BC-06`), $\Delta_{\mathbb{Q}(\rho)} = -23$ has no other ramified prime, so Theorem 4.2 blocks every $(\mathbb{Z}/p^k\mathbb{Z})[[z]]$ carry-support inequality for signed representations of $\rho$ (for instance at $p = 23, k = 2, b = 2$, $\alpha_2 = 348$ and $L_0 = \operatorname{ord}_{529}(2) = 253$). By contrast, for the *unsigned* expansion of $\rho - 1$ ($y^3 + 3 y^2 + 2 y = 1$), positivity of the carries gives $A_b(N; \rho) \gg N^{1/3}$ in every base $b \ge 2$ (`Phase 64 WC` / `Phase 65 H`), and for signed representations of $\rho$ the elementary Liouville norm bound $|\rho - P/b^n| \gg b^{-3n}$ still gives $S(N) \ge \frac{1}{3} \log_b N - O(1)$.

### 4.3 The remaining non-split mixed-ramification frontier ($v_p(\Delta_K) = 1$ with all $f(\mathfrak{q}_j / p) \ge 2$)

When $v_p(\Delta_K) = 1$ and *every* unramified branch above $p$ has residue degree $f(\mathfrak{q}_j / p) \ge 2$ (minimum field degree $4$: $(p)\mathcal{O}_K = \mathfrak{p}_1^2 \mathfrak{q}_2$ with $e_1 = 2, f_1 = 1$ and $e_2 = 1, f_2 = 2$, exemplified at $p = 3$ by $x = \sqrt{1 + \sqrt{13}}$, whose minimal polynomial $f(t) = t^4 - 2 t^2 - 12$ satisfies $f(t) \equiv (t^2 - 3)(t^2 + 1) \pmod 9$ and has no subfield ramified at $3$), neither Proposition 4.1 nor Theorem 4.2 applies: $K$ has no totally ramified subfield at $p = 3$, yet $f(t) \equiv 0 \pmod 9$ has no solution in $\mathbb{Z}/9\mathbb{Z}$.

In $(\mathbb{Z}/p^2\mathbb{Z})[[z]]$, writing $f(t) \equiv g(t) q(t) \pmod{p^2}$ with $g$ Eisenstein of degree $e \ge 2$ and $\bar q \in \mathbb{F}_p[t]$ root-free over $\mathbb{F}_p$, Bézout elimination $\tilde u(t) q(t) + \tilde w(t) g(t) \equiv 1 \pmod{p^2}$ multiplies by $g(t)$ to yield $g(A) - \tilde w(A) g(A)^2 \equiv d \, \tilde u(A) V \pmod{p^2}$; expanding modulo $p^2$ as in (5) still forces a polynomial lower bound on $h_m = |\operatorname{supp}(H) \cap [0, m]|$. However, Step 1 modulo $p$ ($A^e \bar q(A) \equiv d V \pmod p$) bounds via Frobenius only the support $k_m$ of
$$
K(z) \ :=\ \frac{A(z) \, \bar q(A(z))}{1 - z} \ \equiv\ H(z) \, \bar q(A(z)) \pmod p.
$$
Even when $\bar q$ has no root in $\mathbb{F}_p$, $t \, \bar q(t)$ can divide a linearized $p$-polynomial over $\mathbb{F}_p$: for $p = 3$ and $\bar q(t) = t^2 + 1$, $A \bar q(A) = A^3 + A \equiv A(z^3) + A(z) \pmod 3$, so the sparse series $A(z) = \sum_{r \ge 0} (-1)^r (z^{3^r} - z^{2 \cdot 3^r}) \in \mathbb{F}_3[[z]]$ satisfies $s_N(A) = \Theta(\log N)$, $A(z^3) + A(z) = z(1 - z)$, $K(z) = z$ ($k_N = 1$), and $h_N \ge N/3$. (**Finite certificate / illustrative check:** exhausting all $3^9 = 19{,}683$ lifts of this $9$-term prefix on $[0, 90]$ to $\mathbb{Z}/9\mathbb{Z}$ under $f(t) = (t^2 - 3)(t^2 + 1)$ still yields $u_{90}^{(9)} \ge 53$, because $A(z^3) + A(z) \equiv 0$ forces $M_9(z) \bmod 3$ to collapse simultaneously.) Whether a coupled mod-$p^2$ invariant gives a polynomial bound for inert-branch mixed ramification without a totally ramified subfield — and whether a non-congruence method yields a polynomial signed-support bound for $\rho$ — remain **Open**.

---

## 5. Review

The formal Frobenius identity is on paper for degree greater than two. The original nonlinear projection was invalid and has been replaced by [the corrected transfer](Projection.md). The extra examples in the preliminary table and fixed-modulus observations do not extend that statement. See [the detailed correction list](../Reviews/Algebraic.md) and [source comparison](../Literature.md).
