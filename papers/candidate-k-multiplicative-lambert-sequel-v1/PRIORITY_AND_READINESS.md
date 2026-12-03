# Historical priority, plain summary and release readiness — Candidate K (Paper E)

[Manuscript](paper.tex) · [Claim ledger](LEDGER.md) · [Verification receipt](VERIFICATION.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority. The literature picture below comes from the repository's own audits (`notes/phase26/external-grh-and-lambert-windows.md`, `notes/phase25/`, `notes/phase21/`, `notes/phase22/`) and the text of Paper VI. **No systematic literature search was performed for this package.** Every "new" below means "not found in the sources consulted", never "known to be new".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Status |
|---|---|---|
| Landau (sums of two squares), Ramanujan, Wirsing 1961, Selberg–Delange (Tenenbaum) | support counts `S_c(N) ∼ C_c N/(log N)^κ` and the constant `C_χ` | classical, published |
| Shiu 1980; Halberstam–Richert; Brun's sieve | upper mean values, pair bounds | classical, published |
| Perelli–Pintz–Salerno 1985 (`7/12`), Kumchev 2002 (`0.53`) | short primes in progressions | published (via Paper VI) |
| Thorner–Zaman, Huxley, Jutila 1977, Khale (zero density, zero-free region) | almost-all windows, growing moduli | audit-recorded; journal records and theorem numbers **not rechecked** |
| Hooley 1994; Matomäki–Radziwiłł II (`arXiv:2007.04290`) | almost-all short-interval support counts | Hooley published (details not rechecked); **MR II is a preprint** |
| Bernays; genus theory; Hecke | binary quadratic forms | classical |

### Prior art inside the project

Paper VI (unrefereed preprint, record VI): the order `1 − D_N ≍ (log log N)/(log N)^{1−δ}` in base 2 for the class `C(δ; q₀)`, the `7/12` window planting count, and disjunctivity of the character series. Paper X: the sharp translation identity. Candidate K builds on both and **restates** Paper VI's theorem in §1.1 so that a reader can see exactly which part is not new.

### Results claimed as new in this manuscript (subject to a human priority search)

1. **Exact leading constants** `C_χ/(2 log b)` and the **discontinuity** `1 → 1 + log 2` across radices, with the explicit threshold `δ*_b = β_b/(β_b + log 2)` (Theorems A, B). *Assessed as the real content.*
2. The unconditional **window** form of the order on every window `H ≥ N^a`, `a > 7/12` (Theorem C). The almost-all-window and exact-window-constant statements are *not* claimed here (companion statements only).
3. **Disjunctivity of Lambert series of `Φ(1*χ)` for nonprincipal characters in every radix**, with the necessity of additivity (Theorem D). Windows and a zero-block barrier are companion statements only.
4. The `θ₃(1/2)` deficit and the Euler-square constant, granting the eigenform input (Theorem E). Binary-form constants are a companion statement only.

### Uncertain priority

* Landau-type asymptotics for *numbers represented by a binary form* are classical; the novelty is the transfer to the extreme discrepancy of the digit sequence of a Lambert series, not the support count.
* Almost-all-window arguments follow the standard Selberg mean-square and log-free-zero-density pattern; an expert may regard the companion statement 9.1 as a routine consequence of the literature.
* Exact discrepancy constants for *lacunary-type* real numbers may exist in the literature under different terminology. No search of the discrepancy literature for specific constants was carried out beyond the repository audits.

## 2. One-page plain summary (for a mathematician outside the area)

Write a real number in base `b`; it is *normal* if all digit blocks appear with the expected frequency. A sharper question than "is it normal?" is *how far* from normal a specific number is. The *extreme discrepancy* `D_N` of the first `N` shifted copies measures the largest deviation of any interval's visiting frequency; it equals 1 for the worst case and tends to 0 for normal numbers. Paper VI studied the Lambert series `Σ c(n) b^{-n}` where `c` is a multiplicative function that is `2` on a positive-density set of primes and `0` on the rest — for example `c = r₂/4`, giving the series `(θ₃(1/2)² − 1)/4`, where `r₂` counts representations as a sum of two squares. It showed that `1 − D_N` is of size `(log log N)/(log N)^{1−δ}`, with `δ` the density of the prime set, so the number is far from normal but not as far as a lacunary series.

*What is new here.* We replace the order of magnitude by the exact constant. In base 2 (or any `2^k`) it is `C/(2 log b)` times `log log N/√(log N)`, with `C` the explicit Euler product that already gives the Landau–Ramanujan constant `0.7642…`. In every other base the constant is larger by exactly the factor `1 + log 2`, because the radix valuations of the coefficients (the powers of 2 in `c(n)`) hide behind the extra width of the digits. The order of the deficit is the same for windows `[N, N+H)` of positions, for any window length `H ≥ N^a` with `a > 7/12`. For nonprincipal characters (including those of odd order, where the support has positive density and the previous method gives nothing about the order), we show the digits contain every word in every base, and prove that one cannot drop the linearity hypothesis. Euler's square `∏(1 − q^k)²` at `q = 1/b` is treated by the same method, granting a standard modular-forms input. Almost-all windows, exact window constants, windows for odd characters, a zero-block barrier and binary quadratic forms are recorded only as route-only companion statements.

*Honest scope.* The finite discrepancy inequalities are verified by a proof assistant; the asymptotic estimates are written proofs checked only by AI. Every theorem of the paper (A–E) has its proof in the paper; the further window, odd-character-window, barrier and form results are separated into route-only companion statements that are not claimed.

## 3. Gates and readiness verdict

| Gate | Content | Status |
|---|---|---|
| G1 | A human specialist reads §§3–5 (the width law and Theorems A, B, with the proof of `lem:moment` and `lem:pairs`) | **Open** |
| G2 | The route-only results (`comp:almostall`, `comp:windowconst`, `comp:oddwindows`, `comp:barrier`, `comp:forms`) are either written out in full or removed from the front page | **Resolved by rescoping** in the Phase 43 repair: they are demoted to companion statements in §9 and no theorem, abstract or survey entry claims them; writing them out (about 10 pages) remains optional future work |
| G3 | The bibliographic details of Thorner–Zaman, Khale, Hooley, Jutila and the theorem numbers are checked against the publishers | **Partly done**: titles, authors and journal data of Thorner–Zaman (arXiv:2108.10878, Math. Z. 306), Khale (arXiv:2210.06457) and Hooley (J. Reine Angew. Math. 452) were checked against the arXiv listings and the MathDoc record; Jutila's details and **all theorem numbers remain unchecked**. These inputs now enter only companion statements |
| G4 | The Matomäki–Radziwiłł II dependence of `comp:windowconst`(c) is either removed or the preprint's status is rechecked on the release date | **Moot for the theorems** (no theorem uses the preprint); recheck only if the companion statement is promoted |
| G5 | Owner decisions: AI Track ratings, byline, whether to post as a sequel to an already posted Paper VI, release scheduling | **Owner action** |

**Verdict.** *Not yet ready for external posting as a stand-alone primary-batch paper (G1 and the rest of G3 are open).* The paper (Theorems A–E, the width law, the sharp window identity and the examples) is complete, typeset, build-clean and internally consistent, and is a defensible **owner-decision candidate** for an alphaXiv AI Track post after G1 and the rest of G3. The route-only companion statements in §9 have been separated from the results; a second note could prove them in full. It does not displace any gated primary-batch paper.

## 4. Suggested specialist readership

*Based on the kinds of published work the repository audits know; no one's current activity was checked and no one has been contacted.* Multiplicative functions in short intervals and sieve methods (Shiu, Selberg–Delange, Matomäki–Radziwiłł-style mean values); normal numbers and digit discrepancy of explicit constants; binary quadratic forms and genus theory (only for the companion statement 9.5).

## 5. Optional outreach draft (NOT sent)

See [`submission/reviewer-inquiry.md`](submission/reviewer-inquiry.md). Nothing was sent or posted.
