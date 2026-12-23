# Phase 80 · Wave 3 · Independent Fresh Recheck of Repaired Package D (`notes/phase80/Bases/`)

- **Verdict:** **PASS**
- **Reviewed commit SHA:** `4a83712aac577998221ce519c755bd07ddd8fb05` (includes Package D repair commit `20bade9aa7851c62cc012d9acd3812d200657ed3`)
- **Prior review audited against:** `reviews/phase80/D-review.md` (audited Wave 1 commit `47a2a8be2b261e178c8487fc5eb2a685b8fc56f9`)
- **Files rechecked (git LF blobs at `4a83712aac577998221ce519c755bd07ddd8fb05`):**
  - `notes/phase80/Bases/README.md` (SHA-256 `60cdf602d5e8920331a0c00548405df2b245c04069712d8bb7fa9c01b9f73d04`, 251 lines, 42,992 bytes)
  - `notes/phase80/Bases/check_bases80.py` (SHA-256 `0622b022792af3689878f06157fce929638f4c2e47f3d10819bfe80f37765e0e`, 1,436 lines, 59,732 bytes)
  - `notes/phase80/Bases/expected_output.txt` (SHA-256 `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff`, 223 lines, 19,530 bytes)
- **Lean cross-reference checked:** `NormalityChecker/Phase78Multipliers.lean` (`shift_add` lines 44–50; `cut_card` lines 236–239).
- **Reviewer scope note:** Independent verification of every `REVISE` and `ACCEPT WITH MINOR REVISIONS` item from `reviews/phase80/D-review.md`, regression check of all modified prose/code/output lines, and independent Hail replay from committed LF blobs. **Cross-model review is not independent human peer review.**

---

## 1. Executive Summary

Every `REVISE` finding (**D7**, **D11**) and every `ACCEPT WITH MINOR REVISIONS` finding (**D4**, **D8**, **D9**), together with the optional exact-$\mathbb{Q}(\sqrt{5})$ cleanup in **D10**, the wording polish in **D6**, and the §12 SHA-256 digest refresh, has been cleanly resolved in commit `20bade9aa7851c62cc012d9acd3812d200657ed3` with **zero newly introduced errors or regressions**.

Independent replay on Hail (`Python 3.14.4`, raw LF blobs from `git -c core.autocrlf=false archive 4a83712aac577998221ce519c755bd07ddd8fb05 notes/phase80/Bases`) succeeds with exit code `0` in both `python3 -I -B` (`2.35s`) and `python3 -I -B -O` (`2.37s`), confirms `AST_ASSERTS: 0` and `1,742,878` exact checks passed, matches `expected_output.txt` byte-for-byte, and reproduces every SHA-256 digest recorded in `notes/phase80/Bases/README.md:251`.

**Overall Recheck Verdict: PASS.**

---

## 2. Finding-by-Finding Disposition Table

| Item | Prior Verdict (`D-review.md`) | Defect / Obligation | Verified Resolution at `4a83712a` | Disposition |
| --- | --- | --- | --- | --- |
| **D7** | `REVISE` | Conflated working-base enlargement ($A - \beta$ paired with $A - x$, preserving two-sided score $S^F(x)$) with approximant-family enlargement ($F \cup (A - F)$ approximating $x$, which strictly increases at $x = \sqrt{2}, A = 3$ from $1$ to $2$). | `README.md:25, 56` now explicitly separate (i) pairing $A - \beta \in A - F$ strictly with the reflected target $A - x$ (computing the unchanged two-sided score $S^F(x) = \max(S^{F,-}(x), S^{F,+}(x))$, heights within $K(2, 3) = 13$, counting exponent 2) from (ii) allowing $F \cup (A - F)$ as approximants to $x$ itself, which enlarges the score to $\max(\mu_{\mathrm{sq}}(x^2), \mu_{\mathrm{sq}}((A - x)^2))$ and strictly increases at $x = \sqrt{2}, A = 3$ from $S^F(\sqrt{2}) = \mu_{\mathrm{sq}}(2) = 1$ to $\max(\mu_{\mathrm{sq}}(2), \mu_{\mathrm{sq}}(11 - 6\sqrt{2})) = 2$. Algebra verified: $(3 - \sqrt{2})^2 = 11 - 6\sqrt{2}$ is an irrational quadratic, so $\mu_{\mathrm{sq}}(11 - 6\sqrt{2}) = 2$. | **RESOLVED** |
| **D11 (G1)** | `REVISE` | `README.md:190` wrote `|J| ≤ 3 Q² δ < 1` with $\delta = 1/(3Q^2)$, flipping strictness ($3Q^2\delta = 1$). | `README.md:190` now reads `|J| < 3 Q² δ = 1 and J = 0`. Sound since $|E_k| < \delta$ strictly and $1 \le q_k \le Q$. | **RESOLVED** |
| **D11 (G2)** | `REVISE` | `README.md:194` wrote `|A − φB| > 1/(1 + √5 Q²) ≥ 1/(3.236 Q²)`, literally false at $Q = 1$ ($1 + \sqrt{5} > 3.236$); `README.md:238` candidate (d) omitted $B \ne 0$. | `README.md:194` now proves `|A − ψB| < 1 + √5 Q² ≤ (1 + √5) Q²`, hence `|A − φB| > 1/((1 + √5) Q²) > φ²/(9 Q²)` via the exact algebraic identity $\varphi^2(1 + \sqrt{5}) = 4 + 2\sqrt{5} < 9$ (as $20 < 25$). `README.md:238` candidate (d) now explicitly states `for A ∈ ℤ, B ∈ ℤ \ {0}`. | **RESOLVED** |
| **D11 (G3 bound)** | `REVISE` | `README.md:198` wrote `h ≤ cφ = 1.1708`, truncating $c\varphi = 1.17082039\dots$ downward. | `README.md:198` now writes `h ≤ cφ = (5 + 3√5)/10 < 1.1709`, `μ(B_Q) ≤ (5 + 3√5)/20 < 0.586`, `μ(G_Q) ≥ 0.414`. Algebra verified: $c = (5 + \sqrt{5})/10 \implies c\varphi = (5 + 3\sqrt{5})/10 = 1.17082039\dots < 1.1709$. | **RESOLVED** |
| **D11 (G3 label)** | `REVISE` | `README.md:29` labeled D11 solely `Paper proof`, omitting `External input` for Rényi–Parry ergodicity + Birkhoff in G3. | `README.md:29` now labels D11 `Paper proof (G1, G2); External input for ergodicity/Birkhoff (G3)`; Theorem G3's heading (`README.md:196`) and proof (`README.md:198`) explicitly carry the `External input` label. | **RESOLVED** |
| **D4** | `ACCEPT WITH MINOR REVISIONS` | `Q_{j-1}` column omitted `/9` (`check_bases80.py:726`, `expected_output.txt:80–90`); "three square convergents" omitted `q > 1` filter excluding $1/1$ (`README.md:115`, `check_bases80.py:737`). | `check_bases80.py:726` prints `10^(%d)/9` (reflected in `expected_output.txt:80–90`); `check_bases80.py:737` and `expected_output.txt:93` print `(with q > 1): 3`; `README.md:115` states `three square convergents with q > 1 (plus convergent 0, 1/1)`. | **RESOLVED** |
| **D8** | `ACCEPT WITH MINOR REVISIONS` | Overstated enclosure width as `4e-720` for all three 2,500-digit constants (`README.md:149`, `check_bases80.py:1403`, `expected_output.txt:214`). | `README.md:149` lists the exact widths `4·10⁻⁷²⁰` ($\sqrt{2}-1$), `2·10⁻⁷¹⁶` ($\pi-3$), and `2·10⁻⁷¹⁷` ($e-2$), matching `check_bases80.py:1390, 1394, 1401`; `check_bases80.py:1403` and `expected_output.txt:214` state `intervals of widths <= 2e-716`. | **RESOLVED** |
| **D9** | `ACCEPT WITH MINOR REVISIONS` | Misattributed $T_b M_m = M_m T_b$ to `shift_add` instead of `cut_card` (`README.md:155`, `check_bases80.py:1188`). | `README.md:155` now cites `shift_add` (`Phase78Multipliers.lean`, lines 44–50) for the semigroup identity in part (a) and `cut_card` (`Phase78Multipliers.lean`, lines 236–239) for multiplier commutation in part (c); `check_bases80.py:1188` and `expected_output.txt:168` cite `cut_card`. Both Lean line ranges independently verified in `NormalityChecker/Phase78Multipliers.lean`. | **RESOLVED** |
| **D10 (optional)** | `ACCEPT` (minor nit) | `check_bases80.py:1212` used `.val()` Decimal instead of exact `E` comparison despite line 1213 label `(exact in Q(sqrt5))`. | `check_bases80.py:1212` now uses `require(elt_lt((PHI + ONE) * (z if z.sgn() >= 0 else -z), ONE))`, literally exact in $\mathbb{Q}(\sqrt{5})$. | **RESOLVED** |
| **D6 (optional)** | `ACCEPT` (wording nit) | `README.md:129` phrasing for $T^{2/\ell} \le T$. | `README.md:129` now states `For each prime ℓ | k, the excluded pairs (u^ℓ, v^ℓ) number at most T^{2/ℓ} ≤ T`. | **RESOLVED** |
| **§12 Digests** | Bookkeeping | Update SHA-256 digests in `README.md:251` after checker and `expected_output.txt` regeneration. | `README.md:251` updated to `0622b022792af3689878f06157fce929638f4c2e47f3d10819bfe80f37765e0e` (`check_bases80.py`) and `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff` (`expected_output.txt`, 223 lines); both verified exact on Hail below. | **RESOLVED** |

---

## 3. Independent Hail Replay Receipt

- **Host & Environment:** Remote Linux server `Hail` via `ssh -o BatchMode=yes hail` (`Linux Hail 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC Fri Oct 23 13:25:25 UTC 2026 x86_64 GNU/Linux`, `Python 3.14.4`). Not WSL. Executed in a private temporary directory (`/tmp/phase80-d-recheck-UhlaEt`) removed automatically via `trap 'rm -rf "$D"' EXIT`. Neither `~/wave3b-timing` nor `~/phase79-hail` was touched.
- **Transfer method:** Exported raw LF blobs from commit `4a83712aac577998221ce519c755bd07ddd8fb05` via `git -c core.autocrlf=false archive --format=tar 4a83712aac577998221ce519c755bd07ddd8fb05 notes/phase80/Bases` and unpacked into `$D` on Hail.
- **Verification commands and outputs:**
  - `sha256sum README.md check_bases80.py expected_output.txt`:
    - `README.md`: `60cdf602d5e8920331a0c00548405df2b245c04069712d8bb7fa9c01b9f73d04` (251 lines, 42,992 bytes)
    - `check_bases80.py`: `0622b022792af3689878f06157fce929638f4c2e47f3d10819bfe80f37765e0e` (1,436 lines, 59,732 bytes; matches `README.md:251`)
    - `expected_output.txt`: `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff` (223 lines, 19,530 bytes; matches `README.md:251`)
  - Python AST check: `AST_ASSERTS: 0` (zero `assert` statements).
  - `/usr/bin/time -p python3 -I -B check_bases80.py > out_n.txt`: exit `0`, `real 2.35s` (`user 2.33s`, `sys 0.01s`), SHA-256 `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff` (223 lines, 19,530 bytes).
  - `/usr/bin/time -p python3 -I -B -O check_bases80.py > out_o.txt`: exit `0`, `real 2.37s` (`user 2.35s`, `sys 0.01s`), SHA-256 `7bbfd7fd13722ea26eb7b491967863737a693aed0d32b962e107bc0db40edcff` (223 lines, 19,530 bytes).
  - `cmp out_n.txt out_o.txt`: exit `0` (**byte-identical**).
  - `cmp out_n.txt expected_output.txt`: exit `0` (**byte-identical**).
  - Final output line: `== 11. exact requirements evaluated without failure: 1742878`.
