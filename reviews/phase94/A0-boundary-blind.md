# Phase 94 A0: blind study of the Fourier-decay boundary for the base-range law

**Base commit:** `a871c08d0b1db12933536debbfd81c385c69e1a4` (Phase 93 receipt).

**Blind status:** this is a problem-only derivation. The mathematics read was `notes/phase93/Frontier/README.md` and `notes/phase93/Resonance/README.md`, for definitions, the Lebesgue law and the lemmas cited in §3. No other directory, no web source and no child agent was used.

**Evidence:** `Paper proof`, with small finite sanity checks (§8). Nothing here is kernel-verified. Cross-model review is not independent human peer review.

## 0. Verdict

Notation: e(u) = exp(2πiu), μ̂(h) = ∫e(−hx) dμ, T(H) = sup over |h| ≥ H of |μ̂(h)|. Logarithms are natural. R is any of the four Phase 93 ranges B, B\*, S, S\* (S the star range, the star superscript persistence). All satisfy B\* ≤ R ≤ S. I(ε) is the Bernoulli entropy minimum.

1. **Yes, a singular counterexample exists.** For each ε ∈ (0,1) and each c < √(I(ε)/ε) there is a singular μ with T(H) = O(exp(−c√(log H))), μ-a.e. x absolutely normal, and liminf N⁻¹ log R_x(N,ε) < I(ε) for all four ranges.
2. **Rate zero is possible.** For every ψ(H) → 0 there is a singular absolutely normal μ with T(H) = O(exp(−ψ(H)√(log H))) and liminf N⁻¹ log R_x(N,ε) = 0 for **every** ε ∈ (0,1).
3. **The gauge √(log H) is sharp.** If T(H) = O(exp(−ω(H)√(log H))) with ω → ∞, the full Lebesgue law lim N⁻¹ log R_x = I(ε) holds μ-a.e. In particular it holds for every measure with polynomial Fourier decay.
4. **At the critical gauge** T(H) = O(exp(−c√(log H))) the lower rate is bounded below by a positive number, so rate zero is impossible. Let λ₋(c,ε) be the best guaranteed lower rate: the infimum, over all such μ, of the μ-essential infimum of liminf N⁻¹ log R_x(N,ε). It is the same for the four ranges in the bounds below. It satisfies λ₋ ≤ min(c²ε, I(ε)), λ₋/c² → ε as c ↓ 0, and λ₋ → I(ε) as c → ∞.
5. **Upper and lower rates separate** on the constructed measures: limsup ≥ I(ε) while liminf < I(ε) (or = 0).

Item 3 would also settle, subject to review, the item that the Resonance note (§5.2, Proposition 5.4(2)) lists as `Open`: the lower bound for polynomial-decay measures.

## 1. One inequality

Fix ε ∈ (0,1) and κ′ ∈ [0,ε). Put ν := (ε − κ′)/2, t := ⌈κ′N⌉ and n := N − t.

**Grid test functions.** Take η := (ε − κ′)/8 and an integer g ≥ 8/(ε − κ′). For a grid arc G (endpoints in g⁻¹ℤ, length at most 1 − ε + 2/g) let h_G be the trapezoid equal to 1 on G, falling linearly to 0 over width η on each side. Its integral is |G| + η. Convolving with a Fejér kernel of large degree K gives a trigonometric polynomial f_G with 0 ≤ f_G ≤ 1, f_G ≥ 1_G − η, mean p := |G| + η, and coefficients |f̂_G(k)| ≤ 1/(π|k|). Hence L := max over G of Σ_{k≠0} |f̂_G(k)| is finite and depends only on ε and κ′.

**Reduction.** Let N be large and D_N(x;b) > ε. By circular complementation (Frontier §1) some arc A of length ℓ < 1 − ε holds more than N(ℓ+ε) of the N samples. The samples with index in [t,N) therefore put more than N(ℓ+ε) − t points in A, and

```math
N(\ell+\epsilon)-t-n(\ell+\epsilon-\kappa')=N\kappa'-t(1-\ell-\epsilon+\kappa')\ge0
```

for large N (when κ′ = 0 both t and the right side vanish). Round A outward to a grid arc G and set y := b^t x. Then Σ_{j<n} f_G(b^j y) ≥ n(p + ε − κ′ − 2η − 2/g), so

```math
Z_G(y):=\sum_{j<n}\big(f_G(b^jy)-p\big)\ge\nu n .
```

**Lemma 1.1 (lacunary moments).** If integers n_j satisfy n_{j+1} ≥ 3n_j, r_j are real and S = Σ_{j} r_j cos(2πn_j y + φ_j), then ∫₀¹ S^{2m} dy ≤ (2emV)^m with V = Σ r_j².

*Proof.* Convexity gives exp(a cos θ) ≤ cosh a + sinh a · cos θ. Multiply over j and integrate. Every mixed term has frequency Σ ±n_j over a nonempty set, which is nonzero because the top term exceeds the sum of the others. Hence ∫exp(sS) ≤ Π cosh(sr_j) ≤ exp(s²V/2). Now S^{2m} ≤ (2m)! cosh(sS)/s^{2m}. Take s² = 2m/V and use (2m)! ≤ (2m)^{2m}. ∎

**Lemma 1.2.** For every b ≥ 2 and m ≥ 1, ∫₀¹ Z_G^{2m} ≤ (8eL²mn)^m.

*Proof.* Z_G is the sum over 1 ≤ h ≤ K and over the two parities of j of cosine sums with frequencies hb^j and amplitudes 2|f̂_G(h)|. Within one parity the ratio is b² ≥ 4, and at most n terms occur. Lemma 1.1 bounds each L^{2m} norm by 2|f̂_G(h)|√(2emn). Minkowski's inequality gives a total of at most 2L√(2emn). ∎

**Proposition 1.3.** Let μ be any Borel probability measure on the circle. With A := 8eL²/ν² and B := max(1, L/ν), for all large N, every b ≥ 2 and every integer m ≥ 1,

```math
\mu\{D_N(x;b)>\epsilon\}\le g^2\Big[\Big(\frac{Am}{n}\Big)^{m}+B^{2m}\,T(b^{t})\Big].
\tag{K}
```

*Proof.* Z_G(y)^{2m} is a trigonometric polynomial in y with coefficient ℓ¹ norm at most (nL)^{2m}. In the variable x all its nonzero frequencies are **multiples of b^t**. Hence

```math
\int Z_G(b^tx)^{2m}\,d\mu(x)\le\int_0^1 Z_G(y)^{2m}\,dy+(nL)^{2m}\,T(b^t).
```

Apply Lemma 1.2, Markov's inequality at (νn)^{2m}, and a union over the at most g² grid arcs. ∎

No independence, digit condition, resonance count or largeness of b is used.

## 2. The barrier at the critical gauge

**Theorem A.** Suppose T(H) ≤ C exp(−c√(log H)) for all H ≥ 1, with c > 0. Take 0 < κ′ < ε, let A, B be as in (K), put A\* := 8A/(1−κ′), and let λ > 0 satisfy

```math
\ell:=\log\frac1{A_*\lambda}\ge1,\qquad
\beta:=\frac{6\log B}{\ell},\qquad
c\sqrt{\kappa'/\lambda}>1+\beta .
```

Then for μ-a.e. x, for all large N, D_N(x;b) ≤ ε for every 2 ≤ b ≤ exp(λN). Consequently liminf N⁻¹ log B\*_x(N,ε) ≥ λ. Such λ exist for every c > 0.

*Proof.* For 2 ≤ b ≤ exp(λN) use (K) with m := ⌈3 log(bN)/ℓ⌉. For large N we have n ≥ (1−κ′)N/2 and m ≤ 4λN/ℓ, so Am/n ≤ A\*λ = e^{−ℓ} and

```math
\Big(\frac{Am}{n}\Big)^m\le e^{-\ell m}\le(bN)^{-3}.
```

Also B^{2m} ≤ B²(bN)^β, and T(b^t) ≤ C exp(−c√(κ′N log b)). Put ρ := c√(κ′/λ) > 1+β and u := log b ≤ λN. Then c√(κ′Nu) ≥ ρu. Choose τ ∈ (0,1) with (1−τ)ρ − β > 1 and split the exponent:

```math
B^{2m}T(b^t)\le CB^2N^{\beta}\exp\!\big(-\tau c\sqrt{\kappa'N\log2}\big)\,b^{-((1-\tau)\rho-\beta)} .
```

Both bounds are summable over b ≥ 2 and then over N. By Borel–Cantelli the claim follows. It holds at every large length, so persistence is automatic. Small λ makes ℓ large, β → 0 and ρ → ∞, so admissible λ exist. ∎

**Corollary (normality).** Each fixed b is eventually covered, for every rational ε. So μ-a.e. x is absolutely normal.

**Corollary (sharp constant, lower half).** Fix κ′ < ε and θ < 1 and take λ = θc²κ′. As c ↓ 0, β → 0 and ρ = θ^{−1/2}, so λ is admissible. Hence liminf_{c↓0} λ₋(c,ε)/c² ≥ ε.

**Why moments and not a Chernoff product.** A product Π(1 + s f(b^j x)) has Fourier ℓ¹ cost exp(const·sn), comparable with the rate it buys, and gives only λ₋ ≥ const(ε)·c². The moment of order m = o(n) costs B^{2m}, which is negligible against the rate, and gives the constant ε.

## 3. Above the critical gauge: the Lebesgue law

**Theorem B.** If T(H) ≤ C exp(−ω(H)√(log H)) with ω → ∞, then μ-a.e. x satisfies lim N⁻¹ log R_x(N,ε) = I(ε) for all ε ∈ (0,1) and all four ranges. The same holds up to an error δ if ω is a constant c ≥ c₀(ε,δ).

This covers T(H) ≤ exp(−(log H)^α) with α > 1/2 and every polynomial rate, hence the curved Cantor images that Resonance §5.2 quotes as having polynomial decay.

### 3.1 Lower half

Fix λ < I(ε). Theorem A (with c = 1) gives λ₀ > 0 such that all b ≤ exp(λ₀N) pass. For exp(λ₀N) < b ≤ exp(λN), choose κ′, g, η small and d := ε − κ′ − 2η − 2/g with (1−κ′)I(d) > λ. The reduction of §1 gives Σ_{j<n} f_G(b^j y) ≥ n(p+d), with p + d ≤ 1 − η. Let s := log[(p+d)(1−p)/(p(1−p−d))] and P(y) := Π_{j<n}(1 + (e^s − 1) f_G(b^j y)). For b > K one has ∫P = (1 + (e^s−1)p)^n, since Σh_j b^j = 0 with |h_j| ≤ K forces h = 0. All other frequencies of P(b^t x) are multiples of b^t, and ‖P̂‖_{ℓ¹} ≤ (1 + (e^s−1)(p+L))^n. Markov's inequality gives

```math
\mu\Big\{\sum_{j<n}f_G(b^jy)\ge n(p+d)\Big\}\le e^{-nI(d)}+e^{C_1n}\,T(b^t),
```

with C₁ depending only on the fixed parameters. Summed over b ≤ exp(λN) the first term is summable because (1−κ′)I(d) > λ. In the second, b^t ≥ exp(λ₀κ′N²), so T(b^t) ≤ C exp(−ω_N √(λ₀κ′) N) with ω_N → ∞, which beats exp((λ+C₁)N). Hence liminf ≥ I(ε) for B\*. For finite c it is enough that c√(λ₀κ′) > λ + C₁.

### 3.2 Upper half

This is the proof of Resonance Theorem 5.3 with two cutoffs changed. Fix λ > I(ε) and ε₁ > ε with I(ε₁) < λ. Take K, f, α_h, p̃, σ, η of Resonance §2.1 for ε₁. Test bases b in [H, 2H) with H = ⌈e^{λN}⌉ on the indices [N₀,N) only, where now **N₀ = ⌈κ″N⌉** and κ″ is small. Set **Λ = exp(ζN²)** with 0 < ζ < λκ″.

- Passing at tolerance ε at length N implies at most (N−N₀)(p+ε₁) late visits to [0,p). Lemmas 2.2(2) and 2.4 apply with length N − N₀.
- ‖α‖_{ℓ¹} ≤ (6K)^N, and T(Λ) ≤ exp(−ω(Λ)√ζ N), which is at most (6K)^{−2N} e^{−4λN} for large N. Single-base frequencies exceed b^{N₀}/2 ≥ Λ, so means equal the Lebesgue ones up to e^{−4λN}. Covariances of pairs with no frequency below Λ are equally small.
- If a two-base frequency is below Λ, then Λ ≤ H^{N₀−1} puts it in the range of Theorem 3.1 with 2K in place of K. So each b has at most C\*_{2K}N² exceptional partners.
- Chebyshev and Borel–Cantelli finish as in Theorem 4.1.

For finite large c, ζ = (const/c)² is small, so κ″ may be chosen small. ∎

## 4. The construction: many bases per stage

Stages k ≥ 3. Two parameter choices:

| Choice | p_k | κ_k | λ_k |
| --- | --- | --- | --- |
| (F), fixed rate for one ε₀ | p < (1−ε₀)/2 | κ ∈ (ε₀+p, 1) | λ > 0 |
| (Z), rate zero for all ε | 1/(2k) | 1 − 1/k | 1/k |

Let c_k := √(λ_k/κ_k) and Λ := max(1, sup λ_k). Lengths N_k are chosen inductively, each very large. Put M := ⌈e^{λ_kN_k}⌉, m := ⌈κ_kN_k⌉ ≤ N_k − 1 and H₀ := N_k⁶ (subscripts k are dropped inside a stage).

### 4.1 A bump with exact support

Let w_j := 3p/(π²j²), so Σw_j = p/2, and let φ be the density of p/2 + Σ w_jU_j with U_j independent uniform on [−1/2, 1/2]. It is smooth, nonnegative, of integral one, supported in [p/4, 3p/4], and |φ̂(h)| is the product of |sin(πhw_j)/(πhw_j)|. With γ := √(3p/(πe)), each factor with j ≤ γ√|h| is at most 1/e. So

```math
|\hat\varphi(h)|\le\exp\big(1-\gamma\sqrt{|h|}\big),\qquad L_\varphi:=\sum_{h}|\hat\varphi(h)|<\infty .
```

### 4.2 The stage block

For an integer β ∈ [M, 2M) let g_β(x) := Π_{i=1}^{m} φ(β^i x), and let G := M^{−1}Σ_β g_β. **The index i = 0 is omitted**, as its frequencies would be shared by all bases.

**Lemma 4.1.** For large N, Ĝ = δ₀ + P + E where ‖E‖_{ℓ¹} ≤ r ≤ exp(−N^{5/2}), sup|P| ≤ Q/M with Q := 10mH₀², and P lives on M/2 ≤ |ξ| ≤ U := 2H₀(2M)^m.

*Proof.* We have ĝ_β(ξ) = Σ Π φ̂(h_i) over h ∈ ℤ^m with Σh_iβ^i = ξ. Split off the part E_β with some |h_i| > H₀. Its total ℓ¹ norm is at most mL_φ^{m−1} Σ_{|h|>H₀}|φ̂(h)|, which is below exp(−N^{5/2}). In the remaining part S_β the digits are bounded by H₀ < β/4, so representations are unique, |S_β| ≤ 1 and S_β(0) = 1. If ξ ≠ 0 has top digit a at position j, then |ξ − aβ^j| ≤ 2H₀β^{j−1}. So β^{j}/2 ≤ |ξ| ≤ 2H₀β^m, which gives the support claim.

Count the β with S_β(ξ) ≠ 0. There are at most 2mH₀ choices of (j,a). For each, ξ/a is positive. Writing ξ/a = z^j with z > 0, |β^j − z^j| ≥ |β−z|β^{j−1}, so |β−z| ≤ 2H₀. That leaves at most 4H₀+1 integers. Hence at most 10mH₀² = Q bases see ξ. Average over β. ∎

So a frequency is seen by polynomially many of the e^{λN} bases.

### 4.3 The product measure

Let F₂ := 1 and F_k := F_{k−1}G_k, all smooth and nonnegative. Put A_k := ‖F̂_k‖_{ℓ¹} and ρ_k(R) := Σ_{|ζ|≥R} |F̂_k(ζ)|, which decays faster than any power. Given F_{k−1}, choose N_k so large that:

1. Lemma 4.1 applies, M > 4H₀+1, and λ_k ≥ N_k^{−1/24}.
2. QA_{k−1}/M + 2r ≤ min(4^{−k}, exp(−λ_kN_k(1−1/k))).
3. |F̂_{k−1}(ζ)| ≤ 1/M for |ζ| ≥ M/4, and ρ_{k−1}(M/4) ≤ 1/(QM).
4. ρ_{k−1}(U) ≤ exp(−3ΛN²). This uses U ≥ e^{κ_kλ_kN²} and rapid decay of F̂_{k−1}.
5. |F̂_{k−1}(ξ)| ≤ 1/|ξ| for |ξ| ≥ 2U, and ‖F_k″‖_∞ ≤ exp(3ΛN²). The second holds because ‖g_β″‖_∞ ≤ m²(2M)^{2m}Φ^m, where Φ bounds 1, φ, |φ′|, |φ″|.
6. log A_{k−1} ≤ N_k^{1/6}.

Since F̂_k = F̂_{k−1} ∗ (δ₀+P+E), condition 2 gives sup|F̂_k − F̂_{k−1}| ≤ 4^{−k}. So F_k dx converges weakly to a measure ν₀ of mass in [2/3, 4/3]. Let μ := ν₀/ν₀(𝕋).

**Low frequencies.** For |ξ| < M_k/4, every f in the support of P has |ξ−f| ≥ M_k/4. By condition 3, |F̂_k−F̂_{k−1}|(ξ) ≤ 2/M_k². Hence for |ξ| < M_{k+1}/4,

```math
|\hat\nu_0(\xi)-\hat F_k(\xi)|\le 4/M_{k+1}^2 .
\tag{S}
```

**Stage band, M_k/4 ≤ |ξ| < 2U_k.** Here |F̂_k(ξ)| ≤ |F̂_{k−1}(ξ)| + A_{k−1}Q/M + 2r. With (S), |ν̂₀(ξ)| ≤ 6 exp(−λ_kN_k(1−1/k)) for ξ ≠ 0. Since log(2U_k) ≤ κ_kλ_kN_k²(1+1/k), this is at most

```math
6\exp\Big(-a_k\,c_k\sqrt{\log|\xi|}\Big),\qquad a_k:=\frac{k-1}{k+1}\to1 .
```

**Beyond the band, 2U_k ≤ |ξ| < M_{k+1}/4.** If |ξ| ≤ exp(3ΛN_k²), conditions 4 and 5 give |F̂_k(ξ)| ≤ 1/|ξ| + (Q/M)ρ_{k−1}(U) + 2r ≤ 3/|ξ|. If |ξ| is larger, the C² bound gives |F̂_k(ξ)| ≤ 1/|ξ|. So |ν̂₀(ξ)| ≤ 4/|ξ|.

**Conclusion on decay.** For M_k/4 ≤ |ξ| < M_{k+1}/4,

```math
|\hat\mu(\xi)|\le C\exp\big(-a_kc_k\sqrt{\log|\xi|}\big).
```

- (F): for every c < √(λ/κ), T(H) = O(exp(−c√(log H))).
- (Z): given ψ → 0, we may assume ψ(H)√(log H) is nondecreasing (enlarge ψ). Also require sup over H ≥ M_k/4 of ψ(H) ≤ c_k/2. Then T(H) = O(exp(−ψ(H)√(log H))).
- In both cases condition 1 gives the global bound |μ̂(ξ)| ≤ C′ exp(−(log|ξ|)^{0.47}), since log|ξ| ≥ N_k^{23/24}/2 and c_k ≥ N_k^{−1/48}.

### 4.4 Bad bases, normality, singularity

**Every** x in the support of μ lies in the closed support of each G_k. So for each k some β ∈ [M_k, 2M_k) has {β^i x} ∈ [p_k/4, 3p_k/4] for all 1 ≤ i ≤ m_k. At length N_k the interval [0,p_k) then has excess at least κ_k − p_k. Hence

```math
D^*_{N_k}(x;\beta)\ge\kappa_k-p_k,\qquad S_x(N_k,\epsilon)<2M_k\quad\text{whenever }\epsilon<\kappa_k-p_k .
```

- (F): liminf N⁻¹ log R_x(N,ε₀) ≤ λ for all four ranges.
- (Z): κ_k − p_k = 1 − 3/(2k) → 1, so liminf N⁻¹ log R_x(N,ε) = 0 for every ε.

**Normality.** In (F) use Theorem A. In both cases (K) with m = 2 and the global bound makes Σ_N μ{D_N(x;b) > ε} finite for each b.

**Singularity.** Take λ < I(ε₀) in (F). Every point of supp μ has liminf N⁻¹ log R_x(N,ε₀) < I(ε₀), while Lebesgue-a.e. x has lim = I(ε₀) (Phase 93). So μ is singular. The same argument applies to (Z), where the liminf is 0. ∎

For item 1 of §0: given c < √(I(ε₀)/ε₀), choose p and κ − ε₀ − p small and λ < I(ε₀) with c < √(λ/κ). The same choice with λ = (1+o(1))c²κ shows λ₋(c,ε) ≤ c²ε for every c. With the lower corollary of §2 this gives λ₋/c² → ε.

## 5. Upper and lower rates on the same measure

**Theorem D.** For both constructions, μ-a.e. x has limsup N⁻¹ log R_x(N,ε) ≥ I(ε) for every ε and all four ranges.

*Proof.* Fix ε and λ′ < I(ε). Let N\* := ⌈N_{k+1}^{1/3}⌉. It suffices to show that almost surely, for large k, every M ≥ N\* and every b ≤ exp(λ′N\*) has D_M(x;b) ≤ ε. Finitely many small bases b ≤ K are covered by normality.

**Range 1: N\* ≤ M ≤ (N\*)^{5/4}, b > K.** Choose d < ε with I(d) > λ′ and use the Chernoff product of §3.1 with t = 0 and length M. Its frequencies are at most b^M ≤ exp(λ′N\*M). This is far below M_{k+1}/4, because log M_{k+1} ≥ N_{k+1}^{23/24}. By (S), integration against ν₀ equals integration against F_k dx up to ‖P̂‖_{ℓ¹}·4/M_{k+1}². Since ‖F_k‖_∞ ≤ A_k,

```math
\mu\{D_M(x;b)>\epsilon\}\le C\Big(A_k\,e^{-MI(d)}+e^{C_1M}M_{k+1}^{-2}\Big).
```

Condition 6 gives A_k ≤ exp(N_{k+1}^{1/6}) ≤ exp(√N\*). Summing over b, M and k converges.

**Range 2: M > (N\*)^{5/4}.** Use (K) with κ′ = ε/2 and m = ⌈3 log(bM)⌉. Then log b ≤ λ′M^{4/5}, so Am/n → 0 uniformly and (Am/n)^m ≤ (bM)^{−3}. Also B^{2m} ≤ B²(bM)^{6 log B}, while

```math
T(b^t)\le C'\exp\big(-(\kappa'M\log b)^{0.47}\big).
```

Here (M log b)^{0.47} dominates log b + log M, because (log b)^{0.53} = O(M^{0.424}). So the sum over b and M > (N\*)^{5/4} is O((N\*)^{−5/2}), summable in k. ∎

Hence liminf ≤ λ < I(ε₀) ≤ limsup in (F), and liminf = 0 < I(ε) ≤ limsup in (Z).

**`Open`:** whether limsup equals I(ε) for these measures. The missing lengths are those comparable with λ_kN_k and somewhat below. There the stage frequencies overlap the test frequencies, and the stage base itself is still larger than exp(I(ε)N).

## 6. Summary and barrier

| Decay T(H) | liminf rate (μ-a.e.) | limsup rate | Status |
| --- | --- | --- | --- |
| polynomial; exp(−(log H)^α), α > 1/2; exp(−ω√(log H)), ω → ∞ | forced to I(ε) | forced to I(ε) | Theorem B |
| exp(−c√(log H)), c ≥ c₀(ε,δ) | at least I(ε)−δ | at most I(ε)+δ | Theorem B |
| exp(−c√(log H)), any fixed c | at least λ₋(c,ε) > 0 | not determined | Theorem A |
| same, c < √(I(ε)/ε) | some μ: at most λ, with λ ≈ c²ε, below I(ε) | that μ: at least I(ε) | §§4–5 |
| exp(−ψ√(log H)), ψ → 0 arbitrary | some μ: 0 for all ε | that μ: at least I(ε) | §§4–5 |

**The structural barrier.** Two scales are tied together.

- *Saving.* Spreading the bad event over the bases up to e^{λN} divides a Fourier coefficient by at most about their number, e^{λN}.
- *Height.* A bad event at length N needs about κN > εN constrained orbit points. Their frequencies reach b^{κN} = e^{λκN²}.

Hence log H ≈ λκN² and coefficient ≈ e^{−λN} = exp(−√((λ/κ) log H)). Proposition 1.3 shows the converse: discarding t ≈ εN iterates loses almost none of the excess and pushes every remaining frequency to a multiple of b^t. No random arcs, random positions or larger base families can evade this.

**Questions left `Open`.**

- For ε fixed and c between √(I(ε)/ε) and the threshold c₀ of Theorem B, is λ₋(c,ε) equal to I(ε)?
- The exact value of λ₋(c,ε) away from the two limits.
- Equality limsup = I(ε) for the constructed measures.

Note that I(ε)/ε → ∞ as ε → 1. So for every finite c there is some ε admitting a counterexample with decay exp(−c√(log H)).

## 7. Variants that failed or lose

1. **One base per stage, full mass.** The coefficient at frequency β stays near φ̂(1), so the measure is not even Rajchman.
2. **One base per stage, diluted** as (1−θ_k) + θ_k g_{β_k}. Decay is about θ_k, and Borel–Cantelli needs Σθ_k = ∞ over very sparse stages. This gives only iterated-logarithmic decay.
3. **Including the index i = 0.** All bases share those frequencies and averaging gains nothing (compare the n = 0 remark in Resonance §2.3).
4. **Constraining all N positions** (κ = 1) gives only c² = λ. Constraining just over εN gives c² = λ/ε.
5. **Trigonometric-polynomial bumps** leak outside the interval, so the bad event is no longer exact on the support. The compactly supported bump of §4.1 avoids this.
6. **A barrier by Chernoff products** yields λ₋ ≥ const(ε)c² with a lossy constant (§2).
7. **A barrier by counting resonances across small bases** is unnecessary: (K) needs no relation between bases.
8. **Proving limsup ≤ I(ε) for the construction** stalled in the window described in §5.

## 8. Finite sanity checks and disclaimers

The script below was run once with `python -I -B`. It exhaustively checks the representation count, zero uniqueness, spectral gap and injectivity of Lemma 4.1 at the five tuples (M,m,H₀) listed. It checks Lemma 1.2 by exact constant coefficients for one rational degree-3 polynomial with b ≤ 5, n ≤ 6, m ≤ 3 (e replaced by 2.7182, which is smaller, so the test is stricter). It checks the reduction inequality of §1 on a rational grid. Output: maxima 4, 4, 4, 3, 4 against bounds 80, 270, 720, 120, 180; largest moment ratio about 0.0157; zero reduction violations.

**These checks certify only those finite inputs.** They do not certify any asymptotic statement, construction or theorem here. The proofs have not been formalized. Cross-model review is not independent human peer review.

```python
from fractions import Fraction as Q
from itertools import product
from math import ceil

def count(M,m,H0):
    seen={}
    for b in range(M,2*M):
        vals=set()
        for h in product(range(-H0,H0+1),repeat=m):
            x=sum(a*b**(i+1) for i,a in enumerate(h))
            if any(h):
                if x==0 or 2*abs(x)<M or abs(x)>2*H0*(2*M)**m or x in vals:
                    raise ValueError((M,m,H0,b,h))
                vals.add(x)
        for x in vals: seen[x]=seen.get(x,0)+1
    return max(seen.values())
for M,m,H0 in [(16,2,2),(40,3,3),(200,2,6),(60,3,2),(400,2,3)]:
    c=count(M,m,H0); print("count",(M,m,H0),c,10*m*H0*H0,c<=10*m*H0*H0)

def mul(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items(): r[i+j]=r.get(i+j,0)+x*y
    return r
coef={1:Q(1,3),-1:Q(1,3),2:Q(1,7),-2:Q(1,7),3:Q(-1,11),-3:Q(-1,11)}
L=sum(abs(v) for v in coef.values())
worst=Q(0)
for b in (2,3,4,5):
    for n in (1,2,4,6):
        Z={}
        for i in range(n):
            for h,v in coef.items(): Z[h*b**i]=Z.get(h*b**i,0)+v
        P={0:Q(1)}
        for m in (1,2,3):
            P=mul(P,mul(Z,Z))
            worst=max(worst,P.get(0,0)/(Q(27182,10000)*8*L*L*m*n)**m)
print("moment",float(worst),worst<=1)

bad=0
for q in range(2,24):
    for a in range(1,q):
        eps=Q(a,q)
        for j in range(1,8):
            k=eps*j/8
            N0=ceil(1/(k*(eps-k)))
            bad+=sum(N*k-ceil(k*N)*(1-eps+k)<0 for N in range(N0,N0+200))
print("reduction violations",bad)
```
