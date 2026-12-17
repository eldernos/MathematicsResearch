# Referee Report: Strong All-Base Unrestricted First-Repetitions Result

**Role.** Independent review sub-agent (Phase 66, R1/R2 referee check).
**Files audited.** Brief.md (archived separately) (§4 R1/R2 and Appendices A–B), [R1.lean](R1.lean), [AllBases.lean](AllBases.lean), and [Review-lags.md](Review-lags.md).
**Evidence status.** *Paper proof* (independently reconstructed and verified line-by-line) accompanied by a *Proposed Lean 4 formalization* audited by static inspection (no `lake build` or `leanchecker` run on Hail was executed in this review pass). Cross-model AI review is internal validation, not independent human peer review.

---

## 0. Executive Verdict

1. **Strong all-base theorem (`AllBases.lean`): CONFIRMED.**
   For every integer base $b \ge 2$, every $X \in \mathbb{N}$, and every $K \in \mathbb{N}$, the number $E_b(X, K)$ of word lengths $1 \le n \le X$ whose unrestricted first-repetition prefix in the base-$b$ expansion of $e$ satisfies $r_b(n) \le 2n + K$ (including offset $i = 0$ and internally overlapping copies) obeys the explicit unconditional bound
   ```math
   E_b(X, K) \le 320\,\bigl(\lfloor \log_2(X+K)\rfloor + 1\bigr)\,\Bigl(K + \lfloor \log_2(X+K)\rfloor + \lfloor \log_2(32b+120)\rfloor + 2\Bigr).
   ```
   This completely eliminates the Phase 65 paper input (Theorem 1.2 / Appendix A4), removes all parity and non-unit prime restrictions, drops the $i \le j/10$ split, and replaces the exponential $b^K(K+1)(1 + \log^*(2X))$ term in Brief.md (archived separately) eq. (1) by a linear dependence on $K$ with explicit constants.

2. **Single-cluster lemma under $L(u, v) \le v + H$ and $7(J - j) + 4K + 3H \le j$: CONFIRMED (including non-strict ceiling).**
   Reconstructed independently in §1 below. Even under the **non-strict** ceiling $L(u, v) \le v + H$ for all $0 \le u < v \le J$, any two matches of lengths $n \ge j - K$ at $(i, j)$ and $m \ge J - K$ at $(I, J)$ with $j \le J$ and $7(J - j) + 4K + 3H \le j$ satisfy $L(i, j) \ge J - j + m$. Consequently, all lengths witnessed in a cluster collapse into a **single** interval $[j_* - K, j_* + H]$ of size at most $K + H + 1$ (or $K + H$ under a strict ceiling $L(u, v) < v + H$).

3. **Maximal runs / Fine–Wilf claim in `Review-lags.md`: NOT NEEDED (refuted as a requirement).**
   In [Review-lags.md](Review-lags.md#L10-L15), the previous review concluded that short/non-primitive lags require Fine–Wilf, minimal periods, maximal runs, and a separate short/long lag split (paying a factor of $2$). That machinery is unnecessary: transporting the shorter lag $p = J - c$ directly to $(a, a + p)$ (`bothShort`) and propagating the earlier match forward by steps of $J - I$ (`extendLetters`) works uniformly for arbitrary unequal, non-primitive, and mixed short/long lags. This also resolves the open empirical observation in [Review-lags.md](Review-lags.md#L180) that the constant $1$ (a single interval per window, rather than $2$) always held in finite tests.

4. **General density-one bound $r_b(n) > 2n + h(n)$ for ANY $h(n) = o(n)$: CONFIRMED.**
   Restricting $n \in [1, X]$ to $[\varepsilon X, X]$ for fixed $\varepsilon \in (0, 1/2)$ and using the Padé ceiling to bound the earliest second offset **from below** ($j > n - H(X) \ge \varepsilon X - H(X)$) confines $j$ to $[\frac{\varepsilon}{2} X, 2X]$, which is covered by $R(\varepsilon) = \lceil \log(4/\varepsilon)/\log(9/8) \rceil$ multiplicative intervals independent of $X$. Using the envelope $K_\varepsilon(X) = \max_{\lceil \varepsilon X \rceil \le n \le X} \max(0, \lceil h(n) \rceil) = o(X)$ removes any monotonicity assumption on $h$. Moreover, optimizing the low-$n$ cutoff at $Y = 33(K + H)$ upgrades the global count for $0 \le K \le X$ to
   ```math
   E_b(X, K) \ll_b (K + \log X)\,\log\!\left(\frac{2X}{K + \log X} + 1\right),
   ```
   which is $o(X)$ whenever $K = o(X)$ and breaks down precisely at linear $K = \delta X$ ($\delta > 0$), consistent with Appendix B1.

---

## 1. Independent Reconstruction of the Single-Cluster Lemma

Let $d_0, d_1, d_2, \dots$ be an infinite sequence (0-based indexing, so $d_t$ is the $(t+1)$-st fractional digit in 1-based notation). For integers $0 \le u < v$, write $\operatorname{Match}(u, v, \ell)$ if $d_{u+t} = d_{v+t}$ for all $0 \le t < \ell$, and $L(u, v) = \sup\{\ell \ge 0 : \operatorname{Match}(u, v, \ell)\}$.

### Lemma 1.1 (Single-Cluster Propagation)

Fix integers $H, K \ge 0$ and offsets $0 \le i < j \le J$ and $0 \le I < J$. Assume:
1. **(Global ceiling up to $J$)** For every $0 \le u < v \le J$, $L(u, v) \le v + H$.
2. **(Match lengths)** $\operatorname{Match}(i, j, n)$ with $n \ge j - K$, and $\operatorname{Match}(I, J, m)$ with $m \ge J - K$.
3. **(Cluster inequality)** $7(J - j) + 4K + 3H \le j$.

Then $\operatorname{Match}(i, j, J - j + m)$, and hence
```math
j - K \le J - K \le m \le (J - j) + m \le L(i, j) \le j + H.
```

### Proof

Set $d = J - j \ge 0$, so $J = j + d$. From (3) and (2), $n - d \ge j - K - d \ge 6d + 3K + 3H \ge 0$, so $d \le n$. Put $M = \min(n - d, m)$. Check that $4M \ge 3(J + H)$:
```math
4(n - d) - 3(J + H) \ge 4(j - K - d) - 3(j + d + H) = j - 7d - 4K - 3H \ge 0,
```
and $4m \ge 4(j + d - K) \ge 4(j - K - d) \ge 3(J + H)$.

Shifting $\operatorname{Match}(i, j, n)$ by $d$ gives $\operatorname{Match}(i + d, J, n - d)$, hence $\operatorname{Match}(i + d, J, M)$. Truncating $\operatorname{Match}(I, J, m)$ gives $\operatorname{Match}(I, J, M)$.

- **Case 1 ($i + d = I$, equal lags $J - I = j - i$).** Combining $\operatorname{Match}(i, j, n)$ (for $0 \le t < d \le n$) with $\operatorname{Match}(i + d, j + d, m)$ (for $d \le t < d + m$) immediately yields $\operatorname{Match}(i, j, d + m)$.

- **Case 2 ($i + d \ne I$, unequal lags).** Let $a = \min(i + d, I)$ and $c = \max(i + d, I)$, so $0 \le a < c < J$, and both $\operatorname{Match}(a, J, M)$ and $\operatorname{Match}(c, J, M)$ hold.

  *Step 2a (Two ceiling applications).* By transitivity through $J$, $\operatorname{Match}(a, c, M)$ holds. Applying (1) at $(a, c)$ gives
  ```math
  M \le c + H. \tag{1.1}
  ```
  Let $p = J - c \ge 1$. From (1.1), $M + p \le c + p + H = J + H$, so $3M + 3p \le 3(J + H) \le 4M$, which forces $M \ge 3p > p$. Now $0 \le a < a + p < c + p = J$. For every $0 \le t < M - p$, both $t < M$ and $p + t < M$, so
  ```math
  d_{a+t} = d_{J+t} = d_{c+(p+t)} = d_{J+(p+t)} = d_{(a+p)+t}.
  ```
  Thus $\operatorname{Match}(a, a + p, M - p)$. Applying (1) at $(a, a + p)$ gives
  ```math
  M - p \le a + p + H \quad \Longleftrightarrow \quad M \le a + 2p + H. \tag{1.2}
  ```
  Adding $2 \times (1.1)$ and $(1.2)$ eliminates $c$ via $2c + 2p = 2J$:
  ```math
  3M \le a + 2J + 3H.
  ```
  Combining this with $3J + 3H \le 4M$ gives $3J + 3H \le 3M + M \le a + 2J + 3H + M$, hence
  ```math
  J \le a + M = \min(i + d, I) + \min(n - d, m). \tag{1.3}
  ```
  In particular, (1.3) yields both $J \le (i + d) + (n - d) = i + n$ and $J \le I + (n - d) \le I + n$.

  *Step 2b (Conveyor-belt propagation by $P_2 = J - I \ge 1$).* We prove $d_{i+t} = d_{j+t}$ for all $0 \le t < d + m$ by strong induction on $t$. For $t < n$, $\operatorname{Match}(i, j, n)$ applies directly. For $n \le t < d + m$:
  - Since $J \le i + n$ and $i < j$, we have $J \le i + n \le i + t < j + t < j + d + m = J + m$, so $s_1 = i + t - J$ and $s_2 = j + t - J$ both lie in $[0, m)$.
  - Since $J \le I + n$, we have $P_2 = J - I \le n \le t$, so $0 \le t - P_2 < t$.
  - Applying $\operatorname{Match}(I, J, m)$ at $s_1$ and $s_2$ and the induction hypothesis at $t - P_2$:
    ```math
    d_{i+t} = d_{J+s_1} = d_{I+s_1} = d_{i+(t-P_2)} = d_{j+(t-P_2)} = d_{I+s_2} = d_{J+s_2} = d_{j+t}.
    ```
  Hence $\operatorname{Match}(i, j, d + m)$ holds. Applying (1) at $(i, j)$ gives $d + m \le L(i, j) \le j + H$. $\square$

### Corollary 1.2 (Single-Interval Collapse)

Let $\mathcal{W}$ be any set of pairs $(n, j)$ with $0 \le i_n < j$ witnessing $\operatorname{Match}(i_n, j, n)$ and $j - K \le n$. If $(n_*, j_*) \in \mathcal{W}$ minimizes $j$ and every $(m, J) \in \mathcal{W}$ satisfies $7(J - j_*) + 4K + 3H \le j_*$ and the ceiling (1) up to $J$, then every length $m$ occurring in $\mathcal{W}$ lies in $[j_* - K, L(i_{n_*}, j_*)] \subseteq [j_* - K, j_* + H]$ (at most $K + H + 1$ lengths, or $K + H$ under strict ceiling $L(u, v) < v + H$).

---

## 2. Independent Check Against `Review-lags.md` (Are Maximal Runs Needed?)

In [Review-lags.md](Review-lags.md#L10-L15), Opus split witnesses on $[T, 17T/16)$ at lag threshold $T/4$ into short lags and long lags, argued that short lags require passing via Fine–Wilf to the minimal period $P$ and extending to the leftmost pair $(s, s + P)$ of the maximal $P$-periodic run, and counted short and long lags separately to obtain $2(K + F^* + 1)$.

**Independent finding: Maximal runs, Fine–Wilf, minimal periods, and the factor-2 short/long split are all unnecessary.**

| Issue raised in `Review-lags.md` | How Lemma 1.1 / `AllBases.lean` resolves it without runs |
|---|---|
| **(R1) Applying ceiling early in a short-lag run** | Valid observation that the ceiling *must* be available at small offsets $0 \le u < v < T$ (including $u = 0$), not just $v \in [T, T')$. However, one never needs to find the run's leftmost start $s$: `bothShort` applies the ceiling directly at $(a, a + p)$ where $a = \min(i+d, I) \ge 0$ and $p = J - c$, which automatically reaches small second offsets whenever $a$ and $p$ are small. |
| **(R2) Non-primitive lags ($p = kP$)** | `bothShort` transports $p = J - c$ directly without dividing out $k$, and `extendLetters` steps backward by $P_2 = J - I$ without requiring $(j - i) \mid (J - I)$, $(J - I) \mid (j - i)$, or $\gcd$ extraction. |
| **(R3) Sharp upper offset bound $c < J$** | Eliminated algebraically: combining $2(M \le c + H)$ with $M \le a + 2(J - c) + H$ cancels $c$ identically ($2c + 2(J - c) = 2J$). |
| **(R4) Mixed short/long lags & factor $2$** | Lemma 1.1 makes **no assumption** on the sizes of $j - i$ and $J - I$. A short-lag witness and a long-lag witness in the same window cannot coexist outside a single interval $[j_* - K, j_* + H]$. This proves the constant **$1$** that [Review-lags.md](Review-lags.md#L180) observed empirically in all $4{,}000+$ test windows but left unresolved. |

---

## 3. Scope and Code Audit of `R1.lean` and `AllBases.lean` vs `Brief.md` §4 (R1/R2 & Appendix A)

### 3.1 Convention and Definition Alignment

- **0-based `wordAt` vs 1-based digits (`Brief.md` A1).** In `SimpleNormalityKernel`, `wordAt b L x i = ⌊b^L * Int.fract (b^i * x)⌋₊`, so `wordAt b 1 (Real.exp 1) k` is the $(k+1)$-st fractional base-$b$ digit $d_{k+1}$. [AllBases.lean](AllBases.lean#L13-L32) proves `toLetters` and `fromLetters`, establishing `wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j ↔ ∀ t < n, d_{(i+t)+1} = d_{(j+t)+1}`, matching $L(i, j) \ge n$ in Brief.md (archived separately) exactly.
- **Unrestricted offsets and overlaps.** Offsets $i : \mathbb{N}$ include $i = 0$, and no separation $j - i \ge n$ is imposed (`match_overlap` in [R1.lean](R1.lean#L115-L123) explicitly allows internal overlap).
- **Counting lengths, not witnesses (`Brief.md` §4 preamble).**
  - [R1.lean](R1.lean#L184-L195) defines `badLengths b X` as `(Finset.Icc 1 X).filter (fun n => ∃ j, Witness b n j)` directly from existential word equality (no infinite minimum required in the definition) and proves the exact bridge `repetition_iff_bad` ([R1.lean](R1.lean#L238-L241)) to Bugeaud–Kim's $r_b(n) = n + \min\{j : \exists i < j, L(i,j) \ge n\}$ (`repetition hb n`).
  - [AllBases.lean](AllBases.lean#L104-L106) defines `exceptions hb X K` as `(Finset.Icc 1 X).filter (fun n => repetition hb n ≤ 2*n+K)`, which equals $E_b(X, K)$ in Brief.md (archived separately) for all $X, K \in \mathbb{N}$ (including $X = 0$, where `Icc 1 0 = ∅`, and arbitrary $K > \log_b X$). Multiple witnesses for a single length $n$ never inflate the count because the injection `f` encodes each $n \in \text{exceptions}$ once via its canonical `firstOffset hb n`.
- **Elementary Padé floor (`Brief.md` A2).** [R1.lean](R1.lean#L23-L71) proves `euler_pade_floor`: for $0 < q \le 2^h$, $1 < (32h + 120)\operatorname{cost}(q)$, discharging all three sub-claims flagged in [Review-lags.md](Review-lags.md#L149) (`pade_index_bound`, `pade_ratio_upper`, `pade_error_lt`, and `pade_determinant`, including the $q = 1$ edge case). Note that `euler_match_bound` ([R1.lean](R1.lean#L74-L100)) bounds $q = b^j - b^i \le b^j \le 2^{bj}$ using $b \le 2^b$, yielding $b^n < (32bj + 120)b^j$ and `budget b X = (⌊log₂(32b+120)⌋ + 1) + (⌊log₂ X⌋ + 1)` rather than $32j\log_2 b + 120$; this replaces $\log_b$ by $\log_2$ at the cost of a base-dependent constant factor $O_b(1)$, which does not affect any asymptotic or explicit-family claim.

### 3.2 Requirement-by-Requirement Audit Against `Brief.md` §4 (R1/R2)

| `Brief.md` §4 R1/R2 item | Status in `R1.lean` / `AllBases.lean` | Exact declaration & scope notes |
|---|---|---|
| **Preamble:** Direct `badLengths` def, separate `repetition` bridge, $i=0$ & overlap included, count lengths | **Complete** (`R1.lean`) | `Witness`, `badLengths`, `has_repeat`, `firstOffset`, `repetition`, `repetition_le_iff`, `repetition_iff_bad`. *(Minor interface note: `AllBases.exceptions` uses `repetition` directly; equivalence to existential offset form holds via `R1.repetition_le_iff`.)* |
| **Item 1:** Generic `same_lag` on $[T, 5T/4)$ from Padé floor & $10i \le j$; integer/word overlap; isolate small $T$ | **Complete** (`R1.lean`) | `same_lag`, `same_scale_lengths`, `match_overlap`, `local_diameter` (`width b N X = 2*N + 14*budget b X`). |
| **Item 2:** Quarter-octave dyadic count ($\le 5/4$); $C_b(1 + \lfloor\log_2 X\rfloor)^2$ for all even bases + binary & decimal corollaries; expose dependency | **Complete** (`R1.lean`) | `badLengths_card_of_tail` (exposes `TailCut b N`), `euler_even_first_repeats`, `euler_binary_first_repeats`, `euler_decimal_first_repeats`. |
| **Item 3 & A4:** Rederive Phase 65 Theorem 1.2 ($U=b^s$, coincident denominators, non-unit primes) | **Bypassed / Superseded** (`AllBases.lean`) | `AllBases.all_base_first_repeats` proves a strictly stronger all-base bound without Theorem 1.2. *(Note: Theorem 1.2 itself is not audited in these files; if cited elsewhere for offset counts rather than length counts, it still needs its own check.)* |
| **Item 4 (part a) & A1 (1):** All-base bound $E_b(X, K)$, explicit constants, larger growing allowance | **Exceeded** (`AllBases.lean`) | `cluster`, `closeLengths`, `all_base_first_repeats`: explicit $O_b((K + \log X)\log(X+K))$ for **all** $b \ge 2$ and **all** $X, K \in \mathbb{N}$ (even at $K = 0$, removes the ineffective `∃ N` constant of `R1.euler_even_first_repeats`). Density-one corollary is not yet stated in Lean (verified on paper in §4 below). |
| **Item 4 (part b):** $o((\log X)^2)$ exceptions for fixed $K$, or eventual exclusion at one base | **Open** | Not addressed; fixed-$K$ bound remains $\Theta_b((\log X)^2)$. |
| **Item 5:** Decimal $c = 1$, $10^r - 1$ arithmetic, $(1, 5, 4)$ exception | **Out of scope of files** | Not in `R1.lean` or `AllBases.lean`. |
| **Item 6:** Explicit finite sanity checks ($r_2(4) \le 7$; 982 length-1000 decimal blocks at $20\dots 1001$) | **Out of scope of files** | Not formalized in `R1.lean` or `AllBases.lean`. |

### 3.3 Static Lean 4 Inspection Notes

- **Proof logic & arithmetic (`omega`, `Nat` subtraction, casts):** Every declaration in [R1.lean](R1.lean) (365 lines) and [AllBases.lean](AllBases.lean) (188 lines) was checked line-by-line for `Nat` truncated-subtraction hazards (`t - (J - I)`, `i + t - J`, `M - p`, `n - d`), edge cases ($X = 0$, $K = 0$, $q = 1$, $d = 0$), and division/log bounds (`quarter_close`, `eighth_close`, `Nat.ModEq.eq_of_abs_lt`). All proof terms and `omega`/`linarith` obligations are mathematically sound.
- **Axioms:** Both files use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`); `#print axioms` commands are present at the bottom of both files.
- **Module/import packaging for integration:** `R1.lean` uses Lean 4's `module` header with `@[expose] public section` and imports `NormalityChecker.*`, whereas `AllBases.lean` uses `import R1` (without `module`) referencing the local review directory. When moved into an authorized `NormalityChecker/` checkout for Hail verification, `R1.lean` and `AllBases.lean` should be given `NormalityChecker.Phase66*` module paths and run through `lake build`, `Audit.lean`, and `leanchecker` on Hail before upgrading their label from *Paper proof / Proposed Lean* to *Kernel-verified*.

---

## 4. Confirmation of Density-One $r_b(n) > 2n + h(n)$ for Arbitrary $h(n) = o(n)$

### Theorem 4.1 (Arbitrary Sublinear Allowance on Density One)

Fix any integer base $b \ge 2$ and **any** function $h : \mathbb{N} \to \mathbb{R}$ (not assumed monotone or nonnegative) satisfying $\lim_{n \to \infty} h(n)/n = 0$. Then
```math
\lim_{X \to \infty} \frac{\#\{1 \le n \le X : r_b(n) \le 2n + h(n)\}}{X} = 0.
```
Equivalently, $r_b(n) > 2n + h(n)$ holds on a subset of $\mathbb{N}$ of natural density $1$.

### Proof (Fixed-$\varepsilon$ Truncation + Finite Multiplicative Cover)

1. **Non-monotone envelope.** For each $X \ge 1$ and fixed $\varepsilon \in (0, 1/2)$, define the nonnegative integer
   ```math
   K(X) := \max_{1 \le n \le X} \max\bigl(0,\, \lceil h(n) \rceil\bigr) \in \mathbb{N}.
   ```
   *(One may equally take the maximum over $\lceil \varepsilon X \rceil \le n \le X$.)* Because $h(n)/n \to 0$, we have $K(X)/X \to 0$ as $X \to \infty$ without any monotonicity assumption on $h$. (Note: evaluating $\lfloor h(X) \rfloor$ at the endpoint $X$ alone would fail for oscillating $h(n) = o(n)$.) Every $1 \le n \le X$ with $r_b(n) \le 2n + h(n)$ satisfies $r_b(n) \le 2n + K(X)$, i.e., $n \in \text{exceptions } hb\ X\ K(X)$.

2. **Restricting $n$ to $[\varepsilon X, X]$ forces a lower bound on $j$.**
   Split $\{1 \le n \le X : r_b(n) \le 2n + h(n)\}$ into $n < \varepsilon X$ (at most $\varepsilon X$ integers) and $n \in [\varepsilon X, X]$.
   For any exceptional $n \in [\varepsilon X, X]$, let $j = \text{firstOffset}_b(n) = r_b(n) - n$. Then:
   - **Upper bound:** $j \le n + K(X) \le X + K(X)$.
   - **Lower bound (crucial ceiling bridge):** Since $0 \le i < j \le X + K(X)$ witnesses a match of length $n$, `match_short` gives $n < j + H(X)$, where $H(X) := \text{budget } b\ (X + K(X)) = O_b(\log(X + K(X)))$. Since $K(X) = o(X)$, we have $H(X) = O_b(\log X) = o(X)$, and therefore
     ```math
     j > n - H(X) \ge \varepsilon X - H(X).
     ```
   Choose $X_0(b, \varepsilon, h)$ so that for all $X \ge X_0$, $H(X) \le \frac{\varepsilon}{2} X$ and $K(X) \le X$. Then every exceptional $n \in [\varepsilon X, X]$ has
   ```math
   \frac{\varepsilon}{2} X \le j \le 2X.
   ```

3. **Finitely many multiplicative intervals of second offsets.**
   Cover $[\frac{\varepsilon}{2} X, 2X]$ by $R(\varepsilon) := \bigl\lceil \frac{\log(4/\varepsilon)}{\log(9/8)} \bigr\rceil$ multiplicative intervals $[T_r, \frac{9}{8} T_r)$ with $T_r = (9/8)^r \frac{\varepsilon}{2} X$ ($0 \le r < R(\varepsilon)$). Crucially, $R(\varepsilon)$ depends **only on $\varepsilon$**, not on $X$.
   Within each interval $[T_r, \frac{9}{8} T_r)$, any two witnesses satisfy $j \le J < \frac{9}{8} j$ (so $8J \le 9j$). Applying `closeLengths` from [AllBases.lean](AllBases.lean#L121-L135) directly shows that all exceptional lengths $n$ mapped to interval $r$ have pairwise difference $< \text{spanWidth } b\ X\ K(X) = 40\bigl(K(X) + H(X)\bigr)$, hence at most $40\bigl(K(X) + H(X)\bigr)$ lengths per interval.
   *(Sharper version via Lemma 1.1: once $32 K(X) + 24 H(X) \le \frac{\varepsilon}{2} X$, every $j_* \ge \frac{\varepsilon}{2} X$ and $J < \frac{9}{8} j_*$ automatically satisfy $7(J - j_*) + 4K(X) + 3H(X) < j_*$, so Corollary 1.2 bounds each interval by $K(X) + H(X)$ lengths.)*

4. **Conclusion.** For all $X \ge X_0(b, \varepsilon, h)$,
   ```math
   \#\{1 \le n \le X : r_b(n) \le 2n + h(n)\} \le \varepsilon X + R(\varepsilon)\bigl(K(X) + H(X)\bigr).
   ```
   Dividing by $X$ and taking $\limsup_{X \to \infty}$ yields $\le \varepsilon$ because $R(\varepsilon)$ is fixed while $\frac{K(X) + H(X)}{X} \to 0$. Since $\varepsilon \in (0, 1/2)$ is arbitrary, the limit is $0$. $\square$

### Remark 4.2 (Uniform Sharp Finite Bound and Why the Method Stops at $2n + o(n)$)

Why did `AllBases.all_base_first_repeats` and `Review-lags.md` carry an extra $\log X$ factor in $O_b((K + \log X)\log X)$, seemingly restricting $h(n)$ to $o(n / \log n)$? Because they charged $O(K + H)$ lengths to **each** of the $\approx \log_2 K$ early octaves $j \in 2^k, 2^{k+1})$ with $2^k \lesssim K$, whereas `match_short` forces every witness with $j < 33K + 32H$ to satisfy $n < j + H < 33(K + H)$ — at most $33(K + H) - 1$ positive integers $n$ **in total** across all early octaves combined.

Splitting at the optimal cutoff $Y = 33(K + H)$ (for $33(K + H) \le X$, where $H = \text{budget } b\ (X + K)$) leaves only the eighth-octaves with $\lfloor \log_2(32(K+H)) \rfloor \le k \le \lfloor \log_2(X+K) \rfloor$, in every one of which `hlarge` holds strictly ($j_* > 32K + 24H$), yielding the uniform bound for all $0 \le K \le X$:
```math
E_b(X, K) \le 33(K + H) + 8\Bigl(\bigl\lfloor \log_2(X+K)\bigr\rfloor - \bigl\lfloor \log_2(32(K+H))\bigr\rfloor + 1\Bigr)(K + H) \ll_b (K + \log X)\,\log\!\left(\frac{2X}{K + \log X} + 1\right).
```
This gives an immediate quantitative version of Theorem 4.1 and clarifies the exact boundary with [Brief.md (archived separately) Appendix B1:
- Whenever $K = o(X)$, $(K + \log X)\log(\frac{2X}{K + \log X} + 1) = o(X)$.
- At a linear gain $K = \delta X$ ($\delta > 0$ fixed), the bound becomes $\Theta(\delta \log(1/\delta)\, X)$, which is **not** $o(X)$. Indeed, an infinite word satisfying $L(u, v) \le v$ can still have exact squares $r(N_m) = 2N_m$ along a geometric sequence $N_m = \lfloor (9/8)^m \rfloor$; by monotonicity $r(n) - n \le N_m$, such a word has $\liminf r(n)/n = 2$ and positive lower density of $\{n : r(n) \le (2+\delta)n\}$ for every $\delta > 0$, while satisfying $r(n) > 2n + h(n)$ on density $1$ for every $h(n) = o(n)$.

---

## 5. Scope Discipline and Benchmark Impact

- **What changes mathematically:** Under the `Brief.md` §1 decision criteria, `R1.lean`, `AllBases.lean`, and Theorem 4.1 establish a **substantial independent result** on Euler's number $e$: unconditional, explicit $O_b((\log X)^2)$ exceptional-length control for unrestricted first repeats (including digit $1$ and overlaps) in **every** integer base $b \ge 2$, uniform $(K + \log X)\log(\frac{2X}{K+\log X}+1)$ control for growing allowances, and $r_b(n) > 2n + h(n)$ on a set of natural density $1$ for **every** $h(n) = o(n)$.
- **What does NOT follow (Appendix A5 & Appendix B):**
  - No assertion for *every* sufficiently large $n$, and no $o((\log X)^2)$ bound at fixed $K$.
  - No strict increase $\liminf_{n \to \infty} r_b(n)/n > 2$, hence no restricted irrationality exponent gain $\mu_*(e; b) < 2$ via Appendix B1.
  - No superlogarithmic binary change growth $T_2(N)/\log N \to \infty$, no discrepancy bound $D_N < 1$, and no recurrence of any named digit in base $b \ge 3$ (ruled out as a pure repetition corollary by the Appendix B2 control word $a_m = \lfloor \rho^m \rfloor$).
  - **Zero permanent benchmark status changes** (`BC-01`…`BC-50` and `OB-*` unchanged).
