# Phase 48 R-Jacobi: adversarial review of `NormalityChecker/JacobiTripleProduct.lean`

- **Reviewer:** Claude Opus 5.5 (cross-provider red-team of Astra's module)
- **Date:** 2026-12-04
- **File under review:** `NormalityChecker/JacobiTripleProduct.lean` (2,748 lines; lines 2546–2748 are the reproduced Apache License 2.0)
- **SHA-256:** `dd5a887eb6c436d3b46ff2e14801a3cbe93ee229d2f37c94a80e2b4f60088aa0`
- **Scope:** the seven public theorems, the private proof chain they depend on, attribution, and hygiene. I ran no git commands. This note is the only file I touched.

> Cross-provider AI review is not independent human peer review.

## Verdict: **Accept with minor fixes**

I found no Critical or Major issue. All seven public theorems state the intended identities with the correct indexing. They are kernel-checked on Hail with only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. None of them relies on Lean's `tprod = 1` or `tsum = 0` default for non-convergent products and series. The private proofs establish genuine `Multipliable`/`HasProd` and `Summable`/`HasSum` facts. Four independent probe proofs, which use none of the module's private lemmas, confirm the same for the real-valued public statements (§3).

The minor findings below cover attribution completeness (m1), statement hardening (m2), stale docstrings elsewhere that the new file contradicts (m3, m4), release integration (m5) and cosmetics (m6, m7). None of them affects soundness.

---

## 1. Kernel replay and hygiene (Hail, read-only)

| Check | Result |
|---|---|
| Local SHA-256 | `dd5a887e…8aa0` ✔ (the file has no CR bytes, so the raw and LF-normalized hashes agree) |
| Hail SHA-256 (`~/phase38-full-gate/NormalityChecker/JacobiTripleProduct.lean`) | `dd5a887e…8aa0` ✔ identical |
| Whole-word grep for `sorry admit axiom native_decide unsafe implemented_by extern opaque`, local and Hail | no matches (local count 0; Hail `grep` exit 1) ✔ |
| `lake build --no-build NormalityChecker.JacobiTripleProduct` (Hail) | `All targets up-to-date (7361 jobs)`. The olean (23:15:24) is newer than the source (23:15:17), and nothing was rebuilt. ✔ |
| `lake env leanchecker NormalityChecker.JacobiTripleProduct` (Hail) | exit 0, no output, 5.7 s ✔ |
| `#print axioms` on all 7 public theorems (Hail, `/tmp` probe file) | each depends on `[propext, Classical.choice, Quot.sound]` only ✔ |
| Private helpers exported? | No. `#check @…Ch02.hasProd_jacobiProductNatFactor` from an importing file gives `Unknown identifier`. Only the 7 `public theorem`s form the interface. |
| Temporary files | `/tmp/rjacobi_opus_probe.lean` and `/tmp/rjacobi_opus_priv.lean` were deleted, and `ls /tmp/rjacobi_opus*` finds nothing. |

**Dependency drift (informational).** After stripping CRs, `EulerPentagonal.lean`, `CoefficientTransfer.lean` and `SimpleNormalityKernel.lean` hash identically locally and on Hail. `EulerCubeCoverage.lean` differs: local `928fe268…`, Hail `5ddded72…`. The diff is docstring-only, at local lines 13, 1313–1315 and 1319–1322. No statement or proof changed, so the Hail replay certifies the same kernel content. Re-sync Hail before the release gate anyway.

## 2. Line-by-line audit of the public statements

### 2.1 `jacobi_triple_product` (l. 2434–2442)

```
∏' n : ℕ+, (1 - q^(2n)) (1 + z q^(2n-1)) (1 + z⁻¹ q^(2n-1)) = ∑' k : ℤ, z^k q^(k²)   (q, z : ℝ, |q| < 1, z ≠ 0)
```

- **Indexing.** The product runs over `ℕ+`, so `2n - 1 ≥ 1` and truncated natural subtraction never fires. The series uses `zpow` with exponent `k ^ 2 : ℤ`. For `q = 0` the `k = 0` term is `z^0 · 0^0 = 1` and every other term vanishes, which matches the product value 1. This is the classical identity. ✔
- **Transfer to ℂ.** `cast_tprod` (l. 2428–2431) is `IsClosedEmbedding.map_tprod` and holds unconditionally: a closed embedding preserves and reflects multipliability. `Complex.ofReal_tsum` is also unconditional. So the real statement is literally the complexification of `Ch02.jacobiTripleProduct` (l. 1571), and the transfer adds no default-value risk. ✔
- **Non-vacuity of the internal proof.** `Ch03.jacobiTripleProduct_via_finiteJTP` (l. 1555) splits into two cases.
  - `q = 0` is computed explicitly (l. 450–470). The product is `tprod_one` of the constant function 1, a genuine value and not the default. The series is evaluated with `tsum_eq_single`.
  - `q ≠ 0` closes with `tendsto_nhds_unique` (l. 1503). One limit is `Ch02.tendsto_jacobiProductPartial` (l. 349). It comes from `hasProd_jacobiProductNatFactor` (l. 343), which rests on a genuine `Multipliable` proof (l. 335, via `multipliable_one_add_of_summable` with summable norm tails, l. 256–289 and 330–333). The other limit is the symmetric-partial-sum limit from `hasSum_jacobiInfiniteSeries_terms` (l. 355), which rests on `summable_jacobiInfiniteSeries_terms` (l. 238). Both sides are therefore genuine limits of their partial products and partial sums.
  - The `ℕ+ → ℕ` reindexing (l. 156–161) uses the unconditional `tprod_pnat_eq_tprod_succ`.
  - The finite-to-infinite step is dominated convergence (`tendsto_tsum_of_dominated_convergence`, l. 1525) with the summable pair majorant (l. 408, 1545–1553). This matches the module header. ✔

### 2.2 `jacobi_cube_identity` (l. 2445–2451)

```
(∏' n : ℕ, (1 - q^(n+1)))^3 = ∑' k : ℕ, (-1)^k (2k+1) q^(triNum k)   (q : ℝ, |q| < 1)
```

- **Indexing.** The product starts at `n + 1 = 1`, so the identically zero factor `1 - q^0` never appears. `triNum k = k(k+1)/2` (`EulerPentagonal.lean:332`) is unfolded definitionally by `exact` against `Ch04.jacobiIdentity`'s `q^(n(n+1)/2)`. ✔
- **Non-vacuity.** `Ch04.jacobiIdentity` (l. 2359) treats `q = 0` explicitly and otherwise takes a square root `Q` with `Q² = q` (`IsAlgClosed.exists_pow_nat_eq`, l. 2388). It then applies `jacobiIdentity_Q` (l. 2327), which equates two `HasDerivAt` values of `z ↦ jacobiInfiniteProduct Q z` at its simple zero `z = -Q` (`HasDerivAt.unique`, l. 2342).
  - The series-side derivative is a genuine `tsum`, with `Summable` from `summable_jacobiSeriesT'_at` (l. 2052).
  - That `tsum` is identified with the triangular series by `HasSum.of_nat_of_neg_add_one` from two proven `Summable` halves (l. 2069–2100), so the RHS is never a default zero. `tsum_mul_left` (l. 2107) is unconditional in a division ring.
  - The product side `(∏' Ch02.jacobiProductEvenFactor Q k)^3` is multipliable (l. 286), and the even factors are nonzero (l. 291, 322).
  - Probe 3 below independently proves the real RHS series `Summable`. ✔

### 2.3 `euler_pentagonal_theorem` (l. 2460–2474)

```
∏' n : ℕ, (1 - q^(n+1)) = 1 + ∑' k : ℕ, (-1)^(k+1) (q^(pentMinus (k+1)) + q^(pentPlus (k+1)))
```

- **Indexing.** With `j = k + 1 ≥ 1`, the RHS reads `1 + Σ_{j≥1} (-1)^j (q^{j(3j-1)/2} + q^{j(3j+1)/2})`, which expands to `1 - q - q² + q⁵ + q⁷ - …`. ✔
- **Non-vacuity.** The theorem uses Mathlib's independent `hasSum_eulerFunction_pentagonal`, a genuine `HasSum` over ℤ, folded with `.nat_add_neg` and `sum_add_tsum_nat_add 1` using `hs.summable`. The product side is identified by Mathlib's `eulerFunction_eq_tprod`, backed by `hasProd_eulerFunction` (probe 1). ✔
- The docstring is defective; see m4.

### 2.4 `eulerProduct_eq_eulerPentagonalSum` (l. 2506–2510)

`∏' n, (1 - (b:ℝ)⁻¹^(n+1)) = eulerPentagonalSum b` for every `b ≥ 2` with no further hypothesis. The RHS is `coeffSeries b pentCoeff = ∑' m, pentCoeff m / b^m` (`EulerPentagonal.lean:133`, `CoefficientTransfer.lean:52`).

The proof rewrites the product as `eulerFunction b⁻¹` (genuine `HasProd`), unfolds `eulerFunction_def`, and matches coefficients termwise with `coeff_match` (l. 2476–2498). `coeff_match` correctly handles index 0, both pentagonal families and the off-support case, using the existing `pentCoeff_pentMinus` and `pentCoeff_pentPlus` lemmas. `tsum_congr` is unconditional. ✔

### 2.5 `eulerProduct_cube_eq_eulerCubeSum` (l. 2513–2526)

`(∏' n, (1 - (b:ℝ)⁻¹^(n+1)))^3 = eulerCubeSum b` for every `b ≥ 2`. The proof reindexes the triangular series along the strictly monotone, hence injective, map `triNum` with `Function.Injective.tsum_eq`, which is unconditional once the support lies in the range. That support condition is proved at l. 2519–2523. It then matches `jacobiCubeCoeff (triNum k) = (-1)^k (2k+1)` using injectivity of `triNum` (l. 2525–2526). ✔

### 2.6 `eulerProduct_cubed_factors_eq_eulerCubeSum` (l. 2529–2533)

`∏' n, (1 - (b:ℝ)⁻¹^(n+1))^3 = eulerCubeSum b`. The proof uses `HasProd.pow 3` applied to Mathlib's genuine `hasProd_eulerFunction`, so the product of cubed factors is a real `HasProd` limit and not a default. ✔

### 2.7 `eulerCube2_product_coverage_exact` (l. 2536–2542)

```
(∀ w < 2^L, ∃ n, n + L ≤ N ∧ wordAt 2 L ((∏' j, (1 - 2⁻¹^(j+1)))^3) n = w) ↔ exactCoverageThreshold L ≤ N   (L ≥ 5)
```

The proof rewrites the cube of Euler's product to `eulerCubeSum 2` with 2.5, then closes with `exact EulerCubeCoverage.eulerCube2_coverage_exact_iff_wordAt N L hL` (`EulerCubeCoverage.lean:1387`). Because the theorem closes by `exact`, its statement agrees with the source theorem up to definitional unfolding. The quantifiers are unchanged: `∀ w < 2^L`, `∃ n` with `n + L ≤ N`, the same `wordAt 2 L · n`, the same `hL : 5 ≤ L` and the same `exactCoverageThreshold`. `N` is arbitrary. Nothing is shifted or weakened. The threshold controls (`exactCoverageThreshold 5 = 251`, `8 ↦ 28439`, `10 ↦ 514603`, `15 ↦ 536297623`) are kernel-decided at `EulerCubeCoverage.lean:1392–1398`. ✔

### 2.8 Indexing summary

Every product over `ℕ` uses `n + 1` or `j + 1`: l. 2446, 2461, 2507, 2514, 2530, 2538. The single `ℕ+` product (l. 2435–2436) uses `2n` and `2n - 1` with `n ≥ 1`. No product starts at the identically zero factor `1 - q^0`.

## 3. Independent non-vacuity probes (Hail, compiled with exit 0)

The probe file imports only the module and Mathlib; the private helpers are inaccessible, as §1 shows. It proves:

1. `HasProd (fun n : ℕ => 1 - (b:ℝ)⁻¹ ^ (n + 1)) (∏' n : ℕ, (1 - (b:ℝ)⁻¹ ^ (n + 1)))` for `2 ≤ b`, from `hasProd_eulerFunction`. This covers the LHS of 2.4–2.7.
2. `Multipliable (fun n : ℕ+ => (1 - q ^ (2 * n.val)) * (1 + z * q ^ (2 * n.val - 1)) * (1 + z⁻¹ * q ^ (2 * n.val - 1)))` for real `|q| < 1` and any real `z`. This is the exact LHS function of 2.1.
3. `Summable (fun k : ℕ => (-1 : ℝ) ^ k * (2 * (k : ℝ) + 1) * q ^ triNum k)` for real `|q| < 1`. This is the exact RHS function of 2.2.
4. The first (`n = 0`) factor of the radix-2 product is `1 - 1/2`, not `1 - 1`.

The real ℤ-indexed series of 2.1 was not re-proved from scratch. Its summability is established inside the module (l. 238, complex case) and transfers through `Complex.ofReal_tsum`. The proofs of probes 2 and 3 are reproduced in m2 as drop-in public lemmas.

## 4. Findings

### Critical

None.

### Major

None.

### Minor

**m1. The attribution is incomplete under Apache-2.0 §4(b)–(c), and the source book is not credited.** (l. 14–23, 2546–2748)

The header links the upstream repository at a pinned commit (`xiangyazi24/invitation-to-qseries-lean@e8c905a`) and reproduces the full Apache License 2.0 text at the end of the file, which satisfies §4(a). Upstream has no NOTICE file. However:

- The upstream copyright notice is not retained. It reads "Copyright © 2026 Xiang Huang." and sits in the upstream `README.md` (line 119). The appended license copy keeps only the template placeholder `Copyright [yyyy] [name of copyright owner]` (l. 2735).
- The header conflates the book title with the repository. The upstream chapter files credit Hei-Chi Chan, *An Invitation to q-Series* (World Scientific, 2011), Chapters 2–4. This file never names the book's author.
- The §4(b) modification notice is only "adapted to Lean 4.36".
- The repository's top-level `LICENSE` is MIT. Nothing at repository level says that this one file is Apache-2.0.

*Repair.* Replace l. 17–19 with:

> The internal complex-variable proofs (namespace `QseriesFormalization`) are adapted from Chapters 2–4 of the Lean formalization `xiangyazi24/invitation-to-qseries-lean` (commit `e8c905a0f6b3e7ddcb32fefeea79f7bf51ef3b10`), Copyright © 2026 Xiang Huang, licensed under the Apache License 2.0, which is reproduced at the end of this file. That formalization follows Hei-Chi Chan, *An Invitation to q-Series* (World Scientific, 2011), Chapters 2–4. Modifications by the MathematicsResearch contributors (2026): port to Lean 4.36 and the module system, removal of unused material, and the new real-variable and radix specializations in the final section, which are not part of the upstream work.

Optionally, add a one-line third-party notice to the repository README or `LICENSE`.

**m2. The public statements do not expose convergence, so their non-vacuity can only be checked by reading private proofs.** (l. 2434, 2445, 2460)

The equations are sound and both sides are genuine limits (§2, §3). Still, a reader of the public interface cannot rule out the `tprod`/`tsum` defaults without reading private code, and the private convergence lemmas are not exported.

*Recommended repair (non-blocking).* Add public companion theorems, using the proofs that compiled in §3:

- `multipliable_jacobi_triple_product_factors {q z : ℝ} (hq : |q| < 1) : Multipliable (fun n : ℕ+ => …)` (probe 2).
- `summable_jacobi_cube_series {q : ℝ} (hq : |q| < 1) : Summable (fun k : ℕ => (-1:ℝ)^k * (2*k+1) * q ^ triNum k)` (probe 3).
- `summable_jacobi_theta_series {q z : ℝ} (hq : |q| < 1) (hz : z ≠ 0) : Summable (fun k : ℤ => z ^ k * q ^ (k ^ 2))`, obtained from the private l. 238 through `Complex.summable_ofReal`.
- `hasProd_eulerProduct (b : ℕ) (hb : 2 ≤ b) : HasProd (fun n : ℕ => 1 - (b:ℝ)⁻¹ ^ (n+1)) (eulerPentagonalSum b)`, which is probe 1 combined with 2.4.

Alternatively, restate `jacobi_triple_product` and `jacobi_cube_identity` in `HasProd`/`HasSum` form. That would make each statement airtight on its own.

**m3. Docstrings in dependency files are now false.** (`EulerPentagonal.lean:131–132`, `:353–354`; `EulerCubeCoverage.lean:11–13`, local version)

`eulerPentagonalSum` says the equality with `E_b` holds "by Euler's pentagonal number theorem, which is not formalized here". `eulerCubeSum` says the equality with `E_b³` holds "by Jacobi's identity, which is not formalized here". The locally modified `EulerCubeCoverage.lean` header was just edited to say that the cube identity is used "as an external input (not formalized here, as in `EulerPentagonal`)". These statements are now superseded by theorems 2.4–2.7. The sentence added to `EulerCubeCoverage.lean` in this phase is stale on arrival.

*Repair.* Reword each to point at the new file. For example: "equal to `∏ (1 - b^{-k})` by `JacobiTripleProduct.eulerProduct_eq_eulerPentagonalSum` (kernel-verified)", and similarly for `eulerCubeSum` and `EulerCubeCoverage`'s module header. Then update any registry `scope` text that labels the Jacobi cube or pentagonal identification as an External input for `E_2³` coverage, but only through a registered result, per AGENTS.md.

**m4. The docstring of `euler_pentagonal_theorem` is uninformative and arguably misleading.** (l. 2459)

It reads "The two positive pentagonal exponents of each index have the same sign." This describes a feature of the RHS grouping, not the theorem.

*Repair.* Replace it with: "Euler's pentagonal number theorem for a real nome: `∏_{n≥1} (1 - qⁿ) = 1 + Σ_{j≥1} (-1)^j (q^{j(3j-1)/2} + q^{j(3j+1)/2})`."

**m5. The module is not integrated into the release gate.**

`grep` finds no reference to `JacobiTripleProduct` outside the file itself. It is not imported by the root `NormalityChecker.lean`, not listed in `Audit.lean`, and therefore absent from the README theorem index.

*Repair (blocking for release, not for acceptance).* Add `public import NormalityChecker.JacobiTripleProduct` to `NormalityChecker.lean` and the 7 public theorems to `Audit.lean`. Then run the full Hail gate (`lake build`, `Audit.lean`, `leanchecker`), refresh the theorem index (`NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`) and rebuild and check the portal.

**m6. Cosmetic leftovers from the port.**

- There are 15 runs of consecutive blank lines inside proofs, for example l. 364–365, 1429–1431, 2079–2081 and 2345–2346.
- Bullets are split from their first tactic (`·` alone on l. 2363 and 2387).
- `import Mathlib.Tactic` (l. 10) pulls in the whole tactic library where targeted imports would suffice.
- Some wrappers are thin, for example `jacobiTripleProduct_of_gaussianWeightedTail_tendsto_tsum` and `…_dominated` (l. 1505–1536). They are harmless but could be inlined.

A per-name occurrence scan found no declaration that is declared and never referenced. I did not attempt a full reachability analysis from the 7 roots.

*Repair (optional).* Collapse the blank runs, join the bullets, and narrow `Mathlib.Tactic` if the build time matters.

**m7. The public scope is real-only.** (l. 2434)

The complex triple product (`Ch02.jacobiTripleProduct`, l. 1571) and the complex cube identity (`Ch04.jacobiIdentity`, l. 2359) are proved but private. The real statements are correct and sufficient for the digit applications.

*Optional.* Export the complex versions as stronger public theorems, from which the real ones follow by `Complex.ofReal_injective`.

## 5. Answers to the specific attack questions

1. **Vacuous `tprod`/`tsum` defaults.** No theorem depends on a default value.
   - Every infinite product used is backed by a proved `Multipliable`/`HasProd`: internal l. 286, 330, 335, 343 and Mathlib's `hasProd_eulerFunction`.
   - Every series is backed by a proved `Summable`/`HasSum`: internal l. 238, 355, 402–420, 2052–2100 and Mathlib's `hasSum_eulerFunction_pentagonal`.
   - The equalities are established as equalities of genuine limits, using `tendsto_nhds_unique` (l. 1503) and `HasDerivAt.unique` (l. 2342).
   - Independent probes 1–3 confirm the real public LHS and RHS functions converge.
   - Exposing `HasProd`/`Summable` publicly (m2) would make each statement self-evidently non-vacuous. It is recommended but not required.
2. **Exact indexing and match.** All products start at `n + 1 = 1` (§2.8). Theorems 2.4 and 2.5 hold for every `b ≥ 2` with no extra hypotheses and match `eulerPentagonalSum b = coeffSeries b pentCoeff` and `eulerCubeSum b = coeffSeries b jacobiCubeCoeff` exactly. Theorem 2.7 states the exact `L ≥ 5` binary coverage equivalence directly on `(∏' j, (1 - 2⁻¹^(j+1)))^3` with `wordAt`, unweakened (§2.7).
3. **Attribution.** The upstream repository, pinned commit and full license text are present. The copyright holder line, the book author and an explicit modification notice are missing (m1).
4. **Hail hygiene and replay.** Clean (§1).

## 6. Evidence labels

- **Kernel-verified** (conditional on the m5 integration for release): the 7 public theorems listed above. leanchecker exit 0 on Hail, standard axioms only.
- **Not covered:** this review changes no benchmark status. The theorems identify `E_b`, `E_b³` and the radix-2 coverage of `E_2³` with previously studied series. They prove no normality or nonnormality statement about any benchmark constant.
- Cross-provider AI review is not independent human peer review.
