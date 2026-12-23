# Phase 85 B · Recheck 1: deterministic transfer for A's cube-root schedule

*Reviewer: Anthropic Claude Opus 5.5, as for the [B review](B-review.md). The commit does not record the B builder's model. If the builder was Anthropic, this recheck **does not satisfy the cross-provider requirement**. **Cross-model review is not independent human peer review.** Finite computations establish only finite facts.*

| Item | Value |
| --- | --- |
| Rechecked commit | `9d92e1d477e8dc1222b7f88d7a14d7c99053176d` (tree `1bc235d1fa296b61795d9350efff21da870a63d3`) on `t3/phase85-b-recheck-verify`. The working tree was clean before this review |
| Change | Two new files: [Phase85Deterministic.lean](../../NormalityChecker/Phase85Deterministic.lean) (blob `33a4166e743209aed3856682fc9f0975e47eb510`) and [Formal/Deterministic.md](../../notes/phase85/Formal/Deterministic.md) (blob `fb23b0fb6dc844cbcba83930eb9f3e09d69dda64`) |
| Compared against | [A §§1–3, §5](../../notes/phase85/Efficient/README.md) · [B review R1–R6](B-review.md#7-required-repairs) · [dispatch B](../../docs/phase85-dispatch.md#b--full-ternary-normality-in-lean) · [AGENTS.md](../../AGENTS.md) |
| Write scope | This file only |

## 0. Verdict

**Lean module: ACCEPT (Kernel-verified, module replay).** The module compiles with warnings as errors on Hail. All 45 module declarations, generated names included, use only `propext`, `Classical.choice` and `Quot.sound`. `leanchecker` replays the module. The printed types match the note.

**Note: ACCEPT WITH MINOR REVISIONS.** Every mathematical claim I checked holds. The cuts, the retention rule, the observation, the quantifiers and the remaining duty are all stated correctly. The minor revisions M1 to M5 in §6 clarify the note. None changes a Lean statement.

**Combined A/B verdict: CONNECTED AT THE TRANSFER STEP ONLY. A's conclusions remain a Paper proof.** `normal_of_truncated` now uses exactly A's schedule, cuts, retention rule and true observation *Z*\*<sub>*n*</sub>. The observation is taken at center zero, with the projection template and dimension one (§2). The step from A's retained uncentered prefix bounds to `NormalIn b` is therefore kernel-verified for A's partition. The core of A has no Lean declaration. That core consists of the potential bound (§3), the restored conditional means (§5) and the full-prefix argument (§6). The registry rule for `lean+paper` requires a kernel-checked core, so A stays **`paper`**. No benchmark status changes.

| # | Claim in the note | Verdict |
|---|---|---|
| 1 | The schedule *K* = max(3, ⌊∛*r*⌋), *w* = ⌊*K*/3⌋, *E* = 3*N* − 2(*N* mod *w*) and *a*<sub>*r*</sub> = ⌈*N*/α⌉ is A's | ACCEPT |
| 2 | `upper_eq`: the integer cut equals A's real-clock *B*<sub>*n*</sub> + *K* on every start | ACCEPT |
| 3 | Retention means *B*<sub>*n*</sub> ≥ *N* + 2*K* and *u*<sub>*n*</sub> < *E*, which is A's *l*<sub>*n*</sub> ≥ *N*, *u*<sub>*n*</sub> < *E* | ACCEPT |
| 4 | `PrefixSmall` quantifiers: all ε, eventually in *r*, every *M* in Icc(*a*<sub>*r*</sub>, *a*<sub>*r*+1</sub>), retained starts in Ico(*a*<sub>*r*</sub>, *M*) | ACCEPT |
| 5 | The upper test is inactive from *r* = 12. Omissions in any subset of a shell are at most (*r* + 2*K* + 1)/α + 1 | ACCEPT. The lower test is exactly tick ≥ *N* + *r* + 2*K* + 1 (§3) |
| 6 | Tail *H*/((*u* + 1)3<sup>*u*</sup>), *b*<sup>*n*</sup>3<sup>*K*</sup> ≤ 9(*u*<sub>*n*</sub> + 1)3<sup>*u*<sub>*n*</sub></sup>, restoration with 18π\|*h*\|*H*/3<sup>*K*</sup> | ACCEPT |
| 7 | `normal_of_truncated` and the all-bases corollary via `radix` | ACCEPT. A conditional implication |
| 8 | `greedy_step_of_min` covers every minimizer, including lexicographic ties | ACCEPT. Exercised on a genuine tie (§1) |
| 9 | Scope: no `Om`, no permutation law. The first Lean obligation for A is `∀ h ≠ 0, PrefixSmall …` | ACCEPT |

## 1. Hail replay

The coordinator tree `~/p85-coord-88ea2dba/src` (HEAD `6c6be766`, with four uncommitted generated files) was only read. All git calls used `GIT_OPTIONAL_LOCKS=0`. In a fresh `mktemp -d ~/p85_Brc1.XXXXXX` directory I extracted `git archive HEAD` of that tree and **copied** its `.lake` (build and packages, 5.7 GB) with `cp -a`. A symlinked cache would not do. The note's replay writes `.olean` files into `.lake/build`, and the cached Mathlib lacks `NthRootLemmas`, so a build would write into `.lake/packages`. On Windows I made an LF overlay with `git -c core.autocrlf=false archive 9d92e1d4 NormalityChecker notes/phase85/Formal` (SHA-256 `f8a83372…1f62`) and sent it with `scp`. I extracted the overlay over the copy.

| Item | Result |
|---|---|
| Host, toolchain | Hail. Lean 4.36.0 (commit `611c117b`), Lake 5.0.0 |
| Source identity | After the overlay, `git write-tree --prefix=NormalityChecker/` gives `f968fa5989b468039d08d55f3ede4b34757e7819`, which equals `9d92e1d4:NormalityChecker`. The new file has no CR bytes. Between the note's base `9a6996b3` and `6c6be766`, nothing differs under `NormalityChecker/`, `lake-manifest.json` or `lean-toolchain` |
| Blobs in replay order | `3682e4e4`, `9110f835`, `8ccfa65f`, `ff1e8e1c`, `33a4166e`, as the note states. The SHA-256 prefix of Phase85Deterministic is `362341f616fbd476` |
| Build | `lake build Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas` finished all 1728 jobs. All five modules compiled with `-DwarningAsError=true`, as in the note |
| Kernel | `leanchecker NormalityChecker.Phase85Deterministic` exited with 0. A missing module name exited with 1 (negative control) |
| Note's audit block | I extracted it verbatim from the note (39 lines) and it exited with 0. It printed *Checked 45 declarations*. `normal_of_truncated` and `greedy_step_of_min` use the three standard axioms, and all four note examples elaborate |
| Supplementary checks (`extra.lean`, SHA-256 `a7e8a282…9e16`) | `#check` of `normal_of_truncated`, `PrefixSmall`, `retained`, `upper_eq`, `discarded_le`, `restore`, `transfer` and `greedy_step_of_min` prints the types used in §§2–5. `#print axioms` for `transfer`, `restore`, `discarded_small`, `upper_eq` and `value_tail` gives the three standard axioms. The `decide` checks pass: *K* 0 = 3, width 0 = 1, *K* 26 = *K* 27 = 3, *K* 64 = 4, *K* 125 = 5, *K* 343 = 7, width 342 = 2, *K* 729 = 9, width 729 = 3. `decide +kernel` checks width *r* = 1 for every 1 ≤ *r* < 216, which is A's “exactly 1 ≤ *r* < 216”. `decide` gives remainderStart 216 = 3·3²¹⁶ − 2 (*s* = 1) and Bc 12 (*N* + 19) = *N* + 7, Bc 12 (*N* + 18) = *N* + 5. The upper cut at the last tick 3¹³ − 1 of shell 12 is below *E*. `through` is inclusive at *u* + 1. A genuine tie (§4) also passes. The whole file exited with 0 |
| Negative controls | Each exited with 1 with *decide proved that the proposition … is false*: width 216 = 18, *K* 215 = 6, retention at tick 3²¹⁶ + 228 and Bc 12 (*N* + 18) = *N* + 6 |
| Original tree | HEAD `6c6be766` and `git status --porcelain` SHA-256 `35a3dc61…80d0` were unchanged after the run. `find` showed no file newer than a marker made before the run, `.git` excluded. The isolated copy was then deleted. The script and logs remain in `~/p85_Brc1_in` |

## 2. Exact cuts against A §1

| Quantity | A §1 | Lean | Check |
|---|---|---|---|
| *N*, *K*, *w* | 3<sup>*r*</sup>, max(3, ⌊∛*r*⌋), ⌊*K*/3⌋ | `3 ^ r`, `max 3 (Nat.nthRoot 3 r)`, `K r / 3` | `Nat.nthRoot` is the floor root (`le_nthRoot_iff`). Values in §1 |
| *E* | 3*N* − 2*s*, *s* = *N* − *qw* | `3 * 3 ^ r - 2 * (3 ^ r % width r)` | *N* − ⌊*N*/*w*⌋*w* = *N* mod *w*. The natural subtraction is exact because *N* mod *w* < *N* |
| Starts | integers *n* with *N* ≤ α*n* < 3*N* | `Ico ⌈3^r/α⌉₊ ⌈3^(r+1)/α⌉₊`, and `mem_starts` gives 3<sup>*r*</sup> ≤ ⌊α*n*⌋ < 3<sup>*r*+1</sup> | Equal, since α*n* ≥ *N* ⟺ ⌊α*n*⌋ ≥ *N* for integer *N* |
| *B*<sub>*n*</sub> | 2⌊(α*n* − *r*)/2⌋, the greatest even *B* with 3<sup>*r*+*B*</sup> ≤ *b*<sup>*n*</sup> | `Bc r (tick n) = 2 * ((⌊αn⌋ - r) / 2)` | `upper_eq` proves equality in ℤ on every start. The ℕ subtraction is harmless since *r* < 3<sup>*r*</sup> ≤ tick |
| *l*<sub>*n*</sub> ≥ *N* | *B*<sub>*n*</sub> − 2*K* ≥ *N* | `3 ^ r + 2 * K r ≤ Bc …` | Addition form, as A requires. No truncated subtraction |
| *u*<sub>*n*</sub> | *B*<sub>*n*</sub> + *K* | `upper B r n = Bc … + K r` | Identical |
| *u*<sub>*n*</sub> < *E* | retain | `upper B r n < remainderStart r` | Identical |
| Observation | *Z*\*<sub>*n*</sub> = *e*(*hb*<sup>*n*</sup>(*y*′ + *f*(*X*<sub>*u*<sub>*n*</sub></sub>))) with *X*<sub>*t*</sub> = Σ<sub>*m*≤*t*, odd</sub> *a*<sub>*m*</sub>*v*<sub>λ(*m*)</sub> | `phase (h * (b ^ n * through label c (upper B r n)))`, with `through u` summing over `range (u + 1)` | Equal at *y*′ = 0, *f* = *x*₁ and *d* = 1, *v* = *c*. The sum includes *m* = *u*<sub>*n*</sub>, the slot *m* = 1 and every remainder label |

The two sides of the first retained tick at shell 216 are correct. *N* is odd, so for tick *N* + 228 the difference *s* − *r* = *N* + 12 is odd and Bc = *N* + 11 < *N* + 12. For tick *N* + 229, Bc = *N* + 13 and *u* = *N* + 19. My shell-12 check gives the same pattern (*N* + 18 is discarded and *N* + 19 is retained).

## 3. Retained versus all starts

* **Upper test.** `upper_lt` holds from *r* = 12 for **every** start. Since tick ≤ 3*N* − 1, *u* ≤ 3*N* − 1 − *r* + *K*. Also 2(*N* mod *w*) ≤ 2*w* − 2 ≤ 2*K*/3 − 2 and 4*K* ≤ *r* (`four_K_le`), so *u* < *E*. A's second omission class *x* ≥ 3*N* − 2*s* − *K* is therefore empty from shell 12 on. Its bound O<sub>*r*</sub> = 2(*r* + 3*K* + 2*w* + 2) + 2 is valid but not sharp.
* **Lower test.** *N* + 2*K* is odd. So 2⌊(*s* − *r*)/2⌋ ≥ *N* + 2*K* holds exactly when *s* − *r* ≥ *N* + 2*K* + 1. From shell 12 the discarded starts are therefore **exactly** those with ⌊α*n*⌋ < *N* + *r* + 2*K* + 1. These are the Phase 83 unsafe starts, and `card_unsafe_le` counts them without loss. Lean proves only the inclusion it needs. The equality is my paper remark, checked by `decide` at shells 12 and 216.
* **Charging.** `restore` bounds the full sum over an arbitrary finite *S* by three terms: the retained projection sum, one per omission, and \|*S*\|·`error`. The omissions can sit anywhere, including a final run of discarded starts. `discarded_small` is uniform over all *S* ⊆ starts *r*. `transfer` takes *S* = Ico(*a*<sub>*r*</sub>, *a*<sub>*r*</sub> + *t*) for every *t* up to the shell length. It splits ε into three parts: `PrefixSmall` at ε/3, omissions at ε/3, and 5*N*·ε/15 for the tails using card ≤ 4*N* + 1 ≤ 5*N*. Then `tendsto_prefix_avg_of_shell_prefix_small` converts every shell prefix into a Cesàro limit over all *M*. No hypothesis on discarded phases enters, and none is needed.
* **Tail.** `value_tail` majorizes the tail over **all** integers above *u*, odd or not, keeping the factor 1/(*u* + 1). That gives *H*·2/(*u* + 1)·(1/3)<sup>*u*+1</sup>·3/2 = *H*/((*u* + 1)3<sup>*u*</sup>). With `power_le` (*b*<sup>*n*</sup> ≤ 3·3<sup>tick</sup>), tick + *K* ≤ *u* + *r* + 1 and 3<sup>*r*</sup> ≤ *u* + 1 (from *u* ≥ *N*), the error is 2π\|*h*\|·9*H*/3<sup>*K*</sup> = 18π\|*h*\|*H*/3<sup>*K*</sup>. It tends to 0 because *K* → ∞ (`K_tendsto`), at a fixed rate for each *h*.

## 4. Tied minimizers

`greedy_step_of_min` assumes three things: *a* ∈ *S*, *a* minimizes the potential over *S*, and the premises of `greedy_step`. Under these, *a* has potential at most Φ(*f*) + \|tests\|*L*². The proof takes the existence witness *b* of `greedy_step` and uses Φ(*a*) ≤ Φ(*b*). Every minimizer is covered, including A's lexicographically first child. My supplementary example takes *S* = Fin 2, one test, *f* = 0 and increments +1, −1. Both children tie, and the lemma applies to the **second** child. The zero sum over `S` is an unweighted sum, so it corresponds to equal child weights. That is exactly A's average over the *w*! permutations. With *L* = 32*K* the bound is 1024·\|tests\|·*K*², which is A's 1024*T*′*K*². Neither premise is instantiated with A's forecasts, as the note says.

## 5. Quantifiers and remaining duties

* `normal_of_truncated B label hb hc hp` quantifies `label` and `c` independently. For a fixed partition the implication therefore holds for every bounded *c* chosen afterwards, noncomputable choices included. This is A's order: the partition first, then the columns. In `PrefixSmall` the threshold *r*₀ may depend on `label`, *c*, the mesh, *h* and ε, and it is uniform in *M* within a shell. A's tests cover only *b* ≤ *r*, \|*h*\| ≤ *r* and height ≤ *K*. Under “eventually” these restrictions cost nothing.
* The all-bases example applies `normal_of_truncated` at each `radix b hb`. The premise is per base and per *h*. No uniformity across bases is assumed or needed.
* **First unmet hypothesis for A**, with its type: `∀ h : ℤ, h ≠ 0 → PrefixSmall (Phase85Mesh.radix b hb) λ_A c h`, where λ<sub>A</sub> : ℕ → ℕ is A's label function and *c* is bounded and nonconstant. No Lean definition of λ<sub>A</sub> exists. On paper this premise is the combination of A §3 and §6, which bound the centered sums Σ*Y*\*<sub>*n*</sub> for all retained prefixes (with \|*Y*<sub>*n*</sub> − *Y*\*<sub>*n*</sub>\| ≤ 26/*D*), and A §5, which bounds the restored means Σ*A*\*<sub>*n*</sub> on the same retained starts. A §5's separation holds for the projection template because ∇*f* = 1 and \|*c*<sub>*u*</sub> − *c*<sub>*v*</sub>\| ≥ 1. The note correctly says that the centered surrogate estimate alone cannot supply the premise.
* Outside the formal claim: A's labelling algorithm, the forecast tables, the zero-sum and 32*K* premises for those forecasts, the eight-block disclosure, bit cost, dimension *d* > 1, nonlinear and rational conclusions, moduli and the computable field.
* **Integration (coordinator).** `Phase85Deterministic` is in no unit of `docs/data/lean-units.toml`, not in `Audit.lean` and not in the declaration indexes. It imports `Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas`, which the integrated cache on Hail has not built. `lake build` will build it.

## 6. Status of R1–R6 and minor revisions

| Repair | Status at `9d92e1d4` |
|---|---|
| R1 (scope of the `Om` lemma) | Done in `b949f4f1`. [Formal/README](../../notes/phase85/Formal/README.md#deterministic-interface-and-remaining-work) restricts the old lemma to LS-39/Phase 84 widths and keeps A as a Paper proof |
| R2 (Lean link to A's schedule) | **Done for the transfer** by a different and simpler route. R2 proposed rebuilding `Om` over an abstract schedule. The new module avoids any sample space and takes the label function directly. Its premise is the test R2 named: the true *Z*\*<sub>*n*</sub> at zero center and projection template on A's cuts. R2's capacity and entropy hypotheses belong to the almost-sure route and are not needed here |
| R3 (every minimizer, equal weights) | Done: `greedy_step_of_min`, plus the README and the note |
| R4 (provenance) | Done by blob IDs: full IDs in README for the four earlier modules, short IDs in the note for all five. `.gitattributes` still has no `*.lean text eol=lf` rule, so a CRLF checkout can still replay different bytes |
| R5 (links) | Done (`#L255`, `#L40`). Every anchor in the new note resolves to the named declaration: L16, L53, L130, L184, L213, L238, L276, Phase83 L111/L619, Correlations L113, Mesh L19, Patterns L633, `B-review#7-required-repairs` and `Efficient#1-the-finite-family` |
| R6 (integration) | Done for the four earlier modules (`7f98a363`, `6c6be766`). Open for `Phase85Deterministic` (§5) |

Minor revisions (note only):

* **M1.** The display after “Hence” is set as `$`, newline, formula, newline, `$`. It may not render on GitHub, so use a `$$` block. I did not render it because this review made no external upload.
* **M2.** State that `value label c` is the series over *m*. It equals A's Σ<sub>*i*</sub> *c*<sub>*i*</sub>*W*<sub>*i*</sub> by absolute convergence. This is a one-line paper step and not in Lean.
* **M3.** Say that the implication also holds for constant *c*. For *c* ≡ 1 the premise is then equivalent to normality of ln 2, which is Open. Nonconstancy is needed only to discharge the premise.
* **M4.** Warn that the replay commands overwrite `.olean` files in `.lake/build` and build a Mathlib file into `.lake/packages`. Run them only in a disposable copy with a **copied**, not symlinked, `.lake`.
* **M5.** Add a link from Formal/README's *Deterministic interface* section to Deterministic.md. The README still ends the A discussion with “No outcome in `Om` encodes that partition”. That remains true, but a reader no longer finds the new transfer.

Rechecked `9d92e1d4`. Cross-model review is not independent human peer review.
