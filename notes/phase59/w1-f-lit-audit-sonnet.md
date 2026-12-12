# Phase 59 Wave I — W1-F-LitAudit: literature, priority, and external-input audit

- **Owner & execution provenance:** Executed and independently verified on `gemini-4-neon` (high) after Antigravity's third-party Claude quota limit interrupted the initial Sonnet run (which had written an initial draft to this path at 03:27 local before the sibling Wave I track notes were checked). Filename `notes/phase59/w1-f-lit-audit-sonnet.md` is retained verbatim so downstream Wave III/IV links stay unified.
- **Repository context:** Branch `research/phase-59-classical-digit-distribution`, math baseline `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`.
- **Lookups & verification window:** 11 December 2026, 09:10–09:35 UTC (03:10–03:35 local), Windows host with public internet access. No Hail run needed (no Lean/LaTeX/build). Downloaded primary sources and scratch verification scripts live in `%TEMP%\f59`, outside the repository.
- **Disjoint owned file (ONLY this file edited):** `notes/phase59/w1-f-lit-audit-sonnet.md`. No `papers/`, `docs/`, registry, manifest, Lean, or script file was edited. No `git commit`.
- **Primary-source reading tags used throughout:**
  - **Verified from primary text** — PDF, archive, or page downloaded and read directly (including rendered page inspection for typeset formulas; SHA-256 recorded in §1).
  - **Abstract/metadata only** — arXiv, Crossref, OpenAlex, Semantic Scholar, or publisher metadata record, or web-search summary. Never cited as a verified theorem statement.
  - **Open — requires human library check.**
- **Repository evidence labels:** `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. **Cross-model review is not independent human peer review.** No benchmark status (`BC-01`–`BC-50`, `OB-02`, `EOP-07`–`EOP-14`) changes.
- **Phase 59 Wave I notes audited against:** [w1-c-subspace-abc-sol.md](w1-c-subspace-abc-sol.md) (Tracks C0, C1, C2), [w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md) (Tracks D1, D2), [PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v6/PRIORITY_AND_READINESS.md) (Candidate P v6), and [w1-e-lit-audit-sonnet.md](../phase58/w1-e-lit-audit-sonnet.md) (Phase 58 baseline).

---

## 0. Novelty & Attribution Gate Table

| Track | Claim in Phase 59 note | What the literature already contains | Gate decision (what may be written) | Reading / evidence tags |
| --- | --- | --- | --- | --- |
| **C0** | `[P_m]_T = q^{o(1)}`, `[D_m]_T = q^{o(1)}`, `D_m = q^{1+o(1)}` for finite prime set `T`, `q = b^m`, `P_m = ⌊q√d⌋`, `D_m = d q² − P_m²` ([w1-c-subspace-abc-sol.md](w1-c-subspace-abc-sol.md)) | **(i)** `[P_m]_T = q^{o(1)}` and `D_m = q^{1+o(1)}` are immediate corollaries of **Ridout's theorem** (1957/1958). For `b = 2`, the denominator bound used for `D_m` appears in Adamczewski–Faverjon's long manuscript (p. 2); Evertse (2011) gives the `S`-unit-denominator form as Exercise 4(a) (and `p^u − 1` as Exercise 5). **(ii)** `[D_m]_T = q^{o(1)}` for primes `ℓ ∤ b` is a routine `r = n = 2` application of Schlickewei's `p`-adic Subspace Theorem with `ℓ`-adic roots `X ± α_ℓ Y` in `\overline{ℚ}_ℓ` (including ramified primes); no exact published statement for `D_m` was located. **(iii)** Bugeaud–Evertse–Győry (`arXiv:1708.08290` / *Acta Arith.* 2018) does **not** cover C0: its Thm 2.4(i) gives exponent `1 + ε` in degree `n = 2` (with Thm 2.4(ii) quantifying sharpness over certain finite prime sets) and its effective Thm 2.5 requires degree `n ≥ 3`. **(iv)** Conditional on Alpöge's unproved placeholders (`sorry`), `EffectiveRidout.lean` would supply `[P_m]_T` and `D_m = q^{1+o(1)}`, whereas an effective `[D_m]_T` application via `EffectiveSubspace.lean` over `ℚ(√d)` would still require specifying the full normalized local frames (including both archimedean embeddings and all places above `T`, including ramified/inert primes) and ruling out bounded-height lines. | **No novelty claim.** Explicitly attribute `[P_m]_T = q^{o(1)}` and `D_m = q^{1+o(1)}` to Ridout (1957/1958; cf. A–F long p. 2, Evertse Ex. 4(a)) and present `[D_m]_T = q^{o(1)}` as a routine corollary of Schlickewei's `p`-adic Subspace Theorem (*Arch. Math.* 29 (1977), 267–270; Evertse 2011 Thm 1.1). Do **not** cite BEG as prior art for C0, and do **not** use the erroneous *J. Number Theory* 9, 449–463 citation (§3.1). Effective forms stay `Conditional (unproved external announcement)`. | (i), (iii), Evertse Thm 1.1: **Verified from primary text**; (ii) **Paper proof** (`External input`: Schlickewei 1977), **Open — requires human library check** for a prior explicit statement of `[D_m]_T`; effective forms: **Conditional (unproved external announcement)** |
| **C1** | Ordinary rational `abc` on the normalized coprime triple from `P_m² + D_m = d q²` yields `log rad(P_m)/log q → 1` and `log rad(|D_m|)/log q → 1` (and for `φ`, on `Z = 2p − q` and `F`) ([w1-c-subspace-abc-sol.md](w1-c-subspace-abc-sol.md)) | **No published paper located** applying `abc` to `rad(⌊b^m√d⌋)` or `rad(d b^{2m} − ⌊b^m√d⌋²)`. Alpöge's `AbcInequalityRationals.lean` matches the exact hypothesis shape (`a + b = c`, positive coprime naturals) with `K = 2^{2^{2^{12n+90}}}`, `ε = 1/(n+1)`, but ends in `:= sorry`. | **Conditional (rational `abc`)** only. Keep `RationalABC` as an explicit assumption; state clearly that no proof of any `abc` inequality is public as of 11 Dec 2026. Make no "first in literature" claim without a MathSciNet/zbMATH search. | Alpöge statement: **Verified from primary text** (statement only, `sorry`); prior-art absence: **Open — requires human library check** (MathSciNet / zbMATH) |
| **D1** | Non-monic quadratic digit bounds (**Paper proof** transferring monic Lean results, pending Wave III Lean formalization) via `A_b(N; my) ≤ W_b(m) A_b(N; y) + L_b(m)`, paired common-cut transfer `D_b/W_b(m)`, `H_b/W_b(m)`, 435-leaf certificate-floor `√(B K_b⁺)/W_b(m)` (`B = 585561/500000 < β₂`), common-cut binary overshoot `(√(8N/π) + K₀ N^{1/10})/w_2(m)`, and minimal-weight multiple `m` of `a_⊥` ([w1-d-quad-nonmonic-sol.md](w1-d-quad-nonmonic-sol.md); Phase 58 already had the multiplier inequality and normalized transfers) | **(i) Rivoal (2008) — NEW PRIMARY-TEXT FINDING:** Rivoal's Theorem 1(ii) (printed p. 97) **already proves** the binary integer-multiplier popcount bound `B_n(x y) ≤ B_n(x)·B(y) + B(y)` (where `B(y) = w_2(y)`), and Corollary 2(i) (printed p. 98; preprint Cor. 1(i)) proves `B_n(α) ≥ w_2(a)^{-1/2} √n (1+o(1))` for binary **class-S** quadratics (positive larger root of `aX² + b₁X − c = 0`, `a, c > 0`, `b₁ ≥ 0`). Because Rivoal loses `w_2(a)^{-1/2}` (square-root) while D1 loses `w_2(m)^{-1}` (linear), **Rivoal's eventual coefficient already exceeds even D1's limsup coefficient in binary for class-S quadratics at `a = 7` (`0.57735` vs `0.50553`/`0.53192`) and `a = 15` (`0.50000` vs `0.37914`/`0.39894`)!** Conversely, D1's eventual coefficient already beats Rivoal's eventual coefficient at every `a` with a 2-bit multiple (`a = 3, 5, 9, 11, 13, 17, 19, 37, …`), beats BBCP+Ridout (`a^{-1/2}`) off class S, covers **all bases `b ≥ 3`** (Rivoal is binary only), supplies paired common cuts, and transfers the `K₀ N^{1/10}/w_2(m)` overshoot (full odd-leading coefficient & D2 opposite-orientation excess remain **Open**). **(ii)** A–F Thm 1 (`((1−ε)/(2(a+1)))^{1/2}/(b−1)`) and Bugeaud Thm 8.5 + Ridout (`a^{-1/2}/(b−1)`, printed p. 177) are the all-radix non-monic baselines. **(iii)** No `W_b(m)` or minimal-weight-multiple optimization over `a_⊥ | m` was found in A–F, Bugeaud §8.3, Dubickas, or Rivoal. | **Do not claim "first non-monic bound" or universal binary dominance.** Cite Rivoal (2008) Thm 1(ii) (p. 97, binary prior art for the popcount multiplication inequality) and Cor. 2(i) (p. 98, noting the exact binary class-S crossover at `a = 7, 15`), plus A–F Thm 1, BBCP, and Bugeaud Thm 8.5 (§8.3, p. 177). Bennett–Bugeaud is *Acta Arith.* 155(3) (2012), 259–269 (repaired in working `w1-d-quad-nonmonic-sol.md`). | Rivoal preprint + published Thm 1(ii)/Cor. 2(i) locators, A–F, Dubickas, Bugeaud §8.3 (Phase 58 primary check): **Verified from primary text**; Kaneko (2010, 2012): **Open — requires human library check** |
| **Candidate P v6** | All-radix `K_b⁺`, Ridout-free eventual `√((23/20)K_b⁺)`, 435-leaf `√(β₂ K_b⁺)` (strict floor `B = 585561/500000`), `limsup ≥ 2√(K_b⁺/π)`, and `N^{1/10}` binary overshoot above `√(8N/π)` ([PRIORITY_AND_READINESS.md](../../papers/candidate-p-quadratic-binary-digits-v6/PRIORITY_AND_READINESS.md)) | **(i) Dubickas (2019) — NOW VERIFIED FROM PRIMARY TEXT (all 15 pp.):** Theorem 1 holds for **every** `A ⊆ ℕ` (`ω_α(A)² ≥ K(α) σ_α(A)`, `K(1) = 4/π`, relation symbol **`≥`** confirmed visually), so the limsup half `2√(K_b⁺/π)` follows from Dubickas's inequality (4) once the carry proof supplies the lower bound **`σ₁(A) ≥ K_b⁺`**. Theorem 3 (p. 348) is verified (retaining Dubickas's integer-included indexing from `d₀ = 1` for the exact additive `−2` bound): effective `D(√d, N) > √(2N) − 2` and `limsup ≥ √(8/π)` for square-free `d > 1`, base 2 only, no `N^{1/10}` overshoot. **(ii) Adamczewski–Faverjon (2012) — NOW VERIFIED FROM PRIMARY TEXT (all 4 pp.):** Effective, Ridout-free, **all-radix** baseline `C = (b−1)^{-1}((1−ε)/(d(A_d+1)))^{1/d}`; for monic `d = 2` this gives liminf `1/(2(b−1))`, weaker than `√K_b⁺` by factor `2.83×–22.45×` across the five displayed bases `{2, 3, 4, 8, 10}`. **(iii)** Forward citations (retrieved open-index metadata in OpenAlex/Semantic Scholar/arXiv/Hexagon, 11 Dec 2026) show **no** published `K_b⁺`, no Ridout-free binary `liminf > √2`, and no `N^{1/10}` overshoot above `√(8N/π)`. | Keep **"Global priority is Open"** (no MathSciNet/zbMATH search). Update `PRIORITY_AND_READINESS.md` per §4.5: close the Dubickas and A–F "Open" flags with verified exact statements, state explicitly that the limsup half follows from Dubickas's eq. (4) with **`σ₁(A) ≥ K_b⁺`** (crediting Dubickas for the implication and the carry/interval proof for `σ₁(A) ≥ K_b⁺`, while preserving the project's self-contained Lean 4 kernel proof, Ridout-free `> √2` eventual bounds, and the `N^{1/10}` overshoot), and add Rivoal (2008) to the comparison list. | Dubickas (Wayback), A–F, Rivoal: **Verified from primary text**; forward citations: **Abstract/metadata only** (scoped to retrieved metadata); MathSciNet/zbMATH & Kaneko 2010/2012: **Open — requires human library check** |

**Single highest-priority remaining human library checks:** (1) MathSciNet / zbMATH forward-citation search for Dubickas (2019), Vandehey (2018), Adamczewski–Faverjon (2012), Rivoal (2008), Bugeaud (2012), and `abc` + digits/radicals of `⌊b^m√d⌋`; (2) Kaneko (2010, *J. Aust. Math. Soc.* 89; 2012, *UDT* 7; 2011 survey) primary texts; (3) published journal copy of Rivoal (*J. Aust. Math. Soc.* 85 (2008), 95–111) solely to verify printed Corollary numbering vs. the preprint. Every other Phase 58 primary-text open check (Dubickas, Adamczewski–Faverjon, Evertse Thm 1.1 `r ⩾ n ⩾ 2`, Rivoal statements) is now **closed**.

---

## 1. Source Ledger (All Primary Files Independently Re-Hashed)

All downloaded files live in `%TEMP%\f59` outside the repository. Every SHA-256 below was recomputed directly in Python during this verification pass (`64` lowercase hex characters).

| Source | Obtained from | Full SHA-256 | Reading status |
| --- | --- | --- | --- |
| Alpöge archive `statements_only.tar.gz` (69,913 B; 41 `.lean` files, 7,424 lines, 41 `sorry`) | Live `https://alpo.ge/statements_only.tar.gz` (HTTP 200, re-checked 11 Dec 2026 09:31 UTC) | `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` | **Verified from primary text** |
| Alpöge homepage | Live `https://alpo.ge/` (HTTP 200, 11,625 B, 09:31 UTC) | `a7ee08f4821ec5bfdebbc8860730b497b3e252a49fadc14d0d888c9e38a25276` | **Verified from primary text** (no announcement/archive/proof link) |
| Rubinstein et al. page on Alpöge's 41 statements | Live `https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/` (`Last-Modified: Thu, 10 Dec 2026 21:53:51 GMT`, 133,691 B) | `4576e1db546d40723e411b26d657736c4971b3864b5ad53d22aee2c6a5732441` | **Verified from primary text** (descriptive/conjectural; proves nothing) |
| Goel, *The block complexity of algebraic numbers is effectively superlinear*, Hexagon `2612.01123v1` (23 pp.; v1 9 Dec, this rev 10 Dec 2026) | Live `https://hexagonmath.org/pdf/2612.01123v1` (HTTP 200, 822,245 B) | `c727dcdabbc4d3b4074e371123cb992c9e687c44854d9cfe1b501b80fed4a10b` | **Verified from primary text** (§§1–3, §6, §7, Appendix A, References read) |
| Adamczewski–Faverjon, *C. R. Math. Acad. Sci. Paris* 350 (2012), 1–4, DOI `10.1016/j.crma.2011.12.002` | `comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2011.12.002.pdf` (138,539 B) | `310bb329c73dcbf6c349593a7607f35581b8839c3d5f17bce95ac3a33811373c` | **Verified from primary text** (all 4 pp. visually rendered & read) |
| Adamczewski–Faverjon, long manuscript (17 pp., French) | `math.univ-lyon1.fr/~adamczew/Adamczewski_Faverjon_longue.pdf` (530,191 B) | `467c6a9d4e5b4e46ad14ac34830e6d8090488fa15c3b05aa41fb73c25ff0f835` | **Verified from primary text** (abstract, §§1–3.2 read) |
| Dubickas, *Appl. Anal. Discrete Math.* 13 (2019), 346–360, DOI `10.2298/AADM180720014D` | Wayback snapshot `20200508214314` of `doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf` (368,386 B; live host timed out again 11 Dec 2026) | `6baac7cba2acfd4eac23a0bb00722fbb6254458a591186638d047610aeba139c` | **Verified from primary text** (all 15 pp. visually rendered & read) |
| Rivoal, *On the bits counting function of real numbers*, author preprint `binreal.pdf` (16 pp.; published *J. Aust. Math. Soc.* 85 (2008), 95–111) | Wayback snapshot `20180722225132id_` of `www-fourier.ujf-grenoble.fr/~rivoal/articles/binreal.pdf` (247,382 B) | `060032757c32e146078c542e72c793aaaf854b48cf264517493ff7d77a3a690e` | **Verified from primary text (author preprint)** (all 16 pp. visually rendered & read) |
| Evertse, *The p-adic Subspace Theorem*, lecture notes, May 2011 (9 pp.) | `pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf` (258,655 B) | `2d3fb70b000ad1e2e7fbd75ecae6c2b5b10f9a80ccb5474d6277e5bed08be799` | **Verified from primary text** (all 9 pp. visually rendered & read; `r ⩾ n ⩾ 2` confirmed) |
| Bugeaud–Evertse–Győry, `arXiv:1708.08290v1` (28 Aug 2017; *Acta Arith.* 184 (2018), 151–185) | `arxiv.org/pdf/1708.08290` (462,191 B) | `c2fb5825cfa657893d2d6a809e4ea23087ac6c45b32a093f0920173680d6b5cb` | **Verified from primary text** (§§1–2, §§6–9, References read) |
| Schleischitz, `arXiv:1812.10689v4` (*Ergodic Theory Dynam. Systems* 41 (2021), 1560–1589) | `arxiv.org/pdf/1812.10689v4` (416,805 B) | `1bbac7bd2e4d178682b44ded08cd80c9b23883dcaa63423d0592da704a3467e0` | **Verified from primary text** (§4.1–4.2, Thms 4.1–4.3 read) |
| Crossref records: Schlickewei (*Arch. Math.* 29, 1977; *J. Number Theory* 9, 1977; *Acta Arith.* 33, 1977), Ridout (*Mathematika* 4, 1957; 5, 1958), Bennett–Bugeaud (*Acta Arith.* 155, 2012) | Live Crossref API (`api.crossref.org`, 11 Dec 2026) | — | **Abstract/metadata only** |
| OpenAlex / arXiv / Semantic Scholar / Hexagon citation & abstract queries | Public APIs, 11 Dec 2026 | — | **Abstract/metadata only** |

---

## 2. Audit 1 — Alpöge (7 December 2026) and Goel (`2612.01123v1`)

### 2.1 Live status as of 11 December 2026 (09:31 UTC)

1. **No proofs released.** Live download of `https://alpo.ge/statements_only.tar.gz` returns HTTP 200, 69,913 bytes, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, byte-identical to the 7 December 2026 release hashed in Goel Appendix A. The MD5 digests of `EffectiveSubspace.lean` (`c6152b8b814de95b15fed3e0cd50373b`), `EffectiveRidout.lean` (`da8c562995bd3add75eca8d194a55b71`), `EffectiveRoth.lean` (`1997cc5fd366dd394498bdc73a9d759b`), and `AbcInequalityRationals.lean` (`51c1e0fc2919530b208c3b0e6c7f7810`) are unchanged. Every one of the **41** `.lean` files (7,424 lines total) ends in `theorem statement : Statement := sorry` (41 `sorry`s, 0 proofs). **Verified from primary text.**
2. **Alpöge's homepage (`https://alpo.ge/`).** HTTP 200 (11,625 B); contains no mention of the announcement, the archive, or any proof release. **Verified from primary text.**
3. **Rubinstein page (`https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/`).** `Last-Modified: Thu, 10 Dec 2026 21:53:51 GMT`. Explicitly states: *"The archive contains statements only: in every file the proof is replaced by Lean's placeholder `sorry`. Nothing on this page is evidence that the statements are true."* Also hosts an AI-written conjectural companion note (`forty-one-statements-detective.pdf`, draft 0.24, 9 Dec 2026) that explicitly warns *"It is conjecture throughout, and proves none of the announced results."* **Verified from primary text.**
4. **Compilation check:** The 41 `.lean` files were **not** compiled in this audit; whether they typecheck and match intended mathematical definitions remains **Open**.

### 2.2 Exact hypotheses of the relevant announced Lean statements (`sorry`)

All four files read directly from `%TEMP%\f59\alp\`:

1. **`EffectiveRidout.lean`** (`Arithmetic.Roth.ridoutWith_explicit`):
   For all `d ≥ 2`, `t ≥ 0` (`ε = 1/(t+1)`), every `f ∈ ℤ[X]` with `f.natDegree = d` and `Irreducible (f.map (Int.castRingHom ℚ))`, every real root `α` of `f`, every finite set `S` of primes, and all coprime integers `x ≠ 0`, `y > 0` satisfying
   ```math
   \log y \;\ge\; C_{\mathrm{Rid}}(d,t)\Bigl(1 + \log\|f\|_1 + \sum_{\ell \in S}\log \ell\Bigr),
   ```
   where `‖f‖₁ = ∑ |coeff_i(f)|` and (with Lean right-associative `^`)
   ```math
   C_{\mathrm{Rid}}(d,t) = 2^{\,\bigl((d + t + 2)^{(2d + 4)^{24(t+1)^2 + 2}} + 2\bigr)^{16000}},
   ```
   one has
   ```math
   y^{-2 - 1/(t+1)} \;<\; \Bigl|\alpha - \frac{x}{y}\Bigr|\cdot \prod_{\ell \in S} |x|_\ell\,|y|_\ell.
   ```
   **Key scope note for Track C0:** The `ℓ`-adic weights are `|x|_ℓ |y|_ℓ = 1/([x]_S [y]_S)` only; there is **no** `ℓ`-adic root approximation `|x − α_ℓ y|_ℓ`. Thus `EffectiveRidout.lean` suffices for C0's `[P_m]_T` and `D_m = q^{1+o(1)}`, but **not** for `[D_m]_T` at primes `ℓ ∤ b`.

2. **`EffectiveSubspace.lean`** (`ExplicitBounds.SubspaceTheorem.exists_hyperplane_of_singleBound`):
   For `r ≥ 2`, `R, n ≥ 0`, any number field `K` of degree `d_K = [K : ℚ]` and discriminant `D_K`, linear forms `L₁, …, L_R ∈ K^r`, finite set `T` of finite places of `K`, and linearly independent frames (`Frames L T fI fF`) of size `r` at every infinite place `w` and every `v ∈ T`: if `x ∈ K^r \ {0}` satisfies
   ```math
   \Pi(x) \le \exp\!\Bigl(-\Bigl(r + \frac{1}{n+1}\Bigr) d_K h(x)\Bigr)
   \quad\text{and}\quad
   h(x) > C_{\mathrm{sub}}(r, R, d_K, n)\Bigl(1 + H(L) + \log|D_K| + \sum_{v \in T} \log Nv\Bigr),
   ```
   where `Π(x)` is the normalized product over infinite places (raised to local degree `w.mult`) and `v ∈ T`, `h(x)` is the absolute logarithmic projective height (misleadingly named `affineHeight` in the file), `H(L) = max_r h(1, L_r)`, and
   ```math
   C_{\mathrm{sub}}(r, R, d_K, n) = 2^{\,(16(r+R+1))^{3r+70}(d_K+1)^7(n+1)^6(\lfloor\log_2((d_K+1)(n+1))\rfloor+1)^7},
   ```
   then there exists `y ∈ K^r \ {0}` with `y · x = 0` and `h(y) ≤ 4^r (r+1)² (1 + H(L))`.
   **Key scope note:** Because `K` and the forms at `v ∈ T` are arbitrary over `K`, `EffectiveSubspace.lean` is compatible in shape with `K = ℚ(√d)` and `r = 2`, though an actual effective C0 deduction for `[D_m]_T` would still require specifying the full normalized local frames (both archimedean embeddings and all places above `T`, including ramified/inert primes) and ruling out bounded-height lines, and remains strictly **`Conditional (unproved external announcement)`**.

3. **`EffectiveRoth.lean`** (`ExplicitBounds.RothTheorem.rpow_lt_abs_sub_of_rothExplicitThreshold`):
   For `n ≥ 0`, irreducible `f ∈ ℤ[X]` of degree `e ≥ 2`, real root `α`, integers `x`, `y > 0` with `log y ≥ 2^{2^{64}(n+1)^6(\lfloor\log_2(e(n+1))\rfloor+2)^5}(1 + \log\|f\|_1)`: `y^{-2-1/(n+1)} < |α − x/y|`.

4. **`AbcInequalityRationals.lean`** (`AbcStatement.AbcInequality`):
   For every `n ≥ 0` and all coprime positive integers `a, b` with `a + b = c`:
   ```math
   c \;\le\; 2^{2^{2^{12n+90}}}\cdot \operatorname{rad}(abc)^{\,1 + \frac{1}{n+1}}.
   ```
   Matches the exact `RationalABC` hypothesis shape of Track C1 (`w1-c-subspace-abc-sol.md`, lines 120–124).

**Standing rule:** Every item in `statements_only.tar.gz` is an **unproved announcement (`sorry`)**. Any deduction using it must carry the label **`Conditional` (unproved external announcement)** and never `External input`.

### 2.3 Goel `2612.01123v1`: exact hypotheses and conclusions

- **Venue & provenance:** Hexagon preprint (`2612.01123v1`, 10 Dec 2026, 23 pp.); Hexagon is non-peer-reviewed; Acknowledgments state *"This work was done overwhelmingly by AI models, steered by the author"*. **Verified from primary text.**
- **Exact hypotheses (§2, §6, §7, Appendix A):**
  - **Theorems 1.1 & 1.2(1):** Assume Alpöge's `EffectiveSubspace.lean` (Goel Thm 2.1) **and** `EffectiveRidout.lean` (Goel Thm 2.2) — verified byte-for-byte identical to the Lean files.
  - **Theorem 1.3(1):** Uses `EffectiveRidout.lean` alone.
  - **Theorems 1.2(2), 1.3(2), 1.4, and Proposition 6.1:** Use `EffectiveSubspace.lean` alone (replacing Ridout by `m = 2` Subspace in Prop. 6.1 drops two exponentials from the threshold to single-exponential `log N_comp^sub ≪ C^6 (1 + log C)^7`, uniform in `b ≥ 2`).
  - **Remark 5.2:** Uses `EffectiveRoth.lean`.
- **Exact conclusions (ALL strictly `Conditional (unproved external announcement)` on Alpöge's `sorry` statements; for real algebraic irrational `ξ` of degree `d ≥ 2`, any base `b ≥ 2`):**
  - **Thm 1.1:** Explicit upper bound `r + s + t ≤ N_stam(d, ‖P_ξ‖₁, b, η)` on stammering prefixes `W U V` with `t ≥ η(r + s)`.
  - **Thm 1.2(1):** For every `C ≥ 1` and `n ≥ N_comp(d, ‖P_ξ‖₁, b, C)`, `p(n, ξ, b) > C n` (effective answer to Konyagin's 2008 question).
  - **Thm 1.2(2):** Explicit `c(d) > 0` and `N₀(d, ‖P_ξ‖₁) ≥ e^{e^7}` **independent of `b`** such that for all `b ≥ 2` and `n ≥ N₀`, `p(n, ξ, b) > c(d)·n (log n)^{1/6}/(log log n)^{7/6}`.
  - **Thm 1.3(1)–(2) & Remarks 4.1–4.2:** Explicit bounds on runs of equal digits (`λ < ⌈(n+1)/(ν+1)⌉ + 2` for `n ≥ N_run`; base-uniform `λ < A n (log log n)^{7/6}/(log n)^{1/6}`); yields Bennett–Bugeaud's effective exponent `v_{eff,b}(ξ) = 0` for every `b ≥ 2`, and a base-uniform digit-change count `≫ (log n)^{7/6}/(log log n)^{7/6}` (noting Bugeaud–Evertse 2008 Thm 3.1 gives the stronger `(log n)^{3/2}/(log log n)^{1/2}`).
  - **Thm 1.4:** Explicit bounds on palindromic and stammering prefixes of continued fractions for `d ≥ 3`.
- **What Goel does NOT claim:** Zero theorems on normality (p. 1 explicitly notes Borel's conjecture *"is still out of reach"*), zero theorems on digit omission, zero statements about the Cantor set or Mahler's question. **Verified from primary text.**

### 2.4 Compatibility of superlinear block complexity with ternary digit omission (`EOP-13`, `EOP-14`, `OB-02`)

**Completely compatible (elementary Paper proof).** If a real number `α` has only finitely many ternary digits equal to `1` (say none past position `M`), then every block of length `n` starting after position `M` lies in `{0, 2}^n`, contributing at most `2^n` distinct blocks, while blocks starting at positions `1, …, M` contribute at most `M` further blocks. Hence
```math
p(n, \alpha, 3) \;\le\; 2^n + M \qquad (\forall n \ge 1).
```
Every known or conditionally announced complexity lower bound for algebraic irrationals — Adamczewski–Bugeaud (`p(n)/n → ∞`), Bugeaud–Evertse (`limsup p(n)/(n(log n)^ζ) = ∞` for `ζ < 1/11`), Stephan (`arXiv:2610.30937` for `ζ < 1/4` and `arXiv:2611.16536` for `ζ < 1/2`, both cited in Goel §1.1 & References [25]–[26]), and Goel's conditional `c(d) n (log n)^{1/6}/(log log n)^{7/6}` — grows sub-exponentially and sits vastly below `2^n`. Thus even if Alpöge's proofs were verified, Goel's results leave `EOP-13`, `EOP-14`, and `OB-02` completely **Open**.

---

## 3. Audit 2 — Track C0 & C1 Prior Art (`[P_m]_T`, `[D_m]_T`, `D_m`, and `abc`)

Notation from [w1-c-subspace-abc-sol.md](w1-c-subspace-abc-sol.md): `b ≥ 2`, nonsquare integer `d > 0`, `q = b^m`, `α = √d`, `P_m = ⌊qα⌋`, `D_m = d q² − P_m²`, finite prime set `T`, `B = {ℓ : ℓ | b}`. Track C0 proves `[P_m]_T = q^{o(1)}`, `[D_m]_T = q^{o(1)}`, `D_m = q^{1+o(1)}` using Evertse (2011) Theorem 1.1 (`External input`).

### 3.1 Exact findings on the three named prior-art sources

1. **Schlickewei (1977) — bibliographic correction verified via Crossref:**
   - The `p`-adic Subspace Theorem is H. P. Schlickewei, *The `p`-adic Thue–Siegel–Roth–Schmidt theorem*, **Arch. Math. (Basel) 29 (1977), 267–270** (DOI `10.1007/bf01220404`; **Abstract/metadata only**; already cited correctly in `w1-c-subspace-abc-sol.md` line 17 and Goel [23]).
   - The prompt's reference `*J. Number Theory* 9, 449–463` does **not** match any 1977 Schlickewei paper in Crossref: Schlickewei's 1977 *J. Number Theory* vol. 9 papers are *On norm form equations* (pp. 370–380, DOI `10.1016/0022-314x(77)90072-5`) and *On linear forms with algebraic coefficients and diophantine equations* (pp. 381–392, DOI `10.1016/0022-314x(77)90073-7`), plus *Acta Arith.* 33 (1977), 183–185. **Do not cite *J. Number Theory* 9, 449–463.**
2. **Evertse (2011), `dio2011-padicsubspace.pdf` — Verified from primary text (rendered PDF):**
   - 9-page Master-course lecture notes (*Master Course Diophantine Equations, Spring 2011*).
   - **Theorem 1.1 (Schlickewei, 1977), p. 1:** Visually confirmed from the rendered page screenshot that the printed hypothesis is literally **`Let r ⩾ n ⩾ 2`**, `C > 0`, `δ > 0`, `S := {∞, p₁, …, p_t}`, linear forms `L_{1,p}, …, L_{r,p}` in `X₁, …, X_n` with algebraic coefficients in `ℂ` (at `∞`) or `\overline{ℚ}_{p_j}` (at `p_j`) in general position; then the primitive solutions `x ∈ ℤ^n` of `(1.1) ∏_{p∈S} |L_{1p}(x) ⋯ L_{rp}(x)|_p ⩽ C‖x‖^{r−n−δ}` lie in finitely many proper linear subspaces of `ℚ^n` (ineffective, Remark 2).
   - **Direct `S`-unit-denominator prior art in the same notes:** The Example on pp. 2–3 proves `|α − x/y| ⩽ y^{-1−δ}` (`y = p^u, p ∤ x`) has finitely many solutions via Theorem 1.1 with `r = n = 2`. **Exercise 4(a) (p. 8)** states the general `S`-unit denominator form `|α − x/y| ⩽ |y|^{-1−δ}` (`y ∈ U_S`), **Exercise 4(b)** covers `x, y ∈ U_S`, and **Exercise 5 (p. 9)** covers `y = p^u − 1`. The notes do **not** treat `[D_m]_T` or `S`-parts of binary quadratic forms.
3. **Bugeaud–Evertse–Győry (`arXiv:1708.08290v1` / *Acta Arith.* 184 (2018), 151–185) — Verified from primary text (§§1–2, §§6–9):**
   - Studies `[f(x)]_S` and `[F(x, y)]_S` for **unrestricted** primitive integer points `(x, y) ∈ ℤ²_prim`.
   - **Theorem 2.4(i) (p. 4):** For a binary form `F` of degree `n ≥ 2` with nonzero discriminant, `[F(x, y)]_S ≪_{F,S,ε} |F(x, y)|^{2/n + ε}`. For `n = 2` (`X² − dY²`), `2/n + ε = 1 + ε` is **trivial** — and necessarily sharp for general `(x, y)` (Pell-type equations `x² − d y² = ℓ^k` give `[F(x, y)]_S = |F(x, y)|` infinitely often).
   - **Theorem 2.5 (pp. 4–5, effective via Győry–Yu / Baker):** Explicitly requires `n ≥ 3` and at least three pairwise non-proportional linear factors.
   - **Sections 7–9 (pp. 35–40):** Applications to greatest prime factors and discriminants of degree `n ≥ 3` fields, plus additional remarks on `f(x)` (`x ∈ ℤ`). Nothing on `⌊b^m √d⌋`, `D_m`, or `y = b^m`-restricted binary quadratic forms.
   - **Verdict:** BEG is **not** prior art for Track C0 and should not be cited as containing C0.

### 3.2 Attribution verdict for Track C0 and Track C1

- **C0 part (a) `[P_m]_T = q^{o(1)}` and part (b) `D_m = q^{1+o(1)}`:** **Known consequences of Ridout's theorem** (Ridout, *Mathematika* 4 (1957), 125–131; `p`-adic generalization *Mathematika* 5 (1958), 40–48). Setting `S = T ∪ B`, `g = gcd(P_m, q)`, `x = P_m/g`, `y = q/g → ∞`, Ridout's inequality `|√d − x/y| ∏_{ℓ∈S} |x|_ℓ |y|_ℓ > y^{-2−ε}` immediately yields `|q√d − P_m| > [P_m]_S (q/g)^{-ε} ≥ [P_m]_T q^{-ε}`, which gives both `[P_m]_T < q^ε` (since `|q√d − P_m| < 1`) and `D_m = (q√d + P_m)(q√d − P_m) > q^{1−ε}`. Explicitly in print for `b = 2` in Adamczewski–Faverjon (long manuscript, p. 2: `|x − p_k/2^{n_k}| > 2^{-(1+ε)n_k}`) and as Evertse (2011) Exercise 4(a). **Do not claim novelty for (a) or (b); cite Ridout (1957/1958) alongside Evertse Thm 1.1.**
- **C0 part (c) `[D_m]_T = q^{o(1)}`:** For `ℓ ∈ B`, `v_ℓ(D_m) = 2 v_ℓ(P_m)` eventually from part (a). For `ℓ ∈ T \ B`, `w1-c-subspace-abc-sol.md` applies Evertse's Theorem 1.1 with `r = n = 2` and the `ℓ`-adic linear forms `X − α_ℓ Y, X + α_ℓ Y` (`|P_m² − d q²|_ℓ = |D_m|_ℓ`). This is a **routine textbook corollary of the `p`-adic Subspace Theorem** (Schlickewei 1977), though no exact published statement for `D_m = d b^{2m} − ⌊b^m √d⌋²` was found in the sources checked. Frame honestly as *"a direct application of Schlickewei's `p`-adic Subspace Theorem (Evertse 2011, Theorem 1.1)"* with **no novelty claim**.
- **C1 (`abc` applied to `rad(P_m)`, `rad(D_m)`):** No prior paper applying `abc` to `rad(⌊b^m √d⌋)` or `rad(d b^{2m} − ⌊b^m √d⌋²)` was found via web/OpenAlex/arXiv searches (note related Subspace-Theorem literature such as Bugeaud–Corvaja–Zannier, *Math. Z.* 243 (2003), 79–84, on `gcd(a^n−1, b^n−1)`, unread here). Because no MathSciNet/zbMATH search was run, prior art for C1 remains **Open — requires human library check**, and C1 itself stays strictly **`Conditional` (on rational `abc`)**.

---

## 4. Audit 3 — Candidate P v6 & Track D1 Priority Checks

### 4.1 Dubickas (2019), *Appl. Anal. Discrete Math.* 13, 346–360 — **Verified from primary text**

All 15 pages visually rendered and read from the Wayback snapshot (`20200508214314`) of `doiserbia.nb.rs/img/doi/1452-8630/2019/1452-86301900014D.pdf` (live host timed out again on 11 Dec 2026):

- **Abstract (p. 346) & Theorem 1 (p. 347):** For **any** `A ⊆ ℕ` (positive integers), `U(A, N) := #{i : a_i ≤ N}` and `V(A, N) := #{(i, j) : a_i + a_j ≤ N}` (ordered pairs, `i = j` allowed, multiplicities counted). For `α ∈ (0, 2]`, `ω_α(A) = limsup U(A, N)/N^{α/2}` and `σ_α(A) = limsup V(A, N)/N^α` satisfy
  ```math
  (1)\quad \omega_\alpha(A)^2 \;\ge\; K(\alpha)\,\sigma_\alpha(A), \qquad K(\alpha) := \frac{4\Gamma(\alpha)}{\alpha\,\Gamma(\alpha/2)^2},
  ```
  with `K(α)` best possible. At `α = 1`, `K(1) = 4/π`, giving
  ```math
  (4)\quad \omega_1(A)^2 \;\ge\; \frac{4}{\pi}\,\sigma_1(A).
  ```
  The previously garbled relation symbol is visually confirmed to be **`≥`**.
  **Priority consequence (closes Phase 58's #1 open question):** Because Theorem 1 / eq. (4) holds for **every** `A ⊆ ℕ` with arbitrary `σ₁(A)`, Candidate P v6's limsup bound `limsup A_b(N)/√N ≥ 2√(K_b⁺/π)` is **Dubickas's inequality (4) applied to `A = {i : d_i ≠ 0}` once the carry argument supplies `σ₁(A) ≥ K_b⁺`**. Novelty in the limsup half rests on the all-radix pair-density constants `K_b⁺` and their Ridout-free derivation, not on the sumset inequality itself.
- **Corollary 2 (p. 347):** Sumset without multiplicities, `ω_α(A)² ≥ 2 K(α) ω_{2α}(A + A)` for `α ∈ (0, 1]`, sharp for `α ∈ (0, 1/2)`.
- **Theorem 3 (p. 348) — fully verified:** For any square-free integer `d > 1`, letting `D(√d, N)` count the 1s among the first `N` binary digits of `√d`, there is an effectively computable `N₀(d) ∈ ℕ` such that
  ```math
  (5)\quad D(\sqrt{d}, N) \;>\; \sqrt{2N} - 2 \qquad (\forall N \ge N_0(d)),
  ```
  and
  ```math
  (6)\quad \limsup_{N \to \infty} \frac{D(\sqrt{d}, N)}{\sqrt{N}} \;\ge\; \sqrt{\frac{8}{\pi}}.
  ```
  Visually confirmed on p. 348 that Dubickas quotes Vandehey [13] cleanly as `D(√2, N) ≥ (2/√(2√2 − 1) − ε)√N` (`1.479078…`) and notes *"The result with `√(8/π)` is also announced in [13]"*, and quotes Rivoal [11, Cor. 2] as `D(√d, N) > (1 + o(1))√N` (with a literal misprint *"where `o(1) → 1`"*).
- **Proof of Theorem 3 & exact pair-count conversion (Section 4, pp. 357–359):** Writes `√d = ∑_{i=0}^∞ d_i 2^{q−i}` (`d₀ = 1`, `q = ⌊log d/(2 log 2)⌋`), `r(m) = ∑_{i+j=m} d_i d_j`, `T(R) = 2^{2q} ∑_{m=0}^∞ r(m+R)/2^m ∈ ℕ`, shows `2^{2q+2} | T(R)` for `R ≥ 2q+2` except at most `√(2N)` odd `R` with `d_{(R-1)/2} = 1`, obtaining `(28) ∑_{R=0}^{N-1} r(R) > 2(N − √(3N)) − 1/2`. Setting `A = {i + 1 : i ≥ 0, d_i = 1}` gives `D(√d, N) = U(A, N)` (29) and `V(A, N+1) = ∑_{R=0}^{N-1} r(R) > 2(N − √(3N)) − 1/2` (30), so `σ₁(A) ≥ 2` (**binary leading constant `K₂ = 2`**). Then `U(A, N)² ≥ V(A, N+1)` gives (5) and eq. (4) gives (6).
- **Scope exclusions:** Strictly **base 2** and strictly **`√d`** (`d > 1` square-free; monic `X² − d`). No general radix `b ≥ 3`, no non-monic leading coefficient, no `liminf > √2`, and **no** additive `N^{1/10}` overshoot above `√(8N/π)`.

### 4.2 Adamczewski–Faverjon (2012), *C. R. Math.* 350, 1–4 — **Verified from primary text**

All 4 pages visually rendered and read (`af_pdf.pdf`, open access at `comptes-rendus.academie-sciences.fr`), plus §§1–3.2 of the 17-page long manuscript (`af_long.md`):

- **Théorème 1 (p. 2):** Let `x` be an irrational real algebraic number of degree `d ≥ 2`, `b ≥ 2` an integer, `α := x − ⌊x⌋ + 1` with primitive minimal polynomial `A_d X^d + ⋯ + A₀ ∈ ℤ[X]` (`A_d > 0`), `H := max|A_i|`, and `ε ∈ (0, 1/2]`. Put
  ```math
  C \;=\; \frac{1}{b-1}\Bigl(\frac{1-\varepsilon}{d\,(A_d + 1)}\Bigr)^{1/d}.
  ```
  Then `P(x, b, N) > C N^{1/d}` for every `N > max{ d(4(b−1)H)^{d+1}, ((6d²/(ε(b−1)^{d−1})) log²(6d²/(ε(b−1)^{d−1})))^d }`. The proof is elementary and effective (**Liouville's inequality**, no Roth/Ridout), valid for **every integer base `b ≥ 2`** and **every non-monic `A_d ≥ 1`**.
- **Exact `d = 2` monic specialization (`A₂ = 1`):** `C = √(1 − ε)/(2(b − 1)) → 1/(2(b − 1))` as `ε → 0`. Comparison against Bugeaud (2012, p. 177, with Ridout) and Candidate P v6 (`√K_b⁺`, `√((23/20)K_b⁺)`, `√(β₂ K_b⁺)`, `2√(K_b⁺/π)`):

| `b` | A–F (`ε → 0`) `1/(2(b−1))` (effective, Ridout-free) | Bugeaud + Ridout `1/(b−1)` (ineffective) | Candidate P `√K_b⁺` (Ridout-free) | Candidate P Lean `√((23/20)K_b⁺)` (Ridout-free) | Candidate P 435-leaf floor `√(B K_b⁺)` (`B = 585561/500000`) | Candidate P `2√(K_b⁺/π)` (Ridout-free) | Ratio `√K_b⁺ / A–F` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0.50000 | 1.00000 | 1.41421 | 1.51658 | 1.53044 | 1.59577 | 2.83× |
| 3 | 0.25000 | 0.50000 | 1.00000 | 1.07238 | 1.08218 | 1.12838 | 4.00× |
| 4 | 0.16667 | 0.33333 | 1.29099 | 1.38444 | 1.39709 | 1.45673 | 7.75× |
| 8 | 0.07143 | 0.14286 | 1.25357 | 1.34430 | 1.35659 | 1.41450 | 17.55× |
| 10 | 0.05556 | 0.11111 | 1.24722 | 1.33749 | 1.34972 | 1.40734 | 22.45× |

(**Finite certificate**: rounded comparison decimals evaluated in Python to 5 places; for asserted lower bounds use exact radicals or downward-rounded decimals such as `1.530439`, `1.35658`, `1.33749`.) Adamczewski–Faverjon **is** the effective all-radix `√N`-scale prior art (all positive primitive leading coefficients, base-`b` logs in the threshold), and across the five displayed bases Candidate P v6 exceeds it by factors of `2.83×` to `22.45×` (elementary `√K_b⁺`) and `3.03×` to `24.07×` (Lean `√((23/20)K_b⁺)`).

### 4.3 Rivoal (2008), *On the bits counting function of real numbers* — **NEW: Verified from primary text (author preprint)**

All 16 pages of Tanguy Rivoal's author preprint `binreal.pdf` (Wayback `20180722225132id_`, SHA-256 `060032757c32e146078c542e72c793aaaf854b48cf264517493ff7d77a3a690e`; published *J. Aust. Math. Soc.* 85 (2008), 95–111) were visually rendered and read. This yields **two critical findings for Track D1**:

1. **Binary popcount multiplication inequality is prior art (Theorem 1(ii), preprint p. 3, proof p. 6):**
   Let `B(m) = w_2(m)` be the binary popcount of `m ∈ ℕ` and `B_n(x) = #{j ≤ n : x_j = 1}` count binary 1s in the integer part and first `n` fractional places of `x > 0`. Rivoal proves:
   ```math
   \text{For irrational } x > 0 \text{ and integer } y \ge 1:\qquad B_n(x y) \;\le\; B_n(x)\cdot B(y) + B(y).
   ```
   Track D1's eq. (1) (`A_b(N; my) ≤ W_b(m) A_b(N; y) + L_b(m)`) is the **fractional-only, all-radix (`b ≥ 2`) analogue** (with sharp fractional carry allowance `L_b(m) = max_{0≤j<m} w_b(j)` and digit-amplification weight `W_b(m) = max_{1≤d<b} w_b(md)`). In binary (`b = 2`), `W_2(m) = B(m)`, so Rivoal Theorem 1(ii) must be cited explicitly as binary prior art.
2. **Binary non-monic class-S popcount bound and exact crossover against Track D1 (Corollary 1(i), preprint p. 3; cited as Corollary 2 in the published paper by Dubickas p. 348):**
   For any irrational algebraic `α > 0` in **class S** (minimal polynomial `a_d X^d + ⋯ + a_1 X + a_0` with `a_0 < 0` and `a_j ≥ 0` for `j ≥ 1`),
   ```math
   B_n(\alpha) \;\ge\; B(a_d)^{-1/d}\,n^{1/d}\,(1 + o(1)).
   ```
   (Corollary 1(ii) extends this to `P(β) = a + b Q(β)^{-1}` with `(B(p) B(q))^{-1/δ} n^{1/δ}(1+o(1))`.)
   For binary quadratics `a X² + b₁ X − c = 0` (`a, c > 0`, `b₁ ≥ 0`, e.g. `a X² − 2 = 0`), Rivoal gives **`w_2(a)^{-1/2} √n (1+o(1))`** (square-root loss in `w_2(a)`), whereas Track D1 transfers monic bounds via `1/w_2(m)` (linear loss in the minimum popcount of a multiple `m` of `a_⊥`):

| Leading coeff `a` | `w_2(a)` | Optimal multiple `m` (`w_2(m)`) | Rivoal (2008) class-S `1/√w_2(a)` | BBCP + Ridout `1/√a` (all quad.) | D1 eventual transfer (Paper proof) `√(23/10)/w_2(m)` | D1 435-leaf floor `√(2B)/w_2(m)` | D1 limsup (Paper proof) `√(8/π)/w_2(m)` | Winner in binary (class S) |
| ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| 3 | 2 | `m = 3` (`2`) | 0.70711 | 0.57735 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |
| 5 | 2 | `m = 5` (`2`) | 0.70711 | 0.44721 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |
| 7 | 3 | `m = 7` (`3`) | **0.57735** | 0.37796 | 0.50553 | 0.51015 | 0.53192 | **Rivoal (2008)** |
| 11 | 3 | `m = 33` (`2`) | 0.57735 | 0.30151 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |
| 13 | 3 | `m = 65` (`2`) | 0.57735 | 0.27735 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |
| 15 | 4 | `m = 15` (`4`) | **0.50000** | 0.25820 | 0.37914 | 0.38261 | 0.39894 | **Rivoal (2008)** |
| 19 | 3 | `m = 513` (`2`) | 0.57735 | 0.22942 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |
| 37 | 3 | `m = 262145` (`2`) | 0.57735 | 0.16440 | **0.75829** | **0.76522** | **0.79788** | **Track D1** |

(**Finite certificate**: exact formulas evaluated in Python to 5 decimals.)
**Exact scope separation for Track D1:**
- Rivoal (2008) is strictly **binary** (`b = 2`) and restricted to **class S** (and the rational-function class of Cor. 1(ii)), with no second-order overshoot and no multiple-minimization `min_{a_⊥ | m} w_2(m)`.
- For binary **class-S** quadratics at `a = 7, 15` (and whenever `min_{a_⊥|m} w_2(m) ≥ 3` while `w_2(a)` is small enough that `1/√w_2(a) > √(8/π)/w_2(m)`), **Rivoal (2008) already beats Track D1's leading constant**.
- Track D1 strictly beats Rivoal whenever `a_⊥` has a 2-bit multiple (e.g. `a = 3, 5, 9, 11, 13, 17, 19, 37`), beats BBCP+Ridout (`1/√a`) off class S even at `a = 7, 15`, is completely unconflicted by Rivoal in **every base `b ≥ 3`**, and transfers the `N^{1/10}/w_2(m)` binary overshoot.
- *Citation hygiene note for `w1-d-quad-nonmonic-sol.md`:* Line 167 cites Bennett–Bugeaud as *Acta Arith.* 152 (2012), pp. 259–270; Crossref DOI `10.4064/aa155-3-3` confirms the published venue is ***Acta Arith.* 155 (2012), 259–269**. Confirming Rivoal's published Corollary numbering (`Cor. 2` vs preprint `Cor. 1`) and printed page 97 in *J. Aust. Math. Soc.* 85 (2008) remains **Open — requires human library check**.

### 4.4 Forward citations (**Abstract/metadata only**, OpenAlex / arXiv / Semantic Scholar / Hexagon, 11 Dec 2026)

| Target | Citing works found in open indices | Any all-radix `K_b⁺`, Ridout-free `liminf > √2`, `N^{1/10}` overshoot, or divisor-`W_b(m)`? |
| --- | --- | --- |
| Dubickas (2019) | OpenAlex: 1 citing work (Dubickas 2023, *Gaps in a sumset of a polynomial with itself*); Semantic Scholar: 0 | **No** |
| Vandehey (`arXiv:1711.01722` / *Integers* 18 (2018) A30) | OpenAlex: 1 citing work for arXiv (`coe-2025-6bfj1`, unrefereed); 0 for Zenodo copy | **No** (Remark 7.1 still unproved) |
| Adamczewski–Faverjon (2012) | OpenAlex: 11 citing works (latest 2020: Kaneko 2014/2016/2017/2018, Bailey–Borwein 2012, Adamczewski 2013, Dubickas 2019, Vandehey 2017, Faverjon 2020 thesis) | **No** |
| Rivoal (2008) | OpenAlex: 24 citing works (incl. Dubickas 2019, Vandehey 2017/2018, Kaneko 2010/2012/2014/2016, Fischler–Rivoal 2017, Becher–Madritsch 2022, Yu `2612.06532`/`2612.11441`) | **No** all-radix `K_b⁺`, no `liminf > √2`, no `N^{1/10}`, no `W_b(m)` |
| BBCP (2004) | OpenAlex: 57 citing works (2026 items: Yu `2612.06532`/`2612.11441`, Manai `2606.08325`/`2609.24665`, Kaneko–Oshima `2609.15590`; 2024: Kanado–Saito `2412.02337`) | **No** |
| Bugeaud (2012, CUP) | OpenAlex: 30 (2025) + 47 (2026); relevant preprints are Stephan `2610.30937` (and `2611.16536` via Goel), Becher–Bugeaud `2612.09007`, Becher–Lew Deveali `2607.06773`, Yu `2612.06532`/`2612.11441` | **No** |
| Hexagon (10 Dec 2026) | Keyword search for *normal numbers* (0 hits), *algebraic irrational* (Goel only) | **No** |

**MathSciNet and zbMATH were not searched** (`Open — requires human library check`).

### 4.5 Recommended edits for `PRIORITY_AND_READINESS.md` (advisory only — file NOT edited here)

1. **Dubickas (2019) bullet:** Replace `Verification status: Open` with the verified primary-text findings of §4.1 (`≥` symbol confirmed; Theorem 1 holds for every `A ⊆ ℕ` so the limsup half follows from eq. (4) once the carry proof gives **`σ₁(A) ≥ K_b⁺`**; ordered pairs `i = j` allowed; Theorem 3 on p. 348 with effective `D(√d, N) > √(2N) − 2` using Dubickas's `d₀ = 1` indexing and `limsup ≥ √(8/π)`; square-free `d > 1`, base 2 only; no `N^{1/10}` overshoot; read via Wayback `20200508214314` of the publisher PDF).
2. **Adamczewski–Faverjon (2012) bullet:** Replace `Verification status: Open` with Théorème 1 (`C = (b−1)^{-1}((1−ε)/(d(A_d+1)))^{1/d}`, effective, Ridout-free, all bases `b ≥ 2`), giving `1/(2(b−1))` for monic quadratics (`2.83×`–`22.45×` below `√K_b⁺`).
3. **Add Rivoal (2008):** Record Theorem 1(ii) (`B_n(xy) ≤ B_n(x)B(y) + B(y)`) and Corollary 1(i)/2 (`B(a_d)^{-1/d} n^{1/d}(1+o(1))` for binary class S), noting the exact binary non-monic crossover with Track D1 at `a = 7, 15` (and keeping published Corollary numbering flagged for a quick human check).
4. **Retain `Global priority is Open`** pending MathSciNet/zbMATH forward citations and primary texts of Kaneko (2010, 2012).

---

## 5. Audit 4 — External Open-Problem & Occurrence Leads (`EOP-07`–`EOP-14`, `OB-02`)

Baseline read from [docs/benchmarks/open-problems.toml](../../docs/benchmarks/open-problems.toml) and [docs/benchmarks/occurrence-benchmarks.toml](../../docs/benchmarks/occurrence-benchmarks.toml).

| ID | Problem | External papers / preprints checked in Phase 59 | What each external source settles | What it leaves open | Status & reading tag |
| --- | --- | --- | --- | --- | --- |
| **EOP-07** | Borel's conjecture: every irrational algebraic number is normal | Goel `2612.01123v1` (§1); A–F long manuscript (§1); Kanado–Saito `arXiv:2412.02337` (abstract: zeta-mean criterion equivalent to `b`-normality of algebraic `α > 0`); Stephan `2610.30937` & `2611.16536` (`limsup p(n)/(n(log n)^ζ) = ∞`, `ζ < 1/2`) | Equivalent analytic criterion (Kanado–Saito); sharper ineffective complexity (Stephan); **Conditional (unproved external announcement)** effective complexity (Goel) | Normality of **any** single irrational algebraic number in **any** base | Goel (`Conditional`), A–F: **Verified from primary text**; Kanado–Saito, Stephan: **Abstract/metadata only**. Project status **Internal analogue only** / mathematically **Open** |
| **EOP-08** | Normality of `ln 2` | None new found (OpenAlex / Hexagon 2026) | Nothing beyond registry baseline (Bailey–Crandall conditional on Hypothesis A) | Simple and full normality of `ln 2` in every base | **Open — requires human library check**; project status **Internal analogue only** |
| **EOP-09** | Normality of `π` | Yin-Kai Yu, `arXiv:2612.06532` (3 Dec 2026: base-`b` irrationality exponent of `π` equals 1) and `arXiv:2612.11441` (7 Dec 2026: Ridout-type inequality for `π`, `|π − p/q| > s_P(|p|) s_D(q)/q^{2+ε}`, superlinear `limsup p_b(k)/k ≥ 2`; unrefereed, Lean 4 artifacts) | Claims Ridout-type approximation and `limsup p_b(k)/k ≥ 2` for `π` (unrefereed) | Simple and full normality of `π` (`2612.11441` abstract itself states a construction of transcendental numbers obeying the same Ridout bounds with arbitrary digit measures — abstract-level claim that Ridout alone cannot resolve normality) | **Abstract/metadata only** (unrefereed, not re-verified). Benchmark stays **Open** |
| **EOP-10** | Normality of `e` | None new found | Nothing beyond registry baseline (Adamczewski 2010 subword complexity) | Simple and full normality of `e` in every base | **Open — requires human library check**; project status **Internal analogue only** |
| **EOP-11** | Explicit normal numbers of bounded type | None new found (note: a web-search summary falsely claimed bounded partial quotients contradict normality; rejected as hallucinated and unused) | Registry baseline: non-constructive existence (Kaufman 1980; Queffélec–Ramaré 2003) | Any explicit named constant of bounded type proved normal | **Open — requires human library check**; project status **Partially resolved** |
| **EOP-12** | Reciprocal Fermat constant & divisibility-chain Lambert series | Sude v1.0.0 (Sep 2026, already in registry; not re-run here) | Registry baseline: irrationality (Golomb 1963), public Lean disjunctivity/nonnormality (Sude 2026) | Exact discrepancy closed form & extremizers, rationality of ones density, non-chain supports | **Abstract/metadata only**; **Open — requires human library check**; project status **Partially resolved** |
| **EOP-13** | Mahler's question (1984): irrational algebraic number in middle-thirds Cantor set `C`? | Schleischitz `arXiv:1812.10689v4` (*ETDS* 2021), Thm 4.2 (read); A–F long §1 (read); Goel `2612.01123v1` (read); Becher–Bugeaud `arXiv:2612.09007` (5 Dec 2026, abstract: uncountably many **Liouville** numbers in `C` normal to every `r` with `3 ∤ r`); Becher–Lew Deveali `arXiv:2607.06773` (abstract) | Counting upper bound `|S(C, N, n)| ≪ N^{2nD}` (`D = log 2/log 3`, nontrivial for `n ∈ {1,2,3}`, Schleischitz Thm 4.2); transcendental/Liouville normal constructions in `C` (Becher–Bugeaud) | Existence or nonexistence of an irrational algebraic number in `C` (Schleischitz explicitly calls it *"a famous open conjecture of Mahler"*) | Schleischitz, A–F, Goel (`Conditional`): **Verified from primary text**; Becher–Bugeaud: **Abstract/metadata only**. Benchmark stays **Open** |
| **EOP-14** & **OB-02** | Weak Borel: every base-`b ≥ 3` digit occurs infinitely often in every algebraic irrational; `OB-02` = ternary `√2` | A–F long §1 (read); Goel `2612.01123v1` (read, §2.4); Dubickas (2019) & Rivoal (2008) (read) | Unconditional: ≥ 2 distinct digits infinitely often, `p(n)/n → ∞`, nonzero-digit `√N` counts (`A–F`, Candidate P); **`Conditional (unproved external announcement)`**: Goel's effective `p(n) > c(d) n (log n)^{1/6}/(log log n)^{7/6}` | Infinite occurrence of **any single prescribed digit** in base `b ≥ 3` (e.g., ternary `1` in `√2`); superlinear complexity is compatible with digit omission (§2.4) | **Verified from primary text** (A–F, Goel `Conditional`, Dubickas, Rivoal). `EOP-14` and `OB-02` stay **Open** |

**Zero benchmark statuses (`BC-01`–`BC-50`, `OB-02`, `EOP-07`–`EOP-14`) change.**

---

## 6. Consolidated Human Library-Check List

| # | Item | Why it matters | Status |
| --- | --- | --- | --- |
| 1 | MathSciNet / zbMATH forward-citation search for Dubickas (2019), Vandehey (2018), Adamczewski–Faverjon (2012), Rivoal (2008), BBCP (2004), Bugeaud (2012), plus `abc` + digits/radicals of `⌊b^m√d⌋` | Required before any priority claim on Candidate P v6, Track C1, or Track D1 | **Open — requires human library check** |
| 2 | Kaneko (2010, *J. Aust. Math. Soc.* 89; 2012, *UDT* 7; 2011 AIP survey) primary texts | Complete digit-change / non-monic comparison for Candidate P v6 and Track D1 | **Open — requires human library check** |
| 3 | Published journal PDF of Rivoal (*J. Aust. Math. Soc.* 85 (2008), 95–111) | Confirm published Corollary numbering (`Cor. 2` vs preprint `Cor. 1`) and p. 97 remark | **Open — requires human library check** (low risk; preprint verified in full) |
| 4 | Ridout (1957, 1958) & Schlickewei (*Arch. Math.* 29, 1977) primary PDFs | Confirm exact published form for `[D_m]_T` attribution in Track C0 | **Open — requires human library check** |
| 5 | Live publisher PDF or print copy of Dubickas (2019) | Confirm identity with Wayback `20200508214314` copy (low risk) | **Open — requires human library check** |
| 6 | Alpöge X announcement post, future proof release, and Lean compilation of the 41 statement files | Governs every `Conditional` statement depending on Alpöge / Goel | **Open** (statements only as of 11 Dec 2026, 09:31 UTC) |

---

## 7. Evidence Ledger

| Statement | Label |
| --- | --- |
| Alpöge archive (41 files, 7,424 lines, 41 `sorry`, SHA-256 `8320c39d…6796`, byte-identical to 7 Dec release) & Lean statements of Effective Subspace / Ridout / Roth / rational `abc` | **Verified from primary text** (statements only); **`Conditional`** if used as input |
| Goel `2612.01123v1` hypotheses, conclusions (Thms 1.1–1.4, Prop. 6.1), and compatibility of superlinear complexity with ternary digit omission | **Verified from primary text**; Goel's deductions are strictly **`Conditional (unproved external announcement)`**; compatibility argument is an elementary **Paper proof** |
| Evertse (2011) Theorem 1.1 (`r ⩾ n ⩾ 2` visually confirmed), Exercises 4–5; Bugeaud–Evertse–Győry (2018) Thms 2.4–2.5 (degree-2 triviality / `n ≥ 3` restriction) | **Verified from primary text** (`External input` for Evertse/Schlickewei) |
| Track C0: `[P_m]_T = q^{o(1)}`, `D_m = q^{1+o(1)}` from Ridout (A–F long p. 2, Evertse Ex. 4(a)); `[D_m]_T = q^{o(1)}` via Schlickewei `r = n = 2` | **External input** (Ridout 1957/1958, Schlickewei 1977) + **Paper proof**; **Open** for an explicit prior citation of `[D_m]_T` |
| Track C1: rational `abc` radical exponent 1 for `P_m`, `D_m` | **`Conditional`** (rational `abc`); prior-art search **Open — requires human library check** |
| Dubickas (2019) Thm 1 (`≥`, arbitrary `A ⊆ ℕ`), Cor. 2, eq. (4), Thm 3 p. 348 (`√(2N) − 2`, `√(8/π)`), pair-count proof pp. 357–359 | **Verified from primary text** (Wayback copy); **`External input`** |
| Adamczewski–Faverjon (2012) Théorème 1 (effective, Ridout-free, all bases) and `d = 2` monic table | **Verified from primary text** (`External input`); ratio table is a **Finite certificate** |
| Rivoal (2008) Thm 1(ii) (`B_n(xy) ≤ B_n(x)B(y)+B(y)`) and Cor. 1(i)/2 (`B(a_d)^{-1/d} n^{1/d}` for binary class S), plus Track D1 crossover table at `a = 7, 15` | **Verified from primary text (author preprint)** (`External input`); crossover table is a **Finite certificate** |
| Forward-citation lists (OpenAlex, arXiv, Semantic Scholar, Hexagon) & Crossref metadata (Schlickewei 1977, Ridout 1957/1958, Bennett–Bugeaud *Acta Arith.* 155 (2012), 259–269) | **Abstract/metadata only** |
| `EOP-07`–`EOP-14` and `OB-02` | **Open** (no benchmark status changes) |

> Cross-model review is not independent human peer review. Every theorem number, page, constant, and citation not marked **Verified from primary text** above remains unverified and may not be quoted as verified.
