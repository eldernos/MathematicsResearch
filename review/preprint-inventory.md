# Preprint and manuscript inventory (Phase 77)

Snapshot `48c36885` (Phase 77), 17 December 2026. Companion to the running review in [Review.html](Review.html). Nothing was built for this inventory. Page counts were read from the tracked `paper.pdf` files with pypdf. Where there is no tracked PDF, the entry gives the `.tex` line count instead.

Convention in this file: **[F]** marks a recorded fact with its source. **[J]** marks my judgement. Cross-model review is not independent human peer review, and no manuscript below has had a human specialist read it, according to the repository's own records.

---

## 0. Headline findings (all [F] unless marked [J])

1. **Nine public alphaXiv preprints exist, but only six are in `papers/alphaxiv-records.toml` and the front-page README.** [F] `README.md` L88 says "Six preprints are public": I, VI, VII, X, P, S. `docs/phase77.md` and `notes/phase76/Results.md` add three more public alphaXiv preprints by Christopher Anderson:
   - *Normal subsums of the logarithm series at iterated-logarithm cost* (`2612.normal-subsums-logarithm`, PDF v1.4, platform v1).
   - *Normal subsums for every nonempty proper union in a partition of the logarithm series* (`2612.normal-partitions-logarithm`).
   - *First-order discrepancy of the Copeland–Erdős decimal* (`2612.copeland-erdos-discrepancy`, PDF v1.1).

   No `.tex` or `.pdf` source for any of the three is tracked anywhere in the repository (`git ls-files` shows no `.tex` outside `papers/`, and no `papers/` directory holds them). Their results live only in `notes/phase75`, `notes/phase76`, `notes/phase77` and Lean modules `Phase75Normal`, `Phase75Diagonal`, `Phase76Union`, `Phase76Thin`, `Phase77Repair`. They are in neither `alphaxiv-records.toml`, `manifest.toml`, `SHA256SUMS` nor `docs/registry/papers.toml`.
2. **Three posted papers have no release tag.** [F] I v3.0, P (short v1.0) and S v1.0 are recorded with `release = "untagged"`. The last manuscript tag is `manuscripts-v2.0.0` (25 Nov 2026), and the last tag of any kind is `research-phase33` (30 Nov 2026). The posted I v3 PDF (`ad8cf6c9…`) and P PDF (`c05f3fc5…`) match the tracked repository PDFs by SHA-256. For S the public PDF (`5c12216b…`) differs from the repo PDF (`ca237839…`) in its page-1 byline (README L88; `alphaxiv-records.toml` records both hashes).
3. **No recorded erratum or withdrawal for any posted paper.** [F] The Phase 42 audit (`notes/phase42/p3-published-papers-audit-sonnet.md`) found "0 errata, 0 withdrawals" for I, VI, VII, X. A grep for erratum/errata across notes and docs finds only a bibliographic correction (GF-501, Bugeaud–Evertse citation, Phase 61, fixed before S went out), a BA-293 fix, and one arithmetic slip in unposted P v7 (see §2.P).
4. **The unrefereed Ringer preprint (Hexagon 2612.01141v1, 10 Dec 2026) does not touch any posted paper.** [F] It is a dependency of only these unposted items: `candidate-a-signed-lambert-v3` (Part I), `09-erdos-borwein-note-v2`, `14-subsequent-results`, and registry entries CC-51 to CC-54. Commit `f3de0637` (16 Dec) marked BC-37, BC-38, BC-39 and EOP-06 as provisional because of this dependency. The posted S depends on two other unrefereed preprints (Yu, Krisman) as External input for Theorem 2 only (Theorem 1, the all-base implication, is kernel-verified with zero external inputs).
5. **`docs/registry/papers.toml` is stale.** [F] It lists only I–X (v1.x and v2.0). It has no entry for I v3, VII v2, IX v2, XI to XVI, any candidate, P, S, or the three Phase 75–77 preprints. Its `status` for I, VI, VII and X is `draft`, although the allowed vocabulary includes `published` and those four are posted.
6. **Directory sprawl.** [F] `papers/` has 57 paper directories (plus `common`, `reviews`, `submission`, `wave2-audits`), about 700 tracked files and 48 tracked PDFs. 29 of the 57 are `candidate-*` directories, and 15 of those are superseded versions of the same candidate. See §4.

---

## 1. Summary table (one row per distinct paper)

Status vocabulary: **POSTED** = on alphaXiv. **TAGGED** = inside GitHub release `manuscripts-v2.0.0`, not on alphaXiv. **ARCHIVED-v1** = frozen in `manuscripts-v1.0.0/v1.1.0`. **CAND** = unreleased candidate, not in manifest. **DRAFT** = in tree with no PDF or submission pack.

| ID | Short title | Versions (dirs) | Current | Public status | Pages | Evidence profile (short) | Recommendation [J] |
|---|---|---|---|---|---|---|---|
| I | Polynomial images of Stoneham numbers | `01-…`(v1.1), `-v2`, `-v3` | v3.0 | POSTED (alphaXiv v1=2.0, v2=3.0); v2.0 TAGGED; v3 untagged | 18 / 19 | Strong Lean core + paper proofs + finite certificates for parameter 2 | Keep; tag v3; add to manifest |
| II | Localized logarithms / polylogs | `02-…`(1.1), `-v2` | v2.0 | TAGGED, not posted | 18 | Heavy Lean (19 KV mentions) | Candidate to post next (cheap); needs human gate |
| III | Signed resonance | `03-…`(1.1), `-v1.2` | v1.2 | TAGGED, not posted | 12 | Lean + paper; mathematics unchanged since v1.1 | Keep; post if desired |
| IV | Arithmetic certificates & limitations | `04-…`(1.1), `-v2` | v2.0 | TAGGED, not posted | 17 | Lean + paper | Keep; scope is stable but Phases 33+ add material |
| V | Classical denominators | `05-…`(1.1), `-v2` | v2.0 | TAGGED, not posted | 29 | Mostly paper proof + external inputs | Needs refresh before posting (stale scope) |
| VI | Disjunctive nonnormal multiplicative Lambert | `06-…` | v1.0 | POSTED (2611, 26 Nov) | 21 | Written analytic proofs + Lean finite inequalities | Keep; follow-up as new paper (K) |
| VII | Synthetic expansions & prescribed discrepancy | `07-…`, `07-…-v2` | v1.0 posted; v2.0 held | v1.0 POSTED; v2.0 held (Gate G3) | 25 / 49 | v2: mostly paper proofs, conditional pieces | Decide: post v2 (needs human read) or split |
| VIII | Stoneham product orbits | `08-…` | v1.0 | TAGGED, not posted | 18 | Mixed | Keep; post candidate |
| IX | Erdős–Borwein finite-statistic note | `09-…`, `09-…-v2` | v1.0 tagged; v2.0 draft | v1.0 TAGGED; v2 DRAFT (no PDF) | 19 / ~507 tex lines | v2 depends on Ringer (unrefereed) | Finish v2 only after deciding Ringer policy |
| X | Arithmetic of extreme discrepancy | `10-…` | v1.0 | POSTED (2611, 26 Nov) | 16 | Strong Lean + paper | Keep; no revision |
| XI | Generating-function digits (Euler, theta) | `11-…` | v1.0 | DRAFT, no PDF/metadata/submission | ~2661 tex lines | Mostly paper proofs; much external input | Audit/split (overlaps O, VI, 13) |
| XII | All-prime polynomial normality, exponents | `12-…` | v1.0 | DRAFT, no PDF | ~1034 tex lines | Paper + some Lean cores | Hold; consider merging with VII v2 §9 or XVI |
| XIII | Kernel tower & reciprocals | `13-…` | v1.0 | DRAFT, no PDF | ~937 tex lines | Mostly paper + finite certs | Coordinate with XV; audit |
| XIV | Dense digit-mass Lambert | `14-…`(v1.1), `-v2`, `14-subsequent-results` | v2.0 + 1-page note | DRAFT, no PDF; v2 Category 2 | ~1012 tex lines | 5 Lean modules (Phase 29) + paper | Fold in post-Ringer note; build PDF |
| XV | Reciprocal discrepancy spectra | `15-…` | v1.0 | DRAFT, no PDF; correction recorded | ~865 tex lines | Mostly paper proof | Apply recorded repair (Phase 29); v2 not created |
| XVI | Computable cap-two normality | `16-…`(v1.0), `-v2` | v2.0 | DRAFT, no PDF | ~1421 tex lines | Paper proofs + heavy external input (Baker–Banaji, Li) | Strong candidate; needs human priority search |
| MS | Many-source collisions (squarefree Lambert) | `many-source-lambert-collisions-v1` | v1.0 | DRAFT, no PDF | ~522 tex lines | Classical estimates + 1 kernel-verified finite inequality | Build PDF, specify constants, then decide (judged Category 4 in Phase 33) |
| A | Signed Lambert, digit asymmetry (Phase 43 "Paper D") | `candidate-a-…-v1`, `-v2`, `-v3` | v3.0 (no PDF) | CAND | 14 / 23 / (735 tex lines) | v3 Part I depends on Ringer | Keep v2 (PDF) as safe version; hold v3 on Ringer policy |
| H | Positive arithmetic partitions (Phase 43 "Paper B") | `candidate-h-…-v1`, `-v2` | v2.0 | CAND | 13 / 17 | Mostly paper + finite cert | Hold; second-model re-review missing |
| I′ | Q-series automata (Phase 43 "Paper A") | `candidate-i-…-v1`, `-v2` | v2.0 | CAND | 12 / 16 | Kernel finite laws + paper | Hold |
| J | Automatic/morphic discrepancies (Phase 43 "Paper C") | `candidate-j-…-v1` | v1.0 | CAND | 19 | Finite checks + paper | Hold |
| K | Multiplicative Lambert sequel (Phase 43 "Paper E") | `candidate-k-…-v1` | v1.0 | CAND | 21 | Rescoped to proved theorems | Hold; sequel to VI |
| L | Divisibility-chain Lambert / reciprocal Fermat | `candidate-l-reciprocal-fermat-v1`, `candidate-l-divisibility-chain-v2` | v2 | CAND | 10 / 17 | Finite replay + paper | Merge v1 into v2; top of review order |
| M | Polynomial-phase finite orders | `candidate-m-…-v1`, `-v2` | v2 | CAND | 14 / 17 | Paper + exact checks | Hold |
| N | Cross-radix Stoneham | `candidate-n-…-v1` | v1.0 | CAND | 13 | Partial Lean, rest paper | Hold |
| O | Euler cube exact coverage | `candidate-o-…-v1` | v1.0 | CAND (held pending human gates) | 18 | Strongest Lean profile of the candidates (kernel-verified coverage) | Good next posting after priority check |
| P | Binary ones of quadratic irrationals | `candidate-p-quadratic-binary-digits-v1`…`v7`, `candidate-p-quadratic-binary-ones-short-v1` | short v1.0 posted | POSTED (2612, 12 Dec); long P v7 unposted | 8 (short); 21–44 (long) | Kernel + paper; short exposition | Post revision (monic N^(1/4)/44) per Phase 65 plan |
| Q | Additive h-bases, Fourier/convolution | `candidate-q-additive-bases-v1`…`v4` | v4.0 | CAND, unregistered | 6–7 | Kernel 23/20; 435-leaf is finite certificate | Hold; promote stronger bound in a revision |
| R | Farey multipliers (Mahler–Berend–Boshernitzan) | `candidate-r-farey-multipliers-v1` | v1.0 | CAND, minimal pack (tex, pdf, bib only) | 10 | Lean kernel upper bound; lower construction paper | Needs metadata/ledger/verification; priority search |
| S | Radix discrepancy gap for π and log 2 | `candidate-s-…-v1` | v1.0 | POSTED (2612, 12 Dec) | 11 | Thm 1 kernel-verified; Thm 2 kernel + external (Yu/Krisman); Thm 4 paper | Keep; tag; reconcile public vs repo PDF |
| S1 | Normal subsums (log series) | no directory | PDF v1.4 | POSTED (2612) | not in repo | Per notes: kernel-verified selection + paper converse | Bring source into repo |
| S2 | Normal partitions (log series) | no directory | v1 | POSTED (2612) | not in repo | Kernel-verified union/thin theorems; probabilistic parts paper | Bring source into repo |
| S3 | Copeland–Erdős first-order discrepancy | no directory | PDF v1.1 | POSTED (2612) | not in repo | Paper proof + finite certificates | Bring source into repo |

(Page counts are from tracked PDFs. "tex lines" is a rough size proxy only; long lines make it unreliable. For example candidate-j has 420 lines but 19 pages.)

---

## 2. Per-paper detail

### 2.I Paper I, Polynomial Images of Stoneham Numbers
- **Dirs [F]:** `01-stoneham-polynomials` (v1.1, 11 pp, "Odd Prime-Power Parameter", archived, in tags v1.0.0 and v1.1.0); `01-stoneham-polynomials-v2` (v2.0, 18 pp, tag v2.0.0); `01-stoneham-polynomials-v3` (v3.0, 19 pp, 12 Dec, untagged). Current: v3.0.
- **Public [F]:** alphaXiv `2611.polynomial-images-of-stoneham-numbers`. Platform v1 = manuscript 2.0 (26 Nov 2026, web form, CC BY 4.0, public hash `51a6769c…`). Platform v2 = manuscript 3.0 (12 Dec 2026, `new_version_of`, public hash `ad8cf6c9…`).
- **Content [F]:** For coprime b and c > 2, every nonconstant rational polynomial in the Stoneham number is normal in base b, with joint uniformity of distinct positive powers (ST-11). v3 adds parameter-two (c = 2) finite certificates and infinite families (GF-241, GF-260, GF-276, GF-338, GF-388), listed in its `CHANGES.md`.
- **Registry IDs [F] (metadata.toml v3):** ST-01–05, ST-11–13, ST-17–20, ST-23–24, ST-28, ST-30–31, ST-33, GF-241, GF-260, GF-276, GF-338. (The `papers.toml` principal list is ST-11, ST-01, ST-02, ST-03.)
- **Evidence [F]:** The ST-11 core is kernel-verified (`PeriodicPolynomialNormal.lean`). Parameter-two families use finite certificates plus paper proofs. GF-260 uses Tao–Teräväinen (Algebra & Number Theory 13, 2019, Cor 1.8) as External input and is not kernel-checked. v3 `VERIFICATION.md` is short.
- **Freshness [F]:** The Phase 42 audit recommended a minor revision (cite Manai arXiv:2508.09319, label the degree-129 certificate, label GF-260 correctly). v3 carries out exactly that, and `CHANGES.md` says it compares Manai v4. Later phases added GF-276/338/388 to v3. Nothing contradicting v3 found in notes up to Phase 77.
- **Build [F]:** v3 has `independent_check.py`, `check.lean`, `PRIORITY_AND_READINESS.md`, `submission/`. It is absent from `manifest.toml`, `SHA256SUMS`, `RELEASES.md` and `papers.toml`.
- **Recommendation [J]:** Keep as is mathematically. Administrative fix: give v3 a tag and manifest entry. Priority check against Manai and Mira Cult remains a human gate.

### 2.II Paper II, Localized logarithms and polylogarithms
- **Dirs [F]:** `02-localized-normality` (v1.1, 11 pp, archived), `02-localized-normality-v2` (v2.0, 18 pp, tag v2.0.0). Current v2.0. Not posted ("second batch").
- **Content [F]:** On a finite prime support the unsigned polylogarithm expansion is normal if some support prime fails to divide the radix, and discrepancy → 1 otherwise. Includes the polynomial-weight classification (LS-01 to LS-03, MW-01).
- **Registry [F]:** LS-01–04, 08–10; MW-01–03, 07, 08, 10.
- **Evidence [F]:** The Roadmap (Phase 13) says joint uniformity across distinct orders was upgraded from a paper corollary to a kernel-verified theorem (`LocalizedJoint.lean`). v2 `VERIFICATION.md` lists 19 kernel-verified mentions, the heaviest Lean content of the tagged set.
- **Freshness [J]:** v2 was already revised after Phase 13 (roadmap priority 4). No later contradiction found. Not re-audited after Phase 18.
- **Recommendation [J]:** Ready to post as is, subject to the owner's human-review gate. It is a natural next posting because the work is done and the evidence is strong.

### 2.III Paper III, Signed resonance
- **Dirs [F]:** `03-signed-resonance` (v1.1, 12 pp), `03-signed-resonance-v1.2` (12 pp, named-author edition, tag v2.0.0). Current v1.2.
- **Content [F]:** Cyclotomic criterion for normality of finite combinations of Stoneham-type components; signed-shell discrepancy equals the upper density of zero-phase shells; attainable spectrum (CR-01, CR-03, DS-01 to DS-04).
- **Freshness [F]:** `papers/wave2-audits/paper-III-audit.md` (25 Nov 2026) found no errors and no new CR/DS theorems in Phases 13–18; v1.2 changes only the byline/packaging. Not re-audited after that.
- **Recommendation [J]:** Keep. Optional post; lowest-risk of the second batch.

### 2.IV Paper IV, Arithmetic certificates and limitations
- **Dirs [F]:** `04-arithmetic-certificates` (v1.1, 10 pp), `04-arithmetic-certificates-v2` (v2.0, 17 pp, tag v2.0.0). Not posted.
- **Content [F]:** Rational-orbit certificates (AC-01 to AC-03), obstruction taxonomy, kernel-verified halting reductions for normality (AC-10, AC-11 via `ComputableNormalityUndecidability.lean`).
- **Freshness [F]:** CANDIDATES.md ("Corrections and present scope") says the sufficient conditions retain their scope and that later "convergence framework" results (Phases 33+: backward decoding, forced words, joint constraints) are not in it. A "convergence and information manuscript outline" is proposed but no directory exists.
- **Recommendation [J]:** Keep v2 as is for the record. The new material is a separate paper, not a revision.

### 2.V Paper V, Denominator growth and rational shadowing
- **Dirs [F]:** `05-classical-denominators` (v1.1, 15 pp), `05-classical-denominators-v2` (v2.0, 29 pp, tag v2.0.0). Not posted.
- **Content [F]:** Reduced-denominator rate 1/2 for ln 2, balanced-completeness 5/12 floor, window–denominator barrier. No normality claim.
- **Evidence [F]:** v2 `VERIFICATION.md` shows 4 kernel-verified vs 24 paper-proof and 9 external-input mentions, i.e. the weakest Lean profile of the tagged set.
- **Freshness [F/J]:** CANDIDATES.md says Phase 33 added actual arithmetic restrictions for ln 2, e, quadratic frontiers and finite π certificates, and that "recent irrationality-exponent preprints" (Yu, Krisman) may interact with it. I recommend a revision or a replacement paper after these are settled. This is [J]; the notes record the interaction as an open question, not a contradiction.
- **Recommendation [J]:** Do not post as is without a scope refresh. It is the most likely tagged paper to be overtaken.

### 2.VI Paper VI, Disjunctive but nonnormal multiplicative Lambert series
- **Dir [F]:** `06-multiplicative-lambert` (v1.0, 21 pp, tag v2.0.0). Sole version.
- **Public [F]:** alphaXiv `2611.disjunctive-nonnormal-multiplicative-lambert-series`, 26 Nov 2026, web form. Hash `69f91163…` = repo PDF.
- **Content [F]:** For multiplicative c with prime-support density δ ∈ (0,1), the binary Lambert series L is disjunctive, has one-frequency 0, and 1 − D_N is of exact order (log log N)/(log N)^(1−δ) (e.g. χ₄). Registry CC-48, CC-46, SY-24.
- **Evidence [F]:** Analytic estimates are written proofs using Shiu, Selberg sieve, Perelli–Pintz–Salerno. Finite discrepancy inequalities are Lean-checked. Hamieh–Murty transcendence is External input.
- **Freshness [F]:** Phase 42 audit: "No erratum; new sequel paper preferable to a revision", citing exact constants (GF-05, GF-12), windows (GF-48, GF-56) and odd-order characters (GF-22). That sequel exists as `candidate-k-…-v1` (see K). Ringer's later work concerns E(2) and its relatives, not this paper's theorem.
- **Recommendation [J]:** Keep as posted. Decide K as the follow-up.

### 2.VII Paper VII, Synthetic arithmetic expansions and prescribed discrepancy
- **Dirs [F]:** `07-synthetic-expansions` (v1.0, 25 pp, tag v2.0.0), `07-synthetic-expansions-v2` (v2.0, 49 pp, first committed 26 Nov, last 12 Dec).
- **Public [F]:** alphaXiv `2611.synthetic-arithmetic-expansions-prescribed-discrepancy`, v1.0 live (26 Nov). README: v2.0 "held for human review (Gate G3)".
- **Content [F]:** Valuation-weighted sparse series with an all-prefix normality switch, prescribed limiting discrepancy, sharp translation identity (SY-01/02/03, OP-14). v2 adds a rate theorem for polynomial images, boundary d = r analysis and irrationality of C(b,p,s,2)² using DEKKM Theorem 1 (External input). Registry IDs in v2: SY-01/02/03/06/07/11/13/16/19, OP-08/09/14, GF-11/14/24/25/33.
- **Evidence [F]:** v2 `VERIFICATION.md`: 6 KV, 17 Lean-supported, 43 paper proof, 7 conditional, 3 open mentions. The switch and finite cores are Lean-checked, the new §7–9 results are written proofs "no human specialist has yet read".
- **Freshness [F]:** Phase 42 audit: principal theorem stands; the Phase 21 freezing erratum does not apply to archived `lem:freeze`; revision warranted. v2 is that revision. The all-prime/irrationality-exponent material was moved to XII.
- **Recommendation [J]:** v2 is long (49 pp) and mixes a core result with boundary material. Consider splitting §9 into its own paper, or merging §9 with XII, before posting. A `new_version_of` post of v2 needs the human gate that the repository already states.

### 2.VIII Paper VIII, Exceptional orbits and discrepancy of Stoneham products
- **Dir [F]:** `08-stoneham-product-orbits` (v1.0, 18 pp, tag v2.0.0). Not posted.
- **Content [F]:** Empirical-mixture discrepancy limit, 4/11 zero-slack equivalence, exceptional orbits for α(B,p)α(B,q) (ST-25 to ST-35; principal ST-32, ST-35, ST-29).
- **Freshness [F]:** `GF-241` and `GF-260` later sharpened D⁺(α(2,3)α(2,5);2) (to 4/11 + 285·10⁻³² and a cluster-set statement); these appear in Paper I v3 rather than in VIII. VIII is therefore not contradicted but is behind.
- **Recommendation [J]:** Keep; if posted, consider adding a pointer or a short v1.1 noting GF-260/GF-241.

### 2.IX Paper IX, Erdős–Borwein finite-statistic thresholds
- **Dirs [F]:** `09-erdos-borwein-note` (v1.0, 19 pp, tag v2.0.0, "second batch", not posted); `09-erdos-borwein-note-v2` (v2.0, tex only, 14 Dec, no PDF, unreleased).
- **Content [F]:** v1.0: the sharp 16-column threshold, certified bounds on the one-frequency, ruled-out trigonometric degrees; CC-49, CC-20/21/28/30/47. v2.0 adds CC-51 and rewrites around Ringer Theorem A (47 mentions of Ringer in its TeX/verification files).
- **Freshness [F]:** `papers/README.md` records that v1.0 predates Ringer and "leaves open the binary one-frequency question that this preprint answers; its finite-information thresholds and countermodels are separate results". Not contradicted. Ringer's interval [0.49245421, 0.49245709] lies inside the earlier model interval [0.492450290, 0.492460864] (notes/phase69/README.md).
- **Recommendation [J]:** Keep v1.0 as is. Do not finalize v2 until the Ringer policy is set (post with an explicit unrefereed-input label, or wait).

### 2.X Paper X, The arithmetic of extreme discrepancy
- **Dir [F]:** `10-discrepancy-arithmetic` (v1.0, 16 pp, tag v2.0.0).
- **Public [F]:** alphaXiv `2611.arithmetic-of-extreme-discrepancy`, 26 Nov 2026. Hash `79c045a4…` = repo PDF.
- **Content [F]:** Sharp translation identity, addition spectrum, discrepancy pseudometrics, rational operations (SY-04, SY-12, OP-01/02/03/05/06/07/12).
- **Evidence [F]:** Strong Lean (14 KV, 15 Lean-supported mentions in `VERIFICATION.md`), 2 external inputs.
- **Freshness [F]:** Phase 42 audit: "No revision needed for correctness; no withdrawal." Follow-ups (GF-198, GF-200, GF-218, GF-08) belong in a new paper.
- **Recommendation [J]:** Keep.

### 2.XI–XIII Candidate papers XI, XII, XIII (Phase 22–23 drafts)
All three have only `paper.tex`, `references.bib`, `LEDGER.md`, `VERIFICATION.md`; no `metadata.toml`, no PDF, no `submission/`, and no `papers.toml` entry. [F] All three are in the `research-phase33` tag.
- **XI** `11-generating-functions-digits`, "Digit Distribution of Arithmetic Generating Functions: Euler Products, Theta Values and Sparse Coefficient Transfer". Coefficient-to-discrepancy transfer; E_b exact digits, 1 − D_N(E_b;b) = √(2/3)(log_b N)/√N + O(N^(−1/2)), E_b³ disjunctive. Registry GF-01 to 06, 12, 13, 19 to 21. Phase 29 matrix: "Needs targeted audit/revision" and "coordinate boundary with Papers VI and XIX". Its own TODO list says to recompile and add the submission pack. Evidence: 20 KV, 35 Lean-supported, 83 paper-proof mentions, 10 external inputs.
- **XII** `12-all-prime-normality-exponents`, "All-Prime Polynomial Normality and Optimal Irrationality Exponents". Explicit all-prime series whose nonconstant rational polynomial images are normal, Liouville examples, exponent two. GF-10, 15, 25, 33, 39. Phase 29: "Hold… Evaluate consolidation with Paper XVI". Evidence: mostly paper proofs (33), 2 KV. The Manai comparison for VII v2 lives here.
- **XIII** `13-reciprocals-and-kernel-tower`, "The Radix-Power Discrepancy Kernel Tower and Reciprocals of Extreme-Discrepancy Numbers". K_b = F_b + M_b, K_{b^k}/K_b ≅ Z/((b^k−1)/(b−1))Z, finite-order normality across the tower. GF-08, 16, 23, 26, 29, 34. Phase 29: "Needs targeted audit/revision"; coordinate with XV.
- **Freshness [F]:** No later note records a contradiction. Phase 29 said that "Phase 29 performed no fresh independent mathematical review of these four manuscripts".
- **Recommendation [J]:** Hold. These are the weakest-packaged of the manuscripts (no PDF, no metadata) and overlap the posted/candidate Lambert and kernel material. Prefer an audit that decides, per paper, between promote, merge or retire.

### 2.XIV Paper XIV, Dense digit-mass Lambert
- **Dirs [F]:** `14-dense-digit-mass-lambert` (v1.1, 28 Nov, no PDF tracked), `14-dense-digit-mass-lambert-v2` (v2.0, 30 Nov, `metadata.toml`, no PDF), `14-subsequent-results` (14 Dec, a one-page note, `metadata.toml` id `XIV-update`, no PDF; registry CC-51, CC-52).
- **Content [F]:** For E(2^k) with k ≥ 3, limsup of the binary one-frequency ≤ 29/(20k) < ½, D⁻ ≥ ½ − 29/(20k), simple nonnormality in every base 2^j, and the signed E₊ analogue via NAF transfer; marked incidence proofs credit Mira Cult for the ordinary E(2) fixed-word theorem (CANDIDATES.md Phase 33). Registry IDs include GF-36, 40, 44, 106, 113, 114, 118, 119, 127, 128.
- **Evidence [F]:** Phase 29 matrix: 5 Lean modules (7,900+ lines) replayed with `leanchecker`; the zero-input core is independent of preprints, with Tao–Teräväinen arXiv:2512.01739v2 "strictly quarantined to §9/Appendix". The `14-subsequent-results` note is "paper deductions with external input", resting on Ringer's release.
- **Freshness [F]:** The Papers README says XIV "likewise predate[s]" Ringer, and the `14-subsequent-results` note reconciles the carry-threshold excess (binary zero frequency minus ½ at stretch two, enclosed in [0.095445081682, 0.095446912457]). It states "leaves the released mass identity… unchanged". Candidate A v3 (below) overlaps this.
- **Phase 33 category [F]:** "Category 2, ready for targeted specialist review."
- **Recommendation [J]:** Typeset v2 (no PDF exists), decide whether the 1-page note is appended as a section or stays separate, and settle overlap with A v3 and many-source before any posting.

### 2.XV Paper XV, Reciprocal discrepancy spectra
- **Dir [F]:** `15-reciprocal-discrepancy-spectra` (v1.0, 28 Nov, no PDF). No v2 directory exists although Phase 29 recommended one.
- **Content [F]:** A_conv(b) = [0,1] for every b ≥ 2: for each α there is x ∈ M_b ⊂ K_b whose reciprocal has limiting orbit measure αδ₀ + (1−α)λ.
- **Recorded correction [F]:** CANDIDATES.md ("Corrections and present scope", Paper XV v1.0) gives an exact repair of the endpoint α = 1 construction in Theorems 2.3 and 3.2: initial pair u₀ = v₀ = 1 and ℓ₀ = 2, three length conditions, positive stage index, and a computability remark (per computable α on [0,1], uniform on (0,1)). The Phase 29 audit (`notes/phase29/paper15-audit.md`) is the cited source. Phase 29 also identified a missing condition near `Thm 3.2` L359 and a j = 0 index slip. **This correction is not applied in the `15-…` source** (no v2 directory). That is an open erratum-in-waiting for an unreleased draft, not for a posted paper.
- **Evidence [F]:** 1 KV (Toeplitz determinants), 22 paper proof, 11 finite certificate, 11 external-input mentions.
- **Recommendation [J]:** Create v2 with the recorded repair and move the P_b material per Phase 29, or retire into XIII.

### 2.XVI Paper XVI, Computable badly-approximable normal numbers at cap two
- **Dirs [F]:** `16-computable-badly-approx-normality` (v1.0, 28 Nov, "Polynomial Absolute Normality" at caps M = 100, 14, 8), `16-computable-badly-approx-normality-v2` (v2.0, 30 Nov, retitled around cap two; no PDF; `CHANGES.md`).
- **Content [F]:** A computable real closed field tower of infinite transcendence degree whose transcendental elements are normal in every integer base; joint rectangle discrepancy o(N^(−1/2)(log 2N)^(d+3/2+ε)); sharp Lagrange constants. Registry GF-46, 54, 94, 101, 102, 126.
- **Evidence [F]:** v2 `VERIFICATION.md`: "No result in this manuscript is kernel-verified as a whole", only finite fair-capital arithmetic and the Weyl-transfer step. 44 paper proof, 17 external input, 10 finite certificate mentions. External inputs: Baker–Banaji (2025) Fourier decay, Li (2022) oscillatory integrals (non-effective exponents).
- **Freshness [F]:** Later candidates strengthen it without a new directory: GF-179 (all-length moving-window rate, "Candidate C"), GF-212, GF-226, GF-242 (individual-window lower bounds to M ≤ T/4), GF-262 (unpaired bounded continued fractions). CANDIDATES.md says Candidate C is the "natural Paper XVI v3 upgrade" and must cite Manai arXiv:2508.09319. No v3 directory exists.
- **Priority [F]:** CANDIDATES.md GF-101 audit: scalar cap-two normality is classical at the existence level (Queffélec–Ramaré) and deducible effectively from Baker–Banaji; the uniform relative selection and the field tower "appear new"; verdict provisional, gated on a human MathSciNet/zbMATH search.
- **Recommendation [J]:** High value. Needs a v3 that absorbs GF-179/242/262, a built PDF, and the human priority search.

### 2.MS Many-source collisions in squarefree Lambert series
- **Dir [F]:** `many-source-lambert-collisions-v1` (30 Nov, tex only, no PDF). Registry GF-116, GF-117.
- **Content [F]:** For fixed k, m, every sufficiently long interval contains ≥ c_{k,m}x disjoint m-groups on which ks − ω(s) is constant; consequence: a fixed all-prefix binary deficit for E*(4) and a ternary digit-mean deficit.
- **Evidence [F]:** Classical prime estimates plus one kernel-verified finite carry inequality (1 KV mention). The "earlier exact dyadic asymptotic has a separate unrefereed input".
- **Rating [F]:** Phase 33 "Category 4, merits immediate release consideration… strongest candidate for the owner's near-term preprint decision". Phase 45 reassessment: "no `paper.pdf` is committed, so that judgment is not about a currently built document and its deficit constants are unspecified".
- **Recommendation [J]:** Build the PDF on Hail, specify the constants, and decide it against XIV (companion).

### 2.A Candidate A, Signed Lambert series (named "Paper D" in the Phase 43 batch)
- **Dirs [F]:** `candidate-a-signed-lambert-v1` (14 pp, 2 Dec), `-v2` (23 pp, 3 Dec), `-v3` (14 Dec, tex only, 735 lines, no PDF; its `CHANGES.md` says v1 and v2 remain unchanged).
- **Content [F]:** v1/v2: iterated one-third law, unconditional binary simple nonnormality of E₊(2^k) for k ≥ 16 and E₊*(2^k) for k ≥ 15, every base 2^ℓ for E₊(8) with ℓ ≥ 4 (GF-176, 188, 191, 209, 224, 231, 252, 274; BA-108, 117, 118). v3 Part I (new, after Ringer): all five families E, E_odd, E₊, E*, E₊* have a binary word law with zero-frequency > ½ for every k, so none is simply normal in any base 2^ℓ; B = 2 intervals tabulated. Registry for v3: CC-51 to CC-54.
- **Dependency [F]:** v3 Part I "depends on the arithmetic transfer in Ringer, Hexagon 2612.01141v1 (Theorem 3.6)". Part II is v2's signed-weight method, independent of Ringer, with corrected scope statements.
- **Review [F]:** Phase 43/44 chain: R6 "Sound with repairs" for v2; P1 re-review "Revise before release" (Phase 44) followed by repairs in `6219ed4`; those repairs were not re-reviewed by a second model (CANDIDATES.md). v3 has an "internal review and response" in its `VERIFICATION.md`.
- **Freshness [F]:** v3 is the response to later work; v1 and v2 are superseded in scope by it.
- **Recommendation [J]:** Do not post v2 (its open fixed-k cases are decided by Ringer's route). Post v3 only with its Ringer dependency stated prominently, or split Part I from Part II so Part II stands alone.

### 2.H / I′ / J / K Phase 43 packages (letters collide with Phase 37 letters, see §3)
- **H, `candidate-h-positive-partitions-v1` (13 pp), `-v2` (17 pp), "Near-linear positive dyadic partitions…" → "Polylogarithmic completion bounds for positive arithmetic partitions" (Phase 43 "Paper B"):** Category 2 for the elementary part; v2 repaired by making the bank elementary (GF-282); "new text unread by any reviewer"; Phase 44 re-review "Sound with minor repairs"; last in primary batch. Registry GF-232, 245–248, 269.
- **I′, `candidate-i-qseries-automata-v1` (12 pp), `-v2` (16 pp), "Exact algebraic digit frequencies and finite orders of normality in quadratic-exponent q-series" (Phase 43 "Paper A"):** sharp denominator bound b^k ≤ d+1; exact finite orders of normality; GF-254–257, 272. Category 2 ready; Category 3 gated on human reading of §§2–5.
- **J, `candidate-j-automatic-discrepancies-v1` (19 pp), "Exact discrepancies of automatic and morphic constants" (Phase 43 "Paper C"):** GF-279, 280, 32; paperfolding and Rudin–Shapiro; strong dimension 0 proofs repaired in `6219ed4`.
- **K, `candidate-k-multiplicative-lambert-sequel-v1` (21 pp), "Exact discrepancy laws and radix dependence in multiplicative Lambert series" (Phase 43 "Paper E"):** sequel to VI; GF-05, 06, 12, 21, 22, 48, 56; "not ready as a primary-batch paper"; R5 "Revise before release" repaired by rescoping.
- **Freshness [F]:** None contradicted. Phase 45 states that none of the Phase 44/45 repairs has had a second-model re-review.
- **Recommendation [J]:** Hold all four pending a human reader. Of these, J and I′ have the cleanest self-contained scope. K should be revisited after deciding whether to post it as VI's follow-up.

### 2.L Candidate L, Reciprocal Fermat constant → divisibility chains
- **Dirs [F]:** `candidate-l-reciprocal-fermat-v1` (10 pp, 3 Dec; GF-297/298; binary ones frequency 0.5370107464… of R₂,₂ and 0.4629892535… of F = 1 − R₂,₂), `candidate-l-divisibility-chain-v2` (17 pp, 4 Dec; GF-297/298/342/343).
- **Relation [F]:** v2 states it extends v1 ("unchanged") to every divisibility chain, with simple nonnormality of every chain in its defining base. v1 has an open "short separate paper vs merge with Paper C" decision (G4).
- **Priority [F]:** Sude's v1.0.0 (8 Sep 2026) already contains the dyadic reflected prefix and qualitative geometric statements; no priority claimed for those.
- **Review order [F]:** Phase 45/46 order: "L v2, Paper A, Paper C, Paper D, M v2, N, Paper B (elementary part), the many-source package, Paper E". This is a review order, not a submission order.
- **Recommendation [J]:** v2 supersedes v1; v1 is archivable. L v2 is the front of the repository's own queue.

### 2.M Candidate M, Polynomial-phase finite orders of normality
- **Dirs [F]:** `-v1` (14 pp), `-v2` (17 pp; adds Theorem H, degree ps with s+1 | p−1, GF-380). v1 unchanged.
- **Priority [F]:** polynomial-phase existence/non-disjunctivity is bracket-word prior art (Adamczewski–Konieczny 2023, Bergelson–Leibman 2007). Theorem H not found in the literature consulted (not exhaustive).
- **Evidence [F]:** Exact check scripts (83,886 assertions + 1.6M certified digits, a finite measurement). Paper proofs for limit statements. Lean support is finite.
- **Recommendation [J]:** v2 supersedes v1. Human MathSciNet/zbMATH search outstanding.

### 2.N Candidate N, Cross-radix Stoneham
- **Dir [F]:** `candidate-n-cross-radix-stoneham-v1` (13 pp). GF-364, 365. Positive word frequencies and D⁺ < 1 for α_{b,c} in radix b^p·r (e.g. α_{2,3} in radix 5·2^p, α_{3,5} in radix 6). Explicitly **not** a normality proof in those radices.
- **Evidence [F]:** Partial Lean (`CrossRadixStoneham.lean`): discrepancy-interval frequencies and the T ≤ P incomplete exponential-sum bound are kernel-verified; the all-prefix rate, window estimate and ternary stitching are paper proofs (the Subspace Theorem is External input). 0 KV mentions in its own `VERIFICATION.md`.
- **Overlap [J]:** with Paper I v3 and VIII (Stoneham cluster).
- **Recommendation [J]:** Hold. R7 repair of 4 Dec was applied. Human check of the Bailey–Borwein comparison needed.

### 2.O Candidate O, Euler cube exact coverage
- **Dir [F]:** `candidate-o-euler-cube-coverage-v1` (18 pp, 5 to 12 Dec, "HELD PENDING HUMAN GATES"). GF-442, 450 (cites GF-04, 16, 20, 443).
- **Content [F]:** For X = (∏(1 − 2^−n))³ and every L ≥ 5 the least prefix covering all binary words of length L has exactly N_min(L) = T_{2^L−10} − 2 digits, except an exceptional set of lengths of densities 1/8 and 1/5. Example L = 8: 28,439.
- **Evidence [F]:** The best Lean profile among candidates: `JacobiTripleProduct.eulerCube2_product_coverage_exact` and `EulerCubeCoverage.eulerCube2_coverage_exact` are kernel-verified at commit `3a5340b…`. Uniqueness of the last word is a Lean-supported paper proof. 933,320 finite checks. R-E review: 0 Critical, 4 Major, all repaired.
- **Overlap [F]:** with XI (Euler product digits) and Candidate G split notes.
- **Recommendation [J]:** Most "postable" of the Lean-backed candidates once the human priority search is done.

### 2.P Candidate P, Quadratic binary digit counts
- **Dirs [F]:** `candidate-p-quadratic-binary-digits-v1` … `-v7` (7 directories, 21 / 22 / 23 / 26 / 33 / 41 / 44 pp, 5 to 11 Dec), `candidate-p-quadratic-binary-ones-short-v1` (8 pp, 12 Dec).
- **Public [F]:** alphaXiv `2612.quadratic-binary-ones`, v1, 12 Dec 2026, CC BY 4.0, public hash `c05f3fc5…` = repo PDF. This is the **short** edition only. It "does not supersede" v7 or report another discovery. Registry GF-512, GF-513.
- **Content [F]:** Theorem A: ones in the first N fractional binary digits of a root of an irreducible monic quadratic exceed √(23N/10) eventually. Theorem B: exceed √(8N/π) + N^(1/10)/480 infinitely often. No positive density claim.
- **Freshness [F], this is the clearest stale case:** Later registry results strengthen the posted Theorem B. GF-542/GF-548 (Phases 63–64, kernel-verified) give √(8N/π) + N^(1/4)/44 infinitely often uniformly for every irreducible monic quadratic and the conjugate orientation; README line 52 already cites both. `notes/phase65/paper-p-revision-plan.md` is an internal plan to post the revision on the same record "if the owner authorizes". The Phase 65/66 notes also state: "In a future revision only, replace the old 411-leaf radicand by 12(585561/500000) = 1756683/125000… The archive remains unchanged." Phase 65 (`r1-h-higher-degree-review-opus.md`) confirms an arithmetic slip at **line 299 of long P v7** (false equality 12·585561/500000 = 351321/25000; correct value 1756683/125000). The slip is in the **unposted** v7, not in the posted short paper. The posted paper's statements are weaker than, not inconsistent with, later results.
- **Evidence [F]:** Short v1: 8 KV, 4 Lean-supported, 7 paper proof, 2 finite-certificate mentions. The 24-row Fourier certificate is printed and replayed by `independent_check.py`. Global priority "Open" (MathSciNet/zbMATH forward citations not searched).
- **Recommendation [J]:** Post the revision on the existing record as planned (short edition, monic N^(1/4)/44, conjugate remark). Archive v1–v6 (see §4); keep v7 as the long source until a v8 or a long paper is decided.

### 2.Q Candidate Q, Additive bases (finite 2-basis, convolution constants)
- **Dirs [F]:** `-v1`…`-v4` (6 to 7 pp each, 6 to 7 Dec). No `VERIFICATION.md`, `LEDGER.md`, `metadata.toml` or `submission/`. "Unregistered; zero external submissions."
- **Content [F]:** v4 abstract: every integer 0..n a sum of two elements of a k-element set implies n+1 < (10/23)(k²+4k); coefficient < 0.435; the separate 435-leaf certificate gives 250000/585561 ≈ 0.4269.
- **Evidence [F]:** The 23/20 exclusion is kernel-verified (`Phase56Quadratic2320.lean`); the 435-leaf bounds and degree 11/12 moment results are paper proof with finite certificate.
- **Freshness [F]:** Phase 65 plan notes that v3/v4 summary locations quote the older 411-leaf ceiling and that the stronger bound (62500/1756683) should be promoted "in an independently authorized Q revision".
- **Priority [F]:** Yu (2009, 2015) unrestricted numerical derivation unverified; Sultan Alzahrani thesis derivation shown incomplete in v4; Faust–Tait v1 withdrawn.
- **Recommendation [J]:** v1–v3 are archivable. Q needs a packaged v5 (metadata, ledger, verification) before it is a paper. Specialist (additive bases) review is mandatory per its own readiness note.

### 2.R Candidate R, Farey multipliers
- **Dir [F]:** `candidate-r-farey-multipliers-v1` (10 pp, 8 Dec). Only `paper.tex`, `paper.pdf`, `references.bib`. "Unregistered internal working draft, zero external submissions."
- **Content [F]:** M_opt(b,L) ≤ b^{L+1} − b − 1 (Lean kernel theorem; answers a Berend–Boshernitzan question to the extent of the bound b^{L+1}+…), M_opt/b^{L+1} → 1 via a ping-pong Cantor construction; M_opt(2,6) = 89.
- **Review [F]:** Phase 57 recorded `R1-E1-FareyPaper-Grok` "Accept" with minors repaired and a 16-source priority ledger, priority "Open".
- **Recommendation [J]:** Has math value but no metadata/ledger/verification files; needs the standard pack before any decision.

### 2.S Candidate S, Radix discrepancy gap
- **Dir [F]:** `candidate-s-radix-discrepancy-gap-v1` (11 pp, 11 Dec). One version.
- **Public [F]:** alphaXiv `2612.radix-discrepancy-gap`, v1, 12 Dec 2026, platform licence "alphaXiv non-exclusive" (not CC BY, unlike I and P), public hash `5c12216b…`, repo hash `ca237839…`. Registry GF-495, GF-501, GF-524 (plus GF-530 to 535 in Phase 61).
- **Content [F]:** If for every finite prime set S and ε > 0 all large S-smooth denominators q satisfy |x − p/q| > q^(−1−ε), then N(1 − D_N(x;b))/(log N)² → ∞ in every base b. Applies to π and log 2 (and rational-affine images) using Yu and Krisman as external inputs; sharpness in bases 2 and 16; two-sided finite-prime Ridout sharpness in every power-of-two base (paper proof).
- **Review [F]:** Two independent cross-provider R3 referees (both "Accept / recommend release"), byte-identical rebuild. The bibliographic erratum for Bugeaud–Evertse (Acta Arith. 133 (2008), not 136 (2009)) was found in Phase 61 before posting and corrected.
- **Freshness [F]:** Phase 64–65 notes extend the input class (GF-555 "Paper S extension", conditional on a subspace input). Nothing contradicts it.
- **Recommendation [J]:** Keep. Record the differing public-vs-repo PDF byline discrepancy in a note or tag a release containing the exact posted PDF.

### 2.S1–S3 The three posted preprints with no repository source
- [F] Located only through `docs/phase77.md` (checked 16 Dec 2026), `docs/research-directions.md`, `notes/phase75/Results.md`, `notes/phase76/Results.md`, and the registry (CC.toml L1342 and results.md L8239 cite the Copeland–Erdős preprint as External input v1.1).
- **S1 Normal subsums:** selection of a subsum of 2/(m3^m) (positive odd m) at iterated-logarithm cost L(X); normal in every base divisible by 3; paper-proof converse. Lean `Phase75Normal.lean`, `Phase75Diagonal.lean`.
- **S2 Normal partitions:** one partition of the log 2 series for which every nonempty proper union is normal; second partition with every class thin; `Phase76Union.lean`, `Phase76Thin.lean`; repair `Phase77Repair.lean`; obstruction `Phase76Adversary.lean`.
- **S3 Copeland–Erdős:** first-order discrepancy profile of 0.235711131719…, with exact rational certificates (`notes/phase76/prime-first-order/`). Paper proof with classical external inputs, plus finite certificates.
- **Freshness [F]:** `notes/phase77/Results.md` repairs a thin-partition statement in the S2 line of work (§4 "Repairing a thin partition"; kernel-verified `Phase77Repair`). This Phase 77 repair strengthens the partitions result relative to what the Phase 76 note says was posted. Whether the posted S2 PDF carries the repaired statement or only the original cannot be told from the repository. [J] This is the most likely case of a posted statement needing an erratum or revised version, and the repository does not hold the posted file to check against.
- **Recommendation [J]:** Import the posted PDFs and TeX into the repo (with SHA-256 and an `alphaxiv-records.toml` entry), then check S2 against `Phase77Repair` and S1 against the later Phase 75 notes.

---

## 3. Duplication and overlap map [J unless cited]

| Theme | Papers | Overlap / relation |
|---|---|---|
| Lambert / Erdős–Borwein, binary digit laws | VI, IX (v1, v2), XIV (v1, v2, subsequent), MS, A (v1–v3), K, L (v1, v2), S1 not; Ringer (external) | A v3 Part I and `14-subsequent-results` both treat the carry/zero-frequency question at stretch two via Ringer (same CC-51/52). A v2/Part II and XIV both treat signed E₊(8) (XIV "identifies the signed E₊(8) extension"). MS and XIV are described as companions (MS "develops the many-source proof in full"). K is the sequel to VI; L v2 and K both build on chains/characters. IX v2 duplicates the Ringer-based introduction of A v3 and the XIV note. |
| Euler products and theta digit laws | XI, O, Candidate G (outline only, no directory), I′ | O proves exact coverage for E₂³ using GF-04/16/20, which XI also states (E₂³ disjunctive; E_b exact digits). XI should cite O or be trimmed. |
| Stoneham / sparse-denominator constructions | I (v2, v3), VIII, III, N, VII (v1, v2), XII, II | VII v2 §9 and XII are the same line (irrationality exponent, all-prime). VIII's mixed products reappear in I v3 (GF-260). N partly overlaps I v3 and VIII (Stoneham in other radices). The Manai comparison is in I v3 and in XII. |
| Discrepancy kernel K_b and reciprocals | X, XIII, XV, L | XIII and XV share reciprocal theory (Phase 29: "coordinate overlap… so each paper has distinct theorems"). X's pseudometric is distinct from the GF-198 d_b in the later work. |
| Computable normal numbers / selection | XVI, XII, S1, S2 | S1/S2 select subsums of the log 2 series to force normality; XVI constructs computable fields; XII constructs all-prime series. Different methods, same "construct normal numbers with prescribed properties" territory. |
| Quadratic irrationals and additive bases | P (v1–v7, short), Q (v1–v4), R | P short and Q share the 23/20 Fourier exclusion. P v7 ⊇ P short by design. Q v4's 435-leaf constant is used by P v7. R is separate (Farey multipliers). |
| Methods and limitations | IV, V, H, convergence outline (no dir) | The outlined "convergence and information" paper would overlap IV/V. |

**Letter collision hazard [F]:** There are two incompatible lettering schemes. Phase 37–42 "Candidates A–I" are directory letters (A = signed Lambert, H = positive partitions, I = q-series automata). The Phase 43 batch table renames them "Paper A–E" (A = `candidate-i-qseries-automata-v2`, B = `candidate-h-positive-partitions-v2`, C = `candidate-j-…`, D = `candidate-a-signed-lambert-v2`, E = `candidate-k-…`). In addition, Phase 76/77 documents and the README use "Paper P" and "Paper S" in the directory sense, and "Paper I" in the roman-numeral sense for Stoneham. Notes reading "Paper A" or "Paper D" can be misread. [J] A one-line crosswalk in `papers/README.md` would remove the ambiguity.

---

## 4. Version-directory sprawl assessment

[F] Counts: 57 paper directories. By family:

| Family | Dirs | Superseded dirs |
|---|---|---|
| Numbered I to X | 01×3, 02×2, 03×2, 04×2, 05×2, 06, 07×2, 08, 09×2, 10 = 21 | 01, 01-v2, 02, 03, 04, 05, 07, 09 = 8 |
| XI to XVI and notes | 11, 12, 13, 14×3, 15, 16×2 = 9 | 14 (v1.1), 16 (v1.0) = 2 |
| many-source | 1 | 0 |
| candidate A | 3 | v1, v2 = 2 |
| candidate H, I′ | 2 + 2 | v1, v1 = 2 |
| candidate J, K, N, O, R, S | 6 | 0 |
| candidate L, M | 2 + 2 | L-fermat-v1, M-v1 = 2 |
| candidate P | 7 long + 1 short | v1–v6 = 6 (v7 is the long source; short is posted) |
| candidate Q | 4 | v1–v3 = 3 |
| **Total** | **57** | **about 25** (8 + 2 + 2 + 2 + 2 + 6 + 3) |

Which can move to a tag without losing fidelity [J, based on recorded tag contents]:
- **Already preserved in tags [F]:** `git ls-tree` shows `manuscripts-v1.1.0` holds 01–05 (v1.1); `manuscripts-v2.0.0` holds 01–05 v1.1 and v2, 06, 07 (v1.0), 08, 09, 10 and the third-edition 03-v1.2; `research-phase33` holds every numbered directory 01 to 16 including `07-…-v2`, `14` (v1.1 and v2), `16` (v1.0 and v2) and `many-source-…-v1`. So the numbered superseded directories (8 + 2 above) already exist in at least one tag and could be removed from the working tree with no loss, provided `papers/manifest.toml` (its `[[paper]]` entries with `archived = true` and `[[history]]`), `README.md` tables, `RELEASES.md` and `check_release.py --verify-history` are updated to read them from the tag. [F] `check_release.py` is described as verifying earlier releases from tags; I did not run it.
- **Not in any tag [F]:** every `candidate-*` directory (created 2 to 12 Dec, after the last tag 30 Nov) and `01-stoneham-polynomials-v3`, `09-…-v2`, `14-subsequent-results`. Before any removal, a tag (for example a new `manuscripts-v2.1.0` for the posted three and a `research-phase77` for the rest) must contain them. Without that, archiving would be lossy.
- **Link-breakage risk [F]:** Many notes link to specific line anchors in `papers/candidate-p-…-v7/paper.tex#L…` and to `papers/candidate-a…`, `candidate-q-…-v3/v4`. `docs/results.md`, `registry` entries and `notes/phase65/*` use these. Moving directories breaks them unless replaced by tag permalinks. [J] This cost is real but mechanical.
- **Policy [F]:** `papers/WAVE2-CONTRACT.md` and the manifest state that archived directories are never edited. Removing them from the tree is not editing them, but it contradicts the current README rule ("directories … are never overwritten in place") only if read as "must stay in tree". The owner decides.
- **Reasonable target [J]:** keep one directory per live paper. About 25 of the 57 directories are superseded versions. Candidates for removal after tagging, in order of safety: P v1–v6 (6), Q v1–v3 (3), A v1–v2 (2), H-v1, I′-v1, L-fermat-v1, M-v1 (4), then the numbered v1.x/older dirs (10).
- **Size [F]:** `papers/` holds about 700 tracked files; the largest directories are `reviews/` (1.1 MB), `07-…-v2` (1.1 MB), P v7 (1.06 MB), v6 (1.0 MB), v5 (0.9 MB). The P series alone is about 5.6 MB across 7 long versions, which is the largest single block of redundancy.

---

## 5. Highest-value publication actions [J]

1. **Reconcile the public record with the repository (low cost, high credibility).** Import the posted PDFs/TeX of S1, S2, S3 into `papers/`, add them and their hashes to `alphaxiv-records.toml`, correct README "Six preprints" to nine, add I v3, P and S to `manifest.toml`, `SHA256SUMS`, `RELEASES.md` and a new tag, and refresh `docs/registry/papers.toml` (statuses `published` for I, VI, VII, X, P, S, S1–S3). Check S2 against `Phase77Repair` and decide whether a v2 of that preprint is needed. Record the S PDF hash discrepancy explicitly.
2. **Post the Paper P revision on the existing record** (`new_version_of`), as already planned in `notes/phase65/paper-p-revision-plan.md`: monic uniform N^(1/4)/44 (GF-548), conjugate remark, corrected 1756683/125000 radicand where used. This is the one posted paper whose headline bound has been materially improved by kernel-verified work since posting.
3. **Settle a single Ringer policy before finalizing any dependent paper.** The unrefereed preprint now underlies A v3 Part I, IX v2, the XIV note, and four registry results; the repository already marked the benchmark rows provisional (f3de0637). Either post A v3 with Part I labelled as dependent on an unrefereed external theorem, split Part I from Part II so Part II (Ringer-free) can go first, or wait. Merge `14-subsequent-results` and IX v2's Ringer-based material into A v3 rather than posting three overlapping documents.
4. **Choose the next 2 to 3 new postings from the strongest-evidence tier and finish their packs.** In order of evidence strength and completeness: Paper II v2 (already tagged, 18 pp, heavy Lean), Candidate O (kernel-verified exact coverage, 933k finite checks), and L v2 (head of the repository's own review order; absorb L v1). Build the missing PDFs for XVI v2 and many-source (both highly rated but unbuilt) and run the stated human MathSciNet/zbMATH priority search; those two are the highest-ceiling items but need the most work.
5. **Reduce directory sprawl in two steps.** First create a tag that contains every untagged candidate and v3 directory. Then move the roughly 25 superseded directories to tag permalinks, updating README/manifest/notes links, and add a crosswalk table between the directory letters and the Phase 43 "Paper A–E" letters. Concurrently apply the recorded Paper XV repair as a v2 or retire XV into XIII, and split or merge VII v2 §9 with XII.

---

## 6. Open audit findings and gates recorded in the repository [F]

- No manuscript has had a human specialist read its proofs. Priority is "Open" or "provisional" everywhere (MathSciNet/zbMATH searches outstanding), including for the posted I, P, S.
- Phase 44/45 repairs to H, I′, J, A v2 and K have not had a second-model re-review (CANDIDATES.md).
- Candidate S owner decisions (RELEASE_DECISION.md) are shown as unchecked boxes, although the paper is posted; the status text there is stale relative to the posting.
- Candidate O: held pending human gates and the priority check.
- Candidate P short: global priority open; specialist review of interval-to-Fourier passage, projection signs and saturation contradiction requested.
- Candidate Q v4: mandatory additive-basis specialist review; Yu (2015) numeric derivation unchecked.
- Paper VII v2: Gate G3 (human read of §§7.5–7.9, primary-source checks).
- `papers/RELEASES.md` and `SHA256SUMS` stop at the 15 PDFs of the v2.0.0 release; there is no checksum record for any later PDF.
