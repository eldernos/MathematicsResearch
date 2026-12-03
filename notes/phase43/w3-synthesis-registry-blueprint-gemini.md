# Phase 43 Wave III · Comprehensive synthesis, benchmark audit and tomllib-validated draft registry blueprint

Assignment `W3-Synthesis-Registry-Blueprint-Gemini` · base `ce70881` on branch `t3/phase43-w3-synthesis-registry-blueprint` · 3 December 2026.

**Authorship.** The assignment was issued to Gemini 4 Neon (coordinator model of Phase 43). The first run stopped on transient HTTP 503 capacity errors; this note was completed by **Claude Sonnet 5.5 (high effort)** after a provider failover, from the repository record and without any access to the lost context. All numbers below were recomputed from the repository at `ce70881`.

**Epistemic status.** Cross-provider AI review is not independent human peer review. Every `Sound`, `Sound with repairs` and `Revise before release` verdict cited here is one model auditing another model's text, with exact finite replays. No human mathematician has read any Phase 43 proof. This note is a planning and drafting document: it edits no registry, atlas, benchmark, manuscript, workflow or script file, and it changes no evidence label or benchmark status. Wave IV applies the patches. Evidence labels keep the meaning of [`docs/research-objectives.md`](../../docs/research-objectives.md): **Kernel-verified**, **Lean-supported paper proof**, **Paper proof**, **Finite certificate**, **Conditional**, **External input**, **Open**.

**Parallel work not reflected here.** `R7-Lean-Engine-Sonnet` (review of `IntrinsicDiscovery.lean`, `Audit.lean` and the Wave II engine feedback) and `R8-W3Exploitation-Gemini` (review of `w3-cross-track-exploitation-sol.md`) were running while this note was written. Neither result existed in the repository. Every statement below that rests on the Lean module or on the W3 note is therefore labelled *not independently reviewed*, and Wave IV should re-read this note against R7 and R8 before applying §4.

## 0. Summary

| Item | Result |
| --- | --- |
| Phase 43 deliverables inventoried | 17 assignments (14 in the manifest, plus `W2-PubBatch`, `W2-Lean-Sol` and `W3-Exploitation-Sol`), the Lean module, 6 completed cross-provider reviews (R1 to R6) with R7 and R8 pending, 5 manuscript packages and Paper VII v2, 2 publication guides (§1) |
| Proposed registry range | **GF-282 to GF-299** (18 entries; 17 `paper`, 1 `computation`); all 67 authored theorems of `IntrinsicDiscovery.lean` assigned exactly once, 15 of the 18 entries carry Lean ingredients (§4.1) |
| Proposed barrier range | **BA-136 to BA-143** (8 records in four of the five atlas categories, none in `equivalence_reformulation`; ids sequential) (§4.3) |
| Phase 38 inventory | 461 → **479** results; graph 398 → **411** nodes and 504 → **516** edges (new edges `E-0505` to `E-0516`); manifest header counts given exactly (§4.3, §4.4) |
| Existing-entry precision updates | GF-269 (citation and elementary bank), GF-272 (merge convention, Serre and gap citations), GF-273 (0.994440814 replay), glossary, `pages.yml`, tools page, `site_pages.py` and `test_site.py` (§2) |
| **Benchmark audit verdict** | **No status changes.** 77 records examined; 12 receive registry links and Rule-5-clean metadata only; the roster `BC-01` to `BC-50` is untouched; no cohort count moves (§3) |
| Verification | tomllib parses, schema and portal checks, atlas and inventory validators and the 67/67 partition all pass on a clean export of `HEAD` with every block of this note applied (§5) |
| Not done | The Lean build and axiom audit were **not** re-run here (§1.2); R7 and R8 are pending; nothing in this note was committed outside this file |

### Headline mathematics, with scope

| Result | Label | Registry |
| --- | --- | --- |
| Exact pre-clearing numerator recurrences for the `ln 2` logarithm families, and a simultaneous common-translation masking obstruction; cutoffs of reduced depth below 22*n* − 22 have density below 10⁻⁶ | Paper proof (integer algebra: Lean ingredients) | GF-283, BA-136 |
| Classical Legendre approximants: post-clearing slack *W*<sub>post</sub> > 1.27 log₂ *q*<sub>*n*</sub> for `ln 2` (1.136 for `L(1, χ₋₃)`), linearly many distinct words, local statements only | Paper proof, Finite certificate | GF-284 |
| Growing normal heads of the logarithm rays, power-saving to *S* of order (log *N*)(log log *N*)²/log log log *N*, iterated stride-differencing ceiling | Paper proof, External input | GF-285, BA-137 |
| Countable four-ray collective-cancellation dichotomy (19ᵃ scalings fully normal, synchronized Mersenne scalings simply nonnormal) | Lean-supported paper proof (part), Paper proof | GF-286, BA-141 |
| Positive dyadic deadline *N*(log *N*)⁴(log log *N*)¹⁴/(log log log *N*)⁹ and necessary cap-*K* exponent *K*/(*K* − 1); 29-atom packet with drop 20 | Paper proof | GF-287, GF-288, BA-138 |
| Higher-degree multi-clock algebraic frequencies; undilated theta order 2 at *d* = 164365; Euler zero-row obstruction | Paper proof, Finite certificate | GF-289, GF-290, BA-139, BA-143 |
| Exact discrepancies of five automatic constants; fiber-holonomy scaling dichotomies; Kempner–Mahler, Stern and Gould laws | Paper proof, Finite certificate | GF-291, GF-292, GF-293 |
| *D*⁺(*E*∗(2); 2) ≤ 0.994137369; collision-entropy gap; octal packet saving seven | Paper proof, Finite certificate | GF-294, GF-295, BA-140 |
| Two-term gaps for powers of lacunary series; shell-sensitivity of the second-order term | Paper proof | GF-296, BA-142 |
| Increment-doubling words: simple nonnormality with frequency 0.53701…, disjunctivity, atomless orbit measure, uniform *d*-fold quotient tiling | Paper proof (quotient part from the unreviewed W3 note) | GF-297, GF-298 |
| Offline arithmetic research engine | Finite certificate only | GF-299 |

No result above proves normality or *D*⁺ < 1 for a benchmark constant. The mathematics establishes finite windows, head and deadline statements, exact laws for constructed expansions and barriers; every distributional status of `ln 2`, `L(1, χ₋₃)` and the other 50-roster constants remains **Open**.

## 1. Complete Phase 43 inventory and audit status

Baseline recorded in [`research-ledger.md`](research-ledger.md): 461 registered results (GF-01 to GF-281 in the GF family), 135 barriers (BA-01 to BA-135), 2,907 indexed public Lean theorems, 398 graph nodes, 504 edges, 32 synthesis actions, 50 `BC` and 27 `BF` benchmarks. Commits are on the Phase 43 line; "repair" is the commit that answered the review.

### 1.1 Research and engineering assignments

| Assignment | Deliverables · commit | Review and repair | Evidence classes and audit status | Registry coverage proposed |
| --- | --- | --- | --- | --- |
| `S0-Init-Coordinator` | [assignment manifest](assignment-manifest.toml), [research ledger](research-ledger.md), [opportunistic ledger](opportunistic-ledger.md) · `428e434` | none | Baseline verification of Phase 42 (`20df915`, `b25ee4f`). **Stale:** every assignment except `S0-Init` still reads `planned` in the manifest, and the ledger's progress log is empty (Wave IV item 12) | none |
| `S0-Audit-Banks-CM-Automata-Sol` | [audit](s0-audit-banks-automata-cm-sol.md), [verifier](../../scripts/phase43_audit_banks_automata_sol.py) · `c8d554b` | R1 (Gemini, `d0cc84b`): **Sound**, 0 critical, 0 moderate, 2 minor | GF-269 *Sound with repairs*, GF-272 *Sound with repairs*, GF-273 *Sound*. Paper proof, External input, Finite certificate, Conditional (CM digit implication), Open | GF-282; precision updates §2.1 to §2.3 |
| `W1-AC-IntrinsicTransfer-Sol` (Tracks A, C) | [note](w1-intrinsic-transfer-sol.md), [verifier](../../scripts/phase43_intrinsic_transfer_sol.py) · `2705fde`, repair `0194e42` | R3 (Sonnet, `b226a71`): **Sound with repairs**; the 12-node endpoint density statement was false as written (S-M1) and was repaired | Paper proof, Finite certificate, External input (PNT); four Lean integer-algebra ingredients. Repaired text **not re-reviewed** | GF-283, GF-284, BA-136 |
| `W1-B-RaysRemainders-Gemini` (Track B) | [note](w1-rays-remainders-gemini.md), [verifier](../../scripts/phase43_rays_remainders_gemini.py) · `15b4c6c`, repair `9c992cb` | R3: **Sound with repairs**; one **critical** finding (G-C1): the Mersenne synchronization congruence in B2.2(b) was wrong. The repair imposes *r*<sub>*k*</sub> ≡ *r*<sub>*i*</sub> (mod *M*<sub>*i*</sub>) for all *i* < *k*; its compatibility is the Lean theorem `mersenne_synchronization_compatible` | Lean-supported paper proof (B2.2(a)), Paper proof, Finite certificate. Repaired text **not re-reviewed** | GF-285, GF-286, BA-137, BA-141 |
| `W1-D-Partitions-Sol` (Track D) | [note](w1-partitions-sol.md), [verifier](../../scripts/phase43_partitions_sol.py) · `4ca96fe` | R2 (Gemini, `2f5c97e`): **Sound**, 0 critical, 0 moderate, 2 minor (D-m1, D-m2) | Paper proof, External input (PNT, Breuillard–Varjú via GF-269), Finite certificate | GF-287, GF-288, BA-138 |
| `W1-EF-AutomataDiscrepancy-Gemini` (Tracks E, F) | [note](w1-automata-discrepancy-gemini.md), [verifier](../../scripts/phase43_automata_discrepancy_gemini.py) · `251e15d`, repair `3e8fde5` | R4 (Sol, `3bde7c4`): **Blocked / Major gap** (critical: E1.2/E5 mixed-degree cancellation, E3.1 tower corollary, F2.1 holonomy closure, F4.1 base-6 two-clock counterexample). The repair claims to resolve all findings | Paper proof, Finite certificate (34,766 exact checks), External input. Repaired text **not re-reviewed** by a second model | GF-289 to GF-293, BA-139, BA-143 |
| `W1-GHJ-LambertFrontiers-Sol` (Tracks G, H, J) | [note](w1-lambert-frontiers-sol.md), [verifier](../../scripts/phase43_lambert_frontiers_sol.py) · `214ebf4` | R2: **Sound**, 0 critical, 0 moderate, 2 minor (GHJ-m1, GHJ-m2) | Paper proof, Finite certificate (directed rational recursions) | GF-294, GF-295, BA-140 |
| `W1-W1-Wildcard-Sol` | [note](w1-wildcard-sol.md), [verifier](../../scripts/phase43_wildcard_sol.py) · `57c4073` | R1 (Gemini, `d0cc84b`): **Sound**, 0 critical, 0 moderate, 2 minor | Paper proof, Finite certificate (36 certified upper gap bounds) | GF-296, BA-142 |
| `W1-W2-Wildcard-Sonnet` | [note](w1-wildcard-sonnet.md), [verifier](../../scripts/phase43_wildcard_sonnet.py) · `2dacc79`, repair `8574112` | R1: **Sound with repairs**, 0 critical, 2 moderate, 5 minor (carry-balance proof of *Dim*<sub>FS</sub> = 0 and the (2,2) run-boundary base case repaired). Repaired text **not re-reviewed** | Paper proof, Finite certificate, External input (BHV 2005) | GF-297, GF-298 (with W3) |
| `W1-T-Engine-Sol` (Track T) | [integration note](w1-engine-integration-sol.md), [engine guide](../../docs/engine/README.md) · `6e73342`, repair `e781b02`; Wave II feedback [note](w2-engine-feedback-sol.md) · `9167542` | R2: **Sound with repairs**, 0 critical, 2 moderate, 3 minor. R7 pending | **Finite certificate** only; 433 Hail tests at integration, 469 after Wave II (as recorded by the integration and feedback notes; not re-run here) | GF-299; tools-page diff §2.6 |
| `W1-U-Glossary-Sonnet` (Track U) | [glossary data](../../docs/data/glossary.toml), [audit receipt](w1-glossary-audit-sonnet.md) · `5c7ba2c`, repair `1e48fde` | R5 (Gemini, `f448468`): **Sound with repairs**, 0 critical, 3 moderate, 5 minor | Mechanical link, anchor and identifier checks; 75 entries; definitions are one model's reading | glossary sync §2.4, `pages.yml` §2.5 |
| Campaign IX, Paper A (`candidate-i-qseries-automata-v2`) | `fb6e64e`, repair `ea74ba4` | R5: **Sound with repairs**, 1 critical (Theorem E scope), 3 moderate, 5 minor. Repair **not re-reviewed** | Paper proof (GF-272 transfer), Conditional (CM) | none (manuscript; registry ids unchanged) |
| Campaign IX, Paper B (`candidate-h-positive-partitions-v2`) | `fb6e64e`, repair `ea74ba4` | R5: **Revise before release**, 2 critical, 1 moderate, 4 minor. The repair made the elementary bank PNT-free; **no reviewer has read the new text** | Paper proof, External input | none; draws on GF-269, GF-282, GF-287 |
| Campaign IX, Papers C and D (`candidate-j-automatic-discrepancies-v1`, `candidate-a-signed-lambert-v2`) | `2c2469f`, repair `b2d263f` | R6 (Gemini, `ad68ba9`): **Sound with repairs** both (0 critical, 1 moderate; 7 and 4 minor). Repairs **not re-reviewed** | Paper proof, Finite certificate (160,360 exact assertions for Paper C) | none; Paper C draws on GF-291 to GF-293 |
| Campaign IX, Paper E (`candidate-k-multiplicative-lambert-sequel-v1`), Paper VII v2 (`07-synthetic-expansions-v2`), §P2 note | `975830e`, `8906743`, `03a711d`; repair `c96b3ff` | R5: Paper E **Revise before release** (1 critical, 4 moderate, 3 minor), rescoped to proved theorems in `c96b3ff`; Paper VII v2 **Sound with repairs** (0/2/1) | Paper proof | none |
| `W2-PubBatch` | [publication batch](publication-batch.md), [main-release readiness](main-release-readiness.md) · `cb1e58e` | none | Planning documents. Nothing was merged, pushed, tagged, submitted or posted. Remote `main` is `8a24992`, not the local `944e0c4`; the branch has not been pushed or run through remote CI | none |
| `W2-Lean-Sol` | [`IntrinsicDiscovery.lean`](../../NormalityChecker/IntrinsicDiscovery.lean), [`Audit.lean`](../../Audit.lean) · `31a4f27` | R7 pending | See §1.2 | `lean` lists of GF-283 to GF-298 |
| `W3-Exploitation-Sol` | [note](w3-cross-track-exploitation-sol.md), [verifier](../../scripts/phase43_exploitation_sol.py) · `ce70881` | R8 pending | Paper proof, Finite certificate; **not independently reviewed** | GF-284, GF-287, GF-290, GF-292, GF-298 (remarks) |

Counts of review findings are those printed in each review's own summary table.

### 1.2 The Lean module

`NormalityChecker/IntrinsicDiscovery.lean` (1,282 lines, imported by `NormalityChecker.lean` line 188) is the only Lean change since the Phase 42 receipt `20df915`: `git diff --stat 20df915 HEAD -- NormalityChecker Audit.lean NormalityChecker.lean` shows exactly three files, +1,368 lines. `Audit.lean` prints axioms for **67 authored public theorems** (lines 4 to 71, headed *Phase 43 IntrinsicDiscovery theorems*) and **14 declarations generated by Lean** (equation lemmas, `brecOn`; lines 74 to 87), 81 `#print axioms` lines in all. The source contains exactly 67 `theorem` declarations and the authored audit list equals that set. A static scan finds no `sorry`, no `axiom`, no `native_decide` and no `admit`.

**This task did not run `lake build`, `lake env lean Audit.lean`, `leanchecker` or `readme_theorems.lean`.** The Hail checkout used for earlier phases is a stale Phase 23 tree (it has no `IntrinsicDiscovery.lean` and a different `Audit.lean`), and other Lean processes were running there. The word *Kernel-verified* in the drafts below therefore means "stated in the module and listed in `Audit.lean`, pending the Wave IV Hail gate". If the gate fails for any theorem, delete that name from its `lean` list and downgrade the corresponding sentence to Paper proof before applying §4. The portal accepts a `lean` entry only if the declaration is in `docs/data/declarations.json` or a module source; on the patched copy it emits exactly 67 warnings, one for each of these theorems, *found at … but not in the manifest*. The index refresh in Wave IV item 9 removes all 67.

### 1.3 Findings that bear on how strongly the drafts may be worded

1. **R4 found four critical errors in Tracks E and F.** The repair `3e8fde5` is large (642 insertions, 320 deletions) and no second model has read it. GF-289 to GF-293 therefore say *reviewed per R4 … repaired … not re-reviewed*.
2. **R3's critical finding on B2.2(b)** concerns the synchronization of the Mersenne scalings. GF-286 relies on the repaired system and on the Lean compatibility theorem; the Lean theorem has not been built here.
3. **Paper B was judged *Revise before release*** and its repair was not re-read. The registry entries GF-269 and GF-287 do not depend on Paper B, but they share its bank theorems.
4. **The W3 note is unreviewed.** It supplies the quotient-tiling theorem (GF-298), the cap-*K* exponent (GF-287, BA-138), the order-three exclusion (GF-290, BA-143), the Mephisto Waltz scaling at *b* ≡ ±1 (GF-292) and a transfer remark (GF-284). Each of those sentences says so in its `scope`.
5. **The coupling gap is open.** The Legendre windows (GF-284) and the growing heads (GF-285) bound words of an approximant or truncated head, not of `ln 2`. The obligation *H-OPEN-P43-LEGENDRE-COUPLING* records that the omitted-ray tail 2^(*v*−*m*)/*m* is too large at shifts comparable to *N*. The two graph edges leaving `K-LN2` are therefore `route_gap` with evidence level *Open*.
6. **Priority.** Several results (Thue–Morse-type constants, Kempner–Mahler laws, Euler zero-rows) may be known in other terms. All priority statements are provisional pending human literature review.
7. **The `0.994…` chain.** 0.994447110 (Phase 42, GF-273) → 0.994440814 (independent S0 replay of the same forward certificate, GF-282) → 0.994137369 (directed shorter-path discrepancy transfer, GF-294). The first two are the same theorem at different rounding; the third is a stronger Phase 43 theorem. No entry deletes an earlier value; GF-273 keeps its identity and gains a scope note.

## 2. Stage 0 audit and existing-entry precision updates

All edits are exact substring replacements inside one record, verified to be unique in that record on a clean export of `HEAD`. They are the block `precision-edits` in §2.7, applied in order by the harness of §5. They must follow the registry additions of §4, because the glossary and `related` fields cite GF-282 and GF-294.

| # | File · record | Change | Source |
| --- | --- | --- | --- |
| 2.1 | `docs/registry/GF.toml` · GF-269 | Primary citation corrected to Breuillard–Varjú, *Irreducibility of random polynomials of large degree*, Acta Math. 223 (2019), pp. 220–221 (the Bernoulli-convolution paper is different); scope states the scalar specialization, the PNT dependency of the original simultaneous proof and the elementary replacement (joint width ⌈*C*<sub>*S*,*A*</sub> *L*^(4*S*+3) *l*²⌉, scalar width *O*((log *p*)⁷(log log *p*)²), deadline *O*(*N*(log *N*)⁷(log log *N*)²)); proof, computation and `related` extended | S0-Audit §1, R1 |
| 2.2 | `docs/registry/GF.toml` · GF-272 | Serre §2.1 (weight one) and §2.2 (weight two) and Matomäki–Radziwiłł Corollary 1.2(ii) cited separately; scope records the head-state initialization convention, the merge at the greatest active offset, the single-hyperplane treatment of identically tied comparisons, the Conditional status of the Euler-fourth digit implication and the Open weighted sign for the square | S0-Audit §2 |
| 2.3 | `docs/registry/GF.toml` · GF-273 | Title and statement (1): 0.994447110 → 0.994440814 with the Phase 42 value, the directed frequency floor 0.387486349 and the sharpening to 0.994137369 (GF-294) stated; scope: Paper proof with Finite certificate constants; exact discrepancy and binary simple normality of *E*∗(2) remain Open. GF-273 does **not** gain a `supersedes` and GF-253 and GF-230 stay superseded | S0-Audit §3, R1 |
| 2.4 | `docs/data/glossary.toml` · `subset-sum-bank`, `boundary-flux-transport` | The R5 sync points (m1.5): elementary bank and its no-PNT status; 0.994440814 and 0.994137369; result lists extended with GF-282 and GF-294. Regenerate `docs/glossary.md` with `python3 scripts/site.py glossary-doc` | R5, glossary audit |
| 2.5 | `.github/workflows/pages.yml` | Add the missing `glossary-doc --check` step after the tools-page step (diff below) | glossary audit |
| 2.6 | `docs/data/tools.toml`, `scripts/site_pages.py`, `scripts/test_site.py` | Track T: new utility `arithmetic-research-engine` before the first route; `site_pages.py` accepts a `guide` field (three edits); **`scripts/test_site.py` asserts exactly 7 utilities and must become 8** (this fourth file is not mentioned in `w1-engine-integration-sol.md`; without it `test_site.py` fails with `8 != 7`). Regenerate `docs/tools.md` with `python3 scripts/site.py tools-doc` | W1-T note, found by the harness |

```diff
--- a/.github/workflows/pages.yml
+++ b/.github/workflows/pages.yml
@@ jobs.build.steps
       - name: Check the tools page is current
         run: python3 -B scripts/site.py tools-doc --check
+      - name: Check the glossary page is current
+        run: python3 -B scripts/site.py glossary-doc --check
       - name: Build the site
```

```diff
--- a/scripts/site_pages.py
+++ b/scripts/site_pages.py
@@ validate_tools, utility loop
-        if u.get("code") and not (ROOT / u["code"]).is_file():
-            errors.append(f"{TOOLS_TOML}: utility {u['id']} cites missing file {u['code']}")
+        for field in ("code", "guide"):
+            if u.get(field) and not (ROOT / u[field]).is_file():
+                errors.append(f"{TOOLS_TOML}: utility {u['id']} cites missing file {u[field]}")
@@ tools_page, utility sources paragraph
-{repo_link(note, 'Usage, mathematics and caveats')}</p>
+{repo_link(u.get('guide', note), 'Usage, mathematics and caveats')}</p>
@@ tools_markdown, after the utility Script link
         out.append(f"- [Script](../{u.get('code', script)})")
+        if u.get("guide"):
+            out.append(f"- [Usage, mathematics and caveats](../{u['guide']})")
--- a/scripts/test_site.py
+++ b/scripts/test_site.py
-        self.assertEqual(len(data["utility"]), 7)
+        self.assertEqual(len(data["utility"]), 8)
```

### 2.7 Block `precision-edits`

Each tuple is `(file, scope, old, new)`; `scope` is `("GF", id)`, `("TERM", slug)` or `None` for a file-level unique substring. `TOOLS_BLOCK` is inserted immediately before `TOOLS_ANCHOR`.

~~~~python precision-edits
# Wave IV precision edits: (file, scope_key, old, new). scope_key = ("GF", id) | ("TERM", slug) | None (file-level).
GF = "docs/registry/GF.toml"
GL = "docs/data/glossary.toml"
EDITS = [
 # ---- GF-269 ----
 (GF, ("GF", "GF-269"),
  "E. Breuillard and P. P. Varjú, On the dimension of Bernoulli convolutions, Acta Math. 223 (2019), §5.2 Proposition 24 (scalar polylogarithmic bank Theorem 1 only).",
  "E. Breuillard and P. P. Varjú, Irreducibility of random polynomials of large degree, Acta Math. 223 (2019), 195–249, §5.2 Proposition 24, pp. 220–221 (scalar polylogarithmic bank Theorem 1 only; the Bernoulli-convolution paper arXiv:1610.09154, Ann. Probab., is a different paper)."),
 (GF, ("GF", "GF-269"),
  "A matching O(N log N) deadline, unsplit dyadic BC-10/BC-25 partitions, a common 4-slot hex BBP partition, and all digit laws remain Open. Cross-provider AI review is not independent human peer review.",
  "A matching O(N log N) deadline, unsplit dyadic BC-10/BC-25 partitions, a common 4-slot hex BBP partition, and all digit laws remain Open. Phase 43 S0-Audit (Sound with repairs, Paper proof plus Finite certificate): Proposition 24 specializes to the scalar argument with M = m_1 = D = 1, p_1 = Q = p ≥ 5 and no GRH input; the original simultaneous proof used the prime number theorem only through a fixed-ratio prime count, and a fully elementary replacement (Chebyshev-type bounds from the central binomial coefficient) gives the joint width ⌈C_{S,A} L^(4S+3) l^2⌉, hence the scalar width O((log p)^7 (log log p)^2) and the Candidate H deadline O(N (log N)^7 (log log N)^2), with no Breuillard–Varjú, Dobrowolski or PNT input (GF-282); the analytic headline N (log N)^4 (log log N)^20 keeps those External inputs. Cross-provider AI review is not independent human peer review."),
 (GF, ("GF", "GF-269"),
  'proof = ["notes/phase42/w1-partitions-astra.md", "notes/phase42/r2-review-ac-gemini.md", "notes/phase42/r8-review-lean-sonnet.md"]',
  'proof = ["notes/phase42/w1-partitions-astra.md", "notes/phase42/r2-review-ac-gemini.md", "notes/phase42/r8-review-lean-sonnet.md", "notes/phase43/s0-audit-banks-automata-cm-sol.md"]'),
 (GF, ("GF", "GF-269"),
  'computation = ["scripts/phase42_partitions_astra.py", "scripts/phase42_review_ac_gemini.py"]',
  'computation = ["scripts/phase42_partitions_astra.py", "scripts/phase42_review_ac_gemini.py", "scripts/phase43_audit_banks_automata_sol.py"]'),
 (GF, ("GF", "GF-269"),
  'related = ["GF-245", "GF-246", "GF-248", "GF-270", "GF-271"]',
  'related = ["GF-245", "GF-246", "GF-248", "GF-270", "GF-271", "GF-282"]'),
 # ---- GF-272 ----
 (GF, ("GF", "GF-272"),
  "J.-P. Serre (1985) and Phase 23/41 CM support and gap bounds",
  "J.-P. Serre (1985), §2.1 (weight one, the square) and §2.2 (weight two), K. Matomäki and M. Radziwiłł, arXiv:2007.04290, Corollary 1.2(ii) (gap moments, cited separately), and Phase 23/41 CM support and gap bounds"),
 (GF, ("GF", "GF-272"),
  "leaving E² and E⁴ digit laws Open). Three finite Jacobi clock theorems",
  "leaving E² and E⁴ digit laws Open). Phase 43 S0-Audit (Sound with repairs): the infinite-series transfer holds after exact merging at the greatest active offset, provided the periodic head state is initialized from the actual finite head residue, or each stream is started at its first periodic row with zero preperiod residue and the omitted head is stored once, and provided identically tied comparisons in the joint extension are treated as one hyperplane test; the CM digit implication for E⁴ stays Conditional on a density-one carry hypothesis and the weighted sign for E² stays Open. Three finite Jacobi clock theorems"),
 (GF, ("GF", "GF-272"),
  'proof = ["notes/phase42/w1-automata-astra.md", "notes/phase42/r3-review-dghw-sonnet.md", "notes/phase42/r8-review-lean-sonnet.md"]',
  'proof = ["notes/phase42/w1-automata-astra.md", "notes/phase42/r3-review-dghw-sonnet.md", "notes/phase42/r8-review-lean-sonnet.md", "notes/phase43/s0-audit-banks-automata-cm-sol.md"]'),
 (GF, ("GF", "GF-272"),
  'computation = ["scripts/phase42_automata_astra.py"]',
  'computation = ["scripts/phase42_automata_astra.py", "scripts/phase43_audit_banks_automata_sol.py"]'),
 (GF, ("GF", "GF-272"),
  'related = ["GF-238", "GF-254", "GF-255", "GF-256", "GF-257"]',
  'related = ["GF-238", "GF-254", "GF-255", "GF-256", "GF-257", "GF-289", "GF-290"]'),
 # ---- GF-273 ----
 (GF, ("GF", "GF-273"),
  "Critical squarefree Lambert D^+(E∗(2); 2) ≤ 0.994447110, width-22,000",
  "Critical squarefree Lambert D^+(E∗(2); 2) ≤ 0.994440814, width-22,000"),
 (GF, ("GF", "GF-273"),
  "D^+(E∗(2); 2) ≤ 0.994447110 (superseding GF-253's 0.996864033),",
  "D^+(E∗(2); 2) ≤ 0.994440814 (the Phase 42 certificate gave 0.994447110, and an independent Phase 43 replay of the same forward certificate gives 0.994440814 together with the directed frequency floor 0.387486349; superseding GF-253's 0.996864033; sharpened to 0.994137369 in GF-294),"),
 (GF, ("GF", "GF-273"),
  "Individual word lower frequencies for 11, 101, 1001, the critical carry sign κ vs 1/2, positive critical entropy rate, E(4) carry sign, and binary simple nonnormality of E∗(2) and E(4) remain Open. Cross-provider AI review is not independent human peer review.",
  "Individual word lower frequencies for 11, 101, 1001, the critical carry sign κ vs 1/2, positive critical entropy rate, E(4) carry sign, and binary simple nonnormality of E∗(2) and E(4) remain Open. Phase 43 S0-Audit (Sound): the D^+ estimate concerns completed binary digits of E∗(2) and is a Paper proof with Finite certificate constants (exact integer and rational replay in scripts/phase43_audit_banks_automata_sol.py, directed rounding throughout); the exact discrepancy and binary simple normality of E∗(2) remain Open. Cross-provider AI review is not independent human peer review."),
 (GF, ("GF", "GF-273"),
  'proof = ["notes/phase42/w1-lambert-astra.md", "notes/phase42/r5-review-lambert-gemini.md", "notes/phase42/r8-review-lean-sonnet.md"]',
  'proof = ["notes/phase42/w1-lambert-astra.md", "notes/phase42/r5-review-lambert-gemini.md", "notes/phase42/r8-review-lean-sonnet.md", "notes/phase43/s0-audit-banks-automata-cm-sol.md"]'),
 (GF, ("GF", "GF-273"),
  'computation = ["scripts/phase42_lambert_astra.py", "scripts/phase42_review_lambert_gemini.py"]',
  'computation = ["scripts/phase42_lambert_astra.py", "scripts/phase42_review_lambert_gemini.py", "scripts/phase43_audit_banks_automata_sol.py"]'),
 (GF, ("GF", "GF-273"),
  'related = ["GF-228", "GF-229", "GF-230", "GF-253", "GF-274"]',
  'related = ["GF-228", "GF-229", "GF-230", "GF-253", "GF-274", "GF-282", "GF-294"]'),
 # ---- glossary ----
 (GL, ("TERM", "subset-sum-bank"),
  " The earlier uniform subpower bank took *H* = ⌈*p*<sup>α</sup>⌉ for every fixed 0 < α < 1 (GF-245).\"",
  " The earlier uniform subpower bank took *H* = ⌈*p*<sup>α</sup>⌉ for every fixed 0 < α < 1 (GF-245). A Phase 43 elementary replacement gives the joint prime-power width ⌈*C*<sub>*S*,*A*</sub>(log *p*)<sup>4*S*+3</sup>(log log *p*)<sup>2</sup>⌉, hence the scalar width *O*((log *p*)<sup>7</sup>(log log *p*)<sup>2</sup>), with no Breuillard–Varjú, Dobrowolski or prime-number-theorem input (GF-282).\""),
 (GL, ("TERM", "subset-sum-bank"),
  "The scalar proofs use Breuillard–Varjú and Dobrowolski as published inputs,",
  "The analytic scalar width uses Breuillard–Varjú and Dobrowolski as published inputs (the elementary width does not),"),
 (GL, ("TERM", "subset-sum-bank"),
  'results = ["GF-245", "GF-269", "GF-270", "BA-119"]',
  'results = ["GF-245", "GF-269", "GF-270", "GF-282", "BA-119"]'),
 (GL, ("TERM", "boundary-flux-transport"),
  "to 0.994447110 (Phase 42), without assuming independence.",
  "to 0.994447110 (Phase 42), to 0.994440814 on an independent replay and to 0.994137369 by directed shorter-path discrepancy transfer (Phase 43), without assuming independence."),
 (GL, ("TERM", "boundary-flux-transport"),
  'results = ["GF-228", "GF-252", "GF-253", "GF-273"]',
  'results = ["GF-228", "GF-252", "GF-253", "GF-273", "GF-282", "GF-294"]'),
 # ---- Pages workflow ----
 (".github/workflows/pages.yml", None,
  "        run: python3 -B scripts/site.py tools-doc --check\n",
  "        run: python3 -B scripts/site.py tools-doc --check\n      - name: Check the glossary page is current\n        run: python3 -B scripts/site.py glossary-doc --check\n"),
 # ---- site_pages.py (Track T) ----
 ("scripts/site_pages.py", None,
  "        if u.get(\"code\") and not (ROOT / u[\"code\"]).is_file():\n            errors.append(f\"{TOOLS_TOML}: utility {u['id']} cites missing file {u['code']}\")\n",
  "        for field in (\"code\", \"guide\"):\n            if u.get(field) and not (ROOT / u[field]).is_file():\n                errors.append(f\"{TOOLS_TOML}: utility {u['id']} cites missing file {u[field]}\")\n"),
 ("scripts/site_pages.py", None,
  "{repo_link(note, 'Usage, mathematics and caveats')}</p>\n</section>\"\"\")",
  "{repo_link(u.get('guide', note), 'Usage, mathematics and caveats')}</p>\n</section>\"\"\")"),
 ("scripts/site_pages.py", None,
  "        out.append(f\"- [Script](../{u.get('code', script)})\")\n        if u.get(\"related\"):",
  "        out.append(f\"- [Script](../{u.get('code', script)})\")\n        if u.get(\"guide\"):\n            out.append(f\"- [Usage, mathematics and caveats](../{u['guide']})\")\n        if u.get(\"related\"):"),
 # ---- test_site.py utility count ----
 ("scripts/test_site.py", None,
  'self.assertEqual(len(data["utility"]), 7)',
  'self.assertEqual(len(data["utility"]), 8)'),
]
TOOLS_BLOCK = '''[[utility]]
id = "arithmetic-research-engine"
name = "Offline arithmetic research engine"
question = "Which representations and digit laws can a bounded exact search certify?"
command = "python3 scripts/arithmetic_research_engine.py adapters"
code = "scripts/arithmetic_research_engine.py"
guide = "docs/engine/README.md"
input = "An exact JSON search domain, an exported certificate, or a sealed SQLite snapshot."
reports = "Exact identities, compatible Pareto frontiers, limiting laws, missing hypotheses, and checkpointed coverage."
guarantee = "Local replay recomputes integer and rational arithmetic and checks theorem hypotheses."
fails = "Classical constant digit laws and unsupported exceptional-prime rates remain open."
example_input = "Submit the Phase 42 frontier or Stern clock grid from the engine guide."
example_result = "Replays the D = 191 full-alphabet exclusion and finds exact Stern word laws."
related = ["GF-235", "GF-251", "GF-255", "GF-257", "GF-264", "GF-265", "GF-266", "GF-272", "GF-277", "GF-278", "GF-281"]

'''
TOOLS_ANCHOR = "# ---------------------------------------------------------------------------\n# Routing: from what a researcher has to the mechanism that may apply.\n"
~~~~

### 2.8 Follow-ons that no registry or glossary patch covers

Per `AGENTS.md`, the prose survey must follow a strengthened conclusion. Three tracked prose files state 0.994447110 as the current ceiling and need a hand edit after the registry lands: `README.md` (one mention, found with `git grep -n 0.994447110 README.md`), [`docs/open-problems.md`](../../docs/open-problems.md) line 27 and [`docs/principal-results.md`](../../docs/principal-results.md) line 17 (*GF-274 · Lambert carries*). The historical script `scripts/phase42_review_lambert_gemini.py` also contains the value and must not be edited. `docs/survey.md` should gain a short paragraph for the new families (numerator masking, growing heads, Legendre windows, higher-degree clocks, automatic discrepancies, increment-doubling words); the README table row regenerates by itself (on the patched copy the GF row becomes 299 results).

## 3. Benchmark audit

**Method.** All 50 `BC` records and 27 `BF` records were compared with the 18 proposed results and 8 barriers, using the rules of [`docs/benchmarks/SCHEMA.md`](../../docs/benchmarks/SCHEMA.md) and the checker `check_benchmarks` in `scripts/portal.py`. A status field may change only when a registered result or a named published theorem establishes it, never from a finite computation, a conditional theorem, a heuristic or a cross-model review. The relevant checks are Rule 4 (every `registry_ids` entry exists and is neither `computation` nor `withdrawn`), Rule 5 (no `\`, `$`, `*`, backtick or `|` in strings) and Rule 10 (every inline identifier exists).

**Verdict: no status change is warranted.**

* None of GF-282 to GF-298 proves full normality, simple normality, disjunctivity, *D*⁺ < 1 or a digit frequency for any roster constant or family. The ln 2 results (GF-283 to GF-288) are local-window, head, deadline and barrier statements. The Lambert results bound *D*⁺ of `E∗(2)` (not a roster constant; BF-26 already records the family as *partial*). The automatic and increment-doubling constants (GF-291 to GF-293, GF-296 to GF-298) are constructed expansions outside the 50-roster; the only family they touch, BF-21, already records definite statuses for all five properties (nonnormal, not simply normal, not disjunctive, *D*<sub>*N*</sub> → 1, exact law).
* **GF-299 is excluded** from every `registry_ids` list because it is a `computation` entry (Rule 4).
* `barrier_status` of BC-09 (`barrier_proved`) and BC-42 is unchanged; BC-24 and BC-26 stay `no_barrier_recorded` because BA-136 to BA-143 are about ln 2 partitions, Euler operators, octal recoding, lacunary shells and theta quotients, not about those constants.
* The records considered and left alone: BC-10 and BC-25 (GF-287 and GF-288 mention native slots but prove nothing new for them), BC-13, BC-16, BC-27 to BC-36 (the Euler-operator obstruction GF-290 concerns *undilated* φ(−1/2)/*d*, not the roster Euler or theta values), BF-22, BF-27.

**The twelve records touched** (block `bench-edits`, §3.1). Each is record-scoped, appends or replaces text in a single-line field, and was checked to be unique. After them, `python -B scripts/portal.py build` regenerates `docs/benchmarks/progress.md`; its only differences from the baseline are the `Status as of` line (Phase 42 → Phase 43) and the added links in the rows of BC-09, BC-24, BC-26, BC-42 and BF-08, 09, 11, 18, 21, 23, 24, 26. Cohort counts and the five status columns are identical. `status_as_of` changes from `Phase 42` to `Phase 43` in both benchmark files and in `docs/atlas/barriers.toml` (with the matching row of `BARRIERS_SCHEMA.md`).

| Record | Added links | Added text |
| --- | --- | --- |
| BC-09 `ln 2` | GF-282 to GF-288 | `notes`: Phase 43 sentence listing the finite-window, head, deadline and barrier statements and stating every distributional status stays open |
| BC-24 `L(1, χ₋₃)` | GF-284, GF-287, GF-288 | `notes`: slack 1.136 log₂ *q*<sub>*n*</sub> in every prime-power radix, 33 distinct words of length 100 at step 18, positive dissections; local windows only |
| BC-26 `L(1, χ₁₂)` | GF-288 | `notes`: unsplit radix-three Taylor row deadline *O*(*N*(log *N*)⁵(log log *N*)³); partition deadlines only |
| BC-42 reciprocal Fibonacci | GF-284 | `notes`: quadratic binary windows *N*² log₂ φ + *O*(*N*); acceleration question open |
| BF-08, BF-09, BF-11 | GF-290 (BF-11 also GF-289) | none |
| BF-18, BF-26 | GF-294, GF-295 | `summary` of both cites the Phase 43 sharpening 0.994137369; BF-26 `open_frontier` adds BA-140 and the new ceiling |
| BF-21 | GF-296 | none |
| BF-23 | GF-282 to GF-288 | none |
| BF-24 | GF-288 | none |

### 3.1 Block `bench-edits`

~~~~python bench-edits
# Benchmark metadata edit specification (source of truth for the blueprint).
# Each op is applied inside the record block of the stated identifier.
# kinds: ids (append registry identifiers), text (append sentence to a single-line string field),
#        sub (replace an exact unique substring inside a single-line string field).
BC_FILE = "docs/benchmarks/classical-constants.toml"
BF_FILE = "docs/benchmarks/arithmetic-families.toml"

OPS = [
    # ---- BC-09 ln 2 ----
    (BC_FILE, "BC-09", "ids", "registry_ids", ["GF-282", "GF-283", "GF-284", "GF-285", "GF-286", "GF-287", "GF-288"]),
    (BC_FILE, "BC-09", "text", "notes",
     " Phase 43 (GF-282 through GF-288, BA-136 through BA-138 and BA-141) adds exact pre-clearing numerator recurrences with a simultaneous common-translation masking obstruction, positive post-clearing slack W_post > 1.27 log_2 q_n for the classical Legendre approximants (linearly many distinct words in a moving binary block and 97 certified transition shifts, local statements only), power-saving full-head uniformity up to S of order (log N)(log log N)^2/log log log N with an iterated stride-differencing ceiling, a countable four-ray collective-cancellation dichotomy, and the sharpened positive dyadic deadline N (log N)^4 (log log N)^14/(log log log N)^9 with the cap-K exponent K/(K−1); these are finite-window, head, deadline and barrier statements, so every distributional status of ln 2 stays open."),
    # ---- BC-24 ----
    (BC_FILE, "BC-24", "ids", "registry_ids", ["GF-284", "GF-287", "GF-288"]),
    (BC_FILE, "BC-24", "text", "notes",
     " Phase 43 (GF-284, GF-288) proves the post-clearing slack W_post > 1.136 log_2 q_n for the classical Legendre-type approximants in every prime-power radix (a smaller slope than for ln 2), with 33 distinct consecutive binary words of length 100 at step 18, and one-width positive dissections of the adjacent pairs and character blocks; these are local windows and partition deadlines, so every distributional status of L(1, χ₋₃) stays open."),
    # ---- BC-26 ----
    (BC_FILE, "BC-26", "ids", "registry_ids", ["GF-288"]),
    (BC_FILE, "BC-26", "text", "notes",
     " Phase 43 (GF-288) localizes the unsplit positive Taylor row of BC-26 in radix three with deadline O(N (log N)^5 (log log N)^3) and the character-block dissections with O(N (log N)^16 log log N) in radix two; these are partition deadlines only, so every distributional status stays open."),
    # ---- BC-42 ----
    (BC_FILE, "BC-42", "ids", "registry_ids", ["GF-284"]),
    (BC_FILE, "BC-42", "text", "notes",
     " Phase 43 (GF-284) records quadratic-in-N binary post-clearing windows N^2 log_2 φ + O(N) for Arndt's accelerated prefixes and continued-fraction windows exceeding log_b Q_n − 1 for every irrational target; whether the acceleration reaches Q_N times the error tending to zero is open, and normality remains open."),
    # ---- BF-08, BF-09, BF-11 (Euler operators, theta) ----
    (BF_FILE, "BF-08", "ids", "registry_ids", ["GF-290"]),
    (BF_FILE, "BF-09", "ids", "registry_ids", ["GF-290"]),
    (BF_FILE, "BF-11", "ids", "registry_ids", ["GF-289", "GF-290"]),
    # ---- BF-24 (BBP-type polylogarithmic constants) ----
    (BF_FILE, "BF-24", "ids", "registry_ids", ["GF-288"]),
    # ---- BF-21 (lacunary series) ----
    (BF_FILE, "BF-21", "ids", "registry_ids", ["GF-296"]),
    # ---- BF-23 (logarithms of rationals) ----
    (BF_FILE, "BF-23", "ids", "registry_ids", ["GF-282", "GF-283", "GF-284", "GF-285", "GF-286", "GF-287", "GF-288"]),
    # ---- BF-18 and BF-26 (Lambert series) ----
    (BF_FILE, "BF-18", "ids", "registry_ids", ["GF-294", "GF-295"]),
    (BF_FILE, "BF-26", "ids", "registry_ids", ["GF-294", "GF-295"]),
    (BF_FILE, "BF-18", "sub", "summary",
     "lowers critical D⁺(E∗(2); 2) ≤ 0.994447110,",
     "lowers critical D⁺(E∗(2); 2) ≤ 0.994447110 (sharpened to 0.994137369 in Phase 43, GF-294),"),
    (BF_FILE, "BF-26", "sub", "summary",
     "breaks 0.995 with D⁺(E∗(2); 2) ≤ 0.994447110,",
     "breaks 0.995 with D⁺(E∗(2); 2) ≤ 0.994447110 (sharpened to 0.994137369 in Phase 43, GF-294; independently re-derived as 0.994440814 in GF-282),"),
    (BF_FILE, "BF-26", "sub", "open_frontier",
     "multi-block pricing minimality BA-132); D⁺(E(8); 2) < 0.80",
     "multi-block pricing minimality BA-132, and arbitrarily-many-source octal packets BA-140); D⁺(E(8); 2) < 0.80"),
    (BF_FILE, "BF-26", "sub", "open_frontier",
     "D⁺(E∗(2); 2) below 0.994447110 (GF-273)",
     "D⁺(E∗(2); 2) below 0.994137369 (GF-294; 0.994447110 in GF-273)"),
]
~~~~

## 4. Draft registry blueprint

Everything in this section parses with `tomllib` (or `json` for the graph), contains no float literal in the manifest or graph, no backslash in any registry or atlas string and passes the repository validators on a patched copy (§5). Titles, statements and scopes follow `docs/registry/SCHEMA.md`: `status = "paper"` with Lean ingredients listed (the Phase 42 precedent), `status = "computation"` for GF-299 only, no `supersedes`, no `principal`.

### 4.1 Theorem partition and entry map

Each authored theorem of `IntrinsicDiscovery.lean` appears in exactly one `lean` list; GF-282, GF-291 and GF-299 carry none.

| Entry | Topic | Lean ingredients | Barrier | Benchmarks linked |
| --- | --- | ---: | --- | --- |
| GF-282 Stage 0 elementary banks and independent 0.994440814 replay | classical | 0 | none | BC-09, BF-23 |
| GF-283 pre-clearing numerators and masking | classical | 3 | BA-136 | BC-09, BF-23 |
| GF-284 classical Legendre windows | classical | 4 | none | BC-09, BC-24, BC-42, BF-23 |
| GF-285 growing normal heads | resonance | 4 | BA-137 | BC-09, BF-23 |
| GF-286 four-ray dichotomy | resonance | 3 | BA-141 | BC-09, BF-23 |
| GF-287 sharpened dyadic deadline and cap-*K* | classical | 3 | BA-138 | BC-09, BC-24, BF-23 |
| GF-288 reduced-depth drop, BC-26 and BBP dissections | classical | 3 | none | BC-09, BC-24, BC-26, BF-23, BF-24 |
| GF-289 higher-degree multi-clock frequencies | discrepancy | 3 | none | BF-11 |
| GF-290 theta order 2 and Euler zero-row | discrepancy | 7 | BA-139, BA-143 | BF-08, BF-09, BF-11 |
| GF-291 five automatic constants, Sturmian plateau | discrepancy | 0 | none | none |
| GF-292 fiber-holonomy scaling | discrepancy | 2 | none | none |
| GF-293 Kempner–Mahler, Stern, Gould | discrepancy | 5 | none | none |
| GF-294 0.994137369, collision entropy, cap-*M* | discrepancy | 1 | none | BF-18, BF-26 |
| GF-295 octal packet | discrepancy | 8 | BA-140 | BF-18, BF-26 |
| GF-296 lacunary powers | discrepancy | 7 | BA-142 | BF-21 |
| GF-297 increment-doubling prefix and counter | discrepancy | 8 | none | none |
| GF-298 reciprocal Fermat constant and quotients | discrepancy | 6 | none | none |
| GF-299 research engine | certificates | 0 | none | none (computation) |
| **Total** | | **67** | 8 barriers | |

### 4.2 Block `gf-draft` (append to `docs/registry/GF.toml`)

~~~~toml gf-draft
[[result]]
id = "GF-282"
title = "Stage 0 audit of the polylogarithmic subset-sum banks: elementary joint prime-power bank O(L^(4S+3) l^2), elementary scalar bank O((log p)^7 (log log p)^2) and an independent 0.994440814 certificate for the critical squarefree Lambert value"
topic = "classical"
status = "paper"
statement = """
(1) Primary-source citation: the scalar polylogarithmic bank of GF-269 rests on Proposition 24 of E. Breuillard and P. P. Varjú, Irreducibility of random polynomials of large degree, Acta Math. 223 (2019), 195–249 (DOI 10.4310/ACTA.2019.v223.n2.a1, pp. 220–221); the Bernoulli-convolution paper arXiv:1610.09154 is a different paper. Proposition 24 applies in the one-dimensional prime-field case with R, c ≠ 0 and n ≥ 200 L l, and no GRH assumption enters. (2) Elementary joint bank: for fixed S, A ≥ 1, Q = p^A, L = log p, l = log L, all sufficiently large p and H = ⌈C(S,A) L^(4S+3) l^2⌉ with C(S,A) sufficiently large, the indexed vectors (B^m/m, …, B^m/m^S) for H ≤ m < 2H cover (ℤ/Q)^S by subset sums, with one common subset for every target, using only integer arithmetic and the elementary Chebyshev-type bounds x/4 ≤ θ(x) ≤ 4x (no Breuillard–Varjú, Dobrowolski or prime number theorem). (3) Consequently the scalar bank has elementary width O((log p)^7 (log log p)^2) and the corresponding positive dyadic partition of ln 2 = Σ 1/(n 2^n) has elementary closing deadline M_N ≪ N (log N)^7 (log log N)^2, replacing the earlier statement that no polylogarithmic width is known without analytic input (GF-269 keeps its stronger N (log N)^4 (log log N)^20 deadline). (4) Independent re-derivation: a forward-propagation exact certificate, using GF-273's arithmetic transfer as input, re-proves D⁺(E∗(2); 2) ≤ 0.994440814 (slightly below GF-273's 0.994447110) together with a directed frequency floor 0.387486349. (5) Audit verdicts: GF-269 and GF-272 are sound with repairs (correct citation, explicit prime-counting dependency, Serre sections 2.1 and 2.2 cited separately), GF-273 is sound; the completed-digit consequence of the CM fourth-power coefficient bounds remains Conditional on a density-one carry hypothesis.
"""
scope = """
Paper proof (Stage 0 audit S0-Audit-Banks-CM-Automata-Sol; reviewed by R1-Wildcards-S0-Gemini) with a Finite certificate in scripts/phase43_audit_banks_automata_sol.py (exact integers and fractions, embedded AST audit rejecting floating-point literals). The elementary bank and deadline use no external theorem. The analytic widths of GF-269 and the Track D scalar bank (GF-287) keep their External inputs (Breuillard–Varjú 2019, Dobrowolski 1979, prime number theorem). The CM statements audited in GF-272 use Serre (1985) and Matomäki–Radziwiłł (arXiv:2007.04290) as External inputs. The effective constant C(S,A) is not tabulated; the elementary test allows H = 2^180 at 1024-bit scalar primes, far outside exhaustive search. An O(N log N) deadline, optimal bank widths, an unconditional fourth-power completed-digit law and the weighted carry sign for the Euler square remain Open. This audit establishes no Kernel-verified result and changes no benchmark status. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase43/s0-audit-banks-automata-cm-sol.md", "notes/phase43/r1-review-wildcards-s0-gemini.md"]
inputs = [
  "E. Breuillard and P. P. Varjú, Irreducibility of random polynomials of large degree, Acta Math. 223 (2019), Proposition 24 (the scalar analytic bank only; not used by the elementary bank).",
  "E. Dobrowolski (1979, Acta Arith. 34) lower bound for the Mahler measure (the scalar analytic bank only).",
]
computation = ["scripts/phase43_audit_banks_automata_sol.py"]
related = ["GF-245", "GF-269", "GF-270", "GF-271", "GF-272", "GF-273", "GF-287"]

[[result]]
id = "GF-283"
title = "Exact pre-clearing numerator recurrences for logarithm families, common-translation masking of difference data and a density below 10^(-6) of low-depth cutoffs for the 24-node ln 2 approximants"
topic = "classical"
status = "paper"
statement = """
(1) Numerator recurrence: write each term of a weighted logarithm family as c/(2^e d) with d odd, M = max e, L = lcm d and Z = Σ c 2^(M−e) (L/d), so the actual reduced numerator and denominator are A = Z/g and Q = 2^M L/g with g = gcd(Z, 2^M L). When the cutoff advances, Z′ = 2^(M′−M) (L′/L) Z + Σ over the new terms of c 2^(M′−e) (L′/d), and the binary-primary residue U = Z L^(−1) mod 2^M and the odd CRT coordinate V = Z (2^M)^(−1) mod L advance by the corresponding rescaled sums. For a shift 0 ≤ j ≤ M and B = 2^(M−j), the real floor satisfies floor(2^j S) mod 2^s = floor((Z mod 2^s B L)/(B L)), including the carry from the fractional parts. (2) Common translation: if every reduced binary depth a_i exceeds P, translating all rationals of a family by t/2^P (0 ≤ t < 2^P) preserves the unit status of every numerator at every denominator prime, the odd CRT coordinate and the low a_i − P binary-primary bits, and fixes every relative floor and phase at shifts j ≥ P while the leading P-bit word of a translated target takes every value; this extends BA-127 to simultaneous difference data (BA-136). (3) Exceptional cutoffs: for the Phase 42 24-node approximants to ln 2, the cutoffs whose reduced binary depth is below 22n − 22 have upper natural density less than 10^(−6), and the dyadic tie lifts between maximal layers are determined by the normalized odd-unit contributions.
"""
scope = """
Paper proof (Wave I Tracks A and C reviewed per R3-Campaign1-Sonnet (Sound with repairs; repaired in commit 0194e42; the repaired text has not been re-reviewed)) with kernel-verified integer-algebra ingredients: numerator_rescale, numerator_update_mod and numerator_floor_residue in NormalityChecker/IntrinsicDiscovery.lean (audited in root Audit.lean; the asymptotic density statement and the common-translation deduction are Paper proof). External inputs: the prime number theorem for lcm and odd-prime counting rates. Finite certificates in scripts/phase43_intrinsic_transfer_sol.py (seven logarithm identities with numerator replays, residue lifts, the 12-node depth at n = (2^65 + 1)/3, 97 certified transition shifts over shifts 16 through 360, nine negative controls and an AST audit). The obstruction shows that the stated numerator and difference data alone cannot enforce a saving even on nearly the whole observed prefix; cancellation of the actual coupled two-factor harmonic sum, an infinite favorable 24-node or 12-node cutoff schedule and any fixed-cylinder or Fourier estimate with long-prefix coverage remain Open. No irrationality measure, digit law or benchmark status is claimed. Priority is provisional pending human literature review. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.numerator_rescale",
  "NormalityChecker.IntrinsicDiscovery.numerator_update_mod",
  "NormalityChecker.IntrinsicDiscovery.numerator_floor_residue",
]
proof = ["notes/phase43/w1-intrinsic-transfer-sol.md", "notes/phase43/r3-review-campaign1-sonnet.md"]
inputs = ["Prime number theorem (lcm and odd-prime counting rates)."]
computation = ["scripts/phase43_intrinsic_transfer_sol.py"]
related = ["GF-264", "GF-265", "GF-266", "GF-268", "GF-284", "CC-05"]

[[result]]
id = "GF-284"
title = "Classical Legendre digit windows: positive post-clearing slack 1.27 log_2 q_n for ln 2 and 1.136 log_2 q_n for L(1, χ₋₃) in every prime-power radix, linearly many distinct words after clearing, and quadratic reciprocal-Fibonacci windows"
topic = "classical"
status = "paper"
statement = """
(1) Local digit theorem: let S = A/(2^a q) in lowest terms with q odd, ε = |x − S|, a block of shifts [u, v] with u ≥ a and η = 2^v ε. The two orbits stay within η on the circle, so their extreme discrepancies over the block differ by at most 2η, and fixed-word and transition frequencies differ from their uniform values by at most D + 2η and 2D + 4η. If 2^(v−u) ≤ q and 4 q η ≤ 1, the rational residues are pairwise at circle distance at least 1/q, so no two length-⌈log_2(2q)⌉ target words agree. (2) Classical Legendre approximants: for the linear Legendre approximants with denominators q_n, the post-clearing window satisfies W_post > 1.27 log_2 q_n eventually for ln 2 and W_post > 1.136 log_2 q_n for L(1, χ₋₃) = π/(3√3) (BC-24; the slope is 4 log(2 + √3)/(2 log(2 + √3) + 2)), with clearing O(log n) and log_2 q_n = Θ(n). Hence there are at least 0.27 log_2 q_n − O(1) (ln 2) and 0.136 log_2 q_n − O(1) (BC-24) starts at which the binary word of the rational orbit of length ⌈log_2(2q)⌉ is distinct, and the same argument gives schedules in every prime-power radix. (3) Reciprocal Fibonacci and irrationals: Arndt's accelerated reciprocal-Fibonacci prefixes have binary post-clearing window W_post = N² log_2 φ + O(N) (quadratic in N) and ln Q_N ≤ 3 N² ln φ + O(N), and every irrational target has continued-fraction convergents with W_post > log_b Q_n − 1 in any prime-power radix. (4) Finite certificates: at Legendre step 18 the exact replay finds 28 distinct consecutive binary words of length 61 for ln 2 and 33 of length 100 for BC-24, 97 transition shifts for ln 2, and step-18 binary precision floors 91, 118, 150 and 148 with binary depth zero for BC-25, BC-26, arctan(1/2) and π.
"""
scope = """
Paper proof (Wave I Tracks A and C reviewed per R3-Campaign1-Sonnet (Sound with repairs; repaired in commit 0194e42; the repaired text has not been re-reviewed); the Wave II/III transfer remark in W3-Exploitation-Sol was not independently reviewed when this entry was drafted) with kernel-verified algebraic ingredients rational_grid_spacing, post_clearing_word_distinct, shifted_legendre_binary and bc24_coefficient_odd in NormalityChecker/IntrinsicDiscovery.lean (audited in root Audit.lean; the asymptotic window slopes and every digit consequence are Paper proof). External inputs: prime number theorem for lcm and odd-prime rates, Phase 42 BC-24 forms and estimates (GF-268), Apéry convergence and integrality, Arndt's corrected Gosper series (arXiv:1202.6525), André-Jeannin's irrationality of the reciprocal Fibonacci constant, and the irrationality measures of Marcovecchio (2009) and Hata (1993) for the O(log N) transition counts. Finite certificates in scripts/phase43_intrinsic_transfer_sol.py. The Conditional link to the actual constant (coupling of the Track B head orbit or the Legendre orbit to the actual orbit on a common guarded window within o(1) on all but o(N) shifts) is not proved. These are local word exclusions on moving blocks: normality, positive transition density, strict discrepancy bounds D⁺ < 1 and exact frequencies of ln 2, L(1, χ₋₃), the reciprocal Fibonacci constant, π and Euler's constant remain Open, and no benchmark status changes. Priority is provisional pending human literature review. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.rational_grid_spacing",
  "NormalityChecker.IntrinsicDiscovery.post_clearing_word_distinct",
  "NormalityChecker.IntrinsicDiscovery.shifted_legendre_binary",
  "NormalityChecker.IntrinsicDiscovery.bc24_coefficient_odd",
]
proof = ["notes/phase43/w1-intrinsic-transfer-sol.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/r3-review-campaign1-sonnet.md"]
inputs = [
  "Prime number theorem (lcm and odd-prime counting rates).",
  "R. Marcovecchio, The Rhin–Viola method for log 2, Acta Arith. 139 (2009), and M. Hata (1993) irrationality measures (O(log N) transition counts only).",
  "T. Andre-Jeannin (1989) irrationality of the reciprocal Fibonacci constant and J. Arndt (arXiv:1202.6525, 2012) accelerated series.",
]
computation = ["scripts/phase43_intrinsic_transfer_sol.py", "scripts/phase43_exploitation_sol.py"]
related = ["GF-171", "GF-182", "GF-261", "GF-264", "GF-268", "GF-276", "GF-283"]

[[result]]
id = "GF-285"
title = "Growing normal heads of the logarithm rays: active-prefix zero valuation, iterated stride differencing, power-saving uniformity up to S ≈ (log N)(log log N)^2/log log log N and smooth sub-heads bypassing the global-modulus wall BA-128"
topic = "resonance"
status = "paper"
statement = """
Let b = 2, p = 3 (binary) or b = 3, p = 5 (native ternary), M a set of native seeds, F_M the logarithm-ray series over M and Y_n(M) its completed rational prefix through index n. (1) Active-prefix zero valuation: v_p(den(Y_n)) = ⌊log_p n⌋ for every nonempty M containing 1 and every n ≥ 1, and m-step iterated Cauchy–Schwarz stride differencing clears the global modulus C = C_1 ⋯ C_m factor by factor with a non-collapse bound on the leading term. (2) Full heads F_S (all native seeds up to S): the discrepancy is D_N(F_S; b) ≪ N^(−η(C)) for every constant C at S ≤ C (log N)(log log N)/(log log log N); sieve-free uniform normality holds up to S ≤ c_b (log N)(log log N) using only the prime number theorem; and large-prime cluster packing with a Selberg sieve gives D_N(F_S; b) ≪ (log N)^(−δ) up to S ≤ c_b (log N)(log log N)^2/(log log log N). (3) Smooth sub-heads: for every A > 1 the y-smooth sub-heads F_{S,y} at S = ⌊(log N)^A⌋ of positive Dickman density ρ(A) + o(1) have D_N ≤ N^(−(1/2 − cA) + o(1)); full-diagonal smooth heads F_{N,y} are normal up to y ≤ c_b (log log N)(log log log N); and the infinite smooth subseries F_{∞,y} with fixed y obey explicit power saving D_N ≤ N^(−1/(3·4^K+2) + o(1)) (N^(−1/14 + o(1)) for y = 5 binary and y = 7 ternary), upgrading LS-09 without a Vandehey input. (4) The method has a sharp ceiling (BA-137): any m-step stride-differencing scheme that completely eliminates C(S) is limited to m ≤ log_2 log N + O(1).
"""
scope = """
Paper proof (Wave I Track B reviewed per R3-Campaign1-Sonnet (Sound with repairs; repaired in commit 9c992cb; the repaired text has not been re-reviewed)). Kernel-verified ingredients: binary_active_head_unit, ternary_active_head_unit, binary_active_prefix_zero_valuation and ternary_active_prefix_zero_valuation in NormalityChecker/IntrinsicDiscovery.lean (the unit and valuation steps; audited in root Audit.lean). External inputs: Erdős–Turán inequality, prime number theorem, the uniform Selberg upper-bound sieve (Halberstam–Richert; Ford–Luca–Pomerance) for the (log log N)^2 range, and Dickman–de Bruijn smooth-number asymptotics (Hildebrand–Tenenbaum 1993) for the density statements. Finite certificates in scripts/phase43_rays_remainders_gemini.py (3,000 exact checks plus 7 AST negative controls). Reaching S = (log N)^2, S = N^δ or the sufficient diagonal S = N for the full head requires a non-Cauchy–Schwarz exponential-sum mechanism and remains Open; normality and D⁺ < 1 for ln 2 itself are Open and no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.binary_active_head_unit",
  "NormalityChecker.IntrinsicDiscovery.ternary_active_head_unit",
  "NormalityChecker.IntrinsicDiscovery.binary_active_prefix_zero_valuation",
  "NormalityChecker.IntrinsicDiscovery.ternary_active_prefix_zero_valuation",
]
proof = ["notes/phase43/w1-rays-remainders-gemini.md", "notes/phase43/r3-review-campaign1-sonnet.md"]
inputs = [
  "Erdős–Turán inequality (Montgomery, Ten Lectures, Ch. 16) and the prime number theorem.",
  "Uniform Selberg upper-bound sieve (Halberstam–Richert; Ford–Luca–Pomerance) for the (log log N)^2 range only.",
  "A. Hildebrand and G. Tenenbaum (1993) Dickman–de Bruijn smooth-number asymptotics for the smooth-density statements only.",
]
computation = ["scripts/phase43_rays_remainders_gemini.py"]
related = ["AC-04", "LS-09", "GF-199", "GF-233", "GF-258", "GF-267", "GF-275", "GF-286"]

[[result]]
id = "GF-286"
title = "Countable four-ray collective-cancellation dichotomy (full normality for 19^a scalings versus simple nonnormality for synchronized Mersenne scalings), phase-aligned positive-density packing and the native ternary four-ray family"
topic = "resonance"
status = "paper"
statement = """
(1) Obstructions and packing: no unweighted positive reset group of spread less than 3 contains a prime q ≥ 5 or 2q (q ≥ 13), the 11-adic pole clearance being sharp via {22, 44, 55}; the group G_0 = {70, 85, 119, 170} packs disjointly with exact density 3072/354025 ≈ 0.8677% of the positive integers (1.3016% of the native seeds), and the phase-aligned subseries S_η(G_0) has positive lower and upper density and v_3 = 0 on every shared reset gap, yet log den_odd(Y_n) ≥ (η + o(1)) 3^r = Ω(n). (2) Countable-summation dichotomy: for every ε > 0, the phase-aligned disjoint four-ray groups q_k G_0 satisfy sup_K Dim_FS(Σ_{k ≤ K} U_{q_k G_0}) < 2ε with v_3 = 0 identically on every shared gap, yet (a) the scalings q_k = 19^(a_k) give full binary normality (dim_FS = Dim_FS = 1, a strict discontinuity of Dim_FS), while (b) the synchronized Mersenne scalings q_k = 2^(e_k) − 1 keep dim_FS < 1/3 + ε, D⁺ ≥ λ/(4 D_0) > 0 and make D_0 S_Mersenne simply nonnormal with limsup f_0 > 2/3 − ε. (3) Native ternary family: for the four-ray groups (40n + 1, 40n + 41, 40n + 11, 40n + 31) of the native ternary ln 2 series, with Δ the common spread parameter and m_±, the product Q_G U_G has closed-form discrepancy interval [D⁻, D⁺] ⊂ (0, 1), strictly positive lower word and transition frequencies, simple nonnormality and (dim_FS, Dim_FS) = (Δ/(4 m_−), 5Δ/(4 m_+)) → (0, 0), and the Wave III diagonal Haar mass of GF-275 extends to S ≤ c_b (log N)(log log N)^2/(log log log N).
"""
scope = """
Lean-supported paper proof for part (2a) (the 19^a collapse rests on the kernel-verified AC-04 fixed_support_orbit_estimate) and Paper proof for the remainder (Wave I Track B reviewed per R3-Campaign1-Sonnet (Sound with repairs; repaired in commit 9c992cb; the repaired text has not been re-reviewed)). Kernel-verified ingredients: mersenne_synchronization_compatible, ternary_four_ray_pole_cancellation and ternary_four_ray_short_window in NormalityChecker/IntrinsicDiscovery.lean (audited in root Audit.lean). External inputs: Bourke–Hitchcock–Vinodchandran (2005) aligned block entropy for the finite-state dimensions, the prime number theorem for the Ω(n) odd-denominator height, and the Theorem B1.2 inputs of GF-285 for the diagonal mass. Finite certificates in scripts/phase43_rays_remainders_gemini.py (696 checks for the four-ray laws). The distributional status of S_η(G_0), full coverage of the native seeds by unweighted reset groups and normality or D⁺ < 1 of the full ln 2 series remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.mersenne_synchronization_compatible",
  "NormalityChecker.IntrinsicDiscovery.ternary_four_ray_pole_cancellation",
  "NormalityChecker.IntrinsicDiscovery.ternary_four_ray_short_window",
]
proof = ["notes/phase43/w1-rays-remainders-gemini.md", "notes/phase43/r3-review-campaign1-sonnet.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349) aligned block-entropy characterization.",
  "Prime number theorem (linear odd-denominator height only).",
]
computation = ["scripts/phase43_rays_remainders_gemini.py"]
related = ["AC-04", "GF-199", "GF-258", "GF-267", "GF-275", "GF-285"]

[[result]]
id = "GF-287"
title = "Sharpened positive dyadic partition deadline N (log N)^4 (log log N)^14/(log log log N)^9, small-order and joint prime-power banks of widths (log p)^(3+θ) and (log Q)^(4S+4), and the cap-K Pareto schedule with matching necessary exponent K/(K−1)"
topic = "classical"
status = "paper"
statement = """
Work with positive dyadic partitions of ln 2 = Σ 1/(n 2^n) and L = log p, l = log L, w = log l. (1) Scalar bank: for all sufficiently large p and every B ≢ 0 mod p, subset sums of {B^m/m : H ≤ m < 2H} cover 𝔽_p at H = ⌈C L^4 l^14/w^9⌉; for fixed d > 1 the reduced-class version covers at H = ⌈C_d L^5 l^3⌉; and for every fixed 0 ≤ θ < 1 a common width ⌈C_1 L^(3+θ) l⌉ covers all unit B of multiplicative order at most L^θ. (2) Joint bank: for coordinates with pole orders at most S, Q = lcm Q_i with least prime factor exceeding 2H and H = ⌈C (log Q)^(4S+4) log log Q⌉, the vectors (B_i^m P_i(m)/m^(s_i) mod Q_i) cover the whole product by subset sums with one common subset; for Q_i = p^(A_i) this gives O((log p)^(4S+4) log log p). (3) Global deadline: the original atoms admit a positive dyadic partition with M_N ≪ N (log N)^4 (log log N)^14/(log log log N)^9, and a common ℤ[1/S]-partition of finitely many polynomial-weighted rows exists with M_N ≪ N (log N)^(4S+4) log log N. (4) Cap K: for every fixed K ≥ 2, any partition with fixed finite retained support containing 2 and eventual open-group count Ω ≤ K satisfies limsup M_N/(N (log_2 N)^(K/(K−1))) ≥ 1, the exponent K/(K−1) is sharp on the available bank width via stage cutoffs X_(i+1) = ⌈A X_i U(X_i)^(1/(K−1))⌉ with chronological and digit-support multiplicity K and incoming carry at most K − 1, and the elementary (Stage 0 bank) joint Pareto bound is M_N ≪_(S,K) N (log N)^((4S+3)K/(K−1)) (log log N)^(2K/(K−1)). At K = 2 the analytic construction gives N (log N)^8 (log log N)^28/(log log log N)^18 with carry at most one (BA-138).
"""
scope = """
Paper proof (Wave I Track D reviewed per R2-DGHJT-Gemini (Sound; two minor findings recorded); the elementary cap-K Pareto bound comes from the Wave II/III cross-track note W3-Exploitation-Sol, which was not independently reviewed when this entry was drafted). Kernel-verified ingredients: cap_record_spacing, cap_step_telescoping and cap_exponent_threshold in NormalityChecker/IntrinsicDiscovery.lean (the record-spacing, telescoping and exponent-threshold steps of the cap argument; audited in root Audit.lean). External inputs: Breuillard–Varjú (2019, Prop. 24), Dobrowolski (1979) and the prime number theorem for the analytic scalar bank; the cited universal deadline lower bound N(log_2 N − 2 log_2 log_2 N − O(1)) (GF-269, BA-129) uses the prime number theorem; the elementary bank of GF-282 needs none of these. Finite certificates in scripts/phase43_partitions_sol.py and scripts/phase43_exploitation_sol.py (all smaller scalar and mixed-precision widths scanned, 899 joint residues, marked-prefix replays at multiplicities 2, 3 and 4). A scalar log-power below four, an O(N log N) deadline, optimal finite-cap deadlines (including any decrease of the log-power eight at cap two) and any digit law for ln 2 remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.cap_record_spacing",
  "NormalityChecker.IntrinsicDiscovery.cap_step_telescoping",
  "NormalityChecker.IntrinsicDiscovery.cap_exponent_threshold",
]
proof = ["notes/phase43/w1-partitions-sol.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/r2-review-dghjt-gemini.md"]
inputs = [
  "E. Breuillard and P. P. Varjú, Acta Math. 223 (2019), Proposition 24, and E. Dobrowolski (1979, Acta Arith. 34) (analytic scalar and joint banks only).",
  "Prime number theorem (analytic banks and the cited universal deadline lower bound only).",
]
computation = ["scripts/phase43_partitions_sol.py", "scripts/phase43_exploitation_sol.py"]
related = ["GF-245", "GF-269", "GF-270", "GF-271", "GF-282", "GF-288"]

[[result]]
id = "GF-288"
title = "Sharp reduced-depth cancellation with M_G − R_G = (1 − o(1)) log_2 M_G (29-atom packet with drop 20), positive dissections of unsplit BC-26 Taylor rows and mixed BBP rows, and higher polylogarithmic common groups"
topic = "classical"
status = "paper"
statement = """
For a positive dyadic group G let M_G = max f(n) with f(n) = n + v_2(n), 2^(R_G) the reduced binary denominator and E_G − R_G the binary depth drop. (1) Sharp drop: there are positive dyadic groups with M_G − R_G = log_2 M_G − 8 log_2 log_2 M_G − 28 log_2 log_2 log_2 M_G + O(1) = (1 − o(1)) log_2 M_G, built from a two-atom top pair whose indices are fixed by Chinese remainder conditions (E ≡ 3^(−1) + 2^L mod 2^(L+1), E ≡ 5^r mod 5^(r+1), E ≡ 1 + 7^s mod 7^(s+1)) and completed by helpers of indices and depths o(E); with exactly two deep atoms the drop is at most ⌊log_2 M_G⌋ + 1, so the two-atom coefficient one is optimal, and in general the drop is at most C(k,2) log_2 M_G + k − 1. This improves the cubic-family coefficient 1/3 of GF-270. (2) Finite certificate: adjoining the atoms 699050 and 699051 to the 27-atom set {3, 5, 6, 7, 9, 18, 21, 22, 25, 31, 62, 86, 93, 124, 129, 172, 186, 217, 287, 5419, 10838, 32514, 43352, 48771, 54190, 65028, 75866} gives a 29-atom packet with denominator 2^699031, that is, a drop of 20, with the two deepest atoms (699050, 699051) having that binary depth on their own and a nontrivial odd denominator. (3) Series localization: the unsplit positive Taylor rows of BC-10, BC-25 and BC-26 localize in radix six (BC-10, BC-25) and radix three (BC-26) with deadline O(N (log N)^5 (log log N)^3); mixed whole BBP, harmonic-difference and adjacent BC-24 rows localize with a separate clean helper stream; and the positive dissections, the synchronized five-coordinate dissection (common deadline O(N (log N)^24 log log N)) and the character-block dissections of BC-24, BC-25, BC-26 (common deadline O(N (log N)^16 log log N) in radix two) give one-width deadlines. (4) Common groups for Li_j(2/3) hold with exponent 24 for Li_5(2/3) and 28 for Li_6(2/3).
"""
scope = """
Paper proof (Wave I Track D reviewed per R2-DGHJT-Gemini (Sound; two minor findings recorded)) with kernel-verified ingredients partition_packet_atoms, partition_packet_reduced_depth and partition_packet_drop in NormalityChecker/IntrinsicDiscovery.lean (the 29-atom packet, its reduced depth and the drop 20; audited in root Audit.lean). External inputs: Breuillard–Varjú, Dobrowolski and the prime number theorem for the scalar bank used inside the completion step, fixed-support smooth-pair finiteness for the factorial obstruction. Finite certificates in scripts/phase43_partitions_sol.py (the 29-atom packet, seven CRT replays, whole and dissected BBP examples, synchronized coordinates, positive character-block dissections, a native BC-26 Taylor packet, a common group for orders 1–3 at 2/3 and groups for orders 5 and 6). Standalone whole BBP, harmonic or BC-24 pair localization is Conditional on fresh disjoint banks of the whole rows and the unsplit dyadic BC-10 and BC-25 Taylor cases, a drop coefficient above one with at least three deep atoms, superlogarithmic drops and all digit laws remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.partition_packet_atoms",
  "NormalityChecker.IntrinsicDiscovery.partition_packet_reduced_depth",
  "NormalityChecker.IntrinsicDiscovery.partition_packet_drop",
]
proof = ["notes/phase43/w1-partitions-sol.md", "notes/phase43/r2-review-dghjt-gemini.md"]
inputs = [
  "E. Breuillard and P. P. Varjú, Acta Math. 223 (2019), Proposition 24, and E. Dobrowolski (1979, Acta Arith. 34) (scalar completion bank only).",
  "Prime number theorem (scalar completion bank only).",
]
computation = ["scripts/phase43_partitions_sol.py"]
related = ["GF-245", "GF-269", "GF-270", "GF-271", "GF-276", "GF-287"]

[[result]]
id = "GF-289"
title = "Universal mixed-degree multi-clock algebraic digit-frequency theorem: every higher-degree polynomial-exponent series has computable exact word frequencies, and every algebraic degree D ≥ 2 is realized by two clocks"
topic = "discrepancy"
status = "paper"
statement = """
(1) Linear independence: for distinct primes p_1, …, p_s and r ≥ 2, [ℚ(p_1^(1/r), …, p_s^(1/r)) : ℚ] = r^s (Besicovitch's theorem, proved here by Kummer theory and cyclotomic ramification). (2) Universal theorem: for finitely many eventually strictly increasing integer-valued polynomial exponents Q_i(n) = A_i n^(r_i) + B_i n^(r_i−1) + … + C_i with r_i ≥ 2, rational quasipolynomial coefficients, finitely many initial exceptions and a rational constant, after clearing every denominator and absorbing radix primes into a base-b shift, every overlapping or arithmetic-progression word frequency exists and is computed by exact arithmetic in a real radical field, using subleading polynomial splitting (all sub-clusters contribute to the modular head increment while only the lexicographically minimal surviving sub-cluster sets the density-one tail sign); every nonconstant word has a frequency in the radical field and order-by-order normality is decidable. (3) Attainable degrees: for every r ≥ 2 and b ≥ 2 the two-clock series −S_1^(r)(1/b) + S_2^(r)(1/b), with S_a^(r)(q) = Σ_{n ≥ 1} q^(a n^r), has exact maximal-digit frequency (and frequency of (b−1)^L for all L ≥ 1) equal to 1 − 2^(−(1+1/r)), a root of 2^(r+1)(1 − x)^r − 1 = 0 of exact algebraic degree r; in particular −S_1^(3)(1/2) + S_2^(3)(1/2) has the cubic binary one-frequency 1 − (1/4)·4^(1/3), breaking the multiquadratic 2^k-degree ceiling of GF-272. Hence every integer algebraic degree D ≥ 2 is attained by exactly two clocks, and power spectra r^k are realized.
"""
scope = """
Paper proof (Wave I Track E reviewed per R4-EF-Sol (verdict Blocked / Major gap on commit 251e15d; repaired in commit 3e8fde5; the repaired text has not been re-reviewed)) with kernel-verified ingredients clock_eisenstein, clock_root_minpoly and clock_frequency_minpoly in NormalityChecker/IntrinsicDiscovery.lean (the Eisenstein irreducibility of X^r − 2 type polynomials and the minimal-polynomial statement for the frequency; audited in root Audit.lean). External inputs: standard Kummer radical-subgroup correspondence and unramifiedness of primes not dividing r in ℚ(ζ_r) (linear independence of real r-th roots), Bertrand's postulate (Eisenstein irreducibility of X^r − r! only). Finite certificates in scripts/phase43_automata_discrepancy_gemini.py (exact radical arithmetic replays at several degrees, 34,766 default exact checks across Tracks E and F). Exact frequencies of Euler-power coefficients (GF-290) and any normality statement for a named classical constant are not claimed; no benchmark status changes. Priority relative to Besicovitch (1940) and Boreico (2008) for the independence statement is attribution only. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.clock_eisenstein",
  "NormalityChecker.IntrinsicDiscovery.clock_root_minpoly",
  "NormalityChecker.IntrinsicDiscovery.clock_frequency_minpoly",
]
proof = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/r4-review-ef-sol.md"]
inputs = [
  "A. S. Besicovitch (1940, J. London Math. Soc.) and Boreico (2008) linear independence of real radicals via Kummer theory and cyclotomic ramification.",
  "Bertrand's postulate (Eisenstein irreducibility of X^r − r! only).",
]
computation = ["scripts/phase43_automata_discrepancy_gemini.py"]
related = ["GF-272", "GF-290", "GF-293"]

[[result]]
id = "GF-290"
title = "Undilated theta and Euler operators: minimal binary order-2 denominator 164365 for φ(−1/2)/d, an infinite order-2 family, order-3 exclusion through 10^6 and the universal Euler zero-row obstruction"
topic = "discrepancy"
status = "paper"
statement = """
(1) Half-period forcing: for the undilated Jacobi theta quotient φ(−1/2)/d with odd d and o = ord_d(2) divisible by 4, the least increment period is o/2, and any irreducible peeled core of binary normality order k ≥ 2 has v_2(ord_d(2)) ≥ max(2, ⌈(k + 1)/2⌉); in particular no denominator with v_2(ord_d(2)) = 2 attains binary normality order 4. (2) Minimal order-2 witness: among all 1 ≤ d ≤ 200,000 there is a unique denominator of binary normality order at least 2, namely d = 164365 = 5·71·463 with ord_5(2) = 4, ord_71(2) = 35, ord_463(2) = 231, o = 4620, half-period 2310, half-period drift 0 modulo d and all exact two-bit counts equal to 2,668,050 on the 10,672,200 oriented sites, resolving the composite-denominator question left open in GF-272; an infinite family of order-2 denominators follows from the same half-period mechanism. (3) Order three: every denominator of binary normality order 3 for φ(−1/2)/d, if one exists, is greater than 10^6 (candidates: 1862 through 3·10^5 and 5876 through 10^6, with 4362 closed tables; the only order-2 core hit has P·o = 10,672,200 and B = 1,333,665 versus the 1,334,025 order three would require). (4) Universal zero-row obstruction: for every nonzero integer polynomial P (of any degree), b ≥ 2 and d ≥ 3 coprime to b, the head cycle of P(D)E(1/b)/d and P(D)E(1/b)^3/d closes modulo d and the zero-head row has strictly positive asymptotic weight (at least 1/(3L) and 1/L for L = 2 lcm(d, ord_d(b))); at b = 2, d = 5 every nonzero head has exact 01-frequency 1/4 while the zero row contributes none, so f_01(P(D)E(1/2)/5; 2) < 1/4 and f_01(P(D)E(1/2)^3/5; 2) < 1/4 for every nonzero P, excluding binary order-2 normality at d = 5 (BA-139, BA-143).
"""
scope = """
Paper proof (Wave I Track E reviewed per R4-EF-Sol (verdict Blocked / Major gap on commit 251e15d; repaired in commit 3e8fde5; the repaired text has not been re-reviewed); the Wave II/III order-three exclusion from W3-Exploitation-Sol was not independently reviewed when this entry was drafted) with kernel-verified arithmetic ingredients theta_factorization, theta_multiplicative_order, theta_half_period_power, theta_half_period_drift, euler_zero_row, five_order_two_excluded and euler_five_order_two_excluded in NormalityChecker/IntrinsicDiscovery.lean (the factorization 164365 = 5·71·463, the multiplicative orders, the half-period identities and the zero-row and d = 5 exclusion lemmas; audited in root Audit.lean). Finite certificates in scripts/phase43_automata_discrepancy_gemini.py (exhaustive scan d ≤ 200,000 with 1,265 unpeelable odd cores, Euler-operator scans at d ∈ {3, 5, 9, 15}) and scripts/phase43_exploitation_sol.py (extended scan through 10^6). Exact normality orders at least 3 for undilated φ(−1/2)/d across all d, existence of an order-3 denominator beyond 10^6 and intrinsic digit laws for E(1/2)^2 and E(1/2)^4 remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.theta_factorization",
  "NormalityChecker.IntrinsicDiscovery.theta_multiplicative_order",
  "NormalityChecker.IntrinsicDiscovery.theta_half_period_power",
  "NormalityChecker.IntrinsicDiscovery.theta_half_period_drift",
  "NormalityChecker.IntrinsicDiscovery.euler_zero_row",
  "NormalityChecker.IntrinsicDiscovery.five_order_two_excluded",
  "NormalityChecker.IntrinsicDiscovery.euler_five_order_two_excluded",
]
proof = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/r4-review-ef-sol.md"]
computation = ["scripts/phase43_automata_discrepancy_gemini.py", "scripts/phase43_exploitation_sol.py"]
related = ["GF-238", "GF-254", "GF-255", "GF-256", "GF-257", "GF-272", "GF-289"]

[[result]]
id = "GF-291"
title = "Exact discrepancies of the Period-Doubling, Mephisto Waltz, Tribonacci and Baum–Sweet constants and the Sturmian plateau separation P_2 ⊊ P_3 via the algorithmic finite-depth endpoint criterion"
topic = "discrepancy"
status = "paper"
statement = """
Extending the Finite-Depth Extremal-Endpoint Principle of GF-279 to an algorithmic criterion (a uniquely ergodic subshift with injective radix map, atomless pushforward and a preimage-contraction inequality has cylinder floor m(L) ≥ b^(−(L−1)) for all L > L_0, with L_0 effectively computable): (1) Period-Doubling δ_b = Σ_{k ≥ 1} (−1)^(k−1)/(b^(2^k) − 1): m(2) = 1/3, the floor L_0 is 3 at b = 2 and 1 for b ≥ 3, the 2-adic extremizers are M_n = v_2(3n + 2) mod 2 and m_n = v_2(3n + 1) mod 2, and D_∞(δ_b; b) = 1 − (π_b(M) − π_b(m)) is a Jacobsthal Mahler series with D_∞(δ_2; 2) ∈ [0.407904180793, 0.407904180794] and D_∞(δ_3; 3) ∈ [0.637957526148, 0.637957526149]. (2) Mephisto Waltz M_b (fixed point of 0 ↦ 001, 1 ↦ 110): exact binary normality order 2 at Dim_FS = 0 (all four 2-bit words have frequency 1/4, the 3-bit frequencies are (1, 2, 1, 2, 2, 1, 2, 1)/12), and D_∞(M_b; b) = (b − 2)/(b − 1) + 2 π_b(m_MW) for every b ≥ 2. (3) Tribonacci Θ_b (b ≥ 3): D_∞ has a two-regime phase transition at b = 7, with hybrid algebraic-transcendental values at b = 3, 4, 5, 6 (enclosures 0.4725421685 (b = 3), 0.5745744774 (b = 4), 0.6315935495 (b = 5), 0.6681154052 (b = 6), each to ten digits) and the exact rational value 1 − 2/b for every b ≥ 7. (4) Baum–Sweet B_b (non-primitive degenerate boundary): D_∞(B_b; b) = 1 exactly. (5) Sturmian plateau: with P_b the set of irrational slopes α with D_∞(x_(α,b); b) = 1 − 1/b, one has P_b ⊆ P_(b′) for 2 ≤ b ≤ b′; the silver mean √2 − 1 lies in P_b for every b ≥ 2; and √3 − 1 satisfies D_∞(x_(√3−1,2); 2) > 0.515392279 > 1/2 while D_∞(x_(√3−1,b); b) = 1 − 1/b for every b ≥ 3, so P_2 ⊊ P_3 and bounded partial quotients do not force membership in P_2.
"""
scope = """
Paper proof with Finite certificates (Wave I Track F reviewed per R4-EF-Sol (verdict Blocked / Major gap on commit 251e15d; repaired in commit 3e8fde5; the repaired text has not been re-reviewed); 232 exact checks in verify_track_f1_extremal_discrepancies of scripts/phase43_automata_discrepancy_gemini.py covering finite cylinder trees at b = 2, 3, 4, depth-40 Sturmian rotation cuts, interval certificates over ℚ(ψ) for the Tribonacci root ψ and Jacobsthal prefixes). No Lean declaration is attached. External inputs: Bourke–Hitchcock–Vinodchandran (2005, Thm. 5.10) for Dim_FS = 0, and the transcendence commentary (Mahler 1929, Ferenczi–Mauduit 1997, Adamczewski–Bugeaud 2007 Thms. 1.1 and 1.3, Büchi–Bruyère in Allouche–Shallit 2003) is commentary only. Lebesgue measure and Hausdorff dimension of the binary Sturmian 1/2-plateau P_2, exact closed forms for Φ_b/d (non-uniform Fibonacci substitution) and normality of the reciprocal of each constant remain Open. Priority is provisional pending human specialist literature review. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/r4-review-ef-sol.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) for finite-state strong dimension Dim_FS = 0.",
  "B. Adamczewski and Y. Bugeaud (2007, Ann. of Math. 165, Thms 1.1 and 1.3) and the Büchi–Bruyère theorem (transcendence commentary only).",
]
computation = ["scripts/phase43_automata_discrepancy_gemini.py"]
related = ["GF-29", "GF-32", "GF-37", "GF-279", "GF-280", "GF-292"]

[[result]]
id = "GF-292"
title = "Universal fiber-holonomy equidistribution principle and the odd-denominator scaling dichotomies for Rudin–Shapiro, Period-Doubling and Mephisto Waltz constants (including the odd divisors of b ± 1)"
topic = "discrepancy"
status = "paper"
statement = """
(1) Principle: if a k-automatic sequence with atomless uniquely ergodic subshift admits a skew-product lift over a k-regular, strongly connected, aperiodic base automaton, with invertible affine edge bijections, a lifted seed loop, projected holonomy surjectivity at every reachable base state and k^K-block isolation of the carry modulo d, then for every d coprime to b the carry equidistributes uniformly modulo d independently of every finite word, giving the exact d-fold uniform tiling D_∞(x/d; b) = D_∞(x; b)/d and preservation of the exact normality order. (2) Rudin–Shapiro ρ_b: for every base b ≥ 2 and every odd d coprime to b (Fermat-order denominators included) D_∞(ρ_b/d; b) = D_∞(ρ_b; b)/d, ρ_2/d has exact binary normality order 3 for every odd d, and an explicit denominator-2 dichotomy holds. (3) Period-Doubling: D_∞(δ_b/d; b) = D_∞(δ_b; b)/d and f_1(δ_2/d; 2) = 1/2 − 1/(6d) for every odd d. (4) Mephisto Waltz: the signed series Y_b^MW = Π_{j ≥ 0}(1 + b^(−3^j) − b^(−2·3^j)) satisfies the exact zero-carry cancellation b^(3^k−1) Y_b^MW/d = m Y_(b^(3^k))^MW whenever d divides D_k^MW(b) = Π_{j<k}(b^(2·3^j) + b^(3^j) − 1) (D_1^MW(2) = 5, D_2^MW(2) = 355), so D_∞(Y_2^MW/D_k^MW(2); 2) > 1 − (2k + 2)/3^k → 1 at Dim_FS = 0; and for every odd d dividing b + 1 (including M_2/3) and every odd prime p dividing b − 1, D_∞(M_b/d; b) = D_∞(M_b; b)/d with the full tiling law and preservation of all exact orders (the cancellation factors are −1 mod d, respectively 1 mod p).
"""
scope = """
Paper proof with Finite certificates (Wave I Track F reviewed per R4-EF-Sol (verdict Blocked / Major gap on commit 251e15d; repaired in commit 3e8fde5; the repaired text has not been re-reviewed); the Wave II/III Mephisto Waltz scaling at b ≡ ±1 from W3-Exploitation-Sol was not independently reviewed when this entry was drafted) in scripts/phase43_automata_discrepancy_gemini.py and scripts/phase43_exploitation_sol.py (signed carry graphs with 4d reachable states at d = 3, 5, 9, 15, 35 and return words for seven primes in the b ≡ 1 case). The kernel-verified ingredients rudin_shapiro_constant_run_carry and rudin_shapiro_forbidden_scaled_runs in NormalityChecker/IntrinsicDiscovery.lean (for the Rudin–Shapiro bit recurrence, the parity of a constant four-bit run equals its modulo-two scaling carry, and the two forbidden scaled-run patterns cannot occur; audited in root Audit.lean) are algebraic facts about the Rudin–Shapiro sequence recorded with this entry; the holonomy, equidistribution and tiling deductions are Paper proof. External inputs: Bourke–Hitchcock–Vinodchandran (2005, Thm. 5.10) for Dim_FS = 0. The full coprime Mephisto Waltz denominator classification outside the cancellation products, the rational scaling of Φ_b/d (non-uniform Fibonacci substitution) and P_b/d for general composite d > 3 remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.rudin_shapiro_constant_run_carry",
  "NormalityChecker.IntrinsicDiscovery.rudin_shapiro_forbidden_scaled_runs",
]
proof = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/r4-review-ef-sol.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) for finite-state strong dimension Dim_FS = 0.",
]
computation = ["scripts/phase43_automata_discrepancy_gemini.py", "scripts/phase43_exploitation_sol.py"]
related = ["GF-279", "GF-280", "GF-291"]

[[result]]
id = "GF-293"
title = "All-radix two-clock Kempner–Mahler constants of every exact order, prime-power primitive-root lifting, signed, weighted and undilated Stern clocks, and the all-modulus classification of Gould's sequence"
topic = "discrepancy"
status = "paper"
statement = """
(1) All-radix Kempner–Mahler: for integers b ≥ 2 and k ≥ 1 put L = b^k, d = b^L − 1, c = 3L, let A be the base-b integer of a cyclic radix-b de Bruijn word of order k rotated to begin with 0^k, C_1 = (b − 1) A and C_2 = d − (b − 1) A. Then X_(b,k) = A/d + (C_1/d) Σ_{n ≥ 0} b^(−L c^n) + (C_2/d) Σ_{n ≥ 0} b^(−2 L c^n) is irrational with exact base-b normality order k, O_(b,k,h)(log N) word-count error, Dim_FS = 0 and D_∞(X_(b,k); b) = (1 + x_(L−1) − x_0)/L ∈ ((2 − 2/L)/L, 2/L), where the x_i are the sorted rotations of A/d. (2) Prime-power lifting: if b is a primitive root modulo p² for an odd prime p and the head sequence of K_(b,c)/p avoids 0 mod p, then for every e ≥ 1 the quotient K_(b,c)/p^e has zero polygon oscillation, exact normality order max{k : b^k divides p − 1} and D_∞ = 2/p^e; in particular K_(2,2)/37^e has binary order 2 and K_(3,2)/163^e ternary order 4. (3) Stern clocks: for H(n) = Σ_{j<n} s(j), the signed sums H_±(n) = Σ_{j<n} (−1)^j s(j) satisfy H_±(2m) = −H(m + 1) and H_±(2m + 1) = −H(m), so H_±(n) ≡ r mod d has density p_d(−r), and for every odd d ≥ 3 and k ≥ 2 the signed series (1/d) Σ (−1)^n s(n) 2^(−o n^k), o = ord_d(2), is binary simply normal of exact order 1 with discrepancy 1/d (3 ∤ d) or 5/(4d) (3 ∣ d); weighted and undilated variants are classified in the range stated in the proof. (4) Gould: for g(n) = 2^(s_2(n)) and H_G(n) = Σ_{j<n} g(j), the density of H_G(n) ≡ r mod d exists with power saving; for odd d = 3^e m with gcd(m, 6) = 1 it factors as (1/m) p_(3^e)^Gould(r mod 3^e) with p_(3^e)^Gould(r) = 2^(−e) if 3^e divides r and 1/(2^(t+2) 3^(e−1−t)) if v_3(r) = t < e.
"""
scope = """
Paper proof with Finite certificates (Wave I Track F reviewed per R4-EF-Sol (verdict Blocked / Major gap on commit 251e15d; repaired in commit 3e8fde5; the repaired text has not been re-reviewed); verify_track_f4_f5_kempner_stern_gould in scripts/phase43_automata_discrepancy_gemini.py) and kernel-verified ingredients gould_even_step, gould_odd_step, gould_commutator, gould_height_is_prefix_sum and gould_valuation in NormalityChecker/IntrinsicDiscovery.lean (the Gould recurrence steps, the commutator identity over a field with 2 and 3 invertible, and the 3-adic valuation of the prefix sum; audited in root Audit.lean). External inputs: Bourke–Hitchcock–Vinodchandran (2005, Thm. 5.10) for Dim_FS = 0, and Reznick (2008) for the non-uniformity of s(m) mod p in the collapsed weighted Stern case. Priority of the Stern and Gould density laws relative to Reznick (2008), Northshield (2022) and the Pascal-triangle literature is provisional pending human review. Undilated Stern series (1/d) Σ s(n) b^(−n^k) when ord_d(b) does not divide 4 (and odd k when ord_d(b) = 4), unconditional unboundedness of single-clock prime ternary orders and exact orders at least 3 for single-clock binary quotients remain Open; no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.gould_even_step",
  "NormalityChecker.IntrinsicDiscovery.gould_odd_step",
  "NormalityChecker.IntrinsicDiscovery.gould_commutator",
  "NormalityChecker.IntrinsicDiscovery.gould_height_is_prefix_sum",
  "NormalityChecker.IntrinsicDiscovery.gould_valuation",
]
proof = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/r4-review-ef-sol.md"]
inputs = [
  "C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) for finite-state strong dimension Dim_FS = 0.",
  "B. Reznick (2008) non-uniformity of Stern values modulo a prime (collapsed weighted case only).",
]
computation = ["scripts/phase43_automata_discrepancy_gemini.py"]
related = ["GF-01", "GF-37", "GF-277", "GF-278", "GF-292"]

[[result]]
id = "GF-294"
title = "Critical squarefree Lambert value D⁺(E∗(2); 2) ≤ 0.994137369 by directed shorter-path discrepancy transfer, O(log(w + 2)) collision-entropy gap between raw and completed digits, and cap-M mixed-radix window laws"
topic = "discrepancy"
status = "paper"
statement = """
(1) Directed discrepancy: for the critical squarefree Lambert value E∗(2) = Σ_{n ≥ 1} μ(n)²/(2^n − 1), an arrival process at m − ω(m) (since Σ_{d divides m} μ(d)² = 2^ω(m)), a nominal retained stream displaced by the large-prime count T and exact right-cut charges Λ_b = 2^(−b)(1 + M_0) + (1/2) M_b + Σ_{i=1}^{b−1} 2^(−(b−i+1)) M_i (M_i = E (T − i)_+) give the binary one-sided extreme discrepancy D⁺(E∗(2); 2) ≤ 0.994137369, improving GF-273's 0.994447110 (and the Stage 0 re-derivation 0.994440814 of GF-282). (2) Collision entropy: at every width w ≥ 0 the collision probabilities of the true packed raw residue and the completed digit block differ by a multiplicative factor at most O(w + 1), uniformly over stationary prefix limits, so the additive error of the unnormalized collision entropies is O(log(w + 2)); hence raw and completed collision-entropy rates coincide without any carry-sign assumption. (3) Reflection and short-gap tests: reflection controls with identical block sums and one upper interval testing a family of two or three short words are recorded with their plateau limitations. (4) Mixed-radix cap-M windows: for continued-fraction measures with partial quotients bounded by M, mixed-radix blocks at arbitrary respective starting positions obey a joint total-variation estimate at exponentially growing alphabet sizes, with a covering and information bound for cap-M sets.
"""
scope = """
Paper proof with Finite certificate (Wave I Tracks G, H, J reviewed per R2-DGHJT-Gemini (Sound; two minor findings recorded)) in scripts/phase43_lambert_frontiers_sol.py: path length a = 576, q = 25, L = 6, b = 32, eleven right cuts 216, 252, …, 576, a reference success probability at least 375200923/10^9 on a 2^72 grid, and an exact comparison-loss inequality; all directed recursions use integers and fractions with an embedded AST audit. The kernel-verified collision-comparison ingredient collision_slice_bound in NormalityChecker/IntrinsicDiscovery.lean (the slice-collision inequality for packed residues; audited in root Audit.lean) supports part (2). External inputs: Billingsley's prime-factor limit and Mertens' estimates. The discrepancy target 0.99, the critical carry sign κ − 1/2, a positive collision-entropy rate and positive lower frequencies for specified multi-one words remain Open; no benchmark status changes (the family BF-26 stays partial). Cross-provider AI review is not independent human peer review.
"""
lean = ["NormalityChecker.IntrinsicDiscovery.collision_slice_bound"]
proof = ["notes/phase43/w1-lambert-frontiers-sol.md", "notes/phase43/r2-review-dghjt-gemini.md"]
inputs = ["P. Billingsley (1972) prime-factor limit and F. Mertens (1874) reciprocal-prime estimates."]
computation = ["scripts/phase43_lambert_frontiers_sol.py"]
related = ["GF-228", "GF-229", "GF-253", "GF-273", "GF-274", "GF-282", "GF-295"]

[[result]]
id = "GF-295"
title = "Octal signed pricing: for every L ≥ 0 an (L + 4)-source packet of span 3L + 2 saves seven units as a whole while every proper subset saves zero"
topic = "discrepancy"
status = "paper"
statement = """
In octal signed-digit pricing, with single-unit price vectors (1, 2, 4), (6, 5, 3) for the radix-8 phases and optimal cost function octalCost, for every L ≥ 0 take one negative unit −1 at exponent 0, one negative unit −4·8^i for each 0 ≤ i < L and three negative units −4·8^L at the top. These are L + 4 separate sources of total span 3L + 2 octal digits. (1) Every subset omitting the −1 costs exactly the sum of its separate prices. (2) Appending the −1 adds six units of separate price, while its optimal joint increment is −1 precisely when the top multiplicity is three and every lower four was selected. (3) Hence the full group saves exactly seven units against the sum of separate prices while every proper subset saves zero, so no coupling restricted to a bounded number of sources can capture this saving (BA-140). (4) Signed phase convergence from true-alias factorial estimates is recorded for the H4 stretches, with the first open stretches left open.
"""
scope = """
Paper proof (Wave I Track H reviewed per R2-DGHJT-Gemini (Sound; two minor findings recorded)) with kernel-verified core: octal_cost_residue, octal_cost_optimal, octal_append_zero, octal_append_four, octal_subset_cost_state, octal_packet_saving, octal_full_packet_saves_seven and octal_digit_certificate in NormalityChecker/IntrinsicDiscovery.lean (the optimal-cost recursion, the subset-cost state, the arbitrary-length packet theorem and the local octal digit certificate; audited in root Audit.lean). Finite certificate in scripts/phase43_lambert_frontiers_sol.py. This is a pricing statement for signed-digit recoding of the Lambert series E_+(8): the octal and quaternary simple nonnormality of E_+(8), the first open signed binary stretches and exact fixed-stretch signed word laws remain Open, and no digit law or benchmark status follows. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.octal_cost_residue",
  "NormalityChecker.IntrinsicDiscovery.octal_cost_optimal",
  "NormalityChecker.IntrinsicDiscovery.octal_append_zero",
  "NormalityChecker.IntrinsicDiscovery.octal_append_four",
  "NormalityChecker.IntrinsicDiscovery.octal_subset_cost_state",
  "NormalityChecker.IntrinsicDiscovery.octal_packet_saving",
  "NormalityChecker.IntrinsicDiscovery.octal_full_packet_saves_seven",
  "NormalityChecker.IntrinsicDiscovery.octal_digit_certificate",
]
proof = ["notes/phase43/w1-lambert-frontiers-sol.md", "notes/phase43/r2-review-dghjt-gemini.md"]
computation = ["scripts/phase43_lambert_frontiers_sol.py"]
related = ["GF-231", "GF-252", "GF-274", "GF-294"]

[[result]]
id = "GF-296"
title = "Two-term discrepancy gaps for powers of lacunary series: 1 − D_N = (T^(k+1) − 2k T^k log T + O(T^k))/(N k! (log λ)^k log b) and second-order shell-rearrangement sensitivity (−4 versus −2)"
topic = "discrepancy"
status = "paper"
statement = """
(1) Fix integers a ≥ 1, b ≥ 2, k ≥ 1, the recurrence e_0 = 0, e_1 = 1, e_(j+1) = a e_j + e_(j−1), λ = (a + √(a² + 4))/2 and X = (Σ_{j ≥ 2} b^(−e_j))^k (a = 1 uses the distinct positive Fibonacci exponents and a = 2 the Pell exponents starting at 2). With T = log N and D_N(X; b) the extreme discrepancy of the fractional parts of b^n X for 0 ≤ n < N, 1 − D_N(X; b) = (T^(k+1) − 2k T^k log T + O_(a,b,k)(T^k))/(N k! (log λ)^k log b). The same formula holds for (Σ_{j ≥ 0} b^(−c^j))^k with λ = c and every integer c ≥ 2. In every case X is irrational, lies in K_b, has word frequency 1 for 0^ℓ and 0 for every other word of length ℓ, with frequency error O((1 + log N)^k/N). (2) Shell sensitivity (BA-142): the coefficient multiset in every dyadic shell of the square (Σ_{j ≥ 0} q^(2^j))² can be preserved exactly while changing the second coefficient in (1); for the rearrangement of the note evaluated at q = 1/b the coefficient −4 becomes −2, so shell counts and shell loads alone do not determine the second term even for bounded positive coefficients.
"""
scope = """
Paper proof (Wave I Protected Wildcard 1 W1-W1-Wildcard-Sol; reviewed in R1-Wildcards-S0-Gemini) with kernel-verified ingredients rearranged_shell_bounds, rearranged_shell_spacing, shell_coefficient_multiset, rearranged_shell_coverage_witness, lacunary_coefficient_bound, circular_arc_gap and shell_second_order_numerators in NormalityChecker/IntrinsicDiscovery.lean (shell bounds and spacing, the coefficient-multiset invariance, the factorial coefficient bound and the circular-arc gap; audited in root Audit.lean; the asymptotic expansion itself is Paper proof). Finite certificate in scripts/phase43_wildcard_sol.py. Membership in K_b and the leading discrepancy behavior are exact; the remainder O(T^k) is not sharpened, and the corresponding statements for non-integer-ratio exponent recurrences and for the second-order term with general positive coefficients remain Open. No benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.rearranged_shell_bounds",
  "NormalityChecker.IntrinsicDiscovery.rearranged_shell_spacing",
  "NormalityChecker.IntrinsicDiscovery.shell_coefficient_multiset",
  "NormalityChecker.IntrinsicDiscovery.rearranged_shell_coverage_witness",
  "NormalityChecker.IntrinsicDiscovery.lacunary_coefficient_bound",
  "NormalityChecker.IntrinsicDiscovery.circular_arc_gap",
  "NormalityChecker.IntrinsicDiscovery.shell_second_order_numerators",
]
proof = ["notes/phase43/w1-wildcard-sol.md", "notes/phase43/r1-review-wildcards-s0-gemini.md"]
computation = ["scripts/phase43_wildcard_sol.py"]
related = ["GF-01", "GF-02", "GF-37", "GF-278"]

[[result]]
id = "GF-297"
title = "Increment-doubling words: the digits of Σ 1/(b^(c^n) − 1) follow a prefix recursion with increment in place of complement, a counter law, carry-free tails and an exact 2-adic ruler digit frequency"
topic = "discrepancy"
status = "paper"
statement = """
For integers b, c ≥ 2 let R_(b,c) = Σ_{n ≥ 1} 1/(b^(c^n) − 1) = Σ_{u ≥ 1} ν(u) b^(−u), where ν(u) counts the n ≥ 1 with c^n dividing u. (1) Prefix recursion: the first c^k base-b digits of R_(b,c) spell an integer w_k with w_1 = 1 and w_(k+1) = (1 + B_k + … + B_k^(c−1)) w_k + 1, where B_k = b^(c^k): the length-c^(k+1) prefix is the length-c^k prefix repeated c − 1 times followed by that prefix plus one (a Thue–Morse recursion with increment in place of complement). At (b, c) = (2, 2) the prefixes are 01, 0110, 01100111, 0110011101101000, …. Equivalently, in the indexing of the Lean declarations (P_k = w_(k+1)), P_k = (b^(c^(k+1)) − 1) Σ_{i<k} 1/(b^(c^(i+1)) − 1) + 1, the actual numerator of the partial sum before the unit is added. (2) Counter law: w_k ≡ w_(k_0) + (k − k_0) mod b^(c^(k_0)); in particular w_k ≡ k mod b^c. (3) Carry-free tails: for B ≥ 16 a head at most 41/100 plus an error at most (2B − 1)/(B − 1)² cannot carry, and the first block is carry-free for B ≥ 4. (4) Frequencies: every finite-word frequency of R_(b,c) exists with error O_L(log N/√N); at (2, 2) the digit-1 frequency is p_1 = 1 − (1/2) Σ_{k ≥ 1} ν_2(w_k + 1)/2^k = 0.53701074643456627472… (an enclosure of width below 10^(−400)), a ruler series with a 2-adic shift built from the digits of the number itself. In large bases p_j(b, 2) = 2^(−(j+1)) up to about 1.25·2^(−b) (finite certificate for 3 ≤ b ≤ 16).
"""
scope = """
Paper proof (Wave I Protected Wildcard 2 W1-W2-Wildcard-Sonnet; reviewed in R1-Wildcards-S0-Gemini and the repair pass for the carry-balance proof) with kernel-verified ingredients prefix_numerator, prefix_counter, prefix_last_digit, prefix_floor_of_tail, carry_free_tail, first_block_carry_free, carry_balance and increment_prefix_recursion in NormalityChecker/IntrinsicDiscovery.lean (the numerator identity, the counter congruence, the trailing digit, the floor-of-tail step, the carry-free tail inequalities, the general carry-balance lemma and the prefix recursion; audited in root Audit.lean). Finite certificate in scripts/phase43_wildcard_sonnet.py (exact integers and fractions with an embedded AST audit). The identification of p_1 as a rigorous interval uses the verified prefix and counter laws; a closed form for p_1 and the sign structure of other digit frequencies in small bases are not claimed. No benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.prefix_numerator",
  "NormalityChecker.IntrinsicDiscovery.prefix_counter",
  "NormalityChecker.IntrinsicDiscovery.prefix_last_digit",
  "NormalityChecker.IntrinsicDiscovery.prefix_floor_of_tail",
  "NormalityChecker.IntrinsicDiscovery.carry_free_tail",
  "NormalityChecker.IntrinsicDiscovery.first_block_carry_free",
  "NormalityChecker.IntrinsicDiscovery.carry_balance",
  "NormalityChecker.IntrinsicDiscovery.increment_prefix_recursion",
]
proof = ["notes/phase43/w1-wildcard-sonnet.md", "notes/phase43/r1-review-wildcards-s0-gemini.md"]
computation = ["scripts/phase43_wildcard_sonnet.py"]
related = ["GF-01", "GF-278", "GF-298"]

[[result]]
id = "GF-298"
title = "Reciprocal Fermat constant 1 − R_(2,2): simple nonnormality with binary digit frequency 0.53701…, disjunctivity with positive limiting frequency of every word, atomless orbit measure and uniform d-fold quotient tiling with discrepancy D_∞/d"
topic = "discrepancy"
status = "paper"
statement = """
(1) Simple nonnormality: R_(b,c) is simply nonnormal for every b, c ≥ 2: the digit 0 is overweight for b ≥ 3, the digit 1 is underweight for b = 2 and c ≥ 3, and at (2, 2) the digit-1 frequency 0.53701074643456627… differs from 1/2. The reciprocal Fermat constant Σ_{n ≥ 0} 1/(2^(2^n) + 1) = 1 − R_(2,2) has the bitwise-complementary expansion, so its ones-frequency is 1 − p_1 = 0.46298925356543372528… and its finite-state dimension is zero (Dim_FS = 0 for every (b, c)). (2) Disjunctivity and limit measure: for all b, c ≥ 2 the canonical base-b expansion of R_(b,c) is disjunctive; every finite word has positive limiting frequency; the first occurrence of a word of length L ends by c^(s + b^L − 1) after any scan start, and successive certified start positions have ratio at most c; the limiting orbit measure ν_(b,c) on the base-b circle is ergodic, has full support and is atomless. (3) Quotients: for every d coprime to b, division by d gives the uniform d-fold tiling of ν_(b,c), preserves simple nonnormality and scales the limiting extreme discrepancy by 1/d, D_∞(R_(b,c)/d; b) = D_∞(R_(b,c); b)/d; at (b, c) = (2, 2) the limiting extreme discrepancy D_∞ of R_(2,2) lies strictly between 0.211787 and 0.211826 (the same bounds for 1 − R_(2,2) with its measure reflected before tiling).
"""
scope = """
Paper proof (Wave II/III W3-Exploitation-Sol, not independently reviewed when this entry was drafted because R7-Lean-Engine-Sonnet and R8-W3Exploitation-Gemini were running in parallel; the Wave I prefix recursion is GF-297, reviewed in R1-Wildcards-S0-Gemini) with kernel-verified ingredients fermat_reciprocal_finite, binary_fermat_complement_finite, nonbinary_zero_bias, binary_higher_clock_one_bias, binary_trailing_eight and binary_increment_frequency_enclosure in NormalityChecker/IntrinsicDiscovery.lean (the finite reciprocal-Fermat identity and its complement, the numerical zero and one bias inequalities and the enclosure 133/256 ≤ p ≤ 69/128 of the digit-one frequency; audited in root Audit.lean). Finite certificates in scripts/phase43_wildcard_sonnet.py and scripts/phase43_exploitation_sol.py (exact enclosures). External input: Bourke–Hitchcock–Vinodchandran (2005, Thm. 5.10) for Dim_FS = 0 only. A closed form for D_∞, the exact exponent in the waiting-time bound, and normality or non-disjunctivity statements for any classical benchmark constant are not claimed; R_(b,c) is not one of the fifty roster constants, so no benchmark status changes. Cross-provider AI review is not independent human peer review.
"""
lean = [
  "NormalityChecker.IntrinsicDiscovery.fermat_reciprocal_finite",
  "NormalityChecker.IntrinsicDiscovery.binary_fermat_complement_finite",
  "NormalityChecker.IntrinsicDiscovery.nonbinary_zero_bias",
  "NormalityChecker.IntrinsicDiscovery.binary_higher_clock_one_bias",
  "NormalityChecker.IntrinsicDiscovery.binary_trailing_eight",
  "NormalityChecker.IntrinsicDiscovery.binary_increment_frequency_enclosure",
]
proof = ["notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/w1-wildcard-sonnet.md"]
inputs = ["C. Bourke, J. M. Hitchcock and N. V. Vinodchandran (2005, Theoret. Comput. Sci. 349, Thm 5.10) for finite-state strong dimension Dim_FS = 0."]
computation = ["scripts/phase43_wildcard_sonnet.py", "scripts/phase43_exploitation_sol.py"]
related = ["GF-01", "GF-279", "GF-280", "GF-297"]

[[result]]
id = "GF-299"
title = "Offline arithmetic research engine and its Phase 43 discovery example: exact adapters, certificate replay, snapshot ingestion and schema-2 migration"
topic = "certificates"
status = "computation"
statement = """
The independent arithmetic research engine (branch development/arithmetic-research-engine, commit 40df7d5) is integrated into scripts/arithmetic_engine and scripts/arithmetic_research_engine.py with eight Phase 42 adapters for certificate generation and replay, the 24-node and crossing 13-node fixtures, rational logarithm domains over many targets, multi-clock quadratic, Euler-operator, Jacobi, Kempner–Mahler and Stern evaluators, deterministic work-unit indexing with bounded multiprocessing and checkpoints, snapshot and ingest-snapshot commands and a transactionally versioned schema 2 with migration and rollback. The Phase 43 example job (docs/engine/examples/phase43-discovery.json) runs ten inputs; at Legendre step 18 it certifies 28 distinct consecutive binary words of length 61 for ln 2 and 33 of length 100 for BC-24, verifies 97 ln 2 transitions over shifts 16 through 360, the packed level-four increment-doubling prefix 26472 with counter residue 100 modulo 256, the denominator-164365 half-period 2310 with all exact two-bit counts 2,668,050, and the binary denominator-five Euler zero-row deficit.
"""
scope = """
Finite certificate only: records that the engine and its adapters execute in exact integer and rational arithmetic (the certificate serializer rejects inexact scalar types) and pass their regression suites on finite inputs (Hail: 433 tests at integration and 469 after Wave II; the smoke benchmark passes all seven configurations at one and two workers; seventy-five additional exact mixed-clock cases agree with the Wave I reference implementation; the portal check passes). Establishes no asymptotic theorem, no digit law of any classical constant and no change of any benchmark status. The classical-constant digit laws and unsupported exceptional-prime rates remain Open. Cross-provider AI review is not independent human peer review.
"""
proof = ["notes/phase43/w1-engine-integration-sol.md", "notes/phase43/w2-engine-feedback-sol.md", "docs/engine/README.md"]
computation = ["scripts/arithmetic_research_engine.py", "scripts/arithmetic_engine/cli.py", "docs/engine/examples/phase43-discovery.json"]
related = ["GF-213", "GF-227", "GF-244", "GF-263", "GF-264", "GF-265", "GF-272", "GF-277", "GF-278", "GF-281"]
~~~~

### 4.3 Block `ba-draft` (append to `docs/atlas/barriers.toml`)

In the same edit set `record_count = 143` and `status_as_of = "Phase 43"` in `[meta]` (135 → 143) and change the `status_as_of` row of `BARRIERS_SCHEMA.md` from `Phase 42` to `Phase 43`. The atlas validator checks the count against the number of records.

~~~~toml ba-draft
[[barrier]]
id = "BA-136"
name = "Simultaneous common-translation masking of pre-clearing numerator and difference data for ln 2 approximants"
category = "information_limitation"
registry_ids = ["GF-283"]
expansion_ids = ["EA-01", "EA-42"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Binary digit savings, first-harmonic cancellation or word exclusion for shifted rational approximants of ln 2 at shifts j ≥ P, deduced from the actual reduced numerators, their odd CRT coordinates, their low binary-primary bits and the common-denominator relative numerators of a family."
blocked_mechanism = "Any argument that uses only the unit status of the numerators at denominator primes, the odd CRT coordinate, the low a_i − P binary-primary bits, exact rational differences and relative floors at shifts j ≥ P of a family of approximants (BA-127 extended from single numerators to simultaneous difference data)."
statement = "If every reduced binary depth a_i of a finite family of rationals exceeds P, translating all members by t/2^P (0 ≤ t < 2^P) changes each reduced numerator by t 2^(a_i − P) q_i, so it preserves the numerator's unit status at every denominator prime, the odd CRT coordinate, the low a_i − P binary-primary bits, all rational differences, all common-denominator relative numerators and all phases and relative floors at shifts j ≥ P, while a translated target acquires every leading P-bit word. Choosing the translation that gives one specified approximant the leading word 0^P puts its phases at shifts 0 ≤ j ≤ P − g in [0, 2^(−g)), so the harmonic mean over these shifts is within 2π 2^(−g) of one with all post-clearing and relative numeral data fixed; hence those data alone cannot enforce a saving even on nearly the whole observed prefix."
witness_or_bound = "Pure translation by t/2^P with t ranging over all 2^P residues; the first-harmonic mean e(k U/B) e(k 2^j V/L) is within 2π 2^(−g) of one on [0, P − g]. The 24-node cutoffs of reduced binary depth below 22n − 22 have upper natural density below 10^(−6) (GF-283)."
bypass_conditions = "Cancellation of the actual coupled two-factor harmonic sum, control of the real floor and carry at enough shifts (the absolute modular floor formula floor(2^j S) mod 2^s = floor((Z mod 2^s B L)/(B L)) can break the symmetry), or an infinite favorable cutoff schedule whose reduced depths avoid the exceptional density; small differences between successive approximants couple their phases but supply no distribution estimate by themselves."
evidence_level = "Paper proof"
lean_scope = "NormalityChecker.IntrinsicDiscovery.numerator_rescale, numerator_update_mod and numerator_floor_residue are kernel-verified ingredients (audited in root Audit.lean); the translation-invariance deduction and the harmonic-mean estimate are Paper proof reviewed per R3-Campaign1-Sonnet (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-intrinsic-transfer-sol.md", "notes/phase43/r3-review-campaign1-sonnet.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_intrinsic_transfer_sol.py"]

[[barrier]]
id = "BA-137"
name = "Complete-elimination barrier for iterated Cauchy–Schwarz stride differencing of full logarithm-ray heads"
category = "proof_mechanism_limitation"
registry_ids = ["GF-285"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-05", "BF-23"]
target_property = "Uniform discrepancy decay D_N(F_S; b) → 0 of the full logarithm-ray head F_S at cutoffs S growing toward S = (log N)^2, S = N^δ or the sufficient diagonal S = N."
blocked_mechanism = "m-step iterated Cauchy–Schwarz stride differencing that completely eliminates the odd modulus C(S) (C(S) dividing a product of m factors b^(v_i) − 1 with v_i ≤ X ≤ N and base error at least 1/N), which BA-128's single-modulus completion replaced."
statement = "Any m-step Cauchy–Schwarz stride-differencing scheme achieving complete elimination of C(S) with v_i ≤ X ≤ N and base error at least N^(−1) satisfies m ≥ log T_(>√S)(S)/log N, where T(S) = ord_C(b), while Cauchy–Schwarz doubling forces m ≤ log_2 log N + O(1). Consequently, by Fouvry's lower bound log T(S) ≥ c_1 S^(0.66), the scheme fails unconditionally for S ≥ C_1 ((log N) log log N)^(1/0.66), and it matches the reach S ≤ c_b (log N)(log log N)^2/(log log log N) of GF-285 within a log log log N factor conditionally on log T_(>√S)(S) ≫ S/log S."
witness_or_bound = "Threshold S = C_1 ((log N) log log N)^(1/0.66) from the Fouvry (1985) bound log T(S) ≥ c_1 S^(0.66) combined with m ≤ log_2 log N + O(1); the same threshold persists if a residual modulus of period at most N^(1/2) is completed directly."
bypass_conditions = "A genuinely non-Cauchy–Schwarz exponential-sum mechanism: direct cancellation of e(h b^n (a/C + r/p^e)) by additive or multiplicative energy without clearing C factor by factor, a bound for the actual rational-orbit discrepancy of Y_(k,w) using its exact harmonic structure, or a per-cell reduced-modulus count that saves T(S) across residue classes."
evidence_level = "Paper proof"
lean_scope = "none (Paper proof with External input: É. Fouvry, Invent. Math. 79 (1985), 383–407; the part conditional on log T_(>√S)(S) ≫ S/log S is Conditional; reviewed per R3-Campaign1-Sonnet; cross-provider AI review is not independent human peer review)"
sources = ["notes/phase43/w1-rays-remainders-gemini.md", "notes/phase43/r3-review-campaign1-sonnet.md", "scripts/phase43_rays_remainders_gemini.py", "É. Fouvry, Invent. Math. 79 (1985), 383–407"]

[[barrier]]
id = "BA-138"
name = "Universal cap-K deadline exponent K/(K−1) and cap-2 stage width-product persistence for positive dyadic partitions of ln 2"
category = "actual_restriction"
registry_ids = ["GF-287"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-23"]
target_property = "Closing deadline M_N of a positive ℤ[1/S]-partition of ln 2 with fixed finite retained support containing 2 and at most K simultaneously open groups (Ω(N) ≤ K eventually), compared with N log N or a single bank width."
blocked_mechanism = "Chronological positive partitions of ln 2 whose open-group count is bounded by a fixed K ≥ 2, including staged constructions with one marker packet per stage and maxima m_i ≥ X_i U_i."
statement = "For every fixed K ≥ 2, any positive ℤ[1/S]-partition of ln 2 with fixed finite retained support containing 2 and eventual Ω(N) ≤ K satisfies limsup_(N → ∞) M_N/(N (log_2 N)^(K/(K−1))) ≥ 1, including the constant. For cap two, any staged construction retaining minima X_(i−1) + 1, one packet per stage and maxima m_i ≥ X_i U_i with U_i → ∞ has open cap two forcing X_(i+1) + 1 ≥ m_i eventually, so M_N ≥ m_(i+1) ≥ (X_i U_i − 1) U_(i+1) at N = X_i + 1, hence the product of two bank widths persists. The exponent K/(K−1) is attained on the available bank width (GF-287)."
witness_or_bound = "Record argument on record-setting groups with minima u_i and maxima m_i: if u_(i+K) < m_i then K + 1 records are open at u_(i+K); iterating u_(i+1) ≤ (c + o(1)) u_i (log_2 u_i)^(a−1) with a = K/(K−1) contradicts m_i ≥ (1 − o(1)) u_(i+1) log_2 u_(i+1); at K = 2, N (log N)^8 (log log N)^28/(log log log N)^18 is attained along N = X_i + 1."
bypass_conditions = "Unbounded open-group count Ω(N) → ∞ (as in GF-287's single-width N (log N)^4 (log log N)^14/(log log log N)^9 deadline), growing prime support S(N), a target-conditioned partial-bank construction that lowers one actual closing scale, an interleaving that changes the assumed minima and record chronology, or an O(log p) scalar bank (which would match N (log N)^2 at cap two)."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.IntrinsicDiscovery.cap_record_spacing, cap_step_telescoping and cap_exponent_threshold are kernel-verified (record spacing under a cap, the telescoping step and the exponent-threshold equivalence) and audited in root Audit.lean; the limsup argument uses the Paper proof lower bound N(log_2 N − 2 log_2 log_2 N − O(1)) of BA-129 (External input: prime number theorem); the cap-2 persistence is Paper proof from the Wave II/III cross-track note, not independently reviewed when drafted (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-partitions-sol.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_partitions_sol.py"]

[[barrier]]
id = "BA-139"
name = "Universal polynomial Euler-operator zero-row obstruction and the d = 5 analytic exclusion of binary order-two normality"
category = "actual_restriction"
registry_ids = ["GF-290"]
expansion_ids = ["EA-18"]
benchmarks = ["BF-08", "BF-09"]
target_property = "Binary order-two normality (frequency 1/4 of the 2-bit word 01) of P(D)E(1/2)/5 and P(D)E(1/2)^3/5, and more generally order-two normality of P(D)E(1/b)/d and P(D)E(1/b)^3/d, for every nonzero integer polynomial P of any degree."
blocked_mechanism = "Integer polynomial Euler operators P(D) applied to E(1/b) or E(1/b)^3 and divided by a fixed denominator d, whose modular head cycle always closes and always contains a zero-head row."
statement = "Let b ≥ 2, d ≥ 3 coprime to b, o = ord_d(b), L = 2 lcm(d, o) and P any nonzero integer polynomial. The head cycle of P(D)E(1/b)/d and of P(D)E(1/b)^3/d closes modulo d, and the row after e_−(L) (respectively after T_(L−1)) always has head 0 mod d, so the zero row has asymptotic weight at least 1/(3L) (respectively 1/L). At b = 2, d = 5 every nonzero head has exact 01-transition frequency 1/4 on its 4-cycle {1, 2, 4, 3} while the zero row contributes no 01-transition, hence f_01(P(D)E(1/2)/5; 2) < 1/4 and f_01(P(D)E(1/2)^3/5; 2) < 1/4 for every nonzero P."
witness_or_bound = "Positive zero-row weight at least 1/(3L) or 1/L; 4-cycle {1, 2, 4, 3} with exact 01-frequency 1/4 for nonzero heads at d = 5; kernel-verified euler_zero_row, five_order_two_excluded and euler_five_order_two_excluded; finite scans at d in {3, 5, 9, 15}."
bypass_conditions = "A denominator d at which every head row, including the forced zero row, supports a uniform 2-bit law (the zero row must itself carry the same transition frequency), a different normalization (dilation, or changing the evaluation point 1/2), or restricting P(D) so that the zero head row has zero weight."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.IntrinsicDiscovery.euler_zero_row, five_order_two_excluded and euler_five_order_two_excluded are kernel-verified over polynomial rings and ZMod 5 (audited in root Audit.lean); the transfer from the closed head cycle to limiting digit frequencies is Paper proof reviewed per R4-EF-Sol (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/r4-review-ef-sol.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_automata_discrepancy_gemini.py"]

[[barrier]]
id = "BA-140"
name = "Arbitrarily-many-source octal recoding threshold: a full (L + 4)-source packet saves seven while every proper subset saves zero"
category = "proof_mechanism_limitation"
registry_ids = ["GF-295"]
expansion_ids = ["EA-15"]
benchmarks = ["BF-18", "BF-26"]
target_property = "Certified collective saving in octal signed-digit pricing of E_+(8) obtained from a bounded number of coupled negative sources."
blocked_mechanism = "Collective recoding whose saving is detected or certified by coupling at most r sources at a time, for any fixed r (extending the separate-source barrier BA-118 and the multi-block minimality BA-132)."
statement = "For every L ≥ 0 the negative units −1 (exponent 0), −4·8^i (0 ≤ i < L) and three copies of −4·8^L form L + 4 separate sources of span 3L + 2 octal digits. Every subset omitting the −1 costs exactly the sum of its separate prices; appending the −1 adds six units of separate price but its optimal joint increment is −1 exactly when the top multiplicity is three and every lower four was selected. Hence the full group saves exactly seven units while every proper subset saves zero, so for every r no analysis restricted to at most r sources detects the saving."
witness_or_bound = "Saving exactly 7 for the full (L + 4)-source packet and 0 for every proper subset, for every L ≥ 0 (kernel-verified octal_full_packet_saves_seven and octal_packet_saving)."
bypass_conditions = "Coupling all sources of a packet simultaneously (as in GF-274's collective source-disjoint saving) or a non-subset-based pricing accounting; the first open signed binary stretches and the octal classification of E_+(8) remain Open."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.IntrinsicDiscovery.octal_cost_residue, octal_cost_optimal, octal_append_zero, octal_append_four, octal_subset_cost_state, octal_packet_saving and octal_full_packet_saves_seven are kernel-verified (audited in root Audit.lean), so the packet statement is kernel-checked; its interpretation as a barrier for bounded-source coupling is Paper proof reviewed per R2-DGHJT-Gemini (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-lambert-frontiers-sol.md", "notes/phase43/r2-review-dghjt-gemini.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_lambert_frontiers_sol.py"]

[[barrier]]
id = "BA-141"
name = "Failure of collective low-dimensional cancellation to survive countable disjoint summation of four-ray groups and the linear odd-denominator wall on positive-density packings"
category = "transfer_counterexample"
registry_ids = ["GF-286"]
expansion_ids = ["EA-01"]
benchmarks = ["BC-09", "BF-05", "BF-23"]
target_property = "Inferring normality, nonnormality or finite-state dimension of a countable sum of phase-aligned four-ray groups of the ln 2 series from uniformly small finite-state dimension of every finite sub-sum and from vanishing 3-adic pole on every shared reset gap."
blocked_mechanism = "Passage from sup over K of Dim_FS of the finite sub-sums of q_k G_0 to the countable sum, and from v_3 = 0 on shared reset gaps to a bounded off-3 denominator."
statement = "For every ε > 0 the phase-aligned disjoint groups q_k G_0 (G_0 = {70, 85, 119, 170}) satisfy sup_K Dim_FS(Σ_(k ≤ K) U_(q_k G_0)) < 2ε and v_3 = 0 identically on every shared gap, yet the scalings q_k = 19^(a_k) give full binary normality (dim_FS = Dim_FS = 1) while the synchronized Mersenne scalings q_k = 2^(e_k) − 1 give dim_FS < 1/3 + ε, D⁺ ≥ λ/(4 D_0) > 0 and simple nonnormality of D_0 S_Mersenne (limsup f_0 > 2/3 − ε). Moreover every unweighted reset group contains an odd index, so the off-3 denominator is unbounded, and the positive-density phase-aligned subseries S_η(G_0) has log den_odd(Y_n) ≥ (η + o(1)) 3^r = Ω(n)."
witness_or_bound = "Dichotomy 19^(a_k) versus 2^(e_k) − 1 at fixed uniform finite-stage dimension below 2ε; density 3072/354025 of the positive integers for the disjoint packing of G_0; linear odd-denominator height Ω(n)."
bypass_conditions = "A structural hypothesis fixing the arithmetic type of the secondary denominator Q(N) (primitive-root family versus synchronized Mersenne family), a direct estimate of Dim_FS for S_η(G_0), or an exact cancellation of the off-3 poles; the distributional status of S_η(G_0) itself remains Open."
evidence_level = "Lean-supported paper proof"
lean_scope = "The 19^(a_k) collapse rests on the kernel-verified AC-04 declaration fixed_support_orbit_estimate (NormalityChecker/SmoothOrbit.lean) and the Mersenne synchronization compatibility lemma NormalityChecker.IntrinsicDiscovery.mersenne_synchronization_compatible (audited in root Audit.lean); the dimension identities use External input Bourke–Hitchcock–Vinodchandran (2005) and the Ω(n) height uses the prime number theorem; the remaining deductions are Paper proof reviewed per R3-Campaign1-Sonnet (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-rays-remainders-gemini.md", "notes/phase43/r3-review-campaign1-sonnet.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_rays_remainders_gemini.py"]

[[barrier]]
id = "BA-142"
name = "Dyadic shell counts and shell loads do not determine the second-order discrepancy term of powers of lacunary series"
category = "information_limitation"
registry_ids = ["GF-296"]
expansion_ids = ["EA-24"]
benchmarks = ["BF-21"]
target_property = "The coefficient of T^k log T in the two-term expansion 1 − D_N = (T^(k+1) − 2k T^k log T + O(T^k))/(N k! (log λ)^k log b) of the extreme discrepancy of powers of lacunary series, deduced from per-shell coefficient counts and shell loads."
blocked_mechanism = "Determining second-order discrepancy terms of powers (Σ_j q^(2^j))^k from the multiset of coefficients and the total load in each dyadic shell."
statement = "The coefficient multiset in each dyadic shell of the square (Σ_(j ≥ 0) q^(2^j))² can be preserved exactly while the second coefficient in the discrepancy expansion changes: for the rearrangement of the note, evaluated at q = 1/b, the coefficient −4 becomes −2. Hence shell counts and shell loads alone do not determine the second term, even for bounded positive coefficients."
witness_or_bound = "Explicit rearranged shells with originalShell versus rearrangedShell having the same coefficient multiset (kernel-verified shell_coefficient_multiset), shell bounds and spacing (rearranged_shell_bounds, rearranged_shell_spacing), a coverage witness and second-order numerators shell_second_order_numerators; coefficient −4 versus −2."
bypass_conditions = "Using the arrangement of coefficients inside a shell (positions, not only counts and loads), as in the exact coverage count of GF-296."
evidence_level = "Lean-supported paper proof"
lean_scope = "NormalityChecker.IntrinsicDiscovery.rearranged_shell_bounds, rearranged_shell_spacing, shell_coefficient_multiset, rearranged_shell_coverage_witness, lacunary_coefficient_bound, circular_arc_gap and shell_second_order_numerators are kernel-verified (audited in root Audit.lean); the asymptotic expansion and its comparison are Paper proof reviewed per R1-Wildcards-S0-Gemini (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-wildcard-sol.md", "notes/phase43/r1-review-wildcards-s0-gemini.md", "NormalityChecker/IntrinsicDiscovery.lean", "scripts/phase43_wildcard_sol.py"]

[[barrier]]
id = "BA-143"
name = "Valuation floor of undilated theta quotients: no denominator with v_2(ord_d(2)) = 2 attains binary normality order 4, and order three requires d above 10^6"
category = "actual_restriction"
registry_ids = ["GF-290"]
expansion_ids = ["EA-21"]
benchmarks = ["BF-09", "BF-11"]
target_property = "Exact binary normality order k ≥ 3 of the undilated Jacobi theta quotient φ(−1/2)/d for odd d."
blocked_mechanism = "Denominators d whose peeled core has binary order o = ord_d(2) with small 2-adic valuation, and single-prime-chain denominators below the exhaustively scanned range."
statement = "For the undilated quotient φ(−1/2)/d with odd d and 4 dividing o = ord_d(2), the least increment period is o/2 and any irreducible peeled core realizing binary normality order k ≥ 2 satisfies v_2(ord_d(2)) ≥ max(2, ⌈(k + 1)/2⌉); in particular no denominator with v_2(ord_d(2)) = 2 (this includes every composite built from the primes 5, 13, 29, 37, 41, 53, 61, … and arbitrary odd-order primes) attains binary normality order 4. Moreover order three forces an odd-order prime at the end of a prime-order chain and an odd number of representative rows with long runs, so every order-three denominator, if one exists, exceeds 10^6, while d = 164365 = 5·71·463 is the unique order-two denominator up to 200,000."
witness_or_bound = "Exhaustive scans: 1,265 unpeelable odd cores with 4 dividing ord_d(2) up to 200,000 (927 irreducible), and 5876 candidates with 4362 closed tables through 10^6 where the only order-two core hit has P·o = 10,672,200 and B = 1,333,665 against 1,334,025 required for order three."
bypass_conditions = "An odd denominator above 10^6 with v_2(ord_d(2)) at least 3, an odd-order prime terminating an even-order prime chain and the required odd run parity, or a dilated quotient φ(−2^(−h))/d (minimal odd denominators 5, 15, 255 for orders 2, 3, 4 in a free-numerator family, per GF-272)."
evidence_level = "Paper proof"
lean_scope = "none for the valuation floor and the order-three exclusion (Paper proof with Finite certificates in scripts/phase43_automata_discrepancy_gemini.py and scripts/phase43_exploitation_sol.py; the order-three exclusion was not independently reviewed when drafted); the factorization 164365 = 5·71·463 and the order and half-period arithmetic are kernel-verified in NormalityChecker.IntrinsicDiscovery.theta_factorization, theta_multiplicative_order, theta_half_period_power and theta_half_period_drift (cross-provider AI review is not independent human peer review)."
sources = ["notes/phase43/w1-automata-discrepancy-gemini.md", "notes/phase43/w3-cross-track-exploitation-sol.md", "notes/phase43/r4-review-ef-sol.md", "NormalityChecker/IntrinsicDiscovery.lean"]
~~~~

### 4.4 Phase 38 inventory: `coverage-manifest.toml` rows and header

Append the rows below and set the header to `total = 479`, `count_representation_synthesis = 132` (124 + 8), `count_transfer_tool = 90` (86 + 4), `count_cancellation_rationalization = 65` (64 + 1), `count_limitation = 69` (67 + 2), `count_target_constant = 119` (116 + 3), `count_not_presently_relevant = 4` (unchanged). `scripts/phase38_validate_inventory.py` hard-codes the registry size (`!= 461` and the message `expects 461`); both occurrences become 479 in the same commit.

~~~~toml manifest-rows
[[entry]]
id = "GF-282"
category = "representation_synthesis"
reason = "Stage 0 audit: elementary PNT-free joint prime-power bank O(L^(4S+3) l^2), elementary scalar bank and N (log N)^7 (log log N)^2 deadline, Breuillard-Varju Proposition 24 citation, independent 0.994440814 certificate"

[[entry]]
id = "GF-283"
category = "transfer_tool"
reason = "Exact pre-clearing numerator recurrences, common-translation masking of simultaneous difference data (BA-136) and density below 10^-6 of low-depth 24-node cutoffs"

[[entry]]
id = "GF-284"
category = "target_constant"
reason = "Classical Legendre digit windows W_post > 1.27 log_2 q_n (ln 2) and 1.136 log_2 q_n (BC-24) in every prime-power radix, linear distinct-word counts, reciprocal Fibonacci quadratic windows, finite transition certificates"

[[entry]]
id = "GF-285"
category = "transfer_tool"
reason = "Growing normal heads of the logarithm rays: active-prefix zero valuation, power-saving uniformity to S near (log N)(log log N)^2/log log log N, smooth sub-heads and the stride-differencing ceiling (BA-137)"

[[entry]]
id = "GF-286"
category = "cancellation_rationalization"
reason = "Countable four-ray collective-cancellation dichotomy (19^a full normality versus Mersenne simple nonnormality), phase-aligned positive-density packing and native ternary four-ray family (BA-141)"

[[entry]]
id = "GF-287"
category = "representation_synthesis"
reason = "Sharpened dyadic ln 2 deadline N (log N)^4 (log log N)^14/(log log log N)^9, small-order and joint prime-power banks, and the cap-K Pareto schedule with necessary exponent K/(K-1) (BA-138)"

[[entry]]
id = "GF-288"
category = "representation_synthesis"
reason = "Sharp reduced-depth drop (1 - o(1)) log_2 M_G with 29-atom packet, positive dissections of unsplit BC-26 Taylor and mixed BBP rows, and higher polylogarithmic common groups"

[[entry]]
id = "GF-289"
category = "representation_synthesis"
reason = "Universal mixed-degree multi-clock algebraic digit-frequency theorem and realization of every algebraic degree D >= 2 by two clocks"

[[entry]]
id = "GF-290"
category = "limitation"
reason = "Minimal undilated theta order-2 denominator 164365, valuation floor and order-3 exclusion through 10^6, and universal Euler zero-row obstruction with d = 5 exclusion (BA-139, BA-143)"

[[entry]]
id = "GF-291"
category = "transfer_tool"
reason = "Algorithmic finite-depth endpoint criterion with exact discrepancies of Period-Doubling, Mephisto Waltz, Tribonacci and Baum-Sweet constants and Sturmian plateau separation P_2 strictly inside P_3"

[[entry]]
id = "GF-292"
category = "transfer_tool"
reason = "Universal fiber-holonomy equidistribution principle and odd-denominator scaling dichotomies for Rudin-Shapiro, Period-Doubling and Mephisto Waltz constants"

[[entry]]
id = "GF-293"
category = "representation_synthesis"
reason = "All-radix two-clock Kempner-Mahler constants of every order, prime-power lifting, signed weighted and undilated Stern clocks, and all-modulus Gould sequence classification"

[[entry]]
id = "GF-294"
category = "target_constant"
reason = "Critical squarefree Lambert D^+(E*(2); 2) <= 0.994137369, O(log(w+2)) raw-versus-completed collision-entropy gap and cap-M mixed-radix window laws"

[[entry]]
id = "GF-295"
category = "limitation"
reason = "Octal signed pricing packet of L + 4 sources saving seven while every proper subset saves zero (BA-140)"

[[entry]]
id = "GF-296"
category = "representation_synthesis"
reason = "Two-term lacunary-power discrepancy law and dyadic shell-rearrangement sensitivity of the second-order term (BA-142)"

[[entry]]
id = "GF-297"
category = "representation_synthesis"
reason = "Increment-doubling prefix recursion, counter law, carry-free tails and exact 2-adic ruler digit frequency for the sum of 1/(b^(c^n) - 1)"

[[entry]]
id = "GF-298"
category = "target_constant"
reason = "Reciprocal Fermat constant 1 - R_(2,2): simple nonnormality, disjunctivity with positive word frequencies, atomless measure and d-fold quotient tiling with D_inf / d"

[[entry]]
id = "GF-299"
category = "representation_synthesis"
reason = "Offline arithmetic research engine integration: exact adapters, certificate replay, snapshot ingestion, schema-2 migration and the Phase 43 discovery example"
~~~~

### 4.5 Phase 38 inventory: `representation-graph.json` additions

Append the 13 nodes to `nodes` and the 12 edges to `edges`; the `meta` block is unchanged. **Do not give the new increment-doubling node a template kind.** A first draft used `nonnormal_template`; the synthesis tool `scripts/representation_synthesis.py` builds its catalogue from every template node and needs a `quantifier` field and an entry in its `TEMPLATE_RADICES` table, so fifteen tests of `test_representation_synthesis.py` failed with `KeyError`. The node is a `transfer_theorem` (`TT-` prefix, like the existing `TT-ST28-POWER-SAVING`), which the tool ignores. Promoting it to a real template is a code change for a later phase.

~~~~json graph-patch
{
  "nodes": [
    {
      "id": "H-OPEN-P43-LEGENDRE-COUPLING",
      "kind": "hypothesis",
      "label": "coupling of the Legendre-orbit or ray-head orbit to the actual ln 2 orbit within o(1) on all but o(N) of ...",
      "status": "open",
      "statement": "coupling of the orbit of a Legendre approximant or of a growing ray head F_S to the actual binary orbit of ln 2 on a common guarded window, within o(1) on all but o(N) of the N sampled shifts (GF-284); the omitted-ray tail 2^(v-m)/m is too large at shifts comparable to N"
    },
    {
      "id": "TT-P43-LEGENDRE-WINDOW",
      "kind": "transfer_theorem",
      "label": "Local digit theorem from graded rational approximation: positive post-clearing slack W_post > 1.27 log_2 q_n (ln 2) forces linearly many distinct words in a moving block",
      "registry_ids": [
        "GF-283",
        "GF-284"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ]
    },
    {
      "id": "TT-P43-GROWING-HEAD",
      "kind": "transfer_theorem",
      "label": "Growing normal heads of the logarithm rays: power-saving uniformity to S ≤ c_b (log N)(log log N)^2/log log log N, smooth sub-heads and the four-ray collective-cancellation dichotomy",
      "registry_ids": [
        "GF-285",
        "GF-286"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-05",
        "BF-23"
      ]
    },
    {
      "id": "K-RECIP-FERMAT",
      "kind": "classical_constant",
      "label": "Reciprocal Fermat constant Σ 1/(2^(2^n) + 1) = 1 − R_(2,2) with R_(b,c) = Σ 1/(b^(c^n) − 1)",
      "benchmarks": []
    },
    {
      "id": "TT-P43-INCREMENT-DOUBLING",
      "kind": "transfer_theorem",
      "label": "Increment-doubling words: simple nonnormality, disjunctivity with positive word frequencies, atomless orbit measure and uniform d-fold quotient tiling of R_(b,c)",
      "registry_ids": [
        "GF-297",
        "GF-298"
      ],
      "expansion_ids": [],
      "benchmarks": []
    },
    {
      "id": "BA-136",
      "kind": "barrier",
      "label": "Simultaneous common-translation masking of pre-clearing numerator and difference data for ln 2 approximants",
      "registry_ids": [
        "GF-283"
      ],
      "expansion_ids": [
        "EA-01",
        "EA-42"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "atlas_id": "BA-136",
      "category": "information_limitation",
      "blocked_property": "Binary digit savings, first-harmonic cancellation or word exclusion for shifted rational approximants of ln 2 at shifts j ≥ P, deduced from the actual reduced numerators, their odd CRT coordinates, their low binary-primary bits and the common-denominator relative numerators of a family.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "BA-137",
      "kind": "barrier",
      "label": "Complete-elimination barrier for iterated Cauchy–Schwarz stride differencing of full logarithm-ray heads",
      "registry_ids": [
        "GF-285"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-05",
        "BF-23"
      ],
      "atlas_id": "BA-137",
      "category": "proof_mechanism_limitation",
      "blocked_property": "Uniform discrepancy decay D_N(F_S; b) → 0 of the full logarithm-ray head F_S at cutoffs S growing toward S = (log N)^2, S = N^δ or the sufficient diagonal S = N.",
      "evidence_level": "Paper proof"
    },
    {
      "id": "BA-138",
      "kind": "barrier",
      "label": "Universal cap-K deadline exponent K/(K−1) and cap-2 stage width-product persistence for positive dyadic partitions of ln 2",
      "registry_ids": [
        "GF-287"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-23"
      ],
      "atlas_id": "BA-138",
      "category": "actual_restriction",
      "blocked_property": "Closing deadline M_N of a positive ℤ[1/S]-partition of ln 2 with fixed finite retained support containing 2 and at most K simultaneously open groups (Ω(N) ≤ K eventually), compared with N log N or a single bank width.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "BA-139",
      "kind": "barrier",
      "label": "Universal polynomial Euler-operator zero-row obstruction and the d = 5 analytic exclusion of binary order-two normality",
      "registry_ids": [
        "GF-290"
      ],
      "expansion_ids": [
        "EA-18"
      ],
      "benchmarks": [
        "BF-08",
        "BF-09"
      ],
      "atlas_id": "BA-139",
      "category": "actual_restriction",
      "blocked_property": "Binary order-two normality (frequency 1/4 of the 2-bit word 01) of P(D)E(1/2)/5 and P(D)E(1/2)^3/5, and more generally order-two normality of P(D)E(1/b)/d and P(D)E(1/b)^3/d, for every nonzero integer polynomial P of any degree.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "BA-140",
      "kind": "barrier",
      "label": "Arbitrarily-many-source octal recoding threshold: a full (L + 4)-source packet saves seven while every proper subset saves zero",
      "registry_ids": [
        "GF-295"
      ],
      "expansion_ids": [
        "EA-15"
      ],
      "benchmarks": [
        "BF-18",
        "BF-26"
      ],
      "atlas_id": "BA-140",
      "category": "proof_mechanism_limitation",
      "blocked_property": "Certified collective saving in octal signed-digit pricing of E_+(8) obtained from a bounded number of coupled negative sources.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "BA-141",
      "kind": "barrier",
      "label": "Failure of collective low-dimensional cancellation to survive countable disjoint summation of four-ray groups and the linear odd-denominator wall on positive-density packings",
      "registry_ids": [
        "GF-286"
      ],
      "expansion_ids": [
        "EA-01"
      ],
      "benchmarks": [
        "BC-09",
        "BF-05",
        "BF-23"
      ],
      "atlas_id": "BA-141",
      "category": "transfer_counterexample",
      "blocked_property": "Inferring normality, nonnormality or finite-state dimension of a countable sum of phase-aligned four-ray groups of the ln 2 series from uniformly small finite-state dimension of every finite sub-sum and from vanishing 3-adic pole on every shared reset gap.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "BA-142",
      "kind": "barrier",
      "label": "Dyadic shell counts and shell loads do not determine the second-order discrepancy term of powers of lacunary series",
      "registry_ids": [
        "GF-296"
      ],
      "expansion_ids": [
        "EA-24"
      ],
      "benchmarks": [
        "BF-21"
      ],
      "atlas_id": "BA-142",
      "category": "information_limitation",
      "blocked_property": "The coefficient of T^k log T in the two-term expansion 1 − D_N = (T^(k+1) − 2k T^k log T + O(T^k))/(N k! (log λ)^k log b) of the extreme discrepancy of powers of lacunary series, deduced from per-shell coefficient counts and shell loads.",
      "evidence_level": "Lean-supported paper proof"
    },
    {
      "id": "BA-143",
      "kind": "barrier",
      "label": "Valuation floor of undilated theta quotients: no denominator with v_2(ord_d(2)) = 2 attains binary normality order 4, and order three requires d above 10^6",
      "registry_ids": [
        "GF-290"
      ],
      "expansion_ids": [
        "EA-21"
      ],
      "benchmarks": [
        "BF-09",
        "BF-11"
      ],
      "atlas_id": "BA-143",
      "category": "actual_restriction",
      "blocked_property": "Exact binary normality order k ≥ 3 of the undilated Jacobi theta quotient φ(−1/2)/d for odd d.",
      "evidence_level": "Paper proof"
    }
  ],
  "edges": [
    {
      "id": "E-0505",
      "source": "K-LN2",
      "target": "TT-P43-LEGENDRE-WINDOW",
      "edge_type": "asymptotic_comparison",
      "property": "word_frequency",
      "source_ids": [
        "GF-283",
        "GF-284"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-OPEN-P43-LEGENDRE-COUPLING"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "Classical Legendre approximants give W_post > 1.27 log_2 q_n and linearly many distinct post-clearing words; missing obligation: coupling of the approximant orbit to the actual ln 2 orbit on a common guarded window"
    },
    {
      "id": "E-0506",
      "source": "K-LN2",
      "target": "TT-P43-GROWING-HEAD",
      "edge_type": "asymptotic_comparison",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-285",
        "GF-286"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [
        "H-OPEN-RAY-TAIL"
      ],
      "status": "route_gap",
      "evidence_level": "Open",
      "description": "Growing-head uniformity S ≤ c_b (log N)(log log N)^2/log log log N; missing obligation: uniform absolute-tail transfer from the finite head to the infinite ln 2 sum"
    },
    {
      "id": "E-0507",
      "source": "K-RECIP-FERMAT",
      "target": "TT-P43-INCREMENT-DOUBLING",
      "edge_type": "sufficient_implication",
      "property": "simple_nonnormality",
      "source_ids": [
        "GF-297",
        "GF-298"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "Increment-doubling prefix and counter laws give the digit-1 frequency 0.53701074643456627... and simple nonnormality of R_(b,c) and its complement 1 − R_(2,2)"
    },
    {
      "id": "E-0508",
      "source": "K-RECIP-FERMAT",
      "target": "TT-P43-INCREMENT-DOUBLING",
      "edge_type": "sufficient_implication",
      "property": "disjunctivity",
      "source_ids": [
        "GF-298"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "established",
      "evidence_level": "Paper proof",
      "description": "Waiting-time formula c^(s + b^L − 1) gives disjunctivity, positive limiting frequency of every word and an atomless orbit measure for R_(b,c) and 1 − R_(2,2)"
    },
    {
      "id": "E-0509",
      "source": "BA-136",
      "target": "EA-42",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-283",
        "BA-136"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Simultaneous common-translation masking of pre-clearing numerator and difference data for ln 2 approximants",
      "blocked_property": "Binary digit savings, first-harmonic cancellation or word exclusion for shifted rational approximants of ln 2 at shifts j ≥ P, deduced from the actual reduced numerators, their odd CRT coordinates, their low binary-primary bits and the common-denominator relative numerators of a family."
    },
    {
      "id": "E-0510",
      "source": "BA-137",
      "target": "TT-P43-GROWING-HEAD",
      "edge_type": "obstruction",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-285",
        "BA-137"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Complete-elimination barrier for iterated Cauchy–Schwarz stride differencing of full logarithm-ray heads",
      "blocked_property": "Uniform discrepancy decay D_N(F_S; b) → 0 of the full logarithm-ray head F_S at cutoffs S growing toward S = (log N)^2, S = N^δ or the sufficient diagonal S = N."
    },
    {
      "id": "E-0511",
      "source": "BA-138",
      "target": "EA-01",
      "edge_type": "obstruction",
      "property": "effective_rate",
      "source_ids": [
        "GF-287",
        "BA-138"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Universal cap-K deadline exponent K/(K−1) and cap-2 stage width-product persistence for positive dyadic partitions of ln 2",
      "blocked_property": "Closing deadline M_N of a positive ℤ[1/S]-partition of ln 2 with fixed finite retained support containing 2 and at most K simultaneously open groups (Ω(N) ≤ K eventually), compared with N log N or a single bank width."
    },
    {
      "id": "E-0512",
      "source": "BA-139",
      "target": "EA-18",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-290",
        "BA-139"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Universal polynomial Euler-operator zero-row obstruction and the d = 5 analytic exclusion of binary order-two normality",
      "blocked_property": "Binary order-two normality (frequency 1/4 of the 2-bit word 01) of P(D)E(1/2)/5 and P(D)E(1/2)^3/5, and more generally order-two normality of P(D)E(1/b)/d and P(D)E(1/b)^3/d, for every nonzero integer polynomial P of any degree."
    },
    {
      "id": "E-0513",
      "source": "BA-140",
      "target": "EA-15",
      "edge_type": "obstruction",
      "property": "any",
      "source_ids": [
        "GF-295",
        "BA-140"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Arbitrarily-many-source octal recoding threshold: a full (L + 4)-source packet saves seven while every proper subset saves zero",
      "blocked_property": "Certified collective saving in octal signed-digit pricing of E_+(8) obtained from a bounded number of coupled negative sources."
    },
    {
      "id": "E-0514",
      "source": "BA-141",
      "target": "TT-P43-GROWING-HEAD",
      "edge_type": "obstruction",
      "property": "exact_dimension",
      "source_ids": [
        "GF-286",
        "BA-141"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Failure of collective low-dimensional cancellation to survive countable disjoint summation of four-ray groups and the linear odd-denominator wall on positive-density packings",
      "blocked_property": "Inferring normality, nonnormality or finite-state dimension of a countable sum of phase-aligned four-ray groups of the ln 2 series from uniformly small finite-state dimension of every finite sub-sum and from vanishing 3-adic pole on every shared reset gap."
    },
    {
      "id": "E-0515",
      "source": "BA-142",
      "target": "EA-24",
      "edge_type": "obstruction",
      "property": "discrepancy_lt1",
      "source_ids": [
        "GF-296",
        "BA-142"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Lean-supported paper proof",
      "description": "Dyadic shell counts and shell loads do not determine the second-order discrepancy term of powers of lacunary series",
      "blocked_property": "The coefficient of T^k log T in the two-term expansion 1 − D_N = (T^(k+1) − 2k T^k log T + O(T^k))/(N k! (log λ)^k log b) of the extreme discrepancy of powers of lacunary series, deduced from per-shell coefficient counts and shell loads."
    },
    {
      "id": "E-0516",
      "source": "BA-143",
      "target": "EA-21",
      "edge_type": "obstruction",
      "property": "word_frequency",
      "source_ids": [
        "GF-290",
        "BA-143"
      ],
      "required_hypotheses": [],
      "missing_hypotheses": [],
      "status": "blocked",
      "evidence_level": "Paper proof",
      "description": "Valuation floor of undilated theta quotients: no denominator with v_2(ord_d(2)) = 2 attains binary normality order 4, and order three requires d above 10^6",
      "blocked_property": "Exact binary normality order k ≥ 3 of the undilated Jacobi theta quotient φ(−1/2)/d for odd d."
    }
  ]
}
~~~~

### 4.6 Wave IV application order

1. **Lean gate on Hail:** `lake build`, `lake env lean Audit.lean`, `lake env leanchecker NormalityChecker.IntrinsicDiscovery` and the standard-axiom sweep. Fix or downgrade any failing theorem (§1.2). Read R7 and R8.
2. Append GF-282 to GF-299 and apply the §2.1 to §2.3 edits in one commit to `docs/registry/GF.toml`.
3. Append BA-136 to BA-143; update `record_count`, `status_as_of` and `BARRIERS_SCHEMA.md`.
4. Apply the §3 benchmark edits and the `status_as_of` change in both benchmark files.
5. Update `coverage-manifest.toml`, `representation-graph.json` and the 461 → 479 constant.
6. Apply the §2.4 to §2.6 glossary, workflow, tools and test edits.
7. `python3 scripts/site.py glossary-doc`, `python3 scripts/site.py tools-doc`, `python3 scripts/portal.py build`, then `python3 scripts/figures/build.py` (the proof-dependency map is generated from the registry and goes stale when it grows; edit the generator, never the SVG). On Windows set `PYTHONUTF8=1`: without it the figure check crashes on a decode error and `portal.py check` can report success without having checked the figures.
8. `python3 scripts/portal.py check --strict`, `python3 -B scripts/phase29_constraint_synthesis.py`, `python3 -B scripts/phase38_validate_inventory.py`, the full unit-test suite and `site.py build --strict` on Hail.
9. `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` after `lake build`, to refresh `docs/data/declarations.json` and `docs/theorems.md`; the 67 index warnings disappear.
10. Hand-edit the prose files of §2.8.
11. Leave manuscripts, `papers/manifest.toml`, release tags and `metadata.toml` files untouched (publication-wave immutability); the new identifiers do not change any `registry_ids` list in a manuscript.
12. Bring `assignment-manifest.toml` (statuses still `planned`) and the ledger's progress log up to date.
13. Commit as the repository owner identity; state in the commit message that review is cross-provider only.

## 5. Verification

The harness below is the exact script that produced the results in §5.1. It exports `HEAD` into a temporary directory outside the repository, applies every machine-readable block of this note, runs the validators on that copy, deletes the copy and writes nothing in the worktree. Run it from any directory after saving it as `verify_blueprint.py`:

`python -B verify_blueprint.py notes/phase43/w3-synthesis-registry-blueprint-gemini.md <repo-root> [--full-tests]`

~~~~python harness
#!/usr/bin/env python3
"""Self-check for notes/phase43/w3-synthesis-registry-blueprint-gemini.md.

Usage (from any directory):  python -B verify_blueprint.py <path-to-note> <repo-root> [--full-tests]

The script never writes inside <repo-root>. It exports the committed tree (git archive HEAD) into a temporary
directory, applies every machine-readable block of the note to that copy and runs the repository's own validators
on the result. The temporary directory is deleted at the end. Exit status 0 means every check passed.
"""
import warnings; warnings.simplefilter('ignore')
import io, json, os, pathlib, re, shutil, subprocess, sys, tarfile, tempfile, tomllib

NOTE = pathlib.Path(sys.argv[1]).resolve()
REPO = pathlib.Path(sys.argv[2]).resolve()
FULL = "--full-tests" in sys.argv
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
FAILS = []


def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


def blocks(text):
    """Fenced blocks whose info string is '<lang> <name>' (four-tilde fences)."""
    out = {}
    for m in re.finditer(r"^~~~~(\w+) ([a-z0-9-]+)\n(.*?)\n~~~~$", text, re.M | re.S):
        out[m.group(2)] = m.group(3)
    return out


def run(cmd, cwd, ok_codes=(0,)):
    p = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode in ok_codes, (p.stdout + p.stderr)


def main():
    text = NOTE.read_text(encoding="utf-8")
    B = blocks(text)
    need = ["gf-draft", "ba-draft", "manifest-rows", "graph-patch", "bench-edits", "precision-edits"]
    check("note carries all machine-readable blocks", all(k in B for k in need), ", ".join(k for k in need if k not in B))
    # 1. tomllib / json parse, no floats
    gf = tomllib.loads(B["gf-draft"])["result"]
    ba = tomllib.loads(B["ba-draft"])["barrier"]
    mr = tomllib.loads(B["manifest-rows"])["entry"]
    gp = json.loads(B["graph-patch"], parse_float=lambda s: (_ for _ in ()).throw(ValueError("float " + s)))
    check("GF draft parses (tomllib), ids GF-282..GF-299 sequential", [e["id"] for e in gf] == ["GF-%d" % i for i in range(282, 300)])
    check("BA draft parses (tomllib), ids BA-136..BA-143 sequential", [e["id"] for e in ba] == ["BA-%d" % i for i in range(136, 144)])
    check("manifest rows parse and cover exactly the GF draft", [e["id"] for e in mr] == [e["id"] for e in gf])
    check("graph patch parses with no float literal", len(gp["nodes"]) == 13 and len(gp["edges"]) == 12)
    check("no backslash in GF/BA draft text", "\\" not in B["gf-draft"] and "\\" not in B["ba-draft"])

    tmp = pathlib.Path(tempfile.mkdtemp(prefix="w3blueprint_"))
    try:
        data = subprocess.run(["git", "archive", "HEAD", "--format=tar"], cwd=REPO, capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            tf.extractall(tmp)  # noqa
        rd = lambda p: (tmp / p).read_text(encoding="utf-8")
        wr = lambda p, s: (tmp / p).write_text(s, encoding="utf-8", newline="\n")
        # 2. apply drafts
        cur = rd("docs/registry/GF.toml").rstrip("\n") + "\n\n"
        wr("docs/registry/GF.toml", cur + B["gf-draft"].strip("\n") + "\n")
        cur = rd("docs/atlas/barriers.toml")
        assert cur.count("record_count = 135") == 1 and cur.count('status_as_of = "Phase 42"') == 1
        cur = cur.replace("record_count = 135", "record_count = 143").replace('status_as_of = "Phase 42"', 'status_as_of = "Phase 43"')
        wr("docs/atlas/barriers.toml", cur.rstrip("\n") + "\n\n" + B["ba-draft"].strip("\n") + "\n")
        sc = rd("docs/atlas/BARRIERS_SCHEMA.md")
        assert sc.count("| `Phase 42` |") == 1
        wr("docs/atlas/BARRIERS_SCHEMA.md", sc.replace("| `Phase 42` |", "| `Phase 43` |"))
        man = rd("notes/phase38/coverage-manifest.toml")
        for a, b in {"total = 461": "total = 479", "count_representation_synthesis = 124": "count_representation_synthesis = 132",
                     "count_transfer_tool = 86": "count_transfer_tool = 90",
                     "count_cancellation_rationalization = 64": "count_cancellation_rationalization = 65",
                     "count_limitation = 67": "count_limitation = 69", "count_target_constant = 116": "count_target_constant = 119"}.items():
            assert man.count(a) == 1, a
            man = man.replace(a, b)
        wr("notes/phase38/coverage-manifest.toml", man.rstrip("\n") + "\n\n" + B["manifest-rows"].strip("\n") + "\n")
        g = json.loads(rd("notes/phase38/representation-graph.json"))
        g["nodes"].extend(gp["nodes"])
        g["edges"].extend(gp["edges"])
        wr("notes/phase38/representation-graph.json", json.dumps(g, ensure_ascii=False, indent=2) + "\n")
        v = rd("scripts/phase38_validate_inventory.py")
        assert v.count("!= 461") == 1 and v.count("expects 461") == 1
        wr("scripts/phase38_validate_inventory.py", v.replace("!= 461", "!= 479").replace("expects 461", "expects 479"))
        # 3. benchmark edits (record-scoped)
        ns = {}
        exec(B["bench-edits"], ns)
        files = {}
        for f, rid, kind, field, *rest in ns["OPS"]:
            s = files.get(f) or rd(f)
            m = re.search(r'^id = "%s"$' % re.escape(rid), s, re.M)
            assert m, rid
            nxt = re.search(r"^\[\[", s[m.end():], re.M)
            end = m.end() + (nxt.start() if nxt else len(s) - m.end())
            block = s[m.start():end]
            lm = re.search(r"^%s = (.*)$" % field, block, re.M)
            assert lm, (rid, field)
            line = lm.group(0)
            if kind == "ids":
                cur_ids = re.findall(r'"([^"]+)"', re.fullmatch(r"%s = \[(.*)\]" % field, line).group(1))
                assert not set(rest[0]) & set(cur_ids), (rid, "duplicate id")
                new = '%s = [%s]' % (field, ", ".join('"%s"' % x for x in cur_ids + rest[0]))
            elif kind == "text":
                assert '"' not in rest[0] and line.endswith('"')
                new = line[:-1] + rest[0] + '"'
            else:
                assert line.count(rest[0]) == 1, (rid, rest[0])
                new = line.replace(rest[0], rest[1])
            s = s[:m.start()] + block.replace(line, new) + s[end:]
            files[f] = s
        for f, s in files.items():
            assert s.count('status_as_of = "Phase 42"') == 1
            wr(f, s.replace('status_as_of = "Phase 42"', 'status_as_of = "Phase 43"'))
        # 4. precision edits (+ tools block)
        ns = {}
        exec(B["precision-edits"], ns)
        cache = {}
        for f, scope, old, new in ns["EDITS"]:
            s = cache.get(f) or rd(f)
            if scope is None:
                assert s.count(old) == 1, (f, old[:50])
                s = s.replace(old, new)
            else:
                kind, key = scope
                pat, hdr = (r'^id = "%s"$' % re.escape(key), "result") if kind == "GF" else (r'^slug = "%s"$' % re.escape(key), "term")
                m = re.search(pat, s, re.M)
                assert m, scope
                nxt = re.search(r"^\[\[", s[m.end():], re.M)
                end = m.end() + (nxt.start() if nxt else len(s) - m.end())
                blk = s[m.start():end]
                assert blk.count(old) == 1, (f, scope, old[:50])
                s = s[:m.start()] + blk.replace(old, new) + s[end:]
            cache[f] = s
        s = rd("docs/data/tools.toml")
        assert s.count(ns["TOOLS_ANCHOR"]) == 1
        cache["docs/data/tools.toml"] = s.replace(ns["TOOLS_ANCHOR"], ns["TOOLS_BLOCK"] + ns["TOOLS_ANCHOR"])
        for f, s in cache.items():
            wr(f, s)
        check("every drop-in block applied to a clean export of HEAD", True)

        # 5. 67/67 theorem partition
        audit = rd("Audit.lean").splitlines()
        auth, gen, mode = [], [], None
        for l in audit:
            if "Phase 43 IntrinsicDiscovery theorems" in l:
                mode = auth
            elif "generated by Lean for Phase 43" in l:
                mode = gen
            elif l.startswith("-- Phase 41"):
                mode = None
            elif mode is not None and l.startswith("#print axioms NormalityChecker.IntrinsicDiscovery."):
                mode.append(l.split("IntrinsicDiscovery.")[1])
        src = rd("NormalityChecker/IntrinsicDiscovery.lean")
        thms = re.findall(r"^theorem\s+([A-Za-z0-9_.']+)", src, re.M)
        owner, dups = {}, []
        for e in gf:
            for d in e.get("lean", []):
                n = d.split("IntrinsicDiscovery.")[1]
                if n in owner:
                    dups.append(n)
                owner[n] = e["id"]
        check("Audit.lean lists 67 authored + 14 generated Phase 43 declarations", (len(auth), len(gen)) == (67, 14), "%d + %d" % (len(auth), len(gen)))
        check("IntrinsicDiscovery.lean has 67 theorems, all in the authored audit list", len(thms) == 67 and set(thms) == set(auth))
        check("GF draft assigns each of the 67 theorems exactly once", set(owner) == set(auth) and not dups and len(owner) == 67, "assigned %d" % len(owner))
        bad = [t for t in ("sorry", "native_decide", "admit") if re.search(r"\b%s\b" % t, src)] + (["axiom"] if re.search(r"^axiom\b", src, re.M) else [])
        check("static scan of IntrinsicDiscovery.lean: no sorry, axiom, native_decide or admit", not bad, str(bad))

        # 6. repository validators on the patched copy
        for label, cmd in [
            ("portal build", [sys.executable, "-B", "scripts/portal.py", "build"]),
        ]:
            ok, out = run(cmd, tmp)
            check(label, ok, out.strip().splitlines()[-1] if out.strip() else "")
        okf, outf = run([sys.executable, "-B", "scripts/figures/build.py"], tmp)
        print("INFO  figures build:", "ok" if okf else "failed (" + outf.strip().splitlines()[-1][:100] + ")")
        # does the clean export of HEAD itself pass the figure check in this environment?
        base = pathlib.Path(tempfile.mkdtemp(prefix="w3figbase_"))
        with tarfile.open(fileobj=io.BytesIO(data)) as tf:
            tf.extractall(base)
        base_fig_ok, _ = run([sys.executable, "-B", "scripts/figures/build.py", "--check"], base)
        shutil.rmtree(base, ignore_errors=True)
        for label, cmd in [("site glossary-doc", [sys.executable, "-B", "scripts/site.py", "glossary-doc"]),
                           ("site tools-doc", [sys.executable, "-B", "scripts/site.py", "tools-doc"])]:
            ok, out = run(cmd, tmp)
            check(label, ok)
        ok, out = run([sys.executable, "-B", "scripts/portal.py", "check", "--strict"], tmp)
        last = [l for l in out.splitlines() if l.startswith("Portal verified")]
        errs = [l for l in out.splitlines() if l.startswith("error")]
        if not base_fig_ok:  # pre-existing on this host (observed on Windows); not caused by the patch
            print("INFO  the clean export of HEAD already fails the figure check here; figure errors are ignored")
            errs = [l for l in errs if not l.startswith("error: figures:")]
            ok = not errs
        warns = [l for l in out.splitlines() if l.startswith("warning")]
        nres = sum(len(re.findall(r"^\[\[result\]\]", f.read_text(encoding="utf-8"), re.M)) for f in (tmp / "docs/registry").glob("*.toml"))
        check("portal check --strict (479 results, no errors)", ok and not errs and nres == 479 and (not last or "479 registered results" in last[0]),
              last[0] if last else "%d results; remaining output has no errors" % nres)
        nm = [w for w in warns if "not in the manifest" in w]
        check("only warnings: the 67 theorems awaiting the declaration-index refresh", len(warns) == len(nm) == 67, "%d warnings" % len(warns))
        for label, cmd in [("site glossary-doc --check", [sys.executable, "-B", "scripts/site.py", "glossary-doc", "--check"]),
                           ("site tools-doc --check", [sys.executable, "-B", "scripts/site.py", "tools-doc", "--check"]),
                           ("site bib --check", [sys.executable, "-B", "scripts/site.py", "bib", "--check"]),
                           ("site build --strict", [sys.executable, "-B", "scripts/site.py", "build", "--strict", "--out", str(tmp / "_site_out")]),
                           ("barrier-atlas validator (phase29)", [sys.executable, "-B", "scripts/phase29_constraint_synthesis.py"]),
                           ("Phase 38 inventory validator (479 coverage)", [sys.executable, "-B", "scripts/phase38_validate_inventory.py"]),
                           ("test_site.py (utility count 8)", [sys.executable, "-B", "scripts/test_site.py"]),
                           ("test_representation_synthesis.py (graph templates intact)", [sys.executable, "-B", "scripts/test_representation_synthesis.py"])]:
            ok, out = run(cmd, tmp)
            tail = out.strip().splitlines()[-1] if out.strip() else ""
            check(label, ok, tail[:110])
        if FULL:
            names = {}
            for tag, root in (("patched", tmp), ("baseline", None)):
                if root is None:
                    root = pathlib.Path(tempfile.mkdtemp(prefix="w3baseline_"))
                    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
                        tf.extractall(root)
                ok, out = run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"], root, ok_codes=(0, 1))
                names[tag] = {re.sub(r" \(.*", "", l) for l in out.splitlines() if re.match(r"^(FAIL|ERROR): ", l)}
                summ = [l for l in out.splitlines() if l.startswith(("Ran ", "FAILED", "OK"))]
                print("INFO  full unittest discover (%s): %s" % (tag, summ))
                if tag == "baseline":
                    shutil.rmtree(root, ignore_errors=True)
            check("full test suite: no failure or error beyond the clean-export baseline", names["patched"] <= names["baseline"],
                  str(sorted(names["patched"] - names["baseline"])))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("\nRESULT:", "ALL CHECKS PASSED" if not FAILS else "FAILED: " + "; ".join(FAILS))
    sys.exit(1 if FAILS else 0)


main()
~~~~

### 5.1 Results

Run on 3 December 2026 against `HEAD = ce70881` with this file as input (`--full-tests`). Output, verbatim apart from the temporary directory name:

```text
PASS  note carries all machine-readable blocks
PASS  GF draft parses (tomllib), ids GF-282..GF-299 sequential
PASS  BA draft parses (tomllib), ids BA-136..BA-143 sequential
PASS  manifest rows parse and cover exactly the GF draft
PASS  graph patch parses with no float literal
PASS  no backslash in GF/BA draft text
PASS  every drop-in block applied to a clean export of HEAD
PASS  Audit.lean lists 67 authored + 14 generated Phase 43 declarations  67 + 14
PASS  IntrinsicDiscovery.lean has 67 theorems, all in the authored audit list
PASS  GF draft assigns each of the 67 theorems exactly once  assigned 67
PASS  static scan of IntrinsicDiscovery.lean: no sorry, axiom, native_decide or admit  []
PASS  portal build  wrote README.md
INFO  figures build: ok
PASS  site glossary-doc
PASS  site tools-doc
INFO  the clean export of HEAD already fails the figure check here; figure errors are ignored
PASS  portal check --strict (479 results, no errors)  Portal verified: 479 registered results, 385 Markdown files, links, anchors, identifiers, topics and figures.
PASS  only warnings: the 67 theorems awaiting the declaration-index refresh  67 warnings
PASS  site glossary-doc --check  docs/glossary.md is current
PASS  site tools-doc --check  docs/tools.md is current
PASS  site bib --check  papers/BIBLIOGRAPHY.bib is current
PASS  site build --strict  Wrote 37 files to C:\Users\chaos\AppData\Local\Temp\w3blueprint_vw2efgln\_site_out
PASS  barrier-atlas validator (phase29)    TOTAL [exact] assertions: 11895 (0 floats, 0 failures, elapsed 1114 ms)
PASS  Phase 38 inventory validator (479 coverage)  OK: coverage 479/479, graph schema (411 nodes, 516 edges), identifier existence and composition checks all pas
PASS  test_site.py (utility count 8)  OK
PASS  test_representation_synthesis.py (graph templates intact)  OK
INFO  full unittest discover (patched): ['Ran 447 tests in 118.757s', 'FAILED (failures=2, errors=8, skipped=2)']
INFO  full unittest discover (baseline): ['Ran 447 tests in 84.234s', 'FAILED (failures=2, errors=8, skipped=2)']
PASS  full test suite: no failure or error beyond the clean-export baseline  []
RESULT: ALL CHECKS PASSED
```

Reading the output:

* **Partition.** `Audit.lean` lists 67 + 14 Phase 43 declarations, `IntrinsicDiscovery.lean` has 67 theorems, and each of the 67 is in exactly one `lean` list of GF-283 to GF-298.
* **Warnings.** The patched portal check emits exactly 67 warnings, each *found at … but not in the manifest*, one per new Lean theorem; they are cleared by the declaration-index refresh (Wave IV item 9). There are no other warnings and no errors.
* **Figure check.** On this Windows host the clean export of `HEAD` already fails `scripts/figures/build.py --check` (`proof-dependency-map.json` stale), so the harness ignores figure errors only in that case; after the patch `scripts/figures/build.py` runs successfully. On Hail run the figure build in Wave IV item 7 and expect a clean check.
* **Unit tests.** The full suite has 447 tests; the clean export and the patched copy fail the same 10 on this host (8 errors, 2 failures, in the engine persistence tests and a `setUpClass`, which need a git checkout or Linux). The patched copy adds no failure. Before the `TT-P43-INCREMENT-DOUBLING` correction of §4.5 the patched copy added fifteen.
* **Worktree.** With only this file added, `python -B scripts/portal.py check` in the real worktree reports `Portal verified: 461 registered results, 385 Markdown files, links, anchors, identifiers, topics and figures.` and `git diff --check` exits 0. The note lies outside the Markdown files that the portal link-checker scans, so its relative links were checked separately: 36 relative links, all resolving.


### 5.2 What the verification does not show

* The checks are mechanical: syntax, identifiers, uniqueness, schema, counts and the repository's own validators. They say nothing about whether any proof is correct.
* The Lean module was not built here (§1.2).
* The proofs behind GF-283 to GF-298 were read through the Phase 43 notes and the review notes, not re-derived. Where a note is unreviewed or a repair is not re-reviewed, the drafted `scope` says so.
* Cross-provider AI review, including this note, is not independent human peer review.
