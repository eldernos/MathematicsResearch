# Phase 91 · Collatz Transfer Provenance, Literature Audit, and Defect Repair Log

## 1. Purpose and Scope

This document records the exact external-literature audit, shared-mechanism credit, adapted-draft SHA-256 provenance hashes (free of machine-local paths), and independent adversarial repairs carried out during Phase 91 Package B1.

- **No priority claims:** Where proof mechanisms, definitions, or structural reductions overlap external preprints or working notes, we credit the external sources at exact theorem/line locators without making any priority claim in either direction.
- **Evidence discipline:** Unrefereed working notes and preprints are audited line-by-line where reconstructed inside [`README.md`](README.md) and [`../Primes/README.md`](../Primes/README.md). Any leaf not proved from scratch in this repository is isolated and labeled `Conditional` (if unrefereed) or `External input` (if published in peer-reviewed literature). Cross-model review is not independent human peer review.

---

## 2. Exact Audit of Pinned `plasma-ai/collatz` Snapshots

We audit two pinned commits of `plasma-ai/collatz`, focusing on `paper/parts/p03_long_parity_words/joint_digits.tex` and its companion formal-status inventory `paper/parts/p10_appendices/formal_statements.tex`.

### 2.1 Snapshot Hashes and Line-Offset Alignment

| Repository File | Pin 1 (`356812b5f350b4c518d42897b2b8d17495ff7754`) SHA-256 | Pin 2 (`e501190a82635e166e47e06e713026508bd8f32d`) SHA-256 | Structural Diff (`356812b5` $\to$ `e501190a`) |
| --- | --- | --- | --- |
| `paper/parts/p03_long_parity_words/joint_digits.tex` | `2ec04f794b074a6c0aa92b826c5339e65d9596ee0d767cb0124dee4af90bce63` (`1828` lines) | `6e8cad37827ffb2fbe3aec979b954f3e526f1956882a6f44da42264abd25c583` (`3552` lines) | Section title updated on L1; **three** framing sentences (`+4` lines) inserted at L19–L23; L21–L1828 of Pin 1 match L25–L1832 of Pin 2 character-for-character (`+4` line shift); new subsections appended at L1833–L3552. |
| `paper/parts/p01_overview/introduction.tex` | `6ddf75241dd5cc7865eb375643b6745a19b9eb87f910a0041b32f89b8a7e757d` | `ac9021655a394647ae577e63eec2857faae0a3b538dbc72251bc5ea337bb26ea` | Updated overview framing for Part III additions. |
| `paper/refs.bib` | `1e5c8938103b2b6191c052409437fb489052cb773226feba4399c2a4e07ffe19` | `9846679e74e8069adbb425258a71734094ddebcb5b38bb9f90ad7a93ab4382af` | Expanded bibliography entries. |
| `paper/parts/p10_appendices/formal_statements.tex` | *(audited at Pin 2)* | `c5afdcf03ed94f706c02931bfd19dde0b9d600a29f5aa0273adc49fcffff74c2` (`329` lines) | L187–L190 explicitly warns that statement-only type checking proves nothing; L274 maps `L(1)` (`L14162`) to `Digits.JointDigits`; `entropy_tests` has **no** formal Lean entry. |
| `paper/parts/p10_appendices/probability_and_analysis.tex` | *(audited at Pin 2)* | `68ca425d2253403fe71c2ae09b6c2f1f694b1c1ef82609ab043f4635032d14cc` | Probability/entropy appendix conventions. |
| `content/results/L14162/_index.md` | *(audited at Pin 2)* | `1362367232352efc9639c6c717963b2d0a7326ada00ab2bf716dad9ad1faba97` | Records `tier: 0` (informal / unproved in Lean) for `L14162` (`entropy_affine`). |

### 2.2 Exact Proposition-by-Proposition Locator Audit in `joint_digits.tex`

| Label in `joint_digits.tex` | Pin 1 (`356812b5`) Lines | Pin 2 (`e501190a`) Lines | Content and Relationship to Phase 91 Reconstruction |
| --- | --- | --- | --- |
| `entropy_affine` | L52–L61 (proof L455–L519) | L56–L65 (proof L459–L523) | Almost-sure joint normality of $(B, E)$ under shift-ergodic positive-entropy input laws at fixed $(c, m) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$. Listed as `L14162` (`tier: 0`) in `formal_statements.tex` L274. Not imported by our unconditional results; its row-entropy companion `entropy_rows` is isolated as `Conditional` in `Primes/README.md` §7.4. |
| `entropy_rows` | L103–L119 (proof L393–L430) | L107–L123 (proof L397–L434) | Stationary-limit prefix-entropy bound $\limsup_{N\to\infty} H_2(X_N)/N \le \int (h_2(\mu_\omega) - 1)_+ \, d\pi(\omega)$ across the ergodic decomposition $\mu = \int \mu_\omega \, d\pi(\omega)$ of limits of $\mathbb{E}\widehat{\mu}_N(B, E)$. **Not** reproved in `Core/README.md` (which bypasses it via `entropy_flip` + subadditivity); therefore kept strictly `Conditional` where mentioned for the upgraded $1 - \theta$ paired finite-state dimension bound in `Primes/README.md` §7.4. |
| `entropy_state` | L147–L153 | L151–L157 | Exact $2$-adic affine cut recurrence $q(\mathsf{s}^i E) = C_i + M_i d(\mathsf{s}^i B)$ and $M_i = m 3^{J_i}$. Reproved from scratch (`Core/README.md` Theorem 1.1) and finite specialization `Kernel-verified` in `NormalityChecker.Phase91CollatzCut`. |
| `entropy_slope` | L170–L184 | L174–L188 | Full asymptotic conditional slope entropy $H([M_0]_{2^r} \mid P^r) = r - o(r)$ via odd-step invariance on $\operatorname{ord}_{2^r}(3) = 2^{r-2}$ orbits when $\Pr(E = 0^\infty) = 0$. Reconstructed and verified line-by-line in `Core/README.md` Lemma 2.4. |
| `entropy_projection` | L239–L257 | L243–L261 | Stationary projection machinery used for `entropy_rows`. Bypassed completely in our proof of Theorem 2.2. |
| `entropy_cut` | L362–L368 | L366–L372 | Compactness and $\Phi$-invariance of weak* limits of uniform random cuts $\iota_k \sim \mathrm{Unif}\{0, \dots, N_k - 1\}$. Reconstructed in `Core/README.md` Lemma 2.3 (with explicit two-direction $2$-adic padding). |
| `entropy_product` | L432–L441 | L436–L445 | Conditional entropy equality $H(W^r \mid R^r) = r \implies \mathcal{L}(R^r, W^r) = \mathcal{L}(R^r) \otimes \mathrm{Unif}(\{0,1\}^r)$. Reconstructed via direct subadditivity of $r \mapsto H(W^r \mid R^r)$ in `Core/README.md` Lemma 2.5. |
| `entropy_tests` | **L609–L626** (proof L737–L800) | **L613–L630** (proof L741–L804) | Two-sided conditional-bit exponential block concentration (uniform in $(c, m) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$, both sampling directions $R \in \{B, E\}$, observed-word joint product discrepancy and partner marginal discrepancy). Reconstructed and audited in full in `Core/README.md` Theorem 2.2; zero Lean formalization exists in `plasma-ai/collatz`. |
| `entropy_concentration` | L641–L661 | L645–L665 | Subblock Azuma–Hoeffding concentration from uniform convergence of expected signed discrepancies. Reconstructed in `Core/README.md` §2.3 with explicit rational $N_0$ threshold. |
| `entropy_flip` | L701–L710 | L705–L714 | First-bit flip domination $\mathcal{L}(R', W') \ge \frac{\alpha}{1-\alpha}\mathcal{L}(R^r, W^r)$ recovering $U_r \in (\mathbb{Z}/2^r\mathbb{Z})^\times$ modulo $2^r$. Reconstructed in `Core/README.md` Lemma 2.5. |
| `entropy_past` / `entropy_count` | L814–L829 / L843–L856 | L818–L833 / L847–L860 | Past-only conditioning counterexample (`entropy_past`, audited in `Core/README.md` §2.5(5)) and fair-input counting corollary (`entropy_count`, §2.1(1)). |

---

## 3. Exact Audit of rStation Working Papers (`collatz_301` v2 and `collatz_393` v1) and Classical Precedents

### 3.1 rStation `collatz_301` v2 (u/gaylord, Chadwick, Claude, 6 December 2026)

- **Theorems 1–2 & §6 (Remark 6.1):** Proves marginal binary normality of the shortcut parity stream for i.i.d. biased Bernoulli binary inputs ($p \in (0,1)$), with exponential marginal concentration uniform in incoming $(v, 3^a)$ via a block Markov chain (`Theorem 3`), adapting the 1-bit "forcing-first-digit" entropy coupling from `collatz_297` v1, and notes computability in principle of the mixing block length (§6, Remark 6.1).
- **Proposition 7:** Extends marginal parity normality to $T_q(y) = (qy+1)/2$ for odd $q \ge 5$ whenever $\operatorname{ord}_{2^r}(q)$ grows exponentially with $r$.
- **§9 Theorem 8 and Corollaries 9–10 (closest external precedent to bounded-gap noisy-bit editing):** Proves that if independent coins with parameter $p_i \in [\delta, 1-\delta]$ are injected at **bounded gaps $\le g$** while all other binary digits are **fixed arbitrarily** (deterministic or adversarial outside the coin positions!), the resulting shortcut parity sequence is marginally normal in base $2$ with exponential block concentration! Corollaries 11–12 extend marginal parity normality to conditionally independent input blocks and stationary Markov / fibbinary digit laws.
- **Exact boundary of `collatz_301` v2 relative to Phase 91:** `collatz_301` v2 establishes **marginal** parity uniformity under bounded-gap independent coins (fixed density $\ge 1/g > 0$). It does **not** prove observed-input joint product deviations $|f_N(R, W; u, v) - 2^{-\ell} f_N(R; u)|$ (needed to transfer normality of an unedited $1 - o(1)$ input stream to joint base-$4$ normality under $o(N)$ vanishing-density edits), does **not** construct a deterministic polynomial-time short-block editor (`C2`), does **not** treat the role-swapped parity-prescribed direction $R = E$, and does **not** treat prime/reciprocal-prime companions or continuing carry transfer (`GF-595`/`GF-600`).

### 3.2 rStation `collatz_393` v1 (u/gaylord, Chadwick, Claude, 18 December 2026)

- **Theorem 1:** Joint normality of $(x, m x)$ in $q$-adic fixed-multiplier systems via Host's multiplicative-order invariance theorem (`External input`: B. Host, *Nombres normaux, entropie, translations*, Israel J. Math. **91** (1995), 419–428).
- **Theorem 2:** Almost-sure joint binary normality of $(B, E)$ at $(c, m) = (0, 1)$ under shift-ergodic positive-entropy parity-prescribed laws by inducing on post-odd-step returns.
- **Theorem 3:** Constructs in $O(N^2)$ bit operations a normal binary input whose **fixed-multiplier** product $m x$ avoids a digit along an arithmetic progression $i K$; explicitly does **not** control the variable Collatz slope $3^{J_i}$.

### 3.3 Classical Published Literature (`External input`)

- **Lagarias (1985):** J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), 3–23 — foundational $2$-adic parity-vector bijection $w_n : \mathbb{Z}/2^n\mathbb{Z} \to \{0,1\}^n$ and $2$-adic isometric conjugacy $w_\infty : \mathbb{Z}_2 \to \{0,1\}^{\mathbb{N}}$ at $(c, m) = (0, 1)$ (generalized to arbitrary $(c, m) \in \mathbb{Z}_2 \times \mathbb{Z}_2^\times$ in Theorem 1.1).
- **Bernstein (1994):** D. J. Bernstein, *A non-iterative $2$-adic statement of the $3N+1$ conjecture*, Proc. Amer. Math. Soc. **121** (1994), 405–408 — explicit $2$-adic inverse formula $q = w_\infty^{-1}$ on $\{0,1\}^{\mathbb{N}}$.
- **Bourke–Hitchcock–Vinodchandran (2005) & Case–Lutz (2021):** C. Bourke, J. M. Hitchcock, N. V. Vinodchandran, *Entropy rates and finite-state dimension*, Theor. Comput. Sci. **349** (2005), 392–406; A. Case, J. H. Lutz, *Mutual dimension*, ACM Trans. Comput. Theory **7** (2015) / block-entropy characterizations of $\dim_{\mathrm{FS}}$ — cited solely as `External input` for equating finite-state dimension $\dim_{\mathrm{FS}}$ with infimum sliding/aligned block-entropy rates in `Primes/README.md` §7.

### 3.4 Shared-Mechanism Credit Summary

We explicitly credit `plasma-ai/collatz` (`joint_digits.tex` at `356812b5` and `e501190a`) and the rStation working series (`collatz_297` v1, `collatz_301` v2, `collatz_393` v1) for the core $2$-adic random-cut compactness, $\operatorname{ord}_{2^r}(3) = 2^{r-2}$ odd-step slope-entropy saturation, first-bit flip domination, and subblock Azuma–Hoeffding concentration mechanisms, and specifically credit `collatz_301` v2 Theorem 8 / Corollary 9 for the bounded-gap noisy-bit precedent. No priority claim is made anywhere in this repository.

---

## 4. Adapted Raw-Packet Provenance Table (Logical Identifiers Only)

All 11 mathematical and source-draft snapshots adapted or audited in Package B1 were LF-normalized (`raw SHA-256 == LF SHA-256`):

| Logical Draft Identifier | Byte Size | Exact SHA-256 Digest | Target Public Destination / Disposition |
| --- | ---: | --- | --- |
| `A/Finite-lemma.md` | `37738` | `9b82161c28369be97b7d220c0bd4cdb18b353f00f92d028f5cb511ceb6528f70` | Reconstructed & polished in [`README.md`](README.md) §§1–2 |
| `A/Source-audit.md` | `15644` | `43f1899484db61426103556b1ecc4b3563abc95d572a746b6683a6235f4fd6b6` | Audited, scrubbed & expanded in [`Provenance.md`](Provenance.md) §§2–3 |
| `B/Prime-companions.md` | `21718` | `d2fabffb75e2cbd7471c74aed8b1737c8344659c28bc538893b2336306ba04c4` | Reconstructed & verified in [`../Primes/README.md`](../Primes/README.md) Part I |
| `C/Edits.md` | `36874` | `6830ce80f6fef02d2b82bc48be8d18ced78db60e7fafb4f4c7ee717085f2a4b6` | Frozen `C2` interface & causal search repaired in [`README.md`](README.md) §3 (full `Edits/` package owned by B2) |
| `C/c2_reference.py` | `11042` | `e188c6843b8fbde128149131a1a8ca5997e91ff370b1d48a4b3cf2af9abdca71` | Adapted with role-swapped `mode="parity"` in [`c2_reference.py`](c2_reference.py) |
| `C/c2_oracle.py` | `5135` | `ccc75c0897032460142f0dd6bd1aa42a3d9e66f7e3a0837613a228471ce2cf87` | Adapted with exact `Fraction` parity oracle in [`c2_oracle.py`](c2_oracle.py) |
| `D/Continuing.md` | `23742` | `cb8e88268b5aec483417056e8ad4413b373093c93648fb82b3146c86d5c8a1b4` | Reconstructed with `Conditional` split & 3-step entropy bridge in [`../Primes/README.md`](../Primes/README.md) Part II |
| `E/CollatzCut.lean` | `9852` | `01478b5dc713ee00ad47601ed05c04fe9849251322c4346ce206141c3ac01ed6` | Ported & extended (+15 theorems) in [`NormalityChecker/Phase91CollatzCut.lean`](../../../../NormalityChecker/Phase91CollatzCut.lean) |
| `E/check.py` | `25222` | `e91788cea4151e59a80b6ec12d8d7bf2e6a44de0ddf8a64a3115ca87e6069818` | Public-path LF check suite + new collision/`110^\infty`/predicate checks in [`check.py`](check.py) |
| `E/expected_output.txt` | `757` | `f5aafda93cb17c342c80ac12f7d6c091d113ea0e2a98180af2d2e1c86e92f797` | Updated deterministic LF output in [`expected.txt`](expected.txt) |
| `F/Frontier.md` | `9267` | `5eaf773969e178b7ddaa31a4b69e955b2193c02a86f69ffb3871a34217a4505f` | Role-swapped parity interface & non-invertibility collision integrated in [`README.md`](README.md) §3 |

---

## 5. Independent Adversarial Defects Found in the Raw Drafts and Repaired Here

1. **Machine-local path leak and Pin 1 $\to$ Pin 2 diff imprecision (`A/Source-audit.md`):** Scrubbed a machine-local file path reference on L13, added exact SHA-256 digests for Pin 2 `formal_statements.tex`, `L14162/_index.md`, `introduction.tex`, `refs.bib`, and `probability_and_analysis.tex`, and corrected the Pin 1 $\to$ Pin 2 opening diff description to three added sentences (`+4` lines at L19–L23).
2. **Misleading "reversibility / reversible editing" terminology and missing concrete non-invertibility witness (`F/Frontier.md`, `A/Source-audit.md`):** Replaced blanket "reversible" language with **role-swapped (parity-prescribed) editing**, proved that `C2` ($A \mapsto (B, E)$) is strictly many-to-one, and added the explicit 9-bit collision witness (`000000000` and `000000001` both map under default `C2` at $(0,1), P=0$ to $B_{0:9} = E_{0:9} = \texttt{000000001}$ with identical outgoing carry state $(C_9, M_9) = (2, 3)$) to both [`README.md`](README.md) §3.1 and [`check.py`](check.py) Check 3.
3. **Unproved imported leaf (`entropy_rows`) not separated as `Conditional`, plus compressed sliding-to-aligned entropy bridge (`D/Continuing.md`):** `D/Continuing.md` carried a top-level `Paper proof` header while importing `plasma-ai/collatz`'s unrefereed Tier-0 proposition `entropy_rows` to upgrade the continuing fixed-$\theta$ paired dimension bound from $\frac{1-\theta}{2}$ to $1 - \theta$, and compressed the sliding-window-to-aligned-block entropy reduction to a sketch. In [`../Primes/README.md`](../Primes/README.md) §7, we strictly separate the unconditional `Paper proof` lower bound $\underline{h}_{\mathrm{blk}}(Z; 4) \ge \frac{1-\theta}{2}$ (and unconditional single-row bounds $\ge 1 - \theta$ on $B$ and $E$ separately) from the `Conditional` paired bound $\ge 1 - \theta$ (conditional on `entropy_rows` + `External input` Bourke–Hitchcock–Vinodchandran 2005 / Case–Lutz 2015), and supply the complete 3-step sliding-to-aligned entropy proof.
4. **`GF-622` scope precision (`D/Continuing.md` §3.4):** Clarified that `GF-622` (`notes/phase87/Reciprocal/README.md`) fixes $s_k = \max(0, k - 6)$ leading **decimal** ($b = 10$) digits of $k$-digit primes (leaving $6$ free trailing decimal digits, $\le 10^6$ primes per pool, $J(n) = \Theta(n / \log n)$ active slots, $|\mathcal{H}_{J(n)}| \le 10^{6 J(n)} = 2^{O(n/\log n)}$, zero binary cylinder-entropy exponent), so `GF-622`'s own established atomlessness and almost-sure transcendence on a box-dimension-zero support remain intact while continuing binary Collatz parity normality receives no transfer — noting explicitly that even base-$2$ normality of $B$ alone never forces normality of $E$.
5. **Non-causal epoch trigger and $O(M^3 \log M)$ vs $O(M^4 \log M)$ complexity accounting (`C/Edits.md` §3):** Repaired the online epoch-transition test in `C2.4` so the encoder budgets a fixed constant $c_0 \ge 2$ bit operations of upward certificate search **per emitted bit** (cumulative search work $c_0 s \ge s$ at cut $s$, total $O(N)$ extra bit operations), checks causally whether $T_{\mathrm{cert}}(j+1) \le s$ has already completed within that budget before reading $L^*(j+1)$, and documented both the $O(M_t^3 \log M_t)$ pre-aggregated numerator algorithm ($O(N^2 \log^2 N \log\log N)$ total) and [`c2_reference.py`](c2_reference.py)'s explicit outer-$j$ loop ($O(M_t^4 \log M_t)$ per block, $O(N^2 \log^3 N \log\log N)$ total).
6. **Missing parity-list specification, reversal equivariance, and brute-force predicate equivalence in `E/CollatzCut.lean`:** Added the Lean 4.36 `module` header, removed in-file `#print axioms`, proved `encodePrefix_getElem_eq_parity` connecting `(encodePrefix c m bs).1[i]` directly to `shortcutTIter i (c + m * (lowVal bs + 2^bs.length * z)) % 2`, and formalized both `jointWindowCount_reverse` and `observedBlockPasses_eq_bruteForceBlockPasses` in [`NormalityChecker/Phase91CollatzCut.lean`](../../../../NormalityChecker/Phase91CollatzCut.lean).
7. **Symbol harmonization and minor mathematical polish (`A/Finite-lemma.md`):** Harmonized row symbols to $B$ (digits), $E$ (parities), $P_i = (B_i, E_i)$ (pairs) across all notes, wrote out explicit finite residue maps $(d_r, q_r)$ in Lemma 2.5, verified the $r = 3$ base case $\operatorname{ord}_8(3) = 2$ explicitly in Lemma 2.4(2), added both-direction $2$-adic padding in Lemma 2.3, and gave an explicit rational $N_0$ threshold via $2 + 2\ell > \ln(2(2^\ell + 4^\ell))$ in Theorem 2.2.
