# Phase 41 · Wave I · Tracks I & J (`W1-IJ-Sonnet`): joint cell law, reset-defect classification, binomial √2 and GF-232 regroupings

Companion verifier: [`scripts/phase41_joint_cell_packets_sonnet.py`](../../scripts/phase41_joint_cell_packets_sonnet.py) (stdlib only, exact `int`/`Fraction` arithmetic, script-local AST audit, no `/`; `python -B scripts/phase41_joint_cell_packets_sonnet.py` prints `SUMMARY: 58530 [exact] checks passed; zero floats; exit 0`, about 2 s).

This note was written independently of the Sol Track I/J team: no Sol output was read. It changes no registry entry, no benchmark status in `BC-01`…`BC-50`, and no existing file. Cross-model review is not independent human peer review. Every number labelled *Finite certificate* or *finite measurement* below is a finite computation for the stated sample and certifies no limit, dimension or normality statement.

## 0. Header (structured, assignment §8)

**Exact mathematical target.**

* **§4.4 (reconciliation and exact joint information).** (a) Decide whether GF-177/190/211 already give the exact pair (dim_FS, Dim_FS) of T₁+2T₂, 3T₁+2T₂ and T₂₀+T₂₈+T₃₅ (the Phase 40 packet notes proved only one-sided bounds for them). (b) Determine the exact joint dimension, the mutual-information rate and the cellwise annihilator-lattice law of (T₁, T₂), and of cyclotomic tuples in general.
* **J2.** Classify exact and approximate reset defects through Φ_l = {b^{L_l}Φ_{l−1} + δ_l}: sharp sufficient conditions for compression (exact telescoping, joint primary-residue cancellation, finite label alphabets, low window complexity, sparse innovations) and countermodels in which coprime-denominator amplification destroys compression.
* **J3.** Roster-wide search for natural resets and a deep analysis of the √2 binomial reset (GF-233): what exactly blocks Dim_FS(√2) < 1.
* **J5–J6.** Decide whether reorganising the positive dyadic groups of GF-232 into packet structures reduces the unfinished aggregate information, or meets an exact obstruction.

**Established inputs** (cited, not reproved; all *External input*): GF-177 (cell resonance theory, exact (dim_FS, Dim_FS) of rational combinations of rays, registry label Lean-supported paper proof; `notes/phase36/w1-spectra-transfer-sonnet.md` §1–H4) with the gap lemma recorded there; GF-190 (the p | d remark); GF-217 (carry lemma: unimodular maps change window entropy by O(1)); Phase 40 Thm 3.1 (cyclotomic reset), §2 defect calculus and Thm 4.1–4.3 (`notes/phase40/w1-packets-information-sonnet.md`); GF-232 construction (`notes/phase40/w1-packets-partitions-astra.md`); classical facts: lifting-the-exponent, Kummer's theorem, 2 is a primitive root mod 3^k, Kronecker minimality of an irrational linear flow, Chebyshev's bound θ(N) − θ(N/2) ≥ cN, Wall's theorem (rational affine maps preserve normality).

**Current decisive obstruction.** Phase 40 left two things open: the exact dimensions of the cyclic resets (only upper bounds were proved there) and any quantitative statement about natural resets of the √2/ln 2 type. The obstruction in the second case is not the *phase* but the *integer packets*: exact resets exist (Φ_n = 0) but the packets overflow their own windows.

**Proposed method.** (a) Evaluate the GF-177 cell law explicitly: cell vectors v_u ∈ ℚ(ζ_o), a single resonant run has closed-form extrema, and the annihilator lattice Λ_u ⊂ ℤ^r of a tuple gives the joint law cell by cell. (b) Split the information in a packet series into the *footprint* ℓ_l = bitlen_b(N_l) of the integer packets and the *window complexity* γ of the phase orbit set; prove a reduction bound in terms of these two numbers. (c) Test the bound on every candidate series by exact footprint and denominator computations.

**Independent alternative.** Count distinct phase cylinders (finite measurement, §5) instead of analysing labels. Used only for comparison.

**Weakest sufficient new theorem.** Thm 3.2 (dim_J = Dim_J = 1 and mutual-information rate 1 for (T₁, T₂)) and Thm 4.2 (Dim_FS ≤ footprint density + γ).

**Evidence classification.** Labels: *Paper proof* (proved in this note, not formalised), *Finite certificate*, *External input* (imported, see list above), *Open*. No result here is *Kernel-verified*; nothing in this note is kernel-checked or independently refereed.

### Summary of results

| # | Result | Label | Verifier |
|---|---|---|---|
| 2.1 | Single resonant run: closed forms dim = 1 − pρ/((p−1)(a+ρ)), Dim = 1 − ρ/((p−1)a), and θ(Dim) = pθ(dim) | Paper proof | §A |
| 2.2 | Exact (dim_FS, Dim_FS): T₁+2T₂ = (1/2, 3/4); 3T₁+2T₂ and T₁+(2/3)T₂ = (1/4, 1/2); T₂₀+T₂₈+T₃₅ = (7/10, 7/8) | Paper proof from External input GF-177; Finite certificate (cell tables) | §A |
| 3.1 | Annihilator lattices Λ₂ = ℤ(1,2), Λ₃ = Λ₄ = Λ₅ = ℤ(3,2) for (T₁,T₂); exact digit identities bit_j(T₁) + bit_{j+1}(T₂) = 1 in cell 2 and zero gaps of T₁+2T₂, 3T₁+2T₂ | Paper proof; Finite certificate (40000 certified digits) | §B |
| 3.2 | dim_J(T₁,T₂) = Dim_J(T₁,T₂) = 1 and mutual-information rate exactly 1 (Phase 40 only had [1, 5/4]) | Paper proof + External input | §B, §C |
| 3.3 | Cellwise rank upper bound for cyclotomic tuples; exact joint dimension 1 for every pure-ray tuple with b ≡ ±1 (mod p); rank table for φ(o) > 1 | Paper proof (uses gap lemma); Finite certificate; exact value for φ(o) > 1 **Open** | §C |
| 4.1 | Bounded phase set ⇔ finitely many coprime defect denominators | Paper proof | §D |
| 4.2 | Reduction bound Dim_FS ≤ limsup N⁻¹Σ(ℓ_l + r_l + 4) + γ | Paper proof | §D |
| 4.3 | Sufficient conditions: exact telescoping, any finite label alphabet (label entropy irrelevant), polynomial window complexity | Paper proof; Finite certificate | §D |
| 4.4 | Two-prime joint reset: Dim_FS((T₁+2T₂)^{(3)} + (T₁+2T₂)^{(5)}) ≤ 1 − c with c > 0 (base 14) | Paper proof (Kronecker); Finite certificate (zero stretch, density sample); effective c **Open** | §E |
| 4.5 | Countermodels: zero-footprint packets with dim_FS = 1; low description information ≠ low FS-dimension; prime-power full-period uniformity | Paper proof; Finite certificate | §D |
| 5.1 | Natural exact resets for BC-01 √2, BC-02 √3, BC-03 √5, BC-04 φ (base 2) and BC-05 ∛2 (base 6) | Paper proof; Finite certificate | §F |
| 5.2 | Binomial √2: footprint concurrency κ(j) = 2j/3 + O(log j); every consecutive grouping overflows its window; efficiency → 1/3 | Paper proof; Finite certificate | §G |
| 5.3 | Scan negatives: pole-order barriers (ln-type, Li₃, arctan, BBP π), factorial, Lambert, partition and Cahen series | Paper proof (poles); Finite certificate | §F |
| 6.1 | Conservation: den_odd(A_N) = den_odd(S_N) for every dyadic-group partition, ≥ N/2 bits | Paper proof; External input (Chebyshev); Finite certificate | §H |
| 6.2 | GF-232-type groups: ≥ ½log₂N − 1 open groups, footprints overlap, footprint overflow ratio > 1 | Paper proof; Finite certificate | §H |
| 7 | Dim_FS(√2) < 1, effective two-prime constant, exact joint dimension for φ(o) > 1, regrouping with Σℓ < N | **Open** | — |

Relation to `docs/research-objectives.md`: §2–3 serve objective (3) (quantified digit distributions, exact dimensions, joint law); §4–6 serve objective (4) (barriers: where reset arguments provably stop) and give only upper-bound mechanisms for objective (1).

## 1. Notation

b ≥ 2, p an odd prime with p ∤ b, o = ord_p(b), ζ a primitive o-th root of unity, φ(o) = [ℚ(ζ):ℚ]. A_m = Σ_{j≥0} p^{−j} b^{−m p^j}, T_m = A_m/m, and a *combination* is F = Σ a_m T_m (a_m ∈ ℚ) with *weights* w_m = a_m/m on A_m and S = max m. The exponents m·p^j form the *term positions*.

**Cells.** For u ∈ [S, pS) put d_m(u) = max{d : m p^d ≤ u} and the *cell vector* v_u(F) = Σ_m w_m p^{−d_m(u)} ζ^m ∈ ℚ(ζ) ≅ ℚ^{φ(o)}. At scale p^k the positions N ∈ [u p^k, (u+1)p^k) form the cell u; since m p^{d_m(u)+1} ≥ u+1 for every m, *no term position lies strictly inside a cell*: cells are exactly the gaps between consecutive term positions. A cell is *resonant* if v_u(F) = 0.

**Imported (External input, GF-177).** Let R ⊂ [S,pS) be the set of resonant cells, ρ = |R|, f(t) = ρ/(p−1) + |R ∩ [S, t)| (R viewed as a union of unit cells), ζ(t) = f(t)/t. Then dim_FS(F) = 1 − max_t ζ(t) and Dim_FS(F) = 1 − min_t ζ(t) (t ∈ [S, pS]; note ζ(pS) = ζ(S)). Moreover (*gap lemma*): at a resonant cell the prefix F_E, E = u p^k, satisfies b^E F_E ∈ Q⁻¹ℤ with Q the lcm of the weight denominators (independent of k), so the digits in the cell are those of a phase from a finite label set.

**Joint dimension.** For a tuple (x₁,…,x_r), H_L(N) is the Shannon entropy (bits) of the empirical distribution of the r-tuples of L-windows at positions n ≤ N; dim_J = lim_L liminf_N H_L(N)/L and Dim_J = lim_L limsup_N H_L(N)/L (per position, so the maximum is r). The mutual-information rate of a pair is dim(x) + dim(y) − dim_J when all three limits exist.

## 2. Reconciliation: exact dimensions of the Phase 40 resets (Paper proof from External input)

**Theorem 2.1 (single resonant run).** Let R = [a, a+ρ) ⊂ [S, pS) be one run of ρ ≥ 1 resonant cells (a ≥ S, a+ρ ≤ pS). Then
```math
\zeta_{\min}=\frac{\rho}{(p-1)\,a},\qquad \zeta_{\max}=\frac{p\,\rho}{(p-1)(a+\rho)},
```
so dim_FS = 1 − ζ_max, Dim_FS = 1 − ζ_min, and with θ(x) = x/(1−x) one has θ(Dim_FS) = p·θ(dim_FS) (the equality case of the GF-177 inequality θ(β) ≤ pθ(α)).

*Proof.* f is constant on the two non-resonant stretches [S,a] and [a+ρ,pS] and has slope 1 on R. Where f is constant, ζ = f/t decreases; on R, ζ′ = (t − f)/t² > 0 because f(t) < t (the resonant mass cannot exceed the length of the interval). So ζ decreases on [S,a], increases on [a,a+ρ], decreases on [a+ρ,pS]. The candidates for the minimum are ζ(a) = ρ/((p−1)a) and ζ(S) = ρ/((p−1)S) ≥ ζ(a); for the maximum ζ(a+ρ) = pρ/((p−1)(a+ρ)) and ζ(S) ≤ ζ(a+ρ) since a+ρ ≤ pS. For θ: (1−ζ_min)/ζ_min = (p−1)a/ρ − 1 and p(1−ζ_max)/ζ_max = (p−1)(a+ρ)/ρ − p = (p−1)a/ρ − 1. ∎

**Theorem 2.2 (exact values).** For p = 3, b = 2 (cell tables from the verifier, §A):

| combination | weights on A_m | resonant run (a, ρ), S, pS | (dim_FS, Dim_FS) |
|---|---|---|---|
| T₁ + 2T₂ | (1, 1) | (2, 1), S = 2, [2,6) | (1/2, 3/4) |
| 3T₁ + 2T₂ | (3, 1) | (3, 3), [2,6) | (1/4, 1/2) |
| T₁ + (2/3)T₂ | (1, 1/3) | (3, 3), [2,6) | (1/4, 1/2) |
| T₂₀ + T₂₈ + T₃₅ | (1/20, 1/28, 1/35) | (84, 21), S = 35, [35,105) | (7/10, 7/8) |

*Proof.* Hand check of the first row with ζ = −1 (o = 2): v_u = −3^{−d₁(u)} + 3^{−d₂(u)}; u = 2: −1 + 1 = 0; u = 3,4,5: d₁ = 1, d₂ = 0, −1/3 + 1 ≠ 0. The verifier (§A) evaluates the same recursion in all four rows and the GF-177 registry triple, and Theorem 2.1 gives the values: row 1, ζ_max = 3/(2·3) = 1/2, ζ_min = 1/(2·2) = 1/4; row 4, ζ_max = 3·21/(2·105) = 3/10, ζ_min = 21/(2·84) = 1/8. ∎

**Consequences.** (i) The one-sided bounds of Phase 40 (Thm 3.1: Dim ≤ p(u − c_min)/((p−1)u), dim ≤ (u − c_min)/((p−1)c_min) with the displayed (u, c_min) = (2,1), (84,35)) are the exact values; the lower bounds (1/3, 3/5) of Cor 3.2 are not sharp. (ii) The registry scope sentences of GF-233 and GF-234 that leave "exact dimensions of T₁+2T₂ open" are superseded by GF-177/190 together with Thm 2.1; the integrator should adjust them (not done here). (iii) *Finite certificate:* on the grid T₁ + (n/d)T₂ with n, d ≤ 12 exactly two resets occur (a = 2, 2/3), both single runs with θ(Dim) = 3θ(dim) (cf. CR-02).

## 3. Joint cell law of (T₁, T₂) and of cyclotomic tuples

**Setting.** b = 2, p = 3, ζ = −1 (o = 2). Cell vectors lie in ℚ¹, so a tuple of r rays has per-cell rank ρ_u ≤ 1 and an annihilator lattice Λ_u = {λ ∈ ℤ^r : Σ λ_i v_u(F_i) = 0}.

**Theorem 3.1 (lattice law and exact digits).**
(i) For (T₁, T₂): v_2 = (−1, 1/2), v_3 = v_4 = v_5 = (−1/3, 1/2); hence Λ₂ = ℤ(1, 2), Λ₃ = Λ₄ = Λ₅ = ℤ(3, 2), |det| = 4, and the two annihilator circles {x+2y ∈ ℤ}, {3x+2y ∈ ℤ} meet in exactly 4 points.
(ii) Let z₁ = T₁ + 2T₂ = A₁ + A₂ and z₂ = 3T₁ + 2T₂ = 3A₁ + A₂. The binary digits of z₁ vanish on (2·3^k, 3^{k+1}] and those of z₂ on (3^{k+1}, 2·3^{k+1}] (k ≥ 1, resp. k ≥ 0).
(iii) In cell 2 (positions n ∈ (2·3^k, 3^{k+1} − L − 2)) bit_n(T₁) + bit_{n+1}(T₂) = 1, i.e. x = 1 − 2y digitwise, up to a shift of one place.

*Proof.* (i) is the cell computation above. (ii) For z₁ pair the terms of A₁ and A₂ with the same j: 3^{−j}(2^{−3^j} + 2^{−2·3^j}) = 3^{−j} 2^{−2·3^j}(2^{3^j} + 1), and v₃(2^{3^j} + 1) = j + 1 (lifting the exponent), so at E = 2·3^k the prefix satisfies 2^E z₁,E ∈ ℤ; the next term sits at 3^{k+1} with leading digit beyond position 3^{k+1}, and all terms are positive, so there is no borrow. For z₂ pair the A₂-term j (position 2·3^j) with the A₁-term j+1 (position 3^{j+1}, weight 3·3^{−(j+1)} = 3^{−j}): 3^{−j}2^{−3^{j+1}}(2^{3^j} + 1), again integral at E = 3^{k+1}, and the unpaired term 3·2^{−1} is dyadic. (iii) By (ii), {2^n x} + {2^{n+1}y} ∈ ℤ + ε_n with 0 < ε_n < 2^{n−3^{k+1}+O(1)}, where x = T₁, y = T₂; the sum of two fractional parts in [0,1) that is ≡ ε_n (mod 1) and positive equals 1 + ε_n′, so the digits are complementary except within L + 2 of the next term. ∎

*Finite certificate (§B).* The first 40000 binary digits of T₁, T₂, z₁, z₂ are certified by interval arithmetic (value in [partial sum, partial sum + 2^{−N}Σ|a|]); (ii) is checked for k ≤ 8 and (iii) at 9596 positions (k = 3..8). The sets S₂(L), S₃(L) of dyadic window pairs whose *open* cell meets the line x+2y ∈ ℤ, resp. 3x+2y ∈ ℤ, have |S₂(L)| = 2^{L+1} for L ≤ 7 and |S₃(L)| = 4 (L = 1), 2^{L+2} (2 ≤ L ≤ 7); the observed joint windows of the actual digits (scale 3⁸..3⁹, L ≤ 5, exact margins) lie in these sets and in fact fill them.

**Theorem 3.2 (joint dimension and mutual information of (T₁, T₂)).** dim_J(T₁,T₂) = Dim_J(T₁,T₂) = 1 and the mutual-information rate of (T₁, T₂) is exactly 1 (of the possible 2 for the pair). The same holds for the pair (z₁, z₂).

*Proof.* *Lower bound:* H(x,y) ≥ H(y), and T₂ has no resonant cell (v_u(T₂) = ½·3^{−d₂(u)} ≠ 0), so dim_FS(T₂) = Dim_FS(T₂) = 1 by GF-177 (External input). *Upper bound:* the cells 2 and 3,4,5 partition each scale, and for every scale k and every position outside O(L) positions around cell boundaries, the joint L-window lies in S₂(L) (cell 2, by Theorem 3.1 (ii),(iii)) or in S₃(L) (cells 3–5, by the same argument applied to 3x+2y ∈ ℤ). The cell count |S₃(L)| ≤ 5·2^L + 4 is elementary: the four segments 3x+2y = j (j = 1..4) have total x-extent 2 and y-extent 3 in the unit square, and a monotone segment meets at most n·Δx + n·Δy + 1 dyadic cells of side 1/n = 2^{−L}. So all but O(L log N) windows up to N lie in a set of at most 7·2^L + 4 pairs; the exceptional windows have total weight λ_N = O(L log N / N) → 0. By the mixture bound H(Σλ P) ≤ Σλ H + H(λ) we get H_L(N) ≤ L + log₂ 7 + o(1), hence Dim_J ≤ 1. Thus dim_J = Dim_J = 1, and dim(T₁) = dim(T₂) = 1 gives the rate 1 + 1 − 1 = 1. For (z₁, z₂): z₂ − z₁ = 2T₁ so (z₁, z₂) and (z₁, T₁) differ by a unimodular map (GF-217 carry lemma, External input); the same two bounds apply. ∎

This replaces the interval [1, 5/4] of Phase 40 Thm 5.2 by the point 1. The Phase 40 bound is not contradicted: the upper end 5/4 came from a one-sided count, not from an annihilator-lattice argument.

**Theorem 3.3 (cyclotomic tuples).** Let F = (F₁,…,F_r) be rational combinations of rays at (b, p), ρ_u = rank_ℚ{v_u(F_i)}, R_J(t) the ratio f_J(t)/t with f_J built from ρ_u exactly as f is built from the resonance indicator.
(a) *(Paper proof, uses the gap lemma.)* If λ ∈ Λ_u then G = Σλ_iF_i is resonant in cell u, so b^E G_E ∈ Q⁻¹ℤ at E = u p^k; hence in cell u the window tuples lie in a union of at most Q^r translates of the subtorus H_u = {θ ∈ (ℝ/ℤ)^r : λ·θ = 0 ∀ λ ∈ Λ_u} of dimension ρ_u, and Dim_J(F) ≤ max_t R_J(t), dim_J(F) ≤ min_t R_J(t).
(b) *(Paper proof + External input.)* If φ(o) = 1 (b ≡ ±1 mod p) every ray T_m has v_u ≠ 0 in every cell, so ρ_u = 1 for any tuple of pure rays and dim_J = Dim_J = 1 for every finite tuple (T_{m₁},…,T_{m_r}); the mutual-information rate is r − 1.
(c) *(Open.)* If φ(o) > 1, ρ_u = rank_ℚ{ζ^{m_i}} =: ρ* is independent of u, giving 1 ≤ dim_J ≤ Dim_J ≤ ρ*; the exact value (equidistribution of the joint windows on H_u) is not proved.

*Proof of (b).* Lower bound by marginals as in Thm 3.2; upper bound by (a) since ρ_u = 1. ∎

*Finite certificate (§C).* (T₁,T₂) at (b,p) = (2,3): rank 1 in the four cells, dim_J = Dim_J = 1. Pure-ray tuples with φ(o) = 1: (T₁,T₂,T₄,T₅,T₇) at (2,3); (T₁,T₂,T₃,T₅) at (4,3); (T₁,T₂,T₃) at (4,5); (T₁..T₄) at (8,7); (T₃,T₆,T₉) at (2,3): all dim_J = Dim_J = 1. Ranks for φ(o) > 1: (T₁,T₂,T₃) at (2,5): 2; at (2,7): 2; (T₁,…,T₅) at (2,11): 4; (T₁,T₁₅) at (2,5): 1 (ζ₄^{15} = −ζ₄). The pair (T₁+2T₂, 3T₁+2T₂) has rank 1 and exactly one resonant member in every cell, so its cellwise "nonresonant members minus rank" is 0; the triple (T₁,T₂,T₃) at (2,3) has rank 1 and a kernel lattice of rank 2 in every cell. The pair (T₁+2T₂, T₂) has lattice (1,0) in cell 2 and (3,−4) in cells 3–5.

## 4. Track J2: classification of exact and approximate reset defects

**Defect calculus (recalled from Phase 40 §2).** z = Σ c_n b^{−n}, c_n ≥ 0 rational, ends 0 = E₀ < E₁ < …, L_l = E_l − E_{l−1}, Π_l = Σ_{E_{l−1} < n ≤ E_l} c_n b^{E_l − n} = N_l + δ_l (N_l = ⌊Π_l⌋ ≥ 0, δ_l ∈ [0,1)), phase Φ_l = {b^{E_l} z_{E_l}} = {b^{L_l}Φ_{l−1} + δ_l}. With c_l = ⌊b^{L_l}Φ_{l−1} + δ_l⌋ and I_l = b^{L_l}I_{l−1} + N_l + c_l one has b^{E_l}z_{E_l} = I_l + Φ_l. *Primary invariance* (exact, §D): den′(Φ_l) = den′(z_{E_l}), where den′ is the part coprime to b. The *footprint* of the packet is ℓ_l = bitlen_b(N_l). For a finite set 𝒫 of rationals with den′ = den, W_𝒫(L) denotes the set of L-windows of the b-ary expansions of the orbit {b^s φ} (φ ∈ 𝒫) and γ(𝒫) = limsup_L log_b|W_𝒫(L)|/L; r_l is the length of the longest run of digit b−1 in the expansion of Φ_{l−1}.

**Theorem 4.1 (bounded phase ⇔ bounded coprime defects).** The following are equivalent: (a) {Φ_l} is finite; (b) {den′(z_{E_l})} is bounded; (c) the denominators den′(δ_l) take finitely many values.

*Proof.* (a)⇔(b) is primary invariance. (b)⇒(c): δ_l ≡ Φ_l − b^{L_l}Φ_{l−1} (mod 1) and den′ of a difference divides the lcm of den′ of the two terms. (c)⇒(b): Φ_l = {b^{L_l}Φ_{l−1} + δ_l} has den′ dividing lcm(den′ δ_1,…,den′ δ_l) which is bounded when finitely many values occur. ∎

So "bounded phase" is a purely arithmetic condition on the defect denominators; the *compression* content lies in the window complexity of the phase orbits (next theorem and Prop 4.5).

**Theorem 4.2 (reduction bound).** Assume L_l → ∞, ℓ_l + r_l + 4 ≤ L_l for all large l (*disjoint footprints*), and Φ_l ∈ 𝒫 finite or, more generally, with W(L) := ∪_l W_{Φ_l}(L). Then
```math
\mathrm{Dim}_{FS}(z)\le \limsup_{N}\frac1N\sum_{E_l\le N}(\ell_l+r_l+4)+\gamma,\qquad
\dim_{FS}(z)\le \liminf_{N}\frac1N\sum_{E_l\le N}(\ell_l+r_l+4)+\gamma,
```
γ = limsup_L log_b|W(L)|/L.

*Proof.* Write the window l+1 = (E_l, E_{l+1}]. Then z = b^{−E_l}(I_l + Φ_l + τ_l) with τ_l = Σ_{l′>l} b^{E_l−E_{l′}}(N_{l′} + δ_{l′}) ≥ 0, so the digits of z in window l+1 are the digits of Φ_l + b^{n−E_l}τ_l-perturbations. For a position n in window l+1 at distance > ℓ_{l+1} + r_l + 2 from E_{l+1}, the perturbation from packet l+1 is < b^{−(r_l+2)}, and the perturbation from packets l′ ≥ l+2 is a geometric sum < 2b^{−(r_l+4)} because their footprints lie in their own windows (hypothesis). A perturbation of size < b^{−m} changes digit j only if the digits j+1..m of Φ_l are all b−1 (carry), and runs have length ≤ r_l; hence all positions of the window except its last ℓ_{l+1} + r_l + 4 carry exactly the digits of Φ_l. Windows (of length L) lying inside the non-free part are windows of the orbit of Φ_l, hence in W(L); the others number ≤ Σ(ℓ_l + r_l + 4 + 2L) up to N. Splitting the empirical distribution as (1−λ_N)P_good + λ_N P_bad with P_good supported on W(L): H_L(N) ≤ log|W(L)| + λ_N L log b + h(λ_N), where λ_N ≤ N⁻¹Σ(ℓ_l + r_l + 4 + 2L) and L·#{l : E_l ≤ N}/N → 0 because L_l → ∞. Divide by L log b, let N → ∞ and then L → ∞. ∎

This recovers the mechanism behind Phase 40 Thm 3.1 on the stage ends E_l = 2·3^l of T₁+2T₂: there ℓ_l ≈ 3^l (the packet 3^{−l}(2^{3^l} + 1)·2^{…} occupies 3/4 of its window), Σℓ_l/N → 3/4, γ = 0, and the bound is Dim ≤ 3/4, which Thm 2.2 shows is exact.

**Corollary 4.3 (sufficient conditions; Paper proof).** Under L_l → ∞ and disjoint footprints, Dim_FS(z) ≤ limsup N⁻¹Σℓ_l + (limsup N⁻¹Σr_l) + γ in each of the following cases.
1. *Exact telescoping* (Φ_l = 0): 𝒫 = {0}, r_l = 0, γ = 0.
2. *Joint primary-residue cancellation.* By primary invariance Φ_l = 0 iff den′(z_{E_l}) = 1, i.e. *every* prime of the coprime part cancels at E_l; for a sum of rays at different primes p₁, p₂ this holds exactly when each ray is simultaneously in a reset phase (Theorem 4.4).
3. *Any finite label alphabet.* If the defects δ_l take values in a finite set Δ with den′ coprime to b, Theorem 4.1 gives Φ_l ∈ 𝒫 finite and W_𝒫(L) has at most Σ_φ per(φ) words for all L, so γ = 0. The *entropy of the label sequence is irrelevant*: windows inside a gap only see the single phase of that gap.
4. *Polynomial window complexity.* If |W(L)| = 2^{o(L)} then γ = 0, even with den′ → ∞. Example (finite certificate): Φ_l = 1/(2^{2l+3} − 1) has defect denominators of bit-lengths 5, 12, 16, 20, 24, 28, 32, 36 (l = 1..8), yet the union of its orbit windows has ≤ L(L+1)/2 + L + 2 words for L ≤ 8 (observed 2, 3, 5, 8, 11, 15, 19, 24 for the family {1/(2^s − 1)}, s ≤ 23).

*Not sufficient (Open for general families):* *slowly growing finite grids* Φ_l ∈ D_l⁻¹ℤ/ℤ with D_l → ∞: once D_l ≥ 2^L the grid contains near-uniform windows, so γ can equal 1 (Prop 4.5(c)); the bound needs the arithmetic structure of the orbits, not merely the size of the grid. A classification of phase families with γ = 0 beyond finite sets and Mersenne-type families is **Open**.

**Theorem 4.4 (two-prime joint reset; base 14).** Let F^{(p)} be T₁ + 2T₂ built on the ray at p, b = 14, and F = F^{(3)} + F^{(5)}. Then the exact single-prime dimensions are (1/2, 3/4) for p = 3 (resonant cell {2}) and (1/4, 5/8) for p = 5 (resonant cells {2,3,4}, the cell computation of §A with 14 ≡ −1 mod 3 and mod 5), and there is c > 0 with Dim_FS(F) ≤ 1 − c.

*Proof.* The digits of F^{(3)} vanish on (2·3^k, 3^{k+1}] and those of F^{(5)} on (2·5^m, 5^{m+1}] (LTE: v₃(14^{3^j}+1) = j+1, v₅(14^{5^j}+1) = j+1), so the digits of F vanish on every intersection J_{k,m} = (max(2·3^k, 2·5^m), min(3^{k+1}, 5^{m+1})] minus O(1) positions. Put s = ln N and consider the line s ↦ (s/ln 3, s/ln 5) mod 1 on 𝕋²; since ln 3/ln 5 is irrational it is a minimal flow (Kronecker), so every open box is entered with bounded return gaps in s. Take the open box on which both fractional parts lie strictly inside the resonant windows: every visit contributes an interval of positions of length ≥ c′N around N = e^s, so the cumulative density of zero digits has liminf c > 0 and the remaining positions carry at most L bits per window, giving Dim_FS(F) ≤ 1 − c. ∎

*Finite certificate (§E).* The first jointly resonant stretch is [486, 625): the exact base-14 digits 490..616 of F are all 0 while 418 of the digits in positions 1..485 are nonzero. The joint-zero-position density over 363 cutoffs N ∈ [10⁶, 10⁵⁹] has minimum 1916170/28925517 ≈ 0.066 and maximum ≈ 0.444 — *a finite measurement*, not a bound on the liminf: an effective c is **Open**.

**Proposition 4.5 (countermodels; Paper proof + Finite certificate).**
(a) *Zero-footprint packets with dim_FS = 1.* Let z = (2/3)(T₁ − ½) = Σ_{i≥1} 3^{−(i+1)}2^{−(3^i − 1)}, E_i = 3^i − 1. Then N_i = 0 for all i (footprint 0, Σℓ = 0), Φ_i = (unit)/3^{i+1}, and dim_FS(z) = Dim_FS(z) = 1. So the vanishing of all integer packets does not compress: *coprime-denominator amplification of the phase alone destroys the compression*.
(b) *Full-period uniformity.* For a/3^k with 3 ∤ a, 2 is a primitive root mod 3^k so the orbit of a/3^k under doubling is the set of all units/3^k (period φ(3^k) = 2·3^{k−1}). The number of units in an interval of length 3^k/2^L deviates from (2/3)3^k/2^L by at most 4/3, hence every L-window count over a full period is within 4/3 of (2/3)3^k/2^L and the window distribution is within total variation 2^L/3^k of uniform. (Finite certificate: all counts within 2 for k ≤ 8, L ≤ 6, worst deviation 39/32; the three gaps i = 4, 5, 6 of z have 4-window counts 10–11, 30–31, 90–92 against 81/8, 243/8, 729/8, and their windows agree with the orbit windows of Φ_i on all positions except the last 24.)
(c) *Lower bound from full-period gaps.* If a set of stages with density δ_N in [1,N] have gap length ≥ 3^{k_l}-period and k_l → ∞ with 3∤a_l, then by (b) and concavity of entropy (H(Σλ_cP_c) ≥ Σλ_cH(P_c)) dim_FS(z) ≥ liminf δ_N. In (a) the gaps tile every position, so dim_FS = 1; this is an elementary proof that T₁ has dimension 1 on the stages E_i, consistent with GF-177. Consequently *sparse innovations* are harmless only if finitely many occur (then Φ_l is eventually in a finite set and Theorem 4.2 applies); infinitely many persistent innovations with prime-power primitive-root denominators produce full-entropy gaps.
(d) *Description information versus finite-state dimension.* In (a) the cumulative label information is Σ_{i≤l}log₂3^{i+1} = O(log²N) bits up to position N (l ≈ log₃N), yet dim_FS(z) = 1: finite-state dimension is governed by window complexity of the phase orbits, not by the information needed to *describe* them.
(e) *Alternating dirty packets.* If exact telescoping holds only for pairs of consecutive packets (odd packets dirty) with E_l = θ^l, the dirty positions up to E_{l*} have density (θ^{l*} − 1)/((θ+1)θ^{l*}) for even l* and θ/(θ+1) − O(θ^{−l*}) for odd l*: the cumulative charge oscillates between 1/(θ+1) and θ/(θ+1) (θ = 3: 1/4 and 3/4), which is why the liminf and limsup of the reduction bound differ. (Finite certificate: θ = 2, 3, 5 at l* = 20, 21.)

## 5. Track J3: natural resets across the roster and the binomial √2 reset

**Scan (finite certificates, §F).** For each series the table gives the length E_max, the number of prefixes with den′(z_E) = 1, and the min/max of bitlen(den′(z_E))/E over the last prefixes.

| series (base) | E_max | prefixes with den′ = 1 | min bits/E | max bits/E |
|---|---|---|---|---|
| ln 2 = Σ 1/(n2ⁿ) (2) | 160 | 2 | 99/74 | 99/70 |
| ln 3 = 2 artanh ½ (2) | 160 | 2 | 99/74 | 99/70 |
| arctan ½ (2) | 160 | 2 | 4/3 | 99/70 |
| Li₃(½) (2) | 160 | 2 | 585/148 | 21/5 |
| e = Σ 1/n! (2) | 90 | 2 | 308/81 | 366/89 |
| π, BBP (16) | 100 | 0 | 262/31 | 841/96 |
| √2 = ΣC(2n,n)/8ⁿ (2) | 180 | 180 | 1/180 | 1/150 |
| 2/√3 = ΣC(2n,n)/16ⁿ (2) | 240 | 240 | 1/240 | 1/210 |
| 2/√5 = Σ(−1)ⁿC(2n,n)/16ⁿ (2) | 240 | 240 | 1/240 | 1/210 |
| ∛2 = Σ (1/3)ₙ/n!·2⁻ⁿ (6) | 101 | 101 | 1/101 | 1/81 |

(The "bits" of the exact resets are the single bit of the constant 1.)

**Theorem 5.1 (natural exact resets for five roster constants; Paper proof).** In each case every prefix has den′ = 1, hence Φ ≡ 0:
* **BC-01 √2** = Σ C(2n,n)/8ⁿ, packets C(2n,n) at position 3n in base 2 (integers).
* **BC-02 √3** = (3/2)·Σ C(2n,n)/16ⁿ, **BC-03 √5** = (5/2)·Σ (−1)ⁿ C(2n,n)/16ⁿ, **BC-04 φ** = (1 + √5)/2 (rational affine image of BC-03): packets at position 4n in base 2. (Σ C(2n,n)xⁿ = (1−4x)^{−1/2}: x = 1/16 gives 2/√3, x = −1/16 gives 2/√5; Wall's theorem, External input, transfers any normality statement along rational affine maps.)
* **BC-05 ∛2** = (1 − ½)^{−1/3} = Σ (1/3)ₙ/n!·2^{−n} = Σ ∏_{k≤n}(3k−2)/n!·6^{−n} in base 6, packets at E_n = n + v₃(n!).

*Proof.* For √2, √3, √5 the coefficients are integers at integer positions. For ∛2: (1/3)ₙ/n! is p-integral at every prime p ≠ 3 (1/3 ∈ ℤ_p, binomial coefficient of a p-adic integer) and has v₃ = −n − v₃(n!), so the term n·6^{−E_n} has integer coefficient at E_n = n + v₃(n!) (the 2-part is covered by E_n ≥ n); E_n is strictly increasing. Finite certificate: the first 69 packets are verified integers. ∎

The benchmark statuses in `docs/benchmarks/classical-constants.toml` are **not** changed (resets are not normality results).

**Theorem 5.2 (footprint overflow of the binomial reset; Paper proof).** Let c_n = C(2n,n), M₀ = 1, M_n = 8M_{n−1} + c_n (so S_n = M_n/8ⁿ).
(a) *Exactness.* v₂(c_n) = s₂(n) (Kummer) and v₂(8M_{n−1}) = 3 + s₂(n−1) ≥ s₂(n) + 2, so v₂(M_n) = s₂(n) by induction; M_n is an integer, Φ_n = 0 and the label count is 1 (finite certificate n ≤ 700).
(b) *Footprint.* The packet c_n at E_n = 3n occupies the bit positions [h_n, e_n], e_n = 3n − s₂(n) (last set bit; e_{n+1} − e_n = 2 + v₂(n+1)), h_n = 3n − bitlen(c_n) + 1 = n + ½log₂n + O(1), using 4ⁿ/(2√n) ≤ c_n ≤ 4ⁿ/√(3n) (checked for n ≤ 700). Both h_n and e_n are strictly increasing, and h_{n+1} ≤ e_n for n ≥ 3.
(c) *Concurrency.* The number κ(j) of footprints containing the binary position j is #{n : h_n ≤ j ≤ e_n} = 2j/3 + O(log j). Finite certificate: κ(j) = 36, 75, 114, 155, 194, 293, 393 at j = 60, 120, 180, 240, 300, 450, 600 (2j/3 = 40, 80, 120, 160, 200, 300, 400).
(d) *Grouping obstruction.* For a consecutive group (a, b′] with packet N = Σ_{n=a+1}^{b′} c_n 8^{b′−n} (window length L = 3(b′−a)) one has N ≥ c_{a+1}·8^{b′−a−1}, so ℓ = bitlen(N) ≥ 3b′ − a − ½log₂a − O(1) > 3(b′ − a) = L. Every consecutive grouping therefore violates the disjoint-footprint hypothesis of Theorem 4.2. Finite certificate for n_l = 3^l: (l, bitlen N_l, footprint, overlap with previous) = (1, 8, [2,9], 0), (2, 22, [6,27], 4), (3, 70, [12,81], 16), (4, 213, [31,243], 51), (5, 644, [86,729], 158).
(e) *Efficiency.* 0 < √2 − S_n < 2^{−t_n} with n ≤ t_n ≤ n + 8 (exact inequalities for n = 10, 20, …, 200; t_n = 12, 53, 104, 154, 204 at n = 10, 50, 100, 150, 200), while M_n has 3n bits: efficiency t_n/(3n) → 1/3. So the packet series carries ≈ 3 bits per correct digit: two thirds of every packet is redundant.

**What blocks Dim_FS(√2) < 1 by this route.** (i) *Not the phase:* Φ_n = 0 for every n, with a single label. (ii) *The packets:* by (c)–(d) the support density of the integer packets is asymptotically 1 and concurrency grows like 2j/3, so the footprint sum in Theorem 4.2 exceeds N for every consecutive grouping; the bound is vacuous. (iii) The same obstruction holds for the other binomial series of Theorem 5.1 (D = 1 trivially, footprints bitlen(c_n) ≈ 2n at position 3n or 4n), and for the integer-coefficient Lambert and partition series below. A proof of Dim_FS(√2) < 1 from resets would need *non-consecutive* packet structures or another series; the status of Dim_FS(√2) < 1 is **Open**. Finite measurement only (not evidence of normality): the first 8000 binary digits of √2 realise all 2^L words for L ≤ 6 with counts in [3990, 4009] (L = 1), [102, 148] (L = 6).

**Scan negatives (Paper proof for the pole statements, Finite certificate for the numbers).**
1. *Logarithmic type* (ln 2, ln 3, arctan ½, Li₃(½), BBP π): for K ≥ 5 and q the largest prime in (K, 2K] the block Σ_{K<n≤2K} c_n b^{−n} has a pole of exact order r at q (r = 1 for 1/n, 3 for 1/n³, 1 for arctan, simple pole for the BBP block with a prime q ≡ 1 mod 4 in the block range), because q occurs in a single term and 3q > 2K. Checked on 23 exact blocks. Hence no block of consecutive terms is a reset (Phase 40 Thm 4.1–4.3), and the coprime information of the prefixes grows linearly: bits/E ≥ 99/74 for the logarithms, ≥ 585/148 for Li₃, ≥ 262/31 per base-16 position for BBP π.
2. *Factorial recurrences* (e): bitlen(den′) ≥ (308/81)E at E ≈ 90, since the odd part of n! has ≈ n log₂(n/e) bits.
3. *Integer-coefficient lacunary/Lambert/Euler–theta series* (Σ d(n)/2ⁿ, Σ p(n)/2ⁿ): every prefix has den′ = 1 trivially, but footprints exceed the unit budget: the mean of bitlen(d(n)) over n ≤ 20000 is 14869/4000 ≈ 3.7 bits per position and the mean of bitlen(p(n)) over n ≤ 1500 is 42079/500 ≈ 84 bits per position, so Σℓ_l/N ≫ 1. (Squarefree-supported series Σ μ²(n)/2ⁿ have digits equal to the 0/1 coefficient sequence itself: there is nothing to reset, the question is the arithmetic sequence.)
4. *Cahen-type* (Sylvester s_{k+1} = s_k² − s_k + 1, C = Σ(−1)^k/(s_k − 1)): the odd part of den(z_K) has 3·bitlen = bitlen(s_K − 1) + O(1) for 5 ≤ K ≤ 10 (231 bits against 693 at K = 10): an unbounded coprime phase of about one third of the next-term position, no exact reset (finite measurement; no dimension claim).
5. *Vacca–Addison type* series Σ ⌊log₂k⌋/k carry no geometric weights b^{−n}, so the packet framework does not apply: **outside scope**, no finding.

## 6. Tracks J5–J6: reorganising GF-232's positive dyadic groups

**Setting.** A *dyadic partition* is a partition of ℕ_{≥1} into finite groups G with S_G = Σ_{n∈G} 1/(n2ⁿ) ∈ ℤ[1/2]. For N ≥ 1 let C_N be the closed groups (max G ≤ N) and A_N = S_N − Σ_{G∈C_N} S_G the unfinished aggregate.

**Theorem 6.1 (conservation; Paper proof, External input Chebyshev).** For every dyadic partition and every N: A_N ≡ S_N (mod ℤ[1/2]), hence den_odd(A_N) = den_odd(S_N) and v_p(A_N) = v_p(S_N) for odd p; for every odd prime p ∈ (N/2, N] one has v_p(A_N) = −1 (only n = p contributes a pole). So log₂ den_odd(A_N) ≥ Σ_{odd p ∈ (N/2,N]} log₂ p ≥ N/2 for N large (Chebyshev-type bound, asymptotically ≈ 0.72N by the prime number theorem; finite certificate: bitlen of ∏ odd p ∈ (N/2,N] is 23, 40, 85, 174, 368, 717 for N = 32, 64, 128, 256, 512, 1024, all ≥ N/2). No regrouping of closed groups can lower the unfinished odd-denominator information; and every group containing a prime p must contain an index m ≠ p with p | m, m ≥ 2p, so *every prime in (N/2, N] lies in a group that is still open at N*.

**Theorem 6.2 (GF-232-type groups; Paper proof by construction, Finite certificate).** Re-implementing the stage construction independently (stage X = 1, 2, 4, …, 128; processing odd primes in decreasing order and exponents e = e_max..1; offered helpers q·k·2^t and 2·q·k·2^t, k odd < p, placed in (X², 4X²]; subset sums of the p−1 offered units fill ℤ/p by Cauchy–Davenport) gives pairwise disjoint groups covering {1..128}, each with dyadic S_G, every prime of (X/2, X] in the stage-X group, and the data (stage X, #G, min G, max G, e, h):
(1,1,1,1,1,1), (2,1,2,2,3,3), (4,3,3,48,52,5), (8,8,5,160,165,7), (16,15,9,768,776,12), (32,38,17,3968,3975,21), (64,72,33,15616,15624,38), (128,150,65,65408,65415,71),
where e is the last and h the first set bit of S_G. Consequences:
(a) *Open groups.* The group G_X stays open from its first index > X/2 to its helper range > X²: the number of open groups at index N is ≥ ½log₂N − 1 (observed 1, 2, 3, 4, 5, 5, 5, 5 at N = 3, 5, 9, 17, 33, 65, 100, 128).
(b) *Footprints.* h_X = min G_X + log₂(min G_X) + O(1) ≈ X/2 + O(log X) and e_X ≈ max G_X + v₂(max G_X) ∈ (X², 4X² + O(log X)]; consecutive footprints [h_X, e_X] overlap from stage 8 on, and the overflow ratio (Σ_{Y ≤ X}(e_Y − h_Y + 1))/e_X is 19/15, 487/388, 31/25, 5129/3906, 85861/65415 for X = 8, …, 128: more integer bits than binary positions, so Σℓ/N > 1.

**Answer to J5–J6.** Reorganising the positive dyadic groups does **not** reduce the unfinished odd-denominator information: Theorem 6.1 shows it is a regrouping invariant of size ≥ N/2 bits at index time N, and the construction's helpers (indices up to 4X²) make the footprints of the stage packets overlap (Thm 6.2), so the disjoint-footprint hypothesis of Theorem 4.2 fails for every packet structure obtained by merging or splitting GF-232 stages; the reduction bound is vacuous. This is an exact information-theoretic obstruction *for the packet-reset method with position-ordered packets*; it does not show Dim_FS(ln 2) = 1. Whether some non-consecutive dyadic partition with Σℓ_G ≤ (1 − η)N exists is **Open**. (The helper range (X², 4X²] is forced by the Cauchy–Davenport guarantee of p−1 units; whether subset sums of logarithmically many helpers 1/(kp·2^{kp}) suffice for every p is also Open and is where a shorter design would have to start.)

## 7. Open problems and registry suggestions

**Open.**
1. Exact joint dimension of cyclotomic tuples with φ(o) > 1 and ρ* > 1, e.g. (T₁, T₂, T₃) at (b, p) = (2, 5): 1 ≤ dim_J ≤ ρ* = 2.
2. The joint equidistribution of windows on H_u (and the gap lemma beyond rational weights).
3. An effective constant c in Theorem 4.4 and, more generally, a formula for the liminf/limsup of the joint resonance density of several primes.
4. Which phase families have γ = 0 beyond finite sets and Mersenne-type families (window-complexity classification of orbits of a/q under doubling).
5. Dim_FS(√2) < 1 (and Dim_FS(ln 2) < 1): no result here; the obstruction is the footprint overflow of Theorem 5.2 and Theorem 6.2.
6. Non-consecutive packet structures with Σℓ < N; logarithmically short helper sets for GF-232.

**Registry suggestions (not applied by this task).** Update the scope sentences of GF-233/GF-234 (exact dims of T₁+2T₂ are (1/2, 3/4) by GF-177 + Thm 2.1); candidate new entries: Thm 3.2 (joint dimension of (T₁, T₂)), Thm 4.2 (reduction bound), Thm 5.2 (binomial footprint overflow), Thm 6.1 (conservation). No benchmark status changes (`BC-01`…`BC-50` untouched).

## 8. Reproduction

```
python -B scripts/phase41_joint_cell_packets_sonnet.py
```

Output ends with `SUMMARY: 58530 [exact] checks passed; zero floats; exit 0`. Sections: 0 AST audit (script-local; the transitive standard-library closure, e.g. the float fallbacks inside `fractions.py`, is not audited); A exact (dim_FS, Dim_FS) of the four resets and the GF-177 registry triple; B joint cell law (40000 certified digits, support counts, annihilator lattices); C ranks and lattices of tuples; D defect calculus (primary invariance, window complexity, prime-power uniformity, amplification model, dirty-packet charge); E two-prime base-14 reset; F scan and pole-order barriers (23 blocks, Lambert, partition, Cahen); G binomial √2 (v₂(M_n), footprints, concurrency, error exponents, grouping); H independent GF-232-type construction, conservation, footprints.
