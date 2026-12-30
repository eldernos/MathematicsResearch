# Phase 100 · Track E independent recheck

**REVISE, narrowly. B1, M1–M8 and m1–m6 are closed. The recheck finds 1 Major and 3 Minor items, and one failing project gate outside Track E.** No evidence decision on the 97 rows needs to change.

Reviewed commit `743a8a9ab2d3cee00adcc6e1e101af568eef0520` against opening revision `e974bf7a`, the [dispatch](../../docs/phase100-dispatch.md) (section E and the challenge brief), the [prior review](E-review.md) and the [integration note](E-integration.md).

## Open items

### G1 · Gate failure (outside Track E, blocks the Phase 100 close)

`python3 -B scripts/portal.py check --strict --require-blurbs` exits 1 on Windows and on Linux:

```text
docs/retrospective/retrospective-100.md: missing anchor #9-complete-phase-to-topic-navigation-index-phases-1-100
```

The [section 9 heading](../../docs/retrospective/retrospective-100.md#L365) uses an en dash in “1–100”. The portal slug drops it (`phases-1100`). The retrospective HTML builder turns it into a hyphen (`phases-1-100`). Changing only the [link](../../docs/retrospective/retrospective-100.md#L17) would therefore break the HTML. Replace the en dash in that heading with an ASCII hyphen, rebuild the retrospective, and require a zero exit plus a working section link in Markdown and HTML. The integration note already reported a missing anchor here.

### N1 · Major · The `LS-35` title keeps the cardinality error

The [title](../../docs/registry/LS.toml#L735) reads “Real-closed and countable (exp, ln)-closed extensions of normal partition fields”. The repaired statement, clause (4), says that R^(exp,log) and R₁^(exp,log) are countable-stage closures of cardinality 2^ℵ₀. The countable object is the base closure F_(exp,log), fixed before sampling, and it is not one of the extensions. The ledger repaired the statement only, so the generated result pages and the BC-01 and BC-09 pages still print the false phrase.

Proposed title: “Real-closed and countable-stage (exp, ln)-closed extensions of normal partition fields via first-order Sylvester resultant elimination”. Acceptance: the registry and regenerated pages carry no “countable (exp, ln)-closed extensions”, and the integrated verifier authorizes the title change (see the note on fixes below).

### N2 · Minor · `GF-684` scope contradicts its own inputs (missed drift)

The [scope](../../docs/registry/GF.toml#L12775) says that countable-collection intersection remains on paper. The same record's `inputs` and `GF-722` say it is kernel-verified, and statement part (1) includes it. [`ae_subexponential_countable_injective_lists_twoSided_law`](../../NormalityChecker/Phase99PrintClosure.lean#L1097) proves it under subexponential decay. I type-checked that signature and its axioms (`propext`, `Classical.choice`, `Quot.sound`). The Lebesgue version is at [line 1138](../../NormalityChecker/Phase99PrintClosure.lean#L1138).

The inputs changed after `a10bd09c0374` and the scope did not. The 24-row drift table marks the row `PASS`. This understates the formal evidence, and `lean+paper` is still correct because of part (3). Remove the stale clause and, optionally, add the Lean link. Acceptance: scope, inputs and statement agree on countable intersection.

### N3 · Minor · The verifier does not compare the open-problem records

[`load_live_bundle`](../../notes/phase100/Coverage/check_audit_97.py#L363) omits `open-problems.toml` and `occurrence-benchmarks.toml`. In a disposable clone I changed one EOP `tracker_status` to `solved` and the ordinary entry point still returned `STATUS=OK`. The structural portal validators run, but no equality with the opening records is enforced. The integration note's statement that EOP and OB records are unchanged is true at this commit: my separate comparison found no difference in either file. Add both files to the comparison with a mutation control, or state that they are checked outside this tool.

### N4 · Minor · Integration digests are out of date

The last commit added the BA-28 and BA-83 guards and changed the ledger. `expected.txt` was updated and matches. The [integration note's table](E-integration.md) still gives the earlier digests, and its paragraph saying those two fields are “preserved for separate review” is superseded by the [ledger addendum](../../notes/phase100/Coverage/ChangeLedger.md). Record the current values, or label the table with its revision `5dd6db0d`.

| Run at `743a8a9a` | Bytes | SHA-256 |
| --- | ---: | --- |
| Integrated | 23,724 | `ae79bda8926bd4a105c97c16b80dd25f6db46c3aab6b9cdfb4e14a2d7c7a603b` |
| Opening replay | 23,722 | `58ef041d7138bc1fe2c00b526e878135db04183785e1cebdf843dd1abd98429c` |
| Self-tests, 30 controls | 1,210 | `774286cbbbae64c4a61bcfcf9d33a25a244edb640aec1f0d83c7a84a7aac05c2` |

**Note on fixes.** The integrated mode compares every historical field with the approved projection. It rejects a change to the `GF-684` scope, and its repair parser accepts statement, scope and blurb edits only. N1 and N2 each need an authorized projection entry (as `ATLAS_GUARDS` does for the atlas), a ledger addendum with a new digest, a new `expected.txt`, and a portal rebuild.

## Disposition of the earlier findings

| Finding | Result | What I checked |
| --- | --- | --- |
| B1 | Closed | Integrated and opening modes both pass on their intended inputs. The default mode is integrated. |
| M1 | Closed | All 97 basis texts read. The nine retention explanations name the right cores, the cited declarations exist, and no truncated sentence remains. |
| M2 | Closed | `GF-199` and BA-83 state both premises and two separate conclusions. A compiled example with Δ(t) = t² confirms the packing step fails without subadditivity. |
| M3–M5 | Closed | `GF-589` uses fractional digits of mx and agrees with the Lean interval and binary theorems. `GF-39` requires an infinite simple continued fraction. `CC-44` assigns the slope to the denominator. |
| M6 | Closed | The `GF-559` implication matches `coordinates_linear`, with caps 16 and 32 and 3 ∣ q for B = 17. |
| M7 | Closed for the 97 | No paper row among them opens with a Lean-supported or kernel-verified scope. |
| M8 | Closed, residue N3 | The corruptions listed below are rejected. |
| m1–m6 | Closed | Controls 04 and 12 call the production validator. The ledger's fingerprint instructions, `GF-73`, `GF-604`, the 21-row count and `GF-18` are corrected. |

On M6, the title still says “sharp cutoffs 16/32”. No change is needed. The [source review](../../notes/phase65/r1-e2-euler-lags-review-neon.md) supplies a written optimality family, and at its first member I checked D₇ − D₆ = 9,992,064 = 128 · 78,063, where 128 = 16 · 8. This is a paper claim, not a Lean one.

## Independent checks that passed

- **Registry delta.** My own comparison finds 90 changed historical records: 88 statuses, 32 statements, 23 scopes, 5 source lists and 3 blurbs. Every status matches the ledger, nothing outside the 97 changed, and no Lean or proof list changed. Historical totals are 183 `lean`, 33 `lean+paper`, 787 `paper` and 23 `computation`. `GF-723`–`GF-725` are the only new records and are outside this audit.
- **24 retained rows.** All 24 equal their opening records. Against `a10bd09c0374` only the `inputs` of `GF-674` and `GF-684` differ. See N2.
- **Benchmarks and atlas.** Nine evidence fields and two BC-50 descriptions changed. BC-01, BC-02 and BC-04 gained only new result links. No mathematical status changed. The atlas has 27 evidence changes and three text corrections (BA-28, BA-83, BA-249).
- **Companion fixes.** BA-28 now matches [`orbitGram_det_pos_of_irrational`](../../NormalityChecker/ToeplitzDeterminants.lean#L1701). A compiled example confirms that the determinant vanishes at h = 0, b = 2, N = r = 2. BA-83 matches GF-199. Both appear in the generated barrier page.
- **Links.** All 2,551 registry proof links resolve, including fragments. Links in the ledger, coverage guide, integration note and prior review resolve. No repaired `Before` text specific to its own row survives elsewhere.
- **Replay.** Python `-I -B` and `-I -B -O` give identical bytes, exit 0 and empty stderr in all three modes. A clean Linux checkout reproduces the Windows bytes, and the integrated output equals `expected.txt`.
- **Other gates.** The reader digest check passes. On Linux the roster scan passed 184 of 184 checks in both modes, with 59 benchmark tests and 2 classical snapshot tests.
- **Corruption tests.** Run on disk through the ordinary entry point. Rejected: a false statement, an emptied proof list, a restored mixed status, a removed GF-199 premise, a reverted GF-589 repair, an edited GF-684 scope, a changed proof fragment, a reverted BC-33 label, each of the three atlas corrections, a one-byte ledger edit and a deleted new record that a benchmark still linked.

By design, the tool does not validate new results or new barriers, compare `expected.txt` with its own output, or pin the coverage guide. `scripts/verify.sh` does not run it, so it is a phase receipt rather than a continuing gate.

## Outside the 97

These predate this audit and do not affect its disposition. They should be queued before anyone says evidence labels are consistent across the registry.

- Twenty-two `paper` records still open their scope with “Lean-supported”. Seventeen were downgraded in Phase 99: `GF-308`, `GF-347`, `GF-348`, `GF-357`, `GF-364`, `GF-365`, `GF-366`, `GF-379`, `GF-385`, `GF-389`, `GF-495`, `GF-496`, `GF-497`, `GF-500`, `GF-501`, `GF-505` and `GF-506`. The other five are `GF-240`, `GF-241`, `GF-248`, `GF-258` and `GF-286`.
- Forty-one mixed-labelled atlas entries cite only `paper` records, and 21 of them cite a Phase 99 downgrade. An entry may keep the label on its own Lean evidence, as BA-226 and BA-286 do. I did not review the others, so this is a queue rather than a count of errors.

## Scope limits

The Lean signature checks compiled a scratch file against existing build products whose module sources are byte-identical to this commit. It was not a fresh project build, a full `Audit.lean` run or a `leanchecker` replay, and I did not independently build `companion_floor_carry`. I did not run the full unit-test discovery, the site build or an external literature check. Finite checks certify only the tested instances. Cross-model review is not independent human peer review.
