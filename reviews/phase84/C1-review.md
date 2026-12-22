# Phase 84 · Wave 2 · Independent Adversarial Review of Package C1 (`Logarithm/`) + Diagonal Valuation Check

*Independent Wave 2 review by Antigravity (Gemini Carbon High) acting as an adversarial AI reviewer.*
*Reviewed base commit `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` (tree `a3dde845a66f7aa6c224757d60237b427c074927`; Package C1 commit `a8f268f6a3b5150a9d42242d58fbd4b2818656d7`), verified via `git rev-parse HEAD` and `git rev-parse 'HEAD^{tree}'` on a clean worktree before writing this file.*
*Exclusive write scope: `reviews/phase84/C1-review.md` only (pure LF, 0 CR bytes). No child agents, no external messages, no `git push`.*

**Mandatory disclosure.** **Cross-model review is not independent human peer review.** Finite computations establish only their stated finite facts. Package C1 makes **zero benchmark status changes** (`BC-09`, `OB-10`–`OB-14`, and `EOP-08` remain completely unchanged), registers **no advance on the original digit law of $\ln 2$**, and **does not reopen** the paused Pell recurrence programme (`GF-592` / `BA-312`).

---

## 0. Overall & Per-Claim Verdicts

- **Overall verdict:** **ACCEPT** (`Paper proof` for the deductions in §§1–6; `Open` for condition (1) in §5; `Finite certificate` for `checker.py` in §7).
- **Mandatory diagonal-valuation verdict:** **VERIFIED (`ACCEPT`)** — For every $j \ge 1$ and $M = 3^j$, the odd logarithm Taylor head $H_M = \sum_{1 \le m \le M,\, m\text{ odd}} \frac{2}{m 3^m} = \frac{P}{Q}$ in lowest terms ($Q > 0$) satisfies $v_3(Q) = M + j$ and $v_3(P) = 0$ unconditionally. No extra factor of $3$ can ever cancel for any $j \ge 1$, because clearing denominators with $3^{M+j} D'$ ($\gcd(D', 3) = 1$) leaves $3^{M+j} D' H_M \equiv 2 D' \not\equiv 0 \pmod{3^{j+2}}$. By contrast, restricting to cutoffs $M = 3^j$ is essential: off $3^j$, an extra factor of $3$ already cancels at $M' = 3^2 + 2 = 11$, where $v_3(\operatorname{den}(H_{11})) = 10 < 11$ (and similarly at every $M' = 3^j + j$ with $j \equiv 2 \pmod 6$).
- **Earliest failed step:** **None.**
- **Required repairs:** **None.** (Two minor non-blocking editorial observations are noted in §8.)

| # | Claim & locator in `notes/phase84/Logarithm/README.md` | Evidence label | Verdict | Earliest failed step | Summary of independent check |
|---|---|---|---|---|---|
| **C1.1** | Pre-fixed countable field $F \ni \ell = \ln 2$, common `LS-30` $\cap$ `LS-31` event under schedule (S), post-selected nonempty proper union $z$, real complement $w = a - z$, off-diagonal vanishing ($h \ne k$) vs. exact prefix diagonal survival ($h = k \ne 0$), and $(3,3)$ survival at $a = 1/3$ (§1 L14–40) | Paper proof (from `LS-30`, `LS-31`, `LS-38`) | **ACCEPT** | None | $F$ is fixed before the draw with no single-event claim over uncountably many real targets; $(h-k)t + ka \in F[t]$ is nonconstant affine for $h \ne k$ (`LS-31`); $h = k$ cancels $z$ identically at every prefix $N$. |
| **C1.2** | Exact finite carry identity $C_N + D_{1,N} = N^{-1}\sum_{n<N}(u_n + v_n) + (t_0 - t_N)/N$ for any real pair, dyadic/seam handling ($u_n + v_n \in \{0, 1\}$, $t_n = 1/2$, negative $w$), $C_N - D_{0,N} \to 0$, and constant-preserving equivalences $\liminf D_{0,N} = \liminf C_N$, $\liminf D_{1,N} = 1 - \limsup C_N$ (§2 L42–81) | Paper proof | **ACCEPT** | None | $c_n = u_n + v_n - t_n$ and $d_n = 2t_n - t_{n+1}$ hold unconditionally in $[0, 1)$ for all real $(z, w)$ including negative $w$, dyadics, and exact seams $u_n + v_n = 1$; marginal uniformity avoids 2D weak-limit discontinuity on $u + v = 1$. |
| **C1.3** | Unsigned first-bit agreement convergence $E_N - 2 A_N(a) \to 0$ along **every** prefix sequence via torus compactness, `LS-38 §3` pushforward $\Phi_*(\lambda \otimes \mu)$, and Haar marginal boundary nullity (§3 L82–108) | Paper proof (from `LS-38`) | **ACCEPT** | None | $\partial_{\mathbb T^2} S_{\mathrm{agree}} = (\{[0], [1/2]\} \times \mathbb T) \cup (\mathbb T \times \{[0], [1/2]\})$ has $\Phi_*(\lambda \otimes \mu)$-measure $0$ for **every** $\mu \in \mathcal P(\mathbb T)$ because both marginals equal $\lambda$; fibre integral is $2\|t\|$ for all $t \in [0, 1)$; Urysohn subsequence argument requires no target convergence or rate. |
| **C1.4** | Quantitative transition sandwich $\frac{T_N}{2N} \le 2 A_N(a) \le \frac{2T_N + 2}{N}$, equivalence $\liminf E_N > 0 \iff D^+(a; 2) < 1$, lower digit-frequency bound $\liminf D_{i,N} \ge \frac{1}{4}\liminf E_N$, concatenated $0^j 1^j$ simple-normality counterexample, and overlap/priority disclaimers against `GF-322`, `LS-38`, `GF-307`, `LS-13`, `GF-406`, `GF-470` (§3 L109–162) | Paper proof (using `GF-322`) | **ACCEPT** | None | Binary tail expansion $2\|t_n\| = \sum_{j \ge 1} 2^{-j}\mathbf 1_{d_n \ne d_{n+j}}$ holds even on dyadics; shift bound $\le j T_N + \binom{j}{2}$ holds for all $j \ge 1$ (including $j > N$); $0^j 1^j$ has $C_N \to 1/2$ and $E_N \to 0$; zero novelty overclaim relative to `GF-322`, `LS-38`, or `GF-307`. |
| **C1.5** | Five hostile controls (`0` or `1`, `1/2`, `1/3`, `1/5`, and pre-included binary-normal target) on the common `LS-38` event (§4 L164–195) | Paper proof | **ACCEPT** | None | Every table entry, initial-row transient at $a = 1/2$ ($c_0 = \mathbf 1_{u_0 > 1/2}$, $d_0 = 1$, $e_0 = 1$, boundary $1/(2N)$), and rational $1/3$ diagnostic bypass ($C_N \to 1/2$, $E_N \to 2/3$) verified from scratch. |
| **C1.6** | Initialized odd Taylor heads $H_M = P/Q$ at $M = 3^j$ ($j \ge 1$): tail bracket $f_{M+2} < \ell - H_M < \frac{9}{8} f_{M+2}$, exact valuations $v_3(Q) = M + j$, $v_3(P) = 0$, $v_3(r_{n,k}) = v_3(Q - r_{n,k}) = v_3(k)$, doubling lower bound $S_k(M) \ge \min(\frac{1}{4}, \frac{k(2^M - 1)}{Q})$, frequency-3 rejection of $a \in \{1, 1/3\}$, decay to $0$, and bidirectional equivalence of Open Estimate (1) with $D^+(k\ell; 2) < 1$ and $\limsup \Re Z_N(k) < 1$ (§5 L197–300) | Paper proof + Open estimate (1) | **ACCEPT** | None | Unique minimum 3-adic valuation at $m = M = 3^j$ with strict gap $\ge j + 2 \ge 3$ over all odd $m < M$; $r_{n,k} \ne 0$ for $k \in \{1, 3\}$; constants $\eta/24$, $\eta/(12k)$, uniform error $< \frac{1}{45} < \frac{1}{8}$, and $8 A_N(ka)^2 \le 1 - \Re Z_N(k) \le \pi^2 A_N(ka)$ all exact. |
| **C1.7** | Alternative-numerator limitation at large $M = 3^j$: elementary Chebyshev bound $\log(Q/3^{M+j}) \ge \frac{\log 2}{3} M - o(M)$ and CRT inclusion-exclusion producing $B \in \mathbb Z$ for each $a \in \{1, 1/3\}$ with $\gcd(B, Q) = 1$, $B \equiv P \pmod{3^{\lfloor M/12 \rfloor}}$, and $(R+2)$-nd tail corridor (2), forcing zero frequency-3 guarded hits (§6 L301–381) | Paper proof | **ACCEPT** | None | Self-contained binomial/Chebyshev estimates require no external PNT; $\log X \ge \frac{\log(4/3)}{6} M - o(M)$ with $\frac{\log(4/3)}{6} > 0$; $r = O(M/\log M) = o(M)$ primes excluded with lattice error $\le 2^r < X 2^{-r}$; preserved vs. omitted constraints stated honestly. |
| **C1.8** | Scope verdict ("no advance on the original digit law"), prior status preservation (`CC-05`, `GF-524`/`GF-530` with Krisman `External input`, `GF-587`, `OB-10`–`OB-14`), Pell pause respect (`GF-592`/`BA-312`), and exact rational `checker.py` replay (§7 L382–409, `checker.py`, `inputs.json`, `expected_output.txt`) | Paper proof (scope) + Finite certificate (`checker.py`) | **ACCEPT** | None | Replayed independently on Hail under `python3 -I -B` and `python3 -I -B -O` in `/tmp/p84_C1rev.aPk4oR`: exit `0`, empty stderr, pure-LF stdout byte-identical (`670` bytes, SHA-256 `be0165e1…`) to `expected_output.txt`; zero benchmark or registry edits. |

---

## 1. Event Setup, Quantifiers, and Surviving Diagonal (§1)

1. **Quantifier order and single-event discipline.** Section 1 fixes a countable real field $F$ containing the 50-constant benchmark roster (`BC-01`–`BC-50`) and $\ell = \ln 2$ **before** drawing the `LS-29` block-permutation partition $(D_i)_{i \ge 0}$ of the positive odd integers under schedule (S) (with a fixed nonempty compact zero-box-dimension background $C$ satisfying $0 \in C \cup \{0\}$, as linked directly to `LS-38 §1`). Intersecting the probability-one events of `LS-30` and `LS-31` on this common probability space yields one probability-one event $\Omega$ on which:
   - Every nonempty proper union of classes has sum $z = \sum_{m \in \bigcup_{i \in S} D_i} \frac{2}{m 3^m} \in (0, \ell)$ transcendental over $F$ (`LS-30`), and every nonconstant rational function over $F$ evaluated at $z$ (off poles) is absolutely normal (`LS-31`).
   - Because `LS-30` and `LS-31` already quantify over all post-selected bounded indicator patterns and over the countable ring $F[t]$ before sampling, both the nonempty proper class union $z$ and the target $a \in F$ may be chosen on $\Omega$.
   - Lines 38–40 explicitly guard against any uncountable overclaim: any fixed target (such as the alternating-block real in §3 or a binary-normal real in §4) can be adjoined to $F$ before the draw while keeping $F$ countable, and **no single event over all real targets is claimed**.
2. **Real complement and character split.** Putting $w = a - z \in \mathbb R$ yields the true positive complementary subseries at $a = \ell$, and a real (possibly negative) difference for general $a \in F$. In every integer base $b \ge 2$ and integer row $(h, k) \in \mathbb Z^2$,
   $$h z + k w = (h - k) z + k a.$$
   - For $h \ne k$, $R_{h,k}(t) = (h - k)t + ka \in F[t]$ is nonconstant affine over $F$, so `LS-31` gives $\frac{1}{N}\sum_{n < N} \exp(2\pi i b^n (hz + kw)) \to 0$ (including both marginals $(h, 0)$ and $(0, k)$, even when $a = 0$ where $w = -z$).
   - For $h = k \ne 0$, $z$ cancels identically in $\mathbb R$ before reduction modulo $1$, so at **every** finite prefix $N$, $\frac{1}{N}\sum_{n < N} \exp(2\pi i b^n k(z + w)) = \frac{1}{N}\sum_{n < N} \exp(2\pi i k b^n a)$. For $a = 1/3 \in F$, all off-diagonal modes vanish in the limit with the very same $z$, while row $(3, 3)$ equals $1$ at every $n$ in every integer base $b \ge 2$.

---

## 2. Exact Finite Carry Identity, Seam/Dyadic Handling, and `liminf`/`limsup` Equivalences (§2)

Let $\{x\} = x - \lfloor x \rfloor \in [0, 1)$ for all $x \in \mathbb R$ (under which dyadic rationals have terminating binary expansions). For any real pair $(z, w) \in \mathbb R^2$ with $a = z + w$ and any $n \ge 0$, set $u_n = \{2^n z\}$, $v_n = \{2^n w\}$, $t_n = \{2^n a\}$, $c_n = \lfloor u_n + v_n \rfloor$, and $d_n = \lfloor 2 t_n \rfloor$.

1. **Unconditional row identities across negative complements, seams, and dyadic points.**
   - **Carry relation $c_n = u_n + v_n - t_n$:** In $\mathbb R$, $2^n a = (\lfloor 2^n z \rfloor + \lfloor 2^n w \rfloor) + (u_n + v_n)$ with $\lfloor 2^n z \rfloor + \lfloor 2^n w \rfloor \in \mathbb Z$ regardless of the signs of $z$, $w$, or $a$. Since $\{m + y\} = \{y\}$ for all $m \in \mathbb Z$ and $y \in \mathbb R$, $t_n = \{2^n a\} = \{u_n + v_n\} = (u_n + v_n) - \lfloor u_n + v_n \rfloor = u_n + v_n - c_n$. Because $u_n, v_n \in [0, 1)$, $u_n + v_n \in [0, 2)$, whose only integer values are:
     - $u_n + v_n = 0$ ($u_n = v_n = 0$): $c_n = 0$ and $t_n = 0$;
     - $u_n + v_n = 1$ (the exact diagonal seam): $c_n = \lfloor 1 \rfloor = 1$ and $t_n = \{1\} = 0$.
     In all four cases ($= 0$, $\in (0, 1)$, $= 1$, $\in (1, 2)$), $c_n = u_n + v_n - t_n$ holds identically.
   - **Digit shift relation $d_n = 2 t_n - t_{n+1}$:** Writing $\{a\} = \sum_{j \ge 1} b_j 2^{-j}$ with $(b_j) \in \{0, 1\}^{\mathbb N}$ not eventually all $1$, $\sum_{m \ge 1} b_{n+m} 2^{-m} \in [0, 1)$, so $t_n = \sum_{m \ge 1} b_{n+m} 2^{-m}$ and $d_n = \lfloor 2 t_n \rfloor = b_{n+1}$ is literally digit $n+1$ after the binary point. Moreover $2^{n+1} a = 2\lfloor 2^n a \rfloor + 2 t_n$ gives $t_{n+1} = \{2 t_n\} = 2 t_n - \lfloor 2 t_n \rfloor = 2 t_n - d_n$, including at the half-bit cut $t_n = 1/2$ where $d_n = \lfloor 1 \rfloor = 1$ and $t_{n+1} = \{1\} = 0$.
   - **Telescoping over $0 \le n < N$ ($N \ge 1$):** Adding the two row identities gives $c_n + d_n = (u_n + v_n) + (t_n - t_{n+1})$. Summing over $0 \le n < N$ and dividing by $N$ yields the exact finite identity for **every** real pair $(z, w)$ and **every** $N \ge 1$:
     $$C_N + D_{1,N} = \frac{1}{N}\sum_{n < N}(u_n + v_n) + \frac{t_0 - t_N}{N}.$$
2. **Marginal limit and bypassing the 2D seam discontinuity.** On the `LS-38` event, both $z$ and $w = a - z$ are normal in base $2$, so $(u_n)$ and $(v_n)$ are each uniformly distributed on $[0, 1)$. Because the map $[x] \mapsto \{x\}$ on $\mathbb T$ is bounded and continuous outside $\{[0]\}$ with $\lambda(\{[0]\}) = 0$, Portmanteau / Riemann-integrable equidistribution gives $N^{-1}\sum_{n < N} u_n \to 1/2$ and $N^{-1}\sum_{n < N} v_n \to 1/2$, while $|t_0 - t_N|/N < 1/N \to 0$. Thus $C_N + D_{1,N} \to 1$, i.e., with $D_{0,N} = 1 - D_{1,N}$:
   $$C_N - D_{0,N} \longrightarrow 0 \qquad (N \to \infty).$$
   As C1 rightly notes (lines 78–80), this algebraic telescoping is indispensable: at $a = 0$ or $1$, the 2D weak limit $\Phi_*(\lambda \otimes \delta_0)$ concentrates $100\%$ of its mass on the discontinuity seam $u + v = 1$ of $(u, v) \mapsto \lfloor u + v \rfloor$, so weak convergence of the 2D empirical measure $\nu_N$ alone cannot determine $\lim C_N$ (for example, $(u_n, 1 - u_n - 2^{-n-2})$ has the same 2D weak limit with carry $0$ instead of $1$).
3. **Exact `liminf`/`limsup` equivalences.** Because $C_N - D_{0,N} \to 0$,
   $$\liminf_{N \to \infty} D_{0,N} = \liminf_{N \to \infty} C_N, \qquad \liminf_{N \to \infty} D_{1,N} = \liminf_{N \to \infty}(1 - D_{0,N}) = 1 - \limsup_{N \to \infty} D_{0,N} = 1 - \limsup_{N \to \infty} C_N.$$
   Consequently, simple binary normality of $a$ ($D_{1,N} \to 1/2$) is equivalent to $C_N \to 1/2$, and lower digit frequencies $\liminf D_{0,N} \ge \alpha$, $\liminf D_{1,N} \ge \beta$ are equivalent to $\liminf C_N \ge \alpha$, $\limsup C_N \le 1 - \beta$ with **zero loss in the constants $\alpha, \beta$**.

---

## 3. Unsigned Agreement Limit Along Every Prefix Sequence and Overlap Audit (§3)

### 3.1 Rigorous check of torus boundary nullity and every-prefix compactness

Let $e_n = \mathbf 1_{\lfloor 2 u_n \rfloor = \lfloor 2 v_n \rfloor}$, $E_N = N^{-1}\sum_{n < N} e_n$, $\|x\| = \min(\{x\}, 1 - \{x\})$, and $A_N(x) = N^{-1}\sum_{n < N} \|2^n x\|$.

1. **Cylinder boundary in $\mathbb T^2$ and nullity under $\Phi_*(\lambda \otimes \mu)$ for arbitrary $\mu$.** Identify $[0, 1)$ with $\mathbb T = \mathbb R/\mathbb Z$ via $\pi(x) = x + \mathbb Z$, and set $I_0 = \pi([0, 1/2))$, $I_1 = \pi([1/2, 1)) = \mathbb T \setminus I_0$. Then $e_n = \mathbf 1_{S_{\mathrm{agree}}}([2^n z], [2^n w])$ where $S_{\mathrm{agree}} = (I_0 \times I_0) \cup (I_1 \times I_1) \subset \mathbb T^2$. In the product topology on $\mathbb T^2$, $\overline{I_0} = \pi([0, 1/2])$, $I_0^\circ = \pi((0, 1/2))$, $\overline{I_1} = \pi([1/2, 1])$, and $I_1^\circ = \pi((1/2, 1))$, so
   $$\partial_{\mathbb T^2} S_{\mathrm{agree}} = \overline{S_{\mathrm{agree}}} \setminus S_{\mathrm{agree}}^\circ = (\{[0], [1/2]\} \times \mathbb T) \cup (\mathbb T \times \{[0], [1/2]\}).$$
   For **any** Borel probability measure $\mu \in \mathcal P(\mathbb T)$, let $\sigma = \Phi_*(\lambda \otimes \mu)$ where $\Phi(u, t) = (u, t - u) \bmod 1$. Its first marginal is $(\mathrm{pr}_1)_*\sigma = \lambda$, and for every Borel $B \subseteq \mathbb T$ its second marginal satisfies
   $$(\mathrm{pr}_2)_*\sigma(B) = \int_{\mathbb T} \lambda(\{u \in \mathbb T : t - u \in B\})\,d\mu(t) = \int_{\mathbb T} \lambda(t - B)\,d\mu(t) = \lambda(B)$$
   by translation- and inversion-invariance of Haar probability $\lambda$ on $\mathbb T$. Hence **both** marginals of $\sigma$ are unconditionally $\lambda$ (even when $\mu$ is purely atomic, such as $\delta_0$ or $\delta_{1/2}$), giving
   $$\sigma(\partial_{\mathbb T^2} S_{\mathrm{agree}}) \le \lambda(\{[0], [1/2]\}) + \lambda(\{[0], [1/2]\}) = 0 + 0 = 0.$$
2. **Exact fibre integral for all $t \in [0, 1)$.** Fix $t \in [0, 1)$ and evaluate $I(t) = \int_0^1 \mathbf 1_{Q_0 \cup Q_1}(u, \{t - u\})\,du$ where $Q_0 = [0, 1/2)^2$ and $Q_1 = [1/2, 1)^2$:
   - On $Q_0$, $0 \le u < 1/2$ and $0 \le v < 1/2$ imply $0 \le u + v < 1$ in $\mathbb R$ (no wrap modulo $1$). Since $t \in [0, 1)$ as well, $v = \{t - u\} \in [0, 1/2)$ holds if and only if $u + v = t$ in $\mathbb R$ (except at the single null point $u = 0$ when $t = 0$, where $v = \{0\} = 0$), i.e., $0 \le t - u < 1/2 \iff u \in (t - 1/2, t]$. For $0 \le t \le 1/2$, $[0, 1/2) \cap (t - 1/2, t]$ has Lebesgue measure $t$; for $1/2 < t < 1$, $[0, 1/2) \cap (t - 1/2, t] = (t - 1/2, 1/2)$ has Lebesgue measure $1/2 - (t - 1/2) = 1 - t$. In both regimes $Q_0$ contributes $\min(t, 1 - t) = \|t\|$.
   - On $Q_1$, the bijection $(u, v) \mapsto (u - 1/2, v - 1/2) \bmod 1$ on $\mathbb T^2$ preserves Haar measure, maps $I_1 \times I_1$ onto $I_0 \times I_0$, and preserves the sum modulo $1$ because $(u - 1/2) + (v - 1/2) = u + v - 1 \equiv u + v \pmod 1$. Hence $Q_1$ contributes the exact same measure $\|t\|$, giving $I(t) = 2\|t\|$ for every $t \in [0, 1)$ (including $0$ at $t = 0$ and $1$ at $t = 1/2$).
3. **Every-prefix convergence via weak-* compactness.** Let $(N_k)_{k \ge 1}$ be **any** sequence of prefix lengths with $N_k \to \infty$. Because $\mathbb T$ is compact metrizable, $\mathcal P(\mathbb T)$ is sequentially weak-* compact (Prokhorov / Banach–Alaoglu), so a further subsequence $N_{k_j} \to \infty$ satisfies $\mu_{N_{k_j}}(a; 2) \Rightarrow \mu$ for some $\mu \in \mathcal P(\mathbb T)$. By `LS-38 §3`, along the **same** subsequence $N_{k_j}$, the paired empirical measures satisfy $\nu_{N_{k_j}} \Rightarrow \sigma = \Phi_*(\lambda \otimes \mu)$. Since $\sigma(\partial_{\mathbb T^2} S_{\mathrm{agree}}) = 0$, the Portmanteau theorem and Fubini yield
   $$E_{N_{k_j}} = \nu_{N_{k_j}}(S_{\mathrm{agree}}) \longrightarrow \sigma(S_{\mathrm{agree}}) = \int_{\mathbb T} 2\|t\|\,d\mu(t).$$
   Meanwhile $[t] \mapsto 2\|t\|$ is continuous on $\mathbb T$, so $2 A_{N_{k_j}}(a) = \int_{\mathbb T} 2\|t\|\,d\mu_{N_{k_j}}(a; 2)(t) \to \int_{\mathbb T} 2\|t\|\,d\mu(t)$, giving $E_{N_{k_j}} - 2 A_{N_{k_j}}(a) \to 0$. Since every sequence $N_k \to \infty$ admits a further subsequence along which $E_N - 2 A_N(a)$ tends to $0$, $E_N - 2 A_N(a) \to 0$ along the **entire** sequence $N \to \infty$, with no assumption that $\mu_N(a; 2)$ converges globally and no rate hypothesis.

### 3.2 Quantitative transition inequalities, lower frequencies, and counterexample

1. **Exact binary tail expansion of $2\|t_n\|$ (including dyadics).** Let $T_N = \sum_{n=0}^{N-1} \mathbf 1_{d_n \ne d_{n+1}}$ (which differs from the count of internal changes among $d_0, \dots, d_{N-1}$ by $\mathbf 1_{d_{N-1} \ne d_N} \in \{0, 1\}$). Checking all four quarter-intervals of $[0, 1)$ confirms $d_n \ne d_{n+1} \iff t_n \in [1/4, 3/4)$ (exact at the half-open endpoints $1/4, 1/2, 3/4$), where $2\|t_n\| \ge 1/2$; summing over $n < N$ gives $\frac{T_N}{2N} \le 2 A_N(a)$. For the upper bound, since $t_n = \sum_{m \ge 0} d_{n+m} 2^{-(m+1)} \in [0, 1)$ never ends in all $1$s:
   - if $d_n = 0$ ($t_n < 1/2$), $2\|t_n\| = 2 t_n = \sum_{j \ge 1} d_{n+j} 2^{-j} = \sum_{j \ge 1} 2^{-j} \mathbf 1_{d_n \ne d_{n+j}}$;
   - if $d_n = 1$ ($t_n \ge 1/2$), $2\|t_n\| = 2(1 - t_n) = \sum_{j \ge 1} (1 - d_{n+j}) 2^{-j} = \sum_{j \ge 1} 2^{-j} \mathbf 1_{d_n \ne d_{n+j}}$ (including at $t_n = 1/2$, where $d_n = 1$, $d_{n+j} = 0$ for $j \ge 1$, and both sides equal $1$).
   Using $\mathbf 1_{d_n \ne d_{n+j}} \le \sum_{i=0}^{j-1} \mathbf 1_{d_{n+i} \ne d_{n+i+1}}$ and summing over $0 \le n < N$: for every $i \ge 0$ (both $i \le N$ and $i > N$), $\sum_{m=i}^{N-1+i} \mathbf 1_{d_m \ne d_{m+1}} \le T_N + \min(i, N) \le T_N + i$, so $\sum_{n < N} \mathbf 1_{d_n \ne d_{n+j}} \le \sum_{i=0}^{j-1}(T_N + i) = j T_N + \frac{j(j-1)}{2}$. Multiplying by $2^{-j}$ and summing over $j \ge 1$ using $\sum_{j \ge 1} j 2^{-j} = 2$ and $\sum_{j \ge 1} \frac{j(j-1)}{2} 2^{-j} = 2$ gives $\sum_{n < N} 2\|t_n\| \le 2 T_N + 2$, proving
   $$\frac{T_N}{2N} \le 2 A_N(a) \le \frac{2 T_N + 2}{N}.$$
2. **Digit-frequency consequence and simple-normality counterexample.** Because $0 \to 1$ and $1 \to 0$ changes alternate strictly along the sequence of change indices in $\{0, \dots, N-1\}$, each binary digit $i \in \{0, 1\}$ appears at least $\lfloor T_N / 2 \rfloor \ge (T_N - 1)/2$ times as a starting digit $d_n$ ($n < N$). Combining $D_{i,N} \ge \frac{T_N - 1}{2N}$ with $T_N \ge N A_N(a) - 1$ gives $D_{i,N} \ge \frac{1}{4}(2 A_N(a)) - \frac{1}{N}$, hence $\liminf D_{i,N} \ge \frac{1}{4}\liminf E_N$. Conversely, concatenating $0^j 1^j$ for $j = 1, 2, \dots$ defines a non-terminating binary real $a$, fixed in $F$ before the draw, with $N_J = \sum_{j=1}^J 2j = J(J+1)$ bits after $J$ blocks, exact balance $D_{1,N_J} = 1/2$, next-block length $2(J+1) = O(\sqrt{N_J})$ (so $D_{1,N} \to 1/2$ and $C_N \to 1/2$), and only $2J - 1 < 2J$ internal changes through $N_J$ (so $T_N / N \to 0$, $E_N \to 0$, and $D^+(a; 2) = 1$).

### 3.3 Overlap audit against `GF-322`, `LS-38`, and `GF-307`

Package C1 exhibits **zero overclaiming of novelty**:
- It explicitly credits `LS-38` (§1 and §3) for the off-diagonal/diagonal Weyl split, joint normality criterion, and subsequential pushforward $\Phi_*(\lambda \otimes \mu)$, and `docs/phase84-logarithm.md` for proposing both binary diagnostics.
- It explicitly credits `GF-322` (`NormalityChecker/DigitRecurrenceConsolidation.lean:172` and `notes/phase44/w1-classical-intrinsic-sol.md` §D6) for already proving $D^+(a; 2) < 1 \iff \liminf (T_N / N) > 0 \iff \liminf A_N(a) > 0$ for every real target $a$, accurately distinguishing `GF-322`'s kernel-verified transition equivalence (`binary_positive_lower_transition_iff_strict_upper_discrepancy`) from its paper-proof nearest-integer step.
- It explicitly cites `GF-307`, `LS-13`, `GF-406`, and `GF-470` from the `BC-09` survey and makes **no priority claim** for either the carry calculation or the combined criterion $\liminf E_N > 0 \iff D^+(a; 2) < 1$. Indeed, inspecting `GF-307` (`NormalityChecker/ArithmeticBalance.lean:345`, `collective_binary_digit_balance`) confirms that substituting $\sum_{n < N} d_n(x) = \sum_{n < N} u_n(x) + u_0(x) - u_N(x)$ and $c_m = u_m + v_m - t_m$ ($m \in \{0, N\}$) transforms `collective_binary_digit_balance` directly into §2's finite carry identity, fully validating C1's disclaimer of priority.

---

## 4. Hostile Controls (§4)

All five rows of the §4 control table on the common `LS-38` event check out identically:
- **$a = 0$ or $1$:** $t_n = 0$, $d_n = 0$. Because $z$ is transcendental over $F \supseteq \mathbb Q$, $z$ is non-dyadic, so $u_n \in (0, 1) \setminus \{1/2\}$ and $v_n = 1 - u_n \in (0, 1) \setminus \{1/2\}$ for all $n \ge 0$; thus $u_n + v_n = 1$ ($c_n = 1$) and $\lfloor 2 u_n \rfloor \ne \lfloor 2 v_n \rfloor$ ($e_n = 0$) at every row, giving limiting means `(1, 0, 0)`.
- **$a = 1/2$:** At $n = 0$, $t_0 = 1/2$, $d_0 = 1$; non-dyadicity of $z$ puts either $u_0, v_0 = 1/2 - u_0 \in (0, 1/2)$ ($c_0 = 0, e_0 = 1$) or $u_0, v_0 = 3/2 - u_0 \in (1/2, 1)$ ($c_0 = 1, e_0 = 1$), so $c_0 = \mathbf 1_{u_0 > 1/2}$ and $e_0 = 1$. Every row $n \ge 1$ reduces to $t_n = 0$ with $c_n = 1, d_n = 0, e_n = 0$, boundary term $(t_0 - t_N)/N = 1/(2N)$, and limiting means `(1, 0, 0)`.
- **$a = 1/3$:** 2-cycle $(1/3, 2/3)$ gives digits $(0, 1)$ (`Ones = 1/2`), vanishing boundary correction at even $N$, `Carry = 1/2`, and fibre agreement mass $2\|1/3\| = 2\|2/3\| = 2/3$ on both phases (`Agreements = 2/3`). Thus periodic $1/3$ passes carry balance, digit balance, and strict upper discrepancy ($D^+(1/3; 2) = 2/3 < 1$) while failing joint and scalar full normality at $(3, 3)$.
- **$a = 1/5$:** 4-cycle $(1/5, 2/5, 4/5, 3/5)$ gives digits $(0, 0, 1, 1)$ (`Ones = 1/2`, `Carry = 1/2`) and fibre agreement masses $(2/5, 4/5, 2/5, 4/5)$, mean `3/5`.
- **Binary-normal target $a \in F$ (fixed before draw):** $\mu_N(a; 2) \Rightarrow \lambda$ gives paired Haar limit $\lambda \otimes \lambda$, `Ones = 1/2`, `Carry = 1/2`, and `Agreements` $= \int_0^1 2\|t\|\,dt = 4 \int_0^{1/2} t\,dt = 1/2$.

---

## 5. Mandatory Independent Check of the Diagonal Valuation, Frequency-3 Separation, and Open Estimate (§5)

### 5.1 Independent proof that $v_3(Q) = M + j$ and $v_3(P) = 0$ at $M = 3^j$ (zero extra 3-adic cancellation)

Fix $j \ge 1$, put $M = 3^j$ (an odd integer $\ge 3$), and define
$$f_m = \frac{2}{m 3^m} \quad (m \ge 1\text{ odd}), \qquad H_M = \sum_{\substack{1 \le m \le M \\ m\text{ odd}}} f_m = \frac{P}{Q}$$
in lowest terms ($\gcd(P, Q) = 1$, $Q > 0$; note $H_M > 0$ so $P > 0$).

1. **Exact 3-adic valuation of each summand.** Because $3 \nmid 2$, $v_3(2) = 0$, so for every odd $m \ge 1$,
   $$v_3(f_m) = v_3(2) - v_3(m 3^m) = -(m + v_3(m)).$$
   - At the terminal summand $m = M = 3^j$ (which is odd and present in $H_M$): $v_3(M) = j$, so
     $$v_3(f_M) = -(M + j) = -(3^j + j).$$
   - At **every earlier odd summand** $1 \le m < M = 3^j$:
     1. If $v_3(m) \ge j$, then $3^j \mid m$, which for $m \ge 1$ forces $m \ge 3^j = M$, contradicting $m < M$. Hence $v_3(m) \le j - 1$.
     2. Because both $m$ and $M$ are odd with $m < M$, $m \le M - 2$ (and even sharper: for $m = 3^j - 2 \cdot 3^r$ with $0 \le r \le j - 1$, $m + v_3(m) = 3^j - 2 \cdot 3^r + r$ attains its maximum over odd $m < M$ at $r = 0$, namely $M - 2$).
     Therefore every odd $1 \le m < M$ satisfies
     $$m + v_3(m) \le M - 2 = (M + j) - (j + 2) \le M + j - 3 < M + j, \qquad v_3(f_m) \ge -(M - 2) > -(M + j).$$
2. **Direct integer-clearing proof that no extra factor of $3$ can ever cancel.** Let $D' = \operatorname{lcm}\{m / 3^{v_3(m)} : 1 \le m \le M,\; m\text{ odd}\}$, so $D' \in \mathbb Z_{>0}$ and $\gcd(D', 3) = 1$. Multiplying $H_M$ by $3^{M+j} D'$ clears every denominator and separates $m = M$ (where $M / 3^{v_3(M)} = 1$) from $m < M$:
   $$3^{M+j} D' H_M = 2 D' + \sum_{\substack{1 \le m < M \\ m\text{ odd}}} 2 \cdot \frac{D'}{m / 3^{v_3(m)}} \cdot 3^{(M + j) - (m + v_3(m))}.$$
   Every term in the sum over $m < M$ is an integer multiple of $3^{j+2}$ (hence divisible by $3^3 = 27$), whereas $3 \nmid 2 D'$ because $\gcd(D', 3) = 1$. Thus $N_M := 3^{M+j} D' H_M \in \mathbb Z$ satisfies
   $$N_M \equiv 2 D' \not\equiv 0 \pmod{3} \quad (\text{indeed}\pmod{3^{j+2}}), \qquad \text{so } v_3(N_M) = 0.$$
   From $\frac{P}{Q} = H_M = \frac{N_M}{3^{M+j} D'}$ we have $3^{M+j} D' P = Q N_M$. Taking $v_3$ gives $(M + j) + v_3(P) = v_3(Q) + 0$. Because $\gcd(P, Q) = 1$, $\min(v_3(P), v_3(Q)) = 0$; since $v_3(P) \ge 0$, $v_3(Q) = M + j + v_3(P) \ge M + j > 0$, forcing $v_3(P) = 0$ and
   $$v_3(Q) = M + j = 3^j + j \qquad \text{for every } j \ge 1.$$
3. **Why restricting to $M = 3^j$ is essential (off-cutoff cancellation witness).** If $M$ is **not** restricted to powers of $3$, extra 3-adic cancellation **does** occur! Specifically, for any $j \equiv 2 \pmod 6$, $M' = 3^j + j$ is odd with $v_3(M') = 0$ and $M' \equiv 2 \pmod 3$. In $H_{M'}$, **two** summands tie for the minimum valuation $-(3^j + j)$: $m = 3^j$ ($3^j + v_3(3^j) = 3^j + j$) and $m = M' = 3^j + j$ ($M' + v_3(M') = 3^j + j$). Their sum is
   $$f_{3^j} + f_{M'} = \frac{2}{3^{3^j + j}}\left(1 + \frac{1}{M'}\right) = \frac{2(M' + 1)}{M' \, 3^{3^j + j}},$$
   where $3 \mid (M' + 1)$! Already at $j = 2$, $M' = 3^2 + 2 = 11$, $f_9 + f_{11} = \frac{24}{11 \cdot 3^{11}} = \frac{8}{11 \cdot 3^{10}}$ has valuation $-10$, while all $m \in \{1, 3, 5, 7\}$ have valuation $\ge -7 > -10$, so $v_3(\operatorname{den}(H_{11})) = 10 < 11$ (verified on Hail). Package C1's choice of $M = 3^j$ completely eliminates such ties by maintaining a strict valuation gap $\ge j + 2 \ge 3$.

### 5.2 Residue valuations, frequency-3 rejection of $a = 1, 1/3$, and Open Estimate (1)

1. **Tail bracket and head approximation.** Since $\sum_{m \ge 1\text{ odd}} f_m = 2\operatorname{artanh}(1/3) = \ln 2 = \ell$ and $0 < f_{m+2}/f_m = \frac{m}{9(m+2)} < \frac{1}{9}$ for every odd $m \ge 1$, summing the strict geometric bound gives
   $$f_{M+2} < \ell - H_M < f_{M+2}\sum_{r=0}^\infty 9^{-r} = \frac{9}{8} f_{M+2} = \frac{9}{8}\cdot\frac{2}{(M+2)3^{M+2}} = \frac{1}{4(M+2)3^M}.$$
   By 1-Lipschitzness $|\|x\| - \|y\|| \le |x - y|$, for $k \in \{1, 3\}$, $|S_k(M) - M A_M(k\ell)| \le \sum_{n=0}^{M-1} k 2^n (\ell - H_M) < \frac{k(2^M - 1)}{4(M+2)3^M}$.
2. **Residue valuations and doubling bound.** Let $r_{n,k} \in \{0, \dots, Q - 1\}$ be the least nonnegative residue of $k 2^n P \bmod Q$, so $r_{n,k} = k 2^n P - q_{n,k} Q$ for some $q_{n,k} \in \mathbb Z$. For $k \in \{1, 3\}$ and $j \ge 1$, $v_3(k 2^n P) = v_3(k) \le 1$, whereas if $q_{n,k} \ne 0$ then $v_3(q_{n,k} Q) \ge v_3(Q) = M + j \ge 4 > 1 \ge v_3(k)$. By strict ultrametricity:
   - $r_{n,k}$ is **never zero** (so `v3(r)` in `checker.py` is always called on a positive integer), and $v_3(r_{n,k}) = v_3(k)$;
   - $v_3(Q - r_{n,k}) = \min(v_3(Q), v_3(r_{n,k})) = v_3(k)$.
   Since $3^{v_3(k)} = k$ for $k \in \{1, 3\}$, both $r_{n,k} \ge k$ and $Q - r_{n,k} \ge k$, so $\delta_n := \|k 2^n H_M\| = \min(r_{n,k}, Q - r_{n,k})/Q \ge k/Q$. Either $\delta_{n_*} \ge 1/4$ for some $n_* < M$ (giving $S_k(M) \ge 1/4$), or $\delta_n < 1/4$ for all $0 \le n < M$, in which case $\delta_{n+1} = \|2(k 2^n H_M)\| = 2\delta_n$ at every step $0 \le n \le M - 2$, giving $S_k(M) = (2^M - 1)\delta_0 \ge \frac{k(2^M - 1)}{Q}$. Hence
   $$S_k(M) \ge \min\left(\frac{1}{4}, \frac{k(2^M - 1)}{Q}\right) > 0.$$
   At $k = 3$, both rational controls $a = 1$ and $a = 1/3$ satisfy $3a \in \mathbb Z$, so every row distance is identically $0$ (rejecting both controls simultaneously, whereas $k = 1$ rejects $1$ but not $1/3$). However, $Q \ge 3^{M+j} = M 3^M$, so $\frac{k(2^M - 1)}{Q} \le \frac{k}{M}(2/3)^M \to 0$ exponentially; C1 accurately states that this bound tends to zero, asserts no $p$-adic valuation of the real number $\ell$ or a complex Weyl sum, and cannot by itself force $\liminf A_N > 0$.
3. **Bidirectional verification of Open Estimate (1) and Weyl real-part bounds.** Condition (1) asks for $\eta > 0$ such that $\#\{0 \le n < M : Q/8 \le r_{n,k} \le 7Q/8\} \ge \eta M$ for all sufficiently large $j$ ($M = 3^j$).
   - *(1) $\implies D^+(k\ell; 2) < 1$ (and $D^+(\ell; 2) < 1$):* Under (1), $S_k(M) \ge \eta M / 8$. For any $N$ in $M \le N < 3M$, nonnegativity of $\|2^n(k\ell)\|$ gives $N A_N(k\ell) \ge M A_M(k\ell) \ge S_k(M) - o(1) \ge \eta M / 8 - o(1)$; dividing by $N < 3M$ gives $\liminf_{N \to \infty} A_N(k\ell) \ge \eta / 24 > 0$, hence $D^+(k\ell; 2) < 1$ by `GF-322`. Using $\|kt\| \le k\|t\|$, $A_N(\ell) \ge \frac{1}{k} A_N(k\ell)$ gives $\liminf E_N = 2\liminf A_N(\ell) \ge \frac{\eta}{12k} > 0$ and $D^+(\ell; 2) < 1$ for $k \in \{1, 3\}$ (while $a = 1/3$ shows $D^+(a; 2) < 1 \not\Rightarrow D^+(3a; 2) < 1$ for general targets).
   - *$D^+(k\ell; 2) < 1 \implies$ (1):* By `GF-322`, $D^+(k\ell; 2) < 1$ implies a positive lower density $\eta_0 > 0$ of binary digit changes of $k\ell$, at each of which $\|k 2^n \ell\| \ge 1/4$. Because $H_M$ has ternary precision $3^{-M}$ while $n < M$ shifts only by $2^n \le 2^{M-1}$, the uniform phase error across **all** $0 \le n < M$ satisfies
     $$|k 2^n \ell - k 2^n H_M| \le \frac{k 2^{M-1}}{4(M+2)3^M} = \frac{k}{8(M+2)}\left(\frac{2}{3}\right)^M \le \frac{1}{45} < \frac{1}{8}$$
     already for every $j \ge 1$! Hence every true digit-change start $n < M$ satisfies $\|k 2^n H_M\| \ge 1/4 - 1/8 = 1/8$, i.e., $Q/8 \le r_{n,k} \le 7Q/8$, proving (1) with $\eta = \eta_0$.
   - *Cosine equivalence:* On $\theta = \pi\|x\| \in [0, \pi/2]$, $\frac{2}{\pi}\theta \le \sin\theta \le \theta$ gives $8\|x\|^2 \le 1 - \cos(2\pi x) = 2\sin^2(\pi\|x\|) \le 2\pi^2\|x\|^2$. By Cauchy–Schwarz and $\|x\|^2 \le \frac{1}{2}\|x\|$, averaging over $n < N$ yields $8 A_N(ka)^2 \le 1 - \Re Z_N(k) \le \pi^2 A_N(ka)$, making (1) at $a = \ell$ equivalent to $\limsup \Re Z_N(k) < 1$.

---

## 6. Alternative-Numerator Obstruction: Elementary Proof & Preserved vs. Omitted Constraints (§6)

### 6.1 Step-by-step verification of §6

At large $M = 3^j$, put $L = \lfloor M/12 \rfloor$, $K = \lfloor M/24 \rfloor$, $R = M + 2K$, and $W = H_R - H_M$.
1. **Parity of $R$ and genuine corridor.** Because $M = 3^j$ is odd and $2K$ is even, $R = M + 2K$ is **odd**, so the next odd index is indeed $R + 2$, and $\ell - P/Q = W + (\ell - H_R) \in (W + f_{R+2}, W + \frac{9}{8} f_{R+2})$. Moreover, iterating $f_{m+2} < \frac{1}{9} f_m$ gives $W + \frac{9}{8} f_{R+2} \le \frac{9}{8} f_{M+2} = \frac{1}{4(M+2)3^M}$ (strictly $<$ whenever $K \ge 1$). Thus for $a \in \{1, 1/3\}$ ($3a \in \mathbb Z$), any $B$ obeying corridor (2), $W + f_{R+2} < a - B/Q < W + \frac{9}{8} f_{R+2}$, satisfies $\sum_{n < M} \|3 \cdot 2^n (B/Q)\| \le \frac{3(2^M - 1)}{4(M+2)3^M} \le \frac{7}{180} < \frac{1}{8}$ (zero guarded hits at $k = 3$; and at $k = 1$ as well when $a = 1$).
2. **Self-contained Chebyshev bounds on $\theta(M) - \theta(M/3)$ (zero PNT dependency).**
   - For $M \ge 9$ ($j \ge 2$), $M/3 \ge 3$, so every prime $p \in (M/3, M]$ is an odd prime $\ne 3$ with $3p > M$; hence $p$ is the **unique** odd multiple of $p$ in $[1, M]$, giving $v_p(f_p) = -1$ and $v_p(f_m) = 0$ for all other odd $m \le M$. Thus $p \mid Q$ for every prime $M/3 < p \le M$, and $\log(Q / 3^{M+j}) \ge \theta(M) - \theta(M/3)$.
   - Using the row-$s$ Pascal central binomial coefficient $\binom{s}{\lfloor s/2 \rfloor} = \frac{s!}{\lfloor s/2 \rfloor! \lceil s/2 \rceil!} \le 2^s$: every prime $p \in (\lceil s/2 \rceil, s]$ divides $s!$ and exceeds $\lceil s/2 \rceil \ge \lfloor s/2 \rfloor$, so $\theta(s) - \theta(\lceil s/2 \rceil) \le s \log 2$. Since $s_{i+1} = \lceil s_i/2 \rceil$ obeys $s_i - 1 \le 2^{-i}(s - 1)$ and reaches $1$ in $O(\log s)$ steps, summing gives $\theta(s) \le (2s + O(\log s))\log 2$, so $\theta(M/3) \le \frac{2\log 2}{3} M + O(\log M)$.
   - Conversely, $\binom{M}{\lfloor M/2 \rfloor} \ge \frac{2^M}{M+1}$ (largest of $M+1$ terms summing to $2^M$), and in Legendre's valuation formula each prime power $p^t \le M$ contributes $\lfloor M/p^t \rfloor - \lfloor \lfloor M/2 \rfloor / p^t \rfloor - \lfloor \lceil M/2 \rceil / p^t \rfloor \in \{0, 1\}$, so $v_p \le \lfloor \log_p M \rfloor$ (at most $1$ for $p > \sqrt M$). Primes $p \le \sqrt M$ contribute at most $\sqrt M \log M$, giving $\theta(M) \ge M \log 2 - \sqrt M \log M - \log(M+1) = M \log 2 - o(M)$.
   - Subtracting yields $\log(Q / 3^{M+j}) \ge \theta(M) - \theta(M/3) \ge \frac{\log 2}{3} M - o(M)$.
3. **CRT inclusion-exclusion in the corridor.** Substituting $B = P + 3^L s$ into (2) restricts $s \in \mathbb R$ to an open interval $(\alpha, \beta)$ of length
   $$X = \frac{Q \cdot \frac{1}{8} f_{R+2}}{3^L} = \frac{Q}{4(R+2)3^{R + 2 + L}}.$$
   Because $2K + L = 2\lfloor M/24 \rfloor + \lfloor M/12 \rfloor \le M/6$ and $R = M + 2K$,
   $$\log X \ge \left(\frac{\log 2}{3} M - o(M)\right) - \frac{\log 3}{6} M - o(M) = \frac{\log(4/3)}{6} M - o(M), \qquad \frac{\log(4/3)}{6} > 0.$$
   For $M \ge 12$ ($j \ge 3$), $L \ge 1$, so $B = P + 3^L s \equiv P \not\equiv 0 \pmod 3$ avoids $p = 3$ automatically. Every other prime $p \mid Q$ divides some odd $m \le M$ (so $5 \le p \le M$) and satisfies $\gcd(3^L, p) = 1$, excluding the single residue class $s \equiv -P(3^L)^{-1} \pmod p$. The number $r$ of such primes obeys $r \le \sqrt M + \frac{2\theta(M)}{\log M} = O(M / \log M) = o(M)$. For any subset $D$ of these $r$ primes with modulus $d = \prod_{p \in D} p$, the integer count of a single residue class in the open interval $(\alpha, \beta)$ equals $\lceil \beta' \rceil - \lfloor \alpha' \rfloor - 1$ for $(\alpha', \beta')$ of length $X / d$, which differs from $X / d$ by $\theta_1 + \theta_2 - 1 \in [-1, 1)$ (absolute error $\le 1$). Inclusion-exclusion over all $2^r$ subsets therefore gives survivor count at least
   $$X \prod_{\substack{p \mid Q \\ p \ne 3}}\left(1 - \frac{1}{p}\right) - 2^r \ge X 2^{-r} - 2^r = 2^r\left(\exp\big(\log X - 2r\log 2\big) - 1\right) > 0$$
   for all sufficiently large $M = 3^j$ because $\log X - 2r\log 2 \ge \frac{\log(4/3)}{6} M - o(M) \to +\infty$.

### 6.2 Exact audit of constraints preserved vs. constraints omitted

| Constraint on rational head $B / Q$ at $M = 3^j$ | Status in §6 surrogate $(a, B)$ ($a \in \{1, 1/3\}$) | Audit assessment |
|---|---|---|
| Exact reduced denominator $\operatorname{den}(B/Q) = Q = \operatorname{den}(H_M)$ (including $v_3(Q) = M + j$ and all odd primes $p \mid Q$) | **Preserved** ($\gcd(B, Q) = 1$) | Verified analytically and at $M \in \{81, 243, 729\}$ in `checker.py`. |
| Low ternary numerator digits $B \equiv P \pmod{3^{\lfloor M/12 \rfloor}}$ and binary shifts $k 2^n B \equiv k 2^n P \pmod{3^{\lfloor M/12 \rfloor + v_3(k)}}$ | **Preserved** ($B = P + 3^L s$) | Linearly many ternary places ($\lfloor M/12 \rfloor$) match the literal head numerator $P$. |
| Narrow $(R+2)$-nd Taylor tail bracket $W + f_{R+2} < x - B/Q < W + \frac{9}{8} f_{R+2}$ ($R = M + 2\lfloor M/24 \rfloor$) | **Preserved** (with target $x = a$ in place of $x = \ell$) | Matches the next $K = \lfloor M/24 \rfloor$ odd series terms $W = H_R - H_M$ to precision $\asymp 3^{-13M/12}/M$. |
| Non-3 prime CRT residues $P \bmod (Q / 3^{M+j})$ and upper ternary digits $P \bmod 3^{M+j}$ above $3^L$ | **Omitted** (exploited as CRT slack) | Explicitly identified by C1 (lines 6–8, 351–380): the non-3 prime product $\log(Q/3^{M+j}) \ge \frac{\log 2}{3}M - o(M)$ provides the degrees of freedom allowing $B/Q \to a$. |
| Initialized sequence / cross-cutoff additive transition $B_{3M}/Q_{3M} - B_M/Q_M = \sum_{M < m \le 3M} f_m$ | **Omitted** ($B$ depends on cutoff $M$ and fixed $a$) | Explicitly stated by C1 (lines 325–329, 380–381): *"The alternate numerators are **not** the initialized sums. They need not obey the exact updates between cutoffs... No impossibility for the full initialized sequence is claimed."* |

---

## 7. Honest Verdict, Benchmark/Pell Scope Audit, and Hail Independent Replay (§7)

### 7.1 Scope, benchmark invariance, and paused Pell route

1. **Honest verdict.** Package C1 leads (line 3) with **`Verdict for BC-09 — no advance on the original digit law`** and closes (§7 lines 391–394) by stating explicitly that no new positive lower digit frequency, strict discrepancy bound, prescribed ternary recurrence, or exact frequency is proved for the unchanged $\ln 2$.
2. **Benchmarks and prior citations.** Zero files under `docs/benchmarks/` or `docs/registry/` are modified. `CC-05` (logarithmic binary transitions), `GF-524` / `GF-530` (all-radix $N(1 - D_N)/(\log N)^2 \to \infty$ keeping the pinned Krisman `External input` visible, alongside `GF-530`'s sharpness witnesses with discrepancy tending to $1$), `GF-587` (open packet hypotheses on the ternary split), and occurrence rows `OB-10`–`OB-14` are all cited with accurate scopes and evidence labels.
3. **Paused Pell programme untouched.** Line 391 explicitly confirms *"No Pell recurrence is used"*, respecting the Phase 84 dispatch rule keeping `GF-592` / `BA-312` paused.

### 7.2 Code audit and Hail independent replay receipt

**Code audit (`notes/phase84/Logarithm/checker.py`).**
- Pure exact standard-library `fractions.Fraction` and arbitrary-precision `int` arithmetic; **zero** floating-point operations and **zero** `assert` statements (`check(...)` raises `ValueError`, so `-O` disables nothing).
- `fibre(t)` splits $[0, 1]$ at $\{0, 1/2, 1, t, (t + 1/2) \bmod 1\}$, on whose open subintervals $\lfloor 2u \rfloor$, $\lfloor 2((t-u)\bmod 1) \rfloor$, and $\lfloor u + ((t-u)\bmod 1) \rfloor$ are strictly constant, verifying exact Lebesgue fibre integrals `agree == 2 * dist(t)` and `carry == 1 - t`.
- `controls(inputs)` verifies cycle closure and exact `(carry, ones, agree)` means for all 5 controls (`0, 1, 1/3, 1/2, 1/5`), tests prefix telescoping, seam handling (`205` exact $u_n + v_n = 1$ seams across 6 rational splits including `-1/4` and `17/15`), pointwise mismatch at $(a, z, n) = (1, 1/2, 0)$ (`e_0 = 1` vs. fibre mass `0`), half-open endpoints $(1/2, 0)$, zero seam $(0, 0)$, and exact affine midpoint quadrature on the normal model.
- `heads(inputs)` and `surrogate(...)` verify $v_3(Q) = M + j$, $v_3(P) = 0$, $v_3(r_{n,k}) = v_3(k)$, the doubling lower bound, `weight == 2 * S_1(M)`, guarded hit counts at $M = 3^j$ for $j \in \{1, 2, 3, 4, 5, 6\}$ ($M \in \{3, 9, 27, 81, 243, 729\}$), and explicit coprime surrogate numerators $B \equiv P \pmod{3^{\lfloor M/12 \rfloor}}$ inside corridor (2) for both $a = 1$ and $a = 1/3$ at $M \in \{81, 243, 729\}$ with exact unfolded frequency-3 score $< 1/4$ (and $0$ guarded hits).

**Hail independent replay receipt (21 December 2026).**
Streamed the exact committed blobs from `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` over `ssh -o BatchMode=yes hail` (never WSL; `~/wave3b-timing` and `~/phase83-hail` untouched) into a private directory `mktemp -d /tmp/p84_C1rev.XXXXXX` (`/tmp/p84_C1rev.aPk4oR`, cleaned automatically on exit via `trap 'rm -rf "$d"' EXIT`):

- **Host & runtime:** `Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:25:25 UTC 2026 x86_64 GNU/Linux`, `Python 3.14.4`.
- **Reviewed blobs at `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb` (verified identical locally and on Hail, all pure LF with `CR=0`):**
  - `notes/phase84/Logarithm/README.md`: `18,317` bytes, SHA-256 `e5335b2879cc2dd78a36a7d00a823c7c345582f7e3a0f9af5de3d31a08350d12`
  - `notes/phase84/Logarithm/checker.py`: `5,359` bytes, SHA-256 `f41e562e67157a3f596db8c8b275641abaa6f89aa40e832d12eba6ee27c24c2b`
  - `notes/phase84/Logarithm/inputs.json`: `338` bytes, SHA-256 `90c597a05d507a19f3640a4a8455d08bb37a8807e00faf47020c8559a2e83398`
  - `notes/phase84/Logarithm/expected_output.txt`: `670` bytes, SHA-256 `be0165e1323842d1fc922ec3f2bfb61312395ca42d280a6e07f3b88b2485e52c`
- **Replay 1 (`python3 -I -B checker.py`):** exit code `0`, stderr `0` bytes, stdout `670` bytes (`CR=0`), SHA-256 `be0165e1323842d1fc922ec3f2bfb61312395ca42d280a6e07f3b88b2485e52c` (`cmp -s out_normal.txt expected_output.txt` PASS).
- **Replay 2 (`python3 -I -B -O checker.py`):** exit code `0`, stderr `0` bytes, stdout `670` bytes (`CR=0`), SHA-256 `be0165e1323842d1fc922ec3f2bfb61312395ca42d280a6e07f3b88b2485e52c` (`cmp -s out_opt.txt expected_output.txt` PASS; `cmp -s out_normal.txt out_opt.txt` PASS).
- **Independent reviewer check on Hail:** Standalone `Fraction` script inside `/tmp/p84_C1rev.aPk4oR` verified $v_3(Q) = M + j$ and $v_3(P) = 0$ across $j = 1, \dots, 7$ ($M = 3, \dots, 2187$, with $v_3(Q_{2187}) = 2194$) and verified the off-cutoff cancellation witness $v_3(\operatorname{den}(H_{11})) = 10 < 11$.

---

## 8. Required Repairs and Optional Minor Notes

- **Required repairs:** **None.** Every theorem, finite identity, limit argument, 3-adic valuation proof, and obstruction proof in `notes/phase84/Logarithm/README.md` is complete, accurate, and properly scoped.
- **Optional minor editorial polishes (non-blocking, zero mathematical gap):**
  1. *§5 L285 ("chord and tangent bounds"):* On $\theta = \pi\|x\| \in [0, \pi/2]$, $\sin\theta \ge \frac{2}{\pi}\theta$ is the chord bound while $\sin\theta \le \theta$ is the arc-length (sector-area) bound rather than the tangent bound $\theta \le \tan\theta$; the displayed inequality $8\|x\|^2 \le 1 - \cos(2\pi x) \le 2\pi^2\|x\|^2$ itself is sharp and exact.
  2. *§6 L303, L331, L366 (explicit small-$j$ threshold):* Under *"At every sufficiently large cutoff above"*, adding a parenthetical such as *"(in particular $j \ge 3$, $M \ge 27$, so $L \ge 2$ and $M/3 \ge 9 > 3$)"* makes the threshold where $3 \mid 3^L$ and $3 \notin (M/3, M]$ immediate at a glance before the asymptotic sieve regime kicks in (in `inputs.json`, surrogates already start at $j = 4, M = 81$).
