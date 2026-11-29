# Certified Ground-Truth Randomness Diagnostic Corpus

This benchmark document promotes the nine-category binary ground-truth corpus constructed in `GF-75` ([notes/phase28/applications-and-demonstrations.md](../../notes/phase28/applications-and-demonstrations.md#g2-ground-truth-corpus-and-diagnostic-failures)) into a standing repository resource for calibrating and stress-testing statistical randomness and discrepancy diagnostics.

> **Calibration principle (Null hypothesis vs. asymptotic property):** A finite statistical test (chi-square, block entropy, finite star discrepancy, fixed-rank Gram determinant) evaluates agreement between an **observed finite prefix** and a chosen **finite reference model** (such as i.i.d. fair bits). It does **not** decide an **asymptotic property** of an infinite expansion (normality, simple normality, disjunctivity, or limiting discrepancy). Every sequence below has a **proved** asymptotic classification (independent of finite measurements), allowing finite tests to be audited against mathematical ground truth. **Cross-model review is not independent human peer review.**

---

## 1. The Nine Ground-Truth Categories (Base 2)

Categories reflect proved asymptotic properties of infinite binary expansions and can overlap (for example, a sequence can be disjunctive yet nonnormal, or simply normal yet periodic).

| # | Category | Representative Sequence(s) | Proved Asymptotic Classification | Evidence & Source |
| --- | --- | --- | --- | --- |
| 1 | **Fully normal** | Binary Stoneham $\alpha(2, 3)$; binary Champernowne $C_2$ | Normal in base 2 ($D_N \to 0$); effective rate for $\alpha(2, 3)$ | `Kernel-verified` (`ST-11`) & `Lean-supported paper proof` (`ST-28`) for $\alpha(2, 3)$; `External input` (Champernowne 1933 / Copeland–Erdős 1946) for $C_2$ |
| 2 | **Simply normal, nonnormal** | Periodic $1/3 = (01)^\infty$; repeated order-8 binary de Bruijn cycle (`deBruijn-repeat`) | Digit frequencies $= 1/2$, yet periodic and nonnormal ($D_N \not\to 0$; order-8 cycle has uniform words through length 8) | `Paper proof` / elementary periodic controls (`GF-23`, `GF-49`) |
| 3 | **Disjunctive, nonnormal** | Erdős–Borwein $E(8) = \sum_{m \ge 1} 1/(8^m - 1)$ | Contains every finite binary word, yet nonnormal ($D^- > 0$, not simply normal) | `Kernel-verified` (`GF-57` `erdosBorweinPow_disjunctive_nonnormal`, `GF-36`) |
| 4 | **Maximal limiting discrepancy ($K_2$)** | `planted-K` (416-bit pseudorandom prefix + sparse cubic series $\sum_{k \ge 1} 2^{-2k^3}$) | $D_N \to 1$ (in $K_2$); finite prefix alters empirical mass by $O(1/N)$ only | `Kernel-verified` tail (`SY-02` at $s = 0$) + finite prefix invariance |
| 5 | **Strictly intermediate discrepancy** | Signed Lambert $E_+(2^{17}) = \sum_{m \ge 1} 1/(2^{17m} + 1)$ | $0 < D^- \le D^+ < 1$ and $E_+(2^{17}) \notin K_2$ ($1 - D^+ \ge 3.8 \times 10^{-5}$) | `Paper proof` + `External input` (2-D Selberg sieve) + `Finite certificate` (`GF-65`; tightened to $k_0 = 16$ in `GF-69`) |
| 6 | **Oscillating discrepancy** | `planted-osc` (same 416-bit prefix + alternating active/retired `SY-03` §B4 cubic schedule) | $D^- = 0$ and $D^+ = 1$ simultaneously (different subsequences approach uniform and Dirac laws) | `Paper proof` (`SY-03` §B4) |
| 7 | **Prescribed reciprocal discrepancy** | `GF45(1/2)` ($v = 1/u$ with irrational $u \in M_2$ from `GF-45` Thm E1, seed order-5 de Bruijn) | $D_N(v; 2) \to 1/2$ along all prefix lengths | `Paper proof` (`GF-45` Thm E1; certified initial cylinder radius $\le 4 \cdot 2^{-2048}$) |
| 8 | **Persistent infinite-support singular law** | Mahler's $Y_{2,2} = \prod_{j \ge 0} (1 - 2^{-2^j})$ (complemented Thue–Morse fractional digits) | Unique atomless, infinite-support singular limit measure (simply normal, nonnormal, zero entropy) | `Paper proof` (`GF-32`, `GF-64` Thm G2.2) |
| 9 | **Positive uniform component** | `mixture(2/5)` (`SY-03` balanced cubic schedule retiring $2/5$ of insertions) | Unique circle limit $(3/5)\lambda + (2/5)\delta_0$, minimal uniform weight $a_* = 3/5$, $D_N \to 2/5$ | `Paper proof` (`SY-03`, `GF-49`, `GF-64`) |

---

## 2. Documented Failure Modes of Finite Randomness Diagnostics

Running the standard finite diagnostic protocol (`scripts/phase28_applications_demo.py`) at cutoffs $N \in \{128, 384, 1024\}$ — measuring overlapping $L_1$–$L_4$ word counts, plug-in block entropy, aligned disjoint-block Pearson $\chi^2$ upper-tail $p$-values under the i.i.d. fair-bit null model, 32-bit grid star discrepancy $D^*_{\mathrm{grid}}$, rank-4 Toeplitz Gram root $(\det G_{N,4}(1))^{1/4}$, canonical NAF weight, and half-prefix carry counts — exposes two concrete calibration hazards:

### A. Concrete False Positives (Nonnormal / Extreme Sequences Passing Finite Tests)
- **Planted asymptotic switches (`planted-K` and `planted-osc` at $N = 384$):** Both sequences share the 416-bit pseudorandom prefix (`random.Random(2802).getrandbits(416)`). At $N = 384$, **both** pass all four block tests with nominal $p$-values `0.918707`, `0.909647`, `0.989730`, `0.679029`, grid star discrepancy `0.024113`, and `Gram4 = 0.998749` — despite having diametrically opposed asymptotic limits ($D_N \to 1$ vs. $D^- = 0, D^+ = 1$). By $N = 1024$, both collapse (`D*grid = 0.556641` and `0.452148`, $p < 10^{-6}$).
- **Periodic higher-order traps (`periodic` $1/3$ and `deBruijn-repeat`):** $1/3$ scores $p = 1.000000$ on $L_1$ at every even $N$ while failing immediately at $L_2$. `deBruijn-repeat` (order 8) attains near-maximal overlapping entropy (`3.9999+` at $N = 1024$), `D*grid = 0.003899`, and `Gram4 = 0.999987` — yet is strictly periodic!
- **Fixed-rank Toeplitz positivity traps (`GF-49`, `GF-64`):** A large finite value of $(\det G_{N,r}(1))^{1/r}$ does **not** certify $a_* > 0$: `GF-64` proves that rational $x = 1/3^K$ satisfies $G_{P, r}(1) = I_r$ and $\det G_{P, r}(1) = 1$ identically for all $1 \le r \le 3^{K-1}$, and `GF45(1/2)` maintains `Gram4 = 0.999294` across $N = 128, 384, 1024$ despite asymptotic discrepancy $1/2$.

### B. Concrete False Negatives (Proved Normal Sequences Failing Finite Tests)
- **Binary Champernowne (`Champernowne`):** Proved normal in base 2, yet at $N = 128$ it has 49 zeroes and 79 ones ($L_1$ $p = 0.008010$, $L_2$ $p = 0.024699$), and at $N = 1024$ it still triggers $L_1$ $p = 0.003309$, $L_2$ $p = 0.000224$, and $L_4$ $p = 0.000000$ under an i.i.d. fair-bit null model. This is a mathematical feature of slow convergence ($D_N = \Theta(1/\log N)$), not a flaw in normality.
- **Non-monotone finite star discrepancy (`Stoneham` $\alpha(2, 3)$):** Kernel-verified normal in base 2, yet its grid star discrepancy rises from `0.008584` at $N = 384$ to `0.021995` at $N = 1024$. Finite fluctuation across cutoffs does not imply asymptotic failure.

---

## 3. Recommended Usage Protocol for Test Developers

1. **Test suites should separate finite null-model calibration from asymptotic claims.** Use Categories 1–2 (`Champernowne`, `deBruijn-repeat`) to measure sensitivity to slow convergence vs. short-range periodicity; use Categories 3, 5, 8, and 9 (`E(8)`, `Eplus(2^17)`, `Mahler`, `mixture(2/5)`) to test discrimination among subtle non-i.i.d. arithmetic laws (disjunctive nonnormal, intermediate discrepancy, zero-entropy singular, and Lebesgue+atom mixtures).
2. **Always include planted-tail adversarial controls (`planted-K`, `planted-osc`)** when documenting any empirical randomness test, as an explicit reminder that no finite-prefix test can rule out an arbitrary asymptotic change beyond the observed window (`AC-11`, `NormalityChecker/ComputableNormalityUndecidability.lean`).
3. **Never label a classical constant "empirically normal" or "nonnormal" from passing or failing this suite.** Even when a finite test rejects the i.i.d. null hypothesis at $p < 10^{-6}$, the conclusion is strictly a finite-sample statement about that prefix.

---

## 4. Exact Reproduction

Run the standalone standard-library script from the repository root (zero external dependencies):

```sh
python -B scripts/phase28_applications_demo.py --check-note
```

This regenerates and cross-checks all exact enclosures (`[encl]`) and deterministic corpus diagnostics (`[finite]`) against the captured transcript in [notes/phase28/applications-and-demonstrations.md](../../notes/phase28/applications-and-demonstrations.md#captured-windows-run). For the companion bounded-seed toy cryptographic distinguisher analysis, see [notes/phase29/cryptographic-distinguisher-scope.md](../../notes/phase29/cryptographic-distinguisher-scope.md).
