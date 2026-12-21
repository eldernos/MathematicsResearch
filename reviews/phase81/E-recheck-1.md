# Phase 81 · Wave 3 · Independent Recheck of Repaired Package E

- **Reviewed commit SHA:** `af851c5581a26bf6ec0f4a78392dd1169acd3fd8` (confirmed via `git rev-parse HEAD` before any edit; working tree clean).
- **Baseline review:** `reviews/phase81/E-review.md` (reviewed Wave 1 commit `b3e7354cb78616e359498abae7fbe609f258a86e`).
- **Audited files (git LF blobs at `af851c5581a26bf6ec0f4a78392dd1169acd3fd8`):**
  - `notes/phase81/Bases/README.md` (55,707 bytes, 261 lines, SHA-256 `aff78fd4ec0e760c5b470963cf38f208b7d3ae573a803795b55f324664048aeb`)
  - `notes/phase81/Bases/check_bases81.py` (54,024 bytes, 1,102 lines, SHA-256 `49203521385c95677225ac6df73e5216087bb2ae3486847ba9ea9054a6eca8b4`)
  - `notes/phase81/Bases/expected_output.txt` (17,501 bytes, 113 lines, SHA-256 `9bbd024662904367fe6363730f1a76bd283c6a0cb712fba9584fef511310c28c`)
  - `notes/phase81/Bases/.gitattributes` (`expected_output.txt text eol=lf`)
- **Overall verdict:** **PASS** — every `REVISE` and `ACCEPT WITH MINOR REVISIONS` finding from `reviews/phase81/E-review.md` is cleanly and rigorously resolved, the Hail replay is byte-identical in both normal and `-O` modes with zero `assert` statements, and no benchmark status was changed.
- **Evidence scope notice:** **Cross-model review is not independent human peer review.** Finite checks certify only their finite instances, and external literature inputs whose primary texts were not read in full remain labeled `External input`.

---

## 1. Item-by-Item Disposition Table

| Wave 2 Finding | Wave 2 Verdict | Wave 3 Repair Locator | Recheck Disposition | Verification Summary |
| --- | --- | --- | --- | --- |
| **E1** (non-attainment of exponent 3 across all reduced non-squares $q \ge 2$) | `ACCEPT WITH MINOR REVISIONS` | `README.md:39, 53–58`, `check_bases81.py:221–273`, `expected_output.txt:31–33` | **RESOLVED (PASS)** | Theorem 1(iv) proved across all reduced non-squares $q \ge 2$: $q = 2$ checked directly; $3 \le q \le 10^{3600}$ (covering $Q'_6 = 10^{3600}/9 < 10^{3600}$) certified by exact integer enumeration of all 1,693 convergents of $s_7$ (3 rational squares $s_4, s_5, s_6$ skipped, all 1,690 non-squares satisfy $\|z - p/q\| - 5\cdot 10^{-8!} > q^{-3}$); $q > Q'_6$ closed by subcases $q^2 > 2\cdot 10^{2j!}$ and $q^2 \le 2\cdot 10^{2j!}$ with convergent gap $q_{k+1} \le Q^*_{j-1}$. No denominator gap or edge case missed. |
| **E4** (broken internal reference `"Theorem 5"`, dead line `p12 = ...`) | `ACCEPT WITH MINOR REVISIONS` | `README.md:89`, `check_bases81.py:623–625` | **RESOLVED (PASS)** | `README.md:89` now reads `used only for Theorem T3`; duplicate `p12` assignment removed from `check_bases81.py`. |
| **E5 / E9** (`y ≠ 0` in $\|\sigma(y)\|^2 = N(y)/y$; dead `Tx` in `B5`) | `ACCEPT` (minor nits) | `README.md:99`, `check_bases81.py:650–652` | **RESOLVED (PASS)** | `README.md:99` now specifies `for real y ≠ 0`; `check_bases81.py:651–652` computes `MT` directly from `mTx = K(m_) * Tx`. |
| **E6** (`=` instead of `<` in Theorem T2 inequality chain) | `ACCEPT WITH MINOR REVISIONS` | `README.md:111` | **RESOLVED (PASS)** | Chain now reads `1 ≤ |F| < (1+β)δQ·6.2223 Q^4 < 17.667·δ Q^5 < 1`. |
| **§2.6 Lean signature** (`trib_int_step` had stub `hrec : True`) | `ACCEPT WITH MINOR REVISIONS` | `README.md:146–149, 254` | **RESOLVED (PASS)** | `hrec` now states `((a 3 : ℝ) + E 3) / q 3 = ((a 2 : ℝ) + E 2) / q 2 + ((a 1 : ℝ) + E 1) / q 1 + ((a 0 : ℝ) + E 0) / q 0`, making the theorem mathematically true; `README.md:254` explicitly notes it is not elaborated (no `.lean` file added). |
| **E10 — Lemma R** (base-$b$ run bound) | `REVISE` | `README.md:158`, `check_bases81.py:1029–1044`, `expected_output.txt:88` | **RESOLVED (PASS)** | Corrected to $\|x - m/((b-1)b^n)\| \le b^{-n-L}$, equivalently $\|(b-1)b^n x\| \le (b-1)b^{-L}$. Builder rightly tightened/corrected the Wave 2 review's suggested constant (`≤ b^{-L}` fails e.g. at $b = 10, d = 5, w = 0$ where $\|(b-1)b^n x\| = 5\cdot 10^{-L}$, or $d = 0, w \to 1^-$ where it approaches $9\cdot 10^{-L}$). For $b = 2$ this recovers $\|2^n x\| \le 2^{-L}$. Exact check C2a verifies all 108 extreme cases ($b = 2\dots 10$, $d = 0\dots b-1$, $w \in \{0, 1\}$, $L = 12$) and the $b = 10, d = 5$ counterexample ($\|10^n x\| \approx 4/9$). |
| **E10 — Lemmas T1, T2 & C2c** (threshold-only transfer, counterexample, uniform onset, `n_1 <= n0 + 1`) | `REVISE` | `README.md:160–164, 174–175, 192`, `check_bases81.py:1045–1070`, `expected_output.txt:89–97` | **RESOLVED (PASS)** | Lemma T1 establishes the exact threshold-only relative rate ($t \ge n_0$ a transition $\implies m = \lfloor 2^t x \rfloor + d_{t+1}$ odd $\implies q = 2^t \ge 2^{n_0}$ reduced $\implies t' < \mu t$). Counterexample $x = \frac{1}{2} + 2^{-10000}\sqrt{2}$ ($n_0 = 10, \mu = 4$) is proved in `README.md:162` and bit-checked in C2c (`digits 2..9999` all `0`). Lemma T2 cleanly replaces the false `n_1 <= n0 + 1` with $t_1 < \mu n_0$ under the uniform bound $\|x - p/q\| > \max(q, 2^{n_0})^{-\mu}$. |
| **E10 — Onset rounding, Bruiltet caveats & `GF-501`** | `REVISE` | `README.md:24, 174–175, 191–192, 256–257`, `check_bases81.py:1063–1079`, `expected_output.txt:92–100` | **RESOLVED (PASS)** | Upward-rounded onset exponents verified: `218.16`, `361.16`, `504.16`, `1505.16` for $\Gamma(1/4)$ and `230.16`, `532.16` for $\Gamma(1/3)$. Primary text of Bruiltet (2002) is transparently flagged unread (so uniformity below $h = 10^{75}$ is unverified), and the $\approx 1.29$ shift between $h(p/q)$ and $\log q$ is stated explicitly. `GF-501` asymptotic coefficients (`0.004381`, `0.001318`, `0.004149`, `0.001249`) are unchanged and cleanly separated from finite-$N$ onsets. |
| **E11** (Waldschmidt $B$ semantics, dyadic case, effective measures & transitions, benchmark statuses) | `REVISE` | `README.md:25, 172–173, 184–187, 258–259`, `check_bases81.py:1081–1089`, `expected_output.txt:101–111` | **RESOLVED (PASS)** | Correctly states $B$ is a free multiplicative height bound ($\log B \ge \max h(\beta_j)$), so $B := \max(B_0, \log q)$ is admissible for all $q$ and yields $\exp(-C (\log q)(\log\log q))$; accurately diagnoses $\log B = \log\log q$ as the obstruction blocking finite $\mu$ and `GF-501`; fixes dyadic case to $B = n$ with $\log B = \log n$; cites published effective measures (Cijsouw 1974, Waldschmidt 1978, Nesterenko–Waldschmidt 1996, Waldschmidt 2000 Ch. 9) as `External input` (constants not extracted) yielding $\Omega(\log N / \log\log N)$ transitions; `BC-14` and `BC-15` remain unchanged (`cohort = "unresolved"`). |
| **Checker bug & digests** (`k = 1` Taylor bug, zero `assert`, LF digests, §10 repair log) | `REVISE` | `check_bases81.py:1004–1011`, `README.md:230–261`, `.gitattributes` | **RESOLVED (PASS)** | Loop starts at `k = 0` with exact sanity checks `e_int >> (NB + 64) == 2` and `e_int >> (NB + 64 - 8) == 695`; AST scan confirms `0` `assert` statements; LF SHA-256 digests in `README.md:241` match committed git blobs and Hail outputs verbatim; §10 Repair Log accurately dispositions all findings. |

---

## 2. Detailed Verification Notes

1. **Theorem 1(iv) (E1) edge-case audit:**
   - $q = 2$: $y \in (1.2321, 1.2322)$ certified via $x_3^2$ and $(x_3 + 10^{-6})^2$; nearest odd halves $1/2, 3/2$ satisfy $|y - p/2| > 1/8 = 2^{-3}$.
   - $3 \le q \le 10^{3600}$: $Q'_6 = 10^{7! - 2\cdot 6!}/9 = 10^{3600}/9 < 10^{3600}$, so no integer gap exists between the finite and analytic ranges. With $z = s_7$, $0 < y - z < 5\cdot 10^{-8!}$ is certified by exact integer comparison (`check_bases81.py:243–244`). For any $3 \le q \le 10^{3600}$ with $|y - p/q| \le q^{-3}$, we have $|z - p/q| \le q^{-3} + 5\cdot 10^{-40320} < \frac{1}{2q^2}$ (since $\frac{1}{2q^2} - \frac{1}{q^3} \ge \frac{1}{2\cdot 10^{10800}} \gg 5\cdot 10^{-40320}$), so Legendre forces $p/q$ to be a convergent of $z$ (and since $q \le 10^{3600} \ll 10^{10080} = \text{den}(z)$, the alternate rational CF tail does not affect this range). The loop enumerates all 1,693 convergents of $z$ in $[3, 10^{3600}]$; the 3 rational squares skipped are $s_4, s_5, s_6$ ($s_1, s_2, s_3$ are not convergents of $y$), and every one of the 1,690 non-squares passes the exact integer inequality `aa * q1^2 * TT - 5 * q1^3 * Dd > Dd * TT`, certifying $|y - p/q| \ge |z - p/q| - 5\cdot 10^{-8!} > q^{-3}$.
   - $q > Q'_6$: $Q'_{j-1} < q \le Q'_j$ partitions $(Q'_6, \infty)$ for $j \ge 7$. In subcase (a) ($q^2 > 2\cdot 10^{2j!}$), $|y - p/q| \ge 1/(2 q\cdot 10^{2j!}) > q^{-3}$ holds for every $j \ge 1$ because $y - s_j < 1.01\cdot 2.23\cdot 10^{-(j+1)!} < 4.5\cdot 10^{-(j+1)!} \le 1/(2 Q'_j \cdot 10^{2j!})$. In subcase (b) ($q^2 \le 2\cdot 10^{2j!}$), $q \le \sqrt{2}\cdot 10^{j!} < Q^*_{j-1}$ holds for all $j \ge 7$ (since $Q^*_{j-1} = 10^{2(j-1)!}(m_{j-1}-1)$ and $m_{j-1} > 2\cdot 10^{j!}$). Non-convergents satisfy $|y - p/q| \ge 1/(2q^2) > q^{-3}$; convergents $p_k/q_k$ have $q_{k+1} \le Q^*_{j-1}$ (as $r_{j-1}$ is a later convergent by Theorem 1(iii) for $j - 1 \ge 6 \ge 4$), yielding $|y - p_k/q_k| > 1/(2 q Q^*_{j-1}) > q^{-3}$ because $(Q'_{j-1})^2 / (2 Q^*_{j-1}) > 10^{(j-6)(j-1)!} / (81 \cdot 4.6) = 10^{(j-6)(j-1)!} / 372.6 > 1$ for all $j \ge 7$ (since $e_7 = 720$ and $e_j = (j-6)(j-1)!$ is strictly increasing).
2. **Lemma R & Lemma T2 verification (E10):**
   - Lemma R: $\{b^n x\} - \frac{d}{b-1} = b^{-L}\left(w - \frac{d}{b-1}\right)$ with $w, \frac{d}{b-1} \in [0, 1]$ gives $|\{b^n x\} - \frac{d}{b-1}| \le b^{-L}$, hence $|x - \frac{(b-1)\lfloor b^n x \rfloor + d}{(b-1)b^n}| \le b^{-n-L}$ and $\|(b-1)b^n x\| \le (b-1)b^{-L}$. Exact and sharp (attained in the limit $d = 0, w \to 1^-$; reduces to $\|2^n x\| \le 2^{-L}$ at $b = 2$).
   - Lemma T2: If $t_1 \ge n_0 + 1$ is the first transition after $n_0$, then $d_{n_0+1} = \dots = d_{t_1}$ has length $L = t_1 - n_0 \ge 1$. Lemma R at $n = n_0$ gives a rational of reduced denominator $q \mid 2^{n_0}$ (so $\max(q, 2^{n_0}) = 2^{n_0}$) within $2^{-t_1}$ of $x$; the uniform bound gives $> 2^{-\mu n_0}$, hence $t_1 < \mu n_0$, and Lemma T1 then gives $t_k < \mu^k n_0$.
3. **E11 transition derivation:** From $2^{-t-L} \ge |\theta - m/2^t| > \exp(-C t \log t)$ at transitions $t$ (reduced denominator $2^t$), $t' = t + L \le C' t \log t$, giving $\log t_k = O(k \log k)$ and hence $\Omega(\log N / \log\log N)$ transitions among the first $N$ binary digits.
4. **Scope & benchmark integrity:** `git show --stat af851c5581a26bf6ec0f4a78392dd1169acd3fd8` confirms only the 4 files in `notes/phase81/Bases/` were modified; `docs/benchmarks/classical-constants.toml` was untouched and `BC-14`, `BC-15`, `BC-19`, `BC-20` all remain `cohort = "unresolved"`.

---

## 3. Remaining Issues

**None blocking.** All `REVISE` and `ACCEPT WITH MINOR REVISIONS` findings from `reviews/phase81/E-review.md` are resolved. Non-blocking open items already explicitly documented in `notes/phase81/Bases/README.md`:
- Primary text of Bruiltet (2002) was not read directly (uniformity below $h = 10^{75}$ remains unverified and is flagged as conditional).
- Explicit constants in the published $\exp(-C \log q \log\log q)$ measures for $e^\pi$ and $2^{\sqrt{2}}$ were not extracted (labeled `External input`, shape only).
- Candidate Lean 4 signatures in §2.6 have not yet been elaborated in a `.lean` file.

---

## 4. Hail Replay Receipt

Independent replay of the committed LF blobs from `af851c5581a26bf6ec0f4a78392dd1169acd3fd8` (extracted via `git cat-file blob`, transferred via base64 over stdin) on Hail (`ssh -o BatchMode=yes hail`, not WSL) inside a private `mktemp -d /tmp/p81e-recheck.XXXXXX` directory removed on exit via `trap 'rm -rf "$D"' EXIT`. `~/wave3b-timing` was never touched.

| Item | Result |
| --- | --- |
| Host | `Hail` (`ssh -o BatchMode=yes hail`) |
| Python version | `Python 3.14.4` |
| Private temp directory | `/tmp/p81e-recheck.L9ftiw` (verified removed afterwards: `ls -d /tmp/p81e-recheck.*` returned `No such file or directory`) |
| `check_bases81.py` LF blob SHA-256 | `49203521385c95677225ac6df73e5216087bb2ae3486847ba9ea9054a6eca8b4` (1,102 lines, 54,024 bytes; matches `README.md:241`) |
| `expected_output.txt` LF blob SHA-256 | `9bbd024662904367fe6363730f1a76bd283c6a0cb712fba9584fef511310c28c` (113 lines, 17,501 bytes; matches `README.md:241`) |
| `README.md` LF blob SHA-256 | `aff78fd4ec0e760c5b470963cf38f208b7d3ae573a803795b55f324664048aeb` (261 lines, 55,707 bytes) |
| AST `assert` count in `check_bases81.py` | `0` (`AST_ASSERTS=0`) |
| `python3 -I -B check_bases81.py > out_n.txt 2> err_n.txt` | exit `0`, stderr `0` bytes, 113 lines, 17,501 bytes, SHA-256 `9bbd024662904367fe6363730f1a76bd283c6a0cb712fba9584fef511310c28c` |
| `python3 -I -B -O check_bases81.py > out_o.txt 2> err_o.txt` | exit `0`, stderr `0` bytes, 113 lines, 17,501 bytes, SHA-256 `9bbd024662904367fe6363730f1a76bd283c6a0cb712fba9584fef511310c28c` |
| `cmp out_n.txt out_o.txt` | exit `0` (`CMP_NO=OK`, byte-identical) |
| `cmp out_n.txt expected_output.txt` | exit `0` (`CMP_EXP=OK`, byte-identical; 14,090 exact checks passed) |

---

*Cross-model review is not independent human peer review.*
