# Candidate K — Exact Discrepancy Laws and Radix Dependence in Multiplicative Lambert Series (Paper E)

**Status: unreleased candidate, 3 December 2026. NOT SUBMITTED anywhere.** Sequel to [Paper VI](../06-multiplicative-lambert/) (alphaXiv record VI). **Cross-provider AI review is not independent human peer review**: no human specialist has read any proof in this package.

| File | Role |
|---|---|
| [`paper.pdf`](paper.pdf) · [`paper.tex`](paper.tex) · [`references.bib`](references.bib) · [`byline.tex`](byline.tex) | The manuscript (21 pages, compiled on Hail) |
| [`metadata.toml`](metadata.toml) | Title, abstract, registry identifiers, evidence summary, AI disclosure |
| [`LEDGER.md`](LEDGER.md) | Claim-by-claim ledger with evidence labels and the Lean declaration directory |
| [`VERIFICATION.md`](VERIFICATION.md) | Hail build receipt, Lean pin check, external-input audit, reproduction commands |
| [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md) | Priority assessment, plain summary, gates and release-readiness verdict |
| [`independent_check.py`](independent_check.py) | Standard-library finite checks (exact identities on finite ranges; deterministic) |
| [`submission/`](submission/) | Drafts only, **all marked NOT SUBMITTED**; [`submission/ALPHAXIV_SETUP.md`](submission/ALPHAXIV_SETUP.md) is the 17-item owner checklist |

## What the paper proves, in one paragraph

For a real nonprincipal Dirichlet character χ, the extreme discrepancy deficit of the Lambert series L<sub>χ</sub>(b) = Σ<sub>m≥1</sub> χ(m)/(b<sup>m</sup>−1) satisfies 1 − D<sub>N</sub> ∼ C<sub>χ</sub>/(2 log b) · log log N/√(log N) in every radix b = 2<sup>k</sup> and is multiplied by 1 + log 2 for every other radix, so the leading constant is discontinuous across radices. The same asymptotics are proved for general multiplicative support classes up to an explicit threshold δ\*<sub>b</sub> (odd radices: 0.5906…), with two-sided bounds beyond it. The window gap has the same order on every window N<sup>a</sup> ≤ H ≤ N with a > 7/12; for every nonprincipal character and every nonzero additive Φ the Lambert series of Φ∘(1\*χ) are disjunctive in every radix, and additivity cannot be dropped; the deficits of θ<sub>3</sub>(1/2) and, granting the CM-eigenform input for η(12τ)<sup>2</sup>, of Euler's square follow by the same method. The finite discrepancy inequalities are kernel-verified in Lean 4 at commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30`; every analytic estimate is a written proof resting on named external theorems audited in §11 of the paper. **Every theorem stated on the front page (Theorems A–E) is proved completely in the manuscript.** Statements on almost-all windows, exact window constants, windows for odd-order characters, the zero-block barrier and binary quadratic forms are *not* results of the paper: they appear only in §9 as route-only *companion statements* that point to pinned repository notes (see [`PRIORITY_AND_READINESS.md`](PRIORITY_AND_READINESS.md)).

## Boundaries

* Source pin `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (verified by receipt `b25ee4f`; `NormalityChecker/` is unchanged on the Phase 43 baseline `428e434`).
* No benchmark status, registry entry, release manifest, alphaXiv record, tag or archived manuscript is changed by this package.
* Finite digit statistics and `independent_check.py` are finite measurements only and are never evidence for an asymptotic constant.
