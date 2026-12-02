# Phase 40 · Wave I · Tracks E & F (independent, Sonnet): multicutoff Pareto frontier, consecutive CR-07 blocks, protected-prime grouping

Branch `t3/phase40-joint-log-rays-sonnet` (task name `research/phase-40-joint-arithmetic-frontiers`), base commit `9ca1247`.
Verifier: [`scripts/phase40_joint_log_rays_sonnet.py`](../../scripts/phase40_joint_log_rays_sonnet.py) (stdlib only, `int`/`Fraction`, script-local AST audit; run `python -B scripts/phase40_joint_log_rays_sonnet.py`). The audit covers the script's own source only, not the transitive standard-library import closure (CPython's `fractions.py` has float fallback paths that the `int`/`Fraction` operands used here do not take).
The numbers recorded in the ledger appendix (§5) are produced by that script and compared with the appendix string by string at every run; prose numbers outside the ledger are not mechanically compared.
**Revision (repair of the Phase 40 R1-Sol review).** Two claims of the first version are false and are withdrawn: (i) the exceptional-prime formula "full rate = ρ̂ + Σ Δ_ℓ ln ℓ/Π" and the universal ln 2 Størmer bound are only *upper envelopes* (counterexample with distinct nodes in E40-2); (ii) the universal bound P ≥ ΠN − 12 is false at finite cutoffs (counterexample in E40-7). The Pareto list of E40-6 is a *computed non-dominated set of the searched pool in two coordinates*, not a proved frontier.
Cross-model review is not independent human peer review; nothing here changes a benchmark status or a registry entry; no Lean file was modified or built.

## §0 Header

**1. Exact mathematical target.**
(E) For finite identities ln 2 = Σ aᵢ ln(1+xᵢ) evaluated at *multiple cutoffs* Mᵢ = ⌊λᵢN⌋: derive the exact prime-band rate ρ(λ) and separate, rigorously, (i) the good-prime rate, (ii) exceptional odd node/coefficient denominator primes, (iii) radix-supported (2-adic) depth, (iv) height, (v) precision per bit, (vi) period; then compute a candidate Pareto set in the coordinates (rate, scaled depth) over the searched dyadic / 3-smooth / 5-smooth identities (height is reported for each point and enters through the separate height law E40-5, not through a three-coordinate ranking), and either escape BA-96 or prove sharp barriers.
(F) For an odd prime p, classify **all** consecutive blocks (K, K′] of integers coprime to p that carry a unique-minimum prime witness q ≠ p (GF-216 ⇒ normality of the CR-01 combination in base b), prove an exact threshold / Sylvester–Schur statement with the multiples of p removed, classify the exceptional small gaps; test protected-prime grouping as a normality template beyond CR-01; treat native ternary and other radices.

**2. Established inputs.**
Phase 39: E-1…E-4, F-1…F-4 (`notes/phase39/w1-frontier-escape-sonnet.md`), `notes/phase39/w1-moment-logs-sol.md`; registry GF-214, GF-215, GF-216 (Lean-checked `NormalityChecker.FrontierEscape.{protected_prime_unique_minimum, cr01_normal_of_unique_minimum, ordered_head_normal, prime_cutoff_block_normal, …}`), CR-01, CR-07; barrier BA-96, BA-97. External classical inputs (labelled where used): prime number theorem, Zsigmondy's theorem, Sylvester–Schur theorem, Nagura's prime-gap theorem, Ramanujan's inequality π(x) − π(x/2) ≥ 2 for x ≥ 11, Baker–Wüstholz/Matveev lower bounds for linear forms in logarithms.

**3. Current decisive obstruction.**
(E) With a *common* cutoff the product of the three costs (odd rate, 2-adic depth, height) is blocked by BA-96. With *several* cutoffs the rate becomes the measure of a union of cells of an explicit piecewise-constant function R(t); the obstruction moves to (a) zero-depth: ρ̂ ≥ 1/2 (Theorem E40-3), (b) height: ρ̂ ≳ 1/log₂H (E40-5), (c) depth for tiny rate: efficiency decay of S-unit dyadic nodes (E40-6, External input).
(F) Whether *every* block (K, K′] with K > K′/2 has a witness is the p-avoiding Sylvester–Schur problem; the exact reduction is Theorem F40-4, the full statement stays **Open**.

**4. Proposed method.**
(E) The Fermat-band congruence p·S_N ≡ R_N(p) (mod p) with R_N(p) = Σ aᵢ ℓ_{⌊λᵢ/t⌋}(xᵢ), t = p/N, so that the odd part of the denominator is governed by the set {t : R(t) ≠ 0} (PNT), plus exact cell enumeration with `Fraction`; Zsigmondy/coprime-base linear algebra for the cyclotomic alphabet; exhaustive S-unit search.
(F) Prime-power isolation (exactly one element divisible by qᵃ), the exact 2-adic window theorem, three rigorous sufficient criteria (A: prime power ≥ block length, B: prime cutoff, C: 2-adic window) and exhaustive replay.

**5. Independent alternative.**
(E) Direct measurement of (d, P, e, bits(A), bits(q), period) at N = 96 and the exact depth identities at N = 2ʳ (E40-7), independent of the band lemma. (F) The definition-level exhaustive witness scan (L4) uses neither the isolation criterion nor the window theorem.

**6. Weakest sufficient new theorem.**
(E) Theorem E40-3 + E40-6: *at zero 2-adic depth the odd rate is at least ½ with equality only at CC-01, and rates below ½ cost positive scaled depth (proved, E40-3); the computed candidate Pareto set shows how much, within the searched pool.* (F) Theorem F40-3 + F40-4: *blocks with K ≤ K′/2 always have the witness 2ˢ; the gap regime K > K′/2 reduces exactly to a p-avoiding Sylvester–Schur statement, verified for all blocks with K′ ≤ 1100.*

**7. Evidence classification.** See the table in §4. Labels used: `Paper proof`, `Lean-supported paper proof` (only where the *consequence* uses a Lean-checked GF-216 theorem), `Finite certificate`, `External input`, `Open`. Finite digit/denominator statistics are finite measurements only.

---

## §1 Notation

Nodes (aᵢ, xᵢ) with aᵢ ∈ ℚˣ, xᵢ ∈ ℚ, 0 < |xᵢ| < 1, and a finite identity ln 2 = Σ aᵢ ln(1+xᵢ). ℓ_k(x) = Σ_{j≤k} (−1)^{j+1} xʲ/j. A *schedule* is λ = (λᵢ) ∈ ℚ₊ⁿ, cutoffs Mᵢ = ⌊λᵢN⌋, and S_N = Σ aᵢ ℓ_{Mᵢ}(xᵢ).
κᵢ = log₂(1/|xᵢ|) (precision per term), uᵢ = max(0, −v₂(xᵢ)) (2-adic denominator exponent), ξ = max|xᵢ|, H = Σ|aᵢ| (height).
Π = minᵢ λᵢκᵢ (precision per unit N), D₂ = maxᵢ λᵢuᵢ (2-adic depth per unit N), δ = max(0, D₂/Π − 1) (*scaled depth*), ρ(λ) = measure of {t ∈ (0, λ_max] : R(t) ≠ 0}, ρ̂ = ρ/Π (odd rate, nats per bit).
For an odd prime ℓ: κᵢ(ℓ) = max(0, −v_ℓ(xᵢ)), Δ_ℓ = maxᵢ λᵢκᵢ(ℓ).
A prime p is *good* if p is odd and p ∤ den(aᵢ), p ∤ den(xᵢ) for all i. Finite quantities: d = v₂(den S_N), P = ⌊−log₂|S_N − ln 2|⌋, e = max(0, d − P), q = odd part of den(S_N·2ᴾ), A = numerator of S_N·2ᴾ.

---

## §2 Track E — exact multicutoff rate (all statements Paper proof unless marked)

### E40-1 (multicutoff band formula)
Let p be a good prime with p² > M_max = maxᵢ Mᵢ. Then v_p(den S_N) ≤ 1 and
p·S_N ≡ R_N(p) (mod p), R_N(p) = Σ aᵢ ℓ_{⌊λᵢN/p⌋}(xᵢ) = R(p/N),
where R(t) = Σ aᵢ ℓ_{⌊λᵢ/t⌋}(xᵢ) is constant on every right-closed cell between consecutive breakpoints of the set {λᵢ/k : i ≤ n, k ≥ 1}.
*Proof.* p ℓ_M(x) ≡ Σ_{p | j ≤ M} (−1)^{j+1} p xʲ/j = Σ_{k ≤ ⌊M/p⌋} (−1)^{pk+1} x^{pk}/k and x^{p} ≡ x (mod p) (x is p-integral), (−1)^{pk+1} = (−1)^{k+1} (p odd). Finally ⌊⌊λN⌋/p⌋ = ⌊λN/p⌋. ∎
*Consequence (rate).* R(t) = ln 2 − (tail) > 0 for t ≤ t* = λ_min/K₀ where K₀ is the certified tail index (`K0_of`); there are finitely many cells above t*, with finitely many rational values. Away from the finitely many primes dividing the numerators of the cell values, a good prime p whose ratio t = p/N lies in a cell has v_p(den S_N) = 1 iff the cell value R is ≠ 0 (and v_p(den S_N) = 0 if R = 0). Summing ln p over primes in a band by the PNT, and bounding the primes ≤ √M_max by O(√N log N):
 ln (good odd part of den S_N) = ρ(λ)·N + o(N),  ρ(λ) = λ_max − |{t ≤ λ_max : R(t) = 0}|,
and, since ln of the good odd part per *guaranteed* bit of precision is (ρN)/(ΠN),  **ρ̂ = ρ/Π nats per guaranteed bit**. Π is a guaranteed precision exponent (|S_N − ln 2| ≤ C·2^{−ΠN}, E40-7); cancellation among the terms can improve the *achieved* precision P(N), so the rate per achieved bit, ln(good odd part)/P(N), is a different (smaller or equal) quantity and is not what ρ̂ measures. The cell enumeration of ρ(λ) is exact in `Fraction`s (§D of the script); the congruence and the cell identification are replayed on every good prime of 353 cases (Finite certificate, §C).
*Top band (needs a **unique** largest schedule λ₍₁₎; λ₍₂₎ is the next largest distinct schedule).* On t ∈ (λ₍₂₎, λ₍₁₎] every other node has ⌊λᵢ/t⌋ = 0, so only the deepest node contributes: R(t) = a·ℓ_k(x) with k = ⌊λ₍₁₎/t⌋ ≥ 1, the truncated head of the lone node, of order k possibly greater than one. Its terms x, −x²/2, … alternate with decreasing absolute value (for x < 0 all terms are negative), so ℓ_k(x) has the sign of x and R ≠ 0 for every k ≥ 1; hence ρ ≥ λ₍₁₎ − λ₍₂₎. If the largest schedule is attained by two or more nodes there is no top-band claim. (Replayed on the six catalogue schedules with a unique maximum: R ≠ 0 with the sign of a·x on every cell above λ₍₂₎, and the cells have total measure λ₍₁₎ − λ₍₂₎.)

### E40-2 (exact accounting of exceptional denominator primes)
(a) *Node primes — upper bound.* For an odd prime ℓ dividing den(xᵢ) (κᵢ(ℓ) ≥ 1) the valuation of the term j of ℓ_M(xᵢ) is −(jκᵢ(ℓ) + v_ℓ(j)), so v_ℓ(den ℓ_M(xᵢ)) ≤ max_{k≤M}(kκᵢ(ℓ) + v_ℓ(k)) ≤ Mκᵢ(ℓ) + log_ℓ M, with **equality if the maximiser k is unique** (the strictly smallest valuation among the terms of a sum is the valuation of the sum), but not in general: the maximum of the term depths is only an upper bound for the depth of the sum. Example: x = 1/3, M = 4: the maximal term depth is 4, attained by the terms k = 3 and k = 4, while ℓ₄(1/3) = 31/108 has 3-adic depth 3. Hence always v_ℓ(den S_N) ≤ max Mᵢκᵢ(ℓ) + O(log N) and **limsup v_ℓ(den S_N)/N ≤ Δ_ℓ**, with no lower bound without a non-cancellation hypothesis.
(a′) *Node primes — unique leading slope.* Suppose the leading slope λᵢκᵢ(ℓ) is attained by exactly one node i₀ at the prime ℓ (strictly larger than for every other node), and let λ_{i₀} = u/v in lowest terms. Take N = v·ℓʳ·m. Then M_{i₀} = ⌊λ_{i₀}N⌋ = u m ℓʳ exactly, so v_ℓ(M_{i₀}) ≥ r. For k = M_{i₀} − t with 1 ≤ t < ℓʳ one has v_ℓ(k) = v_ℓ(t) < r and the value kκ + v_ℓ(k) is below M_{i₀}κ + r because tκ ≥ t > log_ℓ t; for t ≥ ℓʳ it is below it as soon as ℓʳκ exceeds log_ℓ M − r. So the last term of node i₀ is the unique valuation minimum of that node; every other node loses a linear amount (the slope gap times N) against it; hence it is the unique valuation minimum of S_N and v_ℓ(den S_N) = M_{i₀}κ_{i₀}(ℓ) + v_ℓ(M_{i₀}) + O(1) ≥ Δ_ℓ N − O(1) along this subsequence. So **limsup v_ℓ(den S_N)/N = Δ_ℓ when the leading slope at ℓ is attained by a unique node.** The subsequence depends on ℓ (it needs ℓʳ | N); for finitely many exceptional primes with unique leading slopes the choice N = V·∏ℓⱼʳ serves all of them simultaneously, giving limsup of ln(good odd part·∏ℓ^{v_ℓ})/N = ρ + Σ_ℓ Δ_ℓ ln ℓ along that subsequence, but a **limit** of the full rate is not obtained from separate limsups, and nothing is claimed for N off the subsequence. (Replayed: nodes ½ and ⅓ with schedule (1,1): v₃(den S_N) = N + r at N = 3ʳ, r = 1…5; schedule (1, 2/3): M₂ + r at N = 3^{r+1}, r = 1…4.)
(b) *Coefficient-only primes* (ℓ | den aᵢ, ℓ ∤ den xⱼ): v_ℓ(den S_N) ≤ max v_ℓ(den aᵢ) + log_ℓ M_max = O(log N).
(c) *Good primes*: for good p with **p² > M_max**, v_p(den S_N) ≤ 1 (E40-1; the hypothesis p² > M_max is needed, because the head p·ℓ_M can have denominators divisible by higher powers of p from the terms j = pᵏ). Primes > M_max do not divide den S_N unless they divide some den(aᵢ), den(xᵢ).
**Upper envelope of the full off-radix rate.** limsup ln(odd part of den S_N)/N ≤ ρ(λ) + Σ_ℓ Δ_ℓ ln ℓ, so the rate per guaranteed bit is at most ρ̂ + Σ_ℓ Δ_ℓ ln ℓ / Π (limsup is subadditive and the good-prime part is a genuine limit by PNT). **This is an envelope, not an identity**: the first version of this note asserted the formula as the full rate, which is false when exceptional nodes cancel.
**Counterexample with distinct nodes (withdrawal of the exceptional-prime rate formula and of the universal ln 2 bound).** Adjoin the nodes 1/3, −1/3, −1/9 with coefficients 1, 1, −1 and schedules 1, 1, ½ to the exponent-scheduled CC-01 (nodes 1/8, −1/4 with schedules 1/3, ½). Pairing Taylor terms gives ℓ_N(x) + ℓ_N(−x) = ℓ_{⌊N/2⌋}(−x²), so the adjoined combination vanishes at **every** cutoff N and S_N coincides with the CC-01 prefix (replayed exactly for 0 ≤ N ≤ 120, and the pairing identity for 0 ≤ K < 40). The new schedule still has Π = 1 and now has Δ₃ = 1 (three nodes tie at λκ(3) = 1), so the envelope gives ρ̂ + Δ₃ ln 3/Π = 1/2 + ln 3 = 1.5986 > ln 2 per bit, but the actual full rate is the unchanged CC-01 rate 1/2 < ln 2 (the good-prime rate ρ is still 1/2 and v₃(den S_N) ≤ 3 for N ≤ 120). Hence neither the exceptional-prime formula nor a universal ln 2 lower bound for the actual cost holds; both are valid only as envelopes, or under a non-cancellation hypothesis such as the unique leading slope of (a′).
*Certificates (§K).* Example ODD1 (3-adic node): ln 2 = ln(3/2) + ln(4/3), balanced schedule, v₃(den S_N) = 38 (M_2=37) at N = 60, 76 (M_2=75) at 120, 151 (M_2=151) at 240, all within [M₂, M₂ + log₃M₂ + 1] (finite measurements: the upper bound is E40-2(a), the lower bound M₂ is observed here, not proved; for the single node ⅓ the unique maximiser forces equality at M = 37 and 75, while at M = 151 the maximum 151 is attained twice, by k = 150 and k = 151, and equality is a measurement); the single node ln(4/3) at M = 3⁴ has v₃(den) = 85 = M + 4 (unique maximiser k = 81). K2/K3 (dyadic nodes, odd coefficient denominators) have exceptional coefficient primes 5,17 resp. 3,5,7,13,17,31 whose valuations stay ≤ log_ℓ M + 2 (max 3 at N = 192).
*Størmer-type nodes: the envelope is at least ln 2 per bit; the actual cost needs non-cancellation.* For x = ±1/n (n odd), the node's own exceptional envelope per bit is ln n / κ = ln n / log₂ n = ln 2 **exactly**; with a balanced schedule (Π = λᵢκᵢ) a node 1/n contributes an envelope Δ ln ℓ-sum of ln n · Π/κ ≥ ln 2·Π. The Størmer triple 7 ln(16/15) + 5 ln(25/24) + 3 ln(81/80) = ln 2 on the balanced schedule has exceptional primes {3, 5} with Δ_ℓ (ℓ:value, computed against the grid-lower Π) = 3:0.2560 5:0.2560 and envelope Σ Δ ln ℓ/Π = 0.6932 relative to that grid value of Π. The exact statement is Σ_ℓ Δ_ℓ ln ℓ ≥ λ₁₅ ln 15 = ln 2·λ₁₅κ₁₅ ≥ ln 2·Π (both exceptional primes sit on the node 1/15 and ln 15 = κ₁₅ ln 2), i.e. **≥ ln 2 per bit, with equality when λ₁₅κ₁₅ = Π**; the printed 0.6932 exceeds ln 2 = 0.693147… only because of the grid rounding of Π. For the *actual* cost one needs a non-cancellation hypothesis: here the leading slope at 3 and at 5 is attained by the node 1/15 alone (checked: the other slopes are strictly smaller), so by E40-2(a′) the actual limsup exceptional rate along N = V·3ʳ5ʳ equals the envelope. The unconditional statement "odd-denominator nodes never lower the full off-radix rate below ln 2 per bit" is **withdrawn** (counterexample above); what remains is: an odd-denominator node contributes at least ln 2·Π to the envelope, and at least that to the actual rate when it has a unique leading slope; only dyadic nodes (and cancelling adjoined combinations) can avoid this cost.

### E40-3 (radix classification and the zero-depth barrier)
**Lemma (radix classification; Paper proof via Zsigmondy [External input]).** Let b ≥ 2 and L_u^{(b)} = ln(1 − b^{−u}). If ln 2 = Σ_u c_u L_u^{(b)} (finite support, c_u ∈ ℚ) then b = 2 and c lies on the affine line c₁ = b′−1, c₂ = −2b′, c₃ = −b′, c₆ = b′ (b′ ∈ ℚ, all other c_u = 0), or b = 3 and (c₁, c₂) = (−2, 1).
*Proof.* Write L_u = ln(bᵘ−1) − u ln b. Let U = max supp c. For U ≥ 3 and (b, U) ≠ (2, 6), Zsigmondy gives a primitive prime ℓ | bᵁ−1 (ℓ ∤ bʲ−1 for j < U); ℓ is odd, ℓ ∤ b, and occurs in no other L_u of the support, whereas ln 2 involves only the prime 2 ⇒ c_U = 0. Hence supp c ⊂ {1, 2} unless b = 2 (supp ⊂ {1,…,6}; the primitive primes 5 and 31 of 2⁴−1, 2⁵−1 give c₄ = c₅ = 0, leaving {1, 2, 3, 6}, and the three prime equations (2, 3, 7) in four unknowns give the line). For supp ⊂ {1, 2}, b ≥ 3: ln 2 = α ln(b−1) + β ln(b+1) − (α+β) ln b with α = c₁ + c₂, β = c₂. An odd prime ℓ | b−1 divides neither b nor b+1, so α = 0; likewise an odd prime ℓ | b+1 forces β = 0. Both vanishing is impossible, so b−1 or b+1 is a power of 2. If only b−1 = 2ʲ: β = 0 and ln 2 = α(j ln 2 − ln b) with b odd ≥ 3, whose odd prime would force α = 0 — contradiction; symmetric for b+1 = 2ʲ alone. If both are powers of 2 then b = 3 and the two prime equations give (c₁, c₂) = (−2, 1). ∎
*Certificate (§G, Finite certificate).* Coprime-base linear algebra over ℚ for b = 2, U ≤ 40 gives an affine solution space of dimension exactly 1 spanned by (1, −2, −1, 0, 0, 1) on (L₁, L₂, L₃, L₆) and containing Taylor (c₁ = −1); b = 3, U ≤ 30: unique (c₁, c₂) = (−2, 1); b = 4…16, U ≤ 24: inconsistent; radix 4 even alphabet: inconsistent.
Thus **only radices 2 and 3 carry a cyclotomic representation of ln 2**, the radix-2 family is a single ℚ-line (b′ = 0: Taylor, b′ = 1: CC-01), and the radix-3 representation is the native ternary identity ln 2 = 2 atanh(1/3).

**Theorem E40-3 (zero-depth barrier).** Let ln 2 = Σ aᵢ ln(1+xᵢ) have *dyadic* nodes (xᵢ ∈ ℤ[1/2]) and let λ be any schedule with δ = 0. Then ρ̂ ≥ 1/2, with equality **iff** (after expansion into the cyclotomic alphabet) the identity is CC-01. More precisely ρ̂ = Σ_{h≥1, T_h(b′) ≠ 0} 1/(h(h+1)) where T_h(b′) = (1−b′)A_h + b′B_h, A_h = Σ_{k≤h} 1/(k2ᵏ), B_h = Σ_{k≤h} w(k)/(k2ᵏ), w(k) = 4[2|k] + 3[3|k] − 6[6|k] ∈ {0,1,3,4}; and ρ̂ ≥ 7/12 whenever b′ ≠ 1.
*Proof.* δ = 0 means λᵢuᵢ ≤ Π ≤ λᵢκᵢ ≤ λᵢuᵢ, so κᵢ = uᵢ (i.e. xᵢ = ±2^{−uᵢ}) and λᵢ = Π/uᵢ for all i. Expanding each node into L-terms (ln(1+2^{−u}) = L_{2u} − L_u) the identity is a point b′ of the line above, and the binary series has weights w_{b′}(k) = (1−b′) + b′w(k). With H = Π/t: ⌊λᵢ/t⌋ = ⌊H/uᵢ⌋ and R(t) = Σ_{m≤⌊H⌋} w_{b′}(m)/(m2ᵐ) = T_{⌊H⌋}(b′). The set {t : ⌊Π/t⌋ = h} has measure Π/(h(h+1)); T_h(b′) → ln 2 > 0. T₁(b′) = (1−b′)/2, T₂(b′) = (5−b′)/8, T₃(b′) = (16−b′)/24 (exact, script §H). For b′ = 1: T₁ = 0 and T_h = B_h ≥ B₂ = 1/2 > 0 (w ≥ 0) for h ≥ 2, so ρ̂ = Σ_{h≥2} 1/(h(h+1)) = 1/2. For b′ ≠ 1: T₁ ≠ 0 contributes 1/2 and T₂, T₃ cannot both vanish (b′ = 5 vs 16), contributing ≥ 1/12. ∎
*Certificates (§D, §H).* CC-01 two-node exponent schedule: ρ = 1/2 (Π = 1, D₂ = 1, δ = 0); the identity R(t) = T_{⌊1/t⌋} is checked cell by cell (60 heads); line b′ = ½ gives exact ρ = 1 and the certified partial sum 0.991735 > ½; Taylor ρ = 1.
*Remark (CC-01 weights).* w(k) = 0 iff gcd(k, 6) = 1; w is constant on p-rays {k pʲ} for every prime p ∤ 6 (checked for p ∈ {5, 7, 11, 13, 17}, kp ≤ 700), and 0 < ln 2 − Σ_{k≤300} w(k)/(k2ᵏ) < 8·2⁻³⁰⁰/301 (certified enclosure).

### E40-4 (structural savings from vanishing moments)
If the first K moments vanish, mⱼ = Σ aᵢ xᵢʲ = 0 (1 ≤ j ≤ K), then R(t) = 0 whenever all ⌊λᵢ/t⌋ coincide and are ≤ K, i.e. on t ∈ (λ_max/(k+1), λ_min/k], 1 ≤ k ≤ K. Hence
 ρ ≤ λ_max − Σ_{k=1}^{K} (λ_min/k − λ_max/(k+1))₊  (Paper proof).
*Finite certificate (§D):* equality holds exactly for K1, K2, K3 under both schedules (no other vanishing cell). Values: K1 common ρ = 1/4 (ρ̂/δ = 0.2500 / 1.5000), K1 balanced ρ = 5/12 (0.4166 / 0.8686), K2 common 1/6 (0.1666 / 3.0000), K2 balanced 1/2 (0.5000 / 0.8686), K3 common 1/8 (0.1250 / 4.5000), K3 balanced 1/2 (0.5000 / 1.8358). (K1: nodes 1/8, −5/32, −1/4 with a = −19, 20, −22; K2, K3 are the 4-/5-node Phase 39 identities.) On a balanced schedule K1 still saves 1/12 (window (1/4, 1/3]), while K2 and K3 have no savings window (λ_min/k − λ_max/(k+1) ≤ 0 for all k ≥ 1), so their balanced rate is simply λ_max.

### E40-5 (height law)
If t ≤ t_H := Π / log₂(H/((1−ξ) ln 2)) then R(t) > 0 (tail of the Taylor series is < ln 2), so **ρ ≥ min(t_H, λ_max)** and ρ̂ ≥ min(1/log₂(H/((1−ξ) ln 2)), λ_max/Π). The factor 1 − ξ is retained: ρ̂ ≳ 1/log₂ H holds only when ξ stays bounded away from 1 (for varying ξ the correct statement is the displayed one). In particular a rate ρ̂ ≤ ε < λ_max/Π forces H ≥ (1−ξ) ln 2 · 2^{1/ε}. Verified on 11 identity/schedule pairs (§F), including all positivity of cells below t_H.

### E40-6 (efficiency law, Pareto frontier, Baker-type barrier)
For dyadic nodes yᵢ = 1+xᵢ = nᵢ/2^{uᵢ} (nᵢ odd), cᵢ = nᵢ − 2^{uᵢ}: κᵢ = uᵢ − log₂|cᵢ| and the *efficiency* ηᵢ = κᵢ/uᵢ ≤ 1 with equality iff |cᵢ| = 1. On the balanced schedule λᵢ = Π/κᵢ one has exactly **D₂/Π = 1/η_min, δ = 1/η_min − 1**, and for K = 0 identities without vanishing cell ρ̂ = 1/κ_min.
*Efficiency table (§J, Finite certificate).* For S = {3} (n = 3ᵃ): |3ᵃ − 2ᵘ| minimal values give η ∈ [0.666, 1] at u = 3, [0.400, 0.600] at u = 5, [0.500, 0.625] at u = 8, η ∈ [0.315, 0.368] at u = 19, [0.018, 0.037] at u = 53, [0.092, 0.107] at u = 65. Over 20 ≤ u ≤ 120: η ≤ 0.1851 (S = {3}) and ≤ 0.3809 (S = {3,5}). κ ≤ 1.400·(bit length of u) on 8 ≤ u ≤ 120. |3ᵇ − 2ᵘ| = 1 only at (b, u) ∈ [(1, 1), (1, 2), (2, 3)].
**Barrier (conditional on the External input: Baker–Wüstholz/Matveev).** For S-unit nodes with u ≥ u₀(S): κ ≤ C log u, C = C(S). Suppose a K = 0 balanced identity has ρ̂ = 1/κ_min ≤ ε (so every node has κᵢ ≥ 1/ε, and ε is small enough that 1/(Cε) ≥ 1). For every node, κᵢ ≤ C log uᵢ gives uᵢ ≥ exp(κᵢ/C) ≥ U := exp(1/(Cε)), and
 uᵢ/κᵢ ≥ uᵢ/(C log uᵢ) ≥ U/(C log U) = ε·exp(1/(Cε)),
because u ↦ u/(C log u) is increasing for u ≥ e and uᵢ ≥ U ≥ e. Since δ + 1 = D₂/Π = max uᵢ/κᵢ on the balanced schedule,
 δ + 1 ≥ ε·exp(1/(Cε)).
(The monotonicity step is used instead of bounding 1/κ below by ε from κ ≥ 1/ε.) So within K = 0 balanced S-unit identities, **rate → 0 costs scaled depth growing like exp(1/ε)**, conditionally on the linear-forms input; the computed candidate Pareto set below is a curve, not a point.
*Candidate Pareto set (§I; scope).* Searches: K = 0 over S = {3} (15 nodes, 86 identities) and S = {3,5} (83 nodes, 73949 identities); K = 1, 2, 3 over S = {3} (556, 1543, 1223 identities with H ≤ 5000); K = 1 over S = {3,5} (8925). **Every** identity of every pool is evaluated with exact cells and with its two schedules (balanced and, for K ≥ 1, common) — there is no surrogate prefilter (the first version screened the K = 0 pools with the surrogate rate 1/κ_min⁻ and evaluated exact cells only for survivors, which cannot prove that a discarded candidate is dominated). Each identity is certified by the rational prime-exponent equations (exponent of 2 equal to 1, exponent of every prime of S equal to 0, solved exactly in ℚ); the displayed points are re-verified by factorisation. The 700-bit enclosure of ln 2 is used only for positivity of the tail (K₀) and for the precision measurements, never to decide that an identity holds, since an enclosure cannot distinguish equality from a small nonzero error. Every rate ρ is the exact cell measure. The coordinates are computed against the grid-lower value Π⁻ of the precision rate, so the listed ρ̂ and δ are **upper bounds** of the true coordinates; the displayed intervals [ρ̂⁻, ρ̂⁺], [δ⁻, δ⁺] come from Π⁻ ≤ Π ≤ Π⁺ (grid 1/256). The ranking uses the **two** coordinates (ρ̂, δ); the height H is reported for each point but **not ranked** (a three-coordinate Pareto set was not computed). Each listed point is not certifiably dominated by any searched point (no other searched point has upper coordinates at most the lower coordinates of this one, strictly better in one); ties with identical computed coordinates (point #0, shared with other expressions of CC-01) are not resolved. This is therefore a **candidate (computed non-dominated) set within the searched pools**, not a proved frontier: identities outside the pools (larger u, larger H, other prime sets, K ≥ 1 beyond the pools) are not covered. Points (ρ̂ upper bound, δ upper bound), moment order K, height H, schedule (`bal` balanced, `common`, CC-01 `bal` = its exponent schedule), nodes (x; a):

Format: ρ̂, δ, moment order K, height H, schedule (`bal` balanced, `common`, CC-01 `bal` = its exponent schedule), the multiplicative primes {2, …}, nodes xᵢ, coefficients aᵢ.

- #0 rhohat=0.5000 delta=0.0000 K=0 S={2,3} sched=bal H=3.0 x=[-1/4,1/8] a=[-2,1]
- #1 rhohat=0.3333 delta=0.2929 K=0 S={2,3,5} sched=bal H=11.0 x=[1/8,-1/16,-3/128] a=[3,-6,2]
- #2 rhohat=0.2500 delta=0.5323 K=0 S={2,3,5} sched=bal H=17.0 x=[-1/16,-3/128,37/32768] a=[-12,7/2,3/2]
- #3 rhohat=0.2385 delta=0.6700 K=0 S={2,3,5} sched=bal H=19.0 x=[-3/128,7/128,37/32768] a=[-5/2,12,-9/2]
- #4 rhohat=0.2205 delta=0.6994 K=1 S={2,3,5} sched=bal H=604.5 x=[-1/16,-3/128,7/128,-23/2048] a=[-1455/7,2,-1371/7,1392/7]
- #5 rhohat=0.1902 delta=0.8618 K=1 S={2,3,5} sched=bal H=878.0 x=[-1/16,-3/128,7/128,-13/256] a=[-357,176,-171,174]
- #6 rhohat=0.1250 delta=1.0000 K=1 S={2,3,5} sched=common H=878.0 x=[-1/16,-3/128,7/128,-13/256] a=[-357,176,-171,174]
- #7 rhohat=0.1192 delta=1.6244 K=1 S={2,3,5} sched=common H=1189.5 x=[-3/128,7/128,-13/256,-23/2048] a=[-481/2,-461/2,-485/2,476]
- #8 rhohat=0.1163 delta=5.2836 K=1 S={2,3} sched=common H=2941.0 x=[-13/256,7153/524288,-5077565/134217728] a=[-92060636/92989,-90479823/92989,90944768/92989]

(candidate set of size 9; row 0 is CC-01; Taylor (1, 0) is dominated by it.) Among all searched identities with δ = 0 the minimum ρ̂ is exactly 1/2 (consistent with E40-3, which proves it for all dyadic identities). The identities with K ≥ 1 vanishing moments extend the frontier at large δ: their own Pareto set has 7 points, 2 of 7 of which are weakly dominated by K = 0 points (the other five are rows #4–#8).

**BA-96 status: not escaped; replaced by an explicit candidate Pareto set with a sharp (proved) zero-depth endpoint.** Every point with ρ̂ < 1/2 pays positive scaled depth (E40-3: δ = 0 ⇒ ρ̂ ≥ 1/2), so the "linear 2-adic depth" price of BA-96 stays. What changes is the exchange rate. A multicutoff schedule buys rate cheaply and **without any moment cancellation** (K = 0, heights 11–19): the three-node identity 3 ln(9/8) − 6 ln(15/16) + 2 ln(125/128) = ln 2 (x = 1/8, −1/16, −3/128; H = 11) has ρ = 1/3, **ρ̂ = 0.3333 at scaled depth δ = 0.2929 and height 11** (upper enclosures; certified intervals [0.3330, 0.3333] and [0.2919, 0.2929]), whereas the common-cutoff K1 point (K = 1, H = 61) has (ρ̂ / δ) = 0.2500 / 1.5000. A common-cutoff K = 1 identity has computed ρ̂ ≤ 0.1250 at δ ≤ 1.0000 (row #6, H = 878; intervals [0.1248, 0.1250] and [0.9980, 1.0000]), consistent with BA-96's depth bound K₂ ≥ κ. The sharp statements are E40-3 (zero depth), E40-5 (height) and E40-6 (rate → 0 forces δ → ∞ under the Baker-type input). The two-node identity 5 ln(9/8) − 2 ln(243/256) has ρ̂ = 0.3333, δ = 0.8618 and is dominated.

### E40-7 (depth, precision, numerator height, period)
For every identity/schedule: d ≤ D₂N + log₂M_max + v₂(D) + 1 (D = lcm of den aᵢ). **Precision (corrected).** With H = Σ|aᵢ|, ξ = max|xᵢ| and Mᵢ + 1 > λᵢN, the Taylor remainder gives |S_N − ln 2| ≤ Σ|aᵢ||xᵢ|^{Mᵢ+1}/((Mᵢ+1)(1−|xᵢ|)) ≤ C·2^{−ΠN} with the identity-dependent constant C = H/(1−ξ), hence P = ⌊−log₂|S_N − ln 2|⌋ ≥ ΠN − log₂(H/(1−ξ)) − 1 for every N; and eventually (using Mᵢ + 1 > λ_min N) |S_N − ln 2| ≤ C′ 2^{−ΠN}/N, so P ≥ ΠN + log₂N − log₂C′ − 1. The universal bound **P ≥ ΠN − 12 claimed in the first version is false**: take the Taylor identity (node −1/2, coefficient −1, schedule 1) and add two cancelling ln(3/2) terms (node ½, coefficients ±2³⁰, schedules 1 and 2; the identity is unchanged, Π = 1). At N = 16 the exact perturbation 2³⁰(ℓ₁₆(½) − ℓ₃₂(½)) has magnitude greater than 2 while the Taylor tail is below 1, so |S₁₆ − ln 2| > 1 and P = −9 < 0, whereas ΠN − 12 = 4 (replayed exactly). On the eight listed rows at N = 96 the bound P ≥ ΠN − 12 does hold (finite measurement, not a theorem), and the corrected bound is checked on each row. Because S_N is rational and ln 2 is irrational, S_N ≠ ln 2 and P is always defined (the enclosure certifies the floor); if S_N = 0 (e.g. N = 0) the numerator A = 0, and we set bits(A) := 0 and q := 1 by convention. Further: e = max(0, d − P) (exact by definition), bits(A) = P + e + log₂q + O(1) (checked within ±3 on the rows with S_N ≠ 0). Finite measurements at N = 96

- Taylor: d=101 P=102 e=0 bitsA=225 bitsq=124
- CC-01 (exponent schedule): d=101 P=101 e=0 bitsA=162 bitsq=62
- two-node (balanced): d=176 P=101 e=75 bitsA=216 bitsq=40
- three-node (balanced): d=118 P=102 e=16 bitsA=158 bitsq=41
- K1 common: d=242 P=98 e=144 bitsA=270 bitsq=29
- K1 balanced: d=173 P=97 e=76 bitsA=223 bitsq=50
- K2 common: d=380 P=95 e=285 bitsA=399 bitsq=19
- K2 balanced: d=173 P=92 e=81 bitsA=243 bitsq=70

CC-01 has e = 0 (zero scaled depth); K1/K2 on a common schedule pay by far the largest scaled depth e, and the balanced schedule cuts it roughly in half. Exact depth laws: Taylor d = N + log₂N at N = 2ʳ (r = 4…7), CC-01 d = N + r − 2 (exact replay at N = 2ʳ, r = 4…7). Periods (ord_q(2), q = odd part, N = 24; inherited from Phase 39 §5): Taylor 3960, CC-01 60, two-node 12.

---

## §3 Track F — consecutive CR-07 blocks with multiples of p removed

Notation: p odd prime, block I = (K, K′], L = K′ − K, M = {m ∈ I : p ∤ m}, |M| ≥ 1. A *witness* is a prime q ≠ p such that v_q(m) attains its maximum over M at exactly one m (equivalently v_q(1/m) attains a strict minimum at one index — the hypothesis of GF-216). A witness makes the CR-01 combination Σ_{m∈M} T_m^{(p,b)} normal in base b for every b with p ∤ b (GF-216, Lean-checked). |M| = 1 is trivially witnessed.

### F40-1 (prime-power isolation; exact)
A witness exists **iff** |M| = 1 or there are a prime q ≠ p and a ≥ 1 such that exactly one m ∈ M is divisible by qᵃ.
*Proof.* (⇒) take a = the maximum of v_q. (⇐) if exactly one element is divisible by qᵃ, every maximizer of v_q is divisible by qᵃ, so the maximizer is unique and v_q ≥ a. ∎ (Replay L1: 39480 blocks, p = 3, 5, 7, 11, K′ ≤ 140.)

### F40-2 (exact 2-adic window theorem)
Let m* = the unique element of I with maximal v₂ (m* = (K′ ≫ s) ≪ s, s the highest bit where K and K′ differ), ℓ = m* − K − 1, r = K′ − m* (elements of I to the left/right of m*). Then
 **2 is a witness ⇔ p ∤ m*, or max(ℓ, r) = 0, or min(ℓ, r) < 2^{⌊log₂ max(ℓ, r)⌋}.**
*Proof.* If p ∤ m*, m* is the unique 2-maximizer in M. If p | m*, remove it: let s₀ = ⌊log₂ max(ℓ, r)⌋ (s₀ < v₂(m*) since m* ± 2^{v₂(m*)} would lie outside I by maximality). The elements of I \ {m*} with maximal v₂ = s₀ are m* + j2^{s₀}, j odd, |j| ≥ 1; j = ±1 are in I iff the corresponding side has ≥ 2^{s₀} elements, j = ±3 would need max(ℓ, r) ≥ 3·2^{s₀} ≥ 2^{s₀+1}, contradicting the choice of s₀; and m* ± 2^{s₀} is not a multiple of p (p odd). So the maximizer is unique iff exactly one side reaches 2^{s₀}. ∎ (Replay L2: 169432 blocks, p = 3…13, K′ ≤ 260, direct test = formula; 3510 blocks have no witness at 2.) Smallest 2-defective blocks: p = 3 (4, 7] with odd witnesses [5, 7]; p = 5 (8, 11] with odd witnesses [3, 11]; p = 7 (12, 15] with odd witnesses [3, 5, 13]; p = 11 (20, 23] with odd witnesses [3, 7, 23]; p = 13 (24, 27] with odd witnesses [3, 5].

### F40-3 (threshold K = L; doubling regime; prime-cutoff exceptions)
(a) **If K ≤ K′/2 (⇔ K ≤ L) every block has the witness 2ˢ, 2ˢ = largest power of two ≤ K′, for every odd p.** Indeed K′/2 < 2ˢ ≤ K′, 2ˢ ∈ I, and 2ˢ is the only element of I with v₂ = s (2·2ˢ > K′); 2ˢ is coprime to p. (L6 replay K′ ≤ 600.)
(b) *Prime cutoff criterion (B).* If I contains a prime q ≠ p with 2q > K′ then q isolates itself (q ∈ I, 2q ∉ I). For K′ ≥ 11 the interval (K′/2, K′] contains ≥ 2 primes (Ramanujan, **External input**), at least one ≠ p; so the only exceptions to "the Bertrand interval contains a prime ≠ p" are K′ ≤ 10. Exhaustive scan **K′ ≥ 2**, K′ ≤ 1000, p ≤ 31 (§L5): exceptions are exactly **(p, K′) = (3, 4), (5, 6), (7, 10)**; none for p ≥ 11. The case K′ = 1 is outside the scan and is an exception for every p: the interval (½, 1] contains no prime (the block (0, 1] = {1} has |M| = 1 and is trivially witnessed). In each exception the doubling blocks still have witness 2ˢ by (a).
(c) *Gap regime* K > L (K ≥ L + 1): blocks with q ∈ I, 2q > K′ are done; the rest is governed by F40-4.

### F40-4 (Sylvester–Schur with multiples of p removed: exact reduction)
(A) If some m ∈ M is divisible by qᵃ with q ≠ p and qᵃ ≥ L, then q is a witness (an interval of length L contains at most one multiple of qᵃ). Hence: **a block without witness has all elements of M "L-powersmooth": q^{v_q(m)} < L for all m ∈ M, q ≠ p.**
(B) *Sylvester–Schur (External input).* For K ≥ L, ∏_{m∈I} m has a prime factor q > L. If that factor divides some m ∈ M, q ≠ p and qᵃ = q > L gives a witness. **So for K ≥ L a block without witness must have every prime q > L of ∏I dividing only multiples of p, and all of M is L-smooth.** This is the exact p-avoiding Sylvester–Schur form; the proof of Sylvester–Schur does not pass to the set M (a product of non-consecutive integers) and I have no proof.
(C) *Exhaustive classification (Finite certificate, §L3).* For every block with |M| ≥ 2 and K′ ≤ N the three rigorous criteria A (qᵃ ≥ L), B (prime cutoff), C (2-adic window F40-2) cover **every** block; moreover **every 2-defective block is already covered by A** (and by B for the vast majority):

| p | K′ ≤ | blocks | 2-defective | defective ∩ A | defective ∩ B | covered only by C |
|---|------|--------|-------------|---------------|---------------|-------------------|
| 3 | 1100 | 603718 | 35187 | 35187 | 35008 | 0 |
| 5 | 1100 | 604011 | 10293 | 10293 | 10188 | 2 |
| 7 | 1100 | 604136 | 8282 | 8282 | 8213 | 1 |
| 11 | 900 | 404388 | 2136 | 2136 | 2098 | 0 |
| 13 | 900 | 404412 | 2022 | 2022 | 1989 | 0 |

(2620665 blocks in total.) An independent definition-level scan (L4, no criteria) finds a witness in every block with K′ ≤ 600 for p = 3, 5, 7 (120000, 144000, 154715 blocks).
(D) **Conjecture PAS(p) (Open).** For every odd prime p and every block with |M| ≥ 2 that is 2-defective (F40-2) there are m ∈ M and a prime q ≠ p with q^{v_q(m)} ≥ L. This is the p-avoiding prime-power Sylvester–Schur statement restricted to the blocks that the 2-adic window cannot handle; with F40-1–F40-3 it would prove a unique-minimum witness, hence base-b normality of the CR-01 combination, for **every** consecutive block and every odd p ∤ b. Status: verified for all blocks with K′ ≤ 1100 (p = 3, 5, 7) and K′ ≤ 900 (p = 11, 13) (every 2-defective block is A-covered); no counterexample appears in any exhaustive scan.

### F40-5 (protected-prime grouping beyond CR-01; weighted heads)
**Template.** For a prime p ≥ 5 (p ∤ 6): w(k) = 4[2|k] + 3[3|k] − 6[6|k] is constant on p-rays (E40-3 remark), hence
 ln 2 = Σ_{p∤m} w(m)·T_m^{(p)},  T_m^{(p)} = Σ_{j≥0} 1/(m pʲ 2^{m pʲ}),
and the ordered head F_K^{(p)} = Σ_{m ≤ K, p∤m, w(m)≠0} w(m) T_m^{(p)} is a CR-01 combination with coefficients a_m = w(m) ∈ {1, 3, 4}. Its GF-216 witness condition is v_q(w(m)/m) uniquely minimal.
**Theorem F40-5.** (i) For every prime p ≥ 5 and every K > 57 (that is, K ≥ 58), F_K^{(p)} is normal in base 2 (Lean-supported through GF-216). Proof: (K/3, K/2] contains at least two primes — a finite check for 58 ≤ K ≤ 3000, and Nagura's theorem [External input] applied at n = ⌈K/3⌉ and again at ⌈6n/5⌉ for K > 3000 — so it contains a prime q ∉ {2, 3, p}; the index 2q ≤ K has w = 4 and is not divisible by p, m = q has w = 0 (not in M), 3q > K, and q ∤ w(m) for every m, so v_q(a_{2q}/(2q)) = −1 is the unique strict minimum. (ii) The head with K = 1 is **empty** (w(1) = 0), so the exceptional table below concerns nonempty heads, K ≥ 2. For 2 ≤ K ≤ 57 an exhaustive scan over p ∈ {5, …, 73, 101} (20 primes; p = 101 represents every p > 74) shows that **the only heads without a unique-minimum witness are K ∈ {4,5,9,10,11,16,17,33}**, and K ∈ {4,5,9} for every p (p = 5: {4,5,9,10,11}; p = 7: {4,5,9,16,17}; p = 11: {4,5,9}; p = 13: {4,5,9,33}; p = 17: {4,5,9}; p = 101: {4,5,9}). The scan also covers 58 ≤ K ≤ 240 (1494 explicit cases of the prime-q construction) and the Nagura interval (n, 6n/5) for 25 ≤ n ≤ 3000. For the uncovered heads, normality is *not* refuted; the cyclotomic checker (CR-01) would decide them but is not run here.
**Assessment.** Protected-prime grouping is a usable template beyond CR-01 *for ordered heads*, with the isolating prime living at 2q (weight 4), not at a prime index. It does **not** by itself decide ln 2 (needs D_N(F_N) → 0 along the moving cutoff, GF-200).

### F40-6 (native ternary and other radices)
ln 2 = 2 atanh(1/3) = 2 Σ_{m odd} 3^{−m}/m (enclosure agreement to 3^{−395}); the ray decomposition with protected prime p ≥ 5 uses weights 2 on odd m (constant on p-rays; an odd m stays odd). Ordered heads F_K = 2 Σ_{m odd ≤ K, p∤m} T_m^{(3,p)} have the unique 3-adic maximizer 3ᵃ, a = ⌊log₃K⌋ (3ᵃ is odd and coprime to p ≥ 5): any other element with v₃ = a is 3ᵃ·j with j odd, 3 ∤ j, j ≥ 5, hence ≥ 5·3ᵃ > 3^{a+1} > K. So every ordered head is **normal in base 3** (GF-216 (iii) for p = 5; replayed here for p = 5, K ≤ 599). By the radix classification (E40-3 lemma) **no other radix** has a cyclotomic representation: b = 2 (affine line; the weights w_{b′}(k) = (1−b′) + b′w(k) are nonnegative exactly for −1/3 ≤ b′ ≤ 1, an interval containing both Taylor and CC-01, and CC-01 is the endpoint b′ = 1 at which the weight vanishes on all k coprime to 6, T₁ = 0, and the rate optimum is attained) and b = 3 (unique); radix 4 and every b = 4…16 (U ≤ 24) are impossible (§G). The protected prime must satisfy p ∤ b, so p = 3 is excluded in base 3.

### F40-7 (growth obstruction for exponentially weighted rays)
*Scope: singleton weights at their original index.* A node x = n/2ᵘ (n odd), written as a *base-2* series in 1/(k2ᵏ), has the **signed** weight g(k) = (−1)^{k+1} rᵏ with r = 2x = n/2^{u−1} (the Taylor sign (−1)^{k+1} must be kept). For a prime p ≥ 3 the sign cancels in the constancy test, (−1)^{kp+1} = (−1)^{k+1}, so g(kp) = g(k) for all k reduces to r^{k(p−1)} = 1, i.e. |r| = 1, i.e. n = ±1 and u = 1 (x = ±1/2). Every other node (K1's −5/32, the two- and three-node identities, all S-unit nodes) therefore carries a *singleton* weight that is not ray-constant at its own index (|r| < 1 for the listed nodes, so |g| decays exponentially). This does **not** exhaust alternative regroupings of finite combinations: a finite combination of such nodes, regrouped at other indices, can have ray-constant total weights although no singleton does — CC-01 is the example (its nodes 1/8, −1/4 are not ray-constant, yet its combined weight w(k) is, for p ∤ 6, after re-expanding in the cyclotomic alphabet). Within the cyclotomic alphabet L_u = ln(1 − 2^{−u}) (bounded integer weights, constant on p-rays for p ∤ lcm of the support of u), E40-3 shows that the representations of ln 2 form exactly the radix-2 line b′; whether other regroupings outside that alphabet exist is not decided here. (§N; Paper proof + finite checks.)

---

## §4 Evidence classification

| Result | Label | Evidence |
|---|---|---|
| E40-1 band lemma, good-prime rate formula (p² > M_max; top band needs a unique largest schedule) | Paper proof (+ Finite certificate for cells and 353 primes) | script §C, §D |
| E40-2 exceptional primes: upper envelope; limsup = Δ_ℓ under a unique leading slope; counterexamples to the exact formula and to the universal ln 2 bound | Paper proof; Finite certificate (ODD1, K2, K3, Størmer, counterexamples) | script §K |
| E40-3 radix classification | Paper proof using Zsigmondy [External input]; Finite certificate U ≤ 40 | script §G |
| E40-3 zero-depth barrier ρ̂ ≥ ½ (equality iff CC-01) | Paper proof (on classification) | script §D, §H |
| E40-4 structural savings | Paper proof (≤); Finite certificate (=, K1–K3) | script §D |
| E40-5 height law | Paper proof; Finite certificate | script §F |
| E40-6 efficiency table; candidate Pareto set in (ρ̂, δ) | Finite certificate (S = {3}, {3,5}, bounded U, H; every identity evaluated; height not ranked; not a proved frontier) | script §I, §J |
| E40-6 depth barrier exp(1/ε) | Paper proof **conditional on External input** (Baker–Wüstholz) | — |
| E40-7 precision bound with identity-dependent constant; counterexample to P ≥ ΠN − 12 | Paper proof; Finite certificate | script §E |
| E40-7 depth/period measurements | Finite certificate (N = 96, 24) | script §E |
| F40-1, F40-2, F40-3 (a) | Paper proof; Finite certificate replay | script §L |
| F40-3 (b) Bertrand exceptions (K′ ≥ 2; K′ = 1 has no prime in its interval for any p) | External input (Ramanujan) + Finite certificate K′ ≤ 1000 | script §L5 |
| F40-4 (A), (B) reduction | Paper proof (+ Sylvester–Schur [External input]) | — |
| F40-4 (C) classification K′ ≤ N | Finite certificate | script §L3, §L4 |
| F40-4 (D) PAS(p) | **Open** | — |
| F40-5 weighted CC-01 heads | Paper proof for K ≥ 58 (finite check to 3000 + Nagura [External input] beyond); Finite certificate for nonempty heads 2 ≤ K ≤ 57 (the head K = 1 is empty); normality conclusion Lean-supported (GF-216) | script §M |
| F40-6 native ternary heads | Lean-supported paper proof (GF-216 (iii)); Finite certificate K ≤ 599 | script §M |
| F40-7 growth obstruction (singleton weights at their original index only) | Paper proof; Finite certificate | script §N |

Not established: normality or nonnormality of ln 2 in any base; PAS(p); the Baker-type barrier unconditionally; the exact full off-radix rate of a general identity (only the upper envelope, and the limsup under a unique leading slope); a proved (rather than computed-candidate) Pareto frontier, and any three-coordinate (rate, depth, height) ranking; any statement for nodes outside the searched S-unit pools (U ≤ 26–28 for K ≥ 0 at S = {3}, U ≤ 12–26 for S = {3,5}) beyond what the proofs above give.

## §5 Replay

`python -B scripts/phase40_joint_log_rays_sonnet.py` (≈ 1–2 minutes, exit status 0 iff every check passes and every ledger value equals the value in this note; the string comparison covers the ledger entries only). The AST audit is script-local: it does not cover the transitive standard-library import closure. Sections: A audit, B enclosures, C band lemma, D exact rates, E measurements, F height law, G radix classification, H line family, I Pareto search, J efficiency, K exceptional primes, L block classification, M protected-prime heads and ternary, N growth obstruction, Z ledger comparison with the appendix below.

<!-- LEDGER-BEGIN -->
```text
ln2_enclosure_width_bits_ge = 600
band_lemma_good_primes_checked = 353
taylor_rho = 1
cc01_rho_exponent = 1/2
line_b_half_rho_exact = 1
line_b_half_rho_partial_lb_h120 = 0.991735
k1_common_rho = 1/4
k1_common_rhohat_delta = 0.2500 / 1.5000
k1_bal_rho = 5/12
k1_bal_rhohat_delta = 0.4166 / 0.8686
k2_common_rho = 1/6
k2_common_rhohat_delta = 0.1666 / 3.0000
k2_bal_rho = 1/2
k2_bal_rhohat_delta = 0.5000 / 0.8686
k3_common_rho = 1/8
k3_common_rhohat_delta = 0.1250 / 4.5000
k3_bal_rho = 1/2
k3_bal_rhohat_delta = 0.5000 / 1.8358
two_node_balanced_rho = 1/3
two_node_balanced_rhohat = 0.3333
two_node_balanced_delta = 0.8618
three_node_balanced_rho = 1/3
three_node_balanced_rhohat = 0.3333
three_node_balanced_delta = 0.2929
meas96_taylor = d=101 P=102 e=0 bitsA=225 bitsq=124
meas96_cc01_exponent = d=101 P=101 e=0 bitsA=162 bitsq=62
meas96_twonode_balanced = d=176 P=101 e=75 bitsA=216 bitsq=40
meas96_threenode_balanced = d=118 P=102 e=16 bitsA=158 bitsq=41
meas96_k1_common = d=242 P=98 e=144 bitsA=270 bitsq=29
meas96_k1_balanced = d=173 P=97 e=76 bitsA=223 bitsq=50
meas96_k2_common = d=380 P=95 e=285 bitsA=399 bitsq=19
meas96_k2_balanced = d=173 P=92 e=81 bitsA=243 bitsq=70
cc01_depth_at_2^r = d = N + r - 2 for N = 2^r, r = 4..7
EF2_counterexample_P_at_N16 = P = -9 (negative) against Pi N - 12 = 4
period_taylor_N24 = 3960
period_cc01_N24 = 60
period_two_node_N24 = 12
height_law_cases_verified = 11
radix2_solution_space = affine line c = ((b-1), -2b, -b, 0, 0, b), b in Q (U<=40)
radix2_coprime_base_size_U40 = 39
radix3_unique_solution = c_1 = -2, c_2 = 1: ln 2 = ln(8/9) - 2 ln(2/3)
radix_4_to_16_solutions = none (U<=24)
radix4_even_alphabet = no representation
line_T1_T2_T3 = T_1 = (1-b)/2, T_2 = (5-b)/8, T_3 = (16-b)/24
line_weights_nonnegative_range = w_b(k) >= 0 for all k iff -1/3 <= b <= 1 (Taylor b = 0 and CC-01 b = 1 both inside)
cc01_ray_constant_primes_checked = 5,7,11,13,17 (k p <= 700)
cc01_tail_bound_checks = 3
search_K0_S3_pool_identities = 15 nodes, 86 identities
search_K0_S35_pool_identities = 83 nodes, 73949 identities
search_K1_S3_evaluated = 556
search_K2_S3_evaluated = 1543
search_K3_S3_evaluated = 1223
search_K1_S35_evaluated = 8925
candidate_frontier_00 = rhohat=0.5000 delta=0.0000 K=0 S={2,3} sched=bal H=3.0 x=[-1/4,1/8] a=[-2,1]
candidate_frontier_01 = rhohat=0.3333 delta=0.2929 K=0 S={2,3,5} sched=bal H=11.0 x=[1/8,-1/16,-3/128] a=[3,-6,2]
candidate_frontier_02 = rhohat=0.2500 delta=0.5323 K=0 S={2,3,5} sched=bal H=17.0 x=[-1/16,-3/128,37/32768] a=[-12,7/2,3/2]
candidate_frontier_03 = rhohat=0.2385 delta=0.6700 K=0 S={2,3,5} sched=bal H=19.0 x=[-3/128,7/128,37/32768] a=[-5/2,12,-9/2]
candidate_frontier_04 = rhohat=0.2205 delta=0.6994 K=1 S={2,3,5} sched=bal H=604.5 x=[-1/16,-3/128,7/128,-23/2048] a=[-1455/7,2,-1371/7,1392/7]
candidate_frontier_05 = rhohat=0.1902 delta=0.8618 K=1 S={2,3,5} sched=bal H=878.0 x=[-1/16,-3/128,7/128,-13/256] a=[-357,176,-171,174]
candidate_frontier_06 = rhohat=0.1250 delta=1.0000 K=1 S={2,3,5} sched=common H=878.0 x=[-1/16,-3/128,7/128,-13/256] a=[-357,176,-171,174]
candidate_frontier_07 = rhohat=0.1192 delta=1.6244 K=1 S={2,3,5} sched=common H=1189.5 x=[-3/128,7/128,-13/256,-23/2048] a=[-481/2,-461/2,-485/2,476]
candidate_frontier_08 = rhohat=0.1163 delta=5.2836 K=1 S={2,3} sched=common H=2941.0 x=[-13/256,7153/524288,-5077565/134217728] a=[-92060636/92989,-90479823/92989,90944768/92989]
candidate_frontier_size = 9
candidate_frontier_coordinates = (rhohat, delta) only; height H is reported, not ranked
min_rhohat_at_delta0_searched = 1/2
K_ge1_front_points_dominated_by_K0 = 2 of 7
eta_max_S3_u20_120_upper = 0.1851
eta_max_S35_u20_120_upper = 0.3809
kappa_over_bitlength_u_max_S3_8_120 = 1.400
eta_u53_S3 = [0.018, 0.037]
eta_u65_S3 = [0.092, 0.107]
eta_u19_S3 = [0.315, 0.368]
gersonides_solutions_b75_u120 = [(1, 1), (1, 2), (2, 3)]
odd1_v3_N60 = 38 (M_2=37)
odd1_v3_N120 = 76 (M_2=75)
odd1_v3_N240 = 151 (M_2=151)
depth_sum_counterexample = l_4(1/3) = 31/108, depth 3 at the prime 3, maximal term depth 4 (terms 3 and 4)
node_1_over_n_cost_per_bit = ln 2 exactly (ln n / log2 n)
stormer_exceptional_cost_over_Pi = 0.6932
stormer_delta_primes = 3:0.2560 5:0.2560
EF1_counterexample_envelope = rho-hat + Delta_3 ln 3 / Pi = 1/2 + ln 3 = 1.5986 > ln 2, actual rate 1/2
EF1_counterexample_max_v3_N_le_120 = 3
unique_leading_slope_replay = N = 3^r: v_3(den S_N) = N + r (r = 1..5); lambda = 2/3, N = 3^(r+1): M_2 + r (r = 1..4)
k2_coefficient_primes = 5,17
k3_coefficient_primes = 3,5,7,13,17,31
k2_max_coefficient_prime_depth_N192 = 3
ln43_head_v3_M81 = 85
L1_blocks_checked = 39480
L2_blocks_checked = 169432
L2_two_defective_blocks = 3510
L2_smallest_two_defective_p3 = (4, 7] with odd witnesses [5, 7]
L2_smallest_two_defective_p5 = (8, 11] with odd witnesses [3, 11]
L2_smallest_two_defective_p7 = (12, 15] with odd witnesses [3, 5, 13]
L2_smallest_two_defective_p11 = (20, 23] with odd witnesses [3, 7, 23]
L2_smallest_two_defective_p13 = (24, 27] with odd witnesses [3, 5]
L3_p3_N = 1100
L3_p3_blocks = 603718
L3_p3_two_defective = 35187
L3_p3_defective_by_A = 35187
L3_p3_defective_by_B = 35008
L3_p3_only_C = 0
L3_p5_N = 1100
L3_p5_blocks = 604011
L3_p5_two_defective = 10293
L3_p5_defective_by_A = 10293
L3_p5_defective_by_B = 10188
L3_p5_only_C = 2
L3_p7_N = 1100
L3_p7_blocks = 604136
L3_p7_two_defective = 8282
L3_p7_defective_by_A = 8282
L3_p7_defective_by_B = 8213
L3_p7_only_C = 1
L3_p11_N = 900
L3_p11_blocks = 404388
L3_p11_two_defective = 2136
L3_p11_defective_by_A = 2136
L3_p11_defective_by_B = 2098
L3_p11_only_C = 0
L3_p13_N = 900
L3_p13_blocks = 404412
L3_p13_two_defective = 2022
L3_p13_defective_by_A = 2022
L3_p13_defective_by_B = 1989
L3_p13_only_C = 0
L3_total_blocks = 2620665
L4_p3_blocks = 120000
L4_p5_blocks = 144000
L4_p7_blocks = 154715
L5_p3_bertrand_exceptions = 4
L5_p5_bertrand_exceptions = 6
L5_p7_bertrand_exceptions = 10
L5_p11_bertrand_exceptions = none
L5_p13_bertrand_exceptions = none
L5_p17_bertrand_exceptions = none
L5_p19_bertrand_exceptions = none
L5_p23_bertrand_exceptions = none
L5_p29_bertrand_exceptions = none
L5_p31_bertrand_exceptions = none
L6_doubling_witness = 2^s, s = floor(log2 K')
M_p5_head_exceptions_K_le_240 = 4,5,9,10,11
M_p7_head_exceptions_K_le_240 = 4,5,9,16,17
M_p11_head_exceptions_K_le_240 = 4,5,9
M_p13_head_exceptions_K_le_240 = 4,5,9,33
M_p17_head_exceptions_K_le_240 = 4,5,9
M_p101_head_exceptions_K_le_240 = 4,5,9
M_union_exceptions_all_p = 4,5,9,10,11,16,17,33
M_common_exceptions_all_p = 4,5,9
M_p_tested = 20
M2_cases_checked = 1494
M2_last_K_with_fewer_than_two_primes_below_75 = 57
nagura_checked_range = 25 <= n <= 3000
M3_ternary_heads_checked = K <= 599, p = 5, q = 3
ray_constant_only_nodes = x = ±1/2 (u = 1, |n| = 1) in base 2
weight_bound_L_alphabet = |w(k)| <= sum_{u | k} u |c_u|
growth_obstruction = ray constancy forces |numerator| = 1 and u = 1 (base 2), i.e. only the L-alphabet / b = 2 line
```
<!-- LEDGER-END -->
