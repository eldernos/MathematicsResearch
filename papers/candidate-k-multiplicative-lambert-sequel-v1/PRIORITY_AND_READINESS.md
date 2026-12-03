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

Paper VI (published preprint draft, record VI): the order `1 − D_N ≍ (log log N)/(log N)^{1−δ}` in base 2 for the class `C(δ; q₀)`, the `7/12` window planting count, and disjunctivity of the character series. Paper X: the sharp translation identity. Candidate K builds on both and **restates** Paper VI's theorem in §1.1 so that a reader can see exactly which part is not new.

### Results claimed as new in this manuscript (subject to a human priority search)

1. **Exact leading constants** `C_χ/(2 log b)` and the **discontinuity** `1 → 1 + log 2` across radices, with the explicit threshold `δ*_b = β_b/(β_b + log 2)` (Theorems A, B). *Assessed as the real content.*
2. The unconditional **window** forms of the order (`a > 7/12`, `a > 1/6` for almost all windows) and, partly conditional or preprint-based, the exact window constants (Theorem C).
3. **Disjunctivity of Lambert series of `Φ(1*χ)` for odd-order characters in every radix**, with the necessity of additivity and a zero-block barrier (Theorem D).
4. The binary-form and Euler-square constants (Theorem E).

### Uncertain priority

* Landau-type asymptotics for *numbers represented by a binary form* are classical; the novelty is the transfer to the extreme discrepancy of the digit sequence of a Lambert series, not the support count.
* Almost-all-window arguments follow the standard Selberg mean-square and log-free-zero-density pattern; an expert may regard Theorem C(ii) as a routine consequence of the literature.
* Exact discrepancy constants for *lacunary-type* real numbers may exist in the literature under different terminology. No search of the discrepancy literature for specific constants was carried out beyond the repository audits.

## 2. One-page plain summary (for a mathematician outside the area)

Write a real number in base `b`; it is *normal* if all digit blocks appear with the expected frequency. A sharper question than "is it normal?" is *how far* from normal a specific number is. The *extreme discrepancy* `D_N` of the first `N` shifted copies measures the largest deviation of any interval's visiting frequency; it equals 1 for the worst case and tends to 0 for normal numbers. Paper VI studied the Lambert series `Σ c(n) b^{-n}` where `c` is a multiplicative function that is `2` on a positive-density set of primes and `0` on the rest — for example `c = r₂/4`, giving the series `(θ₃(1/2)² − 1)/4`, where `r₂` counts representations as a sum of two squares. It showed that `1 − D_N` is of size `(log log N)/(log N)^{1−δ}`, with `δ` the density of the prime set, so the number is far from normal but not as far as a lacunary series.

*What is new here.* We replace the order of magnitude by the exact constant. In base 2 (or any `2^k`) it is `C/(2 log b)` times `log log N/√(log N)`, with `C` the explicit Euler product that already gives the Landau–Ramanujan constant `0.7642…`. In every other base the constant is larger by exactly the factor `1 + log 2`, because the radix valuations of the coefficients (the powers of 2 in `c(n)`) hide behind the extra width of the digits. The same laws hold for windows `[N, N+H)` of positions, for any window length `H ≥ N^a` with `a > 7/12`, and for almost all windows even for much shorter `H`. For characters of odd order (where the support has positive density and the previous method gives nothing about the order), we show the digits contain every word in every base, and prove that one cannot drop the linearity hypothesis. Binary quadratic forms and Euler's square `∏(1 − q^k)²` at `q = 1/b` are treated by the same method.

*Honest scope.* The finite discrepancy inequalities are verified by a proof assistant; the asymptotic estimates are written proofs checked only by AI. Theorems A and B and the width law have their proofs in the paper; the window, odd-character and form results are given with proof routes and pointers into notes.

## 3. Gates and readiness verdict

| Gate | Content | Status |
|---|---|---|
| G1 | A human specialist reads §§3–5 (the width law and Theorems A, B, with the proof of `lem:moment` and `lem:pairs`) | **Open** |
| G2 | The route-only theorems (`thm:almostall`, `thm:windowconst`, `thm:oddwindows`, `prop:barrier`, `thm:forms`) are either written out in full or removed from the front page | **Open** — expansion to roughly 10 more pages needed |
| G3 | The bibliographic details of Thorner–Zaman, Khale, Hooley, Jutila and the theorem numbers are checked against the publishers | **Open** |
| G4 | The Matomäki–Radziwiłł II dependence of `thm:windowconst`(c) is either removed or the preprint's status is rechecked on the release date | **Open** |
| G5 | Owner decisions: AI Track ratings, byline, whether to post as a sequel to an already posted Paper VI, release scheduling | **Owner action** |

**Verdict.** *Not yet ready for external posting as a stand-alone primary-batch paper.* The core (Theorems A, B, the width law, the sharp window identity and the examples) is complete, typeset, build-clean and internally consistent, and is a defensible **owner-decision candidate** for an alphaXiv AI Track post after G1 and G3. The window, odd-character and form sections should either be expanded (G2) or split into a second note before any release. It does not displace any gated primary-batch paper.

## 4. Suggested specialist readership

*Based on the kinds of published work the repository audits know; no one's current activity was checked and no one has been contacted.* Multiplicative functions in short intervals and sieve methods (Shiu, Selberg–Delange, Matomäki–Radziwiłł-style mean values); normal numbers and digit discrepancy of explicit constants; binary quadratic forms and genus theory (for Theorem E).

## 5. Optional outreach draft (NOT sent)

See [`submission/reviewer-inquiry.md`](submission/reviewer-inquiry.md). Nothing was sent or posted.
