# Refreshing the proof-index source lock

The offline proof index reads the registry, the atlas, the benchmark files, the declaration index and the headings of every note. [`sources.json`](sources.json) records what it may read. The lock names one commit, the *pin*, and gives the SHA-256 digest of each listed source and one digest for the complete set of notes. It also records the expected number of records of each kind. A build stops at the first disagreement. An edited registry file, a new note or a changed count stops it as well. Use the procedure below to move the lock to a new input snapshot. Nothing in it relaxes a check.

## What the lock contains

| Field | Meaning |
|---|---|
| `pin` | The commit *S* whose tree supplies every indexed source |
| `files` | Digests of the listed TOML and JSON sources |
| `notes_hash` | One digest over all `notes/**/*.md` |
| `counts` | Number of records of each kind built from those sources |
| `public_manifest` | Digest of [`rules.json`](rules.json), which carries the same pin |
| `private_manifest`, `private_extensions` | Digests of reviewed private rulebooks. A refresh copies them unchanged. |

A file digest is SHA-256 of the file's bytes after each CRLF has been replaced by LF. The notes digest is SHA-256 of the compact JSON object that maps each note path to its file digest. The keys are sorted, the separators are `,` and `:`, and the text is ASCII. This is the engine's canonical encoding. The constant `PIN` in `scripts/arithmetic_engine/proof_index.py`, the pin in `rules.json` and the sentence naming the pin in the [index guide](README.md) all agree with `sources.json`. The inventory test in `scripts/test_proof_index.py` repeats the counts.

The counts for the 50 classical constants, 27 arithmetic families, 28 occurrence targets and 15 problem records are permanent. A refresh that would change any of them is refused.

## Procedure

The refresh reads the sources from Git objects, never from the working tree. It needs Python 3.11 or newer and Git, and no other package. It makes no network connection, imports no engine module and reads no private rulebook.

1. Finish every indexed source, including notes and regenerated indexes. Commit them as the input snapshot *S*. The lock files themselves are not indexed sources, so *S* still carries the previous lock.
2. Review the changes:

   ~~~sh
   python3 -I -B scripts/refresh_proof_sources.py plan . S
   ~~~

   The report lists each changed file digest, each changed count, the old and new notes digests and the new rulebook digest. When the previous pin is present in the history, it also lists the notes that were added, removed or changed. The tool checks that the previous commit reproduces the old notes digest. A registry family file `docs/registry/XX.toml` that is missing from the lock is refused until it is named with `--add-source`. A listed source absent from *S* is refused until it is named with `--drop-source`. Use these options only after review.
3. Write the lock either to a separate directory for inspection or into the checkout:

   ~~~sh
   python3 -I -B scripts/refresh_proof_sources.py apply . S --out ../lock-review
   python3 -I -B scripts/refresh_proof_sources.py apply . S --write
   ~~~

   Five files change: `sources.json`, `rules.json` (pin only), the pin constant, the pin sentence in the guide and the inventory test. The rule statements, the private allowlist and every indexed source stay byte for byte the same. Commit these files in a separate commit after *S*. No file refers to the commit that contains it.
4. Check the result:

   ~~~sh
   python3 -I -B scripts/refresh_proof_sources.py check . --snapshot S --baseline PREVIOUS --only-lock-diff
   python3 -B -m unittest discover -s scripts -p 'test_proof_*.py'
   ~~~

   `PREVIOUS` is a commit that carries the previously reviewed lock. The check recomputes every digest and count from *S* and compares the checkout against them. It refuses unlisted, missing or edited notes. It also confirms that the private allowlist and the rule content agree with the baseline apart from the pin. The last option refuses any change since *S* outside the five lock files.
5. Build a fresh index in a directory outside the project and query it, as in the [five-minute tour](README.md#five-minutes-in-a-clean-source-export).

The commands exit with status 0 on success, 1 on a rejected check and 2 on a usage or environment error.

## Candidates made under an earlier pin

Each candidate document records the pin of the index that produced it. Verification refuses a document with a different pin. After a refresh, documents made under an earlier pin remain records of that pin. They are not relabelled. To obtain a candidate for the new pin, run the search again, or recertify the recorded task and witness with the current checker, and verify the new document. The replay conclusion and the checker version must equal those of the earlier document. Only the pin and the content identifier differ. If the checker version has changed, recertification is refused and the incompatibility is reported.

## Limits

The lock establishes that the index was built from the named files. It is not evidence about mathematical content. A rule, declaration or note means what its source states, at the evidence level recorded there.

The additional `linked_hash` pins a canonical map from every local registry
proof, source and computation link and every declaration file to its LF
digest. A changed target invalidates the index even if the registry entry
is unchanged. This includes the Lean source behind a declaration link.
Builds use the lock offline. The Git-based check establishes its connection
to the named committed snapshot.
