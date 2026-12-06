# Phase 53 · Lane W1-L2 · ln 2 = α<sub>2,3</sub> + *R*: Rényi and bias thresholds, two-digit tails, and finite ray decompositions (Route B)

**Assignment.** Phase 53 Wave I Lane `W1-L2` (`claude-opus-5-5`), Section I Route B, branch `research/phase-53-classical-radix-synthesis`. This lane works independently of Route A (the 3-node congruence of `W1-L1`). Companion verifier: [`scripts/phase53_l2_log2_info_opus.py`](../../scripts/phase53_l2_log2_info_opus.py). It is standard-library Python with exact `int`/`Fraction` arithmetic only. It has no float, no `float()`, no `assert` and no true division (`ast.Div`), and its embedded AST audit confirms this. It makes 480,696 checks. Its stdout is byte-identical under `python -I -B` and `python -I -B -O` (§6).

**Status.** `OB-12` (infinitely many base-4 zeros of ln 2) remains **Open**. The new target T3 (ln 2 has at least three distinct base-4 digits occurring infinitely often) is also **Open**. No benchmark status changes. This lane proves no new infinite digit statement about ln 2. It settles the information, Rényi and bias frontier for hypotheses on *R* alone, both for a single avoided digit and for two-digit tails. It also finds exactly where finite ray decompositions of the Taylor series lose joint information.

**Evidence labels.** New statements are **Paper proof** unless marked otherwise. **Finite certificate** means a bounded exact computation in the verifier, never a statement about an infinite expansion. **Conditional** names its unproved hypothesis. **External input** marks a published theorem used without proof. Kernel-verified inputs are cited, not rebuilt: binary normality of α<sub>2,3</sub> (`binary_power_normal`, [StonehamPolynomial.lean](../../NormalityChecker/StonehamPolynomial.lean)) and rational affine invariance of normality (`normal_affine_rat_iff`, [ExpansionArchitecture.lean](../../NormalityChecker/ExpansionArchitecture.lean)). The external inputs are:

- base 2 → base 4 transfer of normality, and normality of aligned blocks (Pillai);
- uniqueness of the measure of maximal entropy of a full shift;
- normality of α<sub>2,*p*</sub> for odd primes *p* (Stoneham 1973; Bailey–Crandall 2002);
- the Newhouse–Astels gap lemma, cited only to explain why it does not apply.

Inherited **Paper proof** inputs are Phase 50 Theorems A–C (`BA-227`), Phase 51 Theorems 2.4, 2.8, 3.3 and Lemma W (`BA-234`), and Phase 52 Theorem 2.1 and C1′ ([w1-l2-log2-carry2-opus.md](../phase52/w1-l2-log2-carry2-opus.md)). This lane ran no `lake build`, did not use Hail and made no git writes. The work received self-review only. Cross-model review, if it occurs later, is not independent human peer review.

## Opening block

**(a) Quantified target.** Let *S* = α<sub>2,3</sub>, *R* = ln 2 − *S* and *X* = ln 2. The lane has two targets.

- `OB-12`: the base-4 digit 0 of *X* occurs infinitely often.
- T3: for every 2-set *A* ⊂ {0,1,2,3}, infinitely many digits of *X* lie outside *A*.

Route B asks for the weakest hypothesis on *R*, or on the pair (*S*, *R*), that forces either conclusion. It also asks for the exact minima of mutual information, Shannon and Rényi entropy rates, and digit bias over all avoiding joint laws.

**(b) Closest existing theorem.** Phase 51 Theorem 2.4 and Corollary 2.6 (`BA-234`) give the following for one avoided digit *d*. The closed bound Dim<sub>FS</sub>(*R*; 4) ≤ log<sub>4</sub>(4/3) forces positive lower frequency of *d*. Mutual information *i*(λ) < log(4/3) forces positive upper frequency, and this threshold is attained. A digit bias *f*<sub>max</sub>(*R*) ≥ *p*\* ≈ 0.9413 suffices. Phase 52 adds the carry-overlap lemma \|*W*<sub>*L*</sub> ∪ (*W*<sub>*L*</sub> − 1)\| = 4·3<sup>*L*−1</sup> and the window criterion C1′.

**(c) First missing implication.** Every sufficient criterion found here, old or new, is a joint (core, remainder) statement. Each holds on finite windows of ln 2, and each is defeated by an avoider *y* − *S*. The first missing implication is unchanged in kind but now sharper. One needs, on infinitely many cleared windows *J*<sub>*m*</sub>, some window criterion for the pair (*S*, *R*), for example

```math
H_{J_m}(\text{1-word of } S \mid \text{1-word of } R) > \log 3 ,
```

which is C1′({1,2}) at *L* = 1 and excludes the tail {1,2}<sup>ℕ</sup> (Theorem 3.3). No available input implies this for any single pair.

**(d) Proposed arithmetic input.** The proposal is a higher-order (Korobov-type) *p*-adic linearization of the joint 3-adic × 5-adic Stoneham clock 4<sup>*n*</sup> mod 3<sup>*m*</sup>5<sup>*k*</sup> on shared cleared windows. There the window length satisfies *N* ≤ 2√*Q*, so the first-order bound of W2-Ex-Log is trivial (Proposition 4.3). A polynomial expansion of degree *r* ≥ 4 in the inner variable would yield joint equidistribution on shared windows; upgrading that to *global* joint base-4 normality of (α<sub>2,3</sub>, α<sub>2,5</sub>) (all word lengths and length-weighted all-prefix averages covering exceptional windows) discharges the joint-core premise of Phase 51 Theorem 3.9 for the two-core representation *X* = *A*<sub>1</sub> + *R*<sub>1</sub> = *A*<sub>2</sub> + *R*<sub>2</sub> (while an additive split *X* = *A*<sub>1</sub> + *A*<sub>2</sub> + *R* uses Phase 51 Theorem 3.8). Within this Wave I lane the multi-difference window estimate is **Open** (resolved subsequently in Wave II `W2-Ex-Log`, which also specializes Phase 18's theorem to give global joint normality).

**(e) Strongest counterexample.** There are four.

1. *Zero-filling code* (one avoided digit). *R*<sub>0</sub> = ∑ [*s*<sub>*i*</sub> = 0] 4<sup>−*i*</sup> makes *S* + *R*<sub>0</sub> zero-free, without carries. It has min-entropy rate exactly log(4/3), so the min-entropy endpoint is attained (Theorem 2.3).
2. *Digit-set transducers* (two-digit tails). For every pair *A* there is an *R* that is a finitary function of *S*, with Dim<sub>FS</sub>(*R*; 4) = dim<sub>FS</sub>(*R*; 4) = 1/2 exactly, a two-letter digit alphabet and *S* + *R* ∈ *A*<sup>ℕ</sup>. So the endpoint log 2 is attained for every Rényi order, Shannon included (Theorem 3.1).
3. *Bias.* DP-optimal remainders reach every bias threshold of Theorem 2.5.
4. *Taylor subsums.* Positive Taylor subsums with the exact head through *n* = 40 have *S* + *R*″ ∈ {*a*, *b*} on positions 25..900, for all six pairs. A three-ray split gives a zero-free sum on the same range (Finite certificate, §3.3 and §4.3).

**(f) Smallest useful success.** For the pair (*S*, *R*), any one of three statements would do:

- C1′({1,2}) at *L* = 1 on infinitely many cleared windows, which excludes the tail {1,2}<sup>ℕ</sup> for ln 2. This is the first case of T3, and it does not need `OB-12`.
- On the core side, which has no ln 2 digits: joint equidistribution of all word lengths of (α<sub>2,3</sub>, α<sub>2,5</sub>) on length-weighted shared windows covering prefixes (upgrading to global joint normality).
- An unconditional proof that ln 2 is not eventually in {*a*, *b*}<sup>ℕ</sup> for one pair.

All three are **Open**.

## 0. Results at a glance

Throughout, θ = log(4/3) ≈ 0.2877 nats. "Avoiding joint law" means a weak-\* limit Λ of the joint digit process of (*S*, *R*, *X*) whose *X*-marginal lives on *A*<sup>ℕ</sup>.

| # | Result | Label |
|---|---|---|
| 1 | **Single digit: log(4/3) is already the single-digit threshold.** The Phase 51 thresholds are statements about one avoided digit, and their sharpness avoiders omit digit 0 only. Exact minima over zero-avoiding joint laws: mutual information log(4/3), attained (independent iid avoider). Shannon rate *h*(*R*): infimum log(4/3), not attained (Phase 51 closed endpoint). Rényi rates *h*<sub>α</sub>(*R*), 1 < α ≤ ∞: minimum log(4/3), **attained**. | Paper proof |
| 2 | **Word capacity bound.** For every nonempty target set *A* and every *L*, every *R*-word *v* of an avoiding joint law has mass ≤ \|*V*<sub>*L*</sub>(*A*)\|·4<sup>−*L*</sup>, where *V*<sub>*L*</sub>(*A*) = *A*<sup>*L*</sup> ∪ (*A*<sup>*L*</sup> − 1). Hence *h*<sub>∞</sub>(*R*) ≥ log(4/\|*A*\|). The criterion "*h*<sub>∞</sub>(ν<sub>*R*</sub>) < log(4/\|*A*\|)" is the **weakest** Rényi-type hypothesis on *R* alone. It strictly contains the **strict** Shannon hypothesis of Phase 50/51. | Paper proof + Finite certificate |
| 3 | **Rényi endpoint dichotomy (one digit).** Among orders α ≥ 1, Shannon (α = 1) is the **only** order with a closed endpoint (orders α < 1 inherit the closed endpoint via *h*<sub>α</sub> ≥ *h*<sub>1</sub>). For α = ∞ the zero-filling code attains log(4/3) on every fixed normal core *S*. For 1 < α < ∞ a mixture of Phase 50 block-code avoiding joint laws attains log(4/3) simultaneously for all α ∈ (1, ∞] while retaining *h*(ν) > log(4/3). | Paper proof |
| 4 | **Exact bias thresholds.** β<sub>*e*</sub>(*A*) is the supremum, over *A*-avoiders (\|*A*\| ∈ {2, 3}), of the upper frequency of digit *e* in *R*. For zero avoidance β = (3/4, 4/5, 4/5, 3/4) for *e* = 0..3, so *f*<sub>max</sub>(*R*) > **4/5** forces infinitely many zeros. This replaces Phase 51's *p*\* ≈ 0.9413, which was exact only for the one-symbol entropy method. For *e* = 0 a pointwise injection lemma gives upper zero density of *X* ≥ (upper *f*<sub>0</sub>(*R*) − 3/4)/2, and lower zero density of *X* ≥ (lower *f*<sub>0</sub>(*R*) − 3/4)/2. | Paper proof + Finite certificate |
| 5 | **Third recurrent digit.** For 2-digit tails the threshold is log 2 = ½ log 4 for mutual information and for every Rényi order α ∈ [0, ∞], Shannon included. It is **attained for all six pairs**, by an *R* that is a function of *S* with Dim<sub>FS</sub>(*R*; 4) = 1/2. So no closed endpoint exists: Dim<sub>FS</sub>(*R*; 4) < 1/2 forces T3, but ≤ 1/2 does not. The reason is that κ<sub>*A*</sub> has Fourier zeros for every pair. | Paper proof + Finite certificate |
| 6 | **Pair carry overlap.** \|*V*<sub>*L*</sub>(*A*)\| is 3·2<sup>*L*−1</sup> for adjacent pairs, 2<sup>*L*+1</sup> for {0,2} and {1,3}, and 2<sup>*L*+1</sup> − 1 for {0,3}. At *L* = 1 a single protected residue (*u* + *v*) ≡ 3, 2, 1, 0 mod 4 exists for {1,2}, {0,1}, {0,3}, {2,3} respectively, and none for {0,2}, {1,3}. At *L* = 2 there are 8 to 10 protected residues of 16. The pair bias thresholds are max<sub>*A*</sub> β<sub>*e*</sub>(*A*) = 5/8, 3/5, 3/5, 5/8. | Paper proof + Finite certificate |
| 7 | **Barrier.** Relaxing log(4/3) to log 2 does not reach the actual remainder. Every pointwise or marginal criterion is translation-neutral (`BA-227`). The Newhouse gap lemma cannot give an infinite Taylor-subsum barrier for pairs (thickness product < 0.466 < 1), yet finite DFS countermodels exist for all six pairs. | Paper proof + Finite certificate; infinite form Open |
| 8 | **Finite ray decompositions.** On shared cleared windows of α<sub>2,3</sub>, α<sub>2,5</sub> the joint words are an exact single clock 4<sup>*n*</sup> mod *Q* = 3<sup>*m*</sup>5<sup>*k*</sup> of period 2*Q*/15. The window length satisfies *N* ≤ 2√*Q*, so first-order *p*-adic cancellation is trivial there (square-root barrier). Given simultaneously observed component words, the lost statistic is the inter-component carry (given only marginals, the word coupling is also lost). Splitting into *k* summands shrinks the protected set at each *L*, and the asymptotic threshold is unchanged. | Paper proof + Finite certificate |

## 1. Conventions

Base-4 digits are greedy, position *i* ≥ 1. The *L*-word of *z* at shift *k* is ⌊4<sup>*L*</sup>{4<sup>*k*</sup>*z*}⌋, which encodes positions *k*+1..*k*+*L*. For *A* ⊂ {0,1,2,3}, *A*<sup>*L*</sup> ⊂ ℤ/4<sup>*L*</sup> is the set of words with all digits in *A*. Put *V*<sub>*L*</sub>(*A*) = *A*<sup>*L*</sup> ∪ (*A*<sup>*L*</sup> − 1). Write *W*<sub>*L*</sub> = {1,2,3}<sup>*L*</sup>, so *V*<sub>*L*</sub>({1,2,3}) is the Phase 52 set of size 4·3<sup>*L*−1</sup>.

For a shift-invariant measure ν on {0,1,2,3}<sup>ℕ</sup> and α ∈ (0, 1) ∪ (1, ∞), the Rényi rates are

```math
h_\alpha(\nu)=\liminf_{L\to\infty}\frac{1}{(1-\alpha)L}\log\sum_{|v|=L}\nu[v]^\alpha ,\qquad
h_\infty(\nu)=\liminf_{L\to\infty}\,-\frac1L\log\max_{|v|=L}\nu[v].
```

*h*<sub>1</sub> = *h* is the Shannon rate, and *h*<sub>0</sub> is the topological (support) rate. At block level *H*<sub>α</sub> is non-increasing in α, so *h*<sub>∞</sub> ≤ *h*<sub>2</sub> ≤ *h* ≤ *h*<sub>0</sub>. A hypothesis "*h*<sub>α</sub>(ν<sub>*R*</sub>) < *c*" therefore gets **weaker**, admitting more remainders, as α increases.

The carry identity (Phase 52 Theorem 2.1) says *w* = (*u* + *v* + *c*) mod 4<sup>*L*</sup> with *c* ∈ {0, 1}, where *u*, *v*, *w* are the *L*-words of *S*, *R*, *X*.

## 2. A single avoided digit

### 2.1 Exact minima over zero-avoiding joint laws

Let *X* be iid uniform on {1,2,3}, independent of *S*. Then *H*(*X*) = log 3 per digit and *H*(*S*) = log 4. *R* = *X* − *S* is Lebesgue (convolution with Leb), so *h*(*R*) = log 4. Also *h*(*S*, *R*) = *h*(*S*, *X*) = log 12, because (*s*, *r*) ↦ (*s*, *s* + *r*) is a conjugacy of 𝕋². Hence

```math
I(S;R)=h(S)+h(R)-h(S,R)=\log 4+\log 4-\log 12=\log\tfrac43 .
```

This is exactly the Phase 51 threshold. The Phase 51 thresholds were already single-digit statements: Theorem 2.4 fixes one digit *d*, and the sharpness avoiders of Theorem 2.8 omit digit 0 only. So for a single target digit 0 **no strictly weaker Shannon or mutual-information threshold exists**. The complete list over all zero-avoiding joint laws is:

| Statistic | Infimum | Attained? | Source |
|---|---|---|---|
| *i*(λ) = log 4 − *h*(*S* ∣ *R*) | log(4/3) | Yes (iid avoider) | Phase 51 Thm 3.3 |
| *h*<sub>0</sub>(*R*), *h*<sub>α</sub>(*R*) for α < 1 | log(4/3) | No (≥ *h*; infimum via Phase 50 support entropy) | Phase 50 Thm C, Phase 51 Thm 2.4 |
| *h*(*R*), i.e. Dim<sub>FS</sub>·log 4 | log(4/3) | **No** (closed endpoint) | Phase 51 Thm 2.4 |
| *h*<sub>α</sub>(*R*), 1 < α < ∞ | log(4/3) | **Yes** (avoiding joint-law mixture) | Theorem 2.3(ii) |
| *h*<sub>∞</sub>(*R*) | log(4/3) | **Yes** (zero-filling code) | Theorem 2.3(i) |
| frequency of digit *e* in *R* (supremum) | 3/4, 4/5, 4/5, 3/4 | Yes | Theorem 2.5 |

### 2.2 The word capacity bound

**Theorem 2.1 (word capacity).** Let Λ be a joint shift-invariant law of the digit processes (*S*, *R*, *X*). Suppose the *S*-marginal is uniform Bernoulli, the carry identity holds Λ-a.s., and the *X*-marginal lives on *A*<sup>ℕ</sup>. Then for every *L* and every *L*-word *v*,

```math
\nu_R[v]\ \le\ |V_L(A)|\,4^{-L}.
```

Consequently *h*<sub>∞</sub>(ν<sub>*R*</sub>) ≥ log 4 − lim (1/*L*) log\|*V*<sub>*L*</sub>(*A*)\| = log(4/\|*A*\|), and so *h*<sub>α</sub>(ν<sub>*R*</sub>) ≥ log(4/\|*A*\|) for every α ∈ [0, ∞].

*Proof.* Given *R*-word *v*, the *X*-word *w* lies in *A*<sup>*L*</sup>, and *u* ≡ *w* − *v* − *c* with *c* ∈ {0, 1}. So *u* + *v* ∈ *V*<sub>*L*</sub>(*A*), that is, *u* ∈ *V*<sub>*L*</sub>(*A*) − *v*. Then

```math
\nu_R[v]=\sum_{u\in V_L(A)-v}\Lambda(U=u,V=v)\le\sum_{u\in V_L(A)-v}\Lambda(U=u)=|V_L(A)|\,4^{-L}.
```

For the rate, \|*V*<sub>*L*</sub>(*A*)\| ≤ 2\|*A*\|<sup>*L*</sup>. □

The finite-window form is a pure pigeonhole statement. On a window with no escape digit,

```math
n_v\ \le\ \sum_{u\in V_L(A)-v}N_u .
```

**Finite certificate.** The verifier gives \|*V*<sub>*L*</sub>(*A*)\| for all ten sets with \|*A*\| ∈ {2, 3} and *L* ≤ 7. It also checks the capacity inequality on 5,992 shifts of the zero-filling code (*L* = 3) and on the rational avoiders 2/5 and 3/7 (*L* = 2, 3, 4). The 3-sets {0,1,3} and {0,2,3} have \|*V*<sub>*L*</sub>\| = (3<sup>*L*+1</sup> − 1)/2. The 3-sets {0,1,2} and {1,2,3} have 4·3<sup>*L*−1</sup>.

**Corollary 2.2 (min-entropy criterion).** Let *S* be base-4 normal and *X* = *S* + *R*.

- If some ν ∈ 𝓛<sub>sym</sub>(*R*) has *h*<sub>∞</sub>(ν) < log(4/\|*A*\|), the digits outside *A* have positive upper frequency in *X*.
- If every ν does, they have positive lower frequency.
- With \|*A*\| = 3 and *A* = {1,2,3}: *h*<sub>∞</sub>(ν<sub>*R*</sub>) < log(4/3) forces digit 0.

*Proof.* Refine the subsequence so that the triple has a joint limit. If the frequency of the escape digits tends to 0, the *X*-marginal lives on *A*<sup>ℕ</sup>. The carry identity is a clopen condition on word triples, so it passes to the limit. Then apply Theorem 2.1. □

Since *h*<sub>∞</sub> ≤ *h*, Corollary 2.2 strictly contains Phase 51's strict Shannon criterion. For example, a Bernoulli remainder law (*p*, (1−*p*)/3, (1−*p*)/3, (1−*p*)/3) with 3/4 < *p* < *p*\* ≈ 0.9413 has *h*<sub>∞</sub> = −log *p* < log(4/3) ≤ *h*.

**Duality for conditional forms.** For criteria on *S* given *R*, the order of the Rényi family reverses. An avoiding window has, for each *v*, the *u*-support inside *V*<sub>*L*</sub> − *v*. Hence

```math
H_\infty(U\mid V)\le H_2(U\mid V)\le H(U\mid V)\le\log|V_L(A)| ,
```

and for these the Shannon form (Phase 52 C1′) is the weakest hypothesis. Weaker still is the support form, Phase 52 Paths 2 and 1. The per-digit rate (1/*L*) log\|*V*<sub>*L*</sub>(*A*)\| → log\|*A*\| is the same for every order and every *L*. So the carry-overlap lemma at any *L* changes *L*-dependent constants, not rates. For *A* = {1,2,3}, the protected fraction 1 − \|*V*<sub>*L*</sub>\|/4<sup>*L*</sup> = 1 − (3/4)<sup>*L*−1</sup> tends to 1.

### 2.3 Endpoint dichotomy by Rényi order

**Theorem 2.3.** Let *S* be base-4 normal and *A* = {1,2,3}.

- (i) *(α = ∞, attained on every fixed normal core by an explicit ergodic avoider.)* Put *R*<sub>0</sub> = ∑<sub>*i*</sub> [*s*<sub>*i*</sub> = 0] 4<sup>−*i*</sup>. Then *X*<sub>0</sub> = *S* + *R*<sub>0</sub> has digits *s*<sub>*i*</sub> + [*s*<sub>*i*</sub> = 0] ∈ {1,2,3}, without carries. The *R*<sub>0</sub>-digit process is generic for Bernoulli(3/4, 1/4) on {0,1}. Hence *h*<sub>∞</sub>(*R*<sub>0</sub>) = log(4/3) **exactly**, *h*<sub>2</sub>(*R*<sub>0</sub>) = log(8/5) and *h*(*R*<sub>0</sub>) = log 4 − (3/4) log 3. So the closed min-entropy criterion is false.
- (ii) *(1 < α < ∞, attained by an avoiding joint-law mixture.)* Let Λ<sub>*L*</sub> be the shift-invariant zero-avoiding joining of (*S*, *R*<sub>*L*</sub>, *X*<sub>*L*</sub>) from the Phase 50 Theorem C block-code avoider, with uniform core marginal and remainder marginal ρ<sub>*L*</sub>. Fix weights *w*<sub>*L*</sub> > 0 with ∑ *w*<sub>*L*</sub> = 1, and set the mixed avoiding joining Λ = ∑ *w*<sub>*L*</sub> Λ<sub>*L*</sub>, whose remainder marginal is ν = ∑ *w*<sub>*L*</sub> ρ<sub>*L*</sub>. Then Λ has uniform *S*-marginal, satisfies the carry identity a.s., and has *X*-marginal supported on {1,2,3}<sup>ℕ</sup>, while for **every** α ∈ (1, ∞], *h*<sub>α</sub>(ν) = log(4/3) **exactly** (and *h*(ν) = ∑ *w*<sub>*L*</sub> *h*(ρ<sub>*L*</sub>) > log(4/3)). Consequently, at the level of shift-invariant avoiding joinings (Theorem 2.1 / Corollary 2.2), no closed Rényi criterion *h*<sub>α</sub>(ν<sub>*R*</sub>) ≤ log(4/3) holds for any α > 1. *(Note on fixed-core realization: realizing the non-ergodic joining Λ as a unique all-prefix empirical limit for a single fixed normal core S is not achieved by proportional dyadic superblocks—whose intermediate sub-segments drift toward individual components ρ<sub>L</sub>—but can be approached via the generic-joining lifting theorem of Conze, Downarowicz and Serafin [arXiv:1503.03286, Theorem 2.10], External input, applied to the (*S*, *Y*) joining and pushed forward to *R* = *Y* − *S*.)*
- (iii) *(α = 1.)* The closed endpoint holds (Phase 51 Theorem 2.4), and orders 0 ≤ α < 1 inherit the closed endpoint via *h*<sub>α</sub> ≥ *h*<sub>1</sub>. In (ii), *h*(ν) = ∑ *w*<sub>*L*</sub> *h*(ρ<sub>*L*</sub>) > log(4/3).

*Proof.* (i) The digits are explicit, and the *R*<sub>0</sub>-digits are the zero indicators of a normal sequence. The heaviest *L*-word is 0<sup>*L*</sup>, with mass (3/4)<sup>*L*</sup>. The collision mass per digit is 9/16 + 1/16 = 5/8.

(ii) Since each Λ<sub>*L*</sub> is shift-invariant, has uniform Bernoulli *S*-marginal, satisfies the carry identity Λ<sub>*L*</sub>-a.s., and has *X*-marginal supported on {1,2,3}<sup>ℕ</sup>, the convex combination Λ = ∑ *w*<sub>*L*</sub> Λ<sub>*L*</sub> inherits all four properties, with remainder marginal ν = ∑ *w*<sub>*L*</sub> ρ<sub>*L*</sub>. For every *L* and every *k*-word *v*, the cylinder inequality ν[*v*] ≥ *w*<sub>*L*</sub> ρ<sub>*L*</sub>[*v*] gives, for every fixed α ∈ (1, ∞),
\[
 \frac{1}{(1-\alpha)k}\log\sum_{|v|=k}\nu[v]^\alpha
 \;\le\;
 \frac{1}{(1-\alpha)k}\log\sum_{|v|=k}\rho_L[v]^\alpha + \frac{\alpha}{(\alpha-1)k}\log\frac{1}{w_L},
\]
and similarly for α = ∞ via max ν[*v*] ≥ *w*<sub>*L*</sub> max ρ<sub>*L*</sub>[*v*]. Sending *k* → ∞ gives *h*<sub>α</sub>(ν) ≤ *h*<sub>α</sub>(ρ<sub>*L*</sub>) ≤ *h*(ρ<sub>*L*</sub>) for every *L*. Phase 51 Theorem 2.8(i) gives *h*(ρ<sub>*L*</sub>) ≤ log(4/3) + *L*<sup>−1</sup> log(2*L* log 4 + 1) → log(4/3), so *h*<sub>α</sub>(ν) ≤ log(4/3). The reverse inequality *h*<sub>α</sub>(ν) ≥ log(4/3) is Theorem 2.1, which applies to non-ergodic avoiding joinings.

(iii) Shannon entropy is affine on countable mixtures, so *h*(ν) = ∑ *w*<sub>*L*</sub> *h*(ρ<sub>*L*</sub>) > log(4/3), whereas every α > 1 satisfies *h*<sub>α</sub>(ν) ≤ inf<sub>*L*</sub> *h*<sub>α</sub>(ρ<sub>*L*</sub>) = log(4/3) by the cylinder inequality above. That is why among orders α ≥ 1 only α = 1 retains a closed endpoint. □

So no Rényi order with α > 1, collision entropy included, gives a closed criterion stronger than the strict one. Among hypotheses on *R* alone with α ≥ 1, min-entropy gives the weakest *strict* criterion, and Shannon gives the only *closed* one.

### 2.4 Exact single-digit bias thresholds

**Lemma 2.4 (injection, e = 0).** Let *s*, *r* be digit strings, and let *x* be the digits of *s* + *r* on positions 1..*B*+1, with any carry entering from below. Then

```math
\#\{i\le B: s_i=0\}\ \le\ \#\{i\le B+1: r_i\ne 0\}+2\,\#\{i\le B+1: x_i=0\}.
```

In particular, a zero-free block has at least as many nonzero *R*-digits as *S* has zeros.

*Proof.* Let *s*<sub>*i*</sub> = 0. Then *x*<sub>*i*</sub> = (*r*<sub>*i*</sub> + *c*<sub>*i*+1</sub>) mod 4. Charge *i* as follows:

- to *r*<sub>*i*</sub>, if *r*<sub>*i*</sub> ≠ 0;
- to the zero *x*<sub>*i*</sub>, if *r*<sub>*i*</sub> = 0 and *c*<sub>*i*+1</sub> = 0;
- to position *i*+1, if *r*<sub>*i*</sub> = 0 and *c*<sub>*i*+1</sub> = 1.

In the last case *s*<sub>*i*+1</sub> + *r*<sub>*i*+1</sub> + *c*<sub>*i*+2</sub> ≥ 4. If *r*<sub>*i*+1</sub> = 0, this forces *s*<sub>*i*+1</sub> = 3, *c*<sub>*i*+2</sub> = 1 and *x*<sub>*i*+1</sub> = 0. So position *i*+1 carries a nonzero *r* or a zero of *x*.

A nonzero *r*<sub>*j*</sub> receives two charges only if *s*<sub>*j*</sub> = 0 and *c*<sub>*j*</sub> = 1. That needs *r*<sub>*j*</sub> + *c*<sub>*j*+1</sub> ≥ 4, so *r*<sub>*j*</sub> = 3, *c*<sub>*j*+1</sub> = 1 and *x*<sub>*j*</sub> = 0, which a zero of *x* absorbs. □

**Finite certificate.** Exhaustive over all 131,072 triples (*s*, *r*, carry-in) with *B* + 1 = 4.

**Theorem 2.5 (exact bias thresholds).** Let *S* be base-4 normal, *A* ⊂ {0,1,2,3} with \|*A*\| ∈ {2, 3}, and *e* a digit. Define β<sub>*e*</sub>(*A*) as the supremum of the upper frequency of digit *e* in *R* over all reals *R* with *S* + *R* ∈ *A*<sup>ℕ</sup> eventually. Then β<sub>*e*</sub>(*A*) = 1 − *c*<sub>*e*</sub>(*A*). Here *c*<sub>*e*</sub>(*A*) is the stationary mean cost of the dynamic programme of §2.4.1 below, and the values are:

| *A* | β<sub>0</sub> | β<sub>1</sub> | β<sub>2</sub> | β<sub>3</sub> |
|---|---|---|---|---|
| {1,2,3} and {0,1,2} | 3/4 | 4/5 | 4/5 | 3/4 |
| {0,1,3} | 13/16 | 13/16 | 3/4 | 13/16 |
| {0,2,3} | 13/16 | 3/4 | 13/16 | 13/16 |
| {0,1}, {1,2}, {2,3} | 1/2 | 9/16 | 9/16 | 1/2 |
| {0,2}, {1,3} | 3/5 | 3/5 | 3/5 | 3/5 |
| {0,3} | 5/8 | 7/12 | 7/12 | 5/8 |

Consequences:

- **Zero avoidance.** If some digit of *R* has upper frequency > 4/5, or digit 0 or 3 has upper frequency > 3/4, then *X* has infinitely many zeros. For *e* = 0, Lemma 2.4 gives **upper** zero density of *X* ≥ (upper *f*<sub>0</sub>(*R*) − 3/4)/2, and **lower** zero density of *X* ≥ (lower *f*<sub>0</sub>(*R*) − 3/4)/2 (requiring a lower or limiting frequency of 0 in *R* for the lower-density conclusion).
- **Third recurrent digit.** If some digit *e* of *R* has upper frequency above 5/8, 3/5, 3/5, 5/8 (for *e* = 0..3), then for every pair *A* the digits of *X* outside *A* recur, so T3 holds for *X*.

#### 2.4.1 Proof of Theorem 2.5

Process the digits right to left. The state is the carry *c* ∈ {0, 1} entering a position. A move picks *r* with (*s* + *r* + *c*) mod 4 ∈ *A*. It costs [*r* ≠ *e*] and emits the carry *c*′ = [*s* + *r* + *c* ≥ 4]. The real addition of *S* and *R* is exactly this recursion, because carries are the floors of tail sums (Phase 52 Theorem 2.1).

Let *F*<sub>*i*</sub>(*c*′) be the minimal cost of positions *i*..*N* that emit *c*′. The normalized difference *F*<sub>*i*</sub>(1) − *F*<sub>*i*</sub>(0) evolves as a Markov chain driven by *s*<sub>*i*</sub>. The verifier lumps all differences > *K* = 4, together with "state unreachable", into one class on each side where this is exact. Lumpability is verified by:

- the affine-breakpoint check: *G*(*c*′) = min(α<sub>*c*′</sub>, *D* + β<sub>*c*′</sub>) is constant or increasing for *D* ≥ *K* + 1;
- explicit agreement at *D* = *K*+1, *K*+2, *K*+9, *K*+40 and at "unreachable".

The lumped chain has 3–11 reachable states. It has a unique stationary law (full-rank system) and a synchronizing word (length 1 or 2).

*Lower bound.* The restriction of an admissible *R* to a block of length *B* is admissible for that block with free boundary carries. So the cost over [1, *N*] is at least the sum of the block minima *m*<sub>*B*</sub>. Aligned *B*-blocks of a normal sequence are uniform (Pillai), so the liminf of cost/*N* is at least E*m*<sub>*B*</sub>/*B*. The chain is ergodic, so E*m*<sub>*B*</sub>/*B* → *c*<sub>*e*</sub>(*A*).

*Attainment.* Run the right-to-left programme on the infinite string. The synchronizing word makes the lumped state at position *i* a function of *s*<sub>*i*</sub>, …, *s*<sub>*i*+*T*</sub>, where *T* is the a.s. finite time to the next synchronizing occurrence. Then backtrack left to right with a fixed tie-break. The lumped state suffices for every decision, by the breakpoint check. Normality of *S* makes the average cost converge to the stationary mean. For *e* = 0 the code *R*<sub>0</sub> attains 3/4 explicitly. □

**Finite certificates.**

- The DP agrees with brute force on all 3,360 blocks of length ≤ 3, for all (*A*, *e*).
- On positions 1..4000 of the actual α<sub>2,3</sub>, the verifier builds an explicit DP-optimal *R* for each of the 40 pairs (*A*, *e*) and checks *S* + *R* ∈ *A* digitwise there. For *A* = {1,2,3}, the frequencies of *e* = 0..3 are 2996, 3187, 3208, 3007 out of 4000, against 3/4, 4/5, 4/5, 3/4.

These are finite measurements.

**Scope.** Bias hypotheses and entropy hypotheses are incomparable. *R*<sub>0</sub> has *f*<sub>0</sub> = 3/4 and *h* = log 4 − (3/4) log 3 > log(4/3). Heuristically the actual *R* is normal, with *f*<sub>*e*</sub> = 1/4 and *h*<sub>∞</sub> = log 4, so none of these criteria is expected to apply to it. This is the `BA-227` translation neutrality: β<sub>*e*</sub>(*A*) is a property of the set of *A*-tails minus *S*, not of the actual *R*.

## 3. The third recurrent digit: two-digit tails

### 3.1 Threshold log 2, attained for every Rényi order

**Lemma 3.1 (Fourier zeros).** For every pair *A* = {*a*, *b*}, κ<sub>*A*</sub> = π<sub>\*</sub>(uniform Bernoulli on *A*<sup>ℕ</sup>) has κ̂<sub>*A*</sub>(*h*) = 0 for some *h* ∈ {1, 2, 3}. Hence Phase 51 Lemma 2.2, the Fourier nonvanishing behind the closed endpoint, fails for every 2-set.

*Proof.* κ̂<sub>*A*</sub>(*h*) = ∏<sub>*k*</sub> φ(*h*/4<sup>*k*</sup>) with φ(*t*) = (e(*at*) + e(*bt*))/2. The factor *k* = 1 vanishes when (*b* − *a*)*h* ≡ 2 mod 4. Take *h* = 2 if *b* − *a* is odd and *h* = 1 if *b* − *a* = 2. □

**Theorem 3.2 (two-digit endpoint).** Let *S* be base-4 normal and *A* any pair.

- (a) *Strict criterion.* If some ν ∈ 𝓛<sub>sym</sub>(*R*) has *h*<sub>∞</sub>(ν) < log 2, the digits outside *A* have positive upper frequency in *X*. The same holds for *h*<sub>α</sub> with α ≥ 1, and in particular for Dim<sub>FS</sub>(*R*; 4) < 1/2, or for mutual information *i*(λ) < log 2. "Every ν" gives positive lower frequency. If this holds for all six pairs at once, T3 follows for *X*.
- (b) *The closed version fails for every order.* There is *R*, a finitary factor of *S*, with:
  - every digit of *S* + *R* in *A* (from position 1);
  - *R* ≡ −*Z* mod 1, where *Z* has digits in *B* ∈ {{0,1}, {0,2}};
  - *R*'s digits in a 2-letter set;
  - a unique limit law, uniform Bernoulli on two letters, so that *h*<sub>α</sub>(*R*) = log 2 for every α ∈ [0, ∞] and Dim<sub>FS</sub>(*R*; 4) = dim<sub>FS</sub>(*R*; 4) = 1/2;
  - *i*(λ) = *h*(*R*) = log 2.

*Proof.* (a) Use Theorem 2.1 with \|*A*\| = 2, and for mutual information use *i* ≥ log 4 − *h*(κ) ≥ log 2.

(b) Choose *B* with *D* = *A* + *B* a complete residue system mod 4 and \|*D*\| = 4. The verifier uses *B* = {0,2} for {0,1}, {0,3}, {1,2}, {2,3} and *B* = {0,1} for {0,2}, {1,3}. Write each digit of *S* in the digit set *D* with a borrow *e*<sub>*i*</sub> ∈ {0, 1}:

```math
d_i=s_i-e_{i+1}+4e_i\in D ,\qquad \sum_i d_i4^{-i}=S+e_1 .
```

For each (*s*, *e*<sub>*i*+1</sub>) there is exactly one admissible (*d*, *e*<sub>*i*</sub>), because *D* is a complete residue system lying in [0, 5]. At least one *S*-digit forces *e*<sub>*i*</sub> whatever *e*<sub>*i*+1</sub> is (digit 3 for {0,3}; three digits for the other pairs). Each borrow is therefore determined by the digits up to the next forcing digit, a finite lookahead. Split *d*<sub>*i*</sub> = *x*<sub>*i*</sub> + *z*<sub>*i*</sub> uniquely with *x*<sub>*i*</sub> ∈ *A* and *z*<sub>*i*</sub> ∈ *B*. Then *S* + *e*<sub>1</sub> = *X* + *Z*, so *R* := *X* − *S* = *e*<sub>1</sub> − *Z*.

*Law.* The map *s* ↦ *d* is Leb-a.e. defined and injective, since the real ∑*d*<sub>*i*</sub>4<sup>−*i*</sup> recovers *S* mod 1. So the push-forward of uniform Bernoulli is a shift-invariant measure of entropy log 4 on *D*<sup>ℕ</sup>. That measure must be uniform Bernoulli, by uniqueness of the maximal-entropy measure (External input). Normality of *S* plus finite lookahead (truncate at *K* digits; the exceptional mass is ≤ (3/4)<sup>*K*</sup> or smaller) makes the *d*-sequence generic. Hence the *z*-digits are iid uniform on *B*, and *R* ≡ −*Z* has digits 3 − *z*<sub>*i*</sub>, a 2-letter alphabet.

Since *R* is a function of *S*, *h*(*S*, *R*) = log 4 and *i*(λ) = *h*(*R*) = log 2. □

**Finite certificate.** For all six pairs and 20,000 digits of the actual α<sub>2,3</sub>, the verifier checks:

- the exact integer identity *S*<sub>*D*</sub> + *e*<sub>1</sub>4<sup>*D*</sup> = *X*<sub>*D*</sub> + *Z*<sub>*D*</sub>;
- that every digit of *X* lies in *A*;
- that the *R*-digits are {1,3} or {2,3};
- balanced digit counts, for example (10,048; 9,950) for *A* = {0,1}.

**Reading.** The answer to "how much relaxation does a third digit buy" is exact. The threshold increases in dimension by a factor of about 2.41, from log<sub>4</sub>(4/3) ≈ 0.2075 to 1/2, and the endpoint becomes **open** for every order, Shannon included. That contrasts with the closed Shannon endpoint for one digit. Fourier zeros of κ<sub>*A*</sub> allow a remainder of entropy exactly log 2 to complete *X* to Lebesgue.

### 3.2 Pair carry overlap and window tests

**Theorem 3.3.** For every *L* ≥ 1:

| pair | \|*V*<sub>*L*</sub>(*A*)\| | protected at *L* = 1 | protected at *L* = 2 |
|---|---|---|---|
| {0,1}, {1,2}, {2,3} (adjacent) | 3·2<sup>*L*−1</sup> | 1 | 10 |
| {0,2}, {1,3} | 2<sup>*L*+1</sup> | 0 | 8 |
| {0,3} | 2<sup>*L*+1</sup> − 1 | 1 | 9 |

If (*u*<sub>*k*</sub> + *v*<sub>*k*</sub>) mod 4<sup>*L*</sup> ∉ *V*<sub>*L*</sub>(*A*), then *X* has a digit outside *A* in positions *k*+1..*k*+*L*. The window criterion C1′(*A*) reads: *H*<sub>*J*</sub>(*u* ∣ *v*) > log\|*V*<sub>*L*</sub>(*A*)\|, or ∑<sub>*v*</sub>*p*(*v*)∑<sub>*u*</sub>*p*(*u*∣*v*)<sup>2</sup> < 1/\|*V*<sub>*L*</sub>(*A*)\|. Either one forces a digit outside *A* in *J* + [1, *L*].

*Proof.* Take *w* ∈ *A*<sup>*L*</sup>. Then *w* − 1 stays in *A*<sup>*L*</sup> exactly when the last digit can be lowered inside *A*, which happens for adjacent pairs with last digit *a* + 1. Otherwise the borrow produces a new word. Subtracting 1 is injective. The count follows: 2<sup>*L*</sup> + 2<sup>*L*−1</sup> for adjacent pairs, 2·2<sup>*L*</sup> for gap 2, and 2·2<sup>*L*</sup> − 1 for {0,3}, where 0…0 − 1 ≡ 3…3 ∈ *A*<sup>*L*</sup>. Protection and C1′(*A*) follow word for word from the proofs of Phase 52 Theorems 2.1(4) and 4.1. □

At *L* = 1, the protected residues are the *s* ∉ *A* ∪ (*A* − 1): *s* ≡ 3 for {1,2}, 2 for {0,1}, 1 for {0,3}, 0 for {2,3}, and none for {0,2}, {1,3}. So a single digit pair (*s*<sub>*k*</sub>, *r*<sub>*k*</sub>) can certify an escape. That is the "dramatically easier" test asked for: **half or more of the 16 two-digit residues are protected** for every pair, against 4 of 16 for zero avoidance.

**Finite certificate (actual ln 2, cleared Stoneham windows *m* = 3..9).** The log<sub>2</sub> margins of C1′(*A*) are as follows.

- At *L* = 1 the criterion holds for {1,2} and {0,3} on **every** window from *m* = 3 (*N* = 25) on.
- At *L* = 2 it holds for {1,2}, {0,3} and {0,2} from *m* = 5 on.
- At *m* = 9 the margins are +8163 (*L* = 1) and +27683 (*L* = 2) for {1,2}.

Every pair avoider of Theorem 3.2(b) fails, as it must. These are finite measurements. Every window of ln 2 visibly contains all four digits anyway.

### 3.3 Barrier: what the relaxation does not buy

1. *Translation neutrality is unchanged.* For fixed *S*, a property 𝒫 of *R* forces T3 exactly when 𝒫 misses ∪<sub>*A*</sub>(𝒜<sub>*A*</sub> − *S*), where 𝒜<sub>*A*</sub> is the set of reals with eventual tail in *A*<sup>ℕ</sup>. That union has Hausdorff dimension 1/2. It is a smaller exceptional set than 𝒜<sub>0</sub> − *S* (dimension log<sub>4</sub> 3), but it is still non-empty and contains normal remainders (iid {*a*, *b*}-avoiders independent of *S*; Phase 50 Lemma 2.2 argument). So no marginal property of *R* forces T3 unless it fails for those remainders.
2. *The actual R is not reached.* Heuristically *h*(*R*) = log 4 and *f*<sub>*e*</sub>(*R*) = 1/4. Thresholds of 1/2 in dimension, 5/8 in bias and log 2 in min-entropy are as far out of reach as 0.2075, 4/5 and log(4/3). The pointwise *L* = 1 protected shift at unbounded *k* already implies the escape it certifies. The window forms need a joint (*S*, *R*) law on infinitely many windows, exactly as for `OB-12`.
3. *The Taylor-subsum barrier.* Phase 51 Theorem 3.2 used the gap lemma with τ(*K*′) = 8/7 and τ(*C*) ≥ 7/8. A pair Cantor set has τ(*C*<sub>*ab*</sub>) = 1/2 (for *C*<sub>01</sub>: bridges of length 1/12 against a gap of 1/6, and the same ratio at every level and for every pair). In its natural presentation the subsum set has bridge/gap ratio < 1 at the recurring levels *n* = 3<sup>*k*</sup> − 1; at *n* = 80 the verifier bounds it rigorously by 0.9308. So τ<sub>1</sub>τ<sub>2</sub> < 1, and the gap lemma gives **no** infinite barrier for pairs. Whether a positive subsum over a subset of *E*<sub>0</sub> with the exact head can have a 2-digit tail is therefore **Open**. Heuristically it can: dim *C* + dim *C*<sub>*ab*</sub> = 3/2 > 1.

**Finite certificate (Taylor subsums with 2-digit tails).** For each of the six pairs, a deterministic depth-first search over *E*<sub>0</sub> ∩ (40, 1920] finds a finite *G* with 903–1007 indices and 0–3 backtracks. For each, the subsum

```math
R''=\sum_{n\in E_0,\ n\le 40}\frac{1}{n2^n}+\sum_{n\in G}\frac{1}{n2^n}
```

has *S* + *R*″ with every base-4 digit at positions 25..900 in *A*. The verifier recomputes this from the exact rational subsum and an independent enclosure of α<sub>2,3</sub>. Each such sum shares 23 leading digits with ln 2. So "positive Taylor subsum with the exact head through 40" does not force a third digit on positions 25..900.

## 4. Alternative finite decompositions of ln 2

### 4.1 What is lost when passing from components to their sum

Write ln 2 = *A*<sub>1</sub> + ⋯ + *A*<sub>*k*−1</sub> + *R* with each *A*<sub>*j*</sub> a positive Taylor subsum. Examples are the primary-prime rays *S*<sub>*p*</sub> = α<sub>2,*p*</sub>, normal by Stoneham and Bailey–Crandall (External input), or the 3-adic rays *U*<sub>*q*</sub> of Phase 51 §4.1.

**Proposition 4.1 (k-summand carry overlap).** For *k* reals, the *L*-word of the sum is (∑ *u*<sub>*j*</sub> + *c*) mod 4<sup>*L*</sup> with *c* ∈ {0, …, *k* − 1}. A shift is certified only when *s* + *c* ∉ *W*<sub>*L*</sub> for all such *c*. Write *P*<sub>*L*</sub><sup>(*k*)</sup> for the set of those *s*. Then

```math
|P_L^{(1)}|=4^L-3^L,\qquad |P_L^{(2)}|=4^L-4\cdot3^{L-1},
```

and the verifier checks that \|*P*<sub>*L*</sub><sup>(*k*)</sup>\| = 4<sup>*L*</sup> − 4·3<sup>*L*−1</sup> − (*k* − 2)3<sup>*L*−2</sup> for 2 ≤ *k* ≤ 6 and 2 ≤ *L* ≤ 6 (Finite certificate). At *L* = 2 the counts are 7, 4, 3, 2, 1, 0 for *k* = 1..6.

The inter-component carry *c*<sub>12</sub> = [{4<sup>*L*</sup>(*A*<sub>1</sub>)<sub>*n*</sub>} + {4<sup>*L*</sup>(*A*<sub>2</sub>)<sub>*n*</sub>} ≥ 1] is a function of the *joint* law of the low-order tails of the components. Given simultaneously observed component words, this inter-component carry is the exact missing statistic needed to determine the word of the sum (given only separate marginal laws, the coupling between component words is also missing). Splitting therefore shrinks the protected set at every fixed *L* (strictly until it becomes empty), and the asymptotic threshold log(4/3) is unchanged (Phase 51 Theorem 3.8(a)). Phase 51 Theorem 3.8(b) shows that joint normality of *R* with every proper subfamily is worthless. The sum's word law lives on the diagonal Fourier family.

### 4.2 Shared cleared windows of α<sub>2,3</sub> and α<sub>2,5</sub>

**Lemma 4.2 (exact joint clock).** Let *p* be an odd prime and suppose *p*<sup>*m*</sup> ≤ 2*n* ≤ *p*<sup>*m*+1</sup> − 5. Put

```math
y_n\equiv\sum_{i=1}^m p^{m-i}\,2^{2n-p^i}\pmod{p^m},
```

which is a unit mod *p*. Then the 2-word of α<sub>2,*p*</sub> at shift *n* is ⌊16*y*<sub>*n*</sub>/*p*<sup>*m*</sup>⌋, and *y*<sub>*n*+1</sub> ≡ 4*y*<sub>*n*</sub>. On a **shared window**, where both conditions hold for (3, *m*) and (5, *k*), the pair of words is a function of the single residue 4<sup>*n*</sup> mod *Q*, *Q* = 3<sup>*m*</sup>5<sup>*k*</sup>. That residue has period ord<sub>*Q*</sub>(4) = 2*Q*/15.

*Proof.* The terms with *p*<sup>*i*</sup> ≤ 2*n* contribute (2<sup>2*n*−*p*<sup>*i*</sup></sup> mod *p*<sup>*i*</sup>)/*p*<sup>*i*</sup> mod 1. The tail is less than 2<sup>−4</sup>/*p*<sup>*m*+1</sup>, and 16*y*<sub>*n*</sub>/*p*<sup>*m*</sup> lies at least 1/*p*<sup>*m*</sup> below the next integer. For the period:

- 4 = 1 + 3 gives ord<sub>3<sup>*m*</sup></sub>(4) = 3<sup>*m*−1</sup>;
- 4<sup>2</sup> = 1 + 3·5 with *v*<sub>5</sub> = 1 gives ord<sub>5<sup>*k*</sup></sub>(4) = 2·5<sup>*k*−1</sup>;
- the order mod *Q* is the lcm, 2·3<sup>*m*−1</sup>5<sup>*k*−1</sup> = 2*Q*/15. □

**Proposition 4.3 (square-root barrier).** Every shared window has *N* ≤ 2√*Q* shifts. It therefore sees at most a fraction 15/√*Q* of the joint period. The first-order linearization bound of W2-Ex-Log (4) transferred to modulus *Q* is *O*(√*Q* log *Q*). That is trivial on shared windows, so no joint equidistribution of the two clocks follows from it.

*Proof.* Put *a* = 3<sup>*m*</sup> and *b* = 5<sup>*k*</sup>. Then *N* < (min(3*a*, 5*b*) − max(*a*, *b*))/2. With *t* = *b*/*a* ≥ 1 the ratio *N*/√(*ab*) is at most (3 − *t*)/(2√*t*) ≤ 1. With *t* = *a*/*b* ∈ [1, 5] it is at most (5 − *t*)/(2√*t*) ≤ 2.

For the transfer: the linear-in-*y* step needs blocks of length *L* = lcm(3<sup>*j*−1</sup>, 2·5<sup>*j*′−1</sup>) ≍ √*Q*. This leaves *N*/*L* = *O*(1) terms in the geometric sum. □

So **joint** normality of (α<sub>2,3</sub>, α<sub>2,5</sub>) is not reachable by the first-order method on shared windows. Within this Wave I lane, joint normality is not yet discharged (Phase 51 Theorem 3.9 requires *global* joint normality—all word lengths and length-weighted all-prefix averages—while an additive split *X* = *A*<sub>1</sub> + *A*<sub>2</sub> + *R* uses Phase 51 Theorem 3.8). A degree-*r* expansion (*r* ≥ 4) of (1 + 3<sup>*j*</sup>*b*)<sup>*y*</sup> and (1 + 5<sup>*j*′</sup>*b*′)<sup>*y*</sup> with *j* ≈ *m*/*r* leaves *Y* ≈ *Q*<sup>1/2−1/*r*</sup> inner terms, putting multi-difference Weyl cancellation in range. That is item (d), **Open** in this lane (and subsequently proved via two multiplicative differences in Wave II `W2-Ex-Log`).

**Finite certificate.** On 29,495 shared-shift incidences (all shared windows with *m* ≤ 9, *k* ≤ 6 inside the certified range), the verifier checks the clock words against the certified digits of α<sub>2,3</sub> and α<sub>2,5</sub>. It checks *N*<sup>2</sup> ≤ 4*Q* on every window, and ord<sub>*Q*</sub>(4) = 2*Q*/15 for *m* ≤ 5, *k* ≤ 4. On the largest windows all 256 joint cells are occupied, with normalized collision 1.05 (*m* = 8, *k* = 5, *N* = 4530) and 1.01 (*m* = 9, *k* = 6, *N* = 19681), against 1 for uniform. That is a finite measurement only.

### 4.3 Thickness of ray-partition remainders

For the three-ray split ln 2 = *S*<sub>3</sub> + *S*<sub>5</sub> + *S*<sub>7</sub> + *R*<sub>357</sub>, the remainder index set omits all powers of 3, 5 and 7. All omitted indices are odd, so no two consecutive indices are omitted. Near-coincidences such as 25 and 27 depress the Newhouse ratio at small *n*: min *r*<sub>*n*</sub>/*a*<sub>*n*</sub> on (3, 40] is 0.2094 at *n* = 4, below 7/15. On (40, 400] it is 0.4709 at *n* = 48 (omitted index 49), which is ≥ 7/15 (Finite certificate, with a rigorous tail bound for the dip). So the thickness hypothesis of the Phase 51 gap-lemma barrier holds on this range beyond the head. The infinite transfer is **Conditional** on two things: an analytic tail estimate (powers of 3, 5 and 7 stay separated; finitely many near-coincidences for each gap, by Pillai-type finiteness as External input) and a new linking certificate for the core *S*<sub>3</sub> + *S*<sub>5</sub> + *S*<sub>7</sub>.

**Finite certificate.** A deterministic DFS over *E*<sub>357</sub> ∩ (40, 1920] finds a finite *G* (926 indices, 0 backtracks). With it, *S*<sub>3</sub> + *S*<sub>5</sub> + *S*<sub>7</sub> + (head through 40) + ∑<sub>*G*</sub> has **no digit 0** at positions 25..900, and it shares 23 leading digits with ln 2. Marginal normality of three explicit rays, plus the Taylor shape and head of the fourth component, does not force a zero on this range.

## 5. Frontier

- **(L2-V1)** T3 for ln 2: at least three recurrent base-4 digits. **Open.** It is incomparable with `OB-12`. It follows from C1′(*A*) at *L* = 2 on infinitely many windows for every pair (at *L* = 1 for the four non-alternating pairs, since {0,2} and {1,3} have zero protected residues at *L* = 1), or from the bias and dimension criteria of Theorem 3.2 / Theorem 2.5, none of which is expected to hold for the actual *R*.
- **(L2-V2)** Joint equidistribution of all word lengths of the α<sub>2,3</sub> × α<sub>2,5</sub> clocks on length-weighted shared windows covering prefixes via a higher-order *p*-adic expansion (item (d)). **Open** in this lane (subsequently resolved in Wave II `W2-Ex-Log`, which also specializes Phase 18's theorem to discharge the global joint-core premise of Phase 51 Theorem 3.9).
- **(L2-V3)** Infinite Taylor-subsum barrier for 2-digit tails: no gap lemma applies. Also the analytic and linking parts of the three-ray barrier (§4.3). **Open / Conditional.**
- **(L2-V4)** Exact supremum of window *H*(*u* ∣ *v*) over zero-avoiders (Phase 52 L2-U3). Attaining log 12 would need, at a single position, the *X*-digit uniform on {1,2,3} with carry-in probabilities 3/4, 1/2, 1/4 given *x* = 1, 2, 3. Whether some joining with Lebesgue achieves this is **Open**.
- `OB-12` is unchanged and **Open**.

**Suggested registry text (suggestions only; this lane edits no registry, atlas, benchmark, README or Lean file).**

- *GF candidate.* "Word-capacity (min-entropy) bound for normal-plus-remainder decompositions, Rényi endpoint dichotomy (Shannon is the unique closed order), exact bias thresholds β<sub>*e*</sub>(*A*) (zero avoidance 3/4, 4/5, 4/5, 3/4), and the two-digit-tail threshold log 2 attained for every order." Evidence: Paper proof + Finite certificate.
- *BA candidate.* "Third-digit relaxation barrier: for all six pairs, a factor of the normal core with Dim<sub>FS</sub> = 1/2 completes it to an {*a*, *b*}-tail. The gap lemma fails for pair targets. Shared Stoneham windows of α<sub>2,3</sub>, α<sub>2,5</sub> satisfy *N* ≤ 2√*Q*, so first-order *p*-adic cancellation is trivial there." Evidence: Paper proof + Finite certificate.

## 6. Replay receipts

From the repository root (Windows host, CPython 3.13.13):

```
python -I -B    scripts/phase53_l2_log2_info_opus.py
python -I -B -O scripts/phase53_l2_log2_info_opus.py
```

Both runs exit 0 in about 13 s with empty stderr. Each prints 112 lines (9,717 bytes, ASCII, LF line endings) ending `ALL CHECKS PASSED: 480696 checks`, and `cmp` reports the two outputs byte-identical.

- Script SHA-256: `4e4fa853c7d3fe012f8edc464c52ff9c1b735b661dad6d113c20828cc44115f9`
- Stdout SHA-256 (both modes): `f82f6479f73ba1b4bb67dff358496b890391906c18bcdc855215b42da8169237`

The verifier's sections are:

- **A.** 59,296-bit enclosures and 29,600 certified digits each of ln 2, *S*<sub>3</sub>, *S*<sub>5</sub>, *S*<sub>7</sub>, *R*.
- **B.** \|*V*<sub>*L*</sub>(*A*)\| formulas, capacity inequalities, the zero-filling code.
- **C.** Lumped DP chains for all 40 pairs (*A*, *e*), with lumpability, uniqueness and synchronization; brute-force agreement; the injection lemma; explicit DP-optimal remainders on the actual *S*.
- **D.** Pair transducers, Fourier zeros, C1′(*A*) on ln 2 windows.
- **E.** Taylor-subsum DFS for six pairs and the three-ray split; thickness ratios; the pair thickness product.
- **F.** Shared-window clock identities, *N*<sup>2</sup> ≤ 4*Q*, ord<sub>*Q*</sub>(4).
- **G.** *k*-summand protected counts.
- **H.** AST self-audit: assert 0, float or complex literals 0, `float()` 0, true divisions 0, banned imports 0.

All digit counts are finite measurements only. This lane changed no benchmark status, ran no Lean build and did not use Hail. Self-review only; cross-model review, if performed, is not independent human peer review.
