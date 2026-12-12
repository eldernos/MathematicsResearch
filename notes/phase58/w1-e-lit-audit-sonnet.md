# Phase 58 Wave I — Track E: independent literature and priority audit (Sonnet, high)

- **Owner:** Sonnet (`claude-sonnet-5-5`, high), independent literature auditor. Branch `research/phase-58-classical-digit-distribution`, base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. Lookups made on 10 December 2026 (local), from a Windows host with the public internet. No Hail run was needed (no build, no Lean, no LaTeX).
- **Owned file (only this was written):** this note. `papers/`, `docs/`, Lean, scripts, the registry and the manifest are untouched. No `git commit`. Downloaded sources and scratch scripts live in `%TEMP%\e58`, outside the repository.
- **Evidence labels** (repository vocabulary): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. In this note, "Verified primary text" means I read the printed or arXiv text myself in this audit. "Verified (metadata/abstract)" means a publisher, arXiv or OpenAlex record. "Quoted via X" means a statement reproduced by a secondary source I read. Everything else is `Open — requires human library check`. **Cross-model review is not independent human peer review.** No benchmark status (`BC-01`–`BC-50`, `BF-*`, `OB-*`, `EOP-*`) changes.
- **What I could not see:** `notes/phase58/` was empty when I started (only untracked directory), so Tracks A, B and C were audited from the claims in the task statement and from the repository's earlier notes, not from their Wave I write-ups. Every comparison below is therefore conditional on the claim as stated in the task.

---

## 0. Bottom line (decision table)

| # | Question | Finding | Label / status |
| --- | --- | --- | --- |
| 1 | Are the all-radix quadratic bounds (Track C) already published? | **Published $\sqrt{N}$-scale nonzero-digit prior art exists for every base $b \ge 2$:** Bugeaud (2012) Thm 8.5 with the Ridout refinement gives `(1−ε)/(b−1)·√N` for monic quadratics (`External input`, Verified primary text), and Adamczewski–Faverjon (2012) gives an effective `N^{1/d}` bound whose constants remain unread (`Open — requires human library check`). **What was NOT found in any reachable source** is a Ridout-free Vandehey-type argument for $b \ge 3$ or a constant of size $K_b$ / $K_b^+$ (`(3b−2)/(2(b−1))` even, approaching `3/2`; `(b²+D_b)/((b−1)(2b+3)/2+D_b)` odd, approaching `1`). For `b = 2` (`K_2 = K_2^+ = 2`), the elementary formulas reproduce `√2` (Vandehey Thm 1.1) and `√(8/π)` (Dubickas, abstract level). | **External input** (prior art); Track C priority `Open` |
| 2 | Is `limsup ≥ √(8/π)` for `√2` new? | **No, and it was announced earlier than the repository ledger says.** Vandehey's *Remark 7.1* (arXiv v1 §7 and the published *Integers* 18 (2018) A30 page 6) states, without proof, that "it appears that we can show" `nz(N) ≥ (√(8/π) − ε) N^{1/2}` infinitely often. Dubickas (2019) proves it (abstract level only). `candidate-p-…-v5/PRIORITY_AND_READINESS.md` does not mention Remark 7.1. | **Verified primary text** (Vandehey); Dubickas **abstract-only** |
| 3 | Do Kaneko / Bugeaud digit-*change* theorems cover the Track C observable? | **No.** Digit changes `γ`, nonzero digits `ν`, and digit sums are different observables. Bugeaud's own paper (`NbChang1.pdf`) is polylogarithmic. Kaneko's `N^{1/D}` change bounds carry hypotheses that monic quadratics do not satisfy. Only the one-way relation `ν ≥ γ/2 + O(1)` links them. | **Verified primary text** (Bugeaud preprint, book §8.4; relation quoted from Kaneko–Kawashima eq. (2), read) |
| 4 | Track A: do published results decide EOP-13 / EOP-14 / OB-02? | **No.** Bugeaud's 2012 book (p. 176, read) still calls Mahler's statement a *conjecture* and says its own Theorem 8.3 is "too weak" for it. No source I could reach decides any case. | **Open** (all three stay `Open`) |
| 5 | Track B: is the zero-entropy removal / entropy inequality new? | **Mostly no.** Becher–Carton–Figueira Thm 2 (binary, read and rendered) already gives `h̲(x+y)`, `h̄(x+y)` control by `h̄(y)`; in particular a finite deterministic summand (`h̄ = 0`) changes neither block entropy. The inequality `H₂(p) + (1−p)log 3` is the 4-ary Fano function already used in Phase 50 Cor. A.3–A.4, and the threshold `1 − log₄ 3` is Phase 50's `log(4/3)` normalized. | **External input** (BCF, Rauzy, Fano); novelty for Track B limited to the specific families, `Open` pending its text |
| 6 | Update `candidate-p` to v6 in Wave III? | **Conditionally yes**, only if Track C's all-radix theorem survives adversarial review and formalization. See §5 for the exact gate. | decision input |
| 7 | Reopen `candidate-r-farey-multipliers-v1`? | **No.** Nothing in this audit touches Berend–Boshernitzan multipliers. Default (leave untouched) stands. | no change |

**First missing verification / priority item (single most important):** a human check of the **full text of Dubickas, *Appl. Anal. Discrete Math.* 13 (2019) 346–360** — does its sharp sumset inequality (`λ(A)² ≳ 4μ(A)/π`, relation symbol lost in every extraction I could reach) apply to *any* set `A` with prescribed pair multiplicity `μ`, and does the paper itself note base-`b` or quadratic-irrational extensions? If yes, the limsup half of Track C (`2√(K_b/π)`) is *his inequality with `μ = K_b`*, and novelty is confined to the carry-weight constants `K_b` and the radix bookkeeping. The PDF at `doiserbia.nb.rs` timed out again from this host.

---

## 1. Source-read ledger (what was actually read)

| Source | How obtained | Status | SHA-256 of file read |
| --- | --- | --- | --- |
| Vandehey, *On the binary digits of √2*, arXiv:1711.01722v1 (6 Nov 2017), 6 pp. | `arxiv.org/pdf/1711.01722v1`, text extracted | **Verified primary text**: Thm 1.1, Thm 1.2, §7 proof, Remark 7.1, §8–9, references | `b92f45b6…7f68` |
| Vandehey, *Integers* 18 (2018) #A30, 7 pp. | `math.colgate.edu/~integers/s30/s30.pdf` | **Verified primary text, font-garbled**: Theorems 1 and 2 numbered as such; Remark 7.1 with `√(8/π)` and `N^{1/2}` on p. 6 of the PDF is present. Exact symbols of Thm 2 not re-read from the published copy (the arXiv text is the reading copy). | `68ae5bb2…1d00` |
| Becher–Carton–Figueira, arXiv:2406.18383 (v2, 5 Jun 2025, title *Rauzy complexity and block entropy*; v1 title *Rauzy dimension and finite-state dimension*), 12 pp. | `arxiv.org/pdf/2406.18383` (the task's `rauzy.pdf`) | **Verified primary text**: Thm 1, Thm 2 (page 3 rendered as an image to read the over/underlines), proof of Thm 2 (§3), Prop 4 | `8b3f0262…39e4` |
| Bugeaud, *On the b-ary expansion of an algebraic number* (the task's `NbChang1.pdf`), 16 pp. | `irma.math.unistra.fr/~bugeaud/travaux/NbChang1.pdf`; the PDF text layer is font-encoded, so I rendered pages 1–2 as images | **Verified primary text for p. 1–2 only** (abstract, introduction, Thm 1). Pages 3–16 not read. Preprint with no date on the page; OpenAlex and a web summary date the journal version to *Rend. Sem. Mat. Univ. Padova* 118 (2007) 217–233 (**not 2008**), venue not verified from a primary page. | `e796e72f…0b5c` |
| Bugeaud, *Distribution modulo one and Diophantine approximation*, CUP 2012, 318 pp. | `staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf` | **Verified primary text**: PDF pp. 186–205 (printed 168–187), i.e. §8.1–8.4, Thm 8.1, 8.2, 8.3, 8.5 (+ Ridout remark), 8.7, 8.9; bibliography `[7] [18] [53] [473]` (Thms 8.11, 8.13 on pp. 185–188 were not re-read in this audit; Phase 57 ledgered `[73] [74] [75] [469] [681]`) | `21c2fb56…880e` |
| Bailey–Borwein–Crandall–Pomerance, *JTNB* 16 (2004) 487–518 | Numdam PDF (OCR) | **Verified primary text, OCR-degraded**: Thm 7.1 statement present, formulas lost; §11 "Open problems" (printed pp. 515–516) read | `41109d0d…2599` |
| Kaneko–Kawashima, arXiv:1902.05349v3 (17 May 2022; *J. Number Theory* 2022 per OpenAlex) | `arxiv.org/pdf/1902.05349` | **Verified primary text** for the introduction, eq. (2) `ν ≥ γ/2 + O(1)`, Thm 1.1 (Kaneko–Kawashima, `[17]`), Thm 2.1; this is a secondary source for Kaneko 2010/2012 | `281fc8b1…c57b` |
| Manai, *On Normality Preserving Operations*, arXiv:2609.24665 (21 Sep 2026) | `arxiv.org/pdf/2609.24665` | **Verified primary text** for Def. 3.1 and Thm 3.3 (Rauzy, any integer base `b ≥ 2`) | (text file) `3c288771…7238` |
| Bergelson–Downarowicz, arXiv:2506.12929 (15 Jun 2025) | arXiv abstract page | **Verified (metadata/abstract)** | — |
| Dubickas, AADM 13 (2019) 346–360, DOI 10.2298/AADM180720014D | OpenAlex abstract record `W2954371499`; PDF at `doiserbia.nb.rs` | **Abstract-only.** PDF request timed out (WinError 10060). The abstract still prints `λ(A)² ? 4 μ(A)/π` with the relation symbol lost in the OpenAlex record as well. The abstract states the application: `(√(8/π) − ε)√N` ones among the first `N` binary digits of `√d`, `d > 1` square-free. | — |
| Adamczewski–Faverjon, *C. R. Acad. Sci. Paris* 350 (2012) 1–4 | OpenAlex abstract record `W1975223257` | **Abstract-only** ("effective lower bound for the number of nonzero digits among the first `N` digits in an integer base of an irrational algebraic number"). **No constant or theorem statement read.** | — |
| Kaneko 2010 (*J. Aust. Math. Soc.* 89), Kaneko 2012 (*UDT* 7), Kaneko survey (*AIP Conf. Proc.* 1385, 2011), Rivoal 2008 (*J. Aust. Math. Soc.* 85), Adamczewski–Bugeaud 2007 (*Ann. Math.* 165), Bugeaud–Evertse 2008 (*Acta Arith.* 133), Rauzy 1976 (*Acta Arith.* 29, 211–225), Mahler 1984 (*Bull. Austral. Math. Soc.* 29, 101–108), Schleischitz arXiv:1812.10689, Einsiedler–Fishman–Shapira arXiv:0908.2350 | Fetch of Kaneko's survey and the Cambridge PDF returned 404 or timed out; the others were not fetched | **Not read in this audit.** Bibliographic data confirmed through the reference lists of the sources above only. `Open — requires human library check` for every theorem statement attributed to them. | — |

> `b-aryexpansion(revised).pdf` named in the task is not in the repository checkout and could not be fetched (the tsukuba URL I tried returned 404). I could not identify which Kaneko text it is; the AIP survey is the 2011 proceedings item cited as `[5]` by Vandehey. The task's "Kaneko (2015)" date is **unverified**. `Open — requires human library check`.

---

## 2. Track C — all-radix quadratic nonzero-digit bounds

### 2.0 The claim under audit (updated post-R1-E to Track C's completed $K_b^+$)

For the larger root `x` of a monic real irreducible quadratic, base `b ≥ 2`, `A(N)` the number of nonzero base-`b` fractional digits in positions `1…N`, Track C ([w1-c-allradix-quad-sol.md](w1-c-allradix-quad-sol.md)) proves both the coordinator's baseline `K_b` (`b/(b−1)` even, `2b²/((b−1)(2b+3))` odd) and the strictly stronger post-run constant `K_b^+`:

```math
K_b^+ = \begin{cases} (3b-2)/(2(b-1)) & b\text{ even},\\ (b^2+D_b)/\bigl((b-1)(2b+3)/2+D_b\bigr) & b\text{ odd}, \end{cases} \qquad D_b = b^3 - 2(b-1)^2 - 1,
```

with zero external arithmetic inputs (`K_b^+ = K_b` at `b = 2, 3` and `K_b^+ > K_b` for every `b ≥ 4`):

```math
\liminf A(N)/\sqrt{N} \ge \sqrt{K_b^+}, \qquad \limsup A(N)/\sqrt{N} \ge 2\sqrt{K_b^+/\pi},
```

and, via the interval form plus the existing 435-leaf `β₂ > 585561/500000` certificate, `liminf A(N)/√N > √((585561/500000) K_b^+)`. The task's parenthetical list contained one numerical slip (`K_8` vs. Phase 57 base-8 `1.08411`, §2.3).

### 2.1 Four distinctions that must not be blurred

| Axis | Distinction | Consequence for priority |
| --- | --- | --- |
| Observable | **Nonzero count** `ν(N) = #{k ≤ N : a_k ≠ 0}`; **digit change count** `γ(N) = #{k ≤ N : a_k ≠ a_{k+1}}`; **digit sum** `s(N) = Σ_{k ≤ N} a_k`. Elementary relations: `ν ≥ γ/2 + O(1)` (Kaneko–Kawashima eq. (2), read), `s ≤ (b−1)ν`, `s ≥ ν`, and `s = ν` for `b = 2`. A *lower* bound on `γ` gives a lower bound on `ν` at half strength; a lower bound on `ν` gives **no** lower bound on `γ`. | Bugeaud's and Kaneko's *change* theorems do not pre-empt Track C unless their constants are on the `√N` scale **and** are halved. |
| Extremum | **`liminf` vs `limsup`.** Vandehey Thm 1.1 and Bugeaud Thm 8.5 are *eventual* (`liminf`) bounds; Vandehey Thm 1.2 and Dubickas are bounds along a subsequence (`limsup`). Track C states both. | Compare `liminf` with `liminf` and `limsup` with `limsup` only. |
| Scope | **Monic quadratic** (or dyadic quadratic) vs **algebraic of degree `d`**. Bugeaud Thm 8.5, BBCP Thm 7.1, Kaneko, A–F are for degree `d` and give `N^{1/d}`; for `d = 2` they are the comparators. Track C is for `d = 2` monic only. | General-`d` constants are weaker; the proper comparison is `d = 2, A_d = 1`. |
| External input | **With Ridout** vs **zero external inputs.** Bugeaud's `(1−ε)/(b−1)` needs Ridout (his Thm 8.5 is effective but weaker, with `2(d+1)A_d`). Phase 51's `√(κH)` (`H > 1.10369` after Wave II) uses Ridout for the spacing lemma. Vandehey Thms 1.1–1.2 are **elementary** (`r(n) ≤ n + 1`, integrality of `T(R)`). A Track C bound that is Ridout-free is of Vandehey type; one that uses Ridout is of Phase 51 type. | State the input explicitly next to each constant; the two families are not ordered by size alone. |

### 2.2 Source-by-source comparison (primary text unless stated)

1. **BBCP (2004).** Thm 7.1 is for **binary** expansions (`x ∈ (1,2)`, leading coefficient `A_D`); the printed formula was lost in OCR, so I rely on the Phase 51 ledger for the constant `(2A_D)^{-1/D}`. The paper itself lists as an open problem (§11, printed pp. 515–516, read) what can be said "for bases `b > 2` … counts of 1's and 2's for ternary expansions". **So no base-`b ≥ 3` statement is in BBCP.** `External input`.
2. **Bugeaud, preprint `NbChang1.pdf` (read pp. 1–2).** Abstract: at least `(log n)^{1 + 1/(ω(b)+4)} (log log n)^{-1/4}` **nonzero** digits among the first `n` digits of every irrational algebraic number. Thm 1 (p. 2): `nbdc(n, ξ, b) ≥ 3 (log n)^{1+1/(ω(b)+4)} (log log n)^{-1/4}`. Introduction: BBCP-type results `[6, 18]` are for the binary digit 1 and "apparently their approach does not extend to a base `b ≥ 3`." **Polylogarithmic; digit changes and nonzero digits both; no `√N`.** Also verified: the paper states a corollary on the *sum* of the first `n` digits (digit-sum observable), constants not read. This preprint predates Bugeaud (2012). `External input`.
3. **Bugeaud (2012), book §8.3 (printed pp. 175–177).** Thm 8.5: for `ξ` irrational algebraic of degree `d`, `A_d` the leading coefficient of the minimal polynomial of `1 + {ξ}`, `n` beyond an explicit threshold in `b, d, H` (printed `(20bdd2H)2d` after extraction; not re-parsed):
   `NZ(n, ξ, b) ≥ (1/(b−1)) (n / (2(d+1)A_d))^{1/d}`. Printed Ridout refinement (p. 177): `NZ(n, ξ, b) ≥ ((1−ε)/(b−1)) (n/A_d)^{1/d}` for `n > n_0` (ineffective), and the remark that the proof of Thm 8.5 "was inspired by" Knight and "a similar statement was independently proved in `[18]`" = **Adamczewski–Faverjon (2012)**. For monic quadratics: `liminf NZ/√n ≥ 1/(b−1)`. **§8.4 (printed p. 182), Thm 8.7:** `DC(n, ξ, b) ≥ (log n)^{5/4}` — digit changes, polylogarithmic. **p. 176:** "Theorem 8.3 is too weak for confirming a conjecture of Mahler `[473]` asserting that there are no algebraic irrational numbers in the middle third Cantor set." `[473]` is Mahler, *Some suggestions for further research*, Bull. Austral. Math. Soc. 29 (1984) 101–108 (bibliography read). `External input`.
4. **Adamczewski–Faverjon (2012).** Abstract only. They state an effective `N`-scale lower bound for nonzero digits in any integer base. **I cannot say whether the leading constant for monic quadratics matches, exceeds, or falls below `K_b` or `1/(b−1)`.** `Open — requires human library check`. This is the single most likely place for general-radix prior art to hide.
5. **Kaneko (2010, 2012; survey 2011).** Digit **changes**, hypotheses of divisor type (an odd prime `p` — or `u` prime to `b` — dividing all non-constant coefficients but not the constant, `(b−1)`-twisted in the 2012 version). Kaneko–Kawashima (read) say `γ(β, ξ; N) ≫ N^{1/d}` "if the minimal polynomial of `ξ` satisfies certain assumptions … (see `[14]` and `[15]`)". The Phase 51 ledger records that these hypotheses fail for the monic benchmark equations. Quoted via Kaneko–Kawashima and the Phase 51 ledger; **primary Kaneko text not read.** Via `ν ≥ γ/2`, any Kaneko constant `c` gives at most `c/2` for `ν`.
6. **Rivoal (2008).** Not re-read. Phase 51 ledger: Cor. 2(i) gives `s_2(A_D)^{-1/D}` for **binary ones** in a sign class; p. 97 mentions a possible Ridout improvement. `Open — requires human library check`.
7. **Vandehey (arXiv v1 6 Nov 2017; *Integers* 18 (2018) A30).**
   - **Thm 1.1:** `nz(N) ≥ √2 N^{1/2}(1 + o(1))` — for `√2`, base 2, `nz` = number of 1's = nonzero digits. `liminf`, elementary.
   - **Thm 1.2:** infinitely many `N` with `nz(N) ≥ (2/√(2√2 − 1) − ε) N^{1/2}`; `2/√(2√2−1) = 1.47908…` (re-evaluated). Matches the repository's quotation.
   - **Remark 7.1 (read in arXiv v1 and located in the published PDF, p. 6):** "This method can be extended considerably. … by breaking into `m` intervals and letting `m` tend to infinity, **it appears that we can show** that for any `ε > 0` there exist infinitely many integers `N` such that `nz(N) ≥ (√(8/π) − ε) N^{1/2}`. The appearance of the `√π` is due to the resulting sums coming closer and closer to an integral that resembles `√(1/(x(1−x)))`. However, given the increased difficulty of the proof and the negligible improvement it offers, we do not write it here." (arXiv text, lightly normalized for typography and with omitted sentences marked; the published text matches in structure but its font encoding is garbled.) Also §8 (odd/even indices) and §9 (comparison of `√2` and `3√2`; arXiv Remark 7.1 prints `\sqrt{1/x(1-x)}`).
   - **Consequence (new relative to the repository ledger):** the constant `√(8/π)` for the *limsup of the ones of `√2`* was **announced in print, without proof, in 2017/2018**, before Dubickas (2019) proved it. `PRIORITY_AND_READINESS.md` cites Vandehey Thms 1–2 and slide 11 but not Remark 7.1. This does not change the status of Phase 56/57's *proved* statements but it must appear in the comparison paragraph.
8. **Dubickas (2019).** Abstract-only. Title: *On the size of a restricted sumset with application to the binary expansion of √d*. The abstract defines `U(A,N)`, `V(A,N)` (pairs `a + a'` counted with multiplicity), `λ(A) = limsup U N^{-1/2}`, `μ(A) = limsup V N^{-1}`, proves "a sharp inequality" that implies `λ(A)² ? 4μ(A)/π` (symbol lost in the OpenAlex abstract as in the Phase 57 extraction), and then, for square-free `d > 1`, `(√(8/π) − ε)√N` ones infinitely often. **Observation (arithmetic, not from the paper):** the displayed constants fit `λ² ≥ 4μ/π` with `μ = 2` for the pairs `(i, j), (j, i)`. If the lost symbol is `≥` and the inequality is for *arbitrary* `A`, then **Track C's limsup `2√(K_b/π)` is exactly the same inequality with `μ = K_b`** (and the `liminf √K_b` is Vandehey's template with `K_b` replacing 2). The words "restricted sumset" in the title may mean a restriction (for example `i ≠ j` or a one-sided cut) that changes `μ`; **I cannot tell.** `Open — requires human library check`. The Phase 57 numbers `Theorem 3`, p. 348, `√(2N) − 2` remain **unverified**; I did not find them either.
9. **Forward citations (OpenAlex, 10 Dec 2026; incomplete by nature).**
   - Dubickas 2019: `cited_by_count = 2`; the `cites:` filter lists **one** citing work, Dubickas's own *Gaps in a sumset of a polynomial with itself*, *Math. Rep.* (2023). I found **no** citation of Dubickas's √d theorem in any base other than binary.
   - Vandehey arXiv:1711.01722: `cites:` lists one work, V. Granville, *Piercing the Deepest Mathematical Mystery* (2025, a Cambridge Open Engage preprint, not refereed). No refereed forward citation found.
   - BBCP (2004): 57 citers listed in OpenAlex, including A–B 2007, Rivoal 2008, Bugeaud–Evertse 2008, Bugeaud 2007 (`W2913941269`, 17 cites), Kaneko 2010/2012/2016/2018, Dubickas 2019, Vandehey 2017/2018, A–F 2011/12, Kaneko–Kawashima 2022 and the 2026 items C. Manai arXiv:2606.08325, arXiv:2609.24665, Y.-K. Yu arXiv:2612.06532 and arXiv:2612.11441. Only Kaneko–Kawashima (2022) and the A–F and Kaneko items concern nonzero digits or changes in base `b`. **No 2019–2026 item found states a `√N` nonzero-digit bound in base `b ≥ 3`.** MathSciNet and zbMATH "cited by" lists were **not** searched (no access/endpoint).
   - OpenAlex lists both Dubickas 2019 and Vandehey 2017 among the citers of Adamczewski–Faverjon (Vandehey's reference `[1]`, read), so both authors evidently knew it; both nevertheless state binary results only.

### 2.3 Numerical comparison (retargeted to Track C's completed `K_b^+`)

`κ₀ = gcd(2,b)/(b−1)` is Phase 51's direct endpoint constant (at base 4, Phase 51 raises the endpoint from `2/3` to `1` by binary grouping, giving grouped limsup `2/√π ≈ 1.12838` and grouped liminf `√β₂`); v5's strongest paper binary Ridout liminf is `√585561/500 ≈ 1.53044` (435-leaf `β₂ = 585561/500000`). "Bug–Ridout" is Bugeaud's `1/(b−1)` (Ridout, `d = 2`, monic).

| `b` | `K_b` | `K_b^+` | Track C `√K_b^+` (Ridout-free) | Track C `2√(K_b^+/π)` (Ridout-free) | Track C `√(β₂ K_b^+)` (435-leaf) | Phase 51 `2√(κ₀/π)` | Bug–Ridout `1/(b−1)` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 1.41421 | 1.59577 | 1.53044 | 1.59577 | 1.00000 |
| 3 | 1 | 1 | 1.00000 | 1.12838 | 1.08218 | 0.79788 | 0.50000 |
| 4 | 4/3 | 5/3 | 1.29099 | 1.45673 | 1.39709 | 0.92132 (grouped 1.12838) | 0.33333 |
| 5 | 25/26 | 117/118 | 0.99575 | 1.12359 | 1.07759 | 0.56419 | 0.25000 |
| 8 | 8/7 | 11/7 | 1.25357 | 1.41450 | 1.35659 | 0.60314 | 0.14286 |
| 9 | 27/28 | 227/228 | 0.99780 | 1.12590 | 1.07981 | 0.39894 | 0.12500 |
| 10 | 10/9 | 14/9 | 1.24722 | 1.40734 | 1.34972 | 0.53192 | 0.11111 |
| 16 | 16/15 | 23/15 | 1.23828 | 1.39725 | 1.34004 | 0.41203 | 0.06667 |

Reading the table:

- **`b = 2` is not new.** `K_2 = K_2^+ = 2` gives `liminf ≥ √2` (Vandehey Thm 1.1 verbatim) and `limsup ≥ √(8/π) = 1.59577` (Vandehey Remark 7.1 announced; Dubickas proved at abstract level; Phase 50/57 already has it Ridout-free). Track C's elementary liminf `√K_2^+ = 1.41421` is below v5's 435-leaf paper liminf `√585561/500 = 1.53044` (and `√(β₂ K_2^+)` reproduces `1.53044`).
- **`b ≥ 3` is the new territory.** For every base in the table Track C is strictly larger than Phase 51 (including Phase 51's grouped base-4 constant `1`) and Bugeaud–Ridout (`1/(b−1)`, beaten by factor `≈ 11.22` at base 10 via `K_10^+ = 14/9`).
- **Task-text slip & print values.** The task wrote "`K_8 = 8/7 (≈ 1.084)`"; `1.08411 = 2√(12/(13π))` is Phase 57's base-8 limsup, while Track C's baseline `K_8` gives `2√(8/(7π)) = 1.20629` and Track C's completed `K_8^+ = 11/7` gives **`2√(11/(7π)) = 1.41450`**. The final `K_b^+` limsups to print are **`2√(5/(3π)) = 1.45673`** (base 4, beating v5's Lean base-4 parity bound `1.18848` and Phase 57's `1.20629`), **`2√(11/(7π)) = 1.41450`** (base 8), and **`2√(14/(9π)) = 1.40734`** (base 10).
- **Large-`b` behavior (separate parities).** Along even bases, `K_b^+ → 3/2`, so the elementary liminf tends to `√(3/2) ≈ 1.22474` and the limsup to **`√(6/π) ≈ 1.38198`**. Along odd bases, `K_b^+ → 1`, so the limsup tends to **`2/√π ≈ 1.12838`**. In Phase 57 (`w2-ex-quad-ab-astra.md`), `K_{k,L}` is the weight in `2√(K_{k,L}/π)` (`K_{2,1} = 8/7`, `K_{3,2} = 12/13`, `K_{k,L} → 1`), so its limsup tends to `2/√π`.
- **Binary overshoot.** The `N^{1/10}` additive overshoot above `√(8N/π)` is a Phase 56 `Paper proof` with zero external inputs. Nothing in Vandehey's Remark 7.1, Dubickas's abstract or Bugeaud's book is of second-order type. It remains unconflicted by the published abstracts, but the Dubickas full text is unread.

### 2.4 Conclusion for Track C (strict labels)

1. **Best prior published bound, by comparator.** `b = 2`, `√2`: `liminf ≥ √2` (Vandehey Thm 1.1, **Verified primary text**); `limsup ≥ 2/√(2√2−1) − ε` (Vandehey Thm 1.2, **Verified primary text**); `limsup ≥ √(8/π) − ε` (announced Vandehey Remark 7.1, **Verified primary text**; proved Dubickas 2019, **abstract-only**). Base `b ≥ 3`, monic quadratic: `liminf ≥ (1−ε)/(b−1)` (Bugeaud 2012 p. 177, Ridout, **Verified primary text**; `External input`). Best repository bounds: Phase 51/Wave II `κ₀`-bounds and Phase 57 base-four and base-eight limsups (`Paper proof`, `Finite certificate`, Ridout `External input` for liminf).
2. **Novelty assessment (conditional on the Track C proofs).** The *shape* of both inequalities is published for `b = 2` (Vandehey, Dubickas). What is not found in any source I could read is **the constants `K_b` and the extension to `b ≥ 3`**. That is a substantive extension (factor ≈ 2–10 over the best general-base prior bound and the repository's own earlier values) **but priority is `Open`**, for the reasons in §6.
3. **Do not** state in any text that digit-change theorems are "weaker" or "stronger" than Track C without naming the observable. A–F's Ridout-free statement is the one that could overturn the assessment.

---

## 3. Track A — Mahler / Cantor-set / ternary recurrence (`EOP-13`, `EOP-14`, `OB-02`)

Repository baseline (read): [`docs/benchmarks/open-problems.toml`](../../docs/benchmarks/open-problems.toml) lines 380–438 give `EOP-13` (does the middle-thirds Cantor set `C` contain an irrational algebraic number?) and `EOP-14` (does every digit occur infinitely often in a base `b ≥ 3` expansion of every irrational algebraic number?) both `project_status = "Open"`; `OB-02` is ternary `√2` every digit, `known_infinite_occurrence = "Open"`. `docs/benchmarks/external-open-problems.toml` does **not** exist; the registry file is `open-problems.toml`.

| Source | What it gives | What it does *not* give | Status |
| --- | --- | --- | --- |
| Mahler (1984), *Some suggestions for further research*, §2, pp. 102–103 | The question (per the registry); Bugeaud's book calls it a **conjecture**: "no algebraic irrational in the middle third Cantor set". | any theorem | not read; **Verified (secondary)** via Bugeaud book p. 176 and bibliography `[473]` |
| Mahler (1973), Bull. Austral. 8, 191–203 | word recurrence along a **multiplier** `X < g^{2n+1}` | the multiplier `1` | read in Phase 57; not re-read here |
| Adamczewski–Bugeaud (2007), Thm 1; Bugeaud book Thm 8.3 | `p(n,ξ,b)/n → ∞` for every irrational algebraic `ξ`, every `b ≥ 2`. Excludes automatic expansions. | any digit-omission statement | **Verified primary text** (book p. 175); `External input` |
| Bugeaud book p. 176 | "Theorem 8.3 is too weak for confirming a conjecture of Mahler" | — | **Verified primary text** |
| Bugeaud book §8.3, Thm 8.5, and Vandehey/Dubickas results | positive counts of nonzero digits: `≫ N^{1/d}` | a prescribed nonzero digit (e.g. ternary `1`) | **Verified primary text** |
| Schleischitz, arXiv:1812.10689 | abstract: rational approximation to Cantor sets "inside and outside", Mahler's 1984 problem; an upper bound for the **number** of rational and algebraic numbers in a fractal set up to given height and degree; denominator structure of rationals in missing-digit Cantor sets | decision on existence of algebraic points | **Abstract-only** (arXiv API); `Open — requires human library check` for statements and the published venue |
| Einsiedler–Fishman–Shapira, arXiv:0908.2350; Simmons–Weiss, arXiv:1611.05899; Fishman–Merrill–Simmons, arXiv:1605.07953 | titles confirm "Diophantine approximation on fractals" lineage | any algebraic-membership theorem | **Title/metadata only.** I did not read abstracts. `Open — requires human library check` |
| Bugeaud–Kim–Laurent, arXiv:2001.00380; Bugeaud–Durand, arXiv:1305.6501 | Cantor-set Diophantine structure (titles) | — | **Title/metadata only** |
| Becher–Bugeaud–Lew Deveali, arXiv:2612.09007 (5 Dec 2026) | normal numbers to multiplicatively independent bases in Cantor sets of Hausdorff dimension zero (title) | algebraic membership | **Title/metadata only**; newest item found |
| Wall (1949 thesis) | symmetry `N_b = −N_b` of normal numbers, cited in Manai | — | quoted via Manai only |

**Conclusion (Track A).** Nothing I could reach decides `EOP-13`, `EOP-14` or `OB-02`. Track A may import **only** statements of the form *implication with an `Open` antecedent*, the Phase 50/55–57 Kernel-verified implications, and the published unconditional facts "at least two digits occur infinitely often" and "`p(n)/n → ∞`". It must **not** claim, cite or imply a published theorem that an irrational algebraic number's ternary expansion contains infinitely many 1's (or omits them). Mahler's multiplier theorems (Mahler 1973; Berend–Boshernitzan 1994; Bugeaud Thm 8.11) concern `m·x` for a multiplier `m` depending on the word; they do not give `m = 1`. Label for all three: **Open**.

**First missing item for Track A:** read the full texts and abstracts of Schleischitz (published form), Einsiedler–Fishman–Shapira, Bugeaud–Kim–Laurent and the 2026 Becher–Bugeaud–Lew Deveali preprint for any *conditional or restricted* algebraic-membership result before the Track A note cites "Cantor-set status of algebraic numbers" in any way.

---

## 4. Track B — normality preservation, zero-upper-entropy addition, entropy threshold

### 4.1 What the literature says (read)

- **Rauzy 1976**, *Nombres normaux et processus déterministes*, Acta Arith. 29 (1976) 211–225: bibliographic data confirmed in BCF (p. 212 remark, read) and Manai (bibliography `[21]`, read). **Primary text not read.** Rauzy's complexity functions `β̲, β̄` (and `γ̲, γ̄`); `β̲` is maximal exactly for Borel-normal sequences, `β̄` is minimal (`= 0`) exactly for **deterministic** sequences, those that preserve normality under addition to every normal number (BCF intro, read).
- **Becher–Carton–Figueira (arXiv:2406.18383v2, 2025)** — the task's `rauzy.pdf`. Over the **binary** alphabet `B = {0,1}`:
  - **Thm 1:** `2γ̲ ≤ h̲ ≤ H₂(γ̲)`, `2γ̄ ≤ h̄ ≤ H₂(γ̄)`, same for `β`; sharp (Prop. 4). Here `h̲, h̄` are non-aligned block entropies (log base 2, normal ⇒ 1). `H₂` is the binary entropy function. The proof is **Jensen applied to `H₂`** after `H(X_ℓ | X_0…X_{ℓ−1}) = Σ p(ā) H₂(e(ā))` (page 8–9, read).
  - **Thm 2 (read from a rendered page):**
    `h̲(x) − h̄(y) ≤ h̲(x+y) ≤ h̲(x) + h̄(y)` and `h̄(x) − h̄(y) ≤ h̄(x+y) ≤ h̄(x) + h̄(y)`.
    The proof (§3) bounds the sum block by the two blocks plus **one carry bit**, `H(Z̄) ≤ H(X̄) + H(Ȳ) + H(C)`, with `H(C)/(ℓ+1) → 0`.
  - **Consequence stated in the paper (p. 3):** if `h̲(x) = 1` and `h̄(y) = 0` then `h̲(x+y) = h̲(x) = 1` — adding a zero-upper-entropy (deterministic) `y` to a normal `x` preserves normality; they say this is Rauzy's theorem recovered.
- **Manai (arXiv:2609.24665, 2026), Thm 3.3 (read):** for every integer `b ≥ 2`, `a` is completely deterministic in base `b` (`h_b(µ) = 0` for every empirical limit measure `µ`) iff `x + a` is `b`-normal for every `b`-normal `x` iff `x` normal ⟺ `x + a` normal. Attributed to Rauzy `[21]` and Bergelson–Downarowicz `[7]`. Also an extension to absolute normality (new, 2026).
- **Bergelson–Downarowicz (arXiv:2506.12929, 2025):** abstract-only: general ergodic approach via lower/upper entropy of a point; recovers and "amplifies" Rauzy; generalizes to ergodic toral endomorphisms; Rauzy-type phenomena fail for `(p, 1−p)` Bernoulli normality; fail for multiplication.

### 4.2 Repository baselines (read)

- [`notes/phase18/classical.md`](../phase18/classical.md) F3: "horizontal dyadic-ray sum `ln 2 = Σ_{d odd} L_d` decomposes `ln 2` into **Rauzy-deterministic summands**"; F4: complement denominator persistence and "uniqueness of deterministic remainders across any family with normal pairwise differences".
- [`notes/phase50/w1-a2-log2-decomp-opus.md`](../phase50/w1-a2-log2-decomp-opus.md): Thm A: `h(ρ) + h(κ) ≥ log 4` for common-subsequence limit measures of `R = ln 2 − α_{2,3}` and `ln 2`; Cor. A.2 (zero entropy ⇒ `ln 2` normal, "Rauzy, Phase 18 F4"); **Cor. A.3**, `φ(f) = −f log f − (1−f) log(1−f) + (1−f) log 3`, i.e. `H₂(f) + (1−f) log 3`, with threshold `h₀ < log(4/3)`; **Cor. A.4**, digit bias `≥ 19/20`; Thm C: `log(4/3)` sharp; the note says "an elementary joining argument with no novelty claimed" and "the zero-entropy endpoint is Rauzy's normality-preserving class, already used in Phase 18 §F4".

### 4.3 Comparison and conclusions

| Track B claim (as given in the task) | Published or repository baseline | Assessment |
| --- | --- | --- |
| Removing zero-upper-entropy odd-part families `F_5`, `F_7` from `ln 2` changes neither normality status nor limit-measure entropy | BCF Thm 2 (binary; `h̄(y) = 0` ⇒ `h̲, h̄` of `x + y` and `x` coincide); Rauzy; Manai Thm 3.3 (base `b`); Phase 18 F3–F4; Phase 50 Cor. A.2 | **Not new.** For **finite** sums, repeated use of Thm 2 suffices, so the entropy-preservation step is `External input` (BCF/Rauzy), not a new theorem. Infinitely many removals are **not** covered by Thm 2 (it is a two-summand statement), and an infinite sum of deterministic numbers need not be deterministic. |
| Conditional entropy inequality `H(B | C) ≤ H₂(p) + (1−p) log 3` | the 4-ary **Fano inequality**: `H(X | Y) ≤ H₂(P_e) + P_e log(|𝒳|−1)` with `|𝒳| = 4` and `P_e = 1 − p` (textbook, not re-read here); Phase 50 Cor. A.3 uses the same function; BCF Thm 1 uses the binary analogue `H₂` after Jensen | **Not new as an inequality** (`External input`). Whether the *application to* `H(B | C)` (digit given carry-class `C`) is new depends on Track B's definition of `B`, `C`: **not checkable without the Track B text.** |
| Threshold `1 − log₄ 3` | `log(4/3)` nats (Phase 50) divided by `log 4`: `(log 4 − log 3)/log 4 = 1 − log₄ 3 = 0.20752` | **Same threshold, normalized.** Phase 50 Thm C proves sharpness. |
| Binary (BCF) vs base-4 (Phase 50, ×4 limit measures) | BCF is stated for `B = {0,1}` and binary addition; Phase 50 uses ×4 limit measures. Conversion between non-aligned binary block entropy and ×4 limit-measure entropy is not in BCF. | Gap. Cite Manai Thm 3.3 (base `b`) for the base-4 statement, or state the base conversion as `External input`; mark `Open — requires human library check` for Rauzy's own scope in base `b`. |

**Conclusion (Track B).** Removal of finite deterministic families is Rauzy/BCF; the entropy inequality and the threshold are Phase 50 (+ Fano). If Track B claims anything beyond *which specific families are deterministic and how they are removed*, it must prove an infinite-family statement or a sharper quantitative bound; otherwise cite BCF Thm 2 and Phase 50 and claim no novelty. Labels: BCF/Rauzy/Fano `External input`; Phase 18 F3–F4 `Paper proof`; Phase 50 `Paper proof`. `OB-12` and every benchmark status unchanged.

**First missing item for Track B:** the Track B definitions (`B`, `C`, families `F_5`, `F_7`) — I audited the task's description only; and Rauzy 1976 itself (primary text unread) for base `b`.

---

## 5. Manuscript-readiness decision inputs

### 5.1 `candidate-p-quadratic-binary-digits-v5` → v6 (Wave III)

An update is **justified** only if all of the following hold when Wave III starts:

1. **Track C proof survives adversarial review.** The carry-weight constants `K_b` (both parities) are reproved independently (not only by the author's own verifier), the `b = 2` case is checked to reduce to Vandehey Thm 1.1 and the `√(8/π)` limsup (they do, numerically, §2.3), and the liminf argument is shown to use **no** Ridout input (or the input is named).
2. **Formalization status is stated honestly.** The Lean 4 content (`Kernel-verified`) is separated from the paper proof. Note that v5 ALREADY kernel-verifies the binary limsup `√(8/π)` and the base-4 parity bound `(√(8/π)+17/200)/√2 ≈ 1.18848` across all monic and dyadic real quadratics, while the Phase 57 empty-run constants (`2√(8/(7π))`, `2√(12/(13π))`, `K_{k,2} > 2/k`) are `Paper proof` and unformalized. Similarly, Track C's `K_b^+` constants stay `Paper proof` until a Lean 4 receipt exists, and `√(β₂ K_b^+)` is kept separate as importing the 435-leaf certificate.
3. **The comparison paragraph is corrected** to include (a) Vandehey Remark 7.1 (`√(8/π) − ε`, 2017 preprint v1 / 2018 print, unproved announcement); (b) Bugeaud (2012) Thm 8.5 + Ridout remark and §8.4 Thm 8.7 (changes are `(log n)^{5/4}`); (c) the `ν ≥ γ/2` relation and the fact that Kaneko's hypotheses exclude monic quadratics (quoted via Kaneko–Kawashima); (d) the A–F `[18]` statement, **with its constants once read by a human**; (e) the correct all-radix baseline, namely `1/(b−1)` (Ridout) and the repository's Phase 51 (including grouped base-4 constant `1`) and Phase 57 values (`1.18848` Lean, `1.20629` paper).
4. **No priority claim.** `PRIORITY_AND_READINESS.md` stays `Open` until the human checks in §6 are done. The Dubickas theorem number/page/`√(2N) − 2` remain unverified and must keep the "to be verified" flag in the manuscript.
5. **Numerical hygiene.** Print every completed Track C `K_b^+` constant (`2√(5/(3π)) = 1.45673` base 4; `2√(11/(7π)) = 1.41450` base 8; `2√(14/(9π)) = 1.40734` base 10; even-base limit `√(6/π) ≈ 1.38198`, odd-base limit `2/√π ≈ 1.12838`), note `K_b^+ = K_b` at `b = 2, 3`, and separate the Ridout-free liminf `√K_b^+` from the 435-leaf liminf `√(β₂ K_b^+)` (comparing binary against `√585561/500 = 1.53044`).

If (1) fails or (2) cannot be separated cleanly, **do not** issue v6; keep v5 as the frozen comparison draft and record the Track C result in a note only.

### 5.2 `candidate-r-farey-multipliers-v1`

**Leave untouched.** This audit found no source bearing on Berend–Boshernitzan multipliers beyond what Phase 57 already ledgered. The multiplier bibliography entries ledgered in Phase 57 (`[73] [74] [75] [469] [681]` in Bugeaud's book; `[163]` is a complexity paper and is omitted here) stand; Bugeaud pp. 185–188 (Thms 8.11, 8.13) were not re-read in this audit. Reopen only on a *substantive* finding: Szüsz–Volkmann (1983) primary text, a published `M(b,L) < b^{L+1}` for `b = 2`, or MathSciNet/zbMATH forward citations that contradict Phase 57 §2.4. None emerged.

---

## 6. Open items requiring a human library check (never guessed here)

| # | Item | Why it matters | Status |
| --- | --- | --- | --- |
| 1 | **Dubickas (2019) full text:** theorem numbers, the relation symbol in `λ(A)² ? 4μ(A)/π`, whether `A` is arbitrary and `μ` free, the meaning of "restricted", the claimed `√(2N) − 2`, Theorem 3, p. 348 | decides whether Track C's limsup is Dubickas's inequality with `μ = K_b`; carries all binary comparisons in `candidate-p` | **Open — requires human library check** |
| 2 | **Adamczewski–Faverjon (2012) full text:** constants for `d = 2` | the one place general-radix `√N`-scale prior art may exist | **Open — requires human library check** |
| 3 | **Kaneko 2010, 2012, 2011 survey and the file `b-aryexpansion(revised).pdf`** (identity and year unverified) | digit-change theorems and their hypotheses | **Open — requires human library check** |
| 4 | **Rivoal (2008) Cor. 2 and p. 97** for general bases | possible `b ≥ 3` extension | **Open — requires human library check** |
| 5 | **Rauzy (1976)** primary text for base `b` and for `h̄`-type hypotheses | Track B scope | **Open — requires human library check** |
| 6 | **MathSciNet / zbMATH forward citations** of Dubickas, Vandehey, A–F, Bugeaud 2012 | priority | **not searched**; OpenAlex only |
| 7 | **Search for a subsequent journal publication** of Vandehey's `2.119` slide (18 May 2021) or of a proof of Remark 7.1 | priority of `√(8/π)` as a theorem | not found; **Open** |
| 8 | **Schleischitz** published statement; **Einsiedler–Fishman–Shapira**, **Bugeaud–Kim–Laurent** | Track A | **title/abstract-only** |
| 9 | **Bugeaud, *Rend. Sem. Mat. Univ. Padova* 118 (2007) 217–233** — confirm venue/year (task says 2008) of the preprint `NbChang1.pdf` | citation hygiene | the year is **not** read from the PDF |

---

## 7. Evidence ledger

| Statement | Label |
| --- | --- |
| Vandehey Thm 1.1 (`√2`), Thm 1.2 (`2/√(2√2−1)`), Remark 7.1 (`√(8/π)`, unproved) | **External input**, Verified primary text |
| Dubickas (2019): `(√(8/π) − ε)√N` ones of `√d`, infinitely often | **External input**, abstract-only |
| Bugeaud (2012) Thm 8.5, Ridout refinement, Thm 8.7, p. 176 Mahler remark | **External input**, Verified primary text |
| BBCP Thm 7.1 (binary), §11 open question for `b > 2` | **External input**, Verified primary text (OCR) |
| Adamczewski–Faverjon (2012) lower bound for nonzero digits in base `b` | **External input**, abstract-only; constants **Open** |
| Kaneko digit-change `N^{1/d}`, hypotheses, `ν ≥ γ/2` | **External input**, quoted via Kaneko–Kawashima |
| BCF Thm 1, Thm 2; Manai Thm 3.3; Rauzy 1976 | **External input**; BCF/Manai verified primary text, Rauzy bibliographic only |
| Table in §2.3 | **Finite certificate** (exact formulas evaluated in floating point; values to 5 decimals); not a statement about any actual expansion |
| Track C constants `K_b`, liminf `√K_b`, limsup `2√(K_b/π)` | **Paper proof** (author); not audited here; priority **Open** |
| Track A: `EOP-13`, `EOP-14`, `OB-02` | **Open** |
| Track B: entropy preservation and Fano-type inequality | **External input** / Phase 50 `Paper proof`; any new part **Open** |

> Cross-model review is not independent human peer review. This audit reads only the sources listed in §1; every theorem number, page or constant not marked **Verified primary text** there is unverified and may not be quoted as verified.
