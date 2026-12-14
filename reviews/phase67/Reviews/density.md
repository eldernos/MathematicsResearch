# Review: proportional density of short first repeats (Ridout form)

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

Reviewer: review sub-agent (cross-model AI review; **not** independent human peer review).
Scope: reconstruct and challenge the conjectured bound d̄{n : r(n) ≤ (2+δ)n} ≤ 2δ/(1+δ), 0 < δ < 1/2.
Evidence labels below: `Paper proof` (argument in this note, unrefereed), `Finite certificate` (replayable computation).

## Verdict

1. **The proposed gap lemma `J − j ≥ n − 2i − o(j)` is false as stated.** The infinite binary overlap-free word x = 0μ(x) (μ the Thue–Morse morphism) violates it by ≈ n/2 at every scale (§2). Its violations sit at j/n → 3/2, i.e. at the δ = 1/2 boundary. Exhaustive search found no violation with j/n < 1.6 in binary overlap-free words (§6). Whether the n − 2i form holds for all qualifying clusters is **left open**, and the density theorem does not need it.
2. **Corrected lemma (proved, §3):** J − j ≥ min{ n − 2(i−I)₊ , 2n − p + 1 } − O(E), where p = j − i. The second branch is the one that x attains with equality. The corollary used for telescoping is **j + J ≥ 3n − O(E)**.
3. **The conjectured density theorem holds (§4, `Paper proof`):** for every 0 < δ < 1/2, d̄{n : r(n) ≤ (2+δ)n} ≤ 2δ/(1+δ). The telescoping uses the weight θ = (1−2δ)/(1+δ), and δ < 1/2 is exactly the condition θ ≥ 0. With E = O(log j) the finite error is O(log² X).
4. **The constant is sharp (§5):** the binary word w = ∏ₘ 0·1^{ν₂(m)} (equivalently v₀ = 0, v_{k+1} = v_k v_k 1) satisfies L(i,j) ≤ j − i + log₂(3j). Its upper density equals 2δ/(1+δ) for every δ ∈ (0, 1/2).
5. The bound strictly improves the existing candidate δ(8+4δ)/(1−3δ), which was valid for δ < 1/3. At δ = 0.1 the old bound is 1.200 and the new one is 0.1818.

## 1. Setting

- *L*(*a*,*b*) is the common prefix length of the suffixes at *a* < *b*.
- Hypothesis (Ridout form): *L*(*a*,*b*) ≤ *b* − *a* + *E*(*b*), with *E* nondecreasing and *E*(*b*) = *o*(*b*).
- *j*(*n*) is the least *j* having some *i* < *j* with *L*(*i*,*j*) ≥ *n*, and *r*(*n*) = *n* + *j*(*n*). Thus *r*(*n*) ≤ (2+δ)*n* exactly when *j*(*n*) ≤ (1+δ)*n*.
- *j*(*n*) is nondecreasing. A **cluster** is a maximal run of lengths sharing one offset *j*. Its top length *n* satisfies *L*(*i*,*j*) = *n* for every *i* with *L*(*i*,*j*) ≥ *n*.
- The next offset is *J* = *j*(*n*+1) > *j*, with *I* < *J* and *L*(*I*,*J*) ≥ *n*+1. Put *p* = *j* − *i* and *P* = *J* − *I*.
- Write *s* = 1+δ. A cluster **qualifies** if *j* ≤ *s n*. Its qualifying lengths lie in [*j*/*s*, *n*].

## 2. Counterexample to `J − j ≥ n − 2i − o(j)`

Let x be the unique word with x = 0μ(x): 0010110011010010110100110010110011010011…

**x is overlap-free (`Paper proof`).** In particular *L*(*a*,*b*) ≤ *b* − *a*, so *E* ≡ 0.

*No prefix square of period q ≥ 2.* Suppose x[0,2q) has period q.
- If q is odd and at least 3, then μ(x)[0,2q−1) has odd period q.
  - For q = 3 and q = 5 this fails directly on μ(x) = 010110 01….
  - For q ≥ 7 the μ-block parity argument forces m[3] = m[5], but m[3] = 1 and m[5] = 0.
- If q = 2r is even, comparing blocks shows that x has a prefix square of period r with x[r−1] = 1. Descending this way ends at r = 1 (where x[0] = 0 ≠ 1) or at an odd period at least 3. Both are impossible.

*No overlap starting at 0.* An overlap at position 0 with even period 2q would require a prefix square of period q with x[q−1] = 1, which was just excluded. Odd periods are excluded by the same parity argument.

*Induction.* Any other overlap in x[0,N) lies in x[1,N) = μ(x)[0,N−1). That word is a factor of μ(x[0,⌈N/2⌉)), and the classical fact that μ preserves overlap-freeness (Thue 1912) finishes the induction. A finite check up to length 4096 agrees.

**Clusters of x (`Finite certificate`, N = 16384), for every k ≥ 1:**

| *j* | *n* | *i* | *J* | *I* | *J* − *j* | *n* − 2*i* |
|---|---|---|---|---|---|---|
| 3·2^k | 2^{k+1} − 1 | 0 | 2^{k+2} − 1 | 2^{k+1} − 1 | 2^k − 1 | 2^{k+1} − 1 |

So *J* − *j* ≈ *n*/2 while *n* − 2*i* = *n*, and the deficit is linear in *j* with *E* ≡ 0. Here *j*/*n* → 3/2 from above (at k = 11, *j*/*n* = 1.5004), so these clusters do not qualify for any δ < 1/2.

The first instance in exhaustive search is the length-59 binary overlap-free word 00101100110100101101001100101100110100110010110100101100100, with *j* = 24, *n* = 15, *i* = 0, *J* = 31 and *I* = 15. There *J* − *j* = 7 against *n* − 2*i* = 15.

## 3. Corrected gap lemma (`Paper proof`; replayed in §6)

**Lemma.** Let *E*′ = *E*(2*j* + *n*). Assume *L*(*i*,*j*) = *n* exactly, *J* > *j* and *L*(*I*,*J*) ≥ *n*+1. Then *J* − *j* ≥ min{ *n* − 2(*i*−*I*)₊ − *E*′ , 2*n* − *p* + 1 − 2*E*′ }.

Neither minimality of *j* nor minimality of *J* is used. The only property of *j* needed is that the match stops exactly at length *n*.

*Proof.* If *J* ≥ *j* + *n* there is nothing to prove, so put *d* = *j* + *n* − *J* ∈ (0, *n*).

For *t* < *d* the positions *J*+*t* lie in [*j*, *j*+*n*), so w[*J*+*t*] = w[*J*−*p*+*t*]. Also w[*I*+*t*] = w[*J*+*t*] for *t* ≤ *n*.

**Same lag (*P* = *p*, so *I* = *J* − *p*).** Taking *t* = *j* + *n* − *J* gives w[*j*+*n*] = w[*j*+*n*−*p*] = w[*i*+*n*]. This contradicts *L*(*i*,*j*) = *n*, so *J* > *j* + *n*.

**Otherwise.** w[*I*, *I*+*d*) = w[*J*−*p*, *J*−*p*+*d*), so Ridout gives *d* ≤ |*P* − *p*| + *E*′. If *d* ≤ *E*′ then *J* ≥ *j* + *n* − *E*′ and we are done.

**Case 1: *P* − *p* ≥ *d* − *E*′ > 0.** Use the shift by *p* inside R₁ = [*i*, *j*+*n*), on which w[*y*] = w[*y*+*p*] for *y* ∈ [*i*, *i*+*n*).
- **I ≥ i and I < i+n.** w[*I*+*p*+*t*] = w[*J*+*t*] for *t* < *i*+*n*−*I*. Ridout on the pair (*I*+*p*, *J*), at distance *P* − *p*, gives *P* ≥ *p* + *i* + *n* − *I* − *E*′, hence *J* ≥ *j* + *n* − *E*′.
- **I ≥ i + n.** *J* = *I* + *P* ≥ *i* + *n* + *p* + *d* − *E*′ > *j* + *n* − *E*′.
- **I < i.** Qualifying-free bookkeeping only needs *I* > *i* − *n* − 1, which holds whenever *i* ≤ *n*. The factor of length ℓ = *n* + 1 − *i* + *I* starting at *J* + *i* − *I* equals the one starting at *j*. Their distance is *P* − *p*, so Ridout gives *P* ≥ *p* + ℓ − *E*′. Hence *J* − *j* ≥ *n* + 1 − 2(*i*−*I*) − *E*′.

**Case 2: *p* − *P* ≥ *d* − *E*′.** Ridout on (*I*,*J*) gives *n* + 1 ≤ *P* + *E*′ ≤ *p* − *d* + 2*E*′. Hence *J* − *j* = *n* − *d* ≥ 2*n* − *p* + 1 − 2*E*′. ∎

**Tightness.** The x clusters of §2 attain Case 2 with equality: *J* − *j* = 2*n* − *p* + 1. The first branch is tight in 715 of the 3041 binary overlap-free pairs checked.

**Relation to the proposed form.** The original *n* − 2*i* bound follows whenever *p* ≤ *n* + 2*i* + O(*E*), that is, when the first match is nearly a full square. It is unresolved for qualifying clusters with *p* > *n* + 2*i*.

**Corollary (used below).** Ridout gives *n* ≤ *p* + *E*, hence *i* ≤ *j* − *n* + *E*. Both branches then yield **J ≥ 3n − j − 4E′**.

## 4. Telescoping: d̄ ≤ 2δ/(1+δ) for 0 < δ < 1/2 (`Paper proof`)

List the qualifying clusters as k = 1, 2, …. Put *a_k* = *j_k*/*s* and *b_k* = *n_k*, and let *t_k* = *b_k* − *a_k*. Cluster k contributes at most *t_k* + 1 qualifying lengths.

**Two facts.**
- **(F1)** *b_k* ≤ *j_k* + *E* = *s a_k* + *E*, so *t_k* ≤ (*s*−1)*a_k* + *E*.
- **(F2)** The next qualifying offset is at least the immediate successor offset *J*. By the Corollary, *s a*_{k+1} + *s a_k* ≥ 3*b_k* − 4*E*′. Hence *t_k* ≤ (*s a*_{k+1} − (3−*s*)*a_k*)/3 + O(*E*′).

**Combination.** Take the convex combination with weight θ = (3−2*s*)/*s* = (1−2δ)/(1+δ) on (F1) and 1 − θ = 3(*s*−1)/*s* on (F2). The coefficients collapse exactly:

```math
t_k \le (s-1)\,(a_{k+1} - a_k) + O(E'_k).
```

Summing, Σ_{k<K} *t_k* ≤ (*s*−1)*a_K* + Σ O(*E*′).

**Growth of the clusters.** From (F2) together with *n_k* ≥ *j_k*/*s* we get *j*_{k+1} ≥ ((2−δ)/(1+δ))·*j_k* − O(*E*′). The ratio exceeds 1 because δ < 1/2, so the offsets grow geometrically. Hence there are O(log *X*) qualifying clusters below *X* and ΣE′ = *o*(*X*). With *E* = O(log), ΣE′ = O(log² *X*).

**Final truncated cluster.** Let *N*(*X*) count the qualifying lengths up to *X*.
- For *X* ∈ [*a_K*, *b_K*]: *N*(*X*) ≤ (*s*−1)*a_K* + (*X* − *a_K*) + *o*(*X*) = *X* − (2−*s*)*a_K* + *o*(*X*). Since *a_K* ≥ (*X* − *E*)/*s*, this is at most (2(*s*−1)/*s*)·*X* + *o*(*X*) = (2δ/(1+δ))·*X* + *o*(*X*).
- For *X* ∈ [*b*_{K−1}, *a_K*): *N* is constant, so the previous endpoint bound applies.

**Where δ < 1/2 enters:**
- θ ≥ 0, which needs 3 − 2*s* ≥ 0;
- geometric growth, which needs (2−δ)/(1+δ) > 1.

At δ = 1/2 both conditions degenerate, and that is exactly where x lives. For δ ≥ 1/2 this method gives nothing, and I did not test the bound there.

**Independent check of the abstract step (`Finite certificate`).** I solved an LP over the constraints {*b_k*/*s* ≤ *a_k* ≤ *b_k*, *a*_{k+1} + *a_k* ≥ 3*b_k*/*s*, *b_k* ≤ *a*_{k+1}} with *K* ≤ 30. Its supremum of Σ*t_k*/*b_K* is exactly 2δ/(1+δ) for each δ tested:

| δ | LP supremum | 2δ/(1+δ) |
|---|---|---|
| 0.10 | 0.181818 | 0.181818 |
| 0.25 | 0.400000 | 0.400000 |
| 0.40 | 0.571429 | 0.571429 |
| 0.49 | 0.657718 | 0.657718 |

## 5. Sharpness example (`Paper proof` + `Finite certificate`)

Let w = ∏_{m≥1} 0·1^{ν₂(m)} = 0 01 0 011 0 01 0 0111 …. Equivalently w = lim *v_k* with *v*₀ = 0 and *v*_{k+1} = *v_k v_k* 1. Blockwise, ν₂(2^k + *m*) = ν₂(*m*) for *m* < 2^k, and the appended 1 completes ν₂(2^{k+1}) = *k*+1. The code asserts the two descriptions agree up to 2^16.

**Prefix squares.** |*v_k*| = *p_k* = 2^{k+1} − 1 and w begins *v_k v_k*. So *j*(*n*) ≤ *p_k* for *n* ≤ *p_k*, and every *n* ∈ [*p_k*/(1+δ), *p_k*] qualifies. These intervals are disjoint because δ < 1. At *X* = *p_K* the count is at least Σ_k δ*p_k*/(1+δ) − O(*K*) = (2δ/(1+δ))·*X* − O(log *X*). So the upper density is at least 2δ/(1+δ), and §4 gives equality.

**Ridout with E(j) ≤ log₂(3j).** Let *F* = w[*i*, *j*+*L*) have period *p* = *j* − *i*. Suppose *L* ≥ *p* + *R* + 1, where *R* is the longest run of 1s in the prefix.
- The first 0 of *F*, call it *z*₀, has offset at most *R*.
- The window [*z*₀, *z*₀ + 2*p*] lies inside *F*.
- Periodicity maps the zero beginning block *m* to the zero beginning block *m* + *σ*, where *σ* ≥ 1 is the number of zeros per period. The blocks are complete inside the window, so ν₂(*m* + *σ*) = ν₂(*m*) for *σ* consecutive values of *m*.
- That is impossible. Write *σ* = 2^u·*o* with *o* odd, and pick a multiple *m* of 2^u in the range. If ν₂(*m*) > *u* then ν₂(*m*+*σ*) = *u*. If ν₂(*m*) = *u* then ν₂(*m*+*σ*) > *u*.

Hence *L* ≤ *p* + *R* with *R* ≤ log₂(*j* + *L*).

**Measured (`Finite certificate`).**
- The maximum of *L* − (*j* − *i*) on the length-2^14 prefix is 11, at period 1 (a run of 1s).
- Density at *X* = 2^15 − 1:

| δ | measured density | 2δ/(1+δ) |
|---|---|---|
| 0.10 | 0.1820 | 0.1818 |
| 0.25 | 0.4002 | 0.4000 |
| 0.40 | 0.5715 | 0.5714 |
| 0.49 | 0.6578 | 0.6577 |

The density decreases toward the limit from above, with excess O(log *X*)/*X*.

**Open.** The example needs unbounded *E* (runs of 1s). Thue–Morse and x have *r*(*n*) ≥ 2.5*n* asymptotically, so their density is 0 for δ < 1/2. Whether the constant can be reached with bounded *E*, for example by overlap-free words, is open.

## 6. Replay record (`Finite certificate`)

**Longest-previous-factor code.** Suffix array plus a stack. It was validated against brute force on 30 random words.

**Gap lemma of §3, checked for every choice of *i* and *I* (not only the earliest occurrences); no violations anywhere:**

| Word set | *E* | Pairs | Minimum slack | Tight cases |
|---|---|---|---|---|
| Binary overlap-free, all lengths ≤ 48 | 0 | 3041 | 0 | 715 |
| Ternary overlap-free, all lengths ≤ 11 | 0 | 18322 | 0 | 1408 |
| Binary words with *L* ≤ *j* − *i* + 1, all lengths ≤ 19 | 1 | 54316 | 0 | 1889 |
| Thue–Morse, length 2^13 | 0 | — | 1 | — |
| x, length 2^13 | 0 | — | 0 | — |
| Ruler word w, length 2^13 | 13 | — | 16 | — |

**Original n − 2i form.**
- Binary overlap-free, lengths ≤ 60: the smallest *j*/*n* among violations is 1.6.
- Ternary overlap-free, lengths ≤ 12: no violations.
- Binary words with *L* ≤ *j* − *i* + 1, lengths ≤ 20: one violation of size −1 at *j*/*n* = 7/6, which is within *E* = 1.

**Thue–Morse.** The clusters are (*j*, *n*, *i*) = (3·2^k, 2^{k+1}, 0). So *r*(*n*)/*n* ≥ 5/2 at the cluster tops, and the density is 0 for δ < 1/2.

<details><summary>Portable replay script (Python 3, stdlib only; about 4 s; replayed: x pair (3072, 2047, 0)→(4095, 2048, 2047), slacks 0 and 17, densities 0.1826 / 0.4008 / 0.5716 / 0.6580 at X = 8191)</summary>

```python
def sa_lpf(s):
    n=len(s); rank=[ord(c) for c in s]; sa=list(range(n)); k=1
    while True:
        key=[(rank[i], rank[i+k] if i+k<n else -1) for i in range(n)]
        sa.sort(key=lambda i:key[i]); t=[0]*n
        for q in range(1,n): t[sa[q]]=t[sa[q-1]]+(key[sa[q]]!=key[sa[q-1]])
        rank=t
        if rank[sa[-1]]==n-1: break
        k*=2
    lcp=[0]*(n+1); h=0
    for i in range(n):
        if rank[i]>0:
            j=sa[rank[i]-1]
            while i+h<n and j+h<n and s[i+h]==s[j+h]: h+=1
            lcp[rank[i]]=h; h=max(h-1,0)
        else: h=0
    out=[0]*n
    for dr in (1,-1):
        st=[]; first=True
        for k in (range(n) if dr==1 else range(n-1,-1,-1)):
            p=sa[k]
            if not first:
                link=lcp[k] if dr==1 else lcp[k+1]
                for e in st: e[1]=min(e[1],link)
            first=False
            while st and st[-1][0]>p:
                q,m=st.pop()
                if st: st[-1][1]=min(st[-1][1],m)
            if st: out[p]=max(out[p],st[-1][1])
            st.append([p,10**9])
    return out
def clusters(s):
    out=sa_lpf(s); best=0; cl=[]
    for j in range(len(s)):
        if out[j]>best:
            if j+out[j]>=len(s): break
            cl.append((j,out[j],s.find(s[j:j+out[j]]),best)); best=out[j]
    return cl
def occ(s,pat,lim):
    r=[]; k=s.find(pat)
    while k!=-1 and k<lim: r.append(k); k=s.find(pat,k+1)
    return r
def lemma_min_slack(s,E):
    cl=clusters(s); m=10**9
    for (j,n,_,_),(J,_,_,_) in zip(cl,cl[1:]):
        for i in occ(s,s[j:j+n],j):
            for I in occ(s,s[J:J+n+1],J):
                m=min(m,(J-j)-min(n-E-2*max(i-I,0),2*n-(j-i)+1-2*E))
    return m
def density(s,d):
    cl=clusters(s); jn={}
    for j,n,_,prev in cl:
        for l in range(prev+1,n+1): jn[l]=j
    X=max(jn); return sum(1 for l in range(1,X+1) if jn[l]<=(1+d)*l)/X
x='0'
while len(x)<8192: x='0'+''.join('01' if c=='0' else '10' for c in x)
x=x[:8192]
w=''.join('0'+'1'*((m&-m).bit_length()-1) for m in range(1,1<<14))[:1<<14]
print([(j,n,i) for j,n,i,_ in clusters(x)][-4:])      # x: J-j ~ n/2 at j/n -> 3/2
print(lemma_min_slack(x,0), lemma_min_slack(w,14))    # >= 0 : corrected lemma holds
for d in (0.1,0.25,0.4,0.49): print(d, round(density(w,d),4), round(2*d/(1+d),4))
```
</details>

## 7. Notes for the coordinator

- Do **not** register `J − j ≥ n − 2i − o(j)` as stated. Register the two-branch lemma of §3 and its corollary *j* + *J* ≥ 3*n* − O(*E*).
- The density statement should say "for each fixed 0 < δ < 1/2". The upper density is exactly 2δ/(1+δ) in the worst case over words satisfying the hypothesis. This is not density zero for fixed δ, consistent with the Brief R2 caution.
- To match AGENTS.md labels:
  - §3 and §4 are `Paper proof` for an arbitrary word under the hypothesis.
  - §5 is `Paper proof` with a `Finite certificate` for the measured numbers.
  - Applying the result to a named constant needs the Ridout input, which is `External input` (Ridout's theorem).
- No benchmark status changes follow from this note.
