# Phase 81 · Wave 1 · Package G: Effective Lambert Observable Onsets Below $10^{12}$ and Primary-Source Prime-Gap Audit

## 0. Base Verification, Headline Verdicts, and Scope Discipline

- **Base revision verified before edits:** `HEAD = 9586cc2cfc0c619e49bd2ea11aaceac77a1eb75a`, `HEAD^{tree} = 0076eecae3c80de586a741cadef2c5a9de17d09a`.
- **Package scope:** All edits reside strictly inside `notes/phase81/Rates/`. No shared files (`docs/data/external-inputs.toml`, registry files, benchmark tables, or `.lean` modules) were modified, no child agents were spawned, and no `git push` was executed.

### Separate Verdicts and Evidence Labels

- **Verdict G1 (Feasible effective Lambert observable below $10^{12}$ & Ringer audit) — THREE STRICTLY SEPARATED REGIMES:**
  - **Chosen concrete observable:** Shifted stretched Erdős–Borwein Lambert series
    $$x = E(2^{1000}) + \frac{1}{3^7} = \sum_{r=1}^{\infty} \frac{1}{2^{1000 r} - 1} + \frac{1}{2187}$$
    ($k = 1000$, $j = 7$, $Q = 3^7 = 2187$, unit period $P = \operatorname{ord}_{2187}(2) = 1458$, aligned block period $d = P / \gcd(P, 1000) = 3^6 = 729$), sampled on **binary stride $d_{\mathrm{str}} = 1$, offset $a_{\mathrm{str}} = 0$** (all overlapping starts $0 \le i < N$), measuring **$10$-bit word total variation** $V_{10}(\hat{p}_{10,N}) = \mathrm{TV}(\hat{p}_{10,N}, U_{2^{10}})$ to target accuracy $\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le \varepsilon_{\mathrm{target}} = \frac{1}{100} = 0.01$ **simultaneously for all later prefixes $N \ge N_0$** (certifying the exact 10% crossing $V_9(\hat{p}_{9,N}) < 0.10 < V_{10}(\hat{p}_{10,N})$ for all $N \ge N_0$, since the limiting 10%-crossing margin is $\Delta_{10\%}^{(7)} \ge 0.02813522 > 0.01$).
  - **(G1a) Model-rate sample onset (`Paper proof` + `Finite certificate`):** **YES, $N_0 = 5 \times 10^{10} < 10^{12}$ ($M_0 = 5 \times 10^7$ aligned blocks) is computable and feasible**, charging all five error sources explicitly (quantization, missing offsets, carry, series + model truncation, and incomplete binary-block + mod-$729$ phase-cycle remainders) with total all-prefix error $\le 0.00959641 < 0.01$ and union-bound failure probability over **all $M \ge M_0$** at most $2.396 \times 10^{-169}$. Reaching $N_0 < 10^{12}$ requires **keeping the offset-average pushforward `score` inside the $\ell^1$ norm** (`pushed_cc71_tv_transfer`): we prove two new obstructions below $10^{12}$ showing that (1) the raw super-block cell-TV right-hand side of `Phase80LambertObservables.finite_cc71_tv_transfer` ($L = 2, D = 2000$) satisfies $\mathrm{TV} \ge 0.050679 > 0.01$ for **every** $x \in \mathbb{R}$ and **every** $N \le 10^{12}$, while phased cell-TV on $(\mathbb{Z}/729\mathbb{Z}) \times \{0,1\}^D$ satisfies $\mathrm{TV} \ge 0.034285$ at $D = 1025$ ($\ge 0.192688$ at $D = 2000$, $\ge 0.950790$ at $D = 10000$), and (2) `CC-72` Proposition 2.1 ($W_1$-smoothing) requires $W_1 \le 1.0076 \times 10^{-8}$, forcing $N \ge 6.1555 \times 10^{14} > 10^{12}$ under canonical $1/(4\sqrt{N})$ circle fluctuations.
  - **(G1b) Rate conditional on an explicit effective equidistribution premise (`Conditional`):** **YES (`Conditional`)** — given an effective bound $M_0^{\mathrm{push}}(\varepsilon_{\mathrm{eq}}, \varepsilon_{\mathrm{amb}})$ on the pushed depth-$1025$ word score and boundary-ambiguity functional of the arithmetic orbit $z_u = 2^{1000 u} x_0$ with $\varepsilon_{\mathrm{eq}} + \varepsilon_{\mathrm{amb}} \le 0.006$ and $\varepsilon_{\mathrm{inc}} = 0.001$, the explicit onset $N_0 = \max(1000 M_0^{\mathrm{push}}, 999{,}000)$ achieves $\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le 0.00980452 < 0.01$ for all $N \ge N_0$, and satisfies $N_0 < 10^{12}$ whenever $M_0^{\mathrm{push}}(0.006) < 10^9$.
  - **(G1c) Unconditional arithmetic sampling onset & Ringer audit (`Open` / `External input` `preprint`):** **NO unconditional onset $N_0$ (below $10^{12}$ or at any computable finite scale) is established (`Open`).** Online recheck as of 20 December 2026 confirms `ringer-2026` (`Hexagon 2612.01141v1`, 10 Dec 2026) remains an unrefereed **`preprint` at `v1`** (`v2` HTTP 404 on Hexagon; `arXiv:2612.01141` is an unrelated paper; 0 Crossref journal hits; companion GitHub commit `c71cbfc0124c4b0a50bb669d94f092af56ac11f6` unchanged). Direct audit of Ringer's LaTeX source proves that his effective $(\log\log\log N)^{-0.0264}$ word rate (`integer_word_rates.tex` Theorem 7.1, requiring $\log\log N \ge 10^4$) applies **only** to nonresonant multiplicatively independent bases and explicitly excludes the resonant binary law (`binary_digit_laws.tex` Theorem 3.6: *"No effective rate of convergence is proved"*), while at $X \le 10^{12}$ his two-point sieve (`two_point_estimate.tex` Theorem E.1) has $J = \lfloor \tau \log L \rfloor = 0$ (vacuous) and his low-frequency cap ratio (`binary_digit_laws.tex` Proposition 3.4) has $w / L_0 \ge 1.4142 > 1$.

- **Verdict G2 (Primary-source audit of Ding–Li–Zhang `arXiv:2612.11137v2` & OpenAI predecessor for `GF-596` §4) — `Conditional` ON `External input` (`preprint`):**
  - **Primary-source status (checked 20 Dec 2026):** `ding-li-zhang-2026` (`arXiv:2612.11137v2`, v1 posted 7 Dec 2026, v2 posted 14 Dec 2026; `v3` HTTP 404; 0 Crossref journal hits; AI Use Disclosure in `v2.tex` lines 3063–3070) remains **`review_status = "preprint"`** (unrefereed). The one-sided predecessor `OpenAI2026` (*Positive lower density of large prime gaps*, 25 Sep 2026, 19 pp., `openai/math` commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`) is likewise an **unrefereed preprint**. Diffing `v1` (`v18.tex`) against `v2` (`v2.tex`) confirms only 3 non-mathematical edits (introduction prose, acknowledgments, bibliography); Theorem 1.4 and §§2–7 are byte-identical. *(Metadata catch flagged for Wave 4 without editing shared files: primary `v2.tex` lines 38–39 and arXiv list middle author **Huixi Li** (`lihuixi@nankai.edu.cn`), whereas `docs/data/external-inputs.toml` line 541 currently lists `"Hongze Li"`.)*
  - **Mathematical audit of `GF-596` §4:** Gap orientation ($p_{m+1} - p_m > 2 \log p_m$ with $p_m$ inside the natural logarithm), dyadic quantifier substitution ($Y = X/2 \ge X_2(2)$ on $(X/2, X]$), right-gap-only avoidance of two-sided double counting, and conversion to $\underline{\delta}_2^{\mathrm{uncov}} \ge c_{\mathrm{DLZ}} = \frac{c(2)}{2}(2 - \frac{1}{\log 2}) > 0$ are **mathematically sound**. Moreover, summing across $R$ disjoint dyadic shells $(X/2^r, X/2^{r-1}]$ ($1 \le r \le R$) sharpens `GF-596`'s constant by a factor of $2(1 - 2^{-R}) \to 2$ (yielding $\underline{\delta}_2^{\mathrm{uncov}} \ge 2 c_{\mathrm{DLZ}} = c(2)(2 - \frac{1}{\log 2})$), and OpenAI Theorem 1.1's one-sided index density independently yields $\underline{\delta}_2^{\mathrm{uncov}} \ge \frac{c_{\mathrm{OAI}}(2)}{2}(2 - \frac{1}{\log 2}) > 0$.
  - **Earliest unverified / non-elementary sieve step in §§2–7:** **§5.2 Proposition 5.2 (`v2.tex` lines 2163–2170)**, which invokes the **Bombieri–Vinogradov theorem** without proof (telescoping the $\psi \to \vartheta$ prime-power removal that OpenAI `03-moments.tex` Lemma 5.2 writes out via Bombieri–Friedlander–Iwaniec 1986), immediately coupled with **multidimensional Schwartz–Fourier / $\zeta(1+z)$ Euler-product pole separation** (`v2.tex` §§4.2 & 5.2, lines 1394–1477, 1825–1921, 2219–2295, citing Green–Tao 2010 Appendix D). Because DLZ weights every moment by the central prime $\vartheta(n)$, all 4-factor moments ($U$ and $Z^4$) become prime-marked ($\delta = 1$), forcing divisor truncation to shrink from OpenAI's $\tau = 1/8$ ($4\tau = 1/2$, failing strict Bombieri–Vinogradov $< 1/2$) to $\tau = 1/16$ ($4\tau = 1/4 < 1/2$).
  - **Dependency & scope:** Reading and auditing the preprint statement and proof structure **leaves the external dependency completely intact**. `GF-596` §4.4 remains **`Conditional` on `External input` (`preprint`)**. Full binary nonnormality of $T_2$ remains strictly distinct from simple binary nonnormality of $T_2$ (DLZ Lemma 3.3 forces $c(2) \le 1/4 \implies c_{\mathrm{DLZ}} \le 0.069664 < 2 c_{\mathrm{DLZ}} \le 0.139327 \ll 1/2$), and base-$2$ normality of both untruncated summands $P_2$ (`BC-24`) and $R_2$ remains **`Open`**.

### Mandatory Caveats

1. **Finite checks verify finite instances only:** Every computation in `check_rates.py` certifies finite arithmetic inequalities, outward rational enclosures, and finite counterexamples/controls only; no finite prefix computation can establish asymptotic normality, nonnormality, or an all-prefix $N \ge N_0$ rate for an irrational series.
2. **Cross-model review is not independent human peer review:** Neither cross-model audit within this repository nor AI-assisted verification in external preprints substitutes for independent human refereeing and journal publication.
3. **Zero benchmark status changes:** No benchmark status in `BC-01`–`BC-50` (including `BC-24` and `BC-32`) or `AF-01`–`AF-16` changes.

### Companion Exact Artifacts (`notes/phase81/Rates/`)

| File | LF bytes | LF SHA-256 | Role |
| --- | ---: | --- | --- |
| `inputs.json` | `2565` | `23ebf1c3fd0aa9941e0ee8484a620ffadaf434648b8142f54953cd4cd7941374` | Exact parameters and primary-source digests for G1 and G2 |
| `check_rates.py` | `47448` | `4acb9913c778f6920f12126c71ea3b2edb92bc88415e3b5b800073e9acce399b` | Self-auditing exact `Fraction` checker (`0` `assert`, `0` floats, `0` `ast.Div`) |
| `expected_output.txt` | `4531` | `2306bdcd635ecdf2f0ace6db2e0ca86c567ff9909a72646bcce945a742a3389a` | Byte-identical reference output verified on Hail (`-I -B` and `-I -B -O`) |

---

## 1. Claim-by-Claim Ledger, Quantifier Orders, and Prior Comparison

| Claim ID | Precise Quantifier Order | Prior Baseline | Package G Advance | Evidence Label |
| --- | --- | --- | --- | --- |
| **G1.1** (Low-modulus crossing enclosures) | $\text{For } x = E(2^{1000}) + 3^{-7},\ \forall n \in \{8,\dots,14\},\ V_n(p_n) \in [V_n^{\mathrm{lo}}, V_n^{\mathrm{hi}}]\text{ with } V_9^{\mathrm{hi}} < 0.10 < V_{10}^{\mathrm{lo}}$ | `CC-72` §3.6 reported $j = 7$ crossings at $n = 10,11,12,13,13$ without a prefix error budget | Certifies $\Delta_{10\%}^{(7)} \ge 0.02813522 > 0.01$ and width $V_{10}^{\mathrm{hi}} - V_{10}^{\mathrm{lo}} \le 0.00139899$ | `Paper proof` + `Finite certificate` |
| **G1.2** (Five-source finite error decomposition) | $\forall x_0 > 0,\ \forall M \ge 1,\ \forall N \in [1000 M, 1000(M+1)),\ \mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le E_{\mathrm{quant+carry}} + E_{\mathrm{off}} + E_{\mathrm{push},M} + E_{\mathrm{amb},M} + E_{\mathrm{inc}}$ | `Phase80LambertObservables.lean` (`finite_cc71_tv_transfer`) bounded binary word TV by raw super-block cell TV + $(N \bmod k)/N$ | Charges all 5 sources explicitly at depth $D = 1025$, $R_{\mathrm{ser}} = M + 2$, avoiding raw $2^{2000}$-cell blowup | `Paper proof` + `Finite certificate` |
| **G1.3** (Two hidden obstructions below $10^{12}$) | $\forall x \in \mathbb{R},\ \forall N \le 10^{12},\ \mathrm{TV}(\mathrm{wordFreq}_{2^{1000},2}(x, \lfloor N/1000\rfloor), p) \ge 0.050679 > 0.01;\text{ and } W_1\text{-bound needs } W_1 \le 1.0076\times 10^{-8}$ | `BA-314` ($j = 100$ residue floor $3^j$) and `BA-319` ($n = 162$ word support floor $2^n$) | Proves lowering $(j,n) \to (7,10)$ defeats `BA-314`/`BA-319` yet hits two *new* barriers unless `score` stays inside $\ell^1$ | `Paper proof` + `Finite certificate` |
| **G1.4** (Model-rate all-prefix onset $< 10^{12}$) | $\text{Under i.i.d. } Y_u \sim \mu\text{ with mod-}729\text{ cycle},\ \mathbb{P}(\exists N \ge 5\times 10^{10} : \mathrm{TV}(\hat{p}_{10,N}, p_{10}) > 0.01) \le 2.396\times 10^{-169}$ | `CC-72` §3.6 noted $3^6 = 729$ and $2^{10} = 1024$ are small without proving an all-prefix onset | Establishes explicit all-prefix model onset $N_0 = 5 \times 10^{10} < 10^{12}$ with full 5-source budget $\le 0.00959641$ | `Paper proof` + `Finite certificate` |
| **G1.5** (Conditional vs unconditional & Ringer audit) | $(\text{Premise } \forall M \ge M_0^{\mathrm{push}} \implies \forall N \ge N_0)\text{ vs unconditional } \exists\text{ computable } N_0\text{ (`Open`)}$ | `BA-316` & Phase 80 Package F noted Ringer Theorem 3.6 has no binary rate | Re-audits `Hexagon 2612.01141v1` `.tex` (still `v1` on 20 Dec 2026); proves $J = 0$ and $w/L_0 \ge 1.4142 > 1$ at $X \le 10^{12}$ | `Conditional` / `Open` (`External input` `preprint`) |
| **G2.1** (Finite disjoint dyadic-shell gap-excess lemma) | $\forall M \ge 1,\ \forall\text{ disjoint } Q_1,\dots,Q_R \subseteq \{0,\dots,M-1\},\ \sum_{m < M} (g_m - (k_m+1))^+ \ge \sum_{r=1}^R |Q_r| \gamma_r$ | `GF-596` §4.4 used single shell $(X/2, X]$ (`Phase80PrimeOrder.monotone_intervals_uncovered_card_eq`) | Doubles the asymptotic constant via $R$ disjoint dyadic shells: $(1 - 2^{-R}) c(2)(2 - \frac{1}{\log 2}) \to 2 c_{\mathrm{DLZ}}$ | `Paper proof` + `Finite certificate` (Wave 3 Lean ready) |
| **G2.2** (Primary-source audit of DLZ `v2` & OpenAI `2026`) | $\forall C > 0,\ \exists c(C) > 0, X_2(C),\ \forall X \ge X_2(C),\ \#\{p_n \in (X,2X] : \min(p_n-p_{n-1}, p_{n+1}-p_n) > C\log p_n\} \ge \frac{c(C)X}{\log X}$ | `GF-596` §4 cited DLZ Theorem 1.4 statement from `external-inputs.toml` | Audits all 3,199 lines of `v2.tex` + 5 sections of OpenAI `2026`; isolates §5.2 Prop. 5.2 (BV + $\zeta(1+z)$) & $\tau = 1/8 \to 1/16$ | `Conditional` on `External input` (`preprint`) |

---

## 2. G1 · Feasible Effective Lambert Observable Below $10^{12}$

### 2.1 Exact Observable Specification and Limiting Crossing Enclosures

Fix stretch parameter $k = 1000$ and shift exponent $j = 7$:
$$x_0 := E(2^{1000}) = \sum_{r=1}^{\infty} \frac{1}{2^{1000 r} - 1}, \qquad x := x_0 + \frac{1}{3^7} = x_0 + \frac{1}{2187}.$$
Here $Q = 3^7 = 2187$. Since $v_3(2^2 - 1) = 1$, lifting-the-exponent gives unit multiplicative order $P = \operatorname{ord}_{2187}(2) = 2 \cdot 3^6 = 1458$, and because $\gcd(1458, 1000) = 2$, the aligned block shift $2^{1000} \equiv 1750 \pmod{2187}$ generates the subgroup $H_{\mathrm{aligned}} = \{a \in (\mathbb{Z}/2187\mathbb{Z})^\times : a \equiv 1 \pmod 3\}$ of exact cardinality
$$d := \frac{P}{\gcd(P, k)} = \frac{1458}{2} = 3^6 = 729.$$
As an intra-block offset $r \in \{0, 1, \dots, 999\}$ varies, $500$ even offsets satisfy $2^r \equiv 1 \pmod 3$ and $500$ odd offsets satisfy $2^r \equiv 2 \pmod 3$, so the offset-averaged phase law is the full uniform unit measure $\nu_{2187}$ on all $\varphi(2187) = 1458$ reduced fractions $a / 2187$.

- **Stride and start set:** Binary stride $d_{\mathrm{str}} = 1$, offset $a_{\mathrm{str}} = 0$, i.e., all overlapping binary starts $0 \le i < N$. For any $n \ge 1$ and prefix $N \ge 1$, the empirical $n$-bit word distribution is $\hat{p}_{n,N}(v) := \mathrm{wordFreq}(2, n, x, v, N)$ for $v \in \{0, \dots, 2^n - 1\}$, and $V_n(\hat{p}_{n,N}) := \mathrm{TV}(\hat{p}_{n,N}, U_{2^n}) = \frac{1}{2} \sum_{v=0}^{2^n-1} |\hat{p}_{n,N}(v) - 2^{-n}|$.
- **Target observable, accuracy, and all-prefix quantifier:** Fix word length **$n = 10$** and target accuracy **$\varepsilon_{\mathrm{target}} = \frac{1}{100} = 0.01$**, requiring
  $$\forall N \ge N_0, \qquad \mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le \frac{1}{100},$$
  where $p_n$ is the limiting $n$-bit word distribution of $x$ under the Phase 69/79 Poisson-column + $\nu_{2187}$ mixture law (`CC-68`/`CC-71`).

Using the exact integer event-sweep quadrature of `notes/phase72/crossing.py` (`cut = 4000`, `Q_grid = 10^{15}`, `guard = 8`, alternating Taylor degree $15$ for $e^{-(n+8)/1000}$, verified in `check_rates.py` Section 1), the certified outward limiting enclosures for $n \in \{8,\dots,14\}$ are:

| Word length $n$ | Certified lower bound $V_n^{\mathrm{lo}}$ | Certified upper bound $V_n^{\mathrm{hi}}$ | Enclosure width $\le$ | Crossing certified |
| ---: | ---: | ---: | ---: | --- |
| $8$ | `0.03591537` | `0.03730476` | `0.00138939` | $< 10\%$ |
| $9$ | `0.07047241` | `0.07186478` | `0.00139236` | $< 10\%$ (predecessor) |
| **$10$** | **`0.16814175`** | **`0.16954074`** | **`0.00139899`** | **First $> 10\%$ crossing** ($\Delta_{10\%}^{(7)} \ge 0.02813522$) |
| $11$ | `0.30524422` | `0.30665798` | `0.00141376` | First $> 25\%$ crossing ($\Delta_{25\%}^{(7)} \ge 0.05524422$) |
| $12$ | `0.63317060` | `0.63462771` | `0.00145710` | First $> 50\%$ crossing ($\Delta_{50\%}^{(7)} \ge 0.13317060$) |
| $13$ | `0.80810671` | `0.80960816` | `0.00150145` | First $> 70\%$ & $> 80\%$ crossings ($\Delta_{80\%}^{(7)} \ge 0.00810671$) |
| $14$ | `0.89526040` | `0.89681020` | `0.00154979` | $> 89.5\%$ |

Because discarding the last bit is a deterministic projection $\pi_{10 \to 9} : \{0,1\}^{10} \to \{0,1\}^9$ with $\hat{p}_{9,N}(u) - \hat{p}_{9,N}^{\mathrm{proj}}(u)$ differing by at most one shift ($0$ under `wordFreq` definition $\lfloor 2^{i+n} x \rfloor \bmod 2^n$, which makes $\pi_{10 \to 9}(\hat{p}_{10,N}) = \hat{p}_{9,N}$ **identically** for every $N \ge 1$!), total variation contracts exactly:
$$\mathrm{TV}(\hat{p}_{9,N}, p_9) = \mathrm{TV}\bigl((\pi_{10\to 9})_\# \hat{p}_{10,N},\, (\pi_{10\to 9})_\# p_{10}\bigr) \le \mathrm{TV}(\hat{p}_{10,N}, p_{10}).$$
Consequently, $\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le 0.01 < 0.02813522 \le \Delta_{10\%}^{(7)} := \min(0.10 - V_9^{\mathrm{hi}},\, V_{10}^{\mathrm{lo}} - 0.10)$ simultaneously certifies **both sides** of the 10% first crossing $V_9(\hat{p}_{9,N}) < 0.0819 < 0.10 < 0.1581 < V_{10}(\hat{p}_{10,N})$ for every $N \ge N_0$.

---

### 2.2 Explicit Five-Source Error Ledger and Stride/Offset Negative Controls

Let $N \ge 1000$ have $M := \lfloor N / 1000 \rfloor \ge 1$ complete aligned $1000$-bit blocks and remainder $R_{\mathrm{rem}} := N \bmod 1000 \in \{0, \dots, 999\}$. Fix binary quantization depth
$$D := 1025, \qquad m_{\mathrm{res}} := D - (k - 1 + n) = 1025 - 1009 = 16,$$
and finite Lambert series truncation $R_{\mathrm{ser}} := M + 2$ terms:
$$x_{0,\le R_{\mathrm{ser}}} := \sum_{r=1}^{M+2} \frac{1}{2^{1000 r} - 1}.$$
For each block index $0 \le u < M$, write the exact phase residue $a_u := 2^{1000 u} \bmod 2187 \in H_{\mathrm{aligned}}$ ($|H_{\mathrm{aligned}}| = 729$), the exact shifted fractional iterate $y_u := \{2^{1000 u} x_0\}$, and the computable depth-$D$ quantized iterate $\hat{y}_u := 2^{-D} \lfloor 2^D \{2^{1000 u} x_{0,\le M+2}\} \rfloor \in 2^{-D}\{0, \dots, 2^D - 1\}$.

#### Source 1 · Quantization and Discrete Support Floors

1. **Collapse of Phase 80 discrete support barriers (`BA-314`, `BA-319`):** At $j = 100, n = 162$ (`CC-68`), `BA-314` forced $M \ge \lceil 0.99 \cdot 3^{99} \rceil \approx 1.70 \times 10^{47}$ and `BA-319` (`Phase80LambertObservables.empirical_wordTV_ge_one_sub`) forced $N > 0.90 \cdot 2^{161} \approx 2.63 \times 10^{48}$. Lowering $(j, n)$ to $(7, 10)$ reduces:
   - the mod-$729$ residue support floor to $M \ge \lceil 0.99 \times 729 \rceil = 722$ ($N \ge 722{,}000$);
   - the predecessor $n = 9$ empirical word-TV support floor (`empirical_wordTV_ge_one_sub` against $0.10$) to $N \ge \lfloor 0.90 \times 2^9 \rfloor + 1 = 461$;
   - the limiting-law atom floor (active at $n \ge 12$, where $729 / 2^n < 1/3$ forces $\max_v p_n(v) \le 1/1458$) to $N \ge \lceil 0.99 \times 1458 \rceil = 1444$.
   All three discrete support floors lie more than six orders of magnitude below $10^{12}$.
2. **Depth-$D$ model quantization error:** Define for each $(a, y) \in H_{\mathrm{aligned}} \times [0, 1)$ and $v \in \{0,1\}^{10}$ the quantized score
   $$F_v^{(D)}(a, y) := \frac{1}{1000} \sum_{r=0}^{999} \mathbf{1}\!\left\{\left\lfloor 2^{r+10}\!\left(2^{-D}\lfloor 2^D y\rfloor + \frac{a}{2187}\right) \right\rfloor \bmod 2^{10} = v\right\},$$
   and let $p_{10}^{(D)}(v) := \mathbb{E}_{(a,Y) \sim U_{H_{\mathrm{aligned}}} \otimes \mu}[F_v^{(D)}(a, Y)]$. For fixed $r \in \{0, \dots, 999\}$ and $y \in [0, 1)$, let $q := 2^{r+10}$. Replacing $y$ by $2^{-D}\lfloor 2^D y\rfloor$ shifts $y$ downward by $\eta_{\mathrm{quant}} \in [0, 2^{-D})$, which can cross a dyadic boundary $m / q$ ($0 \le m < q$) only when $\{y + a/2187\} \in \bigcup_{m=0}^{q-1} [m/q,\, m/q + 2^{-D})$. Because $0 < 2^{-D} < 1/q$, a real number $z$ lies in $\bigcup_{m=0}^{q-1} [m/q,\, m/q + \delta)$ ($0 < \delta < 1/q$) if and only if $\{q z\} \in [0, q \delta)$. For $z = y + a/2187$, we have $q z = q y + \frac{q a}{2187}$; since $\gcd(q, 2187) = \gcd(2^{r+10}, 3^7) = 1$, the map $a \mapsto q a \bmod 2187$ permutes $H_{\mathrm{aligned}} = \{b \bmod 2187 : b \equiv 1 \pmod 3\}$ bijectively onto either $H_{\mathrm{aligned}}$ ($r + 10$ even) or $-H_{\mathrm{aligned}}$ ($r + 10$ odd). In either parity, as $a$ ranges over $H_{\mathrm{aligned}}$, the fractional parts $\{q y + \frac{q a}{2187}\} \in \mathbb{T}$ form a **single equally spaced $729$-point grid of spacing $3/2187 = 1/729$**, which meets the **single arc $[0, q \delta)$ of length $q \delta$** in at most $\lfloor 729 q \delta \rfloor + 1$ points. Hence its $U_{H_{\mathrm{aligned}}}$-probability is at most
   $$\frac{\lfloor 729 q \delta \rfloor + 1}{729} \le q \delta + \frac{1}{729}$$
   pointwise for **every** $y \in [0,1)$ and **every** probability measure $\mu$ on $\mathbb{T}$ (requiring no smoothness of $\mu$). Setting $\delta = 2^{-D}$ ($q \delta \le 2^{1009 - 1025} = 2^{-16}$) gives
   $$\mathrm{TV}(p_{10}, p_{10}^{(D)}) = \sup_{A \subseteq \{0,1\}^{10}} |p_{10}(A) - p_{10}^{(D)}(A)| \le 2^{-16} + \frac{1}{729}.$$

#### Source 2 · Missing-Offsets Error and Strided Negative Controls

If an estimator averages only over a nonempty subset $S_{\mathrm{off}} \subseteq \{0, 1, \dots, 999\}$ of intra-block offsets, writing $\mathrm{score}_{S_{\mathrm{off}}}(w) := \frac{1}{|S_{\mathrm{off}}|} \sum_{r \in S_{\mathrm{off}}} \delta_{w[r : r+10]}$, the exact mixture decomposition
$$\mathrm{score}_{\{0,\dots,999\}}(w) = \frac{|S_{\mathrm{off}}|}{1000}\,\mathrm{score}_{S_{\mathrm{off}}}(w) + \left(1 - \frac{|S_{\mathrm{off}}|}{1000}\right)\mathrm{score}_{\{0,\dots,999\} \setminus S_{\mathrm{off}}}(w)$$
implies for every probability distribution $q$ on aligned blocks:
$$E_{\mathrm{off}}(S_{\mathrm{off}}) := \mathrm{TV}\bigl((\mathrm{score}_{S_{\mathrm{off}}})_\# q,\, (\mathrm{score}_{\{0,\dots,999\}})_\# q\bigr) \le 1 - \frac{|S_{\mathrm{off}}|}{1000}.$$
In our stride-$1$ estimator, $S_{\mathrm{off}} = \{0, \dots, 999\}$, so **$E_{\mathrm{off}} = 0$**.

- **Decisive negative control (even-offset / stride-$2$ phase collapse):** Subsampling at binary stride $d_{\mathrm{str}} = 2$, offset $0$ retains only the $|S_{\mathrm{off}}| = 500$ even offsets $r \in \{0, 2, \dots, 998\}$. Because $2^{2m} \equiv 4^m \equiv 1 \pmod 3$, **every** retained offset satisfies $2^{1000 u + r} \equiv 1 \pmod 3$, collapsing the mod-$3$ projected phase law from $\nu_3 = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ to the single atom $\delta_{1/3}$! At $n = 10$ ($u_{10} = 729 / 1024$), `check_rates.py` certifies that the pure-grid total variation jumps from $\frac{64015}{373248} \approx 0.17150796$ (stride $1$) to $1 - u_{10} = \frac{295}{1024} \approx 0.28808594$ (stride $2$) — an **$\frac{87025}{746496} \ge 0.11657798$ bias** ($> 11.6\times$ our entire $0.01$ budget, falsely pushing $n = 10$ across the 25% threshold!).
- **Decisive negative control (stride-$3$ subgroup index-$3$ loss):** At binary stride $d_{\mathrm{str}} = 3$, $\gcd(k, 3) = 1$ gives super-block length $3000$, yet $\operatorname{ord}_{2187}(2^3) = 1458 / \gcd(1458, 3) = 486$, restricting phases to an index-$3$ subgroup of $(\mathbb{Z}/2187\mathbb{Z})^\times$.

#### Source 3 · Carry and Finite-Series Truncation Collar

For every $0 \le u \le M - 1$, truncating $x_0$ at $R_{\mathrm{ser}} = M + 2$ aligned terms leaves tail
$$0 < 2^{1000 u}(x_0 - x_{0,\le M+2}) = \sum_{r = M+3}^{\infty} \frac{2^{1000 u}}{2^{1000 r} - 1} \le \frac{2^{1000}}{(2^{1000} - 1)^2} \cdot 2^{-2000} < 2^{-2000} < 2^{-1025},$$
since $2^{1000} < (2^{1000} - 1)^2$ and $(M + 3) - u \ge 4 \implies 1000(r - u) \ge 4000$ (in fact $< 2^{-3000}$, a fortiori $< 2^{-2000} < 2^{-1025}$). Adding the depth-$D$ floor loss $0 \le \{2^{1000 u} x_{0,\le M+2}\} - \hat{y}_u < 2^{-1025}$ shows that either $y_u$ and $\hat{y}_u$ lie in the same $[0,1)$ branch with
$$0 \le y_u - \hat{y}_u < 2 \cdot 2^{-1025},$$
or $2^{1000 u} x_{0,\le M+2}$ lies within $2^{-2000}$ below an integer so $y_u \in [0, 2^{-2000})$ and $\hat{y}_u = 1 - 2^{-1025}$, which STILL satisfies $d_{\mathbb{T}}(y_u, \hat{y}_u) < 2 \cdot 2^{-1025}$ and shifts $y_u + a_u/2187 \pmod 1$ by at most $\delta_u \in (-2^{-1025}, 2 \cdot 2^{-1025})$!

Define for each $(a, y) \in H_{\mathrm{aligned}} \times [0,1)$ the **carry-ambiguity indicator** at offset $r$:
$$\mathrm{amb}_r^{(D)}(a, y) := \mathbf{1}\!\left\{\left\{(2^{r+10})\!\left(2^{-D}\lfloor 2^D y\rfloor + \frac{a}{2187}\right)\right\} \in [0, 2 \cdot 2^{r+10-D}) \cup (1 - 2^{r+10-D}, 1)\right\}, \quad \mathrm{Amb}^{(D)}(a, y) := \frac{1}{1000}\sum_{r=0}^{999} \mathrm{amb}_r^{(D)}(a, y).$$
Whenever $\mathrm{amb}_r^{(D)}(a_u, \hat{y}_u) = 0$ (and the analogous exact-block boundary check holds, which is contained in the union arc of total length $3 \cdot 2^{r+10-D} \le 3 \cdot 2^{-16}$), the true $10$-bit word at start $1000 u + r$ of $x$ agrees **identically** with the computable quantized word read from $(a_u, \hat{y}_u)$! Hence the empirical complete-block word distribution $\hat{p}_{10, 1000 M}$ and the computable quantized table $\tilde{p}_{10,M}^{(D)}(v) := \frac{1}{M}\sum_{u=0}^{M-1} F_v^{(D)}(a_u, \hat{y}_u)$ satisfy deterministically:
$$\mathrm{TV}\bigl(\hat{p}_{10, 1000 M},\, \tilde{p}_{10, M}^{(D)}\bigr) \le \widehat{\mathrm{Amb}}_M^{(D)} := \frac{1}{M}\sum_{u=0}^{M-1} \mathrm{Amb}^{(D)}(a_u, \hat{y}_u).$$
By the exact $\gcd(2^{r+10}, 2187) = 1$ coset-grid bijection proved under Source 1 applied to the single union arc of length $3 \cdot 2^{r+10-D} \le 3 \cdot 2^{-16}$, the coset-averaged ambiguity satisfies pointwise for every $y \in [0,1)$ (and hence for every $\mu$):
$$\mathbb{E}_{(a,Y) \sim U_{H_{\mathrm{aligned}}} \otimes \mu}\!\left[\mathrm{Amb}^{(D)}(a, Y)\right] \le 3 \cdot 2^{-16} + \frac{1}{729}.$$
Combining this with the model quantization bias $\mathrm{TV}(p_{10}, p_{10}^{(D)}) \le 2^{-16} + \frac{1}{729}$ gives the **deterministic carry + series-truncation + quantization double collar**:
$$E_{\mathrm{carry+quant}}^{(D=1025)} \le \left(3 \cdot 2^{-16} + \frac{1}{729}\right) + \left(2^{-16} + \frac{1}{729}\right) = 2^{-14} + \frac{2}{729} = \frac{33497}{11943936} \le 0.00280452.$$
*(For comparison, `check_rates.py` also records the continuous bounded-Lipschitz carry-safe envelope collar at $\tilde{\eta} = 2 \cdot 2^{-1025}$, namely $8 \cdot 2^{-16} + \frac{1}{729} = 2^{-13} + \frac{1}{729} \le 0.00149382$, which trades a smaller collar for continuous BL concentration.)*

#### Source 4 · Model Quadrature / Mark-Truncation Width

The limiting value $V_{10}(p_{10})$ is enclosed in $[0.16814175, 0.16954074]$ of width $V_{10}^{\mathrm{hi}} - V_{10}^{\mathrm{lo}} \le 0.00139899$ (`guard = 8`, `cut = 4000`, mesh $1/1458$). Because $\Delta_{10\%}^{(7)} = \min(0.10 - V_9^{\mathrm{hi}}, V_{10}^{\mathrm{lo}} - 0.10) \ge 0.02813522$ already uses the outward endpoints $V_9^{\mathrm{hi}}$ and $V_{10}^{\mathrm{lo}}$, model truncation is **already pre-charged** whenever certifying the 10% crossing via $\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le 0.01$; if one instead estimates the scalar midpoint $\bar{V}_{10} = \frac{1}{2}(V_{10}^{\mathrm{lo}} + V_{10}^{\mathrm{hi}})$, half the width ($\le 0.00069950$) adds linearly.

#### Source 5 · Incomplete Binary-Block and Incomplete Phase-Cycle Remainders

1. **Binary incomplete-block remainder:** By `Phase80LambertObservables.tv_tail_bound`, dropping the final $R_{\mathrm{rem}} = N \bmod 1000 \le 999$ binary starts from $N = 1000 M + R_{\mathrm{rem}}$ changes $\hat{p}_{10,N}$ in total variation by at most
   $$E_{\mathrm{inc\text{-}bin}}(N) \le \frac{N \bmod 1000}{N} \le \frac{999}{N}.$$
2. **Mod-$729$ incomplete phase-cycle remainder:** As $u = 0, 1, \dots, M - 1$ advances, $a_u = 2^{1000 u} \bmod 2187$ cycles strictly periodically through $H_{\mathrm{aligned}}$ with exact period $729$. Thus the empirical phase frequency $\hat{\nu}_{H,M}$ over $M = 729 q + r_{\mathrm{ph}}$ blocks ($0 \le r_{\mathrm{ph}} \le 728$) differs from $U_{H_{\mathrm{aligned}}}$ in total variation by at most
   $$E_{\mathrm{inc\text{-}phase}}(M) = \mathrm{TV}(\hat{\nu}_{H,M}, U_{H_{\mathrm{aligned}}}) \le \frac{M \bmod 729}{M} \le \frac{728}{M}.$$

Putting Sources 1–5 together via the triangle inequality gives, for every $N \ge 1000$ ($M = \lfloor N/1000\rfloor$):
$$\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le \mathrm{TV}\!\left(\tilde{p}_{10,M}^{(D)}, p_{10}^{(D)}\right) + \widehat{\mathrm{Amb}}_M^{(D)} + \left(2^{-16} + \frac{1}{729}\right) + \frac{999}{N}. \tag{2.1}$$

---

### 2.3 Two New Hidden Obstructions Below $10^{12}$ (Why `score` Cannot Be Pulled Out of $\ell^1$)

Before testing sample size $N_0 < 10^{12}$, we prove why **both** existing Phase 80 finite-to-limiting transfer bounds fail across the entire regime $N \le 10^{12}$ even at $(j, n) = (7, 10)$:

#### Proposition 2.1 (Conditional-Bernoulli-Injectivity Obstruction to Raw Cell-TV Below $10^{12}$) — `Paper proof` + `Finite certificate`

Let $Y = \left\{\sum_{i=1}^{\infty} S_i 2^{-i}\right\} \sim \mu$ be the Phase 69 independent Poisson-column model at stretch $k = 1000$, where $S_i = \sum_{m=1}^{P_i} U_{i,m}$ with $P_i \sim \mathrm{Poisson}(1/1000)$ and odd integer marks $U_{i,m} \ge 1$. For any window depth $D \ge 1$, let $W^{(D)} := \lfloor 2^D \{Y + c\} \rfloor \bmod 2^D \in \{0, 1\}^D$ (either unphased with $c \sim \nu_{2187}$ marginalized into $p^{(D)}$ on $\{0,1\}^D$, or jointly phased $(a, W^{(D)}) \in H_{\mathrm{aligned}} \times \{0,1\}^D$). Let
$$p_0 := \mathbb{P}(S_1 = 0) = e^{-1/1000}, \qquad p_1 := \mathbb{P}(S_1 = 1) = \frac{\mathbb{P}(U = 1)}{1000} e^{-1/1000}, \qquad p_{\mathrm{bad}} := 1 - p_0 - p_1, \qquad \tilde{q} := \frac{p_1}{p_0 + p_1}.$$
Then for every integers $0 \le b_{\max} < D$, $e_{\min} := D - b_{\max}$, $1 \le r \le e_{\min}$, and **every** probability measure $\hat{q}_M$ supported on at most $M$ elements:
1. On $\{0, 1\}^D$ (unphased, as on the right-hand side of `Phase80LambertObservables.finite_cc71_tv_transfer` where $D = k L$):
   $$\mathrm{TV}(\hat{q}_M, p^{(D)}) \ge \mathbb{P}\bigl(\mathrm{Bin}(D, p_1) \ge r\bigr) - \mathbb{P}\bigl(\mathrm{Bin}(D, p_{\mathrm{bad}}) > b_{\max}\bigr) - M \cdot \tilde{q}^r (1 - \tilde{q})^{e_{\min} - r}.$$
2. On $H_{\mathrm{aligned}} \times \{0, 1\}^D$ (jointly phased, $|H_{\mathrm{aligned}}| = 729$):
   $$\mathrm{TV}\bigl(\hat{\eta}_M^{(D)}, U_{H_{\mathrm{aligned}}} \otimes \mu^{(D)}\bigr) \ge \mathbb{P}\bigl(\mathrm{Bin}(D, p_1) \ge r\bigr) - \mathbb{P}\bigl(\mathrm{Bin}(D, p_{\mathrm{bad}}) > b_{\max}\bigr) - \frac{M}{729} \cdot \tilde{q}^r (1 - \tilde{q})^{e_{\min} - r}.$$

*Proof.* Define $E := \{1 \le i \le D : S_i \in \{0, 1\}\}$. Because all marks satisfy $U_{i,m} \ge 1$, $S_i = 0 \iff P_i = 0$ and $S_i = 1 \iff (P_i = 1 \wedge U_{i,1} = 1)$; also $S_i = 1 \implies i \in E$, so $R_1 := \#\{i \in E : S_i = 1\} = \#\{1 \le i \le D : S_i = 1\} \sim \mathrm{Bin}(D, p_1)$ while $|E^c| \sim \mathrm{Bin}(D, p_{\mathrm{bad}})$. Condition on $\mathcal{G} := \bigl(E, (S_i)_{i \in \{1,\dots,D\}\setminus E}, (S_i)_{i > D}, c\bigr)$. Conditional on $\mathcal{G}$, the variables $(S_i)_{i \in E}$ are mutually independent $\mathrm{Bernoulli}(\tilde{q})$ variables, and
$$\lfloor 2^D (Y + c) \rfloor = \sum_{i \in E} S_i 2^{D - i} + C(\mathcal{G}), \qquad C(\mathcal{G}) := \sum_{i \in \{1,\dots,D\}\setminus E} S_i 2^{D - i} + \left\lfloor \sum_{i > D} S_i 2^{D - i} + 2^D c \right\rfloor \in \mathbb{Z},$$
because $\sum_{i \le D} S_i 2^{D-i}$ is an integer. For fixed $\mathcal{G}$, the map $\{0,1\}^E \to \mathbb{Z}/2^D\mathbb{Z}$, $(s_i)_{i \in E} \mapsto (\sum_{i \in E} s_i 2^{D-i} + C(\mathcal{G})) \bmod 2^D$, is **strictly injective** (distinct bit assignments on $E \subseteq \{1,\dots,D\}$ differ in $[0, 2^D - 1]$). Hence on the $\mathcal{G}$-measurable cylinder $|E| = e \ge e_{\min}$, every word $w \in \{0, 1\}^D$ realized with $R_1 = r' \ge r$ corresponds to at most one configuration $(s_i)_{i \in E}$ with $\sum_{i \in E} s_i = r' \ge r$. Because $0 < \tilde{q} < \frac{1}{2} < 1 - \tilde{q} < 1$, both $(\tilde{q}/(1-\tilde{q}))^{r'-r} \le 1$ ($r' \ge r$) and $(1-\tilde{q})^{e-r} \le (1-\tilde{q})^{e_{\min}-r}$ ($e \ge e_{\min}$) hold, so its conditional probability satisfies
$$\tilde{q}^{r'}(1 - \tilde{q})^{e - r'} = \tilde{q}^r (1 - \tilde{q})^{e - r}\!\left(\frac{\tilde{q}}{1 - \tilde{q}}\right)^{r' - r} \le \tilde{q}^r (1 - \tilde{q})^{e_{\min} - r}.$$
Taking expectations over $\mathcal{G}$ (or conditioning on $a \in H_{\mathrm{aligned}}$ first, contributing factor $1/729$) shows that on the support $S_{\hat{q}_M}$ of size $|S_{\hat{q}_M}| \le M$, the target measure assigns probability at most $M \cdot \tilde{q}^r (1 - \tilde{q})^{e_{\min} - r}$ (unphased) or $\frac{M}{729}\tilde{q}^r (1 - \tilde{q})^{e_{\min} - r}$ (phased) to the intersection of $S_{\hat{q}_M}$ with $\{|E| \ge e_{\min},\, R_1 \ge r\}$, while $\hat{q}_M(S_{\hat{q}_M}^c) = 0$. Subtracting yields claims 1 and 2. $\square$

Evaluating Proposition 2.1 at the budget ceiling $N \le 10^{12}$ ($M \le 10^9$) in `check_rates.py` Section 3 certifies:
- **Obstruction 1a (Unphased `finite_cc71_tv_transfer` RHS at $k = 1000, L = 2 \implies D = 2000$):** For **every** real $x \in \mathbb{R}$ and **every** $N \le 10^{12}$,
  $$\frac{1}{2}\sum_{w \in \{0,1\}^{2000}} \bigl|\mathrm{wordFreq}(2^{1000}, 2, x, w, \lfloor N/1000\rfloor) - p(w)\bigr| \ge 0.050679 > 0.01 \qquad (r = 4).$$
  Thus **no proof factoring through `score_l1` on the RHS of `finite_cc71_tv_transfer` can ever certify accuracy $0.01$ below $10^{12}$** — even if $x$ were an ideal random oracle!
- **Obstruction 1b (Phased joint cell-TV on $(\mathbb{Z}/729\mathbb{Z}) \times \{0,1\}^D$):** For **every** $N \le 10^{12}$ ($M \le 10^9$), joint cell-TV is $\ge 0.034285 > 0.01$ at $D = 1025$ ($r = 3$), $\ge 0.192688$ at $D = 2000$ ($r = 2$), and $\ge 0.950790$ at $D = 10000$ ($r = 2$).
- **Obstruction 2 ($W_1$-smoothing square-root penalty):** Applying `CC-72` Proposition 2.1, $\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le 2^{(10+3)/2}\sqrt{W_1} + \frac{2}{2187} \le 0.01$, forces
  $$W_1 \le \frac{(0.01 - 2/2187)^2}{2^{13}} \le 1.0076 \times 10^{-8}.$$
  Even under an optimal $W_1 = \frac{1}{4\sqrt{N}}$ fluctuation law on $\mathbb{T}$, reaching $W_1 \le 1.0076 \times 10^{-8}$ requires $N \ge 615{,}550{,}329{,}780{,}259 \approx 6.16 \times 10^{14} > 10^{12}$.

**Resolution:** Keep `score` **inside** the $\ell^1$ sum over the $2^{10} = 1024$ target $10$-bit words (`pushed_cc71_tv_transfer`), so concentration takes place on $1024$ coordinates rather than $2^{2000}$ cells or $\sqrt{W_1}$!

---

### 2.4 Strict Three-Regime Separation: (a) Model Rate vs (b) Conditional Premise vs (c) Unconditional `Open` + Ringer Audit

#### Regime (a) · Feasible All-Prefix Sample Size $N_0 = 5 \times 10^{10} < 10^{12}$ Assuming Model Rate (`Paper proof` + `Finite certificate`)

Assume the Phase 69 block model: independent block draws $Y_0, Y_1, \dots \stackrel{\text{i.i.d.}}{\sim} \mu$ paired with the deterministic mod-$729$ phase cycle $a_u = 2^{1000 u} \bmod 2187$. Fix $M_0 := 5 \times 10^7$, so **$N_0 := 1000 M_0 = 5 \times 10^{10} < 10^{12}$** (twenty times below the $10^{12}$ cap). For every $M \ge M_0$:

1. **Expected pushed-table TV via Cauchy–Schwarz:** Let $\mu_{M}(v) := \frac{1}{M}\sum_{u=0}^{M-1} \mathbb{E}[F_v^{(D)}(a_u, Y_u)]$. By independence across $u$ and $\sum_{v=0}^{1023} F_v^{(D)}(a_u, Y_u) = 1$ ($F_v^{(D)} \in [0, 1]$), $\sum_{v=0}^{1023} \operatorname{Var}(F_v^{(D)}(a_u, Y_u)) \le \sum_{v=0}^{1023} \mathbb{E}[F_v^{(D)}(a_u, Y_u)] = 1$, so Cauchy–Schwarz gives
   $$\mathbb{E}\!\left[\mathrm{TV}\bigl(\tilde{p}_{10,M}^{(D)}, \mu_M\bigr)\right] = \frac{1}{2}\sum_{v=0}^{1023} \mathbb{E}\bigl|\tilde{p}_{10,M}^{(D)}(v) - \mu_M(v)\bigr| \le \frac{1}{2}\sqrt{1024 \cdot \frac{1}{M}} = \frac{16}{\sqrt{M}} \le \frac{16}{\sqrt{5 \times 10^7}} \le 0.00226275.$$
2. **Phase-cycle bias between $\mu_M$ and $p_{10}^{(D)}$:** Because $a_u$ completes $\lfloor M / 729 \rfloor$ exact periods of $H_{\mathrm{aligned}}$ with remainder $M \bmod 729 \le 728$, $\mathrm{TV}(\mu_M, p_{10}^{(D)}) \le \frac{728}{M} \le \frac{728}{5 \times 10^7} = 0.00001456$.
3. **All-prefix McDiarmid + Hoeffding union bound over EVERY $M \ge M_0$:** Changing one coordinate $Y_u$ changes the vector $(F_v^{(D)}(a_u, Y_u))_{v < 1024}$ in $\ell^1$ by at most $2$, hence changes $\mathrm{TV}(\tilde{p}_{10,M}^{(D)}, \mu_M)$ by at most $1/M$. By McDiarmid's bounded-differences inequality with $t_{\mathrm{mc}} := \frac{1}{400} = 0.0025$, for each $M \ge M_0$,
   $$\mathbb{P}\!\left(\mathrm{TV}(\tilde{p}_{10,M}^{(D)}, \mu_M) - \mathbb{E}[\mathrm{TV}] \ge \frac{1}{400}\right) \le \exp\!\left(-2 M t_{\mathrm{mc}}^2\right) = \exp\!\left(-\frac{M}{80{,}000}\right).$$
   Similarly, decomposing $M = 729 q + r_{\mathrm{ph}}$ ($0 \le r_{\mathrm{ph}} \le 728$) into $q$ complete phase periods and $r_{\mathrm{ph}}$ remainder blocks (where $\mathrm{Amb}^{(D)} \le 1$) gives $\mathbb{E}[\widehat{\mathrm{Amb}}_M^{(D)}] \le \bigl(3 \cdot 2^{-16} + \frac{1}{729}\bigr) + \frac{728}{M}$, and by Hoeffding's inequality with $t_{\mathrm{amb}} := \frac{1}{500} = 0.0020$,
   $$\mathbb{P}\!\left(\widehat{\mathrm{Amb}}_M^{(D)} - \mathbb{E}[\widehat{\mathrm{Amb}}_M^{(D)}] \ge \frac{1}{500}\right) \le \exp\!\left(-2 M t_{\mathrm{amb}}^2\right) = \exp\!\left(-\frac{M}{125{,}000}\right).$$
   Summing the geometric tails over **all $M \ge 5 \times 10^7$** (`check_rates.py` Section 3):
   $$\sum_{M = 5\times 10^7}^{\infty} \left(e^{-M/80000} + e^{-M/125000}\right) \le 2.396 \times 10^{-169},$$
   with simultaneous all-prefix total error for **every $N \ge 5 \times 10^{10}$**:
   $$\mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le 0.00280452 + 2(0.00001456) + 0.00226275 + 0.00250000 + 0.00200000 + 0.00000002 = 0.00959641 < 0.01.$$

#### Regime (b) · Rate Conditional on an Explicit Effective Equidistribution Premise (`Conditional`)

Because $x_0 = E(2^{1000})$ is deterministic, turning (2.1) into a deterministic arithmetic theorem requires an explicit pushed-score + boundary-ambiguity equidistribution premise:

- **Premise $\mathsf{EffPush}(M_0^{\mathrm{push}}, \varepsilon_{\mathrm{eq}}, \varepsilon_{\mathrm{amb}})$:** For all $M \ge M_0^{\mathrm{push}}$, the deterministic depth-$1025$ truncated orbit $(a_u, \hat{y}_u)_{0 \le u < M}$ satisfies
  $$\mathrm{TV}\!\left(\tilde{p}_{10,M}^{(1025)}, p_{10}^{(1025)}\right) \le \varepsilon_{\mathrm{eq}} \qquad \text{and} \qquad \widehat{\mathrm{Amb}}_M^{(1025)} - \left(3 \cdot 2^{-16} + \frac{1}{729}\right) \le \varepsilon_{\mathrm{amb}}.$$
- **Conditional deduction (`Conditional`):** Under $\mathsf{EffPush}(M_0^{\mathrm{push}}, \varepsilon_{\mathrm{eq}}, \varepsilon_{\mathrm{amb}})$ with $\varepsilon_{\mathrm{eq}} + \varepsilon_{\mathrm{amb}} \le 0.006$ and $\varepsilon_{\mathrm{inc}} = 0.001$ ($N_{\mathrm{rem}} = \lceil 999 / 0.001 \rceil = 999{,}000$), setting $N_0 := \max(1000 M_0^{\mathrm{push}}, 999{,}000)$ gives
  $$\forall N \ge N_0, \qquad \mathrm{TV}(\hat{p}_{10,N}, p_{10}) \le \frac{33497}{11943936} + 0.006 + 0.001 \le 0.00980452 < 0.01,$$
  which lies below $10^{12}$ whenever $M_0^{\mathrm{push}}(0.006) < 10^9$.

#### Regime (c) · Unconditional Status (`Open`), Primary-Source Ringer Audit, and Delayed-Convergence Control

1. **Online primary-source recheck of `ringer-2026` (as of 20 December 2026):**
   - **Hexagon preprint:** `https://hexagon.org/abs/2612.01141v1` (Stefan Ringer, *Binary Digits of the Erdős–Borwein Constant and Multiplicative Independence of Lambert Series*, posted 10 December 2026; PDF SHA-256 `06c876abc267bcca5d74d520fce421464077db5432a3253a829be6d61201711c`). Querying `2612.01141v2` on Hexagon returns **HTTP 404**.
   - **arXiv / Crossref / GitHub checks:** `arXiv:2612.01141` is an unrelated paper (*LAIF: Autoresearch for the Rest of Us...*). Crossref title/author queries return **zero journal or proceedings publications**. Companion GitHub repository `StefanRinger/erdos-borwein-lambert-digits` remains at its sole initial commit `c71cbfc0124c4b0a50bb669d94f092af56ac11f6`. Thus `ringer-2026` remains **`review_status = "preprint"` at `v1`**.
2. **Direct LaTeX source audit of why Ringer provides zero binary rate (and is vacuous at $X \le 10^{12}$):**
   - In `sections/integer_word_rates.tex` lines 242–307, Theorem 7.1 (`\label{thm:rate}`) proves a triple-logarithmic word rate $O((\log\log\log N)^{-0.0264})$ **exclusively** for base-$g$ expansions of $\mathcal{L}_b(1)$ when $\log g / \log b \notin \mathbb{Q}$ (nonresonant multiplicatively independent bases), explicitly requiring $\mu = \log\log N \ge 10^4$ ($N \ge \exp(\exp(10^4))$) at line 284 and stating at line 306 that this rate excludes the resonant binary law.
   - In `sections/binary_digit_laws.tex` lines 163–166, Theorem 3.6 (`\label{thm:res-digits}`) states verbatim: *"No effective rate of convergence is proved."* Its proof depends on two unquantified iterated limits — $X \to \infty$ followed by $\varepsilon(y, k) \downarrow 0$ in `sections/correlation.tex` lines 438–440, and $Y \to \infty$ followed by $R \to \infty$ in `sections/binary_digit_laws.tex` lines 591–592 — together with the **ineffective Siegel–Walfisz constant** in `sections/two_point_estimate.tex` lines 56–59 (`Theorem E.1`).
   - Even ignoring Siegel–Walfisz ineffectiveness, at any scale $X \le 10^{12}$ (`check_rates.py` Section 3): Theorem E.1 (`two_point_estimate.tex` lines 119–123, 439) sets $A_0 \ge 1000$, $W \ge 10$, $\tau = \frac{1}{1200 W} \le \frac{1}{12000}$, and requires $L^{A_0} \le \frac{\log X}{3} < 10 < 2^{1000}$, forcing $L < 2$ and hence **$J = \lfloor \tau \log L \rfloor = 0$ (zero sieve scales — completely vacuous)**; meanwhile Proposition 3.4 (`binary_digit_laws.tex` lines 116–128) sets $\lambda = \log\log X \in (3, 4)$, $L_0 = \lambda^{1/4} < \sqrt{2}$, and $w = \lceil (\log\lambda)^2 \rceil \ge 2$, so the low-frequency cap error ratio satisfies **$w / L_0 > \sqrt{2} \ge 1.4142 > 1$** (trivial $> 100\%$ error).
3. **Decisive delayed-convergence / tail-freedom control at $H = 10^{12}$:** Because finite prefix computation up to $N = 10^{12}$ inspects only the first $\approx 10^{12}$ bits, adding a tiny tail perturbation (or considering $x_H := 2^{-H}/3$ at $H = 10^{12}$, whose limiting orbit law is $\nu_3 = \frac{1}{2}(\delta_{1/3} + \delta_{2/3})$ with zero model error) keeps all $N = 10^{12}$ iterates inside $(0, 1/6]$, forcing $1$-bit TV $\ge 1/2$, $W_1(\hat{\mu}_H, \nu_3) \ge 1/4$, and $d_{\mathrm{BL}}(\hat{\mu}_H, \nu_3) \ge 3/16$ (certified via the $1$-Lipschitz test function $f(y) = \min(\frac{1}{3}, d_{\mathbb{T}}(y, [0, \frac{1}{6}]))$ in `check_rates.py` Section 3). Hence **no finite prefix computation up to $10^{12}$ can substitute for an unconditional arithmetic equidistribution theorem (`Open`)**.

---

## 3. G2 · Deep Primary-Source Audit of Ding–Li–Zhang (`arXiv:2612.11137v2`) and One-Sided Predecessor (`OpenAI2026`) for `GF-596` §4

### 3.1 Primary-Source Status, Version Diff, and Metadata Audit (Checked 20 December 2026)

| Source key | Exact identifier & dates | Exact authors in primary `.tex` | Review status (20 Dec 2026) | Source SHA-256 & version checks |
| --- | --- | --- | --- | --- |
| `ding-li-zhang-2026` | `arXiv:2612.11137v2` (`v1`: `2026-12-07T13:58:43Z`; `v2`: `2026-12-14T10:49:18Z`, 37 pp., `v2.tex` 3,199 lines) | **Yuchen Ding**, **Huixi Li** (`lihuixi@nankai.edu.cn`), **Zihan Zhang** | **`preprint`** (unrefereed; `v3` = HTTP 404; 0 Crossref journal hits; arXiv DOI `10.48550/arXiv.2612.11137` only) | `v1` (`v18.tex`): `4279c3f815fd47e60ef96e02c7dd1e039b66781569e72e7ce2abbd2ca0fd879b`; `v2` (`v2.tex`): `1ca6cf343f833ef5db3f710dc595d14ae4b457f8aab9e5bcd3be2aa2c3aa1bb2` |
| `OpenAI2026` (one-sided predecessor) | *Positive lower density of large prime gaps*, 25 Sep 2026, 19 pp., `github.com/openai/math` commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a` | OpenAI (`main.tex` / 5 section files + companion Lean Family `026`) | **`unrefereed-preprint`** (repository preprint; 0 Crossref journal hits; external Lean files not imported/replayed here) | `main.pdf`: `7a4a37fa92b30f4e9749ed16a6e8d715eb98ab0c0332cc5061ac6b2a067009ed` |

- **Exact `v1` $\to$ `v2` diff of `arXiv:2612.11137`:** Line-by-line comparison of `v18.tex` (`v1`) and `v2.tex` (`v2`) confirms **zero changes** to Theorem 1.4 or any formula/proof in §§2–7; only three lines changed (an introduction citation/phrasing edit, an acknowledgment line, and a bibliography entry).
- **AI Use Disclosure in `v2.tex` (lines 3063–3070, p. 36):** The authors explicitly disclose using ChatGPT during proof exploration/drafting while stating they checked all mathematical details. Per `AGENTS.md`, neither AI-assisted drafting nor our cross-model audit constitutes independent human peer review.
- **Metadata catch for Wave 4 coordinator (no shared-file edit made here):** `v2.tex` lines 38–39 and arXiv `/abs/2612.11137` identify the second author as **Huixi Li** (School of Mathematical Sciences, Nankai University), whereas `docs/data/external-inputs.toml` line 541 currently lists `"Hongze Li"`. Wave 4 should update that author string during shared-file integration.

---

### 3.2 Audit of Gap Orientation, Log Normalization, Quantifiers, Double-Counting Control, and Dyadic-Shell Sharpening

1. **Exact statement, gap orientation, and logarithm base (`v2.tex` lines 134–143):**
   Ding–Li–Zhang Theorem 1.4 states: *For every $C > 0$, there exists a constant $c(C) > 0$ such that for all sufficiently large $X$, there are at least $c(C) X / \log X$ primes $p_n \in (X, 2X]$ satisfying*
   $$p_n - p_{n-1} > C \log p_n \qquad \text{and} \qquad p_{n+1} - p_n > C \log p_n.$$
   - **Logarithm normalization:** Throughout `v2.tex` (e.g., PNT $\sum_{p \le y} 1 \sim y / \log y$ in Lemma 5.1 line 2067, $\log X$ in §7.3 lines 2956–3035) and OpenAI `01-introduction.tex` line 27, $\log$ denotes the **natural logarithm** ($\ln$). Since base-$2$ block length satisfies $k_2(p_m) = \lfloor \log_2 p_m \rfloor + 1 \le \frac{\log p_m}{\log 2} + 1$, at $C = 2$ every prime $p_m$ satisfying $p_{m+1} - p_m > 2 \log p_m$ has binary gap excess
     $$(p_{m+1} - p_m) - (k_2(p_m) + 1) > \left(2 - \frac{1}{\log 2}\right)\log p_m - 2, \qquad 2 - \frac{1}{\log 2} \in [0.557304959111,\, 0.557304959112].$$
   - **Orientation & why `GF-596` §4.4 rightly drops the left gap:** In `Phase80PrimeOrder.monotone_intervals_uncovered_card_eq`, each prime $p_m$ ($0 \le m < M(X) = \pi(X)$, zero-indexed so $p_m$ is the $(m+1)$-st prime) covers $[p_m - k_2(p_m) + 1,\, p_m]$, and the $m$-th inter-block gap expression `(lo (m+1) - 1 - hi m)` equals $(p_{m+1} - k_2(p_{m+1})) - p_m \ge (p_{m+1} - p_m) - (k_2(p_m) + 1) - 1$ (since $k_2(p_{m+1}) \le k_2(p_m) + 1$ whenever $p_{m+1} < 2 p_m$, or directly $(p_{m+1} - p_m) - k_2(p_{m+1})$ where $k_2(p_{m+1}) \le \frac{\log p_{m+1}}{\log 2} + 1$; note `GF-596` (3.2)–(4.5) indexes gap $m$ by $[p_m + 1, p_{m+1} - k_2(p_{m+1})]$, where $p_{m+1} \in (X/2, 2X]$ has $\log p_{m+1} = \log X + O(1)$ so $k_2(p_{m+1}) - k_2(p_m) \in \{0, 1\}$, an $O(1)$ per-prime term absorbed identically into `- 2` / $o(X)$!).
   - **Decisive double-counting negative control (`check_rates.py` Section 4):** Could one instead sum *both* left and right gaps of Theorem 1.4 over all $p_n \in \mathcal{Q}_2(Y)$ to double $c_{\mathrm{DLZ}}$? **NO!** Whenever two consecutive primes $p_n, p_{n+1}$ both belong to $\mathcal{Q}_2(Y)$, the shared interior gap $(p_n, p_{n+1})$ is the right gap of $p_n$ *and* the left gap of $p_{n+1}$. On the actual consecutive prime quadruple $(69557, 69593, 69623, 69653)$ (gaps $36, 30, 30$; $k_2(p) + 1 = 18$ for all four; both interior primes $69593$ and $69623$ satisfy $\min(g_{\mathrm{left}}, g_{\mathrm{right}}) = 30 > 2 \log(69623) \approx 22.30$), the true 3-gap pure excess is $18 + 12 + 12 = 42$, the right-gap-only sum over $\{69593, 69623\}$ is $12 + 12 = 24 \le 42$ (valid lower bound), whereas the naive two-sided sum is $(18 + 12) + (12 + 12) = 54 > 42$ (**strict overcount**).
   - **Real-$X$ quantifier check:** In `v2.tex` §7.3 lines 3025–3035, DLZ prove the bound first for integer parameters and explicitly pass to arbitrary real $X \ge X_2(C)$ by dyadic shrinking/rounding. Substituting $Y = X/2 \ge X_2(2)$ (`GF-596` §4.4 sets $Y_2 := X_2(2)$ so $X \ge 2 Y_2 \implies Y \ge Y_2$) places every $p_m \in (Y, 2Y] = (X/2, X]$ inside $\{p_1, \dots, p_{\pi(X)}\}$, and because $p_{\pi(X)+1} > X$, its right gap $(p_m, p_{m+1})$ is an interior gap of $p_1 < \dots < p_{\pi(X)+1}$ (with at most one boundary prime $p_{\pi(X)}$ whose interval $I_{\pi(X)+1}$ starts near $p_{\pi(X)+1} > X$, handled identically by the final term `N - hi (M - 1)` of `monotone_intervals_uncovered_card_eq`).

2. **Multi-shell dyadic-sum sharpening ($c_{\mathrm{DLZ}} \to 2 c_{\mathrm{DLZ}}$) and independent one-sided deduction from OpenAI Theorem 1.1:**
   - **Multi-shell dyadic sum:** `GF-596` §4.4 used only $R = 1$ shell $(X/2, X]$, paying factor $\frac{1}{2}$ because $Y = X/2$. For any fixed integer $R \ge 1$ and $X \ge 2^R X_2(2)$, the $R$ dyadic shells $\mathcal{S}_r := (X/2^r, X/2^{r-1}]$ ($1 \le r \le R$) are **pairwise disjoint** subsets of $(0, X]$. On shell $r$, DLZ Theorem 1.4 gives $\ge \frac{c(2)(X/2^r)}{\log(X/2^r)}$ primes with right gap $> 2 \log p_m \ge 2 \log(X/2^r)$, and dividing each shell's $\log(X/2^r)$ factor cancels $\log(X/2^r)$ cleanly! Summing $r = 1, \dots, R$ gives uncovered sites in $[1, X]$ at least
     $$\sum_{r=1}^{R} \frac{c(2) X}{2^r \log(X/2^r)} \left[\left(2 - \frac{1}{\log 2}\right)\log(X/2^r) - O(1)\right] = (1 - 2^{-R})\,c(2)\!\left(2 - \frac{1}{\log 2}\right) X - O_R\!\left(\frac{X}{\log X}\right).$$
     Dividing by $X$, taking $\liminf_{X \to \infty}$, and then letting $R \to \infty$ removes the $\frac{1}{2}$ loss completely: $\underline{\delta}_2^{\mathrm{uncov}} \ge c(2)\bigl(2 - \frac{1}{\log 2}\bigr) = 2 c_{\mathrm{DLZ}}$.
   - **One-sided sufficiency (`OpenAI2026` Theorem 1.1):** Because `GF-596` §4.4 only ever uses the **right** gap $p_{m+1} - p_m > 2 \log p_m$, DLZ's two-sided isolation is strictly stronger than needed. OpenAI `01-introduction.tex` Theorem 1.1 (`lines 25–30`) gives initial-segment index density $\#\{1 \le n \le N : p_{n+1} - p_n > 2 \log p_n\} \ge c_{\mathrm{OAI}}(2) N$ for all large $N$. Applying this at $N = \pi(X) \sim X / \log X$ and discarding at most $\lfloor c_{\mathrm{OAI}}(2) N / 2 \rfloor$ indices with $n \le c_{\mathrm{OAI}}(2) N / 2$ guarantees at least $\frac{1}{2} c_{\mathrm{OAI}}(2) N$ remaining primes with $p_n \ge p_{\lceil c_{\mathrm{OAI}}(2) N / 2 \rceil} \gg X$ ($\log p_n = \log X - O(1)$), directly yielding $\underline{\delta}_2^{\mathrm{uncov}} \ge \frac{c_{\mathrm{OAI}}(2)}{2}\bigl(2 - \frac{1}{\log 2}\bigr) > 0$.

---

### 3.3 Section-by-Section Proof Walkthrough of `arXiv:2612.11137v2` (§§2–7) and Earliest Non-Elementary Sieve Step

Theorem 1.4 (`v2.tex` §7.3, lines 2956–3035; note §6 and §§7.1–7.2 treat $k$-tuple chains Theorems 1.1–1.3 and are not needed for Theorem 1.4) proceeds through six stages:

1. **§§2.1–2.2 (Elementary smooth simplex calculus — `v2.tex` lines 250–615):** Fix divisor-support budget $\tau := \frac{1}{16}$ (`line 1138`) and large integer dimension $k$. Construct smooth compactly supported profiles $f_j : \mathbb{R}_{\ge 0}^j \to \mathbb{R}$ ($j \in \{k-1, k\}$) supported on $\Delta_j(\tau) = \{t \in \mathbb{R}_{\ge 0}^j : \sum_{i=1}^j t_i < \tau\}$ with alternating-sign interaction, and cumulative upper-tail integrals $F_j(t_1, \dots, t_j) = \int_{t_1}^\infty \cdots \int_{t_j}^\infty f_j(u)\,du$ (`Lemma 2.1`–`Lemma 2.4`). Pure real analysis.
2. **§3.1 (Elementary prime-coordinate deletion — `Lemma 3.1`, `v2.tex` lines 740–795):** Define the alternating adjacent-dimension Maynard–Tao weight
   $$Z(n) := \sum_{\substack{d_1,\dots,d_k \\ p \mid d_i \implies p > w}} \mu(d_1)\cdots\mu(d_k) f_k\!\left(\frac{\log d_1}{\log X}, \dots, \frac{\log d_k}{\log X}\right) \mathbf{1}_{d_i \mid (n + a_i)\,\forall i} - (\text{analogous }(k-1)\text{-dimensional term}),$$
   over shifts $a_i \in \mathcal{I}_h := \{-h, \dots, -1, 1, \dots, h\}$ ($0 \notin \mathcal{I}_h$, $w = \log\log X$). **Key elementary trick (`Lemma 3.1`):** If $n + a$ is **prime** and $n + a > X^\tau$, then every divisor $d \mid (n + a)$ appearing in $f_j$ satisfies $\log d < \tau \log X < \log(n + a)$, forcing **$d = 1$**! Thus deleting shift $a$ from the tuple leaves $Z(n) = Z_{\hat{a}}(n)$ unchanged whenever $n + a > X^\tau$ is prime.
3. **§§3.3–3.4 (Elementary face-vanishing orthogonality and Cauchy–Schwarz — `Proposition 3.2` & `Lemma 3.3`, `v2.tex` lines 880–1130):** On the continuum integrals, whenever coordinate $a$ is deleted ($t_a = 0$), the alternating $(k, k-1)$ cancellation makes the mixed correlation between $Z(n)$ and $Z_{\hat{a}}(n)$ vanish to leading order (`Proposition 3.2`), while `Lemma 3.3` constructs $W$ with $\mathbb{E}[W] = 1$, $M_C = \mathbb{E}[W^2] \ge 1$, and Cauchy–Schwarz lower bound $\ge \frac{1}{4 M_C}$ (`lines 1095–1125`). Pure finite-dimensional calculus/algebra.
4. **§5.1 (Classical PNT + Mertens singular-series average — `Lemma 5.1`, `v2.tex` lines 1995–2145):** Evaluates the pinned singular-series sum $\sum_{a \in \mathcal{I}_h} \mathfrak{S}(\{0, a\})$ over the punctured two-sided neighborhood $\mathcal{I}_h = [-h, h] \setminus \{0\}$ using only the Prime Number Theorem with classical error term and Mertens's product theorem (`lines 2065–2120`).
5. **§5.2 (EARLIEST UNPROVED / NON-ELEMENTARY ANALYTIC SIEVE STEP — `Proposition 5.2`, `v2.tex` lines 2146–2310):**
   Evaluates the prime-centered mixed divisor-sum correlations
   $$\sum_{X < n \le 2X} \vartheta(n) \prod_{r=1}^{m} \mathbf{1}_{d_r \mid (n + b_r)}$$
   for $m \in \{2, 4\}$ (governing $\sum_{X < n \le 2X} \vartheta(n) Z(n)^2$, $\sum_{X < n \le 2X} \vartheta(n) Z(n)^4$, and the shifted prime-neighbor sums $\sum_{a \in \mathcal{I}_h} \sum_{X < n \le 2X} \vartheta(n+a) Z_{\hat{a}}(n)^2$). Crucially, DLZ avoid the intractable two-prime correlation $\sum_n \vartheta(n)\vartheta(n+a) Z_{\hat{a}}(n)^2$ by bounding $\vartheta(n) \le \log(2X)$ on non-isolated primes $n \in (X, 2X]$ having a prime neighbor $n + a$ ($a \in \mathcal{I}_h$) and controlling the positive-weight payoff against the prime-centered fourth moment $\sum_{X < n \le 2X} \vartheta(n) Z(n)^4$ (`v2.tex` §7.3 lines 2965–3005). This explains the exact support-budget shift from OpenAI's $\tau = \frac{1}{8}$ to DLZ's $\tau = \frac{1}{16}$ (`check_rates.py` Section 4):
   - In OpenAI (`sections/03-moments.tex`, $\tau = \frac{1}{8}$), the 4th moment $\sum_{m \in (X,2X]} Z(m)^4$ and 6-factor detector average over **all integers $m$** (unmarked, $\delta = 0$), requiring only divisor product $< X^1$ ($4\tau = \frac{1}{2} < 1$, $6\tau = \frac{3}{4} < 1$), while only the 2-factor prime sum $\sum_m \vartheta(m+b) Z_{\hat{b}}(m)^2$ is prime-marked ($2\tau = \frac{1}{4} < \frac{1}{2}$).
   - In DLZ (`v2.tex` §5.2 & §7.3, $\tau = \frac{1}{16}$), the base measure is **primes $p_n \in (X, 2X]$** ($\vartheta(n)$-weighted), so the **4th moment $\sum_{X < n \le 2X} \vartheta(n) Z(n)^4$** is **prime-marked ($\delta = 1$ with 4 divisor factors)**. At $\tau = \frac{1}{8}$, $4\tau = \frac{1}{2}$ violates strict Bombieri–Vinogradov level $< \frac{1}{2}$; halving to $\tau = \frac{1}{16}$ places the marked 4th moment at modulus $X^{4\tau} = X^{1/4} < X^{1/2}$.
   - **Exact unproved external inputs inside §5.2 Proposition 5.2:**
     1. **Bombieri–Vinogradov theorem** (`v2.tex` lines 2163–2170), cited without proof to replace $\sum_{X < n \le 2X,\, n \equiv n_0 \pmod q} \vartheta(n)$ by $\frac{X}{\varphi(q)}$ up to $O_A(X (\log X)^{-A})$ summed over $q \le X^{1/4} \ll X^{1/2 - \varepsilon}$. *(Subtlety noted: DLZ state this directly for $\vartheta$ in 7 lines, compressing the prime-power $p^k$ ($k \ge 2$) removal $\psi \to \vartheta$ that OpenAI `03-moments.tex` Lemma 5.2 writes out explicitly via Bombieri–Friedlander–Iwaniec 1986; the unwritten bound holds because $\sum_{q \le X^{1/4}} \mu^2(q) 4^{\omega(q)} \sum_{p^k \le 2X,\, k \ge 2,\, p^k \equiv n_0 \pmod q} \log p \le \sum_{p^k \le 2X,\, k \ge 2} (\log p)\,\tau_5(|p^k - n_0|) \ll X^{1/2 + o(1)} \ll X (\log X)^{-A}$ when $p^k \ne n_0$.)*
     2. **Multidimensional Schwartz–Fourier inversion & $\zeta(1+z) = z^{-1}(1 + O(|z|))$ Euler-product contour/pole separation** (`v2.tex` §§4.2 & 5.2, lines 1394–1477, 1825–1921, 2219–2295, following Green–Tao 2010 Appendix D).
6. **§7.3 (Assembly of Theorem 1.4 — `v2.tex` lines 2956–3035):** Sets $h = \lceil (C+1)\log X \rceil$ (so $h > C \log(2X) \ge C \log p_n$ for all $p_n \in (X, 2X]$), combines Proposition 5.2 ($m = 2, 4$) with Lemma 5.1 and Lemma 3.3 via Cauchy–Schwarz, converts $\vartheta$-weight $\log p_n \le \log(2X)$ to prime count, and extends to all real $X \ge X_2(C)$.

---

### 3.4 Dependency Intactness and Strict Scope Separation (`T_2` Full vs Simple Nonnormality vs `P_2`, `R_2`)

1. **Reading and auditing the preprint leaves the external dependency intact:**
   Neither reading Theorem 1.4 nor walking through §§2–7 in `v2.tex` (or `OpenAI2026`) discharges the unformalized analytic sieve inputs (Bombieri–Vinogradov, PNT with error term, Mertens, multidimensional $\zeta(1+z)$ Fourier–Mellin pole analysis) or replaces independent human peer review. Accordingly, `GF-596` §4.4 remains **`Conditional` on `External input` (`ding-li-zhang-2026`, `preprint`)**.
2. **Full binary nonnormality of $T_2$ vs simple binary nonnormality of $T_2$:**
   - Under `ding-li-zhang-2026` Theorem 1.4 (or `OpenAI2026` Theorem 1.1), $\underline{\delta}_2^{\mathrm{uncov}} > 0$ implies $D^-(T_2) = 1$ and strict frequency excess of arbitrary-length zero runs `0^L` (`GF-593` Corollary 3.3), hence **full base-$2$ nonnormality** of the pure-span constant $T_2$.
   - It does **not** establish **simple base-$2$ nonnormality** of $T_2$: proving $1$-bit bias from uncovered zero sites alone would require $\underline{\delta}_2^{\mathrm{uncov}} > \frac{1}{2}$, whereas DLZ Lemma 3.3 has $M_C = \mathbb{E}[W^2] \ge (\mathbb{E}[W])^2 = 1 \implies c(2) \le \frac{1}{4 M_C} \le \frac{1}{4}$, which caps `GF-596`'s constant at $c_{\mathrm{DLZ}} \le 0.069664$ and even our multi-shell constant at $2 c_{\mathrm{DLZ}} \le 0.139327 \ll \frac{1}{2}$.
   - **Unconditional separating witness (`check_rates.py` Section 4):** The periodic binary expansion $w_{\mathrm{sep}} = (000010111011)^\infty$ (period $12$) has exact single-bit frequencies $(\frac{6}{12}, \frac{6}{12}) = (\frac{1}{2}, \frac{1}{2})$ (simply normal in base $2$), yet $4$-bit zero-run frequency $f(0000) = \frac{1}{12} > \frac{1}{16} = 2^{-4}$ (discrepancy $\ge \frac{1}{48} > 0$, nonnormal in base $2$).
3. **Summands $P_2$ (`BC-24`) and $R_2$ remain `Open`:**
   Because $P_2 = T_2 + R_2$ couples $T_2$ with the nonzero-overlap carry tail $R_2$ (`GF-596` Theorem 2.1 shows carries flip arbitrarily long uncovered zero stretches of $T_2$ into `1`s), conditional nonnormality of $T_2$ implies **nothing** about base-$2$ normality or nonnormality of either $P_2$ (`BC-24`) or $R_2$, both of which remain **`Open`**.

---

## 4. Candidate Lean 4 Signatures for Wave 3

All candidate lemmas below are **purely finite, unconditional algebraic/combinatorial statements** (zero external axioms, zero `sorry`s) checked across finite test suites in `check_rates.py` (`126` strided/pushed tuples for G1; diagnostic prime shells up to $X = 10^5$ for G2).

### 4.1 Wave 3 G1 Candidates (Extending `NormalityChecker.Phase80LambertObservables`)

```lean
-- Target namespace: NormalityChecker.Phase80LambertObservables
-- Imports: NormalityChecker.Phase80LambertObservables

/-- Pushed-score finite `CC-71` total-variation transfer: keeps `score k L n v` INSIDE
the `ℓ¹` sum over `v ∈ range (2 ^ n)`, avoiding the `2 ^ (k * L)` raw cell-TV obstruction
(Proposition 2.1) that blocks `finite_cc71_tv_transfer` below `N = 10 ^ 12`. -/
theorem pushed_cc71_tv_transfer (x : ℝ) {k L n : ℕ} (hk : 0 < k)
    (h : k - 1 + n ≤ k * L) (p : Fin ((2 ^ k) ^ L) → ℝ)
    (N : ℕ) (hN : k ≤ N) :
    (1 / 2 : ℝ) * ∑ v ∈ Finset.range (2 ^ n),
      |wordFreq 2 n x v N - ∑ w, p w * score k L n v w| ≤
      (1 / 2 : ℝ) * ∑ v ∈ Finset.range (2 ^ n),
        |∑ w : Fin ((2 ^ k) ^ L),
          (wordFreq (2 ^ k) L x w.val (N / k) - p w) * score k L n v w| +
        ((N % k : ℕ) : ℝ) / N

/-- General strided pushed-score finite total-variation transfer along progression `d * t + a`
(`0 ≤ t < T`), charging only pushed `n`-word discrepancy plus incomplete super-block remainder
`(T mod s) / T` where `s = k / Nat.gcd k d` and `m = d / Nat.gcd k d`. -/
theorem strided_pushed_tv_transfer (x : ℝ) {k d a L' n : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L')
    (p : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L') → ℝ)
    (T : ℕ) (hT : k / Nat.gcd k d ≤ T) :
    let s := k / Nat.gcd k d
    let m := d / Nat.gcd k d
    (1 / 2 : ℝ) * ∑ v ∈ Finset.range (2 ^ n),
      |progWordFreq n d a x v T - ∑ w, p w * progScore k m d a L' n v w| ≤
      (1 / 2 : ℝ) * ∑ v ∈ Finset.range (2 ^ n),
        |∑ w : Fin ((2 ^ (k * m)) ^ L'),
          (wordFreq (2 ^ (k * m)) L' x w.val (T / s) - p w) * progScore k m d a L' n v w| +
        ((T % s : ℕ) : ℝ) / T

/-- Explicit missing-offsets total-variation bound: restricting the `k` intra-block offsets
`Finset.range k` to a nonempty subset `S ⊆ Finset.range k` shifts any pushed `n`-word table
in total variation by at most `1 - S.card / k`. -/
theorem missing_offsets_score_tv_le {k L n : ℕ} (hk : 0 < k)
    {S : Finset ℕ} (hS_sub : S ⊆ Finset.range k) (hS_ne : S.Nonempty)
    {q : Fin ((2 ^ k) ^ L) → ℝ} (hq_nonneg : ∀ w, 0 ≤ q w) (hq_sum : ∑ w, q w = 1) :
    let subScore (v : ℕ) (w : Fin ((2 ^ k) ^ L)) : ℝ :=
      (∑ r ∈ S, if w.val / 2 ^ (k * L - (r + n)) % 2 ^ n = v then (1 : ℝ) else 0) / (S.card : ℝ)
    (1 / 2 : ℝ) * ∑ v ∈ Finset.range (2 ^ n),
      |∑ w, q w * score k L n v w - ∑ w, q w * subScore v w| ≤
      1 - (S.card : ℝ) / (k : ℝ)
```

### 4.2 Wave 3 G2 Candidate (Extending `NormalityChecker.Phase80PrimeOrder`)

```lean
-- Target namespace: NormalityChecker.Phase80PrimeOrder
-- Imports: NormalityChecker.Phase80PrimeOrder

/-- Finite pairwise-disjoint shell gap-excess summation lemma (underpins both `GF-596` §4.4
at `R = 1` and the multi-shell `2 * c_DLZ` sharpening for `R ≥ 1`): given pairwise-disjoint
index subsets `shell r ⊆ Finset.range (M - 1)` (`r ∈ Finset.range R`) where each `m ∈ shell r`
has inter-block gap `lo (m + 1) - 1 - hi m ≥ excess r`, the uncovered site count in `[1, N]`
is at least `∑ r ∈ Finset.range R, (shell r).card * excess r`. -/
theorem disjoint_shells_uncovered_card_ge (M N R : ℕ) (hM : 1 ≤ M)
    (lo hi : ℕ → ℕ)
    (h_le : ∀ m < M, 1 ≤ lo m ∧ lo m ≤ hi m)
    (h_lo_mono : StrictMonoOn lo (Set.Iio M))
    (h_hi_mono : StrictMonoOn hi (Set.Iio M))
    (h_active : lo (M - 1) ≤ N)
    (shell : ℕ → Finset ℕ) (excess : ℕ → ℕ)
    (h_sub : ∀ r ∈ Finset.range R, shell r ⊆ Finset.range (M - 1))
    (h_disj : Set.PairwiseDisjoint (↑(Finset.range R) : Set ℕ) shell)
    (h_gap : ∀ r ∈ Finset.range R, ∀ m ∈ shell r, excess r ≤ lo (m + 1) - 1 - hi m) :
    let U := (Finset.range M).biUnion fun m => Finset.Icc (lo m) (hi m)
    ∑ r ∈ Finset.range R, (shell r).card * excess r ≤ (Finset.Icc 1 N \ U).card
```

---

## 5. Hail Replay Receipt, Strongest Objection, and First Remaining Gaps

### 5.1 Hail Replay Receipt (`ssh -o BatchMode=yes hail`)

- **Host & environment:** `Linux 7.0.0-43-generic x86_64 GNU/Linux`, `Python 3.14.4`, executed at `2026-12-21T04:01:42Z` inside isolated private temporary directory `/tmp/p81G-rates.42lvKuV6` (`umask 077`, removed automatically via `trap 'rm -rf -- "$d"' EXIT`; WSL unused; `~/wave3b-timing` untouched).
- **Commands & timings:**
  1. `python3 -I -B check_rates.py > plain.txt` — exit `0`, elapsed `0.1435 s`, `cmp -s expected_output.txt plain.txt` = **`BYTE_IDENTICAL`** (SHA-256 `2306bdcd635ecdf2f0ace6db2e0ca86c567ff9909a72646bcce945a742a3389a`).
  2. `python3 -I -B -O check_rates.py > opt.txt` — exit `0`, elapsed `0.2191 s`, `cmp -s expected_output.txt opt.txt` = **`BYTE_IDENTICAL`** and `cmp -s plain.txt opt.txt` = **`BYTE_IDENTICAL`** (SHA-256 `2306bdcd635ecdf2f0ace6db2e0ca86c567ff9909a72646bcce945a742a3389a`).

### 5.2 Strongest Objection and Response

- **Strongest objection:** *"In G1a, `N_0 = 5 × 10^{10} < 10^{12}` is proved under the independent-block model `Y_u ~ μ`, whereas the actual constant `x = E(2^{1000}) + 3^{-7}` is a single deterministic real number; does computing `N_0 = 5 × 10^{10}` bits of `x` certify `TV(p_hat_{10,N}, p_{10}) <= 0.01` for `x` across all `N >= N_0`?"*
- **Answer:** **No — and separating those claims is the core point of Verdict G1.** A finite calculation at $N = 5 \times 10^{10}$ can certify the empirical distribution *at that single prefix* $N = 5 \times 10^{10}$ (since $R_{\mathrm{ser}} = M + 2$ terms and depth $D = 1025$ resolve `p_tilde_{10,M}^(1025)` and `Amb_M^(1025)` effectively for fixed $M$), **not** simultaneously for all $N \ge 5 \times 10^{10}$ (as demonstrated by our $H = 10^{12}$ tail-freedom control $x_H = 2^{-10^{12}}/3$). What G1a disproves is the heuristic belief that five-source deterministic errors (carry, quantization, series truncation, phase cycle, incomplete blocks) or word/residue support floors (`BA-314`, `BA-319`) prevent $N_0 < 10^{12}$: once `score` is kept inside $\ell^1$, all deterministic collars consume $< 0.00284$ of the $0.01$ budget, isolating the **missing effective arithmetic equidistribution rate** (Regime G1c) as the sole remaining barrier.

### 5.3 First Remaining Gaps and Next Tests

1. **First remaining gap for G1:** Prove any unconditional effective convergence rate (even slow logarithmic or iterated-logarithmic, eliminating the ineffective Siegel–Walfisz constant in Ringer `Theorem E.1` and quantifying the two iterated limits in `correlation.tex` lines 438–440 and `binary_digit_laws.tex` lines 591–592) for the pushed $10$-bit word functional of $E(2^{1000}) + 3^{-7}$, AND formalize `pushed_cc71_tv_transfer` + `missing_offsets_score_tv_le` in Lean 4 during Wave 3.
2. **First remaining gap for G2:** Independent human peer review and journal publication of `ding-li-zhang-2026` (`arXiv:2612.11137v2`) or `OpenAI2026` (25 Sep 2026), or kernel formalization of §5.2 Proposition 5.2 (Bombieri–Vinogradov + multidimensional $\zeta(1+z)$ Fourier–Mellin evaluation); in Wave 3, kernel-verify the finite combinatorial lemma `disjoint_shells_uncovered_card_ge` in `NormalityChecker/Phase80PrimeOrder.lean` (or a Phase 81 companion module), and in Wave 4 fix middle author `"Hongze Li"` $\to$ `"Huixi Li"` in `docs/data/external-inputs.toml`.
