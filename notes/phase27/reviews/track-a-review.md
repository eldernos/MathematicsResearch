# Independent Cross-Provider Adversarial Review: Phase 27 Track A

- **Target:** Phase 27 Track A — *Expansion Atlas, Equivalence Theory, Carry Gauges, Impossibility Barriers & OP-12 Subproducts* (authored by Claude `xhigh`)
- **Reviewed files:**
  - `notes/phase27/expansion-atlas-and-equivalence.md`
  - `scripts/phase27_expansion_atlas.py`
  - `docs/atlas/SCHEMA.md`
  - `docs/atlas/expansions.toml`
- **Review date:** 2026-11-28
- **Reviewer:** Independent cross-provider adversarial reviewer (Gemini 4 Neon)
- **Review disclaimer:** **Cross-model review is not independent human peer review.** Every independent check below is a mechanical or mathematical audit; priority claims and literature attributions remain provisional pending human specialist review.

---

## Executive Verdict

- **Verdict:** **`REPAIR REQUIRED`**
- **Findings summary:** **3 Critical**, **4 Major**, **4 Minor**

The core mathematical theorems of Track A are unusually clean and largely airtight: **Theorems A3.2–A3.5, A3.7** (equivalence separations including the Pell doubling proof for $\sqrt{2}$, integer/rational carry gauges, prime-set splitting, digit-oracle triviality), **Theorems A4.1–A4.6, A4.9–A4.10** (Pólya–Carlson organizing barrier, Eisenstein constants, insertion-ratio and Ridout barriers, interference index), and **all of Section 6 (A5.1–A5.9)** (rational kernel lemma, exact $D_\infty(R_s; b)$, sparse-digit gap lemma, $r$-factor OP-12 subproducts, Sturmian prescribed real support dimension, two-cluster lemma and self-contained sharpening of `GF-32` for $Y_b$ with $D^+(Y_3; 3) \le 23/27$, weighted-degree threshold, and density non-monotonicity) survive independent re-derivation from scratch with zero flaws. The Windows verification script passes with exit code `0` in `3.84 s`, matches every printed certificate count verbatim (`637,906 [exact] + 40,426 [encl]`), and contains zero floats in any mathematical computation.

However, adversarial auditing uncovered **3 Critical** mathematical errors and **4 Major** proof/schema/atlas errors that must be repaired before acceptance:

1. **Critical-1 (`Theorem A3.6(b)–(c)`):** The $p$-polar part $\pi_p(\tau_N)$ of tails and the pole-removal gauge $\delta_{N+1} = -\pi_p(\tau_N)$ are **undefined** whenever $x$ is irrational (every tail $\tau_N = b^N(x - X_N)$ is irrational and the tail series does not converge $p$-adically for $p \nmid b$). The script missed this because it only tested finitely supported sequences (rational $x$). The true universal invariant is $\pi_p(b^N X_N)$ (and $\pi_p(X_N)$), with universal pole-removal gauge $\delta_{N+1} = +\pi_p(b^N X_N)$.
2. **Critical-2 (`EA-08`, Ramanujan's $1/\pi$ series, and Note §3.3):** Claims `(k!)^4` is only "mostly" cancelled by `(4k)!`, classifying Ramanujan's series as `R4_dense_all_prime` and "not globally bounded". In fact $(4k)!/(k!)^4 = \binom{4k}{k,k,k,k} \in \mathbb{Z}$ cancels `(k!)^4` **completely**; the series coefficients are integers (globally bounded, $A = B = 1$, $\rho = 1/256$), and the term denominators only involve $\{2, 3, 11\}$ (`R3_interfering_axes` in base 2 with $\iota = 2$, not `R4`).
3. **Critical-3 (`EA-30`, Shallit folding CF of Kempner, and Note §3.10):** Claims "the convergents at fold points are the radix prefixes, with denominators $u^{2^K}$" (`R5_integer_only`) and "folding is a prefix equivalence at fold points". For every $u \ge 2$ and every $K \ge 0$, $S - S_K > u^{-2^{K+1}} = 1/q_K^2$, whereas every convergent $p_m/q_m$ ($m \ge 1$) of an infinite simple CF satisfies $|S - p_m/q_m| < 1/q_m^2$. Thus **no $S_K$ is ever a convergent of $S$**; for $u = 2$, the actual convergent denominators `1, 1, 5, 11, 49, 207, 1291, ...` are all odd and divisible by at least 16 odd primes in the first 40 terms. This also contradicts `EA-30`'s own `equivalence_class = ["value:EA-24"]`.
4. **Major-1 (`Theorem A1.6 P2` and Note §5.1 line 303):** P2's claim that a D-finite representation with subexponential numerators needs non-globally-bounded denominators has a proof gap—Theorem A4.2 (E1) requires $\rho \ge A$, whereas $|p_n| = e^{o(n)}$ only yields $\rho \ge 1$. Line 303's disjunction ("not globally bounded or coefficients of exponential size") is directly refuted by $\sqrt{2} = \sum \frac{\binom{2n}{n}}{4^n} 2^{-n}$ (globally bounded, $|a_n| \to 0$; it is the rescaled integer coefficients $B A^n a_n$ that grow exponentially).
5. **Major-2 (`EA-40` violates `docs/atlas/SCHEMA.md`):** `EA-40` has `target = "ln 2"`, `benchmarks = ["BC-09"]`, and states "it proves nothing about ln 2", yet sets `evidence_level = "Paper proof"` instead of `"Open"`, directly violating `SCHEMA.md` line 51.
6. **Major-3 (`§2.1` line 64, `Definition A4.7`, and `Q_N` notation clash):** Reduced denominators in composite base $b$ are $d_{b,N} Q_N$ ($d_{b,N}$ $b$-smooth), not $b^{e_N} Q_N$ (e.g. $1/2$ in base $6$ or $10$); Definition A4.7's R5 characterization fails for transient primes cancelled at the next step (giving $\mathcal{S} = \mathcal{P} = \emptyset$ while no fixed integer clears all denominators); and `Q_N` switches silently between radix-coprime part (§2.1, Axis 3, A4.7) and full reduced denominator (Axis 9, A1.5, A1.6 P3, A4.3, A4.6).
7. **Major-4 (Additional factual/numerical errors in `EA-13`, `EA-14`, `EA-28`, `EA-31`):** `EA-14` understates Alladi–Robinson approximant convergence by $2\times$ (`2.54n` vs actual `5.09n` binary digits, confusing $I_n$ with $I_n/|c_n|$); `EA-28` overstates Euler's CF denominators of $e$ by $2\times$ in the exponent (`(2k/e)^{2k}` vs actual `(4k/e)^k`); `EA-31` omits $2 A_n$ from the denominator of $B_n/A_n$ (`lcm(1,...,n)^3` fails already at $n = 1$: $6/5$); `EA-13` mixes `rational_bounded_denominator` with `R4_dense_all_prime`.

---

## 1. Protocol 1: Script Execution, Independent AST Float Audit & Atlas Schema Audit

### 1.1 Direct Windows Execution & Count Verification

Executed directly on Windows (no WSL):
```powershell
Measure-Command { python -B scripts/phase27_expansion_atlas.py | Out-Default }
```
- **Exit code:** `0`
- **Wall-clock runtime:** `3.842 s` (script prints `3s`)
- **Verbatim section-by-section count comparison** against `notes/phase27/expansion-atlas-and-equivalence.md` §7 (lines 518–526):

| Section | Script `[exact]` | Note `[exact]` | Script `[encl]` | Note `[encl]` | Match? |
| --- | ---: | ---: | ---: | ---: | --- |
| 0. AST audit | `1` | `1` | `0` | `0` | Exact |
| 1. Atlas validation | `2,824` | `2,824` | `0` | `0` | Exact |
| 2. Record certificates | `564,333` | `564,333` | `364` | `364` | Exact |
| 3. A3 equivalence & carry gauges | `38,108` | `38,108` | `0` | `0` | Exact |
| 4. A4 structural impossibility | `2,958` | `2,958` | `18` | `18` | Exact |
| 5. A5 engineered separations | `29,682` | `29,682` | `40,044` | `40,044` | Exact |
| **TOTAL** | **`637,906`** | **`637,906`** | **`40,426`** | **`40,426`** | **Exact** |

### 1.2 Independent AST Float Audit

Independently parsed `scripts/phase27_expansion_atlas.py` via Python `ast`:
- **Float/complex literals:** `0`.
- **True divisions (`/`):** Only `Fr(a) / Fr(b)` inside `fdiv` (line 99) and `pathlib.Path` joins (`ROOT / ...`, `bdir / ...`).
- **Exponents (`**` and `pow`):** Every `**` has a non-negative integer exponent (checked all dynamic expressions statically); the only `pow(...)` calls (lines 1322, 1420) are 3-argument modular inverses `pow(v, -1, pk)` returning exact `int`.
- **`math` imports:** Strictly `{comb, factorial, gcd, isqrt}` (all integer-valued).
- **Runtime float trap:** `_typed(*xs)` checks `type(x) is int or type(x) is Fr` (not `isinstance`, rejecting `bool` too).
- **Only float in the file:** `time.time()` at lines 2049 and 2084 for wall-clock timing display (never enters any `[exact]` or `[encl]` check; switching to `time.monotonic_ns()` would remove even that).
- **Tail-bound audit of all 40 record certificates (`ck_*`, lines 692–1255):** Every single series truncation, ratio-test tail bound, Weierstrass product bracket (`euler_product_iv`, `ck_partition_reciprocal`, `ck_theta3_triple`), integral bound (`zeta3`, `alladi_robinson`), and Kuipers–Niederreiter perturbation bound (`2 / b^T` in `disc_enclosure`) was independently checked and is mathematically valid.

### 1.3 Atlas Schema & Record-by-Record Audit (`EA-01` … `EA-40`)

- **Structural checks against `docs/atlas/SCHEMA.md`:**
  - `[meta]` has exact keys `schema_version = 1`, `status_as_of = "Phase 27"`, `family_count = 13`, `record_count = 40`.
  - All 40 records `EA-01` … `EA-40` are sequential, have all 20 schema fields (15 H5 + 5 structural), unique names, valid enums/prefixes, existing registry IDs (236 registry IDs loaded; zero invented IDs), existing benchmark IDs (77 loaded), valid note theorem labels in `barriers`, valid years in `sources`, and at least 2 records per family (`taylor`: 3, `bbp`: 3, `hypergeometric`: 3, `binomial_catalan`: 3, `moment_integral`: 2, `lambert_divisor`: 3, `euler_partition`: 3, `theta_modular`: 3, `mahler_automatic`: 3, `continued_fraction`: 4, `multivariate_diagonal`: 2, `lacunary`: 3, `hybrid`: 5).
- **Semantic / mathematical / schema-policy defects found in `docs/atlas/expansions.toml`:**
  - **Critical-2:** `EA-08` (Ramanujan $1/\pi$) — false `denominator_structure` (`R4_dense_all_prime` and false cancellation claim) and false `barriers` ("not globally bounded").
  - **Critical-3:** `EA-30` (Shallit Kempner CF) — false `denominator_structure` (`R5_integer_only`, convergents = $S_K$, denominators $u^{2^K}$), false `barriers` ("prefix equivalence at fold points"), self-contradiction with `value:EA-24`, and conflation of infinite CF vs fold sequence.
  - **Major-2:** `EA-40` (All-prime carry gauge of `ln 2`) — `evidence_level = "Paper proof"` violates `SCHEMA.md` line 51 for `target = "ln 2"`, `benchmarks = ["BC-09"]` (must be `"Open"`).
  - **Major-4:** `EA-13` (`rational_bounded_denominator` vs `R4_dense_all_prime`), `EA-14` (`2.54n` vs actual `5.09n` binary digits), `EA-28` (`(2k/e)^{2k}` vs actual `(4k/e)^k`; plus `super_geometric` mismatch with `EA-02` for both `EA-28` and `EA-29`), `EA-31` (`denominators lcm(1,...,n)^3` omits `2 A_n`).
  - **Minor-1:** Precision slips in `EA-06`, `EA-07`, `EA-27`, `EA-34`, `EA-36`, `EA-40` (missing clique link `EA-40`–`EA-14` and `a'_0` boundary), `EA-25`/`EA-26`/`EA-38` (`BF-27` scope note).

---

## 2. Protocol 2: Deep Adversarial Audit of A1 (Taxonomy, Axes, Pareto Trade-Offs & Score Impossibility)

### 2.1 Verified Results
- **Radix-primary normal form uniqueness (Definition A1.1, line 62):** Independently verified for arbitrary composite $b \ge 2$. If $a/(q b^m) = a'/(q' b^{m'})$ with $\gcd(q, b) = \gcd(q', b) = 1$, $\gcd(a, q) = \gcd(a', q') = 1$, $b \nmid a$, $b \nmid a'$, then $q$ and $q'$ are both the $b$-coprime part of the reduced denominator, so $q = q'$; assuming $m' \ge m$ gives $a b^{m'-m} = a'$, forcing $m' = m$ and $a = a'$ since $b \nmid a'$. Completely rigorous.
- **Theorem A1.6 P3 (convergence vs denominators, $\lambda \le c\mu$ and golden-ratio tightness):** Verified. Taking $m_n = \lfloor \log_b(F_n F_{n+1}) \rfloor$ gives $Q_n = F_{n+1} = b^{m_n/2 + O(1)}$ ($c = 1/2$), $E_n = |\varphi - F_{n+2}/F_{n+1}| = 1/(F_{n+1}(\varphi F_{n+1} + F_n)) \asymp F_{n+1}^{-2} = b^{-m_{n+1} + O(1)}$, $\lambda = \limsup m_{n+1}/m_n = 1$, and $\mu(\varphi) = 2$, attaining $\lambda = c\mu$ identically.
- **Theorem A1.6 P4 (sparsity vs normality)** and **P5 (coherence is not multiplicative):** Valid reductions to `GF-01` and Theorem A5.4.
- **Proposition A1.7 (impossibility of density-monotone and sign-blind $K_b$ scores):** Verified. Proposition A5.9 realizes densities $0, 1/s, 1$ with $K_b$-membership $\text{in}, \text{out}, \text{in}$; Theorem A5.7 realizes identical supports, absolute values, denominators, schedules, and convergence rates with $\prod F_i^+ = b/(b-1) \in K_b$ and $\prod F_i^- = Y_b \notin K_b$.

### 2.2 Findings in A1
- **Major-1 (Proof gap in Theorem A1.6 P2, lines 109 & 114):**
  - Line 109 asserts: *"a D-finite representation with subexponential numerators needs denominators that are not globally bounded (Theorem A4.2)."*
  - Line 114 cites Theorem A4.2 (E1) as the proof.
  - **Gap:** E1 requires $B A^n a_n \in \mathbb{Z}$ **and** $\rho \ge A$. If $a_n = p_n/q_n$ has subexponential numerators $|p_n| = e^{o(n)}$ and globally bounded denominators $q_n \mid B A^n$, we only deduce $|a_n| \le |p_n| = e^{o(n)}$, hence $\rho \ge 1$—**not** $\rho \ge A$ when $A \ge 2$. E1 applies directly only when $A = 1$ (bounded denominators $q_n \mid B$), or under an additional hypothesis such as $\rho \ge A$ (e.g., $q_n \ge A^{n - o(n)}$).
- **Major-3(A, C) (§2.1 line 64 composite-$b$ denominator error and `Q_N` notation clash):**
  - Line 64 claims reduced prefix denominators are $b^{e_N} Q_N$ with $\gcd(Q_N, b) = 1$, false for composite $b$ (e.g., $1/2 = 3/6$ in base $6$ has reduced denominator $2 \neq 6^e Q$).
  - `Q_N` is defined as the radix-coprime denominator in §2.1 (line 64) and Axis 3 (line 89), then silently used as the **full** reduced denominator in Axis 9 (line 95), Theorem A1.5 (line 105: "$Q_N \le b^N$"), and Theorem A1.6 P3 (line 110).
- **Minor-2 (Proposition A1.4, Theorem A1.5, Theorem A1.6 numbering):**
  - Prop A1.4(c) needs absolute convergence of $\Phi_i$ to guarantee $\sum |X_N - X_{N-1}| < \infty$ (Definition A1.1) and large enough $N$ so the denominator of $R$ does not vanish; (e) needs $c_n \neq 0$, $r_n, c_n \in \mathbb{Q}$, and $(\int P_n R)/c_n \to 0$; (f) writes *"the $N$-fold iterate $\sum_{j<N} g(z^{k^j}) + f(z^{k^N})$ defines $X_N$"*—$X_N$ is $\sum_{j<N} g(z^{k^j})$ alone (with $f(0) = 0$ and rational-valued $g$).
  - Theorem A1.5 cites Theorem A3.3 (integer gauges) for all representations of $x$, rather than Theorem A3.5(a) (rational gauges, after grouping by radix slot $m_n$).
  - Theorem A1.6 starts at label `P2` (skipping `P1`).

---

## 3. Protocol 3: Deep Adversarial Audit of A3 (Equivalence Notions & Carry Gauges)

### 3.1 Verified Results
- **Theorem A3.2 (separations of equivalence notions):**
  - `(ii)` without `(iv)`: $\sum_{n \ge 1} \frac{1}{n(n+1)}$ over blocks $[2^{M-1}, 2^M - 1]$ telescopes to $\frac{1}{2^{M-1}} - \frac{1}{2^M} = 2^{-M}$, so $X_{2^k - 1} = 1 - 2^{-k} = X'_k$ while $X_2 = 2/3 \neq 3/4 = X'_2$. Exact.
  - `(v)` value-only pair for $\sqrt{2}$: Re-derived every step. Using $(1 + \sqrt{2})^m = H_m + P_m \sqrt{2}$, $H_m$ is always odd, $P_n$ is odd iff $n$ is odd, and $P_{2m} = 2 P_m H_m$ forces $H_m = 1$ (hence $m \le 1$) whenever $P_{2m}$ is a power of $2$. Thus $P_n$ is a power of $2$ iff $n \in \{1, 2\}$, giving convergents $1/1$ and $3/2 > \sqrt{2} > B_N$; hence $\{B_N\} \cap \{H_n/P_n\} = \{1\}$. Completely watertight.
  - `(c)` finite coincidence $T_3 = 1/2 + 1/8 + 1/24 = 2/3 = A_0$ for $\ln 2$, with $A_K$ always odd-denominator and $T_N$ even-denominator for $4 \le N \le 300$ (independently checked through $N = 200$). Honestly marked `Open` for all $N \ge 4$.
- **Theorem A3.3 (exact integer carry-gauge theorem):** Re-derived from scratch. Telescoping $\sum_{n=0}^N (b\delta_n - \delta_{n+1}) b^{-n} = b\delta_0 - \delta_{N+1} b^{-N}$ gives $\sum_{n=0}^N (a'_n - a_n) b^{-n} = -\delta_{N+1} b^{-N}$ when $\delta_0 = 0$; inversion $\delta_{N+1} = \sum_{n=0}^N (a_n - a'_n) b^{N-n} \in \mathbb{Z}$ satisfies $\delta_0 = 0$, the recursion $a'_N = a_N + b\delta_N - \delta_{N+1}$, and $\delta_{N+1} b^{-N} \to F(1/b) - F'(1/b)$; uniqueness, the $b - S$ kernel $\delta_n = c b^{n-1}$ for $a'_0 = a_0 - c$, the boundary freedom $\eta_n = \eta_0 b^n$, and the growth example $\delta_n = \lfloor b^n/n \rfloor$ are all 100% exact.
- **Theorem A3.4 (generating-function form):** $(1 - bz)\Delta(z) = \sum_{n \ge 0}(b\delta_n - \delta_{n+1}) z^n = F'(z) - F(z)$ with $\Delta(z) = -\sum_{n \ge 1}\delta_n z^{n-1}$ and $\delta_0 = 0$; partial sums at $z = 1/b$ equal $-\delta_{N+1} b^{-N}$. 100% exact.
- **Theorem A3.5 (rational and prime-local gauges):**
  - (a) Ring operations preserve $R \subseteq \mathbb{Q}$. Exact.
  - (b) $X'_N = X_N - \delta_{N+1} b^{-N}$ and $\tau'_N = \tau_N + \delta_{N+1}$. Exact.
  - (c) Multi-prime splitting $G_{\Sigma_1 \cup \Sigma_2} = G_{\Sigma_1} + G_{\Sigma_2}$ with $|\delta^{(1)}_n| < 1$, $|\delta^{(2)}_n| \le |\delta_n| + 1$: writing $r = m/(d_1 d_2)$ with $\gcd(d_1, d_2) = 1$ and $u \equiv m d_2^{-1} \pmod{d_1}$, $u \in [0, d_1)$, gives $r_1 = u/d_1 \in R_{\Sigma_1} \cap [0, 1)$ and $r_2 = r - r_1 \in d_2^{-1}\mathbb{Z} \subseteq R_{\Sigma_2}$ with $|r_2| < |r| + 1$; boundedness of $\delta^{(1)}$ preserves the growth condition. Exact even for infinite disjoint $\Sigma_1, \Sigma_2$.
- **Theorem A3.7 (digit-oracle triviality):**
  - (a) $\delta_n = 1$ ($n \ge 1$) gives $a'_n = d_n + b - 1 \in [b-1, 2b-2] \ge 1$, occupied density $1$. Exact.
  - (b) $\delta_n = 1/L_n$ with $L_n = \prod_{p \nmid b,\, p \le \lfloor \log_2 n \rfloor + 3} p$ yields $X'_N = (b^N X_N L_{N+1} - 1)/(b^N L_{N+1})$, numerator $\equiv -1 \pmod p$ for every $p \mid L_{N+1}$, and $\log L_{N+1} = O(\log N)$ by Chebyshev. Exact.
  - (c) $\delta_{N+1} = p^{-\lfloor \log_2(N+1) \rfloor}$ yields exact $p$-depth $\lfloor \log_2(N+1) \rfloor$ in R1. Exact.

### 3.2 Findings in A3
- **Critical-1 (Theorem A3.6(b)–(c), lines 260–264 & Summary line 26 — undefined $\pi_p(\tau_N)$ for irrational $x$):**
  - Line 247 defines $\pi_p(r)$ exclusively for $r \in \mathbb{Q}$.
  - Theorem A3.6(b) asserts that for $p \notin \Sigma$ with $p \nmid b$, *"the $p$-polar parts $\pi_p(\tau_N)$ of all tails and $\pi_p(X_N)$ of all prefixes, hence the $p$-pole depths of tails and prefixes"* are invariant under $\Sigma$-gauges.
  - Theorem A3.6(c) constructs the $p$-pole removal gauge $\delta_{N+1} = -\pi_p(\tau_N)$ for $p \in \Sigma$.
  - **Why this fails:** For every **irrational** real $x$, $\tau_N = b^N(x - X_N)$ is **irrational**, so $\tau_N \notin \mathbb{Q}$. Moreover, the series $\sum_{n > N} a_n b^{N-n}$ does not converge in $\mathbb{Q}_p$ when $p \nmid b$ (since $|b^{N-n}|_p = 1$). Therefore $\pi_p(\tau_N)$ is **undefined** and the gauge $\delta_{N+1} = -\pi_p(\tau_N)$ does not exist for any irrational $x$!
  - **Why tests missed it:** `gauge_rational_tests()` (`scripts/phase27_expansion_atlas.py:1386-1427`) only tests finitely supported sequences (`len(a) = M + 1`), for which $x \in \mathbb{Q}$ and $\tau_N \in \mathbb{Q}$.
  - **Exact fix:** State A3.6(b) for the prefixes $\pi_p(X_N)$ and shifted prefixes $\pi_p(b^N X_N)$ (always rational for every $x \in \mathbb{R}$, with $b^N X'_N = b^N X_N - \delta_{N+1}$), noting that $\pi_p(\tau_N)$ is defined only when $x \in \mathbb{Q}$. Replace the pole-removal gauge in A3.6(c) with $\delta_{N+1} = +\pi_p(b^N X_N)$, which satisfies $|\delta_{N+1}| < 1$ and makes $b^N X'_N = b^N X_N - \pi_p(b^N X_N) \in \mathbb{Z}_{(p)}$, hence $X'_N \in \mathbb{Z}_{(p)}$ and $a'_N \in \mathbb{Z}_{(p)}$ for all $N \ge 0$ and **all** real $x$. (The pole-creation gauge $\delta_{N+1} = p^{-1 - k_N}$ in A3.6(c) already uses $X_N$ and is valid for all real $x$, taking $v_p(0) = +\infty \implies k_N = 0$.)
- **Minor-2 (Definition A3.1 / Theorem A3.2(a)):** `(i)` permits a fixed finite index shift whereas `(iv)` demands $X_N = X'_N$ for all $N$ without shift; align the two definitions so `(i) => (iv)` holds literally.

---

## 4. Protocol 4: Deep Adversarial Audit of A4 (Impossibility Barriers & 5-Regime Classification)

### 4.1 Verified Results
- **Theorem A4.1 (Pólya–Carlson–D-finite barrier):** Explicitly framed as an organizing limitation assembled from classical theorems (*"it is **not** a novelty claim"*). Every step of the assembly (polynomials for $\rho > 1$; Pólya–Carlson for $\rho = 1$; D-finite analytic continuation along paths avoiding finitely many singularities of the leading coefficient; Fatou's lemma giving $P/Q \in \mathbb{Z}[z]$ with $Q(0) = 1$; reversed monic polynomial $z^{\deg Q} Q(1/z)$ with roots in $|z| \le 1$ and product $|\operatorname{lead}(Q)| \ge 1$ forcing all roots on $|z| = 1$; Kronecker's theorem giving cyclotomic $Q$) is completely rigorous.
- **Theorem A4.2 (E1–E4):**
  - **E1:** $g(z) = B f(Az) \in \mathbb{Z}[[z]]$ is D-finite with radius $\rho/A \ge 1$; applies A4.1(c) (and (a) for $\rho > A$). Both necessity counterexamples ($-\ln(1-z)$ via $p > \max(A, B)$ and $(1-4z)^{-1/2}$) are exact.
  - **E2:** Algebraic $\implies$ globally bounded (Eisenstein 1852) and D-finite $\implies \rho < A$ when irrational. Independently verified Eisenstein constants for all $n \ge 0$: $4^n \binom{1/2}{n} = (-1)^{n-1} 2 C_{n-1} \in \mathbb{Z}$ ($n \ge 1$) with $2^2 \binom{1/2}{2} = -1/2 \notin \mathbb{Z}$; and $v_3(\operatorname{den} \binom{1/3}{n}) = (3n - s_3(n))/2 < 2n$, so $9^n \binom{1/3}{n} \in \mathbb{Z}$ for all $n \ge 0$, while $3^3 \binom{1/3}{3} = 5/3 \notin \mathbb{Z}$ (in fact $9$ is minimal since any $A$ with $v_3(A) < 2$ fails for large $n$).
  - **E3:** Integer diagonals of $P/Q$ ($Q(0) = 1$) lie in $\mathbb{Z}[[t]]$ and are D-finite (Lipshitz 1988); Straub's 4-variable Apéry diagonal $[(x_1 x_2 x_3 x_4)^n] \frac{1}{(1-x_1-x_2)(1-x_3-x_4) - x_1x_2x_3x_4} = A_n$ has radius $(\sqrt{2}-1)^4 \approx 1/33.97$ and is exact.
  - **E4 (Mahler contrast):** Bézivin (1994) / Adamczewski–Dreyfus–Hardouin (2021) cited accurately. Re-verified the natural-boundary proof for $T(z) = \prod_{j \ge 0}(1 - z^{2^j})$: at a primitive $2^k$-th root of unity $\zeta$, $T(r\zeta) = \prod_{j < k}(1 - (r\zeta)^{2^j}) \cdot T(r^{2^k})$ has bounded prefactor and $0 < T(r^{2^k}) \le 1 - r^{2^k} \to 0$, so radial limits vanish on a dense subset of $|z| = 1$, blocking analytic continuation across any open arc.
- **Theorem A4.3 (Insertion-ratio barrier), Proposition A4.4, Corollary A4.5, Theorem A4.6:**
  - Re-derived A4.3 from scratch: $0 < |x - P_n/Q_n| \to 0$ forces $Q_n \to \infty$ (finitely many rationals of bounded denominator are discrete); if $\lambda > c\mu(x)$ then picking $\mu(x) < \mu'$, $c\mu' < \lambda' < \lambda$, and $(1-\varepsilon)\lambda' > (c+\varepsilon)\mu'$ produces infinitely many reduced $P_n/Q_n$ with $|x - P_n/Q_n| < Q_n^{-\mu'}$, contradicting $\mu(x)$ (and contradicting $|x - P_n/Q_n| \ge 1/(q_0 Q_n)$ for rational $x = p_0/q_0$).
  - Necessity counterexamples A4.4(i) ($x = 1/3$, zero error) and A4.4(ii) ($x = \sqrt{2}$, $m_n = 4^n$, $P_n/Q_n = \lfloor 2^{m_{n+1}}\sqrt{2} \rfloor / 2^{m_{n+1}}$ forcing $Q_n^2 > 2^{4 m_n}/3$, violating (H1) for all $c < 2$) are completely rigorous.
  - Corollary A4.5: All published $\mu$-bounds are accurately cited ($\ln 2 \le 3.57455391$ excludes $\ge 4$ and explicitly does **not** exclude ratio $3$; $\pi \le 7.103205334$ excludes $\ge 8$; $\zeta(3) \le 5.513891$ excludes $\ge 6$; $\pi^2 \le 5.095412$ excludes $\ge 6$; $e: \mu = 2$ excludes $> 2$).
  - Theorem A4.6 (Ridout version): For algebraic irrational $x$ and finite prime set $S$, Ridout (1957) gives finitely many $S$-unit denominator solutions to $|x - p/q| < q^{-1-\varepsilon}$; replacing $\mu(x)$ by $1$ in A4.3 excludes every insertion ratio $> c$ (in particular $> 1$ for $c = 1$). Completely watertight.
- **Theorem A4.9 (Interference index) & Theorem A4.10:**
  - Re-derived $\iota_\infty(b; p, q) = \gcd(\operatorname{ord}_p b, \operatorname{ord}_q b) \cdot p^{v_p(\operatorname{ord}_q b)} \cdot q^{v_q(\operatorname{ord}_p b)}$ prime by prime using LTE for odd $p \neq q$ not dividing $b$ and $p \nmid \operatorname{ord}_p(b)$; threshold $e \ge \kappa_p + v_p(\operatorname{ord}_q b)$, $f \ge \kappa_q + v_q(\operatorname{ord}_p b)$ is sharp and exact.
  - Verified all six stabilized values: $(2; 3, 5) \to 2$ (at every depth $e, f \ge 1$), $(2; 5, 7) \to 1$, $(2; 3, 7) \to 3$, $(2; 3, 11) \to 2$, $(10; 3, 7) \to 3$, $(3; 5, 7) \to 2$.
  - Framed cleanly as an exact structural invariant, explicitly disclaiming any discrepancy theorem (*"It is not a discrepancy theorem, and no effect of $\iota$ on $D^+$ is claimed (Open)."*).

### 4.2 Findings in A4
- **Major-1(B) (§5.1 line 303):** The organizing summary claims D-finite families representing an irrational *"must use denominators that are not globally bounded (regime R4) or coefficients of exponential size (explosive carries)."* Counterexample: $\sqrt{2} = \sum_{n \ge 0} \frac{\binom{2n}{n}}{4^n} 2^{-n}$ comes from the algebraic (D-finite) globally bounded series $(1 - w)^{-1/2}$ ($A = 4, B = 1$) at $w = 1/2$, yet its coefficients satisfy $|a_n| = \binom{2n}{n}/4^n \sim 1/\sqrt{\pi n} \to 0$. The dichotomy is between non-globally-bounded denominators and exponential growth of the **rescaled integer coefficients** $B A^n a_n$ (equivalently $\rho < A$).
- **Major-3 (Definition A4.7, lines 358–364):**
  - Composite-$b$ denominator typo (`b^{e_N} Q_N` instead of $b$-smooth $d_{b,N} Q_N$).
  - **R5 counterexample:** Because $\mathcal{S}$ is defined as primes dividing $Q_N$ for **infinitely many $N$**, a bounded gauge $\delta_{2k} = 1/p_k$, $\delta_{2k+1} = 0$ over distinct odd primes $p_k$ (in base $2$) makes each $p_k$ divide $Q_N$ only at $N = 2k - 1$, giving $\mathcal{S} = \mathcal{P} = \emptyset$ (R5), yet **no fixed integer** makes all coefficients integers—contradicting line 360 (*"after multiplication by a fixed integer all coefficients are integers"*).
  - **Edge case $p = 2$ in A4.7 vs A4.9:** When $b$ is odd, $p = 2$ can be an axis in $\mathcal{P}$, whereas Theorem A4.9 restricts to odd primes $p \neq q$ (since the LTE formula $o_1 = \operatorname{ord}_p(b) p^{\max(0, e - \kappa_p)}$ fails at $p = 2$ for $b \equiv 3 \pmod 4$, though $\lim_{e,f \to \infty} \gcd(\operatorname{ord}_{2^e} b, \operatorname{ord}_{q^f} b) = 2^{v_2(\operatorname{ord}_q b)}$ still exists).
- **Minor-2 (Corollary A4.5, line 336):** Explicitly include $m_n \to \infty$ as a hypothesis (matching Theorem A4.3).

---

## 5. Protocol 5: Deep Adversarial Audit of A5 (Rational $K_b$, OP-12 Subproducts, Sturmian Dimension, Sign Change $Y_b$, Weighted Degree)

Every theorem and lemma in Section 6 (A5.1–A5.9) was re-derived independently from scratch and stress-tested across boundary cases:

1. **Lemma A5.1 (Rational kernel lemma):**
   - Factor $d = d_b d'$ with $d_b$ $b$-smooth and $\gcd(d', b) = 1$; eventual period is $L = \operatorname{ord}_{d'}(b)$ with $L$ distinct orbit points and uniform count error $\le (L + n_0)/N$.
   - $L = 1 \iff d' \mid (b - 1) \iff (b - 1) b^k x \in \mathbb{Z}$ for some $k \ge 0$, yielding $D_\infty = 1$.
   - For $L \ge 2$, every gap in $[0, 1)$ is strictly $< 1$ and $y_L - y_1 > 0$, so $D_\infty \le \max(1 - (y_L - y_1), g, 1 - 1/L) < 1$. **100% airtight.**
2. **Theorem A5.2 (Exact discrepancy of $R_s = b^s/(b^s - 1)$):**
   - Orbit $\{b^j / M\}_{0 \le j < s}$ ($M = b^s - 1$) is strictly increasing in $(0, 1)$ with $D_{ks} = D_\infty$ and $|D_N - D_\infty| \le s/N$.
   - In Kuipers–Niederreiter, $g(i) = i/s - b^{i-1}/M$ has strictly negative second difference, so its minimum lies at an endpoint; since $(b^{s-1} - 1)/M < 1/b \le 1/2 \le 1 - 1/s$ for $b, s \ge 2$, $g(1) < g(s)$, yielding the exact formula
     $$D_\infty(R_s; b) = \max_{0 \le j \le s-1}\Bigl(\frac{j+1}{s} - \frac{b^j - 1}{b^s - 1}\Bigr) < 1.$$
   - Independently computed base-2 values for $s = 2, 3, 4, 5$: $\mathbf{2/3,\; 4/7,\; 11/20,\; 89/155}$ (confirming non-monotonicity: $0.667 > 0.571 > 0.550 < 0.574$).
   - Independently verified the asymptotic bracket $\ell - \ell' - 2 \le s(1 - D_\infty) \le \ell + 2$ (upper bound when $\ell + 2 \le s$) both algebraically (all $b \ge 2, s \ge 2$, checking $\ell \in \{0, 1, 2, 3, 4, 5\}$ cases explicitly) and numerically for $2 \le b < 20$, $2 \le s < 100$. (Note: $1 - D_\infty = (\log_b s + O_b(1))/s$ also holds via minimizing $k + s b^{-1-k}$, which is why `EA-36`'s `+ O(1)` is mathematically true though slightly stronger than A5.2's stated proof.) **100% airtight.**
3. **Lemma A5.3 (Sparse-digit gap lemma) & Counting claim:**
   - Verified $b^{-g_n} \le y_n \le \frac{4}{3} b^{-g_n} \le 2/3$ for $b, s \ge 2$, and verified all 6 subcases of the interval bound in (i)–(ii).
   - Verified both lower and upper bounds of the Counting claim for all $s \le t \le N$, including the edge case $s 2^i > N$ (where $Y < 1$ makes $2^{-\beta-\alpha} Y^\alpha - 1 < 0$, so the lower bound still holds trivially) and $u = 0$ in the upper bound. **100% airtight.**
4. **Theorem A5.4 ($r$-factor OP-12 subproducts):**
   - Verified $0/1$ coefficients via binary uniqueness, exact count $2^{kL}$ at $Y = 2^{rL}$, strict inequality $2^{-k-1} Y^{k/r} < \#(A_T \cap [0, Y)) < 2^{k+1} Y^{k/r}$ for all $Y \ge 2$, transcendence via Ridout (any missing residue class $j_0 \notin T$ creates gaps of ratio $> 2$ after $m_L < 2^{rL+j_0}$), exact deficit order $(\log N/N)^{1 - k/r}$ for $s \ge 2$ (checking $t = \lceil (1-\alpha)\log_b N \rceil$ and $t = \lfloor (1-\alpha)(\log_b N - \log_b \log_b N) \rfloor$, where $t/N = o((\log N)^{1-\alpha} N^{\alpha-1})$ since $\alpha > 0$), and full product $R_s \notin K_b$ for $s \ge 2$ (and $b/(b-1) \in K_b$ for $s = 1$). **100% airtight.**
5. **Theorem A5.5 (Sturmian prescribed real support dimension):**
   - Verified $\Pi_1 \sqcup \Pi_2 = \mathbb{N}$, exact count $\#(A_1 \cap [0, 2^R)) = 2^{\lfloor R\alpha \rfloor}$, balance $\beta = 1$ ($\lfloor (a+R)\alpha \rfloor - \lfloor a\alpha \rfloor \in \{\lfloor R\alpha \rfloor, \lfloor R\alpha \rfloor + 1\}$), exact deficit exponents $1 - \alpha$ and $\alpha$ for every real $\alpha \in (0, 1)$, computability when $\beta$ is computable, and exact integer-square-root formulas for golden and silver ratios in `sturmian_classes`. **100% airtight.**
6. **Lemma A5.6 (Two-cluster lemma) & Theorem A5.7 (Sign-flip separation and $Y_b$ bounds):**
   - Independently re-derived all 6 cases of Lemma A5.6: $D_N \le \max(1 - \min(\eta, \gamma), \beta_2 - \alpha_1)$.
   - Verified rotation invariance $D_N(Y_b; b) = D_N(w; b)$ via $w = Y_b + b/(b-1)$ having base-$b$ digits $d_m \in \{0, 2\}$ for $b \ge 3$ and $b^{n+1}/(b-1) \equiv 1/(b-1) \pmod 1$.
   - Verified every cube-free digit bound ($\neq 000, \neq 222$): $\alpha_1 = 2/b^3$, $\beta_1 = 2/b^2 + 2/b^3 + 2/(b^4(b-1))$, $\alpha_2 = 2/b$, $\beta_2 = 2/b + 2/b^2 + 2/(b^3(b-1))$, and digit-pair balance $\lfloor (N-1)/2 \rfloor \ge N/2 - 1$ for all $N \ge 1$ (even at $N = 1$, $\eta = -1/2$ makes the bound $3/2 \ge D_1$).
   - Verified exact $b = 3$ arithmetic: $\alpha_1 = 2/27$, $\beta_1 = 25/81$, $\alpha_2 = 54/81$, $\beta_2 = 25/27$, $\gamma_3 = 29/81$, $1 - \gamma_3 = 52/81$, $\beta_2 - \alpha_1 = \mathbf{23/27} = 69/81 \approx 0.8519$, sharply beating `GF-32`'s $1 - 4/(15 \cdot 3^2) = 131/135 \approx 0.9704$.
   - Independently proved algebraically that A5.7 sharpens `GF-32`'s $1 - 4/(15 b^2)$ for **every** $b \ge 3$ (for $b \ge 4$, $\gamma_b > 2/b - 3/b^2 \ge 5/b^2 > 4/(15 b^2)$ and $\beta_2 - \alpha_1 < 61/96 < 1 - 4/(15 \cdot 16)$), improving the deficit order from $\Theta(1/b^2)$ to $\Theta(1/b)$! **100% airtight.**
7. **Theorem A5.8 (Weighted-degree threshold) & Proposition A5.9 (Density non-monotonicity):**
   - Verified (a)–(c) in full, including the base-$2^r$ column-image bound $|D_e|^J$ with $|D_e| \le \prod (e_i + 1) \le (3/4) 2^r$ for $|e| = r$, $e \neq (1, \dots, 1)$ (nonnegativity forces $v_j = 0$ for $j \ge J$, and carries only reduce image cardinality). Verified $F_0^3$ mass $8^L$ and full support below $4^L$.
   - **Constructive Minor-3 finding on Theorem A5.8(d) & §10 #2:** `R_s F_0` is listed as `Open`, yet is completely settled for all $s \ge 2$ using Lemma A5.6 and `GF-01`: **$R_s F_0 \in K_b \iff (b, s) = (3, 2)$!** Specifically:
     - At $(b, s) = (3, 2)$, $(3^2 + 1)(3^8 + 1)(3^{32} + 1) \equiv 0 \pmod 8$, so $F_0/8$ is a sparse integer-coefficient base-$3$ series on support $O(X^{1/2})$, whence $R_2 F_0 = F_0 + F_0/8 \in K_3$ by `GF-01` (demonstrating both $K_b$ and $\notin K_b$ at weighted degree $w(e) = 3/2 > 1$).
     - For $(b, s) \neq (3, 2)$ ($s \ge 2$), on the density-$2/3$ zero gap $n \in [s(4^L-1)/3, s 4^L - K]$ of $F_0$, $\{b^n F_0/(b^s - 1)\}$ tracks $\{2^L b^{n - s m_L}/(b^s - 1)\}$ (verified for $b = 2, 3, 4, 7$), which either has period $\ge 2$ within each gap (when $(b^s - 1)_{\text{odd}} \nmid (b - 1)$, e.g. $\{1/3, 2/3\}$ for $b = 2, s = 2$) or alternates between distinct constants across consecutive gaps $L, L+1$ (when $s = 2$, $b = 2^m - 1$, $m \ge 3$), giving $D^-(R_s F_0; b) < 1$ via Lemma A5.6, hence $R_s F_0 \notin K_b$.

---

## 6. Protocol 6: Evidence Labels, Lean Blueprint (Track H4 Priority #6) & Benchmark Discipline

- **Evidence labels:** In `notes/phase27/expansion-atlas-and-equivalence.md`, every section and table entry carries a valid evidence label (`Paper proof`, `Finite certificate`, `External input`, `Conditional`, `Open`, or registry labels), nothing in Track A is falsely marked `Kernel-verified`, finite orbit computations are strictly separated from asymptotic claims, and the review policy explicitly states *"Cross-model review is not independent human peer review."* The **one evidence-label violation** is `EA-40` in `docs/atlas/expansions.toml` (**Major-2**, `evidence_level = "Paper proof"` for `target = "ln 2"`).
- **Lean Blueprint Check (Track H4 Priority #6):**
  - *Carry gauge equivalence (Theorems A3.3–A3.4, A3.5(a)):* The mathematical statement is **completely crisp and Lean-ready** with zero external inputs (finite ring telescoping $\sum_{n=0}^N (b\delta_n - \delta_{n+1}) b^{N-n} = -\delta_{N+1}$ for $\delta_0 = 0$, explicit inverse $\delta_{N+1} = \sum_{n=0}^N (a_n - a'_n) b^{N-n}$, equivalence $F'(1/b) = F(1/b) \iff \delta_{N+1} b^{-N} \to 0$, and `PowerSeries` identity $F' - F = (1 - b X)\Delta$). **Warning for H4:** Do not formalize Theorem A3.6(b)–(c) until repaired from $\pi_p(\tau_N)$ to $\pi_p(b^N X_N)$ (Critical-1).
  - *OP-12 subproduct identity (Theorem A5.4(a)–(b)):* The finite polynomial identity $\prod_{i \in T} \prod_{j < J,\, j \equiv i \pmod r} (1 + X^{2^j}) = \sum_{m \in A_T \cap [0, 2^J)} X^m$, the full geometric product $\prod_{i < r} F_i = b^s/(b^s - 1)$ at $z = b^{-s}$, and the support bounds of A5.4(b) are **completely crisp and Lean-ready** with zero external inputs.
  - Note (Minor-4): The note currently lacks an explicit Lean Blueprint subsection naming Track H4 Priority #6, though the mathematical specs in A3.3–A3.4 and A5.4(a)–(b) translate directly.
- **Benchmark discipline (`BC-01` … `BC-50`):** Independently verified `docs/benchmarks/classical-constants.toml` contains the exact 50-constant roster `BC-01` … `BC-50` (`status_as_of = "Phase 26"`) and `git diff docs/benchmarks/` contains zero changes attributable to Track A (only 4 pre-existing wording lines from Phase 26 `GF-50`/`GF-55` audits, with zero status promotions).

---

## 7. Complete Prioritized Repair List

### Critical (Must fix before acceptance)
1. **CRITICAL-1 (`notes/phase27/expansion-atlas-and-equivalence.md:26, 260-264`, `scripts/phase27_expansion_atlas.py:1386-1427`):** Repair Theorem A3.6(b)–(c) to use rational prefixes $\pi_p(X_N)$ and $\pi_p(b^N X_N)$ (with pole-removal gauge $\delta_{N+1} = +\pi_p(b^N X_N)$) instead of $\pi_p(\tau_N)$, which is undefined for irrational $x$; restrict tail $\pi_p(\tau_N)$ remarks explicitly to rational $x$, and update `gauge_rational_tests()` accordingly.
2. **CRITICAL-2 (`docs/atlas/expansions.toml:178-198`, `notes/phase27/expansion-atlas-and-equivalence.md:128, 150`):** Repair `EA-08` (Ramanujan's $1/\pi$ series): $(4k)!/(k!)^4 \in \mathbb{Z}$ cancels $(k!)^4$ completely; the generating function is globally bounded ($\in \mathbb{Z}[[z]]$, $\rho = 1/256 < 1$), and term denominators involve only $\{2, 3, 11\}$ (`R3_interfering_axes` in base 2 with $\iota = 2$, not `R4_dense_all_prime`). Update Note §3.3 accordingly.
3. **CRITICAL-3 (`docs/atlas/expansions.toml:690-710`, `notes/phase27/expansion-atlas-and-equivalence.md:178`):** Repair `EA-30` (Shallit Kempner CF) and Note §3.10: remove the false claims that the convergents at fold points equal $S_K$ with denominators $u^{2^K}$ (`R5_integer_only`) and that folding is a "prefix equivalence at fold points". Choose one consistent scheme (either the infinite simple CF of $S$ with `value:EA-24`, `linear` schedule, and non-$u$-power denominators, or the fold sequence $(S_K)$ with symmetric `prefix:EA-24`).

### Major (Must fix before acceptance)
4. **MAJOR-1 (`notes/phase27/expansion-atlas-and-equivalence.md:109, 114, 303`):** Close the proof gap in Theorem A1.6 (P2) by either stating bounded denominators ($A = 1$) or adding E1's $\rho \ge A$ hypothesis; fix §5.1 line 303 ("coefficients of exponential size" $\to$ "rescaled integer coefficients $B A^n a_n$ of exponential size, i.e., $\rho < A$").
5. **MAJOR-2 (`docs/atlas/expansions.toml:938`):** Change `EA-40`'s `evidence_level` from `"Paper proof"` to `"Open"` to comply with `SCHEMA.md` line 51 for `target = "ln 2"` / `BC-09`.
6. **MAJOR-3 (`notes/phase27/expansion-atlas-and-equivalence.md:64, 89, 95, 105, 110, 307, 358-364`):** Fix composite-$b$ prefix denominators ($d_{b,N} Q_N$, not $b^{e_N} Q_N$) in §2.1 & A4.7; resolve the R5 transient-prime counterexample in Definition A4.7 (define R5 via bounded total $b$-coprime denominator $\sup_N Q_N < \infty$ or union over all $N$); disambiguate `Q_N` (radix-coprime part vs full reduced denominator); and clarify $p = 2$ in A4.7 vs A4.9.
7. **MAJOR-4 (`docs/atlas/expansions.toml:303-305, 326, 654, 676, 723-725`):** Fix `EA-14` (`5.09n` binary digits, not `2.54n`), `EA-28` (`(4k/e)^k`, not `(2k/e)^{2k}`, and align `insertion_schedule` of `EA-28`/`EA-29` with `EA-02`), `EA-31` (approximant denominator divides $2 \operatorname{lcm}(1, \dots, n)^3 A_n$, not $\operatorname{lcm}(1, \dots, n)^3$, and align `coefficient_type`), and `EA-13` (`rational_bounded_denominator` vs `R4_dense_all_prime`).

### Minor (Recommended polish)
8. **MINOR-1 (`docs/atlas/expansions.toml`):** Clarify `EA-06` (termwise vs prefix even depth, plus $p = 3$), `EA-07` (prefix lcm vs single $n^3 C(2n,n)$ at $n = 4$), `EA-27` (constants $\phi/5$ and $\sqrt{5}/\phi^2$), `EA-36` ($O(\log\log s)$ from A5.2 vs true $O(1)$), `EA-40` ($n \ge 1$ / $a'_0 = d_0 - 1/L_1$ and symmetric equivalence link with `EA-14`), and note `EA-34` conservative evidence label and `EA-25`/`EA-26`/`EA-38` `BF-27` scope.
9. **MINOR-2 (`notes/phase27/expansion-atlas-and-equivalence.md`):** Tighten minor hypotheses/wording in Prop A1.4(c, e, f), Theorem A1.5 (cite A3.5(a)), Theorem A1.6 (`P1`/`P2` numbering), Def A3.1(i)/(iv) shift alignment, Cor A4.5 ($m_n \to \infty$), A5.2 forward second difference notation, and A5.8 ($e \neq 0$).
10. **MINOR-3 (`notes/phase27/expansion-atlas-and-equivalence.md:504, 565`):** Optional strengthening: `R_s F_0` is not open—by `GF-01` and Lemma A5.6, $R_s F_0 \in K_b \iff (b, s) = (3, 2)$ for $s \ge 2$.
11. **MINOR-4 (`scripts/phase27_expansion_atlas.py`, Lean Blueprint H4 Priority #6):** Strengthen `validate_atlas()` to enforce target-clique completeness on `equivalence_class` and cross-check `evidence_level` against `BC-*` open statuses; replace `time.time()` with `time.monotonic_ns()` for complete zero-float hygiene; optionally add an explicit Track H4 Priority #6 Lean blueprint block referencing Theorems A3.3–A3.4 and A5.4(a)–(b).

---

## Post-Repair Verification

- **Verification date:** 2026-11-28
- **Reviewer:** Independent cross-provider adversarial reviewer (Gemini 4 Neon)
- **Review disclaimer:** **Cross-model review is not independent human peer review.** Every verification below is an independent mechanical or mathematical audit; priority claims and literature attributions remain provisional pending human specialist review.
- **Post-Repair Verdict:** **`ACCEPT`** (**0 Critical**, **0 Major**, **0 Minor** remaining)

### 1. Direct Windows Execution, AST Float Audit & Verbatim Count Match

Executed directly on Windows (no WSL):
```powershell
python -B scripts/phase27_expansion_atlas.py
```
- **Exit code:** `0`
- **Wall-clock runtime:** `5.079 s` (note §7 states "about five seconds")
- **Independent Python `ast` audit (`28,635` AST nodes):**
  - Float/complex literals: `0`; `float()`/`complex()` calls: `0`.
  - True divisions (`/`): exclusively `Fr(a) / Fr(b)` inside `fdiv` (line 100) and `pathlib.Path` joins (`ROOT / ...`, `bdir / ...`).
  - Exponents (`**` and `pow`): all 345 `**` operations use non-negative integer exponents; the only `pow` calls (lines 1582, 1736) are 3-argument modular inverses returning exact `int`.
  - `math` imports: strictly `{comb, factorial, gcd, isqrt}`.
  - Clock calls: exclusively `time.monotonic_ns()` (lines 2531, 2567) — zero floats occur anywhere in the source or run.
- **Verbatim section-by-section count comparison** against `notes/phase27/expansion-atlas-and-equivalence.md` §7 (lines 536–544):

| Section | Script `[exact]` | Note `[exact]` | Script `[encl]` | Note `[encl]` | Match? |
| --- | ---: | ---: | ---: | ---: | --- |
| 0. AST audit | `1` | `1` | `0` | `0` | Exact |
| 1. Atlas validation | `2,982` | `2,982` | `0` | `0` | Exact |
| 2. Record certificates | `569,971` | `569,971` | `606` | `606` | Exact |
| 3. A3 equivalence & carry gauges | `103,817` | `103,817` | `1` | `1` | Exact |
| 4. A4 structural impossibility | `3,737` | `3,737` | `18` | `18` | Exact |
| 5. A5 engineered separations | `33,214` | `33,214` | `65,436` | `65,436` | Exact |
| **TOTAL** | **`713,722`** | **`713,722`** | **`66,061`** | **`66,061`** | **Exact** |

Total certified checks: `713,722 [exact] + 66,061 [encl] = 779,783`, matching §7 verbatim.

### 2. Resolution Audit of All 11 Prior Findings

| ID | Finding | Post-Repair Verification | Status |
| --- | --- | --- | --- |
| **CRITICAL-1** | `Theorem A3.6(b)–(c)` undefined $\pi_p(\tau_N)$ for irrational $x$ | Rewritten strictly in terms of rational prefixes $\pi_p(b^N X_N)$ and $\pi_p(X_N)$ with universal bounded removal gauge $\delta_{N+1} = +\pi_p(b^N X_N)$ giving $b^N X'_N, a'_N \in \mathbb{Z}_{(p)}$ for all real $x$ (including $p \mid b$ via $a'_N = b^N X'_N - b \cdot b^{N-1} X'_{N-1}$). Explicit *Tails* remark restricts $\pi_p(\tau_N)$ to rational $x$. `gauge_prefix_irrational_tests()` certifies 23 runs over 12 non-terminating irrational representations (including radix primes $p = 2, 3$ in base $6$, divergence of tail-truncation $p$-depths at $M = p^k$, and enclosure of 3-removed $\ln 2$ against `ref("ln2")`). | **Resolved** |
| **CRITICAL-2** | `EA-08` (Ramanujan $1/\pi$) & Note §3.3 false R4 / non-globally-bounded claim | Fixed to `R3_interfering_axes`, multinomial $(4k)!/(k!)^4 = \binom{4k}{k}\binom{3k}{k}\binom{2k}{k} \in \mathbb{Z}$, globally bounded $\mathbb{Z}[[z]]$ series ($A = B = 1$, radius $1/256$), denominator support $\{2, 3, 11\}$, base-2 axes $3, 11$ sharing every shell $k \ge 1$ with Legendre depths $8k - c_k, 4k - c'_k$ and $\iota_\infty(2; 3, 11) = 2$. Consistent across `expansions.toml`, Note §3/§3.3/§5.1/A4.8(c)/§11, and `ck_pi_ramanujan()` ($k \le 300$ integrality/ratio, $k \le 60$ support and Legendre depths). | **Resolved** |
| **CRITICAL-3** | `EA-30` (Shallit Kempner CF) & Note §3.10 false convergent / R5 claim | Consistently framed as the infinite simple CF of $S = \sum 2^{-2^k}$ (`R4_dense_all_prime`, `linear` schedule, `value:EA-24`). Proves $S - S_K > 1/q_K^2$ excludes every fold prefix $S_K$ from the convergents; gives odd convergent denominators `1, 1, 5, 11, 49, 207, 1291, ...`; establishes infinite prime support via Shallit 1979 + Mahler 1933 $S$-unit theorem (verified sound since $\gcd(q_{m-2}, q_m) \le B$ forces infinitely many distinct unit pairs). Certified in `ck_kempner_folding()` (512 partial quotients from exact enclosure, all odd denominators, 0 fold collisions, 32 odd primes $< 10^4$ in $q_0, \dots, q_{39}$). | **Resolved** |
| **MAJOR-1** | `Theorem A1.6` P2 proof gap & Note §5.1 line 303 dichotomy | Renumbered `P1`–`P4` with `P1` split into `(i)` integer and `(ii)` globally bounded rational cases (explicitly stating exponential growth of rescaled integers $B A^n a_n$, $\rho < A$, and marking the subexponential-numerator globally-bounded question open in P1(ii) and §10 #7). Note §5.1 corrected with $\sqrt{2} = \sum (C(2n,n) 4^{-n}) 2^{-n}$ ($a_n \to 0$, $A = 4, \rho = 1$) and EA-08; certified in `a4_dfinite()`. | **Resolved** |
| **MAJOR-2** | `EA-40` `evidence_level` policy violation | `EA-40` updated to `evidence_level = "Open"` with clarified `distribution`. `SCHEMA.md` (lines 47, 51, 63, 66) and `validate_atlas()` (lines 681–702) now mechanically enforce complete target cliques (29 cliques), uniform `evidence_level` per target, and exact `Open` iff `BC-*` open agreement across all 34 `BC-` pointers. | **Resolved** |
| **MAJOR-3** | Composite-$b$ denominators, `Q_N` clash, R5 transient primes, $p = 2$ in A4.9 | §2.1 fixed to $\operatorname{den} X_N = d_{b,N} Q_N$ ($d_{b,N}$ $b$-smooth, base-6/10 example) and globally disambiguates $Q_N$ (radix-coprime part) from $\operatorname{den} X_N$ (full reduced denominator) across A1 and A4. Definition A4.7 defines $\mathcal{S} = \bigcup_N \{p \mid Q_N\}$ over all $N$ (with explicit transient-prime counterexample $\delta_{2k} = 1/p_k$), making R5 $\iff \sup_N Q_N < \infty$. Theorem A4.9(d) rigorously proves $\iota_\infty(b; 2, q) = 2^{v_2(\operatorname{ord}_q b)}$ for odd $b$, certified by 120 exact checks in `a4_interference()`. | **Resolved** |
| **MAJOR-4** | Factual errors in `EA-13`, `EA-14`, `EA-28`, `EA-29`, `EA-31` | `EA-13`: `rational_unbounded_denominator`, full Dalzell family, error $\le 4^{1-5n}$, infinite support via monic $q_n$ and primes $p = 8n - 1$ (Dirichlet 1837), certified in `ck_pi_dalzell()`. `EA-14`: corrected to $I_n/|c_n| \approx (3 - 2\sqrt{2})^{2n}$ ($\approx 5.09n$ binary digits, $c_n = P_n(3)$), certified for $5 \le n \le 20$. `EA-28`: corrected to $4^k k! \le q_{3k} \le 4^k (k+1)!$ ($(4k/e)^k k^{O(1)}$), `linear` schedule matching `EA-02`, infinite support via Mahler 1933, certified for $k \le 39$ and $p \le 400$. `EA-29`: aligned to `linear` schedule, certified $n! \le q_n \le 3n!$, R4 infinite support honestly marked Open (§3.10, §10 #8). `EA-31`: `rational_unbounded_denominator`, denominator dividing $2 \operatorname{lcm}(1,\dots,n)^3 A_n$ ($B_1/A_1 = 6/5$), infinite support via Casoratian $6/(n^3 A_n A_{n-1})$, certified for $n \le 40$ and $5 \le p \le 37$. | **Resolved** |
| **MINOR-1** | Precision slips in `EA-06`, `EA-07`, `EA-27`, `EA-34`, `EA-36`, `EA-40`, `EA-25`/`26`/`38` | All corrected and certified: `EA-06` ($p = 3$ cancellation, $k = \lfloor p/6 \rfloor$, odd prefix depth at $k = 8$), `EA-07` ($4^3 C(8,4)$ vs Kummer prefix depth $3$), `EA-27` (exact $\varphi/5$ and $\sqrt{5}/\varphi^2$ formulas), `EA-34` (conservative label explanation), `EA-36` (sharpened $\ell - 3/2$ bracket from A5.2), `EA-40` ($a'_0 = d_0 - 1/L_1$, symmetric `digit_oracle:EA-14`), and `BF-27` scope notes on `EA-25`, `EA-26`, `EA-38`. | **Resolved** |
| **MINOR-2** | Minor hypothesis/wording polish across A1, A3, A4, A5 | All applied: Prop A1.4(c, e, f), Theorem A1.5 (cites A3.5(a)), Theorem A1.6 (`P1`–`P4`), Def A3.1(i)/(iv) shift alignment, Cor A4.5 ($m_n \to \infty$), Theorem A5.2 forward second difference and sharpened $\ell - 3/2$ lower bound (independently verified for all $b, s \ge 2$), and Theorem A5.8 ($e \in \mathbb{N}^r \setminus \{0\}$). | **Resolved** |
| **MINOR-3** | New **Theorem A5.8(e)** ($R_s F_0 \in K_b \iff (b, s) = (3, 2)$ for $s \ge 2$) | Independently re-derived every step: $(3, 2)$ via $8 \mid (3^2+1)(3^8+1)(3^{32}+1)$ and `GF-01` (tiny harmless wording note: since $21 + 64 A_0 \subseteq A_0$, positions $42 + 2m$ carry combined integer coefficient $1 + N_3$, leaving the $O(X^{1/2})$ mass and `GF-01` conclusion completely intact); elementary $\Phi = (b^s - 1)/(b - 1)$ power-of-2 lemma; no-wrap-around check $\varepsilon = \frac{16}{9} b^{-(s+1)} < 1/(b^s - 1)$ valid for all $b, s \ge 2$ (since $(9b - 16)b^s + 16 > 0$); uniform $D_N < 1$ via Lemma A5.6 in both subcases ($\Phi$ not a power of 2 with $\eta \ge 1/(2s)$, and $s = 2, b = 2^k - 1, k \ge 3$ with consecutive gaps $G_L, G_{L+1}$ giving $\eta \ge 1/7$). Certified in `a5_Rs_F0()` with rigorous perturbation bound `4 / b^64` (2`pert` = `8 / b^64`). | **Resolved** |
| **MINOR-4** | `validate_atlas()` hardening, `time.monotonic_ns()`, Lean Blueprint H4 Priority #6 | All implemented: complete cliques & `BC-*` open/proved check in `validate_atlas()`, `time.monotonic_ns()` enforced by `ast_audit()`, and explicit §9.1 Lean blueprint covering A3.3–A3.5(a), prefix-form A3.6(b)–(c) (warning against withdrawn tail form), and A5.4(a)–(b). | **Resolved** |

### 3. Final Sign-Off

All 3 Critical, 4 Major, and 4 Minor findings from the initial adversarial review have been cleanly resolved with zero regressions, every new proof step (including Theorem A5.8(e), Theorem A5.2's sharpened lower bound, and Theorem A4.9(d)) is mathematically airtight, and the Windows zero-float verification suite passes with exit code `0` and verbatim count agreement (`713,722 [exact] + 66,061 [encl] = 779,783`). Phase 27 Track A is **ACCEPTED** (subject to the standing disclaimer that cross-model review is not independent human peer review).
