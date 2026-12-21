# Phase 83 G · A preprint that invites a mathematical check

[Dispatch](phase83-dispatch.md) · [Phase 82 hold and inventory](../reviews/phase82/Publication.md) · [Priority ledger](../notes/phase82/Priority/README.md) · [Formal scope](../notes/phase82/Formal/README.md)

**Commission a revised paper, a reader's guide and a local alphaXiv submission package.** Prepare a preprint through which the author can seek independent human review. Do not wait for a referee to reply before finishing the package. Keep the publication decision separate from mathematical verification. This phase authorizes no upload, private platform draft, license grant, authorship assertion, email, comment, journal submission or public release of the manuscript.

## G0 · Preserve the starting draft

The internal v0.2.1 manuscript is on local branch **local/phase-82-manuscript**, commit **461662a95f301833d940dd693bd4e5492bfd4397**. The delivery copy is in **C:/Users/chaos/phase82-manuscript-delivery/**. Its 49-page PDF has SHA-256 **26654427d25d8b89c70724c15947189e203eadb90b879ce2d949b7cad1f697a1**. Verify the source revision and file hash. Read the actual TeX, claim ledger, revision log, build record, both referee reports and their recheck. Reconcile the ledger's v0.2 heading with the v0.2.1 delivery. Preserve both originals.

Start a separate **local/phase-83-manuscript** lineage from that local commit in a prepared, isolated checkout. Give the editor the exact local source and research SHAs. Keep the manuscript and private reviews off the remote-bound research branch, including intermediate history. Keep release archives and prior posting copies unchanged. Use private transfer to Hail. Retain the local branch and export a new durable delivery folder, preferably **C:/Users/chaos/phase83-manuscript-delivery/**. If it already exists, use a fresh versioned sibling. Keep the user's original files intact.

## G1 · Editor's brief

> Start from v0.2.1 now. Complete the baseline revision while A–F run. Write for a number theorist deciding whether to spend an hour checking a proof. Put a precise theorem, the example that motivates it and the exact exception on the first page. Give readers a short route to the proof. Make the basic sequel self-contained and keep the prior work comparison precise. Build and inspect the PDF on Hail, preserve a redline or revision log and return local artifacts. No posting, external outreach, pushes or child agents.

### Title decisions

Use one paper by default. Decide from the strongest independently checked statement, its novelty relative to earlier constructions and how centrally it appears in the paper.

| Scope that actually survives | Working title |
| --- | --- |
| Established Phase 82 baseline | *Algebraic independence and absolute normality in partitions of the series for log 2* |
| A1 clears review, field result leads and the generator restriction is explicit | *A field whose irrational elements are absolutely normal* — subtitle *A construction from subsums of the series for log 2* |
| If the field consequence is classical in broad form or secondary to the construction | *Absolutely normal rational functions of logarithm subsums* |

Use the field title only for the rationally generated field of A1. It does not describe the full field containing ln 2 or the proposed real-closed extension. Spell out “absolutely normal” on first use. Avoid “normal field”, which has a different algebraic meaning. Never claim normality of ln 2, general preservation of normality by rational functions, priority or a fully machine-checked proof in a title.

### Opening to test against the proof

For the baseline consider opening with this example in the author's eventual voice.

> Write log 2 as the sum of 2/(*m*·3ᵐ) over the positive odd integers *m*. We partition the indices into infinitely many classes. Choose any nonempty proper collection of those classes and let *z* be its sum. The same partition makes *z*, its reciprocal and the product *z*(log 2 − *z*) normal in every integer base. The two complementary sums add to log 2, whose normality remains open.

If A1 passes, place a boxed field corollary directly after the example. Define the path generators, the countable coefficient field and the **smaller** field over ℚ. State why the small field omits ln 2 and why all irrational elements in it are covered. Include its dimension and joint-normality consequences only after their own reviews. Show the two-line deduction from the nonlinear theorem instead of asking readers to reconstruct it.

### Baseline revision

- Give each of the four main theorems a plain-language consequence. Distinguish statements about the same realization from ones using incompatible schedules. Keep costs for the selector, the partition, a fixed background and a universal budget separate.
- Include the short marks-count proof used by Lemma 8.8, checking the original construction, indexing and small cases at [Phase 78 §6](../notes/phase78/Partitions/README.md#6-a-thin-repair-whose-births-thin-out). Recheck the precise form of (M) against the actual lemma before adding it. Remove the imported assumption only if the proof covers its exact domain.
- Check the [Phase 81 corrections](../reviews/phase81/B-recheck-1.md#remaining-minor-wording-issues), affine restrictions, both coefficient orderings, active-label exceptions and the exact all-prefix passage. Preserve the independent algebraic and regular-point proofs without circular cross-references.
- Replace repository shorthand in the main narrative by definitions and standard theorem names. Use an appendix for the versioned proof-to-declaration map. Test every local reference from the perspective of an outside reader. Do not send the reader to a private file or an inaccessible commit for a load-bearing proof.
- Verify the two earlier [posted logarithm papers](../papers/public-2612/README.md) and state the genuine differences in quantifier order, bases, cost and formalization. Give the new submission a distinct purpose. If a finding merely revises a posted result, flag the versioning decision for the author.
- Maintain one stable baseline and one extension ledger. Accept an extension only with a pinned proof, independent reconstruction, repaired objections, a compatible common event and a revised front-page statement. Preserve the baseline even if extensions fail. A new theorem may merit a separate future paper when it obscures the shorter proof or materially changes the dependency chain.

## G2 · Independent reading and priority

One analyst reconstructs the common moving-block estimate, real-frequency range, exposure, exact intercept, frozen slope and martingale argument from the manuscript alone. One algebraist tests adaptive patterns, affine rank, descent, the field corollary and any real-closure claims. A third reader checks the first page, title, notation, citations and theorem-to-proof navigation without the project notes. Report precise page, statement, objection, smallest repair and verdict. Recheck the final revised SHA. Cross-model review is not independent human peer review.

Update the [priority agenda](../notes/phase82/Priority/README.md). Search by both theorem and mechanism, including rational-function normality, subfields with prescribed normal elements, independent perfect sets, Mycielski-type methods, algebraic functions and finite-state dimension. Test whether a general existence theorem already yields a field through a shorter route. Identify what survives through the log-series restriction and post-selection requirement. Record checked primary statements, databases actually accessed, unsuccessful access and the remaining MathSciNet or zbMATH questions. Do not claim a human search was performed by an agent.

**Held-out extensions.** Require Package D's two separate blind reconstructions and fresh rechecks before any admission. Explicitly decide include, appendix, defer, narrow or withdraw for each. If either extension conflicts with the draft's main statement, resolve that conflict before marking any version ready. A result can stay out for focus even if correct.

## G3 · Lean companion

Start from the existing [declaration map](../notes/phase82/Formal/README.md). Inspect actual types before allocating modules. Prioritize complete theorem paths to a reader-facing statement over raw declaration counts. Run Lean work on Hail.

1. For A, target the field-generation reduction from rational images, finite polynomial dependence or the joint character equivalence. Separate the assumed existence of a suitable generating family from what Lean proves given that family.
2. For B and C, isolate any mathematically stable derivative-descent or algebraic branch lemma. Preserve domains and all regularity assumptions.
3. For the baseline pursue the largest remaining gap between formal bounds and the actual partition theorem, for example assembling the finite-window estimate into the shell limit, or the concentration-to-common-event step. Check the existing [moving-window](../NormalityChecker/Phase82MovingWindow.lean), [probability](../NormalityChecker/Phase82ExposureMartingale.lean) and [extension](../NormalityChecker/Phase82Extensions.lean) modules first. Do not count the same Azuma inequality twice.
4. For all additions report the exact theorem, imports, remaining hypotheses, axioms, dependency path and Hail evidence. Prefer a smaller checked result over an unfinished flagship. Keep each new module in exactly one build unit. The coordinator owns shared files. A conditional formal statement is labeled as such.

## G4 · Make review practical

Write and render a one- or two-page reader's guide and a short text version. Give the statement, examples and a page map for the **final PDF**, with three entry points.

| Reader | One concrete question to check |
| --- | --- |
| Algebra or transcendence | Does the finite restriction count rule out a polynomial relation even when the unions are chosen after the partition? |
| Uniform distribution | Does the shell-wide frozen slope justify real-frequency cancellation on every partial prefix? |
| Probability | After exposure of earlier blocks, is there still a full independent permutation in the retained window at each tested start? |

For each entry include the theorem, exact proof pages, one hostile case, and the point where a counterexample would break the proof. Link or bundle the exact relevant source and checked declarations when available. Provide a concise statement of what is proved in Lean, what is argued on paper and what is an external input. Avoid asking someone to audit an entire 49-page paper as their first step.

**Unsent outreach drafts.** Prepare two short variants, each with one question. Use a real public link only after an authorized posting. Keep drafts local. Suggested subjects:

- *Can you check the field corollary for absolutely normal logarithm subsums?*
- *A question about absolute normality under rational functions*
- *Does the uniform estimate survive post-selected subsums?*

Suggested note for the baseline, to be updated with actual page numbers:

> I’m seeking a check of one step in a preprint on partitions of the series for log 2. The claim covers every proper nonempty union chosen after the partition. Would you be willing to look at the passage from finite label restrictions to all choices on pages [pages]? The two-page guide points to the claim and the counterexample we used to test it. The work used substantial AI assistance. Parts of the argument are checked in Lean, and the remaining analytic steps are written proofs. [Preprint and guide]

## G5 · Local alphaXiv package and release decision

The [official alphaXiv submission policy](https://www.alphaxiv.org/docs/submission-policy), checked 21 December 2026, distinguishes the AI Track from the Human-written track, screens submissions for platform suitability and preserves earlier versions. Recheck the live policy and submission fields before advising on release. Plan on the **AI Track** for a predominantly AI-generated manuscript. State the actual extent of AI involvement, and be precise that neither screening nor model review constitutes human peer review.

Produce a local release checklist, proposed title and searchable plain-text abstract, concise keywords and suggested subject categories, an accurate AI-assistance and verification statement, related-work links, version history, a reproducibility manifest and the unsent review invitation. Use the final title consistently in the PDF, metadata and guide. Prepare a version suitable for the author's final decisions, with unresolved author or license choices tracked separately. Do not invent an author, affiliation, email, consent, hosting license choice or identifier.

**Two decisions.** Report whether the file is ready for the author's decision on a review-seeking preprint, and separately whether it is ready for a journal submission. No reply from a human referee is required to finish this local preparation. The Phase 82 hold remains in effect for external action until the author explicitly changes it. If seeking feedback first, give the author an option to authorize a disclosed, unrefereed alphaXiv preprint while human review and priority checks remain outstanding. Identify any substantive unresolved proof defects as blockers to presenting the affected theorem as established.

Describe the platform's ongoing hosting rights, version retention even after withdrawal, optional public license implications and author approvals using current official guidance. Never use an upload as a way to test layout, metadata or eligibility.

## Acceptance and handoff

- Build on Hail from a pinned clean local source revision with the dependencies and exact commands recorded. Rebuild cleanly, compare hashes and explain any differences. Inspect the rendered title, first theorem, diagrams, formulas, tables, line breaks, page map, bibliography and final supplement. Resolve missing references and material layout issues.
- Retain sources, PDF, guide and text version, local metadata, draft messages, build log, revision log, prior-art matrix, claim ledger, referee reports and recheck in the new delivery folder. Return exact paths, local branch, SHA, file sizes and SHA-256 digests. Preserve v0.2.1 unchanged. Inspect PDF metadata and supplementary files for private paths and internal review material before identifying an upload candidate.
- On the research branch place only the public-safe mathematical notes, priority and formal crosswalks and a status summary in **reviews/phase83/Publication.md**. Keep private drafts and reports out of remote ancestry. Check every outgoing commit, not only the final tree. Leave the publication decision to the author.
