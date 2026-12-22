# Phase 86 reader schema and pilot recheck

Reviewed `b4f8c415b87d75e10f5dc73d489cce14a7f101f4` under [dispatch G](../../docs/phase86-dispatch.md#g--a-results-library-people-can-read). The checkout matched the full SHA and was clean at intake. This recheck covers the [23 corrected pilot entries](../../notes/phase86/Reader/Schema/pilot.json) following the [earlier review](G-pilot.md), the import path, and the digest interface. The earlier Copilot review stopped at its quota. Cross-model review is not independent human peer review.

**Verdict.** Use the pilot after the wording holds below are resolved. Gate bulk writes on output-path protection and a documented, tested recovery procedure. Digest generation accepts the corrected pilot in memory. Portal and digest acceptance still need to run together on the actual imported registry before G closes.

## Migration and digest findings

1. **Blocker · A report path can overwrite registry files in dry-run mode.** In [`cmd_import`](../../scripts/reader_schema.py#L682), `--report` writes arbitrary output after planning, even when `--write` is absent. In a scratch copy, passing the real pilot and `--report <scratch>/docs/registry/ST.toml` returned 0 and replaced the registry file with the report JSON. A report can also alias the input patch. With `--write`, this happens after the registry check. Resolve output destinations before mutation and reject aliases of registry files and command inputs. Apply the same output-path policy to export, merge and fingerprint. Test dry run and write with an aliased report, and an unwritable report with an otherwise valid import.
2. **Blocker · A stale plan overwrites unrelated edits, and a failed batch can leave mixed state.** [`write_plan`](../../scripts/reader_schema.py#L590) saves each file through a sibling temporary and replaces the files one by one. The recorded before hashes are used in the report. Appending a comment to the first planned file after planning lost the comment on write. Injecting failure on the second `os.replace` left `ST.toml` migrated and six target files at their original bytes. A failed write or post-write validation can therefore leave an incomplete migration. Use an exclusive integration checkout, verify before hashes immediately before the first replacement, retain exact before bytes and reject a stale plan. Document recovery for interruption or failed rollback, and exercise failure during staging, replacement and post-write checks. Use exclusive temporary creation and register temporary paths for cleanup before writing. The current cleanup list gains a path only after its write and fsync succeed.
3. **Recovery evidence · Capture both the old files and the old blurb map.** The successful plan verifies parsed fields, record order and raw bytes outside canonical blurb lines. The LF/CRLF tests cover insertion, untouched files, export and exact replay. On a full scratch registry I independently stripped the inserted lines and recovered all original registry bytes, then replaced one blurb and restored the original 23-blurb state byte for byte. The [fingerprint](../../scripts/reader_schema.py#L620) deliberately excludes blurbs. The report has hashes and counts. Export plus `--replace` can restore old values on existing IDs, while the import format only accepts string values and has no deletion operation for new fields. For a mixed insert/replace, retain a pre-write byte snapshot or reversible diff, then verify file hashes, the full exported map including the absence of newly added IDs after rollback, and the non-blurb fingerprint. Commit the approved blurb changes together with the reviewed coverage ledger after validation.
4. **Integration gate · Use the schema validator as the shared editorial check.** At this pin [portal check](../../scripts/portal.py#L2852) calls the schema validator, while [digest](../../scripts/reader_digest.py#L121) has separate rules and a preview-only TOML overlay. For example, a double space is rejected by schema and accepted by digest, which collapses it during rendering. The digest validator also lacks status and provisional context. Reuse the schema rules with the registry context for live and overlay checks, and exercise accepted and rejected examples through both entry points. Use one JSON-to-registry import for production, regenerate the digest from the migrated registry, and check strict coverage and on-disk drift against the same pin. The digest README describes planned portal wiring, which this checkout does not yet contain. The schema README still describes the digest as future work.

## Pilot ledger

Each row was checked against the pinned registry statement and scope. “Pass” means the selected consequence is suitable for the pilot. “Edit” is a clarity improvement. “Hold” identifies a decisive qualification or evidence distinction to resolve before copying the style across the registry. Status labels come from the registry. Keep the extra specialist check for provisional and benchmark-facing entries, including the original-constant and finite-certificate cases, in the final coverage ledger.

| ID | Evidence | Disposition and reader check |
| --- | --- | --- |
| ST-01 | Kernel-verified | Pass. Positive powers start at the first power of the odd prime power. The base in the conclusion is the defining base. |
| LS-01 | Kernel-verified | Edit. The product in the denominator reads as a single ambiguous expression. Use “1/(mˢ·bᵐ)” and keep the empty prime set in the “otherwise” case. |
| LS-21 | Paper proof | Edit. Introduce a class minimum as its smallest index and refer to summing the terms in the chosen classes. The bounded-gap consequence in §4.3 is the right claim for this card. |
| LS-25 | Lean-supported paper proof | Edit. Say “ln 2” consistently and say that digit-block frequencies converge uniformly across the compact set. Zero upper box dimension and zero index density describe different objects. |
| LS-39 | Paper proof | Pass. One algorithm works for all bounded nonconstant integer weightings. The last clause keeps the original ln 2 question open. |
| LS-40 | Kernel-verified | Edit. Name the independent uniform block permutations and the subsum of terms with label zero. “The Fourier average at frequency −1 tends to zero in base 3” communicates the single test. |
| LS-44 | Paper proof | Pass. Cost is polynomial in the numerical index and the claimed normality applies to nonconstant weightings. |
| LS-45 | Kernel-verified | Edit. Replace “excluding the constant weighting” with a separate statement that unit weights recover the original ln 2 and its digits remain open. Nonconstancy already excludes every constant weighting. |
| LS-46 | Paper proof | Edit. “Tail intervals” and “numerator identities” need an object. Say truncated binary and ternary series with tail bounds, and call the numerators substitutes. The two targets are tested separately at each cut. |
| LS-47 | Paper proof | Edit. Say the three series share the label at each odd index, and name the Machin series for π. The deterministic procedure gives the same joint-normality conclusion at zero translation on its own partition. |
| LS-48 | Kernel-verified implication | Hold. “Truncated sums” can sound like partial sums of the logarithm itself. Identify Fourier sums and say what the little-o estimate means. The bound is the hypothesis of the Lean theorem. |
| LS-49 | Paper proof | Edit. “Definedness” can become “whether it is defined”. Explicitly introduce the adjoining of ln 2 before discussing the unresolved elements of its field. |
| LS-50 | Paper proof | Pass. The same random choice covers the countable family and π. “For each source separately” correctly conveys marginal normality. |
| MW-07 | Kernel-verified | Pass. Two examples have limit 2/3 and the separate integer-valued weighting has limit 1 for every mask on the specified support. |
| CR-03 | Kernel-verified | Edit. Expand “upper frequency” to “limiting upper frequency” and say “nonnormal in that base”. The same pair works for all block lengths. |
| DS-02 | Kernel-verified | Edit. Explain that the integer phases are weights indexed by the successive ranges between powers of the prime. If retaining the three numerical results, identify which repeating weight patterns give them in the linked example. |
| CC-18 | Finite certificate | Pass. The lower counts refer to adjacent digits within tested blocks and the intervals are finite. |
| CC-51 | Paper proof using external input | Edit. Say “positive indices n restricted to odd or squarefree values” so the five sums cannot be read as overlapping terms of one sum. “Assuming Ringer’s unrefereed result” more clearly scopes both conclusions. |
| CC-73 | Lean-supported paper proof with external input | Hold. State what the frequency table is compared with. Distinguish the high-probability model onset from the open unconditional onset for the arithmetic digits. The card can select the model result and its arithmetic qualification. |
| GF-127 | Paper proof | Hold. Give the lower bound as a proportion bounded away from zero across all sufficiently late windows, with complete occurrences. “A positive proportion” could mean a single occurrence in each finite window. Attribute the unrefereed claim as the result reconstructed in the note. |
| GF-361 | Finite certificate | Pass. The two enclosures use four terms each and certify 23 fractional binary digits together. |
| GF-411 | Finite certificate | Edit. Replace “56 strict real middle-third cases” with language about the middle-third intersection cases and their strict inequality, or select the integer-base census for the card. Keep the finite parameter limitation. |
| GF-435 | Finite certificate | Edit. Name the distribution function and say “maximum minus minimum of the difference from uniform”. “Finite example” can be read as a finite digit sample. The computation determines an exact range for a specified infinite digit law. |

### Suggested replacement for each hold

**LS-48**

> Lean proves base-b normality for a bounded integer weighting of the odd logarithm series if, at each nonzero frequency, the truncated Fourier sums over retained starts divided by 3ʳ tend uniformly to zero across prefixes of shell r.

**CC-73**

> With high probability, all independent-block model prefixes from 5 × 10¹⁰ onward have 10-bit frequencies within 0.01 in total variation of the model law. Its transfer to the translated Lambert sum uses an unrefereed preprint, and an effective arithmetic onset is open.

**GF-127**

> For the Erdős–Borwein constant, fix a binary word and an exponent a above 7/12 and at most 1. In every late window starting at N of length from N to the power a up to N, the fraction of starts of complete occurrences is bounded away from zero, as in an unrefereed claim.

## Verification at the reviewed pin

- Windows Python 3.13.13. `python -X utf8 -B -m unittest scripts/test_reader_schema.py scripts/test_reader_digest.py` passed all 98 tests. `python -X utf8 -B scripts/reader_schema.py import notes/phase86/Reader/Schema/pilot.json` planned 23 inserts across seven files. The existing LF/CRLF integration test runs on disposable copies.
- Swapping all three hold replacements into the pilot in memory still planned 23 inserts and passed the digest's blurb validator.
- `python -X utf8 -B scripts/reader_digest.py check` passed with 860 pending entries in the live registry. Applying the 23 pilot strings in memory through `apply_overlay`, then running `build_digest` and `check_digest`, produced 66 pages, 837 pending IDs and a maximum of 197,225 bytes in `docs/digest/phases.md`. A second build produced identical text. This covers the pilot and in-memory digest checks. Generated portal/site integration and browser layout are outside this receipt.
- The scratch controls ran only against temporary registry copies. They confirmed exact recovery from pre-write bytes, a successful blurb replacement and reversal, stale-plan data loss, a partial write on an injected second replacement failure, and registry clobbering through the dry-run report path.
