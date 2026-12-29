# Phase 97 · External-input audit (29 December 2026)

Ran `python scripts/check_external_inputs.py --online` live on 29 December 2026 (exit 0), audited three live primary-source Berkeley Inner Model Theory PDFs in [notes/phase97/PrefixGame/BerkeleyAudit.md](../../notes/phase97/PrefixGame/BerkeleyAudit.md), and documented the primary literature context in [notes/phase97/PriorArt/README.md](../../notes/phase97/PriorArt/README.md).

- **Offline & online registry check:** **43** registered external sources (`+0` new external sources introduced by Phase 97); **26** not yet published after refereeing.
- **Live online arXiv API results (29 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`): arXiv lists `v2`; `review_status` retained at `preprint` pending direct theorem comparison against `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`): arXiv records a journal publication; `review_status` kept unchanged pending direct verification of theorem numbering in the published version.
  - All other tracked arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain `preprint` / `unrefereed-claim` status.
- **Live Berkeley Inner Model Theory audit (29 December 2026):**
  - Fresh live downloads matched all three audited PDFs byte for byte (`CanonicalModel.pdf`, `380,331` B; `DetCon.pdf`, `263,842` B; `AI_statement.pdf`, `96,910` B).
  - **Verdict:** **Zero direct dependencies** on any repository theorem. Both manuscripts are treated as unrefereed preprints; `GF-706` relies solely on ZFC Borel determinacy (Martin 1975) for its perfect-information game comparison, with zero large-cardinal or HOD assumptions.
- **Phase 97 external-dependency boundary:**
  - All Phase 97 registered results (`GF-703`–`GF-711`) introduce **zero new unrefereed external inputs** (`input_sources = []`).
  - `GF-705` cites standard textbook Cook–Levin / Megiddo–Papadimitriou frameworks; `GF-706` cites Martin (1975); `GF-707` retains classical PNT / PNT-AP as external inputs for asymptotic prime/residue equivalents; `GF-708` uses classical irrationality measures / Hermite–Padé forms.
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28; `GF-708` linked into `registry_ids` of `BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16` with every status and evidence field untouched).
