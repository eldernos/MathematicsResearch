# Challenge Packet 01 — Simple Nonnormality of $E^*(4)$ Without Preprint Dependencies (and Unconditional Positive-Density Collisions for $q(n) = q(n+d)$)

**Audience:** Analytic number theorists (multiplicative functions, two-point correlations, sieve theory)\
**Repository Anchors:** `GF-36`, `GF-41`, `GF-42`, `GF-51`, `GF-65`, `GF-69`\
**Target Difficulty:** Focused open problem with an explicit, narrow analytic bottleneck\

---

## 1. Self-Contained Notation & Exact Open Problem

Let $\omega(n)$ denote the number of distinct prime divisors of $n \ge 1$, $\tau(n)$ the divisor function, and $\mu(n)$ the Möbius function. Consider the squarefree-index and full Erdős–Borwein Lambert constants at $q = 4$:
$$E^*(4) := \sum_{m \ge 1} \frac{\mu^2(m)}{4^m - 1} = \sum_{n \ge 1} \frac{2^{\omega(n)}}{4^n} = \sum_{n \ge 1} 2^{-q(n)}, \qquad q(n) := 2n - \omega(n),$$
$$E(4) := \sum_{m \ge 1} \frac{1}{4^m - 1} = \sum_{n \ge 1} \frac{\tau(n)}{4^n}.$$
For $x \in \mathbb{R}$, write $f_{1,N}(x; 2) := N^{-1}\#\{1 \le j \le N : d_j(x; 2) = 1\}$ for the frequency of binary digit $1$ in the first $N$ fractional bits of $x$, and $D^+(x; 2) := \limsup_{N \to \infty} D_N(x; 2)$ for the upper extreme interval discrepancy of $(\{2^n x\})_{0 \le n < N}$ on $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ ($K_2 := \{x : D_N(x; 2) \to 1\}$).

Because $2^{\omega(n)} 4^{-n} = 2^{-q(n)}$ places exactly **one** unit bit at binary column $q(n) = 2n - \omega(n)$, binary carry conservation links $f_{1,N}(E^*(4); 2)$ directly to **column collisions** $q(n + d) = q(n) \iff \omega(n + d) - \omega(n) = 2d$. Writing $r_q := \#\{n \ge 1 : q(n) = q\}$ for the arrival multiplicity at column $q$ and $K^*(N)$ for the cumulative binary carry count across columns $1 \le q \le N$ (so $K^*(N) \ge \sum_{1 \le q \le N} \lfloor r_q / 2 \rfloor$), `GF-41` Theorem 4.1(a) gives the exact identity
$$f_{1,N}(E^*(4); 2) = \frac{1}{2} - \frac{K^*(N)}{N} + O\!\left(\frac{\log N}{N}\right).$$
Hence $E^*(4)$ is simply nonnormal in base $2$ if and only if $\limsup_{N \to \infty} K^*(N)/N > 0$ (equivalently, a positive upper density of integers $n$ collide with a partner $n' > n$ at $q(n') = q(n)$).

> **Primary Open Problem 1A (`Open`):** Prove **without relying on unrefereed preprints** (using only peer-reviewed literature or self-contained arguments) that $E^*(4)$ is **simply nonnormal in base $2$** — i.e., $\liminf_{N \to \infty} f_{1,N}(E^*(4); 2) < \frac{1}{2}$ — by proving that the collision set $\mathcal{C} := \{n \ge 1 : \exists\, d \ge 1,\ \omega(n+d) - \omega(n) = 2d\}$ has **positive upper density** $\overline{d}(\mathcal{C}) > 0$.
>
> **Companion Open Problems (`Open`):**
> - **1B (All-prefix deficit for $E^*(4)$):** Eliminate exceptional dyadic scales to prove $\limsup_{N \to \infty} f_{1,N}(E^*(4); 2) \le \frac{1}{2} - c_0$ for an absolute constant $c_0 > 0$ across **all** large $N$.
> - **1C (Simple nonnormality & $D^+ < 1$ for $E(4)$):** Prove $\liminf_N f_{1,N}(E(4); 2) < \frac{1}{2}$ or $D^+(E(4); 2) < 1$ **Phase 31 disposition:** the discrepancy alternative is proved for ordinary $E(4)$, with positive lower frequencies for both transitions. Simple nonnormality is open. [GF-106 proof](../../phase31/lambert-reciprocal.md)

---

## 2. Sharpest Proved Results & Barriers in This Repository

| Result & Registry ID | Statement | Evidence Label |
|---|---|---|
| **Exact carry-collision reduction (`GF-36`, `GF-41` Thm 4.1)** | $f_{1,N}(E^*(4); 2) = \frac{1}{2} - K^*(N)/N + O((\log N)/N)$; simple nonnormality $\iff \limsup K^*(N)/N > 0$. Base-2/base-$2^j$ simple nonnormality and $D^- > 0$ of $E(2^k)$ for all $k \ge 3$ are kernel-verified in `NormalityChecker/DigitMassTransfer.lean`. | `Paper proof` (`GF-41`); `Kernel-verified` (`GF-36`, $k \ge 3$) |
| **Intrinsic $D^+ < 1$ for $E^*(4)$ (`GF-42`)** | Unconditionally $D^+(E^*(4); 2) < 1$ and $E^*(4) \notin K_2$ (published 2-D Selberg sieve). | `Paper proof` + `External input` (published sieve) |
| **Unconditional Pair Upper Bound `PUB(C)` (`GF-51` C3.1)** | Setting $Y(n) := \#\{1 \le d \le \sqrt{L} : \omega(n+d) - \omega(n) = 2d\}$ on $I = (x/2, x]$ ($L = \log\log x$), a 3-D Fundamental Lemma sieve gives $\mathbb{E}_I[Y^2] \le \mathbb{E}_I[Y] + C_{\mathrm{tri}}$ for an absolute constant $C_{\mathrm{tri}} > 0$. Reduces positive-density collisions purely to a **first-moment lower bound** $\mathbb{E}_I[Y] \ge c > 0$. | `Paper proof` + `External input` (published 3-D Fundamental Lemma) |
| **Zero-preprint all-prefix deficit (`GF-65` E3.1 + `GF-69` A1(b))** | A 6-D Richert-weighted Selberg sieve + Fundamental Lemma at trivial polynomial level $\theta = 1$ (eliminating Maynard–Tao/Bombieri–Vinogradov) produces $\gg N/(\log N)^6$ pairwise disjoint 6-tuples with collisions $q(m+30i) = q(m+30j)$, proving unconditionally for **all** large $N$: $f_{1,N}(E^*(4); 2) \le \frac{1}{2} - c/(\log N)^6$. | `Paper proof` + `External input` (published 6-D textbook sieve) + `Finite certificate` |
| **Preprint-dependent dyadic-scale simple nonnormality (`GF-69` A1(a))** | On a natural-density-1 set of dyadic scales $x = 2^j$, $\mathbb{E}_I[Y] \to c_* = \frac{1}{2\sqrt{\pi}}\int_0^1 e^{-u^2}\,du \in [0.210675, 0.210676] > 1/6$, yielding $\limsup_{\text{good } j} f_{1,2x}(E^*(4); 2) \le \frac{1}{2} - \frac{c_*^2}{8(c_* + C_{\mathrm{tri}})} < \frac{1}{2}$. | `Paper proof` + **`External input` (unrefereed preprint: Tao–Teräväinen, `arXiv:2512.01739v2`, April 2026, Thm 3.1(ii))** |

*(Note: Exact print-edition theorem numbering in Friedlander–Iwaniec, Opera de Cribro (2010), for the 2-D/3-D/6-D textbook sieves still awaits a physical-book verification check.)*

---

## 3. Exact Missing Mathematical Input

Because `GF-51` C3.1 already establishes the second-moment bound $\mathbb{E}_I[Y^2] \le \mathbb{E}_I[Y] + C_{\mathrm{tri}}$ unconditionally from published textbook sieves, **Problem 1A reduces completely to a single peer-reviewed / self-contained first-moment estimate:**

> **Target Estimate (`LLB(c)` on a subsequence):** Exhibit an infinite sequence of scales $x_j \to \infty$ (with $I_j = (x_j/2, x_j]$, $L_j = \log\log x_j$) and a constant $c > 0$ such that
> $$\frac{1}{|I_j|} \sum_{1 \le d \le \sqrt{L_j}} \#\{n \in I_j : \omega(n + d) - \omega(n) = 2d\} \;\ge\; c.$$
> By `GF-69` A1's Fourier-inversion reduction, it suffices to prove — **without unrefereed preprints** — that along some subsequence $x_j \to \infty$, for every $\theta$ in a polynomial mesh of $|\theta| \in [L_j^{-1/3}, \pi]$ and uniformly over shifts $1 \le d \le \sqrt{L_j}$ (or even averaged over $1 \le d \le \sqrt{L_j}$ against the positive Fejér/Gaussian kernel), the **ordinary** dyadic correlation satisfies
> $$\frac{1}{|I_j|}\sum_{n \in I_j} e^{i\theta(\omega(n+d) - \omega(n))} \;=\; o(1) \qquad (\text{or } \ll L_j^{-1/2 - \delta}\text{ integrated over }\theta).$$

For **Problem 1B** (all-prefix fixed deficit), one needs the same cancellation with **no exceptional dyadic scales** (currently open even with `arXiv:2512.01739v2`). For **Problem 1C** ($E(4)$), `GF-65` E3.2–E3.3 shows that marked pair laws alone cannot certify $f_{1,N}(E(4); 2) < 1/2$ because an explicit exponentially mixing 2-state Markov countermodel matches all pair laws while keeping $\mathbb{E}[R_3/8] \ge 0.372802 > 0.370232 \ge t_3$; breaking $E(4)$ requires either **order-4 to order-6 marked factorial moments** (`GF-65`: $4 \le r_{\min}^{\mathrm{marked}}(E(4); W=3) \le 6$) or a **non-local multi-column carry law** breaking the 1-column stationarity floor $0.380742$ (`GF-51` C1).

---

## 4. Explicit Countermodels & Dead Ends to Avoid

1. **Fixed-shift collisions have density zero (`GF-41`, `GF-47`):** For any fixed $d \ge 1$ (or finite shift set $D$), $\#\{n \le N : \omega(n+d) - \omega(n) = 2d\} = o(N)$ (in fact $\asymp N/\sqrt{\log\log N}$). Positive density requires summing over **growing shifts** $1 \le d \le c\sqrt{\log\log N}$.
2. **Signed logarithmic correlations do NOT imply ordinary dyadic correlations (`GF-69` A1):** The bounded sequence $a(n) = (-1)^j$ on $(2^j, 2^{j+1}]$ has logarithmic mean $\to 0$, yet every ordinary dyadic mean has modulus $1$. Consequently, Tao (2015), Tao–Teräväinen (2019), Helfgott–Radziwiłł (2021), and Pilatte (2023) — which bound *signed* logarithmic averages (and for Liouville $(-1)^\Omega$, NOT $(-1)^\omega$) — cannot directly force ordinary dyadic scale bounds unless upgraded to **absolute / mean-square** correlation bounds over scales.
3. **Matomäki–Radziwiłł–Tao (2015) Thm 1.6 bulk rate loses $\sqrt{H}$ (`GF-69` A1):** Applying MRT (2015, Thm 1.6) to $e^{i\theta\omega}$ gives $O(H\log\log H / \log H)$ on the unnormalized shift sum, which integrates to $o(1)$ on a narrow parity arc of width $O(1/H)$ but fails on the bulk; moreover, Cauchy–Schwarz over $n$ followed by full-circle Parseval gives a lower floor $\ge \sqrt{H}$ even when all off-diagonal collisions vanish.
4. **Direct base-4 digit-mass transfer fails for $E(4)$ (`GF-36`, `GF-41`):** Wirsing's theorem gives mean binary digit-sum of $\tau(n)$ exceeding $1.59 > 3/2$ (blocking $k = 2$ direct transfer; $k = 3$ is the sharp threshold).
5. **Pair-correlation / long-range mixing alone fails for $E(4)$ (`GF-65` E3.3):** An explicit 2-state Markov chain satisfies all long-range and shift-averaged pair limits while keeping the 3-column carry statistic above $t_3$.

---

## 5. Exact Verification & Testbench Recipe

- **Zero-float exact Python testbench (Phases 25–28):**
  ```bash
  python -B scripts/phase28_lambert_intrinsic.py   # 21,433 zero-float checks (c_*, A1 all-prefix & counterexample)
  python -B scripts/phase27_lambert_frontier.py    # 24,265 zero-float checks (6-D Selberg f_6(23), E(4) Markov barrier)
  python -B scripts/phase26_mesoscopic_carries.py  # 27,325 zero-float checks (PUB(C), C_lat, E(4) thresholds)
  ```
- **Kernel-verified Lean 4 surrounding core (on Linux `hail`, never WSL):**
  `lake build NormalityChecker.DigitMassTransfer NormalityChecker.NafGeometricTransfer NormalityChecker.LambertDisjunctivity NormalityChecker.Base256Lambert` and `lake env lean Audit.lean`.

---

## Governance Notice

This document is a public/internal research problem packet prepared within the `MathematicsResearch` repository. **No external researcher has been contacted, consulted, or asked to endorse this packet or any result cited herein.** All internal repository audits referenced above are cross-model AI reviews; **cross-model review is not independent human peer review.** Tao–Teräväinen (`arXiv:2512.01739v2`, April 2026) is explicitly classified as an **unrefereed preprint (`External input`)**. Nothing in this packet alters any benchmark status in `docs/benchmarks/classical-constants.toml` (`BC-01`…`BC-50`).
