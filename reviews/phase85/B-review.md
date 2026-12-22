# Phase 85 B · Independent review of full ternary and absolute normality in Lean

*Reviewer: Anthropic Claude Opus 5.5. Neither the note nor the commits record the B builder's model. The dispatch prefers an Anthropic builder for B and names OpenAI Astra as its challenger. If the builder was Anthropic, this review **does not satisfy the cross-provider requirement** and the Astra challenge is still outstanding. **Cross-model review is not independent human peer review.** Finite computations establish only finite facts.*

| Item | Value |
| --- | --- |
| Reviewed commit | `49900a7d35174629c9331b2516aeb390f4d1a04d` (tree `88c2575d14b85c0c128176ffdcc1f594a656e924`), clean before this review |
| B identity | `62ae1118ff8123a126c35c22dcb580ca2d60069c` on `t3/verify-phase85-almost-sure-normal`. The six B files have identical blobs at both commits, and both B commit pairs have identical patch IDs (`a7377f7e` ≡ `3595df8d`, `62ae1118` ≡ `49900a7d`). Between the two commits nothing differs under `NormalityChecker/`, `lakefile.toml` or `notes/phase85/Formal/` |
| B base | `dcde1c9b03b48c7392775475128fd01a527c7ad1`. From there to `49900a7d`, only the four new `Phase85*.lean` files change under `NormalityChecker/` |
| Reviewed files | [Phase85Normality](../../NormalityChecker/Phase85Normality.lean) · [Phase85Mesh](../../NormalityChecker/Phase85Mesh.lean) · [Phase85Patterns](../../NormalityChecker/Phase85Patterns.lean) · [Phase85Potential](../../NormalityChecker/Phase85Potential.lean) · [Formal/README.md](../../notes/phase85/Formal/README.md) · [replay.sh](../../notes/phase85/Formal/replay.sh) |
| A comparison | [Efficient/README.md](../../notes/phase85/Efficient/README.md), byte-identical at `656bd6d7` and `49900a7d` · [A-review](A-review.md) · [A-complexity](A-complexity.md) · [LS-39](../../notes/phase84/Computable/README.md) |
| Instructions | [AGENTS.md](../../AGENTS.md) · [dispatch B and review prompt](../../docs/phase85-dispatch.md#b--full-ternary-normality-in-lean) |
| Write scope | This file only |

## 0. Verdict

**Lean results: ACCEPT (Kernel-verified, module replay).** The headline declarations compile on Hail with warnings treated as errors. All 255 module declarations and their generated names depend only on `propext`, `Classical.choice` and `Quot.sound`, and `leanchecker` replays all four modules. The statements say what the note says. The measure is the Phase 84 product law and the real is the Phase 84 `Ureal`. Bases, bounds and patterns are quantified **after** ω, and one countable event covers all of them. Integration into a build unit, `Audit.lean` and the generated indexes has not happened yet. The coordinator owns that step.

**Note: ACCEPT WITH REVISIONS.** One claim fails. *“`normal_of_truncated` is a pathwise theorem for A and E. Choose … an outcome ω encoding the chosen placements”* does not hold for Package A as committed at `656bd6d7`. A changed the schedule to *K* = max(3, ⌊∛*r*⌋). The sample space `Om` fixes B's widths `wc r = max 1 (max 1 (r/4) / 3)`. **No ω : Om encodes A's partition** (§4). The lemma is correct, and its scope is the LS-39/Phase 84 widths.

**Combined A/B verdict: NOT COMBINED at the partition level. Only the abstract potential step matches.** No B declaration applies to A's selected labels. A's normality conclusions remain a **Paper proof** with the kernel-verified `normal_of_fourier` step. A cannot be labelled *Lean-supported paper proof*. `Phase85Potential.greedy_step` matches A §3's quadratic step exactly as an abstract finite identity. Its zero-sum and increment premises have not been instantiated with A's forecasts.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | `ae_all_frequencies x`: for fixed real *x*, a.e. ω, every nonzero integer *D* has Cesàro phase mean 0 for 3ⁿ(`Ureal ω`+*x*). `ae_normal_add`, `ae_normal_Ureal` | ACCEPT | Kernel-verified. Replay examples cover *D* = −6, −2, 2, 3, 5 |
| 2 | `ae_patterns`: one event, then ∀ *b* ≥ 2, ∀ *H*, ∀ *c* with \|*c*\| ≤ *H* and two unequal entries, `NormalIn b (series c ω)` | ACCEPT | Kernel-verified |
| 3 | `ae_proper_unions` (arbitrary `Set ℕ`, chosen after ω) and `ae_all_labels` | ACCEPT | Kernel-verified |
| 4 | Exact law and series. `label_zero_iff` gives `D0 ω` = odd *m* with label 0. `series_zero` gives `series (singleLabel 0) ω = Ureal ω`. `ae_absolute_Ureal` | ACCEPT | Kernel-verified. Supplementary `rfl` check that `law` is `Measure.infinitePi (unif ∘ wc)` |
| 5 | Moving mesh: `radix`, `start_le`, `mem_starts`, `nest`, `window`, `power_le`, `block_eq` | ACCEPT | Kernel-verified |
| 6 | `normal_of_truncated`, a deterministic transfer for ω : Om | ACCEPT as stated. **REVISE** its stated scope | §4 |
| 7 | `greedy_step` and `potential_sum` | ACCEPT as an abstract identity. No A instantiation | §5 |
| 8 | Prose: inner window, safe starts, sampling, nets, tails, comparison with LS-39 | ACCEPT WITH MINOR REVISIONS | §3, §6 |

## 1. Hail replay

I used an isolated copy. `~/phase84-hail` (HEAD `335284c8`, `NormalityChecker` tree `1a911d5f…`, the same as `dcde1c9b`) was only read. In a fresh `mktemp -d /tmp/p85_Brev.XXXXXX` directory I extracted `git archive HEAD` of that checkout. I created `.lake/packages` and `.lake/build` as symlinks to the original and copied `.lake/config`. Then I overlaid the six B files from `git -c core.autocrlf=false archive 49900a7d`.

~~~sh
lake build --no-build NormalityChecker.Phase84ConcreteMean NormalityChecker.Phase83ShellAssembly \
  NormalityChecker.Phase82ExposureMartingale NormalityChecker.Correlations   # All targets up-to-date (7835 jobs), exit 0
lake env bash notes/phase85/Formal/replay.sh                                 # exit 0, 14 s
lake env bash extra.sh                                                       # supplementary checks below, exit 0
leanchecker NormalityChecker.Phase85{Normality,Mesh,Patterns,Potential}      # each exit 0
leanchecker NormalityChecker.Phase85DoesNotExist                             # negative control, exit 1
~~~

| Item | Result |
|---|---|
| Host, toolchain | Hail, Linux 7.0.0-43. Lean 4.36.0 (commit `611c117b`), Lake 5.0.0 |
| Overlay blobs (`git hash-object --no-filters`) | Normality `3682e4e4`, Mesh `9110f835`, Patterns `8ccfa65f`, Potential `ff1e8e1c`, README `d3c8a0eb`, replay `a29752fe`. All equal the committed blobs, with no CR bytes |
| Module SHA-256 printed by the replay | Normality `9d604f6c…ae9b40` · Mesh `99ed0826…ae6558` · Patterns `4915a94f…171ef62` · Potential `7bc417d9…b0f28` |
| Audit | Checked 73, 59, 119 and 4 declarations in order, matching the note. Total 255, none rejected |
| Printed types | `ae_normal_Ureal`, `ae_patterns`, `ae_absolute_Ureal`, `ae_proper_unions`, `normal_of_truncated` and `greedy_step` print exactly as quoted in the note |
| Supplementary checks | `#print axioms` for `ae_all_frequencies`, `ae_normal_add`, `ae_all_labels`, `ae_proper_unions`, `normal_of_truncated`, `series_zero` and `greedy_step` gives the three standard axioms only. `ae_normal_Ureal` and `ae_absolute_Ureal` elaborate against the fully qualified `Phase84ConcreteMean.law` and `Phase84ConcreteMean.Ureal`. `law = Measure.infinitePi (fun p => unif (wc p.1))` holds by `rfl`. `wc 24 = 2`, `wc 216 = 18` and `Kc 216 = 54` hold by `decide`. Every label `t < wc 216` occurs in block (216, 0) for every ω |
| Original checkout | `git status --porcelain` SHA-256 `35a3dc61…80d0` was the same before and after. No file under `~/phase84-hail` was newer than a marker made before the run. All git calls used `GIT_OPTIONAL_LOCKS=0` |

**Provenance trap.** My first transfer used a plain `git archive` from a Windows checkout with `core.autocrlf=true`. It produced CRLF `.lean` files. These still compiled and audited 255 declarations, but the module hashes differed (`e5fef140…` for Normality). `.gitattributes` forces LF only for `*.sh`, `*.tex` and `*.bib`. The note does not state the expected hashes, so a replay alone cannot show which bytes were checked (repair R4). The results above come from the exact LF blobs.

## 2. Statements and quantifiers

* **Law and real.** No Phase 85 module redefines `law`, `Om`, `Ureal` or `D0`. The quantifier `∀ᵐ ω ∂law` is over the Phase 84 product of uniform permutations of `Fin (wc r)`, indexed by ℕ × ℕ. It is a probability measure, so no statement is vacuous.
* **Labels.** `owner ω a = (ω a.1).symm a.2`. A coordinate sends a label to a slot, and the label at a slot is its inverse image. On remainder slots `N + 2(qw+i)` the label is *i* (`label_rem`). Only coordinates with `j < qc r` are read. `label_zero_iff` gives the Phase 84 class `D0` exactly: the label-0 slot of every full block together with the first slot of each nonempty remainder. `series_zero` therefore identifies the series term by term with `Ureal`.
* **Series.** `term c ω m = c(label m)·2/(m3ᵐ)` on odd *m* and 0 otherwise. `series` is the `tsum`, and `summable_term` makes it a genuine sum. The formula *X<sub>c</sub>* in the note matches.
* **All frequencies.** `ae_all_frequencies x` takes the countable intersection over *D* ∈ ℤ before `normal_of_fourier` is applied. The translation *x* precedes ω, and the note correctly says why the two cannot be exchanged.
* **Simultaneous patterns.** The order is ω, then *b*, *H*, *c*. This covers uncountably many *c*. The proof is countable. For each (*H*, *r*) it uses the finite net `Fin (wc r) → Fin (2H+1)`. `label_lt` shows that every label of an index below 3<sup>*r*+1</sup> is below `wc r`, and `uc_facts` gives *u* ≤ *s* < 3<sup>*r*+1</sup>. So `agree` makes the truncated observation of *c* equal to that of its decoded restriction. The two unequal entries of *c* become visible once `wc r > i + j`. Scaling by *D* (`series_mul`, `bounded_mul`) keeps *Dc* bounded and nonconstant. `ae_mesh` intersects over *H* ∈ ℕ and `ae_patterns` over *b* ∈ ℕ. Constant patterns are excluded. The all-ones pattern is the odd series for ln 2, whose normality remains Open, as the note says.

## 3. Proof reconstruction

* **Inner window.** `innerK r = 2·wc r`. For *r* ≥ 12, `wc = Kc/3` and 4`Kc` ≤ *r*, so 6*L* ≤ *r*. Once 3<sup>*L*</sup> ≥ \|*D*\|, (\|*D*\|9<sup>*L*</sup>)² ≤ 3<sup>6*L*</sup> ≤ *N*. The onset depends on *D*, and no uniform threshold is claimed. At *r* = 24 and *D* = 2 the ratios are 4·9¹²/3²⁴ = 4 under the old cutoff and 4·9⁸/3²⁴ = 4/6561 under the new one. The replay's `decide` example confirms the integer form.
* **Fresh block.** On safe starts *s* ≥ *N* + *r* + 2*L* + 1, `inner_jb` picks a full block (`< qc r`) with all slots at most *B* ≤ *u* and first index above *l* = *B* − 2*K*. Here `inner_Jb_mem`, `inner_Jb_unrevealed` and `inner_Jb_slots` apply. `inner_slotValue_eq` gives the exact physical index at each reflected window position. The cuts and the filtration are unchanged from Phase 84. Only the window of the cancellation estimate shrinks.
* **Conditional means.** `decompose` splits the partial sum into the deterministic remainder and the block terms. The split uses injectivity of valid slots and reads partial blocks only through *u*. `pat_condExp_Zt` is the Phase 84 coordinate-product identity, and the fresh factor dominates (`pat_norm_condExp_Zt_le_block`). `sampling` applies Phase 82's `norm_avg_phase_le`, which bounds the result by one slot average at some 0 < \|*D*\| ≤ 2*H* plus √((2*H*+1)/*w*). `bound` sums over `insert 1 (freqs H)`, so no common witness is needed. The inserted 1 charges excluded starts. `bound_small` follows from finiteness and `wc → ∞`.
* **Mesh.** α = log *b*/log 3 ≥ 1/2, *s* = ⌊α*n*⌋, and the phase uses *b*ⁿ = 3<sup>α*n*</sup>. `window` shows that the even center from real α*n* equals the center from *s*. `nest` uses α·8*K* ≥ 4*K*. `power_le` gives *b*ⁿ ≤ 3·3ˢ, so the tail costs 36π*H*/3<sup>*K*</sup> (`pat_tail`). That is three times the ternary 12π\|*D*\|/3<sup>*K*</sup>.
* **Centered sums and stitching.** These come from `ae_eventually_shell_centered_small` (Azuma plus a union over the nets). Its capacity hypotheses `4N+1 ≤ 8K⌊N/K⌋` and card ≤ (2*H*+1)<sup>*w*</sup> are discharged. The final step is `tendsto_prefix_avg_of_shell_prefix_small` with step α. The Cesàro transfer uses the mean identity *M*⁻¹Σ = Σ/*M* of `Correlations.mean`.

I found no gap. Every step above is kernel-checked. My reconstruction shows that the prose describes the code.

## 4. The deterministic interface and Package A at `656bd6d7`

`normal_of_truncated (B : Mesh) (hb) (hc : bounded H c) (ω : Om)` turns the all-prefix stitched limit, for every pattern *Dc*, into `NormalIn B.b (series c ω)`. Its comparison with **LS-39** is correct. LS-39 has *K* = max(3, ⌊*r*/4⌋) and *w* = max(1, ⌊*K*/3⌋). The widths agree with `wc` on every shell, including width one for *r* < 24, and *K* agrees for *r* ≥ 12. The raw cut satisfies *u* ≤ 3*N* − 1 − *r* + *K* < 3*N* − 2ρ = *E*, because 2ρ < 2*w* ≤ 2*K*/3 ≤ *r* − *K*. So LS-39's clamp to [0, 3*N* − 1] is inactive from *r* = 12 on, and so is its upper omission rule. The remaining differences, at *r* < 12, are finite. Lists in slot order must be inverted to give ω.

**First failed implication.** The note applies the lemma to A. Phase 85 A ([Efficient §1](../../notes/phase85/Efficient/README.md#1-the-finite-family)) deliberately “slows the births”. It uses *K* = max(3, ⌊∛*r*⌋) and *w* = ⌊*K*/3⌋, which gives *w* = 1 for 1 ≤ *r* < 216 and *w* = 2, *K* = 6 at *r* = 216. In B's space `wc 24 = 2`, `wc 216 = 18`, and every full block of shell 216 carries all 18 labels for every ω (supplementary check). A's shell-24 blocks carry only label 0, and its shell-216 blocks carry only labels 0 and 1. The coordinate type `Blk (wc p.1)` and `label` fix the block structure, so **no ω : Om represents A's partition**. A's first unmet hypothesis is therefore the outcome type `ω : Om` itself, before the stitched premise. A also uses its own cut constants (*l* = *B* − 2*K*, *u* = *B* + *K* with its smaller *K*) and its own K<sup>−1/8</sup> real-frequency mesh, not B's inner window. A is internally consistent here. It never claims B's interface and says “No … Lean verification of this selection is claimed”. The error is in B's description of who can use the lemma.

**Strongest defensible version.** `normal_of_truncated` is available to any deterministic selection on the LS-39/Phase 84 widths, including LS-39's own output. The premise is the restored actual phases through all prefixes, for every nonzero multiple of the pattern. A has no B lemma. It has `normal_of_fourier` and `greedy_step`, nothing more.

**Combined A/B verdict.** A's §§1–7 (Paper proof, method accepted in [A-review](A-review.md), cost accepted in [A-complexity](A-complexity.md)) and B's almost-sure theorems are about different objects. B's theorems concern a random partition under the Phase 84 law at widths ≈ *r*/12. A's concerns one deterministic partition at widths ≈ ∛*r*/3. Neither implies anything about the other. Neither changes any benchmark or says anything about unchanged ln 2.

## 5. Potential step versus A §3

`greedy_step` assumes a finite nonempty candidate set *S*, finite tests and increments with zero sum over *S* for each test, each of modulus at most *L*. It concludes that a minimizer exists with Φ ≤ Φ(*f*) + \|*T*\|*L*². In A §3 the candidates are the *w*! permutations with equal weights. A's tower property (“the average of each child forecast over the *w*! children equals the parent forecast”) is exactly the zero-sum premise for *d<sub>a</sub>* = child − parent. With *L* = 32*K* the conclusion is A's Φ<sub>*j*</sub> ≤ Φ<sub>*j*−1</sub> + 1024*T*′*K*². A breaks ties lexicographically. Every minimizer has the same potential, so it inherits the bound, but the module proves only existence. The module does not prove A's forecast table, the zero sum for A's surrogate forecasts, \|Δ*M*\| ≤ 32*K*, the eight-block disclosure or any cost bound. The note says so.

## 6. Links and smaller points

* The link text “Phase 84 product measure” points to `Phase84ConcreteMean.lean#L242`, which is `def Kc`. The `law` is at L255.
* `Phase85Potential.lean#L30` is `potential_sum`. The finite step `greedy_step` is at L40.
* The other anchors resolve to the named declarations: Basic L23, Correlations L113, Phase84 L1167, Phase85Normality L15/L477, Phase83 L551/L842, Phase82 L754, Phase85Patterns L102/L283/L454/L519/L633/L653/L703, and the LS-39 §1 anchor.
* The interface paragraph names E, but no Phase 85 E note exists at `49900a7d`. That use is prospective.
* *L* names both the inner window 2*w* and the increment bound in the potential paragraph. Renaming one would avoid confusion.
* None of the four modules belongs to a unit in `docs/data/lean-units.toml` yet. `lake build` therefore does not build them, and the generated declaration indexes omit them.

## 7. Required repairs

* **R1** (substantive, note only). Replace the first sentence of *Deterministic interface and remaining work* with: “`normal_of_truncated` applies to any outcome ω : Om, that is, any placement on the LS-39/Phase 84 widths `wc`. It does **not** apply to the Phase 85 A selection at `656bd6d7`. That selection uses *K* = max(3, ⌊∛*r*⌋), so *w* = 1 below shell 216 and *w* = 2 at 216, while `wc 216 = 18`, and no ω : Om encodes it.” State that A's conclusions remain a Paper proof, and that A's first unmet hypothesis is the schedule, before the stitched premise.
* **R2** (formal next step, if a Lean link to A is wanted). Abstract the schedule as *K*, *w* : ℕ → ℕ with the hypotheses the proof uses. These are: *w* ≥ 1; 3*w* ≤ *K* and 4*K* ≤ *r* eventually; *K*, *w* → ∞; 8*K* ≤ 4·3<sup>*r*</sup> + 7; the capacity and entropy hypotheses of `ae_eventually_shell_centered_small` for the (2*H*+1)<sup>*w*</sup> nets; and \|*D*\|9<sup>2*w*</sup> ≤ 3<sup>*r*/2</sup> eventually. `shell_total_eventually_small` and the Azuma lemma already take *K* and *w* as parameters. Rebuild `Om`, `label`, the cuts and the inner window over this structure, then instantiate at A's ∛*r* schedule. The precise next test is a compiled `normal_of_truncated` for A's widths whose stitched observation matches A's *Z*\*<sub>*n*</sub> at zero center and projection template.
* **R3** (Potential, minor). Add the corollary that every minimizer satisfies the bound, which covers lexicographic tie-breaking. Say in the note that the zero-sum premise corresponds to equal child weights.
* **R4** (provenance). Record the four module SHA-256 values from §1 (or the git blob IDs) in the note. Alternatively, the coordinator can add `*.lean text eol=lf` to `.gitattributes`, so Windows checkouts cannot silently replay different bytes.
* **R5** (links). Change `#L242` to `#L255` for the product measure. Optionally change the `greedy_step` link to `#L40`.
* **R6** (coordinator, integration). Register the four modules in one unit, then run `lean_units.py sync` and `check`, `lake build`, `lake env lean Audit.lean` and `readme_theorems.lean` on Hail. Register the results and the phase membership. The evidence label is **Kernel-verified** for the four almost-sure theorems and `normal_of_truncated`. It is *not* a label for A's selection.

None of R1 to R6 changes a Lean statement or a proof.

Reviewed `49900a7d` (≡ B `62ae1118`). Cross-model review is not independent human peer review.
