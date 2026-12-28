# Phase 94 Package H review

**ACCEPT WITH MINOR NOTES** · **0 Blocker / 0 Major / 7 Minor**

I audited commit `cd4b968da71537f87fc93e4284728540047526ef`, tree `0cfdedc00379ba820e427270f238538b3eceef34`. The three A1 lower laws and the signed E3 edge inequality are **proved as written**. Their formal statements preserve the hypotheses, observables and quantifier order. The seven findings concern the description of the results and their examples. None changes a proof or requires weakening a main conclusion.

Independent cross-family review by OpenAI `gpt-6.3-astra` in a fresh review worktree. The phase ledger at this pin assigns H to `gemini-4-carbon`. I read both complete Lean sources, the [formal guide](../../notes/phase94/Formal/README.md) and [replay receipt](../../notes/phase94/Formal/Replay.md) against [dispatch §H](../../docs/phase94-dispatch.md#h--reusable-lean-4-work), [A1](../../notes/phase94/Fourier/Lower/README.md) and [E3](../../notes/phase94/Periods/README.md#e3-disagreement-for-a-rational-logarithmic-shift). Below, L and R denote [Phase94FourierLower.lean](../../NormalityChecker/Phase94FourierLower.lean) and [Phase94FourierRange.lean](../../NormalityChecker/Phase94FourierRange.lean). Guide locators refer to `notes/phase94/Formal/README.md`.

## Findings and resolution tests

1. **Minor · Interface and dependency names.** Guide:59 puts *x* last. L:1003–1008 uses `blockArcCount b x s_arc ℓ_arc r m`. Guide:65 should distinguish `erealLogENat` (log only) from `scaledLogRange` (division by *N*, R:471–480). Guide:80,86 should credit Mathlib's `Mathlib.Analysis.Fourier.AddCircle` for `span_fourier_closure_eq_top` and cite `MeasureTheory.ae_eventually_notMem` at R:657,1172. The named `MeasureTheory.ae_limsup_eq_zero` is absent from the imported environment. **Test** the event equality by `rfl` with *x* second, inspect both log definitions and run `#check` on the corrected references.
2. **Minor · Missing hypotheses.** Guide:177 states an implication false for *c*₀ = −2, *ρ* = 0, *m* = 2. L:1046 requires 0 ≤ *c*₀. Guide:179 omits integrability under a finite measure (L:1064–1067). Continuity and nonnegativity alone do not ensure integrability on ℝ. Guide:64,223–227 need positive *M*, *m*₀ for the block bounds, and Guide:240 should quantify the input comparisons over all *N* (R:499–501). **Test** against the explicit binders of these declarations and check that *m*₀ = 0 and the negative constant example are excluded.
3. **Minor · Derived bounds presented as signatures.** Guide:168–171,251 compress several steps. L:906–909 sums **all** frequencies for any finite measure. Splitting off `(c 0)^m` uses probability normalization and *K* < *b*. At mass two and constant polynomial one the integral is two. L:920–924 gives the sharper deviation estimate. L:949–952,967–973 export the coarser upper bounds, the real one without an extra sign premise on the mean. R:965–968 exports two bounds on the integral as a conjunction. **Test** by matching the conclusions in Replay.md:320–345,627–637 and labelling intermediate deductions separately.
4. **Minor · Exact scope of A1 auxiliaries.** Guide:15,80,205–207 should distinguish the exported existence of a positive tilt from A1:119–133's prescribed log odds. L:1993–1997,2106 uses those exact odds internally, but L:1978–1988,2113–2126 existentially quantifies the tilt. The kernel proof supplies everything used in the lower laws. Also, L:2203–2209 proves the deterministic clustering step of Phase 93 Proposition 5.4(2). The mixture's decay and exceptional probability remain paper deductions. **Test** by reading the existential binders and checking which of A1:77–99's measure claims occur in the clustering conclusion.
5. **Minor · Boundary example inputs.** Guide:228 and R:21–22,245–254 associate the first three splits with A1 §8. A1's 1754, 1755, 1756 are *N*. With *s* = 54 the retained *M* values are 1700, 1701, 1702 and *m*₀ = 1701. Lean instead tests *M* = 1754, 1755, 1756 and *m*₀ = 1755. Both exercise offsets −1, 0, 1. The 4096 case agrees exactly. **Test** by labelling the first triple as analogous or using the actual inputs. I reproduced `Fourier/Lower/expected.txt:5` with `python3 -I -B verify.py --check expected.txt` and proved the three actual singleton-list equalities with `by decide` on Hail.
6. **Minor · Truncated inventory formulas.** Guide:105–107,118,149,169,171,187–188,190–191 contain unescaped ASCII vertical bars inside table cells. Markdown-it with tables enabled cut off the third cell on all eleven rows. **Test** by escaping the bars or using Unicode absolute-value signs. An in-memory escape pass reduced the number of third cells with broken code spans from eleven to zero.
7. **Minor · Summability proof comment.** R:1615 mentions the denominator 720. The actual elementary argument at R:1616–1626 proves `exp u ≥ (u/6)^6` for *u* ≥ 0, with denominator 46656. This suffices for the weighted series. **Test** by matching the comment to `hexp_ge_pow6` and the resulting constant `(6 / c)^6`.

## Mathematical correspondence

**Passed · Domain and observables.** `Basic.lean:15–26`, `BinaryDiscrepancy.lean:11–13` and `Phase93RangeCore.lean:61–73,370–377,914–937,1032–1037` use the fractional parts of `b^i x` for 0 ≤ *i* < *N*, half-open tests, absolute errors and contiguous integer bases beginning at two. Omitting empty intervals from the extreme supremum removes only zeros. Passage includes equality. The persistent predicate tests **every** *M* ≥ *N* at the original tolerance. Failure at two gives range one. Infinite ranges map to +∞ in R:477–480.

L:868–869 uses the negative integer character with `phase` from `Correlations.lean:46–47`. Each final law requires a Borel probability on ℝ. A circle law in A1's [0,1) coordinates extends by inclusion, and a full Borel witness restricts back to [0,1). Integer translations preserve the characters and orbit. For decreasing envelopes on *H* ≥ 1 the pointwise integer bound implies the supremum bound by taking all |*h*| ≥ *H*. The converse sets *H* = |*h*|. The polynomial hypothesis forces *L* ≥ 0 already at *h* = 1.

I separately instantiated all three laws in Lean with Lebesgue measure restricted to [0,1). I checked mass one and vanishing nonzero coefficients using `integral_phase_int`, then specialized the polynomial result at *L* = 0, *σ* = 1 and extracted passage for every *M* ≥ *N* and 2 ≤ *b* ≤ ⌊exp(*λN*)⌋. This also tests non-vacuity and the direction of persistence.

**Passed · From rows to failure probability.** L:84–233,262–370,625–761 uses the full integer box from `Phase93RangeTransfer.lean:168–174`. The first nonzero digit survives reduction modulo *b* for *K* < *b*. Thus only the zero row contributes at zero and every other frequency has modulus at least *bʳ* ≥ *bˢ*. The product expansion groups complete fibres before applying the triangle inequality. It permits the collision at (*K*, *b*) = (2,3) and detects the two extra zero rows at (2,2), including their integral contribution (L:775–863). L:906–1171 integrates against the coefficient at −ξ and bounds the strict hit event by a nonnegative integrable product. This gives both real and extended measure bounds with cost exp(−*ρm*) + *CᵐT*. No independence assumption enters.

**Passed · Grid and rate.** L:1313–1389 preserves strict excess on both samples for the same active arc, excluding length zero and *p* + *d* ≥ 1. L:1394–1399,1474–1609,1727–1869 takes the genuine KL infimum over 0 < *p* < 1 − *r*. The midpoint supplies feasibility. Pinsker gives *I*(*r*) ≥ 2*r*² > 0. Joint convexity, feasible near-minimizers and secant bounds give continuity on (0,1). L:1913–2197 covers wrapping endpoints, uses the circle trapezoid and trigonometric density, takes real parts and pads degrees. Strict mean slack survives the approximation. The common *K*, *C* precede the choice of base and length.

**Passed · Fixed bases and growing ranges.** R:892–1269 bounds each off-diagonal pair with larger index *j* by a dyadic envelope at `2^(j−1)`. The weighted sum of *j Wⱼ* is finite. Chebyshev at squares, first Borel–Cantelli, countable intersection over bases, characters and precisions, and at most 2*k* extra terms after *k*² yield Weyl convergence and absolute normality. R:1360–1395,1613–1745 discharge the envelope assumptions. R:1336–1601 chooses the polynomial cutoff after the grid and sums a geometric bound over the growing window. R:70–243,349–454,1749–2059 keeps the whole suffix at equality, merges the final residue, and charges the first term at the block scale only in the long case. The remaining sum is bounded by a geometric term plus a constant times *N*⁻⁴.

**Passed · One set and exact rates.** R:638–700 combines finitely many small bases with summable large-base failures. At each later *M* the exponential floor dominates its value at *N*. R:460–579,724–887 gives all four ranges, controls floor loss by log(2)/*N* and removes a measurable null cover for the countable rational pairs. Continuity supplies *r* < *ε* and *λ* < *q* < *I*(*r*). R:1336–1359,2068–2092 put one measurable Ω of mass one before *x*, every real 0 < *ε* < 1 and every 0 < *λ* < *I*(*ε*). All four eventual bounds and all four liminf bounds follow. R:2100–2206 chooses one decay constant per pair and proves the uniform scale estimate. R:2228–2487 uses a smaller positive rate per rational tolerance under one fixed constant. Its conclusion is simultaneous positivity, exactly A1 Corollary 2.1. The final laws assume no majorant, summability, passage or normality conclusion. Endpoint passage, effective onset, A1 Lemma 5's explicit exceptional bound and upper laws fall outside these results.

**Passed · E3.** R:2493–2651 uses integer floors for arbitrary signed reals. After cancellation of the common two-place word, the three residual floors are all zero for *s* ≥ *t* (including equality), all −1 for *s* < *t*. The digits are therefore 00 or two copies of *b* − 1. R:2654–2714 sums through the last edge, giving `C_N + e_1 + e_N ≤ 2 H_N` for *N* ≥ 2, including *N* = 2. R:2720–2773 gives 010 at *x* = 1/*b*² against zero and no mismatches for log 1. I also checked the empty edge set at *N* = 1 and the binary borrow for *x* = −1, *y* = 1/8 in Lean. The CC-90 application remains a paper deduction and the general BSD application remains conditional. The earlier statement in `Periods/README.md:16` predates this formalization.

## Independent Hail transcript summary

A fresh detached checkout matched the audited commit and tree. I copied the dependency cache from `~/p90-verify-C2` and built the missing Phase 93 prerequisites locally on Hail. Both H outputs were absent before compilation. The guide's `8e04d573` is an ancestor with unchanged Lean prerequisites. The immediate parent of this integrated H commit is `9844c179`.

Hail ran Linux x86-64, Lean 4.36.0 `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. I used `LEAN_NUM_THREADS=2` and `systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0` for compilation, replay and the audits. For each module in dependency order I ran `lake env lean -j2 -DwarningAsError=true -o "$out.olean" -i "$out.ilean" "$f.lean"`, then `lake env leanchecker -v NormalityChecker.Phase94Fourier$m` for both modules.

| Module | Compile exit / warnings | Replay exit | All | Public defs + theorems | Other |
| --- | --- | --- | ---: | ---: | ---: |
| Lower | 0 / 0, 16.388 s | 0, 6.403 s | 190 | 16 + 78 = 94 | 96 |
| Range | 0 / 0, 18.485 s | 0, 6.363 s | 144 | 8 + 29 = 37 | 107 |
| Total | Both compiler logs empty | Both named replays observed | 334 | 24 + 107 = 131 | 203 |

Raw Git blobs and SHA-256 digests matched on Windows via raw object reads and on Hail before and after replay.

| Module | Git blob | SHA-256 |
| --- | --- | --- |
| Lower | `44401290ad0b5d3609d3b7af742fec8c2f7d8a8f` | `dc31e226c5d86a181591a81448e787591bcf22707ec2326e02c3c4c7db5fc136` |
| Range | `c2991d80e15e7513ddfef098c734aef4fbe1bbd0` | `bcd12560877de21bdbe6497d5e43e6ac485a0b570509788f8e12d173d027b965` |

**Independent audit, exit 0.** I enumerated environment constants by owning module, checked the sorted names for exact equality with each module's `constNames`, rejected axiom declarations and unsafe constants, and ran `Lean.collectAxioms` before any visibility filtering could exclude a name. Of 334 distinct names, 7 had no axioms, 26 used only `propext`, 62 used `propext` and `Quot.sound`, and 239 used those two plus `Classical.choice`. Zero `sorryAx`, zero `Lean.ofReduceBool`, zero new axioms, zero other dependencies outside the allowlist. Both sources also contained zero `sorry`, `admit` or `native_decide` tokens. A separate `#check` run resolved all 131 public declarations. Their names, kinds, order and section counts match the guide.

<details>
<summary>Independent Lean audit, reproduced here because the staging files were deleted</summary>

```lean
import NormalityChecker.Phase94FourierLower
import NormalityChecker.Phase94FourierRange
import Lean.Util.CollectAxioms

open Lean
set_option maxHeartbeats 0 in
run_cmd do
  let e ← getEnv
  let permitted : NameSet := [``Quot.sound, ``Classical.choice, ``propext].foldl (fun s n => s.insert n) {}
  for (modName, size, visible) in [(`NormalityChecker.Phase94FourierLower, 190, 94),
                                    (`NormalityChecker.Phase94FourierRange, 144, 37)] do
    let some modId := e.getModuleIdx? modName | throwError "module absent"
    let byOwner := e.constants.fold (init := #[]) fun acc nm _ =>
      if e.getModuleIdxFor? nm == some modId then acc.push nm else acc
    let seq := byOwner.qsort Name.lt
    unless seq == e.header.moduleData[modId.toNat]!.constNames.qsort Name.lt do
      throwError "inconsistent enumeration for {modName}"
    let mut count := 0
    for nm in seq do
      let some ci := e.find? nm | throwError "lookup failure {nm}"
      if ci.isUnsafe then throwError "unsafe {nm}"
      let kind ← match ci with
        | .axiomInfo _ => throwError "new axiom {nm}"
        | .thmInfo _ => pure "theorem"
        | .defnInfo _ => pure "def"
        | _ => pure "other"
      let deps ← collectAxioms nm
      for ax in deps do
        unless permitted.contains ax do throwError "forbidden axiom {nm} -> {ax}"
      let vis := !(isPrivateName nm || nm.isInternalDetail)
      if vis then count := count + 1
      IO.println s!"ENTRY|{modName}|{nm}|{kind}|{vis}|{deps}"
    IO.println s!"TOTAL|{modName}|{seq.size}|{count}"
    unless count == visible && seq.size == size do throwError "wrong count {modName}"
```

The LF script SHA-256 was `8f942a4a398bcd829a4e68f183b54102572ca1e725c1d47aef5571df1bef4360`. Its output SHA-256 was `239649653586c6e18a651b27a4f2d3b8d6cf2e20dac6ef945f172d1ced97ce21`.

</details>

**Receipt comparison, exit 0.** Separately running Replay.md:58–220 reproduced every displayed signature and dependency line. The 95 distinct `#check` and 38 distinct `#print axioms` commands are excerpts from the exhaustively audited inventory. All four SHA-256 values in Replay.md:49–51 matched.

| Input | SHA-256 |
| --- | --- |
| LF receipt script | `19651e0c37f2aebee7db5abef348c844b692310423cc7dd1024f2247955ed4a6` |
| Raw log | `d2b180fba84ec1acbbc7e553f822f9984e748d37f855e711d0f646f989dc3b29` |
| Normalized log, 5,617 tokens | `a498878437c0fc3a4d0aa71007047110d6a10c28b50fa7892c891b953fdb3486` |
| With both checker lines, 5,621 tokens | `d9aa7fa5ff8ab0e939994b4634883415f0088ff0978b36d6b01b562c1b92c806` |

**Integration boundary.** L:3–10 imports the two Phase 93 range modules and `FourierTest` plus Mathlib. R:3–5 imports L plus Mathlib. With H assigned to `NormalityLogSeries` in memory, the project import closure has 5 LogSeries and 13 Core modules, is acyclic and uses the existing edge to `NormalityCore` (`docs/data/lean-units.toml:75–79,133–134`). The repository's graph check with the corresponding in-memory Lake block returned no errors.

At the actual pin `python3 -B scripts/lean_units.py check` exited 1 for the two unassigned modules. `python3 -B scripts/portal.py check` exited 1 for the same omissions and the stale dependency map. An in-memory regeneration changed only `modules_parsed` from 468 to 470 in that JSON. The portal's eight registry warnings are separate from H's empty compiler logs. These are pending shared integration tasks under dispatch:33 and Guide:24–39. Package I should assign both modules, sync the units, regenerate the figures and rerun both checks before phase acceptance. I changed no shared files. The Hail staging tree, including every temporary script and log, was removed and absence verified.

Finite checks certify only the finite inputs evaluated. No individual benchmark status follows from these metric laws. Cross-model review and kernel checking are not independent human peer review.
