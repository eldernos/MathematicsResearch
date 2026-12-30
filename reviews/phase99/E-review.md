# Phase 99 Wave 3 Track E · Independent formal, E0 comparison and Hail Lean audit

**REVISE · 0 Blocker · 1 Major · 4 Minor**

Reviewed commit `43ef0894da19993a8e23f4beef4260ef5b87ec2a`. This is an informed adversarial review of Track E after reading the printed BaseRange and OrderCost statements, the Phase 99 dispatch §E, the frozen E0 statement-first pass, `NormalityChecker/Phase99PrintClosure.lean` and `notes/phase99/PrintClosure/README.md`. Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review. Finite arithmetic checks cover only the tested inputs.

The printed-core Lean bridges survive: consecutive-base endpoints, countable predetermined lists, the concrete literal machine, the bit-cap conversion and the repeated-trial inequalities. The public gap ledger misidentifies GF-703, so the overall verdict is REVISE.

| Component | Verdict | Decisive check |
|---|---|---|
| E1-BaseRange | ACCEPT WITH MINOR NOTES | Printed ranges, `R = F - 1 = J_nat`, eventual-finiteness limits, Fourier-tail decay, Lebesgue and one-constant laws, shifted-block `r ≥ s` and the quartic bound match the printed quantifiers. The module comment claims a polynomial consecutive-base wrapper that the module does not contain. |
| E2-CountableLists | ACCEPT | One Borel full-measure set is chosen after the countable list family and serves every `m`, every `ε ∈ (0, 1)` and all four scans. |
| E2-ConcreteMachine | ACCEPT | Invalid programs return `none`; cost is `bitLen F + 1`; the linear-clock threshold sits at `a(ε)`; the note discloses that a literal-only machine is not a UTM. |
| E2-BitCap-Repeated | ACCEPT WITH MINOR NOTES | `bitLen b ≤ B ↔ b ≤ 2^B - 1` and the sharp bit-cap dichotomy hold. Repeated trials prove the printed one-sided bounds; printed formula (10) also asserts equality. |
| Docs-Scope | REVISE | README hygiene is clean, but the GF-703 row describes a different claim from the registry and the Phase 97 three-rates note. |
| Hail-Replay | ACCEPT | Isolated build, warning-as-error, kernel replay and exhaustive axiom audit passed. Scratch directory removed. |

## Intended assertion

E1 asks for a printed-core correspondence of the consecutive-base laws: hypothesis-free Lebesgue measure, universal `exp(-A √(log H))` decay, the polynomial corollary, one set for every real tolerance in `(0, 1)`, the four range conventions, endpoint treatment, entropy in nats, and the discharged upper test. E2 asks for countable predetermined-list passage at the correct quantifier order, a repeated-trial or bit-cap conversion, and a concrete description-machine instantiation with invalid-program behaviour, forward and inverse costs, and an honest non-UTM disclosure.

Printed BaseRange records the last base of the initial run of passes, with value `1` if base `2` fails and `+∞` if every base passes. Persistence freezes `ε`. Printed OrderCost records the first failing 1-based index, with empty minimum `+∞`. In natural order, `R = F - 1 = J_nat`. Passage is non-strict; failure is strict. Observations include time zero.

The working editions used for this comparison are the Phase 97 BaseRange and OrderCost-v2 texts, including the shifted-block start `r ≥ s`.

## E1 · Printed-core BaseRange correspondence

`PrintedRangeKind` has the four printed observables `B`, `B_star`, `P` and `P_star` (`Phase99PrintClosure.lean:88–123`). `printedBaseRange_correspondence` proves `P = ⨅ M ≥ N, B`, `P_star = ⨅ M ≥ N, B_star`, `1 ≤ P ≤ R ≤ B_star`, `R = F - 1`, `R + 1 = F`, `R = J_nat` and `passingPrefixLen J_nat = R - 1` (`:198–267`). Those identities match the printed table and the OrderCost remark that natural-order rank is `F - 1`. The theorem has no extra discrepancy hypothesis.

`tendsto_scaledLogRange_coe_iff` converts `EReal` convergence of `scaledLogRange R` to a finite real limit into eventual finiteness of `R` plus the real formula `log (R N).toNat / N → L` (`:308–351`). The printed limit of `log R / N` includes that eventual finiteness. `positive_logRate_offByOne_and_bitRate_conversions` then transfers a positive rate to `R ± 1`, `bitLen` and `Nat.log2` (`:406–412`).

`fourierTail` is the printed integer-frequency tail, with `h = 0` excluded (`:593–594`). For `H > 0` this agrees with `sup_{|h| ≥ H}` (`:623–636`). Printed decay starts at `H_A ≥ 1`. `PrintedSubexpTailDecay` keeps the printed `∀ A > 0` quantifier (`:673–675`). `PrintedFixedConstTailDecay` keeps one constant (`:679–681`). Both are equivalent to the Phase 94–98 pointwise hypotheses (`:685–760`).

`baseRange_printed_consecutive_bases_law` takes a Borel probability on `ℝ` with printed universal tail decay and produces one measurable full-measure set on which every `x` is absolutely normal and, for every `ε ∈ (0, 1)` and every range, the four printed rate forms hold (`:765–805`). The proof invokes `ae_subexponential_naturalOrder_fourRanges_twoSided_law_uncond`, so the discharged upper test is in the dependency chain. The Lebesgue corollary has zero extra hypotheses on `volume.restrict (Set.Ico 0 1)` (`:809–827`). The one-constant corollary concludes `0 < liminf`, not equality with `I(ε)` (`:833–851`). That matches the printed remark that one fixed constant still gives a positive lower exponential rate.

The shifted-block bridge requires `K < b` and `s ≤ r` and converts the Phase 94 Markov bound to `fourierTail μ (b^s)` (`:861–887`). The necessity half exhibits, at `r = s - 1`, a nonzero frequency of modulus `b^{s-1} < b^s` (`:888–910`). The Phase 97 lemma is therefore present as a start-index statement.

`bernoulliKL_ge_quadratic_add_quartic` proves `2ε² + (4/9)ε⁴ ≤ KL(p+ε ‖ p)` on the printed interior (`:914–974`). The rate corollary gives the strict Pinsker gap, `1/256 < 1/128 < I(1/16)` and `1/16 < 1/(2 log 2) < a(1/2)` (`:979–1012`).

The probability space is `ℝ` with `[0, 1)` representatives, matching BaseRange §5. Simultaneous real tolerances sit inside the full-measure set, matching E0.

## E2 · Countable lists, concrete machine, bit cap and repeated trials

`IsAdmissibleBaseList` is 1-based injectivity and `L j ≥ 2` for `j ≥ 1` (`:1017–1019`). The master theorem quantifies the measure and the family `L : ℕ → ℕ → ℕ` before the set `Ω`, then `∀ m, ∀ ε ∈ (0, 1), ∀ scan` inside `Ω` (`:1033–1049`). The proof intersects the Phase 98 single-list laws by `ae_all_iff` (`:1067–1077`). The injective, polynomial and Lebesgue specializations keep the same order (`:1097–1153`). This matches the printed countable-collection sentence and E0’s warning that the list must precede the set.

`concreteLiteralMachine` accepts `false :: true :: b1 :: rest` and returns `none` on the listed invalid programs (`:1170–1186`). `run_eq_some_iff` is the complete halting specification (`:1190–1238`). The machine charges output bits and inhabits `LiteralBranch` with `c_lit = 1` and step bound `bitLen N + bitLen b + 3` (`:1240–1257`). Forward and inverse costs give `plainDescCost = bitLen F + 1` at a finite first bad base (`:1288–1372`). The module comment and the README both state that this literal-only machine does not prove UTM optimality.

A linear clock `C N ≤ t N` with `C > a(ε)` is eventually adequate (`:1423–1481`). A linear clock with `C < a(ε)` forces every timed cost to `⊤` under `ChargesOutputBits` (`:1488–1530`). The subexponential and Lebesgue instantiations keep one set for every `ε ∈ (0, 1)` and all four scans (`:1541–1630`). The critical slope `C = a(ε)` is left undecided, matching OrderCost Chapter V.

`bitCap_vs_numericCap_exact_bridge` proves `bitLen b ≤ B ↔ b < 2^B ↔ b ≤ 2^B - 1` for `b ≥ 2`, and that no such base meets a cap `B ≤ 1` (`:1664–1716`). The dichotomy uses one set for every cap function: `c N ≤ B_bits N` with `c > a(ε)` preserves rate `a(ε)`, while `B_bits N ≤ c N` with `c < a(ε)` forces eventual `⊤` (`:1728–1754`). Collapse uses the persistent extreme range; restoration uses the star first-bad base. Both sandwiches match the four-scan chain.

Repeated trials: a bounded distinct-base list has eventual trial index `⊤` at every absolutely normal point (`:2009–2058`). Unbounded lists satisfy `J_L ≤ m ↔ J_D ≤ d(m)` and `J_L = firstAppearance(J_D)` (`:2115–2130`). The rate conversion requires `0 < θ_plus` and `0 < θ_minus` before dividing, sends the rate to `⊤` when the distinct count is subpolynomial, and gives the exact limit `I(ε)/θ` when `log d(m) / log m → θ > 0` (`:2302–2324`). Those are the printed one-sided bounds, with the printed `I/0 = +∞` convention.

## Documentation, scope and remaining paper obligations

The README is UTF-8 LF with zero CR bytes, repository-relative links, and no private or host path. It keeps shrinking tolerances, selectors, singular measures, UTM invariance, computable witnesses, Lebesgue windows and the `1/16` construction on paper, and it refuses to relabel the composite registry entries as wholly kernel-verified. The non-UTM disclosure is explicit.

The ledger covers GF-663, GF-674, GF-684, GF-685, GF-686, GF-694, GF-695, GF-696, GF-697, GF-703, GF-704, GF-705 and GF-712. GF-705 and GF-712 are correctly marked fully kernel-verified in their earlier modules. GF-703 is not correctly identified; see M1.

The module is present at this commit and is absent from `docs/data/lean-units.toml`. Track I owns build-unit registration. The isolated Hail replay added the module only in a scratch library.

## Independent Hail replay

The reviewed tree was copied to a disposable directory. A private Lake cache was attached. A scratch library root `NormalityChecker.Phase99PrintClosure` was added only in that copy. Lean 4.36.0 and Lake 5.0.0-src were used. The Git blob of the Lean module is LF; the scratch copy was normalised to that blob before compilation. The following commands succeeded:

- `lake build --wfail NormalityChecker.Phase99PrintClosure`
- `lake env lean -DwarningAsError=true NormalityChecker/Phase99PrintClosure.lean`
- `lake env leanchecker -v NormalityChecker.Phase99PrintClosure`

An exhaustive `Lean.collectAxioms` walk over every constant of `NormalityChecker.Phase99PrintClosure` found only `{propext, Classical.choice, Quot.sound}`. The walk reported 218 total constants, 99 public names, 160 theorems, 0 `sorryAx` and 0 unexpected axioms. Overlapping axiom counts were 179 / 134 / 164. A source census found 69 user-authored public declarations and 8 private lemmas. The README receipt records 218 total constants, 94 public names and 64 user-authored public declarations.

The scratch directory was deleted. A subsequent existence check confirmed that the directory was absent.

## Findings

### M1 · Major · `notes/phase99/PrintClosure/README.md:66`

The GF-703 row describes “uniform bounded-time selector failure on every dyadic cylinder” against a computable absolutely normal real with fast witness base `2^{2^k}`. The permanent registry title of GF-703 is the single computable absolutely normal real realizing three computational scales, the subexponential fast regime and tunable intermediate rates. The Phase 97 three-rates note states that same claim. Dispatch §E2 asks for a theorem-by-theorem account of what remains in GF-703. The remaining-obligation cell therefore tracks the wrong paper theorem.

Resolution test: rewrite the GF-703 row so that the headline, verified helpers and remaining paper obligations match the registry statement and `notes/phase97/ThreeRates/README.md`. Keep GF-704 as the output-cap separation.

Downstream impact: a reader of the public ledger would look for the wrong GF-703 construction and would mis-state which Phase 97 clauses remain paper-only.

### m1 · Minor · `notes/phase99/PrintClosure/README.md:96`

The Hail receipt records 94 public names, comprising 64 user-authored public theorems/definitions and 30 `PrintedRangeKind` declarations. The independent walk found 99 public names. The source census found 69 user-authored public declarations. The total 218 is correct.

Resolution test: replace 94 and 64 by the independently recounted public and user-authored totals, and state the counting convention for generated names.

Downstream impact: an owner comparing the receipt with `#print` or `collectAxioms` sees a five-declaration gap. The kernel theorems are unchanged.

### m2 · Minor · `NormalityChecker/Phase99PrintClosure.lean:27–28`

The module comment claims printed-notation two-sided consecutive-bases laws for subexponential, polynomial and Lebesgue hypotheses. The module contains the subexponential law and the Lebesgue corollary. Polynomial consecutive-base passage is cited in the README from `Phase98Headlines.ae_polyDecay_twoSided_laws`, and the new polynomial wrapper in this module is the countable-list law.

Resolution test: either add a printed-notation polynomial consecutive-base corollary, or narrow the module comment to the laws actually declared here.

Downstream impact: comment-only. Dispatch §E1 still has a printed-notation map through the Phase 98 polynomial corollary.

### m3 · Minor · `notes/phase99/PrintClosure/README.md:39, 58` and `NormalityChecker/Phase99PrintClosure.lean:2302–2324`

Printed OrderCost formula (10) asserts equality of `liminf (log J_L / N)` with `I/θ_+` and of `limsup` with `I/θ_-`, including `I/0 = +∞`. The Lean conversion proves `I/θ_+ ≤ liminf`, `limsup ≤ I/θ_-`, divergence when the distinct count is subpolynomial, and the exact limit when the distinct-count exponent exists. The README records the Lean inequalities and then marks GF-684(3) fully kernel-verified, without recording that printed (10) is an equality that also uses attainment sequences.

Resolution test: keep the Lean inequalities, and add a remaining-obligation sentence that printed equality in (10) is stronger than the kernel conversion.

Downstream impact: the kernel conversion remains valid. A reader comparing formula (10) with the ledger would otherwise treat the printed equalities as closed.

### m4 · Minor · `notes/phase99/PrintClosure/README.md:67`

The GF-704 headline records the bit-cap conversion, the sharp threshold and sublinear-cap collapse. Registry GF-704 also contains the linear-cap primitive-recursive clock separations, the polynomial-cap rate hierarchy and the rate-1 prefix-complexity continuum. Those paper clauses are not named in the remaining-obligation cell, which instead cites a `2^{2^k}` witness.

Resolution test: list GF-704 clauses (1)–(3) as remaining paper obligations, and keep the Phase 99 bit-cap theorems as the verified conversion and metric dichotomy.

Downstream impact: the Lean bit-cap theorems are correctly identified. The ledger under-reports the printed GF-704 paper content.

## Evidence labels

`printedBaseRange_correspondence`, the printed consecutive-base laws, the countable-list laws, the concrete-machine theorems, the bit-cap bridge and dichotomy, and the repeated-trial conversion are kernel-verified Lean theorems. Parametric KL expansions, shrinking tolerances, selectors, singular measures, UTM invariance, computable constructions, Lebesgue windows, the `1/16` construction and the printed GF-703 / GF-704 paper clauses remain paper, Lean-supported paper, conditional or open, as the ledger states except where M1 and m4 apply. Independent Hail replay is a kernel check of this module only.

Cross-model review is not independent human peer review. Lean kernel checking is not independent human peer review.
