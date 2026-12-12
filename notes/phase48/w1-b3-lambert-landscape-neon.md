# Phase 48 · Wave 1 · Lane W1-B3 — Global Rational Classification, Positivity Horizon, and State-Space Structure of GF-432

Author: Antigravity / Gemini 4 Neon (Lane W1-B3). Cross-model review is not independent human peer review. Evidence labels follow `AGENTS.md`: **Paper proof**, **Finite certificate**, and **Open**. No files in `docs/registry/`, `docs/benchmarks/`, or `README.md` were edited. Companion exact verifier (zero floats, zero `assert` statements; passes identically under `python` and `python -O`): [phase48_b3_lambert_landscape_neon.py](../../scripts/phase48_b3_lambert_landscape_neon.py).

---

## Headline Results

For the **GF-432** binary divisibility-chain Lambert family $x(\mathbf{m}) = \sum_{k \ge 1} (2^{a_k} - 1)^{-1}$ ($a_1 = 2$, $a_{k+1} = m_k a_k$, $m_k \ge 2$) with exact limiting binary 1-frequency $f(\mathbf{m}) = \frac{1}{2} + \sum_{k \ge 1} \frac{1 - t_k(\mathbf{m})}{a_{k+1}} \in (\frac{1}{2}, \frac{5}{8})$, 2-adic ruler law $t_k(\mathbf{m}) = v_2(k + 1 + \Omega(\mathbf{m}))$ ($\Omega(\mathbf{m}) \equiv 4 \pmod{16}$), block parameters $c_r = t_{4r+3} - 1 \ge 1$, and spectrum $\mathcal{S} = \{f(\mathbf{m}) : \mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}\}$:

1. **Exact Global Positivity Horizon $r^* = 426$ (Theorem B1.1, Paper proof with Finite certificate B1).** Over **all** chains $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$, $\Omega(\mathbf{m}) \bmod 2^{16}$ assumes exactly **10** values (collapsing to 6 residues mod $4096$: $\{1364, 1428, 1620, 1636, 1892, 2388\}$). Consequently:
   - $U_{4r}(\mathbf{m}) > 0$ holds **unconditionally for every $1 \le r \le 425$** and every chain $\mathbf{m}$.
   - For every $1 \le r \le 425$ with $r \not\equiv 2 \pmod 4$, $\frac{1}{m_{4r}} < U_{4r}(\mathbf{m}) < \frac{5}{4 m_{4r}}$, forcing $U_{4r}(\mathbf{m}) \in \mathcal{G}_0 := (0, \frac{1}{4}) \cup (\frac{1}{4}, \frac{5}{16}) \cup (\frac{1}{3}, \frac{5}{12}) \cup (\frac{1}{2}, \frac{5}{8})$.
   - For every $1 \le r \le 424$ with $r \equiv 2 \pmod 4$, the sharp unconditional infimum is $\inf_{\mathbf{m}} (m_{4r} U_{4r}(\mathbf{m})) = \frac{10 - c_r^{\max}}{8}$ (giving $\frac{3}{4}$ at $r = 2$ — improving Phase 47's $\frac{10663}{14400}$ — and $\frac{7}{8}$ when $m_1 = 2$; $\frac{1}{2}$ at $r = 6, 10$; and $0$ at $r = 38$, where $U_{152} > 0$ still holds strictly).
   - The horizon $r^* = 426$ ($4r^* = 1704$) is **exact**: the chain $(5, 2, 2, 2, \dots)$ attains $t_{1707} = 13$, $c_{426} = 12$, and $U_{1704} < -\frac{11}{128} < 0$.

2. **Sufficient State Theorem & Explicit State-Splitting Witness (Theorem B2.1, Paper proof + Finite certificate B2).** At block boundary $r \ge 1$, the finite tuple $\Sigma_{r,R} = (r, U_{4r}, \min(a_{4r}, 4R+4), w_{4r} \bmod 2^{4R+4})$ is **exact and sufficient** to determine the labeled tree of all admissible depth-$R$ continuations (and each $c_{r'}$ as an exact function of the continuation $(m_{4r}, \dots, m_{4R+3})$ for $r \le r' \le R$), collapsing to $(r, U_{4r}, \Omega_{4r} \bmod 2^{4R+4})$ whenever $a_{4r} \ge 4R + 4$ (where $c_r, \dots, c_R$ are completely frozen). Merging equal $(r, a_{4r}, U_{4r})$ states without the 2-adic residue is **provably unsound**, witnessed explicitly at $f = \frac{1097}{2016}$: prefixes $(2, 3, 3, 2, 2, 2, 2)$ and $(3, 2, 3, 2, 2, 2, 2)$ yield identical $(r = 2, a_8 = 576, U_4 = \frac{33}{56}, U_8 = \frac{3}{7})$, yet the first has $c_2 = 3$ (dead: $\frac{3}{7} \in (\frac{5}{12}, \frac{7}{16})$ is forbidden) while the second has $c_2 = 4$ and extends to $U_{12} = \frac{2}{7} \in \mathcal{A}_{\mathrm{univ}}$, realizing $\frac{1097}{2016} \in \mathcal{S}$.

3. **Negative-Escape Lemma, Stabilized-Denominator Laws, and Exact Boundary-Family Dichotomies (Theorem B3.1, Paper proof with Finite certificate B3).** Along any chain realizing a rational $f \in \mathbb{Q}$, the reduced denominators $D_r = \operatorname{denom}(U_{4r})$ satisfy $D_{r+1} \mid D_r$ and stabilize at $D_* \ge 1$. Using the **Negative-Escape Lemma** (which rules out persistent nonpositivity via exponential blowup against $|U_{4r}| \le 4r + 1$):
   - **21 impossible stabilized denominators** in $[1, 2000]$ are certified: $D_* \notin \{1, 2, 3, 4, 6, 8, 12, 14, 18, 20, 24, 30, 42, 48, 54, 60, 72, 84, 90, 114, 180\}$ (in particular, **all 8 divisors of $24$** are globally impossible at arbitrary depth).
   - **24-Divisor Completeness:** An integer $N \ge 1$ has *every* divisor excluded as $D_*$ **if and only if** $N \mid 24$.
   - **Universal Denominator Exclusion Laws:** Every $f = p/q \in (\frac{1}{2}, \frac{5}{8})$ with $q \mid 48$ is excluded; every $f \in (\frac{5}{9}, \frac{5}{8})$ with $q \mid 96$ is excluded; every $f \in (\frac{7}{12}, \frac{5}{8})$ with $q \mid 192$ is excluded.
   - **Exact if-and-only-if classification of TWO infinite boundary families:**
     $$
     \frac{1}{2} + \frac{1}{2q} \in \mathcal{S} \iff q \nmid 24 \quad (q \ge 5),
     \qquad
     \frac{5}{8} - \frac{1}{8q} \in \mathcal{S} \iff q \nmid 24 \quad (q \ge 2).
     $$

4. **Generalized Adaptive Fixed-Point Family & Resolution of $\frac{10}{17}$ (Theorem B4.1, Paper proof + Finite certificate B4).** Any reduced $u = \frac{a}{d} \in (0, \frac{5}{8})$ ($d \ge 5$) admitting $b_0 \ge 2$ with $q = b_0 a - d \ge 1$, $q \mid (d - 1)$, and $p = (d - 1)/q = d_1 d_2$ composite is a universal adaptive fixed point via $(b_0, d_1, d_2, d c_r - a)$. In particular, **$\frac{10}{17} \in \mathcal{S}$ is Certified Included at depth 1** via $(m_1, m_2, m_3) = (2, 2, 5)$ and $(m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}) = (2, 2, 8, 17 c_r - 9)$ at $U_{4r} = \frac{9}{17}$. Meanwhile **$\frac{13}{24} \notin \mathcal{S}$ is Certified Excluded in one line** ($24 \mid 48 \implies D_1 \mid 12 \mid 24$).

5. **Complete Zero-Undecided Classification up to $q \le 200$ + 35 Certified Exclusions up to $q = 3840$ (Theorems B5.1 & B6.1, Paper proof + Finite certificates B5–B6).**
   - **$q \le 48$:** **82 Certified Included, 6 Certified Excluded** ($\frac{7}{12}, \frac{9}{16}, \frac{13}{24}, \frac{19}{32}, \frac{25}{48}, \frac{29}{48}$), **0 Undecided**.
   - **$q \le 60$:** **131 Certified Included, 6 Certified Excluded**, **0 Undecided**.
   - **$q \le 200$:** **1,512 Certified Included** (1,410 depth-1, 99 depth-2, 3 depth-3), **18 Certified Excluded** (16 depth-1, 2 depth-2: $\frac{73}{128}, \frac{103}{192}$), **0 Undecided**.
   - **Beyond $q = 200$:** Using the uncapped exhaustive search (motivated by two exact solo-branch affine pullback windows), we certify **17 additional excluded rationals** up to $q = 3840$ (total **35 certified excluded rationals**), disproving the naive conjecture that excluded rationals must have 3-smooth denominators (four certified exclusions are divisible by $5$ and/or $7$: $\frac{997}{1680}, \frac{1329}{2240}, \frac{1577}{2688}, \frac{2279}{3840}$) and establishing the first **depth-3 exclusion** under the stated pruning rules ($\frac{1385}{2304}$). Whether $\bigl((\frac{1}{2}, \frac{5}{8}) \cap \mathbb{Q}\bigr) \setminus \mathcal{S}$ is finite or infinite remains **Open**, with both the 24-divisor completeness boundary and the same-high-interval solo-branch obstruction identified explicitly.

---

## 1. Exact 2-Adic Reachability and the Global Positivity Horizon $r^* = 426$

Recall from Phase 47 Theorem D2.1 that $w_1 = 1$, $a_1 = 2$, $a_{k+1} = m_k a_k$ ($m_k \ge 2$), $w_{k+1} = w_k \sum_{i=0}^{m_k - 1} 2^{i a_k} + 1$, and $\Omega(\mathbf{m}) = \sum_{j=1}^\infty w_j \sum_{i=1}^{m_j - 1} 2^{i a_j} \equiv 4 \pmod{16}$, with $t_k(\mathbf{m}) = v_2(k + 1 + \Omega(\mathbf{m})) \le k$ and $c_r(\mathbf{m}) = t_{4r+3}(\mathbf{m}) - 1 \ge 1$.

**Lemma B1.0 (Finite Exact Enumeration of Reachable $\Omega(\mathbf{m}) \bmod 2^B$; Paper proof, verified B1).** Fix any bit-width $B \ge 4$. At step $k$ of the recursion $(a_k, w_k \bmod 2^B)$:
1. If $a_k \ge B$, then $2^{i a_j} \equiv 0 \pmod{2^B}$ for every $j \ge k$ and $i \ge 1$, so $\Omega(\mathbf{m}) \equiv (w_k - k) \pmod{2^B}$ is completely frozen independently of $(m_k, m_{k+1}, \dots)$.
2. If $a_k < B$, then for every $m_k \ge \lceil B / a_k \rceil + 1$, we have $(m_k - 1) a_k \ge B$ and $a_{k+1} = m_k a_k > B$, so both $\sum_{i=0}^{m_k - 1} 2^{i a_k} \bmod 2^B$ and the frozen state $a_{k+1} \ge B$ coincide identically with the single choice $m_k = \lceil B / a_k \rceil + 1$.

Hence a finite depth-first search over $2 \le m_k \le \lceil B / a_k \rceil + 1$ (halting whenever $a_k \ge B$) enumerates the **exact** set of all residues $\Omega(\mathbf{m}) \bmod 2^B$ attained over all $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$. For $B = 16$, there are **exactly 10** reachable residues mod $2^{16}$, reducing to **exactly 6** residues mod $4096$:

| $\Omega \bmod 2^{16}$ | $\Omega \bmod 4096$ | Prefix witness | First $r \ge 1$ with $c_r \ge 10$ | First $r \ge 1$ with $c_r \ge 11$ |
| --- | --- | --- | --- | --- |
| $21844, 25940, 38228$ | $1364$ | $(8), (6,2), (7,2)$ | $r = 170$ | $r = 682$ |
| $26004, 30100$ | $1428$ | $(3,3), (3,2,2)$ | $r = 154$ | $r = 666$ |
| $22100$ | $1620$ | $(4,2)$ | $r = 106$ | $r = 618$ |
| $26212, 30308$ | $1636$ | $(2,4), (2,3,2)$ | $r = 102$ | $r = 614$ |
| $26468$ | $1892$ | $(2,2,2)$ | $r = 38$ | $r = 550$ |
| $22868$ | $2388$ | $(5,2)$ | $r = 426$ | $r = 426$ |

**Theorem B1.1 (Exact Global Positivity Horizon $r^* = 426$ and Sharp Block Enclosures; Paper proof with Finite certificate B1).** For every chain $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$:
1. **Unconditional positivity through $r = 425$:** $U_{4r}(\mathbf{m}) > 0$ for every $1 \le r \le 425$, and also at $r = 427$ ($U_{1708}(\mathbf{m}) > 0$).
2. **Sharp gap-producing enclosure on three-quarters of all blocks through $r = 425$:** For every $1 \le r \le 425$ with $r \not\equiv 2 \pmod 4$ (i.e., $c_r \in \{1, 2\}$),
   $$
   \frac{1}{m_{4r}} < U_{4r}(\mathbf{m}) < \frac{5}{4 m_{4r}},
   \qquad
   U_{4r}(\mathbf{m}) \in \mathcal{G}_0 := \left(0, \frac{1}{4}\right) \cup \left(\frac{1}{4}, \frac{5}{16}\right) \cup \left(\frac{1}{3}, \frac{5}{12}\right) \cup \left(\frac{1}{2}, \frac{5}{8}\right).
   $$
   In particular, $\inf_{\mathbf{m}} (m_{4r} U_{4r}(\mathbf{m})) = 1$ and $\sup_{\mathbf{m}} (m_{4r} U_{4r}(\mathbf{m})) = \frac{5}{4}$.
3. **Sharp infimum at $r \equiv 2 \pmod 4$ ($r \le 424$):** If $c_r^{\max}$ denotes the maximum value of $c_r(\mathbf{m})$ over all chains (equivalently over the 10 residues mod $2^{16}$), then
   $$
   m_{4r} U_{4r}(\mathbf{m}) > \frac{10 - c_r(\mathbf{m})}{8} \ge \frac{10 - c_r^{\max}}{8},
   \qquad
   \inf_{\mathbf{m}} \bigl(m_{4r} U_{4r}(\mathbf{m})\bigr) = \frac{10 - c_r^{\max}}{8}.
   $$
   Specifically:
   - At $r = 2$ ($U_8$): $c_2 = 3$ if $m_1 = 2$ giving $\frac{7}{8 m_8} < U_8 < \frac{5}{4 m_8}$ (hence $U_8 \notin [\frac{5}{12}, \frac{7}{16}]$), and $c_2 = 4$ if $m_1 \ge 3$ giving $\frac{3}{4 m_8} < U_8 < \frac{5}{4 m_8}$.
   - At $r = 6$ ($U_{24}$): $c_6 \in \{3, 6\}$, sharp infimum $\frac{1}{2}$; at $r = 10$ ($U_{40}$): $c_{10} \in \{3, 5, 6\}$, sharp infimum $\frac{1}{2}$; at $r = 38$ ($U_{152}$): $c_{38} \in \{3, 7, 10\}$ (multiplicities $7, 2, 1$ across the 10 residues mod $2^{16}$), sharp infimum $0$, yet $U_{152} \ge \frac{U_{156}}{8 m_{152}} > 0$ strictly!
4. **Exact sharpness at $r^* = 426$ ($4r^* = 1704$):** Across all chains, $c_{426}(\mathbf{m}) \le 12$ (and $U_{1704}(\mathbf{m}) > -\frac{1}{8}$), while the chain $(5, 2, 2, 2, \dots)$ achieves $t_{1707} = 13$, $c_{426} = 12$, and
   $$
   U_{1704}(5, 2, 2, 2, \dots) = \frac{1}{2} + \frac{1}{8}\left(1 - \frac{12 - U_{1708}}{2}\right) < \frac{1}{2} + \frac{1}{8}\left(1 - \frac{12 - 5/8}{2}\right) = -\frac{11}{128} < 0.
   $$

*Proof.* Write $m_{4r} U_{4r} = 1 + \sum_{j=0}^\infty \left[\frac{1}{a_{4(r+j)+3}/a_{4r+1}}\left(1 - \frac{c_{r+j}}{m_{4(r+j)+3}}\right) + \frac{\mathbf{1}_{j \ge 1}}{a_{4(r+j)+1}/a_{4r+1}}\right]$. Every term with $c_{r+j} \le 2$ contributes $\ge 0$ (since $1 - c_{r+j}/m_{4(r+j)+3} \ge 1 - 2/2 = 0$), while every term with $c_{r+j} \ge 3$ contributes at least $-(c_{r+j} - 2)/(2^{4j+3})$ (using $a_{4(r+j)+3}/a_{4r+1} \ge 2^{4j+2}$ and $m_{4(r+j)+3} \ge 2$). Dropping the strictly positive even terms at $k = 4(r+j)$ ($j \ge 1$) yields the unconditional strict lower bound
$$
m_{4r} U_{4r}(\mathbf{m}) > 1 - \sum_{\substack{j \ge 0 \\ c_{r+j} \ge 3}} \frac{c_{r+j} - 2}{2^{4j+3}}.
$$
For each of the 10 residues $\omega \in \Omega(\mathbb{Z}_{\ge 2}^{\mathbb{N}}) \bmod 2^{16}$, we know $c_{r+j}$ exactly whenever $4(r+j)+4+\omega \not\equiv 0 \pmod{2^{16}}$, and bound $c_{r+j} \le 4(r+j)+2$ (from $t_k \le k$) otherwise; splitting at $J = 30$ and summing the exact tail $\sum_{j \ge 30} (4r + 4j + 1) 2^{-(4j+3)}$ in exact rational arithmetic (verified in B1) gives $m_{4r} U_{4r} > 0$ directly for every pair $(r, \omega)$ with $1 \le r \le 425$ (and at $r = 427$) except the 9 pairs where $c_r = 10$ ($r \in \{38, 102, 106, 154, 170\}$). At each such $r$, $r$ is even so $r + 1$ is odd with $m_{4r+4} U_{4r+4} > \frac{99}{100} > 0$ already certified, whence the exact block identity gives
$$
m_{4r} U_{4r} = 1 + \frac{1}{m_{4r+1} m_{4r+2}}\left(1 - \frac{10 - U_{4r+4}}{m_{4r+3}}\right) \ge 1 + \frac{1}{4}\left(1 - \frac{10 - U_{4r+4}}{2}\right) = \frac{U_{4r+4}}{8} > 0.
$$
This proves (1). For (2) and (3): at any $1 \le r \le 424$, we have $0 < U_{4r+4} < \frac{5}{8}$. If $c_r \in \{1, 2\}$, then $1 - \frac{c_r - U_{4r+4}}{m_{4r+3}} > 1 - \frac{2}{2} = 0$, giving $m_{4r} U_{4r} > 1$; if $c_r \ge 3$, then $m_{4r} U_{4r} > 1 + \frac{1}{4}(1 - \frac{c_r}{2}) = \frac{10 - c_r}{8}$. At $r = 425$, B1 verifies $c_{426} \le 12$ across all 10 residues and $U_{1708} > 0$, giving $U_{1704} > \frac{10 - 12}{16} = -\frac{1}{8}$, whence $1 - \frac{1 - U_{1704}}{m_{1703}} > 1 - \frac{9/8}{2} = \frac{7}{16} > 0$ and $m_{1700} U_{1700} > 1$ still holds! Sharpness of $\frac{10 - c_r^{\max}}{8}$ follows by fixing a prefix achieving $c_r^{\max}$, setting $(m_{4r+1}, m_{4r+2}, m_{4r+3}) = (2, 2, 2)$, and sending $m_{4r+4} \to \infty$ so $U_{4r+4} \to 0^+$; for $c_r \le 2$ (including $r = 425$, using the two-sided bound $-\frac{1}{8} < U_{1704} < \frac{5}{8}$), the infimum $1$ is approached by sending $p = m_{4r+1} m_{4r+2} \to \infty$, and the supremum $\frac{5}{4}$ is approached by fixing $p = 4$ and sending $m_{4r+3} \to \infty$ with $c_r$ fixed. Finally (4) is verified directly on $(5, 2, 2, \dots)$ in B1. $\square$

---

## 2. Sufficient State Theorem and State-Splitting Counterexample

Because earlier multipliers $(m_1, \dots, m_{4r-1})$ determine $\Omega_{4r} = \sum_{j=1}^{4r-1} w_j \sum_{i=1}^{m_j - 1} 2^{i a_j}$ and hence future block parameters $c_{r'}$, merging search nodes solely by $(r, U_{4r})$ — or even by $(r, a_{4r}, U_{4r})$ — is invalid. The exact sufficient state is cleanly characterized as follows.

**Theorem B2.1 (Sufficient State Theorem; Paper proof, verified B2).** Fix a block boundary $r \ge 1$ reached by a prefix $(m_1, \dots, m_{4r-1}) \in \mathbb{Z}_{\ge 2}^{4r-1}$.
1. **Finite-horizon sufficiency (depth $R \ge r$):** Set $B := 4R + 4$. The finite tuple
   $$
   \Sigma_{r, R} := \bigl(r,\; U_{4r},\; \min(a_{4r},\, B),\; w_{4r} \bmod 2^B\bigr)
   $$
   determines **uniquely and completely** the labeled tree of all admissible depth-$R$ continuations $(m_{4r}, \dots, m_{4R+3})$, together with all updated states $\Sigma_{r', R}$ and all block parameters $c_{r'}$ ($r \le r' \le R$) as exact functions of the continuation.
2. **Frozen-horizon collapse:** Whenever $a_{4r} \ge 4R + 4$ (guaranteed automatically whenever $2^{4r} \ge 4R + 4$, e.g., $R \le 3$ at $r = 1$, $R \le 63$ at $r = 2$, $R \le 1023$ at $r = 3$), the future block parameters $(c_r, c_{r+1}, \dots, c_R)$ are **completely frozen** by $\Omega_{4r} \bmod 2^{4R+4}$ independently of $(m_{4r}, m_{4r+1}, \dots)$, and the sufficient state collapses to $(r, U_{4r}, \Omega_{4r} \bmod 2^{4R+4})$.
3. **Infinite-continuation sufficiency:**
   - For exact equality of the *entire set* of infinite admissible continuations, $(r, U_{4r}, a_{4r}, w_{4r})$ is sufficient (as it determines the full recursion $(a_k, w_k)$ for all $k \ge 4r$).
   - For *existence* of an infinite continuation (membership in $\mathcal{S}$): if $U_{4r} \in \mathcal{A}_{\mathrm{univ}}$ (any universal adaptive fixed point of Theorem B4.1) or $U_{4r} \in (0, \frac{5}{16}) \setminus \mathbb{Q}$ at odd $r$, an infinite continuation exists **independently of $(a_{4r}, w_{4r})$** (by lookahead causality $2^{4r} \ge 4r + 4$); conversely, if $\operatorname{denom}(U_{4r}) \mid 24$ (Theorem B3.1) or $U_{4r}$ violates the unconditional depth-$r$ enclosure (Theorem B1.1), **no** infinite continuation exists **independently of $(a_{4r}, w_{4r})$**.
4. **Sharp negative control (why $(r, a_{4r}, U_{4r})$ cannot be merged):** At $f = \frac{1097}{2016}$:
   - Prefix A: $(m_1, \dots, m_7) = (2, 3, 3, 2, 2, 2, 2)$ yields $(r = 2, a_8 = 576, U_4 = \frac{33}{56}, U_8 = \frac{3}{7})$ with $c_2 = 3$ (from $m_1 = 2$). By Theorem B1.1(3), $U_8 \notin [\frac{5}{12}, \frac{7}{16}]$ when $c_2 = 3$; since $\frac{5}{12} < \frac{3}{7} < \frac{7}{16}$, Prefix A has **zero** admissible infinite continuations.
   - Prefix B: $(m_1, \dots, m_7) = (3, 2, 3, 2, 2, 2, 2)$ yields the **exact same** $(r = 2, a_8 = 576, U_4 = \frac{33}{56}, U_8 = \frac{3}{7})$, but has $c_2 = 4$ (from $m_1 = 3$). Block $(2, 2, 3, 2)$ satisfies $F_{2,2,3,2;\, 4}(\frac{2}{7}) = \frac{1}{2} + \frac{1}{12}(1 - \frac{4 - 2/7}{2}) = \frac{3}{7}$, landing on the universal adaptive fixed point $U_{12} = \frac{2}{7}$ (with $(4, 2, 3, 7 c_r - 2)$), giving an explicit infinite chain realizing $\frac{1097}{2016} \in \mathcal{S}$ (replayed through 8 blocks in B2).

*Proof of (1)–(2).* Let $\tilde{a}_k = \min(a_k, B)$ and $\tilde{w}_k = w_k \bmod 2^B$. If $\tilde{a}_k = B$, then $2^{i a_k} \equiv 0 \pmod{2^B}$ for all $i \ge 1$, so $\tilde{w}_{k+1} = (\tilde{w}_k + 1) \bmod 2^B$ and $\tilde{a}_{k+1} = B$ independently of $m_k$. If $\tilde{a}_k < B$, then $a_k = \tilde{a}_k$ is known exactly, so $\tilde{w}_{k+1} = (\tilde{w}_k \sum_{i=0}^{m_k - 1} 2^{i \tilde{a}_k} + 1) \bmod 2^B$ and $\tilde{a}_{k+1} = \min(m_k \tilde{a}_k, B)$ are exact functions of $(\tilde{a}_k, \tilde{w}_k, m_k)$. For every $k \le 4R + 3$, $t_k \le k < B$, so $t_k = v_2((\tilde{w}_k + 1) \bmod 2^B)$ is determined exactly; and $U_{4r'+4} = M_{r'} U_{4r'} - (b_1 b_2 b_3 + b_3 - c_{r'})$ depends only on $(U_{4r'}, c_{r'})$ and block $r'$. $\square$

---

## 3. Negative-Escape Lemma, Stabilized-Denominator Laws, and Exact Boundary-Family Classifications

Let $f(\mathbf{m}) \in \mathbb{Q}$ be attained by a chain $\mathbf{m}$. From $U_{4r+4} = M_r U_{4r} - K_r$ ($M_r = b_0 b_1 b_2 b_3 \in \mathbb{Z}_{\ge 16}$, $K_r = b_1 b_2 b_3 + b_3 - c_r \in \mathbb{Z}$), writing $U_{4r} = P_r / D_r$ in lowest terms gives
$$
D_{r+1} = \frac{D_r}{\gcd(D_r, M_r)} \;\Big|\; D_r \qquad (\forall r \ge 1).
$$
Hence the positive integers $D_1 \ge D_2 \ge \dots \ge 1$ must stabilize: there exist $R_0 \ge 1$ and $D_* \ge 1$ such that $D_r = D_*$ for all $r \ge R_0$, forcing $\gcd(M_r, D_*) = 1$ — i.e., **all four multipliers $b_0, b_1, b_2, b_3$ are coprime to $D_*$** — for every $r \ge R_0$. Let $b_{\min}(D) := \min\{b \ge 2 : \gcd(b, D) = 1\}$.

**Lemma B3.0 (Linear Growth Bound & Universal Negative-Escape Lemma; Paper proof, verified B3).** For every chain $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$:
1. For every $r \ge 1$, $|U_{4r}(\mathbf{m})| \le 4r + 1$.
2. If $b_0, b_1, b_2 \ge b_{\min}$ on block $r$, then $U_{4r}(\mathbf{m}) < \frac{b_{\min}^2 + 1}{b_0 b_{\min}^2} \le \frac{b_{\min}^2 + 1}{b_{\min}^3}$.
3. **Negative-Escape:** For every $R_0 \ge 1$, there exist infinitely many $r_1 \ge R_0$ such that
   $$
   c_{r_1 + 1}(\mathbf{m}) = 1, \qquad U_{4(r_1 + 1)}(\mathbf{m}) > 0, \qquad\text{and}\qquad U_{4(r_1 + 2)}(\mathbf{m}) > 0.
   $$

*Proof.* (1) Since $t_k \le k$ gives $|1 - t_k| \le k$ for all $k \ge 1$ and $a_{k+1}/a_{4r} \ge 2^{k+1-4r}$,
$$
|U_{4r}(\mathbf{m})| \le \sum_{j=0}^{\infty} \frac{4r + j}{2^{j+1}} = 4r + 1.
$$
(2) Exactly as in Phase 47 Theorem D2.4(1), $\sum_{k=4r+3}^\infty (1 - t_k)/a_{k+1} \le -\frac{1}{3 a_{4r+4}} < 0$, so $U_{4r} < \frac{1}{b_0} + \frac{1}{b_0 b_1 b_2} \le \frac{b_{\min}^2 + 1}{b_0 b_{\min}^2} \le \frac{b_{\min}^2 + 1}{b_{\min}^3}$.

(3) Fix any $R_0 \ge 1$, and pick any integer $m \ge 6$ large enough that
$$
8 \cdot 15^{2^{m-2} - 3} > 4(R_0 + 2^{m-1}) + 1.
$$
Because $4r + 4 + \Omega(\mathbf{m})$ runs through every residue mod $2^m$ divisible by $4$ over any $2^{m-2}$ consecutive integers $r$, there exists $r_1 \in [R_0, R_0 + 2^{m-2} - 1]$ with $2^m \mid (4r_1 + 4 + \Omega(\mathbf{m}))$. Then for every $1 \le j \le 2^{m-2} - 1$, $4(r_1 + j) + 4 + \Omega(\mathbf{m}) \equiv 4j \pmod{2^m}$ with $0 < 4j < 2^m$, forcing
$$
c_{r_1 + j} = v_2(4j) - 1 = 1 + v_2(j) \qquad (1 \le j \le 2^{m-2} - 1).
$$
In particular, $c_{r_1 + 1} = 1$, $c_{r_1 + 2} = 2$, and $c_{r_1 + j} \le j$ for all $2 \le j \le 2^{m-2} - 1$. Suppose for contradiction that $U_{4(r_1 + j_0)} \le 0$ for some $j_0 \in \{1, 2\}$. Put $x_j := -U_{4(r_1 + j)}$. By $U_{4(r+1)} = M_r U_{4r} - (b_1 b_2 b_3 + b_3 - c_r)$, whenever $x_j \ge 0$ we have $x_{j+1} \ge 16 x_j + 10 - c_{r_1 + j}$ (as $M_r \ge 16$ and $b_1 b_2 b_3 + b_3 \ge 10$). At $j = j_0 \in \{1, 2\}$, $x_{j_0} \ge 0$ and $c_{r_1 + j_0} \le 2$ give $x_{j_0 + 1} \ge 8$. When $j_0 = 1$, at $j = 2$ we have $c_{r_1 + 2} = 2 \le 8 \le x_2$, so $x_3 \ge 16 x_2 + 8 > 15 x_2 \ge 8 \cdot 15$. For every $j \in \{\max(j_0 + 1, 3), \dots, 2^{m-2} - 1\}$, assuming $x_j \ge 8 \cdot 15^{j - j_0 - 1}$: since $c_{r_1 + j} \le j \le 8 \cdot 15^{j - 3} \le x_j$ (verified B3),
$$
x_{j+1} \ge 16 x_j + 10 - c_{r_1 + j} > 15 x_j \ge 8 \cdot 15^{j - j_0}.
$$
Setting $j = 2^{m-2}$ yields $|U_{4(r_1 + 2^{m-2})}| = x_{2^{m-2}} \ge 8 \cdot 15^{2^{m-2} - 3} > 4(R_0 + 2^{m-1}) + 1 > 4(r_1 + 2^{m-2}) + 1$, contradicting (1). Taking arbitrarily large $R_0$ produces infinitely many distinct such indices $r_1$. $\square$

**Theorem B3.1 (Impossible Stabilized Denominators, 24-Divisor Completeness, and Exact Boundary-Family Dichotomies; Paper proof with Finite certificate B3).**
1. **Finite Transition Criterion & 21 Impossible $D_*$:** If $D_* = D \ge 1$ is realized as a stabilized denominator of some rational chain $\mathbf{m}$, then by Lemma B3.0(2)–(3) there exist $u, u' \in V_D := \{\frac{a}{D} : 1 \le a < D \cdot \frac{b_{\min}^2 + 1}{b_{\min}^3},\, \gcd(a, D) = 1\}$ and integers $b_0, b_1, b_2, b_3 \ge b_{\min}(D)$ coprime to $D$ with $F_{b_0, b_1, b_2, b_3;\, 1}(u') = u$. Exhaustive exact search over $1 \le D \le 2000$ (B3) proves that **none of the 21 denominators**
   $$
   D_* \in \{1, 2, 3, 4, 6, 8, 12, 14, 18, 20, 24, 30, 42, 48, 54, 60, 72, 84, 90, 114, 180\}
   $$
   can ever occur as a stabilized denominator of any chain $\mathbf{m} \in \mathbb{Z}_{\ge 2}^{\mathbb{N}}$. In particular, **every divisor $d \mid 24$** is globally impossible as $D_*$ — so any block value $U_{4r}$ with $\operatorname{denom}(U_{4r}) \mid 24$ admits **no infinite continuation at any depth $r \ge 1$**.
2. **24-Divisor Completeness Theorem:** An integer $N \ge 1$ has *every* divisor $d \mid N$ excluded as $D_*$ **if and only if** $N \mid 24$.
3. **Universal Denominator Exclusion Laws:** For any reduced $f = \frac{p}{q} \in (\frac{1}{2}, \frac{5}{8})$:
   - If $q \mid 48$, then $f \notin \mathcal{S}$ ($\frac{7}{12}, \frac{9}{16}, \frac{13}{24}, \frac{25}{48}, \frac{29}{48}$).
   - If $f \in (\frac{5}{9}, \frac{5}{8})$ and $q \mid 96$, then $f \notin \mathcal{S}$ (adds $\frac{19}{32}, \frac{55}{96}, \frac{59}{96}$).
   - If $f \in (\frac{7}{12}, \frac{5}{8})$ and $q \mid 192$, then $f \notin \mathcal{S}$ (adds $\frac{39}{64}, \frac{113}{192}, \frac{115}{192}, \frac{119}{192}$).
4. **Exact If-and-Only-If Classification of Both Boundary Families:**
   - For every integer $q \ge 5$,
     $$
     \frac{1}{2} + \frac{1}{2q} \in \mathcal{S} \quad\Longleftrightarrow\quad q \nmid 24 \quad\Longleftrightarrow\quad q \notin \{6, 8, 12, 24\}.
     $$
   - For every integer $q \ge 2$,
     $$
     \frac{5}{8} - \frac{1}{8q} \in \mathcal{S} \quad\Longleftrightarrow\quad q \nmid 24 \quad\Longleftrightarrow\quad q \notin \{2, 3, 4, 6, 8, 12, 24\}.
     $$

*Proof.* (1) At $c = 1$ with $u, u' \in V_D \subset (0, \mathrm{ub})$, we have $1 - \frac{1 - u'}{b_3} \in (1 - \frac{1}{b_{\min}}, 1)$, which bounds $b_0 \in (\frac{1}{u}, \frac{b_{\min}^2 + 1}{b_{\min}^2 u})$, $p = b_1 b_2 \in (\frac{1 - 1/b_{\min}}{b_0 u - 1}, \frac{1}{b_0 u - 1})$ with $p$ composite and $\gcd(p, D) = 1$, and $b_3 \in (\frac{1 - \mathrm{ub}}{1 - p(b_0 u - 1)}, \frac{1}{1 - p(b_0 u - 1)})$ to finite sets. For $D \in \{1, 2, 3, 4, 6, 8, 12, 24\}$ (and all 21 listed values), the finite search returns empty (B3). Indeed, $D = 1, 2$ have $V_D = \emptyset$ (for $D = 2$, $b_{\min} = 3$ and $\frac{10}{27} < \frac{1}{2}$); $D = 3$ ($b_{\min} = 2$) has only $u = \frac{1}{3}$, forcing $b_0 \in (3, \frac{15}{4})$ (no integer); $D = 4$ ($b_{\min} = 3$) has only $u = \frac{1}{4}$, forcing $b_0 \in (4, \frac{40}{9})$ (no integer); $D = 6$ ($b_{\min} = 5$) has only $u = \frac{1}{6}$, forcing $b_0 \in (6, \frac{156}{25})$ (no integer); $D = 8$ ($b_{\min} = 3$) has only $u = \frac{1}{8}$, forcing $b_0 \in (8, \frac{80}{9})$ (no integer); $D = 12$ ($b_{\min} = 5$) has only $u = \frac{1}{12}$, forcing $b_0 \in (12, \frac{312}{25})$ (no integer); $D = 24$ ($b_{\min} = 5$) has $V_{24} = \{\frac{1}{24}\}$, forcing $b_0 \in (24, \frac{624}{25})$ (no integer)! **All eight divisors of $24$ die at the single $b_0$-interval check alone!**

(2) Every divisor of $24$ is excluded by (1). Conversely, if $N \nmid 24$, then $N$ is divisible by some $d \in \{9, 16\} \cup \{\text{odd primes } \ell \ge 5\}$ (if $N = 2^a 3^b$ with $N \nmid 24$, then $a \ge 4$ gives $16 \mid N$ or $b \ge 2$ gives $9 \mid N$). For every such $d$, $d - 1 \ge 4$ is composite ($8 = 2 \cdot 4$, $15 = 3 \cdot 5$, or even $\ge 4$ for odd prime $\ell \ge 5$). Writing $d - 1 = d_1 d_2$, Theorem D2.3 with $(b_0, b_1, b_2, b_3) = (d + 1, d_1, d_2, d c_r - 1)$ realizes $U_{4r} = \frac{1}{d}$ for all $r \ge 1$ with $\gcd(b_i, d) = 1$, so $D_* = d$ is realizable.

(3) Write $g = f - \frac{1}{2} = \frac{2p - q}{2q}$ and $U_4 = 2 - m_3(1 - 2 p_0 g) = 2 - m_3 + \frac{m_3 p_0 (2p - q)}{q}$. If $q \mid 48$, then the only odd divisors of $48$ are $1, 3$ (neither having a rational in $(\frac{1}{2}, \frac{5}{8})$), so $q = 2q'$ is even, $2g = \frac{p - q'}{q'}$, and $D_1 \mid q' \mid 24$. If $f > \frac{5}{9}$, then $g > \frac{1}{18}$ forces $a_3 = 2p_0 < 18 \implies p_0 \in \{4, 6, 8\}$ (all even!), so $4 \mid 2 p_0$ and $D_1 \mid \frac{q}{\gcd(q, 4)} \mid 24$ whenever $q \mid 96$. If $f > \frac{7}{12}$, then $g > \frac{1}{12}$ forces $a_3 = 8$ ($p_0 = 4$), so $8 \mid 2p_0$ and $D_1 \mid \frac{q}{\gcd(q, 8)} \mid 24$ whenever $q \mid 192$. In all three cases $D_1 \mid 24$ excludes $f$ by (1).

(4) For $f_q = \frac{1}{2} + \frac{1}{2q}$ ($q \ge 5$): if $q \mid 24$, then $2q \mid 48$, so $f_q \notin \mathcal{S}$ by (3). If $q \nmid 24$, by (2) pick $d \mid q$ with $d - 1 = d_1 d_2$ composite ($d \ge 5$), write $q = k d$ ($k \ge 1$), and set $(m_1, m_2, m_3) = (k d_1, d_2, 2d - 1)$ followed by Theorem D2.3's adaptive fixed point $(d + 1, d_1, d_2, d c_r - 1)$ at $U_{4r} = \frac{1}{d}$. Then $p_0 = k(d - 1)$ gives $f(\mathbf{m}) = \frac{1}{2} + \frac{1}{2k(d-1)} - \frac{2 - 1/d}{2k(d-1)(2d-1)} = \frac{1}{2} + \frac{1}{2kd} = f_q \in \mathcal{S}$.

For $h_q = \frac{5}{8} - \frac{1}{8q}$ ($q \ge 2$): if $q \mid 24$, then for $q \in \{2, 3\}$ we get $h_2 = \frac{9}{16}, h_3 = \frac{7}{12} \notin \mathcal{S}$ (already $q' \mid 48$); for $q \in \{4, 6, 8, 12, 24\}$, $h_q \ge \frac{19}{32} > \frac{7}{12}$ and $8q \mid 192$, so $h_q \notin \mathcal{S}$ by (3). If $q \nmid 24$ ($q \ge 5$), pick $d \mid q$ with $d - 1 = d_1 d_2$ composite, write $q = kd$, and set $(m_1, m_2, m_3) = (2, 2, k(2d - 1))$ followed by $(d + 1, d_1, d_2, d c_r - 1)$ at $U_{4r} = \frac{1}{d}$; then $f(\mathbf{m}) = \frac{1}{2} + \frac{1}{8} - \frac{2 - 1/d}{8k(2d-1)} = \frac{5}{8} - \frac{1}{8kd} = h_q \in \mathcal{S}$. $\square$

---

## 4. Generalized Adaptive Fixed-Point Family and Explicit Audit of $\frac{10}{17}$, $\frac{13}{24}$, and Named Targets

**Theorem B4.1 (Generalized Adaptive Fixed-Point Family; Paper proof, verified B4).** Let $u = \frac{a}{d} \in (0, \frac{5}{8})$ with $\gcd(a, d) = 1$ and $d \ge 5$ (so $d - a \ge \lceil (3d + 1)/8 \rceil \ge 2$). Suppose there exists an integer $b_0 \ge 2$ such that
$$
q := b_0 a - d \ge 1, \qquad q \mid (d - 1), \qquad p := \frac{d - 1}{q} = d_1 d_2 \text{ is composite } (d_1, d_2 \ge 2).
$$
Then for **every** integer $c \ge 1$, $b_3(c) := d c - a \ge d - a \ge 2$, and
$$
F_{b_0,\, d_1,\, d_2,\, d c - a;\, c}\!\left(\frac{a}{d}\right)
= \frac{1}{b_0} + \frac{1}{b_0 p}\left(1 - \frac{c - a/d}{d c - a}\right)
= \frac{1}{b_0} + \frac{1}{b_0 p} \cdot \frac{d - 1}{d}
= \frac{1}{b_0} + \frac{q}{b_0 d}
= \frac{d + q}{b_0 d}
= \frac{a}{d}.
$$
Consequently, whenever a causally consistent finite prefix $(m_1, \dots, m_{4r_0 - 1})$ yields $U_{4r_0} = \frac{a}{d}$, continuing recursively with $(m_{4r}, m_{4r+1}, m_{4r+2}, m_{4r+3}) = (b_0, d_1, d_2, d c_r - a)$ for all $r \ge r_0$ (using lookahead causality $a_{4r} \ge 2^{4r} \ge 4r + 4$) produces an explicit computable chain $\mathbf{m}$ with $U_{4r}(\mathbf{m}) = \frac{a}{d}$ for all $r \ge r_0$ and exact limiting frequency $f(\mathbf{m}) = f_{\mathrm{target}} \in \mathcal{S}$. $\square$

*(Remark: Theorem D2.3 of Phase 47 is the special case $a = 1$, $q = 1$, $b_0 = d + 1$, $p = d - 1$. Allowing $a > 1$ and $q \mid (d - 1)$ immediately multiplies the library of universal sinks — e.g., at $d = 17$, $\{\frac{1}{17}, \frac{2}{17}, \frac{3}{17}, \frac{6}{17}, \frac{7}{17}, \frac{9}{17}\}$ are all universal adaptive fixed points!)*

### Explicit Audit Table of Key Targets (Verified in B4)

| Rational $f$ | Status | Evidence / Exact Witness or Proof |
| --- | --- | --- |
| **$\frac{3}{5}$** (control) | **Certified Included** | Phase 47 control: $(2, 2, 9)$ + $(6, 2, 2, 5c_r - 1)$ at $U_4 = \frac{1}{5}$; also $(2, 2, 7)$ + $(2, 2, 2, 5c_r - 3)$ at $U_4 = \frac{3}{5}$ |
| **$\frac{10}{17}$** | **Certified Included** | **NEW (Thm B4.1):** $(m_1, m_2, m_3) = (2, 2, 5)$, $U_4 = \frac{9}{17}$, adaptive block $(2, 2, 8, 17 c_r - 9)$ (or $(2, 4, 4, 17 c_r - 9)$); replayed 8 blocks |
| **$\frac{13}{24}$** | **Certified Excluded** | Thm B3.1(3): $24 \mid 48 \implies D_1 \mid 12 \mid 24$ for every prefix $(p_0, m_3)$ |
| **$\frac{7}{12}, \frac{9}{16}, \frac{19}{32}, \frac{25}{48}, \frac{29}{48}, \frac{39}{64}$** | **Certified Excluded** | Thm B3.1(3): $q \mid 48$ ($\frac{7}{12}, \frac{9}{16}, \frac{25}{48}, \frac{29}{48}$), $q \mid 96$ on $(\frac{5}{9}, \frac{5}{8})$ ($\frac{19}{32}$), $q \mid 192$ on $(\frac{7}{12}, \frac{5}{8})$ ($\frac{39}{64}$) |
| $\frac{11}{20}$ | **Certified Included** | $(2, 2, 3)$, $U_4 = \frac{1}{5}$, $(6, 2, 2, 5 c_r - 1)$ |
| $\frac{7}{13}$ | **Certified Included** | $(2, 2, 2)$, $U_4 = \frac{8}{13}$, $(2, 2, 2, 13 c_r - 8)$ |
| $\frac{9}{17}$ | **Certified Included** | $(2, 3, 3)$, $U_4 = \frac{1}{17}$, $(18, 2, 8, 17 c_r - 1)$ |
| $\frac{5}{9}$ | **Certified Included** | $(2, 4, 13)$, $U_4 = \frac{5}{9}$, $(2, 2, 4, 9 c_r - 5)$ (also Thm B3.1(4) at $q = 9$ via $(2, 4, 17)$ at $U_4 = \frac{1}{9}$) |
| $\frac{11}{19}$ | **Certified Included** | $(2, 2, 4)$, $U_4 = \frac{10}{19}$, $(2, 2, 9, 19 c_r - 10)$ |
| $\frac{13}{23}$ | **Certified Included** | $(2, 2, 4)$, $U_4 = \frac{2}{23}$, $(12, 2, 11, 23 c_r - 2)$ |
| $\frac{15}{26}$ | **Certified Included** | $(2, 2, 5)$, $U_4 = \frac{1}{13}$, $(14, 2, 6, 13 c_r - 1)$ |
| $\frac{17}{30}$ | **Certified Included** | $(2, 2, 3)$, $U_4 = \frac{3}{5}$, $(2, 2, 2, 5 c_r - 3)$ |
| $\frac{19}{34}$ | **Certified Included** | $(2, 2, 3)$, $U_4 = \frac{7}{17}$, $(3, 2, 2, 17 c_r - 7)$ |
| $\frac{17}{32}$ | **Certified Included** | $(3, 5, 31)$, $U_4 = \frac{1}{16}$, $(17, 3, 5, 16 c_r - 1)$ (also Thm B3.1(4) at $q = 16$) |
| $\frac{35}{64}$ | **Certified Included** | $(2, 5, 31)$, $U_4 = \frac{1}{16}$, $(17, 3, 5, 16 c_r - 1)$ |
| $\frac{37}{64}$ | **Certified Included** | $(2, 3, 31)$, $U_4 = \frac{1}{16}$, $(17, 3, 5, 16 c_r - 1)$ |

---

## 5. Complete Certified Classification for $q \le 48$, $q \le 60$, and $q \le 200$ (Zero Undecided!)

**Theorem B5.1 (Complete Small-Denominator Classification of $\mathcal{S} \cap \mathbb{Q}$; Paper proof + Finite certificate B5).** Every reduced rational $f = \frac{p}{q} \in (\frac{1}{2}, \frac{5}{8})$ with $q \le 200$ is completely decided (**zero undecided**):

| Range | Total rationals in $(\frac{1}{2}, \frac{5}{8})$ | **Certified Included** (by depth) | **Certified Excluded** (by depth) | **Undecided** |
| --- | --- | --- | --- | --- |
| $q \le 48$ | $88$ | **$82$** (81 depth-1, 1 depth-2: $\frac{16}{27}$) | **$6$** (6 depth-1) | **$0$** |
| $q \le 60$ | $137$ | **$131$** (126 depth-1, 5 depth-2) | **$6$** (6 depth-1) | **$0$** |
| $q \le 200$ | $1530$ | **$1512$** (1410 depth-1, 99 depth-2, 3 depth-3) | **$18$** (16 depth-1, 2 depth-2) | **$0$** |

**Exact list of all 18 Certified Excluded rationals in $(\frac{1}{2}, \frac{5}{8})$ with $q \le 200$:**
- **$q \le 48$ (and $q \le 60$) — exact set of 6:**
  $$\frac{7}{12},\quad \frac{9}{16},\quad \frac{13}{24},\quad \frac{19}{32},\quad \frac{25}{48},\quad \frac{29}{48}$$
  (all 6 excluded at depth 1 by Theorem B3.1(3) + $U_4$-enclosure).
- **$61 \le q \le 200$ — exact set of 12:**
  - Depth 1 (10 rationals): $\frac{39}{64},\; \frac{55}{96},\; \frac{59}{96},\; \frac{75}{128},\; \frac{77}{128},\; \frac{107}{192},\; \frac{109}{192},\; \frac{113}{192},\; \frac{115}{192},\; \frac{119}{192}$.
  - Depth 2 (2 rationals): **$\frac{73}{128}$** (only surviving $U_4 = \frac{9}{32}$, where $b_0 = 4$ forced gives $w = \frac{1}{8}$, $p \in \{4, 6\}$, forcing $D_2 \mid 4 \mid 24$) and **$\frac{103}{192}$** (every $U_4$ branch dies at $U_8$ via $U_8$-enclosure + $D_2 \mid 24$).

**Notable inclusions in $q \le 200$:**
- Unique depth-2 inclusion for $q \le 48$: $\frac{16}{27}$ via $(2, 2, 7) \to (6, 2, 4, 4) \to U_8 = \frac{5}{9}$ with $(2, 2, 4, 9c_r - 5)$.
- Unique three depth-3 inclusions for $q \le 200$:
  - $\frac{84}{143}$: $(2, 2, 6) \to (6, 2, 2, 2) \to (3, 2, 2, 11) \to U_{12} = \frac{8}{13}$ with $(2, 2, 2, 13 c_r - 8)$;
  - $\frac{99}{167}$: $(2, 2, 7) \to (6, 2, 2, 2) \to (2, 2, 8, 2) \to U_{12} = \frac{7}{167}$ with $(24, 2, 83, 167 c_r - 7)$;
  - $\frac{105}{179}$: $(2, 2, 6) \to (7, 2, 3, 2) \to (7, 2, 11, 2) \to U_{12} = \frac{3}{179}$ with $(60, 2, 89, 179 c_r - 3)$.

*(Soundness note: Every Certified Included rational for $q \le 60$ and every depth $\ge 2$ included rational up to $q \le 200$ is replayed with full causal $(w_k, t_k, c_r)$ simulation through 4 adaptive blocks in B5; every depth-1 included rational in $61..200$ is verified algebraically against Theorem B4.1; every Certified Excluded rational is certified by a strictly uncapped exhaustive tree search over all $p_0, m_3, b_0, b_1, b_2, b_3 \ge 2$ using only the unconditionally proved enclosures of Theorems B1.1 and B3.1.)*

---

## 6. Solo-Branch Pullbacks, Non-3-Smooth & Depth-3 Exclusions, and the Open Infiniteness Problem

Although every excluded rational with $q \le 200$ is 3-smooth ($q = 2^a 3^b$), this is **not** a universal law! Using our uncapped exhaustive search (motivated by two exact solo-branch affine pullback windows; some entries such as $\frac{155}{256}$ lie outside both windows), we certify **17 additional excluded rationals** up to $q = 3840$ (bringing our total certified excluded roster to **35**), including **four non-3-smooth excluded rationals divisible by $5$ and/or $7$** and **one depth-3 exclusion** under the stated pruning rules.

**Theorem B6.1 (Solo-Branch Pullback Laws & Higher-Denominator Exclusions; Paper proof + Finite certificate B6).**
1. **Pullback Law 1:** For every $f \in [\frac{281}{480}, \frac{47}{80}] = [\frac{7}{12} + \frac{1}{480}, \frac{7}{12} + \frac{1}{240}]$, any chain attaining $f$ must have $(m_1, m_2, m_3) = (2, 2, 6)$ and $U_4 = 48(f - \frac{7}{12}) \in [\frac{1}{10}, \frac{1}{5}]$. *(Proof: $f > \frac{7}{12}$ forces $a_3 = 8$; for $\delta = f - \frac{7}{12} \in [\frac{1}{480}, \frac{1}{240}]$, $m_3 \le 4$ gives $U_4 > \frac{2}{3} > \frac{5}{8}$, $m_3 = 5$ gives $U_4 = \frac{1}{3} + 40\delta \in [\frac{5}{12}, \frac{1}{2}]$ inside the excluded gap of $\mathcal{G}_0$, and $m_3 \ge 7$ gives $U_4 \le -\frac{1}{3} + 56\delta \le -\frac{1}{10} < 0$.)*
2. **Pullback Law 2:** For every $f \in (\frac{341}{576}, \frac{19}{32}) = (\frac{19}{32} - \frac{1}{576}, \frac{19}{32})$, any chain attaining $f$ must have $(m_1, m_2, m_3) = (2, 2, 7)$ and $U_4 = \frac{1}{4} - 56(\frac{19}{32} - f) \in (\frac{11}{72}, \frac{1}{4})$. *(Proof: $f > \frac{7}{12}$ forces $a_3 = 8$; $m_3 \le 5$ gives $U_4 > \frac{49}{72} > \frac{5}{8}$, $m_3 = 6$ gives $U_4 \in (\frac{5}{12}, \frac{1}{2})$ in the excluded gap, and $m_3 \ge 8$ gives $U_4 < 0$.)*
3. **17 Additional Certified Exclusions ($q > 200$, up to $q = 3840$; verified uncapped in B6):**
   - **Depth 1 (2):** $\frac{169}{288}$ ($U_4 = \frac{1}{6}$ via Pullback 1), $\frac{917}{1536}$ ($m_3 = 8$ cancels $192 \to 24$).
   - **Depth 2, 3-smooth (10):** $\frac{155}{256}, \frac{227}{384}, \frac{229}{384}, \frac{233}{384}, \frac{303}{512}, \frac{451}{768}, \frac{457}{768}, \frac{1349}{2304}, \frac{1375}{2304}, \frac{1801}{3072}$.
   - **Depth 2, non-3-smooth (4 — divisible by $5$ and/or $7$!):**
     - $\frac{1577}{2688}$ ($2688 = 2^7 \cdot 3 \cdot 7$; Pullback 1 from dead $U_4 = \frac{9}{56}$, where $b_0 = 7$ forced gives $w = \frac{1}{8} \implies D_2 \mid 4 \mid 24$),
     - $\frac{997}{1680}$ ($1680 = 2^4 \cdot 3 \cdot 5 \cdot 7$; Pullback 2 from dead $U_4 = \frac{7}{30}$, where $b_0 = 5$ forced gives $w = \frac{1}{6} \implies D_2 \mid 3 \mid 24$),
     - $\frac{1329}{2240}$ ($2240 = 2^6 \cdot 5 \cdot 7$; Pullback 2 from dead $U_4 = \frac{9}{40}$, where $b_0 = 5$ forced gives $w = \frac{1}{8} \implies D_2 \mid 4 \mid 24$),
     - $\frac{2279}{3840}$ ($3840 = 2^8 \cdot 3 \cdot 5$; Pullback 2 from dead $U_4 = \frac{113}{480}$, where $b_0 = 5, p = 4$ forced leaves $b_3 = 2 \to U_8 = \frac{5}{12}$ in the $c_2 = 3$ gap and $b_3 = 3 \to U_8 = \frac{1}{8}$ with $8 \mid 24$).
   - **Depth 3 (1, relative to the stated pruning rules):** **$\frac{1385}{2304}$** (initial frontier $U_4 \in \{\frac{9}{32}, \frac{13}{144}\}$ from $p_0 = 4$, $m_3 \in \{9, 10\}$; $\frac{9}{32}$ dies at $U_8$ while $\frac{13}{144}$ has the unique surviving child $U_8 = \frac{7}{18}$, which dies at $U_{12}$).
   - *(Negative control: $\frac{691}{1152}$ and $\frac{2431}{4096} = \frac{19}{32} - \frac{1}{4096}$, which survive depth 2, are **Certified Included** at depth 3 via $U_{12} = \frac{1}{9}$ and $U_{12} = \frac{1}{16}$ respectively, verified in B6.)*

### Structural Obstruction to Naive Infinite Excluded Families & Open Problem

Why did none of our elementary mechanisms yield an **infinite** excluded rational family in $(\frac{1}{2}, \frac{5}{8}) \cap \mathbb{Q}$? Two exact structural obstructions constrain the simplest mechanisms:

1. **Arithmetic obstruction (24-Divisor Completeness, Theorem B3.1(2)):** Pure stabilized-denominator exclusion kills every divisor of $N$ *if and only if* $N \mid 24$. Every $N \nmid 24$ admits a realizable divisor $d \mid N$ with $d - 1$ composite, so an adversary can reduce $D_r$ into a universal adaptive fixed point whenever prefix multipliers supply the needed factor.
2. **Same-high-interval solo-branch obstruction (Paper proof, scoped per R-B):** To generate an infinite sequence of excluded rationals by iterating a solo-branch contraction $F_{2, 2, 2, b_3; c}$ **mapping inside $(\frac{7}{12}, \frac{5}{8})$ itself**, one would need $u \in (\frac{7}{12}, \frac{5}{8})$ with unique surviving sibling $v = c - b_3 d \in (\frac{7}{12}, \frac{5}{8})$ ($d = 5 - 8u \in (0, \frac{1}{3})$) while $v - d, v - 2d, \dots$ all avoid $\mathcal{G}_0$. This is **impossible**:
   - if $v - d \in [\frac{5}{16}, \frac{1}{3}]$, then $d \le v - \frac{5}{16} < \frac{5}{16}$, forcing $0 < \frac{5}{8} - v < v - 2d < \frac{1}{3} - \frac{1}{4} = \frac{1}{12} < \frac{1}{4}$ (so $b_3 + 2$ hits $(0, \frac{1}{4})$);
   - if $v - d \in [\frac{5}{12}, \frac{1}{2}]$, then $d \in (\frac{1}{12}, \frac{5}{24})$, so the progression $v - kd$ has step $< \frac{1}{4}$ and must hit $(0, \frac{1}{4})$ of width $\frac{1}{4}$.
   *(Note: this rules out same-high-interval solo loops inside $(\frac{7}{12}, \frac{5}{8})$, not arbitrary solo maps exiting $(\frac{7}{12}, \frac{5}{8})$ — indeed Review R-B exhibited $c = 7, u = \frac{213}{364}, d = \frac{29}{91}, b_3 = 21$, whose unique positive survivor is $v = \frac{4}{13} \in (\frac{1}{4}, \frac{5}{16})$, outside $(0, \frac{1}{4})$.)*

**Open Problem (Phase 48 W1-B3).** Determine whether the excluded rational set $\bigl((\frac{1}{2}, \frac{5}{8}) \cap \mathbb{Q}\bigr) \setminus \mathcal{S}$ (now known to contain at least **35** rationals in this lane — and **42** combined with W1-B1 — spanning depths 1–4 and denominators divisible by $2, 3, 5, 7$ up to $q = 12288$) is **finite** or **infinite**.

---

## Verification Summary & Milestone Card

| Field | Value |
| --- | --- |
| **Lane & Files** | Phase 48 Wave 1 · Lane W1-B3 · [w1-b3-lambert-landscape-neon.md](w1-b3-lambert-landscape-neon.md), [phase48_b3_lambert_landscape_neon.py](../../scripts/phase48_b3_lambert_landscape_neon.py) |
| **Verification** | `python scripts/phase48_b3_lambert_landscape_neon.py` and `python -O scripts/phase48_b3_lambert_landscape_neon.py` both **PASS** (B1–B6); AST audit confirms `asserts=[]`, `float_constants=[]`, `float_names=[]` |
| **Key Outcomes** | Exact positivity horizon $r^* = 426$; Sufficient State Theorem $\Sigma_{r,R}$ + state-splitting witness $\frac{1097}{2016}$; Negative-Escape Lemma + 21 impossible $D_*$ + 24-Divisor Completeness; exact iff classifications of $\frac{1}{2} + \frac{1}{2q}$ and $\frac{5}{8} - \frac{1}{8q}$; Generalized Adaptive Fixed-Point Family certifying $\frac{10}{17} \in \mathcal{S}$; **0 undecided** for all $q \le 200$ ($1512$ Inc / $18$ Exc; $q \le 48$: $82$ Inc / $6$ Exc; $q \le 60$: $131$ Inc / $6$ Exc); **35** certified excluded rationals up to $q = 3840$ including 4 non-3-smooth ($5, 7$) and depth-3 $\frac{1385}{2304}$ |
