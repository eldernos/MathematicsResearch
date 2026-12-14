# Review of the §7 Cantor/dimension extension (T2/proof.md)

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

Reviewer: Sonnet 5.5, internal AI review (not human peer review). Scope: the extension in the brief only, meaning M=6, α=.05, β=.2, δ=.19, anchors k_{ν+1}/k_ν ∈ [18,19], nested y-radii q^{-9/4}. No repository files were edited.

## Verdict

**The extension holds, with a clear margin.** The Cantor set of realizers of any prescription has dim_H ≥ 0.197 − o(1), so ≥ 1/8 follows with room to spare. The bottleneck is the ball whose size is "one full cell worth of centers", at r ≈ q^{-0.49}. The brief's guess that the worst case is "q^{-0.49} or q^{-2.25}" is right: q^{-0.49} is the global worst (exponent 0.1978), and q^{-2.25} is much better (0.2697).

Nothing in the argument is false. Section 7 needs four small corrections and one tidy-up (the list at the end). The closest thing to a real gap is that the old text's neighbourhood radius and cell-fit exponents (q^{-5/2}, q_prev^{-27/10}) no longer match the new scheme.

## 1. Parameters, checked

Write q = Q_{k_{ν+1}}, q_prev = Q_{k_ν}, τ = log q / log q_prev.

* **Range of τ.** Since log Q_n = n log(4n/e) + O(1), τ ≥ k_{ν+1}/k_ν ≥ 18 exactly, and τ ≤ 19 + o(1).
* **Parent radius.** r_p = ρ_{ν−1} := q_prev^{-9/4} = q^{-κ} with κ = 2.25/τ ∈ [0.1184, 0.125]. Because τ ≥ 18, we have r_p ≥ q^{-0.125}.
* **Cell size.** h = |early y-cylinder| = 3^{-D}/2 with D = ⌊.19 log_3 q⌋, so h = q^{-0.19+o(1)}. In q_prev units this is q_prev^{-0.19τ}, at most q_prev^{-3.42}, which is much smaller than r_p.
* **Cells per parent.** The number of complete cells is at least 2r_p/h − 2, which is ≥ q^{0.19−κ−o(1)} ≥ q^{0.065−o(1)}. The worst case is τ = 18. For τ = 19 it is q^{0.0716}.
* **Window slack.** The retained signed errors survive in a y-neighbourhood of radius ≥ (1/2)·2/(Q'_{b+1}Q'_{b+2}). With b = k + ⌊k/10⌋ this is q^{-2.2−o(1)}. The radius q^{-9/4} is smaller by q^{-0.05}, which is enough for large k.
    * Reason: log Q_b / log Q_k = (b/k)·log(4b/e)/log(4k/e) → 1.1.
    * Q' is comparable to Q within a factor 2.
    * The margin is thin, but it is legitimate.
* **Late and early margins.** The late trit margin is about q^{-1.2}, and the early margin is about h/4 = q^{-0.19}. Both are much larger than q^{-9/4}.
* **Section 5 inequalities.** The first is 2α + 2γ + δ + β = .10 + .19 + .20 = **0.49 < 1/2**. The second is 3β + 4γ + δ = **0.79 < 1**.
    * The Diophantine lemma needs 3σ + ρ < 1 with σ = β + γ + 3η and ρ = δ + γ + 3η, giving 0.79 + O(η). This is fine.
    * The first inequality leaves only a q^{-0.01} gap. The nonzero-frequency error is q^{1/2+δ+β+o(1)} = q^{0.89+o(1)}, and the main term is X ≈ q^{0.90−o(1)}.
    * This is valid only "eventually". The q^{o(1)} factors (τ(q), log q, φ(q)/q) are all of size q^{o(1)}, so it is legitimate. Note that δ < 0.2 is the hard ceiling for β = .2, α = .05, γ = 0, so δ = .19 is essentially optimal.

## 2. Centers per cell (the "≥ q^{0.51}" step)

**Setup.** Fix a cell, meaning an early word W of D trits whose y-cylinder lies in the parent interval. Use the §5 weight 1_I(x) F_W(y/q) G_V(TM y/q). Here F_W is the compressed bump density for the single word W, with f_D = 0, and G_V is the bump density for the late word V.

**Supports.**
* The support of F_W is the middle half of the cylinder. This pins sp/q to 5 + (W+Z)/3^D with Z ∈ (1/4, 3/4).
* The supports of G_V and F_W guarantee all the §3 margins.
* Every point with positive weight is therefore a genuine centre, meaning a surrogate pair (r, p) with Q'_k = q.

**Count.**
* The main term is (X/q)·φ(q)·F̂(0)Ĝ(0) = X·φ(q)/q = q^{1−2α−γ−o(1)} = q^{0.90−o(1)}.
* The error is q^{1/2+o(1)} M C_D C_L = q^{0.5+0.19+0.2+o(1)} = q^{0.89+o(1)}. The Ramanujan/resonance error is o(φ(q)). All of this is uniform in W and V, and the exceptional k are independent of W and V, as the text already says. So the same k works for every cell and every late word simultaneously.
* Hence Σ_x 1_I F_W G_V ≥ q^{0.90−o(1)}.
* sup(F_W G_V) ≤ C·B·3^D·3^L = q^{0.39+o(1)}, with B = sM = 12.
* So the number of positive-weight x is **≥ q^{0.51−o(1)} =: N**. The reasoning is #{x : weight > 0} ≥ Σ weight / sup weight.

**Distinctness.** This is stronger than "p distinct".
* r determines p, since r·p ≡ d (mod q). Conversely p mod q determines y, and p/q lies in a window of length ≪ 1, so p is determined.
* Every centre has p ≡ E_k (mod 6), so distinct centres satisfy |p − p'|/q ≥ **6/q**.
* The actual limits x' lie within 2/(q Q'_{k+1}) of p/q, so centres of distinct (r,p) are ≥ 6/q − O(q^{-2}) apart. This is far more than the child radius q^{-9/4}.
* Children inside a cell therefore have disjoint neighbourhoods.
* Children in different cells are ≥ h/2 apart, because only the middle half of each cell carries weight. Alternating cells are therefore not needed for separation. They are harmless, costing only a factor 2 in c, and they simplify the "number of cells met" count.

**Choice rule (for equal masses).** Fix integers c_ν and N_ν, depending only on ν, with c_ν = ⌊r_p/(2h)⌋ (or half the number of complete cells, if alternating) and N_ν = ⌈q^{0.51−ε_ν}⌉ for a sequence ε_ν → 0. Pick exactly c_ν cells and exactly N_ν centres per chosen cell. The cell count depends only on ν because r_p = q_prev^{-9/4} is a fixed number. Then every stage-ν interval has the same mass: μ(J_ν) = μ(J_{ν−1})/(c_ν N_ν).

## 3. Frostman estimate

**Notation.** Write q = q_ν, μ_p = μ(J_{ν−1}), c = c_ν, N = N_ν, κ = 2.25/τ, a = 0.19 − κ ≥ 0.065 (so c = q^{a−o(1)}), b = 0.51 (so N = q^{b−o(1)}), and π = −log μ_p / log q. It suffices to treat balls centred on K. Also μ_p ≤ q_prev^{-0.575+ε} gives **π ≥ 0.575/τ − o(1)**. The exponent of a ball of radius r = q^{-λ} is e(λ) = −log μ(B)/log(1/r).

| radius range | bound on μ(B(x,r)) | e(λ) worst at | value |
|---|---|---|---|
| ρ_ν = q^{-9/4} ≤ r ≤ 2/q (λ ∈ [1, 2.25]) | μ_p/(cN) = q^{-(π+a+b)}. The ball meets at most one child, since centres are ≥ 6/q apart. | λ = 2.25 | (π+a+b)/2.25 ≥ **0.2697** (τ = 18) |
| 2/q ≤ r ≤ q^{-0.49} | ≤ (1 + rq/3)·q^{-(π+a+b)} ≤ rq·q^{-(π+a+b)}. A ball of radius r meets ≤ 1 + rq/3 centres of one cell, using only the spacing bound. | λ = 0.49 | **(π+a)/0.49** |
| q^{-0.49} ≤ r ≤ h/4 | ≤ μ_p/c = q^{-(π+a)}. Only one cell is met; the whole cell mass is the cap. | λ = 0.49 | **(π+a)/0.49** |
| h/4 ≤ r ≤ r_p | ≤ 6μ_p·r/r_p. At most 2r/h + 1 cells are met, each of mass μ_p/c, with c ≥ r_p/(2h). | λ = κ | π/κ ≥ 0.575/2.25 = **0.2556** |
| r ≥ r_p | stage ν−1 | | |

* **Crossover.** The second and third rows meet at rq = N, that is r = q^{-0.49}. This is where the cap q^{-(π+a)} equals (1 + rq)·q^{-(π+a+b)}, so it is the minimum of the two bounds in the brief.
* **Worst exponent.** π + a ≥ 0.575/τ + 0.19 − 2.25/τ = 0.19 − 1.675/τ, which is increasing in τ and minimal at τ = 18: 0.09694. Therefore
  e_min = 0.09694/0.49 = **0.1978**. Without any help from π it would still be 0.065/0.49 = 0.1327 > 1/8.
* **Boundary r = r_p.** The first row at λ = 2.25 and the fourth row at r = r_p are consistent with the stage ν−1 analysis, because the stage-ν range [ρ_ν, r_p] plus the stage-(ν+1) range [ρ_{ν+1}, ρ_ν] tile all radii. At r = ρ_ν the stage-ν value is μ(J_ν) ≤ ρ_ν^{0.2697}.
* **Conclusion.** μ(B(x,r)) ≤ C_ε r^{0.1978−ε} for all x ∈ K and r small. The mass distribution principle gives
  **dim_H K ≥ 0.197 > 1/8.** Balls not centred on K have radius at most doubled.

## 4. Other checks

* **K realizes the prescription.** Every y ∈ K lies in nested neighbourhoods. All finite signed error inequalities hold on each neighbourhood (radius q^{-9/4} < slack q^{-2.2−o(1)}), and the late trits hold by the late margin. The nested closed intervals have nonempty intersection, and every y ∈ K is irrational by the existing anchor argument (nonzero errors tending to zero).
* **Excluding e.** Start from an initial interval that excludes e, as already stated. Then K never contains e, and K is uncountable, so the "for every prescription there is y ≠ e" claim is strictly stronger now.
* **Window disjointness.** Windows are [j−1, b+1] = [0.95k − 1, 1.1k + 1]. For 18k ≤ ℓ they are disjoint, since 0.95·18 = 17.1 > 1.1.
* **Density 1/95.** The calculation is unchanged and correct, since blocks start at i_k ≈ log_3 q and have length 0.2·log_3 q.
* **Density of cells at i_k.** The previous late block sits at positions about [1.0, 1.2]·log_3 q_prev, and the parent fixes digits up to 2.25·log_3 q_prev (= 0.125 log_3 q at τ = 18). The new late block starts at about log_3 q. There is no clash between old digits and the new prescription, and no clash between the new early digits (up to 0.19·log_3 q) and the new late block.
* **Coprimality and sign conventions.** Q_k is coprime to 6 for every k, and the surrogate congruences mod 6 are against the true rows, never against the parent's surrogate, so nothing in §5 depends on the parent.
* **Existence of good anchors.** For ratio ∈ [18, 19] the interval [18k_ν, 19k_ν] contains about k_ν indices, versus O(log) exceptional ones. Fine.

## 5. Corrections and suggested edits to §7

1. **Replace q^{-5/2} and "q_previous^{-27/10+o(1)}".** In the Cantor version use the explicit radius ρ_ν = q_ν^{-9/4}. The early cell length is at most q_prev^{-(0.19)(18)} = q_prev^{-3.42}, and the number of complete cells in a parent is ≥ q^{0.065−o(1)} (not just "at least one", as the old single-chain argument needed). State τ ≥ 18 explicitly. This is what makes κ ≤ 0.125.
2. **State the strict slack inequality** 9/4 > 11/5, and say that it uses log Q_b/log Q_k → 1.1. (The old "q^{-5/2}" was safe, but 9/4 vs 11/5 has margin only 0.05, so name the o(1).)
3. **Replace "centers spaced ≫ 1/q since p distinct"** by the sharper statement: p ≡ E_k (mod 6), so spacing ≥ 6/q (this is what makes "one ball meets ≤ 1 + rq/3 centres" rigorous).
4. **Fix the cell and centre counts as deterministic functions of ν** (c_ν, N_ν as in §2 above), so that all stage-ν intervals carry exactly the same mass. Otherwise "uniform weights" is not well defined.
5. **Say explicitly where the Frostman bound is worst** (r = q^{-0.49}, e = 0.1978) and that the final claim is dim_H ≥ 0.197 − ε ≥ 1/8, with the parent-mass hypothesis μ_p ≤ q_prev^{-0.575+ε}. Also note the claim concerns only the constructed Cantor set, not the full set of realizers.
6. **First-inequality margin.** Add a sentence that the "eventually" threshold depends on q^{o(1)} factors, because 0.49 vs 0.5 leaves only q^{-0.01}.

## 6. Optimization (optional; not needed for 1/8)

* δ → 0.2⁻ (maximal subject to 2α + δ + β < 1/2) and radius q^{-(2.2+ε)} (exponent 2.2 is the true slack) give κ = 2.2/18 = 0.1222, a ≈ 0.078. The bottleneck becomes (π + a)/0.5, which is about **0.219**. That is a gain of about 0.02 for no new idea, and it eats the whole margin in the first inequality. I do not recommend it.
* Thinning the centres inside a cell to enforce spacing larger than 6/q does not work from the information available. The count gives only "≥ N points in an interval of length h", not equidistribution at scales below h. Counting at a finer scale means a larger δ, which the first inequality forbids. So 0.1978 is what this method gives.
