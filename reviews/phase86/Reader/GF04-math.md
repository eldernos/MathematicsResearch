# G2 mathematical review: GF-361 to GF-480 blurbs

Pin: `5e1a73305135da63baa3c482d9ce3e201b3d8d7e`. Scope: the specialist half of G2 in `docs/phase86-dispatch.md`.

**Count.** 120 records requested, 120 present, 120 read. 112 pass and 8 need a change. None are missing.

**Passing ranges.** GF-361, 363–366, 368–395, 397–420, 422, 425–440, 442–453, 455–480.

## Changes

Replacement text is in editorial patch `GF04-math.json` (see [integration](README.md)), keyed by identifier.

| ID | Issue in the current blurb |
| --- | --- |
| GF-362 | Never names the real whose upper discrepancy the criterion decides. |
| GF-367 | Gives one direction of an equivalence and calls the longer partial sum the error bound. |
| GF-396 | Replaces the general theorem with one instance that its statement does not name. |
| GF-421 | Describes only the occurrence test of seven. |
| GF-423 | Omits the headline rationality criterion and reports only the protected primes. |
| GF-424 | Says positive denominators. The record allows any admissible (nonzero) denominators. |
| GF-441 | Omits both headline consequences (bounded-period runs and digit changes). |
| GF-454 | "Even numbers avoiding base-four zero" reads as even integers. |

## Conditional and provisional sources

- GF-402 rests on an unrefereed preprint. Its blurb states the assumption and passes.
- GF-441 rests on two preprints. The replacement keeps that dependence in words.
- GF-473 cites a source recorded as published.
- No computation blurb in the range presents finite evidence as an asymptotic theorem.

## Method and limits

Each blurb was compared with the title, statement, scope, status and input sources of its record. Proof notes or manuscripts were consulted for selected entries, including GF-379, 386, 396, 402, 423, 424, 431, 437 and 473. No theorem was re-proved.

Two finite spot checks agree with their blurbs: no positive integer below 3^17 with ternary digits 0 and 1 has sixteen times it of the same form (GF-427), and the `101` forcing prefix gives ternary digit `n+1` of φ for every matching `n < 1500` (GF-473). These establish only finite facts.

Left passing: GF-444 names one of its three covered cases, which is true as written. First-reader clarity was not assessed. This is model review, not independent human peer review.

## Validation

`python -B scripts/reader_schema.py import fixes/GF04-math.json --replace` (dry run, no `--write`): exit 0, 8 entries, all `replaced`. The registry was not edited.
