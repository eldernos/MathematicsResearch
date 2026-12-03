# Reviewer packet — NOT SENT

**What to read, in order of value.**

1. `paper.pdf`, §1.1 (what Paper VI proved) and the survey table `tab:survey`. Every theorem A–E is proved in the paper; §9 holds route-only companion statements that are not claimed.
2. §§3–5: sub-threshold width law (`thm:width-law`), the first-moment and concentration lemmas, composite even radices. These carry Theorems A and B and are written in full.
3. §11 (formal verification, external-input audit table, AI use).
4. `LEDGER.md` (claim by claim, with evidence labels) and the "Known soft spots" list.

**What was and was not checked.**

* Kernel-verified: 15 Lean declarations (directory in `LEDGER.md`), pinned to `20df915da5b16ba7548c9eaa8d7c7234adaefd30`.
* Mechanically checked: every `\lean{…}` pin resolves to the cited declaration line; the PDF builds on Hail with 0 undefined references and citations, 0 BibTeX warnings and 0 overfull boxes; `independent_check.py` passes (finite identities only).
* **Not checked by any human.** Cross-provider AI review is not independent human peer review.
* **Route-only companion statements** (not claimed; no theorem uses them): `comp:almostall`, `comp:windowconst`, `comp:oddwindows`, `comp:barrier`, `comp:forms`.
* **Unrefereed preprint input**: Matomäki–Radziwiłł II, only in the companion statement `comp:windowconst`(c); no theorem uses it.

**Questions for a reviewer.** (1) Is the decomposition of the first moment of `log c(n)` (`lem:moment`) correct, including the use of Shiu's bound for the exponent-two part? (2) Is the radix-valuation step (`lem:val`) the right treatment of the odd-radix factor `1 + log 2`? (3) Are Step 1 and Step 5 of the proof of Theorem D correct? (4) Is the companion statement 9.1 (almost-all windows) known or routine?

**Reproduction.** `python -B -I independent_check.py` (standard library; about five seconds). Lean: see `LEDGER.md`; the full build is a Hail task and was **not** rerun for this package.
