# Entropy, finite-state dimension and prediction for the binary Lambert digit laws

*Phase 69 research note, Internal mathematical review, 14 December 2026. Not peer reviewed. Cross-model review is not independent human peer review.*

## Summary

Fix one of the five Lambert series *E*, *E*<sub>odd</sub>, *E*<sub>+</sub>, *E*<sup>\*</sup> and *E*<sub>+</sub><sup>\*</sup>, and fix *k* ≥ 1. Consider its value at *B* = 2<sup>*k*</sup>, written in binary. Let *h*<sub>*k*</sub> be the entropy rate of its limiting digit law. We use base-two logarithms throughout.

| Result | Status here | Evidence |
|---|---|---|
| Entropy inequality 0 < *H*<sub>2</sub>(*q*<sub>*k*</sub>) ≤ *h*<sub>*k*</sub> ≤ *H*<sub>2</sub>(*p*<sub>0,*k*</sub>) < 1 | **Confirmed.** No counterexample found. | Paper proof (§2) and External input (Ringer Thm 3.6). Kernel lemmas are in Lean. |
| Both finite-state dimensions of the actual expansion equal *h*<sub>*k*</sub> | **Confirmed** | Paper proof (§3). External: Ringer Thm 3.6 and the aligned-block theorem of Bourke, Hitchcock and Vinodchandran |
| Finite-state predictor error at least *q*<sub>*k*</sub> | **Confirmed and sharpened** to *H*<sub>2</sub><sup>−1</sup>(*h*<sub>*k*</sub>). This is an instance of Feder, Merhav and Gutman (1992). | Paper proof (§4). Lean decoding lemma |
| **New:** the carry chain gives two-sided bounds *L*<sub>*n*</sub> ≤ *h*<sub>*k*</sub> ≤ *U*<sub>*n*</sub> with summable gap | New in this project | Paper proof (§5). Lean carry lemmas |
| **New:** *L*<sub>*n*</sub> = *G*<sub>*n*+1</sub> − *G*<sub>*n*</sub>, where *G*<sub>*m*</sub> is a finite entropy that does not depend on the carry law | New in this project | Paper proof (§5) |
| **New:** certified values at *k* = 1: *h* ≥ 0.998263888 for *E*<sup>\*</sup> and *h* ≥ 0.991537010 for *E*<sub>+</sub><sup>\*</sup> | New. Improves the parity bound values 0.986747 and 0.963782. | Finite certificate (`certify.py`, outward-rounded intervals) |
| Stretch asymptotic *h*<sub>*k*</sub> = *δ* log *k* / *k* + *O*(1/*k*) | **Confirmed** (§6) | Paper proof |

Every statement about an actual constant is a **paper deduction using Ringer's Theorem 3.6(iii) as an external input**, a preprint ([Hexagon 2612.01141v1](https://hexagonmath.org/2612.01141v1)). Its Lean replay is a separate track. The statements about the limiting random law μ are unconditional. No result here decides normality, a digit's recurrence or a classical benchmark constant. An entropy lower bound close to 1 is fully compatible with the proved simple nonnormality.

**Credit.** Ringer already proves positive, submaximal entropy for *E*(2) and *E*<sup>\*</sup>(2) ([Remark 9.9, pp. 37–38](https://hexagonmath.org/pdf/2612.01141v1#page=37)). His displayed bound in bits is −log<sub>2</sub>((1+e<sup>−2</sup>)/2) ∈ [0.816881587, 0.816881588], a min-entropy-type bound. The bound *H*<sub>2</sub>(*q*<sub>*k*</sub>) below is the corresponding Shannon quantity of the same conditional parity, and is larger. The arithmetic transfer, word laws and classification are Ringer's work. The model identification and bias certificates come from [the project proof and certificates](../lambert/README.md). This note adds no priority claim for those inputs.

## Five distinct entropy rates

The [integer certificate and proof](Separation.md) now separate all five rates at parameter two. The earlier tables below record intermediate bounds for comparison.

## 1. Setting

**Columns.** For each family set δ = 1 for *E*, *E*<sub>odd</sub> and *E*<sup>\*</sup>, and δ = 3/4 for *E*<sub>+</sub> and *E*<sub>+</sub><sup>\*</sup>. Put λ = δ/*k*. Let *S*<sub>1</sub>, *S*<sub>2</sub>, … be independent, identically distributed compound Poisson integers. Each *S*<sub>*i*</sub> is the sum of a Poisson(λ) number of independent nonzero marks *J*. The marks are odd integers, and their law does not depend on *k*. For the mark table see [the arithmetic specialization](../lambert/README.md). For example *J* = 1 for *E*<sup>\*</sup>, and *J* = ±1 with odds 2 : 1 for *E*<sub>+</sub><sup>\*</sup>. The mark has a finite first absolute moment, and 𝔼|*U*| < 4 (audit §5). Put

```math
T=\sum_{i\ge1}2^{-i}S_i,\qquad T_i=\sum_{r\ge1}2^{-r}S_{i+r},\qquad C_i=\lfloor T_i\rfloor .
```

μ denotes the law of the binary digit sequence of the fractional part of *T*. It is atomless (Lévy: the maximal atoms of the independent summands have product 0), so dyadic ambiguity has probability 0.

**Digits and carries.** From 2*T*<sub>*i*−1</sub> = *S*<sub>*i*</sub> + *T*<sub>*i*</sub>, the *i*-th binary digit of the fractional part of *T* is

```math
X_i=(S_i+C_i)\bmod 2,\qquad C_{i-1}=\Big\lfloor\frac{S_i+C_i}{2}\Big\rfloor ,
```

with floor division for negative integers. Lean: `floor_half_add`, `bit_carry`. In reverse time, (*C*<sub>*i*</sub>) is therefore a Markov chain on ℤ driven by the independent columns, and *X*<sub>*i*</sub> is a function of one transition. (*X*<sub>*i*</sub>) is a stationary factor of the Bernoulli column shift. Every *C*<sub>*i*</sub> has the law of ⌊*T*⌋. Hence

```math
H(C)\le\log_2 3+\mathbb E|C|\le\log_2 3+1+\mathbb E|T|<\log_2 3+1+4/k ,
```

by comparison with the reference mass 2<sup>−|*z*|</sup>/3 on ℤ.

**External input (A).** This is Ringer Thm 3.6(iii), specialized in [the arithmetic proof](../lambert/README.md), together with the offset argument there. Let *x* be the binary expansion of the series value at *B* = 2<sup>*k*</sup>. Every finite binary word *w* has a natural sliding frequency in *x*, equal to μ([*w*]).

## 2. Entropy bounds (the parity calculation)

**Theorem 1.** Let *q*<sub>*k*</sub> = (1 − e<sup>−2δ/*k*</sup>)/2, let *H*<sub>2</sub> be the binary entropy, and let *p*<sub>0,*k*</sub> = μ(*X*<sub>1</sub> = 0). Then the entropy rate *h*<sub>*k*</sub> = lim *H*(*X*<sub>1</sub>,…,*X*<sub>*m*</sub>)/*m* of μ satisfies

```math
0<H_2(q_k)\le h_k\le H_2(p_{0,k})<1 .
```

*Proof.* The digits (*X*<sub>*i*+1</sub>, …, *X*<sub>*m*</sub>) are functions of the columns *S*<sub>*j*</sub>, *j* > *i*, and so is *C*<sub>*i*</sub>. Conditioning on more information lowers entropy, so

```math
H(X_i\mid X_{i+1},\dots,X_m)\ \ge\ H(X_i\mid S_{i+1},S_{i+2},\dots).
```

Given the future columns, *X*<sub>*i*</sub> is the parity of *S*<sub>*i*</sub>, flipped when *C*<sub>*i*</sub> is odd. *S*<sub>*i*</sub> is independent of the future columns. Every mark is odd, so *S*<sub>*i*</sub> ≡ *N* (mod 2) for its Poisson(λ) count *N*. Then P(*N* odd) = (1 − 𝔼(−1)<sup>*N*</sup>)/2 = (1 − e<sup>−2λ</sup>)/2 = *q*<sub>*k*</sub>. Lean: `poisson_parity_hasSum`, `poisson_odd_hasSum`. A flip preserves *H*<sub>2</sub>, so the right side equals *H*<sub>2</sub>(*q*<sub>*k*</sub>). The chain rule in reverse order gives *H*(*X*<sub>1</sub>,…,*X*<sub>*m*</sub>) ≥ *mH*<sub>2</sub>(*q*<sub>*k*</sub>). Since 0 < *q*<sub>*k*</sub> < 1/2 (Lean: `odd_mass_bounds`), the lower bound is positive. Subadditivity gives *h*<sub>*k*</sub> ≤ *H*(*X*<sub>1</sub>) = *H*<sub>2</sub>(*p*<sub>0,*k*</sub>). The [bias calculation](../lambert/README.md) proves *p*<sub>0,*k*</sub> > 1/2 for every *k*. Independently, *h*<sub>*k*</sub> = 1 would make μ the fair coin, which contradicts Ringer's nonuniformity in Thm 3.6(ii). So the bias certificates are not needed for *h*<sub>*k*</sub> < 1. ∎

The reverse conditioning is essential. A predictor reads the past, while the clean parity calculation conditions on the future. §4 bridges the two through *h*<sub>*k*</sub>.

## 3. Both finite-state dimensions equal *h*<sub>*k*</sub>

**Lemma (aligned blocks).** Fix *m* ≥ 1. Assume (A). Then the empirical distribution of the aligned blocks *x*<sub>*jm*+1</sub>…*x*<sub>*jm*+*m*</sub>, 0 ≤ *j* < *L*, converges to μ's *m*-block law as *L* → ∞.

*Proof.* On {0,1}<sup>ℕ</sup> let ν be any weak-\* limit point of ν<sub>*L*</sub> = (1/*L*)∑<sub>*j*<*L*</sub>δ<sub>σ<sup>*jm*</sup>*x*</sub>. Telescoping shows ν is σ<sup>*m*</sup>-invariant, and so is each translate σ<sup>*r*</sup><sub>\*</sub>ν. Their average over 0 ≤ *r* < *m* is the corresponding limit of the full sliding empirical measures, which equals μ by (A). The power σ<sup>*m*</sup> of a Bernoulli shift is Bernoulli, hence ergodic, and the factor μ is σ<sup>*m*</sup>-ergodic. An ergodic measure is extreme among the σ<sup>*m*</sup>-invariant measures, so ν = μ. Compactness finishes the proof. ∎

**Theorem 2a.** Assume (A). Then dim<sub>FS</sub>(*x*) = Dim<sub>FS</sub>(*x*) = *h*<sub>*k*</sub>.

*Proof.* Bourke, Hitchcock and Vinodchandran, "Entropy rates and finite-state dimension", *Theoret. Comput. Sci.* 349 (2005), characterize both dimensions by inf<sub>*m*</sub> liminf and inf<sub>*m*</sub> limsup of the normalized aligned *m*-block empirical entropy. See [Theorems 5.4, 5.9 and 5.10 in the authors’ text](https://cse.unl.edu/~cbourke/pubs/erfsd.pdf#page=12). By the lemma both quantities equal inf<sub>*m*</sub> *H*<sub>*m*</sub>/*m* = *h*<sub>*k*</sub>. ∎

For comparison, [Becher, Carton and Figueira](https://arxiv.org/abs/2406.18383) study binary prediction from fixed contexts. The argument here uses arbitrary state transitions and allows a separate choice of the machine for each prefix.

## 4. Finite-state prediction

A predictor with *S* states emits a guess from its current state, then updates using the true bit. The *S* states include the initial one. There is no clock or advice. Let *e*<sub>*N*</sub>(*S*) be the least error fraction on *x*<sub>1</sub>…*x*<sub>*N*</sub> over all such predictors. The predictor may depend on *N*.

**Theorem 2b.** Assume (A). For every *S* ≥ 1, with *H*<sub>2</sub><sup>−1</sup> the inverse on [0, 1/2],

```math
\liminf_{N\to\infty}e_N(S)\ \ge\ H_2^{-1}(h_k)\ \ge\ q_k ,
\qquad e_N(1)\to 1-p_{0,k}.
```

*Proof.* Fix *N*, an optimal predictor and *m*. Cut the prefix into *L* = ⌊*N*/*m*⌋ aligned blocks. The block's starting state and its error vector determine the block by sequential decoding (Lean: `errors_injective`, `card_words_le`). The uniform-block distribution *P*<sub>*N*</sub> therefore has

```math
H(P_N)\le \log_2 S+\sum_{t=1}^m H_2(\varepsilon_t)\le \log_2 S+mH_2(\bar e_{N,m}),
```

by concavity, where *ē*<sub>*N*,*m*</sub> ≤ *e*<sub>*N*</sub>(*S*)·*N*/(*Lm*). Take a subsequence along which *e*<sub>*N*</sub>(*S*) tends to its lower limit *e*. If *e* ≥ 1/2 there is nothing to prove. Otherwise use the lemma, *H*(*P*<sub>*N*</sub>) → *H*<sub>*m*</sub> ≥ *mh*<sub>*k*</sub>, and monotonicity of *H*<sub>2</sub> on [0, 1/2]. This gives *h*<sub>*k*</sub> ≤ (log<sub>2</sub>*S*)/*m* + *H*<sub>2</sub>(*e*) for every *m*. With *S* = 1 the best rule is a constant guess. ∎

**Prior art.** [Feder, Merhav and Gutman (1992)](https://ieeexplore.ieee.org/document/144706/) already relate individual-sequence predictability and finite-state compressibility. We use the elementary decoding proof above to specify the order of limits. Our application is the numerical constraint for these Lambert laws.

## 5. Approximating the entropy with finite sums

**Theorem 3.** For *n* ≥ 0 put *U*<sub>*n*</sub> = *H*(*X*<sub>0</sub> | *X*<sub>1</sub>,…,*X*<sub>*n*</sub>) and *L*<sub>*n*</sub> = *H*(*X*<sub>0</sub> | *X*<sub>1</sub>,…,*X*<sub>*n*</sub>, *C*<sub>*n*</sub>), indexing the stationary process from 0. Then *L*<sub>*n*</sub> is nondecreasing, *U*<sub>*n*</sub> is nonincreasing, and

```math
L_n\le h_k\le U_n,\qquad \sum_{n\ge0}(U_n-L_n)\le H(C)<\log_2 3+1+4/k,\qquad U_n-L_n\le\frac{H(C)}{n+1}.
```

*Proof.* Upper: *U*<sub>*n*</sub> decreases to *h*<sub>*k*</sub>. Lower: (*X*<sub>0</sub>,…,*X*<sub>*n*</sub>) depends on the columns beyond *n* only through *C*<sub>*n*</sub>, and *X*<sub>*j*</sub> for *j* > *n* is a function of those columns. Hence *h*<sub>*k*</sub> = *H*(*X*<sub>0</sub> | *X*<sub>≥1</sub>) ≥ *H*(*X*<sub>0</sub> | *X*<sub>1..*n*</sub>, *S*<sub>>*n*</sub>) = *L*<sub>*n*</sub>. Monotonicity of *L*<sub>*n*</sub>: given *C*<sub>*n*</sub>, the columns *S*<sub>0..*n*</sub> are independent of *S*<sub>>*n*</sub>. So *X*<sub>0</sub> is conditionally independent of (*X*<sub>*n*+1</sub>, *C*<sub>*n*+1</sub>) given (*X*<sub>1..*n*</sub>, *C*<sub>*n*</sub>), and therefore *L*<sub>*n*+1</sub> ≥ *H*(*X*<sub>0</sub> | *X*<sub>1..*n*+1</sub>, *C*<sub>*n*+1</sub>, *C*<sub>*n*</sub>) = *L*<sub>*n*</sub>. This parallels Birch's bounds for functions of Markov chains (Cover and Thomas, Thm 4.5.1). Theorem 4 gives monotonicity again. The gap is summable: by stationarity *U*<sub>*n*</sub> − *L*<sub>*n*</sub> = *I*(*X*<sub>−*n*</sub>; *C*<sub>0</sub> | *X*<sub>−*n*+1</sub>,…,*X*<sub>0</sub>). The chain rule sums these terms to *I*(*C*<sub>0</sub>; *X*<sub>≤0</sub>) ≤ *H*(*C*). A nonincreasing summable sequence satisfies the last bound. ∎

**Theorem 4 (carry-free formula).** Let *A*<sub>*m*</sub> = ∑<sub>*i*=1</sub><sup>*m*</sup>2<sup>*m*−*i*</sup>*S*<sub>*i*</sub> and *G*<sub>*m*</sub> = *H*(*A*<sub>*m*</sub> mod 2<sup>*m*</sup>), with *G*<sub>0</sub> = 0. Then

```math
L_n=G_{n+1}-G_n,\qquad |H(X_1,\dots,X_m)-G_m|\le H(C),\qquad h_k=\lim_{m\to\infty}\frac{G_m}{m}=\sup_{n}\,(G_{n+1}-G_n).
```

Thus *G* is convex, *L*<sub>0</sub> = *G*<sub>1</sub> = *H*<sub>2</sub>(*q*<sub>*k*</sub>) recovers parity bound, and every increment is a certified lower bound. **The lower bounds involve only the column law. Neither the carry law nor the infinite tail enters.**

*Proof.* Summing *S*<sub>*j*</sub> + *C*<sub>*j*</sub> = 2*C*<sub>*j*−1</sub> + *X*<sub>*j*</sub> with weights 2<sup>*n*−*j*</sup> gives

```math
\sum_{j=0}^{n}2^{n-j}S_j+C_n=2^{n+1}C_{-1}+\sum_{j=0}^{n}2^{n-j}X_j .
```

So the word *X*<sub>0</sub>…*X*<sub>*n*</sub>, read as a binary integer, is (*R* + *C*<sub>*n*</sub>) mod 2<sup>*n*+1</sup>. Here *R* = ∑2<sup>*n*−*j*</sup>*S*<sub>*j*</sub> is independent of *C*<sub>*n*</sub> and has the law of *A*<sub>*n*+1</sub>. Likewise *X*<sub>1</sub>…*X*<sub>*n*</sub> is (*R* + *C*<sub>*n*</sub>) mod 2<sup>*n*</sup>. Translation by the fixed value *C*<sub>*n*</sub> = *c* preserves entropy on ℤ/2<sup>*j*</sup>. So the conditional entropies given *C*<sub>*n*</sub> = *c* are *H*(*R* mod 2<sup>*n*+1</sup>) and *H*(*R* mod 2<sup>*n*</sup>), whatever *c* is. Since *R* mod 2<sup>*n*</sup> has the law of *A*<sub>*n*</sub> mod 2<sup>*n*</sup>, the difference is *G*<sub>*n*+1</sub> − *G*<sub>*n*</sub>. The second claim follows from *G*<sub>*m*</sub> = *H*(*X*<sub>1..*m*</sub> | *C*<sub>*m*</sub>) ≤ *H*<sub>*m*</sub> ≤ *G*<sub>*m*</sub> + *H*(*C*). ∎

**Computation.** The law of *A*<sub>*m*</sub> mod 2<sup>*m*</sup> is computed exactly by the discrete Fourier transform on ℤ/2<sup>*m*</sup>, using the closed-form characteristic function

```math
\mathbb E\,\omega^{tS}=\exp\Big(\sum_u\lambda_u(\omega^{tu}-1)\Big),\qquad \omega=e^{2\pi i/2^m}.
```

`certify.py` does this in outward-rounded interval arithmetic for the two rows with a finite mark law at *k* = 1. Every atom is checked to be positive. *G*<sub>1</sub> = *H*<sub>2</sub>(*q*<sub>*k*</sub>) is checked, and a wrong mark law is rejected. The ordinary, odd and plus rows need the mark law modulo 2<sup>*m*</sup>, a convergent product over odd primes with an explicit tail. That is the next step.

| *k* = 1 | parity bound | **Certified now** (*L*<sub>6</sub> = *G*<sub>7</sub> − *G*<sub>6</sub>) | Numerical *U*<sub>8</sub>, not certified | Certified upper *H*<sub>2</sub>(*p*<sub>0</sub>) |
|---|---:|---:|---:|---:|
| *E*<sup>\*</sup>(2), entropy rate | 0.986747 | **0.998263888** | 0.99826791 | 0.999434 |
| *E*<sub>+</sub><sup>\*</sup>(2), entropy rate | 0.963782 | **0.991537010** | 0.99154207 | 0.996981 |
| *E*<sup>\*</sup>(2), finite-state error bound | 43.2332% | **47.5475%** | | at most 48.5993% with *S* = 1 |
| *E*<sub>+</sub><sup>\*</sup>(2), finite-state error bound | 38.8434% | **44.5895%** | | at most 46.7661% with *S* = 1 |

The upper bounds *H*<sub>2</sub>(*p*<sub>0</sub>) are rounded up from the [Lambert calculations](../lambert/README.md) and their *p*<sub>0</sub> enclosures. For the other rows they are 0.999836 for *E*, 0.999662 for *E*<sub>odd</sub> and 0.998583 for *E*<sub>+</sub>. Those rows keep the parity bound lower bounds for now. A certified upper bound sharper than *H*<sub>2</sub>(*p*<sub>0</sub>) would need an enclosure of the carry law in *U*<sub>*n*</sub>. A coupling argument provides one: two carries at distance 1 merge at each step with probability at least *q*<sub>*k*</sub>. That bound is not implemented.

## 6. Dependence on the stretch

For fixed *k* take digit limits first, then let *k* → ∞:

```math
h_k=\frac{\delta}{k}\Big(\log_2\frac{k}{\delta}+\log_2 e+\theta_k\Big),\qquad -o(1)\le\theta_k\le H(J)+o(1).
```

*Proof.* Lower: *H*<sub>2</sub>(*q*) with *q* = λ − λ² + *O*(λ³). Upper: *H*<sub>*m*</sub> ≤ *mH*(*S*<sub>1</sub>) + *H*(*C*), so *h*<sub>*k*</sub> ≤ *H*(*S*<sub>1</sub>). Encoding the count and then the ordered marks gives *H*(*S*<sub>1</sub>) ≤ *H*(*N*) + λ*H*(*J*). The geometric law maximizes entropy at mean λ, so *H*(*N*) ≤ (1+λ)log(1+λ) − λ log λ. *H*(*J*) ≤ log<sub>2</sub>3 + 𝔼|*J*| is finite and independent of *k*. ∎

This agrees with the [Lambert calculations](../lambert/README.md) and their separate theorem that the zero frequency tends to 2/3 in the plus rows. The extreme interval discrepancy tends to 1 in all five rows.

## 7. Attempted refutations

| Attack | Outcome |
|---|---|
| Signed marks and floor for negative carries | `floor_half_add` holds for all integers and reals. The plus rows with the unremoved rate 1/*k* are rejected numerically (`constants.py`, `sandwich.py`, `certify.py`). |
| Reverse versus forward conditioning | The parity bound holds only given the future. It transfers to past-reading predictors via *h*<sub>*k*</sub> (§4), with no gap. |
| Aligned versus sliding sampling | The aligned lemma (§3) uses σ<sup>*m*</sup>-ergodicity of the factor. Without it a sliding law would not determine aligned frequencies. |
| A predictor chosen for each prefix | Allowed in Theorem 2b. The number of states must stay fixed. With log *S* = *o*(*N*) unbounded, the proof fails at the step *H*(*P*<sub>*N*</sub>) → *H*<sub>*m*</sub>, which is not uniform in *m*. |
| Positive entropy taken as evidence of normality | Rejected. *h*<sub>*k*</sub> ≤ *H*<sub>2</sub>(*p*<sub>0</sub>) < 1, and the bias is proved. |
| Cross-check with the linked Lambert analysis | The atom-free carry model reproduces *p*<sub>0</sub> = 0.514007173483 (*E*<sup>\*</sup>) and 0.532339118399 (*E*<sub>+</sub><sup>\*</sup>), both inside the linked Lambert analysis intervals (`sandwich.py`). |

## 8. Lean

`Phase69Entropy.lean` is standalone and uses Lean 4.36.0 with the project's pinned Mathlib. It was checked on Hail with `lake env lean` from a read-only project checkout at `cf0518968661cce579c2099689fb2188149928b0`. Exit 0. Every declaration depends only on `propext`, `Classical.choice` and `Quot.sound`, and `errors_injective` only on `propext`. SHA-256 `889a4e5330e4f6d5f52392808b1e9da3673ec6eba4ebce9d63a8e55ef04b45eb`.

| Declaration | Content |
|---|---|
| `poisson_parity_hasSum`, `poisson_odd_hasSum`, `odd_mass_bounds` | 𝔼(−1)<sup>*N*</sup> = e<sup>−2λ</sup>. The odd mass is (1 − e<sup>−2λ</sup>)/2 and lies in (0, 1/2). |
| `floor_half_add`, `bit_carry` | ⌊(*s*+*t*)/2⌋ = (*s* + ⌊*t*⌋) div 2, and *s* + ⌊*t*⌋ = 2·carry + bit |
| `errors_injective`, `card_words_le` | A fixed predictor from a fixed state decodes its error vector |

The probabilistic statements are not formalized: entropy rate, ergodic decomposition, finite-state dimension and the arithmetic transfer. Neither is the interval computation. Kernel-verified scope is limited to the table.

## 9. Reproduce

```bash
python -I constants.py        # closed forms, parity bound table check, Ringer comparison
python -I certify.py 7 1      # certified L_n = G_{n+1}-G_n, k = 1 (about 6 s)
python -I sandwich.py --nmax 8 --k 1   # floating U_n and L_n, carry law, p0 cross-check
lake env lean Phase69Entropy.lean      # inside a checkout pinned to Lean 4.36.0 and Mathlib
```

Every script exits nonzero if a check fails or a negative control is accepted. Python 3, numpy and mpmath 1.3 are required.

## 10. Further refinement

Certify the law of the mark *U* modulo 2<sup>*m*</sup> for *E*, *E*<sub>odd</sub> and *E*<sub>+</sub>. Its characteristic function is a product over odd primes of local factors, and the tail of that product is controlled by ∑<sub>*p*>*P*</sub> *p*<sup>−2</sup>. Then rerun `certify.py` for all five rows and *k* ≤ 19. **Falsification test:** at *m* = 1 the certified *G*<sub>1</sub> must equal *H*<sub>2</sub>(*q*<sub>*k*</sub>), since parity sees only the mark count, and *G*<sub>2</sub> − *G*<sub>1</sub> must not exceed the floating *U*<sub>1</sub>.
