# Phase 41 R2-Sonnet review, part 1: Astra/Sol Wave I deliverables

**Reviewer:** Claude Sonnet 5.5 (Anthropic), acting as the cross-provider review sub-agent.
**Reviewed commit:** `8a5c56fb2813c36e23e86c9645ab8cc7f9837525` on `research/phase-41-arithmetic-synthesis`.
**Review branch:** `t3/phase41-r2-astrasol-review`.

> **Scope statement.** This is a cross-provider AI review. It is **not independent human peer review** and does not upgrade any evidence label in the registry, the atlas or the benchmark suite. No benchmark status should change on the strength of this report.

## 1. Verdicts

| Deliverable | Files | Verdict |
|---|---|---|
| S0-CapTwo-Sol | `notes/phase41/s0-captwo-audit-sol.md`, `scripts/phase41_captwo_audit_sol.py` | **accept** (minor items only) |
| W1-A-Astra | `notes/phase41/w1-partitions-astra.md`, `scripts/phase41_partitions_astra.py` | **accept** (minor items only) |
| W1-BC-Astra | `notes/phase41/w1-signed-octal-binary-astra.md`, `scripts/phase41_signed_octal_binary_astra.py` | **accept with repairs** (two Moderate, evidence-statement repairs) |
| W1-DEF-Sol | `notes/phase41/w1-lambert-residues-sol.md`, `scripts/phase41_lambert_residues_sol.py` | **accept with repairs** (two Moderate, scope and rigor repairs) |

No Critical finding. I found no false theorem, no wrong constant, no failed replay and no overstated finite check. The Moderate items concern a proof step that is only sketched, plus scope and label discipline. The headline claims in each note survive as stated once the repairs below are made.

## 2. Method and evidence

Each of the four notes and four verifier scripts was read in full.

**Independent replay.** Each script ran as `python -B <script>` from the worktree and exited 0.

| Script | Output checked against the note |
|---|---|
| `phase41_captwo_audit_sol.py` | "Zero-float AST audit passed on 2364 nodes". 25,275 packing cases. Base 2: all 53 lengths through horizon 64. Base 3: all 40 through horizon 50. Base 5: all 34 through horizon 42. 127 total. |
| `phase41_partitions_astra.py` | Table rows X=1 (H=1, M=8, E=11, first=1, width=11), X=8 (H=7, banks=3, offered=12, selected=5, M=256, E=264, first=3, width=262), X=64 (H=13, banks=21, offered=152, selected=50, M=4096, E=4108, first=12, width=4097) and X=512 (H=15, banks=108, offered=1199, selected=380, M=32768, E=32783, first=71, width=32713). Carries max=2, nonzero=280 through column 512. Li₂(1/3) prefix 4 with max index 2916. |
| `phase41_signed_octal_binary_astra.py` | Flow 4: 1,000,000 digits, 33 edges, 16 states. Flow 8: 2,000,000 digits, 77 edges, 38 states. Periods 6 and 9 give 7/2. Saving > 10⁻⁴¹. Exponent ≥ 1/32. Odd-index width 4 floor 7/4, cap 1.702590924; width 5 floor 19/8, cap 2.281655249; unit cap 1.158147836. Binary ceilings 0.507045813 (14) and 0.502700256 (15). |
| `phase41_lambert_residues_sol.py` | Directed 442 ≥ 0.078988367667 giving D⁺ ≤ 0.997785627983. Carry interval [0.008214011445, 0.999820888056]. Recovery at width 134,400 with error ≤ 0.001969634163. Gap family 1 0^g 1 for g<550 at ≥ 1.9973×10⁻¹¹. Finite R8 block: N=262144, raw mean 131073/131072, 255 nonzero characters, floor ≥ 0.423263549804, mean carry 111179/262144. Cores 78107/30603/10327. |

Every headline number quoted in the four notes matches script output.

**Zero-float AST audit.** I ran my own scanner over all four scripts. W1-BC also imports the Phase 40 helper `phase40_cross_track_exploitation_astra`, which I spot-checked for `SCALE`, `mark_bounds`, `costs` and `SELECTOR_BASELINES` but did not audit line by line. The scanner checks for float and complex constants, `Div` and `Pow` nodes, calls to `float`, `complex`, `eval`, `exec`, `compile` and `__import__`, and unexpected imports. It found no violations. Rounding for decimal ceilings is done with integer arithmetic and `Fraction`, and outward rounding is in the conservative direction.

**Link check.** I checked relative links and anchors in the four notes and found no broken target.

**Mathematical audit.** I re-derived the following by hand, independently of the scripts:
- the Track N Fourier transfer and greedy packing (S0);
- Theorem 1, the H = ⌈exp(60L/l)⌉ bookkeeping, stage-window disjointness and the carry bound o(log t) (W1-A);
- the clipped-kernel inequality direction, the packing, Markov and Paley–Zygmund arithmetic and the constant-word trial budget (W1-BC);
- the total-variation separation, the 32-chain dichotomy and the binomial-square majorant (W1-DEF).

I also checked the direction of the carry inequality in the clipped pair kernel (credit needs an upper bound on the carry), and that W1-BC's period-six/nine prices match Phase 40's "Longer periods and actual collisions" paragraph.

## 3. Limits of this review

- The Li theorem (Theorem 1.5 and Remark 1.6 of arXiv 1811.06484v2) was checked against the arXiv HTML text of v2 only. The PDF could not be read as text in this environment. I confirmed the hypothesis list and exponent conventions, but this is not an independent re-proof of Li's result.
- Størmer/Lehmer, Mertens, the prime number theorem, Halász-type phase estimates and Turán–Kubilius were taken as cited and not re-verified against the literature.
- I did not build Lean and did not review kernel-verified declarations.
- Finite replays were treated strictly as finite measurements. I did not extend them.
- I did not independently re-derive every numerical constant in the Phase 40 inputs the notes rely on. Where a note says "retained", I checked consistency with the Phase 40 text, not the Phase 40 proof itself (see M-BC-1).

## 4. Findings

Severity: `C-*` Critical, `M-*` Moderate, `m-*` Minor.

### S0-CapTwo-Sol: accept

**m-S0-1 (Minor): pin the exact form of Li's theorem used.**
`notes/phase41/s0-captwo-audit-sol.md:6` links `arxiv.org/pdf/1811.06484v2#page=4`. Page anchors are fragile, and the note's use needs the direction-uniform form with ε₀, ε₁ and |φ′| ≥ ξ^{-ε₀}.
*Repair:* add a displayed hypothesis list for the cited theorem (group, measure moment and non-concentration conditions, phase class, frequency range, the dependence of ε₀, ε₁ on the phase constants). Cite by theorem number and version, and drop the page fragment or keep it only as a convenience.

**m-S0-2 (Minor): label the Track N horizon checks as horizon-bounded.**
The Finite certificate at `s0-captwo-audit-sol.md:11` is correctly labelled, and the replay covers a bounded range (127 lengths at the stated horizons). The theorem at line 118 is asymptotic ("for all sufficiently large integer T").
*Repair:* add one sentence beside the table stating that no step of the T−M ≥ b²(1+⌊log₂T⌋)³ or word-depth bound is derived from the replay, which only checks the packing arithmetic on the displayed cases.

### W1-A-Astra: accept

**m-A-1 (Minor): the audit inspects only direct name or attribute calls.**
`scripts/phase41_partitions_astra.py:26` uses `getattr` to read the call name, so an indirect `float` call through an alias would not be caught. The script has no such call, so the audit result is correct.
*Repair:* see m-X-1 for the shared audit helper.

**m-A-2 (Minor): cite the Phase 38 transfer by its theorem.**
`notes/phase41/w1-partitions-astra.md:154` uses "the earlier prime-band argument" through a link to the Phase 38 note.
*Repair:* name the specific Phase 38 theorem or lemma and its evidence label, so that the dependency is traceable in the registry.

**m-A-3 (Minor): state the scope of the N ≤ 512 replay beside the headline.**
The replay prints "every prefix deadline through N=512 passed". It verifies deadlines `deadline ≤ 8Xh` and `≤ 64nh` for four stages. The asymptotic M_N ≤ N exp((60+o(1))log N/log log N) is a Paper proof that is not supported numerically by these rows.
*Repair:* add a sentence making this explicit near the table (the note otherwise labels correctly).

### W1-BC-Astra: accept with repairs

**M-BC-1 (Moderate): the high-moment nominal comparison is inherited, with constants that the note does not restate as a theorem.**
Lines 86–100 of `notes/phase41/w1-signed-octal-binary-astra.md` take u = 2^t, r = 32768t, the band degree a = 64r+128, the CRT exponent 1/8 + (2a+5)/u < 1 and the trim 1/(8r). They claim the retained nominal factorial moments hold "for all sufficiently large t". The note's *Established inputs* (line 8) names the signed mark law and "nominal factorial comparisons" only in general terms. The replay does not exercise this comparison. The conclusion (constant-word decay O_k(H^{-1/32}), and the trial budget p ≥ 2^{-1400t}) depends on it being valid at r growing linearly in t.
*Repair:* add a boxed statement of the Phase 40 comparison with its exact hypotheses (order bound r, trimmed strip, product exponent γ, the loss budget δ, η), name its theorem ID and evidence label, and verify the inequality (2a+5)/2^t + 1/8 < 1 for the stated r. Give an explicit t₀ or a clear "for t ≥ t₀" with t₀ computed. If Phase 40 never proved the version at r ∝ t, say so and mark the dependence **Conditional** on that extension.

**M-BC-2 (Moderate): the Halász phase estimate is an unspecified external input.**
Line 13 lists "the Halász phase estimate" under External input without a citation or the form used. The character-weighted and divisor-sum-difference classifications depend on its uniformity in the phase.
*Repair:* cite the exact theorem (author, statement number) and write the form used: the quantifiers over characters and phases, and the error term.

**m-BC-1 (Minor): state the rounding direction beside the binary ceilings.**
The ceilings 0.502700256 (period 15) and 0.507045813 (period 14) are outward-rounded upper bounds in the script. The note should say "upper bound, rounded up" next to each, since the ceilings enter the nonnormality conclusions as upper bounds only.

**m-BC-2 (Minor): flow certificates are finite.**
The flow-4/flow-8 and period 6/9 results (1,000,000 and 2,000,000 digit models, 7/2) are **Finite certificate**s of a lemma whose general statement is a Paper proof (line 23). Keep the labels adjacent to each number in the front-page survey.

### W1-DEF-Sol: accept with repairs

**M-DEF-1 (Moderate): the uniform-integrability step for the pair-column argument is sketched.**
`notes/phase41/w1-lambert-residues-sol.md:187` says that to get a positive frequency of distinct columns "use uniform integrability of the raw load there. Here is a direct argument." The direct argument appears to rely on a moment bound that is not stated as a lemma with its dependence on N. This step carries the exclusion of the ordinary stationary witnesses.
*Repair:* state the lemma explicitly: for some exponent κ > 1 the κ-th moment of the per-column count of qualifying pairs is bounded uniformly in N (and in the fixed parameters), then derive positive lower density of distinct columns by Paley–Zygmund or the equivalent, with every constant displayed. If the moment bound is not available from the Phase 40 comparison, downgrade the passage to **Conditional** and remove it from the summary line at line 15.

**M-DEF-2 (Moderate): scope of the BA-107 witness exclusion.**
Lines 9, 15 and 189 say the joint raw constraints "separately exclude the explicit ordinary stationary witnesses". The replay checks tiles `0 1^{a-1} 2 0^{n-a-1}` with a < 27 at k = 2, 3, 4, periods (38,39), (21,22), (18,19) and ρ = 1339103/(10⁶k), plus the auxiliary tiles `100` and `012`. That excludes the *named* witnesses of `BA-107` only. It does not remove the barrier: line 9 itself says the lower frequencies do not supply the carry credit needed by the discrepancy tests.
*Repair:* add one sentence at line 15 and line 189 saying that `BA-107` remains open for stationary laws outside these witness families. Confirm that `docs/atlas/barriers.toml` (BA-107, around line 1735) is not edited to a stronger status by this deliverable. List the witness families by parameters in the note so that a later reader can see what was excluded.

**m-DEF-1 (Minor): define `o_w(1)`.**
`w1-lambert-residues-sol.md:32` writes `+o_w(1)`. Say that N → ∞ is taken first at fixed w, then w → ∞, matching the prefix-limit convention used elsewhere in the note.

**m-DEF-2 (Minor): label drift at line 105.**
The paragraph at line 105 is headed **External input** but applies the retained Phase 40 nominal comparison, which is an internal paper proof, not a published theorem. Relabel it **Paper proof (inherited from Phase 40)** or point to the underlying external statements only.

**m-DEF-3 (Minor): the finite R8 block is a finite measurement.**
The numbers at line 195 (N = 262144, floor ≥ 0.423263549804, 255 nonzero characters, core floors) are certificates about one finite block. Say once beside them that they support no asymptotic statement about D⁺ or D⁻.

### Cross-cutting

**m-X-1 (Minor): audit policy is inconsistent across Phase 41 verifiers.**
`scripts/phase41_captwo_audit_sol.py:12` forbids `getattr`, while `phase41_partitions_astra.py:26` and `phase41_euler_automata_astra.py:18` use it in their own audit. All three are correct for the code they scan, but a shared `audit_zero_float(path)` helper in `scripts/` would give one auditable definition and also catch `Name`/`Attribute` aliases of forbidden functions.

## 5. Summary table

| ID | Severity | Deliverable | Location | Topic |
|---|---|---|---|---|
| M-BC-1 | Moderate | W1-BC | `w1-signed-octal-binary-astra.md:86-100`, `:8` | Inherited high-moment comparison at r ∝ t not restated as a theorem |
| M-BC-2 | Moderate | W1-BC | `w1-signed-octal-binary-astra.md:13` | Halász phase estimate uncited |
| M-DEF-1 | Moderate | W1-DEF | `w1-lambert-residues-sol.md:187` | Uniform integrability step sketched |
| M-DEF-2 | Moderate | W1-DEF | `w1-lambert-residues-sol.md:9,15,189` | BA-107 exclusion is witness-family-only |
| m-S0-1 | Minor | S0 | `s0-captwo-audit-sol.md:6` | Pin Li hypotheses and version |
| m-S0-2 | Minor | S0 | `s0-captwo-audit-sol.md:11,118` | Horizon-bounded replay scope |
| m-A-1 | Minor | W1-A | `phase41_partitions_astra.py:26` | Audit sees only direct calls |
| m-A-2 | Minor | W1-A | `w1-partitions-astra.md:154` | Name the Phase 38 theorem |
| m-A-3 | Minor | W1-A | table near `w1-partitions-astra.md` header | N ≤ 512 replay scope |
| m-BC-1 | Minor | W1-BC | binary ceilings in note | State rounding direction |
| m-BC-2 | Minor | W1-BC | `w1-signed-octal-binary-astra.md:23` | Label flow results as finite |
| m-DEF-1 | Minor | W1-DEF | `w1-lambert-residues-sol.md:32` | Define `o_w(1)` |
| m-DEF-2 | Minor | W1-DEF | `w1-lambert-residues-sol.md:105` | "External input" label drift |
| m-DEF-3 | Minor | W1-DEF | `w1-lambert-residues-sol.md:195` | Finite R8 block scope |
| m-X-1 | Minor | cross | `phase41_captwo_audit_sol.py:12` vs others | Shared audit helper |

Critical: 0. Moderate: 4. Minor: 11.

## 6. Epistemic discipline

All four notes keep the evidence labels separated (Paper proof, Finite certificate, External input, Conditional, Open) and I found no finite computation presented as an asymptotic proof. The repairs above tighten labels and scope, and none requires withdrawing a headline result. As stated at the top, this is cross-provider AI review and is not independent human peer review.
