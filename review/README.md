# Running project review

`Review.html` is a mathematical review of the whole project. It covers every commit, every phase and every registered result. It is updated at the end of each phase, so it always describes the current snapshot. The first edition, written at Phase 72, is preserved unchanged in [snapshots/phase-72](snapshots/phase-72/).

Open [Review.html](Review.html) in a browser. It is self-contained. Its evidence index is searchable offline. [Review.pdf](Review.pdf) is the print version. [preprint-inventory.md](preprint-inventory.md) is the detailed manuscript inventory behind the review's preprint section.

Cross-model review is not independent human peer review. The review reads the repository's evidence. It does not re-run the builds or re-verify proofs.

## Sources

| Path | Contents |
| --- | --- |
| `sections/*.html` | Narrative sections, assembled in file-name order. They may use placeholders such as `{{n_results}}` or `{{snapshot}}`, which `build.py` fills from the registries. |
| `phases/NN.html` | Chronological review, one file per checkpoint or phase. A suffix such as `77-after.html` sorts after its phase. |
| `commits.tsv` | Commit-by-commit review, append-only. Columns: ordinal, full SHA, phase or era, review category, contribution, git subject, changed-path count against the first parent, and commit link. |
| `template/style.css` | Page and print style. |
| `snapshots/phase-NN/` | Frozen earlier editions, never edited. |

The evidence index at the end of the page is not stored here. `build.py` regenerates it from `docs/registry`, `docs/benchmarks`, `docs/atlas` and `commits.tsv`, with source links pinned to the last reviewed commit in `commits.tsv`.

## Updating at the end of a phase

1. Append one row per new commit to `commits.tsv`, continuing the ordinals. `python3 review/build.py --check` lists any commit reachable from HEAD that has no row. Commits that only touch `review/` are exempt.
2. Write `phases/NN.html` in the house style:
   - each result carries its registry ID and its evidence label exactly as registered. To show the current summary, use a placeholder such as `{{blurb_LS_51}}`. The builder escapes the registry text for HTML.
   - quantifiers are stated explicitly, and what remains open is said;
   - links are pinned to the snapshot commit.
3. Revise the sections whose content changed: the portfolio groups (`30-portfolio.html`), the preprints (`35-preprints.html`), the gaps (`40-missed.html`), the plans (`50-organization.html`, `60-roadmap.html`) and the scope (`90-scope.html`). Update the date line in `10-front.html`.
4. Run `python3 review/build.py --pdf`, which writes `Review.html` and `Review.pdf` with headless Chrome or Edge. Then run `python3 review/build.py --check`.
5. When an edition is substantially rewritten, first copy the current `Review.html`, `Review.pdf` and `commits.tsv` to `snapshots/phase-NN/`.
