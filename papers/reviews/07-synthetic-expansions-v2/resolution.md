# Referee Disposition Record — Paper VII v2.0 (`07-synthetic-expansions-v2`)

**Source report:** [`papers/reviews/07-synthetic-expansions-v2/review-1.md`](review-1.md) (GPT-6.3 Astra / OpenAI Codex, Verdict: *Major Revision*, 2026-12-12)  
**Target edition:** `papers/07-synthetic-expansions-v2/` (v2.0 unreleased candidate)  
**Date:** 2026-12-12  
**Scope:** Every Major, Minor, LEDGER, Verification, and Reviewer-Packet finding against Paper VII v2.0 was resolved in `papers/07-synthetic-expansions-v2/`. Neither `papers/07-synthetic-expansions/` (v1.0) nor `papers/12-all-prime-normality-exponents/` (Paper XII) nor any shared/protected file was modified. **Cross-model review is not independent human peer review.**

---

## Row-by-row disposition

### Major findings

| ID | Finding (from `review-1.md`) | Disposition | Exact changes applied (updated `paper.tex` lines) |
| --- | --- | --- | --- |
| **Major 1** | Theorem 7.1 precedes §7.1 where $d\ge3$ is scoped, admitting $d=2, S=\{1\}, P=z_1^2$; `CHANGES.md:7,20` should state preservation of $d\ge3$ from v1.0. | **Resolved** | Added `Assume $d\ge3$.` directly inside Theorem 7.1 (`paper.tex` L1041) and scoped §7 intro sentence (`paper.tex` L1031) to include `\Cref{thm:quadratic}`. Updated `CHANGES.md` L7 and L20 to state explicit preservation of $d\ge3$ from v1.0. |
| **Major 2** | Abstract admits order $0$ ("distinct orders $s_a$" after $s=0$) and leaves integer $s\ge1$ implicit for square/innovation; odd $p$ and positive orders omitted in submission drafts; "The same family realizes" in `PRIORITY_AND_READINESS.md:26` and `submission/summary.md:3` overclaims for a countable family. | **Resolved** | Updated `paper.tex` L27–L43, `metadata.toml` L24, and `submission/abstract.txt` L1 (247 words $\le 250$, byte-for-byte match between `abstract.txt` and `metadata.toml`) to specify `integer s>=1`, `distinct positive integer orders s_a`, and `For odd p and integer s>=1` for both the square irrationality and innovation-law statements. Kept odd $p$ and positive integer orders explicit in `submission/alphaxiv.md` L15, `submission/announcement.md` L3, and `submission/reviewer-inquiry.md` L7. Replaced "The same family realizes" with "Varying the rational coefficients on the same cubic schedule `t k^3` realizes" in `PRIORITY_AND_READINESS.md` L26 and `submission/summary.md` L3. |
| **Major 3** | Unsupported inference from ordered-tuple count to failure of support sparsity `prop:criterion`(i) in general (`paper.tex:184, 2193–2195`); short-run assertion (`2213–2214, 2238–2243`) overstates $d=3$ where Wooley alone does not rule out a power saving; Theorem F(iv) (`200–201`) says "only if" instead of the proved sufficient direction. | **Resolved** | Separated ordered representations from distinct nonzero positions at `paper.tex` L185 and L2205–L2208 (tuple counting ceases to supply (i); Landau rules out every power saving at $d=2$). Limited the proved short-run/no-power-saving assertion at `paper.tex` L2226–L2228 and L2252–L2260 to $d=2$ via Landau, noting Wooley's cubic lower bound alone does not rule out a power saving in the support count while the independent packet barrier (`prop:packets`) applies for all $d=r\ge2$. Replaced "only if" in Theorem F(iv) (`paper.tex` L201–L202) with: "for each fixed $H$, density zero of the sums of three positive cubes would imply $D_N(X_H)\to1$ by \Cref{lem:sparseint}, whereas the density of those sums is open." |

### Minor findings and local repairs

| ID | Finding (from `review-1.md`) | Disposition | Exact changes applied |
| --- | --- | --- | --- |
| **Minor 1** | Derivative-test attribution (`paper.tex:1469–1472`, `LEDGER.md:18,42`, `VERIFICATION.md:57,64`): Titchmarsh Theorem 5.13 (2nd ed., p. 107) starts at $q\ge4$; $q=3$ is proved in Lemma 7.6; $q=2$ is unused. | **Resolved** | Restricted Lemma 7.13 (`paper.tex` L1473–L1479) to $q\ge3$ and explicitly attributed $q=3$ to `\Cref{lem:third}` (Lemma 7.6) and $q\ge4$ to Titchmarsh Theorem 5.13, p. 107; updated intro attribution (`paper.tex` L280), `LEDGER.md` L18 & L42, `VERIFICATION.md` L57 & L64, `CHANGES.md` L23, `metadata.toml` L31, and `submission/alphaxiv.md` L24. |
| **Minor 2** | Qualitative parameter choice in Theorem 7.20 (`paper.tex:1763–1766, 1794–1798, 1806–1808`): impose row smallness conditions from `lem:avgiso` before choosing $\lambda$; use minimal-slot loss sum in grid covolume for fixed higher coordinates. | **Resolved** | Imposed $c=\sigma_r/2$ and $\kappa<\min(1/(2r),c/(2d),1/(M_s+1))$ small enough for $E_1,E_2\le(1-\sigma_r/2)H+O(1)$ before choosing $\lambda$ (`paper.tex` L1769–L1774, referenced at L1803–L1804). Introduced $H_{\rm min}=\sum_{i=1}^{n_*}h'_i$ for the minimal-slot grid covolume in `paper.tex` L1813–L1816. |
| **Minor 3** | Divisibility and scale (`paper.tex:2437–2439, 2381–2382, 2515–2516`): replace "denominator divides $QM^s$" with "denominator divides $Qp^{2s\lfloor\log_p\sqrt M\rfloor}$ and is at most $QM^s$"; specify $s=1$ at $16810$; difference the asymptotic for the scaled subset $p^{2k}\mathcal F_p$ at `2515–2516`. | **Resolved** | Specified `for $p=3$ and $s=1$` and `$z_0(16810)=6/3=2$` (`paper.tex` L2399–L2400); updated divisibility statement in Theorem 9.12 (`paper.tex` L2455–L2457); differenced the asymptotic $|\mathcal F_p\cap[1,X]|\sim\frac{c}{2}X/\sqrt{\log X}$ for the scaled subset $p^{2k}\mathcal F_p\subseteq\mathcal P_H^{\rm frac}$ in Proposition 9.14 (`paper.tex` L2533–L2536). |
| **Minor 4** | Cubic lower bound (`paper.tex:2584`): replace "at least $Y^{0.91709477}$" with "$\gg Y^{0.91709477}$" (Wooley Theorem 1.1 has an unspecified constant). | **Resolved** | Replaced with `$\gg Y^{0.91709477}$` at `paper.tex` L2603 (and `$\gg X^{0.91709477}$` at L2257). |
| **Minor 5** | Cross-references & conventions: "only in" at `paper.tex:415` omits `cor:retire`; use `[0,N)` at `1844, 2027`; write $M_Y$ and $R_n(Y)/D$ at `2022–2036`; cite $\mu_0<1/d$ at `1986`; use "odd prime" for Wagner and qualify Kano–Shiokawa Theorem 5 as preprint numbering at `251–254`; clarify where labels for A–F/remarks/questions are mapped at `292–299`; update `CHANGES.md:36` to say other fibres *need not* be empty. | **Resolved** | Added `\Cref{cor:retire}` at `paper.tex` L419; switched `[1,N]` to `[0,N)` at `paper.tex` L1853 and L2038; introduced $M_Y$ and $R_n(Y)/D$ throughout `paper.tex` L2032–L2048; cited $\mu_0<1/d$ explicitly at `paper.tex` L1995–L1996; changed Wagner to "odd prime" and Kano–Shiokawa to "Theorem~5 in the preprint" at `paper.tex` L253–L255; clarified inline-label vs `VERIFICATION.md`-mapped scope at `paper.tex` L294–L303; updated `CHANGES.md` L36 to "other fibres for general $w\in\Z_p$ need not be empty". |
| **Minor 6 (LEDGER)** | Item 3 synopsis (`LEDGER.md:50`): add $p\nmid c, A(G)<e, M\le M_0, M_0\ge M_*$; Item 4 (`22–23, 72`): retain only $O(x^{1/4})$ for Bambah–Chowla and note Landau's asymptotic is used at §9.1, Theorem 9.9(i), Proposition 9.14; Item 5 (`39, 73`): note Wagner's published abstract specifies odd prime; Item 8 (`26, 76`): note independent referee verified Oxford accepted manuscript Theorem 1 ($390/449$, natural log, zero coordinates permitted) while visual OUP PDF inspection remains open. | **Resolved** | Updated `LEDGER.md` L18, L22–L23, L26, L39, L42, L50, L71–L73, and L76 with all four refinements. |
| **Minor 7 (VERIFICATION & Submission)** | Fix E-link counts (`11` in §4, `5` in §§5–6; `31` link occurrences / `29` distinct targets); narrow blanket "every" / "only the finite cores" (`VERIFICATION.md:3`, `submission/alphaxiv.md:22`, `submission/reviewer-packet.md:65`) to the upgraded §7 analysis; add omitted Remark 5.4 (`paper.tex:881–885`) to the map; move "Finite measurement" out of Evidence column (`VERIFICATION.md:76`); label reviewer-packet roadmap as a synopsis + include literal short excerpt (`paper.tex:2014–2030`) + fix exact line/page anchors (`reviewer-packet.md:17–65`). | **Resolved** | Updated `VERIFICATION.md` L3, L26, L53–L57, L64, L76, L92; `submission/alphaxiv.md` L7, L15, L20–L24; `submission/ALPHAXIV_SETUP.md` L4, L59; `submission/reviewer-packet.md` L8, L13–L90 (synopsis label, literal excerpt of `paper.tex` L2014–L2030, exact updated source line anchors, and corrected PDF page anchors matching the 48-page build: Lemma 7.15 ends p. 25, Prop. 7.17 pp. 26–27, §7.7 p. 27, Lemma 7.23 ends p. 33, Thm 7.24 p. 33, closing sentence for D p. 34). |

---

## Companion Paper XII handoff items (out of scope for Paper VII; for Chris)

The referee report (`review-1.md`, Minor findings — *Companion corrections*) identified two transfer defects in the companion manuscript `papers/12-all-prime-normality-exponents/` (Paper XII). Neither feeds back into Paper VII. Per strict scope boundaries, Paper XII was **not edited** here; both items are also logged in `PRIORITY_AND_READINESS.md` §6 for separate handling in Paper XII:

1. **Single-linear small-ball quantifier (`papers/12-all-prime-normality-exponents/paper.tex:530–538`, `VERIFICATION.md:51`):** Paper XII quotes Paper VII for arbitrary $w$ even in the single-linear case ($r_*=1$), whereas Paper VII Theorem 7.24 (`paper.tex` L2014–L2030) only proves emptiness of the zero fibre ($w=0$) for $L>v_p(A_{\nu^*})$ when $r_*=1$. Action for XII: restrict XII 5.2 to the two branches actually supplied (modulus $p^{v_p(A_{a_*})+1}$, which is all XII 578–580 requires), or prove the stronger linear claim locally via the radix-digit mass-difference argument sketched in `review-1.md`.
2. **Trimmed-tail coefficient bound (`papers/12-all-prime-normality-exponents/paper.tex:574–575`):** Paper XII claims a $2\log_b N$ buffer from $O((j+1)^r)$, which yields only $O(N^{r-2})$. Action for XII: import Paper VII's sharper $O((m+1)^{(r-1)/d})$ coefficient bound from Theorem 7.24 (`paper.tex` L2042–L2043), noting auxiliary factors are at most one.

---

## Pre-rebuild verification checks

- **Abstract length & alignment:** `submission/abstract.txt` has **247 whitespace-separated words** ($\le 250$), matches `metadata.toml` abstract byte-for-byte, and mirrors `paper.tex` L26–L44.
- **Lean pin counts:** 31 link occurrences in `paper.tex` (20 `\lean` at E: 3 in §2, 11 in §4, 5 in §§5–6, 1 in §8; 2 `\leanP` at P in §2; 9 `\leanR` at R in §7) covering 29 distinct targets (`PowerSumPeeling` L79 and L372 cited twice each).
- **PDF rebuild:** Not run in this step (handed back to orchestrator for deterministic double-build on `hail` and `review-2.md` re-check; page anchors in `reviewer-packet.md` should be spot-checked against the rebuilt PDF).

---

## Reopened Cross-Provider Re-Check Disposition (`review-2.md`, 12 December 2026)

**Referee:** GPT-6.3 Astra / OpenAI Codex ([review-2.md](review-2.md))  
**Verdict:** **Minor Revision** — **all three Major findings and all local mathematical repairs verified with zero mathematical regressions** (`paper.tex` unchanged; 49-page deterministic PDF SHA-256 `45d474c5f7f0d985970f4197b4732a9ceccb07394786291ee89de9457971ab91` preserved).

| Residual Item (`review-2.md`) | Action | Files Updated |
|---|---|---|
| **1. Current build & receipt sync** (49 pp., 803,632 B, `45d474c5...`, `SOURCE_DATE_EPOCH=1795547923`, 247 words, `M_Y`, 97 distinct targets, pending CC BY 4.0 wording, link vs kernel check wording) | **Applied** | `VERIFICATION.md`, `metadata.toml`, `submission/ALPHAXIV_SETUP.md`, `submission/reviewer-inquiry.md`, `submission/reviewer-packet.md` |
| **2. Shifted +1 TeX line anchors & reciprocal covolume** | **Applied** | `submission/reviewer-packet.md`, `VERIFICATION.md` (`L882–L886`), `PRIORITY_AND_READINESS.md` (`L2015–L2031`, `L2043–L2044`) |
| **3. Rebuilt 49-page pagination** (Prop. 7.17 wholly p. 27, §7.7 pp. 27–28, §9 pp. 36–44, §§10–12 pp. 44–46) | **Applied** | `submission/reviewer-packet.md` |

Paper VII v2.0 is now mathematically cleared across independent cross-provider review and re-check (`review-1.md` + `review-2.md`), and remains **HELD FROM PUBLIC UPLOAD** strictly for **Gate G3 (human specialist read of §§7.5–7.9, Open/unscheduled)** and **Gate G5 (owner decision on Paper XII split and licence)**.
