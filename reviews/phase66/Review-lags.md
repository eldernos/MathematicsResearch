# Review: exceptional lengths for words with a global match ceiling (proposed lemma)

**Role.** Review sub-agent (Claude Opus 5.5), Phase 66, R1/R2 support. Standalone file. No repository edits, commits or delegates.
**Evidence label for everything below.** *Paper proof (proposed)*. This is internal cross-model AI review, not independent human peer review. The finite checks in §6 are sanity checks only.

## 0. Verdict

**The claim holds, with the constant 2.** Let *F* be nondecreasing with 16·*F*(⌈17*T*/16⌉) < *T*, and let 0 ≤ *K* ≤ *T*/16. Then at most **2(*K* + *F*(⌈17*T*/16⌉) + 1)** lengths *n* have a witness *i* < *j* with *T* ≤ *j* < 17*T*/16 and *j* − *K* ≤ *n* ≤ *L*(*i*,*j*). The count includes every offset *i* ≥ 0, including *i* = 0 and overlapping copies.

The proposed argument is **correct in outline but needs four repairs** (§3):
- (R1) In the short case, use the maximal run and apply the ceiling at that run's own leftmost pair. Applying it at the witness is not enough.
- (R2) Handle lags that are not primitive.
- (R3) Use the endpoint bound *b* ≤ *j*₂ − min(*p*₁, *p*₂) < 13*T*/16. The naive bound *b* < 7*T*/8 leaves zero slack and the contradiction then fails.
- (R4) The mixed short/long case does not need to be excluded. Each class is counted separately, which is where the factor 2 comes from.

**Main implication (§4).** Combined with Appendix A inequality (3), which is a paper input from a Padé bound, this gives the following for *e* in **every base *b* ≥ 2**:

```math
E_b(X,K) \ll_b (K+1+\log X)\,\log X \qquad \text{uniformly for } 0\le K\le X.
```

This needs no split at *i* ≤ *j*/10, no Appendix A4 / Theorem 1.2, and no even-base hypothesis. It is much stronger than the proposed bound (1) once *K* grows. In particular, *r*_*b*(*n*) > 2*n* + *g*(*n*) on a set of density one for every nondecreasing *g* with *g*(*X*) log *X* = *o*(*X*).

## 1. Setting and conventions

- **Word and match length.** *d*₁*d*₂… is any infinite word. For 0 ≤ *i* < *j*, *L*(*i*,*j*) is the largest ℓ with *d*_{*i*+*t*} = *d*_{*j*+*t*} for 1 ≤ *t* ≤ ℓ. *L* is assumed finite.
- **Lag.** *p* = *j* − *i*.
- **Ceiling hypothesis (H).** *L*(*i*,*j*) ≤ *j* + *F*(*j*) for **all** 0 ≤ *i* < *j*, with *F* ≥ 0 nondecreasing.
- **Witness.** A pair (*i*,*j*) is a *witness* when *T* ≤ *j* < 17*T*/16 and *L*(*i*,*j*) ≥ *j* − *K*.
- **Exceptional lengths.** The witnessed lengths are the set *N*_*T* of all *n* ≥ 1 with *j* − *K* ≤ *n* ≤ *L*(*i*,*j*) for some witness. If *L*(*i*,*j*) ≥ *n*, the length-*n* word repeats with second start *j*, so *r*(*n*) ≤ *n* + *j* ≤ 2*n* + *K*. Conversely, *r*(*n*) ≤ 2*n* + *K* gives a witness with *j* ≤ *n* + *K*.
- **Standing assumptions.** *K* ≤ *T*/16 and 16*F*(⌈17*T*/16⌉) < *T*. Write *F*\* = *F*(⌈17*T*/16⌉).

In this notation, the trivial bound is |*N*_*T*| ≤ *T*/16 + *K* + *F*\*.

## 2. Blind reconstruction

Split the witnesses by lag: **short** if *p* ≤ *T*/4, **long** if *p* > *T*/4.

### 2.1 Short lags form a single run

Take a short witness. Let *S* = *d*_{*i*+1} … *d*_{*j*+*L*}, which has period *p* and length *p* + *L*. Let *P* be the minimal period of *S*.

Since *L* ≥ *T* − *K* ≥ 15*T*/16 ≥ *P*, we have |*S*| ≥ *p* + *P*. By Fine–Wilf, gcd(*p*, *P*) is a period of *S*, so *P* divides *p*.

Let *R* = [*s*+1, *e*] be the maximal *P*-periodic run that contains *S*. The right end is exactly *e* = *j* + *L*. If *P*-periodicity reached position *j*+*L*+1, stepping back by *P* a total of *p*/*P* times would stay inside the run, because *j* + *L* + 1 − *p* = *i* + *L* + 1 > *s*. That gives *d*_{*j*+*L*+1} = *d*_{*i*+*L*+1}, which contradicts the maximality of *L*. **This settles the non-primitive lag case** (*p* a multiple of *P*).

Maximality of *R* gives *L*(*s*, *s*+*P*) = *e* − *s* − *P*. This is the run's **leftmost pair**, and possibly *s* = 0. Hypothesis (H) at this pair gives

```math
e - s - P \le s + P + F(s+P).
```

**Two short witnesses give the same run.** Each run *R*ₐ contains the positions [*i*ₐ+1, *e*ₐ]. Here *i*ₐ + 1 ≤ *j*ₐ < 17*T*/16 and *e*ₐ = *j*ₐ + *L*ₐ ≥ 2*T* − *K*. So the two runs share every position in [17*T*/16, 2*T* − *K*]. That is at least 7*T*/8 positions, which is more than *T*/2 ≥ *P*₁ + *P*₂ − gcd(*P*₁, *P*₂).

By Fine–Wilf, the common part has period *g* = gcd(*P*₁, *P*₂). A *P*₁-periodic run containing a block of length ≥ *P*₁ with period *g* dividing *P*₁ has period *g* everywhere. Minimality then gives *P*₁ = *g* = *P*₂. Two maximal runs with the same period that share at least *P* positions are the same run.

**Counting the short-class lengths.** Let *j*\* be the least second offset of a short witness. Then *j*\* ≥ *s* + *p* ≥ *s* + *P*. Every short witness lies in the one run *R* and has *L* = *e* − *j*, so its lengths lie in [*j* − *K*, *e* − *j*] ⊆ [*j*\* − *K*, *e* − *j*\*]. Now

```math
e - j^* \le e - s - P \le s + P + F(s+P) \le j^* + F(j^*).
```

So the short class contributes at most *K* + *F*\* + 1 lengths.

**What the proposal said.** "Extend *p*₁ until the second end by shifting back by *p*₂" is the inner step of the Fine–Wilf proof. It works only after passing to the maximal run. The ordering of the ends ("if the first ends earlier") turns out to be unnecessary, because *e*₁ = *e*₂.

### 2.2 Long lags lie on one diagonal

Take two long witnesses with *j*₁ ≤ *j*₂ and set Δ = *j*₂ − *j*₁ < *T*/16. For 1 ≤ *t* ≤ min(*L*₂, *L*₁ − Δ),

```math
d_{i_2+t} = d_{j_2+t} = d_{j_1+\Delta+t} = d_{i_1+\Delta+t}.
```

So positions *a* = min(*i*₁+Δ, *i*₂) and *b* = max(*i*₁+Δ, *i*₂) agree for at least

```math
\min(L_2,\ L_1-\Delta) \ \ge\ \min(j_2-K,\ 2j_1-j_2-K) \ \ge\ T-K-\Delta \ >\ \frac{7T}{8}.
```

**Endpoint check (repair R3).** Since *i*₁ + Δ = *j*₂ − *p*₁, we have *b* = *j*₂ − min(*p*₁, *p*₂) < 17*T*/16 − *T*/4 = 13*T*/16.

Suppose *a* < *b*. Then *L*(*a*,*b*) > 7*T*/8 > 13*T*/16 + *F*\* > *b* + *F*(*b*), which contradicts (H). The sharp form of the condition is min(*p*₁, *p*₂) > 2Δ + *K* + *F*(*b*), and the slack is *T*/16 − *F*\*.

**Wrong-but-tempting variant.** Bounding *b* < 13*T*/16 + Δ < 7*T*/8 is too weak. For example, take *T* = 1600, *K* = 100, Δ = 99. Then *T* − *K* − Δ = 1401 while *b* + *F* can reach 1399 + *F*. So "agree at least *T* − *K* − Δ, contradiction" holds **only with the correct bound on *b***.

**Consequence.** *i*₂ = *i*₁ + Δ, so every long witness has the same lag *p* and lies on one diagonal. Fix the witness with least *j*₁. Its match covers diagonal steps 1, …, *L*₁, and there is a mismatch at step *L*₁ + 1. The other witness covers steps Δ + 1, …, Δ + *L*₂, and Δ < *L*₁. Together these force *L*₂ = *L*₁ − Δ exactly.

So every long-class length lies in [*j*₁ − *K*, *L*₁] ⊆ [*j*₁ − *K*, *j*₁ + *F*\*]. The long class contributes at most *K* + *F*\* + 1 lengths.

### 2.3 Mixed classes

A short witness and a long witness need not be compared. The long-comparison test needs min(*p*₁, *p*₂) > 3*T*/16 + *F*, and a short lag can be tiny. Counting the two classes separately gives the total |*N*_*T*| ≤ 2(*K* + *F*\* + 1). □

### 2.4 Where each hypothesis is used

| Hypothesis | Where it is used |
|---|---|
| Ceiling for **all** offsets, including *i* = 0 | At the run's leftmost pair (*s*, *s*+*P*). The value *s* can be 0, and it lies outside the window. |
| *F* nondecreasing | To get *F*(*s*+*P*) ≤ *F*(*j*\*) and *F*(*b*) ≤ *F*\*. |
| Ceiling applied only at witnesses | Gives |*N*_*T*| ≤ *T*/16 + *K* + *F* and nothing better. |

## 3. Audit of the proposed argument

| Step | Status | Note |
|---|---|---|
| Split at lag *T*/4 | OK | Any threshold θ with 3*T*/16 + *F* < θ ≤ 7*T*/16 works. Short needs 2θ ≤ 15*T*/16 − *K*. Long needs θ > 2Δ + *K* + *F*. |
| Two short: extend *p*₁ by shifting back by *p*₂ | Repair | Pass to the minimal period and the maximal run (R1, R2). Without the ceiling at (*s*, *s*+*P*) the lengths do not collapse across different *j*. |
| Two long: agreement ≥ *T* − *K* − Δ | OK | The exact form is min(*L*₂, *L*₁ − Δ). |
| "Contradicts the ceiling unless identical" | Repair (R3) | Needs *b* < 13*T*/16. With slack *T*/16 − *F*\*, take *T* ≥ *T*₀(*F*). |
| Identical lags imply one length interval | Missing step, now supplied | Same diagonal plus maximality gives *L*₂ = *L*₁ − Δ (§2.2). |
| Mixed short/long | Missing, not needed | Costs only the factor 2 (R4). |
| Lengths vs second offsets vs pairs | Clarified | Lengths are O(*K*+*F*). Distinct *j* are also O(*K*+*F*): *j* ≤ (*e*+*K*)/2 in the run, and Δ ≤ (*F*+*K*)/2 on the diagonal. **Pairs are not** O(*K*+*F*): a run with small *P* has many multiples *kP* per *j*. Count lengths. |

## 4. Consequences

### 4.1 Wider bands

With window ratio ρ and *K* ≤ κ*T*, the argument needs 2θ ≤ (2 − ρ − κ)*T* and θ > (2(ρ−1) + κ)*T* + *F*. A valid θ exists when **5ρ + 3κ < 6**, for large *T*:

| κ | Largest ratio ρ |
|---|---|
| 0 | below 6/5 |
| 1/16 | below 93/80 |

At ρ = 5/4 (the window in Appendix A3) the argument fails directly. Splitting [*T*, 5*T*/4) into four windows of ratio at most 17/16 gives |*N*| ≤ 8(*K* + *F*(2*T*) + 1).

### 4.2 Any word: global count

Under (H), cover *j* ≤ *X* + *K* by windows of ratio 17/16, starting at *T* ≥ max(16*K*, *T*₀). For *j* below that start, the ceiling alone gives *n* ≤ *j* + *F* ≤ 16*K* + *T*₀ + *F*. Then

```math
\#\{\,n\le X : r(n)\le 2n+K\,\} \ \le\ C\,\bigl(K+F(4X)+1\bigr)\,\log(2X), \qquad 0\le K\le X,
```

with *C* absolute.

When *F* is bounded this becomes O((*K*+1) log *X*). Thue–Morse is overlap-free, so it has *F* = 0 and *L* ≤ *p*. I did **not** establish that the log *X* factor is sharp for some word: shifted Thue–Morse gave only {1, 2, 7, 8} below 1200 at *K* = 2. The single-window term *K* + *F* + 1 is attained by one witness with *L* = *j* + *F*(*j*).

### 4.3 Euler's number in every base

Appendix A (3) gives (H) with *F*(*j*) = log_*b*(32*j* log₂ *b* + 120). I rechecked the step ‖*qe*‖ < *b*^(−*L*): the inequality is strict because *e* is irrational, and *i* = 0 is allowed. With this *F*:

- *E*_*b*(*X*, *K*) ≪_*b* (*K* + log *X*) log *X* for **all bases *b* ≥ 2**. The A3 restriction *i* ≤ *j*/10 and the A4 Theorem 1.2 input become unnecessary for this bound.
- For each fixed *K*, the exceptional set is O((log *X*)²). This **repairs and strengthens (1)**: the term *b*^*K*(*K*+1) log\* is replaced by *K* log *X*.
- *r*_*b*(*n*) > 2*n* + *g*(*n*) on a set of density one whenever *g* is nondecreasing with *g*(*X*) log *X* = *o*(*X*). Examples are *g*(*n*) = √*n* and *g*(*n*) = *n*/(log *n*)². The previous allowance was (1 − ε) log_*b* *n*.

**Remaining dependencies.**
- The only arithmetic input is (2)–(3), the adjacent-Padé bound. It needs its own line-by-line check: the claims *Q*_{*s*+1}|*Q*_*s* *e* − *E*_*s*| < 2, *Q*_*s* ≤ 4*q*(4*t*+3) and *t* ≤ log₂ *q* + 3. It is a *Paper proof* until checked.
- The even-base Lean result with *w* = 1 is no longer needed for this count. It is still the cheapest formal anchor.

**Limits.**
- There is no effective cutoff unless *T*₀(*F*) is made explicit. 16*F*(⌈17*T*/16⌉) < *T* is explicit given (3), so the cutoff is computable.
- The result says nothing about every large *n*, gives no gain in lim inf *r*/*n* > 2, and gives no digit frequency or recurrence of a named digit.
- The lower bound for every *n*, *r*_*b*(*n*) ≥ 2*n* − *F*(*n*) − O(1), follows from (3) directly.

### 4.4 Lean formalization outlook

The proof is purely combinatorial on words except for (H), and needs Fine–Wilf, which Mathlib may lack in this form. To check: the `Nat.Periodic` and `List` lemmas. The suggested target is a word-level theorem that takes (H) as a hypothesis, instantiated with the Phase 65 even-base cutoff or with a formalized (3).

## 5. Literature (not systematically searched; priority withheld)

- Bugeaud–Kim, arXiv:1510.00279: *r*(*n*, *x*), and the link between repetitions and irrationality exponent. The method here is the standard bridge, so I expect no conflict, but this needs checking. Also check their later complexity paper, arXiv:2510.02059, for density statements about *r*(*n*).
- Related notions to compare against: the initial critical exponent (Berthé–Holton–Zamboni 2006) and initial non-repetitive complexity (Moothathu 2012; Nicholson–Rampersad 2018).
- The run-uniqueness step is the classical fact that maximal runs with distinct minimal periods overlap in fewer than *p*₁ + *p*₂ − gcd positions (Fine–Wilf 1965; used in Kolpakov–Kucherov 1999 and the runs theorem of Bannai et al. 2017).
- I know of no statement of the "global ceiling implies O(*K*+*F*) lengths per window" lemma. Treat it as folklore-adjacent until V searches.

## 6. Finite sanity checks

Script: `local-scratch`. These checks are not evidence for the asymptotic claim.

**Setup.**
- Word length 1500, *j* ≤ 700.
- *F* is the empirical nondecreasing ceiling.
- Every *T* with 16*F*(2*T*) < *T*, and every *K* ≤ *T*/16, about 4000 (*T*, *K*) cases per word.
- Words tested: Thue–Morse, Thue–Morse shifted by 7, period-doubling, ternary square-free, and three random binary words with planted runs and squares.

**Results.**
- No violation of 2(*K* + *F* + 1).
- The largest observed count/bound ratio was 0.5, so a single interval was attained and the factor-2 slack was never used.
- I constructed no example with both a short and a long class active in one window. A natural attempt (a prefix square plus a short run) is itself killed by (H). **The constant 1 may be provable.** This is unresolved.
