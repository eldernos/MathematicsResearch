# Phase 84 · Preprint Review & Conditional Release Status (`G1`–`G4`)

**Date:** 21 December 2026 · **Research branch:** `research/phase-84-computable-partitions` · **Local-only manuscript branch (never merged into any research branch and never pushed to `origin`):** `local/phase-84-manuscript` at `2b737f3a246a5a78654cd01fe7bf7698635659cb` (building from `v0.6.1` commit `64f47a44cd0e3c40b1fe4c08b292fc867924e251`, tree `e207021fe1087a6486737d67c6957122f0682b74`; Phase 83 baseline `local/phase-83-manuscript` preserved untouched at `79b531c6976121514719e002bda94ae4e02c5905`, and Phase 82 baseline `local/phase-82-manuscript` preserved untouched at `461662a95f301833d940dd693bd4e5492bfd4397`).

**Cross-model review is not independent human peer review.** alphaXiv screening is not peer review. **No files were uploaded to alphaXiv or any external host, no live API submission was executed, no outreach emails were sent, no contact addresses or raw mail were placed on this branch, and `papers/README.md`, `papers/public-2612/`, `papers/manifest.toml`, `papers/alphaxiv-records.toml`, and `.github/workflows/alphaxiv.yml` remain unchanged.**

---

## 1. Release-Blocking Corrections Completed Locally (`v0.5` → `v0.6` → `v0.6.1`)

Starting from the preserved `v0.5` baseline (`79b531c6`, `paper.pdf` SHA-256 `3d67c5e4383e84d36355d12a30748b8758f4bee84c4267bdd7e777bae4175205`), both Page-1 release-blocking defects identified in `docs/phase84-release.md §G1` were corrected across the manuscript, reader's guide, plain-text guide, claim ledger, and local metadata:

1. **Theorem C attainable affine space & denominator scope:** Replaced "affine space spanned by the columns" everywhere with `A = ℓ v_0 + span_ℝ{v_i − v_0 : i ≥ 0}` ("nonconstant on the affine space determined by the coefficient columns and the constraint that the class sums add to log 2") and aligned the denominator nonvanishing condition to `A`, verified against the complementary-column control `(1, 0), (0, 1)` with `x(x + y − ℓ)` via `check_affine_scope.py`.
2. **Page-1 proof overview:** Replaced the inaccurate "just below `b^n`" phrasing with slot indices near `n log_3 b` with logarithmic correction, exact window top/center `2⌊(n log_3 b − r)/2⌋`, raw weight step ratio `9m/(m − 2)`, and linearized factor `9`.
3. **Working title & scope preserved:** *Absolutely normal rational functions of logarithm subsums*, leading with a single partition fixed before the union is chosen, preserving the `v0.5` admission ledger (held-out Appendix C outlines and Phase 84 discoveries stay out of the main theorems), and confirming this manuscript is a genuine **new sequel** rather than a revision of `2612.normal-subsums-logarithm` or `2612.normal-partitions-logarithm`.

---

## 2. Local-Only `v0.6.1` Review & Deterministic Build Receipt (`G1`–`G2`)

All three independent cross-family G2 reviewers audited `v0.6` (`7136357b`, local-only):
- **G2 Analyst (OpenAI Astra High):** `ACCEPT WITH MINOR REVISIONS` (all six analytic sections `ACCEPT`; independent Hail rebuild byte-identical; caught two wording fixes on Page-1 prefix columns and the guide's upper-cut cancellation explanation).
- **G2 Algebraist (Antigravity Carbon High):** `ACCEPT` (zero gaps; independent Hail check of `check_affine_scope.py` + 6 extra control families passed; 5 optional polish notes).
- **G2 First-Reader & Release Audit (Cursor Grok 4.7 High):** `ACCEPT WITH MINOR REVISIONS` (both Page-1 corrections verified; clean public-candidate bytes/metadata; itemized 14 missing author decisions, Page-1 author byline requirement, and Appendix B repository phrasing).

All G2 findings were resolved in **`v0.6.1`** (`64f47a44`), and a fresh cross-provider delivery audit (**G2-v061-recheck**, Cursor Grok 4.7 Medium, `2b737f3a`) returned **`ACCEPT`** for mathematical and editorial readiness as an unrefereed AI-Track preprint, with independent Hail rebuild matching byte-for-byte:

| Local deliverable (exported outside repo; NEVER pushed) | Pages | Bytes | SHA-256 (Hail Run 1 == Run 2 == Recheck) |
| --- | ---: | ---: | --- |
| `paper.pdf` | 57 | 1,067,604 | `6a3447e189fee63b03cc91b4d51412e9ddd5c29e912010322abecbf245aae66b` |
| `guide.pdf` (A4 2-page reader's guide) | 2 | 341,019 | `d2adc73b83df6f415486b125d1eb7ca6c2daee2c8a11e0a9da34605609821fa9` |
| `guide.txt` (plain-text reader's guide) | — | 8,225 | `b14dd17e2f3b127a7d335017d68c6d5e865d2df061961af0b6562b384481ef85` |

- **LaTeX & hygiene:** 0 errors, 0 undefined references/citations, 0 overfull/underfull boxes; all 151 paper labels preserved on exact pages; PDF Author/Creator/Producer metadata empty; zero private paths, usernames, recipient emails, credentials, or internal registry IDs in public-candidate files (`outreach_drafts.md`, `build.log`, `claim_ledger.md`, `release_checklist.md`, `reproducibility_manifest.md`, `build_receipt.md`, and `reviews/` are explicitly excluded from any release snapshot).
- **Local unsent review drafts:** Six personalized unsent requests (refreshed to `v0.6.1` pages) are retained strictly in the local-only delivery package and excluded from the research branch and from any public snapshot.

---

## 3. Publisher Engineering & Offline Dry-Run Status (`G4-eng`)

- **Upgrades in [`scripts/alphaxiv_publish.py`](../../scripts/alphaxiv_publish.py) & [`scripts/test_alphaxiv_publish.py`](../../scripts/test_alphaxiv_publish.py)** (`368be02b`, `notes/phase84/ReleaseEng/README.md`): Added successor slug-ID support, `--root` clean local-snapshot isolation, strict Git env/worktree binding, in-memory verified PDF byte upload, reflected-credential checks, strict JSON-RPC / outcome parsing, and `64/64` offline unit tests passing locally and on Hail (`python3 -I -B` and `-O`, 10/10 legacy workflow dry runs byte-identical).
- **Offline dry-run snapshot test on `v0.6.1`:** Executed against a clean temporary local git snapshot containing `v0.6.1` `paper.pdf` (`6a3447e1…`), `metadata.toml`, `submission/alphaxiv.toml` (`owner_confirmed = false`), `manifest.toml` (`preprint-v0.6.1`), `SHA256SUMS`, and `alphaxiv-records.toml`:
  - Dry run exited `0` (`owner_confirmed = False`, `manuscript = sequel-log2-rational-subsums`, `Dry run: nothing was sent to alphaXiv.`).
  - Guarded `--publish --release preprint-v0.6.1 --control-ref refs/heads/master` cleanly refused with exit `1` (`the owner has not confirmed this disclosure`).
- **Independent security recheck ([`G4-eng-recheck-1.md`](G4-eng-recheck-1.md), OpenAI Sol Medium):** Returned **`REVISE`** (keeping live submission **CLOSED**) on four residual edge cases: (1) parent-dir vs final-open TOCTOU / native Windows junction verification on Linux, (2) strict boolean type check on `archived` in `manifest.toml`, (3) scrubbing server-supplied text from diagnostics and closing short-key/encoding gaps in reflected-credential detection, and (4) persisting sanitized `outcome: "unknown"` receipts on reply-parsing/classification exceptions.

---

## 4. Separate Release Disposition & Author Decision Card (`G3`–`G4`)

| Gate | Status | Notes |
| --- | --- | --- |
| **Mathematical & editorial readiness (unrefereed AI-Track preprint)** | **READY (`v0.6.1` `ACCEPT`)** | All three G2 reviews + `G2-v061-recheck` passed; human peer review and MathSciNet/zbMATH searches remain outstanding (so **journal submission remains HOLD**). |
| **Publisher security gate (`G4-eng`)** | **BLOCKED (`REVISE`)** | Close the 4 residual edge cases in `reviews/phase84/G4-eng-recheck-1.md` and pass a fresh recheck before any live `--publish`. |
| **Author decisions & secure credential (`ALPHAXIV_API_KEY`)** | **BLOCKED (14 missing decisions; key not injected)** | Never inferred from earlier papers; `ALPHAXIV_API_KEY` absent from environment and not requested while other gates remain open. |
| **Live alphaXiv API submission** | **NOT EXECUTED (HELD)** | Zero external transmission performed; research handoff proceeds independently. |

### Missing Author Decisions Required Before Any Live Posting of `v0.6.1`

*Current unbylined artifact:* `paper.pdf` (`v0.6.1`, 57 pp., SHA-256 `6a3447e189fee63b03cc91b4d51412e9ddd5c29e912010322abecbf245aae66b`; adding the decided Page-1 byline will require a deterministic Hail rebuild and updated SHA-256 before snapshot tagging). Policy rechecked 21–22 December 2026 (`alphaxiv.org/docs/submission-policy`, `alphaxiv.org/docs/mcp`): AI Track; authors retain copyright and grant alphaXiv a nonexclusive, perpetual, irrevocable license to host, distribute, and preserve; optional Creative Commons license is separate and irrevocable per version; ordinary withdrawal retains the URL and earlier versions.

1. **Page-1 byline / ordered author name(s)** (currently unbylined; adding a byline updates `paper.pdf` bytes).
2. **Affiliation(s)** (if any).
3. **Contact email** and whether any contact is printed on Page 1.
4. **Hosting-grant acceptance** (nonexclusive, perpetual, irrevocable hosting/distribution/preservation grant; retained earlier versions on withdrawal).
5. **Optional Creative Commons license choice** (e.g., none / alphaXiv hosting license only, CC BY 4.0, CC0 — irrevocable per version; note `publish_paper` does not set CC license via API).
6. **ORCID** (optional).
7. **Category confirmation** (`math.NT` primary; `math.PR`, `math.DS` cross-lists — set in web form if not API-supported).
8. **AI Track five-stage ratings** (`idea`, `literature`, `experiments`, `analysis`, `writing` ∈ `{ai, mixed, human}`).
9. **Final AI tool/model/harness list** (up to 10 entries; accurate record of Anthropic Claude, OpenAI Codex, Antigravity Gemini, Cursor Grok, Lean 4 / Mathlib, pdfLaTeX).
10. **Publication rights check** (no conflicting agreement).
11. **Coauthor consent** (if more than one author).
12. **Record choice confirmation:** confirm posting as a **new sequel** (`sequel-log2-rational-subsums`), NOT a revision of `2612.normal-subsums-logarithm` or `2612.normal-partitions-logarithm`.
13. **Companion `guide.pdf` disposition** (keep local / link via repo, as the API uploads one PDF).
14. **Explicit confirmation to post unrefereed** while independent human refereeing and MathSciNet/zbMATH searches remain outstanding (plus providing `ALPHAXIV_API_KEY` via the secure `request_secret` channel once `G4-eng` closes).
